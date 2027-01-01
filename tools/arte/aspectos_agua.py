"""Aspectos del Látigo de agua, la Ola y las Burbujas: Gran ola, Tiburones y Kraken. Qué lámina lleva cada dibujo está al final.

Todo se dibuja mirando a la derecha, con `arriba` en y negativo, y una función q(u, v) lo lleva a su lugar: derecho, girado o
doblado sobre un arco. t = fase del ciclo 0..1; k = avance 0..1."""
from aspectos import *

INDIGO = R5('0b1840 1b3c84 2c66b4 7fbbe0 cfe9ee'); CREMA = R5('14305e 9fbccc ece8d2 fffae6 fffdf4')  # Gran ola: azul de grabado y espuma crema
LOMO = R5('0a1628 22405e 47718f 84aec6 c6e2ec'); PANZA = R5('2c4458 8ba5b4 d2dfe0 f4f6ee ffffff'); BOCA = R5('22040a 5c0e18 a32632 dc4e4c ff9c8a'); DIEN = R5('3a3a48 b8b4a8 f0ead8 fffdf0 ffffff')  # Tiburones
PULPO = R5('120a34 3a1e7c 6a3cc0 a47cec dcc4ff'); VENT = R5('3a1040 a8467c ee8cae ffc4d2 fff0f2')  # Kraken
AGUA = R5('06224e 0f55a8 2a94e0 8ce0ff f0fcff'); HONDO = R5('08103a 1a2f86 2f62c8 6fb4f2 dcf2ff')  # agua de siempre y agua profunda


# ─── Lugares ───
def recto(x=0, y=0, a=0., e=1., esp=1): return lambda u, v: V(x, y) + rot((u * e, v * e * esp), a)
def arco(r, a, e=1.): return lambda u, v: pol(r - v * e, a + u * e / r)  # gira alrededor del jugador en el sentido del reloj
def linea(x, y, a, L_, dobla, n=30):
    """Camina L_ píxeles desde (x, y) hacia `a`; dobla(s) es cuánto se tuerce por píxel."""
    p = [V(x, y)]; d = L_ / n
    for i in range(n): a += dobla((i + .5) / n) * d; p.append(p[-1] + V(cos(a), sin(a)) * d)
    return p
def pinta(h, lev, R, brilla=True, linea=True, alfa=255):
    """Pasa una grilla de tonos (0 = vacío, 1 a 4) a píxeles con contorno."""
    m = lev > 0; e = dil(m) & ~m & linea; im = np.zeros_like(h.im); im[m | e, :3] = np.array(R, np.uint8)[lev[m | e]]; im[m | e, 3] = alfa
    h.im = sobre(h.im, im); h.em[m | e] = im[m | e] if brilla else 0; h.em[m | e, 3] = 255 * brilla
def gotas(h, pts, R=AGUA):
    """pts: (x, y, tamaño) de gotas sueltas. Las más chicas son un punto sin contorno."""
    L, q = h.lienzo(), h.lienzo()
    for x, y, g in pts:
        if g > 1.6: L.p(R, E(x, y, g), R=g, luz=.25, brilla=True)
        elif g > .5: q.d(x, y, R[3], *(2 if g > 1 else 1,) * 2, True)
    h.lienzo(L.contorno()); h.lienzo(q)


# ═══ Gran ola ═══
def garra(L, b, a, l, e, lado=1, R=CREMA):
    """Dedo de espuma que nace en `b`, sale hacia `a` y se cierra como una garra hacia `lado`."""
    p = linea(*b, a, l, lambda s: lado * (.25 + 1.9 * s) * 1.25 / l, 9); L.p(R, [C(p[i], p[i + 1], lerp(e, .7, (i / 9) ** .8), lerp(e, .7, ((i + 1) / 9) ** .8)) for i in range(9)], R=e * 1.5, luz=.12, brilla=True); return p
def cresta_ola(L, O, no, dd, s, n, g, t, desde, lado, sem=0, fino=1.7):
    """Borde de espuma con garras a lo largo de la línea O (normales no, direcciones dd). lado: hacia dónde se cierran."""
    at = lambda A, x: np.array([np.interp(x, s, A[:, 0]), np.interp(x, s, A[:, 1])])
    for cara in (1, 0):  # las chicas de atrás y después las grandes
        for i in range(n + cara):
            x = lerp(desde, 1, (i + (.1 if cara else .5)) / n); x = min(1, x); k = (.5 + .6 * (x - desde) / (1 - desde)) * (.72 if cara else 1); o, d = at(no, x), at(dd, x); a = math.atan2(*(o * (1 - .25 * x) + d * (.35 + .55 * x))[::-1]) + .1 * sin(TAU * (t + al(i, sem + cara)))
            garra(L, at(O, x) - o * 3, a, g * k * (.92 + .25 * al(i, sem + 2)), max(fino, g * k * .17), lado)
    if g > 9: L.p(CREMA, [E(*at(O, lerp(desde, 1, i / (n * 2))), g * (.1 + .1 * al(i, sem + 5)) * (.5 + .7 * i / (n * 2))) for i in range(n * 2 + 1)], R=g * .3, luz=.1, brilla=True)
def rizo(h, pts, w, n=7, g=14., desde=.45, lado=-1, franjas=3, t=0., sem=0, fino=1.7):
    """Ola que se enrosca: cuerpo a franjas sobre la línea `pts`, de ancho w(s), y garras de espuma del lado de afuera."""
    p = np.array(pts, float); N = len(p); d = np.gradient(p, axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-6); nn = np.stack([-d[:, 1], d[:, 0]], 1) * lado; s = np.linspace(0, 1, N); an = np.array([w(x) for x in s])[:, None]
    O, I = p + nn * an * .5, p - nn * an * .5; L = h.lienzo(); L.p(INDIGO, P(*O, *I[::-1]), tono=1, brilla=True)
    for j in range(franjas):  # franjas claras entre medio del azul, como en los grabados
        f = .5 - (j + .62) / franjas; m = slice(int(N * .05 * (j + 1)), int(N * (1 - .03 * j))); q = (p + nn * an * f)[m]; gr = (an[m] * .5 * (.44, .3, .2)[min(j, 2)] / franjas * 1.35)[:, 0]
        if j == 0: [L.p(INDIGO, C(a, b, r1 * 1.55, r2 * 1.55), tono=2, linea=False, brilla=True) for a, b, r1, r2 in zip(q, q[1:], gr, gr[1:])]
        for a, b, r1, r2 in zip(q, q[1:], gr, gr[1:]): L.p(INDIGO, C(a, b, max(.3, r1), max(.3, r2)), tono=4 if j == 1 else 3, linea=False, brilla=True)
    cresta_ola(L, O, nn, d, s, n, g, t, desde, -lado, sem, fino); h.lienzo(L.contorno())
