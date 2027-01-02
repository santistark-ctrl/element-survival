"""Aspectos de la Proyección espiritual, el Lamento y el Coro de almas: Cuervos, Día de muertos y Piratas. Qué lámina
lleva cada dibujo está al final.

Lo que vuela mira a la derecha y q(u, v) lo lleva a su lugar. t = fase del ciclo 0..1; k = avance 0..1."""
from aspectos import *
from aspectos_agua import recto, ya
from aspectos_hielo import lado_, deshace, pega, fuego_fatuo, llamita
from aspectos_rayo import tira, aro_
from aspectos_oscuridad import red, tenue
from aspectos_metal import espejo

ALMA = R5('0a1c5c 1c5ce8 46a8ff a8e2ff f2fcff')  # fuego azul de los espíritus
HUESO = R5('2a2236 8c8298 d6ced2 f6f0e8 fffdf6'); NADA = R5('05050c 12101e 241f36 4a4462 8880a0')


# ═══ Cuervos ═══
CUERVO = R5('06070f 12162c 262e50 4a5c94 a2b8ec'); PICO = R5('06060c 1a1a26 363a4c 6c7286 c4cad8'); ROJO = R5('3a0410 b41022 ff3434 ffa070 fff0c8')
def np_h(d): return max(1e-6, math.hypot(d[0], d[1]))
def rumbos(q): o = q(0, 0); return lambda d: math.atan2(*(q(*d) - o)[::-1])  # hacia dónde queda en la hoja una dirección del dibujo
def pluma(L, o, a, l, g, R=CUERVO, luz=0., filo=True, tp=None, P2=ALMA):
    """Pluma que nace en o y apunta hacia `a`, con el canto iluminado. tp: desde qué parte arde la punta."""
    q = recto(*o, a); s = 1 if cos(a) < 0 else -1; f = B(q(0, -g * .4), q(l * .5, -g), q(l * .86, -g * .66), q(l, s * g * .2), q(l * .84, g * .7), q(l * .45, g), q(0, g * .4), n=3); L.p(R, f, R=g * 1.3, luz=luz)
    if tp: L.p(P2, B(q(l * tp, -g * .9), q(l * .88, -g * .66), q(l * 1.04, s * g * .2), q(l * .86, g * .7), q(l * tp, g * .9), q(l * (tp + .16), 0), n=3), tono=2, linea=False, brilla=True); L.p(P2, C(q(l * (tp + .2), 0), q(l * .98, 0), g * .34), tono=3, linea=False, brilla=True, corte=.4)
    elif filo and l > 9: L.p(R, C(q(l * .12, s * g * .3), q(l * .84, s * g * .3), .45), tono=3, linea=False, corte=.42, dentro=R)
def ala(L, q, e, S_, f, l, R=CUERVO, luz=0., np=6, ns=5, lp=21., g=3.1, atras=0., tp=None, Rs=None):
    """Ala de perfil: del hombro S_ sube con f = 1 y baja con f = -1, pasando de canto por el medio. Rs: un color por pluma."""
    c = (lambda j: Rs[j % len(Rs)]) if Rs else (lambda j: R); A = rumbos(q); W_ = V(*S_) + V(5 - 3 * atras, -l * .46 * f); T_ = W_ + V(-3 - 5 * abs(f) - 6 * atras, -l * .5 * f)
    for j in range(ns): x = (j + .3) / ns; p = lerp(V(*S_), W_, x); d = V(-1, -.16 * f * x - .05); pluma(L, q(*p), A(d), (lp * .8 + 3 * x) * e, g * e, c(j + 2), luz - .08)
    for j in range(np): x = j / max(1, np - 1); p = lerp(W_, T_, x); d = lerp(V(-1, -.2 * f), V(-.42, -1.1 * f), x ** 1.2); d = d / np_h(d); m = lp * (1 + .22 * sin(pi * min(1, x * 1.1))) * (1 - .12 * x); pluma(L, q(*p), A(d), m * e, g * e, c(j), luz, True, tp)
    for j in range(ns): x = (j + .4) / ns; p = lerp(V(*S_), W_, x); pluma(L, q(*p), A(V(-1, -.3 * f - .1)), lp * .46 * e, g * .95 * e, c(j + 4), luz + .06, False)
    for j in range(np - 2): x = (j + .5) / np; p = lerp(W_, T_, x); d = lerp(V(-1, -.3 * f), V(-.5, -1 * f), x); pluma(L, q(*p), A(d), lp * .42 * e, g * .9 * e, c(j + 3), luz + .08, False)
    L.p(R, [C(q(*S_), q(*W_), 3.4 * e, 2.5 * e), C(q(*W_), q(*T_), 2.5 * e, 1.2 * e)], R=3.2 * e, luz=luz + .02)
def pico_(L, k, g, ab, R=PICO, hueso=False):
    """Pico de cuervo con la boca en (24, -6); ab: cuánto lo abre."""
    L.p(R, P(k(23, -7), k(30, -4.6 + 5.4 * ab), k(34, -2.6 + 6.4 * ab), k(25, -2 + 2 * ab), k(20, -3)), R=g(3), luz=-.04); ab > .22 and L.p(ROJO, P(k(22.4, -6.2), k(29, -5 + 3 * ab), k(23, -4 + ab)), tono=1, linea=False)
    L.p(R, B(k(22.6, -11.4), k(28, -12.4), k(34, -10), k(38.4, -4), k(32.6, -6.2), k(23.4, -5.8), n=4), R=g(3.6), luz=.02); L.p(R, C(k(25, -11), k(33.4, -9), g(.55)), tono=4 if hueso else 3, linea=False, corte=.4)
def ojo_c(L, c, e, ojo=ROJO, r=1.): L.p(NADA, E(*c, 3.2 * r * e, 2.8 * r * e), tono=0, linea=False); L.p(ojo, E(*c, 2.1 * r * e, 1.9 * r * e), tono=2, linea=False, brilla=True); L.p(ojo, E(c[0] + .6 * e, c[1] - .6 * e, .9 * r * e), tono=4, linea=False, brilla=True, corte=.36)
def cuerpo_c(L, k, e, R=CUERVO, patas=True, cola=21., tp=None):
    g = lambda r: r * e; A = rumbos(k)
    for j, a in enumerate((-.24, -.1, .04, .18, .32)): pluma(L, k(-14, 1 + (j - 2) * .9), A((-cos(a), sin(a) + .05)), g(cola - abs(j - 2) * 1.6), g(2.9), R, -.04 + .02 * j, True, tp)
    if patas: [L.p(PICO, T([k(-3 - 3 * i, 6), k(-9 - 3 * i, 9.6), k(-15 - 3 * i, 10)], g(1.3), g(.9)), R=g(1.5), luz=.05) for i in (0, 1)]
    L.p(R, B(k(-18, 2), k(-11, -4.4), k(0, -7.6), k(11, -8), k(18, -5), k(16, 3), k(8, 7.6), k(-3, 7.6), k(-12, 5), n=5), R=g(9), luz=.02); [pluma(L, k(7 + 2.2 * j, 1.6 - 1. * j), A((-.5 - .1 * j, 1)), g(7.6), g(1.9), R, .04, False) for j in range(5)]
def cabeza_c(L, k, e, ab=.3, ojo=ROJO, R=CUERVO, ojos=1):
    """Cabeza de perfil. Con tres ojos, los otros dos van en fila sobre la frente."""
    g = lambda r: r * e; L.p(R, B(k(11, -8), k(14, -13.4), k(20, -14.8), k(25.4, -11.6), k(26, -6.4), k(21, -2.6), k(14, -2), n=5), R=g(7.5), luz=.03); pico_(L, k, g, ab); ojo_c(L, k(20.6, -9.2), e, ojo)
    if ojos > 1: [ojo_c(L, k(*c), e, ojo, .72) for c in ((16.2, -12.6), (21.4, -14.2))]
def calavera_c(L, k, e, ab=.3, ojo=ROJO, c=(0, 0)):
    """Cráneo de cuervo: la máscara de hueso del nivel 3 y la cabeza del nivel 6."""
    g = lambda r: r * e; K = lambda u, v: k(u + c[0], v + c[1]); pico_(L, K, g, ab, HUESO, True); L.p(HUESO, B(K(11.4, -7), K(13.6, -14), K(20, -16.4), K(26.4, -13), K(27.6, -7), K(23.6, -4), K(17, -1.8), K(13, -3), n=5), R=g(8), luz=.06)
    L.p(NADA, B(K(17.4, -9), K(20.4, -12.4), K(24.4, -10.4), K(23.6, -6.8), K(19.4, -6), n=4), tono=0, linea=False); L.p(ojo, E(*K(21, -9.2), g(2.2)), tono=2, linea=False, brilla=True); L.p(ojo, E(*K(21.5, -9.7), g(1)), tono=4, linea=False, brilla=True, corte=.36); L.p(NADA, E(*K(28.6, -9.2), g(1.5), g(.7)), tono=0, linea=False, corte=.4); L.p(HUESO, C(K(14, -5), K(17.6, -5.6), g(.55)), tono=1, linea=False, corte=.4); L.p(HUESO, [C(K(15, -14), K(17, -11.6), g(.5)), C(K(17, -11.6), K(15.6, -9.8), g(.5))], tono=1, linea=False, corte=.4)
def cuervo(L, q, e, t, ab=.3, f=None, ojo=ROJO, R=CUERVO, patas=True, nv=1, tp=None):
    """Cuervo de perfil que vuela hacia +u: unos 66 px de la cola al pico con e = 1. ab: cuánto abre el pico; f: cómo lleva las alas (1 arriba, -1 abajo)."""
    f = cos(TAU * t) if f is None else f; b = 1.6 * f; k = lambda u, v: q(u, v + b); tp = tp or (.62 if nv > 1 else None)
    ala(L, k, e, (8, -5.4), f * .96, 31, R, -.16, 6, 4, 20, 3, .1, tp); cuerpo_c(L, k, e, R, patas, 21 if nv < 2 else 25, tp); calavera_c(L, k, e, ab, ojo) if nv > 1 else cabeza_c(L, k, e, ab, ojo, R); ala(L, k, e, (1, -3.4), f, 32, R, .04, 6, 5, 22, 3.2, 0., tp)
def garra_c(L, k, e, o, a, ab=1., R=HUESO):
    """Pata de cuervo que nace en o y apunta hacia `a`: canilla y cuatro garras que se abren."""
    g = lambda r: r * e; m = V(*o) + pol(8, a); p = m + pol(7.4, a - .5); L.p(R, [C(k(*o), k(*m), g(1.9), g(1.5)), C(k(*m), k(*p), g(1.5), g(1.4))], R=g(1.8), luz=.05)
    for i, b in enumerate((-.75, -.15, .45, 2.5)): d = pol(7.4 if i < 3 else 5, a - .5 + b * ab); L.p(R, T([k(*p), k(*(p + d * .62)), k(*(p + d + rot(d, pi / 2) * .24))], g(1.5), g(.5)), R=g(1.5), luz=.08)
CORONA_ = R5('3a1a06 a0640e eeb02a ffe474 fffbd6')
def corona(L, k, e, x, y, w=8., a=-.2):
    """Corona de oro de tres puntas apoyada en (x, y)."""
    q = lambda u, v: k(*(V(x, y) + rot((u, v), a))); L.p(CORONA_, P(q(-w, 0), q(-w * 1.15, -w * 1.05), q(-w * .5, -w * .42), q(0, -w * 1.3), q(w * .5, -w * .42), q(w * 1.15, -w * 1.05), q(w, 0)), R=w * .6 * e, luz=.1); L.p(CORONA_, C(q(-w * .9, -.6), q(w * .9, -.6), 1.2 * e), R=1.5 * e, luz=.05); [L.p(CORONA_, E(*q(u * w, v * w), 1.5 * e), tono=4, linea=False) for u, v in ((-1.12, -1.1), (0, -1.36), (1.12, -1.1))]; L.p(ROJO, E(*q(0, -w * .36), 1.5 * e), tono=2, linea=False, brilla=True)
def rey_cuervo(L, q, e, t, ab=.4, f=None):
    """Cuervo gigante de hueso con fuego azul adentro del pecho: unos 96 px de la cola al pico con e = 1."""
    f = cos(TAU * t) if f is None else f; b = 2 * f; g = lambda r: r * e; k = lambda u, v: q(u, v + b); A = rumbos(q); w = lambda x: sin(TAU * (t + x))
    ala(L, k, e, (12, -9), f * .9, 42, CUERVO, -.16, 8, 5, 27, 3.7, .1, .6)
    for j, a in enumerate((-.34, -.2, -.06, .08, .22, .36)): pluma(L, k(-22, 1 + (j - 2.5) * 1.2), A((-cos(a), sin(a) + .05 * w(j * .1))), g(31 - abs(j - 2.5) * 2.4), g(3.5), CUERVO, -.04 + .02 * j, True, .58)
    [garra_c(L, k, e, (4 - 7 * i, 11), .42 + .1 * w(.2 + i * .3) + .12 * i, .9 + .25 * w(.1)) for i in (1, 0)]
    L.p(NADA, B(k(-24, 1), k(-14, -8), k(2, -13), k(16, -11), k(20, 0), k(12, 12), k(-2, 13), k(-14, 9), n=5), R=g(10), luz=-.1)
    for z, tn in ((1, 1), (.76, 2), (.5, 3), (.26, 4)): L.p(ALMA, B(*[k(2 + x * z + 1.2 * w(i * .17), 1 + y * z) for i, (x, y) in enumerate(((-15, 3), (-9, -8), (2, -11), (13, -8), (15, 2), (8, 10), (-4, 10)))], n=4), tono=tn, linea=False, brilla=True)
    L.p(HUESO, T([k(-27, 1), k(-16, -7.4), k(-2, -11.6), k(11, -11.4), k(19, -9)], g(2.4), g(3.4)), R=g(3), luz=.06); [L.p(HUESO, E(*k(x, y), g(2.6), g(2.2)), R=g(2.4), luz=.1) for x, y in ((-20, -4.6), (-11, -9.6), (-2, -12), (7, -12))]
    for i, x in enumerate((-11, -3.4, 4.4, 12)): L.p(HUESO, T([k(x, -10 + abs(x) * .1), k(x + 5.4, -2), k(x + 4, 6), k(x - 1, 11.4 - abs(x - 2) * .24)], g(1.7), g(1.1)), R=g(1.7), luz=.06)
    L.p(HUESO, T([k(-10, 11), k(2, 13), k(13, 9)], g(1.3), g(1.8)), R=g(1.8), luz=.02)
    for j in range(6): pluma(L, k(15 + 1.6 * j, -4 - 2.6 * j), A((-.9 + .22 * j, 1)), g(10.4 - .5 * j), g(2.4), CUERVO, .05, False)
    calavera_c(L, k, e, ab, ROJO, (6, -5)); corona(L, k, e, 24.6, -20.6, 6.4, -.16)
    ala(L, k, e, (4, -7), f * .96, 44, CUERVO, .05, 8, 6, 29, 3.9, 0., .6)
def vuela_cuervo(t, nv):
    """Un cuervo; en el nivel 3 lleva una máscara de hueso y le arden las plumas, y en el 6 es el rey de los cuervos."""
    e = {1: .76, 2: .94, 3: .92}[nv]; h = Hoja({1: 40, 2: 56, 3: 74}[nv], 8); ab = .2 + .5 * (.5 + .5 * sin(TAU * t)); w = lambda x: sin(TAU * (t + x))
    if nv > 1: n = 2 * nv - 1; fuego_fatuo(h, [(-28 * e * (1.3 if nv > 2 else 1), (i - (n - 1) / 2) * 4.6 * e + 2, pi + .2 * w(i * .3), (20 + 6 * nv) * e * (1 + .2 * w(i * .37)) * (1 - .16 * abs(i - (n - 1) / 2)), 5.4 * e) for i in range(n)], ALMA)
    L = h.lienzo(); q = recto({1: 0, 2: 4, 3: 2}[nv], 2, 0, e); cuervo(L, q, e, t, ab, nv=nv) if nv < 3 else rey_cuervo(L, q, e, t, ab + .1); h.lienzo(L.contorno()); return h


def plumas_(L, k, r, n, sem=0, l=15., ap=1., sube=0., desde=0., R=CUERVO, tp=None):
    """Plumas que salen volando y giran mientras caen."""
    if k < desde: return
    k = (k - desde) / (1 - desde)
    for i in range(n): a = TAU * (i + .7 * al(i, sem)) / n; d = r * (.3 + .7 * k ** .7) * (.7 + .36 * al(i, sem + 1)); z = l * (.75 + .5 * al(i, sem + 2)) * (1 - .5 * k); z > 3 and pluma(L, pol(d, a) * V(1, ap) + V(0, -sube * sin(pi * min(1, k * .8))), a + (al(i, sem + 3) - .5) * 5 * k, z, z * .17, R, .08, True, tp if i % 2 else None)
def espanto_cuervo(t):
    """Un cuervo que le picotea la cabeza."""
    h = Hoja(25, 7); L = h.lienzo(); x = max(0, sin(TAU * t)) ** .7; q = recto(-4 + 3 * x, -6 + 5.4 * x, .1 + .62 * x, .46); cuervo(L, q, .46, t, .1 + .5 * (1 - x), .62 + .36 * cos(TAU * 2 * t)); h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(3): u = (t + i / 3) % 1; pluma(L, V(-9 + 9 * i + 3 * sin(TAU * u + i), -2 + 15 * u), 1.2 + 1.1 * sin(TAU * u + i), 6.4 * (1 - .4 * u), 1.5, CUERVO, .1, False)
    h.lienzo(L.contorno()); return h
def cuervo_frente(L, q, e, t, ab=1., mascara=True, pico=0.):
    """Cuervo de frente posado en (0, 0), con las alas abiertas hacia los costados y caídas: unos 74 px de ala a ala con e = 1."""
    g = lambda r: r * e; A = rumbos(q); w = lambda x: sin(TAU * (t + x)); b = 1.2 * w(0); k = lambda u, v: q(u, v + b)
    for j in range(5): pluma(L, k((j - 2) * 2, -8), A((.16 * (j - 2), 1)), g(20 - abs(j - 2) * 2), g(2.7), CUERVO, -.1)
    for s in (-1, 1):
        sb = .22 * w(.1) + .3 * (1 - ab); S_, W_, T_ = V(s * 7, -23), V(s * lerp(12, 25, ab), -33 - 5 * ab - 5 * sb), V(s * lerp(14, 34, ab), -24 - 9 * ab - 9 * sb)
        for j in range(4): x = (j + .4) / 4; pluma(L, k(*lerp(S_, W_, x)), A((s * (.1 + .16 * x), 1)), g(23 - 1.5 * j), g(3.1), CUERVO, -.07)
        for j in range(7): x = j / 6; pluma(L, k(*lerp(W_, T_, x)), A((s * lerp(.1, 1.15, x ** 1.3), lerp(1, .5 - .5 * sb, x))), g(27 - 4 * abs(x - .5)), g(3.3), CUERVO, .01, True, .66)
        for j in range(4): x = (j + .5) / 4; pluma(L, k(*lerp(S_, W_, x)), A((s * .2, 1)), g(11), g(2.9), CUERVO, .05, False)
        for j in range(5): x = (j + .4) / 5; pluma(L, k(*lerp(W_, T_, x)), A((s * lerp(.15, 1., x), 1)), g(11.4), g(2.9), CUERVO, .08, False)
        L.p(CUERVO, [C(k(*S_), k(*W_), g(3.6), g(2.8)), C(k(*W_), k(*T_), g(2.8), g(1.4))], R=g(3.2), luz=.1)
    L.p(CUERVO, B(k(0, -32), k(7, -28), k(9.4, -17), k(6, -6), k(0, -3.4), k(-6, -6), k(-9.4, -17), k(-7, -28)), R=g(9), luz=.02); [pluma(L, k(s * (1.5 + 2.6 * (j % 2)), -25 + 4.4 * j), A((s * .2, 1)), g(7), g(2), CUERVO, .05, False) for j in range(4) for s in (-1, 1)]
    for s in (-1, 1): [L.p(HUESO if mascara else PICO, T([q(s * 4.4, -4), q(s * (4.4 + 3 * i), -.6), q(s * (4.6 + 4.2 * i), 3.4)], g(1.5), g(.7)), R=g(1.5), luz=.08) for i in (-1, 0, 1)]
    y = -36 + 1.4 * w(.2); H = lambda u, v: k(u, v + y)
    if mascara:
        L.p(HUESO, B(H(0, -10), H(7, -8), H(9.6, -1), H(6.6, 5), H(3, 8), H(-3, 8), H(-6.6, 5), H(-9.6, -1), H(-7, -8), n=5), R=g(8), luz=.06); [L.p(NADA, E(*H(s * 4.9, -.6), g(3.1), g(3.3)), tono=0, linea=False) for s in (-1, 1)]; [(L.p(ROJO, E(*H(s * 4.7, -.4), g(1.9)), tono=2, linea=False, brilla=True), L.p(ROJO, E(*H(s * 4.7 + .4, -.9), g(.8)), tono=4, linea=False, brilla=True, corte=.36)) for s in (-1, 1)]
        pico > .1 and L.p(HUESO, P(H(-3, 8), H(3, 8), H(0, 15 + 5 * pico)), R=g(3), luz=-.1); L.p(HUESO, P(H(-4.2, 3), H(0, 1), H(4.2, 3), H(2.6, 10), H(0, 17), H(-2.6, 10)), R=g(4), luz=.1); L.p(HUESO, C(H(0, 4), H(0, 13), g(.6)), tono=1, linea=False, corte=.4); [L.p(NADA, E(*H(s * 1.7, 5), g(.6), g(1)), tono=0, linea=False, corte=.4) for s in (-1, 1)]
    else:
        L.p(CUERVO, B(H(0, -10), H(7, -8), H(9.4, -1), H(6, 6), H(0, 8), H(-6, 6), H(-9.4, -1), H(-7, -8), n=5), R=g(8), luz=.05); [ojo_c(L, H(s * 5, -1), e, ROJO, .95) for s in (-1, 1)]; L.p(PICO, P(H(-3.6, 2), H(0, 0), H(3.6, 2), H(0, 15)), R=g(4), luz=.1)
