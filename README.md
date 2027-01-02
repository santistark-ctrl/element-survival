# Element Survival

Survival estilo *Magic Survival* / *Vampire Survivors*: sobrevivís a enjambres con ataques automáticos, subís de nivel, desbloqueás elementos y sus poderes, juntás ítems que modifican tus poderes, combinás elementos en sinergias y enfrentás un jefe cada 6 minutos. Está en español y en inglés.

Hecho con **HTML5 Canvas + JavaScript puro** (módulos ES). Sin frameworks ni dependencias. Personajes, enemigos, poderes, objetos y suelos son sprites de pixel art (carpeta `assets/`, dibujados con los scripts de `tools/arte/`); la forma de los mapas, las partículas, los efectos de sonido y la música se generan por código.

## Cómo correrlo

Necesitás **Node.js**. Los módulos ES no cargan abriendo el `index.html` directo, hace falta un servidor local:

- **Doble clic en `jugar.bat`** abre el navegador y levanta el servidor.
- O desde la terminal, dentro de esta carpeta:

```bash
npm start
```

y entrás a <http://localhost:8080>. Las tipografías (Cinzel y Nunito) se cargan de Google Fonts; sin internet se usa una fuente del sistema.

## Controles

| Tecla | Acción |
|---|---|
| WASD / flechas | moverse |
| Espacio | habilidad de la clase |
| 1 a 4 | elegir carta |
| R / B / X | cambiar cartas / desterrar / saltar |
| ESC o P | pausa / continuar |

Los ataques son automáticos. Las teclas se cambian en Opciones → Controles.

## Estructura

```
survival/
├── index.html          página, HUD y todas las pantallas (DOM)
├── styles.css          estilos (fuentes, animaciones de cartas, compendio)
├── server.js           servidor estático mínimo
├── jugar.bat           atajo para Windows
└── src/
    ├── altars.js      altares elementales, desafíos, pozo de los recuerdos y misiones
    ├── bossattacks.js  ataques propios de cada jefe, con aviso en el suelo
    ├── places.js       lugares únicos de cada mapa
    ├── chestopen.js    animación de apertura de cofres
    ├── unlocks.js      qué abre cada logro
    ├── keys.js         teclas configurables
    ├── i18n.js         idiomas (textos en src/lang/)
    ├── main.js         clase Game: bucle, estados, efectos, destellos, reroll/saltar
    ├── config.js       números globales de balance (tasa de enemigos, orbes, slots…)
    ├── player.js       jugador: clase, elementos desbloqueados, stats, XP, revivir
    ├── enemies.js      enemigos: rotación de pares cada 2,5 min, élites, hordas, jefes, disparos, embestidas, muerte animada
    ├── powers.js       comportamientos y visuales de poderes, banderas de ítems (rebote, división, explosión)
    ├── particles.js    sistema de partículas con presets por elemento
    ├── sprites.js      sprites de enemigos (16 formas) y brillos, cacheados en canvas
    ├── character.js    silueta del personaje con vestimenta por clase
    ├── render.js       dibujo por capas, iluminación (viñeta), fondo animado del menú
    ├── map.js          mapa infinito procedural (pasto, flores, charcos / lápidas, velas, huesos)
    ├── pickups.js      orbes de XP (gemas), monedas y cofres
    ├── levelup.js      cartas de subida de nivel (poder / elemento / ítem) y recompensas de cofres
    ├── synergies.js    cuándo se activa y cuándo mejora cada sinergia
    ├── ui.js           menú, clases, opciones, compendio, HUD, pausa, fin de partida
    ├── skinshop.js     pantalla de aspectos: vista animada, compra y elección
    ├── audio.js        efectos por elemento y música secuenciada (WebAudio)
    ├── input.js        teclado, gamepad y joystick táctil
    ├── touch.js        joystick virtual para pantallas táctiles
    ├── assets.js       cargador de sprites desde assets/ (con respaldo por código)
    ├── fxsprites.js    poderes con sprites: anillos, ondas, haces e impactos
    ├── traits.js       lo que gana cada poder en los niveles 3 y 6, y cada sinergia al mejorar
    ├── pieces.js       piezas que comparten: explosión, charco, esquirlas, onda, tramo
    ├── spatial.js      grilla espacial
    ├── save.js         progreso, ajustes y estadísticas en localStorage
    └── data/           TODO EL CONTENIDO ES DATA:
        ├── elements.js   7 controles base + 10 subcontroles
        ├── classes.js    6 clases iniciales con vestimenta
        ├── powers.js     51 poderes base, 22 de sinergia y 16 evoluciones (11 tipos de comportamiento)
        ├── items.js      ~50 ítems: stats del personaje y modificadores de poderes
        ├── rarities.js   7 rarezas y colores de orbes
        ├── synergies.js  22 sinergias entre elementos
        ├── skins.js      aspectos de los poderes y sus precios
        ├── enemies.js    enemigos, enemigos de apoyo y jefes
        ├── difficulties.js  5 dificultades
        ├── modes.js      partida de 30 o de 15 minutos
        └── maps.js       mapas: fondo, pares de enemigos por tramo, jefes, oscuridad
```

