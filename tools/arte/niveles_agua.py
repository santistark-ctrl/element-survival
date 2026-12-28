"""Aspectos (_2 y _3), características e impactos de Agua, Hielo y Sangre. Mismas reglas que niveles.py."""
from niveles import *

MAR = R5('06224e 0f55a8 2a94e0 8ce0ff ffffff'); ESPU = R5('3a86c8 7cc4f0 c8f0ff f4fcff ffffff'); TURQ = R5('0a4a5e 14909a 3cd8d0 b0fff0 ffffff')
ESCAR = R5('1a2a6e 4a7ad8 8cc4ff d4f0ff ffffff'); CORAL = R5('24000a 5c0414 a01024 e8404c ffb8a8'); VIDRIO = R5('1a5aa0 2f86d8 5cc0f4 b8f0ff ffffff')


def gota(c, x, y, r, R=AGU, a=-pi / 2, brilla=True, l=2.):
    """Gota que va hacia `a`, con la punta atrás."""
    u = lambda p, q: V(x, y) + rot((p * r, q * r), a); c.p(R, B(u(1, 0), u(.6, -.85), u(-.5, -.75), u(-l, 0), u(-.5, .75), u(.6, .85)), R=r, luz=.08, brilla=brilla)
    if r > 2.4: c.p(R, E(*u(.3, -.3), r * .34, r * .2, a), tono=4, linea=False, brilla=brilla)
def pompa(c, x, y, r, R=AGU, dentro=130, giro=0.):
    c.p(R, E(x, y, r - 1.6, r - 1.6), linea=False, tono=2, alfa=dentro); c.p(VIDRIO, [E(x, y, r, r), ('-', E(x, y, r - 1.9, r - 1.9))], R=4, tono=2)
    c.p(R, E(*pol(r * .55, -2.3 + giro, (x, y)), r * .3, r * .18, -.7), tono=4, linea=False, brilla=True); r > 6 and c.p(R, T([pol(r * .7, u + giro, (x, y)) for u in np.linspace(.4, 1.3, 6)], 1, 1), tono=3, linea=False)
def salpicadura(c, k, r, R, n=10, sem=0, tam=4., alto=.7):
    """Gotas que saltan en arco."""
    for i in range(n):
        a = TAU * (i + az(i, sem) * .7) / n; d = r * (.2 + .85 * k) * (.75 + .3 * az(i, sem + 1)); h = sin(pi * min(1, k * 1.05)) * r * alto * (.5 + .6 * az(i, sem + 2)); z = tam * (.6 + .6 * az(i, sem + 3)) * (1.05 - k * .7)
        z > .6 and gota(c, cos(a) * d, sin(a) * d * .7 - h, z, R, math.atan2(sin(a) * .7 + (k - .5) * 1.6, cos(a)), l=1.7)


# ═══ Látigo de agua ═══
def latigo(r, k, f=1., fase=0., amp=.16):
    a = -.95 + 1.9 * min(1, k * 1.25); return a, [pol(r * (.12 + .88 * u) * f, a - (1 - u) * .2 - .95 * u * (1 - k) * .6 + amp * sin(u * 9 + k * 6 + fase)) for u in np.linspace(0, 1, 18)]
def barrida(c, r, k, f, a, R, g, hasta=1.9):
    """Media luna de agua que deja el latigazo, con gotas que se escapan."""
    n = 16; largo = min(hasta, .5 + k * 2.4); p = [pol(r * f, a - largo * j / n) for j in range(n + 1)]; q = [pol(r * f - g * sin(pi * min(1, j / n * .8 + .2)) * (1 - j / n) - 1, a - largo * j / n) for j in range(n + 1)]
    c.p(R, P(*p, *q[::-1]), R=g * .6, luz=.05, brilla=True); c.p(ESPU, T([pol(r * f - 1, a - largo * j / n) for j in range(n)], 3.4, .6), tono=4, linea=False, brilla=True)
    for i in range(9): b = a - largo * (i + .6 * az(i, 4)) / 9; gota(c, *pol(r * f + 5 + 13 * k * az(i, 1), b), 4.2 * (.5 + .6 * az(i, 2)) * (1.1 - k * .5), ESPU if i % 3 else AGU, b + 1.1)
@poder(320, 300, n=6, fps=22, una=True)
def latigo_agua_2(c, k, r=120):  # dos chorros trenzados con espuma
    f = 1 if k < .8 else .6; a, p1 = latigo(r, k, f); _, p2 = latigo(r, k, f, pi, .22); barrida(c, r * 1.02, k, f, a, AGU, 20)
    for p, R, g in ((p2, MAR, 6), (p1, AGU, 8.4)): c.p(R, T(p, g, 3), R=5, luz=.1, brilla=True); c.p(R, T(p[2:-1], g * .32, 1), tono=4, linea=False, brilla=True)
