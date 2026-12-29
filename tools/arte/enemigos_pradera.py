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


@enemigo(108, 84, filas=dict(FILAS, mover=(8, 11), muerte=(8, 14)))
def serpiente(c, s, t, m):  # cobra: el cuerpo ondula por el piso, la capucha se abre y ataca como un resorte
    R = R5('0e2418 246228 50a836 a4dc58 ecffb4'); V_ = R5('5a4a1c b89c38 f0dc74 fff6b4 ffffe8'); N = R5('0a1a1a 15403a 226652 3f9a70 84d8a0'); C_ = R5('3a0a2c 8a1c50 e0406c ff9090 ffdcc8'); O_ = R5('1a0a1c 6a1238 b02848 e0586a ff9a90'); P0 = 16
    i = cuadro(t, m, dict(FILAS, muerte=(8, 14))); hd = 1; ab = .12; ha = .06; ojos = 'normal'; amp = 3.6; lengua = 0
    piso = lambda f, a: [V(-33 + 2.5 * j, P0 - 5 + a * sin(TAU * (f + j / 8)) * (1.05 - .035 * j)) for j in range(16)]
    if m == 'muerte' and i >= 2:  # panza arriba
        k = (i - 2) / 5; q = [V(-32 + 3 * j, P0 - 4 + (3.4 - 2.2 * k) * sin(TAU * (j / 7 + .2))) for j in range(18)]
        c.p(V_, T(q, 1.2, 5.4 - .8 * k), R=5, luz=-.05); c.p(R, T([p + V(0, 3.4) for p in q], .6, 2.4), R=4, linea=False, dentro=V_, luz=-.1)
        for j in range(2, 18, 2): c.l(V_, [q[j] + V(-.6, -3), q[j] + V(.6, 1.4)], 1.2, 1, dentro=V_)
        h = q[-1] + V(5, (-3, 1, 2, 2, 2, 2)[i - 2]); g = lambda u, v: h + rot((u, -v), -.1); c.p(R, B(g(-9, -4.4), g(-3, -7), g(2, -6), g(3, 3), g(-3, 7), g(-9, 5)), R=5, luz=-.1); c.p(V_, B(g(-7, -3), g(-2, -5), g(0, 2), g(-4, 4.6), g(-7, 3)), R=4, linea=False, dentro=R)
        c.p(R, B(g(-4, 0), g(-3, -4.4), g(3, -5), g(10, -2), g(10, 1.6), g(3, 3), g(-3, 3)), R=5); cerrado(c, g(3, -1), 1, 3.2, True); c.p(O_, T([g(10, 1), g(13, 0), g(15, -1.6)], .9, .7), tono=3)
        if i < 5: [polvo(c, l * 14, P0 + 1, k * 1.4, l) for l in (-1, 1)]
        return
    if m == 'mover': b = onda(t); cu = [(6, 11), (13, 5), (13 - b, -4), (12 + 1.6 * b, -13 + 1.2 * onda(t, .2))]; hd = 1 + .08 * onda(t, .1); ha = .05 + .07 * onda(t, -.1); lengua = max(0, sin(TAU * t * 1 - .6)) > .35
    elif m == 'ataque': cu = [[(6, 11), (8, 3), (1, -5), (4, -15)], [(6, 11), (14, 6), (21, 0), (29, -6)], [(6, 11), (15, 8), (23, 4), (32, 0)], [(6, 11), (13, 4), (13, -4), (15, -11)]][i]; hd = (1.34, .74, .7, 1)[i]; ab = (.5, 1.25, .2, .2)[i]; ha = (-.12, .1, .2, .06)[i]; ojos = ('furia', 'furia', 'furia', 'normal')[i]; amp = (4.4, 2, 1.6, 3)[i]
    elif m == 'golpe': cu = [[(5, 11), (9, 3), (2, -4), (-1, -12)], [(6, 11), (12, 4), (10, -5), (8, -13)]][i]; ojos = 'cerrados'; ab = (.8, .4)[i]; ha = (-.5, -.15)[i]; hd = (.7, .9)[i]
    else: cu = [[(5, 11), (8, 2), (5, -8), (5, -18)], [(6, 11), (13, 3), (19, -4), (26, -3)]][i]; ojos = 'cruz'; ab = .9; ha = (-.4, .7)[i]; hd = (.8, .6)[i]
    q = piso(t if m == 'mover' else .1, amp); q = q[:-1] + suave([q[-1]] + cu, 4); n = len(q); r_ = lambda j: 1.1 + 4.3 * min(1, j / 13) ** .8 - .9 * max(0, (j - 17) / (n - 17))
    c.p(V_, [E(*(q[0] + V(-1.6 * j, -.8 * j + onda(t * 2) * .6 * j)), 1.7 - .25 * j, 1.4 - .2 * j) for j in range(3)], R=2, luz=-.1)  # cascabel
    c.p(R, [C(q[j], q[j + 1], r_(j), r_(j + 1)) for j in range(n - 1)], R=4.6, luz=-.02)
    for j in range(2, n - 6): d = q[j + 1] - q[j - 1]; d = V(d[1], -d[0]) / max(1e-6, np.hypot(*d)); d = d if d[1] < 0 or j > 17 else -d; c.p(V_, E(*(q[j] - d * r_(j) * .72), 1.9, 1.2), linea=False, dentro=R, luz=-.15)
    for j in range(2, 17, 3): c.p(N, B(q[j] + V(-3.2, -1.2), q[j] + V(0, -r_(j) - .4), q[j] + V(3.2, -1.2), q[j] + V(0, 1.2)), linea=False, dentro=R, tono=2); c.d(q[j][0], q[j][1] - 2, N[4], 1, 1)
    H = q[-1]; d = q[-7] - H; d = d / max(1e-6, np.hypot(*d)); n_ = V(-d[1], d[0]); n_ = n_ if n_[0] > 0 else -n_; k_ = lambda a, b: H + d * a + n_ * b * hd  # capucha: a lo largo del cuello y hacia adelante
    c.p(R, B(k_(-3, -1), k_(0, -7.6), k_(6, -10.4), k_(12, -8), k_(18, -2.4), k_(18, 2.4), k_(12, 6.8), k_(6, 8.4), k_(0, 5.6)), R=6, luz=-.04, tex=.05)
    c.p(V_, B(k_(1, 1), k_(5, 6.8), k_(11, 5.6), k_(17, 2), k_(17, -.6), k_(11, -1.4), k_(5, -1.6)), R=5, linea=False, dentro=R, luz=.02)
    for a in (5, 8.4, 11.8, 15): c.l(V_, [k_(a, -1.2), k_(a + .7, 6.6 - .24 * a)], 1.1, 1, dentro=V_)
    c.p(N, E(*k_(6.4, -5.8), 2.8, 3), tono=1, linea=False, dentro=R); c.p(C_, E(*k_(6.4, -5.8), 1.7, 1.9), R=2, linea=False, dentro=N, brilla=True, luz=.1)
    g = lambda u, v: H + rot((u, v), ha); j_ = lambda u, v: g(1, 1) + rot((u, v), ha + .62 * ab)
    if lengua or (m == 'ataque' and i == 0): c.p(C_, [*T([g(9, 1.4), g(14, 2), g(17, .6)], .8, .6), *T([g(14, 2), g(17, 3.4)], .7, .6)], tono=2, linea=False)
    c.p(R, B(j_(-4, -.4), j_(3, -.6), j_(10, -.4), j_(10.4, 1.2), j_(4, 3), j_(-3, 3)), R=3, luz=-.1); c.p(O_, B(j_(-1, -1), j_(5, -1.4), j_(10, -.8), j_(4, 1.2)), tono=2, linea=False, dentro=R)
    if ab > .4: c.p(O_, B(g(0, 1), g(10.6, .8), j_(9, 0), j_(1, .4)), tono=0, linea=False); c.p(DIENTE, P(j_(8, -.4), j_(9.8, -.4), j_(9, -3.4)), tono=3, linea=False)
    c.p(R, B(g(-7, -.4), g(-5.4, -5), g(0, -6.8), g(5.6, -5.8), g(10, -3.4), g(13.2, -1), g(12.6, 1.4), g(7, 1.8), g(0, 2.8), g(-5.6, 2.4)), R=5, luz=.06, tex=.04)
    c.p(N, B(g(-5, -3.4), g(-1.6, -6.4), g(1.4, -6.2), g(-2.4, -3)), linea=False, dentro=R, tono=2); c.d(*g(11, -1.6), INK[0], 1, 1); c.l(R, [g(-3, 1.4), g(4, 1), g(11.6, .6)], 1.1, 0, dentro=R)
    for u, h_ in ((10.6, 5.4), (7.4, 3.8)): c.p(DIENTE, P(g(u - 1, 1), g(u + 1, 1), g(u - .3, 1 + h_ * min(1, .55 + ab))), tono=3, linea=False)
    ojo_malo(c, g(4.6, -2.2), 1, 3.3, AMBAR, ojos, ha - .1)


