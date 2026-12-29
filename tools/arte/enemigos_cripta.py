"""Cripta y los de apoyo: ojo, cristal, curandero, guardián, limo gigante y bomba."""
from enemigos import *
from enemigos import destello
from enemigos_pradera import polvo, SOMB
from enemigos_tardios import rayito

LUX = V(.49, -.87)
def cara_luz(d, b=0.): li = d[0] * LUX[0] + d[1] * LUX[1] + b; return 4 if li > .82 else 3 if li > .25 else 2 if li > -.45 else 1
def facetas(c, R, pts, k=.56, mira=(0, 0), brilla=False, tono=3, b=0.):
    """Gema tallada: bisel alrededor (cada cara con su luz) y una mesa al frente. Devuelve la mesa."""
    pts = [V(*p) for p in pts]; o = sum(pts) / len(pts) + V(*mira); q = [o + (p - o) * k for p in pts]; n = len(pts); c.p(R, P(*pts), tono=2, brilla=brilla)
    for i in range(n): j = (i + 1) % n; d = (pts[i] + pts[j]) / 2 - o; c.p(R, P(pts[i], pts[j], q[j], q[i]), tono=cara_luz(d / max(1e-6, np.hypot(*d)), b), linea=False, brilla=brilla)
    c.p(R, P(*q), tono=tono, linea=False, brilla=brilla); return q
def prisma(c, R, a, b, w, brilla=False, corte=.74, b_=0.):
    """Cristal alargado de a (base) a b (punta) con dos caras y filo claro."""
    a, b = V(*a), V(*b); d = b - a; L = max(1e-6, np.hypot(*d)); u = d / L; n = V(-u[1], u[0]); h = a + d * corte; n = n if n[0] < 0 else -n; e = n * -.24 * w
    c.p(R, P(a + n * w * .8, h + n * w, b, h - n * w, a - n * w * .8), tono=2, brilla=brilla); c.p(R, P(a + n * w * .8, h + n * w, b, h + e, a + e), tono=cara_luz(n, b_ + .1), linea=False, brilla=brilla); c.p(R, P(a + e, h + e, b, h - n * w, a - n * w * .8), tono=cara_luz(-n, b_), linea=False, brilla=brilla)
    w > 2.6 and c.l(R, [a + e + d * .2, h + e, b - d * .06], 1, 4, brilla=brilla)


@enemigo(104, 92, filas=dict(FILAS, mover=(8, 10), muerte=(8, 14)))
def ojo(c, s, t, m):  # ojo arrancado: párpados con pestañas de púa, nervios que nadan atrás con ojitos en la punta
    R = R5('36061e 8a1444 d8306e ff7ea4 ffd4de'); B_ = R5('6a3040 b88a94 f0dcd8 fff6f0 ffffff'); I = R5('4a2004 c06808 ffb81c ffe974 ffffd8'); P0 = 21
    i = cuadro(t, m, dict(FILAS, muerte=(8, 14))); X = y = inc = 0; w = h = 1; par = .22; iris = 1; pup = (.2, .62); mir = V(4.4, .6); fl = t; car = 0
    if m == 'mover': y = 2 * onda(t); w, h = 1 + .035 * onda(t * 2), 1 - .035 * onda(t * 2); inc = .06 * onda(t, .2); mir = V(4.6 + onda(t), 1.6 * onda(t, .3)); par = .95 if i == 5 else .5 if i in (4, 6) else .22
    elif m == 'ataque': X, y, inc, w, h, par, iris, pup, car = ((-3, 1, -.1, .94, .95, .5, .8, (.12, .5), 1), (5, -1, .08, 1.08, 1.08, -.05, 1.3, (.5, .8), 2), (-3, 0, -.06, .97, 1.04, 0, 1.2, (.34, .7), 0), (0, 0, 0, 1, 1, .2, 1, (.2, .62), 0))[i]; fl = .2 * i; mir = V(6, .4)
    elif m == 'golpe': X, inc, w, h, par = ((-5, -.24, .88, 1.08, .5), (-2, -.08, 1.06, .95, .62))[i]; fl = .4 * i; iris, pup, mir = .74, (.14, .34), V(1.5, 2.4)
    q = lambda u, v: V(X, y) + rot((u * w * s, v * h * s), inc)
    def nervio(j, k=1., caida=0):
        a = pi * .66 + j * pi * .68 / 5; o = 3.4 * onda(fl, j * .19); n = V(-sin(a), cos(a)); L = (1.72, 1.98, 1.84, 2.0, 1.86, 1.66)[j] * k; b = V(X, y) + rot(V(cos(a), sin(a)) * s, inc); p0, p1, p2 = b * 1 - rot(V(cos(a), sin(a)) * 4, inc), V(X, y) + pol(s * (1 + L) / 2, a) + n * o, V(X, y) + pol(s * L, a) - n * o * 1.5 + V(-1.5, caida)
        c.p(R, T(curva(p0, p1, p2), 3, 1.2), R=2.6, luz=-.08)
        if j in (1, 3, 4): c.p(B_, E(*p2, 3.3), R=3, luz=.1); c.p(I, E(*(p2 + V(.9, 0)), 1.7), tono=2, linea=False, brilla=True); c.d(*(p2 + V(.8, -.5)), INK[0], 1, 2)
        else: c.p(R, E(*p2, 2), R=2, luz=.2)
    if m == 'muerte' and i >= 2:  # revienta y queda la piel desinflada
        k = (i - 2) / 5; a_ = min(1, .55 + k * .9); c.p(R, B((-26 * a_, P0), (-15 * a_, P0 - 5 + 2 * k), (0, P0 - 7 + 3 * k), (16 * a_, P0 - 5 + 2 * k), (27 * a_, P0), (14 * a_, P0 + 3.4), (-13 * a_, P0 + 3.4)), R=5, luz=.0); c.p(B_, B((-15 * a_, P0 - 1), (-3, P0 - 4 + 1.6 * k), (12 * a_, P0 - 1.6), (3, P0 + 1)), R=3, linea=False, dentro=R, luz=-.05)
        for j in range(3): c.p(R, T(suave([(-12 + 3 * j, P0 - 3), (-24 - 4 * j, P0 - 5 + 3 * j), (-33 - 2 * j, P0 - 1 + 1.6 * j)]), 2.4, 1), R=2.2, luz=-.1); j < 2 and (c.p(B_, E(-34 - 3 * j, P0 - 1.6 + 2 * j, 2.8), R=2.6), c.d(-34 - 3 * j, P0 - 2 + 2 * j, INK[0], 1, 1))
        if i < 5: c.p(B_, destello(0, 2, s * (1.5 - .3 * (i - 2)), s * .7 * (1 - .28 * (i - 2)), 8, .3 * i), tono=4 if i == 2 else 3, linea=False, brilla=i == 2)
        gotas(c, R, 9, s * 2.2, .22 + .78 * k, 0, 1.1, 2)
        u = min(1, k * 1.5); p = V(3 + 16 * u, lerp(-4, P0 - 3, u * u) - 16 * sin(pi * u)); f = max(.34, abs(cos(4.6 * u + .4)) if u < 1 else .34); c.p(I, E(*p, 7.4, 7.4 * f), R=5, luz=.05, brilla=i < 4); c.p(INK, E(*p, 2.4, 5 * f), tono=0, linea=False); c.d(p[0] - 3, p[1] - 2.4 * f, (255, 255, 255), 2, 1)
        return
    if m == 'muerte': w, h, par, iris, pup = ((.95, .95, -.1, .7, (.1, .3)), (1.22, 1.18, -.12, .5, (.1, .2)))[i]; X = (-1, 1)[i]; mir = V(2, 0)
    for j in (0, 5, 1, 4, 2, 3): nervio(j)
    c.p(B_, E(*q(0, 0), s * w, s * h, inc), R=s * .95)
    for a in (2.5, 3.1, 3.7, 4.4, 1.9): c.l(ROJO, [q(.97 * cos(a), .97 * sin(a)), q(.76 * cos(a + .13), .76 * sin(a + .13)), q(.58 * cos(a - .06), .58 * sin(a - .06))] + ([q(.4 * cos(a + .1), .4 * sin(a + .1))] if m in ('golpe', 'muerte') else []), 1.2, 2, dentro=B_)
    e = q(0, 0) + mir; r = s * .56 * iris
    c.p(I, E(*e, r, r * 1.04), R=r, brilla=True, linea=False, dentro=B_); [c.l(I, [e + pol(r * .5, a), e + pol(r * .92, a)], 1, 1 if j % 2 else 4, dentro=I, brilla=True) for j, a in enumerate(np.linspace(0, TAU, 15)[:-1])]; c.l(I, [e + V(r * cos(a), r * 1.04 * sin(a)) for a in np.linspace(0, TAU, 26)], 1.2, 0, dentro=[I, B_])
    c.p(INK, B(e + V(0, -r * pup[1] * 1.3), e + V(r * pup[0] * 1.3, 0), e + V(0, r * pup[1] * 1.3), e + V(-r * pup[0] * 1.3, 0)), tono=0, linea=False, dentro=I); c.p(BLANCO, E(*(e + V(-r * .42, -r * .5)), 2.2, 1.8), tono=4, linea=False, dentro=[I, INK, B_])
    if car == 2: c.p(I, destello(*e, r * 1.15, r * .34, 4, .4), tono=4, linea=False, brilla=True)
    # párpados
    su = lambda u: lerp(-.62, .06, par) + .34 * (1 - u * u) * (.1 - par * .3) * -1 + .16 * u * (1 - par); ba = lambda u: lerp(.8, .08, max(0, par) ** 1.4) - .2 * (1 - u * u) * (par < .5)
    U = np.linspace(-1.05, 1.05, 13); arco = lambda sg: [q(1.1 * cos(a), 1.1 * sin(a) * sg) for a in np.linspace(pi * .97, pi * .03, 15)]
    c.p(R, P(*[q(1.1 * cos(a), -1.12 * sin(a)) for a in np.linspace(pi, 0, 18)], *[q(u, su(u)) for u in U[::-1]]), R=5, luz=.04, tex=.06)
    c.p(R, P(*[q(1.08 * cos(a), 1.1 * sin(a)) for a in np.linspace(pi, 0, 18)], *[q(u, max(ba(u), su(u) + .02)) for u in U[::-1]]), R=4, luz=-.14, tex=.06)
    if par < .8: c.l(R, [q(u, su(u) - .02) for u in U], 1.6, 0)
    c.l(R, [q(u, su(u) - .2 - .06 * (1 - u * u)) for u in U[2:-2]], 1.2, 1, dentro=R); c.p(R, B(q(-.62, -.76), q(-.2, -.98), q(.2, -.96), q(-.2, -.84), q(-.5, -.66)), tono=4, linea=False, dentro=R)
    if par >= .8: c.l(R, [q(u, .1 + .2 * (1 - u * u)) for u in U], 2, 0); [c.l(R, [q(u, .14 + .2 * (1 - u * u)), q(u * 1.14 + .03, .38 + .2 * (1 - u * u))], 1.3, 0) for u in (-.72, -.4, -.05, .3, .64)]
    for u in (-.55, -.15, .28, .7): b = q(u, su(u) - .03); d = rot(V(u * .8 + .2, -1), inc); d = d / np.hypot(*d); n_ = V(-d[1], d[0]); o = q(u * 1.02, -1.06 + .28 * u * u); c.p(R, P(o + n_ * 2, o + d * 6.4, o - n_ * 2), R=2, luz=-.16)
    if car == 1: [c.p(I, E(*(e + pol(s * (1.35 - .35 * az(j)), TAU * j / 7 + .3)), 1.5), tono=3, linea=False, brilla=True) for j in range(7)]
    if m == 'golpe': gotas(c, HIELO, 5, s * 1.7, .4 + .35 * t, y - 2, .8, 3)