@poder(350, 330, n=7, fps=23, una=True)
def latigo_agua_3(c, k, r=120):  # serpiente de agua
    f = 1 if k < .82 else .66; a, p = latigo(r, k, f, 0, .2); barrida(c, r * 1.05, k, f, a, MAR, 30, 2.1)
    for j in range(4, 17, 2): d = math.atan2(*(p[j] - p[j - 1])[::-1]); q = lambda x, y: p[j] + rot((x, y), d); c.p(TURQ, P(q(-6, -5), q(-7, -17), q(6, -5)), R=4, luz=.1, brilla=True)
    c.p(AGU, T(p, 6, 10), R=9, luz=.06, brilla=True); c.p(AGU, T([q + V(-1, -2) for q in p[2:-1]], 1.6, 3), tono=4, linea=False, brilla=True)
    d = math.atan2(*(p[-1] - p[-3])[::-1]); u = lambda x, y: p[-1] + rot((x, y), d)
    c.p(MAR, B(u(-8, 6), u(8, 7), u(22, 12), u(8, 16), u(-8, 13)), R=5); c.p(INK, P(u(4, 3), u(24, 5), u(20, 11), u(4, 8)), linea=False, tono=0)
    for x in (12, 18): c.p(DIENTE, P(u(x - 2, 3), u(x, 10), u(x + 2, 3)), tono=3, linea=False)
    for l, w in ((-1, 26), (-.4, 20)): c.p(TURQ, P(u(-4, l * 9), u(-w, l * 20 - 3), u(-9, l * 4)), R=4, luz=.1, brilla=True)
    c.p(AGU, B(u(-12, -9), u(4, -12), u(20, -6), u(30, 0), u(26, 5), u(8, 4), u(-10, 8)), R=10, luz=.1, brilla=True); c.p(AMBAR, E(*u(7, -4), 3), tono=3, brilla=True); c.p(INK, E(*u(8, -4), 1.3), tono=0, linea=False)
@poder(76, 84, n=4, fps=16)
def latigo_agua_salpica(c, t):  # filo de agua que sale volando
    for i in range(6): u = (t + i / 6) % 1; gota(c, -6 - u * 20, (az(i, 3) - .5) * 40, 2.6 * (1 - u) + .8, AGU, 0)
    c.p(MAR, B((20, 0), (13, -19), (-6, -30), (3, -13), (6, 0), (3, 13), (-6, 30), (13, 19)), R=7, luz=.08, brilla=True); c.p(AGU, B((19, 0), (12, -16), (0, -25), (8, -11), (10, 0), (8, 11), (0, 25), (12, 16)), R=5, luz=.2, linea=False, brilla=True)
    c.p(ESPU, T([(18.5 - (abs(i - 5) / 5) ** 2 * 17, (i - 5) * 5.2) for i in range(11)], 1.7, 1.7), tono=4, linea=False, brilla=True)


# ═══ Ola ═══
def corrida(c, dx, f, *a, **k): c.ox += dx; f(c, *a, **k); c.ox -= dx
@poder(92, 100, forma='radial', paso=48)
def ola_2(c, t): corrida(c, -17, cresta, 46, 14, MAR, (t + .5) % 1); cresta(c, 58, 22, AGU, t, rulo=1.3)  # doble cresta
@poder(120, 128, n=8, forma='radial', paso=64)
def ola_3(c, t):  # muralla con garras de espuma
    corrida(c, -25, cresta, 58, 18, MAR, (t + .5) % 1); cresta(c, 78, 31, MAR, t, rulo=1.4)
    for i in range(6):
        y = (-.42 + i * .168) * 80; s = 1 if y > 0 else -1; l = 15 + 6 * onda(t, i * .27); x = 13 - (abs(y) / 40) ** 2 * 6
        c.p(ESPU, B((x - 9, y - 6), (x + l * .55, y - 5), (x + l, y + s * 5), (x + l * .5, y + 2.6), (x - 9, y + 6)), R=4, luz=.12, brilla=True)
