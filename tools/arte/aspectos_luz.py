"""Aspectos del Rayo sagrado, el Orbe de luz y el Destello: Vitral, Faraón y Ovnis. Qué lámina lleva cada dibujo está al final.

Lo que vuela mira a la derecha y q(u, v) lo lleva a su lugar. t = fase del ciclo 0..1; k = avance 0..1."""
from aspectos import *
from aspectos_agua import recto, ya, linea
from aspectos_hielo import lado_, deshace, pega
from aspectos_rayo import tira, apaga_
from aspectos_oscuridad import red, tenue

PLOMO = R5('06060e 15172c 2c3050 626a94 bcc4e4')
VID = dict(r=R5('0e050c 8a0a2e ee2448 ff7c78 ffe0d2'), a=R5('060716 1434b4 2c70ff 86beff e6f4ff'), o=R5('100806 b25c08 ffac1c ffe07c fffbe4'), v=R5('04100e 08744a 16c676 86f6b2 eafff0'),
           m=R5('0b0616 5c1ab2 a04efa d4a8ff f8ecff'), c=R5('040e14 0a80a8 18c8ec 9af4ff f2ffff'), b=R5('0c0c1c 7c86b4 d4dcf8 ffffff ffffff'))  # Vitral: cada vidrio con su plomo


# ═══ Vitral ═══
def vidrio(L, cual, pts, luz=False, z=None, alfa=255, brilla=True):
    """Un vidrio de color entre sus plomos: hondo en los bordes y con la luz que lo cruza en el medio. luz: si está encendido.
    brilla=False: no se ve en la oscuridad, para las figuras grandes que se amontonan."""
    R = VID[cual]; p = [V(*v) for v in pts]; g = sum(p) / len(p); z = z or min(max(abs(v[0] - g[0]) for v in p), max(abs(v[1] - g[1]) for v in p)); o = V(-.1, -.14) * z; b = 1 + luz
    for f, tn in ((1, b), (.74 if z > 4 else .62, b + 1), (.36, b + 2)) if z > 2.6 else ((1, b + 1),): L.p(R, ('p', [g + (v - g) * f + o * (1 - f) for v in p]), tono=min(4, tn), linea=f == 1, brilla=brilla, alfa=alfa)
def gajo(r0, r1, a, da, forma='r', o=(0, 0), ap=1., n=7):
    """Gajo de un rosetón: va del radio r0 al r1 y abre da para cada lado. forma: r(edondo), p(unta) o s(ector)."""
    Z = lambda r, b: V(*o) + pol(r, b) * V(1, ap)
    if forma == 's': return [Z(r1, a - da + 2 * da * i / n) for i in range(n + 1)] + [Z(r0, a + da - 2 * da * i / n) for i in range(n + 1)]
    w = r1 * sin(da); D = V(cos(a), sin(a)); N = V(-sin(a), cos(a)); pt = lambda u, v: V(*o) + (D * u + N * v) * V(1, ap); w0 = min(w, r0 * math.tan(da))
    return [pt(u, v) for u, v in ojiva(r0, r1, w, .95 if forma == 'r' else 1.5, n, w0)]
def ojiva(u0, u1, w, alta=1.5, n=7, w0=None):
    """Ventana en punta que va de u0 a u1, de ancho 2w. alta: cuánto mide la punta, en anchos."""
    k = min(alta * w, u1 - u0); th = [pi / 3 * i / n for i in range(n + 1)]; c = [(u1 - k + k * sin(b) / sin(pi / 3), w * (2 * cos(b) - 1)) for b in th] if alta > 1 else [(u1 - k + k * sin(1.5 * b), w * cos(1.5 * b)) for b in th]; w0 = w if w0 is None else w0
    return [(u0, -w0)] + [(u, -v) for u, v in c] + [(u, v) for u, v in c[-2::-1]] + [(u0, w0)]
