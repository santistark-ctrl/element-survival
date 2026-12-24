// Lugares únicos: uno cada tanto, siempre los dos mismos por mapa pero en otro sitio en cada partida.
// No bloquean el paso. Llegar a uno por primera vez en la partida da un premio.
import { ASSETS } from './assets.js';
import { CONFIG } from './config.js';
import { hash2 } from './gfx.js';
import { spawnOrb, spawnCoin, spawnHeart } from './pickups.js';

export const PLACES = {
  pradera: [{ id: 'arbol_gigante', name: 'Árbol Antiguo', color: '#9ccc65' }, { id: 'ruinas', name: 'Templo en Ruinas', color: '#4dd0e1' }],
  cripta: [{ id: 'mausoleo', name: 'Mausoleo Olvidado', color: '#ffab5a' }, { id: 'angel', name: 'Ángel que Llora', color: '#a880f4' }],
  volcan: [{ id: 'crater', name: 'Gran Cráter', color: '#ff7a1c', flat: true }, { id: 'dragon_muerto', name: 'Tumba del Dragón', color: '#ff8a4a' }],
  glaciar: [{ id: 'barco_helado', name: 'Barco Atrapado', color: '#8cd0e8' }, { id: 'trono_hielo', name: 'Trono de Hielo', color: '#80deea' }],
  abismo: [{ id: 'portal', name: 'Portal Roto', color: '#a880f4' }, { id: 'monolitos', name: 'Círculo de Monolitos', color: '#8a5ae0', flat: true }],
};
const C = CONFIG.places;

export function resetPlaces(game) {
  game.placeSeed = Math.floor(Math.random() * 1e6);
  game.placesFound = new Set();
}

// Lugar de una celda del mundo (o null). El de la celda inicial siempre existe, para ver uno pronto.
function placeAt(game, i, j) {
  const s = game.placeSeed, first = i === 0 && j === 0;
  if (!first && hash2(i, j, s) > C.chance) return null;
  const list = PLACES[game.map.def.id], pad = 300, size = C.cell - pad * 2;
  const x = first ? (hash2(i, j, s + 1) < 0.5 ? -1 : 1) * (700 + hash2(i, j, s + 2) * 300) : i * C.cell - C.cell / 2 + pad + hash2(i, j, s + 1) * size;
  const y = first ? (hash2(i, j, s + 3) - 0.5) * 900 : j * C.cell - C.cell / 2 + pad + hash2(i, j, s + 2) * size;
  return { ...list[Math.floor(hash2(i, j, s + 4) * 0.999 * list.length)], x, y, key: `${i},${j}` };
}

export function placesNear(game, x, y, range) {
  const out = [], f = (v) => Math.floor((v + C.cell / 2) / C.cell);
  for (let j = f(y - range); j <= f(y + range); j++) for (let i = f(x - range); i <= f(x + range); i++) {
    const p = placeAt(game, i, j);
    if (p && Math.hypot(p.x - x, p.y - y) < range) out.push(p);
  }
  return out;
}

export function updatePlaces(game) {
  const p = game.player;
  game.placesVisible = placesNear(game, p.x, p.y, Math.max(1100, game.cam.w));
  for (const l of game.placesVisible) {
    if (game.placesFound.has(l.key) || Math.hypot(l.x - p.x, l.y - 30 - p.y) > 170) continue;
    game.placesFound.add(l.key);
    game.ui.announce(l.name, l.color, 3, '🗺️');
    game.audio.play('mission');
    game.addRing(l.x, l.y - 20, 30, 260, l.color, 0.8);
    spawnOrb(game, l.x, l.y + 34, 'dorado');
    spawnHeart(game, l.x - 40, l.y + 30);
    for (let i = 0; i < C.coins; i++) spawnCoin(game, l.x + 24 + i * 14, l.y + 30 + (i % 2) * 12, 5);
  }
}

const near = (l, p, e) => !l.flat && p.y < l.y - 4 && p.y > l.y - e.ay && Math.abs(p.x - l.x) < e.fw * 0.42;

// over = false: debajo de todo. over = true: si el jugador pasó por detrás, se dibuja encima, translúcido.
export function drawPlaces(ctx, game, vis, over) {
  for (const l of game.placesVisible || []) {
    const e = ASSETS.get('places', l.id);
    if (!e || !vis(l.x, l.y - e.fh / 2, e.fh)) continue;
    if (over && !near(l, game.player, e)) continue;
    ctx.save(); ctx.translate(Math.round(l.x), Math.round(l.y));
    if (over) ctx.globalAlpha = 0.45;
    ASSETS.put(ctx, e, 0, { k: 1, glow: over ? 0 : 0.75 + Math.sin(game.time * 1.6 + l.x) * 0.2 });
    ctx.restore();
  }
}
