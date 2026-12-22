"""Los 9 jefes: animación de movimiento (8 cuadros) y de ataque (4). a = fuerza del ataque 0..1."""
from enemigos import *

J_ = {}
def jefe(w, h, fps=8):
    def deco(f): J_[f.__name__] = dict(f=f, w=w, h=h, fps=fps); return f
    return deco
ORO = R5('6a3408 b8740e f0b428 ffe07a fffbe0')
AZUL_O = rampa('34507e')


def corona(c, x, y, w, h, R=ORO, joya=ROJO, i=0):
    q = lambda a, b: V(x, y) + rot((a * w, b * h), i)
    c.p(R, P(q(-1, 0), q(-1.16, -.8), q(-.56, -.42), q(-.3, -1.1), q(0, -.5), q(.3, -1.1), q(.56, -.42), q(1.16, -.8), q(1, 0), q(0, .16)), R=4, luz=.1)
    for a, b in ((-1.16, -.8), (-.3, -1.1), (.3, -1.1), (1.16, -.8)): c.p(R, E(*q(a, b - .06), w * .09), tono=4)
    c.p(joya, E(*q(0, -.2), w * .13), R=3, luz=.2, brilla=True)


@jefe(210, 200)
def titan_roca(c, s, t, a):
    k = onda(t); R = rampa('8a96a0'); D = rampa('66707e'); M = rampa('6cae38'); y = 8 - abs(k) * 3 - a * 3; br = 26 * a
    def brazo(l, u):
        roca(c, l * 56 + 2, -26 + y - br * .5, 21, 20, R, 2 + l, n=9); roca(c, l * 66 + 2, 4 + y - br * 1.4, 15, 17, D, 4 + l)
        m = V(l * 66 + 6 + u * 9, 34 + y - max(0, u) * 8 - br * 2.9); roca(c, *m, 23, 21, R, 5 + l, n=9)
        for j in range(3): c.l(R, [m + V(-9 + j * 9, 6), m + V(-10 + j * 10, 17)], 2, 0, dentro=R)
        for q in ((-10, -16, -.3), (0, -20, 0), (11, -15, .35)): gema(c, l * 56 + 2 + q[0], -34 + y - br * .5 + q[1] * .7, 5, 12, AMBAR, q[2], True)
    brazo(-1, -k)
    for l, u in ((-1, k), (1, -k)): roca(c, l * 24, 40 + y * .4, 17, 15, D, l); roca(c, l * 25 + u * 7, 62 - max(0, u) * 8, 22, 14, R, l + 2, n=9)
    # pinito que creció en la espalda
    for i in range(3): c.p(M, P((-34 - 10 + i * 2.4, -44 + y - i * 9), (-34 + k, -62 + y - i * 9), (-34 + 10 - i * 2.4, -44 + y - i * 9)), R=5, tex=.2)
    roca(c, 0, 8 + y, 52, 40, R, 1, tex=.24, n=11)
    for q in ([(-38, -6), (-26, 6), (-30, 22), (-20, 34)], [(-26, 6), (-14, 0)], [(38, 14), (28, 24), (32, 38)], [(30, -14), (36, -2)]): c.l(R, [(x, b + y) for x, b in q], 2, 0, dentro=R)
    o = V(9, 12 + y); c.p(INK, P(*[pol(18, i * pi / 3, o) for i in range(6)])); c.p(AMBAR, P(*[pol(14 + k + a * 3, i * pi / 3, o) for i in range(6)]), R=10, luz=.1 + a * .3, brilla=True)
    c.p(LAVA, P(*[pol(6 + a * 4, i * pi / 3 + .5, o) for i in range(6)]), tono=4, linea=False, brilla=True)
    for g_ in (.3, 1.5, 2.6, 3.7, 5.2): c.l(AMBAR, [pol(18, g_, o), pol(27, g_ + .15, o), pol(34, g_ - .1, o), pol(40, g_ + .05, o)], 2, 2, brilla=True, dentro=R)
    h = -36 + y; roca(c, 12, h, 29, 21, R, 3, n=9); roca(c, 14, h + 15 + a * 4, 22, 9, D, 6); c.p(INK, B((-7, h), (12, h - 7), (34, h - 1), (12, h + 8)))
    for x in (7, 24): c.p(AMBAR, P((x - 6, h - 4 + (3 if x > 10 else -1)), (x + 6, h - 4 + (-1 if x > 10 else 3)), (x + 4, h + 4), (x - 4, h + 4)), tono=3 + (a > .5), brilla=True)
    colmillos(c, 14, h + 13 + a * 2, 15, 4, -7, rampa('b8bcb8')); c.p(M, B((-14, h - 10), (2, h - 22), (24, h - 21), (38, h - 9), (24, h - 13), (16, h - 7), (8, h - 14), (-2, h - 5)), R=4, tex=.25)
    c.p(M, B((-50, -6 + y), (-40, -20 + y), (-24, -24 + y), (-28, -12 + y), (-38, -2 + y)), R=5, tex=.25, dentro=R); brazo(1, k)


