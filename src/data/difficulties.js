// Dificultades. Ganar en una abre la siguiente.
export const DIFFICULTIES = [
  { id: '0', name: 'Normal',    hp: 1,    dmg: 1,    speed: 1,    elites: 1,    mods: 0, gold: 1,    desc: 'La experiencia base.' },
  { id: '1', name: 'Difícil',   hp: 1.25, dmg: 1.15, speed: 1.03, elites: 0.9,  mods: 0, gold: 1.25, desc: 'Enemigos con +25% de vida y +15% de daño. +25% de oro.' },
  { id: '2', name: 'Experto',   hp: 1.55, dmg: 1.3,  speed: 1.06, elites: 0.8,  mods: 1, gold: 1.5,  desc: '+55% de vida, +30% de daño y élites con un modificador más. +50% de oro.' },
  { id: '3', name: 'Maestro',   hp: 1.9,  dmg: 1.5,  speed: 1.09, elites: 0.7,  mods: 1, gold: 1.8,  desc: '+90% de vida, +50% de daño, élites más seguido. +80% de oro.' },
  { id: '4', name: 'Pesadilla', hp: 2.3,  dmg: 1.75, speed: 1.12, elites: 0.6,  mods: 2, gold: 2.2,  desc: 'Todo al límite: +130% de vida, +75% de daño, élites con dos modificadores más. +120% de oro.' },
];
