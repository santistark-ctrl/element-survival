"""Aspectos (_2 y _3), características e impactos de Oscuridad y Vacío. Mismas reglas que niveles.py."""
from niveles import *
from niveles_aire import cinta
from niveles_luz import rep, aureola

SOMB = R5('0c0620 281650 4a3488 7c5fc4 bea8f2'); NOCHE = R5('080414 1a1036 34245f 5a459c 947cd6'); FILO = R5('2a2448 625894 a096d0 d6ceff ffffff')
CARM = R5('2a0420 6e0c3c bc2260 f05a8e ffb4ca'); NEON = R5('2a0440 7a10a0 cc2ce4 ff80ff ffd8ff'); VACIO = R5('06061e 1a1e70 3850d0 78a4ff cfe2ff'); GLIFO = R5('2c0c54 5c20a8 9848ec cc90ff f0dcff')


def tentaculo(c, p, g, R=SOMB, punta_=1.4, lado_=1, V_=GLIFO, puas=False):
    """Tentáculo que pasa por los puntos p, con ventosas (y púas) del lado `lado_`."""
    c.p(R, T(p, g, punta_), R=g * .8, tex=.1, luz=.02); n = len(p)
    for j in range(1, n - 1):
        w = g + (punta_ - g) * j / (n - 1); d = math.atan2(*(V(*p[j + 1]) - V(*p[j - 1]))[::-1]); q = V(*p[j]) + rot((0, lado_ * w * .45), d); w > 2 and c.p(V_, E(*q, w * .34, w * .28, d), tono=3, linea=False, brilla=True)
        if puas and w > 2: c.p(HUESO, P(V(*p[j]) + rot((-w * .4, -lado_ * w * .8), d), V(*p[j]) + rot((w * .1, -lado_ * w * 1.75), d), V(*p[j]) + rot((w * .5, -lado_ * w * .8), d)), R=2, luz=.05)
def humito(c, t, x0, x1, n=4, R=NOCHE, g=4., amp=4., sem=0):
    """Estela de sombra que se deshace hacia atrás."""
    for i in range(n): u = (t + i / n) % 1; c.p(R, E(x0 + (x1 - x0) * u, (az(i, sem) - .5) * amp * 2 * (.4 + u), g * (1 - u) + .8), tono=1 + i % 2, linea=False, alfa=215)
def charco_(c, r, t, R, borde, ap=.62, n=18, sem=3):
    """Agujero oscuro en el piso con el borde encendido."""
    q = [pol(r * (.9 + .12 * (az(i, sem) - .5) * 2 + .03 * onda(t, az(i, 7))), TAU * i / n) * V(1, ap) for i in range(n)]; c.p(borde, B(*q, n=3), linea=False, tono=2, brilla=True); c.p(R, B(*[a * .88 for a in q], n=3), linea=False, tono=0); c.p(R, B(*[a * .6 for a in q], n=3), linea=False, tono=1)
def circulo(c, r, R, g, tono=2, ap=1., brilla=True): c.p(R, [E(0, 0, r, r * ap), ('-', E(0, 0, r - g, (r - g) * ap))], linea=False, tono=tono, brilla=brilla)


# ═══ Dagas de sombra ═══
@poder(92, 44, n=6, fps=14, lum=.3)
def dagas_sombra_2(c, t, s=6):  # kris de hoja ondulada
    humito(c, t, -16, -42, 5, NOCHE, 5, 5); q = [(-4 + i * 4.2, 3 * sin(i * 1.15)) for i in range(9)]
    c.p(FILO, P(*[(x, y - 5.4 * (1 - i / 9.4)) for i, (x, y) in enumerate(q)], (35, .6), *[(x, y + 5.4 * (1 - i / 9.4)) for i, (x, y) in list(enumerate(q))[::-1]]), R=5, luz=-.02); c.l(GLIFO, [(-2, 0)] + q[1:8], 1.5, 3, brilla=True)
    c.p(SOMB, B((-4, -11), (-1, -4), (-1, 4), (-4, 11), (-8, 5), (-7, 0), (-8, -5)), R=3, luz=.05); c.p(NOCHE, C((-7, 0), (-18, 0), 2.7), R=2.4, luz=.1); c.p(CARM, E(-4, 0, 2.6), R=2.4, luz=.15, brilla=True)
@poder(120, 60, n=6, fps=14, lum=.3)
def dagas_sombra_3(c, t, s=6):  # hoja doble con una calavera que arde
    for l, y in ((0, 0), (.3, -7), (.6, 7)): llama(c, -10, y, 7, 38 + 6 * onda(t, l), t + l, GLIFO, -pi / 2 + y * .012, False)
    for l in (-1, 1): c.p(FILO, P((2, l * 3), (14, l * 12), (30, l * 13), (50, l * 5.4), (32, l * 7), (18, l * 5)), R=5, luz=-.02); c.l(CARM, [(12, l * 9), (28, l * 10), (42, l * 6.6)], 1.3, 3, brilla=True)
    c.p(FILO, P((4, -4), (22, -4), (38, 0), (22, 4), (4, 4)), R=4, luz=-.06); craneo(c, -1, -1, 10, HUESO, CARM, .4 + .4 * onda(t))