@enemigo(100, 92, filas=dict(FILAS, mover=(8, 9), muerte=(8, 13)))
def espectro(c, s, t, m):  # capa rota sin cuerpo: capucha vacía con ojos que arden, garras largas y grilletes cortados
    R = R5('1e1650 5442a8 9a8ce4 d6d0ff ffffff'); D = R5('140e38 34287a 5e4eb4 8e80dc c8c0ff'); G = R5('2a2a40 5a6080 98a2c4 ccd6ec ffffff')
    i = cuadro(t, m, dict(FILAS, muerte=(8, 13))); inc = X = y = 0; ojos = 'normal'; ab = .3; w = h = 1; fl = t if m == 'mover' else 0
    m0, m1 = V(23, -9), V(20, 3); lev = 0
    if m == 'mover': y = 1.8 * onda(t); inc = .05 + .05 * onda(t, .2); m0, m1 = V(23, -9 + 2.6 * onda(t, .1)), V(20, 3 + 2.6 * onda(t, -.25)); ab = .3 + .2 * onda(t, .3)
    elif m == 'ataque': X, y, inc, m0, m1, ab = ((-4, -2, -.16, V(10, -30), V(-2, -26), .5), (5, 0, .24, V(33, -14), V(29, -2), 1.3), (8, 2, .3, V(32, 10), V(26, 16), 1.2), (3, 1, .1, V(25, -4), V(21, 8), .5))[i]; ojos = ('furia', 'furia', 'furia', 'normal')[i]
    elif m == 'golpe': X, y, inc, m0, m1, ab, w, h = ((-5, 0, -.3, V(16, -20), V(12, -6), .9, .9, 1.04), (-2, 0, -.1, V(20, -12), V(17, 0), .5, 1.04, .97))[i]; ojos = 'cerrados'
    q = lambda u, v: V(X, y) + rot((u * w, v * h), inc)
    if m == 'muerte':
        k = i / 7; ojos = 'grande' if i == 0 else 'cruz'; y = -5 * k; h = 1 + .1 * k; inc = -.1 - .1 * k; ab = 1; m0, m1 = V(20, -20 - 6 * k), V(14, -10 - 8 * k)
        for j in range(12):  # jirones que suben y se apagan
            if i < 2: break
            u = (i - 2) / 5; a = az(j) * TAU; p = V(cos(a) * (13 + 9 * u) * (.4 + az(j, 3)), 10 - 34 * az(j, 1) - 20 * u * (.5 + az(j, 2))); r = 4.4 * (1 - u) * (.6 + .6 * az(j, 4))
            r > .8 and c.p(R if j % 3 else D, T(curva(p + V(-r * .6, r * 1.6), p + V(r * 1.2, 0), p + V(-r * .4, -r * 2.2)), r * .7, .4), R=2.4, luz=.05)
        if i >= 5:
            for j in range(5): p = V(-12 + 7 * j, -14 - 16 * az(j, 6) - 5 * (i - 5)); c.p(VIOL, E(*p, 1.3), tono=3, linea=False, brilla=True)
            return
    puntas = [(8, 25), (-1, 22), (-10, 23), (-19, 17), (-27, 8)]; valles = [(3, 13), (-5, 12), (-12, 10), (-18, 3)]; corte = 1 if m != 'muerte' else (1, .9, .62, .34, .12)[i]
    def brazo(hom, mano, atras):
        a, b = q(*hom), V(X, y) + V(*mano); cd = (a + b) / 2 + V(-2, 5); Q = D if atras else R
        c.p(Q, B(a + V(-3, -3), lerp(a, b, .5) + V(0, -3.6), b + V(-2.6, -4.2), b + V(-1, 3.4), cd + V(1, 5.6), cd + V(-2, 7.4), a + V(-3, 4)), R=4, luz=-.05)
        e = math.atan2(b[1] - a[1], b[0] - a[0]); c.p(INK, E(*(b + V(-1.4, -.2)), 2.2, 3, e), tono=0, linea=False, dentro=Q)
        for j in (-1, 0, 1): d = e + j * .42; p1 = b + V(cos(d), sin(d)) * 5; c.p(HUESO, T([b, p1, p1 + V(cos(d + .5), sin(d + .5)) * 4.6], 1.35, .5), R=1.4, luz=.12, brilla=ojos == 'furia')
        p = b + V(-3.6, 2.6); [c.p(G, [E(*(p + V(-.4 * j - onda(fl, .1 * j) * .5 * j, 2.6 * j)), 1.7, 1.9), ('-', E(*(p + V(-.4 * j - onda(fl, .1 * j) * .5 * j, 2.6 * j)), .6, .8))], R=2, luz=.1) for j in range(3)]
    if corte > .5: brazo((12, -3), m0, True)
    # capa con jirones que quedan atrás
    pun = [(x * (.55 + .45 * corte) - 1.8 * onda(fl, -.14 * j) - (2 if m == 'ataque' and i in (1, 2) else 0) * j, v * corte + 2 * onda(fl, -.14 * j + .2)) for j, (x, v) in enumerate(puntas)]; val = [(x * (.6 + .4 * corte) - onda(fl, -.14 * j) * .8, v * corte) for j, (x, v) in enumerate(valles)]
    borde = []
    for j in range(5): borde += [pun[j]] + ([val[j]] if j < 4 else [])
    f = [B(*[q(*p) for p in [(1, -26), (9, -24), (15, -17), (16, -8), (13, 0), (13, 9 * corte)] + borde + [(-18, -3), (-12, -13), (-7, -22)]], n=5)]
    if m == 'muerte' and i: f += [('-', E(*q(x, v), r * (.5 + .34 * i))) for x, v, r in ((-6, 0, 3), (5, 8, 3.4), (-13, 4, 2.6), (8, -1, 2))]
    c.p(R, f, R=12, luz=-.04)
    if corte > .3:
        for a, b, e in (((-4, -18), (-9, -4), val[2]), ((6, -4), (3, 4), val[0]), ((-1, -8), (-3, 2), val[1])): c.l(R, curva(q(*a), q(*b), q(*e)), 1.6, 1, dentro=R)
        c.l(R, curva(q(-8, -20), q(-15, -8), q(-20, 2)), 1.4, 3, dentro=R)
    c.p(R, B(q(-6.4, -17), q(-3, -23), q(3, -25), q(-1, -20), q(-4, -14)), tono=4, linea=False, dentro=R)
    # hueco de la capucha
    c.p(D, B(q(-1.6, -13), q(1, -20), q(8, -22), q(14, -17), q(15, -9), q(11, -3), q(4, -3), q(0, -7)), R=4, luz=-.2, linea=False, dentro=R); c.p(INK, B(q(.2, -12.4), q(2.6, -18.6), q(8, -20.2), q(13, -16), q(13.8, -9), q(10.4, -4), q(5, -4.2), q(1.6, -7.4)), tono=0, linea=False, dentro=[R, D])
    for l, u in ((-1, 4.6), (1, 11)):
        if ojos in ('cerrados', 'cruz'): cerrado(c, q(u, -13), l, 3.1, ojos == 'cruz', inc, VIOL, 2)
        elif ojos == 'grande': c.p(VIOL, E(*q(u, -13), 2.4, 3), tono=3, linea=False, brilla=True)
        else: ojo_malo(c, q(u, -13), l, 3.3, VIOL, ojos, inc, False)
    r = 1 + 2.6 * ab; b = q(7.8, -7.4 + ab); c.p(VIOL, B(b + V(-3.6, -.6 * r), b + V(0, -.4 * r), b + V(3.8, -.7 * r), b + V(3, .8 * r), b + V(0, 1.1 * r), b + V(-2.8, .8 * r)), tono=1 if ab < .8 else 2, linea=False, dentro=INK, brilla=True)
    if corte > .5: brazo((5, 0), m1, False)
    if m == 'ataque' and i in (1, 2):  # zarpazo
        for j in range(3): c.l(VIOL, curva((X + 14 + 6 * j, -26 + 2 * j + 6 * (i - 1)), (X + 30 + 6 * j, -12 + 8 * (i - 1)), (X + 20 + 6 * j, 10 + 8 * (i - 1) - 2 * j)), 1.5, 3 if j == 1 else 2, brilla=True)
    if m == 'golpe':
        for j in range(5): a = -2.8 + .55 * j; p = V(X, -8) + V(cos(a), sin(a)) * (20 + 8 * t); c.p(R, T([p, p + V(cos(a), sin(a)) * 3.4], 1.5, .5), R=1.6)