@jefe(270, 190, fps=10)
def reina_murcielago(c, s, t, a):
    f = lerp(onda(t), .95, a); R, M, V_ = rampa('6a4450'), rampa('b03058'), rampa('d8b8a8'); y = 6 - f * 7
    for l in (-1, 1): ala(c, R, M, l * 14, y - 10, 78, f, l, 5)
    for l in (-1, 1): c.p(R, [C((l * 9, y + 38), (l * 11, y + 50), 6, 4)], R=5); [c.p(DIENTE, P((l * 11 + j * 5 - 2, y + 51), (l * 11 + j * 5 + 2, y + 51), (l * 11 + j * 6, y + 60)), tono=3) for j in (-1, 0, 1)]
    c.p(R, B((-25, y - 6), (-14, y - 20), (14, y - 20), (25, y - 6), (22, y + 24), (10, y + 44), (-10, y + 44), (-22, y + 24)), R=18, tex=.3); c.p(V_, B((-10, y + 2), (4, y - 4), (17, y + 2), (14, y + 24), (4, y + 36), (-8, y + 24)), R=12, tex=.2, linea=False)
    for i in range(9): u = -1 + i / 4; c.p(V_, P((u * 27 - 6, y - 6 + abs(u) * -5), (u * 27 + 6, y - 6 + abs(u) * -5), (u * 32, y + 8 - abs(u) * 8)), R=4, tex=.3)
    c.p(ORO, P((4, y + 2), (10, y + 9), (4, y + 18), (-2, y + 9)), R=4); c.p(ROJO, E(4, y + 9, 3.6), R=3, luz=.2, brilla=True)
    h = y - 24
    for l in (-1, 1): c.p(R, B((l * 9 + 2, h - 10), (l * 17 + 2, h - 40), (l * 33 + 2, h - 46), (l * 28 + 2, h - 6)), R=7, tex=.2); c.p(M, B((l * 15 + 2, h - 14), (l * 20 + 2, h - 34), (l * 29 + 2, h - 40), (l * 25 + 2, h - 12)), R=5, linea=False)
    c.p(R, B((-24, h - 4), (-14, h - 20), (4, h - 24), (20, h - 20), (29, h - 4), (22, h + 11), (4, h + 19), (-17, h + 11)), R=15, tex=.22, luz=.08); c.p(V_, B((-10, h + 6), (4, h - 2), (18, h + 6), (4, h + 17)), R=8, linea=False); c.p(INK, P((0, h - 1), (9, h - 1), (4.5, h + 3)))
    for x, l in ((-8, 1), (16, -1)): c.p(INK, E(x, h - 6, 9, 7.5, l * .3)); c.p(ROJO, E(x + 1, h - 5.6, 6, 5, l * .3), R=6, luz=.3 + a * .3, brilla=True); c.d(x + 1, h - 9, INK[0], 2, 7); c.l(INK, [(x - 9 * l, h - 13), (x + 8 * l, h - 9)], 3)
    g = 4 + a * 8; c.p(R5('2a0614 5a0f24 8a1a34 b83048 d85060'), B((-6, h + 7), (4, h + 5.6), (15, h + 7), (11, h + 9 + g), (4, h + 11 + g), (-2, h + 9 + g)), R=4); 
    for x in (-3, 12): c.p(DIENTE, P((x - 3, h + 6), (x + 3, h + 6), (x, h + 18)), tono=3)
    corona(c, 3, h - 19, 17, 19)


@jefe(230, 230)
def ojo_ancestral(c, s, t, a):
    R, B_ = rampa('b8265e'), R5('6a3040 b88a90 f0dcd4 fff6ee ffffff')
    for i in range(10):
        g_ = TAU * i / 10 + .3; n = V(-sin(g_), cos(g_)); o = 7 * onda(t, i * .17); p2 = pol(s * (1.52 + .12 * (i % 2)) + a * 6, g_) - n * o
        c.p(R, T(curva(pol(s * .85, g_), pol(s * 1.25, g_) + n * o * 1.4, p2), 7, 3.6), R=6, tex=.12); c.p(B_, E(*p2, 7.4), R=7); lo = V(cos(g_) * .3 + .5, sin(g_) * .5); c.p(AMBAR if i % 2 else VIOL, E(*(p2 + lo * 4), 4.2), R=4, brilla=True); c.p(INK, E(*(p2 + lo * 5), 1.2, 2.8), tono=0, linea=False)
    c.p(B_, E(0, 0, s), R=s * .9, tex=.05)
    for i in range(13): g_ = 1.3 + i * .37; c.l(ROJO, [pol(s * .99, g_), pol(s * .82, g_ + .08), pol(s * .7, g_ - .07), pol(s * .58, g_ + .05)], 2, 2, dentro=B_)
    m = V(12 + 4 * onda(t) * (1 - a), 3 * onda(t, .25) * (1 - a)); c.p(rampa('8a1048'), E(*m, 33), R=20); c.p(R5('5a0a3a b81a5a ff3a7a ff9a8a ffe8b0'), E(*m, 29), R=24, luz=a * .3, brilla=True)
    for i in range(22): g_ = TAU * i / 22; c.l(LAVA, [pol(13, g_, m), pol(23 + 4 * (i % 2), g_ + .05, m)], 1.6, 3 if i % 2 else 2, brilla=True)
    c.p(INK, E(*m, 7 + a * 7, 19)); c.p(LAVA, E(*m, 2 + a * 6, 12), tono=3 + (a > .5), brilla=True, linea=False); c.p(BLANCO, E(m[0] - 13, m[1] - 14, 6, 4.4, -.6), tono=4, linea=False)
    ce = 1 - a * .5; q = lambda x, yy: (x * s, yy * s)
    c.p(R, B(q(-1.04, -.02), q(-.86, -.66), q(-.4, -1.03), q(.3, -1.06), q(.86, -.7), q(1.05, -.02), q(.7, -.3 * ce - .2), q(.1, -.5 * ce - .14), q(-.6, -.38 * ce - .14)), R=13, tex=.22)
    c.p(R, B(q(-1.04, .06), q(-.6, .5), q(.1, .68), q(.7, .5), q(1.05, .06), q(.84, .7), q(.2, 1.06), q(-.5, .98), q(-.92, .58)), R=12, tex=.22, luz=-.05)
    for i in range(7): x = -.72 + i * .24; b = -.62 - .32 * (1 - (x * 1.05) ** 2) ** .5; c.p(ORO, P(q(x - .055, b + .06), q(x, b - .08), q(x + .055, b + .06), q(x, b + .15)), R=3, brilla=True, luz=a * .3)


