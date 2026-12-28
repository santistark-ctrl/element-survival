"""Aspectos (_2 y _3), características e impactos de Luz y Energía. Mismas reglas que niveles.py."""
from niveles import *
from niveles_aire import cinta, luna

SOL = R5('7a3a08 d87a14 ffb82c ffe07c fff4c8'); PLUMA = R5('7a4a1c d89a3c fcd478 fff0b8 fffbe8'); CIELO = R5('123470 2c6ccc 6cb0f0 b8e0ff eef8ff')
MAG = R5('3a0a4e 8a1c9c d44cc4 ff94e0 ffdcf6'); PLAS = R5('0a2458 1a5cc8 38acf0 90e0ff e6faff'); AÑIL = R5('1c0c4a 4420a0 7c48e0 b48cff e8d8ff'); ORO2 = R5('5a2c08 b06a18 e8a838 ffdc78 fff6d0')
IRIS = [R5('6a0c1c c02434 f85450 ff9c8c ffdcd0'), R5('6a3008 cc6a14 ff9c34 ffcc80 fff0d0'), R5('6a5408 c8a41c f8dc48 fff08c fffbd8'), R5('0c4a24 1c9448 4cd878 a0f8b0 e4ffe8'), R5('0c3a6a 1c78cc 4cb4f8 a4dcff e4f6ff'), R5('300c5e 6828b4 a05cf0 d0a4ff f2e4ff')]


def rep(c, x, m=40):
    """Copias de una figura para que el tramo empalme en los bordes."""
    return [x + k * c.w for k in (-1, 0, 1) if abs(x + k * c.w) < c.w / 2 + m]
def pluma(c, x, y, l, a, R=PLUMA, g=.3):
    q = lambda u, v: V(x, y) + rot((u * l, v * l), a); c.p(R, B(q(0, -g * .5), q(.4, -g), q(1, -g * .1), q(.8, g * .4), q(.3, g * .6)), R=l * .24, luz=.06); c.l(R, [q(.06, 0), q(.78, -.02)], 1, 1, dentro=R)
def aureola(c, x, y, r, R=ORO2, g=2.6, ap=1.):
    c.p(R, [E(x, y, r, r * ap), ('-', E(x, y, r - g, r * ap - g * min(1, ap + .25)))], R=g, luz=.1, brilla=True)


# ═══ Rayo sagrado ═══
@poder(80, 60, n=6, fps=16, tramo=1)
def rayo_sagrado_2(c, t):  # dos cintas de oro que se trenzan alrededor del haz
    cinta(c, SOL, 16, 1, -t, 3.6, 1); haz(c, 21, t, LUZ_, .3); cinta(c, SOL, 16, 1, -t + .5, 3.6, 2); cinta(c, LUZ_, 16, 1, -t + .5, 1.2, 4)
    for i in range(2):
        for x in rep(c, lado(c, i * 40 + 80 * t), 10): y = 20 * (1 if i else -1); c.p(LUZ_, [C((x - 4.6, y), (x + 4.6, y), 1.1), C((x, y - 6.4), (x, y + 6.4), 1.1)], linea=False, tono=4, brilla=True)
@poder(112, 100, n=6, fps=14, tramo=1)
def rayo_sagrado_3(c, t):  # el haz lleva alas: filas de plumas y aureolas que corren
    for l in (-1, 1):
        for i in range(8):
            for x in rep(c, lado(c, i * 14 + 14 * t)): pluma(c, x + 6, l * 9, 34 + 3 * onda(t, i / 8), l * (pi - .62), PLUMA, .26)
        for i in range(8):
            for x in rep(c, lado(c, i * 14 + 7 + 14 * t)): pluma(c, x + 6, l * 8, 22, l * (pi - .5), SOL, .3)
    haz(c, 24, t, LUZ_, .32)
    for i in range(2):
        for x in rep(c, lado(c, i * 56 + 112 * t), 12): c.p(SOL, [E(x, 0, 6, 17), ('-', E(x, 0, 3.4, 14))], R=3, luz=.1, brilla=True)