@enemigo(104, 84, filas=dict(FILAS, mover=(8, 9), muerte=(8, 14)))
def orbe_violeta(c, s, t, m):  # planeta vigía: cráteres que giran, cinturón de asteroides y un ojo que dispara
    R = R5('180a38 45208a 7f3ccc c07cf0 f6d8ff'); B_ = R5('180a38 341870 5e2ca8 9c5ae0 dcaaff'); G = R5('4a1838 a0406a e87a9a ffb8b8 fff0e0'); K = R5('1e1430 4a3a6a 8070a4 b8a8d4 f0e8ff')
    i = cuadro(t, m, dict(FILAS, muerte=(8, 14))); X = y = inc = 0; w = h = 1; par = .34; iris = 1; ojos = 'normal'; gir = 0; an = 1; car = 0
    if m == 'mover': gir = t; y = 1.6 * onda(t); inc = -.3 + .05 * onda(t, .2); par = .34 + (.5 if abs(t - .75) < .07 else 0)
    elif m == 'ataque': X, y, inc, par, iris, an, car = ((-2, 1, -.2, .62, .7, .84, .5), (3, -1, -.42, -.05, 1.3, 1.16, 1), (-4, 0, -.5, .05, 1.2, 1.2, .5), (-1, 0, -.36, .3, 1, 1.05, 0))[i]; gir = .06 * i; w, h = ((.94, .96), (1.05, 1.04), (.98, 1.02), (1, 1))[i]
    elif m == 'golpe': X, inc, w, h, an = ((-4, .05, .88, 1.06, 1.1), (-1, -.16, 1.05, .96, 1.04))[i]; ojos = 'cerrados'
    def cinta(del_, sep=1., al=1.):  # la mitad de atrás va antes que el planeta y la de adelante después
        pt = lambda a, f=1.: V(X, y) + rot((s * 1.68 * an * f * cos(a), s * .58 * an * f * sin(a)), inc)
        rg = np.linspace(0 if del_ else pi, pi if del_ else TAU, 22)
        if sep == 1: c.l(G, [pt(a) for a in rg], 1.5, 2 if del_ else 1, brilla=del_); c.l(G, [pt(a, .86) for a in rg], 1, 1, brilla=del_)
        for j in range(16):
            a = TAU * (j + gir) / 16 * 1.; ab_ = a % TAU
            if (sin(ab_) >= 0) != del_: continue
            r = (1.4 + (1.4 if j % 3 else .2) * az(j, 3)) * al; r > .7 and piedra(c, *pt(a, sep * (.93 + .14 * az(j, 5))), r * 1.2, r, K if j % 4 else G, j, j, luz=.06 if del_ else -.25, n=6, grieta=False)
    if m == 'muerte':
        ojos = 'grande'; k = i / 7
        if i >= 2:  # se parte en gajos con el centro encendido
            u = (i - 2) / 5; f = 1 - (1 - u) ** 2; r = s * (.9 - .8 * u)
            if u < .9: c.p(VIOL, destello(0, 0, r * 1.25, r * .55, 8, u * 2), tono=2, linea=False, brilla=True); c.p(VIOL, E(0, 0, r * .6), tono=4, linea=False, brilla=True)
            for j in range(6):
                a = TAU * j / 6 + .3; d = s * (.42 + 1.25 * f) * (.85 + .3 * az(j)); p = V(cos(a) * d * 1.15, sin(a) * d * .85 + 12 * u * u); z = s * (.62 - .34 * u) * (.8 + .3 * az(j, 2)); g = lambda e, q_: p + rot((e * z, q_ * z), a + 2.2 * u * (az(j, 4) - .5) * 2)
                z > 2.5 and (c.p(R, P(g(-.7, 0), g(-.1, -.8), g(.7, -.6), g(.95, .1), g(.6, .7), g(-.1, .7)), R=z * .5, tex=.18), c.l(VIOL, [g(-.5, -.35), g(-.7, 0), g(-.3, .5)], 1.3, 3, brilla=True))
            for j in range(12): a = TAU * j / 12; d = s * (1.6 + 1.0 * f); p = V(cos(a) * d, sin(a) * d * .5 + 16 * u * u * az(j)); r = (1.5 + 1.3 * az(j, 3)) * (1 - .6 * u); piedra(c, *p, r * 1.2, r, K, j, j + 3 * u, n=6, grieta=False)
            return
        w, h, inc = ((.94, 1.08, -.2), (1.14, 1.12, -.1))[i]; ojos = ('grande', 'cruz')[i]; an = (1.05, 1.2)[i]
    cinta(False); q = lambda u, v: V(X, y) + rot((u * w * s, v * h * s), inc * .4)
    c.p(R, E(*q(0, 0), s * w, s * h), R=s * .95, luz=-.02)
    for v, a in ((-.62, .5), (-.16, .1), (.42, .3), (.74, .8)): c.p(B_, B(*[q(sgn * (1.02 * math.sqrt(max(0, 1 - (v + dv) ** 2))) * (1 - abs(k_) * .0) * f_, v + dv + .05 * sin(5 * f_ + a * 9)) for dv, rng in ((-.08, (-1, -.5, 0, .5, 1)), (.09, (1, .5, 0, -.5, -1))) for f_ in rng for sgn, k_ in ((1, 0),)]), R=s, linea=False, dentro=R, luz=-.02)
    for v, r, n_, f in ((-.52, .15, 5, 0), (.36, .2, 5, .5), (.02, .12, 5, .25)):  # cráteres que dan la vuelta
        for j in range(n_):
            a = TAU * (j + gir + f) / n_; z = cos(a)
            if z > .12: p = q(.93 * sin(a) * math.sqrt(1 - v * v), v); c.p(R, E(*p, r * s * z ** .7, r * s * .9), tono=1, linea=False, dentro=[R, B_]); c.p(R, E(*(p + V(-.6, .9)), r * s * z ** .7 * .66, r * s * .56), tono=0, linea=False, dentro=[R, B_]); c.l(R, [p + V(r * s * z ** .7 * cos(e), r * s * .9 * sin(e)) for e in (.2, .9, 1.6, 2.3)], 1, 3, dentro=[R, B_])
    c.p(R, B(q(-.72, -.4), q(-.5, -.72), q(-.2, -.88), q(-.34, -.62), q(-.56, -.34)), tono=4, linea=False, dentro=[R, B_])
    # ojo
    e, r = q(.24, -.12), s * .56
    if ojos == 'cerrados': c.p(B_, E(*e, r * 1.02, r * .92), R=r, luz=.02); cerrado(c, e + V(.6, 0), -1, r * 1.05)
    elif ojos == 'cruz': c.p(BLANCO, E(*e, r, r), R=r, luz=.1); cerrado(c, e, 1, r * 1.1, True)
    else:
        c.p(BLANCO, E(*e, r * 1.02, r), R=r, luz=.12); g_ = V(1.4 + (onda(t) if m == 'mover' else 0), .3)
        for a in (2.5, 3.5): c.l(ROJO, [e + pol(r * .98, a), e + pol(r * .8, a + .12)], 1, 2, dentro=BLANCO)
        c.p(VIOL, E(*(e + g_), r * .66 * iris, r * .66 * iris), R=r * .6, linea=False, dentro=BLANCO, brilla=True, luz=.05); c.l(VIOL, [e + g_ + pol(r * .62 * iris, a) for a in np.linspace(0, TAU, 16)], 1, 1, dentro=VIOL)
        c.p(INK, E(*(e + g_), r * (.2 if car < 1 else .34), r * .52 * iris), tono=0, linea=False, dentro=[VIOL, BLANCO]); c.d(*(e + g_ + V(-3, -3.6)), (255, 255, 255), 2, 2)
        if ojos == 'grande': c.p(INK, E(*(e + g_), 1.4), tono=0, linea=False)
        if car == 1: c.p(VIOL, destello(*(e + g_), r * .9, r * .3, 4, .4), tono=4, linea=False, brilla=True)
        if ojos != 'grande':
            y0 = e[1] - r * (1.25 - .9 * par); pa = lambda u, v: V(e[0] + u * r, y0 + v * r)
            c.p(B_, B(pa(-1.2, .16), pa(-.9, -.44), pa(0, -.7), pa(.86, -.5), pa(1.2, .06), pa(.86, .5), pa(.1, .28), pa(-.7, .06)), R=4, luz=-.02, dentro=[R, B_, BLANCO, VIOL, INK, ROJO]); c.l(INK, [pa(-1.16, .14), pa(-.7, .08), pa(.1, .3), pa(.86, .52), pa(1.16, .3)], 1.5)
            for u in (.5, .94): c.l(INK, [pa(u, .4), pa(u + .4, .1)], 1.2)
    if m == 'muerte': [c.l(VIOL, [q(*p) for p in L], 1.8, 3, brilla=True, dentro=[R, B_]) for L in ([(-.9, -.3), (-.4, -.1), (-.5, .4), (-.1, .9)], [(-.4, -.1), (-.1, -.6), (.1, -1)], [(.96, .3), (.6, .6), (.3, .5)])]
    cinta(True)
    if car == .5 and i == 0:
        for j in range(7): a = TAU * j / 7 + .3; c.p(VIOL, E(*(e + pol(r * (1.9 - .3 * az(j)), a)), 1.3), tono=3, linea=False, brilla=True)
    if m == 'golpe': gotas(c, K, 5, s * 1.9, .45 + .3 * t, y - 4, .4, 6)


