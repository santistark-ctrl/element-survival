"""Los que aparecen más tarde en la Pradera: estrella, medusa, demonio, sombra, orbe negro y gárgola."""
from enemigos import *
from enemigos import destello
from enemigos_pradera import polvo, SOMB


def chispa(a, b, amp, k=0, n=6):
    """Puntos de un rayo quebrado entre a y b."""
    a, b = V(*a), V(*b); d = b - a; u = V(-d[1], d[0]) / max(1e-6, np.hypot(*d)); return [a + d * j / n + u * amp * (az(j, k) * 2 - 1) * (0 < j < n) for j in range(n + 1)]
def rayito(c, R, a, b, amp=4, k=0, g=1.4, n=6): q = chispa(a, b, amp, k, n); c.l(R, q, g + 1.6, 2, brilla=True); c.l(R, q, g, 4, brilla=True)


@enemigo(100, 96, filas=dict(FILAS, mover=(8, 13), ataque=(4, 10), muerte=(8, 15)))
def estrella(c, s, t, m):  # estrella ninja: gira con la cara quieta, vincha roja al viento y estela de polvo de estrellas
    R = R5('7a3e06 d4860e ffc828 ffee84 fffbe0'); K = R5('4a0612 a8142c ec3a48 ff8a80 ffd8cc')
    i = cuadro(t, m, dict(FILAS, muerte=(8, 15))); X = y = gi = 0; w = h = pu = 1; ojos = 'normal'; ab = .2; fl = 0; giro = 0
    if m == 'mover': gi = 2 * TAU / 5 * t; y = 1.4 - 2.6 * abs(onda(t)); fl = t; ab = .2 + .12 * onda(t)
    elif m == 'ataque': X, y, gi, w, h, pu, ab, giro = ((-5, 1, -.42, .9, .94, .84, 0, 0), (4, -1, .5, 1.05, 1.03, 1.2, 1, 1), (9, 0, 1.2, 1.06, 1.02, 1.24, 1.1, 1), (3, 0, 1.45, 1, 1, 1, .4, 0))[i]; ojos = ('furia', 'furia', 'furia', 'normal')[i]; fl = .3 * i
    elif m == 'golpe': X, gi, w, h, pu, ab = ((-5, -.3, .88, 1.04, .84, .9), (-2, -.1, 1.04, .97, .94, .5))[i]; ojos = 'cerrados'; fl = .3 * i
    q = lambda u, v: V(X, y) + V(u * w, v * h)
    def brazo(a, o, L, r0, Q=R, brilla=False, tono=None):  # punta facetada: un lado con luz y otro con sombra
        tip = o(L * cos(a), L * sin(a)); ce = o(0, 0)
        for sg in (-1, 1):
            va = o(r0 * cos(a + sg * pi / 5), r0 * sin(a + sg * pi / 5)); li = .49 * cos(a + sg * 1.25) - .87 * sin(a + sg * 1.25); c.p(Q, P(tip, va, ce), tono=tono if tono is not None else (3 if li > .35 else 2 if li > -.45 else 1), linea=sg < 0 or tono is None, brilla=brilla)
        tono is None and c.l(Q, [lerp(ce, tip, .5), lerp(ce, tip, .93)], 1.1, 4 if .49 * cos(a) - .87 * sin(a) > -.3 else 3)
    def vincha(o, k):  # las dos cintas del nudo
        for j, (dx, dy) in enumerate(((-15, -5), (-13, 3))):
            a = o + V(0, 0); b = a + V(dx * .5, dy * .5 + 2.6 * onda(k, .1 + j * .2)); d = a + V(dx, dy + 3 * onda(k, -.15 + j * .2)); n_ = curva(a, b, d); c.p(K, T(n_, 1.7, 2.2), R=2, luz=-.12 * j); c.p(K, P(d + V(1, -2.2), d + V(-4, -2.6), d + V(-1.6, 0), d + V(-4, 2.8), d + V(1, 2.2)), R=2, luz=-.12 * j)
    if m == 'muerte':
        k = max(0, i - 1) / 6; f = 1 - (1 - k) ** 2
        if i < 2: ojos = ('grande', 'cruz')[i]; w = h = (.94, 1.16)[i]; gi = .1 + .2 * i; ab = 1
        else:  # supernova: cinco puntas y la vincha que cae
            r = s * (1.5 - 1.5 * min(1, k * 1.25)); r > 2 and (c.p(R, destello(0, 0, r * 1.5, r * .5, 4, .2 + k), tono=3, linea=False, brilla=True), c.p(R, destello(0, 0, r, r * .5, 4, .98 + k), tono=4, linea=False, brilla=True))
            for j in range(5):
                a = -pi / 2 + TAU * j / 5 + .3; d = s * (.5 + 1.55 * f); p = V(cos(a) * d, sin(a) * d + 12 * k * k); e = a + 3.4 * k * (1 if j % 2 else -1); L = s * (1.0 - .55 * k); o = lambda u, v: p + V(u, v); i < 7 and brazo(e, lambda u, v: p + rot((s * -.34, 0), e) * (1 - k * .5) + V(u, v), L, s * .5 * (1 - .5 * k))
            for j in range(7): a = TAU * j / 7 + .8; d = s * (.9 + 1.2 * f); p = pol(d, a); c.p(R, destello(*p, 3.4 * (1 - .75 * k), .9, 4, k), tono=4, linea=False, brilla=True)
            o = V(-6 + 5 * sin(2.4 * k * pi), -4 + 26 * k * k); c.p(K, T(curva(o + V(-9, 2 * onda(k * 2)), o + V(0, -4), o + V(9, 2 * onda(k * 2, .3))), 2.2, 2.2), R=2.2)
            return
    if m in ('mover', 'ataque'):  # polvo de estrellas que queda atrás
        for j in range(5): k = (t + j / 5) % 1 if m == 'mover' else (j / 5 + .13 * i) % 1; p = V(X - s * (1.1 + 1.15 * k), y + (az(j, 2) - .5) * 26 * (1 - .4 * k)); c.p(R, destello(*p, 3.2 * (1 - .7 * k), .8, 4, 2 * k), tono=3 if j % 2 else 4, linea=False, brilla=True)
    vincha(q(-12, -6), fl)
    if giro:  # filo al girar
        for j in range(3): a0 = gi * 2 + TAU * j / 3; c.l(R, [q(s * 1.62 * cos(a), s * 1.62 * sin(a)) for a in np.linspace(a0, a0 + 1.15, 9)], 1.8, 4 if j == i % 3 else 3, brilla=True)
    for j in sorted(range(5), key=lambda j: sin(-pi / 2 + gi + TAU * j / 5)): brazo(-pi / 2 + gi + TAU * j / 5, q, s * 1.5 * pu, s * .76)
    c.p(R, E(*q(1, 0), s * .74 * w, s * .72 * h), R=s * .74, linea=False, dentro=R, luz=.14); c.l(R, [q(1 + s * .72 * cos(a), s * .7 * sin(a)) for a in np.linspace(.5, 2.7, 10)], 1.2, 1, dentro=R)
    c.p(K, B(q(-16, -8), q(-6, -11), q(4, -11.6), q(16, -9), q(16, -4.4), q(4, -6.8), q(-6, -6.4), q(-16, -3.6)), R=3, dentro=R, luz=.06); c.p(R, E(*q(6, -9), 2.2), tono=3, linea=False, dentro=K); c.d(*q(6, -10), R[4], 1, 1); c.p(K, E(*q(-12, -6), 2.5), R=2.4, luz=.12)
    for l, u in ((-1, .6), (1, 9)): ojo_vivo(c, q(u, -1), l, 3.7, R, ojos, iris=R5('1a1040 28389c 4a6cf0 9ab8ff e8f0ff'))
    if ab > .6: c.p(R5('2a0614 6a0f24 a82038 ff6a5a ffb8a0'), B(q(1, 5), q(5, 4.4), q(9.4, 5), q(8, 5 + 5 * ab), q(5, 6 + 5.4 * ab), q(2, 5 + 4.6 * ab)), tono=1); c.p(DIENTE, P(q(3, 4.6), q(8, 4.6), q(7.4, 6.4), q(3.6, 6.4)), tono=3, linea=False)
    else: c.l(INK, [q(1.6, 6.4), q(4.6, 7.4 + ab), q(8.6, 5.4)], 1.5); c.p(DIENTE, P(q(6, 6.4), q(8, 5.8), q(7.4, 8.4)), tono=3, linea=False)
    if m == 'golpe': [c.p(R, destello(*V(X + pol(1, a)[0] * (22 + 6 * t), y + pol(1, a)[1] * (20 + 6 * t)), 3.6 - t, 1, 4), tono=4, linea=False, brilla=True) for a in (-2.7, -2, -1.2, -.5)]


