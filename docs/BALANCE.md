# Balance de Element Survival

Objetivo: que **ningún poder ni combinación sea una victoria asegurada**, y que todos los poderes de un mismo nivel (base, sinergia de 2, sinergia de 3, definitivo) sean opciones reales.

## Cómo se midió

Armé un simulador sin navegador (fuera del repo) que corre el código real del juego con un generador aleatorio fijo:

- **Banco de poder:** cada poder solo, a nivel máximo, sin bonus de clase, con el jugador invencible caminando en círculo durante 60 s, con las oleadas del minuto 8 y del minuto 20.
- **Banco de jefe:** el mismo poder contra un jefe inmortal con armadura 3 durante 30 s (mide daño a un solo objetivo).
- **Puntaje** = media geométrica de (DPS minuto 8, DPS minuto 20, DPS a jefe × 4). Así no gana un poder que solo sirve contra hordas o solo contra jefes.
- Los poderes con control (aturdir, ralentizar, empujar, atraer, robo de vida) tienen un objetivo un poco más bajo, porque su utilidad no aparece en el daño.

## Resultado general

| Grupo | Diferencia antes | Diferencia después |
|---|---:|---:|
| Poderes base | 27,7x | 1,8x |
| Sinergias de 2 elementos | 5,4x | 1,5x |
| Sinergias de 3 elementos | 5,6x | 1,4x |
| Definitivos | 4,3x | 1,6x |

"Diferencia" es el puntaje del más fuerte dividido por el del más débil del grupo. Antes, por ejemplo, Falla tectónica hacía más de 9.000 de DPS en el minuto 20 y Látigo de agua menos de 200.

## Cambios de reglas (topes contra combinaciones rotas)

| Mecánica | Antes | Después |
|---|---|---|
| Reducción de recarga | Se apilaba sin tope (Tomo del vacío + Esfera infinita + Corazón del avatar + Cristal eco llegaban a ~0,27 de la recarga) | Como mucho −60% sobre la recarga base del poder |
| Tomo del vacío | −8% de recarga por nivel | −6% por nivel |
| Niveles extra de ítems (Bastón, Lágrima) | Se sumaban sin tope (+4) | Tope de +3 entre todos |
| Armadura del jugador | Restaba plano: con 15+ de armadura casi todo hacía 1 de daño | Resta plano, pero siempre pasa al menos el 30% del golpe |
| Robo de vida | Sin tope: con daño en área el jugador era inmortal | Cura como mucho el 5% de la vida máxima por segundo |
| Aturdir | Se podía aturdir en cadena para siempre, incluso a jefes | Después de un aturdimiento el enemigo queda inmune un rato (0,6 s normales, 1,2 s élites, 3 s jefes) y los jefes reciben 25% de la duración |
| Jefes | Si no los alcanzabas se quedaban lejos para siempre | Si pasan 75 s se enfurecen (más velocidad, más daño, disparos en anillo); si quedan muy lejos reaparecen cerca |
| Avatar de la Ruina | 55 de daño por golpe | 42 |

## Ajuste de daño por poder

Cada poder se ajustó en 4 pasadas: si estaba por encima o por debajo del objetivo de su grupo, se escalaba el daño (y en los poderes con recarga, un 60% del ajuste va al daño y un 40% a la recarga, para no dejar golpes ridículamente bajos). Los poderes dentro de ±12% del objetivo no se tocaron.

### Poderes base (diferencia entre el más fuerte y el más débil: 27.7x → 1.8x)

