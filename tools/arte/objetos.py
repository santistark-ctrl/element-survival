"""Objetos que se recogen: gemas de experiencia, moneda, corazón y un cofre por rareza."""
from poderes import *
from poderes import ajustar

O_ = {}  # (categoria, id) -> datos


def objeto(cat, id, w, h, n, fps):
    def deco(f): O_[(cat, id)] = dict(f=f, w=w, h=h, n=n, fps=fps); return f
    return deco


# ─── Gemas: sólidos con caras planas que giran sobre su eje ───
def solido(c, R, n, r, alto, bajo, giro, mesa=0., inc=.32, x=0, y=0, brillo=True):
    """n lados, cintura de radio r, punta arriba y abajo. mesa: radio de la cara plana de arriba (0 = punta)."""
    ani = lambda rr, yy: [np.array([rr * sin(giro + TAU * i / n), yy, rr * cos(giro + TAU * i / n)]) for i in range(n)]
    cin = ani(r, 0); arr = ani(r * mesa, -alto); pie_ = np.array([0, bajo, 0]); caras = []
    for i in range(n):
        j = (i + 1) % n; caras.append([cin[i], cin[j], pie_])
        caras.append([cin[i], cin[j], arr[j], arr[i]] if mesa else [cin[i], cin[j], np.array([0, -alto, 0])])
    if mesa: caras.append(arr)
    ci, si = cos(inc), sin(inc); g = lambda p: np.array([p[0], p[1] * ci + p[2] * si * .6, p[2] * ci - p[1] * si])
    for f in caras:
        q = [g(p) for p in f]; N = np.cross(q[1] - q[0], q[2] - q[0]); m = sum(q) / len(q)
        if np.dot(N, m - g(np.array([0, (bajo - alto) / 2, 0]))) < 0: N = -N
        if N[2] <= 0.01: continue
        li = float(np.dot(N / np.linalg.norm(N), LUZ)); tono = 4 if li > .93 else 3 if li > .66 else 2 if li > .3 else 1
        c.p(R, P(*[(x + p[0], y + p[1]) for p in q]), linea=False, tono=tono, brilla=brillo and tono >= 3)
GEMA = {'azul': R5('0c2a6a 1c5cc4 3f9cf4 9ad8ff ffffff'), 'morado': R5('34085a 7a22a8 b850d8 eaa4ff ffffff'),
        'dorado': R5('6a3404 cc7c0c ffc428 ffee90 ffffff'), 'rojo': R5('5a0414 b8142c f04848 ffa098 ffffff')}
def destello(c, x, y, t, f, R, r=4):
    k = 1 - abs(((t - f) % 1) * 6 - 1)
    if k > 0: chispa(c, x, y, max(1.4, r * k), R)


@objeto('orbs', 'azul', 32, 36, 8, 10)
def _(c, t): solido(c, GEMA['azul'], 4, 6.4, 8, 8, t * TAU / 4); destello(c, -3, -5, t, .1, GEMA['azul'], 3)
@objeto('orbs', 'morado', 40, 44, 8, 10)
def _(c, t): solido(c, GEMA['morado'], 6, 8.4, 11, 11, t * TAU / 6); destello(c, -4, -7, t, .1, GEMA['morado'], 4)
@objeto('orbs', 'dorado', 52, 52, 8, 10)
def _(c, t):
    R = GEMA['dorado']; solido(c, R, 8, 12.5, 6.5, 14, t * TAU / 8, mesa=.6, inc=.42, y=-3); destello(c, -7, -8, t, .1, R, 5); destello(c, 8, 2, t, .6, R, 3)
@objeto('orbs', 'rojo', 72, 76, 8, 10)
def _(c, t):
    R = GEMA['rojo']; an = [(TAU * i / 3 + t * TAU / 3) for i in range(3)]
    for a in sorted(an, key=cos):  # tres esquirlas que orbitan
        if cos(a) < 0: solido(c, R, 4, 3, 5, 5, t * TAU, x=sin(a) * 19, y=4 + cos(a) * 6)
    solido(c, R, 6, 13, 19, 19, t * TAU / 6, mesa=.28, inc=.3)
    for a in an:
        if cos(a) >= 0: solido(c, R, 4, 3, 5, 5, t * TAU, x=sin(a) * 19, y=4 + cos(a) * 6)
    destello(c, -7, -11, t, .1, R, 6); destello(c, 7, 7, t, .6, R, 4)


