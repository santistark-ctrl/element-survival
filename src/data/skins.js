// Aspectos: otros dibujos para el mismo poder. Se compran con el oro de las partidas y no cambian su fuerza.
// El primero de cada lista es el de siempre y es gratis. Las láminas de los demás se llaman `<poder>-<aspecto>`,
// con `_2` y `_3` desde los niveles 3 y 6 (ver assets/README.md). Lo que un aspecto no traiga queda como siempre.
export const SKINS = {
  anillo_fuego: [
    { id: 'muralla', name: 'Muralla', cost: 0, desc: 'Una pared de llamas altas que suben a tu alrededor.' },
    { id: 'solar', name: 'Corona solar', cost: 2000, desc: 'El borde de un sol: círculo limpio por dentro y llamas peinadas hacia afuera.' },
    { id: 'cadena', name: 'Cadena al rojo', cost: 3500, desc: 'Eslabones que giran sobre el fuego. En el nivel 3 le salen púas y en el 6, bolas con pinchos.' },
    { id: 'sello', name: 'Sello ígneo', cost: 3500, desc: 'Un círculo de invocación quemado en el piso, con runas que se encienden. Gana trazos en los niveles 3 y 6.' },
    { id: 'remolino', name: 'Remolino', cost: 6000, desc: 'Hojas de fuego que giran: tres al empezar, cuatro en el nivel 3 y cinco en el 6.' },
    { id: 'dragones', name: 'Dragones', cost: 8000, desc: 'Un dragón que se muerde la cola. En el nivel 3 son dos y en el 6, tres.' },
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
