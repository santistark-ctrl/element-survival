"""Abismo: devorador y vacuo."""
from enemigos import *
from enemigos import destello
from enemigos_pradera import polvo, SOMB
from enemigos_tardios import rayito
from enemigos_cripta import prisma, facetas

VACIO = R5('0a0420 1e0c40 3c1a78 6a3ac0 a880f4')
def giro(c, R, o, r, a, brazos=3, vuelta=2.2, g=1.6, tono=3, ap=1., n=9):
    """Espiral que se mete hacia el centro."""
    for k in range(brazos): c.l(R, [V(*o) + V(cos(a + TAU * k / brazos + vuelta * j / n) * r * (1 - j / n), sin(a + TAU * k / brazos + vuelta * j / n) * r * (1 - j / n) * ap) for j in range(n)], g, tono, brilla=True)


@enemigo(148, 124, filas=dict(FILAS, mover=(8, 11), ataque=(4, 11), muerte=(9, 14)))
def devorador(c, s, t, m):  # boca con patas: mandíbula de bisagra, tres filas de dientes, lengua y un racimo de ojos; muere tragándose a sí mismo
    R = R5('1c0638 4e1a86 8a3ad0 c07cf4 ecd0ff'); D = R5('140428 38125e 6426a0 9a54d4 d4a4f8'); E_ = R5('10021c 2a0838 4c1058 7e2478 b84c9c'); L_ = R5('5a0a3a a01c5c e8488a ff8cb8 ffd0e4'); P0 = 25
    i = cuadro(t, m, dict(FILAS, muerte=(9, 14))); X = y = inc = 0; ab = .4; w = t; ojos = 'normal'; e = 1; pies = [V(-15, P0), V(-6, P0), V(6, P0), V(15, P0)]; len_ = .4; tr = 0
    if m == 'mover':
        ab = .42 + .22 * onda(t * 2, .1); y = -2 * abs(onda(t, .05)); inc = -.05 + .06 * onda(t * 2)
        for j in range(4): u = (t + (0, .5, .25, .75)[j]) % 1; k = (u - .5) * 2; pies[j] = V((-15, -6, 6, 15)[j] + (6 - 24 * u if u < .5 else -6 + 12 * k), P0 - (0 if u < .5 else 6 * sin(pi * k)))
    elif m == 'ataque': X, y, inc, ab, len_, e = ((-7, 3, -.12, .08, 0, .97), (5, -7, -.16, 1.35, 1.2, 1.06), (10, -1, .1, 0, 0, 1.03), (3, 0, .02, .3, .3, 1))[i]; w = .3 * i; ojos = ('furia', 'furia', 'furia', 'normal')[i]; pies = [V(a, P0 - b) for a, b in (((-17, 0), (-8, 0), (3, 0), (12, 0)), ((-20, 4), (-11, 7), (13, 8), (22, 5)), ((-15, 0), (-5, 0), (14, 0), (24, 0)), ((-15, 0), (-6, 0), (8, 0), (17, 0)))[i]]
    elif m == 'golpe': X, y, inc, ab, e = ((-6, -2, -.3, .9, .95), (-2, 0, -.1, .55, 1))[i]; w = .4 * i; ojos = 'cerrados'; len_ = 1
    elif i < 3: X, y, inc, ab, e, tr = ((-4, -3, -.24, 1.1, .97, 0), (0, 0, 0, 1.4, 1.02, .5), (0, 0, 0, 1.5, .94, 1))[i]; ojos = ('grande', 'grande', 'cruz')[i]; w = .3 * i; len_ = (1, .5, 0)[i]
    else:  # implosión: se pliega hacia su propia boca
        k = (i - 3) / 5; r = (22, 15, 9, 4, 0, 0)[i - 3]
        if r:
            for j in range(9): a = TAU * j / 9 + 1.5 * k; o = pol(r + 6 * (1 - k), a, (0, -2)); p = pol(r * .4, a + .9, (0, -2)); c.p(R if j % 2 else D, T([o, (o + p) / 2 + pol(2, a + 1.4), p], 5.4 * (1 - k), 1), R=4, luz=-.05)
            for j in range(8): a = TAU * j / 8 + 1.1 * k + .2; o = pol(r * .92, a, (0, -2)); c.p(DIENTE, P(o + pol(2.4, a + 1.6), pol(r * .46, a + .3, (0, -2)), o + pol(2.4, a - 1.6)), tono=3)
            c.p(INK, E(0, -2, r * .62), tono=0); giro(c, VIOL, (0, -2), r * .95, -5 * k, 3, 2.6, 1.6, 3); c.p(VIOL, E(0, -2, max(1, r * .16)), tono=4, linea=False, brilla=True)
        if i == 7: c.p(VIOL, destello(0, -2, 26, 3.4, 4, 0), tono=4, linea=False, brilla=True); c.p(VIOL, destello(0, -2, 13, 3, 8, .4), tono=3, linea=False, brilla=True)
        for j in range(7):  # dientes que quedan en el suelo
            v = max(0, min(1, (k - .3 + .12 * az(j)) * 1.7)); 
            if v > 0: p = V(lerp((az(j) - .5) * 12, (j - 3) * 8.6, v), lerp(-4, P0 - 1, v * v) - 13 * sin(pi * v)); a = 6 * v * (az(j, 2) - .5) + (0 if j % 2 else pi * .5) * v; c.p(DIENTE, P(p + rot((-2.2, 1.6), a), p + rot((0, -5.4), a), p + rot((2.2, 1.6), a)), R=2)
        if i < 7: [c.d(*pol(r + 12 - 8 * ((k * 3 + az(j)) % 1), TAU * j / 9 + k, (0, -2)), VIOL[3], 2, 2, True) for j in range(9)]
        return
    q = lambda u, v: V(X, y) + rot((u * e, v * e), inc)
    # tentáculos de la nuca y patas de garra
    for j in range(5): a = pi * .8 + j * .3; o = 3.2 * onda(w, j * .19); n = V(-sin(a), cos(a)); b = q(19 * cos(a), 18 * sin(a) - 3); L = (13, 17, 20, 18, 14)[j]; d = rot(V(cos(a), sin(a)), inc); z = b + d * L + n * o * -1.4; c.p(D, T(suave([b, b + d * L * .5 + n * o, z]), 3.6, 1), R=3, luz=-.06); c.p(VIOL, E(*z, 1.7), tono=3, linea=False, brilla=True)
    def pata(j, lz):
        h = q((-11, -4, 5, 11)[j], 13); ro, p = ik(h, pies[j] + V(0, -2), 9, 9, (1, 1, -1, -1)[j]); Q = D if j in (1, 2) else R; c.p(Q, [C(h, ro, 4, 3), C(ro, p, 3, 2)], R=3, luz=lz); [c.p(HUESO, P(p + V(u - 1.4, -.6), p + V(u + 1.4, -.6), p + V(u * 1.5 + 1.6, 3)), tono=3) for u in (-2.4, .8, 3.6)]
    for j in (1, 2): pata(j, -.14)
    piv = q(-13, 1); al, ar = .34 * ab + .1, -.62 * ab  # bisagra: baja la mandíbula, sube el cráneo
    qa = lambda u, v: piv + rot((u * e, v * e), inc + ar); qb = lambda u, v: piv + rot((u * e, v * e), inc + al)
    # fondo de la garganta
    c.p(E_, P(piv + V(-4, 0), qa(4, -3), qa(30, -2), qb(29, 3), qb(4, 6)), tono=1); ab > .5 and giro(c, VIOL, (qa(15, 0) + qb(15, 0)) / 2, 7 * min(1.3, ab), -5 * w, 2, 2.4, 1.3, 2)
    for u in (8, 14, 20): c.p(DIENTE, P(qa(u - 1.8, -1), qa(u + 1.8, -1), qa(u + .4, 3 + 2 * ab)), tono=1, linea=False)
    if len_: z = [qb(5, 3), qb(14, 1 - 3 * len_), qb(24, 1.6 - 2 * len_ + 1.6 * onda(w * 2)), qb(29 + 9 * len_, 3 + 3 * onda(w * 2, .2))]; c.p(L_, T(suave(z), 3.8, 1.8), R=3.2); c.l(L_, suave(z[:3]), 1.2, 1, dentro=L_)
    # mandíbula
    c.p(D, B(qb(-7, -1), qb(0, 3), qb(12, 3), qb(24, 1), qb(32, -1), qb(33, 6), qb(25, 14), qb(10, 17), qb(-3, 12)), R=8, tex=.12, luz=.02); c.p(R, B(qb(2, 11), qb(12, 12), qb(26, 8), qb(20, 14), qb(8, 16)), R=4, linea=False, dentro=D, luz=.05)
    for j in range(5): u = 7 + 5.4 * j; h = (5, 6.6, 6, 7.4, 8.4)[j]; c.p(DIENTE, P(qb(u - 2.5, 3.6 - .5 * j), qb(u + 2.5, 3.4 - .5 * j), qb(u + .6, 3 - h)), R=2.2)
    # cráneo
    c.p(R, B(qa(-9, 2), qa(-9, -10), qa(-2, -21), qa(11, -25), qa(23, -20), qa(32, -10), qa(35, -2), qa(31, 1.4), qa(18, 0), qa(5, 1)), R=13, tex=.14, luz=.04)
    for u, v, r in ((-3, -9, 2.6), (3, -17, 2), (-5, -3, 1.8), (28, -8, 1.8)): c.p(D, E(*qa(u, v), r, r * .8), linea=False, tono=2, dentro=R)
    for u, v, a_, r in ((-6, -15, -2.5, 9), (2, -23, -2, 11), (12, -25.4, -1.5, 9)): o = qa(u, v); d = rot(V(cos(a_), sin(a_)), inc + ar); n = V(-d[1], d[0]); c.p(D, P(o + n * 3 - d * 2, o + d * r, o - n * 3 - d * 2), R=2.6, luz=.06); c.p(VIOL, P(o + n * 1.1 + d * r * .5, o + d * r, o - n * 1.1 + d * r * .5), tono=3, linea=False, brilla=True)
    for j in range(6): u = 6 + 5 * j; h = (5, 7, 6, 8, 7, 9)[j]; c.p(DIENTE, P(qa(u - 2.4, .4 - .3 * (j > 4)), qa(u + 2.4, .4 - .3 * (j > 3)), qa(u + .8, h)), R=2.2)
    # racimo de ojos
    for u, v, r, k in ((14, -12.4, 5.6, 0), (24, -11.6, 3.6, 1), (5, -11, 3, 2), (18.6, -19.4, 2.4, 3)):
        o = qa(u, v)
        if ojos in ('cerrados', 'cruz'): k < 3 and cerrado(c, o, -1 if k == 2 else 1, r * .84, ojos == 'cruz'); continue
        z = 1.2 if ojos == 'grande' else 1; c.p(E_, E(*o, (r + 1.1) * z), tono=0, linea=False); c.p(VIOL, E(*o, r * z), R=r, luz=.34, linea=False, brilla=True); c.p(INK, E(*(o + V(r * .22, r * .08)), max(.7, r * .2), r * .66), tono=0, linea=False, corte=.4); c.d(*(o + V(-r * .5, -r * .56)), (255, 255, 255), 1 + (r > 5), 1 + (r > 5))
        if ojos != 'grande' and k < 2: c.p(R, P(o + rot((-r * 1.5, -r * 1.7), inc + ar), o + rot((r * 1.6, -r * 1.3), inc + ar), o + rot((r * 1.3, -r * .24), inc + ar), o + rot((-r * 1.3, -r * .86), inc + ar)), tono=3, linea=False, dentro=[VIOL, INK, E_, R])
    for j in (0, 3): pata(j, .02)
    if tr: giro(c, VIOL, (qa(16, 0) + qb(16, 0)) / 2, 20 * tr, 3 * tr, 4, 2.2, 1.5, 3)
    if m == 'ataque' and i == 2: o = q(20, 2); [c.l(VIOL, [o + pol(13, a), o + pol(20 + 3 * (j % 2), a)], 1.8, 3 + j % 2, brilla=True) for j, a in enumerate((-1.1, -.6, -.1, .4, .9))]; c.p(VIOL, destello(*(o + V(12, 0)), 6, 2, 4, .3), tono=4, linea=False, brilla=True)
    if m == 'ataque' and i == 1: [c.l(VIOL, [V(X - 24 - 4 * j, y - 14 + 12 * j), V(X - 37 - 4 * j, y - 13 + 12 * j)], 1.7, 3, brilla=True) for j in range(3)]
    if m == 'golpe': gotas(c, L_, 6, 28, .6 + .3 * t, y - 10, .4, 2)


