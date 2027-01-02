"""Aspectos de las Dagas de sombra, el Abismo y la Maldición: Naipes, Muñecos y Gato negro. Qué lámina lleva cada dibujo
está al final.

Lo que vuela mira a la derecha y q(u, v) lo lleva a su lugar. t = fase del ciclo 0..1; k = avance 0..1."""
from aspectos import *
from aspectos_agua import recto, ya, linea
from aspectos_hielo import lado_, fuego_fatuo, llamita, destello_hielo, deshace, pega
from aspectos_rayo import tira

CARTON = R5('3c1a34 b08c88 ecdcc2 fbf2de fffaf0'); GRANA = R5('2c0420 84103c d02850 ff6878 ffc6bc'); TINTA = R5('0c0618 20163c 3c2a66 7059aa b09ce4'); LILA = R5('1c0a44 4a22a0 8044e4 b88aff e8d6ff'); BRONCE = R5('381a08 94580f e0a428 ffdc68 fff8d0')  # Naipes


# ═══ Naipes ═══
def red(q, x, y, r, ry=None, n=12): ry = ry or r; return P(*[q(x + r * cos(TAU * i / n), y + ry * sin(TAU * i / n)) for i in range(n)])  # círculo que se deforma con q
def palo(L, q, cual, tono=2, brilla=False, linea=False, R=None):
    """Palo de la baraja, de unos 11 de alto: p(ica), c(orazón), d(iamante) o t(rébol)."""
    pie = P(q(-.5, 1), q(.5, 1), q(2.2, 5.4), q(-2.2, 5.4))
    F = {'p': [P(q(0, -5.8), q(4.5, .2), q(4, 2), q(-4, 2), q(-4.5, .2)), red(q, 2.3, 1.1, 2.4), red(q, -2.3, 1.1, 2.4), pie], 't': [red(q, 0, -2.9, 2.6), red(q, 2.9, 1.1, 2.6), red(q, -2.9, 1.1, 2.6), P(q(-2, -1.6), q(2, -1.6), q(2, 1.6), q(-2, 1.6)), pie],
         'c': [red(q, 2.4, -2.2, 2.7), red(q, -2.4, -2.2, 2.7), P(q(-4.9, -1.4), q(0, -2.6), q(4.9, -1.4), q(0, 5.4))], 'd': [P(q(0, -5.8), q(4.2, 0), q(0, 5.8), q(-4.2, 0))]}[cual]
    L.p(R or (GRANA if cual in 'cd' else TINTA), F, tono=tono, linea=linea, brilla=brilla)
def naipe(L, q, e, cual='p', brilla=False):
    """Naipe de 20 × 28 px con e = 1, parado sobre v. cual: un palo, 'j' (el bufón) o 'x' (el dorso)."""
    b = lambda f, g=0: P(*[q(x * (10 - g) / 10, y * (14 - g) / 14) for x, y in ((8.2, -14), (10, -12.2), (10, 12.2), (8.2, 14), (-8.2, 14), (-10, 12.2), (-10, -12.2), (-8.2, -14))]); L.p(CARTON, b(0), tono=3, brilla=brilla); L.p(CARTON, [b(0), ('-', P(*[q(x - 1.3, y - 1.3) for x, y in ((10, -14), (10, 14), (-10, 14), (-10, -14))]))], tono=1, linea=False)
    if cual == 'x':
        L.p(GRANA, b(0, 2), tono=2, linea=False, brilla=brilla); [L.p(GRANA, C(q(*a), q(*c), .55 * e), tono=1, linea=False) for a, c in (((-7.4, -11), (7.4, 11)), ((7.4, -11), (-7.4, 11)), ((-7.4, 0), (0, -11)), ((0, -11), (7.4, 0)), ((7.4, 0), (0, 11)), ((0, 11), (-7.4, 0)))]; L.p(BRONCE, P(q(0, -4.6), q(3.2, 0), q(0, 4.6), q(-3.2, 0)), tono=3, linea=False, brilla=True)
    elif cual == 'j': cara_bufon(L, lambda u, v: q(u * .235, v * .235 + 1.4), e * .235)
    else: palo(L, lambda u, v: q(u * 1.12, v * 1.12), cual); [palo(L, lambda u, v, s=s: q(s * (u * .36 - 6.8), s * (v * .36 - 10.2)), cual) for s in (-1, 1)]
def cara_bufon(L, q, e, abre=0., t=0., cuello=False, ojo=None):
    """Bufón de frente: unos 74 px de ancho entre cascabeles y 72 de alto con e = 1. abre: cuánto se ríe."""
    w = lambda f: sin(TAU * (t + f)); fino = e > .4
    if cuello:
        for i, x in enumerate((-27, -18, -9, 0, 9, 18, 27)): y = 8 * abre - abs(x) * .28; L.p((GRANA, LILA)[i % 2], P(q(x * .55 - 5, 19), q(x * .55 + 5, 19), q(x + 2, 36 + y)), R=4 * e, luz=.05); fino and L.p(BRONCE, red(q, x + 2, 37 + y, 2.5), R=2 * e, luz=.15)
    for p, R in ((((-9, -17), (-24, -46), (-37, -14 + 2 * w(0))), GRANA), (((9, -17), (24, -46), (37, -14 - 2 * w(.3))), LILA), (((0, -20), (-5, -47), (12 + 2 * w(.6), -50)), BRONCE if not fino else GRANA)):
        c = [q(*v) for v in curva(*p, 9)]; L.p(R, T(c, 10.5 * e, 3 * e), R=8 * e, luz=.06); L.p(BRONCE, red(q, p[2][0], p[2][1] + 2.4, 4.7), R=4 * e, luz=.16, brilla=not fino); fino and L.p(INK, C(q(p[2][0] - 2.2, p[2][1] + 4), q(p[2][0] + 2.2, p[2][1] + 4), .7 * e), tono=0, linea=False)
    L.p(CARTON, B(q(0, -19), q(12, -16), q(16.4, -4), q(13, 9 + 4 * abre), q(6, 19 + 8 * abre), q(0, 23 + 9 * abre), q(-6, 19 + 8 * abre), q(-13, 9 + 4 * abre), q(-16.4, -4), q(-12, -16)), R=12 * e, luz=.1)
    for i, x in enumerate((-13, -4.4, 4.4, 13)): L.p((GRANA, BRONCE, BRONCE, LILA)[i], P(q(x - 5, -19 + abs(x) * .16), q(x + 5, -19 + abs(x) * .16), q(x * .94, -9 + abs(x) * .22)), R=3 * e, luz=.08, linea=fino)
    for l in (-1, 1):
        fino and L.p(GRANA if l < 0 else LILA, P(q(l * 7.4, -10), q(l * 9.6, -1.6), q(l * 8.4, 9), q(l * 6, -1)), tono=2, linea=False)
        L.p(INK, P(q(l * 2.6, .4), q(l * 5, -4.6), q(l * 13.6, -8), q(l * 12.6, -1.4), q(l * 7, 2.4)), tono=0, linea=False); L.p(ojo or BRONCE, red(q, l * 8, -2.4, 2.1 if fino else 3), tono=3, linea=False, brilla=True, corte=.3)
    h = 3.6 + 8 * abre; arr = [V(-13, 3), V(-7, 7.6), V(0, 8.8), V(7, 7.6), V(13, 3)]; L.p(INK, B(*[q(*p) for p in arr], q(8 - abre, 8 + h * .96), q(0, 9.4 + h * 1.2), q(-8 + abre, 8 + h * .96), n=4), tono=0, linea=False)
    for i in range(5 if fino else 3): n = 5 if fino else 3; x = (i - (n - 1) / 2) * 17 / n; L.p(CARTON, P(q(x - 1.5, 7.8 - abs(x) * .22), q(x + 1.5, 7.8 - abs(x) * .22), q(x, 8.2 - abs(x) * .22 + h * .62)), tono=4, linea=False)
    fino and L.p(CARTON, P(q(-1.9, 4.4), q(0, -3), q(1.9, 4.4)), R=2 * e, luz=-.2, linea=False)

def bufon(L, q, e, brazos, piernas=((-7, 30), (7, 30)), abre=.6, t=0.):
    """Bufón de cuerpo entero y de frente: unos 96 px de alto con e = 1, con la cintura en (0, 0). brazos y piernas: dónde van las manos y los pies."""
    g = lambda r: r * e
    for l, (x, y), R in zip((-1, 1), piernas, (LILA, GRANA)):
        a, b = ik((l * 5, 8), (x, y), 12.5, 12.5, -l); L.p(R, [C(q(l * 5, 8), q(*a), g(4.6), g(3.8)), C(q(*a), q(*b), g(3.8), g(3))], R=g(4), luz=.03); L.p(BRONCE, T([q(*b), q(*(b + V(l * 7, 2.4))), q(*(b + V(l * 11.5, -3)))], g(3.4), g(1.5)), R=g(3), luz=.08)
    for l, R in ((-1, GRANA), (1, LILA)): L.p(R, [P(q(0, 3), q(l * 9, 3), q(l * 13, 13), q(l * 8.6, 11), q(l * 5, 16), q(l * 3, 11), q(0, 15))], R=g(5), luz=.04); L.p(R, P(q(0, -19), q(l * 8, -18), q(l * 9.6, -8), q(l * 7.6, 4), q(0, 4)), R=g(8), luz=.05)
    e > .42 and [L.p(BRONCE, P(q(0, y - 3), q(2.6, y), q(0, y + 3), q(-2.6, y)), tono=3, linea=False) for y in (-10.6, -3.6)]; L.p(BRONCE, C(q(-7.6, 4), q(7.6, 4), g(1.9)), R=g(2), luz=.1)
    for l, (x, y), R in zip((-1, 1), brazos, (GRANA, LILA)):
        a, b = ik((l * 8, -15), (x, y), 12, 12, l); L.p(R, [C(q(l * 8, -15), q(*a), g(4.6), g(4.2)), C(q(*a), q(*b), g(4.2), g(3.4))], R=g(4), luz=.04); L.p(BRONCE, E(*q(*lerp(a, b, .84)), g(4), g(4)), R=g(3), luz=.06); L.p(CARTON, E(*q(*b), g(4.2), g(4)), R=g(4), luz=.06)
    cara_bufon(L, lambda u, v: q(u * .7, v * .7 - 33), e * .7, abre, t, True)
def chispas_(h, pts, R=BRONCE):
    """Brillos sueltos: (x, y, tamaño)."""
    L = h.lienzo(); [L.d(x - g / 2, y - g / 2, R[4 if i % 3 else 3], int(round(g)), int(round(g)), True) for i, (x, y, g) in enumerate(pts) if g >= .8]; h.lienzo(L)
def estela(h, t, x0, largo, an, R, sem=0, n=3, r=5.):
    """Lenguas que quedan atrás de algo que vuela hacia la derecha."""
    w = lambda f: sin(TAU * (t + f)); m = (n - 1) / 2; fuego_fatuo(h, [(x0 - abs(i - m) * 2, (i - m) * an / max(1, n - 1), pi + .16 * w(al(i, sem)) - (i - m) * .05, largo * (1 - .22 * abs(i - m) / max(1, m)) * (1 + .12 * w(al(i, sem + 1))), r * (1 - .1 * abs(i - m))) for i in range(n)], R=R, cortes=(.2, .48, .84, 1.2))
def tenue(h, k):
    """Le baja la luz: cuando vuelan varios juntos se suma y los quema."""
    h.em[..., 3] = (h.em[..., 3] * k).astype(np.uint8); return h
def vuela_naipe(t, nv):
    """Un naipe que gira en el aire; desde el nivel 3 son dos cruzados y en el 6, cuatro alrededor del bufón."""
    e = {1: .92, 2: .88, 3: .86}[nv]; h = Hoja({1: 40, 2: 50, 3: 62}[nv], 6); x0 = {1: 8, 2: 11, 3: 13}[nv]; estela(h, t, x0 - 6, {1: 34, 2: 42, 3: 52}[nv], {1: 13, 2: 19, 3: 30}[nv], GRANA, nv, {1: 2, 2: 2, 3: 3}[nv], {1: 5.5, 2: 6.4, 3: 7.4}[nv]); nv > 1 and estela(h, t + .4, x0 - 8, 30 if nv < 3 else 38, 0 if nv < 3 else 15, LILA, 5, 1 if nv < 3 else 2, 5.2)
    chispas_(h, [(x0 - 14 - u * 30 * e, (al(i, 2) - .5) * 26 * e, 2 if u < .5 else 1) for i in range(3 + 2 * nv) for u in ((t + al(i, 1)) % 1,)]); L = h.lienzo(); a = pi * t
    if nv == 1: naipe(L, recto(x0, 0, a + .5, e), e, 'p')
    elif nv == 2: [naipe(L, recto(*(V(x0, 0) + pol(8, 2 * a + f)), 2 * a + f + .62, e), e, c) for f, c in ((pi, 'c'), (0, 'p'))]
    else: [naipe(L, recto(*(V(x0, 0) + pol(13.6, a + i * pi / 2)), a + i * pi / 2 + pi / 2, e), e, 'pcpc'[i]) for i in range(4)]; cara_bufon(L, recto(x0, 2, 0, .38), .38, .6, t)
    h.lienzo(L.contorno()); return tenue(h, {1: .8, 2: .55, 3: .4}[nv])
