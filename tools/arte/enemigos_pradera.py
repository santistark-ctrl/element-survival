"""Enemigos que aparecen en la Pradera, con sus cuatro animaciones. Mismas reglas que enemigos.py."""
from enemigos import *

SOMB = R5('3a2a34 6a5560 a08c90 ccbcb8 f0e6dc')  # polvo
def polvo(c, x, y, k, l=1, R=SOMB, n=3, r=4.6):
    """Nubecita que se levanta al caer. k = avance 0..1, l = hacia qué lado."""
    for j in range(n): c.p(R, E(x + l * (9 * k + j * 4.6), y - j * 2 - 6 * k, max(.8, (r - j) * (1 - .62 * k))), R=4, tex=.2)
def hop(t, *v): return tramo(t * 8 / 7, *v)  # clave por cuadro para los ciclos de ocho


@enemigo(72, 72, filas=dict(FILAS, muerte=(8, 15)))
def orbe_azul(c, s, t, m):  # gota viva: cresta de ola que rompe hacia adelante, remolino en la panza y dos manos de agua sueltas
    R = R5('0a1a4a 1b4fb8 2f8bf2 7cd0ff ecfbff'); D = R5('0a1a4a 143c94 2468cc 4aa8f4 b8ecff'); F = R5('2f74c0 8cc8f4 d8f4ff ffffff ffffff'); P0 = 16
    w = h = 1; inc = X = y = cr = 0; ab = 0; ojos = 'normal'; mano = [(-1.36, .42), (1.4, .36)]; i = int(t * {'ataque': 4, 'golpe': 2, 'muerte': 8, 'mover': 8}[m] + 1e-6)
    if m == 'mover': b = onda(t); y = 2.2 * b; h = 1 + .06 * onda(t, .25); w = 1 - .05 * onda(t, .25); inc = .07 + .05 * onda(t, -.15); cr = .1 + .16 * onda(t, -.2); mano = [(-1.36, .42 - .2 * onda(t, -.12)), (1.4, .36 - .2 * onda(t, .1))]
    elif m == 'ataque': w, h, inc, X, y, cr, ab = ((1.16, .8, -.22, -2, 3, -.42, .1), (.94, 1.16, .3, 3, -4, .3, 1), (1.08, 1.06, .46, 6, -1, .5, 1.15), (1.05, .95, .12, 2, 1, .1, .3))[i]; ojos = ('normal', 'furia', 'furia', 'normal')[i]; mano = ([(-1.5, .1), (.95, .75)], [(-1.2, .7), (1.7, -.35)], [(-1.1, .8), (1.75, .1)], [(-1.36, .4), (1.5, .3)])[i]
    elif m == 'golpe': w, h, inc, X, cr = ((.84, 1.02, -.36, -4, -.2), (1.12, .9, -.1, -1, .24))[i]; ojos = 'cerrados'; mano = ([(-1.2, -.3), (1.2, -.5)], [(-1.4, .1), (1.4, 0)])[i]
    if m == 'muerte' and i:  # revienta en corona y queda un charco con ondas
        k = (i - 1) / 6; a = s * (.75, 1, 1.18, 1.24, 1.2, 1.08, .9)[i - 1]; z = (13, 19, 16, 9, 3, 0, 0)[i - 1]
        c.p(R, E(0, P0, a, a * .27), R=3, luz=.05); c.p(D, E(1, P0 + .6, a * .74, a * .16), R=3, linea=False)
        for u in (.45, .85): r = a * ((k * 1.3 + u) % 1); c.p(R, [E(0, P0 + .2, r, r * .27), ('-', E(0, P0 + .2, max(.1, r - 1.6), max(.05, r * .27 - .8)))], tono=3, linea=False, dentro=[R, D])
        if z:
            for j in range(9): u = pi * (j + .5) / 9; x = cos(u) * a * .82; H_ = z * (.6 + .5 * az(j, 3)); c.p(R, B((x - 2.6, P0 + 1), (x * 1.18 - 1.5, P0 - H_ * .6), (x * 1.42, P0 - H_), (x * 1.18 + 1.7, P0 - H_ * .5), (x + 2.6, P0 + 1)), R=3, luz=.1); c.p(F, E(x * 1.42, P0 - H_, 1.7), tono=3, linea=False)
        gotas(c, R, 9, s * 2.3, min(1, .16 + k), P0 - 9, 1.05, 2)
        if i < 6:
            for x in (-3.4, 5): y1 = P0 - 5 - 26 * sin(pi * min(1, k * 1.35)) * .8; c.p(BLANCO, E(x + x * k, y1, 3), R=3); c.d(x + x * k, y1 - 1, INK[0], 2, 2)
        return
    if m == 'muerte': w, h, ojos, cr = .88, 1.16, 'grande', -.3; mano = [(-1.35, -.4), (1.35, -.4)]
    q = lambda u, v: V(X, y) + rot((u * s * w, v * s * h), inc)
    if m == 'mover':  # gotas que se quedan atrás
        for j in range(3): u = (t + j / 3) % 1; c.p(R, E(-8 + 7 * j - 3 * u, y + s * 1.02 + 9 * u, max(.8, 2 * (1 - u)), max(.8, 2.4 * (1 - u))), R=2)
    def zarpa(p):
        c.p(R, [E(*p, 3.4, 3)] + [C(p, p + V(4.6 * cos(a_), 4.6 * sin(a_)), 1.6, 1) for a_ in ((-.9, -.1, .7) if m != 'golpe' else (-2, -1.3, -.6))], R=3, luz=.08); c.d(p[0] - 1, p[1] - 2, R[4])
    zarpa(q(*mano[0]))  # manos sueltas; la de atrás va detrás del cuerpo
    k_ = lambda u, v, f=1.: (u + cr * f, v)
    c.p(R, B(q(-1, .22), q(-1, -.18), q(-.84, -.62), q(-.56, -.98), q(*k_(-.2, -1.32, .3)), q(*k_(.24, -1.58, .7)), q(*k_(.7, -1.6)), q(*k_(1.06, -1.32)), q(*k_(1.14, -.96, 1.2)), q(*k_(.86, -1.14)), q(*k_(.6, -1.1, .6)), q(.56, -.9), q(.78, -.64), q(.98, -.26), q(1.03, .16), q(.87, .62), q(.46, .94), q(0, 1.04), q(-.46, .94), q(-.87, .62)), R=s * .8, luz=-.04)
    c.p(D, B(q(-.86, .3), q(-.5, .08), q(0, .5), q(.5, .42), q(.86, .3), q(.7, .7), q(.2, .96), q(-.4, .88)), R=6, linea=False, dentro=R, luz=-.06)  # agua honda
    c.p(R, B(q(-.62, .66), q(-.3, .86), q(.24, .9), q(.62, .68), q(.24, .76), q(-.28, .72)), tono=3, linea=False, dentro=[R, D])  # luz que se junta abajo
    giro = TAU * t if m == 'mover' else 0; c.l(R, [q(-.46 + .3 * (1 - j / 11) * cos(giro + j * .62), .2 + .26 * (1 - j / 11) * sin(giro + j * .62)) for j in range(12)], 1.2, 3, dentro=[R, D])
    c.l(R, [q(*k_(-.3, -1.02, .2)), q(*k_(.1, -1.28, .5)), q(*k_(.5, -1.36, .8)), q(*k_(.82, -1.26))], 1.4, 1, dentro=R)
    c.p(R, B(q(-.8, -.36), q(-.6, -.72), q(-.34, -.94), q(-.44, -.62), q(-.6, -.3)), tono=4, linea=False, dentro=R); c.p(R, E(*q(-.78, -.08), 1.1, 1.5), tono=4, linea=False, dentro=R)
    for j, (u, v, f, r) in enumerate(((-.06, -1.42, .4, 1.9), (.24, -1.62, .7, 2.5), (.64, -1.68, 1, 2.6), (1, -1.42, 1, 2.3), (1.17, -1, 1.2, 1.7))): p = q(*k_(u, v, f)); c.p(F, E(*p, r * (1 + .16 * sin(t * TAU * (m == 'mover') + j * 2))), R=2.4)
    for l, u in ((-1, .06), (1, .66)): ojo_vivo(c, q(u, -.18), l, 3.7, R, ojos)
    p = q(.42, .38); O_ = R5('081036 10205a 24408c 7cd0ff ffffff')
    if ab > .5: c.p(O_, B(p + V(-5.6, -3.4), p + V(0, -2), p + V(6, -4), p + V(5.6, 2), p + V(.6, 5.4 * ab), p + V(-4.6, 2.4)), tono=1); colmillos(c, p[0], p[1] - 2.8, 4.8, 4, 2.6); c.p(F, E(p[0] + .4, p[1] + 3.4 * ab, 2.6, 1.4), tono=1, linea=False, dentro=O_)
    elif m == 'golpe' or ojos == 'grande': c.p(O_, E(*p, 2.2, 2.6), tono=1, linea=False)
    else: c.l(INK, [p + V(-4.4, -1), p + V(-1, 1), p + V(2.4, .8), p + V(5, -1.6)], 1.5); c.p(DIENTE, P(p + V(-2.4, 0), p + V(-.2, .8), p + V(-1.5, 3)), tono=3, linea=False)
    zarpa(q(*mano[1]))
    if m == 'golpe': gotas(c, R, 6, s * 1.7, .4 + .35 * t, -s * .5, .4, 4)
    if m == 'ataque' and i == 2:
        for j in range(5): p = V(X + 17, -4) + pol(5 + 4 * az(j), -1.1 + .5 * j); c.p(F, E(*p, 1.6 - .16 * j), R=2)


