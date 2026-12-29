"""Volcán y Glaciar: salamandra, diablillo, magmoide, pingüino, esfera gemela, espíritu de hielo y yeti."""
from enemigos import *
from enemigos import destello
from enemigos_pradera import polvo, SOMB
from enemigos_tardios import rayito
from enemigos_cripta import prisma, facetas

TIERRA = R5('2a1a1c 4c3432 725248 987664 c4a088'); CARBON = R5('0e0c14 24202c 423c4a 665e6c 948c98'); NIEVE = R5('4a6a9a 9cc0e4 d8ecfa ffffff ffffff')
def hacia(A, B, k): return [mez(a, b, k) for a, b in zip(A, B)]  # de una paleta a otra
def llama(c, p, r, al, k, R=LAVA, brilla=True, inc=0):
    """Lengua de fuego que sale de p. r: medio ancho, al: alto, k: momento del vaivén."""
    if al < 1.2: return
    p = V(*p); x = lambda v: al * .22 * onda(k, v * .4) * v; g = lambda u, v: p + rot((u, v), inc)
    for e, to in ((1, 2), (.64, 3), (.34, 4)): c.p(R, B(g(-r * e, 0), g(-r * e * .95 + x(.3), -al * .36 * e), g(x(1) * e, -al * e), g(r * e * .75 + x(.4), -al * .42 * e), g(r * e, 0), g(0, r * .45 * e)), tono=to, linea=False, brilla=brilla)


# ─── Volcán ───
@enemigo(116, 76, filas=dict(FILAS, mover=(8, 14), muerte=(8, 14)))
def salamandra(c, s, t, m):  # lagartija de lava: cresta y cola prendidas fuego; al morir se apaga y queda hecha carbón
    P0 = 13; i = cuadro(t, m, dict(FILAS, muerte=(8, 14))); X = y = inc = 0; f = fue = 1; ab = .06; w = t; ojos = 'normal'; car = 0
    if m == 'mover': y = .7 * onda(t * 2); inc = .03 * onda(t, .1)
    elif m == 'ataque': X, y, inc, ab, fue = ((-5, 2, .16, .1, .7), (4, -3, -.18, 1, 1.5), (8, -1, -.06, 1.15, 1.7), (3, 1, .04, .3, 1))[i]; w = .25 * i; ojos = ('normal', 'furia', 'furia', 'normal')[i]
    elif m == 'golpe': X, y, inc, ab, fue = ((-5, -3, -.32, .7, .5), (-2, 0, -.1, .35, .8))[i]; w = .4 * i; ojos = 'cerrados'
    else: X, y, f, inc, car, fue = ((-3, -5, 1, -.34, 0, .6), (-1, -12, .35, -.24, 0, .4), (1, -7, -.55, .12, .15, .2), (1, 5.6, -1, .04, .35, 0), (1, 5, -1, -.03, .65, 0), (1, 5.4, -1, 0, .9, 0), (1, 5.4, -1, 0, 1, 0), (1, 5.4, -1, 0, 1, 0))[i]; ab = (.8, .6, .5, .5, .4, .35, .35, .35)[i]; w = .2 * min(i, 3); ojos = 'cruz' if i else 'grande'
    R, D, V_ = [hacia(A, CARBON, car) for A in (R5('3c0a10 a02414 ee4e26 ff9248 ffd898'), R5('2a0810 641818 a02c1c d05a34 f0a070'), R5('7a2c0c c87824 ffc058 ffe69c fffadc'))]
    q = lambda u, v: V(X, y) + rot((u, v * f), inc)
    def pata(hu, ph, atras):
        h = q(hu + 2 * atras, 4)
        if m == 'mover': u = (t + ph) % 1; k = (u - .5) * 2; p = V(X + hu + 2 * atras + (6.5 - 26 * u if u < .5 else -6.5 + 13 * k), P0 - (0 if u < .5 else 4.4 * sin(pi * k)))
        elif f > .8: a = {'ataque': ((-1, 0), (9 if hu > 0 else -7, -1 if hu > 0 else 0), (11 if hu > 0 else -8, 0), (3, 0)), 'golpe': ((5 if hu > 0 else 2, -4 if hu > 0 else 0), (2, 0))}.get(m, ((6 if hu > 0 else -3, -5),))[i if m != 'muerte' else 0]; p = V(X + hu + 2 * atras + a[0], P0 + a[1])
        else: p = q(hu * 1.2 + 2 * atras + (3 if hu > 0 else -3), 12 + (1.5 * onda(w, ph) if i < 5 else 0))
        ro, p = ik(h, p, 6.4, 6.4, (1 if hu < 0 else -1) * (1 if f > 0 else -1)); Q = D if atras else R; lz = -.12 if atras else .02
        c.p(Q, [C(h, ro, 3, 2.3), C(ro, p, 2.2, 1.7)], R=2.6, luz=lz); d = 1 if f > 0 else -1; [c.p(Q, C(p, p + V(3.4 - .8 * abs(j), d * (.2 + j * .9)), 1.3, .9), R=1.4, luz=lz) for j in (-1, 0, 1)]
    pata(-8, .06, True); pata(8, .56, True)
    co = [q(-9 - 3.7 * j, 3 - (.17 * j * j if f > 0 else -.04 * j * j) + 3.2 * onda(w, -j * .11) * j / 8 * (car < .5)) for j in range(8)]; c.p(R, T(co, 5.2, 1.3), R=4.4, luz=-.02); [c.p(D, E(*co[j], 1.7, 2.4), linea=False, tono=2, dentro=R) for j in (2, 4)]
    if fue: llama(c, co[-1] + V(-.5, 1.4), 4 * min(1.2, fue), 14 * fue, w * 2, inc=-.35)
    if fue:
        for j in range(5): llama(c, q(-9.4 + 4.6 * j, -2.4), 3.2, (8, 10.5, 11, 10, 7.6)[j] * fue * (1 + .16 * onda(w * 2, j * .27)), w * 2 + j * .21, inc=inc - .3)
    c.p(R, B(q(-14, 2), q(-9, -4), q(0, -5.4), q(9, -4.8), q(13, 1), q(10, 6), q(0, 8), q(-10, 6.6)), R=6, tex=.08); c.p(V_, B(q(-9, 5.4), q(0, 5.8), q(11, 3.6), q(8, 7.4), q(-6, 7.8)), R=3, linea=False, dentro=R)
    for u, v, r in ((-8, 0, 2), (-2.4, -1.4, 2.4), (4, -1, 2.1)): c.p(D, E(*q(u, v), r, r * .72), linea=False, tono=2, dentro=R); car < .5 and c.d(*q(u, v), LAVA[3], 1, 1, True)
    if .3 < car: [c.l(LAVA, [q(*p) for p in L], 1.1, 2 if car < .8 else 1, brilla=car < .8, dentro=R) for L in ([(-11, 2), (-6, 4), (-4, 1)], [(2, 5), (6, 2), (5, -2)])[:3 - (car > .95) * 1]]
    pata(-8, .56, False); pata(8, .06, False)
    for u, v in ((9, -4), (10.4, 1)): c.p(D, P(q(u, v - 1.6), q(u - 7, v - 5.4), q(u + 1, v + 2)), R=2)
    if ab > .25: c.p(R5('1a0408 5a1014 a82c18 f07028 ffc060'), P(q(13, -1), q(28, -1), q(26, 3 + 8 * ab), q(15, 4 + 3 * ab)), tono=1, linea=False); car < .4 and c.p(LAVA, E(*q(19, 2.4 + 3 * ab), 5, 1.8 * ab), tono=3, linea=False, brilla=True)
    c.p(R, B(q(11, .6), q(18, 2.4 + 3.4 * ab), q(27, 1.4 + 8.6 * ab), q(26, 4 + 8.6 * ab), q(17, 6 + 4.6 * ab), q(10, 5)), R=3, luz=-.12)
    c.p(R, B(q(8, -1), q(12, -8), q(20, -9.6), q(26, -6), q(30, -2), q(28, 1.4), q(18, 2), q(10, 4)), R=6.4, luz=.05); c.p(V_, B(q(20, .4), q(28.6, -.4), q(27.6, 1.6), q(19, 2.2)), R=2, linea=False, dentro=R, luz=-.1); c.d(*q(27.4, -3), D[0], 1, 1)
    e = q(18.4, -5.2)
    if ojos in ('cerrados', 'cruz'): cerrado(c, e, 1, 3.4, ojos == 'cruz')
    else: c.p(D, E(*e, 4.2, 4), R=3); c.p(AMBAR, E(*(e + V(.4, 0)), 3.1), tono=3, linea=False, brilla=True); c.p(INK, E(*(e + V(1.2, .2)), .8, 2.4), tono=0, linea=False, corte=.35); c.d(*(e + V(-.8, -2)), (255, 255, 255)); ojos != 'grande' and c.p(R, P(e + V(-5, -5), e + V(5, -3.6), e + V(4.4, -.6), e + V(-4, -2.8)), tono=2, linea=False, dentro=[AMBAR, INK, D, R])
    if m == 'ataque' and i in (1, 2):  # bocanada
        o = q(27, 5); [llama(c, o + V(1 + 4.4 * j, 1 - .3 * j), 3.4 - .3 * j, (10 + 2 * j) * (.7 + .3 * i), w + j * .3, inc=pi / 2 - .2 + .24 * j) for j in range(2)]; [c.d(*(o + V(12 + 4 * az(j, i), 7 * (az(j, i + 2) - .5))), LAVA[3], 1, 1, True) for j in range(4)]
    if m == 'golpe': gotas(c, LAVA, 5, 24, .4 + .35 * t, y - 2, .5, 3)
    if m == 'muerte' and i >= 3:
        for j in range(3): v = ((i - 3) * .2 + j / 3) % 1; c.p(SOMB, E(-10 + 11 * j + 2 * sin(5 * v + j), P0 - 12 - 17 * v, max(.8, 3.8 * (1 - .75 * v))), R=3, tex=.2)
        if i == 3: polvo(c, 16, P0 + 1, .3, 1); polvo(c, -16, P0 + 1, .3, -1)