@poder(72, 88, n=8, fps=15, una=True)
def dagas_sombra_doble(c, k):  # tu sombra, que aparece, tira y se deshace
    e = min(1, k * 3.4); f = max(0, (k - .55) / .45); al = int(235 * e * (1 - f * .75)); y = 4 - 3 * e
    c.p(INK, E(0, 25, 13 * e, 4.4 * e), linea=False, tono=0, alfa=int(al * .6))
    for i in range(5): u = min(1, f * 1.2 + .001); c.p(NOCHE, E((i - 2) * 6 + 5 * sin(i * 2 + f * 4), 14 - 34 * f * az(i, 3) - i * 3, 5 * (1 - u) + .6), linea=False, tono=1 + i % 2, alfa=al)
    if f < .9:
        for l in (-1, 1): m = V(l * (19 + 6 * e), y - 2 - 9 * sin(pi * min(1, k * 2))); c.p(NOCHE, T([(l * 7, y - 6), (l * 14, y - 3), m], 4.6, 2.6), R=4, alfa=al); c.p(FILO, P(m + V(-1.6, 0), m + V(l * 8, -9), m + V(1.6, 1)), R=2, luz=.05, brilla=True)
        c.p(NOCHE, B((0, y - 27), (9, y - 23), (11, y - 12), (13, y + 6), (15, y + 21 - 6 * f), (6, y + 17), (0, y + 23 - 6 * f), (-6, y + 17), (-15, y + 21 - 6 * f), (-13, y + 6), (-11, y - 12), (-9, y - 23)), R=11, luz=.02, alfa=al); c.p(NOCHE, B((0, y - 22), (6, y - 18), (6, y - 10), (0, y - 7), (-6, y - 10), (-6, y - 18)), linea=False, tono=0, alfa=al)
        for l in (-1, 1): c.p(CARM, P((l * 1.2, y - 13.4), (l * 5, y - 16), (l * 4.4, y - 12.4)), linea=False, tono=3, brilla=True)


# ═══ Abismo ═══
@poder(76, 92, n=8, fps=9, forma='pie', paso=40)
def abismo_2(c, t):  # dos tentáculos trenzados con púas de hueso
    c.p(INK, E(0, 24, 19, 7), linea=False, tono=0)
    for s, f in ((-1, .5), (1, 0)): tentaculo(c, [(s * 7 + 7 * sin(TAU * (t + f) - j * .75) * (j / 7) * 1.3 - s * j * .9, 24 - j * 7) for j in range(9)], 7.4, SOMB if s > 0 else NOCHE, 1.4, s, GLIFO, s > 0)
@poder(92, 108, n=8, fps=9, forma='pie', paso=48)
def abismo_3(c, t):  # gusano del abismo: boca redonda llena de dientes
    c.p(INK, E(0, 32, 21, 8), linea=False, tono=0); q = [(9 * sin(TAU * t - j * .62) * (j / 7) ** 1.3, 32 - j * 7.6) for j in range(8)]
    for l in (-1, 1): tentaculo(c, [(l * (15 + 3 * sin(TAU * t + j + l)), 32 - j * 6) for j in range(5)], 4.4, NOCHE, 1, l)
    c.p(SOMB, T(q, 11, 9), R=9, tex=.12)
    for j in range(1, 7): x, y = q[j]; c.l(SOMB, [(x - 8, y + 1), (x, y + 4), (x + 8, y + 1)], 1.6, 0, dentro=SOMB)
    m = V(*q[-1]) + V(0, -4); b = .8 + .2 * onda(t * 2); c.p(SOMB, E(*m, 18, 16), R=12, luz=.06); c.p(CARM, E(*m, 14 * b + 1, 12 * b + 1), R=9, luz=-.05); c.p(INK, E(*m, 9 * b, 8 * b), linea=False, tono=0)
    for i in range(11): a = TAU * i / 11 + .2 * onda(t); p = lambda d, w: m + V(cos(a + w) * d, sin(a + w) * d * .88); c.p(HUESO, P(p(15 * b, -.2), p(6.4 * b, 0), p(15 * b, .2)), R=2, luz=.1)
    for l in (-1, 1): c.p(AMBAR, E(m[0] + l * 15, m[1] - 9, 2.4), tono=3, brilla=True)