def roseton(L, r, t, capas, giro=0., o=(0, 0), ap=1., aro=1.6, centro='o'):
    """Rosetón: un disco de plomo con coronas de vidrios que giran, una para cada lado. capas: (r0, r1, cuántos, colores, forma); la luz corre de un vidrio al otro."""
    L.p(PLOMO, E(*o, r, r * ap), tono=1); L.p(PLOMO, [E(*o, r, r * ap), ('-', E(*o, r - aro, (r - aro) * ap))], tono=3, linea=False)
    for j, (r0, r1, n, cs, forma) in enumerate(capas):
        for i in range(n): s = 1 if j % 2 == 0 else -1; a = s * (giro + TAU * len(cs) / n * t) + TAU * (i + .5 * (j % 2)) / n; vidrio(L, cs[i % len(cs)], gajo(r * r0, r * r1, a, pi / n * .92, forma, o, ap), (i * s + int(t * n + .01)) % max(3, n // 2) == 0)
    centro and vidrio(L, centro, [V(*o) + pol(r * capas[0][0] * .9, TAU * i / 12) * V(1, ap) for i in range(12)], True)
def ventanal(L, q, w, al_, cs, luz=False, pie=0., m=1.6):
    """Ventana gótica que apunta hacia +u, de ancho 2w y largo al_: dos hojas y un trébol en la punta. cs: vidrio de las hojas, del trébol y del fondo."""
    f = lambda u0, u1, a, x=0., alta=1.5, n=7: [q(u, v + x) for u, v in ojiva(u0, u1, a, alta, n)]; h1 = al_ - 1.62 * w; vidrio(L, cs[2], f(pie, al_, w), luz, 2)
    L.p(PLOMO, [('p', f(pie, al_, w)), ('-', ('p', f(pie + m, al_ - m * 1.5, w - m)))], tono=3)
    for s in (-1, 1): vidrio(L, cs[0], f(pie + m, h1 + w * .5, w * .42, s * w * .47), luz)
    r = w * .25; c = al_ - w * .98; L.p(PLOMO, ('p', [q(c + w * .52 * sin(TAU * i / 12), w * .52 * cos(TAU * i / 12)) for i in range(12)]), tono=1); [vidrio(L, cs[1], [q(c + r * .95 * cos(b) + r * sin(TAU * i / 9), r * .95 * sin(b) + r * cos(TAU * i / 9)) for i in range(9)], True) for b in (0, TAU / 3, -TAU / 3)]
def haz_vitral(t, nv):
    """Haz hecho de vidrios de colores; en el nivel 3 suma arcos a los costados y en el 6, ventanales."""
    w, al_ = {1: (64, 44), 2: (80, 68), 3: (114, 116)}[nv]; h = tira(w, al_); d = w * t; L = h.lienzo(); g = {1: 12, 2: 14, 3: 16}[nv]; n = 4 if nv < 3 else 6; p = w / n; N = range(-n - 2, n + 2); M_ = (4, 8) if nv < 3 else (3, 6); pr = lambda i, m=M_[0], v=M_[1]: (i - int(t * v + .01)) % m == 0
    if nv == 2: [vidrio(L, 'ma'[i % 2], [V(x + p * .48 * cos(a), s * (g + 15 * sin(a))) for a in np.linspace(0, pi, 11)], pr(i)) for i in N for s in (-1, 1) for x in (-w / 2 + p * (i + .5) + d,)]
    if nv == 3: [ventanal(L, lambda u, v, x=-w / 2 + w / 3 * (i + .5) + d, s=s: V(x - u * .16 + v, s * (g + u)), w / 6 - .4, 37, ('aom', 'roc', 'cra')[i % 3], pr(i, 3, 6)) for i in range(-4, 4) for s in (-1, 1)]
    for i in N:
        x = -w / 2 + p * i + d; [vidrio(L, 'ar'[i % 2], [V(x - p / 2, s * g), V(x + p / 2, s * g), V(x, s * 1.2)], pr(i + 2)) for s in (-1, 1)]
        x += p / 2; vidrio(L, 'o', [V(x - p * .48, 0), V(x, -g * .88), V(x + p * .48, 0), V(x, g * .88)], pr(i))
    for s in (-1, 1): L.p(PLOMO, C((-w / 2 - 2, s * g), (w / 2 + 2, s * g), 1.7), tono=1); L.p(VID['o'], C((-w / 2 - 2, s * g - .5), (w / 2 + 2, s * g - .5), .6), tono=3, linea=False, brilla=True, corte=.4)
    y = {1: 17.5, 2: 31.5, 3: 55}[nv]; [L.p(VID['o'], C((x - w / 3 * .28, s * y), (x + w / 3 * .2, s * y), .8), tono=3, linea=False, brilla=True) for s in (-1, 1) for i in range(-4, 4) for x in (-w / 2 + w * ((i + (0 if s > 0 else .5)) / 3 + t),)]
    h.lienzo(L.contorno()); return h
CAPAS = {1: [(.32, .9, 8, 'ar', 'r')], 2: [(.24, .58, 8, 'ra', 'r'), (.6, .93, 12, 'mc', 'r')], 3: [(.19, .46, 8, 'oc', 'p'), (.44, .73, 12, 'ar', 'p'), (.76, .96, 24, 'mco', 's')]}
def punta_vitral(t, nv): r = {1: 19, 2: 27, 3: 41}[nv]; h = Hoja(r, 6); L = h.lienzo(); roseton(L, r, t, CAPAS[nv]); h.lienzo(L.contorno()); return h
def prisma_vitral(t, w=64, alto=40):
    """Flechas de vidrio con los colores del arcoíris. Empalma con el tramo siguiente."""
    h = tira(w, alto); L = h.lienzo(); p = w / 6
    for i in range(-8, 7): x = -w / 2 + p * i + w * t; vidrio(L, 'rovcam'[i % 6], [V(x - 2, -10), V(x + p * .9 - 2, -10), V(x + p * .9 + 5, 0), V(x + p * .9 - 2, 10), V(x - 2, 10), V(x + 5, 0)], (i + int(t * 6)) % 3 == 0, 5)
    for s in (-1, 1): L.p(PLOMO, C((-w / 2 - 2, s * 11.4), (w / 2 + 2, s * 11.4), 1.3), tono=3)
    h.lienzo(L.contorno()); return h
def marca_vitral(t, r=40): h = Hoja(r, 6); L = h.lienzo(); roseton(L, r, t, [(.22, .5, 8, 'oc', 'r'), (.52, .93, 12, 'ar', 'p')], ap=.6); h.lienzo(L.contorno()); return h
def astillas_(L, k, r, n, sem=0, cs='arocm', tam=5., o=(0, 0), ap=1., cae=30., sube=0., desde=0.):
    """Vidrios rotos que saltan y caen."""
    f = max(0, (k - desde) / (1 - desde))
    if 0 < f < 1:
        for i in range(n): a = TAU * (i + .7 * al(i, sem)) / n; d = r * (.15 + .95 * f ** .7) * (.55 + .5 * al(i, sem + 1)); z = tam * (.6 + .6 * al(i, sem + 2)) * (1 - f) ** .6; p = V(*o) + pol(d, a) * V(1, ap) + V(0, cae * f * f - sube * f); z > .8 and vidrio(L, cs[i % len(cs)], [p + pol(z * (1.3 if j == 0 else .8), 2.1 * j + 9 * al(i, sem + 3) + 6 * f * (1 if i % 2 else -1)) for j in range(3)], i % 3 == 0, 2 if z < 3 else 3)
def vitral_alto(L, q, w, al_, luz=0., n=5, t=0.):
    """Ventana de iglesia parada sobre u = 0: dos hojas con rombos de colores y un rosetón arriba."""
    f = lambda u0, u1, a, x=0., alta=1.5, n_=9: [q(u, v + x) for u, v in ojiva(u0, u1, a, alta, n_)]; L.p(PLOMO, ('p', f(0, al_, w)), tono=3); L.p(PLOMO, ('p', f(2, al_ - 4, w - 2.4)), tono=1, linea=False); h1 = al_ - 1.75 * w; b = w * .43; pr = lambda i: al(i, 3) < luz
    for s in (-1, 1):
        x = s * w * .47; m = h1 / n
        for i in range(n):
            u = 3 + m * i; vidrio(L, 'ra'[(i + (s > 0)) % 2], [q(u, x - b), q(u, x + b), q(u + m, x + b), q(u + m, x - b)], pr(i), 4); vidrio(L, 'oc'[(i + (s > 0)) % 2], [q(u + m * .1, x), q(u + m * .5, x + b * .82), q(u + m * .9, x), q(u + m * .5, x - b * .82)], pr(i + 7 + 9 * (s > 0)))
        vidrio(L, 'm', f(3 + h1, h1 + w * .86, b, x), pr(20 + s), 4)
    c = q(al_ - w * .98, 0); r = w * .52; L.p(PLOMO, E(*c, r + 1.4), tono=3); [vidrio(L, 'ar'[i % 2], gajo(r * .34, r * .98, TAU * i / 8 + t, pi / 8 * .9, 'r', c), pr(i + 30)) for i in range(8)]; vidrio(L, 'o', [c + pol(r * .34, TAU * i / 9) for i in range(9)], True)
def columna(w, alto, R, g=1., tonos=((1, 90, 1.), (2, 110, .68), (3, 140, .36)), y=0., hoja=None, n=7):
    """Luz que baja del cielo, más ancha abajo; arriba se pierde."""
    L = hoja.lienzo(); c = lambda z, v: z * (.5 + .5 * (v + alto) / (y + alto)); ys = [-alto + alto * .5 * i / n for i in range(n + 1)]
    for tn, a, f in tonos:
        z = w * f * g; a *= min(1, g + .2)
        if z < .6: continue
        for i in range(n): L.p(R, P((-c(z, ys[i]), ys[i]), (c(z, ys[i]), ys[i]), (c(z, ys[i + 1]), ys[i + 1]), (-c(z, ys[i + 1]), ys[i + 1])), tono=tn, linea=False, alfa=int(a * (i + 1) / (n + 1)))
        L.p(R, P((-c(z, ys[-1]), ys[-1]), (c(z, ys[-1]), ys[-1]), (z, y), (z * .7, y + z * .3), (0, y + z * .42), (-z * .7, y + z * .3), (-z, y)), tono=tn, linea=False, alfa=int(a))
    hoja.lienzo(L)
def aro_luz(h, k, r, R, g=4., ap=.42, y=2., tono=3):
    """Aro de luz que se abre en el piso."""
    L = h.lienzo(); z = r * (.45 + .6 * min(1, k * 1.6)); m = g * (1.1 - k); L.p(R, [E(0, y, z, z * ap), ('-', E(0, y, z - m, z * ap - m * .72))], linea=False, tono=tono, brilla=True); h.lienzo(L)
def pilar(r=40): h = Hoja(r, 26, 62); h.oy += 30; return h
def pilar_vitral(k, r=40):
    """Una ventana de iglesia que baja del cielo, se planta en el piso y se rompe en vidrios."""
    h = pilar(r); baja = max(0, 1 - k / .13); u = max(0, (k - .5) / .5); k > .08 and aro_luz(h, k, r, VID['o']); columna(27, 150, VID['o'], 1 - u, hoja=h)
    if u < .62: d = pilar(r); L = d.lienzo(); vitral_alto(L, lambda a, b: V(b * (1 - .5 * baja), 4 - a - 52 * baja), 22, 118, .3 + .7 * max(0, 1 - abs(k - .3) * 5), 4, 0); d.lienzo(L.contorno()); pega(h, deshace(d, u * 1.5, lambda x, y: 1 - np.clip(-y / 120, 0, 1), 3))
    L = h.lienzo(); astillas_(L, k, r * 1.15, 11, 3, tam=6.5, o=(0, -34), ap=1.15, cae=52, sube=6, desde=.42); astillas_(L, k, r, 7, 9, 'oc', 4.5, (0, -80), cae=70, desde=.5); h.lienzo(L.contorno()); return h
def mariposa(L, q, e, ab, luz=0, cs='aomc'):
    """Mariposa de vidrio que vuela hacia +u: unos 42 px de punta a punta con e = 1. ab: cuánto abre las alas."""
    for s in (-1, 1):
        A = lambda *p: [q(u, s * (1.4 + v * ab)) for u, v in p]; i = s > 0
        vidrio(L, cs[2], A((-1, 0), (-3, 9), (-8, 15), (-14, 14), (-15, 8), (-10, 2), (-5, 0)), luz == 2); vidrio(L, cs[1], A((-7, 7), (-10, 11.4), (-13, 9), (-11, 5.4)), True)
        vidrio(L, cs[0], A((3, 0), (6, 6), (4.4, 12), (-2, 11), (-3.4, 5), (-2, 0)), luz == 0); vidrio(L, cs[3], A((6, 6), (10, 13), (10.4, 19.6), (5, 20), (4.4, 12)), luz == 1); vidrio(L, cs[1], A((4.4, 12), (5, 20), (-1, 18), (-2, 11)), luz == 1)
    L.p(PLOMO, [C(q(8, 0), q(-9, 0), 2 * e, 1 * e), E(*q(9, 0), 2.3 * e)], tono=2); [L.p(PLOMO, T([q(10, s * 1), q(14, s * 3.4), q(16, s * 6.6)], .7, .7), tono=3, linea=False) for s in (-1, 1)]; L.p(VID['o'], C(q(6, 0), q(-3, 0), .8 * e), tono=3, linea=False, brilla=True)
def colibri(L, q, e, t, v=0.):
    """Colibrí de vidrio en vuelo hacia +u: unos 66 px del pico a la cola con e = 1. v: fase del aleteo."""
    f = sin(TAU * v); pr = lambda i: (i + int(t * 8)) % 4 == 0
    def ala(s, atras):  # cinco plumas de vidrio que barren de arriba abajo
        b = -pi / 2 - .5 + .95 * f if not atras else -pi / 2 - .16 + .8 * f
        for i in range(5): a = b - .27 * i - (.2 if atras else 0); l = (31 - 3.4 * i) * (.92 if atras else 1); o = V(3 - 2.3 * i, -3.5); d, n = V(cos(a), sin(a)), V(-sin(a), cos(a)); vidrio(L, ('cacac' if not atras else 'mamam')[i], [q(*(o + d * l * u + n * l * w_)) for u, w_ in ((0, -.05), (.45, -.13), (.86, -.11), (1, .02), (.8, .1), (.4, .09), (0, .04))], pr(i), 2.4)
    ala(1, True)
    for i, a in enumerate((pi - .34, pi - .06, pi + .22)): d, n = V(cos(a), sin(a)), V(-sin(a), cos(a)); vidrio(L, 'amr'[i], [q(*(V(-13, 3) + d * u * 20 + n * w_ * 5)) for u, w_ in ((0, -.5), (.8, -.8), (1, 0), (.8, .8), (0, .5))], pr(i), 2.6)
    vidrio(L, 'v', [q(*p) for p in ((11, -6), (3, -7.6), (-7, -4), (-15, 2), (-14, 6), (-4, 5), (6, 1))], pr(1), 4); vidrio(L, 'b', [q(*p) for p in ((10, 1), (-4, 5), (-14, 6), (-6, 9.4), (4, 8), (12, 4.6))], False, 3)
    vidrio(L, 'c', [q(*p) for p in ((11, -6), (14, -11), (19.6, -12.4), (24, -9), (24, -5.6), (17, -4))], pr(2), 3); vidrio(L, 'r', [q(*p) for p in ((24, -5.6), (17, -4), (11, -6), (6, 1), (12, 4.6), (19, 1.4))], True, 4)
    L.p(VID['o'], [C(q(23.4, -7.8), q(38, -6.4), 1.4 * e, .6 * e)], tono=1); L.p(INK, E(*q(19.4, -8.4), 1.5 * e), tono=0, linea=False); L.d(*q(19.4, -9.4), (255, 255, 255), 1, 1, True); ala(-1, False)
def pavo(L, q, e, t):
    """Pavo real de vidrio, de frente y con la cola abierta: unos 104 x 88 px con e = 1."""
    w = lambda f: sin(TAU * (t + f)); O = V(0, 16); vid = lambda c, pts, luz=False, z=None: vidrio(L, c, pts, luz, z, brilla=False)
    def pluma_(a, l, ojo, c, i, n):
        d, m = V(cos(a), sin(a)), V(-sin(a), cos(a)); g = lambda u, v: q(*(O + d * u + m * v)); pr = (i + int(t * 8)) % 4 == 0
        vid(c, [g(l * u, l * v) for u, v in ((.24, -.03), (.55, -.085), (.72, -.13), (.72, .13), (.55, .085), (.24, .03))], pr, 3); z = l * .172; o = O + d * (l - z); k = lambda f, x=0: [q(*(o + d * (x + z * f * cos(b)) + m * z * f * .94 * sin(b))) for b in [TAU * j / 12 for j in range(12)]]
        vid('v' if ojo else 'm', k(1), pr, 3); L.p(VID['o'], ('p', k(.7, -z * .1)), tono=3, brilla=pr); L.p(VID['a'], ('p', k(.44, -z * .2)), tono=2, linea=False, brilla=pr); z > 6 and L.p(VID['c'], ('p', k(.2, -z * .3)), tono=3, linea=False, brilla=True)
    for i in range(11): pluma_(-pi / 2 + (i - 5) * .292 + .03 * w(i * .09), 58 - .5 * abs(i - 5), True, 'vc'[i % 2], i, 11)
    for i in range(8): s = 1 if i > 3 else -1; j = i - 4 if i > 3 else 3 - i; pluma_(-pi / 2 + s * (.4 + j * .31) + .04 * w(.3 + i * .1), 41, False, 'am'[j % 2], i + 2, 8)
    b = 1.2 * w(.1); [vid('r', [q(*p) for p in ((s * 2, 22), (s * 13, 14 + b), (s * 17, 20 + b), (s * 12, 29), (s * 4, 30))], False, 4) for s in (-1, 1)]
    vid('a', [q(*p) for p in ((0, -4), (5.4, 0), (7, 9), (11, 17), (10, 27), (4, 33), (-4, 33), (-10, 27), (-11, 17), (-7, 9), (-5.4, 0))], False, 6); [vid('c', [q(x * 4.4 + y_ * 0, y), q(x * 4.4 + 3, y + 3), q(x * 4.4, y + 6.4), q(x * 4.4 - 3, y + 3)], (j + int(t * 8)) % 3 == 0, 2.7) for j, (x, y, y_) in enumerate(((-1, 14, 0), (1, 14, 0), (0, 19.4, 0), (0, 9, 0)))]
    vid('a', [q(6.6 * cos(a), -6 + b * .3 + 7 * sin(a)) for a in [TAU * j / 12 for j in range(12)]], True, 4); vid('o', [q(-2.4, -5 + b * .3), q(2.4, -5 + b * .3), q(0, 1.6 + b * .3)], True, 3)
    for s in (-1, 1): L.p(VID['b'], E(*q(s * 3.4, -8 + b * .3), 1.9 * e, 1.9 * e), tono=3, linea=False, brilla=True); L.p(INK, E(*q(s * 3.2, -7.8 + b * .3), 1 * e), tono=0, linea=False, corte=.4)
    for i in (-1, 0, 1): L.p(PLOMO, C(q(0, -12), q(i * 5, -19 + abs(i) * 1.4 + b * .3), .6 * e), tono=3, linea=False); vid('ooo'[i], [q(i * 5 + 1.9 * cos(a), -20 + abs(i) * 1.4 + b * .3 + 1.9 * sin(a)) for a in [TAU * j / 8 for j in range(8)]], True, 2)
def brillitos(h, t, x0, largo, an, n, cs='ocm', sem=0):
    """Esquirlas de vidrio que quedan atrás de lo que vuela."""
    L = h.lienzo(); [vidrio(L, cs[i % len(cs)], [V(x0 - largo * u, (al(i, sem) - .5) * an) + pol(2.6 * (1.1 - u), TAU * j / 4 + 5 * u) for j in range(4)], u < .4, 2) for i in range(n) for u in ((t + al(i, sem + 1)) % 1,)]; h.lienzo(L.contorno())
def orbe_vitral(t, nv):
    """Una mariposa de vidrio; en el nivel 3, un colibrí y en el 6, un pavo real con la cola abierta."""
    if nv == 1: h = Hoja(24, 8); brillitos(h, t, -8, 16, 18, 4); L = h.lienzo(); mariposa(L, recto(), 1, .42 + .58 * (.5 + .5 * cos(TAU * t)), int(t * 4) % 3)
    elif nv == 2: h = Hoja(44, 6); brillitos(h, t, -16, 24, 16, 6, 'cvo', 3); L = h.lienzo(); colibri(L, recto(-2, 2 + sin(TAU * t), 0, .92), .92, t, 2 * t)
    else: h = Hoja(56, 6); L = h.lienzo(); pavo(L, recto(0, 2 + 1.4 * sin(TAU * t), 0, .92), .92, t)
    h.lienzo(L.contorno()); return h
def satelite_vitral(t): h = Hoja(12, 4); L = h.lienzo(); roseton(L, 9.4, t, [(.36, .96, 6, 'rc', 'r')], aro=1.2); h.lienzo(L.contorno()); return h
def divide_vitral(t): h = Hoja(22, 6); brillitos(h, t, -6, 14, 10, 3); L = h.lienzo(); mariposa(L, recto(2, 0, 0, .74), .74, .4 + .6 * (.5 + .5 * cos(TAU * t)), int(t * 3) % 3, 'rcmo'); h.lienzo(L.contorno()); return h
def onda_vitral(t, nv):
    """Pétalos de un rosetón que se abre; en el nivel 3 son dos coronas y en el 6, ventanas de iglesia."""
    pr = int(t * 6) % 3; h = Hoja({1: 34, 2: 44, 3: 58}[nv], 6); L = h.lienzo()
    if nv == 1: vidrio(L, 'a', gajo(0, 46, 0, .44, 'p', (-22, 0)), pr == 0); vidrio(L, 'r', gajo(0, 27, 0, .34, 'r', (-16, 0)), pr == 1); vidrio(L, 'o', gajo(0, 9, 0, .5, 'r', (14, 0)), True)
    elif nv == 2:
        L.p(PLOMO, ('p', gajo(0, 74, 0, .31, 'r', (-38, 0))), tono=3); vidrio(L, 'm', gajo(2, 72, 0, .29, 'r', (-38, 0)), False, 7); vidrio(L, 'a', [V(-35, 0), V(-16, -6.4), V(-4, 0), V(-16, 6.4)], pr == 2); disco = lambda c, x, y, r, on: vidrio(L, c, [V(x, y) + pol(r, TAU * i / 12) for i in range(12)], on, r)
        for s in (-1, 1): disco('r', 7, s * 8.4, 7.4, pr == 1)
        disco('o', 21, 0, 8.4, True)
    else: vitral_alto(L, lambda u, v: V(u - 50, v), 21, 98, .2 + .3 * (pr == 0), 3, TAU / 8 * t)
    h.lienzo(L.contorno()); return h
def marca_luz_vitral(t, r=25):
    """Corona de vidrios que encierra al enemigo."""
    h = Hoja(r, 6); L = h.lienzo(); L.p(PLOMO, [E(0, 0, r), ('-', E(0, 0, r - 12))], tono=1); L.p(PLOMO, [E(0, 0, r), ('-', E(0, 0, r - 1.5))], tono=3, linea=False)
    for i in range(10): a = TAU * (i + t * 2) / 10; vidrio(L, 'ar'[i % 2], gajo(r - 11, r - 2.4, a, pi / 10 * .9, 's', n=3), (i + int(t * 6)) % 3 == 0)
    for i in range(5): a = -TAU * (i + t) / 5; vidrio(L, 'o', [pol(r - 14, a), pol(r - 9, a - .17), pol(r - 5.4, a), pol(r - 9, a + .17)], True)
    h.lienzo(L.contorno()); return h
def estalla_vitral(k, r=30):
    """El rosetón se enciende y se rompe."""
    h = Hoja(r, 32); u = max(0, (k - .2) / .5); L = h.lienzo()
    if k < .56: d = Hoja(r, 32); M = d.lienzo(); roseton(M, r * (.72 + .2 * min(1, k * 4)), .1 + k, [(.24, .58, 8, 'ao', 'r'), (.6, .94, 12, 'rac', 'p')]); d.lienzo(M.contorno()); pega(h, deshace(d, u * 1.35, lambda x, y: 1 - np.clip(np.hypot(x, y) / r, 0, 1), 3))
    if k < .3: L.p(VID['o'], estrella(0, 0, r * (1.25 - 1.6 * k), r * .3 * (1 - 2 * k), 8, .2), tono=3, linea=False, brilla=True)
    astillas_(L, k, r * 1.35, 13, 5, tam=6.4, cae=16, desde=.08); h.lienzo(L.contorno()); return h
def lanza_vitral(t):
    """Un vidrio largo y afilado que sale disparado."""
    h = Hoja(34, 4); L = h.lienzo(); [L.p(VID['o'], C((x - 11, s * 6), (x, s * 6), .7), tono=3, linea=False, brilla=True) for s in (-1, 1) for x in (-10 - 14 * ((t + (s > 0) * .5) % 1),)]
    vidrio(L, 'a', [V(-30, 0), V(-22, -4.4), V(-8, -5.6), V(-8, 5.6), V(-22, 4.4)], int(t * 4) == 0, 4); vidrio(L, 'r', [V(-8, -5.6), V(7, -6), V(7, 6), V(-8, 5.6)], int(t * 4) == 1, 4); vidrio(L, 'o', [V(-5.6, 0), V(0, -3.6), V(5.2, 0), V(0, 3.6)], True); vidrio(L, 'c', [V(7, -6), V(32, 0), V(7, 6)], int(t * 4) == 2, 4); h.lienzo(L.contorno()); return h


# ═══ Faraón ═══
DORADO_ = R5('341504 a4580c eca81e ffe06c fffbd8'); LAPIS = R5('050a2c 15309a 2c60ea 76aaff dcefff'); TURQ = R5('03262a 098074 1ecaae 8cf6dc eefff9'); CORNA = R5('2e0806 9c2610 ea582a ffa274 ffe8d4'); LINO = R5('3c2c18 a48c5c dcca9c f8eecc fffef4'); AZABACHE = R5('04040c 12142a 272c50 48548a 8ea0d0')
def traza(L, R, pts, g=1., tono=3, brilla=True, **k): L.p(R, [C(a, b, g / 2) for a, b in zip(pts, pts[1:])], linea=False, tono=tono, brilla=brilla, corte=.4, **k)
def jero(L, q, i, R=LAPIS, tono=1, g=1.3, brilla=False):
    """Jeroglífico de unos 11 px de alto: 0 vida, 1 ojo, 2 pájaro, 3 agua, 4 sol, 5 pluma, 6 serpiente, 7 escarabajo."""
    F = lambda *p, gg=g: L.p(R, [C(q(*a), q(*b), gg / 2) for a, b in zip(p, p[1:])], linea=False, tono=tono, brilla=brilla, corte=.38); O = lambda x, y, r, ry=None: L.p(R, red(q, x, y, r, ry), linea=False, tono=tono, brilla=brilla)
    if i == 0: F(*[(2.2 * sin(a), -3.2 - 2.4 * cos(a)) for a in np.linspace(.3, TAU - .3, 9)]); F((-3.4, -.4), (3.4, -.4)); F((0, -.8), (0, 5.4), gg=g * 1.3)
    elif i == 1: F((-4.6, -.6), (-2, -3), (2, -3), (4.8, -.4), (2, 1.4), (-2, 1.4), (-4.6, -.6)); O(0, -.8, 1.3); F((-1, 1.6), (-1.6, 5)); F((1.6, 1.6), (4, 4.6))
    elif i == 2: O(-2.6, -3.4, 1.7); F((-3, -3.4), (-5.4, -2.8)); L.p(R, P(q(-3.6, -2), q(-.6, -2.4), q(5, 2.4), q(1, 2.2), q(-2.6, 1)), linea=False, tono=tono, brilla=brilla); F((-1, 1.6), (-1.4, 5.2), (-3, 5.2)); F((.8, 1.8), (.8, 5.2))
    elif i == 3: [F(*[(-4.8 + 1.6 * j, y + (1 if j % 2 else -1)) for j in range(7)]) for y in (-3, .6, 4.2)]
    elif i == 4: F(*[(3.9 * sin(a), 3.9 * cos(a)) for a in np.linspace(0, TAU, 11)]); O(0, 0, 1.3)
    elif i == 5: L.p(R, P(q(-1, 5.4), q(-2.4, -2), q(-1, -5.4), q(2, -5), q(2.6, -1), q(1, 1.6), q(.4, 5.4)), linea=False, tono=tono, brilla=brilla)
    elif i == 6: F((-5, 3.4), (-2.6, 1), (0, 3.4), (2.4, 1), (2.4, -3), (4.6, -4.6)); O(3, -4, 1.4)
    else: O(0, 1.4, 2.8, 3.4); O(0, -2.6, 1.8, 1.4); [F((s * 2, y), (s * 4.8, y + dy)) for s in (-1, 1) for y, dy in ((-1, -2.4), (1, 0), (3, 2.2))]
def vida(L, q, e, t=0., R=DORADO_):
    """Cruz de la vida: 30 px de alto con e = 1."""
    L.p(R, [red(q, 0, -8.4, 6.2, 7), ('-', red(q, 0, -8.4, 2.9, 3.9)), P(q(-10, -1.6), q(10, -1.6), q(10.6, 2.8), q(-10.6, 2.8)), P(q(-2, 0), q(2, 0), q(3.4, 14.6), q(-3.4, 14.6))], R=3.4 * e, luz=.1, brilla=True); L.p(LAPIS, red(q, 0, .6, 2), tono=2, linea=False, brilla=True)
def ojo_horus(L, q, e, ab=1., R=LAPIS, luz=3):
    """Ojo de Horus que mira hacia +u: unos 52 x 42 px con e = 1. ab: cuánto lo abre."""
    c = lambda *p: curva(*p, 9); T_ = [(c((-22, -11), (0, -22), (24, -9)), 3.6), (c((-20, 1), (0, 1 - 15 * ab), (20, 0)), 3), (c((-20, 1), (0, 1 + 11 * ab), (20, 0)), 2.6), ([V(20, 0), V(28, 1.4)], 2.6), (c((-3, 6 * ab), (-4, 13), (-8, 21)), 3.2), (c((5, 5 * ab), (9, 16), (18, 18)) + c((18, 18), (26, 17), (23, 11)) + [V(19, 11.6)], 2.4)]
    for g, R_, tn, br in ((3, DORADO_, 2, False), (0, R, 1, False)): L.p(R_, [C(q(*a), q(*b), (w + g) / 2 * e) for p, w in T_ for a, b in zip(p, p[1:])], tono=tn, linea=g > 0, brilla=br)
    a_ = [*c((-17, 1), (0, 1 - 12 * ab), (17, 0)), *c((17, 0), (0, 1 + 8.6 * ab), (-17, 1))[1:-1]]; L.p(LINO, P(*[q(*v) for v in a_]), tono=3, linea=False, brilla=True); L.p(CORNA, red(q, 1, .2 - ab, 6 * min(1, ab + .1), 5.6 * ab), tono=luz - 1, linea=False, brilla=True, dentro=LINO); L.p(DORADO_, red(q, 1, .2 - ab, 3.4, 3.4 * ab), tono=luz, linea=False, brilla=True); L.p(INK, red(q, 1, .2 - ab, 1.5, 2 * ab), tono=0, linea=False)
def sol(L, q, e, r, t, rayos=0, R=DORADO_):
    """Disco solar de borde rojo, con rayos si hace falta."""
    for i in range(rayos): a = TAU * (i + 2 * t) / rayos; l = r * (1.66 if i % 2 == 0 else 1.4); L.p(R, P(q(*pol(r * .8, a - .24)), q(*pol(l, a)), q(*pol(r * .8, a + .24))), R=3 * e, luz=.08, brilla=True)
    L.p(CORNA, red(q, 0, 0, r, n=20), tono=2, brilla=True); L.p(CORNA, red(q, 0, 0, r * .84, n=20), tono=3, linea=False, brilla=True); L.p(R, red(q, 0, 0, r * .74, n=18), tono=3, linea=False, brilla=True); L.p(R, red(q, -r * .14, -r * .16, r * .4, n=12), tono=4, linea=False, brilla=True)
LEON = R5('341606 a2602a dea04a ffd48a fff2cc'); GRANITO = R5('2a1210 84463a c27c5e e8b290 fbe0c6')
def plumas_eg(L, q, o, a0, paso, n, l, e, s=1, cierra=1.):
    """Ala egipcia que nace en o: tres filas de plumas de colores. a0: hacia dónde apunta la primera; paso: cuánto se abre cada una; l: largo de la primera."""
    for f, R, tn, g in ((1, LAPIS, 2, 3.6), (.68, CORNA, 2, 3.4), (.44, TURQ, 2, 3.2)):
        for i in range(n - 1, -1, -1):
            a = a0 + s * paso * i * cierra; z = l * f * (1 - .46 * (i / max(1, n - 1)) ** 1.2); d, m = V(cos(a), sin(a)), V(-sin(a), cos(a)) * g * (.8 + .2 * f); L.p(R, P(*[q(*(V(*o) + d * z * u + m * w_)) for u, w_ in ((0, -.7), (.8, -1), (.95, -.72), (1, 0), (.95, .72), (.8, 1), (0, .7))]), tono=tn, brilla=True)
            f == 1 and L.p(DORADO_, [C(q(*(V(*o) + d * z * .72)), q(*(V(*o) + d * z * .93)), .6 * e)], tono=3, linea=False, brilla=True)
    L.p(DORADO_, T([q(*o), q(*(V(*o) + pol(l * .6, a0 - s * .05))), q(*(V(*o) + pol(l * .97, a0)))], 2.6 * e, 1 * e), R=2.4 * e, luz=.1, brilla=True)
def escarabajo(L, q, e, paso=0., alas=0., bola=0.):
    """Escarabajo sagrado visto de arriba, con la cabeza hacia +u: unos 36 x 30 px con e = 1. alas: largo de las alas; bola: radio del sol que empuja."""
    w = lambda f: sin(TAU * (paso + f)); esp = lado_(q)
    for s in (-1, 1):
        for j, (u, a, l) in enumerate(((8, .5, 15), (1, 1.5, 14), (-6, 2.3, 15))): a += .22 * w(j / 3 + (s > 0) * .5); k = V(u, s * 7.4) + pol(l * .55, s * a); p = k + pol(l * .55, s * (a + (.5 if j else -.5))); L.p(DORADO_, [C(q(u, s * 7), q(*k), 1.5 * e, 1.2 * e), C(q(*k), q(*p), 1.2 * e, .8 * e)], R=2 * e, luz=.06)
        alas and plumas_eg(L, q, (1, s * 7), s * (pi / 2 - .24 + .24 * w(0)), .2, 8, alas, e, s)
    if bola: sol(L, lambda u, v: q(u + 18 + bola * .8, v), e, bola, paso, 0)
    L.p(LAPIS, B(q(-16, 0), q(-12.6, -7.8), q(-4, -10.4), q(5, -9), q(6, 0), q(5, 9), q(-4, 10.4), q(-12.6, 7.8)), R=8 * e, luz=.06, brilla=not alas); [L.p(DORADO_, [C(q(5, s * .2), q(-15, s * .2), .55 * e)], tono=3, linea=False, brilla=True) for s in (1,)]; [traza(L, LAPIS, [q(3, s * v), q(-9, s * v * .92)], .9 * e, 1, False, dentro=LAPIS) for s in (-1, 1) for v in (3.4, 6.6)]
    L.p(TURQ, B(q(5, -9), q(9.4, -8), q(12, -4), q(12, 4), q(9.4, 8), q(5, 9), q(6.4, 0)), R=5 * e, luz=.06, brilla=True); L.p(DORADO_, [C(q(5.4, -8.6), q(6.6, 0), .9 * e), C(q(6.6, 0), q(5.4, 8.6), .9 * e)], tono=3, linea=False, brilla=True)
    L.p(DORADO_, P(q(11.4, -5), q(15, -5.6), q(16.6, -3.6), q(18.4, -3.8), q(18.4, -1.2), q(20, 0), q(18.4, 1.2), q(18.4, 3.8), q(16.6, 3.6), q(15, 5.6), q(11.4, 5)), R=4 * e, luz=.04, brilla=True); [L.p(INK, red(q, 14.2, s * 3.4, .9), tono=0, linea=False, corte=.4) for s in (-1, 1)]
def cobra(L, q, e, t, disco=False):
    """Cobra real que se alza hacia +u, de frente: unos 46 px con e = 1."""
    w = lambda f: sin(TAU * (t + f)); c = lambda u, v: q(u, v + 1.5 * w(u * .015) * max(0, u - 6) / 30); g = lambda r: r * e
    L.p(DORADO_, red(c, 1, 0, 3.6, 11.4), R=g(3.6), luz=.02); L.p(DORADO_, red(c, 6.4, 0, 3.4, 8.4), R=g(3.4), luz=.06); L.p(DORADO_, C(c(1, 9), c(-1, 15 + w(.2)), g(2.4), g(.8)), R=g(2), luz=.04)
    L.p(LAPIS, B(c(8, -4), c(15, -6.6), c(22, -11.6), c(30, -11.4), c(36, -5), c(37, 0), c(36, 5), c(30, 11.4), c(22, 11.6), c(15, 6.6), c(8, 4)), R=g(6), luz=.05, brilla=True); L.p(DORADO_, B(c(8, -3.4), c(18, -4.6), c(28, -5), c(35, -3), c(35, 3), c(28, 5), c(18, 4.6), c(8, 3.4)), tono=3, linea=False, brilla=True)
    [traza(L, DORADO_, [c(u, -4.6), c(u + 1, 0), c(u, 4.6)], g(1), 1, False, dentro=DORADO_) for u in (11, 14.6, 18.2, 21.8, 25.4, 29)]; [L.p(CORNA, red(c, 27.4, s * 8, 2.6, 1.9), tono=2, linea=False, brilla=True) for s in (-1, 1)]
    if disco: sol(L, lambda u, v: c(u + 49, v), e, 6.4, t, 0)
    else: traza(L, CORNA, [c(43, 0), c(48, 0), c(51, -2.6)], g(1), 2); traza(L, CORNA, [c(48, 0), c(51, 2.6)], g(1), 2)
    L.p(DORADO_, B(c(33, -4), c(36, -6.2), c(41, -5), c(44.4, -2), c(44.4, 2), c(41, 5), c(36, 6.2), c(33, 4)), R=g(5), luz=.1, brilla=True); [L.p(INK, red(c, 39, s * 3.3, 1.5, 1.2), tono=0, linea=False) for s in (-1, 1)]; [L.p(CORNA, red(c, 39.2, s * 3.3, .8), tono=3, linea=False, brilla=True, corte=.3) for s in (-1, 1)]
def nemes(L, q, e, largo=20, ancho=15):
    """Tocado a rayas, de frente: la cara queda en (0, 0)."""
    F = P(q(-7, -14), q(0, -16), q(7, -14), q(12, -6), q(ancho, 8), q(ancho - 1, largo - 6), q(8.4, largo), q(6, 8), q(-6, 8), q(-8.4, largo), q(-ancho + 1, largo - 6), q(-ancho, 8), q(-12, -6)); L.p(DORADO_, F, tono=3, brilla=True)
    for y in range(-15, largo, 5): L.p(LAPIS, P(q(-20, y + 2 + 3), q(-7, y + 2), q(7, y + 2), q(20, y + 5), q(20, y + 7.4), q(7, y + 4.4), q(-7, y + 4.4), q(-20, y + 7.4)), tono=1, linea=False, dentro=DORADO_)
def cara_faraon(L, q, e, t=0., barba=True):
    """La cara de oro del faraón, de frente: unos 32 px de ancho con el tocado."""
    nemes(L, q, e); barba and L.p(LAPIS, P(q(-2, 9), q(2, 9), q(2.8, 17), q(0, 19), q(-2.8, 17)), R=2.4 * e, luz=.05)
    L.p(DORADO_, B(q(0, -9.4), q(6, -8), q(8, -1), q(6.4, 5.6), q(2.6, 10), q(0, 10.8), q(-2.6, 10), q(-6.4, 5.6), q(-8, -1), q(-6, -8)), R=7 * e, luz=.12, brilla=True); L.p(LAPIS, P(q(-9, -9), q(0, -11.4), q(9, -9), q(8.2, -6), q(0, -8.4), q(-8.2, -6)), tono=2, linea=False, brilla=True)
    for s in (-1, 1): traza(L, LAPIS, [q(s * 1.8, -3.4), q(s * 4.4, -4.6), q(s * 7.4, -3.4)], 1.1 * e, 1, False); L.p(LINO, E(*q(s * 4.1, -.6), 2.2 * e, 1.3 * e), tono=4, linea=False, brilla=True); L.p(INK, E(*q(s * 4.1, -.6), 1.1 * e, 1.3 * e), tono=0, linea=False, corte=.4); traza(L, LAPIS, [q(s * 6, -.4), q(s * 8.6, .4)], 1 * e, 1, False)
    traza(L, DORADO_, [q(0, -1), q(0, 3.2), q(-1, 3.8)], 1 * e, 1, False); traza(L, CORNA, [q(-2.6, 6.2), q(2.6, 6.2)], 1.5 * e, 1, False)
    L.p(DORADO_, [C(q(0, -12), q(0, -18 - .6 * sin(TAU * t)), 2 * e, 1.5 * e)], R=2 * e, luz=.1, brilla=True); L.p(CORNA, red(q, 0, -18.6 - .6 * sin(TAU * t), 1.3), tono=3, linea=False, brilla=True)
def esfinge(L, q, e, t):
    """Esfinge alada que salta hacia +u con la cara hacia el que juega: unos 112 px de la cola a las garras con e = 1."""
    s = sin(TAU * t); w = lambda f: sin(TAU * (t + f)); o = q(0, 0); g = lambda r: r * e; S_, H_ = V(13, 1 - s), V(-23, 2 + s)
    co = [q(*v) for v in (*curva((-30, -2), (-50, 4), (-50, -14 + 3 * w(.2)), 7), *curva((-50, -14 + 3 * w(.2)), (-50, -25), (-41, -25 + 2 * w(.1)), 5)[1:])]; L.p(LEON, T(co, g(2.6), g(1.7)), R=g(2.4)); L.p(CORNA, B(q(-43, -28 + 2 * w(.1)), q(-36, -28 + 2 * w(.1)), q(-32, -24 + 2 * w(.1)), q(-37, -21 + 2 * w(.1)), q(-43, -22 + 2 * w(.1))), R=g(3), luz=.05)
    plumas_eg(L, q, (4, -6), -pi / 2 - .1 + .3 * s, .17, 7, 40, e, -1)
    def pata(o_, a, l, r, tras, lejos):
        k = o_ + pol(l * .5, a); p = k + pol(l * .56, a + (-.55 if tras else .2)); R = [LEON[0], LEON[0], LEON[1], LEON[2], LEON[3]] if lejos else LEON; L.p(R, [C(q(*o_), q(*k), g(r * 1.4), g(r)), C(q(*k), q(*p), g(r), g(r * .8)), E(*q(*(p + V(2, .6))), g(r * 1.15), g(r * .9))], R=g(r), luz=.03)
        L.p(DORADO_, C(q(*lerp(k, p, .5)), q(*lerp(k, p, .66)), g(r * 1.06)), R=g(3), luz=.06); [L.p(LINO, P(q(*(p + V(3.6 + i * .2, -1.6 + 1.8 * i))), q(*(p + V(8, -1 + 2 * i))), q(*(p + V(3.6, -.2 + 1.8 * i)))), tono=3, linea=False) for i in range(3)]
    pata(S_ + V(5, 4), .5 - .25 * s, 27, 4.2, False, True); pata(H_ + V(-4, 4), 2.5 + .25 * s, 27, 4.6, True, True)
    L.p(LEON, [C(q(*H_), q(*S_), g(9.4), g(10.6)), E(*q(*H_), g(10.6), g(10)), E(*q(*(S_ + V(3, -2))), g(11.4), g(12))], R=g(11), luz=.05); [traza(L, LEON, [q(-12 + 7 * i, 4), q(-10 + 7 * i, 10)], g(1), 1, False, dentro=LEON) for i in range(3)]
    pata(S_ + V(3, 5), .34 + .28 * s, 29, 4.6, False, False); pata(H_ + V(-3, 5), 2.72 - .28 * s, 29, 5.2, True, False); plumas_eg(L, q, (8, -4), -pi / 2 - .34 + .34 * s, .18, 9, 46, e, -1)
    C0 = V(25, -16 - s); m = lambda u, v: q(*(C0 + V(u, v) * 1.16)); [L.p(R, B(m(-12, 15 + y), m(0, 21 + y), m(12, 15 + y), m(9, 9 + y), m(-9, 9 + y)), tono=tn, brilla=True) for R, tn, y in ((LAPIS, 2, 3), (CORNA, 2, 1), (TURQ, 2, -1))]; cara_faraon(L, m, 1.16 * e, t)
def halcon(L, q, e, t, disco=True):
    """Cabeza de Ra, el halcón con el sol encima, de perfil hacia +u: unos 50 x 76 px con e = 1."""
    w = lambda f: sin(TAU * (t + f)); g = lambda r: r * e
    if disco: sol(L, lambda u, v: q(u - 1, v - 31), e, 14.5 + .5 * w(0), t, 0); L.p(DORADO_, [C(q(13, -18), q(15, -25 + w(.2)), g(2.2), g(2.6)), C(q(15, -25 + w(.2)), q(18, -26 + w(.2)), g(2.6), g(1.4))], R=g(2.4), luz=.1, brilla=True)
    L.p(DORADO_, P(q(-9, -12), q(-15, -3), q(-20, 14), q(-21, 31), q(-5, 33), q(1, 22), q(2, 8), q(4, -6)), tono=3, brilla=True); [L.p(LAPIS, P(q(-26, y), q(4, y + 4), q(4, y + 6.6), q(-26, y + 2.6)), tono=1, linea=False, dentro=DORADO_) for y in range(-14, 32, 5)]
    for R, y in ((LAPIS, 9), (CORNA, 5), (TURQ, 1)): L.p(R, B(q(-3, 20 + y), q(6, 23 + y), q(15, 20 + y), q(18, 15 + y), q(12, 8), q(0, 8)), tono=2, brilla=True)
    L.p(LINO, B(q(-7, -11), q(1, -16.4), q(10, -14.6), q(17, -8), q(18, 2), q(14, 10), q(6, 14), q(-2, 12), q(-7, 3)), R=g(9), luz=.06); L.p(AZABACHE, B(q(-8, -11), q(1, -17), q(10, -15.2), q(17.4, -9), q(13, -8.2), q(5, -10), q(-2, -7), q(-4, 2), q(-7.6, 3)), R=g(5), luz=.05)
    L.p(DORADO_, B(q(15.4, -8), q(22, -6.4), q(27, -1), q(27.4, 6.4), q(24.4, 9), q(23.6, 4.4), q(19.6, 2.4), q(15.6, 2.4)), R=g(4), luz=.1, brilla=True); traza(L, DORADO_, [q(15.6, 1), q(23, 2.4)], g(1), 1, False); L.p(INK, red(q, 20.4, -3.4, .9), tono=0, linea=False, corte=.4)
    L.p(AZABACHE, [P(q(5, -2), q(9.4, -2), q(8.4, 8.6), q(5.4, 11.4), q(4.8, 6)), C(q(3, -4), q(-4, -1.4), g(1.3), g(.8))], tono=1, linea=False); L.p(AZABACHE, red(q, 8, -5, 4.7), tono=1, linea=False); L.p(CORNA, red(q, 8, -5, 3.5), tono=3, linea=False, brilla=True); L.p(INK, red(q, 8.6, -5, 1.8), tono=0, linea=False); L.d(*q(7.4, -6.6), (255, 255, 255), max(1, int(g(1.6))), max(1, int(g(1.6))), True)
def anubis(L, q, e, t, lanza=True):
    """Guardián con cabeza de chacal que marcha hacia +u: unos 80 px de alto con e = 1, con los pies en v = 0."""
    s = sin(TAU * t); g = lambda r: r * e; y = -abs(s) * 1.6; H = V(0, -34 + y); N = V(3, -56 + y); OSC = [AZABACHE[0], AZABACHE[0], AZABACHE[1], AZABACHE[2], AZABACHE[3]]
    def pierna(f, R):
        k, p = ik(H + V(0, 2), (17 * f, -3 - 5 * max(0, -f * s)), 17, 17, -1); L.p(R, [C(q(*(H + V(0, 2))), q(*k), g(5), g(3.6)), C(q(*k), q(*p), g(3.6), g(2.6)), C(q(*p), q(*(p + V(6, 1.6))), g(2.6), g(1.8))], R=g(4), luz=.05); L.p(DORADO_, C(q(*lerp(k, p, .84)), q(*lerp(k, p, .94)), g(3.1)), R=g(2.6), luz=.08, brilla=True)
    def brazo(mano, R, d): k, p = ik(N + V(d, 6), mano, 13, 13, -1); L.p(R, [C(q(*(N + V(d, 6))), q(*k), g(3.8), g(3)), C(q(*k), q(*p), g(3), g(2.6)), E(*q(*p), g(3))], R=g(3), luz=.06); L.p(DORADO_, C(q(*lerp(N + V(d, 6), k, .5)), q(*lerp(N + V(d, 6), k, .72)), g(3.6)), R=g(3), luz=.08, brilla=True); return p
    pierna(-s if abs(s) > .2 else -.2, OSC); ma, mb = V(16, -42 + y), V(29, -45 + y); lanza and brazo(mb, OSC, 4)
    L.p(AZABACHE, B(q(*(N + V(-8, 3))), q(*(N + V(7, 3))), q(*(N + V(7, 12))), q(*(H + V(5.4, 0))), q(*(H + V(-5, 0))), q(*(N + V(-7.6, 12)))), R=g(7), luz=.06); pierna(s if abs(s) > .2 else .2, AZABACHE)
    L.p(DORADO_, P(q(*(H + V(-6, -3))), q(*(H + V(6, -3))), q(*(H + V(11 + 2 * s, 13))), q(*(H + V(-9 + 2 * s, 14)))), R=g(7), luz=.08, brilla=True); [L.p(LAPIS, P(q(*(H + V(-6.6 - .3 * i, 1 + 3.6 * i))), q(*(H + V(6.6 + .4 * i, .6 + 3.6 * i))), q(*(H + V(7 + .4 * i, 2.2 + 3.6 * i))), q(*(H + V(-7 - .3 * i, 2.6 + 3.6 * i)))), tono=1, linea=False, dentro=DORADO_) for i in range(4)]; L.p(CORNA, P(q(*(H + V(1, -2))), q(*(H + V(6, -2))), q(*(H + V(8 + 2 * s, 11))), q(*(H + V(4 + 2 * s, 11)))), tono=2, brilla=True)
    for R, d in ((LAPIS, 0), (TURQ, 3), (CORNA, 6)): L.p(R, B(q(*(N + V(-9 + d, 0))), q(*(N + V(9 - d, 0))), q(*(N + V(8.6 - d, 7 - d))), q(*(N + V(0, 11 - 1.3 * d))), q(*(N + V(-8.6 + d, 7 - d)))), tono=2, brilla=True)
    C_ = N + V(1, -11); c = lambda u, v: q(*(C_ + V(u, v))); L.p(DORADO_, P(c(-4, -8), c(-9, -2), c(-10, 14), c(-3, 15), c(2, 8), c(3, -6)), tono=3, brilla=True); [L.p(LAPIS, P(c(-13, i), c(4, i + 2), c(4, i + 4.2), c(-13, i + 2.2)), tono=1, linea=False, dentro=DORADO_) for i in range(-9, 16, 4)]
    [L.p(R, P(c(x - 3.4, -6), c(x - 3, -18), c(x - .6, -24), c(x + 2.6, -17), c(x + 3.4, -6)), R=g(3), luz=.05) for x, R in ((3.4, OSC), (-1.4, AZABACHE))]; L.p(CORNA, P(c(-2.4, -8), c(-1.6, -18), c(.4, -15), c(.6, -8)), tono=1, linea=False)
    L.p(AZABACHE, B(c(-5, -5), c(1, -9.4), c(7, -7), c(13, -2.6), c(21, .6), c(21.6, 3.6), c(14, 5), c(7, 6.4), c(0, 6), c(-5, 2)), R=g(6), luz=.09); traza(L, AZABACHE, [c(10, 3), c(20.4, 3)], g(1), 0, False); L.p(INK, red(c, 20.8, 1, 1.4), tono=0, linea=False)
    L.p(DORADO_, P(c(2, -2.6), c(6, -4.8), c(10, -1.8), c(6, -1)), tono=3, linea=False, brilla=True); L.p(INK, red(c, 6.4, -2.6, 1), tono=0, linea=False, corte=.4)
    if lanza:
        a, b = V(-22, -36 + y), V(50, -49 + y); L.p(CORNA, C(q(*a), q(*b), g(1.5)), R=g(1.6)); d = (b - a) / np.hypot(*(b - a)); n = V(-d[1], d[0]); p = lambda u, v: q(*(b + d * u + n * v)); L.p(DORADO_, P(p(-2, -2), p(5, -5.4), p(19, 0), p(5, 5.4), p(-2, 2)), R=g(4), luz=.1, brilla=True); L.p(DORADO_, P(p(2, -.8), p(16, 0), p(2, .8)), tono=4, linea=False, brilla=True); L.p(TURQ, C(p(-5, 0), p(-2, 0), g(2.6)), R=g(2), luz=.06, brilla=True)
    brazo(ma, AZABACHE, -5)
def obelisco(L, q, w, alto, luz=0., t=0.):
    """Obelisco de granito parado sobre v = 0, de medio ancho w, con la punta de oro y jeroglíficos encendidos."""
    z = w * .7; c = alto - w * 1.7; L.p(GRANITO, P(q(-w, 0), q(w * .25, 3), q(z * .25, -c), q(-z, -c - 2)), tono=3); L.p(GRANITO, P(q(w * .25, 3), q(w, 0), q(z, -c - 2), q(z * .25, -c)), tono=1); L.p(DORADO_, P(q(-z, -c - 2), q(z * .25, -c), q(0, -alto)), tono=4 if luz > .5 else 3, brilla=True); L.p(DORADO_, P(q(z * .25, -c), q(z, -c - 2), q(0, -alto)), tono=2, brilla=True)
    n = int(c / 15)
    for i in range(n): y = -c + 9 + 15 * i; f = lerp(z, w, 1 - (-y) / c) / w; on = al(i, 7) < luz; jero(L, lambda u, v: q(-w * .37 * f + u * 1.02, y + v * 1.02 + u * .1), (0, 2, 1, 6, 4, 5, 7, 3)[i % 8], DORADO_ if on else GRANITO, 3 if on else 0, 1.5, on)
    for s, k in ((-1, .86), (-1, -.1)): L.p(DORADO_, [C(q(-w * k if k > 0 else w * .12, -1), q(-z * k if k > 0 else z * .12, -c), .5)], tono=2, linea=False, brilla=luz > .3)
def loto(L, q, e, R=TURQ, R2=DORADO_):
    """Flor de loto que apunta hacia +u: unos 15 px con e = 1."""
    for a, l, g, r in ((1.05, 11, 2.6, R2), (-1.05, 11, 2.6, R2), (.55, 14, 3, R), (-.55, 14, 3, R), (0, 15.4, 3.2, R2)): d, m = V(cos(a), sin(a)), V(-sin(a), cos(a)); L.p(r, B(q(*(m * 1.1)), q(*(d * l * .5 + m * g)), q(*(d * l)), q(*(d * l * .5 - m * g)), q(*(-m * 1.1))), R=2.6 * e, luz=.12, brilla=True)
def colgantes(L, w, d, g, l, paso=8., cs=(LAPIS, TURQ, CORNA, TURQ)):
    """Borde de collar egipcio: gotas de colores que cuelgan a los dos lados de la banda."""
    n = round(w / paso); p = w / n
    for i in range(-n - 2, n + 2):
        x = -w / 2 + p * (i + .5) + d
        for s in (-1, 1): L.p(cs[i % len(cs)], P((x - p * .3, s * g), (x + p * .3, s * g), (x + p * .46, s * (g + l * .62)), (x, s * (g + l)), (x - p * .46, s * (g + l * .62))), tono=2, brilla=True); L.p(DORADO_, E(x, s * (g + l - 1.4), 1.5), tono=3, linea=False, brilla=True)
def banda(L, w, g, borde=3.):
    """El haz del faraón: una lámina de oro encendido entre dos filetes de lapislázuli."""
    a, b = -w / 2 - 2, w / 2 + 2; L.p(LAPIS, P((a, -g - borde), (b, -g - borde), (b, g + borde), (a, g + borde)), tono=1); [L.p(DORADO_, P((a, s * (g + borde - 1)), (b, s * (g + borde - 1)), (b, s * (g + borde)), (a, s * (g + borde))), tono=3, linea=False, brilla=True) for s in (-1, 1)]
    for f, tn in ((1, 2), (.8, 3), (.3, 4)): L.p(DORADO_, P((a, -g * f), (b, -g * f), (b, g * f), (a, g * f)), tono=tn, linea=False, brilla=True)
def haz_faraon(t, nv):
    """Haz de oro con jeroglíficos que corren; en el nivel 3 lleva un collar y escarabajos alados y en el 6, un friso de cobras a cada lado."""
    w, al_ = {1: (64, 44), 2: (80, 68), 3: (114, 116)}[nv]; h = tira(w, al_); d = w * t; L = h.lienzo(); g = {1: 9, 2: 10, 3: 13}[nv]; gl = {1: 1.15, 2: 1.1, 3: 1.5}[nv]
    if nv == 3: p = w / 5; [cobra(L, recto(-w / 2 + p * (i + .5 + (0 if s > 0 else .5) + t), s * (g + 1), s * pi / 2, .77), .77, 1.2 * t + .2 * i, True) for i in range(-2, 6) for s in (-1, 1)]; h.lienzo(L.contorno()); L = h.lienzo()
    if nv == 2: colgantes(L, w, d, g + 2, 9.4, 6.6)
    banda(L, w, g)
    if nv == 2:
        for i in (-1, 0, 1): x = -w / 2 + w * i + d; [jero(L, recto(x + 46 + 17 * j, 0, 0, gl), (4, 1)[j], LAPIS, 1, 1.5) for j in range(2)]
        h.lienzo(L.contorno()); L = h.lienzo(); [escarabajo(L, recto(-w / 2 + w * i + d + 16, 0, 0, .66), .66, t, 31, 7.4) for i in (-1, 0, 1, 2)]
    else: n = 4 if nv == 1 else 5; [jero(L, recto(-w / 2 + w / n * (i + .5) + d, 0, 0, gl), ((0, 2, 1, 6) if nv == 1 else (0, 2, 7, 1, 6))[i % n], LAPIS, 1, 1.5 * gl) for i in range(-n - 1, n + 1)]
    h.lienzo(L.contorno()); return h
def punta_faraon(t, nv):
    """El sol al final del haz; en el nivel 3 le salen rayos dobles y en el 6, alas."""
    r = {1: 19, 2: 27, 3: 41}[nv]; h = Hoja(r, 6); L = h.lienzo(); q = recto()
    if nv == 3: [plumas_eg(L, recto(-6, 0), (0, s * 8), s * (pi / 2 - .12 + .1 * sin(TAU * t)), .16, 9, 35, 1, s) for s in (-1, 1)]; h.lienzo(L.contorno()); L = h.lienzo()
    sol(L, q, 1, {1: 11, 2: 15, 3: 16}[nv], t, {1: 12, 2: 16, 3: 12}[nv]); nv > 1 and jero(L, recto(0, 0, 0, 1.5 if nv == 2 else 1.6), 1, LAPIS, 1, 2)
    h.lienzo(L.contorno()); return h
def prisma_faraon(t, w=64, alto=30):
    """Guirnalda de lotos sobre un hilo de oro."""
    h = tira(w, alto); L = h.lienzo(); [L.p(DORADO_, C((-w / 2 - 2, s * 1.6), (w / 2 + 2, s * 1.6), 1.1), tono=3, brilla=True) for s in (-1, 1)]; p = w / 4
    for i in range(-6, 5): loto(L, recto(-w / 2 + p * i + w * t, 0, 0, .96), .96, *((TURQ, DORADO_) if i % 2 else (LAPIS, CORNA)))
    h.lienzo(L.contorno()); return h
def marca_faraon(t, r=40, ap=.6):
    """Sello del sol grabado en el piso: un anillo de jeroglíficos y rayos de oro."""
    h = Hoja(r, 6); L = h.lienzo(); L.p(LAPIS, E(0, 0, r, r * ap), tono=1); L.p(DORADO_, [E(0, 0, r, r * ap), ('-', E(0, 0, r - 2, (r - 2) * ap))], tono=3, linea=False, brilla=True); L.p(DORADO_, [E(0, 0, r - 11, (r - 11) * ap), ('-', E(0, 0, r - 12.6, (r - 12.6) * ap))], tono=3, linea=False, brilla=True)
    for i in range(8): a = TAU * i / 8; c = pol(r - 6.6, a) * V(1, ap); jero(L, recto(c[0], c[1], 0, .74), i % 4 * 2, DORADO_, 4 if (i - int(t * 8 + .01)) % 4 == 0 else 2, 1.1, True)
    for i in range(12): a = TAU * (i - 2 * t) / 12; z = V(1, ap); l = r - (14 if i % 2 else 18); L.p(DORADO_, P(pol(8, a - .2) * z, pol(l, a) * z, pol(8, a + .2) * z), tono=3 if i % 2 else 2, linea=False, brilla=True)
    L.p(CORNA, E(0, 0, 9, 9 * ap), tono=2, linea=False, brilla=True); L.p(DORADO_, E(0, 0, 7, 7 * ap), tono=4, linea=False, brilla=True); h.lienzo(L.contorno()); return h
def arena_(L, k, r, n, sem=0, R=LEON, o=(0, 0), sube=10, ap=.5, tam=7):
    """Polvo que levanta el golpe: bolas que se abren y se achican."""
    for i in range(n): a = TAU * (i + .5 * al(i, sem)) / n; u = min(1, k * 1.25); z = tam * (.7 + .5 * al(i, sem + 1)) * (1 - u) ** .8; z > .8 and L.p(R, E(*(V(*o) + pol(r * (.35 + .75 * u ** .6), a) * V(1, ap) + V(0, -sube * u * (.4 + al(i, sem + 2)))), z), R=z * .8, luz=.02 - .12 * u)
def pilar_faraon(k, r=40):
    """Un obelisco que cae de punta del cielo, se clava y se deshace en luz."""
    h = pilar(r); baja = max(0, 1 - k / .13); u = max(0, (k - .55) / .45); k > .08 and aro_luz(h, k, r, DORADO_); columna(25, 150, DORADO_, 1 - u, hoja=h)
    if u < .7: d = pilar(r); L = d.lienzo(); obelisco(L, recto(0, 6 - 60 * baja), 14, 124, min(1, k * 2.4)); d.lienzo(L.contorno()); pega(h, deshace(d, u * 1.4, lambda x, y: 1 - np.clip(-y / 120, 0, 1), 5))
    L = h.lienzo(); k > .09 and arena_(L, (k - .09) / .7, r * 1.1, 9, 4, o=(0, 6))
    if k > .5: [jero(L, recto((al(i, 11) - .5) * 44, -10 - 96 * al(i, 12) - 22 * (k - .5), 0, 1.1), i % 8, DORADO_, 3, 1.5, True) for i in range(7) if al(i, 13) > (k - .5) * 1.7]
    h.lienzo(L.contorno()); return h
def origen_faraon(t, nv):
    """De dónde sale el haz: una cruz de la vida, el ojo de Horus y, en el nivel 6, Ra con su sol."""
    h = Hoja({1: 22, 2: 30, 3: 44}[nv], 5); b = sin(TAU * t); L = h.lienzo()
    if nv == 1: vida(L, recto(0, -1 + b, 0, 1.12), 1.12)
    elif nv == 2: ojo_horus(L, recto(-1, 1 + b), 1, 1 if t < .8 else .55)
    else: halcon(L, recto(-1, 6 + b, 0, .94), .94, t)
    h.lienzo(L.contorno()); return h
def chispas_oro(h, t, x0, largo, an, n, R=DORADO_, sem=0, g=1.2):
    L = h.lienzo(); [L.p(R, E(x0 - largo * u, (al(i, sem) - .5) * an, max(.7, g * (1.25 - u))), tono=3 if u < .5 else 2, linea=False, brilla=True) for i in range(n) for u in ((t + al(i, sem + 1)) % 1,)]; h.lienzo(L)
def orbe_faraon(t, nv):
    """Un escarabajo sagrado; en el nivel 3 abre las alas y empuja el sol y en el 6 es una esfinge alada."""
    if nv == 1: h = Hoja(24, 6); chispas_oro(h, t, -14, 12, 20, 6); L = h.lienzo(); escarabajo(L, recto(-1), 1, t)
    elif nv == 2: h = Hoja(42, 6); chispas_oro(h, t, -14, 22, 40, 9, sem=3); L = h.lienzo(); escarabajo(L, recto(-8), 1, t, 32, 9.4)
    else: h = Hoja(56, 6); L = h.lienzo(); esfinge(L, recto(1, 9, 0, .86), .86, t)
    h.lienzo(L.contorno()); return h
def satelite_faraon(t): h = Hoja(13, 4); L = h.lienzo(); vida(L, recto(0, 0, .22 * sin(TAU * t), .68), .68); h.lienzo(L.contorno()); return h
def divide_faraon(t): h = Hoja(22, 5); chispas_oro(h, t, -12, 9, 14, 5); L = h.lienzo(); escarabajo(L, recto(0, 0, 0, .78), .78, t, 15); h.lienzo(L.contorno()); return h
def mano(L, q, e, ab, R=DORADO_):
    """Mano abierta al final de un rayo de Atón."""
    for a, l in ((-.62, 8), (-.24, 10.4), (.1, 10.8), (.42, 9)): L.p(R, C(q(2, a * 6), q(*(V(2, a * 6) + pol(l, a * (.55 + .5 * ab)))), 1.7 * e, 1.3 * e), R=1.8 * e, luz=.1, brilla=True)
    L.p(R, [C(q(0, -2), q(1, 2.6), 3.3 * e, 3.3 * e), C(q(0, 3), q(4, 8.4), 1.8 * e, 1.3 * e)], R=3.2 * e, luz=.1, brilla=True)
def onda_faraon(t, nv):
    """Rayos de Atón que terminan en manos; en el nivel 3 son cobras y en el 6, la guardia de Anubis con sus lanzas."""
    if nv == 1:
        h = Hoja(34, 5); L = h.lienzo(); b = sin(TAU * t); L.p(DORADO_, P((-30, -1.4), (14, -4), (14, 4), (-30, 1.4)), R=4, luz=.06, brilla=True); L.p(DORADO_, P((-26, -.5), (14, -1.5), (14, 1.5), (-26, .5)), tono=4, linea=False, brilla=True); L.p(LAPIS, C((13, -3.4), (13, 3.4), 2), R=2, luz=.05, brilla=True); mano(L, recto(18 + b, 0), 1, .5 + .5 * b)
    elif nv == 2: h = Hoja(34, 6); L = h.lienzo(); cobra(L, recto(-28, 0, 0, 1.06), 1.06, t, False)
    else: h = Hoja(50, 5); L = h.lienzo(); anubis(L, recto(-8, 36, 0, .86), .86, t)
    h.lienzo(L.contorno()); return h
def venda(L, pts, g, claro=3, R=LINO):
    """Tira de lino chata, con la sombra del doblez y un hilo marcado."""
    p = [V(*v) for v in pts]; d = [p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)] for i in range(len(p))]; n = [V(-v[1], v[0]) / (np.hypot(*v) + 1e-6) for v in d]; cinta = lambda a, b: ('p', [v + m * g * a for v, m in zip(p, n)] + [v + m * g * b for v, m in zip(p[::-1], n[::-1])])
    L.p(R, cinta(-1, 1), tono=claro); L.p(R, cinta(.35, 1), tono=claro - 1, linea=False, corte=.4); g > 2 and L.p(R, cinta(-.5, -.2), tono=claro + 1, linea=False, corte=.5)