@enemigo(132, 112, filas=dict(FILAS, mover=(8, 13), ataque=(4, 10), muerte=(9, 14)))
def diablillo(c, s, t, m):  # diablito cabezón de sonrisa enorme con su tridente; al morir se hace humo y queda el tridente clavado
    R = R5('3c0814 a01c22 ee4030 ff8a58 ffd0a0'); D = R5('26060e 5e1220 96202a c84a3c f08a68'); M = R5('2a0618 6a1030 a8243c dc5a4c ffa080'); H = R5('2a1a20 6a4a48 b08a74 e4c8a0 fff4dc'); W = R5('1c1018 4a3038 7a5450 a88070 d8b8a0'); G = R5('5a1a08 e06a10 ffc428 fff07a fffbd8'); P0 = 21
    i = cuadro(t, m, dict(FILAS, muerte=(9, 14))); X = y = inc = 0; a = 0; fo = 0; ma = V(14, 3); an = .2; ojos = 'normal'; ri = 1; len_ = False; w = t; lla = 0
    if m == 'mover': y = -2 + 2.6 * onda(t, .3); a = .25 + .75 * onda(t); inc = .05 + .03 * onda(t, .2); ma = V(14, 3 + 1.2 * onda(t, .55)); an = .2 + .06 * onda(t, .4)
    elif m == 'ataque': X, y, inc, a, fo, ma, an, ri, lla = ((-6, 1, -.2, .9, 0, V(3, 5), 1.15, .6, 0), (4, -1, .28, -.5, .3, V(17, 3), 1.56, 1.4, 1), (8, -1, .32, -.1, .5, V(20, 2), 1.62, 1.6, 1.4), (3, 0, .1, .4, 0, V(15, 3), .7, 1, 0))[i]; w = .25 * i; ojos = ('furia', 'furia', 'furia', 'normal')[i]
    elif m == 'golpe': X, y, inc, a, ma, an, ri = ((-5, -2, -.36, 1, V(16, -3), .95, .5), (-2, 0, -.12, .4, V(15, 1), .5, .7))[i]; w = .4 * i; ojos = 'cerrados'; len_ = True
    def tridente(p, an, lla=0, dentro=0):
        g = lambda u, v: p + rot((u, v), an); c.p(W, C(g(0, 17), g(0, -15), 1.4), R=1.5, luz=.08); c.p(AMBAR, C(g(0, -14), g(0, -17), 2.2), R=2)
        for L in ([(0, -16), (0, -28)], [(-1, -17), (-5.6, -19), (-6, -26)], [(1, -17), (5.6, -19), (6, -26)]): c.p(G, T([g(*v) for v in L], 1.7, .5), R=1.6, luz=.06)
        for u, v in ((0, -28), (-6, -26), (6, -26)): c.p(G, P(g(u - 2, v + 1), g(u, v - 4), g(u + 2, v + 1)), R=1.4, luz=.1)
        if lla: llama(c, g(0, -20), 5 * lla, 15 * lla, w * 3, inc=an); c.p(G, destello(*g(0, -30), 6 * lla, 1.8, 4, .3), tono=4, linea=False, brilla=True)
    if m == 'muerte':
        if i < 2: X, y, inc, a, ma, an, ri = ((-4, -4, -.4, 1, V(17, -6), 1.05, .5), (0, -1, .14, -.4, V(16, -4), .4, .4))[i]; ojos = ('grande', 'cruz')[i]; len_ = i == 1
        else:  # puf
            k = (i - 2) / 6; u = min(1, k * 2.4); p = V(lerp(15, 13, u), lerp(-10, P0 - 27, u * u) - 12 * sin(pi * u)); vi = .16 * sin(9 * k) * max(0, 1 - k) if u >= 1 else 0
            if i == 2: c.p(LAVA, destello(0, -2, 30, 13, 9, .2), tono=3, linea=False, brilla=True); c.p(LAVA, destello(0, -2, 20, 9, 9, .4), tono=4, linea=False, brilla=True)
            tridente(p, lerp(.4, pi, u) + vi)
            if u >= 1: c.p(TIERRA, B((3, P0 + 1), (8, P0 - 3), (13, P0 - 4), (19, P0 - 3), (24, P0 + 1), (13, P0 + 2)), R=3, luz=-.05)
            for j in range(9): e = TAU * j / 9 + .3; r = 8 + 19 * k; q_ = max(0, 8.6 * (1 - k * 1.02) * (.7 + .4 * az(j))); q_ > .9 and c.p(SOMB, E(cos(e) * r * 1.1, -4 + sin(e) * r * .8 - 7 * k, q_), R=5, tex=.2)
            z = 1 - k * .86; o = V(3 * sin(6 * k), -8 - 20 * k)  # la risa que se va con el humo
            if z > .2:
                c.p(SOMB, [E(*o, 11 * z, 9.4 * z), *T([o + V(-7, -5) * z, o + V(-12, -13) * z], 3 * z, .8), *T([o + V(7, -5) * z, o + V(12, -13) * z], 3 * z, .8)], R=8 * z, tex=.15); [ojo_malo(c, o + V(l * 4.2 + 1, -1.4) * z, l, 3.4 * z, LAVA, 'normal', 0, False) for l in (-1, 1)]; c.p(INK, B(o + V(-5, 3) * z, o + V(1, 4.4) * z, o + V(7, 2.6) * z, o + V(1, 7.4) * z), tono=0, linea=False)
            return
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    ala2(c, D, M, *q(-6, -1), -1, a, fo, .74); ala2(c, D, M, *q(5, -2), 1, a, fo, .62)
    ta = suave([q(-3, 11), q(-11, 16), q(-18, 13 + 2 * onda(w, .1)), q(-21, 5 + 3 * onda(w)), q(-17, 0 + 3 * onda(w))]); c.p(R, T(ta, 2.2, 1.1), R=2, luz=-.06); z = ta[-1]; c.p(D, P(z + V(-4, 1), z + V(1.4, -7), z + V(4.4, 1.6), z + V(.6, .2)), R=2.4, luz=.05)
    for l, u in ((-1, 1), (1, -1)): p = q(l * 4.4 + 1.6 * u * onda(w), 18 + 1.2 * onda(w, .2 * l)); c.p(R, [C(q(l * 3.6, 10), p, 3, 2)], R=2.6, luz=-.1 if l < 0 else 0); c.p(W, B(p + V(-2.6, -1), p + V(2, -1), p + V(4, 2.4), p + V(-2.6, 2.4)), R=2)
    if m != 'ataque': o = q(-9, 7) + V(0, onda(w)); c.p(R, T(curva(q(-6, 3), q(-12, 3), o), 2.4, 1.9), R=2.2, luz=-.1); c.p(R, E(*o, 2.5), R=2.2, luz=-.06)
    c.p(R, B(q(-6, 1), q(0, -1), q(6, 1), q(7, 8), q(3, 13), q(-3, 13), q(-7, 8)), R=5); c.p(M, B(q(-2, 5), q(3, 4), q(6, 7), q(3, 12), q(-2, 11)), R=3, linea=False, dentro=R, luz=.12); c.l(D, [q(-1, 7.6), q(5, 7.4)], 1, 2, dentro=[R, M])
    # cabeza
    for l in (-1, 1): c.p(R, B(q(l * 8 + 1, -9), q(l * 19 + 1, -14), q(l * 17 + 1, -8), q(l * 8 + 1, -3)), R=3, luz=.03 * l); c.p(D, P(q(l * 10 + 1, -7.6), q(l * 16.4 + 1, -11.4), q(l * 10 + 1, -5)), tono=1, linea=False)
    for l in (-1, 1): c.p(H, T(suave([q(l * 6 + 1, -14), q(l * 11 + 1, -18), q(l * 11.6 + 1, -24), q(l * 7.6 + 1, -28)]), 3.1, .6), R=2.8, luz=.04 * l); [c.l(H, [q(l * u + 1 - 2, v), q(l * u + 1 + 2, v - .6)], 1, 1, dentro=H) for u, v in ((9.6, -17.4), (11.4, -21))]
    c.p(R, B(q(-9.6, -9), q(-6, -15.6), q(1, -17.4), q(8, -15.6), q(11.6, -9), q(10, -1), q(3, 3.6), q(-5, 1.6)), R=9, luz=.05); c.p(D, B(q(-3, -16.6), q(1, -19.6), q(6, -16.6), q(1.6, -12.4)), R=2.6, luz=.05)
    for l, u in ((-1, -2.8), (1, 6.4)): e = q(u, -8.6); ojos == 'grande' and (c.p(BLANCO, E(*e, 3.6, 4), R=3, luz=.2), c.p(INK, E(*(e + V(.6, .4)), 1.1), tono=0, linea=False)) or ojo_malo(c, e, l, 4.6, G, ojos, inc)
    if len_: c.p(INK, B(q(-2, -2.4), q(3, -3), q(8, -2.4), q(5, 1.6), q(0, 1.4)), tono=0, linea=False); c.p(R5('5a1030 9a2440 d84a60 ff8a90 ffc0c0'), T([q(3, -.6), q(6, 3), q(10, 3.4)], 1.9, 1.4), R=1.8)
    else: z = ri; c.p(INK, B(q(-7, -4), q(-2, -2), q(4, -1.8), q(10.4, -4.6), q(8.6, .4 * z), q(4, 1.6 + 1.6 * z), q(-1.4, 1 + 1.4 * z), q(-5.4, -1)), tono=0, linea=False); [c.p(DIENTE, P(q(-5 + 2.5 * j, -2.5 + (.8 if 0 < j < 5 else .1)), q(-3 + 2.5 * j, -2.5 + (.8 if 0 < j < 4 else -.2)), q(-4 + 2.5 * j, .4 + .5 * z)), tono=3, linea=False) for j in range(6)]
    c.p(D, P(q(.4, 2.4), q(5, 2.2), q(3.4, 7)), R=2)
    pm = V(X, y) + ma; tridente(pm, an + (inc if m != 'ataque' else 0), lla); c.p(R, T(curva(q(6, 3), q(12, 8), pm), 2.5, 2), R=2.3, luz=.03); c.p(R, E(*pm, 2.8), R=2.4, luz=.08)
    if m == 'ataque' and i in (1, 2): [c.l(LAVA, [q(-14 - 3 * j, -6 + 7 * j), q(-25 - 5 * j, -5 + 7 * j)], 1.5, 3, brilla=True) for j in range(3)]
    if m == 'golpe': gotas(c, LAVA, 5, 27, .7 + .2 * t, y - 6, .3, 1)


