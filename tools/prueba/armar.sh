#!/bin/sh
# Arma dist/prueba/: el juego como está ahora más el botón "Probar los poderes" (tools/prueba/muestra.js).
set -e
cd "$(dirname "$0")/../.."
mkdir -p dist/prueba
tar -cf - --exclude='*.md' styles.css src assets | tar -xf - -C dist/prueba
cp tools/prueba/muestra.js dist/prueba/
python3 - <<'PY'
import json
s = open('index.html', encoding='utf-8').read()
v = json.load(open('package.json', encoding='utf-8'))['version']
desc = f'Element Survival, un juego de supervivencia en 2D para el navegador, en español e inglés. Elegís una clase de elemento, te movés, los ataques salen solos y vas subiendo de nivel y juntando cartas mientras llegan oleadas de enemigos y jefes. Pixel art con fondo oscuro. Se juega con teclado o tocando la pantalla. Es del estilo de Vampire Survivors y Magic Survival. Versión {v} de prueba.'
s = s.replace('<title>Element Survival</title>', f'<title>Element Survival {v} (prueba)</title>\n  <meta name="claude:search" content="{desc}" />')
s = s.replace('</body>', '  <script type="module" src="muestra.js"></script>\n</body>')
open('dist/prueba/index.html', 'w', encoding='utf-8').write(s)
PY