@enemigo(124, 120, filas=dict(FILAS, mover=(8, 8), muerte=(9, 14)))
def cristal(c, s, t, m):  # elemental de cristal: gema tallada con cara, corona de prismas y dos puños que flotan
    R = R5('0a3458 1f7cb4 44c8ec a6f2fc ffffff'); D = R5('0c1c30 24405e 42688a 7098b4 b4d4e4'); V_ = R5('200a4a 5226a8 8e5cf0 c8a8ff f4ecff'); P0 = 30
    i = cuadro(t, m, dict(FILAS, mover=(8, 8), muerte=(9, 14))); X = y = inc = 0; m0, m1 = V(-29, 8), V(30, 6); ojos = 'normal'; cre = 1; ab = .1; gir = 0; br = False
    if m == 'mover': gir = t; y = 2 * onda(t); inc = .04 * onda(t, .2); m0, m1 = V(-29, 8 + 3.4 * onda(t, .3)), V(30, 6 + 3.4 * onda(t, .8)); cre = 1 + .05 * onda(t)
    elif m == 'ataque': X, y, inc, m0, m1, cre, ab = ((-5, 0, -.14, V(-26, -24), V(16, -36), .9, .1), (4, -1, .1, V(-24, 2), V(44, -8), 1.15, .5), (7, 2, .17, V(20, 19), V(43, 20), 1.24, .7), (3, 0, .05, V(-20, 10), V(36, 10), 1.05, .2))[i]; ojos = ('furia', 'furia', 'furia', 'normal')[i]; gir = .08 * i; br = i in (1, 2)
    elif m == 'golpe': X, inc, m0, m1, cre, ab = ((-5, -.2, V(-36, -4), V(24, -12), .84, .5), (-2, -.07, V(-32, 4), V(28, 0), .95, .3))[i]; ojos = 'cerrados'; gir = .1 * i
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    CUE = [(-18, -5), (-10, -17), (6, -19), (18, -8), (17, 7), (6, 20), (-9, 17), (-18, 7)]
    CO = [(-2.72, 23, 5), (-.42, 22, 5), (-2.2, 30, 6.4), (-.92, 29, 6.2), (-1.6, 37, 8)]
    if m == 'muerte' and i >= 2:  # estalla en astillas que quedan clavadas en el piso
        k = (i - 2) / 6; u = min(1, k * 1.45); f = 1 - (1 - u) ** 2
        if i < 5: c.p(R, destello(0, -2, s * (1.7 - .42 * (i - 2)), s * .5, 8, .3 * i), tono=4, linea=False, brilla=True)
        for j in range(14):
            v = max(0, min(1, k * 1.6 - .34 * az(j, 8))); f = 1 - (1 - v) ** 2; a = -pi / 2 + (j - 6.5) * .43; r0 = 5 + 15 * az(j, 1); xf = (j - 6.5) * 6.4 + 9 * (az(j) - .5); L = 6 + 11 * az(j, 2) ** 1.6; p = V(lerp(cos(a) * r0, xf, f), lerp(sin(a) * r0, P0 - 1 - 3 * az(j, 5), v * v) - (5 + 30 * az(j, 3)) * sin(pi * v)); e = lerp(a, -pi / 2 + (az(j, 4) - .5) * 2.2, f) + (1 - v) * 6 * (az(j, 6) - .5); d = V(cos(e), sin(e)) * L / 2; prisma(c, V_ if j % 4 == 1 else R, p - d * (.5 if v >= 1 else 1), p + d, 1.8 + 2.8 * az(j, 7), brilla=v < .5)
        if i > 4: [c.p(R, destello(-22 + 15 * j, P0 - 10 - 8 * az(j, i), 3, .8, 4), tono=4, linea=False, brilla=True) for j in range(4) if (i + j) % 2]
        return
    if m == 'muerte': ojos = ('grande', 'cruz')[i]; X = (-3, 1)[i]; cre = (1.05, 1.2)[i]; ab = .5; m0, m1 = ((V(-33, -2), V(33, -6)), (V(-36, 6), V(36, 2)))[i]; br = i == 1
    def orbita(del_):
        for j in range(4):
            a = TAU * (gir + j / 4) % TAU
            if (sin(a) >= 0) == del_: p = V(X + cos(a) * 35, y + 13 + sin(a) * 9); prisma(c, V_, p + V(0, 4.6), p + V(1, -6), 2.8, True)
    orbita(False)
    def puno(l, p, lz):
        p = V(X * .4, y * .6) + p; g = lambda u, v: p + rot((u, v), .16 * l + inc); [prisma(c, R, g(l * u * .6, -2), g(l * (u + 1), -12.6 + abs(u)), 3, b_=lz) for u in (-5, 0, 5)]; qm = facetas(c, R, [g(-9, -4), g(-4, -8), g(5, -7.6), g(9, -2), g(7, 6), g(-1, 9), g(-8, 5)], .54, (1, 0), b=lz); c.l(R, [g(-3, 0), g(3.6, .8)], 1.2, 1)
    puno(-1, m0, -.28)
    for a, L, w_ in CO: a += inc; o = q(0, -3); d = V(cos(a), sin(a)); prisma(c, V_ if w_ == 6.4 else R, o + d * 7, o + d * L * cre, w_, brilla=br, b_=-.06)
    for x, L, w_ in ((-7, 13, 4), (8, 12, 3.8), (1, 18, 5)): prisma(c, D, q(x, 10), q(x * .9, 13 + L), w_)
    me = facetas(c, R, [q(*p) for p in CUE], .66, (1.6, .4), b=-.04)
    # cara tallada en la mesa: cuencas, brillo y grieta por boca
    c.p(R, P(q(-9, -8), q(-1, -11), q(-7, -1)), tono=4, linea=False)
    for l, u in ((-1, -3), (1, 8.4)):
        e = q(u, -2.4)
        if ojos in ('cerrados', 'cruz'): cerrado(c, e, l, 4, ojos == 'cruz', inc)
        else:
            g = lambda a, b: e + rot((a * 4.6, b * 3.8), inc); c.p(D, P(g(-1, -.2 - .5 * (l > 0)), g(1, -.2 - .5 * (l < 0)) if False else g(1, -.7 if l > 0 else .1), g(.7, .8), g(-.7, .8), g(-1, .1 if l > 0 else -.7)), tono=0); r = 1.3 if ojos == 'grande' else 1.15 if ojos == 'furia' else 1; c.p(ROJO, E(*(e + V(.6, .5)), 2.3 * r, 1.9 * r), tono=3, linea=False, brilla=True); c.d(*(e + V(.6, 0)), ROJO[4], 1, 1, True)
    if ojos in ('normal', 'furia'): c.p(R, P(q(-9, -7.4), q(2, -3.4), q(2.8, -6.4), q(-6, -10)), tono=2); c.p(R, P(q(3.6, -3.4), q(14, -8), q(11, -10.4), q(2.8, -6.4)), tono=2)
    z = 1 + 5 * ab; c.p(D, P(q(-4, 6), q(-1, 7.4), q(2, 5.8), q(5, 7.4), q(8, 5.8), q(11.4, 6.4), q(9, 7 + z), q(6, 6.4 + z), q(3, 8 + z), q(0, 6.4 + z), q(-2.4, 7.6 + z * .7)), tono=0); ab > .4 and c.p(ROJO, E(*q(3.6, 7 + z * .55), 3.6, z * .24), tono=2, linea=False, brilla=True)
    c.l(R, [q(-15, -3), q(-11, 2), q(-13, 9)], 1.2, 4)
    if m in ('golpe', 'muerte'): [c.l(D, [q(*p) for p in L], 1.4) for L in ([(-6, -19), (-9, -11), (-4, -6), (-9, 1)], [(16, -8), (11, -5), (14, 2), (9, 8)])]
    puno(1, m1, .06); orbita(True)
    if m == 'ataque' and i == 2:
        for j in range(5): x = 14 + 9 * j; prisma(c, R, (x, P0 + 2), (x + (j - 2) * 2.6, P0 - (9, 15, 19, 14, 8)[j]), 3.4, True)
    if m == 'golpe':
        for j in range(6): a = -2.8 + .46 * j; p = V(X, y - 4) + pol(25 + 10 * t + 4 * az(j), a); d = pol(3.6 - t, a + j); prisma(c, R, p - d, p + d, 1.8, True)


