"""Aspecto mejorado (`_2`) y características de las 22 sinergias. Mismas reglas que niveles.py."""
from niveles import *
from niveles_agua import gota, salpicadura, ESCAR
from niveles_tierra import pedron, polvareda, goterones, HIER, hueso as hueso_, ACER as ACER_
from niveles_aire import vuelta, cinta, alma, AIR
from niveles_luz import rep, pluma, aureola, orbitas, PLUMA, ORO2, SOL, MAG, PLAS, AÑIL
from niveles_osc import SOMB, NOCHE, GLIFO, FILO, circulo, CARM as CARM_
from niveles_verde import fauces, SELVA as SELVA_, PURP as PURP_, ROSA as ROSA_, ESPI as ESPI_

BRASA = R5('2e0a0a 8c220a e0601c ffac48 ffe8a8'); LLAMA = R5('3e0c08 b0340c f4761c ffb650 fff0b4')  # fuego más oscuro que FUE: no se quema al sumarse
MAR2 = R5('08204e 1450a0 2f86d8 74c4f8 dcf4ff'); NIEVE = R5('3a5478 7c9cc0 b4cce4 dceaf6 fafdff'); TORM = R5('14284a 2e527e 5e8ab4 9cc4e0 e4f4ff')


def helice(c, t, h, r0, r1, R, delante, y=0, vueltas=1.7, g=3.4, paso=44):
    """Cinta de viento que sube enroscada: se dibuja en dos pasadas, la de atrás y la de adelante."""
    q = []
    def suelta():
        if len(q) > 2: c.p(R, T(q, g * .5, g), R=g, luz=.12 if delante else -.35); delante and c.p(R, T(q[1:-1], .5, g * .32), tono=4, linea=False)
        q.clear()
    for j in range(paso):
        u = j / (paso - 1); f = TAU * (u * vueltas - t); w = r0 + (r1 - r0) * u
        if (sin(f) > 0) == delante: q.append((w * cos(f), y - h * u + w * .3 * sin(f)))
        else: suelta()
    suelta()
def rombo(c, x, y, w, h, R, brilla=True):
    c.p(R, P((x - w, y), (x, y - h), (x + w, y), (x, y + h)), R=h, luz=.05, brilla=brilla); c.p(R, P((x - w * .5, y), (x, y - h * .5), (x + w * .5, y), (x, y + h * .5)), tono=4, linea=False, brilla=brilla)


# ═══ Tormenta ígnea ═══
@poder(92, 116, n=8, fps=11, forma='pie', paso=44)
def tormenta_ignea_2(c, t):  # llamarada con el viento enroscado
    helice(c, t, 62, 25, 15, AIR, False, 32)
    for x, h, i in ((-15, 34, -.42), (15, 36, .42)): llama(c, x * .7, 32, 8, h + 5 * onda(t, x * .1), t + x * .05, BRASA, i)
    llama(c, 0, 35, 15, 70 + 6 * onda(t, .3), t, LLAMA, 0, False); llama(c, -3, 34, 7, 44 + 5 * onda(t, .7), t + .4, BRASA, -.12, False); llama(c, 6, 34, 6, 38 + 5 * onda(t, .1), t + .2, BRASA, .16, False)
    helice(c, t, 62, 25, 15, AIR, True, 32)
    for i in range(5): u = (t + i / 5) % 1; c.d(24 * sin(TAU * u + i * 2), 14 - u * 62, FUE[4 - int(u * 3)], 3 if u < .5 else 2, 3 if u < .5 else 2, True)
@poder(96, 108, n=8, fps=14, r=24)
def tormenta_ignea_remolinos(c, t, r=24):  # remolino de fuego
    for i in range(6): a = TAU * (t + i / 6); sin(a) < 0 and llama(c, 25 * cos(a), 18 + 7 * sin(a), 5, 17, t + i * .3, BRASA)
    embudo(c, 36, t, LLAMA, 58, n=8, base=.2)
    for i in range(6): a = TAU * (t + i / 6); sin(a) >= 0 and llama(c, 25 * cos(a), 20 + 7 * sin(a), 5.4, 19, t + i * .3, FUE)
    for i in range(3): a = TAU * (t + i / 3); llama(c, 20 * cos(a), -42 + 5 * sin(a), 5, 16, t + i * .4, FUE)

# ═══ Electrocución ═══
@poder(72, 60, n=4, fps=20, tramo=1)
def electrocucion_2(c, t):  # chorro de agua con dos rayos trenzados
    for f, w in ((0, 5.4), (.5, 4)): cinta(c, MAR2, 9, 1, f - t, w, 1); cinta(c, MAR2, 9, 1, f - t, w * .55, 2)
    for i in range(3): x = lado(c, i * 24 + t * 72); c.p(MAR2, E(x, 17 * (1 if i % 2 else -1), 2.4, 1.8), tono=3, linea=False)
    zig(c, RAY, 19, 3.2, 40 + int(t * 4), 7); zig(c, RAY, 12, 1.8, 70 + int(t * 4), 9)
@poder(112, 104, n=6, fps=22, una=True)
def electrocucion_2_golpe(c, k):
    salpicadura(c, k, 40, MAR2, 11, 3, 5, .6); k > .25 and aro(c, k, 42, MAR2, 2.6, 2)
    for i in range(6): a = TAU * i / 6 + k * .6; rayo(c, [pol(6 + 14 * k, a), pol(44 * min(1, .55 + k), a + .25)], 2.4 * (1 - k) + .4, RAY, i + int(k * 5) * 7, 6)
    k < .5 and chispa(c, 0, 0, 24 * (1 - k), RAY, 4, k * 2)
@poder(116, 92, n=6, fps=11, r=44, lum=.22)
def electrocucion_charcos(c, t, r=44):
    suelo(c, r, MAR2, 20, 6, .16, 235, .66); f = lambda q: V(q[0], q[1] * .66)
    c.p(MAR2, [E(0, 0, r * .8, r * .5), ('-', E(0, 0, r * .76, r * .47))], tono=1, linea=False, dentro=MAR2)
    for i in range(3): u = (t + i / 3) % 1; p = f(pol(r * .5, i * 2.1)); c.p(MAR2, [E(*p, 11 * u + 1, 7 * u + 1), ('-', E(*p, 11 * u - .8, 7 * u - .4))], tono=4 if u < .6 else 3, linea=False, dentro=MAR2) if u < .85 else None
    s = int(t * 6)
    for i in range(3): a = i * 2.1 + s * 1.3; rayo(c, [f(pol(r * .2, a)), f(pol(r * .6, a + .5)), f(pol(r * .95, a + .2))], 1.7, RAY, s * 5 + i, 5)
    for i in range(3): p = f(pol(r * .8, s * 2.2 + i * 2.1)); rayo(c, [p, p + V(3, -13)], 1.2, RAY, s + i, 3)

# ═══ Avalancha ═══
def cumbre(c, x, y, w, h, i=0, R=HIER):
    """Pico de roca con la punta nevada."""
    pico(c, x, y, w, h, R, i, .25); q = lambda u, v: V(x, y) + rot((u * w, -v * h), i)
    c.p(NIEVE, P(q(-.44, .56), q(0, 1.02), q(.42, .5), q(.22, .56), q(.08, .42), q(-.1, .6), q(-.26, .46)), R=w * .5, linea=False, luz=.08)
@poder(108, 112, n=4, fps=9, cae=1)
def avalancha_2_cae(c, t):  # peñasco nevado con púas de hielo
    for i in range(4): u = (t + i / 4) % 1; c.p(NIEVE, E(-20 + i * 13 + 5 * onda(u, i * .3), -26 - 22 * u, 8 * (1 - u) + 1.5, 7 * (1 - u) + 1), R=6, tex=.2)
    for x, y, w, h, i in ((-25, 0, 6, 16, -1.2), (26, 2, 6, 16, 1.2), (-15, -18, 7, 19, -.5), (17, -17, 7, 18, .5), (1, -23, 8, 21, 0)): gema(c, x, y, w, h, HIELO, i, True)
    roca(c, 0, 6, 27, 25, HIER, 4, n=10, tex=.28); c.p(NIEVE, B((-27, -2), (-18, -16), (0, -21), (18, -16), (27, -3), (17, -5), (10, 2), (2, -6), (-7, 3), (-15, -5)), R=8, tex=.12, luz=.05)
    c.l(HIER, [(-8, 12), (0, 16), (3, 24)], 1.8, 0); gema(c, 13, 16, 4, 9, HIELO, .9, True); gema(c, -14, 18, 4, 9, HIELO, -.8, True)
@poder(340, 300, n=9, fps=16, una=True)
def avalancha_2_golpe(c, k):  # sale una montaña entre la nieve
    e = min(1, .3 + k * 1.15); g = crece(k, .25)
    for i in range(14):
        a = TAU * i / 14; d = 118 * e; z = 25 * (1.05 - k); sin(a) < .2 and z > 1 and c.p(NIEVE, E(cos(a) * d, sin(a) * d * .7, z, z * .85), R=13, tex=.2)
    if g > .06:
        for x, y, w, h, i in ((-58, -2, 22, 58, -.3), (60, 0, 22, 54, .3), (-26, -8, 27, 86, -.1), (30, -8, 26, 78, .13), (0, 4, 34, 112, 0)): cumbre(c, x, y, w, h * g, i)
        for x, y, w, h, i in ((-74, 14, 9, 24, -.6), (76, 16, 9, 24, .6), (-38, 26, 11, 30, -.3), (40, 28, 11, 30, .3), (0, 34, 12, 32, 0)): gema(c, x, y - h * g * .6, w, h * g, HIELO, i, True)
    for i in range(14):
        a = TAU * i / 14; d = 118 * e; z = 25 * (1.05 - k); sin(a) >= .2 and z > 1 and c.p(NIEVE, E(cos(a) * d, sin(a) * d * .7, z, z * .85), R=13, tex=.2)
    cascotes(c, 122, k, HIER, 9, 3, 9); cascotes(c, 112, k, HIELO, 8, 8, 7, brilla=True)
@poder(76, 76, n=4, fps=8)
def avalancha_bola(c, t):
    c.p(NIEVE, B(*[pol(27 * (.95 + .09 * az(i, 3)), TAU * i / 14) for i in range(14)], n=3), R=22, tex=.2, luz=.06)
    for a, d, s in ((.4, 15, 7), (2.3, 17, 6), (3.7, 12, 7.4), (5.2, 18, 5.4)): p = pol(d, a); roca(c, *p, s, s * .85, HIER, a, n=7)
    for a in (1.3, 3., 4.5, 6.): p = pol(24, a); gema(c, *p, 3.4, 8.4, HIELO, a + pi / 2, True)
    for a, d in ((1.9, 7), (.9, 21), (4.4, 6)): c.p(NIEVE, E(*pol(d, a), 3.4, 2.6, a), tono=4, linea=False)
@poder(132, 120, n=6, fps=20, una=True)
def avalancha_bola_golpe(c, k):
    k < .6 and c.p(NIEVE, E(0, 0, 26 * (1 - k), 20 * (1 - k)), R=12, tex=.2, linea=False); petalos(c, k, 44, NIEVE, 11, .62, .8, 0, 'humo', 2, False, .8); petalos(c, k, 42, HIELO, 7, .26, .8, .3, 'cristal', 4)
    cascotes(c, 44, k, HIER, 7, 2, 5)

