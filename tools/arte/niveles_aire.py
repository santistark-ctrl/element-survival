"""Aspectos (_2 y _3), características e impactos de Aire y Espíritu. Mismas reglas que niveles.py."""
from niveles import *

# el juego suma el brillo encima: con colores muy claros todo termina blanco, por eso los cuerpos van más oscuros y sin `brilla`
BRISA = R5('124850 26888a 54c4b8 a4f0de ecfff8'); GALE = R5('1a2656 3a5cb0 70a0e4 b4d8fc f0f8ff'); AIR = R5('34506a 6c90aa a4c4d8 d8ecf4 f8ffff')
AGON = R5('1e0e44 4a2c9a 8462d4 b89cf4 e8dcff'); JADE = R5('06342c 12744f 34bc80 8cf0b8 e0ffec'); ESP = R5('103a50 2a7890 5cb8ce a8e8f0 ecffff'); PIEL = R5('3c5870 7298ac acccd8 dcf0f4 ffffff')


def luna(c, x, R, e=1.):
    """Medialuna de viento que mira a +x."""
    c.p(R, B(*[(x + a * e, b * e) for a, b in ((13, 0), (7, -12), (-6, -17), (1, -8), (3.4, 0), (1, 8), (-6, 17), (7, 12))]), R=5 * e, luz=.15); c.p(R, T([(x + a * e, b * e) for a, b in ((-3, -14.6), (6, -10), (10.6, 0), (6, 10), (-3, 14.6))], .7, .7), tono=4, linea=False, brilla=True)
def rulo(c, x, y, e, R, g=2.6, s=1):
    """Corriente de aire que termina en espiral."""
    q = [(x - 34 * e, y + 5 * e * s)] + curva((x - 16 * e, y + 5 * e * s), (x + 6 * e, y + 5 * e * s), (x + 8 * e, y - 3 * e * s), 5) + [pol((7 - j * 1.2) * e, s * (-.3 - j * .9), (x + 2 * e, y - 4 * e * s)) for j in range(5)]
    c.p(R, T(q, .8, g * e), R=2.4 * e, luz=.2); c.p(R, T(q[1:-2], .4, .9 * e), tono=4, linea=False, brilla=True)
def vuelta(c, r, a0, largo, R, g=3.4, ap=.5, r0=.7, tono=None):
    """Cinta de viento que gira pegada al piso."""
    c.p(R, T([pol(r * (r0 + (1 - r0) * u), a0 + u * largo) * V(1, ap) for u in np.linspace(0, 1, 14)], .7, g), R=g * .8, luz=.15, tono=tono); c.p(R, T([pol(r * (r0 + (1 - r0) * u) - 1, a0 + u * largo) * V(1, ap) for u in np.linspace(.3, .95, 9)], .4, g * .3), tono=4, linea=False, brilla=True)
def alma(c, x, y, e, t, R, boca_=1., ojos=INK):
    """Alma que vuela hacia +x: cabeza redonda y cola que ondula."""
    q = lambda a, b: (x + a * e, y + b * e)
    c.p(R, B(q(11, 0), q(7, -8.4), q(-2, -8.6), q(-12, -4 + 2 * onda(t)), q(-26, 3 * onda(t, .2)), q(-13, 3.4 + 2 * onda(t, .1)), q(-3, 8.4), q(6, 8.4)), R=8 * e, luz=.1); c.p(R, T([q(8, -5), q(2, -7), q(-7, -5.4), q(-15, -1 + 2 * onda(t, .05))], 1.1 * e, .4), tono=4, linea=False, brilla=True)
    for l in (-1, 1): c.p(ojos, E(*q(4 + l * 2.6, -2), 1.5 * e, 2.4 * e), tono=0, linea=False)
    c.p(ojos, E(*q(4.6, 4), 1.9 * e, (1.2 + 1.3 * boca_) * e), tono=0, linea=False)