## Mecánicas

- **Clases**: cada una empieza con su elemento desbloqueado y un poder de ese elemento. Potencian su rama y cambian la vestimenta.
- **Elementos**: solo podés elegir poderes de elementos desbloqueados. Al subir de nivel aparecen cartas para desbloquear otro (máximo 4). Los subcontroles requieren el elemento padre.
- **Compendio**: desde el menú, la pausa o la pantalla de subida de nivel: lista todos los elementos (con estado), todas las magias y todas las sinergias con su progreso.
- **Poderes**: 11 tipos: proyectil, aura, órbita, impacto, cadena, onda, haz, errante, cuerpo a cuerpo, zona y trampa, cada uno con su animación y sonido por elemento. Estados: quemado, veneno, mojado, lento, aturdido, maldito.
- **Sinergias**: un poder nivel 3+ de cada elemento requerido desbloquea un poder evolucionado sin ocupar slot. Cuando todos llegan a nivel 6 (5 en las de tres elementos), la sinergia mejora: gana una característica propia y cambia de aspecto. La carta avisa las dos cosas y la pausa dice cuánto falta.
- **Experiencia**: matar da XP directa (poca por enemigo, son enjambres). Además hay gemas por el mapa: azul (chica), morada (mediana), dorada (grande) y roja (muy grande, solo jefes).
- **Subida de nivel**: 3 cartas entre poderes (nuevos o mejoras), desbloqueo de elemento y **aumentos de stats** (`src/data/boosts.js`), con **Reroll** y **Saltar**. Nunca salen ítems.
- **Ítems** (7 rarezas): de personaje y modificadores de poderes (por rama, por tipo, o que cambian su naturaleza). Solo se consiguen en cofres.
- **Cofres**: ofrecen 3 opciones (4 en legendario, mítico y divino) y elegís una. La rareza mínima sube con el cofre; los míticos y divinos además curan y dan oro.
- **Enemigos**: enjambres grandes (hasta 900 vivos); cada 2,5 minutos cambia el par activo con aviso. Disparan, embisten, tienen armadura o atraviesan. Horda cada 5 minutos, jefe cada 6.
- **Audio**: efectos sintetizados por elemento (golpe, lanzamiento, impacto) y música con intensidad que sube con los minutos y durante los jefes. Todo con volúmenes en Opciones.
- **Mejoras permanentes**: con el oro acumulado se compran 13 mejoras (vida, daño, velocidad, regeneración, armadura, área, recarga, suerte, XP, oro, imán, rerolls, revivir) con costo creciente. Están en `src/data/upgrades.js`.
- **Aspectos**: otros dibujos para el mismo poder, con una versión para cada nivel (1, 3 y 6). Se ven animados antes de comprarlos, se pagan con el oro de las partidas y se cambian cuando quieras desde el menú. No tocan el daño ni el alcance. El de siempre es gratis. Una evolución tiene su propio dibujo. Por ahora los tienen los poderes de Fuego, Agua, Rayo, Hielo, Oscuridad, Luz, Metal y Espíritu. Cada elemento tiene tres temas que se repiten en sus poderes, para armar el juego completo: Cadena al rojo, Remolino y Dragones en Fuego; Gran ola, Tiburones y Kraken en Agua; Neón, Martillos y Ave del trueno en Rayo; Aurora, Mamuts y Nueve colas en Hielo; Naipes, Muñecos y Gato negro en Oscuridad; Vitral, Faraón y Ovnis en Luz; Espadas, Ninja y Robots en Metal; Cuervos, Día de muertos y Piratas en Espíritu. El Anillo de fuego suma dos propios. Están en `src/data/skins.js`.
- **Críticos**: 5% base más la suerte; hacen el doble de daño y se muestran en amarillo con "!".
- **Calidad de vida**: flechas en el borde hacia cofres y jefe fuera de pantalla, aviso de vida baja (borde rojo y latido), pausa automática al perder el foco, animación de muerte con "¡Nuevo récord!" en el resumen, atajos 1/2/3/4 para cartas, R reroll, Enter reintentar.
- **Curación**: no hay regeneración base. Se cura con **corazones** (los sueltan a veces los enemigos, siempre los élites y los jefes, y aparece uno por el mapa cada 45 s; curan 15 más 8% de la vida máxima) o con los pocos ítems y mejoras que dan vida por segundo, que son muy bajos según rareza (Tomate 0,1 por nivel, Pluma de fénix 0,5). Números en `CONFIG.hearts`.
- **Habilidad activa** (Espacio, botón A del gamepad o botón táctil): una por clase con recarga: Estallido ígneo, Marea curativa, Ráfaga (dash), Muralla de piedra, Destello cegador y Paso sombrío. Definidas en `src/data/classes.js`, lógica en `Player.useSkill()`.
- **Final a los 30 minutos**: aparece el Avatar de la Ruina; si lo derrotás ganás la partida con una recompensa grande de oro. Los jefes normales entran en **fase 2** al 50% de vida: más rápidos, más daño, disparos en anillo, doble invocación.
- **Eventos de mapa** (`src/data/events.js`, lógica en `src/events.js`): cada 2,5 minutos: lluvia de meteoros, niebla, hora dorada, oleada de un solo enemigo, lluvia de gemas o frenesí. Se muestran con una insignia bajo el reloj.
- **Élites con modificadores**: veloz, blindado, explosivo (deja una zona que estalla), invocador y regenerador, con etiqueta y color propio. Dos modificadores a partir del minuto 12.
- **Evoluciones finales** (`src/data/evolutions.js`): poder al nivel máximo + un ítem concreto = versión definitiva que reemplaza al poder en su slot. 16 evoluciones; la carta del poder dice con qué ítem evoluciona y el compendio tiene su pestaña.
- **Sinergias de ítems** (`src/data/itemSynergies.js`): 14 pares de ítems con efecto extra (Prisma + Pólvora = Metralla, etc.). Pestaña "Ítems" del compendio.
- **Tercer poder de cada subcontrol** y **6 sinergias de tres elementos** (Apocalipsis, Pacto helado, Núcleo planetario, Ascensión total, Fin de los tiempos, Jardín venenoso).
- **Logros y estadísticas** (`src/data/achievements.js`): 30 logros que se anuncian en la partida y dan un premio (una clase, un mapa o una mejora fija), y una pantalla con estadísticas globales, mejor tiempo por clase, bajas por enemigo, jefes y sinergias/evoluciones descubiertas.