@enemigo(68, 60, filas=dict(FILAS, mover=(8, 11), muerte=(8, 15)))
def larva(c, s, t, m):  # gusano acorazado: anillos gordos con púas, mandíbulas y una panza que brilla
    R = R5('1e2a0a 5c7c1a a8c034 dcec64 faffc8'); O = R5('4a1c08 b04a10 f08a24 ffc45a fff0b0'); K = R5('1a0a14 4a1c2c 84343c c86a54 f8b890'); N = R5('3a5a08 8ac81a d0f43c f4ff9a ffffe0'); P0 = 12
    n = 6; r_ = [3.4, 4.7, 5.6, 6, 5.8, 5.5]; ab = .25; ojos = 'normal'; i = int(t * {'ataque': 4, 'golpe': 2, 'muerte': 8, 'mover': 8}[m] + 1e-6); ch = 1
    if m == 'mover':  # la joroba viaja de la cola a la cabeza
        g = [max(0, sin(TAU * (t - .13 * j))) ** 1.3 for j in range(n)]; q = [V(-16 + 6.3 * j + 2.6 * sin(TAU * (t - .13 * j) + 1.2), P0 - r_[j] - 7.4 * g[j]) for j in range(n)]; ab = .2 + .2 * onda(t * 2)
    elif m == 'ataque':
        q = [[V(*p) for p in L_] for L_ in ([(-13, 8), (-9, 7), (-4, 6), (0, 1), (-1, -6), (3, -11)], [(-15, 9), (-10, 7), (-4, 5), (1, 1), (4, -6), (9, -10)], [(-16, 9), (-10, 7), (-3, 5), (4, 3), (10, 1), (16, 1)], [(-16, 9), (-10, 7), (-4, 6), (2, 5), (7, 4), (13, 4)])][i]; ab = (.5, 1.3, .1, .5)[i]; ojos = ('normal', 'furia', 'furia', 'normal')[i]
    elif m == 'golpe': q = [[V(*p) for p in L_] for L_ in ([(-13, 7), (-10, 5), (-6, 1), (-2, -2), (2, 0), (6, 4)], [(-15, 9), (-10, 7), (-5, 4), (0, 3), (5, 4), (10, 5)])][i]; ojos = 'cerrados'; ab = .7
    else:  # se enrosca, se infla y revienta en baba
        ojos = 'cruz' if i else 'cerrados'; f = (0, .5, 1, 1.05)[min(i, 3)]; ch = (1, 1, 1.06, 1.3)[min(i, 3)]
        if i >= 4:
            k = (i - 4) / 3; a = s * (1.15, 1.4, 1.5, 1.45)[i - 4]
            for j in range(6): u = j * TAU / 6 + .4; c.p(R, E(cos(u) * a * .8, P0 - 1 + sin(u) * 2, 4.6, 2.2), R=3)
            c.p(R, E(0, P0 - 1.4, a, 3.6), R=4, luz=.1); c.p(N, E(-2, P0 - 2, a * .5, 1.7), tono=2, linea=False, brilla=True); gotas(c, N, 9, s * 2.7, min(1, .2 + k * .8), P0 - 9, 1, 5)
            for j, (x, l) in enumerate(((-11, -1), (8, 1))):  # quedan los anillos partidos
                p = V(x + l * 5 * k, P0 - 3 - 15 * sin(pi * min(1, .25 + k * .85))); c.p(R, B(p + rot((-4.6, 1), l * (.4 + k)), p + rot((0, -4.4), l * (.4 + k)), p + rot((4.6, 1), l * (.4 + k)), p + rot((0, -1.4), l * (.4 + k))), R=3); c.p(K, P(p + rot((-1.5, -3.4), l * (.4 + k)), p + rot((0, -7.6), l * (.4 + k)), p + rot((1.5, -3.4), l * (.4 + k))), R=2)
            h = V(1 + 7 * k, P0 - 5.4 - 20 * sin(pi * min(1, .3 + k * .75))); c.p(K, E(*h, 5, 4.6), R=5); cerrado(c, h + V(2, 0), 1, 3, True); return
        L0 = [V(-15 + 6 * j, P0 - r_[j] - 2 * f) for j in range(n)]; L1 = [V(0, 3) + pol(7.6, 2.4 - j * .98) for j in range(n)]; q = [lerp(a, b, min(1, f)) for a, b in zip(L0, L1)]
    d = [q[min(j + 1, n - 1)] - q[max(j - 1, 0)] for j in range(n)]; a_ = [math.atan2(*x[::-1]) for x in d]
    c.p(K, P(q[0] + rot((-2, -2), a_[0]), q[0] + rot((-8, -4.6 - 1.5 * onda(t)), a_[0]), q[0] + rot((-1, 2), a_[0])), R=2)  # aguijón de la cola
    for j in range(n):
        p, a, r = q[j], a_[j], r_[j] * ch; g = lambda u, v: p + rot((u * r, v * r), a)
        if m != 'muerte' or i < 2:
            for l in (-.45, .5): b = onda(t * (m == 'mover'), j * .2 + l) * 1.1; c.p(K, [C(g(l, .7), g(l, .7) + V(b, 3.4), 1.3, .8)], R=1.4)
        if j < n - 1:
            c.p(K, P(g(-.55, -.8), g(-1.1, -1.85), g(.4, -.86)), R=2, luz=.12)  # púa
            c.p(R, E(*p, r * 1.02, r), R=r, luz=-.03, tex=.06); c.p(N, B(g(-.7, .5), g(0, .4), g(.7, .5), g(.4, .95), g(-.4, .95)), R=3, linea=False, dentro=R, brilla=True, luz=-.1); c.l(R, [g(.3, -.9), g(.56, -.3), g(.5, .5)], 1.2, 1, dentro=[R, N])
            c.p(O, E(*g(-.16, -.1), r * .27, r * .3), R=2, linea=False, dentro=R, luz=.1); c.p(R, E(*g(-.3, -.62), r * .3, r * .15, a - .3), tono=4, linea=False, dentro=R)
    p, a = q[-1], a_[-1] * .55; g = lambda u, v: p + rot((u, v), a)
    for l in (-1, 1): c.p(K, T(curva(g(1.5 + l * 1.4, -4.4), g(2 + l * 2, -8.6), g(5 + l * 2.4, -10 + (onda(t, .1 * l) if m == 'mover' else 0))), 1, .7), R=1.2); c.p(O, E(*g(5.4 + l * 2.4, -10.2 + (onda(t, .1 * l) if m == 'mover' else 0)), 1.3), tono=3, linea=False, brilla=True)
    c.p(K, B(g(-5, -1), g(-3.6, -5), g(1.4, -6), g(5.6, -3.8), g(6.4, .4), g(4, 4.4), g(-1, 5.2), g(-4.6, 3)), R=6, luz=.02, tex=.08); c.p(K, B(g(-2.6, -4.6), g(1.4, -5.4), g(4.6, -3.8), g(1, -3.6)), tono=3, linea=False, dentro=K)
    for l, u in ((-1, .4), (1, 4.1)): ojo_malo(c, g(u, -.7), l, 2.6, AMBAR, ojos, a, False)
    for l in (-1, 1): z = .55 + .6 * ab; b0 = g(5, 2 + l * 2.2); c.p(O, T(curva(b0, b0 + rot((4.4, l * 5.4 * z), a), b0 + rot((8, l * (3 * z - 2.4)), a)), 1.8, .6), R=1.6, luz=.02)
    if m == 'golpe': gotas(c, N, 5, s * 1.6, .4 + .35 * t, -2, .4, 4)


