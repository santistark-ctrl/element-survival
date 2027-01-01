"""Aspectos del Fragmento de hielo, la Nova helada y los Carámbanos: Aurora, Mamuts y Zorro de nueve colas. Qué lámina
lleva cada dibujo está al final.

Lo que vuela mira a la derecha y q(u, v) lo lleva a su lugar. t = fase del ciclo 0..1; k = avance 0..1."""
from aspectos import *
from aspectos_agua import recto, ya, linea
from motor import BAYER

COPO = R5('0a1c48 2f8fd8 7fe6f4 dcfff8 ffffff'); BOREAL = R5('06283a 10987c 3cf0a8 b4ffdc f4fffa'); VIOLA = R5('1a0f4c 5c3cd4 a07cff dcc8ff faf4ff')  # Aurora
LUCES = [hx(c) for c in 'f0fffa 9cffe0 3cf0bc 2cc4ea 5a86ff 9a5cff e070ff'.split()]  # luces del norte, de abajo hacia arriba


# ═══ Aurora ═══
def copo(L, o, r, giro=0., nv=1, ap=1., g=None, R=COPO, P2=VIOLA, brilla=True, crece=1.):
    """Copo de seis brazos tallado en cristal. nv suma ramas; ap lo acuesta en el piso; crece: cuánto asomaron las ramas."""
    g = g or max(1.1, r * .085); o = V(*o); k = lambda a: (lambda u, v: o + rot((u, v), a) * V(1, ap))
    for i in range(6):
        q = k(giro + i * pi / 3)
        if nv > 2: p = k(giro + (i + .5) * pi / 3); L.p(P2, P(p(r * .1, -g * .7), p(r * .5, -g * 1.1), p(r * .66, 0), p(r * .5, g * 1.1), p(r * .1, g * .7)), R=g, luz=.12, brilla=brilla)
        for u, l in ((.34, .22), (.56, .36), (.77, .22))[(nv < 2):]:
            for s in (-1, 1): c = V(r * u, 0) + rot((r * l * crece, 0), s * pi / 3); m = lerp(V(r * u, 0), c, .55); n = rot((g * .78, 0), s * pi / 3 + pi / 2); crece > .1 and L.p(R, P(q(r * u, 0), q(*(m + n)), q(*c), q(*(m - n))), R=g, luz=.1, brilla=brilla)
    for i in range(6):
        q = k(giro + i * pi / 3); L.p(R, P(q(0, -g * .8), q(r * .8, -g * .8), q(r * .92, 0), q(r * .8, g * .8), q(0, g * .8)), R=g, luz=.16, brilla=brilla)
        L.p(P2, P(q(r * .84, 0), q(r * .94, -g * 1.25), q(r * 1.12, 0), q(r * .94, g * 1.25)), R=g, luz=.16, brilla=brilla)
    if nv > 1: p = [o + pol(r * .4, giro + i * pi / 3) * V(1, ap) for i in range(7)]; L.p(BOREAL, [C(a, b, g * .42) for a, b in zip(p, p[1:])], R=g, luz=.1, brilla=brilla)
    for z, tn in ((.25, 2), (.17, 3), (.09, 4)): L.p(BOREAL, P(*[o + pol(r * z, giro + (i + .5) * pi / 3) * V(1, ap) for i in range(6)]), linea=z == .25, tono=tn, brilla=brilla)
def luces(h, v, alfa, fza=1.):
    """Pasa a píxeles una grilla de luces del norte: v va de 0 (el borde vivo) a 1 (donde se pierden) y alfa es cuánto se ven."""
    yy, xx = np.mgrid[0:h.h, 0:h.w]; n = len(LUCES); B_ = BAYER[yy % 4, xx % 4]; c = np.clip((v * n + B_ * .7).astype(int), 0, n - 1); a = np.floor(np.clip(alfa, 0, 1) * 4 + .5 + B_ * .6) / 4
    im = np.zeros_like(h.im); im[..., :3] = np.array(LUCES, np.uint8)[c]; im[..., 3] = np.clip(a * 250, 0, 250) * (alfa > .03); m = im[..., 3] > 0
    h.im = sobre(h.im, im); e = (im[..., :3] * (im[..., 3:] / 255.) * fza).astype(np.uint8); h.em[m, :3] = e[m]; h.em[m, 3] = 255
def rayos_(X, t, per, sem=0, paso=2.):
    """Cuánto sube cada rayo de la cortina, por columnas que corren con el tiempo y cierran el ciclo."""
    i = np.floor(X / paso).astype(int); f = lambda j, k: (np.sin((j % per) * 127.1 + k * 311.7 + sem * 7.7) * 43758.5453) % 1; s = t * per; j = int(s); z = s - j; return (f(i + j, 1) * (1 - z) + f(i + j + 1, 1) * z) * .6 + .4 * (.5 + .5 * np.sin(TAU * (i / per * 3 + t) + sem))
def estela_luz(h, t, x0, largo, an, sem=0, fza=1.):
    """Dos cortinas de aurora que se abren hacia los costados detrás de algo que vuela hacia la derecha."""
    yy, xx = np.mgrid[0:h.h, 0:h.w]; X = xx + .5 - h.ox; Y = yy + .5 - h.oy; u = (x0 - X) / largo; ok = (u > 0) & (u < 1); u = np.clip(u, 0, 1)
    for s in (-1, 1):
        y0 = s * an * .05 + an * .24 * np.sin(TAU * (u * 1.1 - t) + .9 * s) * u; H = an * (.2 + .8 * np.sin(pi * np.clip(u * 1.12 + .08, 0, 1)) ** .8) * (.5 + .5 * rayos_(X, t, 12, sem + s)); v = (Y - y0) * s / np.maximum(H, .5)
        luces(h, np.clip(v, 0, 1) * .8 + u * .3, ok * (v >= -.06) * np.clip(1.12 - v, 0, 1) ** .7 * (v <= 1) * np.clip((1 - u) * 1.9, 0, 1) * fza)
def vuela_aurora(t, nv):
    r = {1: 12, 2: 15.5, 3: 20}[nv]; h = Hoja({1: 46, 2: 62, 3: 82}[nv], 6); estela_luz(h, t, 0, {1: 38, 2: 54, 3: 74}[nv], {1: 13, 2: 18, 3: 25}[nv], nv); L = h.lienzo(); copo(L, (0, 0), r, TAU / 6 * t, nv); h.lienzo(L.contorno()); return h


# ═══ Mamuts ═══
PELAJE = R5('200e12 5a2c22 92502f c68a56 f0c692'); PELUDO = R5('180a10 3e1c1a 693724 955638 bd8258'); MARFIL = R5('33222a a8907c eeddba fff9e8 ffffff'); NIEVE = R5('1c2f5c 8fb4e0 dcecfa ffffff ffffff'); GLACIAR = R5('0c2a6a 2f7fe0 7fd0ff d8f6ff ffffff')
def mechones(L, a, b, n, l, g, R, sem=0, inc=-.25, panza=0.):
    """Pelo largo que cuelga entre a y b."""
    a, b = V(*a), V(*b)
    for i in range(n): x = (i + .5) / n; p = lerp(a, b, x) + V(0, panza * sin(pi * x)); d = pol(l * (.75 + .5 * al(i, sem)), pi / 2 - inc + .25 * (al(i, sem + 1) - .5)); L.p(R, P(p + V(-g, -g), p + V(g, -g), p + d), R=g, luz=.06 * (al(i, sem + 2) - .5), linea=i % 2 == 0)
def colmillo(L, pts, g, R=MARFIL, brilla=False):
    """Colmillo curvo que se afina hacia la punta."""
    q = curva(*pts[:3], 9) if len(pts) == 3 else curva(*pts[:3], 8)[:-1] + curva(*pts[2:5], 9); n = len(q) - 1; L.p(R, [C(q[i], q[i + 1], g * (1 - .82 * (i / n) ** 1.3), g * (1 - .82 * ((i + 1) / n) ** 1.3)) for i in range(n)], R=g * 1.2, luz=.08, brilla=brilla)
def punta_hielo(L, a, b, g, R=GLACIAR, brilla=True):
    """Cristal de hielo de a hasta b, con una cara clara y otra oscura."""
    a, b = V(*a), V(*b); d = (b - a) / max(np.hypot(*(b - a)), 1e-6); n = V(-d[1], d[0]); m = lerp(a, b, .62); L.p(R, P(a + n * g * .7, m + n * g, b, m - n * g, a - n * g * .7), tono=3, brilla=brilla); L.p(R, P(a, m, b, m + n * g * (1 if n[0] > 0 else -1), a + n * g * .7 * (1 if n[0] > 0 else -1)), tono=2, linea=False, brilla=brilla)
def mamut(L, q, e, t, nv=1, paso=1., baja=.18, alza=0.):
    """Mamut de perfil que corre hacia +u: unos 120 px de la cola a los colmillos con e = 1. paso: cuánto mueve las patas; baja: cuánto agacha la cabeza; alza: de 0 a 1, parado en dos patas."""
    s = lambda f: sin(TAU * (t + f)) * paso; bo = -1.6 * abs(sin(TAU * t)) * paso; k = lambda u, v: q(*(V(-24, 30) + rot((u + 24, v + bo - 30), -.72 * alza))); hq = lambda u, v: k(*(V(26, -14) + rot((u - 26, v + 14), baja + .05 * s(.1))))
    def pata(x, y, f, R, l=30, g=7.2):  # se dobla en la rodilla cuando vuelve
        a = .62 * s(f); d = max(0, cos(TAU * (t + f))) * .5 * paso
        if x > 0: a, d = lerp(a, .95, alza), lerp(d, 1.5, alza)
        else: a = lerp(a, -.5, alza)
        r = V(x, y) + rot((0, l * .5), -a); p = r + rot((0, l * .5), -a + d); L.p(R, [C(k(x, y), k(*r), g * 1.06 * e, g * .9 * e), C(k(*r), k(*p), g * .9 * e, g * .96 * e)], R=g * e, luz=.02)
        if e > .5: [L.p(MARFIL, E(*k(*(p + V(4.6 - j * 3.6, 5))), 2.1 * e, 1.9 * e), R=2 * e, linea=False, tono=2) for j in range(3)]
    pata(20, 6, .5, PELUDO); pata(-22, 6, .02, PELUDO)
    colmillo(L, [hq(50, -8), hq(61, 6), hq(74, 2), hq(84, -2), hq(83, -19 - 3 * nv)], (3 + .5 * nv) * e, MARFIL if nv < 3 else GLACIAR)
    L.p(PELUDO, T([k(-38, -8), k(-46, 0), k(-47 - 3 * s(.2), 13)], 2.6 * e, 1.2 * e), R=3 * e); L.p(PELUDO, E(*k(-47 - 3 * s(.2), 15), 2.8 * e, 4 * e), R=3 * e)
    L.p(PELAJE, B(k(-41, -2), k(-36, -18), k(-20, -23), k(0, -29), k(16, -35), k(29, -28), k(35, -6), k(27, 11), k(4, 15), k(-20, 14), k(-37, 11)), R=17 * e, luz=.0, tex=.14)
    pata(12, 7, 0, PELAJE); pata(-29, 7, .52, PELAJE)
    mechones(L, k(-38, 6), k(26, 6), max(5, int(13 * e ** .5)), 14 * e, 5.4 * e, PELUDO, 3, -.25 * paso, 5 * e); mechones(L, k(-34, -4), k(22, -3), max(3, int(9 * e ** .5)), 13 * e, 4.6 * e, PELAJE, 9, -.25 * paso, 4 * e)
    L.p(NIEVE, B(k(-37, -15), k(-20, -25), k(0, -31), k(15, -37), k(27, -31), k(22, -27), k(12, -29), k(6, -24), k(-2, -25), k(-10, -19), k(-18, -20), k(-25, -14), k(-31, -15)), R=4 * e, luz=.1)
    if nv > 1: [punta_hielo(L, k(x, y + 4), k(x - 7, y - h_), 4.2 * e) for x, y, h_ in ((-24, -21, 11), (-12, -25, 15), (1, -30, 19 + 4 * (nv > 2)), (14, -35, 15))]
    # cabeza
    L.p(PELAJE, T([hq(*p) for p in curva((52, -14), (64, 2), (57 - 2 * s(.3), 18), 7)[:-1] + curva((57 - 2 * s(.3), 18), (53 - 3 * s(.3), 30), (64 - 3 * s(.35), 33), 7)], 8 * e, 3.2 * e), R=6 * e, luz=.02)
    if e > .5: [L.l(PELUDO, [hq(x - 5, y + 1), hq(x + 4, y - 1)], 1, 1) for x, y in ((59, 2), (59, 8), (58, 14), (57, 20))]
    L.p(PELAJE, B(hq(21, -28), hq(27, -43), hq(38, -49), hq(49, -42), hq(55, -27), hq(57, -12), hq(50, -1), hq(37, 3), hq(26, -4)), R=13 * e, luz=.05, tex=.1)
    L.p(PELUDO, B(hq(29, -25), hq(20, -25), hq(15, -13), hq(21, -3), hq(29, -10), n=4), R=5 * e, luz=.06)
    mechones(L, hq(27, -42), hq(47, -43), max(3, int(6 * e ** .5)), 10 * e, 4 * e, PELUDO, 5, .35, -4 * e); mechones(L, hq(31, 0), hq(47, 1), max(2, int(5 * e ** .5)), 10 * e, 3.4 * e, PELUDO, 7, -.1)
    L.p(NIEVE, B(hq(26, -42), hq(37, -51), hq(49, -44), hq(44, -43), hq(38, -45), hq(32, -41)), R=3 * e, luz=.1)
    if nv > 2: [punta_hielo(L, hq(x, y + 3), hq(x + dx, y - h_), 3.8 * e) for x, y, dx, h_ in ((30, -44, -6, 13), (47, -43, 6, 13), (38, -48, 0, 20))]; L.p(GLACIAR, B(hq(44, -36), hq(53, -30), hq(56, -18), hq(50, -20), hq(45, -27)), R=4 * e, luz=.12)
    o = hq(45, -21); L.p(INK, E(*o, 3 * e, 2.7 * e), tono=0, linea=False); L.p(AMBAR if nv < 3 else GLACIAR, E(*(o + V(.5, .1) * e), 1.7 * e, 1.5 * e), tono=3 if nv < 3 else 4, linea=False, brilla=True, corte=.3); L.p(PELUDO, P(hq(38, -28), hq(51, -22), hq(50, -25.4), hq(40, -31)), tono=0 if e > .5 else 1, linea=False)
    colmillo(L, [hq(46, 0), hq(56, 24), hq(77, 21), hq(94, 16), hq(95, -5 - 3 * nv)], (4 + .6 * nv) * e, MARFIL if nv < 3 else GLACIAR, nv > 2)
