"""Jefes, tercera tanda: Gigante de Escarcha, Heraldo del Vacío y Avatar de la Ruina."""
from jefes_medios import *
from enemigos_extremos import NIEVE

PIEL_H = R5('0c1e4a 2a5a96 5a9ed0 a0d8f0 e6fbff'); PIEL_H_ = R5('0a1638 1f4478 4480b4 7cb8dc b8e4f4'); PELO = R5('343660 8289b4 ccd4ec f4f8ff ffffff'); CUERO = R5('1e1218 4a2e2c 7a5040 ae7c58 e0b48a'); RUNA = R5('0a4a6a 18a0d0 4ae8ff b8fcff ffffff'); CAPA_H = R5('0a1030 1a2a62 2c4a94 5078c4 90b4ec')


@jefe(420, 390, filas=dict(FILAS_J, mover=(8, 7)))
def gigante_escarcha(c, s, t, m):  # rey de los gigantes de hielo: barba de carámbanos, manto con cabeza de oso, corazón congelado y un martillo de hielo tallado; al morir se congela y se hace pedazos
    P0 = 86; i = cuadro(t, m, FILAS_J); X = y = inc = 0; cab = V(0, 0); ic = 0; ab = .1; ojos = 'normal'; w = t; pie = [0, 0]; hel = 0; luz = 2; dos = False; M0 = V(-74, 34); mar = (V(68, 12), -1.2)
    if m == 'mover': k = onda(t); X = 3 * k; y = -4 * abs(k) + 2; inc = .04 * k; pie = [max(0, k) * 11, max(0, -k) * 11]; mar = (V(68 + 3 * onda(t, .1), 12 + 4 * onda(t, .2)), -1.2 + .07 * onda(t, .1)); M0 = V(-74 - 7 * k, 34 - 4 * abs(k)); cab = V(1.4 * onda(t, -.1), 1.4 * abs(onda(t, -.06))); luz = 2 + (k > .4); ab = .1 + .1 * abs(k)
    elif m == 'carga': k = onda(t); y = (-3, -5, -4, -2)[i]; X = (0, -1, 1, 0)[i]; inc = -.09; mar = (V(34 + k, -84 + 2 * k), -1.95 + .04 * k); dos = True; cab = V(-2, 2); ic = -.1; ab = .7 + .2 * k; ojos = 'furia'; luz = 3 + i % 2
    elif m == 'ataque': X, y, inc, mar, cab, ic, ab, luz = ((-8, -6, -.18, (V(14, -88), -2.3), V(-4, 0), -.18, .5, 4), (10, 1, .14, (V(84, -34), -.32), V(6, 2), .1, 1.1, 4), (16, 12, .24, (V(76, 32), .13), V(9, 5), .16, .9, 4), (6, 3, .08, (V(74, 26), -.45), V(3, 2), .05, .3, 2))[i]; dos = i < 3; ojos = 'furia'; w = .2 * i; M0 = V(-60, 34)
    elif m == 'golpe': X, y, inc, mar, M0, cab, ic, ab, luz = ((-9, 0, -.15, (V(58, 22), -.9), V(-84, 6), V(-7, -4), -.3, .8, 1), (-3, 0, -.05, (V(64, 18), -1.1), V(-78, 24), V(-2, -1), -.1, .4, 2))[i]; ojos = 'cerrados'; w = .4 * i
    else: w = .1 * i; X, y, inc, mar, M0, cab, ic, ab, luz = ((-8, 0, -.14, (V(58, 24), -.8), V(-84, 2), V(-7, -4), -.3, .9, 4), (5, -1, .07, (V(72, -4), -1.0), V(-70, -34), V(3, -2), .1, 1.1, 4), (0, -2, 0, (V(70, -14), -1.1), V(-76, -48), V(0, -5), -.16, 1.2, 4))[min(i, 2)]; ojos = ('cerrados', 'grande', 'grande')[min(i, 2)]; hel = (0, .15, .45, .75, 1, 1)[min(i, 5)]
    q = lambda u, v: V(X, y) + rot((u, v), inc); PI, PI_, PE, CU, CA, AC, OR = [hacia(R, HIELO, .8 * hel) for R in (PIEL_H, PIEL_H_, PELO, CUERO, CAPA_H, ACERO, ORO)]; viva = hel < .9; H = HIELO
    def martillo(p, an):
        u = V(cos(an), sin(an)); n = V(-u[1], u[0]); g = lambda a, b: p + n * a + u * b; c.p(CU, T([g(0, -32), g(0, 74)], 4, 4), R=4, tex=.12); [c.l(CU, [g(-4, v), g(4, v + 4)], 1.8, 1, dentro=CU) for v in range(-26, 24, 6)]; c.p(AC, P(g(-5, -30), g(5, -30), g(0, -44)), R=4); c.p(AC, P(g(-7, 58), g(7, 58), g(9, 68), g(-9, 68)), R=4)
        for l in (-1, 1): prisma(c, H, g(l * 28, 86), g(l * 46, 86), 9, brilla=True)
        facetas(c, H, [g(*e) for e in ((-24, 66), (24, 66), (33, 74), (33, 98), (24, 106), (-24, 106), (-33, 98), (-33, 74))], .66, brilla=True, tono=2)
        for l in (-1, 1): c.p(AC, P(g(l * 13, 63), g(l * 20, 63), g(l * 20, 109), g(l * 13, 109)), R=3); [c.p(AC, E(*g(l * 16.5, v), 1.6), tono=4, linea=False) for v in (69, 86, 103)]
        c.p(OR, P(g(0, 72), g(10, 86), g(0, 100), g(-10, 86)), R=4); [c.l(RUNA, [g(*e) for e in L], 2, 3 + (luz > 3), brilla=viva) for L in ([(0, 78), (0, 94)], [(0, 82), (4.4, 86), (0, 90)], [(0, 82), (-4.4, 86)])]; c.l(H, [g(-28, 74), g(-28, 90)], 2, 4, brilla=True); c.l(H, [g(-24, 70), g(-12, 70)], 1.6, 4, brilla=True)
    def cabeza(o, a, viva=True):
        h = lambda u, v: V(*o) + rot((u * 1.08, v * 1.08), a); b = 8 * ab; d = 2.4 * onda(w, .1)
        c.p(PE, B(h(-24, -14), h(-14, -30), h(12, -31), h(27, -14), h(33 + d, 12), h(26 + d, 30), h(-24 + d, 32), h(-31 + d, 12)), R=9, tex=.16, luz=-.16)
        for l in (-1, 1): z = curva(h(l * 17 + 2, -17), h(l * 44 + 2, -18), h(l * 43 + 2, -50), 9); c.p(H, T(z, 7.4, .8), R=6, luz=.02, brilla=True); [c.l(H, [z[k] + V(0, -5 + k * .5), z[k] + V(l * 1.5, 5 - k * .5)], 1.4, 1, brilla=True, dentro=H) for k in (1, 2, 3, 4, 5)]; c.p(PI, P(h(l * 20 + 2, -8), h(l * 37 + 2, -13), h(l * 23 + 2, 5)), R=4)
        for u, L, an_ in ((-15, 21, -.34), (19, 20, .34), (-7, 29, -.15), (11, 27, .16), (2, 37, 0)): prisma(c, H, h(u, -22), h(u, -22) + rot((0, -L), a + an_), 5.4, brilla=True)
        c.p(PI, B(h(-21, -6), h(-18, -22), h(0, -28), h(20, -23), h(25, -6), h(24, 10), h(12, 18), h(-8, 18), h(-20, 10)), R=14, tex=.1)
        c.p(AC, P(h(-21, -24), h(0, -29), h(23, -24), h(24, -16), h(1, -20), h(-21, -16)), R=3, luz=.05); c.p(RUNA, P(h(1, -30), h(6, -24), h(1, -18), h(-4, -24)), R=3, luz=.2, brilla=viva); [c.p(OR, E(*h(u, -21 + abs(u - 1) * .06), 1.7), tono=3, linea=False) for u in (-15, -10, 12, 17)]
        c.p(PI, P(h(-20, -12), h(-6, -11), h(2, -6), h(10, -11), h(24, -12), h(20, -5), h(9, -2), h(2, 0), h(-5, -2), h(-17, -5)), R=4, luz=.1)
        for l, u in ((-1, -9), (1, 13)): ojo_jefe(c, h(u, -3), l, 6.6, RUNA, ojos if viva else 'cerrados', a, False); c.p(PE, P(h(u - l * 9, -6 + (ojos == 'furia') * 2), h(u + l * 3, -13), h(u + l * 15, -15), h(u + l * 13, -10), h(u + l * 4, -8), h(u - l * 6, -2 + (ojos == 'furia') * 2)), R=3, tex=.1)
        # barba: una masa de escarcha y carámbanos
        for k, (u, L) in enumerate(((-21, 27), (25, 26), (-15, 38), (19, 36), (-8, 47), (12, 46), (2, 54))): e = h(u, 12 + b * .6); prisma(c, H, e, e + rot((d * .7 + (u - 2) * .12, L + b * .5), a), 6.6, brilla=True, b_=-.05)
        c.p(PE, P(h(-22, 0), h(-14, 7), h(-4, 5), h(8, 5), h(18, 7), h(26, 0), h(29, 13), h(24, 24), h(21, 19), h(16, 32), h(11, 23), h(5, 36 + b), h(0, 24), h(-6, 34 + b), h(-10, 22), h(-17, 28), h(-19, 18), h(-26, 17)), R=8, tex=.2)
        if ab > .25: c.p(INK, B(h(-7, 10), h(2, 7), h(12, 10), h(9, 13 + b), h(2, 15 + b), h(-4, 13 + b), n=4), tono=0, linea=False); c.p(RUNA, E(*h(3, 11 + b), 5, b * .24), tono=2, linea=False, brilla=viva, dentro=INK); [c.p(DIENTE, P(h(u - 2.4, 8), h(u + 2.4, 8), h(u + 1.6, 12.4), h(u - 1.6, 12.4)), tono=3, linea=False) for u in (-2, 3, 8)]
        for l in (-1, 1): c.p(PE, P(h(3, 5), h(3 + l * 9, 3), h(3 + l * 20, 8), h(3 + l * 26, 17), h(3 + l * 15, 14), h(3 + l * 5, 11)), R=4, tex=.12, luz=.08)
        c.p(PI, B(h(-1, -7), h(6, -7), h(11, 3), h(9, 8), h(2, 9), h(-4, 7), h(-4, 2)), R=5, luz=.12)
    def esquirla(p, r, a, k): facetas(c, H, [V(*p) + rot((e[0] * r, e[1] * r), a) for e in ((-1, -.2), (-.3, -.9), (.7, -.7), (1, .3), (.2, .9), (-.7, .7))], .5, brilla=True, tono=2 + k % 2)
    if m == 'muerte' and i >= 6:  # en mil pedazos
        k = (i - 6) / 5; v = min(1, (i - 5) / 3); u_ = v * v; cae = lambda a, b, alto=26: V(lerp(a[0], b[0], v), lerp(a[1], b[1], u_) - alto * sin(pi * min(1, v * 1.05)))
        c.p(NIEVE, B((-96 * min(1, .4 + v), P0 + 2), (-58, P0 - 8 * v), (-8, P0 - 12 * v), (50, P0 - 8 * v), (100 * min(1, .4 + v), P0 + 2), (0, P0 + 6)), R=7, tex=.16, luz=-.1)
        for j, (a, b, rx, ry, g) in enumerate((((-50, -30), (-64, P0 - 13), 20, 15, .2), ((52, -20), (58, P0 - 14), 21, 16, -.15), ((-24, 10), (-36, P0 - 19), 22, 20, .4), ((30, 24), (24, P0 - 17), 20, 17, -.3), ((-8, -30), (-8, P0 - 27), 19, 17, .1), ((-30, 60), (-88, P0 - 7), 12, 9, .1), ((40, 60), (90, P0 - 7), 13, 9, 0))): p = cae(a, b); facetas(c, H, [p + rot((rx * e[0], ry * e[1]), g + (1 - v) * (3 if j % 2 else -3)) for e in ((-1, -.3), (-.45, -1), (.4, -.9), (1, -.2), (.8, .8), (-.7, .9))], .55, brilla=i < 9, tono=2 + j % 2)
        martillo(cae((70, -14), (12, P0 - 42), 34), lerp(-1.1 + TAU, .1, v))
        cabeza(cae((8, -70), (-14, P0 - 37), 30) - V(0, 4 * (i == 9)), 1.2 * v, False)
        p = cae((22, 11), (44, P0 - 44), 40); z = max(0, 1 - max(0, i - 8) / 3.5); facetas(c, RUNA if z > .3 else H, [p + pol(9, TAU * j / 6 + .3) for j in range(6)], .55, brilla=z > 0, tono=4 if z > .6 else 3); z > .5 and c.p(RUNA, destello(*p, 20 * z, 4 * z, 4, .4), tono=4, linea=False, brilla=True)
        for j in range(24):
            e = (i - 5.4) / 4.4 - .2 * az(j, 5); a = -pi * (j + .5) / 24 + .2 * (az(j) - .5); 0 < e < 1 and esquirla(pol(46 + 120 * e ** .6 * (.5 + .6 * az(j, 1)), a) + V(0, 110 * e * e), (2.4 + 6 * az(j, 2)) * (1 - .6 * e), j + 4 * e, j)
        if i == 6: c.p(H, destello(0, -6, 78, 26, 14, .1), tono=3, linea=False, brilla=True); c.p(H, destello(0, -6, 52, 24, 14, .1), tono=4, linea=False, brilla=True); anillo_luz(c, V(0, -6), 108, 6, H, 3)
        if i < 10: [nube(c, l * 64, P0 + 1, .1 + .22 * (i - 6), l, 16, NIEVE, sem=l) for l in (-1, 1)]
        return
    # capa
    a, b = 5 * onda(w, .1), 5 * onda(w, .4); c.p(CA, B(q(-50, -40), q(-64, -10), q(-68 + a * .5, 28), q(-74 + a, 62), q(-58 + a, 58), q(-46 + b, 72), q(-28, 62), q(0, 72), q(28, 62), q(46 + a, 74), q(60 + b, 58), q(74 + b, 64), q(66 + b * .5, 28), q(62, -10), q(48, -40)), R=16, tex=.14, luz=-.12)
    for u, v in ((-56, -62), (-44, -46), (46, 48), (57, 62)): c.l(CA, [q(u * .9, -10), q(u, 24), q(v + a * .6, 58)], 2.4, 1, dentro=CA)
    def brazo(l, p, Q, puño=True):
        sh = q(l * 54, -30); cd, p = ik(sh, V(X * .4, 0) + p, 38, 38, -l if p[1] > -40 else l); c.p(Q, T([sh, cd], 17, 13), R=12, tex=.1); c.p(Q, T([cd, p], 14, 10.6), R=11, tex=.1); d = (p - cd) / max(1e-6, np.hypot(*(p - cd))); n = V(-d[1], d[0]); g = lambda a, b: cd + d * b + n * a
        [c.l(RUNA, [sh + (cd - sh) * .45 + V(*e) for e in L], 1.8, max(1, luz - 1), brilla=viva and luz > 2, dentro=Q) for L in ([(-5, -7), (3, 0), (-4, 6)], [(3, 0), (8, -5)])]
        c.p(CU, P(g(-15, 9), g(15, 9), g(12.6, 32), g(-12.6, 32)), R=9, tex=.12); [c.p(AC, P(g(-15.4, v), g(15.4, v), g(14.6, v + 6), g(-14.6, v + 6)), R=4) for v in (8, 26)]; s_ = 1 if n[1] * 1 + n[0] * l * -1 < 0 else -1; [prisma(c, H, g(s_ * 11, v), g(s_ * 27, v - 6), 4.6, brilla=True) for v in (14, 23)]
        c.p(PE, P(*[g((-1 if k % 2 else 1) * 0 + lerp(-17, 17, k / 8), 5 + (8 if k % 2 else -1)) for k in range(9)], g(15, -6), g(-15, -6)), R=5, tex=.16); return p, d
    def puño(p, Q, an): g = lambda a, b: p + rot((a, b), an); c.p(Q, B(g(-12, -9), g(0, -13), g(12, -9), g(13, 5), g(4, 12), g(-8, 11), g(-13, 3)), R=9, tex=.08, luz=.04); [c.l(Q, [g(u, -11), g(u * 1.05, 4)], 1.6, 0, dentro=Q) for u in (-6, 0, 6)]
    pm, an = mar; pm = V(X * .4, 0) + pm; um = V(cos(an), sin(an))
    if dos: p0, _ = brazo(-1, mar[0] - um * 22 + V(-2, 0), PI_)
    else: p0, d0 = brazo(-1, M0, PI_); puño(p0, PI_, math.atan2(d0[1], d0[0]) - pi / 2)
    # piernas con botas de piel
    for l, z in ((-1, pie[0]), (1, pie[1])):
        Q = PI_ if l < 0 else PI; p = V(l * 29 + 3 + X * .3, P0 - 9 - z); r = q(l * 20, 40); k = lerp(r, p, .5) + V(l * 5, 0); c.p(Q, T([r, k, p + V(0, -8)], 17, 13), R=11, tex=.1)
        c.p(CU, B(p + V(-15, -20), p + V(14, -20), p + V(17, -6), p + V(29, 0), p + V(28, 8), p + V(-15, 9), p + V(-18, 0)), R=8, tex=.12); c.p(AC, P(p + V(17, -4), p + V(29, 1), p + V(28, 8), p + V(16, 8)), R=4); c.l(CU, [p + V(-14, 4), p + V(14, 4)], 1.8, 0, dentro=CU)
        c.p(PE, P(*[p + V(lerp(-20, 20, j / 8), -14 + (8 if j % 2 else 0)) for j in range(9)], p + V(18, -29), p + V(6, -32), p + V(-8, -31), p + V(-18, -28)), R=6, tex=.16)
    # torso
    c.p(PI, B(q(-53, -34), q(-30, -50), q(4, -52), q(40, -48), q(57, -30), q(52, -2), q(41, 24), q(38, 42), q(-36, 42), q(-40, 22), q(-52, -2)), R=24, tex=.12)
    for L in ([(-42, -4), (-28, 2), (-10, 1), (0, -6)], [(6, 1), (24, 3), (40, -4)], [(2, -30), (1, -6), (2, 26)], [(-26, 12), (-14, 14), (-3, 12)], [(-24, 23), (-12, 25), (-3, 23)]): c.l(PI, [q(*p) for p in L], 2, 1, dentro=PI)
    o = q(22, 11)  # corazón congelado
    for L in ([(8, -10), (18, -18), (16, -26)], [(-10, 3), (-18, 8), (-26, 4), (-34, 10)], [(8, 9), (14, 18), (10, 24)], [(-9, -9), (-20, -12)]): c.l(RUNA, [o + rot(p, inc) for p in L], 2.2, max(1, luz - 1), brilla=viva and luz > 1, dentro=PI)
    c.p(INK, P(*[o + pol(14 + 2 * (j % 2), TAU * j / 9 + .2) for j in range(9)]), tono=0); facetas(c, RUNA, [o + pol(10.6 + (luz > 3), TAU * j / 6 + .3) for j in range(6)], .55, brilla=viva, tono=min(4, luz + (luz > 2)), b=.1 * luz - .2); luz > 3 and viva and c.p(RUNA, destello(*o, 22, 4, 4, .4 + w), tono=4, linea=False, brilla=True)
    for L in ([(-34, -20), (-30, -12), (-34, -6)], [(-26, -18), (-22, -10)]): c.l(RUNA, [q(*p) for p in L], 1.8, max(1, luz - 1), brilla=viva and luz > 2, dentro=PI)
    # faldón de piel, cinturón y tabardo con runas
    c.p(PE, P(q(-40, 34), q(40, 34), q(45, 50), q(38, 48), q(34, 62), q(27, 51), q(21, 65), q(14, 52), q(-12, 52), q(-19, 65), q(-26, 51), q(-34, 62), q(-37, 48), q(-46, 50)), R=8, tex=.2)
    k = 4 * onda(w, .2); c.p(CA, P(q(-13, 38), q(15, 38), q(17 + k * .5, 62), q(9 + k, 70), q(2 + k, 78), q(-6 + k, 70), q(-15 + k * .5, 62)), R=7, tex=.1); c.l(OR, [q(-11, 40), q(-12 + k * .5, 61), q(2 + k, 75), q(14 + k * .5, 61), q(13, 40)], 2, 2, dentro=CA); [c.l(RUNA, [q(*p) for p in L], 2, max(2, luz), brilla=viva) for L in ([(1, 50), (1 + k * .5, 66)], [(1, 53), (6, 57), (1 + k * .3, 60)])]
    c.p(CU, P(q(-41, 29), q(0, 33), q(42, 29), q(42, 40), q(0, 44), q(-41, 40)), R=6, tex=.12); [c.p(OR, E(*q(u, 35 - abs(u) * .06), 2.6), R=2) for u in (-34, -24, 26, 36)]; c.p(OR, P(*[q(1, 37) + pol(12, TAU * j / 8 + inc) for j in range(8)]), R=5); c.p(H, P(q(1, 29), q(8, 37), q(1, 45), q(-6, 37)), R=4, luz=.1, brilla=True)
    # manto de piel con la cabeza del oso
    def flecos(R0, R1, n, v0, largo, luz_): c.p(PE, P(q(R0, -24), *[q(lerp(R0, R1, (j + .5 * az(j, n + 2) - .25) / n), v0 + 11 * (1 - (lerp(-1, 1, j / n)) ** 2) + (largo * (.7 + .6 * az(j, n)) if j % 2 else 4 * az(j, n + 1))) for j in range(n + 1)], q(R1, -26), q(R1 - 6, -46), q(44, -60), q(10, -64), q(-24, -62), q(R0 + 8, -48)), R=11, tex=.2, luz=luz_)
    flecos(-74, 78, 14, -18, 13, -.06); flecos(-66, 70, 11, -30, 12, .08); [c.l(PE, [q(u, -52 + abs(u) * .16), q(u * 1.06 + 2, -42 + abs(u) * .12)], 1.6, 1, dentro=PE) for u in (-56, -44, -30, 34, 46, 58)]
    o = q(-56, -44); g = lambda u, v: o + rot((-u, v), inc + .1); [c.p(PE, E(*g(u, v), 6.4), R=5, luz=lz) for u, v, lz in ((-12, -14, -.05), (8, -17, .05))]; [c.p(PI_, E(*g(u, v), 3), tono=1, linea=False) for u, v in ((-12, -13), (8, -16))]; c.p(PE, B(g(-17, -2), g(-12, -14), g(2, -17), g(15, -10), g(18, 2), g(12, 12), g(-8, 13)), R=11, tex=.14); c.p(PE, B(g(6, -4), g(18, -4), g(26, 3), g(24, 12), g(10, 14), g(3, 6)), R=7, luz=.06); c.p(INK, E(*g(25, 2), 4, 3), tono=0); [c.l(INK, [g(u - 3, -4), g(u, -2.4), g(u + 3, -4)], 1.6, 0) for u in (-3, 10)]; c.l(PE, [g(12, 10), g(20, 9), g(24, 7)], 1.5, 0, dentro=PE); [c.p(DIENTE, P(g(u - 2, 11), g(u + 2, 11), g(u, 17)), R=2) for u in (12, 19)]
    if hel > .3:  # el hielo sube desde los pies
        for j in range(11): u = lerp(-52, 58, j / 10); h = (26 + 34 * az(j, 3)) * min(1.2, hel * 1.2); prisma(c, H, (u, P0 + 3), (u + (u - 3) * .18, P0 - h), 7 + 3 * az(j), brilla=True)
    cabeza(q(8, -66) + cab, inc * .5 + ic, viva)
    if i == 1 and m == 'ataque': c.p(H, B(pol(118, -2.2, (0, -10)), pol(132, -1.7, (0, -10)), pol(140, -1.1, (0, -10)), pol(142, -.55, (0, -10)), pol(120, -.42, (0, -10)), pol(112, -1.0, (0, -10)), pol(112, -1.6, (0, -10))), tono=3, linea=False, brilla=True); c.p(H, B(pol(122, -1.8, (0, -10)), pol(133, -1.2, (0, -10)), pol(136, -.6, (0, -10)), pol(122, -1.0, (0, -10))), tono=4, linea=False, brilla=True)
    p1, d1 = brazo(1, mar[0], PI); martillo(p1, an); puño(p1, PI, an + pi / 2); dos and puño(p1 - um * 22, PI_, an + pi / 2)
    if m == 'carga':
        for j in range(3): a = TAU * (t + j / 3); z = [V(cos(a + u) * (96 + 8 * j), -20 + 34 * j + sin(a + u) * 20) for u in np.linspace(0, 1.5, 10)]; c.p(H, T(z, .7, 2.2), tono=3, linea=False, brilla=True)
        for j in range(16): u = (t + az(j)) % 1; c.d((az(j, 2) - .5) * 200, P0 - 150 * u, H[3 + (j % 2)], 2 + (j % 3 == 0), 2, True)
    if m == 'ataque' and i == 2:
        o = V(166, P0 - 2)
        for u, r, h, a in ((-36, 7, 30, -.6), (-16, 9, 46, -.26), (8, 10, 58, .04), (32, 8, 40, .34)): prisma(c, H, o + V(u * .8, 5), o + V(u * .8, 0) + rot((0, -h), a), r, brilla=True)
        martillo(p1, an); puño(p1, PI, an + pi / 2); [nube(c, 164 + l * 12, P0 + 4, .1, l, 11, NIEVE, sem=l) for l in (-1, 1)]; [esquirla(o + V(-10, 0) + pol(56 + 14 * az(j), -pi * (j + .5) / 7), 3 + 3 * az(j, 2), j, j) for j in range(7)]
    if m == 'golpe' or (m == 'muerte' and i < 2): [esquirla(q(12, -30) + pol(54 + 22 * i + 14 * az(j), -pi * (j + .5) / 8), 3 + 3.4 * az(j, 2), j, j) for j in range(8)]
    if m == 'muerte' and i in (4, 5):  # grietas antes de romperse
        for L in ([(8, -96), (2, -70), (12, -48), (0, -24), (10, 4), (-4, 34), (4, 60)], [(-60, -30), (-36, -22), (-24, -4), (0, -8)], [(66, -20), (44, -14), (30, 4), (10, 4)], [(-34, 74), (-22, 48), (-4, 34)])[:2 if i == 4 else 4]: c.l(RUNA, [q(*p) for p in L], 5, 3, brilla=True); c.l(RUNA, [q(*p) for p in L], 2.2, 4, brilla=True)
        i == 5 and haces(c, q(22, 11), RUNA, [-2.9, -2.3, -1.7, -1.1, -.5, .1, 2.9], 30, 104, 7)