@objeto('ui', 'coin', 30, 30, 8, 11)
def _(c, t):
    a = t * TAU; w = cos(a); s = abs(w); r = 6.8; g = 1.5 * abs(sin(a)); R = ORO
    if s < .15: c.p(R, C((0, -r + 1.5), (0, r - 1.5), 1.6), linea=False, tono=2); c.d(-1, -4, R[3], 1, 7); return
    c.p(R, [E(-g, 0, max(.8, r * s), r), E(g, 0, max(.8, r * s), r), P((-g, -r), (g, -r), (g, r), (-g, r))], linea=False, tono=1)
    x = g if sin(a) * w > 0 else -g
    if s > .15:
        c.p(R, E(x, 0, r * s, r), R=2.4, linea=False, luz=.12)
        c.p(R, E(x, 0, r * s * .68, r * .68), linea=False, tono=2)
        if s > .5: c.p(R, P(*[(x + p[0] * s, p[1]) for p in (pol(3.6 if i % 2 == 0 else 1.6, i * pi / 4 - pi / 2) for i in range(8))]), linea=False, tono=4, corte=.42)
        elif s > .3: c.p(R, P((x - .7, -3), (x + .7, -3), (x + .7, 3), (x - .7, 3)), linea=False, tono=4)
    destello(c, -3, -4, t, .0, R, 3.4)


@objeto('ui', 'heart', 40, 40, 8, 9)
def _(c, t):
    R = R5('5a0420 b81440 f83c64 ff9cac ffffff'); k = 1 + .13 * max(0, sin(TAU * t * 2)) * (1 if t < .55 else 0)
    f = lambda e: B(*[(x * e, y * e) for x, y in ((0, 9.5), (-7.5, 3), (-10, -3), (-7.5, -7.6), (-3, -7.6), (0, -4.6), (3, -7.6), (7.5, -7.6), (10, -3), (7.5, 3))])
    c.p(R, f(k), R=6, luz=.12); c.p(R, E(-4.8 * k, -4 * k, 2.2, 1.5, -.6), linea=False, tono=4, brilla=True)
    c.p(R, C((-.8, 5.6 * k), (4.8 * k, .8), .6), linea=False, tono=3, brilla=True)


# ─── Cofres: más adornados cuanto más raros ───
MAD = R5('24120c 53301e 86532f b07a48 d8a870'); HIERRO = R5('1c2030 4a5268 7e8aa2 b8c4d6 ffffff')
COFRE = {'gris': (MAD, HIERRO, 0), 'verde': (MAD, R5('0e3a1c 2a7a3a 58b862 a8eca0 f0ffe8'), 1), 'azul': (R5('0e1a3a 1e3c78 3464b0 6c9ce0 c8e4ff'), HIERRO, 2),
         'morado': (R5('220a3a 4c1c74 7c36ac b070dc ecccff'), ORO, 3), 'dorado': (R5('5a3004 a86c10 e4a828 ffdc68 fffbd8'), R5('3a1408 8a3014 cc5a24 f49a50 ffe0b0'), 4),
         'rojo': (R5('38060c 7c1020 bc2430 ec5c54 ffc4b0'), ORO, 5), 'blanco': (R5('4c4a78 9c9cc8 d8daf0 f4f6ff ffffff'), ORO, 6)}
JOYA = {'azul': GEMA['azul'], 'morado': GEMA['morado'], 'dorado': GEMA['rojo'], 'rojo': GEMA['dorado'], 'blanco': HIELO}


