# Arte del juego (carpeta `assets/`)

Personajes, enemigos, jefes, poderes, disparos, objetos y suelos usan los sprites de esta carpeta. Se puede reemplazar de a uno: **lo que falte en `manifest.json` se dibuja por código**.

Los sprites actuales salen de `tools/arte/`. `python3 tools/arte/generar.py <id>` regenera uno (o una categoría) y actualiza el manifest; sin id los regenera todos y pisa los PNG con el mismo nombre.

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
- `alto`: píxeles entre el punto de apoyo y la parte de arriba del cuerpo, si el frame tiene aire de más. Ahí va la barra de vida de los élites.
- `r`: radio en píxeles, dentro del dibujo, de lo que daña. El juego lo escala al radio real.
- `ancho`: en los tramos repetibles de una característica, el ancho en píxeles que corresponde al ancho real.
- `lum`: cuánta luz tira un proyectil (por defecto 0,55) o un pedazo suelto como el filo del látigo (por defecto 0,4). Los dibujos claros, o los que tienen algo adentro que se tiene que distinguir, llevan menos, porque si no se ven blancos.
- `solido: true`: lo que normalmente le suma luz al fondo (una cadena, un salto, su golpe o su descarga) se dibuja tal cual. Va en las figuras con colores propios, que sumadas quedarían blancas.
- `onda: true`: el golpe que cae del cielo ya trae su onda dibujada, así que el juego no le agrega el anillo y lo alumbra menos.
- `recto: true`: lo que cae del cielo baja derecho, no en diagonal.
- `halo`: cuánta luz de su color tira alrededor una esfera que vaga (de 0 a 1).
- `rumbo: true`: una esfera que vaga, o lo que gira alrededor tuyo, apunta hacia donde va.
- `derecho`: en una figura `radial`, la mitad izquierda va espejada para que no quede cabeza abajo; en un proyectil o en un `_origen`, no gira con el rumbo; en una cadena, lo que cuelga del tramo queda para abajo aunque vaya hacia la izquierda.
- `mira`: figura de perfil que corre (un mamut) o una cara. No gira con el rumbo: mira hacia el lado al que va y se inclina apenas. El número es cuánto se inclina como mucho, en radianes. Vale para proyectiles, para lo que gira alrededor tuyo, para las figuras de una onda y para `_origen`.
- `ronda: true`: en una ronda de figuras con `mira`, cada una mira hacia donde va la vuelta, no hacia afuera.
- `cols` y `cuadros`: lámina compacta. En vez de ir en una grilla, cada cuadro va recortado y pegado donde entra, así ocupa mucha menos memoria. `cuadros` tiene seis números por cuadro (`x`, `y`, ancho y alto del recorte en el PNG, y en qué lugar del frame va), fila por fila de a `cols`; con `glow`, después siguen los de la capa de brillo. Ancho 0 es un cuadro vacío. Lo arma solo `generar.py` para `player`, `enemies`, `bosses`, `powers` y `shots`. Un archivo tuyo puede ir en grilla: no pongas estos dos campos.
- `lazy`: esa lámina no se carga al empezar. En un poder es el id del que la usa (se carga cuando lo tenés); en un jefe, su propio id (se carga un minuto antes de que llegue). Lo pone solo `generar.py`.

## Lista de sprites que usa el juego

### `player` (uno por clase, ids: `fuego`, `agua`, `aire`, `tierra`, `luz`, `oscuridad`)
- Filas: `reposo`, `caminar`, `lanzar`, `dano`, `muerte`. Si no hay `anims`, se usa la tira entera.

### `enemies` (ids = los de `src/data/enemies.js`)
- Filas: `mover`, `ataque`, `golpe` y `muerte`. Las tres últimas van con `"loop": false`. Las tienen los 37.
- Con una sola fila en bucle también anda: el ataque, el golpe y la muerte se hacen por código.

### `bosses` (ids = los de `src/data/enemies.js`)
- Filas: `mover`, `carga` (en bucle, mientras prepara un ataque), `ataque` (al disparar y al embestir), `golpe` y `muerte`. El último cuadro de `muerte` es lo que queda en el piso tres segundos más.

