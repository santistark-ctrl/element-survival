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

## Características por nivel (muestra: bola de fuego, cadena de rayos y tornado)

Cada poder gana algo propio en el nivel 3 y en el 6. Para que no quede más fuerte que los demás, eso reemplaza parte de los números que daba subir de nivel:

| Poder | Nivel 3 | Nivel 6 | Qué se sacó |
|---|---|---|---|
| Bola de fuego | Explota al pegar: 50% del daño alrededor | Suelo en llamas por 2,5 s, hasta 4 a la vez | Una de las dos bolas extra (la que queda llega en el nivel 8) y la perforación |
| Cadena de rayos | Descarga del 15% en el último golpeado | El rayo se divide en dos | Dos saltos, y 6 de daño por nivel en vez de 6,5 |
| Tornado | Levanta y tira a 2 enemigos por segundo | Se parte en dos tornados chicos por 2 s | Los tornados extra llegan un nivel más tarde y duran medio segundo menos |

Puntaje (el mismo de arriba) de cada poder solo, antes → después:

| Poder | Nivel 3 | Nivel 5 | Nivel 6 | Nivel 7 | Nivel 8 | Evolución |
|---|---:|---:|---:|---:|---:|---:|
| Bola de fuego | 95 → 98 | 146 → 160 | 165 → 205 | 284 → 234 | 477 → 474 | 1660 → 1715 |
| Cadena de rayos | 146 → 158 | 215 → 252 | 311 → 304 | 337 → 345 | 440 → 437 | 1254 → 1245 |
| Tornado | 148 → 166 | 299 → 302 | 331 → 351 | 429 → 438 | 461 → 515 | 1358 → 1330 |

Son 3 repeticiones por caso: una diferencia de menos del 10% puede ser azar. Los jefes y los élites no se levantan por el aire.

En partidas enteras la dificultad quedó igual (Pradera, Normal, sin mejoras permanentes): el jugador bueno ganó 9 de 12 antes y 9 de 12 después, y el nuevo 1 de 6 en los dos casos.

```bash
node tools/simulador/poder.mjs bola_fuego,tornado niveles=3,6,8 semillas=3
```

Con `cambio=traits.0.dmg:0.3` se prueba otro número sin tocar los datos, y con `items=polvora:1` se mide con ítems.
