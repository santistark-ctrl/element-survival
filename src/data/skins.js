// Aspectos: otros dibujos para el mismo poder. Se compran con el oro de las partidas y no cambian su fuerza.
// El primero de cada lista es el de siempre y es gratis. Las láminas de los demás se llaman `<poder>-<aspecto>`,
// con `_2` y `_3` desde los niveles 3 y 6 (ver assets/README.md). Lo que un aspecto no traiga queda como siempre.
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