@enemigo(128, 128, filas=dict(FILAS, mover=(8, 8), muerte=(9, 13)))
def magmoide(c, s, t, m):  # volcán con patas: cráter lleno, lava que chorrea, dos puños de roca; escupe por el cráter y se enfría al morir
    R = R5('160e1a 3e2c40 6a5266 9a7e8c d0b4b0'); I = LAVA; P0 = 23
    i = cuadro(t, m, dict(FILAS, mover=(8, 8), muerte=(9, 13))); w_ = h_ = 1; inc = X = 0; z = [V(-27, P0 - 5), V(27, P0 - 5)]; ab = .3; cr = .5; fu = 0; w = t; ojos = 'normal'; roca = .1
    def pedazo(p, r, k, a=0., br=1): piedra(c, p[0], p[1], r * 1.1, r, R, k, a, grieta=False); br and r > 3.4 and c.l(I, [p + rot((-r * .5, -r * .1), a), p + rot((0, r * .3), a), p + rot((r * .5, -r * .2), a)], 1.3, br, brilla=br > 1, dentro=R)
    if m == 'muerte' and i >= 2:  # vuela la tapa, la lava se derrama y se enfría
        k = (i - 2) / 6; fr = max(0, min(1, k * 1.5 - .3)); Q = hacia(I, R5('0e0810 2a141c 4a2024 7a3024 a84830'), fr); a_ = (.9, 1.2, 1.32, 1.36, 1.36, 1.36, 1.36)[i - 2]
        c.p(Q, B((-28 * a_, P0), (-16 * a_, P0 - 5), (0, P0 - 6), (17 * a_, P0 - 5), (29 * a_, P0), (15 * a_, P0 + 4), (-14 * a_, P0 + 4)), R=5, brilla=fr < .7, luz=.05); [c.p(R, E(u * a_, P0 + v, 3.4, 1.4), tono=1, linea=False, dentro=Q) for u, v in ((-17, .4), (6, 2), (18, -.4)) if fr > .2]
        if i < 5: r = (34, 27, 17)[i - 2]; c.p(I, destello(0, -6, r, r * .46, 9, .3 * i), tono=3, linea=False, brilla=True); c.p(I, destello(0, -6, r * .66, r * .32, 9, .3 * i + .3), tono=4, linea=False, brilla=True)
        c.p(R, B((-19, P0 + 1), (-17, P0 - 9), (-10, P0 - 15 + 4 * k), (-5, P0 - 11), (1, P0 - 14 + 3 * k), (7, P0 - 9), (12, P0 - 13 + 3 * k), (18, P0 - 7), (20, P0 + 1), (0, P0 + 3)), R=7, tex=.2); [c.l(I if fr < .8 else Q, [(u, P0 - 10), (u + 3, P0 - 5), (u + 1, P0)], 1.6, 3 if fr < .3 else 2, brilla=fr < .8, dentro=R) for u in (-12, 0, 10)]
        for j in range(8): v = min(1, k * (1.25 + .3 * az(j))); xf = (j - 3.5) * 11.5; pedazo(V(xf * (.4 + .6 * v) + 5 * (az(j, 6) - .5), lerp(-2 - 22 * az(j, 7), P0 - 2 - (9 if j in (3, 4) else 3) * az(j, 1), v * v) - (12 + 24 * az(j, 2)) * sin(pi * v)), 2.8 + 4.4 * az(j, 3), j, 5 * v * (az(j, 4) - .5), 2 if v < .8 else 0)
        for j in range(4): v = (k + j / 4) % 1; k > .2 and c.p(SOMB, E(-10 + 8 * j + 3 * sin(5 * v + j), P0 - 16 - 24 * v, max(.8, 5 * (1 - .8 * v))), R=4, tex=.2)
        return
    if m == 'mover':
        w_, h_ = 1 + .05 * onda(t * 2), 1 - .05 * onda(t * 2); inc = .07 * onda(t); cr = .5 + .2 * onda(t * 2, .2); roca = .12
        for j, l in ((0, -1), (1, 1)): u = (t + .5 * j) % 1; k = (u - .5) * 2; z[j] = V(l * 26 + (6 - 24 * u if u < .5 else -6 + 12 * k), P0 - 5 - (0 if u < .5 else 8 * sin(pi * k)))
    elif m == 'ataque': w_, h_, inc, X, ab, cr, fu, z = ((1.14, .84, -.06, -2, .1, .2, 0, [V(-29, P0 - 5), V(29, P0 - 5)]), (.93, 1.14, .1, 1, 1.1, 1.2, 1, [V(-30, P0 - 20), V(30, P0 - 24)]), (1.02, 1.03, .16, 4, 1.3, 1, 2, [V(-29, P0 - 14), V(33, P0 - 15)]), (1.06, .94, .02, 1, .5, .6, 0, [V(-28, P0 - 5), V(28, P0 - 5)]))[i]; w = .3 * i; ojos = ('normal', 'furia', 'furia', 'normal')[i]
    elif m == 'golpe': w_, h_, inc, X, ab, cr, z = ((.92, 1.04, -.24, -5, .8, 1, [V(-34, P0 - 12), V(21, P0 - 14)]), (1.06, .95, -.08, -2, .5, .7, [V(-30, P0 - 6), V(26, P0 - 6)]))[i]; w = .4 * i; ojos = 'cerrados'
    else: w_, h_, inc, X, ab, cr, z = ((.94, 1.02, -.14, -3, .9, .9, [V(-31, P0 - 14), V(27, P0 - 16)]), (1.16, 1.12, .05, 0, .8, 1.5, [V(-33, P0 - 4), V(33, P0 - 4)]))[i]; ojos = ('grande', 'cruz')[i]; w = .3 * i
    W, H = 25 * w_, 43 * h_; q = lambda u, v: V(X, P0) + rot((u * W, v * H), inc * (.3 + abs(v)) * .8)
    bri = m == 'muerte' and i == 1
    for u, r in ((-.78, 6), (-.2, 7), (.42, 6.6), (.92, 5)): p = q(u, 0); c.p(I, E(p[0], P0 - .4, r * (1.2 + .12 * onda(w * 2, u)), 3.4), R=3, brilla=True)
    piedra(c, *z[0], 8.4, 7, R, 3, .2 * inc, luz=-.12)
    if cr > .1:  # humo y borboteo detrás del borde
        for j in range(3): v = (w * (1 if m == 'mover' else .9) + j / 3) % 1; o = q(-.06 + .12 * j - .1, -1.04) + V(4 * sin(5 * v + j * 2), -5 - 15 * v); c.p(SOMB, E(*o, max(.8, 4 * (1 - .7 * v))), R=3, tex=.2)
    if fu == 1: llama(c, q(0, -.98), 7.4, 25, .1); [c.p(I, E(*(q(0, -1.2) + V((j - 2) * 7, -13 - 4 * (j % 2))), 2.2), tono=4, brilla=True) for j in (0, 4)]
    if fu == 2: llama(c, q(.05, -.98), 6, 13, .4); [c.p(I, [C(q(.2, -1.1) + V(9 + 9 * j, -13 + 5 * j * j), q(.2, -1.1) + V(5 + 8 * j, -13 + 3 * j * j), 2.8 - .3 * j, 1)], tono=3, brilla=True) for j in range(2)]
    c.p(I, E(*q(0, -.97), .42 * W, 4.4, inc * .8), R=4, tono=3, brilla=True)
    c.p(R, B(q(-1.04, .02), q(-1, -.2), q(-.8, -.52), q(-.62, -.8), q(-.5, -1.0), q(-.34, -.94), q(0, -.9), q(.34, -.94), q(.5, -1.0), q(.62, -.8), q(.82, -.52), q(1.02, -.2), q(1.04, .02), q(.5, .05), q(0, .03), q(-.5, .05)), R=13, tex=.24, luz=.03)
    # placas talladas
    for L, to in (([(-.86, -.36), (-.58, -.74), (-.36, -.6), (-.5, -.3)], 3), ([(.5, -.86), (.72, -.56), (.5, -.5), (.34, -.72)], 4), ([(-.94, -.08), (-.6, -.2), (-.42, -.02), (-.8, 0)], 1), ([(.62, -.3), (.92, -.3), (.96, -.04), (.66, -.04)], 1)): c.p(R, P(*[q(*v) for v in L]), tono=to, linea=False, dentro=R)
    for u, L_, g_ in ((-.3, .34 + .1 * cr, 3.4), (.04, .16 + .12 * cr, 2.6), (.33, .42 + .12 * cr, 3.2)): c.p(I, [*T([q(u, -.94), q(u * 1.2, -.94 + L_ * .5), q(u * 1.34, -.94 + L_ * (1 + .08 * onda(w, u)))], g_ * .8, g_ * .55), E(*q(u * 1.34, -.94 + L_ * (1 + .08 * onda(w, u))), g_ * .72, g_ * .9)], R=3, dentro=R, linea=False, brilla=True, luz=.1)
    for L in ([(-.98, -.16), (-.7, -.26), (-.62, -.08), (-.4, -.04)], [(.98, -.2), (.78, -.14), (.7, -.02)], [(-.62, -.8), (-.7, -.6), (-.56, -.44)]): c.l(I, [q(*v) for v in L], 1.7 + 1.2 * bri, 3 if cr > .8 else 2, brilla=True, dentro=R)
    if bri: [c.l(I, [q(*v) for v in L], 2.4, 4, brilla=True, dentro=R) for L in ([(-.2, -.9), (-.3, -.5), (-.1, -.2), (-.2, 0)], [(.5, -.9), (.6, -.4), (.4, -.1)])]
    # cara: cuencas hundidas bajo una ceja de roca
    for l, u in ((-1, -.14), (1, .44)):
        e = q(u, -.52)
        if ojos in ('cerrados', 'cruz'): c.p(INK, E(*e, 6.4, 5.4), tono=0, linea=False); cerrado(c, e + V(.4, .4), l, 4.4, ojos == 'cruz', 0, AMBAR, 4)
        else: r = 1.2 if ojos == 'grande' else 1; c.p(INK, E(*e, 6 * r, 5.2 * r), tono=0, linea=False); c.p(AMBAR, E(*(e + V(.8, .4)), 3.6 * r, 3.2 * r), tono=3, linea=False, brilla=True); c.p(I, E(*(e + V(1.4, .6)), 1.3, 1.6), tono=1, linea=False)
    if ojos in ('normal', 'furia', 'cerrados'): b_ = .02 if ojos == 'furia' else 0; c.p(R, P(q(-.42, -.66), q(.12, -.55 + b_), q(.18, -.55 + b_), q(.74, -.7), q(.66, -.8), q(.2, -.68), q(.08, -.68), q(-.36, -.78)), R=3, tex=.1, luz=.12)
    z_ = .05 + .13 * ab; L = [(-.22, -.3), (-.06, -.27), (.1, -.31), (.26, -.27), (.42, -.31), (.6, -.27), (.52, -.24 + z_), (.36, -.21 + z_), (.2, -.23 + z_), (.02, -.2 + z_), (-.14, -.23 + z_)]
    c.p(INK, P(*[q(*v) for v in L]), tono=0, linea=False); c.p(I, P(*[q(u * .84 + .03, -.27 + (v + .27) * .66 + .012) for u, v in L]), tono=3, linea=False, brilla=True)
    for u in (-.02, .34): c.p(R, P(q(u - .07, -.3), q(u + .07, -.3), q(u, -.22)), tono=3, linea=False)
    piedra(c, *z[1], 9, 7.6, R, 6, -.2 * inc, luz=.04); [c.l(I, [z[l] + V(-4, 0), z[l] + V(0, 2.4), z[l] + V(3, -1)], 1.4, 2, brilla=True, dentro=R) for l in (0, 1)]
    if m == 'golpe': gotas(c, I, 5, 30, .4 + .35 * t, P0 - 40, .5, 2); [pedazo(V(-20 + 13 * j, P0 - 46 - 6 * az(j) + 5 * i), 3, j, j, 0) for j in range(3)]