@jefe(250, 260)
def coloso_espectral(c, s, t, a):
    R = R5('241650 5038a0 8a6ae0 bca4ff ece0ff'); A = rampa('5a5490'); b = onda(t); y = 4 * b - 6
    p = [(-44, -34 + y), (-26, -50 + y), (26, -50 + y), (46, -34 + y), (54, 10 + y), (50, 46 + y)]
    for i in range(13): p.append((50 - i * 8.4 - 6 * onda(t), y + (98 if i % 2 else 66) + 7 * onda(t, i * .13) - abs(i - 6) * 2))
    c.p(R, B(*p, (-54, 44 + y), (-54, 8 + y), n=4), R=34, tex=.1)
    for x in (-26, -8, 12, 30): c.l(R, [(x, 10 + y), (x * 1.1 - 2 * b, 40 + y), (x * 1.2 - 5 * b, 66 + y)], 2.2, 1, dentro=R)
    for i in range(3): c.l(R5('3a3a5a 6a6a8a 9a9ac0 d0d0f0 ffffff'), curva((-40, -14 + y + i * 13), (4, 6 + y + i * 16), (44, -14 + y + i * 13)), 3, 2 if i % 2 else 3, dentro=R)
    def mano(l):
        m = V(l * (74 + a * 14) + 4, 12 + y + 6 * b * l - a * 44); c.p(R, T(curva((l * 44, -26 + y), (l * 74, -20 + y), m), 14, 10), R=11, tex=.1); c.p(A, T([m + V(-l * 5, -14), m + V(-l * 1, -3)], 13, 11.5), R=9, luz=.1)
        for j in range(4): d = rot((0, 1), (j - 1.5) * .42 * (1 + a) - l * .2); c.p(R, T([m + d * 7, m + d * 18, m + d * 27 + V(-l * 2, 0)], 4.6, 1.6), R=4, luz=.15)
    mano(-1)
    for l in (-1, 1): c.p(A, B((l * 24, -42 + y), (l * 42, -58 + y), (l * 63, -42 + y), (l * 62, -22 + y), (l * 40, -22 + y)), R=11, tex=.12, luz=.05); [c.p(A, P((l * (34 + j * 11) - 5, -48 + y + j * 3), (l * (40 + j * 12), -70 + y + j * 5), (l * (34 + j * 11) + 6, -46 + y + j * 3)), R=4) for j in range(3)]
    o = V(3, -4 + y); c.p(A, P(*[pol(17, i * pi / 4 + .39, o) for i in range(8)]), R=6); c.p(VIOL, E(*o, 10 + 1.5 * b), R=9, luz=a * .4, brilla=True); c.p(INK, P((-2, y - 7), (2, y - 4), (8, y - 7), (5, y + 3), (1, y + 3)), tono=0, linea=False)
    h = -64 + y; c.p(HUESO, [E(5, h + 23 + a * 7, 15, 9)], R=6, luz=-.1); c.p(HUESO, [E(3, h, 26, 23), C((5, h + 13), (14, h + 14), 10)], R=18, luz=.08, tex=.1)
    for x, r in ((-5, 8.6), (16, 7.6)): c.p(INK, E(x, h + 2, r, r * 1.05)); c.p(VIOL, E(x + 1, h + 2, 4 + a * 2), R=4, luz=.35, brilla=True)
    c.p(INK, P((6, h + 11), (10, h + 11), (8, h + 17)), tono=0); colmillos(c, 7, h + 19, 13, 6, 6); colmillos(c, 6, h + 27 + a * 7, 11, 5, -5); c.l(HUESO, [(-16, h - 14), (-10, h - 7), (-13, h - 1)], 2, 1, dentro=HUESO)
    corona(c, 3, h - 17, 25, 26, R5('2a2a4a 5a5a90 9090d0 c8c8ff ffffff'), VIOL); mano(1)


