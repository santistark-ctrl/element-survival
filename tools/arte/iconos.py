"""Íconos de la interfaz: 24x24, quietos, todos en una sola lámina (assets/icons/iconos.png).

Los ítems llevan el prefijo i_; el resto se comparte y se busca por emoji (src/icons.js)."""
from objetos import *
from objetos import MAD, HIERRO, GEMA, ajustar
from jefes import corona

L = 24
I_ = {}
CUE = R5('2a140a 5a321a 8a5430 b87c4c e0b084'); PAP = R5('4a3a28 a08c68 d8c8a0 f2e8cc fffdf0'); VID = R5('1e3a54 4c86a8 8cc8e0 d0f0fa ffffff')
ROS = R5('5a0e34 b83068 f468a0 ffb0cc ffeaf2'); PDR = R5('24242e 50525e 7e828e aeb2bc dcdfe6'); NEG = R5('14101e 3a3454 5e567e 8a82ac c8c0e4'); VER = R5('0c3a1c 1f7a34 48b850 98e480 e4ffd0')


def ic(f): I_[f.__name__.strip('_')] = f; return f
def luz_(c, x, y, r=3): c.p(LUZ_, estrella(x, y, r, r * .3, 4), linea=False, tono=4)
def corazon_(c, R, k=1., x=0, y=0):
    f = B(*[(x + a * k, y + b * k) for a, b in ((0, 9), (-7.4, 2.6), (-9.6, -3), (-7.2, -7.6), (-3, -7.8), (0, -4.8), (3, -7.8), (7.2, -7.6), (9.6, -3), (7.4, 2.6))])
    c.p(R, f, R=6 * k, luz=.12); c.p(R, E(x - 4.6 * k, y - 4 * k, 2 * k, 1.4 * k, -.6), linea=False, tono=4)
def gota(c, R, x=0, y=0, k=1.):
    c.p(R, B(*[(x + a * k, y + b * k) for a, b in ((0, -10.5), (3.4, -4), (6.6, 2), (5, 7.6), (0, 9.8), (-5, 7.6), (-6.6, 2), (-3.4, -4))]), R=6 * k, luz=.08); c.p(R, E(x - 2.6 * k, y + 3 * k, 1.5 * k, 2.6 * k, .3), linea=False, tono=4)
def escudo_(c, R, R2=None, k=1.):
    f = lambda q: B(*[(a * k * q, b * k * q) for a, b in ((0, -10), (8.6, -7.6), (8.4, 1), (5, 7), (0, 10.4), (-5, 7), (-8.4, 1), (-8.6, -7.6))])
    c.p(R, f(1), R=3); c.p(R2 or R, f(.72), R=6, luz=.05)
def libro(c, R, f=None):
    c.p(R, P((-8, -9), (7, -10), (8, 8), (-7, 10)), R=3); c.p(PAP, P((-6, 7.6), (8, 6), (8, 8.6), (-6, 10)), linea=False, tono=3); c.p(R, P((-8.6, -9), (-5.4, -9.4), (-4.6, 9.6), (-7.6, 10)), R=2, luz=-.15)
    if f: f(c)
def espada(c, a, l=1):
    p = lambda u, v: rot((u, v * l), a); c.p(MET, P(p(-4, -1.7), p(10, -1.5), p(13, 0), p(10, 1.5), p(-4, 1.7)), linea=True, tono=2); c.p(MET, P(p(-4, -1.6), p(10, -1.4), p(13, 0), p(-4, 0)), linea=False, tono=4)
    c.p(ORO, C(p(-4.4, -4), p(-4.4, 4), 1.2), R=1.5); c.p(CUE, C(p(-5, 0), p(-10, 0), 1.3), R=1.5); c.p(ORO, E(*p(-10.6, 0), 1.7), R=1.5)
def reloj(c, R, x=0, y=1, r=8.6, f=True):
    c.p(R, E(x, y, r), R=2.4); c.p(PAP if f else VID, E(x, y, r * .74), linea=False, tono=3)
    for i in range(4): q = pol(r * .6, i * pi / 2, (x, y)); c.d(q[0] - .5, q[1] - .5, (90, 70, 60))
    c.l(INK, [(x, y - r * .5), (x, y), (x + r * .36, y + 1.6)], 1.4, 0)
def bota(c, R, R2, alto=0):
    c.p(R, B((-6, -10 - alto), (1.6, -10 - alto), (2, 0), (9.6, 3), (10, 8), (-6.4, 8), (-6.6, 0), n=3), R=4, luz=.04); c.p(R2, P((-7, 7), (10.4, 7), (10.4, 9.8), (-7, 9.8)), R=1.5); c.p(R2, P((-7, -11 - alto), (2.6, -11 - alto), (2.6, -7.6 - alto), (-7, -7.6 - alto)), R=1.6)
def pluma(c, R, a=-pi / 4, k=1.):
    q = lambda u, v: rot((u * k, v * k), a); c.p(R, B(q(-7, 0), q(-3, -4.6), q(5, -4.4), q(12.4, 0), q(5, 3.4), q(-3, 3.8)), R=4, luz=.06)
    for u in (-2, 2, 6): c.l(R, [q(u, 0), q(u - 2.6, -3.8)], .9, 1, dentro=R); c.l(R, [q(u, 0), q(u - 2.6, 3.4)], .9, 1, dentro=R)
    c.l(R, [q(-13, 0), q(10, 0)], 1.3, 4)
def frasco(c, R, ancho=7):
    c.p(VID, B((-2.6, -6), (-2.6, -2), (-ancho, 5), (-ancho + 1.6, 9.6), (ancho - 1.6, 9.6), (ancho, 5), (2.6, -2), (2.6, -6), n=3), linea=True, tono=2); c.p(R, B((-3.6, 1), (3.6, 1), (ancho - 1.4, 5.4), (ancho - 2.6, 8.4), (2.6 - ancho, 8.4), (1.4 - ancho, 5.4), n=3), R=4, linea=False, luz=.1)
    c.p(VID, C((-3, -7), (3, -7), 1.4), R=1.4); c.p(CUE, P((-2, -11), (2, -11), (2, -8), (-2, -8)), R=1.6); c.l(VID, [(-2.6, -1), (-ancho + 2, 5)], 1, 4)
def disco(c, R, r=9, luz=.05): c.p(R, E(0, 0, r), R=r, luz=luz)


# ─── Elementos ───
@ic
def fuego(c): llama(c, 0, 10, 7.6, 19, .1); llama(c, .6, 10, 4, 10, .4, R=R5('d8380c ff9a2a ffd24a fff4a0 ffffff'))
@ic
def agua(c): gota(c, AGU)
@ic
def tierra(c): c.p(TIE, P((-10, 7), (-8, -3), (-2, -9), (5, -7), (10, 1), (9, 8), (-2, 10)), R=5, tex=.12); c.l(TIE, [(-8, -2), (-1, 0), (4, -6)], 1, 3); c.l(TIE, [(-1, 0), (1, 9)], 1.2, 1)
@ic
def aire(c):
    for i, (y, w) in enumerate(((-8, 9.6), (-4, 7.6), (0, 5.8), (4, 4), (8, 2.2))): c.p(AIR, E(onda(i * .2) * 1.4, y, w, 2.3), R=2, luz=.05)
