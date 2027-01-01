"""Aspectos de la Cadena de rayos, el Rayo celeste y el Relámpago globular: Neón, Martillos y Ave del trueno. Qué lámina
lleva cada dibujo está al final.

Lo que vuela mira a la derecha y q(u, v) lo lleva a su lugar. t = fase del ciclo 0..1; k = avance 0..1."""
from aspectos import *
from aspectos_agua import recto, ya
from poderes import rayo

AZUL = R5('0a2f78 1a78ee 46c4ff b0f2ff ffffff'); ORO = R5('5e2e04 d08a10 ffcc34 fff08e ffffea')  # rayos: celeste y dorado
ACERO = R5('10121e 39445e 7486a2 b6c7d8 f4fafe'); DORADO = R5('361a06 925a10 dea424 ffdb64 fff8cc'); CUERO = R5('170b0a 45241a 7c4a2c ae7a4c dcb084')  # Martillos
PLUMA = R5('0a0e30 1d2e84 3b62d4 82b8f8 e4f6ff'); PECHO = R5('1c2450 8a9cc4 dfe8f4 fafdff ffffff'); PICO = R5('4a2206 c0760e ffb824 ffe070 fffad0'); NOCHE_ = R5('050a26 0c1a52 183a96 2c6ad8 8cc4ff')  # Ave del trueno


# ─── Piezas comunes ───
def tira(w, h):
    """Hoja para un tramo que se repite: su ancho es justo el del tramo y el dibujo sigue de largo en los bordes."""
    s = Hoja(w / 2, 0); s.w, s.h = w, h; s.ox, s.oy = w / 2, h / 2; s.im = np.zeros((h, w, 4), np.uint8); s.em = s.im.copy(); return s