@enemigo(140, 128, filas=dict(FILAS, mover=(8, 7), muerte=(9, 13)))
def golem(c, s, t, m):  # gigante de piedra con runas, musgo y un arbolito en el hombro
    R = R5('1a2029 46525f 7f909e b9c6cb eef4ef'); D = R5('12171f 343f4b 5f6e7c 8f9da8 c4d0d2'); M = R5('16300e 3c7a22 6cb432 a8dc58 e4ffa0'); N = AMBAR; H = R5('2c1a10 5a3a22 8a5c36 bc8a54 e8c08a'); P0 = 33
    i = cuadro(t, m, dict(FILAS, mover=(8, 7), muerte=(9, 13))); X = y = inc = 0; luz = 2; f0, f1 = V(-33, 17), V(34, 17); pie = [0, 0]; ojos = 1; an = 0; cab = V(0, 0)
    if m == 'mover':
        k = onda(t); X = 1.6 * k; y = -2.4 * abs(onda(t)) + 1; inc = .045 * k; pie = [max(0, k) * 5, max(0, -k) * 5]; f0 = V(-33 + 4 * k, 17 - 3 * abs(k)); f1 = V(34 + 4 * k, 17 - 3 * abs(k)); an = onda(t, -.15); cab = V(.8 * onda(t, -.1), 0); luz = 2 + (onda(t) > .5)
    elif m == 'ataque': X, y, inc, f0, f1, cab, luz = ((-4, -3, -.14, V(-22, -40), V(16, -45), V(-2, -1), 3), (4, 0, .12, V(12, -26), V(38, -20), V(3, 1), 3), (8, 6, .24, V(20, 25), V(44, 24), V(4, 3), 4), (3, 2, .08, V(-20, 20), V(38, 21), V(2, 1), 2))[i]
    elif m == 'golpe': X, y, inc, f0, f1, cab, luz = ((-5, 1, -.12, V(-38, 8), V(26, 6), V(-4, -2), 1), (-2, 0, -.04, V(-35, 14), V(32, 13), V(-1, 0), 2))[i]; ojos = i
    caida = 0
    if m == 'muerte': k = i / 8; caida = max(0, (i - 1) / 5); X, inc = ((-3, -.08), (2, .05), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0))[i]; luz = 3 if i == 1 else 1; ojos = 0
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    def en(p, fin, a=0., j=0):  # al morir cada bloque cae y rueda hasta su lugar en la pila
        if not caida: return p, a
        u = max(0, min(1, caida * 1.5 - .09 * j)); g = u * u; f = V(*fin); r = V(lerp(p[0], f[0], u), lerp(p[1], f[1], g)); reb = 5 * sin(pi * max(0, min(1, (caida * 1.5 - .09 * j - 1) * 2.4))); return r - V(0, reb), a + (1.5 if f[0] > 0 else -1.5) * u
    def bloque(p, rx, ry, Q, k, fin, a=0., j=0, **o): r, a = en(p, fin, a, j); piedra(c, r[0], r[1], rx, ry, Q, k, a, **o); return r, a
    def brazo(l, f, Q):
        hb = q(l * 25 + 1, -11); f = V(X * .4, y * .5) + f; cd = lerp(hb, f, .5) + V(l * 4, -1.5)
        bloque(cd, 8.6, 8, Q, 4 + l, (l * 30, P0 - 5), .2 * l, 3); r, a = bloque(f, 11, 10.4, Q, 7 + l, (l * 42, P0 - 7), 0, 5)
        for u in (-4.4, 0, 4.4): c.l(Q, [r + rot((u, 2), a), r + rot((u * 1.1, 8.6), a)], 1.3, 0, dentro=Q)
        r, a = bloque(hb, 11.6, 10.6, Q, 2 + l, (l * 17, P0 - 9), .1 * l, 1); return r, a
    r, a = brazo(-1, f0, D)
    if not caida: c.p(M, B(r + V(-11, -3), r + V(-6, -10.6), r + V(3, -11), r + V(10, -6), r + V(6, -4), r + V(4, -1), r + V(0, -5), r + V(-5, -2), r + V(-8, 1)), R=4, tex=.25)
    # arbolito
    if caida < .5:
        b = r + V(-3, -9); g = lambda u, v: b + rot((u, v), -.12 + .16 * an + inc); c.p(H, T([g(0, 2), g(.6, -5), g(-.4, -10)], 1.7, 1.1), R=1.6); c.p(M, [E(*g(-3.6, -11), 4.6, 4), E(*g(3.4, -11.6), 4.4, 3.8), E(*g(0, -15.4), 4.8, 4.2)], R=4, tex=.3, luz=.06); c.d(*g(3, -12), (255, 150, 170), 2, 2); c.d(*g(-3, -15), (255, 150, 170), 2, 2)
    for l, z in ((-1, pie[0]), (1, pie[1])):
        p = V(l * 12 + 2 + X * .3, P0 - 5 - z); bloque(lerp(q(l * 10, 13), p, .45), 8, 7.6, D if l < 0 else R, 11 + l, (l * 9, P0 - 4), 0, 0); bloque(p + V(1.4, 0), 11.4, 5.8, D if l < 0 else R, 14 + l, (l * 25, P0 - 4), 0, 2, grieta=False)
    # torso
    if caida < .24:
        c.p(R, P(q(-24, -9), q(-17, -20), q(-2, -23), q(16, -21), q(25, -9), q(22, 5), q(12, 16), q(-10, 17), q(-21, 6)), R=12, tex=.2); c.p(R, P(q(-20, -11), q(-15, -18.6), q(-2, -21.6), q(13, -20), q(4, -13), q(-10, -11)), tono=3, linea=False, dentro=R); c.p(R, P(q(-19, 5), q(-9, 7), q(4, 13.6), q(12, 15), q(-9.6, 16), q(-19, 8)), tono=1, linea=False, dentro=R)
        for L in ([(-22, -4), (-15, 0), (-17, 8)], [(20, -12), (15, -5), (19, 2)], [(-6, 17), (-3, 11), (-8, 7)]): c.l(R, [q(*p) for p in L], 1.6, 0, dentro=R)
        # núcleo y runas
        o = q(3, -2); c.p(INK, P(*[pol(9.4, j * pi / 3 + inc, o) for j in range(6)]), tono=0); c.p(N, P(*[pol(7 + .5 * (luz > 2), j * pi / 3 + inc, o) for j in range(6)]), R=5, luz=-.45 + .32 * luz, brilla=luz > 1); luz > 1 and c.p(N, P(*[pol(3.4, j * pi / 3 + inc, o) for j in range(6)]), tono=4, linea=False, brilla=True)
        for L in ([(-6.4, -3), (-12, -5), (-13, -11)], [(-5, 4), (-10, 9)], [(11, 2), (15, 6), (13, 11)], [(9, -8), (12, -13)]): c.l(N, [q(*p) for p in L], 1.6, max(0, luz - (luz < 3)), brilla=luz > 1, dentro=R)
        if caida or m == 'muerte': [c.l(INK, [q(*p) for p in L], 2) for L in ([(2, -23), (-3, -14), (4, -8)], [(5, 6), (0, 11), (4, 17)])]
    else:
        for l, fin in ((-1, (-13, P0 - 13)), (1, (12, P0 - 14))): bloque(q(l * 11, -2), 14, 15, R, 20 + l, fin, 0, 1)
        r, a = en(q(3, -2), (1, P0 - 7), 0, 0); c.p(INK, P(*[pol(8, j * pi / 3 + a, r) for j in range(6)]), tono=0); c.p(N, P(*[pol(6, j * pi / 3 + a, r) for j in range(6)]), R=4, luz=-.6 - .3 * caida)
    # cabeza hundida entre los hombros
    H_ = q(9, -23) + cab; r, a = en(H_, (4, P0 - 24), inc, 2); a = inc + (a - inc) * .28; g = lambda u, v: r + rot((u, v), a)
    c.p(R, P(g(-12, -2), g(-9, -9), g(-1, -12), g(9, -10), g(13.4, -3), g(12.4, 5), g(6, 9), g(-6, 8.4), g(-11, 5)), R=7, tex=.16); c.p(R, P(g(-9, -4), g(-7, -8.4), g(-1, -11), g(8, -9.4), g(3, -5)), tono=3, linea=False, dentro=R)
    c.p(INK, B(g(-5, -3), g(3, -3.4), g(13, -3.6), g(13, 1.6), g(4, 2.2), g(-4, 1.6)), tono=0, linea=False, dentro=R)
    for u, l in ((0, -1), (8.6, 1)):
        if ojos: c.p(N, P(g(u - 2.8, -1.8 - (l < 0)), g(u + 2.6, -1.8 - (l > 0)), g(u + 2.2, 1.2), g(u - 2.2, 1.2)), tono=3, linea=False, brilla=True); c.d(*g(u, -.8), N[4], 1, 1, True)
        else: c.d(*g(u - 1, 0), R[1], 3, 1)
    c.p(R, P(g(-6, -4.6), g(2, -5.6), g(5, -2.4), g(2, -1.6), g(-6, -2)), tono=2, linea=False, dentro=[R, INK, N]); c.p(R, P(g(4.4, -2.4), g(8, -5.4), g(14, -5), g(13, -2.6), g(7, -1.4)), tono=2, linea=False, dentro=[R, INK, N])  # cejas
    c.l(R, [g(-2, 5), g(2, 4.2), g(5, 5.4), g(9, 4.4), g(12, 5)], 1.6, 0, dentro=R)
    if not caida: c.p(M, B(g(-10, -6), g(-6, -11), g(1, -13), g(5, -11), g(2, -9), g(1, -6), g(-3, -8.6), g(-6, -4)), R=3, tex=.25)
    r, a = brazo(1, f1, R)
    if not caida: c.p(M, B(r + V(-6, -8), r + V(1, -11), r + V(8, -8), r + V(5, -6), r + V(2, -3), r + V(-1, -7)), R=3, tex=.25)
    if m == 'ataque' and i == 2:  # impacto contra el piso
        for x in (22, 44): [polvo(c, x, P0, .35, l, n=3, r=5) for l in (-1, 1)]
        for j in range(6): a = -2.7 + .44 * j; p = V(33, P0 - 3) + V(cos(a), sin(a)) * (15 + 6 * az(j)); piedra(c, *p, 2.6 - .2 * j, 2.2, R, j, j, n=6, grieta=False)
    if m == 'golpe':
        for j in range(6): a = -2.9 + .42 * j; p = V(X, -12) + V(cos(a) * 1.2, sin(a)) * (26 + 9 * t + 5 * az(j)); piedra(c, *p, 2.8 - .8 * t, 2.4 - .6 * t, R, j, j, n=6, grieta=False)
    if m == 'muerte' and i >= 3: [polvo(c, l * (20 + 8 * j), P0 + 1, min(1, (i - 3) / 5 + .1 * j), l, n=3, r=6) for l in (-1, 1) for j in (0, 1)]


