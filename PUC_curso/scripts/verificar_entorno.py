"""Comprueba imports, entrenamiento mínimo y codificación HTML5 de una animación."""

import argparse
import shutil

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import nbconvert
import nbformat
import numpy as np
import pandas as pd
import sklearn


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sin-tensorflow", action="store_true",
                        help="Comprobar Jupyter y animaciones sin importar TensorFlow.")
    args = parser.parse_args()
    for nombre, modulo in [("NumPy", np), ("pandas", pd), ("scikit-learn", sklearn),
                            ("Matplotlib", matplotlib),
                            ("nbconvert", nbconvert), ("nbformat", nbformat)]:
        print(f"{nombre}: {modulo.__version__}")
    assert shutil.which("ffmpeg"), "FFmpeg no está en PATH; activar el entorno Conda."
    if not args.sin_tensorflow:
        import tensorflow as tf

        print(f"TensorFlow: {tf.__version__}")
        tf.keras.utils.set_random_seed(42)
        model = tf.keras.Sequential([
            tf.keras.layers.Input(shape=(2,)),
            tf.keras.layers.Dense(4, activation="tanh"),
            tf.keras.layers.Dense(1, activation="sigmoid"),
        ])
        model.compile(optimizer="adam", loss="binary_crossentropy")
        x = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=np.float32)
        y = np.array([0, 1, 1, 1], dtype=np.float32)
        history = model.fit(x, y, epochs=2, verbose=0)
        assert np.isfinite(history.history["loss"]).all()
        print("OK: entrenamiento Keras.")
    fig, ax = plt.subplots(figsize=(2, 2))
    line, = ax.plot([0, 1], [0, 1])

    def actualizar(frame):
        line.set_ydata([0, frame / 2])
        return line,

    animation = FuncAnimation(fig, actualizar, frames=3, interval=100)
    html = animation.to_html5_video()
    assert "<video" in html and "base64" in html
    plt.close(fig)
    print("OK: animación HTML5 con FFmpeg.")


if __name__ == "__main__":
    main()
