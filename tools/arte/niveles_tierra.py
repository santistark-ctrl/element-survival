"""Aspectos (_2 y _3), características e impactos de Tierra, Metal, Arena y Lava. Mismas reglas que niveles.py."""
from niveles import *
from niveles_agua import corrida, gota

MUS = R5('1e3018 4a6a2a 86a83c c4dc68 f0ffb8'); PIED = R5('1c1418 40302c 6e564a a48a70 dcc8a4'); AMB = R5('5a2408 c06414 f8a02c ffd068 fff2bc'); AMB_ = R5('6a2c08 d07818 ffb83c ffe68c fffbe0')  # AMB_: el ámbar más claro de las rocas y del terremoto
ACER = R5('101c3c 24509a 4a90e0 a4d0ff f0f8ff'); AZU = R5('16305e 24509a 3f7cd8 86b8ff e0f0ff'); CHISP = R5('8a3a10 f08a20 ffd050 fff4b0 ffffff')
CALIENTE = R5('5a0c10 c02c1c ff7a2c ffc860 fff8d0')  # metal al rojo
DUNA = R5('6a4418 a8783c d09c58 ecc48c f8e4bc'); HIER = R5('1c2434 465670 74879f a9b8c9 dfe7f0'); SIM = R5('4a2010 9a5426 d8924a ffd08a fff4d0'); HOYO = R5('1a0e08 3a2210 6a4420 9a6a34 c89850')


# ─── Piezas ───
def pedron(c, r, a, R, sem, n=10, x=0, y=0, tex=.28):
    c.p(R, P(*[pol(r * (.84 + .22 * az(i, sem)), a + TAU * i / n, (x, y)) for i in range(n)]), R=r * .5, tex=tex)
def polvareda(c, k, r, n=12, R=POLVO, ap=.6, tam=8., sem=0, sube=8):
    """Nubecitas de polvo que se abren al ras del piso."""
    H = [E(cos(a) * d, sin(a) * d * ap - sube * k, z, z * .8) for i in range(n) for a, d, z in [(TAU * i / n + .2, r * (.35 + .65 * k ** .7) * (.85 + .2 * az(i, sem)), tam * (1.04 - k) * (.7 + .5 * az(i, sem + 1)))] if z > .8]
    if H: c.p(R, H, R=tam * .6, tex=.2, linea=False, alfa=235)
def tachuela(c, p, a, l, w, R=MET, brilla=False):
    """Púa de metal que apunta hacia `a`."""
    u = lambda x, y: V(*p) + rot((x, y), a); c.p(R, P(u(0, -w), u(l, 0), u(0, w)), R=w, luz=.05, brilla=brilla); c.p(R, P(u(1, -w * .7), u(l * .9, 0), u(1, 0)), tono=4, linea=False, brilla=brilla)
def hueso(c, x, y, l, a, g=1.7):
    u = lambda p, q: V(x, y) + rot((p, q), a); c.p(HUESO, [C(u(-l, 0), u(l, 0), g), *[E(*u(s * l, d * g * .9), g * 1.25) for s in (-1, 1) for d in (-1, 1)]], R=g, luz=.05)


# ═══ Rocas orbitales ═══
@poder(64, 64, n=8, fps=10)
def rocas_orbitales_2(c, t):  # con ámbar y musgo
    a = TAU * t
    for b, l in ((.3, 9), (2.4, 8), (4.3, 10)): gema(c, *pol(14.5, a + b), 4.4, l, AMB, a + b + pi / 2, True)
    pedron(c, 16, a, TIE, 4)
    for b, w in ((1.3, 6), (3.4, 5), (5.4, 5.4)): c.p(MUS, E(*pol(10.4, a + b), w * .7, w, a + b), R=3, tex=.35, linea=False, dentro=TIE)
    c.l(TIE, [pol(8, a + 2), pol(2, a + 2.6), pol(7, a + 4.4)], 1.5, 0, dentro=TIE)
@poder(92, 92, n=8, fps=10)
def rocas_orbitales_3(c, t):  # peñasco con runas, y esquirlas que lo siguen
    a = TAU * t
    for i in range(3): b = -a + TAU * i / 3; pedron(c, 5.4, a * 2 + i, PIED, i + 9, 7, *pol(27, b)); c.p(AMB_, T([pol(27, b + .3 + j * .1) for j in range(6)], 1.8, .4), tono=2, linea=False, brilla=True)
    for i in range(7): b = a + TAU * i / 7; c.p(PIED, P(pol(14, b - .32), pol(24 + 3 * az(i, 5), b), pol(14, b + .32)), R=4, tex=.2)
    pedron(c, 19, a, PIED, 6, 11); g = 3 if onda(t * 2) > 0 else 4
    for i in range(3): b = a + TAU * i / 3; c.l(AMB_, [pol(15.5, b - .3), pol(9, b), pol(15.5, b + .3)], 2.2, g, brilla=True, dentro=PIED); c.l(AMB_, [pol(9, b), pol(3, b + .3)], 2, g, brilla=True, dentro=PIED)
    c.p(AMB_, E(0, 0, 4.4 + .8 * onda(t * 2)), R=4, luz=.3, brilla=True)
@poder(52, 52, n=8, fps=10)
def rocas_orbitales_exterior(c, t):  # piedra filosa
    a = -TAU * t; c.p(PIED, P(*[pol(17 if i % 2 else 10.4, a + TAU * i / 12 + .16 * az(i)) for i in range(12)]), R=6, tex=.22, luz=.05); c.p(AMB_, E(0, 0, 4), R=3, luz=.2, brilla=True); c.l(AMB_, [pol(4, a), pol(10, a + .3)], 1.4, 3, brilla=True, dentro=PIED); c.l(AMB_, [pol(4, a + 2.6), pol(10, a + 2.4)], 1.4, 3, brilla=True, dentro=PIED)


# ═══ Estalagmita ═══
def veta(c, x, y, h, i, R, g=2.):
    """Veta de ámbar que sube por un pincho."""
    q = lambda u, v: V(x, y) + rot((u, -v * h), i); c.l(AMB, [q(-2, .1), q(2.4, .3), q(-1.6, .5), q(1, .76)], g, 3, brilla=True, dentro=R)
@poder(180, 170, n=8, fps=15, una=True)
def estalagmita_2_golpe(c, k):  # pinchos de piedra entre cristales de ámbar
    g = crece(k); s = min(1, k * 5 + .3) * min(1, g * 2 + .1); c.p(INK, E(0, 14, 48 * s, 18 * s), linea=False, alfa=130); polvareda(c, k, 62, 13)
    for x, y, w, h, i, m in ((-34, 4, 6, 28, -.6, 1), (34, 5, 6, 28, .6, 1), (-22, 0, 10, 48, -.3, 0), (22, 1, 10, 50, .3, 0), (0, -2, 14, 78, 0, 0), (-13, 14, 7, 36, -.2, 1), (15, 16, 7, 34, .22, 1), (1, 18, 9, 30, 0, 0)):
        if h * g > 3: gema(c, *(V(x, y) + rot((0, -h * g * .46), i)), w, h * g * .56, AMB, i, True) if m else (pico(c, x, y, w, h * g, TIE, i), g > .5 and veta(c, x, y, h * g, i, TIE))
    cascotes(c, 60, k, TIE, 11, 1, 5)