def latigo_ola(k, nv=1, r=120):
    h = Hoja(r, 52); A = -.98 + 1.95 * min(1, k * 1.2)
    for j in range(nv - 1, -1, -1):
        z = (1, .8, .66)[j]; rho = r * (.74, .52, .98)[j]; q = arco(rho, A - (.0, .34, .5)[j], z * (.74 + .26 * min(1, k * 3))); la = (min(1.9, .55 + 2.3 * k) - 1.1 * max(0, k - .62)) * rho / z * .8
        pts = [q(u, v) for u, v in curva((-la, 6), (-la * .45, -2), (-10, -18), 16)[:-1]] + [q(u, v) for u, v in curva((-10, -18), (34, -34), (42, 2), 16)]
        rizo(h, pts, lambda s: (42 - 14 * max(0, k - .7) / .3) * min(1, s * 1.5) ** .8 * (1 - max(0, s - .62) / .38 * .68) + 2, 5, 33 * z, .4, -1, 3, k, j * 7)
    return h


# ═══ Tiburones ═══
def tiburon(L, q, e, t=0., boca=.6, R=LOMO):
    """Tiburón de perfil, unos 110 px de punta a punta con e = 1. boca: 0 cerrada, 1 bien abierta."""
    w = lambda u: sin(TAU * t + u * .05) * max(0, 12 - u) * .1; k = lambda u, v: q(u, v + w(u)); J = .08 + .62 * boca; qj = lambda u, v: k(*(V(14, 5) + rot((u - 14, v - 5), J))); z = lambda u, v: V(u, v) + rot((0, 0), 0)
    L.p(R, B(k(-38, -4), k(-52, -14), k(-66, -29), k(-60, -10), k(-54, 0), k(-60, 14), k(-50, 8), k(-38, 4)), R=4 * e, luz=-.05)
    L.p(R, P(k(-22, -8), k(-33, -17), k(-32, -5)), R=3 * e); L.p(R, P(k(20, 7), k(13, 24), k(7, 25), k(8, 9)), R=4 * e, luz=-.3)
    L.p(BOCA, P(k(10, 0), k(44, -4), qj(42, 6), qj(14, 10)), tono=1)
    L.p(PANZA, B(qj(8, 5), qj(20, 7), qj(36, 5), qj(43, 6), qj(38, 11), qj(22, 14), qj(6, 13)), R=5 * e, luz=-.05)
    for i in range(5): x = 20 + i * 4.8; L.p(DIEN, P(qj(x - 2.4, 7), qj(x + .4, .6), qj(x + 2.4, 7)), linea=False, tono=3)
    L.p(R, B(k(-42, -3), k(-20, -11), k(4, -17), k(26, -16), k(44, -9), k(52, -3), k(47, 0), k(32, 2), k(15, 5), k(6, 13), k(-14, 10), k(-32, 5), k(-42, 3)), R=11 * e, luz=.04)
    L.p(PANZA, B(k(15, 4), k(7, 12.4), k(-14, 9.4), k(-36, 3.6), k(-18, 3), k(2, 3)), linea=False, R=8 * e, luz=.1); L.p(PANZA, B(k(14, 1), k(32, -2), k(48, -3.4), k(46, -.4), k(32, 1.4), k(16, 4.4)), linea=False, tono=3)
    for i in range(6): x = 20 + i * 4.6; L.p(DIEN, P(k(x - 2.3, 1.8 - i * .5), k(x + .4, 8.4 - i * .6), k(x + 2.3, 1.6 - i * .5)), linea=False, tono=4)
    L.p(R, B(k(12, -15), k(2, -30), k(-8, -41), k(-9, -28), k(-10, -14), n=4), R=6 * e, luz=.05); L.p(R, B(k(8, 6), k(0, 18), k(-12, 31), k(-9, 18), k(-5, 7), n=4), R=6 * e, luz=.02)
    for i in range(3): L.p(INK, T([k(11 - i * 4.6, -9), k(8.6 - i * 4.6, 2)], .8 * e, .8 * e), tono=0, linea=False, corte=.35)
    L.p(INK, E(*k(31, -8.6), 2.5 * e), tono=0, linea=False); L.d(*(k(31.6, -9.6) - .5), (255, 250, 230), 1, 1)
def surco(h, r, A, largo, g, k, R=AGUA, F=CREMA, sem=0):
    """Media luna de agua que deja un golpe en arco: borde de espuma afuera y gotas que se escapan."""
    c = Campo(h); N = int(largo * r / 3)
    for j in range(N):
        q = j / N; a = A - largo * q; e = g * sin(pi * min(1, q * .75 + .25)) * (1 - q) ** .6; b = a - pi / 2 + .12; c.lengua(*pol(r - e * .5, a), cos(b), sin(b), 12 + 10 * al(j, sem), e * (.62 + .2 * al(j, sem + 1)), 1.)
    h.calor(c, R, (.2, .55, 1.25, 2.2)); L = h.lienzo(); n = int(largo * r / 9)
    for j in range(n):
        q = (j + .6 * al(j, sem + 2)) / n; z = (1 - q) ** .7; L.p(F, E(*pol(r + (al(j, sem + 3) - .3) * 3, A - largo * q), 3.7 * z * (.45 + .8 * al(j, sem + 4)) + .5), R=4, luz=.08, brilla=True)
        if j % 2: L.d(*pol(r + 5 + 15 * k * al(j, sem + 5), A - largo * q - .06), R[4 if j % 4 == 1 else 3], 2 if k < .6 else 1, 2 if k < .6 else 1, True)
    h.lienzo(L.contorno())