@poder(104, 72, n=6, fps=12, r=36)
def abismo_tentaculos(c, t, r=36): charco_(c, r, t, NOCHE, GLIFO); [c.p(GLIFO, E(*(pol(r * .5 * az(i, 2), i * 2.2) * V(1, .6) + V(0, -7 * ((t + i / 4) % 1))), 1.8 * (1 - (t + i / 4) % 1) + .4), linea=False, tono=3, brilla=True) for i in range(4)]
@poder(120, 132, n=8, fps=18, una=True, r=36)
def abismo_tentaculos_golpe(c, k, r=36):  # salen de golpe y se enroscan
    c.oy = MARGEN + 82; g = crece(k, .28); charco_(c, r * min(1, g * 1.6 + .05), k, NOCHE, GLIFO)
    for i, (x, y, h, s) in enumerate(((-20, -7, 50, 1), (19, -8, 54, -1), (0, -10, 66, 1), (-11, 9, 44, -1), (13, 10, 46, 1))):
        if g > .08: tentaculo(c, [(x + s * (13 * sin(j * .42 + k * 2) * (j / 7) + 9 * max(0, k - .3) * (j / 7) ** 2 * 2), y - h * g * (j / 7) * (1 - .25 * (j / 7) * max(0, k - .3) * 2)) for j in range(8)], 6.4 * min(1, g + .3), SOMB if i % 2 else NOCHE, 1.2, s, GLIFO, i == 2)
    k < .5 and cascotes(c, 44, k * 1.6, NOCHE, 7, 3, 3.4)
@poder(120, 112, n=7, fps=17, una=True, r=34)
def abismo_devora(c, k, r=34):  # las fauces se cierran
    a = max(0, 1 - k / .42) ** 1.4; f = 1 if k < .7 else (1 - k) / .3; al = int(245 * f); d = 25 * a
    c.p(INK, E(0, 0, 32, 10 + d), linea=False, tono=0, alfa=int(al * .85))
    for l in (-1, 1):
        y = l * (d + 4); c.p(NOCHE, B((-35, y * .55), (-27, y + l * 13), (0, y + l * 21), (27, y + l * 13), (35, y * .55), (18, y + l * 1), (0, y + l * 3), (-18, y + l * 1)), R=10, luz=.05, alfa=al)
        for i in range(7): x = (i - 3) * 8.4 + (4.2 if l > 0 else 0) - 2; h = 13 - abs(i - 3) * 1.4; c.p(HUESO, P((x - 4, y + l * 2.4), (x + 4, y + l * 2.4), (x, y - l * h)), R=2.6, luz=.06, alfa=al)
    for l in (-1, 1): c.p(CARM, P((l * 9, -d - 15), (l * 19, -d - 20), (l * 17, -d - 13)), linea=False, tono=3, brilla=True, alfa=al)
    if .36 < k < .8: cascotes(c, 46, (k - .36) / .44, GLIFO, 9, 5, 3)


# ═══ Maldición ═══
def cuernos(c, x, y, r, R=NOCHE):
    for l in (-1, 1): c.p(R, T(curva((x + l * r * .62, y - r * .55), (x + l * r * 1.55, y - r * .7), (x + l * r * 1.4, y - r * 1.75)), r * .26, r * .05), R=r * .24, luz=.1)
@poder(180, 220, n=8, una=True)
def maldicion_2_golpe(c, k):  # tres calaveras que giran alrededor de una llama
    c.oy = MARGEN + 146; g = crece(k); runas(c, 60 * min(1, .5 + k * 2) * (1 if k < .7 else 1.3 - k * .4), k * 2, GLIFO, 10)
    if g > .1:
        for i in range(7): a = TAU * i / 7 + k; llama(c, cos(a) * 44, sin(a) * 23, 7, 30 * g, k * 3 + i * .3, SOMB, 0, False)
        L_ = sorted((sin(TAU * i / 3 + k * 4), i) for i in range(3)); y = -18 - k * 42
        for q, i in [z for z in L_ if z[0] < 0]: a = TAU * i / 3 + k * 4; craneo(c, 34 * cos(a) * g, y + 6 + q * 13, 13 * g, HUESO, GLIFO, k)
        llama(c, 0, y + 34, 18 * g, 78 * g, k * 2, GLIFO, 0, False); craneo(c, 0, y - 8, 17 * g, HUESO, CARM, k)
        for q, i in [z for z in L_ if z[0] >= 0]: a = TAU * i / 3 + k * 4; craneo(c, 34 * cos(a) * g, y + 6 + q * 13, 13 * g, HUESO, GLIFO, k)