| Poder | Antes (puntaje) | Después | DPS min 20 antes → después | DPS a jefe antes → después |
|---|---:|---:|---:|---:|
| charco_lava | 672 | 553 | 1215 → 1136 | 92 → 92 |
| orbe_luz | 567 | 541 | 540 → 527 | 167 → 159 |
| erupcion | 687 | 527 | 1460 → 1224 | 81 → 71 |
| burbujas | 509 | 506 | 425 → 425 | 184 → 193 |
| rocas_orbitales | 220 | 500 | 307 → 921 | 55 → 177 |
| clavos | 582 | 486 | 993 → 882 | 79 → 79 |
| nucleo | 338 | 482 | 522 → 882 | 71 → 142 |
| escudo_metal | 341 | 475 | 476 → 884 | 96 → 186 |
| cuchillas_viento | 368 | 474 | 474 → 703 | 70 → 96 |
| nube_toxica | 667 | 473 | 3643 → 2845 | 20 → 16 |
| pulso_energia | 298 | 470 | 441 → 727 | 36 → 63 |
| dagas_del_vacio | 294 | 468 | 342 → 597 | 77 → 130 |
| bola_fuego | 395 | 466 | 345 → 401 | 149 → 202 |
| dagas_sombra | 488 | 463 | 372 → 455 | 228 → 227 |
| esporas | 327 | 457 | 243 → 349 | 157 → 230 |
| cadena_rayos | 229 | 452 | 298 → 643 | 35 → 75 |
| cuchillas_metal | 151 | 451 | 396 → 577 | 20 → 147 |
| coro_de_almas | 236 | 450 | 324 → 659 | 33 → 68 |
| anillo_fuego | 373 | 448 | 775 → 1261 | 57 → 100 |
| relampago_globular | 614 | 435 | 1793 → 1191 | 37 → 38 |
| grieta | 733 | 434 | 1274 → 655 | 149 → 112 |
| meteoro | 1689 | 431 | 5749 → 1392 | 111 → 21 |
| rayo_sagrado | 619 | 428 | 1133 → 780 | 100 → 79 |
| latigo_agua | 61 | 427 | 223 → 811 | 4 → 117 |
| dardos | 267 | 424 | 203 → 316 | 141 → 249 |
| rayo_de_energia | 1211 | 423 | 2519 → 779 | 157 → 51 |
| maldicion | 1230 | 422 | 4137 → 1264 | 79 → 23 |
| enredadera | 89 | 421 | 301 → 892 | 7 → 94 |
| lamento | 518 | 418 | 1696 → 1492 | 39 → 39 |
| abismo | 520 | 414 | 2822 → 2330 | 26 → 26 |
| fragmento_hielo | 376 | 414 | 317 → 361 | 156 → 188 |
| espinas_venenosas | 88 | 405 | 452 → 1009 | 3 → 96 |
| destello | 351 | 404 | 1072 → 1304 | 13 → 21 |
| ola | 534 | 397 | 1654 → 1290 | 21 → 21 |
| rayo_celeste | 1123 | 392 | 2680 → 803 | 102 → 32 |
| raices | 367 | 383 | 545 → 648 | 52 → 69 |
| espinas_sangre | 258 | 382 | 308 → 521 | 60 → 96 |
| rio_de_lava | 854 | 380 | 1344 → 603 | 153 → 81 |
| terremoto | 548 | 376 | 1968 → 1494 | 16 → 13 |
| arenas_movedizas | 993 | 373 | 3763 → 1201 | 61 → 20 |
| dunas | 392 | 369 | 1171 → 1170 | 15 → 19 |
| tornado | 319 | 361 | 499 → 726 | 36 → 68 |
| rafaga | 302 | 358 | 853 → 1082 | 12 → 20 |
| proyeccion | 1115 | 353 | 2648 → 851 | 134 → 46 |
| agujero_negro | 892 | 347 | 3768 → 1567 | 45 → 12 |
| drenaje | 200 | 346 | 365 → 823 | 24 → 65 |
| nova_helada | 355 | 342 | 840 → 979 | 18 → 22 |
| carambanos | 1111 | 341 | 3579 → 918 | 81 → 20 |
| tormenta_arena | 611 | 340 | 1593 → 543 | 52 → 39 |
| estalagmita | 1172 | 332 | 3272 → 868 | 93 → 18 |
| sanguijuelas | 343 | 314 | 627 → 288 | 39 → 57 |

### Sinergias de 2 elementos (diferencia entre el más fuerte y el más débil: 5.4x → 1.5x)

| Poder | Antes (puntaje) | Después | DPS min 20 antes → después | DPS a jefe antes → después |
|---|---:|---:|---:|---:|
| magma | 180 | 682 | 292 → 1312 | 41 → 255 |
| nube_letal | 509 | 638 | 1550 → 2246 | 27 → 50 |
| tormenta_ignea | 338 | 598 | 941 → 2133 | 29 → 89 |
| ventisca | 448 | 553 | 1122 → 1143 | 24 → 71 |
| incendio_forestal | 706 | 545 | 3438 → 2563 | 26 → 26 |
| ascension | 815 | 536 | 2218 → 1178 | 68 → 60 |
| juicio | 794 | 535 | 1834 → 1178 | 77 → 61 |
| tormenta_magnetica | 192 | 519 | 325 → 1029 | 45 → 173 |
| electrocucion | 178 | 516 | 223 → 694 | 29 → 98 |
| singularidad | 962 | 497 | 5177 → 2650 | 38 → 21 |
| avalancha | 770 | 487 | 2931 → 1873 | 35 → 21 |
| choque_termico | 323 | 486 | 854 → 1673 | 15 → 31 |
| eclipse | 296 | 477 | 784 → 1482 | 10 → 26 |
| lodo | 644 | 475 | 2397 → 1562 | 30 → 30 |
| lanza_glacial | 366 | 456 | 501 → 664 | 64 → 96 |
| pacto_sangre | 235 | 455 | 427 → 1079 | 33 → 102 |

### Sinergias de 3 elementos (diferencia entre el más fuerte y el más débil: 5.6x → 1.4x)