def estela(h, q, la, an, t, n=16, sem=0):
    """Agua que queda atrás de algo que nada hacia u positivo."""
    c = Campo(h)
    for i in range(n):
        u = (t + al(i, sem)) % 1; x = -la * .75 * u; y = (al(i, sem + 1) - .5) * an * (1.1 - .7 * u); a = q(x, y); d = q(x - 6, y * .9) - a; c.lengua(*a, *d, la * .5 * (1 - u) ** .5 * (.6 + .5 * al(i, sem + 2)), an * .24 * (1 - u) ** .6 * (.7 + .5 * al(i, sem + 3)), 1.)
    h.calor(c, AGUA, (.2, .5, .95, 1.5))
def latigo_tiburon(k, nv=1, r=120):
    h = Hoja(r, 52); A = -.95 + 1.8 * min(1, k * 1.15); la = min(1.75, .35 + 2.3 * k) - 1.1 * max(0, k - .62); n = 0
    for rho, da, e, g in {1: [(88, 0, .98, 26)], 2: [(60, .02, .78, 18), (100, -.1, .92, 26)], 3: [(50, -.3, .7, 15), (116, -.36, .8, 20), (86, .05, 1.12, 30)]}[nv]:
        n += 1; surco(h, rho + 15 * e, A + da - .05, la, g, k, sem=n * 5); q = arco(rho, A + da, e * (.8 + .2 * min(1, k * 4))); L = h.lienzo(); tiburon(L, q, e, k * 1.6 + n * .3, sin(pi * min(1, k * 1.1 + .22))); h.lienzo(L.contorno())
    return h


# ═══ Kraken ═══
def tentaculo(L, pts, g0, g1, lado=1, R=PULPO, F=VENT, puas=False):
    """Tentáculo que se afina de g0 a g1, con ventosas de un costado (lado) y manchas del otro."""
    N = len(pts) - 1; D = [pts[min(i + 1, N)] - pts[max(i - 1, 0)] for i in range(N + 1)]; D = [d / max(np.hypot(*d), 1e-6) for d in D]; no = [V(-d[1], d[0]) * lado for d in D]; g = lambda i: lerp(g0, g1, (i / N) ** .85)
    if puas:
        for i in range(3, N - 3, 4): b = pts[i] - no[i] * g(i) * .7; L.p(CUERNO, P(b - D[i] * g(i) * .5, b - no[i] * g(i) * 1.15 - D[i] * g(i) * .5, b + D[i] * g(i) * .5), R=3, luz=.05)
    L.p(R, [C(pts[i], pts[i + 1], g(i), g(i + 1)) for i in range(N)], R=g0 * 1.1, luz=.02)
    s = 0; i = 1
    while i < N - 1:
        r = g(i) * .46
        if r > .8: c = pts[i] + no[i] * g(i) * .5; L.p(F, E(*c, r, r * .86, math.atan2(D[i][1], D[i][0])), tono=3, linea=False, brilla=True); r > 1.9 and L.p(F, E(*c, r * .46), tono=1, linea=False)
        s = max(1, round(r * 2.3 / max(.5, np.hypot(*(pts[i + 1] - pts[i]))))); i += s
def brazo_latigo(k, da, f, r):
    """El tentáculo sale enroscado para atrás, se estira a mitad del golpe y termina doblado para el otro lado."""
    A = -1.02 + 1.95 * min(1, k * 1.2) + da; e = 1 - min(1, k * 1.35); return linea(*pol(6, A), A + .5 * e - .12, r * 1.2 * f * min(1, .62 + 1.5 * k), lambda s: (-(.006 + .05 * s ** 1.5) * e + .012 * (1 - e) * s) * 120 / r)
def latigo_kraken(k, nv=1, r=120):
    h = Hoja(r, 58); B_ = {1: [(0, 1., 10.5)], 2: [(-.34, .84, 8.6), (.04, 1.04, 11)], 3: [(-.62, .82, 8.6), (-.28, .95, 9.6), (.06, 1.1, 12.5)]}[nv]
    L = h.lienzo()
    for da, f, g in B_:  # agua que levanta la punta al pasar
        K = [max(0, k - (.42 if k < .7 else .42 - 1.5 * (k - .7)) * j / 24) for j in range(25)]; C_ = [brazo_latigo(q, da, f, r) for q in K]; en = lambda p, x: lerp(p[int(x)], p[min(30, int(x) + 1)], x - int(x))
        if k < .03: continue
        for an, tn in ((12, 1), (9.4, 2), (5, 3)): L.p(AGUA, P(*[p[-1] for p in C_], *[en(p, 30 - an * (1 - j / 24) ** .7) for j, p in enumerate(C_)][::-1]), tono=tn, linea=False, brilla=True)
        L.p(CREMA, [E(*(C_[j][-1] + V(al(j, 3) - .5, al(j, 4) - .5) * 5), (3.6 - .13 * j) * (.5 + .8 * al(j, 5))) for j in range(1, 24, 2)], R=3, luz=.08, brilla=True)
    h.lienzo(L.contorno())
    L = h.lienzo()
    for da, f, g in B_: tentaculo(L, brazo_latigo(k, da, f, r), g, 1.8, 1, puas=nv > 2)
    h.lienzo(L.contorno()); return h


# ─── Lo que sale volando de la punta del látigo (nivel 3) ───
def filo_ola(t):
    h = Hoja(48, 8); o = 1.5 * sin(TAU * t); rizo(h, [V(x, y + o) for x, y in curva((-40, 20), (-20, 14), (-4, -10), 14)[:-1] + curva((-4, -10), (18, -34), (27, 2), 16)], lambda s: 27 * min(1, s * 1.5) ** .8 * (1 - max(0, s - .62) / .38 * .68) + 1.5, 5, 21, .36, -1, 3, t, 2)
    gotas(h, [(-24 - 16 * ((t + i / 5) % 1), 14 - 16 * al(i, 3), 2.4 * (1 - (t + i / 5) % 1) + .6) for i in range(5)]); return h