def posee_cuervo(t):
    """El rey de los cuervos posado en la cabeza del poseído, que lo cubre con las alas."""
    h = Hoja(42, 8, 8); e = .62; w = lambda x: sin(TAU * (t + x)); L = h.lienzo(); cuervo_frente(L, recto(0, -13, 0, e), e, t); corona(L, recto(0, -13 + w(0) * e, 0, e), e, 0, -45.6 + 1.4 * w(.2), 5.8, 0.); h.lienzo(L.contorno()); fuego_fatuo(h, [(17 * cos(a), 12 + 5 * sin(a), -pi / 2 + .22 * w(i * .3) + .3 * cos(a), 8.6 + 2.6 * w(i * .37), 2.9) for i in range(6) for a in (pi * (i + .5) / 6,)], ALMA); L = h.lienzo(); h.lienzo(L.contorno()); return h
def golpe_posee_cuervo(k, r=60):
    """Estalla en una bandada que sale volando para todos lados."""
    h = Hoja(r, 16); g = 5.4 * (1 - k) + .5; L = h.lienzo(); z = min(1, .3 + 1.5 * k) ** .8; k < .32 and L.p(ALMA, P(*[pol(r * (.62 - k) * (1 if i % 2 == 0 else .42), i * pi / 9 + .1) for i in range(18)]), tono=3, linea=False, brilla=True); k < .22 and L.p(ALMA, E(0, 0, r * (.3 - k)), tono=4, linea=False, brilla=True)
    L.p(ALMA, [C(pol(r * z, TAU * j / 48), pol(r * z, TAU * (j + 1) / 48), g / 2) for j in range(48) if al(j // 3, 5) > (k - .35) * 1.9], linea=False, tono=2, brilla=True, corte=.4); h.lienzo(L.contorno()); m = 9
    k < .75 and fuego_fatuo(h, [(*pol(r * (.1 + .5 * k), a), a, r * .46 * (1 - k * 1.2), r * .1 * (1 - .6 * k)) for i in range(m) for a in (TAU * (i + .5) / m,)], ALMA); L = h.lienzo(); plumas_(L, k, r * 1.04, 12, 3, 13, tp=.5); n = 7
    for i in range(n): a = TAU * (i + .2 * al(i, 1)) / n - .3; e = .46 * min(1, 1.9 - 1.9 * k); d = r * (.16 + .74 * k ** .75); e > .12 and cuervo(L, espejo(*pol(d, a), a, e), e, 0, .5, (.95, -.8)[int(k * 8 + i) % 2] * (1 if i % 3 else .8))
    h.lienzo(L.contorno()); return h


def craneo(L, q, e, ab=0., ojo=ROJO, R=HUESO):
    """Calavera de frente: unos 22 px de ancho con e = 1 y el medio en (0, 0). ab: cuánto baja la mandíbula."""
    g = lambda r: r * e; L.p(R, P(q(-5.6, 5), q(5.6, 5), q(5, 11 + 3 * ab), q(-5, 11 + 3 * ab)), R=g(4), luz=-.04); L.p(NADA, P(q(-4.4, 6.4), q(4.4, 6.4), q(4, 8 + 3 * ab), q(-4, 8 + 3 * ab)), tono=0, linea=False)
    L.p(R, B(q(0, -12), q(7.6, -10), q(11, -3), q(9.4, 4), q(6, 7), q(-6, 7), q(-9.4, 4), q(-11, -3), q(-7.6, -10)), R=g(9), luz=.06)
    for s in (-1, 1): L.p(NADA, E(*q(s * 4.5, -1.4), g(3.1), g(3.4)), tono=0, linea=False); ojo and L.p(ojo, E(*q(s * 4.4, -1), g(1.7)), tono=3, linea=False, brilla=True, corte=.4)
    L.p(NADA, P(q(0, 1.4), q(1.6, 4.4), q(-1.6, 4.4)), tono=0, linea=False, corte=.4); [L.p(NADA, C(q(x, 5.6), q(x, 8), g(.5)), tono=1, linea=False, corte=.4) for x in ((-3.6, -1.2, 1.2, 3.6) if e > .5 else (-2.4, 0, 2.4))]
CAPA = R5('08070e 1c1826 363046 5e5674 9c94b4'); CUERO = R5('1a0c0a 47251a 7a4a2c b47e4c e6bc86'); FAROL = R5('0c0e16 2a3040 566074 98a6ba dce6f0')
def farol(L, q, e, t, R=ALMA, m=0.):
    """Farol colgado de (0, 0), con una llama que tiembla; m: cuánto se hamaca."""
    k = lambda u, v: q(*rot((u, v), m)); g = lambda r: r * e; w = lambda x: sin(TAU * (t + x)); L.p(FAROL, [C(k(0, 0), k(0, 5), g(.7)), P(k(-5, 8.6), k(0, 4), k(5, 8.6))], R=g(3), luz=.05); L.p(R, P(k(-4.2, 8.6), k(4.2, 8.6), k(5, 20), k(-5, 20)), tono=1, brilla=True)
    L.p(R, B(k(.8 * w(.1), 9.6 + 1.2 * w(0)), k(2.8, 14.4), k(2.4, 18.6), k(0, 20), k(-2.4, 18.6), k(-2.8, 14.4)), tono=3, linea=False, brilla=True); L.p(R, E(*k(0, 17), g(1.3), g(2)), tono=4, linea=False, brilla=True); [L.p(FAROL, C(k(x, 8.6), k(x * 1.16, 20), g(.7)), tono=2, linea=False) for x in (-4.4, 4.4)]; L.p(FAROL, P(k(-6, 20), k(6, 20), k(5, 23), k(-5, 23)), R=g(2), luz=.06)
def doctor(L, q, e, t):
    """Médico de la peste: máscara de cuervo, sombrero de ala ancha, capa y un farol en alto. Unos 92 px de alto con e = 1."""
    g = lambda r: r * e; w = lambda x: sin(TAU * (t + x)); b = 1.2 * w(0); Q = lambda u, v: q(u, v + b); A = rumbos(q)
    L.p(CUERO, C(Q(24.5, 3), Q(23, 43), g(1.5)), R=g(1.6), luz=.06); L.p(HUESO, E(*Q(24.6, 1), g(3.1)), R=g(2.6), luz=.08)
    L.p(CAPA, B(Q(-10, -16), Q(-17, 2), Q(-20, 22), Q(-23 + 2 * w(.1), 40), Q(-13 + 1.6 * w(.3), 42), Q(-5, 38 + 2 * w(.2)), Q(4 + 1.4 * w(.5), 43), Q(13, 39), Q(23 + 2 * w(.35), 41), Q(20, 22), Q(17, 2), Q(10, -16), n=5), R=g(13), luz=-.02)
    [L.p(CAPA, T([Q(x * .5, -6), Q(x * .8, 16), Q(x + 1.4 * w(.2 + x * .03), 38)], g(1), g(1.5)), tono=1, linea=False, dentro=CAPA) for x in (-13, -4.6, 5, 14)]; [L.p(CORONA_, E(*Q(0, y), g(1.3)), tono=3, linea=False, corte=.4) for y in (1, 9, 17)]
    L.p(CAPA, [C(Q(12, -9), Q(22, 5), g(5), g(4.4))], R=g(5), luz=.02); L.p(CUERO, E(*Q(24, 6.4), g(3.6)), R=g(3), luz=.06)
    L.p(CAPA, [C(Q(-12, -10), Q(-24, -6), g(5), g(4.4)), C(Q(-24, -6), Q(-28, -22), g(4.4), g(3.6))], R=g(5), luz=.06); farol(L, lambda u, v: Q(-31 + u * 1.24, -24 + v * 1.24), e * 1.24, t, ALMA, .12 * w(.15)); L.p(CUERO, E(*Q(-29.4, -25), g(3.7)), R=g(3), luz=.06)
    L.p(CAPA, B(Q(-15, -15), Q(0, -21), Q(15, -15), Q(19, -3), Q(8, 1), Q(0, 4), Q(-8, 1), Q(-19, -3), n=5), R=g(9), luz=.06); [pluma(L, Q(s * (3 + 4.6 * j), -2.6 - 1.4 * j), A((s * (.1 + .16 * j), 1)), g(9), g(2.6), CUERVO, .06, False) for j in (2, 1, 0) for s in (-1, 1)]
    H = lambda u, v: Q(u, v + .8 * w(.2)); L.p(CAPA, E(*H(0, -25), g(11), g(11.4)), R=g(9), luz=-.1); L.p(HUESO, B(H(-7.6, -32), H(2, -35), H(8.6, -30), H(9, -23), H(3, -16.6), H(-5, -18), H(-8.6, -25), n=5), R=g(8), luz=.05)
    L.p(HUESO, B(H(-1, -29), H(8, -29), H(19, -26), H(28, -18), H(32, -10), H(22, -15.4), H(10, -17.4), H(1, -18), n=5), R=g(6), luz=.08); L.p(HUESO, T([H(5, -21.4), H(16, -20), H(28, -13)], g(.75), g(.5)), tono=1, linea=False, corte=.4); [L.p(CUERO, E(*H(x, y), g(.9)), tono=1, linea=False, corte=.4) for x, y in ((11, -25.4), (15.4, -24), (19.6, -21.8))]
    L.p(CUERO, C(H(-8.6, -25), H(-3, -24.4), g(1.1)), tono=1, linea=False)
    for x, r in ((-3.4, 3.3), (5.4, 3.7)): L.p(CORONA_, E(*H(x, -26.6), g(r + 1.2)), R=g(3), luz=.05); L.p(ROJO, E(*H(x, -26.6), g(r)), tono=2, linea=False, brilla=True); L.p(ROJO, E(*H(x + .9, -27.6), g(r * .42)), tono=4, linea=False, brilla=True, corte=.4)
    L.p(CAPA, B(H(-21, -33), H(-10, -37), H(2, -38), H(14, -36.6), H(23, -31), H(12, -31.4), H(0, -31), H(-10, -31), n=5), R=g(3.4), luz=.08); L.p(CAPA, B(H(-9.6, -35), H(-8.6, -46), H(-3, -50), H(7, -49), H(10.4, -44), H(11.4, -35), H(1, -33), n=5), R=g(8), luz=.06); L.p(ROJO, P(H(-9.6, -38.6), H(1, -37), H(11, -38.6), H(11.4, -35.4), H(1, -33.8), H(-9.8, -35.4)), tono=1, linea=False, dentro=CAPA)
def ronda_cuervo(t, nv):
    """Una bandada que da vueltas; en el nivel 3 cada cuervo lleva una calavera en las garras y en el 6 son médicos de la peste."""
    if nv > 2: h = Hoja(40, 8, 8); L = h.lienzo(); doctor(L, recto(1, 5, 0, .78), .78, t); h.lienzo(L.contorno()); return h
    e = {1: .62, 2: .7}[nv]; h = Hoja(36, 8, 4); L = h.lienzo(); q = recto(0, 0 if nv < 2 else -6, 0, e); w = lambda x: sin(TAU * (t + x))
    if nv > 1: m = .2 * w(.2); o = V(-4, 26 - 1.6 * cos(TAU * t)); [L.p(PICO, C(q(x, 7 - 1.6 * cos(TAU * t)), q(o[0] + x * .7, o[1] - 13), 1.2 * e), R=1.4 * e, luz=.05) for x in (-4, 3)]; craneo(L, lambda u, v: q(*(o + 1.24 * rot((u, v), m))), e * 1.24, .3 + .3 * w(.4), ALMA); [L.p(PICO, C(q(o[0] + x, o[1] - 15), q(o[0] + x * 1.5, o[1] - 11), 1.3 * e), R=1.4 * e, luz=.1) for x in (-5, -1.6, 1.6, 5)]
    cuervo(L, q, e, t, .15 + .75 * max(0, w(.1)), patas=nv < 2); h.lienzo(L.contorno()); return h


ETEREO = R5('0a2a78 2c6ce4 6cbcff bcecff fafeff')  # lo que es puro espíritu
def arcos_(L, c, rs, a, n=10, R=ALMA, giro=0.):
    """Ondas de sonido: arcos con centro en c. rs: (radio, grosor, tono)."""
    for r, g, tn in rs: g > .5 and L.p(R, [C(pol(r, giro - a + 2 * a * j / n, c), pol(r, giro - a + 2 * a * (j + 1) / n, c), max(.3, g / 2 * sin(pi * (.12 + .76 * j / n))), max(.3, g / 2 * sin(pi * (.12 + .76 * (j + 1) / n)))) for j in range(n)], linea=False, tono=tn, brilla=True, corte=.42)
def grito_cuervo(t):
    """Una cabeza de cuervo hecha de espíritu que grazna hacia afuera."""
    h = Hoja(44, 8); w = sin(TAU * t); fuego_fatuo(h, [(-24, y, pi + y * .03, 13 + 3 * sin(TAU * (t + i * .3)), 5.4) for i, y in enumerate((-7, 0, 7))], ALMA); L = h.lienzo(); arcos_(L, (-34, 0), [(44 + 34 * u, 6 * sin(pi * (.1 + .85 * u)), 3 if u < .55 else 2) for i in range(3) for u in ((t + i / 3) % 1,)], .6, 12); h.lienzo(L.contorno()); L = h.lienzo(); q = recto(-26, 6, 0, .98); k = lambda u, v: q(u - 8, v)
    for j in range(5): pluma(L, k(12 - 1.5 * j, -11 + 3.6 * j), pi - .5 + .26 * j, 14, 3, ETEREO, .02, False)
    cabeza_c(L, k, .98, .85 + .15 * w, ROJO, ETEREO); pico_(L, k, lambda r: r * .98, .85 + .15 * w, CUERVO); ojo_c(L, k(20.6, -9.2), .98); h.lienzo(L.contorno()); return h
def picada_cuervo(L, q, e, t, R=CUERVO, ab=.5, ojo=ROJO, tp=.6, mascara=False):
    """Cuervo que se tira en picada hacia +u, con las alas plegadas para atrás."""
    A = rumbos(q); w = lambda x: sin(TAU * (t + x)); k = q
    def plegada(s, luz): [pluma(L, k(6 - 3.6 * j, -4 * s - 1.4 * s * j), A((-1, -s * (.62 - .11 * j + .1 * w(.1)))), (31 - 2.4 * j) * e, 3.3 * e, R, luz, True, tp) for j in range(5)]; L.p(R, C(k(9, -3 * s), k(-5, -11 * s), 3.4 * e, 2.4 * e), R=3.2 * e, luz=luz + .06)
    plegada(1, -.1); cuerpo_c(L, k, e, R, False, 20, tp); calavera_c(L, k, e, ab, ojo) if mascara else cabeza_c(L, k, e, ab, ojo, R); plegada(-.55, .05)
def alma_cuervo(t):
    h = Hoja(30, 7); w = lambda x: sin(TAU * (t + x)); fuego_fatuo(h, [(-10, y + 1, pi + .2 * w(i * .3), 16 + 3 * w(i * .4), 4) for i, y in enumerate((-4, 3))], ALMA); L = h.lienzo(); picada_cuervo(L, recto(5, 2.6, .05 * w(0), .58), .58, t, ab=.3 + .4 * max(0, w(0))); h.lienzo(L.contorno()); return h
def suelta_cuervo(t):
    """El alma del que murió: un cuervo de puro fuego azul."""
    h = Hoja(32, 8); w = lambda x: sin(TAU * (t + x)); fuego_fatuo(h, [(-13, y + 2, pi + .22 * w(i * .3), 15 + 4 * w(i * .4), 4.4) for i, y in enumerate((-5, 0, 5))], ALMA); L = h.lienzo(); cuervo(L, recto(3, 1, 0, .6), .6, t, .3, R=ETEREO, patas=False); h.lienzo(L.contorno()); return h
def hilo_(L, w, amp, fase, t, R, g, tn, vueltas=1, n=32):
    """Hebra que ondula y empalma con el tramo siguiente."""
    q = [(-w / 2 - 4 + (w + 8) * i / n, amp * sin(TAU * (vueltas * (-4 + (w + 8) * i / n) / w - t + fase))) for i in range(n + 1)]; L.p(R, T(q, g, g), linea=False, tono=tn, brilla=True, corte=.42)
def sigue(w, x): return [x + w * i for i in (-1, 0, 1)]  # lo mismo en los tramos de al lado, para que empalme
def cadena_cuervo(t, nv):
    """Plumas que siguen un hilo de fuego azul; en el nivel 6 es una estola de plumas llena de ojos."""
    w, a = {1: (64, 34), 2: (80, 48), 3: (112, 64)}[nv]; h = tira(w, a); L = h.lienzo(); am = {1: 5, 2: 9, 3: 11}[nv]; f = lambda x, s=1: s * am * sin(TAU * (x / w + .5 - t)); df = lambda x, s=1: math.atan2(s * am * TAU / w * cos(TAU * (x / w + .5 - t)), 1)
    for s in (1, -1)[:min(2, nv)]: hilo_(L, w, am * s, 0, t, ALMA, 1.5 + .3 * nv, 1); hilo_(L, w, am * s, 0, t, ALMA, .8 + .15 * nv, 3)
    h.lienzo(L.contorno()); L = h.lienzo(); n = {1: 4, 2: 3, 3: 12}[nv]
    if nv < 3:
        for s in (1, -1)[:nv]:
            for i in range(n):
                for x in sigue(w, (i + .5 + .5 * (s < 0)) / n * w - w / 2): pluma(L, V(x + 8, f(x + 8, s)), pi + df(x, s) + (.42 if nv < 2 else .3) * (1 if i % 2 else -1), 15 + 2.4 * nv, 2.9 + .4 * nv, CUERVO, .06, True, .6 if (i + (s < 0)) % 2 else None)
    else:
        for c, l, g, an, lu in ((1, 25, 4.2, .74, -.06), (0, 21, 4, .36, .02)):
            for i in range(n):
                for s in (1, -1):
                    for x in sigue(w, (i + .5 * c) / n * w - w / 2): pluma(L, V(x + 10, f(x + 10) + s * 2.4), pi + df(x) + s * (an + .1 * sin(TAU * (2 * t + i / n))), l, g, CUERVO, lu, True, .62 if c else None)
        for i in range(n):
            for x in sigue(w, (i + .25) / n * w - w / 2): pluma(L, V(x + 8, f(x + 8)), pi + df(x), 17, 3.8, CUERVO, .09)
        for i in range(3):  # pares de ojos que parpadean
            for x in sigue(w, (i + .5) / 3 * w - w / 2): z = (t + i * .37) % 1; z > .14 and [ojo_c(L, V(x + d, f(x + d)), 1.2, ROJO, 1. if z > .26 else .55) for d in (-4.4, 4.4)]
    h.lienzo(L.contorno()); return h
def lleva_cuervo(t, nv):
    """El cuervo que va de un enemigo al otro."""
    e = {1: .68, 2: .8, 3: .7}[nv]; h = Hoja({1: 36, 2: 46, 3: 56}[nv], 8); L = h.lienzo(); q = recto(-2, 2, 0, e); cuervo(L, q, e, t, .5, nv=nv) if nv < 3 else rey_cuervo(L, q, e, t, .6); h.lienzo(L.contorno()); return h
def tajo3(L, k, r, a, n=3, R=ALMA, c=(0, 0)):
    """Arañazos que se dibujan de un tirón y se borran desde el principio."""
    x1, x0 = min(1, .3 + k * 2.6), max(0, (k - .34) / .62)
    for i in range(n):
        o = (i - (n - 1) / 2) * r * .5; q = [V(*c) + rot((o + r * .26 * sin(pi * u) - r * .13, lerp(-r, r, u) * (1 - .1 * abs(i - (n - 1) / 2))), a) for u in np.linspace(x0, x1, 12)] if x1 > x0 else []
        for gg, tn in ((r * .125, 2), (r * .078, 3), (r * .04, 4)): q and L.p(R, [C(p, s, max(.3, gg * sin(pi * min(.97, lerp(x0, x1, u / 11) + .03))), max(.3, gg * sin(pi * min(.97, lerp(x0, x1, (u + 1) / 11) + .03)))) for u, (p, s) in enumerate(zip(q, q[1:]))], linea=False, tono=tn, brilla=True, corte=.4)
def golpe_cuervo(k, nv):
    """Un arañazo y plumas; en el nivel 3 cierra el pico una calavera de cuervo y en el 6, la del rey."""
    r = {1: 20, 2: 25, 3: 29}[nv]; h = Hoja(r, 18); L = h.lienzo(); k < .34 and L.p(ALMA, P(*[pol(r * (1 - 1.6 * k) * (1 if i % 2 == 0 else .4), i * pi / 8 + .2) for i in range(16)]), tono=2, linea=False, brilla=True); plumas_(L, k, r, 5 + 2 * nv, nv, 11 + 2 * nv, tp=.55); tajo3(L, k, r * .92, .5, 3); h.lienzo(L.contorno())
    if nv > 1 and k < .86: e = {2: .8, 3: 1.02}[nv]; d = Hoja(r, 18); L = d.lienzo(); x = -22 + 5 * min(1, k * 3); ab = max(0, 1.25 - k * 4.4); K = recto(x * e, 7 * e, .1 - .3 * ab, e); [pluma(L, K(12 - 1.5 * j, -11 + 3.6 * j), pi - .5 + .26 * j, 13 * e, 3 * e, CUERVO, .04, False) for j in range(5)]; calavera_c(L, K, e, ab, ROJO); nv > 2 and corona(L, K, e, 18.6, -15.6, 6.6, -.14); d.lienzo(L.contorno()); pega(h, deshace(d, max(0, (k - .5) / .4), sem=nv))
    return h


# ═══ Día de muertos ═══
AZUCAR = R5('3a2440 b09ab4 f2e8e2 fffaf4 ffffff'); ROSA = R5('3c0430 b01474 ff3ea0 ff9ccc ffe8f4'); CEMPA = R5('4a1602 c8500a ff8c14 ffc044 fff0a8'); TURQ = R5('032c34 0c8088 18c8c0 8af4e4 eafffa')
LIMON = R5('4a2e04 c88c0c ffd024 fff07c fffce0'); MORA = R5('1e0844 5a1eac 9a4cf0 d0a0ff f4e8ff'); LIMA = R5('08300c 1a8a2c 4cd850 b0fc9c f0fff0'); CHARRO = R5('0a0810 201a2c 3a324e 64587e aca0c8'); HOYO = R5('140a1e 241432 3a2250 5c3c78 8866a8')
FIESTA = (ROSA, TURQ, LIMON, MORA, CEMPA, LIMA)
def florcita(L, q, x, y, r, R=ROSA, C2=LIMON, n=5, giro=0., brilla=False):
    """Flor de pétalos redondos."""
    L.p(R, [red(q, x + r * .6 * cos(TAU * i / n + giro), y + r * .6 * sin(TAU * i / n + giro), r * .46, n=8) for i in range(n)], R=r * .5, luz=.08, brilla=brilla); L.p(C2, red(q, x, y, r * .32, n=8), tono=3, linea=False, corte=.4)
def cempa(L, o, r, giro=0., R=CEMPA, ap=1., capas=3):
    """Flor de cempasúchil: capas de pétalos apretados, cada vez más claras hacia el medio. Sin líneas adentro, que la oscurecen."""
    for c in range(capas):
        z = r * (1 - c * .31); n = 9 - 2 * c; f = lambda d, k: [E(*(V(*o) + pol(z * d, a) * V(1, ap)), z * k, z * k * (.35 + .65 * ap)) for i in range(n) for a in (giro + TAU * (i + .5 * (c % 2)) / n,)]
        c and r > 9 and L.p(R, f(.7, .4), tono=1, linea=False); L.p(R, f(.64, .36) + [E(*o, z * .62, z * .62 * ap)], R=z * .5, luz=-.1 + .15 * c, linea=c == 0)
    L.p(R, E(*o, max(.8, r * .2), max(.8, r * .2 * ap)), tono=1, linea=False, corte=.4)
def petalo(L, o, a, l, R=CEMPA): q = recto(*o, a); L.p(R, B(q(-l * .5, 0), q(-l * .1, -l * .32), q(l * .5, -l * .18), q(l * .5, l * .18), q(-l * .1, l * .32), n=3), R=l * .4, luz=.1)
def calaca(L, q, e, ab=0., t=0., brillo=LIMON, F=(ROSA, TURQ), bigote=False, fino=None):
    """Calavera de azúcar de frente: unos 30 px de ancho con e = 1 y el medio en (0, 0). ab: cuánto baja la mandíbula."""
    g = lambda r: r * e; fino = e > .7 if fino is None else fino; y = 4.6 * ab
    L.p(AZUCAR, B(q(-7.6, 7), q(7.6, 7), q(7.4, 13 + y), q(4, 16.4 + y), q(-4, 16.4 + y), q(-7.4, 13 + y), n=4), R=g(5), luz=-.03); ab > .15 and L.p(HOYO, P(q(-6, 9), q(6, 9), q(5.6, 9.6 + y), q(-5.6, 9.6 + y)), tono=0, linea=False)
    L.p(AZUCAR, B(q(0, -16.4), q(9.6, -14), q(15, -5), q(13.4, 4), q(8.6, 9.6), q(-8.6, 9.6), q(-13.4, 4), q(-15, -5), q(-9.6, -14)), R=g(13), luz=.07)
    for s in (-1, 1):
        if fino: L.p(F[0], [red(q, s * 6.2 + 5 * cos(TAU * i / 9), -1.6 + 5.2 * sin(TAU * i / 9), 1.7, n=7) for i in range(9)], R=g(1.8), luz=.08, linea=False)
        L.p(HOYO, red(q, s * 6.2, -1.6, 4.3, 4.6), tono=0, linea=False); L.p(brillo, red(q, s * 6.2, -1.4, 2.1 + .4 * sin(TAU * t), n=8), tono=3, linea=False, brilla=True, corte=.4)
        if fino: L.p(F[1], [red(q, s * (11.6 - .2 * i), 3.2 + 2.5 * i, .95, n=6) for i in range(2)], tono=2, linea=False, corte=.36)
    L.p(HOYO, [P(q(0, 2.2), q(2.2, 5.6), q(0, 4.9), q(-2.2, 5.6))], tono=0, linea=False, corte=.4)
    if fino: florcita(L, q, 0, -9.4, 3.7, F[1], LIMON, 5, -pi / 2); L.p(F[0], [red(q, s * 5, -12, 1.05, n=6) for s in (-1, 1)] + [red(q, s * 9, -9, 1.05, n=6) for s in (-1, 1)], tono=2, linea=False, corte=.36)
    if bigote: L.p(CHARRO, B(q(0, 6.2), q(4, 5.6), q(9, 7.6), q(12.6, 5), q(10, 10.6), q(4, 10.4), q(0, 8.4), q(-4, 10.4), q(-10, 10.6), q(-12.6, 5), q(-9, 7.6), q(-4, 5.6), n=3), R=g(2.4), luz=.02)
    L.p(HOYO, [C(q(x, 7.4), q(x, 9.8), g(.55)) for x in ((-5.4, -2.7, 0, 2.7, 5.4) if fino else (-4, 0, 4))], tono=1, linea=False, corte=.4); ab > .15 and L.p(HOYO, [C(q(x, 9.8 + y), q(x, 12 + y), g(.55)) for x in ((-4, -1.4, 1.4, 4) if fino else (-2, 2))], tono=1, linea=False, corte=.4)
def sombrero(L, q, e, R=ROSA, D=LIMON, an=27., t=0., al_=15.):
    """Sombrero de mariachi apoyado en (0, 0); an: medio ancho del ala."""
    g = lambda r: r * e; w = 1.2 * sin(TAU * t)
    L.p(R, B(q(-an, -5 + w), q(-an * .7, 2), q(0, 5.4), q(an * .7, 2), q(an, -5 - w), q(an * .78, -6.4), q(0, -4), q(-an * .78, -6.4), n=5), R=g(5), luz=.02); L.p(D, T([q(an * u, (5.4 - 8 * abs(u) ** 1.6) - 1.1) for u in np.linspace(-.9, .9, 13)], g(.75), g(.75)), tono=3, linea=False, corte=.4, dentro=R)
    L.p(R, B(q(-10.6, -2), q(-8, -al_ * .7), q(-3.6, -al_), q(3.6, -al_), q(8, -al_ * .7), q(10.6, -2), q(0, .6), n=5), R=g(8), luz=.06); L.p(D, P(q(-10.4, -4.6), q(0, -2.6), q(10.4, -4.6), q(10.8, -1.4), q(0, .8), q(-10.8, -1.4)), tono=2, linea=False, dentro=R); L.p(D, [C(q(x, -7.4), q(x + 2, -9.8), g(.6)) for x in (-5.6, -1, 3.6)] + [C(q(x + 2, -9.8), q(x + 4, -7.4), g(.6)) for x in (-5.6, -1, 3.6)], tono=3, linea=False, corte=.4, dentro=R)
    [L.p(D, E(*q(an * u, 5.4 - 8 * abs(u) ** 1.6 + 1.6), g(1.5)), R=g(1.6), luz=.1) for u in (-.78, -.52, -.26, 0, .26, .52, .78)]
def papel(L, q, R, t=0., w=6.4, al_=13., calado=0):
    """Banderín de papel picado que cuelga de (0, 0), con dibujos calados y flecos."""
    m = .9 * sin(TAU * t); f = lambda u, v: q(u + m * (v / al_) ** 2 * 1.6, v); pts = [(-w, 0), (w, 0), (w, al_)] + [(w * (1 - (i + .5) / 2.5), al_ - (2.6 if i % 2 == 0 else 0)) for i in range(5)][:-1] + [(-w, al_)]
    L.p(R, P(*[f(*v) for v in pts]), tono=2); L.p(R, P(f(-w, 0), f(w, 0), f(w, 1.6), f(-w, 1.6)), tono=3, linea=False)
    C_ = {0: [red(f, 0, 5.4, 2.1, n=8), red(f, -3.9, 3.8, 1, n=6), red(f, 3.9, 3.8, 1, n=6), red(f, -3.6, 8.6, 1.1, n=6), red(f, 3.6, 8.6, 1.1, n=6)], 1: [P(f(0, 2.6), f(2.4, 5.4), f(0, 8.2), f(-2.4, 5.4)), red(f, -4.2, 7.8, 1, n=6), red(f, 4.2, 7.8, 1, n=6)], 2: [red(f, -2.1, 4.8, 1.5, n=7), red(f, 2.1, 4.8, 1.5, n=7), P(f(-2.6, 8.6), f(2.6, 8.6), f(2, 9.8), f(-2, 9.8))]}[calado % 3]
    L.p(R, C_, tono=0, linea=False, corte=.45)
def confeti(L, pts):
    """Papelitos: (x, y, ángulo, tamaño, cuál color)."""
    for x, y, a, z, c in pts: q = recto(x, y, a); z > 1 and L.p(FIESTA[c % 6], P(q(-z, -z * .55), q(z, -z * .55), q(z, z * .55), q(-z, z * .55)), tono=2 if c % 2 else 3)


def petalos(h, t, x0, largo, an, n, sem=0, l=5.6):
    """Pétalos que quedan atrás de lo que vuela."""
    L = h.lienzo()
    for i in range(n): u = (t + al(i, sem)) % 1; z = l * (1 - .55 * u); petalo(L, (x0 - largo * u, (al(i, sem + 1) - .5) * an * (.6 + .6 * u) + 2 * sin(TAU * (u + al(i, 3)))), pi + 1.4 * sin(TAU * (u + al(i, sem + 2))), z, (CEMPA, CEMPA, ROSA, LIMON)[i % 4])
    h.lienzo(L.contorno())
def alebrije(L, q, e, t, f=None, ab=None):
    """Jaguar de colores con cuernos y alas de plumas, que galopa en el aire: unos 120 px de la cola al hocico con e = 1."""
    f = cos(TAU * t) if f is None else f; w = lambda x: sin(TAU * (t + x)); ab = .35 + .5 * max(0, w(.1)) if ab is None else ab; g = lambda r: r * e; b = 2 * f; k = lambda u, v: q(u, v + b); A = rumbos(q)
    al_ = lambda S_, fi, luz, d=0: ala(L, k, e, S_, fi, 42, ROSA, luz, 8, 5, 27, 3.9, 0., None, FIESTA[d:] + FIESTA[:d]); al_((6, -12), f * .9, -.14, 2)
    c = [V(-25, 0), V(-37, 4 + 3 * w(.1)), V(-49, -2 + 4 * w(.25)), V(-56, -14 + 4 * w(.4)), V(-54, -27 + 3 * w(.5))]; p = [lerp(lerp(c[i], c[i + 1], u), lerp(c[i + 1], c[min(4, i + 2)], u), u * .5) for i in range(4) for u in (0, .25, .5, .75)] + [c[4]]
    for i in range(16): L.p(FIESTA[(i // 2 + 1) % 6], C(k(*p[i]), k(*p[i + 1]), g(lerp(4.6, 2.2, i / 16)), g(lerp(4.6, 2.2, (i + 1) / 16))), R=g(4), luz=.02)
    d = p[-1] - p[-3]; a0 = math.atan2(d[1], d[0]); [pluma(L, k(*p[-1]), A(pol(1, a0 + x)), g(15), g(3.2), R, .06) for x, R in ((-.62, TURQ), (.62, LIMON), (0, ROSA))]
    def pata(o, m, R, R2, s, tras=False):  # muslo, canilla con anillos y garras
        o, m = V(*o), V(*m); r, m = ik(o, m, 12, 12, s); L.p(R, C(k(*o), k(*r), g(6.6 if tras else 5.8), g(4)), R=g(6), luz=-.08 if s * (1 if tras else -1) < 0 else .02); L.p(R2, C(k(*r), k(*m), g(3.8), g(3.2)), R=g(3.6), luz=.02); L.p(LIMON, C(k(*(lerp(r, m, .45) + V(-2.4, 2))), k(*(lerp(r, m, .45) + V(2.4, -2))), g(.9)), tono=3, linea=False, dentro=R2)
        L.p(R2, E(*k(*(m + V(2, 1))), g(4.6), g(3.3)), R=g(3.4), luz=.06); [L.p(AZUCAR, P(k(*(m + V(4.6, j * 2.2 - 1.2))), k(*(m + V(9, j * 2.6 + .8))), k(*(m + V(4.6, j * 2.2 + 1)))), tono=3) for j in (-.6, .4, 1.4)]
    pata((-17, 3), (-34 + 9 * w(.5), 17 + 4 * w(.25)), MORA, TURQ, 1, True); pata((15, 3), (33 - 9 * w(.45), 15 + 5 * w(.2)), MORA, TURQ, -1)
    cu = B(k(-28, -2), k(-20, -11), k(-4, -12.6), k(12, -13), k(23, -8), k(22, 4), k(10, 8.6), k(-8, 7.4), k(-20, 9), k(-28, 5), n=5); L.p(ROSA, cu, R=g(11), luz=.04); L.p(LIMON, P(k(-22, 12), k(-16, 5.4), k(-10, 7), k(-4, 4), k(2, 6.4), k(8, 3.6), k(14, 6), k(20, 2), k(24, 12)), tono=2, linea=False, dentro=ROSA)
    for i, (x, y) in enumerate(((-22, -2), (-14, -6), (-15, 1.6), (-6, -7.4), (-7, 0), (1, -5), (9, -8), (8, -.6), (16, -4))): L.p((TURQ, MORA, LIMA)[i % 3], E(*k(x, y), g(2.5)), tono=2, linea=False, dentro=ROSA); L.p(LIMON, E(*k(x, y), g(1.1)), tono=3, linea=False, corte=.4, dentro=(TURQ, MORA, LIMA)[i % 3])
    pata((-21, 3), (-39 + 9 * w(0), 18 + 4 * w(-.25)), ROSA, CEMPA, 1, True); pata((18, 3), (39 - 9 * w(-.05), 16 + 5 * w(-.3)), ROSA, CEMPA, -1)
    H0 = V(33, -19 + 1.4 * w(.15)); H = lambda u, v: k(*(H0 + rot((u, v), .1 + .05 * w(.2))))
    for i in range(6): u = i / 5; o = lerp(V(-8, -12), V(27, -25), u) + V(0, 4 * (1 - u) * u); L.p(FIESTA[(i * 2 + 1) % 6], P(k(*(o + V(-4.4, 3))), k(*(o + V(-5.4, -7.6))), k(*(o + V(3.6, 2)))), R=g(3), luz=.05)
    L.p(TURQ, C(k(17, -7), k(*(H0 + V(-3, 2))), g(9.6), g(8)), R=g(8.4), luz=.02); [L.p(LIMON, E(*k(*lerp(V(15, -4), H0 + V(-5, 5), u)), g(1.5)), tono=3, linea=False, dentro=TURQ) for u in (.1, .5, .9)]; [L.p(ROSA, E(*k(*(lerp(V(20, -12), H0 + V(-4, -3), u))), g(1.5)), tono=2, linea=False, dentro=TURQ) for u in (.2, .6)]
    for j, (x, y) in enumerate(((-3, -6), (2.6, -7.4))): n = 9; z = [H(x - 24 * u + 2 * u * j, y - 19 * sin(1.9 * u)) for u in np.linspace(0, 1, n + 1)]; [L.p((LIMON, CEMPA)[i % 2], C(z[i], z[i + 1], g(lerp(3.2, .9, i / n)), g(lerp(3.2, .9, (i + 1) / n))), R=g(3), luz=.06) for i in range(n)]
    L.p(ROSA, B(H(-9, -5), H(-15, -12), H(-9, -14), H(-2, -8), n=4), R=g(4), luz=.02); L.p(TURQ, P(H(-9, -7), H(-12, -11.6), H(-5, -9)), tono=2, linea=False)
    y = 9 * ab; L.p(ROSA, B(H(-3, 5), H(8, 6 + y * .6), H(16, 6 + y), H(15, 10 + y), H(6, 11.6 + y * .8), H(-4, 10), n=4), R=g(4), luz=-.04); L.p(R5('2c0410 7c0c24 d82848 ff7c84 ffd4cc'), P(H(1, 3), H(16, 3), H(15, 6.6 + y), H(4, 7 + y * .5)), tono=1); L.p(R5('2c0410 7c0c24 ff4c70 ffa0a8 ffe4dc'), T([H(5, 6 + y * .4), H(12, 5.6 + y * .8), H(18, 7 + y), H(20.6, 11 + y)], g(2), g(1.3)), R=g(2), luz=.08)
    L.p(ROSA, B(H(-10, -1), H(-7, -9), H(2, -10.4), H(9, -7), H(17, -5), H(20, -.6), H(18, 3.4), H(8, 4.4), H(-1, 7), H(-8, 6), n=5), R=g(9), luz=.07); L.p(LIMON, B(H(8, -2), H(16, -2.6), H(19.4, .6), H(17, 3.4), H(8, 4.4), n=4), R=g(4), luz=.06, linea=False); L.p(TURQ, B(H(16.4, -5.4), H(20.6, -4), H(20, -.4), H(16.6, -1.6), n=3), R=g(2.4), luz=.1)
    [L.p(AZUCAR, P(H(x - 1.4, 3), H(x + 1.4, 3), H(x + .4, 3 + l)), tono=3) for x, l in ((15.6, 5), (9, 3.4))]; [L.p(AZUCAR, P(H(x - 1.2, 7 + y * (.5 + .03 * x)), H(x + 1.2, 7 + y * (.5 + .03 * x)), H(x + .3, 3.4 + y * (.5 + .03 * x))), tono=3) for x in (13,)]
    L.p(HOYO, E(*H(4, -3.4), g(3.6), g(3.1)), tono=0, linea=False); L.p(LIMON, E(*H(4.3, -3.4), g(2.6), g(2.2)), tono=3, linea=False, brilla=True); L.p(HOYO, E(*H(5, -3.4), g(.8), g(1.9)), tono=0, linea=False, corte=.4); [L.p((TURQ, LIMA)[i % 2], E(*H(4 + 5.6 * cos(a), -3.4 + 5 * sin(a)), g(.95)), tono=2, linea=False, corte=.4) for i, a in enumerate((2.2, 2.9, 3.6, 4.3, 5))]; L.p(CEMPA, E(*H(-4, 2), g(2)), tono=2, linea=False); L.p(MORA, E(*H(-4, 2), g(.9)), tono=2, linea=False, corte=.4)
    al_((0, -11), f * .96, .05)
def vuela_muertos(t, nv):
    """Una calavera de azúcar; en el nivel 3 lleva sombrero y arrastra una guirnalda, y en el 6 es un alebrije con alas."""
    h = Hoja({1: 36, 2: 54, 3: 74}[nv], 8); w = lambda x: sin(TAU * (t + x)); x0 = {1: 9, 2: 17, 3: 2}[nv]; ab = .5 + .5 * w(0)
    if nv < 3: n = 2 + nv; fuego_fatuo(h, [(x0 - 9, (i - (n - 1) / 2) * 7.4 + 1, pi + .2 * w(i * .3), (24 + 7 * nv) * (1 + .18 * w(i * .37)) * (1 - .16 * abs(i - (n - 1) / 2)), 5.6) for i in range(n)], CEMPA)
    petalos(h, t, x0 - {1: 14, 2: 18, 3: 34}[nv], {1: 24, 2: 38, 3: 30}[nv], {1: 24, 2: 30, 3: 44}[nv], 4 + 2 * nv, nv); L = h.lienzo()
    if nv == 1: calaca(L, recto(x0, 0, .07 * w(.1), .94), .94, .7 * ab, t)
    elif nv == 2:
        c = [V(x0 - 12 - 13 * i, 7 - 2.4 * i + 3.4 * sin(TAU * (t - i * .22))) for i in range(5)]; L.p(AZUCAR, [C(a, b, .7) for a, b in zip(c, c[1:])], tono=2)
        for i in range(4): m = lerp(c[i], c[i + 1], .5); a = math.atan2(*(c[i] - c[i + 1])[::-1]); papel(L, recto(*m, a * .8, .9), FIESTA[i], t + i * .25, calado=i)
        q = recto(x0, 4, .06 * w(.1), 1); calaca(L, q, 1, .8 * ab, t, bigote=True); sombrero(L, lambda u, v: q(u, v - 11.4), 1, ROSA, LIMON, 27, t)
    else: alebrije(L, recto(x0, 4, 0, .92), .92, t)
    h.lienzo(L.contorno()); return h


def mano_(L, q, e, o, a, R=AZUCAR, abre=1.):
    """Mano de esqueleto en o, con los dedos hacia `a`."""
    L.p(R, E(*q(*o), 2.3 * e), R=2.2 * e, luz=.05); [L.p(R, C(q(*o), q(*(V(*o) + pol(5.2 if abs(d) < 1 else 4, a + d * abre))), .95 * e, .8 * e), R=1.2 * e, luz=.08) for d in (-.66, -.22, .22, .66)]
def charro(L, q, e, t, manos, pies, cab=(0., 0.), giro=0., ab=.4, hat=True, R=CHARRO, D=LIMON, S_=ROSA, bigote=True, dedos=(-pi / 2, -pi / 2), codo=(1, -1)):
    """Esqueleto mariachi de frente. (0, 0) es la cadera y mide unos 62 px de alto con e = 1. manos y pies: dónde van, izquierda y derecha; cab: cuánto corre la cabeza."""
    g = lambda r: r * e; w = lambda x: sin(TAU * (t + x))
    for s, p in zip((-1, 1), pies):
        o = V(s * 3.6, -.6); j, m = ik(o, V(*p), 9.5, 9.5, -s); L.p(R, [C(q(*o), q(*j), g(3.8), g(3)), C(q(*j), q(*m), g(3), g(3.2))], R=g(3.6), luz=.02); L.p(D, [E(*q(*(lerp(j, m, u) + V(s * 2, 0))), g(.75)) for u in (.15, .5, .85)] + [E(*q(*(lerp(o, j, u) + V(s * 2.4, -.4))), g(.75)) for u in (.5,)], tono=3, linea=False, corte=.36, dentro=R)
        L.p(CUERO, [C(q(*m), q(*(m + V(s * 3.6, 2.2))), g(2.7), g(2))], R=g(2.6), luz=.02)
    L.p(AZUCAR, B(q(-5, -15), q(5, -15), q(5.6, -2), q(0, 1.4), q(-5.6, -2), n=4), R=g(6), luz=.02); [L.p(AZUCAR, C(q(0, y), q(0, y + 1.6), g(.7)), tono=1, linea=False, corte=.4) for y in (-10, -6)]
    for s in (-1, 1): L.p(R, B(q(s * 2, -16), q(s * 8, -15.6), q(s * 9, -7), q(s * 8, -1), q(s * 4.4, -1.6), q(s * 3, -8), n=4), R=g(5), luz=.05); L.p(D, T([q(s * 2.4, -14), q(s * 3.6, -8), q(s * 4.6, -2.4)], g(.7), g(.7)), tono=3, linea=False, dentro=R); L.p(D, [E(*q(s * 6.4, y), g(.9)) for y in (-10.6, -6.6)], tono=3, linea=False, corte=.36, dentro=R)
    L.p(ROJO, [P(q(0, -12.6), q(-6.6, -15.6), q(-6, -8.8)), P(q(0, -12.6), q(6.6, -15.6), q(6, -8.8))], tono=2); L.p(ROJO, E(*q(0, -12.2), g(1.7)), tono=3, linea=False)
    for s, p, f, c in zip((-1, 1), manos, dedos, codo):
        o = V(s * 8, -13.4); j, m = ik(o, V(*p), 9, 9, c); L.p(R, [C(q(*o), q(*j), g(3.4), g(2.8)), C(q(*j), q(*lerp(j, m, .74)), g(2.8), g(3))], R=g(3.2), luz=.06); u = lerp(j, m, .74); d = (m - j) / np_h(m - j); n = V(-d[1], d[0]) * 2.6; L.p(D, C(q(*(u + n)), q(*(u - n)), g(.8)), tono=3, linea=False, dentro=R); L.p(AZUCAR, C(q(*u), q(*m), g(1.2)), R=g(1.3), luz=.04); mano_(L, q, e, m, f)
    H = lambda u, v: q(*(V(*cab) + V(0, -29) + rot(V(u, v) * .76, giro))); calaca(L, H, e * .76, ab, t, fino=True); bigote and L.p(CHARRO, B(H(0, 5.6), H(5, 4.8), H(10.4, 7), H(6, 9.4), H(0, 7.8), H(-6, 9.4), H(-10.4, 7), H(-5, 4.8), n=3), R=g(2), luz=.02); hat and sombrero(L, lambda u, v: H(u, v - 13), e * .76, S_, D, 27, t)
def guitarra(L, q, e, R=CUERO, D=LIMON):
    """Guitarrón: la caja en (0, 0) y el mango hacia +u."""
    g = lambda r: r * e; L.p(CUERO, C(q(6, 0), q(27, 0), g(1.7), g(1.4)), R=g(1.7), luz=-.05); L.p(CUERO, P(q(26, -2.4), q(32, -3), q(32, 3), q(26, 2.4)), R=g(2), luz=.02); [L.p(D, E(*q(x, s * 3.2), g(.8)), tono=3, linea=False, corte=.36) for x in (28, 31) for s in (-1, 1)]
    L.p(CEMPA, B(q(-12, 0), q(-9, -9), q(-1, -9.6), q(3, -6), q(8, -7), q(11, 0), q(8, 7), q(3, 6), q(-1, 9.6), q(-9, 9), n=4), R=g(8), luz=.06); L.p(ROSA, [red(q, -9.4 + .6 * abs(y), y, 1, n=6) for y in (-5, -2.5, 0, 2.5, 5)], tono=2, linea=False, corte=.4, dentro=CEMPA); L.p(HOYO, red(q, 3, 0, 3), tono=0, linea=False); L.p(D, [C(q(-6, y), q(27, y * .6), .32) for y in (-.9, .9)], tono=4, linea=False, corte=.4); L.p(CUERO, C(q(-6, -3), q(-6, 3), g(.9)), tono=1, linea=False)
def maraca(L, q, e, R=TURQ, R2=ROSA): g = lambda r: r * e; L.p(CUERO, C(q(0, 2), q(0, -6), g(1.2)), R=g(1.3), luz=.05); L.p(R, E(*q(0, -11), g(5), g(5.6)), R=g(5), luz=.06); L.p(R2, T([q(-4.6, -11), q(-1.6, -9.4), q(1.6, -12), q(4.6, -10)], g(.9), g(.9)), tono=3, linea=False, dentro=R)
def nota(L, x, y, e, R=LIMON, a=0., doble=False):
    """Nota musical con la cabeza en (x, y)."""
    q = recto(x, y, a, e); L.p(R, E(*q(0, 0), 3.2 * e, 2.5 * e), tono=2, brilla=True); L.p(R, C(q(2.6, -.6), q(2.6, -11), .8 * e), tono=2, brilla=True)
    if doble: L.p(R, E(*q(9, 1), 3.2 * e, 2.5 * e), tono=2, brilla=True); L.p(R, [C(q(11.6, 0), q(11.6, -10), .8 * e), C(q(2.6, -11), q(11.6, -10), 1.5 * e)], tono=3, brilla=True)
    else: L.p(R, T([q(2.6, -11), q(5.6, -8), q(5.4, -4.4)], 1.3 * e, .6 * e), tono=3, brilla=True)
def caramelo(L, x, y, a, r, R=ROSA, R2=AZUCAR): q = recto(x, y, a); L.p(R, [P(q(r * .6, 0), q(r * 1.9, -r * .8), q(r * 1.9, r * .8)), P(q(-r * .6, 0), q(-r * 1.9, -r * .8), q(-r * 1.9, r * .8))], R=r, luz=.06); L.p(R, E(x, y, r), R=r, luz=.05); r > 2.4 and L.p(R2, C(q(-.1 * r, -r), q(.3 * r, r), r * .22), tono=3, linea=False, dentro=R)
def pinata(L, o, r, a, entera=1.):
    """Piñata de estrella: siete conos de papel con flecos; entera < 1: los conos se sueltan y giran."""
    for i in range(7):
        an = a + TAU * i / 7; d = r * 1.5 * (1 - entera); q = recto(*(V(*o) + pol(r * .34 + d, an)), an + (1 - entera) * (3 if i % 2 else -3.4)); z = r * (.5 + .5 * entera); z > 3 and [L.p(FIESTA[(i + j) % 6], P(q(x0 * z, -w0 * z), q(x1 * z, -w1 * z), q(x1 * z, w1 * z), q(x0 * z, w0 * z)), R=z * .3, luz=.02 + .04 * j) for j, (x0, x1, w0, w1) in enumerate(((0, .25, .3, .2), (.25, .46, .2, .11), (.46, .7, .11, .01)))] and L.p(LIMON, [C(q(.68 * z, 0), q(.86 * z, s * .1 * z), .6) for s in (-1, 0, 1)], tono=3)
    if entera > .9: L.p(ROSA, E(*o, r * .42), R=r * .4, luz=.05); [L.p(R, P(*[(o[0] + x * r * .46, o[1] + (y + .07 * (i % 2)) * r) for i, x in enumerate(np.linspace(-1, 1, 9))] + [(o[0] + x * r * .46, o[1] + (y + .15) * r) for x in np.linspace(1, -1, 3)]), tono=2, linea=False, dentro=ROSA) for y, R in ((-.3, TURQ), (.02, LIMON), (.26, MORA))]


def espanto_muertos(t):
    """Una calaverita de azúcar que se ríe en la cara del asustado, con las manos en alto."""
    h = Hoja(25, 7); w = lambda x: sin(TAU * (t + x)); b = -1.6 * abs(w(0)); L = h.lienzo(); q = recto(0, 1 + b, .1 * w(.25), .78)
    for s in (-1, 1): mano_(L, q, .9, (s * 18.6, -5 - 3 * w(.25 * s + .2)), -pi / 2 + s * .35, AZUCAR, 1.1)
    calaca(L, q, .78, .25 + .75 * abs(w(0)), t); h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(3): u = (t + i / 3) % 1; petalo(L, (-15 + 15 * i + 2 * sin(TAU * u + i), 7 + 11 * u), TAU * u + i, 4 * (1 - .5 * u), (CEMPA, ROSA, LIMON)[i])
    h.lienzo(L.contorno()); return h
def posee_muertos(t):
    """Un esqueleto mariachi montado en el poseído como si fuera un toro, revoleando el sombrero."""
    h = Hoja(42, 8, 8); w = lambda x: sin(TAU * (t + x)); e = .84; m = .17 * w(0); L = h.lienzo(); q = lambda u, v: V(0, -13 + 1.5 * abs(w(.25))) + e * rot((u, v), m)
    L.p(CUERO, T([(-15, -2), (-8, 3.6), (0, 5), (8, 3.6), (15, -2)], 1.1, 1.1), R=1.4, luz=.08); S_ = V(17, -34 + 2 * w(.1)); charro(L, q, e, t, ((-7, -1 + w(.5)), S_ + V(-1.6, 4)), ((-15, 11 + 1.6 * w(.1)), (15, 11 - 1.6 * w(.1))), (-1.4, 1), -m * .6, .3 + .6 * abs(w(0)), False, dedos=(.9, -1.2), codo=(-1, -1))
    L.p(CUERO, C(q(-7, -1), (-5, 4), .8), tono=3, linea=False, corte=.4); sombrero(L, lambda u, v: q(*(S_ + V(3, -2) + .62 * rot((u, v), .5 + .5 * w(.15)))), e * .62, ROSA, LIMON, 27, t); h.lienzo(L.contorno()); return h
def golpe_posee_muertos(k, r=60):
    """Una piñata que revienta: conos de papel, caramelos, papelitos y pétalos."""
    h = Hoja(r, 16); L = h.lienzo(); z = min(1, .28 + 1.5 * k) ** .8; k < .4 and L.p(LIMON, P(*[pol(r * (.9 - 1.1 * k) * (1 if i % 2 == 0 else .46), i * pi / 9 + .1) for i in range(18)]), tono=3, linea=False, brilla=True); k < .26 and L.p(LIMON, E(0, 0, r * (.44 - k)), tono=4, linea=False, brilla=True); h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(26): a = TAU * (i + .5 * al(i, 2)) / 26; d = r * z * (.9 + .12 * al(i, 3)); l = 8.4 * (1 - .75 * k); l > 2 and petalo(L, pol(d, a), a + 2.4 * k * (1 if i % 2 else -1), l, (CEMPA, CEMPA, ROSA)[i % 3])
    confeti(L, [(*(pol(r * (.2 + .86 * k ** .6) * (.3 + .7 * al(i, 7)), TAU * al(i, 8)) + V(0, 9 * k * k)), TAU * (al(i, 9) + k * 1.4), 3.1 * (1 - .55 * k), i) for i in range(20)] if k > .1 else []); h.lienzo(L.contorno()); L = h.lienzo()
    if k < .13: pinata(L, (0, 0), r * .52, .2)
    else: k < .8 and pinata(L, (0, 0), r * .5 * (1 - .45 * k), .2 + k, max(0, 1 - .75 * ((k - .05) / .75) ** .6)); [caramelo(L, *(pol(r * (.14 + .74 * k ** .6) * (.55 + .45 * al(i, 4)), TAU * (i + .5) / 9) + V(0, 8 * k * k)), 7 * k + i, 4.4 * min(1, 1.9 - 1.9 * k), FIESTA[i % 6]) for i in range(9) if k < .95]
    h.lienzo(L.contorno()); return h


FUEGO_V = R5('5a1802 e0640c ffb020 ffe880 fffdf0'); CERA = R5('3a2a3a a8909c ece0d4 fffaf0 ffffff'); VELO = R5('0a2c4c 3c84b0 84c8e0 c8f0f8 fafeff'); PELO = R5('07060e 161226 2a2444 4a4070 7c70a8'); CATRINA = R5('1c0438 4c1482 8430c4 bc70f0 ecc8ff')
def vela(L, q, e, x, y, al_, t, r=2.6, R=CERA, F=FUEGO_V):
    """Vela encendida con la base en (x, y), que chorrea cera y tiembla."""
    g = lambda z: z * e; w = lambda z: sin(TAU * (t + z + x * .07)); L.p(R, P(q(x - r, y), q(x - r, y - al_), q(x + r, y - al_), q(x + r, y)), R=g(r), luz=.05); L.p(R, [C(q(x - r, y - al_ + .6), q(x - r, y - al_ * .5), g(.95)), C(q(x + r * .7, y - al_ + .6), q(x + r * .7, y - al_ * .66), g(.95))], R=g(1.4), luz=.1)
    f = lambda k: B(q(x - 2.5 * k, y - al_ - 2.2 * k), q(x + .9 * w(.1) * k, y - al_ - (9.4 + 1.4 * w(0)) * k), q(x + 2.5 * k, y - al_ - 2.4 * k), q(x, y - al_ + .2), n=5); L.p(F, f(1), tono=1, brilla=True); L.p(F, f(.72), tono=2, linea=False, brilla=True); L.p(F, f(.42), tono=4, linea=False, brilla=True)
def vela_muertos(L, q, e, t):
    """Calavera de azúcar con una vela en la cabeza, sobre flores de cempasúchil."""
    w = lambda x: sin(TAU * (t + x)); b = .8 * w(0); cempa(L, q(-13, 14), 5.6 * e, .2); cempa(L, q(13, 14), 5.6 * e, .7); vela(L, q, e, 0, -14 + b, 12, t, 3.2); calaca(L, lambda u, v: q(u, v + b), e, .2 + .3 * max(0, w(.2)), t, FUEGO_V); L.p(CERA, [C(q(x, -15 + b), q(x * 1.2, y + b), 1.5 * e, 1.2 * e) for x, y in ((-4.4, -10), (0, -12.6), (4.8, -8.6))], R=1.6 * e, luz=.1); cempa(L, q(-5, 17), 5 * e, .4); cempa(L, q(5.6, 17.4), 5 * e, .1)
def llorona(L, q, e, t):
    """Mujer fantasma con velo y pelo largo que llora con una vela en las manos; abajo se hace niebla. Unos 78 px de alto con e = 1."""
    g = lambda r: r * e; w = lambda x: sin(TAU * (t + x)); b = 1.6 * w(0); Q = lambda u, v: q(u, v + b); H = lambda u, v: Q(u + .6 * w(.1), v - 22)
    L.p(VELO, B(H(0, -15), H(11, -11), H(16, 2), Q(19 + w(.2), 0), Q(22 + 2 * w(.3), 22), Q(15, 20 + w(.1)), Q(0, 24), Q(-15, 20 + w(.5)), Q(-22 + 2 * w(.8), 22), Q(-19 + w(.7), 0), H(-16, 2), H(-11, -11), n=5), R=g(12), luz=-.12)
    L.p(VELO, B(Q(-8, -12), Q(8, -12), Q(12, 4), Q(16, 24), Q(19 + 2 * w(.1), 36), Q(12 + 2 * w(.25), 32), Q(8 + 1.6 * w(.4), 42), Q(2, 34), Q(-5 + 1.6 * w(.55), 43), Q(-10, 33), Q(-18 + 2 * w(.7), 38), Q(-16, 24), Q(-12, 4), n=5), R=g(12), luz=.05); [L.p(VELO, T([Q(x * .4, 2), Q(x * .8, 18), Q(x + 1.4 * w(.1 * x), 33)], g(.8), g(1.2)), tono=1, linea=False, dentro=VELO) for x in (-12, -4.6, 4, 11.6)]
    for s in (-1, 1): L.p(PELO, T([H(s * 5, -9), H(s * 10.4, 0), H(s * 11 + w(.2 * s), 12), H(s * 9.4 + 1.4 * w(.2 * s + .1), 27)], g(4.4), g(1.8)), R=g(5), luz=.04)
    L.p(CERA, B(H(0, -11), H(7, -8), H(8.6, 0), H(5.6, 8), H(0, 11.4), H(-5.6, 8), H(-8.6, 0), H(-7, -8), n=5), R=g(8), luz=-.02); L.p(PELO, [B(H(0, -11.6), H(8, -8.4), H(9.8, 1), H(6.4, -4.4), H(0, -7.4), n=4), B(H(0, -11.6), H(-8, -8.4), H(-9.8, 1), H(-6.4, -4.4), H(0, -7.4), n=4)], R=g(5), luz=.05)
    for s in (-1, 1):
        L.p(HOYO, E(*H(s * 3.9, .4), g(2.7), g(3)), tono=0, linea=False); L.p(ALMA, E(*H(s * 3.9, .8), g(1.4)), tono=3, linea=False, brilla=True, corte=.4); L.p(PELO, C(H(s * 2, -4.4), H(s * 6.2, -2.8), g(.6)), tono=1, linea=False, corte=.4); L.p(ALMA, C(H(s * 4.2, 3.4), H(s * 4.7, 9), g(.95), g(.8)), tono=2, linea=False, brilla=True, corte=.4)
        for i in range(2): u = (t * 2 + i / 2 + .25 * s) % 1; L.p(ALMA, E(*H(s * 4.7 + s * .6 * u, 9 + 17 * u), g(1.5 * (1 - .4 * u)), g(2.1 * (1 - .4 * u))), tono=3, linea=False, brilla=True, corte=.4)
    L.p(HOYO, E(*H(0, 6.4), g(1.9), g(2.3 + .7 * w(.1))), tono=0, linea=False)
    L.p(VELO, B(H(0, -16), H(10, -12.6), H(15, -1), H(17, 15), H(12.6, 9), H(10.6, -2), H(6, -8.6), H(0, -10.8), H(-6, -8.6), H(-10.6, -2), H(-12.6, 9), H(-17, 15), H(-15, -1), H(-10, -12.6), n=5), R=g(5), luz=.12); [florcita(L, H, x, y, 3.5, (ROSA, AZUCAR, ROSA)[i], LIMON, 5, .3 * i) for i, (x, y) in enumerate(((-7.4, -12), (0, -14.6), (7.4, -12)))]
    vela(L, Q, e, 0, 3, 8, t, 2.3); [(L.p(VELO, C(Q(s * 9, -7), Q(s * 4, 3), g(4.4), g(3.4)), R=g(4), luz=.1), L.p(CERA, E(*Q(s * 1.8, 3.6), g(2.4), g(2)), R=g(2), luz=.04)) for s in (-1, 1)]
def catrina(L, q, e, t):
    """La Catrina: esqueleto elegante con vestido de gala, abanico y un sombrerazo lleno de flores y plumas. Unos 96 px de alto con e = 1."""
    g = lambda r: r * e; w = lambda x: sin(TAU * (t + x)); b = .9 * w(0); Q = lambda u, v: q(u, v + b); H = lambda u, v: Q(u + .8 * w(.1), v - 27); A = rumbos(q)
    L.p(CATRINA, B(q(-7, 4 + b), q(7, 4 + b), q(14, 20), q(24, 41 + w(.1)), q(12, 45), q(0, 43.4), q(-12, 45), q(-24, 41 + w(.4)), q(-14, 20), n=5), R=g(14), luz=.02)
    for j, (y, l, R) in enumerate(((14, 12.4, ROSA), (25, 17.4, TURQ), (36.4, 22.4, LIMON))): n = 5 + 2 * j; [L.p(R, E(*q(l * (2 * (i + .5) / n - 1), y + 2.6 * (1 - (2 * (i + .5) / n - 1) ** 2) + b * .5), g(l / n * 1.18), g(2.9)), R=g(3), luz=.05) for i in range(n)]
    L.p(CATRINA, B(Q(-8.6, -14), Q(8.6, -14), Q(6, -4), Q(8, 6), Q(-8, 6), Q(-6, -4), n=4), R=g(7), luz=.07); L.p(LIMON, [C(Q(-2.6, y), Q(2.6, y + 2), g(.6)) for y in (-10, -6, -2)], tono=3, linea=False, corte=.4, dentro=CATRINA); L.p(AZUCAR, [C(Q(-6, -16.4), Q(6, -16.4), g(1.5)), C(Q(0, -20), Q(0, -14.4), g(2))], R=g(2), luz=.05); L.p(LIMON, [E(*Q(x, -14.6 + .1 * (4 - abs(x))), g(1)) for x in (-5, -2.5, 0, 2.5, 5)], tono=3, linea=False, corte=.36)
    # brazo en la cintura y abanico
    L.p(CATRINA, E(*Q(-10, -12), g(5.2), g(4.6)), R=g(5), luz=.1); L.p(AZUCAR, [C(Q(-12, -9), Q(-18, 1), g(1.7)), C(Q(-18, 1), Q(-9, 4), g(1.6))], R=g(1.8), luz=.03); m = V(20, -13 + 1.2 * w(.2)); f = .16 * w(.2)
    for i in range(7): a = -pi / 2 + .5 + f + (i - 3) * .36; p0, p1, p2 = m, m + pol(15.6, a - .17), m + pol(15.6, a + .17); L.p((ROSA, LIMON)[i % 2], P(Q(*p0), Q(*p1), Q(*(m + pol(17.4, a))), Q(*p2)), R=g(8), luz=.06); L.p(HOYO, E(*Q(*(m + pol(12.4, a))), g(.9)), tono=2, linea=False, corte=.4)
    L.p(AZUCAR, [C(Q(12, -9), Q(17, -3), g(1.7)), C(Q(17, -3), Q(*m), g(1.6))], R=g(1.8), luz=.05); L.p(CATRINA, E(*Q(10, -12), g(5.2), g(4.6)), R=g(5), luz=.12); L.p(AZUCAR, E(*Q(*m), g(2.6)), R=g(2.4), luz=.08)
    for s in (-1, 1): L.p(PELO, T([H(s * 7, -6), H(s * 11, 3), H(s * 10.6 + .8 * w(.2 * s), 12), H(s * 13 + w(.2 * s), 17)], g(3.6), g(1.3)), R=g(4), luz=.04)
    calaca(L, lambda u, v: H(.76 * u, .76 * v), e * .76, .1 + .12 * max(0, w(.3)), t, TURQ, (MORA, ROSA), fino=True); L.p(ROJO, B(H(-3.4, 6.6), H(0, 5.8), H(3.4, 6.6), H(0, 8.8), n=3), tono=2, linea=False)
    # sombrero
    for j, (a, l, R) in enumerate(((-2.2, 25, TURQ), (-1.85, 29, MORA), (-1.5, 26, ROSA))): pluma(L, H(7 - 3 * j, -15), a + .08 * w(.1 * j), g(l), g(3.8), R, .06)
    K = lambda u, v: H(*(V(0, -11.6) + rot((u, v), -.07))); L.p(CATRINA, B(K(-30, 1 + w(.1)), K(-18, -5), K(0, -7), K(18, -5), K(30, 1 - w(.1)), K(17, 5.4), K(0, 6.6), K(-17, 5.4), n=6), R=g(6), luz=.02); L.p(LIMON, T([K(30 * u, 6.4 - 5 * abs(u) ** 1.7) for u in np.linspace(-.93, .93, 13)], g(.75), g(.75)), tono=3, linea=False, corte=.4, dentro=CATRINA)
    L.p(CATRINA, B(K(-11.6, -3), K(-10, -12), K(0, -15), K(10, -12), K(11.6, -3), K(0, .6), n=5), R=g(9), luz=.07)
    for i, (x, y, r, R) in enumerate(((-15.4, -3.4, 5, ROSA), (15.4, -3.4, 5, TURQ), (-7.6, -4.4, 5.6, CEMPA), (8, -4.6, 5.6, ROSA), (0, -3.4, 6.6, LIMON))): cempa(L, K(x, y), g(r), i, CEMPA) if R is CEMPA else florcita(L, K, x, y, r, R, CEMPA if R is LIMON else LIMON, 6, i)
def ronda_muertos(t, nv):
    """Calaveras con una vela en la cabeza; en el nivel 3 es La Llorona y en el 6, La Catrina."""
    h = Hoja({1: 26, 2: 32, 3: 42}[nv], 8, {1: 6, 2: 12, 3: 18}[nv]); L = h.lienzo(); [vela_muertos, llorona, catrina][nv - 1](L, recto(0, {1: 9, 2: 2, 3: 9}[nv], 0, {1: .8, 2: .8, 3: .84}[nv]), {1: .8, 2: .8, 3: .84}[nv], t); h.lienzo(L.contorno()); return h


def trompeta(L, q, e):
    """Trompeta de mariachi con la campana hacia +u: unos 56 px con e = 1. La campana termina en (28, 0)."""
    g = lambda r: r * e; L.p(CORONA_, [C(q(-26, -3), q(8, -3), g(1.9)), C(q(-14, 5), q(8, 5), g(1.8)), C(q(-14, -3), q(-18, 1), g(1.8)), C(q(-18, 1), q(-14, 5), g(1.8)), C(q(8, 5), q(12, 1), g(1.8)), C(q(12, 1), q(8, -3), g(1.8))], R=g(2), luz=.05)
    L.p(CORONA_, B(q(4, -5), q(14, -5.6), q(22, -9), q(28, -14), q(29, 0), q(28, 8), q(22, 3), q(14, -.6), q(4, -1), n=5), R=g(6), luz=.07); L.p(CORONA_, B(q(27, -13.4), q(30, -9), q(30.6, -3), q(30, 3), q(27, 7.4), q(24.6, 2), q(24, -3), q(24.6, -8), n=4), tono=1, linea=False); L.p(CORONA_, T([q(27.6, -14), q(30.6, -8), q(31.2, -3), q(30.6, 2), q(27.6, 8)], g(1), g(1)), tono=4, linea=False)
    L.p(CORONA_, [C(q(-26, -3), q(-29, -3), g(1.9), g(3))], R=g(2.4), luz=.1); [L.p(CORONA_, [C(q(x, -3), q(x, 6), g(2.2)), C(q(x, -3), q(x, -9), g(1))], R=g(2.4), luz=.1) for x in (-9, -3, 3)]; [L.p(ROSA, E(*q(x, -9.4), g(1.9), g(1.3)), tono=2) for x in (-9, -3, 3)]
def grito_muertos(t):
    """Trompetas de mariachi que tocan hacia afuera: ondas de colores, notas y pétalos."""
    h = Hoja(44, 8); w = lambda x: sin(TAU * (t + x)); L = h.lienzo()
    for i in range(3): u = (t + i / 3) % 1; arcos_(L, (-34, 2), [(50 + 28 * u, 7 * sin(pi * (.1 + .85 * u)), 2), (48.4 + 28 * u, 2.6 * sin(pi * (.1 + .85 * u)), 3)], .58, 12, (ROSA, TURQ, LIMON)[i])
    h.lienzo(L.contorno()); L = h.lienzo(); [nota(L, -18 + 20 * u + 8 * (s > 0), s * (20 + 9 * u) + (0 if s < 0 else 6), .95 * (1 - .3 * u), (MORA, LIMA)[s > 0], .2 * sin(TAU * u), s < 0) for s, u in ((-1, (t + .1) % 1), (1, (t + .6) % 1)) if u < .9]
    q = lambda u, v: V(-14 + 1.2 * w(0), 1) + .78 * rot((u, v), .05 * w(.2)); trompeta(L, q, .78); [(L.p(AZUCAR, C(q(x, 9), q(x + 1, 3.4), 1.3), R=1.4, luz=.06)) for x in (-10, -6.6, -3.2, .2)]; L.p(AZUCAR, E(*q(-5, 10.6), 5, 3), R=3, luz=.02); L.p(CHARRO, C(q(-7, 13), q(-20, 22), 3.4, 3.8), R=4, luz=.05); L.p(LIMON, C(q(-9.4, 11.4), q(-5.6, 15.4), .8), tono=3, linea=False, dentro=CHARRO); h.lienzo(L.contorno()); return h
def monarca(L, q, e, ab, R=CEMPA):
    """Mariposa monarca vista de arriba que vuela hacia +u: unos 46 px de punta a punta con e = 1. ab: cuánto abre las alas."""
    g = lambda r: r * e
    for s in (-1, 1):
        A = lambda u, v: q(u, s * (1.2 + v * ab)); k = lambda ps, n=4: B(*[A(*p) for p in ps], n=n); vena = lambda a, b_: L.p(NADA, C(A(*a), A(*b_), g(.8), g(.5)), tono=1, linea=False, corte=.42)
        L.p(R, k(((-1, 0), (-3, 9), (-9, 15.6), (-16, 14), (-17, 6), (-10, .6))), R=g(7), luz=.02); L.p(NADA, [C(A(-6, 15), A(-12, 16.4), g(1.9)), C(A(-12, 16.4), A(-17, 12), g(2)), C(A(-17, 12), A(-17.4, 6), g(1.7))], tono=1, linea=False, dentro=R); [vena((-3, 1), c) for c in ((-7, 14), (-13, 12), (-15, 6))]
        L.p(R, k(((4, 0), (10, 8), (13.4, 17), (10, 22), (3, 18), (-3, 11), (-3, 1))), R=g(8), luz=.07); L.p(NADA, [C(A(11, 9), A(13.6, 17), g(2)), C(A(13.6, 17), A(10, 22), g(3.4)), C(A(10, 22), A(2, 18), g(2.2)), C(A(4, 0), A(11, 9), g(1.2))], tono=1, linea=False, dentro=R); [vena((0, 1), c) for c in ((9, 14), (5.4, 18), (-1, 13))]
        [L.p(AZUCAR, E(*A(*c), g(1)), tono=4, linea=False, corte=.36) for c in ((11.4, 17.6), (8.4, 19.8), (4.6, 18), (-9, 15.4), (-14.4, 14), (-16.8, 9.4))]
    L.p(NADA, C(q(3, 0), q(-9, 0), g(2.1), g(1.1)), R=g(2), luz=.1); L.p(AZUCAR, E(*q(6, 0), g(3.3), g(3)), R=g(3), luz=.08); [L.p(HOYO, E(*q(6.8, s * 1.4), g(.95)), tono=0, linea=False, corte=.4) for s in (-1, 1)]; [L.p(NADA, T([q(8.4, s), q(12, s * 2.6), q(14.6, s * 5)], .6, .6), tono=2, linea=False) for s in (-1, 1)]
def alma_muertos(t):
    """Una monarca, que es como vuelven las almas, con una calaverita por cabeza y una estela de pétalos."""
    h = Hoja(31, 7); petalos(h, t, -8, 20, 12, 6, 3, 4.2); L = h.lienzo(); ab = .34 + .66 * abs(cos(pi * t)); monarca(L, recto(7, 0, .06 * sin(TAU * t), .82), .82, ab); h.lienzo(L.contorno()); return h
def calavera_alada(L, q, e, t, ab=.3, R=(TURQ, ROSA, LIMON), hat=False):
    """Calavera de azúcar con alas de plumas de colores: unos 60 px de ala a ala con e = 1."""
    A = rumbos(q); f = cos(TAU * t); g = lambda r: r * e
    for s in (-1, 1):
        for c in (0, 1):
            for j in range(5 - c): a = lerp(-.75, .62, j / 4) - .62 * f; d = (s * cos(a), sin(a)); pluma(L, q(s * (11 - 2 * c), -2 + 1.4 * j), A(d), g((21 - 1.7 * j) * (1 - .36 * c)), g(3.3), R[(j + c) % len(R)], .02 + .07 * c, c == 0)
    calaca(L, q, e, ab, t, fino=True)
def suelta_muertos(t):
    """El alma del que murió: una calaverita con alas."""
    h = Hoja(30, 7); petalos(h, t, 0, 22, 20, 5, 5, 4.4); L = h.lienzo(); w = lambda x: sin(TAU * (t + x)); calavera_alada(L, recto(4, 1.4 - 1.4 * cos(TAU * t), .08, .68), .68, t, .3 + .3 * w(.2)); h.lienzo(L.contorno()); return h


def cadena_muertos(t, nv):
    """Guirnalda de papel picado; en el nivel 3 suma flores y lamparitas, y en el 6 es una trenza gruesa de flores con calaveras de azúcar."""
    w, a = {1: (66, 36), 2: (90, 48), 3: (112, 66)}[nv]; h = tira(w, a); L = h.lienzo(); W = lambda x: sin(TAU * (t + x))
    if nv < 3:
        n = {1: 4, 2: 5}[nv]; e = {1: 1.14, 2: 1.26}[nv]; f = lambda x: {1: -11, 2: -11}[nv] + 4 * sin(pi * ((x / w + .5) % 1)) + 1.2 * W(.2); L.p(CERA, T([(x, f(x)) for x in np.linspace(-w / 2 - 4, w / 2 + 4, 40)], .9, .9), tono=2)
        for i in range(n):
            for x in sigue(w, (i + .5) / n * w - w / 2): papel(L, recto(x, f(x), .06 * W(i / n), e), FIESTA[i % 6], t + i / n, calado=i)
        if nv > 1:
            for i in range(n):  # lamparitas que se prenden por turnos
                for x in sigue(w, i / n * w - w / 2): on = (i + int(t * 8)) % 2; R = (LIMON, TURQ, ROSA, LIMA, MORA)[i]; L.p(R, E(x, f(x) + 4.4, 2.8, 3.4), tono=3 if on else 1, brilla=bool(on)); on and L.p(R, E(x - .6, f(x) + 3.8, 1.2), tono=4, linea=False, brilla=True)
            h.lienzo(L.contorno()); L = h.lienzo(); [cempa(L, (x, f(x) + .6), r, .3 * W(.1) + i) for i, (u, r) in enumerate(((0, 7.4), (.4, 5.6), (.6, 5.6))) for x in sigue(w, (u - .5) * w + w * .1)]
    else:
        f = lambda x: -12 + 3.4 * sin(TAU * (x / w + .5 - t)); n = 7
        for i in range(n):
            for x in sigue(w, (i + .5) / n * w - w / 2): papel(L, recto(x, f(x) + 6, .07 * W(i * 3 / n), 1.3), FIESTA[i % 6] if i < 6 else LIMON, t + i / n, calado=i)
        for i in range(n):  # lamparitas que se prenden por turnos
            for x in sigue(w, i / n * w - w / 2): on = (i + int(t * 8)) % 2; R = (LIMON, TURQ, ROSA, LIMA, MORA, CEMPA, TURQ)[i]; L.p(R, E(x, f(x) + 12, 2.9, 3.6), tono=3 if on else 1, brilla=bool(on)); on and L.p(R, E(x - .6, f(x) + 11.4, 1.2), tono=4, linea=False, brilla=True)
        h.lienzo(L.contorno()); L = h.lienzo()
        for i in range(8):
            for x in sigue(w, (i + .5) / 8 * w - w / 2): i % 4 != 1 and cempa(L, (x, f(x) + (1.4 if i % 2 else -1.4)), 9.4, .2 * W(.1) + i, (CEMPA, CEMPA, CEMPA, ROSA)[i % 4])
        h.lienzo(L.contorno()); L = h.lienzo()
        for i in (1, 5):
            for x in sigue(w, (i + .5) / 8 * w - w / 2): calaca(L, recto(x, f(x) + 2, .09 * W(i * .1), .86), .86, .25 + .6 * max(0, W(i * .12)), t, LIMON, (ROSA, TURQ) if i < 3 else (TURQ, ROSA))
    h.lienzo(L.contorno()); return h
XOLO = R5('120a1e 3c2850 70508a a886bc dcc4e6')
def xolo(L, q, e, t, flores=3):
    """Perro xolo pintado de esqueleto que galopa hacia +u, el que guía a las almas: unos 62 px de la cola al hocico con e = 1."""
    g = lambda r: r * e; c = cos(TAU * t); b = -2.4 * sin(TAU * t); k = lambda u, v: q(u, v + b)
    def pata(o, m, s, luz): o, m = V(*o), V(*m); j, m = ik(o, m, 9.4, 9.4, s); L.p(XOLO, [C(k(*o), k(*j), g(3.4), g(2.2)), C(k(*j), k(*m), g(2.2), g(1.5)), C(k(*m), k(*(m + V(3, .6))), g(1.7), g(1.4))], R=g(3), luz=luz); L.p(AZUCAR, [C(k(*lerp(o, j, .3)), k(*lerp(o, j, .8)), g(.8)), C(k(*lerp(j, m, .2)), k(*lerp(j, m, .8)), g(.7))], tono=3, linea=False, corte=.4, dentro=XOLO)
    for d, luz in ((.8, -.14), (0, .03)):
        c_ = cos(TAU * t + d); s_ = sin(TAU * t + d)
        if d == 0: L.p(XOLO, B(k(-18, -6), k(-8, -7), k(6, -9), k(14, -9), k(15, -1), k(9, 4), k(0, 1), k(-9, .6), k(-17, 3), k(-20, -1), n=5), R=g(8), luz=.03); [L.p(AZUCAR, T([k(x, -7.4 - .1 * x), k(x + 2, -3), k(x - .6, 2 + .1 * x)], g(.9), g(.7)), tono=3, linea=False, corte=.4, dentro=XOLO) for x in (-1, 3.4, 7.8)]; L.p(AZUCAR, T([k(-17, -4), k(-6, -5), k(8, -7)], g(.8), g(.8)), tono=3, linea=False, corte=.4, dentro=XOLO)
        pata((-15, -1), (-15 - 13 * c_, 13 - 3 * max(0, s_)), -1, luz); pata((11, -1), (12 + 13 * c_, 13 - 3 * max(0, -s_)), 1, luz)
    L.p(XOLO, T([k(-18, -5), k(-25, -9 + 2 * c), k(-31, -8 + 4 * c), k(-36, -12 + 4 * c)], g(2), g(.8)), R=g(2), luz=.05)
    H = lambda u, v: k(u + .8 * c, v); L.p(XOLO, C(H(11, -6), H(19, -15), g(5.4), g(4)), R=g(5), luz=.03)
    L.p(XOLO, P(H(16, -18), H(11, -29), H(20, -22)), R=g(4), luz=-.08); L.p(XOLO, B(H(14.6, -16), H(18, -21.4), H(24, -20.4), H(29, -16.4), H(36, -14), H(36.6, -11), H(29, -10), H(20, -10), n=5), R=g(6), luz=.06); L.p(XOLO, P(H(18, -20), H(15.6, -32), H(23.4, -21)), R=g(4), luz=.05); L.p(ROSA, P(H(18.6, -21.6), H(16.8, -28.6), H(21.4, -22)), tono=1, linea=False)
    L.p(AZUCAR, B(H(17.4, -16), H(20, -19.6), H(25, -18.6), H(30, -15), H(34.6, -12.6), H(28, -11), H(20.6, -12.4), n=4), R=g(5), luz=.06, linea=False, dentro=XOLO); L.p(HOYO, E(*H(23.6, -15.4), g(2.4)), tono=0, linea=False); L.p(LIMON, E(*H(23.9, -15.4), g(1.3)), tono=3, linea=False, brilla=True, corte=.4); L.p(HOYO, E(*H(35.6, -13.4), g(1.5)), tono=0, linea=False); [L.p(HOYO, C(H(x, -11.8), H(x + .3, -10.4), g(.5)), tono=1, linea=False, corte=.4) for x in (27, 29.4, 31.8)]
    for i in range(flores): u = (i + .5) / flores; cempa(L, H(*(lerp(V(9.4, -10.6), V(18, -4.4), u))), g(4.2), i, (CEMPA, ROSA, CEMPA)[i % 3])
def lleva_muertos(t, nv):
    """Un perro xolo lleva la guirnalda de un enemigo al otro; en el nivel 6 corre con una estela de flores."""
    e = {1: .7, 2: .84, 3: .98}[nv]; h = Hoja({1: 32, 2: 40, 3: 46}[nv], 8); nv > 2 and fuego_fatuo(h, [(-20, y, pi + .2 * sin(TAU * (t + i * .3)), 22 + 4 * sin(TAU * (t + i * .4)), 5) for i, y in enumerate((-6, 1, 8))], CEMPA); L = h.lienzo(); xolo(L, recto(-1, 6 * e, 0, e), e, t); h.lienzo(L.contorno()); return h
def golpe_muertos(k, nv):
    """Se abre una flor de cempasúchil; en el nivel 3 sale una calavera con maracas y en el 6, un mariachi que toca la guitarra."""
    r = {1: 20, 2: 25, 3: 29}[nv]; h = Hoja(r, 20); L = h.lienzo(); z = min(1, .34 + 2.4 * k); k < .5 and L.p((LIMON, ROSA, LIMON)[nv - 1], P(*[pol(r * (1.16 - 1.1 * k) * (1 if i % 2 == 0 else .5), i * pi / 9 + .1) for i in range(18)]), tono=3, linea=False, brilla=True); h.lienzo(L.contorno()); L = h.lienzo()
    for i in range(8 + 3 * nv): a = TAU * (i + .5 * al(i, 2)) / (8 + 3 * nv); l = (5.6 + .7 * nv) * (1 - .6 * k); l > 2 and petalo(L, pol(r * (.34 + .86 * k ** .6) * (.8 + .3 * al(i, 3)), a), a + 3 * k, l, (CEMPA, ROSA, CEMPA, LIMON)[i % 4])
    nv > 1 and confeti(L, [(*(pol(r * (.3 + .86 * k ** .6) * (.5 + .6 * al(i, 7)), TAU * al(i, 8))), TAU * (al(i, 9) + k), 2.6 * (1 - .5 * k), i) for i in range(5 * nv)] if k > .1 else []); h.lienzo(L.contorno()); d = Hoja(r, 20); L = d.lienzo(); e = {1: 1, 2: .76, 3: .76}[nv] * z
    if nv == 1: cempa(L, (0, 0), 14.6 * z, .8 * k)
    elif nv == 2: m = .34 * sin(TAU * k * 2.6); [maraca(L, recto(s * 17 * z, 9 * z, s * .42 + m, e * 1.06), e * 1.06, (TURQ, LIMA)[s > 0], (ROSA, LIMON)[s > 0]) for s in (-1, 1)]; calaca(L, recto(0, -1, m * .4, e * .94), e * .94, .3 + .7 * abs(sin(TAU * k * 2.6)), k, fino=True)
    else: m = 3 * sin(TAU * k * 2.6); charro(L, recto(0, 15 * z, .05 * m / 3, e), e, k, ((-4, -5 + m), (15.4, -14.6)), ((-8, 16), (8, 16)), (m * .3, 0), 0, .4 + .6 * abs(m / 3), dedos=(.3, -1)); guitarra(L, recto(0, 9.6 * z, -.42, e), e); [L.p(AZUCAR, C((-4 * e + i * 1.9 - 4, (9 + m) * z), (-3 * e + i * 1.9 - 3, (13 + m) * z), 1), R=1.2, luz=.08) for i in range(4)]
    d.lienzo(L.contorno()); pega(h, deshace(d, max(0, (k - .55) / .4), sem=nv))
    if nv > 2 and k < .9: L = h.lienzo(); [nota(L, s * r * (.62 + .3 * k) - 4, -r * (.5 + .4 * k) + 6 * (s > 0), 1.05 * min(1, 1.9 - 2 * k), R, .2 * s, s > 0) for s, R in ((-1, TURQ), (1, ROSA))]; h.lienzo(L.contorno())
    return h


# ═══ Piratas ═══
VERDE = R5('04302a 0a8258 22e08a 92ffc4 f2fff6'); HUESOV = R5('10302e 5a8e84 a4d8c0 e2fae8 ffffff'); PANO = R5('300610 861426 d42c38 ff7468 ffd0bc'); MAD = R5('0c0a14 2c2430 54403e 8a6650 c49c74'); TRAPO = R5('07070e 1a1a2a 32324c 585c7c 98a0bc')
SABLE = R5('101826 48587a 92a8c8 d4e4f4 ffffff'); CASACA = R5('0a0c20 1c2458 30408c 5870c0 a4b8ec'); BARBA = R5('06060c 16141e 2c2834 4c4658 7e7890'); HIERRO = R5('080a12 20242e 3e4654 6c7888 a8b8c4')
def craneo_p(L, q, e, ab=0., parche=True, R=HUESOV, t=0.):
    """Calavera pirata de frente: unos 26 px de ancho con e = 1 y el medio en (0, 0)."""
    g = lambda r: r * e; y = 4.4 * ab; w = sin(TAU * t); L.p(R, B(q(-6.4, 5), q(6.4, 5), q(6, 11 + y), q(3, 13.6 + y), q(-3, 13.6 + y), q(-6, 11 + y), n=4), R=g(5), luz=-.04); ab > .12 and L.p(HOYO, P(q(-5, 7.4), q(5, 7.4), q(4.6, 8 + y), q(-4.6, 8 + y)), tono=0, linea=False)
    L.p(R, B(q(0, -14), q(8.6, -12), q(13, -4), q(11.4, 3.4), q(7.4, 8), q(-7.4, 8), q(-11.4, 3.4), q(-13, -4), q(-8.6, -12)), R=g(11), luz=.06)
    for s in (-1, 1):
        if parche and s > 0: L.p(BARBA, [C(q(-12, -9), q(12.4, -3.4), g(.95))], tono=1, linea=False, dentro=R); L.p(BARBA, B(q(1.8, -5), q(5.6, -6.2), q(9.8, -4.4), q(9, .8), q(5.4, 3), q(2.2, .6), n=4), R=g(4), luz=.05); continue
        L.p(HOYO, red(q, s * 5.4, -1.4, 3.8, 4.1), tono=0, linea=False); L.p(VERDE, red(q, s * 5.3, -1.1, 2 + .3 * w, n=8), tono=3, linea=False, brilla=True, corte=.4)
    L.p(HOYO, P(q(0, 1.8), q(1.9, 4.8), q(0, 4.2), q(-1.9, 4.8)), tono=0, linea=False, corte=.4); L.p(HOYO, [C(q(x, 6), q(x, 8.2), g(.5)) for x in ((-4.4, -2.2, 0, 2.2, 4.4) if e > .6 else (-3, 0, 3))], tono=1, linea=False, corte=.4); ab > .12 and L.p(HOYO, [C(q(x, 8.2 + y), q(x, 10.2 + y), g(.5)) for x in ((-3.2, -1.1, 1.1, 3.2) if e > .6 else (-1.6, 1.6))], tono=1, linea=False, corte=.4); L.p(CORONA_, E(*q(-12.6, 6), g(1.8)), R=g(1.6), luz=.1)
def panuelo(L, q, e, t, R=PANO):
    """Pañuelo atado a la cabeza, con el nudo atrás y las puntas al viento."""
    g = lambda r: r * e; w = lambda x: sin(TAU * (t + x)); [L.p(R, T([q(-11.6, -6), q(-18, -7 + d + 1.2 * w(.1 * d)), q(-24 - d * .3, -5 + 1.9 * d + 2 * w(.1 * d + .2))], g(2.5), g(1.5)), R=g(2.4), luz=-.04 + .02 * d) for d in (3.4, -1)]; L.p(R, E(*q(-12, -6), g(2.8)), R=g(2.6), luz=.04)
    L.p(R, B(q(-13.4, -4.6), q(-11.6, -12), q(-3, -17), q(5, -16), q(12, -11), q(13.4, -4.8), q(6, -7.6), q(-4, -8), n=5), R=g(8), luz=.05); [L.p(HUESO, E(*q(x, y), g(1.15)), tono=3, linea=False, corte=.36, dentro=R) for x, y in ((-7.6, -11.4), (-1.4, -13.4), (4.8, -12), (9.6, -8.6), (-9.8, -7.2), (1.6, -9.6))]
def tricornio(L, q, e, t=0., R=TRAPO, calavera=True, pluma_=None):
    """Sombrero de tres puntas apoyado en (0, 0), con ribete de oro: unos 44 px de ancho con e = 1."""
    g = lambda r: r * e; A = rumbos(q)
    if pluma_: pluma(L, q(10, -9), A((-.9 + .1 * sin(TAU * t), -1)), g(21), g(3.9), pluma_, .06); pluma(L, q(12, -8), A((-.4 + .1 * sin(TAU * (t + .1)), -1)), g(17), g(3.3), pluma_, .1)
    L.p(R, B(q(-12, -3), q(-9, -12), q(0, -15), q(9, -12), q(12, -3), q(0, 0), n=5), R=g(8), luz=.03); f = B(q(-23, -6), q(-14, -9.6), q(0, -12.4), q(14, -9.6), q(23, -6), q(14, 1), q(0, 3.6), q(-14, 1), n=6); L.p(R, f, R=g(7), luz=.05)
    L.p(CORONA_, T([q(-22.4, -6.2), q(-14, -9.6), q(0, -12.2), q(14, -9.6), q(22.4, -6.2)], g(.95), g(.95)), tono=3, linea=False, corte=.4)
    if calavera: L.p(HUESO, [C(q(-5.4, -1.2), q(5.4, -6.6), g(.9)), C(q(5.4, -1.2), q(-5.4, -6.6), g(.9))], tono=2, linea=False, corte=.4, dentro=R); L.p(HUESO, [E(*q(0, -5), g(3.5), g(3.2)), C(q(-1.3, -2.4), q(1.3, -2.4), g(1.1))], tono=3, linea=False, dentro=R); [L.p(R, E(*q(s * 1.4, -4.9), g(.95)), tono=0, linea=False, corte=.4) for s in (-1, 1)]
def sable(L, q, e, l=34., R=SABLE, brillo=0.):
    """Sable pirata: el puño en (0, 0) y la hoja curva hacia +u."""
    g = lambda r: r * e; L.p(MAD, C(q(-6, 1), q(0, 0), g(1.7)), R=g(1.7), luz=.05); L.p(R, B(q(2, -2), q(l * .5, -4.4), q(l * .86, -2.6), q(l, 3.4), q(l * .8, 2.6), q(l * .46, 1.4), q(2, 2), n=5), R=g(3), luz=.06); L.p(R, T([q(5, -1.2), q(l * .5, -3), q(l * .84, -1.4)], g(.5), g(.5)), tono=4, linea=False, corte=.4, brilla=brillo > 0); L.p(CORONA_, B(q(1.4, -4.4), q(3.4, 0), q(1.6, 4.6), q(-3, 5), q(-7, 2.6), q(-5.6, 2), q(-1, 2.6), q(.4, 0), n=4), R=g(2), luz=.08)
def garfio(L, q, e, R=SABLE): g = lambda r: r * e; L.p(CORONA_, C(q(-3, 0), q(0, 0), g(3)), R=g(2.6), luz=.05); L.p(R, T([q(1, 0), q(5, -.6), q(9.4, -4), q(10, -8.6), q(6.6, -11), q(3.4, -9)], g(1.5), g(.6)), R=g(1.5), luz=.1)
def moneda(L, x, y, r, f=1., R=CORONA_):
    """Moneda de oro que gira; f: cuánto se ve de frente."""
    a = max(.32, abs(f)); L.p(R, E(x, y, r * a, r), R=r, luz=.08); a > .55 and r > 2.2 and L.p(R, E(x, y, r * a * .55, r * .55), tono=1, linea=False, corte=.4); a > .55 and r > 2.2 and L.p(R, E(x - r * .1, y - r * .1, r * a * .4, r * .4), tono=3, linea=False, corte=.4)
def espectro_p(L, q, e, t, ab=.5):
    """Capitán fantasma que embiste sable en mano; de la cintura para atrás es humo verde. Unos 100 px de la cola a la punta del sable con e = 1."""
    g = lambda r: r * e; w = lambda x: sin(TAU * (t + x)); b = 1.4 * w(0); Q = lambda u, v: q(u, v + b)
    for d, tn in ((0, 1), (1, 2), (2, 3)): c = [V(0, 7), V(-12, 12 + 1.5 * w(.1)), V(-25, 11 + 3 * w(.25)), V(-38, 7 + 4 * w(.4)), V(-50, 9 + 5 * w(.55))]; L.p(VERDE, [C(Q(*c[i]), Q(*c[i + 1]), g((11.4, 9.6, 7, 4.2, .6)[i] - 2.3 * d if (11.4, 9.6, 7, 4.2, .6)[i] - 2.3 * d > .4 else .4), g(max(.4, (11.4, 9.6, 7, 4.2, .6)[i + 1] - 2.3 * d))) for i in range(4 - (d > 1))], tono=tn, linea=d == 0, brilla=True)
    # brazo de atrás con el garfio
    L.p(CASACA, [C(Q(-7, -8), Q(-17, -12 + w(.3)), g(4.4), g(3.6))], R=g(4), luz=-.1); L.p(CORONA_, C(Q(-16, -15 + w(.3)), Q(-18, -9 + w(.3)), g(1.2)), tono=2); garfio(L, lambda u, v: Q(*(V(-19, -13 + w(.3)) + rot((-u, v), .5))), e * .95)
    L.p(CASACA, B(Q(-9, -13), Q(1, -16), Q(10, -13), Q(12, -2), Q(8, 9), Q(0, 15), Q(-10, 17 + w(.1)), Q(-17, 13 + w(.2)), Q(-11, 2), n=5), R=g(10), luz=.02); L.p(HUESO, B(Q(0, -14), Q(7, -13), Q(8, -3), Q(4, 7), Q(0, -2), n=4), R=g(5), luz=-.06); L.p(PANO, B(Q(-7, 4), Q(2, 6), Q(9, 3), Q(8.4, 8), Q(0, 11), Q(-9, 8.4), n=4), R=g(3), luz=.03); L.p(CORONA_, E(*Q(2.6, 8), g(2.3)), R=g(2), luz=.08); [L.p(CORONA_, E(*Q(x, y), g(.95)), tono=3, linea=False, corte=.36) for x, y in ((-2.6, -9), (-2.2, -4), (-1.4, 1))]
    H = lambda u, v: Q(6 + u + .5 * w(.15), -26 + v); [L.p(BARBA, T([H(x, 6), H(x * 1.3 - 2, 14 + w(.1 * x)), H(x * 1.2 - 6, 21 - abs(x) * .5 + 1.4 * w(.1 * x + .1))], g(4), g(1.3)), R=g(4), luz=.03) for x in (-7, 7, -2.6, 3)]
    craneo_p(L, lambda u, v: H(u * .94, v * .94), e * .94, ab, t=t); L.p(BARBA, B(H(0, 4.2), H(5, 3.6), H(11, 6.6), H(13, 11), H(7, 9), H(0, 6.8), H(-7, 9), H(-13, 11), H(-11, 6.6), H(-5, 3.6), n=4), R=g(3), luz=.05); tricornio(L, lambda u, v: H(u * 1.06, v * 1.06 - 7.6), e * 1.06, t, pluma_=VERDE)
    # brazo de adelante con el sable
    m = V(29, -7 + 1.6 * w(.2)); L.p(CASACA, [C(Q(6, -9), Q(17, -5), g(5), g(4.4)), C(Q(17, -5), Q(*(m - V(4, 0))), g(4.4), g(4))], R=g(4.6), luz=.06); L.p(CORONA_, C(Q(*(m + V(-4, -4.4))), Q(*(m + V(-4, 4.4))), g(1.3)), tono=3); L.p(CORONA_, E(*Q(4, -12), g(5.4), g(3)), R=g(3), luz=.05); sable(L, lambda u, v: Q(*(m + rot((u, v), -.16 + .07 * w(.25)))), e, 36, brillo=1); L.p(HUESOV, E(*Q(*m), g(3)), R=g(3), luz=.08)
def vela_p(L, q, e, x, y, w_, al_, t, R=TRAPO, calavera=False, f=0.):
    """Vela rotosa inflada hacia +u que cuelga de (x, y): w_ de ancho y al_ de alto."""
    g = lambda r: r * e; z = 1.4 * sin(TAU * (t + f)); pts = [(x - w_ * .5, y), (x + w_ * .5, y), (x + w_ * .68 + z, y + al_ * .5), (x + w_ * .56 + z * .5, y + al_)]; n = 5; pts += [(x + w_ * (.56 - 1.06 * (i + .5) / n), y + al_ + (-.3 if i % 2 == 0 else .05) * al_ * (.5 + .5 * al(i, int(x + 50)))) for i in range(n)]; pts += [(x - w_ * .52 + z * .3, y + al_), (x - w_ * .38 + z * .6, y + al_ * .5)]
    L.p(R, P(*[q(*c) for c in pts]), R=g(w_ * .6), luz=.03); [L.p(R, T([q(x + w_ * u, y + 1), q(x + w_ * (u + .12) + z * .6, y + al_ * .5), q(x + w_ * (u + .04), y + al_ * .86)], g(.5), g(.5)), tono=1, linea=False, corte=.4, dentro=R) for u in (-.24, .24)]; L.p(MAD, C(q(x - w_ * .56, y), q(x + w_ * .56, y), g(1.3)), R=g(1.3), luz=.06)
    if calavera: c = V(x + w_ * .1 + z * .5, y + al_ * .46); z_ = al_ * .034; L.p(HUESOV, [C(q(*(c + V(-9, 7) * z_)), q(*(c + V(9, -1) * z_)), g(1.5 * z_)), C(q(*(c + V(9, 7) * z_)), q(*(c + V(-9, -1) * z_)), g(1.5 * z_))], tono=2, linea=False, dentro=R); L.p(HUESOV, [red(q, c[0], c[1], 6 * z_, 5.4 * z_), C(q(*(c + V(-2, 5) * z_)), q(*(c + V(2, 5) * z_)), g(2 * z_))], tono=3, linea=False); [L.p(VERDE, E(*q(*(c + V(s * 2.3, .4) * z_)), g(1.6 * z_)), tono=1, linea=False) for s in (-1, 1)]
def barco(L, q, e, t, olas=True):
    """Barco fantasma que navega hacia +u: unos 128 x 104 px con e = 1. La línea de flotación está en v = 14."""
    g = lambda r: r * e; w = lambda x: sin(TAU * (t + x)); k = lambda u, v: q(*rot((u, v + 1.4 * w(.1)), .035 * w(0)))
    L.p(MAD, T([k(38, -8), k(52, -16), k(66, -25)], g(2.2), g(1)), R=g(2), luz=.06)
    L.p(TRAPO, B(k(30, -54), k(44, -34), k(63, -24), k(46, -17 + w(.2)), k(33, -12), n=5), R=g(12), luz=-.04)
    for x, h_ in ((-30, -58), (28, -62), (-2, -76)): L.p(MAD, C(k(x, 2), k(x, h_), g(2.1), g(1.2)), R=g(2), luz=.05)
    vela_p(L, k, e, -31, -54, 19, 18, t, f=.1); vela_p(L, k, e, -32, -35, 25, 22, t, f=.2); vela_p(L, k, e, 27, -58, 20, 19, t, f=.3); vela_p(L, k, e, 26, -37, 27, 24, t, f=.45); vela_p(L, k, e, -3, -71, 25, 21, t, f=.15); vela_p(L, k, e, -4, -48, 34, 36, t, calavera=True, f=.25)
    L.p(TRAPO, B(k(-2, -76), k(-10, -79 + w(.1)), k(-18, -75 + 1.6 * w(.3)), k(-25, -77 + 2 * w(.5)), k(-21, -72 + 1.8 * w(.4)), k(-11, -70 + w(.2)), k(-2, -69), n=3), R=g(4), luz=.05)
    L.p(MAD, B(k(-56, -19), k(-34, -15), k(-32, -4), k(-14, 1), k(14, 1), k(32, -4), k(46, -11), k(45, 2), k(36, 17), k(20, 22), k(-30, 22), k(-46, 15), k(-54, 0), n=4), R=g(15), luz=.02)
    [L.p(MAD, T([k(-52 + 2 * i, -8 + 7 * i), k(-30, -1 + 6.4 * i), k(0, 5 + 5.4 * i), k(28, 1 + 6.4 * i), k(43 - 2.4 * i, -5 + 7 * i)], g(.6), g(.6)), tono=1, linea=False, corte=.4, dentro=MAD) for i in range(3)]; L.p(CORONA_, T([k(-55, -18), k(-34, -14), k(-31.4, -3.4), k(-14, 1.6), k(14, 1.6), k(32, -3.4), k(46, -10.4)], g(1.1), g(1.1)), tono=2)
    for i, x in enumerate((-24, -10, 4, 18)): y = 8.6 - .004 * x * x; on = .5 + .5 * w(.25 * i); L.p(NADA, P(k(x - 3.6, y - 3), k(x + 3.6, y - 3), k(x + 3.6, y + 3), k(x - 3.6, y + 3)), tono=0); L.p(VERDE, E(*k(x, y), g(1.7 + 1 * on)), tono=2 + (on > .5), linea=False, brilla=True); L.p(HIERRO, C(k(x, y + .6), k(x + 4.6, y + .9), g(1.7)), R=g(1.8), luz=.08)
    [(L.p(NADA, P(k(x - 2.4, -14), k(x + 2.4, -14), k(x + 2.4, -8), k(x - 2.4, -8)), tono=0), L.p(VERDE, P(k(x - 1.5, -13), k(x + 1.5, -13), k(x + 1.5, -9), k(x - 1.5, -9)), tono=3, linea=False, brilla=True)) for x in (-49, -41)]; farol(L, lambda u, v: k(-58 + u * .7, -32 + v * .7), e * .7, t, VERDE, .1 * w(.2)); L.p(HIERRO, T([k(-54, -18), k(-55, -30), k(-58, -32)], g(1), g(.8)), R=1, luz=.05)
    L.p(HUESOV, [C(k(41, -2), k(48, -6), g(2.4))], R=g(2), luz=-.05); craneo_p(L, lambda u, v: k(50 + .52 * u, -5 + .52 * v), e * .52, .5 + .3 * w(.2), False, t=t)
    if olas:
        for d, (tn, y, am) in enumerate(((1, 14.6, 3.4), (2, 18.4, 3), (3, 22.4, 1.8))): L.p(VERDE, P(*[q(u, y + am * sin(TAU * (u / 30 + t + .3 * d)) - 3.4 * (abs(u) / 62) ** 3 * (1 if u > 0 else -.4)) for u in np.linspace(-60 + 5 * d, 56 - 6 * d, 30)], *[q(u, y + (5.4 - 1.2 * d) * (1 - (u / 62) ** 2) + 1.6 * sin(TAU * (u / 22 - t + .2 * d))) for u in np.linspace(50 - 6 * d, -54 + 5 * d, 26)]), tono=tn, linea=d == 0, brilla=True)
def vuela_piratas(t, nv):
    """Una calavera con pañuelo y un sable entre los dientes; en el nivel 3 es el capitán fantasma y en el 6, el barco entero."""
    h = Hoja({1: 42, 2: 60, 3: 74}[nv], 8, {1: 0, 2: 0, 3: 4}[nv]); w = lambda x: sin(TAU * (t + x))
    if nv == 1:
        fuego_fatuo(h, [(-2, (i - 1) * 7.6 + 1, pi + .2 * w(i * .3), 30 * (1 + .18 * w(i * .37)) * (1 - .16 * abs(i - 1)), 6) for i in range(3)], VERDE); L = h.lienzo(); q = recto(9, 1, .07 * w(.1), 1); craneo_p(L, q, 1, .1, t=t); panuelo(L, q, 1, t); sable(L, lambda u, v: q(-17 + 1.06 * u, 8 + v * .8), .9, 40, brillo=1); L.p(HUESOV, [C(q(x, 5.4), q(x, 7.4), 1) for x in (-4.4, -2.2, 0, 2.2, 4.4)], tono=3, linea=False)
    elif nv == 2: L = h.lienzo(); espectro_p(L, recto(-5, 9, 0, .96), .96, t, .3 + .5 * max(0, w(.1)))
    else: fuego_fatuo(h, [(-40, (i - 1) * 9 + 6, pi + .2 * w(i * .3), 26 * (1 + .18 * w(i * .37)), 7) for i in range(3)], VERDE); L = h.lienzo(); barco(L, recto(3, 24, 0, .92), .92, t)
    h.lienzo(L.contorno()); return h


def bandera(L, q, e, t, l=24., al_=17., m=0.):
    """Bandera pirata que flamea: el mástil sube desde (0, 0) y la tela va hacia +u."""
    g = lambda r: r * e; y0 = -al_ * 1.75; w = lambda u: 2.4 * u * sin(TAU * (t - u * .8)); L.p(MAD, C(q(0, 0), q(0, y0 - 3), g(1.4), g(1.2)), R=g(1.5), luz=.06); L.p(CORONA_, E(*q(0, y0 - 4), g(2)), R=g(1.8), luz=.1)
    us = np.linspace(0, 1, 9); f = lambda u, v: q(1 + l * u, y0 + al_ * v + w(u)); L.p(TRAPO, P(*[f(u, 0) for u in us], f(1.04, .24), f(.9, .5), f(1.06, .76), *[f(u, 1 + .06 * sin(9 * u)) for u in us[::-1]]), R=g(8), luz=.03); [L.p(TRAPO, T([f(u, .04), f(u + .02, .5), f(u, .94)], g(.8), g(.8)), tono=3 if al(i, 2) > .5 else 1, linea=False, dentro=TRAPO, corte=.42) for i, u in enumerate((.14, .8))]
    c = lambda u, v: f(.46 + u / l, .5 + v / al_); L.p(HUESO, [C(c(-6.4, 6), c(6.4, -.6), g(1.2)), C(c(6.4, 6), c(-6.4, -.6), g(1.2))], tono=2, linea=False, dentro=TRAPO); L.p(HUESO, [red(c, 0, -1.4, 4.9, 4.5), C(c(-1.8, 2.6), c(1.8, 2.6), g(1.7))], tono=3, linea=False, dentro=TRAPO); [L.p(TRAPO, E(*c(s * 1.9, -1.2), g(1.35)), tono=0, linea=False) for s in (-1, 1)]; L.p(TRAPO, E(*c(0, 1.2), g(.6)), tono=0, linea=False, corte=.4)
def espanto_piratas(t):
    """Una bandera pirata clavada en la cabeza del que escapa."""
    h = Hoja(25, 7); L = h.lienzo(); bandera(L, recto(-9, 17, .1 * sin(TAU * t), .98), .98, t, 23, 17); h.lienzo(L.contorno()); return h
def posee_piratas(t):
    """El poseído ahora es pirata: tricornio, garfio, sable y fuego verde a los pies."""
    h = Hoja(42, 8, 6); w = lambda x: sin(TAU * (t + x)); fuego_fatuo(h, [(18 * cos(a), 13 + 5 * sin(a), -pi / 2 + .22 * w(i * .3) + .3 * cos(a), 9 + 2.6 * w(i * .37), 3) for i in range(6) for a in (pi * (i + .5) / 6,)], VERDE); L = h.lienzo()
    for s in (-1, 1):
        o = V(s * 13, 1); m = V(s * 26, -7 + 5 * s * w(.1)); L.p(CASACA, C(o, lerp(o, m, .62), 4.6, 3.8), R=4, luz=.02); u = lerp(o, m, .62); L.p(CORONA_, C(u + (0, -3.4), u + (0, 3.4), 1.3), tono=2)
        if s < 0: garfio(L, lambda u_, v: m + 1.1 * rot((-u_, v), .4 + .2 * w(.1)), 1.1)
        else: sable(L, recto(*m, -1.05 + .42 * w(.1), .8), .8, 30, brillo=1); L.p(HUESOV, E(*m, 3), R=3, luz=.08)
    q = lambda u, v: V(0, -14 + .9 * w(0)) + .94 * rot((u, v), .07 * w(.2)); L.p(BARBA, C((-12, -7), (12, -7.6), .9), tono=1, linea=False); tricornio(L, q, .94, t, pluma_=VERDE); h.lienzo(L.contorno()); return h
def cofre(L, q, e, ab=1., dientes=0., R=MAD):
    """Cofre del tesoro de frente, con la tapa abierta: unos 44 px de ancho con e = 1. dientes: el cofre muerde."""
    g = lambda r: r * e; y = -6 - 13 * ab; W_ = 20; L.p(R, B(q(-W_, y + 3), q(-W_ + 1, y - 7), q(-W_ + 7, y - 12), q(W_ - 7, y - 12), q(W_ - 1, y - 7), q(W_, y + 3), n=4), R=g(9), luz=.05); ab > .2 and L.p(NADA, P(q(-W_ + 2, y + 1), q(W_ - 2, y + 1), q(W_ - 2, -2), q(-W_ + 2, -2)), tono=0, linea=False)
    [L.p(CORONA_, T([q(x, y + 3), q(x * .97, y - 7), q(x * .8, y - 11.6)], g(1.8), g(1.5)), R=g(2), luz=.05) for x in (-W_ + 3, W_ - 3)]; L.p(CORONA_, C(q(-W_, y + 2.4), q(W_, y + 2.4), g(1.7)), R=g(1.8), luz=.08)
    return lambda: (L.p(R, P(q(-W_, -3), q(W_, -3), q(W_ - 1.4, 14), q(-W_ + 1.4, 14)), R=g(9), luz=.03), [L.p(R, C(q(-W_ + 1, v), q(W_ - 1, v), g(.5)), tono=1, linea=False, corte=.4, dentro=R) for v in (3, 8.6)], [L.p(CORONA_, C(q(x, -3), q(x * .95, 13.6), g(1.8)), R=g(2), luz=.05) for x in (-W_ + 3, W_ - 3)], L.p(CORONA_, C(q(-W_, -2.6), q(W_, -2.6), g(1.7)), R=g(1.8), luz=.08), L.p(CORONA_, B(q(-4, -4), q(4, -4), q(4.4, 2), q(0, 6), q(-4.4, 2), n=3), R=g(4), luz=.1), L.p(NADA, [E(*q(0, -.6), g(1.3)), C(q(0, 0), q(0, 2.6), g(.7))], tono=0, linea=False, corte=.4))
def dientes_(L, q, e, y, s, n=7, l=6., R=HUESO): [L.p(R, P(q(-17 + 34 * i / n, y), q(-17 + 34 * (i + 1) / n, y), q(-17 + 34 * (i + .5) / n, y + s * l)), R=2.6 * e, luz=.08) for i in range(n)]
def gema(L, x, y, r, R): L.p(R, P((x, y - r), (x + r, y - r * .2), (x, y + r * 1.1), (x - r, y - r * .2)), R=r * .8, luz=.08); r > 2.4 and L.p(R, P((x - r * .4, y - r * .3), (x, y - r * .8), (x + r * .2, y - r * .2)), tono=4, linea=False, corte=.4)
def golpe_posee_piratas(k, r=60):
    """Revienta un cofre: monedas, piedras preciosas y una calavera de humo verde."""
    h = Hoja(r, 16); L = h.lienzo(); z = min(1, .28 + 1.5 * k) ** .8; k < .36 and L.p(VERDE, P(*[pol(r * (.96 - 1.1 * k) * (1 if i % 2 == 0 else .46), i * pi / 9 + .1) for i in range(18)]), tono=3, linea=False, brilla=True); k < .24 and L.p(CORONA_, E(0, 0, r * (.46 - k)), tono=4, linea=False, brilla=True)
    g = 5.6 * (1 - k) + .4; L.p(VERDE, [C(pol(r * z, TAU * j / 48), pol(r * z, TAU * (j + 1) / 48), g / 2) for j in range(48) if al(j // 3, 5) > (k - .35) * 1.9], linea=False, tono=2, brilla=True, corte=.4); h.lienzo(L.contorno())
    if k > .12 and k < .92: d = Hoja(r, 16); u = (k - .12) / .8; n = 9; fuego_fatuo(d, [(*pol(r * (.12 + .34 * u), a), a, r * .4 * (1 - u * .8), r * .14 * (1 - .5 * u)) for i in range(n) for a in (TAU * (i + .5) / n,)], VERDE); M = d.lienzo(); craneo_p(M, recto(0, -2 - 8 * u, 0, 1.2 + .7 * u), 1.2 + .7 * u, .5 + .5 * u, False, R5('04302a 0a8258 22e08a 92ffc4 f2fff6')); d.lienzo(M.contorno()); pega(h, deshace(d, max(0, (k - .4) / .5), sem=4))
    L = h.lienzo()
    if k < .13: c = cofre(L, recto(0, 6, 0, 1.06), 1.06, .9); [moneda(L, -15 + 5 * i, 1 - 4 * sin(pi * (i + .5) / 7), 4.6, 1) for i in range(7)]; c()
    for i in range(20): a = TAU * (i + .6 * al(i, 2)) / 20; d = r * (.16 + .84 * k ** .62) * (.55 + .5 * al(i, 3)); R_ = 4.7 * min(1, 2.36 - 2 * k) * (.8 + .4 * al(i, 4)); R_ > 1.2 and k > .1 and (gema(L, *(pol(d, a) + V(0, 10 * k * k)), R_ * 1.1, (PANO, ALMA, VERDE)[i % 3]) if i % 5 == 0 else moneda(L, *(pol(d, a) + V(0, 10 * k * k)), R_, cos(TAU * (k * 2.2 + al(i, 5)))))
    h.lienzo(L.contorno()); return h
def fantasmin(L, q, e, t):
    """Almita pirata con pañuelo, parche y un sable, que se lamenta: unos 40 px de ancho con e = 1."""
    g = lambda r: r * e; w = lambda x: sin(TAU * (t + x)); c = [V(-1, 8), V(-7, 17 + w(.1)), V(-16, 22 + 1.5 * w(.25)), V(-26, 22 + 2 * w(.4))]
    for d, tn in ((0, 1), (1, 2), (2.2, 3)): L.p(VERDE, [C(q(*c[i]), q(*c[i + 1]), g(max(.4, (10.4, 8, 4.8, .6)[i] - 2.2 * d)), g(max(.4, (10.4, 8, 4.8, .6)[i + 1] - 2.2 * d))) for i in range(3)], tono=tn, linea=d == 0, brilla=True)
    m = V(17, 13 + 1.6 * w(.2)); L.p(VERDE, C(q(5, 11), q(*m), g(3), g(2.4)), tono=2, brilla=True); sable(L, lambda u, v: q(*(m + rot((u, v), -.9 + .14 * w(.3)))), e * .84, 26); L.p(HUESOV, E(*q(*m), g(2.6)), R=g(2.4), luz=.08); craneo_p(L, q, e, .55 + .45 * w(0), t=t); panuelo(L, q, e, t)
SIRENA = R5('06242e 0c5c68 149c90 4cdcb4 c8fff0'); PIEL = R5('1c3c4c 6ca0a4 b4dcd0 e6f8ec ffffff'); MELENA = R5('2c0c3c 6c2484 b048b8 e48ce0 ffdcfa'); ROCA = R5('0c1420 28384a 4a6074 7c94a4 b8ccd4')
def sirena(L, q, e, t):
    """Sirena fantasma que canta sentada en una roca, con un arpa: unos 78 px de alto con e = 1."""
    g = lambda r: r * e; w = lambda x: sin(TAU * (t + x)); b = .8 * w(0); Q = lambda u, v: q(u, v + b); H = lambda u, v: Q(-4 + .7 * w(.1) + 1.16 * u, -26 + 1.16 * v)
    L.p(MELENA, B(H(0, -11), H(-10, -8), H(-14, 4), H(-15 + w(.1), 18), H(-19 + 2 * w(.2), 32), H(-11 + 1.4 * w(.3), 36), H(-4, 30), H(6, 22), H(8, 2), n=5), R=g(9), luz=-.08)
    L.p(ROCA, B(q(-22, 30), q(-20, 19), q(-10, 13), q(4, 14), q(14, 20), q(20, 31), q(8, 35), q(-10, 35), n=4), R=g(11), luz=.02); [L.p(ROCA, C(q(*a), q(*c), g(.7)), tono=1, linea=False, corte=.4, dentro=ROCA) for a, c in (((-12, 20), (-8, 29)), ((6, 19), (3, 27)))]
    c = [V(-5, 8), V(6, 12), V(16, 16), V(23, 24 + .6 * w(.1)), V(24, 34 + w(.2)), V(31, 31 + 2 * w(.3))]; p = [lerp(lerp(c[i], c[i + 1], u), lerp(c[i + 1], c[min(5, i + 2)], u), u * .5) for i in range(5) for u in (0, .33, .66)] + [c[5]]; n = len(p) - 1
    fz = V(31, 30 + 2 * w(.3)); [L.p(SIRENA, B(Q(*fz), Q(*(fz + pol(9, a - .5))), Q(*(fz + pol(17, a))), Q(*(fz + pol(9, a + .45))), n=4), R=g(5), luz=.08) for a in (-1.5 + .14 * w(.4), -.1 + .14 * w(.4))]
    L.p(SIRENA, [C(Q(*p[i]), Q(*p[i + 1]), g(lerp(8.4, 2, i / n)), g(lerp(8.4, 2, (i + 1) / n))) for i in range(n)], R=g(7), luz=.03); [L.p(SIRENA, T([Q(*(m + rot((-1.6, -s_ * r), a))), Q(*(m + rot((1, 0), a))), Q(*(m + rot((-1.6, s_ * r), a)))], g(.6), g(.6)), tono=3, linea=False, corte=.4, dentro=SIRENA) for i in range(1, n - 2, 2) for m, a, r, s_ in ((p[i], math.atan2(*(p[i + 1] - p[i - 1])[::-1]), lerp(5.6, 2, i / n), 1),)]
    L.p(PIEL, B(Q(-10, -12), Q(0, -12), Q(3, -4), Q(1.6, 4), Q(4, 11), Q(-10, 11), Q(-9, 3), Q(-10, -4), n=4), R=g(7), luz=.04); L.p(MORA, B(Q(-10.4, -9), Q(-3, -10), Q(3.6, -8), Q(3, 0), Q(-4, 2), Q(-10, 0), n=4), R=g(5), luz=.04); L.p(PIEL, C(Q(-4, -18), Q(-4, -11), g(2.6)), R=g(2.6), luz=-.02)
    # arpa
    L.p(CORONA_, T([Q(13, 8), Q(21, -4), Q(23, -18), Q(17, -25)], g(1.8), g(1.5)) + T([Q(13, 8), Q(9, -4), Q(9, -18)], g(1.5), g(1.5)) + T([Q(9, -18), Q(13, -17), Q(17, -25)], g(1.6), g(1.6)), R=g(2), luz=.06); [L.p(VERDE, C(Q(x, y0), Q(x + .6 * w(.3 * i), y1), g(.45)), tono=3, linea=False, brilla=True, corte=.4) for i, (x, y0, y1) in enumerate(((11.6, -16.4, 1), (14.4, -18, 4), (17.4, -21, 1), (20, -18, -5)))]
    L.p(PIEL, [C(Q(-1, -10), Q(6, -3), g(2.7), g(2.2)), C(Q(6, -3), Q(13 + w(.2), -8 + 2 * w(.1)), g(2.2), g(1.8))], R=g(2.6), luz=.08); L.p(PIEL, E(*Q(14 + w(.2), -8.6 + 2 * w(.1)), g(2.1)), R=g(2), luz=.1)
    L.p(PIEL, B(H(0, -9), H(6.6, -6.4), H(8, 0), H(5.4, 6.6), H(.6, 9.4), H(-5, 6.4), H(-7, 0), H(-6, -6.4), n=5), R=g(7), luz=.06); L.p(HOYO, E(*H(1.4, 4.6), g(1.7), g(1.9 + .7 * w(.1))), tono=0, linea=False); [(L.p(HOYO, E(*H(x, -.6), g(1.9), g(1.7)), tono=0, linea=False), L.p(VERDE, E(*H(x + .2, -.5), g(1.1)), tono=3, linea=False, brilla=True, corte=.36)) for x in (-2.2, 4.4)]
    L.p(MELENA, [B(H(1, -11.4), H(8, -8.6), H(10, -1), H(11 + w(.2), 9), H(8, 4), H(6.4, -4), H(1, -6.6), n=4), B(H(1, -11.4), H(-8, -9), H(-11, 2), H(-10 + w(.1), 18), H(-6, 24 + w(.3)), H(-6.4, 8), H(-6, -3), H(-1, -6.8), n=5)], R=g(6), luz=.07); L.p(CORONA_, estrella(*H(-6, -7.4), g(4.2), g(1.9), 5, -pi / 2), R=g(3), luz=.1)
def barbanegra(L, q, e, t):
    """El fantasma de Barbanegra: barba enorme con mechas encendidas, casaca y un farol verde. Unos 96 px de alto con e = 1."""
    g = lambda r: r * e; w = lambda x: sin(TAU * (t + x)); b = 1.3 * w(0); Q = lambda u, v: q(u, v + b); H = lambda u, v: Q(u + .5 * w(.1), v - 24)
    for d, tn in ((0, 1), (1, 2), (2, 3)): z = 1 - .2 * d; L.p(VERDE, B(Q(-17 * z, 14), Q(17 * z, 14), Q(20 * z + 2 * w(.1), 28), Q(14 * z + 3 * w(.3), 43 - 4 * d), Q(8 * z, 34), Q(1 + 2 * w(.5), 46 - 5 * d), Q(-7 * z, 35), Q(-14 * z + 3 * w(.7), 42 - 4 * d), Q(-20 * z + 2 * w(.9), 28), n=5), tono=tn, linea=d == 0, brilla=True)
    L.p(CASACA, B(Q(-20, -12), Q(0, -17), Q(20, -12), Q(22, 4), Q(19, 22), Q(24 + w(.2), 32), Q(10, 27), Q(0, 24), Q(-10, 27), Q(-24 + w(.6), 32), Q(-19, 22), Q(-22, 4), n=5), R=g(14), luz=.02); L.p(HUESO, B(Q(-6, -12), Q(6, -12), Q(8, 10), Q(0, 22), Q(-8, 10), n=4), R=g(7), luz=-.1); L.p(MAD, P(Q(-19, 11), Q(19, 11), Q(18.6, 17), Q(-18.6, 17)), R=g(4), luz=.05); L.p(CORONA_, P(Q(-5, 9.6), Q(5, 9.6), Q(5, 18.4), Q(-5, 18.4)), R=g(4), luz=.08); L.p(MAD, P(Q(-2.4, 12), Q(2.4, 12), Q(2.4, 16), Q(-2.4, 16)), tono=1, linea=False)
    [L.p(CORONA_, E(*Q(s * 12.4, y), g(1.3)), tono=3, linea=False, corte=.38) for s in (-1, 1) for y in (-3, 3, 22)]
    # brazo del sable y brazo del farol
    L.p(CASACA, [C(Q(-18, -9), Q(-29, 3), g(6.4), g(5.4)), C(Q(-29, 3), Q(-27, 9), g(5.4), g(4.8))], R=g(6), luz=-.02); L.p(CORONA_, C(Q(-31.6, 9), Q(-22.4, 9.8), g(1.5)), tono=3); sable(L, lambda u, v: Q(*(V(-27, 14) + rot((-u, v), -1.16 + .06 * w(.2)))), e, 36); L.p(HUESOV, E(*Q(-27, 14), g(3.8)), R=g(3.4), luz=.08)
    L.p(CASACA, [C(Q(18, -9), Q(29, -3), g(6.4), g(5.4)), C(Q(29, -3), Q(30, -12), g(5.4), g(4.8))], R=g(6), luz=.06); L.p(CORONA_, C(Q(25.6, -12.4), Q(34.6, -12), g(1.5)), tono=3); farol(L, lambda u, v: Q(31 + u * 1.1, -17 + v * 1.1), e * 1.1, t, VERDE, .14 * w(.15)); L.p(HUESOV, E(*Q(30.4, -17.4), g(3.8)), R=g(3.4), luz=.08); [L.p(CORONA_, E(*Q(s * 18, -14), g(6.4), g(3.4)), R=g(3.4), luz=.05) for s in (-1, 1)]
    # barba con mechas
    for x, l in ((-13, 20), (13, 20), (-8, 28), (8, 28), (-3, 32), (3, 31)): L.p(BARBA, T([H(x * .7, 4), H(x * 1.1, 8 + l * .4), H(x * 1.02 + 1.6 * w(.1 * x), 8 + l)], g(5), g(1.4)), R=g(5), luz=.02 + .03 * (abs(x) < 9))
    for i, (x, y) in enumerate(((-14.6, 27), (14.6, 27), (-8.4, 35), (8.4, 35))): z = V(x + 1.6 * w(.1 * x), y); L.p(CUERO, C(H(*(z - V(0, 4))), H(*z), g(.9)), tono=3); f = .6 + .4 * w(.3 * i); L.p(VERDE, E(*H(*z), g(2.2 + f)), tono=2, linea=False, brilla=True); L.p(VERDE, E(*H(*z), g(1.3)), tono=4, linea=False, brilla=True); u = (t + .25 * i) % 1; L.p(VERDE, E(*H(z[0] + 3 * sin(TAU * u) + (4 if x > 0 else -4) * u, z[1] - 4 - 13 * u), g(1.7 * (1 - u))), tono=1, linea=False, brilla=True, corte=.45)
    craneo_p(L, lambda u, v: H(u * 1.02, v * 1.02 - 2), e * 1.02, .2 + .25 * max(0, w(.2)), t=t); L.p(BARBA, B(H(0, 2), H(6, 1), H(13, 5), H(17, 12), H(9, 9.4), H(0, 6), H(-9, 9.4), H(-17, 12), H(-13, 5), H(-6, 1), n=5), R=g(4), luz=.06); tricornio(L, lambda u, v: H(u * 1.24, v * 1.24 - 11), e * 1.24, t, pluma_=PANO)
def ronda_piratas(t, nv):
    """Almas de marineros; en el nivel 3 son sirenas que cantan y en el 6, el fantasma de Barbanegra."""
    if nv == 1: h = Hoja(34, 8, 4); L = h.lienzo(); fantasmin(L, recto(3, -7 + 1.4 * sin(TAU * t), 0, .84), .84, t)
    elif nv == 2: h = Hoja(36, 8, 10); L = h.lienzo(); sirena(L, recto(-3, 5, 0, .84), .84, t)
    else: h = Hoja(44, 8, 14); L = h.lienzo(); barbanegra(L, recto(-1, 11, 0, .8), .8, t)
    h.lienzo(L.contorno()); return h


def canon(L, q, e, k=0.):
    """Cañón de barco en su cureña, con la boca hacia +u en (26, -4); k: cuánto retrocede."""
    g = lambda r: r * e; x = -5 * k; c = lambda u, v: q(u + x, v); L.p(MAD, B(c(-24, 2), c(-8, 0), c(8, 3), c(10, 11), c(-22, 11), n=4), R=g(6), luz=.02); L.p(MAD, C(c(-22, 6.4), c(8, 7), g(.6)), tono=1, linea=False, dentro=MAD)
    L.p(HIERRO, B(c(-24, -9), c(-10, -11), c(6, -9.6), c(22, -8.6), c(22, .8), c(6, 2), c(-10, 3.4), c(-24, 1.4), n=4), R=g(8), luz=.06); L.p(HIERRO, E(*c(-26, -4), g(3.4)), R=g(3), luz=.08); [L.p(HIERRO, C(c(a, -b), c(a, b - 7.6), g(1.6)), R=g(2), luz=.12) for a, b in ((-15, 12), (0, 11.4), (12, 10.4))]
    L.p(HIERRO, B(c(20, -11), c(26, -11.4), c(27, -4), c(26, 3.6), c(20, 3.2), n=4), R=g(6), luz=.1); L.p(NADA, E(*c(26, -4), g(1.9), g(5.4)), tono=0, linea=False); L.p(CORONA_, C(c(-20, -10.4), c(-20, 2.6), g(1.2)), tono=2)
    for a in (-16, 2): L.p(MAD, E(*c(a, 11), g(5.6)), R=g(5), luz=.06); L.p(CORONA_, E(*c(a, 11), g(1.9)), R=g(1.8), luz=.08)
def grito_piratas(t):
    """Una andanada: cañones de barco que disparan hacia afuera fuego verde y balas con calavera."""
    h = Hoja(44, 8); k = (1 - t) ** 2; e = .76; q = recto(-16, 3, -.05 * k, e); u = t
    if t < .7: fuego_fatuo(h, [(4 - 5 * k * e, y, a, (38 - 30 * t) * z, 7 * (1 - .8 * t)) for y, a, z in ((0, 0, 1), (-4, -.5, .66), (4, .5, .66), (-5, -1.05, .4), (5, 1.05, .4))], VERDE)
    L = h.lienzo(); t > .1 and arcos_(L, (-34, 0), [(40 + 36 * u, 5.4 * (1 - u) + 1, 2)], .5, 12, VERDE); [L.p(VERDE, E(8 + 16 * u + 5 * i, (i % 3 - 1) * (9 + 8 * u), (6.4 - i * .6) * (1 - .7 * u)), tono=1 + i % 2, linea=i < 3, brilla=True) for i in range(5) if t > .2]; h.lienzo(L.contorno()); L = h.lienzo(); canon(L, q, e, k); bala(L, recto(12 + 24 * u, 0, 0, .8), .8, t); h.lienzo(L.contorno()); return h
def bala(L, q, e, t, ab=.5):
    """Bala de cañón con cara de calavera."""
    g = lambda r: r * e; L.p(HIERRO, E(*q(0, 0), g(11)), R=g(9), luz=.03); L.p(HUESOV, B(q(-2, -8), q(4, -8.6), q(8.6, -4), q(8, 1), q(5, 3.4), q(4.6, 8), q(-1, 8), q(-2.4, 3), q(-5, 0), q(-5, -5), n=4), R=g(8), luz=.06, linea=False)
    for x in (-.8, 5.2): L.p(HOYO, E(*q(x, -2.4), g(2.3), g(2.6)), tono=0, linea=False); L.p(VERDE, E(*q(x + .2, -2.2), g(1.2)), tono=3, linea=False, brilla=True, corte=.4)
    L.p(HOYO, E(*q(2.6, 1.4), g(.8)), tono=0, linea=False, corte=.4); L.p(HOYO, [C(q(x, 4.4), q(x, 7), g(.5)) for x in (.2, 2.2, 4)], tono=0, linea=False, corte=.4)
def alma_piratas(t):
    """Una bala de cañón con calavera, envuelta en fuego verde."""
    h = Hoja(30, 7); w = lambda x: sin(TAU * (t + x)); fuego_fatuo(h, [(4, (i - 1) * 5.6, pi + .2 * w(i * .3), 27 * (1 + .16 * w(i * .37)) * (1 - .16 * abs(i - 1)), 6) for i in range(3)], VERDE); L = h.lienzo(); bala(L, recto(11, 0, .1 * w(.1), .86), .86, t); h.lienzo(L.contorno()); return h
def eslabon(L, q, e, x, y, a, canto, l=9., R=HIERRO):
    """Eslabón de cadena en (x, y): de frente es un aro alargado y de canto, una barra."""
    k = lambda u, v: q(*(V(x, y) + rot((u, v), a))); g = lambda r: r * e
    if canto: L.p(R, C(k(-l * .5, 0), k(l * .5, 0), g(2.2)), R=g(2.4), luz=.12); L.p(R, C(k(-l * .36, -.7), k(l * .3, -.7), g(.5)), tono=4, linea=False, corte=.4); return
    L.p(R, [B(k(-l * .78, 0), k(-l * .5, -4.6), k(l * .5, -4.6), k(l * .78, 0), k(l * .5, 4.6), k(-l * .5, 4.6), n=5), ('-', B(k(-l * .44, 0), k(-l * .28, -1.7), k(l * .28, -1.7), k(l * .44, 0), k(l * .28, 1.7), k(-l * .28, 1.7), n=5))], R=g(2.6), luz=.06)
def cadena_piratas(t, nv):
    """Cadena de barco con fuego verde; en el nivel 3 va enroscada con una soga y monedas, y en el 6 son dos cadenas con calaveras."""
    w, a = {1: (64, 34), 2: (80, 46), 3: (112, 66)}[nv]; h = tira(w, a); L = h.lienzo(); am = {1: 2, 2: 2.6, 3: 10}[nv]; f = lambda x, s=1: s * am * sin(TAU * (x / w + .5 - t)); df = lambda x, s=1: math.atan2(s * am * TAU / w * cos(TAU * (x / w + .5 - t)), 1); W = lambda x: sin(TAU * (t + x))
    if nv < 3: hilo_(L, w, {1: 7.4, 2: 11}[nv], .25, t, VERDE, 2.6 + .4 * nv, 1); hilo_(L, w, {1: 7.4, 2: 11}[nv], .25, t, VERDE, 1.1 + .2 * nv, 3); hilo_(L, w, -{1: 7.4, 2: 11}[nv], .25, t, VERDE, 2 + .4 * nv, 1); hilo_(L, w, -{1: 7.4, 2: 11}[nv], .25, t, VERDE, .9 + .2 * nv, 3)
    else: L.p(VERDE, P(*[(x, abs(f(x)) * -1.05 - 7 - 1.6 * W(x / 28)) for x in np.linspace(-w / 2 - 4, w / 2 + 4, 44)], *[(x, abs(f(x)) * 1.05 + 7 + 1.6 * W(x / 28 + .4)) for x in np.linspace(w / 2 + 4, -w / 2 - 4, 44)]), tono=1, brilla=True)
    h.lienzo(L.contorno()); L = h.lienzo(); q = lambda u, v: V(u, v); n = {1: 8, 2: 8, 3: 10}[nv]; l = w / n * 1.14; e = {1: 1, 2: 1.2, 3: 1.24}[nv]
    for s in ((-1, 1) if nv > 2 else (1,)):
        for canto in (0, 1):
            for i in range(canto, n, 2):
                for x in sigue(w, (i + .5) / n * w - w / 2): z = V(x, f(x, s)); eslabon(L, lambda u, v, z=z: z + e * rot((u, v), 0), e, 0, 0, df(x, s), canto, l / e * .94)
    if nv == 2:
        for i in range(5): [L.p(CUERO, T([(x - 5, f(x) - 7.4), (x, f(x) - .4), (x + 5, f(x) + 7.4)], 1.5, 1.5), R=1.6, luz=.12) for x in sigue(w, (i + .5) / 5 * w - w / 2)]
        for i, u in enumerate((.1, .5, .8)): [moneda(L, x, f(x) + (10 if i % 2 else -10) + W(i * .3), 4, cos(TAU * (t + i * .3))) for x in sigue(w, (u - .5) * w)]
    h.lienzo(L.contorno())
    if nv > 2:
        L = h.lienzo()
        for u in (.25, .75):  # donde se cruzan las dos cadenas hay una calavera que las muerde
            for x in sigue(w, (((u + t) % 1) - .5) * w): craneo_p(L, recto(x, .6, .1 * W(u), .92), .92, .2 + .3 * max(0, W(u)), False, t=t); panuelo(L, recto(x, .6, .1 * W(u), .92), .92, t)
        h.lienzo(L.contorno())
    return h
def ancla(L, q, e, t, nv=1):
    """Ancla que vuela de punta hacia +u: unos 46 px de largo con e = 1."""
    g = lambda r: r * e; L.p(HIERRO, [C(q(-17, 0), q(18, 0), g(2.9))], R=g(3), luz=.06); L.p(HIERRO, C(q(-11, -10), q(-11, 10), g(2.2)), R=g(2.4), luz=.08); [L.p(HIERRO, E(*q(-11, s * 10), g(2.9)), R=g(2.6), luz=.1) for s in (-1, 1)]
    L.p(HIERRO, T([q(6, -19), q(14, -14), q(19, -6), q(20.6, 0), q(19, 6), q(14, 14), q(6, 19)], g(2.7), g(2.7)), R=g(2.8), luz=.07); [L.p(HIERRO, P(q(-1, s * 21), q(11, s * 21), q(7, s * 12)), R=g(3), luz=.1) for s in (-1, 1)]; L.p(HIERRO, P(q(18, -4), q(27, 0), q(18, 4)), R=g(3), luz=.12); L.p(HIERRO, [E(*q(-20, 0), g(5.4)), ('-', E(*q(-20, 0), g(2.5)))], R=g(2.6), luz=.1)
    if nv > 2: craneo_p(L, lambda u, v: q(3 + .7 * u, .7 * v), e * .7, .5, False, t=t)
def lleva_piratas(t, nv):
    """El ancla de la punta, que engancha a uno tras otro."""
    e = {1: .74, 2: .92, 3: 1.14}[nv]; h = Hoja({1: 30, 2: 36, 3: 44}[nv], 8); w = lambda x: sin(TAU * (t + x)); fuego_fatuo(h, [(-4 * e, (i - 1) * 9 * e, pi + .24 * w(i * .3), 25 * e * (1 + .2 * w(i * .4)), 5 * e) for i in range(3)], VERDE); L = h.lienzo(); ancla(L, recto(3, 0, .12 * w(0), e), e, t, nv); h.lienzo(L.contorno()); return h
def golpe_piratas(k, nv):
    """Salpica agua fantasma y monedas; en el nivel 3 cae la calavera con dos sables cruzados y en el 6, un cofre que muerde."""
    r = {1: 20, 2: 25, 3: 29}[nv]; m_ = 24 if nv == 2 else 18; h = Hoja(r, m_); z = min(1, .4 + 2.4 * k); n = 7 + nv; u = min(1, k * 1.15); k < .8 and fuego_fatuo(h, [(*pol(r * (.1 + .42 * u), a), a, r * (.9 - .9 * u) * (1 if i % 2 else .74), r * .18 * (1 - .7 * u)) for i in range(n) for a in (TAU * (i + .5 * al(i, 3)) / n - .2,)], VERDE); L = h.lienzo(); k < .34 and L.p(VERDE, P(*[pol(r * (1.1 - 1.3 * k) * (1 if i % 2 == 0 else .46), i * pi / 8 + .2) for i in range(16)]), tono=3, linea=False, brilla=True)
    for i in range(6 + 2 * nv): a = TAU * (i + .5 * al(i, 2)) / (6 + 2 * nv); d = r * (.2 + .94 * k ** .6) * (.8 + .3 * al(i, 3)); L.p(VERDE, E(*(pol(d, a) + V(0, 8 * k * k)), max(.9, 2.4 * (1 - .6 * k))), tono=2 + i % 2, brilla=True)
    for i in range(1 + 3 * nv): R_ = (3 + .3 * nv) * min(1, 2.3 - 2 * k); a = TAU * (i + .4) / (1 + 3 * nv) + .3; R_ > 1.2 and moneda(L, *(pol(r * (.16 + .8 * k ** .6) * (.7 + .4 * al(i, 6)), a) + V(0, 9 * k * k - 7 * sin(pi * k))), R_, cos(TAU * (k * 2 + al(i, 5))))
    h.lienzo(L.contorno())
    if nv == 1: return h
    d = Hoja(r, m_); L = d.lienzo()
    if nv == 2: e = .76 * (1.2 - .2 * min(1, k * 4)); [sable(L, recto(*(pol(16 * e, pi / 2 + s * .9) * V(1, .8)), (-pi / 2 - s * .86), e * .96), e * .96, 38) for s in (-1, 1)]; q = recto(0, -2, 0, e); craneo_p(L, q, e, .7 * max(0, 1 - k * 2.4), t=k); panuelo(L, q, e, k)
    else:
        e = .86 * z; ab = abs(cos(pi * 1.5 * min(1, k * 1.5))) * .95 + .04; c = cofre(L, recto(0, 6, .05 * sin(TAU * k * 3), e), e, ab); q = recto(0, 6, .05 * sin(TAU * k * 3), e)
        if ab > .3: [moneda(L, *q(-13 + 5.2 * i, -2.6 - 3 * sin(pi * (i + .5) / 6)), 4 * e, 1) for i in range(6)]
        dientes_(L, q, e, -3.4 - 13 * ab, 1, l=5.4); [(L.p(HOYO, E(*q(s * 8, -12.4 - 13 * ab), 3.6 * e, 3 * e), tono=0, linea=False), L.p(VERDE, E(*q(s * 7.6, -12 - 13 * ab), 2.2 * e, 1.9 * e), tono=3, linea=False, brilla=True)) for s in (-1, 1)]; c(); dientes_(L, q, e, -3.6, -1, l=5.4)
    d.lienzo(L.contorno()); pega(h, deshace(d, max(0, (k - .6) / .36), sem=nv)); return h
def loro(L, q, e, t, R=VERDE):
    """Loro fantasma que vuela hacia +u, con parche en el ojo: unos 56 px de la cola al pico con e = 1."""
    f = cos(TAU * t); g = lambda r: r * e; b = 1.6 * f; k = lambda u, v: q(u, v + b); A = rumbos(q); P_ = [VERDE, VERDE, LIMON, PANO]
    ala(L, k, e, (5, -5), f * .9, 26, VERDE, -.14, 6, 4, 18, 2.9, 0., None, [VERDE, VERDE, LIMON]); [pluma(L, k(-10, 1 + (j - 1.5) * 1.2), A((-cos(a), sin(a) + .05)), g(25 - abs(j - 1.5) * 3), g(2.7), (PANO, LIMON, VERDE, PANO)[j], .02) for j, a in enumerate((-.16, 0, .16, .3))]
    L.p(R, B(k(-14, 2), k(-6, -6), k(4, -10), k(13, -9), k(15, -2), k(9, 5), k(-2, 8), k(-11, 6), n=5), R=g(8), luz=.04); L.p(LIMON, B(k(13, -4), k(9, 4), k(0, 7.4), k(-5, 6), k(3, 2), n=4), tono=2, linea=False, dentro=R); L.p(R, B(k(8, -8), k(10, -16), k(17, -18), k(22, -14), k(21.6, -8), k(16, -4), k(10, -4), n=5), R=g(7), luz=.07)
    L.p(HUESOV, E(*k(18.6, -12), g(3.6), g(3.2)), tono=3, linea=False, dentro=R); L.p(BARBA, E(*k(18.8, -12.2), g(2.7)), R=g(2.6), luz=.06); L.p(BARBA, C(k(9.6, -14), k(21, -14.6), g(.8)), tono=1, linea=False, dentro=R); L.p(CORONA_, B(k(20.6, -15), k(26, -14.4), k(29, -9.6), k(27.6, -4.4), k(25.4, -8), k(21, -8.4), n=4), R=g(4), luz=.08); L.p(CORONA_, B(k(20, -7.6), k(24, -7), k(24, -3.6), k(20.6, -4.6), n=3), R=g(2.4), luz=-.06)
    ala(L, k, e, (1, -4), f, 27, VERDE, .05, 6, 5, 19, 3, 0., None, [VERDE, LIMON, VERDE, VERDE]); [pluma(L, k(12 - 2 * j, -16.6 + .8 * j), A((-1, -.7 + .2 * j)), g(8), g(2), (PANO, LIMON)[j % 2], .08, False) for j in (1, 0)]
def suelta_piratas(t):
    """El alma del que murió: un loro fantasma."""
    h = Hoja(32, 8); w = lambda x: sin(TAU * (t + x)); fuego_fatuo(h, [(-10, y + 2, pi + .22 * w(i * .3), 15 + 4 * w(i * .4), 4.4) for i, y in enumerate((-3, 4))], VERDE); L = h.lienzo(); loro(L, recto(2, 3, 0, .72), .72, t); h.lienzo(L.contorno()); return h


# ─── Láminas ───
def con_alma(f):
    """Un filo azul en el borde de lo negro: así el cuervo se lee también en los mapas oscuros y en la tienda."""
    def g(*a): h = f(*a); m = h.im[..., 3] > 0; h.im[m & dil(~m) & (h.im[..., :3].sum(-1, dtype=int) < 90), :3] = ALMA[2]; return h
    return g
# `ronda`: las que vuelan dan la vuelta mirando para donde va la ronda; las que están paradas quedan derechas.
for asp, vuela, espanto, posee, golpe in (('cuervos', con_alma(vuela_cuervo), con_alma(espanto_cuervo), con_alma(posee_cuervo), golpe_posee_cuervo), ('muertos', vuela_muertos, espanto_muertos, posee_muertos, golpe_posee_muertos), ('piratas', vuela_piratas, espanto_piratas, posee_piratas, golpe_posee_piratas)):
    f = f'proyeccion-{asp}'
    for (nv, s), m in zip(NV.items(), {'cuervos': (1.1, 1.1, 1.1), 'muertos': (.6, .45, .8), 'piratas': (.5, .45, .5)}[asp]): anota(f + s, ya(vuela, nv), 8, 14, lum=.16, mira=m)  # los pájaros se tiran en picada; los que tienen sombrero o velas se inclinan poco
    anota(f + '_espanto', ya(espanto), 6, 10); anota(f + '_posee', ya(posee), 6, 10); anota(f + '_posee_golpe', ya(golpe), 8, 20, True, r=60)
VUELTA = {'mira': .5, 'ronda': 1}
for asp, ronda, grito, alma, pasos, giran in (('cuervos', con_alma(ronda_cuervo), grito_cuervo, con_alma(alma_cuervo), (48, 54, 64), (VUELTA, VUELTA, {'mira': .02, 'ronda': 1})), ('muertos', ronda_muertos, grito_muertos, alma_muertos, (46, 56, 72), ({}, {}, {})), ('piratas', ronda_piratas, grito_piratas, alma_piratas, (60, 72, 76), (VUELTA, {}, {}))):
    f = f'lamento-{asp}'
    for nv, s in NV.items(): anota(f + s, ya(ronda, nv), 8, {1: 12, 2: 10, 3: 9}[nv], forma='pie', paso=pasos[nv - 1], **giran[nv - 1])
    anota(f + '_grito', ya(grito), 5, 14, forma='radial', paso=60, derecho=1); anota(f + '_almas', ya(alma), 6, 12, lum=.16)
# `derecho` en una cadena: lo que cuelga queda para abajo aunque el tramo vaya para la izquierda.
for asp, cadena, golpe, lleva, suelta, meta in (('cuervos', cadena_cuervo, golpe_cuervo, con_alma(lleva_cuervo), con_alma(suelta_cuervo), {}), ('muertos', cadena_muertos, golpe_muertos, lleva_muertos, suelta_muertos, {'derecho': 1}), ('piratas', cadena_piratas, golpe_piratas, lleva_piratas, suelta_piratas, {'derecho': 1})):
    f = f'coro_de_almas-{asp}'
    for nv, s in NV.items(): anota(f + s, ya(cadena, nv), 8, 12, tramo=1, solido=1, **meta); anota(f + s + '_golpe', ya(golpe, nv), 7, 20, True, solido=1); anota(f + s + '_vuela', ya(lleva, nv), 4, 20)
    anota(f + '_alma', ya(suelta), 6, 12, lum=.16)
