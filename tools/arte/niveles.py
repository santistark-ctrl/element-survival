"""Aspectos de nivel 3 (`_2`) y nivel 6 (`_3`) de los poderes, piezas de sus características e impactos por elemento.
Cada nombre de función es el id del sprite (ver lookSprite en src/fxsprites.js)."""
from poderes import *
from poderes import S_, az

CORT = R5('2e0a10 6a1a14 b0360e ff7a1a ffc23c')   # corteza de magma
CAL = R5('a02408 ff6a14 ffb52a fff28a fffff4')    # fuego muy caliente
HUMO = R5('2a1a22 4a3438 74585a a08482 c8b0a8')
TOR2 = R5('32506a 7ea2b8 b6d4e2 ecfaff ffffff')
TOR3 = R5('1c2444 45588a 7f9cd0 c4e2fa ffffff')
POLVO = R5('3a2e2a 7a6650 b09874 d8c49c f4e8cc')
CIAN = R5('0a3a7a 1f8af0 54d0ff b4f4ff ffffff')
ROCA = rampa('6a4440')


# ─── Piezas para armar golpes y zonas ───
def petalos(c, k, r, R, n=10, w=.34, l=1., giro=0., forma='llama', sem=0, brilla=True, ap=1.):
    """Corona de n piezas del elemento que se abren desde el centro y se apagan."""
    e = min(1, .35 + k * 1.8); g = 1 if k < .45 else max(0, 1 - (k - .45) / .55); m = r * w * .5 * (.4 + .6 * g); H = []
    for i in range(n):
        a = giro + TAU * i / n; d = r * e * (.25 + .4 * (1 - g)); L_ = r * e * .7 * l * (.7 + .3 * az(i, sem)) * (.3 + .7 * g); p = pol(d, a); q = pol(d + L_, a); p[1] *= ap; q[1] *= ap; an = math.atan2(q[1] - p[1], q[0] - p[0]); u = lambda x, y: p + rot((x * L_, y * m), an)
        if forma == 'llama': llama(c, *p, m, L_, k * 2 + i * .3, R, an + pi / 2, brilla)
        elif forma == 'cristal': gema(c, *((p + q) / 2), m * .8, L_ / 2, R, an + pi / 2, brilla)
        elif forma == 'gota': c.p(R, B(u(0, -.5), u(.55, -.5), u(1, 0), u(.55, .5), u(0, .5), u(-.1, 0), n=4), R=m * .7, luz=.08, brilla=brilla); c.p(R, E(*u(.6, -.1), L_ * .16, m * .2, an), tono=4, linea=False, brilla=brilla)
        elif forma == 'hoja': hoja(c, *p, L_, an, R, .28)
        elif forma == 'espina': c.p(R, P(u(0, -.5), u(1, 0), u(0, .5)), R=m * .5, luz=.05, brilla=brilla); c.p(R, P(u(.05, -.4), u(.9, 0), u(.05, 0)), tono=3, linea=False, brilla=brilla)
        elif forma == 'humo': z = m * (.7 + .5 * az(i, sem + 1)); z > .8 and H.append(E(*q, z * 1.1, z * .9))
        elif forma == 'rayo': rayo(c, [p, q], max(.8, m * .22), R, i + int(k * 7) * 5 + sem, m * .6)
    if H: c.p(R, H, R=max(2, m * .8), luz=-.12, linea=False, brilla=brilla, alfa=int(215 * (1 - k * .5)))