def caida_palos(h, k, r, n=7, sem=0, alto=20, ap=.8):
    """Palos de la baraja que saltan y caen como papel picado."""
    L = h.lienzo()
    for i in range(n): a = TAU * (i + .7 * al(i, sem)) / n; z = (1.1 + .5 * al(i, sem + 1)) * min(1, 2.4 - 2.4 * k); o = pol(r * (.35 + .7 * k ** .6) * (.7 + .4 * al(i, sem + 2)), a) * V(1, ap) + V(0, -alto * sin(pi * min(1, k * 1.1)) + 14 * k * k); z > .4 and palo(L, recto(*o, (al(i, sem + 3) - .5) * 1.5 * (1 + k), z), 'pctd'[i % 4], 2, True, True, BRONCE if i % 4 == 3 else None)
    h.lienzo(L.contorno())
def giro(q, c):  # el mismo lugar, pero girado sobre su eje parado: c es el coseno
    return lambda u, v: q(u * (c if abs(c) > .09 else .09), v)
def doble_bufon(k):
    """Sale de un naipe, tira dos abanicos de cartas y se vuelve a guardar."""
    h = Hoja(50, 8, 4); e = .68; u = max(0, (k - .72) / .26); w = sin(TAU * k * 2)
    if k < .1 or k > .8:
        L = h.lienzo(); z = 1.7 * (1 if k < .9 else .5); q = recto(0, 4 - 12 * u, .12 if k < .1 else -.3 * u, z); naipe(L, giro(q, .62 if k < .1 else .8 if k < .9 else .2), z, 'j' if k < .1 else 'x'); h.lienzo(L.contorno()); k > .1 and caida_palos(h, .5 + .4 * u, 34, 7, 3, 16); chispas_(h, [(*(pol(20 + 12 * al(i, 2), TAU * i / 9) * V(1, 1.2)), 2) for i in range(9)]); return h
    ab = min(1, (k - .1) / .16); sq = 1 + .18 * max(0, 1 - (k - .1) / .22) + .05 * abs(w) * (k > .5); k < .5 and caida_palos(h, .2 + k, 38, 8, 3, 22); L = h.lienzo(); q0 = recto(0, 8, 0, e); q = lambda a, b: q0(a / sq, (b - 30) * sq + 30)
    m = [V(l * lerp(12, 33 - 6 * max(0, k - .45) * 2, ab), lerp(-20, -19 - 5 * w * (k > .45), ab)) for l in (-1, 1)]; bufon(L, q, e, m, ((-9, 31), (10, 30)), .25 + .75 * min(1, ab), k * 2)
    if k < .5: [naipe(L, recto(*(q(*m[i]) + pol(8 + 46 * max(0, k - .26), a)), a + pi / 2, .62), .62, 'pcd'[j]) for i, l in enumerate((-1, 1)) for j in range(3) for a in ((pi if l < 0 else 0) + (j - 1) * .5,)]
    h.lienzo(L.contorno()); return h


# ═══ Muñecos ═══
ARPILLERA = R5('2e1626 845640 c49660 e6c08c f8e4bc'); HILO = R5('06281e 0e7e54 34dc88 a2ffc4 effff4'); ALFILER = R5('1a1c30 56627e 9cabc4 dbe6f0 ffffff'); LANA = R5('10121c 24283c 434a66 6f7896 a4aec6')
def aguja(L, a, b, g, cabeza=GRANA, r=0., hilo=None):
    """Alfiler de a (la cabeza, de radio r) hasta la punta b. Con `hilo`, es una aguja con ojal."""
    a, b = V(*a), V(*b); d = (b - a) / max(np.hypot(*(b - a)), 1e-6); n = V(-d[1], d[0]) * g; s_ = 1 if n[1] > 0 else -1; L.p(ALFILER, P(a + n, lerp(a, b, .72) + n * .8, b, lerp(a, b, .72) - n * .8, a - n), tono=3); L.p(ALFILER, P(a + n * s_, lerp(a, b, .72) + n * s_ * .8, b, a), tono=1, linea=False)
    if hilo: L.p(ALFILER, E(*a, g * 2.6, g * 1.9, math.atan2(d[1], d[0])), R=g * 2, luz=.1); L.p(INK, E(*a, g * 1.5, g * .7, math.atan2(d[1], d[0])), tono=0, linea=False)
    if r: L.p(cabeza, E(*a, r), R=r, luz=.12); r > 2 and L.p(cabeza, E(*(a + V(-.3, -.36) * r), r * .3), tono=4, linea=False)
def puntada(L, a, b, n, l, g=1., R=INK, tono=0, brilla=False):
    """Costura de a hasta b, con n puntadas cruzadas de largo l."""
    a, b = V(*a), V(*b); d = (b - a) / max(np.hypot(*(b - a)), 1e-6); m = V(-d[1], d[0]) * l / 2; L.p(R, C(a, b, g * .5), tono=tono, linea=False, corte=.38, brilla=brilla); [L.p(R, C(lerp(a, b, (i + .5) / n) + m, lerp(a, b, (i + .5) / n) - m, g * .5), tono=tono, linea=False, corte=.38, brilla=brilla) for i in range(n)]
def boton(L, q, x, y, r, R=GRANA, hilo=INK):
    """Botón cosido en cruz."""
    L.p(R, red(q, x, y, r), R=r * .8, luz=.14); f = .34 * r; [L.p(hilo, C(q(x - f, y + s * f), q(x + f, y - s * f), max(.5, r * .1)), tono=0 if hilo is INK else 4, linea=False, corte=.36, brilla=hilo is not INK) for s in (-1, 1)]
def muneco(L, q, e, brazos=(2.6, .55), piernas=(1.75, 1.4), boca=0., nv=1, t=0., R=ARPILLERA, cruz=False, clavos=True):
    """Muñeco de trapo de frente: unos 64 px de alto con e = 1, con el ombligo en (0, 0). brazos y piernas: hacia dónde apuntan (izquierda, derecha);
    boca: de 0, cosida, a 1, abierta; cruz: los dos ojos en cruz."""
    fino = e > .42; g = lambda r: r * e
    for l, a in zip((-1, 1), piernas): c = V(l * 5.6, 8); d = c + pol(13.5, a); L.p(R, [C(q(*c), q(*d), g(4.9), g(5.3))], R=g(5), luz=.0); fino and puntada(L, q(*(lerp(c, d, .72) + rot((0, -4), a))), q(*(lerp(c, d, .72) + rot((0, 4), a))), 3, g(3))
    for l, a in zip((-1, 1), brazos): c = V(l * 8, -7); d = c + pol(15, a); L.p(R, [C(q(*c), q(*d), g(4.2), g(4.9))], R=g(5), luz=.03); fino and puntada(L, q(*(lerp(c, d, .76) + rot((0, -4), a))), q(*(lerp(c, d, .76) + rot((0, 4), a))), 3, g(3))
    L.p(R, B(q(-8, -11), q(8, -11), q(11.5, 2), q(10, 12), q(0, 14.5), q(-10, 12), q(-11.5, 2)), R=g(9), luz=.02, tex=.1); puntada(L, q(0, -9), q(0, 13), 5 if fino else 3, g(5), max(1, g(1.3)))
    L.p(GRANA, [red(q, 4.4, -3.4, 2.2), red(q, 8.2, -3.4, 2.2), P(q(2.3, -2.7), q(4.4, -3.8), q(6.3, -2.4), q(8.2, -3.8), q(10.3, -2.7), q(6.3, 3.6))], tono=2, linea=fino)
    k = lambda u, v: q(u, v - 23)
    for i, (x, y) in enumerate(((-8, -12), (-3.4, -17), (2, -18), (7, -15), (11, -10)) if fino else ((-5, -14), (1, -17), (7, -13))): L.p(LANA, T([k(x * .5, -9), k(x * .9, y + 2), k(x * 1.25 + 1.4 * sin(TAU * (t + i * .2)), y - 3.5)], g(2.5), g(1)), R=g(2), luz=.06)
    L.p(R, B(k(0, -13.5), k(11, -11), k(16.4, -1), k(12.6, 9.4), k(0, 12.6), k(-12.6, 9.4), k(-16.4, -1), k(-11, -11)), R=g(13), luz=.06, tex=.1); fino and puntada(L, k(-4.5, -12.6), k(-7, -5.6), 2, g(4))
    if cruz: [L.p(INK, [C(k(l * 7 - 3.4, -1 - s * 3.4), k(l * 7 + 3.4, -1 + s * 3.4), g(1.1))], tono=0, linea=False) for l in (-1, 1) for s in (-1, 1)]
    else: boton(L, k, -7, -.6, 5.2, GRANA if nv < 3 else HILO); [L.p(INK if nv < 3 else HILO, C(k(7 - 3.2, -1 - s * 3.4), k(7 + 3.2, -1 + s * 3.4), g(1.1)), tono=0 if nv < 3 else 3, linea=False, brilla=nv > 2) for s in (-1, 1)]
    if boca > .05: L.p(INK, B(k(-8.6, 5), k(0, 5.6 - boca), k(8.6, 5), k(6, 7 + 5 * boca), k(0, 8 + 5.6 * boca), k(-6, 7 + 5 * boca), n=4), tono=0, linea=False); [L.p(HILO, C(k(x, 4.8), k(x * .8, 7.6 + 5 * boca - abs(x) * .2), max(.55, g(.7))), tono=3, linea=False, corte=.36, brilla=True) for x in ((-5, 0, 5) if fino else (0,))]
    else: L.p(INK, [C(k(a, b), k(c, d), g(.75)) for a, b, c, d in ((-8, 5.4, -3, 7), (-3, 7, 3, 7), (3, 7, 8, 5.4))], tono=0, linea=False, corte=.36); [L.p(INK, C(k(x, 4.4 + .2 * abs(x) * 0), k(x, 9), g(.7)), tono=0, linea=False, corte=.36) for x in ((-6, -2, 2, 6) if fino else (-4, 0, 4))]
    if clavos and nv > 1: [aguja(L, k(*a), k(*b), max(.7, g(.9)), c, g(2.9)) for a, b, c in ((((17, -16), (8, -7), GRANA), ((-21, -6), (-12, -3), BRONCE)) + ((((3, -25), (1, -12), HILO),) if nv > 2 else ()))]; aguja(L, q(-19, 7), q(-7, 3), max(.7, g(.9)), LILA, g(2.9))

def tijera(L, q, e, ab=.5, R=ALFILER, M=GRANA):
    """Tijera que apunta a +u, con el tornillo en (0, 0): unos 100 px con e = 1. ab: cuánto se abre."""
    for l in (1, -1):
        k = lambda u, v: q(*rot((u, v), l * .42 * ab)); L.p(M, [red(k, -30, l * 10, 11.5, 9.4, 18), ('-', red(k, -30.5, l * 10, 6.4, 4.8, 14))], R=3.4 * e, luz=.08); L.p(M, P(k(-20, l * 5), k(-3, l * 2.4), k(-3, -l * 3.4), k(-22, l * .6)), R=3 * e, luz=.05)
        L.p(R, P(k(-6, -l * 4.6), k(6, -l * 6.4), k(34, -l * 4.6), k(56, 0), k(34, l * 1.4), k(-6, l * 2.4)), tono=3); L.p(R, P(k(-4, l * .6), k(34, -l * .8), k(56, 0), k(34, l * 1.4), k(-5, l * 2.4)), tono=2 if l < 0 else 1, linea=False); e > .5 and L.p(R, C(k(4, -l * 4.6), k(32, -l * 3.4), .5), tono=4, linea=False, corte=.36)
    L.p(BRONCE, red(q, 0, 0, 3.6), R=3 * e, luz=.15); e > .5 and L.p(INK, C(q(-2, 1), q(2, -1), .5), tono=0, linea=False, corte=.36)
def hebra(h, pts, g=1.1, t=0., R=HILO):
    """Hilo encantado, con su brillo."""
    L = h.lienzo(); L.p(R, [C(a, b, g) for a, b in zip(pts, pts[1:])], tono=2, brilla=True); [L.p(R, C(a, b, g * .5), tono=4, linea=False, corte=.36, brilla=True) for i, (a, b) in enumerate(zip(pts, pts[1:])) if (i / len(pts) * 3 - t) % 1 < .5]; h.lienzo(L.contorno())