| Poder | Antes (puntaje) | Después | DPS min 20 antes → después | DPS a jefe antes → después |
|---|---:|---:|---:|---:|
| jardin_venenoso | 1130 | 985 | 2627 → 2135 | 149 → 157 |
| apocalipsis | 1096 | 890 | 2272 → 2592 | 150 → 115 |
| ascension_total | 1866 | 889 | 5635 → 2771 | 233 → 93 |
| nucleo_planetario | 511 | 831 | 900 → 1763 | 101 → 252 |
| fin_de_los_tiempos | 1367 | 754 | 6059 → 2883 | 91 → 55 |
| pacto_helado | 331 | 716 | 756 → 2163 | 34 → 113 |

### Definitivos (diferencia entre el más fuerte y el más débil: 4.3x → 1.6x)

| Poder | Antes (puntaje) | Después | DPS min 20 antes → después | DPS a jefe antes → después |
|---|---:|---:|---:|---:|
| constelacion | 1640 | 1414 | 2068 → 2027 | 366 → 373 |
| tormenta_de_dagas | 1657 | 1318 | 2752 → 2304 | 316 → 290 |
| plaga | 1264 | 1231 | 1702 → 1847 | 269 → 322 |
| sol_naciente | 1768 | 1193 | 4709 → 3275 | 251 → 191 |
| huracan_de_cuchillas | 1382 | 1193 | 2738 → 2603 | 186 → 196 |
| luz_divina | 3029 | 1139 | 7586 → 2986 | 585 → 162 |
| maremoto | 787 | 1085 | 1939 → 2706 | 105 → 237 |
| tsunami | 1482 | 1084 | 7841 → 4742 | 49 → 53 |
| infierno | 975 | 1068 | 4482 → 3619 | 91 → 244 |
| tormenta_electrica | 882 | 1060 | 1458 → 2339 | 92 → 145 |
| bosque_viviente | 707 | 1034 | 1663 → 2976 | 96 → 182 |
| ciclon | 1400 | 1030 | 4812 → 2337 | 128 → 159 |
| cinturon_asteroides | 805 | 1015 | 1744 → 2453 | 176 → 317 |
| falla_tectonica | 2656 | 1010 | 7979 → 3157 | 300 → 84 |
| cero_absoluto | 2165 | 1007 | 3835 → 1519 | 456 → 207 |
| agujero_del_olvido | 1248 | 874 | 6001 → 3567 | 121 → 121 |


## Partidas completas con un bot

Un bot sencillo (esquiva, junta orbes y cofres, usa la habilidad) jugó 3 partidas por clase en la Pradera. El bot juega peor que una persona, así que lo que importa es la diferencia entre clases, no el tiempo exacto.

| Clase | Antes (tiempo de supervivencia) | Después |
|---|---|---|
| Agua | 31:40, 31:40, 31:40 (el bot llegaba siempre al final) | 10:49, 11:31, 10:27 |
| Fuego | 8:09, 8:12, 7:59 | 4:41, 10:19, 10:40 |
| Tierra | 8:14, 10:25, 7:39 | 10:46, 11:05, 8:19 |
| Luz | 9:13, 9:34, 10:49 | 11:15, 12:32, 11:12 |

Antes una clase ganaba sola y las otras morían antes; ahora todas quedan en el mismo rango.

## Jefe final

Antes la vida de los jefes crecía con la misma curva que la de los enemigos comunes, así que el Avatar de la Ruina llegaba al minuto 30 con unos 122.000 de vida. En 10 minutos de pelea, con el bot invencible, le sacaba entre un 13% y un 32%.

Ahora los jefes escalan en línea recta (×5,5 en el minuto 30, en vez de ×7,65) y durante la pelea final hay como mucho la mitad de enemigos en pantalla. Con el mismo bot invencible, el jefe final cayó en 4 de 6 partidas (Pradera con Agua, Volcán, Glaciar y Abismo) y en las otras dos quedó con 12% y 60% de vida.

## Mapas nuevos

| Mapa | Vida y daño de enemigos | Supervivencia del bot (Tierra / Fuego / Luz) |
|---|---|---|
| Pradera (referencia) | ×1 | 10:46 / 10:19 / 12:32 |
| Glaciar Eterno ★★ | ×1,05 vida, ×1,05 daño | 8:01 / 9:02 / 13:21 |
| Volcán de Ceniza ★★ | ×1,1 vida, ×1,05 daño | 7:30 / 7:51 / 10:08 |
| Abismo del Vacío ★★★ | ×1,3 vida, ×1,15 daño | 6:35 / 5:39 / 7:48 |

## Versión 0.5.0: enemigos de apoyo y ataques de jefes

Un bot que esquiva los ataques marcados en el suelo jugó seis combinaciones de mapa y clase en la 0.4.0 y en la 0.5.0, en dificultad Normal, sin mejoras y sin usar altares. Es una partida por combinación, así que sirve para detectar un salto grande, no una diferencia fina.