@poder(200, 236, n=9, una=True)
def maldicion_3_golpe(c, k):  # demonio con cuernos que sale del pentagrama
    c.oy = MARGEN + 160; g = crece(k); r = 62 * min(1, .5 + k * 2) * (1 if k < .7 else 1.3 - k * .4); runas(c, r, k * 2, GLIFO, 10); S5 = [pol(r * .76, TAU * i / 5 - pi / 2 + k) * V(1, .55) for i in range(5)]
    for i in range(5): c.p(GLIFO, C(S5[i], S5[(i + 2) % 5], 1.1), linea=False, tono=2, brilla=True)
    if g > .1:
        for i in range(8): a = TAU * i / 8 + k; llama(c, cos(a) * 48, sin(a) * 25, 8, 38 * g, k * 3 + i * .3, SOMB, 0, False)
        y = -26 - k * 52; w = lambda x, d: (x * g, y + d * g); c.p(NOCHE, B(w(-22, 12), w(0, 20), w(22, 12), w(20, 34), w(11, 52), w(5 + 6 * onda(k, .2), 74), w(0, 60), w(-7 + 6 * onda(k), 82), w(-11, 52), w(-20, 34)), R=11 * g + 1, luz=.02)
        for j in range(3): [c.l(HUESO, [w(l * 1.5, 30 + j * 8), w(l * (13 - j * 2), 27 + j * 8), w(l * (15 - j * 2.6), 32 + j * 8)], 2.4 * g + .3, 3) for l in (-1, 1)]
        c.l(HUESO, [w(0, 26), w(0, 52)], 2.6 * g + .3, 2)
        for l in (-1, 1):
            m = V(l * 42 * g, y + 18 - 8 * onda(k, l * .2)); c.p(NOCHE, T([(l * 16 * g, y + 18), (l * 30 * g, y + 26), m], 8 * g, 5 * g), R=6)
            for j in range(4): d = -pi / 2 + (j - 1.5) * .45; c.p(HUESO, T([m, pol(9 * g, d, m), pol(16 * g, d + l * .25, m)], 2.4 * g, .7), R=2, luz=.1)
        cuernos(c, 0, y, 27 * g, NOCHE); craneo(c, 0, y, 27 * g, HUESO, CARM, k)
@poder(56, 40, n=4, fps=14, tramo=1)
def maldicion_contagia(c, t):  # cadena maldita, con púas
    for i in range(4):
        for x in rep(c, lado(c, i * 14 + 14 * t * 2), 14):
            if i % 2: c.p(FILO, [E(x, 0, 9.6, 6), ('-', E(x, 0, 5.4, 2.2))], R=3, luz=-.04)
            else: c.p(FILO, C((x - 7, 0), (x + 7, 0), 2.3), R=2.3, luz=-.02); [c.p(CARM, P((x - 2.4, l * 1.6), (x + 2.4, l * 1.6), (x, l * 9)), R=2, luz=.05, brilla=True) for l in (-1, 1)]
@poder(200, 200, n=8, fps=20, una=True, r=60)
def maldicion_guadana(c, k, r=60):  # guadaña espectral que da la vuelta
    a = -2.5 + 5.4 * min(1, k * 1.25) ** .8; f = 1 if k < .72 else (1 - k) / .28; al = int(255 * f); n = 16; L_ = min(3.4, .3 + 4.6 * k)
    p = [pol(r * 1.02, a - L_ * j / n) for j in range(n + 1)]; q = [pol(r * 1.02 - 25 * sin(pi * min(1, .25 + j / n * .8)) * (1 - j / n), a - L_ * j / n) for j in range(n + 1)]
    c.p(GLIFO, P(*p, *q[::-1]), R=10, luz=-.02, alfa=int(al * .8)); c.p(GLIFO, T([pol(r * 1.0, a - L_ * j / n) for j in range(n)], 2.6, .5), linea=False, tono=3, brilla=True)
    u = lambda x, y: rot((x, y), a); c.p(NOCHE, T([u(-30, 9), u(4, 4), u(38, -2), u(r * .84, -7)], 3, 2.6), R=2.6, luz=.12, alfa=al)
    c.p(FILO, B(u(r * .78, -12), u(r * .96, -8), u(r * 1.06, 10), u(r * .96, 38), u(r * .74, 56), u(r * .84, 34), u(r * .84, 12), u(r * .72, 0)), R=7, luz=.02, alfa=al); c.p(CARM, E(*u(r * .82, -6), 3.4), tono=3, brilla=True)
@poder(140, 100, n=6, fps=12, r=60)
def maldicion_guadana_marca(c, t, r=60):
    ap = .62; circulo(c, r, GLIFO, 2.6, 1, ap); circulo(c, r * .82, GLIFO, 1.6, 1, ap)
    for i in range(12): a = TAU * (i + t) / 12; c.l(GLIFO, [pol(r * .84, a) * V(1, ap), pol(r * .97, a) * V(1, ap)], 1.5, 2, brilla=True)
    for i in range(3): a = -TAU * (t + i) / 3 * 1; q = [pol(r * .6, a + u) * V(1, ap) for u in np.linspace(0, 1.5, 9)]; c.p(GLIFO, T(q, .6, 3), linea=False, tono=2, brilla=True)
