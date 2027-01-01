"""Aspectos de la Bola de fuego y el Meteoro: Cadena al rojo, Remolino y Dragones, los mismos temas del anillo y con su
mismo fuego (ver anillos.py). Qué lámina lleva cada dibujo está al final.

Lo que vuela mira a la derecha y lo que cae viene de arriba a la derecha. t = fase del ciclo 0..1; k = avance 0..1."""
from aspectos import *


CAE = 2.005  # hacia dónde cae un meteoro: abajo y un poco a la izquierda
QUE = R5('1a0c10 2a1416 4a2018 6e2c14 9a3e14'); HOYO = R5('0e0608 1a0c0e 2e1412 4a1c14 6a2a18')


# ─── Fuego ───
def cola(c, t, r, L, n, sem=0, an=1., x0=0., inc=.35, a=0.):
    """Llamas que quedan atrás de algo que vuela hacia `a`: nacen en todo su alto (radio r) y se juntan en punta."""
    for i in range(n):
        u = (t + al(i, sem + 3)) % 1; v = min(1, u * 5) * (1 - u) ** .5; y = (al(i, sem + 1) - .5) * 2 * r * (1 - .6 * u); x = x0 - L * .6 * u * (.55 + .6 * al(i, sem + 2)); d = rot((-1, (al(i, sem + 4) - .5) * inc - y / max(r, 1) * .22), a)
        c.lengua(*rot((x, y), a), *d, L * .42 * (.5 + .6 * al(i, sem + 5)) * v ** .5, r * (.34 + .24 * al(i, sem + 6)) * v * an, 1., r * .35 * sin(TAU * (t + al(i, sem + 7))))
def apaga(k, a=.42, b=.5): return 1 if k < a else max(0, 1 - (k - a) / b)
def llamarada(c, k, r, n, sem=0, w=1., l=1., tuerce=0., hueco=.5):
    """Corona de lenguas que salen del centro, se abren y se apagan. tuerce: cuánto se peinan hacia un costado."""
    e = min(1, .36 + 1.9 * k); g = apaga(k)
    for i in range(n):
        a = TAU * (i + .6 * al(i, sem + 1)) / n + tuerce * k; d = r * e * (.14 + hueco * (1 - g)); b = a + tuerce * .7
        c.lengua(cos(a) * d, sin(a) * d, cos(b), sin(b), r * e * .74 * l * (.62 + .5 * al(i, sem + 2)) * (.25 + .75 * g), r * .15 * w * (.75 + .5 * al(i, sem + 3)) * g ** .6, 1., r * .16 * (al(i, sem + 4) - .5) + tuerce * r * .08)
    if k < .5: c.bola(0, 0, r * e * (.5 - .56 * k), 1.28 - .9 * k)
def humareda(h, k, r, n=12, sem=0, giro=0.):
    """Humo que queda cuando se apaga el fuego y se va deshaciendo."""
    if k < .26: return
    c = Campo(h); u = (k - .26) / .74
    for i in range(n): a = TAU * (i + .5 * al(i, sem + 11)) / n + giro * u; d = r * (.34 + .42 * k) * (.75 + .4 * al(i, sem + 12)); c.bola(cos(a) * d, sin(a) * d * .92 - r * .22 * u, r * (.33 + .12 * al(i, sem + 13)), 1.)
    d, a = c.polar(); X, Y = d * np.cos(a), d * np.sin(a) + r * .3 * u; z = .2 + 24 / r; F = c.F ** (1 / 3); c.F = np.where(F > .1, np.clip(F - .95 * u ** 1.6 + .55 * u * ruido(X * z, Y * z, sem), 0, 2), 0) ** 3
    h.calor(c, HUMO, (.2, .55, .86, 1.15), 235, 14, False)