# ═══ Cuchillas de viento ═══
@poder(88, 72, n=4, lum=0.2)
def cuchillas_viento_2(c, t, s=7):  # doble filo con estelas
    for i, y in enumerate((-16, -6, 6, 16)): x = -13 - 9 * ((t + i / 4) % 1); c.l(BRISA, [(x - 14 + abs(y) * .4, y), (x, y)], 1.7, 3, brilla=True)
    luna(c, -11, BRISA, 1.2); luna(c, 5, AIR, 1.3)
@poder(112, 108, n=6, fps=14, lum=0.2)
def cuchillas_viento_3(c, t, s=7):  # halcón de viento
    a = onda(t); w = 1 + .1 * a
    for i, y in enumerate((-34, -13, 13, 34)): x = -20 - 12 * ((t + i / 4) % 1); c.l(BRISA, [(x - 14, y), (x, y)], 1.7, 3, brilla=True)
    c.p(GALE, P((-8, -4), (-32, -10), (-26, -4), (-36, 0), (-26, 4), (-32, 10), (-8, 4)), R=4, luz=.1)
    for l in (-1, 1):
        c.p(GALE, P((13, l * 4), (11, l * 17 * w), (1, l * 32 * w), (-22, l * 45 * w), (-14, l * 34 * w), (-23, l * 31 * w), (-13, l * 24 * w), (-21, l * 19 * w), (-11, l * 13 * w), (-12, l * 3)), R=7, luz=.04)
        c.p(AIR, P((12, l * 5), (9, l * 17 * w), (0, l * 31 * w), (-15, l * 40 * w), (-3, l * 25 * w), (1, l * 9)), R=4, luz=.02, linea=False); c.p(AIR, T([(12, l * 8), (10, l * 18 * w), (1, l * 31 * w), (-14, l * 40 * w)], 1.2, .5), tono=4, linea=False, brilla=True)
    c.p(GALE, B((27, 0), (20, -7), (5, -7), (-15, -3), (-15, 3), (5, 7), (20, 7)), R=7, luz=.02); c.p(AIR, B((26, 0), (18, -3), (-6, -2.6), (-6, 2.6), (18, 3)), R=4, luz=.05, linea=False); c.p(AMBAR, P((23, -3), (28, -2.4), (33, 0), (28, 2.4), (23, 3)), R=3, luz=.05)
    for l in (-1, 1): c.p(INK, P((15, l * 4), (22, l * 2), (21, l * 5.4)), tono=0, linea=False); c.d(19, l * 4 - (l < 0), AMBAR[3], 2, 1, True)
@poder(84, 88, n=6, fps=16, r=28)
def cuchillas_viento_remolino(c, t, r=28):  # remolino chico que corta
    for i in range(2): vuelta(c, r * 1.05, TAU * (t / 2 + i / 2), 2.4, BRISA, 3.2)
    embudo(c, r * .8, t, BRISA, 46, 7, .04, False, .24)
    for i in range(3): a = TAU * (t + i / 3); x, y = 24 * cos(a), -6 - i * 9 + 6 * sin(a); c.p(AIR, P(pol(7, a + 1.2, (x, y)), pol(2.4, a + 2.6, (x, y)), pol(7, a + 4, (x, y)), pol(3.4, a, (x, y))), R=2.4, luz=.2, brilla=True)


# ═══ Ráfaga ═══
@poder(104, 96, n=6, forma='radial', paso=70)
def rafaga_2(c, t):  # corrientes grandes que arrastran hojas
    for y, e, s, R in ((-23, 1.15, 1, BRISA), (24, 1.15, -1, BRISA), (0, 1.45, 1, AIR)): rulo(c, 9 + 4 * onda(t, y * .02), y, e, R, 3.1, s)
    for i in range(4): u = (t + i / 4) % 1; hoja(c, -34 + 66 * u, (-31, 13, -12, 33)[i] + 5 * onda(u, i * .3), 10, u * 6 + i, NAT, .4)
