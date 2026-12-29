"""Sprites de los 89 poderes, más habilidades de clase y disparos enemigos.
Los que apuntan miran a la derecha (+x). t = fase del ciclo 0..1; k = avance 0..1 en las animaciones de una sola vez."""
from enemigos import *
from motor import estrella  # hay un enemigo con el mismo nombre
from jefes import ORO

MARGEN = 24

FUE = LAVA
AGU = R5('0c3470 1f6fd0 46b4f4 a8ecff ffffff'); TIE = R5('3a261c 7a5238 b08458 dcbc88 f6e4bc'); AIR = R5('4a6478 9ab8c8 d4e8f0 f4fcff ffffff')
LUZ_ = R5('9a5c10 f0b030 ffe468 fff8b8 ffffff'); OSC_ = R5('140828 3a1c6a 6a40b0 a888ec e8dcff'); NAT = R5('16401e 2f7a30 5cb43c a4e05c e8ffb0')
RAY = R5('8a5608 f4b818 fff040 fffbb0 ffffff'); SAN = R5('3a0410 9a0c20 e02838 ff7a78 ffd8d0'); MET = R5('2a3444 66788c a8b8c8 e0eaf2 ffffff')
ARE = R5('6a4418 c08c3c ecc870 fff0b4 ffffff'); ESP = R5('1a4a5e 4a9cb0 9ae4ec dcffff ffffff'); ENE = R5('4a1470 a03cd0 dc84f8 f8d0ff ffffff')
VAC = R5('0e0424 3a1880 7a48d8 c09cff ffffff'); VEN = R5('1e3a10 5a8a1c 9ccc34 dcf47c ffffe0'); LOD = R5('241a10 4e3a22 7a5c34 a88850 d4bc88')
CARNE = R5('4a1428 a02848 e85878 ffa8a8 ffe0d8')
G_ = {}


def poder(w, h, n=6, fps=12, una=False, **meta):
    """una=True: animación de una sola vez. El resto de los datos van al manifest para que el juego sepa cómo ubicarlo."""
    def deco(f): G_[f.__name__] = dict(f=f, w=w, h=h, n=n, fps=fps, una=una, meta=meta); return f
    return deco
def az(i, k=0): return (sin(i * 127.1 + k * 311.7 + 1.3) * 43758.5453) % 1


# ─── Piezas comunes ───
def llama(c, x, y, a, h, t, R=FUE, inc=0, brilla=True):
    """Lengua de fuego con la base en (x, y)."""
    o = onda(t) * a * .35; q = lambda u, v: V(x, y) + rot((u * a + o * max(0, -v) ** 1.5, v * h), inc)
    c.p(R, B(q(0, .06), q(-1, -.1), q(-.86, -.42), q(-.4 + .2 * onda(t, .3), -.66), q(.1, -1.02), q(.36, -.62), q(.92, -.36), q(1, -.08)), R=a * 1.1, luz=.1, brilla=brilla)
    c.p(R, B(q(0, 0), q(-.5, -.12), q(-.3, -.36), q(.08, -.62), q(.42, -.3), q(.5, -.1)), linea=False, tono=4, brilla=brilla)
def rayo(c, pts, g, R=RAY, sem=0, amp=6, brilla=True):
    """Descarga en zigzag que pasa por pts."""
    out = [V(*pts[0])]
    for a, b in zip(pts[:-1], pts[1:]):
        a, b = V(*a), V(*b); d = b - a; L_ = np.hypot(*d); n = max(2, int(L_ / 11)); u = V(-d[1], d[0]) / max(L_, 1)
        out += [a + d * i / n + u * (az(i, sem) - .5) * 2 * amp for i in range(1, n)] + [b]
    for i in range(len(out) - 1): c.p(R, C(out[i], out[i + 1], g, g * .85), linea=False, tono=1, brilla=brilla)
    for i in range(len(out) - 1): c.p(R, C(out[i], out[i + 1], g * .5), linea=False, tono=4, brilla=brilla)
def chispa(c, x, y, r, R, tono=4, giro=0):
    c.p(R, estrella(x, y, r, r * .3, 4, giro), linea=False, tono=tono, brilla=True)
def nube(c, R, n, r, rb, t, tex=.25, ap=.8, sem=0, brilla=False, luz=0):
    for i in range(n):
        a = TAU * i / n + .4; d = r * (.55 + .45 * az(i, sem)); f = 1 + .14 * onda(t, az(i, sem + 5)); c.p(R, E(cos(a) * d, sin(a) * d * ap, rb * f * (.7 + .5 * az(i, sem + 2))), R=rb, tex=tex, luz=luz, brilla=brilla)
    c.p(R, E(0, 0, r * .8, r * .8 * ap), R=rb * 1.4, tex=tex, linea=False, luz=luz, brilla=brilla)
def craneo(c, x, y, r, R=HUESO, ojos=FUE, ab=0):
    c.p(R, E(x + r * .1, y + r * .82 + ab * r * .3, r * .55, r * .36), R=r * .4, luz=-.1); c.p(R, [E(x, y, r, r * .9), E(x + r * .1, y + r * .5, r * .66, r * .4)], R=r * .8, luz=.08)
    for l in (-1, 1): c.p(INK, E(x + l * r * .4 + r * .08, y + r * .08, r * .28, r * .32)); c.p(ojos, E(x + l * r * .4 + r * .1, y + r * .08, max(1, r * .14)), tono=3, brilla=True, linea=False)
    if r > 5: c.p(INK, P((x, y + r * .4), (x + r * .2, y + r * .4), (x + r * .1, y + r * .6)), tono=0, linea=False); colmillos(c, x + r * .1, y + r * .72, r * .44, 4, r * .24)
def carita(c, x, y, e=1, R=INK):
    for l in (-1, 1): c.p(R, E(x + l * 2.6 * e, y, 1.5 * e, 2.1 * e), tono=0, linea=False)
    c.p(R, E(x, y + 5 * e, 1.7 * e, 2.4 * e), tono=0, linea=False)
def hoja(c, x, y, l, a, R=NAT, g=.34):
    q = lambda u, v: V(x, y) + rot((u * l, v * l), a); c.p(R, B(q(0, 0), q(.35, -g), q(1, 0), q(.35, g)), R=l * .3, luz=.05); c.l(R, [q(.1, 0), q(.8, 0)], 1, 1, dentro=R)
def copo(c, x, y, r, R=HIELO, giro=0, g=1.2):
    for i in range(6):
        a = giro + i * pi / 3; c.l(R, [(x, y), pol(r, a, (x, y))], g, 3, brilla=True)
        if r > 4:
            for l in (-1, 1): c.l(R, [pol(r * .6, a, (x, y)), pol(r * .9, a + l * .36, (x, y))], g, 3, brilla=True)
def sierra(c, r, n, giro, R=MET, x=0, y=0, curva_=.5):
    for i in range(n): a = giro + TAU * i / n; c.p(R, P(pol(r * .5, a - .5, (x, y)), pol(r, a + curva_, (x, y)), pol(r * .62, a + .42, (x, y)), pol(r * .3, a + .6, (x, y))), R=r * .25, luz=.1)
def daga(c, s, R, M, G=ORO, l=2.6):
    c.p(M, C((-s * 1.7, 0), (-s * .7, 0), s * .26), R=s * .3); c.p(G, E(-s * 1.95, 0, s * .34), R=s * .3)
    c.p(R, P((-s * .5, -s * .52), (s * l * .72, -s * .4), (s * l, 0), (s * l * .72, s * .4), (-s * .5, s * .52)), R=s * .5, tono=2); c.p(R, P((-s * .5, -s * .5), (s * l * .72, -s * .38), (s * l, 0), (-s * .5, 0)), linea=False, tono=3)
    c.p(G, C((-s * .5, -s * .95), (-s * .5, s * .95), s * .26), R=s * .3)


# ═══ Proyectiles ═══
@poder(80, 44)
def bola_fuego(c, t, s=9):
    for a, y, l in ((5, 0, 26), (3.6, -4.5, 19), (3.6, 4.5, 18)): llama(c, 1, y, a * 1.1, l + 3 * onda(t, y * .1), t + y * .07, inc=-pi / 2)
    c.p(FUE, E(0, 0, s), R=s, luz=.12, brilla=True); c.p(FUE, E(2, 0, s * .55), tono=4, linea=False, brilla=True)
    for i in range(3): u = (t + i / 3) % 1; c.d(-14 - u * 16, (az(i) - .5) * 14, FUE[3 - int(u * 2)], 2, 2, True)
@poder(40, 40, fps=8)
def burbujas(c, t, s=8):
    k = onda(t) * .8; c.p(R5('1a5aa0 2f86d8 5cc0f4 b8f0ff ffffff'), [E(0, 0, s + k, s - k), ('-', E(0, 0, s - 2 + k, s - 2 - k))], R=4, tono=2); c.p(AGU, E(0, 0, s - 2 + k, s - 2 - k), linea=False, tono=2, alfa=120)
    c.p(AGU, E(-3, -3.4, 2.4, 1.5, -.7), tono=4, linea=False, brilla=True); c.d(3, 3, AGU[3], 2, 1); c.p(AGU, E(8.6 + k, -7, 2), tono=3); c.p(AGU, E(-9, 6 - k, 1.5), tono=3)
@poder(60, 36, n=4)
def fragmento_hielo(c, t, s=7):
    gema(c, 0, 0, 5, 14, HIELO, pi / 2, True); gema(c, -7, -4, 2.4, 6, HIELO, pi / 2 + .5, True); gema(c, -7, 4, 2.4, 6, HIELO, pi / 2 - .5, True)
    for i in range(2): u = (t + i / 2) % 1; c.d(-12 - u * 8, -3 + i * 5, HIELO[4], 2, 1, True)
    chispa(c, 6 - 8 * t, -2, 2.6, HIELO)
@poder(56, 32, n=4)
def espinas_sangre(c, t, s=6):
    c.p(SAN, B((16, 0), (4, -4.6), (-9, -4), (-13, -6), (-10, 0), (-13, 6), (-9, 4), (4, 4.6)), R=4, luz=.05); c.p(SAN, B((13, -.6), (2, -2.6), (-6, -2), (2, -.6)), tono=3, linea=False)
    for l in (-1, 1): c.p(SAN, P((-2, l * 3), (-7, l * 8), (-7, l * 3)), R=2)
    for i in range(3): u = (t + i / 3) % 1; c.p(SAN, E(-13 - u * 9, (i - 1) * 2.6, 1.7 * (1 - u) + .5), tono=2)
@poder(48, 48, n=4, fps=18)
def cuchillas_metal(c, t, s=8):
    sierra(c, 16, 4, -TAU / 4 * t); c.p(MET, E(0, 0, 4.4), R=4); c.p(ROJO, E(0, 0, 1.7), tono=2, brilla=True)
@poder(56, 48, n=4)
def cuchillas_viento(c, t, s=7):
    c.p(AIR, [B((13, 0), (7, -12), (-6, -17), (1, -8), (3.4, 0), (1, 8), (-6, 17), (7, 12))], R=5, luz=.15, brilla=True)
    for i, y in enumerate((-9, 0, 9)): x = -3 - 6 * ((t + i / 3) % 1); c.l(AIR, [(x - 9 + abs(y) * .4, y), (x, y)], 1.6, 3)