@poder(72, 88, forma='radial', paso=42)
def ola_resaca(c, t):  # el agua que vuelve: lenguas hacia adentro
    for i, y in enumerate((-17, 0, 17)):
        L_ = 27 + 6 * onda(t, i * .3); c.p(MAR, B((14, y - 9), (-L_ * .3, y - 7), (-L_, y), (-L_ * .3, y + 7), (14, y + 9)), R=6, luz=.05, brilla=True); c.p(ESPU, T([(10, y), (-L_ * .72, y)], 2.6, .8), tono=3, linea=False, brilla=True)
    c.p(AGU, B((17, -26), (23, 0), (17, 26), (8, 22), (12, 0), (8, -22)), R=5, luz=.12, brilla=True)
@poder(140, 190, n=8, fps=17, una=True, r=45)
def ola_rompiente(c, k):  # géiser
    e = min(1, .4 + k * 1.3); g = crece(k, .26); w = 7 * (1 - k) + 1; c.p(ESPU, [E(0, 6, 46 * e, 20 * e), ('-', E(0, 6, 46 * e - w * 1.6, 20 * e - w))], R=4, tono=3, linea=False, brilla=True)
    if g > .05:
        h = 104 * g; z = .7 + .3 * g
        for R, m in ((MAR, 1), (AGU, .62)): c.p(R, B((-16 * z * m, 10), (-10 * z * m, -h * .45), (-18 * z * m, -h * .86 * (.8 + .2 * m)), (0, -h * (.76 + .24 * m)), (18 * z * m, -h * .86 * (.8 + .2 * m)), (10 * z * m, -h * .45), (16 * z * m, 10)), R=11 * m, luz=.05 + .12 * (1 - m), linea=m == 1, brilla=True)
        c.p(ESPU, [E((i - 2.5) * 8 * z, -h * (.93 + .08 * az(i, 2)), 7.6 * z * (.8 + .5 * az(i)), 7 * z) for i in range(6)], R=7, luz=.12, brilla=True); c.p(ESPU, [E((i - 2) * 11, 7 + 3 * az(i), 8 * g, 5.4 * g) for i in range(5)], R=5, luz=.1, brilla=True)
    salpicadura(c, k, 50, AGU, 11, 3, 5, 1.3)


# ═══ Burbujas ═══
@poder(48, 48, n=8, fps=9)
def burbujas_2(c, t):  # con dos satélites
    k = onda(t) * .8; pompa(c, 0, 0, 10.6 + k, giro=.3 * onda(t))
    for i in range(3): a = TAU * (t + i / 3); pompa(c, 15.4 * cos(a), 12 * sin(a), 3.8 - i * .5)
@poder(64, 60, n=8, fps=10)
def burbujas_3(c, t):  # con un pez adentro
    k = onda(t); pompa(c, 0, 0, 16 + k * .7, AGU, 110, .3 * k); y = 1.4 * onda(t, .2)
    c.p(FUE, P((-6, y), (-12.4, y - 5.4 + 2 * k), (-10.4, y + .4), (-12, y + 5.4 + 2 * k)), R=3, luz=.05); c.p(FUE, B((9.4, y), (3, y - 6), (-6, y - 2.6), (-7, y), (-6, y + 2.6), (3, y + 6)), R=5, luz=.08); c.p(FUE, P((2, y - 5), (-2, y - 9), (-4, y - 4)), R=2)
    c.p(DIENTE, E(4.6, y - 1.4, 2.1), tono=4, linea=False); c.p(INK, E(5.2, y - 1.3, 1.1), tono=0, linea=False); c.p(VIDRIO, E(-6.4, -8, 4.6, 2.6, -.7), tono=4, linea=False, brilla=True)
    for i in range(4): a = TAU * (t + i / 4); pompa(c, 22 * cos(a), 18 * sin(a), 4.2 - i * .6)
@poder(108, 108, n=6, fps=20, una=True, r=40)
def burbujas_revienta(c, k):
    aro(c, k, 42, AGU, 6, 3); petalos(c, k, 44, AGU, 9, .3, .8, .2, 'gota')
    for i in range(6): a = TAU * i / 6 + .5; d = 14 + 26 * k; z = 5.4 * (1 - k) + 1; pompa(c, cos(a) * d, sin(a) * d - 14 * k, z)
@poder(64, 64, n=8, fps=9)
def burbujas_atrapa(c, t):  # la burbuja que encierra: casi transparente
    k = onda(t); r = 22 + k; c.p(VIDRIO, E(0, 0, r - 1.6, 22 - k - 1.6), linea=False, tono=2, alfa=62); c.p(VIDRIO, [E(0, 0, r, 22 - k), ('-', E(0, 0, r - 2.4, 22 - k - 2.4))], R=4, luz=.1, brilla=True)
    c.p(AGU, E(-9, -11, 6, 3.4, -.7), tono=4, linea=False, brilla=True); c.p(AGU, T([pol(17, u) for u in np.linspace(.3 + .3 * k, 1.3 + .3 * k, 8)], 1.4, 1.4), tono=4, linea=False, brilla=True); c.p(AGU, E(-14, -2, 1.8), tono=4, linea=False, brilla=True)