def marca_luz_faraon(t, r=25):
    """Vendas de momia que se le enroscan al enemigo, con el ojo de Horus en el medio."""
    h = Hoja(r, 14); L = h.lienzo(); w = lambda f: sin(TAU * (t + f))
    def vuelta(y, inc, g, c=3): x = max(6, (r * r - y * y)) ** .5; venda(L, [V(-x + 2 * x * u, y + inc * (2 * u - 1) + 3.4 * sin(pi * u) + .5 * w(y / 40)) for u in np.linspace(0, 1, 8)], g, c)
    for s, y, f in ((1, -19, 0), (-1, 15, .4)): venda(L, [V(s * (r - 9 + 3 * j), y + 2.6 * sin(TAU * (t + f) - j * .9) * (j / 3) - s * j * .9) for j in range(6)], 2.6, 2)
    for y, inc, g, c in ((-10, 9, 3.3, 2), (9, 8, 3.3, 2), (-20, -3, 3.2, 3), (19, 2, 3.2, 3), (-10, -5, 3.4, 3), (9, -6, 3.4, 3)): vuelta(y, inc, g, c)
    h.lienzo(L.contorno()); L = h.lienzo(); ojo_horus(L, recto(-1, 0, 0, .62), .62, 1 if t < .8 else .5); h.lienzo(L.contorno()); return h
