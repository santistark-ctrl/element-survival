"""Los 37 enemigos. Cada función dibuja un cuadro: s = radio del enemigo en el juego, t = fase 0..1."""
from motor import *

INK = [(20, 10, 30)] * 5
HUESO, DIENTE = rampa('d8ccb0'), R5('6a5a58 b8a898 efe6d0 fffaea ffffff')
BLANCO = R5('4a4568 9a94bc dcd8ee f6f3ff ffffff')
ROJO, AMBAR = R5('5a0a1a b01a2a ff3b4a ff8a80 ffe0d0'), R5('6a3a08 c07a10 ffc02e ffe27a fffbe0')
LAVA = R5('6a1408 d8380c ff7a1a ffc23c fff4b0')
VIOL = R5('3a0a5a 8a2ac0 dc6aff f2b0ff ffffff')
HIELO = R5('0f3f6e 3a8fc4 86d4f0 c8f4ff ffffff')
OSC = rampa('4a4458')
E_ = {}


def enemigo(w, h, n=6, fps=8, dy=0, filas=None):
    def deco(f): E_[f.__name__] = dict(f=f, w=w, h=h, n=n, fps=fps, dy=dy, filas=filas); return f
    return deco
def onda(t, k=0): return sin(TAU * (t + k))


def colmillos(c, x, y, a, n, h, R=DIENTE, arriba=True):
    for i in range(n):
        u = x + a * ((i + .5) / n * 2 - 1); d = 1 if arriba else -1
        c.p(R, P((u - a / n * .8, y), (u + a / n * .8, y), (u, y + h * d)), R=2, linea=False, tono=3)
def boca(c, x, y, a, h, dientes=0, R=R5('2a0614 5a0f24 8a1a34 b83048 d85060')):
    c.p(R, E(x, y, a, h), R=3, tono=1)
    if dientes: colmillos(c, x, y - h * .75, a * .8, dientes, h * .9)
def enojo(c, x, y, r, R=INK, d=1): c.l(R, [(x - r, y - r * .5 * d), (x + r, y + r * .5 * d)], max(1.4, r * .5), 0)


# ─── Esferas ───
def esfera(c, s, col, y=0, tex=.08, o=(0, 0)):
    R = rampa(col); c.p(R, E(0, y, s), R=s, tex=tex, o=o); return R
def anillo(c, s, R, incl, k, delante, y=0, gros=1.6):
    a = [V(0, y) + rot((s * 1.62 * cos(u), s * .46 * sin(u)), incl) for u in np.linspace(0 if delante else pi, pi if delante else TAU, 22)]
    c.p(R, T(a, gros, gros), R=1.6, luz=.25 if delante else -.3, brilla=delante)
    if delante: q = V(0, y) + rot((s * 1.62 * cos(pi * k), s * .46 * sin(pi * k)), incl); c.p(R, E(*q, gros * 1.5), tono=4, brilla=True)
def puas(c, s, R, n, giro, largo, base=.2, y=0):
    for i in range(n):
        a = giro + TAU * i / n; c.p(R, P(pol(s * .85, a - base, (0, y)), pol(s * largo, a, (0, y)), pol(s * .85, a + base, (0, y))), R=2.5)

@enemigo(40, 40)
def orbe_azul(c, s, t):  # gota de agua viva
    b = onda(t); R = rampa('2f7fff'); y = b
    c.p(R, B((-s, 3 + y), (-s * .62, -s * .5 + y), (-s * .16 + b, -s * 1.1 + y), (1 + b * 1.5, -s * 1.5 + y), (s * .24 + b, -s * 1.02 + y), (s * .66, -s * .5 + y), (s, 3 + y), (s * .62, s * .86 + y), (0, s * 1.06 + y), (-s * .62, s * .86 + y)), R=s)
    c.p(R, E(-s * .45, -s * .3 + y, 2.6, 1.6, -.8), tono=4, linea=False)
    for x in (0, 7): c.ojo(x, 1 + y, 3, AMBAR if False else HIELO, (.6, .2))
    c.p(INK, E(4, 6.6 + y, 1.8, 1.2 + .5 * b), tono=0); c.p(HIELO, E(*pol(s * 1.2, TAU * t, (0, y)), 1.3), tono=3, brilla=True)
@enemigo(44, 52)
def orbe_verde(c, s, t):  # brote con hojas
    b = onda(t); R = esfera(c, s, '4cae4a'); H = rampa('8fd43a')
    for k in (-1, 1): c.p(H, B((0, -s + 1), (k * 5, -s - 5 + b * k), (k * 12, -s - 6 + b * 2 * k), (k * 9, -s - .5 + b * k)), R=3)
    c.p(H, T([(0, -s + 2), (.5, -s - 4)], 1.2, 1), R=1.5)
    for a, k in (((-14, 4), (-4, 13)), ((-12, -9), (-15, 3))): c.l(R, curva(a, (-5, 4), k), 1.4, 1, dentro=R)
    for x in (0, 8): c.ojo(x, -1, 3.4, H, (.7, .1))
    enojo(c, 0, -4.4, 3); enojo(c, 8.6, -4.4, 3, d=-1); c.l(INK, [(1, 7), (4, 8.4), (8, 6.4)], 1.3); c.d(3, 8, (255, 250, 230), 1, 2)
@enemigo(56, 56, fps=10)
def orbe_rojo(c, s, t):  # erizo furioso que rueda sus púas
    R = rampa('e8382f'); puas(c, s, rampa('8a1420'), 12, TAU * t / 12, 1.55 + .1 * onda(t), .2); c.p(R, E(0, 0, s), R=s, tex=.08)
    for x in (0, 8.5): c.ojo(x, -2, 3.6, AMBAR, (.7, .2), rasga=True)
    enojo(c, -.6, -5.6, 3.6); enojo(c, 9, -5.6, 3.6, d=-1); boca(c, 4, 7, 5.5, 3 + onda(t), 4)
@enemigo(62, 46)
def orbe_violeta(c, s, t):  # planeta vigía
    A = rampa('f0b0ff'); anillo(c, s, A, -.3, t, False); R = esfera(c, s, '9a34c4', o=(t * 85, 0), tex=.3)
    c.ojo(4, -1, 7.5, VIOL, (.6, onda(t) * .3), rasga=True); c.p(R, B((-4, -5), (4, -10), (12.5, -5), (4, -7)), R=3); anillo(c, s, A, -.3, t, True)
@enemigo(92, 76)
def orbe_dorado(c, s, t):  # sol rey
    A = rampa('fff0a8'); O = rampa('f0a01c'); puas(c, s, rampa('d87a10'), 10, TAU * t / 10, 1.42 + .06 * onda(t), .24); anillo(c, s, A, .28, t, False, gros=2)
    c.p(O, E(0, 0, s), R=s, tex=.1)
    c.p(AMBAR, P((-9, -17), (-12, -30), (-4, -24), (2, -34), (7, -24), (15, -29), (13, -16), (2, -19)), R=4, luz=.1); c.p(ROJO, E(2.2, -23, 2.2), R=2, brilla=True)
    for x in (0, 12): c.ojo(x, -3, 4.6, ROJO, (.6, .1)); 
    enojo(c, -.5, -8, 4.5); enojo(c, 12.5, -8, 4.5, d=-1); boca(c, 6, 8.5, 7, 3.4, 5); anillo(c, s, A, .28, t, True, gros=2)
@enemigo(120, 96)
def orbe_negro(c, s, t):  # núcleo agrietado con cuernos
    A = R5('5a0818 b0142c ff3048 ff8a78 ffe0c8'); G = rampa('4b5562'); anillo(c, s, A, -.25, t, False, gros=2)
    for k in (-1, 1): c.p(HUESO, T(curva((k * 17, -22), (k * 34, -26), (k * 27, -44)), 5.5, .8), R=4, luz=-.15)
    c.p(G, E(0, 0, s), R=s * .9, tex=.22); f = 2 if onda(t) > 0 else 3
    for L_ in ([(-30, -6), (-20, -2), (-16, 8), (-22, 18)], [(-20, -2), (-12, -10), (-13, -22)], [(-16, 8), (-6, 16), (-4, 28)], [(18, 22), (22, 12), (30, 8)]): c.l(A, L_, 2, f, brilla=True, dentro=G)
    for x in (0, 16): c.p(INK, E(x, -4, 6.4, 5.4)); c.p(A, E(x + 1.5, -4, 3.8, 3.2), R=4, luz=.2, brilla=True)
    enojo(c, -1, -10, 6.5, G); enojo(c, 17, -10, 6.5, G, -1); boca(c, 8, 13, 10, 4.6 + onda(t), 6); anillo(c, s, A, -.25, t, True, gros=2)
@enemigo(68, 52, fps=9)
def esfera_gemela(c, s, t):  # dos mitades que orbitan unidas por energía
    a = TAU * t; q = [(cos(a + k * pi) * 13, sin(a + k * pi) * 6) for k in (0, 1)]; ord_ = sorted((0, 1), key=lambda k: q[k][1])
    for k in ord_:
        x, y = q[k]; col = ('12b8cc', 'f0608a')[k]; R = rampa(col)
        if k == ord_[1]: c.p(HIELO, T([q[1 - k], (0, 1.5 * onda(t * 3)), q[k]], 1.6, 1.6), tono=4, brilla=True, linea=False)
        c.p(R, E(x, y, 11), R=11, tex=.06); c.p(R, T(curva((x - 4, y - 9), (x, y - 17), (x + (5 if k else -7), y - 15)), 2, .8), R=2)
        for u in (0, 5.6): c.ojo(x + 1 + u, y - .5, 2.6, R, (.6, .1))
        c.l(INK, [(x + 2, y + 5), (x + 4, y + (6.4 if k else 4.4)), (x + 6, y + 5)], 1.2)


# ─── Monstruos ───
def gelatina(c, w, h, y, R, puntas=5, t=0, luz=0):
    """Cuerpo de limo apoyado en y."""
    c.p(R, B((-w, y - 1), (-w * .92, y - h * .5), (-w * .5, y - h * .94), (w * .1, y - h * 1.02), (w * .62, y - h * .84), (w * .95, y - h * .42), (w, y - 1), (w * .5, y + 1.4), (0, y + .4), (-w * .5, y + 1.4)), R=w * .8, luz=luz)

# Los que tienen `filas` traen cuatro animaciones: f(c, s, t, m) con m = 'mover', 'ataque', 'golpe' o 'muerte'
# y t = avance 0..1 dentro de esa animación.
FILAS = dict(mover=(8, 10), ataque=(4, 9), golpe=(2, 12), muerte=(7, 15))
def tramo(t, *v):
    """Valor a lo largo de una lista de claves repartidas en 0..1."""
    x = max(0, min(1, t)) * (len(v) - 1); i = min(int(x), len(v) - 2); return lerp(v[i], v[i + 1], x - i)
def gotas(c, R, n, r, k, y0=0, g=1, sem=0):
    """Salpicadura: n gotas que salen del centro. k = avance 0..1."""
    for i in range(n):
        a = pi + pi * (i + .5) / n + .5 * (az(i, sem) - .5); d = r * (.55 + .45 * az(i, sem + 3)) * k
        q = V(cos(a) * d * 1.25, y0 + sin(a) * d + g * 26 * k * k); c.p(R, E(*q, max(.7, 3.1 * (1 - k * .7) * (.6 + .5 * az(i, sem + 7)))), R=3)
def az(i, k=0): return (sin(i * 127.1 + k * 311.7 + 1.3) * 43758.5453) % 1

