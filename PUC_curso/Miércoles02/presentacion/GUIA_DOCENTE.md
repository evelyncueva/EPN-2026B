# Clase 15: entrenamiento de redes neuronales

Proyectar `clase15_entrenamiento.pdf`. La fuente Beamer editable es `clase15_entrenamiento.tex`.

## Propósito y recorrido

La guía `../Clase15.pdf` pide deducción de retropropagación, regularización y optimizadores.

1. Abrir con la red del martes. Pedir que sigan la ruta desde el peso de la primera conexión hasta la predicción. Distinguir la pasada hacia adelante, la pasada hacia atrás y la actualización.
2. Proyectar composición y forward pass (diapositiva 5), backward pass (6), el ejemplo 5.14 con las cadenas parciales y actividad (7), y la regla de la cadena por capas (8). Pedir que calculen las derivadas locales y el resultado en `x=1` antes de resolver en pizarra.
3. Distinguir modos directo e inverso de diferenciación automática. Transferir la regla a la neurona escalar, comprobar un paso del optimizador y mostrar `GradientTape`. Generalizar a capas y explicar gradientes pequeños.
4. Presentar SGD, momentum, RMSProp y Adam con la misma secuencia: descripción breve, ecuación y significado de cada término. En todos, `t` cuenta actualizaciones, `θ_t` agrupa pesos y sesgos, `g_t` es el gradiente promedio del lote calculado en `θ_t` y `η` es la tasa global. En momentum se usa `u_t` para el desplazamiento, evitando confundirlo con el peso `v` del ejemplo neuronal. Explicar los estados iniciales cero, las memorias `μ`, `ρ`, `β_1`, `β_2` y la estabilización con `ε`. En Adam, los sombreros corrigen la inicialización en cero y `β^t` es una potencia. Después comparar las trayectorias de los cuatro métodos para la misma pérdida cuadrática. Cada punto representa un peso tras una actualización. Preguntar qué métodos cruzan el mínimo y cómo influye la memoria del optimizador.
5. Diagnosticar sobreajuste con validación; introducir L1, L2, dropout y early stopping.
6. Experimentar con el cuaderno, elegir con validación y discutir el desempeño por clase. Cerrar con las tres preguntas de verificación y los dos casos de entrevista de `Clase15.pdf`.

Distribución orientativa: 40% retropropagación y diferenciación automática, 25% optimización y 35% regularización y laboratorio. Dentro del primer bloque, dedicar aproximadamente la mitad al grafo de MML y al ejercicio; después presentar la cadena por capas del libro. Usar la neurona como transferencia y comprobación, sin repetir la deducción. La recurrencia matricial con deltas concreta luego la misma regla.

## Integración con MML, secciones 5.6.1 y 5.6.2

Referencia: Deisenroth, Faisal y Ong, *Mathematics for Machine Learning*, copia local `../mml-book.pdf`, versión 2024-01-15, páginas impresas 159–164. El ejemplo del grafo está numerado **5.14** (figura 5.11), no simplemente 5. La fuente se identifica como ejemplo 5.14 al pie de la diapositiva del grafo.

- **§5.6.1, pp. 159–161:** la red como composición y el reaprovechamiento de derivadas entre capas se integran en las diapositivas 5 y 6 con las figuras originales 5.8 y 5.9, y en la diapositiva 8 con las ecuaciones 5.115–5.118. La ecuación 5.111 se conserva completa en la diapositiva 5. «La misma idea para muchas capas» concreta luego la cadena con deltas. La notación se compatibiliza mediante `f^l = a^(l)`, `A_(l-1) = (W^(l))^T` y `b_(l-1) = b^(l)`; no se presentan ambas deducciones por separado. MML usa pérdida cuadrática sin factor 1/2; nuestra convención conserva ese factor para simplificar las derivadas.
- **§5.6.2, pp. 161–164:** el grafo del ejemplo 5.14 se muestra junto con las ecuaciones 5.135–5.138, sin sustituir las derivadas locales: esa sustitución queda a cargo de los alumnos. Se retiran las antiguas diapositivas 7, 8 y 9 con el desarrollo resuelto y la comprobación numérica; las soluciones se conservan únicamente en notas docentes y en esta guía. La tabla de modos explica por qué una pérdida escalar con muchos parámetros favorece el modo inverso. El ejemplo escalar por sí solo no ilustra esa ventaja de coste.
- El ejemplo neuronal anterior se condensa en dos diapositivas: aplicar la regla ya obtenida y actualizar parámetros. `GradientTape` conecta con el entrenamiento de Keras. Se conservan optimizadores, regularización y práctica porque responden a los objetivos de `Clase15.pdf`.
- Se sustituye la primera pregunta de verificación por una sobre acumulación en ramas y pesos compartidos; no se añade un segundo cuestionario de regla de la cadena.

### Pizarra: ejemplo 5.14

`a=x²`, `b=exp(a)`, `c=a+b`, `d=sqrt(c)`, `e=cos(c)`, `f=d+e`.