def restos(h, k, r, n, sem=0, P_=VIVO, tam=2.):
    """Brasas que salen disparadas y caen."""
    L = h.lienzo()
    for i in range(n): a = TAU * (i + .7 * al(i, sem + 21)) / n; d = r * (.3 + .78 * k ** .8) * (.7 + .42 * al(i, sem + 22)); z = tam * (1.15 - k) + .6; L.d(cos(a) * d, sin(a) * d + r * .16 * k * k, P_[4 if k < .35 else 3 if k < .7 else 2], *(max(1, int(round(z * (.7 + .6 * al(i, sem + 23))))),) * 2, True)
    h.lienzo(L)
def tierra(h, r, Q=QUE, sem=4, n=22, tex=.4, ap=1., dy=0.):
    """Mancha irregular de tierra quemada."""
    L = h.lienzo(); L.p(Q, B(*[pol(r * (.94 + .1 * (al(i, sem) - .5) * 2), TAU * i / n) * V(1, ap) + V(0, dy) for i in range(n)], n=3), R=7, tex=tex, linea=False, alfa=230); h.lienzo(L)
def fogatas(h, t, r, n, alto, sem=0, P_=FUEGO, r0=0.):
    """Llamas sueltas que arden sobre una zona."""
    c = Campo(h)
    for i in range(n):
        a = i * 2.4 + sem; d = lerp(r0, r, ((i + .5) / n) ** .5); x, y = cos(a) * d, sin(a) * d * .92
        for j in range(5): u = (t + al(i * 7 + j, sem + 3)) % 1; v = min(1, u * 5) * (1 - u) ** .45; c.lengua(x + (al(i * 7 + j, sem + 1) - .5) * 7, y + 3 - alto * .4 * u, .2 * sin(TAU * (t + al(i * 7 + j, 6))), -1, alto * (.5 + .5 * al(i * 7 + j, sem + 2)) * v ** .5, (2.6 + 1.6 * al(j, sem + 5)) * v, 1., 3 * sin(TAU * (t + al(i * 7 + j, 7))))
    h.calor(c, P_, (.16, .44, .78, 1.1)); h.pavesas(t, r * .7, 6, alto * 1.5, P_, sem)


# ─── Cadena al rojo ───
def eslabones(L, pts, e, cal, cerrada=False):
    """Cadena que pasa por `pts` (separados 15,2 × e): los de frente y, encima, los de canto que los enganchan. cal(i): cuánto arde cada uno."""
    pts = [np.asarray(p, float) for p in pts]; n = len(pts); vec = (lambda i: pts[(i + 1) % n] - pts[i - 1]) if cerrada else (lambda i: pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)])
    for cara in (0, 1):
        for i in range(cara, n, 2):
            d = vec(i); eslabon(L, pts[i], d / max(np.hypot(*d), 1e-6), e, cal(i), cara)
def eslabon(L, m, u, e, k, canto=False):
    Q = ROJO if k > .4 else FRIO; luz = -.12 + .34 * k
    if canto: L.p(Q, C(m - u * 8.4 * e, m + u * 8.4 * e, 2.7 * e), R=2.6 * e, luz=luz + .12, brilla=k > .25)
    else: L.p(Q, [C(m - u * 5.6 * e, m + u * 5.6 * e, 7.4 * e), ('-', C(m - u * 5.6 * e, m + u * 5.6 * e, 3.3 * e))], R=2.2 * e, luz=luz, brilla=k > .25)
def maza(L, o, r, n, giro, pua, calor=.5):
    """Bola de hierro al rojo con n pinchos."""
    o = V(*o); q = lambda R, a: pol(R, a, o)
    L.p(FRIO, [P(q(r * .78, a - .3), q(r + pua, a), q(r * .78, a + .3)) for a in (giro + TAU * i / n for i in range(n))], R=r * .22, luz=.2)
    L.p(ROJO, E(*o, r), R=r, luz=.02 + .1 * calor, tex=.22, brilla=True)
    for i in range(3): a = giro + TAU * i / 3 + .5; L.p(FRIO, E(*q(r * .52, a), r * .2), R=r * .2, luz=.25)
    L.p(CAL, E(*(o + V(r * .3, -r * .36)), r * .3, r * .2, .6), linea=False, tono=4, brilla=True)