@enemigo(112, 124, filas=dict(FILAS, mover=(8, 8), muerte=(9, 13)))
def medusa(c, s, t, m):  # medusa eléctrica: campana transparente con el cerebro encendido y rayos entre los tentáculos
    R = R5('0a3452 1a7ca4 30c4dc 96f4f4 f4ffff'); D = R5('08283e 0f5474 1a86a4 3cb4c8 90e4e8'); I = VIOL; Y = R5('5a4a08 e0a818 fff04a ffffb4 ffffff'); P0 = 27
    i = cuadro(t, m, dict(FILAS, muerte=(9, 13))); X = y = inc = 0; w = h = 1; ojos = 'normal'; car = 0; ten = 1; fl = t
    if m == 'mover': k = onda(t); w = 1 + .11 * k; h = 1 - .1 * k; y = -7 + 3.4 * onda(t, -.18); inc = .06 * onda(t, .1); ten = 1 - .1 * k
    elif m == 'ataque': w, h, y, ten, car, X = ((.82, 1.16, -10, .8, 1, -2), (1.24, .84, -6, 1.12, 2, 2), (1.2, .88, -7, 1.16, 2, 3), (1.02, .98, -7, 1, 0, 1))[i]; ojos = ('furia', 'furia', 'furia', 'normal')[i]; fl = .2 * i
    elif m == 'golpe': X, w, h, y, inc = ((-5, .84, 1.12, -8, -.24), (-2, 1.08, .94, -6, -.08))[i]; ojos = 'cerrados'; fl = .4 * i
    q = lambda u, v: V(X, y) + rot((u * w * s, v * h * s), inc)
    if m == 'muerte':
        ojos = 'grande' if i == 0 else 'cruz'; k = max(0, i - 1) / 7; w, h, y = ((1.08, 1.0, -8), (.86, 1.14, -10), (1.0, .96, 0), (1.16, .74, 10), (1.34, .52, 17), (1.26, .6, 15), (1.36, .5, 18), (1.42, .44, 19.5), (1.46, .4, 20.4))[i]; q = lambda u, v: V(0, y) + V(u * w * s, v * h * s); apag = min(1, i / 6)
        R = [mez(a, b, .5 * apag) for a, b in zip(R, D)]; I = [mez(a, b, .75 * apag) for a, b in zip(VIOL, D)]
        if i >= 3:  # desinflada en el piso
            c.p(D, B((-44 * min(1, k * 1.5), P0), (-24, P0 - 4), (20, P0 - 4), (46 * min(1, k * 1.5), P0), (22, P0 + 4), (-20, P0 + 4)), R=5, luz=.05)
            for j in range(6): l = -1 if j < 3 else 1; u = (j % 3) * 6; c.p(R if j % 2 else I, T(suave([(l * (14 + u), P0 - 4), (l * (26 + u), P0 - 1 + j % 3), (l * (34 + u * .9), P0 - 3 + 2 * (j % 3)), (l * (42 + u * .7), P0 + j % 3)]), 2, .7), R=2, luz=-.05)
        else:
            for j in range(7): x = (j - 3) * .27; c.p(R if j % 2 else I, T([q(x + .1 * (j - 3) * u * i, .1) + V(2.6 * sin(u * 5 + j), 5.4 * u * 5 * (1 - .3 * i)) for u in np.linspace(0, 1, 7)], 2, .7), R=2)
    else:
        def tent(x, L, R_, g0, g1, ds, nodo=False, k0=0.):
            pts = [q(x + .02 * j * x, .12) + V((3.4 + 1.8 * (car > 1)) * onda(fl, -.09 * j + ds) * j / 7 * 1.3 - (1.2 * j if m == 'golpe' else 0) * (1 - i) - 1.0 * j * (m == 'mover') * .5, L * ten * j / 9) for j in range(10)]
            c.p(R_, T(pts, g0, g1), R=g0, luz=-.04)
            if nodo: [c.p(Y, E(*pts[j], 1.5), tono=3 if (j // 3 + int(fl * 8)) % 3 == 0 or car else 2, linea=False, brilla=True) for j in (3, 6, 9)]
            return pts
        for x, L, ds in ((-.66, 37, .1), (-.2, 42, .3), (.3, 40, .55), (.7, 35, .8)): tent(x, L, D, 1.9, .8, ds)
        # brazos con volados
        for x, L, ds in ((-.34, 33, 0), (.02, 38, .22), (.4, 32, .45)):
            pts = [q(x, .1) + V(2.6 * onda(fl, -.1 * j + ds) * j / 7, L * ten * j / 9) for j in range(10)]; bo = [pts[j] + V((3.8 - .3 * j) * (1 if j % 2 else .45), 0) for j in range(10)] + [pts[j] - V((3.8 - .3 * j) * (.45 if j % 2 else 1), 0) for j in range(9, -1, -1)]; c.p(I, B(*bo, n=3), R=3, brilla=True, luz=-.04); c.l(I, pts, 1, 4, brilla=True)
        pts_ = [tent(x, L, R, 2.1, .9, ds, True) for x, L, ds in ((-.8, 30, .4), (-.48, 40, .65), (.56, 38, .15), (.86, 29, .9))]
    # campana
    c.p(D, B(q(-.86, .1), q(-.4, .3), q(.2, .34), q(.88, .12), q(.4, -.1), q(-.4, -.1)), R=5, luz=-.15)
    c.p(R, B(q(-1, .1), q(-1.02, -.34), q(-.72, -.84), q(-.1, -1.1), q(.56, -.94), q(.96, -.44), q(1.02, .08), q(.84, .26), q(.68, .08), q(.5, .32), q(.3, .12), q(.08, .36), q(-.14, .12), q(-.36, .32), q(-.54, .1), q(-.76, .28), q(-.86, .08), n=4), R=s * .8, luz=-.02)
    c.p(D, B(q(-.98, 0), q(-.9, -.4), q(-.6, -.56), q(-.66, -.2), q(-.4, .02), q(.2, .12), q(.7, 0), q(.98, -.14), q(1, .06), q(.4, .16), q(-.4, .16)), tono=2, linea=False, dentro=R)
    enc = m == 'muerte'  # cerebro: cuatro lóbulos
    for u, v, a, b in ((-.42, -.6, .25, .2), (-.02, -.76, .26, .2), (-.5, -.3, .2, .15), (.04, -.44, .2, .13)): c.p(I, E(*q(u, v), a * s * w, b * s * h, -.3), R=4, linea=False, dentro=[R, D], brilla=not enc, luz=.12 if car else 0)
    for L in ([(-.56, -.66), (-.4, -.56), (-.3, -.66)], [(-.14, -.84), (0, -.72), (.14, -.8)], [(-.56, -.3), (-.46, -.26), (-.38, -.32)]): c.l(I, [q(*p) for p in L], 1.1, 4 if car else 1, dentro=I, brilla=not enc)
    c.p(R, B(q(.34, -.9), q(.62, -.76), q(.84, -.4), q(.7, -.5), q(.46, -.74)), tono=4, linea=False, dentro=[R, D]); c.p(R, E(*q(-.72, -.62), 1.6, 2.6, .6), tono=4, linea=False, dentro=[R, D])
    if not enc or i < 3:
        for j in range(8): a = -.88 + .25 * j; c.p(Y, E(*q(a, .04 + .06 * math.sqrt(max(0, 1 - a * a))), 1.4), tono=4 if car or (j + int(fl * 8)) % 4 == 0 else 2, linea=False, brilla=True)
    for l, u in ((-1, .2), (1, .66)): ojo_vivo(c, q(u, -.16), l, 4.4 if ojos != 'grande' else 4, D, ojos, iris=Y if car else VIOL)
    if m != 'muerte' or i < 3: c.l(INK, [q(.3, .08), q(.46, .04), q(.62, .08)], 1.3)
    if car == 1:
        for j in range(6): a = TAU * j / 6 + .4; p = V(X, y - 8) + V(cos(a) * s * 1.35, sin(a) * s * 1.2); rayito(c, Y, p, p + V(cos(a), sin(a)) * -7, 2, j, .8, 3)
    if car == 2:
        e = [(x, v) for x, v in ((-34, 20), (-14, 38), (8, 40), (30, 32), (42, 12))]; o = [q(-.7, .2), q(-.3, .25), q(.1, .3), q(.5, .25), q(.8, .15)]
        for j in range(5): rayito(c, Y, o[j], (e[j][0] + X + (3 if i == 1 else -3), e[j][1] + (0 if i == 1 else 3)), 4.4, j + 7 * i, 1.3)
        for j in range(4): p = V(X, y) + V((-34, -18, 26, 40)[j], (-10, 24, 22, -8)[j] + 4 * (i - 1)); c.p(Y, destello(*p, 4.2, 1.1, 4, j), tono=4, linea=False, brilla=True)
    if m == 'golpe': gotas(c, R, 6, s * 1.5, .4 + .35 * t, y - 8, .4, 4)
    if m == 'muerte' and i in (1, 2): [rayito(c, Y, q(.9 * cos(a), -.4 + .8 * sin(a)), q(1.5 * cos(a), -.4 + 1.3 * sin(a)), 3, j + i, .9, 4) for j, a in enumerate((-2.6, -1.6, -.5))]
    if m == 'muerte' and i > 3: [c.p(R, [E(-20 + 14 * j, P0 - 8 - 7 * ((i * .3 + j * .37) % 1) * 2, 1.8 + .7 * (j % 2)), ('-', E(-20 + 14 * j, P0 - 8 - 7 * ((i * .3 + j * .37) % 1) * 2, .7))], tono=3, linea=False) for j in range(4)]


@enemigo(104, 72, filas=dict(FILAS, mover=(8, 13), muerte=(8, 13)))
def sombra(c, s, t, m):  # tinta viva: sale de su propio charco, corre estirada y ataca hecha púas
    R = R5('05020e 0c0620 170c38 2a1a60 4a32a0'); L_ = R5('05020e 3c1888 7a3ce8 b478ff e8ccff'); G = VIOL; P0 = 19
    i = cuadro(t, m, dict(FILAS, muerte=(8, 13))); X = 0; inc = .34; al = 1; est = 1; ojos = 'normal'; ab = .5; m0, m1 = V(17, 5), V(22, -2); fl = t; ch = 1; esc = 1
    if m == 'mover': inc = .36 + .06 * onda(t * 2); al = 1 + .05 * onda(t * 2, .2); m0 = V(15 + 8 * onda(t), 7 - 4 * onda(t, .25)); m1 = V(15 - 8 * onda(t), 5 + 4 * onda(t, .25)); ab = .4 + .16 * onda(t * 2)
    elif m == 'ataque': X, inc, al, m0, m1, ab, ch = ((-5, -.12, .74, V(-4, -22), V(-12, -16), .2, 1.2), (3, .5, 1.12, V(36, -14), V(34, 2), 1.4, .9), (8, .72, 1.08, V(37, 2), V(33, 13), 1.6, .8), (3, .4, 1, V(20, 2), V(22, 6), .6, 1))[i]; ojos = ('furia', 'furia', 'furia', 'normal')[i]; fl = .2 * i
    elif m == 'golpe': X, inc, al, m0, m1, ab, ch = ((-4, -.3, .84, V(6, -26), V(16, -12), 1.1, 1.25), (-2, .06, .92, V(12, -10), V(20, -4), .7, 1.1))[i]; ojos = 'cerrados'; fl = .4 * i
    else: k = i / 7; inc = -.1 + .06 * i; al = (1.12, .9, .66, .44, .24, .1, 0, 0)[i]; ojos = ('grande', 'cruz', 'cruz', 'cruz', 'cruz', 'cruz', 'cruz', 'cruz')[i]; ab = 1; ch = (1, 1.25, 1.5, 1.6, 1.5, 1.2, .8, .4)[i]; m0, m1 = V(8 + 2 * i, -24 + 8 * i), V(20 + i, -12 + 6 * i); fl = .15 * i
    q = lambda u, v: V(X, P0 - 3) + rot((u * esc, v * al), inc) + V(-.0 * v, 0)
    def tinta(f, luz=0, R_=R): c.p(L_, f, tono=2); sh = [(g[0], [p + V(-1.3, 1.2) for p in g[1]]) if g[0] == 'p' else (g[0], g[1] + V(-1.1, 1.1), g[2] + V(-1.1, 1.1), max(.4, g[3] - .5), max(.3, g[4] - .5)) for g in ([f] if isinstance(f, tuple) else f)]; c.p(R_, sh, R=9, luz=luz, linea=False, dentro=L_)
    # charco: se estira hacia atrás al correr
    lar = 1.0 + (.35 if m == 'mover' else 0); c.p(L_, B((X - 27 * ch * lar, P0 + 1.4 + onda(fl)), (X - 12 * ch, P0 - 3.4), (X + 9 * ch, P0 - 3.6), (X + 19 * ch, P0), (X + 9 * ch, P0 + 3.8), (X - 12 * ch, P0 + 4)), tono=2, linea=True); c.p(R, B((X - 25 * ch * lar, P0 + 1.8 + onda(fl)), (X - 12 * ch, P0 - 2), (X + 8 * ch, P0 - 2.4), (X + 16.6 * ch, P0 + .4), (X + 8 * ch, P0 + 3), (X - 12 * ch, P0 + 3.2)), tono=1, linea=False, dentro=L_)
    if m == 'muerte' and i >= 6:
        if i == 6: [c.p(G, E(X + u, P0 - .6, 2, .9), tono=3, linea=False, brilla=True) for u in (-2, 5)]
        return
    for j in range(4):  # burbujas y gotas que se desprenden
        k = (fl * (1 if m == 'mover' else 1.7) + j / 4) % 1; p = V(X - 8 - 26 * k * (m == 'mover') + (j - 1.5) * 9 * (m != 'mover'), P0 - 4 - 15 * k - 5 * az(j)); r = 2.6 * (1 - k); r > .8 and tinta(E(*p, r * 1.1, r))
    def garra(hom, mano, luz):
        a, b = q(*hom), V(X, 0) + mano; n_ = (a + b) / 2 + V(-3, 6 if b[1] > a[1] - 6 else -3); tinta(T(curva(a, n_, b), 3.6, 1.8), luz); e = math.atan2(b[1] - n_[1], b[0] - n_[0])
        for j in (-1, 0, 1): d = e + .46 * j; f = b + V(cos(d), sin(d)) * (8 if ojos == 'furia' else 6.4); c.p(G, T(curva(b, (b + f) / 2 + V(-sin(d), cos(d)) * -1.4, f), 1.5, .4), tono=2 if j else 3, linea=False, brilla=True)
    if al > .3: garra((3, -20), m0, -.15)
    n = 1.6 * onda(fl * 2); v = lambda j, u: onda(fl * (1 if m != 'mover' else 2), .17 * j) * u
    cuerpo = [(9, 0), (7, -9), (9, -16), (14, -21), (16, -28), (13, -34), (6, -38), (-2, -39), (-12 + v(0, 1.6), -46 + v(1, 2)), (-9, -36), (-23 + v(2, 2), -38 + v(3, 2.4)), (-10, -27), (-8, -18), (-19 + v(4, 1.6), -17 + v(5, 2)), (-8, -9), (-12, 0)]
    tinta(B(*[q(*p) for p in cuerpo], n=5), .02)
    if al > .3: garra((8, -17), m1, .05)
    if al > .16:
        # cara: ojos como tajos y una sonrisa dentada enorme
        for l, u in ((-1, 0), (1, 9)):
            if ojos in ('cerrados', 'cruz'): cerrado(c, q(u, -28), l, 3.2, ojos == 'cruz', inc, G, 3)
            elif ojos == 'grande': c.p(G, E(*q(u, -28), 2.8, 3.4), tono=4, linea=False, brilla=True)
            else: r = 1.2 if ojos == 'furia' else 1; c.p(G, P(q(u - 3.4 * r, -28 - (2.6 if l < 0 else -1.6)), q(u + 3.4 * r, -28 + (1.6 if l < 0 else -2.6)), q(u + 1.6 * l, -24.6 + r)), tono=4, linea=False, brilla=True)
        b = lambda u, z: q(5 + u, -20.4 + z); z = 1.2 + 3 * ab
        c.p(INK, B(b(-7.4, -1.6), b(-3, 0), b(3, 0), b(8, -2.4), b(6, z * .8), b(1, z * 1.2), b(-4.4, z)), tono=0, linea=False)
        for j in range(5): u = -5 + 2.7 * j; c.p(G, P(b(u - 1.4, -.8 + .1 * abs(u)), b(u + 1.4, -.8 - .1 * abs(u) * (u > 0)), b(u + .2, z * .5 + .6)), tono=3, linea=False, brilla=True); ab > .45 and c.p(G, P(b(u - .2, z * 1.05 - .08 * abs(u)), b(u + 2.2, z * 1.05 - .08 * abs(u)), b(u + 1.2, z * .48)), tono=2, linea=False, brilla=True)
    if m == 'ataque' and i in (1, 2): [c.p(G, P(V(X, 0) + p, V(X, 0) + p + V(3, 2), V(X, 0) + p + V(-11, 7 - 3 * j)), tono=2 + (j == 1), linea=False, brilla=True) for j, p in enumerate((V(44, -16 + 14 * (i - 1)), V(47, -6 + 14 * (i - 1)), V(43, 4 + 12 * (i - 1))))]
    if m == 'golpe':
        for j in range(6): a = -2.9 + .5 * j; p = V(X, -8) + pol(20 + 10 * t + 4 * az(j), a); tinta(E(*p, 2.4 - t, 2.1 - t))


@enemigo(150, 150, filas=dict(FILAS, mover=(8, 9), muerte=(9, 13)))
def demonio(c, s, t, m):  # patas de chivo, cuernos enormes, crin de fuego y una brasa en cada mano que termina en bola de fuego
    R0 = R5('3a0616 8e1228 d42a32 ff6a48 ffb488'); D0 = R5('1a0814 38122a 5e1e3a 8c3450 c2647a'); M0 = R5('1c0614 4a0a24 7c1830 b03440 e8705a'); H0 = R5('1e1418 4e3c3e 927a6a d2ba94 f8eac8'); N0 = R5('14101a 2e2836 524a60 8a809c ccc4d8'); P0 = 37
    i = cuadro(t, m, dict(FILAS, mover=(8, 9), muerte=(9, 13))); X = y = inc = 0; a, f = .55 + .4 * onda(t, .1), .12; ojos = 'normal'; ab = .35; z = [V(-9, P0), V(11, P0)]; lev = [0, 0]; m0, m1 = V(-26, 10), V(29, 9); bola = 0; cab = 0; fu = 1; fl = t; que = 0
    if m == 'mover':
        for j in (0, 1): u = (t + .5 * j) % 1; k = (u - .5) * 2; z[j] = V(2 + (12 - 48 * u if u < .5 else -12 + 24 * k) * .8, P0 - (0 if u < .5 else 7 * sin(pi * k)))
        y = -1.8 * abs(onda(t, .06)); inc = .06 + .03 * onda(t); m0, m1 = V(-25 + 3 * onda(t), 11 - 2 * abs(onda(t))), V(29 - 3 * onda(t), 9 + 2 * onda(t)); cab = .04 * onda(t, .1)
    elif m == 'ataque':
        X, y, inc, a, f, ab, cab = ((-5, 1, -.2, 1, .1, .3, -.12), (3, -1, .1, .5, .1, 1.1, .02), (6, 2, .28, -.2, .25, 1.3, .1), (3, 0, .1, .2, .15, .5, 0))[i]; m0, m1 = ((V(-14, 14), V(-26, -30)), (V(-26, 4), V(24, -40)), (V(-30, 6), V(43, -2)), (V(-26, 10), V(32, 10)))[i]; bola = (1, 1.35, 0, 0)[i]; ojos = ('furia', 'furia', 'furia', 'normal')[i]; z = [V(-14, P0), V(15, P0)]; fu = (1.2, 1.4, 1.5, 1.1)[i]; fl = .2 * i
    elif m == 'golpe': X, y, inc, a, f, ab, cab = ((-6, 0, -.2, .9, .4, .9, -.22), (-3, 0, -.06, .5, .3, .5, -.06))[i]; ojos = 'cerrados'; m0, m1 = ((V(-34, -8), V(18, -16)), (V(-29, 4), V(26, 2)))[i]; z = [V(-13, P0), V(12, P0)]; fu = .6
    else:  # cae de rodillas y se consume hasta quedar en cenizas
        k = i / 8; X, y, inc, a, f, ab, cab = ((-5, -1, -.18, 1.1, .1, 1.2, -.2), (-2, 9, .06, .4, .5, .9, .1), (0, 13, .16, 0, .7, .7, .24), (0, 15, .2, -.2, .8, .7, .3), (0, 17, .24, -.3, .9, .7, .34), (0, 22, .24, -.3, 1, .6, .34), (0, 28, .24, 0, 1, .6, .3), (0, 32, .24, 0, 1, .6, .3), (0, 34, .2, 0, 1, .6, .3))[i]; ojos = 'grande' if i == 0 else 'cruz'; m0, m1 = ((V(-34, -14), V(30, -20)), (V(-22, 16), V(24, 14)))[min(1, i)]; que = min(1, max(0, i - 1) / 3.2); fu = (1.2, .8, .5, .3, .2, 0, 0, 0, 0)[i]; fl = .2 * i
        z = [V(-13, P0), V(13, P0)]
    Z = R5('0c0a10 1e1a22 38323c 5c545e 8a828a'); R, D, M, H, N = [[mez(p, q_, que) for p, q_ in zip(A, Z)] for A in (R0, D0, M0, H0, N0)]
    q = lambda u, v: V(X, y + 14) + rot((u, v - 14), inc)
    ceniza = m == 'muerte' and i >= 5
    if ceniza:
        k = (i - 4) / 4; w = 18 + 13 * k; h = 7 + 5 * min(1, k * 1.6); mont = B((-w, P0 + 1), (-w * .7, P0 - h * .5), (-w * .25, P0 - h * 1.05), (w * .2, P0 - h * .9), (w * .66, P0 - h * .5), (w, P0 + 1), (0, P0 + 3))
        if i < 7:  # lo que queda del cuerpo se desarma en brasas
            g = lambda u, v: V(X, y) + V(u * (1 - .2 * k), v * (1 - .3 * k)); c.p(Z, [B(g(-14, -10), g(-4, -16), g(8, -15), g(16, -8), g(12, 10), g(-10, 10))] + [('-', E(*g(-12 + 24 * az(j), -14 + 22 * az(j, 1)), 2 + 3.4 * k)) for j in range(7)], R=8, tex=.3)
        for j in range(9): u = (az(j, 2) + .16 * i) % 1; p = V(-20 + 40 * az(j) + 4 * sin(u * 9 + j), P0 - 8 - 44 * u); c.p(LAVA, E(*p, 1.8 * (1 - u) + .5), tono=3 if u < .5 else 2, linea=False, brilla=True)
        c.p(Z, mont, R=6, tex=.4, luz=.05); [c.p(LAVA, E(-w * .5 + w * .24 * j, P0 - 2 - 2 * az(j), 1.6, 1), tono=2 if (i + j) % 2 else 3, linea=False, brilla=True, dentro=Z) for j in range(5)]
        o = V(3, min(y - 8, P0 - h - 1)); g = lambda u, v: o + rot((u, v), .3 * k)  # el cráneo con los cuernos queda arriba
        for l in (-1, 1): c.p(H0, T(suave([g(l * 6, -4), g(l * 15, -6), g(l * 19, -14), g(l * 14, -22)]), 3.8, .7), R=3.4, luz=-.1)
        c.p(H0, B(g(-8, -7), g(0, -11), g(8, -7), g(8, 0), g(4, 4), g(-3, 4), g(-8, 0)), R=6); [c.p(INK, E(*g(u, -2.4), 2.4, 2.6), tono=0, linea=False) for u in (-3, 4)]; c.p(INK, P(g(-.4, 1.4), g(.6, -.6), g(1.6, 1.4)), tono=0, linea=False)
        return
    # alas
    for l in (-1, 1): ala2(c, D, M, *q(l * 7 - 3, -9), l, a - inc * l * .8, f, 1.24)
    # cola con punta de flecha
    b = onda(fl, -.2); co = suave([q(-6, 15), q(-17, 23), q(-29, 20 + 2 * b), q(-34, 9 + 4 * b)]); c.p(R, T(co, 3, 1.3), R=2.6, luz=-.06); e = co[-1]; c.p(D, P(e + V(-5, 2), e + V(-1.4, -8), e + V(4, 1), e + V(0, -.6)), R=2.4, luz=.1)
    def pata(j, Q, F):
        l = -1 if j == 0 else 1; h = q(l * 7, 14); p = z[j]; ta = p + V(-4.4, -9); ro, _ = ik(h, ta, 11.5, 11, -1); c.p(Q, C(h, ro, 7.4, 5), R=6, tex=.1); c.p(F, [C(ro, ta, 4.8, 2.8), C(ta, p + V(-.6, -2.6), 2.8, 2.6)], R=3.6, tex=.14)
        for u in (.3, .62): b_ = lerp(ro, ta, u); c.p(F, P(b_ + V(-2.6, -3), b_ + V(-7, 1.4), b_ + V(-2, 2.6)), R=2, linea=False)
        c.p(N, P(p + V(-4, -3.4), p + V(2.4, -3.6), p + V(5.4, .6), p + V(-5, .6)), R=2.6, luz=.06); c.l(N, [p + V(.8, -2.6), p + V(1.4, .4)], 1.1, 0, dentro=N)
    def brazo(l, mano, Q):
        h = q(l * 17, -8); mn = V(X * .5, y * .7) + mano; cd, mn = ik(h, mn, 13.5, 14, -1 if l > 0 else 1); c.p(Q, C(h, cd, 6.6, 4.8), R=5.4); c.p(Q, C(cd, mn, 5, 4), R=4.6); d = mn - cd; d = d / max(1e-6, np.hypot(*d)); n_ = V(-d[1], d[0])
        c.p(N, C(cd + d * 3.4, cd + d * 10.4, 5.6, 5), R=4.6, luz=.04); [c.p(H, P(cd + d * u + n_ * 4 * sg, cd + d * (u + 3) + n_ * 4 * sg, cd + d * (u + .4) + n_ * 8.6 * sg), R=1.6) for u in (4.4, 7.6) for sg in (-1 if l > 0 else 1,)]; c.p(Q, E(*h, 7.4, 6.6), R=6, luz=.05)
        return mn, d
    def llama(p, k, sem=0):  # brasa en la mano
        o = onda(fl * 2, sem); c.p(LAVA, B(p + V(-4, 2) * k, p + V(-4.6, -3) * k, p + V(-2.4 + o, -8) * k, p + V(-.6 + o, -13) * k, p + V(1.6, -7.4) * k, p + V(4.2 + o, -10) * k, p + V(4.8, -2.4) * k, p + V(3.6, 2.6) * k, p + V(0, 4) * k), R=5 * k, luz=.06, brilla=True); c.p(LAVA, B(p + V(-2, 2) * k, p + V(-1.6, -3) * k, p + V(.4, -6) * k, p + V(2.2, -2) * k, p + V(1.6, 2) * k), tono=4, linea=False, brilla=True)
    def mano(l, p, d, Q):
        e = math.atan2(d[1], d[0]); c.p(Q, E(*(p + d * 2), 4.4, 4), R=4, luz=.06)
        for j in (-1, 0, 1): r = e + .5 * j; c.p(H0 if not que else H, T([p + d * 3 + V(cos(r), sin(r)) * 1.6, p + d * 3 + V(cos(r), sin(r)) * 7.4], 1.5, .4), R=1.4, luz=.15)
    pata(0, D, D); p, d = brazo(-1, m0, R); fu and m != 'muerte' and llama(p + V(0, -2), .82 * fu, .3); mano(-1, p, d, R)
    # torso con grietas encendidas
    c.p(R, B(q(-18, -11), q(-7, -17), q(7, -17), q(19, -11), q(16, 3), q(11, 17), q(-9, 17), q(-14, 3)), R=11, tex=.05)
    c.l(R, [q(1.4, -10), q(2, 13)], 1.4, 1, dentro=R); c.l(R, curva(q(-13, -2), q(-6, 3), q(1, -2)), 1.5, 1, dentro=R); c.l(R, curva(q(2, -2), q(10, 3), q(15, -3)), 1.5, 1, dentro=R)
    for v in (3.4, 8): c.l(R, [q(-6, v), q(1.6, v + 1.2), q(9, v)], 1.2, 1, dentro=R)
    for L_ in ([(-12, -13), (-8, -8), (-10, -4)], [(12, -12), (8, -7), (11, -3), (8, 1)], [(-9, 6), (-5, 10), (-7, 14)]): c.l(LAVA, [q(*p_) for p_ in L_], 1.7, 3 if ojos == 'furia' else 2, brilla=que < .5, dentro=R)
    pata(1, D, D)
    # taparrabo con calavera
    c.p(N, B(q(-12, 12), q(1, 14.6), q(13, 12), q(13.4, 17), q(1, 19.6), q(-12.4, 17)), R=3, luz=.05); c.p(M, P(q(-6, 18), q(8, 18), q(9.6, 27 + 1.6 * onda(fl)), q(4.6, 24), q(1, 30 + 1.6 * onda(fl)), q(-2.6, 24), q(-7, 27)), R=5, luz=.08); c.p(H, B(q(-2.6, 13.4), q(1.6, 11.6), q(5.8, 13.4), q(5, 18), q(3.4, 20.4), q(0, 20.4), q(-1.8, 18)), R=3); [c.d(*q(u, 15.4), INK[0], 2, 2) for u in (-.6, 3)]
    # cabeza
    h = lambda u, v: q(2, -18) + rot((u, v + 1), inc + cab)
    if fu:  # crin de fuego
        for j in range(6): a_ = 2.5 + .36 * j; b_ = h(9 * cos(a_), -6 + 9 * sin(a_)); L = (9 + 5 * az(j) + 3 * onda(fl * 2, j * .29)) * fu; d = V(cos(a_) - .35, sin(a_) - .4); d = d / np.hypot(*d); c.p(LAVA, T(curva(b_, b_ + d * L * .6 + V(0, 2 * onda(fl * 2, j * .2)), b_ + d * L), 4, .6), R=4, luz=.02, brilla=True)
    for l in (-1, 1): c.p(H, T(suave([h(l * 6 + 1, -12), h(l * 17 + 1, -13), h(l * 23 + 1, -22), h(l * 17 + 2, -34)]), 4.8, .7), R=4.2, luz=.02 * l); [c.l(H, [h(l * u + 1, v), h(l * (u + 1.2) + 1, v + 5)], 1.2, 1, dentro=H) for u, v in ((11, -16), (15.6, -17), (19, -21))]
    for l in (-1, 1): c.p(R, P(h(l * 9 + 1, -7), h(l * 19 + 1, -9 + 2 * l), h(l * 10 + 1, -1)), R=2.6, luz=-.1); c.p(AMBAR, [E(*h(l * 16 + 1, -5.4 + 2 * l), 1.7), ('-', E(*h(l * 16 + 1, -5.4 + 2 * l), .7))], R=1.5) if l > 0 else None
    c.p(R, B(h(-10, -7), h(-6, -14), h(2, -16), h(10, -14), h(13, -7), h(12, 1), h(7, 6), h(1, 7), h(-6, 4), h(-10, -1)), R=8, luz=.07)
    c.p(H, P(h(-1, 5.4), h(6.6, 5.4), h(4.4, 12.6)), R=2.6, luz=-.2)  # barba de chivo
    b = lambda u, v: h(3.4 + u, 2.4 + v); c.p(R5('1a0410 4a0a1a 9a1c28 ff6a30 ffd070'), B(b(-7, -1.8), b(0, -.6), b(8, -2), b(6.4, 1 + 3.4 * ab), b(.4, 1.6 + 4.6 * ab), b(-5.4, 1 + 3.2 * ab)), tono=1); ab > .8 and c.p(LAVA, E(*b(.6, 1 + 2.6 * ab), 3.4, 1.4 * ab), tono=2, linea=False, brilla=True)
    for u in (-4.6, -1.4, 2, 5.2): c.p(DIENTE, P(b(u - 1.4, -1.4), b(u + 1.4, -1.4), b(u, 1.6)), tono=3, linea=False)
    for u in (-5.4, 6.6): c.p(DIENTE, P(b(u - 1.5, 2.2 + 1.6 * ab), b(u + 1.5, 2.2 + 1.6 * ab), b(u, -4.4)), R=1.6)
    for l, u in ((-1, -2.4), (1, 7.6)): ojo_malo(c, h(u, -5.4), l, 4, AMBAR, ojos if ojos != 'grande' else 'furia', inc + cab, False)
    c.p(R, P(h(-8, -10.6), h(1.6, -6.4), h(3, -9.6), h(-5, -13)), tono=3, linea=False, dentro=R); c.p(R, P(h(3.8, -6.4), h(12, -11), h(9, -13), h(3, -9.6)), tono=3, linea=False, dentro=R)
    p, d = brazo(1, m1, R)
    if bola:  # bola de fuego que se agranda
        o = p + V(0, -9 * bola); c.p(LAVA, destello(*o, 15 * bola, 10 * bola, 9, fl * 3), R=9, luz=-.05, brilla=True); c.p(LAVA, E(*o, 7.6 * bola), tono=4, linea=False, brilla=True); c.p(AMBAR, E(*(o + V(-1, 1)), 4.6 * bola), tono=4, linea=False, brilla=True)
    elif fu and m != 'muerte': llama(p + V(0, -2), fu, 0)
    mano(1, p, d, R)
    if m == 'ataque' and i == 2: [c.p(LAVA, T(curva(p + V(5 - 3 * j, -3 + 2 * j), p + V(4 - 4 * j, -24 + 4 * j), p + V(-11 - 5 * j, -40 + 3 * j)), 2.4 - .4 * j, .4), tono=3 - j % 2, linea=False, brilla=True) for j in range(3)]; [c.p(LAVA, destello(*(p + V(9, 0)), 9, 3, 6, .3), tono=4, linea=False, brilla=True)]
    if m == 'golpe': gotas(c, LAVA, 6, s * 1.5, .45 + .3 * t, y - 10, .4, 3)
    if que: [c.p(LAVA, E(-22 + 44 * az(j), 20 - 46 * ((az(j, 1) + .2 * i) % 1), 1.5), tono=3, linea=False, brilla=True) for j in range(8)]


@enemigo(150, 124, filas=dict(FILAS, mover=(8, 8), muerte=(9, 14)))
def orbe_negro(c, s, t, m):  # meteorito con placas de roca sobre un núcleo de magma: la boca es la grieta entre dos placas
    R = R5('0e1218 2a323c 4c5866 7c8a98 bcc8d2'); L_ = R5('4a0614 c01c30 ff4a34 ff9a4a fff0b0'); F = R5('14101a 38323e 6a6270 a8a0ac f0ecf0'); H = R5('1e1418 5a463e a08a70 dcc69c fbf0d2')
    i = cuadro(t, m, dict(FILAS, mover=(8, 8), muerte=(9, 14))); X = y = inc = gi = 0; sep = .02; an = 1; ojos = 'normal'; ab = .12; luz = 0; esc = 1
    if m == 'mover': gi = t; y = 2.2 * onda(t); inc = .05 * onda(t, .2); sep = .03 + .025 * onda(t); ab = .14 + .06 * onda(t); luz = .1 * onda(t)
    elif m == 'ataque': X, y, inc, sep, an, ab, luz, esc = ((-5, 0, -.16, 0, .88, .02, -.2, .95), (2, -2, .02, .2, 1.16, .4, .3, 1.04), (8, 1, .22, .12, 1.2, .46, .3, 1.02), (3, 0, .06, .05, 1.04, .2, .1, 1))[i]; ojos = ('furia', 'furia', 'furia', 'normal')[i]; gi = .07 * i
    elif m == 'golpe': X, inc, sep, an, ab, luz = ((-6, -.2, .13, 1.08, .34, .3), (-3, -.08, .06, 1.03, .2, .1))[i]; ojos = 'cerrados'
    s_ = s * esc; q = lambda u, v: V(X, y) + rot((u * s_, v * s_), inc)
    def aro(del_, k=1., al=1.):  # cinturón de hierro con púas
        pt = lambda a, r=1.: V(X, y) + rot((s * 1.6 * an * r * cos(a), s * .5 * an * r * sin(a)), -.22 + inc * .5)
        rg = np.linspace(0 if del_ else pi, pi if del_ else TAU, 20); c.p(F, [C(pt(rg[j]), pt(rg[j + 1]), 2.8 if del_ else 2.1) for j in range(19)], R=2.4, luz=.05 if del_ else -.3); c.l(L_, [pt(a) + V(0, -.4) for a in rg], 1, 2 if del_ else 1, brilla=True)
        for j in range(12):
            a = (TAU * (j + gi * 2) / 12) % TAU
            if (sin(a) >= 0) != del_: continue
            p = pt(a); d = pt(a, 1.17) - p; d = d / max(1e-6, np.hypot(*d)); n_ = V(-d[1], d[0]); L = 8.4 if del_ else 6; c.p(F, P(p + n_ * 2.7, p + d * L, p - n_ * 2.7), R=2.4, luz=.1 if del_ else -.22)
    PL = [  # placas: (contorno, corrimiento de tono)
        ([(-.56, -.66), (-.5, -.14), (-.94, -.04), (-.99, -.26), (-.84, -.56), (-.66, -.76)], -.06), ([(-.97, .06), (-.52, -.03), (-.3, .26), (-.42, .62), (-.68, .74), (-.9, .42)], -.12), ([(-.36, .68), (-.06, .94), (.2, .99), (-.22, .99), (-.6, .82)], -.16),
        ([(-.5, -.76), (-.1, -.99), (.36, -.94), (.7, -.7), (.3, -.78), (-.28, -.68)], .1)]
    CARA = [(-.44, -.6), (-.24, -.6), (.3, -.7), (.76, -.62), (.94, -.3), (.99, .04), (.9, .2), (.5, .1), (.2, .16), (-.12, .1), (-.28, .2), (-.44, -.1)]; JAW = [(-.24, .34), (.1, .3), (.44, .32), (.9, .34), (.8, .62), (.5, .86), (.14, .95), (-.1, .84), (-.32, .6)]
    def placa(pts, o, lz=0, k=0, a=0., e=1., Q=R): cx = V(*np.mean(pts, axis=0)); g = lambda p: o + rot((V(*p) - cx) * s_ * e, a); f = P(*[g(p) for p in pts]); c.p(Q, f, R=7, tex=.2, luz=lz, o=tuple(o)); return g, cx
    if m == 'muerte' and i >= 2:  # revienta: las placas salen volando y el núcleo se apaga
        k = (i - 2) / 6; f = 1 - (1 - k) ** 2; r = s * (.95 - .95 * min(1, k * 1.2)); X = y = inc = 0; gi = .1 * i
        r > 2 and (c.p(L_, destello(0, 0, r * 1.5, r * .8, 9, k * 2), tono=2, linea=False, brilla=True), c.p(L_, E(0, 0, r * .82), tono=3, linea=False, brilla=True), c.p(L_, E(0, 0, r * .5), tono=4, linea=False, brilla=True))
        for j, (pts, lz) in enumerate(PL + [(CARA[:4] + [(.4, -.2), (-.1, -.1), (-.44, -.1)], .06), (CARA[4:9] + [(.4, -.2)], 0), (JAW[:4] + JAW[7:], -.04), (JAW[3:7], -.08)]):
            cx = V(*np.mean(pts, axis=0)); d = cx / max(.2, np.hypot(*cx)); o = cx * s_ + d * s * .82 * f * (.8 + .4 * az(j)) + V(0, 13 * k * k); e = 1 - .5 * k; k < .98 and placa(pts, o, lz, j, (az(j, 3) - .5) * 5 * k, e)
        for l in (-1, 1): o = V(l * (20 + 18 * f), -26 - 8 * f + 46 * k * k); a_ = l * 2.4 * k; g = lambda u, v: o + rot((u, v), a_); c.p(H, T(suave([g(l * -4, 6), g(l * 6, 3), g(l * 9, -6), g(l * 4, -16)]), 5, .7), R=4, luz=-.06)
        for j in range(10): a_ = TAU * j / 10 + .2; d = s * (.9 + .85 * f * (.7 + .5 * az(j, 5))); c.p(L_, E(cos(a_) * d, sin(a_) * d * .9 + 12 * k * k, 2.4 * (1 - .8 * k) + .3), tono=2 + j % 2, linea=False, brilla=True)
        return
    if m == 'muerte': sep = (.1, .22)[i]; ojos = ('grande', 'cruz')[i]; ab = .5; luz = .4; an = (1, 1.2)[i]
    aro(False)
    for l in (-1, 1): g = lambda u, v: q(l * .5, -.72) + V(0, 0) + rot((u, v), inc); c.p(H, T(suave([g(l * -2, 6), g(l * 11, -1), g(l * 17, -12), g(l * 9, -25)]), 6.2, .8), R=5, luz=-.04 + .06 * l); [c.l(H, [g(l * u, v), g(l * (u + 2.4), v + 6)], 1.3, 1, dentro=H) for u, v in ((5, -4.4), (9, -7.4), (12.4, -12))]
    c.p(L_, E(X, y, s_ * (.93 + sep * .5)), R=s_ * .9, luz=-.1 + luz, brilla=True)  # núcleo
    lj = lambda cx, k_=1.: q(*(cx + cx / max(.25, np.hypot(*cx)) * sep * k_))
    for j, (pts, lz) in enumerate(PL): placa(pts, lj(V(*np.mean(pts, axis=0)), 1.15), lz, j, inc)
    cj = V(*np.mean(JAW, axis=0)); gj, _ = placa(JAW, lj(cj) + rot((0, s_ * (ab - .1) * .6), inc), -.03, 5, inc + .1 * ab); cc = V(*np.mean(CARA, axis=0)); gc, _ = placa(CARA, lj(cc) - rot((0, s_ * (ab - .1) * .16), inc), .05, 6, inc - .06 * ab)
    # interior de la boca y dientes de piedra
    for j in range(5): u = -.02 + .2 * j; c.p(H, P(gc((u - .08, .1 + .05 * (j == 4))), gc((u + .08, .1 + .05 * (j > 2))), gc((u + .01, .27 + .03 * (j % 2)))), R=2, luz=.1); c.p(H, P(gj((u - .02, .33)), gj((u + .14, .33)), gj((u + .06, .18))), R=2, luz=-.05)
    for L in ([(-.36, -.44), (-.2, -.34), (-.26, -.2)], [(.7, -.5), (.78, -.36), (.72, -.22)]): c.l(L_, [gc(p) for p in L], 1.5, 2, brilla=True, dentro=R)
    for L in ([(-.14, .5), (.04, .58), (0, .78)], [(.6, .44), (.52, .6), (.6, .72)]): c.l(L_, [gj(p) for p in L], 1.5, 2, brilla=True, dentro=R)
    for l, u in ((-1, .1), (1, .62)):  # ojos hundidos
        e = gc((u, -.18))
        if ojos in ('cerrados', 'cruz'): cerrado(c, e, l, 6.4, ojos == 'cruz', inc, L_, 3)
        else:
            g = lambda a, b: e + rot((a * 7.4, b * 6.2), inc); c.p(INK, B(g(-1.05, -.2 + .3 * l), g(-.4, -.7), g(.5, -.72), g(1.05, -.2 - .3 * l), g(.7, .7), g(-.6, .72)), tono=0, linea=False, dentro=R); r = 1.25 if ojos == 'grande' else 1.12 if ojos == 'furia' else 1; c.p(L_, E(*(e + V(1, .6)), 4 * r, 3.7 * r), R=4, luz=.2, linea=False, brilla=True); c.p(L_, E(*(e + V(1.4, .4)), 1.8 * r), tono=4, linea=False, brilla=True)
    if ojos in ('normal', 'furia'): c.p(R, P(gc((-.22, -.52)), gc((.3, -.24)), gc((.36, -.4)), gc((-.1, -.64))), tono=3, linea=True); c.p(R, P(gc((.4, -.24)), gc((.94, -.46)), gc((.8, -.6)), gc((.38, -.4))), tono=3, linea=True)
    aro(True)
    if m == 'ataque' and i in (1, 2): [c.p(L_, destello(*(V(X, y) + pol(s * (1.25 + .3 * az(j, i)), TAU * j / 8 + .2 + i)), 3.6, 1.2, 4, j), tono=3, linea=False, brilla=True) for j in range(8)]
    if m == 'golpe':
        for j in range(6): a_ = -2.9 + .46 * j; p = V(X, y) + pol(s * 1.12 + 8 * t + 4 * az(j), a_); piedra(c, *p, 3 - t, 2.6 - t, R, j, j, n=6, grieta=False)


@enemigo(146, 140, filas=dict(FILAS, mover=(8, 10), ataque=(4, 9), muerte=(9, 13)))
def gargola(c, s, t, m):  # gárgola de catedral: piedra con musgo, melena tallada y runas; en picada junta las alas y saca las garras
    R0 = R5('161e2c 44546a 7a90a4 b2c6d0 eaf4f4'); M0 = R5('161a2c 343c5a 566488 8294b4 b8c8de'); Z = R5('1a1c20 4a4e54 80868c b0b6ba dfe4e6'); G = R5('16300e 3c7a22 6cb432 a8dc58 e4ffa0'); N = AMBAR; P0 = 25
    i = cuadro(t, m, dict(FILAS, mover=(8, 10), muerte=(9, 13))); X = y = inc = 0; a = cos(TAU * t); f = .12; ojos = 'normal'; ab = .3; g0, g1 = V(-9, 13), V(9, 15); b0, b1 = V(-13, 9), V(19, 6); cab = 0; pet = 0; g_ = 1.12
    if m == 'mover': baja = sin(TAU * t) > 0; f = .06 if baja else .5 * abs(sin(TAU * t)); y = 1 + 3.4 * sin(TAU * t); inc = .1; g0, g1 = V(-10 - 1.4 * onda(t, .1), 13 + 1.6 * onda(t, -.2)), V(6 - 1.4 * onda(t, .1), 15 + 1.6 * onda(t, -.25)); b0, b1 = V(-12, 10 + 1.4 * onda(t, -.2)), V(20, 6 + 1.6 * onda(t, -.15))
    elif m == 'ataque': X, y, inc, a, f, ab, cab = ((-5, -4, -.3, 1.15, .05, .3, .1), (4, 0, .62, .75, .62, 1.1, -.4), (8, 1, .72, .55, .82, 1.3, -.46), (3, 0, .16, -.3, .2, .6, 0))[i]; g0, g1, b0, b1 = ((V(-6, 15), V(8, 16), V(6, -20), V(18, -18)), (V(-22, 6), V(-14, 12), V(27, 2), V(30, 10)), (V(-24, 3), V(-16, 9), V(31, 5), V(34, 13)), (V(-10, 13), V(8, 15), V(10, 10), V(23, 8)))[i]; ojos = ('furia', 'furia', 'furia', 'normal')[i]
    elif m == 'golpe': X, y, inc, a, f, ab, cab = ((-6, -1, -.4, .85, .5, .9, -.2), (-3, 0, -.14, .2, .35, .5, 0))[i]; ojos = 'cerrados'; b0, b1 = ((V(-8, -10), V(22, -14)), (V(-12, 4), V(21, -4)))[i]
    else:  # se vuelve piedra muerta, cae y se hace pedazos
        pet = (0, .5, 1, 1, 1, 1, 1, 1, 1)[i]; X, y, inc, a, f, ab, cab = ((-4, -4, -.3, 1, .3, 1, -.2), (-2, -6, -.16, .8, .3, .9, 0), (0, 1, .1, .8, .3, .9, 0), (0, 8, .3, .8, .3, .9, 0))[min(i, 3)]; ojos = 'grande' if i == 0 else 'nada'
    R, M = [[mez(p, q_, pet) for p, q_ in zip(A, Z)] for A in (R0, M0)]
    if m == 'muerte' and i >= 4:
        k = (i - 4) / 4; u = min(1, k * 1.7); f_ = 1 - (1 - u) ** 2
        for j, (x, v, rx, ry, xf, a1) in enumerate(((-22, -8, 9, 5, -36, -1.6), (22, -8, 9, 5, 35, 1.8), (-13, -1, 7, 6, -22, -1), (13, 2, 7, 5.6, 22, 1.4), (-4, 6, 9, 7, -7, .6), (5, 10, 8, 6, 9, -.5), (-30, 0, 5, 3.4, -46, 2.4), (30, 2, 5, 3.4, 46, -2.6))): p = V(lerp(x, xf, f_), lerp(v + 4, P0 - ry * .7, u * u) - 9 * sin(pi * u) * (.5 + az(j))); piedra(c, *p, rx * 1.05, ry, R if j % 2 else M, j + 3, a1 * f_, grieta=j % 2 == 0)
        h = V(lerp(8, 13, f_), lerp(-4, P0 - 16, u * u) - 8 * sin(pi * u)); g = lambda a_, b_: h + rot((a_, b_), .5 * f_); [c.p(HUESO, T(suave([g(l * 5, -6), g(l * 10, -8), g(l * 12, -14)]) if l < 0 else [g(5, -6), g(9, -9)], 2.6, .8 if l < 0 else 2), R=2.4, luz=-.3) for l in (-1, 1)]
        c.p(R, B(g(-8, -2), g(-5, -8), g(3, -9), g(9, -5), g(10, 2), g(5, 6), g(-4, 6)), R=6, tex=.2); [c.p(INK, P(g(x_ - 2.4, -2.4 - l), g(x_ + 2.4, -2.4 + l), g(x_, .6)), tono=0, linea=False) for x_, l in ((0, -1), (6.4, 1))]; c.l(R, [g(-5, 3), g(-1, -1), g(-3, -7)], 1.3, 0, dentro=R); c.l(INK, [g(1, 3.4), g(4, 2.8), g(8, 3)], 1.6)
        for l in (-1, 1): [polvo(c, l * (14 + 13 * j), P0 + 1, min(1, k * 1.1 + .1 * j), l, n=3, r=6) for j in (0, 1)]
        return
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    for l in (-1, 1): ala2(c, R, M, *q(l * 7 - 3, -4), l, a - inc * l * .75, f, g_)
    b = onda(t, -.3) if m == 'mover' else .3; co = suave([q(-7, 11), q(-17, 17), q(-26, 13 + 3 * b), q(-29, 4 + 4 * b)]); c.p(R, T(co, 3, 1.3), R=2.6, tex=.12); e = co[-1]; c.p(R, P(e + V(-4.6, 2), e + V(-1, -7.4), e + V(4, 1.4)), R=2.4, luz=.06)
    def garra(p, d, n=3, L=5.4):
        e_ = math.atan2(d[1], d[0]); c.p(R, E(*p, 3.8, 3.4), R=3.4, tex=.1)
        for j in range(n): r = e_ + .55 * (j - (n - 1) / 2); c.p(HUESO, T([p + V(cos(r), sin(r)) * 2.2, p + V(cos(r), sin(r)) * (2.2 + L)], 1.4, .4), R=1.3, luz=.02 - .4 * pet)
    def miembro(h, p, l1, l2, dob, r1, r2, lz=0.):
        k_, p = ik(h, p, l1, l2, dob); c.p(R, C(h, k_, r1, r1 * .74), R=r1 * .8, tex=.16, luz=lz); c.p(R, C(k_, p, r1 * .72, r2), R=r2, tex=.16, luz=lz); d = p - k_; garra(p, d / max(1e-6, np.hypot(*d)))
    o = V(X, y); miembro(q(-6, 8), o + g0, 8, 8, 1, 5, 2.8, -.1); miembro(q(-8, -3), o + b0, 9, 9, 1, 4.6, 3, -.12)
    c.p(R, B(q(-12, -6), q(-4, -11), q(7, -11), q(13, -6), q(12, 4), q(6, 12), q(-5, 13), q(-11, 5)), R=9, tex=.24); c.l(R, [q(-4, 5), q(1, 6.6), q(6, 5)], 1.2, 1, dentro=R)
    for L in ([(-10, -5), (-6, 0), (-8, 5)], [(10, -8), (7, -4), (10, 0)]): c.l(N if not pet else R, [q(*p) for p in L], 1.5, 0 if pet else 3 if ojos == 'furia' else 2, brilla=not pet, dentro=[R, M])
    miembro(q(5, 9), o + g1, 8, 8, 1, 5.2, 2.8)
    # cabeza de león con melena tallada
    h = lambda u, v: q(5, -12) + rot((u, v), inc * .5 + cab)
    for j in range(7): a_ = 1.9 + .46 * j; p = h(8.4 * cos(a_) - 1, -3 + 8 * sin(a_)); d = V(cos(a_), sin(a_)); n_ = V(-d[1], d[0]); r = lambda z_: rot(z_, inc * .5 + cab); c.p(R, P(p + r(n_ * 3.6), p + r(d * 6.4), p - r(n_ * 3.6)), R=3, tex=.1, luz=-.08)
    for l in (-1, 1): c.p(HUESO, T(suave([h(l * 5 + 1, -9), h(l * 12 + 1, -11), h(l * 15 + 1, -18), h(l * 11 + 2, -25)]), 3.4, .6), R=3, luz=-.04 - .3 * pet)
    c.p(R, B(h(-8, -4), h(-5, -10), h(2, -12), h(8, -10), h(11, -5), h(13, 0), h(11, 4), h(4, 5.4), h(-4, 4), h(-8, 0)), R=7, tex=.16, luz=.08)
    bo = lambda u, v: h(6.4 + u, 2 + v); c.p(INK, B(bo(-6, -.6), bo(0, -.2), bo(5.4, -1), bo(4.6, 1 + 3.2 * ab), bo(0, 1.6 + 4 * ab), bo(-4.6, 1 + 2.8 * ab)), tono=0, linea=False)
    for u in (-3.8, 3.4): c.p(DIENTE if not pet else R, P(bo(u - 1.5, -.6), bo(u + 1.5, -.6), bo(u, 3.4)), tono=3, linea=False); c.p(DIENTE if not pet else R, P(bo(u + (1.6 if u < 0 else -3), 1.4 + 3 * ab), bo(u + (4 if u < 0 else -.6), 1.4 + 3 * ab), bo(u + (2.8 if u < 0 else -1.8), -.6 + 1.8 * ab)), tono=3, linea=False)
    c.p(R, B(h(4, -3), h(8, -4), h(12.4, -1.4), h(11, 1.6), h(5, 1.4)), R=3, luz=.18); c.p(INK, E(*h(10.6, -1.4), 1.8, 1.1), tono=0, linea=False)
    for l, u in ((-1, -1), (1, 7.6)):
        if ojos == 'nada': c.p(INK, P(h(u - 3, -6.4 - l), h(u + 3, -6.4 + l), h(u + l, -2.6)), tono=0, linea=False)
        else: ojo_malo(c, h(u, -4.8), l, 3.4, N, ojos if ojos != 'grande' else 'furia', inc * .5 + cab, False)
    c.p(R, P(h(-6, -9), h(2, -5.8), h(2.6, -8.6), h(-3, -11)), tono=3, linea=False, dentro=R); c.p(R, P(h(4, -5.8), h(11, -8.6), h(8, -11), h(3.4, -8.6)), tono=3, linea=False, dentro=R)
    if not pet: c.p(G, B(h(-8, -5), h(-5, -10.6), h(0, -12.6), h(3, -11), h(0, -9.4), h(-2, -6.6), h(-5, -7)), R=3, tex=.25); c.p(G, B(q(-13, -7), q(-7, -11), q(-2, -11), q(-5, -8), q(-7, -4), q(-10, -6)), R=3, tex=.25)
    miembro(q(10, -3), o + b1, 9, 9, -1, 4.8, 3.1, .04)
    if m == 'ataque' and i in (1, 2): [c.l(R0, [V(X, y) + V(-20 - 5 * j, -26 + 13 * j), V(X, y) + V(-40 - 4 * j + 5 * i, -34 + 13 * j)], 1.4, 4 if j == 1 else 3) for j in range(3)]
    if m == 'golpe':
        for j in range(6): a_ = -2.9 + .46 * j; p = V(X, y - 4) + pol(25 + 9 * t + 4 * az(j), a_); piedra(c, *p, 2.8 - t, 2.4 - t, R0, j, j, n=6, grieta=False)
    if m == 'muerte' and i in (1, 2, 3): [c.l(INK, [q(*p) for p in L], 1.3) for L in ([(-9, -7), (-3, -2), (-6, 4), (0, 9)], [(9, -8), (4, -3), (8, 3)])[:i]]
    if m == 'muerte' and i == 3: [polvo(c, l * 15, P0 + 1, .12, l) for l in (-1, 1)]