G_['rayo_sagrado_2_punta'] = dict(f=punta(SOL, 25, lambda c, t: chispa(c, 0, 0, 25, LUZ_, 4, TAU / 4 * t)), w=74, h=74, n=4, fps=14, una=False, meta={})
def _punta3(c, t):
    for i in range(10): a = TAU * i / 10 + TAU / 10 * t; pluma(c, *pol(13, a), 30 if i % 2 else 22, a, PLUMA if i % 2 else SOL, .3)
    c.p(LUZ_, E(0, 0, 17), R=15, luz=.12, brilla=True); c.p(LUZ_, E(0, 0, 10), tono=4, linea=False, brilla=True); aureola(c, 0, 0, 25 + 2 * onda(t), SOL, 2.6)
G_['rayo_sagrado_3_punta'] = dict(f=_punta3, w=108, h=108, n=4, fps=14, una=False, meta={})
@poder(64, 44, n=6, fps=16, tramo=1, ancho=24)
def rayo_sagrado_prisma(c, t):  # arcoíris
    x, y = malla(c); d = 1.6 * S_(TAU * (x / c.w - t)); b = np.floor((y + d + 12.6) / 4.2)
    for i, R in enumerate(IRIS): campo(c, R, 1.5 + .8 * S_(TAU * (x / c.w * 2 - t * 2 + i * .17)) + (np.abs(y + d + 12.6 - (i + .5) * 4.2) < .9) * .5, b == i, False)
    for i in range(3): c.p(LUZ_, estrella(lado(c, i * 21.3 + 64 * t), (-8, 7, -1)[i], 4.4, 1.1, 4), linea=False, tono=4, brilla=True)
@poder(112, 76, n=6, fps=12, r=40)
def rayo_sagrado_pilares(c, t, r=40):  # sello de luz en el piso
    ap = .6; f = .5 + .5 * onda(t)
    for d, g in ((r, 3), (r * .74, 2)): c.p(SOL, [E(0, 0, d, d * ap), ('-', E(0, 0, d - g, d * ap - g * .8))], tono=2, linea=False, brilla=True)
    for i in range(8): a = TAU * (i + t) / 8; p, q = V(*pol(r * .76, a)) * V(1, ap), V(*pol(r * .96, a)) * V(1, ap); c.l(LUZ_, [p, q], 1.5, 3, brilla=True)
    P_ = [pol(r * (.62 if i % 2 == 0 else .2), TAU * i / 8 + pi / 2) * V(1, ap) for i in range(8)]; c.p(SOL, P(*P_), linea=False, tono=1 + int(f * 2.4), brilla=True)
@poder(140, 236, n=8, fps=22, una=True, r=40)
def rayo_sagrado_pilares_golpe(c, k, r=40):  # columna de luz con plumas que se sueltan
    c.oy = MARGEN + 160; g = min(1, .3 + k * 3) * (1 if k < .45 else max(0, 1 - (k - .45) / .5))
    c.p(SOL, [E(0, 0, r * (.5 + .6 * k), r * (.3 + .36 * k)), ('-', E(0, 0, r * (.5 + .6 * k) - 5 * (1.05 - k), r * (.3 + .36 * k) - 4 * (1.05 - k)))], tono=2, linea=False, brilla=True)
    if g > .06:
        for w, R, z, al in ((29, SOL, 1, 105), (20, SOL, 2, 130), (12, SOL, 3, 170), (5.4, LUZ_, 4, 255)): w *= g; c.p(R, B((-w * .3, -158), (w * .3, -158), (w * .66, -70), (w, -4), (w * .7, w * .32), (-w * .7, w * .32), (-w, -4), (-w * .66, -70), n=5), R=w, tono=z, linea=False, brilla=z == 4, alfa=al)
    for i in range(6): a = i * 2.4; u = min(1, k * 1.3); pluma(c, cos(a) * r * (.25 + .5 * u), -20 - 50 * az(i) + 46 * u * az(i, 2) - 8, 13 * (1.1 - k), a + 3 * k, PLUMA, .32)
    motas(c, k, r * .9, SOL, 6, 5, 40)