# ─── Glaciar ───
@enemigo(92, 80, filas=dict(FILAS, mover=(8, 11), ataque=(4, 11), muerte=(8, 13)))
def pinguino(c, s, t, m):  # pingüino con corona de hielo y bufanda: se tira de panza para atacar y muere patas arriba
    R = R5('0c1834 1a3c70 2c72b8 66b0ea c8eaff'); B_ = R5('5a6a94 a8bcdc e4eefa ffffff ffffff'); N = R5('6a2408 c85a10 ffa028 ffd068 fff4b8'); S_ = R5('4a0818 a01c30 e84048 ff8878 ffd0b0'); P0 = 15
    i = cuadro(t, m, dict(FILAS, muerte=(8, 13))); X = y = inc = 0; al = [0, 0]; pi_ = [V(-4.4, 0), V(5, 0)]; ojos = 'normal'; pico = .1; w = t; co = None; nv = 0
    if m == 'mover':
        k = onda(t); inc = .15 * k; y = -1.4 * abs(onda(t, .25)); al = [.4 + .5 * k, .22 - .3 * k]
        for j in (0, 1): u = (t + .5 * j) % 1; q_ = (u - .5) * 2; pi_[j] = V((-4.4, 5)[j] + (3 - 12 * u if u < .5 else -3 + 6 * q_), 0 if u < .5 else -4 * sin(pi * q_))
    elif m == 'ataque': X, y, inc, al, pico, nv = ((-5, 2, -.24, [1, 1.1], .1, 0), (3, 4, 1.0, [1.5, 1.6], .8, .3), (9, 6.4, 1.42, [.3, .4], .9, 1), (3, 1, .3, [.8, .7], .2, 0))[i]; ojos = ('normal', 'furia', 'furia', 'normal')[i]; w = .3 * i
    elif m == 'golpe': X, y, inc, al, pico = ((-4, -2, -.4, [1.3, 1.5], .9), (-2, 0, -.12, [.8, .9], .4))[i]; ojos = 'cerrados'; w = .4 * i
    else:
        X, y, inc, al, pico = ((-3, -5, -.5, [1.3, 1.5], .9), (-3, -10, -1.0, [1.4, 1.5], .6), (-2, 1, -1.5, [1.2, 1.3], .5), (-2, 6.4, -1.66, [1.7, 1.6], .5), (-2, 5.6, -1.6, [1.3, 1.4], .4), (-2, 6.4, -1.62, [1.3, 1.4], .4), (-2, 6.4, -1.62, [1.3, 1.4], .4), (-2, 6.4, -1.62, [1.3, 1.4], .4))[i]; ojos = 'grande' if i == 0 else 'cruz'; w = .3 * min(i, 4); u = max(0, min(1, (i - 1) / 4)); co = (V(lerp(-2, -27, u), lerp(-26, P0 - 5, u * u) - 13 * sin(pi * u)), -2.9 * u) if i else None
    def corona(g): [prisma(c, HIELO, g(u, 1), g(u * 1.55, -h), 1.9, brilla=True) for u, h in ((-5.2, 5.4), (5.2, 5.4), (0, 8.6))]; c.p(HIELO, B(g(-7, -.6), g(0, .8), g(7, -.6), g(6.6, 1.6), g(0, 3), g(-6.6, 1.6)), R=2, luz=.05); c.p(ROJO, E(*g(.4, 1.8), 1.3), tono=3, linea=False)
    if m == 'ataque' and i in (1, 2):  # de panza, con la cabeza en alto
        g = lambda u, v: V(X, P0) + rot((u, v), (-.2, 0)[i - 1]) + V(0, (-7, 0)[i - 1]); n = onda(w * 2)
        for v in (-9, -5): c.p(N, B(g(-17, v - 1), g(-22, v - 3), g(-25, v), g(-22, v + 2), g(-17, v + 1)), R=2, luz=-.1 if v < -6 else .02)
        c.p(R, T([g(-1, -11), g(-9, -17 - 3 * i), g(-15, -19 - 3 * i)], 3, 1.2), R=2.6, luz=-.14)
        c.p(R, B(g(-19, -7), g(-12, -13), g(0, -15), g(10, -14), g(14, -7), g(10, -1), g(-4, 0), g(-15, -2)), R=8); c.p(B_, B(g(-15, -3), g(-2, -5), g(10, -8), g(13, -5), g(9, -.6), g(-4, .2)), R=5, linea=False, dentro=R)
        c.p(S_, B(g(4, -16), g(-6, -20 + n), g(-16, -20 + 2 * n), g(-16, -16 + 2 * n), g(-6, -15.4 + n), g(5, -12)), R=2.6, luz=-.04)
        c.p(R, B(g(6, -9), g(5, -17), g(10, -23), g(17, -23), g(21, -17), g(19, -10), g(12, -7)), R=8, luz=.04); c.p(B_, B(g(12, -9), g(12.4, -15), g(15, -19), g(18, -18), g(20.6, -16), g(19, -11)), R=4, linea=False, dentro=R)
        c.p(S_, B(g(5, -13), g(10, -9), g(16, -7), g(19, -9), g(17, -4.6), g(10, -5), g(4, -9)), R=2.6); [ojo_vivo(c, g(u, -17), l, 2.8, R, 'furia', (.5, .1)) for l, u in ((-1, 12.6), (1, 18.4))]
        c.p(N, P(g(16, -14.6), g(21, -15.6), g(28, -16), g(21, -12.4)), R=2.4, luz=.05); c.p(N, P(g(16.6, -12.8), g(21, -11.6), g(25.6, -9.4), g(20, -9.6)), R=2, luz=-.12)
        c.p(R, T([g(3, -8), g(-4, -5 - 2 * i), g(-11, -6 - 3 * i)], 3, 1.2), R=2.6, luz=.06); corona(lambda u, v: g(13, -23.4) + rot((u, v), -.1))
        c.p(NIEVE, B((X - 26, P0 + 1), (X - 12, P0 - 3 * nv), (X + 6, P0 - 2), (X + 17, P0 - 4 * nv), (X + 24, P0 + 1), (X, P0 + 2.4)), R=2); [c.p(NIEVE, E(X - 20 - 5 * j + 3 * az(j), P0 - 3 - (4 + 9 * az(j, 1)) * nv, 2.8 - .4 * j), R=2) for j in range(4)]
        return
    q = lambda u, v: V(X, P0 - 1) + rot((u, v - P0 + 1), inc) + V(0, y) if inc < .8 and inc > -.8 else V(X, y) + rot((u, v), inc)
    if m == 'muerte' and i >= 3: k = (i - 3) / 4; c.p(NIEVE, B((-26, P0 + 1), (-18, P0 - 3), (-4, P0 - 4), (12, P0 - 3), (22, P0 + 1), (0, P0 + 3)), R=3, luz=-.05)
    tum = abs(inc) > .8
    for j in (0, 1):  # patas
        p = q(pi_[j][0], P0 - 2 + (2.4 if tum else 0)) if tum or m != 'mover' else V(X + pi_[j][0], P0 - 1 + pi_[j][1]); d = rot((4.4, .6), inc if tum else 0) if not (m == 'muerte' and i >= 2) else rot((4.4, -.4), inc + .3 * onda(w, j * .5)); n_ = V(-d[1], d[0]) / 4.4
        c.p(N, P(p - d * .5 + n_ * 1.6, p - d * .5 - n_ * 1.2, p + d * .7 - n_ * 2.4, p + d * 1.05 - n_ * .6, p + d * .9 + n_ * .8, p + d * 1.05 + n_ * 2, p + d * .4 + n_ * 2.6), R=2, luz=-.1 if j == 0 else .04)
    def aleta(u, l, lz): a = q(u, -1); d = rot((-l * 3 if l < 0 else 3, 11), inc + (-l) * u_al(l)); nn = V(-d[1], d[0]) / np.hypot(*d); c.p(R, B(a + nn * 2.6 - d * .1, a - nn * 2.6 - d * .1, a + d * .6 - nn * 2.4, a + d, a + d * .6 + nn * 2.4), R=3, luz=lz)
    u_al = lambda l: al[0 if l < 0 else 1] * 1.25
    if not (m == 'muerte' and i >= 2): aleta(-9, -1, -.16)
    c.p(R, B(q(-10, 5), q(-9.6, -5), q(-6, -13), q(2, -17), q(9, -13), q(11, -3), q(10.6, 7), q(4, 14), q(-6, 13)), R=9)
    c.p(B_, B(q(0, 13), q(-3.6, 6), q(-2.4, -1), q(-2.6, -8), q(1.4, -12.6), q(5, -10.4), q(9, -12), q(11, -6), q(10.6, 5), q(6, 12.6)), R=6, linea=False, dentro=R)
    for l, u in ((-1, 1), (1, 7.8)): ojo_vivo(c, q(u, -8), l, 2.9, R, ojos, (.4, .15))
    c.p(N, P(q(2.4, -5.4), q(8, -6), q(13.6, -3.4 - pico), q(8, -2.6), q(3, -3.2)), R=2.4, luz=.05); c.p(N, P(q(3.4, -3), q(8, -2.4), q(11.6, -1.8 + 3.6 * pico), q(6, -.6 + 2 * pico)), R=2, luz=-.12)
    c.p(S_, B(q(-9.6, -2), q(-2, .4), q(6, .2), q(11, -1.6), q(11, 2), q(4, 4), q(-4, 4), q(-10, 1.6)), R=2.6); [c.l(S_, [q(u, .2), q(u - .8, 3.6)], 1.4, 4, dentro=S_) for u in (-5, 0, 5)]; n = onda(w * 2)
    a = q(-8.6, .6); ia = inc * .4 if abs(inc) < .9 else -.05; a = V(a[0], min(a[1], P0 - 4)); c.p(S_, B(a, a + rot((-6, -2 + n), ia), a + rot((-13, 1 + 2 * n), ia), a + rot((-12, 4 + 2 * n), ia), a + rot((-6, 3 + n), ia), a + rot((0, 3), ia)), R=2.6, luz=-.04)
    aleta(8, 1, .04)
    if co: corona(lambda u, v: co[0] + rot((u, v), co[1]))
    else: corona(lambda u, v: q(1.8 + u, -15.4 + v))
    if m == 'golpe': gotas(c, NIEVE, 5, 22, .4 + .35 * t, y - 4, .5, 1)
    if m == 'muerte' and i in (3, 4): [polvo(c, X + l * 13, P0 + 1, .2 + .4 * (i - 3), l, NIEVE) for l in (-1, 1)]


