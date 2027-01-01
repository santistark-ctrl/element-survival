"""Anillo de fuego: el dibujo de siempre (Muralla), los cinco aspectos que se compran en la tienda (src/data/skins.js),
la onda del nivel 6 y el Infierno. Los nombres de las láminas están al final, en L_.

A diferencia del resto de los poderes, cada lámina trae el anillo entero (forma 'aro'). El fuego se calcula como calor:
muchas lenguas sueltas se funden en una sola masa y recién ahí se pasa a pocos tonos con contorno.
"""
from scipy.ndimage import label, map_coordinates
from niveles import *
from motor import dil, RUIDO, np

RAD = {1: 110, 2: 126, 3: 150, 4: 260}   # radio del poder en los niveles 1, 3 y 6, y el del Infierno
FUEGO = R5('5a1010 c8300c ff6e18 ffb838 fff0a8'); VIVO = R5('721508 dc3c0c ff8220 ffc846 fff4c4'); BRASA = R5('3a0a14 8a1c12 d8420e ff8a20 ffd060')
AVERNO = R5('4a0612 c41616 ff5a14 ffb02c fff0b0'); RAMPA = {1: FUEGO, 2: FUEGO, 3: VIVO, 4: AVERNO}
def al(i, k=0): return (np.sin(i * 127.1 + k * 311.7 + 1.3) * 43758.5453) % 1


# ─── Calor ───
class Campo:
    """Mapa de calor con el centro del anillo en (ox, oy)."""
    def __init__(s, h): s.w, s.h, s.ox, s.oy = h.w, h.h, h.ox, h.oy; s.F = np.zeros((h.h, h.w))
    def _zona(s, x0, y0, x1, y1):
        x0, y0, x1, y1 = int(max(0, x0 + s.ox)), int(max(0, y0 + s.oy)), int(min(s.w, x1 + s.ox + 1)), int(min(s.h, y1 + s.oy + 1))
        if x1 <= x0 or y1 <= y0: return None
        yy, xx = np.mgrid[y0:y1, x0:x1]; return (slice(y0, y1), slice(x0, x1)), xx + .5 - s.ox, yy + .5 - s.oy
    def lengua(s, x, y, dx, dy, L, r, fza=1., curva=0.):
        """Lengua con la base en (x, y) que apunta en (dx, dy): largo L y radio r en la base. `curva` tuerce la punta."""
        if L < 1 or r < .4: return
        n = math.hypot(dx, dy) or 1; ux, uy = dx / n, dy / n; m = L + abs(curva) + r + 2; z = s._zona(x - m, y - m, x + m, y + m)
        if not z: return
        z, X, Y = z; X = X - x; Y = Y - y; p = X * ux + Y * uy; k = np.clip(p / L, 0, 1); q = Y * ux - X * uy - curva * k * k
        w = np.maximum(r * (1 - k) ** .8 * (1 + .25 * np.sin(k * pi)), .05); H = np.where(p >= 0, (1 - (q / w) ** 2) * (1 - .82 * k), 1 - (p * p + q * q) / (r * r))
        s.F[z] += (np.where(p > L, 0, np.clip(H, 0, 1)) * fza) ** 3
    def trazo(s, pts, w, fza=1., vivo=None):
        """Línea de calor de ancho w. vivo(x, y): cuánto arde cada punto."""
        pts = [np.asarray(p, float) for p in pts]; xs, ys = zip(*pts); z = s._zona(min(xs) - w - 1, min(ys) - w - 1, max(xs) + w + 1, max(ys) + w + 1)
        if not z: return
        z, X, Y = z; D = np.full(X.shape, 1e9)
        for a, b in zip(pts, pts[1:]): d = b - a; k = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1]) / max(d @ d, 1e-6), 0, 1); D = np.minimum(D, np.hypot(X - a[0] - k * d[0], Y - a[1] - k * d[1]))
        s.F[z] = np.maximum(s.F[z], (np.clip(1 - (D / w) ** 2, 0, 1) * fza * (1 if vivo is None else vivo(X, Y))) ** 3)
    def bola(s, x, y, r, fza=1.):
        z = s._zona(x - r, y - r, x + r, y + r)
        if z and r > .5: z, X, Y = z; s.F[z] += (np.clip(1 - ((X - x) ** 2 + (Y - y) ** 2) / (r * r), 0, 1) * fza) ** 3
    def polar(s): yy, xx = np.mgrid[0:s.h, 0:s.w]; X = xx + .5 - s.ox; Y = yy + .5 - s.oy; return np.hypot(X, Y), np.arctan2(Y, X)
    def banda(s, r, g, fza=1., f=None):
        """Aro continuo de grosor g. f(ángulo): grosor relativo."""
        d, a = s.polar(); s.F += (np.clip(1 - ((d - r) / (g if f is None else np.maximum(g * f(a), .01))) ** 2, 0, 1) * fza) ** 3


def sobre(a, b):
    """b encima de a (RGBA)."""
    k, m = b[..., 3:] / 255., a[..., 3:] / 255.; al_ = k + m * (1 - k); o = np.zeros(a.shape)
    o[..., :3] = (b[..., :3] * k + a[..., :3] * m * (1 - k)) / np.maximum(al_, 1e-6); o[..., 3:] = al_ * 255; return np.round(o).astype(np.uint8)