def filo_tiburon(t):
    h = Hoja(44, 8); estela(h, recto(-4, 2), 34, 20, t, 12); L = h.lienzo(); tiburon(L, recto(2, 0, 0, .58), .58, t, .35 + .65 * (.5 + .5 * sin(TAU * t))); h.lienzo(L.contorno()); return h
def filo_kraken(t):  # calamar que nada de punta
    h = Hoja(44, 8); w = .5 + .5 * sin(TAU * t); L = h.lienzo()
    for i in range(6): y = (i - 2.5) * 3.2; tentaculo(L, linea(-4, y, pi + (i - 2.5) * -.16 * (.4 + w), 25 - 2 * abs(i - 2.5), lambda s, i=i: .05 * sin(TAU * (t + i * .4 - s)) + (i - 2.5) * .012 * w, 14), 2.5, .8, 1 if i < 3 else -1)
    L.p(PULPO, B((-3, -8), (12, -8), (24, -12), (38, 0), (24, 12), (12, 8), (-3, 8), (-8, 0)), R=9, luz=.04); L.p(PULPO, B((18, -5), (27, -17), (37, -3)), R=5, luz=.06); L.p(PULPO, B((18, 5), (27, 17), (37, 3)), R=5, luz=-.05)
    for s_ in (-1, 1): L.p(AMBAR, E(-.5, s_ * 5.6, 3.3, 2.8), R=3, luz=.2, brilla=True); L.p(INK, E(.3, s_ * 5.6, 1.1, 2), tono=0, linea=False)
    for i in range(3): L.p(VENT, E(10 + i * 6, (-1) ** i * 2.4, 1.7), tono=2, linea=False)
    h.lienzo(L.contorno()); gotas(h, [(-26 - 12 * ((t + i / 4) % 1), (al(i, 3) - .5) * 24, 2.2 * (1 - (t + i / 4) % 1) + .6) for i in range(4)]); return h


# ═══ Ola ═══ cada pieza es un tramo del frente: x positivo es hacia afuera del círculo
def frente(h, alto, an, t, R=AGUA, x=0., panza=10., F=CREMA, sem=0):
    """Tramo de ola visto de arriba: lomo de agua con borde de espuma, que empalma con el tramo de al lado."""
    N = 24; v = np.linspace(-.5, .5, N); o = lambda e: np.sin((v + e) * TAU) * 1.6; L = h.lienzo(); X = x + panza * (np.cos(v * pi) - .6) + o(t)
    for f, tn in ((1., 1), (.72, 2), (.4, 3)): L.p(R, P(*zip(X, v * alto), *zip((X - an * f * (.72 + .28 * np.cos(v * TAU * 2 + TAU * t)))[::-1], v[::-1] * alto)), tono=tn, linea=False, brilla=True)
    L.p(F, [E(np.interp(u, v, X) + 1.5 * sin(TAU * (t + al(i, sem + 1))), u * alto, 3.6 * (.6 + .7 * al(i, sem))) for i, u in enumerate(np.linspace(-.48, .48, max(6, int(alto / 6))))], R=4, luz=.08, brilla=True); h.lienzo(L.contorno())
def abanico(h, rf, x0, t, R=INDIGO, lim=1.1, hueco=.3, per=None, y0=0.):
    """Escama de ola japonesa: franjas en arco que avanzan hacia afuera. El borde de adelante queda en x0."""
    c = Campo(h); z, X, Y = c._zona(-h.w, -h.h, h.w, h.h); X = X - x0 + rf; Y = Y - y0; d, a = np.hypot(X, Y), np.arctan2(Y, X); per = per or rf / 2.6; f = ((rf - d) / per + t) % 1
    lev = np.zeros((h.h, h.w), int); lev[z] = np.where((d < rf) & (np.abs(a) < lim) & (d > rf * hueco * (1 + .5 * np.abs(a))), np.select([f < .36, f < .5, f < .74, f < .9], [1, 2, 3, 4], 2), 0); pinta(h, lev, R, False)  # solo la espuma tiene luz propia: si no, en la partida las franjas quedan blancas
def ola_gran(t, nv=1, dentro=False):
    rf, g, paso = {1: (38, 17, 40), 2: (44, 21, 46), 3: (56, 29, 60)}[nv]; h = Hoja(int(rf * 1.35), 10)
    if nv > 1: [abanico(h, rf * .8, -rf * .34, (t + .5) % 1, y0=s_ * paso / 2) for s_ in (-1, 1)]
    abanico(h, rf, 4, t); L = h.lienzo(); n = {1: 5, 2: 6, 3: 7}[nv]
    for i in range(n): a = lerp(-.98, .98, i / (n - 1)); garra(L, pol(rf - 2, a, (4 - rf, 0)), a - .42 + .18 * sin(TAU * (t + i * .37)), g * (.8 + .3 * al(i, 4)), g * .18, 1)
    L.p(CREMA, [E(*pol(rf, lerp(-1.02, 1.02, i / (2 * n)), (4 - rf, 0)), g * (.11 + .07 * al(i, 7))) for i in range(2 * n + 1)], R=3, luz=.1, brilla=True); h.lienzo(L.contorno())
    if nv > 1: gotas(h, [(8 + (rf * .5) * ((t + al(i, 1)) % 1), (al(i, 2) - .5) * paso, (2.6 * (1 - (t + al(i, 1)) % 1) + .6) * (.6 + .3 * nv / 2)) for i in range(nv * 2)], CREMA)
    return voltea(h) if dentro else h
def voltea(h): h.im, h.em = h.im[:, ::-1].copy(), h.em[:, ::-1].copy(); return h
def ola_tiburon(t, nv=1, dentro=False):
    e, paso = {1: (.5, 44), 2: (.6, 52), 3: (.8, 70)}[nv]; h = Hoja(int(66 * e + 18), 12); L = h.lienzo(); y = 2.5 * sin(TAU * t); tiburon(L, recto(4 * e, y, -.06 * cos(TAU * t), e), e, t, .5 + .5 * sin(TAU * t + 1)); h.lienzo(L.contorno())
    frente(h, paso + 10, 32 * e + 12, t, AGUA, -26 * e, 12 * e); gotas(h, [(-26 * e + 34 * e * ((t + al(i, 1)) % 1), (al(i, 2) - .5) * paso * 1.05, 2.8 * (1 - (t + al(i, 1)) % 1) + .6) for i in range(3 + nv)], CREMA)
    return voltea(h) if dentro else h
