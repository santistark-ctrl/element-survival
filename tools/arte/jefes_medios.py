"""Jefes, segunda tanda: Orbe Primordial, Coloso Espectral y Dragón Ígneo."""
from jefes_pradera import *
from enemigos_extremos import llama, CARBON
from enemigos_abismo import giro

LAPIS = R5('120c34 2c2a78 4a56c0 8aa0f0 dce8ff'); SOL = R5('8a2408 ec6a0a ffb424 ffe878 fffdf0'); TURQ = R5('0a3a4a 14808a 2ac8b8 90f4d8 f0fff8')
CARA_ORO = R5('7a3c0a cc8a1a f8cc4a ffec9a fffdf0')


def mascara_sol(c, o, inc=0., ojos='normal', ab=.15, w=0., raj=0, viva=True):
    """Máscara de oro de un dios sol: diadema de lapislázuli, cresta de rayos, discos en las orejas, barba de hojas y una esquina rota por donde se ve la estrella."""
    g = lambda u, v: V(*o) + rot((u, v), inc); K, G, S_ = LAPIS, CARA_ORO, SOL; b = 9 * ab
    for u in (-24, 24, -13, 13, 0): h = 60 - abs(u) * .55; c.p(K if abs(u) == 13 else ORO, P(g(u * .9 - 6, -30), g(u * 1.25 - 1.6, -h + 7), g(u * 1.4, -h), g(u * 1.25 + 1.6, -h + 7), g(u * .9 + 6, -30)), R=4, luz=.06); c.l(K if abs(u) == 13 else ORO, [g(u, -34), g(u * 1.3, -h + 7)], 1.3, 1, dentro=K if abs(u) == 13 else ORO)
    for u in (-16, 16, -8, 8, 0): z = 52 - abs(u) * .7 + b * .8; c.p(ORO, P(g(u - 4.6, 28), g(u * 1.12 - 3, z - 9), g(u * 1.2 + 1.4 * onda(w, u * .03), z), g(u * 1.12 + 3, z - 9), g(u + 4.6, 28)), R=3.4, luz=-.04 + .06 * (u % 16 == 0))
    for l in (-1, 1): c.p(ORO, E(*g(l * 34, 1), 9), R=5); c.p(K, E(*g(l * 34, 1), 6), R=4, linea=False); c.p(TURQ, E(*g(l * 34, 1), 3), R=3, luz=.1, brilla=viva); c.p(ORO, P(g(l * 34 - 3, 11), g(l * 34 + 3, 11), g(l * 35, 23 + onda(w, .3 * l))), R=2)
    c.p(G, B(g(-31, -18), g(-24, -33), g(0, -40), g(24, -33), g(32, -18), g(31, 6), g(24, 24), g(11, 35 + b * .5), g(0, 38 + b * .5), g(-11, 35 + b * .5), g(-24, 24), g(-30, 6)), R=18, luz=.02)
    c.p(K, P(g(-28, -25), g(-15, -35), g(0, -38.6), g(16, -35), g(29, -25), g(25, -18), g(12, -26), g(0, -28.5), g(-11, -26), g(-24, -18)), R=4, luz=.05); c.l(ORO, [g(-25, -18), g(-11, -25.6), g(0, -28), g(12, -25.6), g(26, -18)], 2, 3); c.p(ROJO, P(g(0, -40), g(5.4, -33), g(0, -25), g(-5.4, -33)), R=4, luz=.2, brilla=viva); [c.p(TURQ, E(*g(u, -30 + abs(u) * .24), 1.9), tono=3, linea=False, brilla=viva) for u in (-18, -11, 11, 18)]
    # mejillas: triángulos y espirales grabadas
    for l in (-1, 1): c.p(K, P(g(l * 12, 4), g(l * 25, 1), g(l * 19, 15)), R=3, luz=.05, dentro=G); c.l(G, suave([g(l * 28, 12), g(l * 24, 20), g(l * 17, 21), g(l * 15, 26), g(l * 20, 28)], 3), 1.6, 1, dentro=G); c.l(G, [g(l * 29, -14), g(l * 30, 0)], 1.6, 1, dentro=G)
    # ojos
    for l, u in ((-1, -14), (1, 16)):
        c.p(INK, B(g(u - l * 9, -1), g(u - l * 5, -8), g(u + l * 7, -14), g(u + l * 13, -11), g(u + l * 9, -2), g(u, 2.4), n=4), tono=0, linea=False)
        if ojos == 'apagados': c.l(G, [g(u - 7, -4 + l), g(u + 7, -4 - l)], 1.6, 1); continue
        if ojos in ('cerrados', 'cruz'): cerrado(c, g(u + 1, -5), l, 6.4, ojos == 'cruz', inc, S_, 3); continue
        k = {'furia': 1.1, 'grande': 1.25}.get(ojos, .86); c.p(S_, B(g(u - l * 6.6 * k, -2), g(u - l * 3 * k, -6 * k - 1), g(u + l * 6 * k, -9 * k - 2), g(u + l * 9 * k, -9), g(u + l * 6 * k, -3), g(u, .6 * k), n=4), tono=4 if ojos == 'furia' else 3, linea=False, brilla=True)
        if ojos != 'furia': c.p(INK, E(*g(u + 2, -5), 1.5, 3.4 if ojos == 'normal' else 2), tono=0, linea=False, corte=.4); c.d(*g(u - 1, -8), (255, 255, 255), 2, 1)
    for l in (-1, 1): e = {'furia': 3, 'cerrados': 2, 'grande': -2}.get(ojos, 0); c.p(ORO, B(g(l * 2 + 1, -8 + e), g(l * 10 + 1, -15 + e), g(l * 24 + 1, -21), g(l * 36 + 1, -20), g(l * 27 + 1, -15), g(l * 12 + 1, -9 + e), n=4), R=3, luz=.12)
    c.p(G, P(g(-2, -12), g(5, -12), g(9, 8), g(5, 13), g(-3, 13), g(-6, 8)), R=5, luz=.06); c.l(G, [g(-4, 12.4), g(7, 12.4)], 1.6, 0, dentro=G)
    c.p(INK, B(g(-13, 19), g(1, 16.6), g(16, 19), g(12, 24 + b), g(1, 26.4 + b), g(-10, 24 + b), n=4), tono=0, linea=False); viva and c.p(S_, B(g(-9, 20.6), g(1, 19), g(12, 20.6), g(9, 22.6 + b), g(1, 24 + b), g(-7, 22.6 + b), n=4), tono=2 + (ab > .4), linea=False, brilla=True)
    for u in (-6, 1.5, 9): c.p(DIENTE, P(g(u - 3, 17.6), g(u + 3, 17.6), g(u + 2.4, 21.6), g(u - 2.4, 21.6)), tono=3, linea=False)
    # esquina rota
    c.p(S_, P(g(-31, 5), g(-22, 10), g(-25, 18), g(-14, 24), g(-17, 34), g(-24, 25), g(-30, 14)), tono=3 if viva else 0, brilla=viva); z = [g(-22, 10), g(-15, 6), g(-17, 0), g(-11, -3)]; c.l(G, z, 2.4, 0, dentro=G); viva and c.l(S_, z[:3], 1.2, 3, brilla=True)
    if raj:
        for L in ([(8, -38), (4, -22), (10, -10), (6, 2)], [(30, 4), (18, 8), (22, 18), (12, 30)], [(-30, -10), (-18, -14), (-12, -26)], [(4, 38), (0, 28), (-8, 16), (-4, 4)])[:raj]: c.l(S_, [g(*p) for p in L], 4, 2, brilla=True); c.l(S_, [g(*p) for p in L], 2, 4, brilla=True)