@poder(84, 84, n=5, fps=22, una=True, r=24)
def burbujas_atrapa_golpe(c, k): aro(c, k, 30, VIDRIO, 4, 4); petalos(c, k, 32, AGU, 8, .3, .8, 0, 'gota')
@poder(64, 60, n=6, fps=22, una=True)
def imp_agua(c, k):
    for i in range(7): a = -1.35 + 2.7 * i / 6; d = 5 + 17 * k * (.7 + .5 * az(i)); gota(c, cos(a) * d - 4, sin(a) * d, 4.4 * (1.08 - k) * (.7 + .5 * az(i, 2)), AGU, a)
    if k < .7: r = 9 + 12 * k; c.p(ESPU, T([pol(r, a, (-4, 0)) for a in np.linspace(-1.5, 1.5, 11)], 2.6 * (1 - k), 2.6 * (1 - k)), tono=4, linea=False, brilla=True)


# ═══ Fragmento de hielo ═══
@poder(92, 52, n=6, fps=12)
def fragmento_hielo_2(c, t):  # tres puntas y copos en la estela
    for i in range(3): u = (t + i / 3) % 1; copo(c, -17 - u * 19, (i - 1) * 8, 4.4 * (1 - u * .5), HIELO, u * 2, 1.2)
    for l in (-1, 1): gema(c, -7, l * 7, 3.6, 12, ESCAR, pi / 2 - l * .34, True)
    gema(c, 4, 0, 6.6, 20, HIELO, pi / 2, True); chispa(c, 16 - 20 * t, -2, 4.4, HIELO)
@poder(128, 72, n=8, fps=12)
def fragmento_hielo_3(c, t):  # lanza de cristal con alas
    for l in (-1, 1): c.p(ESCAR, T([(-50 + i * 8, l * (7 + 5 * onda(-t, i * .15))) for i in range(7)], .6, 4), R=4, luz=.1, brilla=True)
    for i in range(3): u = (t + i / 3) % 1; copo(c, -20 - u * 24, (i - 1) * 10, 5 * (1 - u * .4), HIELO, u * 2, 1.4)
    for l in (-1, 1): gema(c, -9, l * 12, 4.6, 19, ESCAR, pi / 2 - l * .46, True); gema(c, 4, l * 7, 3.4, 13, HIELO, pi / 2 - l * .2, True)
    gema(c, 15, 0, 8.4, 28, HIELO, pi / 2, True); chispa(c, 34 - 44 * t, -3, 6, HIELO)
@poder(40, 28, n=4)
def fragmento_hielo_esquirlas(c, t): gema(c, 2, 0, 3.6, 10, HIELO, pi / 2, True); [c.d(-8 - 8 * ((t + i / 2) % 1), -2 + i * 4, HIELO[4], 2, 1, True) for i in range(2)]
@poder(136, 136, n=8, fps=17, una=True, r=46)
def fragmento_hielo_escarcha(c, k):  # un copo enorme que se abre y se astilla
    e = min(1, .4 + k * 2); aro(c, k, 52, ESCAR, 6, 3); petalos(c, k, 56, HIELO, 12, .24, .85, .26, 'cristal')
    if k < .75: copo(c, 0, 0, 46 * e, HIELO, .2 * k, 4 * (1 - k) + 1); c.p(HIELO, E(0, 0, 10 * (1 - k) + 1), tono=4, linea=False, brilla=True)


# ═══ Nova helada ═══
@poder(76, 72, n=4, forma='radial', paso=38)
def nova_helada_2(c, t):
    for y, l, a, R in ((-18, 15, -.36, ESCAR), (18, 15, .38, ESCAR), (-9, 21, -.18, HIELO), (9, 22, .2, HIELO), (0, 30, 0, HIELO)): gema(c, l - 22, y, 5.6, l, R, pi / 2 + a, True)
    chispa(c, 18 - 10 * t, 0, 5, HIELO)