@enemigo(60, 60, filas=FILAS)
def limo(c, s, t, m):  # gelatina con núcleo, burbujas y un hueso a medio digerir
    R = R5('0e3a2a 2c8a40 63c23a b2ec55 f4ffc0'); D = R5('0e3a2a 1d6a3a 2f8f3e 6cc848 c8f47a'); N = R5('0c4030 1a7a4a 38b060 8ce88a e8ffd0')
    P0 = s * .84  # piso
    if m == 'muerte':
        ch = tramo(t, .8, .85, 1.05, 1.12, 1.08, .98, .84)
        if t < .1: w, h, y, inc = s * 1.24, s * 1.62, P0, 0
        else:
            for l in range(7): a = l * TAU / 7 + .3; c.p(D, E(cos(a) * s * .85 * ch, P0 - 1 + sin(a) * 2.6, 6.2 * ch, 2.6 * ch), R=4)
            c.p(R, E(0, P0 - 1.6, s * 1.12 * ch, 4.6 * ch), R=5, luz=.12); c.p(R, E(-s * .3, P0 - 3.4, s * .34 * ch, 1.2 * ch), tono=4, linea=False)
            gotas(c, R, 9, s * 2.1, min(1, (t - .1) * 1.25), P0 - 12)
            k = max(0, 1 - t * 1.3); c.p(HUESO, [C((-6 + 3 * t, P0 - 5 - 22 * k * t * 3), (0 + 3 * t, P0 - 4 - 24 * k * t * 3), 1.2)], R=1.5, linea=True)
            for x in (-3, 6): c.p(BLANCO, E(x + (x - 1) * t * 1.3, P0 - 6 - 40 * t * k, 2.8), R=2.5); c.d(x + (x - 1) * t * 1.3, P0 - 7 - 40 * t * k, INK[0], 2, 2)
            return
        ojos = 'grande'
    else:
        z = 0; inc = 0; ojos = 'normal'
        if m == 'mover': w_, h_, z = tramo(t * 8 / 7, 1.26, .92, .93, 1, .96, 1.32, 1.02, 1.12), tramo(t * 8 / 7, .74, 1.2, 1.12, 1.02, 1.14, .68, 1.06, .92), tramo(t * 8 / 7, 0, 3, 9, 11, 7, 0, 0, 0)
        elif m == 'ataque': w_, h_, inc, z = ((1.24, .8, -5, 0), (1.02, 1.18, 12, 7), (1.12, 1.14, 13, 3), (1.22, .82, 2, 0))[int(t * 4)]; ojos = 'enojo'
        else: w_, h_, inc = ((.86, 1.12, -13), (1.2, .84, -5))[int(t * 2)]; ojos = 'cerrados'
        w, h, y = s * 1.12 * w_, s * 1.42 * h_, P0 - z
    q = lambda u, v: (u * w + inc * max(0, -v) ** 1.4, y + v * h)
    lat = inc * .3 + (3.4 * onda(t, .12) if m == 'mover' else -inc * .5)
    # falda de gotas contra el piso, cuerpo con punta blanda que se bambolea
    for l, r in ((-.92, 3.4), (-.42, 4), (.14, 3.6), (.62, 4.2), (.98, 3)): c.p(R, E(l * w, y - 1.6, r * 1.25, r * .8), R=4, luz=-.1)
    c.p(R, B(q(-.93, -.02), q(-1.03, -.3), q(-.93, -.62), q(-.66, -.87), q(-.3, -.985), (q(-.02, -1.1)[0] + lat * .4, q(0, -1.1)[1]), (q(.02, -1.27)[0] + lat, q(0, -1.25)[1]), (q(.2, -1.09)[0] + lat * .3, q(0, -1.05)[1]), q(.42, -.965), q(.76, -.8), q(.98, -.54), q(1.03, -.24), q(.93, -.02), q(.5, .05), q(0, .02), q(-.5, .05)), R=min(w, h) * .5, luz=-.07)
    # borde más oscuro y centro claro: se ve translúcido
    c.p(D, B(q(-.9, -.08), q(-.9, -.34), q(-.7, -.56), q(-.36, -.5), q(-.12, -.22), q(.3, -.12), q(.62, -.05), q(.1, 0), q(-.5, 0)), R=5, linea=False, dentro=R, luz=.0)
    c.p(N, E(*q(-.5, -.34), 6, 5.4), R=6, linea=False, dentro=[R, D], luz=-.05); c.p(N, E(*q(-.58, -.42), 1.6, 1.3), tono=4, linea=False, dentro=[N])
    a = V(*q(-.36, -.13)); c.p(HUESO, [C(a, a + V(7, -3), 1), E(*(a + V(-.8, 1.1)), 1.7), E(*(a + V(-1.1, -1)), 1.6), E(*(a + V(7.8, -4.2)), 1.7), E(*(a + V(8.2, -2)), 1.5)], R=2, luz=.1, dentro=[R, D, N])
    for i, (x, r) in enumerate(((-.7, 1.7), (-.05, 1.3), (.72, 1.6), (.2, 1.1))):
        u = (t * (1 if m == 'mover' else 0) + i * .27) % 1; b = q(x * (1 - u * .35), -.12 - u * .78); c.p(R, E(*b, r), tono=3, linea=False, dentro=[R, D]); c.d(b[0] - .5, b[1] - 1, R[4])
    c.p(R, B(q(-.7, -.68), q(-.5, -.84), q(-.22, -.91), q(-.3, -.78), q(-.52, -.66)), tono=4, linea=False, dentro=R); c.p(R, E(*q(-.8, -.52), 1.3, 1.7), tono=4, linea=False, dentro=R)
    c.l(R, [q(.96, -.3), q(.88, -.56)], 1.4, 3, dentro=R)
    # cara
    f = V(*q(.3, -.5)); e = 5.6
    for l, x in ((-1, f[0] - e + .6), (1, f[0] + e)):
        if ojos == 'cerrados': c.l(INK, [(x - 2.6 * l - 1, f[1] - 2.6), (x + 1.4 * l - .5, f[1]), (x - 2.6 * l - 1, f[1] + 2.6)], 1.7)
        else:
            r = 4.6 if ojos == 'grande' else 4; c.p(BLANCO, E(x, f[1], r * .92, r * 1.06), R=4, luz=.2); c.p(INK, E(x + 1.3, f[1] + .6, 1.7, 2.2), tono=0, linea=False, corte=.4); c.d(x + 1, f[1] - 1, (255, 255, 255))
            if ojos != 'grande': c.p(R, P((x - 5, f[1] - 6 - (l < 0)), (x + 5, f[1] - 6 - (l > 0)), (x + 4.4, f[1] - (4.4 if l > 0 else 1.4)), (x - 4.4, f[1] - (1.4 if l > 0 else 4.4))), tono=2, linea=False, dentro=[BLANCO, INK, R]); c.l(R, [(x - 4, f[1] - (1.6 if l > 0 else 4)), (x + 4, f[1] - (4 if l > 0 else 1.6))], 1.5, 0)
    b = V(*q(.3, -.19)); O_ = R5('1a0a1c 5a1030 9a2440 d04a58 ff8a80')
    if m == 'ataque':
        r = (4, 9.5, 11, 5)[int(t * 4)]; c.p(O_, E(b[0] + 1, b[1] - r * .12, r * 1.02, r * .72), R=5, tono=1); c.p(O_, E(b[0] + 1, b[1] + r * .3, r * .62, r * .26), tono=3, linea=False, dentro=O_)
        colmillos(c, b[0] + 1, b[1] - r * .7, r * .86, 4, r * .42); colmillos(c, b[0] + 1, b[1] + r * .48, r * .7, 3, r * .34, arriba=False)
    elif m == 'golpe': c.p(O_, E(b[0], b[1] + .4, 3, 2.4), tono=1)
    else:
        c.p(O_, B((b[0] - 6, b[1] - 1.6), (b[0], b[1] + .2), (b[0] + 6.4, b[1] - 2.2), (b[0] + 3.4, b[1] + 2.4), (b[0] - 2.4, b[1] + 2.6)), tono=1)
        for x in (-3.6, 3.4): c.p(DIENTE, P((b[0] + x - 1.3, b[1] - 1), (b[0] + x + 1.3, b[1] - 1), (b[0] + x, b[1] + 2.4)), tono=3, linea=False)
    if m == 'golpe': gotas(c, R, 5, s * 1.5, .35 + .4 * t, y - h * .8, .4, 4)
    if m == 'mover' and abs(t - .625) < .13:
        for l in (-1, 1): c.p(R, E(l * (w + 4 + 30 * (t - .5)), y - 4 - 20 * (t - .5), 1.8), R=2)
@enemigo(44, 32, fps=10)
def larva(c, s, t):
    R, P_ = rampa('c8d83a'), rampa('7a9a1a'); q = [(-14 + 6.6 * i - 1.4 * onda(t) * (2 - i) * .5, 5 - max(0, onda(t, -.14 * i)) * 4.6) for i in range(5)]
    for i, (x, y) in enumerate(q):
        c.p(P_, [C((x, y + 3), (x + .5, y + 6.4), 1.1)], R=1.5)
        c.p(R if i % 2 == 0 else rampa('e4e868') if i < 4 else R, E(x, y, 4.8 + (i == 4) * 1.4, 4.6 + (i == 4) * 1.2), R=5)
        if i < 4: c.p(P_, P((x - 1.5, y - 4), (x, y - 8), (x + 1.5, y - 4)), R=1.5)
    x, y = q[4]; c.d(x + 1, y - 2, (30, 26, 20), 2, 3); c.d(x + 1, y - 2, (255, 255, 255)); c.d(x + 4, y - 2, (30, 26, 20), 1, 3); c.p(ROJO, E(x + 3, y + 2.6, 1.3, .8), tono=2, linea=False)
    for k in (0, 3): c.l(P_, [(x - 1 + k, y - 5), (x + 1 + k, y - 9 + onda(t))], 1.1, 1); c.d(x + 1 + k, y - 10 + onda(t), P_[4], 2, 2)

def ala(c, R, M, x, y, esc, a, lado, dedos=4):
    """Ala de membrana. a: -1 abajo .. 1 arriba."""
    pts = [V(x, y)]; pun = []
    hom = V(x + lado * esc * .55, y - esc * (.25 + .5 * a))
    for i in range(dedos): u = i / (dedos - 1); an = -(.1 + .85 * a) * (1 - u) * 1.1 + u * 1.75; pun.append(hom + V(lado * cos(an), sin(an)) * esc * (1.05 - .32 * u))
    cont = [V(x, y - esc * .08), hom]
    for i, q in enumerate(pun):
        cont.append(q)
        if i < dedos - 1: cont.append((q + pun[i + 1]) / 2 * .76 + hom * .24)
    c.p(M, P(*cont, (x, y + esc * .32)), R=esc * .5, luz=-.1)
    for q in pun[:-1]: c.p(R, T([hom, q], esc * .05 + .5, .6), R=1.5, linea=False, luz=.1)
    c.p(R, T([(x, y), hom, pun[0]], esc * .09 + .8, .8), R=2)
def ala2(c, R, M, x, y, lado, a, f, g=1., rasg=0):
    """Ala con brazo, muñeca con garra y cuatro dedos. a: 1 arriba .. -1 abajo. f: 0 abierta .. 1 plegada."""
    H = V(x, y); q = lambda an, r: V(lado * cos(an), -sin(an)) * r * g
    codo = H + q(.5 + .75 * a, 9 - 1.5 * f); mu = codo + q(.75 + .72 * a - .5 * f, 11 - 2 * f)
    pun = [mu + q(.42 + .95 * a - .62 * i * (1 - .45 * f) - .35 * f, r * (1 - .3 * f)) for i, r in enumerate((20, 20, 18, 15))]
    cont = [H + V(0, -2), codo, mu]
    for i, k in enumerate(pun):
        cont.append(k)
        if i < 3: cont.append((k + pun[i + 1]) / 2 * .72 + mu * .28)
    cont += [(pun[3] + H + V(lado * 2, 12)) / 2 * .86 + mu * .14, H + V(lado * 1, 11 * g)]
    c.p(M, P(*cont), R=9, luz=-.02 - .1 * f, tex=.12)
    for k in pun: c.p(R, T([mu, k], 1.1, .5), R=1.4, linea=False, luz=-.05)
    c.p(R, T([H, codo, mu], 2.6, 1.7), R=2.4, luz=.06); c.p(HUESO, P(mu + V(-1.6, 0), mu + V(1.4, .4), mu + q(1.5, 5)), tono=3)