def nevada(h, t, x0, largo, an, y0, n=9, sem=0):
    """Nieve que levantan las patas."""
    L = h.lienzo()
    for i in range(n): u = (t + al(i, sem)) % 1; g = an * (.16 + .3 * sin(pi * min(1, u * 1.15 + .1))) * (.6 + .6 * al(i, sem + 1)); L.p(NIEVE, E(x0 - largo * u * (.6 + .5 * al(i, sem + 2)), y0 - an * .7 * u * al(i, sem + 3), g, g * .8), R=g * 1.2, luz=.05)
    h.lienzo(L.contorno())
def vuela_mamut(t, nv):
    e = {1: .4, 2: .55, 3: .74}[nv]; h = Hoja({1: 46, 2: 60, 3: 78}[nv], 8); nevada(h, t, -34 * e, 46 * e, 20 * e, 38 * e, 6 + 2 * nv, nv); L = h.lienzo(); mamut(L, recto(-12 * e, 0, 0, e), e, t, nv); h.lienzo(L.contorno()); return h


# ═══ Zorro de nueve colas ═══
NEVADO = R5('1a2058 8496dc ccdaff f4f7ff ffffff'); PUNTA = R5('1c0f50 5a3ad8 8f74ff c9b6ff f2ecff'); CARMIN = R5('3a0624 a01048 f02a6e ff86ac ffe0ea'); FATUO = R5('101a66 2f5cf0 5cb8ff b8f0ff ffffff'); PATAS = R5('12102e 2e2c6c 504ea0 8884d4 c4c0f6')
def cola(L, b, a, l, g, dobla, R=NEVADO, P2=PUNTA, n=16, punta=.58):
    """Cola de zorro: nace fina en `b`, se engorda y termina en punta violeta. dobla(s): cuánto se tuerce por píxel."""
    p = linea(*b, a, l, dobla, n); f = lambda s: g * (.34 + .66 * sin(pi * min(1, s * .98 + .04) ** .85)) * (1 - s ** 5) + .25; L.p(R, [C(p[i], p[i + 1], f(i / n), f((i + 1) / n)) for i in range(n)], R=g * 1.1, luz=.04)
    j = int(n * punta); d = [(p[min(i + 1, n)] - p[max(0, i - 1)]) for i in range(n + 1)]; no = [V(-v[1], v[0]) / max(np.hypot(*v), 1e-6) for v in d]; z = [p[j] + no[j] * f(j / n) * .96, p[j + 2], p[j] - no[j] * f(j / n) * .96]
    L.p(P2, P(z[0], lerp(p[j + 2], p[j], .2) + no[j] * f(j / n) * .4, p[j + 2], lerp(p[j + 2], p[j], .2) - no[j] * f(j / n) * .4, z[2], *[p[i] - no[i] * f(i / n) * .96 for i in range(j + 1, n + 1)], *[p[i] + no[i] * f(i / n) * .96 for i in range(n, j, -1)]), R=g * 1.1, luz=.06, linea=False, brilla=True); return p
def fuego_fatuo(h, pts, R=FATUO, cortes=(.2, .5, .85, 1.25)):
    """Llamas azules de zorro. pts: (x, y, ángulo, largo, radio)."""
    c = Campo(h); [c.lengua(x, y, cos(a), sin(a), l, r, 1.) for x, y, a, l, r in pts]; h.calor(c, R, cortes)
def lado_(q): o = q(0, 0); a, b = q(1, 0) - o, q(0, 1) - o; return 1 if a[0] * b[1] > a[1] * b[0] else -1  # si q espeja, las curvas doblan para el otro lado
def zorro(L, q, e, t, nv=1, colas=1, c=None, abre=None):
    """Zorro que corre hacia +u: unos 125 px de la cola al hocico con e = 1. c: cuánto se estira (-1 encogido, 1 de punta a punta); si no se dice, galopa."""
    s = sin(TAU * t) if c is None else c; x1 = .5 + .5 * s; o = q(0, 0); A = lambda d: math.atan2(*(q(cos(d), sin(d)) - o)[::-1]); esp = lado_(q); k = q; ab = abre if abre is not None else {1: 0, 3: .5, 9: 1.3}[colas]; m = (colas - 1) / 2
    S_, M_, H_ = V(lerp(13, 19, x1), lerp(-5, -8, x1)), V(-4, lerp(-14, -9.5, x1)), V(lerp(-20, -25, x1), lerp(-5, -6.4, x1)); Cb = V(lerp(31, 37, x1), lerp(-19, -16, x1))
    for i in sorted(range(colas), key=lambda i: -abs(i - m)):  # primero las de afuera
        x = (i - m) / max(1, m); cola(L, k(*(H_ + V(-5, -1 + 3 * x))), A(pi - x * ab + (.1 if colas == 1 else 0)), (60 - 8 * abs(x)) * e, {1: 8.4, 3: 7.2, 9: 5.8}[colas] * e, lambda u, x=x, i=i: esp * (.042 * sin(TAU * (t + i * .23 - u * .8)) * (.4 + u) + x * .02 * (1 - 1.6 * u)) / e)
    def pata(o, a, l, g, R=NEVADO, cod=.35):  # muslo, canilla y media oscura
        r = o + pol(l * .46, a); p = r + pol(l * .58, a + cod); L.p(R, [C(k(*o), k(*r), g * 1.5 * e, g * .95 * e), C(k(*r), k(*p), g * .9 * e, g * .66 * e)], R=g * e, luz=.03); L.p(PATAS, [C(k(*lerp(r, p, .5)), k(*p), g * .76 * e, g * .8 * e), C(k(*p), k(*(p + pol(g * .9, a + cod * .2))), g * .8 * e, g * .62 * e)], R=g * e, luz=.05, linea=False)
    SOMBRA = [NEVADO[0], NEVADO[1], mez(NEVADO[1], NEVADO[2], .6), NEVADO[2], NEVADO[3]]
    pata(S_ + V(4, 3), lerp(1.9, .2, x1), 33, 3.3, SOMBRA, lerp(-.9, -.1, x1)); pata(H_ + V(3, 3), pi - lerp(1.9, .2, x1), 34, 3.6, SOMBRA, lerp(.9, .05, x1))
    fa, ha = lerp(1.6, .42, x1), pi - lerp(1.6, .42, x1); lo = curva(S_, M_ * 2 - (S_ + H_) / 2, H_, 11); gr = [(lerp(9.6, 8, i / 10) - 2.9 * sin(pi * i / 10) ** 1.5) * e for i in range(11)]; L.p(NEVADO, [C(k(*lo[i]), k(*lo[i + 1]), gr[i], gr[i + 1]) for i in range(10)] + [E(*k(*(S_ + V(0, 1))), 9.4 * e, 9.8 * e), E(*k(*(H_ + V(1, .6))), 8.8 * e, 8.4 * e), C(k(*(S_ + V(3, -3))), k(*(Cb + V(-3, 2))), 8.2 * e, 7 * e), C(k(*(S_ + V(-2, 4))), k(*(S_ + V(-2, 4) + pol(13, fa))), 5.6 * e, 3.4 * e), C(k(*(H_ + V(0, 3))), k(*(H_ + V(0, 3) + pol(13, ha))), 6.4 * e, 3.6 * e)], R=9 * e, luz=.05)
    for O, a, cod in ((S_ + V(-2, 4) + pol(12, fa), fa, lerp(-1., -.15, x1)), (H_ + V(0, 3) + pol(12, ha), ha, lerp(1., .12, x1))): p = O + pol(20, a + cod); L.p(NEVADO, C(k(*O), k(*p), 3.4 * e, 2.3 * e), R=3.4 * e, luz=.06); L.p(PATAS, [C(k(*lerp(O, p, .48)), k(*p), 2.6 * e, 2.6 * e), C(k(*p), k(*(p + pol(3.4, a + cod * .3))), 2.7 * e, 2 * e)], R=3 * e, luz=.08, linea=False)
    for j in range(4): b = S_ + V(8 - 2.6 * j, -2 + 3.6 * j); L.p(NEVADO, P(k(*(b + V(2, -5))), k(*(b + V(1, 6))), k(*(b + V(-7, 1)))), R=3 * e, luz=.14, linea=False)  # pelo del pecho
    h = lambda u, v: k(*(Cb + V(u, v)))
    for (a, b, d), z in (((1, -8), (-3, -27), (9, -7)), 0), (((-8, -4), (-14, -24), (4, -9)), 1):  # orejas
        a, b, d = V(*a), V(*b), V(*d); L.p(NEVADO if z else SOMBRA, P(h(*a), h(*b), h(*d)), R=3 * e, luz=.04); L.p(PUNTA, P(h(*lerp(a, d, .28)), h(*lerp(b, (a + d) / 2, .3)), h(*lerp(a, d, .78))), linea=False, tono=2 if z else 1); L.p(PATAS, P(h(*lerp(b, a, .26)), h(*b), h(*lerp(b, d, .26))), linea=False, tono=1)
    L.p(NEVADO, B(h(-9, -3), h(-4, -9), h(4, -10), h(10, -6), h(16, -1.6), h(23, 1.6), h(22.4, 4.6), h(13, 6), h(6, 7.6), h(2, 9), h(-4, 7), h(-9, 4)), R=8 * e, luz=.08); L.p(NEVADO, [P(h(1, 2), h(x, y), h(4, 7)) for x, y in ((-13, 5), (-9, 11), (-2, 14))], R=3 * e, luz=.12, linea=False)
    L.p(INK, E(*h(22.6, 2), 1.9 * e, 1.6 * e), tono=0, linea=False); e > .5 and L.l(PATAS, [h(21, 4.8), h(14, 4.4), h(9.6, 2.8)], .9, 1)
    L.p(INK, P(h(-.4, -5.6), h(6, -4.6), h(13, 1.6), h(6, 2), h(1, -1)), tono=0, linea=False); L.p(FATUO, E(*h(6, -1.3), 3 * e, 1.7 * e, A(.5)), tono=4, linea=False, brilla=True, corte=.34)
    L.p(CARMIN, P(h(1, -10), h(7, -4.4), h(9.4, -6.4)), tono=2, linea=False); [L.p(CARMIN, P(h(4 - j * 4, 3.6 + j * 1.3), h(-4 - j * 4, 4.4 + j * 2.4), h(3 - j * 4, 6 + j * 1.3)), tono=2, linea=False) for j in range(2)]