def vuela_muneco(t, nv):
    """Un alfiler que arrastra su hilo; en el nivel 3 lo monta un muñeco y en el 6, el muñeco va sobre una tijera que se abre y se cierra."""
    w = lambda f: sin(TAU * (t + f)); h = Hoja({1: 38, 2: 54, 3: 76}[nv], 6, 6 * (nv > 1)); x0, l, am = {1: (-10, 27, 4), 2: (-22, 30, 5.4), 3: (-29, 28, 6)}[nv]; on = lambda f: [V(x0 - l * i / 12, am * sin(TAU * (t - i / 9 + f)) * i / 12 + (f * 8 - 2) * (nv > 2)) for i in range(13)]
    nv > 2 and estela(h, t, -16, 34, 11, HILO, 3, 2, 6.4); hebra(h, on(0), 1.1 + .2 * nv, t * 2); nv > 2 and hebra(h, on(.5), 1.4, t * 2 + .5); L = h.lienzo()
    if nv == 1: aguja(L, (-9, 0), (29, 0), 1.7, GRANA, 5.2)
    elif nv == 2: aguja(L, (-25, 7), (38, 7), 1.9, GRANA, 0, True); muneco(L, recto(-1, -5 + w(0), .2 + .06 * w(.1), .54), .54, (.35 + .2 * w(.2), .75), (1.25, .85), 0, 2, t, clavos=False)
    else:
        tijera(L, recto(6, 8, 0, .8), .8, .5 + .4 * w(0)); muneco(L, recto(-6, -8 + w(.2), .16, .64), .64, (-2.5 + .25 * w(.3), .62), (1.5, 1.), .8, 3, t)
    h.lienzo(L.contorno()); return tenue(h, .5) if nv > 2 else h

MADERA = R5('1e1016 54301e 8a5630 ba8250 e4b884')
def cruceta(L, q, e, ang=0.):
    """El mando de la marioneta: dos maderas en cruz. Devuelve de dónde cuelgan los cinco hilos."""
    k = lambda u, v: q(*rot((u, v), ang)); L.p(MADERA, P(k(-3, -9), k(3, -9), k(2.4, 7), k(-2.4, 7)), R=2.4 * e, luz=.06); L.p(MADERA, P(k(-22, -4), k(22, -4), k(22, .6), k(-22, .6)), R=2.6 * e, luz=.08); return [k(-20, 0), k(20, 0), k(0, 6), k(-9, 0), k(9, 0)]
def marioneta(h, x, y, e, ang, brazos, piernas, boca, nv, t, alto=46., hilos=1., cae=0., clavos=True):
    """Un muñeco colgado de su cruceta. hilos: cuánto les queda a los hilos; cae: cuánto se desploma."""
    q = recto(x, y + cae * 14 * e, .5 * cae, e); z = h.lienzo(); s_ = cruceta(z, recto(x, y - (26 + alto) * e, 0, e), e, ang) if hilos > 0 else None
    if s_:
        ma = [V(l * 8, -7) + pol(15, a) for l, a in zip((-1, 1), brazos)]; pi_ = [V(l * 5.6, 8) + pol(13.5, a) for l, a in zip((-1, 1), piernas)]
        for a, b in zip(s_, (q(*ma[0]), q(*ma[1]), q(0, -36), q(*pi_[0]), q(*pi_[1]))): b = lerp(a, b, hilos) + V(0, 3 * (1 - hilos)); z.p(HILO, C(a, b, .8), tono=2, brilla=True, corte=.36)
        h.lienzo(z.contorno())
    L = h.lienzo(); muneco(L, q, e, brazos, piernas, boca, nv, t, clavos=clavos); h.lienzo(L.contorno()); return q
def animas(h, k, r, n=6, sem=0, R=HILO, y0=0., alto=26.):
    """Almitas verdes que suben y se apagan."""
    fuego_fatuo(h, [(pol(r, TAU * i / n)[0] * (.5 + .6 * al(i, sem)), y0 + pol(r, TAU * i / n)[1] * .5 - alto * k * (.6 + .7 * al(i, sem + 1)), -pi / 2 + .5 * sin(TAU * (k * 1.5 + al(i, sem + 2))), 15 * z, 4.6 * z) for i in range(n) for z in (sin(pi * min(1, .25 + .8 * k)) * (1 - .6 * k) * (.7 + .5 * al(i, sem + 3)),) if z > .12], R=R)
def doble_muneco(k):
    """Una marioneta que baja de sus hilos, tira las agujas y se desploma cuando se los cortan."""
    h = Hoja(50, 8, 12); e = .8; c = max(0, (k - .68) / .3); b = 1 - max(0, 1 - k / .16) ** 2; w = lambda f: sin(TAU * (k * 1.6 + f)); tira = min(1, max(0, k - .08) / .16); c > 0 and animas(h, c, 24, 7, 4, y0=18)
    if k > .9: h2 = Hoja(50, 8, 12); marioneta(h2, 0, 20, e, 0, (1.9, 1.2), (2.3, .9), .2, 2, k, 0, 0, 1, False); pega(h, deshace(h2, .62)); return h
    q = marioneta(h, 0, 20 - 22 * (1 - b), e, .2 * w(0), (lerp(2.2, 3.5, tira) + .2 * w(.2) * (k > .5), lerp(.9, -.36, tira) - .2 * w(.4) * (k > .5)) if c <= 0 else (2.1, 1.1), (1.9 + .3 * w(.1), 1.25 + .3 * w(.3)) if c <= 0 else (2.2, 1.), .9 * (k < .68), 3, k, 40, 1 if c <= 0 else max(0, 1 - 2.2 * c), c)
    if .05 < k < .55: L = h.lienzo(); [aguja(L, o, o + pol(21, a), 1.5, (GRANA, LILA, BRONCE)[j], 3.4) for l in (-1, 1) for j in range(3) for a in ((pi if l < 0 else 0) + l * (-.1 + (j - 1) * .42),) for o in (q(l * 22, -12) + pol(2 + 50 * max(0, k - .24), a),)]; h.lienzo(L.contorno())
    return h


# ═══ Gato negro ═══
PELO = R5('0a0616 1b1239 34235f 5f45a6 a68cea'); RAYA = R5('240638 6a1290 b42cdc ec7cff ffd4ff'); OJOS = R5('4a2c06 c88a0c ffd636 fff28a ffffe0'); COLMI = R5('2c1a34 a898a4 ece0cc fffaea ffffff'); SOMBRA = R5('080412 190f34 33205e 5f3ea6 9a76e8')
def risa(L, q, e, a=1., n=7, brilla=True):
    """La sonrisa: una medialuna de dientes de 38 de ancho con el medio en (0, 9). a: cuánto se abre."""
    sup = [(-21, -.6), (-14.4, 5.4), (-7, 8), (0, 8.8), (7, 8), (14.4, 5.4), (21, -.6)]; inf = [(17, 7 + 2.4 * a), (9, 11.4 + 5 * a), (0, 12.6 + 6 * a), (-9, 11.4 + 5 * a), (-17, 7 + 2.4 * a)]
    f = lambda z: B(*[q(x * z, 9.6 + (y - 9.6) * z + (1 - z) * 2.4 * a) for x, y in sup + inf], n=4); L.p(INK, f(1.07), tono=0, linea=False); L.p(COLMI, f(.9), tono=3, linea=False, brilla=brilla)
    m = [V(x, lerp(np.interp(x, [p[0] for p in sup], [p[1] for p in sup]), np.interp(x, [p[0] for p in inf[::-1]], [p[1] for p in inf[::-1]]), .52)) for x in np.linspace(-18, 18, 2 * n + 1)]
    if e > .42: z = [q(*(p + V(0, (1.9 if i % 2 else -1.9) * a))) for i, p in enumerate(m)]; L.p(INK, [C(u, v, .5) for u, v in zip(z, z[1:])], tono=0, linea=False, corte=.36)
    else: [L.p(INK, C(q(x, 3), q(x, 19), .5), tono=0, linea=False, corte=.5, dentro=COLMI) for x in np.linspace(-10.5, 10.5, 4)]
def ojos_gato(L, q, e, ab=1., mira=0., brilla=True):
    """Los dos ojos. ab: de 0, cerrados, a 1."""
    for l in (-1, 1):
        if ab < .2: L.p(OJOS, [C(q(l * 5, -3), q(l * 10, -1.4), .8 * e), C(q(l * 10, -1.4), q(l * 15.6, -4.4), .8 * e)], tono=2, linea=False, corte=.36, brilla=brilla); continue
        f = lambda z: B(*[q(l * (10.4 + x * z), -4 + y * z * ab) for x, y in ((-6.2, 2.4), (-3.4, -2.6), (2.4, -6), (7, -5.6), (6, 1), (2, 4.6), (-3, 4.8))], n=4); L.p(INK, f(1.24), tono=0, linea=False); L.p(OJOS, f(1), tono=2, linea=False, brilla=brilla); e > .42 and L.p(OJOS, f(.62), tono=3, linea=False, brilla=brilla)
        L.p(INK, P(q(l * 10.2 + mira, -4 - 5 * ab), q(l * 10.2 + mira + 1.5, -3.6), q(l * 10.2 + mira, -3.6 + 4.6 * ab), q(l * 10.2 + mira - 1.5, -3.6)), tono=0, linea=False, corte=.4); e > .5 and L.p(OJOS, red(q, l * 10.4 - 2.6, -6, 1.1), tono=4, linea=False, brilla=brilla)
def cara_gato(L, q, e, a=1., ab=1., mira=0., R=PELO):
    """Cabeza de gato de frente: unos 52 px de ancho con e = 1."""
    fino = e > .42
    for l in (-1, 1):
        A, K, D = V(21 * l, -6), V(23.5 * l, -32), V(4 * l, -17); L.p(R, P(q(*A), q(*K), q(*D)), R=5 * e, luz=.05 * l); L.p(RAYA, P(q(*lerp(A, D, .24)), q(*lerp(K, (A + D) / 2, .26)), q(*lerp(A, D, .74))), linea=False, tono=2 if fino else 1)
    L.p(R, [P(q(l * 17, 0), q(l * x, y), q(l * 12, 12)) for l in (-1, 1) for x, y in ((29, 4), (28, 11), (22, 17))], R=5 * e, luz=-.04)
    L.p(R, B(q(0, -18.4), q(12, -17), q(21, -8), q(23.4, 2), q(19, 12), q(9, 19), q(0, 21), q(-9, 19), q(-19, 12), q(-23.4, 2), q(-21, -8), q(-12, -17)), R=14 * e, luz=.06)
    L.p(RAYA, [P(q(-1.8, -18.6), q(1.8, -18.6), q(0, -9.4))] + [P(q(l * x, -18 + abs(x) * .16), q(l * (x + 3), -17 + abs(x) * .16), q(l * (x - 1.4), -10.6)) for l in (-1, 1) for x in (5.6,)], tono=2, linea=False); fino and L.p(RAYA, [P(q(l * 23.6, y - 1.5), q(l * 23, y + 1.5), q(l * 16.6, y + .4)) for l in (-1, 1) for y in (-3.6, 1.4)], tono=2, linea=False)
    fino and [L.p(PELO, C(q(l * 19, y * .7 + 3), q(l * x, y), .5), tono=4, linea=False, corte=.3) for l in (-1, 1) for x, y in ((34, -3), (36, 7))]
    ojos_gato(L, q, e, ab, mira); risa(L, q, e, a); L.p(RAYA, P(q(-2.5, 2.6), q(2.5, 2.6), q(0, 5.8)), tono=3, linea=False)
def cola_gato(L, pts, g, R=PELO, rayas=3, punta=True):
    """Cola larga con anillos de color."""
    n = len(pts) - 1; w = lambda i: g * (1 - .3 * i / n); L.p(R, [C(pts[i], pts[i + 1], w(i), w(i + 1)) for i in range(n)], R=g, luz=.05)
    for j in range(rayas): i = int(n * (.28 + .5 * j / rayas)); d = pts[i + 1] - pts[i]; L.p(RAYA, C(pts[i], pts[i] + d * .7, w(i) * .98), tono=2, linea=False, dentro=R)
    punta and L.p(RAYA, [C(pts[i], pts[i + 1], w(i) * .98) for i in range(int(n * .86), n)], R=g, luz=.1, linea=False)
def garras(L, q, e, x, y, a, n=3, l=5., ab=1.):
    """Uñas que salen de una pata."""
    for j in range(n): o = V(x, y) + rot((0, (j - (n - 1) / 2) * 2.7), a); L.p(COLMI, P(q(*(o + rot((0, -1.2), a))), q(*(o + rot((l, .4), a))), q(*(o + rot((0, 1.2), a)))), tono=3, linea=e > .42)