@enemigo(104, 92, filas=dict(mover=(8, 14), ataque=(4, 9), golpe=(2, 12), muerte=(7, 14)))
def murcielago(c, s, t, m):  # peludo, orejón y con colmillos
    R = R5('22102a 552848 96526a d48a6e ffd8a0'); M = R5('2a0a2c 6a1a4e b03458 ec6a5c ffb48a'); O_ = R5('3a1028 8a2c50 e06a84 ffa89a ffdcc8'); G = R5('5a1a08 e06a10 ffc428 fff07a fffbd8')
    inc = 0; ab = .25 + .25 * onda(t); ojos = 'normal'; dx = 0
    if m == 'mover':
        a = cos(TAU * t); baja = sin(TAU * t) > 0; f = 0 if baja else .55 * abs(sin(TAU * t)); y = 2 + 3.6 * sin(TAU * t); inc = .07
    elif m == 'ataque': i = int(t * 4); a, f, y, inc, ab, dx = ((1.05, .1, -4, -.22, .5, -3), (.35, .75, 1, .34, 1.15, 3), (.2, .9, 3, .42, 1.3, 5), (-.5, .2, 1, .1, .5, 1))[i]; ojos = 'furia'
    elif m == 'golpe': a, f, y, inc, ab = ((.75, .8, -2, -.42, .9), (-.35, .6, 0, -.2, .6))[int(t * 2)]; ojos = 'cerrados'
    else:
        i = int(t * 7); ojos = 'cerrados'; a, f = (.8, .9)[i % 2], (.7, .9)[i % 2]; a *= -1 if i % 2 else 1
        y = (-4, -2, 5, 14, 22, 24, 24)[i]; inc = (-.5, -1.5, -2.7, -3.6, -3.14, -3.14, -3.14)[i]; ab = .8
        if i >= 4:  # tirado en el piso, y al final una nube de polvo
            k = (i - 4) / 3; n = R5('3a2a34 6a5560 a08c90 ccbcb8 f0e6dc'); y = 21 + k * 3; f = 1 - k * .5
            for l in (-1, 1):
                for j in range(3): c.p(n, E(l * (13 + 13 * k + j * 5), 25 - j * 2.2 - 6 * k, (4.6 - j) * (1 - .62 * k)), R=4, tex=.2)
                c.p(M, B((l * 3, y), (l * 13, y - 6 * f), (l * 25, y - 3 * f), (l * 22, y + 1.6), (l * 17, y + 1), (l * 14, y + 4 * f), (l * 9, y + 2), (l * 5, y + 4 * f)), R=5); c.p(R, T([(l * 4, y - 1), (l * 13, y - 6 * f), (l * 25, y - 3 * f)], 1.7, .8), R=2)
                c.p(R, B((l * 5, y - 5 * f), (l * 9, y - 11 * f), (l * 11, y - 9 * f), (l * 9, y - 2)), R=3); c.p(O_, C((l * 7.4, y - 5 * f), (l * 9.4, y - 8.4 * f), 1), tono=2, linea=False)
            c.p(R, E(0, y, 9.4, 7 * f), R=6, tex=.2)
            for l in (-1, 1):
                for u in (-1, 1): c.l(INK, [(l * 3.8 - 1.9 * u, y - 2.4 * f - .4), (l * 3.8 + 1.9 * u, y + 1.2 * f - .4)], 1.3)
            c.p(O_, E(0, y + 4 * f, 2.2, 1.6 * f), tono=1)
            return
    q = lambda u, v: V(dx, y) + rot((u, v), inc)
    for l in (-1, 1): h = q(l * 5, -1); ala2(c, R, M, *h, l, a + (inc * l * .6), f, .9)
    # patitas con garras
    for l in (-1, 1): p0, p1 = q(l * 2.8, 7), q(l * 3.6 + (3 if m == 'ataque' else 0), 12.4); c.p(R, C(p0, p1, 1.5, 1.1), R=1.6); [c.d(*(p1 + V(k, 1)), HUESO[3], 1, 2) for k in (-1.6, .8)]
    # cuerpo peludo
    c.p(R, B(q(-6.4, -3), q(-7.4, 2), q(-5.4, 7), q(-2.6, 8), q(-1.6, 10.4), q(.6, 8.4), q(2.8, 10), q(3.8, 7.4), q(6.4, 6.4), q(7.6, 1.6), q(6, -3)), R=6, tex=.3)
    c.p(R, B(q(-3.4, 1.4), q(1, -.6), q(5.2, 1.4), q(4, 5), q(2.4, 5.6), q(1, 7.6), q(-.6, 5.8), q(-2.4, 5)), R=4, linea=False, tono=3)
    # orejas grandes con el interior rosado
    for l, k in ((-1, 0), (1, 1.4)):
        c.p(R, B(q(l * 2.4 + k, -8), q(l * 5 + k, -15), q(l * 9.6 + k, -20.4), q(l * 10.4 + k, -13), q(l * 8.4 + k, -6)), R=4, luz=.04); c.p(O_, B(q(l * 4.6 + k, -9.4), q(l * 6 + k, -14), q(l * 9 + k, -17.6), q(l * 9 + k, -12), q(l * 7.4 + k, -8.4)), R=3, linea=False, luz=-.1)
    # cabeza, mechones de los cachetes y hocico
    c.p(R, B(q(-8.6, -6.4), q(-6, -11.6), q(1, -13), q(7.6, -11.4), q(10, -6), q(11.6, -2.6), q(8.6, -2), q(7.6, .8), q(4.8, .2), q(1.6, 2), q(-1.8, .4), q(-5, .8), q(-6, -1.6), q(-9.6, -2.2)), R=7, tex=.2, luz=.04)
    c.p(R, B(q(-1.8, -3.6), q(2.4, -5.8), q(6.8, -3.4), q(5.4, -.8), q(2.4, .2), q(-.6, -.8)), linea=False, tono=3); n = q(2.6, -4.8); c.p(INK, E(*n, 1.7, 1.2), tono=0, linea=False)
    for l, x in ((-1, -3), (1, 7)):
        e = q(x + l * .4, -7)
        if ojos == 'cerrados': c.l(INK, [e + V(-2, -1.4 * l), e + V(1.4 * l, .2), e + V(-2, 1.8 * l)] if l > 0 else [e + V(2, -1.6), e + V(-1.4, .2), e + V(2, 2)], 1.5); continue
        g = lambda u, v, k=1: rot((u * l * k, v * k), inc) + e; f_ = ojos == 'furia'
        c.p(INK, B(g(-4, .6), g(-2.4, -2), g(3.8, -4.6), g(4, 0), g(1.6, 3), g(-2.4, 2.8), n=3), tono=0, linea=False)
        c.p(G, B(g(-3, .9), g(-1.6, -1.1), g(2.9, -3.2), g(3, 0), g(1, 2), g(-1.8, 1.9), n=3), R=3, linea=False, luz=.15 + .2 * f_, brilla=True); c.d(e[0] + (0 if f_ else .4), e[1] - 1.4, INK[0], 1 if f_ else 2, 3)
    b = q(2.4, .2); r = 1.4 + 3.6 * ab; c.p(O_, E(b[0], b[1] + r * .4, 2.6 + 1.6 * min(1, ab), r), R=3, tono=0)
    for l in (-1, 1): c.p(DIENTE, P((b[0] + l * 2.4 - 1, b[1] - 1.4), (b[0] + l * 2.4 + 1.2, b[1] - 1.4), (b[0] + l * 2.2, b[1] + 3.4)), tono=3, linea=False)
    if ab > .8: c.p(O_, E(b[0], b[1] + r * .95, 1.8, 1.4), tono=2, linea=False, dentro=O_)
@enemigo(56, 44, fps=11)
def arana(c, s, t):
    R, D = rampa('5e3b34'), rampa('3a2430'); 
    for l in (-1, 1):
        for i in range(4):
            u = onda(t, i * .25 + (l > 0) * .5); ang = -.95 + i * .62; x0 = l * 4 + 1; k = V(l * (13 + 2 * cos(ang * 1.4)), -9 + i * 5.2 - max(0, u) * 3); p = V(l * (17 + 3.5 * cos(ang)) + u * 2.4, 4 + i * 4 - max(0, u) * 3.2)
            c.p(D, T([(x0, 0), k, p], 1.7, .7), R=1.8, luz=.12)
    c.p(R, E(-4, -5, 10, 8.6), R=8, tex=.25); c.p(ROJO, P((-8, -9), (-1, -9), (-4.4, -5), (-1, -1), (-8, -1), (-4.4, -5)), linea=False, tono=2, brilla=True)
    c.p(R, E(6, 2.5, 6.6, 5.6), R=6, tex=.2, luz=.1)
    for x, y, r in ((4, 1.4, 1.5), (8.6, 1.4, 1.5), (2, -1.4, 1), (6.4, -1.8, 1.1), (10.6, -1, 1)): c.p(ROJO, E(x, y, r), tono=3, brilla=True)
    for k in (4, 8.5): c.p(DIENTE, P((k - 1.3, 6), (k + 1.3, 6), (k + .4, 10 + onda(t * 2) * .8)), tono=3)