def vuela_zorro(t, nv):
    e = {1: .46, 2: .58, 3: .74}[nv]; h = Hoja({1: 48, 2: 62, 3: 84}[nv], 8); n = {1: 1, 2: 3, 3: 9}[nv]; L = h.lienzo(); zorro(L, recto(4 * e, 3 * e, 0, e), e, t, nv, n); h.lienzo(L.contorno()); return h

def mascara(L, q, e, nv=1, f=0.):
    """Cara de zorro de frente, con las marcas de las máscaras de fiesta. f: cuánto arden los ojos."""
    for l in (-1, 1):
        a, b, d = V(21 * l, -4), V(25 * l, -40), V(4 * l, -19); L.p(NEVADO, P(q(*a), q(*b), q(*d)), R=5 * e, luz=.04 * l); L.p(PUNTA, P(q(*lerp(a, d, .26)), q(*lerp(b, (a + d) / 2, .26)), q(*lerp(a, d, .74))), linea=False, tono=2); L.p(PATAS, P(q(*lerp(b, a, .24)), q(*b), q(*lerp(b, d, .24))), linea=False, tono=1)
    L.p(NEVADO, [P(q(l * 16, -6), q(l * x, y), q(l * 9, 12)) for l in (-1, 1) for x, y in ((28, 3), (25, 10), (18, 17))], R=5 * e, luz=-.06)
    L.p(NEVADO, B(q(0, -21), q(13, -19), q(21, -7), q(18, 4), q(9, 14), q(4, 23), q(0, 25), q(-4, 23), q(-9, 14), q(-18, 4), q(-21, -7), q(-13, -19)), R=13 * e, luz=.1)
    for l in (-1, 1):
        L.p(INK, P(q(4.4 * l, 4.6), q(8 * l, -2), q(18 * l, -7.6), q(15.4 * l, 1.4), q(9 * l, 5)), tono=0, linea=False); L.p(FATUO, P(q(7 * l, 2.6), q(9 * l, -.4), q(15 * l, -4), q(13 * l, .6)), tono=3 if f < .5 else 4, linea=False, brilla=True)
        L.p(CARMIN, P(q(5 * l, -8), q(10 * l, -13.4), q(16 * l, -13.8), q(11 * l, -10.6)), tono=2, linea=False); [L.p(CARMIN, P(q(l * (19 - j * 1.4), 2 + j * 4.6), q(l * (10 - j * 1.6), 7.4 + j * 3.8), q(l * (17 - j * 1.4), 5 + j * 4.6)), tono=2, linea=False) for j in range(2)]
    L.p(CARMIN, P(q(0, -19), q(3, -12.6), q(0, -6), q(-3, -12.6)), tono=2, linea=False); L.p(CARMIN, P(q(0, -15.4), q(1.3, -12.6), q(0, -9.8), q(-1.3, -12.6)), tono=3, linea=False); L.p(INK, B(q(-3.4, 18.4), q(3.4, 18.4), q(0, 22.4), n=4), tono=0, linea=False)
def cabeza_mamut(L, q, e, nv=1, trompa=0., R=PELAJE, R2=PELUDO, K=None):
    """Cabeza de mamut de frente, con los colmillos abiertos. trompa: 0 cuelga, 1 en alto."""
    K = K or (MARFIL if nv < 3 else GLACIAR); N_ = NIEVE if R is PELAJE else GLACIAR
    for l in (-1, 1): L.p(R2, B(q(15 * l, -18), q(28 * l, -25), q(37 * l, -15), q(34 * l, 1), q(25 * l, 9), q(15 * l, 1)), R=7 * e, luz=.05 * l); L.p(R, B(q(20 * l, -13), q(28 * l, -18), q(32 * l, -10), q(29 * l, -1), q(22 * l, 2)), R=5 * e, luz=-.06, linea=False)
    L.p(R, B(q(0, -47), q(12, -43), q(20, -30), q(22, -12), q(18, 4), q(9, 14), q(-9, 14), q(-18, 4), q(-22, -12), q(-20, -30), q(-12, -43)), R=15 * e, luz=.05, tex=.1)
    mechones(L, q(-14, -40), q(14, -40), max(3, int(6 * e ** .5)), 11 * e, 4.4 * e, R2, 5, 0, -5 * e); L.p(N_, B(q(-15, -40), q(0, -50), q(15, -40), q(9, -39), q(4, -41), q(-2, -38), q(-8, -40)), R=4 * e, luz=.1)
    nv > 1 and [punta_hielo(L, q(x, y + 4), q(x * 1.5, y - h_), 4.6 * e) for x, y, h_ in ((-12, -42, 14), (12, -42, 14), (0, -46, 22))]
    p = lambda a, b: lerp(V(*a), V(*b), trompa); tr = curva(p((0, -8), (0, -8)), p((1, 14), (8, 22)), p((0, 28), (19, 12)), 8)[:-1] + curva(p((0, 28), (19, 12)), p((-1, 40), (26, 4)), p((8, 42), (19, -6)), 7)
    L.p(R, T([q(*v) for v in tr], 9 * e, 4 * e), R=7 * e, luz=.07); e > .5 and [L.l(R2, [q(*(v + V(-5 + i * .4, 0))), q(*(v + V(5 - i * .4, 0)))], 1, 1) for i, v in enumerate(tr[2:9:2])]
    for l in (-1, 1):
        L.p(INK, E(*q(12.4 * l, -11), 3.6 * e, 3.2 * e), tono=0, linea=False); L.p(AMBAR if nv < 3 else GLACIAR, E(*q(11.8 * l, -10.4), 2.1 * e, 1.9 * e), tono=3 if nv < 3 else 4, linea=False, brilla=True, corte=.3); L.p(R2, P(q(5 * l, -11), q(17 * l, -18), q(18 * l, -14.6), q(6 * l, -7.6)), tono=0, linea=False)
        colmillo(L, [q(11 * l, 6), q(16 * l, 30), q(33 * l, 30), q(52 * l, 29), q(45 * l, 0)], (5 + .5 * nv) * e, K, nv > 2)


# ─── Lo que suelta el Fragmento: las esquirlas del nivel 3 y el estallido del 6 ───
def pedazos(L, k, r, n, sem=0, R=GLACIAR, tam=1., ap=1., sube=0., desde=0.):
    """Cristales que salen volando y se achican."""
    if k < desde: return
    k = (k - desde) / (1 - desde)
    for i in range(n): a = TAU * (i + .7 * al(i, sem)) / n; d = r * (.3 + .72 * k ** .65) * (.74 + .34 * al(i, sem + 1)); z = r * .15 * tam * (.7 + .6 * al(i, sem + 2)) * (1.05 - .75 * k); o = pol(d, a) * V(1, ap) + V(0, -sube * sin(pi * min(1, k * 1.05)) * (.5 + .6 * al(i, sem + 3))); g = a + (al(i, sem + 4) - .5) * 6 * k; punta_hielo(L, o - pol(z, g), o + pol(z, g), z * .5, R)
def destello_hielo(L, r, n=6, giro=0., R=GLACIAR, ap=1., c=(0, 0)):
    """Estrella de luz fría."""
    for z, tn, f in ((1, 2, .3), (.74, 3, .34), (.5, 4, .42)): L.p(R, P(*[V(*c) + pol(r * z * (1 if i % 2 == 0 else f), giro + i * pi / n) * V(1, ap) for i in range(2 * n)]), linea=False, tono=tn, brilla=True)
def corona_luz(h, r0, alto, t, fza=1., per=40, ap=1., sem=0, c=(0, 0)):
    """Luces del norte que salen de un círculo hacia afuera."""
    yy, xx = np.mgrid[0:h.h, 0:h.w]; X = xx + .5 - h.ox - c[0]; Y = (yy + .5 - h.oy - c[1]) / ap; d, a = np.hypot(X, Y), np.arctan2(Y, X) + pi; H = alto * (.35 + .65 * rayos_(a / TAU * per, t, per, sem, 1.)); v = (d - r0) / np.maximum(H, .5); luces(h, np.clip(v, 0, 1), (v >= -.08) * (v <= 1) * np.clip(1.12 - v, 0, 1) ** .7 * fza)
def esquirla_aurora(t): h = Hoja(22, 6); estela_luz(h, t, 2, 20, 7, 3); L = h.lienzo(); copo(L, (2, 0), 7, TAU / 6 * t, 1, g=1.1); h.lienzo(L.contorno()); return h
def esquirla_mamut(t): h = Hoja(24, 6); e = .27; L = h.lienzo(); mamut(L, recto(-10 * e, 0, 0, e), e, t, 1, 1.1); h.lienzo(L.contorno()); return h
def fatuo(h, t, x=0, y=0, r=6., la=15.):
    """Fuego fatuo que vuela hacia la derecha: el núcleo claro y dos lenguas que se persiguen atrás."""
    w = lambda f: sin(TAU * (t + f)); fuego_fatuo(h, [(x - r * .2, y + s_ * r * .42, pi - s_ * (.16 + .2 * w(.25 + .25 * s_)), la * (1. + .22 * w(.5 * (s_ > 0))), r * .82) for s_ in (-1, 1)] + [(x, y, pi, la * .62, r * 1.1), (x, y, 0, 1, r * 1.18)], cortes=(.2, .5, .86, 1.2)); L = h.lienzo()
    L.p(PUNTA, [E(*(V(x - la * (.9 + .5 * ((t + i / 3) % 1)), y + (i - 1) * r * .7)), r * .2) for i in range(3)], tono=2, linea=False, brilla=True); h.lienzo(L.contorno()); return h
def esquirla_zorro(t): return fatuo(Hoja(28, 8), t, 5, 0, 5.4, 16)
def escarcha_aurora(k, r=46):
    """El copo se abre de golpe, larga luces del norte y se le sueltan los brazos."""
    h = Hoja(r, 22); e = min(1, .36 + 1.9 * k); u = max(0, (k - .5) / .5); corona_luz(h, r * .62 * e, r * .62 * (1 - .5 * u), k, 1 - u ** 1.5, 44); L = h.lienzo(); k < .34 and destello_hielo(L, r * (.95 - 1.5 * k), 6, 0, BOREAL); h.lienzo(L); L = h.lienzo()
    if u < .1: copo(L, (0, 0), r * .9 * e, .35 * k, 3, crece=min(1, .4 + 2 * k))
    else:
        for i in range(6):  # cada brazo por su lado
            a = .35 * k + i * pi / 3; o = pol(r * .55 * u, a); q = lambda x, y: o + rot((x * z, y * z), a + .5 * u); z = 1 - .45 * u; g = 3.8; L.p(COPO, P(q(r * .12, 0), q(r * .3, -g), q(r * .74, -g * .7), q(r * .86, 0), q(r * .74, g * .7), q(r * .3, g)), R=g, luz=.16, brilla=True); L.p(VIOLA, P(q(r * .78, 0), q(r * .88, -g * 1.1), q(r, 0), q(r * .88, g * 1.1)), R=g, luz=.16, brilla=True)
            for s in (-1, 1): c = q(r * .5 + r * .2 * (1 - u), s * r * .3 * (1 - u)); u < .8 and L.p(COPO, C(q(r * .5, 0), c, g * .7, g * .3), R=g, luz=.1, brilla=True)
    h.lienzo(L.contorno()); L = h.lienzo(); [L.d(*pol(r * (.4 + .75 * k) * (.7 + .4 * al(i, 2)), TAU * (i + al(i, 1)) / 14), LUCES[1 + i % 6], 2 if k < .7 else 1, 2 if k < .7 else 1, True) for i in range(14)]; h.lienzo(L); return h