TELA = R5('0a0620 1c1244 38247a 6242b8 a888f0'); COSMOS = R5('04020e 0a0626 1c1050 4a2a9a b070ff'); DISCO = R5('5a1a08 d8500c ffa82a ffe68a fffdf0'); PALIDA = R5('1a1038 4a3a80 8a76c8 c8baf4 f8f4ff')


def agujero(c, o, r, w, inc=-.22, k=1., ojos=None, R=DISCO):
    """Agujero negro con su disco de luz: la mitad de atrás se ve doblada por arriba. k: tamaño del disco."""
    e = lambda u, a, b=.27: V(*o) + rot((cos(u) * a, sin(u) * a * b), inc); A = np.linspace(0, pi, 19)
    banda = lambda a0, a1, us, b=.27: P(*[e(u, a1, b) for u in us], *[e(u, a0, b) for u in us[::-1]])
    for a0, a1, to in ((1.3, 3.0, 1), (1.4, 2.62, 2), (1.5, 2.2, 3)): c.p(R, banda(a0 * r, a1 * r * k, A + pi), tono=to, linea=to == 1, brilla=True)
    for a0, a1, to in ((1.0, 1.72, 2), (1.05, 1.52, 3), (1.1, 1.3, 4)): c.p(R, [E(*o, a1 * r), ('-', E(*o, a0 * r))], tono=to, linea=False, brilla=True)
    c.p(INK, E(*o, r * 1.06), tono=0, linea=False)
    if ojos:
        for l, u in ((-1, -.36), (1, .5)): ojo_jefe(c, V(*o) + V(u * r, -.16 * r), l, r * .34, VIOL, ojos, 0, False) if ojos not in ('cerrados', 'cruz') else cerrado(c, V(*o) + V(u * r, -.16 * r), l, r * .3, ojos == 'cruz', 0, VIOL, 3)
    for a0, a1, to in ((1.14, 3.0, 1), (1.2, 2.66, 2), (1.3, 2.24, 3), (1.4, 1.8, 4)): c.p(R, banda(a0 * r, a1 * r * k, A), tono=to, linea=to == 1, brilla=True)
    for a0, a1, to in ((1.14, 2.98, 1), (1.4, 2.64, 2), (1.5, 2.2, 3)): [c.p(R, banda(a0 * r, a1 * r * k, z + np.linspace(-.2, .2, 7)), tono=to, linea=False, brilla=True) for z in (0, pi)]  # tapa la costura de las dos mitades
    for j in range(6):
        u = TAU * (j + w) / 6; x = sin(u) > 0 or abs(cos(u)) > .55; x and c.l(R, [e(u - .2, 2.4 * r * k), e(u, 2.42 * r * k), e(u + .2, 2.4 * r * k)], 1.6, 4, brilla=True)