| Mapa y clase | 0.4.0 | 0.5.0 |
|---|---:|---:|
| Pradera, Fuego | 10:17 | 9:26 |
| Glaciar, Tierra | 12:37 | 10:37 |
| Pradera, Tierra | 10:05 | 9:08 |
| Cripta, Agua | 8:22 | más de 15:00 |
| Pradera, Luz | 10:20 | 9:34 |
| Volcán, Fuego | 10:06 | más de 10:02 |

Si el bot no esquiva los ataques de los jefes, muere antes: hasta 6 minutos y medio menos.

**Corrección:** ese bot jugaba bastante peor que una persona, así que "se muere cerca del minuto 10" no describía la dificultad real. La versión siguiente se midió con uno mejor.

## Versión 0.6.0: partidas completas

`tools/simulador/` corre el juego real sin navegador, con dos jugadores:

- **Bueno**: reacciona en 0,1 s, usa altares y elige las cartas con criterio.
- **Nuevo**: reacciona en 0,3 s, ve menos lejos, elige cartas al azar y no usa altares. Igual es más constante que una persona que juega por primera vez.

Son pocas partidas por caso (n), así que sirven para encontrar problemas, no para comparar diferencias chicas. Salvo donde se aclara, son en Normal y sin mejoras permanentes.

### Qué se encontró y qué se cambió

| Problema | Cambio |
|---|---|
| A los 22:30 de la Pradera entraban cientos de demonios juntos, con 3 balas cada uno. Casi todas las derrotas caían ahí | Demonio: vida 130 → 95, daño 24 → 19, disparo 12 → 9 |
| Llegaba a haber más de 200 balas en el aire, imposibles de esquivar | Con 90 en el aire, los enemigos comunes esperan. Élites y jefes no tienen tope |
| Aire no ganó ninguna de 3 partidas; Fuego, Tierra y Luz ganaron las 3 | Aire: daño de su rama +15% → +25% y 10 de vida más |
| En la partida de 15 minutos la dificultad iba al doble pero la experiencia no | Experiencia ×1,6 → ×2, élites ×1,6 → ×1,8 |
| Con el tope de balas el Abismo quedaba fácil | Daño de sus enemigos ×1,15 → ×1,2 |

### Resultado

| Caso | Jugador | Victorias antes | Victorias después | Tiempo mediano después |
|---|---|---:|---:|---:|
| Pradera, 30 min | bueno | 12 de 18 | 4 de 6 | 31:52 |
| Pradera, 30 min | nuevo | 0 de 6 | 3 de 6 | 32:01 |
| Abismo, 30 min | bueno | 0 de 3 | 3 de 6 | 31:19 |
| Abismo, 30 min | nuevo | 0 de 3 | 0 de 6 | 15:16 |
| Pradera, 15 min | bueno | 0 de 3 | 2 de 6 | 15:37 |
| Pradera, 15 min | nuevo | 0 de 3 | 0 de 6 | 12:21 |

Aire ganó 3 de 3 en una prueba aparte, hecha antes del tope de balas. La partida de 15 minutos sigue siendo más exigente que la de 30.

Dificultades altas en la Pradera, jugador bueno, con los números finales (3 partidas por caso):

| Dificultad | Mitad de las mejoras permanentes | Todas las mejoras |
|---|---:|---:|
| Experto | 3 de 3 | 3 de 3 |
| Pesadilla | 2 de 3 | 2 de 3 |

### Eventos, altares y misiones cada 2,5 minutos

Con altares cada 80 segundos y misiones cada 1,5 a 2 minutos, siempre había algo dando poder. Ahora hay un evento, un altar y una misión cada 2,5 minutos, con el primero de cada tipo corrido para que no caigan juntos. Los desafíos siguen cada 3,5 minutos. Los tiempos son los mismos en la partida de 15 minutos. Un evento o una misión se atrasa si hay un jefe vivo.

Las tablas de arriba son de antes de este cambio. Victorias después, 6 partidas por caso:

| Caso | Jugador | Antes | Después |
|---|---|---:|---:|
| Pradera, 30 min | bueno | 4 | 5 |
| Pradera, 30 min | nuevo | 3 | 1 |
| Abismo, 30 min | bueno | 3 | 2 |
| Pradera, 15 min | bueno | 2 | 3 |

Falta medir aparte cuánto ayudan los altares, y repetir Cripta, Volcán y Glaciar con los números finales.

```bash
node tools/simulador/medir.mjs salida.jsonl mapas=pradera clases=fuego,luz perfiles=bueno,nuevo semillas=2
```

## Características por nivel (0.7.0)