@enemigo(92, 88, filas=dict(FILAS, mover=(8, 12), muerte=(8, 14)))
def calavera(c, s, t, m):  # cráneo en llamas fantasma: el fuego queda atrás, castañetea y embiste a mordiscones
    H = R5('2c2034 837086 d2c4ae fbf0d6 ffffff'); F = R5('06463e 109468 3ee09a a0ffc4 f2fff0'); P0 = 17
    i = cuadro(t, m, dict(FILAS, muerte=(8, 14))); X = y = inc = 0; ab = .25; fu = 1; ojos = 1; fl = 0
    if m == 'mover': fl = t; y = 1.8 * onda(t); inc = .05 + .06 * onda(t, .15); ab = .12 + .34 * abs(onda(t))
    elif m == 'ataque': X, y, inc, ab, fu = ((-5, 1, -.34, .9, .8), (4, -2, .1, 1.25, 1.25), (9, 0, .24, 0, 1.35), (3, 0, .05, .3, 1.05))[i]; fl = .3 * i; ojos = 1.25 if i in (1, 2) else 1
    elif m == 'golpe': X, y, inc, ab, fu = ((-5, 0, -.42, .7, .6), (-2, 0, -.12, .3, .85))[i]; fl = .4 * i; ojos = .5
    rota = 0; q0 = None
    if m == 'muerte':
        fu = (.7, .35, .12, 0, 0, 0, 0, 0)[i]; ojos = (.6, .3, 0, 0, 0, 0, 0, 0)[i]; y = (-3, 3, 8, 5, 8, 8, 8, 8)[i]; inc = (-.3, -.1, .16, .34, .42, .42, .42, .42)[i]; ab = .5; rota = max(0, i - 2) / 5
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    if fu:  # llamas que se van para atrás
        for capa, (R_, esc, luz) in enumerate(((1, 1, -.05), (3, .62, 0))):
            for j in range(9):
                a = 2.5 + j * .3; b = V(cos(a) * 11, -3 + sin(a) * 10); L = (12 + 6 * az(j, 1) + 3.4 * onda(fl, j * .23)) * fu * esc * (1.15 - .05 * abs(j - 3)); d = V(cos(a) * .5 - .82, sin(a) * .62 - .3); d = d / np.hypot(*d); n_ = V(-d[1], d[0]); w_ = 3.1 * onda(fl, j * .31 + .2)
                pts = curva(q(*b), q(*(b + d * L * .55 + n_ * w_)), q(*(b + d * L - n_ * w_ * .8)))
                if capa: c.p(F, T(pts, 3.4, .5), tono=3, linea=False, brilla=True)
                else: c.p(F, T(pts, 5.2, .7), R=5, luz=.02, brilla=True)
    # mandíbula
    ma = V(0, 0) if not rota else V(3 * min(1, rota * 2), -7 * min(1, rota * 2)); mj = lambda u, v: q(-4, 5) + ma + rot((u + 4, v - 5), inc * .8 + .5 * ab + (.5 * min(1, rota * 2)))
    if not rota: c.p(INK, B(q(-2, 5), q(11, 4), mj(11, 8), mj(4, 11), mj(-3, 9)), tono=0, linea=False)
    c.p(H, B(mj(-6, 3), mj(-3, 7), mj(4, 8.4), mj(11, 6.4), mj(12.6, 9), mj(10, 13.4), mj(3, 14.4), mj(-4, 11.6), mj(-7.4, 6)), R=4, luz=-.06)
    for u in (1.4, 4.4, 7.4, 10): c.p(DIENTE, P(mj(u - 1.3, 8), mj(u + 1.3, 8), mj(u + .9, 4.8), mj(u - .9, 4.8)), tono=3)
    # cráneo; al romperse se abre en dos
    cas = [(-13, -2), (-12.6, -9), (-8, -14.4), (0, -16), (8, -14.2), (12.8, -8.6), (13.2, -3), (14, 1.4), (12, 4.4), (11.4, 7.4), (2, 7.8), (-1, 5), (-6, 6), (-11, 3)]
    if rota < .3:
        c.p(H, B(*[q(*p) for p in cas]), R=11, luz=.0, tex=.05); c.p(H, B(q(-9, -8.6), q(-5, -13), q(1, -14.6), q(-2, -11), q(-7, -6)), tono=4, linea=False, dentro=H)
        c.l(H, [q(-3, -15.6), q(-5, -11), q(-1.6, -9), q(-4, -5)], 1.4, 0, dentro=H); c.l(H, [q(-1.6, -9), q(1.4, -7.6)], 1.2, 0, dentro=H); c.l(H, [q(-10, -3), q(-7, 0), q(-8.6, 3)], 1.2, 1, dentro=H); c.p(H, B(q(-5, 2), q(1, .6), q(1.6, 4), q(-3.4, 5)), tono=1, linea=False, dentro=H)
    else:
        for l, A in ((-1, cas[:4] + [(-3, -9), (1, -6), (-2, 0), (-1, 5)] + cas[12:]), (1, cas[3:11] + [(-1, 5), (-2, 0), (1, -6), (-3, -9)])):
            u = min(1, (rota - .2) * 1.6); a = l * .62 * u; g = lambda p: q(0, 0) + V(l * 6.4 * u, 3.4 * u) + rot(rot(p, inc), a); c.p(H, B(*[g(p) for p in A], n=4), R=8, tex=.05, luz=-.04); c.l(INK, [g(p) for p in ((-3, -9), (1, -6), (-2, 0), (-1, 5))], 1.4)
            if l > 0: c.p(INK, E(*g((9, -3.4)), 3.4, 3.8, a), tono=0, linea=False); c.p(INK, P(g((4, .4)), g((6.6, .4)), g((5.4, 4))), tono=0, linea=False)
            else: c.p(INK, E(*g((-5, -2)), 3, 3.6, a), tono=0, linea=False)
        for j in range(4): k = (rota * 1.2 + j / 4) % 1; c.p(F, E(-10 + 7 * j + 2 * sin(6 * k + j), 2 - 26 * k, 1.8 * (1 - k) + .4), tono=1 if k > .4 else 2, linea=False, brilla=True)
        if i in (3, 4): [polvo(c, l * 9, P0 + 1, (i - 3) * .5 + .2, l) for l in (-1, 1)]
        return
    for l, u, r in ((-1, .4, 4.6), (1, 9.2, 4.1)):  # cuencas con fuego adentro
        e = q(u, -3.4); g = lambda a, b: e + rot((a * l * r, b * r), inc); c.p(INK, B(g(-1, .1), g(-.7, -.7), g(.5, -1.12), g(1.06, -.4), g(.8, .7), g(-.2, 1), g(-.86, .8), n=4), tono=0, linea=False, dentro=H)
        if ojos: c.p(F, E(*(e + V(.8, .3)), 2.3 * ojos, 2.3 * ojos), tono=2, linea=False, brilla=True, dentro=INK); c.p(F, E(*(e + V(1, .1)), 1.2 * ojos), tono=4, linea=False, brilla=True, dentro=[INK, F]); ojos > 1 and c.p(F, T([e, e + V(-3, -5), e + V(-7, -8)], 1.6, .5), tono=3, linea=False, brilla=True)
    c.p(INK, P(q(4, 1), q(5.6, -1.6), q(7.2, 1), q(6.6, 2.4), q(5.6, 1.4), q(4.6, 2.4)), tono=0, linea=False)
    for u in (1.8, 4.8, 7.8, 10.6): c.p(DIENTE, P(q(u - 1.4, 6.4), q(u + 1.4, 6.4), q(u + 1, 9.8 - (u > 10) * .8), q(u - 1, 9.8 - (u > 10) * .8)), tono=3)
    if m == 'ataque' and i == 2: [c.l(F, [V(X + 15, 6) + pol(4, a), V(X + 15, 6) + pol(9, a)], 1.6, 4, brilla=True) for a in (-1, -.2, .6)]
    if m == 'golpe': gotas(c, H, 5, s * 1.8, .45 + .35 * t, -6, .4, 4)