# ═══ Eclipse ═══
@poder(96, 96, n=6, fps=12, forma='radial', paso=40, alterna='eclipse_2_b', lum=.3)
def eclipse_2(c, t):  # luna negra con filo dorado
    for i in range(3): y = (i - 1) * 17; c.p(GLIFO, P((4, y - 5), (31 + 4 * onda(t, i * .3) - abs(y) * .5, y * 1.05), (4, y + 5)), R=4, luz=.05, brilla=True)
    c.p(NOCHE, B((17, 0), (10, -21), (-8, -34), (-15, -17), (-18, 0), (-15, 17), (-8, 34), (10, 21)), R=11, tex=.2, luz=.05)
    c.p(SOL, T(curva((-7, -32), (24, 0), (-7, 32), 16), 1.6, 1.6), tono=3, brilla=True, linea=False)
    for x, y, r in ((1, -13, 3.4), (4, 9, 4.2), (-9, 0, 3)): c.p(NOCHE, E(x, y, r), tono=0, linea=False); c.p(NOCHE, E(x + .8, y + .8, r * .6), tono=3, linea=False)
@poder(96, 88, n=6, fps=12, lum=.3)
def eclipse_2_b(c, t):  # sol con púas de luz
    for i in range(5): a = (i - 2) * .5; llama(c, *pol(9, a), 5, 25 + 4 * onda(t, i * .3) - abs(i - 2) * 3, t + i * .3, BRASA if i % 2 else SOL, a + pi / 2)
    c.p(SOL, B((14, 0), (8, -13), (-7, -20), (-12, -9), (-13, 0), (-12, 9), (-7, 20), (8, 13)), R=9, luz=.02, brilla=True); c.p(SOL, B((9, 0), (4, -8), (-5, -12), (-6, 0), (-5, 12), (4, 8)), tono=3, linea=False, brilla=True)
    c.p(NOCHE, T(curva((-7, -19), (-16, 0), (-7, 19), 10), 1.6, 1.6), tono=2, linea=False)
@poder(120, 120, n=8, fps=10)
def eclipse_sol(c, t):
    for i in range(12): a = TAU * (i + t) / 12; llama(c, *pol(25, a), 6, (24 if i % 2 else 16) + 4 * onda(t, i * .29), t + i * .3, SOL if i % 2 else BRASA, a + pi / 2)
    c.p(SOL, E(0, 0, 27.4), linea=False, tono=2, brilla=True); c.p(SOL, E(0, 0, 25.6), linea=False, tono=4, brilla=True); c.p(NOCHE, E(0, 0, 24), R=22, tex=.22, linea=False, luz=-.25)
    for i in range(3): a = TAU * t + i * TAU / 3; c.p(GLIFO, T([pol(18 - j * 1.2, a + j * .16) for j in range(8)], .6, 1.7), tono=1, linea=False)
    chispa(c, *pol(25, -.8), 11 + 3 * onda(t), SOL, 4, .4)
@poder(56, 24, n=4, fps=20, tramo=1)
def eclipse_sol_rayo(c, t):
    haz(c, 11, t, SOL, .26, .16)
    for i in range(2): x = lado(c, i * 28 + t * 56); c.p(NOCHE, E(x, 6 * (1 if i else -1), 2.2, 1.4), tono=2, linea=False)

# ═══ Magma ═══
@poder(92, 92, n=8, fps=10)
def magma_2(c, t, s=16):  # núcleo de lava con la corteza rota en placas que flotan
    for i in range(8): a = TAU * i / 8; llama(c, *pol(13, a), 4.6, 13 + 3 * onda(t * 2, i * .3), t * 2 + i * .4, BRASA, a + pi / 2)
    c.p(BRASA, E(0, 0, 17), R=16, tono=2, brilla=True); c.p(FUE, E(0, 0, 9), R=10, tono=2, linea=False); g = TAU * t / 6
    for i in range(6):
        a = g + TAU * i / 6; d = 1.6 + 1.1 * onda(t, i / 6); q = lambda r, b: pol(r, a + b, pol(d, a)); c.p(ROCA, P(q(7.4, -.36), q(17.6, -.44), q(20.6, 0), q(17, .44), q(7.4, .36)), R=5, tex=.25, luz=.04)
    c.p(FUE, E(0, 0, 4.6 + .6 * onda(t * 2)), tono=3, linea=False, brilla=True)
@poder(84, 72, n=6, fps=8, r=30)
def magma_reguero(c, t, r=30):  # costra que se enfría con la lava asomando
    f = lambda q: V(q[0], q[1] * .8); m = [1.02, .84, 1.06, .8, .96, 1.08, .84, .94, .78, 1.04, .86, 1.0, .8]; q = lambda k: B(*[f(pol(r * k * m[i], TAU * i / 13)) for i in range(13)], n=3)
    c.p(CORT, q(1), R=5, tex=.3, luz=-.2); c.p(BRASA, q(.84), tono=2, linea=False, brilla=True); c.p(FUE, q(.5 + .05 * onda(t, .3)), tono=2, linea=False, brilla=True)
    for i in range(7):
        a = i * TAU / 6 if i < 6 else 0; d = 16 if i < 6 else 0; z = 7.6 if i < 6 else 6.4
        c.p(CORT, P(*[f(pol(z * (.86 + .3 * az(j, i)), TAU * j / 7 + i, pol(d + .5 * onda(t, i * .2), a + .2))) for j in range(7)]), R=4, tex=.3, linea=False, luz=-.22)
    u = t; p = f(pol(9, .75)); c.p(CAL, E(*p, 2.6 * sin(pi * u) + .4, 2 * sin(pi * u) + .4), tono=3, linea=False, brilla=True)

# ═══ Ventisca ═══
@poder(264, 240, n=8, fps=9)
def ventisca_2(c, t, r=90):  # frente de tormenta con cara de viento
    nube(c, TORM, 13, 70, 30, t, ap=.76, tex=.24, luz=-.02, sem=3)
    for i in range(3): a = TAU * t + i * TAU / 3; c.p(HIELO, T([((58 + j * 4) * cos(a + j * .17), (44 + j * 3) * sin(a + j * .17)) for j in range(13)], .8, 5), tono=3, linea=False); c.p(HIELO, T([((58 + j * 4) * cos(a + j * .17), (44 + j * 3) * sin(a + j * .17)) for j in range(4, 13)], .4, 1.7), tono=4, linea=False, brilla=True)
    y = 3 * onda(t); O = R5('08122a 10203e 1c3a66 3a6a9c 8cc0e4')
    for l in (-1, 1): c.p(O, P((l * 12, -8 + y), (l * 40, -24 + y), (l * 38, -4 + y), (l * 22, 2 + y)), R=5, luz=-.2); c.p(HIELO, E(l * 27, -9 + y, 5, 4), tono=4, linea=False, brilla=True); c.p(TORM, T([(l * 9, -15 + y), (l * 24, -27 + y), (l * 44, -31 + y)], 5, 3), R=4, luz=.1, tex=.15)
    b = 1 + .16 * onda(t, .25); c.p(O, E(0, 26 + y, 15 * b, 12 * b), R=8, luz=-.2)
    for i in range(3): u = (t + i / 3) % 1; c.p(NIEVE, [E(0, 27 + y + 26 * u, 9 + 20 * u, 5 + 9 * u), ('-', E(0, 25 + y + 26 * u, 8 + 19 * u, 4 + 8 * u))], tono=4 if u < .5 else 3, linea=False) if u < .8 else None
    for i in range(9): a = TAU * (t + az(i)); d = 62 + 34 * az(i, 3); p = (d * cos(a), d * .8 * sin(a)); copo(c, *p, 7 + 5 * az(i, 1), HIELO, a, 1.8) if i % 3 else gema(c, *p, 4.6, 12, HIELO, a + pi / 2, True)
@poder(44, 72, n=4, fps=14, cae=1, r=36)
def ventisca_granizo(c, t):
    for i, x in enumerate((-6, 5, 0)): u = (t + i / 3) % 1; c.l(HIELO, [(x + 8, -22 - 8 * u), (x + 3, -8)], 2, 2 + i % 2)
    pedron(c, 11.5, t * TAU / 4, ESCAR, 4, 8, 0, 4, .2); c.p(ESCAR, E(-3, 0, 4, 2.6, -.6), tono=4, linea=False, brilla=True); c.l(ESCAR, [(2, 12), (5, 6), (9, 5)], 1.4, 1)
@poder(116, 104, n=6, fps=22, una=True, r=36)
def ventisca_granizo_golpe(c, k, r=36):
    aro(c, k, r, NIEVE, 5, 3, .8, False); petalos(c, k, r * 1.05, HIELO, 8, .3, .9, .2, 'cristal', 3); cascotes(c, r * 1.1, k, ESCAR, 8, 5, 5)
    k < .4 and chispa(c, 0, 0, 26 * (1 - k), HIELO, 4, k)

# ═══ Lanza glacial ═══
@poder(156, 68, n=6, fps=13, lum=.3)
def lanza_glacial_2(c, t, s=12):  # arpón de hielo con el mar enroscado
    y = lambda x, f: 9 * sin(TAU * (x / 46 + t + f)) * min(1, (x + 60) / 30)
    for f in (0, .5):
        q = [(x, y(x, f)) for x in range(-58, 18, 5)]; c.p(MAR2, T(q, .8, 4.4), R=3.4, luz=.08); c.p(MAR2, T(q[4:], .4, 1.4), tono=4, linea=False, brilla=True)
    c.p(ESCAR, P((-46, -2.6), (18, -4), (18, 4), (-46, 2.6)), R=3.4, luz=.05)
    for x in (-36, -22, -8): c.p(ESCAR, P((x - 4, -4), (x + 5, 0), (x - 4, 4), (x - 1, 0)), R=2, tono=3)
    for l in (-1, 1): gema(c, 14, l * 11, 4.4, 15, HIELO, pi / 2 + l * .62, True); gema(c, 26, l * 8, 4, 13, HIELO, pi / 2 + l * .36, True)
    gema(c, 40, 0, 10.6, 28, HIELO, pi / 2, True); c.p(HIELO, P((22, -1.6), (60, 0), (22, 1.6)), tono=4, linea=False, brilla=True); chispa(c, 58 - 50 * t, -4, 5, HIELO)
    for i in range(4): u = (t + i / 4) % 1; gota(c, -40 - 22 * u, (az(i) - .5) * 26, 2.6 * (1 - u) + .8, MAR2, 0)