## Cómo agregar contenido

- **Textos**: todo se escribe en español. Por cada texto nuevo, sumá su línea en `src/lang/en.js` (los números van como `#`). Lo que falte se ve en español y queda anotado en `missing`, de `src/i18n.js`.
- **Poder**: entrada en `src/data/powers.js` con un `kind` existente. El estilo visual del proyectil sale del elemento (`VISUAL` en `powers.js`).
- **Característica de un poder** (lo que gana en los niveles 3 y 6): lista `traits` en `src/data/powers.js`, con `at` (nivel), `id`, `name`, `desc` y sus números. Lo que hace va en `src/traits.js` con la clave `'<poder>.<id>'` y una función por momento (`fire`, `fly`, `hit`, `kill`, `jump`, `tick`, `land`, `end`, `hurt`). Las piezas que se repiten (explosión, charco, esquirlas, onda, tramo) están en `src/pieces.js`. La carta y el compendio la muestran solos. La tienen los 51 poderes, las 22 sinergias (una sola, con `at: 2`: la que ganan al mejorar) y las evoluciones, que la heredan con `de: '<poder>'`.
- **Aspecto de un poder**: sumalo a la lista de ese poder en `src/data/skins.js` (el primero es el gratis) y dibujá sus láminas `<poder>-<aspecto>`, `<poder>-<aspecto>_2` y `<poder>-<aspecto>_3`, más las piezas que quieras cambiar (`<poder>-<aspecto>_golpe`, `_cae`, `_explota`...). Si no brilla con el color de su elemento, ponele `color`. Las que están hechas salen de `tools/arte/anillos.py` y de un archivo por elemento: `tools/arte/aspectos_fuego.py`, `aspectos_agua.py`, `aspectos_rayo.py`, `aspectos_hielo.py`, `aspectos_oscuridad.py`, `aspectos_luz.py`, `aspectos_metal.py` y `aspectos_espiritu.py`. La tienda ya sabe mostrar auras, proyectiles, golpes que caen, golpes en arco, ondas, cadenas, esferas que vagan, haces, órbitas y trampas (`SCENES`, en `src/skinshop.js`). Si el poder es de otro tipo, sumá ahí cómo se ve.
- **Elemento / subcontrol**: `src/data/elements.js` (+ preset de partículas en `particles.js` y sonidos en `audio.js` si querés algo distinto a la familia).
- **Clase**: `src/data/classes.js` (`look.feature`: flames | sash | staff | pads | halo | hood).
- **Ítem**: `src/data/items.js` con `apply` (stats) o `powerMod` (modifica poderes).
- **Sinergia**: `src/data/synergies.js` + su poder `evolved: true`. `minLevel` es el nivel que la activa y `upLevel` el que la mejora.
- **Enemigo**: `src/data/enemies.js` (`shape` existente o nuevo en `sprites.js`) y sumarlo al `roster` de un mapa. Su dibujo va en `tools/arte/enemigos*.py`; sin él se dibuja por código.
- **Mapa**: `src/data/maps.js` (colores, `decorStyle` (`grass`, `stone`, `lava`, `ice` o `void`), `darkness`, `hpMult`/`dmgMult` opcionales, `roster`, `bosses`).
- **Balance**: `src/config.js` y `Game.difficulty()` en `main.js`.