class Hoja:
    """Un cuadro: cuerpo (im) y luz propia (em), con el centro del anillo en (ox, oy). `nv` es el nivel, o directamente el radio."""
    def __init__(s, nv, borde, dy=0):
        s.w = int(2 * (RAD.get(nv, nv) + borde)); s.h = s.w + 2 * dy; s.ox, s.oy = s.w / 2, s.h / 2 + dy; s.im = np.zeros((s.h, s.w, 4), np.uint8); s.em = s.im.copy()
    def lienzo(s, L=None):
        """Sin argumentos da un Lienzo del mismo tamaño; con uno, lo pega encima."""
        if L is None: L = Lienzo(s.w, s.h); L.ox, L.oy = s.ox, s.oy; return L
        s.em[L.im[..., 3] > 0] = 0; s.im = sobre(s.im, L.im); m = L.em[..., 3] > 0; s.em[m] = L.em[m]
    def calor(s, c, R=FUEGO, cortes=(.16, .42, .74, 1.04), alfa=255, limpia=2, brilla=True):
        """Pasa el calor a cuatro tonos con contorno. Toda la llama brilla, contorno incluido: así cuerpo y brillo comparten lámina."""
        F = c.F ** (1 / 3); lev = sum((F > k) * 1 for k in cortes); lab, n = label(lev > 0, np.ones((3, 3))); lev[(lab > 0) & np.isin(lab, np.nonzero(np.bincount(lab.ravel()) <= limpia)[0])] = 0
        m = lev > 0; e = dil(m) & ~m; im = np.zeros_like(s.im); im[m | e, :3] = np.array(R, np.uint8)[lev[m | e]]; im[m | e, 3] = alfa
        s.im = sobre(s.im, im); s.em[m | e] = im[m | e] if brilla else 0; s.em[m | e, 3] = 255 * brilla
    def pavesas(s, t, r, n, alto, R=FUEGO, sem=0, afuera=0):
        """Chispas sueltas que suben o salen hacia afuera."""
        L = s.lienzo()
        for i in range(n):
            a = TAU * al(i, 31 + sem); u = (t + al(i, 32 + sem)) % 1; rr = r + 8 * (al(i, 33 + sem) - .5) + afuera * u; k = 2 if u < .55 else 1
            L.d(cos(a) * rr + 5 * sin(TAU * (u + al(i, 34))) * (alto > 0), sin(a) * rr - alto * (.6 + .8 * al(i, 35)) * u, R[4 if u < .35 else 3 if u < .7 else 2], k, k, True)
        s.lienzo(L)
    def chispas(s, t, n, x0, L, ancho, R=FUEGO, sem=0):
        """Chispas que quedan atrás de algo que vuela hacia la derecha."""
        q = s.lienzo()
        for i in range(n): u = (t + al(i, 41 + sem)) % 1; k = 2 if u < .55 else 1; q.d(x0 - L * u * (.5 + .7 * al(i, 42 + sem)), (al(i, 43 + sem) - .5) * 2 * ancho * (1 - .3 * u), R[4 if u < .35 else 3 if u < .7 else 2], k, k, True)
        s.lienzo(q)


def ruido(u, v, sem=0): return map_coordinates(RUIDO, [np.asarray(v) + sem * 37.3, np.asarray(u) + sem * 91.7], order=1, mode='grid-wrap')
def corriente(u, v, t, vel, sem=0):
    """Ruido que corre a lo largo de u y cierra el ciclo."""
    return ((1 - t) * ruido(u - vel * t, v, sem) + t * ruido(u - vel * (t - 1), v, sem)) / math.sqrt((1 - t) ** 2 + t * t)
def quemado(h, r, g=3.4, sem=5):
    """Línea quemada en el piso: marca hasta dónde llega el poder."""
    c = Campo(h); d, a = c.polar(); n = ruido(a * 81.48733, d * 1.2, sem); c.F = np.clip(.9 - ((d - r - n * .8) / g) ** 2 + n * .3, 0, 1) ** 3; h.calor(c, BRASA, (.3, .62, 1.2, 2), limpia=4)


# ─── Los seis anillos ───
G = {}
def anillo(fps=12.5, n=12, **meta):
    def dec(f): G[f.__name__] = dict(f=f, n=n, fps=fps, meta=meta); return f
    return dec


