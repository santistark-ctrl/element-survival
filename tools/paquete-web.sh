#!/bin/sh
# Arma dist/element-survival-web.zip, listo para subir a itch.io como juego HTML.
set -e
cd "$(dirname "$0")/.."
mkdir -p dist
# -FS deja el zip igual a la carpeta, aunque ya existiera uno anterior
zip -qr -FS dist/element-survival-web.zip index.html styles.css src assets -x '*.md' '*/.*'
unzip -l dist/element-survival-web.zip | tail -1