def alta(r, alto): return Hoja(r, 6, alto // 2)  # para lo que baja del cielo: el piso queda cerca del borde de abajo
def aro_(L, r, g, R, tono=3, ap=1., a=0., b=TAU, c=(0, 0), brilla=True):
    """Arco de grosor parejo; ap lo aplasta para apoyarlo en el piso."""
    n = max(8, int(r * abs(b - a) / 4)); q = [V(*c) + pol(r, a + (b - a) * i / n) * V(1, ap) for i in range(n + 1)]; L.p(R, [C(x, y, g / 2) for x, y in zip(q, q[1:])], linea=False, tono=tono, brilla=brilla, corte=.4)
def bloque(L, x, y, R, z, tono=3): z >= 1 and L.d(x - z / 2, y - z / 2, R[tono], int(round(z)), int(round(z)), True)
def apaga_(k, a=.45): return 1 if k < a else max(0, 1 - (k - a) / (1 - a))
def zigzag(L, w, R, amp, g, sem, n=6, y=0.):
    """Rayo que empalma con el tramo siguiente."""
    ys = [0] + [(al(i, sem) - .5) * 2 * amp for i in range(1, n)] + [0]; q = [(-w / 2 - 6, y)] + [(-w / 2 + w * i / n, y + v) for i, v in enumerate(ys)] + [(w / 2 + 6, y)]
    for gg, tn in ((g, 1), (g * .5, 4)): L.p(R, T(q, gg, gg), linea=False, tono=tn, brilla=True)


# ═══ Martillos ═══
GLIFOS = [RUNAS[i] for i in (0, 4, 7, 2, 5, 8, 3, 11, 6)]
CHISPAZO = [(-1, -7), (4.4, -7), (1.4, -1.2), (5, -1.2), (-3, 7.4), (-1, 1.2), (-4.6, 1.2)]  # el rayito de siempre
def martillo(L, q, e, nv=1, f=0.):
    """Martillo de guerra: pega hacia +u, el mango queda hacia -u. f: cuánto arden las runas."""
    w, a0, a1 = {1: (19, -4, 13), 2: (22, -5, 15), 3: (26, -6, 17)}[nv]; lar = {1: 30, 2: 34, 3: 38}[nv]
    L.p(CUERO, C(q(-lar, 0), q(0, 0), 2.7 * e), R=2.6 * e)
    for i in range(int(lar / 6)): u = -lar + 3 + i * 6; L.p(CUERO, C(q(u, -2.4), q(u + 2.6, 2.4), .8 * e), linea=False, tono=1)
    L.p(DORADO if nv > 1 else ACERO, E(*q(-lar - 2, 0), 4.2 * e), R=3.4 * e, luz=.1)
    if nv > 2:  # alas doradas que salen del cuello
        for l in (-1, 1):
            for j in range(3): L.p(DORADO, B(q(a0 + 1, l * 3), q(a0 - 7 - j * 2, l * (9 + j * 5)), q(a0 - 15 + j * 3, l * (17 + j * 7)), q(a0 - 3, l * (11 + j * 5))), R=3 * e, luz=.1)
    L.p(ACERO, P(q(a0, -w + 3), q(a0 + 3, -w), q(a1 - 3, -w), q(a1, -w + 3), q(a1, w - 3), q(a1 - 3, w), q(a0 + 3, w), q(a0, w - 3)), R=6.5 * e, luz=.04)
    for l in (-1, 1):  # caras que golpean
        x = w - (7 if nv < 3 else 9); z = 1.6 * (nv - 1); L.p(DORADO if nv > 1 else ACERO, P(q(a0 - z, l * (x + 1)), q(a0 - z + 1.4, l * (w + 1)), q(a1 + z - 1.4, l * (w + 1)), q(a1 + z, l * (x + 1))), R=4 * e, luz=.1)
        if nv > 1: L.p(ACERO, P(q(a0 + 1, l * (w - 1)), q(a0 + 2, l * (w + 3)), q(a1 - 2, l * (w + 3)), q(a1 - 1, l * (w - 1))), R=3 * e, luz=.16)
    m = (a0 + a1) / 2; z = (a1 - a0) / 2 - 2.2; L.p(DORADO if nv > 2 else ACERO, P(q(a0, -z - 1), q(a1, -z - 1), q(a1, z + 1), q(a0, z + 1)), R=3 * e, luz=.14)
    R_ = AZUL; L.p(R5('0a1838 10285c 1c4a96 3c84e0 a0dcff'), E(*q(m, 0), z * e * .92), R=4 * e, luz=-.1)
    L.p(ORO if nv > 1 else R_, P(*[q(m + y * z * .115, -x * z * .115) for x, y in CHISPAZO]), linea=False, tono=3 + (f > .5), brilla=True, corte=.42)
    if nv > 1:
        for l in (-1, 1):
            for tr in RUNAS[4]: L.p(R_, [C(q(m - b * z * .5, l * (z + 5.4) + a * z * .36), q(m - d * z * .5, l * (z + 5.4) + c * z * .36), .8 * e) for (a, b), (c, d) in zip(tr, tr[1:])], linea=False, tono=3, brilla=True, corte=.4)


def chispas_(L, k, r, n, sem=0, R=ORO, ap=1., sube=0., g=1.9):
    """Chispas de metal: rayitas que se alejan y se apagan."""
    for i in range(n):
        a = TAU * (i + .7 * al(i, sem)) / n; d = r * (.34 + .7 * k ** .65) * (.7 + .4 * al(i, sem + 1)); u = V(1, ap); p, q = pol(d, a) * u, pol(d + r * .34 * (1.05 - k) * (.6 + .6 * al(i, sem + 2)), a) * u; z = V(0, -sube * sin(pi * min(1, k * 1.1)) * (.5 + al(i, sem + 3)))
        k > .03 and L.p(R, C(p + z, q + z, .5, g * .8 * (1.1 - k)), linea=False, tono=(3, 4)[i % 2] if k < .5 else 3 if k < .75 else 2, brilla=True, corte=.36)
def onda_(L, k, r, R=AZUL, g=5., ap=1., n=9, sem=0):
    """Onda de choque: aro que se abre, se afina y al final se corta en pedazos."""
    d = r * (.3 + .7 * min(1, k * 1.25) ** .6); w = g * (1 - k) + .8; h_ = max(0, k - .35) * 1.3
    for i in range(n): a = TAU * (i + .5 * al(i, sem)) / n; b = TAU / n * (1 - h_ * (.7 + .5 * al(i, sem + 1))); b > .05 and [aro_(L, d, gg, R, tn, ap, a, a + b) for gg, tn in ((w, 2), (w * .45, 4))]
def destello_(L, r, k, R=AZUL, n=8, giro=0., ap=1., c=(0, 0)):
    """Estrella de luz del golpe."""
    for z, tn, f in ((1, 2, .42), (.78, 3, .4), (.55, 4, .5)): L.p(R, P(*[V(*c) + pol(r * z * (1 if i % 2 == 0 else f) * (1 if i % 4 == 0 else .72 if i % 2 == 0 else 1), giro + i * pi / n) * V(1, ap) for i in range(2 * n)]), linea=False, tono=tn, brilla=True)
def circulo_runas(L, r, n, giro=0., ap=1., R=AZUL, g=2.6, sem=0, anc=.24, viva=None):
    """Dos aros con runas entre medio; ap lo apoya en el piso. viva(i): cuánto arde cada runa."""
    for z, gg in ((1, g), (1 - anc, g * .8)): aro_(L, r * z, gg, R, 2, ap); aro_(L, r * z, gg * .4, R, 4, ap)
    z = r * anc * .3
    for i in range(n):
        a = giro + TAU * i / n; o = pol(r * (1 - anc / 2), a); f = 1 if viva is None else viva(i)
        for tr in GLIFOS[(i * 5 + sem) % 9]: q = [(o + rot((x * z * .8, y * z), a + pi / 2)) * V(1, ap) for x, y in tr]; L.p(R, [C(u, v, .75 + .35 * f) for u, v in zip(q, q[1:])], linea=False, tono=4 if f > .5 else 3, brilla=True, corte=.36)
TAJO = R5('0c1226 1c2c50 2c4680 4a78c0 90c0f0')
def grietas(L, k, r, n, sem=0, ap=.5, R=AZUL):
    """Grietas que se abren en el piso con luz adentro."""
    e = min(1, .45 + k * 2.4); g = 1 - .78 * k
    for i in range(n):
        a = TAU * (i + .5 * al(i, sem)) / n; p = [V(0, 0)]; L_ = r * (.75 + .35 * al(i, sem + 1)) * e
        for j in range(1, 5): p.append(pol(L_ * j / 4, a + (al(i * 5 + j, sem + 2) - .5) * .5) * V(1, ap))
        L.p(TAJO, T(p, 3. * g, .5), linea=False, tono=0 if k < .7 else 1, alfa=int(255 * (1 - .6 * k))); L.p(R, T(p, 1.6 * g, .3), linea=False, tono=3 if k < .6 else 1, brilla=True)
def rayera(L, k, x0, g, R, j, sem, alto=462, amp=12, x1=0., y1=0.):
    """Rayo que baja del cielo hasta (x1, y1)."""
    q = [(x1 + x0 + 30 * (al(j, sem) - .5), -alto), (x1 + x0 * .7 + 36 * (al(j, sem + 1) - .5), -alto * .66), (x1 + x0 * .4 + 30 * (al(j, sem + 2) - .5), -alto * .33), (x1 + x0 * .1, y1)]; rayo(L, q, g, R, j * 3 + sem, amp); return q
def ramas_(L, q, j, R, n=4, g=2.2, l=1.):
    for i in range(n): a, b = V(*q[i % 3]), V(*q[i % 3 + 1]); p = a + (b - a) * (.2 + .6 * al(i, j)); s = 1 if (i + j) % 2 else -1; rayo(L, [p, p + V(s * 18, 22) * l, p + V(s * (30 + 12 * al(i, j + 1)), 54) * l], g, R, i + j * 3, 5)

def quebrado(L, p, a, l, R, g=2.4, sem=0):
    """Rayito corto en zigzag que sale de p."""
    q = [p + pol(l * u, a) + pol(s * l * .17, a + pi / 2) for u, s in ((0, 0), (.34, .8 + al(sem, 1)), (.58, -.8 - al(sem, 2)), (1, .3))]
    for gg, tn in ((g, 2), (g * .5, 4)): L.p(R, T(q, gg, gg * .4), linea=False, tono=tn, brilla=True, corte=.4)
def cadena_martillo(t, nv):
    w, a = {1: (48, 32), 2: (48, 44), 3: (64, 60)}[nv]; h = tira(w, a); L = h.lienzo(); j = int(t * 4 + .01) * 5 + nv * 20
    if nv > 1: zigzag(L, w, ORO, {2: 15, 3: 21}[nv], 2, j + 40, 6)
    if nv > 2: zigzag(L, w, AZUL, 21, 2, j + 60, 7)
    zigzag(L, w, AZUL, {1: 9, 2: 10, 3: 13}[nv], {1: 3, 2: 3.6, 3: 4.4}[nv], j, {1: 6, 2: 6, 3: 8}[nv]); h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(1 + nv): bloque(L, (al(i, j + 5) - .5) * (w - 8), (al(i, j + 6) - .5) * (a - 8), ORO, 2, 4)
    h.lienzo(L); return h
def vuela_martillo(t, nv):
    """El martillo que va de un enemigo al otro, con la cabeza adelante."""
    e = {1: .86, 2: .96, 3: 1.06}[nv]; h = Hoja(66, 6); L = h.lienzo(); j = int(t * 4 + .01)
    for i in range(3 + nv): y = (i - (2 + nv) / 2) * 7.4 * e; l = 24 + 26 * al(i, j); L.p(AZUL, T([(-4, y), (-10 - l * .5, y * .95), (-10 - l, y * .9)], 2.4, .4), linea=False, tono=3, brilla=True)
    for i in range(3 + nv): a = TAU * (i + .8 * al(i, j + 3)) / (3 + nv); quebrado(L, V(12 * e, 0) + pol(9 * e, a) * V(.6, 1.4), a, (19 + 9 * al(i, j + 4) + 3 * nv) * e, AZUL if i % 3 or nv < 2 else ORO, 3, i + j * 7)
    martillo(L, recto(8, 0, 0, e), e, nv, .5 + .5 * sin(TAU * t))
    h.lienzo(L.contorno()); return h
def golpe_martillo(k, nv):
    r = {1: 24, 2: 30, 3: 38}[nv]; h = Hoja(r, 18); L = h.lienzo(); onda_(L, k, r, AZUL, 4.6 + nv, 1., 7 + nv, nv)
    if nv > 2: onda_(L, max(0, k - .12), r * .66, ORO, 5, 1., 7, 9)
    k < .62 and destello_(L, r * (1.12 - k * 1.3), k, AZUL, 8, .2 + nv); k < .4 and nv > 1 and destello_(L, r * (.66 - k), k, ORO, 8, .6)
    chispas_(L, k, r, 7 + 3 * nv, nv * 7, ORO, g=2.2 + .3 * nv); h.lienzo(L.contorno()); return h
def descarga_martillo(k, r=50):
    """El martillo cae de plano y abre un círculo de runas."""
    h = Hoja(r, 18); L = h.lienzo(); e = min(1, .42 + 1.7 * k); g = apaga_(k, .5); j = int(k * 8)
    circulo_runas(L, r * .93 * e, 10, k * .5, 1., AZUL, 1.2 + 2.6 * g, 3, .26, lambda i: g)
    if k < .78: [rayo(L, [pol(r * .2, TAU * i / 7 + j), pol(r * .68 * e, TAU * i / 7 + j + .2)], 3.2 * g + .6, AZUL if i % 2 else ORO, i + j * 5, 5) for i in range(7)]
    k < .5 and destello_(L, r * (.86 - k), k, AZUL, 8, .3 + k); h.lienzo(L.contorno())
    if k < .7: L = h.lienzo(); z = 1.02 - .25 * max(0, k - .45); martillo(L, recto(0, (-20 * max(0, 1 - k * 7)) - 2, pi / 2, z), z, 2, 1 - k); h.lienzo(L.contorno())
    L = h.lienzo(); chispas_(L, k, r, 14, 5, ORO, g=2.6); h.lienzo(L.contorno()); return h
def clava(h, k, e, nv, sale=.62):
    """Martillo clavado de cabeza en el piso: cae, tiembla y un rayo se lo lleva de vuelta al cielo."""
    u = max(0, (k - sale) / (1 - sale)); y = -26 * max(0, 1 - k * 9) - 360 * u ** 1.7; a1 = {1: 13, 2: 15, 3: 17}[nv]; x = 1.4 * sin(k * 60) * (k < .4)
    L = h.lienzo()
    if u > 0: [L.p(AZUL, C((l * 9 * e, y - 30), (l * 9 * e, min(-6, y + 90)), 2 * (1 - u) + .4, .4), linea=False, tono=3, brilla=True) for l in (-1, 0, 1)]
    martillo(L, recto(x, y + 4 - a1 * e, pi / 2, e), e, nv, 1 - k); h.lienzo(L.contorno())
def cielo_martillo(k, nv):
    """Un martillo enorme baja con el rayo."""
    alto = 470; h = alta({1: 66, 2: 80, 3: 100}[nv], alto); r = {1: 38, 2: 46, 3: 56}[nv]; e = {1: 1.3, 2: 1.44, 3: 1.6}[nv]; j = int(k * (6 + nv)); g = 1 - k * .85; L = h.lienzo(); y1 = -30 * e
    grietas(L, k, r * 1.02, 6 + nv, nv); nv > 1 and circulo_runas(L, r * min(1, .5 + k * 1.6), 10 + 2 * nv, .2, .5, AZUL, 1 + 2 * g, nv, .25); onda_(L, k, r * 1.2, AZUL if nv < 3 else ORO, 6, .5, 9, 3); h.lienzo(L.contorno()); L = h.lienzo()
    if k < .74:
        if nv > 2: [rayera(L, k, x, 4.6 * g, ORO, j, s, x1=0, y1=-10) for x, s in ((-52, 5), (52, 9))]
        q = rayera(L, k, 0, {1: 7.4, 2: 9.4, 3: 11.5}[nv] * g, AZUL, j, 0, y1=y1); ramas_(L, q, j, AZUL if nv < 2 else ORO, 2 + nv, 2.3)
    k < .36 and destello_(L, r * (1.5 - 2 * k), k, AZUL, 8, .2, .62); h.lienzo(L.contorno()); clava(h, k, e, nv)
    L = h.lienzo(); chispas_(L, k, r * 1.15, 10 + 4 * nv, 3, ORO, .5, 26, 2.8); h.lienzo(L.contorno()); return h
def cae_martillo(t, nv):
    e = {1: 1.3, 2: 1.44, 3: 1.6}[nv]; h = Hoja(110, 50); L = h.lienzo(); j = int(t * 3 + .01); a1 = {1: 13, 2: 15, 3: 17}[nv]; l = 46
    for x, g, R in ((-.55, 3, ORO), (.55, 3, ORO), (0, 8, AZUL)): rayo(L, [(x * 26 * e, l - 30), (x * 20 * e, -40), (x * 12, -3 * l)], g, R, j * 3 + int(x * 4), 7)
    martillo(L, recto(0, l - a1 * e, pi / 2, e), e, nv, 1); h.lienzo(L.contorno()); return h
def salta_martillo(t, sem=0, amp=10, g=3.):
    h = tira(48, 36); L = h.lienzo(); j = int(t * 4 + .01) * 3 + sem; zigzag(L, 48, ORO, amp * 1.3, 2.2, j + 30, 5); zigzag(L, 48, AZUL, amp, g, j)
    h.lienzo(L.contorno()); return h
def rebote_martillo(t, r=57):
    """Círculo de runas que late en el piso: ahí vuelve a caer el martillo."""
    h = Hoja(r, 10); L = h.lienzo(); u = .5 + .5 * sin(TAU * t); circulo_runas(L, r * .96, 14, t * TAU / 14, .5, AZUL, 2.8, 2, .25, lambda i: .5 + .5 * sin(TAU * (t + i / 3.5))); 
    aro_(L, r * .5, 2.2, ORO, 2, .5); z = 2.1 + .35 * u; L.p(ORO, P(*[(x * z, y * z * .66) for x, y in CHISPAZO]), R=3, luz=.1 + .2 * u, brilla=True); h.lienzo(L.contorno()); return h
def nucleo(h, t, r, R=AZUL, sem=0, n=5):
    """Bola de plasma con rayos adentro."""
    L = h.lienzo(); j = int(t * 8 + .01); L.p(R5('060c30 10246e 1c58c0 58b4ff d8f4ff'), E(0, 0, r), R=r, luz=-.05); L.p(R, E(0, 0, r * .56 + sin(TAU * t)), linea=False, tono=3, brilla=True); L.p(R, E(0, 0, r * .34 + sin(TAU * t)), linea=False, tono=4, brilla=True)
    for i in range(n): a = TAU * i / n + j * .9; rayo(L, [pol(r * .3, a), pol(r * .98, a + .6)], 1.9, R, i * 3 + j + sem, 4)
    h.lienzo(L.contorno())
def esfera_martillo(t, nv):
    """Martillos que giran alrededor de una tormenta."""
    m = nv + 1; h = Hoja({1: 64, 2: 68, 3: 82}[nv], 8); e = {1: .88, 2: .9, 3: .92}[nv]; L = h.lienzo(); a1 = {1: 13, 2: 15, 3: 17}[nv]; j = int(t * 8 + .01)
    if nv > 2: circulo_runas(L, 78, 16, -t * TAU / 16, 1., AZUL, 2.8, 1, .15)
    if nv > 1: aro_(L, 40, 2.4, ORO, 2); aro_(L, 40, 1, ORO, 4)
    for i in range(m):  # estelas
        a = TAU * (i + t) / m
        for s in range(9): u = s / 9; aro_(L, 51, 11 * (1 - u) ** 1.2, AZUL, 1 if u > .55 else 2, 1., a - .3 - u * 1.05 / m ** .35 - .1, a - .3 - u * 1.05 / m ** .35)
    for i in range(m): a = TAU * (i + t) / m; rayo(L, [pol(20, a + .5), pol(46, a + .25)], 2.2, AZUL, i + j * 3, 5)
    h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(m): a = TAU * (i + t) / m; martillo(L, recto(*pol(62 - a1 * e, a), a, e), e, nv, .5 + .5 * sin(TAU * (t + i / m)))
    h.lienzo(L.contorno()); nucleo(h, t, {1: 19, 2: 21, 3: 23}[nv]); return h
def estalla_martillo(k, r=105):
    """Los martillos salen despedidos y se abre un círculo de runas."""
    h = Hoja(r, 26); L = h.lienzo(); e = min(1, .34 + 1.5 * k); g = apaga_(k, .5); j = int(k * 9); onda_(L, k, r * 1.06, AZUL, 11, 1., 12, 2)
    if k < .86: circulo_runas(L, r * .8 * e, 14, k * .6, 1., AZUL, 1 + 3.4 * g, 1, .2)
    if k < .8: [rayo(L, [pol(r * (.1 + .4 * k), TAU * i / 11 + j), pol(r * .55 * e, TAU * i / 11 + j + .2), pol(r * .95 * e, TAU * i / 11 + j + .05)], 4.8 * g + .6, ORO if i % 3 == 0 else AZUL, i + j * 5, 8) for i in range(11)]
    k < .45 and destello_(L, r * (.95 - 1.2 * k), k, AZUL, 10, .2); h.lienzo(L.contorno())
    if k < .8:
        L = h.lienzo(); z = 1.1 - .35 * k
        for i in range(6): a = TAU * i / 6 + .5 * k + .26; martillo(L, recto(*pol(r * (.2 + .68 * min(1, k * 1.3) ** .75), a), a + k * 5, z), z, 2, 1 - k)
        h.lienzo(L.contorno())
    L = h.lienzo(); chispas_(L, k, r * 1.05, 24, 8, ORO, g=3.4); h.lienzo(L.contorno()); return h


# ═══ Ave del trueno ═══
COBER = R5('0a0e30 2c4cb4 5a8cf0 a8d4ff f0faff')  # plumas cortas, más claras
def pluma(L, b, a, l, g, R=PLUMA, luz=0., punta=None, tp=.55, brilla=False):
    """Pluma larga que nace en b y apunta hacia `a`. punta: de qué color lleva el extremo, desde la parte tp."""
    q = recto(*b, a); L.p(R, B(q(0, -g * .45), q(l * .45, -g), q(l * .86, -g * .7), q(l, 0), q(l * .86, g * .6), q(l * .45, g), q(0, g * .45), n=4), R=g * 1.1, luz=luz, brilla=brilla)
    if punta: L.p(punta, B(q(l * tp, -g * .9), q(l * .86, -g * .7), q(l, 0), q(l * .86, g * .6), q(l * tp, g * .9), q(l * (tp + .12), 0), n=4), R=g * 1.1, luz=.1, linea=False, brilla=True)
def ala_ave(L, q, A, e, S_, W_, T_, sec, pri, nv, dora=.5, largo=1.):
    """Ala abierta: del hombro S_ a la muñeca W_ y a la punta T_. sec y pri: (desde, hasta) dónde apuntan las plumas del brazo y las de la mano."""
    for j in range(6): x = (j + .2) / 6; pluma(L, q(*lerp(S_, W_, x)), A(lerp(*sec, x)), (25 + 5 * x) * e, 4.1 * e, luz=-.05, punta=ORO if nv > 2 else None, tp=.72)
    for j in range(7): x = j / 6; pluma(L, q(*lerp(W_, T_, x)), A(lerp(*pri, x)), (31 + 5 * sin(pi * x) - 3 * x) * e * largo, 3.9 * e, luz=.02, punta=ORO, tp=dora)
    for j in range(6): x = (j + .4) / 6; pluma(L, q(*lerp(S_, W_, x)), A(lerp(*sec, x) * .96), 15 * e, 4. * e, COBER, 0.)
    for j in range(5): x = (j + .2) / 5; pluma(L, q(*lerp(W_, T_, x)), A(lerp(*pri, x)), 14 * e * largo, 3.7 * e, COBER, .02)
    L.p(PLUMA, [C(q(*S_), q(*W_), 6.4 * e, 4.6 * e), C(q(*W_), q(*T_), 4.6 * e, 2.2 * e)], R=5 * e, luz=.1)
    for j in range(7): x = (j + .5) / 7; b = lerp(S_, W_, x * 1.6) if x < .625 else lerp(W_, T_, (x - .625) * 2.4); pluma(L, q(*b), A(lerp(sec[0], pri[1], x * .8)), 7.5 * e, 3. * e, COBER, .12)
    if nv > 1: L.p(ORO, T([q(*lerp(S_, W_, .1)), q(*(lerp(S_, W_, .5) + V(-3, 0))), q(*lerp(S_, W_, .56)), q(*(W_ + V(-3.4, 0))), q(*(W_ + V(.4, 0))), q(*lerp(W_, T_, .6))], 1.15 * e, .5 * e), linea=False, tono=4, brilla=True)  # un rayo a lo largo del ala
def aguila(L, q, e, t, nv=1, c=None):
    """Águila vista de arriba que vuela hacia +u: unos 140 px de ala a ala con e = 1. c: cuánto abre las alas; si no se dice, aletea."""
    on = lambda f: sin(TAU * (t + f)); s = on(0) if c is None else 0; c = .83 + .17 * on(.25) if c is None else c; o = q(0, 0); A = lambda d: math.atan2(*(q(cos(d), sin(d)) - o)[::-1])
    for i in (-2, 2, -1, 1, 0): pluma(L, q(-15, i * 1.5), A(pi - i * .22 * (1 + .1 * s)), (28 - abs(i) * 2 + 3 * nv) * e, 4.3 * e, punta=ORO if nv > 1 else None, tp=.62)
    for l in (-1, 1):
        k = lambda *r: tuple(x * l for x in r); ala_ave(L, q, A, e, V(8, 6 * l), V(19 - 3 * s, (6 + 27 * c) * l), V(13 - 9 * s, (6 + 45 * c) * l), k(pi - .05, pi - .42), k(pi - .55 - .1 * s, pi - 1.72 - .25 * s), nv, largo=.68 + .32 * c)
    L.p(PLUMA, B(q(-20, 0), q(-12, -7), q(2, -10.4), q(14, -8.4), q(21, 0), q(14, 8.4), q(2, 10.4), q(-12, 7)), R=9 * e, luz=.03)
    for j in range(4):
        for i in range(-1, 2): pluma(L, q(12 - j * 7.6 - abs(i) * 2, i * 5.4), A(pi - i * .22), 9.6 * e, 3.3 * e, COBER if (j + i) % 2 else PLUMA, .06)
    for i in (-1, 1, 0): pluma(L, q(21, i * 3.4), A(pi - i * .4), ((13 if nv < 2 else 17 + 3 * nv) - abs(i) * 3) * e, 2.9 * e, PECHO if nv < 2 else ORO, .05, brilla=nv > 1)  # cresta
    L.p(PECHO, B(q(13, 0), q(17, -6.6), q(25, -7.2), q(33, -4.6), q(36.5, 0), q(33, 4.6), q(25, 7.2), q(17, 6.6)), R=6.4 * e, luz=.04)
    L.p(PICO, B(q(32.4, -3.8), q(38, -3.2), q(43.4, -1.4), q(46.5, 0), q(43.4, 1.4), q(38, 3.2), q(32.4, 3.8), n=4), R=3 * e, luz=.05)
    for l in (-1, 1): L.p(INK, B(q(24, 7.4 * l), q(28, 7.2 * l), q(34, 4.2 * l), q(33, 2.8 * l), q(27, 4.4 * l), n=4), tono=0, linea=False); L.p(AZUL, E(*q(30, 4.9 * l), 1.7 * e, 1.1 * e, A(-.35 * l)), tono=4, linea=False, brilla=True, corte=.3)
def garras(L, x, y, l, e, ab=1.):
    """Pata con tres dedos abiertos que apunta hacia abajo."""
    for j in (-1, 1, 0): b = V(x, y); m = b + V((j * 5.4 + l * 1.) * ab, 5.6 - abs(j) * .8) * e; p = m + V(j * 1.4 * ab - j * 2.2 * (1 - ab), 6.4) * e; L.p(PICO, [C(b, m, 2.3 * e, 2. * e)], R=2 * e, luz=.05); L.p(R5('10101e 2c2c48 5a5a84 a4a8cc ffffff'), C(m, p, 1.9 * e, .5 * e), R=1.6 * e, luz=.2)
def aguila_frente(L, x, y, e, ab, nv=1, pico=.5, esp=1, patas=1.):
    """Águila de frente con las patas en (x, y). ab: 0 alas en alto, 1 abiertas a los costados. pico: cuánto lo abre."""
    O = V(x, y - 30 * e); q = lambda u, v: O + V(u, v) * e; A = lambda d: d
    for i in (-2, 2, -1, 1, 0): pluma(L, q(i * 1.8, 12), pi / 2 - i * .25, (30 - abs(i) * 3 + 3 * nv) * e, 4.8 * e, luz=-.08, punta=ORO if nv > 1 else None, tp=.66)
    for l in (-1, 1):
        M = lambda d, l=l: d if l > 0 else pi - d; a1, a2 = lerp(-1.18, -.3, ab), lerp(-1.42, -.02, ab); S_ = V(9 * l, -13); W_ = S_ + V(cos(a1) * l, sin(a1)) * 29; T_ = W_ + V(cos(a2) * l, sin(a2)) * 20
        ala_ave(L, q, M, e, S_, W_, T_, (a1 + 1.7, a1 + 1.2), (a2 + 1.0, a2 - .22), nv, .5, 1.12)
    for l in (-1, 1): L.p(PLUMA, B(q(3 * l, 4), q(11 * l, 4), q(13 * l, 13), q(9 * l, 22), q(5 * l, 19), n=4), R=5 * e, luz=-.04); garras(L, *q(8.6 * l, 21), l, e, patas)
    L.p(PLUMA, B(q(0, -27), q(8, -22), q(13.4, -12), q(12, 2), q(6, 14), q(0, 18), q(-6, 14), q(-12, 2), q(-13.4, -12), q(-8, -22)), R=12 * e, luz=.03)
    for j in range(5):
        for i in range(-(1 + (j < 4)), 2 + (j < 4)):
            if (i + j) % 2 == 0: pluma(L, q(i * 4.7, -17 + j * 6), pi / 2 - i * .12, 8.4 * e, 3.4 * e, PECHO if j < 2 else COBER, .02)
    h = lambda u, v: q(u * esp, v - 28); Hq = lambda u, v, a: h(*(V(4, 1) + rot((u - 4, v - 1), a)))
    for i in range(3): pluma(L, h(-5, -4 + i * 4), (pi + .5 - i * .42) if esp > 0 else -.5 + i * .42, ((12 if nv < 2 else 15 + 3 * nv) - i * 2) * e, 3 * e, PECHO if nv < 2 else ORO, .05, brilla=nv > 1)
    L.p(PICO, B(Hq(4, 2, pico * .8), Hq(12, 2.2, pico * .8), Hq(16, 3.4, pico * .8), Hq(10, 5.6, pico * .8), Hq(4, 5, pico * .8), n=4), R=2.4 * e, luz=-.1)
    L.p(PECHO, B(h(-8, 3), h(-8, -5), h(-2, -9.6), h(5, -8.6), h(9.4, -4), h(9, 1), h(4, 4), h(4, 10), h(-4, 11)), R=7 * e, luz=.05)
    L.p(PICO, B(h(6.6, -5.6), h(13, -5.6), h(18.6, -2), h(19.4, 4.4), h(16, 1.6), h(11, 1.4), h(6.6, 1.6), n=4), R=3.4 * e, luz=.05)
    L.p(INK, B(h(-.6, -6), h(5, -4.6), h(8.4, -2.6), h(4, -.8), h(.4, -2.4), n=4), tono=0, linea=False); L.p(AZUL, E(*h(4.2, -2.9), 2 * e, 1.3 * e), tono=4, linea=False, brilla=True, corte=.3)


def plumas_(L, k, r, n, sem=0, l=15., ap=1., sube=0., desde=0.):
    """Plumas que salen volando y giran mientras caen."""
    if k < desde: return
    k = (k - desde) / (1 - desde)
    for i in range(n): a = TAU * (i + .7 * al(i, sem)) / n; d = r * (.3 + .72 * k ** .7) * (.72 + .36 * al(i, sem + 1)); z = l * (.75 + .5 * al(i, sem + 2)) * (1 - .45 * k); pluma(L, pol(d, a) * V(1, ap) + V(0, -sube * sin(pi * min(1, k * .8))), a + (al(i, sem + 3) - .5) * 5 * k, z, z * .17, (PLUMA, COBER, ORO)[i % 3], .06, ORO if i % 3 < 2 else None, .6, i % 3 == 2)
def zarpazo(L, k, r, a, n=3, R=ORO, sem=0):
    """Tres arañazos de luz que se dibujan de un tirón y se borran desde el principio."""
    x1, x0 = min(1, .3 + k * 2.6), max(0, (k - .34) / .62)
    for i in range(n):
        o = (i - (n - 1) / 2) * r * .52; q = [rot((o + r * .26 * sin(pi * u) - r * .13, lerp(-r, r, u) * (1 - .1 * abs(i - (n - 1) / 2))), a) for u in np.linspace(x0, x1, 12)] if x1 > x0 else []
        for gg, tn in ((r * .125, 2), (r * .078, 3), (r * .04, 4)): q and L.p(R, [C(p, s, max(.3, gg * sin(pi * min(.97, lerp(x0, x1, u / 11) + .03))), max(.3, gg * sin(pi * min(.97, lerp(x0, x1, (u + 1) / 11) + .03)))) for u, (p, s) in enumerate(zip(q, q[1:]))], linea=False, tono=tn, brilla=True, corte=.4)
def corona_(L, r, j, R, g=2.6, n=18, amp=.07, ap=1.):
    """Aro hecho de un rayo quebrado."""
    q = [pol(r * (1 + amp * (al(i, j) - .5) * 2), TAU * i / n) * V(1, ap) for i in range(n)]; q.append(q[0])
    for gg, tn in ((g, 1), (g * .5, 4)): L.p(R, [C(a, b, gg) for a, b in zip(q, q[1:])], linea=False, tono=tn, brilla=True)
def cadena_ave(t, nv):
    w, a = {1: (48, 32), 2: (48, 44), 3: (64, 60)}[nv]; h = tira(w, a); L = h.lienzo(); j = int(t * 4 + .01) * 5 + nv * 20 + 7
    if nv > 1: zigzag(L, w, AZUL, {2: 15, 3: 21}[nv], 2, j + 40, 6)
    if nv > 2: zigzag(L, w, ORO, 21, 2, j + 60, 7)
    zigzag(L, w, ORO, {1: 9, 2: 10, 3: 13}[nv], {1: 3, 2: 3.6, 3: 4.4}[nv], j, {1: 6, 2: 6, 3: 8}[nv]); h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(nv): pluma(L, ((al(i, j + 5) - .5) * (w - 24), (al(i, j + 6) - .5) * (a - 14)), TAU * al(i, j + 7), 9 + nv, 2, PLUMA, .1, ORO, .6)
    h.lienzo(L.contorno()); return h
def vuela_ave(t, nv): h = Hoja(74, 6); e = {1: .56, 2: .66, 3: .78}[nv]; L = h.lienzo(); j = int(t * 4 + .01); [rayo(L, [(-16 * e, l * 44 * e), (-44 * e, l * 48 * e), (-70 * e, l * 40 * e)], 1.9, ORO, j * 3 + l, 7) for l in (-1, 1)]; aguila(L, recto(6, 0, 0, e), e, t, nv); h.lienzo(L.contorno()); return h
def golpe_ave(k, nv):
    r = {1: 24, 2: 30, 3: 38}[nv]; h = Hoja(r, 20); L = h.lienzo(); k < .3 and destello_(L, r * (.9 - 1.4 * k), k, AZUL, 8, .3); plumas_(L, k, r, 3 + nv, nv, 11 + 2 * nv, desde=.1); h.lienzo(L.contorno()); L = h.lienzo()
    if nv > 2: zarpazo(L, max(0, k - .1), r * .86, -.5, 3, AZUL)
    zarpazo(L, k, r * .96, .5, 3, ORO); h.lienzo(L.contorno()); return h
def descarga_ave(k, r=50):
    """El águila abre las alas de golpe y se deshace en plumas."""
    h = Hoja(r, 24); L = h.lienzo(); e = min(1, .4 + 1.7 * k); g = apaga_(k, .5); j = int(k * 8)
    if k < .9: corona_(L, r * .97 * e, j, AZUL, 1 + 2.4 * g)
    if k < .7: [rayo(L, [pol(r * .25, TAU * i / 8 + j), pol(r * .88 * e, TAU * i / 8 + j + .2)], 3 * g + .6, ORO, i + j * 5, 6) for i in range(8)]
    k < .4 and destello_(L, r * (.95 - k), k, ORO, 8, .2); plumas_(L, k, r, 9, 3, 17, desde=.45); h.lienzo(L.contorno())
    if k < .72: L = h.lienzo(); z = .72 * (.8 + .2 * min(1, k * 4)); aguila_frente(L, 0, 27, z, min(1, k * 2.1), 2, .8); h.lienzo(L.contorno())
    return h
def cielo_ave(k, nv):
    """El águila se tira en picada, clava las garras y abre las alas."""
    alto = 470; h = alta({1: 82, 2: 96, 3: 112}[nv], alto); r = {1: 38, 2: 46, 3: 56}[nv]; e = {1: .86, 2: 1., 3: 1.16}[nv]; j = int(k * (6 + nv)); g = 1 - k * .85; L = h.lienzo()
    for f, R in ((0, ORO), (.16, AZUL), (.3, ORO))[:nv]: u = max(0, k - f) / (1 - f); k >= f and onda_(L, u, r * 1.15, R, 6, .5, 9, 3)
    for i in range(6 + nv): a = TAU * i / (6 + nv) + .3; z = r * min(1, .5 + k) * 1.1; k < .85 and rayo(L, [(0, 0), pol(z, a) * V(1, .46)], 2.6 * g + .4, AZUL if i % 2 else ORO, i + j * 3, 5)
    if k < .74:
        if nv > 2: [rayera(L, k, x, 4.6 * g, AZUL, j, s, y1=-8) for x, s in ((-56, 5), (56, 9))]
        q = rayera(L, k, 0, {1: 6.6, 2: 8.4, 3: 10.4}[nv] * g, ORO, j, 0); ramas_(L, q, j, ORO if nv < 2 else AZUL, 2 + nv, 2.3)
    k < .36 and destello_(L, r * (1.6 - 2 * k), k, ORO, 8, .2, .62, (0, -6)); plumas_(L, k, r * 1.25, 7 + 3 * nv, 5, 17 + 3 * nv, .6, 40, .5); h.lienzo(L.contorno())
    if k < .78: L = h.lienzo(); aguila_frente(L, 0, 2 - 30 * max(0, 1 - k * 9) - 16 * max(0, k - .5), e, .04 + .96 * sin(pi * min(1, k * 1.15) ** .8) ** .8, nv, .9); h.lienzo(L.contorno())
    return h
def cae_ave(t, nv):
    e = {1: .86, 2: 1., 3: 1.16}[nv]; h = Hoja(130, 40); L = h.lienzo(); j = int(t * 3 + .01); l = 44
    for x, g, R in ((-1, 3, AZUL), (1, 3, AZUL), (0, 7, ORO)): rayo(L, [(x * 30 * e, l - 60), (x * 26 * e, -70), (x * 16, -3 * l)], g, R, j * 3 + x, 7)
    aguila_frente(L, 0, l - 2, e, .02 + .06 * sin(TAU * t), nv, 1, patas=1.25); h.lienzo(L.contorno()); return h
def salta_ave(t, sem=0, amp=10, g=3.):
    h = tira(48, 36); L = h.lienzo(); j = int(t * 4 + .01) * 3 + sem; zigzag(L, 48, AZUL, amp * 1.3, 2.2, j + 30, 5); zigzag(L, 48, ORO, amp, g, j); pluma(L, (-8 + 16 * al(j, 1), (al(j, 2) - .5) * 16), TAU * al(j, 3), 10, 2, PLUMA, .1, ORO, .6); h.lienzo(L.contorno()); return h
EMBLEMA = [(0, -19), (4, -15), (5, -9), (13, -15), (27, -18), (41, -11), (31, -9), (34, -3), (24, -4), (25, 3), (15, 0), (8, 5), (13, 17), (5, 14), (0, 20)]
def rebote_ave(t, r=57):
    """Sello del águila en el piso: ahí vuelve a caer."""
    h = Hoja(r, 10); L = h.lienzo(); u = .5 + .5 * sin(TAU * t); j = int(t * 6 + .01); corona_(L, r * .95, j, ORO, 2.6, 20, .05, .5); aro_(L, r * .78, 2.2, AZUL, 2, .5); aro_(L, r * .78, .9, AZUL, 4, .5); z = .92 + .08 * u
    q = [(x * z, y * z * .72) for x, y in EMBLEMA]; L.p(AZUL, P(*q, *[(-x, y) for x, y in q[::-1]]), linea=False, tono=2 if u < .5 else 3, brilla=True); q = [(x * .66, y * .6) for x, y in q]; L.p(ORO, P(*q, *[(-x, y) for x, y in q[::-1]]), linea=False, tono=3, brilla=True); h.lienzo(L.contorno()); return h
def esfera_ave(t, nv):
    """Águila que planea adentro de un aro de tormenta. El juego la gira hacia donde va."""
    h = Hoja({1: 66, 2: 74, 3: 90}[nv], 8); L = h.lienzo(); j = int(t * 8 + .01); e = {1: .84, 2: .92, 3: 1.}[nv]; r = {1: 60, 2: 62, 3: 68}[nv]; L.p(NOCHE_, E(0, 0, r), linea=False, tono=1, alfa=70); h.lienzo(L); L = h.lienzo()
    corona_(L, r, j, AZUL, 2.6, 28, .1); nv > 1 and corona_(L, r * .8, j + 9, ORO, 2., 22, .1)
    for i in range(3 + 2 * nv): a = TAU * i / (3 + 2 * nv) + j * .7; rayo(L, [pol(r * .96, a), pol(r * (1.1 + .07 * nv), a + .18)] if i % 2 else [pol(r * .4, a), pol(r * .95, a + .25)], 2.3, ORO if i % 2 else AZUL, i + j * 7, 6)
    h.lienzo(L.contorno()); L = h.lienzo()
    if nv > 2: [aguila(L, recto(-50, l * 49, 0, .36), .36, t + .4, 1) for l in (-1, 1)]
    aguila(L, recto(-1 + 7 * (nv > 2), 0, 0, e), e, t, nv); h.lienzo(L.contorno()); return h
def estalla_ave(k, r=105):
    """Un águila enorme abre las alas y todo estalla en plumas y rayos."""
    h = Hoja(r, 30); L = h.lienzo(); e = min(1, .34 + 1.5 * k); g = apaga_(k, .5); j = int(k * 9); onda_(L, k, r * 1.05, ORO, 11, 1., 12, 2); k < .9 and corona_(L, r * .84 * e, j, AZUL, 1 + 3.6 * g, 22, .06)
    if k < .8: [rayo(L, [pol(r * (.1 + .4 * k), TAU * i / 11 + j), pol(r * .55 * e, TAU * i / 11 + j + .2), pol(r * .97 * e, TAU * i / 11 + j + .05)], 4.8 * g + .6, AZUL if i % 3 == 0 else ORO, i + j * 5, 8) for i in range(11)]
    k < .45 and destello_(L, r * (1. - 1.2 * k), k, ORO, 10, .2); plumas_(L, k, r, 18, 8, 30, desde=.3); h.lienzo(L.contorno())
    if k < .7: L = h.lienzo(); z = 1.5 * (.72 + .28 * min(1, k * 3)); aguila_frente(L, 0, 50, z, min(1, k * 1.9), 3, .9); h.lienzo(L.contorno())
    return h


# ═══ Neón ═══
CIANO = R5('032634 0a7f9c 18d8f0 9af8ff f4ffff'); FUCSIA = R5('2c0430 9a1080 ff2ec4 ff9ae6 fff0fb'); NOCHE = R5('07051c 120c36 241a62 4434a4 8a78ea')
def pista(L, pts, R, g=2.6, nuc=.36):
    """Trazo de neón: color parejo con el centro más claro."""
    q = [V(*p) for p in pts]
    for gg, tn in ((g, 2), (g * nuc, 4 if g > 4.5 else 3)): gg > .5 and L.p(R, [C(a, b, gg / 2) for a, b in zip(q, q[1:])], linea=False, tono=tn, brilla=True, corte=.42)
def nodo(L, x, y, R, r=3., lleno=False):
    """Punto de soldadura: cuadradito con el centro oscuro."""
    x, y = round(x), round(y); L.d(x - r, y - r, R[2], int(2 * r), int(2 * r), True); L.d(x - r + 1, y - r + 1, R[4] if lleno else NOCHE[0], int(2 * r) - 2, int(2 * r) - 2, lleno)
def sobre_(pts, s):
    """Punto que queda a `s` píxeles del comienzo de una línea quebrada."""
    for a, b in zip(pts, pts[1:]):
        a, b = V(*a), V(*b); d = np.hypot(*(b - a))
        if s <= d: return a + (b - a) * s / max(d, 1e-6)
        s -= d
    return V(*pts[-1])
def largo_(pts): return sum(np.hypot(*(V(*b) - V(*a))) for a, b in zip(pts, pts[1:]))
def pedazo(pts, a, b):
    """La parte de la línea que va de la fracción a hasta la b."""
    L_ = largo_(pts); a, b = a * L_, b * L_; out = [sobre_(pts, a)]; s = 0
    for p, q in zip(pts, pts[1:]): s += np.hypot(*(V(*q) - V(*p))); a < s < b and out.append(V(*q))
    return out + [sobre_(pts, b)]
def cadena_neon(t, nv):
    w, a = {1: (48, 34), 2: (64, 44), 3: (80, 60)}[nv]; h = tira(w, a); L = h.lienzo(); m = w / 2 + 8
    if nv == 1:
        A = [(-m, 0), (-17, 0), (-10, -7), (5, -7), (12, 0), (m, 0)]; pista(L, [(-17, 0), (-10, 7), (0, 7)], FUCSIA, 2.4); pista(L, [(12, 0), (17, 6), (21, 6)], FUCSIA, 2.4); pista(L, A, CIANO, 3.6); nodo(L, 2, 7, FUCSIA, 3); nodo(L, 21, 7, FUCSIA, 2); nodo(L, -17, 0, CIANO, 3); ps = ((A, CIANO),)
    elif nv == 2:
        f = lambda s: [(-m, -7 * s), (-25, -7 * s), (-11, 7 * s), (9, 7 * s), (23, -7 * s), (m, -7 * s)]; A, B_ = f(1), f(-1)
        for s, R in ((1, FUCSIA), (-1, CIANO)): pista(L, [(-8, 7 * s), (-2, 13 * s), (6, 13 * s)], R, 2.4); nodo(L, 8, 13 * s, R, 3); pista(L, [(-25, 7 * s), (-29, 11 * s), (-29, 14 * s)], R, 2.4); nodo(L, -29, 15 * s, R, 2)
        pista(L, B_, FUCSIA, 3.8); pista(L, A, CIANO, 3.8); nodo(L, -18, 0, CIANO, 3, True); nodo(L, 16, 0, FUCSIA, 3, True); ps = ((A, CIANO), (B_, FUCSIA))
    else:
        f = lambda s: [(-m, 13 * s), (-27, 13 * s), (-20, 20 * s), (20, 20 * s), (27, 13 * s), (m, 13 * s)]; A, B_, D = f(-1), f(1), [(-m, 0), (m, 0)]
        for s in (-1, 1):
            for x in (-7, 0, 7): pista(L, [(x, 11 * s), (x, 20 * s)], FUCSIA if x else CIANO, 2)
            pista(L, [(27, 13 * s), (31, 9 * s), (35, 9 * s)], CIANO, 2.2); nodo(L, 35, 9 * s, CIANO, 2)
        pista(L, D, CIANO, 6, .5); pista(L, A, FUCSIA, 3.6); pista(L, B_, FUCSIA, 3.6); ps = ((A, FUCSIA), (B_, FUCSIA), (D, CIANO)); [nodo(L, x, 20 * s, FUCSIA, 3) for x in (-20, 20) for s in (-1, 1)]
        L.p(NOCHE, P((-12, -12), (12, -12), (12, 12), (-12, 12)), R=3, tono=1); L.p(CIANO, [P((-12, -12), (12, -12), (12, 12), (-12, 12)), ('-', P((-10.4, -10.4), (10.4, -10.4), (10.4, 10.4), (-10.4, 10.4)))], linea=False, tono=2, brilla=True)
        z = 5 + 1.4 * sin(TAU * t); L.p(FUCSIA, P((-z - 1, 0), (0, -z - 1), (z + 1, 0), (0, z + 1)), linea=False, tono=2, brilla=True); L.p(FUCSIA, P((-z + 2, 0), (0, -z + 2), (z - 2, 0), (0, z - 2)), linea=False, tono=4, brilla=True)
    for pts, R in ps:  # pulsos de luz que corren por las pistas
        for j in range(nv if nv < 3 else 2): x = ((t + j / (nv if nv < 3 else 2)) % 1) * w - w / 2; q = [sobre_(pts, s) for s in np.linspace(0, largo_(pts), 90)]; p = min(q, key=lambda v: abs(v[0] - x)); bloque(L, *p, R, 5 if nv < 3 else 6, 4)
    h.lienzo(L.contorno()); return h
def marco(L, r, R, g, giro=0., hueco=0., ap=1., c=(0, 0), tono=None):
    """Cuadrado de neón de medio lado r. hueco: cuánto de cada lado falta en el medio (quedan las esquinas)."""
    q = [V(*c) + rot(p, giro) * V(1, ap) for p in ((-r, -r), (r, -r), (r, r), (-r, r))]
    for a, b in zip(q, q[1:] + q[:1]):
        for u, v in ((0, .5 - hueco / 2), (.5 + hueco / 2, 1)) if hueco else ((0, 1),): pista(L, [lerp(a, b, u), lerp(a, b, v)], R, g) if tono is None else L.p(R, C(lerp(a, b, u), lerp(a, b, v), g / 2), linea=False, tono=tono, brilla=True, corte=.4)
def pixeles(L, k, r, n, sem=0, tam=4., ap=1., sube=0.):
    """Cuadraditos que salen disparados y se achican."""
    for i in range(n): a = TAU * (i + .7 * al(i, sem)) / n; d = r * (.25 + .85 * k ** .7) * (.65 + .45 * al(i, sem + 1)); bloque(L, cos(a) * d, sin(a) * d * ap - sube * k * (.5 + al(i, sem + 3)), (CIANO, FUCSIA)[i % 2], tam * (1.15 - k) * (.6 + .7 * al(i, sem + 2)), 3 if k < .5 else 2)
def golpe_neon(k, nv):
    r = {1: 22, 2: 28, 3: 35}[nv]; h = Hoja(r, 14); L = h.lienzo(); e = min(1, .35 + k * 1.3); g = lerp(3.6, 1.2, k)
    if k < .3: z = r * (.62 - k); L.p(CIANO, P((-z, 0), (0, -z), (z, 0), (0, z)), tono=4, linea=False, brilla=True)
    marco(L, r * .74 * e, CIANO, g, 0, .15 + .6 * k); marco(L, r * .6 * e, FUCSIA, g, pi / 4 + k * .6, .6 * max(0, k - .2))
    if nv > 2: marco(L, r * .9 * e, FUCSIA, g * .8, 0, .7)
    pixeles(L, k, r, 8 + 3 * nv, nv, 4.4 + .5 * nv); h.lienzo(L.contorno()); return h
def rama(a, r, lado, r0=.16):
    """Pista que sale del centro, dobla una vez y sigue hasta r."""
    return [pol(r * r0, a), pol(r * .44, a), pol(r * .62, a + .26 * lado), pol(r * .95, a + .26 * lado * .9)]
def placa(L, k, r, n, sem=0, g=3.):
    """Pistas que se dibujan desde el centro hacia afuera y se borran en el mismo orden."""
    a, b = max(0, (k - .42) / .5), min(1, .25 + k * 2.1)
    for i in range(n):
        q = rama(TAU * i / n, r * (1 if i % 2 else .8), 1 if i % 2 else -1); R = (CIANO, FUCSIA)[i % 2]
        if a < b and a < .98: pista(L, pedazo(q, a, b), R, lerp(g, g * .6, k)); b >= 1 and a < .8 and nodo(L, *q[-1], R, 3)
def descarga_neon(k, r=50):
    h = Hoja(r, 16); L = h.lienzo(); placa(L, k, r, 12); e = min(1, .3 + 1.5 * k); g = lerp(3.8, 1.2, k); oc = lambda z, f: [pol(z, TAU * i / 8 + f) for i in range(9)]
    q = oc(r * e, pi / 8); [pista(L, pedazo([a, b], .5 * max(0, k - .35), 1 - .5 * max(0, k - .35)), CIANO, g) for a, b in zip(q, q[1:])]
    if k < .7: q = oc(r * .62 * e, 0); [pista(L, [a, b], FUCSIA, g * .8) for a, b in zip(q, q[1:])]
    if k < .4: z = r * (.5 - k); L.p(CIANO, P((-z, 0), (0, -z), (z, 0), (0, z)), tono=3, linea=False, brilla=True); z *= .6; L.p(CIANO, P((-z, 0), (0, -z), (z, 0), (0, z)), tono=4, linea=False, brilla=True)
    pixeles(L, k, r, 14, 4, 5); h.lienzo(L.contorno()); return h
def cielo_neon(k, nv):
    """Haz que baja desde arriba envuelto en marcos; en el piso se abre una retícula."""
    W = {1: 8, 2: 10.5, 3: 13}[nv]; alto = 470; h = alta({1: 62, 2: 76, 3: 96}[nv], alto); g = apaga_(k, .42); an = W * (.35 + 1.15 * min(1, k * 5)) * (.25 + .75 * g); ap = .5; n = {1: 4, 2: 5, 3: 6}[nv]; L = h.lienzo()
    marcos = [(-26 - (alto - 40) * ((j + .5 * k + .15) / n) ** 1.1, j) for j in range(n)]
    def aro(y, j, cara):  # marco que rodea el haz: primero la mitad de atrás y después la de adelante
        z = (an + 9 + 3 * nv) * (1 + .5 * k); q = [(-z, y), (0, y - z * .42 * cara), (z, y)]; pista(L, q, FUCSIA if j % 2 else CIANO, lerp(3.2, 1.2, k))
    if k < .84: [aro(y, j, 1) for y, j in marcos]
    if nv > 2 and k < .8:
        for l in (-1, 1): x = l * (an + 24); L.p(FUCSIA, P((x - 3.4 * g, -alto), (x + 3.4 * g, -alto), (x + 3.4 * g, -8), (x - 3.4 * g, -8)), linea=False, tono=2, brilla=True); L.p(FUCSIA, P((x - 1.3, -alto), (x + 1.3, -alto), (x + 1.3, -8), (x - 1.3, -8)), linea=False, tono=4, brilla=True)
    paso = 30; cae = k * 260
    tramos_ = [(-alto, 0)] if k < .5 else [(-alto + j * paso + (cae % paso) - paso, -alto + j * paso + (cae % paso) - paso * lerp(.1, .8, (k - .5) * 2)) for j in range(alto // paso + 1)]  # al apagarse se corta en rayas
    for y0, y1 in tramos_:
        y0, y1 = max(-alto, y0), min(0, y1)
        if y1 - y0 < 2: continue
        for z, R, tn in ((an + 3, CIANO, 1), (an, CIANO, 2), (an * .5, CIANO, 3), (an * .26, CIANO, 4)): L.p(R, P((-z, y0), (z, y0), (z, y1), (-z, y1)), linea=False, tono=tn, brilla=tn > 1)
    if k < .5:
        for j in range(int(alto / 13)): y = -alto + j * 13 + (cae % 13); y < -6 and [L.d(l * (an - 2) - 2, y, CIANO[1], 4, 2, True) for l in (-1, 1)]
    if k < .84: [aro(y, j, -1) for y, j in marcos]
    for i in range(10 + 6 * nv): l = 1 if i % 2 else -1; y = -alto * al(i, 3) * .96 + cae * .8; y < -14 and bloque(L, l * (an + 7 + 14 * al(i, 4)), y, (FUCSIA, CIANO)[i % 2 ^ (i % 3 == 0)], (3 + 3 * al(i, 5)) * (1.1 - k), 3)
    h.lienzo(L.contorno()); L = h.lienzo(); r = {1: 34, 2: 41, 3: 50}[nv]; e = min(1, .4 + 1.4 * k)  # piso
    for j, R in enumerate((CIANO, FUCSIA, CIANO)[:1 + nv]):
        u = min(1, max(0, k * 1.35 - j * .16)); u > 0 and marco(L, r * (.42 + .62 * u) * .78, R, lerp(3.4, 1., u), pi / 4, .7 * max(0, u - .4), ap)
    for a in range(4): b = a * pi / 2; pista(L, [pol(r * (.2 + .5 * k), b) * V(1, ap), pol(r * 1.16 * e, b) * V(1, ap)], FUCSIA if a % 2 else CIANO, lerp(3, 1, k)); nodo(L, *(pol(r * 1.16 * e, b) * V(1, ap)), FUCSIA if a % 2 else CIANO, 3 if k < .6 else 2)
    if k < .5: z = r * (.7 - k); L.p(CIANO, P((-z, 0), (0, -z * ap), (z, 0), (0, z * ap)), tono=3, linea=False, brilla=True); L.p(CIANO, P((-z * .6, 0), (0, -z * .6 * ap), (z * .6, 0), (0, z * .6 * ap)), tono=4, linea=False, brilla=True)
    h.lienzo(L.contorno()); L = h.lienzo(); pixeles(L, k, r * 1.15, 10 + 4 * nv, 7, 5, ap, 34); h.lienzo(L); return h
def escalera(L, a, b, R, sem, n=3, g=2.4):
    """Chispazo a los saltos, en ángulo recto."""
    a, b = V(*a), V(*b); q = [a]
    for i in range(n): m = lerp(a, b, (i + .35 + .6 * al(i, sem)) / n); q += [V(m[0], q[-1][1]), V(m[0], m[1] + (al(i, sem + 1) - .5) * 8)] if (i + sem) % 2 else [V(q[-1][0], m[1]), V(m[0] + (al(i, sem + 1) - .5) * 8, m[1])]
    pista(L, q + [b], R, g)
def salta_neon(t, g=2.6, amp=7, R=(CIANO, FUCSIA), sem=0):
    h = tira(48, 36); L = h.lienzo(); j = int(t * 4 + .01) * 3 + sem
    for c in (1, 0):
        y = [0] + [round((al(i, j + 7 * c) - .5) * 2 * amp * (1 + .5 * c)) for i in range(4)] + [0]; q = [(-30, 0)]
        for i in range(6): x = -24 + i * 9.6 + (al(i, j + 2) - .5) * 4 * (0 < i < 5); q += [(x, q[-1][1]), (x, y[i])]
        pista(L, q + [(30, 0)], R[c], g * (1 if not c else .8))
    h.lienzo(L.contorno()); return h
def rebote_neon(t, r=57):
    """Mira cuadrada en el piso que se va cerrando."""
    h = Hoja(r, 10); L = h.lienzo(); ap = .5; z = r * .68; u = .5 + .5 * sin(TAU * t); marco(L, z, CIANO, 3.2, pi / 4, .45, ap); marco(L, z * (.72 - .1 * u), FUCSIA, 2.8, pi / 4, 0, ap); marco(L, z * (.34 - .08 * u), CIANO, 2.4, pi / 4, 0, ap)
    for a in range(4): b = a * pi / 2; pista(L, [pol(r * (.5 - .08 * u), b) * V(1, ap), pol(r * .96, b) * V(1, ap)], FUCSIA, 2.6); nodo(L, *(pol(r * .96, b) * V(1, ap)), FUCSIA, 3)
    bloque(L, 0, 0, CIANO, 6 if u > .5 else 4, 4); h.lienzo(L.contorno()); return h

# la esfera: alambres en tres dimensiones
def gira3(p, ry, rx): x, y, z = p; x, z = x * cos(ry) + z * sin(ry), -x * sin(ry) + z * cos(ry); return np.array([x, y * cos(rx) - z * sin(rx), y * sin(rx) + z * cos(rx)])
def alambre(L, curvas, R, g=1.7, atras=1.1, cara=1, tono=2):
    """Líneas 3D: las del lado de atrás (cara=0) van finas y apagadas. curvas: listas de puntos (x, y, z)."""
    for c in curvas:
        s = [C(a[:2], b[:2], (g if cara else atras) / 2) for a, b in zip(c, c[1:]) if ((a[2] + b[2]) / 2 > 0) == bool(cara)]
        if s: L.p(R, s, linea=False, tono=tono if cara else 1, brilla=True, corte=.34)
def globo(r, giro, inc, nm=4, lat=(-.62, 0, .62)):
    n = 36; an = [TAU * i / n for i in range(n + 1)]; return [[gira3((cos(a) * cos(f) * r, sin(a) * r, cos(a) * sin(f) * r), 0, inc) for a in an] for f in (giro + pi * j / nm for j in range(nm))] + [[gira3((cos(a) * cos(l) * r, sin(l) * r, sin(a) * cos(l) * r), 0, inc) for a in an] for l in lat]
def cubo(r, ry, rx): v = [gira3((x * r, y * r, z * r), ry, rx) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; return [[v[i], v[j]] for i in range(8) for j in range(i + 1, 8) if bin(i ^ j).count('1') == 1]
def orbita3(r, inc, lado, n=40): return [rot((cos(TAU * i / n) * r, sin(TAU * i / n) * r * sin(inc)), lado).tolist() + [sin(TAU * i / n)] for i in range(n + 1)]
def teseracto(L, r, t, g=2.2):
    """Hipercubo que se da vuelta sobre sí mismo: gira un cuarto de vuelta en la cuarta dimensión y queda igual que al principio."""
    a = t * pi / 2; out = []; VIO = R5('14103c 3c2ea8 7a66ff bcb0ff f4f0ff')
    for i in range(16): x, y, z, w = [1 if i >> b & 1 else -1 for b in range(4)]; x, w = x * cos(a) - w * sin(a), x * sin(a) + w * cos(a); k = 1.55 / (2.75 - w); out.append((gira3((x * k * r, y * k * r, z * k * r), .5, .42), w))
    for i, j in sorted(((i, j) for i in range(16) for j in range(i + 1, 16) if bin(i ^ j).count('1') == 1), key=lambda p: out[p[0]][0][2] + out[p[1]][0][2]):
        (p, w1), (q, w2) = out[i], out[j]; z = (p[2] + q[2]) / 2 / r; m = (w1 + w2) / 2; L.p(CIANO if m > .35 else FUCSIA if m < -.35 else VIO, C(p[:2], q[:2], (g if z > -.1 else g * .7) / 2), linea=False, tono=3 if z > .25 else 2 if z > -.3 else 1, brilla=True, corte=.36)
    for p, w in out: p[2] > 0 and bloque(L, *p[:2], CIANO if w > 0 else FUCSIA, 4, 4)
def esfera_neon(t, nv):
    r = {1: 53, 2: 54, 3: 57}[nv]; h = Hoja({1: 60, 2: 74, 3: 84}[nv], 8); L = h.lienzo(); L.p(NOCHE, E(0, 0, r), linea=False, tono=1, alfa=130); h.lienzo(L); L = h.lienzo(); G_ = globo(r, t * pi / 4, .35) if nv < 3 else []; O_ = [(orbita3(70, .28, .42), FUCSIA)] if nv == 2 else [(orbita3(78, .3, .45), FUCSIA), (orbita3(78, .3, -.45), CIANO)] if nv == 3 else []
    def orbitas(cara):
        for o, R in O_:
            alambre(L, [o], R, 2.2, 1.4, cara)
            for j in range(4): i = (t / 4 + j / 4) % 1 * 40; p = o[int(i) % 40]; (p[2] > 0) == bool(cara) and bloque(L, p[0], p[1], R, 7 if cara else 5, 4 if cara else 2)
    orbitas(0); alambre(L, G_, CIANO, cara=0)
    if nv < 3: cb = cubo({1: 15, 2: 23}[nv], t * pi / 2, .5); alambre(L, cb, FUCSIA, 2, 1.6, 0); alambre(L, cb, FUCSIA, 2.4, 1.6, 1); bloque(L, 0, 0, CIANO, 7 + 2 * nv + 2 * sin(TAU * t), 4)
    else: aro_(L, r, 2.6, CIANO, 2); teseracto(L, 34, t)
    j = int(t * 8 + .01)
    for i in range((2, 3, 2)[nv - 1]): a = TAU * i / (2, 3, 2)[nv - 1] + j * 2.1; escalera(L, pol(12, a), pol(r - 2, a + .2), CIANO if (i + j) % 2 else FUCSIA, i * 3 + j * 5, 3, 2.2)
    alambre(L, G_, CIANO, 2., cara=1); orbitas(1)
    for i in range(6 + 3 * nv): a = TAU * al(i, 61) + TAU * t * (1 if i % 2 else -1) * (1 + i % 2); bloque(L, *pol(r + 4 * (al(i, 62) - .3), a), (CIANO, FUCSIA)[i % 2], 3 + 2 * al(i, 63), 3)
    h.lienzo(L.contorno()); return h
def estalla_neon(k, r=105):
    h = Hoja(r, 24); L = h.lienzo(); e = min(1, .3 + 1.5 * k); g = lerp(5, 1.4, k); placa(L, k, r, 16, g=4.4); u = max(0, k - .3)
    for z, R, f, m in ((1, CIANO, 0, 12), (.74, FUCSIA, .13, 12), (.46, CIANO, .26, 8)):
        q = [pol(r * z * e * (1.04 if z == 1 else 1), TAU * i / m + f) for i in range(m + 1)]; k < .5 + .5 * z and [pista(L, pedazo([a, b], .6 * u, 1 - .6 * u), R, g * (.6 + .4 * z)) for a, b in zip(q, q[1:])]
    if k < .5: cb = cubo(r * (.2 + .7 * k), k * 2.4, .5); alambre(L, cb, FUCSIA, 4 - 4 * k, 2, 0); alambre(L, cb, FUCSIA, 4 - 4 * k, 2, 1)
    if k < .3: z = r * (.5 - k); L.p(CIANO, P((-z, 0), (0, -z), (z, 0), (0, z)), tono=3, linea=False, brilla=True); z *= .64; L.p(CIANO, P((-z, 0), (0, -z), (z, 0), (0, z)), tono=4, linea=False, brilla=True)
    pixeles(L, k, r * 1.08, 30, 9, 8); h.lienzo(L.contorno()); return h


# ─── Láminas ───
def anota_(asp, cadena, golpe, descarga, cielo, salta, rebote, esfera, chispazo, estalla, vuela=None, cae=None, **me):
    c, r, g = f'cadena_rayos-{asp}', f'rayo_celeste-{asp}', f'relampago_globular-{asp}'; S_ = dict(solido=1)
    for nv, s in NV.items():
        anota(c + s, ya(cadena, nv), 4, 20, tramo=1, **S_); anota(f'{c}{s}_golpe', ya(golpe, nv), 6, 22, True, **S_); anota(f'{r}{s}_golpe', ya(cielo, nv), {1: 7, 2: 8, 3: 9}[nv], {1: 15, 2: 18, 3: 20}[nv], True, r=38, onda=1)
        anota(g + s, ya(esfera, nv), 8, 12 if asp == 'neon' else 14, halo=.6 if asp == 'neon' else .4, **me)
        if vuela: anota(f'{c}{s}_vuela', ya(vuela, nv), 4, 24)
        if cae: anota(f'{r}{s}_cae', ya(cae, nv), 3, 20, r=38, recto=1)
    for p in (r + '_salta', g + '_chispazo'): anota(p + '_golpe', ya(golpe, 1), 6, 22, True)
    anota(c + '_descarga', ya(descarga), 8, 22, True, r=50, **S_); anota(r + '_salta', ya(salta), 4, 18, tramo=1, **S_); anota(r + '_rebote', ya(rebote), 6, 14, r=57); anota(g + '_chispazo', ya(chispazo), 4, 20, tramo=1, **S_); anota(g + '_estalla', ya(estalla), 9, 22, True, r=105)
anota_('neon', cadena_neon, golpe_neon, descarga_neon, cielo_neon, salta_neon, rebote_neon, esfera_neon, lambda t: salta_neon(t, 3, 9, (FUCSIA, CIANO), 30), estalla_neon)
anota_('martillos', cadena_martillo, golpe_martillo, descarga_martillo, cielo_martillo, salta_martillo, rebote_martillo, esfera_martillo, ya(salta_martillo, 30, 12, 2.8), estalla_martillo, vuela_martillo, cae_martillo)
anota_('ave', cadena_ave, golpe_ave, descarga_ave, cielo_ave, salta_ave, rebote_ave, esfera_ave, ya(salta_ave, 30, 12, 2.8), estalla_ave, vuela_ave, cae_ave, rumbo=1)
