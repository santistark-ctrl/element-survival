"""Jefes, primera tanda: Titán de Roca, Reina Murciélago y Ojo Ancestral."""
from jefes import *
from enemigos import destello
from enemigos_pradera import polvo, SOMB
from enemigos_tardios import rayito
from enemigos_cripta import prisma, facetas
from enemigos_extremos import TIERRA, hacia

PIEDRA = R5('1c2230 4c586a 8592a4 bcc8d0 f0f6f2'); PIEDRA_ = R5('141826 363f52 5f6c80 8d9aac c0cad4'); PASTO = R5('16300e 3c7a22 6cb432 a8dc58 e4ffa0')


def haces(c, o, R, angs, r0, r1, g=5, tono=4):
    """Rayos de luz que salen de un punto (cuando algo está por reventar)."""
    for j, a in enumerate(angs):
        l = r1 * (.7 + .5 * az(j, 3))
        for e, to in ((1, tono - 1), (.5, tono)): c.p(R, P(pol(r0, a, o), pol(l * .4, a - g * e / l, o), pol(l * (.8 + .2 * e), a, o), pol(l * .4, a + g * e / l, o)), tono=to, linea=False, brilla=True)
def nube(c, x, y, k, l=1, r=11, R=SOMB, n=5, sem=0):
    """Polvareda de una sola pieza que se abre hacia un costado. k = avance 0..1."""
    f = 1 - .75 * k; c.p(R, [E(x + l * (j * r * .72 + r * 1.3 * k), y - r * f * (.35 + .5 * az(j, sem)) - 7 * k * az(j, sem + 1), max(.6, r * f * (1 - .13 * j)), max(.5, r * f * (.86 - .12 * j))) for j in range(n)], R=r * .7, tex=.16)
def ojo_jefe(c, e, l, k, G, modo='normal', inc=0, pup=True):
    """Ojo rasgado grande. modo: normal, furia, grande, cerrados o cruz."""
    if modo in ('cerrados', 'cruz'): return cerrado(c, e, l, k * .95, modo == 'cruz', inc)
    f = modo == 'furia'; z = k * (1.18 if modo == 'grande' else 1); g = lambda u, v: V(*e) + rot((u * l * z, v * z), inc)
    c.p(INK, B(g(-1.15, .2), g(-.7, -.6), g(1.05, -1.25), g(1.15, 0), g(.45, .85), g(-.7, .8), n=4), tono=0, linea=False)
    c.p(G, B(g(-.8, .22), g(-.42, -.32), g(.76, -.85), g(.82, 0), g(.28, .56), g(-.5, .52), n=4), R=k * .7, linea=False, luz=.1 + .25 * f, brilla=True)
    if pup: p = g(.1 * l, -.05); c.p(INK, E(*p, max(.7, k * (.09 if modo != 'normal' else .15)), k * (.3 if modo == 'grande' else .5)), tono=0, linea=False, corte=.4); c.d(p[0] - k * .34, p[1] - k * .34, (255, 255, 255), 2, 1)
def ala3(c, R, M, x, y, lado, a, f, g, garra=HUESO, joya=None, vena=1):
    """Ala grande: brazo, garra, cinco dedos, paños con su luz, venas y borde rasgado. a: 1 arriba .. -1 abajo, f: 0 abierta .. 1 plegada."""
    H = V(x, y); q = lambda an, r: V(lado * cos(an), -sin(an)) * r * g
    codo = H + q(.5 + .75 * a, 9 - 1.5 * f); mu = codo + q(.75 + .72 * a - .5 * f, 11 - 2 * f)
    pun = [mu + q(.5 + .95 * a - .52 * i * (1 - .45 * f) - .35 * f, r * (1 - .3 * f)) for i, r in enumerate((20, 22, 21, 18.6, 15))]; ra = H + V(lado * 1.2, 11) * g * .8
    def borde(p, r, j):  # festón entre dos dedos, con una rasgadura
        m = (p + r) / 2; h = lambda u, k: lerp(lerp(p, r, u), mu, k); return [h(.18, .08), h(.36, .15), h(.45, .08 + .06 * (j % 2)), h(.54, .17), h(.8, .09)]
    filo = []
    for j, (p, r) in enumerate(zip(pun, pun[1:] + [ra])): filo.append([p] + borde(p, r, j))
    c.p(M, P(H + V(0, -2 * g * .5), codo, mu, *[z for l in filo for z in l], ra), R=9 * g * .5, luz=-.06 - .1 * f, tex=.12)
    for j, l in enumerate(filo):
        r = (pun + [ra])[j + 1]; c.p(M, P(mu, *l, r), R=7 * g * .5, luz=(-.16, .02)[j % 2] - .08 * f, tex=.1, linea=False, dentro=M); c.l(M, [lerp(mu, l[2], .25), lerp(mu, l[2], .6), l[2]], 1.6, 1, dentro=M)
        if vena: m = lerp(mu, (l[0] + r) / 2, .42); [c.l(M, [m, lerp(m, e, .55) + V(0, 1.5), lerp(m, e, .9)], 1.2, 3, dentro=M) for e in (l[1], l[4])]
    for k in pun: c.p(R, T([mu, lerp(mu, k, .5) + V(0, -1.4 * g * .4), k], .62 * g, .3 * g), R=1.6, linea=False, luz=.02)
    c.p(R, T([H, codo, mu], 1.5 * g, .95 * g), R=1.4 * g, luz=.06, tex=.1); u = q(1.5, 1); u = u / max(1e-6, np.hypot(*u)); n = V(-u[1], u[0]); c.p(garra, P(mu - n * g * .8, mu + n * g * .8, mu + u * g * 4.4 + V(lado * g * .8, 0)), R=2)
    if joya: c.p(ORO, T([lerp(codo, mu, .42), lerp(codo, mu, .6)], 1.7 * g, 1.5 * g), R=3); c.p(joya, E(*lerp(codo, mu, .51), .8 * g), R=2, luz=.2, brilla=True)
    return pun, filo
def anillo_luz(c, o, r, g, R, tono=3, ap=1.):
    if g > .3: c.p(R, [E(*o, r, r * ap), ('-', E(*o, max(.1, r - g), max(.1, (r - g) * ap)))], tono=tono, linea=False, brilla=True)