@poder(230, 220, n=9, fps=16, una=True)
def estalagmita_3_golpe(c, k):  # colmillos de la montaña
    c.oy = MARGEN + 140; g = crece(k, .24); s = min(1, k * 5 + .3) * min(1, g * 2 + .1); c.p(INK, E(0, 14, 66 * s, 24 * s), linea=False, alfa=130); aro(c, k, 86, AMB, 4, 2, .55); polvareda(c, k, 84, 16, tam=11)
    for x, y, w, h, i, m in ((-52, 4, 8, 40, -.7, 1), (52, 5, 8, 40, .7, 1), (-37, -2, 12, 64, -.42, 0), (37, -1, 12, 62, .42, 0), (-17, -5, 14, 94, -.14, 0), (18, -4, 14, 90, .16, 0), (0, 4, 18, 122, 0, 0), (-27, 16, 9, 46, -.32, 1), (28, 17, 9, 44, .32, 1), (-9, 22, 10, 42, -.1, 0), (11, 23, 8, 36, .14, 1)):
        if h * g > 3: gema(c, *(V(x, y) + rot((0, -h * g * .46), i)), w, h * g * .56, AMB, i, True) if m else (pico(c, x, y, w, h * g, PIED, i), g > .5 and veta(c, x, y, h * g, i, PIED, 2.6))
    cascotes(c, 82, k, PIED, 15, 3, 7, 1.); cascotes(c, 74, k, AMB, 7, 8, 4, 1.1, True)
@poder(110, 116, n=6, fps=13, r=42)
def estalagmita_revienta(c, t):  # quedan clavados y se van cargando
    c.oy = MARGEN + 76; c.p(INK, E(0, 8, 34, 13), linea=False, alfa=130); b = onda(t * 2)
    for x, y, w, h, i in ((-20, 4, 8, 34, -.34), (20, 5, 8, 34, .34), (0, 0, 12, 60, 0), (-9, 13, 8, 28, -.14), (12, 14, 8, 26, .16)): pico(c, x, y, w, h, PIED, i); c.l(AMB, [V(x, y) + rot((u, -v * h), i) for u, v in ((-3, .1), (2.4, .28), (-2, .5), (1, .78))], 2.4 + b, 4 if b > 0 else 3, brilla=True, dentro=PIED)
    motas(c, t, 34, AMB, 6)
@poder(190, 190, n=8, fps=20, una=True, r=70)
def estalagmita_revienta_golpe(c, k):  # estalla en esquirlas de piedra
    polvareda(c, k, 74, 15, ap=.9, tam=15); aro(c, k, 80, AMB, 3.4, 2); petalos(c, k, 76, PIED, 11, .26, 1, 0, 'cristal', 2, False); k < .7 and petalos(c, k, 56, AMB, 8, .3, 1, .3, 'cristal'); cascotes(c, 70, k, PIED, 13, 4, 7)
    if k < .4: chispa(c, 0, 0, 40 * (1 - k * 2), AMB, 4, .3); chispa(c, 0, 0, 26 * (1 - k * 2), AMB, 4, .3 + pi / 4)


# ═══ Terremoto ═══
def losa(c, x, y, w, h, a, R=TIE, grieta_=True):
    q = lambda u, v: V(x, y) + rot((u * w, -v * h), a); c.p(R, P(q(-1, 0), q(-.8, .7), q(-.1, 1), q(.7, .8), q(1, 0)), R=6, tex=.25)
    if grieta_: c.l(R, [q(0, .8), q(.2, .5), q(-.1, .2)], 1.4, 0, dentro=R)
@poder(84, 92, n=6, fps=11, forma='pie', paso=46)
def terremoto_2(c, t):  # losas más altas, con luz abajo
    k = sin(pi * t); y = -k * 9; c.p(INK, E(0, 20, 28, 8)); c.p(AMB_, E(0, 20, 20 + 3 * k, 4.4), tono=2 + (k > .6), linea=False, brilla=True)
    for x, w, h, a in ((-19, 9, 26, -.42), (19, 9, 24, .44), (-8, 12, 40, -.12), (9, 12, 46, .1)): losa(c, x, 21 + y * .6, w, h, a)
    for i in range(6): u = (t + i / 6) % 1; roca(c, (i - 2.5) * 10, -4 - 36 * sin(pi * u), 3.4, 3, TIE, i, n=6)
@poder(108, 124, n=6, fps=12, forma='pie', paso=56)
def terremoto_3(c, t):  # la tierra se parte en dos
    c.oy = MARGEN + 84; k = sin(pi * t); y = -k * 11; c.p(INK, E(0, 22, 38, 10)); c.p(AMB_, E(0, 22, 29 + 3 * k, 6), tono=3, linea=False, brilla=True)
    for i in range(3): u = (t + i / 3) % 1; c.p(POLVO, E((i - 1) * 26, 12 - 34 * u, 11 * (1 - u) + 2, 9 * (1 - u) + 2), R=7, tex=.25)
    for x, w, h, a, R in ((-29, 11, 36, -.5, PIED), (29, 11, 34, .52, PIED), (-14, 14, 58, -.2, PIED), (15, 14, 54, .22, PIED), (0, 14, 72, 0, PIED)): losa(c, x, 24 + y * .6, w, h, a, R, False); c.l(AMB_, [V(x, 24 + y * .6) + rot((u, -v * h), a) for u, v in ((0, .05), (3, .3), (-2, .52), (1, .76))], 2.2, 3, brilla=True, dentro=R)
    for i in range(7): u = (t + i / 7) % 1; roca(c, (i - 3) * 12, -10 - 50 * sin(pi * u), 4.6, 4, PIED, i, n=6)
@poder(68, 60, n=6, fps=11, forma='pie', paso=38)
def terremoto_replica(c, t):  # el segundo temblor: polvo y piedras que saltan
    k = sin(pi * t); c.p(POLVO, [E((i - 1.5) * 13, 12 - 3 * k * (i % 2), 9 + 2 * k, 7 + 2 * k) for i in range(4)], R=7, tex=.25)
    for i in range(5): u = (t + i / 5) % 1; roca(c, (i - 2) * 11, 8 - 26 * sin(pi * u), 5, 4.4, TIE, i, n=7)
@poder(64, 48, n=6, fps=8, tramo=1, ancho=30)
def terremoto_grietas(c, t):  # grieta con luz adentro
    f = lambda k, a, g: [(-38 + i * 7.6, a * (g + 6.5 * az(i % 9 if i not in (0, 1, 9, 10) else 0, k))) for i in range(11)]
    for g, R, tn in ((10, PIED, 2), (7.4, PIED, 1), (4.6, INK, 0)): c.p(R, P(*f(11, -1, g), *f(12, 1, g)[::-1]), linea=False, tono=tn)
    s = 1 + .25 * onda(t); c.p(AMB_, P(*[(x, y * .34 * s) for x, y in f(11, -1, 3)], *[(x, y * .34 * s) for x, y in f(12, 1, 3)][::-1]), linea=False, tono=2, brilla=True); c.p(AMB_, P(*[(x, y * .15 * s) for x, y in f(11, -1, 3)], *[(x, y * .15 * s) for x, y in f(12, 1, 3)][::-1]), linea=False, tono=4, brilla=True)
    for i in range(3): x = -20 + 19 * i; roca(c, x, (17 if i % 2 else -17) + 2 * az(i), 4.4, 3.6, TIE, i, n=6)
    for i in range(3): u = (t + i / 3) % 1; abs(-18 + i * 17) < 28 and c.d(-18 + i * 17, -14 * u, AMB_[4 if u < .5 else 2], 2, 2, True)