def bola_cadena(t, nv):
    """Bola de hierro con pinchos que arrastra su cadena."""
    r = {1: 8, 2: 9.6, 3: 12}[nv]; e = {1: .5, 2: .56, 3: .64}[nv]; n = {1: 4, 2: 5, 3: 6}[nv]; h = Hoja(90, 8); c = Campo(h); P_ = RAMPA[nv]
    cola(c, t, r * 1.1, {1: 30, 2: 42, 3: 58}[nv], {1: 16, 2: 22, 3: 30}[nv]); c.lengua(0, 0, -1, 0, r * 2, r * 1.25); h.calor(c, P_, (.16, .46, .84, 1.2)); L = h.lienzo()
    for s in ((0,) if nv < 3 else (-1, 1)):
        pts = [(-r - 4.5 * e - 15.2 * e * i, s * (2 + 5.5 * min(1, i / 2)) + (1.2 + 1.1 * i) * sin(TAU * (t - i * .16) + s * .8)) for i in range(n)]; eslabones(L, pts, e, lambda i: 1 - i / n)
        if nv == 3: maza(L, V(*pts[-1]) + V(-9 * e, 0), 4.2, 6, TAU * t / 6, 3, 0)
    maza(L, (0, 0), r, 8, TAU * t / 8, {1: 4.4, 2: 6, 3: 8}[nv], .5); h.lienzo(L.contorno()); h.chispas(t, 5 + 3 * nv, -r, {1: 30, 2: 42, 3: 56}[nv], r * 1.5, P_); return h
def cae_cadena(t, nv):
    """Maza gigante que cae colgada de su cadena."""
    r = {1: 16, 2: 20, 3: 25}[nv]; e = {1: .8, 2: .95, 3: 1.1}[nv]; n = {1: 3, 2: 4, 3: 5}[nv]; h = Hoja(110, 20); c = Campo(h); P_ = RAMPA[nv]; W = lambda x, y: rot((x, y), CAE)
    cola(c, t, r * 1.12, {1: 62, 2: 84, 3: 112}[nv], {1: 30, 2: 38, 3: 48}[nv], a=CAE); c.lengua(0, 0, *W(-1, 0), r * 2.1, r * 1.3); h.calor(c, P_, (.16, .46, .84, 1.2)); L = h.lienzo()
    for s in ((0,) if nv < 3 else (-1, 1)): eslabones(L, [W(-r - 4 * e - 15.2 * e * i, s * (3 + 7 * min(1, i / 2)) + (.8 + .8 * i) * sin(TAU * (t - i * .2) + s)) for i in range(n)], e, lambda i: 1 - .8 * i / n)
    maza(L, (0, 0), r, 10, TAU * t / 10, {1: 8, 2: 11, 3: 14}[nv], .5); h.lienzo(L.contorno()); return h
def estalla_cadena(k, r, nv):
    """La cadena se abre en círculo y los eslabones salen volando."""
    h = Hoja(int(r * 1.3) + 8, 12); P_ = RAMPA[nv]; e = {1: .56, 2: .8, 3: .95}[nv] * (r / {1: 54, 2: 92, 3: 112}[nv]) ** .5; humareda(h, k, r, 11); c = Campo(h); llamarada(c, k, r, 15, 0, 1.05); k < .8 and h.calor(c, P_, (.16, .44, .8, 1.16), limpia=6)
    L = h.lienzo(); R = r * (.3 + .6 * min(1, k * 1.25) ** .7); n = 2 * int(round(TAU * r * .84 / (30.5 * e))); u = max(0, (k - .4) / .6); cal = 1 - k * .95
    for cara in (0, 1):
        for i in range(cara, n, 2):
            if al(i, 5) < u * 1.25 - .2: continue
            a = TAU * i / n + .5 * k; d = R * min(1, .55 + k) + r * .34 * u * al(i, 6); f = u * (al(i, 7) - .5) * 5; z = e * min(1, .5 + k * 1.4) * (1 - .25 * u); eslabon(L, pol(d, a) + V(0, -r * .2 * sin(pi * u) * al(i, 8)), rot((-sin(a), cos(a)), f), z, cal, cara)
    for i in range(8):  # pinchos
        a = TAU * i / 8 + .3; d = r * (.25 + .8 * k ** .7); z = r * .12 * (1.1 - .7 * k); L.p(FRIO, P(pol(d - z, a - .9 * z / max(d, 1)), pol(d + z * 1.3, a), pol(d - z, a + .9 * z / max(d, 1))), R=z * .5, luz=.25 - .2 * k)
    h.lienzo(L.contorno()); restos(h, k, r, 16, 0, P_); return h
