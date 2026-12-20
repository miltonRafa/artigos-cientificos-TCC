import argparse
from pathlib import Path

import pandas as pd


UFS = frozenset(
    "AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO".split()
)


COLUNAS_RESULTADO = [
    "INDICADOR",
    "VARIAVEL",
    "ANO",
    "ETAPA",
    "SUBGRUPO",
    "N_UFS",
    "MEDIA_UF",
    "MEDIANA_UF",
    "MINIMO_UF",
    "UF_MINIMO",
    "MAXIMO_UF",
    "UF_MAXIMO",
    "AMPLITUDE_UF",
]


def resumir_grupo(grupo, *, indicador, variavel, ano, etapa, subgrupo):
    if "UF" not in grupo.columns or variavel not in grupo.columns:
        raise ValueError("O grupo precisa conter UF e a variável analisada.")
    if grupo["UF"].isna().any() or grupo["UF"].duplicated().any():
        raise ValueError("Cada grupo anual deve conter uma linha por UF.")
    valores = pd.to_numeric(grupo[variavel], errors="raise")
    if valores.isna().any():
        raise ValueError("A variável analisada contém valores ausentes.")
    observadas = set(grupo["UF"])
    if observadas != UFS:
        raise ValueError(
            f"{indicador} {ano} {etapa}: cobertura de UFs divergente. "
            f"Ausentes: {sorted(UFS - observadas)}. "
            f"Inesperadas: {sorted(map(str, observadas - UFS))}."
        )

    minimo = float(valores.min())
    maximo = float(valores.max())
    ufs_minimo = sorted(
        grupo.loc[valores.eq(minimo), "UF"].astype(str)
    )
    ufs_maximo = sorted(
        grupo.loc[valores.eq(maximo), "UF"].astype(str)
    )

    return {
        "INDICADOR": indicador,
        "VARIAVEL": variavel,
        "ANO": int(ano),
        "ETAPA": etapa,
        "SUBGRUPO": subgrupo,
        "N_UFS": len(observadas),
        "MEDIA_UF": float(valores.mean()),
        "MEDIANA_UF": float(valores.median()),
        "MINIMO_UF": minimo,
        "UF_MINIMO": "; ".join(ufs_minimo),
        "MAXIMO_UF": maximo,
        "UF_MAXIMO": "; ".join(ufs_maximo),
        "AMPLITUDE_UF": maximo - minimo,
    }


def resumir_fato(df, *, indicador, variavel, dimensoes):
    chaves = ["ANO", "UF", "ETAPA", *dimensoes]
    ausentes = set(chaves + [variavel]) - set(df.columns)
    if ausentes:
        raise ValueError(
            f"{indicador}: colunas ausentes: {sorted(ausentes)}."
        )
    if df.duplicated(chaves).any():
        raise ValueError(f"{indicador}: duplicidade no grão anual por UF.")

    resultados = []
    agrupadores = ["ANO", "ETAPA", *dimensoes]
    for chave, grupo in df.groupby(agrupadores, sort=True, dropna=False):
        if not isinstance(chave, tuple):
            chave = (chave,)
        metadados = dict(zip(agrupadores, chave))
        subgrupo = " / ".join(
            str(metadados[coluna]) for coluna in dimensoes
        )
        resultados.append(
            resumir_grupo(
                grupo,
                indicador=indicador,
                variavel=variavel,
                ano=metadados["ANO"],
                etapa=metadados["ETAPA"],
                subgrupo=subgrupo,
            )
        )
    return resultados


def gerar_resultados(gold_dir):
    gold_dir = Path(gold_dir)
    fatos = [
        ("tdi", "TDI", "TDI", []),
        ("ideb", "IDEB", "IDEB", []),
        ("saeb", "SAEB", "PROFICIENCIA", ["DISCIPLINA"]),
        ("rendimento", "RENDIMENTO", "VALOR", ["INDICADOR"]),
    ]
    resultados = []
    for nome_arquivo, indicador, variavel, dimensoes in fatos:
        caminho = gold_dir / f"fato_{nome_arquivo}.parquet"
        if not caminho.is_file():
            raise FileNotFoundError(f"Fato Gold ausente: {caminho}")
        df = pd.read_parquet(caminho)
        resultados.extend(
            resumir_fato(
                df,
                indicador=indicador,
                variavel=variavel,
                dimensoes=dimensoes,
            )
        )
    return pd.DataFrame(resultados, columns=COLUNAS_RESULTADO)


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Calcula estatísticas anuais descritivas entre UFs a partir "
            "das fatos Gold."
        )
    )
    parser.add_argument(
        "--gold-dir",
        type=Path,
        required=True,
        help="Diretório que contém fato_tdi, fato_ideb, fato_saeb e fato_rendimento.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("resultados_descritivos.csv"),
        help="CSV de saída (padrão: resultados_descritivos.csv).",
    )
    args = parser.parse_args()

    resultados = gerar_resultados(args.gold_dir)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    resultados.to_csv(
        args.output,
        index=False,
        float_format="%.8f",
        encoding="utf-8",
    )
    print(f"Geradas {len(resultados)} linhas: {args.output.resolve()}")


if __name__ == "__main__":
    main()