@enemigo(120, 100, filas=dict(FILAS, mover=(8, 10), ataque=(4, 10), muerte=(8, 14)))
def esfera_gemela(c, s, t, m):  # dos espíritus con forma de coma, uno frío y uno tibio, que giran atados por un hilo de energía
    A = (R5('06283c 0c6c8c 1cb4cc 7ceaf0 e6ffff'), R5('3c0a2c 9c1c5c f05090 ff9cc0 ffe6f0')); Z = R5('3a2a7a 7a5ae0 b49cff e4d8ff ffffff')
    i = cuadro(t, m, dict(FILAS, mover=(8, 10), muerte=(8, 14))); X = y = 0; g0 = .2; r = 14; ap = .52; ojos = 'normal'; hilo = 1; e = 1; w = t; cha = 0; ab = 0
    if m == 'mover': g0 = TAU * t + .2; y = 1.4 * onda(t * 2)
    elif m == 'ataque': X, r, g0, e, cha, ab = ((-4, 21, -.3, .94, 0, 0), (4, 8.6, 2.5, 1.1, 1, 1), (9, 8.6, 5.2, 1.1, 2, 1), (3, 13, 6.9, 1, 0, 0))[i]; ojos = ('normal', 'furia', 'furia', 'normal')[i]; w = .3 * i
    elif m == 'golpe': X, r, g0, e = ((-5, 20, .5, .92), (-2, 17, .3, 1))[i]; ojos = 'cerrados'; w = .4 * i; hilo = .5
    elif i < 3: X, r, g0, hilo = ((-2, 21, .5, .5), (0, 25, .3, .25), (0, 27, .2, 0))[i]; ojos = ('grande', 'grande', 'cruz')[i]; w = .3 * i
    def nota(k, o, g_, esc=1., oj=ojos):
        R = A[k]; d = V(-sin(g_), cos(g_)) if m != 'muerte' and m != 'golpe' else V((-1, 1)[k] * .9, -.2)
        co = [o - d * (6 + 3.4 * j) * esc + V(cos(g_), sin(g_)) * (.42 * j * j) * -esc * .5 + V(0, 1.2 * onda(w * 2, j * .15)) for j in range(6)]; c.p(R, T(co, 8.6 * esc, .8), R=6, luz=-.06, brilla=False); c.l(R, [p + V(0, -1) for p in co[1:5]], 1.6 * esc, 3, dentro=R)
        c.p(R, E(*o, 11.4 * esc), R=11 * esc, luz=.04); c.p(R, B(o + V(-8, -4) * esc, o + V(-5, -8.4) * esc, o + V(0, -9.6) * esc, o + V(-4, -6) * esc), tono=4, linea=False, dentro=R)
        c.p(A[1 - k], E(*(o + V(-6.4, 3.4) * esc), 2.6 * esc), R=2.4, linea=False, dentro=R)  # la gota del otro color, como en un yin y yang
        for l, u in ((-1, -1), (1, 6)): ojo_vivo(c, o + V(u, -1.4) * esc, l, 3.1 * esc, R, oj, (.4, .15))
        b = o + V(2.6, 5) * esc
        if ab or oj in ('grande', 'cruz'): c.p(INK, E(*b, 3 * esc, 2.6 * esc), tono=0, linea=False); c.p(R, E(b[0], b[1] + 1, 1.7, 1), tono=1, linea=False)
        elif k == 0: c.l(INK, [b + V(-2.4, -.4), b + V(0, .9), b + V(2.6, -.8)], 1.3)
        else: c.p(INK, B(b + V(-2.8, -1), b + V(0, -.2), b + V(3, -1.4), b + V(.4, 2)), tono=0, linea=False); c.p(DIENTE, P(b + V(-1.4, -.8), b + V(.2, -.6), b + V(-.6, 1)), tono=3, linea=False)
    if m == 'muerte' and i >= 3:  # se corta el hilo y revientan una después de la otra
        for k in (0, 1):
            o = V((-27, 27)[k], (-3, 5)[k]); j = i - 3 - k
            if j < 0: nota(k, o, .2, 1.14, 'grande'); continue
            u = j / 4; R = A[k]
            if j < 2: c.p(R, destello(*o, 19 - 5 * j, 7, 8, .3 * j), tono=4 - j, linea=False, brilla=True)
            ra = 9 + 15 * u; c.p(R, [E(*o, ra, ra * .94), ('-', E(*o, max(.1, ra - 3 * (1 - u) - .6), max(.1, ra * .94 - 3 * (1 - u) - .6)))], tono=3, linea=False, brilla=True)
            for n in range(7): a = TAU * n / 7 + .4 * k; p = o + pol(ra * (.7 + .5 * az(n, k)), a) + V(0, 9 * u * u); q_ = 2.6 * (1 - u * .9) * (.6 + .6 * az(n, k + 3)); q_ > .8 and c.p(R, E(*p, q_), R=2.4, brilla=n % 2 == 0)
        return
    o = [V(X + cos(g0 + k * pi) * r, y + sin(g0 + k * pi) * r * ap) for k in (0, 1)]; me = (o[0] + o[1]) / 2; orden = sorted((0, 1), key=lambda k: o[k][1])
    if cha == 2: [c.l(A[j % 2], [me + V(-16 - 5 * j, -10 + 7 * j), me + V(-30 - 4 * j, -9 + 7 * j)], 1.7, 3, brilla=True) for j in range(4)]
    nota(orden[0], o[orden[0]], g0 + orden[0] * pi, e)
    di = o[1] - o[0]; L_ = max(1e-6, np.hypot(*di)); di = di / L_ * 10.4 * e
    if hilo > .4: L_ > 24 and rayito(c, Z, o[0] + di, o[1] - di, 4 if hilo < 1 else 2.4, int(w * 8), 1.8 * hilo, 5); c.p(Z, destello(*me, 6.4 * hilo, 2.4, 4, .8 + w), tono=4, linea=False, brilla=True)
    elif hilo: [rayito(c, Z, o[k] + di * (1, -1)[k], o[k] + (me - o[k]) * .84, 3.4, i + k, 1.2, 4) for k in (0, 1)]
    elif m == 'muerte': c.p(Z, destello(*me, 15, 4.4, 8, .2), tono=4, linea=False, brilla=True); c.p(Z, destello(*me, 9, 4, 6, .5), tono=3, linea=False, brilla=True)
    nota(orden[1], o[orden[1]], g0 + orden[1] * pi, e)
    if cha: p = me + V(14 + 4 * cha, 0); c.p(Z, destello(*p, 11 + 3 * cha, 3.6, 8, .2 * cha), tono=4, linea=False, brilla=True); [c.p(A[j % 2], E(*(p + pol(12 + 4 * az(j), -1.3 + .65 * j)), 1.6), tono=3, linea=False, brilla=True) for j in range(5)]
    if m == 'golpe': [c.p(Z, destello(*(me + pol(9 + 6 * t, TAU * j / 5 + .5)), 2.6, .8, 4), tono=4, linea=False, brilla=True) for j in range(5)]