def piso_cadena(t, r, hoyo=False):
    """Cadena al rojo tirada en círculo sobre la tierra quemada. En el cráter, la maza queda clavada en el medio."""
    h = Hoja(int(r) + 18, 14, 14); e = .58 if hoyo else .46; tierra(h, r); R = r * (.78 if hoyo else .74); n = 2 * int(round(TAU * R / (30.5 * e))); pulso = lambda i: .5 + .5 * sin(TAU * (2 * i / n - t))
    if hoyo: tierra(h, r * .62, HOYO, 7, 16, .2, .92)
    fogatas(h, t, r * .56, 7 if hoyo else 9, 17 if hoyo else 15, 1, r0=r * (.3 if hoyo else 0)); L = h.lienzo(); eslabones(L, [pol(R * (1 + .05 * sin(i * 1.7)), TAU * i / n) * V(1, .95) for i in range(n)], e, pulso, True)
    if hoyo: maza(L, (0, 3), 15, 10, .2, 8, .5 + .5 * sin(TAU * t)); L.p(HOYO, B((-19, 12), (-10, 15), (0, 13), (11, 15), (19, 12), (16, 21), (0, 24), (-16, 21)), R=5, luz=.1)
    h.lienzo(L.contorno()); return h
def resto_cadena(t):
    """Pedazo que salta: una maza chica con su eslabón."""
    h = Hoja(40, 8); c = Campo(h); [c.lengua(*pol(5, a), cos(a + .5), sin(a + .5), 11 + 2 * sin(TAU * (t + i / 3)), 4.4, 1.) for i, a in enumerate((.4, .4 + TAU / 3, .4 + 2 * TAU / 3))]; h.calor(c, FUEGO, (.16, .44, .8, 1.2)); L = h.lienzo()
    eslabon(L, V(-14, 0), V(1, 0), .56, .7); maza(L, (0, 0), 7.4, 8, 0, 4.4, .5 + .5 * sin(TAU * t)); h.lienzo(L.contorno()); return h


# ─── Remolino ───
def aspas(h, t, R, m, giro, largo=1.5, g=.27, hondo=.92, fza=1.08, desg=.35, sem=3, o=(0, 0), filo=.3, pot=1.25):
    """Calor de m hojas de fuego curvas que giran alrededor de `o`, con la punta filosa adelante y la cola hacia el centro."""
    yy, xx = np.mgrid[0:h.h, 0:h.w]; X = xx + .5 - h.ox - o[0]; Y = yy + .5 - h.oy - o[1]; rho, th = np.hypot(X, Y), np.arctan2(Y, X); F = np.zeros(rho.shape); lar = TAU / m * largo
    for i in range(m):
        q = np.minimum(((giro + TAU * i / m - th) % TAU) / lar, 1.); rp = R * (1 - hondo * q ** pot); w = g * R * np.where(q < filo, (q / filo + 1e-6) ** .9, (1 - (q - filo) / (1 - filo)) ** .8) + .3
        f = 1 - np.abs((rho - rp) / w) ** 1.7 + corriente(q * lar * R * .5, (rho - rp) * 1.6, t, 20, sem) * desg * (.35 + .9 * q); F = np.maximum(F, np.where(q < 1, np.clip(f, 0, 1.5) * fza * (1.12 - .5 * q), 0))
    return F ** 3