@poder(64, 64, n=6, fps=22, una=True)
def imp_oscuridad(c, k):  # tres zarpazos
    for i, y in enumerate((-9, 0, 9)):
        e = min(1, k * 2.4 + .25 - i * .1); g = 3.2 * (1.05 - k); L_ = 17; q = [(-10 + 22 * u, y - 8 + 15 * u + 4 * sin(pi * u)) for u in np.linspace(max(0, k * 1.5 - .5), max(.05, e), 8)]; g > .4 and c.p(CARM if i == 1 else GLIFO, P(*[(x, b - g * sin(pi * j / 7)) for j, (x, b) in enumerate(q)], *[(x, b + g * sin(pi * j / 7)) for j, (x, b) in enumerate(q)][::-1]), R=2.4, luz=.05, brilla=True)
    for i in range(5): a = -1.3 + 2.6 * i / 4; d = 8 + 17 * k; c.p(NOCHE, E(-4 + cos(a) * d, sin(a) * d, 4 * (1.05 - k)), linea=False, tono=1 + i % 2, alfa=220)


# ═══ Agujero negro ═══
def bocado(c, r, t, R, borde, g=5., sem=0):
    """Centro negro con anillo de fotones."""
    c.p(INK, E(0, 0, r), linea=False, tono=0); c.p(borde, [E(0, 0, r + g * .5), ('-', E(0, 0, r - g * .5))], linea=False, tono=2, brilla=True); a = TAU * t; c.p(borde, T([pol(r, a + u) for u in np.linspace(0, 2.2, 14)], .6, g * .62), linea=False, tono=4, brilla=True)
@poder(300, 300, n=6, fps=10)
def agujero_negro_2(c, t, r=130):  # disco encendido de cuatro brazos
    vortice(c, r, R5('0c0428 2c1070 5628ac 8c48cc c87ae4'), t, 4, 5.2, .24, 1); c.contorno(); bocado(c, r * .27, t, INK, NEON, 7)
    for i in range(4): a = TAU * (i / 4 - t / 4); c.p(NEON, T([pol(r * (.34 + .56 * u), a + 1.5 * u) for u in np.linspace(0, 1, 12)], 3.4, .6), linea=False, tono=2, brilla=True)
    for i in range(9): u = (t + i / 9) % 1; p = pol(120 * (1 - u) + 32, i * 2.4 + u * 2.8); z = 5.4 * (1 - u) + 1; c.p(GLIFO, P(*[pol(z * (.8 + .4 * az(j, i)), j + u * 4, p) for j in range(6)]), R=3)
@poder(320, 320, n=8, fps=12)
def agujero_negro_3(c, t, r=130):  # cuásar: dos discos cruzados, polvo de estrellas y un ojo
    vortice(c, r, R5('06061c 141852 283a98 4c6cc4 88aae8'), t, 5, 6.4, .3, 2); c.contorno()
    for i in range(5): a = TAU * (i / 5 - t / 5); c.p(NEON, T([pol(r * (.36 + .6 * u), a + 1.9 * u) for u in np.linspace(0, 1, 14)], 4.4, .6), linea=False, tono=2, brilla=True)
    circulo(c, r * .52, NEON, 2.6, 1); circulo(c, r * .74, VACIO, 2, 3)
    bocado(c, r * .33, t, INK, NEON, 9)
    b = 1 + .1 * onda(t); c.p(NEON, B((-29, 0), (-12, -13 * b), (12, -13 * b), (29, 0), (12, 13 * b), (-12, 13 * b)), R=9, luz=-.04, linea=False, brilla=True); c.p(VACIO, E(5 * cos(TAU * t), 3 * sin(TAU * t), 9.4), R=7, luz=.05, linea=False); c.p(INK, E(5.6 * cos(TAU * t), 3.4 * sin(TAU * t), 2.6, 8), linea=False, tono=0)
    for i in range(14): u = (t + i / 14) % 1; p = pol(140 * (1 - u) + 40, i * 2.4 + u * 3); chispa(c, *p, 6 * (1 - u) + 1.4, VACIO if i % 2 else NEON, 4 if i % 2 else 3, u * 3)
@poder(300, 300, n=9, fps=20, una=True, r=120)
def agujero_negro_colapso(c, k, r=120):  # se cierra, y revienta
    if k < .3:
        u = k / .3; circulo(c, r * (1 - u * .8), NEON, 4 * (1 - u) + 2.6, 2); circulo(c, r * .7 * (1 - u * .8), VACIO, 3, 2); c.p(INK, E(0, 0, 34 * (1 - u * .6)), linea=False, tono=0)
        for i in range(12): a = i * TAU / 12 + u; c.p(NEON, C(pol(r * (1 - u * .75), a), pol(r * (.72 - u * .6), a + .2), 2.4, .6), linea=False, tono=3, brilla=True)
    else:
        u = (k - .3) / .7; aro(c, u, r * 1.1, NEON, 5, 2); u > .14 and aro(c, (u - .14) / .86, r * .84, VACIO, 4, 2)
        if u < .8: petalos(c, u, r * .95, NEON, 12, .22, 1.1, .1, 'espina', 2, False); petalos(c, u, r * .7, VACIO, 9, .28, 1.05, .4, 'espina', 5)
        if u < .45: z = 40 * (1 - u * 1.5); c.p(INK, E(0, 0, z), linea=False, tono=0); circulo(c, z + 4, NEON, 5, 3)
        cascotes(c, r * .9, u, NOCHE, 12, 4, 7)
