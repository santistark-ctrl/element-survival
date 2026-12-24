"""Lugares únicos de cada mapa: dos por mapa, grandes, de un solo cuadro. El origen es la base del dibujo."""
from suelos import *
from suelos import ajustar
from motor import *

L_ = {}
OROV = R5('3a2808 7a5410 b8841c e0b440 fce49a'); HOJ = R5('10261a 1e4428 32653a 4f8a48 7db860'); HOJ2 = R5('182c14 2c5020 4a7a30 6fa040 a4cc62')


def lugar(w, h):
    def g(f): L_[f.__name__] = dict(f=f, w=w, h=h); return f
    return g
def columna(c, R, x, y, h, w=8, rota=False, v=0):
    c.p(R, P((x - w - 4, y - 5), (x + w + 4, y - 5), (x + w + 4, y + 2), (x - w - 4, y + 2)), R=3, tex=.14)
    top = [(x - w, y - h), (x - w * .3, y - h - 5), (x + w * .3, y - h + 3), (x + w, y - h - 3)] if rota else [(x - w, y - h), (x + w, y - h)]
    c.p(R, P((x - w, y - 5), *top, (x + w, y - 5)), R=w, tex=.12)
    for k in (-.45, .1, .55): c.l(R, [(x + w * k, y - 8), (x + w * k, y - h + 8)], 1, 1, dentro=R)
    for i in range(1, int(h // 26) + 1): c.l(R, [(x - w, y - i * 26 + az(i, v) * 6), (x + w, y - i * 26 + az(i, v + 1) * 6)], 1, 0, dentro=R)
    if not rota: c.p(R, P((x - w - 4, y - h - 6), (x + w + 4, y - h - 6), (x + w + 2, y - h + 1), (x - w - 2, y - h + 1)), R=3, tex=.1)
def musgo(c, x, y, a, h, D=None, R=MUS): c.p(R, B((x - a, y), (x - a * .5, y - h * .6), (x + a * .4, y - h * .7), (x + a, y), (x + a * .5, y + h), (x, y + h * .4), (x - a * .5, y + h * .8)), R=3, tex=.3, dentro=D)


# ─── Pradera ───
@lugar(280, 290)
def arbol_gigante(c):
    sombra(c, 0, 2, 96, 20)
    for a, l in ((-1, 74), (1, 78), (-1, 44), (1, 46)): c.p(TRO, T(curva((a * 12, -18), (a * l * .55, -8), (a * l, 5 if l > 60 else 11)), 11, 2.5), R=7, tex=.16)
    for a, x, y in ((-1, -66, -136), (1, 70, -142), (-1, -34, -170), (1, 30, -178)): c.p(TRO, T(curva((a * 8, -76), (x * .55, y * .72), (x, y)), 13, 5), R=7, tex=.14)
    c.p(TRO, B((-34, 3), (-23, -18), (-20, -50), (-26, -92), (0, -108), (26, -92), (20, -50), (24, -18), (36, 3), (16, 0), (0, 6), (-16, 0)), R=20, tex=.16)
    for i in range(9): x = -18 + i * 4.6; c.l(TRO, [(x * 1.1, -6), (x * .86 + az(i, 2) * 4, -44), (x + az(i, 4) * 4, -86)], 1.3, (1, 0, 3)[i % 3], dentro=TRO)
    c.p(TRO, B((-12, -4), (-13, -30), (0, -46), (13, -30), (12, -4)), R=5, luz=.1); c.p([(8, 4, 10)] * 5, B((-8.6, -3), (-9.4, -27), (0, -40), (9.4, -27), (8.6, -3)), linea=False)
    for x, y in ((-3.4, -21), (3.6, -21)): c.p(R5('6a5a08 b89c14 ffe04a fff4a0 ffffff'), E(x, y, 2.4, 1.8), tono=2, brilla=True)
    copa = [(-92, -146, 34), (90, -150, 35), (-62, -186, 38), (62, -190, 38), (-104, -118, 23), (104, -122, 23), (0, -212, 42), (-34, -150, 32), (36, -154, 33), (0, -172, 40)]
    for i, (x, y, r) in enumerate(copa): c.p(HOJ if i % 3 else HOJ2, B(*[(x + cos(TAU * k / 13) * r * (.9 + .2 * az(k, i)), y + sin(TAU * k / 13) * r * .82 * (.9 + .2 * az(k, i + 4))) for k in range(13)]), R=r * .7, tex=.42)
    for i in range(26): x, y = (az(i, 5) - .5) * 210, -128 - az(i, 6) * 108; c.p(R5('5a1c18 a83a2c e8604a ffa080 ffe0c8'), E(x, y, 2.6), tono=2, dentro=HOJ)
    for x, l in ((-78, 34), (-46, 22), (74, 30), (48, 20)): c.l(HOJ, curva((x, -128), (x + 4, -128 + l * .6), (x - 2, -128 + l)), 2, 2); c.p(HOJ2, E(x - 2, -128 + l, 3, 4), R=3)
    musgo(c, -20, -8, 12, 7); musgo(c, 26, -4, 13, 6)
@lugar(280, 200)
def ruinas(c):
    sombra(c, 0, 0, 122, 26)
    for i in range(16): x, y = -104 + (i % 8) * 29 + az(i, 1) * 5, -12 + (i // 8) * 13 + az(i, 2) * 4; c.p(PIE, P((x - 13, y), (x - 8, y - 6), (x + 13, y - 6), (x + 9, y + 1)), R=4, tex=.16, luz=-.16)
    columna(c, PIE, -92, 0, 104, 9, False, 1); columna(c, PIE, -34, -4, 112, 9, False, 2); columna(c, PIE, 34, -4, 112, 9, False, 3); columna(c, PIE, 92, 2, 58, 9, True, 4)
    c.p(PIE, P((-48, -122), (48, -122), (48, -110), (-48, -110)), R=4, tex=.14); c.p(PIE, P((-52, -122), (0, -150), (52, -122)), R=9, tex=.16); c.p(PIE, P((-34, -124), (0, -142), (34, -124)), R=4, luz=-.22, tex=.1)
    c.p(OROV, E(0, -130, 5.4), R=5, brilla=True); [c.l(OROV, [pol(7, a, (0, -130)), pol(11, a, (0, -130))], 1.4, 3, brilla=True) for a in np.linspace(pi, TAU, 5)]
    c.p(PIE, C((64, 12), (108, 20), 9), R=8, tex=.14); [c.l(PIE, [(68 + i * 12, 4 + i * 2), (66 + i * 12, 20 + i * 2)], 1, 0, dentro=PIE) for i in range(4)]
    c.p(PIE, P((-14, 4), (14, 4), (14, -14), (-14, -14)), R=5, tex=.14); c.p(PIE, P((-18, -14), (18, -14), (18, -20), (-18, -20)), R=3); c.p(R5('0f4a6e 1f8aa8 36c8dc 90f0f0 f0ffff'), P((0, -44), (6, -34), (0, -23), (-6, -34)), R=5, brilla=True, luz=.1)
    for x, y, a, h in ((-92, -104, 12, 9), (-34, -112, 11, 8), (40, -121, 16, 9), (92, -54, 9, 8), (-60, -4, 14, 5), (12, 8, 13, 4)): musgo(c, x, y, a, h)
    for x, l in ((-96, 40), (-30, 34), (30, 52), (42, 28)): c.l(HOJ, curva((x, -108), (x + 5, -108 + l * .5), (x - 1, -108 + l)), 2, 2); [c.d(x - 1 + (i % 2) * 4, -104 + i * 6, HOJ[3], 2, 2) for i in range(int(l // 7))]


# ─── Cripta ───
@lugar(230, 220)
def mausoleo(c):
    sombra(c, 0, 0, 100, 20)
    for i, w in enumerate((88, 80, 72)): c.p(CRI, P((-w, 2 - i * 7), (w, 2 - i * 7), (w - 3, -6 - i * 7), (-w + 3, -6 - i * 7)), R=3, tex=.14)
    c.p(CRI, P((-62, -18), (62, -18), (62, -108), (-62, -108)), R=16, tex=.12)
    for y in range(-30, -106, -13): c.l(CRI, [(-62, y), (62, y)], 1, 1, dentro=CRI); [c.l(CRI, [(x + (y // 13 % 2) * 11, y), (x + (y // 13 % 2) * 11, y - 13)], 1, 1, dentro=CRI) for x in range(-62, 62, 22)]
    c.p(CRI, P((-74, -108), (74, -108), (0, -158)), R=14, tex=.14); c.p(CRI, P((-76, -108), (76, -108), (76, -118), (-76, -118)), R=4, tex=.12); c.p(CRI, P((-44, -120), (44, -120), (0, -148)), R=6, luz=-.25)
    c.p(CRI, [P((-3, -156), (3, -156), (3, -182), (-3, -182)), P((-10, -176), (10, -176), (10, -170), (-10, -170))], R=3)
    craneo(c, 0, -128, 9, ab=.2, ojos=VIO)
    for x in (-50, 50): columna(c, CRI, x, -18, 86, 7, False, 3)
    c.p(CRI, B((-28, -18), (-28, -66), (0, -92), (28, -66), (28, -18), n=5), R=5, luz=.12); c.p([(5, 3, 10)] * 5, B((-22, -18), (-22, -62), (0, -84), (22, -62), (22, -18), n=5), linea=False)
    for i in range(5): c.p(VIO, E(-14 + i * 7, -26 - az(i, 3) * 26, 5 + az(i, 5) * 5, 7), linea=False, tono=0)
    for x in (-6, 7): c.p(VIO, E(x, -52, 3, 2.2), tono=3, brilla=True, linea=False)
    for x in (-15, 15): c.l(HUE, [(x, -20), (x, -70)], 1.6, 1)
    for x in (-36, 36): c.p(CERA, C((x, -20), (x, -30), 2.6), R=2); llama(c, x, -32, 3, 10, .2 + (x > 0) * .4)
    musgo(c, -60, -100, 14, 14); musgo(c, 58, -40, 9, 18); musgo(c, 30, -8, 20, 5)
@lugar(170, 230)
def angel(c):
    sombra(c, 0, 0, 58, 14)
    c.p(CRI, P((-42, 2), (42, 2), (38, -14), (-38, -14)), R=5, tex=.14); c.p(CRI, P((-32, -14), (32, -14), (28, -46), (-28, -46)), R=9, tex=.12); c.p(CRI, P((-36, -46), (36, -46), (33, -53), (-33, -53)), R=3)
    for i in range(3): c.l(VIO, [(-14 + az(i) * 6, -24 - i * 7), (13 - az(i, 2) * 8, -24 - i * 7)], 1.4, 3, brilla=True, dentro=CRI)
    for l in (-1, 1):
        for i in range(6): a = -.35 - i * .24; q = V(l * (12 + i), -122 + i * 3); c.p(CRI, T([q, q + V(l * cos(a), sin(a) if i < 4 else sin(a) * .6) * (64 - i * 5)], 7, 3.4), R=5, luz=-.04 * i, tex=.08)
        c.p(CRI, T(curva((l * 8, -112), (l * 26, -140), (l * 40, -148)), 9, 5), R=6)
    c.p(CRI, B((-13, -112), (-22, -54), (-8, -52), (0, -55), (8, -52), (22, -54), (13, -112)), R=13, tex=.1)
    for x in (-11, -4, 4, 11): c.l(CRI, [(x * .5, -104), (x * 1.3, -56)], 1.3, 1, dentro=CRI)
    c.p(CRI, E(0, -131, 11, 12), R=9, tex=.05); c.p(CRI, B((-13, -124), (-14, -140), (0, -149), (14, -140), (13, -124), (9, -136), (-9, -136)), R=6)
    c.p(CRI, [C((-11, -108), (-2, -92), 4.6), C((11, -108), (2, -92), 4.6)], R=4); c.p(HIERRO_, T([(0, -98), (0, -48)], 2.2, 1.2), R=2); c.p(HIERRO_, P((-9, -92), (9, -92), (9, -89), (-9, -89)), R=1.5)
    for x in (-4.4, 4.4): c.p(VIO, E(x, -130, 1.8, 2.4), tono=3, brilla=True, linea=False); c.l(VIO, [(x, -127), (x * 1.1, -118)], 1.2, 2, brilla=True)
    c.p(OROV, [E(0, -158, 13, 4), ('-', E(0, -158, 10, 2.2))], R=2, brilla=True); musgo(c, -20, -46, 12, 8); musgo(c, 24, -4, 13, 5)


# ─── Volcán ───
@lugar(330, 210)
def crater(c):
    f = lambda k, j, a=.12, dy=0: B(*[(cos(TAU * i / 18) * 140 * k * (1 - a / 2 + a * az(i, j)), dy + -62 + sin(TAU * i / 18) * 76 * k * (1 - a / 2 + a * az(i, j))) for i in range(18)])
    c.p(ROC, f(1.08, 1), R=20, tex=.34); c.p(ROC, f(.86, 2), R=9, luz=.16, tex=.26); c.p(ROC, f(.74, 3, dy=6), linea=False, tono=1); c.p(ROC, f(.66, 4, dy=9), linea=False, tono=0)
    c.p(LAV, f(.58, 5, dy=11), linea=False, tono=1); c.p(LAV, f(.53, 5, dy=12), linea=False, tono=2, brilla=True); c.p(LAV, f(.34, 6, .3, 13), linea=False, tono=3, brilla=True); c.p(LAV, f(.14, 7, .4, 14), linea=False, tono=4, brilla=True)
    for i in range(7): a, d = az(i, 3) * TAU, 30 + az(i, 5) * 36; c.p(ROC, E(cos(a) * d, -48 + sin(a) * d * .5, 4 + az(i) * 6, 3 + az(i, 7) * 2), R=3)
    for i in range(9): a = TAU * i / 9 + .3; r0, r1 = 1.02, 1.02 - .3 - az(i, 9) * .1; c.l(LAV, [(cos(a) * 140 * r0, -62 + sin(a) * 76 * r0), (cos(a + .06) * 140 * (r0 + r1) / 2, -62 + sin(a + .06) * 76 * (r0 + r1) / 2), (cos(a) * 140 * r1, -60 + sin(a) * 76 * r1)], 2.2, 2 + i % 2, brilla=True, dentro=ROC)
    for i in range(12): a = TAU * i / 12 + az(i) * .4; x, y = cos(a) * 146, -62 + sin(a) * 80; piedra(c, ROC, x, y + 5, 7 + az(i, 4) * 9, i, tex=.24)
@lugar(330, 190)
def dragon_muerto(c):
    sombra(c, 0, 2, 142, 22)
    c.p(HUE, T(curva((-140, -2), (-118, -34), (-70, -40)), 2.5, 6), R=4)
    esp = [curva((-78, -40), (-20, -84), (58, -62), n=14)][0]; c.p(HUE, T(esp, 6, 6), R=5)
    for i, q in enumerate(esp): c.p(HUE, P((q[0] - 5, q[1] - 3), (q[0] - 2, q[1] - 17 - 4 * sin(pi * i / 13)), (q[0] + 5, q[1] - 3)), R=3)
    for i in range(9):
        x = -56 + i * 12; y = np.interp(x, [q[0] for q in esp], [q[1] for q in esp]); h = 46 + 16 * sin(pi * i / 8); c.p(HUE, T(curva((x, y), (x + 20, y + h * .5), (x + 6, min(4, y + h + 14))), 3.6, 1.8), R=3)
    c.p(HUE, T(curva((56, -62), (92, -92), (112, -62)), 6, 6), R=5)
    m = V(128, -44); c.p(HUE, B(m + V(-26, -20), m + V(-6, -30), m + V(14, -20), m + V(38, -8), m + V(36, 4), m + V(6, 8), m + V(-20, 6)), R=11, tex=.08); c.p(HUE, B(m + V(-18, 12), m + V(4, 16), m + V(32, 14), m + V(30, 22), m + V(0, 26), m + V(-20, 20)), R=6)
    for i in range(6): c.p(HUE, P(m + V(6 + i * 5, 6), m + V(10 + i * 5, 5), m + V(8 + i * 5, 14)), R=2); c.p(HUE, P(m + V(4 + i * 5, 16), m + V(8 + i * 5, 16), m + V(6 + i * 5, 10)), R=2)
    c.p([(8, 4, 8)] * 5, E(m[0] - 2, m[1] - 10, 8, 7, .2)); c.p(LAV, E(m[0], m[1] - 10, 3.4, 3), tono=3, brilla=True); c.p([(8, 4, 8)] * 5, E(m[0] + 28, m[1] - 5, 3, 2))
    for x, y, a, b_ in ((-22, -20, -52, -50), (-10, -28, -34, -64)): c.p(HUE, T(curva(m + V(x, y), m + V((x + a) / 2 + 6, y - 22), m + V(a, b_)), 5, 1.2), R=4)
    for l, x in ((-1, -30), (1, 34)): c.p(HUE, T([(x, -70), (x - 26, -116), (x - 74 * (1 if l < 0 else .2), -148)], 4.4, 2), R=3); [c.p(HUE, T(curva((x - 26, -116), (x - 40 + k * 26, -104), (x - 62 + k * 34, -62 - k * 4)), 2.6, 1), R=2) for k in range(3)]
    for i in range(8): x = -120 + i * 34; piedra(c, ROC, x, 6 + az(i) * 6, 5 + az(i, 3) * 7, i, tex=.24)
    for i in range(3): c.l(LAV, [(-60 + i * 50, 4), (-44 + i * 50, 8), (-30 + i * 50, 3)], 2, 3, brilla=True)


# ─── Glaciar ───
@lugar(320, 260)
def barco_helado(c):
    M = R5('1c1418 3a2a2c 5c4540 80645a a88c7c'); VEL = R5('2a3a50 4c647e 7894ac a4bcce d0e2ec'); sombra(c, 0, 4, 140, 20)
    for x, h in ((-52, 176), (40, 196)):
        c.p(M, T([(x, -50), (x + 14, -h)], 6, 3.4), R=4, tex=.1); c.p(M, T([(x - 38, -h * .72), (x + 58, -h * .8)], 3, 2.2), R=3)
        c.p(VEL, B((x - 34, -h * .71), (x + 54, -h * .785), (x + 46, -h * .5), (x + 30, -h * .54), (x + 22, -h * .4), (x + 6, -h * .5), (x - 8, -h * .38), (x - 24, -h * .46), n=4), R=16, tex=.14)
        for i in range(5): c.p(CRH, P((x - 32 + i * 20, -h * .715 - i * 2.6), (x - 26 + i * 20, -h * .72 - i * 2.6), (x - 29 + i * 20, -h * .66 - i * 2.6 + az(i) * 6)), R=2)
    c.p(M, B((-134, -72), (-112, -50), (-40, -44), (60, -48), (112, -66), (146, -96), (132, -40), (104, 2), (-96, 6), (-122, -24), n=4), R=26, tex=.14)
    for k in range(5): c.l(M, curva((-126 + k * 6, -52 + k * 12), (0, -30 + k * 11), (128 - k * 5, -66 + k * 15)), 1.3, 1, dentro=M)
    c.p(M, P((-134, -72), (-70, -58), (-70, -84), (-138, -98)), R=8, tex=.12); [c.p(R5('5a4408 b08a18 e8cc3c fff08c fffbe0'), P((-128 + i * 18, -84 + i * 3), (-118 + i * 18, -82 + i * 3), (-118 + i * 18, -72 + i * 3), (-128 + i * 18, -74 + i * 3)), R=2, brilla=True) for i in range(3)]
    c.p(M, T(curva((134, -86), (156, -104), (150, -124)), 5, 2.4), R=4)
    for i in range(6): c.p([(10, 8, 14)] * 5, E(-60 + i * 28, -26 - (i > 3) * 4, 5, 5)); c.l(M, [(-66 + i * 28, -33 - (i > 3) * 4), (-54 + i * 28, -33 - (i > 3) * 4)], 2, 3)
    for i in range(11): x = -138 + i * 27; h = 16 + az(i, 4) * 30; w = 9 + az(i) * 5; c.p(CRH, P((x - w, 8), (x - w * .5 + az(i, 2) * 8, -h * .7), (x + az(i, 2) * 10, -h), (x + w * .6, -h * .5), (x + w, 8)), R=6, luz=-.06, brilla=i % 4 == 0)
    c.p(NIE, B((-150, 8), (-120, -4), (-70, 2), (-20, -3), (40, 3), (90, -4), (150, 6), (110, 14), (0, 16), (-110, 14)), R=5, tex=.14)
    for x, y, w in ((-104, -96, 32), (-10, -46, 30), (60, -50, 26)): c.p(NIE, B((x - w, y), (x - w * .4, y - 7), (x + w * .5, y - 6), (x + w, y), (x, y + 5)), R=4)
@lugar(210, 240)
def trono_hielo(c):
    sombra(c, 0, 2, 82, 18)
    def ag(x, h, w, i=0): c.p(CRH, P((x - w, 0), (x + i - w * .6, -h * .82), (x + i, -h), (x + i * .8, 0)), R=w, tono=2 + (h > 150)); c.p(CRH, P((x + i * .8, 0), (x + i, -h), (x + i + w * .6, -h * .8), (x + w, 0)), linea=False, tono=1); c.l(CRH, [(x - w * .3, -4), (x + i - w * .3, -h * .78)], 1.2, 4, brilla=True, dentro=CRH)
    for x, h, w, i in ((-72, 84, 14, -14), (72, 92, 14, 14), (-50, 132, 15, -10), (50, 138, 15, 10), (-26, 176, 16, -4), (26, 180, 16, 4), (0, 214, 18, 0)): ag(x, h, w, i)
    c.p(GLA, P((-46, 2), (46, 2), (42, -12), (-42, -12)), R=5, tex=.1); c.p(GLA, P((-36, -12), (36, -12), (33, -24), (-33, -24)), R=4, tex=.1)
    c.p(CRH, P((-28, -58), (28, -58), (22, -124), (0, -138), (-22, -124)), R=12, luz=-.12); c.p(GLA, P((-26, -24), (26, -24), (26, -50), (-26, -50)), R=8, tex=.08); c.p(R5('2a1030 4c2058 74387e 9c5ca4 c890cc'), B((-24, -50), (0, -55), (24, -50), (22, -45), (-22, -45)), R=4)
    for l in (-1, 1): c.p(CRH, P((l * 24, -24), (l * 36, -24), (l * 36, -70), (l * 30, -78), (l * 24, -70)), R=5); c.p(CRH, P((l * 30, -92), (l * 35, -84), (l * 30, -76), (l * 25, -84)), R=4, brilla=True, luz=.15)
    c.p(R5('0f3f6e 3a8fc4 86d4f0 c8f4ff ffffff'), P((0, -124), (7, -112), (0, -98), (-7, -112)), R=5, brilla=True, luz=.1)
    c.p(NIE, B((-88, 6), (-62, -7), (-30, -1), (0, 3), (30, -2), (64, -8), (90, 6), (40, 12), (-40, 12)), R=5, tex=.14)


# ─── Abismo ───
@lugar(210, 240)
def portal(c):
    sombra(c, 0, 2, 76, 18)
    n = 17
    for i in range(n):
        a = pi * .86 + i * (pi * 1.28) / (n - 1); q = V(cos(a) * 66, -92 + sin(a) * 82); u = V(cos(a), sin(a) * 1.1); v = V(-u[1], u[0])
        c.p(MET_, P(q - u * 13 - v * 10.5, q + u * 13 - v * 12, q + u * 14 + v * 12, q - u * 13 + v * 10.5), R=8, tex=.18)
        if i % 2 == 0: c.l(VIO, [q - v * 4, q + u * 4, q + v * 4], 1.8, 3, brilla=True, dentro=MET_)
    f = lambda k: E(0, -90, 53 * k, 68 * k)
    c.p(VIO, f(1), linea=False, tono=0); c.p(R5('08041a 14082e 2a1258 4a2490 7a48d0'), f(.92), linea=False, tono=2)
    for k in range(4):
        w = [(cos(k * pi / 2 + j * .34) * (50 - j * 3.6), -90 + sin(k * pi / 2 + j * .34) * (64 - j * 4.6)) for j in range(14)]; c.p(VIO, T(w, 5.5, 1.2), linea=False, tono=2 + k % 2, brilla=True)
    c.p(VIO, E(0, -90, 9, 12), linea=False, tono=4, brilla=True)
    for i in range(16): a, d = az(i, 2) * TAU, .3 + az(i, 5) * .6; c.d(cos(a) * 50 * d, -90 + sin(a) * 64 * d, VIO[4], 2, 2, True)
    for i, w in enumerate((70, 60)): c.p(MET_, P((-w, 4 - i * 8), (w, 4 - i * 8), (w - 4, -5 - i * 8), (-w + 4, -5 - i * 8)), R=4, tex=.16)
    for i in range(5): c.l(VIO, [(-40 + i * 20, 2), (-36 + i * 20, -3), (-32 + i * 20, 2)], 1.4, 3, brilla=True, dentro=MET_)
@lugar(300, 210)
def monolitos(c):
    c.p(MET_, E(0, -22, 116, 34), R=8, tex=.22, luz=-.12); c.l(VIO, [(cos(a) * 100, -22 + sin(a) * 28) for a in np.linspace(0, TAU, 60)], 2, 2, brilla=True); c.l(VIO, [(cos(a) * 62, -22 + sin(a) * 17) for a in np.linspace(0, TAU, 50)], 1.6, 2, brilla=True)
    for i in range(6): a = TAU * i / 6; c.l(VIO, [(cos(a) * 62, -22 + sin(a) * 17), (cos(a) * 100, -22 + sin(a) * 28)], 1.5, 2, brilla=True)
    def mono(x, y, h, w, i):
        s = 9 + az(i, 3) * 10; sombra(c, x, y, w * 1.1, 5); y -= s; t = (az(i, 7) - .5) * 9
        c.p(MET_, P((x - w, y - 8), (x - w * .8 + t, y - h * .9), (x + t, y - h), (x + w * .8 + t, y - h * .86), (x + w, y - 6), (x + w * .2, y), (x - w * .5, y - 1)), R=w * .8, tex=.2)
        for k in range(3): q = V(x + t * (k + 1) / 4, y - h * (.28 + .22 * k)); c.l(VIO, [q + V(-5, 4), q + V(0, -4), q + V(5, 4)] if (k + i) % 2 else [q + V(-4, -4), q + V(4, 0), q + V(-4, 4)], 1.7, 3, brilla=True, dentro=MET_)
    for i, (x, y, h, w) in enumerate(((-58, -40, 82, 13), (0, -46, 104, 15), (60, -40, 88, 13))): mono(x, y, h, w, i)
    c.p(R5('08041a 1a0c3c 40208a 7040c8 a880f4'), E(0, -46, 15), R=12, brilla=True); c.p(VIO, E(-4, -51, 4, 3), linea=False, tono=4, brilla=True)
    for i, (x, y, h, w) in enumerate(((-112, -12, 92, 15), (114, -10, 84, 15), (-48, 8, 58, 12), (52, 9, 62, 12))): mono(x, y, h, w, i + 3)
HIERRO_ = R5('14121c 34344a 5a5e78 8a90a8 c0c8d8')


def generar(id):
    d = L_[id]; c = Lienzo(d['w'] + 40, d['h'] + 60, 0, d['h'] * .36); d['f'](c)
    s = (c.im[..., 3] > 0) & (c.im[..., 3] < 255); g = c.im[s].copy(); c.im[s] = 0; c.contorno(); z = np.zeros_like(c.im); z[s] = g; v = c.im[..., 3] == 0; c.im[v] = z[v]
    ajustar([c], id); return [[c]], dict(fw=c.w, fh=c.h, ax=int(round(c.ox)), ay=int(round(c.oy)), frames=1, fps=1)