def aro(c, k, r, R, g=4., tono=3, ap=1., brilla=True):
    """Onda de choque: anillo que se abre y se afina."""
    w = g * (1 - k) + .5; d = r * (.35 + .65 * k ** .6); n = 40; q = [pol(d * (1 + .05 * (az(i % n, 3) - .5)), TAU * i / n) * V(1, ap) for i in range(n + 1)]
    F = [C(q[i], q[i + 1], w * (.5 + .8 * az(i, 5)), w * (.5 + .8 * az((i + 1) % n, 5))) for i in range(n) if az(i // 2, 8) > (k - .4) * 1.25]  # al abrirse se corta en tramos
    if F: c.p(R, F, R=max(1.5, w), linea=False, tono=tono, brilla=brilla)
def suelo(c, r, Q, n=22, sem=4, tex=.4, alfa=225, ap=1.):
    """Mancha irregular en el piso."""
    c.p(Q, B(*[pol(r * (.93 + .1 * (az(i, sem) - .5) * 2), TAU * i / n) * V(1, ap) for i in range(n)], n=3), R=7, tex=tex, linea=False, alfa=alfa)
def motas(c, t, r, R, n=6, sem=21, alto=30, tam=2, tono=4):
    """Chispitas que suben desde una zona."""
    for i in range(n): u = (t + i / n) % 1; q = pol(r * .8 * az(i, sem) ** .6, i * 2.4 + sem); c.d(q[0] + 3 * onda(u, i * .3), q[1] * .85 - alto * u, R[tono if u < .5 else tono - 1], tam if u < .6 else 1, tam if u < .6 else 1, True)


# ═══ Bola de fuego ═══
@poder(96, 56, n=6, fps=14)
def bola_fuego_2(c, t, s=9):  # piedra de magma a punto de estallar
    for a, y, l, f in ((5, -8, 20, .3), (5, 8, 19, .6), (6.4, -4, 29, .1), (6.4, 4, 28, .8), (7.6, 0, 37, 0)): llama(c, 0, y, a, l + 4 * onda(t, f), t + f, inc=-pi / 2)
    c.p(FUE, E(0, 0, s + 2.6), R=s, luz=.05, brilla=True); c.p(CORT, E(1, 0, s), R=s, tex=.32, o=(t * 40, 0), linea=False)
    g = TAU * t
    for q in ([(-6, -5), (-1, -2), (1, 3), (-2, 7)], [(-1, -2), (5, -5), (8, -2)], [(1, 3), (6, 4)]): c.l(CAL, [rot(p, .5 * onda(t)) for p in q], 1.7, 3 if onda(t * 2) > 0 else 4, brilla=True)
    c.p(CAL, B((8, -8), (12.4, 0), (8, 8), (10, 0)), tono=4, linea=False, brilla=True)
    for i in range(5): u = (t + i / 5) % 1; c.d(-15 - u * 22, (az(i) - .5) * 22, FUE[4 - int(u * 3)], 2, 2, True)
@poder(132, 72, n=8, fps=16)
def bola_fuego_3(c, t, s=9):  # cometa: melena de fuego que ondula, dos cintas trenzadas y un corazón blanco
    on = lambda x, f, k: k * (-x / 60) * onda(t, x / 62 + f)
    for l in (-1, 1):  # cintas oscuras que cruzan por detrás
        q = [(-4 - 6 * i, l * (4 + 8.6 * sin(pi * min(1, i / 7))) + 2.4 * onda(t, -i * .13)) for i in range(9)]; c.p(CORT, T(q, 5.6, .8), R=5, luz=.12, tex=.15); c.p(FUE, T(q[:7], 3, .6), R=3, linea=False, luz=.15, brilla=True)
    for k, (R, w, L_) in enumerate(((FUE, 12.4, 56), (FUE, 9, 44), (CAL, 6, 31))):  # melena: contorno con puntas de llama
        a, b = [], []
        for i in range(8):
            u = i / 7; x = 6 - (L_ + 6) * u; g = w * (1 - u ** 1.5) + .4; pt = (1.22 if i % 2 else .84) if 0 < i < 7 else 1
            a.append((x - (i % 2) * 5, -g * pt * (1 + .12 * onda(t, u + .2 * k)) + on(x, .1 * k, 7))); b.append((x - (1 - i % 2) * 5, g * (2.06 - pt) * (1 + .12 * onda(t, u + .5 + .2 * k)) + on(x, .1 * k, 7)))
        c.p(R, P(*(a + b[::-1])), R=w * .8, luz=.04 + .1 * k, linea=k == 0, brilla=True)
    for l in (-1, 1):  # llamas del frente, peinadas hacia atrás
        for i in range(3): a = l * (.5 + .62 * i); u = pol(9.6, a); llama(c, *u, 4.4 - i * .5, 13 + 3 * i + 2 * onda(t, i * .3 + l * .2), t + i * .3, inc=-pi / 2 + l * (.62 - .16 * i))
    c.p(FUE, E(0, 0, s + 2.6), R=s, luz=.1, brilla=True, linea=False); c.p(CAL, E(.6, 0, s + 1), R=s, luz=.2, linea=False, brilla=True); c.p(CAL, E(3, 0, s * .66), tono=4, linea=False, brilla=True)
    for i in range(9): u = (t + i / 9) % 1; p = (-12 - u * 44, (az(i) - .5) * 34 + 6 * u * (az(i, 3) - .5)); c.p(CAL, E(*p, 1.9 * (1.1 - u)), tono=3 if u < .5 else 2, linea=False, brilla=True)
@poder(132, 132, n=9, fps=26, una=True, r=54)
def bola_fuego_explota(c, k, r=54):  # llamarada que se abre en pétalos y termina en humo
    if k > .3:
        H = []
        for i in range(12): a = TAU * i / 12 + .2; d = r * (.38 + .36 * k) * (.82 + .3 * az(i, 6)); z = r * .32 * (1 - ((k - .3) / .8) ** 2) * (.66 + .5 * az(i, 3)); z > 1 and H.append(E(cos(a) * d, sin(a) * d * .84 - 18 * (k - .3), z, z * .86))
        c.p(HUMO, H, R=9, tex=.12, luz=.1, linea=False)
    if k < .78:
        e = min(1, .42 + k * 1.75); g = 1 if k < .42 else max(0, 1 - (k - .42) / .36)
        for m_, n, l, w, R in ((0, 12, 1, 9, FUE), (.26, 12, .74, 8, CAL)):
            for i in range(n): a = TAU * i / n + m_ + k * .5; d = r * e * (.3 + .34 * (1 - g)); L_ = r * e * l * (.62 + .2 * az(i, 5)) * (.35 + .65 * g); llama(c, cos(a) * d, sin(a) * d, w * (.45 + .55 * g), L_, k * 2 + i * .3, R=R, inc=a + pi / 2)
        if k < .5: z = r * e * .52 * (1 - max(0, k - .2) * 1.6); c.p(CAL, E(0, 0, z), R=z * .7, luz=.35 - k * .4, brilla=True); k < .26 and c.p(CAL, E(0, 0, z * .8), tono=4, linea=False, brilla=True)
    for i in range(13): a = TAU * (i + az(i, 7) * .6) / 13; d = r * (.35 + .72 * k) * (.75 + .3 * az(i, 8)); c.p(FUE, E(cos(a) * d, sin(a) * d + 16 * k * k, 2.6 * (1.05 - k)), tono=4 if k < .4 else 3, linea=False, brilla=True)
@poder(108, 118, n=8, fps=11, r=42)
def bola_fuego_llamas(c, t, r=42):  # tierra quemada con brasas y lenguas de fuego
    d = [pol(r * (.93 + .1 * (az(i, 4) - .5) * 2), TAU * i / 22) for i in range(22)]; Q = R5('1a0c10 2a1416 4a2018 6e2c14 9a3e14'); c.p(Q, B(*d, n=3), R=7, tex=.4, linea=False, alfa=225)
    for i in range(9):
        a = TAU * i / 9 + az(i, 2); q = pol(r * (.2 + .6 * az(i, 6)), a); c.l(FUE, [q, q + pol(7, a + 1), q + pol(12, a + 1.7)], 1.7, 2 + ((i + int(t * 8)) % 4 < 2), brilla=True, dentro=Q)
    L_ = sorted((r * (.14 + .72 * az(i, 11) ** .6) * sin(i * 2.4) * .92 + 3, i) for i in range(13))
    for y, i in L_: x = r * (.14 + .72 * az(i, 11) ** .6) * cos(i * 2.4) * .95; h = 15 + 9 * az(i, 13); f = .82 + .3 * onda(t * 2 if i % 3 == 0 else t, az(i, 15)); llama(c, x, y, 4 + 2.4 * az(i, 14), h * f, t + az(i, 12))
    for i in range(6): u = (t + i / 6) % 1; q = pol(r * .75 * az(i, 21), i * 2.1); c.d(q[0] + 3 * onda(u), q[1] - 8 - 30 * u, FUE[4 if u < .5 else 3], 2 if u < .6 else 1, 2 if u < .6 else 1, True)


# ═══ Anillo de fuego ═══
@poder(56, 76, n=6, fps=12, forma='pie', paso=30)
def anillo_fuego_2(c, t):  # hoguera de tres lenguas
    for x, w, h, f in ((-9, 6, 25, .2), (9, 6, 27, .6), (0, 9.4, 46, 0)): llama(c, x, 16, w, h + 5 * onda(t, f), t + f)
    llama(c, 1, 16, 5, 27 + 4 * onda(t, .4), t + .3, CAL); [c.d(-12 + 24 * az(i), 6 - 34 * ((t + i / 3) % 1), FUE[4], 2, 2, True) for i in range(3)]
@poder(72, 104, n=8, fps=13, forma='pie', paso=38)
def anillo_fuego_3(c, t):  # muro de magma con fuego casi blanco
    for x, w, h, f in ((-12, 7, 38, .25), (12, 7, 41, .6), (-5, 9, 56, .8), (5, 10, 68, 0)): llama(c, x, 20, w, h + 6 * onda(t, f), t + f)
    for x, w, h, f in ((-5, 5, 36, .5), (5, 6, 45, .15)): llama(c, x, 20, w, h + 4 * onda(t, f), t + f, CAL)
    for i, x in enumerate((-15, 0, 14)): roca(c, x, 21 + (i == 1) * 2, 9, 6.4, CORT, i, n=7); c.l(CAL, [(x - 5, 20), (x, 22 + i % 2), (x + 4, 19)], 1.4, 3, brilla=True)
    for i in range(5): u = (t + i / 5) % 1; c.d(-15 + 30 * az(i, 2) + 3 * onda(u), 6 - 54 * u, CAL[4 if u < .5 else 3], 2, 2, True)
@poder(56, 40, n=4, fps=14)
def anillo_fuego_brasas(c, t):  # brasa que sale volando
    for l in (-1, 1): llama(c, 0, l * 3.4, 3.6, 17 + 3 * onda(t, l * .2), t + l * .3, inc=-pi / 2 + l * .16)
    llama(c, 0, 0, 5, 24 + 3 * onda(t), t, inc=-pi / 2); c.p(CORT, E(1, 0, 6.4), R=6, tex=.3, o=(t * 20, 0)); c.p(CAL, E(3, -1, 3), tono=4, linea=False, brilla=True)
@poder(92, 76, n=6, fps=16, forma='radial', paso=46)
def anillo_fuego_corona(c, t):  # frente de llamas que corre hacia afuera
    for i, y in enumerate((-22, 0, 22, -11, 11)): llama(c, -14 + (i > 2) * 8, y, 9, 36 + 6 * onda(t, i * .21), t + i * .2, inc=pi / 2 + y * .006)
    for i, y in enumerate((-16, 0, 16)): llama(c, -12, y, 6, 24 + 4 * onda(t, i * .3), t + i * .3, CAL, inc=pi / 2)
    for i in range(4): u = (t + i / 4) % 1; c.d(18 + 14 * u, (az(i, 3) - .5) * 52, CAL[4 if u < .5 else 3], 2, 2, True)


# ═══ Meteoro ═══
@poder(84, 96, n=6, fps=14, cae=1)
def meteoro_2_cae(c, t):  # más grande y rajado de lava
    for l, h in ((-11, 30), (11, 30), (-5, 42), (5, 44), (0, 54)): llama(c, l * .7 + 2, -2 - abs(l) * .2, 9, h * .8 + 4 * onda(t, l), t + l * .06, inc=.42)
    roca(c, 0, 8, 19, 18, CORT, 2, n=10)
    for g in ([(-17, 4), (-7, 8), (-5, 22)], [(15, 0), (5, 5), (9, 18)], [(-7, 8), (0, -3), (5, 5)], [(0, -3), (2, -9)]): c.l(CAL, g, 2.6, 3 if onda(t * 2) > 0 else 4, brilla=True, dentro=CORT)
@poder(110, 124, n=8, fps=15, cae=1)
def meteoro_3_cae(c, t):  # bola de fuego blanco con esquirlas girando
    for l, h in ((-15, 38), (15, 38), (-8, 56), (8, 58), (0, 72)): llama(c, l * .7 + 3, -4 - abs(l) * .2, 11, h * .82 + 5 * onda(t, l), t + l * .06, inc=.42)
    for l, h in ((-6, 38), (6, 40)): llama(c, l + 2, -4, 7, h + 3 * onda(t, l), t + l * .1, CAL, inc=.42)
    c.p(FUE, E(0, 9, 25), R=18, luz=.1, brilla=True); roca(c, 0, 9, 21, 20, CORT, 4, n=11); c.p(CAL, B((-9, 3), (3, -4), (11, 6), (5, 18), (-7, 17)), R=8, luz=.25, brilla=True, linea=False)
    for i in range(4): a = TAU * (t + i / 4); roca(c, 29 * cos(a), 9 + 13 * sin(a), 4.6, 4, CORT, i, n=6); c.d(29 * cos(a), 8 + 13 * sin(a), CAL[3], 2, 2, True)
@poder(256, 256, n=9, fps=17, una=True, r=100)
def meteoro_2_golpe(c, k):
    aro(c, k, 112, FUE, 9, 3); explosion(c, 98, k, FUE, HUMO, 3); k < .6 and petalos(c, k, 92, CAL, 9, .24, 1.1, .3); cascotes(c, 98, k, CORT, 13, 2, 9)
@poder(300, 300, n=10, fps=18, una=True, r=112)
def meteoro_3_golpe(c, k):  # doble corona, columnas de fuego y aros
    aro(c, k, 134, CAL, 11, 3); k > .16 and aro(c, (k - .16) / .84, 108, FUE, 8, 3)
    if k > .3: petalos(c, k, 108, HUMO, 12, .5, .7, .2, 'humo', 3, False)
    if k < .85: petalos(c, k, 128, FUE, 13, .26, 1.05); petalos(c, k, 96, CAL, 11, .26, 1., .25)
    if k < .5: z = 48 * (1 - k * 1.1); c.p(CAL, E(0, 0, z), R=z * .7, luz=.35 - k * .4, brilla=True); k < .25 and c.p(CAL, E(0, 0, z * .8), tono=4, linea=False, brilla=True)
    cascotes(c, 104, k, CORT, 15, 6, 10); cascotes(c, 112, k, FUE, 10, 9, 4, 1., True)
@poder(150, 140, n=8, fps=9, r=60)
def meteoro_crater(c, t, r=60):  # hoyo quemado con lava en el fondo
    Q = R5('1a0c10 2c181a 4a2820 6e3a24 8a5034'); suelo(c, r, Q, 24, 4); c.p(R5('0e0608 1a0c0e 2e1412 4a1c14 6a2a18'), B(*[pol(r * (.66 + .1 * (az(i, 7) - .5) * 2), TAU * i / 16) * V(1, .9) for i in range(16)], n=3), R=10, luz=-.2, linea=False)
    c.p(FUE, B(*[pol(r * (.4 + .16 * az(i, 9) + .025 * onda(t, az(i))), TAU * i / 14) * V(1, .84) + V(0, 4) for i in range(14)], n=3), R=9, tex=.25, o=(t * 24, 0), brilla=True, linea=False); c.p(CAL, B(*[pol(r * (.2 + .1 * az(i, 12) + .025 * onda(t, az(i, 3))), TAU * i / 12) * V(1, .8) + V(2, 5) for i in range(12)], n=3), R=6, luz=.2, linea=False, brilla=True)
    for i in range(9): a = TAU * i / 9 + .2; q = pol(r * .7, a); roca(c, q[0], q[1] * .92, 6 + 3 * az(i, 2), 4.6 + 2 * az(i, 3), rampa('5a4038'), i, n=6)
    for i in range(3): a = i * 2.2 + .7; q = pol(r * .3, a); llama(c, q[0], q[1] * .8 + 8, 5, 19 + 5 * onda(t, i * .3), t + i * .3)
    motas(c, t, r * .6, CAL, 5)
@poder(52, 52, n=4, fps=12)
def meteoro_fragmentos(c, t):
    for i in range(3): llama(c, *pol(5, i * TAU / 3 + .4), 4.6, 15 + 3 * onda(t, i * .3), t + i * .3, inc=i * TAU / 3 + .4 + pi / 2)
    roca(c, 0, 0, 8.6, 8, CORT, 1, n=7); c.l(CAL, [(-5, -2), (0, 1), (2, 6)], 2, 3, brilla=True, dentro=CORT); c.l(CAL, [(0, 1), (5, -3)], 2, 3, brilla=True, dentro=CORT)
@poder(120, 120, n=7, fps=20, una=True, r=46)
def meteoro_fragmentos_golpe(c, k): k > .35 and petalos(c, k, 44, HUMO, 8, .5, .6, .2, 'humo', 1, False); k < .85 and petalos(c, k, 52, FUE, 9, .36); k < .6 and petalos(c, k, 38, CAL, 7, .36, 1, .3); cascotes(c, 42, k, CORT, 7, 3, 4)


# ═══ Cadena de rayos ═══
@poder(48, 40, n=4, fps=18, tramo=1)
def cadena_rayos_2(c, t):  # más gruesa y con ramitas
    s = 60 + int(t * 4)
    for i in range(3): x = -16 + 16 * i + 6 * az(i, s); l = 1 if (i + s) % 2 else -1; rayo(c, [(x, 0), (x + 7, l * 9), (x + 11, l * (13 + 4 * az(i, s + 2)))], 1.4, RAY, s + i, 3)
    zig(c, RAY, 11, 3.8, s)
@poder(48, 52, n=4, fps=20, tramo=1)
def cadena_rayos_3(c, t):  # dos descargas trenzadas, amarilla y celeste
    s = 80 + int(t * 4); zig(c, CIAN, 20, 2.6, s + 30, 5)
    for i in range(3): x = -16 + 16 * i + 6 * az(i, s); l = 1 if (i + s) % 2 else -1; rayo(c, [(x, 0), (x + 6, l * 11), (x + 12, l * (17 + 5 * az(i, s + 2)))], 1.5, RAY if i % 2 else CIAN, s + i, 4)
    zig(c, RAY, 12, 4.6, s)
    for i in range(3): chispa(c, -20 + 40 * az(i, s + 5), (az(i, s + 6) - .5) * 40, 4.5, CIAN if i % 2 else RAY)
for n_, w_, r2 in (('cadena_rayos_2', 28, None), ('cadena_rayos_3', 34, CIAN)): G_[n_ + '_golpe'] = dict(f=chispazo(RAY, w_, r2), w=int(w_ * 2.6), h=int(w_ * 2.6), n=5, fps=20, una=True, meta={})
@poder(128, 128, n=8, fps=22, una=True, r=50)
def cadena_rayos_descarga(c, k, r=50):  # estrella de rayos con un anillo quebrado
    s = int(k * 8) * 5; e = min(1, .35 + k * 1.5); g = max(.25, 1 - k)
    pts = [pol(r * e * (.93 + .14 * (az(i, s) - .5) * 2), TAU * i / 20) for i in range(20)]
    if k < .9:
        for gg, tn, R in ((3.4 * g, 1, CIAN), (1.6 * g, 4, CIAN)): c.p(R, T(pts + pts[:1], gg, gg), linea=False, tono=tn, brilla=True)
    if k < .72:
        for i in range(9): a = TAU * i / 9 + .2 + az(i, s) * .3; rayo(c, [pol(r * .12 + r * .5 * max(0, k - .3), a), pol(r * e * (.7 + .3 * az(i, s + 1)), a + .16)], 3 * g, RAY if i % 3 else CIAN, s + i, 6)
    if k < .5: chispa(c, 0, 0, r * (.75 - k * .9), RAY, 4, k * 2); chispa(c, 0, 0, r * (.5 - k * .6), RAY, 4, k * 2 + pi / 4)
    for i in range(8): a = TAU * i / 8 + .5; d = r * (.4 + .72 * k); chispa(c, cos(a) * d, sin(a) * d, 5.4 * (1 - k), RAY)


# ═══ Rayo celeste ═══
def columna(c, k, g, R, j, sem, x0=0, amp=13):
    q = [(x0 + 30 * (az(j, sem) - .5), -460), (x0 * .7 + 36 * (az(j, sem + 1) - .5), -300), (x0 * .4 + 34 * (az(j, sem + 2) - .5), -140), (x0 * .1, 0)]; rayo(c, q, g * (1 - k * .8), R, j * 3 + sem, amp); return q
def ramitas(c, q, j, R, n=4, g=2.2):
    for i in range(n): a, b = V(*q[i % 3]), V(*q[i % 3 + 1]); p = a + (b - a) * (.25 + .5 * az(i, j)); l = 1 if (i + j) % 2 else -1; rayo(c, [p, p + V(l * 20, 24), p + V(l * (32 + 12 * az(i, j + 1)), 58)], g, R, i + j * 3, 6)
@poder(130, 530, n=7, fps=20, una=True, r=38)
def rayo_celeste_2_golpe(c, k):  # con ramas y dos aros en el piso
    j = int(k * 7); c.oy = MARGEN + 474
    if k < .72: q = columna(c, k, 7.4, RAY, j, 0); ramitas(c, q, j, RAY)
    for f in (0, .2): u = max(0, k - f) / (1 - f); k > f and c.p(RAY, [E(0, 0, 12 + 34 * u, 5 + 14 * u), ('-', E(0, 0, 8 + 37.4 * u, 2 + 15.6 * u))], tono=3, linea=False, brilla=True)
    for i in range(7): a = i * TAU / 7 + .3; e = min(1, .5 + k); rayo(c, [(0, 0), (cos(a) * 46 * e, sin(a) * 21 * e)], 2.2 * (1 - k) + .5, RAY, i + j, 5)
    if k < .55: chispa(c, 0, 0, 32 * (1 - k * .6), RAY, 4, k); chispa(c, 0, 0, 20 * (1 - k * .6), RAY, 4, k + pi / 4)
@poder(180, 540, n=8, fps=20, una=True, r=38)
def rayo_celeste_3_golpe(c, k):  # tres rayos trenzados, amarillo y celeste
    j = int(k * 8); c.oy = MARGEN + 478
    if k < .74:
        for x, R, s in ((-46, CIAN, 5), (46, CIAN, 9)): columna(c, k, 4.4, R, j, s, x)
        q = columna(c, k, 9, RAY, j, 0); ramitas(c, q, j, CIAN, 5, 2.4)
    for f, R in ((0, CIAN), (.18, RAY), (.36, CIAN)): u = max(0, k - f) / (1 - f); k > f and c.p(R, [E(0, 0, 12 + 46 * u, 5 + 19 * u), ('-', E(0, 0, 8 + 49.4 * u, 2 + 20.8 * u))], tono=3, linea=False, brilla=True)
    for i in range(9): a = i * TAU / 9 + .3; e = min(1, .5 + k); rayo(c, [(0, 0), (cos(a) * 60 * e, sin(a) * 28 * e)], 2.8 * (1 - k) + .5, RAY if i % 2 else CIAN, i + j, 6)
    if k < .6: chispa(c, 0, 0, 44 * (1 - k * .7), RAY, 4, k); chispa(c, 0, 0, 28 * (1 - k * .6), CIAN, 4, k + pi / 4)
@poder(48, 32, n=4, fps=18, tramo=1)
def rayo_celeste_salta(c, t): zig(c, CIAN, 13, 1.8, 40 + int(t * 4)); zig(c, RAY, 9, 3, int(t * 4))
@poder(150, 90, n=6, fps=14, r=57)
def rayo_celeste_rebote(c, t):  # círculo eléctrico en el piso: ahí vuelve a caer
    s = int(t * 6)
    for r_, R, g in ((56, CIAN, 2.4), (38, RAY, 2)): q = [pol(r_ * (.95 + .1 * (az(i, s + r_) - .5) * 2), TAU * i / 18) * V(1, .5) for i in range(18)]; c.p(R, T(q + q[:1], g, g), linea=False, tono=2, brilla=True); c.p(R, T(q + q[:1], g * .45, g * .45), linea=False, tono=4, brilla=True)
    for i in range(5): a = TAU * i / 5 + s; rayo(c, [pol(12, a) * V(1, .5), pol(48, a + .3) * V(1, .5)], 1.5, RAY if i % 2 else CIAN, i + s, 5)
    c.p(RAY, P((-3, -15), (6, -15), (1, -4), (8, -4), (-6, 14), (-1, 0), (-8, 0)), R=3, luz=.2, brilla=True)


# ═══ Relámpago globular ═══
AZUL = R5('14509a 2a8cf0 70d0ff d0f6ff ffffff')
def orbita(c, a, b, inc, g, R, tono=3, desde=0., hasta=1.): c.p(R, T([rot((a * cos(TAU * u), b * sin(TAU * u)), inc) for u in np.linspace(desde, hasta, 26)], g, g), linea=False, tono=tono, brilla=True)
@poder(190, 190, n=8, fps=16, r=60)
def relampago_globular_2(c, t, r=60):  # con un aro de plasma que gira
    j = int(t * 8 + .01); inc = .35 + .2 * onda(t); orbita(c, 58, 19, inc, 3, AZUL, 2, .5, 1)
    for i in range(8): a = TAU * i / 8 + j * .5; rayo(c, [pol(28, a), pol(54, a + .3), pol(78, a + .1)], 3, RAY if i % 2 else CIAN, i + j * 7, 8)
    c.p(AZUL, E(0, 0, 39 + 2 * onda(t)), R=38, luz=.12, brilla=True); c.p(RAY, E(0, 0, 21 + 2 * onda(t, .5)), tono=3, linea=False, brilla=True); c.p(RAY, E(0, 0, 14 + 2 * onda(t, .5)), tono=4, linea=False, brilla=True)
    for i in range(5): a = TAU * i / 5 + j * .8; rayo(c, [pol(9, a), pol(37, a + .7)], 2.4, RAY, i * 3 + j, 6)
    orbita(c, 58, 19, inc, 3.6, AZUL, 3, 0, .5); q = rot((58 * cos(TAU * t), 19 * sin(TAU * t)), inc); sin(TAU * t) > -.1 and c.p(CIAN, E(*q, 6), R=5, luz=.25, brilla=True)
@poder(230, 230, n=8, fps=16, r=60)
def relampago_globular_3(c, t, r=60):  # núcleo de tormenta: tres aros y un corazón que late
    j = int(t * 8 + .01); s = 1 + .06 * onda(t * 2); O = ((66, 20, .2 + .15 * onda(t)), (70, 24, 2.2 + .15 * onda(t, .3)), (62, 18, 1.2 + .15 * onda(t, .6)))
    for a, b, i in O: orbita(c, a, b, i, 3.4, CIAN, 2, .5, 1)
    for i in range(10): a = TAU * i / 10 + j * .4; rayo(c, [pol(30, a), pol(62, a + .3), pol(94, a + .05)], 3.6, RAY if i % 2 else CIAN, i + j * 7, 9)
    c.p(R5('1a1450 3a3ac0 6a8cf8 bfe0ff ffffff'), E(0, 0, 43 * s), R=42, luz=.1, brilla=True); c.p(CIAN, E(0, 0, 29 * s), R=26, luz=.3, linea=False, brilla=True); c.p(RAY, E(0, 0, 17 * s), tono=4, linea=False, brilla=True)
    for i in range(7): a = TAU * i / 7 + j * .8; rayo(c, [pol(12, a), pol(41, a + .7)], 2.8, RAY, i * 3 + j, 7)
    for n, (a, b, i) in enumerate(O): orbita(c, a, b, i, 4, CIAN, 3, 0, .5); u = TAU * (t + n / 3); q = rot((a * cos(u), b * sin(u)), i); sin(u) > -.1 and c.p(RAY, E(*q, 7), R=6, luz=.25, brilla=True)
@poder(48, 36, n=4, fps=20, tramo=1)
def relampago_globular_chispazo(c, t): zig(c, CIAN, 15, 2.6, 20 + int(t * 4)); zig(c, RAY, 8, 2, int(t * 4))
@poder(270, 270, n=9, fps=22, una=True, r=105)
def relampago_globular_estalla(c, k, r=105):  # la esfera revienta en un anillo de descargas
    s = int(k * 9) * 5; e = min(1, .3 + k * 1.6); aro(c, k, 120, CIAN, 9, 3); k > .15 and aro(c, (k - .15) / .85, 96, RAY, 7, 3)
    if k < .8:
        for i in range(13): a = TAU * i / 13 + az(i, s) * .25; rayo(c, [pol(r * .15 + r * .5 * max(0, k - .3), a), pol(r * e * .65, a + .12), pol(r * e * (.92 + .2 * az(i, s + 1)), a - .06)], 4.6 * max(.25, 1 - k), RAY if i % 3 else CIAN, s + i, 9)
    if k < .5: z = 44 * (1 - k * 1.3); c.p(AZUL, E(0, 0, z), R=z * .8, luz=.3, brilla=True); c.p(RAY, E(0, 0, z * .7), tono=4, linea=False, brilla=True)
    for i in range(12): a = TAU * i / 12 + .3; d = r * (.4 + .74 * k); chispa(c, cos(a) * d, sin(a) * d, 9 * (1 - k), RAY if i % 2 else CIAN)


# ═══ Tornado ═══
def escombros(c, r, t, n, h, sem=0, piedra=TIE, adelante=True):
    """Hojas y piedras girando alrededor del embudo; las de atrás se dibujan antes."""
    for i in range(n):
        a = TAU * (t + az(i, sem)) + i * 2.4; u = .12 + .8 * az(i, sem + 2)
        if (sin(a) > 0) != adelante: continue
        w = r * (.3 + .85 * u); p = V(w * cos(a), r * .42 - u * h + w * .28 * sin(a))
        if i % 3 == 0: hoja(c, *p, 10, a * 3 + i)
        else: roca(c, *p, 4.6 + 2 * az(i, sem + 4), 4 + 1.6 * az(i, sem + 5), piedra, i, n=6)
def falda(c, r, t, R, n=9, y=.44, tam=8.):
    for i in range(n): a = TAU * (t + i / n); c.p(R, E(r * .62 * cos(a), r * y + r * .16 * sin(a), tam * (.8 + .4 * az(i, 2)), tam * .62), R=tam * .7, tex=.25)
@poder(170, 210, n=8, fps=16)
def tornado_2(c, t, r=55):  # arranca piedras y tierra del suelo
    escombros(c, r, t, 9, 100, 3, adelante=False); falda(c, r, t, POLVO); embudo(c, r, t, TOR2, 100, 10, .06, True, .2); falda(c, r * .8, -t, POLVO, 5, .56, 6); escombros(c, r, t, 9, 100, 3)
@poder(200, 236, n=8, fps=18)
def tornado_3(c, t, r=55):  # tormenta: nube arriba, relámpagos adentro
    escombros(c, r * 1.08, t, 12, 108, 7, rampa('6a7494'), False); falda(c, r * 1.05, t, TOR3, 10, .46, 9)
    embudo(c, r, t, TOR3, 108, 11, .1, True, .24)
    i = int(t * 8)
    if i in (1, 2, 5): l = 1 if i == 5 else -1; rayo(c, [(l * 22, -62), (l * 4, -34), (l * 12, -14), (0, 14), (l * 5, 26)], 2.6 if i != 2 else 1.6, RAY, i, 5)
    y0 = r * .42 - 108
    for j in range(9): a = TAU * (t + j / 9); c.p(TOR3, E(r * 1.02 * cos(a), y0 + r * .26 * sin(a) - 3, 13 + 3 * az(j, 3), 9), R=9, tex=.25, luz=-.04, linea=sin(a) > 0)
    escombros(c, r * 1.08, t, 12, 108, 7, rampa('6a7494'))
@poder(190, 120, n=7, fps=18, una=True, r=55)
def tornado_parte(c, k, r=70):  # ráfagas que se abren hacia los dos lados
    for l in (-1, 1):
        for i in range(4):
            x = l * r * (.12 + .82 * k) * (1 - i * .13); h = 34 * (1 - i * .16) * (1 - k * .5); w = 5.4 * (1 - k) + .6
            c.p(TOR2, T([(x - l * 13 * (1 - (j / 4 - 1) ** 2) * -1 - l * 13, 6 + (j / 4 - 1) * h) for j in range(9)], w * .5, w * .5) if i else T([(x + l * 12 * (1 - (j / 4 - 1) ** 2), 6 + (j / 4 - 1) * h) for j in range(9)], w, w), R=4, linea=i == 0, luz=.15, brilla=True)
        for i in range(5): u = min(1, k + az(i, 4) * .3); c.p(POLVO, E(l * r * (.1 + .95 * u) * (.7 + .4 * az(i, 2)), 30 - 12 * az(i, 5) - 8 * k, 6.4 * (1.05 - k)), R=5, tex=.25)
@poder(92, 60, n=7, fps=18, una=True, r=34)
def caida(c, k, r=34):  # lo que cayó del cielo: polvo en anillo y tierra que salta
    if k < .4: [c.l(POLVO, [pol(5, a), pol(r * (.5 + k), a + .1)], 2.2 * (1 - k * 2), 4) for a in [TAU * i / 7 + .3 for i in range(7)]]
    for i in range(12): a = TAU * i / 12 + .2; d = r * (.35 + .68 * k); z = 6.4 * (1.06 - k) * (.7 + .5 * az(i)); c.p(POLVO, E(cos(a) * d, sin(a) * d * .56 - 5 * k, z, z * .8), R=5, tex=.25)
    for i in range(7): a = pi + pi * (i + .5) / 7; d = r * .9 * k; c.p(TIE, E(cos(a) * d, sin(a) * d * .8 - 6 * k + 34 * k * k, 2.6 * (1.1 - k)), R=2)


# ═══ Impactos por elemento (apuntan hacia donde iba el golpe) ═══
@poder(60, 60, n=6, fps=22, una=True)
def imp_fuego(c, k):
    for i in range(7): a = -1.5 + 3 * i / 6; L_ = 23 * (.55 + .45 * cos(a)) * (1 - k * .8); d = 4 + 11 * k; llama(c, cos(a) * d - 4, sin(a) * d, 4 * (1.05 - k), L_, k * 3 + i * .3, inc=a + pi / 2)
    if k < .55: c.p(CAL, E(-2, 0, 9 * (1 - k)), tono=4, linea=False, brilla=True)
    for i in range(6): a = -1.8 + 3.6 * az(i, 2); d = 8 + 20 * k; c.d(cos(a) * d - 4, sin(a) * d, FUE[4 if k < .4 else 3], 2, 2, True)
@poder(60, 60, n=5, fps=22, una=True)
def imp_rayo(c, k): chispazo(RAY, 20, CIAN)(c, k)
@poder(64, 64, n=6, fps=22, una=True)
def imp_aire(c, k):
    for l in (-1, 1):
        q = [rot((22 * (u / 4 - 1), l * 7 * (1 - (u / 4 - 1) ** 2) * (.4 + k)), l * .7) for u in range(9)]; n = int(9 * min(1, .4 + k * 1.4)); m = int(8 * max(0, k - .35) * 1.4); c.p(TOR2, T(q[m:n + 1], .6, 3.4 * (1.05 - k)) if n - m > 1 else E(0, 0, .6), R=3, luz=.2, brilla=True)
    for i in range(5): a = TAU * i / 5 + .4; d = 5 + 17 * k; c.p(TOR2, E(cos(a) * d, sin(a) * d, 2.8 * (1.05 - k)), R=2, tono=4 if i % 2 else 3, linea=False)


# ═══ Estados sobre los enemigos ═══
@poder(26, 34, n=6, fps=12)
def estado_quemado(c, t):  # llamita que baila sobre el enemigo
    llama(c, 0, 9, 5.2, 19 + 2 * onda(t), t, inc=.14 * onda(t, .2)); llama(c, -4.4, 9.6, 2.8, 9 + 2.4 * onda(t, .4), t + .4, inc=-.2); llama(c, 4.4, 9.6, 2.6, 8 + 2.4 * onda(t, .75), t + .7, inc=.2)
    u = (t * 1.0) % 1; c.d(3 * onda(t, .3), -10 - 6 * u, FUE[4 if u < .5 else 3], 1, 1, True)