@poder(136, 116, n=6, forma='radial', paso=70, derecho=1)
def rafaga_3(c, t):  # nubes con cara que soplan
    b = .5 + .5 * onda(t)
    for i, y in enumerate((-15, 0, 15)): u = (t + i / 3) % 1; c.p(AIR, T([(20 + u * 14, 7 + y * .3), (34 + u * 14, 7 + y * .7), (46 + u * 16, 7 + y * 1.3)], .8, 3.6 * (1 - u) + .6), R=3, luz=.2)
    c.p(GALE, [E(-20, -8, 17, 14), E(-8, -19, 16, 13), E(8, -13, 15, 13), E(7, 9, 15 + 2 * b, 13 + 2 * b), E(-12, 13, 18, 13), E(-32, 5, 13, 10)], R=14, luz=.14, tex=.08)
    for l, x in ((-1, -8), (1, 8)): c.p(INK, T([(x - 5, -11 - l), (x, -9), (x + 4, -11 + l)], 1.2, 1.2), tono=0, linea=False); c.p(INK, T([(x - 6, -17 + l * 2.4), (x + 5, -17 - l * 2.4 + 2)], 1.7, 1.7), tono=1, linea=False)
    c.p(AIR, E(3, 4, 7 + 1.6 * b, 6 + 1.6 * b), R=6, luz=.12, linea=False); c.p(INK, E(19 + b, 7, 3.4, 4.2 + b), tono=0); c.p(GALE, T([(15, 1), (20, 0), (23, 3)], 1.6, 1.2), tono=3, linea=False)
@poder(68, 68, n=5, fps=20, una=True)
def rafaga_choque(c, k):  # dos enemigos que se dan de frente
    for l in (-1, 1): r = 8 + 15 * k; c.p(AIR, T([pol(r, a, (l * 4, 0)) for a in np.linspace(-1.05, 1.05, 9) + (0 if l > 0 else pi)], .8, .8) if k > .75 else T([pol(r, a, (l * 4, 0)) for a in np.linspace(-1.1, 1.1, 11) + (0 if l > 0 else pi)], 3.6 * (1.05 - k), 3.6 * (1.05 - k)), R=3, luz=.2, brilla=True)
    if k < .7: chispa(c, 0, 0, 19 * (1 - k * .8), AIR, 4, k); chispa(c, 0, 0, 11 * (1 - k * .8), RAY, 3, k + .7)
    for i in range(5): a = TAU * i / 5 + .3; d = 7 + 22 * k; c.p(BRISA, E(cos(a) * d, sin(a) * d, 2.6 * (1.05 - k)), tono=4, linea=False, brilla=True)
@poder(104, 68, n=6, fps=14, r=34)
def rafaga_favor(c, t, r=34):  # viento en los pies
    for i in range(3): vuelta(c, r * 1.12, TAU * (t / 3 + i / 3), 1.75, BRISA, 4.4); vuelta(c, r * .7, TAU * (t / 3 + i / 3) + 1, 1.5, GALE, 3)
    for i in range(3): a = TAU * (t / 3 + i / 3) + .5; hoja(c, *(pol(r * .98, a) * V(1, .5) + V(0, -5 - 3 * onda(t, i * .3))), 8, a + 2, NAT, .4)


