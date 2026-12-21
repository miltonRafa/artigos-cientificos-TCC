"""Compara a Gold urbana com o experimento histórico e a planilha do IDEB."""
import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd

PASTA = Path(__file__).resolve().parent
CHAVE = ["ano", "uf", "etapa", "disciplina"]
ETAPAS = {"ANOS_INICIAIS": "AI", "ANOS_FINAIS": "AF"}


def confrontar(gold, resultados):
    manifesto = json.loads((gold / "publicacao.json").read_text(encoding="utf8"))
    nome = "fatos/fato_saeb.parquet"
    with (gold / nome).open("rb") as arquivo:
        if hashlib.file_digest(arquivo, "sha256").hexdigest() != manifesto["arquivos"][nome]:
            raise ValueError("SAEB da Gold diverge do manifesto.")
    publicado = pd.read_parquet(gold / nome)
    if set(publicado.REDE) != {"PUBLICA"}:
        raise ValueError("Rede inesperada")
    publicado.columns = publicado.columns.str.lower()
    publicado["etapa"] = publicado.etapa.map(ETAPAS)
    base = pd.read_csv(resultados / "localizacao_pesos.csv")
    antigas = pd.read_csv(resultados / "edicoes_2007_2009.csv")
    if len(base) != 972 or len(antigas) != 216 or len(publicado) != 972:
        raise ValueError("Cobertura incompleta.")
    d = base[CHAVE + ["arquivo_saeb", "aba_saeb", "celula_saeb", "saeb",
                      "celula_urbana", "saeb_urbano", "aba_ideb", "celula_ideb", "ideb"]]
    d = d.merge(antigas, on=CHAVE + ["aba_ideb", "celula_ideb", "ideb"], how="left",
                validate="1:1", suffixes=("", "_edicoes"))
    d = d.merge(publicado[CHAVE + ["proficiencia"]], on=CHAVE, validate="1:1")
    inicio = d.ano.isin([2007, 2009])
    if len(d) != 972 or not inicio.equals(d.portal.notna()) or (
        d.loc[inicio, "saeb_urbano"] != d.loc[inicio, "saeb_edicoes"]
    ).any():
        raise ValueError("Divergência entre os dois experimentos ou chaves ausentes.")
    d["aba_publicada"] = d.aba_saeb.mask(inicio, "Estados")
    d["celula_publicada"] = d.celula_portal.fillna(d.celula_urbana)
    if (d.proficiencia.round(2) != d.portal.fillna(d.saeb_urbano).round(2)).any():
        raise ValueError("A publicação não reproduz as células urbanas escolhidas.")
    d["coincide"] = d.proficiencia.round(2) == d.ideb.round(2)
    campos = CHAVE + ["arquivo_saeb", "aba_saeb", "celula_saeb", "saeb", "celula_urbana",
                      "saeb_urbano", "aba_publicada", "celula_publicada", "proficiencia",
                      "aba_ideb", "celula_ideb", "ideb", "coincide"]
    return d[campos].rename(columns={"aba_saeb": "aba_historica", "celula_saeb": "celula_total",
                                    "saeb": "total_historico", "celula_urbana": "celula_urbana_historica",
                                    "saeb_urbano": "urbana_historica", "proficiencia": "urbana_publicada"})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", type=Path, required=True)
    parser.add_argument("--resultados", type=Path, required=True)
    args = parser.parse_args()
    painel = confrontar(args.gold, args.resultados)
    painel.to_csv(PASTA / "concordancia_saeb_ideb.csv", index=False, float_format="%.2f")
    print(painel.groupby("ano").coincide.sum())
