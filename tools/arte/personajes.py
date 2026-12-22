"""Los 6 magos. Un mismo esqueleto con ropa, pelo y objeto propios de cada elemento."""
from motor import *

W, H, SUELO = 88, 76, 21   # el piso queda 21 px debajo del centro, igual que en el juego
TINTA = (38, 20, 44)
PIEL = R5('5a2a38 b8685c e39a78 f8c79c ffe3c0')
CLASES = dict(
    fuego=dict(tela='c42323', forro='7a1420', borde='ffb13b', pelo=R5('5a1212 b3260f f0541a ff9b2e ffe27a'), piel=PIEL, iris='ff7a1a', ener=R5('7a1a08 d8430f ff7a1e ffc046 fff3b8')),
    agua=dict(tela='1f5fc4', forro='12306e', borde='a9ecff', pelo=R5('0c1f4c 173f86 2a6cc0 5cb4ec c2f3ff'), piel=PIEL, iris='2f8fe0', ener=R5('0d3f7a 1f7fc8 48bdf4 9ee8ff f2ffff')),
    aire=dict(tela='e0922f', forro='8a4f1e', borde='f8e2b0', pelo=R5('5f5a6e 9c98a8 d2cfd2 f3efe2 ffffff'), piel=R5('4a2430 93513f c67d55 e6a878 f8cfa0'), iris='3fae92', ener=R5('1d5a50 3f9f88 86dcc4 c4f7e4 ffffff')),
    tierra=dict(tela='93643f', forro='45301f', borde='8fd14a', pelo=R5('2a140f 52281a 7d4326 a96a3c d79c62'), piel=R5('3a1a1c 70402e a4663f c98d5c e8b98a'), iris='6fae2f', ener=R5('3a2a24 6e5444 a08468 cdb592 f1e4c6')),
    luz=dict(tela='efe0b4', forro='b98a3a', borde='f0b62e', pelo=R5('7a4a14 c98a26 f2c44c ffe68a fffbd2'), piel=PIEL, iris='d99a1a', ener=R5('8a5a10 e0a020 ffd84a fff2a0 ffffff')),
    oscuridad=dict(tela='4a2a9c', forro='22104e', borde='e884ff', pelo=R5('140a2a 2a1650 442678 6a42a8 9a72d6'), piel=R5('0c0618 160c28 20123a 2c1a4c 3a2460'), iris='f0a0ff', ener=R5('2a0f5a 5a2aa8 9558e0 c99aff f8e4ff')),
)
for c in CLASES.values(): c['K'] = rampa(mez(hx(c['tela']), hx(c['forro']), .55)); c['T'], c['F'], c['B'], c['I'] = rampa(c['tela']), rampa(c['forro']), rampa(c['borde']), rampa(c['iris'])
PANT, BOTA, METAL = rampa('3a3450'), rampa('6e4030'), rampa('8a8fa8')
PIEDRA, MADERA, MUSGO = rampa('8d8578'), rampa('8a5a34'), rampa('6aa83a')


def pose(cad, incl, cab, pF, pB, mF, mB, **k):
    r = math.radians; f = lambda q: (q[0], q[1] + SUELO, r(q[2]))
    return dict(cad=(cad[0], cad[1] + SUELO), incl=r(incl), cab=r(cab), pF=f(pF), pB=f(pB), mF=mF, mB=mB, **k)


def reposo(i, n=6):
    s, q = sin(TAU * i / n), sin(TAU * (i - 1) / n)
    return pose((0, -13.6 + .7 * s), 2, 1.5 * q, (-4, 0, 0), (4.5, 0, 0), (10, 7.6 + .8 * q), (-2, 9 + .4 * q), ojo='-' if i == n - 1 else 'o', e=i / n)


def caminar(i, n=8):
    p = i / n
    def pie(u):
        u %= 1
        if u < .5: t = u / .5; return (8 - 16 * t, 0, -14 * (1 - t) ** 3 + 28 * max(0, t - .6) / .4)
        t = (u - .5) / .5; return (-8 + 16 * t * t * (3 - 2 * t), -6 * sin(pi * t) ** .8, 48 * (1 - t) ** 1.2 - 14 * t)
    A = sin(TAU * p + 1.2); bob = 1.2 * cos(2 * TAU * (p - .17))
    return pose((0, -13.6 + bob), 9, -5 - 2 * cos(2 * TAU * (p - .05)), pie(p), pie(p + .5), (10 + 1.2 * A, 6 - A), (-3 + 6 * A, 8 - abs(A)), ojo='o', e=p, vaiven=1.6 + cos(2 * TAU * p))