@poder(64, 60, n=6, fps=22, una=True)
def imp_tierra(c, k):
    c.p(POLVO, [E(-6 + (8 + 13 * k) * cos(a) * .8, (6 + 13 * k) * sin(a), 8.4 * (1.05 - k), 7 * (1.05 - k)) for a in (-1.1, -.3, .5, 1.2)], R=5, tex=.25, linea=False, alfa=int(min(255, 260 * (1.1 - k))))
    for i, (a, v, z) in enumerate(((-1.25, .9, 3), (-.7, 1.2, 4.6), (-.15, .8, 3.4), (.3, 1.25, 5), (.95, 1, 3.6), (1.4, 1.2, 2.6))): pedron(c, z * (1.12 - k), k * 5 + i, TIE, i, 6, *pol(3 + 22 * k * v, a, (-5, 0)))
    if k < .35: chispa(c, -3, 0, 13 * (1 - k * 2), AMB, 4, k)


# ═══ Cuchillas de metal ═══
@poder(64, 64, n=4, fps=20)
def cuchillas_metal_2(c, t):  # sierra de ocho dientes con filo azul
    a = -TAU / 8 * t; sierra(c, 21, 8, a, HIER); c.p(AZU, [E(0, 0, 11.4), ('-', E(0, 0, 8.4))], R=3, luz=.1); c.p(HIER, E(0, 0, 8.4), R=6)
    for i in range(4): c.p(INK, E(*pol(5, a * 2 + i * pi / 2), 1.5), tono=0, linea=False)
    c.p(ROJO, E(0, 0, 2.4), tono=3, brilla=True)
@poder(92, 92, n=4, fps=22)
def cuchillas_metal_3(c, t):  # estrella de cuatro hojas al rojo
    a = -TAU / 4 * t
    for i in range(4): b = a + i * pi / 2; c.p(ACER, T([pol(34, b + .5 + j * .1) for j in range(7)], 2, .4), tono=2, linea=False)
    for i in range(4):
        b = a + i * pi / 2 + pi / 4; c.p(AZU, P(pol(6, b - .8), pol(23, b + .2), pol(8, b + .7)), R=4, luz=.1)
    for i in range(4):
        b = a + i * pi / 2; c.p(HIER, B(pol(6, b - .9), pol(20, b - .42), pol(36, b + .3), pol(21, b + .22), pol(9, b + .8), n=4), R=6, luz=.05); c.p(CALIENTE, T([pol(19 + j * 4, b - .42 + j * .175) for j in range(5)], 1.5, .7), tono=2 if i % 2 else 3, linea=False, brilla=True)
    c.p(ORO, E(0, 0, 8.4), R=6, luz=.05); c.p(CALIENTE, E(0, 0, 4), tono=3, linea=False, brilla=True)


# ═══ Escudo de metal ═══
def placa(c, s, R=MET, Q=AZU, borde=5):
    q = lambda k: [(-16 * k, -17 * k), (0, -21 * k), (16 * k, -17 * k), (16 * k, 2 * k), (9 * k, 15 * k), (0, 22 * k), (-9 * k, 15 * k), (-16 * k, 2 * k)]; c.p(R, B(*q(s), n=3), R=7); f = s - borde / 18; c.p(Q, B(*q(f), n=3), R=8)
def destelllo(c, t, s, R=MET):
    if t < .5: x = t * 60 * s; c.p(R, P((-17 * s + x, -19 * s), (-12 * s + x, -19 * s), (-22 * s + x, 14 * s), (-27 * s + x, 14 * s)), tono=4, linea=False, dentro=[R, AZU, ORO])
@poder(84, 88, n=6, fps=8)
def escudo_metal_2(c, t):  # con púas en el borde
    for a in (-2.4, -1.57, -.74, -.05, 3.19, .7, 2.44): p = pol(20, a) * V(.95, 1.05); tachuela(c, p, a, 12, 4.4)
    placa(c, 1.22); c.p(ORO, [C((0, -15), (0, 16), 2.2), C((-11, -3), (11, -3), 2.2)], R=2.4, luz=.05); c.p(ROJO, E(0, -3, 4.6), R=4, luz=.1, brilla=True); destelllo(c, t, 1.2)
@poder(112, 112, n=6, fps=8)
def escudo_metal_3(c, t):  # cara de león
    for i in range(9): a = -pi / 2 + (i - 4) * .5; tachuela(c, pol(25, a) * V(1, 1.02), a, 17 if i % 2 == 0 else 12, 5.4, ORO if i % 2 == 0 else MET)
    placa(c, 1.62, ORO, MET, 5); M = R5('5a2c08 a05c14 dc9830 ffd878 fff4c8')
    for i in range(11): a = TAU * i / 11 - pi / 2; c.p(M, P(pol(9, a - .34), pol(20 + 2 * (i % 2), a), pol(9, a + .34)), R=4, luz=-.05)
    c.p(ORO, B((-11, -9), (0, -12), (11, -9), (12, 3), (6, 13), (0, 15), (-6, 13), (-12, 3)), R=9, luz=.06); g = 4 if onda(t * 2) > -.3 else 3
    for l in (-1, 1): c.p(INK, P((l * 2.6, -1), (l * 9.4, -5.4), (l * 8.4, 1)), tono=0, linea=False); c.p(CALIENTE, P((l * 4, -1), (l * 8.6, -4), (l * 7.6, .4)), tono=g, linea=False, brilla=True); c.l(M, [(l * 2, -5), (l * 10, -8)], 2, 0)
    c.p(INK, P((-3.4, 4), (3.4, 4), (0, 7)), tono=0, linea=False); c.p(INK, E(0, 11, 5, 2.6), tono=0, linea=False); colmillos(c, 0, 9, 4.4, 3, 3.4); destelllo(c, t, 1.5)
@poder(56, 32, n=4)
def escudo_metal_bloquea(c, t):  # el disparo que vuelve, hecho una punta de acero
    for l in (-1, 0, 1): c.p(ACER, T([(-24 + 5 * j, l * (5 - j * .6) + onda(-t, j * .2 + l * .3)) for j in range(5)], .5, 2.6), tono=2 + (l == 0), linea=False, brilla=True)
    c.p(MET, P((21, 0), (4, -6.4), (-6, -4), (-2, 0), (-6, 4), (4, 6.4)), R=4, luz=.1); c.p(MET, P((19, 0), (4, -4.6), (0, 0)), tono=4, linea=False)
@poder(232, 232, n=9, fps=13, una=True, r=100)
def escudo_metal_embiste(c, k):  # corona de púas que sale y vuelve
    f = sin(pi * min(1, .12 + k * .88)); r = 34 + 62 * f; aro(c, k, 100, MET, 3, 2)
    for i in range(16): a = TAU * i / 16 + k * 1.6; L_ = (24 if i % 2 else 16) * f + 2; i % 2 and c.p(ACER, T([pol(r - 10 - j * 8, a - j * .03) for j in range(4)], 2.2 * f + .3, .3), tono=3, linea=False, brilla=True); tachuela(c, pol(r, a), a, L_, 6 * f + .8, MET if i % 2 else AZU)
