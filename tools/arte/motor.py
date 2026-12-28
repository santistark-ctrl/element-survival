"""Motor de pixel art: formas -> volumen con luz -> paleta de pocos tonos -> contorno.

Las piezas se dibujan al cuádruple de tamaño, se iluminan y se reducen a píxeles exactos.
Coordenadas: origen en el centro del cuadro, x a la derecha, y hacia abajo, en píxeles finales.
"""
import math
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, binary_dilation as dil

S = 4
TAU = math.tau
LUZ = np.array([.40, -.72, .56]); LUZ /= np.linalg.norm(LUZ)
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - .47
sin, cos, pi = math.sin, math.cos, math.pi


def hx(s): return tuple(int(s.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
def mez(a, b, k): return tuple(int(round(a[i] + (b[i] - a[i]) * k)) for i in range(3))
def rampa(c, luz=(255, 240, 196), oscuro=(24, 10, 44)):
    """5 tonos a partir del color medio: contorno, sombra, medio, luz y brillo."""
    c = hx(c) if isinstance(c, str) else c
    return [mez(c, oscuro, .80), mez(c, oscuro, .42), c, mez(c, luz, .36), mez(c, luz, .74)]
def R5(s): return [hx(x) for x in s.split()]


def _ruido(n=256, seed=5):
    r = np.random.default_rng(seed); out = np.zeros((n, n))
    for f, a in ((32, .5), (64, .3), (128, .2)):
        g = r.random((f, f)); i = np.arange(n) * f / n; i0 = i.astype(int); k = i - i0; k = k * k * (3 - 2 * k); i1 = (i0 + 1) % f
        A = g[i0][:, i0]; B = g[i0][:, i1]; C = g[i1][:, i0]; D = g[i1][:, i1]
        out += a * ((A * (1 - k) + B * k) * (1 - k[:, None]) + (C * (1 - k) + D * k) * k[:, None])
    return (out - out.mean()) / out.std()
RUIDO = _ruido()


def V(x, y): return np.array([x, y], float)
def rot(p, a): return V(p[0] * cos(a) - p[1] * sin(a), p[0] * sin(a) + p[1] * cos(a))
def pol(r, a, o=(0, 0)): return V(o[0] + r * cos(a), o[1] + r * sin(a))
def lerp(a, b, k): return a + (b - a) * k


# ---- formas ----
def C(a, b, r1, r2=None): return ('c', V(*a), V(*b), r1, r1 if r2 is None else r2)
def E(x, y, rx, ry=None, r=0):
    ry = rx if ry is None else ry
    return ('p', [V(x, y) + rot((rx * cos(t), ry * sin(t)), r) for t in np.linspace(0, TAU, 40, endpoint=False)])
def P(*pts): return ('p', [V(*p) for p in pts])
def B(*pts, n=6):
    """Contorno curvo cerrado que pasa por los puntos (Catmull-Rom)."""
    p = [V(*q) for q in pts]; m = len(p); out = []
    for i in range(m):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % m], p[(i + 2) % m]
        for j in range(n):
            t = j / n
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return ('p', out)
def T(pts, r1, r2):
    """Tentáculo o cola: línea que se afina de r1 a r2."""
    pts = [V(*p) for p in pts]; n = len(pts) - 1
    return [C(pts[i], pts[i + 1], lerp(r1, r2, i / n), lerp(r1, r2, (i + 1) / n)) for i in range(n)]
def curva(a, b, c, n=10):
    a, b, c = V(*a), V(*b), V(*c)
    return [a * (1 - t) ** 2 + 2 * b * t * (1 - t) + c * t * t for t in np.linspace(0, 1, n)]
def estrella(x, y, r1, r2, n, a0=0): return P(*[pol(r1 if i % 2 == 0 else r2, a0 + i * pi / n, (x, y)) for i in range(2 * n)])
def ik(a, b, l1, l2, dobla):
    a, b = V(*a), V(*b); d = b - a; n = max(np.hypot(*d), 1e-6); m = min(n, (l1 + l2) * .995); u = d / n; b = a + u * m
    x = (l1 * l1 - l2 * l2 + m * m) / (2 * m); h = math.sqrt(max(l1 * l1 - x * x, 0))
    return a + u * x + V(-u[1], u[0]) * h * dobla, b


class Lienzo:
    def __init__(s, w, h, dx=0, dy=0):
        s.w, s.h = w, h; s.ox, s.oy = w / 2 + dx, h / 2 + dy
        s.im = np.zeros((h, w, 4), np.uint8); s.em = np.zeros((h, w, 4), np.uint8)
        s.due = np.full((h, w), -1); s.ram = []; s.dith = 0

    def _id(s, r):
        for i, q in enumerate(s.ram):
            if q is r: return i
        s.ram.append(r); return len(s.ram) - 1

    def _mascara(s, formas):
        """Máscara al cuádruple, recortada a la zona ocupada. Devuelve (máscara, x0, y0) en píxeles finales."""
        x0 = y0 = 1e9; x1 = y1 = -1e9
        for f in formas:
            if f[0] == '-': continue
            ps, r = ((f[1], f[2]), max(f[3], f[4])) if f[0] == 'c' else (f[1], 0)
            xs = [p[0] for p in ps]; ys = [p[1] for p in ps]
            x0 = min(x0, min(xs) - r); x1 = max(x1, max(xs) + r); y0 = min(y0, min(ys) - r); y1 = max(y1, max(ys) + r)
        x0 = max(0, int(math.floor(x0 + s.ox)) - 2); y0 = max(0, int(math.floor(y0 + s.oy)) - 2)
        x1 = min(s.w, int(math.ceil(x1 + s.ox)) + 2); y1 = min(s.h, int(math.ceil(y1 + s.oy)) + 2)
        if x1 <= x0 or y1 <= y0: return None
        im = Image.new('L', ((x1 - x0) * S, (y1 - y0) * S)); d = ImageDraw.Draw(im)
        q = lambda p: ((p[0] + s.ox - x0) * S, (p[1] + s.oy - y0) * S)
        def pinta(f, v):
            if f[0] == 'c':
                _, a, b, r1, r2 = f; n = max(int(np.hypot(*(b - a)) * S / 2), 1)
                for i in range(n + 1):
                    t = i / n; c = q(a + (b - a) * t); r = (r1 + (r2 - r1) * t) * S
                    d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=v)
            else: d.polygon([q(p) for p in f[1]], fill=v)
        for f in formas: pinta(f[1], 0) if f[0] == '-' else pinta(f, 255)
        return np.asarray(im) > 0, x0, y0

    def p(s, ram, formas, R=4, linea=True, luz=0., tex=0, o=(0, 0), brilla=False, tono=None, dentro=None, corte=.5, alfa=255):
        """Pinta una pieza. R: radio del volumen. tex: rugosidad. brilla: va a la capa de luz propia."""
        if isinstance(formas, tuple): formas = [formas]
        r = s._mascara(formas)
        if r is None: return
        m, x0, y0 = r; h, w = m.shape[0] // S, m.shape[1] // S
        dn = lambda a: a.reshape(h, S, w, S).mean((1, 3))
        cov = dn(m.astype(float)); px = cov >= corte
        z = (slice(y0, y0 + h), slice(x0, x0 + w)); due = s.due[z]; im = s.im[z]; em = s.em[z]
        if dentro is not None: px &= np.isin(due, [s._id(q) for q in (dentro if isinstance(dentro[0], list) else [dentro])])
        if not px.any(): return
        if tono is None:
            d = np.clip(edt(np.pad(m, 1))[1:-1, 1:-1] / (R * S), 0, 1); H = np.sqrt(1 - (1 - d) ** 2) * R * S
            gy, gx = np.gradient(H); n = np.sqrt(gx * gx + gy * gy + 1)
            li = dn((-gx * LUZ[0] - gy * LUZ[1] + LUZ[2]) / n * m) / np.maximum(cov, 1e-6) + luz
            yy, xx = np.mgrid[y0:y0 + h, x0:x0 + w]
            if tex: li = li + tex * RUIDO[((yy - s.oy - o[1]) * 3).astype(int) % 256, ((xx - s.ox - o[0]) * 3).astype(int) % 256]
            if s.dith: li = li + s.dith * BAYER[yy % 4, xx % 4]
            lev = 1 + (li > .22) * 1 + (li > .62) * 1 + (li > .93) * 1
        else: lev = np.full((h, w), tono)
        pal = np.array(ram, np.uint8)
        if linea:
            e = dil(px) & ~px & (due >= 0); im[e, :3] = pal[0]; em[e] = 0
        im[px, :3] = pal[lev[px].astype(int)]; im[px, 3] = alfa; due[px] = s._id(ram); em[px] = 0
        if brilla: em[px, :3] = im[px, :3]; em[px, 3] = 255

    def l(s, ram, pts, g=1., tono=0, brilla=False, dentro=None):
        """Trazo fino (grietas, costuras, venas)."""
        pts = [V(*p) for p in pts]
        s.p(ram, [C(pts[i], pts[i + 1], g / 2) for i in range(len(pts) - 1)], linea=False, tono=tono, brilla=brilla, dentro=dentro, corte=.38)

    def d(s, x, y, col, w=1, h=1, brilla=False):
        """Bloque de píxeles exactos."""
        x, y = int(round(x + s.ox)), int(round(y + s.oy)); a, b = max(x, 0), max(y, 0)
        z = (slice(b, max(y + h, b)), slice(a, max(x + w, a)))
        s.im[z] = (*col, 255); s.due[z] = np.where(s.due[z] < 0, 0, s.due[z]); s.em[z] = (*col, 255) if brilla else 0
        if not s.ram: s.ram.append([col] * 5)

    def contorno(s):
        src = np.pad(s.due, 1, constant_values=-1); vac = s.due < 0
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            v = np.roll(src, (dy, dx), (0, 1))[1:-1, 1:-1]; e = vac & (v >= 0) & (s.im[..., 3] == 0)
            for k, r in enumerate(s.ram): s.im[e & (v == k)] = (*r[0], 255)
        return s

    def ojo(s, x, y, r, iris, mira=(1, 0), parpado=0, blanco=R5('5a5470 a79fc0 e6dff0 fbf6ff ffffff'), rasga=False):
        """Ojo con brillo propio. parpado: 0 abierto a 1 cerrado; positivo enojado si rasga."""
        s.p(blanco, E(x, y, r), R=r, linea=True, luz=.25)
        s.p(iris, E(x + mira[0] * r * .35, y + mira[1] * r * .35, r * .62), R=r, linea=False, luz=.2, brilla=True)
        q = (x + mira[0] * r * .45, y + mira[1] * r * .45)
        if r >= 2.2: s.p([(20, 8, 30)] * 5, E(*q, r * (.16 if rasga else .30), r * (.5 if rasga else .30)), linea=False, tono=0, corte=.4)
        if r >= 2.2: s.d(q[0] - r * .35, q[1] - r * .45, (255, 255, 255), max(1, int(r / 4)), max(1, int(r / 4)))