# ═══ Proyección espiritual ═══
@poder(120, 80, n=6, fps=10, lum=0.16)
def proyeccion_2(c, t, s=14):  # segador encapuchado que grita con las garras por delante
    o = lambda f, k: k * onda(t, f)
    c.p(AGON, B((17, -1), (11, -17), (-5, -18), (-21, -10 + o(0, 2)), (-47, -8 + o(.2, 6)), (-28, 1 + o(.1, 2)), (-45, 14 + o(.4, 5)), (-17, 14), (2, 18), (14, 11)), R=14, luz=.02); c.p(AGON, T([(13, -13), (3, -17.4), (-10, -14.6), (-24, -9 + o(.02, 2))], 1.3, .5), tono=4, linea=False, brilla=True)
    c.p(AGON, B((15, -3), (8, -15), (-3, -14), (-9, -2), (-3, 11), (10, 9)), tono=0, linea=False); c.p(PIEL, B((14, -3), (9, -10), (1, -9), (-2, -1), (3, 9), (11, 7)), R=7, luz=-.06)
    for x in (4, 11): c.p(INK, E(x, -4, 2, 3)); c.d(x, -5, JADE[3], 2, 2, True)
    c.p(INK, E(8, 4, 2.8, 3 + .9 * onda(t)), tono=0, linea=False)
    for y, f in ((14, 0), (19, .3)):
        m = V(27 + o(f, 2), y - 5 + o(f + .2, 1.4)); c.p(AGON, T([(-3, y), (13, y + 3), m], 4.6, 2.4), R=4, luz=.08)
        for a in (-.55, 0, .5): c.p(PIEL, T([m, m + rot((6, 0), a), m + rot((11, 1.4), a * .7)], 1.7, .5), R=1.6, luz=.15)
@poder(160, 92, n=8, fps=12, lum=0.12)
def proyeccion_3(c, t, s=14):  # dragón espectral
    y = lambda x: 9 * sin(x * .062 + TAU * t) * min(1, max(0, (18 - x) / 40)); L_ = [(-68 + i * 6, y(-68 + i * 6)) for i in range(14)]
    for i in range(2, 12, 2): x, v = L_[i]; c.p(ESP, P((x + 7, v - 3), (x - 7, v - 13 - i * .4), (x - 3, v - 2)), R=4, luz=.1); i > 4 and c.p(ESP, P((x + 5, v + 3), (x - 6, v + 11), (x - 3, v + 2)), R=3, luz=.05)
    c.p(JADE, T(L_, .8, 10), R=9, luz=.03); c.p(JADE, T([(a, b + 3) for a, b in L_[3:]], .6, 3.6), tono=3, linea=False, brilla=True)
    j = 3 + 2.4 * (.5 + .5 * onda(t * 2)); v = y(12)
    for l, z in ((-1, 1), (.2, .8)): c.p(HUESO, T(curva((4, v - 7), (-6, v - 17 * z + l), (-19, v - 16 * z - 2 + l * 4)), 3, .7), R=3, luz=.05)
    c.p(JADE, B((2, v + 5), (14, v + 7 + j), (32, v + 7 + j * 1.5), (28, v + 11 + j * 1.5), (10, v + 13 + j), (-2, v + 10)), R=5, luz=-.04); c.p(INK, P((8, v + 3), (31, v + 2), (29, v + 7 + j * 1.4), (12, v + 7 + j)), tono=0, linea=False)
    for x in (17, 23, 29): c.p(DIENTE, P((x - 2.4, v + 2), (x, v + 7), (x + 2.4, v + 2)), tono=3, linea=False)
    for x in (18, 25): c.p(DIENTE, P((x - 2, v + 7 + j * 1.3), (x, v + 3 + j), (x + 2, v + 7 + j * 1.3)), tono=3, linea=False)
    c.p(JADE, B((-6, v - 5), (6, v - 12), (19, v - 8), (35, v - 5), (37, v + 1), (26, v + 4), (4, v + 6), (-7, v + 4)), R=9, luz=.06)
    c.p(INK, E(14, v - 4, 3.4, 2.6, .3), tono=0, linea=False); c.p(AMBAR, E(15, v - 4, 2, 1.7), tono=3, linea=False, brilla=True); c.p(INK, E(32, v - 2, 1.4, 1), tono=0, linea=False)
    for l in (-1, 1): c.p(ESP, T([(31, v + 1), (22, v + 6 + l * 5 + 2 * onda(t, .2)), (6, v + 11 + l * 9 + 4 * onda(t, .4))], 1.6, .5), tono=3, linea=False, brilla=True)
