"""Compila os três manuscritos sem deixar arquivos auxiliares nas pastas dos artigos."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

RAIZ = Path(__file__).resolve().parents[1]


def manuscritos():
    for numero in range(1, 4):
        pasta, = RAIZ.glob(f"artigo_{numero:02d}_*")
        yield pasta / f"Artigo {numero}.pdf"


def executar(pasta, *comando):
    processo = subprocess.run(comando, cwd=pasta, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if processo.returncode:
        raise RuntimeError(processo.stdout[-3000:].decode("utf-8", errors="replace"))


def compilar(destino, trabalho):
    trabalho.mkdir()
    origem = destino.parent
    entradas = [origem / "main.tex", origem / "referencias.bib", RAIZ / "abntex2-alf.bst",
                *origem.glob("fig_*.pdf"), *origem.glob("fluxo_*.tex")]
    for entrada in entradas:
        shutil.copyfile(entrada, trabalho / entrada.name)
    latex = ("pdflatex", "-halt-on-error", "-interaction=nonstopmode", "main.tex")
    executar(trabalho, *latex)
    executar(trabalho, "bibtex", "main")
    executar(trabalho, *latex)
    executar(trabalho, *latex)
    for _ in range(2):
        log = (trabalho / "main.log").read_text(encoding="utf8", errors="replace")
        if "Rerun to get cross-references right" not in log:
            break
        executar(trabalho, *latex)
    for ext in ("log", "blg"):
        log = (trabalho / f"main.{ext}").read_text(encoding="utf-8", errors="replace")
        for linha in log.splitlines():
            if re.search(r"Warning|Overfull|Underfull|undefined", linha):
                raise RuntimeError(f"{destino.name} — {linha}")
    return trabalho / "main.pdf"


def main():
    with tempfile.TemporaryDirectory() as temp:
        prontos = {pdf: compilar(pdf, Path(temp) / pdf.parent.name) for pdf in manuscritos()}
        for destino, gerado in prontos.items():
            shutil.copyfile(gerado, destino)
            print(destino.relative_to(RAIZ))


if __name__ == "__main__":
    main()