@ic
def luz(c): c.p(LUZ_, estrella(0, 0, 11, 3.6, 4), R=4, luz=.1); c.p(LUZ_, estrella(0, 0, 6.6, 3, 4, pi / 4), linea=False, tono=3); c.p(LUZ_, E(0, 0, 2.6), linea=False, tono=4)
@ic
def oscuridad(c): c.p(OSC_, [E(0, 0, 9.6), ('-', E(4.6, -3, 7.6))], R=5, luz=.08); luz_(c, 4.6, -3, 4)
@ic
def naturaleza(c): hoja(c, -7, 9, 20, -.95, NAT, .42); hoja(c, -6, 9, 9, .1, NAT, .4)
@ic
def rayo_(c): c.p(RAY, P((3, -11), (-7, 1.6), (-1, 1.6), (-4, 11), (7.4, -2.6), (1.4, -2.6), (6, -11)), R=3, luz=.1); c.l(RAY, [(3, -9), (-4, 0)], 1.2, 4)
I_['rayo'] = I_.pop('rayo')
@ic
def hielo(c): copo(c, 0, 0, 10.6, HIELO, pi / 6, 2.2); c.p(HIELO, E(0, 0, 2), linea=False, tono=4)
@ic
def sangre(c): gota(c, SAN, -1.6, -.6, .92); gota(c, SAN, 6.6, 6, .42)
@ic
def metal(c):
    c.p(MET, [P(*[p for i in range(8) for p in (pol(10.6, i * pi / 4 - .2), pol(10.6, i * pi / 4 + .2), pol(7.4, i * pi / 4 + .3), pol(7.4, i * pi / 4 + .48))]), ('-', E(0, 0, 3.4))], R=3, luz=.05)
@ic
def arena(c): c.p(ARE, B((-11, 9), (-6, 0), (0, -2.6), (5, 3), (11, 9), (0, 9.6)), R=6, tex=.1); c.p(ARE, B((-2, 9.4), (4, 3), (11, 9)), R=3, linea=False, tono=1); c.p(ORO, E(5.4, -6, 3.6), R=3); c.l(ARE, [(-9, 6), (-4, 3), (0, 5)], 1, 3)
@ic
def lava(c): c.p(TIE, P((-11, 10), (-4, -3), (4, -3), (11, 10)), R=5, tex=.15, luz=-.12); c.p(LAVA, E(0, -3, 4.2, 1.6), linea=False, tono=3); c.p(LAVA, B((-2, -3), (2, -3), (3, 2), (1, 5), (-1, 2), (-3, 6), (-3.4, 0)), linea=False, tono=2); [c.p(LAVA, E(x, y, r), linea=True, tono=3) for x, y, r in ((-4, -8, 1.6), (1, -9.6, 1.9), (5, -7, 1.3))]
@ic
def espiritu(c):
    c.p(ESP, B((0, -10.4), (6.6, -7), (7.8, 1), (8, 9.6), (4.4, 6.8), (1.6, 10), (-1.6, 6.8), (-5, 10), (-8, 8), (-7.4, -1), (-6, -7.6)), R=7, luz=.1); carita(c, .4, -2.6, .95)
@ic
def energia(c): disco(c, ENE, 9); c.p(ENE, E(-3, -3.6, 2.8, 2), linea=False, tono=4); c.p(LUZ_, P((2, -6), (-4, 1), (-.6, 1), (-2, 6), (4.4, -1.4), (.8, -1.4), (3.4, -6)), linea=False, tono=4)
@ic
def vacio(c): c.p(VAC, E(0, 0, 10.4, 9.6), R=3, luz=.1); c.p(INK, E(0, 0, 6), linea=False, tono=0); [c.l(VAC, [pol(9.4 - j * 1.1, i * TAU / 3 + j * .3) for j in range(6)], 1.3, 4) for i in range(3)]
@ic
def veneno(c): c.p(VEN, E(0, 1, 10, 9.4), R=6, luz=-.1); craneo(c, -.4, -1.4, 6.4)

# ─── Habilidades ───
@ic
def estallido(c): c.p(LAVA, estrella(0, 0, 11.4, 6, 9), R=4, luz=.05); c.p(LAVA, estrella(0, 0, 7.4, 4, 9, .2), linea=False, tono=3); c.p(LAVA, E(0, 0, 3), linea=False, tono=4)
@ic
def marea(c):
    c.p(AGU, B((-11, 9), (-9, 0), (-3, -8), (5, -9), (10, -4), (8.6, 0), (4, -3), (1.6, 0), (3, 5), (11, 9), (0, 10)), R=5, luz=.05); [c.p(AGU, E(x, y, 1.9), linea=False, tono=4) for x, y in ((9.4, -2), (6, -5), (3, -2), (8, -7))]; c.l(AGU, [(-8, 6), (-4, -2), (1, -5)], 1.3, 3)
@ic
def rafaga_veloz(c):
    for y, x0, x1 in ((-6, -10, 4), (0, -7, 8), (6, -10, 2)): c.l(AIR, curva((x0, y), (x1 + 5, y + 1), (x1 + 4, y - 3)), 2.4, 3); c.l(AIR, [(x1 + 4, y - 3), (x1 + 1.6, y - 3)], 2, 2)
@ic
def muralla(c):
    R = R5('3a1a12 8a3e28 c06444 e49a74 f8d0b0')
    for j in range(4):
        for i in range(-1, 3):
            x = -11 + i * 8 + (j % 2) * 4; a, b = max(-10, x), min(10, x + 7)
            if b - a > 1.5: c.p(R, P((a, -9.6 + j * 5), (b, -9.6 + j * 5), (b, -5.6 + j * 5), (a, -5.6 + j * 5)), R=2, luz=.03 * ((i + j) % 3))
@ic
def destello_cegador(c): c.p(LUZ_, estrella(0, 0, 11.4, 7, 10), R=3); c.p(ORO, E(0, 0, 6.6), R=6, luz=.1); [c.p(INK, E(x, -1, .9, 1.4), linea=False, tono=0) for x in (-2.4, 2.4)]; c.l(INK, [(-2.4, 2.4), (0, 3.6), (2.4, 2.4)], 1.1, 0)
@ic
def paso_sombrio(c):
    c.p(OSC_, B((0, -10), (5.4, -7), (7, 0), (8, 9), (0, 10), (-8, 9), (-7, 0), (-5.4, -7)), R=6); c.p(INK, E(0, -3.4, 3.8, 4.4), linea=False, tono=0); [c.d(x, -4, VIOL[3], 2, 2) for x in (-3, 1)]
    for x, y, w in ((-11, 2, 5), (-10, 6, 4), (6, 8, 5)): c.l(VIOL, [(x, y), (x + w, y)], 1.3, 2)