@poder(64, 60, n=6, fps=22, una=True)
def imp_metal(c, k):
    for i in range(9): a = -1.3 + 2.6 * i / 8; d = 5 + 21 * k * (.6 + .6 * az(i)); l = 9 * (1.05 - k) * (.6 + .6 * az(i, 2)); c.p(CHISP, C(pol(d, a, (-5, 0)), pol(d + l, a, (-5, 0)), 1.5 * (1.1 - k), .4), tono=4 if i % 3 else 3, linea=False, brilla=True)
    k < .6 and chispa(c, -3, 0, 15 * (1 - k), CHISP, 4, k); k < .5 and chispa(c, -3, 0, 10 * (1 - k), MET, 4, k + pi / 4)


# ═══ Clavos ═══
@poder(84, 72, n=6, fps=6)
def clavos_2(c, t):  # cepo con dos filas de púas
    c.p(MET, E(0, 8, 29, 13), R=7, luz=-.15); c.p(INK, E(0, 7, 21, 8), linea=False)
    for i in range(9): a = pi + pi * i / 8; p = V(27 * cos(a), 7 + 11 * sin(a)); pico(c, *p, 3.6, 13, MET, .5 * cos(a), 0)
    for x, h, i in ((-10, 17, -.14), (10, 17, .14), (0, 24, 0)): pico(c, x, 12, 4.4, h, AZU, i, 0)
    for i in range(8): a = pi * (i + .5) / 8; p = V(27 * cos(a), 9 + 11 * sin(a)); pico(c, *p, 3.6, 14, MET, .5 * cos(a), 0)
    b = t < .5; c.p(ROJO, E(0, 21, 3.4), tono=3 if b else 1, brilla=b)
@poder(100, 88, n=6, fps=8)
def clavos_3(c, t):  # erizo de acero con el núcleo encendido
    b = .5 + .5 * onda(t * 2); c.p(INK, E(0, 14, 33, 11), linea=False, alfa=140)
    for i in range(10): a = pi + pi * (i + .5) / 10; tachuela(c, V(20 * cos(a), 4 + 15 * sin(a)), math.atan2(sin(a), cos(a)), 19 if i % 2 else 13, 4.6, MET if i % 2 else AZU)
    c.p(MET, E(0, 4, 24, 19), R=14, luz=-.05); c.p(AZU, [E(0, 4, 17, 13.4), ('-', E(0, 4, 13.4, 10.4))], R=3); c.p(CALIENTE, E(0, 4, 11 + b, 8.4 + b), R=8, luz=.1 + .2 * b, brilla=True); c.p(CALIENTE, E(0, 3, 5 + b, 4), tono=4, linea=False, brilla=True)
    for i in range(9): a = pi * (i + .5) / 9; tachuela(c, V(21 * cos(a), 5 + 15 * sin(a)), math.atan2(sin(a) * .8, cos(a)), 18 if i % 2 else 13, 4.6, MET)
def pua_golpe(c, k, r, n, sem=0, R=MET, g=1.):
    f = min(1, .3 + k * 1.1); z = (1.1 - k * .6) * g
    for i in range(n): a = TAU * i / n + .1 + sem; p = pol(r * f * (.9 + .16 * az(i, sem)), a); k < .75 and c.p(CHISP, T([pol(r * f - 46 * g, a), pol(r * f - 20 * g, a)], .5, 2 * g), tono=3, linea=False, brilla=True); c.p(R, P(p + rot((-20, -5), a) * z, p + rot((14, 0), a) * z, p + rot((-20, 5), a) * z), R=4, luz=.1)
@poder(240, 240, n=7, fps=17, una=True)
def clavos_2_golpe(c, k): aro(c, k, 98, CHISP, 4, 2); k < .6 and explosion(c, 56, k * 1.1, FUE, None, 2); pua_golpe(c, k, 94, 16)
@poder(280, 280, n=8, fps=18, una=True)
def clavos_3_golpe(c, k):
    aro(c, k, 118, CHISP, 5, 2); k > .15 and aro(c, (k - .15) / .85, 92, ACER, 4, 2); k > .2 and polvareda(c, k, 76, 15, HUMO, .9, 17, sube=0); k < .65 and explosion(c, 70, k * 1.1, FUE, None, 5); pua_golpe(c, k, 82, 10, .3, AZU); pua_golpe(c, k, 112, 18, 0, MET, 1.15)
@poder(44, 20, n=4)
def clavos_metralla(c, t): c.p(CHISP, T([(-19, onda(t)), (-6, 0)], .5, 2), tono=3, linea=False, brilla=True); c.p(MET, P((17, 0), (-5, -3), (-5, 3)), R=2, luz=.1); c.p(MET, C((-6, -4), (-6, 4), 1.5), R=2)
@poder(56, 52, n=6, fps=8)
def clavos_rearma(c, t):  # abrojo de cuatro puntas
    b = t < .5; c.p(INK, E(0, 11, 17, 5), linea=False, alfa=140)
    for a, l in ((-2.75, 18), (-.4, 18), (2.3, 13), (.85, 13), (-1.57, 21)): tachuela(c, (0, 2), a, l, 4.4)
    c.p(MET, E(0, 2, 7), R=6); c.p(ROJO, E(0, 2, 3), tono=3 if b else 1, brilla=b)


# ═══ Tormenta de arena ═══
def restos(c, r, t, n, h, sem, adelante):
    """Huesos y piedras que la tormenta arrastra."""
    for i in range(n):
        a = TAU * (t + az(i, sem)) + i * 2.4; u = .1 + .8 * az(i, sem + 2)
        if (sin(a) > 0) != adelante: continue
        w = r * (.62 + .5 * u); p = V(w * cos(a), r * .4 - u * h + w * .24 * sin(a)); hueso(c, *p, 6, a * 3 + i, 1.6) if i % 2 else roca(c, *p, 5 + 2 * az(i, sem + 4), 4 + 1.6 * az(i, sem + 5), PIED, i, n=6)
@poder(204, 206, n=8, fps=14)
def tormenta_arena_2(c, t, r=70):  # arrastra huesos y piedras
    restos(c, r, t, 11, 92, 3, False); falda(c, r * 1.12, t, SIM, 10, .44, 12); embudo(c, r, t, ARE, 94, 8, .22, base=.5); falda(c, r * .95, -t, ARE, 7, .54, 9); restos(c, r, t, 11, 92, 3, True)
    for i in range(8): a = TAU * (t + i / 8); c.p(ARE, E(80 * cos(a), -40 + i * 11 + 12 * sin(a), 2.8), tono=4, linea=False)