@anillo()
def muralla(t, nv):
    """Pared de llamas que suben, todas fundidas en una."""
    R = RAD[nv]; H = {1: 42, 2: 55, 3: 70, 4: 98}[nv]; ga = {1: 1., 2: 1.2, 3: 1.45, 4: 1.85}[nv]; h = Hoja(nv, 80 if nv < 4 else 125, 24); c = Campo(h); P_ = RAMPA[nv]; n = int(R * 1.45 / ga ** 1.3) if nv < 4 else 300; lean = .2
    def capa(c, H, R, n, sem, gr=1.):
        for i in range(n):
            a = TAU * (i + .8 * (al(i, sem + 1) - .5)) / n; g = max(0, sin(a * 5 + sem) * sin(a * 3 + 4 + sem + TAU * t)); hf = .4 + .42 * al(i, sem + 2) + .45 * g; u = (t + al(i, sem + 3)) % 1; v = min(1, u * 5) * (1 - u) ** .45
            w = (5 + 3.6 * al(i, sem + 5)) * v * gr * ga; rr = R + (al(i, sem + 4) - .5) * 5; z = H * hf * .42 * u + max(0, w - 4.5)
            c.lengua(cos(a) * (rr + lean * z), sin(a) * (rr + lean * z) - z, cos(a) * lean + .18 * sin(TAU * (t + al(i, sem + 6))), sin(a) * lean - 1, H * hf * (.45 + .55 * sin(pi * min(1, u * 1.15))) * v ** .5, w, 1., 5 * sin(TAU * (t + al(i, sem + 7))))
    if nv > 1: d = Campo(h); capa(d, H * 1.22, R + 3, int(n * .55), 40, 1.15); h.calor(d, BRASA if nv == 2 else FUEGO, (.16, .5, .95, 1.6))
    capa(c, H, R, n, 0); capa(c, H * .5, R, int(n * .6), 90, .9); c.banda(R, 5 if nv < 4 else 11, .8 if nv < 4 else 1.02, lambda A: .62 + .3 * np.sin(A * 9 + 1) * np.sin(A * 4 + TAU * t) + .22 * np.sin(A * 23 - TAU * 2 * t))
    h.calor(c, P_, {1: (.16, .43, .8, 1.14), 2: (.16, .44, .84, 1.2), 3: (.16, .45, .88, 1.26), 4: (.16, .46, .92, 1.3)}[nv]); h.pavesas(t, R, 10 + 6 * nv, H * 1.1, P_); return h


@anillo()
def corona(t, nv):
    """Borde de sol: círculo limpio por dentro y llamas peinadas hacia afuera."""
    R = RAD[nv]; H = {1: 24, 2: 32, 3: 42}[nv]; h = Hoja(nv, 80); c = Campo(h); P_ = RAMPA[nv]; n = int(R * 1.2); r0 = R - H * .5; an = {1: 1, 2: 1.12, 3: 1.3}[nv]
    def capa(c, H, n, sem, sg=1, gr=1.):
        for i in range(n):
            u = (t + al(i, sem + 3)) % 1; a = TAU * (i + .8 * al(i, sem + 1)) / n + sg * .5 * u; v = min(1, u * 5) * (1 - u) ** .5; g = max(0, sin(a * 4 + sem - sg * TAU * t) * sin(a * 3 + 1)); hf = .45 + .4 * al(i, sem + 2) + .7 * g; rr = r0 + H * .35 * hf * u; b = a - sg
            c.lengua(cos(a) * rr, sin(a) * rr, cos(b), sin(b), H * hf * 1.15 * v ** .4, (4.6 + 3 * al(i, sem + 5)) * v * gr * an, 1., sg * -7 * hf)
    if nv > 1: d = Campo(h); capa(d, H * 1.35, int(n * .6), 60, -1, 1.2); h.calor(d, BRASA if nv == 2 else FUEGO, (.16, .5, .95, 1.6))
    capa(c, H, int(n * {1: 1, 2: .92, 3: .8}[nv]), 0); c.banda(r0, 3.4 + nv * .5, 1.2); m = 2 + nv
    for i in range(m):  # llamaradas: cada tanto una lengua larga se despega y se enrosca
        u = (t + i / m) % 1; a = TAU * (i * .618 + .1) + .7 * u; v = sin(pi * min(1, u * 1.1)) ** .7; L = H * 1.45 * v
        for j in range(26): q = j / 25; b = a - q * L / R * 1.2; rr = r0 + 2 + L * (.95 * q - .3 * q * q); e = b - 1.1 - .55 * q; c.lengua(cos(b) * rr, sin(b) * rr, cos(e), sin(e), 13 * v * (1 - .2 * q), (6.4 - 4.4 * q) * v, .86 - .22 * q, -3)
    h.calor(c, P_, (.16, .46, .84, 1.16)); h.pavesas(t, R, 8 + 5 * nv, 0, P_, 3, 30); return h