# ═══ Orbe de luz ═══
@poder(76, 76, n=8, fps=12, lum=.35)
def orbe_luz_2(c, t, s=9):  # sol con anillo de runas
    for i in range(10): a = TAU * (i + 2 * t) / 10; L_ = 30 if i % 2 == 0 else 23; c.p(SOL if i % 2 == 0 else ORO2, P(pol(11, a - .3), pol(L_ + 1.4 * onda(t * 2, i * .25), a + .1), pol(11, a + .3)), R=4, luz=.06, brilla=i % 2 == 0)
    c.p(ORO2, [E(0, 0, 16.5), ('-', E(0, 0, 13.4))], R=3, luz=.12)
    for i in range(6): p = pol(15, -TAU * (i + t) / 6); c.d(p[0] - 1, p[1] - 1, LUZ_[4], 2, 2, True)
    c.p(SOL, E(0, 0, 10.6), R=9, luz=.06, brilla=True); c.p(LUZ_, E(-1.6, -1.6, 5.4), tono=3, linea=False, brilla=True); c.p(LUZ_, E(-2.4, -2.4, 2.6), tono=4, linea=False, brilla=True)
@poder(116, 104, n=8, fps=12, lum=.25, derecho=1)
def orbe_luz_3(c, t, s=9):  # serafín: un ojo de luz con seis alas
    b = onda(t)
    for l in (-1, 1):
        for a, L_, n in ((.95, 32, 4), (-.98, 34, 4), (-.02, 40, 5)):
            for j in range(n):
                g = (a + (j - (n - 1) / 2) * .19) * l + .09 * b * l * (1 if a else -1); an = g if l > 0 else pi + g
                pluma(c, *pol(9, an), L_ - 4 * abs(j - (n - 1) / 2), an, PLUMA if j % 2 else SOL, .24)
    c.p(ORO2, E(0, 0, 13.6), R=11, luz=.02); c.p(PLUMA, B((-12.4, 0), (-6, -7.6), (6, -7.6), (12.4, 0), (6, 7.6), (-6, 7.6)), R=8, luz=.06, linea=False)
    c.p(CIELO, E(1.4, 0, 6.2), R=5, luz=.05, brilla=True); c.p(INK, E(2, 0, 2, 4.6), tono=0, linea=False); c.d(3, -4, LUZ_[4], 2, 2, True); aureola(c, 0, -19 + b, 9, SOL, 2.2, .36)
@poder(40, 40, n=6, fps=12)
def orbe_luz_satelites(c, t):  # estrellita que gira
    c.p(SOL, estrella(0, 0, 10, 4.6, 5, TAU / 5 * t - pi / 2), R=5, luz=.12, brilla=True); c.p(LUZ_, E(0, 0, 3), tono=4, linea=False, brilla=True)
@poder(56, 40, n=6, fps=14)
def orbe_luz_divide(c, t):  # estrella con cola
    for l, g in ((-4, 11), (4, 13), (0, 20)): c.p(SOL if l else LUZ_, P((-2, l - 2.6), (-6 - g - 3 * onda(t, l * .1), l * .6), (-2, l + 2.6)), R=2.4, luz=.05, brilla=True)
    c.p(SOL, estrella(4, 0, 10.4, 5, 5, TAU / 5 * t), R=5, luz=.14, brilla=True); c.p(LUZ_, E(4, 0, 3.4), tono=4, linea=False, brilla=True)