def ola_kraken(t, nv=1, dentro=False):
    la, g, paso = {1: (50, 6.2, 42), 2: (58, 7, 50), 3: (78, 9.4, 66)}[nv]; h = Hoja(int(la * .9 + 16), 12); L = h.lienzo()
    for y, f, fa in {1: [(0, 1, 0)], 2: [(-.44, .72, .5), (.06, 1, 0)], 3: [(-.46, .74, .5), (.42, .7, .25), (0, 1, 0)]}[nv]:
        w = sin(TAU * (t + fa)); tentaculo(L, linea(-la * .3, y * paso, -.3 + .2 * w, la * f, lambda s: (.002 + .034 * s + .16 * max(0, s - .62)) * (50 / la) * (1 + .25 * w), 26), g * f ** .5, 1.5, 1, puas=nv > 2 and f == 1)
    h.lienzo(L.contorno()); frente(h, paso + 10, 24 + nv * 5, t, HONDO, -la * .22, 9 + nv)
    if nv > 2:  # los ojos del Kraken asoman en el agua
        L = h.lienzo(); pa = max(0, 1 - abs(t - .5) * 9)
        for y in (-.24, .24): L.p(AMBAR, E(-la * .36, y * paso, 4.2, 5 * (1 - .8 * pa)), R=4, luz=.2, brilla=True); L.p(INK, E(-la * .34, y * paso, 1.5, 4 * (1 - .8 * pa)), tono=0, linea=False)
        h.lienzo(L.contorno())
    return voltea(h) if dentro else h


# ─── Final de la ola (nivel 6): lo que sale del agua donde termina ───
def charco(h, k, r, R=AGUA, delante=False, F=CREMA):
    """Remolino de agua y espuma en el piso. delante=True: solo la espuma de adelante, que tapa el pie de lo que sale."""
    e = min(1, .5 + 1.6 * k); g = 1 if k < .62 else max(0, 1 - (k - .62) / .38); rx, ry = r * e, r * .42 * e; L = h.lienzo()
    if not delante:
        L.p(R, E(0, 4, rx * .96, ry * .96), tono=1, brilla=True)
        for f, tn in ((.8, 2), (.5, 3)): L.p(R, [E(0, 4, rx * f, ry * f), ('-', E(0, 4, rx * (f - .16 * g - .02), ry * (f - .16 * g - .02)))], tono=tn, linea=False, brilla=True)
    n = 22
    for i in range(n):
        a = TAU * (i + .5 * al(i, 2)) / n; b = (4.2 + 3.4 * al(i, 3)) * (.35 + .65 * g)
        if (sin(a) > -.15) == delante: L.p(F, E(cos(a) * rx * (.96 + .05 * al(i, 4)), 4 + sin(a) * ry, b, b * .84), R=4, luz=.1, brilla=True)
    h.lienzo(L.contorno())
def chorreo(h, k, r, alto, n=14, sem=0, F=CREMA):
    """Gotas que saltan y caen alrededor."""
    gotas(h, [(cos(a) * r * (.3 + .8 * k), 4 + sin(a) * r * .4 * (.3 + .8 * k) - sin(pi * min(1, k * 1.08)) * alto * (.4 + .6 * al(i, sem + 1)), (3.6 - 2.4 * k) * (.6 + .6 * al(i, sem + 2))) for i in range(n) for a in (TAU * (i + .7 * al(i, sem)) / n,)], F)
def corta(L, y):
    """Lo que queda debajo del agua no se ve."""
    i = int(round(L.oy + y)); L.im[i:] = 0; L.em[i:] = 0; L.due[i:] = -1; return L
def hoja_alta(r, alto): h = Hoja(r, 34, int(alto / 2)); return h
def rompe_gran(k, r=45):  # la ola del grabado se levanta y rompe
    h = hoja_alta(r, 100); g = min(1, .3 + 2.1 * k) if k < .6 else 1 - .62 * ((k - .6) / .4) ** 1.4; f = max(0, min(1, (k - .3) / .45)); charco(h, k, r, INDIGO); H = Hoja(h.w, 0); H.w, H.h, H.ox, H.oy = h.w, h.h, h.ox, h.oy; H.im, H.em = np.zeros_like(h.im), np.zeros_like(h.em)
    q = lambda x, y: V(x + 7, y * g); pts = curva(q(-20, 44), q(-36, -50), q(-6 + 4 * f, -84 + 6 * f), 18)[:-1] + curva(q(-6 + 4 * f, -84 + 6 * f), q(38 + 4 * f, -100 + 22 * f), q(38 + 5 * f, -52 + 44 * f), 18)
    rizo(H, pts, lambda s: (40 * (1 - s) ** .8 + 15) * (.55 + .45 * g), 7, 31 * g, .2, -1, 3, k, 5); i = int(H.oy + 9); H.im[i:] = H.em[i:] = 0; m = H.im[..., 3] > 0; h.im[m], h.em[m] = H.im[m], H.em[m]; charco(h, k, r, INDIGO, True); chorreo(h, k, r, 92, 16, 3); return h
def rompe_tiburon(k, r=45):  # salta con la boca abierta, muerde y se hunde
    h = hoja_alta(r, 100); charco(h, k, r); sube = sin(pi * min(1, .16 + k * .92)) ** .8; L = h.lienzo(); tiburon(L, recto(3, 46 - 92 * sube, -pi / 2 + .5 * (k - .4), .98), .98, k * 1.5, max(0, 1 - abs(k - .22) / .3) ** .6); corta(L, 9); h.lienzo(L.contorno()); charco(h, k, r, AGUA, True); chorreo(h, k, r, 84, 18, 5); return h