@poder(88, 52, fps=10)
def proyeccion(c, t, s=14):
    c.p(ESP, B((14, -3), (8, -12), (-4, -12), (-16, -7 + 2 * onda(t)), (-31, -4 + 5 * onda(t, .2)), (-19, 1 + 2 * onda(t, .1)), (-28, 8 + 4 * onda(t, .4)), (-13, 9), (0, 13), (12, 8)), R=11, luz=.08, brilla=True)
    for x in (2, 9): c.p(INK, E(x, -2, 1.9, 3)); c.d(x, -3, ESP[4], 1, 2, True)
    c.p(INK, E(6.4, 5, 2.6, 2.4 + onda(t)), tono=0); c.p(ESP, T([(4, 9), (13, 11), (20, 8 + 2 * onda(t))], 2.8, 1.6), R=2.4, luz=.2)
@poder(52, 52, n=8)
def orbe_luz(c, t, s=9):
    chispa(c, 0, 0, 20 + 2 * onda(t), LUZ_, 2, TAU / 4 * t); chispa(c, 0, 0, 14, LUZ_, 3, TAU / 4 * t + pi / 4); c.p(LUZ_, E(0, 0, 8), R=8, luz=.15, brilla=True); c.p(LUZ_, E(-1, -1, 4), tono=4, linea=False, brilla=True)
@poder(64, 36, n=4)
def dagas_sombra(c, t, s=6):
    for i in range(3): u = (t + i / 3) % 1; c.p(OSC_, E(-10 - u * 12, (i - 1) * 3.4, 3 * (1 - u) + .6), tono=1, linea=False, alfa=200)
    daga(c, s, OSC_, INK, VIOL)
@poder(48, 48, n=8, fps=8)
def esporas(c, t, s=7):
    for i in range(9): a = TAU * i / 9 + .3 * onda(t); p = pol(12.5 + onda(t, i * .2), a); c.l(NAT, [pol(6, a), p], 1.2, 1); c.p(VEN, E(*p, 1.9), tono=3, brilla=i % 2 == 0)
    c.p(NAT, E(0, 0, 8), R=8, tex=.3); 
    for x, y, r in ((-3, -2, 1.8), (3, 2, 2), (2.6, -4, 1.2)): c.p(NAT, E(x, y, r), tono=1, linea=False)
@poder(60, 28, n=4)
def dardos(c, t, s=5):
    c.p(MET, P((17, 0), (6, -2.6), (6, 2.6)), R=2); c.p(VEN, C((5, 0), (-6, 0), 2.2), R=2, brilla=True)
    for l in (-1, 1): c.p(ROJO, P((-5, 0), (-9, l * 5.6), (-15, l * 5.6), (-12, 0)), R=2)
    u = t; c.p(VEN, E(11 - u * 4, 3 + u * 5, 1.6), tono=3, brilla=True)
@poder(120, 48, fps=12)
def lanza_glacial(c, t, s=12):
    c.p(AGU, T([(-46 + i * 7, 7 * onda(-t, i * .16)) for i in range(9)], 1, 4), R=3, luz=.1, brilla=True); c.p(HIELO, P((-34, -2.4), (14, -3.4), (14, 3.4), (-34, 2.4)), R=3, luz=.1)
    gema(c, 28, 0, 9, 24, HIELO, pi / 2, True); gema(c, 13, -8, 3.6, 11, HIELO, pi / 2 + .5, True); gema(c, 13, 8, 3.6, 11, HIELO, pi / 2 - .5, True); chispa(c, 40 - 30 * t, -3, 4, HIELO)
@poder(68, 40, n=4)
def dagas_del_vacio(c, t, s=6):
    c.p(VAC, P((22, 0), (10, -5), (7, -2.4), (2, -7), (-2, -3), (-6, -5), (-6, 5), (-2, 3), (2, 7), (7, 2.4), (10, 5)), R=4, luz=.1, brilla=True); c.p(INK, E(1, 0, 3.4)); c.p(VIOL, E(1, 0, 1.4 + .5 * onda(t)), tono=3, brilla=True)
    for i in range(3): u = (t + i / 3) % 1; gema(c, -11 - u * 11, (i - 1) * 5, 1.8, 3.4, VAC, u * 3, True)
@poder(88, 88, n=8, fps=10)
def sol_naciente(c, t, s=18):
    for i in range(8): a = TAU * (i + t) / 8; llama(c, *pol(13, a), 6.4, 23 + 3 * onda(t * 2, i * .5), t * 2 + i * .3, inc=a + pi / 2)
    c.p(LUZ_, E(0, 0, 18), R=18, luz=.05, brilla=True); c.p(FUE, [E(0, 0, 14.4), ('-', E(0, 0, 12.8))], tono=2, linea=False, brilla=True)
    for x in (-3, 7): c.p(FUE, E(x, -2, 2, 3.4), tono=1, linea=False)
    c.l(FUE, curva((-4, 5), (2, 10), (9, 4.6)), 2, 1)
@poder(68, 68, n=4, fps=20, lum=.2)
def huracan_de_cuchillas(c, t, s=9):
    a = -TAU / 3 * t
    for i in range(3): b = a + TAU * i / 3; c.p(AIR, T([pol(26, b + .3 + j * .13) for j in range(8)], 2, .6), tono=3, linea=False, brilla=True); c.p(MET, B(pol(4, b - .7), pol(17, b - .5), pol(25, b + .25), pol(15, b + .2), pol(6, b + .7)), R=4, luz=.15)
    c.p(AIR, E(0, 0, 5), R=4, brilla=True); c.p(INK, E(0, 0, 1.7), tono=0)
@poder(64, 48, n=8, fps=10)
def constelacion(c, t, s=10):
    q = [(-9, 6), (-17, -3), (-26, 5)]; c.l(LUZ_, [(0, 0), *q], 1.2, 3, brilla=True)
    for i, p in enumerate(q): chispa(c, *p, 5 - i + onda(t, i * .3), LUZ_)
    c.p(LUZ_, estrella(4, 0, 15, 6.6, 5, -pi / 2 + TAU / 5 * t), R=6, luz=.12, brilla=True); c.p(LUZ_, E(4, 0, 4), tono=4, linea=False, brilla=True)
@poder(76, 44, n=4)
def tormenta_de_dagas(c, t, s=7):
    for l in (-1, 0, 1): llama(c, -4, l * 4, 4, 22 + 3 * onda(t, l * .3), t + l * .3, OSC_, -pi / 2)
    c.p(OSC_, P((-4, -10), (4, -5), (27, 0), (4, 5), (-4, 10), (0, 0)), R=5, luz=.12); c.p(VIOL, P((2, -1.4), (20, 0), (2, 1.4)), tono=3, linea=False, brilla=True); c.p(ROJO, E(0, 0, 2.6), tono=3, brilla=True)
@poder(100, 60, n=8, fps=12)
def cero_absoluto(c, t, s=10):
    c.p(HIELO, P((-38, -1.6), (12, -3), (12, 3), (-38, 1.6)), R=3, luz=.15, brilla=True); gema(c, 26, 0, 8, 20, HIELO, pi / 2, True); copo(c, 2, 0, 22, HIELO, TAU / 6 * t, 2.2); c.p(HIELO, E(2, 0, 5.4), R=5, brilla=True)
    for i in range(3): u = (t + i / 3) % 1; copo(c, -18 - u * 20, (i - 1) * 9, 3.4, HIELO, u, 1)
@poder(60, 56, n=8, fps=9)
def plaga(c, t, s=8):
    nube(c, VEN, 7, 11, 7, t, brilla=True); craneo(c, 1, -1, 8, HUESO, VEN, .5 + .5 * onda(t))
    for i in range(5): a = TAU * (t + i / 5); c.d(18 * cos(a + i), 13 * sin(a * 2 + i), (20, 26, 14), 2, 2); c.d(18 * cos(a + i), 13 * sin(a * 2 + i) - 1, (220, 240, 220), 1, 1)


# ═══ Órbitas ═══
@poder(48, 48, n=8, fps=10)
def rocas_orbitales(c, t, s=12):
    a = TAU * t; c.p(TIE, P(*[pol(13 * (.86 + .22 * az(i)), a + TAU * i / 9) for i in range(9)]), R=7, tex=.25)
    for i, r in ((0, 7), (4, 6)): c.l(TIE, [pol(r, a + i), pol(2, a + i + .5), pol(6, a + i + 2)], 1.4, 0, dentro=TIE)
@poder(60, 64, n=6, fps=8)
def escudo_metal(c, t, s=18):
    c.p(MET, B((-16, -17), (0, -21), (16, -17), (16, 2), (9, 15), (0, 22), (-9, 15), (-16, 2), n=3), R=7); c.p(R5('16305e 24509a 3f7cd8 86b8ff e0f0ff'), B((-11, -12), (0, -15), (11, -12), (11, 1), (6, 10), (0, 15), (-6, 10), (-11, 1), n=3), R=8, linea=True)
    c.p(ORO, P((0, -10), (4, -1), (0, 9), (-4, -1)), R=3, luz=.1); c.p(ORO, C((-7, -2), (7, -2), 1.6), R=2)
    if t < .5: c.p(MET, P((-14 + t * 50, -16), (-10 + t * 50, -16), (-18 + t * 50, 12), (-22 + t * 50, 12)), tono=4, linea=False)
@poder(72, 72, n=8, fps=12)
def nucleo(c, t, s=20):
    for i in range(3):
        a = i * pi / 3 + .2; c.p(ENE, T([rot((25 * cos(u), 8.5 * sin(u)), a) for u in np.linspace(0, TAU, 30)], .9, .9), tono=2, brilla=True)
    c.p(ENE, E(0, 0, 11 + onda(t)), R=11, luz=.1, brilla=True); c.p(ENE, E(0, 0, 5), tono=4, linea=False, brilla=True)
    for i in range(3): u = TAU * (t + i / 3); c.p(ENE, E(*rot((25 * cos(u), 8.5 * sin(u)), i * pi / 3 + .2), 3.4), R=3, luz=.2, brilla=True)
@poder(60, 60, n=8, fps=10)
def magma(c, t, s=16):
    a = TAU * t; R = rampa('5a4048'); 
    for i in range(6): llama(c, *pol(12, TAU * i / 6), 4, 11 + 2 * onda(t * 2, i * .3), t * 2 + i * .4, inc=TAU * i / 6 + pi / 2)
    c.p(R, P(*[pol(16 * (.88 + .2 * az(i, 3)), a + TAU * i / 9) for i in range(9)]), R=9, tex=.2)
    for i in range(4): b = a + i * 1.6; c.l(FUE, [pol(15, b), pol(9, b + .3), pol(8, b + .9), pol(3, b + .5)], 2, 2 + i % 2, brilla=True, dentro=R)
@poder(56, 56, n=4, fps=20)
def tormenta_magnetica(c, t, s=12):
    sierra(c, 18, 6, -TAU / 6 * t); c.p(MET, E(0, 0, 9), R=6); c.p(INK, E(0, 0, 4)); c.p(RAY, E(0, 0, 2.4), tono=3, brilla=True)
    for i in range(3): b = TAU * i / 3 + int(t * 4) * .9; rayo(c, [pol(8, b), pol(22, b + .5)], 1.2, RAY, i + int(t * 4) * 7, 3)