# ─── Estadísticas ───
@ic
def dano(c): espada(c, -pi / 4 - .02); espada(c, -3 * pi / 4 + .02)
@ic
def vida(c): corazon_(c, R5('5a0420 b81440 f83c64 ff9cac ffffff'))
@ic
def velocidad(c):
    c.p(AGU, B((-9, -5), (-4, -7), (0, -2), (9, 2), (10.4, 6.4), (-9.4, 6.4), n=3), R=4); c.p(BLANCO, P((-10, 5.6), (11, 5.6), (10, 9), (-9.6, 9)), R=1.6); [c.l(BLANCO, [(x, -3 + x * .3), (x + 3, -5 + x * .3)], 1.3, 4) for x in (-2, 1, 4)]
@ic
def corazones(c): corazon_(c, ROS, .82, -1.6, 1.6); corazon_(c, ROS, .42, 7, -6.4)
@ic
def area(c): c.p(CUE, C((4, 4), (10, 10), 1.9), R=2); c.p(ORO, E(-2, -2, 8), R=2); c.p(VID, E(-2, -2, 5.8), linea=False, tono=2); c.p(VID, E(-4, -4, 2, 1.4, -.7), linea=False, tono=4)
@ic
def recarga(c):
    c.p(VID, B((-6, -8), (6, -8), (1.4, 0), (6, 8), (-6, 8), (-1.4, 0), n=2), linea=True, tono=2); c.p(ARE, P((-4, -5), (4, -5), (0, 0)), linea=False, tono=2); c.p(ARE, B((-4.6, 7), (0, 3), (4.6, 7)), linea=False, tono=2); c.l(ARE, [(0, 0), (0, 5)], 1, 3)
    for y in (-9.4, 9.4): c.p(CUE, C((-7, y), (7, y), 1.5), R=1.6)
@ic
def armadura_(c): escudo_(c, MET, R5('0e2a5a 2458a8 4c90e0 9cccff ffffff')); c.p(ORO, [C((0, -5.6), (0, 5.6), .9), C((-4, -1), (4, -1), .9)], linea=False, tono=3)
I_['defensa'] = I_.pop('armadura')
@ic
def suerte(c):
    c.l(VER, curva((0, 1), (2, 6), (5, 10)), 2, 1)
    for i in range(4): a = i * pi / 2 + pi / 4; q = pol(5.6, a, (0, -1)); c.p(VER, [E(*(q + rot((0, l * 2), a)), 3.4) for l in (-1, 1)] + [P((0, -1), q + rot((1, 4), a), q + rot((1, -4), a))], R=3, luz=.06)
@ic
def iman(c): c.p(R5('4a0818 a81830 e83c4c ff9088 ffe0d8'), [C(a, b, 2.9) for a, b in zip(*(lambda p: (p[:-1], p[1:]))([pol(6.6, x, (0, -1)) for x in np.linspace(pi, TAU, 9)]))] + [C((-6.6, -1), (-6.6, 4), 2.9), C((6.6, -1), (6.6, 4), 2.9)], R=3); [c.p(MET, P((x - 3, 4.6), (x + 3, 4.6), (x + 3, 9), (x - 3, 9)), R=2) for x in (-6.6, 6.6)]
@ic
def sabiduria(c):
    c.p(R5('10224e 1f479a 3c78d8 8cb8ff e4f0ff'), P((-11, -5), (0, -3), (11, -5), (11, 8), (0, 10), (-11, 8)), R=3); c.p(PAP, B((0, -4), (-5, -8), (-10, -6), (-10, 5.6), (-5, 4.6), (0, 8), n=3), R=4, luz=.05); c.p(PAP, B((0, -4), (5, -8), (10, -6), (10, 5.6), (5, 4.6), (0, 8), n=3), R=4)
    for y in (-3, 0, 3): c.l(PAP, [(-8, y - 1), (-2.6, y)], 1, 1); c.l(PAP, [(8, y - 1), (2.6, y)], 1, 1)
@ic
def punteria(c):
    R = R5('4a0818 a81830 e83c4c ff9088 ffe0d8'); c.p(R, E(-1, 1, 9.4), R=3); c.p(BLANCO, E(-1, 1, 6.6), linea=False, tono=3); c.p(R, E(-1, 1, 4), linea=False, tono=2); c.p(BLANCO, E(-1, 1, 1.6), linea=False, tono=4); c.l(CUE, [(-1, 1), (8, -8)], 1.7, 1); c.p(AGU, P((6, -7), (7, -10.6), (10.8, -11), (10.6, -7), (8, -6)), R=2)
@ic
def duracion(c): c.p(PAP, C((0, 7), (0, -1), 3.6), R=4); c.p(ORO, B((-8, 7), (0, 5.6), (8, 7), (6, 10.4), (-6, 10.4)), R=3); llama(c, 0, -3.4, 3, 8, .1)
@ic
def oro(c): c.p(ORO, E(0, 0, 9.6), R=3, luz=.1); c.p(ORO, E(0, 0, 6.8), linea=False, tono=2); c.p(ORO, estrella(0, 0, 5.6, 2.4, 4, -pi / 2), linea=False, tono=4); c.p(ORO, [E(0, 0, 7.4), ('-', E(.8, .8, 6.9))], linea=False, tono=1)
@ic
def dado(c):
    c.p(BLANCO, P((0, -10.6), (9.4, -5.4), (0, -.4), (-9.4, -5.4)), linea=True, tono=3); c.p(BLANCO, P((-9.4, -5.4), (0, -.4), (0, 10.6), (-9.4, 5.4)), linea=False, tono=2); c.p(BLANCO, P((9.4, -5.4), (0, -.4), (0, 10.6), (9.4, 5.4)), linea=False, tono=1)
    for x, y in ((0, -5.4), (-7, -1), (-4.6, 3), (-2.4, 7), (3, 6), (6.6, 0)): c.p(INK, E(x, y, 1.3, 1.1), linea=False, tono=0)
@ic
def paloma(c):
    c.p(BLANCO, B((10, -5), (6, -7.6), (2, -4), (-4, 0), (-11, 1), (-8, 5), (0, 7), (6, 3), (8, -2)), R=5, luz=.08); c.p(BLANCO, B((3, -2), (-1, -10.6), (-7, -9.6), (-5, -3), (-1, 1)), R=4, luz=.05); c.d(6, -5, INK[0], 1, 1); c.p(ORO, P((9, -5.6), (12, -4), (9, -3.4)), linea=False, tono=2); hoja(c, 5, 6, 6, .5, NAT, .4)