## Arte propio (carpeta `assets/`)

Las 6 clases, los enemigos, los jefes, los poderes, los disparos, las gemas, la moneda, el corazón, los cofres, los altares, los lugares únicos y el suelo de los mapas tienen sprites en `assets/`, registrados en `assets/manifest.json`. Si falta alguno, el juego lo dibuja por código.

Los **íconos** de la interfaz se dibujan en `tools/arte/iconos.py` y van todos en `assets/icons/iconos.png`. Los datos siguen usando emojis en `icon`: `src/icons.js` los traduce al dibujo, y si un emoji no tiene dibujo se ve el emoji.

Para retocar un sprite, editá su función en `tools/arte/` y regeneralo con `python3 tools/arte/generar.py <id>` (también acepta una categoría, como `decor`; sin nada genera todos; necesita `pillow`, `numpy` y `scipy`). La lista completa de lo que necesita, tamaños y formato está en `assets/README.md`. Los dibujos por nivel de los poderes, sus impactos y sus características se dibujan en `tools/arte/niveles*.py`, un archivo por grupo de elementos y otro para las sinergias. Los enemigos están en `enemigos*.py` y los jefes en `jefes*.py`: una función por enemigo, que recibe el movimiento (`mover`, `ataque`, `golpe`, `muerte`) y el momento.