@enemigo(72, 72, filas=dict(mover=(8, 9), ataque=(4, 9), golpe=(2, 12), muerte=(8, 14)))
def hongo(c, s, t, m):  # sombrero pesado, láminas a la vista, ojos que brillan en la sombra y esporas alrededor
    T_ = R5('2e1a34 7a5a66 c8a894 f0dcb8 fff8e0'); H = R5('260a3e 5c1e86 a23cc8 dc7ae8 ffc8f4'); M = R5('4a2a66 a07ac0 ecd0f0 fff4ff ffffff'); L_ = R5('2a1030 5a3050 96607a d09a9a f0ccb8'); V_ = R5('2c5a10 7ab81c c8f03c f0ff90 ffffe0')
    P0 = 17.4; inc = 0; tb = 0; cy = 0; cw = ch = 1; bw = bh = 1; ojos = 'normal'; paso = 0; br = 0
    if m == 'mover': k = onda(t); paso = k; inc = .1 * k; tb = -.07 * onda(t, -.12); cy = -1.6 * abs(onda(t, .06)); bh = 1 + .05 * cos(2 * TAU * t); cw = 1 - .035 * cos(2 * TAU * t); ch = 1 + .05 * cos(2 * TAU * t)
    elif m == 'ataque': i = int(t * 4); cy, cw, ch, bw, bh, br = ((5, 1.1, .84, 1.12, .8, 0), (-6, .9, 1.2, .92, 1.16, .55), (-4, 1.02, 1.08, .96, 1.1, 1), (1, 1.05, .94, 1.03, .96, .3))[i]; ojos = ('apretados', 'furia', 'furia', 'normal')[i]
    elif m == 'golpe': i = int(t * 2); inc, tb, cy, cw, ch, bw, bh = ((-.26, -.12, 2, 1.12, .8, 1.1, .88), (-.12, .1, 0, 1, 1.02, 1, 1))[i]; ojos = 'apretados'
    i = int(t * 8) if m == 'muerte' else 0
    if m == 'muerte':
        inc = (-.2, -.5, -.95, -1.35, -1.5, -1.5, -1.5, -1.5)[i]; f = (1, 1, 1, .92, .8, .62, .46, .34)[i]; ojos = 'cruz'; bh = (.95, .9, .8, .62, .5, .42, .36, .3)[i]; bw = (1.05, 1.08, 1.12, 1.16, 1.2, 1.15, 1, .9)[i]
    b = lambda u, v: V(0, P0) + rot((u * bw, (v - P0) * bh), inc * .45)
    # raíces que hacen de patas
    for l, u in ((-1, paso), (1, -paso)):
        q = V(l * 4.6 * bw + u * 1.8, P0 - max(0, u) * 3.4); c.p(T_, [C(b(l * 3.4, 11), q, 2.8, 2.6), C(q, q + V(l * 3.2 + 1, .6), 1.9, .8), C(q, q + V(l * .4 + 1.4, 1), 1.6, .8)], R=2.6, luz=-.12)
    # tronco panzón con la cara
    if m != 'muerte' or i < 7:
        c.p(T_, B(b(-6.4, -1), b(-8.2, 6), b(-8, 11.6), b(-4.6, 15), b(0, 15.4), b(4.8, 15), b(8.2, 11.6), b(8.4, 6), b(6.6, -1)), R=7, luz=-.02, tex=.08)
        c.l(T_, [b(-6, 8.6), b(-5.4, 12)], 1, 1, dentro=T_); c.l(T_, [b(-3.4, 11.4), b(-3, 14)], 1, 1, dentro=T_)
        for l in (-1, 1):  # bracitos
            a = b(l * 7.4, 6.4); k = V(l * (3.6 + 1.4 * br), 3.2 - 8 * br - paso * l * 1.4); c.p(T_, [C(a, a + k, 1.8, 1.5), C(a + k, a + k + V(l * 1.4, -1.8), 1, .6), C(a + k, a + k + V(l * 2, .6), 1, .6)], R=1.8, luz=-.05)
        # collar de encaje
        c.p(L_, P(b(-7.6, .6), b(7.8, .6), b(8.6, 3), b(5.6, 2.4), b(4, 4.6), b(1.4, 2.8), b(-1, 4.8), b(-3.4, 2.8), b(-6, 4.4), b(-8.4, 2.6)), R=2.4, luz=.15)
        for l, x in ((-1, -1.6), (1, 5.2)):
            e = b(x, 8)
            if ojos == 'apretados': c.l(INK, [e + V(-2 * l, -1.6), e + V(1.2 * l, .2), e + V(-2 * l, 1.8)], 1.4)
            elif ojos == 'cruz': c.l(INK, [e + V(-1.7, -1.7), e + V(1.7, 1.7)], 1.3); c.l(INK, [e + V(1.7, -1.7), e + V(-1.7, 1.7)], 1.3)
            else:
                c.p(INK, B(e + V(-2.8 * l, .2), e + V(-1 * l, -1.6), e + V(2.8 * l, -3), e + V(2.6 * l, 1), e + V(.6 * l, 2.8), e + V(-1.8 * l, 2.4), n=3), tono=0, linea=False); c.p(V_, B(e + V(-1.8 * l, .5), e + V(-.4 * l, -.8), e + V(1.9 * l, -1.7), e + V(1.8 * l, .6), e + V(.3 * l, 1.7), e + V(-1.1 * l, 1.5), n=3), R=2, linea=False, luz=.2 + (.3 if ojos == 'furia' else 0), brilla=True)
        q = b(2, 12)
        if br > .4: c.p(L_, E(*q, 2.6, 2.2), tono=0, linea=False); c.p(V_, E(q[0], q[1] + .3, 1.4, 1), tono=2, linea=False, brilla=True)
        else: c.l(INK, [q + V(-2.6, .6), q + V(0, -.4), q + V(2.6, .8)], 1.2); c.p(DIENTE, P(q + V(1, 0), q + V(2.4, .4), q + V(1.8, 2.2)), tono=3, linea=False)
    # sombrero: cae hacia un costado al morir y se desinfla
    if m == 'muerte': X, Y, A_ = ((0, 0, -.1), (-2, 0, -.45), (-6, 4, -.9), (-9, 9, -.55), (-10, 13, -.15), (-10, 15, 0), (-10, 16, 0), (-10, 16.6, 0))[i]; cw, ch = (1, 1.02, 1, 1.02, 1.08, 1.1, 1.06, .96)[i], (1, 1, 1, .92, .74, .5, .32, .22)[i]
    else: X, Y, A_ = 13 * inc, cy, inc + tb
    h = lambda u, v: V(X, Y + 1) + rot((u * cw, v * ch), A_)
    c.p(L_, B(h(-18, .4), h(-10, 4.6), h(0, 6), h(10, 4.6), h(18, .4), h(8, -2.4), h(-8, -2.4)), R=4, luz=-.3)
    for g in range(-5, 6): c.l(L_, [h(g * 1.7, 4.8 - abs(g) * .1), h(g * 3.1, .4)], 1, 3 if g % 2 else 1, dentro=L_)
    if br: c.p(V_, B(h(-14, 1), h(-7, 4.4), h(0, 5.4), h(7, 4.4), h(14, 1), h(0, 0)), R=4, linea=False, dentro=L_, tono=2 + (br > .8), brilla=True)
    c.p(H, B(h(-21, 1.6), h(-20.4, -4.4), h(-16, -10.6), h(-8.6, -15.6), h(-1, -18.6), h(3.4, -19), h(10, -15.8), h(16.4, -10.4), h(20.6, -4), h(21.4, 1.8), h(16, 2), h(9, -.4), h(0, -1.4), h(-9, -.4), h(-16, 2)), R=11, luz=-.05, tex=.05)
    c.l(H, [h(-19, 1), h(-12, -.4), h(-4, -1.6)], 1.2, 1, dentro=H)
    for u, v, r in ((-10.6, -8.4, 3.9), (1.6, -13.8, 3.6), (11.4, -7.4, 3.5), (-1.4, -5.6, 2.7), (-17, -2.6, 1.9), (17.4, -2, 1.7), (6, -3.2, 1.5), (-5.4, -14, 1.6)):
        q = h(u, v); c.p(H, E(q[0] + .5, q[1] + .9, r * cw + .7, r * .86 * ch + .6, A_), tono=1, linea=False, dentro=H); c.p(M, E(*q, r * cw, r * .82 * ch, A_), R=r * .9, linea=False, dentro=H, luz=.05)
    c.p(H, B(h(5, -17), h(10.6, -13.8), h(14.6, -9.4), h(11.6, -11), h(7.6, -14.4)), tono=4, linea=False, dentro=H)
    # esporas
    if m == 'mover':
        for k in range(4): u = (t + k / 4) % 1; c.p(V_, E(-15 + 10 * k + 2 * onda(t, k * .3), 7 - 16 * u, .7 + .8 * sin(pi * u)), tono=3, linea=False, brilla=True)
    if br > .2:
        for k in range(10): a = TAU * k / 10 + .2; d = 13 + 13 * br * (.75 + .4 * az(k, 2)); c.p(V_, E(cos(a) * d, 4 + Y + sin(a) * d * .5, 1.9 * (1.25 - br * .5) * (.7 + .5 * az(k, 4))), R=2, brilla=True)
    if m == 'golpe':
        for k in range(5): a = pi + pi * (k + .6) / 5.4; d = 17 + 7 * t; c.p(V_, E(cos(a) * d, 2 + sin(a) * d * .9, 1.4), tono=3, linea=False, brilla=True)
    if m == 'muerte' and i >= 3:
        u = (i - 3) / 4
        for k in range(12): a = TAU * k / 12 + az(k) * .5; d = (12 + 17 * u) * (.7 + .4 * az(k, 2)); c.p(V_, E(-7 + cos(a) * d, 6 + sin(a) * d * .6 - 8 * u, max(.8, (2.5 - 1.5 * u) * (.7 + .5 * az(k, 4)))), R=3, luz=.05, brilla=True, linea=u < .4)

def cuadrupedo(t, x0, x1, y, pata, piso, zanc):
    """Trote: devuelve (cadera, pie) de las 4 patas, primero las de atrás del plano."""
    out = []
    for x, f, at in ((x0, .55, 1), (x1, .05, 1), (x0 - 1, 0, 0), (x1 - 1, .5, 0)):
        u = (t + f) % 1
        q = (x + zanc * (1 - 4 * u), piso) if u < .5 else (x + zanc * (-1 + 4 * (u - .5)), piso - pata * .42 * sin(pi * (u - .5) * 2))
        out.append(((x, y), q, at))
    return out
@enemigo(64, 48, n=8, fps=14)
def lobo(c, s, t):
    R, L_, D = rampa('8d93a8'), rampa('d6d8e4'), rampa('565a74'); b = onda(t * 2) * 1.3; y = -1 + b
    P4 = cuadrupedo(t, -9, 9, y + 3, 13, 16, 6)
    def pata(q):
        (h, p, at) = q; k, p2 = ik(h, p, 7.4, 7.4, 1 if h[0] < 0 else -1); c.p(D if at else R, [C(h, k, 3.4, 2.2), C(k, p2, 2, 1.5), C(p2, p2 + V(2.2, .2), 1.5)], R=3, luz=-.1 * at)
    for q in P4[:2]: pata(q)
    c.p(R, B((-13, y - 2), (-20, y - 6 + b), (-28, y - 5 - b * 1.6), (-24, y - 1 - b), (-17, y + 2)), R=4, tex=.25); c.p(L_, P((-24, y - 4.5 - b), (-29, y - 5 - b * 1.6), (-24, y - 1.6 - b)), tono=3, linea=False)
    c.p(R, B((-14, y - 4), (-4, y - 6), (8, y - 8), (14, y - 3), (12, y + 5), (2, y + 5), (-9, y + 5), (-14, y + 3)), R=7, tex=.22); c.p(L_, B((3, y + 1), (12, y), (12, y + 6), (4, y + 6)), R=4, linea=False, dentro=R)
    for i in range(5): c.p(D, P((-10 + i * 4.6, y - 5), (-10 + i * 4.6, y - 9.5 - b * .3), (-6 + i * 4.6, y - 5.6)), R=2)
    for q in P4[2:]: pata(q)
    h = y - 6 - b * .6
    c.p(D, P((9, h - 5), (9, h - 15), (15, h - 7)), R=3); c.p(R, B((7, h - 4), (12, h - 9), (18, h - 7), (28, h - 1), (28, h + 2.4), (19, h + 5), (10, h + 6)), R=6, tex=.12, luz=.08); c.p(R, P((12, h - 6), (13.6, h - 16), (18, h - 6)), R=3)
    c.p(L_, B((18, h + 2), (27, h + 1.4), (27, h + 3.4), (18, h + 6), (12, h + 6)), R=3, linea=False); c.p(INK, E(28, h - .6, 1.7, 1.4)); c.p(ROJO, E(18.4, h - 2, 1.9, 1.4, .3), tono=3, brilla=True); c.l(INK, [(15.6, h - 4.6), (20.6, h - 2.8)], 1.3)
    c.p(INK, P((19, h + 3.6), (27, h + 2.6), (25, h + 6)), tono=0); colmillos(c, 23.4, h + 3, 3, 3, 2.4)
@enemigo(60, 48, n=8, fps=10)
def serpiente(c, s, t):
    R, V_, N = rampa('3a9a3e'), rampa('e4d878'), rampa('1f5a34')
    q = [(-25 + i * 2.35, 11 + 5 * onda(t, -i / 8) * (.45 + .55 * (i < 13))) for i in range(16)]; cu = [q[-1], (15, 7), (14, -2), (16, -8 + onda(t))]
    c.p(R, T(q + cu, 1, 5.2), R=5); 
    for i in range(1, 15, 2): c.p(N, E(q[i][0], q[i][1] - 1.6, 1.8, 1.5), linea=False, dentro=R, tono=2)
    h = cu[-1][1]
    c.p(R, B((14, h - 6), (8.6, h - 1), (8, h + 7), (13, h + 13), (18, h + 12), (22, h + 5), (21, h - 2)), R=6); c.p(V_, B((15, h), (13.4, h + 6), (15.6, h + 11.6), (19.6, h + 6), (19, h)), R=4, linea=False, dentro=R)
    for i in range(3): c.l(V_, [(14, h + 3 + i * 3), (19, h + 3 + i * 3)], 1, 1, dentro=V_)
    c.p(R, B((12, h - 4), (16, h - 8), (23, h - 6), (27, h - 2), (24, h + 1.6), (16, h + 2)), R=5, luz=.12); c.p(AMBAR, E(20.4, h - 3.4, 2, 1.7), tono=3, brilla=True); c.d(20.6, h - 5, INK[0], 1, 3)
    if t < .6: c.l(ROJO, [(26, h), (29, h + .6)], 1, 2)
    colmillos(c, 23.6, h + 1, 2, 2, 3)