@poder(250, 246, n=8, fps=13)
def tormenta_arena_3(c, t, r=70):  # genio de la tormenta
    k = onda(t); restos(c, r * 1.1, t, 10, 70, 7, False); falda(c, r * 1.25, t, SIM, 12, .46, 13); embudo(c, r * .94, t, SIM, 66, 6, .2, base=.62); y = -44 + 2 * k
    for l in (-1, 1):  # brazos de arena con garras
        m = V(l * (92 + 4 * onda(t, .25 * l)), y + 26 - 8 * onda(t, .1 + .25 * l)); q = curva((l * 40, y + 6), (l * 86, y - 26), m, 9); c.p(SIM, T(q, 17, 10), R=12, tex=.22)
        for j in range(4): a = math.atan2(1, l * .5) + (j - 1.5) * .42; c.p(ARE, P(m + rot((4, -4), a), m + rot((21, 0), a), m + rot((4, 4), a)), R=3, luz=.1)
    c.p(SIM, B((-52, y + 24), (-46, y - 6), (-24, y - 32), (-30, y - 58), (-8, y - 42), (0, y - 50), (8, y - 42), (30, y - 58), (24, y - 32), (46, y - 6), (52, y + 24), (0, y + 38)), R=22, tex=.22)
    for i in range(3): a0 = TAU * (t + i / 3); c.p(ARE, T([(50 * cos(a0 + j * .2), y + 26 + 11 * sin(a0 + j * .2)) for j in range(8)], .8, 3.4), linea=False, tono=3)
    for l in (-1, 1): c.p(HOYO, P((l * 5, y - 14), (l * 27, y - 27), (l * 24, y - 10), (l * 11, y - 6)), tono=0, linea=False); c.p(AMB, P((l * 9, y - 14), (l * 24, y - 23), (l * 21, y - 12), (l * 12, y - 9)), tono=3 + (k > 0), linea=False, brilla=True)
    c.p(HOYO, B((-22, y + 4), (0, y - 1), (22, y + 4), (13, y + 19 + 2 * k), (0, y + 23 + 2 * k), (-13, y + 19 + 2 * k)), tono=0, linea=False); c.p(AMB, E(0, y + 15 + k, 11, 5), tono=2, linea=False, brilla=True)
    for x in (-14, -5, 5, 14): c.p(ARE, P((x - 4, y + 2), (x + 4, y + 2), (x, y + 11)), tono=4, linea=False)
    restos(c, r * 1.1, t, 10, 70, 7, True)


# ═══ Arenas movedizas ═══
def remolino(c, r, t, R, brazos=3, vueltas=5., hondo=4.4, sem=1):
    x, y, a, d = disco(c, r, sem=sem); g = S_(a * brazos + np.log(d + .06) * vueltas + TAU * t); v = 2.6 + g * .8 - (1 - d) ** 3 * hondo + ruidoso(x, y, 3) * .5; campo(c, R, np.where(d > .93, 3.4, v), d < 1); c.contorno()
@poder(196, 196, n=6, fps=9)
def arenas_movedizas_2(c, t, r=80):  # con un esqueleto medio hundido
    remolino(c, r * 1.03, t, ARE, 4, 6)
    for i in range(4): x = -34 + i * 11; h = 21 - abs(i - 1.4) * 4; c.p(HUESO, T(curva((x, 34), (x - 9, 34 - h), (x + 5, 34 - h * 1.5)), 2.6, 1.2), R=2, luz=.05)
    c.p(HUESO, T([(-42, 35), (6, 35)], 2.4, 2.4), R=2); craneo(c, 22, 27, 11, HUESO, INK); hueso(c, 34, -30, 11, .7, 2.4); hueso(c, -38, -26, 9, -.5, 2.2)
    for i in range(5): u = (t + i / 5) % 1; c.p(ARE, E(*pol(68 * (1 - u) + 12, i * 1.26 + u * 2), 4 * (1 - u) + 1), R=3)
@poder(212, 212, n=8, fps=9)
def arenas_movedizas_3(c, t, r=80):  # en el fondo espera una hormiga león
    remolino(c, r * 1.05, t * 1, SIM, 5, 7, 5.4, 3); k = .5 + .5 * onda(t); c.p(HOYO, E(0, 2, 33, 28), R=16, luz=-.35, linea=False); Q = R5('240c08 5a1e10 a03c1c d87038 ffc088')
    for i in range(6): a = pi * (.12 + .152 * i); c.p(Q, T(curva(pol(17, a), pol(31, a - .2), pol(39 + 2 * onda(t, i * .2), a + .12)), 3.4, 1.2), R=2.4)
    c.p(Q, E(0, 13, 19, 16), R=12, tex=.15); c.p(Q, E(0, 0, 16, 12), R=10, luz=.05)
    for l in (-1, 1):
        o = .5 * k; q = lambda x, y: V(l * 8, -6) + rot((l * x, y), l * -o * .5); c.p(DIENTE, T([q(0, 0), q(17, -7), q(25, -23), q(17, -38), q(6, -43)], 6.4, 1.6), R=5, luz=-.05)
        for x, y in ((21, -14), (22, -27)): c.p(DIENTE, P(q(x + 1, y - 4), q(x - 9, y - 1), q(x + 1, y + 4)), R=2, tono=3)
        c.p(ROJO, E(l * 9, 1, 3.6, 3), tono=3, brilla=True)
    for i in range(6): u = (t + i / 6) % 1; c.p(ARE, E(*pol(44 * (1 - u) + 34, i * 1.05 + u * 2), 4.4 * (1 - u) + 1), R=3)
@poder(212, 212, n=9, fps=18, una=True, r=80)
def arenas_movedizas_derrumbe(c, k, r=80):  # la arena se cierra y salta
    d = 1 - min(1, k * 2.2)
    if d > .02: x, y, a, q = disco(c, r, sem=1); campo(c, SIM, 2.8 - (1 - q) * 2 + ruidoso(x, y, 3), (q < 1) & (q > 1 - d * 0 - min(1, k * 2.6 + .12))); c.contorno()
    if k > .22:
        u = (k - .22) / .78; polvareda(c, u, 92, 18, ARE, .9, 19, sube=0); g = max(0, 1 - u * 1.05)
        for i in range(9): a = TAU * i / 9; d = 12 + 34 * u; z = (19 - 5 * (i % 2)) * g; z > 1.5 and c.p(ARE, E(cos(a) * d, sin(a) * d * .6 - 46 * sin(pi * min(1, u * 1.1)) * (.55 + .45 * az(i)), z, z * .85), R=9, tex=.28)
        cascotes(c, 82, u, SIM, 13, 4, 7, .9); [hueso(c, cos(a) * 70 * u, sin(a) * 40 * u - 62 * sin(pi * u), 8 * (1.1 - u), a + u * 9, 2) for a in (.6, 2.2, 3.9, 5.4)]


# ═══ Dunas ═══
@poder(92, 100, forma='radial', paso=50)
def dunas_2(c, t): corrida(c, -17, cresta, 48, 15, SIM, (t + .5) % 1, rulo=.7); cresta(c, 60, 23, ARE, t, rulo=1)  # doble duna
@poder(132, 128, n=8, forma='radial', paso=66)
def dunas_3(c, t):  # la ola de arena trae una cobra
    corrida(c, -30, cresta, 66, 20, SIM, (t + .5) % 1, rulo=.8); corrida(c, -14, cresta, 80, 28, ARE, t, rulo=1.1); k = onda(t); q = [(-22, 5 * onda(t, .5)), (-6, -4 * onda(t, .35)), (10, 3 * onda(t, .2)), (26, 0)]
    c.p(SIM, T(q, 9, 7), R=7, tex=.12); c.p(SIM, B((44, 0), (32, -13 - k), (14, -21 - k), (0, -12), (-6, 0), (0, 12), (14, 21 + k), (32, 13 + k)), R=9, luz=.05)
    for l in (-1, 1): c.p(ORO, B((24, l * 6), (16, l * 15), (6, l * 11), (12, l * 6)), R=3, luz=.1); c.p(HOYO, E(15, l * 10, 2.4, 1.7), tono=0, linea=False)
    c.p(ARE, B((53, 0), (45, -8), (30, -7), (24, 0), (30, 7), (45, 8)), R=7, luz=.08); u = 6 + 4 * max(0, onda(t * 2))
    for l in (-1, 1): c.p(ROJO, E(42, l * 5, 2.4), tono=3, brilla=True); c.l(ROJO, [(52, 0), (52 + u * .6, 0), (52 + u, l * 2.6)], 1.4, 3)
