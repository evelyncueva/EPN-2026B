# Figuras del taller 02

Las seis imágenes PNG se generan con `../../generar_figuras_taller02.py`, usando NumPy y Matplotlib, con semilla 26.

- `entrada_mascara.png`: fantoma, etiqueta y contorno alineados.
- `tipos_segmentacion.png`: dos objetos de una clase; comparación semántica e instancias.
- `activaciones.png`: funciones ReLU y sigmoide.
- `probabilidad.png`: mapa ilustrativo, umbral y referencia.
- `dice_ejemplo.png`: ejemplo exacto de 12 píxeles reales, 10 predichos y 8 compartidos.
- `errores.png`: máscara ilustrativa y localización de FP/FN.

Son esquemas originales del material docente. Los fantomas no son TC reales; las máscaras predichas y probabilidades son construcciones didácticas, no resultados de una red. La presentación lo indica en las diapositivas correspondientes. Los diagramas de U-Net, concatenación, entrenamiento y nnU-Net se dibujan directamente en LaTeX/TikZ.

Para regenerarlas desde la raíz del curso:

```powershell
python TalleresImagenes/presentacion/generar_figuras_taller02.py
```
