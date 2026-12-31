#!/bin/sh
# Arma el link de prueba en dist/prueba/ (o en la carpeta que se le pase): el juego como está ahora
# más el botón "Campo de pruebas" (tools/prueba/muestra.js).
# El visor del link admite hasta 512 archivos, así que los dibujos que el juego pide poder por poder
# (los de assets/powers con `lazy` en el manifest) van juntos en un .json por poder.
set -e
cd "$(dirname "$0")/../.."
python3 - "${1:-dist/prueba}" <<'PY'
import base64, json, os, shutil, sys
D = sys.argv[1]
leer = lambda p: open(p, encoding='utf-8').read()
def guardar(p, s):
    with open(p, 'w', encoding='utf-8') as f: f.write(s)

juntos = {}
for e in json.loads(leer('assets/manifest.json'))['powers'].values():
    if e.get('lazy'):
        with open('assets/' + e['file'], 'rb') as f:
            juntos.setdefault(e['lazy'], {})[e['file']] = 'data:image/png;base64,' + base64.b64encode(f.read()).decode()
# dibujos para elegir (tools/arte/anillos.py): no son del juego, se suman solo acá
nuevos = json.loads(leer('tools/prueba/anillos/manifest.json')) if os.path.exists('tools/prueba/anillos/manifest.json') else {}
for id, e in nuevos.items():
    with open(f'tools/prueba/anillos/{id}.png', 'rb') as f:
        juntos.setdefault(e['lazy'], {})[e['file']] = 'data:image/png;base64,' + base64.b64encode(f.read()).decode()
sueltos = {'assets/' + a for g in juntos.values() for a in g}
for d in ('src', 'assets'):
    shutil.copytree(d, f'{D}/{d}', dirs_exist_ok=True, ignore=lambda c, l: [a for a in l if a.endswith('.md') or f'{c}/{a}' in sueltos])
for a in ('styles.css', 'tools/prueba/muestra.js'): shutil.copy(a, D)
for g, d in juntos.items(): guardar(f'{D}/assets/powers/{g}.json', json.dumps(d, indent=0))
if nuevos:
    s = leer('assets/manifest.json'); a = '\n  "powers": {\n'
    assert s.count(a) == 1
    guardar(f'{D}/assets/manifest.json', s.replace(a, a + ''.join(f'    {json.dumps(i)}: {json.dumps(e, separators=(",", ":"))},\n' for i, e in nuevos.items())))

s = leer('src/assets.js')
a = "loadImage('assets/' + def.file)"
assert s.count(a) == 1, 'cambió la carga de dibujos en src/assets.js: revisar tools/prueba/armar.sh'
s = s.replace(a, "loadImage(cat === 'powers' && def.lazy ? (await junto(def.lazy))[def.file] : 'assets/' + def.file)")
s += '''
// Solo en el link de prueba: los dibujos de cada poder vienen juntos en un archivo.
const JUNTOS = {};
const junto = (g) => JUNTOS[g] || (JUNTOS[g] = fetch(`assets/powers/${g}.json`).then((r) => r.json()).catch(() => ({})));
'''
guardar(f'{D}/src/assets.js', s)

s = leer('index.html')
v = json.loads(leer('package.json'))['version']
desc = f'Element Survival, un juego de supervivencia en 2D para el navegador, en español e inglés. Elegís una clase de elemento, te movés, los ataques salen solos y vas subiendo de nivel y juntando cartas mientras llegan oleadas de enemigos y jefes. Pixel art con fondo oscuro. Se juega con teclado o tocando la pantalla. Es del estilo de Vampire Survivors y Magic Survival. Versión {v} de prueba.'
s = s.replace('<title>Element Survival</title>', f'<title>Element Survival {v} (prueba)</title>\n  <meta name="claude:search" content="{desc}" />')
s = s.replace('</body>', '  <script type="module" src="muestra.js"></script>\n</body>')
guardar(f'{D}/index.html', s)
print(D, sum(len(f) for _, _, f in os.walk(D)), 'archivos')
PY
