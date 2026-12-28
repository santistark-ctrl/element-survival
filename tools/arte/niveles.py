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