@poder(80, 56, n=4, fps=6, tramo=1, ancho=34)
def lanza_glacial_surco(c, t):
    ESCAR = R5('20386c 38609c 5c8cc0 94c0e4 dcf0ff')
    a = [(-46 + i * 8, -15 - 3 * (az(i % 10, 1) - .5) * 2) for i in range(12)]; b = [(-46 + i * 8, 15 + 3 * (az(i % 10, 4) - .5) * 2) for i in range(12)]
    c.p(ESCAR, P(*(a + b[::-1])), R=6, tex=.12, luz=-.3, alfa=190); c.p(ESCAR, P(*([V(*p) * V(1, .56) for p in a] + [V(*p) * V(1, .5) for p in b[::-1]])), tono=2, linea=False, alfa=170)
    for x0, p in ((-24, ((0, -6), (8, 0), (4, 7))), (6, ((0, 6), (7, 0), (16, -5))), (28, ((0, -4), (6, 3)))): c.l(ESCAR, [(x0 + u, v) for u, v in p], 1.4, 3)
    for i, (x, l, h) in enumerate(((-30, -1, 11), (-12, 1, 9), (6, -1, 9), (24, 1, 12))):
        for z in rep(c, x, 10): gema(c, z, l * 14 - h * .4, 3.4, h, HIELO, l * .1 + .18 * (az(i) - .5), True)
    x = lado(c, 80 * t); chispa(c, x, -2, 5 * sin(pi * t) + .5, HIELO)

# ═══ Juicio ═══
@poder(80, 72, n=6, fps=16, tramo=1)
def juicio_2(c, t):
    haz(c, 38, t, SOL, .2, .2)
    for i in range(2): x = lado(c, i * 40 + 80 * t); rombo(c, x, 0, 9, 6, ORO2)
    zig(c, RAY, 25, 3, int(t * 6), 7); zig(c, PLAS, 27, 1.8, 9 + int(t * 6), 8)
@poder(100, 100, n=6, fps=12)
def juicio_2_punta(c, t):  # el ojo que juzga
    for i in range(12): a = TAU * (i + t) / 12; c.p(SOL if i % 2 else ORO2, P(pol(20, a - .16), pol((44 if i % 2 else 35) + 3 * onda(t, i * .3), a), pol(20, a + .16)), R=4, luz=.05, brilla=bool(i % 2))
    c.p(ORO2, E(0, 0, 24), R=8, luz=.02); c.p(SOL, E(0, 0, 20), tono=2, linea=False, brilla=True); q = [(-17, 0), (-8, -9), (0, -11.4), (8, -9), (17, 0), (8, 9), (0, 11.4), (-8, 9)]
    c.p(HUESO, B(*q, n=4), R=9, luz=.05); c.p(PLAS, E(0, 0, 8.4), R=7, luz=-.05, brilla=True); c.p(INK, E(0, 0, 3.4, 6), tono=0, linea=False); c.p(BLANCO, E(-3, -3.6, 2), tono=4, linea=False)
@poder(44, 60, n=6, fps=9)
def juicio_sentencia(c, t):  # espada que apunta al condenado
    y = 2.6 * onda(t); aureola(c, 0, -17 + y, 8, ORO2, 2, .4)
    c.p(PLAS, P((-4.4, -7 + y), (4.4, -7 + y), (3.6, 13 + y), (0, 21 + y), (-3.6, 13 + y)), R=3, luz=.05, brilla=True); c.p(PLAS, P((-1.2, -6 + y), (1.2, -6 + y), (0, 17 + y)), tono=4, linea=False, brilla=True)
    c.p(ORO2, C((-9, -8 + y), (9, -8 + y), 2.2), R=2.4); c.p(ORO2, C((0, -17 + y), (0, -10 + y), 1.8), R=2); c.p(SAN, E(0, -8 + y, 2.2), R=2, brilla=True)
@poder(180, 340, n=8, fps=20, una=True, r=46)
def juicio_sentencia_golpe(c, k, r=46):  # la espada cae y se clava
    c.oy = MARGEN + 262; f = min(1, k / .2); y = -150 * (1 - f) ** 1.4 + 6; g = 1 if k < .6 else max(0, 1 - (k - .6) / .4)
    if k > .14: aro(c, (k - .14) / .86, r, SOL, 3.4, 2, .55); petalos(c, (k - .14) / .86, r * .9, RAY, 7, .3, .8, .4, 'rayo', 3, True, .55)
    if .1 < k < .75:
        for j in range(2): rayo(c, [(-10 + 20 * j + 26 * (az(j, 3) - .5), -250), (12 * (az(j, 4) - .5), -130), (0, 0)], 3.2 * g, RAY, int(k * 8) * 3 + j, 12)
    if g > .05:
        w = 9.5 * (.55 + .45 * g); h = 96 * (.7 + .3 * g); q = lambda u, v: V(u * w, y - v * h)
        c.p(PLAS, P(q(-.9, .74), q(.9, .74), q(.8, .14), q(0, -.02), q(-.8, .14)), R=6, luz=.05, brilla=True); c.p(PLAS, P(q(-.24, .74), q(.24, .74), q(0, .06)), tono=4, linea=False, brilla=True)
        c.p(ORO2, C(q(-2.1, .77), q(2.1, .77), 4.4 * g + .8), R=4); c.p(ORO2, C(q(0, .8), q(0, .97), 3.4 * g + .6), R=3); c.p(ORO2, E(*q(0, 1.02), 5.4 * g + .6), R=4); c.p(SAN, E(*q(0, .77), 4.2 * g + .5), R=3, brilla=True)
    k > .14 and cascotes(c, r * .9, (k - .14) / .86, ORO2, 7, 4, 5, .7)


# ═══ Incendio forestal ═══
CARBON = R5('0e0a0c 24181a 3c2822 5c4030 8a6444'); PINO = R5('0c1e14 17381f 28562a 447c34 78a848')
def pino(c, x, y, h, t, fase=0., g=1.):
    """Pino que arde: copa oscura con llamas en las puntas de las ramas."""
    c.p(CARBON, T([(x, y), (x, y - h * .5), (x, y - h * .8)], 3.6 * g, 2 * g), R=3, tex=.2)
    for j in range(3):
        w = (15 - j * 3.6) * g; b = y - h * (.2 + j * .22)
        c.p(PINO, P((x - w, b), (x - w * .4, b - h * .13), (x, b - h * .36), (x + w * .4, b - h * .13), (x + w, b), (x + w * .4, b - 2), (x, b + 2), (x - w * .4, b - 2)), R=6, tex=.25, luz=-.12)
        for l in (-1, 1): llama(c, x + l * w * .8, b + 1, 4 * g, 14 * g + 3 * onda(t, fase + j * .3 + l * .2), t + fase + j * .3, BRASA, l * .25)
    llama(c, x, y - h * .8, 5.4 * g, 21 * g + 4 * onda(t, fase), t + fase, FUE)
@poder(296, 316, n=8, fps=10, lum=.35)
def incendio_forestal_2(c, t, r=120):  # en el centro despertó el árbol más viejo
    x, y, a, d = disco(c, r, .05, sem=5); q = ruidoso(x, y, 2.2, 0, 2); campo(c, R5('0c0a0c 1e1412 341f16 5a2f16 a8501a'), 1.2 + q * 1.3, d < 1); campo(c, BRASA, 2.4 + q, (np.abs(ruidoso(x, y, 1.6, 0, 7)) < .06) & (d < .96), True); c.contorno()
    o = sorted(((cos(TAU * i / 12 + .1) * 107, sin(TAU * i / 12 + .1) * 99, i) for i in range(12)), key=lambda q: q[1])
    for px, py, i in o:
        if py < 0: (pino(c, px * .94, py + 16, 58, t, i * .37) if i % 2 else llama(c, px, py + 10, 11, 40 + 5 * onda(t, i * .37), t + i * .31, LLAMA))
    b = .5 + .5 * onda(t)
    for l in (-1, 1):  # raíces y brazos
        for u, g in ((62, 7), (34, 8)): c.p(CARBON, T([(l * 10, 38), (l * u * .6, 46), (l * u, 58 + g * .6)], g, 1.4), R=5, tex=.25)
        c.p(CARBON, T([(l * 14, -8), (l * 42, -16 - 4 * b), (l * 56, -42 - 6 * b), (l * 50, -62 - 6 * b)], 8, 2.4), R=6, tex=.25)
        for k, (u, v) in enumerate(((66, -58), (40, -66), (72, -34))): c.p(CARBON, T([(l * (52 if k != 2 else 46), (-42 if k != 2 else -24) - 5 * b), (l * u, v - 6 * b)], 3.4, 1.2), R=3); llama(c, l * u, v + 2 - 6 * b, 5.4, 22 + 4 * onda(t, k * .3), t + k * .3 + l * .1, FUE)
        llama(c, l * 50, -58 - 6 * b, 6.4, 27 + 4 * onda(t, .2 * l), t + l * .2, LLAMA)
    c.p(CARBON, B((-24, 48), (-19, 10), (-23, -24), (-12, -40), (0, -34), (12, -40), (23, -24), (19, 10), (24, 48), (0, 54)), R=18, tex=.3, luz=.02)
    for p in (((-15, 44), (-11, 24), (-14, 4)), ((15, 44), (10, 22), (14, 6)), ((-2, 48), (1, 34))): c.l(CARBON, p, 2, 0)
    for k, x0 in enumerate((-15, -5, 6, 16)): llama(c, x0, -30 + 2 * abs(k - 1.5), 8, 42 - 5 * abs(k - 1.5) + 5 * onda(t, k * .27), t + k * .27, LLAMA if k % 2 else BRASA)
    for l in (-1, 1): c.p(INK, P((l * 3.4, -11), (l * 16, -20), (l * 14, -7), (l * 6, -5)), tono=0, linea=False); c.p(FUE, E(l * 9.4, -11, 3.6, 3.2), tono=3, linea=False, brilla=True)
    m = 6 * b; c.p(INK, P((-16, 6), (-9, 3), (0, 5), (9, 3), (16, 6), (12, 18 + m), (5, 23 + m), (-5, 23 + m), (-12, 18 + m)), tono=0, linea=False); c.p(BRASA, P((-11, 14 + m * .6), (-6, 10), (-2, 14), (2, 9), (6, 14), (11, 13 + m * .6), (6, 21 + m), (-6, 21 + m)), tono=2, linea=False, brilla=True)
    for x0 in (-10, -3, 4, 11): c.p(CARBON, P((x0 - 3, 4), (x0 + 3, 4), (x0, 11)), R=2, tono=2)
    for x0 in (-6, 1, 7): c.p(CARBON, P((x0 - 3, 23 + m), (x0 + 3, 23 + m), (x0, 17 + m)), R=2, tono=2)
    for px, py, i in o:
        if py >= 0: (pino(c, px * .94, py + 14, 58, t, i * .37) if i % 2 else llama(c, px, py + 10, 11, 40 + 5 * onda(t, i * .37), t + i * .31, LLAMA))
    for i in range(8): u = (t + i / 8) % 1; c.d(-96 + i * 27 + 7 * onda(u, i * .3), 30 - 130 * u, FUE[4 - int(u * 3)], 3 if u < .5 else 2, 3 if u < .5 else 2, True)
def _tronco(c, L, t, w=1.):
    """Pino tumbado con la raíz en -L/2 y la punta en +L/2."""
    x0 = -75; q = lambda u: x0 + u * L
    for l in (-1, 1): c.p(CARBON, T([(q(.02), 0), (q(.0) - 5, l * 9), (q(-.03) - 6, l * 15)], 4, 1.2), R=3)
    c.p(CARBON, T([(q(0), 0), (q(.4), 1), (q(.98), 0)], 8.4 * w, 2.4), R=7, tex=.3, luz=.05)
    for j in range(4):
        u = .3 + j * .17; g = (21 - j * 4) * w
        c.p(PINO, P((q(u) - 4, -g), (q(u + .1), -g * .4), (q(u + .27), 0), (q(u + .1), g * .4), (q(u) - 4, g), (q(u) + 3, g * .35), (q(u) - 2, 0), (q(u) + 3, -g * .35)), R=6, tex=.25, luz=-.14)