@enemigo(140, 140, filas=dict(FILAS, mover=(8, 9), ataque=(4, 9), muerte=(9, 14)))
def vacuo(c, s, t, m):  # obelisco partido que gira alrededor de un ojo-portal; cuando dispara abre el portal y al morir se lo traga
    R = R5('0a0428 2c1a78 5434c0 8c68f4 d4c0ff'); D = R5('06021a 1a1050 36208a 5e40c0 9c80ec'); A = R5('2a0a3a 8a1cb0 e04cff ffa0ff ffe8ff'); P0 = 34
    i = cuadro(t, m, dict(FILAS, mover=(8, 9), muerte=(9, 14))); X = y = inc = 0; ap = 1; por = 1; gi = t; ojo_ = 'normal'; w = t; bri = 0; sep = 0
    if m == 'mover': y = 2 * onda(t); inc = .04 * onda(t, .2); ap = 1 + .5 * onda(t, .1); por = 1 + .05 * onda(t * 2)
    elif m == 'ataque': X, y, inc, ap, por, bri = ((-5, 0, -.12, -.4, .74, 0), (2, 0, .04, 4.4, 1.36, 1), (6, 0, .1, 5.2, 1.46, 2), (2, 0, .02, 2, 1.1, 0))[i]; gi = (.0, .14, .3, .42)[i]; ojo_ = ('cerr', 'furia', 'furia', 'normal')[i]; w = .3 * i
    elif m == 'golpe': X, inc, ap, por, sep = ((-6, -.22, 3.4, .74, 3), (-2, -.07, 1.8, .9, 1.4))[i]; ojo_ = 'golpe'; w = .4 * i; gi = .1 * i
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    def portal(r, a):
        o = q(1, 0); c.p(INK, E(*o, r + 2.4), tono=0); c.p(A, [E(*o, r + 1.2), ('-', E(*o, r - 1.2))], tono=2, linea=False, brilla=True); c.p(D, E(*o, r - 1.2), tono=0, linea=False); giro(c, A, o, r - 1.4, a, 3, 2.6, 1.5, 2); return o
    trozos = {  # cuatro pedazos tallados que calzan alrededor del portal
        'arriba': [(-12, -13), (-4, -36), (2, -45), (9, -34), (14, -12), (1, -16.4)], 'izq': [(-13, -11), (-3, -15), (-14.6, 0), (-5, 14), (-13, 16), (-24, 2)],
        'der': [(15, -10), (5, -15), (15.6, 0), (6, 14), (13, 17), (25, 1)], 'abajo': [(-11, 17), (1, 16.4), (12, 18), (7, 32), (1, 43), (-6, 30)]}
    dirs = dict(arriba=V(0, -1), izq=V(-1, 0), der=V(1, 0), abajo=V(0, 1))
    def pedazo(k, o=(0, 0), a=0., esc=1.):
        pts = [V(*p) for p in trozos[k]]; me = sum(pts) / len(pts); g = lambda p: q(*(me + rot((p - me) * esc, a) + V(*o)))
        c.p(R, P(*[g(p) for p in pts]), tono=2); n = len(pts); mm = g(me)
        for j in range(n): p1, p2 = g(pts[j]), g(pts[(j + 1) % n]); d = (p1 + p2) / 2 - mm; d = d / max(1e-6, np.hypot(*d)); li = d[0] * .49 - d[1] * .87; c.p(R, P(p1, p2, mm), tono=4 if li > .8 else 3 if li > .2 else 2 if li > -.4 else 1, linea=False)
        if k in ('arriba', 'abajo'): v = me + V(0, 4 if k == 'arriba' else -5); c.l(A, [g(v + V(-2.4, -3)), g(v + V(2.4, 0)), g(v + V(-2.4, 3))], 1.5, 3, brilla=True, dentro=R)
        else: c.l(A, [g(me + V(0, -5)), g(me + V(0, 5))], 1.5, 3, brilla=True, dentro=R); c.l(A, [g(me + V(-2.4, 0)), g(me + V(2.4, 0))], 1.5, 3, brilla=True, dentro=R)
    def orbita(del_, r=38, k=1.):
        for j in range(4):
            a = TAU * (gi + j / 4)
            if (sin(a) >= 0) == del_: p = q(cos(a) * r * k, sin(a) * 9 * k + 15); d = V(.18 * cos(a), -1); prisma(c, R if j % 2 else VIOL, p - d * 6, p + d * 8, 3.6, brilla=j % 2 == 0)
    if m == 'muerte' and i >= 3:  # el portal se come los pedazos y se cierra
        k = (i - 3) / 5; r = (22, 24, 20, 11, 0, 0)[i - 3]
        for n, kk in enumerate(trozos):
            v = max(0, min(1, k * 2.1 - .12 * n)); esc = 1 - v
            if esc > .08: a = 3.4 * v; o = rot(dirs[kk] * 13 * (1 - v) * (1 - .0 * v), 2.2 * v) - V(*(sum(V(*p) for p in trozos[kk]) / 6)) * v; pedazo(kk, o, a, esc)
        if r: o = portal(r, 6 * k); giro(c, A, o, r + 13, 6 * k + .5, 4, 1.9, 1.5, 3); c.p(A, E(*o, r * .22), tono=4, linea=False, brilla=True)
        if i == 7: c.p(A, destello(0, 0, 34, 3.6, 4, 0), tono=4, linea=False, brilla=True); c.p(A, destello(0, 0, 17, 4, 8, .4), tono=3, linea=False, brilla=True)
        if i == 8: c.p(A, destello(0, 0, 13, 1.8, 4, 0), tono=3, linea=False, brilla=True); [c.d(*pol(12 + 7 * az(j), TAU * j / 7), A[3], 2, 2, True) for j in range(7)]
        if i < 7: [c.d(*pol(r + 18 - 12 * ((k * 3 + az(j)) % 1), TAU * j / 10 + k), A[3], 2, 2, True) for j in range(10)]
        return
    if m == 'muerte': X, inc, ap, por, sep = ((-4, -.16, 4, .8, 3), (0, 0, 8, 1.3, 6), (0, 0, 12, 1.6, 9))[i]; ojo_ = ('golpe', 'grande', 'grande')[i]; gi = .1 * i; w = .3 * i
    orbita(False)
    for n, k in enumerate(('abajo', 'izq', 'der', 'arriba')): j = sep * (az(n, i) - .5) * 1.4; pedazo(k, dirs[k] * ap + V(j, sep * (az(n, i + 4) - .5)), sep * .05 * (az(n, i + 2) - .5) * 2)
    r = 13.4 * por; o = portal(r, -TAU * w)
    # ojo del portal
    if ojo_ == 'cerr': c.l(A, [o + V(-7, 0), o + V(0, 1.6), o + V(7, 0)], 2, 4, brilla=True)
    elif ojo_ == 'golpe': cerrado(c, o + V(1, 0), 1, 7, False, inc, A, 4)
    else:
        z = 1.2 if ojo_ != 'normal' else 1; pu = .5 if ojo_ == 'grande' else 1; c.p(A, B(o + V(-8 * z, 0), o + V(0, -6 * z), o + V(8 * z, 0), o + V(0, 6 * z)), tono=4, linea=False, brilla=True); c.p(A, E(*(o + V(1.4, 0)), 4.6 * z), tono=2, linea=False, brilla=True); c.p(INK, E(*(o + V(1.8, 0)), 1.7 * z * pu, 4 * z * pu), tono=0, linea=False); c.d(*(o + V(-2.6, -3)), (255, 255, 255), 2, 2)
        if ojo_ == 'furia' or ojo_ == 'normal': c.p(D, P(o + V(-9.4 * z, -8 * z), o + V(9.4 * z, -8 * z), o + V(8.6 * z, -1.4 * z), o + V(-8.6 * z, -3.4 * z)), tono=0, linea=False, dentro=[A, INK, D]); c.l(A, [o + V(-8 * z, -3.4 * z), o + V(8 * z, -1.4 * z)], 1.3, 2, brilla=True)
    orbita(True)
    for a, b in (('arriba', 'der'), ('izq', 'abajo')):  # energía que mantiene juntos los pedazos
        if ap > 2 and m != 'muerte': pa, pb = [q(*(sum(V(*p) for p in trozos[k]) / 6 * .8 + dirs[k] * ap)) for k in (a, b)]; rayito(c, A, pa, pb, 5, i + len(a), 1.1, 5)
    if bri == 2: p = o + V(20, 0); c.p(A, destello(*p, 12, 3.4, 8, .2), tono=4, linea=False, brilla=True); [c.l(A, [p + V(5, v), p + V(20 - abs(v), v * 1.5)], 1.5, 3, brilla=True) for v in (-6, 0, 6)]
    if bri == 1: [c.d(*pol(r + 13 - 9 * az(j), TAU * j / 9, o), A[4], 2, 2, True) for j in range(9)]
    if m == 'golpe': [prisma(c, R, p, p + pol(6, a), 1.7) for a in (-2.5, -1.9, -1.2, -.6) for p in [q(0, -10) + pol(34 + 5 * t, a)]]