def rueda(h, t, R, m, nv, P_, giro=2.):
    """Estrella de hojas; con nv 3 suma hojas sueltas por fuera."""
    c = Campo(h); gi = giro * TAU / m * t
    if nv == 3: c.F = aspas(h, t, R * 1.34, m, gi + pi / m, .62, .13, .2, .95, .2, 9, pot=1.)
    c.F = np.maximum(c.F, aspas(h, t, R, m, gi, {1: 1.5, 2: 1.45, 3: 1.5}[nv], {1: .27, 2: .235, 3: .215}[nv])); c.bola(0, 0, R * .3, 1.3); h.calor(c, P_, (.24, .52, .86, 1.12))
def bola_remolino(t, nv):
    """Estrella de hojas de fuego que gira mientras vuela."""
    R = {1: 15, 2: 19.5, 3: 22.5}[nv]; h = Hoja(90, 8); P_ = RAMPA[nv]; Lc = {1: 34, 2: 48, 3: 66}[nv]; c = Campo(h)
    cola(c, t, R * .82, Lc, {1: 18, 2: 26, 3: 36}[nv], 5, .8, -2, .5); h.calor(c, BRASA if nv < 3 else FUEGO, (.2, .46, .8, 1.15)); rueda(h, t, R, nv + 2, nv, P_); h.chispas(t, 5 + 3 * nv, -R * .6, Lc, R * .9, P_); return h
def cae_remolino(t, nv):
    """Rueda de hojas de fuego que cae girando."""
    R = {1: 25, 2: 31, 3: 35}[nv]; h = Hoja(120, 20); P_ = RAMPA[nv]; c = Campo(h); cola(c, t, R * .86, {1: 66, 2: 90, 3: 120}[nv], {1: 34, 2: 44, 3: 56}[nv], 5, .85, -2, .5, CAE)
    h.calor(c, BRASA if nv < 3 else FUEGO, (.2, .46, .8, 1.15)); rueda(h, t, R, nv + 2, nv, P_); return h
def estalla_remolino(k, r, nv):
    """Las hojas se abren girando, se sueltan del centro y se afinan."""
    h = Hoja(int(r * 1.3) + 8, 12); P_ = RAMPA[nv]; m = {1: 5, 2: 6, 3: 7}[nv]; humareda(h, k, r, 11, 0, 1.2); e = min(1, .34 + 1.5 * k); u = max(0, (k - .34) / .66); gi = 2.6 * k ** .7; d = Campo(h)
    d.F = aspas(h, k, r * e * .96, m, gi - .45, 1.5, .2 * (1 - u) ** .6, .9 - .55 * u, .95, .6, 9); k < .85 and h.calor(d, BRASA, (.22, .46, .8, 1.3), limpia=6); c = Campo(h)
    c.F = aspas(h, k, r * e * 1.08, m, gi, 1.55 - .6 * u, .2 * (1 - u) ** .6 + .012, .95 - .62 * u, 1.1 - .2 * u, .4, 3)
    if k < .5: c.bola(0, 0, r * e * (.5 - .6 * k), 1.5 - k)
    h.calor(c, P_, (.22, .5, .84, 1.1), limpia=6); restos(h, k, r, 16, 0, P_); return h
def piso_remolino(t, r, hoyo=False):
    """Remolino de fuego en el piso que se traga todo hacia el medio."""
    h = Hoja(int(r) + 18, 14, 14); tierra(h, r); m = 4; gi = TAU / m * t; hoyo and tierra(h, r * .8, HOYO, 7, 18, .2); d = Campo(h); d.F = aspas(h, t, r * .86, m, gi - .5, 1.9, .15, .97, .85, .6, 9, pot=1.); h.calor(d, BRASA, (.26, .5, .8, 1.3), limpia=5); c = Campo(h)
    c.F = aspas(h, t, r * .9, m, gi, 1.7, .125 if hoyo else .11, .97, 1., .5, 3, pot=1.); c.bola(0, 0, r * .22, 1.2); h.calor(c, FUEGO, (.24, .52, .86, 1.12), limpia=5); h.pavesas(t, r * .6, 8, 26, FUEGO, 3); return h
def resto_remolino(t):
    """Pedazo que salta: una rueda chica."""
    h = Hoja(40, 8); rueda(h, t, 13, 3, 1, FUEGO, 1.); return h