def guardar(cuadros, ruta, filas=None, brillo=True):
    """Arma la tira. cuadros: lista de filas de Lienzo. La mitad de abajo es la capa que brilla."""
    h, w = cuadros[0][0].im.shape[:2]; nc = max(len(f) for f in cuadros); nf = len(cuadros)
    hay = brillo and any(c.em[..., 3].any() for f in cuadros for c in f)
    im = np.zeros((h * nf * (2 if hay else 1), w * nc, 4), np.uint8)
    for j, f in enumerate(cuadros):
        for i, c in enumerate(f):
            im[j * h:(j + 1) * h, i * w:(i + 1) * w] = c.im
            if hay: im[(nf + j) * h:(nf + j + 1) * h, i * w:(i + 1) * w] = c.em
    escribir(Image.fromarray(im), ruta)
    return hay


def compactar(cuadros, ruta):
    """Lámina compacta: de cada cuadro guarda solo la caja que tiene dibujo (una vez si se repite), así ocupa mucha menos memoria.
    Devuelve si brilla, cuántas columnas tiene y dónde quedó cada cuadro: x, y, ancho, alto y corrimiento x, y (primero el cuerpo, después el brillo)."""
    nc = max(len(f) for f in cuadros); hay = any(c.em[..., 3].any() for f in cuadros for c in f)
    return hay, nc, empacar([None if i >= len(f) else f[i].em if k else f[i].im for k in range(1 + hay) for f in cuadros for i in range(nc)], ruta)