def fantasma(c, s, t, R, y=0, w=1., h=1.):
    n = 5; p = [(-s * w, y - s * .15), (-s * .8 * w, y - s * .95 * h), (0, y - s * 1.35 * h), (s * .84 * w, y - s * .95 * h), (s * 1.02 * w, y - s * .1), (s * .98 * w, y + s * .7)]
    for i in range(2 * n + 1): x = s * w * (1 - i / n); p.append((x * .96 - s * .16 * onda(t), y + s * (1.25 if i % 2 else .86) + 1.6 * onda(t, i * .2)))
    p.append((-s * w * 1.0, y + s * .7)); c.p(R, B(*p, n=4), R=s * .8)
@enemigo(52, 56, fps=8)
def espectro(c, s, t):
    R = R5('3a2a6e 7a68b8 b0a0e4 dcd2ff ffffff'); b = onda(t)
    fantasma(c, s * .9, t, R)
    for l in (-1, 1): c.p(R, T(curva((l * 12 + 2, -1), (l * 19 + 3, 1 + b * l), (l * 17 + 7, -6 + b * 2)), 3.6, 2.2), R=3)
    for x in (-1, 8): c.p(INK, E(x, -7, 3, 4)); c.p(VIOL, E(x + .6, -7, 1.4, 1.8), tono=3, brilla=True, linea=False)
    c.p(INK, E(4, 2, 3, 4 + b), tono=0)
@enemigo(68, 60, fps=9)
def ojo(c, s, t):
    R, B_ = rampa('d8286a'), R5('6a3040 b88a90 f0dcd4 fff6ee ffffff')
    for i in range(7):
        a = pi * .62 + i * pi * .76 / 6 + .02; o = 2.4 * onda(t, i * .17); p0 = pol(s * .8, a); p1 = pol(s * 1.4, a); n = V(-sin(a), cos(a))
        c.p(R, T(curva(p0, p1 + n * o, pol(s * 1.72, a) - n * o * 1.6), 3, 1.1), R=2.6); c.p(AMBAR, E(*(pol(s * 1.72, a) - n * o * 1.6), 1.8), tono=3, brilla=True)
    c.p(B_, E(0, 0, s), R=s)
    for a in (2.4, 3, 3.6, 4.3, 1.9): c.l(ROJO, [pol(s * .96, a), pol(s * .74, a + .12), pol(s * .55, a - .1)], 1.2, 2, dentro=B_)
    mx = 5 + 1.4 * onda(t); my = 1.2 * onda(t, .25)
    c.p(R, E(mx, my, 9.4), R=9, brilla=True); c.l(R, [pol(8, u, (mx, my)) for u in np.linspace(0, TAU, 24)], 1, 1); c.p(INK, E(mx + .8, my, 2.4, 6.4)); c.d(mx - 4, my - 5, (255, 255, 255), 3, 3)
    c.p(R, [B((-s * 1.02, -4), (-s * .7, -s * .85), (0, -s * 1.1), (s * .75, -s * .8), (s * 1.02, -3), (s * .5, -s * .52), (-s * .2, -s * .6))], R=5)
@enemigo(48, 60, fps=10)
def calavera(c, s, t):
    F = R5('0a5a4a 14a07a 48e8a0 a8ffc8 f4fff0'); b = onda(t)
    f = [(-13, 4), (-15 - b, -6)] + [(-12 + i * 4.4, (-24 if i % 2 else -15) - 3 * onda(t, i * .3)) for i in range(6)] + [(14, -6), (12, 4)]; c.p(F, B(*f), R=8, luz=.1, brilla=True)
    c.p(HUESO, [E(4.4, 11 + b * 1.1, 6.6, 3.6)], R=3, luz=-.1); c.p(HUESO, [E(0, -2, 13, 12), C((0, 6), (8, 7), 5)], R=11, luz=.08)
    for x, r in ((-1, 4.2), (8.6, 3.6)): c.p(INK, E(x, -1, r, r + .4)); c.p(F, E(x + 1, -1, 1.7), tono=4, brilla=True, linea=False)
    c.p(INK, P((4, 4), (6, 4), (5, 7)), tono=0); colmillos(c, 4.6, 9.4, 6, 5, 2.6); c.l(HUESO, [(-8, -11), (-5, -7), (-7, -4)], 1.2, 1)
@enemigo(68, 76, n=8, fps=8)
def medusa(c, s, t):
    k = onda(t); R, I = R5('0f4a6e 1f8aa8 36c8dc 90f0f0 f0ffff'), VIOL; w = s * (1 + .1 * k); y = -8 + 2 * k
    for i in range(7):
        x = (i - 3) * w * .27; L_ = [(x + 3.4 * onda(t, -j * .12 + i * .1) * j / 6, y + 4 + j * (4.4 + .4 * (i % 2 * 2) - .4 * k)) for j in range(8)]; c.p(R if i % 2 else I, T(L_, 2, .7), R=2, luz=-.05, brilla=i % 2 == 0)
    c.p(R, B((-w, y + 4), (-w * .92, y - s * .5), (-w * .4, y - s * .98), (w * .4, y - s * .98), (w * .92, y - s * .5), (w, y + 4), (w * .6, y + 7), (w * .3, y + 4), (0, y + 7), (-w * .3, y + 4), (-w * .6, y + 7)), R=s * .7)
    c.p(I, E(-4, y - s * .42, 7, 5), R=5, linea=False, brilla=True)
    for x in (4, 13): c.d(x, y - 6, (10, 40, 70), 3, 5); c.d(x, y - 6, (255, 255, 255), 1, 2)
    c.p(R, B((-w * .6, y - s * .55), (-w * .25, y - s * .84), (0, y - s * .84), (-w * .35, y - s * .6)), tono=4, linea=False)
@enemigo(56, 56, n=8, fps=10)
def estrella(c, s, t):
    R = R5('8a4a08 dc9a14 ffd838 fff29a ffffff'); a = -pi / 2 + .22 * onda(t); q = []
    for i in range(10): q.append(pol(s * (1.42 if i % 2 == 0 else .72), a + i * pi / 5))
    c.p(R, B(*q, n=3), R=9, luz=.08, brilla=False)
    for i in range(3): u = (t + i / 3) % 1; p = pol(s * (1.0 + u * .5), TAU * (i / 3 + .1) + u); c.d(p[0], p[1], R[4], 2, 2, True)
    for x in (0, 7.4): c.d(x, -4, (70, 30, 20), 3, 5); c.d(x, -4, (255, 255, 255), 1, 2)
    enojo(c, .6, -6, 3); enojo(c, 9, -6, 3, d=-1); c.p(ROJO, E(5, 4.4, 3, 1.8 + .6 * onda(t)), tono=1)

def roca(c, x, y, rx, ry, R, k=0, tex=.2, n=8):
    c.p(R, P(*[(x + rx * cos(TAU * i / n + .3) * (1 + .12 * sin(i * 2.7 + k)), y + ry * sin(TAU * i / n + .3) * (1 + .12 * cos(i * 3.1 + k))) for i in range(n)]), R=min(rx, ry) * .55, tex=tex, o=(x, y))
@enemigo(88, 80, n=8, fps=8)
def golem(c, s, t, R=None, N=AMBAR, musgo=True):
    R = R or rampa('8496a2'); M = rampa('6fae3a'); k = onda(t); y = -abs(k) * 1.6 + 1; z = s / 28
    q = lambda x, yy: (x * z, yy * z)
    def br(l, u): roca(c, *q(l * 26 + 2, -8 + y), 7 * z, 7.4 * z, R, 2 + l); roca(c, *q(l * 29 + 2 + u * 4, 8 + y - max(0, u) * 3), 9 * z, 10 * z, R, 5 + l)
    br(-1, -k)
    for l, u in ((-1, k), (1, -k)): roca(c, *q(l * 10 + u * 3, 24 - max(0, u) * 4), 9 * z, 7 * z, R, l)
    roca(c, *q(0, 2 + y), 23 * z, 19 * z, R, 1, n=9)
    c.l(R, [q(-14, -4 + y), q(-9, 3 + y), q(-12, 10 + y)], 1.4 * z, 0, dentro=R); c.l(R, [q(15, 8 + y), q(11, 12 + y), q(13, 17 + y)], 1.4 * z, 0, dentro=R)
    f = 1 + .16 * k; c.p(INK, P(*[pol(7.4 * z, i * pi / 3, q(4, 5 + y)) for i in range(6)])); c.p(N, P(*[pol(5.4 * z * f, i * pi / 3, q(4, 5 + y)) for i in range(6)]), R=4 * z, luz=.2, brilla=True)
    for a in (.5, 2.4, 3.9): c.l(N, [pol(7 * z, a, q(4, 5 + y)), pol(12 * z, a + .2, q(4, 5 + y)), pol(15 * z, a - .1, q(4, 5 + y))], 1.3 * z, 2, brilla=True, dentro=R)
    roca(c, *q(6, -17 + y), 13 * z, 10 * z, R, 3); c.p(INK, B(q(-1, -17 + y), q(7, -20 + y), q(17, -17 + y), q(7, -13 + y)))
    for x in (4, 12): c.p(N, E(*q(x, -16.6 + y), 2.6 * z, 1.8 * z), tono=3, brilla=True, linea=False)
    if musgo:
        c.p(M, B(q(-6, -23 + y), q(2, -29 + y), q(13, -27 + y), q(8, -23.5 + y), q(3, -21 + y), q(0, -24 + y)), R=3, tex=.2); c.p(M, B(q(-34, -13 + y), q(-24, -17 + y), q(-18, -12 + y), q(-26, -10 + y)), R=3, tex=.2)
    br(1, k)
@enemigo(72, 60, n=8, fps=11)
def escarabajo(c, s, t):
    R, D, G = rampa('2a78dc'), rampa('28304e'), AMBAR; b = onda(t * 2) * .8; y = 1 + b
    for i, x in enumerate((-10, 1, 12)):
        for at in (1, 0):
            u = onda(t, i * .33 + at * .5); c.p(D, T([(x, y + 6), (x + 2 + u * 3, y + 9 - at * 2), (x + (3 if i else -3) + u * 5, 21 - at * 3 - max(0, u) * 3)], 2, 1), R=1.8, luz=.1 - at * .25)
    c.p(R, B((-25, y + 5), (-24, y - 7), (-12, y - 17), (2, y - 17), (10, y - 8), (11, y + 6), (-6, y + 11)), R=13); c.l(R, curva((9, y - 9), (-6, y - 6), (-25, y + 1)), 1.6, 0, dentro=R)
    c.p(R, B((-19, y - 8), (-10, y - 14.6), (-3, y - 14), (-10, y - 10)), tono=4, linea=False)
    for x, yy in ((-14, 4), (-3, 1), (-8, -7)): c.p(G, E(x, y + yy, 1.9), tono=2, linea=False, dentro=R)
    c.p(D, B((8, y - 9), (17, y - 9), (22, y), (18, y + 8), (9, y + 7)), R=7, luz=.12)
    c.p(D, T(curva((18, y - 6), (28, y - 7), (30, y - 20)), 3, 1), R=2.6, luz=.2); c.p(D, T(curva((14, y - 8), (19, y - 14), (17, y - 19)), 2, .8), R=2, luz=.2)
    c.p(ROJO, E(18, y - 1.6, 2.4), tono=3, brilla=True); c.p(D, T(curva((20, y + 5), (26, y + 5), (26, y + 1 + b)), 1.6, .8), R=2)
