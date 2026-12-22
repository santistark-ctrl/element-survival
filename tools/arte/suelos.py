"""Suelo de los mapas: texturas repetibles de 256x256 (una por material) y decoraciones.
Colores apagados a propósito: el suelo no tiene que competir con enemigos ni disparos."""
from poderes import *
from poderes import ajustar

N = 256
D_ = {}


# ─── Texturas ───
class Tex:
    """Lienzo que empalma en los cuatro bordes."""
    def __init__(s, tonos, sem, esc=3, corte=(-1.75, 1.05)):
        s.t = [hx(x) for x in tonos.split()]; s.r = np.random.default_rng(sem); yy, xx = np.mgrid[0:N, 0:N]
        v = np.roll(RUIDO, sem * 37, (0, 1)) + .35 * BAYER[yy % 4, xx % 4]
        s.a = np.array(s.t, np.uint8)[1 + (v > corte[1]) * 1 - (v < corte[0]) * 1]
    def d(s, x, y, i): s.a[int(y) % N, int(x) % N] = s.t[i]
    def xy(s): return s.r.integers(0, N, 2)
    def pasto(s, n, tono, alto=(2, 5)):
        for _ in range(n):
            x, y = s.xy(); h = s.r.integers(*alto); l = s.r.integers(-1, 2)
            for i in range(h): s.d(x + (l if i > h // 2 else 0), y - i, tono)
            if s.r.random() < .5: s.d(x + 1, y, tono); s.d(x + 2, y - 1, tono)
    def motas(s, n, tono, g=1):
        for _ in range(n):
            x, y = s.xy(); w = s.r.integers(1, g + 1)
            for i in range(w): s.d(x + i, y, tono)
    def piedritas(s, n, claro, oscuro):
        for _ in range(n):
            x, y = s.xy(); w = s.r.integers(2, 5)
            for i in range(w): s.d(x + i, y, claro); s.d(x + i, y + 1, oscuro)
    def grietas(s, n, tono, largo=(8, 26), brillo=None, recta=False):
        for _ in range(n):
            x, y = s.xy().astype(float); a = s.r.random() * TAU; q = s.r.integers(*largo)
            for i in range(q):
                s.d(x, y, tono)
                if brillo is not None: s.d(x, y + 1, brillo)
                x += cos(a); y += sin(a) * .7
                if not recta: a += (s.r.random() - .5) * 1.1


def pradera():
    a = Tex('1c3a26 274c30 2d5636 3a6a42 4f8a50', 1); a.pasto(420, 0); a.pasto(420, 3); a.pasto(50, 4)
    b = Tex('244a2e 33613c 3a6b42 487f4c 6aa256', 4); b.pasto(500, 0); b.pasto(520, 3); b.pasto(130, 4)
    c = Tex('2c2418 3f3524 483c29 5a4a31 73603f', 7); c.motas(500, 0, 3); c.motas(300, 3, 2); c.piedritas(60, 4, 0)
    return [a, b, c]
def cripta():
    a = Tex('0f0c14 17131d 1d1825 2a2434 3a3248', 2); a.motas(700, 0, 3); a.motas(260, 3, 2); a.piedritas(80, 4, 0)
    return [a]
def volcan():
    a = Tex('120c0d 1f1617 261b1b 352624 4a3630', 3); a.motas(600, 0, 3); a.motas(300, 3, 2); a.grietas(26, 0); a.piedritas(40, 4, 0)
    b = Tex('1c1312 30221f 392925 4a3630 634a40', 6); b.motas(500, 0, 3); b.motas(320, 3, 2); b.grietas(20, 0); b.piedritas(70, 4, 0)
    c = Tex('1a0806 3a120b 4e180c 7c260c c04a14', 9); c.motas(500, 0, 3); c.grietas(46, 3); c.grietas(16, 4, (4, 12)); c.motas(80, 4)
    return [a, b, c]
def glaciar():
    a = Tex('0c1420 111a29 162133 22344d 3c5a7a', 5); a.grietas(60, 3, (6, 24), recta=True); a.grietas(24, 0, (8, 26), 3); a.motas(160, 4)
    b = Tex('121c2c 1a2638 203048 2f4664 4d7094', 8); b.grietas(70, 3, (6, 26), recta=True); b.grietas(20, 0, (8, 26), 3); b.motas(200, 4)
    c = Tex('33496a 415c7e 4a688c 5a7a9e 82a4c2', 11); c.motas(420, 0, 4); c.motas(420, 3, 4); c.motas(150, 4)
    d = Tex('071524 0b2036 0e2942 174263 2c6a8e', 13); d.grietas(50, 3, (8, 30), recta=True); d.motas(130, 4)
    return [a, b, c, d]
def abismo():
    a = Tex('06040c 0b0813 100c1b 1b152c 3c2e64', 10); a.motas(500, 0, 3); a.motas(200, 3, 2); a.motas(70, 4)
    b = Tex('140a28 1e0f3c 27134c 381d68 7a52c8', 12); b.motas(400, 0, 4); b.motas(300, 3, 3); b.motas(70, 4)
    c = Tex('0a1230 0e1a40 13224e 1e336c 5a86d8', 14); c.motas(400, 0, 4); c.motas(300, 3, 3); c.motas(70, 4)
    return [a, b, c]
T_ = {f.__name__: f for f in (pradera, cripta, volcan, glaciar, abismo)}


# ─── Decoraciones: cada cuadro es una variante. La capa que brilla es la que late en el juego. ───
def deco(w, h, n):
    def g(f): D_[f.__name__] = dict(f=f, w=w, h=h, n=n); return f
    return g
def sombra(c, x, y, rx, ry, a=95):
    yy, xx = np.mgrid[0:c.h, 0:c.w]; m = ((xx + .5 - c.ox - x) / rx) ** 2 + ((yy + .5 - c.oy - y) / ry) ** 2 <= 1
    c.im[m & (c.im[..., 3] == 0)] = (5, 3, 12, a)
def capa(c, f):
    """Dibuja f solo en la capa de brillo."""
    q = Lienzo(c.w, c.h); f(q); m = q.im[..., 3] > 0; c.em[m] = q.im[m]
def piedra(c, R, x, y, r, v, k=0, tex=.16):
    n = 7; pts = [(x + cos(TAU * i / n + v) * r * (.8 + .3 * az(i, v + k)), y - r * .42 + sin(TAU * i / n + v) * r * .62 * (.85 + .25 * az(i, v + k + 3))) for i in range(n)]
    c.p(R, P(*pts), R=r * .7, tex=tex)

PAS = R5('14301e 26502c 3c7440 5a9850 86bc62'); PAS2 = R5('1a3818 356428 5a8e38 86b44a b4d86c'); PIE = R5('20282a 414e4a 66756a 8c9a88 b4beaa')
BAR = R5('1c1610 33291b 4a3c28 63523a 806c4e'); AGUA = R5('0c2234 163c54 215a78 3a82a0 86c0d4'); TRO = R5('20140e 3e2a1e 604432 86644a b08c68')
CRI = R5('0c0a12 2a2538 423b56 5e5676 8880a4'); MUS = R5('14201a 263a2a 3c5638 587448 7c9458'); HUE = R5('2a2430 6a6064 9a8e84 bcb09e dcd2be'); CERA = R5('3a3028 7c7058 aca07e d0c6a4 ece6cc')
ROC = R5('0e0809 241919 3a2a27 523c36 745850'); LAV = R5('2a0a06 6a1a08 b03a0a ec7a1c ffd06a')
NIE = R5('1c2c44 34506e 52749a 7a9cbe a8c6dc'); GLA = R5('0e1826 26374e 3e546e 5c7690 88a4ba'); CRH = R5('123048 2a6488 509cc0 8cd0e8 dcf6ff')
MET_ = R5('0a0716 1c1534 30264e 48396e 6e5a9c'); VIO = R5('1a0c3c 40208a 7040c8 a880f4 e4d4ff')


@deco(48, 48, 6)
def mata(c, v, t):
    R = PAS if v % 2 else PAS2; n = 6 + v % 3; h = 9 + v * 1.4
    for i in range(n):
        u = i / (n - 1) * 2 - 1; q = h * (.6 + .5 * az(i, v)) * (1 - .35 * abs(u)); c.p(R, T(curva((u * 3.4, 0), (u * 4, -q * .6), (u * 8 + az(i, v + 9) * 4 - 2, -q)), 1.5, .35), linea=False, tono=1 + (i * 7 + v) % 3)
@deco(48, 40, 6)
def flor(c, v, t):
    F = [R5('5a4408 b08a18 e8cc3c fff08c fffbe0'), R5('5a1c3c a84470 e080a8 ffb8d0 ffeef4'), R5('24205a 4c48a4 8480dc b8b8ff f0f0ff')][v % 3]
    for i in range(3):
        x, y = -8 + i * 8 + az(i, v) * 4, az(i, v + 2) * 6 - 2; c.l(PAS, [(x, y), (x, y - 6)], 1.2, 1); c.d(x + 1, y - 3, PAS[3])
        for a in range(4): q = pol(2, a * pi / 2, (x, y - 8)); c.d(q[0] - 1, q[1] - 1, F[3 if a in (2, 3) else 2], 2, 2)
        c.d(x - 1, y - 9, (120, 76, 24), 2, 2)
@deco(60, 48, 6)
def roca_pradera(c, v, t):
    r = 6 + v * 1.5; piedra(c, PIE, 0, 0, r, v)
    if v > 1: piedra(c, PIE, r * 1.05, 2, r * .5, v, 5)
    if v % 2: c.p(MUS, B((-r * .7, -r * .7), (0, -r * 1.05), (r * .4, -r * .8), (0, -r * .5)), linea=False, R=2, dentro=PIE)
    sombra(c, 2, 1, r * 1.3, r * .42)
@deco(72, 60, 5)
def arbusto(c, v, t):
    R = PAS if v % 2 else rampa('3c6e3a', (190, 220, 120))
    for i in range(7): x, y = (-13, -5, 5, 13, -8, 1, 9)[i] * (.7 + .06 * v), (-4, -3, -3, -4, -10, -13, -10)[i]; c.p(R, E(x, y, 6.5 + az(i, v) * 3), R=6, tex=.38)
    if v % 2 == 0:
        for i in range(5): c.d(-12 + i * 6 + az(i, v) * 3, -14 + az(i, v + 4) * 12, (190, 44, 66), 2, 2)
    sombra(c, 2, 2, 19, 6)
@deco(80, 48, 3)
def tronco(c, v, t):
    L_ = 15 + v * 4; c.p(TRO, C((-L_, -5), (L_, -5), 6.4), R=6, tex=.12)
    for i in range(3): c.l(TRO, [(-L_ + i * 9, -8 + i * 2), (-L_ + 10 + i * 9, -8 + i * 2)], 1, 1, dentro=TRO)
    c.p(TRO, E(L_ + 2, -5, 4, 6), linea=True, tono=3); c.p(TRO, E(L_ + 2, -5, 2.5, 4), linea=False, tono=2); c.p(TRO, E(L_ + 2, -5, 1, 1.8), linea=False, tono=1)
    c.p(MUS, B((-L_, -9), (-L_ * .4, -13), (2, -10), (-L_ * .4, -7.6)), R=3, tex=.2)
    sombra(c, 2, 1, L_ + 8, 5)
@deco(48, 40, 4)
def hongos(c, v, t):
    R = R5('3a100c 7c2a1e b04a32 d47c58 f4c4a0') if v % 2 == 0 else R5('2c1c0e 644022 96683a be9460 e4c698')
    for i in range(3):
        x, y, r = -8 + i * 8, (i % 2) * 4 - 1, 3.4 + az(i, v) * 2; c.p(CERA, C((x, y), (x, y - r - 1), 1.2, 1), R=2); c.p(R, B((x - r, y - r), (x - r * .7, y - r * 1.8), (x, y - r * 2.2), (x + r * .7, y - r * 1.8), (x + r, y - r)), R=r * .8); c.d(x - 1, y - r * 1.8, R[4])
@deco(190, 130, 5)
def charco(c, v, t):
    r = 38 + v * 9; f = lambda k, dy=0: B(*[(cos(TAU * i / 11) * r * k * (.92 + .16 * az(i, v)), dy + sin(TAU * i / 11) * r * .58 * k * (.92 + .16 * az(i, v))) for i in range(11)])
    c.p(BAR, f(1.12), R=4, tex=.2); c.p(AGUA, f(1), linea=False, tono=0); c.p(AGUA, f(.96, 1.5), linea=False, tono=1); c.p(AGUA, f(.7, 2), linea=False, tono=2)
    for i in range(6): x, y = (az(i, v) - .5) * r * 1.1, (az(i, v + 5) - .5) * r * .6; w = 4 + az(i, v + 7) * 8; c.d(x, y, AGUA[3], int(w)); c.d(x + 3, y + 2, AGUA[3], int(w * .5))
    if v % 2 == 0:
        x, y = r * .36, r * .12; c.p(PAS, [E(x, y, 8, 5), ('-', P((x, y), (x + 9, y - 5), (x + 9, y - 1)))], R=3); c.p(R5('5a1c3c a84470 e080a8 ffb8d0 ffeef4'), estrella(x - 1, y - 2, 4, 2, 5), linea=False, tono=3); c.d(x - 1, y - 3, (255, 220, 120), 2, 2)
    for i in range(3): x = -r * .9 + i * 5; c.p(PAS, T(curva((x, r * .3), (x, r * .1), (x + 2, r * .3 - 14 - i * 3)), 1.1, .4), linea=False, tono=2)

@deco(66, 66, 12)
def losa(c, v, t):
    b = mez((37, 32, 50), (56, 50, 74), az(v, 3)); R = [mez(b, (6, 4, 12), k) for k in (.75, .35)] + [b, mez(b, (170, 155, 210), .14), mez(b, (190, 175, 225), .25)]
    c.p(R, P((-30, -30), (30, -30), (30, 30), (-30, 30)), linea=False, tono=2)
    im = c.im[3:63, 3:63]; yy, xx = np.mgrid[0:60, 0:60]; q = np.roll(RUIDO, v * 41, (0, 1))[:60, :60] + BAYER[yy % 4, xx % 4] * .5; im[q > 1.25, :3] = R[3]; im[q < -1.25, :3] = mez(R[2], R[1], .55)
    for a, col in (((slice(0, 2), slice(0, 60)), R[4]), ((slice(0, 60), slice(0, 2)), R[3]), ((slice(57, 60), slice(0, 60)), R[1]), ((slice(0, 60), slice(58, 60)), R[1])): im[a][..., :3] = col
    for y, x in ((0, 0), (0, 59), (59, 0), (59, 59), (0, 1), (1, 0), (0, 58), (1, 59), (58, 0), (59, 1), (58, 59), (59, 58)): im[y, x] = 0
    if v in (3, 7, 9): c.l(R, [(-20 + v, -29), (-6, -8), (-10, 6), (8, 18), (10, 29)], 1.3, 0); c.l(R, [(-6, -8), (12, -14)], 1, 0); c.l(R, [(-4, -8), (-8, 6), (10, 18)], 1, 4)
    if v in (5, 9, 11):
        for i in range(9): c.p(MUS, E(-28 + az(i, v) * 14, -26 + i * 6, 3.5 + az(i, v + 1) * 3), linea=False, R=3, tex=.4, dentro=R)
    if v == 8: c.p(R, [E(0, 0, 17), ('-', E(0, 0, 14))], linea=False, tono=1); c.p(R, estrella(0, 0, 13, 5, 4), linea=False, tono=1)
@deco(56, 84, 5)
def lapida(c, v, t):
    R = CRI; h = 24 + v % 3 * 3
    if v == 3: c.p(R, [P((-3, 0), (3, 0), (3, -30), (-3, -30)), P((-10, -24), (10, -24), (10, -18), (-10, -18))], R=3, tex=.14)
    elif v == 4: c.p(R, P((-10, 0), (10, 0), (10, -9), (4, -14), (-1, -10), (-6, -17), (-10, -14)), R=4, tex=.14); c.p(R, P((8, 3), (19, 1), (20, -4), (11, -6)), R=3, tex=.14)
    else:
        c.p(R, B((-10, 0), (-10, -h * .7), (-6, -h), (6, -h), (10, -h * .7), (10, 0), (0, 1), n=4), R=4, tex=.14); c.l(R, [(0, -h + 5), (0, -h + 15)], 2, 0); c.l(R, [(-4, -h + 8), (4, -h + 8)], 2, 0)
        if v == 1: c.l(R, [(9, -h * .7), (3, -h * .4), (5, -4)], 1, 0)
    c.p(MUS, B((-11, 2), (-9, -4), (-4, -2), (2, -4), (5, 2)), R=2, tex=.3); sombra(c, 4, 1, 15, 4.5)
@deco(28, 40, 3)
def vela(c, v, t):
    h = 7 + v * 3; c.p(CERA, C((0, -1), (0, -h), 2.4, 2.2), R=2.4, luz=.05); c.p(CERA, B((-5, 1), (0, -2), (5, 1), (0, 3)), R=2); c.d(-2, -h + 1, CERA[4], 1, 4); c.d(0, -h - 3, (30, 20, 24), 1, 2); sombra(c, 1, 1, 7, 2.6)
@deco(64, 40, 4)
def huesos(c, v, t):
    def hueso(x0, y0, x1, y1): c.p(HUE, [C((x0, y0), (x1, y1), 1.4), E(x0 - 1, y0 - 1.6, 2), E(x0 - 1, y0 + 1.6, 2), E(x1 + 1, y1 - 1.6, 2), E(x1 + 1, y1 + 1.6, 2)], R=2)
    hueso(-13, 0, 3, 3)
    if v % 2: hueso(-8, 5, 7, -3)
    if v > 1: craneo(c, 11, -5, 6.5, HUE, HUE)
    c.em[:] = 0; sombra(c, 0, 4, 18, 4, 70)
@deco(48, 40, 4)
def roca_cripta(c, v, t):
    r = 5 + v * 1.4; piedra(c, CRI, 0, 0, r, v + 2); piedra(c, CRI, -r * 1.2, 2, r * .5, v); sombra(c, 1, 1, r * 1.5, r * .4)

@deco(76, 104, 5)
def pico(c, v, t):
    r = 9 + v * 2
    def aguja(x, y, r, h): c.p(ROC, P((x - r, y), (x - r * .45, y - h * .6), (x + r * .1, y - h), (x + r * .5, y - h * .5), (x + r, y)), R=r * .8, tex=.18); c.l(LAV, [(x - r * .1, y - 1), (x + r * .12, y - h * .3), (x - r * .05, y - h * .5)], 1.2, 2, brilla=True, dentro=ROC)
    if v % 2: aguja(-r * .8, -2, r * .6, r * 1.5)
    aguja(0, 0, r, r * 2.4); sombra(c, 4, 1, r * 1.5, r * .4)
@deco(56, 44, 5)
def roca_volcan(c, v, t):
    r = 6 + v * 1.7; piedra(c, ROC, 0, 0, r, v + 1, tex=.24)
    if v % 2 == 0: c.l(LAV, [(-r * .5, -r * .5), (0, -r * .3), (r * .4, -r * .7)], 1, 2, brilla=True, dentro=ROC)
    sombra(c, 1, 1, r * 1.3, r * .42)
@deco(120, 56, 5)
def grieta(c, v, t):
    p = [(-44, 0)]
    for i in range(7): p.append((p[-1][0] + 9 + az(i, v) * 4, (az(i, v + 3) - .5) * 22))
    ram = [(p[3], (p[3][0] + 10, p[3][1] - 14)), (p[5], (p[5][0] + 8, p[5][1] + 13))]
    c.l(ROC, p, 5, 0); [c.l(ROC, r, 3.4, 0) for r in ram]; c.l(LAV, p, 2.4, 1); [c.l(LAV, r, 1.6, 1) for r in ram]
    capa(c, lambda q: (q.l(LAV, p, 2.4, 2), [q.l(LAV, r, 1.6, 2) for r in ram], q.l(LAV, p, 1, 4)))
@deco(48, 36, 2)
def hueso_quemado(c, v, t): huesos(c, v * 2, t); c.im[..., :3] = (c.im[..., :3] * (.62, .5, .46)).astype(np.uint8)
@deco(200, 140, 5)
def pozo_lava(c, v, t):
    r = 38 + v * 9; f = lambda k, j=0: B(*[(cos(TAU * i / 11) * r * k * (.9 + .2 * az(i, v + j)), sin(TAU * i / 11) * r * .6 * k * (.9 + .2 * az(i, v + j))) for i in range(11)])
    c.p(ROC, f(1.18), R=6, tex=.3); c.p(LAV, f(1), linea=False, tono=1); c.p(LAV, f(.9), linea=False, tono=2); c.p(LAV, f(.58, 4), linea=False, tono=3)
    for i in range(7): a, d = az(i, v) * TAU, r * (.25 + .5 * az(i, v + 2)); c.p(ROC, E(cos(a) * d, sin(a) * d * .55, 3 + az(i, v + 4) * 6, 2 + az(i, v + 6) * 3, az(i) - .5), linea=False, tono=1, corte=.6)
    def g(q):
        q.p(LAV, f(.9), linea=False, tono=3); q.p(LAV, f(.52, 4), linea=False, tono=4)
        for i in range(5): a = az(i, v + 8) * TAU; q.l(LAV, [pol(r * .3, a), (cos(a + .3) * r * .8, sin(a + .3) * r * .45)], 1.6, 4)
    capa(c, g); m = (c.em[..., 3] > 0) & (c.due == c._id(ROC)); c.em[m] = 0

@deco(84, 96, 5)
def cristal_hielo(c, v, t):
    for i, (x, h, l) in enumerate(((-9, 17, -5), (9, 20, 6), (0, 29, 0))):
        h += v * 1.6; w = 5.5; c.p(CRH, P((x - w, 0), (x + l - w * .7, -h * .82), (x + l, -h), (x + l * .9, 1)), linea=True, tono=3 if i == 2 else 2); c.p(CRH, P((x + l * .9, 1), (x + l, -h), (x + l + w * .7, -h * .8), (x + w, 0)), linea=False, tono=1); c.l(CRH, [(x - w * .4, -3), (x + l - w * .4, -h * .78)], 1, 4, brilla=True, dentro=CRH)
    c.p(NIE, B((-17, 2), (-10, -3), (0, -1), (10, -4), (17, 2), (0, 4)), R=3); sombra(c, 4, 3, 21, 5)
@deco(80, 44, 5)
def monticulo(c, v, t):
    r = 13 + v * 3; c.p(NIE, B((-r, 0), (-r * .6, -r * .4), (0, -r * .55), (r * .5, -r * .3), (r, 0), (0, 2)), R=r * .4, tex=.12, luz=-.05); c.d(-r * .3, -r * .35, NIE[4], 3); sombra(c, 2, 1, r * 1.1, 4, 70)
@deco(56, 44, 5)
def roca_glaciar(c, v, t):
    r = 6 + v * 1.6; piedra(c, GLA, 0, 0, r, v + 3); c.p(NIE, B((-r * .8, -r * .6), (-r * .3, -r * 1.02), (r * .4, -r * .95), (r * .7, -r * .6), (0, -r * .5)), linea=False, tono=3, dentro=GLA); sombra(c, 1, 1, r * 1.3, r * .42)
@deco(80, 60, 4)
def grieta_hielo(c, v, t):
    p = [(-26, az(1, v) * 8 - 4), (-12, az(2, v) * 14 - 7), (2, az(3, v) * 8 - 4), (14, az(4, v) * 16 - 8), (28, az(5, v) * 8)]
    for q in (p, [p[1], (p[1][0] + 8, p[1][1] + 15)], [p[3], (p[3][0] + 6, p[3][1] - 14)]): c.l(CRH, [(a, b + 1) for a, b in q], 1.2, 1); c.l([(6, 14, 26)] * 5, q, 1.7, 0)
@deco(190, 130, 5)
def laguna_hielo(c, v, t):
    r = 38 + v * 9; f = lambda k: P(*[(cos(TAU * i / 9) * r * k * (.86 + .24 * az(i, v)), sin(TAU * i / 9) * r * .6 * k * (.86 + .24 * az(i, v))) for i in range(9)]); A = R5('0a1c30 123450 1c4a6c 306c92 7cbcd8')
    c.p(NIE, f(1.09), R=3, luz=-.1); c.p(A, f(1), linea=False, tono=1); c.p(A, f(.82), linea=False, tono=2)
    for i in range(5): x, y = (az(i, v) - .5) * r * .9, (az(i, v + 5) - .5) * r * .5; L_ = 7 + az(i, v + 7) * 14; c.l(A, [(x, y), (x + L_, y - L_ * .5)], 1.6, 3, dentro=A)
    c.l(A, [(-r * .4, 0), (-r * .15, -r * .22)], 2.4, 4, brilla=True, dentro=A)

@deco(60, 70, 5)
def meteorito(c, v, t):
    r = 8 + v * 1.6; c.p(MET_, P((-r, -14), (-r * .4, -14 - r), (r * .7, -14 - r * .7), (r, -14 + r * .2), (r * .2, -14 + r * 1.2)), R=r * .7, tex=.2); c.l(VIO, [(-r * .4, -15), (0, -13), (r * .3, -17)], 1.2, 3, brilla=True, dentro=MET_); sombra(c, 0, 4, r * .9, 3)
@deco(52, 44, 6)
def runa(c, v, t):
    g = [[(0, -8), (0, 8)], [(-6, -3), (6, 3)]] if v == 0 else [[(-5, 5), (0, -7), (5, 5)], [(-3, 1), (3, 1)]] if v == 1 else [[(-5, -5), (5, -5), (-5, 5), (5, 5)]] if v == 2 else [[(0, -8), (0, 8)], [(0, -3), (6, -7)], [(0, 1), (6, -3)]] if v == 3 else [[(-6, 0), (0, -6), (6, 0), (0, 6), (-6, 0)], [(0, -2), (0, 2)]] if v == 4 else [[(-4, -7), (4, 0), (-4, 7)], [(-4, 0), (1, 0)]]
    e = lambda p: [(x, y * .75) for x, y in p]
    def z(q, a, b): q.p(VIO, [E(0, 0, 15, 11), ('-', E(0, 0, 13.4, 9.6))], linea=False, tono=a); [q.l(VIO, e(p), 1.7, b) for p in g]; [q.d(*pol(15, i * pi / 2 + .78) * V(1, .74), VIO[b], 2, 2) for i in range(4)]
    z(c, 0, 1); capa(c, lambda q: z(q, 2, 3))
@deco(60, 64, 4)
def cristal_vacio(c, v, t):
    for x, h, l in ((-6, 13, -4), (6, 16, 4), (0, 24, 0)):
        h += v * 1.5; w = 4; c.p(VIO, P((x - w, 0), (x + l, -h), (x + l * .6, 1)), tono=2); c.p(VIO, P((x + l * .6, 1), (x + l, -h), (x + w, 0)), linea=False, tono=1); c.l(VIO, [(x - 1.4, -3), (x + l - .6, -h * .8)], 1, 4, brilla=True, dentro=VIO)
    sombra(c, 3, 1, 14, 4)
@deco(190, 130, 5)
def grieta_vacio(c, v, t):
    r = 36 + v * 9; f = lambda k, y=0: P(*[(cos(TAU * i / 12) * r * k * (.62 + .5 * az(i, v)), y + sin(TAU * i / 12) * r * .56 * k * (.62 + .5 * az(i, v))) for i in range(12)]); H_ = R5('030108 080416 10082a 1c1044 7a60d0')
    c.p(MET_, f(1.12), R=4, tex=.2); c.p(VIO, f(1.0), linea=False, tono=0); c.p(H_, f(.95, 2), linea=False, tono=0); c.p(H_, f(.6, 3), linea=False, tono=1)
    for i in range(14): c.d((az(i, v) - .5) * r * 1.0, 2 + (az(i, v + 5) - .5) * r * .5, H_[4] if i % 3 else (120, 170, 255), 1 + (i % 5 == 0), 1 + (i % 5 == 0))
    n = 12; b = [(cos(TAU * i / n) * r * .98 * (.62 + .5 * az(i % n, v)), sin(TAU * i / n) * r * .55 * (.62 + .5 * az(i % n, v))) for i in range(n + 1)]
    capa(c, lambda q: q.l(VIO, b, 1.8, 2))

# lo que se mueve
@deco(24, 28, 6)
def llama_vela(c, v, t): llama(c, 0, 0, 2.7, 9 + onda(t, .2) * 1.2, t)
@deco(20, 20, 6)
def burbuja_lava(c, v, t):
    k = v / 5
    if k < .7: c.p(LAV, E(0, 0, 1.5 + k * 5, 1 + k * 3.6), R=3, luz=.2, linea=False); c.d(-1, -2, LAV[4], 2)
    else: [c.d(*pol(5 + k * 2, i * TAU / 6) * V(1, .7), LAV[4], 1 + (i % 2)) for i in range(6)]
@deco(24, 16, 6)
def ojo_vacio(c, v, t):
    a = (0, .6, 2, 3.4, 3.4, 2)[v]
    if a < 1: c.l(VIO, [(-6, 0), (6, 0)], 1, 1)
    else: c.p(VIO, E(0, 0, 7, a), linea=False, tono=0); c.p(R5('5a1070 a030c8 ea80fc ffc0ff ffffff'), E(0, 0, min(2.2, a)), linea=False, tono=2); c.d(0, -1, (20, 6, 30), 1, 2)


def generar(cat, id):
    if cat == 'tiles':
        ts = T_[id](); c = Lienzo(N, N * len(ts)); c.im[..., :3] = np.concatenate([t.a for t in ts]); c.im[..., 3] = 255
        return [[c]], dict(fw=N, fh=N, frames=1, mats=len(ts))
    d = D_[id]; cu = []
    for i in range(d['n']):
        c = Lienzo(d['w'], d['h']); d['f'](c, i, i / d['n']); cu.append(c)
        # el contorno va antes que la sombra: se rehace solo sobre las piezas pintadas
        s = (c.im[..., 3] > 0) & (c.im[..., 3] < 255); g = c.im[s].copy(); c.im[s] = 0
        if id not in ('losa', 'grieta', 'grieta_hielo', 'runa', 'mata', 'flor', 'llama_vela', 'burbuja_lava', 'ojo_vacio'): c.contorno()
        z = np.zeros_like(c.im); z[s] = g; v = c.im[..., 3] == 0; c.im[v] = z[v]
    ajustar(cu, id); return [cu], dict(fw=cu[0].w, fh=cu[0].h, ax=int(round(cu[0].ox)), ay=int(round(cu[0].oy)), frames=d['n'], fps=9)