PIEL = R5('5a0e10 b4260e ee5e18 ffa834 ffe48c'); CUERNO = R5('4a2010 a05c28 e0a448 ffdc94 fffae0')
def cabeza(L, x, y, a, e, t, nv, esp=1):
    """Cabeza de dragón de perfil que mira hacia `a`; los cuernos quedan a su izquierda o, con esp=-1, a su derecha."""
    M = V(x, y); W = lambda p: M + rot((p[0], p[1] * esp), a); q = lambda u, v: W((u * e, v * e)); J = .10 + .30 * (.5 + .5 * sin(TAU * t)); on = lambda f: sin(TAU * (t + f)); hueso = lambda *p: L.p(HUESO, P(*p), linea=False, tono=4)
    qj = lambda u, v: W(V(-3 * e, 3 * e) + rot(((u + 3) * e, (v - 3) * e), J))  # la mandíbula gira sobre su bisagra
    if nv > 1: L.p(CUERNO, T([q(-8, -3), q(-17, -6), q(-26, -4)], 2.4 * e, .5), R=2 * e, luz=-.1)
    L.p(PIEL, B(qj(-6, 2), qj(4, 4), qj(15, 4.4), qj(22, 3), qj(24.5, 5), qj(19, 8.6), qj(8, 10), qj(-3, 9)), R=4 * e, luz=-.2, brilla=True)
    L.p(R5('3a0608 5a0a0c a81c10 ff7a20 fff0a0'), P(q(-2, 2), q(23, -1), qj(23, 4), qj(4, 6)), linea=False, tono=1); L.p(FUEGO, B(q(0, 3), q(9, 2.6), qj(11, 5), qj(4, 5.6)), linea=False, tono=3, brilla=True)
    for u, l in ((21, 5.2), (16, 3.2), (11, 3)): hueso(q(u - 1.5, -.4), q(u + 1.5, -.6), q(u + .2, l))
    for u, l in ((20, 4.4), (14, 3)): hueso(qj(u - 1.4, 4.2), qj(u + 1.4, 4), qj(u + .1, 4 - l))
    L.p(PIEL, B(q(-13, 4), q(-14, -4), q(-7, -9.6), q(1, -11), q(7, -8), q(14, -6.4), q(20, -7), q(25.5, -7.4), q(28.5, -3.6), q(27, -.2), q(19, .4), q(9, 1.6), q(1, 4), q(-6, 6.4)), R=7 * e, luz=.02, brilla=True)
    L.p(PIEL, B(q(0, -10.4), q(6, -10.6), q(11, -6.8), q(7, -5.4), q(1, -7)), R=2.4 * e, luz=.22, linea=False, brilla=True)  # ceja
    for v0, w in ((-9.4, 1.), (-6, .7))[:1 + (nv > 2)]: L.p(CUERNO, T(curva(q(-3, v0), q(-14 * w - 2, v0 - 9), q(-30 * w, v0 - 7 - 1.4 * on(.2)), 7), 3.3 * e * w, .5), R=2.4 * e, luz=.05)
    L.p(INK, E(*q(6, -4.6), 3.3 * e, 2.3 * e, a + .25 * esp), tono=0, linea=False); L.p(CAL, E(*q(6.8, -4.6), 2 * e, 1.4 * e, a + .25 * esp), tono=4, linea=False, brilla=True); L.p(INK, E(*q(7.8, -4.3), .7 * e, 1.3 * e, a), tono=0, linea=False); L.p(INK, P(q(.6, -8.4), q(10.6, -5.2), q(9.6, -3.9), q(1, -6.5)), tono=0, linea=False); L.p(INK, E(*q(25, -4.4), 1.2 * e, .9 * e, a), tono=0, linea=False)
    L.p(R5('8a2408 ff8a20 ffc040 ffe890 ffffff'), T(curva(q(25, -1), q(20, -13 + 2 * on(.1)), q(2, -17 + 4 * on(.35)), 9), 1.1, .5), linea=False, tono=3, brilla=True)  # bigote
@anillo(gira={1: 2.182, 2: 1.636, 3: 1.454})
def dragones(t, nv):
    """Uno, dos o tres dragones de fuego que se persiguen la cola."""
    R = RAD[nv]; h = Hoja(nv, 70); c = Campo(h); m = nv; P_ = RAMPA[nv]; vu = TAU / m; e = {1: 1.18, 2: 1.2, 3: 1.32}[nv]; largo = vu - 25 * e / R - (.34 if m == 1 else .2); r1 = R - 5; g0 = {1: 10, 2: 11, 3: 13}[nv]
    pos = lambda i, q: (vu * i - .1 - largo * q, r1 + 4.5 * sin(TAU * (q * (4 - m) + t + i / m)) * min(1, q * 4) * (1 - .4 * q)); quemado(h, r1)
    for i in range(m):
        N = int(largo * R / 2.6)
        for j in range(N, -1, -1):  # cuerpo macizo que se afina, con la crin de llamas del lado de afuera
            q = j / N; a, rr = pos(i, q); g = g0 * (1 - q) ** .5 * (.8 + .2 * min(1, q * 9)); b = a - pi / 2; c.lengua(cos(a) * rr, sin(a) * rr, cos(b), sin(b), 9, g * .9, .8)
            if j % 3 == 0 and q < .95: f = al(j, 4); z = (11 + 11 * f + 5 * sin(TAU * (t + f))) * (1 - .55 * q) * (1 + .1 * nv); d = a - 1.05 - .2 * f; c.lengua(cos(a) * (rr + g * .5), sin(a) * (rr + g * .5), cos(d), sin(d), z, 3.2 * (1 - .4 * q), .74, -4)
        a = pos(i, 0)[0] + .02
        for j in range(9): f = j / 8; rr = r1 + lerp(-9, 10, f) * e; d = a - pi / 2 + (f - .42) * 1.15 + .12 * sin(TAU * (t + f * 1.7)); c.lengua(cos(a) * rr, sin(a) * rr, cos(d), sin(d), (21 + 10 * al(j, 8) + 5 * sin(TAU * (t + al(j, 9)))) * (.7 + .5 * f) * e, 4.4 * e, .78, -3)  # melena
        a, rr = pos(i, 1); b = a - pi / 2
        for k in (-1, 0, 1): c.lengua(cos(a) * rr, sin(a) * rr, cos(b + k * .5), sin(b + k * .5), 18 - 4 * abs(k), 3, .85, k * 4)
    h.calor(c, P_, (.18, .5, .8, 1.02)); L = h.lienzo()
    for i in range(m):  # escamas
        N = int(largo * R / 9)
        for j in range(2, int(N * .8)): q = j / N; a, rr = pos(i, q); g = g0 * (1 - q) ** .5; p = lambda da, dr: pol(rr + dr, a + da / R); L.l([P_[1]] * 5, [p(1.5, -g * .6), p(-2.4, 0), p(1.5, g * .52)], 1.5, 1)
    L.em[...] = L.im; h.lienzo(L); L = h.lienzo()
    for i in range(m): a = vu * i - .1 + 5 * e / R; cabeza(L, *pol(r1, a), a + pi / 2 + .12, e, t + i / m, nv)
    h.lienzo(L.contorno()); h.pavesas(t, R, 8 + 4 * nv, 0, P_, 9, 22); return h