def gema(c, x, y, w, h, R, inc=0, brilla=False):
    """Cristal facetado de cuatro caras."""
    q = lambda a, b: V(x, y) + rot((a * w, b * h), inc); t, b, l, r, m = q(0, -1), q(0, 1), q(-1, -.1), q(1, -.25), q(.15, 0)
    c.p(R, P(t, r, b, l), tono=2, brilla=brilla); c.p(R, P(t, m, l), tono=3, linea=False, brilla=brilla); c.p(R, P(t, r, m), tono=4, linea=False, brilla=brilla); c.p(R, P(l, m, b), tono=1, linea=False, brilla=brilla); c.l(R, [q(-.25, -.6), q(-.5, -.12)], 1, 4)
@enemigo(76, 84, n=8, fps=8)
def cristal(c, s, t):
    k = onda(t); R = R5('0c4468 2a8ab4 4cd0e6 a4f2f4 ffffff'); y = 1.6 * k
    for i in range(5):
        a = TAU * (t + i / 5)
        if sin(a) < 0: gema(c, cos(a) * 28, y + 4 + sin(a) * 9, 3, 6, R, .2)
    for x, yy, w, h, inc in ((-13, 6, 7, 17, -.42), (14, 6, 7, 16, .45), (-7, -4, 8, 22, -.16), (9, -3, 8, 20, .2), (0, 0, 12, 30, 0)): gema(c, x, y + yy, w, h, R, inc)
    c.p(INK, B((-5, 2 + y), (3, -3 + y), (12, 2 + y), (3, 7 + y)))
    for x in (0, 7): c.p(ROJO, E(x, 2 + y, 2.2, 1.7), tono=3, brilla=True, linea=False)
    for i in range(5):
        a = TAU * (t + i / 5)
        if sin(a) >= 0: gema(c, cos(a) * 28, y + 4 + sin(a) * 9, 3, 6, R, .2, True)
@enemigo(64, 60, fps=10)
def sombra(c, s, t):
    R = R5('0e0624 1e1044 33206e 5638a4 8a60dc'); b = onda(t); n = 6
    p = [(9, -19), (15, -9), (13, 2)] + [((13 - i * 4.6) - (i * 1.2 if i % 2 else 0), (22 if i % 2 else 11) + 2 * onda(t, i * .2) - i * .6) for i in range(8)] + [(-16, 2), (-10, -12), (-1, -20)]
    c.p(R, B(*p, n=4), R=12)
    for l, q in ((-1, (-22, -4)), (1, (23, -1))):
        m = V(q[0], q[1] + 3 * b * l); c.p(R, T(curva((l * 10, -4), (l * 18, 5), m), 3.4, 1.8), R=3)
        for j in (-1, 0, 1): c.p(VIOL, T([m, m + rot((l * 6.5, -1.5), j * .5 * l)], 1.2, .4), tono=2, linea=False, brilla=True)
    c.p(INK, E(5, -9, 8, 7.4)); 
    for x, l in ((1, 1), (9, -1)): c.p(VIOL, P((x - 2.6, -11.5 - l), (x + 2.6, -11.5 + l), (x + 1 * l, -7.6)), tono=3, brilla=True)
    c.l(VIOL, [(0, -4), (2, -5.4), (4, -3.6), (6, -5.4), (8, -3.6), (10, -5)], 1, 2, brilla=True)
def cuerno(c, a, b, d, r, R=HUESO): c.p(R, T(curva(a, b, d), r, .6), R=r, luz=.05)
@enemigo(92, 68, n=8, fps=10)
def gargola(c, s, t):
    a = onda(t); R, M = rampa('7f93a0'), rampa('55606e'); y = 1 - a * 3
    for l in (-1, 1): ala(c, R, M, l * 8 - 2, y - 4, 31, a, l)
    c.p(R, T(curva((-6, y + 13), (-20, y + 20), (-22, y + 8 + 2 * a)), 2.6, 1), R=2.4); c.p(R, P((-25, y + 9 + 2 * a), (-21, y + 1 + 2 * a), (-18, y + 9 + 2 * a)), R=2)
    for l in (-1, 1): c.p(R, [C((l * 7, y + 10), (l * 9 + 2, y + 17), 4.4, 3), C((l * 9 + 2, y + 17), (l * 9 + 6, y + 19), 2.6)], R=4, tex=.2)
    c.p(R, B((-11, y - 6), (0, y - 10), (12, y - 6), (10, y + 8), (0, y + 14), (-10, y + 8)), R=9, tex=.25); c.l(R, [(-6, y + 2), (-3, y + 6), (-5, y + 10)], 1.2, 0)
    for l in (-1, 1): c.p(R, [C((l * 11, y - 2), (l * 15 + 1, y + 6), 3.4, 2.8), C((l * 15 + 1, y + 6), (l * 11 + 5, y + 11), 3)], R=3, tex=.2)
    for l in (-1, 1): cuerno(c, (l * 6 + 2, y - 20), (l * 14 + 2, y - 22), (l * 11 + 3, y - 32), 2.8)
    c.p(R, B((-7, y - 16), (2, y - 24), (11, y - 17), (12, y - 9), (4, y - 5), (-6, y - 8)), R=7, tex=.18, luz=.08)
    for x, l in ((0, 1), (8, -1)): c.p(AMBAR, P((x - 3, y - 17 - l), (x + 3, y - 17 + l), (x + l, y - 12.4)), tono=3, brilla=True)
    c.p(INK, E(4.5, y - 8.4, 4.6, 1.8)); colmillos(c, 4.5, y - 7.4, 4.2, 2, -3.6)

# ─── Volcán ───
@enemigo(68, 44, n=8, fps=14)
def salamandra(c, s, t):
    R, V_ = rampa('ff6a3a'), rampa('ffd07a'); D = rampa('8a2418'); o = [(-30 + i * 3.4, 5 + 3.4 * onda(t, -i * .1) * (1 - i / 10)) for i in range(10)]
    for h, p, at in cuadrupedo(t, -7, 8, 7, 8, 14, 5)[:2]: c.p(D, [C(h, p, 2.2, 1.6), C(p, (p[0] + 2, p[1]), 1.5)], R=2)
    for i in range(6): x = -13 + i * 4.4; f = 5 + 2.4 * onda(t, i * .27); c.p(LAVA, B((x - 2.6, 1), (x - 2.4, -2 - f * .5), (x - 3 - f * .3, -4 - f), (x + 1.6, -1 - f * .5), (x + 2.6, 1)), R=6, luz=.05, brilla=True)
    c.p(R, T(o + [(6, 5)], 1, 5.6), R=5); c.p(R, B((-14, 1), (0, -1), (11, 0), (12, 8), (0, 10), (-13, 9)), R=5); c.l(V_, [(-11, 9), (0, 10), (10, 8.4)], 2, 2, dentro=R)
    for x in (-9, -2, 5): c.p(D, E(x, 2.4, 2, 1.4), linea=False, tono=2, dentro=R)
    for h, p, at in cuadrupedo(t, -7, 8, 7, 8, 14, 5)[2:]: c.p(R, [C(h, p, 2.6, 1.8), C(p, (p[0] + 2.4, p[1]), 1.6)], R=2)
    c.p(R, B((8, -1), (14, -7), (22, -5), (28, 1), (26, 5), (16, 7), (9, 6)), R=6, luz=.1); c.p(AMBAR, E(18.6, -2.6, 2.7), tono=3, brilla=True); c.d(19, -5, INK[0], 1, 4); c.l(D, [(18, 4), (27, 2.4)], 1.1, 0)
@enemigo(60, 60, fps=8)
def magmoide(c, s, t):
    k = onda(t); R = rampa('5a4a5c'); y = s * .82; w, h = s * (1.16 + .07 * k), s * (1.42 - .13 * k); q = lambda a, b: (a * w, y - b * h)
    for i, x in enumerate((-.72, -.3, .2, .66)): f = 3 + 2.5 * onda(t, i * .3); c.p(LAVA, B(q(x - .2, .1), (x * w - 3, y + f), (x * w + 3, y + f), q(x + .2, .1)), R=4, brilla=True)
    for x, b, r, l in ((-.62, .62, -.5, 13), (-.2, .9, -.15, 15), (.3, .9, .25, 12)): p = V(*q(x, b)); c.p(R, P(p + rot((-6, 5), r), p + rot((0, -l), r), p + rot((6, 5), r)), R=4, tex=.2, luz=.1); c.l(LAVA, [p + rot((0, -l * .6), r), p + rot((1, 0), r)], 1.2, 2, brilla=True)
    c.p(R, B(q(-1, .06), q(-.96, .5), q(-.5, .94), q(.12, 1.02), q(.7, .86), q(1, .42), q(1, .05), q(.4, -.04), q(-.4, -.04)), R=12, tex=.26)
    for L_ in ([(-.98, .4), (-.66, .5), (-.5, .3), (-.16, .4), (-.1, .8), (-.24, 1)], [(-.5, .3), (-.56, .04)], [(-.16, .4), (-.06, .1)], [(.98, .3), (.8, .22), (.72, .02)], [(-.66, .5), (-.6, .8)]): c.l(LAVA, [q(*p) for p in L_], 2.2, 2 + (k > 0), brilla=True, dentro=R)
    for x in (.16, .62): c.p(INK, E(*q(x, .6), 4.6, 4)); c.p(AMBAR, E(q(x, .6)[0] + .8, q(x, .6)[1], 2.6), tono=3, brilla=True, linea=False)
    enojo(c, q(.1, .78)[0], q(.1, .78)[1], 4.4, R); enojo(c, q(.68, .78)[0], q(.68, .78)[1], 4.4, R, -1)
    c.p(INK, B(q(.08, .32), q(.4, .36), q(.76, .32), q(.42, .1 - .05 * k))); c.p(LAVA, B(q(.16, .28), q(.4, .3), q(.68, .28), q(.42, .14 - .05 * k)), tono=3, brilla=True, linea=False)
@enemigo(68, 60, n=8, fps=12)
def diablillo(c, s, t, col='ff5a26'):
    a = onda(t); R, M, D = rampa(col), rampa('8a1a2c'), rampa('4a2a3a'); y = -2 - a * 2
    for l in (-1, 1): ala(c, R, M, l * 4 - 2, y - 1, 17, a, l, 3)
    c.p(R, T(curva((-3, y + 11), (-16, y + 18), (-17, y + 5 + a * 2)), 1.6, 1), R=1.6); c.p(M, P((-20, y + 6 + a * 2), (-17, y - 1 + a * 2), (-13.6, y + 6 + a * 2)), R=2)
    for l, u in ((-1, a), (1, -a)): c.p(R, [C((l * 3, y + 10), (l * 4 + u, y + 17), 2.6, 1.8)], R=2.4); c.p(D, C((l * 4 + u, y + 18), (l * 4 + 2 + u, y + 18.6), 1.8), R=2)
    c.p(R, B((-6, y + 1), (6, y + 1), (6, y + 10), (0, y + 13), (-6, y + 10)), R=5); c.p(rampa('ffb070'), E(1.6, y + 7, 3.2, 3.8), R=3, linea=False, dentro=R)
    m = V(14, y + 5 + a); c.p(D, T([m + V(-3, 13), m + V(2, -13)], 1.1, 1.1), R=1.4, luz=.2); c.p(AMBAR, [*T([m + V(-2, -13), m + V(-1.6, -18), m + V(-1.4, -20)], 1, .6), *T([m + V(2, -13), m + V(3, -21)], 1, .6), *T([m + V(6, -13), m + V(7.6, -18), m + V(7.4, -20)], 1, .6), *T([m + V(-2, -13), m + V(6, -12.6)], 1, 1)], R=1.4, brilla=True)
    c.p(R, [C((5, y + 3), m, 2.4, 2)], R=2.4)
    for l in (-1, 1): cuerno(c, (l * 6 + 1, y - 13), (l * 10 + 1, y - 17), (l * 9 + 2, y - 23), 2.2)
    for l in (-1, 1): c.p(R, P((l * 8 + 1, y - 8), (l * 16 + 1, y - 12), (l * 8 + 1, y - 3)), R=2)
    c.p(R, E(1, y - 6.4, 9.4, 8.4), R=8, luz=.08)
    for x, l in ((0, 1), (7, -1)): c.p(AMBAR, P((x - 2.6, y - 9 - l), (x + 2.6, y - 9 + l), (x + .6 * l, y - 5)), tono=4, brilla=True)
    boca(c, 4, y - 1.8, 4.4, 1.9, 4)