@poder(120, 108, n=6, fps=6, r=48)
def dunas_medanos(c, t, r=48):  # lomada de arena con las rayas del viento
    c.p(SIM, B(*[pol(r * (.95 + .08 * (az(i, 5) - .5) * 2), TAU * i / 16) * V(1, .84) for i in range(16)], n=3), R=14, tex=.2, luz=-.12); c.p(DUNA, B((-40, 8), (-24, -20), (6, -31), (34, -14), (41, 8), (18, 6), (0, 14), (-20, 8)), R=16, tex=.16, linea=False, luz=.08)
    for i in range(5): y = -17 + i * 10; w = 35 - abs(i - 2) * 6; q = [(x, y + 3.4 * sin(x * .16 + i * 1.4 + TAU * t * 0) - 4 * (1 - (x / 40) ** 2)) for x in np.linspace(-w, w, 12)]; c.l(DUNA, q, 1.5, 1, dentro=[DUNA, SIM])
    for i in range(6): u = (t + i / 6) % 1; c.d(-40 + 80 * u, -12 - 14 * sin(pi * u) + 9 * az(i), ARE[4], 2, 1)
@poder(230, 226, n=12, fps=15, una=True, r=75)
def dunas_gusano(c, k):  # gusano acorazado: sale con las fauces abiertas, muerde y se vuelve a enterrar
    c.oy = MARGEN + 160; sube = 1 - (1 - min(1, k / .24)) ** 2 if k < .62 else max(0, 1 - ((k - .62) / .32) ** 2); ab = min(1, max(0, (k - .1) * 7)) if k < .44 else max(0, 1 - (k - .44) * 8); Q = R5('24140c 5a3a20 94682c d0a050 f8e0a0')
    polvareda(c, min(1, k * 1.2), 92, 16, ARE, .42, 17); s = min(1, k * 5 + .3) * (1 if k < .8 else max(0, 1 - (k - .8) * 4)); c.p(HOYO, E(0, 6, 56 * s, 22 * s), R=8, luz=-.2)
    if sube > .06:
        cab = V(-6 + 14 * sin(k * 7), 10 - 104 * sube); q = curva((8, 12), (34 * sube, 10 - 62 * sube), cab, 9)
        for j in range(8):  # anillos con espinas a los costados
            p, w = q[j], 33 - j * .8
            for l in (-1, 1): c.p(DIENTE, P(p + V(l * (w - 5), -6), p + V(l * (w + 13), -11), p + V(l * (w - 4), 4)), R=3, luz=-.05)
            c.p(Q, E(*p, w, 15), R=13, tex=.2, luz=-.04 + .02 * j)
        x, y = cab; R_ = 34
        for i in range(6):  # mandíbulas en flor, que se cierran en punta
            a = TAU * i / 6 - pi / 2 + .26; l = R_ + 28 * ab; u = V(-sin(a), cos(a) * .8); b_ = V(cos(a) * R_ * .78, sin(a) * R_ * .62); e = V(cos(a) * l, sin(a) * l * .8) * (.25 + .75 * ab) + V(0, -26 * (1 - ab))
            c.p(Q, B(cab + b_ - u * 15, cab + (b_ + e) / 2 * 1.06 - u * 13, cab + e, cab + (b_ + e) / 2 * 1.06 + u * 13, cab + b_ + u * 15, n=4), R=8, tex=.15, luz=.04)
        c.p(Q, E(x, y, R_, R_ * .8), R=9, luz=.05)
        if ab > .1:
            c.p(CARNE, E(x, y, R_ * .84 * (.5 + .5 * ab), R_ * .66 * (.5 + .5 * ab)), R=8, luz=-.3); c.p(HOYO, E(x, y + 2, 15 * ab, 11 * ab), tono=0, linea=False)
            for i in range(12): a = TAU * i / 12; o = V(cos(a) * R_ * .8, sin(a) * R_ * .62) * (.5 + .5 * ab); u = V(-sin(a) * 4.6, cos(a) * 3.4); c.p(DIENTE, P(cab + o + u, cab + o * .52, cab + o - u), R=2, tono=3)
        else: [c.p(DIENTE, P(cab + V(j * 8 - 4, -8 + abs(j) * 3), cab + V(j * 8 + 4, -8 + abs(j) * 3), cab + V(j * 8, 5 + abs(j) * 2)), R=2, tono=3) for j in range(-2, 3)]
    c.p(ARE, [E(cos(a) * 53 * s, 9 + sin(a) * 17 * s, 14 * s, 10 * s) for a in np.linspace(.1, pi - .1, 7)], R=8, tex=.25) if s > .1 else None; cascotes(c, 84, k, ARE, 13, 3, 6, 1.1)
@poder(64, 60, n=6, fps=22, una=True)
def imp_arena(c, k):
    c.p(ARE, [E(-6 + (6 + 17 * k * v) * cos(a), (5 + 17 * k * v) * sin(a), z * (1.08 - k), z * .85 * (1.08 - k)) for a, v, z in ((-1.2, .9, 6), (-.5, 1.1, 8), (.2, .8, 7), (.75, 1.15, 8), (1.35, .9, 5))], R=5, tex=.28, linea=False, alfa=int(min(255, 270 * (1.1 - k))))
    for i in range(10): a = -1.5 + 3 * az(i); d = 6 + 24 * k * (.5 + .7 * az(i, 2)); z = 2 if k < .6 else 1; c.d(cos(a) * d - 5, sin(a) * d, ARE[4 if i % 2 else 3], z, z)


# ═══ Charco de lava ═══
CORZ = R5('1c0a0c 3c1818 6a2a20 a04428 d87038')
def lago(c, r, t, borde, calor, manto, sem=2, corte=.42):
    x, y, a, d = disco(c, r, .06, sem=sem); q = ruidoso(x, y, 1.5, t, 1); campo(c, FUE, calor + q * 1.6 + (1 - d) * manto, d < 1, True); campo(c, CORZ, 1.8 + q, (d < 1) & (d > borde + .05 * S_(a * 7)), False)
    z = ruidoso(x, y, 2.6, 0, 5); campo(c, CORZ, 1.4 + z * 1.5, (d < borde - .02) & (z > corte) & (d > .3), False); c.contorno()
@poder(150, 146, n=6, fps=8)
def charco_lava_2(c, t, r=55):  # orilla en llamas y placas de piedra
    lago(c, r * 1.05, t, .86, 1.7, .7)
    for i in range(11): a = TAU * i / 11 + .2; p = pol(r * .98, a); sin(a) < .2 and llama(c, *p, 5, 17 + 5 * onda(t, i * .31), t + i * .29)
    for i in range(5): u = (t + i / 5) % 1; p = pol(10 + 28 * az(i), TAU * i / 5 + .5); c.p(FUE, E(*p, 7 * u + .6), R=4, luz=.12, brilla=True) if u < .8 else [c.d(*pol(8, j * 1.57 + .5, p), CAL[4], 2, 2, True) for j in range(4)]
    for i in range(11): a = TAU * i / 11 + .2; p = pol(r * .98, a); sin(a) >= .2 and llama(c, *p, 5, 17 + 5 * onda(t, i * .31), t + i * .29)
    motas(c, t, r, CAL, 6)