@poder(72, 48, n=6, fps=18, tramo=1, ancho=22)
def agujero_negro_chorros(c, t):  # chorro de púlsar
    haz(c, 20, t, VACIO, .22); cinta(c, NEON, 13, 1, -t, 2.6, 2); cinta(c, NEON, 13, 1, -t + .5, 2.6, 2)
    for i in range(3): [c.p(VACIO, estrella(x, (-7, 6, 0)[i], 4.4, 1.1, 4), linea=False, tono=4, brilla=True) for x in rep(c, lado(c, i * 24 + 72 * t), 5)]


# ═══ Grieta ═══
def tajo(c, amp, base, sem, k=1.):
    """Borde irregular que empalma con el tramo siguiente."""
    n = 12; h = [base + amp * az(i % n, sem) for i in range(n + 1)]; h[0] = h[n] = base + amp * .5; w = c.w; return [(-w / 2 - 6, h[0] * k)] + [(-w / 2 + w * i / n, h[i] * k) for i in range(n + 1)] + [(w / 2 + 6, h[0] * k)]
def raja(c, amp, base, borde, fondo=INK, sem=1):
    a, b = tajo(c, amp, base, sem), tajo(c, amp, base, sem + 3)
    for k, R, tn, br in ((1.34, borde, 1, True), (1.14, borde, 2, True), (.88, fondo, 0, False)): c.p(R, P(*[(x, -y * k) for x, y in a], *[(x, y * k) for x, y in b][::-1]), linea=False, tono=tn, brilla=br)
    return a, b
@poder(96, 76, n=6, fps=10, tramo=1)
def grieta_2(c, t):  # ojos que miran desde adentro
    raja(c, 9, 13, GLIFO, INK, 1)
    for i in range(7): x = lado(c, i * 13.7 - t * 96); c.d(x, (az(i, 4) - .5) * 20, VAC[2 + i % 2], 2, 2, True)
    for i, (x0, y0, z, f) in enumerate(((-26, -3, 6.6, 0), (6, 4, 7.6, .4), (32, -4, 5.6, .75))):
        for x in rep(c, x0, 10): p = max(0, sin(TAU * (t + f))) ** 6; c.p(NEON, E(x, y0, z, z * .72 * (1 - p) + .5), R=4, luz=.04, brilla=True); p < .7 and c.p(INK, E(x + 1.6, y0, 1.6, z * .5 * (1 - p)), linea=False, tono=0)
@poder(112, 96, n=6, fps=10, tramo=1)
def grieta_3(c, t):  # fauces: la grieta tiene dientes y una nebulosa adentro
    a, b = raja(c, 10, 21, NEON, INK, 5); x, y = malla(c); d = np.abs(y); v = 1.6 + 1.5 * ruidoso(x * TAU / .11 / 112 * 1.0, y, 1., t, 2) - (d / 24) ** 2; m = (d < 13 + 3 * S_(TAU * (x / 112 * 2 - t))) & (v > .7); campo(c, VACIO, v, m, False)
    for i in range(9): x0 = lado(c, i * 12.4 - t * 112); c.d(x0, (az(i, 4) - .5) * 26, NEON[3 + i % 2], 2, 2, True)
    for l in (-1, 1):
        for i in range(8):
            for x0 in rep(c, lado(c, i * 14 + (7 if l > 0 else 0)), 8): h = 13 + 4 * az(i, l + 3) + 2 * onda(t, i * .2); c.p(HUESO, P((x0 - 5, l * 25), (x0 + 5, l * 25), (x0 + 1, l * (25 - h))), R=3, luz=.02)
def _puntag(R, w, ojo_=False):
    def f(c, t):
        for i in range(9): a = TAU * (i + t) / 9; c.p(R, P(pol(w * .5, a - .26), pol(w * (1.05 + .16 * onda(t * 2, i * .4)), a + .22), pol(w * .5, a + .26)), R=3, luz=-.02, brilla=i % 3 == 0)
        c.p(INK, E(0, 0, w * .62), linea=False, tono=0); circulo(c, w * .66, R, 3.4, 2); c.p(R, T([pol(w * .4, TAU * t + u) for u in np.linspace(0, 3, 12)], .6, 2.4), linea=False, tono=3, brilla=True)
        if ojo_: c.p(NEON, E(0, 0, w * .3, w * .2), R=4, luz=.05, brilla=True); c.p(INK, E(0, 0, 1.6, w * .17), linea=False, tono=0)
    return f