@enemigo(92, 80, filas=dict(FILAS, muerte=(8, 14)))
def orbe_verde(c, s, t, m):  # brote carnívoro: bulbo con boca de atrapamoscas, dos hojas que aletean y raíces por patas
    R = R5('10301c 2a7034 4fb046 a4e060 ecffb4'); H = R5('12381a 2f7f2a 74c430 c0ee5c f6ffc8'); P_ = R5('4a0a34 a02468 e44c94 ff96c0 ffe0ee'); M = R5('24140c 5a3820 8c6038 c09a60 ecd8a8'); S_ = R5('2c1e10 6a5024 9c8038 ccb468 f0e4b0'); P0 = 18
    w = h = 1; inc = X = z = al = 0; ab = 0; ojos = 'normal'; paso = 0; i = int(t * {'ataque': 4, 'golpe': 2, 'muerte': 8, 'mover': 8}[m] + 1e-6)
    if m == 'mover': z = hop(t, 0, 3, 7, 8, 5, 0, 0, 0); w = hop(t, 1.1, .94, .95, 1, .98, 1.13, 1.04, 1.04); h = hop(t, .88, 1.08, 1.05, 1, 1.04, .86, .97, .96); al = hop(t, .1, -.5, -.3, .3, .7, .5, .1, .1); inc = .05 + .05 * onda(t); paso = onda(t)
    elif m == 'ataque': w, h, inc, X, z, al, ab = ((1.12, .84, -.2, -2, 0, -.5, 0), (.98, 1.1, .16, 4, 6, .7, 1), (1.1, .98, .3, 8, 3, .2, .12), (1.05, .93, .06, 2, 0, 0, 0))[i]; ojos = ('normal', 'furia', 'furia', 'normal')[i]
    elif m == 'golpe': w, h, inc, X, al = ((.88, 1.04, -.3, -3, .9), (1.1, .9, -.08, 0, .3))[i]; ojos = 'cerrados'
    else:
        ojos = 'grande' if i == 0 else 'cruz'; w, h, inc, al = ((.94, 1.1, -.12, .9), (1.04, .96, -.2, .2), (1.08, .8, -.3, -.6), (1.06, .62, -.36, -1), (1.04, .46, -.4, -1.2), (1, .36, -.4, -1.3), (.96, .3, -.4, -1.3), (.9, .26, -.4, -1.3))[i]
        if i > 1: R = [mez(a, b, min(1, (i - 1) / 3.4)) for a, b in zip(R, S_)]; H = [mez(a, b, min(1, (i - 1) / 4)) for a, b in zip(H, S_)]
    q = lambda u, v: V(X, P0 - z) + rot((u * s * w, (v * s - P0) * h), inc)
    # raíces
    for j, (x, l) in enumerate(((-.62, -1), (.5, 1), (-.08, -.4), (.86, 1))): u = paso * (1 if j % 2 else -1); a = q(x, .7); b = V(a[0] + l * 3 + u * 2, P0 - z * .55 - max(0, u) * 2); c.p(M, T(curva(a, a + V(l * 3.4, 2), b), 2.4, 1.2), R=2, luz=-.08); c.p(M, C(b, b + V(l * 2.6, .6), 1.2, .7), R=1.4)
    # hojas grandes que aletean, con nervadura
    def hoja(l, a0, largo, ancho, x=0, Ram=None):
        Ram = Ram or H; b = q(x, -.86); a = -pi / 2 + l * (.86 + a0 * .62) + inc; g = lambda u, v: b + rot((u * largo, v * ancho * l), a)
        c.p(Ram, B(g(0, 0), g(.22, -.62), g(.55, -.86), g(.84, -.56), g(1.06, .16), g(.8, .5), g(.46, .62), g(.16, .34)), R=ancho * .6, luz=.04); c.l(Ram, [g(.04, 0), g(.4, -.08), g(.72, -.04), g(1, .14)], 1.4, 1, dentro=Ram)
        for u in (.32, .54, .74): c.l(Ram, [g(u, -.06), g(u + .12, -.5)], 1, 1, dentro=Ram); c.l(Ram, [g(u, -.06), g(u + .12, .34)], 1, 3, dentro=Ram)
    if m != 'muerte' or i < 3: hoja(-1, al, 23, 9, -.12)
    # bulbo con gajos
    c.p(R, B(q(-1.02, .1), q(-.94, -.42), q(-.6, -.82), q(-.14, -1.02), q(.24, -1), q(.66, -.8), q(.96, -.4), q(1.03, .1), q(.88, .58), q(.5, .9), q(0, .98), q(-.52, .9), q(-.9, .58)), R=s * .85, luz=-.03, tex=.06)
    for x0, x1, x2 in ((-.1, -.72, -.5), (-.04, -.36, -.26)): c.l(R, curva(q(x0, -.98), q(x1, -.2), q(x2, .9)), 1.3, 1, dentro=R)
    c.l(R, curva(q(.1, -.98), q(.98, -.6), q(.96, .3)), 1.2, 3, dentro=R); c.p(R, B(q(-.74, -.3), q(-.56, -.66), q(-.32, -.84), q(-.4, -.54), q(-.58, -.22)), tono=4, linea=False, dentro=R)
    # boca de atrapamoscas: labio rosado y pestañas que hacen de dientes
    b, e = q(.34, .26), .08 + .95 * ab; u_ = lambda x, y: b + rot((x * w, y), inc)
    if ab > .5:
        c.p(R, B(u_(-13, -1), u_(-8, -11 * e), u_(3, -14 * e), u_(13, -9 * e), u_(17, 0), u_(12, 9 * e), u_(2, 12 * e), u_(-9, 8 * e)), R=5, luz=.08); c.p(P_, B(u_(-10, 0), u_(-6, -8.4 * e), u_(3, -11 * e), u_(11, -7 * e), u_(14, 0), u_(10, 6.6 * e), u_(2, 9 * e), u_(-7, 6 * e)), R=5, tono=None, luz=-.25); c.p(P_, E(*u_(3, 3.4), 6, 3.4), tono=3, linea=False, dentro=P_); c.p(P_, E(*u_(2, 0), 4.4, 3), tono=0, linea=False, dentro=P_)
        for j in range(6): x = -7.4 + j * 3.9; y0 = -7.6 * e * (1 - ((x - 3) / 13) ** 2) - 1.4; y1 = 6 * e * (1 - ((x - 3) / 13) ** 2) + 1.4; c.p(DIENTE, P(u_(x - 1.5, y0), u_(x + 1.5, y0), u_(x + .7, y0 + 5.4)), tono=3); c.p(DIENTE, P(u_(x - 1.5, y1), u_(x + 1.5, y1), u_(x + .7, y1 - 5)), tono=3)
    else:
        L_ = [u_(-8, -1.4), u_(-3.6, 1.4), u_(2.4, 2), u_(7, .4), u_(9.4, -2)]; c.l(P_, [p + V(0, .3) for p in L_], 3, 1, dentro=R); c.l(INK, L_, 1.4)
        for j, p in enumerate((u_(-5.6, .4), u_(-1.6, 1.7), u_(2.8, 1.9), u_(7, .6))): d = -1 if j % 2 else 1; c.p(DIENTE, P(p + V(-1.3, 0), p + V(1.3, 0), p + V(.2, 3 * d)), tono=3)
    if ab < .5 or i != 1 or m != 'ataque':
        for l, x in ((-1, .04), (1, .64)): ojo_vivo(c, q(x, -.26), l, 4, R, ojos, iris=H)
    else:
        for l, x in ((-1, -.02), (1, .62)): ojo_vivo(c, q(x, -.6), l, 3.6, R, 'furia', iris=H)
    # cáliz de hojas que abraza el bulbo por abajo
    for x, v, l, k in ((-.7, .74, -1, 1), (.7, .74, 1, .9), (-.32, .98, -.5, .8), (.32, .98, .5, .74), (0, 1.02, 0, .72)): p = q(x, v); c.p(H, B(p + V(-4.2, 0), p + V(-3.2 + l * 2, -5 * k * h), p + V(l * 5.4, -9 * k * h), p + V(3.2 + l * 2, -4.4 * k * h), p + V(4.2, 0), p + V(0, 1.6)), R=3, luz=-.04)
    # hoja de adelante y pimpollo
    if m != 'muerte' or i < 4: hoja(1, al * .9, 21, 8.4, .1)
    if m != 'muerte' or i < 2:
        p = q(0, -.96); d = rot((0, -1), inc + .3 * al - .1); n_ = V(-d[1], d[0]); c.p(P_, B(p + n_ * -3.4, p + d * 6 - n_ * 4.2, p + d * 11.6, p + d * 6 + n_ * 4.2, p + n_ * 3.4), R=4, luz=.05); c.p(P_, B(p, p + d * 7 - n_ * 2, p + d * 11.6, p + d * 6.4 + n_ * 1.6), tono=3, linea=False, dentro=P_); c.p(H, B(p - n_ * 4.4, p + d * 4.6 - n_ * 3.6, p + d * 1.4, p + d * 4.6 + n_ * 3.6, p + n_ * 4.4, p - d * 1.6), R=2.4)
    if m == 'golpe' or (m == 'muerte' and i):  # hojitas y pétalos que se sueltan
        k = .35 + .4 * t if m == 'golpe' else min(1, i / 6)
        for j in range(4 if m == 'golpe' else 7):
            a = -2.7 + 2.3 * j / 6 + .4 * az(j, 9); d = (17 + 15 * az(j, 1)) * k; p = V(cos(a) * d * 1.25, -8 + sin(a) * d + 30 * k * k * (.6 + .5 * az(j, 2))); g_ = j + 5 * k; r = 3.4 * (1 - .35 * k)
            p[1] = min(p[1], P0 - 1); c.p(P_ if j % 3 == 1 else H, B(p + rot((-r * 1.3, 0), g_), p + rot((0, -r * .7), g_), p + rot((r * 1.3, 0), g_), p + rot((0, r * .7), g_)), R=2, luz=.05)