def estalla_faraon(k, r=30):
    """Las vendas se cortan y vuelan; en el medio queda el sol un instante."""
    h = Hoja(r, 34); L = h.lienzo(); arena_(L, k, r * .9, 7, 6, tam=5.4, ap=1, sube=4); h.lienzo(L.contorno()); L = h.lienzo()
    if k < .42: e = (1 - k / .42) ** .5; sol(L, recto(0, 0, k), 1, max(3, r * .62 * e), 0, 12)
    for i in range(10):
        a = TAU * (i + .6 * al(i, 2)) / 10; u = k; z = r * (.3 + .95 * u ** .55); g = 3.1 * (1 - u) ** .6; l = 13 + 9 * al(i, 3); c = pol(z, a); w = a + pi / 2 + (2 + 2 * al(i, 4)) * u * (1 if i % 2 else -1)
        if g > .7: venda(L, [c + V(cos(w), sin(w)) * (x - .5) * l + V(-sin(w), cos(w)) * 3.4 * sin(x * 6 + 8 * u + i) + V(0, 13 * u * u) for x in np.linspace(0, 1, 8)], g, 3 - i % 2)
    h.lienzo(L.contorno()); return h
def lanza_faraon(t):
    """Lanza de oro con la punta de sol."""
    h = Hoja(34, 4); chispas_oro(h, t, -22, 12, 8, 4); L = h.lienzo(); L.p(CORNA, C((-30, 0), (12, 0), 1.7), R=2, luz=.02); [L.p(DORADO_, C((x, 0), (x + 3, 0), 2.5), R=2.4, luz=.1, brilla=True) for x in (-28, -12, 2)]; L.p(LAPIS, P((-30, 0), (-24, -5.4), (-16, -5), (-19, 0), (-16, 5), (-24, 5.4)), R=3, luz=.05, brilla=True)
    L.p(TURQ, C((9, 0), (12, 0), 3.2), R=3, luz=.06, brilla=True); L.p(DORADO_, P((12, -3), (18, -7), (33, 0), (18, 7), (12, 3)), R=5, luz=.1, brilla=True); L.p(DORADO_, P((15, -1.4), (30, 0), (15, 1.4)), tono=4, linea=False, brilla=True); h.lienzo(L.contorno()); return h