LANZAR = [pose((-2, -11.5), -8, 8, (-6, 0, 0), (5, 0, 0), (-3, 2), (-6, 4), ojo='^', e=.1),
          pose((-1, -14.5), -10, 6, (-5, 0, 0), (5, 0, 0), (-7, -8), (9, -3), ojo='^', e=.3, grande=1.5),
          pose((3, -12.5), 14, -6, (-7, 0, 14), (8, 0, 0), (12.4, 2), (-8, 3), ojo='^', e=.5, grande=2.2, vaiven=4),
          pose((3, -12), 12, -6, (-7, 0, 12), (8, 0, 0), (12.4, 3.5), (-8, 4), ojo='^', e=.7, grande=1.8, vaiven=3),
          pose((1, -13), 6, -2, (-5, 0, 0), (6, 0, 0), (10, 6), (-4, 8), ojo='o', e=.9, vaiven=1)]
DANO = [pose((-3, -12.5), -18, -8, (-4, 0, 0), (7, -2, -18), (3, 7), (6, -5), ojo='x', e=.2, vaiven=-3),
        pose((-2, -12.5), -9, -2, (-5, 0, 0), (5, 0, 0), (5, 7), (3, 4), ojo='x', e=.6, vaiven=-1)]
MUERTE = [DANO[0], pose((-3, -10), -8, 10, (-8, 0, 20), (6, 0, 0), (2, 9), (4, 9), ojo='-', e=.3, nada=1),
          pose((-2, -7), 6, 24, (-10, 0, 55), (7, 0, 0), (3, 10), (5, 9), ojo='-', e=.5, nada=1),
          pose((-2, -6), -28, -4, (-3, 0, 20), (10, 0, 0), (-6, 8), (4, 9), ojo='x', nada=1),
          pose((0, -5), -62, -6, (10, -2, -25), (13, -1, -20), (-8, 1), (4, 6), ojo='x', nada=1),
          pose((1, -4.5), -84, 0, (13, -1, -60), (15, -2, -45), (-7, 3), (7, 3), ojo='-', nada=1),
          pose((1, -4), -86, 2, (14, 0, -55), (15, -1, -40), (-6, 4), (8, 3), ojo='-', nada=1)]
ANIMS = dict(reposo=([reposo(i) for i in range(6)], 6, True, 0), caminar=([caminar(i) for i in range(8)], 11, True, -.085),
             lanzar=(LANZAR, 14, False, -.05), dano=(DANO, 9, False, .03), muerte=(MUERTE, 9, False, 0))


def tela(cuadros, ciclo, viento, largo=8, paso=2.9):
    """Física de la capa: dos cadenas colgadas de los hombros, con viento e inercia."""
    n = len(cuadros); K = 10; anc = []
    for p in cuadros:
        cu = V(*p['cad']) + rot((0, -11), p['incl']); anc.append([cu + rot((-4.5, 2), p['incl']), cu + rot((2.5, 1.5), p['incl'])])
    ch = [np.array([anc[0][j] + V((-.75 + .3 * j) * i, paso * i * .95) for i in range(largo)]) for j in (0, 1)]; pv = [c.copy() for c in ch]
    sec = list(range(n)) * 6 if ciclo else [0] * 8 + list(range(n)); out = []
    for si, i in enumerate(sec):
        i0 = sec[si - 1] if si else i
        for k in range(K):
            t = (k + 1) / K; ph = TAU * (i + t) / n
            for j in (0, 1):
                c, v0 = ch[j], pv[j]; A = anc[i0][j] * (1 - t) + anc[i][j] * t; v = (c - v0) * .92; v0[:] = c; c += v; c[:, 1] += .06
                ix = np.arange(largo); c[:, 0] += viento * (1 - .35 * j) - (.016 if viento <= 0 else 0) * (1 - j)
                c[:, 1] += abs(viento) * .5 * np.sin(ph * 2 - ix * .8 + j); c[:, 0] += .012 * np.sin(ph - ix * .7) * ix / largo
                c[0] = A
                for _ in range(8):
                    for q in range(largo - 1):
                        d = c[q + 1] - c[q]; l = max(np.hypot(*d), 1e-6); e = d * (1 - paso / l)
                        if q: c[q] += e / 2; c[q + 1] -= e / 2
                        else: c[q + 1] -= e
                    c[:, 1] = np.minimum(c[:, 1], SUELO - .5)
        out.append([c.copy() for c in ch])
    return out[-n:]