@enemigo(92, 76, filas=dict(FILAS, mover=(8, 12), muerte=(8, 15)))
def arana(c, s, t, m):  # peluda, de patas largas con bandas y un reloj de arena que brilla en el lomo
    R = R5('140a14 3e2430 6e4448 ac786a eccaa0'); O = R5('4a1408 b0400c f08020 ffc050 fff0b0'); V_ = R5('2c5a10 7ab81c c8f03c f0ff90 ffffe0'); P0 = 15
    X = y = inc = 0; ab = .3; ojos = 'normal'; i = int(t * {'ataque': 4, 'golpe': 2, 'muerte': 8, 'mover': 8}[m] + 1e-6)
    cerca = [(-20, 14), (-8, 15.6), (10, 15.6), (23, 13)]; lejos = [(-14, 10), (-3, 11), (14, 11), (26, 9)]; rod = 1.; l1, l2 = 13.5, 14.5
    if m == 'mover':
        def pie(p, f): u = (t + f) % 1; k = (u - .5) * 2; return V(p[0] + (4.6 - 18.4 * u if u < .5 else -4.6 + 9.2 * k), p[1] - (0 if u < .5 else 6.4 * sin(pi * k)))
        cerca = [pie(p, (j % 2) * .5 + .06 * j) for j, p in enumerate(cerca)]; lejos = [pie(p, .5 - (j % 2) * .5 + .06 * j) for j, p in enumerate(lejos)]; y = 1.1 * onda(t * 2); inc = .03 * onda(t); ab = .3 + .2 * onda(t * 2)
    elif m == 'ataque':
        X, y, inc, ab = ((-4, 3, .1, .2), (-1, -5, -.52, 1.2), (7, -1, .16, 1.3), (2, 0, .03, .5))[i]; ojos = 'furia'
        if i == 1: cerca[3], lejos[3], cerca[2], lejos[2] = (24, -17), (29, -12), (15, -20), (20, -16)
        if i == 2: cerca[3], lejos[3], cerca[2], lejos[2] = (32, 9), (34, 5), (20, 14), (24, 9)
    elif m == 'golpe': X, y, inc, ab = ((-4, 4, -.2, .9), (-1, 1, -.06, .6))[i]; ojos = 'cerrados'; e_ = (1.16, 1.05)[i]; cerca = [(a * e_, b) for a, b in cerca]; lejos = [(a * e_, b) for a, b in lejos]
    def pata(cad, pie, l, atras, k=0):
        a, b = V(*cad), V(*pie); d = 1 if b[0] < a[0] else -1
        if m == 'muerte' and i >= 2: rod_ = a + V(l * (7 + 3 * (1 - k)), -9 + 3 * k); z = b
        else: rod_, z = ik(a, b, l1, l2, d)
        pts = [a, lerp(a, rod_, .55), rod_, lerp(rod_, z, .5), z]; c.p(R, T([a, rod_], 2.3, 1.7) + T([rod_, z], 1.7, .8), R=2, luz=-.2 if atras else .05)
        for f, g in ((.86, 1.9), (1.32, 1.5)): p = lerp(a, rod_, f) if f < 1 else lerp(rod_, z, f - 1); c.p(O, E(*p, g * .95), R=2, linea=False, luz=-.25 if atras else .05, dentro=R)
    if m == 'muerte' and i >= 2:  # patas para arriba, y se van cerrando
        k = min(1, (i - 2) / 4); y = (-2, 5, 6.5, 6, 6, 6)[i - 2]; q = lambda u, v: V(0, y) + rot((u, -v), .12 * (1 - k))
        for g, at in ((0, 1), (1, 0)):
            if g: c.p(R, E(*q(-6, -1), 11, 8.6), R=9, tex=.26, luz=-.08); c.p(O, P(q(-9, 5), q(-2.6, 5), q(-5.8, 1.6), q(-2.6, -2), q(-9, -2), q(-5.8, 1.6)), tono=2, linea=False, dentro=R, brilla=True); c.p(R, E(*q(8, 1), 6.6, 5.6), R=6, tex=.2)
            for j in range(4): x = -5 + j * 4.4 + (1.6 if at else 0); l = -1 if j < 2 else 1; a = q(x, 4 if not at else 6); pata(a, a + V(lerp((-17, -7, 9, 19)[j], (3, 1, -1, -3)[j], k), lerp(-19, -9, k) + 1.6 * onda(j * .3 + i * .5) * (1 - k)), l, at, k)
        cerrado(c, q(9, .4), 1, 3.4, True); cerrado(c, q(4.6, .8), -1, 3, True)
        if i in (3, 4): [polvo(c, l * 9, 14, (i - 3) * .6 + .2, l) for l in (-1, 1)]
        return
    if m == 'muerte': X, y, inc = ((-3, -4, -.3), (-2, -9, -1.5))[i]; ojos = 'cruz'; ab = 1; e_ = (1, .7)[i]; cerca = [(a * e_, b - 7 * i) for a, b in cerca]; lejos = [(a * e_, b - 7 * i) for a, b in lejos]
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    for j, p in enumerate(lejos): pata(q(1 + j * 2.6, -1), p, 1, True)
    # abdomen peludo con reloj de arena
    for j in range(15): a = 1.7 + j * .29; p, d = V(-9, -5) + V(cos(a) * 10.4, sin(a) * 8.8), V(cos(a), sin(a)); n_ = V(-d[1], d[0]); c.p(R, P(q(*(p - n_ * 1.8)), q(*(p + d * 4 + n_ * (.8 + onda(t, j * .2) * .6))), q(*(p + n_ * 1.8))), R=2, luz=-.05)
    c.p(R, E(*q(-9, -5), 11.4, 9.8, inc), R=9.4, tex=.26); c.p(R, B(q(-16, -9), q(-11, -13), q(-6, -13.4), q(-10, -10.4), q(-14, -6)), tono=3, linea=False, dentro=R, corte=.6)
    for f in (0, 1):  # borde oscuro y después el brillo
        z = 1.6 * (1 - f)
        for d in (-1, 1): c.p(O if f else INK, P(q(-11.4 - 4.4 - z, -7.4 + d * (5.6 + z * .8)), q(-11.4 + 4.4 + z, -7.4 + d * (5.6 + z * .8)), q(-11.4 + .7 + z * .6, -7.4 + d * .3), q(-11.4 - .7 - z * .6, -7.4 + d * .3)), tono=2 + (f and d < 0), linea=False, dentro=[R, INK], brilla=bool(f))
    # cabeza
    c.p(R, E(*q(6.4, 1), 7.6, 6.4, inc), R=6.4, tex=.22, luz=.05)
    for j in range(5): a = -2.3 + j * .42; p, d = V(6.4, 1) + V(cos(a) * 6.8, sin(a) * 5.8), V(cos(a), sin(a)); n_ = V(-d[1], d[0]); c.p(R, P(q(*(p - n_ * 1.4)), q(*(p + d * 3)), q(*(p + n_ * 1.4))), R=2, luz=.05)
    for j, p in enumerate(cerca): pata(q(-1 + j * 3, 2.4), p, 1, False)
    for l, x in ((-1, 7), (1, 11.6)):  # quelíceros con colmillos y veneno
        p = q(x, 5.4); c.p(R, C(p, p + rot((1.4, 2.6), inc), 2.3, 1.9), R=2, luz=.1); a = p + rot((1.6 + l * .5, 4), inc); c.p(DIENTE, T([a, a + rot((l * (.5 + ab * .9) + .5, 2), inc), a + rot((l * .2 + .6, 4 + ab * .8), inc)], 1.15, .5), tono=3)
    if m != 'golpe': p = q(12, 12 + ab * 2 + (t * 3 % 1) * 2); c.p(V_, E(*p, 1.1, 1.4), tono=3, linea=False, brilla=True)
    if ojos in ('cerrados', 'cruz'): cerrado(c, q(5, .6), -1, 3, ojos == 'cruz', inc); cerrado(c, q(10.4, .6), 1, 3, ojos == 'cruz', inc)
    else:
        for x, v, r in ((3.2, -2.6, 1.2), (6.4, -3.6, 1.3), (9.8, -3.2, 1.2), (12.6, -1.6, 1), (5.2, .6, 2.1), (10.4, .7, 2.1)): p = q(x, v); c.p(INK, E(*p, r + .7), tono=0, linea=False); c.p(ROJO, E(*p, r), R=2, linea=False, luz=.2 + .3 * (ojos == 'furia'), brilla=True)
        for x in (5, 10.2): c.d(*q(x - .4, -.4), (255, 255, 255))
    if m == 'golpe': gotas(c, V_, 5, 24, .4 + .35 * t, -4, .4, 6)