# ═══ Destello ═══
@poder(92, 60, n=6, forma='radial', paso=40)
def destello_2(c, t):  # abanico de luz con dos estrellas
    f = 1 + .12 * onda(t); o = (-32, 0)
    for a, L_, R in ((-.42, 47, ORO2), (.42, 47, ORO2), (-.21, 54, SOL), (.21, 54, SOL)): c.p(R, P(pol(4, a - 1, o), pol(L_ * .5, a - .1, o), pol(L_ * f, a, o), pol(L_ * .5, a + .1, o), pol(4, a + 1, o)), R=4, luz=.06, brilla=R is SOL)
    c.p(SOL, P((-30, 0), (0, -4.4), (28, 0), (0, 4.4)), R=4, luz=.12, brilla=True)
    c.p(SOL, estrella(24, 0, 15 * f, 3.6, 4, TAU / 8 * t), R=5, luz=.15, brilla=True); c.p(LUZ_, E(24, 0, 3.4), tono=4, linea=False, brilla=True); chispa(c, -2, 0, 7 * (2 - f), LUZ_, 4)
@poder(108, 64, n=6, forma='radial', paso=46)
def destello_3(c, t):  # espadas de luz
    f = onda(t); c.p(ORO2, P((-18, -5.4), (30, -4.6), (45 + f, 0), (30, 4.6), (-18, 5.4)), R=6, luz=.04); c.p(SOL, P((-16, -2.6), (30, -2.4), (41 + f, 0), (30, 2.4), (-16, 2.6)), linea=False, tono=3, brilla=True); c.l(LUZ_, [(-14, 0), (36, 0)], 1.6, 4, brilla=True)
    c.p(ORO2, B((-16, -15), (-11, -11), (-13, 0), (-11, 11), (-16, 15), (-20, 8), (-19, 0), (-20, -8)), R=4, luz=.08); c.p(ORO2, C((-20, 0), (-32, 0), 2.6), R=2.4); c.p(CIELO, E(-15.4, 0, 3), R=3, luz=.1, brilla=True); c.p(ORO2, E(-34, 0, 3.4), R=3, luz=.1)
    for l in (-1, 1): pluma(c, -14, l * 7, 19 + 2 * f, l * (pi - .75), PLUMA, .3); u = (t + (l > 0) * .5) % 1; c.p(LUZ_, estrella(-8 + 48 * u, l * (9 - 3 * u), 4.4 * (1 - u * .6), 1, 4), linea=False, tono=4, brilla=True)
@poder(72, 72, n=6, fps=10)
def destello_marca(c, t):  # sello que se cierra sobre el enemigo
    aureola(c, 0, 0, 21, SOL, 2); d = 25 - 3 * (.5 + .5 * onda(t))
    for i in range(4): a = TAU * (i + t) / 4; c.p(LUZ_, P(pol(d - 11, a), pol(d + 1, a - .24), pol(d + 1, a + .24)), R=3, luz=.05, brilla=True)
    for i in range(8): a = -TAU * (i + t) / 8; c.l(SOL, [pol(16, a), pol(19, a)], 1.4, 3, brilla=True)
@poder(92, 92, n=7, fps=22, una=True, r=30)
def destello_marca_golpe(c, k, r=30):
    aro(c, k, r * 1.12, SOL, 4, 2); k < .8 and petalos(c, k, r, SOL, 8, .22, 1.1, .2, 'espina'); k < .55 and chispa(c, 0, 0, r * (.95 - k), LUZ_, 4, k)
@poder(76, 32, n=4, fps=16)
def destello_lanzas(c, t):  # lanza de luz
    for l in (-1, 1): x = -8 - 14 * ((t + (l > 0) * .5) % 1); c.l(SOL, [(x - 12, l * 5), (x, l * 5)], 1.4, 3, brilla=True)
    c.p(SOL, C((-30, 0), (10, 0), .8, 2.2), R=2, luz=.1, brilla=True); c.p(ORO2, P((8, -7), (30, 0), (8, 7), (13, 0)), R=4, luz=.08); c.p(LUZ_, P((12, -2.4), (28, 0), (12, 2.4)), linea=False, tono=4, brilla=True)
