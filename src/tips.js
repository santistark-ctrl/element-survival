// Avisos cortos para la primera partida: uno a la vez, cada uno se muestra una sola vez.
// Se guardan en save.data.tips. Se apagan solos cuando el jugador hace lo que dicen.
//   when(g): puede empezar    done(g, s): ya se cumplió    max: segundos como mucho en pantalla
// `s` guarda lo que hace falta para saber si se cumplió (se crea al mostrarse).
import { icon } from './icons.js';
import { keyName } from './keys.js';

const MIN_SHOW = 2.5;   // segundos que se ve como mínimo, para poder leerlo
const GAP = 1.5;        // descanso entre un aviso y el siguiente
const near = (g, list, r) => list.some((o) => Math.hypot(o.x - g.player.x, o.y - g.player.y) < r);

export const TIPS = [
  { id: 'mover', icon: '🎮', max: 20,
    key: (k) => `Movete con <kbd>${k('up')}</kbd><kbd>${k('left')}</kbd><kbd>${k('down')}</kbd><kbd>${k('right')}</kbd> o las flechas`,
    touch: () => 'Arrastrá el dedo por la pantalla para moverte',
    sub: 'Los ataques salen solos',
    when: (g) => g.time > 0.8, done: (g, s) => { if (g.player.moving) s.n = (s.n || 0) + g.tipDt; return s.n > 1.2; } },
  { id: 'gemas', icon: '⭐', max: 18, key: () => 'Juntá las gemas de colores para subir de nivel', touch: null,
    sub: 'Las sueltan los enemigos y también aparecen por el mapa',
    when: (g) => seen(g, 'mover') && g.player.level === 1 && g.orbs.length > 0, done: (g, s) => { s.n = s.n ?? g.orbsPicked; return g.player.level > 1 || g.orbsPicked >= s.n + 5; } },
  // ('cartas') cómo elegir se explica en la propia pantalla de subida de nivel (ui.showLevelUp)
  { id: 'zonas', icon: '👹', max: 7, key: () => 'Zona roja: salí antes de que explote', touch: null,
    when: (g) => g.hazards.some((h) => h.dmgPlayer > 0 && Math.hypot(h.x - g.player.x, h.y - g.player.y) < 480), done: (g) => !g.hazards.some((h) => h.dmgPlayer > 0) },
  { id: 'corazon', icon: '❤️', max: 12, key: () => 'Te queda poca vida: los corazones curan', touch: null,
    sub: 'Las flechas del borde marcan dónde están',
    when: (g) => g.player.hp < g.player.stats.maxHp * 0.5 && g.hearts.length > 0, done: (g) => g.player.hp > g.player.stats.maxHp * 0.6 || !g.hearts.length },
  { id: 'habilidad', icon: '✨', max: 14,
    key: (k, g) => `<kbd>${k('skill')}</kbd> usa tu habilidad: <b>${g.player.skill.name}</b>`,
    touch: (g) => `Tocá el botón de abajo a la derecha para usar tu habilidad: <b>${g.player.skill.name}</b>`,
    when: (g) => g.time > 18 && g.player.skill && g.player.skillCd <= 0 && near(g, g.enemies, 200), done: (g) => g.player.skillCd > 0 },
  { id: 'cofre', icon: '🎁', max: 16, key: () => 'Un enemigo de élite soltó un cofre: pasá por encima para abrirlo', touch: null,
    when: (g) => g.chests.length > 0, done: (g) => !g.chests.length },
  { id: 'altar', icon: '🎯', max: 30, key: () => 'Seguí la flecha del borde hasta el altar', touch: null,
    sub: 'Quedate 10 segundos en el círculo y ganás una bendición',
    when: (g) => g.altars.some((a) => a.kind === 'elemental'), done: (g) => g.altarsDone > 0 || !g.altars.some((a) => a.kind === 'elemental') },
];

export function resetTips(game) { game.tip = null; game.tipGap = 0; game.tipDt = 0; hide(); }

const seen = (g, id) => !!g.save.data.tips[id];
export const markTip = (g, id) => { if (!seen(g, id)) { g.save.data.tips[id] = 1; g.save.write(); } };
export const tipPending = (g, id) => g.settings.tips !== false && !seen(g, id);

export function updateTips(game, dt) {
  if (game.settings.tips === false) { if (game.tip) { game.tip = null; hide(); } return; }
  game.tipDt = dt;
  const cur = game.tip;
  if (cur) {
    cur.t += dt;
    const ok = cur.def.done(game, cur.s);
    if (ok && cur.t < MIN_SHOW) return;
    if (ok || cur.t > cur.def.max) { game.tip = null; game.tipGap = GAP; hide(); }
    return;
  }
  if ((game.tipGap -= dt) > 0) return;
  const def = TIPS.find((d) => !seen(game, d.id) && d.when(game));
  if (!def) return;
  game.tip = { def, t: 0, s: {} };
  markTip(game, def.id);
  show(game, def);
}

function show(game, def) {
  const el = document.getElementById('tip');
  const k = (a) => keyName(game.save.data.keys[a]);
  const text = game.input.isTouchDevice && def.touch ? def.touch(game) : def.key(k, game);
  el.innerHTML = `<span class="tip-icon">${icon(def.icon)}</span><div><p>${text}</p>${def.sub ? `<small>${def.sub}</small>` : ''}</div>`;
  el.classList.remove('hidden');
}
function hide() { document.getElementById('tip').classList.add('hidden'); }