def rompe_kraken(k, r=45):  # tres tentáculos que suben, se enroscan y aprietan
    h = hoja_alta(r, 104); g = min(1, .25 + 2.4 * k) if k < .62 else max(0, 1 - (k - .62) / .4); charco(h, k, r, HONDO); L = h.lienzo(); c = max(0, min(1, (k - .2) / .4))
    for x, f, s_, e in ((-24, .7, 1, 8), (25, .74, -1, 8.4), (0, 1, 1, 11.5)):
        if g > .04: tentaculo(L, linea(x, 14, -pi / 2 - s_ * .22, 122 * f * g, lambda s: s_ * (.004 + (.05 + .1 * c) * max(0, s - .45)) / max(.5, g), 28), e * (.6 + .4 * g), 1.8, s_, puas=f == 1)
    corta(L, 10); h.lienzo(L.contorno()); charco(h, k, r, HONDO, True); chorreo(h, k, r, 88, 16, 8); return h


# ═══ Burbujas ═══
GLASE = R5('1a5aa0 2f86d8 5cc0f4 b8f0ff f0fcff'); TINTA = R5('0a0620 1c1040 34206e 5a3aa8 a486e4')
def esfera(h, r, R=AGUA, dentro=120, x=0, y=0):
    L = h.lienzo(); L.p(R, E(x, y, r - 1.4, r - 1.4), linea=False, tono=2, alfa=dentro); h.lienzo(L)
def vidrio(h, r, x=0, y=0, g=1.9, R=GLASE, giro=0.):
    """Borde y brillos de la burbuja, por encima de lo que lleva adentro."""
    L = h.lienzo(); L.p(R, [E(x, y, r, r), ('-', E(x, y, r - g, r - g))], R=4, tono=3, brilla=True); L.p(R, E(*pol(r * .62, -2.3 + giro, (x, y)), r * .26, r * .14, -.75 + giro), tono=4, linea=False, brilla=True); r > 8 and L.p(R, T([pol(r * .76, u + giro, (x, y)) for u in np.linspace(.5, 1.2, 6)], .9, .9), tono=4, linea=False, brilla=True); h.lienzo(L.contorno())
def lunas(h, t, n, r, g, ap=.8):
    for i in range(n): a = TAU * (t + i / n); z = g - i * .4; esfera(h, z, x=cos(a) * r, y=sin(a) * r * ap); vidrio(h, z, cos(a) * r, sin(a) * r * ap, 1.5)
def tiburcito(L, q, e, t, boca=.5):
    """Cría de tiburón: casi todo boca. Mide unos 26 px con e = 1."""
    w = sin(TAU * t) * 2.4; k = q; o = 1.5 + 5 * boca
    L.p(LOMO, P(k(-8, -1), k(-15, -8 + w), k(-13, 0 + w * .6), k(-15, 7 + w), k(-7, 2)), R=3 * e); L.p(LOMO, P(k(3, -7), k(-5, -15), k(-5, -5)), R=3 * e, luz=.05)
    L.p(LOMO, B(k(13, -2), k(7, -8), k(-2, -8), k(-9, -3), k(-9, 2), k(0, 7), k(9, 7)), R=7 * e, luz=.05); L.p(PANZA, B(k(10, 7), k(0, 7.4), k(-8, 2.4), k(0, 2.6), k(6, 3)), linea=False, R=5 * e, luz=.1)
    L.p(BOCA, P(k(14, -1), k(4, 1), k(5, 2 + o * .8), k(12, 1 + o)), tono=1); [L.p(DIEN, P(k(x - 1.7, 0), k(x + .2, 3), k(x + 1.7, -.4)), linea=False, tono=4) for x in (6.4, 9.6, 12.4)]; L.p(PANZA, T([k(5, 2.6 + o * .8), k(8.6, 3 + o), k(12.4, 1.6 + o)], 1.3 * e, 1.1 * e), tono=3, linea=False)
    L.p(INK, E(*k(6, -4.2), 1.5 * e), tono=0, linea=False); L.d(*(k(6.4, -5) - .5), (255, 250, 230)); L.p(LOMO, P(k(-1, 4), k(-5, 11), k(-5, 4)), R=2 * e)
def pulpito(L, x, y, e, t, enojo=False):
    """Pulpo de frente: cabeza redonda, dos ojos y los brazos que empujan el agua."""
    w = sin(TAU * t); k = lambda u, v: V(x, y) + V(u, v) * e
    for i, u in enumerate((-7, -4.2, 4.2, 7, -1.5, 1.5)): s_ = 1 if u > 0 else -1; L.p(PULPO, T(linea(*k(u * .8, 3), pi / 2 - s_ * (.15 + abs(u) * .1 + .22 * w), (11 + .3 * abs(u)) * e, lambda s: (-s_ if abs(u) < 2 else s_) * (.03 + .2 * s * (1 + .4 * w)) / e * -1, 10), 2.5 * e, 1.), R=3, luz=.08)
    L.p(PULPO, B(k(-7, 4), k(-9.4, -4), k(-6, -11 - w * .7), k(0, -13 - w), k(6, -11 - w * .7), k(9.4, -4), k(7, 4), k(0, 6)), R=9 * e, luz=.06)
    for s_ in (-1, 1):
        L.p(AMBAR, E(*k(s_ * 3.8, -1), 2.9 * e, 3.2 * e), R=3, luz=.25, brilla=True); L.p(INK, E(*k(s_ * 3.4, -.8), 1.2 * e, 2 * e), tono=0, linea=False)
        if enojo: L.p(PULPO, P(k(s_ * 7.4, -6.4), k(s_ * .6, -2.6), k(s_ * 1, -5.4), k(s_ * 6.8, -8.4)), R=3, luz=-.1); L.p(CUERNO, P(k(s_ * 5, -10), k(s_ * 8.6, -16), k(s_ * 8, -7.4)), R=3, luz=.05)
    L.p(VENT, [E(*k(-3, -8.6), 1.3 * e), E(*k(2, -9.6), 1. * e)], tono=2, linea=False)