def cofre(id):
    M_, H_, niv = COFRE[id]; J = JOYA.get(id)
    def f(c, t):
        if niv >= 6:  # alas
            al = onda(t) * .12
            for l in (-1, 1):
                for i in range(4): q = pol(16 - i * 2.4, (-.75 + i * .36 + al), (0, 0)); c.p(BLANCO, C((l * 15, -3 + i * 2.2), (l * (15 + q[0]), -3 + i * 2.2 + q[1]), 3 - i * .2, 1.2), R=3)
        if niv >= 5:
            for l in (-1, 1): c.p(ORO, T(curva((l * 13, -10), (l * 21, -12), (l * 20, -21)), 2.6, .7), R=2.4) if niv == 5 else None
        c.p(M_, P((-17, -3), (17, -3), (16, 13), (-16, 13)), R=7, luz=.02)                       # cuerpo
        for y in (2, 7.5): c.l(M_, [(-15, y), (15, y)], 1, 1, dentro=M_)
        c.p(M_, B((-18, -3), (-18.4, -9), (-14, -15), (0, -16.6), (14, -15), (18.4, -9), (18, -3), (0, -2.6)), R=9, luz=.1)  # tapa
        c.l(M_, [(-16, -9.6), (16, -9.6)], 1, 1, dentro=M_)
        for x in (-12, 12):                                                                     # flejes
            c.p(H_, P((x - 2.4, -15.4), (x + 2.4, -15.8), (x + 2.4, 13.4), (x - 2.4, 13.4)), R=2.2, luz=.1)
            for y in (-11, 0, 9): c.d(x - 1, y, H_[4])
        c.p(H_, P((-18, -4.6), (18, -4.6), (18, -1.4), (-18, -1.4)), R=1.8, luz=.1)
        if niv >= 3: c.p(LUZ_, P((-16, -1.8), (16, -1.8), (16, -.6), (-16, -.6)), linea=False, tono=2 + (onda(t) > 0), brilla=True)  # luz que se escapa
        if niv >= 4: c.p(H_, P((-18, 10.6), (18, 10.6), (18, 14), (-18, 14)), R=1.8, luz=.1)
        c.p(ORO, B((-4, -6), (4, -6), (4.4, 0), (0, 4.6), (-4.4, 0)), R=3, luz=.1)              # cerradura
        if J: c.p(J, P((0, -5), (3, -1.4), (0, 2.6), (-3, -1.4)), linea=False, tono=2); c.p(J, P((0, -5), (-3, -1.4), (0, -1.4)), linea=False, tono=4, brilla=True); c.p(J, P((0, -5), (3, -1.4), (0, -1.4)), linea=False, tono=3, brilla=True)
        else: c.p(INK, [E(0, -2, 1.3), P((-.8, -2), (.8, -2), (.8, 1.4), (-.8, 1.4))], linea=False, tono=0)
        if niv >= 4: c.p(ORO, B((-5, -16), (0, -20.6), (5, -16), (0, -13.6)), R=2.6); c.p(J, E(0, -16.6, 1.8), linea=False, tono=3, brilla=True)
        # reflejo que recorre la tapa y la madera
        u = -26 + ((t * 1.7) % 1.7) * 44
        if t < .62: c.p(M_, P((u, -17), (u + 4, -17), (u - 4, 14), (u - 8, 14)), linea=False, tono=4, dentro=M_)
        destello(c, -13, -13, t, .55, LUZ_, 5)
        if niv >= 2: destello(c, 14, 4, t, .8, LUZ_, 4)
        if niv >= 5: destello(c, 6, -18, t, .2, LUZ_, 5)
    return f


for _id in COFRE: objeto('chests', _id, 90, 70, 10, 9)(cofre(_id))


def generar(cat, id):
    d = O_[(cat, id)]; cu = []
    for i in range(d['n']): c = Lienzo(d['w'], d['h']); d['f'](c, i / d['n']); cu.append(c.contorno())
    ajustar(cu, id); return [cu], dict(fw=cu[0].w, fh=cu[0].h, ax=int(round(cu[0].ox)), ay=int(round(cu[0].oy)), frames=d['n'], fps=d['fps'])


# ─── Altares ───
PIE_ = R5('16141f 34323f 555365 7c7a8e a8a6b8')
def base_altar(c, R, t, w=24):
    """Dos escalones de piedra con runas del color R."""
    c.p(PIE_, [E(0, 14, w, 8), P((-w, 14), (w, 14), (w, 19), (-w, 19)), E(0, 19, w, 8)], R=4, tex=.14, luz=-.12); c.p(PIE_, E(0, 13, w - 1, 7.2), linea=False, tono=2)
    c.p(PIE_, [E(0, 8, w * .68, 5.4), P((-w * .68, 8), (w * .68, 8), (w * .68, 12), (-w * .68, 12)), E(0, 12, w * .68, 5.4)], R=3, tex=.12); c.p(PIE_, E(0, 7.6, w * .62, 4.6), linea=False, tono=3)
    for i in range(7):  # runas que laten en el borde
        a = pi * (.12 + .76 * i / 6); x, y = cos(a) * w * .86, 17 + sin(a) * 6.4; c.d(x - 1, y, R[3 if (t * 7 + i) % 7 < 3 else 2], 2, 3, brilla=True)