@poder(150, 76, n=6, fps=10, tramo=1, ancho=45)
def incendio_forestal_arbol(c, t):
    _tronco(c, 146, t)
    for i, (u, v, h) in enumerate(((-56, -3, 17), (-34, 4, 20), (-27, -15, 22), (-8, 6, 23), (0, -13, 24), (18, 8, 22), (24, -8, 23), (42, 3, 20), (58, 0, 17))): llama(c, u, v + 8, 5.6, h + 3 * onda(t, i * .29), t + i * .29, LLAMA if i % 2 else BRASA)
@poder(200, 130, n=6, fps=18, una=True, r=75)
def incendio_forestal_arbol_cae(c, k):  # se viene abajo
    f = min(1, k / .8); L = 146 * (.3 + .7 * f * f); w = 1.5 - .5 * f
    if k < .7: [c.l(FUE, [(-60 + L * .2, l * 26 * w), (-75 + L * .85, l * 13 * w)], 2.2, 2 + (l > 0), brilla=True) for l in (-1, 1)]
    _tronco(c, L, k, w)
    for i in range(6): u = .25 + i * .13; llama(c, -75 + u * L, 7 - (i % 2) * 12, 5.6 * w, 21 * w, k * 2 + i * .3, LLAMA if i % 2 else BRASA, -.6 * (1 - f))
    k > .74 and polvareda(c, (k - .74) / .26 * .7, 80, 14, TIE, .5, 8)

# ═══ Nube letal ═══
TOXO = R5('0e2210 24451a 467418 86ac2c d8f07c'); GASV = R5('1c0c30 402064 6c3c98 a470d0 dcb4f8')
@poder(300, 250, n=8, fps=8, lum=.3)
def nube_letal_2(c, t, r=110):  # tres calaveras en el humo; la del medio grita
    nube(c, GASV, 9, 104, 27, t, ap=.7, tex=.3, sem=4, luz=-.12); nube(c, TOXO, 13, 82, 33, t, ap=.78, tex=.3, luz=-.04)
    b = .5 + .5 * onda(t); H = R5('26361a 5c7430 98b050 d4e494 fafce0')
    for l in (-1, 1): craneo(c, l * 62, 12 + 3 * onda(t, .25 * l), 19, H, VEN, .3 + .5 * onda(t, .3 + l * .2))
    for l in (-1, 1): c.p(H, T([(l * 24, -36 - 2 * b), (l * 44, -52 - 2 * b), (l * 42, -78 - 2 * b)], 7, 1.2), R=5, luz=.05)
    craneo(c, 0, -14 - 2 * b, 37, H, VEN, .5 + .9 * b)
    for l in (-1, 1): c.p(CARM_, E(l * 15 + 3, -11 - 2 * b, 3.4 + b), tono=3, linea=False, brilla=True)
    for i in range(6): u = (t + i / 6) % 1; c.p(TOXO, E(-90 + i * 36, 52 + 22 * u - 40 * (u > .5) * 0, 9 * (1 - u) + 1.4), R=6, tex=.2)
    for i in range(3): a = TAU * t + i * TAU / 3; c.p(TOXO, T([((76 + j * 4) * cos(a + j * .15), (54 + j * 3) * sin(a + j * .15)) for j in range(11)], .8, 4), tono=3, linea=False)
@poder(92, 74, n=6, fps=13, forma='radial', paso=44)
def nube_letal_respira(c, t):  # bocanada con cara
    for i, (x, y, z) in enumerate(((-26, -13, 11), (-27, 12, 11), (-13, -20, 11), (-12, 20, 10), (0, 0, 21), (-19, 0, 15))): c.p(TOXO, E(x + 1.6 * onda(t, i * .2), y, z + 1.5 * onda(t, i * .31)), R=12, tex=.28, luz=-.02)
    for l in (-1, 1): c.p(INK, E(7, l * 8, 4.6, 4), tono=0, linea=False); c.p(VEN, E(8, l * 8, 1.7), tono=4, linea=False, brilla=True)
    c.p(INK, E(17, 0, 3 + onda(t), 4.6), tono=0, linea=False)
    for i in range(3): u = (t + i / 3) % 1; c.p(TOXO, E(22 + 14 * u, (i - 1) * 13, 4 * (1 - u) + .8), tono=3, linea=False)
@poder(236, 210, n=6, fps=14, r=100)
def nube_letal_respira_marca(c, t, r=100):  # el aire entra girando
    for i in range(12):
        u = (t + az(i, 2)) % 1; a0 = TAU * i / 12; R_ = TOXO if i % 3 else GASV; al = int(210 * min(1, u * 3) * (1 if u < .8 else (1 - u) * 5))
        al > 20 and c.p(R_, T([V(*pol(r * (1.02 - .82 * u - .03 * j), a0 + u * 1.7 + j * .085)) * V(1, .84) for j in range(6)], .8, 3.4), tono=3, linea=False, alfa=al)

# ═══ Pacto de sangre ═══
VINO = R5('1c0410 4a0a1e 86142a c83840 ff9a94')
def vampiro(c, x, y, e, a, R=VINO, M=SAN):
    """Murciélago de frente con las alas abiertas; a = aleteo -1..1."""
    for l in (-1, 1):
        q = lambda u, v: (x + l * u * e, y + v * e); p = -7 * a
        c.p(R, B(q(4, 1), q(13, -9 + p), q(24, -14 + p), q(35, -5 + p * 1.6), q(30, 1 + p), q(26, 8 + p * .6), q(20, 3 + p * .5), q(15, 11 + p * .2), q(10, 5), q(6, 10)), R=7 * e, tex=.12, luz=.02)
        for u, v in ((35, -5 + p * 1.6), (26, 8 + p * .6), (15, 11 + p * .2)): c.l(M, [q(5, -1), q(14, -8 + p), q(u - 1, v - 1)], 1.3 * e, 1)
        c.p(DIENTE, P(q(12, -9 + p), q(14, -16 + p), q(16, -10 + p)), R=2)
    c.p(R, B((x - 7 * e, y - 3 * e), (x, y - 9 * e), (x + 7 * e, y - 3 * e), (x + 6 * e, y + 8 * e), (x, y + 13 * e), (x - 6 * e, y + 8 * e)), R=7 * e, luz=.06, tex=.1)
    for l in (-1, 1): c.p(R, P((x + l * 6.6 * e, y - 3 * e), (x + l * 8 * e, y - 15 * e), (x + l * 1.6 * e, y - 8 * e)), R=3 * e, luz=.05); c.p(AMBAR, P((x + l * 1.4 * e, y - 1.4 * e), (x + l * 5.4 * e, y - 4 * e), (x + l * 4.4 * e, y - .4 * e)), tono=3, linea=False, brilla=True)
@poder(104, 82, n=8, fps=12, forma='pie', paso=62)
def pacto_sangre_2(c, t):  # señor de los murciélagos con el corazón encendido
    a = onda(t); y = -2 - a * 2.6; vampiro(c, 0, y, 1.12, a)
    h = 1 + .16 * max(0, onda(t * 2)); c.p(SAN, B((0, y + 11 * h), (-5 * h, y + 5), (-2.8 * h, y + 1.6), (0, y + 4), (2.8 * h, y + 1.6), (5 * h, y + 5)), R=4, luz=.05, brilla=True)
    for l in (-1, 1): c.p(DIENTE, P((l * .8, y + .4), (l * 2.8, y + .4), (l * 1.8, y + 4.4)), linea=False, tono=4)
    c.p(ORO, P((-5.4, y - 9), (-6.6, y - 17), (-2.6, y - 13), (0, y - 19), (2.6, y - 13), (6.6, y - 17), (5.4, y - 9)), R=3, luz=.05)
    for i, x in enumerate((-22, 0, 20)): u = (t + i / 3) % 1; gota(c, x, 10 + 18 * u + (4 if i == 1 else 0), 2.8 * (1 - u) + .6, SAN)
@poder(52, 56, n=6, fps=16)
def pacto_sangre_murcielagos(c, t):  # vuela hacia +x
    f = onda(t)
    for l in (-1, 1): w = 13 + 8 * f; c.p(VINO, B((5, l * 3), (3, l * w * .8), (-5, l * (w + 5)), (-9, l * w * .92), (-12, l * w * .55), (-14, l * w * .8), (-15, l * 3)), R=5, luz=.02, tex=.1); c.l(SAN, [(3, l * 3), (0, l * w * .7), (-5, l * (w + 3))], 1.3, 2)
    c.p(VINO, B((-15, 0), (-6, -5), (6, -5.4), (13, 0), (6, 5.4), (-6, 5)), R=5, luz=.08)
    for l in (-1, 1): c.p(VINO, P((3, l * 4), (0, l * 9), (7, l * 4.6)), R=2); c.p(AMBAR, E(8, l * 2.4, 1.6), tono=4, linea=False, brilla=True)
    c.p(DIENTE, P((12, -1.6), (16.4, 0), (12, 1.6)), linea=False, tono=4); u = t; c.d(-18 - 8 * u, 2 * onda(t, .3), SAN[3], 3 if u < .5 else 2, 3 if u < .5 else 2)

# ═══ Tormenta magnética ═══
@poder(68, 68, n=6, fps=20)
def tormenta_magnetica_2(c, t, s=12):  # doble sierra que gira al revés
    for i in range(6):  # hojas curvas con filo claro
        a = TAU * i / 6 - TAU / 6 * t; q = lambda r, b: pol(r, a + b)
        c.p(ACER_, P(q(9, -.5), q(19, -.34), q(29, .22), q(20, .34), q(10, .5)), R=5, luz=.03); c.p(MET, P(q(19, -.34), q(29, .22), q(20, .04)), tono=4, linea=False)
    c.p(ACER_, E(0, 0, 13.4), R=9, luz=.04); c.p(ORO2, [E(0, 0, 11.4), ('-', E(0, 0, 9))], R=2, luz=.1, linea=False)
    for i in range(4): a = TAU * i / 4 + TAU / 4 * t; c.d(pol(10.2, a)[0] - 1, pol(10.2, a)[1] - 1, INK[0], 2, 2)
    c.p(INK, E(0, 0, 8), tono=0, linea=False); c.p(PLAS, E(0, 0, 5.4 + .6 * onda(t * 2)), tono=2, linea=False, brilla=True); c.p(PLAS, E(0, 0, 3), tono=4, linea=False, brilla=True)
    for i in range(2): b = pi * i + int(t * 6) * 1.1; rayo(c, [pol(7, b), pol(18, b + .5), pol(30, b + .2)], 1.4, RAY, i + int(t * 6) * 7, 4)
@poder(72, 32, n=5, fps=22, tramo=1)
def tormenta_magnetica_cerca(c, t):
    j = int(t * 5); zig(c, PLAS, 13, 3.4, 20 + j, 7); zig(c, RAY, 15, 1.8, 50 + j, 9)
    for i in range(3): x = lado(c, i * 24 + 72 * t); chispa(c, x, 7 * onda(t, i * .37), 4.6, RAY)

