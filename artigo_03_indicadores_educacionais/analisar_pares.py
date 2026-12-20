"""Distribuições anuais da TDI e mudanças pareadas das UFs em intervalos selecionados."""
import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd

from analisar_series import UFS, gerar_resultados

PASTA = Path(__file__).resolve().parent


def calcular(gold):
    manifesto = json.loads((gold / "publicacao.json").read_text(encoding="utf-8"))
    for nome in ("tdi", "ideb", "rendimento", "saeb"):
        arquivo = f"fatos/fato_{nome}.parquet"
        with (gold / arquivo).open("rb") as entrada:
            if hashlib.file_digest(entrada, "sha256").hexdigest() != manifesto["arquivos"][arquivo]:
                raise ValueError(f"Hash divergente em {arquivo}")
    referencia = pd.read_csv(PASTA / "resultados_descritivos.csv", keep_default_na=False)
    dados = gerar_resultados(gold / "fatos")
    pd.testing.assert_frame_equal(dados, referencia, check_dtype=False, rtol=0, atol=5.1e-9)
    pares, dispersao, movimentos = [], [], {}
    for nome, medida, campo in [
        ("TDI", "TDI", None), ("IDEB", "IDEB", None),
        ("RENDIMENTO", "VALOR", "INDICADOR"), ("SAEB", "PROFICIENCIA", "DISCIPLINA")
    ]:
        df = pd.read_parquet(gold / "fatos" / f"fato_{nome.lower()}.parquet")
        if set(df.REDE) != {"PUBLICA"}:
            raise ValueError("Recorte de rede divergente.")
        df["grupo"] = df[campo] if campo else ""
        for (etapa, grupo), serie in df.groupby(["ETAPA", "grupo"]):
            painel = serie.pivot(index="UF", columns="ANO", values=medida)
            if set(painel.index) != UFS or painel.isna().any().any():
                raise ValueError(f"Painel incompleto em {nome}, {etapa}, {grupo}")
            if nome == "TDI":
                for ano, valores in painel.items():
                    q1, q3 = valores.quantile([0.25, 0.75], interpolation="linear")
                    dispersao.append([etapa, ano, valores.mean(), valores.min(), q1,
                                      valores.median(), q3, valores.max(), q3 - q1])
            janelas = [(2007, 2023), (2019, 2021), (2019, 2023), (2021, 2023)]
            if nome == "SAEB":
                janelas.append((2013, 2023))
            if nome == "TDI":
                janelas.append((2010, 2023))
            for inicio, fim in janelas:
                delta = painel[fim] - painel[inicio]
                if (inicio, fim) == (2019, 2023) and nome in ("IDEB", "SAEB"):
                    movimentos.setdefault(etapa, {})[grupo or nome] = delta
                pares.append([nome, etapa, grupo, inicio, fim, delta.mean(), delta.median(),
                              delta.min(), delta.max(), (delta < 0).sum(), (delta == 0).sum(),
                              (delta > 0).sum()])
    print("Publicação verificada", manifesto["id"])
    return (
        pd.concat({k: pd.DataFrame(v) for k, v in movimentos.items()},
                  names=["etapa", "UF"]).reset_index(),
        pd.DataFrame(dispersao, columns=["etapa", "ano", "media", "minimo", "q1", "mediana",
                                        "q3", "maximo", "aiq"]),
        pd.DataFrame(pares, columns=["indicador", "etapa", "grupo", "inicio", "fim",
                                    "media_delta", "mediana_delta", "minimo_delta", "maximo_delta",
                                    "queda", "igual", "alta"]),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", required=True, type=Path, help="Pasta com publicacao.json e fatos/")
    mudancas, tdi, pares = calcular(parser.parse_args().gold)
    mudancas.to_csv(PASTA / "mudancas_uf.csv", index=False, float_format="%.8f")
    tdi.to_csv(PASTA / "dispersao_tdi.csv", index=False, float_format="%.8f")
    pares.to_csv(PASTA / "variacoes_pareadas.csv", index=False, float_format="%.8f")