## Campo de pruebas

`sh tools/prueba/armar.sh` arma `dist/prueba/`: el juego como está ahora más un botón "Campo de pruebas", para ver los enemigos y los jefes de cada mapa, los 51 poderes en cada nivel y con cada aspecto, su evolución y las 22 sinergias (activas y mejoradas) sin jugar una partida entera. Ese botón no está en el juego, y tampoco los dos que suma a la pantalla de Aspectos ("+10.000 de oro" y "Ver con enemigos"). Los dibujos por nivel van juntos en un `.json` por poder, porque el visor donde se sube admite hasta 512 archivos.

## Publicar (web, Steam, Play Store)

- **Web**: `sh tools/paquete-web.sh` arma `dist/element-survival-web.zip` para itch.io.
- **PC / Steam**: envoltorio Electron listo en `desktop/` (`npm install`, `npm run desktop`, `npm run build:win`). Gamepad (stick izquierdo, Start = pausa) y F11 pantalla completa.
- **Android / Play Store**: Capacitor; el juego ya tiene joystick táctil y botón de pausa en pantallas táctiles, y un "Modo píxel" en Opciones para rendir mejor en celulares.

La guía paso a paso con costos está en `docs/PUBLICAR.md`.

## Pulido visual (10/11/2026)

- **Selección de clase**: los personajes se ven nítidos y las 6 clases entran en una pantalla (antes una regla CSS general estiraba los lienzos).
- **Menú**: fondo con nebulosas, estrellas en dos capas, estrellas fugaces y orbes con estela (`drawMenuBackground` en `render.js`).
- **Partida**: luciérnagas en la pradera y polvo con brasas en la cripta (`drawAmbient`), fundido al empezar, anillo del color de la clase bajo el personaje, estelas en el dash y el paso sombrío, los enemigos "saltan" al recibir un golpe y los proyectiles dejan una chispa al impactar.
- **HUD**: la barra de vida deja una estela lila al perder vida y late cuando queda poca, la de experiencia destella al subir de nivel y el reloj marca cada minuto. El HUD ya no reescribe el DOM en cada cuadro.
- **Jefes**: barras de cine al aparecer. **Muerte**: la imagen se desatura.

La revisión del código, con los problemas encontrados, está en `docs/REVISION.md`.

## Versión 0.4.0 (18/12/2026)

- **Arreglos**: salen los 4 jefes de cada mapa (minutos 6, 12, 18 y 24), las hordas hacen lugar en vez de anunciarse vacías, Espacio ya no saltea la subida de nivel (ahora es X), puede haber más de un jefe a la vez con su barra, los jefes lejanos reaparecen cerca y se enfurecen a los 75 s, el dash rinde igual con joystick, los jefes grandes reciben bien los golpes en los bordes, la Hora dorada da más oro de verdad y la Pluma de fénix revive con toda la vida.
- **Balance**: todos los poderes se midieron con un simulador y se ajustaron; además hay topes a la recarga (−60%), a los niveles extra (+3), a la armadura (siempre pasa el 30%), al robo de vida (5% de la vida por segundo) y al aturdimiento en cadena. El jefe final ahora se puede vencer. Números antes y después en `docs/BALANCE.md`.
- **Mapas nuevos**: Volcán de Ceniza, Glaciar Eterno y Abismo del Vacío, cada uno con suelo, decoración y partículas propias, 8 enemigos nuevos, 3 jefes nuevos (Dragón Ígneo, Gigante de Escarcha, Heraldo del Vacío) y logros.
- **Sonido**: música propia para las peleas con jefe, reverb y compresor generados por código (no satura en las hordas) y un tope de sonidos simultáneos.
- **Menús y efectos**: pantalla "Cómo jugar", teclas dibujadas, barra del jefe que late en furia con un anillo de llamas alrededor del jefe, destellos en tonos ámbar y sin blanco puro en la interfaz.