@poder(96, 88, n=8, fps=8)
def nucleo_planetario(c, t, s=24):
    anillo(c, 24, MET, -.3, t, False, gros=2.6); R = rampa('6a4038'); c.p(R, E(0, 0, 24), R=24, tex=.25, o=(t * 85, 0))
    for i in range(4): x = ((i / 4 + t) % 1 - .5) * 56; c.p(FUE, B((x - 7, -6 + i * 5), (x, -11 + i * 5), (x + 8, -5 + i * 5), (x + 2, 1 + i * 5)), tono=2 + i % 2, linea=False, brilla=True, dentro=R)
    for i in range(3): x = ((i / 3 + t + .2) % 1 - .5) * 56; c.l(FUE, [(x - 9, 12 - i * 9), (x, 8 - i * 9), (x + 7, 14 - i * 9)], 2, 3, brilla=True, dentro=R)
    c.p(MET, B((-23, -10), (-12, -24), (12, -24), (23, -10), (10, -13), (-10, -13)), R=8, tex=.1, dentro=R, linea=False); anillo(c, 24, MET, -.3, t, True, gros=2.6)
@poder(72, 72, n=8, fps=8)
def cinturon_asteroides(c, t, s=22):
    a = TAU * t; c.p(TIE, P(*[pol(23 * (.84 + .22 * az(i, 7)), a + TAU * i / 11) for i in range(11)]), R=11, tex=.32)
    for i, (r, q) in enumerate(((11, 5), (13, 3.4), (5, 4), (15, 2.4))): p = pol(r, a + i * 1.7); c.p(TIE, E(*p, q), tono=0, linea=False, dentro=TIE); c.p(TIE, E(p[0] + 1, p[1] + 1, q * .8), tono=1, linea=False, dentro=TIE)


# ═══ Auras: figuras de pie repartidas en el anillo ═══
@poder(40, 56, forma='pie', paso=22)
def anillo_fuego(c, t): llama(c, 0, 12, 9, 30 + 4 * onda(t, .3), t)
@poder(48, 56, fps=9, forma='pie', paso=34)
def drenaje(c, t):
    f = 1 + .13 * max(0, onda(t)) + .07 * max(0, onda(t, .3)); q = lambda x, y: (x * f, y * f - 2)  # corazón que late y gotea
    c.p(SAN, B(q(0, 14), q(-13, 1), q(-13, -9), q(-6, -13), q(0, -7), q(6, -13), q(13, -9), q(13, 1)), R=9, luz=.08, brilla=True); c.p(SAN, E(*q(-6, -7), 3, 2, -.6), tono=4, linea=False, brilla=True)
    c.l(SAN, [q(-8, 2), q(-3, -1), q(0, 5), q(4, -2), q(9, 1)], 1.4, 1, dentro=SAN); u = t; c.p(SAN, E(0, 15 + u * 9, 2.6 - u * 1.6), tono=2)
@poder(56, 56, n=8, fps=9, forma='pie', paso=48)
def lamento(c, t):
    fantasma(c, 14, t, ESP); 
    for x in (-3, 5): c.p(INK, E(x, -6, 2.4, 3.4))
    c.p(INK, E(1, 3, 3.4, 4.6 + 1.6 * onda(t)), tono=0)
    for l in (-1, 1): c.p(ESP, T([(l * 12, 0), (l * 14, -6), (l * 8 + 1, -4 + onda(t))], 3, 2), R=2.4, luz=.15)
@poder(56, 72, n=8, fps=8, forma='pie', paso=36)
def abismo(c, t):
    c.p(INK, E(0, 20, 13, 5)); q = [(sin(TAU * t - j * .7) * (j * 1.3), 20 - j * 6.4) for j in range(8)]; c.p(OSC_, T(q, 7, 1.6), R=5, tex=.12)
    for j in (1, 2, 3, 4): c.p(VIOL, E(q[j][0] + 2.6, q[j][1], 1.9 - j * .2), tono=3, brilla=True, linea=False)
@poder(56, 72, n=8, forma='pie', paso=28)
def tormenta_ignea(c, t):
    for x, h, i in ((-9, 26, -.45), (9, 28, .45)): llama(c, x * .6, 16, 7, h + 4 * onda(t, x * .1), t + x * .05, inc=i)
    llama(c, 0, 18, 11, 48 + 5 * onda(t, .3), t)
    for i in range(4): u = (t + i / 4) % 1; c.d(13 * sin(TAU * u + i), 6 - u * 38, FUE[4 - int(u * 3)], 3, 3, True)
@poder(64, 48, n=8, fps=13, forma='pie', paso=46)
def pacto_sangre(c, t):
    a = onda(t); y = -a * 2.4
    for l in (-1, 1): ala(c, SAN, SAN, l * 3, y, 20, a, l)
    c.p(SAN, E(0, y, 7, 7), R=7, luz=.08); 
    for l in (-1, 1): c.p(SAN, P((l * 6, y - 3), (l * 6, y - 12), (l, y - 6)), R=3); c.p(LUZ_, E(l * 2.8, y - 1, 1.6), tono=3, brilla=True)
    colmillos(c, 0, y + 2.6, 3, 2, 3); c.p(SAN, E(0, 11 + 8 * t, 2 - t), tono=2)
@poder(48, 64, n=6, fps=7, forma='pie', paso=34)
def pacto_helado(c, t):
    R = R5('4a0a2a a02850 f06a8c ffc0d0 ffffff'); c.p(R, E(0, 18, 14, 4.4), R=4, luz=-.1)
    for x, w, h, i in ((-8, 4, 11, -.4), (8, 4, 12, .4), (0, 7, 21, 0)): gema(c, x, 17 - h, w, h, R, i, True)
    chispa(c, -4 + 8 * t, -6 - 8 * t, 4 * sin(pi * t) + .5, R)
@poder(76, 96, n=8, forma='pie', paso=40)
def infierno(c, t):
    for x, h in ((-13, 34), (13, 38)): llama(c, x, 32, 10, h + 5 * onda(t, x * .1), t + x * .02)
    llama(c, 0, 34, 17, 66 + 6 * onda(t), t + .3); craneo(c, 0, 9, 10, HUESO, FUE, .5 + .5 * onda(t))
@poder(80, 96, n=8, fps=8, forma='pie', paso=54)
def agujero_del_olvido(c, t):
    c.p(INK, E(0, 34, 20, 7)); q = [(5 * onda(t, -j * .1) * j / 5, 34 - j * 8) for j in range(7)]; c.p(OSC_, T(q, 9, 6.4), R=7, tex=.12); m = V(*q[-1])
    for j in range(5): d = rot((0, -1), (j - 2) * (.42 + .1 * onda(t))); c.p(OSC_, T([m + d * 5, m + d * 15, m + d * 23 + V(-(j - 2) * 1.6, 2)], 3.4, 1), R=3, luz=.12)
    c.p(OSC_, E(*m, 9), R=7, luz=.08); c.ojo(m[0], m[1], 5.4, VIOL, (cos(TAU * t) * .6, .2), rasga=True)


# ═══ Ondas: tramos que se abren en círculo (+x es hacia afuera) ═══
def cresta(c, L_, esp, R, t, n=3, rulo=1.):
    """Frente de ola de largo L_ (en y) y espesor esp."""
    pts = [(esp * .5 + 2.4 * sin(TAU * (t + i / 6)) - (abs(i - 3) / 3) ** 2 * L_ * .07, (i / 6 - .5) * L_) for i in range(7)]
    c.p(R, B(*pts, (-esp * .3, L_ * .5), (-esp, L_ * .3), (-esp * .62, L_ * .08), (-esp * 1.06, -L_ * .16), (-esp * .5, -L_ * .4), n=4), R=esp * .7, luz=.02, tono=None)
    for i in range(3): y = (-.3 + i * .3) * L_; c.p(R, T([(esp * .2, y - 5), (-esp * .2 + 2 * onda(t, i * .3), y), (-esp * .7, y + 4)], 1.4, .6), tono=3, linea=False)
    for i in range(7): c.p(R, E(pts[i][0] - 1, pts[i][1], 3.2 * rulo + 1.1 * onda(t, i * .3)), R=3, tono=4, linea=False, brilla=i % 2 == 0)
    for i in range(4): u = (t + i / 4) % 1; c.p(R, E(esp * .5 + 5 + u * 7, (i / 4 - .4) * L_, 2 * (1 - u) + .5), tono=3)
@poder(64, 80, forma='radial', paso=40)
def ola(c, t): cresta(c, 48, 18, AGU, t)
@poder(96, 112, forma='radial', paso=60)
def tsunami(c, t):
    cresta(c, 74, 32, R5('06264e 0f55a8 2a94e0 8ce0ff ffffff'), t, rulo=1.7)
@poder(64, 80, forma='radial', paso=40)
def dunas(c, t):
    cresta(c, 48, 18, ARE, t, rulo=.7)
@poder(64, 56, n=4, forma='radial', paso=30)
def nova_helada(c, t):
    for y, l, a in ((-9, 13, -.28), (9, 14, .3), (0, 21, 0)): gema(c, l - 14, y, 5, l, HIELO, pi / 2 + a, True)
    chispa(c, 6 - 8 * t, 0, 4, HIELO)
@poder(64, 72, n=6, fps=10, forma='pie', paso=40)
def terremoto(c, t):
    k = sin(pi * t); y = -k * 7; c.p(INK, E(0, 14, 20, 6)); 
    for x, w, h, a in ((-11, 9, 22, -.25), (11, 9, 20, .3), (0, 11, 32, 0)):
        q = lambda u, v: V(x, 16 + y * .6) + rot((u * w, -v * h), a); c.p(TIE, P(q(-1, 0), q(-.8, .7), q(-.1, 1), q(.7, .8), q(1, 0)), R=6, tex=.25); c.l(TIE, [q(0, .8), q(.2, .5), q(-.1, .2)], 1.4, 0, dentro=TIE)
    for i in range(4): u = (t + i / 4) % 1; c.p(TIE, E((i - 1.5) * 11, -4 - 26 * sin(pi * u), 2.6), tono=2)
@poder(72, 72, n=6, forma='radial', paso=70)
def rafaga(c, t):
    for i, y in enumerate((-16, 0, 16)):
        x = 4 * onda(t, i * .3); g = [(-26 + x, y + 5)] + curva((-10 + x, y + 5), (12 + x, y + 5), (14 + x, y - 3), 5) + [pol(6 - j * 1.1, -.3 - j * .9, (9 + x, y - 4)) for j in range(5)]; c.p(AIR, T(g, .8, 2.6), R=2.4, luz=.2, brilla=True)
@poder(80, 40, n=6, forma='radial', paso=36)
def destello(c, t):
    c.p(LUZ_, P((-32, 0), (2, -5 - onda(t)), (34, 0), (2, 5 + onda(t))), R=5, luz=.2, brilla=True); c.p(LUZ_, P((-18, 0), (2, -2), (22, 0), (2, 2)), tono=4, linea=False, brilla=True); chispa(c, 2, 0, 11 + 3 * onda(t), LUZ_)
