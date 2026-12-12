# Guía docente · Aprendizaje automático aplicado a imágenes

Cada taller dura 180 minutos y se puede impartir por separado. Los cuadernos incluyen el repaso inicial, la agenda, las prácticas y la entrega. Las presentaciones siguen el formato Beamer de las clases 12–15. Se usa PyTorch para los ejercicios de imágenes y se conserva el ciclo predicción, pérdida y actualización estudiado con Keras.

| Taller | Presentación | Cuaderno |
|---|---|---|
| 16 · Clasificación de dígitos | [PDF](presentacion/taller16_mnist.pdf) | [MNIST](16-Taller-Imagenes-MNIST.ipynb) |
| 17 · Segmentación del bazo | [PDF](presentacion/taller17_segmentacion_tc.pdf) | [TC abdominal](17-Taller-Segmentacion-TC.ipynb) |

## Preparación antes de clase

1. Comparte los dos archivos de la sesión. En [Colab](https://colab.research.google.com/), sube el `.ipynb` desde **Archivo → Subir cuaderno** y usa una sesión Python con CPU. Ensaya en una sesión limpia con PyTorch, NumPy y Matplotlib. El taller 17 usa Torchvision compatible con PyTorch y requiere acceso a sus pesos.
2. Para MNIST, la primera celda de datos descarga `mnist.npz` (unos 11 MB). Si la conexión del aula es irregular, guarda el archivo descargado y compártelo para que cada pareja pueda subirlo a su sesión.
3. Para TC, ejecuta el taller 17 hasta el primer gráfico en modo `msd`. Si falta NiBabel, ejecuta `%pip install nibabel` en una celda de Colab antes de la preparación. Conserva `msd_bazo_128.npz` desde el panel **Archivos** y compártelo con la atribución del cuaderno. El archivo comprimido reúne hasta 120 cortes y evita que cada pareja descargue cerca de 190 MB de NIfTI. Los pesos preentrenados se descargan por separado.
4. Si las fuentes externas fallan, cambia el valor de `MODO` a `"simulado"` en la primera celda y reinicia desde el inicio. El taller 16 genera dígitos tipográficos con Pillow y el 17 usa fantomas sencillos y características fijas. Presenta las métricas como resultados de simulación. En el taller 17 conserva la explicación de transferencia de la presentación y muestra qué haría el extractor preentrenado.

## Taller 16 · Presentación y práctica

La sesión dura 180 minutos. Usa 80 para la presentación, 10 para la pausa y 90 para la práctica en parejas. Comparte la [guía de MNIST](guia_taller01/Guia_MNIST.pdf) con los estudiantes.

- **00:00–00:20.** Proyecta los dígitos de MNIST y pide dos posibles clases para un ejemplo ambiguo. Recupera logits y entropía cruzada de la clase 13, capas densas de la clase 14 y retropropagación de la clase 15. En el gráfico de la MLP, sigue el efecto de `w₁₁` sobre `h₁` y luego sobre los diez logits. Calcula las pérdidas del ejemplo con etiqueta 7.
- **00:20–00:55.** Compara los ejes de un lote MNIST con un lote RGB `(32, 3, 64, 64)`. En la convolución de ejemplo, el parche superior derecho aporta 2. Pide calcular los 80 parámetros de la primera convolución, 8 filtros con 9 pesos y un sesgo cada uno. Abre [CNN Explainer](https://poloclub.github.io/cnn-explainer/) y dedica unos cinco minutos a seguir un kernel y un máximo local.
- **00:55–01:20.** Presenta los bloques con `nn.Sequential` y el ciclo de entrenamiento. Muestra dónde se activa el aumento y cómo se usan las dos exactitudes de validación para elegir un modelo.
- **01:20–01:30.** Pausa.
- **01:30–01:50.** Las parejas abren Colab, cargan MNIST y comprueban las dimensiones de los tensores. Usa los primeros diez minutos para resolver la apertura del cuaderno y los siguientes diez para inspeccionar los datos.
- **01:50–02:10.** Las parejas entrenan la MLP y la CNN. Verifica las formas de salida, contrasta los 50 890 parámetros de la MLP con los 9 098 de la CNN y revisa la celda que compara entropía cruzada con el negativo del logaritmo de la probabilidad de la etiqueta.
- **02:10–02:30.** Señala la llamada `entrenar(crear_cnn, desplazamiento=3)`. Pide una predicción sobre el efecto del aumento, la tabla de las dos validaciones y el modelo elegido antes de la prueba.
- **02:30–02:50.** Las parejas evalúan el modelo elegido y analizan una celda fuera de la diagonal. Pide una hipótesis respaldada por las imágenes original y desplazada.
- **02:50–03:00.** Revisa la tabla de validación, las métricas de prueba y el ejemplo de error. Reserva las transformaciones adicionales para parejas que ya completaron la entrega.

## Taller 17 · Pistas para conducir la práctica

- **00:00–00:55.** Muestra las dos ventanas del mismo corte y localiza el bazo con la máscara. Pide a los grupos que expliquen qué información se filtraría con un reparto por cortes. Usa el ejemplo de dos cortes vecinos del mismo paciente.
- **00:55–01:25.** En modo real, los primeros siete módulos de MobileNetV2 producen mapas de 32 canales y 16 × 16 posiciones. Señala que una convolución de la cabeza recibe esos mapas y que la comparación con la máscara ocurre a 128 × 128. Pide que localicen la instrucción que congela los pesos.
- **01:25–01:35.** Pausa.
- **01:35–02:05.** Calcula el Dice del ejemplo en la pizarra, 16/22 ≈ 0.73. Revisa el porcentaje de fondo de la máscara vacía y compara con Dice. La entropía cruzada ponderada se usa para entrenar. El Dice por paciente se usa para decidir el umbral.
- **02:05–02:35.** Usa el caso con más píxeles erróneos como apertura. Pide que distingan falso positivo de falso negativo y discutan cuándo una máscara fija puede superar a una cabeza aprendida en una muestra pequeña.
- **02:35–03:00.** Revisa el umbral, la tabla por paciente, un error localizado y los límites del muestreo. Dos casos de prueba permiten discutir diferencias entre ejemplos. La evaluación se limita a cortes seleccionados de 128 × 128.

## Criterios de evaluación

Asigna hasta 2 puntos por criterio en cada taller. Otorga 2 con evidencia correcta y explicación, 1 con evidencia o explicación parcial y 0 si falta.

| Criterio | Taller 16 | Taller 17 |
|---|---|---|
| Datos | Forma de entrada, rango y etiqueta correctos | Ventana, máscara y partición por paciente |
| Experimento | Comparación controlada de las CNN | Extractor congelado y línea base adecuada |
| Evaluación | Elección en validación y dos resultados de prueba | Umbral en validación, Dice por caso y falsos positivos de fondo |
| Interpretación | Confusión analizada con imágenes pareadas | Fallo localizado y límites de la muestra |

## Editar las presentaciones

Desde `TalleresImagenes/presentacion/`, ejecuta `pdflatex -interaction=nonstopmode -halt-on-error taller16_mnist.tex` dos veces. Repite con `taller17_segmentacion_tc.tex`. Ambos archivos usan `estilo_talleres.tex`. La diapositiva inicial de MNIST toma los ejemplos de la figura 10.3 del [libro del curso](../Miércoles02/mml-book.pdf#page=326).
