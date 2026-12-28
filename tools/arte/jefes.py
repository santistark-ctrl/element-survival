"""Los 9 jefes: animación de movimiento (8 cuadros) y de ataque (4). a = fuerza del ataque 0..1."""
from enemigos import *
from enemigos import generar as de_enemigos

J_ = {}
# carga: se repite mientras prepara el ataque; ataque: el golpe y la vuelta
FILAS_J = dict(mover=(8, 8), carga=(4, 9), ataque=(4, 9), golpe=(2, 10), muerte=(12, 10))
def jefe(w, h, fps=8, filas=None, dy=0):
    def deco(f): J_[f.__name__] = dict(f=f, w=w, h=h, fps=fps, filas=filas, dy=dy); return f
    return deco
ORO = R5('6a3408 b8740e f0b428 ffe07a fffbe0')
AZUL_O = rampa('34507e')


def corona(c, x, y, w, h, R=ORO, joya=ROJO, i=0):
    q = lambda a, b: V(x, y) + rot((a * w, b * h), i)
    c.p(R, P(q(-1, 0), q(-1.16, -.8), q(-.56, -.42), q(-.3, -1.1), q(0, -.5), q(.3, -1.1), q(.56, -.42), q(1.16, -.8), q(1, 0), q(0, .16)), R=4, luz=.1)
    for a, b in ((-1.16, -.8), (-.3, -1.1), (.3, -1.1), (1.16, -.8)): c.p(R, E(*q(a, b - .06), w * .09), tono=4)
    c.p(joya, E(*q(0, -.2), w * .13), R=3, luz=.2, brilla=True)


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
    if d['filas']: return de_enemigos(id, SIZES, J_)
    def uno(t, a):
        c = Lienzo(d['w'] + 120, d['h'] + 120); c.dith = .1; d['f'](c, SIZES[id], t, a); return c.contorno()
    f1 = [uno(i / 8, 0) for i in range(8)]; f2 = [uno(i / 8, a) for i, a in enumerate(ATAQUE)]
    w, h = recortar([f1, f2])
    return [f1, f2], dict(fw=w, fh=h, scale=round(h / (SIZES[id] * 2.4), 4), anims=dict(mover=dict(row=0, frames=8, fps=d['fps'], loop=True), ataque=dict(row=1, frames=4, fps=9, loop=False)))