# ─── Dragones ───
def ala(L, W, x, y, l, s, M, luz=0.):
    """Ala de murciélago hecha de fuego, con el hombro en (x, y). s: 0 levantada, 1 plegada hacia atrás. W lleva al lugar del dibujo."""
    q = lambda u, v: V(x, y) + rot((-u * l, -v * l * (1 - .38 * s)), -.95 * s + .1); hom, codo, mun = q(0, 0), q(.13, .36), q(-.03, .8); pt = [q(.3, 1.26), q(.84, 1.06), q(1.16, .58)]; fin = q(.8, -.02); w = lambda l_: [W(*p) for p in l_]
    hueco = lambda p, r, k: lerp((p + r) / 2, codo, k); L.p(M, P(*w([hom, codo, mun, pt[0], hueco(pt[0], pt[1], .34), pt[1], hueco(pt[1], pt[2], .3), pt[2], hueco(pt[2], fin, .3), fin])), R=l * .3, luz=luz, tex=.12, brilla=True)
    for a, p in ((mun, pt[0]), (mun, pt[1]), (codo, pt[2])): L.p(PIEL, T(w([a, lerp(a, p, .5) + V(0, -.03 * l), p]), l * .036, .6), linea=False, tono=1, brilla=True)
    L.p(PIEL, T(w([hom, codo, mun]), l * .085, l * .05), R=l * .07, luz=.12, brilla=True); L.p(CUERNO, T(w([mun, mun + rot((l * .05, -l * .2), -.95 * s + .5)]), l * .05, .4), R=2, luz=.2)
def dragon(h, t, e, largo, g0, P_, a=0., esp=1, ondas=.7, alto=6., cuernos=1, alas=0., par=False, escamas=True):
    """Dragón de fuego que vuela hacia `a`. alas: su largo (0 = sin alas). par: se las ve una a cada lado, como desde arriba."""
    W = lambda x, y: rot((x, y * esp), a); D = lambda x, y: rot((x, y * esp), a); on = lambda f: sin(TAU * (t + f)); c = Campo(h); z = g0 / 7; lengua = lambda x, y, dx, dy, L_, r_, f_=1., cu=0.: c.lengua(*W(x, y), *D(dx, dy), L_, r_, f_, cu * esp)
    pos = lambda q: (-9 * e - largo * q, (2 * z + alto * z * q) * sin(TAU * (q * ondas - t)) * min(1, q * 3)); N = int(largo / (2 * z)); ab = lambda f: (.42 if par else .5) - (.2 if par else .5) * cos(TAU * (t + f))
    if alas: L = h.lienzo(); ala(L, (lambda x, y: W(x, -y)) if par else W, -15 * e, -4 * e, alas * (1 if par else .9), ab(0 if par else .1), BRASA, -.1); h.lienzo(L.contorno())
    for j in range(N, -1, -1):
        q = j / N; x, y = pos(q); g = g0 * (1 - q) ** .6; lengua(x, y, -1, 0, 7 * z, g * .9, .84)
        if j % 3 == 0 and q < .9: f = al(j, 4); lengua(x, y - g * .5, -1, -.62 - .2 * f, (9 + 8 * f + 3 * on(f)) * (1 - .5 * q) * z, 2.7 * z * (1 - .4 * q), .74, -3 * z)
    for j in range(8): f = j / 7; d = pi + (f - .5) * 1.5 + .14 * on(f * 1.7); lengua(-4 * e, lerp(8, -9, f) * e, cos(d), sin(d), (15 + 8 * al(j, 8) + 4 * on(al(j, 9))) * e, 3.9 * e, .8, 2 * e)
    h.calor(c, P_, (.18, .5, .8, 1.02)); L = h.lienzo()
    if escamas:
        paso = 7 * z
        for j in range(2, int(largo / paso)): q = j * paso / largo; x, y = pos(q); g = g0 * (1 - q) ** .6; L.l([P_[1]] * 5, [W(x - 1.5 * z, y - g * .55), W(x + 2 * z, y), W(x - 1.5 * z, y + g * .5)], 1.3 * z ** .5, 1)
        L.em[...] = L.im; h.lienzo(L); L = h.lienzo()
    if alas: ala(L, W, -(15 if par else 21) * e, -4 * e * par, alas, ab(0), FUEGO, .04)
    cabeza(L, *W(-2 * e, 1.5 * e), a + .04 * on(0), e, t, cuernos, esp); h.lienzo(L.contorno())