@enemigo(100, 76, filas=dict(FILAS, mover=(8, 14), muerte=(8, 14)))
def lobo(c, s, t, m):  # lobo flaco de melena erizada que galopa: estira y junta las patas
    R = R5('161a2c 3e4766 6f7da0 a9b8d6 eef4ff'); D = R5('0e1020 262c44 434d70 6a779c a8b6d8'); L_ = R5('3a4058 8c98b8 ccd6ea f0f5ff ffffff'); G = R5('5a1a08 e06a10 ffc428 fff07a fffbd8'); O_ = R5('1a0a1c 5a1030 9a2440 d04a58 ff8a80'); P0 = 18
    i = int(t * {'ataque': 4, 'golpe': 2, 'muerte': 8, 'mover': 8}[m] + 1e-6); ab = .35; ojos = 'normal'; X = y = inc = 0; e = 0; cab = V(0, 0); cola = 0
    if m == 'muerte' and i >= 3:  # tirado de costado, con la lengua afuera
        k = (i - 3) / 4; y = P0 - 6 + (0, .4, 1, 1, 1)[i - 3]
        c.p(D, B((-15, y + 1), (-24, y - 2), (-33, y + 2.4), (-30, y + 5), (-20, y + 5)), R=3, tex=.25)
        for a, b, d in (((-9, y + 1), (-3, y + 5.4), (5, y + 4)), ((9, y + 1), (15, y + 5.4), (23, y + 5.4))): c.p(D, T([a, b, d], 2.6, 1.3), R=2.4, luz=-.1)
        c.p(R, B((-16, y - 1), (-9, y - 6.4), (2, y - 7), (12, y - 6), (16, y - 1), (13, y + 4.6), (0, y + 5), (-13, y + 5)), R=9, tex=.22, luz=-.16); c.p(L_, B((-8, y + 2.4), (2, y + 1.6), (10, y + 2.6), (2, y + 4.8)), R=3, linea=False, dentro=R)
        for a, b, d in (((-10, y + 2), (-8, y + 6), (-1, y + 6)), ((11, y + 2), (18, y + 6.4), (27, y + 3.4 + k))): c.p(R, T([a, b, d], 2.8, 1.4), R=2.6, luz=.05)
        for j in range(5): x = 7 + j * 2.6; c.p(D, P((x - 2, y - 3), (x - 4.4 - j * .3, y - 10 + j * .5), (x + 2, y - 3.6)), R=2)
        h = V(23, y + .6); c.p(D, B(h + V(-5, -3), h + V(-9, -9), h + V(-1, -5)), R=2); c.p(R, B(h + V(-7, -1), h + V(-3, -5.4), h + V(3, -4.6), h + V(12, -.6), h + V(12, 2.6), h + V(2, 4.6), h + V(-6, 4)), R=5, tex=.12, luz=.06); c.p(L_, B(h + V(3, 2), h + V(11, 1.2), h + V(11, 3), h + V(3, 4.4)), R=3, linea=False, dentro=R); c.p(INK, E(h[0] + 12, h[1], 1.7, 1.4), tono=0)
        cerrado(c, h + V(1.6, -1.2), 1, 3, True); c.p(O_, T([h + V(8, 3.4), h + V(9.6, 5.4), h + V(13, 5.6)], 1.3, 1), tono=3)
        for l in (-1, 1):
            if i < 6: polvo(c, l * 17 + 2, P0 + 1, k * 1.3, l)
        return
    if m == 'mover': u = TAU * t; y = -2.4 * max(0, sin(u - .4)) + 1.2 * max(0, -sin(u - .4)); inc = -.09 * sin(u + .5); e = 2.6 * sin(u + 1); cola = sin(u - .8); cab = V(.6 * sin(u), 1.4 * sin(u + 1.4)); ab = .3 + .15 * sin(u)
    elif m == 'ataque': X, y, inc, e, ab, cola = ((-4, 4, .12, -2, .1, -.4), (4, -7, -.2, 4, 1.25, .8), (7, -5, -.08, 3.4, .25, .4), (3, 2, .08, 0, .5, -.2))[i]; ojos = ('normal', 'furia', 'furia', 'normal')[i]; cab = (V(-2, 3), V(1, -1), V(2, 1), V(0, 1))[i]
    elif m == 'golpe': X, y, inc, e, ab, cola = ((-4, -1, -.2, -2, .9, .9), (-1, 1, -.06, 0, .5, .2))[i]; ojos = 'cerrados'; cab = (V(-3, -4), V(-1, -1))[i]
    else: X, y, inc, e, ab, cola = ((-2, -3, -.22, 0, 1, .8), (0, 2, .22, 0, .6, .3), (1, 6, .1, 0, .3, -.6))[i]; ojos = 'cerrados' if i < 2 else 'cruz'; cab = (V(-3, -5), V(2, 4), V(4, 8))[i]
    q = lambda u, v: V(X, y) + rot((u, v), inc); cad, hom = q(-11 - e * .7, -1), q(9 + e * .7, -.6)
    def pie(x0, f, a):  # apoyo corto y vuelo largo, como en un galope
        u = (t + f) % 1
        if u < .36: return V(x0 + lerp(a, -a * 1.1, u / .36), P0)
        k = (u - .36) / .64; return V(x0 + lerp(-a * 1.1, a, k * k * (3 - 2 * k)), P0 - 10 * sin(pi * k) ** .8)
    if m == 'mover': pies = [pie(cad[0], .08, 9), pie(cad[0], 0, 9), pie(hom[0], .58, 9.5), pie(hom[0], .5, 9.5)]
    elif m == 'ataque': pies = [[V(*p) for p in L] for L in ([(-17, 18), (-12, 18), (9, 18), (14, 18)], [(-25, 10), (-20, 13), (25, 5), (20, 10)], [(-23, 14), (-17, 17), (26, 12), (22, 16)], [(-14, 18), (-8, 18), (16, 18), (12, 18)])][i]
    elif m == 'golpe': pies = [[V(*p) for p in L] for L in ([(-14, 18), (-9, 18), (8, 12), (13, 14)], [(-14, 18), (-9, 18), (9, 18), (14, 18)])][i]
    else: pies = [[V(*p) for p in L] for L in ([(-14, 18), (-8, 18), (8, 12), (14, 14)], [(-15, 18), (-8, 18), (18, 18), (13, 18)], [(-6, 18), (-14, 18), (22, 18), (16, 18)])][i]
    def pata(h, p, tras, atras):
        k, p2 = ik(h, p, 8.4, 9.2, 1 if tras else -.55); Q = D if atras else R; c.p(Q, [C(h, k, 4.2 if tras else 3.5, 2.1), C(k, p2, 2, 1.3), C(p2, p2 + V(2.6, .1), 1.6, 1.3)], R=3, luz=-.12 * atras); c.d(p2[0] + 3, p2[1] + 1, HUESO[3], 1, 1)
    pata(cad + V(1.6, -.4), pies[0], True, True); pata(hom + V(1.6, -.4), pies[2], False, True)
    # cola tupida
    a = q(-15 - e * .8, -4); cu = .9 + .8 * cola
    def w_(k, d=0.): v = V(-7.2, -2.4 + 2 * cu * k); return a + V(-7.2 * k, -2.4 * k + cu * k * k) + V(v[1], -v[0]) / np.hypot(*v) * d
    c.p(D, B(w_(-.3, -2.4), w_(.5, -4), w_(1.3, -5.4), w_(2, -4.4), w_(2.5, -4.2), w_(3, .2), w_(2.4, 2), w_(2.1, 4.4), w_(1.4, 3.4), w_(.9, 4.6), w_(.4, 2.8), w_(-.3, 2.4)), R=5, tex=.26); c.p(L_, B(w_(2.3, -3.4), w_(3, .2), w_(2.4, 1.6), w_(2, -.6)), R=3, linea=False, dentro=D)
    # lomo arqueado, pecho hondo y panza flaca con costillas
    c.p(R, B(q(-17 - e, -4.6), q(-11, -8.4), q(-2, -7.8 + e * .3), q(7, -9.4), q(15 + e, -9), q(19 + e, -2), q(16.6 + e, 6.4), q(8, 8.6), q(.6, 4.6), q(-6.4, 3), q(-13 - e, 5), q(-18 - e, 1)), R=8, tex=.2, luz=-.04)
    c.p(L_, B(q(5, 5), q(12 + e, 1.6), q(17 + e, 2), q(14.6 + e, 6.4), q(7.6, 8.2)), R=4, linea=False, dentro=R)
    for x in (-3, .4, 3.8): c.l(R, curva(q(x, -3), q(x + 1.6, .6), q(x + .6, 4.4)), 1.1, 1, dentro=R)
    pata(cad, pies[1], True, False); pata(hom + V(.6, 0), pies[3], False, False)
    # cabeza y melena en una sola masa de mechones
    h = q(18.6 + e, -9.6) + cab; a = inc * .7 + (-.12 if ab > 1 else .06); g = lambda u, v: h + rot((u * 1.14, v * 1.14), a)
    c.p(D, B(g(-3, -4.4), g(-8, -8), g(-8.4, -10.6), g(-2.6, -8.6), g(1, -5)), R=2.6, luz=-.1)  # oreja de atrás
    lomo = [g(-1, -5.6), g(-6.6, -4.4), q(8, -9.4), q(3, -8.8), q(-2, -8), q(-7, -7.6)]; M_ = [lomo[0]]
    for k in range(5): p0, p1 = lomo[k], lomo[k + 1]; z = 7.8 - 1.1 * k; M_ += [p1 + rot((-2.4 - onda(t, k * .12), -z), inc), lerp(p0, p1, .96)]
    c.p(D, P(*M_, q(-9, -4.6), q(-3, -3.6), q(-1.6, -.4), q(3, -2.4), q(4.6, 2), q(9, -1), q(12 + e, 5), q(15.6 + e, 1), g(-2, 4.6), g(-2.6, 0)), R=6, tex=.24, luz=.02)
    for u, v in ((1, -5), (5.4, -4), (9.6, -3.4)): c.l(D, [q(u, v), q(u - 2.4, v + 3.4)], 1.2, 3, dentro=D)
    j_ = lambda u, v: g(2, 1.8) + rot((u * 1.14, v * 1.14), a + .5 * ab)  # mandíbula
    c.p(R, B(j_(-3, -1.6), j_(4, -.4), j_(10.4, -.6), j_(9.6, 1.8), j_(3, 3.4), j_(-3, 2.6)), R=3, luz=-.12); c.p(O_, B(j_(-1, -1), j_(4, -1.4), j_(9, -1.2), j_(4, 1)), tono=2, linea=False, dentro=R)
    for u in (2.6, 5, 7.6, 9.6): c.p(DIENTE, P(j_(u - 1, -.6), j_(u + 1, -.6), j_(u + .2, -3.2 if u > 9 else -2.6)), tono=3, linea=False)
    c.p(R, B(g(-6, .6), g(-4.6, -4.6), g(.6, -6.4), g(5.4, -5.2), g(8.6, -3.4), g(14, -3), g(15.4, 0), g(12.6, 2), g(6, 2.2), g(2, 3.8), g(-1, 4.6), g(-2, 3), g(-5, 4.2)), R=6, tex=.12, luz=.05)
    c.p(L_, B(g(4.6, .2), g(13.4, -.6), g(12.6, 1.8), g(6, 2), g(1, 3.6), g(-1, 1.8)), R=3, linea=False, dentro=R); c.p(D, B(g(-1.4, -6), g(5.4, -5), g(9, -3.2), g(4.6, -3.4)), R=2, linea=False, dentro=R)
    for u in (5.6, 8.2, 10.6, 12.8): c.p(DIENTE, P(g(u - 1.1, 1.5), g(u + 1.1, 1.5), g(u + .1, 5 if u > 12 else 3.8)), tono=3, linea=False)
    c.p(INK, B(g(12.6, -3.8), g(15.6, -3.6), g(16.2, -1.4), g(13.8, -1)), tono=0); c.d(*(g(13.8, -3.2)), D[3])
    c.p(D, B(g(-4.6, -3.4), g(-9.4, -7), g(-9.6, -10.4), g(-3, -8.4), g(.4, -4.6)), R=2.6, luz=.14); c.p(O_, B(g(-4.2, -4.4), g(-7.8, -7.8), g(-3, -7)), tono=2, linea=False, dentro=D)  # oreja de adelante
    ojo_malo(c, g(3, -2.4), 1, 3.5, G, ojos, a - .15)