Cada poder gana algo propio en el nivel 3 y otra cosa en el nivel 6. Para que no quede más fuerte que antes, eso reemplaza parte del daño que daba subir de nivel. En bola de fuego, cadena de rayos, tornado y esporas también se sacó o se atrasó alguna copia extra.

El objetivo fue quedar entre igual y 25% arriba del puntaje de la 0.6.0. Los poderes que estaban muy por debajo del resto (dagas de sombra, núcleo, raíces, drenaje, anillo de fuego, rocas orbitales, estalagmita) subieron más.

| Poder | Nivel 3 | Nivel 6 | Daño por nivel | Puntaje en 3 | en 6 | en 8 |
|---|---|---|---:|---:|---:|---:|
| Bola de fuego | Estallido | Suelo en llamas | 4,6 | 95 → 98 | 165 → 205 | 477 → 474 |
| Anillo de fuego | Brasas al vuelo | Corona de fuego | 3,3 → 2,8 | 55 → 74 | 120 → 192 | 264 → 368 |
| Meteoro | Cráter en llamas | Lluvia de fragmentos | 3,4 → 3 | 106 → 96 | 181 → 209 | 274 → 325 |
| Cadena de rayos | Descarga final | Rayo doble | 6,5 → 6 | 146 → 158 | 311 → 304 | 440 → 437 |
| Rayo celeste | Rayo saltarín | Cae dos veces | 2,7 → 2,3 | 98 → 107 | 171 → 266 | 264 → 362 |
| Látigo de agua | Salpicón | Ida y vuelta | 7,5 → 4,5 | 89 → 103 | 232 → 237 | 357 → 423 |
| Ola | Resaca | Rompiente | 5,5 → 3 | 109 → 116 | 227 → 264 | 390 → 409 |
| Burbujas | Reventón | Atrapados | 3 → 2,3 | 113 → 131 | 253 → 293 | 482 → 518 |
| Fragmento de hielo | Esquirlas | Escarcha | 3,4 → 2,6 | 106 → 118 | 258 → 301 | 430 → 485 |
| Nova helada | Corona de hielo | Quebradizos | 6 → 3,3 | 97 → 119 | 220 → 278 | 384 → 466 |
| Drenaje | Latido | Festín | 3,6 → 3,2 | 54 → 75 | 104 → 146 | 224 → 300 |
| Espinas de sangre | Clavadas | Segunda andanada | 3,9 → 2,5 | 70 → 91 | 142 → 195 | 259 → 328 |
| Rocas orbitales | Pedrada | Anillo exterior | 9 → 4,5 | 74 → 110 | 135 → 212 | 168 → 248 |
| Estalagmita | Hilera | Pinchos cargados | 3,6 → 2,5 | 71 → 101 | 157 → 235 | 253 → 374 |
| Terremoto | Réplica | Grietas | 5,5 → 3 | 101 → 112 | 228 → 247 | 363 → 362 |
| Cuchillas de metal | Bumerán | Guardia de filos | 4,8 → 3,6 | 272 → 324 | 444 → 498 | 636 → 796 |
| Escudo de metal | Bloqueo | Embestida | 11 → 8 | 0 → 0 | 0 → 111 | 88 → 141 |
| Tormenta de arena | Arrastre | Se agranda | 1,8 → 0,9 | 150 → 184 | 347 → 429 | 458 → 515 |
| Arenas movedizas | Se hunden | Derrumbe | 1,1 → 0,55 | 137 → 195 | 372 → 475 | 518 → 631 |
| Charco de lava | Burbujas de lava | Géiser | 2,5 → 1,3 | 115 → 149 | 256 → 374 | 354 → 460 |
| Erupción | Bombas de lava | Volcán | 8 → 4 | 168 → 211 | 304 → 363 | 468 → 504 |
| Cuchillas de viento | Espiral | Remolinos | 3,7 → 2,8 | 63 → 68 | 188 → 226 | 314 → 396 |
| Tornado | Por los aires | Tornado doble | 2,6 | 148 → 166 | 331 → 351 | 461 → 515 |
| Ráfaga | Choque | Viento a favor | 3,8 → 4 | 85 → 117 | 202 → 235 | 337 → 429 |
| Proyección espiritual | Espanto | Posesión | 2,7 → 2,6 | 134 → 135 | 252 → 303 | 542 → 562 |
| Lamento | Grito | Almas en pena | 1,5 → 0,85 | 56 → 78 | 231 → 243 | 680 → 692 |
| Rayo sagrado | Refracción | Pilares de luz | 1,7 → 0,85 | 187 → 206 | 410 → 428 | 475 → 515 |
| Orbe de luz | Satélites | Se divide | 4 → 2,6 | 99 → 106 | 322 → 373 | 507 → 568 |
| Destello | Marca de luz | Lanzas de luz | 4,9 → 3,4 | 115 → 116 | 268 → 278 | 400 → 418 |
| Pulso de energía | Carga creciente | Red eléctrica | 4,2 → 2,3 | 161 → 154 | 303 → 355 | 465 → 507 |
| Núcleo | Arco eléctrico | Pulso | 9 → 8,1 | 52 → 53 | 185 → 271 | 250 → 378 |
| Dagas de sombra | Acechan | Doble de sombra | 3 → 1,5 | 34 → 127 | 63 → 228 | 111 → 380 |
| Abismo | Tentáculos | Devora | 1,5 → 1,3 | 66 → 90 | 223 → 256 | 324 → 349 |
| Maldición | Contagio | Guadaña | 1,9 → 1,6 | 78 → 92 | 149 → 206 | 264 → 404 |
| Agujero negro | Colapso | Púlsar | 1 → 0,5 | 170 → 162 | 277 → 339 | 332 → 387 |
| Grieta | Garras | Fisura | 2,4 → 1,2 | 216 → 185 | 440 → 481 | 471 → 550 |
| Enredadera | Brotes | Flor carnívora | 6,5 → 3,3 | 90 → 117 | 217 → 290 | 342 → 387 |
| Raíces | Se extienden | Siembra | 9,5 → 8,1 | 63 → 68 | 90 → 166 | 168 → 220 |
| Esporas | Nubecita | Brotan | 2,5 → 1,3 | 127 → 161 | 240 → 247 | 418 → 409 |
| Nube tóxica | A la deriva | Contagio | 1,4 | 292 → 326 | 615 → 644 | 699 → 743 |
| Dardos venenosos | Rebotan | Sobredosis | 2,7 → 1,2 | 141 → 155 | 261 → 323 | 418 → 449 |
| Relámpago globular | Chispazos | Sobrecarga | 2,4 → 1,7 | 167 → 153 | 308 → 315 | 385 → 401 |
| Carámbanos | Astillas | Piso congelado | 3,3 | 76 → 101 | 169 → 228 | 268 → 359 |
| Sanguijuelas | Se prenden | Cría | 2,1 → 1,8 | 135 → 154 | 197 → 244 | 261 → 314 |
| Clavos | Metralla | Se rearma | 10 → 9,5 | 134 → 159 | 241 → 280 | 317 → 412 |
| Dunas | Médanos | Gusano de arena | 5,5 → 3,3 | 136 → 142 | 275 → 288 | 505 → 543 |
| Río de lava | Salpicaduras | Cauce | 2,1 → 1,7 | 253 → 251 | 403 → 479 | 574 → 730 |
| Coro de almas | Alma suelta | Eco | 5,5 → 4,7 | 160 → 157 | 307 → 350 | 433 → 524 |
| Rayo de energía | Rebote | Contrahaz | 1,6 → 1,2 | 119 → 133 | 271 → 265 | 389 → 442 |
| Dagas del vacío | Portales | Implosión | 4 → 2 | 91 → 109 | 187 → 259 | 297 → 379 |
| Espinas venenosas | Púas al vuelo | Erizo | 6 → 5,4 | 113 → 123 | 236 → 272 | 351 → 373 |