@jefe(280, 240)
def orbe_primordial(c, s, t, a):
    A = R5('8a4a08 e0941a ffd24a fff0a0 ffffff'); s_ = s * .8
    puas(c, s_, rampa('d07010'), 14, TAU * t / 14, 1.42 + .05 * onda(t) + a * .16, .17); puas(c, s_, LAVA, 14, TAU * t / 14 + pi / 14, 1.22 + a * .2, .13)
    anillo(c, s, A, -.32, t, False, gros=4); anillo(c, s * .9, A, .5, 1 - t, False, gros=3)
    O = rampa('eda21e'); c.p(O, E(0, 0, s_), R=s_, tex=.14)
    for i in range(12): g_ = TAU * i / 12; c.l(O, [pol(s_ * .82, g_), pol(s_ * .93, g_ + .1), pol(s_ * .82, g_ + .2)], 2.4, 1, dentro=O)
    # máscara solar
    m = V(8, 2); K = rampa('fbe39a'); c.p(K, B(m + V(-36, -22), m + V(0, -36), m + V(36, -22), m + V(35, 10), m + V(16, 34), m + V(0, 38), m + V(-16, 34), m + V(-35, 10)), R=20, luz=-.02)
    c.p(LAVA, P(m + V(0, -36), m + V(8, -22), m + V(0, -10), m + V(-8, -22)), R=5, luz=a * .3, brilla=True); c.l(K, [m + V(0, -10), m + V(-3, 10), m + V(4, 11)], 2.2, 1, dentro=K)
    for l in (-1, 1): c.p(INK, B(m + V(l * 6, -5), m + V(l * 18, -14), m + V(l * 30, -9), m + V(l * 18, 1))); c.p(LAVA, E(*(m + V(l * 17 + 2, -7)), 6 + a * 2, 5), R=5, luz=.2 + a * .3, brilla=True); c.p(ORO, B(m + V(l * 4, -10), m + V(l * 18, -23), m + V(l * 34, -14), m + V(l * 18, -17)), R=3); c.l(ORO, curva(m + V(l * 26, 4), m + V(l * 18, 14), m + V(l * 24, 24)), 2.4, 1, dentro=K)
    c.p(INK, B(m + V(-14, 19), m + V(0, 16), m + V(14, 19), m + V(9, 24 + a * 6), m + V(-9, 24 + a * 6))); c.p(LAVA, B(m + V(-9, 20), m + V(0, 19), m + V(9, 20), m + V(5, 22 + a * 6), m + V(-5, 22 + a * 6)), tono=3, brilla=True, linea=False)
    corona(c, 6, -s_ + 9, 24, 24, ORO, ROJO, .06); anillo(c, s * .9, A, .5, 1 - t, True, gros=3); anillo(c, s, A, -.32, t, True, gros=4)


