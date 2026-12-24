// Qué está abierto según los logros conseguidos.
import { ACHIEVEMENTS } from './data/achievements.js';

const REQ = { class: {}, map: {} };
for (const a of ACHIEVEMENTS) for (const kind in REQ) if (a.reward[kind]) REQ[kind][a.reward[kind]] = a;

// Logro que hace falta para abrir algo, o null si ya está abierto. kind: 'class' | 'map'
export function lockedBy(save, kind, id) {
  const a = REQ[kind][id];
  return !a || save.unlockAll || save.achievements[a.id] ? null : a;
}

// Mejoras fijas de los logros ya conseguidos.
export function applyRewards(save, stats) {
  for (const a of ACHIEVEMENTS) if (a.reward.apply && save.achievements[a.id]) a.reward.apply(stats);
}
