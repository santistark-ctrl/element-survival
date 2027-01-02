"""Aspectos de las Cuchillas, el Escudo de metal y los Clavos: Espadas, Ninja y Robots. Qué lámina lleva cada dibujo está al final.

Lo que vuela mira a la derecha y q(u, v) lo lleva a su lugar. t = fase del ciclo 0..1; k = avance 0..1."""
from aspectos import *
from aspectos_agua import recto, ya
from aspectos_hielo import deshace, pega
from aspectos_oscuridad import red

ACERO_ = R5('0c1428 3c4e74 8ea4c8 d8e6f8 ffffff'); DORADO = R5('341504 a4580c eca81e ffe06c fffbd8'); CUERO = R5('1a0a08 582a18 8c4c28 bc7a44 e4b07a'); AZUR = R5('060f36 1a38a4 3c76f0 8cc0ff e6f4ff'); CARMIN = R5('24040c 860f20 d4283c ff7278 ffdcd6'); RUNA = R5('04203c 0a68b4 2cc0ff 9cf0ff f4ffff')


# ═══ Espadas ═══
def filo(L, q, u0, u1, w, R=ACERO_, punta=2.4, canal=True, t=None, brilla=False, cae=.9):
    """Hoja de espada de u0 a u1, de ancho 2w: una cara con luz, la otra en sombra y el canal en el medio. t: por dónde va el destello."""
    p = u1 - punta * w; L.p(R, P(q(u0, -w), q(p, -w * cae), q(u1, 0), q(p, w * cae), q(u0, w)), tono=2, brilla=brilla); L.p(R, P(q(u0, -w), q(p, -w * cae), q(u1, 0), q(u0, 0)), tono=3, linea=False, brilla=brilla)
    if w > 2.4: L.p(R, C(q(u0 + 1, -w * .74), q(p, -w * cae * .74), .55), tono=4, linea=False, corte=.4, brilla=brilla)
    if canal and w > 2: L.p(R, C(q(u0, 0), q(p - w * 1.6, 0), max(.5, w * .2)), tono=1, linea=False, corte=.4)
    if t is not None and t < 1: x = u0 + (u1 - u0 + 8) * t - 4; L.p(R, P(q(x - 2.4, -w), q(x + 1.6, -w), q(x - 1, w), q(x - 5, w)), tono=4, linea=False, dentro=R)
def gema_(L, p, r, R=AZUR, luz=True): L.p(DORADO, E(*p, r + 1.1), R=r, luz=.05); L.p(R, E(*p, r), R=r * 1.1, luz=.1, brilla=luz); r > 1.6 and L.p(R, E(p[0] + r * .2, p[1] - r * .34, r * .34), tono=4, linea=False, brilla=luz, corte=.4)
def empunadura(L, q, e, u0, u1, g, R=CUERO):
    L.p(R, C(q(u0, 0), q(u1, 0), g * e), R=g * e, luz=.05); [L.p(DORADO, C(q(u, -g * .8), q(u + 1, g * .8), .45 * e), tono=3, linea=False, corte=.4) for u in np.arange(u0 + 1.4, u1, 2.6)]
def espada(L, q, e, nv=1, t=None, runas=0.):
    """Espada que apunta hacia +u; mide 46, 68 o 92 px según el nivel con e = 1 y el medio queda en u = 0."""
    if nv == 1:
        filo(L, q, -9, 23, 4.2, t=t); empunadura(L, q, e, -18, -10, 1.9); L.p(DORADO, E(*q(-20.4, 0), 2.7 * e), R=2.4 * e, luz=.1)
        L.p(DORADO, [C(q(-9.4, -7), q(-9.4, 7), 1.7 * e), E(*q(-8.6, -7.6), 2 * e), E(*q(-8.6, 7.6), 2 * e)], R=2 * e, luz=.05)
    elif nv == 2:
        filo(L, q, -14, 34, 5, t=t); [L.p(RUNA, C(q(u, -1.5), q(u + 1.6, 1.5), .62 * e), tono=3 if (i + int(runas * 4)) % 4 else 4, linea=False, brilla=True, corte=.36) for i, u in enumerate(range(-7, 20, 5))]
        empunadura(L, q, e, -28, -16, 2.2, AZUR); gema_(L, q(-31, 0), 2.7 * e, CARMIN)
        for s in (-1, 1): L.p(DORADO, T([q(-15, s * 1), q(-15.4, s * 6), q(-13, s * 10.4), q(-9.4, s * 12)], 2.6 * e, 1.3 * e), R=2.4 * e, luz=.05); L.p(DORADO, E(*q(-8.6, s * 12.2), 1.9 * e), R=2 * e, luz=.1)
        gema_(L, q(-14.6, 0), 2.8 * e)
    else:
        filo(L, q, -17, 47, 7.4, punta=2.1, canal=False, t=t); L.p(RUNA, P(q(-14, -2.4), q(28, -1.8), q(34, 0), q(28, 1.8), q(-14, 2.4)), tono=1); L.p(RUNA, P(q(-14, -1.1), q(28, -.8), q(32, 0), q(28, .8), q(-14, 1.1)), tono=3, linea=False, brilla=True)
        for i, u in enumerate(range(-9, 27, 6)): on = (i - int(runas * 6)) % 6 < 2; L.p(RUNA, [C(q(u - 1.4, -1.9), q(u + 1.4, 1.9), .6 * e), C(q(u + 1.6, -1.9), q(u + .2, 0), .5 * e)], tono=4 if on else 2, linea=False, brilla=True, corte=.36)
        empunadura(L, q, e, -36, -20, 2.7, AZUR); L.p(DORADO, estrella(*q(-39, 0), 5 * e, 2.6 * e, 6, .3), R=3 * e, luz=.08); gema_(L, q(-39, 0), 2.1 * e, CARMIN)
        for s in (-1, 1):  # alas de oro en la guarda
            for j, (a, l, g) in enumerate(((.18, 17, 2.5), (.62, 19, 2.6), (1.06, 17, 2.5))): o = V(-19, s * 3); d = pol(l, s * (pi / 2 - a + .1)); n = V(-d[1], d[0]) / l; L.p(DORADO, P(q(*(o - n * g * .7)), q(*(o + d * .6 - n * g)), q(*(o + d)), q(*(o + d * .7 + n * g)), q(*(o + n * g * .7))), R=3 * e, luz=.06 - .05 * j)
        L.p(DORADO, E(*q(-18.6, 0), 5.4 * e), R=4 * e, luz=.05); gema_(L, q(-18.6, 0), 3.3 * e, AZUR)
def rafaga(h, t, x0, largo, an, n, R=ACERO_, g=1.1, tonos=(4, 3, 2), sem=0):
    """Rayas de aire que quedan atrás de lo que vuela."""
    L = h.lienzo()
    for i in range(n): y = an * ((i + .5) / n * 2 - 1); u = (t + al(i, sem)) % 1; l = largo * (.35 + .4 * al(i, sem + 1)); x = x0 - u * (largo - l); L.p(R, C((x - l, y), (x, y), g * .3, g), linea=False, tono=tonos[min(2, int(u * 3))], brilla=True, corte=.4)
    h.lienzo(L)
def vuela_espada(t, nv):
    """Una espada que vuela de punta; en el nivel 3 lleva runas y en el 6 es un mandoble con alas de oro."""
    h = Hoja({1: 30, 2: 44, 3: 62}[nv], 6); x0 = {1: 2, 2: 4, 3: 8}[nv]; rafaga(h, t, -4, {1: 24, 2: 36, 3: 50}[nv], {1: 7, 2: 11, 3: 17}[nv], {1: 3, 2: 4, 3: 6}[nv], ACERO_ if nv < 2 else RUNA, .8 + .2 * nv)
    L = h.lienzo(); espada(L, recto(x0, 0), 1, nv, (t * 1.5) % 1.5, t); h.lienzo(L.contorno())
    if nv > 2: L = h.lienzo(); [L.p(RUNA, estrella(x0 - 30 + 70 * al(i, 4) - 26 * u, (al(i, 5) - .5) * 40, 3.4 * sin(pi * u) + .4, .8, 4), tono=4 if u < .5 else 3, linea=False, brilla=True) for i in range(6) for u in ((t + al(i, 6)) % 1,)]; h.lienzo(L)
    return h


LIS = ((0, -11), (3.4, -5), (2.6, 1), (7, -3), (10.4, .6), (8.6, 4.6), (5, 4.4), (2.4, 4.6), (4, 9.4), (0, 7.6), (-4, 9.4), (-2.4, 4.6), (-5, 4.4), (-8.6, 4.6), (-10.4, .6), (-7, -3), (-2.6, 1), (-3.4, -5))
def blason(L, q, e, A, D, t=1., emblema='espada'):
    """Escudo de caballero de 36 x 45 px con e = 1: borde de acero, campo partido en cuatro y un emblema de oro."""
    f = lambda k: [q(x * k, y * k) for x, y in ((-17, -18), (0, -21.4), (17, -18), (17, 2), (10.4, 14), (0, 23), (-10.4, 14), (-17, 2))]; L.p(ACERO_, B(*f(1), n=3), R=5 * e, luz=.04); L.p(A, B(*f(.8), n=3), R=9 * e, luz=.06); [L.p(D, P(*[q(*v) for v in c]), tono=3 if j == 0 else 2, linea=False, dentro=A) for j, c in enumerate((((0, -20), (20, -20), (20, 0), (0, 0)), ((-20, 0), (0, 0), (0, 24), (-20, 24))))]
    [L.p(ACERO_, E(*q(x * .9, y * .9), 1.1 * e), tono=4, linea=False, corte=.4) for x, y in ((-16.4, -16.6), (16.4, -16.6), (-16.6, 1), (16.6, 1), (0, 21.6))]
    if emblema == 'espada': L.p(DORADO, [P(q(-1.9, -3), q(-1.9, 10), q(0, 14), q(1.9, 10), q(1.9, -3)), C(q(-6.4, -4), q(6.4, -4), 1.6 * e), C(q(0, -5), q(0, -10.4), 1.3 * e), E(*q(0, -11.6), 2.1 * e)], R=2 * e, luz=.08)
    else: L.p(DORADO, B(*[q(*v) for v in LIS], n=3), R=3 * e, luz=.06); L.p(DORADO, C(q(-5.4, 4), q(5.4, 4), 1.2 * e), R=1.4 * e, luz=.1)
    if t < .5: x = -30 + 120 * t; L.p(ACERO_, P(q(x, -24), q(x + 6, -24), q(x - 4, 26), q(x - 10, 26)), tono=4, linea=False, dentro=[ACERO_, A, D])
def detras(L, o, a, e, mango, punta, t=None):
    """Espada detrás del escudo, clavada hacia `a` y cruzando por o: la guarda queda a `mango` y la punta a `punta` px."""
    q = lambda u, v: V(*o) + rot((u, v), a); filo(L, q, -mango, punta, 5 * e, t=t); k = lambda u, v: q(-mango + 15 * e + u * e, v * e); empunadura(L, k, e, -27, -16, 2.2, AZUR); gema_(L, k(-30, 0), 2.7 * e, CARMIN)
    for s in (-1, 1): L.p(DORADO, T([k(-15, s * 1), k(-15.4, s * 5.4), k(-13, s * 9)], 2.6 * e, 1.7 * e), R=2.4 * e, luz=.05)
def ala_acero(L, q, e, s, ab, n=5, l0=27):
    """Ala de plumas de acero que sale del costado s del escudo."""
    for i in range(n): a = -.56 + .32 * i + ab; l = l0 - 2.6 * i; d = V(s * cos(a), sin(a)); m = V(-d[1], d[0]); o = V(s * 12, -9 + 3.6 * i); w = 3.3; L.p(ACERO_, P(q(*(o + m * w * .7)), q(*(o + d * l * .7 + m * w)), q(*(o + d * l)), q(*(o + d * l * .72 - m * w)), q(*(o - m * w * .7))), R=3 * e, luz=.05 - .03 * i)
