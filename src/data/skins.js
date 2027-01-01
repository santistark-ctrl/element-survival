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
