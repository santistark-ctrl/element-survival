// Duración de la partida. `clock` acelera todo lo que depende del reloj (dificultad, jefes, hordas,
// cambio de enemigos); `pace`, los élites; eventos, altares y misiones salen cada 2,5 minutos en los dos modos; `xp`, la experiencia.
export const MODES = {
  normal: { id: 'normal', name: '30 minutos', clock: 1, pace: 1, xp: 1, bonus: 1, desc: 'La partida completa: cuatro jefes y el jefe final. Al ganar podés seguir sin fin.' },
  rapida: { id: 'rapida', name: '15 minutos', clock: 2, pace: 1.8, xp: 2, bonus: 0.6, desc: 'Todo pasa al doble de velocidad y con el doble de experiencia. Un jefe cada 3 minutos.' },
};
export const MODE_LIST = Object.values(MODES);