@enemigo(100, 92, filas=dict(FILAS, mover=(8, 11), muerte=(8, 16)))
def orbe_rojo(c, s, t, m):  # erizo de brasa: rueda sobre sus púas y las dispara hacia afuera para atacar
    R = R5('3a0610 9c1420 e83a2c ff8a4a ffe0a0'); D = R5('24040e 641024 b42a30 f47a50 ffeab8'); O_ = R5('1a0410 5a0c20 a01c2c ff7a3a ffe08a'); P0 = 17
    w = h = 1; inc = X = z = 0; ab = .3; ojos = 'normal'; lar = 1; giro = 0; i = int(t * {'ataque': 4, 'golpe': 2, 'muerte': 8, 'mover': 8}[m] + 1e-6); n = 15
    if m == 'mover': giro = TAU * 3 * t / n; z = 3.4 * abs(onda(t / 2 * 2, 0)) ; w, h = 1 + .05 * cos(2 * TAU * t), 1 - .05 * cos(2 * TAU * t); ab = .3 + .2 * onda(t); inc = .05 * onda(t); lar = 1 + .05 * onda(t, .3)
    elif m == 'ataque': w, h, inc, X, z, ab, lar = ((.9, .9, -.1, -2, 0, .1, .62), (1.12, 1.12, .08, 2, 3, 1.1, 1.42), (1.08, 1.08, .1, 4, 2, 1.3, 1.5), (1, 1, 0, 1, 0, .5, 1.1))[i]; ojos = ('cerrados', 'furia', 'furia', 'normal')[i]; giro = .09 * i
    elif m == 'golpe': w, h, inc, X, ab, lar = ((.86, 1.08, -.3, -4, .8, .8), (1.08, .94, -.1, -1, .5, 1.06))[i]; ojos = 'cerrados'
    if m == 'muerte' and i >= 2:  # las púas salen volando y queda la cáscara partida, que se apaga
        k = (i - 2) / 5; f = min(1, k * 1.5); q0 = V(0, lerp(0, P0 - 6, min(1, k * 2)))
        for j in range(n):
            a = TAU * j / n + .1; d = s * (1.1 + 1.9 * (1 - (1 - k) ** 2) * (.7 + .4 * az(j))); p = V(cos(a) * d * 1.05, sin(a) * d * .8 + 20 * k * k); p[1] = min(p[1], P0 + 1); a2 = a + 3.4 * k * (1 if j % 2 else -1); g = 9 * (1 - .45 * k)
            if k < .95 or j % 2: c.p(D, P(p + rot((-g * .4, -2.2 * (1 - .4 * k)), a2), p + rot((g * .8, 0), a2), p + rot((-g * .4, 2.2 * (1 - .4 * k)), a2)), R=2.4, luz=.1, brilla=k < .5)
        E1 = [mez(x, (60, 40, 50), .7 * f) for x in R]
        for l in (-1, 1): a2 = l * (.2 + 1.1 * f); p = q0 + V(l * (4 + 7 * f), 0); g = lambda u, v: p + rot((u * s * (1 - .3 * f), v * s * (1 - .42 * f)), a2); c.p(E1, B(g(-.1 * l, -.9), g(.5 * l, -.8), g(.94 * l, -.2), g(.8 * l, .5), g(.3 * l, .9), g(-.1 * l, .5), g(.16 * l, .1), g(-.14 * l, -.4)), R=7, tex=.1); c.l(O_, [g(-.02 * l, -.7), g(.3 * l, -.3), g(.24 * l, .1), g(.5 * l, .4)], 1.4, 2 if k < .6 else 1, dentro=E1, brilla=k < .6)
        for j in range(9): a = TAU * j / 9; d = 7 + 22 * k * (.6 + .5 * az(j, 4)); r = 2.6 * (1 - k) * (.6 + .6 * az(j, 5)); r > .6 and c.p(LAVA, E(q0[0] + cos(a) * d, q0[1] + sin(a) * d * .7 - 12 * k, r), R=2, luz=.2, brilla=True)
        return
    if m == 'muerte': w, h, lar, inc = ((.92, 1.1, .7, -.16), (1.2, 1.18, 1.3, .06))[i]; ojos = ('grande', 'cruz')[i]; ab = (.6, 1)[i]
    q = lambda u, v: V(X, -z) + rot((u * w, v * h), inc)
    def pua(a, r0, r1, an, Q, luz=0, punta=True):
        d, p_ = V(cos(a), sin(a)), V(-sin(a), cos(a)); b0, b1 = d * r0 - p_ * an, d * r0 + p_ * an; pt = d * r1; c.p(Q, P(q(*b0), q(*lerp(b0, pt, .5)), q(*pt), q(*lerp(b1, pt, .5)), q(*b1)), R=2.6, luz=luz)
        if punta: c.p(LAVA, P(q(*lerp(b0, pt, .7)), q(*pt), q(*lerp(b1, pt, .7))), tono=3 if lar > 1.2 else 2, linea=False, dentro=Q, brilla=True)
    for j in range(n): pua(giro * 1.0 + TAU * (j + .5) / n, s * .7, s * (.98 + .52 * lar), 3.1, D, -.3)
    for j in range(n): pua(giro + TAU * j / n, s * .78, s * (.98 + .68 * lar) * (1 + .06 * az(j)), 3.2, D, .05)
    c.p(R, E(*q(0, 0), s * w, s * h, inc), R=s * .95, tex=.1, luz=-.03)
    for j in range(9):  # púas cortas sobre el lomo, siguen el giro
        a = giro + TAU * j / 9 + .3; r = s * .66
        if cos(a - pi * 1.1) > -.1 or sin(a) < -.72: b = V(cos(a) * r, sin(a) * r); d = V(cos(a), sin(a)); p_ = V(-d[1], d[0]); c.p(D, P(q(*(b - p_ * 2.2)), q(*(b + d * 7 * lar ** .6)), q(*(b + p_ * 2.2))), R=2.2, luz=.12)
    for L in ([(-.2, .96), (-.32, .62), (-.12, .44)], [(-.86, .2), (-.56, .3), (-.44, .12)]): c.l(O_, [q(u * s, v * s) for u, v in L], 1.5, 3, dentro=R, brilla=True)  # grietas de brasa
    c.p(R, B(*[q(u * s, v * s) for u, v in ((-.3, -.82), (.1, -.9), (.5, -.76), (.14, -.7))]), tono=4, linea=False, dentro=R)
    p = q(s * .36, s * .42); r = 5.6
    if ab > .7: c.p(O_, B(p + V(-7, -3), p + V(0, -4.6), p + V(7.6, -4), p + V(6.4, 2 + 2.4 * ab), p + V(.4, 3.6 + 2.8 * ab), p + V(-5.6, 2 + 2 * ab)), tono=1); c.p(LAVA, E(p[0] + .6, p[1] + 2.4 * ab, 3.4, 1.8), tono=2, linea=False, dentro=O_, brilla=True); colmillos(c, p[0] + .4, p[1] - 3.4, 6, 4, 3); colmillos(c, p[0] + .4, p[1] + 2 + 2.2 * ab, 4.4, 3, 2.6, arriba=False)
    else: c.p(O_, B(p + V(-6.6, -2.4), p + V(0, -1), p + V(7.4, -3.4), p + V(5, 2 + ab), p + V(-3.6, 2.4 + ab)), tono=1); colmillos(c, p[0] + .2, p[1] - 1.6, 5.4, 4, 2.8)
    for l, u in ((-1, .02), (1, .62)): ojo_vivo(c, q(u * s, -s * .2), l, 4.2, R, ojos, iris=AMBAR)
    if m == 'ataque' and i in (1, 2):
        for j in range(8): a = TAU * j / 8 + .2 * i; d = s * (1.5 + .28 * i); c.p(LAVA, E(X + cos(a) * d, -z + sin(a) * d, 1.5), tono=3, linea=False, brilla=True)
    if m == 'golpe': gotas(c, LAVA, 6, s * 1.8, .45 + .35 * t, -s * .4, .3, 4)