### `powers` (ids = los de `src/data/powers.js`)
- Proyectiles, órbitas, zonas, trampas y golpes: una animación, apuntando a la derecha los que tienen dirección. El tamaño corresponde al `base` del poder; el juego lo escala con las mejoras.
- Auras y ondas: una figura que se repite en círculo. `forma` es `pie` (siempre derecha) o `radial` (apunta hacia afuera) y `paso` es la separación en píxeles.
- Anillo entero: con `forma` `aro` la lámina trae todo el círculo, dibujado para un radio `r`. `gira` son los radianes por segundo que rota y `base` es otra lámina que va debajo sin girar (las llamas, que siempre suben). `encima` son figuras `pie` que recorren el anillo (`cuantos`). En una onda, los cuadros van desde el radio `desde` (parte de `r`) hasta `r`.
- Haces y cadenas: un tramo repetible a lo largo (`tramo`).
- Con sufijo: `<id>_golpe` (impacto), `<id>_cae` (objeto que cae), `<id>_punta` (extremos del haz), `<id>_origen` (figura de la que sale el haz, a `lejos` píxeles del personaje; el haz empieza ahí y no lleva punta de ese lado) y `<id>_vuela` (figura que va en la punta de una cadena mientras salta de un enemigo al otro; el tramo queda como estela).
- Dibujos por nivel: `<id>_2` desde el nivel 3 y `<id>_3` desde el 6 (también `<id>_2_golpe`). Si falta uno se usa el anterior. En las sinergias, `<id>_2` es el de la mejorada.
- Aspectos que se compran (`src/data/skins.js`): `<id>-<aspecto>`, con `_2` y `_3` igual que arriba y `lazy` con ese mismo nombre, para que se carguen solo cuando se usan. También valen los sufijos y las características: `meteoro-dragones_2_cae`, `bola_fuego-cadena_explota`. Lo que un aspecto no traiga queda con el dibujo de siempre.
- Características: `<id>_<característica>`, como `bola_fuego_explota` o `tornado_parte`. Con `_golpe` va su impacto y con `_marca`, el aviso en el piso.
- Para todos: `imp_<elemento>` (impacto de un proyectil), `caida` (polvo cuando cae un enemigo que voló) y `estado_quemado` (llamas sobre un enemigo que se quema).
- Habilidades de clase: `hab_estallido`, `hab_marea`, `hab_rafaga`, `hab_muralla`, `hab_destello`, `hab_sombra`.

### `shots` (ids = enemigo que dispara; `furia` es el anillo de los jefes)
- Apuntando a la derecha. `r` es el radio del proyectil dentro del dibujo.

### `projectiles` (ids = elementos)
- Respaldo por elemento para proyectiles que no tengan sprite en `powers`. Hoy está vacío.

### `orbs` (ids: `azul`, `morado`, `dorado`, `rojo`)
- Gema de experiencia girando.

### `ui` (ids: `coin`, `heart`)
- Moneda y corazón.

### `chests` (ids = rarezas: `gris`, `verde`, `azul`, `morado`, `dorado`, `rojo`, `blanco`)
- Un cofre por rareza.

### `tiles` (ids = los de `src/data/maps.js`)
- Con `mats: n`: n texturas repetibles cuadradas, una debajo de la otra. El juego las mezcla con ruido (`BLEND` en `src/map.js`). El lado tiene que ser potencia de 2.
- Sin `mats`: un solo tile repetible que cubre todo el suelo.

### `icons` (una sola lámina, `iconos`)

Casillas de 24x24, quietas. `ids` dice qué ícono va en cada casilla, de izquierda a derecha y de arriba a abajo. Los ítems usan `i_` más su id (`i_tomate`); el resto se busca por emoji en `src/icons.js`. Si falta la lámina se ven los emojis.

### `decor` (pasto, rocas, charcos, lápidas, runas...)
- Cada frame es una **variante**, no una animación, salvo `llama_vela`, `burbuja_lava` y `ojo_vacio`. La capa de brillo es la parte que late.
- Dónde aparece cada una y con qué frecuencia: `SCATTER` y `POOLS` en `src/map.js`.

## Dónde conseguir arte gratis o barato

- **Packs CC0 / gratuitos**: itch.io (buscar "top down monsters", "pixel art enemies", "roguelike pack"), Kenney.nl, OpenGameArt.org.
- **Dibujar**: Aseprite (unos 20 USD, o gratis compilándolo), Piskel o LibreSprite (gratis).
- **Generar con IA**: PixelLab, Scenario o Stable Diffusion con un modelo de pixel art; después limpiar y recortar en Aseprite.

Cuando tengas archivos, ponelos en esta carpeta, registralos en `manifest.json` y recargá el juego.