@jefe(330, 340, filas=dict(FILAS_J, mover=(8, 8)))
def orbe_primordial(c, s, t, m):  # una estrella presa en una esfera armilar de oro, con la máscara de un dios sol; al morir es una supernova y la máscara cae apagada
    K, S_ = LAPIS, SOL; P0 = 88; BL, RJ = R5('0c2a5a 2468b8 5ab0f0 a8e0ff f4fdff'), R5('4a0f1a a8322a ec6a48 ffb48a fff0dc')
    i = cuadro(t, m, FILAS_J); X = y = inc = 0; d = 0; L = nu = 1; ojos = 'normal'; ab = .15; gi = t; w = t; bri = raj = 0
    if m == 'mover': y = 5 * onda(t); inc = .05 * onda(t, .2); d = 2 * onda(t, .4); ab = .15 + .1 * onda(t)
    elif m == 'carga': X = (0, 1.5, -1.5, 0)[i]; y = (-2, -3, -1, -2)[i]; d = (-7, -9, -8, -10)[i]; L = .74 + .06 * (i % 2); nu = .96 + .04 * (i % 2); ojos = 'furia'; ab = .5; bri = 1
    elif m == 'ataque': d, L, nu, ab, bri, inc = ((-11, .6, .9, .3, 1, -.06), (24, 1.3, 1.14, 1.2, 2, .05), (18, 1.2, 1.08, .9, 2, .02), (6, 1.02, 1, .3, 0, 0))[i]; ojos = 'furia'; gi = .3 * i; w = .2 * i
    elif m == 'golpe': X, y, inc, d, L, ab = ((-9, -3, -.2, 9, .9, .7), (-3, 0, -.06, 4, .96, .4))[i]; ojos = 'cerrados'; gi = .2 * i; w = .4 * i
    else: X = (-6, 4, -3, 2)[min(i, 3)]; y = (-3, -4, -6, -8)[min(i, 3)]; inc = (-.16, .08, -.05, .02)[min(i, 3)]; d = (5, 9, 15, 22)[min(i, 3)]; L = (.92, .8, .62, .4)[min(i, 3)]; nu = 1 + .07 * i; bri = 1 + (i > 1); raj = min(4, i + 1); ojos = 'grande'; ab = .6 + .15 * i; gi = .1 * i; w = .2 * i
    o = V(X, y)
    def placa(p, a, j, brilla=True):  # gajo de la cáscara: esmalte azul con marco de oro. p: centro de giro, a: hacia dónde mira
        sec = lambda r0, r1, h: P(*[pol(r1, a + u, p) for u in np.linspace(-h, h, 9)], *([pol((r0 + r1) / 2, a + h - .1, p)] if j == 3 else []), *[pol(r0, a + u, p) for u in np.linspace(h - (.12 if j == 3 else 0), -h, 9)])
        c.p(ORO, sec(51, 68, .47), R=4); c.p(K, sec(54, 65, .4), R=4, linea=False, luz=.06, tex=.06); [c.l(ORO, [pol(55, a + u, p), pol(64, a + u * .8, p)], 1.6, 3, dentro=K) for u in (-.27, .27)]; q = pol(59.6, a, p); c.p(ORO, E(*q, 5), R=3, linea=False); c.p(TURQ, E(*q, 3.2), R=3, linea=False, luz=.15, brilla=brilla)
    def arco(p, r, a0, a1, g=3.6, luz=.1):  # pedazo de aro
        z = [pol(r, u, p) for u in np.linspace(a0, a1, 12)]; c.p(ORO, T(z, g, g), R=g * 1.3, luz=luz); [c.p(ORO, E(*z[k], g * .45), tono=1, linea=False, dentro=ORO) for k in (2, 5, 8)]
    if m == 'muerte' and i >= 4:
        k = (i - 4) / 7; v = min(1, (i - 4) / 4); u = v * v; cae = lambda a, b, alto=30: V(lerp(a[0], b[0], v), lerp(a[1], b[1], u) - alto * sin(pi * min(1, v * 1.08)))
        if i >= 6: c.p(SOMB, B((-86, P0 + 2), (-52, P0 - 5), (0, P0 - 8), (56, P0 - 5), (90, P0 + 2), (0, P0 + 6)), R=6, tex=.25, luz=-.1)
        for (a, b, r, g0, g1, gv) in (((-60, -40), (-70, P0 + 47), 58, -2.3, -1.2, .2), ((60, 30), (72, P0 + 46), 58, -2.05, -.95, -.15), ((20, 70), (8, P0 + 51), 60, -1.95, -1.15, .1)): g_ = (g0 + g1) / 2 + gv * (1 - v) * 9; h = (g1 - g0) / 2; q = cae(a, (b[0], b[1] - r), 40); arco(q - pol(r, g_), r, g_ - h, g_ + h)
        for j, (a, b, g) in enumerate((((-20, -10), (-66, P0 - 12), -2.0), ((30, -20), (50, P0 - 13), -1.0), ((0, 20), (82, P0 - 7), -1.35))): g = g + (1 - v) * (3, -3, 4)[j]; placa(cae(a, b, 46) - pol(60, g), g, j + 1, i < 9)
        for j, (a, b, g) in enumerate((((-40, -50), (-38, P0 - 2), .3), ((50, -46), (66, P0 - 2), -.35))):  # dos rayos clavados como espadas
            p = cae(a, b, 50); an = g + (1 - v) * (7, -8)[j]; h = lambda x, z: p + rot((x, z), an); c.p(ORO, P(h(-5, -34), h(-3, -14), h(0, 4), h(3, -14), h(5, -34), h(0, -38)), R=3)
        if i >= 5:
            p = cae((4, 0), (-4, P0 - 34), 34); b = (i - 8) * .5; p = p - V(0, 6 * sin(pi * (i - 8) / 2.) if i == 9 else 0); mascara_sol(c, p, 1.12 * v ** 1.4 + (.08 if i == 9 else 0), 'cerrados' if i < 7 else 'apagados', .1, 0, 0, i < 8)
            i >= 8 and [nube(c, l * 58 - 4, P0 + 1, .25 + .3 * (i - 8), l, 13, sem=l) for l in (-1, 1) if i < 11]
        q = V(0, -10)
        if i == 4: c.p(S_, E(*q, 76), tono=2, linea=False, brilla=True); c.p(S_, destello(*q, 96, 60, 14, .1), tono=3, linea=False, brilla=True); c.p(S_, E(*q, 58), tono=4, linea=False, brilla=True); haces(c, q, S_, [TAU * j / 14 + .1 for j in range(14)], 70, 112, 8)
        elif i == 5: c.p(S_, destello(*q, 62, 20, 12, .3), tono=3, linea=False, brilla=True); c.p(S_, destello(*q, 42, 18, 12, .3), tono=4, linea=False, brilla=True); anillo_luz(c, q, 104, 12, S_, 3); anillo_luz(c, q, 101, 5, S_, 4)
        else:
            z = (22, 17, 13, 10, 7, 4)[i - 6]; p = q + V(0, 5 * (i - 6)); i == 6 and anillo_luz(c, q, 118, 5, S_, 3); c.p(S_, destello(*p, z, z * .24, 4, (i % 2) * .5), tono=3, linea=False, brilla=True); c.p(S_, E(*p, z * .36), tono=4, linea=False, brilla=True)
        for j in range(22): u_ = (i - 3.6) / 5 - .25 * az(j, 5); 0 < u_ < 1 and c.p(S_ if j % 3 else ORO, E(*(pol(36 + 84 * u_ ** .5 * (.5 + .6 * az(j)), TAU * j / 22, q) + V(0, 60 * u_ * u_)), max(.8, 3.4 * (1 - u_))), R=2, brilla=j % 3 > 0)
        return
    # rayos: hojas de oro y lenguas de fuego
    for j in range(12):
        a = TAU * (j + 2 * gi) / 12 + inc; p = lambda r, da=0.: pol(r, a + da, o); la = (38, 28)[j % 2] * L
        if j % 2: z = [(u, .12 * (1 - u) ** .8, .07 * sin(u * 6 - TAU * w * 2 + j)) for u in (0, .28, .56, .8)]; c.p(LAVA, B(*[p(52 + la * u, -h + f * u) for u, h, f in z], p(54 + la, .05 * sin(5 - TAU * w * 2 + j)), *[p(52 + la * u, h + f * u) for u, h, f in z[::-1]], n=3), R=4, luz=.12, brilla=True)
        else: c.p(ORO, P(p(50, -.13), p(66, -.075), p(60 + la, 0), p(66, .075), p(50, .13)), R=4, luz=.04); c.l(ORO, [p(56), p(52 + la * .85)], 1.3, 1, dentro=ORO)
    def aro(r, ap, g_, g, delante):  # medio aro de la esfera armilar, con marcas de reloj
        z = [o + rot((cos(u) * r, sin(u) * r * ap), g_ + inc) for u in np.linspace(0 if delante else pi, pi if delante else TAU, 27)]; c.p(ORO, T(z, g, g), R=g * 1.3, luz=.12 if delante else -.32); [c.p(ORO, E(*p, g * .42), tono=1, linea=False, dentro=ORO) for p in z[1::3]]
    b = 3 * onda(t) if m == 'mover' else 0; A1 = (88 + d * .5, .56 + b * .012, -.36, 3.2); A2 = (80 + d * .6, .62 - b * .012, .66, 2.2); aro(*A1, False); aro(*A2, False)
    pl = []
    for j in range(6): u = TAU * j / 6 + TAU * (t if m in ('mover', 'carga') else .1 * i) / 3; pl.append((sin(u), o + rot((cos(u) * A1[0], sin(u) * A1[0] * A1[1]), A1[2] + inc), j))
    def planeta(p, j):
        if j % 2: c.p(RJ, E(*p, 7), R=6, tex=.2); c.l(RJ, [p + V(-6, 1.6), p + V(6, -.6)], 1.6, 1, dentro=RJ)
        else: c.p(BL, E(*p, 6), R=6, tex=.16); c.p(ORO, T([p + V(cos(u) * 10, sin(u) * 3.2 - cos(u) * 2.4) for u in np.linspace(.35, pi - .35, 9)], 1.3, 1.3), tono=3)
    [planeta(p, j) for z, p, j in pl if z < 0]
    # la estrella
    r = 48 * nu; c.p(S_, E(*o, r), R=r * .8, tex=.12, luz=.12 + .22 * bri, brilla=True)
    for j in range(20): a = TAU * j / 20 + .3 * az(j) + TAU * gi / 20; rr = r * (.74 + .18 * az(j, 1)); c.p(S_, E(*pol(rr, a, o), 5, 2.6, a + 1.2), tono=(1, 2, 4)[j % 3], linea=False, brilla=True, dentro=S_)
    for j in range(7): a = TAU * j / 7 + .5 + TAU * gi / 7; h = 8 + 7 * az(j, 3) + 2 * onda(w, j * .3); c.l(LAVA, curva(pol(r - 2, a - .16, o), pol(r + h * 1.6, a + .05, o), pol(r - 2, a + .2, o), 8), 2.6, 2 + j % 2, brilla=True)
    for j in range(5): a = TAU * (j - (t if m == 'mover' else 0)) / 5 - pi / 2 + .628 + inc; placa(o + pol(d + (3 * onda(t, j * .2) if m == 'mover' else 0) + (9 * az(j, 7) if m == 'muerte' else 0), a), a + (.06 * i * (j - 2) if m == 'muerte' else 0), j)
    mascara_sol(c, o + rot((5, 2), inc), inc * 1.3, ojos, ab, w, raj)
    aro(*A2, True); aro(*A1, True); [planeta(p, j) for z, p, j in pl if z >= 0]
    if m == 'carga':
        for j in range(16): u = (t + az(j)) % 1; a = TAU * j / 16; r = 108 - 44 * u; c.l(S_, [pol(r, a, o), pol(r + 5, a - .07, o), pol(r + 11, a - .2, o)], 2.2, 3 + (u > .4), brilla=True)
    if m == 'ataque' and i in (1, 2):
        g = (1, .72)[i - 1]; q = o + V(5, -4)
        for a in np.arange(4) * pi / 2 + .32: c.p(S_, P(pol(18, a - .5, q), pol(70 * g, a - .07, q), pol(128 * g, a, q), pol(70 * g, a + .07, q), pol(18, a + .5, q)), tono=3, linea=False, brilla=True); c.p(S_, P(pol(12, a - .4, q), pol(60 * g, a - .035, q), pol(104 * g, a, q), pol(60 * g, a + .035, q), pol(12, a + .4, q)), tono=4, linea=False, brilla=True)
        c.p(S_, destello(*q, 40 * g, 12 * g, 8, .32), tono=4, linea=False, brilla=True); anillo_luz(c, o, (78, 104)[i - 1], (5, 3)[i - 1], S_, 3)
    if m == 'golpe':
        for j in range(9): b = -pi * (j + .5) / 9; p = o + pol(58 + 24 * i + 14 * az(j), b); c.p(CARA_ORO if j % 2 else S_, P(p + pol(5, b), p + pol(3, b + 2), p + pol(3, b - 2)), R=2, brilla=j % 2 == 0)