@jefe(400, 370, filas=dict(FILAS_J, mover=(8, 8)))
def heraldo_vacio(c, s, t, m):  # profeta con un agujero negro por cabeza, el cielo adentro de la túnica y cuatro manos sueltas con un ojo en cada palma; al morir se lo traga su propio agujero
    R, K, M_ = TELA, COSMOS, PALIDA; P0 = 88; i = cuadro(t, m, FILAS_J); X = y = inc = 0; r = 17; k = 1; suc = 0; ojos = 'normal'; w = t; hz = 1; hb = V(0, 0); gh = t; tira = 0
    man = [[-88, -44, -pi / 2 - .5, .7], [90, -48, -pi / 2 + .5, .7], [-78, 30, pi * .86, .6], [80, 26, pi * .14, .6]]
    if m == 'mover': y = 5 * onda(t); inc = .03 * onda(t, .2); hb = V(0, 2 * onda(t, .3)); [(e.__setitem__(0, e[0] + 4 * onda(t, .1 + j * .27)), e.__setitem__(1, e[1] + 7 * onda(t, .2 + j * .23)), e.__setitem__(2, e[2] + .12 * onda(t, j * .3)), e.__setitem__(3, e[3] + .2 * onda(t, j * .21))) for j, e in enumerate(man)]
    elif m == 'carga': y = (-4, -6, -5, -3)[i]; X = (0, 1, -1, 0)[i]; r = (21, 22, 21, 23)[i]; k = 1.06 + .05 * (i % 2); hz = 1.1; ojos = 'furia'; tira = 1; man = [[-76 + az(i), -98 - 2 * az(i, 1), .55, .5], [82 + az(i, 2), -100 - 2 * az(i, 3), pi - .55, .5], [-80 + az(i, 4), -34, -.42, .5], [86 + az(i, 5), -36, pi + .42, .5]]
    elif m == 'ataque': X, y, inc, r, k, hz, man = ((-5, -4, -.08, 23, .8, .94, [[-34, -34, -.9, .1], [40, -36, pi + .9, .1], [-32, 6, -.5, .1], [38, 4, pi + .5, .1]]), (7, 1, .06, 19, 1.3, 1.24, [[-116, -70, -pi / 2 - .9, 1], [122, -74, -pi / 2 + .9, 1], [-108, 40, pi * .82, 1], [114, 36, pi * .18, 1]]), (4, 0, .03, 18, 1.18, 1.16, [[-110, -64, -pi / 2 - .8, 1], [116, -68, -pi / 2 + .8, 1], [-102, 38, pi * .84, 1], [108, 34, pi * .16, 1]]), (0, 0, 0, 17, 1.05, 1.03, [[-96, -50, -pi / 2 - .6, .8], [98, -54, -pi / 2 + .6, .8], [-86, 32, pi * .85, .7], [88, 28, pi * .15, .7]]))[i]; ojos = 'furia'; w = .25 * i; gh = .3 * i
    elif m == 'golpe': X, y, inc, r, k, hz, hb, man = ((-10, -3, -.2, 13.5, 1.24, .92, V(-7, -4), [[-104, -22, pi + .5, 1], [70, -70, -.9, 1], [-92, 44, 2.3, 1], [66, 44, .9, 1]]), (-4, 0, -.07, 15.5, 1.1, .97, V(-2, -1), [[-96, -36, -pi / 2 - .8, .8], [82, -58, -pi / 2 + .2, .8], [-84, 36, 2.6, .8], [74, 34, .6, .8]]))[i]; ojos = 'cerrados'; w = .3 * i
    else: w = .22 * i; X, y, inc, hb = ((-9, -4, -.18, V(-6, -4)), (5, -5, .08, V(3, -3)), (0, -4, 0, V(0, 0)))[min(i, 2)]; r = (14, 24, 28, 32, 36, 40, 38)[min(i, 6)]; k = (1.25, .9, .96, 1, 1.04, 1.08, 1.1)[min(i, 6)]; suc = (0, 0, .14, .36, .62, .88, 1)[min(i, 6)]; hz = 1; ojos = 'cerrados' if i == 0 else 'grande' if i == 1 else None; tira = suc > 0; man = [[e[0] + 8 * (az(i, j) - .5), e[1] - 12, e[2], 1] for j, e in enumerate(man)]
    ho = V(X, y) + rot((2, -70), inc) + hb  # el agujero
    if m == 'muerte': ho = lerp(ho, V(2, -34), suc)
    def q(u, v):
        p = V(X, y) + rot((u, v), inc)
        if not suc: return p
        d = p - ho; f = np.hypot(*d) / 130; z = max(0, 1 - suc * (1.35 - .35 * min(1, f))); return ho + rot(d * z, 2.6 * suc * (1.2 - .5 * f))
    z = max(.05, 1 - suc)
    def halo(o, e, ap=1., viva=True, incl=0., roto=0):  # aro de oro con runas
        g = lambda a, rr: V(*o) + rot((cos(a) * rr * e, sin(a) * rr * e * ap), incl)
        for j in range(12):
            a = TAU * (j + gh) / 12 - pi / 2
            if roto and j in (3, 4): continue
            L = 69 if j % 2 == 0 else 61; c.p(ORO if j % 2 else VIOL, P(g(a - .09, 53), g(a, L), g(a + .09, 53), g(a, 48)), R=3, luz=.05, brilla=viva and j % 2 == 0)
        us = np.linspace(.9 if roto else 0, TAU - (.05 if roto else 0), 44); c.p(ORO, P(*[g(u, 54) for u in us], *[g(u, 46.5) for u in us[::-1]]), R=4, luz=.02)
        for j in range(12):
            a = TAU * (j + .5) / 12 + (.9 if roto else 0) * .3; n = (g(a, 56) - g(a, 45)) / 11.; t_ = V(-n[1], n[0]); b = g(a, 50.4); G = VIOL if viva else ORO; [c.l(G, [b + n * v0 * 1.0 + t_ * u0, b + n * v1 + t_ * u1], 1.3, 3 if viva else 1, brilla=viva, dentro=ORO) for (u0, v0, u1, v1) in (((-2, -2, 0, 2), (0, 2, 2, -2)), ((0, -2.4, 0, 2.4), (-2, 0, 2, 0)), ((-2, 2, 2, -2), (0, 0, 2, 2)))[j % 3]]
        viva and c.p(VIOL, [E(*o, 43.6 * e, 43.6 * e * ap, incl), ('-', E(*o, 41.6 * e, 41.6 * e * ap, incl))], tono=2, linea=False, brilla=True)
    def mano(e, l, j, z=1.):
        p = q(e[0], e[1]) if suc else V(X * .4 + e[0], y * .4 + e[1]); an = e[2] + 2.4 * suc; ab = max(0, min(1, e[3])); u = V(cos(an), sin(an)); n = V(-u[1], u[0]) * l; g = lambda a, b: p + (n * a + u * b) * 1.12 * z
        if z < .12: return
        c.p(R, P(g(-9, -10), g(9, -10), g(17, -34), g(9, -30), g(5, -44), g(-1, -33), g(-7, -46), g(-11, -31), g(-18, -35)), R=7, tex=.12); c.p(K, P(g(-7, -20), g(7, -20), g(11, -30), g(4, -27), g(-1, -30), g(-6, -28), g(-12, -31)), tono=1, linea=False, dentro=R)
        for a, L, b in ((-.95 - .3 * ab, 15, (-10, 0)), (-.3 * (.4 + ab), 17, (-8.6, 9)), (-.1 * (.4 + ab), 20, (-3, 11.4)), (.1 * (.4 + ab), 19, (3, 11.2)), (.32 * (.4 + ab), 15, (8.6, 8.6))):
            d = lambda a: n * sin(a) + u * cos(a); cu = (1 - ab) * .9; p0 = g(*b); p1 = p0 + d(a) * L * .55 * z; p2 = p1 + d(a - cu * (1 if a > 0 else -1) * .8) * L * .55 * z; c.p(M_, T([p0, p1, p2], 3.7 * z, 2.3 * z), R=3, luz=.02); c.p(ORO, P(p2 + (p2 - p1) * .8, p2 + V(-(p2 - p1)[1], (p2 - p1)[0]) * .3, p2 - V(-(p2 - p1)[1], (p2 - p1)[0]) * .3), R=2); c.l(M_, [p1 + V(-(p2 - p1)[1], (p2 - p1)[0]) * .3, p1 - V(-(p2 - p1)[1], (p2 - p1)[0]) * .3], 1.2, 1, dentro=M_)
        c.p(M_, B(g(-11, -8), g(-13, 4), g(-8, 12), g(2, 14), g(11, 10), g(12, -2), g(8, -9)), R=8, tex=.08); c.p(ORO, P(g(-10, -13), g(10, -13), g(11, -7), g(-11, -7)), R=3); c.p(VIOL, E(*g(0, -10), 2.4 * z), R=2, luz=.1, brilla=True)
        o = g(0, 2); pa = m == 'mover' and (int(t * 8) + j * 2) % 8 == 0
        if ojos == 'cerrados' or pa: c.l(M_, [o + V(-7, 0) * z, o + V(0, 2.4) * z, o + V(7, 0) * z], 2, 0, dentro=M_); return
        a = 1.25 if ojos in ('furia', 'grande') or m == 'muerte' else 1; c.p(INK, B(o + V(-9, 0) * z, o + V(0, -6.6 * a) * z, o + V(9, 0) * z, o + V(0, 6.6 * a) * z), tono=0, linea=False); c.p(BLANCO, B(o + V(-7, 0) * z, o + V(0, -5 * a) * z, o + V(7, 0) * z, o + V(0, 5 * a) * z), R=5, linea=False, luz=.1)
        h = ho - o; h = h / max(1, np.hypot(*h)) * 1.6 if m != 'mover' else V(1.6 * cos(TAU * t + j), .8 * sin(TAU * t + j)); c.p(DISCO, E(*(o + h), 4.2 * z), R=3, linea=False, luz=.2, brilla=True, dentro=BLANCO); c.p(INK, E(*(o + h), .9, 3 * z), tono=0, linea=False, corte=.4); c.d(*(o + V(-3, -3.4)), (255, 255, 255), 2, 1)
    if m == 'muerte' and i >= 7:  # queda el agujero, se cierra y el aro cae apagado
        v = min(1, (i - 6) / 3); u_ = v * v; o = V(2, -34); p = V(0, lerp(-34, P0 - 13, u_) - 16 * sin(pi * min(1, v * 1.05))); ap = lerp(.9, .3, v)
        c.p(R, B((-50 * v, P0 + 1), (-26 * v, P0 - 9 * v), (4, P0 - 6 * v), (28 * v, P0 - 10 * v), (54 * v, P0 + 1), (8, P0 + 3)), R=6, tex=.16); halo(p, 1.02, ap, i < 9, .16 * (1 - v), 1)
        if i == 7: agujero(c, o, 26, w, -.22, 1.15); giro(c, VIOL, o, 92, 1.2, 3, 2.4, 2, 3)
        if i == 8: agujero(c, o, 11, w, -.3, 1.3); giro(c, VIOL, o, 60, .4, 3, 2.4, 1.8, 3)
        if i == 9: c.p(DISCO, destello(*o, 74, 9, 4, 0), tono=3, linea=False, brilla=True); c.p(DISCO, destello(*o, 40, 14, 8, .3), tono=4, linea=False, brilla=True); anillo_luz(c, o, 86, 5, VIOL, 3); anillo_luz(c, o, 64, 3, DISCO, 3)
        if i == 10: anillo_luz(c, o, 108, 2.4, VIOL, 2); c.p(DISCO, destello(*o, 16, 2.4, 4, 0), tono=4, linea=False, brilla=True)
        if i >= 9: llama(c, V(2, P0 - 12), 5, (0, 0, 30, 22, 12)[i - 7], w * 2, VIOL)
        for j in range(18): u = (i - 8.4) / 4 - .2 * az(j, 5); 0 < u < 1 and c.d(*(o + pol(20 + 88 * u ** .6 * (.5 + .6 * az(j)), TAU * j / 18) + V(0, 30 * u * u)), VIOL[2 + j % 3], 2, 2, True)
        return
    if tira: [giro(c, VIOL if j else DISCO, ho, (104, 86)[j] + 6 * suc, -TAU * w * 1.0 + j * .5, 3, 2.6, 2.2, 2 + (j == 0), 1, 14) for j in (0, 1)]
    suc < .9 and halo(ho if not suc else lerp(ho, V(0, 0), 0), hz * (1 + .02 * onda(t)) if not suc else 1 + suc * .35, 1., True, inc * 1.4 + (.3 * suc))
    if suc < .97:
        mano(man[0], -1, 0, z); mano(man[2], -1, 2, z)
        a, b = 6 * onda(w, .1), 6 * onda(w, .45)
        # cuello alto
        for l in (-1, 1): c.p(R, P(q(l * 10, -34), q(l * 36, -36), q(l * 56, -92), q(l * 34, -72), q(l * 26, -56)), R=5, luz=-.05 + .08 * l, tex=.1); c.l(ORO, [q(l * 37, -38), q(l * 55, -89), q(l * 34, -71), q(l * 26, -56)], 2.2, 2 + (l > 0))
        # túnica
        c.p(R, B(q(-22, -48), q(-48, -40), q(-58, -16), q(-47, 18), q(-58 + a * .5, 50), q(-76 + a, 84), q(-56 + a, 74), q(-44 + b, 95), q(-30 + a, 76), q(-14 + b, 98), q(2 + a, 80), q(18 + b, 98), q(32 + a, 76), q(47 + b, 95), q(58 + a, 74), q(79 + b, 84), q(61 + b * .5, 50), q(50, 18), q(62, -16), q(52, -40), q(26, -48)), R=20 * z + 1, tex=.14)
        for l in (-1, 1): e = a if l < 0 else b; [c.l(R, [q(l * u + 2, -26), q(l * (u - 5) + 2, 16), q(l * (u + 10) + 2 + e * .6, 66)], g_, to, dentro=R) for u, g_, to in ((46, 2.4, 1), (41, 1.6, 3), (34, 2.2, 1))]
        # el cielo adentro
        ab_ = 1 + .14 * (m == 'carga') + .3 * (m == 'ataque' and i in (1, 2)); f = lambda u, v: q(2 + (u - 2) * ab_, v); hueco = [(-9, -34), (-15, -8), (-20, 20), (-26 + a * .4, 50), (-36 + a * .6, 76), (-14 + b * .6, 90), (2 + a * .6, 78), (18 + b * .6, 90), (40 + a * .6, 76), (30 + b * .4, 50), (24, 20), (19, -8), (13, -34)]
        c.p(K, B(*[f(*e) for e in hueco], n=4), R=14 * z + 1, luz=-.16); [c.p(K, E(*f(u, v), g_ * z * 1.5, g_ * z, an), tono=to, linea=False, dentro=K) for u, v, g_, an, to in ((8, 10, 11, .5, 2), (-6, 44, 13, -.4, 2), (14, 60, 11, .3, 2), (10, 12, 6, .5, 3), (-6, 46, 7, -.4, 3))]
        if suc < .5:
            for j in range(26): v = -28 + 108 * az(j, 1); u = 2 + (az(j) - .5) * (22 + (v + 28) * .44); g_ = (int(w * 8) + j) % 5; c.d(*f(u, v), (255, 255, 255) if g_ < 2 else VIOL[2 + j % 2], 2 if j % 7 == 0 else 1, 2 if j % 7 == 0 else 1, True)
            o = f(8, 40); c.p(DISCO, E(*o, 7), R=6, tex=.2, dentro=K); c.l(VIOL, [o + V(-12, 4), o + V(-4, 5), o + V(5, 2), o + V(12, -4)], 2, 3, brilla=True, dentro=[K, DISCO]); c.l(VIOL, [f(-10, 4), f(-2, 12), f(8, 8), f(12, 18)], 1.1, 2, brilla=True, dentro=K); c.p(HIELO, E(*f(-12, 62), 3.6), R=3, dentro=K)
        for l in (-1, 1): e = hueco[:5] if l < 0 else hueco[:7:-1]; c.l(ORO, [f(*x) for x in e], 3, 2); c.l(ORO, [f(x[0] + l * -.6, x[1]) for x in e], 1.2, 4, dentro=ORO)
        # hombreras de media luna, broche y collar
        for l in (-1, 1): g = lambda u, v: q(l * (48 + u) + 2, -34 + v); c.p(R, B(g(-20, 6), g(-14, -12), g(4, -14), g(20, -2), g(24, 16), g(10, 8), g(-6, 10)), R=8, tex=.1, luz=.08); c.p(ORO, P(g(-22, 7), g(-6, 10), g(10, 8), g(25, 18), g(33, 6), g(27, 20), g(24, 27), g(9, 15), g(-8, 17), g(-22, 13)), R=4); c.p(VIOL, E(*g(2, -2), 4.4 * z + .4), R=4, luz=.1, brilla=True)
        c.p(ORO, P(q(-22, -40), q(2, -28), q(26, -40), q(22, -31), q(2, -18), q(-18, -31)), R=4, luz=.05); c.p(DISCO, E(*q(2, -25), 5 * z + .3), R=4, luz=.12, brilla=True)
        mano(man[1], 1, 1, z); mano(man[3], 1, 3, z)
    agujero(c, ho, r, w, -.22 + inc + (.5 * onda(w) * (m == 'golpe')), k, ojos)
    for j in range(9): u = (w + az(j)) % 1; not suc and c.d(*(q((az(j, 2) - .5) * 120, 78) + V(0, 24 * u)), R[2 + (u < .5)], 3 if u < .4 else 2, 3 if u < .4 else 2)
    if m == 'carga':
        for j in range(14): u = (t + az(j)) % 1; a = TAU * j / 14 + 1.6 * u; c.d(*(ho + pol(98 * (1 - u) + 20, a)), (VIOL if j % 2 else DISCO)[3], 3 if u < .5 else 2, 3 if u < .5 else 2, True)
    if m == 'ataque' and i in (1, 2):
        for l in (-1, 1):  # el espacio se raja a los costados
            o = V(l * 74 + 6, -14); h = (1, .72)[i - 1]; g = lambda x, v: o + rot((x * h, v * h), l * .3); L = [(0, -66), (6, -38), (2, -30), (11, -8), (6, 4), (9, 22), (3, 36), (1, 66), (-5, 40), (-2, 30), (-10, 10), (-5, -2), (-9, -20), (-3, -34)]; c.p(VIOL, P(*[g(x * 1.8, v * 1.08) for x, v in L]), tono=3, linea=False, brilla=True); c.p(VIOL, P(*[g(x * 1.3, v * 1.02) for x, v in L]), tono=4, linea=False, brilla=True); c.p(K, P(*[g(x * .8, v * .9) for x, v in L]), tono=0, linea=False); [c.d(*g((az(j) - .5) * 8, (az(j, 1) - .5) * 60), (255, 255, 255), 1, 1, True) for j in range(5)]
        anillo_luz(c, ho, (62, 92)[i - 1], (4, 2.4)[i - 1], VIOL, 3)
    if m == 'golpe' or (m == 'muerte' and i < 2):
        for j in range(9): b = -pi * (j + .5) / 9; p = q(4, -40) + pol(56 + 22 * i + 14 * az(j), b); c.p(VIOL if j % 2 else ORO, P(p + pol(6, b), p + pol(2.6, b + 1.7), p + pol(2.6, b - 1.7)), R=2, brilla=j % 2 == 1)


