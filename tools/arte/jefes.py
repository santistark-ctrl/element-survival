"""Lo que comparten los nueve jefes: se mueven, preparan el ataque (carga), pegan, reciben el golpe y mueren.

Cada uno está en jefes_pradera.py, jefes_medios.py o jefes_finales.py.
"""
from enemigos import *
from enemigos import generar as de_enemigos

J_ = {}
# carga: se repite mientras prepara el ataque; ataque: el golpe y la vuelta
FILAS_J = dict(mover=(8, 8), carga=(4, 9), ataque=(4, 9), golpe=(2, 10), muerte=(12, 10))
def jefe(w, h, filas=FILAS_J, dy=0):
    def deco(f): J_[f.__name__] = dict(f=f, w=w, h=h, filas=filas, dy=dy); return f
    return deco


ORO = R5('6a3408 b8740e f0b428 ffe07a fffbe0')


def corona(c, x, y, w, h, R=ORO, joya=ROJO, i=0):
    q = lambda a, b: V(x, y) + rot((a * w, b * h), i)
    c.p(R, P(q(-1, 0), q(-1.16, -.8), q(-.56, -.42), q(-.3, -1.1), q(0, -.5), q(.3, -1.1), q(.56, -.42), q(1.16, -.8), q(1, 0), q(0, .16)), R=4, luz=.1)
    for a, b in ((-1.16, -.8), (-.3, -1.1), (.3, -1.1), (1.16, -.8)): c.p(R, E(*q(a, b - .06), w * .09), tono=4)
    c.p(joya, E(*q(0, -.2), w * .13), R=3, luz=.2, brilla=True)


def generar(id, SIZES): return de_enemigos(id, SIZES, J_)