def escarcha_mamut(k, r=46):
    """Un mamut rompe el hielo de un cabezazo."""
    h = Hoja(r, 24); L = h.lienzo(); e = min(1, .4 + 2.2 * k); u = max(0, (k - .58) / .42); g = 1 - u
    if g > .1: [punta_hielo(L, pol(r * (.2 + .5 * u), a), pol(r * e * (1.08 if i % 2 else .86) * (1 + .12 * u), a), r * .13 * g ** .6) for i in range(12) for a in (TAU * i / 12 + .13,)]
    k < .3 and destello_hielo(L, r * (1.05 - 1.6 * k), 8, .2, NIEVE); pedazos(L, k, r * 1.05, 13, 4, GLACIAR, 1.15, desde=.1); h.lienzo(L.contorno()); L = h.lienzo()
    if k < .7: z = .74 * (.45 + .68 * min(1, k * 4.4) - .13 * min(1, max(0, k - .2) * 6)); cabeza_mamut(L, recto(0, 2 + 3 * (k > .3), 0, z), z, 2, min(1, k * 3.2), *((GLACIAR, R5('0c2a6a 1c5cc0 4aa4f0 a8e4ff ffffff'), GLACIAR) if k > .58 else ()))
    h.lienzo(L.contorno()); return h
def escarcha_zorro(k, r=46):
    """Nueve colas que se abren como una flor alrededor de la máscara."""
    h = Hoja(r, 24); e = min(1, .35 + 2 * k); u = max(0, (k - .55) / .45); gi = .9 * k ** .6; fuego_fatuo(h, [(*pol(r * (.5 * e + .5 * u), a), a + .5, r * .5 * (1 - u) ** .6 + 2, r * .15 * (1 - .5 * u)) for i in range(9) for a in (TAU * (i + .5) / 9 + gi,)]); L = h.lienzo()
    if u < .75: [cola(L, pol(r * .12, a), a - .35, r * 1.02 * e * (1 - .35 * u), r * .15 * (1 - u) ** .6, lambda s: .9 / r, n=13) for i in range(9) for a in (TAU * i / 9 + gi,)]
    h.lienzo(L.contorno()); L = h.lienzo(); k < .2 and destello_hielo(L, r * (.9 - 1.6 * k), 8, .2, FATUO); z = .74 * (.6 + .5 * min(1, k * 4) - .1 * min(1, max(0, k - .25) * 5)) * (1 - .35 * u); u < .8 and mascara(L, recto(0, 2, 0, z), z, 2, 1 if k < .5 else 0); h.lienzo(L.contorno()); return h


# ─── Nova helada: la onda por nivel, la corona de picos del 3 y el quiebre del 6 ───
RADIO = {1: 200, 2: 224, 3: 260}; DESDE = .22  # las ondas enteras van del radio DESDE al final
def rombo(L, a, b, g, R=COPO, brilla=True):
    """Cristal parejo de a hasta b, con una cara clara y otra en sombra."""
    a, b = V(*a), V(*b); d = (b - a) / max(np.hypot(*(b - a)), 1e-6); n = V(-d[1], d[0]); m = (a + b) / 2; s_ = 1 if n[0] - n[1] > 0 else -1; L.p(R, P(a, m + n * g, b, m - n * g), tono=3, brilla=brilla); L.p(R, P(a, m + n * g * s_, b), tono=2, linea=False, brilla=brilla)
