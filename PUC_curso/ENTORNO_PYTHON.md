# Entorno Python del curso

El entorno Conda `puc-curso` reúne Jupyter, NumPy, Matplotlib, pandas, scikit-learn, TensorFlow/Keras y FFmpeg para ejecutar los notebooks y renderizar sus animaciones HTML5.

## Crear y abrir

Desde esta carpeta, en una terminal con Conda disponible:

```powershell
conda env create -f environment.yml
conda activate puc-curso
python -m ipykernel install --sys-prefix --name puc-curso --display-name "Python (PUC curso)"
jupyter lab
```

Seleccionar **Python (PUC curso)** en el notebook. También se puede elegir el intérprete del entorno `puc-curso` en VS Code.

Si PowerShell no reconoce `conda`, abrir **Miniconda Prompt** y ejecutar los comandos allí.

TensorFlow 2.15 y NumPy 1.26 mantienen la API Keras usada por los cuadernos. Matplotlib 3.7 conserva la interfaz de contornos de sus animaciones. En Windows este entorno usa TensorFlow en CPU.

## Ejecutar y exportar

Los notebooks se ejecutan, no se compilan como LaTeX. Reiniciar el kernel y ejecutar todas las celdas en orden. Para ejecutar una copia y conservar intacto el original:

```powershell
New-Item -ItemType Directory -Force .build/notebooks
jupyter nbconvert --to notebook --execute "Lunes30/13-1-Perceptron-Sigmoide.ipynb" --ExecutePreprocessor.kernel_name=puc-curso --ExecutePreprocessor.timeout=1200 --output "13-1-Perceptron-Sigmoide.ejecutado" --output-dir .build/notebooks
jupyter nbconvert --to html ".build/notebooks/13-1-Perceptron-Sigmoide.ejecutado.ipynb" --output-dir .build/notebooks
```

Para otros cuadernos, sustituir la ruta. La exportación HTML conserva mejor las animaciones que PDF.

## Comprobar la instalación

Con el entorno activado, desde la raíz del repositorio:

```powershell
python scripts/verificar_entorno.py
python -m pip check
```

El primer comando importa las bibliotecas, entrena una red pequeña y codifica una animación con FFmpeg. No modifica los notebooks ni genera archivos de clase.

### Resultado de la instalación en este equipo

El entorno y el kernel están instalados. `pip check` no encontró conflictos, y el notebook `13-1-Perceptron-Sigmoide.ipynb` se ejecutó completo; su copia está en `.build/notebooks/`.

La importación de TensorFlow está bloqueada por una directiva de **Control de aplicaciones de Windows** al cargar `_pywrap_py_exception_registry`. El mensaje indica que la directiva bloqueó una DLL; reinstalar paquetes no resuelve necesariamente esa restricción. Para usar TensorFlow en este equipo hace falta que el administrador revise y autorice los binarios según la política del sistema. No se modificaron las políticas de Windows.

Mientras se resuelve, los cuadernos del jueves y lunes utilizan NumPy y pueden ejecutarse en este entorno. Para comprobar las animaciones sin importar TensorFlow: `python scripts/verificar_entorno.py --sin-tensorflow`. Los notebooks del martes y miércoles requieren resolver el bloqueo de TensorFlow.

## Preparación de las prácticas

- Los cuadernos de Pokémon descargan un CSV por Internet; preparar una copia local si la clase será sin conexión.
- El entorno no corrige errores de las celdas originales. Las guías `presentacion/GUIA_DOCENTE.md` de cada sesión describen adaptaciones como instanciar `BinaryCrossentropy()` y separar los datos antes de ajustar el escalador.
- Para reproducir un experimento, conservar datos, semilla, versiones y configuración. La semilla sola no garantiza resultados idénticos entre equipos.