def burbuja_gran(t, nv=1):
    r = {1: 13.5, 2: 15.5, 3: 20}[nv]; h = Hoja(int(r + 16), 6); z = r / 12.9
    if nv == 3: L = h.lienzo(); [garra(L, pol(r - 1, a), a + .7, 10.5 + 2 * sin(TAU * (t + i * .2)), 2.4, 1) for i in range(9) for a in (TAU * (i + t) / 9,)]; h.lienzo(L.contorno())
    L = h.lienzo(); L.p(INDIGO, E(0, 0, r - .6), tono=1); L.p(INDIGO, B((-r * .82, 2 * z), (-r * .4, 5 * z + sin(TAU * t)), (0, 7 * z), (r * .5, 5 * z + sin(TAU * t + 2)), (r * .84, 3 * z), (r * .55, r * .72), (0, r * .9), (-r * .55, r * .72)), tono=2, linea=False); h.lienzo(L)
    b = sin(TAU * t) * .8; rizo(h, [V(x * z, y * z + b) for x, y in curva((-10.5, 4.5), (-5, 4), (-1.5, -3), 12)[:-1] + curva((-1.5, -3), (4, -12), (8, -.5), 12)], lambda s: 9.5 * z * min(1, s * 1.6) ** .8 * (1 - max(0, s - .62) / .38 * .6) + 1, 3 + (nv > 2), 8 * z, .42, -1, 2, t, 1, 1.15 * z)
    vidrio(h, r, 0, 0, 1.5); nv == 2 and gotas(h, [(cos(a) * (r + 5), sin(a) * (r + 5), 2.5) for a in (TAU * (t + i / 3) for i in range(3))], CREMA); return h
def burbuja_tiburon(t, nv=1):
    r = {1: 14.5, 2: 16.5, 3: 23}[nv]; h = Hoja(int(r + 20), 6); esfera(h, r); L = h.lienzo(); y = sin(TAU * t) * 1.2
    if nv < 3: tiburcito(L, recto(0, y, -.1 * cos(TAU * t), r / 14.5), r / 14.5, t, .5 + .5 * sin(TAU * t))
    else: tiburon(L, recto(1, y, -.08 * cos(TAU * t), .6), .6, t, .5 + .5 * sin(TAU * t))
    h.lienzo(L.contorno()); vidrio(h, r, 0, 0, 1.7); nv == 2 and lunas(h, t, 3, r + 7, 3.6); return h
def burbuja_kraken(t, nv=1):
    r = {1: 14.5, 2: 16.5, 3: 21}[nv]; h = Hoja(int(r + 20), 6); esfera(h, r, HONDO); L = h.lienzo()
    if nv == 3: [tentaculo(L, linea(*pol(r * .5, a), a + .25 * sin(TAU * (t + i * .3)), r * 1.05, lambda s: .02 + .1 * s, 16), 3.6, 1, 1) for i in range(6) for a in (TAU * i / 6 + .5,)]; h.lienzo(L.contorno()); esfera(h, r, HONDO, 190); L = h.lienzo()
    pulpito(L, 0, .5 + sin(TAU * t), r / 15.5, t, nv == 3); h.lienzo(L.contorno()); vidrio(h, r, 0, 0, 1.7); nv == 2 and lunas(h, t, 3, r + 6, 3.4); return h


# ─── Cuando revientan (nivel 3) ───
def anillo_agua(h, k, r, R, g=9., F=CREMA):
    """Salpicadura que se abre: aro de agua que se afina y se corta en gotas."""
    e = min(1, .4 + 1.5 * k) * r; w = g * max(0, 1 - k) ** .8; c = Campo(h)
    if w > .8: c.banda(e - w * .6, w * 1.5, 1.05, lambda A: .72 + .38 * np.sin(A * 7 + 3 * k) * np.sin(A * 3 + 1) - .75 * max(0, k - .45)); h.calor(c, R, (.3, .6, .88, 1.2), limpia=6)
    gotas(h, [(cos(a) * d, sin(a) * d, (3.6 - 2.6 * k) * (.6 + .6 * al(i, 3))) for i in range(12) for a in (TAU * (i + .6 * al(i, 1)) / 12,) for d in (r * (.35 + .72 * k ** .7) * (.85 + .25 * al(i, 2)),)], F)
def revienta_gran(k, r=40):
    h = Hoja(r, 24); anillo_agua(h, k, r * .8, INDIGO, 12); g = 1 if k < .5 else max(0, 1 - (k - .5) / .5); L = h.lienzo(); e = min(1, .45 + 1.7 * k); n = 9
    if g > .08: [garra(L, pol(r * e * (.62 + .3 * (1 - g)), a), a + .5 - .5 * k, r * .5 * e * g ** .6 * (.85 + .3 * al(i, 5)), r * .11 * g ** .7, 1) for i in range(n) for a in (TAU * i / n + .5 * k,)]
    h.lienzo(L.contorno()); return h
def mandibula(L, r, ab, s_, dientes=7):
    """Media boca de tiburón de frente: encía, dientes y labio. ab: cuánto está abierta; s_: -1 arriba, 1 abajo."""
    y = lambda u: s_ * r * (.06 + .78 * ab) * (1 - u * u) ** .5; X = np.linspace(-1, 1, 21); ex = [V(u * r, y(u) + s_ * r * .3 * (1 - u * u) ** .4) for u in X]; en = [V(u * r * .84, y(u) * .98 - s_ * r * .02) for u in X]
    L.p(LOMO if s_ < 0 else PANZA, P(*ex, *en[::-1]), R=r * .16, luz=.05); L.p(BOCA, P(*[lerp(a, b, .45) for a, b in zip(en, ex)], *en[::-1]), tono=2, linea=False)
    for i in range(dientes): u = lerp(-.82, .82, i / (dientes - 1)); w = r * .125; b = V(u * r * .84, y(u) * .98); L.p(DIEN, P(b + V(-w, s_ * 1.5), b + V(0, -s_ * r * .34 * (1 - .35 * abs(u))), b + V(w, s_ * 1.5)), tono=3 if i % 2 else 4)
def revienta_tiburon(k, r=40):  # una boca que se cierra de golpe
    h = Hoja(r, 24); ab = max(0, 1 - k / .42); g = 1 if k < .72 else max(0, 1 - (k - .72) / .28); anillo_agua(h, k, r, AGUA, 10)
    if g > .1:
        L = h.lienzo(); z = r * .8 * (.72 + .28 * min(1, k * 4)) * g ** .4
        if ab > .05: L.p(BOCA, E(0, 0, z * .82, z * (.1 + .76 * ab)), tono=1)
        mandibula(L, z, ab, 1); mandibula(L, z, ab, -1); h.lienzo(L.contorno())
    return h