FRIO = R5('2a0a14 74161a d2401a ff9a34 ffe8a4'); ROJO = R5('3a0c12 a8260e f0641a ffb43c fff0b0')
@anillo(n=6, fps=8.334, gira={1: .9, 2: .8, 3: .7}, base='cadena_f')
def cadena(t, nv):
    """Cadena al rojo que gira sobre un fuego bajo; después saca púas y bolas con pinchos."""
    R = RAD[nv]; h = Hoja(nv, 40); e = {1: 1.16, 2: 1.26, 3: 1.36}[nv]; r1 = R - 5; n = 2 * int(round(TAU * r1 / (30.5 * e))); da = TAU / n; L = h.lienzo()
    for cara in (0, 1):  # primero los eslabones de frente y después los de canto, que los enganchan
        for i in range(cara, n, 2):
            a = da * i; m = pol(r1, a); u = V(-sin(a), cos(a)); w = V(cos(a), sin(a)); cal = .5 + .5 * sin(a * 3 - TAU * t); Q = ROJO if cal > .4 else FRIO; luz = -.12 + .34 * cal; pua = lambda s, l, an: L.p(FRIO, P(m + w * 5 * e * s + u * an * e, m + w * l * e * s, m + w * 5 * e * s - u * an * e), R=2.4 * e, luz=.1 + .3 * cal)
            if cara: L.p(Q, C(m - u * 8.4 * e, m + u * 8.4 * e, 2.7 * e), R=2.6 * e, luz=luz + .12, tex=.1, brilla=cal > .25); continue
            if nv > 1: pua(1, 13 + nv, 3.4)
            if nv > 2: pua(-1, 12, 3)
            L.p(Q, [C(m - u * 5.6 * e, m + u * 5.6 * e, 7.4 * e), ('-', C(m - u * 5.6 * e, m + u * 5.6 * e, 3.3 * e))], R=2.2 * e, luz=luz, tex=.1, brilla=cal > .25)
    for k in range(4 if nv == 3 else 0):
        a = TAU * k / 4; o = pol(r1 + 2, a); z = 1.06 + .05 * sin(TAU * (t + k / 4)); L.p(FRIO, [P(*[o + rot(p, a + TAU * j / 9 + .2) for p in ((9 * z, -4 * z), (21 * z, 0), (9 * z, 4 * z))]) for j in range(9)], R=2.6, luz=.16)
        L.p(ROJO, E(*o, 13 * z), R=12, tex=.3, brilla=True); L.p(CAL, E(*(o + V(-3, -4)), 4.4, 3.4, -.5), linea=False, tono=3, brilla=True)
    h.lienzo(L.contorno()); return h
@anillo()
def cadena_f(t, nv):
    """El fuego de la cadena, que no gira: las llamas siempre suben."""
    R = RAD[nv]; h = Hoja(nv, 70, 16); c = Campo(h); r1 = R - 5; H = {1: 32, 2: 42, 3: 54}[nv]; n = int(R * 1.5)
    for i in range(n):
        a = TAU * (i + .8 * (al(i, 1) - .5)) / n; g = max(0, sin(a * 4 + TAU * t) * sin(a * 3 + 1)); u = (t + al(i, 3)) % 1; v = min(1, u * 5) * (1 - u) ** .45; hf = .36 + .4 * al(i, 2) + .6 * g; rr = r1 + (al(i, 4) - .5) * 9
        c.lengua(cos(a) * rr, sin(a) * rr - H * hf * .5 * u, cos(a) * .3 + .24 * sin(TAU * (t + al(i, 6))), sin(a) * .3 - 1, H * hf * v ** .5, (4.4 + 2.8 * al(i, 5)) * v, 1., 6 * sin(TAU * (t + al(i, 7))))
    h.calor(c, FUEGO, (.16, .4, .68, 1.)); h.pavesas(t, r1, 8 + 5 * nv, 30, RAMPA[nv], 2, 6); return h