# ═══ Ovnis ═══
METAL = R5('0c1220 3c4a68 7c90b0 bccce2 f6fbff'); VERDE = R5('04301a 0c9450 38ec8c a0ffcc ecfff6'); PIEL = R5('0a2810 267c34 5ccc48 acf480 ecffd0'); CUPULA = R5('06283a 0e6c8c 34b8d8 9cecfa f2ffff'); ROSA = R5('2a0630 98189a fa46c8 ffa0e8 fff0fc'); VACA = R5('1c1c2a 8488a0 d8dae8 fafaff ffffff'); ROJO = R5('2c060a 98141c ec3c34 ff8c74 ffe2d4'); HOJA_ = R5('0c2410 1c6428 3ca83c 8cdc60 e0ffb0'); TIERRA_ = R5('1e1008 5c3418 94602c cc9850 f4d498')
def cupula(L, q, x, y, r, al_, n=12, R=CUPULA):
    """Cúpula de vidrio apoyada en y."""
    b = ('p', [q(x - r * cos(pi * i / n), y - al_ * sin(pi * i / n)) for i in range(n + 1)] + [q(x + r * .6, y + r * .2), q(x - r * .6, y + r * .2)]); L.p(R, b, tono=2, brilla=True); L.p(R, ('p', [q(x - r * .86 * cos(pi * i / n), y - al_ * .9 * sin(pi * i / n)) for i in range(n + 1)]), tono=1, linea=False, brilla=True); return b