def energia(c, id, q, e, k, R):
    """Lo que cada mago lleva en la mano."""
    x, y = q; f = sin(TAU * e); r = 3 * k
    if id == 'fuego':
        c.p(R, B((x - r, y), (x - r * .6, y - r * 1.5), (x + f, y - r * 2.6), (x + r * .7, y - r * 1.2), (x + r, y), (x, y + r)), R=9, luz=.1, brilla=True)
        c.p(R, E(x, y - r * .2, r * .5, r * .8), tono=4, linea=False, brilla=True)
    elif id == 'agua':
        c.p(R, E(x, y - r * .6, r * 1.05), R=r, brilla=True)
        for i in range(2): c.p(R, E(*pol(r * 1.9, TAU * (e + i / 2), (x, y - r * .6)), .9), tono=3, brilla=True)
    elif id == 'aire':
        for i in range(3): c.l(R, [pol(r * (.6 + .35 * i), TAU * e + i * 2 + t * .5, (x, y - r * .5)) for t in range(6)], 1.2, 3 + i % 2, brilla=True)
    elif id == 'tierra':
        c.p(R, P(*[pol(r * (1.2 if j % 2 else .9), TAU * (j / 7 + e / 7), (x, y - r * .7)) for j in range(7)]), R=2, brilla=False)
        for i in range(3): c.p(R, E(*pol(r * 2, TAU * (e + i / 3), (x, y - r * .7)), .9), tono=2 + i % 2)
    elif id == 'luz':
        c.p(R, estrella(x, y - r * .6, r * (1.7 + .3 * f), r * .55, 4), tono=3, brilla=True); c.p(R, E(x, y - r * .6, r * .55), tono=4, linea=False, brilla=True)
    else:
        c.p(R, E(x, y - r * .6, r), R=r, luz=-.15, brilla=True)
        for i in range(3): a = TAU * (e + i / 3); c.p(R, T([pol(r, a, (x, y - r * .6)), pol(r * 1.6, a + .5, (x, y - r * .6)), pol(r * 1.9, a + 1.1, (x, y - r * .6))], .9, .4), tono=2, linea=False, brilla=True)


