"""Diagrama vectorial del ejemplo binario; genera PDF y PNG sin compilar."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Ellipse, Polygon
import numpy as np


DESTINO = Path(__file__).resolve().parent / "figuras"
AZUL, VERDE, NARANJA = "#12315a", "#087f6b", "#d65324"


def main():
    fig, ax = plt.subplots(figsize=(15, 5))
    ax.set(xlim=(-0.2, 15.1), ylim=(-0.4, 5))
    ax.axis("off")

    def texto(x, y, s, **kwargs):
        ax.text(x, y, s, ha="center", va="center", color=AZUL,
                fontsize=12, **kwargs)

    def caja(x, ancho, titulo, contenido, color, y=2.05, alto=1.75):
        ax.add_patch(FancyBboxPatch((x, y), ancho, alto,
            boxstyle="round,pad=0.03,rounding_size=0.08",
            facecolor=color, edgecolor=AZUL, linewidth=1.2))
        texto(x + ancho / 2, y + alto + 0.3, titulo, fontweight="bold")
        if contenido:
            texto(x + ancho / 2, y + alto / 2, contenido)

    def flecha(inicio, fin, color=AZUL):
        ax.annotate("", xy=fin, xytext=inicio,
                    arrowprops={"arrowstyle": "-|>", "color": color, "lw": 1.6})

    caja(0, 2, "Entrada", "", "#f3eee9")
    # Icono original construido con primitivas vectoriales, sin editar la referencia.
    ax.add_patch(Polygon([[0.45, 3.25], [0.12, 3.48], [0.22, 2.65], [0.65, 2.9]], color="#6e4c38"))
    ax.add_patch(Polygon([[1.55, 3.25], [1.88, 3.48], [1.78, 2.65], [1.35, 2.9]], color="#6e4c38"))
    ax.add_patch(Ellipse((1, 2.99), 1.22, 1.14, color="#ba8b5f"))
    ax.add_patch(Ellipse((1, 2.72), 0.68, 0.45, color="#f2e3ce"))
    for x in [0.73, 1.27]:
        ax.add_patch(Circle((x, 3.12), 0.065, color=AZUL))
    ax.add_patch(Ellipse((1, 2.83), 0.2, 0.13, color=AZUL))
    texto(1, 2.23, "Imagen de un perro")
    caja(2.55, 1.9, "Modelo", "", "#e8f2ee")
    for layer, ys in enumerate([[2.6, 3.25], [2.4, 2.93, 3.46], [2.93]]):
        xpos = 2.9 + layer * 0.6
        if layer:
            anteriores = [[2.6, 3.25], [2.4, 2.93, 3.46]][layer - 1]
            for ya in anteriores:
                for yb in ys:
                    ax.plot([xpos - 0.6, xpos], [ya, yb], color="#9bb8b0", lw=0.9)
        for y in ys:
            ax.add_patch(Circle((xpos, y), 0.11, facecolor="white", edgecolor=VERDE, zorder=4))
    caja(5, 1.35, "Puntaje (logit)", "$z=3.2$", "#e5edf5")
    caja(6.9, 2.75, "Activación sigmoide", r"$\hat y=\frac{1}{1+e^{-z}}$", "#f7f1cb")
    caja(10.2, 1.85, "Probabilidad", r"$\hat y=0.961$", "#dceee8")
    caja(13, 1.65, "Etiqueta real", "$y=1$\n(perro)", "#f7e3da")
    for inicio, fin in [(2, 2.55), (4.45, 5), (6.35, 6.9), (9.65, 10.2)]:
        flecha((inicio + 0.07, 2.93), (fin - 0.07, 2.93))
    texto(13.825, 1.75, "Dato conocido", style="italic")
    ax.add_patch(FancyBboxPatch((8.8, 0.15), 5.85, 1.05,
        boxstyle="round,pad=0.03,rounding_size=0.08",
        facecolor="#f7f1cb", edgecolor=NARANJA))
    texto(11.725, 0.85, "Comparar predicción y etiqueta: BCE", fontweight="bold")
    texto(11.725, 0.45, r"$\ell(1,\hat y)=-\log(\hat y)\approx 0.040$")
    flecha((11.125, 2), (10.8, 1.25), NARANJA)
    flecha((13.825, 1.55), (13.1, 1.25), NARANJA)
    texto(4.15, 0.95, "¿Qué ocurre si la red se equivoca con confianza?", fontweight="bold")
    texto(4.15, 0.43, r"Mismo perro: $\hat y=0.039\;\Rightarrow\;\ell\approx3.24$")
    texto(7.3, -0.16, "Entrenar: ajustar pesos y sesgos para reducir la pérdida.", fontweight="bold")
    p = 1 / (1 + np.exp(-3.2))
    assert np.isclose(-np.log(p), 0.0399533)
    DESTINO.mkdir(exist_ok=True)
    fig.savefig(DESTINO / "motivacion_clasificacion.pdf", bbox_inches="tight")
    fig.savefig(DESTINO / "motivacion_clasificacion.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
