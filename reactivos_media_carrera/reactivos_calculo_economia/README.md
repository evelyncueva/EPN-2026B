# Cálculo Diferencial — Economía 2026-B

Preparado el 3 de diciembre de 2026 para atender el memorando EPN-DM-2026-1014-M (24 de noviembre, p. 1). Entrega solicitada: cuatro reactivos a José Fernando Ramírez Álvarez, jose.ramirez@epn.edu.ec, hasta el 3 de diciembre de 2026.

## Comparación y selección

El encargo de octubre (`../quipux.pdf`, p. 1) solicita diez preguntas con cuatro alternativas y una respuesta correcta. El encargo de Economía solicita cuatro y el alcance adjunto (pp. 2–3) añade niveles básico, medio y alto, tres minutos por pregunta en promedio y resolución sin formularios. No exige contextualización económica. El alcance (p. 1) contempla el uso de reactivos previamente empleados y validados; esta selección conserva preguntas existentes, pero no se dispone de evidencia de validación empírica del banco.

La tabla del alcance agrupa Cálculo Diferencial e Integral. La designación individual pide expresamente cuatro reactivos de Cálculo Diferencial; se sigue esa designación. No se adjuntó un programa específico de Economía que permita certificar la equivalencia completa con MATD124.

| Nuevo | Original MATD124 | Tema | Dificultad estimada | Clave |
|---|---|---|---|---|
| 1 | 5 | Continuidad | Básico | B |
| 2 | 8 | Derivación implícita | Medio | C |
| 3 | 9 | Extremos y signo de la derivada | Medio | B |
| 4 | 6 | Existencia y unicidad de un cero | Alto | D |

Se conservan literalmente los enunciados, las alternativas y las justificaciones de la propuesta MATD124. La cuarta pregunta combina valor intermedio y monotonía para justificar existencia y unicidad. Los niveles son relativos a esta selección y no están calibrados empíricamente. Tiempo orientativo total: 12 minutos, pendiente de comprobación con estudiantes.

## Archivos y regeneración

- `ReactivosCalculoEconomiaMoodle.pdf`: revisión con el mismo paquete y formato Moodle del banco anterior; muestra las respuestas correctas. Su fuente es `ReactivosCalculoEconomiaMoodle.tex`, generada también por el script. Reutiliza los paquetes de `../reactivos_calculo/`, por lo que ambas carpetas deben conservarse juntas. Compilar con `pdflatex -interaction=nonstopmode -halt-on-error ReactivosCalculoEconomiaMoodle.tex`. La compilación produce además `ReactivosCalculoEconomiaMoodle-moodle.xml`; importar solo uno de los XML para evitar duplicados.

- `ReactivosCalculoEconomia2026B.pdf`: revisión docente, tres páginas, con clave y justificaciones.
- `ReactivosCalculoEconomia2026B_estudiantes.pdf`: dos páginas, sin clave ni justificaciones.
- Los `.tex` correspondientes son las fuentes editables generadas.
- `ReactivosCalculoEconomia2026B.xml`: cuatro preguntas de selección única para Moodle, con una opción al 100 % por pregunta. Debe comprobarse su vista previa al importarlo; no se ha probado en una instancia de Moodle.
- `generar_economia.py`: selección reproducible desde `../reactivos_calculo/propuesta_reactivos_MATD124.tex`; requiere Python 3 sin dependencias externas.

Desde esta carpeta, con Python 3 y MiKTeX o TeX Live disponibles:

```powershell
python generar_economia.py
pdflatex -interaction=nonstopmode -halt-on-error ReactivosCalculoEconomia2026B.tex
pdflatex -interaction=nonstopmode -halt-on-error ReactivosCalculoEconomia2026B_estudiantes.tex
```

La regeneración reemplaza los archivos generados. Los documentos institucionales originales se conservan sin cambios. No se ha enviado la entrega por correo.