@jefe(300, 230, fps=9)
def dragon_igneo(c, s, t, a):
    f = lerp(onda(t), .6, a); R, M, V_, D = rampa('dc4420'), rampa('8a1c2c'), rampa('ffc068'), rampa('7a1c1c'); y = 8 - f * 6
    ala(c, D, M, 10, y - 18, 86, f, 1, 5)
    cola = curva((-26, y + 12), (-70, y + 30), (-98, y - 2 + 9 * onda(t, .2)), 14); c.p(R, T(cola, 13, 2.5), R=10, tex=.16); q = cola[-1]; c.p(LAVA, B(q + V(5, 6), q + V(-4, 6), q + V(-15, -4), q + V(-10, -7), q + V(-14, -19 - 3 * onda(t * 2)), q + V(-1, -10), q + V(5, -4)), R=8, luz=.1, brilla=True)
    for i in range(1, 12): u = cola[i]; c.p(D, P(u + V(4, -10 + i * .7), u + V(-4, -20 + i * .9), u + V(-5, -9 + i * .7)), R=3)
    def pata(x, l, at):
        X = D if at else R; b = onda(t, l) * 3; c.p(X, [C((x, y + 20), (x - 6, y + 36 + b), 11, 7), C((x - 6, y + 36 + b), (x + 3, y + 52 + b), 6.4, 5)], R=8, tex=.12)
        for j in range(3): c.p(DIENTE, P((x + 2 + j * 5, y + 52 + b), (x + 6 + j * 5, y + 52 + b), (x + 8 + j * 6, y + 60 + b)), tono=3)
    pata(-8, .3, 1); pata(30, .1, 1)
    c.p(R, B((-34, y + 2), (-14, y - 16), (16, y - 20), (38, y - 12), (42, y + 12), (26, y + 32), (-4, y + 34), (-30, y + 22)), R=24, tex=.18)
    ab = R4 if (R4 := a * 8) else 0; cu = curva((28, y - 4), (62, y - 14), (58, y - 46), 9); c.p(R, T(cu, 19, 11), R=13, tex=.14)
    c.p(V_, B((40, y + 10), (54, y - 4), (62, y - 22), (64, y - 40), (70, y - 36), (72, y - 18), (60, y + 6), (42, y + 24), (16, y + 33), (-2, y + 33), (16, y + 26)), R=9, dentro=R, linea=False)
    for i in range(7): u = i / 6; p = V(lerp(68, 10, u), lerp(y - 30, y + 32, u ** .8)); c.l(V_, [p, p + V(-10, -5)], 1.6, 1, dentro=V_)
    for i in range(9): p = V(*[lerp(v, w, 0) for v, w in zip(cu[i], cu[i])]); c.p(D, P(p + V(-14 + i * .7, -8), p + V(-25 + i, -17), p + V(-15 + i * .7, 2)), R=3)
    for x, b in ((-16, -14), (-2, -18), (12, -20)): c.p(D, P((x - 6, y + b + 2), (x - 5, y + b - 13), (x + 6, y + b + 1)), R=3)
    pata(-20, .8, 0); pata(20, .6, 0); ala(c, R, M, -4, y - 14, 92, f, -1, 5)
    h = V(64, y - 56)
    for l in (0, 1): cuerno(c, h + V(-8 + l * 9, -8), h + V(-26 + l * 9, -14), h + V(-38 + l * 12, -30), 5)
    c.p(R, B(h + V(6, 6), h + V(22, 9 + ab), h + V(38, 11 + ab * 1.5), h + V(34, 17 + ab * 1.5), h + V(14, 18 + ab), h + V(-4, 13)), R=6, luz=-.1); 
    if a > 0:
        g = 24 * a; o = h + V(36, 9 + ab * .6); c.p(LAVA, B(o + V(-12, -2), o + V(4, -6 * a), o + V(g * .8, -14 * a), o + V(g + 10, -5), o + V(g + 14, 6), o + V(g * .8, 14 * a), o + V(4, 6 * a)), R=14, luz=.1, brilla=True); c.p(LAVA, B(o + V(-10, 0), o + V(g * .6, -6 * a), o + V(g, 2), o + V(g * .6, 7 * a)), tono=4, linea=False, brilla=True)
    c.p(R, B(h + V(-15, -2), h + V(-6, -14), h + V(9, -15), h + V(22, -7), h + V(39, -4), h + V(43, 3), h + V(38, 9), h + V(18, 9), h + V(-2, 14), h + V(-14, 8)), R=11, tex=.12, luz=.06)
    colmillos(c, h[0] + 28, h[1] + 8, 12, 4, 6); c.p(D, E(*(h + V(38, 0)), 2, 1.6)); c.p(AMBAR, E(*(h + V(10, -4)), 5, 4, .2), tono=3, brilla=True); c.d(h[0] + 10, h[1] - 8, INK[0], 2, 8); c.l(D, [h + V(1, -11), h + V(17, -5)], 3.4, 1)
    for j in range(3): c.p(D, P(h + V(-10 - j * 2, 2 + j * 5), h + V(-24 - j, 4 + j * 7), h + V(-9, 8 + j * 4)), R=3)