def gato(L, q, e, t, nv=1, c=None, cara=True):
    """Gato que salta hacia +u con la cara hacia el que juega: unos 110 px de la cola a las uñas con e = 1."""
    s = sin(TAU * t) if c is None else c; x1 = .5 + .5 * s; esp = lado_(q); o = q(0, 0); A = lambda d: math.atan2(*(q(cos(d), sin(d)) - o)[::-1])
    S_, H_ = V(lerp(13, 18, x1), lerp(-3, -6, x1)), V(lerp(-18, -24, x1), lerp(-3, -4, x1)); Cb = V(lerp(27, 33, x1), lerp(-15, -12, x1)); OSC = [PELO[0], PELO[0], PELO[1], PELO[2], PELO[3]]
    cola_gato(L, linea(*q(*(H_ + V(-5, -2))), A(pi + .2), 58 * e, lambda u: esp * (.05 * sin(TAU * (t - u * .7)) + .05 * u) / e, 16), 3.7 * e)
    def pata(o, a, l, g, R, cod):  # muslo, canilla y uñas
        r = o + pol(l * .48, a); p = r + pol(l * .56, a + cod); L.p(R, [C(q(*o), q(*r), g * 1.5 * e, g * e), C(q(*r), q(*p), g * e, g * .86 * e), E(*q(*(p + pol(1.6, a + cod))), g * 1.16 * e, g * 1.06 * e)], R=g * e, luz=.03); garras(L, q, e, *(p + pol(3.4, a + cod)), a + cod, 3, 5.4)
    fa, ha = lerp(1.7, .32, x1), pi - lerp(1.7, .36, x1); pata(S_ + V(5, 3), fa - .22, 32, 3.2, OSC, lerp(-.9, -.1, x1)); pata(H_ + V(4, 3), ha + .2, 33, 3.5, OSC, lerp(.9, .05, x1))
    lo = curva(S_, V(-3, lerp(-15, -9, x1)), H_, 11); gr = [(lerp(9, 8, i / 10) - 2.2 * sin(pi * i / 10)) * e for i in range(11)]; L.p(PELO, [C(q(*lo[i]), q(*lo[i + 1]), gr[i], gr[i + 1]) for i in range(10)] + [C(q(*S_), q(*(Cb + V(-4, 2))), 8.6 * e, 7.4 * e), E(*q(*(H_ + V(1, .6))), 8.8 * e, 8.4 * e)], R=9 * e, luz=.04)
    for i in (2, 4, 6, 8): b = V(*lo[i]); L.p(RAYA, P(q(*(b + V(-1.9, -gr[i] / e - .4))), q(*(b + V(1.9, -gr[i] / e - .4))), q(*(b + V(-1, 1.6)))), tono=2, linea=False, dentro=PELO)
    pata(S_ + V(-1, 4), fa, 31, 3.5, PELO, lerp(-1., -.12, x1)); pata(H_ + V(0, 3), ha, 33, 3.9, PELO, lerp(1., .1, x1))
    cara and cara_gato(L, lambda u, v: q(*(Cb + V(u, v) * .74)), e * .74)
def bruma(h, pts, R=SOMBRA, cortes=(.2, .5, .9, 1.4)):
    """Sombra que se mueve como humo. pts: (x, y, ángulo, largo, radio)."""
    c = Campo(h); [c.lengua(x, y, cos(a), sin(a), l, r, 1.) for x, y, a, l, r in pts]; h.calor(c, R, cortes, brilla=False)
def charco(h, r, t, c=(0, 0), n=10, ap=.34, alto=9.):
    """Charco de sombra en el piso, con el borde que humea."""
    w = lambda f: sin(TAU * (t + f)); pts = [(c[0] + r * .84 * cos(a), c[1] + r * .84 * ap * sin(a), -pi / 2 + .7 * cos(a) + .25 * w(al(i, 4)), alto * (.7 + .6 * al(i, 2)) * (1 + .2 * w(al(i, 3))), r * .2) for i in range(n) for a in (TAU * i / n,)]; L = h.lienzo(); L.p(SOMBRA, E(*c, r, r * ap), tono=1, linea=False); bruma(h, [p_ for p_ in pts if p_[1] < c[1]]); h.lienzo(L.contorno()); L = h.lienzo(); L.p(SOMBRA, E(c[0], c[1] + .4, r * .74, r * ap * .7), tono=0, linea=False); h.lienzo(L)
def vuela_gato(t, nv):
    """Primero es solo una sonrisa en la sombra; en el nivel 3 se le ve la cabeza y en el 6, el gato entero."""
    w = lambda f: sin(TAU * (t + f)); h = Hoja({1: 36, 2: 46, 3: 72}[nv], 6)
    if nv < 3:
        e = {1: .68, 2: .68}[nv]; r = {1: 12, 2: 14.5}[nv]; bruma(h, [(2 + r * .5 * cos(a), 1 + r * .36 * sin(a), a + .5 * w(i / 9), r * (1.05 + .22 * w(al(i, 3))), r * .56) for i in range(9) for a in (TAU * i / 9 + .2,)] + [(0, y, pi + .2 * w(f), l, r * .6) for y, l, f in ((-4.6, 28 + 5 * nv, .2), (4.6, 30 + 5 * nv, .6))]); L = h.lienzo(); q = recto(3, -2 if nv < 2 else 1, .05 * w(0), e)
        if nv < 2: ojos_gato(L, q, e, .9); risa(L, q, e, .9 + .2 * w(.1))
        else: cara_gato(L, q, e, .9 + .2 * w(.1))
    else: e = .66; bruma(h, [(-17, y, pi + .2 * w(f), l, r) for y, l, r, f in ((-3.4, 34, 5.4, 0), (3.4, 38, 6, .35))]); L = h.lienzo(); gato(L, recto(2, 2, 0, e), e, t, 3, .8 + .2 * w(0))
    h.lienzo(L.contorno()); return h
def gato_sentado(L, q, e, t, a=1., ab=1., pata=0., cola=1., cara=True):
    """Gato sentado de frente, con los pies en v = 0: unos 78 px de alto con e = 1. pata: cuánto levanta la derecha."""
    k = q; w = lambda f: sin(TAU * (t + f)); esp = lado_(q); o = q(0, 0); A = math.atan2(*(q(1, -.28) - o)[::-1]); cola and cola_gato(L, linea(*k(10, -5), A, 56 * e, lambda u: esp * (-.05 * (1 - u) + .075 * u * (1 + .25 * w(-u * .6)) * cola) / e, 16), 3.9 * e)
    [L.p(PELO, E(*k(l * 11, -8), 8.4 * e, 8.6 * e), R=8 * e, luz=.02) for l in (-1, 1)]; L.p(PELO, B(k(-12, -2), k(-13.4, -17), k(-9, -33), k(0, -38), k(9, -33), k(13.4, -17), k(12, -2), k(0, 1)), R=11 * e, luz=.05); [L.p(RAYA, P(k(l * 13.4, y - 1.8), k(l * 13.2, y + 1.8), k(l * 5.6, y + .8)), tono=2, linea=False, dentro=PELO) for l in (-1, 1) for y in (-27, -20, -13)]
    for l in (-1, 1):
        if l > 0 and pata > .05: c, d = V(8, -27) + pol(10, -.2 - .5 * pata), V(8, -27) + pol(10, -.2 - .5 * pata) + pol(13, -.9 - .5 * pata); L.p(PELO, [C(k(8, -26), k(*c), 4.6 * e, 4.2 * e), C(k(*c), k(*d), 4.2 * e, 4 * e), E(*k(*d), 5.2 * e, 5 * e)], R=4.4 * e, luz=.06); garras(L, q, e, *(d + pol(4.4, -.9 - .5 * pata)), -.9 - .5 * pata, 3, 7)
        else: L.p(PELO, C(k(l * 5.2, -19), k(l * 5.6, -3), 4.3 * e, 3.9 * e), R=4 * e, luz=.07); L.p(PELO, E(*k(l * 6, -1), 5 * e, 3 * e), R=3.4 * e, luz=.1); [L.p(COLMI, E(*k(l * 6 + j * 2.6, 1.2), 1 * e, 1.3 * e), tono=3, linea=False, corte=.4) for j in (-1, 0, 1)]
    cara and cara_gato(L, lambda u, v: k(u * .86, v * .86 - 47), e * .86, a, ab)
def zarpazo(h, k, r, giro_=0., n=4, c=(0, 0), R=RAYA, largo=2., g=1.):
    """Cuatro rasguños curvos que se abren de un tirón y se apagan."""
    L = h.lienzo(); s1 = min(1, k * 2.6); s0 = max(0, (k - .42) / .58) ** 1.2; z = 1 - .35 * s0
    for i in range(n):
        x = i - (n - 1) / 2; q = recto(*c, giro_, r, 1); f = lambda s: V(x * .32 + .16 * sin(pi * s), (s - .5) * largo * (1 - .07 * x * x)); m = 9; ps = [s0 + (s1 - s0) * j / m for j in range(m + 1)]
        if s1 - s0 < .06: continue
        an = [.1 * r * g * z * sin(pi * min(1, max(0, .06 + .94 * p_))) ** .8 * (1 - .12 * abs(x)) for p_ in ps]
        for tn, zz in ((1, 1.5), (2, 1.), (4, .5)): L.p(R, P(*[q(*f(p_)) + rot((a * zz, 0), giro_) for p_, a in zip(ps, an)], *[q(*f(p_)) - rot((a * zz * .5, 0), giro_) for p_, a in list(zip(ps, an))[::-1]]), linea=tn == 1, tono=tn, brilla=True)
    h.lienzo(L.contorno())
def doble_gato(k):
    """La sonrisa aparece primero, después el gato entero, que rasguña el aire; se va y la sonrisa queda."""
    h = Hoja(50, 8, 4); e = .84; w = lambda f: sin(TAU * (k * 1.5 + f)); u = max(0, (k - .6) / .38); en = min(1, k / .2); y = 36; charco(h, 25 * (1 - .5 * u), k * 1.5, (0, y - 1), 9); d = Hoja(50, 8, 4); L = d.lienzo(); gato_sentado(L, recto(0, y, 0, e), e, k * 1.5, 1, 1, min(1, max(0, k - .1) * 6) * (1 - min(1, max(0, k - .5) * 5)), cara=False); d.lienzo(L.contorno()); L = d.lienzo(); q = recto(0, y - 47 * e, 0, e * .86); cara_gato(L, q, e * .86); d.lienzo(L.contorno())
    deshace(d, max(1 - en * 1.3, 1.2 * u), lambda X, Y: np.clip(.5 + (Y * (1 if u > 0 else -1)) / 90, 0, 1) if u > 0 else .5 + (Y - y) / 120); pega(h, d); L = h.lienzo(); z = 1 - .3 * max(0, u - .6) / .4; q2 = lambda a, b: q(a * z, b * z); k < .95 and ojos_gato(L, q2, e * .86, 1 if u < .5 else .5); risa(L, q2, e * .86, 1); h.lienzo(L.contorno()); .08 < k < .7 and zarpazo(h, (k - .08) / .6, 27, .5, 4, (27, -4), g=.8); return h


# ─── Abismo: el aura por nivel, lo que sale del piso en el nivel 3 y cómo se lleva a los que mueren en el 6 ───
CAMPO = {1: 150, 2: 170, 3: 200}  # radio del poder en los niveles 1, 3 y 6
def sector(r0, r1, a0, a1, n=5): return P(*[pol(r1, lerp(a0, a1, i / n)) for i in range(n + 1)], *[pol(r0, lerp(a1, a0, i / n)) for i in range(n + 1)])
def remolino(h, R, n, R_, vueltas=.34, alfa=(120, 150), r0=.16, r1=.7):
    """Brazos oscuros que se enroscan hacia el medio: lo que tira para adentro."""
    L = h.lienzo()
    for i in range(n):
        f = lambda u, d: pol(R * lerp(r1, r0, u), TAU * (i / n + vueltas * u) + d * (1 - u) ** .7); [L.p(R_, P(*[f(j / 12, 0) for j in range(13)], *[f(j / 12, w) for j in range(12, 0, -1)], *[f(0, w * (1 - j / 6)) for j in range(6)]), linea=False, tono=tn, alfa=al_) for w, tn, al_ in ((TAU / n * .46, 0, alfa[0]), (TAU / n * .12, 2, alfa[1]))]
    h.lienzo(L)