def caballero(L, q, e, t):
    """Armadura que camina sola, con escudo y espada en alto: unos 86 px de alto con e = 1 y el medio en (0, 0)."""
    w = lambda f: sin(TAU * (t + f)); b = 1.3 * abs(w(0)); Q = lambda u, v: q(u, v - b); g = lambda r: r * e; c = ((-9, -14), (-15 + 2 * w(.1), 8), (-19 + 3 * w(.25), 27), (-7 + 2 * w(.35), 31), (4, 27), (9, 12), (8, -13)); L.p(CARMIN, B(*[Q(*v) for v in c], n=5), R=g(9), luz=-.1); [L.p(CARMIN, C(Q(x, 0), Q(x - 3 + 2 * w(.2), 27), g(.8)), tono=1, linea=False, dentro=CARMIN) for x in (-8, -1)]
    for s, f in ((-1, .5), (1, 0)): k = w(f); o = q(s * 6 + 2, 12 - b); p_ = q(s * 7 + 2 + 5 * k, 30 - 4 * max(0, w(f + .25))); L.p(ACERO_, C(o, p_, g(5), g(4.2)), R=g(4.4), luz=-.02); L.p(ACERO_, E(*(p_ + V(2.4, 3) * e), g(6.2), g(3.6)), R=g(3.4), luz=.03); L.p(DORADO, E(*((o + p_) / 2 + V(.6, 1)), g(2.5)), R=g(2.4), luz=.05)
    L.p(ACERO_, B(Q(-11, -14), Q(0, -17), Q(11, -14), Q(11.4, 1), Q(8, 12), Q(-8, 12), Q(-11.4, 1), n=4), R=g(9), luz=.04); L.p(AZUR, P(Q(-7, -6), Q(7, -6), Q(7.4, 9), Q(9, 21), Q(0, 18.6), Q(-9, 21), Q(-7.4, 9)), R=g(7), luz=.04); L.p(DORADO, C(Q(-9.4, 8), Q(9.4, 8), g(1.7)), R=g(1.8), luz=.05); L.p(DORADO, B(*[Q(u * .5, v * .5 + 1.4) for u, v in LIS], n=2), tono=3, linea=False)
    # brazo de la espada, que la baja de golpe y la vuelve a levantar
    x = .5 - .5 * w(.1); h_ = Q(21 + 1.6 * x, -12 + 5 * x); a = lerp(-1.32, -.62, x); L.p(ACERO_, [C(Q(11, -10), Q(18, -4), g(4.2), g(3.6)), C(Q(18, -4), h_, g(3.6), g(3.3))], R=g(3.6), luz=.02); sq = lambda u, v: h_ + rot((u * .62 * e, v * .62 * e), a); espada(L, lambda u, v: sq(u + 24, v), .62 * e, 3, None, t); L.p(ACERO_, E(*h_, g(4)), R=g(3.4), luz=.06)
    for s in (-1, 1): L.p(ACERO_, B(Q(s * 7, -17), Q(s * 14, -18.6), Q(s * 18.4, -12), Q(s * 16, -5), Q(s * 9, -7), n=4), R=g(6), luz=.06); L.p(DORADO, C(Q(s * 9.4, -6.6), Q(s * 16.4, -5), g(1.1)), tono=3)
    # yelmo con penacho
    pl = [V(-1, -37), V(-9 + w(.1), -43), V(-18 + 2 * w(.2), -40), V(-24 + 3 * w(.35), -31), V(-27 + 4 * w(.5), -20 + 2 * w(.5))]; L.p(CARMIN, T([Q(*v) for v in pl], g(5.4), g(2)), R=g(5), luz=.05); [L.p(CARMIN, C(Q(*(pl[i] + V(0, 1))), Q(*(pl[i + 1] + V(1, 1))), g(.7)), tono=3, linea=False, dentro=CARMIN) for i in range(4)]
    L.p(ACERO_, B(Q(-10.6, -27), Q(-9, -35.4), Q(0, -39.6), Q(9, -35.4), Q(11, -27), Q(9.6, -17), Q(2, -13.4), Q(-7, -15.4), n=5), R=g(10), luz=.07); L.p(DORADO, [C(Q(1.4, -39), Q(2, -29.4), g(1.3)), C(Q(-9.4, -29.6), Q(10.6, -28.4), g(1.3))], R=g(1.5), luz=.05); L.p(INK, P(Q(-5.4, -27), Q(10.4, -26), Q(9.8, -22.4), Q(-4.6, -23)), tono=0, linea=False)
    for u in (-.6, 6): L.p(RUNA, E(*Q(u + .4 * w(0), -24.7), g(1.9), g(1.5)), tono=3, linea=False, brilla=True)
    [L.p(INK, E(*Q(u, v), g(.75)), tono=0, linea=False, corte=.35) for u, v in ((1, -19), (4.4, -18.8), (7.6, -18.8), (2.4, -16.4), (5.8, -16.4))]
    blason(L, lambda u, v: Q(-15 + u * .8 - .6 * x, 4 + v * .8), .8 * e, AZUR, CARMIN, (t * 1.2) % 1.2, 'lis')
def orbita_espada(t, nv):
    """Un escudo de caballero con su espada; en el nivel 3 lleva alas y dos espadas cruzadas y en el 6 es una armadura viviente."""
    h = Hoja({1: 34, 2: 44, 3: 42}[nv], 6); w = sin(TAU * t); L = h.lienzo()
    if nv == 1: detras(L, (0, 0), pi / 2 + .74, .9, 21, 29); blason(L, recto(-1, 1.4, .03 * w, .9), .9, AZUR, ACERO_, t)
    elif nv == 2:
        q = recto(0, 2, 0, 1.06); [ala_acero(L, q, 1.06, s, .1 * w) for s in (-1, 1)]; [detras(L, (0, 1), pi / 2 + .74 * s, .92, 27, 35, t) for s in (-1, 1)]; blason(L, q, 1.06, CARMIN, DORADO, t, 'lis')
    else: caballero(L, recto(0, 2, 0, .78), .78, t)
    h.lienzo(L.contorno()); return h


# ═══ Ninja ═══
NEGRO = R5('06060e 1a1c30 343c5c 6472a0 b4c4e8'); LACA = R5('1c0408 7c0c1c d81e30 ff6a5c ffd0c0'); SEDA = R5('20040c 9c1024 f03048 ff8a84 ffe4dc'); HOLLIN = R5('1c1a24 3a3a48 5e6072 8a8ea0 b4b8c6'); BRUMA = R5('100a22 38285e 6c549c a692d0 e2d8f8'); MARFIL = R5('2c2018 9c8468 dccca8 f8f0d8 fffcf0')
def punta_sh(L, a, r0, r1, da, R, o=(0, 0), tuerce=0., z=1.):
    """Punta de una estrella ninja: una cara con luz y la otra en sombra. tuerce: cuánto se curva."""
    f = lambda r, b: pol(r, b, o); m = f((r0 + r1) * .5, a + tuerce * .35); t = f(r1, a + tuerce); L.p(R, P(f(r0, a - da), f((r0 + r1) * .5, a - da * .42 + tuerce * .35), t, f((r0 + r1) * .5, a + da * .42 + tuerce * .35), f(r0, a + da)), tono=2)
    L.p(R, P(f(r0, a - da), f((r0 + r1) * .5, a - da * .42 + tuerce * .35), t, m, f(r0 * .4, a)), tono=3, linea=False); L.p(R, [C(f(r0 + 1, a - da * .8), f((r0 + r1) * .5, a - da * .4 + tuerce * .35), .5 * z), C(f((r0 + r1) * .5, a - da * .4 + tuerce * .35), t, .5 * z)], tono=4, linea=False, corte=.4, dentro=R)
def giro_(h, r, a, n, R, g=1.1, l=.8, tonos=(3, 2), o=(0, 0)):
    """Arcos que deja lo que gira rápido."""
    L = h.lienzo(); [L.p(R, [C(pol(r, b - l * j / 7, o), pol(r, b - l * (j + 1) / 7, o), g * (1 - j / 7) + .2, g * (1 - (j + 1) / 7) + .2) for j in range(7)], linea=False, tono=tonos[i % len(tonos)], brilla=True, corte=.42) for i in range(n) for b in (a + TAU * i / n,)]; h.lienzo(L)
def cinta(L, o, a, l, t, R=SEDA, g=3.2, am=4., fase=0., n=14):
    """Cinta de tela que flamea hacia atrás, con la punta partida."""
    d = V(cos(a), sin(a)); m = V(-d[1], d[0]); c = [V(*o) + d * l * u + m * am * u ** .8 * sin(TAU * (t - u * .95 + fase)) for u in np.linspace(0, 1, n + 1)]; k = [c[min(n, i + 1)] - c[max(0, i - 1)] for i in range(n + 1)]; w = [V(-v[1], v[0]) / max(np.hypot(*v), 1e-6) * g * (.7 + .5 * i / n) for i, v in enumerate(k)]
    L.p(R, P(*[c[i] + w[i] for i in range(n + 1)], c[n] - d * g * 1.5, *[c[i] - w[i] for i in range(n, -1, -1)]), R=g, luz=.06); L.p(R, [C(c[i] + w[i] * .1, c[i + 1] + w[i + 1] * .1, .5) for i in range(1, n - 3)], tono=1, linea=False, corte=.4, dentro=R)
def tomoe(L, o, r, a, R=DORADO, F=NEGRO, n=3, tf=1, tr=3):
    """Disco con comas que giran, como el de los tambores de trueno."""
    L.p(F, E(*o, r), tono=tf); [L.p(R, [E(*pol(r * .5, b, o), r * .27)] + T([pol(r * (.5 + .22 * u), b - 1.5 * u, o) for u in np.linspace(0, 1, 6)], r * .22, r * .06), tono=tr, linea=False, brilla=tr > 2, corte=.42) for i in range(n) for b in (a + TAU * i / n,)]
def humito(h, t, x0, largo, an, n, R=BRUMA, r=6., sem=0, alfa=210):
    """Nubecitas que quedan atrás."""
    L = h.lienzo()
    for i in sorted(range(n), key=lambda i: -((t + i / n) % 1)): u = (t + i / n) % 1; z = r * (.5 + .7 * u) * (1 - u ** 3); z > 1 and L.p(R, E(x0 - largo * u, (al(i, sem) - .5) * an * (.4 + u), z, z * .86), R=z, luz=.05 - .2 * u, alfa=alfa)
    h.lienzo(L)
def estrella4(L, r, a, R=ACERO_, z=1.):
    for i in range(4): punta_sh(L, a + i * pi / 2, r * .42, r, .74, R, z=z)
def vuela_ninja(t, nv):
    """Una estrella ninja que gira; en el nivel 3 es doble, con una cinta roja, y en el 6 es un fuma shuriken de cuatro hojas curvas."""
    h = Hoja({1: 24, 2: 46, 3: 54}[nv], 6)
    if nv == 1:
        a = TAU / 4 * t; giro_(h, 17.6, a - .06, 4, ACERO_, 1, .9); L = h.lienzo(); estrella4(L, 18, a); L.p(NEGRO, E(0, 0, 5.4), R=5, luz=.05); L.p(LACA, [E(0, 0, 4), ('-', E(0, 0, 2.2))], tono=2, linea=False); L.p(INK, E(0, 0, 1.8), tono=0, linea=False)
    elif nv == 2:
        a = TAU / 4 * t; [(cinta(L, (-4, y), pi + b, l, t, R, 3.1, 4, f), h.lienzo(L.contorno())) for y, b, l, R, f in ((4, -.2, 32, CARMIN, .2), (-3, .1, 39, SEDA, 0)) for L in (h.lienzo(),)]; giro_(h, 23.4, a - .06, 4, ACERO_, 1.2, .8); L = h.lienzo(); estrella4(L, 19, a + pi / 4, LACA); estrella4(L, 24, a); L.p(NEGRO, E(0, 0, 7), R=6, luz=.05); L.p(DORADO, [E(0, 0, 5.4), ('-', E(0, 0, 3.4))], tono=3, linea=False, brilla=True); L.p(INK, E(0, 0, 2.4), tono=0, linea=False)
    else:
        a = TAU / 4 * t; z = .86; humito(h, t, -12, 31, 36, 7, r=7.2); giro_(h, 36.5, a + .3, 4, SEDA, 1.1, 1., (3, 2)); giro_(h, 29.2, a + .02, 4, BRUMA, 1, .8, (4, 3)); L = h.lienzo()
        for i in range(4):
            b = a + i * pi / 2; f = lambda r, c: pol(r * z, b + c); hoja_ = [f(8, -.62), f(17, -.5), f(28, -.2), f(43, .34), f(33, .22), f(24, .2), f(15, .34), f(8, .5)]
            L.p(NEGRO, B(*hoja_, n=4), R=6, luz=.02); L.p(ACERO_, [C(f(x, y), f(x1, y1), 1.15, 1) for (x, y), (x1, y1) in zip(((15, -.5), (21, -.38), (28, -.18), (35, .06)), ((21, -.38), (28, -.18), (35, .06), (42, .31)))], tono=4, linea=False, dentro=NEGRO); L.p(LACA, C(f(15, -.14), f(25, .06), 1.4, .8), tono=2, linea=False, dentro=NEGRO); L.p(DORADO, E(*f(13, .02), 1.8), R=2, luz=.1)
        L.p(ACERO_, E(0, 0, 9.4), R=5, luz=.05); tomoe(L, (0, 0), 7.2, -a * 2 * 2 / 3 * 1, DORADO)
    h.lienzo(L.contorno()); return h