def deshace(h, u, f=None, z=2, sem=0):
    """Borra de a cuadraditos: u va de 0 (entero) a 1 (nada); f(x, y) en 0..1 dice qué se borra primero."""
    if u <= 0: return h
    yy, xx = np.mgrid[0:h.h, 0:h.w]; n = (np.sin((xx // z) * 127.1 + (yy // z) * 311.7 + sem * 7.7) * 43758.5453) % 1; q = n if f is None else .62 * np.clip(f(xx + .5 - h.ox, yy + .5 - h.oy), 0, 1) + .38 * n; m = q < u; h.im[m] = 0; h.em[m] = 0; return h
def onda_aurora(t, nv):
    """Un copo gigante que se abre desde el jugador hasta el borde, con las luces del norte en el frente, y se desarma de adentro hacia afuera."""
    R = RADIO[nv]; r = R * (DESDE + (1 - DESDE) * t); u = max(0, (t - .42) / .58); h = Hoja(R + 24, 20); gi = .3 * t - .3; viva = 1 - max(0, (t - .55) / .45) ** 1.6
    corona_luz(h, r * .8, r * .29 * (.6 + .4 * viva), t, viva, 110, sem=nv); nv > 2 and corona_luz(h, r * .46, r * .2, t + .5, .8 * max(0, 1 - u * 1.7), 76, sem=5); L = h.lienzo()
    z = lambda p: np.clip((p + .5 - u * 1.62) / .42, 0, 1)  # lo de adentro se achica primero
    def cristal(a, b, g, c, R_=COPO):  # a y b van en fracciones del radio; c: qué tan afuera está
        f = z(c); a, b = V(*a) * r, V(*b) * r; m = (a + b) / 2; f > .08 and rombo(L, lerp(m, a, f), lerp(m, b, f), max(1.3, 1.5 * g * r * f ** .5), R_)
    for i in range(6 * (nv > 1)):  # brazos del medio
        A = gi + (i + .5) * pi / 3; q = lambda u_, v: rot((u_, v), A); f = .96 if nv > 2 else .8
        for c, l in ((.4, .12), (.58, .16), (.72, .1))[:1 + nv]:
            for s_ in (-1, 1): cristal(q(c * f, 0), q(c * f + l * cos(.9), s_ * l * sin(.9)), .017, c * f, VIOLA)
        cristal(q(.2, 0), q(.52 * f, 0), .022, .34, VIOLA); cristal(q(.48 * f, 0), q(.9 * f, 0), .026, .7 * f, VIOLA)
    for i in range(6):
        A = gi + i * pi / 3; q = lambda u_, v: rot((u_, v), A)
        for c, l in ((.26, .12), (.4, .25), (.56, .34), (.73, .25), (.86, .12))[nv < 2:]:
            for s_ in (-1, 1):
                w = lambda d, e=0.: q(c + d * cos(pi / 3) - e * sin(pi / 3), s_ * (d * sin(pi / 3) + e * cos(pi / 3))); cristal(w(0), w(l), .024, c)
                if nv > 1 and l > .15: [cristal(w(l * .5), w(l * .78, e_ * l * .3), .013, c) for e_ in (-1, 1)]
        for a_, b_, g in ((.1, .46, .026), (.4, .72, .03), (.66, .97, .032)): cristal(q(a_, 0), q(b_, 0), g, (a_ + b_) / 2)
        cristal(q(.88, 0), q(1.03, 0), .036, .96, VIOLA)
    for ra, gr, c in ((.3, .009, .3), (.62, .009, .62))[:nv - (nv > 2)]:  # puntillas
        f = z(c); pts = [pol(r * (ra if j % 2 == 0 else ra * (.8 if nv < 3 else 1.24)), gi + j * pi / 6) for j in range(13)]; f > .3 and L.p(BOREAL, [C(lerp(a, b, .5 - .5 * f), lerp(a, b, .5 + .5 * f), max(1, gr * r), max(1, gr * r)) for a, b in zip(pts, pts[1:])], R=3, luz=.15, brilla=True)
    f = z(.02); f > .1 and [L.p(BOREAL, P(*[pol(r * e * f, gi + (i + .5) * pi / 3) for i in range(6)]), linea=e == .15, tono=tn, brilla=True) for e, tn in ((.15, 2), (.105, 3), (.06, 4))]
    h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(18 + 8 * nv): a = TAU * (i + al(i, 1)) / (18 + 8 * nv); d = r * (.55 + .5 * al(i, 2) + .12 * u); g = 3 if al(i, 3) > .6 and t < .8 else 2; L.d(*pol(d, a), LUCES[int(al(i, 4) * 6.9)], g, g, True)
    h.lienzo(L); return h
def onda_mamut(t, nv): e = {1: .36, 2: .49, 3: .62}[nv]; h = Hoja({1: 42, 2: 54, 3: 68}[nv], 8); nevada(h, t, -30 * e, 50 * e, 24 * e, 38 * e, 6 + nv, nv); L = h.lienzo(); mamut(L, recto(-12 * e, 0, 0, e), e, t, nv, 1.15); h.lienzo(L.contorno()); return h
def cola_gigante(L, b, a, l, g, dobla, s0=0., n=40, punta=.66, sem=0):
    """Cola de zorro enorme: angosta al nacer, gorda cerca de la punta y con mechones a los costados. s0: desde dónde queda (la base se va primero)."""
    p = linea(*b, a, l, dobla, n); d = [V(*(p[min(i + 1, n)] - p[max(0, i - 1)])) for i in range(n + 1)]; no = [V(-v[1], v[0]) / max(np.hypot(*v), 1e-6) for v in d]; at = lambda x, s: lerp(p[int(s * n)], p[min(n, int(s * n) + 1)], s * n % 1) + no[int(s * n)] * x
    f = lambda s: g * ((.2 + .8 * sin(pi / 2 * min(1, s / .64)) ** 1.5) if s < .64 else max(0, 1 - ((s - .64) / .36) ** 1.55) ** .95) * (1 if s0 <= 0 else min(1, max(0, s - s0) / .2) ** .7); i0 = int(math.ceil(s0 * n))
    def mecha(R, s, l_, k, tono=None):
        for s_ in (-1, 1):
            e = min(.985, s + l_ * (.85 + .3 * al(int(s * 99), sem + s_))); s > s0 + .05 and L.p(R, P(at(s_ * f(s) * .5, s), at(s_ * f(s) * 1., s), at(s_ * (f((s + e) / 2) * 1.04 + g * k * .5), (s + e) / 2), at(s_ * (f(e) + g * k), e), at(s_ * f(e) * .6, e)), R=g * .8, luz=.02 - .05 * s_, tono=tono)
    for j, s in enumerate((.16, .27, .38, .48, .57)): mecha(NEVADO, s, .19, .16 + .04 * j)
    for s in (.66, .75, .83): mecha(PUNTA, s, .16, .3)
    L.p(NEVADO, [C(p[i], p[i + 1], f(i / n) + .3, f((i + 1) / n) + .3) for i in range(i0, n)], R=g * 1.05, luz=.03)
    for o, e0, e1, tn in ((.5, .3, .62, 2), (.05, .22, .5, 4), (-.35, .34, .66, 4), (-.66, .26, .56, 1)):  # mechones por dentro
        e0 = max(e0, s0 + .1); e1 > e0 + .08 and L.p(NEVADO, T([at(o * f(e0 + (e1 - e0) * x / 7), e0 + (e1 - e0) * x / 7) for x in range(8)], .5, g * .075), linea=False, tono=tn)
    j = max(i0 + 2, int(punta * n)); w = lambda i: f(i / n) * .98 + .2
    if j < n - 3:
        z = [at((1 - k / 3) * w(j), min(.97, j / n + (.09 if k % 2 else 0) - .03 * abs(k - 3) / 3)) for k in range(7)]; L.p(PUNTA, P(*z, *[p[i] - no[i] * w(i) for i in range(j + 1, n + 1)], *[p[i] + no[i] * w(i) for i in range(n, j, -1)]), R=g * .95, luz=.05, linea=False, brilla=True)
        for o, tn in ((.4, 3), (-.15, 4), (-.55, 1)): L.p(PUNTA, T([at(o * f(j / n + .08 + .2 * x / 5), min(.97, j / n + .08 + .2 * x / 5)) for x in range(6)], g * .07, .5), linea=False, tono=tn, brilla=True)
    return p
def onda_zorro(t, nv):
    """El zorro abre las colas alrededor del jugador: cinco, siete o nueve, que barren hasta el borde y se van en llamas azules."""
    R = RADIO[nv]; N = 3 + 2 * nv; r = R * (DESDE + (1 - DESDE) * t); u = max(0, (t - .5) / .5); h = Hoja(R + 24, 26); gi = 1.1 * t ** .8; l = r * 1.34; a_ = lambda i: TAU * i / N + gi; do = lambda s: 1.02 / r * (1.1 - .2 * s + .5 * s ** 4)
    camino = [linea(*pol(r * .03, a_(i)), a_(i) - .6, l, do, 40) for i in range(N)]; fu = []
    for i in range(N):  # fuegos fatuos: en el frente y donde la cola se va quemando
        m = 2 if nv < 2 else 1
        for j in range(m): A = a_(i) + TAU / N * (.34 + .36 * j) + .25; fu.append((*pol(r * .88, A), A - .7 - .3 * sin(TAU * (2 * t + i / N)), r * .17 * (1 - .5 * u) + 3, r * .043 * (1 - .6 * u) + 1.4))
        if u > 0: p = camino[i][min(39, int(u * .86 * 40))]; d = p - camino[i][max(0, int(u * .86 * 40) - 2)]; an = math.atan2(d[1], d[0]); fu += [(*(p + pol(r * .03 * k_, an + 1.57) + pol(r * .03 * abs(k_), an)), an + pi + .16 * k_ + .3 * sin(TAU * (2.3 * t + .21 * k_ + i / N)), r * (.3 - .07 * abs(k_)) * (1 - .3 * u) * (.75 + .25 * al(i, k_ + 5)), r * .036 * (1 - .4 * u)) for k_ in (-2, -1, 0, 1, 2)]
    fuego_fatuo(h, fu); L = h.lienzo()
    for i in range(N): cola_gigante(L, pol(r * .03, a_(i)), a_(i) - .6, l, r * {1: .19, 2: .165, 3: .14}[nv] * (1 - .25 * u), do, u * .86, sem=i)
    h.lienzo(L.contorno()); L = h.lienzo(); [L.d(*pol(r * (.3 + .72 * al(i, 2)), TAU * (i + al(i, 1)) / 22 + gi), FATUO[2 + int(al(i, 3) * 2.9)], 2, 2, True) for i in range(22)]; h.lienzo(L); return h
def picos_aurora(t, w=33, alto=42):
    """Un tramo de cortina de luces que se sostiene sobre cristales. Empalma con los de al lado."""
    h = Hoja(34, 6, 14); yy, xx = np.mgrid[0:h.h, 0:h.w]; X = xx + .5 - h.ox; Y = yy + .5 - h.oy; y0 = 7 + 2.4 * np.sin(TAU * (X / w * .5 + t)); H = alto * (.45 + .55 * rayos_(X + 99, t, 16, 4, 2.)) * (1 - .28 * (np.abs(X) / (w / 2)) ** 2); v = (y0 - Y) / H
    luces(h, np.clip(v, 0, 1), (v >= 0) * (v <= 1) * (np.abs(X) < w / 2 + 2) * np.clip(1.15 - v, 0, 1) ** .8 * np.clip((w / 2 + 2 - np.abs(X)) / 4, 0, 1)); L = h.lienzo()
    for x, l, g, d in ((-10, 13, 3.4, -5), (9, 15, 3.8, 5), (0, 22, 5, 0)): rombo(L, (x - d * .2, 11), (x + d, 10 - l), g, COPO if d else VIOLA); rombo(L, (x + 3 * (1 if d >= 0 else -1), 12), (x + d * 1.9 + 3 * (1 if d >= 0 else -1), 11 - l * .45), g * .62, COPO)
    h.lienzo(L.contorno()); L = h.lienzo(); [L.d((al(i, 3) - .5) * w, 4 - ((t + al(i, 4)) % 1) * alto, LUCES[int(al(i, 5) * 6.9)], 2, 2, True) for i in range(3)]; h.lienzo(L); return h
def picos_mamut(t):
    """Un par de colmillos gigantes que salen del hielo."""
    h = Hoja(36, 8, 14); L = h.lienzo()
    for l in (-1, 1): punta_hielo(L, (l * 15, 12), (l * 22, -7), 4.4); punta_hielo(L, (l * 4, 12), (l * 5, -9), 4)
    for l in (-1, 1): colmillo(L, [(l * 9, 8), (l * 24, 0), (l * 21, -19), (l * 17, -36), (l * 4, -40)], 6.2, MARFIL); [L.l(MARFIL, [(l * 11, 3 - 4 * j), (l * (20 + j), 5.4 - 4.6 * j)], 1, 1) for j in range(2)]
    L.p(NIEVE, [E(x, 12 + y, g, g * .62) for x, y, g in ((-17, 1, 6.5), (-7, 0, 7.6), (5, 1, 8), (16, 1, 6.6))], R=6, luz=.1)
    k = (t * 1.5) % 1.5
    if k < 1: q = curva((9, 8), (24, 0), (21, -19), 8)[:-1] + curva((21, -19), (17, -36), (4, -40), 9); c = q[int(k * 15.9)]; [L.d(l * c[0] - 1 - l, c[1] - 1, MARFIL[4], 3, 3, True) for l in (-1, 1)]
    h.lienzo(L.contorno()); return h
def sentado(L, q, e, t, colas=1, R=NEVADO, fuego=None):
    """Zorro sentado de perfil, mirando a +u: unos 50 px de alto con e = 1, con los pies en v = 0."""
    esp = lado_(q); o = q(0, 0); A = lambda d: math.atan2(*(q(cos(d), sin(d)) - o)[::-1]); m = (colas - 1) / 2
    for i in sorted(range(colas), key=lambda i: -abs(i - m)): x = (i - m) / max(1, m); cola(L, q(-11, -4), A(pi + .62 + .8 * x), 37 * e, (7.4 if colas < 4 else 5.4) * e, lambda u, i=i: esp * (.062 * (1 - .9 * u) + .02 * sin(TAU * (t + i * .21 - u * .7))) / e, R)
    L.p(R, B(q(-15, -1), q(-17, -10), q(-10, -21), q(0, -30), q(9, -33), q(13, -24), q(11, -12), q(8, 0), q(-4, 1)), R=9 * e, luz=.05); L.p(R, C(q(7, -18), q(9, -2), 3.8 * e, 2.8 * e), R=3 * e, luz=.07); L.p(R, E(*q(-6, -6), 8.4 * e, 6.6 * e), R=6 * e, luz=.03); L.p(R, C(q(-6, -1), q(3, -1), 2.2 * e, 2 * e), R=2 * e, luz=.06)
    L.p(PATAS, [C(q(9, -6), q(9.4, -1), 2.7 * e, 2.5 * e), E(*q(11, -.6), 3.2 * e, 1.9 * e), E(*q(4, -.6), 3.2 * e, 1.8 * e)], R=3 * e, luz=.08, linea=False); L.p(R, [P(q(5, -31), q(5 + j * 4, -14 + abs(j - 1) * 4), q(14, -29)) for j in range(3)], R=3 * e, luz=.16, linea=False)
    h = lambda u, v: q(10 + u, -36 + v)
    for (a, b, d), z in (((3, -5), (4, -21), (10, -4)), 0), (((-6, -3), (-7, -20), (4, -7)), 1): a, b, d = V(*a), V(*b), V(*d); L.p(R, P(h(*a), h(*b), h(*d)), R=3 * e, luz=.05 * z); L.p(PUNTA, P(h(*lerp(a, d, .28)), h(*lerp(b, (a + d) / 2, .3)), h(*lerp(a, d, .76))), linea=False, tono=2 if z else 1); L.p(PATAS, P(h(*lerp(b, a, .26)), h(*b), h(*lerp(b, d, .26))), linea=False, tono=1)
    L.p(R, B(h(-9, 0), h(-5, -7), h(4, -7.6), h(10, -3), h(18, 2), h(17, 5), h(8, 6.4), h(0, 8), h(-7, 6)), R=7 * e, luz=.08); L.p(INK, E(*h(17.6, 2.6), 1.7 * e, 1.5 * e), tono=0, linea=False); L.p(INK, P(h(1, -3.4), h(6, -3), h(10, 1), h(5, 1)), tono=0, linea=False); L.p(FATUO, E(*h(6, -1), 2.2 * e, 1.3 * e), tono=4, linea=False, brilla=True, corte=.3); L.p(CARMIN, P(h(2, -8), h(6, -4), h(8, -6)), tono=2, linea=False); L.p(CARMIN, P(h(2, 3), h(-6, 4.6), h(1, 5.6)), tono=2, linea=False)
def picos_zorro(t):
    """Guardián de la corona: un zorro sentado con una llama azul arriba."""
    h = Hoja(34, 8, 16); e = .74; w = lambda f: sin(TAU * (t + f)); fuego_fatuo(h, [(x, -37 + 1.4 * w(0), -pi / 2 + .16 * w(.2 + f), l + 1.6 * w(f), r) for x, l, r, f in ((3.6, 13, 4, 0), (1.6, 9, 2.8, .4), (5.8, 8, 2.8, .7))]); L = h.lienzo(); sentado(L, recto(-3, 12, 0, e), e, t); L.p(GLACIAR, [P((x - g, 15), (x, 15 - l), (x + g, 15)) for x, l, g in ((-15, 8, 3.6), (13, 10, 3.6))], R=3, luz=.12, brilla=True); L.p(NIEVE, [E(x, 14, g, 3) for x, g in ((-10, 6.4), (-1, 7), (8, 6.4))], R=3, luz=.1); h.lienzo(L.contorno()); return h
def quiebra_aurora(k, r=60):
    """Una placa de hielo de seis caras que se parte y suelta las luces."""
    h = Hoja(r, 40); e = min(1, .72 + 1.6 * k); u = max(0, k - .08) / .92; corona_luz(h, r * (.3 + .62 * k ** .6), r * .36 * (1 - .4 * k), k, max(0, 1 - k ** 2.2), 60, sem=2); L = h.lienzo(); k < .36 and destello_hielo(L, r * (1.15 - 1.9 * k), 6, .26, BOREAL); h.lienzo(L); L = h.lienzo()
    for i in range(6):
        for j, (ra, rb) in enumerate(((.06, .46), (.5, .94))):  # cada cara se parte en dos
            a = i * pi / 3 + .26; d = pol(r * (.24 + .2 * j + .18 * al(i, j)) * u ** .62, a + .5 * (al(i, j + 2) - .5) * u); z = e * (1 - .8 * u ** 1.3); g = (al(i, j + 4) - .5) * 5 * u; c = pol(r * (ra + rb) / 2 * .86, a); q = lambda x, y: c * e + d + rot(pol(r * x * .86, a + y) - c, g) * z
            b = pi / 6 - .02; L.p(COPO, P(q(ra, -b), q(rb, -b), q(rb, b), q(ra, b)), tono=3 if (i + j) % 2 else 2, brilla=True); L.p(COPO, P(q(ra, -b), q(rb, -b), q(rb, b * .2), q(ra, b * .2)), tono=2 if (i + j) % 2 else 1, linea=False, brilla=True); z > .3 and (L.p(VIOLA if j else BOREAL, C(q(rb * .97, -b * .8), q(rb * .97, b * .8), max(.8, r * .022 * z), max(.8, r * .022 * z)), linea=False, tono=3, brilla=True), [L.p(BOREAL, C(q(ra + (rb - ra) * x0, y0), q(ra + (rb - ra) * x1, y1), .9, .7), linea=False, tono=4 if (i + j) % 2 == 0 else 1, brilla=True) for x0, y0, x1, y1 in ((.1, 0, .86, 0), (.35, 0, .62, -b * .5), (.35, 0, .62, b * .5))[:3 if j else 1]])
    k < .7 and copo(L, (0, 0), r * .34 * e * (1 - .6 * k), .8 * k, 2); h.lienzo(L.contorno()); L = h.lienzo(); [L.d(*pol(r * (.3 + .85 * k) * (.6 + .5 * al(i, 2)), TAU * (i + al(i, 1)) / 18), LUCES[int(al(i, 3) * 6.9)], 3 if k < .6 else 2, 3 if k < .6 else 2, True) for i in range(18)]; h.lienzo(L); return h
def quiebra_mamut(k, r=60):
    """Pisotón: el mamut se para en dos patas y cae sobre el hielo."""
    h = Hoja(r, 44, 20); al_ = max(0, 1 - k / .25) ** .7; c = max(0, (k - .2) / .8); u = max(0, (k - .6) / .4); e = .6; L = h.lienzo(); g = 1 - c; E_ = min(1, .5 + 2.4 * c)
    if k > .2:  # el hielo salta cuando apoya
        k < .5 and destello_hielo(L, r * (1.2 - 1.3 * c), 8, .2, NIEVE, .5, (12, 22)); [punta_hielo(L, pol(r * (.3 + .5 * c), a) * V(1, .5) + V(6, 20), pol(r * E_ * (1.02 if i % 2 else .84), a) * V(1, .5) + V(6, 20 - r * .3 * E_ * (1 - .5 * c) * (sin(a) < .2)), r * .13 * max(.1, g) ** .6) for i in range(14) for a in (TAU * i / 14 + .1,) if g > .1 and sin(a) < .35]; pedazos(L, c, r * 1.1, 15, 7, GLACIAR, 1.15, .62, 34, .04)
    else: L.p(GLACIAR, B(*[pol(r * .62 * (1 + .1 * (i % 2)), TAU * i / 9) * V(1, .42) + V(12, 24) for i in range(9)], n=3), R=8, luz=.1, brilla=True)
    h.lienzo(L.contorno()); d = Hoja(r, 44, 20); L = d.lienzo(); mamut(L, recto(-6, 4 + 2.5 * (.2 < k < .35), 0, e, esp=1), e, .02, 2, .12 * (1 - al_), .18 - .5 * al_ + .1 * (k > .2), al_); d.lienzo(L.contorno()); deshace(d, 1.1 * u, lambda X, Y: (Y + 30) / 60); h.im = sobre(h.im, d.im); m = d.im[..., 3] > 0; h.em[m] = d.em[m]; L = h.lienzo()
    if k > .2: [punta_hielo(L, pol(r * (.34 + .4 * c), a) * V(1, .5) + V(6, 24), pol(r * E_ * (.96 if i % 2 else .78), a) * V(1, .5) + V(6, 22), r * .11 * max(.1, g) ** .6) for i in range(7) for a in (pi * (i + .5) / 7,) if g > .1]
    h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(14 * (k > .2)): a = TAU * (i + .5 * al(i, 1)) / 14; z = r * .15 * (.7 + .6 * al(i, 2)) * sin(pi * min(1, .25 + .8 * c)) * (1 - .5 * c); z > 1 and sin(a) > -.4 and L.p(NIEVE, E(*(pol(r * (.62 + .5 * c ** .6) * (.85 + .25 * al(i, 3)), a) * V(1, .5) + V(4, 24 - 9 * c * al(i, 4))), z, z * .78), R=z, luz=.08)
    h.lienzo(L.contorno()); return h
def quiebra_zorro(k, r=60):
    """El hielo se rompe y de adentro salta el espíritu del zorro."""
    h = Hoja(r, 44, 6); u = max(0, (k - .5) / .5); g = 1 - min(1, k * 1.5); L = h.lienzo(); [punta_hielo(L, pol(r * (.15 + .5 * k), a) * V(1, .8), pol(r * min(1, .55 + 1.4 * k) * (1.04 if i % 2 else .84), a) * V(1, .8), r * .14 * max(.1, g) ** .5) for i in range(11) for a in (TAU * i / 11 + .2,) if g > .08]; k < .3 and destello_hielo(L, r * (1.1 - 1.7 * k), 8, .1, FATUO); pedazos(L, k, r * 1.04, 12, 9, GLACIAR, 1.1, .85, 14, .05); h.lienzo(L.contorno())
    s = min(1, .1 + 1.05 * k); z = .64 * min(1, .55 + 2.4 * k); a = lerp(-1.05, .75, s); p = V(lerp(-10, 30, s), 12 - 48 * sin(pi * min(1, .1 + .72 * s))); d = Hoja(r, 44, 6); fuego_fatuo(d, [(*(p + rot((x * z, y * z), a)), a + pi + .25 * sin(TAU * (2 * k + f)), l * z * (.7 + .5 * u), 5.5 * z) for x, y, l, f in ((-62, -26, 30, 0), (-74, -4, 40, .3), (-60, 16, 30, .6), (-30, 12, 26, .2), (-20, -14, 24, .8))] + [(*(p + rot((130 * z * (1.2 * u * .62 - .5) + 4, y * z), a)), a + pi + .2 * sin(TAU * (k * 3 + y)), 30 * z * (1 - .5 * u), 6 * z) for y in (-14, -3, 8) if u > .1]); L = d.lienzo(); zorro(L, recto(*p, a, z), z, k, 2, 3, c=1 - 1.3 * max(0, k - .5), abre=.7); d.lienzo(L.contorno()); q = recto(*p, a, z)
    deshace(d, 1.2 * u, lambda X, Y: .5 + ((X - p[0]) * cos(a) + (Y - p[1]) * sin(a)) / (130 * z)); h.im = sobre(h.im, d.im); m = d.im[..., 3] > 0; h.em[m] = d.em[m]; L = h.lienzo(); [L.d(*(p + rot((-50 * al(i, 2) - 10 * k, (al(i, 3) - .5) * 40), a)), FATUO[2 + i % 3], 2, 2, True) for i in range(10)]; h.lienzo(L); return h


# ─── Carámbanos: lo que cae y el golpe por nivel, las astillas del 3 y el piso helado del 6 ───
def gira90(h): h.im, h.em = np.rot90(h.im, -1).copy(), np.rot90(h.em, -1).copy(); return h  # lo que volaba a la derecha pasa a caer
def pega(h, d): h.im = sobre(h.im, d.im); m = d.im[..., 3] > 0; h.em[m] = d.em[m]; return h
def lanza(L, x, y, r, giro, nv, a=pi / 2, copo_=True):
    """Lanza de hielo con un copo en la empuñadura, clavada hacia `a`: la punta queda en (x, y)."""
    q = lambda u, v: V(x, y) + rot((u, v), a)
    for s_ in (-1, 1)[:2 * (nv > 1)]: rombo(L, q(-r * 2.5, s_ * r * .55), q(-r * .75, s_ * r * .42), r * .2, VIOLA)
    rombo(L, q(-r * 3.1, 0), q(0, 0), r * .36, COPO); L.p(COPO, P(q(-r * 2.4, 0), q(-r * 1.5, -r * .13), q(-r * .5, 0), q(-r * 1.5, r * .1)), linea=False, tono=4, brilla=True); copo_ and copo(L, q(-r * 2.2, 0), r, giro, nv)
def cortina(h, r, alto, t, fza=1., ap=.5, y0=0., frente=False, sem=0):
    """Luces del norte de pie sobre un óvalo: la mitad de atrás o la de adelante."""
    yy, xx = np.mgrid[0:h.h, 0:h.w]; X = xx + .5 - h.ox; Y = yy + .5 - h.oy - y0; c = np.sqrt(np.clip(1 - (X / r) ** 2, 0, 1)); b = ap * r * c * (1 if frente else -1); H = alto * (.4 + .6 * rayos_(X + 500, t, 24, sem + frente, 2.)) * (.45 + .55 * c); v = (b - Y) / np.maximum(H, .5); luces(h, np.clip(v, 0, 1), (v >= 0) * (v <= 1) * (np.abs(X) < r) * np.clip(1.12 - v, 0, 1) ** .8 * fza)
def cae_aurora(t, nv):
    r = {1: 9, 2: 12.5, 3: 17}[nv]; h = Hoja({1: 44, 2: 62, 3: 86}[nv], 6); estela_luz(h, t, 0, {1: 36, 2: 52, 3: 74}[nv], {1: 11, 2: 16, 3: 23}[nv], nv); gira90(h); L = h.lienzo(); lanza(L, 0, r * 2.1, r, TAU / 6 * t, nv); h.lienzo(L.contorno()); return h
def golpe_aurora(k, nv):
    """La lanza se clava: un copo se abre en el piso y de su borde suben las luces."""
    f = {1: .86, 2: 1.12, 3: 1.4}[nv]; r = 50 * f; h = Hoja(r, 20, int(26 * f)); e = min(1, .34 + 2.1 * k); u = max(0, (k - .5) / .5); g = 1 - u ** 1.4; A = r * {1: .7, 2: .95, 3: 1.15}[nv] * min(1, .5 + 2 * k)
    L = h.lienzo(); z = (1 - .55 * u) * e; copo(L, (0, 0), r * .9 * z + .1, .25 + .3 * k, nv, .5, g=max(1.1, r * .05 * g), crece=g); h.lienzo(L.contorno()); cortina(h, r * .92 * e, A, k, g * .95, sem=nv); L = h.lienzo(); k < .3 and destello_hielo(L, r * (1.2 - 1.8 * k), 6, .26, BOREAL, .6)
    n = 5 + 2 * nv; H = lambda i: r * (.62 + .3 * (i % 2) + .12 * al(i, 3)) * min(1, .45 + 2.6 * k) * g
    for i in sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2)): x = (i - (n - 1) / 2) / ((n - 1) / 2); c = H(i) * (1.25 - .5 * abs(x)); c > 3 and rombo(L, (x * r * .3, r * .1 - abs(x) * r * .06), (x * r * (.72 - .1 * (i % 2)), -c), max(1.4, r * .085 * g ** .5), COPO if i % 2 else VIOLA)
    u < .25 and lanza(L, 0, r * .12, r * .3, .3 * k, 2, pi / 2); h.lienzo(L.contorno()); cortina(h, r * .92 * e, A * .55, k + .4, g * .62, frente=True, sem=nv); L = h.lienzo(); pedazos(L, k, r * 1.02, 8 + 2 * nv, 5, COPO, .8, .55, 24 * f, .22); h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(10 + 6 * nv): a = TAU * (i + al(i, 1)) / (10 + 6 * nv); w = 3 if k < .6 and al(i, 5) > .5 else 2; L.d(*(pol(r * (.4 + .6 * k ** .6) * (.7 + .4 * al(i, 2)), a) * V(1, .5) + V(0, -A * .8 * k * al(i, 3))), LUCES[int(al(i, 4) * 6.9)], w, w, True)
    h.lienzo(L); return h
def mamut_frente(L, q, e, nv, cae=1., t=0., hielo=False):
    """Mamut de frente. cae: 1 en el aire, con las patas abiertas y el pelo para arriba; 0 apoyado. Unos 90 px de ancho con e = 1."""
    R, R2, K = (GLACIAR, R5('0c2a6a 1c5cc0 4aa4f0 a8e4ff ffffff'), GLACIAR) if hielo else (PELAJE, PELUDO, MARFIL if nv < 3 else GLACIAR); w = lambda f: sin(TAU * (t + f)); m = lambda a, b: lerp(V(*a), V(*b), cae)
    def pelo(pts, l, g, R_, a0, sem=0):  # mechones que apuntan hacia a0
        for i, p in enumerate(pts): d = pol(l * (.7 + .5 * al(i, sem)), a0 + .5 * (al(i, sem + 1) - .5) + .12 * w(al(i, sem + 2))); n = V(-d[1], d[0]) / max(np.hypot(*d), 1e-6) * g; L.p(R_, P(q(*(p + n)), q(*(p - n)), q(*(p + d))), R=g * e, luz=.05 * (al(i, sem + 3) - .5), linea=i % 2 == 0)
    def pata(a, b, g, R_):  # la planta mira al que juega cuando cae
        L.p(R_, C(q(*a), q(*b), g * 1.15 * e, g * e), R=g * e, luz=.03); v = (b - a) / max(np.hypot(*(b - a)), 1e-6); n = V(-v[1], v[0]); L.p(R2, E(*q(*(b + v * 2)), g * .84 * e, g * .8 * e), R=g * e, luz=-.05); [L.p(MARFIL if not hielo else GLACIAR, E(*q(*(b + v * (g * .9) + n * j * g * .55)), 2.5 * e, 2.3 * e), R=2.4 * e, luz=.08) for j in (-1, 0, 1)]
    up = -pi / 2 if cae > .5 else pi / 2; [pata(V(l * 20, 4), m((l * 26, 32), (l * 43, 2 + 2 * w(.25 * l))), 8.5, R2) for l in (-1, 1)]
    pelo([pol(33, a) * V(1, .84) for a in np.linspace(pi * 1.02, TAU * .99, 15)] if cae > .5 else [pol(31, a) * V(1, .8) for a in np.linspace(.1, pi - .1, 13)], 15, 5.5, R2, up, 3)
    L.p(R, B(*[q(*(pol(34, TAU * i / 10) * V(1, .8))) for i in range(10)]), R=17 * e, luz=.0, tex=.14); pelo([V(-26 + 7.4 * i, -12 - 6 * sin(pi * i / 7)) for i in range(8)] if cae > .5 else [V(-27 + 7.7 * i, 8 + 6 * sin(pi * i / 7)) for i in range(8)], 13, 5, R, up, 9)
    hielo or L.p(NIEVE, B(q(-23, -20), q(-10, -29), q(8, -29), q(23, -20), q(14, -21), q(6, -18), q(-3, -21), q(-12, -18)), R=5 * e, luz=.1)
    nv > 1 and [punta_hielo(L, q(x, y + 4), q(x * 1.55, y - h_), 4.6 * e) for x, y, h_ in ((-24, -18, 15), (24, -18, 15), (-13, -25, 20), (13, -25, 20))]
    [pata(V(l * 17, 13), m((l * 15, 37), (l * 36, 31 + 2 * w(.25 + .25 * l))), 9.5, R) for l in (-1, 1)]; cabeza_mamut(L, lambda u, v: q(u * .8, v * .8 + 7), e * .8, nv, .35 + .65 * cae, *((R, R2, K) if hielo else ()))
def cae_mamut(t, nv):
    e = {1: .5, 2: .68, 3: .9}[nv]; h = Hoja({1: 34, 2: 46, 3: 62}[nv], 10, {1: 6, 2: 8, 3: 10}[nv]); L = h.lienzo()
    for i in range(8 + 2 * nv): x = ((i + .2 + .6 * al(i, 1)) / (8 + 2 * nv) - .5) * 104 * e; v = (t + al(i, 2)) % 1; y = lerp(38, -62, v) * e; L.p(NIEVE, C((x, y), (x, y - (9 + 10 * al(i, 3)) * e), 1.5 * e * sin(pi * v) + .3, .3), linea=False, tono=3)
    h.lienzo(L); L = h.lienzo(); mamut_frente(L, recto(0, 0, .05 * sin(TAU * t), e), e, nv, 1, t); h.lienzo(L.contorno()); return h
def golpe_mamut(k, nv):
    """Cae de panza, levanta la nieve, se hace hielo y se rompe."""
    e = {1: .5, 2: .68, 3: .9}[nv]; f = {1: .9, 2: 1.14, 3: 1.4}[nv]; r = 50 * f; h = Hoja(r, 24, int(24 * f)); ap = max(0, 1 - k / .3); sq = ap * abs(cos(k * 12)); u = max(0, (k - .56) / .44); g = 1 - max(0, (k - .5) / .5); E_ = min(1, .45 + 2.2 * k); L = h.lienzo(); k < .34 and destello_hielo(L, r * (1.3 - 1.7 * k), 10, .15, NIEVE, .5)
    aro_hielo(L, r * (.5 + .55 * k ** .5), r * .1 * (1 - k) + .4, NIEVE, .5); [punta_hielo(L, pol(r * .42, a) * V(1, .5), pol(r * E_ * (1. if i % 2 else .82), a) * V(1, .5) - V(0, r * (.2 + .16 * nv) * E_ * g), r * .1 * max(.05, g) ** .6) for i in range(9 + 2 * nv) for a in (pi + (pi + .5) * (i + .5) / (9 + 2 * nv) - .25,) if g > .08]; h.lienzo(L.contorno())
    if u < .2: L = h.lienzo(); z = V(1 + .28 * sq, 1 - .3 * sq); mamut_frente(L, lambda a, b: V(a * e * z[0], (b - 40) * e * z[1] + 8 * f), e, nv, 0, 0, k > .42); h.lienzo(L.contorno())
    L = h.lienzo(); [punta_hielo(L, pol(r * .5, a) * V(1, .5) + V(0, 4), pol(r * E_ * (1.04 if i % 2 else .84), a) * V(1, .5) + V(0, 2 - r * .1 * E_), r * .09 * max(.05, g) ** .6) for i in range(6 + nv) for a in (pi * (i + .5) / (6 + nv),) if g > .08]
    pedazos(L, max(0, k - .44) / .56, r * 1.05, 14 + 4 * nv, 3, GLACIAR, 1.25, .6, 44 * f, .01); h.lienzo(L.contorno()); L = h.lienzo(); n = 12 + 3 * nv
    for i in range(n): a = TAU * (i + 1.1 * al(i, 1)) / n; z = r * .17 * (.6 + .8 * al(i, 2)) * sin(pi * min(1, .25 + .85 * k)) * (1 - .55 * k); z > 1 and sin(a) > -.45 and L.p(NIEVE, E(*(pol(r * (.55 + .5 * k ** .6) * (.86 + .24 * al(i, 3)), a) * V(1, .5) + V(0, 4 - 12 * f * k * al(i, 4))), z, z * .78), R=z, luz=.08)
    h.lienzo(L.contorno()); return h
def aro_hielo(L, r, g, R, ap=1., c=(0, 0), tono=3):
    """Aro acostado en el piso."""
    L.p(R, T([V(*c) + pol(r, TAU * i / 40) * V(1, ap) for i in range(41)], g, g), linea=False, tono=tono, brilla=True)
def zorro_frente(L, q, e, t, colas=1, abre=1., alto=1.):
    """Zorro sentado de frente con las colas en abanico: unos 60 px de alto sin contar las colas. abre: cuánto se despliegan."""
    m = (colas - 1) / 2; esp = lado_(q); w = lambda f: sin(TAU * (t + f))
    for i in sorted(range(colas), key=lambda i: -abs(i - m)):
        x = (i - m) / max(1, m) if colas > 1 else .6; A = -pi / 2 + x * {1: 1., 3: .92, 9: 1.66}[colas] * abre; l = {1: 66, 3: 84, 9: 108}[colas] * (.35 + .65 * abre) * (1 - .12 * abs(x)); cola(L, q(6 * x, -10), A, l * e, {1: 10.5, 3: 12, 9: 11}[colas] * (.5 + .5 * abre) * e, lambda u, x=x, i=i: esp * (-(x + .001) / max(abs(x), .001) * .012 * (1 - 2 * u) + .012 * w(i * .23 - u * .8)) / e, n=18)
    k = lambda u, v: q(u, v * alto); [L.p(NEVADO, E(*k(l * 12, -8), 8.6 * e, 9 * e), R=8 * e, luz=.03) for l in (-1, 1)]; L.p(NEVADO, B(k(-12, -2), k(-13, -18), k(-9, -34), k(0, -38), k(9, -34), k(13, -18), k(12, -2), k(0, 1)), R=11 * e, luz=.05)
    for l in (-1, 1): L.p(NEVADO, C(k(l * 5.4, -20), k(l * 5.8, -3), 4.4 * e, 3.4 * e), R=4 * e, luz=.07); L.p(PATAS, [C(k(l * 5.7, -7), k(l * 5.9, -1.4), 3.5 * e, 3.3 * e), E(*k(l * 6.2, -.4), 4 * e, 2.3 * e)], R=3.4 * e, luz=.08, linea=False); L.p(PATAS, E(*k(l * 16, -.6), 4.6 * e, 2.4 * e), R=3 * e, luz=.06)
    L.p(NEVADO, [P(k(x - 5, -33), k(x * .8, -33 + y), k(x + 5, -33)) for x, y in ((-7, 13), (7, 13), (-2.6, 18), (3, 17))], R=4 * e, luz=.15, linea=False); mascara(L, lambda u, v: k(u * .8, v * .8 - 46), e * .8, 2, 1)
def cae_zorro(t, nv):
    e = {1: .5, 2: .62, 3: .78}[nv]; h = Hoja({1: 50, 2: 66, 3: 88}[nv], 8); w = lambda f: sin(TAU * (t + f)); fuego_fatuo(h, [(x * e, y * e, -pi / 2 + .14 * w(f), l * e * (1 + .12 * w(f + .3)), g * e) for x, y, l, g, f in ((-13, -34, 52, 7, 0), (13, -34, 52, 7, .4), (0, -50, 52, 8, .7), (-15, 6, 40, 5, .2), (15, 4, 40, 5, .6))[:3 if nv < 2 else 5]]); L = h.lienzo(); zorro(L, recto(3 * e, 4 * e, pi / 2, e), e, t, nv, {1: 1, 2: 3, 3: 9}[nv], .72 + .2 * w(0), {1: 0, 2: .42, 3: .82}[nv]); h.lienzo(L.contorno()); return h
def llamita(x, y, l, r, f, k=1.): w = lambda g: sin(TAU * (f + g)); return [(x, y, -pi / 2 + .16 * w(0), l * k * (1 + .14 * w(.3)), r * k), (x - r * .55 * k, y + r * .2 * k, -pi / 2 - .22 + .16 * w(.35), l * .62 * k * (1 + .2 * w(.6)), r * .68 * k), (x + r * .55 * k, y + r * .2 * k, -pi / 2 + .22 + .16 * w(.7), l * .7 * k * (1 + .2 * w(.1)), r * .68 * k)]
def golpe_zorro(k, nv):
    """Cae en la nieve, queda sentado con las colas abiertas y se va en llamas azules."""
    e = {1: .6, 2: .68, 3: .78}[nv]; f = {1: .9, 2: 1.14, 3: 1.4}[nv]; r = 50 * f; n = {1: 1, 2: 3, 3: 9}[nv]; h = Hoja(r, 30, int(26 * f)); u = max(0, (k - .6) / .4); g = 1 - max(0, (k - .35) / .65); E_ = min(1, .45 + 2.2 * k); L = h.lienzo(); k < .34 and destello_hielo(L, r * (1.25 - 1.7 * k), 9, .15, FATUO, .5)
    aro_hielo(L, r * (.5 + .52 * k ** .5), r * .08 * (1 - k) + .4, FATUO, .5); [punta_hielo(L, pol(r * .62, a) * V(1, .5), pol(r * E_ * (1.04 if i % 2 else .9), a) * V(1, .5) - V(0, r * .16 * E_ * g), r * .08 * max(.05, g) ** .6) for i in range(9 + 2 * nv) for a in (pi * .96 + pi * 1.08 * (i + .5) / (9 + 2 * nv),) if g > .08]; pedazos(L, k, r * 1.08, 9 + 2 * nv, 6, GLACIAR, .8, .55, 24 * f, .1); h.lienzo(L.contorno()); ll = [pol(r * (.72 + .14 * k), TAU * i / 7 + .2) * V(1, .5) for i in range(7)]; z = min(1, .35 + 3 * k) * (1 - .75 * max(0, (k - .66) / .34)); fl = lambda s_: [x for i, p_ in enumerate(ll) if p_[1] * s_ > 0 for x in llamita(p_[0], p_[1], r * .3, r * .085, 2 * k + i * .29, z)]; fuego_fatuo(h, fl(-1))
    if u < 1: d = Hoja(r, 30, int(26 * f)); L = d.lienzo(); zorro_frente(L, recto(0, 6 * f, 0, e), e, k * 1.5, n, min(1, .25 + 3.4 * k) + .08 * sin(k * 20) * max(0, 1 - 2 * k), 1 - .28 * max(0, 1 - k / .16)); d.lienzo(L.contorno()); al_ = {1: 78, 2: 92, 3: 116}[nv] * e; deshace(d, 1.15 * u, lambda X, Y: 1 - (6 * f - Y) / al_, sem=nv); pega(h, d); u > 0 and fuego_fatuo(h, [x for i in range(3 + nv) for x in llamita(((i + .5) / (3 + nv) - .5) * al_ * (1.1 if nv > 1 else .7) * (1 - .3 * u), 6 * f - al_ * ((1 - u) * (.86 + .28 * al(i, 8)) + u * (.08 + .5 * al(i, 7))), 17 * f, 4.6 * f, k * 2 + al(i, 9), 1 - .6 * u)])
    fuego_fatuo(h, fl(1)); L = h.lienzo(); m = 8 + 2 * nv
    for i in range(m): a = pi * (i + 1.1 * al(i, 1)) / m; c = r * .15 * (.5 + .9 * al(i, 2)) * sin(pi * min(1, .3 + .9 * k)) * (1 - .6 * k); c > 1 and L.p(NIEVE, E(*(pol(r * (.5 + .5 * k ** .6) * (.86 + .24 * al(i, 3)), a) * V(1, .5) + V(0, 6 - 8 * f * k * al(i, 4))), c, c * .76), R=c, luz=.08)
    h.lienzo(L.contorno()); return h
def astilla_aurora(t):
    """Un brazo del copo que sale volando."""
    h = Hoja(26, 8); estela_luz(h, t, -2, 22, 6, 5, .9); L = h.lienzo(); [L.p(COPO, C((x, 0), (x + l * .5, s_ * l * .86 * (.55 + .45 * abs(cos(TAU * t + x)))), 1.7, .7), R=2, luz=.12, brilla=True) for x, l in ((-5, 5.5), (2, 7.5)) for s_ in (-1, 1)]; rombo(L, (-13, 0), (13, 0), 2.7, COPO); rombo(L, (9, 0), (19, 0), 3, VIOLA); h.lienzo(L.contorno()); return h
def astilla_mamut(t):
    """Un colmillo que gira en el aire."""
    h = Hoja(22, 6); q = recto(0, 0, TAU * t, 1.); L = h.lienzo(); colmillo(L, [q(-13, 7), q(-4, -1), q(4, -6), q(12, -7), q(16, 1)], 4.4, MARFIL); L.p(GLACIAR, P(q(-15, 4), q(-11, 10), q(-19, 11)), R=3, luz=.12, brilla=True); h.lienzo(L.contorno()); return h
def astilla_zorro(t): return fatuo(Hoja(30, 8), t, 6, 0, 6, 19)
HELADO = R5('1c4488 4a86c8 84b6dc a9d2e8 dcf2fa')
def piso_hielo(h, r=50, sem=0, R=HELADO):
    """Charco congelado de borde irregular, con el filo escarchado."""
    f = lambda a, c: r * c * (1 + .045 * sin(3 * a + sem) + .035 * sin(5 * a + 2 * sem + 1) + .02 * sin(9 * a + sem)); L = h.lienzo(); [L.p(R, P(*[pol(f(a, c), a) for a in np.linspace(0, TAU, 60, False)]), linea=c > .95, tono=tn) for c, tn in ((.97, 1), (.88, 2))]; L.p(R, P(*[pol(f(a, .62), a + .3) + V(-r * .12, -r * .16) for a in np.linspace(0, TAU, 40, False)]), linea=False, tono=3); return L
def rajas(L, r, n, sem, R=HELADO, r0=.3, g=1.3):
    for i in range(n):
        a = TAU * (i + .5 * al(i, sem)) / n; p = [pol(r * (r0 + (.86 - r0) * j / 4), a + (al(i * 5 + j, sem + 1) - .5) * .42) for j in range(5)]; L.p(R, T(p, g, .5), linea=False, tono=4); b = p[2 + i % 2]; L.p(R, C(b, b + pol(r * .2, a + (.9 if i % 2 else -.9)), g * .8, .4), linea=False, tono=4)
def brillos(L, r, t, n, sem=0, R=HELADO):
    """Destellos chicos que prenden y apagan."""
    for i in range(n): z = sin(pi * ((t + al(i, sem)) % 1)); x, y = pol(r * (.25 + .6 * al(i, sem + 1)), TAU * al(i, sem + 2)); z > .55 and [L.d(x + a, y + b, R[4], 1, 1, True) for a, b in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1))]; z > .85 and [L.d(x + a, y + b, R[4], 1, 1, True) for a, b in ((-2, 0), (2, 0), (0, -2), (0, 2))]