@poder(108, 100, n=6, fps=14, forma='radial', paso=52)
def nova_helada_3(c, t):  # murallas de cristal con un copo en la punta
    for y, l, a, R in ((-27, 20, -.42, ESCAR), (27, 20, .44, ESCAR), (-15, 30, -.22, ESCAR), (15, 31, .24, ESCAR), (-7, 34, -.08, HIELO), (8, 35, .1, HIELO), (0, 43, 0, HIELO)): gema(c, l - 34, y, 7, l, R, pi / 2 + a, True)
    copo(c, 28, 0, 13 + onda(t), HIELO, TAU / 6 * t, 2); [chispa(c, 6 + 12 * az(i), -24 + i * 16, 4 * abs(onda(t, i * .3)) + 1, HIELO) for i in range(4)]
@poder(60, 68, n=6, fps=8, forma='pie', paso=32)
def nova_helada_picos(c, t):  # picos clavados en el piso
    c.p(HIELO, [E(x, 16 + abs(x) * .08, 9, 5) for x in (-15, -5, 6, 15)], R=5, luz=.05, tex=.15)
    for x, w, h, a in ((-13, 5, 15, -.34), (13, 5, 16, .32), (-6, 5, 20, -.12), (6, 5.4, 22, .14)): gema(c, x, 14 - h, w, h, ESCAR if abs(x) > 10 else HIELO, a, True)
    chispa(c, -6 + 12 * az(int(t * 6)), -4 - 14 * az(int(t * 6), 2), 5, HIELO)
@poder(176, 176, n=8, fps=18, una=True, r=60)
def nova_helada_quiebra(c, k):  # se rompe como un vidrio
    aro(c, k, 66, HIELO, 7, 4); petalos(c, k, 74, HIELO, 11, .3, .8, 0, 'cristal'); petalos(c, k, 56, ESCAR, 8, .34, .8, .4, 'cristal'); cascotes(c, 66, k, HIELO, 14, 5, 8, .5, True)
    if k < .4: c.p(HIELO, E(0, 0, 26 * (1 - k * 2)), R=16, luz=.3, brilla=True)


# ═══ Carámbanos ═══
@poder(60, 116, n=4, fps=8, cae=1, recto=1)
def carambanos_2_cae(c, t):
    for x, y, w, h, R in ((-13, -24, 5, 19, ESCAR), (13, -21, 5, 18, ESCAR), (-6, -10, 6, 26, HIELO), (7, -12, 6, 25, HIELO), (0, 0, 9, 42, HIELO)): gema(c, x, y, w, h, R, pi, True)
    chispa(c, -2, -26 + 50 * t, 6, HIELO)
@poder(84, 150, n=6, fps=10, cae=1, recto=1)
def carambanos_3_cae(c, t):  # colmillo de glaciar envuelto en nieve
    for x, y, w, h, R in ((-22, -34, 6, 24, ESCAR), (22, -30, 6, 23, ESCAR), (-13, -20, 8, 36, ESCAR), (14, -22, 8, 35, ESCAR), (-5, -4, 8, 44, HIELO), (0, 2, 12, 56, HIELO)): gema(c, x, y, w, h, R, pi, True)
    for i in range(5): u = (t + i / 5) % 1; copo(c, (az(i) - .5) * 56, 20 - 76 * u, 6 * (1 - u * .4), HIELO, u * 2, 1.3)
    chispa(c, -3, -34 + 66 * t, 8, HIELO)
@poder(180, 156, n=8, fps=15, una=True)
def carambanos_2_golpe(c, k):
    g = crece(k, .15); aro(c, k, 62, HIELO, 6, 4, .75)
    if g > .06: [gema(c, x, y - h * g * .7, w, h * g, R, i, True) for x, y, w, h, i, R in ((-36, 8, 7, 24, -.8, ESCAR), (36, 9, 7, 24, .8, ESCAR), (-24, 6, 8, 32, -.5, HIELO), (24, 7, 8, 32, .5, HIELO), (-12, 12, 9, 38, -.22, HIELO), (13, 13, 9, 36, .24, HIELO), (0, 8, 11, 44, 0, HIELO))]
    cascotes(c, 58, k, HIELO, 12, 4, 6, brilla=True); k > .4 and copo(c, 0, -14 - k * 26, 24 * k + 4, HIELO, k, 1.8)