@poder(64, 60, n=6, fps=22, una=True)
def imp_luz(c, k):  # abanico de destellos
    for i, a in enumerate((-1.2, -.6, 0, .6, 1.2)): d = 4 + 12 * k; L_ = (18 if i % 2 == 0 else 13) * (1.08 - k); c.p(SOL if i % 2 else LUZ_, P(pol(d, a - .3, (-6, 0)), pol(d + L_, a, (-6, 0)), pol(d, a + .3, (-6, 0))), R=2.6, luz=.1, brilla=True)
    if k < .6: chispa(c, -4, 0, 15 * (1 - k), LUZ_, 4, k)


# ═══ Pulso de energía ═══
@poder(64, 48, n=4, fps=20, tramo=1)
def pulso_energia_2(c, t):  # rombos que corren por dos ondas
    haz(c, 6, t, MAG, .4); cinta(c, AÑIL, 9, 1, -t, 1.8, 2); cinta(c, AÑIL, 9, 1, -t + .5, 1.8, 2)
    for i in range(2):
        for x in rep(c, lado(c, i * 32 + 64 * t), 12): c.p(MAG, [P((x - 12, 0), (x, -14), (x + 12, 0), (x, 14)), ('-', P((x - 7, 0), (x, -8.4), (x + 7, 0), (x, 8.4)))], tono=2, linea=False, brilla=True); c.p(MAG, E(x, 0, 2.6), tono=4, linea=False, brilla=True)
@poder(84, 64, n=4, fps=20, tramo=1)
def pulso_energia_3(c, t):  # hexágonos de plasma unidos por rayos
    zig(c, PLAS, 17, 2.4, 60 + int(t * 4), 6); zig(c, MAG, 14, 2.6, 70 + int(t * 4), 6); haz(c, 8, t, PLAS, .36)
    for i in range(2):
        for x in rep(c, lado(c, i * 42 + 84 * t), 18): H = lambda r: P(*[pol(r, j * pi / 3 + pi / 6 + (t + i) * pi / 3, (x, 0)) for j in range(6)]); c.p(PLAS, [H(16), ('-', H(11.6))], tono=2, linea=False, brilla=True); c.p(MAG, [H(9), ('-', H(6.2))], tono=2, linea=False, brilla=True); c.p(PLAS, E(x, 0, 3), tono=4, linea=False, brilla=True)
def _chisp(R, r, R2, n): return dict(f=chispazo(R, r, R2), w=int(r * 2.7), h=int(r * 2.7), n=5, fps=20, una=True, meta={})
G_['pulso_energia_2_golpe'] = _chisp(MAG, 25, None, 5); G_['pulso_energia_3_golpe'] = _chisp(PLAS, 32, MAG, 5)
@poder(116, 116, n=6, fps=22, una=True)
def pulso_energia_carga(c, k):  # la carga que se acumula: anillo de rayos
    r = 48; aro(c, k, r, MAG, 4, 2); e = 1 - k
    for i in range(6): a = TAU * i / 6 + k; k < .85 and rayo(c, [pol(r * (.16 + .3 * k), a), pol(r * (.55 + .4 * k), a + .2)], 2.6 * e + .5, AÑIL if i % 2 else MAG, i + int(k * 6) * 7, 7)
    k < .5 and c.p(MAG, E(0, 0, 12 * (1 - k)), R=9, luz=.15, brilla=True)
@poder(64, 44, n=6, fps=14, tramo=1, ancho=24)
def pulso_energia_red(c, t):  # alambrado de energía en el piso
    for i in range(4):
        x0 = -32 + i * 16
        for s in (-1, 1): c.p(MAG, C((x0 - 8, -11 * s), (x0 + 24, 11 * s), .9), linea=False, tono=1 + ((i + int(t * 6)) % 3 == 0), brilla=True)
    for l in (-1, 1): zig(c, MAG, 3.4, 2, 90 + int(t * 6) + (l > 0) * 9, 5) if False else c.p(AÑIL, T([(-38 + j * 6, l * 12 + (az(j % 11 + int(t * 6) * 3, l + 5) - .5) * 5 * (0 < j % 11 < 11)) for j in range(13)], 1.4, 1.4), linea=False, tono=3, brilla=True)
    for i in range(4): c.d(-32 + i * 16 + 7, -1, MAG[4 if (i + int(t * 6)) % 3 == 0 else 3], 2, 2, True)