def ruleta(t, nv):
    """Una ronda de naipes acostados; desde el nivel 3 gira alrededor de una ruleta."""
    R = CAMPO[nv]; h = Hoja(R, 26); n = {1: 24, 2: 28, 3: 32}[nv]; e = {1: .96, 2: 1.04, 3: 1.14}[nv]; remolino(h, R, {1: 5, 2: 6, 3: 7}[nv], GRANA, r1=.76 if nv < 2 else .68); L = h.lienzo(); cn = lambda r, g, tn=2: L.p(BRONCE, [E(0, 0, r), ('-', E(0, 0, r - g))], linea=False, tono=tn, brilla=True)
    if nv > 1:
        m = 36; a, b = .69 * R, .815 * R; L.p(BRONCE, [E(0, 0, b + 3), ('-', E(0, 0, a - 3))], tono=1)
        for i in range(m): x0, x1 = TAU * i / m, TAU * (i + 1) / m; pr = (i + int(t * 4) * 3) % 12 == 0; L.p(GRANA if i % 2 else TINTA, sector(a, b, x0 + .008, x1 - .008), linea=False, tono=2 if pr else 1, alfa=235); nv > 2 and palo(L, recto(*pol((a + b) / 2, (x0 + x1) / 2), (x0 + x1) / 2 + pi / 2, 1.15), 'pdtc'[i % 4], 3 if pr else 2, False, False, CARTON if i % 2 else LILA)
        cn(b + 3, 1.6, 3); cn(a - 1.4, 1.6, 3)
        for i in range(12): pr = (i + int(t * 4)) % 4 == 0; L.p(BRONCE, E(*pol(a - 6, TAU * i / 12), 2.5), R=2, tono=4 if pr else 2, brilla=True)
    else: cn(R * .8, 1.6)
    for i in range(n): a = TAU * i / n; naipe(L, recto(*pol(R * .94, a), a + pi / 2, e), e, 'x' if i % 2 else 'pctd'[i // 2 % 4]); pr = (i + int(t * 4)) % 4 == 0; L.p(BRONCE, P(*[pol(R * .94 + d * (3.4 if pr else 2.4), a + pi / n + o / R) for d, o in ((1.5, 0), (0, 2.6), (-1.5, 0), (0, -2.6))]), tono=4 if pr else 3, brilla=True)
    h.lienzo(L.contorno()); return h
def ronda_bufon(t):
    """Bufón que baila sobre la ruleta y hace malabares con fichas."""
    h = Hoja(40, 4, 10); e = .56; w = lambda f: sin(TAU * (t + f)); q = recto(0, 2 - 3 * abs(w(0)), .1 * w(0), e); L = h.lienzo(); L.p(INK, E(0, 20, 13, 4), linea=False, tono=0, alfa=130); bufon(L, q, e, [V(-22 - 2 * w(.1), -22 - 7 * w(.25)), V(22 + 2 * w(.1), -22 + 7 * w(.25))], ((-9 - 3 * w(0), 31 - 5 * max(0, w(0))), (9 - 3 * w(0), 31 - 5 * max(0, -w(0)))), .7, t); h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(3): u = (t + i / 3) % 1; palo(L, recto(lerp(-15, 15, u), -24 - 22 * sin(pi * u), 0, 1.05), 'pcd'[i], 3, True, True, (LILA, GRANA, BRONCE)[i])
    h.lienzo(L.contorno()); return h
def ronda_muneco(t, nv):
    """Muñecos que bailan en ronda a tu alrededor."""
    e = {1: .6, 2: .74, 3: .9}[nv]; h = Hoja({1: 34, 2: 42, 3: 50}[nv], 6); w = lambda f: sin(TAU * (t + f)); s_ = w(0); y = -3 * abs(s_) * e; f0 = 24 * e; L = h.lienzo(); L.p(INK, E(0, f0, 15 * e, 4.4 * e), linea=False, tono=0, alfa=130); h.lienzo(L); nv > 2 and fuego_fatuo(h, [x for l in (-1, 1) for x in llamita(l * 13 * e, f0 - 1, 15, 4.4, t + .3 * l)], R=HILO); L = h.lienzo()
    muneco(L, recto(0, y, .13 * s_, e), e, (pi + .42 + .16 * s_, -.42 + .16 * s_), (1.75 + .5 * max(0, s_), 1.4 - .5 * max(0, -s_)), (.5 + .5 * abs(w(.1))) * (nv > 2), nv, t); h.lienzo(L.contorno()); return tenue(h, .45) if nv > 2 else h
def ronda_gato(t, nv):
    """Sonrisas que se asoman de la sombra; en el nivel 3 sacan la cabeza y en el 6 son gatos sentados."""
    w = lambda f: sin(TAU * (t + f)); ab = 0 if .82 < t < .95 else 1
    if nv < 3:
        e = {1: .66, 2: .74}[nv]; r = {1: 14, 2: 18}[nv]; h = Hoja({1: 30, 2: 38}[nv], 6); bruma(h, [(r * .62 * x, 9 - 2 * (1 - x * x), -pi / 2 + .35 * x + .22 * w(f), l * (1 + .16 * w(f + .3)), r * .5) for x, l, f in ((-1, r * 1.1, 0), (-.5, r * 1.5, .3), (0, r * 1.7, .55), (.5, r * 1.5, .8), (1, r * 1.1, .15))]); L = h.lienzo(); q = recto(0, (0 if nv < 2 else -1) + 1.6 * w(0), .08 * w(.2), e)
        if nv < 2: ojos_gato(L, q, e, ab); risa(L, q, e, .9 + .15 * w(.1))
        else: cara_gato(L, q, e, .9 + .15 * w(.1), ab)
    else: e = .74; h = Hoja(50, 6, 6); charco(h, 20, t, (0, 27), 8, .34, 7); L = h.lienzo(); gato_sentado(L, recto(0, 28, 0, e), e, t, .9 + .15 * w(.1), ab, .5 + .5 * w(.3) if t > .99 else 0)
    h.lienzo(L.contorno()); return h
def ovalo(h, r, R, t, ap=.62, tono=(1, 0), n=0, giro_=0., alfa=255):
    """Aviso en el piso: un óvalo oscuro con el borde encendido. n: puntadas del borde, si va cosido; alfa: cuánto tapa."""
    L = h.lienzo(); L.p(R, E(0, 0, r - 1, (r - 1) * ap), linea=False, tono=tono[1], alfa=alfa); L.p(R, E(0, 0, r * .74, r * .74 * ap), linea=False, tono=tono[0], alfa=int(alfa * .92)); L.p(R, [E(0, 0, r, r * ap), ('-', E(0, 0, r - 2, (r - 2) * ap))], linea=False, tono=2, brilla=True); [L.p(R, C(pol(r - 4.6, a) * V(1, ap), pol(r - 4.6, a + TAU / n * .5) * V(1, ap), 1), linea=False, tono=3, brilla=True) for i in range(n) for a in (TAU * (i + t) / n + giro_,)]; h.lienzo(L)
def suelo_(a=0., e=1., ap=.62, c=(0, 0)): return lambda u, v: V(*c) + rot((u * e, v * e), a) * V(1, ap)  # acostado en el piso
def marca_naipe(t, r=36): h = Hoja(r, 6); ovalo(h, r, GRANA, t, n=12); L = h.lienzo(); naipe(L, suelo_(.34, 1.3 + .06 * sin(TAU * t)), 1.3, 'x', True); [palo(L, suelo_(0, .84, .8, pol(r * .78, a) * V(1, .62)), 'pctd'[i], 3, True, False, (LILA, GRANA)[i % 2]) for i in range(4) for a in (TAU * i / 4 + .5,)]; h.lienzo(L.contorno()); return h
def marca_muneco(t, r=36):
    """Un remiendo en el piso que está por descoserse."""
    h = Hoja(r, 6); w = lambda f: sin(TAU * (t + f)); L = h.lienzo(); L.p(ARPILLERA, B(*[pol(r * (.93 + .05 * (i % 2)), TAU * i / 12) * V(1, .62) for i in range(12)], n=3), R=6, tex=.16, luz=-.08); L.p(HILO, [C(pol(r * .82, a) * V(1, .62), pol(r * .82, a + .2) * V(1, .62), 1) for i in range(16) for a in (TAU * i / 16,)], linea=False, tono=2 if t < .5 else 3, brilla=True); g = 5 + 2.4 * w(0); L.p(INK, B((-26, 0), (-12, -g * .8), (0, -g), (12, -g * .8), (26, 0), (12, g * .8), (0, g), (-12, g * .8)), tono=0, linea=False); L.p(HILO, E(0, 0, 10, g * .5), tono=1, linea=False, brilla=True)
    [L.p(HILO, C((x - 3, -g * 1.1 - 1.6), (x + 3, g * 1.1 + 1.6), 1), tono=3, linea=False, brilla=True) for x in (-18, -6, 6, 18)]; [L.p(HILO, C((x + 3, -g * 1.1 - 1.6), (x - 3, g * 1.1 + 1.6), 1), tono=3, linea=False, brilla=True) for x in (-18, -6, 6, 18)]; h.lienzo(L.contorno()); return h
def marca_gato(t, r=36): h = Hoja(r, 10); charco(h, r, t, (0, 0), 13, .6, 9); ovalo(h, r * .96, RAYA, t, tono=(0, 0)); L = h.lienzo(); ojos_gato(L, recto(0, 4, 0, 1.15), 1.15, 0 if t > .8 else .8, 2.4 * sin(TAU * t)); h.lienzo(L); return h

def resorte(L, a, b, r, n=6, R=ALFILER):
    """Resorte de a hasta b."""
    a, b = V(*a), V(*b); d = (b - a) / max(np.hypot(*(b - a)), 1e-6); m = V(-d[1], d[0]); f = lambda s: lerp(a, b, s) + m * r * cos(TAU * n * s) + d * r * .34 * sin(TAU * n * s); L.p(R, [C(f(i / (n * 10)), f((i + 1) / (n * 10)), 1.5) for i in range(n * 10)], R=1.8, luz=.1)
def sale_naipe(k, r=36):
    """Caja de sorpresas: del naipe salta un bufón con resorte."""
    h = Hoja(50, 10, 34); y0 = 0; a = min(1, k / .2); b = 1 if k < .68 else max(0, 1 - (k - .68) / .3); al_ = a * b; bo = sin(k * 26) * max(0, 1 - k / .7); H = 52 * al_ * (1 + .16 * bo); x = 9 * sin(k * 15) * al_; ovalo(h, r * min(1, .5 + 2 * a) * (.55 + .45 * b), GRANA, k, n=12); k < .24 and (lambda L: (destello_hielo(L, r * (1.3 - 3 * k), 8, .2, BRONCE, .55), h.lienzo(L)))(h.lienzo()); L = h.lienzo()
    [naipe(L, suelo_(.34, 1.25, .62, (l * (4 + 15 * a * b), 1 + 3 * l * a)), 1.25, 'x') for l in (-1, 1)]; h.lienzo(L.contorno()); .1 < k and caida_palos(h, (k - .1) / .88, 44, 10, 5, 46, .5); L = h.lienzo(); H > 6 and (L.p(INK, E(0, 0, 11, 6), tono=0, linea=False), resorte(L, (0, 0), (x, -H), 7.4, 5), cara_bufon(L, recto(x, -H - 13, .22 * sin(k * 15), .8), .8, .4 + .6 * a * b, k * 2, True)); h.lienzo(L.contorno()); return h
def mano_trapo(L, q, e, cierra=0., R=ARPILLERA):
    """Mano de trapo que sale hacia arriba: unos 74 px del puño a las puntas con e = 1. cierra: de 0, abierta, a 1, en puño."""
    g = lambda r: r * e; L.p(R, [C(q(0, 34), q(0, 4), g(10.5), g(9.5))], R=g(10), luz=.0, tex=.1); puntada(L, q(-10, 9), q(10, 9), 5, g(5), max(1, g(1.2)))
    for j, x in enumerate((-11, -3.8, 3.8, 11)):
        b = V(x * .92, -18 + abs(x) * .22); m = b + V(x * .26 * (1 - cierra), -11 + .2 * abs(x)); p = lerp(m + V(x * .2, -12 + .3 * abs(x)), b + V(-x * .12, 3.4), cierra)
        L.p(R, [C(q(*b), q(*m), g(4.9), g(4.6)), C(q(*m), q(*p), g(4.6), g(4.3))], R=g(5), luz=.05)
    L.p(R, B(q(-15, -6), q(-15.6, -18), q(-6, -21.6), q(6, -21.6), q(15.6, -18), q(15, -6), q(9, 4), q(-9, 4)), R=g(9), luz=.05, tex=.1) if cierra < .5 else None
    boton(L, q, 0, -9, 6.4 if cierra < .5 else .1, GRANA, HILO)
    if cierra >= .5: L.p(R, B(q(-14, -7), q(-9, -10), q(9, -10), q(14, -7), q(9, 4), q(-9, 4)), R=g(7), luz=.02, tex=.1)
    a, b = V(14, -7), lerp(V(25, -18), V(4, -12), cierra); L.p(R, [C(q(*a), q(*lerp(a, V(21, -10), .9)), g(4.9), g(4.7)), C(q(*lerp(a, V(21, -10), .9)), q(*b), g(4.7), g(4.3))], R=g(5), luz=.06)
    aguja(L, q(-24, 14), q(-7, 20), g(1.2), LILA, g(3.6)); aguja(L, q(23, 24), q(6, 26), g(1.2), BRONCE, g(3.6))
def sale_muneco(k, r=36):
    """La costura revienta y sale una mano de trapo que se cierra."""
    h = Hoja(50, 10, 34); a = min(1, k / .22); b = 1 if k < .7 else max(0, 1 - (k - .7) / .28); c = min(1, max(0, (k - .34) / .2)); sube = a * b; L = h.lienzo(); L.p(ARPILLERA, B(*[pol(r * (.92 + .07 * (i % 2)) * min(1, .6 + 1.4 * a), TAU * i / 12) * V(1, .62) for i in range(12)], n=3), R=6, tex=.16, luz=-.08); z = .3 + .7 * sube; L.p(INK, B(*[pol(r * (.72 if i % 2 else .5) * z, TAU * i / 14) * V(1, .56) for i in range(14)], n=3), tono=0); L.p(HILO, E(0, 0, r * .4 * z, r * .2 * z), tono=1, linea=False, brilla=True); h.lienzo(L.contorno())
    for i in range(7): u = TAU * i / 7 + .3; o = pol(r * .7, u) * V(1, .6); hebra(h, [o + pol(j * 3.4, u + .5 * sin(j * .9 + k * 9 + i)) * V(1, .9) + V(0, -j * j * .5 * sube) for j in range(5)], 1., k)
    d = Hoja(50, 10, 34); L = d.lienzo(); mano_trapo(L, recto(3 * sin(k * 20) * (1 - c), lerp(62, -32, sube), .12 * sin(k * 11), 1.02), 1.02, c); d.lienzo(L.contorno()); yy, xx = np.mgrid[0:d.h, 0:d.w]; X, Y = xx + .5 - d.ox, yy + .5 - d.oy; m = (Y > 0) & ((X / (r * .62)) ** 2 + (Y / (r * .34)) ** 2 > 1) | (Y > r * .34); d.im[m] = 0; d.em[m] = 0; pega(h, d); L = h.lienzo(); z > .5 and L.p(ARPILLERA, [P(pol(r * .5 * z, u - .2) * V(1, .6), pol(r * .74 * z, u) * V(1, .5) + V(0, -6 * sube), pol(r * .5 * z, u + .2) * V(1, .6)) for u in (.5, 1.2, 1.9, 2.6)], R=3, luz=.08); h.lienzo(L.contorno()); animas(h, k, r, 5, 3, y0=-4, alto=44); return h
def zarpa(L, q, e, saca=1., dorso=False, R=PELO):
    """Pata gigante que sale hacia arriba, con la palma hacia el que juega: unos 76 px con e = 1. saca: cuánto asoman las uñas."""
    g = lambda r: r * e; L.p(R, C(q(0, 36), q(0, 0), g(11), g(10)), R=g(11), luz=.03); [L.p(RAYA, P(q(l * 11.6, y - 2.4), q(l * 11.6, y + 2.4), q(l * 1.5, y + 1)), tono=2, linea=False, dentro=R) for l in (-1, 1) for y in (12, 20, 28)]
    for x, y, a in ((-14, -18, -2.05), (-5, -24.6, -1.72), (5, -24.6, -1.42), (14, -18, -1.09)): saca > .1 and L.p(COLMI, B(q(*(V(x, y) + pol(3, a) + pol(3, a - pi / 2))), q(*(V(x, y) + pol(9, a) + pol(2.4, a - pi / 2))), q(*(V(x, y) + pol(5 + 12 * saca, a + .12))), q(*(V(x, y) + pol(9, a) + pol(2, a + pi / 2))), q(*(V(x, y) + pol(3, a) + pol(3, a + pi / 2))), n=3), R=g(3), luz=.08)
    L.p(R, E(*q(0, -8), g(17), g(14)), R=g(13), luz=.04); [L.p(R, E(*q(x, y), g(6.4), g(6.8)), R=g(6), luz=.07) for x, y in ((-14, -17), (-5, -23), (5, -23), (14, -17))]
    if not dorso: L.p(RAYA, B(q(-8.6, -2), q(-7, -9), q(0, -13), q(7, -9), q(8.6, -2), q(3.6, .4), q(0, -1), q(-3.6, .4), n=4), tono=3, linea=False, brilla=True); [L.p(RAYA, E(*q(x, y), g(2.9), g(3.5)), tono=3, linea=False, brilla=True) for x, y in ((-13, -17.4), (-4.8, -23), (4.8, -23), (13, -17.4))]
def sale_gato(k, r=36):
    """Una pata enorme sale de la sombra y da un zarpazo."""
    h = Hoja(50, 10, 34); a = min(1, k / .2); b = 1 if k < .68 else max(0, 1 - (k - .68) / .3); c = min(1, max(0, (k - .26) / .14)); charco(h, r * (.55 + .45 * b) * min(1, .6 + 1.4 * a), k * 2, (0, 0), 13, .6, 10); d = Hoja(50, 10, 34); L = d.lienzo(); an = lerp(-.3, .42, c); zarpa(L, recto(lerp(-5, 9, c), lerp(50, -36, a * b) + 9 * c, an, 1.02), 1.02, a); d.lienzo(L.contorno()); yy, xx = np.mgrid[0:d.h, 0:d.w]; X, Y = xx + .5 - d.ox, yy + .5 - d.oy; m = (Y > 2) & ((X / (r * .74)) ** 2 + ((Y - 2) / (r * .42)) ** 2 > 1); d.im[m] = 0; d.em[m] = 0; pega(h, d); w = lambda f: sin(TAU * (k * 2 + f)); z = .55 + .45 * b
    bruma(h, [(r * .7 * z * cos(u), 3 + r * .38 * z * sin(u), -pi / 2 + .5 * cos(u) + .25 * w(i / 5), 11 * z, 6 * z) for i in range(5) for u in (pi * (i + .5) / 5,)]); .28 < k < .95 and zarpazo(h, (k - .28) / .66, 38, .5, 4, (2, -30)); return h
def traga_naipe(k, r=34):
    """Dos naipes aplauden sobre el enemigo y queda uno solo, que se da vuelta y muestra al bufón."""
    h = Hoja(r + 16, 22); c = min(1, k / .3) ** 1.6; k > .42 and caida_palos(h, (k - .42) / .56, 46, 9, 2, 20); L = h.lienzo()
    if k < .3: [naipe(L, recto(l * lerp(31, 5, c), 0, l * lerp(.46, .06, c), 2.3), 2.3, 'x') for l in (-1, 1)]
    else: f = (k - .3) / .68; z = 2.4 * (1 + .14 * max(0, 1 - f * 5)) * (1 - .7 * max(0, f - .55) / .45); k < .46 and destello_hielo(L, r * 1.5 * (1 - (k - .3) * 3), 8, .2, BRONCE); co = cos(min(1, max(0, f - .08) / .3) * pi); naipe(L, giro(recto(0, -12 * max(0, f - .5) * 2, 2.4 * max(0, f - .55), z), abs(co)), z, 'x' if co > 0 else 'j')
    h.lienzo(L.contorno()); return h
def traga_muneco(k, r=34):
    """El hilo lo envuelve, lo deja hecho un muñeco y se descose."""
    h = Hoja(r + 10, 20); e = 1.02; c = min(1, k / .3)
    if k < .34: m = 46; z = lerp(1.15, .5, c); [hebra(h, [V(r * z * cos(u) * (1 - .25 * abs(j / m - .5)), lerp(-30, 30, j / m) * lerp(.7, 1, c) + r * .26 * z * sin(u)) for j in range(s0, s1) for u in (TAU * 4.2 * j / m + k * 9,)], 1.5, k) for s0, s1 in ((0, int(m * min(1, .5 + c)) + 1),)]
    k > .55 and animas(h, (k - .55) / .43, 26, 7, 5, y0=12, alto=36)
    if k > .2:
        f = (k - .2) / .86; d = Hoja(r + 10, 20); L = d.lienzo(); y = 12 - 15 * abs(sin(pi * min(1, f * 1.5))) * (1 - f); k < .4 and destello_hielo(L, r * 1.3 * (1 - (k - .2) * 3.4), 8, .2, HILO); muneco(L, recto(0, y, .5 * max(0, f - .4) * 1.4, e), e, (2.3 + .5 * sin(f * 12), .8 + .5 * sin(f * 12)), (1.95, 1.15), 0, 1, k, cruz=True); f > .36 and [aguja(L, (x0, y0 + y - 12), (x1, y1 + y - 12), 1.5, R, 4) for x0, y0, x1, y1, R in ((31, -26, 8, -8, GRANA), (-32, -4, -7, 2, LILA))]; d.lienzo(L.contorno()); deshace(d, max(0, f - .6) * 2.5, lambda X, Y: .5 - Y / 90); pega(h, d)
    return h
def fauces_gato(L, q, e, ab, R=PELO):
    """Cabeza de gato con la boca abierta de par en par. ab: de 0, cerrada, a 1."""
    for l in (-1, 1): A, K, D = V(21 * l, -6), V(25 * l, -32), V(4 * l, -17); L.p(R, P(q(*A), q(*K), q(*D)), R=5 * e, luz=.05 * l); L.p(RAYA, P(q(*lerp(A, D, .24)), q(*lerp(K, (A + D) / 2, .26)), q(*lerp(A, D, .74))), linea=False, tono=2)
    b = 24 * ab; L.p(R, B(q(0, -18.4), q(12, -17), q(21, -8), q(24, 3), q(23 - 2 * ab, 12 + b * .6), q(11, 20 + b), q(0, 22 + b * 1.06), q(-11, 20 + b), q(-23 + 2 * ab, 12 + b * .6), q(-24, 3), q(-21, -8), q(-12, -17)), R=14 * e, luz=.06); L.p(RAYA, [P(q(x - 1.8, -18.6 + abs(x) * .2), q(x + 1.8, -18.6 + abs(x) * .2), q(x * .8, -9.4)) for x in (-6, 0, 6)], tono=2, linea=False)
    L.p(INK, B(q(-19, 1), q(-9, 5), q(0, 6), q(9, 5), q(19, 1), q(18, 12 + b * .6), q(9, 17 + b), q(0, 18 + b), q(-9, 17 + b), q(-18, 12 + b * .6)), tono=0, linea=False); ab > .2 and L.p(RAYA, B(q(-8, 16 + b), q(-6, 10 + b * .7), q(0, 12 + b * .6), q(6, 10 + b * .7), q(8, 16 + b), n=4), tono=3, linea=False)
    for i in range(6): x = (i - 2.5) * 5.8; g = 6.5 + 4.5 * (i in (1, 4)) + 2 * ab; y0, y1 = 4.6 - abs(x) * .16, 17.4 + b - abs(x) * .28 - (abs(x) / 15) ** 4 * b * .3; L.p(COLMI, P(q(x - 2.9, y0), q(x + 2.9, y0), q(x, y0 + g)), tono=3, linea=False, brilla=True); L.p(COLMI, P(q(x * .86 - 2.6, y1), q(x * .86 + 2.6, y1), q(x * .86, y1 - g * .8)), tono=3, linea=False, brilla=True)
    ojos_gato(L, q, e, .9); L.p(RAYA, P(q(-2.5, 1.6), q(2.5, 1.6), q(0, 4.6)), tono=3, linea=False)
def traga_gato(k, r=34):
    """El gato lo muerde, se relame y se va: la sonrisa es lo último que queda."""
    h = Hoja(r + 10, 20); e = 1.24; u = max(0, (k - .58) / .4); d = Hoja(r + 10, 20); L = d.lienzo(); q = recto(0, -2, 0, e)
    if k < .3: fauces_gato(L, recto(0, -14 * (1 - k / .3), 0, e), e, max(0, 1 - (k / .3) ** 2.2))
    else: z = 1 + .1 * sin((k - .3) * 22) * (1 - u); q = lambda a, b: V(a * e * z, -2 + b * e / z); cara_gato(L, q, e, .8, 0 if k < .55 else 1)
    d.lienzo(L.contorno()); deshace(d, 1.25 * u, lambda X, Y: .5 + Y / 80); pega(h, d)
    if u > 0: L = h.lienzo(); z = 1 - .35 * max(0, u - .5); q2 = lambda a, b: V(a * e * z, -2 + b * e * z); u < .9 and ojos_gato(L, q2, e, .9 if u < .6 else .5); risa(L, q2, e, .9); h.lienzo(L.contorno())
    .26 < k < .62 and chispas_(h, [(*(pol(30 + 30 * (k - .26), TAU * i / 8 + .3)), 3 if i % 2 else 2) for i in range(8)], RAYA); return h


# ─── Maldición: el golpe por nivel, el contagio del 3 y el segundo corte del 6, con su aviso ───
AREA = {1: 60, 2: 60, 3: 80}  # radio del poder en los niveles 1, 3 y 6
def golpe_naipe(k, nv):
    """El as de picas sale del piso dando vueltas; en el nivel 3 son tres cartas y en el 6, el bufón con toda la mano."""
    r = AREA[nv]; h = Hoja(r, 30, {1: 16, 2: 18, 3: 30}[nv]); a = min(1, k / .24); u = max(0, (k - .66) / .32); b = 1 - u; ovalo(h, r * (.45 + .55 * a) * (1 - .7 * u), GRANA, k * 2, .5, n=14, alfa=int(150 - 60 * u)); L = h.lienzo(); k < .3 and destello_hielo(L, r * (1.3 - 3 * k), 10, .2, BRONCE, .5)
    [palo(L, suelo_(0, 1.3 * b + .1, .8, pol(r * .8, g) * V(1, .5)), 'pctd'[i], 3, True, False, (LILA, GRANA)[i % 2]) for i in range(4) for g in (TAU * i / 4 + .6 + 1.6 * k,)]; h.lienzo(L.contorno()); caida_palos(h, k, r * 1.05, 6 + 3 * nv, 4, 30 + 10 * nv, .55); d = Hoja(r, 30, {1: 16, 2: 18, 3: 30}[nv]); L = d.lienzo(); y = lerp(34, -24, 1 - (1 - a) ** 2) + 2.5 * sin(k * 14)
    if nv == 1: naipe(L, giro(recto(0, y, .06 * sin(k * 12), 2.15), 1 if k > .44 else cos(k / .44 * 1.5 * TAU)), 2.15, 'x' if k < .44 and cos(k / .44 * 1.5 * TAU) < 0 else 'p')
    elif nv == 2: [naipe(L, recto(*(V(0, y + 30) + pol(36 * ab_ + 8, -pi / 2 + x * .62 * ab_)), x * .62 * ab_, 1.95), 1.95, c) for ab_ in (min(1, max(.05, (k - .1) / .2)),) for x, c in ((-1, 'c'), (1, 'p'), (0, 'j' if k > .2 else 'x'))]
    else:
        ab_ = min(1, max(.05, (k - .06) / .2)); [naipe(L, recto(*(V(0, y + 16) + pol(50 * ab_ + 6, -pi / 2 + x * .5 * ab_)), x * .5 * ab_, 1.9), 1.9, c) for x, c in ((-2, 'p'), (2, 'c'), (-1, 'd'), (1, 't'), (0, 'x'))]; z = 1.; q = recto(0, y + 1, 0, z); w = sin(k * 22); bufon(L, q, z, [V(-31, -30 - 4 * w), V(31, -30 + 4 * w)], ((-8, 31), (8, 31)), .5 + .5 * a, k * 2)
    d.lienzo(L.contorno()); yy, xx = np.mgrid[0:d.h, 0:d.w]; X, Y = xx + .5 - d.ox, yy + .5 - d.oy; m = (Y > 4) & ((X / (r * .7)) ** 2 + ((Y - 4) / (r * .3)) ** 2 > 1) | (Y > r * .34); d.im[m] = 0; d.em[m] = 0; deshace(d, 1.15 * u, lambda X, Y: .5 + (Y + 24) / 110); pega(h, d); return h
def tela(h, r, n, paso_, giro_, R=HILO, ap=.5, fza=1.):
    """Hilo tendido entre alfileres clavados en el piso: una estrella de n puntas."""
    p = [pol(r, TAU * i / n + giro_) * V(1, ap) for i in range(n)]; L = h.lienzo(); [L.p(R, C(p[i], lerp(p[i], p[(i + paso_) % n], fza), 1), tono=2, brilla=True) for i in range(n)]; h.lienzo(L.contorno()); return p
def golpe_muneco(k, nv):
    """Un muñeco con tu enemigo adentro: le llueven los alfileres. En el nivel 6 es una marioneta."""
    r = AREA[nv]; dy = {1: 16, 2: 18, 3: 34}[nv]; h = Hoja(r, 30, dy); a = min(1, k / .2); u = max(0, (k - .68) / .3); b = 1 - u; ovalo(h, r * (.5 + .5 * a) * (1 - .7 * max(0, u - .4)), HILO, k * 2, .5, alfa=int(125 - 50 * u)); n = {1: 4, 2: 5, 3: 7}[nv]; p = tela(h, r * .9 * (1 - .7 * max(0, u - .4)), n, 2 if nv > 1 else 1, -.3, fza=min(1, k * 5) * b if b > .05 else .05); e = {1: 1.12, 2: 1.2, 3: 1.34}[nv]; cl = min(1, max(0, (k - .2) / .14)); tem = sin(k * 60) * 2.4 * (cl >= 1) * b
    def clava(ps):  # alfileres del piso, los de atrás primero
        L = h.lienzo(); [aguja(L, o + V(o[0] * .16, -15 * (.4 + .6 * a)), o + V(0, 1), 1.3, (GRANA, LILA, BRONCE)[i % 3], 3.6) for i, o in ps]; h.lienzo(L.contorno())
    clava([(i, o) for i, o in enumerate(p) if o[1] < 0]); animas(h, k, r * .8, 5 + 2 * nv, 6, y0=0, alto=30 + 10 * nv); d = Hoja(r, 30, dy); y = lerp(30, {1: -20, 2: -22, 3: -22}[nv], 1 - (1 - a) ** 2)
    if nv < 3: L = d.lienzo(); muneco(L, recto(tem, y, .03 * tem, e), e, (2.9 + .5 * cl, .25 - .5 * cl), (1.95, 1.2), 0, nv, k, cruz=cl >= 1, clavos=False); d.lienzo(L.contorno())
    else: marioneta(d, tem, y, e, .24 * sin(k * 16), (3.5 + .3 * sin(k * 18), -.36 + .3 * sin(k * 18)), (1.9 + .3 * sin(k * 18), 1.25 + .3 * sin(k * 18)), .6 + .4 * abs(sin(k * 14)), 3, k, 38, 1 if u <= 0 else max(0, 1 - 2 * u), u * .8)
    L = d.lienzo()
    for i, (x0, y0, g) in enumerate(((-13, -28, pi + .5), (9, 0, -.16), (-10, 3, pi - .12), (13, -30, -.62), (-1, -35, -pi / 2 - .12), (16, -20, .14), (-16, -19, pi - .2))[:{1: 3, 2: 5, 3: 7}[nv]]):  # los que le clavan
        f = min(1, max(0, (k - .2 - .03 * i) / .12)); c = V(tem + x0 * e, y + y0 * e); f > 0 and aguja(L, c + pol(lerp(74, 23, f), g), c + pol(lerp(50, -2, f), g), 1.5, (GRANA, LILA, BRONCE, HILO)[i % 4], 4.2)
    d.lienzo(L.contorno()); yy, xx = np.mgrid[0:d.h, 0:d.w]; Y = yy + .5 - d.oy; m_ = (Y > 8 + 40 * a) & (k < .2); d.im[m_] = 0; d.em[m_] = 0; deshace(d, 1.15 * u, lambda X, Y: .5 - (Y + 20) / 130); pega(h, d); clava([(i, o) for i, o in enumerate(p) if o[1] >= 0]) if b > .1 else None; return h
def gato_arqueado(L, q, e, t, a=1.):
    """Gato de Halloween: lomo arqueado, cola en alto y los pelos de punta. Unos 84 px de alto con e = 1, con las patas en v = 0."""
    OSC = [PELO[0], PELO[0], PELO[1], PELO[2], PELO[3]]; w = lambda f: sin(TAU * (t + f)); g = lambda r: r * e; lo = curva((-20, -21), (0, -56), (19, -26), 13)
    co = [V(*v) for v in curva((-23, -24), (-44 + 3 * w(0), -44), (-26 + 5 * w(.1), -78), 11)]; [L.p(PELO, P(q(*(co[i] + V(-3, 0))), q(*(co[i] + rot((0, -11 if s_ > 0 else 11), math.atan2(*(co[i + 1] - co[i])[::-1])) + V(0, -4))), q(*(co[i] + V(3, -3)))), R=g(4), luz=.02) for i in range(2, 9) for s_ in (-1, 1)]; cola_gato(L, [q(*v) for v in co], g(5.2))
    for x0, x1 in ((-15, -11), (14, 10)): L.p(OSC, [C(q(x0, -19), q(x1, -3), g(4.4), g(3.4)), E(*q(x1 + 1.6, -1.6), g(4.4), g(2.8))], R=g(4), luz=.02)
    for i in range(1, 12): d = V(*lo[min(12, i + 1)]) - V(*lo[i - 1]); n = V(d[1], -d[0]) / max(np.hypot(*d), 1e-6); b = V(*lo[i]); L.p(PELO, P(q(*(b - rot(n, pi / 2) * 4 + n * 5)), q(*(b + n * (17 + 2.4 * (i % 2)) + V(-2, 0))), q(*(b + rot(n, pi / 2) * 4 + n * 5))), R=g(4), luz=.04, linea=i % 2 == 0)
    L.p(PELO, [C(q(*lo[i]), q(*lo[i + 1]), g(8.6 + 1.4 * abs(i - 6) / 6), g(8.6 + 1.4 * abs(i - 5) / 6)) for i in range(12)], R=g(9), luz=.04)
    for i in (2, 4, 6, 8, 10): d = V(*lo[i + 1]) - V(*lo[i - 1]); n = V(d[1], -d[0]) / max(np.hypot(*d), 1e-6); b = V(*lo[i]); s_ = rot(n, pi / 2); L.p(RAYA, P(q(*(b + n * 9.6 - s_ * 2)), q(*(b + n * 9.6 + s_ * 2)), q(*(b - n * 3))), tono=2, linea=False, dentro=PELO)
    for x0, x1 in ((-21, -24), (20, 23)): L.p(PELO, [C(q(x0, -21), q(x1, -3), g(5), g(3.8)), E(*q(x1 + 1.8, -1.4), g(5), g(3.1))], R=g(4.4), luz=.05); [L.p(COLMI, E(*q(x1 + 1.8 + j * 2.8, .8), g(1.1), g(1.4)), tono=3, linea=False, corte=.4) for j in (-1, 0, 1)]
    cara_gato(L, lambda u, v: q(30 + u * .84, -38 + v * .84), e * .84, a)
def golpe_gato(k, nv):
    """La sonrisa sale de la sombra; en el nivel 3 es la cabeza y en el 6, el gato entero, con los pelos de punta. Lo último en irse es la sonrisa."""
    r = AREA[nv]; dy = {1: 14, 2: 20, 3: 36}[nv]; h = Hoja(r, 30, dy); a = min(1, k / .24); u = max(0, (k - .6) / .38); w = lambda f: sin(TAU * (k * 2 + f)); ov = Hoja(r, 30, dy); ovalo(ov, r * (.5 + .5 * a) * (1 - .7 * max(0, u - .4)), RAYA, k, .5, tono=(0, 0), alfa=int(165 - 60 * u)); h.im = ov.im.copy(); h.em = ov.em.copy(); m = 13; E_ = .5 + .5 * a
    hu = lambda s_: [(r * .82 * E_ * cos(g), r * .41 * E_ * sin(g), -pi / 2 + .6 * cos(g) + .3 * w(i / 5), (15 + 9 * nv * (.5 + al(i, 2))) * (1 if s_ < 0 else .42) * sin(pi * min(1, .2 + .9 * k)) * (1 - .6 * k), (7 + nv) * (1 if s_ < 0 else .55)) for i in range(m if s_ < 0 else 17) for g in (TAU * i / (m if s_ < 0 else 17),) if sin(g) * s_ > 0]; bruma(h, hu(-1)); e = {1: 1.62, 2: 1.66, 3: 1.24}[nv]; y = {1: -22, 2: -30, 3: -38}[nv]; d = Hoja(r, 30, dy); al_ = lerp(52, 0, 1 - (1 - a) ** 2); bo = 2.4 * sin(k * 20)
    L = d.lienzo()
    if nv < 3:
        q = recto(0, y + al_ + bo, .05 * sin(k * 13), e)
        if nv < 2: bruma(d, [(34 * cos(g), y + al_ + 9 + 21 * sin(g), g + .4 * w(i / 9), 17 * (1 + .2 * w(al(i, 3))) * (1 - u), 15 * (1 - .8 * u)) for i in range(10) for g in (TAU * i / 10,)])
        else: cara_gato(L, q, e, .9 + .2 * sin(k * 20))
        Q, EE = q, e
    else: q = recto(-8, 6 + al_ + .5 * bo, 0, e); gato_arqueado(L, q, e, k * 1.5); Q, EE = (lambda u_, v: q(30 + u_ * .84, -38 + v * .84)), e * .84
    d.lienzo(L.contorno()); deshace(d, 1.15 * min(1, u * 1.5), lambda X, Y: .5 - (Y + 30) / 150); L = d.lienzo(); k < .97 and ojos_gato(L, Q, EE, 1 if u < .7 else .45); risa(L, Q, EE, .9 + .2 * sin(k * 20)); d.lienzo(L.contorno()); yy, xx = np.mgrid[0:d.h, 0:d.w]; X, Y = xx + .5 - d.ox, yy + .5 - d.oy; m_ = (Y > 6) & ((X / (r * .8)) ** 2 + ((Y - 6) / (r * .34)) ** 2 > 1); d.im[m_] = 0; d.em[m_] = 0; pega(h, d); bruma(h, hu(1)); return h
def cinta_naipe(t, w=56, alto=40):
    """Naipes tendidos en hilera, de un enemigo al otro. Empalma con el tramo siguiente."""
    h = tira(w, alto); L = h.lienzo(); [L.p(GRANA, C((-w / 2 - 2, s_ * 6), (w / 2 + 2, s_ * 6), 1.3), tono=2, brilla=True) for s_ in (-1, 1)]; [naipe(L, recto(-w / 2 + 14 * i, 2.6 * sin(TAU * (i / 4 - t)), .3, .84), .84, 'pctd'[i % 4]) for i in range(-1, 6)]; h.lienzo(L.contorno()); return h
def cinta_muneco(t, w=56, alto=40):
    """Hilo encantado con botones."""
    h = tira(w, alto); f = lambda x, s_: V(x, s_ * 4.6 * sin(TAU * x / w - TAU * t)); [hebra(h, [f(x, s_) for x in range(-w // 2 - 2, w // 2 + 4, 2)], 1.3, t) for s_ in (-1, 1)]; L = h.lienzo()
    for i in range(-1, 3): x = -w / 2 + 28 * i + 7; boton(L, recto(x, 0, .35 * sin(TAU * (t + i / 2)), 1), 0, 0, 7.4, (GRANA, BRONCE)[i % 2], HILO)
    h.lienzo(L.contorno()); return h
def huella(L, q, R=RAYA, tono=2, brilla=True): L.p(R, [red(q, *v) for v in ((-2.6, 0, 3.6, 4.2), (-1.4, -2.8, 2.6), (-1.4, 2.8, 2.6), (4.2, -1.9, 1.7), (4.2, 1.9, 1.7), (1.9, -5.2, 1.6), (1.9, 5.2, 1.6))], tono=tono, brilla=brilla)
def cinta_gato(t, w=56, alto=40):
    """Huellas que cruzan de un enemigo al otro."""
    h = tira(w, alto); L = h.lienzo()
    for i in range(-1, 5): p_ = (i % 4 - int(t * 4 + .01)) % 4; huella(L, recto(-w / 2 + 14 * i + 7, 6 * (1 if i % 2 else -1), .12 * (1 if i % 2 else -1), 1.16), tono=(4, 3, 2, 2)[p_])
    h.lienzo(L.contorno()); return h
CORTE = 100  # radio del segundo corte en el nivel 6
def arco_corte(h, r, a, l, g, R, tonos=(1, 2, 3, 4), n=22):
    """Estela de un corte que gira: ancha adelante y fina atrás."""
    L = h.lienzo()
    for tn, z0, z1 in zip(tonos, (1., .86, .6, .26), (0, .1, .3, .12)): f = lambda j, z: pol(r - g * z * sin(pi * min(1, .16 + j / n * .9)) * (1 - j / n) ** .5, a - l * j / n); L.p(R, P(*[f(j, z1 * .3) for j in range(n + 1)], *[f(j, z0) for j in range(n, -1, -1)]), linea=tn == tonos[0], tono=tn, brilla=True, alfa=230 if tn == tonos[0] else 255)
    h.lienzo(L)
def corte_naipe(k, r=CORTE):
    """Una mano de cartas barre el círculo como una hoja."""
    h = Hoja(r, 22); a = -2.5 + 5.6 * min(1, k * 1.2) ** .8; u = max(0, (k - .7) / .28); arco_corte(h, r * 1.04, a, min(3.6, .3 + 4.8 * k), 44, GRANA); arco_corte(h, r * .74, a, min(3.1, .2 + 4.2 * k), 20, LILA); d = Hoja(r, 22); L = d.lienzo(); [naipe(L, recto(*pol(r * .74, a - .27 * i), a - .27 * i + pi / 2 + .3, 2.2 - .16 * i), 2.2 - .16 * i, 'jcpdt'[i]) for i in range(4, -1, -1)]; d.lienzo(L.contorno()); deshace(d, 1.1 * u); pega(h, d); deshace(h, u * .7, sem=3)
    chispas_(h, [(*pol(r * (.5 + .5 * al(i, 1)), a - 2.2 * al(i, 2)), 3 if i % 3 else 2) for i in range(14)]); return h
def corte_muneco(k, r=CORTE):
    """Una tijera gigante se cierra sobre el círculo."""
    h = Hoja(r, 40); c = min(1, k / .3) ** 1.7; u = max(0, (k - .66) / .32); g = -.62; ab = lerp(2.1, -.02, c) + .3 * max(0, k - .4)
    if k > .26: L = h.lienzo(); z = 1 - .85 * min(1, (k - .26) / .6); m = V(cos(g), sin(g)); n_ = V(-m[1], m[0]); [L.p(HILO, P(m * r * 1.15, n_ * 9 * z * f, -m * r * 1.15, -n_ * 9 * z * f), linea=f == 1, tono=tn, brilla=True) for f, tn in ((1, 1), (.7, 3), (.36, 4))]; h.lienzo(L.contorno())
    d = Hoja(r, 40); L = d.lienzo(); tijera(L, recto(*(V(cos(g), sin(g)) * lerp(-58, -26, c)), g, 1.92), 1.92, ab); d.lienzo(L.contorno()); deshace(d, 1.1 * u, lambda X, Y: .5 - (X * cos(g) + Y * sin(g)) / (r * 2.6)); pega(h, d)
    if k > .26:
        L = h.lienzo(); q_ = (k - .26) / .72
        for i in range(12): a = TAU * (i + al(i, 1)) / 12; o = pol(r * (.25 + .75 * q_ ** .6) * (.6 + .4 * al(i, 2)), a); hi = o + pol(9 * (1 - q_) + 2, a + 1.2 * (al(i, 3) - .5) * 4 * q_); L.p(HILO, C(o, hi, 1.3), tono=2 + i % 2, brilla=True)
        h.lienzo(L.contorno())
    return h
def corte_gato(k, r=CORTE):
    """Un zarpazo enorme que cruza el círculo."""
    h = Hoja(r, 44); g = .62; f = min(1, k * 2.6); zarpazo(h, k, r * 1.02, g, 4, (0, 0), RAYA, 2.1, 1.25)
    if k < .5: d = Hoja(r, 44); L = d.lienzo(); q = recto(*rot((r * .16 * sin(pi * f), lerp(-.72, .95, f) * r), g), g + pi - .35, 1.5); zarpa(L, q, 1.5); d.lienzo(L.contorno()); deshace(d, max(0, k - .26) * 3.4, lambda X, Y: .5 + (X * sin(g) - Y * cos(g)) / (2.4 * r)); pega(h, d)
    chispas_(h, [(*rot(((al(i, 1) - .5) * 1.5 * r, (min(1, al(i, 2) * f * 1.1) - .5) * 1.9 * r), g), 3 if i % 2 else 2) for i in range(16)], RAYA); return h
def aro_piso(L, r, R, g=1.2, ap=.62, tono=2, n=0, t=0., lleno=.5):
    """Línea en óvalo; con n, cortada en n rayas que avanzan."""
    f = lambda a: pol(r, a) * V(1, ap); m = n or 1; [L.p(R, [C(f(a + l * j / k_), f(a + l * (j + 1) / k_), g) for j in range(k_)], tono=tono, brilla=True) for i in range(m) for a, l, k_ in ((TAU * (i + t) / m, TAU / m * (lleno if n else 1), 4 if n else 60),)]
def aviso_naipe(t, r=CORTE):
    h = Hoja(r, 12); L = h.lienzo(); aro_piso(L, r - 2, GRANA, 1.4); aro_piso(L, r * .8, BRONCE, 1.1, n=16, t=t); [palo(L, suelo_(0, 1.9, .74, pol(r * .9, a) * V(1, .62)), 'pctd'[i % 4], 3, True, True, (LILA, GRANA)[i % 2]) for i in range(8) for a in (TAU * (i + 2 * t) / 8,)]; h.lienzo(L.contorno()); return h
def aviso_muneco(t, r=CORTE):
    """Línea de puntos para cortar, con su tijerita."""
    h = Hoja(r, 14); L = h.lienzo(); aro_piso(L, r - 3, HILO, 1.7, n=22, lleno=.55); aro_piso(L, r * .76, HILO, 1., tono=1); h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(2): a = TAU * (t / 2 + i / 2); f = lambda x: pol(r - 3, x) * V(1, .62); d = f(a + .05) - f(a); tijera(L, recto(*f(a), math.atan2(d[1], d[0]), .36), .36, .9 + .6 * sin(TAU * t * 2))
    h.lienzo(L.contorno()); return h
def aviso_gato(t, r=CORTE):
    """Huellas que dan vueltas."""
    h = Hoja(r, 12); L = h.lienzo(); aro_piso(L, r - 2, RAYA, 1.3); aro_piso(L, r * .74, RAYA, 1., tono=1); n = 12
    for i in range(n): a = TAU * (i + 2 * t) / n; d = V(-sin(a), cos(a)) * V(1, .62); an = math.atan2(d[1], d[0]); o = pol(r * (.87 + (.05 if i % 2 else -.05)), a) * V(1, .62); huella(L, lambda u, v, o=o, a=a: o + rot((u * 1.3, v * 1.3), a + pi / 2) * V(1, .7), tono=3 if i % 2 else 2)
    h.lienzo(L.contorno()); return h


# ─── Láminas ───
for asp, vuela, doble, me in (('naipes', vuela_naipe, doble_bufon, {}), ('munecos', vuela_muneco, doble_muneco, {}), ('gato', vuela_gato, doble_gato, dict(mira=.35))):
    f = f'dagas_sombra-{asp}'
    for nv, s in NV.items(): anota(f + s, ya(vuela, nv), 8, 14, lum=.16, **(me if nv < 3 else {}))
    anota(f + '_doble', ya(doble), 8, 15, True)
for nv, s in NV.items():
    anota('abismo-naipes' + s, ya(ruleta, nv), 4, 8, forma='aro', r=CAMPO[nv], gira=.3, **(dict(encima='abismo-naipes_bufones', cuantos=6) if nv > 2 else {}))
    anota('abismo-munecos' + s, ya(ronda_muneco, nv), 8, 9, forma='pie', paso={1: 34, 2: 42, 3: 52}[nv]); anota('abismo-gato' + s, ya(ronda_gato, nv), 8, 8, forma='pie', paso={1: 40, 2: 46, 3: 52}[nv])
anota('abismo-naipes_bufones', ya(ronda_bufon), 8, 9, forma='pie')
for asp, marca, sale, traga in (('naipes', marca_naipe, sale_naipe, traga_naipe), ('munecos', marca_muneco, sale_muneco, traga_muneco), ('gato', marca_gato, sale_gato, traga_gato)):
    f = f'abismo-{asp}'; anota(f + '_tentaculos', ya(marca), 6, 12, r=36); anota(f + '_tentaculos_golpe', ya(sale), 8, 18, True, r=36); anota(f + '_devora', ya(traga), 7, 17, True, r=34)
for asp, golpe, cinta, corte, aviso in (('naipes', golpe_naipe, cinta_naipe, corte_naipe, aviso_naipe), ('munecos', golpe_muneco, cinta_muneco, corte_muneco, aviso_muneco), ('gato', golpe_gato, cinta_gato, corte_gato, aviso_gato)):
    f = f'maldicion-{asp}'
    for nv, s in NV.items(): anota(f'{f}{s}_golpe', ya(golpe, nv), 9 if nv > 2 else 8, 12, True, onda=1)
    anota(f + '_contagia', ya(cinta), 4, 14, tramo=1); anota(f + '_guadana', ya(corte), 8, 20, True, r=CORTE); anota(f + '_guadana_marca', ya(aviso), 6, 12, r=CORTE)
