"""Reprocessa só o SAEB em duas áreas temporárias e avalia os controles Silver."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from contextlib import chdir
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
ETAPAS = (
    "bronze/saeb/ingest_saeb.py",
    "bronze/saeb/validar_bronze_saeb.py",
    "bronze/saeb/ingest_saeb_resultados_2023.py",
    "bronze/saeb/validar_bronze_saeb_resultados_2023.py",
    "silver/saeb/transformar_saeb.py",
    "silver/saeb/validar_silver_saeb.py",
)


def digest(arquivo):
    with arquivo.open("rb") as entrada:
        return hashlib.file_digest(entrada, "sha256").hexdigest()


def executar(repo, dados, destino, gold=None):
    manifesto = json.loads(((gold or dados / "gold") / "publicacao.json").read_text(encoding="utf-8"))
    for nome, esperado in manifesto["insumos"].items():
        if nome.startswith("saeb/"):
            copia = destino / "data/raw" / nome
            copia.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(dados / "raw" / nome, copia)
            if digest(copia) != esperado:
                raise ValueError(f"Insumo divergente: {nome}")
    for etapa in ETAPAS:
        print(destino.name, etapa, flush=True)
        subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(repo / "src" / etapa)],
            cwd=destino, check=True, stdout=subprocess.DEVNULL,
        )
    arquivos = sorted(destino.glob("data/*/saeb/*.parquet"))
    return {p.relative_to(destino).as_posix(): digest(p) for p in arquivos}


def ensaios(validador, direto=None):
    casos = ("original", "ordem", "remocao", "duplicata", "dominio", "incremento",
             "troca", "linhagem", "referencia_alterada")
    if direto:
        casos = ("original", "ordem", "referencia_alterada", "siglas", "coluna", "linha")
        raw = direto.ler_raw()
    base = pd.read_parquet(validador.SILVER_FILE).reset_index(drop=True)
    referencia = validador.construir_referencia_bronze()
    validador.validar_estrutura(base)
    if validador.validar_contra_bronze(base, referencia) != 972:
        raise ValueError("Base de controle incompleta.")
    resultados = []
    grupos = base.groupby(["ANO", "ETAPA", "DISCIPLINA"], sort=True)
    for pos, (chave, grupo) in enumerate(grupos):
        grupo = grupo.sort_values("UF")
        i = grupo.index[pos % 27]
        j = next(k for k in grupo.index if base.at[k, "PROFICIENCIA"] != base.at[i, "PROFICIENCIA"])
        alvo = base.loc[i]
        coluna = "PROFICIENCIA"
        for caso in casos:
            teste, ref = base.copy(), referencia.copy()
            if caso == "ordem":
                teste = pd.concat([teste.drop(i), teste.loc[[i]]], ignore_index=True)
            elif caso == "remocao":
                teste = teste.drop(i)
            elif caso == "duplicata":
                teste.loc[i] = teste.loc[j]
            elif caso == "dominio":
                teste.at[i, coluna] = 501.0
            elif caso == "incremento":
                teste.at[i, coluna] += 1
            elif caso in ("referencia_alterada", "siglas", "coluna", "linha"):
                campos = ["ANO", "ETAPA", "DISCIPLINA", "UF", "REDE"]

                def indice_ref(k):
                    mascara = ref[campos].eq(base.loc[k, campos]).all(axis=1)
                    if mascara.sum() != 1:
                        raise ValueError("Chave ambígua na referência.")
                    return ref.index[mascara][0]

                ri = indice_ref(i)
                if caso == "siglas":
                    rj = indice_ref(j)
                    teste.loc[[i, j], "UF"] = base.loc[[j, i], "UF"].to_numpy()
                    ref.loc[[ri, rj], "UF"] = base.loc[[j, i], "UF"].to_numpy()
                else:
                    campo = {"referencia_alterada": coluna, "coluna": "COLUNA_ORIGEM",
                             "linha": "LINHA_ORIGEM_BRONZE"}[caso]
                    if caso == "coluna":
                        # LP e MT ocupam colunas contíguas em todas as edições.
                        passo = 1 if alvo.DISCIPLINA == "LP" else -1
                        teste.at[i, campo] = f"col_{int(alvo[campo][-3:]) + passo:03}"
                    else:
                        teste.at[i, campo] += 1
                    ref.at[ri, campo + "_ESPERADA"] = teste.at[i, campo]
            elif caso == "troca":
                teste.loc[[i, j], coluna] = base.loc[[j, i], coluna].to_numpy()
            elif caso == "linhagem":
                teste.at[i, "LINHA_ORIGEM_BRONZE"] += 1
            fase, motivo = "aceito", ""
            try:
                validador.validar_estrutura(teste)
            except RuntimeError as erro:
                fase, motivo = "estrutura", str(erro).splitlines()[0]
            else:
                try:
                    validador.validar_contra_bronze(teste, ref)
                except RuntimeError as erro:
                    fase, motivo = "cotejo", str(erro).splitlines()[0]
            par = base.at[j, "UF"] if caso in ("duplicata", "troca", "siglas") else ""
            if direto:
                if fase != "aceito":
                    raise ValueError(f"Cenário rejeitado antes da Raw: {caso} {motivo}")
                final = "aceito"
                try:
                    direto.validar_contra_raw(teste, raw, camada="Silver")
                except direto.DivergenciaRaw as erro:
                    final, motivo = "rejeitado", str(erro)
                resultados.append((*chave, alvo.UF, par, caso, fase, final, motivo))
            else:
                resultados.append((*chave, alvo.UF, par, caso, fase, motivo))
    if direto:
        return pd.DataFrame(resultados, columns=[
            "ano", "etapa", "disciplina", "uf", "par", "caso", "anterior", "com_raw", "mensagem"
        ])
    return pd.DataFrame(resultados, columns=[
        "ano", "etapa", "disciplina", "uf", "par", "caso", "resultado", "mensagem"
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True, help="Checkout do pipeline")
    parser.add_argument("--dados", type=Path, required=True, help="Pasta data com raw e gold")
    parser.add_argument("--gold", type=Path, help="Gold histórica com o manifesto original")
    args = parser.parse_args()
    repo, dados = args.repo.resolve(), args.dados.resolve()
    with tempfile.TemporaryDirectory() as raiz:
        pasta = Path(raiz)
        codigo = pasta / "codigo"
        pacote = pasta / "codigo.zip"
        subprocess.run(["git", "archive", "--format=zip", "-o", str(pacote),
                        "87dfd0bd7fc33de6751ae29f0f2d8b0a29726c40", "src", "requirements.lock"],
                       cwd=repo, check=True)
        with zipfile.ZipFile(pacote) as arquivo:
            arquivo.extractall(codigo)
        sys.path.insert(0, str(codigo))
        from src.silver.saeb import comparar_saeb_2023_oficial_bronze as modelo
        from src.silver.saeb import validar_silver_saeb as validador

        um = executar(codigo, dados, pasta / "A", args.gold)
        dois = executar(codigo, dados, pasta / "B", args.gold)
        if um.keys() != dois.keys() or len(um) != 11:
            raise ValueError("Inventário inesperado.")
        hashes = pd.DataFrame([(k, um[k], dois[k]) for k in um], columns=["arquivo", "A", "B"])
        with chdir(pasta / "A"):
            comparacao = modelo.comparar(
                modelo.carregar_oficial(), modelo.calcular_candidato(modelo.carregar_bronze())
            )
            testes = ensaios(validador)
            # Os dois controles originais permanecem carregados. Só o novo
            # leitor é importado após aplicar a extensão no diretório temporário.
            patch = RAIZ / "auditoria_final/reforco_saeb.patch"
            subprocess.run(["git", "apply", "--no-index", str(patch)], cwd=codigo, check=True)
            from src import referencia_raw_saeb as direto
            pareados = ensaios(validador, direto)
    if len(comparacao) != 108 or comparacao.isna().any().any():
        raise ValueError("Comparação incompleta.")
    comparacao.to_csv(RAIZ / "artigo_01_engenharia_de_dados/comparacao_saeb.csv",
                      index=False, float_format="%.10f")
    destino = RAIZ / "artigo_02_qualidade_reprodutibilidade"
    hashes.to_csv(destino / "repeticao_saeb.csv", index=False)
    testes.to_csv(destino / "ensaios_saeb.csv", index=False)
    pareados.to_csv(destino / "confronto_raw_saeb.csv", index=False)
    print(pd.crosstab(pareados.caso, pareados.com_raw))
    print("Arquivos idênticos por SHA-256", (hashes.A == hashes.B).sum())
    print(pd.crosstab(testes.caso, testes.resultado))


if __name__ == "__main__":
    main()