HUESO_F = R5('2a2450 746ea4 b9b2dc eae7fb ffffff'); ESPIRITU = R5('140c58 3222a8 5148e0 7f98ff cfe2ff'); ACERO = R5('14142e 34365e 5c6298 949cd0 d8dcfc'); CAPA = R5('100a28 281a54 48308a 7650be b28cf0'); ALMA = R5('0a4a52 149a90 4ee6c4 b4fff0 ffffff'); ORO_V = R5('3a2230 86603c d0a24e ffe28e fffbe0')


def mano_hueso(c, Q, w, an, ab, l, z=1., garra=DIENTE):
    """Mano de esqueleto. w: muñeca, an: hacia dónde apunta, ab: 0 cerrada .. 1 abierta, l: de qué lado se cierra."""
    u = V(cos(an), sin(an)); n = V(-u[1], u[0]); cu = (1 - ab) * .6
    def dedo(b, a, L, g):
        c.p(Q, T([w + (b - w) * .1, b], g * .95, g * .85), R=2.6 * z, tex=.06); p = b; js = []
        for k, h in enumerate(L):
            a += l * cu * (.5 + .45 * k); q = p + V(cos(a), sin(a)) * h * z
            if k == len(L) - 1: d = V(-sin(a), cos(a)) * g * .8; c.p(garra, P(p + d, p - d, q + V(cos(a), sin(a)) * 3 * z), R=2)
            else: c.p(Q, T([p, q], g, g * .74), R=2.4 * z, tex=.06)
            js.append((p, g * 1.2)); g *= .84; p = q
        for q, r in js: c.p(Q, E(*q, r), R=r, luz=.12)
    dedo(w + (u * 7 - n * l * 9) * z, an - l * (.75 + .25 * ab), (9, 10), 2.9 * z)
    for j in (0, 1, 2, 3): e = (j - 1.5) * l; dedo(w + (u * (14 - .8 * abs(j - 1.2)) + n * e * 5.6) * z, an + e * .2 * (.35 + ab), (12, 9, 9) if j in (1, 2) else (10, 8, 8), 3 * z)
    c.p(Q, E(*w, 6 * z, 5.4 * z), R=5, tex=.1)