def dibujar(id, q, capa):
    d = CLASES[id]; c = Lienzo(W, H); cad = V(*q['cad']); a = q['incl']; ar = rot((0, -1), a); de = rot((1, 0), a)
    grande = id == 'tierra'; cu = cad + ar * (11.5 if grande else 11); g = lambda x, y: rot((x, y), a + q['cab']); cb = cu + g(1.5, -8)
    TT, F, BO, PI, EN = d['T'], d['F'], d['B'], d['piel'], d['ener']; e = q.get('e', 0); on = sin(TAU * e)
    hF, hB = cu + rot((-2.5, 3), a), cu + rot((3.5, 2.5), a); vv = q.get('vaiven', 0)
    A, Z = capa
    if id == 'aire' and not q.get('nada') and q.get('ojo') == 'o': q = {**q, 'mB': (12.6, 5 + on * .5), 'mF': (6, 9)}
    # detrás: pelo largo, capa y bastón
    if id == 'agua': c.p(d['pelo'], [B(cb + g(-3, -9), cb + g(-10, -5), A[3] + V(-4, -1), A[5] + V(-3.5, 1), A[6] + V(1, 1), A[4] + V(4, 0), cb + g(1, 4))], R=6)
    if id == 'luz': c.p(d['pelo'], [B(cb + g(-3, -9), cb + g(-10, -4), A[3] + V(-3.5, 0), A[4] + V(-1, 2), A[3] + V(4, 0), cb + g(1, 4))], R=6)
    c.p(d['K'], [P(*A, *Z[::-1])] + T(A, 1.2, 1.8), R=7, luz=-.05)
    c.l(BO, A[-1:] .tolist() + Z[-1:].tolist(), 1.3, 2)
    def brazo(h, m, atras):
        ex = (1 if m[1] > -3 else -1); co, mn = ik(h, h + V(*m), 6.3, 6.3, ex); b = -.28 if atras else 0
        c.p(TT, [C(h, co, 3.1 + grande * .5, 2.7), C(co, co + (mn - co) * .62, 2.8, 3.5)], R=3.2, luz=b)
        c.p(BO, C(co + (mn - co) * .55, co + (mn - co) * .66, 3.3), linea=False, tono=2 if atras else 3, dentro=TT)
        c.p(PI if id != 'oscuridad' else F, C(co + (mn - co) * .82, mn, 1.9, 2.2), R=2.4, luz=b); return mn
    def pierna(h, p, atras):
        to = V(p[0], p[1] - 2.3); ro, to = ik(h, to, 7, 7, -1); b = -.3 if atras else 0; k = rot((4, .4), p[2])
        c.p(PANT, [C(h, ro, 3.2, 2.8), C(ro, to, 2.7, 2.3)], R=3, luz=b)
        c.p(BOTA, [C(ro + (to - ro) * .4, to, 2.8, 2.4), C(to, to + k, 2.4, 1.9)], R=2.6, luz=b)
    mn = brazo(hB, q['mB'], True)
    if id == 'aire' and not q.get('nada'):
        u = rot((0, -1), a * .6 - .12)
        c.p(MADERA, T([mn - u * 13, mn, mn + u * 21, mn + u * 25 + V(3, 0), mn + u * 28 + V(1, 0)], 1.3, 1.1), R=1.6)
        c.p(EN, E(*(mn + u * 25 + V(-1.5, -1)), 2.8), R=3, brilla=True); c.p(PI, E(*mn, 2.2), R=2.4, luz=-.2)
    pierna(cad + de * 2, q['pB'], True); pierna(cad - de * 1.5, q['pF'], False)
    # túnica larga con ruedo y abertura
    ci = cad + ar * 3; an = 1.25 if grande else 1; xF, xB = q['pF'][0] - cad[0], q['pB'][0] - cad[0]
    iz, der = min(xF, xB, -4) * .55, max(xF, xB, 4) * .55; caida = 8.2
    rI, rD = cad - ar * (caida - abs(vv) * .5) + de * (iz - 4.4 * an - vv * .8), cad - ar * caida + de * (der + 3.8 * an - vv * .3)
    c.p(TT, [B(ci - de * 4.6 * an, ci + de * 4.8 * an, rD, cad - ar * (caida + 1.2), rI), C(cad + ar * 2, cu - ar * 2.4, 4.8 * an, 5.3 * an)], R=5.5)
    c.p(BO, T([rI + ar * .8, cad - ar * caida, rD + ar * .8], .9, .9), linea=False, tono=2, dentro=TT)
    c.l(BO, [cu - ar * 3 + de * 1.8, ci + de * 1.6, cad - ar * 8 + de * (der * .4 + 1)], 1.3, 3, dentro=TT)
    for k in (-3.2, 4.2): c.l(TT, [ci - ar * 3 + de * k * .8, cad - ar * 7 + de * (k * 1.3)], 1, 1, dentro=TT)
    c.p(F, C(ci - de * 4.6 * an, ci + de * 4.9 * an, 1.5), linea=False, tono=1, dentro=TT); k = ci + de * 1.6; c.d(k[0] - 1, k[1] - 1, BO[3], 3, 3); c.d(k[0], k[1], BO[1])
    if id == 'agua':  # faja de seda
        c.p(rampa('7fdcf6'), T([cu - ar * 2 - de * 4.5, ci - de * 1, ci - ar * 2 + de * 5], 1.5, 1.7), R=2, dentro=TT)
        c.p(rampa('7fdcf6'), T(curva(ci - ar * 1 + de * 4.6, ci - ar * 6 + de * (7 - vv), ci - ar * (11 + on) + de * (5 - vv * 1.6)), 1.6, 1.9), R=2)
    # cabeza
    HR = d['pelo']
    if id == 'oscuridad':
        c.p(TT, [B(cb + g(9.5, 2), cb + g(8.8, -6), cb + g(3, -11.5), cb + g(-5, -14), cb + g(-9.8, -6.5), cb + g(-11.5, 2), cb + g(-6.5, 9), cb + g(4, 8.6))], R=8)
        c.p(PI, [B(cb + g(8, 2.5), cb + g(7, -4.5), cb + g(2, -6.6), cb + g(-1.5, -2), cb + g(-.6, 5), cb + g(4, 7))], R=6, luz=-.1)
        c.l(BO, [cb + g(8.6, 3), cb + g(7.8, -5), cb + g(2.4, -7.6), cb + g(-2.4, -2.4), cb + g(-1.4, 5.4)], 1.2, 3)
    else:
        c.p(PI, C(cb + g(.8, -1), cb + g(1.6, 1.2), 8.3, 7.2), R=9, luz=.38)
    if id == 'tierra':  # barba
        c.p(HR, [B(cb + g(-5, 1), cb + g(-1, 3.8), cb + g(4, 4), cb + g(8.6, 2.6), cb + g(9.4, 6), cb + g(6, 11), cb + g(3, 13 + on * .5), cb + g(-1, 11), cb + g(-5.5, 7))], R=5); c.d(*(cb + g(4.4, 5.4)), HR[0], 3, 1)
    elif id not in ('luz',): c.p(F if id != 'oscuridad' else BO, C(cu + rot((-4.6, .8), a), cu + rot((4.8, 1.2), a), 2.4, 2.2), R=2.6, luz=.1)
    else: c.p(BO, C(cu + rot((-4.6, .8), a), cu + rot((4.8, 1.2), a), 1.7), R=2)
    PEL = dict(
        fuego=[(10, -2.5), (11.5, -7), (8.5, -9.5), (10 + on, -15), (4.5, -12), (3 + on * 1.5, -19), (-1.5, -13.5), (-5 + on * 1.4, -18.5), (-7, -12), (-13 + on, -14), (-10.5, -7.5), (-15.5 + on * .7, -5), (-11, -1.5), (-13, 3), (-8, 3.4), (-5, 6), (-2, -.5), (-.5, -4.5), (1.8, -2), (3.6, -6), (5.8, -3), (7.4, -6)],
        agua=[(10.6, -1), (11, -7), (7, -11.4), (0, -12.8), (-7, -10.8), (-11, -4), (-10.4, 4), (-9, 11), (-6, 6), (-4.6, 10.5), (-3, 3), (-2, -.5), (0, -4), (1.6, -1.6), (3.4, -5.6), (6, -2.6), (7.4, -6), (9.2, -2.6)],
        aire=[(10, -2.2), (13, -7), (9.6, -9), (11.5, -14), (6, -12.4), (4.5, -17), (0, -13), (-4, -16), (-6, -11.4), (-12, -12), (-10.4, -6.4), (-14.5, -3.4), (-10.6, -.6), (-11.4, 4.4), (-7, 3.4), (-4.6, 6), (-2.4, -.4), (-.6, -4), (2, -1.6), (4, -5), (6.4, -2.4), (8, -5.4)],
        tierra=[(9.8, -3), (11.4, -8), (8, -10), (7.5, -14), (3, -12.2), (-1, -15), (-4, -12), (-9.4, -12), (-9.8, -7), (-13, -4), (-10.4, 0), (-10.6, 5), (-5, 5), (-3.6, -1), (-1, -4.6), (3, -4), (5, -6), (8, -4.4)],
        luz=[(10, 1.5), (10.8, -6.4), (6.5, -11.4), (0, -12.8), (-7, -10.8), (-11, -4), (-10.4, 4), (-9, 10), (-6.4, 6), (-4.8, 9), (-3.4, 1), (-1, -3.4), (1.6, -5.4), (5, -7), (8, -4)])
    if id in PEL: c.p(HR, P(*[cb + g(*k) for k in PEL[id]]) if id != 'luz' else B(*[cb + g(*k) for k in PEL[id]]), R=6, luz=.05, brilla=False)
    if id == 'fuego': c.p(HR, P(*[cb + g(*k) for k in [(9 + on, -13), (6, -9), (3 + on * 1.5, -17), (0, -10), (-5 + on * 1.4, -16.5), (-5, -9), (-11 + on, -12), (-6, -6), (4, -7)]]), linea=False, tono=4 if e < .5 else 3, dentro=HR, brilla=True)
    if id == 'agua': c.p(EN, [E(*(cb + g(-6.5, -6)), 2.4), E(*(cb + g(-8.6, -3)), 1.6)], R=2, brilla=True); [c.l(HR, [cb + g(*k) for k in w], 1, t, dentro=HR) for w, t in (([(1, -11), (-3, -7), (-5, 3)], 1), ([(5, -10), (3, -7.5)], 3), ([(-6, -8), (-8.4, -2), (-8.4, 4)], 3))]
    if id == 'aire':  # vincha de viajero con cinta al viento
        c.p(TT, T([cb + g(-10.4, -3.6), cb + g(-2, -8), cb + g(10.4, -7.4)], 1.3, 1.1), R=2)
        c.p(TT, T(curva(cb + g(-10, -3.5), cb + g(-14, -2 + on), cb + g(-14.5 - vv, 6 - on * 2)), 1.2, 1.1), R=2)
    if id == 'tierra': c.p(MUSGO, T([cb + g(-10.4, -4.4), cb + g(-1, -8.6), cb + g(10, -7)], 1, 1), R=2); c.p(MUSGO, P(cb + g(-8, -5), cb + g(-14, -9.5), cb + g(-6.4, -8)), R=2)
    if id == 'luz':
        if not q.get('nada'):
            o = cb + g(-1, -16.5 + on * .7); c.p(BO, [E(*o, 8.2, 2.9, a), ('-', E(*(o + V(0, .2)), 6, 1.3, a))], R=1.6, luz=.2, brilla=True)
        c.p(BO, E(*(cb + g(5.4, -8)), 1.5), R=2, luz=.3, brilla=True)
    # ojos
    o = q.get('ojo', 'o'); ink, iris = TINTA, d['I'][2]
    for x in (3, 7.6):
        p = cb + g(x, .2)
        if id == 'oscuridad':
            G = d['I']
            if o == 'o': c.d(p[0], p[1], G[4], 2, 3, True); c.d(p[0], p[1] + 2, G[2], 2, 1, True)
            elif o == '-': c.d(p[0], p[1] + 1, G[2], 2, 1, True)
            elif o == '^': c.d(p[0], p[1] + 1, G[4], 2, 2, True); c.d(p[0] + (0 if x > 5 else -1), p[1], G[3], 2, 1, True)
            else: c.d(p[0], p[1], G[2], 1, 1, True); c.d(p[0] + 1, p[1] + 1, G[2], 1, 1, True); c.d(p[0], p[1] + 2, G[2], 1, 1, True)
        elif o == 'o': c.d(p[0], p[1], ink, 2, 4); c.d(p[0], p[1] + 2, iris, 2, 2); c.d(p[0], p[1], (255, 255, 255))
        elif o == '-': c.d(p[0], p[1] + 2, ink, 2, 1)
        elif o == '^': c.d(p[0], p[1] + 1, ink, 2, 3); c.d(p[0], p[1] + 2, iris, 2, 2); c.d(p[0] - (1 if x > 5 else 0), p[1], ink, 2, 1)
        else: c.d(p[0], p[1] + 1, ink); c.d(p[0] + 1, p[1] + 2, ink); c.d(p[0], p[1] + 3, ink)
        if id in ('agua', 'luz') and o == 'o': c.d(p[0] + (2 if x > 5 else -1), p[1], ink)
    # hombreras y brazo delantero
    ma = brazo(hF, q['mF'], False)
    if grande:
        h = hF + ar * 1.2; c.p(PIEDRA, P(h + V(-6.5, 3), h + V(-6, -2.5), h + V(-2, -5), h + V(3.4, -3.6), h + V(5, 2), h + V(1, 3.6)), R=3, tex=.12); c.p(MUSGO, B(h + V(-6, -2), h + V(-2, -5.4), h + V(2.4, -4), h + V(-1, -2.6)), R=2)
    if not q.get('nada'): k = q.get('grande', 1); energia(c, id, ma + V(.8 + 4.2 * (k > 1) * (1 if q['mF'][0] > 0 else -1), -1.2), e, k, EN)
    return c.contorno()


def generar(id):
    filas, meta = [], {}
    for n, (cu, fps, ciclo, v) in ANIMS.items():
        meta[n] = dict(row=len(filas), frames=len(cu), fps=fps, loop=ciclo)
        filas.append([dibujar(id, q, k) for q, k in zip(cu, tela(cu, ciclo, v))])
    return filas, dict(fw=W, fh=H, anims=meta)
