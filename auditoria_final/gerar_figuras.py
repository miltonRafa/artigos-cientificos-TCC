"""Figuras vetoriais dos artigos 1 e 3 a partir dos CSV. Requer matplotlib e pandas."""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
A1 = RAIZ / "artigo_01_engenharia_de_dados"
A3 = RAIZ / "artigo_03_indicadores_educacionais"
AZUL, COBRE, TINTA, CINZA = "#005e71", "#b4481b", "#152c3e", "#d3dfe3"
ETAPAS = [("ANOS_INICIAIS", "Anos Iniciais"), ("ANOS_FINAIS", "Anos Finais")]
mpl.rcParams.update({
    "pdf.fonttype": 42, "font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.edgecolor": CINZA, "axes.axisbelow": True,
    "axes.titleweight": "bold", "axes.titlesize": 10, "axes.labelcolor": TINTA,
    "axes.titlecolor": TINTA, "text.color": TINTA, "xtick.color": TINTA, "ytick.color": TINTA,
    "xtick.major.size": 0, "ytick.major.size": 0, "legend.frameon": False,
})


def salvar(fig, arquivo):
    fig.savefig(arquivo, bbox_inches="tight", pad_inches=0.04, metadata={"CreationDate": None})
    plt.close(fig)


def discrepancias():
    dados = pd.read_csv(A1 / "comparacao_saeb.csv")
    fig, ax = plt.subplots(figsize=(6.1, 2.7))
    grupos = ["AI_LP", "AI_MT", "AF_LP", "AF_MT"]
    for linha, nome in enumerate(grupos):
        bloco = dados.loc[dados.METRICA == nome].sort_values("DIFERENCA")
        # Empilha pontos próximos verticalmente sem deslocar a coordenada medida.
        faixas = []
        for valor in bloco.DIFERENCA:
            nivel = next((n for n, x in enumerate(faixas) if valor - x > 0.14), len(faixas))
            if nivel == len(faixas):
                faixas.append(valor)
            else:
                faixas[nivel] = valor
            ax.scatter(valor, linha + 0.29 - nivel * 0.135, s=20, zorder=3,
                       c=AZUL if valor >= 0 else COBRE, edgecolor="white", linewidth=0.35)
        extremo = bloco.iloc[-1]
        ax.text(extremo.DIFERENCA + 0.1, linha + 0.29, extremo.UF, va="center", fontsize=8)
    ax.set_yticks(range(4), ["5º ano · Português", "5º ano · Matemática",
                             "9º ano · Português", "9º ano · Matemática"])
    ax.set(xlim=(-0.55, 6.72), ylim=(3.55, -0.64), xticks=range(7))
    ax.axvline(0, color=TINTA, linewidth=0.9)
    ax.grid(axis="x", color=CINZA, linewidth=0.55)
    ax.set_xlabel("Média escolar ponderada menos valor oficial da UF (pontos)", labelpad=7)
    salvar(fig, A1 / "fig_diferencas.pdf")


def trajetorias():
    dados = pd.read_csv(A3 / "dispersao_tdi.csv")
    fig, axs = plt.subplots(1, 2, figsize=(6.55, 2.85), sharey=True)
    fig.subplots_adjust(wspace=0.20)
    for ax, (etapa, titulo) in zip(axs, ETAPAS):
        d = dados[dados.etapa == etapa].sort_values("ano")
        x = d.ano.to_numpy()
        ax.fill_between(x, d.q1.to_numpy(), d.q3.to_numpy(), color="#c0e1e5")
        ax.plot(x, d.mediana, color=AZUL, linestyle="--", linewidth=1.25)
        ax.plot(x, d.media, color=COBRE, marker="o", markersize=3.4, linewidth=1.5)
        ax.set(xlim=(2006.7, 2023.3), ylim=(0, 60), xticks=range(2007, 2024, 4))
        ax.grid(axis="y", color=CINZA, linewidth=0.6)
        ax.set_title(titulo, loc="left")
    axs[0].set_ylabel("Distorção idade-série (%)")
    fig.legend([axs[0].lines[1], axs[0].lines[0], Patch(color="#c0e1e5")],
               ["Média", "Mediana", "Do 1º ao 3º quartil"], ncol=3,
               loc="upper center", bbox_to_anchor=(0.51, 0.017))
    salvar(fig, A3 / "fig_tdi.pdf")


def mudancas():
    dados = pd.read_csv(A3 / "mudancas_uf.csv")
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 5.45))
    fig.subplots_adjust(wspace=0.23)
    estilos = [("o", AZUL, "IDEB subiu"), ("s", "#536371", "IDEB estável"),
               ("v", COBRE, "IDEB caiu")]
    for ax, (etapa, titulo) in zip(axs, ETAPAS):
        d = dados[dados.etapa == etapa].sort_values("UF")
        ax.set_yticks(range(27), d.UF, fontsize=8.2)
        ax.set(xlim=(-14.1, 8.7), ylim=(26.7, -0.7), xticks=range(-12, 9, 4))
        ax.set_title(titulo, loc="left")
        ax.grid(axis="x", color=CINZA, linewidth=0.6)
        ax.axvline(0, color=TINTA, linewidth=0.9)
        for i, r in enumerate(d.itertuples()):
            marker, cor, _ = estilos[0 if r.IDEB > 0 else 1 if r.IDEB == 0 else 2]
            ax.plot([0, r.MT], [i, i], color="#8da4ad", linewidth=1)
            ax.scatter(r.MT, i, c=cor, marker=marker, s=23, zorder=3)
    fig.text(0.51, 0.035, "Variação da proficiência média em Matemática (pontos)", ha="center")
    fig.legend(handles=[Line2D([], [], linestyle="", marker=m, color=cor, label=nome)
                        for m, cor, nome in estilos], loc="upper center",
               bbox_to_anchor=(0.5, 0.02), ncol=3, handletextpad=0.3)
    salvar(fig, A3 / "fig_mudancas.pdf")


if __name__ == "__main__":
    discrepancias()
    trajetorias()
    mudancas()