@jefe(360, 330, filas=dict(FILAS_J, mover=(8, 8)))
def coloso_espectral(c, s, t, m):  # rey esqueleto que sale de un círculo de fuego fantasma, con almas presas entre las costillas; al morir se escapan y queda la corona sobre los huesos
    H, F, A, C_, S_, O_ = HUESO_F, ESPIRITU, ACERO, CAPA, ALMA, ORO_V; P0 = 88
    i = cuadro(t, m, FILAS_J); X = y = inc = 0; cab = V(0, 0); ic = 0; ab = .2; ojos = 'normal'; fu = 1; w = t; pecho = 1; k = 0
    M0, M1 = (V(-76, 34), pi / 2 + .25, .35), (V(84, 28), pi / 2 - .35, .35)
    if m == 'mover': y = 4 * onda(t); inc = .03 * onda(t, .2); cab = V(1.5 * onda(t, .1), 1.5 * onda(t, .3)); ab = .2 + .15 * onda(t, .1); M0 = (V(-76 + 5 * onda(t, .1), 32 + 7 * onda(t, .25)), pi / 2 + .25 + .12 * onda(t), .4 + .2 * onda(t, .15)); M1 = (V(84 + 5 * onda(t, .6), 26 + 7 * onda(t, .75)), pi / 2 - .35 + .12 * onda(t, .5), .4 + .2 * onda(t, .6))
    elif m == 'carga': y = (-5, -7, -6, -4)[i]; X = (0, -1, 1, 0)[i]; inc = -.05; cab = V(-3, -3); ic = -.12; ab = .8 + .2 * onda(t); ojos = 'furia'; fu = 1.5 + .15 * onda(t); k = onda(t); M0 = (V(-76 + k, -88 - 2 * k), -pi / 2 - .22, .75 + .2 * k); M1 = (V(76 - k, -94 + 2 * k), -pi / 2 + .22, .75 - .2 * k)
    elif m == 'ataque': X, y, inc, cab, ic, ab, fu, M0, M1 = ((-6, -8, -.12, V(-4, -4), -.2, .6, 1.4, (V(-70, -92), -pi / 2 - .5, .5), (V(56, -104), -pi / 2 - .3, .5)), (12, 6, .16, V(7, 3), .14, 1.25, 1.5, (V(38, 24), .75, 1), (V(108, 6), .62, 1)), (15, 12, .2, V(8, 5), .16, 1, 1.7, (V(22, 62), 1.2, .9), (V(98, 56), 1.05, .9)), (5, 3, .06, V(2, 1), .04, .4, 1.1, (V(-52, 44), 1.5, .4), (V(90, 38), 1.2, .4)))[i]; ojos = 'furia'; w = .2 * i
    elif m == 'golpe': X, y, inc, cab, ic, ab, fu, M0, M1 = ((-10, -2, -.17, V(-8, -5), -.38, 1.1, .7, (V(-96, -6), pi * .85, 1), (V(66, -14), -.3, 1)), (-4, 0, -.06, V(-3, -1), -.12, .6, .85, (V(-84, 22), pi * .62, .6), (V(78, 14), .8, .6)))[i]; ojos = 'cerrados'; w = .4 * i
    else: w = .17 * i; X, y, inc, cab, ic, ab, fu, M0, M1 = ((-9, -3, -.15, V(-8, -5), -.35, 1, .8, (V(-94, -10), pi * .9, 1), (V(66, -20), -.4, 1)), (5, -5, .06, V(4, -3), .2, 1.2, 1, (V(-70, -40), -2.4, 1), (V(84, -44), -.7, 1)), (0, -8, 0, V(0, -6), -.3, 1.5, 1.3, (V(-84, -62), -2.2, 1), (V(84, -66), -.9, 1)), (0, -6, 0, V(0, -4), -.4, 1.4, .7, (V(-90, -44), -2.8, 1), (V(90, -48), -.3, 1)))[min(i, 3)]; ojos = ('cerrados', 'grande', 'furia', 'apagados')[min(i, 3)]; pecho = i < 2
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    def alma(p, r, d=0, cola=0, boca=.5):
        if cola: c.p(S_, T(suave([p, p + V(3 * onda(w, d), r * 1.6), p + V(-4 * onda(w, d + .3), r * 1.6 + cola * .5), p + V(3 * onda(w, d + .5), r * 1.6 + cola)], 3), r * .72, .7), R=r, brilla=True, luz=-.1)
        c.p(S_, B(p + V(-r, .2 * r), p + V(-r * .7, -r * .9), p + V(0, -r * 1.2), p + V(r * .75, -r * .9), p + V(r, .2 * r), p + V(r * .5, r * 1.1), p + V(-r * .5, r * 1.1), n=4), R=r, luz=.18, brilla=True)
        for u in (-.34, .42): c.p(INK, E(*(p + V(u * r, -.25 * r)), max(.8, r * .2), max(1, r * .3)), tono=0, linea=False, corte=.4)
        c.p(INK, E(*(p + V(.05 * r, .5 * r)), max(.8, r * .2), max(.8, r * boca * .5)), tono=0, linea=False, corte=.4)
    def corona_r(o, a, viva=1.):
        g = lambda u, v: V(*o) + rot((u, v), a)
        if viva: [llama(c, g(u, v), 3.4, h * viva, w * 2 + u * .07, F, inc=a) for u, v, h in ((-28, -24, 12), (-11, -34, 16), (6, -39, 19), (22, -32, 15), (34, -20, 11))]
        c.p(O_, P(g(-25, 4), g(-30, -24), g(-19, -9), g(-12, -35), g(-3, -11), g(6, -40), g(11, -11), g(22, -33), g(23, -8), g(35, -20), g(28, 5), g(15, 9), g(-12, 9)), R=5, tex=.04); c.p(O_, P(g(-26, 1), g(-12, 4), g(14, 4), g(28.6, 1), g(28, 6), g(15, 10), g(-12, 10), g(-25, 6)), R=3, luz=.16); [c.p(VIOL, E(*g(u, v), 2.6), R=2, luz=.1, brilla=viva > 0) for u, v in ((-17, 5), (18, 5.5))]; c.p(VIOL, P(g(1, -4), g(7, 3), g(1, 11), g(-5, 3)), R=4, luz=.1, brilla=viva > 0)
        c.l(O_, [g(-12, -28), g(-10, -18), g(-13, -10)], 1.4, 0, dentro=O_)
    def craneo(o, a, ab, ojos, barba=1.):
        g = lambda u, v: V(*o) + rot((u, v), a); b = 9 * ab
        if barba: [llama(c, g(u, 27 + b), 4.4, h * barba, w * 1.5 + j * .21, F, inc=a + pi) for j, (u, h) in enumerate(((-8, 15), (0, 19), (8, 21), (15, 14)))]
        c.p(H, B(g(-13, 17 + b), g(17, 17 + b), g(17, 27 + b), g(9, 32 + b), g(-4, 32 + b), g(-12, 26 + b), n=4), R=7, luz=-.12, tex=.1); c.p(INK, P(g(-12, 10), g(18, 10), g(16, 19 + b), g(-10, 19 + b)), tono=0, linea=False)
        if ab > .5: c.p(F, E(*g(3, 14 + b * .5), 8, b * .36), tono=2, linea=False, brilla=True)
        for u in (-7, -1, 5, 11): c.p(DIENTE, P(g(u - 2.6, 20 + b), g(u + 2.6, 20 + b), g(u + 2.2, 14.6 + b), g(u - 2.2, 14.6 + b)), tono=2, linea=False)
        c.p(H, B(g(-27, -5), g(-24, -21), g(-8, -31), g(12, -31), g(27, -19), g(30, -3), g(26, 6), g(19, 10), g(17, 16), g(-10, 16), g(-14, 10), g(-24, 6)), R=17, tex=.12, luz=.02)
        for u in (-8.5, -2.6, 3.4, 9.4, 15): c.p(DIENTE, P(g(u - 2.6, 13), g(u + 2.6, 13), g(u + 2, 19.6), g(u - 2, 19.6)), tono=3)
        for l, u in ((-1, -9), (1, 16)):
            c.p(INK, B(g(u - l * 8, 1), g(u - l * 7, -6), g(u + l * 3, -12), g(u + l * 9, -9), g(u + l * 8, 2), g(u + l * 1, 7), n=4), tono=0, linea=False); c.l(H, [g(u - l * 8, -8), g(u + l * 2, -14), g(u + l * 10, -13)], 2.4, 4, dentro=H)
            if ojos == 'apagados': continue
            if ojos in ('cerrados', 'cruz'): cerrado(c, g(u, -3), l, 5, ojos == 'cruz', a, F, 3); continue
            z = {'furia': 1.25, 'grande': .6}.get(ojos, 1); ojos == 'furia' and llama(c, g(u + l * 2, -6), 4, 17, w * 2 + u, F, inc=a + l * .3); c.p(F, E(*g(u + 1, -2.6), 4.6 * z, 5 * z), R=4, luz=.35, brilla=True); c.p(F, E(*g(u + 1.6, -3), 2 * z, 2.4 * z), tono=4, linea=False, brilla=True)
        c.p(INK, P(g(5, 0), g(9, 7), g(5.6, 6), g(1, 7.4)), tono=0, linea=False); c.l(H, [g(-21, 8), g(-13, 6), g(-11, 11)], 1.6, 1, dentro=H); c.l(H, [g(24, 6), g(20, 5), g(19, 10)], 1.6, 1, dentro=H); c.l(H, [g(-20, -20), g(-15, -14), g(-18, -9), g(-13, -4)], 1.8, 0, dentro=H)
    def torax(o, a, lleno=1):
        g = lambda u, v: V(*o) + rot((u, v), a); fondo = B(g(-33, -30), g(-37, -8), g(-27, 16), g(0, 25), g(27, 16), g(38, -8), g(35, -30), g(0, -38)); c.p(C_, fondo, tono=0)
        if lleno: c.p(F, E(*g(0, -8), 27, 24, a), tono=1, linea=False, brilla=True, dentro=C_); c.p(F, E(*g(1, -8), 17, 15, a), tono=2, linea=False, brilla=True, dentro=F); [alma(g(u + 1.6 * onda(w, j * .3), v + 1.6 * onda(w, j * .4)), 7.2, j * .3) for j, (u, v) in enumerate(((20 * cos(TAU * w), -15 + 5 * sin(TAU * w)), (-15, 9), (18, 9)))]
        for v in (-30, -21, -12, -3, 6, 15): c.p(H, E(*g(1, v), 5.4, 4), R=4, luz=-.1)
        for n_, (v, r) in enumerate(((-29, 32), (-16, 38), (-3, 38), (10, 29))):
            for l in (-1, 1): (l < 0 and n_ == 2) or c.p(H, T(suave([g(1 + l * 4, v - 1), g(1 + l * r * .68, v - 6), g(1 + l * r, v + 3), g(1 + l * r * .74, v + 12), g(1 + l * r * .24, v + 13)], 4), 2.5, 1.7), R=2.6, luz=.04 - .05 * n_, tex=.08)
        c.p(H, T([g(1 - 9, -4), g(1 - 26, -9), g(1 - 35, -3)], 2.5, 1.2), R=2.6); c.p(H, P(g(-4, -28), g(6, -28), g(4, 14), g(1, 22), g(-2, 14)), R=4, tex=.1, luz=.08); [c.l(H, [g(-3, v), g(5, v)], 1.2, 1, dentro=H) for v in (-16, -5, 6)]
        c.p(H, T([g(-37, -35), g(-14, -31), g(1, -29), g(16, -31), g(39, -35)], 4, 4), R=4, tex=.08)
    def hombrera(o, a, l):
        g = lambda u, v: V(*o) + rot((u * l * .86, v * .86), a)
        for u, v, h in ((-8, -13, 23), (5, -14, 29), (17, -6, 24)): e = rot((0, -1), .18 + u * .034); c.p(H, T(curva(g(u, v + 5), g(u + e[0] * h * .5 + 2, v + e[1] * h * .5), g(u + e[0] * h + 6, v + e[1] * h)), 4.6, .7), R=4, luz=.06)
        c.p(A, B(g(-15, 14), g(-22, 28), g(-2, 30), g(17, 31), g(25, 24), g(24, 8)), R=7, luz=-.12, tex=.1); c.p(A, B(g(-20, 11), g(-20, -7), g(-6, -19), g(13, -17), g(26, -3), g(27, 12), g(12, 17), g(-6, 17)), R=12, tex=.12, luz=.04); c.l(O_, [g(-19, 12), g(-6, 17), g(12, 17), g(26, 12)], 2.8, 2); c.l(O_, [g(-15, 28), g(-2, 30), g(17, 31)], 2, 2); c.p(O_, E(*g(4, 0), 7.4), R=4); c.p(VIOL, E(*g(4, 0), 4.6), R=4, luz=.1, brilla=True); c.l(A, [g(-14, -8), g(-9, -2), g(-13, 4)], 1.6, 0, dentro=A)
    def brazo(l, M, Q=H):
        sh = q(l * 51, -30); p, an, ab_ = M; p = V(X * .5, 0) + p; cd, p = ik(sh, p, 40, 42, -l if p[1] > -30 else l)
        c.p(Q, T([sh, cd], 5.4, 4.6), R=5, tex=.1); n = p - cd; n = V(-n[1], n[0]) / max(1e-6, np.hypot(*n))
        for e in (-1, 1): c.p(Q, T([cd + n * e * 2.4, (cd + p) / 2 + n * e * 4.4, p + n * e * 2.4], 3.2, 2.6), R=3, tex=.08)
        c.p(Q, E(*cd, 7), R=6, tex=.1); mano_hueso(c, Q, p, an, ab_, l, 1.12)
        z = p - (p - cd) * .16; d = (p - cd) / max(1e-6, np.hypot(*(p - cd))); c.p(A, P(z + n * 8 - d * 5, z - n * 8 - d * 5, z - n * 8 + d * 5, z + n * 8 + d * 5), R=5, luz=.05); [c.p(O_, E(*(z + n * e), 1.4), tono=3, linea=False) for e in (-4.6, 0, 4.6)]
        for j in range(4): e = z + V(2.4 * onda(w, j * .15) + l * 2, 9 + 6.4 * j); c.p(A, [E(*e, 3.6 if j % 2 else 2.2, 4.4), ('-', E(*e, 1.5 if j % 2 else .6, 2.2))], R=2, luz=.12)
    def capa_():
        a, b = 6 * onda(w, .1), 6 * onda(w, .4)
        c.p(C_, B(q(-38, -40), q(-58, -18), q(-66 + a * .4, 18), q(-80 + a, 56), q(-66 + a, 50), q(-60 + b, 72), q(-46 + a, 56), q(-34 + b, 78), q(-18, 60), q(0, 80), q(20, 60), q(36 + a, 78), q(48 + b, 56), q(62 + a, 72), q(68 + b, 48), q(82 + b, 54), q(67 + b * .4, 16), q(59, -18), q(40, -40), q(0, -48)), R=20, tex=.16)
        for u, v in ((-50, -70), (-40, -50), (-28, -30), (30, 32), (42, 52), (52, 70)): c.l(C_, [q(u * .9, -14), q(u, 20), q(v + (a if u < 0 else b) * .7, 56)], 2.4, 1, dentro=C_); c.l(C_, [q(u * .9 + 4, -10), q(u + 4, 20), q(v + 4 + (a if u < 0 else b) * .6, 46)], 1.6, 3, dentro=C_)
    def fuego(frente):
        o = V(X * .4, P0 - 8)
        if not frente: c.p(C_, E(*o, 66 * min(1.1, fu), 15), tono=0); anillo_luz(c, o, 66 * min(1.1, fu), 5, F, 3, .23); giro(c, F, o, 54 * min(1.1, fu), TAU * w / 3, 3, 2.4, 2, 2, .22)
        n = 9
        for j in range(n): a = (0 if frente else pi) + pi * (j + .5) / n; llama(c, o + V(cos(a) * 62 * min(1.1, fu), sin(a) * 14), 9, ((22 if frente else 44) + 16 * az(j, 3) - (8 if frente and 2 < j < 6 else 0)) * fu, w * 2 + az(j), F)
    if m == 'muerte' and i >= 4:  # se desarma y las almas se van
        v = min(1, (i - 3) / 4); u_ = v * v; cae = lambda a, b, alto=22: V(lerp(a[0], b[0], v), lerp(a[1], b[1], u_) - alto * sin(pi * min(1, v * 1.06))); z = max(0, 1 - (i - 3) / 6)
        if z > 0: c.p(C_, E(0, P0 - 6, 66 * z, 14 * z), tono=0); anillo_luz(c, V(0, P0 - 6), 66 * z, 4, F, 2, .22)
        for j in range(8): z > .1 and llama(c, V((j - 3.5) * 17 * z, P0 - 6), 8, (34 + 14 * az(j)) * z * z, w * 2 + az(j), F)
        h = 26 * (1 - .4 * v); c.p(C_, B((-84 * min(1, .5 + v), P0 + 1), (-60, P0 - h * .5), (-26, P0 - h * .9), (12, P0 - h), (50, P0 - h * .55), (86 * min(1, .5 + v), P0 + 1), (40, P0 + 3), (-40, P0 + 3)), R=12, tex=.2)
        for (a, b, L, g) in (((-60, -10), (-58, P0 - 5), 26, .16), ((70, 0), (60, P0 - 6), 26, -.22), ((-20, 40), (20, P0 - 4), 24, .05)): p = cae(a, b, 30); d = rot((L / 2, 0), g + (1 - v) * 5); c.p(H, T([p - d, p + d], 3.4, 3), R=3); [c.p(H, E(*(p + e * d), 4.6), R=4) for e in (-1, 1)]
        hombrera(cae((-50, -34), (-56, P0 - 26)), -.5 * v, -1); torax(cae((0, -10), (-18, P0 - 25), 16), -1.05 * v, 0); hombrera(cae((50, -34), (66, P0 - 24)), .7 * v, 1)
        for l, a, b, g0, g1 in ((-1, (-90, -44), (-92, P0 - 8), -2.8, -2.9), (1, (90, -48), (38, P0 - 9), -.3, .1)): mano_hueso(c, H, cae(a, b), lerp(g0, g1, v), 1 - .6 * v, l, 1.05)
        p = cae((2, -74), (24, P0 - 37), 26) - V(0, 5 * (i == 8)); a = (1 - v) * -1.2 + .14; craneo(p, a, .25 if v < 1 else 0, 'apagados', 0)
        e = min(1, (i - 3) / 6); f = V(lerp(2, 25, e), lerp(-104, P0 - 55, e * e) - 34 * sin(pi * e ** .8) - 5 * (i == 10)); corona_r(f if e < 1 else p + rot((1.5, -18), a), .14 + (1 - e) * 5, 0 if i > 5 else .6)
        for j in range(3):  # almas libres
            e = (i - 3.4) / 7.4 - .06 * j; r = 8.4 * min(1, max(0, 1.25 - e)); 0 < e < 1 and alma(V((-34, 4, 40)[j] * (1 + .5 * e) + 9 * onda(e * 1.3, j * .3), -20 - 104 * e ** .8 - 8 * j % 11), r, j * .3, 26 * (1 - .4 * e), 1.1)
        for l in (-1, 1): 6 <= i < 10 and nube(c, l * 62, P0 + 1, .15 + .22 * (i - 6), l, 13, CAPA, sem=l)
        return
    capa_(); fuego(False); brazo(-1, M0)
    # espinazo, cadera y faldón
    for j in range(7): v = 22 + 8.4 * j; o = lerp(q(0, v), V(X * .4, P0 - 12), j / 7.); c.p(H, E(o[0] + 1.5 * onda(w, j * .1), o[1], 6.4 - .3 * j, 4.4), R=4, luz=-.06); c.p(H, P(o + V(-10, -1), o + V(-4, -2.6), o + V(-4, 2), o + V(-9, 3)), R=2); c.p(H, P(o + V(11, -1), o + V(4, -2.6), o + V(4, 2), o + V(10, 3)), R=2)
    torax(q(0, -6), inc, pecho)
    # peto roto, cinturón con calavera y paños
    c.p(A, P(q(-38, -40), q(-14, -38), q(-10, -29), q(-17, -25), q(-14, -19), q(-24, -17), q(-26, -8), q(-34, -10), q(-41, -16)), R=6, tex=.12); c.l(O_, [q(-37, -39), q(-15, -37)], 2.4, 3); c.l(A, [q(-31, -32), q(-26, -26), q(-30, -18)], 1.6, 0, dentro=A)
    b = 5 * onda(w, .2); c.p(C_, B(q(-13, 30), q(14, 30), q(17 + b * .4, 52), q(13 + b, 70), q(7 + b, 60), q(1 + b, 78), q(-5 + b, 62), q(-13 + b, 70), q(-16 + b * .4, 50)), R=8, tex=.12, luz=.06); c.l(O_, [q(-9, 34), q(-10 + b * .5, 52), q(-7 + b, 62)], 1.6, 2, dentro=C_); c.l(O_, [q(10, 34), q(12 + b * .5, 52), q(10 + b, 62)], 1.6, 2, dentro=C_)
    for l in (-1, 1): c.p(A, P(q(l * 11, 24), q(l * 33, 20), q(l * 37, 38), q(l * 28, 53), q(l * 16, 42)), R=6, tex=.12, luz=.02 * l); c.l(O_, [q(l * 36, 38), q(l * 28, 52), q(l * 17, 42)], 2, 2)
    c.p(O_, P(q(-32, 19), q(0, 24), q(33, 19), q(34, 27), q(0, 33), q(-33, 27)), R=4, tex=.08); o = q(1, 28); c.p(H, B(o + V(-9, -2), o + V(-6, -9), o + V(6, -9), o + V(9, -2), o + V(5, 5), o + V(4, 9), o + V(-4, 9), o + V(-5, 5), n=4), R=6, luz=.08); [c.p(INK, E(*(o + V(u, -1)), 2.4, 2.8), tono=0, linea=False) for u in (-3.6, 3.8)]; c.p(INK, P(o + V(0, 2), o + V(1.6, 5), o + V(-1.4, 5)), tono=0, linea=False)
    if m == 'muerte' and i > 1:  # el pecho se abre
        o = q(0, -8); c.p(S_, destello(*o, (30, 40)[i - 2], 11, 9, .2), tono=3, linea=False, brilla=True); c.p(S_, destello(*o, 20, 8, 9, .2), tono=4, linea=False, brilla=True); haces(c, o, S_, [-2.7, -2.1, -1.5, -1, -.4, .3, 2.8], 24, 78 + 14 * (i - 2), 6); i == 3 and [alma(V((-34, 4, 40)[j], -22 - 8 * j % 11), 8, j * .3, 18, 1.1) for j in range(3)]
    hombrera(q(-51, -37), inc, -1); [c.p(H, E(*lerp(q(1, -34), q(4, -44) + cab, e), 5, 3.6), R=4, luz=-.1) for e in (0, .6)]
    h = q(3, -68) + cab; a = inc * .5 + ic; craneo(h, a, ab, ojos); i_ = m == 'muerte' and i == 3; corona_r(h + rot((1.5, -18), a) + (V(0, -14) if i_ else 0), a + (.3 if i_ else 0), .6 if m == 'golpe' else 1.3 if ojos == 'furia' else 1)
    fuego(True); brazo(1, M1); hombrera(q(52, -37), inc, 1)
    if m == 'carga':
        for j in range(14): u = (t + az(j)) % 1; a = TAU * az(j, 2); c.d(cos(a) * 66, P0 - 8 + sin(a) * 14 - 150 * u, F[3 + (u > .5)], 2, 3, True)
    if m == 'ataque':
        if i == 1:
            for j, (r, g) in enumerate(((84, 4), (96, 5), (108, 4))): c.p(F, T([pol(r, u, V(10, -28)) for u in np.linspace(-1.05, .25 + .08 * j, 12)], .8, g), tono=3 + (j == 1), linea=False, brilla=True)
        if i == 2:
            G = R5('4434cc 8a88ff c4d2ff f4faff ffffff')
            for j, (u, h, a) in enumerate(((36, 26, -.25), (84, 44, .02), (134, 30, .3))): p = V(u, P0 + 2); c.p(G, T([p, p + V(0, -h * .5)], 7, 5), R=6, brilla=True); mano_hueso(c, G, p + V(0, -h * .5), -pi / 2 + a, .85, 1 if j else -1, 1.05, G); c.p(F, E(*p, 16, 4.4), tono=3, linea=False, brilla=True)
    if m == 'golpe':
        for j in range(8): b = -pi * (j + .5) / 8; p = q(4, -30) + pol(50 + 24 * i + 14 * az(j), b); c.p(H if j % 2 else F, P(p + pol(6, b), p + pol(2.6, b + 1.7), p + pol(2.6, b - 1.7)), R=2, brilla=j % 2 == 0)


