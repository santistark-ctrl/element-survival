"""Genera todos los sprites en assets/ y escribe assets/manifest.json.

    pip install pillow numpy scipy
    python3 tools/arte/generar.py              # todo
    python3 tools/arte/generar.py lobo tornado # solo algunos ids o categorías (decor, chests...)
"""
import json, os, re, sys
from multiprocessing import Pool
import personajes, enemigos, jefes, poderes as po, objetos, suelos, lugares, iconos
import jefes_finales  # noqa: F401  (trae también las otras dos tandas)
import enemigos_pradera, enemigos_tardios, enemigos_cripta, enemigos_extremos, enemigos_abismo  # noqa: F401  (agregan a enemigos.E_ los que ya tienen las cuatro animaciones)
BASE = set(po.G_)
import niveles, niveles_agua, niveles_tierra, niveles_aire, niveles_luz, niveles_osc, niveles_verde, niveles_sinergias  # noqa: E402  (agregan a po.G_ los aspectos y las piezas)
import anillos, aspectos, aspectos_fuego, aspectos_agua, aspectos_rayo, aspectos_hielo, aspectos_oscuridad, aspectos_luz, aspectos_metal, aspectos_espiritu  # noqa: E402
from motor import guardar, compactar

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); SAL = os.path.join(RAIZ, 'assets')
TAM = {m[0]: int(m[1]) for m in re.findall(r"(\w+):\s*\{ name.*?size: (\d+)", open(os.path.join(RAIZ, 'src/data/enemies.js')).read())}
D = po.disparo
# un disparo por enemigo que ataca de lejos; 'furia' es el anillo de los jefes enfurecidos
DISPAROS = {
    'orbe_violeta': D(po.VIOL, 'orbe'), 'hongo': D(po.VEN, 'baba'), 'ojo': D(po.CARNE, 'ojo'), 'magmoide': D(po.FUE, 'llama'),
    'espiritu_hielo': D(po.HIELO, 'cristal'), 'vacuo': D(po.VAC, 'media'), 'demonio': D(po.SAN, 'llama', 6),
    'ojo_ancestral': D(po.CARNE, 'ojo', 8), 'orbe_primordial': D(po.LUZ_, 'orbe', 8), 'dragon_igneo': D(po.FUE, 'llama', 8),
    'gigante_escarcha': D(po.HIELO, 'cristal', 8), 'heraldo_vacio': D(po.VAC, 'ojo', 8), 'avatar_ruina': D(po.SAN, 'craneo', 8),
    'furia': D(po.SAN, 'orbe', 7),
}

# aspectos y piezas de un poder: el juego los pide recién cuando tenés ese poder
_ids = sorted(re.findall(r"^  (\w+): P\(", open(os.path.join(RAIZ, 'src/data/powers.js')).read(), re.M), key=len)
PEREZOSAS = {i: p for i in po.G_ if i not in BASE for p in _ids if i.startswith(p + '_')}


COMPACTAS = ('player', 'enemies', 'bosses', 'powers', 'shots')  # las que más memoria ocupan; el resto queda en grilla


def tareas():
    out = [('player', i) for i in personajes.CLASES] + [('enemies', i) for i in enemigos.E_] + [('bosses', i) for i in jefes.J_]
    return out + [('powers', i) for i in (*po.G_, *anillos.L_, *aspectos.A_)] + [('shots', i) for i in DISPAROS] + list(objetos.O_) + [('tiles', i) for i in suelos.T_] + [('decor', i) for i in suelos.D_] + [('places', i) for i in lugares.L_] + [('icons', 'iconos')]


def uno(t):
    cat, id = t
    if cat == 'icons':
        im, m = iconos.generar(id); os.makedirs(os.path.join(SAL, cat), exist_ok=True); im.save(os.path.join(SAL, cat, id + '.png'), optimize=True)
        return cat, id, dict(file=f'{cat}/{id}.png', **m)
    if cat == 'player': filas, m = personajes.generar(id); m['scale'] = round(m['fh'] / 52, 4)
    elif cat == 'enemies': filas, m = enemigos.generar(id, TAM)
    elif cat == 'bosses': filas, m = jefes.generar(id, TAM); m['lazy'] = id  # el juego la pide un minuto antes de que llegue
    elif cat == 'shots': filas, m = po.generar_disparo(DISPAROS[id], id)
    elif cat in ('orbs', 'ui', 'chests', 'altars'): filas, m = objetos.generar(cat, id)
    elif cat == 'places': filas, m = lugares.generar(id)
    elif cat in ('tiles', 'decor'): filas, m = suelos.generar(cat, id)
    elif id in anillos.L_: filas, m = anillos.generar(id)
    elif id in aspectos.A_: filas, m = aspectos.generar(id)
    else:
        filas, m = po.generar(id)
        if id in PEREZOSAS: m['lazy'] = PEREZOSAS[id]
    os.makedirs(os.path.join(SAL, cat), exist_ok=True); f = f'{cat}/{id}.png'
    if cat in COMPACTAS:
        hay, m['cols'], m['cuadros'] = compactar(filas, os.path.join(SAL, f))
    else: hay = guardar(filas, os.path.join(SAL, f))
    if hay: m['glow'] = True
    if len(filas) > 1: m['rows'] = len(filas)
    return cat, id, dict(file=f, **m)


def escribir_manifiesto(man, ruta):
    """Un sprite por renglón, para que los cambios se lean bien."""
    linea = lambda m: re.sub(r'"cuadros": \[[^]]*\]', lambda x: x[0].replace(', ', ','), json.dumps(m, default=lambda o: int(o) if hasattr(o, 'item') else str(o)))
    cs = [f'  {json.dumps(c)}: {{' + ('\n' + ',\n'.join(f'    {json.dumps(i)}: {linea(m)}' for i, m in e.items()) + '\n  ' if e else '') + '}' for c, e in man.items()]
    with open(ruta, 'w') as f: f.write('{\n' + ',\n'.join(cs) + '\n}\n')


if __name__ == '__main__':
    ruta = os.path.join(SAL, 'manifest.json'); man = json.load(open(ruta)); ids = sys.argv[1:]
    ts = [t for t in tareas() if not ids or t[1] in ids or t[0] in ids]
    if not ids:
        for c in ('player', 'enemies', 'bosses', 'powers', 'shots', 'orbs', 'ui', 'chests', 'altars', 'tiles', 'decor', 'places', 'icons'): man[c] = {}
    with Pool(max(1, min(3, os.cpu_count() or 1))) as p:
        for cat, id, m in p.imap(uno, ts): man.setdefault(cat, {})[id] = m
    escribir_manifiesto(man, ruta)
    print(len(ts), 'sprites')