G_['grieta_2_punta'] = dict(f=_puntag(GLIFO, 26), w=84, h=84, n=4, fps=12, una=False, meta={})
G_['grieta_3_punta'] = dict(f=_puntag(NEON, 33, True), w=104, h=104, n=4, fps=12, una=False, meta={})
@poder(100, 116, n=8, fps=17, una=True, r=30)
def grieta_garras(c, k, r=30):  # una garra que sale del piso y se cierra
    c.oy = MARGEN + 74; g = crece(k, .26); z = max(0, min(1, (k - .3) / .25)); charco_(c, r * min(1, g * 1.5 + .05), k, NOCHE, NEON)
    if g > .08:
        for i, (x, y, h) in enumerate(((-23, -7, 42), (22, -8, 44), (-9, -11, 50), (-13, 10, 38), (14, 9, 40))):
            s = 1 if x > 0 else -1; q = [(x + s * 7 * sin(pi * u) * (1 - z) - x * .85 * z * u ** 1.5, y - h * g * u + 10 * z * u ** 2) for u in np.linspace(0, 1, 7)]; c.p(NOCHE, T(q, 6 * min(1, g + .3), 3.4), R=5, luz=.05, tex=.08); d = math.atan2(*(V(*q[-1]) - V(*q[-2]))[::-1]); u_ = lambda a, b: V(*q[-1]) + rot((a, b), d); c.p(HUESO, P(u_(-2, -3.6), u_(14, 0), u_(-2, 3.6)), R=3, luz=.1); c.p(NEON, E(*q[3], 1.7), linea=False, tono=3, brilla=True)
@poder(84, 60, n=6, fps=12, r=30)
def grieta_garras_marca(c, t, r=30):
    charco_(c, r * .8, t, NOCHE, NEON)
    for i in range(6): a = TAU * i / 6 + .3; c.l(NEON, [pol(r * .7, a) * V(1, .62), pol(r * .88, a + .16) * V(1, .62), pol(r * 1.04, a - .05) * V(1, .62)], 1.7, 2, brilla=True)
@poder(80, 64, n=6, fps=10, tramo=1, ancho=34)
def grieta_fisura(c, t):  # grieta abierta en el piso, que chupa
    raja(c, 7, 11, NEON, INK, 7)
    for i in range(6):
        for x in rep(c, lado(c, i * 13.4), 6): l = 1 if i % 2 else -1; u = (t + az(i)) % 1; c.p(NEON, C((x, l * (27 - 15 * u)), (x + 2, l * (20 - 14 * u)), 1.6 * (1 - u) + .3, .4), linea=False, tono=2, brilla=True)
    for i in range(5): c.d(lado(c, i * 16 + 80 * t), (az(i, 6) - .5) * 14, VACIO[3], 2, 2, True)
@poder(112, 100, n=6, fps=20, una=True)
def grieta_fisura_golpe(c, k):  # se cierra de golpe
    g = 9 * (1 - k); g > .6 and c.p(NEON, P((-46, 0), (0, -g), (46, 0), (0, g)), R=5, luz=.05, brilla=True)
    for i in range(9): l = 1 if i % 2 else -1; x = (i - 4) * 9; d = 6 + 34 * k * (.6 + .5 * az(i)); z = (8 + 5 * az(i, 2)) * (1.05 - k); c.p(NEON if i % 3 else VACIO, P((x - z * .3, l * d), (x + z * .3, l * d), (x + (i - 4) * k * 2, l * (d + z * 1.7))), R=3, luz=.02, brilla=i % 3 == 0)


# ═══ Dagas del vacío ═══
@poder(92, 48, n=6, fps=14, lum=.3)
def dagas_del_vacio_2(c, t, s=6):  # astilla de cristal con un anillo que la rodea
    for i in range(4): u = (t + i / 4) % 1; p = (-16 - 24 * u, (az(i) - .5) * 14 * (1 - u)); z = 3 * (1 - u) + .6; c.p(NEON, P(*[pol(z, j * TAU / 4 + u * 5, p) for j in range(4)]), linea=False, tono=3 if i % 2 else 2, brilla=True)
    c.p(NEON, T([(2 + 4.6 * cos(u), 13 * sin(u)) for u in np.linspace(pi / 2, 3 * pi / 2, 12)], 1.5, 1.5), linea=False, tono=1, brilla=True)
    c.p(GLIFO, P((-16, 0), (-5, -8.4), (12, -6), (36, 0), (12, 6), (-5, 8.4)), R=6, luz=-.03); c.p(GLIFO, P((-14, 0), (-4, -6), (11, -4), (32, 0)), linea=False, tono=3); c.l(NEON, [(-8, 0), (26, 0)], 1.5, 3, brilla=True)
    c.p(NEON, T([(2 + 4.6 * cos(u), 13 * sin(u)) for u in np.linspace(-pi / 2, pi / 2, 12)], 1.7, 1.7), linea=False, tono=3, brilla=True)