El puntaje es el mismo de arriba, antes → después. Son 2 a 5 repeticiones por caso: una diferencia de menos del 15% puede ser azar. El escudo de metal puntúa bajo porque casi no toca a un jefe solo; contra oleadas está en el promedio.

Las evoluciones heredan las dos características, con menos daño de base:

| Evolución | Daño | Puntaje |
|---|---:|---:|
| Sol naciente | 59 → 46 | 1660 → 1715 |
| Infierno | 73 | 1626 → 1952 |
| Maremoto | 126 → 100 | 1956 → 2235 |
| Tsunami | 120 | 1722 → 1860 |
| Cinturón de asteroides | 97 → 82 | 1941 → 2287 |
| Falla tectónica | 50 → 42 | 864 → 904 |
| Huracán de cuchillas | 32 → 27 | 1004 → 1059 |
| Ciclón | 22 → 20 | 1358 → 1330 |
| Luz divina | 22 → 18 | 1579 → 1822 |
| Constelación | 40 → 36 | 1545 → 1698 |
| Tormenta de dagas | 42 → 21 | 1073 → 1421 |
| Agujero del olvido | 24 → 18 | 1292 → 1367 |
| Tormenta eléctrica | 81 → 70 | 1254 → 1245 |
| Cero absoluto | 42 → 32 | 1219 → 1297 |
| Bosque viviente | 116 → 99 | 1969 → 2151 |
| Plaga | 27 → 23 | 1309 → 1435 |

### Sinergias que mejoran

Una sinergia se activa como siempre, con sus poderes a nivel 3. Cuando todos llegan a nivel 6 (5 en las de tres elementos) mejora: gana algo propio y otro aspecto. La sinergia activa quedó igual que antes y la mejorada, entre un 11% y un 34% arriba (menos Jardín venenoso, que se explica abajo).