# ─── Eventos, logros e interfaz ───
@ic
def meteoros(c): [llama(c, *pol(3, -.8, (-3, 4)), a, h, .2 + a * .1, inc=pi / 4 + d) for a, h, d in ((4.4, 15, -.2), (4.4, 14, .25), (4, 17, 0))]; c.p(TIE, E(-4, 5, 5.6), R=5, tex=.2); c.p(LAVA, [E(-5, 4, 1.3), E(-2.6, 7, 1)], linea=False, tono=2)
@ic
def niebla(c): c.p(BLANCO, [E(-4, -3, 5), E(2, -5, 5.4), E(6.6, -1.6, 4), P((-8, -2), (9, -2), (9, 2), (-8, 2))], R=5, luz=-.1); [c.l(BLANCO, [(x, y), (x + w, y)], 2, 2) for x, y, w in ((-10, 5, 13), (6, 5, 4), (-6, 9, 15))]
@ic
def enemigos(c):
    c.p(VIOL, [E(0, -1, 8), P((-8, -1), (8, -1), (8, 8), (5, 5.6), (2.6, 9), (0, 5.6), (-2.6, 9), (-5, 5.6), (-8, 8))], R=6); [c.p(VIOL, C((l * 4, -7), (l * 7.6, -11), 1.5, .7), R=1.5) for l in (-1, 1)]
    for l in (-1, 1): c.p(BLANCO, E(l * 3.2, -1.4, 2.4), linea=False, tono=4); c.d(l * 3.2 - .5, -1.6, INK[0], 2, 2)
    colmillos(c, 0, 3, 4, 3, 2.4)
@ic
def gemas(c): solido(c, GEMA['azul'], 8, 9.6, 5, 11, .2, mesa=.6, inc=.42, y=-3); luz_(c, -4.6, -6)
@ic
def pasos(c): bota(c, CUE, MAD)
@ic
def trofeo(c):
    for l in (-1, 1): c.p(ORO, T(curva((l * 5, -7), (l * 13, -7), (l * 4, 1)), 1.2, 1.1), R=1.4)
    c.p(ORO, B((-6.6, -10), (6.6, -10), (5.6, -2), (0, 3), (-5.6, -2), n=3), R=5, luz=.08); c.p(ORO, C((0, 2), (0, 6), 1.4), R=1.5); c.p(CUE, P((-5.6, 6), (5.6, 6), (6.6, 10.4), (-6.6, 10.4)), R=2.4); c.p(LUZ_, estrella(0, -5, 3.4, 1.4, 5, -pi / 2), linea=False, tono=4)
@ic
def calavera(c): craneo(c, -.4, -1.6, 8.4)
@ic
def corona_(c): corona(c, 0, 8, 9, 13)
@ic
def estrella_(c): c.p(ORO, estrella(0, .6, 11, 5, 5, -pi / 2), R=5, luz=.1); c.p(ORO, estrella(-1, -.4, 5, 2.4, 5, -pi / 2), linea=False, tono=4)
@ic
def definitiva(c): c.p(ENE, estrella(0, 0, 11.4, 4, 8), R=4); c.p(ORO, estrella(0, .4, 7.6, 3.6, 5, -pi / 2), R=4, luz=.12)
@ic
def mochila(c):
    c.p(CUE, C((-3, -9), (3, -9), 1.6), R=1.6); c.p(R5('3a1410 8a3424 c85c38 f0986c ffd8b8'), B((-7.6, -4), (-4, -9), (4, -9), (7.6, -4), (8, 9), (-8, 9), n=3), R=5); c.p(CUE, P((-5.6, 1), (5.6, 1), (5.6, 8), (-5.6, 8)), R=3); c.p(ORO, P((-1.6, -1), (1.6, -1), (1.6, 3), (-1.6, 3)), R=1.4); c.l(CUE, [(-7, -2), (7, -2)], 1.6, 1)
@ic
def arcoiris(c):
    for r, R in ((11, SAN), (9, LAVA), (7, ORO), (5, VER), (3.2, AGU)): c.p(R, [E(0, 6, r), ('-', E(0, 6, r - 2)), ('-', P((-12, 6), (12, 6), (12, 20), (-12, 20)))], linea=False, tono=2)
    for l in (-1, 1): c.p(BLANCO, [E(l * 7, 7, 3.4, 2.6), E(l * 9, 6, 2)], R=3, luz=.05)
@ic
def galaxia(c):
    disco(c, R5('08061a 16103c 2c1c6c 5838a8 a080f0'), 10.4, -.2); [c.l(ENE, [pol(1 + j * 1.5, i * pi + j * .62) * V(1, .8) for j in range(6)], 2, 3) for i in range(2)]; c.p(LUZ_, E(0, 0, 2), linea=False, tono=4); [c.d(x, y, (255, 255, 255)) for x, y in ((-6, -5), (5, -7), (7, 4), (-4, 7))]
@ic
def mapa(c):
    c.p(PAP, P((-11, -7), (-4, -9), (4, -7), (11, -9), (11, 7), (4, 9), (-4, 7), (-11, 9)), R=2, luz=.05); [c.l(PAP, [(x, -8), (x, 8)], 1, 1) for x in (-4, 4)]; c.l(SAN, [(-8, 4), (-5, 0), (0, 3), (4, -2)], 1.3, 2); [c.l(SAN, [(7 - 2, -3 - 2 * d), (7 + 2, -3 + 2 * d)], 1.5, 2) for d in (-1, 1)]; c.p(AGU, E(-7, -4, 2, 1.4), linea=False, tono=2)
@ic
def mando(c):
    c.p(NEG, B((-7, -5), (7, -5), (10.6, 2), (10, 8), (6.6, 7), (4, 3), (-4, 3), (-6.6, 7), (-10, 8), (-10.6, 2)), R=5, luz=.1); c.p(MET, [C((-7.4, -1), (-3.6, -1), .9), C((-5.5, -2.9), (-5.5, .9), .9)], linea=False, tono=3); [c.d(x, y, q[2], 2, 2) for x, y, q in ((5, -4, SAN), (7, -2, ORO), (3, -2, AGU), (5, 0, VER))]
@ic
def birrete(c): c.p(NEG, P((-6, -1), (6, -1), (6, 5), (0, 8), (-6, 5)), R=4); c.p(NEG, P((0, -8.6), (11.6, -3), (0, 2.6), (-11.6, -3)), linea=True, tono=2); c.l(NEG, [(-10, -3), (0, -7.8)], 1, 4); c.l(ORO, [(0, -3), (8, -.6), (8.6, 5)], 1.4, 2); c.p(ORO, P((7.4, 4), (10, 4), (10.6, 9), (7, 9)), linea=True, tono=2)
@ic
def herramientas(c):
    c.p(CUE, C((-8, 8.6), (2, -1.4), 1.7), R=2); c.p(MET, P((-1, -6), (4, -10.4), (10, -4), (6, .6), (4, -2)), R=3); p = lambda u, v: rot((u, v), -3 * pi / 4); c.p(HIERRO, [C(p(-10, 0), p(4, 0), 1.6), E(*p(7, 0), 4), ('-', P(p(7, -1.6), p(14, -1.6), p(14, 1.6), p(7, 1.6)))], R=2, luz=.1)