def brillo_cupula(L, q, x, y, r, al_, e, R=CUPULA): L.p(R, T([q(x + r * .74 * cos(a), y + al_ * .8 * sin(a)) for a in (-2.8, -2.5, -2.2, -1.9)], .8 * e, .5 * e), tono=4, linea=False, brilla=True, corte=.4)
def lucecitas(L, q, rx, ry, y, n, t, e, r=1.5, cs=(VERDE, ROSA, DORADO_), vueltas=1):
    """Luces que dan la vuelta al borde del platillo."""
    for i in range(n): a = pi * (i + .5) / n; on = (i + int(t * 3 * vueltas + .01)) % 3; L.p(cs[i % len(cs)], red(q, -rx * cos(a), y + ry * sin(a), r * (1.16 if on == 0 else .9), n=8), tono=3 if on == 0 else 2, linea=False, brilla=True)
def cabeza_m(L, q, e, t=0., mira_=0., ceja=0.):
    """Cabeza de marciano: unos 18 x 20 px con e = 1."""
    w = lambda f: sin(TAU * (t + f))
    for s in (-1, 1): p = [q(s * 3.4, -9), q(s * 5.6, -14), q(s * (7 + .8 * w(.1 * s)), -17)]; L.p(PIEL, T(p, .9 * e, .6 * e), tono=2); L.p(VERDE, E(*p[-1], 1.9 * e), tono=3, linea=False, brilla=True)
    L.p(PIEL, B(q(0, -12), q(6.6, -10.4), q(9.2, -4.6), q(6, 2), q(2, 6.4), q(0, 7), q(-2, 6.4), q(-6, 2), q(-9.2, -4.6), q(-6.6, -10.4)), R=7.4 * e, luz=.06)
    for s in (-1, 1): o = V(s * 4 + mira_, -3.2); a = s * .5; L.p(INK, ('p', [q(*(o + rot(V(2.6 * cos(b), 3.9 * sin(b)), a))) for b in [TAU * j / 12 for j in range(12)]]), tono=0, linea=False); L.p(CUPULA, E(*q(s * 4 + mira_ - .9, -5.2), 1.05 * e), tono=4, linea=False, brilla=True, corte=.3)
    traza(L, PIEL, [q(-1.9 + mira_, 3.4), q(mira_, 4.2), q(1.9 + mira_, 3.4)], 1 * e, 0, False)
def platillo(L, q, e, t, piloto=False, n=7, panza=True):
    """Plato volador: unos 46 x 28 px con e = 1."""
    w = lambda f: sin(TAU * (t + f))
    if panza: L.p(METAL, red(q, 0, 5.4, 12, 5), R=5 * e, luz=-.06); L.p(VERDE, red(q, 0, 8.6, 6.6, 2.3), tono=3, linea=False, brilla=True)
    cupula(L, q, 0, -4, 10.4, 12 if piloto else 10.6)
    if piloto: cabeza_m(L, lambda u, v: q(u * .62, v * .62 - 7.4), .62 * e, t, .5 * w(0)); brillo_cupula(L, q, 0, -4, 10.4, 12, e)
    else: brillo_cupula(L, q, 0, -4, 10.4, 10.6, e); L.p(CUPULA, red(q, 2, -8, 3.4, 3), tono=3, linea=False, brilla=True)
    L.p(METAL, [red(q, 0, 0, 23, 7.2, 24), ('-', red(q, 0, -6.4, 10, 4.6))], R=7 * e, luz=.1); L.p(METAL, [red(q, 0, -1.6, 15.4, 4.2, 20), ('-', red(q, 0, -4.2, 12.6, 3.6, 20))], tono=1, linea=False); lucecitas(L, q, 19.4, 4.4, 1.2, n, t, e)
def nodriza(L, q, e, t):
    """Nave nodriza: unos 108 x 62 px con e = 1."""
    w = lambda f: sin(TAU * (t + f))
    for s in (-1, 1): p = [q(s * 30, -4), q(s * 35, -16), q(s * 38, -25 + w(.2 * s))]; L.p(METAL, T(p, 1.5 * e, .8 * e), R=1.6 * e, luz=.05); L.p(ROSA, E(*p[-1], 2.6 * e), tono=3, brilla=True)
    L.p(METAL, red(q, 0, 15, 27, 9.4, 24), R=8 * e, luz=-.08); [L.p(VERDE, red(q, x, 21 - abs(x) * .06, 6, 2.7), tono=3 if (i + int(t * 3)) % 3 else 4, brilla=True) for i, x in enumerate((-14, 0, 14))]
    cupula(L, q, 0, -13, 16, 19); cabeza_m(L, lambda u, v: q(u * .92, v * .92 - 18), .92 * e, t, .8 * w(0)); brillo_cupula(L, q, 0, -13, 16, 19, e)
    L.p(METAL, [red(q, 0, -9, 23, 7, 24), ('-', red(q, 0, -15.6, 15, 5))], R=6 * e, luz=.1); lucecitas(L, q, 20, 4.2, -8, 7, t, e, 1.4, (DORADO_,))
    L.p(METAL, [red(q, 0, -1, 38, 9.4, 28), ('-', red(q, 0, -8, 23, 6.4, 24))], R=7 * e, luz=.06)
    for i in range(9): a = pi * (i + .5) / 9; x, y = -33 * cos(a), -.4 + 6 * sin(a); L.p(CUPULA, P(q(x - 2.2, y - 2), q(x + 2.2, y - 2), q(x + 2.2, y + 1.8), q(x - 2.2, y + 1.8)), tono=3 if (i + int(t * 4)) % 4 else 4, linea=True, brilla=True)
    L.p(METAL, [red(q, 0, 7, 53, 12, 32), ('-', red(q, 0, -1.4, 38, 9, 28))], R=9 * e, luz=.1); L.p(METAL, [red(q, 0, 5.4, 46, 9.2, 30), ('-', red(q, 0, 2.6, 43, 8.8, 30))], tono=1, linea=False); lucecitas(L, q, 48, 8.6, 8, 11, t, e, 2.2)