| Sinergia | Al mejorar | Antes | Activa | Mejorada |
|---|---|---:|---:|---:|
| Tormenta ígnea | Remolinos de fuego | 701 | 591 | 783 |
| Electrocución | Charcos electrificados | 522 | 497 | 584 |
| Avalancha | Bola de nieve | 347 | 411 | 439 |
| Eclipse | Sol negro | 443 | 435 | 552 |
| Magma | Reguero de lava | 367 | 353 | 448 |
| Ventisca | Granizada | 543 | 507 | 670 |
| Lanza glacial | Surco helado | 582 | 599 | 663 |
| Juicio | Sentencia | 481 | 447 | 610 |
| Incendio forestal | Árbol caído | 777 | 786 | 995 |
| Nube letal | Respira | 751 | 749 | 927 |
| Pacto de sangre | Murciélagos de sangre | 252 | 258 | 279 |
| Tormenta magnética | Cerca eléctrica | 394 | 389 | 462 |
| Lodo | Manos de lodo | 603 | 666 | 700 |
| Choque térmico | Vapor hirviente | 675 | 683 | 755 |
| Ascensión | Plumas de luz | 649 | 618 | 822 |
| Singularidad | Disco de acreción | 496 | 488 | 583 |
| Apocalipsis | Cataclismo | 726 | 720 | 900 |
| Pacto helado | Estatuas de sangre | 1203 | 1201 | 1363 |
| Núcleo planetario | Lunas | 1163 | 1190 | 1559 |
| Ascensión total | Anillos celestes | 1032 | 1097 | 1223 |
| Fin de los tiempos | Campanadas | 1118 | 1137 | 1367 |
| Jardín venenoso | Escupen veneno | 347 | 380 | 896 |

Es el puntaje de arriba, con 6 repeticiones por caso. Jardín venenoso sube tanto porque antes casi no tocaba a un jefe solo (3 de daño por segundo) y ahora le escupe (42); contra oleadas quedó igual.

Por qué 6 y 5: en 36 partidas simuladas de hasta 15 minutos, el jugador bueno armó 7 sinergias en 5 de 18 y el nuevo, 4 en 4 de 18. Las 11 eran de dos elementos y todas llegaron a mejorar: la mitad, antes del minuto 11:20 con el bueno y del 13 con el nuevo. De tres elementos no salió ninguna, así que piden un nivel menos. El bot no las busca; una persona que las arme a propósito las va a tener más seguido.

### Partidas enteras

Pradera, Normal, sin mejoras permanentes. Las mismas 36 partidas en las tres versiones, las seis clases con 3 semillas cada una (18 por jugador):

| Jugador | Ganó en la 0.6.0 | En la 0.7.0, antes de que mejoren las sinergias | En la 0.7.0 completa |
|---|---:|---:|---:|
| bueno | 14 | 18 | 18 |
| nuevo | 7 | 7 | 7 |

Las sinergias que mejoran no cambiaron ningún resultado: 19 de las 36 partidas tuvieron alguna y ganan y pierden las mismas que antes. Cada una hace en promedio el 9% del daño de la partida con el jugador bueno y el 17% con el nuevo, así que mejorarla suma poco al total.

Contra la 0.6.0, al jugador nuevo le va igual y al bueno, un poco mejor. Otras 18 partidas por jugador, con otras semillas y antes de que mejoraran las sinergias, dieron lo mismo: el bueno pasó de 10 a 12 y el nuevo, de 7 a 6. Los jefes tardan en caer casi lo mismo (entre 18% menos y 7% más con el bueno).

En los primeros 12 minutos, el jugador nuevo perdió 9 de 36 partidas en la 0.6.0 y 5 de 36 en la 0.7.0.

Falta repetir los otros mapas y las dificultades altas con estos números.

### Rendimiento

Con 350 enemigos y seis poderes al nivel 8 a la vez, la lógica tarda 0,6 ms por cuadro (antes 0,45) y dibujar cuesta entre 18% y 30% más, medido sin placa de video. En los dos escalones más livianos de la calidad automática no se repite la capa de brillo: ahí se hacen tantos dibujos por cuadro como en la 0.6.0 y dibujar tarda un 12% más.

Con 350 enemigos y seis sinergias mejoradas a la vez, dibujar cuesta entre lo mismo y un 20% más que con las seis sin mejorar.

Los dibujos nuevos de los 37 enemigos y los 9 jefes no lo cambiaron: en los cinco mapas con 350 enemigos, en tres con 900 y en cuatro peleas con jefe y 120 enemigos, dibujar cuesta lo mismo que antes, con un margen de 7%, medido sin placa de video. Al empezar, las imágenes ocupan 118 MB de memoria en vez de 233, y cada jefe suma entre 6 y 24 MB cuando le toca. La simulación da lo mismo partida por partida.