ELEM = {'fuego': FUE, 'agua': AGU, 'tierra': TIE, 'aire': AIR, 'luz': LUZ_, 'oscuridad': OSC_, 'naturaleza': NAT}
def altar_(R):
    def f(c, t):
        b = onda(t) * 1.6; base_altar(c, R, t)
        for l in (-1, 1):  # dos cuernos de piedra que sostienen el cristal
            c.p(PIE_, T(curva((l * 13, 9), (l * 21, -8), (l * 12, -22)), 4.4, 1.6), R=3.6, tex=.12); c.l(R, curva((l * 14.5, 4), (l * 18.6, -8), (l * 13, -17)), 1.2, 3, brilla=True, dentro=PIE_)
        solido(c, R, 6, 7, 11, 11, t * TAU / 6, mesa=.3, y=-11 + b); destello(c, -4, -17 + b, t, .1, R, 5); destello(c, 5, -5 + b, t, .6, R, 4)
        for i in range(4): q = (t + i / 4) % 1; c.d(cos(i * 2.3 + 1) * 11, 6 - q * 30, R[3], 1 + (q < .5), 1 + (q < .5), brilla=True)
    return f
for _k, _r in ELEM.items(): O_[('altars', _k)] = dict(f=altar_(_r), w=80, h=92, n=8, fps=9)
@objeto('altars', 'desafio', 80, 100, 8, 9)
def _(c, t):
    base_altar(c, SAN, t); c.p(PIE_, P((-9, 9), (-7, -12), (7, -12), (9, 9)), R=4, tex=.14); c.l(SAN, [(-3, 5), (0, -1), (-2, -8)], 1.2, 3, brilla=True, dentro=PIE_)
    for l in (-1, 1): c.p(HIERRO, C((l * 17, 10), (l * 17, -8), 1.4), R=1.6, luz=-.2); c.p(HIERRO, P((l * 17 - 4, -9), (l * 17 + 4, -9), (l * 17 + 2.6, -5), (l * 17 - 2.6, -5)), R=2, luz=-.2); llama(c, l * 17, -9, 3.2, 10, (t + .5 * (l > 0)) % 1, R=SAN)
    craneo(c, 0, -20, 9.5, ab=.4 + .3 * onda(t))
@objeto('altars', 'pozo', 84, 96, 8, 9)
def _(c, t):  # pozo de los recuerdos: guarda un ítem para otra partida
    b = onda(t); A = R5('0f3f8a 2a78dc 62b4ff b8e2ff ffffff'); T_ = rampa('8a3f3a')
    c.p(PIE_, [E(0, 15, 24, 9), P((-24, 6), (24, 6), (24, 15), (-24, 15)), E(0, 6, 24, 9)], R=6, tex=.16)
    c.p(INK, E(0, 5.6, 19.5, 6.4), tono=0); c.p(A, E(0, 7, 17, 4.6), linea=False, tono=1, brilla=True); c.p(A, E(-3 + b * 2, 6.6, 8, 1.8), linea=False, tono=3, brilla=True)
    for l in (-1, 1): c.p(MAD, P((l * 21 - 2, 6), (l * 21 + 2, 6), (l * 20 + 2, -22), (l * 20 - 2, -22)), R=2)
    c.p(MAD, T([(-20, -15), (20, -15)], 1.6, 1.6), R=1.6); c.l(rampa('c8b48a'), [(3, -14), (3, -5 + b)], 1.2, 3)
    c.p(MAD, P((-1.5, -5 + b), (7.5, -5 + b), (6.4, 2 + b), (-.4, 2 + b)), R=2); c.p(HIERRO, P((-1.6, -4 + b), (7.6, -4 + b), (7.4, -2.6 + b), (-1.4, -2.6 + b)), R=1)
    c.p(T_, P((-28, -20), (0, -36), (28, -20), (24, -17)), R=7, tex=.16); c.p(T_, P((-28, -20), (28, -20), (25, -16.5), (-25, -16.5)), R=2, luz=-.15)
    for i in range(4): u = (t + i / 4) % 1; x = (-11, 8, -4, 13)[i]; c.d(x + 2 * onda(u), 4 - u * 22, A[3 + (u < .5)], 2, 2, True)