@poder(190, 190, n=8, fps=10)
def charco_lava_3(c, t, r=55):  # caldera: remolino blanco en el centro y arcos de fuego
    x, y, a, d = disco(c, r * 1.12, .05, sem=6); g = S_(a * 3 + np.log(d + .08) * 4.6 + TAU * t); campo(c, FUE, 1.25 + g * .8 + (1 - d) * 2.1, d < 1, True); campo(c, CORZ, 1.7 + ruidoso(x, y, 2) * 1.2, (d < 1) & (d > .88 + .05 * S_(a * 7)), False); c.contorno()
    for i in range(4): u = (t + i / 4) % 1; p = pol(r * .72 * (1 - .5 * u), TAU * i / 4 + u * 1.5); roca(c, *p, 9 * (1 - u * .7), 6.6 * (1 - u * .7), CORZ, i, n=7)
    c.p(CAL, E(0, 2, 13 + 2 * onda(t), 10 + 2 * onda(t)), R=11, luz=.05, linea=False, brilla=True)
    for i in range(9): b = TAU * i / 9; p = pol(r * 1.06, b); llama(c, *p, 6.4, 24 + 7 * onda(t, i * .31), t + i * .29)
    for i in range(3):  # goterones que saltan de una orilla a otra
        b = TAU * i / 3 + .6; u = (t + i / 3) % 1; p, q = pol(r * .85, b), pol(r * .85, b + 1.6); L_ = curva(p, (p + q) / 2 + V(0, -70), q, 21)
        for j in range(3): n = int(20 * u * 1.15) - j * 2; 0 < n < 20 and gota(c, *L_[n], (6.6, 4.4, 2.8)[j], CAL if j == 0 else FUE, math.atan2(*(L_[n + 1] - L_[n - 1])[::-1]), l=2.3)
    motas(c, t, r, CAL, 9, alto=40)
def goterones(c, k, r, n=8, sem=0, tam=5., alto=.9):
    """Lava que salta en arco."""
    for i in range(n):
        a = TAU * (i + az(i, sem) * .7) / n; d = r * (.2 + .85 * k) * (.75 + .3 * az(i, sem + 1)); h = sin(pi * min(1, k * 1.05)) * r * alto * (.5 + .6 * az(i, sem + 2)); z = tam * (.6 + .6 * az(i, sem + 3)) * (1.05 - k * .7)
        z > .7 and gota(c, cos(a) * d, sin(a) * d * .7 - h, z, CAL if i % 3 == 0 else FUE, math.atan2(sin(a) * .7 + (k - .5) * 1.6, cos(a)), l=1.8)
@poder(40, 40, n=4, fps=12)
def charco_lava_salpica(c, t): c.p(FUE, E(0, 0, 7.6 + .6 * onda(t), 7.6 - .6 * onda(t)), R=6, luz=.12, brilla=True); c.p(CAL, E(1, -1, 4), tono=4, linea=False, brilla=True); [c.p(FUE, E(*pol(12, TAU * (t + i / 3)), 2.2), R=2, tono=3, brilla=True) for i in range(3)]
@poder(84, 76, n=6, fps=20, una=True, r=26)
def charco_lava_salpica_golpe(c, k): e = min(1, .4 + k * 1.4); k < .8 and c.p(FUE, E(0, 4, 26 * e, 17 * e * (1 - k * .3)), R=6, luz=.1 - k * .3, brilla=True); k < .5 and c.p(CAL, E(0, 3, 15 * e, 9 * e), tono=4, linea=False, brilla=True); goterones(c, k, 28, 8, 2, 4.6)
@poder(200, 236, n=9, fps=16, una=True, r=70)
def charco_lava_geiser(c, k):  # columna de lava
    c.oy = MARGEN + 158; g = crece(k, .24); e = min(1, .4 + k * 1.4); aro(c, k, 80, FUE, 5, 2, .5); k < .85 and c.p(FUE, E(0, 6, 62 * e * (1 - k * .3), 26 * e * (1 - k * .3)), R=9, luz=-k * .3, brilla=True)
    if g > .05:
        for x, a, h, i in ((-13, 11, 84, -.42), (13, 11, 88, .44), (-7, 14, 118, -.16), (7, 14, 124, .18), (0, 18, 150, 0)): llama(c, x, 6, a, h * g, k * 2 + x * .03, inc=i)
        for x, a, h, i in ((-5, 8, 76, -.18), (5, 8, 80, .2), (0, 10, 112, 0)): llama(c, x, 6, a, h * g, k * 2 + .4 + x * .03, CAL, inc=i)
    goterones(c, k, 74, 13, 3, 7, 1.3)


# ═══ Erupción ═══
def monte(c, w, h, R=CORZ, boca=.5, g=1.):
    """Cono con el cráter encendido y ríos de lava."""
    c.p(R, B((-w, 16), (-w * boca, -h), (w * boca, -h), (w, 16), (0, 26)), R=14, tex=.28)
    for x, d in ((-.3, -.52), (.1, .06), (.34, .62)): c.p(FUE, T([(x * w * boca * 1.6, -h + 2), ((x * boca * 1.2 + d * .3) * w, -h * .4), (d * w * .96, 12)], 4.4 * g + .4, 2.4 * g + .4), R=3, luz=.1, linea=False, brilla=True, dentro=R)
    c.p(FUE, E(0, -h, w * boca, w * boca * .32), tono=2, brilla=True); c.p(CAL, E(0, -h, w * boca * .66, w * boca * .2), tono=4, linea=False, brilla=True)
@poder(250, 290, n=9, fps=16, una=True)
def erupcion_2_golpe(c, k):  # cráter que escupe tres chorros
    c.oy = MARGEN + 216; g = crece(k, .3); aro(c, k, 104, FUE, 6, 2, .45); monte(c, 58 * min(1, .4 + k * 4), 22 * min(1, .3 + k * 4), g=g)
    if g > .05:
        for x, a, h, i in ((-13, 13, 122, -.34), (13, 13, 126, .36), (-5, 16, 150, -.12), (4, 19, 178, .06)): llama(c, x, -18, a, h * g, k * 2 + x * .03, inc=i)
        for x, a, h, i in ((-4, 9, 92, -.2), (5, 11, 124, .1)): llama(c, x, -18, a, h * g, k * 2 + .4 + x * .03, CAL, inc=i)
    goterones(c, k, 104, 15, 4, 8, 1.35); cascotes(c, 92, k, CORZ, 9, 6, 6, 1.1)
@poder(300, 350, n=10, fps=16, una=True)
def erupcion_3_golpe(c, k):  # nace un volcán, con nube de ceniza y rayos
    c.oy = MARGEN + 270; g = crece(k, .28); n = min(1, k * 3); aro(c, k, 126, FUE, 7, 2, .45); y = -212 * (.55 + .45 * n)
    if k > .1:
        m = (1 if k < .75 else 1 - (k - .75) * 2.6)
        if m > .3: c.p(HUMO, [E((i - 3.5) * 27 * n, y + 16 * sin(i * 2.1) - 10 * k, (30 + 9 * az(i)) * m * n, (25 + 7 * az(i, 2)) * m * n) for i in range(8)], R=20, tex=.24, luz=-.12); c.p(FUE, [E((i - 1.5) * 26 * n, y + 17, 17 * m * g, 9 * m * g) for i in range(4)], R=9, luz=-.1, linea=False, brilla=True, dentro=HUMO)
    monte(c, 78 * min(1, .4 + k * 4), 40 * min(1, .3 + k * 4), boca=.42, g=g)
    if g > .05:
        for x, a, h, i in ((-17, 15, 136, -.44), (17, 15, 140, .46), (-7, 18, 172, -.18), (7, 18, 176, .2), (0, 23, 208, 0)): llama(c, x, -36, a, h * g, k * 2 + x * .03, inc=i)
        for x, a, h, i in ((-6, 10, 112, -.22), (6, 10, 116, .24), (0, 14, 160, 0)): llama(c, x, -36, a, h * g, k * 2 + .4 + x * .03, CAL, inc=i)
    if .15 < k < .7: j = int(k * 10); [rayo(c, [(l * 60, y + 14), (l * (70 + 14 * az(j, l + 2)), y + 58), (l * (50 + 24 * az(j, l + 5)), y + 104)], 2.6, RAY, j * 3 + l, 8) for l in (-1, 1) if (j + l) % 3]
    goterones(c, k, 126, 18, 4, 9, 1.4); cascotes(c, 116, k, CORZ, 11, 6, 8, 1.1)
