"""Láminas de los aspectos que se compran en la tienda (src/data/skins.js). Cada aspectos_<elemento>.py anota las suyas en A_.
Se llaman `<poder>-<aspecto>` más el nivel y la pieza, igual que las del poder; los anillos de fuego están en anillos.py."""
import re
from anillos import *

A_ = {}
def anota(id, f, n, fps, una=False, **meta):
    """f(t) devuelve la Hoja de un cuadro: t va de 0 a 1 y vuelve a empezar, o llega al final si es de una sola vez (una=True)."""
    A_[id] = dict(f=f, n=n, fps=fps, una=una, meta=meta)


def generar(id):
    d = A_[id]; n = d['n']; cu = [d['f'](i / (n - 1) * .98 if d['una'] else i / n) for i in range(n)]
    cu, e = (cu, dict(fw=cu[0].w, fh=cu[0].h)) if d['meta'].get('tramo') else recortar(cu, id)  # un tramo que se repite conserva su ancho justo
    return [cu], dict(**e, frames=n, fps=d['fps'], **d['meta'], lazy=re.match(r'\w+-[a-z]+', id)[0])