@poder(80, 72, n=6, forma='radial', paso=44)
def eclipse(c, t):
    for i in range(5): llama(c, 4, -20 + i * 10, 6, 24 + 4 * onda(t, i * .3), t + i * .3, LUZ_ if i % 2 else FUE, pi / 2)
    c.p(OSC_, B((14, 0), (8, -18), (-6, -29), (-14, -14), (-17, 0), (-14, 14), (-6, 29), (8, 18)), R=10, tex=.12); c.p(LUZ_, T(curva((-3, -26), (19, 0), (-3, 26), 14), 1.3, 1.3), tono=4, brilla=True, linea=False)
@poder(72, 56, n=6, forma='radial', paso=34, alterna='choque_termico_b')
def choque_termico(c, t):
    for y in (-9, 9): llama(c, -14, y, 8, 34 + 4 * onda(t, y * .1), t + y * .05, inc=pi / 2)
    llama(c, -16, 0, 9, 44 + 3 * onda(t, .5), t + .4, inc=pi / 2)
@poder(72, 56, n=6)
def choque_termico_b(c, t):
    for y, l, a in ((-9, 15, -.24), (9, 15, .24), (0, 22, 0)): gema(c, l - 16, y, 5.4, l, HIELO, pi / 2 + a, True)
    copo(c, 0, 0, 6, HIELO, t, 1.2)


# ═══ Explosiones e impactos (una sola vez, k = 0..1) ═══
def explosion(c, r, k, R, humo=None, sem=0, brilla=True):
    if k < .85:
        n = 11; e = r * (.35 + .65 * min(1, k * 2.2)) * (1 if k < .5 else 1 - (k - .5) * .5)
        if humo and k > .25:
            for i in range(9): a = TAU * i / 9 + .3; d = r * (.5 + k * .45); c.p(humo, E(cos(a) * d, sin(a) * d * .8 - k * r * .2, r * .26 * (1.1 - k) + 1), R=r * .2, tex=.25)
        if k < .62:
            c.p(R, P(*[pol(e * (1 if i % 2 == 0 else .7) * (.86 + .24 * az(i, sem)), TAU * i / (2 * n) + sem) for i in range(2 * n)]), R=r * .35, luz=.1, brilla=brilla)
            c.p(R, P(*[pol(e * (.66 if i % 2 == 0 else .44), TAU * i / (2 * n) + .2 + sem) for i in range(2 * n)]), linea=False, tono=4, brilla=brilla)
        elif not humo or k < .75:
            for i in range(14): a = TAU * i / 14 + sem; z = r * (.2 - (k - .62) * .5) * (.6 + .7 * az(i, sem)); z > 1 and c.p(R, E(*pol(e * (.8 + .2 * az(i, 9)), a), z), R=z, luz=.05, brilla=brilla)
def cascotes(c, r, k, R, n=9, sem=0, tam=4., alto=.8, brilla=False):
    for i in range(n):
        a = TAU * (i + az(i, sem) * .7) / n; d = r * (.25 + .75 * k) * (.7 + .3 * az(i, sem + 1)); y = -sin(pi * min(1, k * 1.05)) * r * alto * (.4 + .6 * az(i, sem + 2)); z = tam * (.6 + .6 * az(i, sem + 3)) * (1.05 - k * .6)
        p = V(cos(a) * d, sin(a) * d * .7 + y); c.p(R, P(*[pol(z * (.8 + .35 * az(j, i)), TAU * j / 6 + k * 5, p) for j in range(6)]), R=z * .6, tex=.15, brilla=brilla)
def crece(k, s=.3): return min(1, k / s) if k < .62 else max(0, 1 - (k - .62) / .38)

@poder(64, 64, fps=12, cae=1)
def meteoro_cae(c, t):
    for l, h in ((-8, 26), (8, 26), (0, 36)): llama(c, l * .7 + 2, -2 - abs(l) * .2, 9, h * .72 + 3 * onda(t, l), t + l * .06, inc=.42)
    R = rampa('6a4440'); roca(c, 0, 8, 15, 15, R, 2, n=9); 
    for g in ([(-13, 6), (-5, 9), (-3, 18)], [(12, 2), (5, 5), (7, 14)], [(-5, 9), (2, 2)]): c.l(FUE, g, 2, 3, brilla=True, dentro=R)
@poder(240, 240, n=8, una=True)
def meteoro_golpe(c, k): explosion(c, 92, k, FUE, rampa('5a4a4e')); cascotes(c, 92, k, rampa('6a4440'), 11, 2, 8)
@poder(64, 88, n=6, fps=14, cae=1)
def apocalipsis_cae(c, t):
    for l, h in ((-8, 30), (8, 30), (0, 42)): llama(c, l * .8 + 2, 2, 10, h * .72 + 3 * onda(t, l), t + l * .06, inc=.42)
    roca(c, 0, 12, 17, 17, rampa('4a4660'), 5, n=9); [rayo(c, [pol(8, i * 2.1 + t * 6, (0, 12)), pol(24, i * 2.1 + t * 6 + .6, (0, 12))], 1.6, RAY, i + int(t * 6) * 5, 4) for i in range(3)]
@poder(300, 290, n=8, una=True)
def apocalipsis_golpe(c, k):
    explosion(c, 114, k, R5('2a0808 6c1808 b43c14 e87424 ffb050'), rampa('4a4660'), 1, False); cascotes(c, 114, k, rampa('4a4660'), 11, 5, 9)  # caen varias juntas: con brillo tapaban todo de blanco
    if k < .75: [rayo(c, [pol(24, i * TAU / 7 + k), pol(118 * min(1, .5 + k), i * TAU / 7 + k + .3)], 2.6, RAY, i + int(k * 8) * 9, 9) for i in range(7)]
@poder(100, 520, n=6, una=True)
def rayo_celeste_golpe(c, k):
    j = int(k * 6); c.oy = MARGEN + 470
    if k < .7: rayo(c, [(12 * (az(j) - .5) * 3, -460), (18 * (az(j, 1) - .5) * 2, -300), (20 * (az(j, 2) - .5) * 2, -140), (0, 0)], 5.4 * (1 - k * .8), RAY, j * 3, 13); rayo(c, [(8, -170), (34 * (1 if j % 2 else -1), -120)], 2, RAY, j + 4, 6); rayo(c, [(-6, -330), (30 * (-1 if j % 2 else 1), -270)], 2, RAY, j + 8, 6)
    c.p(RAY, [E(0, 0, 14 + 24 * k, 6 + 10 * k), ('-', E(0, 0, 10 + 27 * k, 3 + 11 * k))], tono=3, linea=False, brilla=True)
    for i in range(6): a = i * TAU / 6 + .3; rayo(c, [(0, 0), (cos(a) * 38 * min(1, .5 + k), sin(a) * 18 * min(1, .5 + k))], 1.8 * (1 - k) + .5, RAY, i + j, 5)
    if k < .5: chispa(c, 0, 0, 24, RAY, 4, k)
def pico(c, x, y, w, h, R, i=0, tex=.22):
    q = lambda u, v: V(x, y) + rot((u * w, -v * h), i); c.p(R, P(q(-1, -.04), q(-.55, .5), q(0, 1), q(.5, .42), q(1, -.04), q(0, -.16)), R=w * .7, tex=tex)
@poder(140, 140, n=7, fps=14, una=True)
def estalagmita_golpe(c, k):
    g = crece(k); c.p(INK, E(0, 12, 38 * min(1, k * 5 + .3), 15 * min(1, k * 5 + .3)), linea=False, alfa=130)
    for x, y, w, h, i in ((-20, 2, 8, 34, -.3), (21, 3, 8, 36, .3), (0, 0, 12, 60, 0), (-11, 14, 8, 32, -.14), (13, 16, 8, 30, .16)): h * g > 3 and pico(c, x, y, w, h * g, TIE, i)
    cascotes(c, 48, k, TIE, 8, 1, 4)
@poder(220, 260, n=8, una=True)
def erupcion_golpe(c, k):
    c.oy = MARGEN + 190; g = crece(k, .35); R = rampa('5a4048'); c.p(R, B((-46, 14), (-26, -8), (26, -8), (46, 14), (0, 24)), R=14, tex=.25); c.p(FUE, E(0, -4, 25, 8), tono=2, brilla=True)
    if g > .05:
        for x, a, h, i in ((-10, 12, 100, -.24), (10, 12, 104, .26), (0, 17, 150, 0)): llama(c, x, 2, a, h * g, k * 2 + x * .03, inc=i)
    for i in range(12): u = min(1, max(0, k * 1.5 - az(i) * .3)); a = (az(i, 2) - .5) * 2; c.p(FUE, E(a * 88 * u, -sin(pi * u) * 120 * (.5 + .5 * az(i, 3)) + 22 * u, 6 * (1.1 - u)), R=5, luz=.1, brilla=True)
    for i in range(5): a = TAU * i / 5; k > .3 and c.p(FUE, E(cos(a) * 66, 16 + sin(a) * 18, 13 * (1.2 - k), 5 * (1.2 - k)), R=4, brilla=True)
def runas(c, r, k, R, n=8, ap=.55):
    c.p(R, [E(0, 0, r, r * ap), ('-', E(0, 0, r - 3, r * ap - 2.4))], tono=2, linea=False, brilla=True); c.p(R, [E(0, 0, r * .76, r * .76 * ap), ('-', E(0, 0, r * .76 - 2, r * .76 * ap - 1.6))], tono=2, linea=False, brilla=True)
    for i in range(n): a = TAU * i / n + k; p = (cos(a) * r * .87, sin(a) * r * .87 * ap); c.l(R, [(p[0] - 2.5, p[1] + 2.5), (p[0], p[1] - 3), (p[0] + 2.5, p[1] + 2)], 1.4, 3, brilla=True)
@poder(160, 200, n=8, una=True)
def maldicion_golpe(c, k):
    c.oy = MARGEN + 130; g = crece(k); runas(c, 58 * min(1, .5 + k * 2) * (1 if k < .7 else 1.3 - k * .4), k * 2, VIOL)
    if g > .1:
        for i in range(6): a = TAU * i / 6 + k; llama(c, cos(a) * 40, sin(a) * 20, 7, 34 * g, k * 3 + i * .3, OSC_)
        y = -20 - k * 54; llama(c, 0, y + 28, 22 * g, 50 * g, k * 2, OSC_, pi); craneo(c, 0, y, 24 * g, HUESO, VIOL, k)
@poder(72, 72, n=4, fps=8, cae=1)
def avalancha_cae(c, t):
    roca(c, 0, 4, 21, 20, R5('24486e 5a8cb4 9ac8e4 e0f6ff ffffff'), 4, n=9); gema(c, -8, -12, 6, 14, HIELO, -.3, True); gema(c, 9, -11, 6, 13, HIELO, .4, True); roca(c, 6, 12, 9, 8, TIE, 2)
    for i in range(3): u = (t + i / 3) % 1; c.p(BLANCO, E(-12 + i * 12, -20 - u * 12, 3.4 * (1 - u) + 1), tono=3)