RUNAS = [  # trazos en un cuadro de -1 a 1
    [((-.5, 1), (-.5, -1), (.6, -.3), (-.5, .2))], [((0, 1), (0, -1)), ((-.7, -.3), (0, -1), (.7, -.3))], [((-.6, 1), (-.6, -1), (.6, 1), (.6, -1))], [((0, 1), (0, -1)), ((-.7, .4), (.7, -.4))],
    [((-.6, -1), (.6, 0), (-.6, 1))], [((-.6, 1), (0, -1), (.6, 1)), ((-.35, .2), (.35, .2))], [((0, 1), (0, 0)), ((-.7, -1), (0, 0), (.7, -1))], [((0, -1), (.65, 0), (0, 1), (-.65, 0), (0, -1))],
    [((-.6, 1), (-.6, -1), (.5, -.55), (-.6, -.1)), ((-.2, 0), (.6, 1))], [((-.6, -1), (.6, -1), (-.6, 1), (.6, 1))], [((0, 1), (0, -1)), ((-.65, -.6), (0, -.05), (.65, -.6))], [((-.5, 1), (-.5, -1)), ((.5, 1), (.5, -1)), ((-.5, -.3), (.5, .3))]]
@anillo()
def sello(t, nv):
    """Círculo de invocación quemado en el piso: las runas se encienden una tras otra."""
    R = RAD[nv]; h = Hoja(nv, 70, 16); c = Campo(h); P_ = RAMPA[nv]; r1, r2 = R - 3, R - {1: 27, 2: 29, 3: 33}[nv]; nr = {1: 12, 2: 14, 3: 16}[nv]; rho, _ = c.polar(); m = {1: 6, 2: 8, 3: 8}[nv]; ol = {1: 3, 2: 4, 3: 4}[nv]
    vivo = lambda s: lambda x, y: .9 + .16 * np.sin(np.arctan2(y, x) * 6 - TAU * t + s) + .1 * np.sin(np.arctan2(y, x) * 17 + TAU * 2 * t)
    q = np.zeros_like(h.im); q[(rho < r1) & (rho > r2)] = (52, 8, 14, 118); h.im = sobre(h.im, q); d = Campo(h)  # piso quemado entre los dos círculos
    if nv > 1:  # estrella de ocho puntas
        for k in range(2): d.trazo([pol(r2 - 1, -pi / 2 + TAU * j / 4 + k * pi / 4) for j in range(5)], 3., .84, vivo(2 * k))
    if nv > 2:
        rr = r2 * .55; d.F = np.maximum(d.F, (np.clip(1 - ((rho - rr) / 2.7) ** 2, 0, 1) * .84) ** 3)
        for j in range(8): a = TAU * j / 8 + pi / 8; d.trazo([pol(rr, a), pol(r2, a)], 2.2, .72)
    if nv > 1: h.calor(d, BRASA if nv == 2 else FUEGO, (.14, .42, .7, 1.1))
    d = Campo(h); z = (r1 - r2) * .3
    for i in range(nr):
        a = TAU * i / nr - pi / 2; o = pol((r1 + r2) / 2, a); f = max(0, cos(a * 2 - TAU * t)) ** 2
        for tr in RUNAS[(i * 5) % len(RUNAS)]: d.trazo([o + rot((x * z * .92, y * z), a + pi / 2) for x, y in tr], 1.75 + .35 * f, .82 + .45 * f)
    h.calor(d, P_, (.3, .46, .8, .98)); H = {1: 24, 2: 32, 3: 44}[nv]; n = int(R * 1.1); d = Campo(h)
    for i in range(n):  # llamas bajas que recorren el círculo de afuera
        a = TAU * (i + .8 * (al(i, 1) - .5)) / n; g = max(0, sin(a * ol - TAU * t) * .75 + sin(a * 5 + 2 + TAU * t) * .35); u = (t + al(i, 3)) % 1; v = min(1, u * 5) * (1 - u) ** .45; hf = g * (.55 + .5 * al(i, 2)); L = H * hf * v ** .5
        if L > 3: y = H * hf * .35 * u; rr = r1 + (al(i, 4) - .4) * 4 + .3 * y; d.lengua(cos(a) * rr, sin(a) * rr - y, cos(a) * .3 + .16 * sin(TAU * (t + al(i, 6))), sin(a) * .3 - 1, L, (3.4 + 2.6 * al(i, 5)) * v * min(1, .4 + g), 1., 5 * sin(TAU * (t + al(i, 7))))
    for i in range(m): a = TAU * (i + t) / m - pi / 2; w = .062 * 110 / R * (1 + .12 * nv); c.trazo([pol(r1, a - w), pol(r1 + 9 + 2 * nv, a), pol(r1, a + w)], 2.5, .94)  # puntas que giran por fuera
    c.banda(r1, 3.7, 1., lambda A: .86 + .2 * np.sin(A * 7 + TAU * t) * np.sin(A * 5)); c.banda(r2, 2.7, .92); c.F = np.maximum(c.F, d.F); h.calor(c, P_, (.16, .46, .78, 1.)); h.pavesas(t, r1, 8 + 5 * nv, 26, P_, 4, 6); return h