def vaca(L, q, e, t, susto=True):
    """Vaca que flota, mirando hacia +u: unos 42 x 28 px con e = 1."""
    w = lambda f: sin(TAU * (t + f)); g = lambda r: r * e
    L.p(VACA, T([q(-13, -4), q(-18, -6 + w(0)), q(-20, -1 + 2 * w(.1))], g(1), g(.7)), R=g(1.2), luz=.04); L.p(INK, E(*q(-20, 0 + 2 * w(.1)), g(1.7)), tono=1)
    for x, f, a in ((-9.6, 0, 2.1), (7, .5, 1.1), (-5.4, .3, 1.8), (10.4, .8, .8)): k = V(x, 5) + pol(5, a + .2 * w(f)); p = k + pol(5, a + .4 * w(f + .1) + (.3 if x < 0 else -.3)); L.p(VACA, [C(q(x, 4), q(*k), g(2.3), g(1.8)), C(q(*k), q(*p), g(1.8), g(1.5))], R=g(2.2), luz=.02 - (.1 if x in (-9.6, 7) else 0)); L.p(INK, E(*q(*p), g(1.9), g(1.7)), tono=1, linea=False)
    L.p(ROSA, red(q, -5, 7, 3.4, 2.4), R=g(2.6), luz=.06); cu = [C(q(-9, -1), q(8, -2), g(7.6), g(7))]; L.p(VACA, cu, R=g(7), luz=.03); [L.p(INK, red(q, x, y, r, r2), tono=1, linea=False, dentro=VACA) for x, y, r, r2 in ((-10, -4, 4.4, 3.4), (-1, 1, 4, 3.4), (5, -6, 3.6, 2.6), (-15, 2, 2.6, 2.4))]
    L.p(VACA, [C(q(10, -4), q(16, -7), g(4.4), g(4.6))], R=g(4.4), luz=.05); [L.p(LINO, T([q(14 + 3 * s, -11), q(14 + 5.4 * s, -13.4), q(14 + 5 * s, -15.6)], g(1.1), g(.5)), tono=3) for s in (-.5, .9)]; L.p(INK, C(q(12.4, -9), q(8.4, -10 + .6 * w(.3)), g(1.8), g(1)), tono=1); L.p(ROSA, red(q, 19.6, -4.6, 3.7, 3.1), R=g(3), luz=.1); [L.p(ROSA, red(q, x, -5.4, .8), tono=0, linea=False, corte=.35) for x in (19, 21.6)]
    L.p(VACA, red(q, 15.4, -8.4, 2.1, 2.5), tono=4, linea=False); L.p(INK, red(q, 15.9, -8.4, 1, 1.3), tono=0, linea=False, corte=.4); susto and L.p(ROJO, red(q, 20, -2.6, 1.4, 1.1), tono=0, linea=False)
def tractor_(L, q, e, t):
    """Tractor levantado por el haz: unos 36 x 28 px con e = 1."""
    g = lambda r: r * e; L.p(ROJO, P(q(-2, -6), q(15, -5), q(17, -2), q(17, 4), q(-2, 5)), R=g(5), luz=.06); L.p(METAL, C(q(11, -5), q(11, -12), g(1.2)), tono=1); L.p(ROJO, P(q(-13, -15), q(0, -15), q(1, -13), q(-13, -13)), tono=2); L.p(CUPULA, P(q(-11, -13), q(-1, -13), q(0, -4), q(-11, -4)), tono=3, brilla=True); L.p(ROJO, P(q(-14, -5), q(1, -5), q(1, 5), q(-14, 5)), R=g(5), luz=.04); L.p(DORADO_, red(q, 16.6, -1, 1.6), tono=4, linea=False, brilla=True)
    for x, y, r in ((-8, 5, 8.6), (12, 7.6, 5.6)):
        L.p(INK, red(q, x, y, r), tono=1); L.p(DORADO_, red(q, x, y, r * .56), tono=2, linea=False); [L.p(INK, C(q(x, y), q(*(V(x, y) + pol(r * .54, a))), g(.7)), tono=1, linea=False, corte=.4) for a in [TAU * (j + t) / 4 for j in range(4)]]
def arbolito(L, q, e, t):
    """Árbol arrancado de raíz: unos 28 x 44 px con e = 1."""
    w = lambda f: sin(TAU * (t + f)); g = lambda r: r * e; [L.p(TIERRA_, T([q(0, 9), q(x * .6, 13), q(x + w(x * .1), 18 - abs(x) * .3)], g(1.6), g(.6)), R=g(1.4), luz=0) for x in (-8, -3, 3, 8)]; L.p(TIERRA_, red(q, 0, 11, 6, 3.6), R=g(3.4), luz=.02); L.p(TIERRA_, C(q(0, 11), q(0, -4), g(2.6), g(2)), R=g(2.6), luz=.04)
    L.p(HOJA_, [red(q, x, y, r) for x, y, r in ((-7, -7, 7), (7, -7, 7), (0, -14, 8.4), (0, -5, 7))], R=g(7), luz=.06); [L.p(ROJO, red(q, x, y, 1.5), tono=2, linea=False, brilla=True) for x, y in ((-6, -5), (4, -11), (7, -4), (-2, -16))]
def marciano(L, q, e, t, pistola=True):
    """Marciano que corre hacia +u con su pistola de rayos: unos 46 px de alto con e = 1, con los pies en v = 0."""
    s = sin(TAU * t); g = lambda r: r * e; y = -abs(s) * 1.8; H = V(0, -13 + y); N = V(1.6, -23 + y)
    def pierna(f, tras): k, p = ik(H, (9 * f, -1.6 - 4 * max(0, -f * s)), 7, 7.4, -1); L.p(PIEL, [C(q(*H), q(*k), g(2.4), g(2)), C(q(*k), q(*p), g(2), g(1.7)), C(q(*p), q(*(p + V(3.4, .8))), g(1.9), g(1.5))], R=g(2.4), luz=-.1 if tras else .03)
    pierna(-s if abs(s) > .2 else -.2, True); k, p = ik(N + V(0, 3), (-7 - 2 * s, -14 + y), 6.6, 6.6, 1); L.p(PIEL, [C(q(*(N + V(0, 3))), q(*k), g(1.8), g(1.5)), C(q(*k), q(*p), g(1.5), g(1.9))], R=g(2), luz=-.08)
    L.p(METAL, B(q(*(N + V(-4.6, 0))), q(*(N + V(4.4, 0))), q(*(H + V(4.4, 1))), q(*(H + V(0, 2.6))), q(*(H + V(-4.4, 1)))), R=g(5), luz=.06); L.p(ROSA, C(q(*(H + V(-4, -1))), q(*(H + V(4, -1))), g(1)), tono=2, linea=False, brilla=True); pierna(s if abs(s) > .2 else .2, False); cabeza_m(L, lambda u, v: q(u * 1.1 + N[0] + 1.4, v * 1.1 + N[1] - 7), 1.1 * e, t, .8)
    if pistola:
        m = V(14, -20 + y); k, p = ik(N + V(1, 3.4), m, 7, 7, 1); L.p(PIEL, [C(q(*(N + V(1, 3.4))), q(*k), g(2), g(1.6)), C(q(*k), q(*p), g(1.6), g(2))], R=g(2), luz=.05); f = lambda u, v: q(*(m + V(u, v))); L.p(METAL, P(f(-1.6, 4), f(-1, -2), f(1.8, -2), f(1.2, 4)), tono=1); L.p(ROSA, C(f(0, -3), f(7, -3), g(2.6), g(1.6)), R=g(2.6), luz=.08, brilla=True); [L.p(METAL, C(f(x, -5.6), f(x, -.4), g(.8)), tono=3) for x in (3, 6)]; L.p(VERDE, E(*f(10, -3), g(1.9 + .6 * s)), tono=3, linea=False, brilla=True)
def platillo_arriba(L, q, r, t, n=8):
    """Plato volador visto desde arriba: sirve para cualquier rumbo."""
    L.p(METAL, red(q, 0, 0, r, n=24), R=r * .5, luz=.06); L.p(METAL, [red(q, 0, 0, r * .9, n=24), ('-', red(q, 0, 0, r * .66, n=20))], tono=1, linea=False); L.p(CUPULA, red(q, 0, 0, r * .48, n=16), R=r * .4, luz=.08, brilla=True); L.p(CUPULA, red(q, -r * .16, -r * .18, r * .13, n=8), tono=4, linea=False, brilla=True)
    for i in range(n): a = TAU * i / n; on = (i + int(t * n + .01)) % 4 == 0; L.p((VERDE, ROSA, DORADO_, CUPULA)[i % 4], red(q, *pol(r * .78, a), r * (.14 if on else .1), n=8), tono=3 if on else 2, linea=False, brilla=True)
def arco(L, x, y, rx, ry, g, lado, R=VERDE, tono=3, ap=True):
    """Mitad de un aro visto de canto. lado: 1, la de adelante; -1, la de atrás."""
    L.p(R, T([(x + lado * rx * cos(a), y + ry * sin(a)) if ap else (x + ry * sin(a), y + lado * rx * cos(a)) for a in np.linspace(-pi / 2, pi / 2, 13)], g, g), tono=tono, linea=False, brilla=True, corte=.4)
def haz_ovni(t, nv):
    """Haz tractor con aros de luz; en el nivel 3 se lleva una vaca y en el 6, también un tractor y un árbol, con dos platillos de escolta."""
    w, al_ = {1: (64, 44), 2: (80, 68), 3: (114, 116)}[nv]; g = {1: 12, 2: 20, 3: 26}[nv]; h = tira(w, al_); n = {1: 4, 2: 5, 3: 6}[nv]; p = w / n; v = {1: 2, 2: 4, 3: 5}[nv]; L = h.lienzo(); a, b = -w / 2 - 2, w / 2 + 2; xs = [-w / 2 + p * (i + v * t) for i in range(-v - 1, n + 2)]
    for f, tn, c in ((1, 1, 110), (.74, 2, 96), (.4, 3, 92)): L.p(VERDE, P((a, -g * f), (b, -g * f), (b, g * f), (a, g * f)), tono=tn, linea=False, alfa=c)
    for s in (-1, 1): L.p(VERDE, C((a, s * g), (b, s * g), 1.5), tono=1); L.p(VERDE, C((a, s * g), (b, s * g), .9), tono=3, linea=False, brilla=True)
    h.lienzo(L); L = h.lienzo(); [arco(L, x, 0, g * .3, g, .8, -1, tono=2) for x in xs]; h.lienzo(L); L = h.lienzo(); m = lambda f, i: recto(-w / 2 + w * (f + i - t), 1.6 * sin(TAU * (t + f)), .2 * sin(TAU * (t + f)) - .1)
    if nv == 1: [L.p(TIERRA_, P(*[q(*pol(z * (.8 + .4 * al(j, 3 + k)), TAU * j / 6)) for j in range(6)]), R=2, luz=.05) for i in (0, 1) for k, (f, y, z) in enumerate(((.1, -4, 2.6), (.38, 4, 3.2), (.62, -2, 2.2), (.86, 5, 2.6))) for q in (recto(-w / 2 + w * (f + i - t), y),)]
    elif nv == 2: [vaca(L, lambda u, v, q=m(.5, i): q(u * .82, v * .82 + 1), .82, t) for i in (-1, 0, 1)]
    else: [f_(L, lambda u, v, q=m(f, i): q(u * e, v * e + y), e, t) for i in (-1, 0, 1, 2) for f_, f, e, y in ((vaca, .17, .88, 1), (tractor_, .5, .94, 0), (lambda L, q, e, t: arbolito(L, lambda u, v: q(-v, u), e, t), .84, .9, 0))]
    h.lienzo(L.contorno()); L = h.lienzo(); [arco(L, x, 0, g * .3, g, 1.1, 1) for x in xs]; h.lienzo(L)
    if nv == 3: L = h.lienzo(); [platillo_arriba(L, recto(-w / 2 + w * (i + (.25 if s > 0 else .75) + t), s * 43), 13, t) for i in (-2, -1, 0, 1) for s in (-1, 1)]; [L.p(VERDE, C((x - 21 - 7 * j, s * 43), (x - 17 - 7 * j, s * 43), 1.2 - .3 * j), tono=3 - j, linea=False, brilla=True) for i in (-2, -1, 0, 1, 2) for s in (-1, 1) for x in (-w / 2 + w * (i + (.25 if s > 0 else .75) + t),) for j in range(2)]; h.lienzo(L.contorno())
    return h
def cultivo(L, r, t, nv, ap=1., velo=120):
    """Círculo de cultivo dibujado con luz."""
    G = TAU * t; z = V(1, ap); velo and L.p(VERDE, E(0, 0, r, r * ap), tono=1, linea=False, alfa=velo); aro = lambda c, a, g, tn=3: L.p(VERDE, [E(*c, a, a * ap), ('-', E(*c, a - g, (a - g) * ap))] if a > g + .6 else E(*c, a, a * ap), tono=tn, linea=False, brilla=True)
    if nv == 1: aro((0, 0), r, 2.4); aro((0, 0), r * .62, 1.8, 2); [L.p(VERDE, E(*(pol(r * .81, TAU * i / 6 + G / 6) * z), 2, 2 * ap), tono=4, linea=False, brilla=True) for i in range(6)]; L.p(VERDE, E(0, 0, r * .28, r * .28 * ap), tono=3, linea=False, brilla=True); return
    aro((0, 0), r, 2.2, 2)
    if nv == 2:
        aro((0, 0), r * .9, 1.2)
        for i in range(6): c = pol(r * .6, TAU * i / 6 + G / 3) * z; L.p(VERDE, C((0, 0), c, 1), tono=2, linea=False, brilla=True); L.p(VERDE, E(*c, r * .17, r * .17 * ap), tono=3 if i % 2 else 4, linea=False, brilla=True)
        aro((0, 0), r * .34, 2); L.p(VERDE, E(0, 0, r * .17, r * .17 * ap), tono=4, linea=False, brilla=True); return
    for j in range(3):
        for i in range(7): a = TAU * j / 3 + G / 3 + i * .36; c = pol(r * (.2 + .105 * i), a) * z; u = r * (.15 - .014 * i); L.p(VERDE, E(*c, u, u * ap), tono=4 if (i - int(t * 6)) % 3 == 0 else 3, linea=False, brilla=True); i > 1 and [L.p(VERDE, E(*(c + pol(u * 1.7, a + s * 1.2) * z), u * .34, u * .34 * ap), tono=2, linea=False, brilla=True) for s in (-1, 1)]
    L.p(VERDE, E(0, 0, r * .15, r * .15 * ap), tono=4, linea=False, brilla=True)