def piso_aurora(t, r=50):
    """Un copo grabado en el hielo, con las luces del norte que giran adentro."""
    h = Hoja(r, 8); L = piso_hielo(h, r, 1); h.lienzo(L); yy, xx = np.mgrid[0:h.h, 0:h.w]; X = xx + .5 - h.ox; Y = yy + .5 - h.oy; d, a = np.hypot(X, Y) / r, np.arctan2(Y, X); c = .52 + .13 * np.sin(2 * a + TAU * t) + .05 * np.sin(5 * a - TAU * t); v = (d - c) / .3; e0 = h.em.copy(); luces(h, np.clip(v, 0, 1) * .85 + .1, (np.abs(v - .5) < .5) * (d < .86) * np.clip(1 - v, 0, 1) * .62, .5); L = h.lienzo()
    for i in range(6):
        q = lambda x, y, A=i * pi / 3 + .26: rot((x * r, y * r), A); w = lambda p, z, g, tn: L.p(HELADO, C(p, z, g, g * .6), linea=False, tono=tn)
        for dx, tn in ((1.2, 1), (0, 4)): o = V(dx, dx); w(q(.08, 0) + o, q(.8, 0) + o, 1.5, tn); [w(q(x, 0) + o, q(x + l * .5, s_ * l * .86) + o, 1.2, tn) for x, l in ((.28, .15), (.46, .22), (.63, .14)) for s_ in (-1, 1)]
    L.p(BOREAL, P(*[pol(r * .11, i * pi / 3 + .78) for i in range(6)]), linea=False, tono=3, brilla=True); brillos(L, r, t, 9, 3); h.lienzo(L); return h