# ═══ Lodo ═══
CIENO = R5('1a120e 33241a 57402a 86683f b8986a')
@poder(284, 280, n=8, fps=7)
def lodo_2(c, t, r=120):  # el pantano tiene cara
    x, y, a, d = disco(c, r, .06, sem=7); q = ruidoso(x, y, 1.1, t, 4); campo(c, CIENO, 1.5 + q * 1.1 + (d > .9) * 1.1 + (np.abs(q - .2) < .05) * 1., d < 1); c.contorno(); b = .5 + .5 * onda(t)
    for g, z in ((1, 0), (.86, 1)): c.p(CIENO, B((-52 * g, 34 * g), (-60 * g, -12 * g), (-40 * g, -44 * g), (0, -54 * g), (40 * g, -44 * g), (60 * g, -12 * g), (52 * g, 34 * g), (0, 56 * g)), R=20, tex=.18, luz=-.06 + .1 * z, linea=False)
    for l in (-1, 1):
        c.p(INK, B((l * 9, -9), (l * 24, -21), (l * 38, -14), (l * 27, 0)), tono=0, linea=False); c.p(CIENO, T([(l * 6, -16), (l * 24, -29), (l * 42, -22)], 5.4, 3.4), R=4, luz=.08, tex=.15); c.p(AMBAR, E(l * 23, -10, 3.8 + b, 3.4), tono=3, linea=False, brilla=True)
        for u in (30, 38): v = (t * .5 + u * .03) % 1; c.p(CIENO, T([(l * u, 0), (l * (u + 1), 9 + 15 * v)], 2.4, 1.8), tono=1, linea=False)
    c.p(INK, B((-30, 18), (-14, 11), (0, 14), (14, 11), (30, 18), (20, 32 + 9 * b), (0, 38 + 11 * b), (-20, 32 + 9 * b)), tono=0, linea=False)
    for i in range(5): u = -20 + i * 10; c.p(CIENO, T([(u, 12 + abs(u) * .12), (u + 1.5, 21 + 6 * b + 3 * az(i))], 3.4, 1.4), R=3, luz=.1)
    for i in range(6): u = (t + i / 6) % 1; p = pol(76 + 18 * az(i, 9), i * TAU / 6 + .5); c.p(CIENO, E(*p, 11 * u + 1, 9 * u + 1), R=7, luz=.1) if u < .75 else c.p(CIENO, [E(*p, 14, 9), ('-', E(*p, 11, 6.4))], tono=3, linea=False)
    for i, (px, py, g) in enumerate(((-84, 38, .3), (82, 46, -.4), (70, -62, 2.6))): hueso_(c, px, py, 17, g + .06 * onda(t, i * .3))
    for i in range(10): p = pol(110, i * TAU / 10 + .3); [c.p(PINO, T([p + V(l * 3, 5), p + V(l * 4, -6), p + V(l * 7 + 2 * onda(t, i * .2), -19 + abs(l) * 4)], 1.8, .6), R=2) for l in (-1, 0, 1)]
@poder(84, 76, n=6, fps=9)
def lodo_manos(c, t):  # dos manos que aprietan y dejan ver lo del medio
    b = .5 + .5 * onda(t); c.p(CIENO, [E(0, 22, 33, 10), ('-', E(0, 19, 18, 4.6))], R=5, tex=.2, luz=-.05)
    for l in (-1, 1):
        q = lambda u, v: (l * u, v); z = 3.4 * b
        c.p(CIENO, T([q(31, 24), q(33, 8), q(27 - z, -4)], 7.4, 7), R=7, tex=.2, luz=.03)
        for k, (u, v, w) in enumerate(((25, -13, 11), (27, -4, 8), (26, 5, 8))): c.p(CIENO, T([q(u + 3 - z, v), q(u - 8 - z, v - 3 + k), q(w - z * .8, v + 3)], 3.8, 2.4), R=3, luz=.08)
        c.p(CIENO, T([q(28 - z, 11), q(18 - z, 15)], 3.8, 2.8), R=3, luz=.05); u = (t + (l > 0) * .5) % 1; c.p(CIENO, E(l * 30, 14 + 14 * u, 2.6 * (1 - u) + .6), tono=3, linea=False)

# ═══ Choque térmico ═══
def dragon(c, t, R, ojo, hielo=False):
    """Cabeza de dragón que embiste hacia +x."""
    b = 2.6 + 2 * onda(t)
    for i, (y, l) in enumerate(((-17, 20), (17, 20), (-9, 30), (9, 30), (0, 34))):
        if hielo: gema(c, -14 - l * .45, y, 5, l * .74, HIELO, -pi / 2 - y * .022, True)
        else: llama(c, -8, y, 7.4, l + 5 * onda(t, i * .23), t + i * .3, BRASA if i < 2 else FUE, -pi / 2 - y * .02)
    c.p(R, B((-15, 3), (0, 5), (15, 7 + b), (29, 6 + b), (22, 12 + b), (4, 15), (-13, 13)), R=6, luz=-.06, tex=.1)
    c.p(R, B((-17, 6), (-19, -8), (-7, -16), (7, -12), (21, -10), (33, -4), (32, 2), (16, 3), (2, 7)), R=9, luz=.05, tex=.1)
    for x, y in ((10, 4), (18, 2.6), (26, 1.8)): c.p(DIENTE, P((x - 2.4, y), (x + 2.4, y), (x + .6, y + 6)), R=2, linea=False, tono=4)
    for x, y in ((14, 7), (22, 6)): c.p(DIENTE, P((x - 2, y + b), (x + 2, y + b), (x + .4, y - 4 + b)), R=2, linea=False, tono=4)
    c.p(R, T([(-6, -13), (-20, -23), (-34, -23)], 4.6, .8), R=3, luz=.1); c.p(R, T([(2, -12), (-9, -20), (-20, -19)], 3, .6), R=2, luz=.1); c.p(INK, P((0, -3.4), (16, -8.6), (13, -.6), (5, .2)), tono=0, linea=False); c.p(ojo, P((4, -3), (14, -6.6), (11, -1.6)), tono=4, linea=False, brilla=True); c.d(28, -4, INK[0], 2, 2)
@poder(116, 84, n=6, fps=12, forma='radial', paso=58, alterna='choque_termico_2_b', lum=.35)
def choque_termico_2(c, t): dragon(c, t, R5('2c0808 641409 a83410 dc6c20 ffb45c'), CAL)
@poder(116, 84, n=6, fps=12, lum=.35)
def choque_termico_2_b(c, t): dragon(c, t, R5('0a1c44 16407c 2c6cb0 5ca4dc b4e2fa'), HIELO, True); [copo(c, -34 + 62 * ((t + i / 3) % 1), (i - 1) * 25, 4.4, HIELO, t + i, 1.1) for i in range(3)]
VAPO = R5('8894a6 b4bfcc d6dde6 eef2f6 ffffff')
@poder(140, 128, n=8, fps=9, r=50, lum=.1)
def choque_termico_vapor(c, t, r=50):  # brota del piso y se deshace hacia arriba
    for i in range(5): a = TAU * i / 5 + .3; c.p(BRASA if i % 2 else HIELO, E(*(pol(27, a) * V(1, .42) + V(0, 25)), 10 + onda(t, i * .3), 4.6), tono=2, linea=False, alfa=150)
    for u, i in sorted((((t + i / 11) % 1, i) for i in range(11)), reverse=True):  # las de arriba, más viejas, quedan atrás
        x = (az(i, 3) - .5) * 64 + 8 * onda(u, i * .3); y = 25 - 66 * u; z = (7 + 13 * u) * (1 if u < .72 else max(0, 1 - (u - .72) / .28)); al = int(225 - 95 * u)
        if z > 1.6: c.p(VAPO, B(*[pol(z * (.86 + .24 * az(j, i)), TAU * j / 7 + i, (x, y)) for j in range(7)]), R=z, linea=False, luz=.06, alfa=al); c.p(VAPO, E(x - z * .28, y - z * .3, z * .5, z * .4), tono=4, linea=False, alfa=al)
    for i in range(5): u = (t * 2 + i / 5) % 1; x = -30 + i * 15; c.p(VAPO, T([(x + 4 * sin(TAU * u + j * .9), 26 - 46 * u - j * 5) for j in range(5)], 2.4 * (1 - u) + .4, .5), tono=4, linea=False, alfa=230)

# ═══ Ascensión ═══
ANIMA = R5('0c3a54 1c7494 4cb8cc a0ecec f0ffff')
@poder(112, 84, n=8, fps=12, tramo=1, lum=.3)
def ascension_2(c, t):  # almas que suben enroscadas
    for f in (0, .5): cinta(c, ANIMA, 27, 1, f - t, 5, 1)
    haz(c, 36, t, ANIMA, .12, .2)
    for f in (0, .5): cinta(c, ANIMA, 27, 1, f - t, 1.8, 3)
    for i in range(2):
        for x in rep(c, lado(c, i * 56 + 112 * t), 34): alma(c, x, 21 * (1 if i else -1) * cos(TAU * t * 1), .92, t + i * .5, ESP, .6)
@poder(124, 116, n=6, fps=12)
def ascension_2_punta(c, t):  # querubín: cara de alma entre seis alas
    for l in (-1, 1):
        for a, L_, n in ((.95, 32, 3), (-.95, 34, 3), (0, 42, 4)):
            for j in range(n): g = (a + (j - (n - 1) / 2) * .22) * l + .1 * onda(t) * l * (1 if a else -1); an = g if l > 0 else pi + g; pluma(c, *pol(13, an), L_ - 4 * abs(j - (n - 1) / 2), an, ANIMA if j % 2 else ESP, .28)
    c.p(ESP, E(0, 0, 19), R=15, luz=.08, brilla=True)
    for l in (-1, 1): c.p(ANIMA, E(l * 7, -2, 3.4, 5), tono=0, linea=False)
    c.p(ANIMA, E(0, 9, 3.4, 4 + onda(t)), tono=0, linea=False); aureola(c, 0, -27 + 1.5 * onda(t), 13, ORO2, 2.6, .36)
@poder(52, 32, n=6, fps=12)
def ascension_plumas(c, t):
    w = 2 * onda(t); q = lambda u, v: (u, v + w * (.4 - u / 40)); c.p(ANIMA, B(q(-18, 0), q(-9, -8), q(6, -7.4), q(20, 0), q(6, 4.6), q(-9, 6)), R=5, luz=.06); c.l(ANIMA, [q(-21, 0), q(15, 0)], 1.4, 4, brilla=True)
    for x in (-10, -3, 4): c.l(ANIMA, [q(x, 0), q(x - 5, -6)], 1, 1); c.l(ANIMA, [q(x, 0), q(x - 5, 4.6)], 1, 1)
    chispa(c, 16 - 30 * t, -9 + 3 * onda(t), 3.6, ESP)