def punta_ovni(t, nv): r = {1: 18, 2: 27, 3: 40}[nv]; h = Hoja(r, 5); L = h.lienzo(); cultivo(L, r, t, nv); h.lienzo(L); return h
def prisma_ovni(t, w=64, alto=30):
    """Dos rayos láser que se trenzan."""
    h = tira(w, alto); f = lambda x, s: (x, s * 7 * sin(TAU * (2 * x / w - 2 * t))); xs = np.linspace(-w / 2 - 4, w / 2 + 4, 41)
    for s, R in ((-1, ROSA), (1, VERDE)): L = h.lienzo(); p = [f(x, s) for x in xs]; L.p(R, T(p, 2.7, 2.7), tono=1); L.p(R, T(p, 2.1, 2.1), tono=2, linea=False, brilla=True); L.p(R, T(p, 1.1, 1.1), tono=4, linea=False, brilla=True); h.lienzo(L)
    return h
def marca_ovni(t, r=40, ap=.6):
    """Pista de aterrizaje: un círculo de cultivo encendido, con luces que corren por el borde."""
    h = Hoja(r, 6); L = h.lienzo(); cultivo(L, r * .8, t, 3, ap, 0); L.p(VERDE, [E(0, 0, r, r * ap), ('-', E(0, 0, r - 5.4, (r - 5.4) * ap))], tono=1, linea=False, alfa=170)
    for i in range(12): a = TAU * i / 12; on = (i - int(t * 6 + .01)) % 3 == 0; L.p(DORADO_ if on else ROSA, E(*(pol(r - 2.6, a) * V(1, ap)), 2.3 if on else 1.6, 1.8 if on else 1.3), tono=4 if on else 2, linea=False, brilla=True)
    h.lienzo(L); return h
def cono(h, y0, w0, y1, w1, R=VERDE, g=1., x=0., ap=.36):
    """Luz que cae del platillo, abierta abajo."""
    L = h.lienzo()
    for f, tn, a in ((1, 1, 110), (.72, 2, 105), (.38, 3, 120)):
        z0, z1 = w0 * f * g, w1 * f * g; z1 > .8 and L.p(R, P((x - z0, y0), (x + z0, y0), (x + z1, y1), *[(x + z1 * cos(b), y1 + z1 * ap * sin(b)) for b in np.linspace(.2, pi - .2, 9)], (x - z1, y1)), tono=tn, linea=False, alfa=a)
    [L.p(R, C((x + s * w0 * g, y0), (x + s * w1 * g, y1), .7), tono=3, linea=False, brilla=True) for s in (-1, 1) if g > .2]; h.lienzo(L)
def pasto(L, k, n, sem, x0, y0, sube, e=1.):
    """Piedras y matas que se van flotando."""
    for i in range(n):
        u = k * 1.7 - .6 * al(i, sem)
        if 0 < u < 1: q = recto(x0 * 2 * (al(i, sem + 1) - .5) * (1 - .6 * u), y0 - sube * u, 5 * u * (1 if i % 2 else -1), e * (1 - .4 * u)); L.p(TIERRA_, P(*[q(*pol(3.4 * (.8 + .5 * al(j, sem + i)), TAU * j / 6)) for j in range(6)]), R=2.4, luz=.04); i % 2 and [L.p(HOJA_, C(q(d, -2), q(d * 1.9, -6.4), 1, .5), tono=3) for d in (-1.6, 0, 1.6)]
def pilar_ovni(k, r=40):
    """Un platillo baja, prende el haz, se lleva lo que encuentra y sale disparado."""
    h = pilar(r); baja = max(0, 1 - k / .15) ** 1.5; va = max(0, (k - .7) / .28); g = min(1, max(0, k - .04) / .1) * (1 - min(1, max(0, k - .62) / .12)); y = -108 - 40 * baja - 64 * va ** 1.6; x = 26 * va ** 1.6; k > .08 and aro_luz(h, k, r * 1.02, VERDE)
    if g > .02: cono(h, y + 9, 6, 2, 30, g=g)
    if g > .5: L = h.lienzo(); [arco(L, 0, -100 + 104 * f, (1.5 + 9 * f) * g, (5 + 25 * f) * g, 1.1, 1, tono=3, ap=False) for f in [((j / 4 - k * 1.9) % 1) for j in range(4)]]; h.lienzo(L)
    L = h.lienzo(); pasto(L, max(0, k - .1), 11, 5, 22, 0, 92); va < .96 and platillo(L, recto(x, y, .3 * va, 1.12 * (1 - .55 * va)), 1.12 * (1 - .55 * va), k * 2, True)
    if va > .1: [L.p(VERDE, E(x * f, -108 - 64 * f ** 1.6 + 8, 2.4 * (1 - va) + .5), tono=3, linea=False, brilla=True) for f in (va * .35, va * .6, va * .8)]
    h.lienzo(L.contorno()); return h
def origen_ovni(t, nv):
    """La nave de la que sale el haz, más grande en cada nivel."""
    h = Hoja({1: 24, 2: 30, 3: 50}[nv], 5); b = sin(TAU * t); L = h.lienzo(); q = lambda e, y: recto(0, y + b, .04 * b, e)
    if nv == 1: platillo(L, q(1, 2), 1, t)
    elif nv == 2: platillo(L, q(1.26, 5), 1.26, t, True)
    else: nodriza(L, q(.9, 4), .9, t)
    h.lienzo(L.contorno()); return h
def orbe_ovni(t, nv):
    """Un plato volador; en el nivel 3 lo maneja un marciano y en el 6 es la nave nodriza, que se lleva una vaca."""
    b = sin(TAU * t); q = lambda e, y: recto(0, y + b, .07 * b, e)
    if nv == 1: h = Hoja(25, 5); L = h.lienzo(); platillo(L, q(1, 2), 1, t)
    elif nv == 2: h = Hoja(36, 5); cono(h, 13, 7, 24, 11, g=.9 + .1 * b); L = h.lienzo(); platillo(L, q(1.4, 1), 1.4, t, True)
    else: h = Hoja(50, 5); cono(h, 8, 12, 37, 19, g=.94 + .06 * b); L = h.lienzo(); vaca(L, recto(0, 28 - 2 * b, .25 * b, .58), .58, t); h.lienzo(L.contorno()); L = h.lienzo(); nodriza(L, q(.84, -8), .84, t)
    h.lienzo(L.contorno()); return h
def satelite_ovni(t): h = Hoja(13, 4); L = h.lienzo(); vaca(L, recto(0, 0, TAU * t, .56), .56, 2 * t); h.lienzo(L.contorno()); return h
def divide_ovni(t): h = Hoja(20, 4); L = h.lienzo(); platillo(L, recto(0, 2 + sin(TAU * t), .1 * sin(TAU * t), .78), .78, t, n=5); h.lienzo(L.contorno()); return h
def onda_ovni(t, nv):
    """Marcianos que salen corriendo; en el nivel 3 son platillos y en el 6, platillos con su haz y una vaca cada uno."""
    b = sin(TAU * t)
    if nv == 1: h = Hoja(26, 5); L = h.lienzo(); marciano(L, recto(-2, 20, 0, .9), .9, t)
    elif nv == 2: h = Hoja(28, 5); cono(h, 8, 7, 20, 12, g=.9 + .1 * b); L = h.lienzo(); platillo(L, recto(0, b, 0, 1.14), 1.14, t)
    else: h = Hoja(44, 6); cono(h, -6, 9, 31, 21, g=.94 + .06 * b); L = h.lienzo(); vaca(L, recto(0, 20 - 3 * b, .2 * b, .84), .84, t); h.lienzo(L.contorno()); L = h.lienzo(); [arco(L, 0, -4 + 34 * f, 1.5 + 5 * f, 9 + 12 * f, .9, 1, ap=False) for f in [((j / 2 - t) % 1) for j in range(2)]]; h.lienzo(L); L = h.lienzo(); platillo(L, recto(0, -17 + b, 0, 1.36), 1.36, t, True)
    h.lienzo(L.contorno()); return h
def marca_luz_ovni(t, r=27):
    """Un platillo chico que se le planta encima al enemigo y lo tiene en la mira de su haz."""
    h = Hoja(r, 6, 4); b = sin(TAU * t); cono(h, -19, 5, 19, 19, g=.95 + .05 * b); L = h.lienzo(); [arco(L, 0, -18 + 38 * f, 1 + 6 * f, 5 + 14 * f, 1, 1, ap=False) for f in [((j / 3 - t) % 1) for j in range(3)]]; h.lienzo(L); L = h.lienzo(); platillo(L, recto(0, -24 + b, .06 * b, .82), .82, t, n=5); h.lienzo(L.contorno()); return h
def estalla_ovni(k, r=30):
    """El platillo se lleva lo que puede y desaparece en un parpadeo."""
    h = Hoja(r, 36); va = max(0, (k - .3) / .5); g = 1 - min(1, max(0, k - .26) / .2); y = -22 - 30 * min(1, va) ** 1.4; aro_luz(h, k, r * 1.25, VERDE, 5, 1, 0); g > .02 and cono(h, y + 6, 5, 18, 22, g=g); L = h.lienzo(); pasto(L, k, 9, 3, 20, 14, 46, 1.1)
    if k < .3: L.p(VERDE, estrella(0, 0, r * (1.2 - 2.4 * k), r * .28, 8, .2), tono=3, linea=False, brilla=True)
    if va < .9: platillo(L, recto(0, y, 0, .86 * (1 - .5 * va)), .86 * (1 - .5 * va), k * 2, n=5)
    elif k < .97: L.p(VERDE, estrella(0, -50, 9 * (1.3 - k), 2 * (1.3 - k), 4), tono=4, linea=False, brilla=True)
    h.lienzo(L.contorno()); return h
def lanza_ovni(t):
    """Rayo de pistola láser, con sus aros."""
    h = Hoja(34, 4); L = h.lienzo(); L.p(ROSA, C((-26, 0), (24, 0), 2.6, 5), tono=1); L.p(ROSA, C((-24, 0), (24, 0), 1.8, 4), tono=2, linea=False, brilla=True); L.p(ROSA, C((-16, 0), (25, 0), .8, 2.2), tono=4, linea=False, brilla=True); h.lienzo(L.contorno()); L = h.lienzo()
    for j in range(3): f = (j / 3 + t) % 1; x = 22 - 46 * f; [arco(L, x, 0, 2.4, 8 - 4 * f, 1.1, s, tono=3 if s > 0 else 2) for s in (1,)]
    h.lienzo(L); return h


# ─── Láminas ───
for asp, haz, punta, prisma, suelo, cae, origen in (('vitral', haz_vitral, punta_vitral, prisma_vitral, marca_vitral, pilar_vitral, None), ('faraon', haz_faraon, punta_faraon, prisma_faraon, marca_faraon, pilar_faraon, origen_faraon), ('ovnis', haz_ovni, punta_ovni, prisma_ovni, marca_ovni, pilar_ovni, origen_ovni)):
    f = f'rayo_sagrado-{asp}'
    for nv, s in NV.items():
        anota(f + s, ya(haz, nv), 12 if asp == 'ovnis' and nv > 1 else 6, 16, tramo=1); anota(f'{f}{s}_punta', ya(punta, nv), 8, 14)
        if origen: anota(f'{f}{s}_origen', ya(origen, nv), 6, 10, lejos={1: 26, 2: 30, 3: 34}[nv], **(dict(derecho=1) if asp == 'ovnis' else dict(mira=.12)))
    anota(f + '_prisma', ya(prisma), 6, 16, tramo=1, ancho=24); anota(f + '_pilares', ya(suelo), 8, 14, r=40); anota(f + '_pilares_golpe', ya(cae), 11, 20, True, r=40)
for asp, vuela, sat, div, me in (('vitral', orbe_vitral, satelite_vitral, divide_vitral, {2: dict(mira=.5), 3: dict(derecho=1)}), ('faraon', orbe_faraon, satelite_faraon, divide_faraon, {3: dict(mira=.35)}), ('ovnis', orbe_ovni, satelite_ovni, divide_ovni, {1: dict(derecho=1), 2: dict(derecho=1), 3: dict(derecho=1)})):
    f = f'orbe_luz-{asp}'
    for nv, s in NV.items(): anota(f + s, ya(vuela, nv), 8, 12, lum=.2, **me.get(nv, {}))
    anota(f + '_satelites', ya(sat), 8, 12); anota(f + '_divide', ya(div), 6, 14)
for asp, onda_, marca, estalla, lanza, me in (('vitral', onda_vitral, marca_luz_vitral, estalla_vitral, lanza_vitral, {nv: dict(forma='radial', paso=p) for nv, p in ((1, 38), (2, 42), (3, 42))}),
        ('faraon', onda_faraon, marca_luz_faraon, estalla_faraon, lanza_faraon, {1: dict(forma='radial', paso=34), 2: dict(forma='radial', paso=36), 3: dict(forma='pie', paso=54, mira=.12)}), ('ovnis', onda_ovni, marca_luz_ovni, estalla_ovni, lanza_ovni, {1: dict(forma='pie', paso=38, mira=.12), 2: dict(forma='pie', paso=54), 3: dict(forma='pie', paso=64)})):
    f = f'destello-{asp}'
    for nv, s in NV.items(): anota(f + s, ya(onda_, nv), 6, 12, **me[nv])
    anota(f + '_marca', ya(marca), 6, 10); anota(f + '_marca_golpe', ya(estalla), 8, 18, True, r=30); anota(f + '_lanzas', ya(lanza), 4, 16)
