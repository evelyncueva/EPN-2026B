"""Ensayo secuencial sin descargas; ejecuta celdas Python en un directorio temporal."""
import ast
import json
import os
from pathlib import Path

path = Path(__file__).with_name('17-Taller-Segmentacion-TC.ipynb')
nb = json.loads(path.read_text(encoding='utf-8'))
os.environ['TALLER17_MODO'] = 'simulado'
os.environ['MPLBACKEND'] = 'Agg'
scope = {}
tmp = path.parent.parent / '.build' / 'taller02-ensayo'
tmp.mkdir(parents=True, exist_ok=True)
def main():
    os.chdir(tmp)
    for i, cell in enumerate(nb['cells']):
        if cell['cell_type'] != 'code':
            continue
        source = ''.join(cell['source'])
        if any(line.startswith('%pip') for line in source.splitlines()):
            continue
        ast.parse(source)
        source = source.replace('PREENTRENADO = True', 'PREENTRENADO = False')
        print('Celda', i, flush=True)
        exec(compile(source, f'celda_{i}', 'exec'), scope)
    print('Ensayo completo en modo simulado; no valida datos reales ni pesos ImageNet.')

if __name__ == '__main__':
    directorio_original = Path.cwd()
    try:
        main()
    finally:
        os.chdir(directorio_original)