@ic
def reloj_(c): c.p(ORO, C((0, -10), (0, -8), 1.6), R=1.6); reloj(c, ORO)
I_['tiempo'] = I_.pop('reloj')
@ic
def candado(c): c.p(MET, [E(0, -4, 6), ('-', E(0, -4, 3.4)), ('-', P((-8, 0), (8, 0), (8, 6), (-8, 6)))], R=2); c.p(ORO, P((-8, -1), (8, -1), (8, 10), (-8, 10)), R=3.4); c.p(INK, [E(0, 3, 1.8), P((-1, 3), (1, 3), (1.4, 7), (-1.4, 7))], linea=False, tono=0)
@ic
def destierro(c): c.p(PAP, P((-6, -9), (6, -9), (6, 9), (-6, 9)), R=2); c.p(SAN, [E(0, 0, 10), ('-', E(0, 0, 7.4))], R=2, luz=.1); c.p(SAN, C((-6, -6), (6, 6), 1.5), R=2, luz=.1)
@ic
def listo(c): c.p(VER, P((-10, 1), (-6.6, -3), (-2.6, 1.4), (7, -9), (10.6, -5.6), (-2.4, 8.6)), R=3, luz=.1)
@ic
def combinacion(c):
    f = [P((-10, -5), (4, -5), (4, 9), (-10, 9)), E(-3, -7, 3), E(6.4, 2, 3), ('-', E(-9, 2, 2.4))]; c.p(ENE, f, R=4, luz=.05)
@ic
def regalo(c): cf = Lienzo(48, 44); cofre('gris')(cf, .75); im = cf.contorno().im[1:43, 2:46]; im = np.asarray(Image.fromarray(im[1:41, 2:42]).resize((L - 2, L - 2), Image.LANCZOS)).copy(); im[..., 3] = np.where(im[..., 3] > 110, 255, 0); c.im[1:-1, 1:-1] = im
I_['cofre'] = I_.pop('regalo')
@ic
def duda(c): c.p(AGU, E(0, 0, 10), R=5); c.p(BLANCO, T([(-3.4, -3.4), (-2, -6), (1.6, -6), (3, -3), (0, 0), (0, 2)], 1.3, 1.3), linea=False, tono=4); c.p(BLANCO, E(0, 5.6, 1.5), linea=False, tono=4)
@ic
def jefe_(c): c.p(SAN, B((-8, -4), (0, -8.6), (8, -4), (7, 5), (0, 10), (-7, 5)), R=6); [c.p(HUESO, T(curva((l * 5, -6), (l * 11, -6), (l * 9.6, -11)), 2, .7), R=2) for l in (-1, 1)]; [c.p(AMBAR, P((l * 1.4, -1), (l * 5.6, -3.6), (l * 5, .6)), linea=False, tono=3) for l in (-1, 1)]; c.p(INK, B((-4.4, 3), (4.4, 3), (3, 6.6), (-3, 6.6)), linea=False, tono=0); colmillos(c, 0, 3, 4, 4, 2.4)
@ic
def balanza(c):
    c.p(ORO, C((0, -8), (0, 8), 1.2), R=1.4); c.p(ORO, C((-8.6, -6), (8.6, -6), 1), R=1.2); c.p(ORO, P((-5, 7.6), (5, 7.6), (6, 10.4), (-6, 10.4)), R=1.6); c.p(ORO, E(0, -9, 1.8), R=1.6)
    for x in (-7.4, 7.4): c.l(ORO, [(x - 3, 2), (x, -5), (x + 3, 2)], .9, 1); c.p(ORO, B((x - 4, 2), (x + 4, 2), (x, 5.4)), R=2)
@ic
def paleta(c):  # paleta de pintor con cuatro colores y su pincel
    c.p(MAD, [B((-10.6, 1), (-7, -7.4), (1, -9.6), (8.6, -5.4), (9.6, 1.4), (4, 3), (4.4, 8), (-3, 10), (-9, 7)), ('-', E(-.6, 5.4, 2.1))], R=4, luz=.12)
    for x, y, R in ((-6, 1.4, AGU), (-4.4, -4, VER), (1.4, -6, AMBAR), (6.2, -2.4, SAN)): c.p(R, E(x, y, 2.2, 1.9), R=2, linea=False, luz=.15)
    c.p(CUE, C((2, 4), (9.4, -8.6), .9), R=1.2); c.p(ENE, B((-1.4, 9.4), (-.6, 5.6), (2.2, 3.4), (3.4, 5.2), (1.6, 8)), R=2, luz=.15)


# ─── Ítems ───
def item(f): I_['i_' + f.__name__.strip('_')] = f; return f
@item
def espinaca(c): c.p(NAT, C((0, 10), (0, 3), 1.7), R=1.6, luz=.2); [hoja(c, 0, 5, l, a, NAT, .5) for l, a in ((11, -2.5), (11, -.64), (15, -pi / 2))]
@item
def armadura(c):
    c.p(MET, B((-5, -9), (5, -9), (9, -5), (7, 0), (6.4, 9), (-6.4, 9), (-7, 0), (-9, -5), n=3), R=5); c.p(INK, E(0, -9, 3.4, 2.6), linea=False, tono=0); [c.p(MET, E(l * 8, -5.6, 3.4), R=3, luz=.08) for l in (-1, 1)]; c.l(MET, [(0, -5), (0, 8)], 1, 1); [c.l(MET, [(-5, y), (5, y)], 1, 1) for y in (3, 6)]; c.p(GEMA['rojo'], E(0, -2, 1.8), linea=True, tono=3)
@item
def corazon_hueco(c): c.p(SAN, [B((0, 9), (-7.4, 2.6), (-9.6, -3), (-7.2, -7.6), (-3, -7.8), (0, -4.8), (3, -7.8), (7.2, -7.6), (9.6, -3), (7.4, 2.6)), ('-', B((0, 4.4), (-4, .6), (-5, -2.6), (-3.4, -4), (0, -.8), (3.4, -4), (5, -2.6), (4, .6)))], R=2.6, luz=.1)
@item
def alas(c):
    for l in (-1, 1):
        for i in range(4): c.p(BLANCO, C((l * 1.6, 1 + i * 1.4), (l * (11 - i * 1.7), -8 + i * 4.6), 2.8, 1.3), R=2.6, luz=.05)
    c.p(ORO, E(0, 1, 2), R=2)
