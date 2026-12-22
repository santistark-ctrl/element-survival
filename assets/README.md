# Arte del juego (carpeta `assets/`)

Personajes, enemigos, jefes, poderes y disparos usan los sprites de esta carpeta. Se puede reemplazar de a uno: **lo que falte en `manifest.json` se dibuja por código**.

Los sprites actuales salen de `tools/arte/`. `python3 tools/arte/generar.py <id>` regenera uno y actualiza el manifest; sin id los regenera todos y pisa los PNG con el mismo nombre.

## Formato general

- **PNG con fondo transparente.**
- Animaciones: **tira horizontal de frames del mismo tamaño** (frame 1, frame 2, … de izquierda a derecha, en una sola fila).
- Estilo recomendado: pixel art de **32 x 32** para enemigos comunes, dibujado mirando a la **derecha** (el juego lo espeja solo). Podés usar otro tamaño: el juego escala cada sprite a su tamaño en pantalla.
- Registrá cada archivo en `manifest.json`:

```json
{
  "enemies": {
    "limo": { "file": "enemies/limo.png", "frames": 4, "fps": 6 }
  }
}
```

Campos: `file` (ruta dentro de `assets/`), `frames` (cantidad de frames; si se omite se calcula como ancho ÷ alto), `fw`/`fh` (tamaño de cada frame; si se omite se asume que los frames son cuadrados de la altura de la imagen), `fps` (velocidad de la animación), `scale` (multiplicador de tamaño, por defecto 1).

Campos opcionales:

- `rows` y `anims`: varias animaciones en un mismo archivo, una por fila. Ej.: `"anims": { "caminar": { "row": 1, "frames": 8, "fps": 11 } }`. Con `"loop": false` se queda en el último frame.
- `glow: true`: la **mitad de abajo** del PNG repite los mismos frames solo con las partes que brillan. Se suma después de la iluminación, así se ve en la oscuridad.
- `ax`/`ay`: punto de apoyo del sprite en píxeles, desde la esquina superior izquierda del frame. Por defecto, el centro.

## Lista de sprites que usa el juego

### `player` (uno por clase, ids: `fuego`, `agua`, `aire`, `tierra`, `luz`, `oscuridad`)
- Filas: `reposo`, `caminar`, `lanzar`, `dano`, `muerte`. Si no hay `anims`, se usa la tira entera.

### `enemies` (ids = los de `src/data/enemies.js`)
- Una fila en bucle.

### `bosses` (ids = los de `src/data/enemies.js`)
- Filas: `mover` y `ataque` (4 frames, se usa al disparar y al embestir).

### `powers` (ids = los de `src/data/powers.js`)
- Proyectiles, órbitas, zonas, trampas y golpes: una animación, apuntando a la derecha los que tienen dirección. El tamaño corresponde al `base` del poder; el juego lo escala con las mejoras.
- Auras y ondas: una figura que se repite en círculo. `forma` es `pie` (siempre derecha) o `radial` (apunta hacia afuera) y `paso` es la separación en píxeles.
- Haces y cadenas: un tramo repetible a lo largo (`tramo`).
- Con sufijo: `<id>_golpe` (impacto), `<id>_cae` (objeto que cae) y `<id>_punta` (extremos del haz).
- Habilidades de clase: `hab_estallido`, `hab_marea`, `hab_rafaga`, `hab_muralla`, `hab_destello`, `hab_sombra`.

### `shots` (ids = enemigo que dispara; `furia` es el anillo de los jefes)
- Apuntando a la derecha. `r` es el radio del proyectil dentro del dibujo.

### `projectiles` (ids = elementos)
- Respaldo por elemento para proyectiles que no tengan sprite en `powers`. Hoy está vacío.

### `orbs` (ids: `azul`, `morado`, `dorado`, `rojo`)
- Gema de experiencia, 1 a 4 frames (brillo), 16 x 16.

### `ui`
- `chest`: cofre cerrado, 32 x 32 (el color de rareza se dibuja alrededor).
- `coin`: moneda, 12 x 12, opcionalmente 4 a 6 frames girando.

### `tiles` (ids = mapas: `pradera`, `cripta`)
- **Un tile de suelo repetible** (seamless) de 64 x 64 o 128 x 128. Se usa como patrón de fondo y reemplaza el fondo procedural.

## Dónde conseguir arte gratis o barato

- **Packs CC0 / gratuitos**: itch.io (buscar "top down monsters", "pixel art enemies", "roguelike pack"), Kenney.nl, OpenGameArt.org.
- **Dibujar**: Aseprite (unos 20 USD, o gratis compilándolo), Piskel o LibreSprite (gratis).
- **Generar con IA**: PixelLab, Scenario o Stable Diffusion con un modelo de pixel art; después limpiar y recortar en Aseprite.

Cuando tengas archivos, ponelos en esta carpeta, registralos en `manifest.json` y recargá el juego.