@poder(280, 250, n=8, una=True)
def avalancha_golpe(c, k):
    for i in range(12): a = TAU * i / 12 + .2; d = 106 * min(1, .3 + k * 1.2); c.p(BLANCO, E(cos(a) * d, sin(a) * d * .8, 22 * (1.05 - k) + 1), R=14, tex=.25)
    g = crece(k)
    if g > .06: [gema(c, x, y - h * g * .6, w, h * g, HIELO, i, True) for x, y, w, h, i in ((-46, 6, 13, 38, -.4), (48, 8, 13, 36, .4), (0, -8, 19, 58, 0), (-24, 26, 13, 36, -.2), (26, 28, 13, 38, .2))]
    cascotes(c, 106, k, TIE, 8, 3, 9); cascotes(c, 100, k, HIELO, 8, 8, 7, brilla=True)
@poder(36, 92, n=4, fps=8, cae=1, recto=1)
def carambanos_cae(c, t): gema(c, 0, 0, 8, 34, HIELO, pi, True); gema(c, -7, -20, 4, 14, HIELO, pi, True); gema(c, 7, -18, 4, 12, HIELO, pi, True); chispa(c, -2, -20 + 40 * t, 5, HIELO)
@poder(150, 130, n=7, fps=14, una=True)
def carambanos_golpe(c, k):
    g = crece(k, .15)
    if g > .06: [gema(c, x, y - h * g * .7, w, h * g, HIELO, i, True) for x, y, w, h, i in ((-24, 8, 7, 24, -.6), (24, 9, 7, 24, .6), (-11, 12, 8, 30, -.24), (12, 13, 8, 28, .26), (0, 6, 9, 32, 0))]
    cascotes(c, 50, k, HIELO, 10, 4, 5, brilla=True); copo(c, 0, -10 - k * 20, 18 * k + 4, HIELO, k, 1.4) if k > .4 else None
@poder(220, 200, n=8, una=True)
def falla_tectonica_golpe(c, k):
    g = crece(k, .25); a = min(1, k * 4) * g
    z = [(-84, 8), (-52, -8), (-26, 10), (4, -6), (30, 12), (58, -4), (84, 10)]
    if a > .08: up = [(x, y - 13 * a * (1 - abs(x) / 100)) for x, y in z]; dn = [(x, y + 13 * a * (1 - abs(x) / 100)) for x, y in z[::-1]]; c.p(INK, P(*up, *dn)); c.p(FUE, P(*[(x * .92, (y - 8 * a * (1 - abs(x) / 100))) for x, y in z], *[(x * .92, y + 8 * a * (1 - abs(x) / 100)) for x, y in z[::-1]]), R=6, tono=2, brilla=True); c.l(FUE, [(x * .8, y) for x, y in z], 5 * a, 4, brilla=True)
    for x, s_, h, i in ((-62, -1, 42, -.3), (-26, -1, 58, -.12), (14, -1, 62, .1), (52, -1, 44, .3), (-42, 1, 36, -.36), (0, 1, 44, 0), (38, 1, 38, .34)): h * g > 4 and pico(c, x, (-12 if s_ < 0 else 30), 13, h * g, TIE, i)
    cascotes(c, 92, k, TIE, 12, 6, 7)


# ═══ Melee: abanicos de 5 cuadros con centro en el mago ═══
@poder(290, 260, n=6, fps=22, una=True)
def latigo_agua(c, k, r=120):
    a = -.95 + 1.9 * min(1, k * 1.25); f = 1 if k < .8 else .6
    pts = [pol(r * (.12 + .88 * u) * f, a - (1 - u) * .2 - .95 * u * (1 - k) * .6 + .16 * sin(u * 9 + k * 6)) for u in np.linspace(0, 1, 16)]; c.p(AGU, T(pts, 7, 2.6), R=5, luz=.1, brilla=True); c.p(AGU, T(pts[2:-1], 2.4, 1), tono=4, linea=False, brilla=True)
    est = [pol(r * .97 * f, a - j * .11) for j in range(int(2 + k * 9))]; c.p(AGU, T(est, 7, .8), R=5, luz=.15, brilla=True)
    for i in range(8): b = a - i * .16; c.p(AGU, E(*pol(r * (1 + .06 * az(i)), b), 3.6 * az(i, 2) + 1), tono=3)
def liana(c, r, a, k, R=NAT, sem=0, g=6., flor=False):
    f = min(1, k * 2.4) * (1 if k < .75 else 1 - (k - .75) * 1.6); pts = [pol(r * u * f + 3, a + .32 * sin(u * 6 + sem + k * 5) * u) for u in np.linspace(0, 1, 14)]; c.p(R, T(pts, g, 1.4), R=g * .7, tex=.12)
    for j in range(3, 13, 2):
        p, q = pts[j], pts[j - 1]; d = math.atan2(*(p - q)[::-1]); l = 1 if j % 4 == 1 else -1
        hoja(c, *p, 12 * f + 2, d + l * .9, R); c.p(R, P(p + rot((-2.4, 0), d), p + rot((2.4, 0), d), p + rot((1, -l * 7), d)), tono=3)
    if flor: [c.p(CARNE, E(*(pts[-1] + V(*pol(5 * f, i * TAU / 5))), 4 * f + .5), R=3) for i in range(5)]; c.p(AMBAR, E(*pts[-1], 2.8), tono=3, brilla=True)
@poder(310, 300, n=6, fps=22, una=True)
def enredadera(c, k):
    for i, o in enumerate((-.95, -.48, 0, .48, .95)): liana(c, 126 * (1 - .06 * (i % 2)), o, max(.05, k * 1.1 - i * .03), NAT, i)
@poder(330, 320, n=6, fps=22, una=True)
def espinas_venenosas(c, k):
    f = min(1, k * 2.6) * (1 if k < .7 else 1 - (k - .7) * 1.8)
    for i in range(13): a = -1.24 + i * 2.48 / 12; L_ = (118 if i % 2 else 92) * f; n = V(cos(a), sin(a)); q = V(-n[1], n[0]); c.p(VEN if i % 2 else NAT, P(n * L_ * .32 - q * 6, n * L_ + q * 1, n * L_ * .32 + q * 6), R=5, luz=.1, brilla=bool(i % 2)); f > .7 and c.p(ENE, E(*(n * (L_ + 4)), 2.6), tono=2, brilla=True)
@poder(460, 460, n=6, fps=20, una=True)
def maremoto(c, k):
    f = min(1, .35 + k * 1.5); d = 1 if k < .75 else 1.6 - k * .8
    for i in range(5):
        a = TAU * i / 5 + k * 1.7; pts = [pol(204 * u * f, a + (1 - u) * -1.7) for u in np.linspace(.1, 1, 18)]; c.p(AGU, T(pts, 5 * d, 17 * d), R=12, luz=.05, brilla=True); c.p(AGU, T(pts[4:], 1.4 * d, 5 * d), tono=3, linea=False, brilla=True)
        for j in range(5): c.p(AGU, E(*pol(204 * f - j * 5, a + .06 + j * .07), 8 * d * (1 - j * .14)), tono=4, linea=False, brilla=True)
@poder(490, 490, n=6, fps=20, una=True)
def bosque_viviente(c, k):
    for i in range(11): liana(c, 212 * (1 - .13 * (i % 2)), TAU * i / 11, k, NAT if i % 2 else R5('123a34 1f6a50 3aa070 88e0a0 e0ffe0'), i, 9, i % 2 == 0)


# ═══ Campos por píxel: haces, cadenas, charcos ═══
def campo(c, R, v, m, brilla=False, alfa=255):
    """v: tono continuo 0..4 con tramado; m: máscara. Deja c.im listo."""
    yy, xx = np.mgrid[0:c.h, 0:c.w]; lv = np.clip(np.floor(v + BAYER[yy % 4, xx % 4] * .9 + .5), 0, 4).astype(int); pal = np.array(R, np.uint8)
    c.im[m, :3] = pal[lv[m]]; c.im[m, 3] = alfa; c.due[m] = c._id(R); c.em[m] = 0
    b = m & (brilla if isinstance(brilla, np.ndarray) else np.full(m.shape, bool(brilla))); c.em[b, :3] = c.im[b, :3]; c.em[b, 3] = 255
def malla(c): yy, xx = np.mgrid[0:c.h, 0:c.w]; x, y = xx + .5 - c.ox, yy + .5 - c.oy; return x, y
S_ = np.sin
def haz(c, w, t, R, nuc=.34, onda_=.12, k=1, brilla=True):
    x, y = malla(c); L_ = c.w; b = w / 2 * (1 + onda_ * S_(TAU * (x / L_ * 2 - t)) + onda_ * .6 * S_(TAU * (x / L_ * 3 + t * 2) + 1)); d = np.abs(y) / b
    v = 4.4 - d * 3.6 + .5 * S_(TAU * (x / L_ * k * 2 - t * 2) + np.sign(y) * d * 3); campo(c, R, np.where(d < nuc, 4, v), d < 1, brilla)
def lado(c, x): return ((x + c.w / 2) % c.w) - c.w / 2
def cinta(c, R, amp, f, fase, g, tono=3):
    """Onda continua que empalma con el tramo siguiente."""
    pts = [(-c.w / 2 - 6 + i * 3, amp * sin(TAU * (f * (-c.w / 2 - 6 + i * 3) / c.w + fase))) for i in range(int((c.w + 12) / 3) + 1)]; c.p(R, T(pts, g, g), linea=False, tono=tono, brilla=True)
def zig(c, R, amp, g, sem, n=6):
    """Rayo que empalma en los bordes."""
    ys = [0] + [(az(i, sem) - .5) * 2 * amp for i in range(1, n)] + [0]; pts = [(-c.w / 2 + c.w * i / n, y) for i, y in enumerate(ys)]; pts = [(-c.w / 2 - 6, 0)] + pts + [(c.w / 2 + 6, 0)]
    for gg, tn in ((g, 1), (g * .5, 4)): c.p(R, T(pts, gg, gg), linea=False, tono=tn, brilla=True)
H_ = dict(tramo=1)
@poder(64, 36, n=6, fps=16, **H_)
def rayo_sagrado(c, t): haz(c, 24, t, LUZ_); [chispa(c, lado(c, -20 + i * 32 + t * 64), 12 * (1 if i else -1), 4, LUZ_) for i in range(2)]
@poder(64, 48, n=6, fps=10, **H_)
def grieta(c, t):
    f = lambda k, a: [(-38 + i * 7.6 + 0, a * (6 + 7 * az(i % 9 if i not in (0, 1, 9, 10) else 0, k))) for i in range(11)]
    for g, R, tn in ((1.35, VIOL, 1), (1.12, VIOL, 3), (.86, INK, 0)): c.p(R, P(*[(x, y * g) for x, y in f(1, -1)], *[(x, y * g) for x, y in f(2, 1)][::-1]), linea=False, tono=tn, brilla=R is VIOL)
    for i in range(5): x = lado(c, i * 13 - t * 64); abs(x) < 29 and c.d(x, (az(i, 4) - .5) * 12, VAC[3 + i % 2], 2, 2, True)