def piso_mamut(t, r=50):
    """La huella de un mamut hundida en el hielo, con las rajas alrededor."""
    h = Hoja(r, 8); L = piso_hielo(h, r, 4); rajas(L, r, 9, 6, r0=.46); H_ = lambda c, dx=0, dy=0: P(*[V(r * .4 * c * cos(a) * (1 + .05 * sin(4 * a)) + dx, r * .42 * c * sin(a) + r * .04 + dy) for a in np.linspace(0, TAU, 36, False)]); L.p(NIEVE, H_(1.18), linea=False, tono=2); L.p(NIEVE, H_(1.1, -1.4, -1.4), linea=False, tono=3); L.p(HELADO, H_(1.), linea=False, tono=0); L.p(HELADO, H_(.9, 2.2, 2.4), linea=False, tono=1); L.p(HELADO, H_(.52, 4, 5), linea=False, tono=2)
    for j, (x, y, g) in enumerate(((-.29, -.27, .1), (-.11, -.37, .112), (.11, -.37, .112), (.29, -.27, .1))): L.p(NIEVE, E(x * r - 1, y * r - 1, g * r * 1.3, g * r * 1.25), linea=False, tono=3); L.p(HELADO, E(x * r, y * r, g * r, g * r), linea=False, tono=0); L.p(HELADO, E(x * r + 1, y * r + 1.4, g * r * .62, g * r * .6), linea=False, tono=1)
    brillos(L, r, t, 10, 8); h.lienzo(L); return h