@poder(44, 44, n=4, fps=10)
def proyeccion_espanto(c, t):  # carita aterrada que tiembla
    x = 1.2 * onda(t * 2); fantasma(c, 7.6, t, ESP, 1); c.p(INK, [E(x - 2.6, -3, 1.9, 2.6), E(x + 3, -3, 1.9, 2.6)], tono=0, linea=False); c.p(INK, E(x, 3, 3, 2.2), tono=0, linea=False)
    for l in (-1, 1): u = (t + (l > 0) * .5) % 1; c.p(BRISA, E(l * (9 + 5 * u), -8 + 3 * u, 1.7 * (1.2 - u), 2.6 * (1.2 - u), l * -.6), tono=3, linea=False, brilla=True)
@poder(72, 92, n=6, fps=10)
def proyeccion_posee(c, t):  # el espíritu abraza al enemigo desde atrás
    for i, x in enumerate((-19, -12, 12, 19)): llama(c, x, 15 - abs(x) * .3, 4.6, 19 + 5 * onda(t, i * .27), t + i * .3, JADE, 0, False)
    y = -25 + 1.6 * onda(t); c.p(JADE, B((0, y - 11), (9, y - 8), (12, y + 1), (9, y + 8), (3, y + 6), (0, y + 9), (-3, y + 6), (-9, y + 8), (-12, y + 1), (-9, y - 8)), R=9, luz=.06)
    for l in (-1, 1): c.p(INK, P((l * 1.6, y - .4), (l * 8, y - 4.4), (l * 7, y + 1.6)), tono=0, linea=False); c.d(l * 4.6 - 1, y - 2, AMBAR[3], 2, 2, True); c.p(JADE, T([(l * 9, y + 5), (l * 17, y + 13), (l * 14, y + 21)], 3.4, 2), R=3, luz=.1); [c.p(JADE, T([(l * 14, y + 20), (l * (14 - q), y + 26)], 1.3, .5), tono=3, linea=False, brilla=True) for q in (0, 3, 6)]
    c.p(INK, T([(-4, y + 3), (0, y + 5), (4, y + 3)], 1, 1), tono=0, linea=False)
@poder(148, 148, n=8, fps=20, una=True, r=60)
def proyeccion_posee_golpe(c, k, r=60):  # el cuerpo revienta y se escapan los espíritus
    aro(c, k, r * 1.08, JADE, 5, 2); k < .8 and petalos(c, k, r * .92, JADE, 11, .3, 1.05, brilla=False); k < .55 and petalos(c, k, r * .6, ESP, 8, .34, 1., .3)
    for i in range(3): a = TAU * i / 3 - pi / 2 + .5; p = pol(r * (.2 + .8 * k), a); e = 1.1 * (1.1 - k); e > .25 and alma(c, p[0], p[1] - 10 * k, e, k * 2 + i * .3, ESP)


# ═══ Lamento ═══
@poder(76, 84, n=8, fps=9, forma='pie', paso=48)
def lamento_2(c, t):  # llorona de pelo largo
    for l in (-1, 1):
        for i in range(3): c.p(AGON, T(curva((l * 3, -22), (l * (15 + i * 3), -29 + i * 9), (l * (20 - i * 2) + 3 * onda(t, i * .2 + l * .1), -11 + i * 11 + 2 * onda(t, i * .3)), 8), 4.4, 1), R=4, luz=.05)
    fantasma(c, 14, t, AGON, 5, .92, 1.05); c.p(PIEL, B((0, -24), (8, -20), (9, -11), (4, -2), (0, 0), (-4, -2), (-9, -11), (-8, -20)), R=8, luz=.05)
    c.p(AGON, B((0, -27), (10, -22), (10, -12), (6, -18), (0, -20), (-6, -18), (-10, -12), (-10, -22)), R=5, luz=.12)
    for l in (-1, 1): c.p(INK, E(l * 4.2, -12, 1.9, 2.6), tono=0, linea=False); u = (t + (l > 0) * .5) % 1; c.p(ESP, C((l * 3.8, -9), (l * 4.2, -8 + 4 * u), 1.2), tono=3, linea=False, brilla=True); c.p(ESP, E(l * 4.4, -4 + 13 * u, 1.6 * (1.2 - u), 2.2 * (1.2 - u)), tono=3, linea=False, brilla=True)
    c.p(INK, E(0, -4.6, 1.9, 2.4 + 1.1 * onda(t)), tono=0, linea=False)
    for l in (-1, 1): c.p(PIEL, T([(l * 11, 4), (l * 15, -2), (l * 10, -7 + onda(t))], 2.8, 1.8), R=2.4, luz=.1)