ESCAMA = R5('2a0812 7c1420 c62c1e f4683a ffc08a'); ESCAMA_ = R5('1c0610 52101c 8a1c1e c44028 f08a50'); MEMB = R5('16060e 44101e 7c1e24 bc3a22 f8863a'); ASTA = R5('1a1014 48302e 8c6a54 ccb08a fbeccc')


@jefe(440, 350, filas=dict(FILAS_J, mover=(8, 9)))
def dragon_igneo(c, s, t, m):  # dragón de costado con el pecho fundido y las alas chamuscadas; toma aire y escupe fuego. Al morir se estrella, se hace carbón y queda el cráneo con los cuernos
    R, D, M, K, F = ESCAMA, ESCAMA_, MEMB, ASTA, LAVA; P0 = 84
    i = cuadro(t, m, FILAS_J); X = y = inc = 0; a, f = .6, .1; hd, ah, ab = V(62, -52), 0, .15; luz = 2; ojos = 'normal'; w = t; fuego = 0; frio = 0
    if m == 'mover': a = cos(TAU * t); k = sin(TAU * t); f = 0 if k > 0 else .5 * abs(k); y = 8 * k; hd = V(62 + 3 * onda(t, .1), -52 - 7 * k); ah = .06 * onda(t, .3); ab = .15 + .08 * onda(t, .2)
    elif m == 'carga': k = onda(t); a, f = 1.02 + .04 * k, .06; y = (-6, -8, -7, -5)[i]; X = (0, -1, 1, 0)[i]; inc = -.1; hd = V(30 + k, -72 - k); ah = -.42; ab = .75 + .15 * k; luz = 3 + i % 2; ojos = 'furia'
    elif m == 'ataque': X, y, inc, a, f, hd, ah, ab, luz, fuego = ((-8, -8, -.16, 1.1, .05, V(20, -70), -.6, .35, 4, 0), (8, 0, .06, .35, .1, V(70, -44), .1, 1.15, 4, 1), (4, -2, .04, -.1, .2, V(72, -40), .12, 1.2, 4, 1.18), (0, 0, 0, .5, .1, V(64, -52), -.02, .4, 2, 0))[i]; ojos = 'furia'; w = .2 * i
    elif m == 'golpe': X, y, inc, a, f, hd, ah, ab, luz = ((-10, -4, -.16, .8, .6, V(28, -74), -.8, .95, 1), (-4, 0, -.05, .3, .4, V(48, -62), -.3, .5, 2))[i]; ojos = 'cerrados'; w = .4 * i
    else: w = .17 * i; X, y, inc, a, f, hd, ah, ab, luz = ((-8, -5, -.15, .8, .5, V(28, -76), -.9, 1, 3), (-6, -10, -.3, 1.1, .3, V(34, -78), -1.15, 1.2, 4), (0, 6, .35, 1.2, .5, V(64, -34), .5, .8, 2), (8, 28, .62, 1.3, .7, V(70, -20), .8, .6, 1))[min(i, 3)]; ojos = ('cerrados', 'grande', 'cerrados', 'cruz')[min(i, 3)]
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    def tubo(pts, rad, Q, barriga=2, puas_=1., z=1.):  # cuerpo entero: tubo de grosor variable con placas fundidas abajo y púas arriba
        S_ = suave(pts, 5); N = len(S_); r = [z * float(np.interp(k / 5, range(len(rad)), rad)) for k in range(N)]; d = [S_[min(k + 1, N - 1)] - S_[max(k - 1, 0)] for k in range(N)]; d = [e / max(1e-6, np.hypot(*e)) for e in d]; n = [V(-e[1], e[0]) for e in d]
        if puas_:
            for k in range(3, N - 2, 3): h = (6 + r[k] * .55) * puas_; b = S_[k] - n[k] * r[k] * .8; c.p(K, P(b + d[k] * (3 + h * .22), b - d[k] * (3 + h * .22), b - n[k] * h - d[k] * h * .5), R=3, luz=.04)
        c.p(Q, [C(S_[k], S_[k + 1], r[k], r[k + 1]) for k in range(N - 1)], R=18 * z + 1, tex=.14)
        for k in range(1, N - 1):  # escamas
            for e in (-.5, -.1): p = S_[k] - n[k] * r[k] * (-e if k % 2 else -e + .22); r[k] > 8 and c.l(Q, [p - d[k] * 2.6, p + n[k] * 2.2, p + d[k] * 2.6], 1.3, 1 if k % 3 else 3, dentro=Q)
        if barriga is not None:
            for k in range(1, N - 1):
                e0, e1 = S_[k] + n[k] * r[k] * .42, S_[k] + n[k] * r[k] * .96; g0, g1 = S_[k + 1] + n[k + 1] * r[k + 1] * .42, S_[k + 1] + n[k + 1] * r[k + 1] * .96; c.p(F, P(e0, e1, g1, g0), tono=0, linea=False, dentro=Q); c.p(F, P(lerp(e0, g0, .14), lerp(e1, g1, .14), lerp(e1, g1, .86) - n[k] * .6, lerp(e0, g0, .86)), tono=max(1, min(4, barriga - (k % 3 == 0) + (1 if k in (7, 8, 9, 10) else 0))), linea=False, brilla=barriga > 1, dentro=[F, Q])
        return S_, n, r
    def cabeza(o, a, ab, ojos, Q=R, Q_=D, viva=1):
        g = lambda u, v: V(*o) + rot((u * 1.08, v * 1.08), a); h0 = V(0, 6); j = lambda u, v: g(*(h0 + rot((u, v), .5 * ab)))
        c.p(K if viva else hacia(K, CARBON, .3), T(curva(g(2, -13), g(-12, -26), g(-20, -50)), 5, .8), R=5, luz=-.12)
        if viva:  # aletas de la mandíbula
            c.p(M, P(g(-8, -6), g(-36, -12), g(-28, -2), g(-40, 5), g(-26, 9), g(-30, 20), g(-6, 10)), R=5, tex=.12); [c.l(F, [g(-10, v * .4), g(-22, v * .8), g(-32, v)], 1.5, 2, brilla=True, dentro=M) for v in (-8, 4, 15)]
        c.p(Q_, B(j(-7, -3), j(10, -1), j(32, -2), j(41, -6), j(40, 3), j(26, 9), j(8, 11), j(-7, 7)), R=6, tex=.12); [c.p(DIENTE, P(j(u - 2.6, 0), j(u + 2.6, 0), j(u + 1, -h)), R=2) for u, h in ((36, 9), (28, 6), (20, 6), (12, 5))]
        if ab > .1: c.p(INK, P(g(4, 5), g(38, 4), j(35, 0), j(3, 1)), tono=0, linea=False); viva and ab > .3 and c.p(F, P(g(6, 6), g(30, 5), j(29, 0), j(6, 1)), tono=2 + (luz > 2) + (luz > 3), linea=False, brilla=True)
        [c.p(Q_, P(j(u, 7), j(u + 8, 8), j(u - 3, 17 + e)), R=3) for u, e in ((2, 1), (13, 3))]
        c.p(Q, B(g(-17, -5), g(-10, -15), g(4, -17), g(15, -11), g(28, -10), g(40, -9), g(47, -2), g(44, 5), g(32, 6), g(16, 7), g(2, 10), g(-13, 9)), R=11, tex=.12)
        for u, h in ((41, 10), (34, 6), (27, 6), (20, 5), (13, 5)): c.p(DIENTE, P(g(u - 2.8, 3.6), g(u + 2.6, 3.6), g(u, 4 + h)), R=2)
        c.l(Q, [g(4, 7), g(18, 5), g(34, 4), g(43, 4)], 1.6, 0, dentro=Q); c.p(INK, E(*g(41, -4), 2.2, 1.6), tono=0, linea=False); c.l(Q, [g(26, -7), g(34, -7)], 1.8, 4, dentro=Q)
        for u, v, e in ((-12, 9, 18), (-14, 3, 21), (-13, -4, 17)): c.p(K, P(g(u + 5, v - 3), g(u + 5, v + 3), g(u - e, v + 1 + (v > 5) * 5)), R=3)
        if viva: ojo_jefe(c, g(11, -5), 1, 7.6, AMBAR, ojos, a); c.p(Q, P(g(-2, -13), g(12, -11), g(24, -14), g(20, -7), g(10, -8), g(0, -8)), R=3, luz=.14)
        else: c.p(INK, B(g(4, -6), g(10, -10), g(18, -7), g(14, -1), g(6, -1), n=4), tono=0, linea=False)
        c.p(K if viva else hacia(K, CARBON, .1), T(curva(g(-7, -12), g(-30, -16), g(-46, -42), 12), 6.4, .8), R=6, luz=.06); [c.l(K, [g(-14 - 9 * e, -18 - 5 * e), g(-17 - 9 * e, -10 - 6 * e)], 1.5, 1, dentro=K) for e in (0, 1, 2)]
        return g, j
    def pata(pts, Q, r0, r1, garras=3):
        c.p(Q, T(pts, r0, r1), R=6, tex=.12); e = pts[-1]
        for j in range(garras): b = e + V((j - 1) * 4.6 + 1, 1.6); c.p(Q, T([e, b + V(0, 2)], r1 * .8, 2.4), R=3); c.p(K, P(b + V(-2, 2), b + V(2.4, 2), b + V(2 + j, 11)), R=2)
    def cola(pts, k=1.):
        S_, n, r = tubo(pts, (15, 12, 9, 6, 3), R, max(1, luz - 1), .8); e = S_[-1]; d = S_[-1] - S_[-3]; g = atan(d); [llama(c, e, 6 * k, h * k, w * 2 + j * .3, F, inc=g + b) for j, (b, h) in enumerate(((-.5, 20), (.45, 18), (0, 30)))]
    def atan(d): return math.atan2(d[1], d[0]) + pi / 2
    if m == 'muerte' and i >= 4:  # estrellado: se enfría, se hace carbón y se desmorona
        k = (i - 4) / 7; fr = min(1, k * 1.9); z = max(0, 1 - max(0, k - .34) * 1.75); Q, Q_ = hacia(R, CARBON, fr), hacia(D, CARBON, fr); M_ = hacia(M, CARBON, fr); g = lambda u, v: V(u, P0 - (P0 - v) * z)
        c.p(CARBON, B((-104, P0 + 2), (-66, P0 - 5 - 9 * (1 - z)), (-12, P0 - 7 - 15 * (1 - z)), (46, P0 - 5 - 10 * (1 - z)), (98, P0 + 2), (0, P0 + 6)), R=9, tex=.3)
        if z > .06:
            c.p(M_, B(g(-4, 44), g(4, 14), g(14, -18), g(24, 4), g(36, 0), g(54, -14), g(56, 10), g(68, 14), g(90, 10), g(82, 36), g(74, 60), g(40, 70)), R=8, tex=.16 + .3 * fr); [c.p(Q_, T([g(6, 40), lerp(g(6, 40), g(*e), .5) + V(0, -3 * z), g(*e)], 2.8 * z + .4, 1), R=2, linea=False) for e in ((14, -17), (54, -13), (89, 11))]
            tubo([g(-122, 74), g(-96, 78), g(-70, 72), g(-44, 62), g(-14, 56), g(14, 58), g(36, 68), g(50, 72)], (3, 7, 12, 18, 23, 22, 15, 12), Q, (3, 2, 2, 1)[min(3, int(k * 6))], .9 * z, z)
            c.p(M_, B(g(10, 42), g(-8, 34), g(-34, 26), g(-60, 40), g(-92, 48), g(-84, 60), g(-96, 74), g(-66, 72), g(-50, 82), g(-34, 72), g(-12, 82), g(2, 66)), R=9, tex=.16 + .3 * fr); [c.p(Q_, T(suave([g(9, 42), g(-20, 34 + e * .3), g(*b)], 3), 3 * z + .4, 1), R=2, linea=False, dentro=M_) for e, b in ((0, (-90, 48)), (20, (-94, 74)), (40, (-50, 81)))]
            for L in ([(-66, 50), (-58, 56), (-60, 62), (-50, 68), (-52, 75)], [(-59, 62), (-70, 66)], [(-22, 36), (-17, 46), (-22, 54), (-12, 62), (-14, 72)], [(-20, 54), (-32, 58), (-34, 66)], [(18, 42), (22, 52), (17, 59), (27, 68), (25, 75)], [(18, 58), (8, 64)]): fr > .2 and c.l(F, [g(*p) for p in L], 2.2, 3 if k < .4 else 2, brilla=True)
        cabeza(V(62, P0 - 13 + (3 if i == 4 else 0)), .1, .22, 'cruz', Q if k < .45 else hacia(ASTA, CARBON, .12), Q_ if k < .45 else hacia(ASTA, CARBON, .25), k < .45)
        for j in range(26):
            u = k * 1.6 - .6 * az(j)
            if 0 < u < 1: p = V((az(j, 1) * 2 - 1) * 92 + 10 * onda(u, az(j, 4)), P0 - 8 - 92 * u * (.5 + .6 * az(j, 2))); c.p(F if j % 3 else SOMB, E(*p, max(.8, 3.4 * (1 - u) * (.6 + .6 * az(j, 3)))), R=2, linea=False, brilla=j % 3 > 0)
        if i < 9: [nube(c, l * (64 if i < 7 else 70), P0 + 1, .2 * (i - 4), l, 18 - i, sem=l) for l in (-1, 1)]
        i > 7 and [llama(c, V(u, P0 - 12), 3.4, h * (1.2 - k), w * 3 + u, F) for u, h in ((-30, 16), (6, 20), (-64, 12))]
        return
    lado = 1; ala3(c, D, hacia(M, CARBON, .35), *q(12, -20), lado, a * .9 + .12, f, 3.7, K); cola([q(-36, 26), q(-62, 42 + 4 * onda(w)), q(-92, 40 + 9 * onda(w, -.15)), q(-114, 18 + 12 * onda(w, -.3)), q(-122, -10 + 13 * onda(w, -.42))])
    z = 5 * onda(w, .3); pata([q(-16, 34), q(-4, 52), q(-14 - z * .4, 64), q(-6 - z * .6, 73)], D, 11, 5); pata([q(34, 4), q(36, 24), q(52, 28 + z * .5)], D, 8, 4.6)
    n0 = q(28, -18); h_ = V(X, y) + hd; b = h_ + rot((-9, 0), ah); d = V(cos(ah), sin(ah)); S_, n, r = tubo([q(-36, 26), q(-10, 16), q(16, 0), n0, lerp(n0, b, .5) + V(15, 6) * (1 if hd[0] > 45 else 1.5), b - d * 9 + V(2, 8), b], (17, 24, 27, 20, 14, 12, 11), R, luz)
    for L in ([(20, -10), (28, 2), (22, 12)], [(8, 0), (14, 10), (8, 20)], [(-8, 8), (0, 20)]): c.l(F, [q(*p) for p in L], 2, luz, brilla=luz > 1, dentro=R)  # grietas al rojo
    g, j = cabeza(h_, ah, ab, ojos)
    c.p(R, E(*q(-33, 30), 17, 20, .5 + inc), R=14, tex=.14); pata([q(-32, 36), q(-20, 56), q(-34 + z * .5, 68), q(-26 + z, 77)], R, 12, 5.4); c.p(R, E(*q(20, 0), 14, 13), R=11, tex=.14, luz=.04); pata([q(22, 6), q(16, 30), q(36, 38 - z * .5)], R, 9, 5)
    pun, _ = ala3(c, R, M, *q(0, -14), -1, a - inc * .5, f, 4.1, K)
    for k, e in enumerate(pun): llama(c, e, 3.6, 10 + 5 * az(k), w * 2 + k * .27, F)
    if m == 'carga':
        o = g(44, 14)
        for k in range(16): u = (t + az(k)) % 1; b_ = -.9 + 1.9 * az(k, 2); c.d(*(o + pol(74 * (1 - u), b_)), F[3 + (u > .6)], 2 + (k % 3 == 0), 2, True)
        c.p(F, destello(*o, 9 + 3 * onda(t), 3.4, 6, t), tono=4, linea=False, brilla=True)
    if fuego:
        o = g(38, 10); e = ah + .2; L = 78 * fuego; h = lambda u, v: o + rot((u * L, v * fuego), e); k = 3 * (i - 1)
        for z_, to in ((1, 1), (.86, 2), (.66, 3), (.42, 4)): c.p(F, B(h(-.06, -5 * z_), h(.26, -11 * z_), h(.52, (-19 + k) * z_), h(.8 * z_, -28 * z_), h(1.0 * z_, -17 * z_), h(.93 * z_, -6 * z_), h(1.1 * z_, (3 + k) * z_), h(.94 * z_, 11 * z_), h(1.02 * z_, 23 * z_), h(.74 * z_, 25 * z_), h(.44, 14 * z_), h(.2, 9 * z_), h(-.06, 6 * z_)), tono=to, linea=to == 1, brilla=True)
        for k in range(9): c.p(F, E(*h(.7 + .55 * az(k), 58 * (az(k, 2) - .5)), 1.4 + 2.4 * az(k, 3)), tono=2 + k % 3, linea=False, brilla=True)
    if m == 'ataque' and i == 3: [c.p(SOMB, E(*(g(48, 2) + V(9 * k, -7 * k - 4 * (k % 2))), 6 - k), R=4, tex=.2) for k in range(4)]
    if m == 'golpe' or (m == 'muerte' and i < 2):
        for k in range(8): b_ = -pi * (k + .5) / 8; p = q(14, -16) + pol(46 + 22 * i + 14 * az(k), b_); c.p(R if k % 2 else F, P(p + pol(6, b_), p + pol(3, b_ + 1.7), p + pol(3, b_ - 1.7)), R=2, brilla=k % 2 == 0)