@poder(230, 210, n=9, fps=16, una=True)
def carambanos_3_golpe(c, k):  # nace un glaciar
    g = crece(k, .14); aro(c, k, 80, ESCAR, 9, 3, .75); k > .15 and aro(c, (k - .15) / .85, 62, HIELO, 6, 4, .75)
    if g > .06: [gema(c, x, y - h * g * .7, w, h * g, R, i, True) for x, y, w, h, i, R in ((-50, 8, 9, 28, -.9, ESCAR), (50, 9, 9, 28, .9, ESCAR), (-35, 2, 10, 42, -.56, ESCAR), (35, 3, 10, 42, .56, ESCAR), (-18, 8, 11, 54, -.26, HIELO), (19, 9, 11, 52, .28, HIELO), (0, 2, 14, 66, 0, HIELO), (-10, 18, 8, 28, -.12, HIELO), (12, 19, 8, 26, .16, HIELO))]
    cascotes(c, 74, k, HIELO, 15, 4, 7, brilla=True); [copo(c, (i - 1) * 40 * (1 + k * .5), -30 - k * 44 + abs(i - 1) * 24, 13 * min(1, k * 2) + 2, HIELO, k + i, 1.8) for i in range(3) if .25 < k < .95]
@poder(40, 24, n=4)
def carambanos_astillas(c, t): c.p(ESCAR, P((16, 0), (-2, -3.6), (-14, 0), (-2, 3.6)), R=3, luz=.05, brilla=True); c.p(HIELO, P((15, -.4), (-2, -2.6), (-10, -.4)), tono=3, linea=False, brilla=True); c.d(-15 - 3 * t, 0, HIELO[4], 2, 1, True)
@poder(130, 122, n=6, fps=6, r=50)
def carambanos_hielo(c, t, r=50):  # charco congelado con rajaduras
    Q = R5('3a6aa0 6ea8d4 a4d8f0 d8f6ff ffffff'); suelo(c, r * 1.03, R5('1f3f78 3a6aa8 5c98cc 86c0e4 b4e0f4'), 20, 6, .12, 235); c.p(Q, B(*[pol(r * (.84 + .12 * (az(i, 3) - .5)), TAU * i / 18) * V(1, .96) for i in range(18)], n=3), R=16, luz=-.06, linea=False, alfa=225)
    for i in range(5): a = TAU * i / 5 + .5; q = [pol(4, a), pol(18, a + .2), pol(30, a - .1), pol(43, a + .12)]; c.l(Q, q, 1.6, 4, dentro=Q); c.l(Q, [q[2], pol(38, a + .5)], 1.2, 4, dentro=Q)
    u = t * 1.5 - .25; [c.p(Q, C((-40 + 90 * u + d, -34), (-64 + 90 * u + d, 34), w), tono=4, linea=False, dentro=Q) for d, w in ((0, 4), (10, 1.6))]
    [chispa(c, *pol(r * .7 * az(i, 5) + 6, i * 2.1), 5.4 * abs(onda(t, i * .29)) + .5, HIELO) for i in range(4)]; gema(c, -34, 16, 4, 9, HIELO, -.3, True); gema(c, 32, -14, 4, 10, HIELO, .24, True); gema(c, 37, -9, 3, 6, HIELO, .5, True)
@poder(64, 60, n=6, fps=22, una=True)
def imp_hielo(c, k):
    for i in range(7): a = -1.3 + 2.6 * i / 6; d = 6 + 15 * k * (.7 + .5 * az(i)); z = (1.08 - k) * (.75 + .4 * az(i, 2)); gema(c, cos(a) * d - 4, sin(a) * d, 3 * z, 9 * z, HIELO, a + pi / 2, True)
    k < .6 and copo(c, -2, 0, 14 * (1 - k * .5), HIELO, k, 2.4 * (1 - k))


# ═══ Drenaje ═══
def corazon(c, e, t, R=SAN, dy=-2, goteo=True):
    f = e * (1 + .13 * max(0, onda(t)) + .07 * max(0, onda(t, .3))); q = lambda x, y: (x * f, y * f + dy)
    c.p(R, B(q(0, 14), q(-13, 1), q(-13, -9), q(-6, -13), q(0, -7), q(6, -13), q(13, -9), q(13, 1)), R=9 * e, luz=.08, brilla=True); c.p(R, E(*q(-6, -7), 3 * e, 2 * e, -.6), tono=4, linea=False, brilla=True); c.l(R, [q(-8, 2), q(-3, -1), q(0, 5), q(4, -2), q(9, 1)], 1.4 * e, 1, dentro=R)
    if goteo: c.p(R, E(0, 15 * e + dy + 2 + t * 9, 2.8 - t * 1.7), tono=2)
    return q