def bola_dragones(t, nv):
    """Cabeza de dragón con melena de llamas; después le crece el cuerpo y por último las alas."""
    h = Hoja(90, 8); P_ = RAMPA[nv]; Lc = {1: 24, 2: 50, 3: 74}[nv]; g0 = {1: 6, 2: 7, 3: 9}[nv]; dragon(h, t, {1: .72, 2: .82, 3: .98}[nv], Lc, g0, P_, ondas={1: .7, 2: 1.05, 3: 1.12}[nv], alto={1: 7, 2: 8.5, 3: 8}[nv], cuernos=nv, alas=40 * (nv == 3), escamas=nv > 1); h.chispas(t, 4 + 3 * nv, -10, Lc, g0 * 1.6, P_); return h
def cae_dragones(t, nv):
    """Dragón envuelto en llamas que se tira en picada con la boca abierta."""
    h = Hoja(150, 20); g0 = {1: 9.5, 2: 11.5, 3: 14}[nv]; largo = {1: 58, 2: 84, 3: 108}[nv]; c = Campo(h); cola(c, t, g0 * 2.1, largo * 1.5, {1: 30, 2: 38, 3: 46}[nv], 5, .8, -4, .45, CAE); h.calor(c, BRASA, (.2, .5, .95, 1.5))
    dragon(h, t, {1: 1.05, 2: 1.25, 3: 1.45}[nv], largo, g0, RAMPA[nv], CAE, -1, {1: .8, 2: 1., 3: 1.05}[nv], 6, nv, 58 * (nv == 3), True); return h
def estalla_dragones(k, r, nv):
    """Del golpe salen cabezas de dragón que muerden hacia afuera y se deshacen en llamas."""
    h = Hoja(int(r * 1.3) + 8, 14); P_ = RAMPA[nv]; m = {1: 3, 2: 4, 3: 5}[nv]; e = r / {1: 78, 2: 88, 3: 92}[nv]; humareda(h, k, r, 11); c = Campo(h); llamarada(c, k, r * .92, 13, 0, .95); u = min(1, k / .55); vive = apaga(k, .5, .22)
    for i in range(m):  # cuellos
        a = TAU * i / m - pi / 2 + .25; d = r * (.1 + .5 * u ** .7)
        for j in range(8 if vive > .05 else 0): q = lerp(1 - vive, 1, j / 7); p = pol(d * q, a + .25 * sin(pi * q) * (1 - 2 * (i % 2))); c.lengua(*p, cos(a), sin(a), r * .16, r * .13 * (1 - .25 * q) * vive ** .5, 1.)
        if k > .5: [c.lengua(*pol(d * .9, a), cos(a + s), sin(a + s), r * .55 * apaga(k, .5, .5), r * .12 * apaga(k, .5, .5), 1., s * 6) for s in (-.45, 0, .45)]
    k < .86 and h.calor(c, P_, (.16, .44, .8, 1.16), limpia=6)
    if vive > .35:
        L = h.lienzo()
        for i in range(m): a = TAU * i / m - pi / 2 + .25; cabeza(L, *pol(r * (.16 + .46 * u ** .7), a), a, e * min(1, .5 + 1.6 * k), .05 + .3 * u, nv, 1 if cos(a) >= 0 else -1)
        h.lienzo(L.contorno())
    restos(h, k, r, 16, 0, P_); return h