# ═══ Núcleo de energía ═══
def orbitas(c, r, t, R, n=3, ap=.36, g=1.6, bola=3., giro=0.):
    """Electrones en sus órbitas inclinadas."""
    for i in range(n):
        g0 = giro + pi * i / n; q = [rot((r * cos(u), r * ap * sin(u)), g0) for u in np.linspace(0, TAU, 30)]; c.p(R, T(q, g, g), linea=False, tono=2, brilla=True); a = TAU * (t + i / n); p = rot((r * cos(a), r * ap * sin(a)), g0); c.p(R, E(*p, bola), R=bola, luz=.2, brilla=True)
@poder(92, 92, n=8, fps=14)
def nucleo_2(c, t, s=20):  # reactor: carcasa de seis garras y dos órbitas
    orbitas(c, 35, t, MAG, 2, .34, 1.8, 3.6, .5)
    for i in range(6):
        a = TAU * i / 6 + TAU / 6 * t; q = lambda d, b: pol(d, a + b); c.p(AÑIL, P(q(12, -.42), q(22, -.44), q(37, .02), q(26, .1), q(21, .3), q(12, .42)), R=5, luz=-.02); c.l(MAG, [q(19, -.2), q(30, -.04)], 1.5, 3, brilla=True)
    c.p(ENE, E(0, 0, 14.5 + onda(t)), R=12, luz=-.08); c.p(ENE, E(-2, -2, 6), tono=3, linea=False); c.p(ENE, E(-3, -3, 2.6), tono=4, linea=False, brilla=True)
@poder(116, 116, n=8, fps=14)
def nucleo_3(c, t, s=20):  # estrella de plasma encerrada en tres anillos
    for i in range(14): a = TAU * (i + az(i) * .5) / 14; L_ = 26 + 7 * onda(t, az(i, 2)); c.p(MAG, B(pol(15, a - .24), pol(L_, a + .12), pol(15, a + .24), n=5), R=4, luz=-.02)
    orbitas(c, 45, t, PLAS, 3, .3, 2.4, 4.4, TAU / 6 * t * 0 + .3)
    c.p(MAG, E(0, 0, 19), R=15, luz=-.02, tex=.2, o=(t * 40, 0)); c.p(ENE, B(*[pol(12 + 2 * onda(t * 2, i / 7), TAU * i / 7) for i in range(7)]), R=9, luz=.04, linea=False); c.p(ENE, E(0, 0, 5.4), tono=4, linea=False, brilla=True)
    j = int(t * 8); rayo(c, [pol(18, j * 2.4), pol(33, j * 2.4 + .3), pol(43, j * 2.4)], 1.6, PLAS, j, 5)
@poder(56, 36, n=4, fps=18, tramo=1)
def nucleo_arco(c, t): zig(c, AÑIL, 10, 2.4, 110 + int(t * 4), 5); zig(c, MAG, 6, 2.8, 120 + int(t * 4), 5)
@poder(72, 76, n=5, fps=14, forma='radial', paso=48, r=90)
def nucleo_pulso(c, t):  # frente de onda con dientes
    for d, R, g in ((-14, AÑIL, 2.6), (0, MAG, 4.4)): c.p(R, T([(d + 6 - (y / 26) ** 2 * 6 + (2.4 if j % 2 else -2.4) * (g > 3), y) for j, y in enumerate(np.linspace(-29, 29, 13))], g, g), R=3, luz=.06, brilla=True)
    for i in range(3): u = (t + i / 3) % 1; c.p(MAG, C((8 + 16 * u, (i - 1) * 18), (14 + 16 * u, (i - 1) * 19), 1.7 * (1.1 - u), .5), linea=False, tono=3, brilla=True)