# ─── Glaciar ───
@enemigo(48, 48, n=8, fps=10)
def pinguino(c, s, t):
    k = onda(t); R, B_, N = rampa('2f7ec4'), BLANCO, AMBAR; y = abs(k) * -1.4; i = k * .12; g = lambda x, yy: V(0, 13) + rot((x, yy - 13), i) + V(0, y)
    for l, u in ((-1, k), (1, -k)): c.p(N, C((l * 4.4, 14 - max(0, u) * 3), (l * 4.4 + 3, 14.6 - max(0, u) * 3), 2.2, 1.8), R=2)
    c.p(R, T([g(-9, 0), g(-13 - k, 5 - 2 * k), g(-14 - k * 2, 9 - 4 * k)], 3, 1.2), R=2.5, luz=-.15)
    c.p(R, B(g(-10, 4), g(-9.6, -5), g(-5, -14), g(3, -16), g(9, -11), g(10, 0), g(9.4, 9), g(3, 14), g(-7, 13)), R=9)
    c.p(B_, B(g(-1, -6), g(4, -11), g(9, -8), g(9.4, 4), g(6, 12), g(-1, 11), g(-4, 3)), R=6, linea=False, dentro=R)
    for x in (1, 7): q = g(x, -8); c.d(q[0], q[1], (16, 30, 70), 2, 4); c.d(q[0], q[1], (255, 255, 255))
    c.p(N, P(g(3.6, -4), g(10.6, -2.6), g(4, -.8)), R=2); c.p(R, T([g(4, 0), g(9 + k, 5 + k * 2), g(9 + k * 2, 9 + 3 * k)], 2.8, 1.2), R=2.5, luz=.1)
    for x, h, w in ((-5, 6, 2.4), (0, 10, 2.6), (5, 6.6, 2.4)): c.p(HIELO, P(g(x - w, -13), g(x, -14 - h), g(x + w, -13)), R=2, luz=.1, brilla=True)
@enemigo(56, 60, fps=8)
def espiritu_hielo(c, s, t):
    R = R5('14507e 4aa4cc 98e0f0 d8faff ffffff'); b = onda(t); fantasma(c, s * .82, t, R, y=2)
    for x, y, w, h, i in ((-9, -14, 3.4, 9, -.6), (9, -15, 3.4, 9, .5), (-3, -19, 4, 11, -.2), (4, -20, 4, 12, .16)): gema(c, x, y, w, h, HIELO, i, True)
    for l in (-1, 1): gema(c, l * 19 + 1, 2 + 2.6 * b * l, 3.4, 7, HIELO, .5 * l, True)
    for x in (0, 8.4): c.p(R5('0a2a5a 0a2a5a 14407e 2060b0 3a8ae0'), P((x - 3, -6), (x, -9.6), (x + 3, -6), (x, -1.6)), tono=1); c.d(x, -6, (240, 255, 255), 1, 2, True)
    c.l(R, [(1, 4), (3, 5.4), (5, 4), (7, 5.4)], 1.2, 0)
@enemigo(96, 84, n=8, fps=8)
def yeti(c, s, t):
    k = onda(t); R, F = R5('4a5a86 8a9cc4 c4d2ea ecf4ff ffffff'), rampa('5f8fc0'); y = -abs(k) * 1.8 + 1
    def pel(p, R_=7, luz=0): c.p(R, B(*p, n=3), R=R_, tex=.3, luz=luz)
    def br(l, u):
        m = V(l * 29 + 3 + u * 5, 12 + y - abs(u) * 2); c.p(R, [C((l * 20, -10 + y), (l * 29, 1 + y), 9, 8), C((l * 29, 1 + y), m, 8, 8.6)], R=7, tex=.3); c.p(F, E(m[0], m[1] + 6, 5.6, 4.6), R=4)
        for j in (-1, 0, 1): c.p(HIELO, P((m[0] + j * 3.6 - 1.3, m[1] + 9), (m[0] + j * 3.6 + 1.3, m[1] + 9), (m[0] + j * 4, m[1] + 13)), tono=4)
    br(-1, -k)
    for l, u in ((-1, k), (1, -k)): c.p(R, C((l * 10, 18), (l * 11 + u * 3, 26 - max(0, u) * 4), 8, 7), R=6, tex=.3); c.p(F, E(l * 11 + 3 + u * 3, 31 - max(0, u) * 4, 7, 3), R=3)
    pel([(-24, -10 + y), (-14, -26 + y), (0, -31 + y), (16, -26 + y), (25, -8 + y), (22, 12 + y), (13, 24 + y), (8, 20 + y), (3, 26 + y), (-3, 20 + y), (-10, 25 + y), (-20, 14 + y)], 14)
    c.p(R, B((-3, 2 + y), (7, -1 + y), (16, 4 + y), (13, 15 + y), (4, 17 + y), (-3, 11 + y)), R=7, linea=False, luz=.25, tex=.15, dentro=R)
    for l in (-1, 1): cuerno(c, (l * 13 + 3, -24 + y), (l * 25 + 3, -26 + y), (l * 21 + 4, -38 + y), 3.6, rampa('8fb4d8'))
    c.p(F, B((-6, -16 + y), (0, -23 + y), (7, -20 + y), (14, -23 + y), (20, -15 + y), (16, -4 + y), (7, -1 + y), (-2, -5 + y)), R=7)
    for x in (2, 12): c.p(HIELO, E(x, -14 + y, 2.8, 2.2), tono=3, brilla=True); c.d(x + 1, -15 + y, INK[0], 1, 2)
    enojo(c, 1.4, -18 + y, 4.6, R); enojo(c, 13, -18 + y, 4.6, R, -1); boca(c, 7, -6 + y, 6.4, 2.6 + .5 * k, 0); colmillos(c, 7, -4.6 + y, 5, 2, -4.4); br(1, k)

# ─── Abismo ───
@enemigo(68, 60, n=8, fps=10)
def devorador(c, s, t):
    R = rampa('7a2ab4'); k = onda(t); ab = 9 + 3.4 * k
    for i in range(5): a = pi * .72 + i * .28; c.p(R, T([pol(s * .8, a), pol(s * 1.25, a + .14 * onda(t, i * .2)), pol(s * 1.62, a + .3 * onda(t, i * .2 + .1))], 3.4, .8), R=3)
    c.p(R, E(0, 0, s), R=s, tex=.16)
    c.p(R5('10021c 24063c 3c0c5e 6a1a8a 9a3ac0'), B((-7, 3), (4, 3 - ab * .75), (17, -1 - ab * .5), (21, 3), (17, 4 + ab * .7), (4, 5 + ab * .85)), R=6, tono=1); c.p(VIOL, E(4, 4, 4, 3.4), R=3, brilla=True, linea=False)
    for i in range(5): u = i / 4; x = -1 + u * 17; c.p(DIENTE, P((x - 2.2, 3 - ab * .74 * (1 - .35 * u) - .5), (x + 2.2, 3 - ab * .74 * (1 - .35 * u) - .5), (x + .6, 3 - ab * .74 * (1 - .35 * u) + 5)), tono=3); c.p(DIENTE, P((x - 2.2, 5 + ab * .8 * (1 - .25 * u)), (x + 2.2, 5 + ab * .8 * (1 - .25 * u)), (x + .6, ab * .8 * (1 - .25 * u))), tono=2)
    c.ojo(1, -13, 5.4, VIOL, (.7, .2), rasga=True); c.ojo(11, -13.4, 3, VIOL, (.7, .2)); c.ojo(-9, -8, 2.6, VIOL, (.7, .2))
@enemigo(76, 80, n=8, fps=8)
def vacuo(c, s, t):
    R = R5('0a0424 24126a 4426a8 7a52e4 c8b0ff'); k = onda(t); y = 1.6 * k
    A = [TAU * (t + i / 4) for i in range(4)]
    for a in A:
        if sin(a) < 0: gema(c, cos(a) * 29, y + sin(a) * 11, 4, 8, R, a * .2)
    c.p(R, P((0, -31 + y), (15, -14 + y), (18, 6 + y), (3, 31 + y), (-14, 12 + y), (-17, -8 + y)), tono=2); c.p(R, P((0, -31 + y), (2, -12 + y), (-17, -8 + y)), tono=3, linea=False); c.p(R, P((0, -31 + y), (15, -14 + y), (2, -12 + y)), tono=4, linea=False); c.p(R, P((-14, 12 + y), (3, 31 + y), (4, 12 + y)), tono=1, linea=False); c.p(R, P((18, 6 + y), (3, 31 + y), (4, 12 + y)), tono=1, linea=False)
    c.p(INK, E(2, 0 + y, 11.4)); c.p(VIOL, [E(2, y, 9.6), ('-', E(2, y, 7.2))], tono=2, brilla=True, linea=False)
    for i in range(3): c.l(VIOL, [pol(1 + j * 1.3, TAU * (i / 3 - t) + j * .5, (2, y)) for j in range(6)], 1.4, 3, brilla=True)
    c.p(BLANCO, E(2, y, 2.4), tono=4, brilla=True, linea=False)
    for a in A:
        if sin(a) >= 0: gema(c, cos(a) * 29, y + sin(a) * 11, 4, 8, R, a * .2, True)