PIEL = R5('4a2418 a0623c e8b080 ffd8b0 fff0dc')
def katana(L, q, e, l=34, t=None, mango=11):
    """Katana que apunta hacia +u, con la empuñadura en u = 0: hoja apenas curva, guarda redonda y mango trenzado."""
    c = [V(3 + (l - 3) * k, -2.6 * k * k * l / 34) for k in np.linspace(0, 1, 9)]; w = 1.9; L.p(ACERO_, P(*[q(u, v - w) for u, v in c[:-1]], q(c[-1][0] + 2, c[-1][1] - w), *[q(u, v + w * .8) for u, v in c[::-1]]), tono=2); L.p(ACERO_, [C(q(a[0], a[1] + .6), q(b[0], b[1] + .6), .8 * e) for a, b in zip(c, c[1:])], tono=4, linea=False, corte=.4, brilla=True)
    L.p(NEGRO, C(q(-mango, .6), q(1, 0), 1.9 * e), R=2 * e); [L.p(LACA, E(*q(-u, .3), .8 * e), tono=2, linea=False, corte=.35) for u in range(2, mango, 3)]; L.p(DORADO, C(q(2, -3.2), q(2, 3.2), 1.2 * e), R=1.4 * e, luz=.1)
def kunai(L, q, e):
    """Cuchillo de tirar de 24 px, con su argolla."""
    L.p(NEGRO, [E(*q(-12, 0), 3 * e), ('-', E(*q(-12, 0), 1.3 * e))], R=1.6 * e, luz=.1); L.p(CUERO, C(q(-9, 0), q(-2, 0), 1.5 * e), R=1.5 * e); L.p(ACERO_, P(q(-2, 0), q(2.6, -3.8), q(13, 0), q(2.6, 3.8)), tono=2); L.p(ACERO_, P(q(-2, 0), q(2.6, -3.8), q(13, 0)), tono=3, linea=False); L.p(ACERO_, C(q(0, 0), q(11, 0), .5 * e), tono=4, linea=False, corte=.4)
def paso(p, x, y, alto):
    """Dónde va el pie en la corrida: p de 0 a 1."""
    return V(lerp(x, -x, p / .5), y) if p < .5 else V(lerp(-x, x, (p - .5) / .5), y - alto * sin(pi * (p - .5) / .5))
def ninja(L, q, e, t, R=NEGRO, B_=LACA, armas=0, pelo=True):
    """Ninja que corre hacia +u con los brazos para atrás: unos 46 px de alto con e = 1, con los pies en v = 20. armas: katanas que lleva en las manos."""
    w = lambda f: sin(TAU * (t + f)); b = 1.5 * abs(w(.1)); g = lambda r: r * e; Q = lambda u, v: q(u, v - b); H, S_, K = V(-2, 4), V(6, -6), V(11, -15.5); A = lambda d: math.atan2(*(q(cos(d), sin(d)) - q(0, 0))[::-1]); O = [R[0], R[0], R[1], R[2], R[3]]
    def pierna(f, C_): p_ = paso((t + f) % 1, 13, 18.6, 9); a, b_ = ik(tuple(H + V(0, 2 - b)), tuple(p_), 9, 9, -1); L.p(C_, [C(q(*(H + V(0, 1 - b))), q(*a), g(4.2), g(3.4))], R=g(4), luz=.02); L.p(C_, [C(q(*a), q(*b_), g(3.2), g(2.6)), E(*q(*(b_ + V(2, 1))), g(4), g(2.5))], R=g(3.4), luz=.02); L.p(B_, C(q(*lerp(a, b_, .3)), q(*lerp(a, b_, .74)), g(3.1), g(2.8)), R=g(3), linea=False, dentro=C_)
    def brazo(f, C_, arma): m = V(-13 + 1.5 * w(f), -6 + 3.4 * w(f + .2)); cod = V(-3, -7 + 2 * w(f + .2)); arma and katana(L, lambda u, v: Q(*(m + rot((u, v), pi - .12 + .1 * w(f)))), e, 26, None, 8); L.p(C_, [C(Q(*S_), Q(*cod), g(3.4), g(3)), C(Q(*cod), Q(*m), g(3), g(2.5))], R=g(3.2), luz=.02); L.p(PIEL, E(*Q(*m), g(2.5)), R=g(2.4), luz=.05)
    pierna(.5, O); brazo(.5, O, armas > 1)
    for i, (f, l) in enumerate(((0, 21), (.24, 16))): cinta(L, Q(3, -21 + 2 * i), A(pi + .18 - .34 * i), g(l), t + f, B_, g(2.1), g(3))  # puntas de la vincha
    if not armas: L.p(NEGRO, C(Q(-9, -14), Q(6, 4), g(2)), R=g(2), luz=.06); L.p(DORADO, C(Q(-7.4, -10.4), Q(-4.8, -13.6), g(1)), tono=3); L.p(LACA, C(Q(-9.6, -14.8), Q(-13.6, -19.4), g(1.7)), R=g(1.8), luz=.05)
    L.p(R, C(Q(*H), Q(*S_), g(5.4), g(6)), R=g(6), luz=.04); L.p(B_, C(Q(-5.6, 1), Q(3.4, 5), g(1.9)), R=g(2), luz=.04); L.p(R, C(Q(0, -9), Q(8, 1), g(.7)), tono=1, linea=False, dentro=R); pierna(0, R)
    L.p(R, [E(*Q(*K), g(9), g(8.4)), E(*Q(K[0] - 2, K[1] + 4), g(7), g(5))], R=g(8.4), luz=.05); o = lambda u, v: Q(K[0] + u, K[1] + v)
    L.p(PIEL, P(o(-2, -2), o(8.2, -3), o(8.8, .4), o(7.6, 2.8), o(-1, 2.8)), R=g(3), luz=.05); [(L.p(ACERO_, E(*o(u, 0), g(1.7), g(1.8)), tono=4, linea=False), L.p(INK, E(*o(u + .8, .2), g(.9), g(1.3)), tono=0, linea=False, corte=.35)) for u in (1.6, 6.4)]; L.p(R, C(o(-.4, -2.6), o(3, -1.2), g(.8)), tono=0, linea=False); L.p(R, C(o(8.4, -2.4), o(5.4, -1.2), g(.8)), tono=0, linea=False)
    L.p(B_, P(o(-8.6, -4), o(7.4, -6.8), o(8.8, -3), o(-8.4, .4)), R=g(2.4), luz=.02); L.p(ACERO_, P(o(.4, -6), o(7.2, -7), o(8.4, -3.4), o(1.4, -2.6)), R=g(2), luz=.08); brazo(0, R, armas > 0)
def samurai(L, q, e, t):
    """Samurái con yelmo de cuernos y máscara de demonio que corre hacia +u con una katana gigante: unos 86 px de alto con e = 1."""
    w = lambda f: sin(TAU * (t + f)); b = 1.6 * abs(w(.1)); g = lambda r: r * e; Q = lambda u, v: q(u, v - b); A = lambda d: math.atan2(*(q(cos(d), sin(d)) - q(0, 0))[::-1]); O = [NEGRO[0], NEGRO[0], NEGRO[1], NEGRO[2], NEGRO[3]]; H, S_, K = V(-3, 8), V(4, -12), V(10, -25)
    def pierna(f, C_, T_): p_ = paso((t + f) % 1, 16, 33, 9); a, b_ = ik(tuple(H + V(0, 2 - b)), tuple(p_), 13, 13, -1); L.p(C_, [C(q(*(H + V(0, -b))), q(*a), g(7), g(6.4))], R=g(6), luz=.02); L.p(T_, C(q(*a), q(*b_), g(4.6), g(3.8)), R=g(4), luz=.02); L.p(C_, E(*q(*(b_ + V(2.4, 1.4))), g(6), g(3.4)), R=g(3.4))
    pierna(.5, O, [LACA[0], LACA[0], LACA[1], LACA[1], LACA[2]]); [cinta(L, Q(-4, -12 + 5 * i), A(pi + .12 - .24 * i), g(34 - 7 * i), t + .3 * i, LACA, g(3.4), g(4.4)) for i in range(2)]
    def panel(x0, y0, x1, n, an, R=LACA): [(L.p(R, P(Q(x0 + (x1 - x0) * i / n - an, y0 + 5 * i), Q(x0 + (x1 - x0) * i / n + an, y0 + 5 * i), Q(x0 + (x1 - x0) * (i + 1) / n + an * 1.1, y0 + 5 * i + 5.6), Q(x0 + (x1 - x0) * (i + 1) / n - an * 1.1, y0 + 5 * i + 5.6)), R=g(3), luz=.03), L.p(DORADO, C(Q(x0 + (x1 - x0) * (i + 1) / n - an, y0 + 5 * i + 4.6), Q(x0 + (x1 - x0) * (i + 1) / n + an, y0 + 5 * i + 4.6), g(.6)), tono=2, linea=False, corte=.4)) for i in range(n)]
    L.p(NEGRO, B(Q(-10, -14), Q(3, -18), Q(13, -13), Q(12, 4), Q(5, 10), Q(-10, 9), n=4), R=g(9), luz=.03); [L.p(DORADO, C(Q(-8, y), Q(11, y), g(.9)), tono=2, linea=False, dentro=NEGRO) for y in (-7, -1)]; panel(-8, 6, -14, 3, 5.4); pierna(0, NEGRO, LACA); panel(3, 6, 4, 3, 6.4); L.p(CUERO, C(Q(-10, 6), Q(11, 6), g(2)), R=g(2)); L.p(DORADO, E(*Q(5, 6), g(2.7)), R=g(2.4), luz=.08)
    # cabeza: máscara roja con colmillos, yelmo negro y cuernos de oro
    o = lambda u, v: Q(K[0] + u, K[1] + v); [L.p(NEGRO, P(o(-15 - 2.4 * i, -2 + 5 * i), o(3, -3 + 4 * i), o(1, 3 + 4 * i), o(-15.6 - 2.4 * i, 4 + 5 * i)), R=g(3), luz=.02 + .03 * i) for i in (2, 1, 0)]
    L.p(LACA, B(o(-4, -5), o(9, -6), o(12.6, 0), o(11.4, 8), o(4, 12), o(-4, 7), n=4), R=g(8), luz=.08); L.p(INK, P(o(1, 6.2), o(12, 5), o(10.4, 9.2), o(3, 10)), tono=0, linea=False); [L.p(MARFIL, P(o(u - 1.2, 5.6 + s_ * 3.4), o(u + 1.2, 5.6 + s_ * 3.4), o(u + .2, 5.6 - s_ * z)), tono=3, linea=False) for u, s_, z in ((3, 1, 3), (10.4, 1, 3), (5.6, -1, -.6), (8, -1, -.6))]
    for u, z in ((1.4, 1), (8.4, 1)): L.p(INK, P(o(u - 3, -2.6), o(u + 3, -.6), o(u + 1.4, 2.4), o(u - 2, 1.8)), tono=0, linea=False); L.p(DORADO, E(*o(u + .4, .4), g(1.6), g(1.3)), tono=3, linea=False, brilla=True)
    L.p(MARFIL, B(o(-6, 7), o(3, 9.4), o(11, 9), o(8, 15), o(1, 19 + w(.1)), o(-4, 13), n=4), R=g(4), luz=.03); L.p(NEGRO, B(o(-13, -2), o(-12, -12), o(-1, -18), o(10, -13), o(15, -4), o(4, -6), n=4), R=g(8), luz=.06); [L.p(NEGRO, C(o(u, -16.4), o(u * 1.9 + .6, -5.6), g(.6)), tono=3, linea=False, dentro=NEGRO) for u in (-6, -1, 4)]; L.p(DORADO, C(o(-12, -3.4), o(14, -5), g(1.3)), R=g(1.4), luz=.06)
    for s_ in (-1, 1): L.p(DORADO, T([o(3 + s_ * 2, -10), o(3 + s_ * 8, -14), o(3 + s_ * 12, -21), o(3 + s_ * 11, -29)], g(2.7), g(.7)), R=g(2.6), luz=.08)
    L.p(DORADO, E(*o(3, -10), g(3.2)), R=g(3), luz=.08); L.p(LACA, E(*o(3, -10), g(1.7)), tono=2, linea=False, brilla=True)
    # brazo y katana gigante, que sube y baja
    x = .5 + .5 * w(.3); m = V(19 + 2 * x, -4 - 7 * x); a = lerp(.1, -.78, x); katana(L, lambda u, v: Q(*(m + rot((u, v), a))), e, 46, None, 15); panel(-3, -17, -6, 3, 6.4); L.p(NEGRO, [C(Q(2, -11), Q(11, -4), g(4.4), g(3.8)), C(Q(11, -4), Q(*m), g(3.8), g(3.4))], R=g(4), luz=.03); L.p(LACA, C(Q(12, -4.4), Q(16, -5 - 3 * x), g(3.9)), tono=2, linea=False, dentro=NEGRO); L.p(PIEL, E(*Q(*m), g(3.3)), R=g(3), luz=.05)
def orbita_ninja(t, nv):
    """Un ninja que corre a tu alrededor; en el nivel 3 lleva dos katanas y en el 6 es un samurái con máscara de demonio."""
    h = Hoja({1: 32, 2: 44, 3: 46}[nv], 6); L = h.lienzo()
    if nv < 3: ninja(L, recto(0, 0, 0, {1: 1, 2: 1.14}[nv]), {1: 1, 2: 1.14}[nv], t, *((NEGRO, LACA) if nv < 2 else (LACA, NEGRO)), armas=2 * (nv > 1))
    else: samurai(L, recto(-4, 2, 0, .76), .76, t)
    h.lienzo(L.contorno()); return h