# ═══ Rayo de energía ═══
@poder(80, 60, n=6, fps=18, tramo=1)
def rayo_de_energia_2(c, t):  # flechas que corren por el haz
    haz(c, 19, t, MAG, .26); cinta(c, AÑIL, 14, 1, -t, 3, 2); cinta(c, AÑIL, 14, 1, -t + .5, 3, 2)
    for i in range(3):
        for x in rep(c, lado(c, i * 26.67 + 80 * t), 16): c.p(MAG, P((x - 8, -14), (x + 1, -14), (x + 11, 0), (x + 1, 14), (x - 8, 14), (x + 2, 0)), R=5, luz=.12, linea=False, brilla=True)
@poder(104, 84, n=6, fps=18, tramo=1)
def rayo_de_energia_3(c, t):  # cañón de plasma: anillos, tres ondas y descargas
    for f, R in ((0, PLAS), (1 / 3, MAG), (2 / 3, AÑIL)): cinta(c, R, 25, 1, -t + f, 3.4, 2)
    haz(c, 24, t, PLAS, .3); haz(c, 9, -t, MAG, .4)
    for i in range(2):
        for x in rep(c, lado(c, i * 52 + 104 * t), 20): c.p(MAG, [E(x, 0, 8, 26), ('-', E(x - 1, 0, 5, 22))], R=3, luz=.1, brilla=True)
    for l in (-1, 1): j = int(t * 6) + (l > 0) * 3; x = lado(c, j * 37); abs(x) < 34 and rayo(c, [(x - 14, l * 14), (x, l * 30), (x + 15, l * 17)], 1.4, PLAS, j, 5)
G_['rayo_de_energia_2_punta'] = dict(f=punta(MAG, 22, lambda c, t: aureola(c, 0, 0, 25 + 2 * onda(t), AÑIL, 2)), w=72, h=72, n=4, fps=14, una=False, meta={})
G_['rayo_de_energia_3_punta'] = dict(f=punta(PLAS, 27, lambda c, t: [aureola(c, 0, 0, 34 - 6 * i + 2 * onda(t, i * .5), MAG if i else AÑIL, 2.2) for i in range(2)]), w=92, h=92, n=4, fps=14, una=False, meta={})
@poder(64, 40, n=4, fps=20, tramo=1, ancho=20)
def rayo_de_energia_rebota(c, t): haz(c, 12, t, MAG, .3); zig(c, MAG, 13, 2, 130 + int(t * 4), 5); zig(c, AÑIL, 11, 2, 140 + int(t * 4), 5)
@poder(64, 40, n=6, fps=18, tramo=1, ancho=20)
def rayo_de_energia_atras(c, t):  # contrahaz celeste
    haz(c, 14, t, PLAS, .3); cinta(c, PLAS, 10, 1, -t, 2, 2); cinta(c, AÑIL, 10, 1, -t + .5, 2, 2)
@poder(64, 60, n=6, fps=22, una=True)
def imp_energia(c, k):  # chispas en ángulo y un hexágono que se abre
    r = 8 + 13 * k; H = lambda d: P(*[pol(d, j * pi / 3 + k, (-3, 0)) for j in range(6)]); g = 3 * (1.05 - k); c.p(MAG, [H(r), ('-', H(r - g))], tono=2, linea=False, brilla=True)
    for i, a in enumerate((-1.1, -.4, .35, 1.05)): rayo(c, [pol(4 + 7 * k, a, (-5, 0)), pol(12 + 15 * k, a, (-5, 0))], 2.2 * (1.05 - k), ENE if i % 2 else MAG, i + int(k * 6) * 5, 4)
    if k < .5: c.p(ENE, E(-3, 0, 6.4 * (1 - k)), R=5, luz=.2, brilla=True)