@enemigo(108, 88, n=8, fps=9)
def demonio(c, s, t):
    a = onda(t); R, M, D = rampa('cc2c30'), rampa('6a1430'), rampa('3e2634'); y = 2 - abs(a) * 1.6
    for l in (-1, 1): ala(c, D, M, l * 10 - 3, y - 12, 36, .4 + .45 * a, l)
    c.p(R, T(curva((-6, y + 18), (-26, y + 30), (-30, y + 10 + a * 3)), 2.6, 1.2), R=2.4); c.p(D, P((-35, y + 11 + a * 3), (-30, y + 1 + a * 3), (-25, y + 12 + a * 3)), R=2.4)
    for l, u in ((-1, a), (1, -a)): c.p(R, [C((l * 7, y + 16), (l * 10 + 1, y + 24), 6.4, 4.4), C((l * 10 + 1, y + 24), (l * 9 + u * 3, 34 - max(0, u) * 3), 4.2, 3)], R=5); c.p(D, C((l * 9 + u * 3, 35.6 - max(0, u) * 3), (l * 9 + 5 + u * 3, 36 - max(0, u) * 3), 3.2, 2.4), R=3)
    c.p(R, B((-17, y - 10), (-6, y - 15), (6, y - 15), (18, y - 10), (15, y + 4), (10, y + 18), (-9, y + 18), (-14, y + 4)), R=10, tex=.06)
    c.l(R, [(1, y - 8), (1.6, y + 12)], 1.4, 1, dentro=R); c.l(R, curva((-12, y - 1), (-5, y + 3), (1, y - 1)), 1.4, 1, dentro=R); c.l(R, curva((1, y - 1), (9, y + 3), (14, y - 1)), 1.4, 1, dentro=R)
    c.p(D, B((-11, y + 13), (11, y + 13), (13, y + 21), (2, y + 26), (-12, y + 21)), R=5); c.p(AMBAR, E(1.4, y + 15.6, 2.8), R=2, brilla=True)
    for l in (-1, 1):
        m = V(l * 25 + 3, y + 11 + l * a * 3); c.p(R, [C((l * 17, y - 8), (l * 24 + 1, y + 2), 6.4, 5), C((l * 24 + 1, y + 2), m, 4.8, 4.4)], R=5); c.p(D, C((l * 24 + 1.4, y + 4), m + V(0, -3), 5), R=4, luz=.1)
        for j in (-1, 0, 1): c.p(DIENTE, P(m + V(j * 3 - 1.2, 3), m + V(j * 3 + 1.2, 3), m + V(j * 3.6, 8)), tono=3)
        f = 6 + 2 * onda(t * 2, l * .2)
        c.p(LAVA, B(m + V(-3.6, 1), m + V(-3, -f * .8), m + V(l, -f * 1.6), m + V(3, -f * .8), m + V(3.6, 1), m + V(0, 3)), R=8, luz=.05, brilla=True)
    for l in (-1, 1): cuerno(c, (l * 9 + 2, y - 27), (l * 24 + 2, y - 29), (l * 18 + 3, y - 43), 4)
    c.p(R, B((-9, y - 23), (2, y - 33), (13, y - 24), (14, y - 15), (8, y - 9), (2, y - 7.6), (-6, y - 11)), R=9, luz=.08)
    for x, l in ((-2, 1), (8, -1)): c.p(AMBAR, P((x - 4, y - 24 - l * 1.4), (x + 4, y - 24 + l * 1.4), (x + l, y - 18)), tono=4, brilla=True)
    boca(c, 3.6, y - 12.6, 7, 2.9, 6)


# ─── De apoyo (cualquier mapa) ───
@enemigo(68, 76, n=8, fps=8)
def curandero(c, s, t):  # chamán con máscara de hueso y bastón de savia
    b = onda(t); R, H, M = rampa('3f8f5a'), rampa('7a4a2a'), R5('0f5a2a 2ea84a 6cf07a c8ffb8 ffffff'); y = b
    c.p(rampa('2c5a48'), B((-9, -4 + y), (-15, 12 + y), (-14, 22), (-6, 19), (0, 23), (7, 19), (14, 22), (13, 10 + y), (8, -4 + y)), R=9)
    c.p(R, B((-11, -3 + y), (-13, 6 + y), (-4, 11 + y), (0, 7 + y), (5, 11 + y), (13, 6 + y), (10, -3 + y)), R=6, tex=.2)
    for i in range(4): c.d(-7 + i * 4.6, 4 + y + (i % 2) * 2, DIENTE[3], 2, 3)
    m = V(18, 3 + y); c.p(H, T([m + V(-2, 18), m, m + V(1, -20)], 1.7, 1.5), R=1.8)
    c.p(H, T(curva(m + V(1, -19), m + V(10, -26), m + V(3, -31)), 1.8, 1), R=1.8); c.p(M, E(*(m + V(1.5, -25)), 3.8 + .6 * b), R=4, brilla=True, luz=.15)
    c.p(R, [C((8, 1 + y), m, 3, 2.4)], R=2.6)
    for i, a in enumerate((-2.3, -1.95, -1.57, -1.2, -.85)): c.p(rampa(('e0503a', 'f0b030')[i % 2]), T([pol(8, a, (0, -10 + y)), pol(17 + 2 * (i % 2) + b, a, (0, -10 + y))], 2.6, .8), R=2)
    c.p(HUESO, B((-9, -16 + y), (0, -20 + y), (10, -16 + y), (9, -6 + y), (3, 1 + y), (-1, 1 + y), (-7, -6 + y)), R=9)
    for x in (-2.4, 5.4): c.p(INK, E(x, -10 + y, 2.8, 3.4)); c.p(M, E(x + .5, -10 + y, 1.4), tono=3, brilla=True, linea=False)
    c.l(ROJO, [(-6, -15 + y), (-3, -14 + y)], 1.6, 2); c.l(ROJO, [(5, -14 + y), (8, -15 + y)], 1.6, 2); colmillos(c, 1.4, -3.4 + y, 3.4, 3, 3)
    for i in range(3): u = (t + i / 3) % 1; q = pol(20 + 3 * i, TAU * u, (0, 4)); c.l(M, [q + V(-2, 0), q + V(2, 0)], 1.2, 3, brilla=True); c.l(M, [q + V(0, -2), q + V(0, 2)], 1.2, 3, brilla=True)
@enemigo(80, 76, n=8, fps=8)
def guardian(c, s, t):  # armadura vacía detrás de un escudo enorme
    k = onda(t); A, O, Z = rampa('6f86a8'), rampa('d8a02a'), R5('0f3f8a 2a78dc 62b4ff b8e2ff ffffff'); y = -abs(k) * 1.4
    c.p(rampa('8a2440'), B((-8, -10 + y), (-20 - k, 6), (-22 - k * 2, 24), (-12, 21), (-4, 24), (2, 8 + y)), R=7)
    for l, u in ((-1, k), (1, -k)): c.p(A, [C((l * 6 - 1, 12 + y), (l * 7 + u * 3, 25 - max(0, u) * 4), 5, 4.6)], R=4); c.p(A, C((l * 7 + u * 3, 27 - max(0, u) * 4), (l * 7 + 4 + u * 3, 27.4 - max(0, u) * 4), 3.4, 3), R=3, luz=-.1)
    c.p(A, B((-13, -8 + y), (0, -11 + y), (12, -8 + y), (10, 8 + y), (6, 15 + y), (-8, 15 + y), (-12, 6 + y)), R=9, tex=.06); c.p(O, E(-13, -7 + y, 7, 6), R=5)
    c.p(A, B((-7, -22 + y), (1, -28 + y), (10, -22 + y), (11, -12 + y), (4, -8 + y), (-6, -10 + y)), R=8); c.p(INK, P((0, -19 + y), (11, -19 + y), (11, -16 + y), (0, -16 + y)))
    for x in (3.4, 8.6): c.d(x, -18 + y, Z[3], 2, 2, True)
    c.p(rampa('d03a4a'), B((-1, -27 + y), (-8 - k, -35 + y), (-16 - k * 2, -28 + y), (-9, -25 + y)), R=4)
    X = 17; g = lambda a, b_: (X + a, b_ + y * .5)
    c.p(O, B(g(-11, -15), g(0, -19), g(12, -15), g(12, 6), g(6, 19), g(0, 25), g(-6, 19), g(-11, 6)), R=6)
    c.p(rampa('3a5fa8'), B(g(-8, -12), g(0, -15.4), g(9, -12), g(9, 5), g(4.4, 16), g(0, 20.6), g(-4.4, 16), g(-8, 5)), R=8)
    f = 1 + .14 * k; c.p(Z, P(g(0, -9 * f), g(5.4 * f, 1), g(0, 11 * f), g(-5.4 * f, 1)), R=4, luz=.15, brilla=True)
@enemigo(92, 84, n=8, fps=7)
def limo_gigante(c, s, t):  # lleva a los limos chicos adentro
    k = onda(t); w, h, y = s * (1.05 + .1 * k), s * (1.5 - .18 * k), s * .75; R = rampa('4fb08a'); gelatina(c, w, h, y, R)
    N, L_ = R5('1a5a44 2a8a62 4ab07a 90dca0 d8ffe0'), rampa('9ade4a')
    for i, (x, yy, r) in enumerate(((-17, -.3, 8), (-3, -.62, 7), (-7, -.17, 6.4))):
        q = V(x + 2 * onda(t, i * .3), y + h * yy + 1.4 * onda(t, i * .3 + .2)); c.p(L_, E(*q, r, r * .84), R=r, linea=False, dentro=R)
        for d in (0, 5): c.d(q[0] + d - 1, q[1] - 2, (24, 50, 30), 2, 3)
    c.p(R, B((-w * .62, y - h * .64), (-w * .3, y - h * .9), (0, y - h * .93), (-w * .36, y - h * .76)), tono=4, linea=False)
    for x in (9, 21): c.d(x, y - h * .6, (14, 40, 34), 5, 8); c.d(x, y - h * .6, (240, 255, 248), 2, 3)
    enojo(c, 10, y - h * .68, 4); enojo(c, 23, y - h * .68, 4, d=-1); boca(c, 17, y - h * .2, 7, 3 + k, 4)
    c.p(R, T([(-w * .8, y - h * .1), (-w * .84, y + 3 + 3 * max(0, k))], 2.6, 2), R=2.4)
@enemigo(56, 60, n=8, fps=12)
def bomba(c, s, t):  # calabaza explosiva que corre hacia vos
    k = onda(t); R, M = rampa('e06a1e'), rampa('4f7a2a'); y = -abs(k) * 2.4; f = 1 + .05 * k
    for l, u in ((-1, k), (1, -k)): c.p(rampa('4a3040'), [C((l * 5, 10 + y), (l * 6 + u * 5, 19 - max(0, u) * 4), 2.2, 2), C((l * 6 + u * 5, 20 - max(0, u) * 4), (l * 6 + 4 + u * 5, 20 - max(0, u) * 4), 2.2)], R=2)
    for x, w, z in ((-9, 8, -.12), (10, 8, -.08), (-4, 9, 0), (6, 9, .02), (1, 9, .08)): c.p(R, E(x * f, y, w * f, s * .92 * f), R=8, luz=z)
    c.p(M, T(curva((1, -s * .85 + y), (0, -s * 1.3 + y), (6, -s * 1.4 + y)), 2.8, 1.8), R=2.4); c.l(HUESO, curva((6, -s * 1.4 + y), (12, -s * 1.7 + y), (13, -s * 1.35 + y)), 1.4, 1)
    q = V(13, -s * 1.3 + y); c.p(LAVA, E(*q, 2.8 + 1.2 * onda(t * 3)), tono=4, brilla=True)
    for i in range(3): d = pol(4 + 3 * ((t * 2 + i / 3) % 1), TAU * (i / 3 + t), q); c.d(d[0], d[1], LAVA[3], 2, 2, True)
    for x, l in ((-2, 1), (9, -1)): c.p(LAVA, P((x - 4.4, y - 3 - l * 2), (x + 4.4, y - 3 + l * 2), (x + l, y + 3)), tono=3 + (k > 0), brilla=True)
    c.p(LAVA, P((-5, 6 + y), (-1, 8 + y), (1, 6 + y), (4, 8 + y), (7, 6 + y), (12, 6 + y), (8, 12 + y), (3, 13 + y), (-2, 11 + y)), tono=3, brilla=True)


def generar(id, SIZES):
    d = E_[id]; filas = d['filas'] or dict(mover=(d['n'], d['fps'])); cu = []
    for m, (n, _) in filas.items():
        cu.append([])
        for i in range(n):
            c = Lienzo(d['w'] + 80, d['h'] + 80, 0, d['dy']); d['f'](c, SIZES[id], i / n, *([m] if d['filas'] else [])); cu[-1].append(c.contorno())
    w, h = recortar(cu); m = dict(fw=w, fh=h, scale=round(h / (SIZES[id] * 2.4), 4))
    if not d['filas']: return cu, dict(m, frames=d['n'], fps=d['fps'])
    alto = max(h / 2 - np.nonzero(c.im[..., 3].any(1))[0][0] for c in cu[0])  # del centro a la punta al moverse: ahí van la barra y el nombre
    return cu, dict(m, alto=int(alto), anims={k: dict(row=j, frames=n, fps=f, loop=k == 'mover') for j, (k, (n, f)) in enumerate(filas.items())})