## Versión 0.5.0 (24/12/2026)

- **Altares y misiones**: cargar un altar da una bendición para ese elemento o abre uno nuevo; el de la calavera es un desafío con cofre. Aparecen misiones cortas que dan oro. Desde la 0.6.0, eventos, altares y misiones salen cada 2,5 minutos cada uno (se cambia en `src/config.js`).
- **Enemigos de apoyo**: chamán (cura), guardián (protege), limo madre (se divide) y calabomba (explota). Los lobos y similares te rodean.
- **Jefes**: cada uno tiene 2 ataques propios (3 el final) con aviso en el suelo.
- **Partidas**: de 30 o 15 minutos, 5 dificultades y modo sin fin después de ganar.
- **Más control**: desterrar cartas, elegir el poder inicial y guardar un ítem en el pozo de los recuerdos para otra partida.
- **Desbloqueos**: en partidas nuevas, clases, mapas y mejoras fijas se abren con logros. Las guardadas de antes conservan todo abierto.
- **Pantalla**: opacidad de los poderes, enemigos y peligros más legibles, tamaño del texto, 10 lugares únicos para descubrir, apertura animada de cofres y pausa de impacto al vencer élites y jefes.
- **Opciones**: español e inglés, teclas configurables, vida, daño y velocidad de los enemigos, exportar e importar la partida.
- **Celular**: interfaz acomodada para pantallas chicas, verticales y apaisadas.

Todo el arte y el sonido son propios: no se agregó ningún archivo de terceros.

## Versión 0.6.0 (24/12/2026)

- **Balance**: medido con partidas simuladas completas. Los disparos de los enemigos comunes tienen un tope, los demonios pegan menos, la clase Aire es más fuerte y la partida de 15 minutos da el doble de experiencia. Detalle en `docs/BALANCE.md`.
- **Rendimiento**: con cientos de enemigos se dibuja entre 20% y 30% más rápido, sin cambiar la imagen. Si aun así no llega a 45 fps, la calidad baja sola en cuatro pasos.
- **Primera partida**: avisos cortos que aparecen una sola vez (moverte, gemas, cartas, habilidad, cofres, zonas rojas, corazones y altares). Se vuelven a ver desde Opciones.
- **Publicar**: `sh tools/paquete-web.sh` arma el zip para itch.io; los pasos, los textos y las imágenes están en `docs/PUBLICAR.md` y `docs/itch/`.

## Versión 0.7.0 (29/12/2026)

- **Características**: cada uno de los 51 poderes gana algo propio en el nivel 3 y otra cosa en el nivel 6. La carta avisa "NUEVO" y dice qué hace, y el compendio las muestra. Las evoluciones de esos poderes las conservan.
- **Sinergias**: las 22 mejoran cuando todos sus poderes llegan a nivel 6 (5 en las de tres elementos). Cada una gana algo propio y otro aspecto. La carta lo avisa, y la pausa y el compendio dicen cuánto falta.
- **Aspecto**: cada poder se ve distinto en los niveles 1, 3 y 6. Hay un impacto por elemento y el enemigo golpeado destella con el color del poder, no en blanco.
- **Enemigos y jefes**: los 37 enemigos y los 9 jefes tienen dibujos nuevos, cada uno con su manera de moverse, atacar, recibir un golpe y morir. Los jefes tienen además una pose mientras preparan un ataque, y lo que queda de ellos sigue unos segundos en el piso. La fuerza y los tiempos no cambiaron.
- **Rendimiento**: con más de mil cuadros nuevos, dibujar una horda cuesta lo mismo que antes y las imágenes ocupan la mitad de memoria al empezar. Cada jefe se carga un minuto antes de llegar.
- **Balance**: las características reemplazan parte del daño y de la cantidad que daba subir de nivel. Medido poder por poder; detalle en `docs/BALANCE.md`.