# ═══ Robots ═══
CHAPA = R5('080c18 283450 56688a 96a8c8 dce8f6'); NARAN = R5('2a0c04 a83e0c ff7c1e ffb860 ffecc8'); LED = R5('032430 0a7ea0 20dcf6 a2fbff f4ffff'); ALERTA = R5('280408 a00a1a ff2a3e ff9088 ffe8e0'); FUEGUITO = R5('4a0e08 d8400c ff8c1c ffd24c fffbd8')
def sierra_(L, o, r, a, n=12, R=ACERO_, centro=CHAPA):
    """Disco de sierra que gira, con sus dientes y los agujeros."""
    f = lambda z, b: pol(z, b, o); L.p(R, P(*[p for i in range(n) for b in (a + TAU * i / n,) for p in (f(r * .8, b), f(r, b + .9 * TAU / n * .5), f(r * .8, b + .62 * TAU / n))]), R=r * .3, luz=.02); L.p(R, [E(*o, r * .74), ('-', E(*o, r * .6))], tono=3, linea=False, dentro=R)
    [L.p(R, E(*f(r * .47, a + i * TAU / 4), r * .13), tono=1, linea=False, corte=.42) for i in range(4)]; L.p(centro, E(*o, r * .28), R=r * .28, luz=.05)
def llamita(L, q, x, y, l, g, t, R=FUEGUITO, az_=0.):
    """Chorro de un propulsor, hacia -u."""
    l *= 1 + .22 * sin(TAU * (t * 2 + az_)); L.p(R, B(q(x + 1, y - g), q(x - l * .4, y - g * .9), q(x - l, y + .3 * g * sin(TAU * (t * 3 + az_))), q(x - l * .4, y + g * .9), q(x + 1, y + g), n=4), R=g * 1.3, luz=.12, brilla=True); L.p(R, B(q(x + 1, y - g * .5), q(x - l * .5, y), q(x + 1, y + g * .5), n=4), tono=4, linea=False, brilla=True)
def visor(L, pts, t=None, R=LED):
    """Franja de luz de los ojos; t: por dónde va el barrido."""
    L.p(R, P(*pts), tono=1); c = sum(V(*p) for p in pts) / len(pts); L.p(R, P(*[c + (V(*p) - c) * .74 for p in pts]), tono=3, linea=False, brilla=True)
def tuerca(L, p, r, a, R=CHAPA): L.p(R, [P(*[pol(r, a + i * pi / 3, p) for i in range(6)]), ('-', E(*p, r * .42))], R=r * .5, luz=.08)
def vuela_robot(t, nv):
    """Un dron que lleva una sierra; en el nivel 3 lleva dos y en el 6, cuatro."""
    h = Hoja({1: 26, 2: 32, 3: 46}[nv], 6); q = recto(e=1 if nv < 3 else .86); L = h.lienzo(); k = sin(TAU * t)
    if nv == 1:
        llamita(L, q, -11, 0, 13, 3.4, t); sierra_(L, (3, 0), 16, TAU / 4 * t); L.p(NARAN, B(q(-13, -5), q(-4, -6.6), q(6, -5), q(9, 0), q(6, 5), q(-4, 6.6), q(-13, 5), n=4), R=6, luz=.02); L.p(CHAPA, P(q(-14, -3.6), q(-9, -4.4), q(-9, 4.4), q(-14, 3.6)), R=3); visor(L, (q(2, -3.6), q(6.6, -2.6), q(7.6, 0), q(6.6, 2.6), q(2, 3.6), q(3, 0)))
    elif nv == 2:
        for s in (-1, 1): llamita(L, q, -15, s * 5, 13, 3, t, az_=.3 * s)
        for s in (-1, 1): L.p(CHAPA, C(q(-3, s * 4), q(3, s * 15), 2.8, 2.4), R=2.4); sierra_(L, q(4, s * 16.4), 13.4, s * TAU / 4 * t)
        L.p(NARAN, B(q(-17, -6), q(-6, -8.4), q(8, -6.6), q(17, 0), q(8, 6.6), q(-6, 8.4), q(-17, 6), n=4), R=8, luz=.02); L.p(CHAPA, P(q(-18, -7.4), q(-12, -8.4), q(-12, 8.4), q(-18, 7.4)), R=4); L.p(CHAPA, [C(q(-9, -3), q(-3, -3), .8), C(q(-9, 3), q(-3, 3), .8)], tono=1, linea=False); visor(L, (q(3, -5), q(9, -4.2), q(13, 0), q(9, 4.2), q(3, 5), q(5.4, 0)))
        L.p(ALERTA, E(*q(-6.4, 0), 1.9), tono=3 if t < .5 else 1, brilla=t < .5)
    else:
        for s in (-1, 1): llamita(L, q, -13, s * 7, 20, 3.6, t, az_=.3 * s)
        for x in (-1, 1):
            for s in (-1, 1): a = V(x * 21, s * 23); L.p(CHAPA, C(q(x * 7, s * 7), q(*a), 3.2, 2.4), R=3); [L.p(NARAN, C(q(*(a * f + V(-1.6 * x, 1.6 * s))), q(*(a * f + V(1.6 * x, -1.6 * s))), .9), tono=3, linea=False, dentro=CHAPA) for f in (.5, .62)]; sierra_(L, q(*a), 13.4, s * x * TAU / 4 * t)
        for s in (-1, 1): L.p(ACERO_, B(q(9, s * 7), q(18, s * 10.4), q(27 - 1.4 * k, s * 4), q(20, s * 4.4), q(14, s * 2), n=4), R=3, luz=.05)
        L.p(NARAN, P(*[q(*pol(16, pi / 8 + i * pi / 4)) for i in range(8)]), R=8, luz=.04); [L.p(CHAPA, E(*q(*pol(12.6, pi / 8 + i * pi / 4)), 1.1), tono=1, linea=False) for i in range(8)]; L.p(CHAPA, E(*q(1.4, 0), 9), R=6, luz=.04); L.p(ALERTA, E(*q(2, 0), 6.6), R=6, luz=.08, brilla=True); L.p(ALERTA, E(*q(4.4, 0), 3 + .5 * k), tono=4, linea=False, brilla=True); L.p(INK, E(*q(5.4, 0), 1.5), tono=0, linea=False)
    if nv > 1: M = h.lienzo(); [M.d(*q(*(V(*o) + pol(z + 13 * u, a) + rot((7 * u, 0), a + pi / 2 * g))), FUEGUITO[4 if u < .4 else 3 if u < .75 else 2], 2 if u < .5 else 1, 2 if u < .5 else 1, True) for j, (o, z, g) in enumerate([((4, s * 16.4), 12, s) for s in (-1, 1)] if nv < 3 else [((x * 21, s * 23), 14, s * x) for s in (-1, 1) for x in (-1, 1)]) for i in range(3) for u in ((t * 2 + al(i, j)) % 1,) for a in (TAU * al(i, j + 5),)]; h.lienzo(M.contorno())
    h.lienzo(L.contorno()); return h

AZULM = R5('060c30 16309c 3064e8 7aaaff dcebff')
def puno(L, q, e, t, nv=1, fuego=1., abre=0.):
    """Puño cohete que vuela hacia +u: unos 50 px con la llama y e = 1. Desde el nivel 2 lleva pinchos en los nudillos."""
    g = lambda r: r * e; fuego > 0 and [llamita(L, q, -17, y, (17 if nv < 2 else 21) * fuego, 4.4 if nv < 2 else 3.6, t, az_=.3 * y) for y in ((0,) if nv < 2 else (-4.4, 4.4))]
    L.p(NARAN, P(q(-15, -7.6), q(-2, -6.4), q(-2, 6.4), q(-15, 7.6)), R=g(7), luz=.03); L.p(CHAPA, P(q(-18, -6.4), q(-13.6, -8.6), q(-13.6, 8.6), q(-18, 6.4)), R=g(5)); [L.p(CHAPA, P(q(u, -7.4), q(u + 2.2, -7.2), q(u + 2.2, 7.2), q(u, 7.4)), tono=1, linea=False, dentro=NARAN) for u in ((-8,) if nv < 2 else (-10.4, -6.6))]; L.p(CHAPA, P(q(-3.4, -5.4), q(.6, -5.4), q(.6, 5.4), q(-3.4, 5.4)), R=g(5))
    L.p(ACERO_, B(q(-1, -8), q(7, -9.6), q(13, -8.6), q(14, 0), q(13, 9), q(5, 9.4), q(-1, 7), n=4), R=g(8), luz=.03)
    for i in range(4): y = -7.2 + 4.8 * i; L.p(ACERO_, B(q(6, y - 2), q(13, y - 2.2), q(17.4 + abre, y), q(13, y + 2.2), q(6, y + 2), n=3), R=g(2.6), luz=.05 - .03 * i); nv > 1 and L.p(DORADO, P(q(15, y - 2), q(22, y), q(15, y + 2)), R=g(2), luz=.1)
    L.p(ACERO_, C(q(1.4, 2.6), q(8.4, 5), g(3), g(2.5)), R=g(3), luz=.06); L.p(LED, E(*q(-.4, -2.4), g(1.7)), tono=3, brilla=True)
def mecha(L, q, e, t):
    """Robot gigante que vuela hacia +u con el puño adelante: unos 104 x 74 px con e = 1."""
    w = lambda f: sin(TAU * (t + f)); g = lambda r: r * e; Q = lambda u, v: q(u, v + 1.2 * w(0)); O = [CHAPA[0], CHAPA[0], CHAPA[1], CHAPA[2], CHAPA[3]]; ZO = [AZULM[0], AZULM[0], AZULM[1], AZULM[1], AZULM[2]]
    def placa_(R, pts, r=5, luz=.04, **k): L.p(R, P(*[Q(*p) for p in pts]), R=g(r), luz=luz, **k)
    for y, x, C1, C2 in ((15, -4, O, ZO), (20, 1, CHAPA, AZULM)):  # piernas estiradas para atrás, con sus propulsores
        k = .7 * w(y * .1); llamita(L, lambda u, v: Q(x - 44 + u * .96 - v * .28, y + 9 + v * .96 + u * .28 * -1 + k), 0, 0, 20, 4.6, t, az_=y * .1); L.p(C1, C(Q(x - 10, y - 6), Q(x - 24, y + 1 + k), g(5), g(4.6)), R=g(5)); placa_(C2, ((x - 22, y - 6 + k), (x - 40, y - .4 + k), (x - 43, y + 9 + k), (x - 24, y + 7 + k)), 6, .03 if C1 is CHAPA else -.08); placa_(C1, ((x - 40, y - .4 + k), (x - 47, y + 2 + k), (x - 46, y + 12 + k), (x - 40, y + 10 + k)), 4, .03)
    # brazo de atrás, mochila con alerones y torso
    L.p(O, C(Q(0, 0), Q(-14, 8), g(4.4)), R=g(4)); [placa_(R, pts, 4, lu) for R, pts, lu in ((ZO, ((-10, -10), (-32, -24), (-37, -21), (-20, -2)), -.05), (AZULM, ((-8, -7), (-30, -12), (-36, -8), (-18, 3)), .04))]; placa_(CHAPA, ((-18, -11), (-6, -13), (-6, 7), (-18, 6)), 5); llamita(L, Q, -18, -2, 15, 4, t, az_=.5)
    placa_(AZULM, ((-13, -11), (6, -14), (16, -8), (15, 5), (2, 13), (-13, 10)), 10); placa_(NARAN, ((-1, -12), (12, -11.4), (17, -6), (15, 1), (3, 2)), 6, .05); [L.p(CHAPA, C(Q(3, y), Q(13, y + .6), g(.8)), tono=1, linea=False, dentro=NARAN) for y in (-7.6, -4.4, -1.2)]; placa_(CHAPA, ((-12, 7), (4, 9), (1, 15), (-12, 14)), 4); L.p(LED, E(*Q(7.4, 6), g(2.6)), R=g(2.4), luz=.1, brilla=True)
    # cabeza con visor y antenas en V
    o = lambda u, v: Q(12 + u, -21 + v); placa_(CHAPA, ((5, -14), (13, -15), (12, -10), (5, -9)), 3); L.p(AZULM, P(o(-8, -4), o(-4, -9), o(5, -9), o(9, -4), o(9, 2), o(5, 7), o(-4, 6), o(-8, 2)), R=g(7), luz=.06); L.p(CHAPA, P(o(1, 2.4), o(9, 1.4), o(7, 6.8), o(1, 7)), R=g(3), luz=.05); L.p(INK, P(o(-1, -4), o(9.6, -4), o(9.4, 1.4), o(0, 1.8)), tono=0, linea=False); x = 4.6 + 1.6 * w(.2); L.p(LED, P(o(.6, -2.8), o(9, -2.8), o(8.8, .2), o(1.4, .5)), tono=2, linea=False, brilla=True); L.p(LED, P(o(x - 1, -2.8), o(x + 2.4, -2.8), o(x + 2, .4), o(x - 1, .4)), tono=4, linea=False, brilla=True)
    for a, l in ((-2.1, 17), (-.94, 15)): L.p(DORADO, P(o(1, -7.4), o(*(V(2, -8) + pol(l, a))), o(4.4, -7.4)), R=g(2), luz=.08)
    L.p(ALERTA, E(*o(2.8, -7), g(2.1)), R=g(2), luz=.1, brilla=True)
    # brazo de adelante con el puño
    L.p(CHAPA, C(Q(0, -3), Q(16, 1), g(4.6)), R=g(4)); puno(L, lambda u, v: Q(33 + u * .96, 3 + v * .96), .96 * e, t, 2, 0); L.p(AZULM, P(*[Q(-2 + 9.4 * cos(a), -6 + 8.6 * sin(a)) for a in [TAU * (i + .5) / 8 for i in range(8)]]), R=g(8), luz=.06); L.p(DORADO, E(*Q(-2, -6), g(3)), R=g(3), luz=.05); L.p(CARMIN, E(*Q(-2, -6), g(1.5)), tono=2, linea=False, brilla=True)
