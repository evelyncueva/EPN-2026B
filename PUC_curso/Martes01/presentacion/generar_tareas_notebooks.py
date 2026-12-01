"""Cuatro ilustraciones de las tareas; no son resultados de modelos entrenados."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

DESTINO = Path(__file__).resolve().parent / "figuras"
AZUL, VERDE, NARANJA = "#12315a", "#087f6b", "#d65324"
plt.rcParams.update({"font.size": 11, "text.color": AZUL,
                     "axes.labelcolor": AZUL, "axes.titlecolor": AZUL,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "pdf.fonttype": 42})


def guardar(fig, nombre):
    DESTINO.mkdir(exist_ok=True)
    fig.savefig(DESTINO / f"tarea_{nombre}.pdf", bbox_inches="tight")
    fig.savefig(DESTINO / f"tarea_{nombre}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def main():
    rng = np.random.default_rng(42)
    fig, ax = plt.subplots(figsize=(5.5, 2.6), layout="constrained")
    x = np.linspace(-2, 2, 30)
    ax.scatter(x, x ** 2 + rng.normal(0, 0.18, len(x)), color=AZUL, s=15)
    xx = np.linspace(-2, 2, 200)
    ax.plot(xx, xx ** 2, color=VERDE, lw=2, label="Relación objetivo")
    ax.set(xlabel="Entrada x", ylabel="Salida numérica y",
           title="14-1 · Regresión: aproximar una curva")
    ax.legend(fontsize=8)
    guardar(fig, "regresion")

    fig, ax = plt.subplots(figsize=(5.5, 2.6), layout="constrained")
    for clase, radio, color in [(0, 0.3, VERDE), (1, 1.0, NARANJA)]:
        theta = rng.uniform(0, 2 * np.pi, 80)
        r = radio + rng.normal(0, 0.06, 80)
        ax.scatter(r * np.cos(theta), r * np.sin(theta), s=12, color=color,
                   label=f"Clase {clase}")
    ax.set(xlabel="Entrada x₁", ylabel="Entrada x₂", aspect="equal",
           title="14-2 · Binaria: distinguir dos clases")
    ax.legend(loc="upper left", bbox_to_anchor=(1, 1), fontsize=8)
    guardar(fig, "binaria")

    fig, ax = plt.subplots(figsize=(5.5, 2.6), layout="constrained")
    for clase, centro, color in [(0, (-1.2, -0.7), VERDE),
                                  (1, (1.3, -0.5), NARANJA),
                                  (2, (0, 1.4), AZUL)]:
        puntos = rng.normal(centro, 0.5, size=(40, 2))
        ax.scatter(*puntos.T, s=12, color=color, label=f"Clase {clase}")
    ax.set(xlabel="Entrada x₁", ylabel="Entrada x₂",
           title="14-3 · Multiclase: elegir entre tres categorías")
    ax.legend(loc="upper left", bbox_to_anchor=(1, 1), fontsize=8)
    guardar(fig, "multiclase")

    fig, ax = plt.subplots(figsize=(5.5, 2.6), layout="constrained")
    ax.set(xlim=(0, 10), ylim=(0, 4))
    ax.axis("off")
    ax.set_title("14-4 · Caso Pokémon: predecir Stage")

    def caja(x, y, w, h, texto, color):
        ax.add_patch(FancyBboxPatch((x, y), w, h,
            boxstyle="round,pad=0.05", facecolor=color, edgecolor=AZUL))
        ax.text(x + w / 2, y + h / 2, texto, ha="center", va="center", fontsize=9)

    caja(0.15, 0.45, 3.3, 2.9,
         "6 atributos del Pokémon\n\nAttack · Defense · Speed\nSp. Atk · Sp. Def · HP", "#e8edf4")
    caja(4.3, 1.3, 1.6, 1.2, "Red\nneuronal", "#deeee8")
    for y, etapa in [(2.7, 1), (1.55, 2), (0.4, 3)]:
        caja(7.2, y, 2.4, 0.75, f"Etapa {etapa}", "#fae9de")
        ax.annotate("", xy=(7.1, y + 0.375), xytext=(6, 1.9),
                    arrowprops={"arrowstyle": "->", "color": AZUL})
    ax.annotate("", xy=(4.2, 1.9), xytext=(3.5, 1.9),
                arrowprops={"arrowstyle": "->", "color": AZUL})
    ax.text(6.95, 0.05, "Una clase predicha por observación", ha="center", fontsize=9)
    guardar(fig, "pokemon")


if __name__ == "__main__":
    main()