@enemigo(116, 116, filas=dict(FILAS, mover=(8, 10), muerte=(9, 13)))
def curandero(c, s, t, m):  # chamán con cornamenta: máscara tallada, capa de hojas y bastón con una gota de savia; lo levanta al curar
    R = R5('0e2a1c 226a3e 3fa05a 86d47c dcffb0'); D = R5('0e2418 1c4a34 2e6e4a 4f9a62 9ad08a'); H = R5('2a160c 5e3a20 946238 c89860 f2d8a0'); S_ = R5('0a4a26 22a850 5cf080 c0ffb8 ffffff'); PI = R5('2a1218 6a3a34 a06450 d09a78 f4d4b0'); P0 = 24
    i = cuadro(t, m, dict(FILAS, mover=(8, 10), muerte=(9, 13))); X = y = inc = 0; z = [0, 0]; dz = [0, 0]; mb = V(24, 5); ab_ = .06; cur = 0; ojos = 'normal'; fl = t; m0 = V(-15, 7)
    if m == 'mover':
        for j in (0, 1): u = (t + .5 * j) % 1; k = (u - .5) * 2; dz[j] = 6 - 24 * u if u < .5 else -6 + 12 * k; z[j] = 0 if u < .5 else 4.4 * sin(pi * k)
        y = -1.5 * abs(onda(t, .1)); inc = .05 + .03 * onda(t); mb = V(24 + 1.4 * onda(t), 5 - 1.4 * onda(t, .2)); ab_ = .06 + .05 * onda(t); m0 = V(-15 - 2 * onda(t), 7 + onda(t, .2))
    elif m == 'ataque': X, y, inc, mb, ab_, cur, m0 = ((-2, 2, -.08, V(20, 9), .16, 0, V(-15, 9)), (1, -3, .02, V(20, -10), .08, 1, V(-20, -10)), (1, -3.4, .03, V(20, -11), .1, 2, V(-21, -13)), (0, 0, 0, V(23, 1), .06, 0, V(-16, 4)))[i]; fl = .2 * i; ojos = ('normal', 'furia', 'furia', 'normal')[i]
    elif m == 'golpe': X, y, inc, mb, ab_, m0 = ((-5, 0, -.26, V(21, -4), .34, V(-22, -8)), (-2, 0, -.09, V(23, 2), .18, V(-18, 2)))[i]; ojos = 'cerrados'; fl = .4 * i
    q = lambda u, v: V(X, y) + rot((u, v - 10), inc) + V(0, 10)
    def baston(p, a, luz=1.):
        g = lambda u, v: p + rot((u, v), a); c.p(H, T(suave([g(-1, 20), g(.6, 8), g(-.6, -4), g(.8, -16)]), 1.9, 1.7), R=1.9, luz=.05); c.p(H, T(suave([g(.8, -15), g(7.4, -20), g(7, -29), g(-.6, -31)]), 2.1, .8), R=2, luz=.05); c.p(H, T(suave([g(.6, -15), g(-6, -19), g(-7, -25)]), 1.8, .8), R=1.8, luz=-.05)
        for u, v, e in ((-7.6, -26, 2.2), (6.6, -18, .2)): L_ = lambda a_, b_: g(u, v) + rot((a_, b_), e + a); c.p(R, B(L_(0, 0), L_(3, -2), L_(7, 0), L_(3, 2)), R=2, luz=.1)
        o = g(0, -23); r = 4.2 * luz; luz and (c.p(S_, B(o + V(0, -r * 1.5), o + V(r * .9, -r * .1), o + V(r * .7, r * .8), o + V(0, r * 1.15), o + V(-r * .7, r * .8), o + V(-r * .9, -r * .1)), R=r, luz=.1, brilla=True), c.p(S_, E(*(o + V(-1.2, -.4)), r * .3), tono=4, linea=False, brilla=True)); return o
    def asta(l, g):  # cornamenta con hojitas
        b = g(l * 5, -16); c.p(H, T(suave([b, g(l * 12, -21), g(l * 14, -30), g(l * 11, -37)]), 2.4, .8), R=2.2, luz=.04 * l)
        for u, v, u2, v2 in ((12, -22, 20, -25), (14, -28.6, 21, -33), (13, -32, 6, -36)): c.p(H, T([g(l * u, v), g(l * (u + u2) / 2, (v + v2) / 2 + 1), g(l * u2, v2)], 1.6, .6), R=1.5, luz=.02)
        for u, v in ((20, -25), (11, -37)): o = g(l * u, v); c.p(R, B(o, o + V(l * 2, -3.4), o + V(l * 5, -4), o + V(l * 3.4, -.4)), R=2, luz=.1)
    def mascara(g, esc=1.):
        for l in (-1, 1): asta(l, g)
        for j, (a, L) in enumerate(((-2.2, 9), (-1.86, 12), (-1.28, 12), (-.94, 9))): b = g(6 * cos(a), -15); p = b + (g(cos(a) * L, -15 + sin(a) * L) - g(0, -15)); c.p((ROJO, AMBAR)[j % 2], T([b, (b + p) / 2, p], 2.5, .8), R=2, luz=-.05)
        c.p(HUESO, B(g(-10, -14), g(-4, -18.6), g(4, -18.6), g(10.4, -14), g(10.6, -5), g(7, 3), g(2, 6.6), g(-3, 5), g(-8.6, -2)), R=8, luz=.02, tex=.04)
        for L_ in ([(-6, -15), (-1, -13.4)], [(9, -15), (4, -13.4)]): c.l(ROJO, [g(*p) for p in L_], 1.7, 2)
        c.p(ROJO, P(g(1.6, -17.6), g(3.4, -14.6), g(1.6, -11.8), g(-.2, -14.6)), tono=2, linea=False); c.l(HUESO, [g(1.4, -9), g(2.6, -3.6), g(.2, -2.6)], 1.3, 1); c.l(HUESO, [g(-8.4, -6), g(-6.4, -1)], 1.2, 1); [c.d(*g(u, v), ROJO[2], 2, 1) for u, v in ((-6, .6), (7, .6))]
        for l, u in ((-1, -3.2), (1, 6)):
            if ojos in ('cerrados', 'cruz'): cerrado(c, g(u, -8), l, 3, ojos == 'cruz')
            else: r = 1.25 if ojos == 'grande' else 1; c.p(INK, E(*g(u, -8), 3.1 * r, 3.5 * r), tono=0, linea=False); c.p(S_, E(*g(u + .7, -7.6), (1.8 if ojos == 'furia' else 1.4) * r), tono=3, linea=False, brilla=True)
        c.p(INK, B(g(-3, 1), g(1.4, .2), g(5.8, 1), g(4, 3.8), g(1.4, 4.4), g(-1.4, 3.6)), tono=0, linea=False); [c.p(DIENTE, P(g(u - 1, .8), g(u + 1, .8), g(u, 3)), tono=3, linea=False) for u in (-1, 1.6, 4)]
    if m == 'muerte':  # la capa se vacía, la máscara cae y el bastón se apaga
        if i < 2: X, y, inc = ((-4, -2, -.2), (-1, 3, .06))[i]; ojos = ('grande', 'cruz')[i]; mb, ab_, m0 = ((V(22, -8), .4, V(-22, -10)), (V(25, 3), .36, V(-18, 8)))[i]
        else:
            k = (i - 2) / 6; u = min(1, k * 1.5); w = lerp(16, 24, u); h = lerp(24, 5, u ** .7); ojos = 'cruz'
            c.p(D, B((-w, P0 + 1), (-w * .8, P0 - h * .5), (-w * .3, P0 - h), (w * .3, P0 - h * .94), (w * .8, P0 - h * .46), (w, P0 + 1), (0, P0 + 3)), R=7, tex=.1); [c.p(R, B((-w * .8 + w * .32 * j, P0 - h * .2 - h * .5 * az(j)), (-w * .8 + w * .32 * j + 5, P0 - h * .2 - h * .5 * az(j) - 3), (-w * .8 + w * .32 * j + 9, P0 - h * .1 - h * .4 * az(j) + 1), (-w * .8 + w * .32 * j + 4, P0 - h * .1 - h * .4 * az(j) + 2)), R=2.4, luz=.05) for j in range(5)]
            a = lerp(.5, 1.62, min(1, u * 1.3)); p = V(24 + 6 * u, lerp(4, P0 - 3, u * u)); baston(p, a, max(0, 1 - u * 1.2))
            ym = lerp(-6, P0 - 9, u * u) - 13 * sin(pi * u); a = -.7 * u; g = lambda a_, b_: V(-6 - 6 * u, ym) + rot((a_ * .96, b_ * .96 + 6), a); mascara(g)
            for j in range(7): v = (k * 1.1 + az(j)) % 1; p = V(-24 + 48 * az(j, 1) + 5 * sin(v * 8 + j), P0 - 6 - 36 * v); e = v * 7 + j; L_ = lambda a_, b_: p + rot((a_, b_), e); c.p(R if j % 2 else S_, B(L_(-3.4, 0), L_(0, -1.8), L_(3.4, 0), L_(0, 1.8)), R=1.8, luz=.1, brilla=j % 2 == 0)
            return
    for j, Q in ((0, 1), (1, 1)):  # pies descalzos con tobilleras
        l = -1 if j == 0 else 1; p = V(X * .4 + l * 5 + 1 + dz[j], P0 - 2 - z[j]); c.p(PI, [C(q(l * 4.6, 12), p + V(-.6, -2), 2.6, 2), C(p, p + V(4, .4), 2.2, 1.8)], R=2.2, luz=-.12 if j == 0 else .02); c.p(AMBAR, C(p + V(-2, -3.2), p + V(1.4, -3.2), 1), R=1, luz=-.1)
    a0 = q(-9, -1); p0 = V(X, y) + m0; c.p(PI, T(curva(a0, (a0 + p0) / 2 + V(-3, 3), p0), 2.8, 2.2), R=2.6, luz=-.1)
    g = lambda u, v: p0 + rot((u, v), -.5 + .16 * onda(fl)); c.p(H, C(g(0, 3), g(0, -5), 1.1), R=1.2); c.p(R5('2a160c 8a4a1c d08a34 f0c070 fff0c8'), E(*g(0, -8.6), 3.8, 4.4), R=3.6); c.l(ROJO, [g(-3.4, -8), g(3.4, -8)], 1.4, 2)  # sonajero
    # capa de hojas en tres hileras
    n = onda(fl, .1); c.p(D, B(q(-9, -7), q(-15, 6), q(-18 - n, 19), q(-9, 17), q(0, 20 + .6 * n), q(8, 17), q(17 - n, 19), q(14, 5), q(8, -7)), R=9, tex=.06)
    for f_, (v, an, k0) in enumerate(((13, 16, 6), (6.6, 13.6, 5), (.4, 11, 5))):
        for j in range(k0): u = -an + 2 * an * j / (k0 - 1); o = q(u * .82, v - 4); d = V(u * .16 + .5 * onda(fl, j * .13 + f_ * .2), 7.6 + (j % 2)); n_ = V(3.4, 0); c.p(R, B(o - n_, o + n_, o + d * .62 + n_ * .8, o + d, o + d * .62 - n_ * .8), R=3, luz=.05 * f_ - .06); c.l(R, [o + V(0, 1), o + d * .84], 1, 1, dentro=R)
    for j in range(6): p = q(-8 + 3.3 * j, 1.6 + 3 * sin(pi * (j + .5) / 6)); c.p(DIENTE if j % 2 else S_, E(*p, 1.6, 1.9), R=1.4, luz=.1, brilla=j % 2 == 0)
    o = None; pm = V(X, y) + mb; b_ = ab_ + inc
    mascara(lambda u, v: q(1 + u, -10 + v))
    luz = 1 if not cur else 1.5; o = baston(pm, b_, luz); a1 = q(9, 0); c.p(PI, T(curva(a1, (a1 + pm) / 2 + V(1, 4), pm), 2.9, 2.4), R=2.6, luz=.05); c.p(PI, E(*pm, 2.9), R=2.6, luz=.12)
    if cur:  # pulso de savia con hojas y cruces
        r = (12, 19)[cur - 1]; c.l(S_, [o + pol(r, a) for a in np.linspace(0, TAU, 28)], 1.6, 3, brilla=True); [c.p(S_, destello(*(o + pol(r, TAU * j / 8 + .2 * cur)), 3.4, 1, 4, 0), tono=4, linea=False, brilla=True) for j in range(0, 8, 2)]
        for j in range(4): p = V(X, y) + V((-26, -14, 6, 30)[j], (0, 12, 15, 8)[j] - 6 * cur); c.l(S_, [p + V(-2.4, 0), p + V(2.4, 0)], 1.8, 3, brilla=True); c.l(S_, [p + V(0, -2.4), p + V(0, 2.4)], 1.8, 3, brilla=True)
    if m == 'golpe':
        for j in range(6): a = -2.8 + .5 * j; p = V(X, y - 2) + pol(22 + 9 * t + 4 * az(j), a); e = a + j; L_ = lambda a_, b_: p + rot((a_, b_), e); c.p(R, B(L_(-3, 0), L_(0, -1.6), L_(3, 0), L_(0, 1.6)), R=1.8, luz=.1)