@poder(64, 56, n=6, fps=16, **H_)
def juicio(c, t): haz(c, 42, t, LUZ_, .3); zig(c, RAY, 20, 2, int(t * 6)); zig(c, AGU, 22, 1.6, 9 + int(t * 6))
@poder(80, 52, n=8, fps=12, **H_)
def ascension(c, t):
    haz(c, 34, t, ESP, .12, .2); x = lado(c, 80 * t)
    if abs(x) < 26: c.p(ESP, B((x + 11, 0), (x + 5, -9), (x - 6, -8), (x - 16, -4), (x - 11, 0), (x - 17, 5), (x - 6, 8), (x + 5, 9)), R=7, luz=.1, brilla=True); carita(c, x + 3, -3)
@poder(64, 40, n=8, fps=10, **H_)
def rio_de_lava(c, t):
    haz(c, 28, t, FUE, .0, .16); R = rampa('5a3a3c')
    for i in range(4): x = lado(c, i * 16 + 4 + t * 64); abs(x) < 25 and roca(c, x, (az(i, 6) - .5) * 13, 5.4, 4, R, i, n=6)
@poder(64, 36, n=6, fps=16, **H_)
def rayo_de_energia(c, t): haz(c, 16, t, ENE); cinta(c, ENE, 11, 2, -t, 1.6, 3); cinta(c, ENE, 11, 2, -t + .5, 1.6, 2)
@poder(96, 88, n=8, fps=16, **H_)
def ascension_total(c, t):
    haz(c, 44, t, LUZ_, .34); [cinta(c, R, 26, 1, -t + i / 3, 5, 2) or cinta(c, R, 26, 1, -t + i / 3, 2, 4) for i, R in enumerate((ENE, ESP, LUZ_))]
@poder(96, 120, n=8, fps=14, **H_)
def luz_divina(c, t):
    haz(c, 92, t, LUZ_, .42, .06)
    for i in range(4): x = lado(c, i * 24 + t * 96); abs(x) < 34 and [chispa(c, x, l * (40 + 6 * onda(t, i * .3)), 9, LUZ_, 4, 0) for l in (-1, 1)]
    cinta(c, LUZ_, 46, 2, -t, 2.6, 2); cinta(c, LUZ_, 46, 2, -t + .5, 2.6, 2)
def punta(R, w, extra=None):
    def f(c, t):
        for i in range(8): a = TAU * (i + t) / 8; c.p(R, P(pol(w * .4, a - .3), pol(w * (.95 + .14 * onda(t * 2, i * .5)), a), pol(w * .4, a + .3)), R=w * .2, luz=.15, brilla=True)
        c.p(R, E(0, 0, w * .56), R=w * .5, luz=.2, brilla=True); c.p(R, E(0, 0, w * .3), tono=4, linea=False, brilla=True); extra and extra(c, t)
    return f
for n_, R_, w_ in (('rayo_sagrado', LUZ_, 20), ('grieta', VIOL, 24), ('juicio', LUZ_, 34), ('ascension', ESP, 28), ('rio_de_lava', FUE, 24), ('rayo_de_energia', ENE, 18), ('ascension_total', LUZ_, 46), ('luz_divina', LUZ_, 62)):
    G_[n_ + '_punta'] = dict(f=punta(R_, w_), w=int(w_ * 2.6), h=int(w_ * 2.6), n=4, fps=14, una=False, meta={})
K_ = dict(n=4, fps=20, tramo=1)
@poder(48, 28, **K_)
def cadena_rayos(c, t): zig(c, RAY, 9, 2.6, int(t * 4))
@poder(48, 32, **K_)
def pulso_energia(c, t):
    haz(c, 6, t, ENE, .5); x = lado(c, 48 * t); c.p(ENE, [E(x, 0, 5, 11), ('-', E(x, 0, 2.4, 8))], tono=3, linea=False, brilla=True); c.p(ENE, E(lado(c, x + 24), 0, 4), tono=4, linea=False, brilla=True)
@poder(48, 40, **K_)
def electrocucion(c, t): zig(c, AGU, 15, 2.6, 20 + int(t * 4)); zig(c, RAY, 11, 3.4, int(t * 4))
@poder(64, 36, n=8, fps=12, tramo=1)
def coro_de_almas(c, t):
    cinta(c, ESP, 5, 1, -t, 2, 2); cinta(c, ESP, 5, 1, -t + .5, 1.4, 3); x = lado(c, 64 * t)
    if abs(x) < 19: c.p(ESP, B((x + 9, 0), (x + 4, -9), (x - 6, -7), (x - 12, -2), (x - 8, 1), (x - 12, 6), (x + 3, 8)), R=7, luz=.1, brilla=True); carita(c, x + 2, -2, .9)
@poder(64, 56, **K_)
def tormenta_electrica(c, t): zig(c, ENE, 22, 3, 40 + int(t * 4), 7); zig(c, AGU, 18, 3, 20 + int(t * 4), 7); zig(c, RAY, 13, 4.6, int(t * 4), 6)
def chispazo(R, r, R2=None):
    def f(c, k):
        for i in range(6): a = TAU * i / 6 + k; rayo(c, [pol(r * .2 * k, a), pol(r * min(1, .5 + k), a + .3)], 2.2 * (1 - k) + .5, R2 or R if i % 2 else R, i + int(k * 5) * 7, r * .14)
        k < .6 and chispa(c, 0, 0, r * (.9 - k), R, 4, k)
    return f
for n_, R_, w_, r2 in (('cadena_rayos', RAY, 22, None), ('pulso_energia', ENE, 20, None), ('electrocucion', RAY, 28, AGU), ('tormenta_electrica', RAY, 36, ENE)):
    G_[n_ + '_golpe'] = dict(f=chispazo(R_, w_, r2), w=int(w_ * 2.6), h=int(w_ * 2.6), n=5, fps=20, una=True, meta={})
@poder(60, 72, n=6, fps=14, una=True)
def coro_de_almas_golpe(c, k): fantasma(c, 12 * (1 - k * .5), k, ESP, y=-k * 14); carita(c, 1, -6 - k * 14, 1 - k * .4)

# ─── Charcos ───
def disco(c, r, borde=.04, n=9, t=0, sem=0):
    x, y = malla(c); a = np.arctan2(y, x); d = np.hypot(x, y) / r; f = 1 + borde * (S_(a * 5 + sem) + .7 * S_(a * n + sem * 2 + TAU * t) + .5 * S_(a * 3 - 1 + sem))
    return x, y, a, d / f
def ruidoso(x, y, esc=1., t=0, sem=0):
    """Ruido suave que cicla con t."""
    x, y = x * esc, y * esc; return (S_(x * .11 + sem + S_(y * .07 + TAU * t) * 1.6) + S_(y * .13 - sem * 2 + S_(x * .09 - TAU * t) * 1.5) + S_((x + y) * .083 + sem * 3 + TAU * t)) / 3
@poder(180, 180, n=6, fps=8)
def arenas_movedizas(c, t, r=80):
    x, y, a, d = disco(c, r, sem=1); g = S_(a * 3 + np.log(d + .06) * 5 + TAU * t); v = 2.6 + g * .75 - (1 - d) ** 3 * 4.4 + ruidoso(x, y, 3) * .5; campo(c, ARE, np.where(d > .93, 3.4, v), d < 1); c.contorno()
    p = pol(26, 2.4 - TAU * t / 3 * 0); craneo(c, -26, 20, 9, HUESO, INK); c.p(HUESO, T([(28, -26), (34, -38), (44, -42)], 2.6, 2), R=2); c.p(HUESO, E(45, -42, 3.4), R=3)
@poder(130, 130, n=6, fps=7)
def charco_lava(c, t, r=55):
    x, y, a, d = disco(c, r, .06, sem=2, t=0); q = ruidoso(x, y, 1.5, t, 1); R = rampa('5a3434'); m = d < 1; campo(c, FUE, 2.4 + q * 1.6, m, True); campo(c, R, 1.6 + q, (d < 1) & ((d > .88 + .05 * S_(a * 7))), False); z = ruidoso(x, y, 2.6, 0, 5); campo(c, R, 1.4 + z * 1.5, (d < .86) & (z > .42), False); c.contorno()
    for i in range(4): u = (t + i / 4) % 1; p = pol(12 + 26 * az(i), TAU * i / 4 + .5); c.p(FUE, E(*p, 6 * u + .6), R=4, luz=.1, brilla=True) if u < .8 else [c.d(*pol(7, j * 1.57 + .5, p), FUE[4], 2, 2, True) for j in range(4)]
def vortice(c, r, R, t, brazos=3, vueltas=4.4, hueco=.26, sem=0):
    x, y, a, d = disco(c, r, .03, sem=sem); g = S_(a * brazos + np.log(d + .05) * vueltas + TAU * t); m = (d < 1) & ((d < .82) | (g > (d - .82) * 9 - .7)); v = 3.5 - d * 2.9 + g * 1.15
    campo(c, R, v, m, m & (v > 1.7)); campo(c, INK, v, d < hueco * 1.1, False); an = (d > hueco) & (d < hueco * 1.32); campo(c, R, np.full(d.shape, 4.), an, True); return x, y, a, d
@poder(290, 290, n=6, fps=10)
def agujero_negro(c, t, r=130):
    vortice(c, r, VAC, t); c.contorno()
    for i in range(7): u = (t + i / 7) % 1; p = pol(118 * (1 - u) + 32, i * 2.4 + u * 2.4); z = 5 * (1 - u) + 1; c.p(VAC, P(*[pol(z * (.8 + .4 * az(j, i)), j + u * 4, p) for j in range(6)]), R=3)
@poder(520, 520, n=6, fps=10)
def singularidad(c, t, r=220):
    R = R5('060220 1c1470 3c4ce0 8cc0ff ffffff'); vortice(c, r, R, t, 4, 5.6, .24, 2); x, y, a, d = disco(c, r, 0)
    q = (np.abs(y + x * .22) < 7 * (1 - d)) & (d > .27) & (d < .96); campo(c, LUZ_, 4.2 - d * 2.5, q, True); [campo(c, LUZ_, np.full(d.shape, 3.4), np.abs(d - z) < .008, True) for z in (.4,)]
    for i in range(12): u = (t + i / 12) % 1; p = pol(200 * (1 - u) + 60, i * 1.9 + u * 2.2); chispa(c, *p, 9 * (1 - u) + 2, LUZ_ if i % 3 else VIOL)
@poder(520, 520, n=6, fps=8)
def fin_de_los_tiempos(c, t, r=240):
    vortice(c, r, VAC, t, 3, 6, .16, 4); x, y, a, d = disco(c, r, 0); g = S_(a * 3 + np.log(d + .05) * 6 + TAU * t + 2.2); campo(c, VEN, 3.6 - d * 2.2 + g, (g > .55) & (d > .2) & (d < .97), True)
    campo(c, VIOL, np.full(d.shape, 2.), (np.abs(d - .86) < .012) | (np.abs(d - .7) < .008), True)
    for i in range(12):
        b = TAU * i / 12; p = pol(187, b); n = 3 if i % 3 == 0 else 1
        for j in range(n): o = V(-sin(b), cos(b)) * (j - (n - 1) / 2) * 9; c.p(ORO, C(pol(176, b) + o, pol(198, b) + o, 2.4), R=2.4, brilla=True)
    for L_, g_, b in ((158, 6, TAU * t / 6 * 0 - .9 + TAU * t), (104, 8, 2.4 + TAU * t * 0)): c.p(ORO, P(pol(24, b + pi), pol(L_ * .7, b - g_ / L_ * 1.6), pol(L_, b), pol(L_ * .7, b + g_ / L_ * 1.6)), R=5, luz=.1, brilla=True)
    craneo(c, 0, 0, 30, HUESO, VEN, .5 + .5 * onda(t))
