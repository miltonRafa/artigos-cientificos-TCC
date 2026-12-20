"""Ensaio de bloqueio em uma execução gold descartável, após full isolado."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from unittest.mock import patch

import pandas as pd


def inventario(pasta):
    resultado = {}
    for caminho in sorted(pasta.rglob("*")):
        if caminho.is_file():
            with caminho.open("rb") as entrada:
                resultado[caminho.relative_to(pasta).as_posix()] = hashlib.file_digest(
                    entrada, "sha256").hexdigest()
    return resultado


def intervir(trabalho):
    bronze = trabalho / "data/bronze/saeb/saeb_2007.parquet"
    silver = trabalho / "data/silver/saeb/saeb_2007_2023.parquet"
    b, s = pd.read_parquet(bronze), pd.read_parquet(silver)
    ib = b["_linha_origem"].eq(20)
    alvo = (s["ANO"].eq(2007) & s["UF"].eq("AC") & s["ETAPA"].eq("ANOS_FINAIS")
            & s["DISCIPLINA"].eq("LP"))
    if float(b.loc[ib, "col_009"].item()) != 223.8 or s.loc[alvo, "PROFICIENCIA"].item() != 223.8:
        raise ValueError("A célula escolhida para o ensaio não confere.")
    b.loc[ib, "col_009"] = "224.8"
    s.loc[alvo, "PROFICIENCIA"] = 224.8
    b.to_parquet(bronze, index=False)
    s.to_parquet(silver, index=False)


def verificar(repo, destino):
    from src import pipeline

    gold = destino / "data/gold"
    antes = inventario(gold)
    if "publicacao.json" not in antes:
        raise RuntimeError("Não há publicação de controle.")
    executar = pipeline.run_step
    prova = []

    def executar_com_falha(etapa, *args, workdir, **opcoes):
        if etapa.script == "src/silver/saeb/validar_silver_saeb.py":
            trabalho = Path(workdir).resolve()
            if not trabalho.is_relative_to(destino.resolve() / "data/execucoes"):
                raise ValueError("Área de trabalho fora do experimento.")
            intervir(trabalho)
            processo = subprocess.run([sys.executable, "-B", "-X", "utf8", str(repo / etapa.script)],
                                      cwd=trabalho, capture_output=True, encoding="utf-8")
            if processo.returncode and "DivergenciaRaw: SAEB Silver" in processo.stderr:
                prova.append(processo.stderr.strip().splitlines()[-1])
            else:
                raise RuntimeError(f"Rejeição esperada não confirmada. {processo.stderr}")
            processo.check_returncode()
        return executar(etapa, *args, workdir=workdir, **opcoes)

    with patch.object(pipeline, "run_step", executar_com_falha), patch.object(sys, "argv", ["pipeline", "gold"]):
        try:
            pipeline.main()
        except subprocess.CalledProcessError:
            if not prova:
                raise
        else:
            raise RuntimeError("A execução deveria ter sido interrompida.")
    estado = json.loads((destino / "data/execucoes/ultima.json").read_text(encoding="utf-8"))
    if estado["estado"] == "concluida" or inventario(gold) != antes:
        raise RuntimeError("Publicação anterior não preservada ou execução aprovada.")
    print(prova[0])
    print("Publicação isolada preservada por SHA-256. Arquivos:", len(antes))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True, help="Pipeline com o reforço aplicado")
    parser.add_argument("--dados", type=Path, required=True, help="Pasta data com raw")
    args = parser.parse_args()
    repo = args.repo.resolve()
    sys.path.insert(0, str(repo))
    with tempfile.TemporaryDirectory() as raiz:
        destino = Path(raiz)
        shutil.copytree(args.dados / "raw", destino / "data/raw", ignore=shutil.ignore_patterns(".download"))
        os.environ["PIPELINE_EDUCACIONAL_DATA_ROOT"] = str(destino)
        os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
        subprocess.run([sys.executable, "-X", "utf8", str(repo / "src/pipeline.py"), "full"],
                       cwd=repo, check=True)
        verificar(repo, destino)


if __name__ == "__main__":
    main()
