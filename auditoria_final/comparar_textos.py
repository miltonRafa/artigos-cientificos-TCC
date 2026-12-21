"""Compare sequências literais nas versões em PDF. Requer pdftotext (Poppler ou MiKTeX)."""
import argparse
import hashlib
import itertools
import re
import subprocess
import unicodedata
from pathlib import Path

if __package__:
    from .compilar_artigos import manuscritos
else:
    from compilar_artigos import manuscritos

SHA256_TCC = "f6fa886d7dc9bdf12e0d6fe96cf9c83d9cfe18a8d64aea212e0452b215df7fc7"


def tokens(texto):
    texto = re.sub(r"(?<=\w)-[ \t]*\r?\n[ \t]*(?=\w)", "", texto)
    texto = unicodedata.normalize("NFKD", texto.casefold())
    return re.findall(r"[a-z0-9]+", "".join(c for c in texto if not unicodedata.combining(c)))


def extrair(pdf):
    dados = subprocess.check_output(["pdftotext", "-layout", "-enc", "UTF-8", str(pdf), "-"])
    return dados.decode("utf-8").replace("\r", "").split("\f")


def corpo_artigo(paginas):
    texto = "\n".join(paginas)
    inicio = re.search(r"(?im)^\s*1\s+Introdução\s*$", texto)
    fim = re.search(r"(?im)^\s*Referências\s*$", texto)
    if not inicio or not fim:
        raise ValueError("Delimitadores de introdução e referências ausentes")
    return tokens(texto[inicio.end():fim.start()])


def comparar(a, b, largura=8):
    indice = {}
    for j in range(len(b) - largura + 1):
        indice.setdefault(tuple(b[j:j + largura]), []).append(j)
    cobertos = set()
    maior = []
    for i in range(len(a) - largura + 1):
        for j in indice.get(tuple(a[i:i + largura]), ()):
            if i and j and a[i - 1] == b[j - 1]:
                continue
            tamanho = largura
            while (
                i + tamanho < len(a)
                and j + tamanho < len(b)
                and a[i + tamanho] == b[j + tamanho]
            ):
                tamanho += 1
            cobertos.update(range(i, i + tamanho))
            if tamanho > len(maior):
                maior = a[i:i + tamanho]
    return len(cobertos), len(maior), " ".join(maior)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tcc", type=Path)
    args = parser.parse_args()
    if hashlib.sha256(args.tcc.read_bytes()).hexdigest() != SHA256_TCC:
        parser.error("O arquivo difere da versão pós-banca usada para definir os intervalos.")
    paginas = extrair(args.tcc)
    artigos = {
        f.parent.name[:9]: corpo_artigo(extrair(f))
        for f in manuscritos() if f.is_file()
    }
    if len(artigos) != 3:
        parser.error("São necessários os três PDFs dos artigos.")
    # Corpo e apêndices separados para impedir correspondências artificiais na junção.
    tcc = [tokens("\n".join(paginas[24:80])), tokens("\n".join(paginas[86:111]))]
    for nome, dados in artigos.items():
        for parte, trecho in zip(("corpo", "apêndices"), tcc):
            print(nome, "x TCC", parte, len(dados), *comparar(dados, trecho), sep="\t")
    for (n1, a), (n2, b) in itertools.combinations(artigos.items(), 2):
        print(n1, "x", n2, len(a), *comparar(a, b), sep="\t")