@item
def tomate(c): c.p(R5('4a0c0c a8201c e8402c ff8c68 ffe0c8'), [E(-3, 2, 7), E(3, 2, 7)], R=7, luz=.1); c.p(NAT, estrella(0, -5, 6, 2, 5, -pi / 2), R=2, luz=.1); c.l(NAT, [(0, -5), (1.6, -10)], 2, 1); c.d(-6, -1, (255, 230, 210), 2, 2)
@item
def tomo_vacio(c): libro(c, R5('1c0a34 40186c 6a30a8 a068e0 dcc0ff'), lambda c: (c.p(INK, E(1, 0, 4.4), linea=False, tono=0), c.p(VAC, [E(1, 0, 4.4), ('-', E(1, 0, 3))], linea=False, tono=3), c.d(0, -1, VAC[4], 2, 2)))
@item
def candelabro(c):
    c.p(ORO, [C((0, 9), (0, -1), 1.3)] + T(curva((-7.6, -1), (-7, 5), (0, 4)), 1.2, 1.2) + T(curva((7.6, -1), (7, 5), (0, 4)), 1.2, 1.2), R=1.5); c.p(ORO, B((-5, 10.4), (0, 7.6), (5, 10.4)), R=2)
    for x, y in ((-7.6, -1), (0, -3), (7.6, -1)): c.p(PAP, C((x, y), (x, y - 2), 1.4), R=1.6); llama(c, x, y - 3, 1.7, 5, .1)
@item
def brazalete(c): c.p(ORO, [E(0, 1, 10, 8), ('-', E(0, -.6, 7, 4.6))], R=2.6, luz=.05); [c.p(GEMA[g], E(x, y, 2.2), R=2) for x, y, g in ((0, 7, 'rojo'), (-6.4, 5, 'azul'), (6.4, 5, 'morado'))]
@item
def orbe_atractor(c): c.p(AGU, E(0, 0, 6), R=6, luz=.1); [c.p(ENE, P(pol(11, a - .24), pol(11, a + .24), pol(7.2, a)), linea=True, tono=3) for a in [i * pi / 3 for i in range(6)]]
@item
def mascara_piedra(c): c.p(PDR, B((-7, -9), (7, -9), (8, 0), (5, 8), (0, 10.4), (-5, 8), (-8, 0)), R=5, tex=.1); [c.p(INK, P((l * 1.6, -3), (l * 6, -4.6), (l * 5.6, -1)), linea=False, tono=0) for l in (-1, 1)]; c.p(PDR, P((-1.4, -4), (1.4, -4), (2, 2), (-2, 2)), R=1.6, luz=.1); c.p(INK, B((-4, 5), (4, 5), (0, 7.4)), linea=False, tono=0); c.p(ORO, E(0, -7, 1.6), linea=False, tono=3)
@item
def encuadernador(c): libro(c, VER, lambda c: (c.p(ORO, P((-1, -5), (5, -5.4), (5.4, 3), (-.6, 3.4)), linea=False, tono=2), c.p(VER, P((.4, -3.6), (3.8, -4), (4, 1.6), (.6, 2)), linea=False, tono=1), c.l(SAN, [(4, 6), (4, 11)], 2, 2)))
@item
def trebol(c): suerte(c); luz_(c, 6, -7, 3.4)
@item
def corona_(c): corona(c, 0, 8, 8, 11); c.p(GEMA['morado'], E(0, 5, 1.8), linea=True, tono=3)
@item
def duplicador(c):
    c.p(CUE, C((0, 6), (0, 10), 1.6), R=1.6); c.p(ORO, E(0, -2, 7.6, 9), R=2.2); c.p(VID, E(0, -2, 5.6, 7), linea=False, tono=2); c.p(VID, P((-3.6, 1), (1, -8), (3.4, -7), (-1.6, 3.6)), linea=False, tono=4); c.p(VID, P((2, 2), (4.6, -4), (4.8, -2), (3, 3)), linea=False, tono=3)
@item
def calavera_maniaca(c): craneo(c, -.4, .4, 7.6, ojos=VIOL); [c.p(SAN, T(curva((l * 4.6, -5), (l * 10, -5), (l * 9, -11)), 1.9, .6), R=2) for l in (-1, 1)]
@item
def tiragisu(c):
    c.p(CUE, P((-10, -2), (6, -6), (10.4, -1), (10.4, 7), (-10, 9)), R=3); c.p(PAP, P((-9.6, 1), (10, -.4), (10, 2), (-9.6, 3.4)), linea=False, tono=3); c.p(PAP, P((-9.6, 5.4), (10, 3.6), (10, 5.4), (-9.6, 7.4)), linea=False, tono=3); c.p(MAD, P((-10, -2), (6, -6), (10.4, -1)), linea=False, tono=1); c.p(SAN, E(2, -6.6, 2.4), R=2); c.l(NAT, [(2, -8.6), (4, -11)], 1.2, 2)
@item
def botas_grandes(c): bota(c, R5('3a0c14 7c1c28 b83840 e87c74 ffd0c4'), ORO)
@item
def brujula(c): c.p(ORO, E(0, 0, 10), R=2.4); c.p(PAP, E(0, 0, 7.6), linea=False, tono=3); c.p(SAN, P((4.6, -4.6), (1.6, 1.6), (-1.6, -1.6)), linea=False, tono=2); c.p(AGU, P((-4.6, 4.6), (1.6, 1.6), (-1.6, -1.6)), linea=False, tono=1); [c.d(*(pol(6.4, i * pi / 2) - V(.5, .5)), CUE[1]) for i in range(4)]
@item
def cuerno_guerra(c): c.p(HUESO, T(curva((-10, 3), (-1, 10), (5, -3)), 1.4, 4.4), R=4, luz=.06); c.p(ORO, E(6, -5, 5.4, 3.6, -.9), R=2); c.p(INK, E(6.6, -5.6, 3.4, 2, -.9), linea=False, tono=0); c.p(ORO, [E(-9.6, 3, 1.7), E(-3.4, 6, 2.6, 2)], R=1.6)
@item
def bola_cristal(c): c.p(CUE, B((-6, 5), (6, 5), (8, 10.4), (-8, 10.4), n=3), R=3); c.p(ENE, E(0, -2, 8), R=8, luz=.05); c.p(ENE, E(-3, -5, 2.6, 1.8, -.6), linea=False, tono=4); luz_(c, 2, 0, 3.4)
@item
def gafas_sabio(c):
    for x in (-5.4, 5.4): c.p(ORO, E(x, 1, 5), R=1.6); c.p(VID, E(x, 1, 3.4), linea=False, tono=2); c.l(VID, [(x - 2, 2), (x + 1, -1)], 1.2, 4)
    c.l(ORO, [(-1, 0), (1, 0)], 1.6, 2); [c.l(ORO, [(l * 10, 0), (l * 11, -5)], 1.5, 1) for l in (-1, 1)]
@item
def estatua_guardian(c):
    c.p(PDR, P((-8, 7), (8, 7), (8, 10.6), (-8, 10.6)), R=2); c.p(PDR, B((-6, 7), (-7, 0), (-3, -3), (3, -3), (7, 0), (6, 7), n=3), R=5, tex=.1); c.p(PDR, E(0, -6, 4), R=4); c.p(PDR, P((-1, -11.4), (1, -11.4), (1.4, -8), (-1.4, -8)), R=1.4); c.p(INK, P((-2.8, -6.4), (2.8, -6.4), (2.8, -5), (-2.8, -5)), linea=False, tono=0); c.p(MET, C((0, 6), (0, -1), 1), linea=True, tono=3)