@jefe(270, 260)
def gigante_escarcha(c, s, t, a):
    k = onda(t); R, F, I = R5('0f3a66 2f78b4 62b8e8 b0ecff ffffff'), rampa('e4f2ff'), HIELO; P_ = rampa('4a78b8'); y = 4 - abs(k) * 2
    def brazo(l, u):
        al = 46 * a if l > 0 else 10 * a; co = V(l * 62, -4 + y - al * .5); m = V(l * 66 + 4 + u * 7, 28 + y - al * 1.5)
        if l > 0:  # garrote de hielo
            d = rot((0, -1), .25 + .75 * a); c.p(P_, T([m - d * 14, m + d * 26], 4.6, 5), R=4)
            for w, h, o, i in ((12, 30, 46, 0), (8, 20, 34, .55), (8, 20, 34, -.55), (7, 17, 56, .4), (7, 17, 56, -.4)): gema(c, *(m + d * o), w, h, I, i + .25 + .75 * a, True)
        c.p(P_, [C((l * 46, -26 + y), co, 16, 13), C(co, m, 13, 12)], R=12, tex=.14)
        for j in range(3): gema(c, l * (44 + j * 11), -44 + y + j * 7 - al * .2, 8, 19 - j * 3, I, l * (.2 + j * .3), True)
        c.p(F, T([co + V(-l * 11, 8), co + V(l * 12, 5)], 6, 6), R=5, tex=.3); c.p(P_, E(*(m + V(0, 6)), 13, 11), R=9)
        for j in range(3): c.l(P_, [m + V(-7 + j * 7, 8), m + V(-7 + j * 7, 15)], 2, 0, dentro=P_)
    brazo(-1, -k)
    for l, u in ((-1, k), (1, -k)): c.p(P_, [C((l * 20, 46 + y), (l * 22 + u * 6, 72 - max(0, u) * 7), 17, 13)], R=12, tex=.14); c.p(F, T([(l * 22 - 14 + u * 6, 72 - max(0, u) * 7), (l * 22 + 14 + u * 6, 72 - max(0, u) * 7)], 7, 7), R=5, tex=.3); c.p(P_, E(l * 22 + 4 + u * 6, 87 - max(0, u) * 7, 18, 9), R=8)
    c.p(P_, B((-46, -28 + y), (-22, -44 + y), (22, -44 + y), (48, -28 + y), (44, 14 + y), (32, 44 + y), (-30, 44 + y), (-42, 14 + y)), R=30, tex=.14)
    for x, b, w, h, i in ((-22, -8, 11, 24, -.35), (24, -8, 11, 24, .35), (1, -2, 14, 30, 0), (-13, 14, 8, 18, -.2), (15, 14, 8, 18, .2)): gema(c, x, b + y, w, h, I, i, i == 0)
    c.p(F, B((-40, 32 + y), (0, 40 + y), (40, 32 + y), (42, 50 + y), (26, 62 + y), (16, 54 + y), (2, 68 + y), (-14, 54 + y), (-26, 62 + y), (-42, 50 + y)), R=8, tex=.32); c.p(ORO, E(2, 42 + y, 8), R=5); c.p(I, E(2, 42 + y, 4.4), tono=3, brilla=True)
    h = -58 + y; 
    for i, (x, w, g_) in enumerate(((-22, 6, 18), (-11, 7, 27), (2, 8, 35), (15, 7, 27), (26, 6, 18))): gema(c, x, h - 14 - g_ * .45, w, g_ * .8, I, (x - 2) * .016, True)
    c.p(R, B((-24, h - 10), (0, h - 20), (28, h - 10), (28, h + 10), (3, h + 22), (-22, h + 10)), R=14, luz=.05); c.p(P_, B((-27, h - 9), (2, h - 21), (31, h - 9), (30, h - 1), (2, h - 9), (-26, h - 1)), R=5, tex=.1)
    for x, l in ((-7, 1), (15, -1)): c.p(INK, E(x, h + 2, 8, 5.4, l * .25)); c.p(I, E(x + 1, h + 2.4, 5, 3.4, l * .25), tono=3 + (a > .5), brilla=True); c.p(F, T([(x - 9 * l, h - 6), (x + 8 * l, h - 1)], 3, 2.6), R=2.4, tex=.2)
    c.p(F, B((-25, h + 5), (-9, h + 13), (4, h + 10), (18, h + 13), (31, h + 5), (28, h + 28), (17, h + 32 + k), (11, h + 45), (3, h + 36 - k), (-6, h + 46), (-12, h + 32 + k), (-23, h + 27)), R=9, tex=.34); c.p(INK, E(4, h + 17, 8, 2.6 + a * 4)); c.p(R, E(5, h + 8, 5, 4), R=4, luz=.1)
    brazo(1, k)


@jefe(270, 270)
def heraldo_vacio(c, s, t, a):
    R = R5('080214 1c0a3c 3a1a70 6234ac a884f0'); b = onda(t); y = 4 * b; A = R5('4a1070 9a30d0 e070ff f8c0ff ffffff')
    anillo(c, s * 1.02, A, -.2, t, False, y=-30 + y, gros=3.4)
    for i in range(9):
        x = (i - 4) * 11; L_ = [(x * .8 + 9 * onda(t, -j * .1 + i * .13) * j / 6, y + 28 + j * 12 - abs(i - 4) * j * 1.2) for j in range(8)]; c.p(R, T(L_, 9, 1.4), R=7, tex=.1, luz=-.05 if i % 2 else .1)
    c.p(R, B((-46, -14 + y), (-20, -28 + y), (24, -28 + y), (50, -14 + y), (42, 26 + y), (24, 48 + y), (-20, 48 + y), (-40, 26 + y)), R=26, tex=.12)
    c.l(A, curva((-32, -8 + y), (0, 40 + y), (0, 46 + y)), 2.6, 2, brilla=True, dentro=R); c.l(A, curva((36, -8 + y), (6, 40 + y), (4, 46 + y)), 2.6, 2, brilla=True, dentro=R)
    o = V(3, 14 + y); c.p(A, P(o + V(0, -13), o + V(9, 0), o + V(0, 13), o + V(-9, 0)), R=6, luz=a * .4, brilla=True); c.p(INK, E(*o, 2.4, 6.4), tono=0, linea=False)
    for l in (-1, 1):
        for j in (0, 1, 2): c.p(R, P((l * (30 + j * 9), -20 + y + j * 5), (l * (44 + j * 14), -44 + y + j * 14), (l * (40 + j * 8), -10 + y + j * 5)), R=5, luz=.12)
        for j in (0, 1):  # cuatro manos que flotan
            m = V(l * (80 + a * 12 - j * 12) + 2, -8 + y + j * 48 + 6 * onda(t, j * .3 + l * .2) - a * 22); c.p(R, E(*m, 9, 8), R=7, luz=.18)
            for q in range(4): d = rot((0, 1 if j else -1), (q - 1.5) * (.4 + .2 * a)); c.p(R, T([m + d * 6, m + d * 14, m + d * 20], 3.2, 1), R=3, luz=.2)
            c.p(A, E(*m, 3.4 + a * 2), tono=3, brilla=True, linea=False)
    e = V(3, -58 + y); r = 34; puas(c, r, R, 12, TAU * t / 12, 1.42 + a * .2, .2, y=0) if False else None
    for i in range(12): g_ = TAU * (i + t) / 12; c.p(A if i % 2 else R, P(pol(r * .9, g_ - .18, e), pol(r * (1.34 + .1 * onda(t, i * .2) + a * .25), g_, e), pol(r * .9, g_ + .18, e)), R=3, brilla=bool(i % 2))
    c.p(A, E(*e, r), R=9, brilla=True); c.p(INK, E(*(e + V(1.5, 1)), r - 4.4), linea=False, tono=0)
    for i in range(3): c.l(A, [pol(4 + j * 2.7, TAU * (i / 3 - t) + j * .36, e) for j in range(9)], 2, 1 + (i == 0), brilla=True)
    for x, l in ((-12, 1), (13, -1)): c.p(A, B(e + V(x - 9, -5 - 3 * l), e + V(x, -4), e + V(x + 9, -5 + 3 * l), e + V(x + l, 7)), tono=4, brilla=True, linea=False); c.p(INK, E(*(e + V(x + 1, 0)), 1.6, 4), tono=0, linea=False)
    anillo(c, s * 1.02, A, -.2, t, True, y=-30 + y, gros=3.4)