@jefe(300, 270, filas=dict(FILAS_J, mover=(8, 7)))
def titan_roca(c, s, t, m):  # una colina que camina: pinos y una torre en ruinas en la espalda, cara de tótem y cristales de ámbar; al morir vuelve a ser colina
    R, D, M, N = PIEDRA, PIEDRA_, PASTO, AMBAR; H = R5('2c1a10 5a3a22 8a5c36 bc8a54 e8c08a'); L_ = R5('38262c 7a5a52 b48e74 dcbc98 f6e4c8'); P0 = 76
    i = cuadro(t, m, FILAS_J); X = y = inc = 0; luz = 2; f0, f1 = V(-66, 40), V(68, 41); pie = [0, 0]; ojos = 'normal'; an = 0; cab = V(0, 0); ab = 0; fl = 0; caida = 0; tie = 0
    if m == 'mover':
        k = onda(t); X = 3.4 * k; y = -4 * abs(k) + 2; inc = .045 * k; pie = [max(0, k) * 10, max(0, -k) * 10]; f0 = V(-66 + 9 * k, 40 - 6 * max(0, -k)); f1 = V(68 + 9 * k, 41 - 6 * max(0, k)); an = onda(t, -.15); cab = V(1.6 * onda(t, -.1), abs(onda(t, -.06)) * 1.6); luz = 2 + (k > .5)
    elif m == 'carga': k = onda(t); X = (-2, -1, -3, -1)[i]; y = (-3, -4, -3, -5)[i]; inc = -.1; f0 = V(-46 + k, -92 + (0, 2, -1, 1)[i]); f1 = V(36 - k, -98 + (1, -1, 2, 0)[i]); cab = V(-3, -3); ab = .7 + .2 * k; luz = 3 + i % 2; ojos = 'furia'; fl = 1 + t; an = .6 * k
    elif m == 'ataque': X, y, inc, f0, f1, cab, ab, luz, tie = ((-5, -5, -.16, V(-54, -94), V(30, -102), V(-4, -4), .8, 4, 0), (10, 2, .14, V(26, -34), V(84, -26), V(7, 2), 1, 4, 0), (18, 13, .26, V(34, 58), V(94, 58), V(10, 7), .5, 4, 1), (9, 5, .1, V(-30, 46), V(82, 48), V(5, 2), .15, 2, .4))[i]; ojos = 'furia'; an = (-1, .8, 1.3, -.5)[i]
    elif m == 'golpe': X, y, inc, f0, f1, cab, luz, ab = ((-8, 1, -.13, V(-78, 22), V(54, 16), V(-7, -5), 1, .6), (-3, 0, -.05, V(-70, 34), V(64, 32), V(-2, -1), 2, .2))[i]; ojos = 'cerrados'; an = (-1.4, .9)[i]
    else:
        caida = max(0, (i - 2.4) / 6); X, y, inc, f0, f1, cab, ab, an = ((-7, 0, -.12, V(-78, 18), V(60, 12), V(-6, -4), .8, -1.2), (3, -2, .05, V(-72, 26), V(74, 22), V(3, 1), 1, .8), (0, -3, 0, V(-76, 10), V(76, 6), V(0, -3), 1, 0))[min(i, 2)]; luz = (3, 4, 4, 1)[min(i, 3)]; ojos = ('grande', 'cruz', 'cruz', 'apagados')[min(i, 3)]
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    def en(p, fin, a=0., j=0):  # al morir cada bloque cae y rueda hasta su lugar en la pila
        if not caida: return V(*p), a
        w = caida * 1.75 - .03 * j; u = max(0, min(1, w)); f = V(*fin); r = V(lerp(p[0], f[0], u), lerp(p[1], f[1], u * u)); return r - V(0, 7 * sin(pi * max(0, min(1, (w - 1) * 2.4)))), a + (.8 if f[0] > 0 else -.8) * u * (0 if j == 9 else .3 if j == 2 else 1)
    def bloque(p, rx, ry, Q, k, fin, a=0., j=0, **o): r, a = en(p, fin, a, j); piedra(c, r[0], r[1], rx, ry, Q, k, a, **o); return r, a
    def grupo(o, dirs, b=0.):  # racimo de cristales
        for d, w, l in dirs: u = rot((0, -1), d + b); prisma(c, N, V(*o) - u * 3, V(*o) + u * l, w, brilla=luz > 1, b_=-.1 + .1 * luz)
    def brazo(l, f, Q):
        hb = q(l * 54, -26); f = V(X * .3, 0) + f; cd = lerp(hb, f, .5) + V(l * (11 if f[1] > 0 else 15), -2 if f[1] > 0 else 8)
        bloque(lerp(hb, cd, .55), 15, 14, Q, 30 + l, (l * 52, P0 - 9), .3, 3); r, a = bloque(cd, 17, 16, Q, 4 + l, (l * 70, P0 - 9), .2 * l, 4)
        if not caida: c.p(M, B(r + V(-13, -6), r + V(-6, -14), r + V(5, -15), r + V(13, -8), r + V(7, -7), r + V(4, -2), r + V(-1, -8), r + V(-7, -4)), R=4, tex=.25, dentro=Q)
        mu = lerp(cd, f, .62); not caida and bloque(mu, 18, 15, Q, 34 + l, (0, 0), 0, 0, grieta=False); r, a = bloque(f, 24, 21, Q, 7 + l, (l * 94, P0 - 13), 0, 6); arr = 1 if f[1] > -20 else -1
        for u in (-11, -1, 9): c.l(Q, [r + rot((u, 4 * arr), a), r + rot((u * 1.15, 18 * arr), a)], 2.2, 0, dentro=Q); c.l(Q, [r + rot((u + 2.4, 5 * arr), a), r + rot((u * 1.15 + 2.4, 14 * arr), a)], 1.2, 3, dentro=Q)
        r, a = bloque(hb, 24, 22, Q, 2 + l, (l * 56, P0 - 17), .1 * l, 2)
        c.p(M, B(r + rot((-22, -5), a), r + rot((-13, -20), a), r + rot((3, -23), a), r + rot((18, -15), a), r + rot((21, -4), a), r + rot((13, -8), a), r + rot((8, 0), a), r + rot((2, -9), a), r + rot((-6, -2), a), r + rot((-12, -9), a)), R=5, tex=.28, dentro=Q)
        grupo(r + rot((l * 2, -15), a), ((-.5, 4.6, 19), (.5, 4.6, 21), (.02, 6, 30)), a + l * .22)
    if caida < .3 and m != 'x':
        # torre en ruinas y pinos en la espalda
        a = inc * 1.15 + .05 * an + caida * -1.6; o = q(-3, -53) + V(-30 * caida, caida * 60); g = lambda u, v: o + rot((u * 1.4, v * 1.4), a)
        c.p(L_, P(g(-10, 4), g(-9, -26), g(-10, -34), g(-6, -34), g(-6, -30), g(-2, -30), g(-2, -35), g(3, -34), g(3, -30), g(5, -26), g(10, -22), g(10, 4)), R=6, tex=.1)
        for u, v in ((-7, -21), (1, -24), (6, -14), (-4, -11), (4, -5), (-8, -3)): c.l(L_, [g(u, v), g(u + 4, v)], 1.4, 1, dentro=L_)
        c.p(INK, P(g(-3, -12), g(-3, -17), g(0, -20), g(3, -17), g(3, -12)), tono=0, linea=False); c.p(N, P(g(-2, -13), g(-2, -17), g(0, -18.6), g(2, -17), g(2, -13)), tono=3, linea=False, brilla=True); c.p(M, B(g(-11, 4), g(-12, -9), g(-8, -6), g(-7, 0), g(-3, 4)), R=3, tex=.3)
        c.l(H, [g(-8, -33), g(-8, -46)], 1.8, 2); c.p(ROJO, P(g(-8, -46), g(-17 - an, -44 + an), g(-15 - 2 * an, -41 + an * 2), g(-19 - an * 2, -38 + an), g(-8, -37)), R=3)
    def pino(u, v, h, j):
        a = inc * .8 + .1 * an; o, a = en(q(u, v), ((-38, 26, 45, -60)[j], P0 - (41, 47, 34, 27)[j]), a, 9); a = a if not caida else a * (1 - min(1, caida * 1.2)); g = lambda x, z: o + rot((x * h, z * h), a)
        c.p(H, T([g(0, .06), g(0, -.4)], h * .08, h * .06), R=2)
        for z, w in ((-.16, .34), (-.42, .28), (-.68, .2)): c.p(M, P(g(-w, z), g(-w * .4, z - .2), g(0, z - .42), g(w * .4, z - .2), g(w, z), g(w * .4, z + .07), g(0, z + .02), g(-w * .5, z + .07)), R=4, tex=.22, luz=-.04)
    if not caida: pino(-42, -40, 32, 0); pino(-28, -51, 42, 1); pino(21, -54, 27, 2)
    if not caida: brazo(-1, f0, D)
    # piernas
    for l, z in ((-1, pie[0]), (1, pie[1])):
        p = V(l * 27 + 2 + X * .3, P0 - 12 - z); Q = D if l < 0 else R; bloque(lerp(q(l * 23, 36), p, .42), 18, 16, Q, 11 + l, (l * 18, P0 - 9), 0, 0); bloque(p + V(3, 0), 25, 12.6, Q, 14 + l, (l * 48, P0 - 8), 0, 1, grieta=False)
        if not caida: [c.l(Q, [p + V(u, 5), p + V(u + 1, 12)], 2, 0, dentro=Q) for u in (8, 16, 24)]
    if not caida:
        c.p(R, P(q(-56, -18), q(-46, -42), q(-22, -54), q(8, -56), q(36, -46), q(54, -24), q(51, 8), q(39, 32), q(14, 44), q(-20, 44), q(-43, 29), q(-55, 5)), R=22, tex=.2)
        c.p(R, P(q(-50, -20), q(-41, -39), q(-20, -50), q(4, -50), q(-6, -34), q(-26, -26)), tono=3, linea=False, dentro=R); c.p(R, P(q(-46, 14), q(-24, 22), q(2, 40), q(12, 43), q(-20, 43), q(-42, 28)), tono=1, linea=False, dentro=R)
        for L in ([(-55, -2), (-40, 4), (-30, 0), (-18, 6)], [(-48, 18), (-30, 22), (-20, 32)], [(52, -8), (42, -2), (36, 8), (40, 18)], [(-34, -40), (-28, -28), (-36, -16)], [(30, 38), (26, 26), (34, 18)]): c.l(R, [q(*p) for p in L], 2.4, 0, dentro=R); c.l(R, [q(p[0], p[1] + 2.2) for p in L[:-1]], 1.4, 3, dentro=R)
        # pasto que chorrea por el lomo
        c.p(M, B(q(-58, -16), q(-49, -42), q(-24, -57), q(8, -59), q(38, -49), q(55, -26), q(47, -30), q(42, -22), q(34, -34), q(24, -30), q(12, -40), q(2, -30), q(-6, -42), q(-16, -32), q(-24, -40), q(-32, -22), q(-38, -32), q(-46, -18), q(-50, -24)), R=7, tex=.3)
        for u, v in ((-44, -36), (-29, -48), (-14, -51), (30, -44)): c.d(*q(u, v), (255, 236, 150), 2, 2); c.d(*q(u + 5, v + 3), (255, 170, 200), 2, 2)
        # grieta del pecho con el corazón de ámbar
        gr = [(2, -16), (12, -8), (9, 3), (20, 12), (13, 20), (18, 34), (4, 40), (6, 26), (-6, 18), (0, 7), (-9, -4)]; c.p(INK, P(*[q(*p) for p in gr]), tono=0); o = q(6, 12); c.p(N, P(*[o + (q(*p) - o) * .74 for p in gr]), R=6, luz=-.5 + .3 * luz, brilla=luz > 1)
        grupo(q(5, 16), ((-.95, 4, 15), (1.05, 4.4, 17), (-.35, 5, 19), (.5, 5.4, 20)), inc)
        for L in ([(-6, 4), (-16, 8), (-20, 18), (-30, 20)], [(18, 10), (28, 6), (34, -6)], [(6, 38), (-6, 41)], [(14, 28), (26, 30)]): c.l(N, [q(*p) for p in L], 2, max(1, luz - 1), brilla=luz > 2, dentro=R)
    else:
        for l, rx, ry, fin in ((-1, 32, 27, (-26, P0 - 22)), (1, 31, 26, (26, P0 - 20))): r, a = bloque(q(l * 22, -2), rx, ry, R, 20 + l, fin, 0, 0); c.p(M, B(r + V(-28, -8), r + V(-18, -23), r + V(2, -28), r + V(20, -21), r + V(29, -6), r + V(16, -10), r + V(10, -2), r + V(1, -13), r + V(-8, -4), r + V(-16, -12)), R=6, tex=.3, dentro=R)
        [pino(u, v, h, j) for j, (u, v, h) in enumerate(((-42, -40, 34), (-28, -51, 42), (21, -54, 28), (-50, -30, 24)))]; brazo(-1, f0, D)
    if not caida: brazo(1, f1, R)
    else:
        brazo(1, f1, R); k = max(0, min(1, (caida - .55) * 3))
        if k: h = 52 * k; c.p(R, B((-90, P0 + 1), (-74, P0 - h * .42), (-44, P0 - h * .8), (-6, P0 - h), (34, P0 - h * .86), (68, P0 - h * .5), (90, P0 + 1)), R=20, tex=.2); c.p(M, B((-84, P0 - h * .16), (-72, P0 - h * .48), (-44, P0 - h * .88), (-6, P0 - h * 1.08), (36, P0 - h * .93), (70, P0 - h * .55), (85, P0 - h * .14), (72, P0 - h * .28), (62, P0 - h * .12), (48, P0 - h * .5), (34, P0 - h * .34), (22, P0 - h * .6), (-22, P0 - h * .62), (-36, P0 - h * .38), (-50, P0 - h * .52), (-62, P0 - h * .14), (-72, P0 - h * .3)), R=7, tex=.3); [pino(u, v, h_, j) for j, (u, v, h_) in enumerate(((-42, -40, 34), (-28, -51, 42), (21, -54, 28), (-50, -30, 24)))]
    # cabeza de tótem
    r, a = en(q(22, -31) + cab, (0, P0 - 24), inc * .6, 9); a = a if not caida else inc * .6 - .12 * min(1, caida); g = lambda u, v: r + rot((u, v), a); b = 9 * ab
    for u, l in ((-13, 15), (-6, 22), (1, 26), (8, 23), (15, 15)): z = [g(u, 22 + b), g(u + 2 * an, 22 + b + l * .5), g(u + 4.4 * an, 22 + b + l)]; c.p(M, T([V(p[0], min(p[1], P0 - 1)) for p in suave(z, 3)], 3.4, .8), R=3, tex=.3, luz=-.05 + .1 * (u % 2))
    c.p(D, P(g(-17, 12 + b * .7), g(-4, 15 + b), g(12, 15 + b), g(22, 11 + b * .7), g(22, 20 + b), g(13, 27 + b), g(-6, 28 + b), g(-16, 21 + b)), R=7, tex=.14); c.p(INK, P(g(-14, 8), g(21, 8), g(20, 15 + b), g(-13, 16 + b)), tono=0, linea=False)
    if ab > .3: c.p(N, E(*g(4, 13 + b * .5), 9, b * .5), tono=2, linea=False, brilla=True, dentro=INK)
    for u in (-9, 0, 9, 17): c.p(R, P(g(u - 3.6, 15 + b), g(u + 3.6, 15 + b), g(u + 3, 9.6 + b), g(u - 3, 9.6 + b)), tono=3)
    c.p(R, P(g(-23, -8), g(-17, -22), g(2, -27), g(20, -21), g(27, -6), g(25, 9), g(18, 13), g(-10, 14), g(-20, 9)), R=12, tex=.15); c.p(R, P(g(-18, -10), g(-14, -20), g(2, -25), g(17, -20), g(6, -12)), tono=3, linea=False, dentro=R)
    for u, l in ((-6, -1), (17, 1)):
        c.p(INK, P(g(u - 8, -7), g(u + 7, -7), g(u + 6, 3), g(u - 6, 4)), tono=0, linea=False, dentro=R)
        if ojos == 'apagados': c.l(D, [g(u - 5, -1), g(u + 5, -1)], 2, 2); continue
        if ojos in ('cerrados', 'cruz'): cerrado(c, g(u, -2), l, 5.4, ojos == 'cruz', a, N, 3); continue
        k = 1.25 if ojos == 'grande' else 1; c.p(N, P(g(u - 5 * k, -4.4 * k - l), g(u + 5 * k, -4.4 * k + l), g(u + 4 * k, 1.4 * k), g(u - 4 * k, 2 * k)), tono=3 + (ojos == 'furia'), linea=False, brilla=True); ojos != 'furia' and c.p(N, E(*g(u + 1, -1.4), 1.8, 2), tono=4, linea=False, brilla=True)
    c.p(R, P(g(2, -9), g(11, -9), g(15, 4), g(11, 8), g(2, 8), g(-1, 4)), R=5, tex=.08, luz=.05); c.l(R, [g(1, 7.4), g(12, 7.4)], 1.6, 0, dentro=R)  # nariz
    e = 2.4 if ojos == 'furia' else -2 if ojos == 'grande' else 0; c.p(R, P(g(-24, -13), g(-10, -13 + e), g(4, -8 + e), g(5, -4 + e), g(-8, -6 + e), g(-23, -7)), R=3.4, luz=.12, tex=.1); c.p(R, P(g(7, -8 + e), g(18, -12 + e), g(29, -11), g(28, -5), g(17, -6 + e), g(8, -3 + e)), R=3.4, luz=.12, tex=.1)
    c.p(M, B(g(-24, -10), g(-19, -23), g(0, -30), g(21, -24), g(28, -9), g(20, -16), g(14, -11), g(6, -20), g(-2, -14), g(-9, -21), g(-15, -12)), R=5, tex=.3); c.l(N, [g(-19, 0), g(-13, 6), g(-16, 11)], 1.8, max(1, luz - 1), brilla=luz > 2, dentro=R)
    # efectos
    if fl:
        for j in range(9): a = TAU * (j / 9 + .04 * t) + .3; rr = 88 + 14 * az(j); p = V(cos(a) * rr, 6 + sin(a) * rr * .74 - 5 * onda(t, j * .3)); piedra(c, *p, 4.5 + 4 * az(j, 2), 4 + 3.4 * az(j, 3), D if j % 2 else R, j, t * 2 + j, n=6, grieta=False); c.d(*(p + V(-1, 8)), N[3], 2, 2, True); c.d(*(p + V(1, 12)), N[2], 1, 1, True)
        for j in range(10): u = (t + az(j)) % 1; c.d((az(j, 2) - .5) * 170, P0 - 4 - 46 * u, N[2 + (u < .5)], 2, 2, True)
    if m == 'ataque' and i == 1: c.p(N, B((24, -118), (70, -104), (108, -62), (112, -14), (98, 10), (100, -26), (82, -66), (52, -96)), tono=3, linea=False, brilla=True); c.p(N, B((44, -110), (84, -88), (108, -44), (106, -8), (98, -40), (76, -78)), tono=4, linea=False, brilla=True)
    if tie:
        o = V(76, P0)
        if tie == 1:
            for a, l in ((-.02, 58), (.34, 44), (-.36, 50), (pi - .1, 62), (pi + .35, 44)): z = [o + V(cos(a), sin(a) * .34) * l * u + V(0, 3.4 * (az(j, 4) - .5) * (0 < u < 1)) for j, u in enumerate((0, .3, .55, .8, 1))]; c.l(N, z, 4, 2, brilla=True); c.l(N, z[:4], 1.8, 4, brilla=True)
            for u, w, h, a in ((-44, 6, 30, -.6), (-22, 8, 44, -.26), (4, 9, 52, .06), (30, 8, 40, .34), (50, 6, 26, .66)): prisma(c, N, o + V(u * .8, 3), o + V(u * .8, 0) + rot((0, -h), a), w, brilla=True)
        for l in (-1, 1): nube(c, 76 + l * 30, P0 + 1, .1 + .8 * (1 - tie), l, 13, sem=l)
        for j in range(8): a = pi + pi * (j + .5) / 8; piedra(c, *(o + pol(48 + 22 * (1 - tie) + 14 * az(j), a) * V(1.2, .9)), 3 + 3 * az(j, 5), 3 + 2 * az(j, 6), R, j, j, n=6, grieta=False)
    if m == 'golpe':
        for j in range(8): a = -pi * (.05 + .9 * (j + .5) / 8); p = q(16, -8) + pol(44 + 26 * i + 14 * az(j), a); piedra(c, *p, 3 + 3.4 * az(j, 2), 3 + 2.4 * az(j, 3), R if j % 3 else N, j, j, n=6, grieta=False)
    if m == 'muerte':
        if i in (1, 2): haces(c, q(6, 10), N, [a + .2 * i for a in ((-2.5, -1.9, -1.2, -.5, .3, 2.8) if i == 1 else (-2.9, -2.4, -1.95, -1.4, -.9, -.4, .1, .5, 2.7, 3.1))], 8, 70 + 30 * i, 7 + 3 * i)
        if i == 2: c.p(N, destello(*q(6, 10), 34, 12, 9, .3), tono=4, linea=False, brilla=True)
        if i >= 6: k = (i - 6) / 5; [nube(c, l * 66, P0, k, l, 17, sem=l) for l in (-1, 1)]; k < .5 and [nube(c, l * 10, P0 - 4, k + .2, l, 13, sem=3 + l) for l in (-1, 1)]
        if i > 9: [c.d(*p, k_, 2, 2) for p, k_ in ((V(-52, P0 - 38), (255, 170, 200)), (V(-20, P0 - 50), (255, 236, 150)), (V(36, P0 - 47), (255, 236, 150)), (V(62, P0 - 30), (255, 170, 200)), (V(-30, P0 - 44), (255, 255, 255)))]