@enemigo(140, 128, filas=dict(FILAS, mover=(8, 9), ataque=(4, 10), muerte=(9, 13)))
def guardian(c, s, t, m):  # armadura embrujada: sin nadie adentro, ojos de fuego azul, lanza y un escudo torre que usa para embestir
    A = R5('141c2c 40506c 7c90b0 b8cade f4f9ff'); O = R5('4a2a08 a8701a e8b03a ffdf7a fff8d0'); Z = R5('0f3f8a 2a78dc 62b4ff b8e2ff ffffff'); K = R5('2a0614 6a1030 a82444 d8506a f8a0a8'); E_c = R5('0e1a3c 24407e 3a68b8 6c9ce0 c0dcff'); H = R5('2a160c 5e3a20 946238 c89860 f2d8a0'); P0 = 30
    i = cuadro(t, m, dict(FILAS, mover=(8, 9), muerte=(9, 13))); X = y = inc = 0; z = [V(-8, P0), V(8, P0)]; es = V(19, 4); ei = .02; la = V(-15, 2); li = -.1; luz = 1; fl = t; cab = 0; ojos = 1
    if m == 'mover':
        for j in (0, 1): u = (t + .5 * j) % 1; k = (u - .5) * 2; z[j] = V(1 + (10 - 40 * u if u < .5 else -10 + 20 * k), P0 - (0 if u < .5 else 6 * sin(pi * k)))
        y = -1.7 * abs(onda(t, .06)); inc = .05 + .025 * onda(t); es = V(19 + 1.2 * onda(t, .1), 4 + 1.2 * onda(t * 2, .2)); la = V(-15 - 1.4 * onda(t), 2 + onda(t)); li = -.1 + .04 * onda(t)
    elif m == 'ataque': X, y, inc, es, ei, la, li, luz, cab = ((-6, 1, -.16, V(9, 5), -.12, V(-19, -2), -.34, 1.3, .04), (5, 0, .2, V(32, 0), .1, V(-9, 0), .3, 2, -.05), (9, 1, .26, V(36, 1), .16, V(-8, 2), .42, 2.4, -.08), (3, 0, .08, V(24, 3), .04, V(-13, 2), .06, 1.2, 0))[i]; z = (([V(-15, P0), V(10, P0)], [V(-14, P0), V(17, P0)], [V(-13, P0), V(20, P0)], [V(-10, P0), V(12, P0)]))[i]; fl = .25 * i; ojos = 1.4 if i in (1, 2) else 1
    elif m == 'golpe': X, y, inc, es, ei, la, li, cab = ((-6, 0, -.17, V(10, 1), -.2, V(-20, 0), -.3, -.16), (-3, 0, -.06, V(15, 3), -.08, V(-17, 2), -.18, -.05))[i]; z = [V(-13, P0), V(9, P0)]; fl = .4 * i; ojos = 0; luz = 1.8 - .5 * i
    q = lambda u, v: V(X, y + 14) + rot((u, v - 14), inc)
    def lanza(p, a):
        g = lambda u, v: p + rot((u, v), a); c.p(H, C(g(0, 27), g(0, -34), 1.5), R=1.6, luz=.06); c.p(O, C(g(0, -33), g(0, -36), 2.4), R=2); c.p(A, P(g(-4.4, -37), g(0, -52), g(4.4, -37), g(0, -34)), R=3, luz=.1); c.l(A, [g(0, -37), g(0, -48)], 1, 4); c.p(K, P(g(-1, -33), g(-10 - 2 * onda(fl), -30 + 1.4 * onda(fl, .2)), g(-7 - 2 * onda(fl), -26), g(-11 - 2 * onda(fl, .1), -22), g(-1, -25)), R=3)
    def escudo(p, a, f=1., lz=1.):  # f: qué tan de frente se ve
        g = lambda u, v: p + rot((u * f, v), a); m0 = [(-13, -20), (0, -24), (13, -20), (13.4, 4), (8, 17), (0, 25), (-8, 17), (-13.4, 4)]
        c.p(O, B(*[g(*v) for v in m0], n=3), R=5, luz=.0); c.p(E_c, B(*[g(u * .76, v * .8 + .4) for u, v in m0], n=3), R=9, luz=-.05); c.p(O, P(g(-2, -19), g(2, -19), g(2, 19), g(-2, 19)), R=2, luz=-.05); c.p(O, P(g(-10, -6), g(10, -6), g(10, -2), g(-10, -2)), R=2, luz=-.05)
        r = 1 + .16 * (lz - 1); c.p(O, E(*g(0, -4), 8.4 * f, 8.4), R=4, luz=.1); c.p(Z, P(g(0, -12 * r), g(5.6 * r, -4), g(0, 6 * r), g(-5.6 * r, -4)), R=4, luz=-.1 + .2 * (lz - 1), brilla=lz > 0); lz and c.p(Z, P(g(0, -9 * r), g(2.4 * r, -5), g(0, -1), g(-1.6 * r, -5)), tono=4, linea=False, brilla=True)
        for u, v in ((-10, -17), (10, -17), (-10.6, 3), (10.6, 3), (0, 21)): c.p(O, E(*g(u, v), 1.5), tono=4, linea=False)
        if lz: [c.l(Z, [g(u, v), g(u * 1.06, v + 5), g(u * .8, v + 7)], 1.2, 2 if lz < 1.5 else 3, brilla=True) for u, v in ((-6.4, 5), (6.4, 5))]
    def casco(g, fuego=1.):
        n = onda(fl, .1)
        c.p(K, B(g(-2, -13), g(-8, -20), g(-17 - 2 * n, -20 + n), g(-24 - 3 * n, -12 + 2 * n), g(-18 - 2 * n, -11 + n), g(-20 - 3 * n, -5 + 2 * n), g(-11, -9), g(-5, -9)), R=4, luz=.05)
        c.p(A, B(g(-9, -6), g(-6, -13), g(1, -16), g(8, -13), g(11.4, -6), g(11, 2), g(8, 8), g(2, 10), g(-5, 8), g(-9, 2)), R=8, luz=.05); c.p(O, P(g(-.4, -17), g(2.6, -17), g(3.4, -6), g(-.4, -6)), R=2, luz=.05)
        c.p(INK, P(g(-3, -4), g(12, -5), g(11.6, -.4), g(6.4, 0), g(6, 8), g(3, 8.4), g(2.6, 0), g(-2.6, 0)), tono=0, linea=False); [c.l(A, [g(u, 2), g(u + .2, 6)], 1.1, 0, dentro=A) for u in (-5, -2.4, 9)]
        if fuego:
            for l, u in ((-1, .4), (1, 8.2)): p = g(u, -2.4); c.p(Z, E(*p, 2 * fuego, 1.7 * fuego), tono=3, linea=False, brilla=True); c.p(Z, T([p, p + V(-3.4, -2.6 * fuego), p + V(-6, -3)], 1.2 * fuego, .4), tono=2, linea=False, brilla=True) if l < 0 or fuego > 1.2 else None
        for l in (-1, 1): c.p(O, P(g(l * 8 + 1, -8), g(l * 15 + 1, -13), g(l * 17 + 1, -20), g(l * 9.4 + 1, -13)), R=2.4, luz=.05 * l)
    if m == 'muerte':
        if i < 2: X, y, inc = ((-4, 0, -.16), (0, 3, .06))[i]; es, ei, la, li, luz, ojos = ((V(8, 0), -.3, V(-21, -4), -.5, .6, 1.5), (V(18, 9), .2, V(-18, 8), -.6, 0, .6))[i]; z = [V(-12, P0), V(10, P0)]
        else:  # la llama se va y las piezas caen sueltas
            k = (i - 2) / 6; u = max(0, min(1, k * 1.5)); u2 = max(0, min(1, k * 1.5 - .16)); g2 = u2 * u2
            f = k * 1.1; p = V(4 + 5 * sin(5 * f), -14 - 38 * f); r = 6.4 * (1 - f); r > .8 and (c.p(Z, B(p + V(-r, r * .5), p + V(-r * .7, -r * .6), p + V(sin(9 * f) * 2, -r * 2.2), p + V(r * .7, -r * .6), p + V(r, r * .5), p + V(0, r)), R=r, brilla=True), [c.d(*(p + V(l * r * .38, -.2)), INK[0], 2, 2) for l in (-1, 1)])
            lanza(V(lerp(-18, -10, u), lerp(8, P0 - 4, u * u)), lerp(-.6, -1.55, u))
            c.p(K, B((-30 * u - 4, P0 + 1), (-20 * u - 4, P0 - 5), (-4, P0 - 8), (10, P0 - 4), (14, P0 + 1), (-6, P0 + 3)), R=4, luz=-.1)
            for j, (x, v, xf, r) in enumerate(((-7, 18, -17, 5), (7, 20, 15, 5), (-15, -6, -23, 7), (14, -5, 24, 6))): w = max(0, min(1, k * 1.6 - .08 * j)); p = V(lerp(x, xf, w), lerp(v, P0 - r * .7, w * w) - 6 * sin(pi * min(1, w)) * (j % 2)); c.p(O if j > 1 else A, E(*p, r * 1.1, r * .9, .3 * w), R=r * .8, luz=-.02)
            p = V(-2, lerp(2, P0 - 10, u * u)); a = .16 * u; g = lambda a_, b_: p + rot((a_, b_), a); c.p(A, B(g(-13, -8), g(0, -11), g(12, -8), g(10, 6), g(5, 11), g(-7, 11), g(-12, 5)), R=9); c.p(INK, E(*g(0, -8), 7, 3), tono=0, linea=False); c.p(O, P(g(-2, -5), g(2, -5), g(2, 11), g(-2, 11)), R=2)
            p = V(lerp(3, 14, u2), lerp(-22, P0 - 9, g2) - 9 * sin(pi * u2)); a = 1.35 * u2; fl = .15 * i; casco(lambda a_, b_: p + rot((a_ * .96, b_ * .96), a), 0)
            escudo(V(lerp(20, 27, u), lerp(8, P0 - 4, u * u)), lerp(.2, 1.5, u), lerp(1, .5, u), 0)
            if i in (4, 5, 6): [polvo(c, l * 18, P0 + 1, .1 + (i - 4) * .4, l, n=3, r=6) for l in (-1, 1)]
            return
    pl = V(X, y) + la; lanza(pl, li + inc)
    # capa
    n = onda(fl); c.p(K, B(q(-8, -13), q(-18, -2), q(-22 - 1.6 * n, 12), q(-25 - 3 * n, 26 + n), q(-15 - 1.6 * n, 24), q(-9, 27 + n), q(0, 20), q(2, 0)), R=7, luz=-.02); [c.l(K, [q(-9 - 3 * j, -6), q(-14 - 3.4 * j - n, 10), q(-15 - 4 * j - 2 * n, 23)], 1.2, 1, dentro=K) for j in (0, 1)]
    for j, Q in ((0, -.16), (1, .02)):  # piernas
        l = -1 if j == 0 else 1; h = q(l * 6, 13); p = z[j] + V(0, -3); ro, _ = ik(h, p + V(-1, -2), 8.6, 8.6, -1); c.p(A, [C(h, ro, 5.6, 4.6)], R=4.6, luz=Q - .04); c.p(A, C(ro, p + V(-1, -2), 4.4, 4.2), R=4, luz=Q); c.p(O, E(*ro, 3.6), R=3, luz=Q + .05); c.p(A, B(p + V(-5, -1), p + V(-2, -4), p + V(4, -2.4), p + V(8, 2), p + V(6, 3.4), p + V(-5, 3.4)), R=3, luz=Q)
    c.p(A, C(q(-14, -8), pl, 4.6, 3.8), R=4, luz=-.12); c.p(A, E(*pl, 4), R=3.6, luz=-.05)
    c.p(A, B(q(-14, -9), q(0, -13), q(13, -9), q(12, 4), q(7, 14), q(-8, 14), q(-13, 4)), R=10, tex=.05); c.p(A, P(q(0, -10), q(8, -5), q(4, 6), q(-2, 7), q(-5, -4)), tono=3, linea=False, dentro=A); c.l(A, [q(-10, 5), q(1, 8), q(11, 4)], 1.3, 0, dentro=A); c.p(O, B(q(-10, 11), q(0, 13), q(9, 11), q(9, 15), q(0, 17), q(-10, 15)), R=2.4)
    for u, r, lz in ((-14, 7.6, -.05), (13, 7, .06)): c.p(O, B(q(u - r, -6), q(u - r * .7, -12), q(u, -15), q(u + r * .7, -12), q(u + r, -6), q(u, -3)), R=5, luz=lz); c.p(O, P(q(u - 2, -13), q(u + (-3 if u < 0 else 3), -21), q(u + 2, -13)), R=2, luz=lz + .1)
    casco(lambda u, v: q(1, -19) + rot((u, v), inc + cab), ojos)
    pe = V(X, y) + es; c.p(A, C(q(12, -5), pe + V(-4, -2), 4.4, 3.6), R=4)
    escudo(pe, ei + inc * .5, 1, luz)
    if m == 'ataque' and i in (1, 2):  # onda del escudazo
        for j in range(3): r = 27 + 5 * j + 3 * (i - 1); c.l(Z, [pe + V(-10, 0) + V(cos(a) * r, sin(a) * r * 1.1) for a in np.linspace(-.72 + .1 * j, .72 - .1 * j, 12)], 1.8 - .3 * j, 4 - j, brilla=True)
        if i == 1: c.p(Z, destello(*(pe + V(14, 0)), 11, 3.6, 7, .2), tono=4, linea=False, brilla=True)
    if m == 'golpe': [c.l(AMBAR, [pe + V(12, -4) + pol(4, a), pe + V(12, -4) + pol(11 + 5 * t, a)], 1.6, 3 + j % 2, brilla=True) for j, a in enumerate((-1.9, -1.2, -.5, .2, .9))]


