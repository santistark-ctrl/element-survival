// Aspectos: otros dibujos para el mismo poder. Se compran con el oro de las partidas y no cambian su fuerza.
// El primero de cada lista es el de siempre y es gratis. Las láminas de los demás se llaman `<poder>-<aspecto>`,
// con `_2` y `_3` desde los niveles 3 y 6 (ver assets/README.md). Lo que un aspecto no traiga queda como siempre.
// `color`: el de su luz y sus avisos en el piso, si no es el del elemento.
export const SKINS = {
  bola_fuego: [
    { id: 'llama', name: 'Llama viva', cost: 0, desc: 'Una bola de fuego con su cola de llamas. Crece en los niveles 3 y 6.' },
    { id: 'cadena', name: 'Cadena al rojo', cost: 3500, desc: 'Una bola de hierro con pinchos que arrastra su cadena. En el nivel 6 son dos, y los eslabones vuelan al estallar.' },
    { id: 'remolino', name: 'Remolino', cost: 6000, desc: 'Hojas de fuego que giran mientras vuelan: tres al empezar, cuatro en el nivel 3 y cinco en el 6.' },
    { id: 'dragones', name: 'Dragones', cost: 8000, desc: 'Una cabeza de dragón con la boca abierta. En el nivel 3 le crece el cuerpo y en el 6, las alas.' },
  ],
  anillo_fuego: [
    { id: 'muralla', name: 'Muralla', cost: 0, desc: 'Una pared de llamas altas que suben a tu alrededor.' },
    { id: 'solar', name: 'Corona solar', cost: 2000, desc: 'El borde de un sol: círculo limpio por dentro y llamas peinadas hacia afuera.' },
    { id: 'cadena', name: 'Cadena al rojo', cost: 3500, desc: 'Eslabones que giran sobre el fuego. En el nivel 3 le salen púas y en el 6, bolas con pinchos.' },
    { id: 'sello', name: 'Sello ígneo', cost: 3500, desc: 'Un círculo de invocación quemado en el piso, con runas que se encienden. Gana trazos en los niveles 3 y 6.' },
    { id: 'remolino', name: 'Remolino', cost: 6000, desc: 'Hojas de fuego que giran: tres al empezar, cuatro en el nivel 3 y cinco en el 6.' },
    { id: 'dragones', name: 'Dragones', cost: 8000, desc: 'Un dragón que se muerde la cola. En el nivel 3 son dos y en el 6, tres.' },
  ],
  meteoro: [
    { id: 'roca', name: 'Roca ardiente', cost: 0, desc: 'Una roca envuelta en llamas, cada vez más al rojo en los niveles 3 y 6.' },
    { id: 'cadena', name: 'Cadena al rojo', cost: 3500, desc: 'Una bola con pinchos que cae con su cadena. Desde el nivel 3 queda clavada en el cráter, con la cadena alrededor.' },
    { id: 'remolino', name: 'Remolino', cost: 6000, desc: 'Una rueda de hojas de fuego que cae girando y se abre en el piso. Desde el nivel 3 sigue dando vueltas en el cráter.' },
    { id: 'dragones', name: 'Dragones', cost: 8000, desc: 'Un dragón que se tira en picada y estalla en cabezas que muerden. En el nivel 6 cae con las alas abiertas.' },
  ],
  latigo_agua: [
    { id: 'chorro', name: 'Chorro', cost: 0, desc: 'Un chorro que azota en arco. En el nivel 3 son dos trenzados y en el 6, una serpiente de agua.' },
    { id: 'granola', name: 'Gran ola', cost: 3500, desc: 'Una ola de grabado japonés, con franjas azules y garras de espuma. En el nivel 3 son dos y en el 6, tres.' },
    { id: 'tiburones', name: 'Tiburones', cost: 6000, desc: 'Un tiburón que salta con la boca abierta. En el nivel 3 atacan dos y en el 6, tres.' },
    { id: 'kraken', name: 'Kraken', cost: 8000, desc: 'Un tentáculo con ventosas que azota. En el nivel 3 son dos y en el 6, tres con púas.' },
  ],
  ola: [
    { id: 'marea', name: 'Marea', cost: 0, desc: 'Un frente de agua con borde de espuma. Gana una segunda cresta en el nivel 3 y garras en el 6.' },
    { id: 'granola', name: 'Gran ola', cost: 3500, desc: 'Escamas de agua con garras de espuma, como en los grabados japoneses. En el nivel 6, donde termina se levantan ocho olas.' },
    { id: 'tiburones', name: 'Tiburones', cost: 6000, desc: 'Un cardumen que sale del agua mordiendo para todos lados. En el nivel 6, donde termina saltan ocho tiburones.' },
    { id: 'kraken', name: 'Kraken', cost: 8000, desc: 'Tentáculos que asoman de la ola. En el nivel 6 se le ven los ojos, y donde termina salen más tentáculos del piso.' },
  ],
  burbujas: [
    { id: 'pompas', name: 'Pompas', cost: 0, desc: 'Burbujas transparentes. En el nivel 3 llevan otras alrededor y en el 6, un pez adentro.' },
    { id: 'granola', name: 'Gran ola', cost: 3500, desc: 'Una ola encerrada en una burbuja, que revienta en garras de espuma. En el nivel 6 las lleva alrededor.' },
    { id: 'tiburones', name: 'Tiburones', cost: 6000, desc: 'Una cría de tiburón en su burbuja, que revienta de un mordisco. En el nivel 6 ya creció y no entra.' },
    { id: 'kraken', name: 'Kraken', cost: 8000, desc: 'Un pulpo en su burbuja, que revienta en tinta. En el nivel 6 se enoja y saca los tentáculos.' },
  ],
  cadena_rayos: [
    { id: 'chispa', name: 'Chispa', cost: 0, desc: 'Un rayo amarillo que salta de un enemigo al otro. En el nivel 3 le salen ramas y en el 6 se le enrosca otro azul.' },
    { id: 'neon', name: 'Neón', cost: 3500, color: '#2fe0f5', desc: 'Pistas de circuito que se encienden de un enemigo al otro. En el nivel 3 son dos cruzadas y en el 6 llevan chips.' },
    { id: 'martillos', name: 'Martillos', cost: 6000, color: '#63b8ff', desc: 'Un martillo de guerra que vuela de un enemigo al otro y deja el rayo atrás. En el nivel 6 es de oro y tiene alas.' },
    { id: 'ave', name: 'Ave del trueno', cost: 8000, desc: 'Un águila de tormenta que pasa de un enemigo al otro y los marca con las garras. En el nivel 3 abre las alas sobre el último.' },
  ],
  rayo_celeste: [
    { id: 'centella', name: 'Centella', cost: 0, desc: 'Un rayo de tormenta que deja una rueda de chispas en el piso. En el nivel 6 lo acompañan otros dos, azules.' },
    { id: 'neon', name: 'Neón', cost: 3500, color: '#2fe0f5', desc: 'Un haz de luz entre marcos que bajan, y una retícula que se enciende en el piso. En el nivel 6 lleva una línea rosa a cada lado.' },
    { id: 'martillos', name: 'Martillos', cost: 6000, color: '#63b8ff', desc: 'Un martillo enorme que baja con el rayo, golpea el piso y vuelve al cielo. En el nivel 6 es de oro y tiene alas.' },
    { id: 'ave', name: 'Ave del trueno', cost: 8000, desc: 'Un águila que se tira en picada con el rayo, clava las garras y abre las alas. Crece en los niveles 3 y 6.' },
  ],
  relampago_globular: [
    { id: 'plasma', name: 'Plasma', cost: 0, desc: 'Una bola de plasma con rayos que se le escapan. En el nivel 3 la rodea un anillo y en el 6, tres.' },
    { id: 'neon', name: 'Neón', cost: 3500, color: '#2fe0f5', desc: 'Un globo de alambre con un cubo girando adentro. En el nivel 3 gana una órbita y en el 6, un hipercubo.' },
    { id: 'martillos', name: 'Martillos', cost: 6000, color: '#63b8ff', desc: 'Dos martillos que giran alrededor de una tormenta. En el nivel 3 son tres y en el 6, cuatro de oro.' },
    { id: 'ave', name: 'Ave del trueno', cost: 8000, desc: 'Un águila que planea dentro de un aro de rayos y mira hacia donde va. En el nivel 6 la siguen dos crías.' },
  ],
  fragmento_hielo: [
    { id: 'cristal', name: 'Cristal', cost: 0, desc: 'Una punta de hielo tallada. En el nivel 3 la siguen copos de nieve y en el 6, dos cintas de escarcha.' },
    { id: 'aurora', name: 'Aurora', cost: 3500, color: '#5cf2c0', desc: 'Un copo que gira y deja atrás las luces del norte. Gana ramas y cristales en los niveles 3 y 6.' },
    { id: 'mamuts', name: 'Mamuts', cost: 6000, color: '#a9c4e8', desc: 'Un mamut que embiste. En el nivel 3 lleva hielo en el lomo y tira crías; en el 6, los colmillos son de hielo.' },
    { id: 'zorro', name: 'Nueve colas', cost: 8000, color: '#8fb4ff', desc: 'Un zorro blanco que se lanza sobre el enemigo. En el nivel 3 tiene tres colas y suelta llamas azules; en el 6, las nueve colas.' },
  ],
  nova_helada: [
    { id: 'tempanos', name: 'Témpanos', cost: 0, desc: 'Una corona de cristales que se abre a tu alrededor. Son más grandes en los niveles 3 y 6.' },
    { id: 'aurora', name: 'Aurora', cost: 3500, color: '#5cf2c0', desc: 'Un copo gigante que se dibuja en el piso, rodeado por las luces del norte. Gana ramas en los niveles 3 y 6.' },
    { id: 'mamuts', name: 'Mamuts', cost: 6000, color: '#a9c4e8', desc: 'Una estampida que sale para todos lados. En el nivel 3 quedan colmillos clavados en la nieve y en el 6, un mamut rompe a los congelados de un pisotón.' },
    { id: 'zorro', name: 'Nueve colas', cost: 8000, color: '#8fb4ff', desc: 'Colas gigantes que barren todo y se van en llamas azules: cinco al empezar, siete en el nivel 3 y nueve en el 6.' },
  ],
  carambanos: [
    { id: 'estacas', name: 'Estacas', cost: 0, desc: 'Un racimo de hielo que cae de punta y estalla en cristales. En el nivel 6 cae entre copos de nieve.' },
    { id: 'aurora', name: 'Aurora', cost: 3500, color: '#5cf2c0', desc: 'Una lanza de cristal que se clava y levanta una cortina de luces del norte. En el nivel 6 deja un copo grabado en el piso.' },
    { id: 'mamuts', name: 'Mamuts', cost: 6000, color: '#a9c4e8', desc: 'Un mamut que cae de panza, se congela y se rompe. En el nivel 6 deja su huella en el hielo.' },
    { id: 'zorro', name: 'Nueve colas', cost: 8000, color: '#8fb4ff', desc: 'Un zorro que se tira en picada y abre las colas en la nieve: una al empezar, tres en el nivel 3 y nueve en el 6.' },
  ],
  dagas_sombra: [
    { id: 'punales', name: 'Puñales', cost: 0, desc: 'Un puñal que deja humo negro. En el nivel 3 tiene la hoja retorcida y en el 6 son tres hojas que salen de una calavera.' },
    { id: 'naipes', name: 'Naipes', cost: 3500, color: '#ff5c78', desc: 'Una carta que vuela girando. En el nivel 3 son dos y en el 6, cuatro con un bufón. Otro aparece al lado tuyo y tira más.' },
    { id: 'munecos', name: 'Muñecos', cost: 6000, color: '#3cdc88', desc: 'Un alfiler que arrastra su hilo. En el nivel 3 lleva parado un muñeco de trapo, que en el 6 va montado en una tijera.' },
    { id: 'gato', name: 'Gato negro', cost: 8000, color: '#b45cff', desc: 'Dos ojos y una sonrisa que vuelan en una sombra. En el nivel 3 asoma la cabeza y en el 6, el gato entero salta sobre el enemigo.' },
  ],
  abismo: [
    { id: 'tentaculos', name: 'Tentáculos', cost: 0, desc: 'Tentáculos que salen del piso a tu alrededor. En el nivel 3 tienen ganchos y en el 6 son gusanos con la boca llena de dientes.' },
    { id: 'naipes', name: 'Naipes', cost: 3500, color: '#ff5c78', desc: 'Una ronda de cartas que gira en el piso. En el nivel 3 se suma una ruleta y saltan bufones con resorte; en el 6, otros bailan encima.' },
    { id: 'munecos', name: 'Muñecos', cost: 6000, color: '#3cdc88', desc: 'Muñecos de trapo que bailan en ronda. En el nivel 3 salen manos del piso y en el 6, el que está por morir termina hecho muñeco.' },
    { id: 'gato', name: 'Gato negro', cost: 8000, color: '#b45cff', desc: 'Sonrisas que asoman de la sombra. En el nivel 3 sacan la cabeza y tiran zarpazos; en el 6 son gatos sentados, y otro se come al que está por morir.' },
  ],
  maldicion: [
    { id: 'calaveras', name: 'Calaveras', cost: 0, desc: 'Una calavera que se levanta de un círculo en el piso. En el nivel 3 la rodean otras tres y en el 6 es un demonio con cuernos.' },
    { id: 'naipes', name: 'Naipes', cost: 3500, color: '#ff5c78', desc: 'Un as de picas que sale del piso dando vueltas. En el nivel 3 son tres cartas y en el 6, un bufón con toda la mano.' },
    { id: 'munecos', name: 'Muñecos', cost: 6000, color: '#3cdc88', desc: 'Un muñeco de trapo al que se le clavan alfileres. En el nivel 3 son más y en el 6 es una marioneta, con una tijera gigante que corta.' },
    { id: 'gato', name: 'Gato negro', cost: 8000, color: '#b45cff', desc: 'Dos ojos y una sonrisa que salen de la sombra. En el nivel 3 se ve la cabeza y en el 6, el gato entero con los pelos de punta.' },
  ],
  rayo_sagrado: [
    { id: 'celestial', name: 'Celestial', cost: 0, desc: 'Un haz de luz dorada. En el nivel 3 lo envuelven dos cintas y en el 6 va entre plumas y aureolas.' },
    { id: 'vitral', name: 'Vitral', cost: 3500, color: '#8fa4ff', desc: 'Un haz de vidrio de colores con un rosetón en la punta. En el nivel 3 suma arcos violetas y en el 6, ventanales que también caen del cielo.' },
    { id: 'faraon', name: 'Faraón', cost: 6000, color: '#ffc43c', desc: 'Un haz de oro con jeroglíficos que sale de una cruz egipcia. En el nivel 3 sale del ojo de Horus y lleva escarabajos; en el 6, de un halcón, y caen obeliscos.' },
    { id: 'ovnis', name: 'Ovnis', cost: 8000, color: '#5cffb0', desc: 'Un plato volador con su rayo abductor. En el nivel 3 se lleva una vaca y en el 6, desde la nave nodriza, también el tractor y el árbol.' },
  ],
  orbe_luz: [
    { id: 'serafin', name: 'Serafín', cost: 0, desc: 'Una estrella que persigue a los enemigos. En el nivel 3 es un sol con su anillo y en el 6, un ojo rodeado de alas.' },
    { id: 'vitral', name: 'Vitral', cost: 3500, color: '#8fa4ff', desc: 'Una mariposa de vidrio de colores. En el nivel 3 es un colibrí y en el 6, un pavo real con la cola abierta.' },
    { id: 'faraon', name: 'Faraón', cost: 6000, color: '#ffc43c', desc: 'Un escarabajo de oro que vuela. En el nivel 3 abre las alas y lleva el sol; en el 6 es una esfinge alada.' },
    { id: 'ovnis', name: 'Ovnis', cost: 8000, color: '#5cffb0', desc: 'Un plato volador. En el nivel 3 lo maneja un marciano, con vacas girando alrededor, y en el 6 es la nave nodriza.' },
  ],
  destello: [
    { id: 'estrellas', name: 'Estrellas', cost: 0, desc: 'Un estallido de estrellas. En el nivel 3 son estrellas fugaces y en el 6, espadas con alas.' },
    { id: 'vitral', name: 'Vitral', cost: 3500, color: '#8fa4ff', desc: 'Pétalos de vidrio que se abren como un rosetón. En el nivel 3 son más grandes y en el 6, ventanales de iglesia.' },
    { id: 'faraon', name: 'Faraón', cost: 6000, color: '#ffc43c', desc: 'Rayos de sol que terminan en manos. En el nivel 3 son cobras, que dejan vendados a los enemigos, y en el 6, guardias de Anubis.' },
    { id: 'ovnis', name: 'Ovnis', cost: 8000, color: '#5cffb0', desc: 'Una invasión de marcianos con pistolas láser. En el nivel 3 llegan en platos voladores y en el 6 cada uno se lleva una vaca.' },
  ],
  cuchillas_metal: [
    { id: 'sierras', name: 'Sierras', cost: 0, desc: 'Un disco de sierra que gira. En el nivel 3 tiene el filo azul y en el 6 es una estrella de cuatro hojas al rojo.' },
    { id: 'espadas', name: 'Espadas', cost: 3500, color: '#7fb2ff', desc: 'Una espada que vuela de punta. En el nivel 3 lleva runas y en el 6 es un mandoble con alas de oro.' },
    { id: 'ninja', name: 'Ninja', cost: 6000, color: '#ff4a5c', desc: 'Una estrella ninja. En el nivel 3 es doble y lleva cintas rojas; en el 6 es gigante, con cuatro hojas curvas, y deja humo.' },
    { id: 'robots', name: 'Robots', cost: 8000, color: '#ff8a3c', desc: 'Un dron con una sierra. En el nivel 3 lleva dos y en el 6, cuatro, con un ojo rojo en el medio.' },
  ],
  escudo_metal: [
    { id: 'placas', name: 'Placas', cost: 0, desc: 'Una placa de acero que da vueltas. En el nivel 3 le salen púas y en el 6 tiene cara de león.' },
    { id: 'espadas', name: 'Espadas', cost: 3500, color: '#7fb2ff', desc: 'Un escudo de caballero con su espada. En el nivel 3 tiene alas y dos espadas cruzadas; en el 6 es una armadura que camina sola.' },
    { id: 'ninja', name: 'Ninja', cost: 6000, color: '#ff4a5c', desc: 'Un ninja que corre a tu alrededor. En el nivel 3 lleva dos katanas y en el 6 es un samurái con máscara de demonio.' },
    { id: 'robots', name: 'Robots', cost: 8000, color: '#ff8a3c', desc: 'Un puño cohete. En el nivel 3 tiene pinchos y dos motores; en el 6 es un robot gigante que vuela con el puño adelante.' },
  ],
  clavos: [
    { id: 'cepos', name: 'Cepos', cost: 0, desc: 'Una trampa de púas. En el nivel 3 es un cepo con dos filas y en el 6, un erizo de acero con el centro encendido.' },
    { id: 'espadas', name: 'Espadas', cost: 3500, color: '#7fb2ff', desc: 'Una espada clavada: al pisarla brotan muchas más del piso. En el nivel 3 son tres y en el 6 es la espada en la piedra.' },
    { id: 'ninja', name: 'Ninja', cost: 6000, color: '#ff4a5c', desc: 'Una bomba de humo entre abrojos. En el nivel 6 es un daruma enojado y, cuando estalla, el humo toma la cara de un demonio.' },
    { id: 'robots', name: 'Robots', cost: 8000, color: '#ff8a3c', desc: 'Una mina con luz roja. En el nivel 3 es una araña robot y en el 6, un tanque araña que estalla en forma de hongo.' },
  ],
  proyeccion: [
    { id: 'fantasma', name: 'Fantasma', cost: 0, desc: 'Un fantasma que atraviesa a los enemigos. En el nivel 3 es un espectro con capucha y en el 6, un dragón de otro mundo.' },
    { id: 'cuervos', name: 'Cuervos', cost: 3500, color: '#5aa9ff', desc: 'Un cuervo que atraviesa a los enemigos. En el nivel 3 lleva una máscara de hueso y en el 6 es el rey de los cuervos, que se para en un enemigo y lo maneja.' },
    { id: 'muertos', name: 'Día de muertos', cost: 6000, color: '#ff9d2e', desc: 'Una calavera de azúcar con cola de flores. En el nivel 3 usa sombrero y bigote; en el 6 es un alebrije con alas, y un mariachi monta a los enemigos.' },
    { id: 'piratas', name: 'Piratas', cost: 8000, color: '#3ce89a', desc: 'Una calavera con un parche y un sable entre los dientes. En el nivel 3 es un capitán fantasma y en el 6, su barco a toda vela, que deja un cofre que explota.' },
  ],
  lamento: [
    { id: 'banshees', name: 'Banshees', cost: 0, desc: 'Fantasmas que gritan a tu alrededor. En el nivel 3 son banshees que lloran y en el 6, espectros gigantes.' },
    { id: 'cuervos', name: 'Cuervos', cost: 3500, color: '#5aa9ff', desc: 'Una bandada que vuela en ronda. En el nivel 3 los cuervos llevan calaveras y en el 6 son doctores de la peste, que mandan cuervos en picada.' },
    { id: 'muertos', name: 'Día de muertos', cost: 6000, color: '#ff9d2e', desc: 'Calaveras de azúcar con una vela. En el nivel 3 es la Llorona, con trompetas de mariachi, y en el 6, la Catrina, que suelta mariposas.' },
    { id: 'piratas', name: 'Piratas', cost: 8000, color: '#3ce89a', desc: 'Almas de marineros. En el nivel 3 son sirenas que cantan, con una ronda de cañonazos, y en el 6, el fantasma de Barbanegra.' },
  ],
  coro_de_almas: [
    { id: 'melodia', name: 'Melodía', cost: 0, desc: 'Un hilo con almas que cantan. En el nivel 3 son de dos colores y en el 6 es un pentagrama con almas en lugar de notas.' },
    { id: 'cuervos', name: 'Cuervos', cost: 3500, color: '#5aa9ff', desc: 'Un cuervo que va de enemigo en enemigo y deja un hilo de plumas. En el nivel 3 es doble y en el 6 es un manto lleno de ojos.' },
    { id: 'muertos', name: 'Día de muertos', cost: 6000, color: '#ff9d2e', desc: 'Un perro xolo que cuelga papel picado de enemigo en enemigo. En el nivel 3 suma flores y lamparitas, y en el 6, calaveras de azúcar.' },
    { id: 'piratas', name: 'Piratas', cost: 8000, color: '#3ce89a', desc: 'Una cadena de barco con un ancla en la punta. En el nivel 3 lleva una soga con monedas y en el 6 son dos, con calaveras y un cofre que muerde.' },
  ],
};

// Así se guarda lo comprado y así se llaman sus láminas.
export const skinKey = (power, id) => `${power}-${id}`;
export const skinSheets = (power, skin) => (skin === SKINS[power][0] ? power : skinKey(power, skin.id));

export const ownsSkin = (data, power, skin) => skin === SKINS[power][0] || !!data.skins[skinKey(power, skin.id)];

// El aspecto que lleva un poder; null si no tiene para elegir.
export function skinOn(data, power) {
  const list = SKINS[power];
  if (!list) return null;
  const s = list.find((x) => x.id === data.skinOn[power]);
  return s && ownsSkin(data, power, s) ? s : list[0];
}