def piso_zorro(t, r=50):
    """Una pisada de zorro que arde azul, en una ronda de nueve fuegos."""
    h = Hoja(r, 14); L = piso_hielo(h, r, 2.2); rajas(L, r, 7, 2, r0=.55, g=1.1); q = .5 + .5 * sin(TAU * t); hu = [B(V(0, -.06) * r, V(.13, .02) * r, V(.24, .18) * r, V(.14, .27) * r, V(0, .22) * r, V(-.14, .27) * r, V(-.24, .18) * r, V(-.13, .02) * r)] + [E(x * r, y * r, .083 * r, .12 * r, a) for x, y, a in ((-.27, -.08, -.5), (-.1, -.26, -.16), (.1, -.26, .16), (.27, -.08, .5))]
    for o, tn, br in ((V(1.6, 1.8), 1, False), (V(0, 0), 2, True)): L.p(FATUO, [tuple([x[0], [V(*p_) + o for p_ in x[1]]] + list(x[2:])) for x in hu], linea=False, tono=tn, brilla=br)
    L.p(FATUO, [B(*[V(0, .15) * r + (V(*p_) - V(0, .15) * r) * (.5 + .16 * q) for p_ in hu[0][1][::4]])] + [E(x * r, y * r, (.036 + .016 * q) * r, (.058 + .018 * q) * r, a) for x, y, a in ((-.27, -.08, -.5), (-.1, -.26, -.16), (.1, -.26, .16), (.27, -.08, .5))], linea=False, tono=4, brilla=True); brillos(L, r, t, 6, 5); h.lienzo(L); fuego_fatuo(h, [x for i in range(9) for x in llamita(*(pol(r * .74, TAU * i / 9 - pi / 2) + V(0, 4)), 9, 2.9, t + i / 3)]); return h


# ─── Láminas ───
for asp, (vuela, esquirla, escarcha), me in (('aurora', (vuela_aurora, esquirla_aurora, escarcha_aurora), {}), ('mamuts', (vuela_mamut, esquirla_mamut, escarcha_mamut), dict(mira=.35)), ('zorro', (vuela_zorro, esquirla_zorro, escarcha_zorro), {})):
    f = f'fragmento_hielo-{asp}'
    for nv, s in NV.items(): anota(f + s, ya(vuela, nv), 4 if asp == 'aurora' and nv < 2 else 6, 14, lum=.16, **me)
    anota(f + '_esquirlas', ya(esquirla), 4 if asp != 'mamuts' else 6, 14, lum=.16, **me); anota(f + '_escarcha', ya(escarcha), 9, 18, True, r=46)
for asp, onda_e, me in (('aurora', onda_aurora, dict(forma='aro', desde=DESDE)), ('mamuts', onda_mamut, dict(forma='pie', mira=.35)), ('zorro', onda_zorro, dict(forma='aro', desde=DESDE))):
    f = f'nova_helada-{asp}'
    for nv, s in NV.items(): m = dict(r=RADIO[nv]) if 'desde' in me else dict(paso={1: 46, 2: 62, 3: 82}[nv]); anota(f + s, ya(onda_e, nv), 10 if 'desde' in me else 6, 14, **m, **me)
for asp, picos, quiebra, pa in (('aurora', picos_aurora, quiebra_aurora, 32), ('mamuts', picos_mamut, quiebra_mamut, 44), ('zorro', picos_zorro, quiebra_zorro, 42)):
    f = f'nova_helada-{asp}'; anota(f + '_picos', ya(picos), 6, 8, forma='pie', paso=pa); anota(f + '_quiebra', ya(quiebra), 9, 18, True, r=60)
for asp, cae, golpe in (('aurora', cae_aurora, golpe_aurora), ('mamuts', cae_mamut, golpe_mamut), ('zorro', cae_zorro, golpe_zorro)):
    f = f'carambanos-{asp}'
    for nv, s in NV.items(): anota(f'{f}{s}_cae', ya(cae, nv), 6, 12, recto=1); anota(f'{f}{s}_golpe', ya(golpe, nv), 7 + nv, 14 + nv, True, onda=1)
for asp, astilla, piso, me in (('aurora', astilla_aurora, piso_aurora, {}), ('mamuts', astilla_mamut, piso_mamut, {}), ('zorro', astilla_zorro, piso_zorro, {})): anota(f'carambanos-{asp}_astillas', ya(astilla), 4, 14, lum=.16); anota(f'carambanos-{asp}_hielo', ya(piso), 6, 7, r=50)