@enemigo(136, 124, filas=dict(FILAS, mover=(8, 8), muerte=(9, 14)))
def limo_gigante(c, s, t, m):  # limo madre: flor en la punta, pestañas y lleva adentro a los limitos, una espada y una calavera
    R = R5('0a3034 1c786c 3cb692 8eeabc e8ffee'); D = R5('0a3034 125650 26907a 58c6a0 a8f0cc'); B_ = R5('0e3a2a 2c8a40 63c23a b2ec55 f4ffc0'); F = R5('5a1038 c03878 ff78a8 ffb4d0 fff0f6'); A = R5('1c2434 5a6a84 98a8c0 d0dcea ffffff'); O_ = R5('1a0a1c 5a1030 9a2440 d04a58 ff8a80'); P0 = s * .86
    i = cuadro(t, m, dict(FILAS, mover=(8, 8), muerte=(9, 14))); z = inc = 0; w_ = h_ = 1; ojos = 'normal'; bo = 0; fl = t
    def limito(p, r, ojo=True, cara_=1, Q=B_, **o):
        c.p(Q, B(p + V(-r, r * .7), p + V(-r * .94, -r * .1), p + V(-r * .4, -r * .84), p + V(r * .1, -r * 1.14), p + V(r * .5, -r * .8), p + V(r * .96, -r * .06), p + V(r, r * .7), p + V(0, r * .86)), R=r * .8, **o)
        if ojo: [(c.d(p[0] + u * r - 1, p[1] - r * .3, (14, 40, 30), 2, 3), c.d(p[0] + u * r - 1, p[1] - r * .3, (255, 255, 255), 1, 1)) for u in (-.1, .5)]
    def flor(p, a, k=1.):
        g = lambda r, e: p + rot(V(cos(e) * r, sin(e) * r * .8), a) * k; c.p(B_, T([p + V(0, 5) * k, p + V(-.6, 2) * k, p], 1.4, 1.2), R=1.4)
        for j in range(5): e = -pi / 2 + TAU * j / 5; c.p(F, E(*g(4.6, e), 3.5 * k, 3 * k, e + a), R=2.8 * k, luz=.05)
        c.p(AMBAR, E(*p, 2.5 * k), R=2.4 * k, luz=.15)
    if m == 'muerte' and i >= 2:  # se infla y revienta
        k = (i - 2) / 6; ch = (.94, 1.08, 1.16, 1.18, 1.12, 1.02, .9)[i - 2]
        for j in range(9): a = j * TAU / 9 + .2; c.p(D, E(cos(a) * s * 1.02 * ch, P0 - 1 + sin(a) * 4, 9 * ch, 3.4 * ch), R=5)
        c.p(R, E(0, P0 - 2, s * 1.28 * ch, 6.4 * ch), R=6, luz=.12); c.p(R, E(-s * .4, P0 - 4.6, s * .4 * ch, 1.6 * ch), tono=4, linea=False); [c.p(R, E(u, P0 - 2 + v, 2.6, 1.6), tono=1, linea=False, dentro=R) for u, v in ((12, 1), (22, -1.6), (-6, 2.4))]
        if i < 4:
            for l in (-1, 1): c.p(R, B((l * 22 * (1 + .3 * (i - 2)), P0 - 4), (l * 32 * (1 + .2 * (i - 2)), P0 - 22 + 6 * (i - 2)), (l * 40 * (1 + .1 * (i - 2)), P0 - 34 + 12 * (i - 2)), (l * 36, P0 - 14), (l * 38, P0 - 2)), R=5, luz=.05)
        gotas(c, R, 10, s * 1.7, .14 + .86 * k, P0 - 22, 1.3, 1)
        # los limitos no van acá: los que salen de verdad son los que suelta el juego
        u = min(1, k * 1.3); p = V(lerp(-10, -31, u), lerp(-10, P0 - 3, u * u) - 30 * sin(pi * u)); a = .5 - 5.2 * u; g = lambda u_, v_: p + rot((u_, v_), a); c.p(A, P(g(-1.6, 0), g(1.6, 0), g(1.4, 17), g(0, 21), g(-1.4, 17)), R=1.8, luz=.05); c.p(AMBAR, P(g(-5, -1.6), g(5, -1.6), g(5, 1), g(-5, 1)), R=1.6); c.p(AMBAR, C(g(0, -2), g(0, -6), 1.3), R=1.4)
        u = min(1, k * 1.1); flor(V(5 * sin(4 * u) - 2, lerp(-s * 1.1, P0 - 7, u * u)), 1.2 * sin(3 * u), 1); p = V(24 * u, lerp(-4, P0 - 3, u * u) - 16 * sin(pi * u)); a = 2.2 * u + .6; c.p(HUESO, [E(*p, 4.6, 4.2), C(p + rot((0, 3), a), p + rot((.4, 5), a), 2.6)], R=3.6); [c.d(*(p + rot((x, .6), a)), INK[0], 2, 2) for x in (-1.6, 1.8)]
        return
    if m == 'mover': w_, h_, z = tramo(t * 8 / 7, 1.18, .95, .94, 1, .97, 1.22, 1.02, 1.08), tramo(t * 8 / 7, .8, 1.14, 1.1, 1.02, 1.1, .76, 1.05, .94), tramo(t * 8 / 7, 0, 3, 8, 9, 6, 0, 0, 0)
    elif m == 'ataque': w_, h_, inc, z, bo = ((1.2, .8, -5, 0, .1), (1.0, 1.16, 13, 6, 1), (1.1, 1.08, 15, 2, 1.2), (1.18, .84, 3, 0, .4))[i]; ojos = 'enojo'; fl = .25 * i
    elif m == 'golpe': w_, h_, inc = ((.88, 1.1, -14), (1.16, .87, -5))[i]; ojos = 'cerrados'; fl = .5 * i
    else: w_, h_, z = ((1.1, .92, 0), (1.26, 1.22, 0))[i]; ojos = ('grande', 'cruz')[i]
    w, h, y = s * 1.1 * w_, s * 1.36 * h_, P0 - z; q = lambda u, v: V(u * w + inc * max(0, -v) ** 1.4, y + v * h); lat = inc * .35 + (4 * onda(t, .12) if m == 'mover' else -inc * .5)
    for l, r in ((-.94, 4.6), (-.5, 5.4), (0, 5), (.5, 5.6), (.96, 4.2)): c.p(R, E(l * w, y - 2, r * 1.3, r * .8), R=5, luz=-.1)
    c.p(R, B(q(-.94, -.02), q(-1.04, -.32), q(-.94, -.64), q(-.66, -.88), q(-.3, -.99), q(0, -1.06) + V(lat * .4, 0), q(.3, -1.0) + V(lat * .2, 0), q(.7, -.84), q(.97, -.56), q(1.04, -.24), q(.94, -.02), q(.5, .05), q(0, .02), q(-.5, .05)), R=min(w, h) * .5, luz=-.06)
    c.p(D, B(q(-.92, -.08), q(-.92, -.38), q(-.72, -.66), q(-.36, -.74), q(-.02, -.44), q(.3, -.2), q(.7, -.06), q(.1, 0), q(-.5, 0)), R=8, linea=False, dentro=R, luz=.02)
    # lo que se comió
    o = q(-.26, -.86); e = .5 + inc * .01; g = lambda u, v: o + rot((u, v), e); c.p(A, P(g(-1.6, 0), g(1.6, 0), g(1.4, 20), g(0, 24), g(-1.4, 20)), R=1.8, dentro=[R, D], luz=.05); c.p(O_ and AMBAR, P(g(-5, -1.6), g(5, -1.6), g(5, 1), g(-5, 1)), R=1.6, dentro=[R, D]); c.p(AMBAR, C(g(0, -2), g(0, -6), 1.3), R=1.4, dentro=[R, D])
    o = q(-.12, -.16) + V(0, onda(fl, .5)); c.p(HUESO, [E(*o, 5, 4.6), C(o + V(.6, 3), o + V(1, 5.4), 2.8)], R=4, dentro=[R, D], luz=-.06); [c.p(INK, E(*(o + V(u, .4)), 1.4, 1.6), tono=0, linea=False, dentro=HUESO) for u in (-1.4, 2.6)]
    for j, (u, v, r) in enumerate(((-.62, -.3, 8), (-.42, -.62, 6.6), (-.76, -.56, 4.6))): limito(q(u, v) + V(1.8 * onda(fl, j * .3), 1.4 * onda(fl, j * .3 + .2)), r, dentro=[R, D, A, AMBAR, HUESO], luz=-.03)
    for j, (x, r) in enumerate(((-.82, 2), (-.05, 1.6), (.78, 2.2), (.2, 1.4), (.55, 1.5))): u = (fl * (m == 'mover') + j * .23) % 1; b = q(x * (1 - u * .35), -.1 - u * .8); c.p(R, E(*b, r), tono=3, linea=False, dentro=[R, D]); c.d(b[0] - .5, b[1] - 1, R[4])
    c.p(R, B(q(-.74, -.72), q(-.52, -.88), q(-.2, -.95), q(-.28, -.85), q(-.54, -.72)), tono=4, linea=False, dentro=[R, D]); c.p(R, E(*q(-.86, -.54), 1.8, 2.6), tono=4, linea=False, dentro=[R, D]); c.l(R, [q(.97, -.3), q(.9, -.56)], 1.8, 3, dentro=R)
    # cara con pestañas
    f = q(.42, -.52); e = 8.4
    for l, x in ((-1, f[0] - e + .6), (1, f[0] + e)):
        if ojos in ('cerrados', 'cruz'): cerrado(c, (x - .5 * l, f[1]), l, 6, ojos == 'cruz')
        else:
            r = 7 if ojos == 'grande' else 6; c.p(BLANCO, E(x, f[1], r * .94, r * 1.08), R=6, luz=.15); c.p(R5('3a0a2c 8a1c50 e0407c ff90b0 ffdce8'), E(x + 1.6, f[1] + .8, 3.7, 4.2), tono=2, linea=False, dentro=BLANCO); c.p(INK, E(x + 2, f[1] + 1, 2, 2.6), tono=0, linea=False); c.d(x + 1, f[1] - 2, (255, 255, 255), 2, 2)
            if ojos != 'grande':
                a, b = (1.6, 5.2) if l > 0 else (5.2, 1.6); a, b = (a, b) if ojos == 'normal' else (a * .7, b * .7); c.p(R, P((x - 7.6, f[1] - 9), (x + 7.6, f[1] - 9), (x + 6.6, f[1] - b if l < 0 else f[1] - b), (x - 6.6, f[1] - a)), tono=2, linea=False, dentro=[BLANCO, INK, R]); c.l(R, [(x - 6, f[1] - a), (x + 6, f[1] - b)], 1.9, 0)
            for u in (0, 1, 2): c.l(INK, [(x + l * (2.4 + 2 * u), f[1] - 5.4 + 1.2 * u), (x + l * (3.6 + 2.8 * u), f[1] - 9 + 1.8 * u)], 1.2)
    b = q(.42, -.2)
    if bo > .5:
        r = 14 * bo; c.p(O_, E(b[0] + 1, b[1] - r * .14, r * 1.02, r * .7), R=6, tono=1); limito(V(b[0] - 1, b[1] + 1), 5, luz=-.1); c.p(O_, E(b[0] + 1, b[1] + r * .34, r * .64, r * .2), tono=3, linea=False, dentro=O_); colmillos(c, b[0] + 1, b[1] - r * .72, r * .86, 5, r * .36); colmillos(c, b[0] + 1, b[1] + r * .46, r * .72, 4, r * .28, arriba=False)
    elif m == 'golpe' or m == 'muerte': c.p(O_, E(b[0], b[1] + .6, 4.6, 3.6), tono=1)
    else:
        c.p(O_, B((b[0] - 9, b[1] - 2.4), (b[0], b[1]), (b[0] + 9.6, b[1] - 3.2), (b[0] + 5, b[1] + 3.6 + 2 * bo), (b[0] - 3.6, b[1] + 3.8 + 2 * bo)), tono=1)
        for x in (-5.4, 0, 5.2): c.p(DIENTE, P((b[0] + x - 1.7, b[1] - 1.4), (b[0] + x + 1.7, b[1] - 1.4), (b[0] + x, b[1] + 2.8)), tono=3, linea=False)
    flor(q(.02, -1.06) + V(lat * .5, -4), lat * .04 + .1)
    if m == 'golpe': gotas(c, R, 7, s * 1.45, .35 + .4 * t, y - h * .8, .4, 4)
    if m == 'mover' and i == 5:
        for l in (-1, 1): c.p(R, E(l * (w + 5), y - 7, 2.6), R=2); c.p(R, E(l * (w + 10), y - 3, 1.8), R=2)