@poder(250, 230, n=8, fps=7)
def nube_toxica(c, t, r=100):
    nube(c, VEN, 11, 78, 32, t, ap=.85, tex=.3); x, y = malla(c); q = ruidoso(x, y, 1.1, t, 3); m = (c.due >= 0) & (q > .3); campo(c, VEN, 2.4 + q * 2.2, m, True)
    for i in range(6): u = (t + i / 6) % 1; p = V(-58 + i * 23, 36 - 66 * u + 14 * az(i)); z = 3 + 5 * az(i, 2); c.p(VEN, [E(*p, z), ('-', E(*p, z - 2))], tono=3, linea=True)
    craneo(c, 0, -4, 20, R5('2e4a14 6a9428 a8d040 e4f890 ffffe8'), VEN, .5 + .5 * onda(t))
@poder(280, 300, n=8, fps=10)
def incendio_forestal(c, t, r=120):
    x, y, a, d = disco(c, r, .05, sem=5); q = ruidoso(x, y, 2.2, 0, 2); campo(c, R5('1a1410 3a2418 5a3a20 8a4a1c d8781c'), 1.5 + q * 1.3, d < 1); campo(c, FUE, 2.6 + q, (np.abs(ruidoso(x, y, 1.6, 0, 7)) < .05) & (d < .96), True); c.contorno()
    T_ = rampa('4a3024'); o = [(cos(TAU * i / 10 + .2) * 104, sin(TAU * i / 10 + .2) * 98, 11, 38) for i in range(10)] + [(-44, -18, 0, 0), (40, -30, 0, 0), (2, 34, 0, 0), (-8, -58, 10, 30), (60, 30, 10, 30), (-52, 44, 11, 32)]
    for i, (px, py, g, h) in enumerate(sorted(o, key=lambda q: q[1])):
        if g: llama(c, px, py + 10, g, h + 5 * onda(t, i * .37), t + i * .31)
        else:
            c.p(T_, T([(px, py + 14), (px + 1, py - 4), (px - 1, py - 30)], 5, 3), R=3, tex=.2)
            for j in range(3): c.p(NAT, P((px - 19 + j * 4, py - 14 - j * 14), (px, py - 40 - j * 13), (px + 19 - j * 4, py - 14 - j * 14)), R=7, tex=.25, luz=-.1)
            for l, yy in ((-10, -14), (9, -24), (0, -44)): llama(c, px + l, py + yy, 7, 26 + 4 * onda(t, l), t + l * .1)
@poder(270, 260, n=8, fps=6)
def lodo(c, t, r=120):
    x, y, a, d = disco(c, r, .05, sem=7); q = ruidoso(x, y, 1.2, t, 4); campo(c, LOD, 1.9 + q * 1.3 + (d > .9) * .9 + (np.abs(q - .2) < .05) * 1.2, d < 1); c.contorno()
    for i in range(7): u = (t + i / 7) % 1; p = pol(30 + 62 * az(i, 9), i * 2.4); c.p(LOD, E(*p, 11 * u + 1, 9 * u + 1), R=7, luz=.1) if u < .75 else c.p(LOD, [E(*p, 14, 9), ('-', E(*p, 11, 6.4))], tono=3, linea=False)
    for i in range(9): p = pol(106, i * TAU / 9 + .3); [c.p(NAT, T([p + V(l * 3, 5), p + V(l * 4, -6), p + V(l * 7 + 2 * onda(t, i * .2), -15 + abs(l) * 4)], 1.8, .6), R=2) for l in (-1, 0, 1)]

# ─── Minas ───
@poder(76, 72, n=6, fps=6)
def raices(c, t):
    for i in range(6): a = TAU * i / 6 + .3; c.p(TIE, T([pol(4, a), pol(14, a + .3), pol(22, a + .1), pol(29, a + .4 + .1 * onda(t, i * .2))], 4, 1), R=3, tex=.15)
    c.p(TIE, E(0, 0, 9, 8), R=6, tex=.2); hoja(c, 4, -6, 12, -1 + .1 * onda(t)); hoja(c, -4, -6, 12, -2.2 - .1 * onda(t)); c.p(CARNE, B((0, -16 - onda(t)), (-5, -8), (0, -2), (5, -8)), R=5, luz=.1, brilla=True)
@poder(200, 200, n=7, fps=16, una=True)
def raices_golpe(c, k):
    for i in range(9): liana(c, 78 * (1 - .15 * (i % 2)), TAU * i / 9, k, TIE if i % 2 else NAT, i, 7)
@poder(64, 56, n=6, fps=6)
def clavos(c, t):
    c.p(MET, E(0, 6, 22, 9), R=6, luz=-.12)
    for x, y, h, i in ((-13, 5, 15, -.4), (13, 5, 15, .4), (-6, 9, 17, -.12), (7, 9, 17, .14), (0, 2, 22, 0)): pico(c, x, y, 3.6, h, MET, i, 0)
    c.p(ROJO, E(0, 12, 2.6), tono=3 if t < .5 else 1, brilla=t < .5)
@poder(210, 210, n=6, fps=16, una=True)
def clavos_golpe(c, k):
    f = min(1, .3 + k * 1.1)
    k < .55 and explosion(c, 44, k * 1.2, FUE)
    for i in range(12): a = TAU * i / 12 + .1; p = pol(84 * f, a); z = 1.1 - k * .6; c.p(MET, P(p + rot((-18, -4), a) * z, p + rot((12, 0), a) * z, p + rot((-18, 4), a) * z), R=4, luz=.1); k < .7 and c.l(AMBAR, [pol(84 * f - 40, a), pol(84 * f - 24, a)], 1.6, 3, brilla=True)
@poder(100, 110, n=8, fps=7)
def jardin_venenoso(c, t):
    k = onda(t)
    for i in range(6): hoja(c, 0, 26, 32, pi * .08 + i * pi * .84 / 5 if i % 2 else -pi * .08 - i * .55, NAT, .26)
    c.p(NAT, T(curva((0, 28), (-14, 10), (2 + k * 2, -8)), 4.6, 3.4), R=4); x, y = 4 + k * 2, -14; ab = 6 + 3.4 * k
    for l in (1, -1):
        q = lambda u, v: V(x, y) + rot((u, v * l), l * ab * .035); c.p(ENE, B(q(-13, 2), q(-10, 15), q(6, 19), q(22, 12), q(20, 4), q(4, 3)), R=8, tex=.12, luz=.05 * -l); c.p(CARNE, B(q(-8, 3), q(4, 8), q(20, 5), q(4, 2)), R=4, linea=False)
        for j in range(5): p = q(-3 + j * 5.4, 4); e = q(-3 + j * 5.4 + 1, -4); c.p(DIENTE, P(p - V(2, 0), p + V(2, 0), e), tono=3)
    for j, (a, b) in enumerate(((-4, -17), (6, -20), (14, -15))): c.p(VEN, E(x + a, y + b + 4, 2.2), tono=3, brilla=True, linea=False)
    u = t; c.p(VEN, E(x + 14, y + 14 + u * 14, 2.4 * (1 - u) + .6), tono=3, brilla=True)
@poder(320, 320, n=8, fps=16, una=True)
def jardin_venenoso_golpe(c, k):
    f = min(1, .25 + k * 1.2); d = 1 if k < .5 else 1.5 - k
    for i in range(9): a = TAU * i / 9; c.p(VEN, E(*pol(100 * f, a), 30 * d), R=20, tex=.3)
    explosion(c, 74, min(.84, k), AGU, None, 3)
    for i in range(12): a = TAU * i / 12 + .2; p = pol(126 * f, a); hoja(c, *p, 26 * d, a + k * 4, CARNE if i % 2 else ENE, .4)
    for i in range(10): p = pol(134 * f, i * .63 + .4); c.p(VEN, E(*p, 6 * d), R=4, brilla=True, luz=.1)

# ─── Errantes ───
def embudo(c, r, t, R, h, n=9, tex=.0, brilla=False, base=.16):
    """Tornado: discos apilados con bandas que giran. Apoya en y = r*.45."""
    y0 = r * .42; L_ = []
    for i in range(n): u = i / (n - 1); L_.append((r * .13 * sin(TAU * t + u * 5) * u, y0 - u * h, r * (base + (1 - base) * u ** 1.35)))
    for i, (x, y, w) in enumerate(L_):
        c.p(R, E(x, y, w, w * .3 + h / n * .5), R=w * .5, tex=tex, luz=-.1 + .06 * (i % 2))
        for q in range(2): a0 = TAU * (t + q / 2) + i * .8; pts = [(x + w * .93 * cos(a0 + j * .2), y + w * .28 * sin(a0 + j * .2) + 1) for j in range(9) if sin(a0 + j * .2) > -.1]; len(pts) > 2 and c.p(R, T(pts, 1.2 + w * .03, .7), linea=False, tono=4 if q else 3, brilla=brilla)
    x, y, w = L_[-1]; O = [R[0], R[0], R[1], R[2], R[3]]; c.p(O, E(x, y - h / n * .16, w * .74, w * .15), R=w * .3, luz=-.3)
    for q in range(3): a0 = -TAU * (t + q / 3); c.p(O, T([(x + w * (.62 - j * .05) * cos(a0 + j * .3), y - h / n * .16 + w * (.12 - j * .01) * sin(a0 + j * .3)) for j in range(8)], .6, 1.6), linea=False, tono=3)
    for i in range(7): a = TAU * (t + i / 7); c.p(R, E(x + w * .95 * cos(a), y + w * .24 * sin(a) - 2, w * .13, w * .09), R=w * .1, tex=.2, linea=sin(a) > 0)
    return L_
@poder(150, 190, n=8, fps=14)
def tornado(c, t, r=55):
    for i in range(4): a = TAU * (t + i / 4); c.p(AIR, E(26 * cos(a), 26 + 8 * sin(a), 7, 5), R=4, tono=2)
    embudo(c, r, t, AIR, 92, brilla=True); [hoja(c, 50 * cos(TAU * t + i * 2), -20 - i * 14 + 10 * sin(TAU * t + i * 2), 9, t * 9 + i) for i in range(3)]
@poder(340, 400, n=8, fps=12)
def ciclon(c, t, r=130):
    for i in range(9): a = TAU * (t + i / 9); c.p(AIR, E(74 * cos(a), 58 + 20 * sin(a), 20, 14), R=11, tex=.2)
    embudo(c, r, t, R5('34485c 6e8ea4 a8c4d4 e4f4fa ffffff'), 200, 12, .08, True)
    for i in range(7): a = TAU * t + i * 1.9; p = V((70 + i * 9) * cos(a), 20 - i * 25 + 16 * sin(a)); sin(a) > -.3 and (roca(c, *p, 8, 7, TIE, i, n=7) if i % 2 else hoja(c, *p, 20, a * 2))
