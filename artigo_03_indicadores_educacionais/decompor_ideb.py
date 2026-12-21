"""Decomposição simétrica da variação do IDEB da rede pública em 2019–2023."""
import argparse
import hashlib
import json
from pathlib import Path

import openpyxl
import pandas as pd

from analisar_pares import PASTA, calcular
from analisar_series import UFS

PLANILHA = "ideb/divulgacao_regioes_ufs_ideb.xlsx"
ABAS = {"ANOS_INICIAIS": "UF e Regiões (AI)", "ANOS_FINAIS": "UF e Regiões (AF)"}
SIGLAS = dict(zip(
    ("Acre|Alagoas|Amapá|Amazonas|Bahia|Ceará|Distrito Federal|Espírito Santo|Goiás|"
     "Maranhão|Mato Grosso|M. G. do Sul|Minas Gerais|Pará|Paraíba|Paraná|Pernambuco|"
     "Piauí|Rio de Janeiro|R. G. do Norte|R. G. do Sul|Rondônia|Roraima|Santa Catarina|"
     "São Paulo|Sergipe|Tocantins").split("|"),
    "AC AL AP AM BA CE DF ES GO MA MT MS MG PA PB PR PE PI RJ RN RS RO RR SC SP SE TO".split(),
    strict=True,
))
CAMPOS = {"N": "NOTA_MEDIA", "P": "INDICADOR_REND", "IDEB": "OBSERVADO",
          "MT_planilha": "NOTA_MATEMATICA", "LP_planilha": "NOTA_PORTUGUES"}


def colunas(blocos, campos):
    # Nos Anos Iniciais há outro VL_INDICADOR_REND_2023 no bloco de 2025.
    titulos = pd.Series(blocos).ffill().tolist()
    indices = {}
    for ano in (2019, 2023):
        for sigla, nome in CAMPOS.items():
            codigo = f"VL_{nome}_{ano}"
            candidatos = [i for i, valor in enumerate(campos)
                          if valor == codigo and str(ano) in str(titulos[i])]
            if len(candidatos) != 1:
                raise ValueError(f"Coluna ausente ou ambígua no bloco de {ano}: {codigo}")
            indices[f"{sigla}_{ano}"] = candidatos[0]
    return indices


def ler_componentes(arquivo):
    livro = openpyxl.load_workbook(arquivo, read_only=True, data_only=True)
    dados = []
    try:
        for etapa, aba in ABAS.items():
            linhas = list(livro[aba].values)
            posicoes = colunas(linhas[6], linhas[9])
            for numero, linha in enumerate(linhas[10:], 11):
                if linha[0] in SIGLAS and linha[1] == "Pública (4)":
                    valores = {k: float(linha[i]) for k, i in posicoes.items()}
                    dados.append(dict(etapa=etapa, UF=SIGLAS[linha[0]], linha=numero, **valores))
    finally:
        livro.close()
    painel = pd.DataFrame(dados).set_index(["etapa", "UF"]).sort_index()
    esperado = pd.MultiIndex.from_product([sorted(ABAS), sorted(UFS)])
    if not painel.index.equals(esperado) or painel.isna().any().any():
        raise ValueError("Esperadas 27 UFs completas por etapa na planilha do IDEB.")
    return painel


def decompor(dados):
    d = dados.copy()
    for ano in (2019, 2023):
        produto = d[f"N_{ano}"] * d[f"P_{ano}"]
        if not (produto.round(1) == d[f"IDEB_{ano}"]).all():
            raise ValueError(f"O produto N × P não reproduz o IDEB de {ano}.")
        d[f"produto_{ano}"] = produto
    d["parcela_N"] = (d.N_2023 - d.N_2019) * (d.P_2019 + d.P_2023) / 2
    d["parcela_P"] = (d.P_2023 - d.P_2019) * (d.N_2019 + d.N_2023) / 2
    d["delta_produto"] = d.produto_2023 - d.produto_2019
    if not (abs(d.parcela_N + d.parcela_P - d.delta_produto) < 1e-12).all():
        raise ValueError("As parcelas não recompõem a variação do produto.")
    d["alta_IDEB_queda_MT"] = (d.IDEB_2023 > d.IDEB_2019) & (d.delta_MT_saeb < 0)
    return d


def gerar(gold, raw):
    manifesto = json.loads((gold / "publicacao.json").read_text(encoding="utf-8"))
    with (raw / PLANILHA).open("rb") as entrada:
        if hashlib.file_digest(entrada, "sha256").hexdigest() != manifesto["insumos"][PLANILHA]:
            raise ValueError("Planilha do IDEB divergente do manifesto.")
    movimentos, _, _ = calcular(gold)
    pd.testing.assert_frame_equal(movimentos, pd.read_csv(PASTA / "mudancas_uf.csv"),
                                  check_dtype=False, rtol=0, atol=5.1e-9)
    painel = ler_componentes(raw / PLANILHA)
    ideb = pd.read_parquet(gold / "fatos/fato_ideb.parquet")
    oficiais = ideb.pivot(index=["ETAPA", "UF"], columns="ANO", values="IDEB").sort_index()
    pd.testing.assert_frame_equal(painel[["IDEB_2019", "IDEB_2023"]].set_axis([2019, 2023], axis=1),
                                  oficiais[[2019, 2023]], check_names=False, check_dtype=False,
                                  check_index_type=False, check_column_type=False,
                                  check_exact=True)
    painel["delta_MT_saeb"] = movimentos.set_index(["etapa", "UF"]).MT
    if painel.delta_MT_saeb.isna().any():
        raise ValueError("Pareamento incompleto com o SAEB.")
    return decompor(painel).reset_index()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", required=True, type=Path)
    parser.add_argument("--raw", required=True, type=Path)
    args = parser.parse_args()
    resultado = gerar(args.gold, args.raw)
    resultado.to_csv(PASTA / "decomposicao_ideb.csv", index=False, float_format="%.12f")
    grupo = resultado[resultado.alta_IDEB_queda_MT]
    print(grupo.groupby("etapa")[["parcela_N", "parcela_P", "delta_produto"]].mean())
    print("Casos, queda de N e alta de P:", len(grupo), (grupo.parcela_N < 0).sum(),
          (grupo.parcela_P > 0).sum())