NEGRO = R5('08060e 221a2c 443850 786884 c4b4cc'); NEGRO_ = R5('06040a 18121f 302838 564a60 8a7c94'); CARMESI = R5('4a0410 b00c1c ff2e2a ff9a5a fff0c0'); HUESO_O = R5('2a1a20 6e5654 b8a088 e8d8b8 fffaee'); CAPA_R = R5('16040c 460a18 861626 c83434 f4705a'); HOJA = R5('120a10 3a2630 6e4e58 b08c92 f0d4d0')


def ala_rota(c, R, M, G, x, y, lado, a, f, g, w=0.):
    """Ala de hueso: brazo, garra y cuatro dedos con jirones de membrana que todavía arden."""
    H = V(x, y); q = lambda an, r: V(lado * cos(an), -sin(an)) * r * g; codo = H + q(.5 + .75 * a, 10 - 1.5 * f); mu = codo + q(.85 + .7 * a - .5 * f, 12.5 - 2 * f)
    pun = [mu + q(.6 + .95 * a - .5 * i * (1 - .45 * f) - .35 * f, r * (1 - .3 * f)) for i, r in enumerate((21, 22.5, 20.5, 17))]; med = [lerp(mu, p, .5) + V(0, -1.3 * g) for p in pun]; ra = H + V(lado * 2, 12) * g * .7
    for j, (p, r, k0, k1) in enumerate(((med[0], med[1], 1.8, 1.8), (med[1], med[2], 1.8, 1.8), (med[2], med[3], 1.8, 1.8), (med[3], ra, 1.8, 1))):  # jirones
        A, Z = lerp(mu, p, k0), lerp(mu, r, k1); h = lambda u, k: lerp(lerp(A, Z, u), mu, k); z = suave([A, h(.24, .17), h(.5, .25), h(.76, .17), Z], 4); n = len(z) // 2 + (j % 2) * 2 - 1; filo = [*z[:n], h(.46 + .1 * (j % 2), .62 - .1 * (j % 3)), *z[n + 1:]]  # borde curvo con un tajo
        c.p(M, P(mu, *filo), R=8, tex=.14, luz=-.1 + .1 * (j % 2)); c.l(M, [lerp(mu, h(.3, .2), .25), h(.28, .24)], 1.5, 1, dentro=M); c.l(M, [lerp(mu, h(.75, .2), .3), h(.74, .26)], 1.5, 3, dentro=M); c.l(G, filo, 2, 2, brilla=True, dentro=M); [c.d(*h(e, .12), G[3], 2, 2, True) for e in (.2, .8)]
    for p, d in zip(pun, med): c.p(R, T([mu, d], .72 * g, .5 * g), R=2.4, tex=.08); c.p(R, T([d, p], .5 * g, .16 * g), R=2); c.p(R, E(*d, .82 * g), R=3, luz=.1)
    c.p(R, T([H, codo], 1.7 * g, 1.3 * g), R=5, tex=.1); c.p(R, T([codo, mu], 1.35 * g, 1.0 * g), R=4, tex=.1); c.p(R, E(*codo, 1.9 * g), R=6, tex=.08, luz=.06); c.p(R, E(*mu, 1.6 * g), R=5, luz=.08); u = q(1.5, 1); u = u / max(1e-6, np.hypot(*u)); n = V(-u[1], u[0]); c.p(R, P(mu - n * g, mu + n * g, mu + u * g * 5.4 + V(lado * g * 1.4, 0)), R=3, luz=.05)