1. Recorrer el grafo hacia adelante y guardar los valores. Preguntar qué subexpresiones se reutilizan.
2. Distinguir las derivadas locales de las parciales acumuladas `df/du`, usando la notación de las ecuaciones 5.135–5.138. Las respuestas siguientes son para la corrección docente posterior al trabajo de los alumnos.
3. Calcular `∂f/∂c=1/(2*sqrt(c))-sin(c)`, `∂f/∂b=∂f/∂c`, `∂f/∂a=∂f/∂c+(∂f/∂b)*exp(a)` y `df/dx=2*x*(∂f/∂a)`.
4. En `x=1`: `f≈1.09001221`, `∂f/∂c≈0.80454937`, `∂f/∂a≈2.99154130`, `df/dx≈5.98308260`. Calcular sin redondear los intermedios.
5. Pedir que identifiquen la ruta perdida si se omite el término `∂f/∂c` en la expresión de `∂f/∂a`. Transferir la misma suma a una neurona con dos conexiones salientes. Para la pérdida neuronal se escribe `∂ℓ/∂w`, `∂ℓ/∂b`, `∂ℓ/∂v` y `∂ℓ/∂c`, sin barras sobre las variables.

No confundir **forward pass**, que evalúa valores, con **forward-mode AD**, que propaga tangentes. AD aplica reglas de derivación a las operaciones ejecutadas con precisión de máquina; no es una expansión simbólica ni una aproximación mediante diferencias finitas. Estas últimas solo se usan como contraste numérico. El modo inverso necesita intermedios guardados o recalculados.

La demostración `GradientTape` muestra el resultado esperado `[-2, -1, -4, -2]` en orden `[w,b,v,c]`. Si TensorFlow está bloqueado en este equipo (ver `../../ENTORNO_PYTHON.md`), realizar el cálculo manual o ejecutar la demostración en el entorno docente operativo; no presentarla como una ejecución local comprobada.

## Ejemplo numérico verificable

`x=2`, `y=3`, `w=1`, `b=0`, `v=0.5`, `c=0`. Una ReLU oculta y salida lineal; pérdida `0.5*(y_hat-y)**2`.

- Forward: `z=2`, `h=2`, `y_hat=1`, pérdida 2.
- Gradientes: `dv=-4`, `dc=-2`, `dw=-2`, `db=-1`.
- Con tasa 0.1: `w=1.2`, `b=0.1`, `v=0.9`, `c=0.2`.
- Nuevo forward: `y_hat=2.45`, pérdida 0.15125.

Calcular todos los gradientes con los parámetros anteriores antes de actualizar. El factor 1/2 es una convención pedagógica distinta del MSE de Keras.

## Notebook original y adaptaciones propuestas

`../15-Entrenamiento-Redes.ipynb` se conserva intacto. Las diapositivas aportan la deducción manual; el cuaderno implementa experimentos con Keras.

- Preparación: celdas 11–13 (posición desde 1). Separar datos sin escalar en 60/20/20 antes de `StandardScaler().fit(X_train)`. Transformar validación y prueba sin reajustar.
- Regularización: celdas 16–26. Baseline, L2, dropout y parada temprana. Probar inicialmente una técnica por vez.
- Optimizadores: celdas 32–36. SGD con momentum 0.9 y tasa 0.01; Adam y RMSprop con tasa 0.001. Mantener pesos iniciales y particiones; declarar que se comparan configuraciones, no un único hiperparámetro.
- El código original grafica la época de detención de early stopping. Esa época no es necesariamente la de menor `val_loss`; marcar ambas si se muestran resultados.
- Con regularización, la pérdida reportada puede incluir penalizaciones: no comparar directamente su magnitud con la pérdida de datos de un modelo sin penalización sin explicar la diferencia.
- El CSV Pokémon requiere conexión o copia local preparada con su procedencia. Comprobar faltantes y etiquetas antes de entrenar.

## Actividad y evaluación

Registrar semilla, optimizador, tasa, regularización, mejor época de validación y métricas por clase. Repetir con varias semillas cuando el tiempo lo permita. Elegir con validación y evaluar en prueba solo al final.

La gráfica de sobreajuste es conceptual y está rotulada como tal. Regenerarla desde la raíz: `python scripts/generar_figuras_clases13_15.py`.

Para ilustrar la parada temprana, la secuencia de validación es 0.62, 0.49, 0.44, 0.46, 0.45 y 0.48. Con paciencia 3 se detiene en la época 6 y se restauran los pesos de la época 3. El cuaderno usa paciencia 20.

En las celdas 29 y 39, comparar las variantes en validación antes de abrir la prueba. La diapositiva «Del cuaderno a una decisión de validación» calcula entropía cruzada directamente sobre las predicciones para comparar también el modelo L2 sin mezclar la penalización con la pérdida de datos.

Para la siguiente clase, remitir al aula virtual. El texto de `Clase15.pdf` anuncia «Clase invertida: Redes Neuronales», mientras el enlace del documento apunta a `04Est-ArbolDecision.pdf`. Conviene confirmar allí el recurso asignado.

Compilar desde esta carpeta con dos pasadas de `pdflatex -interaction=nonstopmode -halt-on-error clase15_entrenamiento.tex`. Las gráficas nuevas son ejemplos didácticos calculados o esquemas en TikZ; los resultados empíricos se obtienen al ejecutar el cuaderno.