@jefe(400, 290, filas=dict(FILAS_J, mover=(8, 11), ataque=(4, 10)))
def reina_murcielago(c, s, t, m):  # vampira con corsé, gorguera y vestido de membrana; se envuelve en las alas y sale en picada o chillando
    R = R5('1c0a26 47194c 84356a c46a86 ffc4ae'); M = R5('2a0420 6c0c36 b61e44 ee5a4c ffb084'); F = R5('3a1a3a 9a6a86 e0b4b4 fae4d6 fffaf0'); K = R5('120a1e 2c1a3c 50306a 8058a0 c0a0dc'); G = R5('5a0a2a d0104a ff4a6a ffa8a0 fff4e4'); O_ = R5('2a0618 64102c a82848 e06a70 ffb0a0'); P0 = 72
    i = cuadro(t, m, FILAS_J); X = y = inc = 0; a, f, ab = .3, .1, .3; capa = grito = 0; ojos = 'normal'; co = None; w = t
    if m == 'mover': a = cos(TAU * t); k = sin(TAU * t); f = 0 if k > 0 else .5 * abs(k); y = 7 * k; inc = .06; ab = .3 + .1 * onda(t)
    elif m == 'carga': capa = 1; y = -4 + 2 * onda(t); X = (-1, 1, -1, 1)[i]; ojos = 'furia'; ab = .5
    elif m == 'ataque': X, y, inc, a, f, ab, grito = ((-6, -12, -.22, 1.08, .05, .7, 0), (20, 4, .98, .16, .82, 1.2, 0), (6, -2, .14, .72, 0, 1.75, 1), (2, 2, .04, .1, .2, .6, .5))[i]; ojos = 'furia'; w = .25 * i
    elif m == 'golpe': X, y, inc, a, f, ab = ((-10, -4, -.34, .78, .7, 1.1), (-4, 0, -.14, -.2, .5, .6))[i]; ojos = 'cerrados'; w = .4 * i
    else:
        X, y, inc, a, f, ab = ((-6, -8, -.28, .95, .2, 1.6), (-10, -4, -.7, .75, .7, 1.4), (-12, 12, -1.15, .5, .85, 1), (-12, 34, -1.45, .8, .9, .8))[min(i, 3)]; ojos = ('grande', 'cerrados', 'cerrados', 'cruz')[min(i, 3)]; w = .2 * i
        if i >= 2: u = min(1, (i - 2) / 5); co = (V(lerp(-24, 6, u), lerp(-58, P0 - 1, u * u) - 20 * sin(pi * min(1, u * 1.1)) - (5 if i == 8 else 0)), -1.1 + 1.1 * u if u < 1 else .12)
        if i >= 4:  # en el piso: la capa la tapa y se vuelve ceniza
            k = (i - 4) / 6; z = max(0, 1 - k); an = 96 * (.75 + .25 * min(1, k * 4)) * (1 - .35 * k); Q = hacia(M, SOMB, min(1, k * 1.5)); S_ = hacia(R, SOMB, min(1, k * 1.5)); al = 30 * z ** .7
            if z > .05:
                c.p(Q, B((-an, P0), (-an * .8, P0 - al * .3), (-an * .5, P0 - al * .55), (-an * .2, P0 - al * .95), (an * .06, P0 - al), (an * .34, P0 - al * .7), (an * .62, P0 - al * .5), (an, P0), (an * .7, P0 + 2), (an * .46, P0 - 1.6), (an * .2, P0 + 2.4), (-an * .1, P0 - 1), (-an * .4, P0 + 2.4), (-an * .66, P0 - 1)), R=14, tex=.14 + .2 * k)
                for u in (-.72, -.42, -.12, .2, .5): c.l(Q, [(an * u * .4, P0 - al * .86), (an * u * .8, P0 - al * .4), (an * u * 1.12, P0)], 2, 1, dentro=Q); c.l(Q, [(an * u * .4 + 3, P0 - al * .84), (an * u * .8 + 3, P0 - al * .4)], 1.4, 3, dentro=Q)
                if k < .5:  # cabeza asomada
                    o = V(30, P0 - 17 * z); [c.p(S_, B(o + V(l * 5 - 8, -8), o + V(l * 9 - 20, -26 * z), o + V(l * 12 - 26, -32 * z), o + V(l * 12 - 14, -10)), R=5, tex=.2) for l in (-1, 1)]; c.p(S_, B(o + V(-18, 4), o + V(-13, -12), o + V(4, -16), o + V(17, -8), o + V(21, 4), o + V(10, 14), o + V(-10, 14)), R=11, tex=.2); [cerrado(c, o + V(x, -2), 1, 5.4, True) for x in (-3, 10)]; c.p(O_, E(*(o + V(8, 8)), 6, 2.6), tono=1); c.p(DIENTE, P(o + V(9, 6), o + V(13, 6), o + V(11, 12)), tono=3)
            if k < .5: [nube(c, l * 60, P0 + 1, k * 1.6, l, 13, sem=l) for l in (-1, 1)]
            for j in range(26):  # ceniza y brasas que suben
                u = k * 1.5 - .5 * az(j); 
                if 0 < u < 1: r = 3.6 * (1 - u) * (.5 + .6 * az(j, 3)); p = V((az(j, 1) * 2 - 1) * an * .9 + 9 * onda(u, az(j, 4)), P0 - 8 - 74 * u * (.5 + .6 * az(j, 2))); c.p(LAVA if j % 4 == 0 else SOMB, E(*p, max(.7, r)), R=2, linea=False, brilla=j % 4 == 0)
            if k > .3: c.p(SOMB, B((-44, P0 + 1), (-24, P0 - 7), (0, P0 - 11), (26, P0 - 6), (46, P0 + 1)), R=6, tex=.3)
            corona(c, *co[0], 17, 19, i=co[1]); i > 8 and c.p(ORO, destello(co[0][0] + 14, co[0][1] - 18, (9, 14, 7)[i - 9], 2, 4, 0), tono=4, linea=False, brilla=True)
            return
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    if m == 'ataque' and i == 1: ala3(c, R, M, *q(13, -10), -1, -.5, .5, 3.4, joya=ROJO); ala3(c, R, M, *q(-10, -14), -1, .42, .5, 3.8, joya=ROJO)  # picada: las alas quedan atrás
    elif not capa: [ala3(c, R, M, *q(l * 13, -12), l, a + inc * l * .55, f, 3.7, joya=ROJO) for l in (-1, 1)]
    if capa:  # brillo que se junta
        for j in range(12): u = (t + az(j)) % 1; b = TAU * j / 12; c.d(*(V(X, y) + pol(104 - 62 * u, b) * V(1, .9)), G[2 + (u > .4)], 2 + (j % 3 == 0), 2, True)
    # vestido de membrana y patas con garras
    o1 = 5 * onda(w, .1); o2 = 5 * onda(w, .32)
    for l in (-1, 1):
        p1 = q(l * 9, 36); p2 = q(l * 12 + (8 if m == 'ataque' and i == 1 else 0), 60 + 3 * onda(w, .2 * l)); c.p(R, T([p1, lerp(p1, p2, .5) + V(l * 2, 0), p2], 6.4, 3.6), R=5, tex=.15)
        for u in (-4.6, 0, 4.6): c.p(HUESO, P(p2 + rot((u - 2, 1), inc), p2 + rot((u + 2, 1), inc), p2 + rot((u * 1.4 + 1, 9), inc)), R=2)
    c.p(M, B(q(-15, 16), q(-22, 32), q(-29 + o1, 50), q(-33 + o1 * 1.6, 64), q(-23 + o1, 56), q(-17 + o2, 70), q(-9 + o2 * .6, 58), q(1 + o2, 75), q(8 + o1 * .6, 58), q(18 + o1, 69), q(21 + o2, 55), q(33 + o2 * 1.4, 63), q(27 + o2, 46), q(21, 30), q(17, 16)), R=13, tex=.1, luz=-.05)
    for u, v in ((-10, -24), (-2, -8), (6, 6), (12, 20)): c.l(M, [q(u * .8, 24), q(lerp(u, v, .5), 42), q(v + o2 * .5, 60)], 2, 1, dentro=M); c.l(M, [q(u * .8 + 3, 26), q(lerp(u, v, .5) + 3, 42)], 1.4, 3, dentro=M)
    # torso con corsé
    c.p(R, B(q(-19, -14), q(-14, 6), q(-17, 22), q(0, 27), q(19, 22), q(16, 6), q(22, -14), q(2, -22)), R=14, tex=.18)
    c.p(K, B(q(-15, -4), q(-12.6, 8), q(-16, 22), q(1, 28), q(18, 22), q(15, 8), q(18, -4), q(9, -8), q(2, -2), q(-6, -8)), R=11); c.l(ORO, [q(-15, -4), q(-6, -8), q(2, -2), q(9, -8), q(18, -4)], 2.4, 3); c.l(ORO, [q(-16, 21), q(1, 27), q(18, 21)], 3, 2)
    for v in (4, 10, 16): c.l(ORO, [q(-3, v - 2), q(7, v + 2)], 1.5, 3); c.l(ORO, [q(7, v - 2), q(-3, v + 2)], 1.5, 2)
    for u in (-10, 13): c.l(K, [q(u, -4), q(u * .82, 9), q(u, 21)], 1.6, 3, dentro=K)
    c.p(ORO, P(q(2, 20), q(9, 27), q(2, 36), q(-5, 27)), R=4); c.p(ROJO, E(*q(2, 27), 3.4), R=3, luz=.2, brilla=True)
    if capa:  # alas cerradas como una capa
        ab_ = 2 * onda(t, .3); c.p(M, B(q(-36, -8), q(-34, -28), q(-18, -30), q(3, -14), q(24, -30), q(40, -28), q(42, -8), q(40 + ab_, 26), q(29 + ab_, 52), q(24, 50), q(18, 66), q(11, 58), q(4, 76), q(-3, 58), q(-11, 67), q(-18, 50), q(-26 - ab_, 53), q(-37 - ab_, 26)), R=24, tex=.1, luz=-.02)
        for l in (-1, 1):
            for u, v in ((34, 26), (27, 18), (19, 11), (11, 4)): c.p(R, T([q(l * 31 + 3, -22), q(l * (u + 2) + 3, 8), q(l * v + 3, 54 + (33 - u) * .5)], 2.3, 1), R=2, linea=False, dentro=M); c.l(M, [q(l * (u - 3) + 3, 4), q(l * (v - 2) + 3, 50)], 1.6, 1, dentro=M)
            c.p(R, T([q(l * 14 + 3, -20), q(l * 28 + 3, -30), q(l * 33 + 3, -22)], 5, 3.6), R=5, luz=.06, tex=.1); c.p(HUESO, P(q(l * 30 + 3, -31), q(l * 36 + 3, -30), q(l * 40 + 3, -46)), R=3); c.p(ORO, E(*q(l * 32 + 3, -23), 5), R=4); c.p(ROJO, E(*q(l * 32 + 3, -23), 2.8), R=2, luz=.3, brilla=True)
        c.l(M, [q(3, -14), q(5, 20), q(4, 74)], 2.4, 0, dentro=M); c.l(G, [q(6, -8), q(8, 20), q(7, 62)], 1.4, 2, brilla=True, dentro=M)
    # gorguera
    c.p(F, B(q(-23, -24), q(3, -30), q(29, -24), q(27, -13), q(3, -6), q(-21, -13)), R=8, tex=.12, luz=-.1)
    for v, r, n, lu in ((-15, 32, 8, -.1), (-21, 28, 7, .1)):
        for j in range(n): u = -1 + 2 * (j + .5) / n; g = u * r; c.p(F, B(q(3 + g * .74 - 4.4, v - 4), q(3 + g * .78 + 4.4, v - 4), q(3 + g * 1.02 + 3, v + 5 - 5 * abs(u)), q(3 + g * 1.16, v + 14 - 9 * abs(u)), q(3 + g * 1.0 - 4, v + 5 - 5 * abs(u)), n=3), R=5, tex=.08, luz=lu)
    # cabeza
    h = lambda u, v: q(4, -36) + rot((u, v), inc * .15 - (.1 if grito else 0))
    for l in (-1, 1):
        d = 2 * onda(w, .25 * l); c.p(R, B(h(l * 8 + 2, -12), h(l * 13 + 2 + d * .4, -40), h(l * 27 + 2 + d, -61), h(l * 32 + 2 + d * .6, -38), h(l * 25 + 2, -6)), R=8, tex=.2); c.p(O_, B(h(l * 13 + 2, -14), h(l * 17 + 2 + d * .4, -38), h(l * 26 + 2 + d, -54), h(l * 28 + 2 + d * .5, -35), h(l * 21 + 2, -9)), R=6, linea=False, luz=-.08); c.l(O_, [h(l * 18 + 2, -14), h(l * 22 + 2 + d * .6, -36)], 1.6, 1, dentro=O_)
        p = h(l * 30 + 2 + d * .6, -26); c.p(ORO, [E(*(p + V(l * 2, 5)), 4.6), ('-', E(*(p + V(l * 2, 5)), 2.6))], R=2)
    c.p(R, B(h(-23, -2), h(-15, -18), h(2, -23), h(18, -19), h(27, -4), h(31, 5), h(23, 7), h(17, 13), h(3, 18), h(-12, 13), h(-18, 8), h(-27, 7)), R=15, tex=.2, luz=.05)
    b = 3 + 7 * ab; c.p(O_, B(h(-5, 7), h(5, 6), h(17, 7), h(14, 8 + b * .7), h(5, 9 + b), h(-2, 8 + b * .7)), R=4, tono=1); b > 6 and c.p(O_, E(*h(6, 5 + b), 5, b * .24), tono=3, linea=False, dentro=O_)
    c.p(F, B(h(-9, 6), h(-3, -2), h(5, -5), h(14, -2), h(20, 6), h(12, 8), h(5, 6.6), h(-2, 8)), R=5, linea=False, luz=-.04); c.p(INK, P(h(1, -4), h(10, -4), h(8, -.5), h(5.4, 1), h(3, -.5)), tono=0, linea=False); c.d(*h(4, -4), (255, 220, 220), 2, 1)
    for u in (-2, 13): c.p(DIENTE, P(h(u - 3, 6), h(u + 3, 6), h(u + .4, 13 + 3 * min(1.4, ab))), R=2)
    if ab > .9: [c.p(DIENTE, P(h(u - 2, 7 + b), h(u + 2, 7 + b), h(u, 3 + b)), tono=3, linea=False) for u in (2, 9)]
    for l, u in ((-1, -10), (1, 18)):
        ojo_jefe(c, h(u, -8), l, 8.2, G, ojos, inc)
        if ojos not in ('cerrados', 'cruz'): [c.l(INK, [h(u + l * 7, -14 + j * 3), h(u + l * (13 - j), -19 + j * 4)], 1.8) for j in range(3)]
    if not co: corona(c, *h(3, -19), 17, 19, i=inc * .15)
    else: corona(c, *co[0], 17, 19, i=co[1])
    if grito:
        o = h(26, 10)
        for j in range(4 if grito == 1 else 2): r = 24 + 19 * j + 24 * (1 - grito); c.l(G, [pol(r, u, o) for u in np.linspace(-.8, .8, 13)], 4.4 - .7 * j, 4 - (j + 1) // 2, brilla=True)
    if m == 'ataque' and i == 1: [c.l(G, [V(X - 52 - 14 * az(j), y - 46 + 19 * j), V(X - 86 - 22 * az(j, 2), y - 62 + 19 * j)], 2.4, 3, brilla=True) for j in range(6)]
    if m == 'golpe' or (m == 'muerte' and i < 2):
        for j in range(8): b = -pi * (j + .5) / 8 + .2; p = V(X, y - 16) + pol(44 + 24 * t * 2 + 12 * az(j), b); c.p(F if j % 2 else M, B(p + pol(6, b), p + pol(2.4, b + 1.6), p - pol(4, b), p + pol(2.4, b - 1.6)), R=2)


@jefe(330, 320, filas=dict(FILAS_J, mover=(8, 8)))
def ojo_ancestral(c, s, t, m):  # ojo de un dios viejo dentro de un marco de oro; los ojos de los tentáculos miran por su cuenta. Muere rajándose de luz y queda el marco roto
    R = R5('2a0624 6a1444 b42a62 e86a88 ffb4b0'); B_ = R5('5a2a3a b48a92 f0dcd0 fff8ea ffffff'); I = R5('4a0a2e b0184e ff4a5e ffa04a fff0a0'); T_ = R5('0a3a4a 14808a 2ac8b8 90f4d8 f0fff8'); L_ = R5('8a3010 f07a20 ffd05a fff4b0 ffffff'); P0 = 72
    i = cuadro(t, m, FILAS_J); X = y = inc = 0; ap = .95; mira = V(.3, 0); gi = 0; dil = 1; ten = 0; cae = 0; ex = 0; w = t; bri = 0; raj = 0; ce = 0
    if m == 'mover': y = 5 * onda(t); ap = .96 + .05 * onda(t, .3); mira = V(.34 * cos(TAU * t), .22 * sin(TAU * t)); inc = .04 * onda(t, .15)
    elif m == 'carga': y = (-3, -5, -2, -4)[i]; X = (0, -2, 1, -1)[i]; ap = .62 + .06 * (i % 2); mira = V(.12, 0); gi = t * TAU / 4; dil = .5; ten = .55; bri = 1
    elif m == 'ataque': X, ap, dil, ten, bri, inc = ((-8, .3, .4, .7, 1, -.06), (8, 1.3, 1.9, 1, 2, .05), (5, 1.22, 1.6, .7, 2, .03), (0, .9, 1.1, .3, 0, 0))[i]; mira = V(.2, 0); gi = .3 * i; w = .2 * i
    elif m == 'golpe': X, inc, ap, ten = ((-9, -.16, .1, -.6), (-3, -.05, .5, -.3))[i]; w = .4 * i; mira = V(-.2, .1)
    else:
        ap = 1.3; dil = (.35, .4, .5, .6)[min(i, 3)]; raj = min(4, i + 1); X = (-5, 3, -3, 2)[min(i, 3)]; y = (-4, -5, -6, -8)[min(i, 3)]; cae = min(1, i / 3.4); ce = i; w = .16 * i; mira = V(0, 0); bri = 1 + (i > 1)
        if i >= 4:  # revienta: quedan el marco partido, la gema y un charco
            k = (i - 4) / 7; v = min(1, (i - 4) / 3.4)
            if i < 9: u = min(1, (i - 4) / 4); c.p(R, B((-66 * (.5 + .5 * u), P0 + 1), (-40, P0 - 5 * u - 1), (0, P0 - 8 * u - 1), (44, P0 - 5 * u - 1), (70 * (.5 + .5 * u), P0 + 1), (30, P0 + 5), (-30, P0 + 5)), R=6, luz=.1)
            else: c.p(R, B((-66, P0 + 1), (-36, P0 - 5), (4, P0 - 7), (48, P0 - 4), (70, P0 + 1), (30, P0 + 4), (-30, P0 + 4)), R=6, luz=.05); c.p(R, E(-22, P0 - 3, 9, 1.4), tono=4, linea=False)
            for j in range(9):  # jirones y tentáculos que caen
                a = -pi * (j + .5) / 9; d = 40 + 66 * v ** .6 * (.6 + .5 * az(j)); p = V(cos(a) * d, min(P0 - 3, sin(a) * d * .9 - 6 + 120 * v * v * (.6 + .5 * az(j, 2)))); r = 9 * (1 - .75 * v) * (.7 + .5 * az(j, 3))
                if v < 1: c.p(R, B(p + pol(r * 1.6, a), p + pol(r, a + 1.4), p - pol(r * 1.3, a + .3), p + pol(r, a - 1.4)), R=4, tex=.1)
            for j, (u, dst, gi_) in enumerate(((-1, (-52, P0 - 7), -2.6), (0, (-8, P0 - 9), .5), (1, (46, P0 - 8), 2.9))):  # pedazos del marco
                p = V(lerp((-40, 0, 40)[j], dst[0], v), lerp((0, -34, 4)[j], dst[1], v * v) - 26 * sin(pi * min(1, v * 1.1))); a = gi_ * v; g = lambda x, z: p + rot((x, z), a)
                if j == 1: c.p(ORO, B(g(-28, 8), g(-14, -4), g(0, -8), g(14, -4), g(28, 8), g(14, 4), g(0, 1), g(-14, 4)), R=4); [c.p(ORO, P(g(x - 4, -5 + abs(x) * .2), g(x * 1.5, -20 + abs(x) * .4), g(x + 4, -5 + abs(x) * .2)), R=3) for x in (-14, -7, 0, 7, 14)]; c.p(T_, E(*g(0, -4), 5), R=4, luz=.1, brilla=True)
                else: c.p(ORO, B(g(-u * 20, -13), g(-u * 4, -9), g(u * 10, 0), g(-u * 4, 9), g(-u * 20, 13), g(-u * 6, 3), g(-u * 2, 0), g(-u * 6, -3)), R=4); c.p(T_, E(*g(u * 4, 0), 3.4), R=3, luz=.1, brilla=True)
            if i < 6: o = V(0, -4); c.p(L_, destello(*o, (62, 40)[i - 4], (20, 9)[i - 4], 10, .2), tono=3, linea=False, brilla=True); c.p(L_, destello(*o, (40, 22)[i - 4], (16, 6)[i - 4], 10, .5), tono=4, linea=False, brilla=True); haces(c, o, L_, [TAU * j / 12 + .1 for j in range(12)], (30, 62)[i - 4], (104, 118)[i - 4], 6)
            for j in range(16): u = (i - 3.6) / 4 - .25 * az(j, 5); 0 < u < 1 and c.p(L_ if j % 2 else R, E(*(pol(30 + 80 * u ** .5 * (.6 + .5 * az(j)), -pi * (j + .5) / 16) + V(0, 90 * u * u)), max(.8, 3.4 * (1 - u))), R=2, brilla=j % 2 == 1)
            c.p(I, E(22, P0 - 6, 7, 6), R=5, luz=.1 - .3 * k, brilla=i < 10); c.p(INK, E(23, P0 - 6, 1.4, 4), tono=0, linea=False); c.d(19, P0 - 10, (255, 255, 255), 2, 1)
            return
    q = lambda u, v: V(X, y) + rot((u, v), inc)
    # nervios que cuelgan
    for j in range(7):
        u = (j - 3) * 11; L = (25, 34, 28, 40, 30, 36, 24)[j]; b = q(u, 44 - abs(j - 3) * 2.4); f = [b + V((3 + 4 * z) * onda(w, j * .17 - z * .35) * z + ten * -5 * z, L * z) for z in np.linspace(0, 1, 7)]; c.p(R, T(f, 4.4, 1.2), R=3.4, luz=-.12 + .08 * (j % 2), tex=.1)
        j % 2 and c.p(ORO, E(*f[3], 3.4, 2.4), R=2.4); j % 2 or c.p(T_, E(*f[-1], 2.6), R=2, luz=.1, brilla=True)
    # tentáculos con ojos
    for j in range(8):
        a = (-2.95, -2.6, -2.2, -1.82, -1.32, -.94, -.54, -.19)[j] + inc; n = V(-sin(a), cos(a)); L = (38, 33, 38, 30, 31, 37, 32, 36)[j]; o = onda(w, j * .23) * (1 - .6 * cae); b = V(X, y) + pol(47, a); d = V(cos(a), sin(a)); g = V(0, 1)
        d2 = d * (1 - cae * .7) + g * cae * 1.1 + V(.9, .1) * max(0, ten) * .7 + V(-.5, .2) * max(0, -ten); f = suave([b, b + d * L * .45 + n * o * 5, b + (d * .5 + d2 * .5) * L * .8 - n * o * 4, b + (d * .4 + d2 * .75) * L * 1.08 + n * o * 7], 4); c.p(R, T(f, 6.4, 3.6), R=5, tex=.12, luz=-.04)
        for z in (3, 6, 9): c.l(R, [f[z] + n * 3, f[z] - n * 3], 1.2, 1, dentro=R)
        e = f[-1]; r = 8.6 + (j % 2); G = (T_, AMBAR, VIOL)[j % 3]; c.p(R, E(*e, r + 2.4), R=6, tex=.1); ci = ce > (j * 3 % 8) * .45 if m == 'muerte' else m == 'golpe' or (m == 'mover' and (t * 8 + j * 3) % 8 < 1)
        if ci: c.l(R, [e + V(-r, 0), e + V(0, 2.4), e + V(r, 0)], 2, 0, dentro=R); c.l(R, [e + V(-r * .7, -3.4), e + V(r * .6, -3.6)], 1.4, 3, dentro=R); continue
        c.p(B_, E(*e, r), R=r, luz=.12); mi = V(.42, .04) if m in ('carga', 'ataque') else V(.34 * cos(TAU * (t + j * .37)), .3 * sin(TAU * (t + j * .61))); p = e + mi * r; c.p(G, E(*p, r * .6), R=r * .5, luz=.1, linea=False, brilla=True, dentro=B_); c.p(INK, E(*(p + mi), r * .14, r * .42), tono=0, linea=False, dentro=[G, B_], corte=.4); c.d(*(e + V(-r * .4, -r * .5)), (255, 255, 255), 2, 2)
        c.p(R, B(e + V(-r - 2, -r * .2), e + V(-r * .5, -r * .86), e + V(r * .6, -r * .8), e + V(r + 2, -r * .16), e + V(r * .6, -r * 1.5), e + V(-r * .6, -r * 1.5)), R=4, linea=False, dentro=[R, B_, G, INK], luz=.04)
    # cuerpo de carne arrugada
    c.p(R, B(*[pol(54 + 2.4 * az(j, 3), TAU * j / 14, (X, y)) for j in range(14)]), R=36, tex=.24)
    for a, r, l in ((-2.5, 50, .5), (-2.2, 46, .4), (-.6, 49, .5), (-.95, 45, .34), (2.2, 49, .6), (1.75, 45, .5), (.7, 49, .5), (1.2, 46, .4), (2.6, 44, .3)): c.l(R, [pol(r - 2 * abs(z), a + l * z, (X, y)) for z in (-1, -.5, 0, .5, 1)], 1.8, 1, dentro=R)
    for a in (-2.8, -1.9, -1.1, -.3, .5, 1.5, 2.4): e = pol(47, a, (X, y)); c.p(R, E(*e, 3.4, 2.8), tono=1, linea=False, dentro=R); c.p(R, E(*(e + V(.6, -.8)), 2, 1.4), tono=4, linea=False, dentro=R)
    # marco de oro: almendra con segmentos, gemas y un sol arriba
    alm = lambda a, b, h, d=0: B(q(-a, d), q(-a * .62, -h * .66 + d), q(0, -h + d), q(a * .62, -h * .66 + d), q(b, d), q(a * .62, h * .66 + d), q(0, h + d), q(-a * .62, h * .66 + d), n=7)
    for j, u in enumerate((-1.02, -.68, -.34, 0, .34, .68, 1.02)): a = u - pi / 2 + inc; r = 50 - 8 * abs(u) ** 1.5; L = 17 + 13 * (j % 2 == 1) + 8 * (j == 3); o = V(X, y - 2); c.p(ORO, P(pol(r - 12, a - .13, o), pol(r + L * .4, a - .075, o), pol(r + L, a, o), pol(r + L * .4, a + .075, o), pol(r - 12, a + .13, o)), R=4, luz=.05); j % 2 and c.p(T_, E(*pol(r + L * .3, a, o), 2.6), R=2, luz=.1, brilla=True)
    c.p(ORO, [alm(57, 57, 39), ('-', alm(45, 45, 29))], R=5, luz=.04)
    for a in np.linspace(0, TAU, 18, endpoint=False):
        u, v = cos(a), sin(a)
        if abs(v) > .15: c.l(ORO, [q(u * 45, v * 28.6), q(u * 54, v * 38)], 1.5, 1, dentro=ORO)
    for u, v, r in ((-51, 0, 5.6), (51, 0, 5.6), (0, -35, 6.6), (0, 34, 4.6)): c.p(ORO, E(*q(u, v), r + 2), R=3); c.p(T_, E(*q(u, v), r), R=r * .8, luz=.12, brilla=True)
    # lágrima y espiral, como el ojo de los templos
    c.p(ORO, P(q(16, 33), q(25, 31), q(24, 52), q(19, 60), q(16, 48)), R=3); c.l(ORO, [q(18.6, 38), q(19, 50)], 1.4, 1, dentro=ORO); c.p(ORO, T(suave([q(-14, 35), q(-22, 46), q(-36, 50), q(-46, 43), q(-43, 35), q(-36, 38)], 4), 3.6, 2.2), R=3)
    # párpado de adentro, globo e iris
    c.p(R, alm(46, 46, 30), R=12, tex=.12, luz=-.16, dentro=[R, ORO], linea=False); h = 28 * ap; ojo = alm(44, 44, max(.8, h), 1)
    if ap < .2: c.l(R, [q(-43, 2), q(-20, 7), q(4, 9), q(24, 7), q(43, 2)], 3.4, 0); c.l(R, [q(-34, -8), q(0, -12), q(34, -8)], 2, 1, dentro=R); c.l(R, [q(-30, 16), q(0, 20), q(30, 16)], 2, 1, dentro=R); c.p(HIELO, B(q(37, 8), q(42, 19), q(37, 25), q(32, 19)), R=4, luz=.1, brilla=True)
    else:
        S_ = [B_, I, INK, L_, ROJO]; c.p(B_, ojo, R=18, luz=.02, dentro=R)
        for j, (u, v, l) in enumerate(((-42, 2, 1), (-38, -9, 1), (-36, 11, 1), (42, 2, -1), (37, -10, -1), (36, 11, -1), (-20, -21, 1), (22, 21, -1))): b = q(u, v); c.l(ROJO, [b, b + rot((l * 7, 2 - 4 * az(j)), inc), b + rot((l * 13, 4 - 8 * az(j, 2)), inc), b + rot((l * 19, 6 - 12 * az(j)), inc)], 1.6, 2, dentro=B_)
        o = q(0, 0) + V(mira[0] * 30, mira[1] * 24); r = 25; c.p(I, E(*o, r + 1.6), tono=0, linea=False, dentro=B_); c.p(I, E(*o, r), R=16, luz=.0 + .14 * bri, linea=False, brilla=True, dentro=I)
        for j in range(26): a = TAU * j / 26 + gi; c.l(I, [pol(9.6, a, o), pol(r - 3 - 4 * (j % 2), a + .06, o)], 1.5, (1, 3, 4)[j % 3], brilla=True, dentro=I)
        c.p(I, [E(*o, r - 1), ('-', E(*o, r - 3.4))], tono=1, linea=False, brilla=True, dentro=I)
        for j in range(6): a = TAU * j / 6 - gi * 1.6; c.p(L_, P(pol(r - 4, a - .1, o), pol(r - 7.4, a, o), pol(r - 4, a + .1, o), pol(r - .6, a, o)), tono=3, linea=False, brilla=True, dentro=I)
        w_ = 5.2 * dil; c.p(L_, E(*o, w_ + 2.4, 13 + 3 * (dil > 1)), tono=2, linea=False, brilla=True, dentro=I); c.p(INK, B(o + V(0, -14), o + V(w_, -7), o + V(w_ * .55, 0), o + V(w_, 7), o + V(0, 14), o + V(-w_, 7), o + V(-w_ * .55, 0), o + V(-w_, -7)), tono=0, linea=False, dentro=[I, L_])
        if bri: c.p(L_, E(*o, 1.4 + 1.6 * bri + (dil > 1) * 3, 4 + 3 * bri), tono=4, linea=False, brilla=True, dentro=[INK, I, L_])
        c.p(BLANCO, E(*(o + V(-10, -11)), 5.4, 3.8, -.6), tono=4, linea=False, dentro=S_); c.p(BLANCO, E(*(o + V(9, 12)), 2.4, 1.8, -.6), tono=4, linea=False, dentro=S_)
        for sg in (-1, 1): c.l(R, [q(-43, 1), q(-27, sg * h * .68 + 1), q(0, sg * h * .98 + 1), q(27, sg * h * .68 + 1), q(43, 1)], 3, 0 if sg < 0 else 1, dentro=S_ + [R])
        if raj:  # rajaduras de luz
            for j, a in enumerate((-2.4, .5, -.8, 2.5, -1.6, 1.4, 3.1, -.15)[:raj * 2]): z = [o * .3 + V(X, y) * .7 + pol(u * 50 * min(1, .5 + raj * .16), a + .3 * (az(j, n) - .5)) * V(1, .84) for n, u in enumerate((.1, .35, .55, .8, 1))]; c.l(L_, z, 4.4, 2, brilla=True); c.l(L_, z, 2, 4, brilla=True)
            raj > 2 and haces(c, V(X, y), L_, [a + .2 * raj for a in (-2.7, -2.1, -1.3, -.5, .2, .9, 1.9, 2.7)][:4 * raj - 8], 40, 72 + 12 * raj, 6)
    if m == 'carga':
        for j in range(10):  # glifos que giran alrededor
            a = TAU * (j / 10 + t / 10); p = V(X, y) + pol(96, a) * V(1, .98); g = lambda u, v: p + rot((u * 5, v * 5), a + pi / 2); [c.l(L_, [g(*b) for b in l], 1.7, 3 - (j + i) % 2, brilla=True) for l in (([(-1, 1), (0, -1), (1, 1)], [(-.5, .1), (.5, .1)]), ([(-1, -1), (1, -1), (0, 1), (-1, -1)],), ([(0, -1.2), (0, 1.2)], [(-.9, -.4), (.9, .4)]), ([(-.8, -1), (.8, -1), (-.8, 1), (.8, 1)],))[j % 4]]
        for j in range(12): u = (t + az(j)) % 1; c.d(*(V(X, y) + pol(84 - 56 * u, TAU * j / 12 + .3)), L_[2 + (u > .5)], 2, 2, True)
    if m == 'ataque' and i in (1, 2):
        o = q(0, 0) + V(mira[0] * 30, 0); g = (1.25, .7)[i - 1]; c.p(L_, destello(*o, 40 * g, 7 * g, 8, .2), tono=3, linea=False, brilla=True); c.p(L_, destello(*o, 27 * g, 6 * g, 8, .2), tono=4, linea=False, brilla=True); anillo_luz(c, o, (52, 74)[i - 1], (4, 2.4)[i - 1], L_, 3)
    if m == 'golpe': gotas(c, R, 7, 74, .5 + .3 * i, y - 20, .4, 3)