@item
def reloj_bolsillo(c): c.p(ORO, [E(0, -9.4, 2.4), ('-', E(0, -9.4, 1))], linea=True, tono=2); reloj(c, ORO, 0, 1.6, 8.8)
@item
def piedra_sangre(c): solido(c, GEMA['rojo'], 6, 8, 10, 10, .3, mesa=.4); gota(c, SAN, 7, 6.6, .4)
@item
def talisman_suerte(c): c.p(R5('0c1a4e 1c3a9c 3468e0 8cb0ff ffffff'), E(0, 1, 9.4), R=6); c.p(BLANCO, E(0, 1, 6), linea=False, tono=4); c.p(AGU, E(0, 1, 4), linea=False, tono=2); c.p(INK, E(0, 1, 2), linea=False, tono=0); c.p(ORO, E(0, -9.4, 1.8), R=1.5)
@item
def sello_maldito(c): c.p(SAN, [E(0, 0, 10.4), ('-', E(0, 0, 8.2))], R=2); c.p(INK, E(0, 0, 8.2), linea=False, tono=0); c.p(SAN, [P(*[pol(8.2, -pi / 2 + i * 2 * TAU / 5) for i in range(5)])], linea=False, tono=1); c.l(SAN, [pol(8.2, -pi / 2 + i * 2 * TAU / 5) for i in range(6)], 1.3, 3)
@item
def pluma_fenix(c): pluma(c, LAVA); llama(c, 5, -2, 2.4, 7, .2)
@item
def corazon_avatar(c):
    for i, R in enumerate((LAVA, AGU, VER, AIR)): a = i * pi / 2; c.p(R, B(pol(2, a), pol(8, a - .2), pol(11, a + .5), pol(8, a + 1.2), pol(3, a + 1.4)), R=3, luz=.08)
    c.p(LUZ_, E(0, 0, 3), R=3, luz=.2)
@item
def lagrima_cosmos(c): gota(c, R5('0a0828 241c70 4c44c8 98a0ff ffffff')); [c.d(x, y, (255, 255, 255)) for x, y in ((2, 1), (0, 5), (3, 6), (0, -4))]; luz_(c, 1.6, 3, 2.4)
@item
def nucleo_igneo(c): c.p(TIE, E(0, 0, 10), R=8, tex=.2, luz=-.25); [c.l(LAVA, [pol(3, a), pol(6, a + .3), pol(9.6, a)], 1.6, 2) for a in [i * TAU / 5 for i in range(5)]]; c.p(LAVA, E(0, 0, 4), linea=False, tono=3); c.p(LAVA, E(0, 0, 2), linea=False, tono=4)
@item
def perla_marina(c):
    R = ROS; c.p(R, B((-10, 3), (0, 10.6), (10, 3), (0, 5)), R=3); c.p(R, B((-10, 1), (-7, -8), (0, -10.6), (7, -8), (10, 1), (0, 3)), R=4, luz=-.05); [c.l(R, [(x * .3, 1), (x, -8 + abs(x) * .3)], 1, 1) for x in (-6, -2, 2, 6)]; c.p(BLANCO, E(0, 3, 3.6), R=3.4, luz=.15)
@item
def corazon_roca(c): corazon_(c, PDR); c.l(PDR, [(0, -4), (-2, 0), (2, 2), (0, 8)], 1.4, 0); c.p(AMBAR, E(4, -2, 1.4), linea=False, tono=3)
@item
def pluma_aguila(c): pluma(c, R5('2a1a10 5c4028 94704c d8c0a0 fff8ec')); q = lambda u, v: rot((u, v), -pi / 4); c.p(BLANCO, P(q(6, -4), q(12.4, 0), q(6, 3.4)), linea=False, tono=3)
@item
def piedra_lunar(c): c.p(R5('2c3458 6878a8 a8b8e0 dce6ff ffffff'), [E(-1, 0, 10), ('-', E(4.4, -2, 8))], R=4, luz=.08); luz_(c, 5, -2, 4)
@item
def obsidiana(c): c.p(NEG, P((-3, -11), (5, -8), (9, 2), (4, 10), (-6, 9), (-9, -1)), linea=True, tono=1); c.p(NEG, P((-3, -11), (0, -2), (-9, -1)), linea=False, tono=3); c.p(NEG, P((-3, -11), (5, -8), (0, -2)), linea=False, tono=4); c.p(NEG, P((0, -2), (9, 2), (4, 10)), linea=False, tono=2)
@item
def amuleto_raiz(c): c.p(CUE, [E(0, -3, 7.6), ('-', E(0, -3, 6))], linea=True, tono=2); c.p(MAD, E(0, 4, 6), R=4, tex=.1); hoja(c, 0, 5, 8, -2.2, VER, .42); hoja(c, 0, 5, 8, -.9, VER, .42); c.l(VER, [(0, 8), (0, 4)], 1.5, 1)
@item
def ojo_halcon(c): c.p(ORO, B((-11, 1), (-4, -6), (4, -6.6), (11, -1), (4, 6), (-4, 6)), R=3); c.p(AMBAR, E(0, 0, 4.8), linea=False, tono=3); c.p(INK, E(0, 0, 1.6, 4), linea=False, tono=0); c.l(CUE, [(-10, -5), (0, -9), (10, -6)], 2, 1); c.d(-3, -3, (255, 255, 255), 2, 2)
@item
def lente_enfoque(c): c.p(MET, [E(0, 0, 10.4), ('-', E(0, 0, 8))], R=2); c.p(VID, E(0, 0, 8), linea=False, tono=2); c.p(VID, E(-2.6, -3, 3, 1.8, -.6), linea=False, tono=4); [c.l(SAN, [pol(4, a), pol(8, a)], 1.2, 2) for a in [i * pi / 2 for i in range(4)]]; c.d(-1, -1, SAN[2], 2, 2)
@item
def catalizador(c): frasco(c, ENE); [c.p(ENE, E(x, y, r), linea=False, tono=4) for x, y, r in ((-2, 5, 1.2), (2, 7, .9), (3, 4, .8))]
@item
def iman_orbital(c):
    c.p(AGU, [E(0, 0, 11, 5, -.5), ('-', E(0, 0, 9, 3.2, -.5))], linea=True, tono=3)
    c.p(SAN, [E(0, -.6, 6), ('-', E(0, -.6, 2.4)), ('-', P((-2.4, 0), (2.4, 0), (2.4, 9), (-2.4, 9)))], R=2.6, luz=.1); [c.p(MET, P((x - 1.7, 3), (x + 1.7, 3), (x + 1.7, 6), (x - 1.7, 6)), R=1.6) for x in (-4.2, 4.2)]; c.p(ORO, E(9, -5, 2), R=2)