@poder(68, 76, n=8, fps=11, forma='pie', paso=40)
def drenaje_2(c, t):  # corazón envuelto en espinas
    for l in (-1, 1):
        L_ = [(l * (3 + 19 * sin(u * pi)), 22 - 44 * u) for u in np.linspace(0, .92, 9)]; c.p(CORAL, T(L_, 3, 1.2), R=2.4, luz=-.05)
        for i in (2, 4, 6): x, y = L_[i]; c.p(CORAL, P((x, y - 3), (x + l * 7, y - 4), (x, y + 2.6)), R=2, luz=.1)
    corazon(c, 1.15, t)
@poder(92, 104, n=8, fps=12, forma='pie', paso=50)
def drenaje_3(c, t):  # corazón coronado sobre un surtidor de sangre
    c.p(CORAL, E(0, 36, 25 + onda(t), 8), R=6, luz=.05); c.p(SAN, E(0, 35, 17 + 2 * onda(t, .3), 4.6), R=4, linea=False, brilla=True)
    for x, f in ((-9, .2), (0, 0), (9, .55)): u = (t + f) % 1; gota(c, x, 12 + 22 * u, 3.8 - 1.2 * u, SAN, pi / 2)
    for l in (-1, 1): c.p(CORAL, P((l * 9, -10), (l * 33, -26 + 3 * onda(t)), (l * 27, -13 + 2 * onda(t)), (l * 35, -8 + 3 * onda(t, .1)), (l * 25, -3), (l * 28, 7), (l * 11, 4)), R=6, luz=.08)
    corazon(c, 1.45, t, dy=-4, goteo=False); y = -27 - 2 * max(0, onda(t)); c.p(ORO, P((-10, y + 7), (-13, y - 6), (-5.6, y), (0, y - 9), (5.6, y), (13, y - 6), (10, y + 7)), R=4, luz=.1); [c.p(ROJO, E(x, y + 3, 1.7), tono=3, linea=False, brilla=True) for x in (-5, 0, 5)]
@poder(72, 88, n=6, fps=14, forma='radial', paso=42)
def drenaje_latido(c, t):  # ola de sangre con la línea del latido encima
    cresta(c, 52, 17, SAN, t, rulo=.8); q = [(-2, -27), (-1, -14), (-3, -9), (17 + 3 * onda(t), -4), (-13, 2), (9, 7), (-1, 12), (-2, 27)]; c.p(CORAL, T(q, 4.4, 4.4), R=2, tono=1, linea=False); c.p(SAN, T(q, 2, 2), tono=4, linea=False, brilla=True)
@poder(48, 32, n=4)
def drenaje_festin(c, t): gota(c, 4, 0, 7.4 + .5 * onda(t), SAN, 0, l=2.3); [c.p(SAN, E(-15 - 6 * ((t + i / 2) % 1), -3 + i * 6, 1.7), tono=3, brilla=True) for i in range(2)]


# ═══ Espinas de sangre ═══
@poder(76, 44, n=4)
def espinas_sangre_2(c, t):
    for i in range(4): u = (t + i / 4) % 1; c.p(SAN, E(-18 - u * 13, (i - 1.5) * 3, 2.2 * (1 - u) + .5), tono=2)
    for x, l_ in ((-10, 12), (-1, 9)):
        for l in (-1, 1): c.p(CORAL, P((x + 5, l * 3), (x - 6, l * l_), (x - 4, l * 3)), R=3, luz=.1)
    c.p(SAN, B((25, 0), (8, -5.4), (-11, -4.4), (-17, -7), (-13, 0), (-17, 7), (-11, 4.4), (8, 5.4)), R=5, luz=.06); c.p(SAN, B((21, -.8), (4, -3.2), (-8, -2.4), (4, -.8)), tono=4, linea=False, brilla=True)
@poder(108, 64, n=6, fps=14)
def espinas_sangre_3(c, t):  # arpón negro que chorrea
    for l in (-1, 0, 1): c.p(SAN, T([(-44 + i * 6, l * 6 + 4 * onda(-t, i * .16 + l * .3)) for i in range(6)], .6, 3.4), R=3, luz=.05)
    for x, l_ in ((-16, 19), (-3, 15), (9, 10)):
        for l in (-1, 1): c.p(CORAL, B((x + 9, l * 3), (x + 1, l * l_ * .7), (x - 9, l * l_), (x - 5, l * 4)), R=4, luz=.1)
    c.p(CORAL, B((38, 0), (14, -7), (-14, -5), (-20, 0), (-14, 5), (14, 7)), R=6, luz=.05); c.p(SAN, B((34, 0), (12, -3.4), (-12, -2), (-12, 2), (12, 3.4)), R=3, luz=.3, linea=False, brilla=True); chispa(c, 24 - 30 * t, 0, 5, SAN)