@poder(124, 72, n=8, fps=16, lum=.3)
def dagas_del_vacio_3(c, t, s=6):  # lanza de tres hojas con un agujero negro en el centro
    for i in range(7): u = (t + i / 7) % 1; p = (-18 - 32 * u, (az(i) - .5) * 26 * (1 - u * .7)); chispa(c, *p, 5 * (1 - u) + 1, NEON if i % 2 else VACIO, 3, u * 4)
    for l in (-1, 1): c.p(VACIO, P((-8, l * 6), (2, l * 19), (26, l * 16), (15, l * 9), (6, l * 5)), R=5, luz=-.02); c.l(NEON, [(3, l * 15), (20, l * 14)], 1.4, 3, brilla=True); c.p(VACIO, P((-8, l * 5), (-24, l * 13), (-17, l * 2)), R=4, luz=-.04)
    c.p(VACIO, P((6, -8), (24, -5.4), (50, 0), (24, 5.4), (6, 8)), R=6, luz=.02); c.l(NEON, [(12, 0), (42, 0)], 1.6, 3, brilla=True)
    c.p(INK, E(0, 0, 11.4), linea=False, tono=0); circulo(c, 12.4, NEON, 3, 2); c.p(NEON, T([pol(11, -TAU * t + u) for u in np.linspace(0, 2.6, 12)], .6, 2.4), linea=False, tono=4, brilla=True); c.p(VACIO, T([pol(6.4, -TAU * t * 1 + 2 + u) for u in np.linspace(0, 2.6, 9)], .5, 1.8), linea=False, tono=3, brilla=True)
@poder(72, 92, n=7, fps=18, una=True)
def dagas_del_vacio_portal(c, k):  # portal ovalado que se abre y se cierra
    g = sin(pi * min(1, k * 1.02 + .06)) ** .7
    if g < .08: return
    w, h = 17 * g, 31 * min(1, g * 1.2); c.p(NEON, E(0, 0, w, h), R=8, luz=-.06, brilla=True); c.p(INK, E(0, 0, w * .74, h * .82), linea=False, tono=0)
    for i in range(3): q = [(w * .7 * (1 - u) * cos(TAU * (i / 3 + k) + u * 4), h * .78 * (1 - u) * sin(TAU * (i / 3 + k) + u * 4)) for u in np.linspace(0, .9, 12)]; c.p(VACIO if i % 2 else NEON, T(q, 2.4 * g, .5), linea=False, tono=2, brilla=True)
    for i in range(6): a = TAU * i / 6 + k * 3; c.p(NEON, E(cos(a) * (w + 5), sin(a) * (h + 4), 1.8 * g), linea=False, tono=3, brilla=True)
@poder(184, 184, n=8, fps=16, una=True, r=70)
def dagas_del_vacio_implosion(c, k, r=70):  # todo se va hacia el centro
    circulo(c, r * (1 - k * .55), NEON, 2.6, 1); u0 = k * .8
    for i in range(9):
        a = TAU * i / 9 + k * 2.2; q = [pol(r * max(.1, (1 - u0) * (1 - u * .75)), a + 1.9 * u) for u in np.linspace(0, 1, 10)]; c.p(NEON if i % 3 else VACIO, T(q, .7, 3.4 * (.5 + .6 * k)), linea=False, tono=2, brilla=True)
    z = 8 + 15 * k; c.p(INK, E(0, 0, z), linea=False, tono=0); circulo(c, z + 2, NEON, 3.4, 3)
@poder(184, 184, n=8, fps=20, una=True, r=70)
def dagas_del_vacio_implosion_golpe(c, k, r=70):
    aro(c, k, r * 1.08, NEON, 3.6, 2); k < .82 and petalos(c, k, r, GLIFO, 10, .22, 1.1, .2, 'cristal', 3, False); k < .55 and petalos(c, k, r * .6, NEON, 7, .24, 1., .5, 'espina', 6)
    if k < .4: z = 21 * (1 - k * 1.8); c.p(INK, E(0, 0, z), linea=False, tono=0); circulo(c, z + 3, NEON, 4, 3)
@poder(64, 64, n=6, fps=22, una=True)
def imp_vacio(c, k):  # tajo que se abre y chupa las esquirlas
    g = 9 * sin(pi * min(1, .2 + k)) ; g > .6 and (c.p(NEON, P((-2, -20 + 6 * k), (g * .7, 0), (-2, 20 - 6 * k), (-g * .7 - 2, 0)), R=4, luz=-.02, brilla=True), c.p(INK, P((-2, -14 + 6 * k), (g * .36, 0), (-2, 14 - 6 * k), (-g * .36 - 2, 0)), linea=False, tono=0))
    for i in range(6): a = -1.3 + 2.6 * i / 5; d = 8 + 18 * k; z = 3.4 * (1.05 - k); c.p(VACIO if i % 2 else NEON, P(*[pol(z, a + j * TAU / 3 + k * 4, pol(d, a, (-4, 0))) for j in range(3)]), linea=False, tono=3 if i % 2 else 2, brilla=True)