### Cómo medirlo

```bash
node tools/simulador/poder.mjs bola_fuego,tornado niveles=3,6,8 semillas=3
```

Con `cambio=traits.0.dmg:0.3` se prueba otro número sin tocar los datos, y con `items=polvora:1` se mide con ítems. Con `JUEGO=/ruta/a/otra/copia/` se mide otra versión.

Cada partida y cada medición corre en su propio proceso: la misma semilla da siempre lo mismo, y dos versiones se pueden comparar partida por partida. Hasta la 0.7.0 varias compartían proceso y arrancaban con restos de la anterior, así que las tablas de más arriba sirven como promedio, no de a pares.

## Precios de los aspectos

Los aspectos solo cambian el dibujo: con la misma semilla, la partida da exactamente lo mismo con cualquiera de ellos puesto.

Oro que deja una partida según hasta dónde llega (simulador, dificultad Normal, sin mejoras permanentes):

| Termina en el minuto | Oro |
|---|---|
| 10 | 1.000 |
| 15 | 2.300 a 2.500 |
| 20 | 4.100 a 5.700 |
| 25 | 7.600 a 9.600 |
| 30, ganada | 11.400 a 15.800 |

Por eso los precios van de 2.000 a 8.000: el más barato sale con una partida que llega al minuto 15 y el más caro, con una que pasa el 25. El mismo tema vale lo mismo en todos los poderes:

**Fuego**

| Aspecto | Precio | Bola de fuego | Anillo de fuego | Meteoro |
|---|---|---|---|---|
| El de siempre | gratis | Llama viva | Muralla | Roca ardiente |
| Corona solar | 2.000 | | sí | |
| Cadena al rojo | 3.500 | sí | sí | sí |
| Sello ígneo | 3.500 | | sí | |
| Remolino | 6.000 | sí | sí | sí |
| Dragones | 8.000 | sí | sí | sí |

**Agua**

| Aspecto | Precio | Látigo de agua | Ola | Burbujas |
|---|---|---|---|---|
| El de siempre | gratis | Chorro | Marea | Pompas |
| Gran ola | 3.500 | sí | sí | sí |
| Tiburones | 6.000 | sí | sí | sí |
| Kraken | 8.000 | sí | sí | sí |

**Rayo**

| Aspecto | Precio | Cadena de rayos | Rayo celeste | Relámpago globular |
|---|---|---|---|---|
| El de siempre | gratis | Chispa | Centella | Plasma |
| Neón | 3.500 | sí | sí | sí |
| Martillos | 6.000 | sí | sí | sí |
| Ave del trueno | 8.000 | sí | sí | sí |

**Hielo**

| Aspecto | Precio | Fragmento de hielo | Nova helada | Carámbanos |
|---|---|---|---|---|
| El de siempre | gratis | Cristal | Témpanos | Estacas |
| Aurora | 3.500 | sí | sí | sí |
| Mamuts | 6.000 | sí | sí | sí |
| Nueve colas | 8.000 | sí | sí | sí |

**Oscuridad**

| Aspecto | Precio | Dagas de sombra | Abismo | Maldición |
|---|---|---|---|---|
| El de siempre | gratis | Puñales | Tentáculos | Calaveras |
| Naipes | 3.500 | sí | sí | sí |
| Muñecos | 6.000 | sí | sí | sí |
| Gato negro | 8.000 | sí | sí | sí |

**Luz**

| Aspecto | Precio | Rayo sagrado | Orbe de luz | Destello |
|---|---|---|---|---|
| El de siempre | gratis | Celestial | Serafín | Estrellas |
| Vitral | 3.500 | sí | sí | sí |
| Faraón | 6.000 | sí | sí | sí |
| Ovnis | 8.000 | sí | sí | sí |

**Metal**

| Aspecto | Precio | Cuchillas de metal | Escudo de metal | Clavos |
|---|---|---|---|---|
| El de siempre | gratis | Sierras | Placas | Cepos |
| Espadas | 3.500 | sí | sí | sí |
| Ninja | 6.000 | sí | sí | sí |
| Robots | 8.000 | sí | sí | sí |

**Espíritu**

| Aspecto | Precio | Proyección espiritual | Lamento | Coro de almas |
|---|---|---|---|---|
| El de siempre | gratis | Fantasma | Banshees | Melodía |
| Cuervos | 3.500 | sí | sí | sí |
| Día de muertos | 6.000 | sí | sí | sí |
| Piratas | 8.000 | sí | sí | sí |

Los tres aspectos de un poder suman 17.500. El Anillo, que tiene dos más, 23.000. Todo Fuego cuesta 58.000, y Agua, Rayo, Hielo, Oscuridad, Luz, Metal y Espíritu, 52.500 cada uno: 425.500 en total. Todas las mejoras permanentes cuestan 45.166.