def empacar(celdas, ruta):
    unicas, de = {}, []
    for a in celdas:
        m = None if a is None else a[..., 3] > 0
        if m is None or not m.any(): de.append(None); continue
        ys, xs = np.nonzero(m.any(1))[0], np.nonzero(m.any(0))[0]; t = a[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; k = (t.shape, t.tobytes()); unicas.setdefault(k, t); de.append((k, int(xs[0]), int(ys[0])))
    orden = sorted(unicas, key=lambda k: (-k[0][0], -k[0][1], k[1])); mejor = None; W0 = max(k[0][1] for k in orden); area = sum((k[0][0] + 1) * (k[0][1] + 1) for k in orden)
    for W in sorted({max(W0, min(2048, int(area ** .5 * f))) for f in np.linspace(.7, 2.2, 40)}):  # prueba varios anchos y se queda con la lámina más chica
        estantes, pos, H = [], {}, 0
        for k in orden:
            h, w = k[0][:2]; e = next((e for e in estantes if e[1] + w <= W), None)
            if e is None: e = [H, 0]; estantes.append(e); H += h + 1  # un píxel libre entre cuadros
            pos[k] = (e[1], e[0]); e[1] += w + 1
        if mejor is None or W * H < mejor[0]: mejor = (W * H, W, H - 1, pos)
    _, W, H, pos = mejor; assert H <= 4096, 'lámina demasiado alta'
    im = np.zeros((H, W, 4), np.uint8)
    for k, (x, y) in pos.items(): im[y:y + k[0][0], x:x + k[0][1]] = unicas[k]
    escribir(Image.fromarray(im), ruta)
    return [int(v) for d in de for v in ((0,) * 6 if d is None else (*pos[d[0]], d[0][0][1], d[0][0][0], d[1], d[2]))]


def escribir(im, ruta):
    """PNG con paleta indexada cuando entra en 256 colores sin pérdida."""
    a = np.asarray(im); u, inv = np.unique(a.reshape(-1, 4), axis=0, return_inverse=True)
    if len(u) <= 256:
        p = Image.fromarray(inv.reshape(a.shape[:2]).astype(np.uint8), 'P')
        p.putpalette(u[:, :3].astype(np.uint8).tobytes()); p.save(ruta, optimize=True, transparency=bytes(u[:, 3].astype(np.uint8).tolist()))
    else: im.save(ruta, optimize=True)


def recortar(filas):
    """Ajusta todos los cuadros al mínimo tamaño que los contiene, sin mover el centro."""
    c0 = filas[0][0]; W, H = c0.w, c0.h; m = np.zeros((H, W), bool)
    for f in filas:
        for c in f: m |= c.im[..., 3] > 0
    ys, xs = np.nonzero(m)
    assert ys.min() > 0 and ys.max() < H - 1 and xs.min() > 0 and xs.max() < W - 1, 'el dibujo toca el borde: agrandar el lienzo'
    mx = max(W / 2 - xs.min(), xs.max() + 1 - W / 2); my = max(H / 2 - ys.min(), ys.max() + 1 - H / 2)
    mx, my = int(math.ceil(mx)) + 1, int(math.ceil(my)) + 1; z = (slice(H // 2 - my, H // 2 + my), slice(W // 2 - mx, W // 2 + mx))
    for f in filas:
        for c in f: c.im, c.em, c.due = c.im[z], c.em[z], c.due[z]; c.w, c.h = 2 * mx, 2 * my
    return 2 * mx, 2 * my