@enemigo(120, 112, filas=dict(FILAS, mover=(8, 9), muerte=(9, 14)))
def orbe_dorado(c, s, t, m):  # sol rey: rayos de fuego en dos capas, barba de llamas, corona con joyas y dos planetas de escolta
    O = R5('5a2404 b86410 f4a81c ffdc5c fffcd4'); F = R5('6a1404 d04410 ff8420 ffc040 fff0a0'); A = R5('5a3408 b87c14 ffcc34 fff08c fffff0'); J = ROJO; Z = R5('0f2f6e 2468c8 4aa4ff b4e4ff ffffff')
    i = cuadro(t, m, dict(FILAS, muerte=(9, 14))); X = y = inc = 0; w = h = 1; ray = 1; ojos = 'normal'; ab = .28; gir = 0; cor = V(0, 0); ca = .1; fr = 0
    if m == 'mover': gir = t; y = 1.8 * onda(t); inc = .04 * onda(t, .2); ray = 1 + .06 * onda(t * 2); cor = V(0, -1.4 * onda(t, -.12)); ca = .1 + .05 * onda(t, -.15); ab = .28 + .08 * onda(t)
    elif m == 'ataque': w, h, ray, ab, X, y, inc, cor, ca = ((.93, .93, .7, .1, -2, 1, -.08, V(0, 1), 0), (1.07, 1.07, 1.34, 1, 2, -2, .04, V(0, -5), .2), (1.09, 1.06, 1.42, 1.15, 3, -1, .08, V(0, -3), .28), (1, 1, 1.1, .4, 1, 0, 0, V(0, 0), .1))[i]; ojos = ('furia', 'furia', 'furia', 'normal')[i]; gir = .1 * i
    elif m == 'golpe': w, h, ray, ab, X, inc, cor, ca = ((.9, 1.05, .82, .8, -5, -.18, V(-2, -5), -.3), (1.05, .96, .95, .5, -2, -.06, V(0, -2), -.05))[i]; ojos = 'cerrados'
    if m == 'muerte':  # se apaga: brasa, enana roja y chau; la corona cae al piso
        fr = (0, .1, .3, .5, .7, .85, .95, 1, 1)[i]; e_ = (1.04, 1.1, .96, .84, .7, .52, .34, .2, 0)[i]; w = h = e_; ray = (.9, 1.2, .7, .45, .3, .2, .1, 0, 0)[i]; ojos = 'grande' if i == 0 else 'cruz'; ab = .7; y = (0, 0, 1, 3, 6, 10, 14, 17, 18)[i]; gir = .05 * i
        O, F, A2 = [[mez(a, b, fr) for a, b in zip(Q, R5('1a0a10 3a1418 6a2420 9a3a28 c86038'))] for Q in (O, F, A)]
        k = i / 8; cor = V(6 * k + 2, (0, -10, -14, -10, 4, 22, 30, 28, 29)[i] - (y if i else 0) + 0); ca = .1 + (0, .3, .8, 1.3, 1.6, 1.75, 1.66, 1.66, 1.66)[i]
    q = lambda u, v: V(X, y) + rot((u * w * s, v * h * s), inc)
    def planeta(a, r, Q, del_):
        if (sin(a) >= 0) != del_ or m == 'muerte' and i > 5: return
        d = s * (1.62 + .5 * (m == 'muerte') * i / 5); p = V(X, y) + rot((cos(a) * d, sin(a) * d * .34), -.22); c.p(Q, E(*p, r), R=r, tex=.18); c.p(Q, E(*(p + V(r * .2, -r * .45)), r * .4, r * .24, -.4), tono=4, linea=False, dentro=Q)
    for k in (0, 1): planeta(TAU * (gir + k * .5) + .3, (3.8, 3)[k], (J, Z)[k], False)
    n = 11
    for capa, (Q, r1, an, luz) in enumerate(((F, 1.62, .27, -.05), (O, 1.38, .22, .06))):
        for j in range(n):
            a = TAU * (j + .5 * capa + gir * (1 if capa else -1)) / n + .2 * capa; L = 1 + (r1 - 1) * ray * (1 + .16 * (az(j, capa) - .5)); cv = .16 * (1 if capa else -1) * ray
            if ray > .05: c.p(Q, B(q(*(pol(.84, a - an))), q(*(pol(lerp(.9, L, .42), a - an * .62 + cv * .2))), q(*(pol(L, a + cv))), q(*(pol(lerp(.9, L, .5), a + an * .5 + cv * .5))), q(*(pol(.84, a + an))), n=4), R=4, luz=luz, brilla=capa == 0 and fr < .6)
    if e_ if m == 'muerte' else True:
        c.p(O, E(*q(0, 0), s * w, s * h, inc), R=s * .92, tex=.1 + .12 * fr, luz=-.04)
        c.p(O, B(q(-.74, -.36), q(-.52, -.7), q(-.22, -.86), q(-.36, -.6), q(-.58, -.3)), tono=4 if fr < .5 else 3, linea=False, dentro=O)
        for u, v, r in ((-.6, .3, .1), (-.42, .62, .07), (-.76, .02, .06)): c.p(O, E(*q(u, v), r * s, r * s * .8), tono=1, linea=False, dentro=O)  # manchas solares
    if m != 'muerte' or i < 6:
        g = lambda u, v: q(u, v); b = g(.25, .4); r = s * .26
        # barba y bigote de llamas
        for j in range(7): u = -.34 + j * .19; L = .42 + .2 * sin(pi * (j + .7) / 7.4) + .05 * onda(gir * 2, j * .2); c.p(F, B(g(u - .13, .5), g(u - .04 - .03 * j / 7, .5 + L * .6), g(u + .02, .5 + L), g(u + .11, .5 + L * .5), g(u + .14, .48)), R=3, luz=.05)
        if ab > .5: c.p(R5('2a0610 6a1018 b02420 ff7a30 ffe08a'), E(b[0], b[1] + 1 + 2 * ab, s * .32 * w, s * .27 * ab), tono=1); c.p(LAVA, E(b[0], b[1] + 1 + 5 * ab, s * .18, s * .1 * ab), tono=2, linea=False, brilla=True); colmillos(c, b[0], b[1] + 1 - 3.4 * ab, s * .26, 4, 3.4)
        else: c.p(R5('2a0610 6a1018 b02420 ff7a30 ffe08a'), B(b + V(-7, .4), b + V(0, 1.4), b + V(8, -.8), b + V(5, 4.4), b + V(-4, 4.4)), tono=1); colmillos(c, b[0] + .4, b[1] + 1.4, 5.6, 4, 2.6)
        for l in (-1, 1): c.p(F, B(g(.25 + .02 * l, .3), g(.25 + .3 * l, .26), g(.25 + .62 * l, .1 - .03 * onda(gir * 2)), g(.25 + .46 * l, .4), g(.25 + .16 * l, .48)), R=3, luz=.14)
        for l, u in ((-1, -.04), (1, .5)):
            ojo_vivo(c, g(u, -.12), l, 5, O, ojos, iris=J)
            if ojos in ('normal', 'furia'): c.p(F, B(g(u - .28 * l, -.12), g(u - .12 * l, -.34), g(u + .3 * l, -.62), g(u + .24 * l, -.4), g(u + .02 * l, -.2)), R=2.4, luz=.2)
    # corona
    k_ = V(X, y) + rot((.08 * s * w, -.84 * s * h), inc) + cor
    if m == 'muerte' and i: k_ = V(X + cor[0], -.84 * s + cor[1] + (y if i else 0))
    g = lambda u, v: k_ + rot((u, v), inc + ca)
    c.p(A, P(g(-12, 3), g(-14.6, -10), g(-7.4, -4), g(-1, -15), g(5.6, -4), g(13, -11), g(11.4, 3), g(0, 5.4)), R=4, luz=.04); c.p(A, P(g(-12, 3), g(-12.4, -.6), g(0, 1.8), g(11.8, -.6), g(11.4, 3), g(0, 5.4)), R=2, luz=.16, linea=False, dentro=A); c.l(A, [g(-12.4, -.6), g(0, 1.8), g(11.8, -.6)], 1.2, 1, dentro=A)
    for u, v, Q, r in ((-14.6, -10.6, J, 1.9), (-1, -15.6, Z, 2.3), (13, -11.6, J, 1.9)): c.p(Q, E(*g(u, v), r), R=r, brilla=m != 'muerte', luz=.1)
    c.p(J, P(g(-2.6, -3), g(0, -6), g(2.6, -3), g(0, .2)), R=2, brilla=m != 'muerte', luz=.12)
    for k in (0, 1): planeta(TAU * (gir + k * .5) + .3, (3.8, 3)[k], (J, Z)[k], True)
    if m == 'ataque' and i in (1, 2):
        for j in range(10): a = TAU * j / 10 + .15 * i; c.p(LAVA, E(X + cos(a) * s * (1.7 + .24 * i), y + sin(a) * s * (1.7 + .24 * i), 1.8), tono=3, linea=False, brilla=True)
    if m == 'golpe': gotas(c, F, 6, s * 1.7, .45 + .3 * t, -8, .3, 5)
    if m == 'muerte' and i >= 5: [c.p(SOMB, E(X - 5 + 5 * j + 2 * sin(i + j), y - 6 - 5 * (i - 4) - 4 * j, max(.8, 4.4 - .8 * (i - 4) - .4 * j)), R=3, tex=.2) for j in range(3)]