@poder(56, 56, n=6, fps=12)
def espinas_sangre_clavadas(c, t):  # tres espinas clavadas que laten
    for i, a in enumerate((-2.5, -1.2, .5)): u = lambda x, y: rot((x + 1.2 * onda(t, i * .3), y), a); c.p(CORAL, P(u(1, 0), u(17, -4), u(24, 0), u(17, 4)), R=3, luz=.1); c.p(SAN, P(u(3, 0), u(16, -1.6), u(21, 0), u(16, 1.6)), tono=3 if onda(t) > 0 else 4, linea=False, brilla=True)
@poder(112, 112, n=7, fps=20, una=True, r=40)
def espinas_sangre_clavadas_golpe(c, k): petalos(c, k, 48, SAN, 11, .26, 1, 0, 'espina'); petalos(c, k, 34, CORAL, 8, .34, 1, .3, 'espina'); salpicadura(c, k, 40, SAN, 9, 6, 4.4, .5)


# ═══ Sanguijuelas ═══
def bicho(c, p, an, l, g, t, i=0, R=None):
    q = [V(*p) + rot(((j - 3) * l, l * sin(TAU * t + j * 1.1 + i)), an) for j in range(7)]; c.p(R or rampa('8a1c34'), T(q, g * .4, g), R=g * .75, tex=.12); c.p(SAN, T(q[1:-1], g * .16, g * .3), tono=3, linea=False); c.p(INK, E(*q[-1], g * .5)); c.p(DIENTE, [E(*q[-1], g * .46), ('-', E(*q[-1], g * .27))], tono=3, linea=False)
def enjambre(c, t, n, r, l=4.4, g=5.4, sem=0):
    for i in sorted(range(n), key=lambda i: sin(TAU * (t + i / n))): a = TAU * (i / n * 2 + t) + (i % 3); d = r * (.28 + .52 * az(i, 2 + sem)); bicho(c, (d * cos(a) * 1.1, d * sin(a) * .9), a + pi / 2, l, g, t, i)
@poder(160, 150, n=8, fps=12)
def sanguijuelas_2(c, t, r=50):
    for i in range(9): u = (t + i / 9) % 1; gota(c, *pol(20 + 40 * u, i * 2.4), 3 * (1 - u) + .8, SAN, i * 2.4)
    enjambre(c, t, 12, 54, 4.8, 6.2, 1)
@poder(190, 176, n=8, fps=12)
def sanguijuelas_3(c, t, r=50):  # la reina y su enjambre
    enjambre(c, t, 9, 78, 4.6, 6, 3); y = 4 * onda(t); q = [(-34 + j * 9, 12 * sin(TAU * t + j * .8) * (1 - j / 12) + y) for j in range(8)]; R = R5('2a0410 6a1024 a4243c d8586a ffb8b0')
    c.p(R, T(q, 6, 17), R=13, tex=.14, luz=.05); [c.p(R, T([V(*q[j]) + V(-1, -7 - j), V(*q[j]) + V(1, 7 + j)], 1.2, 1.2), tono=0, linea=False, dentro=R) for j in range(1, 8)]
    x, y = q[-1]; c.p(INK, E(x + 9, y, 12, 13), tono=0); c.p(ROJO, E(x + 10, y, 7.4, 8), R=6, luz=-.15, linea=False, brilla=True)
    for i in range(10): a = TAU * i / 10 + .6 * t * TAU / 10; p1 = V(x + 9 + 12 * cos(a), y + 13 * sin(a)); c.p(DIENTE, P(V(x + 9 + 12 * cos(a - .24), y + 13 * sin(a - .24)), V(x + 9 + 6 * cos(a), y + 6.4 * sin(a)), V(x + 9 + 12 * cos(a + .24), y + 13 * sin(a + .24))), R=2, tono=3)
    for i in range(6): u = (t + i / 6) % 1; gota(c, *pol(34 + 40 * u, i * 2.4), 3.4 * (1 - u) + .8, SAN, i * 2.4)
@poder(64, 60, n=6, fps=22, una=True)
def imp_sangre(c, k):
    for i in range(8): a = -1.5 + 3 * i / 7; d = 6 + 18 * k * (.6 + .6 * az(i)); gota(c, cos(a) * d - 5, sin(a) * d, 4 * (1.08 - k) * (.6 + .6 * az(i, 2)), SAN, a, l=2.6)
    if k < .6: c.p(SAN, B(*[pol((5 + 7 * az(i, 9)) * (1.1 - k), TAU * i / 11, (-3, 0)) for i in range(11)]), R=5, luz=.1, brilla=True)