@enemigo(88, 100, filas=dict(FILAS, mover=(8, 14), ataque=(4, 12), muerte=(8, 13)))
def bomba(c, s, t, m):  # calabomba: corre con los brazos en alto; con la mecha prendida (fila «ataque») se infla y se le abren las grietas
    R = R5('4a1604 b44810 f07c1c ffb44a ffe8a8'); V_ = R5('16300e 3c6a1e 66a030 a4d458 e0ffa0'); N = R5('1a1018 3e2c3a 6a5060 9a8090 d0bcc8'); C_ = R5('4a3010 8a6428 c89a50 f0d08c fff4d0'); I = LAVA; P0 = 21
    i = cuadro(t, m, dict(FILAS, muerte=(8, 13))); X = y = inc = 0; e = 1; z = [V(-6, P0), V(6, P0)]; br = .8 + .4 * onda(t * 2); luz = 0; ojos = 'normal'; ch = 1; gri = 0; fl = t
    if m == 'mover':
        for j in (0, 1): u = (t + .5 * j) % 1; k = (u - .5) * 2; z[j] = V((13 - 52 * u if u < .5 else -13 + 26 * k) * .8, P0 - (0 if u < .5 else 8 * sin(pi * k)))
        y = -2.6 * abs(onda(t, .06)); inc = .14 + .05 * onda(t)
    elif m == 'ataque': e, luz, gri, br, y = ((1.06, .05, 1, .3, 0), (1.16, .16, 2, .5, -1), (1.3, .3, 3, .8, -2), (1.36, .05, 3, 1, -2.4))[i]; X = (0, -1, 1, -1)[i]; inc = (0, -.05, .05, -.05)[i]; z = [V(-8, P0), V(8, P0)]; ojos = ('furia', 'furia', 'grande', 'grande')[i]; ch = (1, 1.3, 1.7, 1.4)[i]; fl = .3 * i
    elif m == 'golpe': X, y, inc, e, br = ((-5, -2, -.34, .94, 1.4), (-2, 0, -.12, 1.03, .9))[i]; z = [V(-11, P0 - 3 * (1 - i)), V(5, P0)]; ojos = 'cerrados'; fl = .4 * i
    q = lambda u, v: V(X, y) + rot((u * e, v * e), inc)
    def tallo(g, prende):
        c.p(V_, T(suave([g(0, -s * .8), g(-.6, -s * 1.12), g(3.4, -s * 1.34)]), 3.4, 2.2), R=2.8, luz=.04); [c.p(V_, B(g(0, -s * .84), g(l * 6, -s * 1.02), g(l * 11, -s * .84), g(l * 6, -s * .72)), R=2.6, luz=.04 * l) for l in (-1, 1)]
        me = suave([g(3, -s * 1.32), g(8, -s * 1.62), g(13.4, -s * 1.5)]); c.p(C_, T(me, 1.2, 1), R=1.2); p = me[-1]
        if prende: r = 3.4 * prende * (1 + .2 * onda(fl * 3)); c.p(I, destello(*p, r * 2.1, r * .8, 7, fl * 5), tono=2, linea=False, brilla=True); c.p(I, destello(*p, r * 1.2, r * .5, 5, -fl * 4), tono=4, linea=False, brilla=True); [c.d(*(p + pol(r * (1.8 + .8 * az(j)), TAU * (j / 4 + fl * 1.3))), I[3], 1, 1, True) for j in range(4)]
        return p
    if m == 'muerte' and i >= 2:  # se apaga la mecha y se abre en dos mitades
        k = (i - 2) / 5; u = min(1, k * 1.5); f = 1 - (1 - u) ** 2
        for j in range(4): v = (k * .9 + j / 4) % 1; c.p(SOMB, E(4 + 5 * sin(5 * v + j), P0 - 20 - 30 * v, max(.8, 5.4 * (1 - v))), R=4, tex=.2, luz=.05)
        for l in (-1, 1):
            o = V(l * (6 + 13 * f), lerp(0, P0 - 11, u * u) - 5 * sin(pi * u)); a = l * (.2 + .7 * f); g = lambda a_, b_: o + rot((a_, b_), a)
            c.p(R, B(g(l * -5, -14), g(l * 4, -14), g(l * 12, -8), g(l * 14, 1), g(l * 10, 10), g(l * 2, 14), g(l * -5, 13)), R=8); c.l(R, curva(g(l * 2, -14), g(l * 9, 0), g(l * 1, 14)), 1.5, 1, dentro=R)
            c.p(C_, B(g(l * -5, -13), g(l * -1.6, -8), g(l * -1, 4), g(l * -5, 12), g(l * -7, 6), g(l * -7, -7)), R=3, luz=.05); [c.d(*g(l * -4, v), C_[4] if v % 2 else C_[1], 1, 2) for v in (-7, -2, 3, 8)]
        [c.p(C_, E((j - 2.5) * 11 * f, lerp(2, P0 - 1, u * u) - (10 + 8 * az(j)) * sin(pi * u), 1.5, 2, j), tono=3) for j in range(6)]
        return
    if m == 'muerte': X, y, inc, e = ((-3, -2, -.24, .96), (1, 1, .12, 1.1))[i]; ojos = ('grande', 'cruz')[i]; z = [V(-9, P0), V(7, P0)]; br = 1.2; ch = (.5, 0)[i]; gri = 1
    for j in (0, 1):  # piernas con botas
        l = -1 if j == 0 else 1; h = q(l * 5, 11); p = z[j] + V(X * .3, -2); ro, _ = ik(h, p + V(-.6, -2), 5.4, 5.4, -1); c.p(V_, [C(h, ro, 2.4, 2), C(ro, p + V(-.6, -2), 2, 1.8)], R=2, luz=-.14 if j == 0 else 0); c.p(N, B(p + V(-3, -3), p + V(1, -3.4), p + V(5.4, -.4), p + V(5.6, 2), p + V(-3.2, 2)), R=2.4, luz=-.08 if j == 0 else .06)
    def brazo(l, lz):
        a, b = q(l * 15.4, 1), q(l * 22, -4 - 4 * br); d = q(l * (23 + 2 * onda(fl * 2, l * .25)), -11 - 9 * br); c.p(V_, T(suave([a, b, d]), 1.9, 1.5), R=1.8, luz=lz)
        for w_ in (-.7, 0, .7): c.p(V_, B(d, d + rot((1.6, -2.4), w_ + inc), d + rot((0, -6), w_ + inc), d + rot((-1.6, -2.4), w_ + inc)), R=1.6, luz=lz + .05)
    brazo(-1, -.12)
    for x, w, l_ in ((-10, 7.6, -.12), (11, 7.4, -.06), (-5, 9, -.02), (6.4, 9, .0), (.8, 9, .05)): c.p(R, E(*q(x, .4 + abs(x) * .06), w * e, s * (.98 - .012 * abs(x)) * e, inc), R=9, luz=l_ + luz)
    c.p(R, B(q(-10, -8), q(-6, -13), q(-2, -13.6), q(-5, -9), q(-8, -4)), tono=4, linea=False, dentro=R)
    if gri: [c.l(I, [q(*p) for p in L], 1.6 + .3 * gri, 3 if gri > 1 else 2, brilla=True, dentro=R) for L in ([(-14, -5), (-10, 0), (-13, 6)], [(4, -16), (1, -11), (5, -8)], [(16, -4), (13, 1), (15, 7)], [(-6, 16), (-3, 12)])[:gri + 1]]
    # cara calada con fuego adentro
    if ojos in ('cerrados', 'cruz'): [cerrado(c, q(u, -3), l, 4.2, ojos == 'cruz', inc) for l, u in ((-1, -2.4), (1, 9))]
    else:
        r = 1.2 if ojos == 'grande' else 1.06 if ojos == 'furia' else 1
        for l, u in ((-1, -2.8), (1, 9.4)):
            g = lambda a, b: q(u + a * r, -3.4 + b * r); L = [(-5.4, -1.6 - 3 * (l < 0)), (5.4, -1.6 - 3 * (l > 0)), (3.6, 4), (-3, 4)] if ojos != 'grande' else [tuple(pol(4.3, TAU * j / 8 + .39)) for j in range(8)]
            c.p(INK, P(*[g(*p) for p in L]), tono=0, linea=False); c.p(I, P(*[g(a * .5 + .3, b * .5 + .9) for a, b in L]), tono=2 if m != 'ataque' else 3, linea=False, brilla=True); c.p(I, E(*g(.4, 1.2), 1.5 * r, 1.2 * r), tono=4, linea=False, brilla=True)
    ab = {'normal': 1, 'furia': 1.3, 'grande': 1.7}.get(ojos, 1); T_ = [(-8, 4.4), (-4.4, 6.2), (-1.4, 4.8), (2, 6.6), (5.4, 4.8), (8.6, 6.2), (14, 3.8)]; Q_ = [(12, 7 + 2.2 * ab), (8.6, 8 + 2.2 * ab), (6, 10.4 + 2.2 * ab), (3, 8.4 + 2.2 * ab), (-.2, 10.4 + 2.2 * ab), (-3, 8 + 2.2 * ab), (-6, 7.4 + ab)]
    c.p(INK, P(*[q(*p) for p in T_ + Q_]), tono=0, linea=False)
    if m != 'golpe': c.p(I, P(*[q(x * .8 + .6, y_ + (2.2 if j < len(T_) else -1.5)) for j, (x, y_) in enumerate(T_ + Q_)]), tono=2 if m != 'ataque' else 3, linea=False, brilla=True)
    p = tallo(q, ch if m != 'muerte' else (.5, 0)[i]); brazo(1, .04)
    if m == 'ataque' and i >= 2: [c.p(SOMB, E(*(q(0, 0) + pol(s * 1.5 * e + 3 * (i - 2), a)), 2.6 - .4 * (i - 2)), R=2.4, tex=.2) for a in (-2.7, -.35, .5, 2.6)]
    if m == 'golpe': gotas(c, R, 5, s * 1.7, .4 + .35 * t, y - 6, .4, 2)
    if m == 'mover': [c.p(SOMB, E(X - 16 - 5 * u_, P0 - 1 - 2 * u_, 2.4 - u_), R=2, tex=.2) for u_ in ((t * 2) % 1,)]