@anillo(fps=16.667, gira={1: 2.909, 2: 2.727, 3: 2.618})
def remolino(t, nv):
    """Hojas de fuego que giran: punta filosa adelante y cola que se mete hacia adentro."""
    R = RAD[nv]; h = Hoja(nv, 40); c = Campo(h); m = {1: 3, 2: 4, 3: 5}[nv]; paso = TAU / m; rho, th = c.polar()
    def hoja(a0, largo, g, hondo, fza, sem, dt, desg):
        q = np.minimum(((a0 - th) % TAU) / largo, 1.); rp = R - 3 - hondo * q ** 1.7; w = g * np.where(q < .2, (q / .2 + 1e-6) ** .62, (1 - (q - .2) / .8) ** .8) + .35
        F = 1 - np.abs((rho - rp) / w) ** 1.7 + corriente(q * largo * R * .28, (rho - rp) * 1.25, (t + dt) % 1, 38, sem) * desg * (.35 + .9 * q); return np.where(q < 1, np.clip(F, 0, 1.5) * fza * (1.12 - .62 * q), 0)
    for i in range(m): c.F = np.maximum(c.F, hoja(paso * (i + .5), paso * 1.5, 6 + nv, 34 + 6 * nv, .8, 9, .5, .75) ** 3)
    h.calor(c, BRASA, (.2, .42, .66, 1.3), limpia=6); c = Campo(h)
    for i in range(m): c.F = np.maximum(c.F, hoja(paso * i, paso * 1.75, 13 + 1.6 * nv, 40 + 8 * nv, 1.08, 3, 0., .55) ** 3)
    h.calor(c, RAMPA[nv], (.2, .54, .93, 1.2), limpia=6); h.pavesas(t, R - 4, 10 + 5 * nv, 0, RAMPA[nv], 5, 22); return h


# ─── Lo que acompaña al anillo ───
@anillo(fps=16, r=240, desde=.44)
def onda(t, nv):
    """La onda del nivel 6: el frente de fuego corre hacia afuera y se deshace."""
    R = 240; k = .44 + .56 * t; r = R * k; h = Hoja(R, 60); c = Campo(h); n = 210; q = 1 - t; H = 15 + 46 * sin(pi * min(1, .22 + t * .95)) ** .8
    d = Campo(h)  # estela que queda atrás
    for i in range(150): a = TAU * (i + .8 * al(i, 41)) / 150; f = al(i, 42); L = (24 + 30 * f) * min(1, .3 + t * 2) * (1 - .55 * t); rr = r - 3; d.lengua(cos(a) * rr, sin(a) * rr, -cos(a + .3), -sin(a + .3), L, (4.6 + 3 * al(i, 43)) * (.35 + .65 * q), .8)
    h.calor(d, BRASA, (.3 + .25 * t, .55 + .2 * t, 1.05, 1.6), limpia=8)
    for i in range(n):
        a = TAU * (i + .8 * al(i, 1)) / n; f = al(i, 2); rr = r - 4 + 7 * (al(i, 3) - .5); g = max(0, sin(a * 7 + 1) * sin(a * 4 + 2)); b = a + .32 * sin(a * 5 + 3 * t)
        c.lengua(cos(a) * rr, sin(a) * rr, cos(b), sin(b), H * (.34 + .5 * f + .5 * g), (5.2 + 3.4 * al(i, 5)) * (.4 + .6 * q ** .7), 1 - .25 * t, 7 * (al(i, 6) - .5))
    c.banda(r - 3, 3 + 5.5 * q, 1.3 - .55 * t, lambda A: np.clip(1.15 - t * 1.1 + .6 * ruido(A * 81.48733, A * 0 + 3, 2), .05, 1.3))
    h.calor(c, VIVO, (.16 + .12 * t, .42 + .1 * t, .8 + .2 * t, 1.08 + .4 * t), limpia=6); L = h.lienzo()
    for i in range(46): a = TAU * al(i, 51); rr = r + (8 + 46 * al(i, 52)) * (.3 + t); z = 2 if al(i, 53) > .5 + .4 * t else 1; L.d(cos(a) * rr, sin(a) * rr, VIVO[4 if t < .4 else 3 if t < .75 else 2], z, z, True)
    h.lienzo(L); return h


def infierno(t, nv): return muralla(t, 4)
G['infierno'] = dict(f=infierno, n=8, fps=10, meta=dict(encima='infierno_craneos', cuantos=8))