@enemigo(112, 112, filas=dict(FILAS, mover=(8, 9), ataque=(4, 9), muerte=(9, 14)))
def espiritu_hielo(c, s, t, m):  # ánima de la ventisca: máscara de cristal, melena de carámbanos y túnica de escarcha; junta una lanza de hielo y la tira
    R = R5('0a2450 2a64a4 64b0e0 b8e8fa f4ffff'); D = R5('081a40 1c4884 3c84c4 7cc4ec d0f4ff'); G = R5('3a1a8a 8a5af0 d0b0ff f4e8ff ffffff'); P0 = 26
    i = cuadro(t, m, dict(FILAS, mover=(8, 9), muerte=(9, 14))); X = y = inc = 0; w = t; ojos = 'normal'; ma = [V(-15, 6), V(16, 5)]; lan = 0; me_ = 1; fr = 0
    if m == 'mover': y = 2 * onda(t); inc = .05 * onda(t, .2); ma = [V(-15 - 1.6 * onda(t), 6 + 2.4 * onda(t, .3)), V(16 + 1.6 * onda(t), 5 + 2.4 * onda(t, .75))]
    elif m == 'ataque': X, y, inc, ma, lan, me_ = ((-4, 0, -.16, [V(-12, 3), V(17, -13)], .9, .9), (2, -2, .08, [V(-18, 2), V(21, 3)], 1.2, 1.2), (6, -1, .22, [V(-19, 6), V(25, 0)], 0, 1.3), (2, 0, .05, [V(-15, 6), V(18, 4)], 0, 1))[i]; w = .3 * i; ojos = ('normal', 'furia', 'furia', 'normal')[i]
    elif m == 'golpe': X, y, inc, ma, me_ = ((-5, -1, -.26, [V(-19, -6), V(14, -11)], .8), (-2, 0, -.09, [V(-17, 1), V(16, -2)], .92))[i]; w = .4 * i; ojos = 'cerrados'
    if m == 'muerte':
        if i < 3: X, inc, ma, me_, fr = ((-3, -.2, [V(-19, -8), V(15, -12)], 1.1, .2), (0, 0, [V(-18, -10), V(18, -11)], 1.15, .6), (0, 0, [V(-18, -10), V(18, -11)], 1.15, 1))[i]; ojos = ('grande', 'grande', 'cruz')[i]
        else:  # queda congelada y se hace añicos
            k = (i - 3) / 5
            if i < 6: c.p(R, destello(0, -4, 34 - 9 * (i - 3), 11 - 2 * (i - 3), 8, .25 * i), tono=4, linea=False, brilla=True)
            for j in range(12):
                v = max(0, min(1, k * 1.5 - .3 * az(j, 8))); a = -pi / 2 + (j - 5.5) * .5; r0 = 6 + 14 * az(j, 1); p = V(lerp(cos(a) * r0, (j - 5.5) * 6.4, 1 - (1 - v) ** 2), lerp(-6 + sin(a) * r0, P0 - 1, v * v) - (4 + 24 * az(j, 3)) * sin(pi * v)); e = lerp(a, -pi / 2 + (az(j, 4) - .5) * 2, v) + (1 - v) * 5 * (az(j, 6) - .5); d = V(cos(e), sin(e)) * (3.4 + 5 * az(j, 2)); prisma(c, G if j % 5 == 2 else HIELO, p - d * (.5 if v >= 1 else 1), p + d, 1.7 + 2 * az(j, 7), brilla=v < .6)
            for j in range(6): v = (k * .8 + az(j, 5)) % 1; p = V(-24 + 48 * az(j, 9) + 4 * sin(6 * v + j), -22 + 40 * v); [c.l(NIEVE, [p + pol(2.6, a + v * 3), p - pol(2.6, a + v * 3)], 1, 3, brilla=True) for a in (0, pi / 3, 2 * pi / 3)]
            return
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    if fr: R, D = hacia(R, HIELO, fr), hacia(D, HIELO, fr * .7)
    n = lambda k: onda(w, k) * (1 - fr)
    # túnica que se deshace en puntas de escarcha
    c.p(D, B(q(-9, -6), q(-14, 6), q(-17 - 2 * n(0), 18), q(-20 - 3 * n(.1), 27), q(-13 - 2 * n(.1), 23), q(-10 - 3 * n(.2), 33), q(-5 - 2 * n(.2), 25), q(-1 - 3 * n(.3), 36), q(4 - 2 * n(.3), 25), q(9 - 3 * n(.4), 31), q(12 - 2 * n(.4), 21), q(17 - 2 * n(.5), 23), q(13, 6), q(8, -6), n=4), R=9, tex=.08)
    c.p(R, B(q(-8, -6), q(-11, 5), q(-11 - n(0), 15), q(-5 - 1.5 * n(.1), 21), q(1 - 1.5 * n(.2), 24), q(6 - n(.3), 18), q(11, 8), q(8, -6), n=4), R=7, linea=False, dentro=D, luz=.02); [c.l(D, [q(u, 0), q(u * 1.3 - n(.1), 10), q(u * 1.4 - 2 * n(.2), 18)], 1.2, 1, dentro=[R, D]) for u in (-6, 0, 6)]
    for l in (-1, 1): c.p(R, P(q(l * 5, -6), q(l * 15, -10), q(l * 20, -4), q(l * 13, 2)), R=3, luz=.04 * l); prisma(c, HIELO, q(l * 12, -7), q(l * 19, -17), 2.6, brilla=True)
    def mano(l, lz):
        p = V(X, y) + ma[0 if l < 0 else 1]; a = q(l * 11, -4); ro = (a + p) / 2 + V(l * 2, 4); d = p - ro; d = d / max(1e-6, np.hypot(*d)); nn = V(-d[1], d[0]); c.p(D, P(a + V(0, -3.4), ro + V(0, -3), p + nn * 3.8 - d * 2, p - nn * 3.8 - d * 2, ro + V(0, 5), a + V(0, 4)), R=3.4, luz=lz); c.p(R, E(*p, 2.8), R=2.6, luz=lz)
        for j in (-1, 0, 1): c.p(HIELO, P(p + rot(d * 1 + nn * 1.2, j * .5), p + rot(d * 7.4, j * .5), p + rot(d * 1 - nn * 1.2, j * .5)), tono=3 if lz > 0 else 2)
        return p
    mano(-1, -.12)
    # melena de carámbanos hacia atrás
    for j, (a, L) in enumerate(((-2.9, 15), (-2.62, 19), (-2.3, 21), (-1.98, 22), (-1.66, 23), (-1.3, 18), (-.95, 13))): a += .07 * n(j * .14); o = q(0, -13); d = rot(V(cos(a), sin(a)), inc); prisma(c, HIELO if j % 3 else G, o + d * 6, o + d * L * me_, 2.9, brilla=True)
    c.p(R, B(q(-9, -17), q(-3, -22), q(5, -22), q(10, -17), q(9.6, -8), q(5, -1), q(2, 1.4), q(-3, -1), q(-8.4, -8)), R=7, luz=.08); c.p(R, P(q(-6, -19), q(0, -21), q(1.4, -13), q(-6, -12)), tono=4, linea=False, dentro=R); c.p(R, P(q(-8, -8), q(-5, -6), q(-2, .4), q(-5, -4)), tono=2, linea=False, dentro=R)
    for l, u in ((-1, -2.6), (1, 6)):
        e = q(u, -11)
        if ojos in ('cerrados', 'cruz'): cerrado(c, e, l, 3.4, ojos == 'cruz')
        else: r = 1.24 if ojos == 'grande' else 1; g = lambda a, b: e + rot((l * a * r, b * r), inc); c.p(INK, P(g(-3.4, .4), g(-1.6, -1.8), g(4, -4.4), g(3.6, 1), g(1, 3.2), g(-2, 2.6)), tono=0, linea=False); c.p(G, E(*g(.7, -.2), 1.9 * (1.25 if ojos == 'furia' else 1), 1.7), tono=3, linea=False, brilla=True); c.d(*g(.7, -.6), G[4], 1, 1, True)
    c.p(INK, B(q(-1, -4), q(2, -5), q(5, -4.2), q(3.6, -1.6 + (1.4 if ojos in ('furia', 'grande') else 0)), q(.8, -1.4 + (1.4 if ojos in ('furia', 'grande') else 0))), tono=0, linea=False); prisma(c, HIELO, q(1.6, -20), q(2, -13.4), 1.9)
    p = mano(1, .05)
    if lan:  # lanza que se arma en la mano
        a = (-.95, -.04)[i] + inc; d = V(cos(a), sin(a)); prisma(c, HIELO, p - d * (13, 5)[i], p + d * (17, 27)[i], 3.6, True, .6); [c.p(HIELO, E(*(p + pol(8 + 7 * az(j, i), TAU * j / 6)), 1.2), tono=4, linea=False, brilla=True) for j in range(6)]
    if m == 'ataque' and i == 2: c.p(HIELO, destello(*(p + V(5, 0)), 9, 2.6, 6, .2), tono=4, linea=False, brilla=True); [c.l(HIELO, [p + V(4, v), p + V(17, v * 1.6)], 1.2, 3, brilla=True) for v in (-5, 5)]
    if m == 'golpe':
        for j in range(5): a = -2.7 + .55 * j; p = V(X, y - 8) + pol(24 + 7 * t + 4 * az(j), a); d = pol(3.4, a + j); prisma(c, HIELO, p - d, p + d, 1.7, True)
    if m == 'mover': [c.d(X - 22 + 44 * az(j, 1) + 3 * sin(TAU * t + j), -26 + 54 * ((t + az(j)) % 1), NIEVE[4], 1 + j % 2, 1 + j % 2, True) for j in range(5)]