def ronda(h, t, R, e, m, P_, g0):
    """m dragones que se persiguen en círculo: en un ciclo cada uno llega al lugar del que tiene adelante."""
    c = Campo(h); vu = TAU / m; largo = vu - 27 * e / R; W = lambda i, q: (vu * (i + t) - .1 - largo * q, R + 3.4 * e * sin(TAU * (q * 2 + t * 2)) * min(1, q * 4))
    for i in range(m):
        N = int(largo * R / 1.8)
        for j in range(N, -1, -1):
            q = j / N; a, rr = W(i, q); g = g0 * (1 - q) ** .5; b = a - pi / 2; c.lengua(cos(a) * rr, sin(a) * rr, cos(b), sin(b), 6 * e, g * .9, .84)
            if j % 3 == 0 and q < .92: d = a - 1.05; c.lengua(cos(a) * (rr + g * .5), sin(a) * (rr + g * .5), cos(d), sin(d), (15 + 12 * al(j, 4) + 4 * sin(TAU * (t + al(j, 6)))) * e * (1 - .5 * q), 4 * e, .8, -3)
    h.calor(c, P_, (.18, .5, .8, 1.02)); L = h.lienzo()
    for i in range(m): a = vu * (i + t) - .1 + 5 * e / R; cabeza(L, *pol(R, a), a + pi / 2 + .12, e, t + i / m, 1)
    h.lienzo(L.contorno())
def piso_dragones(t, r, hoyo=False):
    """Dos dragones que dan vueltas sobre la tierra quemada. En el cráter nadan alrededor de la lava."""
    h = Hoja(int(r) + 18, 14, 14); tierra(h, r); e = r / {False: 74, True: 82}[hoyo]
    if hoyo:
        tierra(h, r * .78, HOYO, 7, 18, .2); L = h.lienzo(); L.p(FUE, B(*[pol(r * (.34 + .05 * al(i, 9) + .025 * sin(TAU * (t + al(i)))), TAU * i / 14) for i in range(14)], n=3), R=9, tex=.25, o=(t * 24, 0), brilla=True, linea=False); L.p(CAL, B(*[pol(r * (.18 + .04 * al(i, 12)), TAU * i / 12) + V(1, 1) for i in range(12)], n=3), R=6, luz=.2, linea=False, brilla=True); h.lienzo(L)
    else: fogatas(h, t, r * .34, 4, 15, 1)
    ronda(h, t, r * .68, e, 2, FUEGO, 9.6 * e); h.pavesas(t, r * .6, 7, 26, FUEGO, 3); return h
def resto_dragones(t):
    """Pedazo que salta: una cría enroscada que se muerde la cola."""
    h = Hoja(40, 8); ronda(h, 0, 9.5, .52, 1, FUEGO, 4.6 + .5 * sin(TAU * t)); return h


# ─── Láminas ───
def ya(f, *a, **k): return lambda t: f(t, *a, **k)
for asp, (bola, cae, estalla, piso, resto) in dict(cadena=(bola_cadena, cae_cadena, estalla_cadena, piso_cadena, resto_cadena), remolino=(bola_remolino, cae_remolino, estalla_remolino, piso_remolino, resto_remolino),
                                                   dragones=(bola_dragones, cae_dragones, estalla_dragones, piso_dragones, resto_dragones)).items():
    b, m = f'bola_fuego-{asp}', f'meteoro-{asp}'; np_, fp = (12, 12.5) if asp == 'dragones' else (8, 11)  # cuadros del piso: los dragones avanzan más en cada ciclo
    for nv, s in NV.items():
        anota(b + s, ya(bola, nv), 8, 13 + nv); anota(f'{m}{s}_cae', ya(cae, nv), 8, 12 + nv, cae=1); anota(f'{m}{s}_golpe', ya(estalla, {1: 95, 2: 100, 3: 112}[nv], nv), 10, {1: 15, 2: 18, 3: 18}[nv], True, r={1: 95, 2: 100, 3: 112}[nv])
    anota(b + '_explota', ya(estalla, 54, 1), 9, 26, True, r=54); anota(b + '_llamas', ya(piso, 42), np_, fp, r=42)
    anota(m + '_crater', ya(piso, 60, True), np_, fp, r=60); anota(m + '_fragmentos', ya(resto), 4, 12); anota(m + '_fragmentos_golpe', ya(estalla, 46, 1), 8, 22, True, r=46)