# ═══ Singularidad ═══
GALAX = R5('080418 181048 302a94 6070d4 dce4ff')
@poder(548, 540, n=6, fps=10, lum=.3)
def singularidad_2(c, t, r=220):  # se está comiendo un planeta
    vortice(c, r, GALAX, t, 5, 6.4, .2, 2); x, y, a, d = disco(c, r, 0)
    for e, R, inc in ((1., MAG, .5), (.8, ORO2, -.22)):  # discos cruzados
        u = x * cos(inc) + y * sin(inc); v = -x * sin(inc) + y * cos(inc); z = np.hypot(u / (r * e), v / (r * e * .2)); m = (z < 1) & (z > .66) & ~((v < 0) & (d < .22)); campo(c, R, 3.4 - np.abs(z - .82) * 9 + S_(np.arctan2(v, u) * 7 + TAU * t) * .9, m, True)
    m = d < .215; campo(c, INK, np.zeros(d.shape), m, False); [campo(c, R, np.full(d.shape, v), (d > z) & (d < z + g), True) for z, g, R, v in ((.215, .02, LUZ_, 4.), (.262, .008, MAG, 3.))]
    p = pol(168, -.7); T_ = R5('123048 1f5c74 3c9488 88c89c dcf0c4'); c.p(T_, E(*p, 25), R=22, tex=.25, luz=.02); c.p(T_, B(p + V(-20, -4), p + V(-4, -11), p + V(10, -4), p + V(0, 5)), tono=3, linea=False, dentro=T_)
    for i in range(9): u = (t + i / 9) % 1; q = pol(150 - 96 * u, -.7 + .28 + u * 2.6); z = 8 * (1 - u) + 1.6; c.p(T_ if i % 2 else BRASA, P(*[pol(z * (.8 + .4 * az(j, i)), j + u * 5, q) for j in range(6)]), R=4, tex=.2)
    for i in range(10): u = (t + i / 10) % 1; p = pol(196 * (1 - u) + 56, i * 1.9 + u * 2.2); chispa(c, *p, 9 * (1 - u) + 2, LUZ_ if i % 3 else VIOL)
@poder(60, 60, n=6, fps=14)
def singularidad_disco(c, t):
    for i in range(4): a = TAU * (t + i) / 4; c.p(MAG, T([pol(15 + j * 1.6, a - j * .2) for j in range(7)], 3.4, .6), tono=2, linea=False, brilla=True)
    c.p(GALAX, E(0, 0, 15), R=13, luz=-.05); c.p(MAG, E(0, 0, 9 + onda(t)), tono=2, linea=False, brilla=True); c.p(LUZ_, E(-1, -1, 4.6), tono=4, linea=False, brilla=True); orbitas(c, 17, t, ORO2, 1, .34, 1.6, 2.6)


# ═══ Apocalipsis ═══
IGNEA = R5('0e0a14 2a2030 4c3c50 78647c b09ab0'); ASCUA = R5('2a0808 6c1808 b43c14 e87424 ffb050')
@poder(112, 164, n=6, fps=14, cae=1)
def apocalipsis_2_cae(c, t):  # calavera de piedra envuelta en fuego
    for l, h in ((-17, 46), (17, 46), (-9, 64), (9, 64), (0, 80)): llama(c, l + 4, 8, 12, h * .8 + 4 * onda(t, l * .1), t + l * .06, BRASA if abs(l) > 10 else LLAMA, .32)
    craneo(c, 0, 20, 23, IGNEA, FUE, .8)
    for g in ([(-19, 8), (-11, 12), (-13, 18)], [(14, 6), (8, 10), (12, 15)], [(-4, 0), (1, 6), (-1, 11)]): c.l(FUE, g, 1.8, 2, brilla=True, dentro=IGNEA)
    for i in range(3): a = i * 2.1 + int(t * 6) * 1.1; rayo(c, [pol(17, a, (0, 20)), pol(36, a + .5, (0, 20))], 1.8, RAY, i + int(t * 6) * 5, 5)
def hongo(c, k, h, w):
    """Columna y sombrero de una explosión; h y w ya vienen escalados por k."""
    if h < 6: return
    c.p(BRASA, B((-w * .34, 4), (-w * .2, -h * .45), (-w * .4, -h * .78), (w * .4, -h * .78), (w * .2, -h * .45), (w * .34, 4)), R=w * .3, tex=.12)
    for i in range(7): a = pi + pi * i / 6; c.p(IGNEA, E(cos(a) * w * .78, -h * .84 + sin(a) * w * .34, w * .33), R=w * .24, tex=.2)
    for i in range(6): c.p(BRASA, E((-1 + i * .4) * w * .66, -h * .8 + (i % 2) * w * .08, w * .28, w * .22), R=w * .2, tex=.14, brilla=k < .5)
    c.p(LLAMA, E(0, -h * .92, w * .52, w * .34), R=w * .3, luz=.02, brilla=k < .5)
@poder(372, 400, n=9, fps=16, una=True, lum=.25)
def apocalipsis_2_golpe(c, k):  # hongo de fuego con rayos
    c.oy = MARGEN + 232; g = crece(k, .3); e = min(1, .4 + k)
    c.p(IGNEA, B(*[pol(92 * e * (.86 + .2 * az(i)), TAU * i / 13) * V(1, .7) for i in range(13)]), R=18, tex=.3, alfa=int(235 * (1 if k < .7 else 1 - (k - .7) * 2.6)))
    petalos(c, k, 122, ASCUA, 13, .34, 1, .1, 'llama', 2, k < .4, .76); petalos(c, min(1, k * 1.1), 84, FUE, 9, .34, 1, .4, 'llama', 5, k < .4, .76); aro(c, k, 124, FUE, 4, 2, .78)
    hongo(c, k, 168 * g, 74 * g)
    if k < .78: [rayo(c, [V(*pol(22, a)) * V(1, .8), V(*pol(122 * min(1, .5 + k), a + .3)) * V(1, .8)], 2.8, RAY, i + int(k * 9) * 9, 10) for i, a in enumerate(TAU * j / 7 + k for j in range(7))]
    cascotes(c, 122, k, IGNEA, 12, 5, 9)
@poder(256, 420, n=6, fps=12, cae=1, r=200, lum=.4)
def apocalipsis_cataclismo_cae(c, t):  # una montaña en llamas con cara
    c.oy = MARGEN + 300
    for l, h in ((-62, 120), (62, 120), (-40, 190), (40, 190), (-16, 250), (18, 250)): llama(c, l * .9 + 10, -8, 30, h * .92 + 9 * onda(t, l * .02), t + l * .013, BRASA if abs(l) > 30 else LLAMA, .16)
    helice(c, t, 190, 92, 40, AIR, True, 6, 1.4, 6, 60)
    c.p(IGNEA, B(*[pol(74 * (.93 + .13 * az(i, 4)), TAU * i / 15) for i in range(15)], n=3), R=60, tex=.3, luz=.02)
    for g in ([(-66, 14), (-40, 26), (-44, 48), (-24, 62)], [(66, 6), (42, 20), (50, 42), (30, 60)], [(-20, -70), (-10, -46), (-26, -34)], [(26, -66), (16, -48), (30, -38)], [(-4, 74), (2, 60), (-6, 52)]): c.l(BRASA, g, 6.4, 1, dentro=IGNEA); c.l(FUE, g, 3, 3, brilla=True, dentro=IGNEA)
    for l in (-1, 1): c.p(INK, P((l * 8, -2), (l * 40, -24), (l * 38, 0), (l * 22, 10)), tono=0, linea=False); c.p(FUE, P((l * 14, -1), (l * 36, -16), (l * 33, -2), (l * 21, 5)), tono=3, linea=False, brilla=True)
    m = 5 * onda(t); c.p(INK, P((-34, 24), (-18, 20), (0, 26), (18, 20), (34, 24), (24, 46 + m), (0, 54 + m), (-24, 46 + m)), tono=0, linea=False); c.p(LLAMA, P((-24, 36 + m), (-12, 29), (0, 38), (12, 29), (24, 36 + m), (10, 47 + m), (-10, 47 + m)), tono=2, linea=False, brilla=True)
    for x in (-22, -8, 7, 21): c.p(IGNEA, P((x - 6, 20), (x + 6, 20), (x, 33)), R=4, tono=3)
    for i in range(4): a = i * 1.6 + int(t * 6) * 1.1; rayo(c, [pol(62, a), pol(92, a + .3), pol(112, a + .15)], 3, RAY, i + int(t * 6) * 5, 9)
@poder(584, 600, n=9, fps=14, una=True, r=200, lum=.25)
def apocalipsis_cataclismo_golpe(c, k, r=200):
    c.oy = MARGEN + 330; g = crece(k, .24); e = min(1, .4 + k * 1.1)
    c.p(IGNEA, B(*[pol(168 * e * (.86 + .2 * az(i, 2)), TAU * i / 17) * V(1, .74) for i in range(17)]), R=30, tex=.3, alfa=int(235 * (1 if k < .7 else 1 - (k - .7) * 2.6)))
    for i in range(3): vuelta(c, r * (.7 + .3 * k) * (1 + .1 * i), TAU * (i / 3 + k * .8), 1.7, AIR, 8 * (1.05 - k), .74)
    petalos(c, k, r, ASCUA, 16, .32, 1, .1, 'llama', 2, k < .4, .76); petalos(c, min(1, k * 1.1), r * .7, FUE, 11, .32, 1, .4, 'llama', 5, k < .4, .76); aro(c, k, r * 1.02, FUE, 6, 2, .78)
    if g > .06:
        for i in range(9):
            a = TAU * i / 9 + .3; p = V(*pol(r * .62 * e, a)) * V(1, .74); h = (74 if i % 2 else 54) * g
            if sin(a) < .1: pico(c, *p, 17, h, IGNEA, .5 * cos(a))
        hongo(c, k, 270 * g, 116 * g)
        for i in range(9):
            a = TAU * i / 9 + .3; p = V(*pol(r * .62 * e, a)) * V(1, .74); h = (74 if i % 2 else 54) * g
            if sin(a) >= .1: pico(c, *p, 17, h, IGNEA, .5 * cos(a)); c.l(FUE, [p + V(-3, -2), p + V(1, -h * .4)], 2.4, 2, brilla=True, dentro=IGNEA)
    if k < .8: [rayo(c, [V(*pol(40, a)) * V(1, .8), V(*pol(120, a + .2)) * V(1, .8), V(*pol(r * min(1.04, .5 + k), a + .1)) * V(1, .8)], 3.6, RAY, i + int(k * 9) * 9, 14) for i, a in enumerate(TAU * j / 8 + k for j in range(8))]
    cascotes(c, r, k, IGNEA, 16, 5, 14)
@poder(432, 372, n=6, fps=8, r=200, lum=.5)
def apocalipsis_cataclismo_marca(c, t, r=200):  # sello con los tres elementos
    ap = .8
    for d, g in ((r, 4), (r * .9, 2), (r * .42, 2.4)): circulo(c, d, ORO2, g, 1 + (g > 3), ap)
    Q = [V(*pol(r * .9, -pi / 2 + i * TAU / 3)) * V(1, ap) for i in range(3)]
    for i in range(3): c.l(ORO2, [Q[i], Q[(i + 1) % 3]], 2.4, 1)
    for i in range(24): a = TAU * (i + t) / 24; p = V(*pol(r * .95, a)) * V(1, ap); c.d(p[0] - 1, p[1] - 1, ORO2[3], 3, 3)
    P_ = [V(*pol(r * .66, -pi / 2 + i * TAU / 3)) * V(1, ap) for i in range(3)]
    for p in P_: c.p(ORO2, [E(*p, 30, 25), ('-', E(*p, 27, 22))], tono=2, linea=False)
    llama(c, P_[0][0], P_[0][1] + 15, 9, 32 + 3 * onda(t), t, FUE); rayo(c, [P_[1] + V(6, -17), P_[1] + V(-5, 1), P_[1] + V(6, 0), P_[1] + V(-5, 17)], 3, RAY, 3, 2)
    c.p(AIR, T([P_[2] + V(*pol(2 + j * 1.5, j * .62 + TAU * t)) for j in range(12)], 1, 3), tono=3, linea=False)
