"""Aspectos (_2 y _3), características e impactos de Naturaleza y Veneno. Mismas reglas que niveles.py."""
from niveles import *
from niveles_agua import gota, pompa, salpicadura
from niveles_luz import rep

SELVA = R5('0c2416 1c4c28 34803c 6cb858 b8ec88'); TOXI = R5('16280a 36560f 648e1c a0c83c dcf488'); ACID = R5('0c2c18 186434 2ca44c 74e070 dcffb8'); PURP = R5('240a30 541a70 9038b4 cc70e4 f4c4ff')
ROSA = R5('4a0c28 98204c dc4c80 ff94b4 ffdce6'); BOCA = R5('3a0818 7c1434 bc2c50 ec6880 ffb4bc'); CORT_ = R5('24140c 4c2e1c 7c5030 ac7c4c dcb47c'); ESPI = R5('4a4420 8c8440 ccc478 f0ecb0 fffff0'); LATON = R5('3c2c18 78582c b88c44 e4c070 fff0b4'); GAS = R5('10200a 28460e 4a6e18 78982c b0c864')


def zarza(c, q, g, R, k=1., punta_=1.4, lado0=1, E_=ESPI, cada=2, largo=2.1):
    """Tallo grueso con espinas a los dos lados."""
    c.p(R, T(q, g, punta_), R=g * .75, tex=.1, luz=.02); n = len(q)
    for j in range(1, n - 1, cada):
        w = g + (punta_ - g) * j / (n - 1); d = math.atan2(*(V(*q[j + 1]) - V(*q[j - 1]))[::-1]); l = lado0 * (1 if (j // cada) % 2 else -1); w > 1.6 and c.p(E_, P(V(*q[j]) + rot((-w * .55, l * w * .75), d), V(*q[j]) + rot((w * .1, l * w * largo * 1.25), d), V(*q[j]) + rot((w * .6, l * w * .75), d)), R=2, luz=.05)
def ruta(r, a, k, sem=0, amp=.32, f=1., n=14, r0=4): return [pol(r * u * f + r0, a + amp * sin(u * 6 + sem + k * 5) * u) for u in np.linspace(0, 1, n)]
def flor(c, x, y, r, R=ROSA, n=6, giro=0., centro=AMBAR):
    for i in range(n): a = TAU * i / n + giro; hoja(c, x, y, r, a, R, .42)
    c.p(centro, E(x, y, r * .3), R=r * .3, luz=.1, brilla=True)
def fauces(c, x, y, r, ab, a=0., R=SELVA, puntos=True):
    """Cabeza de planta carnívora que mira hacia `a`; ab: 0 cerrada, 1 abierta."""
    u = lambda p, q: V(x, y) + rot((p * r, q * r), a); s = 1 if cos(a) >= 0 else -1
    if ab > .12: c.p(BOCA, B(u(-.55, -.3 - .3 * ab), u(.75, -.2 - .75 * ab), u(.35, 0), u(.75, .2 + .75 * ab), u(-.55, .3 + .3 * ab), u(-.8, 0)), R=r * .6, luz=-.04)
    for l in (-1, 1):
        t = lambda p, q: u(*rot((p, q * l), l * ab * .62)); c.p(R, B(t(-.95, 0), t(-.6, .62), t(.2, .78), t(1.12, .16), t(.9, .02), t(0, .08), t(-.7, -.06)), R=r * .6, luz=.05, tex=.06); c.p(BOCA, B(t(-.5, .08), t(.2, .24), t(1.0, .1), t(.4, .02)), linea=False, tono=2)
        for i in range(5): z = -.1 + i * .27; c.p(ESPI, P(t(z - .1, .06), t(z + .1, .06), t(z + .06, -.34 + abs(i - 2) * .05)), R=1.6, luz=.1, linea=r > 9)
        if puntos: [c.p(PURP, E(*t(z, .5 - abs(z) * .1), r * .1), linea=False, tono=3) for z in (-.4, .05, .5)]
def raicita(c, q, g, R=CORT_, punta_=1.): c.p(R, T(q, g, punta_), R=g * .8, tex=.18, luz=.02)
def tierra(c, r, t, ap=.6, R=CORT_, sem=2, n=16):
    c.p(R, B(*[pol(r * (.86 + .14 * az(i, sem)), TAU * i / n) * V(1, ap) for i in range(n)], n=3), linea=False, tono=0); c.p(R, B(*[pol(r * .74 * (.86 + .14 * az(i, sem)), TAU * i / n) * V(1, ap) for i in range(n)], n=3), linea=False, tono=1)


# ═══ Enredadera ═══
@poder(330, 320, n=6, fps=22, una=True)
def enredadera_2(c, k):  # zarzas gruesas con rosas en la punta
    f = min(1, k * 2.4) * (1 if k < .75 else 1 - (k - .75) * 1.6)
    for i, o in enumerate((-1.42, -.95, -.48, 0, .48, .95, 1.42)):
        q = ruta(118 * (1 - .12 * (i % 2)), o, max(.05, k * 1.1 - i * .02), i, .34, f); zarza(c, q, 8.4, SELVA if i % 2 else NAT, k, 2, 1 if i % 2 else -1)
        if f > .4: hoja(c, *q[6], 15 * f, o + .9, SELVA); hoja(c, *q[9], 13 * f, o - .9, SELVA); flor(c, *q[-1], 11 * f, ROSA, 5, k * 2 + i)
@poder(340, 340, n=7, fps=22, una=True)
def enredadera_3(c, k):  # cabezas de planta carnívora que se estiran y muerden
    f = min(1, k * 2.4) * (1 if k < .75 else 1 - (k - .75) * 1.7); ab = max(0, 1 - max(0, k - .22) / .2) if k < .6 else .35
    for i, o in enumerate((-1.7, 1.7, -.86, .86, 0)):
        q = ruta(104 * (1 - .1 * (i % 2)), o, max(.05, k * 1.1), i * 1.3, .3, f, 12); zarza(c, q, 10, SELVA, k, 5.4, 1, ESPI, 2, 1.7)
        if f > .25: d = math.atan2(*(q[-1] - q[-3])[::-1]); hoja(c, *q[5], 17 * f, o + 1, NAT); hoja(c, *q[7], 15 * f, o - 1, NAT); fauces(c, *(q[-1] + rot((13 * f, 0), d)), 21 * f, ab, d, NAT if i % 2 else SELVA)
@poder(80, 64, n=6, fps=8, r=26)
def enredadera_brotes(c, t, r=26):  # brotes espinosos en el piso
    tierra(c, r, t)
    for i, (x, y, h, s) in enumerate(((-14, -3, 17, -1), (13, -4, 18, 1), (0, -7, 23, 1), (-7, 7, 15, -1), (10, 7, 16, 1))):
        w = s * (3 + 2 * onda(t, i * .2)); q = [(x, y), (x + w * .3, y - h * .4), (x + w, y - h * .75), (x + w * 2.1, y - h)]; c.p(SELVA if i % 2 else NAT, T(q, 4.4, .8), R=3, luz=.02); c.p(ESPI, P((x - 1.6, y - h * .5), (x - s * 6, y - h * .66), (x + 1, y - h * .3)), R=1.6, luz=.05); hoja(c, x, y - 2, 9, -pi / 2 - s * 1.1, NAT)
@poder(96, 104, n=8, fps=8, r=30)
def enredadera_flor(c, t, r=30):  # planta carnívora que mastica
    c.oy = MARGEN + 76; tierra(c, r * .8, t, .5); w = 3 * onda(t); ab = .5 + .5 * onda(t * 2)
    for a, l in ((-2.75, 25), (-.4, 25), (2.6, 19), (.55, 19)): hoja(c, 0, 0, l + onda(t, a), a, SELVA if a < 0 else NAT, .3)
    zarza(c, [(0, 0), (-5, -9), (-4 + w * .3, -19), (2 + w * .6, -28), (1 + w, -37)], 7, SELVA, 1, 5, 1, ESPI, 1, 1.5)
    for i in range(7): a = pi + (i - 3) * .42 - pi / 2 + pi / 2; hoja(c, w * 1.1 - 3, -46, 17, a, ROSA, .4)
    fauces(c, 4 + w * 1.2, -46, 20, ab * .9, -.12 + .1 * onda(t))
@poder(56, 32, n=4, fps=14, tramo=1)
def enredadera_flor_tallo(c, t):
    y = lambda x: 3.2 * sin(TAU * (x / 56 - t)); c.p(SELVA, T([(x, y(x)) for x in range(-36, 37, 6)], 4.6, 4.6), R=4, luz=.02)
    for i in range(4):
        for x in rep(c, lado(c, i * 14 + 7), 8): l = 1 if i % 2 else -1; c.p(ESPI, P((x - 2.4, y(x) + l * 3.6), (x + 2.4, y(x) + l * 3.6), (x + 1, y(x) + l * 10)), R=1.8, luz=.05)
@poder(108, 100, n=6, fps=18, una=True, r=28)
def enredadera_flor_golpe(c, k, r=28):  # la mordida
    a = max(0, 1 - k / .4) ** 1.4; f = 1 if k < .72 else (1 - k) / .28; al = int(250 * f); d = 19 * a
    for l in (-1, 1):
        y = l * (d + 3); c.p(SELVA, B((-28, y * .6), (-22, y + l * 12), (0, y + l * 18), (22, y + l * 12), (28, y * .6), (14, y + l * 1), (0, y + l * 3), (-14, y + l * 1)), R=9, luz=.04, alfa=al)
        for x in (-12, 0, 12): c.p(PURP, E(x, y + l * (11 - abs(x) * .2), 2.4), linea=False, tono=3, alfa=al)
        for i in range(7): x = (i - 3) * 7 + (3.4 if l > 0 else 0) - 1.6; h = 11 - abs(i - 3) * 1.1; c.p(ESPI, P((x - 2.6, y + l * 2), (x + 2.6, y + l * 2), (x, y - l * h)), R=2, luz=.06, alfa=al)
    if .45 < k: cascotes(c, 44, (k - .3) / .7, NAT, 9, 3, 3.8)


# ═══ Raíces ═══
@poder(92, 92, n=6, fps=6)
def raices_2(c, t):  # mandrágora con cara, medio enterrada
    tierra(c, 27, t, .55, CORT_, 5); w = onda(t)
    for i in range(7): a = TAU * i / 7 + .2; raicita(c, [pol(5, a), pol(17, a + .3) * V(1, .8), pol(27, a) * V(1, .8), pol(37, a + .35 + .08 * onda(t, i * .2)) * V(1, .75)], 5, CORT_, 1)
    c.p(CORT_, B((0, -17), (-11, -11), (-13, 2), (-7, 11), (0, 14), (7, 11), (13, 2), (11, -11)), R=11, tex=.12, luz=.04)
    for l in (-1, 1): c.p(INK, E(l * 5, -3, 3.4, 4.2), linea=False, tono=0); c.p(AMBAR, E(l * 5, -2.4 + w * .6, 1.5), linea=False, tono=3, brilla=True); c.l(CORT_, [(l * 2, -8.6), (l * 9, -10.6)], 1.6, 0, dentro=CORT_)
    c.p(INK, E(0, 6, 3.4, 2.6 + w), linea=False, tono=0)
    for a, l in ((-2.35, 21), (-.8, 21), (-1.9, 24), (-1.25, 24)): hoja(c, 0, -15, l + w, a + .06 * w, SELVA if l > 22 else NAT, .3)
    c.p(ROSA, B((0, -28 - w), (-4.4, -21), (0, -15), (4.4, -21)), R=4, luz=.05, brilla=True)
@poder(108, 108, n=8, fps=6)
def raices_3(c, t):  # tocón antiguo con ojos encendidos
    tierra(c, 34, t, .52, CORT_, 5); w = onda(t)
    for i in range(8): a = TAU * i / 8 + .15; raicita(c, [pol(12, a) * V(1, .7), pol(26, a + .22) * V(1, .7), pol(37, a - .05) * V(1, .7), pol(48, a + .22 + .06 * onda(t, i * .2)) * V(1, .7)], 7, CORT_, 1.4)
    c.p(CORT_, P((-19, 14), (-15, -4), (-17, -20), (-9, -24), (0, -21), (9, -25), (17, -20), (15, -4), (19, 14), (8, 17), (-8, 17)), R=13, tex=.2, luz=.02); c.p(LATON, E(0, -21, 15, 5.4), R=9, luz=.05); [c.p(LATON, [E(0, -21, z, z * .36), ('-', E(0, -21, z - 1.3, (z - 1.3) * .36))], linea=False, tono=1) for z in (11, 6.6)]
    for l in (-1, 1): c.p(INK, P((l * 3, -7), (l * 13, -12), (l * 12, -3), (l * 5, -2)), linea=False, tono=0); c.p(ACID, P((l * 5, -6), (l * 11, -9.4), (l * 10.4, -4.4), (l * 6, -3.6)), linea=False, tono=3 if w > -.5 else 2, brilla=True)
    c.p(INK, P((-12, 2), (-6, 5), (0, 5.6), (6, 5), (12, 2), (8, 11), (0, 14), (-8, 11)), linea=False, tono=0); [c.p(ACID, P((x - 2, 10.6 - abs(x) * .16), (x, 7), (x + 2, 10.6 - abs(x) * .16)), linea=False, tono=2, brilla=True) for x in (-6, -2, 2, 6)]
    for x, y, a, l in ((-15, -21, -2.5, 15), (14, -21, -.7, 15), (-3, -25, -1.8, 13), (5, -25, -1.2, 13)): hoja(c, x, y, l, a + .08 * w, SELVA, .34)
    for x, y in ((-20, 6), (21, 4), (17, 13)): c.p(BOCA, B((x - 5, y), (x, y - 5), (x + 5, y)), R=3, luz=.08); c.d(x - 1, y - 3, HUESO[4], 2, 1)
@poder(216, 216, n=7, fps=16, una=True)
def raices_2_golpe(c, k):  # raíces con púas que brotan en corona
    g = crece(k, .28); c.p(CORT_, E(0, 6, 62 * min(1, k * 4 + .3), 40 * min(1, k * 4 + .3)), linea=False, tono=0, alfa=150)
    for i in sorted(range(10), key=lambda i: sin(TAU * i / 10)):
        a = TAU * i / 10 + .2; b = pol(28 + 26 * (i % 2), a) * V(1, .7); s = 1 if cos(a) > 0 else -1; h = (56 if i % 2 else 70) * g; q = [b + V(s * 13 * sin(u * 2.4) * g, -h * u + 6 * u * u) for u in np.linspace(0, 1, 8)]; zarza(c, q, 8.4 * min(1, g + .25), CORT_ if i % 2 else SELVA, k, 1.2, s, ESPI, 2, 1.6)
        if g > .5: hoja(c, *q[4], 13 * g, -pi / 2 + s * .9, NAT)
    k < .6 and cascotes(c, 76, k * 1.5, CORT_, 12, 3, 5)
@poder(230, 230, n=8, fps=16, una=True)
def raices_3_golpe(c, k):  # manos de madera que se cierran como una jaula
    g = crece(k, .26); z = max(0, min(1, (k - .26) / .26)); c.p(CORT_, E(0, 8, 70 * min(1, k * 4 + .3), 45 * min(1, k * 4 + .3)), linea=False, tono=0, alfa=160)
    for i in sorted(range(9), key=lambda i: sin(TAU * i / 9 + .1)):
        a = TAU * i / 9 + .1; b = pol(62, a) * V(1, .66); q = [V(b[0] * (1 + .28 * sin(pi * u) - .8 * z * u ** 1.6), b[1] * (1 - .5 * z * u) - 88 * g * u + 20 * z * u * u) for u in np.linspace(0, 1, 9)]; raicita(c, q, 9.4 * min(1, g * 1.5 + .05), CORT_, 3 * min(1, g * 1.5))
        if g > .3:
            d = math.atan2(*(q[-1] - q[-2])[::-1]); [c.p(LATON, P(q[-1] + rot((-2, l * 2.4 - 2), d), q[-1] + rot((14 * g, l * 6), d), q[-1] + rot((-2, l * 2.4 + 2), d)), R=2, luz=.02) for l in (-1, 0, 1)]
            hoja(c, *q[3], 14 * g, d + 1.1, SELVA); c.p(ACID, E(*q[5], 1.9), linea=False, tono=3, brilla=True)
    k < .62 and cascotes(c, 84, k * 1.5, CORT_, 13, 3, 6)
    for i in range(9): a = i * 2.4; u = max(0, k - .3); u and hoja(c, *(pol(26 + 60 * az(i) + 30 * u, a) * V(1, .7) + V(6 * sin(k * 9 + i), -52 * sin(pi * min(1, u * 1.5)))), 12 * (1 - u), a + k * 5, NAT)
@poder(64, 44, n=4, fps=12, tramo=1)
def raices_extienden(c, t):  # raíz que corre por el piso y levanta la tierra
    y = lambda x: 3.4 * sin(TAU * (x / 64 * 1 + .1)); c.p(CORT_, T([(x, y(x) + 4) for x in range(-40, 41, 8)], 10.4, 10.4), linea=False, tono=0)
    for i in range(6):
        for x in rep(c, lado(c, i * 10.7), 7): l = 1 if i % 2 else -1; c.p(CORT_, P(*[pol(3 + az(j, i), j * TAU / 5, (x, y(x) + 4 + l * (9 + 2 * onda(t, i * .3)))) for j in range(5)]), R=2, tex=.2)
    c.p(CORT_, T([(x, y(x)) for x in range(-40, 41, 8)], 6.4, 6.4), R=5, tex=.18, luz=.04)
    for i in range(3):
        for x in rep(c, lado(c, i * 21.3 + 8), 12): l = 1 if i % 2 else -1; c.p(CORT_, T([(x, y(x)), (x + 6, y(x) + l * 7), (x + 12, y(x) + l * 10)], 3, .8), R=2.4, tex=.1); hoja(c, x, y(x) - 4, 8, -1.2 - .3 * l, NAT)
@poder(104, 104, n=7, fps=16, una=True, r=34)
def raices_extienden_golpe(c, k, r=34):
    c.oy = MARGEN + 70; g = crece(k, .26); tierra(c, r * min(1, g * 1.5 + .05), k)
    if g > .08:
        for i, (x, y, h, s) in enumerate(((-18, -6, 42, 1), (18, -7, 44, -1), (0, -9, 58, 1), (-10, 8, 38, -1), (12, 9, 40, 1))): zarza(c, [(x + s * 10 * sin(u * 2.6) * g, y - h * g * u) for u in np.linspace(0, 1, 7)], 6.6 * min(1, g + .3), CORT_ if i % 2 else SELVA, k, 1, s, ESPI, 2, 1.7)
    k < .55 and cascotes(c, 40, k * 1.6, CORT_, 8, 3, 4)
@poder(92, 64, n=6, fps=12, r=34)
def raices_extienden_marca(c, t, r=34):
    tierra(c, r * .96, t)
    for i in range(7): a = TAU * i / 7 + .2; c.l(CORT_, [pol(r * .3, a) * V(1, .6), pol(r * .62, a + .18) * V(1, .6), pol(r * .95, a) * V(1, .6)], 2, 3, dentro=CORT_)
    for i in range(6): a = i * 2.2; c.p(CORT_, P(*[pol(3.4, j * TAU / 5, pol(r * .6, a) * V(1, .6) + V(0, -3 - 3 * onda(t * 2, i * .3))) for j in range(5)]), R=2, tex=.2)
@poder(40, 40, n=6, fps=12)
def raices_siembra(c, t):  # semilla con brote
    c.p(CORT_, B((0, -7), (-8, -1), (-5, 8), (0, 12), (5, 8), (8, -1)), R=6, tex=.12, luz=.05); c.p(LATON, B((-9, -2), (0, -9), (9, -2), (5, 1), (0, 0), (-5, 1)), R=4, tex=.2); hoja(c, 0, -8, 10, -2.2, NAT); hoja(c, 0, -8, 10, -.9, NAT)


# ═══ Esporas ═══
@poder(68, 68, n=8, fps=9, lum=.35)
def esporas_2(c, t, s=7):  # pompón de semillas
    for i in range(14):
        a = TAU * i / 14 + .12 * onda(t, i * .1); d = 20 + 2.4 * onda(t, i * .23); p = pol(d, a); c.l(TOXI, [pol(8, a), p], 1.3, 2)
        for l in (-1, 0, 1): c.l(ACID, [p, pol(6.4, a + l * .7, p)], 1.3, 4 if l == 0 else 3)
        c.p(ESPI, E(*p, 1.5), linea=False, tono=3)
    c.p(ACID, E(0, 0, 10.4), R=9, tex=.18, luz=-.04)
    for x, y, r in ((-3.6, -3, 2.2), (3.6, 1.6, 2.5), (-1.6, 5, 1.7), (3.4, -5, 1.5)): c.p(PURP, E(x, y, r), linea=False, tono=3, brilla=True)
@poder(96, 72, n=8, fps=10, lum=.35)
def esporas_3(c, t, s=7):  # medusa de esporas: cúpula adelante, tentáculos atrás
    for i, y in enumerate((-12, -6, 0, 6, 12)):
        q = [(-2 - j * 6.4, y * (1 - j * .05) + 3.4 * sin(TAU * t - j * 1.1 + i) * (j / 5)) for j in range(7 if i % 2 else 6)]; c.p(TOXI if i % 2 else PURP, T(q, 3, .9), R=2.4, luz=-.02); c.p(ACID, E(*q[-1], 2.2), linea=False, tono=3, brilla=True)
    b = 1 + .07 * onda(t); c.p(ACID, B((-6, -19 * b), (8, -19 * b), (20, -11 * b), (25, 0), (20, 11 * b), (8, 19 * b), (-6, 19 * b), (-2, 9), (-5, 0), (-2, -9)), R=14, luz=-.05, tex=.1)
    for x, y, r in ((9, -10, 3), (15, 1, 3.6), (8, 10, 2.8), (3, 0, 2.2)): c.p(PURP, E(x, y, r), R=2.4, luz=.05, brilla=True)
    for i in range(5): y = (i - 2) * 8.4; c.p(TOXI, E(-5, y, 3, 4.6), R=3, luz=.05)
@poder(104, 84, n=8, fps=8, r=34)
def esporas_nube(c, t, r=34):
    nube(c, GAS, 8, 25, 13, t, .3, .72, 3, False, -.02)
    for i in range(5): u = (t + i / 5) % 1; p = V(-20 + i * 10, 12 - 30 * u); z = 2 + 2.6 * az(i, 2); c.p(ACID, [E(*p, z), ('-', E(*p, max(.4, z - 1.5)))], tono=3, linea=False, brilla=True)
    for i in range(4): p = pol(17, i * 1.7 + .4) * V(1, .7); c.p(PURP, E(*p, 2 + .6 * onda(t, i * .25)), linea=False, tono=3, brilla=True)
@poder(52, 36, n=6, fps=12)
def esporas_brota(c, t):
    for l in (-1, 1): c.p(TOXI, T([(-4, l * 3), (-12, l * (6 + 1.6 * onda(t))), (-20, l * (3 + 3 * onda(t, .3)))], 2.6, .8), R=2, luz=.02)
    c.p(ACID, E(1, 0, 8), R=7, tex=.15, luz=-.02); [c.p(TOXI, P(pol(7, a - .3), pol(12.4, a), pol(7, a + .3)), R=2, luz=.05) for a in (-1.4, -.6, .6, 1.4, 0)]; c.p(PURP, E(2, -1, 2.8), linea=False, tono=3, brilla=True)
@poder(76, 76, n=6, fps=22, una=True)
def imp_naturaleza(c, k):  # hojas que vuelan
    for i in range(7): a = -1.25 + 2.5 * i / 6; d = 5 + 27 * k * (.7 + .4 * az(i)); z = 16 * (1.16 - k); p = pol(d, a, (-6, 0)); hoja(c, *p, z, a + k * (2 if i % 2 else -2), (NAT, SELVA, ACID)[i % 3], .4)
    if k < .55: g = 4.4 * (1 - k * 1.7); c.p(ACID, P((-12, -15), (-12 + g, 0), (-8, 15), (-13 - g * .3, 0)), R=3, luz=.05, brilla=True)


# ═══ Nube tóxica ═══
def cejudo(c, x, y, r, t, R=PURP, boca_=.5):
    """Cara enojada de gas."""
    for l in (-1, 1): c.p(INK, P((x + l * r * .16, y - r * .06), (x + l * r * .78, y - r * .46), (x + l * r * .74, y + r * .1), (x + l * r * .36, y + r * .2)), linea=False, tono=0); c.p(R, E(x + l * r * .5, y - r * .08, r * .13), linea=False, tono=3, brilla=True)
    n = 6; q = [(x + (i / n - .5) * r * 1.4, y + r * (.42 + (.1 if i % 2 else -.04) - .1 * abs(i / n - .5) * 2)) for i in range(n + 1)]; c.p(INK, P(*q, *[(a, b + r * (.12 + .3 * boca_ * (1 - abs(j / n - .5) * 1.7))) for j, (a, b) in enumerate(q)][::-1]), linea=False, tono=0)
@poder(260, 236, n=8, fps=8)
def nube_toxica_2(c, t, r=100):  # la nube está viva y te mira
    nube(c, GAS, 11, 78, 32, t, ap=.82, tex=.3, luz=-.05); x, y = malla(c); q = ruidoso(x, y, 1.1, t, 3); m = (c.due >= 0) & (q > .42); campo(c, GAS, 2 + q * 1.7, m, False)
    for i in range(7): u = (t + i / 7) % 1; p = V(-72 + i * 24, 40 - 74 * u + 12 * az(i)); z = 3 + 5 * az(i, 2); c.p(ACID, [E(*p, z), ('-', E(*p, z - 2))], tono=3, linea=True)
    cejudo(c, 0, -4 + 2 * onda(t), 50, t, PURP, .5 + .5 * onda(t))
@poder(280, 256, n=8, fps=9)
def nube_toxica_3(c, t, r=100):  # calavera de gas con remolino violeta
    x, y, a, d = disco(c, 116, .07, 9, t, 2); g = S_(a * 4 + d * 5 - TAU * t); campo(c, PURP, 1.2 + g * 1.0 - d * .5, (d < 1) & (g > -.5 + d * .5), False); c.contorno()
    nube(c, GAS, 10, 60, 30, t, ap=.84, tex=.3, sem=2, luz=-.06); q = ruidoso(x, y, 1.1, t, 5); m = (c.due >= 0) & (q > .45) & (d < .8); campo(c, GAS, 1.9 + q * 1.6, m, False)
    craneo(c, 0, -10, 42, R5('1e300e 4c7018 84aa34 c0dc6c f0fcc0'), PURP, .5 + .5 * onda(t))
    for i in range(9): u = (t + i / 9) % 1; b = i * 2.4; p = pol(74 + 26 * az(i), b) * V(1, .8) + V(0, -26 * u); z = (4 + 5 * az(i, 2)) * (1 - u * .4); c.p(PURP if i % 2 else ACID, [E(*p, z), ('-', E(*p, z - 1.8))], tono=3, linea=True)
@poder(56, 40, n=5, fps=12, tramo=1)
def nube_toxica_contagio(c, t):  # hilo de gas con burbujas
    for f, R, g in ((0, TOXI, 5), (.5, PURP, 3.4)): c.p(R, T([(x, 6 * sin(TAU * (x / 56 - t + f))) for x in range(-36, 37, 6)], g, g), R=g, tex=.15, luz=-.03)
    for i in range(4):
        for x in rep(c, lado(c, i * 14 + 56 * t), 6): c.p(ACID, E(x, (az(i, 3) - .5) * 20, 2.2 + 1.8 * az(i)), R=2.4, luz=.05, brilla=i % 2 == 0)


# ═══ Dardos venenosos ═══
def pluma_(c, x, y, l, a, R): hoja(c, x, y, l, a, R, .3)
@poder(88, 40, n=6, fps=12, lum=.4)
def dardos_2(c, t, s=5):  # dardo con ampolla de veneno
    for i in range(3): u = (t + i / 3) % 1; c.p(ACID, E(-24 - 14 * u, 5 * sin(i * 2 + u * 4), 2.4 * (1 - u) + .5), linea=False, tono=3, brilla=True)
    for l in (-1, 1): pluma_(c, -10, 0, 17, pi - l * .5, ROSA)
    pluma_(c, -10, 0, 17, pi, AMBAR); c.p(LATON, C((-12, 0), (18, 0), 2.6), R=2.4, luz=.05)
    c.p(ACID, C((-3, 0), (9, 0), 6), R=5, luz=.02, brilla=True); c.p(ACID, C((-2, -2.4), (6, -2.4), 1.3), linea=False, tono=4); [c.p(LATON, C((x, -6), (x, 6), 1.7), R=2, luz=.05) for x in (-5, 11)]
    c.p(MET, P((36, 0), (22, -4.4), (25, 0), (22, 4.4)), R=2.6, luz=.1); c.p(MET, C((14, 0), (26, 0), 1.7), R=1.6)
@poder(120, 56, n=6, fps=12, lum=.4)
def dardos_3(c, t, s=5):  # jeringa con calavera
    for i in range(4): u = (t + i / 4) % 1; c.p(PURP, E(-38 - 14 * u, 6 * sin(i * 2 + u * 4), 2.8 * (1 - u) + .5), linea=False, tono=3, brilla=True)
    c.p(MET, C((-34, 0), (-16, 0), 2.4), R=2.2, luz=.05); c.p(MET, C((-35, -8), (-35, 8), 2.6), R=2.4, luz=.05); c.p(MET, C((-17, -13), (-17, 13), 2.4), R=2.4, luz=.05)
    c.p(R5('2c3c48 5c7c8c 94b8c4 c8e4ec f4fcff'), P((-16, -9.4), (20, -9.4), (25, -4), (25, 4), (20, 9.4), (-16, 9.4)), R=8, luz=.05); q = -7 + 2 * onda(t); c.p(PURP, P((-10, q), (19, q + 1.4 * onda(t, .3)), (22.4, -3), (22.4, 3), (19, 7), (-10, 7)), R=7, luz=.05, linea=False, brilla=True)
    for i in range(3): c.l(INK, [(-6 + i * 8, 9), (-6 + i * 8, 5)], 1.2, 0)
    craneo(c, 4, -.6, 5.8, HUESO, ACID); c.p(LATON, C((25, 0), (32, 0), 3.6), R=3, luz=.05); c.p(MET, P((31, -1.8), (53, 0), (31, 1.8)), R=2, luz=.15); c.p(PURP, E(52 - 3 * t, 2 + 9 * t, 2.2), linea=False, tono=3, brilla=True)
@poder(150, 146, n=7, fps=20, una=True, r=50)
def dardos_dosis(c, k, r=50):  # reventón de veneno
    aro(c, k, r * 1.04, ACID, 3, 2); salpicadura(c, k, r * .95, TOXI, 11, 2, 6, .5); salpicadura(c, k, r * .7, PURP, 7, 5, 4.6, .6)
    if k < .72: e = min(1, .4 + k * 1.8) * (1 if k < .4 else 1 - (k - .4) * 2); [c.p(TOXI, E(*(pol(r * .46 * e, TAU * i / 7 + .3) * V(1, .85)), r * .3 * e + 1), R=r * .26, tex=.25, luz=-.03) for i in range(7)]; c.p(ACID, E(0, 0, r * .46 * e), R=r * .4, luz=-.04, tex=.1); k < .62 and craneo(c, 0, -2 - 20 * k, 19 * min(1, e * 1.1), R5('1e300e 4c7018 84aa34 c0dc6c f0fcc0'), PURP, .8)
@poder(68, 68, n=6, fps=22, una=True)
def imp_veneno(c, k):  # salpicadura ácida con burbujas
    for i in range(7): a = -1.2 + 2.4 * i / 6; d = 5 + 24 * k * (.7 + .4 * az(i)); z = 4.6 * (1.08 - k) * (.7 + .5 * az(i, 2)); z > .7 and gota(c, *pol(d, a, (-6, 0)), z, TOXI if i % 2 else ACID, a, True, 2.2)
    for i in range(4): a = -1 + 2 * i / 3; z = 2 + 3.4 * k * az(i, 4) + 1; k < .8 and c.p(PURP, [E(*pol(6 + 18 * k, a, (-4, -4 * k)), z), ('-', E(*pol(6 + 18 * k, a, (-4, -4 * k)), z - 1.4))], linea=False, tono=3, brilla=True)


# ═══ Espinas venenosas ═══
@poder(340, 340, n=6, fps=22, una=True)
def espinas_venenosas_2(c, k):  # púas con garfios y veneno en la punta
    f = min(1, k * 2.6) * (1 if k < .7 else 1 - (k - .7) * 1.8)
    for i in range(15):
        a = -1.6 + i * 3.2 / 14; L_ = (120 if i % 2 else 88) * f; u = lambda x, y: rot((x, y), a); w = 7 if i % 2 else 5.4; R = SELVA if i % 2 else TOXI
        c.p(R, P(u(L_ * .26, -w), u(L_ * .8, -w * .4), u(L_, 0), u(L_ * .8, w * .4), u(L_ * .26, w)), R=5, luz=.02)
        for x, l in ((.5, 1), (.5, -1), (.72, 1), (.72, -1)): i % 2 and c.p(R, P(u(L_ * x, l * w * .5), u(L_ * (x - .1), l * (w + 8) * f), u(L_ * (x - .08), l * w * .5)), R=3, luz=.05)
        c.p(PURP, P(u(L_ * .8, -w * .42), u(L_ + 3, 0), u(L_ * .8, w * .42)), R=3, luz=.05, brilla=True); f > .7 and i % 2 and c.p(PURP, E(*u(L_ + 9 + 6 * k, 0), 2.8), linea=False, tono=3, brilla=True)
@poder(360, 360, n=7, fps=22, una=True)
def espinas_venenosas_3(c, k):  # aguijones de escorpión
    f = min(1, k * 2.4) * (1 if k < .72 else 1 - (k - .72) * 1.8); ESC = R5('1c0c28 402058 6c3c8c 9c68bc d0a4e4')
    for i in sorted(range(7), key=lambda i: -abs(i - 3)):
        a = -1.62 + i * 3.24 / 6; q = [pol((20 + 84 * u) * f, a - .3 * sin(u * 3.3) * (1 - k * .5) + .1) for u in np.linspace(0, 1, 7)]
        for j, p in enumerate(q): z = (11.4 - j * .8) * f; j and c.p(ESC, C(q[j - 1], p, z * .5), R=3); c.p(ESC, E(*p, z), R=z * .8, luz=.02, tex=.06); c.p(TOXI, E(*p, z * .34), linea=False, tono=3, brilla=True)
        d = math.atan2(*(q[-1] - q[-2])[::-1]); u = lambda x, y: q[-1] + rot((x * f, y * f), d); c.p(TOXI, B(u(3, -9), u(16, -11), u(26, -5), u(26, 5), u(14, 9), u(3, 8)), R=9, luz=.02, tex=.08); c.p(ESPI, P(u(21, -6), u(33, -3), u(47, 10), u(34, 5), u(22, 6)), R=3, luz=.05); f > .8 and c.p(ACID, E(*u(50, 15 + 9 * k), 3), linea=False, tono=3, brilla=True)
@poder(64, 32, n=4, fps=14)
def espinas_venenosas_puas(c, t):
    for i in range(3): u = (t + i / 3) % 1; c.p(PURP, E(-14 - 13 * u, 3 * sin(i * 2 + u * 5), 2 * (1 - u) + .5), linea=False, tono=3, brilla=True)
    c.p(TOXI, P((-13, 0), (-8, -5.4), (10, -3.4), (25, 0), (10, 3.4), (-8, 5.4)), R=4, luz=.03); [c.p(TOXI, P((-6, l * 4), (-13, l * 9), (0, l * 4)), R=2, luz=.05) for l in (-1, 1)]; c.p(PURP, P((11, -3.2), (26, 0), (11, 3.2)), R=2.4, luz=.05, brilla=True)
@poder(356, 356, n=8, fps=22, una=True, r=150)
def espinas_venenosas_erizo(c, k, r=150):  # espinas en todas direcciones
    f = min(1, .3 + k * 2.4); o = max(0, (k - .4) / .6); aro(c, k, r * 1.02, PURP, 4, 2)
    for i in range(26):
        a = TAU * i / 26 + .06 * (i % 3); L_ = (1. if i % 2 else .74) * r * f; b = L_ * (.18 + .62 * o); w = (7 if i % 2 else 5.4) * (1 - o * .75); u = lambda x, y: rot((x, y), a)
        if w > .8: c.p(SELVA if i % 2 else TOXI, P(u(b, -w), u(L_, 0), u(b, w)), R=5, luz=.03); c.p(PURP, P(u(L_ - (L_ - b) * .26, -w * .3), u(L_ + 3, 0), u(L_ - (L_ - b) * .26, w * .3)), R=2.4, luz=.05, brilla=True)
    k < .8 and salpicadura(c, k, r * .9, ACID, 12, 4, 5, .25)