def revienta_kraken(k, r=40):  # nube de tinta con los brazos que salen y se vuelven a meter
    h = Hoja(r, 26); g = sin(pi * min(1, .2 + .86 * k)); L = h.lienzo(); anillo_agua(h, k, r, HONDO, 8)
    for i in range(7):
        a = TAU * i / 7 + .2; g > .12 and tentaculo(L, linea(*pol(r * .2, a), a - .35, r * 1.2 * g, lambda s: (.012 + .07 * s + .1 * max(0, s - .7)) * 40 / r, 20), r * .135 * g ** .5, 1.1, 1)
    h.lienzo(L.contorno()); c = Campo(h); u = max(0, (k - .3) / .7); e = min(1, .5 + 1.5 * k)
    for i in range(11): a = TAU * (i + .6 * al(i, 1)) / 11; d = r * (.34 + .26 * al(i, 4)) * e * (1 + .4 * u); c.bola(cos(a) * d, sin(a) * d - r * .1 * u, r * (.2 + .15 * al(i, 2)) * e, 1.)
    c.bola(0, 0, r * .44 * e, 1.1); d, a = c.polar(); z = .2 + 20 / r; F = c.F ** (1 / 3); c.F = np.where(F > .1, np.clip(F - 1.05 * u ** 1.5 + .5 * u * ruido(d * np.cos(a) * z, d * np.sin(a) * z, 3), 0, 2), 0) ** 3; h.calor(c, TINTA, (.2, .55, .95, 1.5), limpia=10, brilla=False); return h


# ─── Encierro (nivel 6): va por encima del enemigo, así que el medio queda libre ───
def atrapa(h, r, R=AGUA, a=66): esfera(h, r, R, a)
def atrapa_gran(t, r=20):
    h = Hoja(r, 14); atrapa(h, r, INDIGO); c = Campo(h); d, a = c.polar(); f = ((a / TAU * 5 - t + (r - d) * .05) % 1); lev = np.where((d < r + .4) & (d > r - 5.6 - 1.4 * np.sin(a * 5 - TAU * t)), np.select([f < .34, f < .5, f < .78], [1, 2, 3], 4), 0); pinta(h, lev, INDIGO)
    L = h.lienzo(); [garra(L, pol(r - 1, b), b + .9, 9.5, 2.1, 1) for i in range(10) for b in (TAU * (i + 2 * t) / 10,)]; h.lienzo(L.contorno()); L = h.lienzo(); L.p(CREMA, E(-r * .36, -r * .42, 3.8, 2.1, -.75), tono=4, linea=False, brilla=True); h.lienzo(L); return h
def atrapa_tiburon(t, r=20):  # dos tiburones que dan vueltas
    h = Hoja(r, 16); atrapa(h, r); vidrio(h, r, 0, 0, 1.9)
    for i in range(2): a = TAU * (t / 2 + i / 2); q = arco(r + 1, a, 1.); L = h.lienzo(); tiburcito(L, lambda u, v: q(u * .92, v * .92), .92, t * 2 + i * .5, .5 + .5 * sin(TAU * (2 * t + i * .5))); h.lienzo(L.contorno())
    return h
def atrapa_kraken(t, r=20):  # los tentáculos aprietan la burbuja
    h = Hoja(r, 16); atrapa(h, r, HONDO); vidrio(h, r, 0, 0, 1.7); w = sin(TAU * t); L = h.lienzo()
    for a, s_, la, g in ((-pi / 2 + .9, 1, 1.75, 3.6), (pi / 2 - .5, 1, 2.9, 4.2), (pi / 2 + .5, -1, 2.5, 4.2)):  # salen de abajo, abrazan los costados y abren la punta
        pts = [pol(r + 1 - .9 * w + 9 * max(0, q - .78) / .22 * (.7 + .3 * w) - 3 * max(0, .12 - q) / .12, a + s_ * la * (1 + .05 * w) * (q - .1 * max(0, q - .8) / .2)) for q in np.linspace(0, 1, 24)]; tentaculo(L, pts, g, 1., s_)
    h.lienzo(L.contorno()); return h


# ─── Láminas ───
def ya(f, *a, **k): return lambda t: f(t, *a, **k)
for asp, (latigo, filo, ola, rompe, burbuja, revienta, atrapa_) in dict(
        granola=(latigo_ola, filo_ola, ola_gran, rompe_gran, burbuja_gran, revienta_gran, atrapa_gran),
        tiburones=(latigo_tiburon, filo_tiburon, ola_tiburon, rompe_tiburon, burbuja_tiburon, revienta_tiburon, atrapa_tiburon),
        kraken=(latigo_kraken, filo_kraken, ola_kraken, rompe_kraken, burbuja_kraken, revienta_kraken, atrapa_kraken)).items():
    l, o, b = f'latigo_agua-{asp}', f'ola-{asp}', f'burbujas-{asp}'; P_ = dict(granola=(40, 46, 60), tiburones=(44, 52, 70), kraken=(42, 50, 66))[asp]
    de = dict(derecho=1) if asp == 'tiburones' else {}; db = dict(derecho=1) if asp == 'kraken' else {}  # los tiburones de la ola y el pulpo de la burbuja no quedan cabeza abajo
    for nv, s in NV.items():
        anota(l + s, ya(latigo, nv), 7 if nv > 2 else 6, 23 if nv > 2 else 22, True); anota(o + s, ya(ola, nv), 8 if nv > 2 else 6, 12, forma='radial', paso=P_[nv - 1], **de); anota(b + s, ya(burbuja, nv), 8, 8 + nv, lum=.16, **db)
    anota(l + '_salpica', ya(filo), 4, 14, lum=.16); anota(o + '_resaca', ya(ola, 1, True), 6, 12, forma='radial', paso=P_[0], **de); anota(o + '_rompiente', ya(rompe), 8, 17, True, r=45)
    anota(b + '_revienta', ya(revienta), 7, 21, True, r=40); anota(b + '_atrapa', ya(atrapa_), 8, 9); anota(b + '_atrapa_golpe', ya(revienta, 24), 5, 22, True, r=24)