CALC = R5('32100e 86452a d6985a f4d298 fff8dc'); ASTA = R5('1c0a10 4a1c1c 8a3a24 cc7038 ffc070')
@anillo(r=0, forma='pie', paso=200)
def infierno_craneos(t, nv):
    """Calavera con cuernos envuelta en llamas: ocho recorren despacio la pared del Infierno."""
    h = Hoja(34, 34, 34); c = Campo(h); on = lambda f: sin(TAU * (t + f)); ab = .5 + .5 * on(0); y0 = -16 + 1.2 * on(.3)
    for i in range(52):  # melena de fuego
        u = (t + al(i, 3)) % 1; x = (al(i, 1) - .5) * 50; f = 1 - abs(x) / 34; v = min(1, u * 5) * (1 - u) ** .45; z = (26 + 30 * al(i, 2)) * f
        c.lengua(x * (1 - .3 * u), y0 + 12 - 34 * u * f, .25 * sin(TAU * (t + al(i, 6))), -1, z * v ** .5, (6.4 + 3.8 * al(i, 5)) * v, 1., 6 * sin(TAU * (t + al(i, 7))))
    h.calor(c, AVERNO, (.16, .46, .95, 1.4)); L = h.lienzo(); q = lambda x, y: (x, y0 + y); D_ = 4.5 * ab
    for l in (-1, 1): L.p(ASTA, T(curva(q(l * 10, -8), q(l * 27, -11), q(l * 23, -34)), 4.6, .6), R=3.4, luz=.06)
    L.p(CALC, B(q(-10, 9 + D_), q(-8, 17 + D_), q(0, 20 + D_), q(8, 17 + D_), q(10, 9 + D_)), R=4, luz=-.1); L.p(R5('2a0408 7a0c10 ff5a14 ffb02c fff0b0'), B(q(-8, 7), q(8, 7), q(7, 13 + D_), q(-7, 13 + D_)), linea=False, tono=2 if ab > .5 else 1, brilla=True)
    for x in (-6, -2, 2, 6): L.p(CALC, P(q(x - 1.5, 14 + D_), q(x + 1.5, 14 + D_), q(x + .9, 10.6 + D_), q(x - .9, 10.6 + D_)), linea=False, tono=3)
    L.p(CALC, B(q(-15.5, -4), q(-13, -14), q(0, -19), q(13, -14), q(15.5, -4), q(13, 4), q(9, 6), q(8.5, 10), q(-8.5, 10), q(-9, 6), q(-13, 4)), R=10, luz=.04, tex=.08)
    for x in (-6.4, -2.2, 2.2, 6.4): L.p(CALC, P(q(x - 1.7, 8), q(x + 1.7, 8), q(x + 1.1, 12.6), q(x - 1.1, 12.6)), linea=False, tono=4)
    for l in (-1, 1):
        L.p(INK, B(q(l * 2.2, 1), q(l * 3, -3.4), q(l * 8, -7.4), q(l * 12.4, -7), q(l * 12, -1), q(l * 7.4, 3.4)), tono=0, linea=False)
        L.p(FUEGO, E(*q(l * 7.2, -1.8), 2.9, 2.5), tono=3, linea=False, brilla=True); L.p(FUEGO, E(*q(l * 7.2, -1.8), 1.3), tono=4, linea=False, brilla=True)
        L.l(CALC, [q(l * 2, -5.4), q(l * 7.5, -9.6), q(l * 13, -9.4)], 1.7, 4)
    L.p(INK, P(q(-1.9, 6), q(0, 2.2), q(1.9, 6)), tono=0, linea=False); h.lienzo(L.contorno()); c = Campo(h)
    for i in range(16): u = (t + al(i, 13)) % 1; x = (al(i, 11) - .5) * 34; v = min(1, u * 5) * (1 - u) ** .5; c.lengua(x, y0 + 29 - 6 * u, .2 * sin(TAU * (t + al(i, 16))), -1, (7 + 16 * al(i, 12) * (abs(x) / 17) ** 2) * v, (4.2 + 2 * al(i, 15)) * v, 1.)
    h.calor(c, AVERNO, (.16, .46, .9, 1.3)); return h


# ─── Láminas ───
A = 'anillo_fuego'; NV = {1: '', 2: '_2', 3: '_3'}
L_ = {A + s: ('muralla', nv) for nv, s in NV.items()} | {A + '_corona': ('onda', 3), 'infierno': ('infierno', 4), 'infierno_craneos': ('infierno_craneos', 4)}  # id: (función, nivel)
for asp, f in dict(solar='corona', dragones='dragones', cadena='cadena', sello='sello', remolino='remolino').items():
    for nv, s in NV.items():
        L_[f'{A}-{asp}{s}'] = (f, nv)
        if 'base' in G[f]['meta']: L_[f'{A}-{asp}{s}_llamas'] = (G[f]['meta']['base'], nv)
def grupo(id):
    """Con qué se carga: el primero va desde el arranque; el resto, recién cuando se usa."""
    return None if id in BASE_ else id.split('_llamas')[0].removesuffix('_2').removesuffix('_3') if '-' in id else 'infierno' if 'infierno' in id else A
BASE_ = (A,)


def recortar(cu, id):
    """Recorta todos los cuadros a la misma caja justa; (ax, ay) es donde queda el centro."""
    m = np.zeros((cu[0].h, cu[0].w), bool)
    for c in cu: m |= c.im[..., 3] > 0
    ys, xs = np.nonzero(m); assert ys.min() > 0 and xs.min() > 0 and ys.max() < cu[0].h - 1 and xs.max() < cu[0].w - 1, f'{id} toca el borde'
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    for c in cu: c.im, c.em = c.im[y0:y1, x0:x1], c.em[y0:y1, x0:x1]
    return cu, dict(fw=int(x1 - x0), fh=int(y1 - y0), ax=int(round(cu[0].ox - x0)), ay=int(round(cu[0].oy - y0)))
def generar(id):
    f, nv = L_[id]; d = G[f]; cu, caja = recortar([d['f'](i / d['n'], nv) for i in range(d['n'])], id)
    e = dict(forma='aro', r=RAD[nv]) | {k: v[nv] if isinstance(v, dict) else v for k, v in d['meta'].items()}
    if 'base' in e: e['base'] = id + '_llamas'
    if not e['r']: del e['r']
    if grupo(id): e['lazy'] = grupo(id)
    return [cu], dict(**caja, frames=d['n'], fps=d['fps'], **e)