@jefe(330, 290)
def avatar_ruina(c, s, t, a):
    f = onda(t); K, D, C_, P_ = rampa('3c4256'), rampa('262a3a'), R5('5a0414 c01028 ff2a44 ff8a70 ffe4c0'), R5('2a1a20 6a4a30 b08a50 e0c080 fff0c0'); y = 6 - abs(f) * 2.4
    for l in (-1, 1): ala(c, D, rampa('5a1028'), l * 16 - 4, y - 34, 104, .45 + .4 * f * (1 - a) + .4 * a, l, 5)
    # capa hecha jirones
    p = [(-38, -36 + y), (34, -36 + y), (46, 40 + y)] + [(46 - i * 10, y + (92 if i % 2 else 70) + 5 * onda(t, i * .15)) for i in range(10)] + [(-50, 40 + y)]; c.p(rampa('7a1024'), B(*p, n=3), R=16, luz=-.15, tex=.1)
    for l, u in ((-1, f), (1, -f)):
        c.p(K, [C((l * 17, 36 + y), (l * 23 + 2, 58 + y), 15, 11), C((l * 23 + 2, 58 + y), (l * 22 + u * 7, 82 - max(0, u) * 7), 11, 9)], R=10); c.p(K, P((l * 23 - 9, 52 + y), (l * 23 + 3, 40 + y), (l * 23 + 14, 52 + y), (l * 23 + 2, 66 + y)), R=5, luz=.12); c.p(D, B((l * 22 - 13 + u * 7, 92 - max(0, u) * 7), (l * 22 - 8 + u * 7, 80 - max(0, u) * 7), (l * 22 + 9 + u * 7, 80 - max(0, u) * 7), (l * 22 + 20 + u * 7, 92 - max(0, u) * 7)), R=6, luz=.1)
    c.p(K, B((-44, -34 + y), (-18, -48 + y), (22, -48 + y), (48, -34 + y), (42, 6 + y), (28, 36 + y), (-24, 36 + y), (-38, 6 + y)), R=24)
    for i in range(3): c.l(K, curva((-34 + i * 5, 6 + y + i * 11), (2, 18 + y + i * 11), (38 - i * 5, 6 + y + i * 11)), 2.4, 0, dentro=K)
    o = V(3, -10 + y); c.p(D, P(*[pol(25 if i % 2 else 14, i * pi / 4, o) for i in range(8)]), R=6, luz=.1); c.p(C_, E(*o, 12 + f + a * 3), R=10, luz=.1 + a * .3, brilla=True); c.p(C_, E(*o, 5 + a * 3), tono=4, linea=False, brilla=True)
    for g_ in (.5, 1.2, 2, 2.7, 3.9, 5.4): c.l(C_, [pol(15, g_, o), pol(24, g_ + .12, o), pol(31, g_ - .08, o), pol(38, g_ + .06, o)], 2.2, 2, brilla=True, dentro=K)
    c.p(P_, B((-30, 28 + y), (3, 34 + y), (34, 28 + y), (32, 40 + y), (3, 56 + y), (-28, 40 + y)), R=6); c.p(HUESO, E(3, 40 + y, 8, 7), R=6); [c.p(INK, E(3 + q * 3.2, 40 + y, 2), tono=0, linea=False) for q in (-1, 1)]
    def brazo(l, m, co):
        c.p(K, [C((l * 46, -26 + y), co, 14, 10), C(co, m, 11, 9.6)], R=9); c.p(D, T([co + (m - co) * .3, co + (m - co) * .8], 12, 11), R=8, luz=.1); c.p(P_, T([co + (m - co) * .82, co + (m - co) * .9], 11.6, 11.6), R=4); c.p(D, E(*m, 11), R=8, luz=.15)
    m1 = V(-78 - a * 6, 26 + y + 3 * f - a * 26); brazo(-1, m1, V(-70, -2 + y))
    for j in range(4): d = rot((0, 1), (j - 1.5) * .4 + .15); c.p(D, T([m1 + d * 8, m1 + d * 21], 4, 1), R=3, luz=.2)
    fl = 12 + 3 * onda(t * 2) + a * 9; c.p(C_, B(m1 + V(-9, 4), m1 + V(-8, -fl * .7), m1 + V(3, -fl * 1.7), m1 + V(9, -fl * .6), m1 + V(9, 5), m1 + V(0, 10)), R=14, luz=.1, brilla=True)
    # espadón
    m2 = V(80 + a * 4, 24 + y - 2 * f - a * 50); an = .12 + a * .5; d = rot((0, -1), an); n = rot((1, 0), an)
    c.p(D, P(m2 + d * 14 - n * 11, m2 + d * 84 - n * 14, m2 + d * 112 + n * 2, m2 + d * 86 + n * 14, m2 + d * 14 + n * 11), R=8, luz=.12); c.p(C_, P(m2 + d * 16 - n * 3.6, m2 + d * 84 - n * 4, m2 + d * 98 + n, m2 + d * 84 + n * 4, m2 + d * 16 + n * 3.6), R=5, luz=.1 + a * .3, brilla=True)
    for j in range(4): q = m2 + d * (30 + j * 16); [c.p(D, P(q + n * l * 11, q + n * l * 19 + d * 5, q + n * l * 12 + d * 10), R=3, luz=.2) for l in (-1, 1)]
    c.p(P_, T([m2 - d * 18, m2 + d * 12], 3.6, 3.6), R=3); c.p(P_, T([m2 + d * 13 - n * 20 + d * 5, m2 + d * 12, m2 + d * 13 + n * 20 + d * 5], 4, 4), R=4); c.p(C_, E(*(m2 + d * 12), 5), R=4, luz=.2, brilla=True)
    brazo(1, m2, V(70, -4 + y - a * 22))
    for l in (-1, 1):
        c.p(K, B((l * 30, -44 + y), (l * 46, -60 + y), (l * 68, -46 + y), (l * 68, -24 + y), (l * 44, -20 + y)), R=11, luz=.08); c.l(P_, curva((l * 32, -26 + y), (l * 54, -16 + y), (l * 68, -26 + y)), 3, 3)
        for j in range(3): cuerno(c, (l * (42 + j * 10), -52 + y + j * 5), (l * (48 + j * 13), -64 + y + j * 5), (l * (46 + j * 16), -80 + y + j * 10), 4.4)
    h = -66 + y
    for l in (-1, 1): cuerno(c, (l * 17 + 3, h - 8), (l * 48 + 3, h - 12), (l * 36 + 6, h - 50), 8)
    c.p(K, B((-23, h - 8), (-10, h - 24), (4, h - 27), (18, h - 24), (30, h - 8), (28, h + 12), (14, h + 24), (3, h + 27), (-8, h + 24), (-21, h + 12)), R=15, luz=.05); c.p(HUESO, B((-15, h - 4), (4, h - 11), (23, h - 4), (21, h + 9), (12, h + 20), (4, h + 23), (-5, h + 20), (-14, h + 9)), R=11, tex=.12)
    for x, l in ((-6, 1), (14, -1)): c.p(INK, P((x - 8, h - 5 - l * 3), (x + 8, h - 5 + l * 3), (x + 5 * l, h + 7), (x - 5 * l, h + 6))); c.p(C_, E(x + 1, h + 1, 4 + a, 3 + a), tono=3 + (a > .5), brilla=True, linea=False)
    c.p(INK, P((2, h + 7), (7, h + 7), (4.6, h + 12)), tono=0); colmillos(c, 4, h + 13, 10, 6, 6 + a * 3); c.p(P_, P((-3, h - 14), (4, h - 30), (11, h - 14), (4, h - 8)), R=4, luz=.1); c.p(C_, E(4, h - 16, 3.4), R=3, luz=.3, brilla=True)


ATAQUE = (.45, 1, 1, .5)
def generar(id, SIZES):
    d = J_[id]; f1, f2 = [], []
    def uno(t, a):
        c = Lienzo(d['w'] + 120, d['h'] + 120); c.dith = .1; d['f'](c, SIZES[id], t, a); return c.contorno()
    f1 = [uno(i / 8, 0) for i in range(8)]; f2 = [uno(i / 8, a) for i, a in enumerate(ATAQUE)]
    w, h = recortar([f1, f2])
    return [f1, f2], dict(fw=w, fh=h, scale=round(h / (SIZES[id] * 2.4), 4), anims=dict(mover=dict(row=0, frames=8, fps=d['fps'], loop=True), ataque=dict(row=1, frames=4, fps=9, loop=False)))