## Próxima versión

- **Aspectos**: pantalla nueva en el menú para ver, comprar y elegir otros dibujos de tus poderes con el oro juntado. Se elige primero el elemento y después el poder. Precios y oro por partida en `docs/BALANCE.md`.
- **Aspectos de Fuego**: Cadena al rojo, Remolino y Dragones para la Bola, el Anillo y el Meteoro; el Anillo suma Corona solar y Sello ígneo. Cada uno cambia todo lo que el poder muestra: la bola o el meteoro, el estallido, el fuego que queda en el piso y los pedazos que saltan.
- **Aspectos de Agua**: Gran ola, Tiburones y Kraken para el Látigo, la Ola y las Burbujas. También cambian el filo que despide el látigo, lo que sale del piso donde termina la ola, el reventón de la burbuja y cómo encierra a un enemigo.
- **Aspectos de Rayo**: Neón, Martillos y Ave del trueno para la Cadena, el Rayo celeste y el Relámpago globular. En la cadena, el martillo y el águila vuelan de un enemigo al otro; en el rayo celeste bajan con él. Cada tema tiene su color de luz. También cambian la descarga final, el salto y la segunda caída del rayo, los chispazos de la esfera y su estallido.
- **Aspectos de Hielo**: Aurora, Mamuts y Nueve colas (un zorro) para el Fragmento de hielo, la Nova helada y los Carámbanos. El zorro gana colas en los niveles 3 y 6, hasta llegar a nueve. La nova de los mamuts es una estampida que mira para donde corre. También cambian las esquirlas, el estallido de escarcha, los picos que quedan en el piso, cómo se rompe un congelado y el charco de hielo.
- **Aspectos de Oscuridad**: Naipes, Muñecos (de trapo, con alfileres) y Gato negro para las Dagas de sombra, el Abismo y la Maldición. En los niveles 1 y 3 del gato se ven la sonrisa y la cabeza; en el 6, el gato entero. El Abismo de los naipes es una ruleta con bufones. También cambian el doble de sombra, lo que sale del piso, cómo el abismo se traga a un enemigo, lo que une a los contagiados y el corte de la guadaña.
- **Aspectos de Luz**: Vitral, Faraón y Ovnis para el Rayo sagrado, el Orbe de luz y el Destello. El haz ahora sale de una figura: un anj, el ojo de Horus o un halcón en Faraón, y un plato volador con su rayo abductor en Ovnis, que en los niveles 3 y 6 se lleva una vaca, un tractor y un árbol. También cambian los dos rayos que se abren, los pilares que caen, lo que gira alrededor del orbe, en qué se divide, la marca del destello y sus lanzas.
- **Aspectos de Metal**: Espadas, Ninja y Robots para las Cuchillas, el Escudo y los Clavos. Lo que gira alrededor tuyo puede mirar hacia donde va: el ninja corre y el puño cohete vuela de frente. En el nivel 6, el Escudo es una armadura que camina sola, un samurái o un robot gigante. También cambian cómo devuelve los disparos, la embestida, el estallido de la trampa, los clavos que dispara y la trampa chica que deja.
- **Aspectos de Espíritu**: Cuervos, Día de muertos y Piratas para la Proyección, el Lamento y el Coro de almas. En el nivel 6, el Lamento es una ronda de doctores de la peste, de Catrinas o de Barbanegras. En el Coro, un cuervo, un perro xolo o un ancla van de un enemigo al otro y dejan la cadena armada. También cambian el susto, quién maneja al enemigo poseído y cómo revienta, la onda del grito, las almas que salen de la ronda y el alma del que muere.
- **Haces**: el brillo termina en la punta. Antes seguía de largo un poco más.
- **Anillo de fuego**: el dibujo de siempre pasa a ser la Muralla. La onda del nivel 6 y el Infierno se dibujaron de nuevo en el mismo estilo.

## Pendiente

- Probar en un celular real y en el envoltorio de escritorio.
- Música con archivos.