@enemigo(168, 152, filas=dict(FILAS, mover=(8, 9), ataque=(4, 10), muerte=(9, 12)))
def yeti(c, s, t, m):  # gorila de las nieves con cuernos de hielo: camina apoyando los puños, golpea el suelo con los dos y al morir lo tapa la nieve
    R = R5('26325e 6c80b4 b4c6e6 e8f2fe ffffff'); D = R5('1c2650 4c5e94 8c9ecb c2d2ee eaf4ff'); F = R5('122650 2a5498 4c8cd0 8cc4f0 dcf4ff'); H = R5('0c3a68 2a84bc 64c8ea b8f2ff ffffff'); O_ = R5('1a0a1c 5a1030 9a2440 d04a58 ff8a80'); P0 = 33
    i = cuadro(t, m, dict(FILAS, mover=(8, 9), muerte=(9, 12))); X = y = inc = 0; w = t; ojos = 'normal'; ab = .2; pu = [V(-26, P0 - 6), V(27, P0 - 6)]; pie_ = [V(-9, P0), V(10, P0)]; cab = 0
    def mechones(g, pts, k=0, R_=R, n=1.8, luz=0., gros=8):  # silueta con mechones de pelo
        out = []
        for j in range(len(pts)):
            a, b = V(*pts[j]), V(*pts[(j + 1) % len(pts)]); d = b - a; nn = V(d[1], -d[0]) / max(1e-6, np.hypot(*d)); out += [g(*a), g(*(a + d * .42 + nn * n * (.7 + .8 * az(j, k)))), g(*(a + d * .52 + nn * .2))]
        c.p(R_, P(*out), R=gros, tex=.18, luz=luz)
    if m == 'mover':
        for j in (0, 1): u = (t + .5 * j) % 1; k = (u - .5) * 2; pu[j] = V((-24, 27)[j] + (8 - 32 * u if u < .5 else -8 + 16 * k), P0 - 6 - (0 if u < .5 else 8 * sin(pi * k))); u = (t + .5 * j + .55) % 1; k = (u - .5) * 2; pie_[j] = V((-10, 9)[j] + (5 - 20 * u if u < .5 else -5 + 10 * k), P0 - (0 if u < .5 else 5 * sin(pi * k)))
        y = -1.6 * abs(onda(t, .1)); inc = .05 + .035 * onda(t); cab = -.05 * onda(t)
    elif m == 'ataque': X, y, inc, pu, ab, cab = ((-5, -3, -.2, [V(-16, -44), V(15, -47)], .9, -.2), (5, 1, .2, [V(-9, 3), V(38, -4)], 1.1, .04), (8, 4, .3, [V(-3, P0 - 6), V(39, P0 - 6)], 1.3, .1), (3, 1, .1, [V(-18, P0 - 6), V(32, P0 - 6)], .4, 0))[i]; ojos = ('furia', 'furia', 'furia', 'normal')[i]; pie_ = [V(-13, P0), V((6, 11, 12, 10)[i], P0)]; w = .3 * i
    elif m == 'golpe': X, y, inc, pu, ab, cab = ((-6, -1, -.24, [V(-37, -4), V(20, -10)], .9, -.24), (-3, 0, -.08, [V(-30, 10), V(25, 6)], .5, -.08))[i]; ojos = 'cerrados'; pie_ = [V(-14, P0), V(9, P0)]; w = .4 * i
    def nieve(k): c.p(NIEVE, B((-34 - 4 * k, P0 + 2), (-28, P0 - 5 * k), (-12, P0 - 9 * k), (6, P0 - 11 * k), (24, P0 - 7 * k), (38 + 3 * k, P0 + 2), (4, P0 + 5)), R=6, luz=-.04); [c.p(NIEVE, E(u, P0 - v * k, 7, 3.4 * k + .6), tono=1, linea=False, dentro=NIEVE) for u, v in ((-18, 1.6), (15, 2.4))]
    if m == 'muerte' and i >= 3:  # tirado boca abajo mientras lo tapa la nieve
        k = (i - 3) / 5; b = (1.4, -.6, 0, 0, 0, 0)[i - 3]; g = lambda u, v: V(u, P0 + v - b)
        for u, l in ((-34, -1), (-28, 1)): c.p(D, C(g(-20, -6), g(u, -3 + l), 6, 5), R=5, tex=.18); c.p(F, E(*g(u - 6, -2 + l), 4, 3.4), R=3)
        mechones(g, [(-27, -4), (-24, -14), (-12, -20), (4, -20), (16, -14), (18, -4), (8, 0), (-14, 0)], 3, gros=12)
        c.p(R, T([g(8, -12), g(22, -13), g(34, -3)], 6.4, 5.4), R=6, tex=.18, luz=.04); c.p(F, E(*g(39, -3.4), 6, 4), R=4)
        for l, a, b_, d in ((-1, (15, -15), (12, -24), (18, -30)), (1, (27, -13), (32, -20), (29, -27))): c.p(H, T(suave([g(*a), g(*b_), g(*d)]), 3.4, .7), R=3, luz=.05 * l)
        mechones(g, [(10, -3), (11, -13), (20, -18), (29, -14), (32, -5), (28, 0), (14, 0)], 5, luz=.05); c.p(F, B(g(17, -2), g(18, -9), g(24, -11), g(30, -8), g(31, -2), g(24, 0)), R=5, linea=False, dentro=R); [cerrado(c, g(u, -6), l, 3, True) for l, u in ((-1, 21), (1, 27.6))]; c.p(DIENTE, P(g(20, -1.6), g(22.6, -1.6), g(21.4, -4.6)), tono=3); 
        if i < 6: [polvo(c, l * 30, P0 + 1, .1 + .36 * (i - 3), l, NIEVE, 4, 8) for l in (-1, 1)]
        if k > .2: nieve(min(1.5, (k - .2) * 2.1))
        for j in range(8): v = (k * 1.1 + az(j)) % 1; c.p(NIEVE, E(-38 + 76 * az(j, 1) + 5 * sin(5 * v + j), P0 - 52 + 50 * v, 1.2 + 1.4 * az(j, 2)), R=2, linea=False, luz=.2)
        return
    if m == 'muerte': X, y, inc, pu, ab, cab = ((-5, -2, -.26, [V(-37, -14), V(23, -20)], 1, -.3), (0, 2, .1, [V(-30, 12), V(28, 10)], .5, .2), (7, 5, .46, [V(-20, P0 - 8), V(37, P0 - 7)], .6, .3))[i]; ojos = 'grande' if i == 0 else 'cruz'; pie_ = [V(-14, P0), V(8, P0)]; w = .3 * i
    q = lambda u, v: V(X, y + 18) + rot((u, v - 18), inc)
    def pata(j, lz): h = q((-9, 9)[j], 17); p = pie_[j] + V(0, -4); c.p(D if j == 0 else R, C(h, p + V(0, -3), 9, 7), R=7, tex=.18, luz=lz); c.p(F, B(p + V(-6, 0), p + V(-3, -3.4), p + V(5, -3), p + V(11, 1), p + V(10, 4), p + V(-6, 4)), R=3.4, luz=lz); [c.l(F, [p + V(u, .6), p + V(u + .8, 3.4)], 1, 0, dentro=F) for u in (5, 8)]
    def brazo(j, lz):
        l = (-1, 1)[j]; a = q((-20, 23)[j], (-13, -9)[j]); p = V(X * .3, 0) + pu[j]; ro, p = ik(a, p, 19, 19, -l * .9 if p[1] > -10 else l * .8); Q = D if j == 0 else R; d = p - ro; d = d / max(1e-6, np.hypot(*d)); nn = V(-d[1], d[0])
        c.p(Q, [C(a, ro, 10.6, 8), C(ro, p - d * 3, 8, 8.4)], R=8, tex=.18, luz=lz); [c.p(Q, P(ro + nn * (l * 5) + d * (3 + 5 * k_), ro + nn * (l * 13.4) + d * (7 + 5 * k_), ro + nn * (l * 4.6) + d * (10 + 5 * k_)), R=3, luz=lz) for k_ in (0, 1)]
        c.p(F, B(p + V(-7.4, -2), p + V(-4, -6.4), p + V(4, -6.4), p + V(8, -2), p + V(7, 4.4), p + V(0, 6.4), p + V(-6.6, 4.4)), R=5, luz=lz + .03); [c.l(F, [p + V(u, 1), p + V(u, 5)], 1.2, 0, dentro=F) for u in (-3.6, 0, 3.8)]
    pata(0, -.12); brazo(0, -.1)
    mechones(q, [(-25, -12), (-17, -27), (0, -32), (17, -28), (25, -13), (22, 6), (17, 20), (6, 25), (-8, 25), (-18, 19), (-23, 5)], 1, gros=15)
    c.p(F, B(q(-6, -5), q(4, -9), q(14, -5), q(15, 6), q(8, 14), q(-2, 13), q(-7, 5)), R=9, linea=False, dentro=R, luz=.02, tex=.06); c.l(F, [q(4, -6), q(4.4, 11)], 1.4, 1, dentro=F); [c.l(F, [q(4.4 - 7, v), q(4.4, v + 1.4), q(12, v)], 1.2, 1, dentro=F) for v in (2, 7)]
    pata(1, 0)
    # cabeza hundida entre los hombros
    brazo(1, .03); o = q(3, -24); g = lambda u, v: o + rot((u, v), inc * .7 + cab)
    for l in (-1, 1): c.p(H, T(suave([g(l * 11, -9), g(l * 20, -11), g(l * 24, -19), g(l * 20, -29)]), 4.8, .8), R=4.4, luz=.05 * l); [c.l(H, [g(l * u - 2, v + 1.6), g(l * u + 2, v - 1.6)], 1.1, 1, dentro=H) for u, v in ((17, -10.6), (21.4, -14))]
    mechones(g, [(-14, 3), (-15, -7), (-9, -16), (1, -19), (11, -16), (16, -7), (15, 3), (9, 11), (0, 14), (-9, 11)], 2, luz=.04, gros=10)
    c.p(F, B(g(-9, -3), g(-5, -10), g(1.4, -8), g(8, -10), g(13, -4), g(11, 5), g(4, 9), g(-4, 7)), R=7, luz=.0)
    for l, u in ((-1, -3.4), (1, 7.4)):
        e = g(u, -3.4)
        if ojos in ('cerrados', 'cruz'): cerrado(c, e, l, 4.4, ojos == 'cruz')
        else: ojo_malo(c, e, l, 4.8, H, ojos if ojos != 'grande' else 'normal', inc) if ojos != 'grande' else (c.p(BLANCO, E(*e, 4, 4.4), R=3.4, luz=.2), c.p(INK, E(*(e + V(.6, .4)), 1.4), tono=0, linea=False))
    ojos in ('normal', 'furia') and [c.p(R, P(g(2 + l * 1, -5), g(2 + l * 12, -10.4), g(2 + l * 11, -13), g(2 + l * 2, -8.4)), R=2, luz=.05) for l in (-1, 1)]
    c.p(F, B(g(-1, .4), g(2.6, -1.4), g(6, .4), g(2.8, 2.4)), tono=1); z = 2.4 + 6 * ab
    c.p(O_, B(g(-5.6, 4), g(2.4, 3.2), g(10.4, 4), g(8.4, 4 + z), g(2.4, 5 + z), g(-3.6, 4 + z)), tono=1); ab > .6 and c.p(O_, E(*g(2.6, 3 + z), 4, z * .22), tono=3, linea=False, dentro=O_)
    for u, h in ((-3.6, 6.4), (8.4, 6.4)): c.p(DIENTE, P(g(u - 2, 4.4 + z * .7), g(u + 2, 4.4 + z * .7), g(u, 4.6 + z * .7 - h)), R=2)
    for u in (0, 4.6): c.p(DIENTE, P(g(u - 1.6, 3.6), g(u + 1.6, 3.6), g(u, 6.4)), tono=3, linea=False)
    if m == 'ataque' and i == 2:
        for j, (u, h) in enumerate(((-24, 12), (-14, 19), (52, 20), (62, 13))): prisma(c, HIELO, (u, P0 + 2), (u + (-3 if u < 0 else 3), P0 - h), 4, True)
        c.p(NIEVE, B((-28, P0 + 3), (-12, P0 - 3), (8, P0 + 1), (30, P0 - 3), (48, P0 - 4), (66, P0 + 3), (18, P0 + 6)), R=3); [polvo(c, u, P0 + 1, .3, l, NIEVE, 3, 6) for u, l in ((56, 1), (-20, -1))]
    if m == 'ataque' and i == 1: [c.l(NIEVE, [V(X + 38 + 4 * j, -34 + 3 * j), V(X + 45 + 3 * j, -18 + 2 * j)], 1.6, 3, brilla=True) for j in range(2)]
    if m == 'golpe': gotas(c, NIEVE, 6, 34, .6 + .3 * t, y - 16, .4, 3)