@poder(80, 48, n=4, fps=20, tramo=1)
def apocalipsis_cataclismo_rayo(c, t): zig(c, BRASA, 20, 6.4, 11 + int(t * 4), 7); zig(c, RAY, 20, 3.4, 11 + int(t * 4), 7); zig(c, RAY, 26, 1.6, 40 + int(t * 4), 9)
@poder(104, 148, n=6, fps=12, forma='radial', paso=88)
def apocalipsis_cataclismo_viento(c, t):  # ráfaga que arrastra brasas
    for x, w, g, tn in ((-30, 44, 5, 1), (-12, 56, 7, 2), (12, 62, 9, 3)): c.p(AIR, T(curva((x - 14, -w), (x + 26, 0), (x - 14, w), 18), g * .2, g * .2), tono=tn, linea=False); c.p(AIR, B(*[(x - 14 + 26 * (1 - (j / 8 - 1) ** 2) + g * .5 * sin(pi * j / 16), -w + w * j / 8) for j in range(17)], *[(x - 14 + 26 * (1 - (j / 8 - 1) ** 2) - g * .6 * sin(pi * j / 16), -w + w * j / 8) for j in range(16, -1, -1)], n=1), R=g, luz=.05, linea=tn == 3)
    for i in range(6): u = (t + i / 6) % 1; c.p(BRASA, E(-36 + 66 * u, -46 + i * 18 + 5 * onda(u, i * .3), 3.4 * (1 - u) + .8), tono=2 + i % 2, linea=False, brilla=True)

# ═══ Pacto helado ═══
GRANATE = R5('3a0622 8c1c42 dc4a72 ffa8c0 fff0f4')
@poder(84, 112, n=8, fps=8, forma='pie', paso=58)
def pacto_helado_2(c, t):  # corazón que late adentro del cristal
    c.p(GRANATE, E(0, 26, 27, 7), R=5, luz=-.15); c.p(SAN, E(0, 27, 18, 4), tono=1, linea=False)
    for x, w, h, i in ((-21, 5, 14, -.62), (21, 5, 14, .62), (-12, 6.4, 22, -.28), (13, 6.4, 23, .3)): gema(c, x, 25 - h, w, h, GRANATE, i, False)
    c.p(GRANATE, P((-14, 2), (-9, -28), (0, -42), (9, -28), (14, 2), (8, 24), (-8, 24)), R=10, luz=.02); c.p(GRANATE, P((-14, 2), (-9, -28), (0, -42), (-3, -24), (-5, 4), (-8, 24)), tono=3, linea=False)
    h = 1 + .2 * max(0, onda(t * 2)); q = lambda u, v: (u * h, -4 + v * h); c.p(VINO, B(q(0, 13), q(-10, 1), q(-9, -7), q(-4, -9), q(0, -4), q(4, -9), q(9, -7), q(10, 1)), tono=0, linea=False); c.p(SAN, B(q(0, 10), q(-7.4, 0), q(-6.6, -5.4), q(-3.4, -6.6), q(0, -2.4), q(3.4, -6.6), q(6.6, -5.4), q(7.4, 0)), R=6, luz=.1, brilla=True)
    c.p(GRANATE, P((-7, -24), (-1, -36), (-3, -20)), tono=4, linea=False, brilla=True); c.p(GRANATE, P((6, 6), (10, 0), (7, 18)), tono=4, linea=False)
    copo(c, -18 + 3 * onda(t), -20, 5, GRANATE, t, 1.1); u = t; c.p(SAN, E(15, 4 + 20 * u, 2.4 - 1.4 * u, 3 - 1.6 * u), tono=2, linea=False)
@poder(100, 124, n=6, fps=8, r=34)
def pacto_helado_estatuas(c, t, r=34):  # el enemigo quedó encerrado gritando
    c.p(GRANATE, E(0, 28, 32, 10), R=6, luz=-.2, tex=.1)
    for x, w, h, i in ((-24, 6, 18, -.5), (25, 6, 19, .5)): gema(c, x, 27 - h, w, h, GRANATE, i, False)
    c.p(GRANATE, P((-23, 26), (-26, -8), (-15, -36), (2, -46), (18, -34), (26, -6), (22, 26), (0, 32)), R=16, luz=-.08)
    c.p(VINO, B((-13, 22), (-15, -2), (-19, -14), (-11, -12), (-8, -26), (0, -31), (8, -26), (11, -12), (19, -14), (15, -2), (13, 22), (0, 26)), tono=0, linea=False, alfa=215)
    b = .5 + .5 * onda(t)
    for l in (-1, 1): c.p(GRANATE, P((l * 2, -18), (l * 7.4, -22), (l * 6.4, -16)), tono=4, linea=False, brilla=True)
    c.p(GRANATE, E(0, -9, 3.4, 4.4 + b), tono=1, linea=False); c.p(GRANATE, P((-22, 20), (-25, -8), (-15, -34), (-9, -38), (-19, -6), (-17, 22)), tono=3, linea=False); c.p(GRANATE, P((10, -30), (17, -32), (24, -8), (20, -10)), tono=4, linea=False)
    for g in ([(6, -40), (11, -24), (4, -14)], [(22, 4), (12, 10), (15, 20)], [(-20, 8), (-11, 13)]): c.l(GRANATE, g, 1.4 + .8 * b, 4, brilla=True)
@poder(216, 196, n=7, fps=20, una=True, r=75)
def pacto_helado_estatuas_golpe(c, k, r=75):
    aro(c, k, r, GRANATE, 5, 2, .84); petalos(c, k, r * 1.1, GRANATE, 13, .26, 1, .1, 'cristal', 3, True, .86); petalos(c, k, r * .74, SAN, 9, .3, .8, .5, 'gota', 5, True, .86)
    k < .45 and chispa(c, 0, 0, 52 * (1 - k), GRANATE, 4, k * 2); cascotes(c, r, k, GRANATE, 9, 4, 6, brilla=True)
@poder(56, 28, n=4, fps=14)
def pacto_helado_estatuas_astilla(c, t):
    c.p(SAN, T([(-24, 1.6 * onda(t)), (-12, -1.6 * onda(t)), (2, 0)], .6, 3), tono=2, linea=False); gema(c, 6, 0, 5, 15, GRANATE, pi / 2, True); c.p(GRANATE, P((-6, -1.2), (20, 0), (-6, 1)), tono=4, linea=False, brilla=True)

# ═══ Núcleo planetario ═══
CORTEZA = R5('1c0f16 40222a 6c3c3c 9c6250 d49c78')
@poder(140, 116, n=8, fps=8, lum=.35)
def nucleo_planetario_2(c, t, s=24):  # planeta partido con el núcleo a la vista
    anillo(c, 31, ACER_, -.3, t, False, gros=4)
    for i in range(9): a = TAU * i / 9; llama(c, *pol(20, a), 5.4, 13 + 3 * onda(t * 2, i * .3), t * 2 + i * .4, BRASA, a + pi / 2)
    c.p(BRASA, E(0, 0, 25), R=22, tono=2, brilla=True); c.p(FUE, E(0, 0, 13 + onda(t * 2)), tono=2, linea=False, brilla=True); c.p(FUE, E(0, 0, 6.4 + onda(t * 2)), tono=3, linea=False, brilla=True); g = TAU * t / 7
    for i in range(7):
        a = g + TAU * i / 7; d = 2.4 + 1.6 * onda(t, i / 7); q = lambda r, b: pol(r, a + b, pol(d, a)); c.p(CORTEZA, P(q(12, -.32), q(23, -.4), q(29, -.12), q(28, .16), q(23.4, .38), q(12, .3)), R=8, tex=.28, luz=.02)
        c.l(FUE, [q(15, -.05), q(20, .1), q(25, 0)], 1.6, 2, brilla=True, dentro=CORTEZA)
    anillo(c, 31, ACER_, -.3, t, True, gros=4)
@poder(52, 52, n=6, fps=10)
def nucleo_planetario_lunas(c, t):  # bola de hierro con púas
    for i in range(6): a = TAU * i / 6 + TAU / 6 * t; c.p(ACER_, P(pol(8, a - .4), pol(18, a), pol(8, a + .4)), R=3, luz=.1)
    c.p(ACER_, E(0, 0, 11), R=9, tex=.18, luz=.02); c.p(BRASA, [E(0, 0, 11, 4.4, -.4), ('-', E(0, -1.6, 11, 4.2, -.4))], tono=3, linea=False, brilla=True, dentro=ACER_)
    for x, y, r in ((-4, -5, 2.2), (4, 6, 2.4)): c.p(ACER_, E(x, y, r), tono=0, linea=False)

# ═══ Ascensión total ═══
@poder(132, 124, n=8, fps=16, tramo=1, lum=.28)
def ascension_total_2(c, t):  # tres cintas, plumas en los bordes y estrellas que corren
    for l in (-1, 1):
        for i in range(8):
            for x in rep(c, lado(c, i * 16.5 + 33 * t)): pluma(c, x + 6, l * 20, 30 + 3 * onda(t, i / 8), l * (pi - .6), (PLUMA, ANIMA, MAG)[i % 3] if i % 2 else PLUMA, .26)
    haz(c, 56, t, SOL, .26, .14)
    for i, R in enumerate((MAG, ANIMA, SOL)): cinta(c, R, 29, 1, -t + i / 3, 6, 1); cinta(c, R, 29, 1, -t + i / 3, 2.4, 3)
    for i in range(3):
        for x in rep(c, lado(c, i * 44 + 132 * t), 14): c.p(LUZ_, estrella(x, 0, 12, 3.4, 4), linea=False, tono=4, brilla=True)
@poder(164, 164, n=8, fps=12, lum=.35)
def ascension_total_2_punta(c, t):  # rosetón de plumas con tres anillos
    for i in range(18): a = TAU * i / 18 + TAU / 9 * t; pluma(c, *pol(22, a), (44, 34, 38)[i % 3], a, (PLUMA, ANIMA, MAG)[i % 3], .28)
    for i, R in enumerate((MAG, ANIMA, ORO2)): inc = i * pi / 3 + TAU / 6 * t; c.p(R, [E(0, 0, 40, 13, inc), ('-', E(0, 0, 37, 10, inc))], R=3, luz=.08, brilla=True)
    c.p(SOL, E(0, 0, 23), R=18, luz=.06, brilla=True); c.p(LUZ_, estrella(0, 0, 21 + 2 * onda(t), 7, 8, TAU / 8 * t), tono=4, linea=False, brilla=True)