def orbita_robot(t, nv):
    """Un puño cohete; en el nivel 3 es más grande y con pinchos, y en el 6 es un robot gigante que vuela con el puño adelante."""
    h = Hoja({1: 36, 2: 50, 3: 46}[nv], 6); L = h.lienzo()
    if nv < 3: puno(L, recto({1: 7, 2: 6}[nv], 0, 0, {1: 1.08, 2: 1.34}[nv]), {1: 1.08, 2: 1.34}[nv], t, nv)
    else: mecha(L, recto(1, 2, 0, .7), .7, t)
    h.lienzo(L.contorno()); return h


# ═══ El disparo que vuelve y la embestida ═══
def misil(L, q, e, t, R=CARMIN):
    """Misil de 34 px con aletas y llama."""
    llamita(L, q, -10, 0, 12, 2.6 * e, t); [L.p(R, P(q(-4, s * 2), q(-10, s * 7.4), q(-12, s * 6.6), q(-10, s * 2)), R=2 * e, luz=.05) for s in (-1, 1)]; L.p(CHAPA, P(q(-11, -3.4), q(6, -3.6), q(6, 3.6), q(-11, 3.4)), R=4 * e, luz=.1); L.p(R, B(q(5, -3.8), q(10, -3), q(15, 0), q(10, 3), q(5, 3.8), n=4), R=4 * e, luz=.06); L.p(NARAN, P(q(-4, -3.6), q(-1, -3.6), q(-1, 3.6), q(-4, 3.6)), R=3 * e, linea=False, dentro=CHAPA); L.p(LED, E(*q(2.4, -.4), 1.2 * e), tono=3, linea=False, brilla=True)
def vuelve_espada(t): h = Hoja(28, 4); rafaga(h, t, -3, 24, 5, 3, RUNA, 1); L = h.lienzo(); espada(L, recto(5, 0, 0, .78), .78, 1, (t * 1.5) % 1.5); h.lienzo(L.contorno()); return h
def vuelve_ninja(t): h = Hoja(34, 4); L = h.lienzo(); cinta(L, (-8, 0), pi, 22, t, SEDA, 2, 2.6); h.lienzo(L.contorno()); L = h.lienzo(); kunai(L, recto(6, 0, 0, 1.12), 1.12); h.lienzo(L.contorno()); return h
def vuelve_robot(t): h = Hoja(28, 4); L = h.lienzo(); misil(L, recto(5, 0, .05 * sin(TAU * t), 1.04), 1.04, t); h.lienzo(L.contorno()); return h
BARRE = 156  # hasta dónde llega la embestida
def humo_(h, pufs, R=BRUMA, cortes=(.1, .34, .62, .95), alfa=235):
    """Humo: bocanadas que se abren, se juntan y se deshacen. pufs: (x, y, radio, k de 0 a 1)."""
    c = Campo(h)
    for j, (x, y, r, k) in enumerate(pufs):
        if not 0 <= k < 1: continue
        v = (1 - k ** 2.2); d = r * (.12 + .62 * k ** .6); z = r * (.5 + .16 * k) * (.35 + .65 * v); c.bola(x, y - r * .2 * k, z * 1.05 * (1 - .75 * k), .98 * v)
        for i in range(6): a = TAU * (i + .6 * al(i, j + 1)) / 6 + j; f = .75 + .5 * al(i, j + 5); c.bola(x + d * f * cos(a), y + d * f * .86 * sin(a) - r * .34 * k, z * (.62 + .3 * al(i, j + 9)), .9 * v + .08)
    h.calor(c, R, cortes, alfa, brilla=False)
def sale(k, r0=32): f = sin(pi * min(1, .1 + .9 * k)); return r0 + (BARRE - 24 - r0) * f, f  # radio al que va la corona y cuánto salió
def embiste_espada(k, r=BARRE):
    """Una corona de espadas que sale de golpe, gira y vuelve."""
    h = Hoja(r, 8); d, f = sale(k); L = h.lienzo(); n = 14; gi = 1.5 * k
    for i in range(n):  # estela de cada punta
        a = TAU * i / n + gi; rr = d + 18; L.p(RUNA, [C(pol(rr - 3 * j, a - .07 * j), pol(rr - 3 * (j + 1), a - .07 * (j + 1)), 2.3 * f * (1 - j / 6) + .2, 2.3 * f * (1 - (j + 1) / 6) + .2) for j in range(6)], linea=False, tono=3 if i % 2 else 2, brilla=True, corte=.4)
    L.p(RUNA, [C(pol(d - 20, TAU * i / n + gi + .1), pol(d - 20, TAU * i / n + gi + .32), 1.1 * f + .2) for i in range(n)], linea=False, tono=3, brilla=True, corte=.4); h.lienzo(L); L = h.lienzo()
    for i in sorted(range(n), key=lambda i: sin(TAU * i / n + gi)): a = TAU * i / n + gi; nv = 1 + i % 2; e = (.95 if nv < 2 else .78) * (.55 + .45 * f); espada(L, recto(*pol(d - 4 * (nv > 1), a), a, e), e, nv, None, k * 3)
    d_ = deshace(pega(Hoja(r, 8), _con(h, L)), max(0, k - .84) * 4); return pega(h, d_)