@poder(92, 108, n=8, fps=9, forma='pie', paso=54)
def lamento_3(c, t):  # rostro enorme que grita y manos que salen de la niebla
    b = .5 + .5 * onda(t)
    c.p(AGON, B((-26, 24), (-24, -8), (-17, -31), (0, -40), (18, -30), (24, -6), (26, 24), (13, 17 + 3 * onda(t)), (0, 26), (-13, 17 + 3 * onda(t, .5))), R=20, luz=-.08)
    c.p(PIEL, B((0, -33), (14, -26), (16, -10), (10, 8), (0, 14 + 3 * b), (-10, 8), (-16, -10), (-14, -26)), R=15, luz=.02)
    for l in (-1, 1): c.p(INK, B((l * 3, -13), (l * 5, -20), (l * 12, -21), (l * 13, -13), (l * 8, -9)), tono=0, linea=False); c.d(l * 8 - 1, -15, JADE[3], 2, 3, True); c.p(AGON, T([(l * 9, -8), (l * 10, 0), (l * 8, 8)], 1.3, .8), tono=2, linea=False)
    c.p(INK, E(0, 2 + b, 6, 7 + 2.6 * b), tono=0); colmillos(c, 0, -4, 5, 3, 3)
    for l in (-1, 1):
        m = V(l * 26, -2 - 7 * onda(t, l * .25)); c.p(AGON, T([(l * 17, 22), (l * 26, 13), m], 5, 3.4), R=4, luz=.05)
        for i in range(4): a = -pi / 2 + (i - 1.5) * .42 + l * .1; c.p(PIEL, T([m, pol(7, a, m), pol(12, a - l * .25, m)], 1.9, .7), R=1.8, luz=.12)
@poder(92, 96, n=5, fps=14, forma='radial', paso=60)
def lamento_grito(c, t):  # el grito: arcos que avanzan
    for i in range(3): u = (t + i / 3) % 1; r = 16 + 34 * u; w = 4.6 * (1 - abs(u - .45) * 1.3); c.p(AGON if i % 2 else ESP, T([pol(r, a, (-26, 0)) for a in np.linspace(-.95, .95, 13)], w, w), R=4, luz=.1)
    for i, y in enumerate((-24, -8, 8, 24)): x = 18 + 12 * ((t + i / 4) % 1) - abs(y) * .5; c.p(ESP, C((x - 9, y * .8), (x, y), .6, 1.5), tono=3, linea=False, brilla=True)
@poder(72, 40, n=6, fps=12)
def lamento_almas(c, t): alma(c, 6, 0, 1.15, t, AGON, onda(t)); c.p(ESP, T([(-8, -3), (-18, 2 * onda(t, .3)), (-27, 4 * onda(t, .5))], 2, .5), tono=3, linea=False, brilla=True)


# ═══ Coro de almas ═══
@poder(96, 60, n=8, fps=12, tramo=1, solido=1)
def coro_de_almas_2(c, t):  # dos almas que cantan a coro
    cinta(c, AGON, 10, 1, -t, 3, 2); cinta(c, ESP, 10, 1, -t + .5, 2.4, 3); cinta(c, AIR, 5, 2, -t * 2, 1.2, 4)
    for i, R in enumerate((ESP, AGON)):
        x = lado(c, 96 * (t + i / 2)); abs(x) < 30 and alma(c, x, 0, 1.25, t + i / 2, R, onda(t * 2, i / 2))