@poder(180, 190, n=8, fps=12)
def tormenta_arena(c, t, r=70):
    for i in range(8): a = TAU * (t + i / 8); c.p(ARE, E(50 * cos(a), 32 + 13 * sin(a), 14, 10), R=8, tex=.3)
    embudo(c, r, t, ARE, 84, 7, .22, base=.45); [c.p(ARE, E(66 * cos(TAU * t + i * 1.3), -40 + i * 13 + 8 * sin(TAU * t + i * 1.3), 2.4), tono=3) for i in range(6)]
@poder(230, 220, n=8, fps=9)
def ventisca(c, t, r=90):
    nube(c, R5('3a6a9a 7ab0d8 b8e0f4 f0fcff ffffff'), 10, 66, 28, t, ap=.75, tex=.2, luz=.05)
    for i in range(3): a = TAU * t + i * TAU / 3; c.p(HIELO, T([((30 + j * 5) * cos(a + j * .22), (22 + j * 4) * sin(a + j * .22)) for j in range(11)], 1, 4.4), tono=4, linea=False, brilla=True)
    for i in range(9): a = TAU * (t + az(i)) ; d = 34 + 54 * az(i, 3); copo(c, d * cos(a), d * .8 * sin(a), 7 + 5 * az(i, 1), HIELO, a, 1.8)
@poder(280, 260, n=8, fps=8)
def nube_letal(c, t, r=110):
    nube(c, R5('14300c 3a6414 6a9c20 b0dc3c f4ffa0'), 12, 84, 34, t, ap=.8, tex=.3); craneo(c, 0, -8, 40, R5('2e4a14 7aa42c c0e44c f0ffa0 ffffe8'), ROJO, .6 + .6 * onda(t))
    for i in range(7): u = (t + i / 7) % 1; c.p(VEN, E(-84 + i * 28, 40 + 40 * u, 5 * (1 - u) + 1), R=4, brilla=True, luz=.1)
@poder(170, 170, n=6, fps=16)
def relampago_globular(c, t, r=60):
    j = int(t * 6 + .01)
    for i in range(7): a = TAU * i / 7 + j * .5; rayo(c, [pol(26, a), pol(48, a + .3), pol(68, a + .1)], 2.6, RAY if i % 2 else AGU, i + j * 7, 7)
    c.p(R5('14509a 2a8cf0 70d0ff d0f6ff ffffff'), E(0, 0, 36 + 2 * onda(t)), R=36, luz=.12, brilla=True); c.p(RAY, E(0, 0, 17 + 2 * onda(t, .5)), tono=4, linea=False, brilla=True)
    for i in range(4): a = TAU * i / 4 + j * .8; rayo(c, [pol(8, a), pol(33, a + .7)], 2, RAY, i * 3 + j, 6)
@poder(140, 130, n=8, fps=11)
def sanguijuelas(c, t, r=50):
    for i in sorted(range(9), key=lambda i: sin(TAU * (t + i / 9 * 1))):
        a = TAU * (i / 9 * 2 + t) + (i % 3); d = 14 + 26 * az(i, 2); p = V(d * cos(a) * 1.1, d * sin(a) * .9); an = a + pi / 2; q = [p + rot(((j - 3) * 4.4, 4 * sin(TAU * t * 1 + j * 1.1 + i)), an) for j in range(7)]
        c.p(rampa('8a1c34'), T(q, 2, 5.4), R=4, tex=.12); c.p(SAN, T(q[1:-1], .8, 1.6), tono=3, linea=False); c.p(INK, E(*q[-1], 2.6)); c.p(DIENTE, [E(*q[-1], 2.4), ('-', E(*q[-1], 1.4))], tono=3, linea=False)


# ═══ Habilidades de clase ═══
@poder(80, 72, n=6, forma='radial', paso=46)
def hab_estallido(c, t):
    for y, h in ((-14, 34), (14, 34), (-5, 50), (6, 46)): llama(c, -20, y, 9, h + 5 * onda(t, y * .1), t + y * .04, inc=pi / 2)
@poder(80, 96, forma='radial', paso=52)
def hab_marea(c, t): cresta(c, 62, 25, AGU, t, rulo=1.4)
@poder(56, 84, n=6, fps=8, forma='pie', paso=30)
def hab_muralla(c, t):
    k = onda(t); 
    q = [(-13, 22), (-15, -6), (-9, -24 + k), (4, -28 + k), (13, -16), (14, 22)]; c.p(TIE, P(*q), R=8, tex=.25); c.l(TIE, [(-6, -16), (0, -8), (-4, 2), (2, 12)], 1.6, 0, dentro=TIE); c.p(NAT, B((-10, -22 + k), (0, -31 + k), (12, -18), (4, -20 + k), (-2, -16)), R=3, tex=.2)
    c.p(AMBAR, P((2, -4), (6, 2), (2, 9), (-2, 2)), R=3, luz=.1 * k, brilla=True)
@poder(130, 44, n=6, forma='radial', paso=54)
def hab_destello(c, t): c.p(LUZ_, P((-58, 0), (8, -10 - 2 * onda(t)), (58, 0), (8, 10 + 2 * onda(t))), R=8, luz=.2, brilla=True); c.p(LUZ_, P((-36, 0), (8, -4), (40, 0), (8, 4)), tono=4, linea=False, brilla=True); chispa(c, 8, 0, 19, LUZ_)
@poder(170, 90, n=6, fps=20, una=True)
def hab_rafaga(c, k):
    for i, y in enumerate((-26, -10, 8, 25)): x = -20 + k * 34 + (i % 2) * 14; L_ = 74 * (1 - k * .8); c.p(AIR, T([(x - L_, y * (1 + k * .3)), (x, y * (1 + k * .3)), (x + 10, y * (1 + k * .3) - 7), (x + 3, y * (1 + k * .3) - 11)], .6, 3.4 * (1 - k * .6)), R=3, luz=.2, brilla=True)
@poder(170, 170, n=8, fps=18, una=True)
def hab_sombra(c, k):
    d = 1 if k < .4 else 1.5 - k * 1.25
    for i in range(9): a = TAU * i / 9 + k * 1.5; c.p(OSC_, E(*pol(20 + 42 * k, a), max(1, 19 * d)), R=13, tex=.2)
    if k < .7: c.p(INK, E(0, 0, 24 * (1 - k))); [c.p(VIOL, E(l * 8, -2, 4 * (1 - k), 5.4 * (1 - k)), tono=3, brilla=True, linea=False) for l in (-1, 1)]


# ═══ Disparos enemigos (radio nominal 5; jefes 8) ═══
D_ = {}
def disparo(R, forma, r=5, n=4, fps=12): return dict(R=R, forma=forma, r=r, n=n, fps=fps)
def dibujar_disparo(c, t, q):
    R, f, r = q['R'], q['forma'], q['r']
    if f == 'orbe':
        for i in range(3): c.p(R, E(-r * (1 + i * .75), onda(t, i * .3) * r * .25, r * (.62 - i * .16)), R=r * .5, brilla=True, luz=.05)
        c.p(R, E(0, 0, r), R=r, luz=.12, brilla=True); c.p(R, E(r * .1, 0, r * .45), tono=4, linea=False, brilla=True)
    elif f == 'llama': llama(c, r * .5, 0, r * 1.15, r * 4 + onda(t), t, R, -pi / 2); c.p(R, E(0, 0, r * .95), R=r, luz=.15, brilla=True); c.p(R, E(1, 0, r * .45), tono=4, linea=False, brilla=True)
    elif f == 'cristal': gema(c, 0, 0, r * .85, r * 2.1, R, pi / 2, True); chispa(c, r * (1 - 2 * t), -1, r * .6, R)
    elif f == 'roca': c.p(R, P(*[pol(r * (.95 + .3 * az(i)), TAU * (i / 7 + t)) for i in range(7)]), R=r * .6, tex=.2)
    elif f == 'baba': c.p(R, B((r * 1.2, 0), (0, -r * 1.05), (-r * 1.4, -r * .5 + onda(t)), (-r * 2.5, onda(t, .25)), (-r * 1.4, r * .5 + onda(t)), (0, r * 1.05)), R=r, luz=.1, brilla=True); c.d(0, -r * .5, R[4], 2, 1, True)
    elif f == 'ojo': c.ojo(0, 0, r * 1.15, R, (.8, 0), rasga=True); c.p(R, T([(-r, 0), (-r * 2, onda(t) * 2), (-r * 3, -onda(t) * 2)], r * .5, .6), R=2, brilla=True)
    elif f == 'media': c.p(R, B((r * 1.5, 0), (r * .5, -r * 1.7), (-r * 1.2, -r * 2), (-r * .1, -r * .8), (r * .1, 0), (-r * .1, r * .8), (-r * 1.2, r * 2), (r * .5, r * 1.7)), R=r * .8, luz=.15, brilla=True); c.l(R, [(-r * (1.5 + t), 0), (-r * .3, 0)], 1.4, 3, brilla=True)
    elif f == 'craneo': llama(c, 0, 0, r * 1.1, r * 3.4 + onda(t), t, R, -pi / 2); craneo(c, 0, 0, r * 1.15, HUESO, R)


def generar(id):
    d = G_[id]; cu = []
    for i in range(d['n']):
        mg = 0 if d['meta'].get('tramo') else MARGEN * 2; c = Lienzo(d['w'] + mg, d['h'] + mg); d['f'](c, i / max(1, d['n'] - (1 if d['una'] else 0)) * (.98 if d['una'] else 1)); cu.append(c if d['meta'].get('tramo') else c.contorno())
    m = dict(d['meta'])
    if m.get('tramo'): return [cu], dict(fw=d['w'], fh=d['h'], frames=d['n'], fps=d['fps'], **m)
    return ajustar(cu, id), dict(fw=cu[0].w, fh=cu[0].h, ax=int(round(cu[0].ox)), ay=int(round(cu[0].oy)), frames=d['n'], fps=d['fps'], **m)
def ajustar(cu, id):
    """Recorte justo; el ancla (ox, oy) queda guardada para dibujar cada cuadro en su lugar."""
    m = np.zeros((cu[0].h, cu[0].w), bool)
    for c in cu: m |= c.im[..., 3] > 0
    ys, xs = np.nonzero(m)
    if ys.min() == 0 or xs.min() == 0 or ys.max() == cu[0].h - 1 or xs.max() == cu[0].w - 1: print('toca el borde:', id, ys.min(), cu[0].h - 1 - ys.max(), xs.min(), cu[0].w - 1 - xs.max(), flush=True)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    for c in cu: c.im, c.em, c.due = c.im[y0:y1, x0:x1], c.em[y0:y1, x0:x1], c.due[y0:y1, x0:x1]; c.ox -= x0; c.oy -= y0; c.w, c.h = x1 - x0, y1 - y0
    return [cu]
def generar_disparo(q, id=''):
    cu = []
    for i in range(q['n']): c = Lienzo(q['r'] * 12, q['r'] * 12); dibujar_disparo(c, i / q['n'], q); cu.append(c.contorno())
    ajustar(cu, id); return [cu], dict(fw=cu[0].w, fh=cu[0].h, ax=int(round(cu[0].ox)), ay=int(round(cu[0].oy)), frames=q['n'], fps=q['fps'], r=q['r'])