def _con(h, L): d = Hoja((h.w - 16) // 2, 8); d.lienzo(L.contorno()); return d  # las figuras en una hoja aparte, para deshacerlas sin tocar lo de abajo
def espejo(x, y, a, e):
    """Como recto, pero lo que va hacia la izquierda se da vuelta para no quedar cabeza abajo."""
    s = 1 if cos(a) >= -1e-6 else -1; return lambda u, v: V(x, y) + rot((u * e, v * e * s), a)
def embiste_ninja(k, r=BARRE):
    """Ocho clones saltan para todos lados con las katanas y desaparecen en humo."""
    h = Hoja(r, 8); n = 8; f = min(1, k / .55) ** .7; d = 26 + (r - 52) * f; u = max(0, (k - .56) / .42); humo_(h, [(*pol(20 + (d - 26) * z, TAU * (i + .5) / n), 10 + 6 * z, .2 + k * 1.15 - .4 * z) for i in range(n) for z in (.1, .45, .8) if z <= f + .1], alfa=205); L = h.lienzo()
    for i in range(n):  # tajo en medialuna delante de cada uno
        a = TAU * (i + .5) / n; q_ = min(1, k / .5); rr = d + 10; g = 5.4 * sin(pi * min(1, .1 + k * 1.1)); w_ = .3 * (.3 + .7 * q_); m = 9; p_ = [(pol(rr, a + w_ * (2 * j / m - 1)), sin(pi * j / m)) for j in range(m + 1)]; c = V(cos(a), sin(a))
        g > .8 and [L.p(SEDA, P(*[p + c * g * z * o for p, z in p_], *[p - c * g * .25 * z * o for p, z in p_[::-1]]), linea=False, tono=tn, brilla=True) for o, tn in ((1, 2), (.6, 4))]
    h.lienzo(L); L = h.lienzo()
    if u < .5: [ninja(L, espejo(*pol(d - 14, a), a, .92), .92, k * 2 + i * .13, NEGRO if i % 2 else LACA, LACA if i % 2 else NEGRO, 2) for i in range(n) for a in (TAU * (i + .5) / n,)]
    pega(h, deshace(_con(h, L), u * 1.8)); u > 0 and humo_(h, [(*pol(d - 10, TAU * (i + .5) / n), 25, .08 + .9 * u) for i in range(n)]); return h
def chisporroteo(h, x, y, r, k, n, R=FUEGUITO, sem=0):
    """Chispas que saltan y se apagan."""
    L = h.lienzo(); [L.d(x + d * cos(a), y + d * sin(a) + 14 * k * k, R[4 if k < .4 else 3 if k < .7 else 2], z, z, True) for i in range(n) for a, d, z in ((TAU * al(i, sem), r * (.2 + .9 * k ** .6) * (.5 + .6 * al(i, sem + 1)), 2 if al(i, sem + 2) > k else 1),) if k < .95]; h.lienzo(L)
def fuegazo(h, x, y, r, k, sem=0, R=FUEGUITO, humo=True, cortes=(.16, .42, .74, 1.04), brilla=True):
    """Explosión: fogonazo, bola de fuego que se abre en pedazos y humo que queda."""
    if not 0 <= k < 1: return
    e = r * (.42 + .58 * min(1, k * 2.6) ** .6); u = max(0, (k - .3) / .7)
    if humo and k > .16: humo_(h, [(x + .38 * e * cos(a), y + .38 * e * sin(a), e * .62, .1 + .9 * max(0, (k - .16) / .84) ** 1.1) for i in range(5) for a in (TAU * i / 5 + sem,)], HOLLIN, alfa=225)
    if k < .78:
        c = Campo(h); v = 1 - (k / .78) ** 2.2; c.bola(x, y, e * (.74 - .5 * u), 1.3 * v + .1)
        for i in range(8): a = TAU * (i + .6 * al(i, sem)) / 8 + sem; d = e * (.3 + .42 * k) * (.8 + .4 * al(i, sem + 3)); c.bola(x + d * cos(a), y + d * sin(a) - r * .15 * k, e * (.42 + .16 * al(i, sem + 1)) * (.4 + .6 * v), 1.02 * v + .06); k < .34 and c.lengua(x + d * cos(a), y + d * sin(a), cos(a), sin(a), e * (.62 + .3 * al(i, sem + 2)), e * .2, 1.05)
        h.calor(c, R, cortes, brilla=brilla)
def embiste_robot(k, r=BARRE):
    """Diez puños cohete salen para todos lados y explotan en el borde."""
    h = Hoja(r, 8); n = 10; f = min(1, k / .58) ** .8; d = 30 + (r - 56) * f; u = max(0, (k - .56) / .44); humo_(h, [(*pol(18 + (d - 34) * z, TAU * i / n), 8 + 5 * z, .2 + k * 1.2 - .4 * z) for i in range(n) for z in (.15, .5, .85) if z <= f + .1], HOLLIN, alfa=190); L = h.lienzo(); g = 3.4 * (1 - k) + .5; L.p(LED, [C(pol(r * (.3 + .68 * min(1, k * 1.3) ** .7), TAU * j / 48), pol(r * (.3 + .68 * min(1, k * 1.3) ** .7), TAU * (j + 1) / 48), g / 2) for j in range(48) if al(j // 2, 4) > (k - .5) * 2], linea=False, tono=3, brilla=True, corte=.4); h.lienzo(L)
    if u < .16: L = h.lienzo(); [puno(L, espejo(*pol(d - 6, a), a, .95), .95, k * 3 + i * .2, 1 + i % 2, 1.1) for i in range(n) for a in (TAU * i / n,)]; h.lienzo(L.contorno())
    if u > 0: [(fuegazo(h, *pol(d + 2, TAU * i / n), 27, u, i), chisporroteo(h, *pol(d + 2, TAU * i / n), 30, u, 5, sem=i * 3)) for i in range(n)]
    return h


# ═══ Clavos: las trampas ═══
ROCA = R5('14101c 40384a 746a7c a69cac dad2d8'); MECHA = R5('2a160c 6e4420 b88a50 e4c48c fff0d0')
def piedra(L, x, y, r, sem=0, R=ROCA, ap=.72, n=7): L.p(R, P(*[V(x, y) + pol(r * (.78 + .36 * al(i, sem)), TAU * (i + .5 * al(i, sem + 1)) / n) * V(1, ap) for i in range(n)]), R=r * .8, luz=.05)
def rajas(L, x, y, r, n, sem=0, R=ROCA, g=1.5, ap=.42, alfa=200):
    """Rajaduras cortas en el piso."""
    for i in range(n): a = TAU * (i + .5 * al(i, sem)) / n; m = V(x, y) + pol(r * .55, a + .3 * (al(i, sem + 1) - .5)) * V(1, ap); L.p(R, T([(x, y), m, V(x, y) + pol(r * (.85 + .3 * al(i, sem + 2)), a + .5 * (al(i, sem + 3) - .5)) * V(1, ap)], g, .4), tono=0, linea=False, alfa=alfa)
def clavada(L, x, y, a, e, nv, t=None, runas=0., hunde=None):
    """Espada clavada en el piso en (x, y), con la empuñadura arriba. a: cuánto se inclina."""
    u = {1: 15, 2: 24, 3: 34}[nv] if hunde is None else hunde; d = pol(1, pi / 2 + a); c = V(x, y) - d * u * e; espada(L, recto(*c, pi / 2 + a, e), e, nv, t, runas)
def monton(L, x, y, w, sem=0, R=ROCA):
    """Montoncito de piedras que tapa la punta de lo que está clavado."""
    for i, (dx, dy, r) in enumerate(((-.62, .1, .42), (.64, .16, .4), (-.2, .3, .5), (.26, .36, .44))): piedra(L, x + w * dx, y + w * dy * .6, w * r, sem + i * 3, R)
def trampa_espada(t, nv):
    """Una espada clavada en el piso; en el nivel 3 son tres cruzadas y en el 6 es la espada en la piedra."""
    h = Hoja({1: 26, 2: 34, 3: 50}[nv], 6); w = sin(TAU * t); L = h.lienzo(); b = (t * 1.6) % 1.6
    if nv == 1: rajas(L, 0, 14, 21, 6, 2); clavada(L, 0, 14, .06 + .012 * w, 1.06, 1, b, hunde=18); monton(L, 0, 13, 11)
    elif nv == 2:
        rajas(L, 0, 19, 31, 8, 4); [clavada(L, s * 13, 17, s * .48, .8, 1, (b + .2 * s) % 1.6, hunde=14) for s in (-1, 1)]; clavada(L, 0, 21, -.02, .84, 2, b, t); monton(L, 0, 20, 17, 2); [piedra(L, s * 19, 20, 4.4, s + 4) for s in (-1, 1)]
    else:
        M = h.lienzo()
        for i in range(9): a = -pi / 2 + (i - 4) * .27 + .04 * w; l = 41 + 5 * sin(TAU * (t + i * .37)) - 1.6 * abs(i - 4); M.p(DORADO, P(pol(12, a - .1, (0, -8)), pol(l, a - .05, (0, -8)), pol(l, a + .05, (0, -8)), pol(12, a + .1, (0, -8))), tono=3, linea=False, alfa=62 if i % 2 else 92)
        h.lienzo(M); rajas(L, 0, 31, 38, 9, 7); clavada(L, 0, 17, 0, .74, 3, b, t, hunde=30)
        c = [(-28, 33), (-31, 25), (-24, 16), (-13, 11), (-4, 13), (7, 10), (19, 12), (28, 20), (31, 30), (24, 37), (-18, 39)]; L.p(ROCA, P(*c), R=16, luz=.05); L.p(ROCA, P((-24, 16), (-13, 11), (-4, 13), (7, 10), (19, 12), (11, 18), (-8, 20)), tono=3, linea=False, dentro=ROCA); L.p(ROCA, [C((-8, 20), (-11, 38), .8), C((11, 18), (15, 37), .8), C((-24, 16), (-8, 20), .6), C((19, 12), (11, 18), .6)], tono=1, linea=False, dentro=ROCA)
        L.p(INK, P((-7, 13.4), (7, 13), (4, 17), (-4, 17)), tono=0, linea=False); [L.p(RUNA, [C((x - 1.6, y - 2.4), (x + 1.6, y + 2), .8), C((x + 1.6, y - 2.4), (x - .4, y), .7)], tono=3 if (i + int(t * 4)) % 4 else 4, linea=False, brilla=True, corte=.36) for i, (x, y) in enumerate(((-18, 26), (-2, 27), (6, 29), (21, 25)))]
        [L.p(HOJA_, E(x, y, r, r * .6), R=r, luz=.05) for x, y, r in ((-26, 34, 5), (-19, 37, 4), (27, 34, 4.6))]; [L.p(DORADO, estrella(x, y, 3.2 * z + .3, .8 * z + .2, 4), tono=4, linea=False, brilla=True) for i, (x, y) in enumerate(((-15, -22), (16, -30), (20, -8), (-18, -2))) for z in (max(0, sin(TAU * (t + i * .27))),) if z > .1]
    h.lienzo(L.contorno()); return h
HOJA_ = R5('0a2010 1e5a2a 3c9a40 86d45c d8f8a0')
def abrojo(L, x, y, r, a=0., R=ACERO_):
    """Abrojo de cuatro puntas: tres que apoyan y una que apunta para arriba."""
    for b, l in ((a + .5, .9), (a + pi - .5, .9), (a + pi / 2 + .1, .62), (a - pi / 2, 1.1)): d = pol(1, b); m = V(-d[1], d[0]); o = V(x, y); L.p(R, P(*[q for q in (o + m * r * .3, o + d * r * l, o - m * r * .3)]), R=r * .4, luz=.06 if b < a else -.02)
    L.p(R, E(x, y, r * .3), R=r * .3, luz=.08)
def bomba_humo(L, x, y, r, t, marca=1, R=NEGRO):
    """Bomba de humo redonda con la mecha prendida."""
    L.p(R, E(x, y, r), R=r, luz=.06); L.p(R, E(x - r * .36, y - r * .42, r * .26, r * .17), tono=4, linea=False, dentro=R); L.p(LACA, [C((x - r, y + r * .1), (x + r, y + r * .1), r * .16)], R=r * .3, linea=False, dentro=R) if marca < 2 else tomoe(L, (x + r * .04, y + r * .12), r * .6, -TAU / 3 * t, LACA, MARFIL, tf=3, tr=2)
    L.p(CUERO, P((x + r * .22, y - r * 1.16), (x + r * .72, y - r * .96), (x + r * .62, y - r * .7), (x + r * .12, y - r * .84)), R=2); f = [V(x + r * .46, y - r * 1.05), V(x + r * .62, y - r * 1.5), V(x + r * 1.02, y - r * 1.6), V(x + r * 1.3, y - r * 1.34)]; L.p(MECHA, T(f, 1.3, 1.1), R=1.2)
    z = 1 + .3 * sin(TAU * t * 2); L.p(FUEGUITO, estrella(*f[-1], r * .5 * z, r * .2, 5, t * 2), tono=2, brilla=True); L.p(FUEGUITO, E(*f[-1], r * .18), tono=4, linea=False, brilla=True)
def daruma(L, x, y, e, t):
    """Daruma enojado, con su vincha y pinchos alrededor: unos 62 px de alto con e = 1."""
    w = lambda f: sin(TAU * (t + f)); q = recto(x, y, .05 * w(0), e); g = lambda r: r * e; E_ = lambda u, v, a, b: B(*[q(u + a * cos(c), v + b * sin(c)) for c in np.linspace(0, TAU, 9)[:-1]], n=3)
    for i in range(9): a = pi * (i + .5) / 9; d = pol(1, a) * V(1, .5); p = V(0, 15) + d * 23; m = V(-d[1], d[0]) * 4.4; L.p(ACERO_, P(q(*(p - m)), q(*(p + d * (13 if i % 2 else 9) + V(0, 1))), q(*(p + m))), R=g(3), luz=.05)
    cinta(L, q(-20, -18), pi + .24, g(20), t, MARFIL, g(2.4), g(3)); cinta(L, q(-20, -16), pi - .2, g(15), t + .3, MARFIL, g(2.2), g(3))
    L.p(LACA, B(q(-16, -25), q(0, -32), q(16, -25), q(25, -4), q(25, 12), q(15, 23), q(0, 25), q(-15, 23), q(-25, 12), q(-25, -4), n=4), R=g(24), luz=.06); [L.p(DORADO, T([q(s * 23, 6), q(s * 15, 11), q(s * 10, 17), q(s * 13, 20), q(s * 16, 17)], g(1.3), g(.8)), tono=3, linea=False, dentro=LACA) for s in (-1, 1)]; L.p(DORADO, [C(q(0, 14), q(0, 23), g(1.3)), C(q(-4, 17), q(4, 17), g(1.1)), C(q(-3, 21), q(3, 21), g(1.1))], tono=3, linea=False, dentro=LACA)
    L.p(MARFIL, E_(1, -5, 19, 14.6), R=g(13), luz=.05)
    for s in (-1, 1):
        L.p(MARFIL, E(*q(1 + s * 8, -6), g(6.4)), tono=4); L.p(LACA, E(*q(1 + s * 7.2, -5.4), g(3.9)), tono=2, linea=False, brilla=True); L.p(INK, E(*q(1 + s * 7, -5.4), g(2.1)), tono=0, linea=False); L.p(MARFIL, E(*q(1 + s * 7 - 1.4, -7), g(.9)), tono=4, linea=False, corte=.35)
        L.p(NEGRO, P(q(1 + s * 1.4, -7.4), q(1 + s * 9, -14.4), q(1 + s * 18, -13.6), q(1 + s * 15, -9.6), q(1 + s * 8, -10)), R=g(2.6), luz=.04); L.p(NEGRO, T([q(1 + s * 3, 3), q(1 + s * 10, 2), q(1 + s * 16, 4), q(1 + s * 17, 0)], g(1.9), g(.9)), tono=1, linea=False)
    L.p(LACA, P(q(-1.4, -3), q(3.4, -3), q(5, 1.4), q(-3, 1.4)), R=g(3), luz=.06); L.p(INK, P(q(-7, 4.4), q(9, 4.4), q(6, 9.6), q(-4, 9.6)), tono=0, linea=False); [L.p(MARFIL, P(q(u - 1.5, 4.4), q(u + 1.5, 4.4), q(u, 8)), tono=4, linea=False, corte=.4) for u in (-4, 1, 6)]
    L.p(MARFIL, P(q(-21.4, -20), q(0, -26.4), q(21.4, -20), q(22.6, -14), q(0, -20.4), q(-22.6, -14)), R=g(4), luz=.04); L.p(LACA, E(*q(0, -23.2), g(3)), tono=2, linea=False)
def trampa_ninja(t, nv):
    """Una bomba de humo con abrojos; en el nivel 3 es más grande, con estrellas clavadas, y en el 6 es un daruma enojado lleno de pinchos."""
    h = Hoja({1: 27, 2: 35, 3: 42}[nv], 6); w = sin(TAU * t); L = h.lienzo()
    if nv == 1: abrojo(L, -15, 6, 9.6, .1); bomba_humo(L, -1, -1, 12, t); abrojo(L, 15, 9, 9.6, -.15); abrojo(L, -4, 14, 9, .06)
    elif nv == 2:
        for x, y, a in ((-22, -4, .4), (23, 0, .1)): estrella4(L, 11, a) if False else [punta_sh(L, a + i * pi / 2, 5, 12, .74, ACERO_, (x, y)) for i in range(4)]; L.p(LACA, E(x, y, 3), R=3); L.p(INK, E(x, y, 1.2), tono=0, linea=False)
        bomba_humo(L, 0, -2, 17.6, t, 2); [abrojo(L, x, y, 10.6, a) for x, y, a in ((-20, 15, .1), (20, 17, -.12), (0, 21, .04))]
    else: daruma(L, 2, 0, 1.06, t)
    h.lienzo(L.contorno()); return h
def rayas_peligro(L, pts, R=NARAN, paso_=5.4, e=1., o=(0, 0)):
    """Franja amarilla y negra de peligro dentro de pts."""
    L.p(DORADO, P(*pts), R=4, luz=.02); xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; y0, y1 = min(ys) - 1, max(ys) + 1; n = int((max(xs) - min(xs)) / paso_) + 3; [L.p(INK, P((x, y1), (x + paso_ * .5, y1), (x + paso_ * .5 + (y1 - y0) * .7, y0), (x + (y1 - y0) * .7, y0)), tono=0, linea=False, dentro=DORADO) for i in range(-2, n) for x in (min(xs) + i * paso_,)]
def pata(L, a, r, t, f, e, R=CHAPA, alto=13, y0=0., ap=.5, pie=NARAN):
    """Pata de araña robot hacia el ángulo a, con la rodilla arriba; da un pasito cuando le toca."""
    u = max(0, sin(TAU * (t + f))); c = V(0, y0) + pol(9 * e, a) * V(1, ap); p = V(0, y0 + 8 * e) + pol(r * e, a) * V(1, ap) - V(0, 4 * u * e); k = V(*(c + (p - c) * .5)) - V(0, alto * e); lu = .05 if sin(a) > 0 else -.08
    L.p(R, C(c, k, 2.9 * e, 2.5 * e), R=2.6 * e, luz=lu); L.p(R, C(k, p, 2.6 * e, 1.1 * e), R=2.4 * e, luz=lu); L.p(pie, E(*k, 3.1 * e), R=3 * e, luz=lu)
def arania(L, x, y, e, t, nv=1):
    """Araña robot de un solo ojo. nv 2: más grande, con cañones y seis patas de tanque."""
    w = lambda f: sin(TAU * (t + f)); g = lambda r: r * e; b = 1.2 * w(.2); M = lambda u, v: V(x + u * e, y + (v + b) * e); A = [-.3, -.95, pi + .95, pi + .3, .2, .8, pi - .8, pi - .2]
    D = V(x, y)
    def pt(a, f): u = max(0, sin(TAU * (t + f))); c = D + pol(g(10), a) * V(1, .5); p = D + V(0, g(10)) + pol(g(28 if nv < 2 else 34), a) * V(1, .5) - V(0, g(5) * u); k = c + (p - c) * .6 - V(0, g(13 if sin(a) < 0 else 10)); lu = .05 if sin(a) > 0 else -.1; L.p(CHAPA, C(c, k, g(3), g(2.6)), R=g(2.6), luz=lu); L.p(CHAPA, C(k, p, g(2.8), g(1)), R=g(2.4), luz=lu); L.p(NARAN, E(*k, g(3.2)), R=g(3), luz=lu)
    [pt(a, .5 * (i % 2)) for i, a in enumerate(A[:4])]; [pt(a, .5 * (i % 2) + .25) for i, a in enumerate(A[4:])]
    if nv < 2:
        L.p(NARAN, B(M(-15, 2), M(-11, -9), M(0, -13), M(11, -9), M(15, 2), M(9, 9), M(-9, 9), n=4), R=g(12), luz=.05); L.p(CHAPA, C(M(-14, 3), M(14, 3), g(1.7)), R=g(1.8), linea=False, dentro=NARAN); L.p(CHAPA, C(M(4, -12), M(7, -20), g(1)), R=g(1)); L.p(ALERTA, E(*M(7, -21), g(2)), tono=3 if t < .5 else 1, brilla=t < .5); L.p(CHAPA, E(*M(0, -2), g(8)), R=g(6), luz=.04); L.p(ALERTA, E(*M(0, -2), g(5.8)), R=g(5.6), luz=.08, brilla=True); L.p(ALERTA, E(*M(1.4 * w(0) + .6, -2.4), g(2.6)), tono=4, linea=False, brilla=True); L.p(INK, E(*M(1.4 * w(0) + 1, -2.2), g(1.2)), tono=0, linea=False)
    else:
        L.p(CHAPA, B(M(-19, 2), M(-15, -7), M(0, -10), M(15, -7), M(19, 2), M(12, 11), M(-12, 11), n=4), R=g(12), luz=.02); rayas_peligro(L, [M(-16.6, 2), M(16.6, 2), M(14, 7), M(-14, 7)], paso_=g(6.2))
        r_ = g(2.4) * max(0, w(.1)) ** 3
        for s in (-1, 1): a = V(x + s * g(13), y + g(-15 + b)); L.p(CHAPA, C(a, a + V(s * g(12) - s * r_, -g(11) + r_), g(3.8), g(3.4)), R=g(3.6), luz=.04); L.p(CHAPA, C(a + V(s * g(11) - s * r_, -g(10) + r_), a + V(s * g(14) - s * r_, -g(13) + r_), g(4.8)), R=g(4), luz=.06); L.p(INK, E(*(a + V(s * g(14.6) - s * r_, -g(13.6) + r_)), g(2.4)), tono=0, linea=False)
        L.p(NARAN, B(M(-15, -6), M(-12, -18), M(0, -24), M(12, -18), M(15, -6), M(0, -2), n=4), R=g(13), luz=.06); [L.p(CHAPA, E(*M(u, v), g(1)), tono=1, linea=False) for u, v in ((-10, -16), (10, -16), (-4, -21), (4, -21))]; L.p(CHAPA, E(*M(0, -11), g(8.6)), R=g(6), luz=.04); L.p(ALERTA, E(*M(0, -11), g(6.4)), R=g(6), luz=.08, brilla=True); L.p(ALERTA, E(*M(1.8 * w(0) + .6, -11.4), g(2.9)), tono=4, linea=False, brilla=True); L.p(INK, E(*M(1.8 * w(0) + 1, -11.2), g(1.4)), tono=0, linea=False); L.p(NARAN, P(M(-9, -19), M(9, -19), M(5, -14.6), M(-5, -14.6)), R=g(3), luz=.02)
def trampa_robot(t, nv):
    """Una mina con luz roja; en el nivel 3 es una araña robot y en el 6, un tanque araña con dos cañones."""
    h = Hoja({1: 27, 2: 38, 3: 44}[nv], 6); L = h.lienzo()
    if nv == 1:
        on = t < .5; [L.p(CHAPA, [C(pol(13, a) * V(1, .6) + V(0, 4), pol(23, a) * V(1, .6) + V(0, 7), 3, 2)], R=2.6, luz=.03) for a in (-2.5, -.64, .5, pi - .5, pi / 2)]; L.p(CHAPA, E(0, 7, 21, 12.6), R=10, luz=-.04); rayas_peligro(L, [V(0, 4) + pol(1, a) * V(19.4, 11.6) for a in np.linspace(0, TAU, 25)[:-1]]); L.p(CHAPA, B((-12, 0), (-10, -8), (0, -12), (10, -8), (12, 0), (0, 6), n=4), R=10, luz=.05); [L.p(CHAPA, E(x, y, 1.1), tono=1, linea=False) for x, y in ((-8, -1), (8, -1), (0, 2.6))]
        L.p(CHAPA, E(0, -6.4, 6.6, 5), R=4, luz=.02); L.p(ALERTA, E(0, -8.4, 5, 5), R=5, luz=.1 if on else -.16, brilla=on); on and L.p(ALERTA, E(-1, -10, 2, 1.6), tono=4, linea=False, brilla=True)
    else: arania(L, 0, {2: 2, 3: 7}[nv], {2: 1, 3: 1.04}[nv], t, nv - 1)
    h.lienzo(L.contorno()); return h


# ═══ Clavos: el estallido, la metralla y la trampa chica ═══
ESTALLA = 90  # hasta dónde llega el estallido
def brota(L, x, y, an, l, w, f, sem=0, R=ACERO_, runa=False):
    """Hoja de espada que sale del piso en (x, y), inclinada `an` desde la vertical. f: cuánto asoma."""
    if f < .06: return
    d = pol(1, -pi / 2 + an); L.p(INK, E(x, y, w * 1.5, w * .7), tono=0, linea=False, alfa=210); q = lambda u, v: V(x, y) + d * u + V(-d[1], d[0]) * v; filo(L, q, 0, max(w * 1.5, l * f), w, R, punta=min(2.4, l * f / w * .8 + .3), canal=l * f > w * 4)
    if runa and l * f > 24: [L.p(RUNA, C(q(u, -w * .3), q(u + 1.6, w * .3), .6), tono=3, linea=False, brilla=True, corte=.36) for u in np.arange(8, l * f - 10, 5)]
    for i, s_ in enumerate((-1, 1)): piedra(L, x + s_ * w * 1.1, y + w * .35, w * .62, sem + i)
def golpe_espada(k, nv):
    """Una corona de espadas que brotan del piso y se vuelven a hundir; en el nivel 6 sale una gigante en el medio."""
    r = {1: 90, 2: 96, 3: 102}[nv]; h = Hoja(r, 8); L = h.lienzo(); g = 4.4 * (1 - k) + .5; d = r * (.25 + .72 * min(1, k * 1.5) ** .6); ap = .8
    L.p(RUNA, [C(pol(d, TAU * j / 44) * V(1, ap) + V(0, 8), pol(d, TAU * (j + 1) / 44) * V(1, ap) + V(0, 8), g / 2) for j in range(44) if al(j // 2, nv) > (k - .35) * 1.9], linea=False, tono=3, brilla=True, corte=.4); h.lienzo(L); L = h.lienzo(); rajas(L, 0, 8, r * .8 * min(1, .4 + k * 2), 11, nv, g=2.6 * (1 - .6 * k), ap=ap, alfa=int(210 * (1 - .75 * max(0, (k - .6) / .4)))); h.lienzo(L)
    polvo_ = [(*(pol(r * (.34 + .3 * (i % 2)), TAU * i / 12 + .2) * V(1, ap) + V(0, 10)), 17, .1 + k * .95) for i in range(12)]; humo_(h, polvo_, [ROCA[1], ROCA[1], ROCA[2], ROCA[3], ROCA[4]], alfa=150)
    L = h.lienzo(); H = []
    for n, z, l, w, e0 in {1: ((7, .3, 36, 4.4, 0), (11, .74, 32, 4, .1)), 2: ((7, .32, 42, 4.8, 0), (13, .76, 38, 4.4, .1)), 3: ((8, .42, 42, 4.8, .06), (15, .8, 40, 4.4, .14))}[nv]:
        for i in range(n): a = TAU * (i + .5 * (z > .5)) / n + .2; f = max(0, min(1, (k - e0) * 6)) * (1 - max(0, (k - .56 - e0) / .3) ** 2); H.append((r * z * sin(a) * ap + 12, r * z * cos(a), .5 * cos(a) * (.5 + z * .5), l * (.85 + .3 * al(i, n)), w, f, i, False))
    if nv > 1: f = min(1, k * 5) * (1 - max(0, (k - .62) / .34) ** 2); H.append((18, 0, 0, 62 if nv < 3 else 92, 6.4 if nv < 3 else 10.5, f, 9, True))
    for y, x, an, l, w, f, i, ru in sorted(H): brota(L, x, y, an, l, w, max(0, f), i, runa=ru)
    h.lienzo(L.contorno())
    if nv > 2 and k < .8: L = h.lienzo(); [L.p(DORADO, estrella(x, y, z * 6 + .5, z * 1.4 + .3, 4), tono=4, linea=False, brilla=True) for i in range(8) for x, y, z in (((al(i, 2) - .5) * 70, -66 + 80 * al(i, 5) - 30 * k, max(0, sin(pi * (k * 1.6 + al(i, 7) - .4)))),) if z > .15]; h.lienzo(L)
    return h
def tajo_(L, c, a, l, g, k, R=SEDA, comba=.16):
    """Tajo recto apenas curvo que aparece de punta a punta y se afina: k de 0 a 1."""
    if not 0 < k < 1: return
    s1 = min(1, k * 3.4); s0 = max(0, (k - .5) / .5) ** 1.4; q = recto(*c, a, l); m = 12; ps = [(q(u - .5, comba * (1 - (2 * u - 1) ** 2) - comba * .6), max(0, sin(pi * u)) ** .7) for u in [s0 + (s1 - s0) * j / m for j in range(m + 1)]]; n = V(-sin(a), cos(a)); g *= 1 - .5 * k
    for o, tn in ((1, 1), (.72, 2), (.34, 4)): L.p(R, P(*[p + n * g * z * o for p, z in ps], *[p - n * g * z * o * .8 for p, z in ps[::-1]]), linea=False, tono=tn, brilla=tn > 1)
def oni(L, x, y, e, t, k=0.):
    """Cara de demonio rojo de frente, con cuernos, colmillos y los ojos prendidos: unos 92 px de ancho con e = 1."""
    q = recto(x, y, 0, e); g = lambda r: r * e; A = .5 + .5 * sin(TAU * t); M = lambda C_, pts, **o: L.p(C_, P(*[q(*p) for p in pts]), **o)
    for s in (-1, 1):
        L.p(MARFIL, T([q(s * 17, -26), q(s * 28, -36), q(s * 36, -50), q(s * 33, -64)], g(7), g(1.4)), R=g(7), luz=.06); [L.p(MARFIL, C(q(s * (22 + 4 * i), -31 - 6 * i), q(s * (27 + 4 * i), -28 - 7 * i), g(.9)), tono=1, linea=False, dentro=MARFIL) for i in range(3)]
        for j, (u, v, l, a) in enumerate(((36, -20, 24, -.5), (40, -4, 26, -.05), (36, 14, 24, .5), (26, 28, 20, 1.))): d = pol(l + 3 * sin(TAU * (t + j * .2)), a); M(NEGRO, ((s * (u - 7), v - 7), (s * (u + d[0]), v + d[1]), (s * (u - 7), v + 9)), R=g(6), luz=.04)
    L.p(LACA, B(*[q(*p) for p in ((0, -36), (21, -33), (36, -18), (39, 2), (31, 22), (16, 36), (0, 40), (-16, 36), (-31, 22), (-39, 2), (-36, -18), (-21, -33))], n=4), R=g(26), luz=.07)
    for s in (-1, 1):
        L.p(LACA, E(*q(s * 22, 10), g(9), g(7)), R=g(8), luz=.06); M(INK, ((s * 6, -10), (s * 29, -19), (s * 31, -6), (s * 20, 1), (s * 8, -2)), tono=0, linea=False); M(DORADO, ((s * 9, -8), (s * 27, -14.6), (s * 28, -7), (s * 19, -1), (s * 10, -3)), tono=3, brilla=True, linea=False); L.p(DORADO, E(*q(s * 18, -7), g(4)), tono=4, linea=False, brilla=True); L.p(INK, E(*q(s * 17, -7), g(1.3), g(3.4)), tono=0, linea=False)
        M(NEGRO, ((s * 2, -11), (s * 14, -22), (s * 34, -29), (s * 30, -18), (s * 15, -14.6)), R=g(5), luz=.06); L.p(LACA, C(q(s * 4, -28), q(s * 9, -18), g(1.3)), tono=1, linea=False, dentro=LACA)
    M(LACA, ((-4, -8), (4, -8), (10, 6), (0, 10), (-10, 6)), R=g(7), luz=.1); [L.p(INK, E(*q(s * 4.4, 6), g(1.7), g(1.2)), tono=0, linea=False) for s in (-1, 1)]
    v = 27 + 3 * A; M(INK, ((-24, 13), (0, 15), (24, 13), (20, v), (0, v + 4), (-20, v)), tono=0); M(CARMIN, ((-10, v - 4), (0, v - 6), (10, v - 4), (7, v + 2), (-7, v + 2)), tono=2, linea=False, dentro=INK)
    for s in (-1, 1): M(MARFIL, ((s * 11, 13), (s * 19, 12), (s * 15.4, 27)), R=g(3), luz=.06); M(MARFIL, ((s * 15, v + 2), (s * 24, v), (s * 21, 10)), R=g(4), luz=.04); [M(MARFIL, ((s * u - 2.6, 14.6), (s * u + 2.6, 14.6), (s * u, 20)), R=g(2), tono=3, linea=False) for u in (2.8, 8)]
def golpe_ninja(k, nv):
    """Nube de humo con tajos que se cruzan y estrellas que salen volando; en el nivel 6 el humo toma la cara de un demonio."""
    r = {1: 90, 2: 96, 3: 102}[nv]; h = Hoja(r, 8); z = min(1, k * 3.2) ** .6; n = 9
    humo_(h, [(0, 4, r * .62, .06 + .9 * k)] + [(*(pol(r * (.2 + .42 * z), TAU * i / n + .3) * V(1, .88) + V(0, 4)), r * .36, .04 + .95 * k ** .9) for i in range(n)], alfa=238)
    L = h.lienzo(); A = {1: (.7, -.75, .05), 2: (.72, -.74, .02, 1.5), 3: (.72, -.72, .04)}[nv]
    for i, a in enumerate(A): tajo_(L, pol(5, i * 2.1) + V(0, 4), a, r * 1.84, 5.4 + nv * .8, (k - .07 * i) / .62)
    h.lienzo(L)
    if nv > 2 and k < .92: f = min(1, .35 + k * 4); L = h.lienzo(); oni(L, 0, 8 - 6 * k, .96 * f, k * 2); d = _con(h, L); pega(h, deshace(d, max(0, (k - .6) / .32)) if k > .6 else d)
    L = h.lienzo(); N = {1: 6, 2: 8, 3: 10}[nv]
    for i in range(N):  # estrellas que salen
        a = TAU * (i + .25) / N; dd = r * (.16 + .74 * min(1, k * 1.9) ** .7); k < .6 and estrella4_en(L, pol(dd, a) * V(1, .94), 9.6 if nv < 3 else 10.6, k * 9 + i)
    h.lienzo(L.contorno()); return h
def estrella4_en(L, o, r, a, R=ACERO_): [punta_sh(L, a + i * pi / 2, r * .42, r, .74, R, o) for i in range(4)]; L.p(NEGRO, E(*o, r * .28), R=3); L.p(LACA, E(*o, r * .14), tono=2, linea=False)
def rayito(L, a, b, g, sem, R=LED, n=6, amp=7):
    """Rayo quebrado de a hasta b."""
    a, b = V(*a), V(*b); d = b - a; m = V(-d[1], d[0]) / max(1, np.hypot(*d)); p = [a + d * j / n + m * amp * (al(j, sem) - .5) * 2 * (0 < j < n) for j in range(n + 1)]; L.p(R, T(p, g, g * .5), linea=False, tono=2, brilla=True); L.p(R, T(p, g * .45, .3), linea=False, tono=4, brilla=True)
def hongo(h, k):
    """Nube en forma de hongo: sube, se abre y se va en humo."""
    u = min(1, .2 + k * 2.2) ** .7; v = 1 - max(0, (k - .34) / .5) ** 1.5; y = 6 - 50 * u; S = lambda f: [(0, y - 12 * u, 33), (-21 * u, y - 3, 27), (21 * u, y - 3, 27), (-38 * u, y + 7, 17), (38 * u, y + 7, 17), (0, y + 8, 22), (-15 * u, 43, 16), (15 * u, 43, 16), (-33 * u, 46, 13), (33 * u, 46, 13), (-48 * u, 49, 8), (48 * u, 49, 8)]
    if k > .22: humo_(h, [(x * 1.06, y_ - 2, z * 1.16 * (.5 + .5 * u), max(.02, (k - .22) / .8)) for x, y_, z in S(0) + [(0, lerp(y, 42, a), 13) for a in (.4, .6, .8)]], HOLLIN, alfa=235)
    if v > .06:
        c = Campo(h); z_ = (.55 + .45 * u) * (.5 + .5 * v)
        for i, (x, y_, z) in enumerate(S(0)): c.bola(x, y_, z * z_ * (1 + .05 * sin(9 * k * TAU + i)), .92 * v + .06); k < .3 and i < 5 and c.lengua(x, y_, x * .02 + .3 * (al(i, 3) - .5), -1, z * 1.1 * z_, z * .3, .9)
        [c.trazo([(0, lerp(y + 10, 44, a)), (1.4 * sin(9 * a + 30 * k), lerp(y + 10, 44, a + .2))], (14 + 7 * abs(a - .4)) * z_, .9 * v + .06) for a in (0, .2, .4, .6, .8)]
        h.calor(c, FUEGUITO, (.14, .46, .8, 1.06), brilla=k < .16)
        if .16 < k < .62: L = h.lienzo(); L.p(FUEGUITO, [C(V(29 * u * cos(a), y + 21 + 6 * sin(a)), V(29 * u * cos(a + .22), y + 21 + 6 * sin(a + .22)), 2.2 * v) for a in np.arange(.1, pi - .2, .2)], linea=False, tono=4, brilla=True); h.lienzo(L)
def golpe_robot(k, nv):
    """Bola de fuego con una onda eléctrica y piezas que vuelan; en el nivel 6 es un hongo."""
    r = {1: 90, 2: 96, 3: 102}[nv]; h = Hoja(r, 8); g = 5 * (1 - k) + .6; L = h.lienzo()
    for j_, z in enumerate((1,) if nv < 2 else (1, .7)): d = r * z * (.22 + .76 * min(1, k * 1.35) ** .6); L.p(LED, [C(pol(d, TAU * j / 48), pol(d, TAU * (j + 1) / 48), g / 2 * z) for j in range(48) if al(j // 2, 5 + j_) > (k - .4) * 1.9], linea=False, tono=3, brilla=True, corte=.4)
    h.lienzo(L); M = {1: 7, 2: 9, 3: 9}[nv]
    if nv < 3: fuegazo(h, 0, 0, r * .74, k, 1, cortes=(.16, .44, .84, 1.24), brilla=k < .2)
    else: hongo(h, k)
    L = h.lienzo()
    for i in range(M):  # piezas que vuelan
        a = TAU * (i + .5 * al(i, 3)) / M + .3; d = r * (.2 + .7 * min(1, k * 1.5) ** .7); p = pol(d, a) * V(1, .92) - V(0, 20 * sin(pi * min(1, k * 1.3)) * (i % 2)); k < .82 and (tuerca(L, p, 7 - 2 * k, k * 12 + i) if i % 2 else engranaje(L, p, 7.6 - 2 * k, k * 9 + i))
    h.lienzo(L.contorno()); L = h.lienzo()
    for i in range({1: 4, 2: 6, 3: 7}[nv]): a = TAU * i / {1: 4, 2: 6, 3: 7}[nv] + .5 + 2.4 * int(k * 8) * .3; .04 < k < .7 and rayito(L, pol(r * .34, a), pol(r * (.62 + .32 * al(i, int(k * 9))), a + .2), 2.4 * (1 - .5 * k), i + int(k * 9) * 7)
    h.lienzo(L); chisporroteo(h, 0, 0, r * .92, k, 10 + 4 * nv, sem=nv); return h
def engranaje(L, o, r, a, R=NARAN, n=7): L.p(R, [P(*[pol(r * z, a + TAU * (i + u) / n, o) for i in range(n) for u, z in ((0, .74), (.14, 1), (.42, 1), (.56, .74))]), ('-', E(*o, r * .3))], R=r * .5, luz=.05)
def tornillo(L, q, e):
    """Tornillo de 24 px que vuela de punta."""
    L.p(CHAPA, P(q(-6, -2.4), q(7, -2.2), q(13, 0), q(7, 2.2), q(-6, 2.4)), R=3 * e, luz=.06); [L.p(CHAPA, C(q(u - 1, -2.6), q(u + 1, 2.6), .7 * e), tono=1, linea=False, dentro=CHAPA) for u in (-3, 0, 3, 6)]; L.p(NARAN, P(q(-11, -4), q(-8, -5), q(-5.6, -4.4), q(-5.6, 4.4), q(-8, 5), q(-11, 4)), R=4 * e, luz=.05)
def metralla_espada(t): h = Hoja(22, 4); rafaga(h, t, -4, 18, 3.4, 2, RUNA, .9); L = h.lienzo(); espada(L, recto(3, 0, 0, .56), .56, 1, t * 1.4); h.lienzo(L.contorno()); return h
def metralla_ninja(t): h = Hoja(22, 4); rafaga(h, t, -4, 18, 4, 2, SEDA, .9); L = h.lienzo(); estrella4_en(L, (4, 0), 10, TAU / 4 * t); h.lienzo(L.contorno()); return h
def metralla_robot(t): h = Hoja(22, 4); rafaga(h, t, -6, 15, 2.6, 2, FUEGUITO, 1); L = h.lienzo(); tornillo(L, recto(3, 0, .12 * sin(TAU * t), .96), .96); h.lienzo(L.contorno()); return h
def rearma_espada(t): h = Hoja(20, 5); L = h.lienzo(); rajas(L, 0, 11, 15, 5, 9); clavada(L, 0, 11, .1, .78, 1, (t * 1.6) % 1.6, hunde=16); monton(L, 0, 11, 9, 5); h.lienzo(L.contorno()); return h
def rearma_ninja(t): h = Hoja(25, 5); L = h.lienzo(); cinta(L, (-1, -6), pi + .5, 19, t, SEDA, 2.2, 2.8); abrojo(L, 0, 3.6, 20.5, .05 + .03 * sin(TAU * t)); L.p(LACA, E(0, 3.6, 2.9), tono=3 if t < .5 else 2, linea=False, brilla=True); h.lienzo(L.contorno()); return h
def rearma_robot(t): h = Hoja(22, 5); L = h.lienzo(); arania(L, 0, 2, .66, t); h.lienzo(L.contorno()); return h


# ─── Láminas ───
for asp, vuela in (('espadas', vuela_espada), ('ninja', vuela_ninja), ('robots', vuela_robot)):
    for nv, s in NV.items(): anota(f'cuchillas_metal-{asp}{s}', ya(vuela, nv), 8 if asp == 'robots' or nv > 2 else 6 if asp == 'espadas' or nv > 1 else 4, dict(espadas=14, ninja=17, robots=22)[asp], lum=.16)
for asp, orbita, vuelve, embiste in (('espadas', orbita_espada, vuelve_espada, embiste_espada), ('ninja', orbita_ninja, vuelve_ninja, embiste_ninja), ('robots', orbita_robot, vuelve_robot, embiste_robot)):
    f = f'escudo_metal-{asp}'
    for nv, s in NV.items(): anota(f + s, ya(orbita, nv), 8, 9 if asp == 'espadas' else 12, **({} if asp == 'espadas' else {'mira': {1: .3, 2: .3, 3: .16}[nv]} if asp == 'ninja' else {'rumbo': True} if nv < 3 else {'mira': .45}))
    anota(f + '_bloquea', ya(vuelve), 6, 14, lum=.16); anota(f + '_embiste', ya(embiste), 11, 13.5, True, r=BARRE)
for asp, trampa, golpe, metralla, rearma in (('espadas', trampa_espada, golpe_espada, metralla_espada, rearma_espada), ('ninja', trampa_ninja, golpe_ninja, metralla_ninja, rearma_ninja), ('robots', trampa_robot, golpe_robot, metralla_robot, rearma_robot)):
    f = f'clavos-{asp}'
    for nv, s in NV.items(): anota(f + s, ya(trampa, nv), 6, 8); anota(f + s + '_golpe', ya(golpe, nv), 9 if nv < 3 else 10, 17, True)
    anota(f + '_metralla', ya(metralla), 4, 14, lum=.16); anota(f + '_rearma', ya(rearma), 6, 8)