@poder(128, 76, n=8, fps=12, tramo=1, solido=1)
def coro_de_almas_3(c, t):  # pentagrama con notas que son almas
    for i, d in enumerate((-16, -8, 0, 8, 16)):
        pts = [(-70 + j * 4, d + 6 * sin(TAU * ((-70 + j * 4) / 128 - t))) for j in range(36)]; c.p(ESP if i % 2 else AGON, T(pts, 1.4, 1.4), linea=False, tono=3, brilla=True)
    for i, (d, R) in enumerate(((8, JADE), (-6, ESP), (3, AGON))):
        x = lado(c, 128 * (t + i / 3)); y = d + 6 * sin(TAU * (x / 128 - t))
        if abs(x) > 50: continue
        c.p(R, T([(x + 7.4, y - 2), (x + 7.4, y - 23)], 1.7, 1.7), R=2, luz=.1, brilla=True); c.p(R, B((x + 6.4, y - 25), (x + 14, y - 19), (x + 16, y - 11), (x + 12, y - 15), (x + 7, y - 17)), R=3, luz=.12, brilla=True)
        c.p(R, E(x, y, 9.4, 7.6, -.25), R=7, luz=.08, brilla=True); [c.p(INK, E(x + l * 3, y - 1.6, 1.4, 2.2), tono=0, linea=False) for l in (-1, 1)]; c.p(INK, E(x, y + 3.4, 1.8, 1.5 + .7 * onda(t * 2, i / 3)), tono=0, linea=False)
@poder(68, 76, n=6, fps=14, una=True, solido=1)
def coro_de_almas_2_golpe(c, k): aro(c, k, 22, ESP, 3.4, 2, .6); fantasma(c, 13 * (1 - k * .5), k, AGON, y=-k * 16); carita(c, 1, -6 - k * 16, 1.05 - k * .4)
@poder(76, 84, n=6, fps=14, una=True, solido=1)
def coro_de_almas_3_golpe(c, k):  # el alma sube cantando
    aro(c, k, 30, AGON, 4, 2, .6); fantasma(c, 14 * (1 - k * .5), k, ESP, y=-k * 18); carita(c, 1, -7 - k * 18, 1.15 - k * .4)
    for l in (-1, 1): x, y = l * (12 + 14 * k), -6 - 24 * k - l * 4; e = 1.1 - k; c.p(JADE, E(x, y, 3.4 * e, 2.6 * e, -.3), R=2.4, luz=.1, brilla=True); c.p(JADE, T([(x + 2.6 * e, y), (x + 2.6 * e, y - 10 * e), (x + 7 * e, y - 7 * e)], 1.1 * e, 1 * e), tono=3, linea=False, brilla=True)
@poder(64, 48, n=6, fps=12)
def coro_de_almas_alma(c, t):  # alma suelta, con alitas de luz
    for l in (-1, 1): c.p(ESP, B((2, l * 5), (-3, l * (14 + 2 * onda(t))), (-13, l * (17 + 3 * onda(t))), (-9, l * 9), (-6, l * 4)), R=4, luz=.15)
    alma(c, 4, 0, 1.05, t, JADE, onda(t * 2)); c.p(AMBAR, [E(8, -11, 6, 2), ('-', E(8, -11, 4, .9))], tono=3, linea=False, brilla=True)

@poder(68, 64, n=6, fps=22, una=True)
def imp_espiritu(c, k):  # volutas de alma que se deshacen
    for i, a in enumerate((-1.25, .6, -.6, 1.25, 0)): e = 1.06 - k; llama(c, *pol(3 + 15 * k, a, (-6, 0)), 5 * e, (17 if i < 4 else 21) * e, k * 3 + i * .3, ESP if i % 2 else AGON, a + pi / 2)
    if k < .6: e = 1.25 - k; fantasma(c, 7 * e, k, ESP, -3 - 8 * k); carita(c, 0, -6 - 8 * k, .8 * e)