@poder(96, 204, n=6, fps=14)
def ascension_total_anillos(c, t):  # aro que avanza de frente al haz
    q = lambda r, a: (r * .27 * cos(a), r * sin(a)); arco = lambda r, a0, a1: [q(r, a0 + (a1 - a0) * j / 20) for j in range(21)]
    c.p(ORO2, T(arco(74, pi / 2, pi * 1.5), 4.4, 4.4), R=3, luz=-.25); c.p(MAG, T(arco(62, pi / 2, pi * 1.5), 2, 2), tono=1, linea=False)
    for i in range(10):
        a = TAU * (i + t) / 10; f = cos(a) > 0; p = q(74, a)
        c.p(PLUMA, B(V(*p) + V(0, -3), V(*p) + V(-15 - 5 * f, sin(a) * 13), V(*p) + V(0, 3)), R=4, luz=.05 if f else -.2)
    c.p(MAG, T(arco(62, -pi / 2, pi / 2), 2.4, 2.4), tono=3, linea=False, brilla=True); c.p(ORO2, T(arco(74, -pi / 2, pi / 2), 5.4, 5.4), R=4, luz=.08, brilla=True); c.p(SOL, T(arco(74, -pi / 2.3, pi / 2.3), 1.6, 1.6), tono=4, linea=False, brilla=True)
    for i in range(4): a = -pi / 2 + pi * ((i + t) % 4 + .0) / 4; rombo(c, *q(74, a), 4.4, 7, (ANIMA, SAN, ANIMA, MAG)[i])

# ═══ Fin de los tiempos ═══
def engranaje(c, x, y, r, n, giro, R=ORO2):
    F = [E(x, y, r * .82)] + [P(pol(r * .7, giro + TAU * i / n - .22 * 8 / n, (x, y)), pol(r, giro + TAU * i / n - .13 * 8 / n, (x, y)), pol(r, giro + TAU * i / n + .13 * 8 / n, (x, y)), pol(r * .7, giro + TAU * i / n + .22 * 8 / n, (x, y))) for i in range(n)]
    c.p(R, F + [('-', E(x, y, r * .46))], R=r * .3, tex=.12, luz=-.1); c.p(R, E(x, y, r * .2), R=r * .14)
    for i in range(3): a = giro + TAU * i / 3; c.p(R, C(pol(r * .16, a, (x, y)), pol(r * .52, a, (x, y)), r * .07), R=r * .1)
def guadana(c, l, a, R=ORO2):
    """Aguja del reloj con forma de guadaña."""
    q = lambda u, v: rot((u * l, v * l), a); c.p(R, T([q(-.16, 0), q(.5, .015), q(.92, 0)], 4.4, 3), R=3, luz=.05); c.p(ACER_, B(q(.86, .03), q(.98, -.02), q(.94, -.2), q(.74, -.36), q(.5, -.4), q(.7, -.27), q(.82, -.13)), R=6, luz=.08); c.p(ACER_, T([q(.93, -.18), q(.74, -.345), q(.52, -.395)], 1.6, .6), tono=4, linea=False, brilla=True)
@poder(596, 580, n=7, fps=7, lum=.28)  # con 8 cuadros la tira pasa los 4096 px de ancho, tope de algunos celulares
def fin_de_los_tiempos_2(c, t, r=240):  # la muerte espera en el centro del reloj
    vortice(c, r, R5('0a0418 220c44 4a2488 8458cc d0b0ff'), t, 3, 6, .2, 4); x, y, a, d = disco(c, r, 0); g = S_(a * 3 + np.log(d + .05) * 6 + TAU * t + 2.2); campo(c, TOXO, 3.2 - d * 1.9 + g, (g > .62) & (d > .26) & (d < .97), True)
    for q, rr, n, s in (((-150, 118), 50, 12, 1), ((158, 104), 42, 10, -1), ((140, -140), 46, 11, 1)): engranaje(c, *q, rr, n, s * TAU / n * t, R5('2c1408 6a3c14 a8742c d8ac58 f8e4a8'))
    campo(c, ORO2, 1.6 + np.abs(S_(a * 6)) * 1.2, (np.abs(d - .86) < .03), False); campo(c, ORO2, np.full(d.shape, 3.), (np.abs(d - .895) < .006) | (np.abs(d - .82) < .006), True)
    for i in range(12):
        b = TAU * i / 12 - pi / 2; p = pol(r * .858, b); n = 3 if i % 3 == 0 else 1
        for j in range(n): m = (j - (n - 1) / 2) * 7; q = lambda u, v: V(*p) + rot((u, v + m), b); c.p(INK, C(q(-8, 0), q(8, 0), 2.6), linea=False, tono=0); c.p(TOXO, C(q(-6.4, 0), q(6.4, 0), 1.4), linea=False, tono=4, brilla=True)
    guadana(c, 182, TAU * t - pi / 2); guadana(c, 128, .7 + .26 * sin(TAU * t))
    c.p(NOCHE, B((0, -64), (-30, -50), (-44, -14), (-40, 30), (-56, 58), (-18, 50), (0, 64), (18, 50), (56, 58), (40, 30), (44, -14), (30, -50)), R=20, tex=.16, luz=.04); c.p(INK, E(0, -6, 30, 36), tono=0, linea=False)
    craneo(c, 0, -8, 24, HUESO, VEN, .4 + .5 * onda(t))
    for i in range(8): u = (t + i / 8) % 1; p = pol(205 * (1 - u) + 62, i * 2.4 + u * 2); c.p(TOXO if i % 2 else VIOL, E(*p, 5 * (1 - u) + 1), R=3, luz=.1, brilla=True)
@poder(104, 128, n=6, fps=12, forma='radial', paso=76)
def fin_de_los_tiempos_campanadas(c, t):  # onda de campana
    for x, w, g, R, tn in ((-26, 38, 4, TOXO, 2), (-6, 48, 5, VIOL, 1), (18, 56, 7, VIOL, 2)): c.p(R, B(*[(x - 12 + 24 * (1 - (j / 8 - 1) ** 2) + g * .5 * sin(pi * j / 16), -w + w * j / 8) for j in range(17)], *[(x - 12 + 24 * (1 - (j / 8 - 1) ** 2) - g * .6 * sin(pi * j / 16), -w + w * j / 8) for j in range(16, -1, -1)], n=1), R=g, luz=.02, tono=tn, linea=tn == 2 and R is VIOL)
    i = .22 * onda(t); q = lambda u, v: V(-6, 0) + rot((u, v), i)
    c.p(ORO2, B(q(-4, -13), q(4, -13), q(8, -4), q(9, 7), q(14, 12), q(-14, 12), q(-9, 7), q(-8, -4)), R=7, luz=.05); c.p(ORO2, E(*q(0, 14), 3.4), R=3); c.p(ORO2, [E(*q(0, -15), 4), ('-', E(*q(0, -15), 2))], R=2)

# ═══ Jardín venenoso ═══
@poder(140, 156, n=8, fps=8)
def jardin_venenoso_2(c, t):  # hidra de flores
    k = onda(t)
    for i in range(8): a = pi * .06 + i * pi * .88 / 7; hoja(c, 0, 32, 40 if i % 2 else 32, a if i % 2 else -pi * .06 - i * .4, PINO if i % 2 else SELVA_, .26)
    for l, h in ((-1, 0), (1, .4)):
        x, y = l * (32 + 2 * onda(t, h)), -4 + 3 * onda(t, h + .2); c.p(SELVA_, T(curva((l * 3, 32), (l * 30, 26), (x - l * 4, y + 6)), 5, 3.6), R=4, tex=.1)
        for j in range(3): p = curva((l * 3, 32), (l * 30, 26), (x, y + 6), 6)[1 + j]; c.p(ESPI_, P((p[0] - 2, p[1]), (p[0] + 2, p[1]), (p[0] + l * 5, p[1] + 5)), R=1.6)
        fauces(c, x, y, 15, .5 + .45 * onda(t, h), 0 if l > 0 else pi, PURP_)
    c.p(SELVA_, T(curva((0, 34), (-15, 10), (1 + k * 2, -18)), 6.4, 4.6), R=5, tex=.1); x, y = 2 + k * 2, -30
    for i in range(7): a = TAU * i / 7 + .1 * k; c.p(ROSA_, B(pol(9, a - .4, (x, y)), pol(29, a - .24, (x, y)), pol(33, a, (x, y)), pol(29, a + .24, (x, y)), pol(9, a + .4, (x, y))), R=8, luz=.02, tex=.08)
    fauces(c, x + 1, y, 20, .6 + .4 * k, -.35, SELVA_)
    for i, x0 in enumerate((24, -34, 37)): u = (t + i / 3) % 1; gota(c, x0, 2 + 26 * u, 2.8 * (1 - u) + .7, VEN)
@poder(356, 348, n=8, fps=16, una=True)
def jardin_venenoso_2_golpe(c, k, r=140):  # nube, agua y lianas que azotan
    f = min(1, .25 + k * 1.2); d = 1 if k < .5 else 1.5 - k; g = crece(k, .3)
    for i in range(11): a = TAU * i / 11; c.p(TOXO if i % 3 else GASV, E(*pol(102 * f, a), 33 * d), R=20, tex=.3)
    aro(c, k, r, AGU, 6, 2)
    if g > .08:
        for i in range(9): a = TAU * i / 9 + .2; q = [pol(r * .94 * u * g, a + .5 * sin(u * 4 + k * 4) * u) for u in np.linspace(.12, 1, 12)]; c.p(SELVA_, T(q, 6 * g + .6, 1), R=4, tex=.1); [c.p(ESPI_, P(q[j] + V(-2, 0), q[j] + V(2, 0), q[j] + V(*pol(7, a + (1.5 if j % 2 else -1.5)))), R=1.6) for j in (3, 5, 7, 9)]
    explosion(c, 78, min(.84, k), AGU, None, 3)
    for i in range(14): a = TAU * i / 14 + .2; p = pol(130 * f, a); hoja(c, *p, 29 * d, a + k * 4, ROSA_ if i % 2 else PURP_, .42)
    salpicadura(c, k, r * .9, AGU, 10, 4, 6, .5)
@poder(48, 48, n=4, fps=10)
def jardin_venenoso_escupen(c, t):
    c.p(TOXO, B(*[pol(11 * (.93 + .1 * onda(t, i * .37)), TAU * i / 9) for i in range(9)]), R=9, luz=.08, brilla=True); c.p(VEN, E(-3, -4, 4, 3), tono=4, linea=False, brilla=True)
    for i in range(3): u = (t + i / 3) % 1; c.p(TOXO, E(-7 + i * 7, -10 - 9 * u, 3 * (1 - u) + .7), tono=3, linea=False)
@poder(128, 112, n=6, fps=20, una=True, r=40)
def jardin_venenoso_escupen_golpe(c, k, r=40):
    al = 1 if k < .6 else 1 - (k - .6) / .4; e = min(1, .4 + k * 1.6); c.p(TOXO, B(*[V(*pol(r * .8 * e * (.8 + .36 * az(i)), TAU * i / 11)) * V(1, .7) for i in range(11)]), R=7, tex=.16, luz=-.05, alfa=int(230 * al) + 1)
    salpicadura(c, k, r, TOXO, 10, 3, 5.4, .8); aro(c, k, r, VEN, 2.6, 2, .7)