def cadena(c, pts, R=ACERO, r=3.4):
    """Eslabones a lo largo de una curva."""
    z = suave(pts, 6); L = 0; n = 0
    for a, b in zip(z, z[1:]):
        L += np.hypot(*(b - a))
        if L >= r * 1.5: L = 0; n += 1; d = math.atan2(*(b - a)[::-1]); c.p(R, [E(*b, r, r * (.72 if n % 2 else .34), d), ('-', E(*b, r * .5, r * (.3 if n % 2 else .08), d))], R=2, luz=.1)


@jefe(470, 440, filas=dict(FILAS_J, mover=(8, 8), muerte=(14, 9)))
def avatar_ruina(c, s, t, m):  # el jefe final: caballero demonio de armadura negra rajada, con fuego carmesí adentro, alas de hueso y un mandoble en llamas; al morir se arrodilla, revienta y queda la espada clavada
    N, N_, V_, HU, CA, OR = NEGRO, NEGRO_, CARMESI, HUESO_O, CAPA_R, ORO_V; P0 = 96; i = cuadro(t, m, dict(FILAS_J, muerte=(14, 9))); X = y = inc = 0; cab = V(0, 0); ic = 0; ab = .12; ojos = 'normal'; w = t; pie = [0, 0]; luz = 2; dos = False; M0 = V(-90, 14); esp = (V(88, 6), -1.12); a_, f_ = .42, .1; sello = 0; bola = 1
    if m == 'mover': k = onda(t); X = 3 * k; y = -4 * abs(k) + 2; inc = .035 * k; pie = [max(0, k) * 11, max(0, -k) * 11]; esp = (V(88 + 3 * onda(t, .1), 6 + 4 * onda(t, .2)), -1.12 + .06 * onda(t, .1)); M0 = V(-90 - 4 * k, 14 - 5 * onda(t, .3)); cab = V(1.2 * onda(t, -.1), 1.4 * abs(onda(t, -.06))); a_ = .42 + .14 * onda(t, .1); luz = 2 + (onda(t, .1) > .5)
    elif m == 'carga': k = onda(t); y = (-3, -5, -4, -2)[i]; X = (0, 1, -1, 0)[i]; esp = (V(34, -40 + 2 * k), pi / 2); dos = True; a_ = .86 + .05 * k; f_ = 0; cab = V(-1, 2); ab = .5 + .2 * k; ojos = 'furia'; luz = 3 + i % 2; sello = 1
    elif m == 'ataque': X, y, inc, esp, cab, ic, ab, luz, a_, f_ = ((-9, -6, -.17, (V(14, -96), -2.5), V(-5, 0), -.16, .5, 4, .95, .05), (12, 4, .16, (V(98, -30), -.12), V(8, 3), .1, 1.2, 4, .1, .25), (18, 13, .22, (V(90, 40), .24), V(10, 6), .14, 1, 4, -.15, .3), (7, 4, .08, (V(88, 22), -.5), V(4, 2), .05, .3, 3, .3, .15))[i]; ojos = 'furia'; w = .2 * i; M0 = (V(-70, -40), V(-88, -16), V(-84, -6), V(-88, 6))[i]
    elif m == 'golpe': X, y, inc, esp, M0, cab, ic, ab, luz, a_, f_ = ((-10, 0, -.16, (V(76, 18), -.7), V(-98, -20), V(-8, -4), -.32, .9, 1, .75, .4), (-4, 0, -.05, (V(84, 12), -1), V(-94, 0), V(-3, -1), -.1, .5, 2, .55, .25))[i]; ojos = 'cerrados'; w = .4 * i
    else: w = .13 * i; X, y, inc, esp, M0, cab, ic, ab, luz, a_, f_, dos = ((-12, 0, -.2, (V(74, 20), -.6), V(-100, -26), V(-9, -5), -.36, 1, 3, .8, .4, False), (6, 8, .1, (V(56, -8), 1.34), V(-86, -20), V(5, 3), .2, .8, 2, .3, .5, False), (2, 30, .16, (V(46, -14), pi / 2), V(0, 0), V(9, 9), .42, .3, 2, -.1, .6, True), (1, 34, .17, (V(46, -10), pi / 2), V(0, 0), V(9, 11), .46, .2, 3, -.25, .7, True), (0, 33, .1, (V(46, -10), pi / 2), V(0, 0), V(3, 2), -.1, .9, 4, .1, .5, True), (-1, 31, .04, (V(46, -10), pi / 2), V(0, 0), V(-1, -3), -.4, 1.2, 4, .5, .3, True), (0, 29, 0, (V(46, -10), pi / 2), V(0, 0), V(-2, -5), -.5, 1.3, 4, .8, .1, True))[min(i, 6)]; ojos = ('cerrados', 'grande', 'cerrados', 'cerrados', 'grande', 'furia', 'furia')[min(i, 6)]; bola = i < 1
    q = lambda u, v: V(X, y) + rot((u, v), inc); furia = luz > 3
    def espada(p, an, viva=1.):
        u = V(cos(an), sin(an)); n = V(-u[1], u[0]); g = lambda a, b: p + n * a + u * b; gi = an + pi / 2
        if viva: [llama(c, g(e * 8, b), 6, (20 + 12 * az(j) + 6 * (j == 5)) * viva, w * 2 + j * .23, V_, inc=(gi if cos(an) >= 0 or abs(cos(an)) < .2 else gi) * .72) for j, (e, b) in enumerate(((-1, 36), (1, 48), (-1, 62), (1, 78), (-1, 92), (0, 116), (1, 106)))]
        c.p(HOJA, P(g(-11, 16), g(-13, 34), g(-9, 52), g(-12, 58), g(-10, 90), g(-13, 96), g(-7, 122), g(0, 142), g(7, 122), g(13, 100), g(9, 92), g(11, 66), g(8, 56), g(13, 34), g(11, 16)), R=6, tex=.08); c.p(INK, P(g(-4, 18), g(-3, 112), g(0, 124), g(3, 112), g(4, 18)), tono=0, linea=False)
        c.p(V_, P(g(-2.6, 20), g(-2, 108), g(0, 119), g(2, 108), g(2.6, 20)), tono=(3 if viva > .6 else 2) if viva else 1, linea=False, brilla=viva > 0); [c.l(V_, [g(-7, b), g(0, b + 5), g(7, b)], 1.8, 4 if viva > .6 else 2, brilla=viva > 0, dentro=[HOJA, V_, INK]) for b in (34, 54, 74, 94)] if viva else None
        c.p(CUERO, T([g(0, -18), g(0, 12)], 4.4, 4.4), R=4); [c.l(CUERO, [g(-4, b), g(4, b + 4)], 1.8, 1, dentro=CUERO) for b in (-14, -7, 0)]; c.p(HU, E(*g(0, -22), 6.6), R=5); [c.p(INK, E(*g(e, -22), 1.6), tono=0, linea=False) for e in (-2.4, 2.4)]
        for l in (-1, 1): c.p(N, P(g(0, 8), g(l * 16, 9), g(l * 30, 2), g(l * 36, 16), g(l * 26, 14), g(l * 24, 22), g(l * 14, 17), g(l * 8, 24), g(0, 20)), R=5, luz=.12); c.l(OR, [g(l * 3, 12), g(l * 16, 13), g(l * 31, 7)], 1.8, 3, dentro=N)
        c.p(OR, E(*g(0, 14), 7), R=5); c.p(V_, E(*g(0, 14), 4.6), R=4, luz=.2, brilla=viva > 0); c.p(INK, E(*g(0, 14), 1.1, 3.4, gi), tono=0, linea=False, corte=.4)
    def cabeza(o, a, viva=1.):
        h = lambda u, v: V(*o) + rot((u * 1.04, v * 1.04), a); b = 8 * ab
        if viva: [llama(c, h(u, v), 8, (h_ + 7 * furia) * viva, w * 2 + j * .19, V_, inc=a + (u - 2) * .012 - .12) for j, (u, v, h_) in enumerate(((-17, -14, 26), (17, -16, 25), (-9, -22, 35), (10, -23, 34), (0, -25, 43)))]
        for l in (-1, 1):
            z = curva(h(l * 15 + 2, -14), h(l * 56 + 2, -12), h(l * 47 + 2, -62), 13); c.p(HU, T(z, 8.4, .8), R=7, tex=.08, luz=-.04 + .06 * l); [c.l(HU, [z[k] + V(0, -7 + k * .5), z[k] + V(l * 1.6, 7 - k * .5)], 1.7, 1, dentro=HU) for k in range(1, 10)]; c.l(V_, z[7:12], 1.4, 2, brilla=viva > 0, dentro=HU) if viva else None
            c.p(HU, T(curva(h(l * 18 + 2, 2), h(l * 36 + 2, 6), h(l * 39 + 2, -13)), 4.4, .7), R=4)
        c.p(N, B(h(-23, -8), h(-19, -24), h(-6, -31), h(9, -31), h(23, -24), h(27, -8), h(25, 10), h(15, 18), h(-11, 18), h(-22, 10)), R=13, tex=.1, luz=.04)
        c.p(N, P(h(-3, -31), h(2, -50), h(7, -31), h(5, -14), h(-1, -14)), R=4, luz=.12); c.l(OR, [h(-20, -16), h(-10, -20), h(2, -14), h(14, -20), h(24, -16)], 2.2, 3)
        c.p(N, B(h(-13, 18 + b), h(-10, 30 + b), h(-3, 37 + b), h(9, 37 + b), h(16, 29 + b), h(18, 18 + b), n=4), R=6, luz=-.08, tex=.1); c.p(INK, P(h(-12, 12), h(18, 12), h(16, 22 + b), h(-10, 22 + b)), tono=0, linea=False)
        if viva and ab > .1: c.p(V_, E(*h(3, 17 + b * .6), 10, 2 + b * .42), tono=2 + (ab > .4), linea=False, brilla=True)
        [c.p(DIENTE, P(h(u - 2.4, 23 + b), h(u + 2.4, 23 + b), h(u, 23 + b - L)), R=2) for u, L in ((-7, 10), (-1, 6), (6, 6), (12, 10))]
        c.p(HU, B(h(-16, -8), h(-9, -16), h(2, -13), h(13, -17), h(21, -8), h(20, 3), h(16, 9), h(14, 16), h(-8, 16), h(-11, 9), h(-16, 3)), R=10, tex=.1, luz=.04)
        for l, u in ((-1, -7), (1, 12)):
            c.p(INK, B(h(u - l * 7, 1), h(u - l * 6, -5), h(u + l * 3, -10), h(u + l * 9, -9), h(u + l * 7, 1), h(u + l, 5), n=4), tono=0, linea=False)
            if not viva: continue
            if ojos == 'cerrados': cerrado(c, h(u, -2.6), l, 4.8, False, a, V_, 3); continue
            k = 1.2 if ojos == 'furia' else .8 if ojos == 'grande' else 1; ojos == 'furia' and llama(c, h(u + l * 3, -5), 3.6, 15, w * 2 + u, V_, inc=a + l * .5); c.p(V_, B(h(u - l * 5 * k, .4), h(u - l * 3 * k, -3 * k), h(u + l * 6 * k, -7 * k), h(u + l * 5 * k, 0), h(u, 2.4 * k), n=4), tono=3, linea=False, brilla=True); c.p(V_, E(*h(u + 1, -2.4), 1.9 * k, 1.6 * k), tono=4, linea=False, brilla=True)
        c.p(INK, P(h(1, 2), h(4, 1), h(7, 8), h(3, 6), h(-1, 8)), tono=0, linea=False); [c.p(DIENTE, P(h(u - 2.6, 13.6), h(u + 2.6, 13.6), h(u + .3 * (u - 2) * .1, 14 + L)), R=2) for u, L in ((-7, 13), (-2, 7), (3, 6), (8, 7), (13, 13))]; c.l(HU, [h(-13, 7), h(-8, 8), h(-7, 13)], 1.5, 1, dentro=HU); c.l(HU, [h(18, 6), h(14, 7), h(13, 12)], 1.5, 1, dentro=HU); c.l(HU, [h(14, -16), h(11, -10), h(15, -5)], 1.6, 0, dentro=HU)
        c.p(OR, P(h(2, -22), h(7, -14), h(2, -5), h(-3, -14)), R=3); c.p(V_, P(h(2, -19), h(5, -14), h(2, -8), h(-1, -14)), R=3, luz=.2, brilla=viva > 0)
    def hombrera(o, a, l, Q, viva=1.):
        g = lambda u, v: V(*o) + rot((u * l, v), a)
        for u, v, x, h_ in ((-12, -14, -4, 25), (3, -18, 5, 38), (17, -10, 19, 32)): c.p(HU, T(curva(g(u, v + 6), g(u + x * .2 + 2, v - h_ * .55), g(u + x + 4, v - h_)), 5.4, .8), R=5, luz=.02, tex=.06)
        c.p(Q, P(g(-18, 18), g(-20, 32), g(-4, 37), g(16, 35), g(30, 25), g(28, 10)), R=7, luz=-.1, tex=.1); c.p(Q, B(g(-23, 14), g(-23, -8), g(-8, -21), g(14, -19), g(30, -3), g(33, 14), g(16, 22), g(-6, 22)), R=13, tex=.1, luz=.05); c.l(OR, [g(-22, 14), g(-6, 21), g(16, 21), g(32, 13)], 2.8, 2); c.l(OR, [g(-19, 31), g(-4, 36), g(16, 34), g(29, 25)], 2, 2)
        # cara de demonio en relieve
        c.p(Q, P(g(-9, -8), g(4, -4), g(17, -10), g(15, 6), g(5, 13), g(-7, 6)), R=4, luz=.14); [c.p(V_, P(g(4 + e * 10, -4), g(4 + e * 3, 0), g(4 + e * 8, 1)), tono=max(2, luz) if viva else 1, linea=False, brilla=viva > 0) for e in (-1, 1)]; c.l(INK, [g(-1, 7), g(4, 9), g(10, 6)], 1.8, 0)
        viva and c.l(V_, [g(-16, -4), g(-12, 3), g(-17, 9)], 1.8, max(1, luz - 1), brilla=luz > 1, dentro=Q)
    if m == 'muerte' and i >= 8:  # queda la espada clavada
        k = (i - 8) / 5; v = min(1, (i - 7) / 3); u_ = v * v; cae = lambda a, b, alto=34: V(lerp(a[0], b[0], v), lerp(a[1], b[1], u_) - alto * sin(pi * min(1, v * 1.05))); viva = max(0, 1 - k * .9); p = V(8, P0 - 122)
        hombrera(cae((-60, -40), (-62, P0 - 24)), -.4 - (1 - v) * 2, -1, N_, viva > .5); cadena(c, [(-92, P0 - 3), (-60, P0 + 1), (-30, P0 - 4), (-10, P0 + 1)])
        espada(p, pi / 2, viva * .9 if i > 8 else 1.)
        e = 5 * onda(w * 1.4); c.p(CA, B(p + V(-20, 11), p + V(22, 11), p + V(26 + e, 30), p + V(38 + e, 44), p + V(28 + e * 1.4, 50), p + V(32 + e * 1.6, 70), p + V(16 + e, 58), p + V(8 + e, 74), p + V(-2 + e, 52), p + V(-14 + e, 60), p + V(-16, 34)), R=7, tex=.14); [c.l(CA, [p + V(u, 14), p + V(u + 3 + e * .7, 46)], 2, 1, dentro=CA) for u in (-8, 6, 18)]
        c.p(CARBON, B((-92, P0 + 2), (-58, P0 - 5), (-24, P0 - 11), (8, P0 - 18), (38, P0 - 11), (70, P0 - 5), (98, P0 + 2), (0, P0 + 7)), R=9, tex=.24); [c.l(V_, [V(*z) for z in L], 2.2, 3 if viva > .6 else 2 if viva > .25 else 1, brilla=viva > .25, dentro=CARBON) for L in ([(8, P0 - 16), (-4, P0 - 8), (-22, P0 - 7), (-40, P0 - 1)], [(10, P0 - 16), (20, P0 - 7), (40, P0 - 6), (58, P0 - 1)], [(-4, P0 - 8), (-2, P0 + 1)])]
        hombrera(cae((62, -46), (86, P0 - 20)), .5 + (1 - v) * 2, 1, N, viva > .5); cabeza(cae((8, -70), (44, P0 - 33), 44) - V(0, 5 * (i == 11)), .34 - (1 - v) * 2.4, 0); [c.p(HU, T([z, z + d], 3.4, 2), R=3) for z, d in ((V(-34, P0 - 3), V(22, -5)), (V(-88, P0 - 8), V(17, 6)))]
        for j in range(5): viva > .15 and llama(c, V((-44, -20, 26, 66, -70)[j], P0 - (6, 11, 10, 5, 3)[j]), 5, (17 + 9 * az(j)) * viva, w * 2 + az(j), V_)
        if i == 8: c.p(V_, destello(0, -6, 66, 22, 12, .3), tono=3, linea=False, brilla=True); c.p(V_, destello(0, -6, 42, 20, 12, .3), tono=4, linea=False, brilla=True); anillo_luz(c, V(0, -6), 122, 9, V_, 3); anillo_luz(c, V(0, -6), 118, 4, V_, 4)
        if i == 9: anillo_luz(c, V(0, -6), 142, 3, V_, 2)
        for j in range(26): e = (i - 7.4) / 6 - .3 * az(j, 5); 0 < e < 1 and c.p(V_ if j % 3 else N, P(*[pol(30 + 110 * e ** .6 * (.5 + .6 * az(j)), -pi * (j + .5) / 26) + V(0, (70 if j % 3 == 0 else -26) * e * e) + pol((5 if j % 3 == 0 else 2.6) * (1 - .6 * e), z + 5 * e + j) for z in (0, 2, 4)]), R=2, brilla=j % 3 > 0)
        i < 12 and [nube(c, l * 62, P0 + 1, .1 + .22 * (i - 8), l, 15, sem=l) for l in (-1, 1)]
        return
    if m == 'muerte' and i == 7:  # estalla
        o = V(0, 4); c.p(V_, destello(*o, 146, 74, 16, .1), tono=1, linea=False, brilla=True); c.p(V_, destello(*o, 124, 70, 16, .1), tono=2, linea=False, brilla=True); c.p(V_, destello(*o, 98, 62, 16, .3), tono=3, linea=False, brilla=True); c.p(V_, E(*o, 60), tono=4, linea=False, brilla=True); espada(V(8, P0 - 122), pi / 2, 1); return
    if sello:  # sello de ocho puntas detrás de todo
        o = V(X, -14); G = V_; anillo_luz(c, o, 116, 3.4, G, 2); anillo_luz(c, o, 98, 2, G, 2)
        for j in range(2): z = [pol(98, TAU * (e / 4 + j / 8 + t / 8), o) for e in range(5)]; c.l(G, z, 2.2, 2, brilla=True)
        for j in range(16): a = TAU * (j + t * 2) / 16; b = pol(107, a, o); g = lambda x, v: b + rot((x, v), a + pi / 2); [c.l(G, [g(*e) for e in L], 1.7, 3, brilla=True) for L in (([(-3, 3), (0, -4), (3, 3)],), ([(-3, -3), (3, -3), (0, 4)],), ([(0, -4), (0, 4)], [(-3, 0), (3, 0)]), ([(-3, -3), (3, 3)], [(3, -3), (-3, 3)]))[j % 4]]
    for l in (-1, 1): ala_rota(c, HU, CA, V_, *q(l * 26, -44), l, a_ + inc * l * .6, f_, 4.3, w)
    # capa
    a, b = 7 * onda(w, .1), 7 * onda(w, .42); c.p(CA, B(q(-44, -60), q(-62, -28), q(-66 + a * .4, 14), q(-84 + a, 62 - y * .7), q(-68 + a, 60 - y * .7), q(-60 + b, 88 - y), q(-44 + a, 68 - y), q(-30 + b, 90 - y), q(-10 + a, 70 - y), q(10 + b, 90 - y), q(28 + a, 70 - y), q(46 + b, 90 - y), q(60 + a, 64 - y * .7), q(78 + b, 74 - y), q(66 + b * .4, 14), q(62, -28), q(44, -60)), R=20, tex=.15, luz=-.08)
    for u, v in ((-54, -66), (-40, -48), (-24, -28), (26, 32), (42, 52), (54, 66)): c.l(CA, [q(u * .9, -30), q(u, 10), q(v + (a if u < 0 else b) * .7, 58 - y * .7)], 2.6, 1, dentro=CA); c.l(CA, [q(u * .9 + 4, -26), q(u + 4, 10), q(v + 4 + (a if u < 0 else b) * .6, 50 - y * .7)], 1.6, 3, dentro=CA)
    p1, an = esp; p1 = V(X * .4, 0) + p1; ue = V(cos(an), sin(an))
    def brazo(l, p, Q):  # brazo con brazal de púas y guantelete
        sh = q(l * 58, -46); cd, p = ik(sh, p, 40, 38, -l if p[1] > -50 else l); c.p(Q, T([sh, cd], 12, 10.5), R=9, tex=.1); d = (p - cd) / max(1e-6, np.hypot(*(p - cd))); n = V(-d[1], d[0]); g = lambda e, v: cd + d * v + n * e; s_ = 1 if n[0] * l > 0 or (abs(n[0]) < .3 and n[1] < 0) else -1
        [c.p(HU, P(g(s_ * 9, v), g(s_ * 9, v + 9), g(s_ * 25, v - 5)), R=3) for v in (6, 18)]; c.p(Q, P(g(-13, 0), g(13, 0), g(11, 32), g(-11, 32)), R=9, tex=.1, luz=.04); [c.l(OR, [g(-12, v), g(12, v)], 2.4, 2) for v in (2, 31)]; c.l(V_, [g(-4, 8), g(3, 14), g(-3, 20), g(2, 27)], 2, max(1, luz - 1), brilla=luz > 1, dentro=Q); c.p(Q, E(*cd, 11), R=8, tex=.1, luz=.08); c.p(HU, P(cd + n * s_ * 4 - d * 6, cd + n * s_ * 4 + d * 5, cd + n * s_ * 21 - d * 8), R=3); return p, d
    def guante(p, d, l, Q, ab_=.8):  # mano abierta con garras
        n = V(-d[1], d[0]) * l; c.p(Q, E(*(p + d * 4), 9.4, 8.6), R=7, tex=.08)
        for u, L, e in ((-1.5, 15, -.5), (-.55, 19, -.16), (.45, 19, .16), (1.4, 16, .46)): z = p + d * 9 + n * u * 5; a = math.atan2(d[1], d[0]) + l * e * ab_; m_ = z + pol(L * .55, a); f = m_ + pol(L * .6, a + l * .4 * (1 - ab_) + .1 * l); c.p(Q, T([z, m_], 3.6, 3), R=3, luz=.05); c.p(HU, P(m_ + pol(3, a + 1.57), m_ + pol(3, a - 1.57), f), R=2)
    def puño(p, Q, an): g = lambda a, b: p + rot((a, b), an); c.p(Q, B(g(-10, -9), g(0, -12), g(10, -9), g(11, 5), g(3, 11), g(-7, 10), g(-11, 3)), R=8, tex=.08, luz=.06); [c.l(Q, [g(u, -10), g(u * 1.05, 4)], 1.6, 0, dentro=Q) for u in (-5, 0, 5)]; c.l(OR, [g(-9, 7), g(8, 8)], 2, 2, dentro=Q)
    if not dos: p0, d0 = brazo(-1, V(X * .4, 0) + M0, N_); guante(p0, d0, -1, N_, 1)
    if bola and not dos:
        o = p0 + d0 * 24 + V(-2, -12); r = 11 + 1.6 * onda(w, .2) + 4 * (m == 'ataque' and i < 2); [llama(c, o + V(u, 3), 7, h_ + r, w * 2 + u, V_) for u, h_ in ((-6, 9), (6, 8), (0, 17))]; c.p(V_, E(*o, r), R=8, luz=.1, brilla=True); c.p(V_, E(*(o + V(1, -1)), r * .5), tono=4, linea=False, brilla=True)
    # piernas
    for l, z in ((-1, pie[0]), (1, pie[1])):
        Q = N_ if l < 0 else N; p = V(l * 37 + 4 + X * .25, P0 - 10 - z); r = q(l * 21, 32); k, p_ = ik(r, p + V(-3, -6), 29, 29, -l); c.p(Q, T([r, k], 16, 13), R=11, tex=.1); c.l(V_, [lerp(r, k, .3) + V(-4, 0), lerp(r, k, .55) + V(3, 2), lerp(r, k, .8) + V(-2, 0)], 2, max(1, luz - 1), brilla=luz > 1, dentro=Q)
        d = (p_ - k) / max(1e-6, np.hypot(*(p_ - k))); n = V(-d[1], d[0]); g = lambda a, b: k + n * a + d * b; c.p(Q, P(g(-13, 2), g(12, 2), g(15, 16), g(11, 34), g(-11, 34), g(-14, 16)), R=8, tex=.1, luz=.04); c.l(OR, [g(0, 6), g(1, 32)], 2, 2, dentro=Q)
        c.p(Q, P(p + V(-15, -9), p + V(9, -11), p + V(19, -3), p + V(34, 3), p + V(41, 10), p + V(-15, 10), p + V(-20, 2)), R=7, tex=.08); [c.l(Q, [p + V(u, -8 + abs(u) * .2), p + V(u + 5, 9)], 1.8, 0, dentro=Q) for u in (4, 14, 24)]; c.l(OR, [p + V(-14, 5), p + V(36, 7)], 1.6, 1, dentro=Q); c.p(HU, P(p + V(-15, -4), p + V(-15, 5), p + V(-31, -5)), R=3)
        c.p(Q, P(k + V(-13, -5), k + V(0, -14), k + V(13, -6), k + V(11, 9), k + V(0, 14), k + V(-11, 9)), R=6, luz=.1); c.p(HU, P(k + V(-5, -3), k + V(7, -4), k + V(l * 5 + 4, -23)), R=3); c.p(V_, E(*(k + V(1, 3)), 3), R=3, luz=.1, brilla=luz > 1)
    # abdomen de placas, peto y pecho abierto
    for j, (v, h_) in enumerate(((26, 27), (16, 25), (6, 27))): c.p(N, P(q(-h_, v - 7), q(0, v - 3), q(h_ + 2, v - 7), q(h_, v + 6), q(1, v + 11), q(-h_ + 2, v + 6)), R=6, tex=.08)
    c.p(N, P(q(-52, -58), q(-22, -68), q(4, -66), q(30, -68), q(56, -58), q(53, -26), q(41, -4), q(24, 9), q(2, 14), q(-20, 9), q(-38, -4), q(-49, -26)), R=19, tex=.1, luz=.02)
    for l in (-1, 1):  # costillas de hueso que abrazan el peto
        for j, (v, h_) in enumerate(((-40, 46), (-26, 44), (-12, 37))): c.p(HU, T(suave([q(l * (h_ + 5) + 2, v - 8), q(l * h_ + 2, v + 3), q(l * h_ * .68 + 2, v + 8), q(l * (15 + 2 * j) + 2, v + 5)], 4), 4, 1.2), R=3.4, tex=.06, luz=-.04 * j)
    c.l(OR, [q(-50, -56), q(-20, -65), q(4, -58), q(30, -65), q(54, -56)], 3, 2); gr = [(3, -56), (13, -46), (8, -36), (18, -24), (12, -10), (8, 6), (2, 13), (-3, 0), (-10, -12), (-5, -26), (-12, -38), (-3, -46)]; o = q(3, -24); c.p(INK, P(*[q(*e) for e in gr]), tono=0)
    G = 1 if luz < 2 else 2; c.p(V_, P(*[o + (q(*e) - o) * .8 for e in gr]), tono=G, linea=False, brilla=True); c.p(V_, P(*[o + (q(*e) - o) * .54 for e in gr]), tono=min(4, G + 1), linea=False, brilla=True); luz > 2 and c.p(V_, P(*[o + (q(*e) - o) * .3 for e in gr]), tono=4, linea=False, brilla=True)
    for L in ([(-10, -38), (-20, -44), (-28, -40), (-36, -46)], [(16, -24), (26, -20), (30, -10)], [(-9, -12), (-18, -6), (-20, 4)], [(12, -46), (22, -50), (28, -58)], [(8, 8), (14, 18), (8, 28)], [(-2, 12), (-9, 20), (-6, 30)]): c.l(V_, [q(*e) for e in L], 2, max(1, luz - 1), brilla=luz > 1, dentro=N)
    # cinturón, calavera, paños y cadenas
    k = 5 * onda(w, .2); c.p(CA, B(q(-14, 34), q(16, 34), q(20 + k * .4, 56), q(16 + k, 78 - y * .5), q(8 + k, 66 - y * .4), q(1 + k, 84 - y * .6), q(-6 + k, 66 - y * .4), q(-15 + k, 76 - y * .5), q(-17 + k * .4, 54)), R=8, tex=.12, luz=.06); [c.l(CA, [q(u, 40), q(u + k * .5, 60)], 2, 1, dentro=CA) for u in (-7, 8)]
    for l in (-1, 1): c.p(N, P(q(l * 12 + 1, 30), q(l * 34 + 1, 24), q(l * 43 + 1, 44), q(l * 34 + 1, 62), q(l * 19 + 1, 50)), R=7, tex=.1, luz=.02 * l); c.l(OR, [q(l * 42 + 1, 44), q(l * 34 + 1, 60), q(l * 20 + 1, 50)], 2.2, 2); c.l(V_, [q(l * 24 + 1, 34), q(l * 29 + 1, 42), q(l * 25 + 1, 50)], 1.8, max(1, luz - 1), brilla=luz > 1, dentro=N)
    c.p(OR, P(q(-32, 24), q(1, 29), q(35, 24), q(36, 33), q(1, 39), q(-33, 33)), R=4, tex=.06); cadena(c, [q(-32, 32), q(-22, 46), q(-6, 50), q(10, 42)]); o = q(2, 33); c.p(HU, B(o + V(-11, -3), o + V(-8, -11), o + V(7, -11), o + V(11, -3), o + V(7, 5), o + V(5, 11), o + V(-5, 11), o + V(-7, 5), n=4), R=7, luz=.08); [c.p(V_, E(*(o + V(u, -2)), 2.4), tono=max(2, luz), brilla=True) for u in (-4.2, 4.2)]; c.p(INK, P(o + V(0, 2), o + V(2, 5), o + V(-2, 5)), tono=0, linea=False); [c.p(HU, T(curva(o + V(l * 9, -6), o + V(l * 19, -8), o + V(l * 18, -18)), 2.6, .6), R=2.4) for l in (-1, 1)]
    if m == 'muerte' and i > 2:
        o = q(3, -24); haces(c, o, V_, [a + .13 * i for a in (-2.7, -2.1, -1.5, -.9, -.3, .4, 2.6, 3.3)][:2 * (i - 2)], 12, (0, 0, 0, 70, 98, 122, 138)[i], 8); i > 4 and c.p(V_, destello(*o, 22 + 7 * (i - 4), 9 + 3 * (i - 4), 10, .2), tono=4, linea=False, brilla=True)
    if dos: p0, d0 = brazo(-1, p1 - ue * 12 + V(-2, 0), N_)
    hombrera(q(-60, -54), inc, -1, N_); cabeza(q(5, -92) + cab, inc * .5 + ic)
    p1, d1 = brazo(1, p1, N); espada(p1, an); dos and puño(p0, N_, an + pi / 2); puño(p1, N, an + pi / 2); hombrera(q(63, -54), inc, 1, N)
    if m == 'carga':
        for j in range(18): u = (t + az(j)) % 1; r = 4.4 * (1 - u); c.p(V_, E((az(j, 2) - .5) * 210 + 5 * onda(u, az(j)), P0 - 4 - 170 * u, max(.8, r * .7), max(.9, r)), tono=2 + (u > .4), linea=False, brilla=True)
        p = p1 + ue * 142; c.p(V_, destello(*p, 20 + 6 * onda(t), 5, 6, t), tono=4, linea=False, brilla=True)
    if m == 'ataque' and i == 1:
        o = V(20, -30)
        for r0, r1, a0, a1, to in ((168, 212, -2.0, .1, 1), (176, 210, -1.8, .06, 2), (186, 208, -1.5, .02, 3), (194, 206, -1.15, -.02, 4)): U = np.linspace(a0, a1, 16); c.p(V_, P(*[pol(r1, u, o) for u in U], *[pol(lerp(r1 - 4, r0, sin(pi * (e / 15) ** .8)), u, o) for e, u in reversed(list(enumerate(U)))]), tono=to, linea=to == 1, brilla=True)
    if m == 'ataque' and i == 2:
        for L in ([(150, P0), (168, P0 - 4), (186, P0 + 2), (206, P0 - 2)], [(150, P0), (134, P0 + 5), (112, P0 + 2), (96, P0 + 6)], [(150, P0), (160, P0 + 8), (178, P0 + 9)]): c.l(V_, L, 4.4, 2, brilla=True); c.l(V_, L, 2, 4, brilla=True)
        [llama(c, V(u, P0 + 2), 8, h_, w * 2 + u, V_) for u, h_ in ((112, 26), (134, 38), (160, 46), (184, 34), (202, 20))]
    if m == 'golpe' or (m == 'muerte' and i < 2):
        for j in range(9): b = -pi * (j + .5) / 9; p = q(4, -40) + pol(60 + 24 * i + 14 * az(j), b); c.p(N if j % 2 else V_, P(p + pol(6, b), p + pol(3, b + 1.7), p + pol(3, b - 1.7)), R=2, brilla=j % 2 == 0)
