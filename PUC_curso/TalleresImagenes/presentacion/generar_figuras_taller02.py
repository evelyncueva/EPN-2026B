"""Figuras didácticas reproducibles: no son TC ni resultados de un modelo."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np

DESTINO = Path(__file__).parent / 'figures' / 'taller02'
DESTINO.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({'font.size': 12, 'text.color': '#12315a',
                     'axes.labelcolor': '#12315a', 'axes.spines.top': False,
                     'axes.spines.right': False})

def guardar(fig, nombre):
    fig.savefig(DESTINO / f'{nombre}.png', dpi=180, bbox_inches='tight', facecolor='white')
    plt.close(fig)

rng = np.random.default_rng(26)
y, x = np.mgrid[-1:1:128j, -1:1:128j]
cuerpo = (x / .9)**2 + (y / .76)**2 < 1
organo = ((x - .43)/.19)**2 + ((y + .04)/.31)**2 < 1
otro = ((x + .34)/.29)**2 + ((y + .03)/.34)**2 < 1
hu = np.where(cuerpo, 3., -950.) + 120 * organo + 80 * otro + rng.normal(0, 10, x.shape)
imagen = np.clip((hu + 150) / 400, 0, 1)
pred = ((x - .48)/.21)**2 + ((y + .08)/.28)**2 < 1
prob = 1/(1 + np.exp(np.clip(5 * (((x-.48)/.21)**2 + ((y+.08)/.28)**2 - 1), -40, 40)))

def paneles(datos, titulos, nombre, cmaps=None):
    fig, axes = plt.subplots(1, len(datos), figsize=(3.1*len(datos), 3.5))
    for i, (ax, dato, titulo) in enumerate(zip(np.atleast_1d(axes), datos, titulos)):
        ax.imshow(dato, cmap=cmaps[i] if cmaps else 'gray', vmin=0, vmax=1)
        ax.set_title(titulo, fontweight='bold'); ax.axis('off')
    fig.tight_layout(); guardar(fig, nombre)

# El contorno permite comprobar la correspondencia entre imagen y etiqueta.
fig, axes = plt.subplots(1, 3, figsize=(10, 3.5))
for ax, dato, titulo in zip(axes, [imagen, organo, imagen], ['Imagen', 'Etiqueta binaria', 'Imagen + contorno']):
    ax.imshow(dato, cmap='gray', vmin=0, vmax=1); ax.axis('off'); ax.set_title(titulo, fontweight='bold')
axes[2].contour(organo, levels=[.5], colors=['#ff8a40'], linewidths=2)
fig.tight_layout(); guardar(fig, 'entrada_mascara')
paneles([prob, prob >= .5, organo], ['Probabilidad p', 'Predicción: p ≥ 0.5', 'Referencia'],
        'probabilidad', ['viridis', 'gray', 'gray'])
errores = np.zeros((*organo.shape, 4))
errores[pred & ~organo] = (1, .38, .1, .9)
errores[organo & ~pred] = (.1, .65, 1, .9)
fig, axes = plt.subplots(1, 3, figsize=(10, 3.5))
for ax, dato, titulo in zip(axes, [organo, pred, imagen], ['Referencia', 'Predicción ilustrativa', 'FP naranja · FN azul']):
    ax.imshow(dato, cmap='gray', vmin=0, vmax=1); ax.axis('off'); ax.set_title(titulo, fontweight='bold')
axes[2].imshow(errores); fig.tight_layout(); guardar(fig, 'errores')

fig, axes = plt.subplots(1, 2, figsize=(8, 3.2))
z = np.linspace(-5, 5, 200)
for ax, v, titulo in zip(axes, [np.maximum(0, z), 1/(1+np.exp(-z))], ['ReLU: capas internas', 'Sigmoide: probabilidad binaria']):
    ax.plot(z, v, color='#087f6b', lw=3); ax.axvline(0, color='#12315a', alpha=.2)
    ax.set_xlabel('Logit / preactivación z'); ax.set_title(titulo); ax.grid(alpha=.15)
axes[1].axhline(.5, ls='--', color='#d65324'); fig.tight_layout(); guardar(fig, 'activaciones')

fig, axes = plt.subplots(1, 3, figsize=(10, 3.6))
obj1 = (x+.36)**2+(y+.05)**2 < .24**2
obj2 = (x-.34)**2+(y-.12)**2 < .28**2
escena = np.zeros((*x.shape, 3)) + .93
escena[obj1 | obj2] = (.2, .45, .5)
sem = (obj1 | obj2).astype(int)
inst = obj1.astype(int)+2*obj2.astype(int)
for ax, data, title, cmap in zip(axes, [escena, sem, inst], ['Dos objetos de una clase', 'Semántica: misma clase', 'Instancias: objetos distintos'], [None, ListedColormap(['#eeeeee','#087f6b']), ListedColormap(['#eeeeee','#087f6b','#d65324'])]):
    ax.imshow(data, cmap=cmap, vmin=0, vmax=2 if title.startswith('Instancias') else 1)
    ax.axis('off'); ax.set_title(title, fontsize=11, fontweight='bold')
fig.tight_layout(); guardar(fig, 'tipos_segmentacion')

fig, axes = plt.subplots(1, 3, figsize=(9, 3.2))
real = np.zeros((5, 6), bool); real[1:4, 1:5] = True
p = np.zeros_like(real); p[1:3, 1:6] = True
cod = np.zeros_like(real, dtype=int); cod[real&p]=1; cod[p&~real]=2; cod[real&~p]=3
for ax, data, title, cmap, vmax in zip(axes, [real, p, cod], ['Referencia: 12', 'Predicción: 10', 'TP 8 · FP 2 · FN 4'], ['gray_r','gray_r',ListedColormap(['#eeeeee','#087f6b','#d65324','#259de0'])], [1,1,3]):
    ax.imshow(data,cmap=cmap,vmin=0,vmax=vmax); ax.set_title(title, fontweight='bold')
    ax.set_xticks(np.arange(-.5,6,1),minor=True); ax.set_yticks(np.arange(-.5,5,1),minor=True)
    ax.grid(which='minor',color='white',lw=2); ax.tick_params(which='both',bottom=False,left=False,labelbottom=False,labelleft=False)
fig.tight_layout(); guardar(fig, 'dice_ejemplo')