@item
def semilla_explosiva(c): c.p(MAD, B((0, 10.6), (-6.6, 5), (-6, -2), (6, -2), (6.6, 5)), R=5, luz=.05); c.p(CUE, B((-8, -1), (-5, -6), (5, -6), (8, -1), (0, .6)), R=3); c.l(LAVA, [(-3, 2), (0, 5), (3, 1)], 1.4, 2); c.l(PAP, curva((0, -6), (1, -9), (4, -9)), 1.4, 2); luz_(c, 6, -9, 3)
@item
def cadena_espejos(c):
    for x, y, a in ((-6, 6, 0), (0, 0, 0), (6, -6, 0)): c.p(MET, [E(x, y, 4.8, 3.2, -pi / 4), ('-', E(x, y, 2.8, 1.3, -pi / 4))], R=1.4, luz=.1)
    luz_(c, -7, -6, 3.4); c.p(VID, P((5, 3), (9, 5), (7, 9.6), (3, 8)), linea=True, tono=3)
@item
def runa_tormenta(c): c.p(PDR, B((-7, -9), (7, -10), (9, 2), (6, 10), (-6, 9), (-9, 0)), R=4, tex=.1, luz=-.1); c.p(RAY, P((2, -7), (-4.6, 1), (-.6, 1), (-2.6, 7), (4.8, -1.4), (.8, -1.4), (4, -7)), linea=False, tono=2)
@item
def guante_hierro(c):
    c.p(HIERRO, B((-6, -5), (0, -8), (7, -6), (8.6, 0), (6, 5), (-6, 5), n=3), R=4, luz=.1); [c.l(HIERRO, [(x, -6), (x, -1)], 1, 0) for x in (-2, 2, 5)]; c.p(HIERRO, C((-7, 1), (-2, 1), 2.2), R=2, luz=.1); c.p(ORO, P((-6.6, 5), (6.6, 5), (7.6, 10.4), (-7.6, 10.4)), R=2.4)
@item
def veleta(c):
    c.p(CUE, C((0, 10.6), (0, -2), 1.1), R=1.2)
    for i, R in enumerate((SAN, BLANCO) * 3): a = i * pi / 3; c.p(R, P((0, -2), pol(8.8, a - .1, (0, -2)), pol(8.4, a + .75, (0, -2)), pol(4, a + 1, (0, -2))), R=2.6, luz=.08)
    c.p(ORO, E(0, -2, 1.9), R=1.6)
@item
def prisma(c):
    c.l(BLANCO, [(-11.4, 3), (-3, 0)], 1.4, 4); [c.l(R, [(2, 0), (11.4, y)], 1.7, 2) for R, y in ((SAN, -1), (ORO, 2), (VER, 5), (AGU, 8))]; c.p(VID, P((0, -10), (8, 7), (-8, 7)), linea=True, tono=2); c.p(VID, P((0, -10), (-1, 4), (-8, 7)), linea=False, tono=3); c.l(VID, [(0, -9), (-7, 6)], 1, 4)
@item
def espejo_rebote(c): c.p(MET, C((0, -11), (0, -7), .8), linea=True, tono=2); c.p(ENE, E(0, 2, 8.6), R=8); [c.l(ENE, [(x * 1., -6), (x * 1.5, 2), (x, 10)], .9, 0, dentro=ENE) for x in (-4, 0, 4)]; [c.l(ENE, [(-9, y), (9, y)], .9, 0, dentro=ENE) for y in (-2, 2, 6)]; c.d(-4, -2, (255, 255, 255), 2, 2); c.d(2, 3, (200, 255, 255), 2, 2); c.d(-2, 4, (255, 240, 160), 2, 2)
@item
def polvora(c): c.p(SAN, C((-4, 6), (3, -1), 4), R=4, luz=.1); c.l(ORO, [(-6.4, 1.6), (.2, 8.2)], 1.6, 2); c.l(PAP, curva((4.6, -2.6), (8, -4), (7, -7)), 1.5, 2); luz_(c, 7, -8, 4)
@item
def reloj_congelado(c): c.p(HIELO, P((-9, -8), (6, -10.6), (10.4, -4), (9, 9), (-7, 10.4), (-10.6, 3)), R=4, luz=-.05); reloj(c, MET, 0, 0, 6.8, False); c.l(HIELO, [(-8, -3), (-4, -8)], 1.5, 4)
@item
def brasa_eterna(c): [c.p(TIE, C(a, b, 2.2), R=2.4, luz=-.2, tex=.1) for a, b in (((-8, 9), (8, 6)), ((-8, 6), (8, 9)))]; llama(c, 0, 6, 5.6, 16, .15); llama(c, 0, 6, 3, 8, .4, R=R5('2a5ad8 4c98ff 9cd8ff e8faff ffffff'))
@item
def veneno_concentrado(c): frasco(c, VEN); [c.d(x, 4, INK[0], 2, 2) for x in (-3, 1)]; c.d(-1, 7, INK[0], 2, 1)
@item
def cristal_eco(c): solido(c, R5('0a4a4a 1c9088 48d8c4 b0fff0 ffffff'), 6, 4.6, 9.6, 9.6, .3); [c.p(ESP, [E(0, 0, r), ('-', E(0, 0, r - 1.2)), ('-', P((-r * .72, -12), (r * .72, -12), (r * .72, 12), (-r * .72, 12)))], linea=False, tono=2) for r in (8, 11.2)]
@item
def baston_avatar(c):
    c.p(MAD, C((-8.6, 10), (3, -3), 1.5), R=1.7, luz=.05); c.p(ORO, [E(5, -5.4, 5.6), ('-', E(5, -5.4, 3.8))], R=1.6); c.p(AGU, E(5, -5.4, 3.2), R=3, luz=.15); [c.d(*(pol(5, a, (5, -5.4)) - V(.8, .8)), R[2], 2, 2) for a, R in ((-pi / 2, LAVA), (0, VER), (pi / 2, TIE), (pi, AIR))]
@item
def esfera_infinita(c):
    p = [V(9 * cos(a) / (1 + sin(a) ** 2), 13 * sin(a) * cos(a) / (1 + sin(a) ** 2)) for a in np.linspace(0, TAU, 33)]; c.p(ORO, [C(p[i], p[i + 1], 2) for i in range(32)], R=2, luz=.1); c.p(LUZ_, E(0, 0, 1.8), linea=False, tono=4); luz_(c, 6, -5, 2.6)


def generar1(id):
    c = Lienzo(L, L); I_[id](c); c.contorno()
    im = np.clip(c.im, 0, 255).astype(np.uint8); im[..., 3] = np.where(im[..., 3] > 127, 255, 0)
    return Image.fromarray(im, 'RGBA')


def generar(id, cols=13):
    """Una lámina con todos los íconos; 'ids' dice cuál va en cada casilla."""
    ids = list(I_); im = Image.new('RGBA', (cols * L, -(-len(ids) // cols) * L))
    for i, k in enumerate(ids): im.paste(generar1(k), (i % cols * L, i // cols * L))
    return im, dict(fw=L, fh=L, frames=cols, rows=-(-len(ids) // cols), ids=ids)