@poder(44, 44, n=4, fps=12)
def erupcion_bombas(c, t):  # bomba de lava con corteza
    for i in range(4): llama(c, *pol(6, i * TAU / 4 + .4), 4.4, 13 + 3 * onda(t, i * .3), t + i * .3, inc=i * TAU / 4 + .4 + pi / 2)
    roca(c, 0, 0, 9, 8.4, CORZ, 3, n=7); [c.l(CAL, q, 2, 3, brilla=True, dentro=CORZ) for q in ([(-6, -1), (0, 1), (3, 7)], [(0, 1), (4, -5)])]
@poder(104, 100, n=7, fps=20, una=True, r=34)
def erupcion_bombas_golpe(c, k): k < .85 and petalos(c, k, 40, FUE, 9, .36); k < .6 and petalos(c, k, 28, CAL, 7, .36, 1, .3); goterones(c, k, 36, 7, 6, 4.4); cascotes(c, 32, k, CORZ, 6, 3, 4)
@poder(96, 110, n=8, fps=10, r=32)
def erupcion_volcan(c, t):  # volcancito que humea
    c.oy = MARGEN + 76
    for i in range(4): u = (t + i / 4) % 1; z = 5 + 9 * u; u < .86 and c.p(HUMO, E(7 * sin(i * 2 + u * 3), -36 - 34 * u, z * (1.1 - u * .6), z * .85 * (1.1 - u * .6)), R=6, tex=.2, alfa=int(235 * (1 - u * .6)))
    c.p(CORZ, E(0, 15, 37, 11), R=6, luz=-.15, tex=.3); monte(c, 31, 26, boca=.42, g=.8 + .3 * onda(t)); [llama(c, x, -24, w, h + 5 * onda(t, x * .1), t + x * .07) for x, w, h in ((-5, 4.4, 17), (5, 4.4, 18), (0, 5.6, 26))]
    for i in range(4): u = (t + i / 4) % 1; a = (az(i, 2) - .5) * 2.4; c.p(FUE, E(a * 26 * u, -28 - 26 * sin(pi * u) + 34 * u, 2.6 * (1.1 - u)), tono=3, linea=False, brilla=True)


# ═══ Río de lava ═══
@poder(64, 60, n=8, fps=12, tramo=1)
def rio_de_lava_2(c, t):  # con lenguas de fuego a los costados
    for l in (-1, 1):
        for i in range(4): x = lado(c, i * 16 + 8 * (l > 0) + t * 64); u = 1 - abs(x) / 32; llama(c, x - 5, l * 11, 5 * min(1, u * 3), 14 + 4 * onda(t, i * .3), t + i * .3, inc=pi / 2 + l * .75) if abs(x) < 26 else None
    haz(c, 32, t, FUE, .16, .14)
    for i in range(3): x = lado(c, i * 21 + 4 + t * 64); abs(x) < 25 and roca(c, x, (az(i, 6) - .5) * 15, 5.6, 4.2, CORZ, i, n=6)
@poder(80, 76, n=8, fps=14, tramo=1)
def rio_de_lava_3(c, t):  # corriente al blanco entre dos orillas de piedra
    for l in (-1, 1):
        for i in range(5): x = lado(c, i * 16 + 8 * (l > 0) + t * 80); abs(x) < 33 and llama(c, x - 6, l * 15, 6, 20 + 5 * onda(t, i * .3), t + i * .3, inc=pi / 2 + l * .7)
    haz(c, 42, t, FUE, .1, .12); haz(c, 23, (t * 2) % 1, CAL, .45, .2)
    for l in (-1, 1):
        for i in range(4): x = lado(c, i * 20 + 7 * l + t * 80); abs(x) < 32 and roca(c, x, l * (16 + 2 * az(i, 6)), 7, 5, CORZ, i, n=7)
    for i in range(4): x = lado(c, i * 20 + t * 160); abs(x) < 34 and c.d(x, (az(i, 9) - .5) * 14, CAL[4], 4, 2, True)
for n_, R_, w_ in (('rio_de_lava_2', FUE, 28), ('rio_de_lava_3', CAL, 34)): G_[n_ + '_punta'] = dict(f=punta(R_, w_), w=int(w_ * 2.6), h=int(w_ * 2.6), n=4, fps=14, una=False, meta={})
@poder(44, 28, n=4)
def rio_de_lava_gotas(c, t): gota(c, 4, 0, 6.6 + .5 * onda(t), FUE, 0, l=2.3); c.p(CAL, E(5, -.6, 3), tono=4, linea=False, brilla=True); [c.p(FUE, E(-14 - 6 * ((t + i / 2) % 1), -3 + i * 6, 1.8), tono=3, brilla=True) for i in range(2)]
@poder(64, 48, n=8, fps=7, tramo=1, ancho=32)
def rio_de_lava_cauce(c, t):  # lava que se va enfriando en el piso
    x, y = malla(c); b = 17 + 1.6 * S_(TAU * x / 64) + 1.2 * S_(TAU * x / 32 + 1); d = np.abs(y) / b; q = S_(TAU * (x / 64 * 2 - t) + y * .25) * .5 + S_(TAU * (x / 64 * 3 + t) - y * .3) * .5; campo(c, FUE, 2.7 - d * 1.2 + q * 1.1, d < .84, True); campo(c, CORZ, 2 + q * .7 - (d - .8) * 3, (d < 1) & (d >= .84 + .05 * q), False)
    z = S_(TAU * x / 64 * 2 + 1.1 + S_(y * .3)) * S_(y * .42 + TAU * x / 64 + .6); campo(c, CORZ, 1.5 + z, (d < .8) & (z > .55), False)
    for i in range(3): u = (t + i / 3) % 1; p = (-20 + i * 19, (az(i, 3) - .5) * 14); c.p(FUE, E(*p, 4.6 * u + .5), R=3, luz=.15, brilla=True) if u < .8 else [c.d(*pol(6, j * 1.57 + .5, p), CAL[4], 2, 2, True) for j in range(4)]
@poder(64, 60, n=6, fps=22, una=True)
def imp_lava(c, k):
    k < .7 and c.p(FUE, B(*[pol((6 + 7 * az(i, 9)) * (1.12 - k), TAU * i / 11, (-4, 0)) for i in range(11)]), R=5, luz=.15, brilla=True); k < .5 and c.p(CAL, E(-4, 0, 6 * (1.1 - k)), tono=4, linea=False, brilla=True)
    for i in range(8): a = -1.5 + 3 * i / 7; d = 6 + 19 * k * (.6 + .6 * az(i)); gota(c, cos(a) * d - 5, sin(a) * d, 4 * (1.08 - k) * (.6 + .6 * az(i, 2)), CAL if i % 3 == 1 else FUE, a, l=2.4)