@enemigo(112, 92, filas=dict(FILAS, mover=(8, 13), muerte=(9, 14)))
def escarabajo(c, s, t, m):  # rinoceronte acorazado: caparazón tornasolado con filetes de oro y un cuerno que levanta de golpe
    R = R5('0a1038 1a3a9c 2c78e0 68c4ff e4faff'); D = R5('12101e 2a2a44 4c4e72 7f84a8 c4cae0'); G = AMBAR; T_ = R5('0a2a38 0f7a7a 28c4a8 90f4d0 f0fff8'); W = R5('2a5a8a 5aa0d0 a4d8f4 dcf4ff ffffff'); P0 = 18
    i = cuadro(t, m, dict(FILAS, mover=(8, 13), muerte=(9, 14))); X = y = inc = 0; ala_ = 0; cu = 0; ojos = 'normal'; mb = .3
    base = [(-16, 1), (-2, 1), (12, 1)]
    if m == 'mover': y = .9 * onda(t * 2); inc = .025 * onda(t); cu = .06 * onda(t); mb = .3 + .3 * onda(t * 2)
    elif m == 'ataque': X, y, inc, cu, ala_, mb = ((-5, 2, .1, .34, 0, .1), (3, -2, -.1, -.2, .7, 1), (8, -4, -.2, -.5, 1, 1), (3, 0, -.02, 0, .3, .4))[i]; ojos = ('normal', 'furia', 'furia', 'normal')[i]
    elif m == 'golpe': X, y, inc, cu, mb = ((-4, 1, -.12, -.2, 1), (-1, 0, -.03, 0, .5))[i]; ojos = 'cerrados'
    if m == 'muerte' and i >= 2:  # panza arriba: el caparazón se hamaca y las patas se cierran
        k = min(1, (i - 2) / 5); a = .34 * sin(i * 1.9) * (1 - k); y = (-4, 7, 9, 9, 9, 9, 9)[i - 2]; q = lambda u, v: V(-2, y) + rot((u, v), a)
        c.p(R, B(q(-24, -4), q(-21, 5), q(-11, 9), q(3, 9), q(11, 5), q(13, -4)), R=9, luz=-.16); c.p(G, T([q(-24, -4), q(-6, -1.6), q(13, -4)], 1.2, 1.2), R=1.4); c.p(D, B(q(-22, -4.6), q(-14, -8), q(0, -8.4), q(11, -5), q(0, -2.6), q(-12, -2.6)), R=4, luz=.05)
        for u in (-14, -7, 0, 6): c.l(D, [q(u, -7.4), q(u + .8, -3)], 1.2, 0, dentro=D)
        for j in range(6): u = -14 + 4.6 * j; l = -1 if j < 3 else 1; b = 1.6 * onda(j * .31 + i * .4) * (1 - k); p0 = q(u, -6.6); p1 = p0 + V(l * lerp(5, 2.4, k) + b, -lerp(9, 7, k)); c.p(D, T([p0, p1, p1 + V(l * lerp(5, -4.4, k) + b, -lerp(4, 1, k))], 2, .9), R=2, luz=.12)
        c.p(D, B(q(11, -7), q(18, -8), q(23, -3), q(20, 3), q(12, 4)), R=5, luz=.06); c.p(D, T(curva(q(20, 2), q(30, 5), q(35, -3)), 3, 1), R=2.6, luz=.1); cerrado(c, q(18, -3), 1, 3.4, True)
        if i in (3, 4, 5): [polvo(c, l * 15, P0 + 1, (i - 3) * .4 + .1, l) for l in (-1, 1)]
        return
    if m == 'muerte': X, y, inc = ((-3, -4, -.4), (-3, -12, -1.4))[i]; ojos = 'cruz'; mb = 1
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    def pata(j, atras):
        a = q(-11 + j * 10 + (2 if atras else 0), 4); x = (-19, -3, 14)[j] + (3 if atras else 0); f = (j % 2) * .5 + (.5 if atras else 0)
        if m == 'mover': u = (t + f) % 1; k = (u - .5) * 2; pie = V(x + (5 - 20 * u if u < .5 else -5 + 10 * k), P0 - (2 if atras else 0) - (0 if u < .5 else 5.4 * sin(pi * k)))
        elif m == 'muerte': pie = a + V((-7, 0, 7)[j], 12 - 4 * i)
        else: pie = V(x + X * .3, P0 - (2 if atras else 0))
        k_, p = ik(a, pie, 9.4, 10.6, 1 if j == 0 else -1); c.p(D, [C(a, k_, 2.6, 2), C(k_, p, 1.8, 1)], R=2.2, luz=-.22 if atras else .06); c.p(D, P(k_ + V(-1.6, -.6), k_ + V(0, -3.6), k_ + V(1.6, -.6)), R=1.6, luz=-.1 if atras else .1)
        c.p(D, C(p, p + V(2.6, .2), 1, .7), R=1.2, luz=-.2 if atras else 0)
    for j in range(3): pata(j, True)
    if ala_:  # abre el caparazón y zumban las alas
        for l, z in ((-1, .3), (1, .06)):
            b = q(4, -11); a = pi + z + inc + .1 * (i % 2); g = lambda u, v: b + rot((u * (30 + 14 * ala_), v * 9), a); c.p(W, B(g(0, 0), g(.4, -.7), g(.9, -.62), g(1.05, .1), g(.8, .6), g(.3, .4)), R=5, alfa=205, luz=.06); c.l(W, [g(.05, 0), g(.95, -.1)], 1, 1, dentro=W); c.l(W, [g(.3, 0), g(.8, .4)], 1, 1, dentro=W)
        c.p(D, B(q(-24, 3), q(-20, -5), q(-6, -10), q(8, -8), q(9, 6), q(-8, 9)), R=7, luz=-.1); [c.l(D, [q(u, -8.4 + abs(u + 6) * .16), q(u - 1, 6)], 1.2, 0, dentro=D) for u in (-17, -11, -5, 1)]
    # caparazón (dos élitros); al abrirse se levantan desde adelante
    e = -.42 * ala_; b0 = V(7, -13); g = lambda u, v: q(*(b0 + rot((u - b0[0], v - b0[1]), -e if False else .0) if not ala_ else b0 + rot((u - b0[0], v - b0[1]), .34 * ala_)))
    c.p(R, B(g(-27, 4), g(-26, -7), g(-18, -16), g(-6, -20.4), g(6, -18), g(12, -9), g(12, 5), g(2, 9), g(-14, 9.4), g(-24, 7)), R=13, luz=-.04)
    c.p(T_, B(g(-25, 3), g(-22, -3), g(-10, 1), g(6, 1.6), g(11, 0), g(11, 5), g(0, 8), g(-14, 8.4), g(-23, 6)), R=6, linea=False, dentro=R, luz=-.12)
    c.p(G, T([g(-26.4, 4.6), g(-14, 8.6), g(2, 8.4), g(12, 4.6)], 1.3, 1.3), R=1.4, luz=.06)
    c.l(R, suave([g(9, -15), g(-4, -12), g(-17, -5), g(-26.6, 2)]), 1.7, 0, dentro=[R, T_])
    for L in ([g(4, -17.6), g(-8, -15.6), g(-20, -8)], [g(10, -8), g(-2, -5), g(-14, 1), g(-22, 5)], [g(11, -2), g(2, 2), g(-8, 6)]): c.l(R, suave(L), 1, 1, dentro=[R, T_])
    for u, v, r in ((-3, -8.6, 2.1), (-12.6, -3.4, 1.9), (3.4, -1.4, 1.8), (-6, 3.4, 1.5), (-15, -11.4, 1.5)): c.p(G, E(*g(u, v), r, r * .85), R=2, linea=False, dentro=[R, T_], luz=.1)
    c.p(R, B(g(-20, -9), g(-14, -15), g(-5, -18.4), g(-9, -14), g(-16, -8)), tono=4, linea=False, dentro=R)
    # pronoto y cabeza
    c.p(D, B(q(5, -14), q(13, -15.4), q(20, -10), q(21.4, -1), q(17, 6), q(7, 7), q(4, -3)), R=8, luz=.05, tex=.05); c.p(G, T([q(5.6, -13.6), q(3.8, -3), q(7, 7)], 1.2, 1.2), R=1.4, luz=.1); c.p(D, B(q(9, -11.6), q(14, -13), q(18, -9), q(13, -10)), tono=3, linea=False, dentro=D)
    for j in range(3): pata(j, False)
    h = lambda u, v: q(18, -1) + rot((u, v), inc + cu)
    for l in (-1, 1): a = h(7, 4.6 + l * .8); c.p(D, T(curva(a, a + rot((5, l * (1.4 + 2.6 * mb)), inc + cu), a + rot((7.6, l * 1.4 * mb), inc + cu)), 1.5, .6), R=1.6, luz=.18)  # mandíbulas
    c.p(D, B(h(-3, -6), h(4, -6.6), h(9.6, -2), h(9.4, 4), h(3, 6.6), h(-3, 5)), R=5, luz=.08)
    L_ = suave([h(6, -4), h(13, -6.4), h(18, -14), h(17.4, -23)]); c.p(D, T(L_, 3.6, 1.3), R=3, luz=.16); c.p(D, T([L_[-1], h(20.6, -27)], 1.3, .6), R=1.4, luz=.2); c.p(D, T([L_[-2], h(13, -26)], 1.3, .6), R=1.4, luz=.2)
    c.p(D, T(curva(h(1, -6), h(5, -12), h(3.4, -17)), 2.2, .8), R=2, luz=.18)
    if ojos in ('normal', 'furia'): c.p(INK, E(*h(4, -.8), 2.9, 2.7), tono=0, linea=False); c.p(ROJO, E(*h(4.3, -.7), 2.1, 1.8), R=2, linea=False, brilla=True, luz=.2 + .2 * (ojos == 'furia')); c.l(D, [h(.6, -4), h(7.4, -2)], 1.8, 0)
    else: cerrado(c, h(4, -.6), 1, 3.6, ojos == 'cruz', inc, ROJO, 3)
    for l in (0, 1): c.p(D, T(curva(h(7, -2 + l * 2), h(12, -3 + l * 3 + onda(t * (m == 'mover'), l * .3)), h(15, 0 + l * 3)), .9, .7), R=1.2, luz=.1)
    if m == 'golpe': [c.l(AMBAR, [V(X + 2, -14) + pol(7, a), V(X + 2, -14) + pol(12 + 4 * t, a)], 1.5, 3, brilla=True) for a in (-2.6, -1.9, -1.2, -.5)]
