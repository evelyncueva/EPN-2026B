"""Genera la curva sigmoide para el recordatorio de la diapositiva 7."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

z = np.linspace(-6, 6, 400)
fig, ax = plt.subplots(figsize=(3.1, 2.5), layout="constrained")
ax.plot(z, 1 / (1 + np.exp(-z)), color="#087f6b", linewidth=2.5)
ax.axhline(0.5, color="#12315a", linestyle=":", linewidth=0.8)
ax.axvline(0, color="#12315a", linestyle=":", linewidth=0.8)
ax.set(xlabel="Logit z", ylabel=r"Probabilidad $\hat y$", xlim=(-6, 6), ylim=(0, 1),
       xticks=[-6, 0, 6], yticks=[0, 0.5, 1], title="Sigmoide")
ax.spines[["top", "right"]].set_visible(False)
destino = Path(__file__).resolve().parent / "figuras"
fig.savefig(destino / "sigmoide.pdf", bbox_inches="tight")
fig.savefig(destino / "sigmoide.png", dpi=160, bbox_inches="tight")
plt.close(fig)
