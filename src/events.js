// Eventos de mapa y peligros (meteoros, explosiones de élites).
import { EVENTS, EVENT_LIST } from './data/events.js';
import { ENEMY_TYPES } from './data/enemies.js';
import { POWERS } from './data/powers.js';
import { CONFIG } from './config.js';
import { currentPair, damageEnemy } from './enemies.js';
import { spawnOrb } from './pickups.js';
import { ASSETS } from './assets.js';
import { powerSprite, oneShot } from './fxsprites.js';
import { rand, choice, dist2, weightedChoice } from './utils.js';

// Todo lo que puede lastimar al jugador se marca con este mismo rojo.
export const DANGER = '#ff3348';

export function updateEvents(game, dt) {
  const ev = game.event;
  if (ev) {
    ev.t += dt;
    tickEvent(game, ev, dt);
    if (ev.t >= ev.dur) {
      game.event = null;
      game.lastEventId = ev.id;
    }
    return;
  }
  if (game.time < game.nextEventAt || game.boss || game.finalBoss) return;
  const toBoss = (CONFIG.boss.intervalSec - (game.prog % CONFIG.boss.intervalSec)) / game.mode.clock;
  if (toBoss < 45 || (game.prog > 1740 && !game.endless)) return;
  startEvent(game, choice(EVENT_LIST.filter((e) => e.id !== game.lastEventId)).id);
}

export function startEvent(game, id) {
  const def = EVENTS[id];
  const ev = { id, def, t: 0, dur: def.dur, data: {} };
  if (id === 'oleada') {
    const pair = currentPair(game);
    ev.data.type = choice(pair);
    ev.data.name = ENEMY_TYPES[ev.data.type].name;
  }
  if (id === 'meteoros') ev.data.timer = 0.8;
  if (id === 'lluvia_gemas') ev.data.timer = 0;
  game.event = ev;
  game.nextEventAt = game.time + CONFIG.events.everySec; // de comienzo a comienzo
  const label = id === 'oleada' ? `Oleada de ${ev.data.name}` : def.name;
  game.ui.announce(label, def.color, 3, def.icon);
  game.audio.play('event');
  game.flash(def.color, 0.3);
}

function tickEvent(game, ev, dt) {
  const p = game.player, cam = game.cam;
  if (ev.id === 'meteoros') {
    ev.data.timer -= dt;
    if (ev.data.timer <= 0) {
      ev.data.timer = 0.45;
      const m = game.prog / 60;
      game.hazards.push({
        x: p.x + rand(-cam.w * 0.45, cam.w * 0.45), y: p.y + rand(-cam.h * 0.45, cam.h * 0.45),
        t: 0, delay: 1.1, r: 78, dmgEnemy: 45 * (1 + m * 0.35), dmgPlayer: 14, color: '#ff6b35', element: 'fuego', source: 'meteoros', kind: 'meteor',
      });
    }
  } else if (ev.id === 'lluvia_gemas') {
    ev.data.timer -= dt;
    if (ev.data.timer <= 0 && game.orbs.length < CONFIG.orbs.maxAlive * 3) {
      ev.data.timer = 0.2;
      const type = weightedChoice(['azul', 'morado', 'dorado'], (k) => ({ azul: 60, morado: 30, dorado: 10 })[k]);
      const a = rand(0, Math.PI * 2), r = rand(120, Math.max(cam.w, cam.h) * 0.5);
      spawnOrb(game, p.x + Math.cos(a) * r, p.y + Math.sin(a) * r, type);
    }
  }
}

// Multiplicadores que otros sistemas consultan.
export function eventMods(game) {
  const id = game.event ? game.event.id : null;
  return {
    goldMult: id === 'hora_dorada' ? 2 : 1,
    coinChance: id === 'hora_dorada' ? 0.25 : 0.05,
    enemySpeed: id === 'frenesi' ? 1.4 : 1,
    xpMult: id === 'frenesi' ? 1.5 : 1,
    spawnRate: id === 'oleada' ? 2.2 : 1,
    forcedType: id === 'oleada' ? game.event.data.type : null,
    fog: id === 'niebla',
  };
}

// ─── Peligros con aviso en el suelo ───
// shape: circle (r) | line (ang, r = largo, w = ancho) | cone (ang, half, r) | ring (r0 a r)
// Opcionales: stay (segundos que queda quemando), follow (aparece donde esté el jugador),
// track (cuánto gira hacia el jugador mientras avisa), quiet (solo aviso, no explota).
function shapePath(ctx, h, k = 1) {
  ctx.beginPath();
  if (h.shape === 'line') { const c = Math.cos(h.ang), s = Math.sin(h.ang), w = (h.w / 2) * k, l = h.r; ctx.moveTo(-s * w, c * w); ctx.lineTo(c * l - s * w, s * l + c * w); ctx.lineTo(c * l + s * w, s * l - c * w); ctx.lineTo(s * w, -c * w); ctx.closePath(); }
  else if (h.shape === 'cone') { ctx.moveTo(0, 0); ctx.arc(0, 0, h.r * k, h.ang - h.half, h.ang + h.half); ctx.closePath(); }
  else if (h.shape === 'ring') { ctx.arc(0, 0, h.r0 + (h.r - h.r0) * k, 0, Math.PI * 2); ctx.moveTo(h.r0, 0); ctx.arc(0, 0, h.r0, 0, Math.PI * 2, true); }
  else ctx.arc(0, 0, h.r * k, 0, Math.PI * 2);
}
export function hazardHits(h, x, y, size) {
  const dx = x - h.x, dy = y - h.y;
  if (h.shape === 'line') { const c = Math.cos(h.ang), s = Math.sin(h.ang), u = dx * c + dy * s, v = -dx * s + dy * c; return u > -size && u < h.r + size && Math.abs(v) < h.w / 2 + size * 0.6; }
  const d = Math.hypot(dx, dy);
  if (h.shape === 'cone') { let a = Math.atan2(dy, dx) - h.ang; a = Math.atan2(Math.sin(a), Math.cos(a)); return d < h.r + size * 0.6 && (Math.abs(a) < h.half || d < size); }
  if (h.shape === 'ring') return d > h.r0 && d < h.r + size * 0.6;
  return d <= h.r + size;
}

export function updateHazards(game, dt) {
  const p = game.player;
  for (const h of game.hazards) {
    if (h.owner && h.owner.dead && !(h.kind === 'fuse' && h.owner.fuseT <= 0)) { h.dead = true; continue; } // al morir el jefe se apagan sus ataques
    const was = h.t;
    h.t += dt;
    if (h.t < 0) continue;
    if (was <= 0 && h.follow) { h.x = p.x; h.y = p.y; }
    if (h.track && h.t < h.delay * h.track) { let a = Math.atan2(p.y - h.y, p.x - h.x) - h.ang; a = Math.atan2(Math.sin(a), Math.cos(a)); h.ang += Math.max(-0.9 * dt, Math.min(0.9 * dt, a)); }
    if (h.t < h.delay) continue;
    if (h.burning) {
      h.tick -= dt;
      if (h.tick <= 0) { h.tick = 0.5; if (hazardHits(h, p.x, p.y, 0)) p.takeDamage(h.dmgPlayer * 0.35); game.particles.emitElement(h.x + rand(-h.r, h.r) * 0.6, h.y + rand(-h.r, h.r) * 0.6, h.element, 3, { speed: 50 }); }
      if (h.t >= h.delay + h.stay) h.dead = true;
      continue;
    }
    if (h.quiet) { h.dead = true; continue; }
    if (h.dmgEnemy > 0) {
      game.grid.query(h.x, h.y, h.r, (e) => {
        const r = h.r + e.size;
        if (dist2(h.x, h.y, e.x, e.y) <= r * r) damageEnemy(game, e, h.dmgEnemy, h.element, h.source);
      });
    }
    if (h.dmgPlayer > 0 && hazardHits(h, p.x, p.y, p.size)) p.takeDamage(h.dmgPlayer);
    if (h.kind === 'boss') burst(game, h);
    else {
      game.addRing(h.x, h.y, h.r * 0.3, h.r * 1.3, h.color, 0.35);
      if (h.element === 'fuego') oneShot(game, 'meteoro_golpe', h.x, h.y, { k: h.r / POWERS.meteoro.base.radius });
      game.particles.emitElement(h.x, h.y, h.element, 16, { speed: 200, jitter: h.r * 0.3 });
    }
    game.shakeScreen(3);
    game.audio.impact(h.element);
    if (h.stay) { h.burning = true; h.tick = 0.5; } else h.dead = true;
  }
  game.hazards = game.hazards.filter((h) => !h.dead);
}

// Estallido de un ataque de jefe: la forma entera se enciende y tira partículas de su elemento.
function burst(game, h) {
  const o = { shape: h.shape, x: h.x, y: h.y, r: h.r, r0: h.r0, w: h.w, ang: h.ang, half: h.half }, color = h.color;
  game.addEffect({ dur: 0.32, additive: true, danger: true, draw(ctx, k) {
    ctx.save(); ctx.translate(o.x, o.y);
    ctx.globalAlpha = (1 - k) * 0.75; ctx.fillStyle = color; shapePath(ctx, o); ctx.fill('evenodd');
    ctx.globalAlpha = (1 - k) * 0.6; ctx.fillStyle = '#ffe2c8'; if (o.shape === 'line' || o.shape === 'circle') { shapePath(ctx, o, 0.5 * (1 - k)); ctx.fill(); }
    ctx.restore();
  } });
  const n = 14;
  for (let i = 0; i < n; i++) {
    let x = h.x, y = h.y;
    if (h.shape === 'line') { const u = rand(0, h.r), v = rand(-h.w / 2, h.w / 2); x += Math.cos(h.ang) * u - Math.sin(h.ang) * v; y += Math.sin(h.ang) * u + Math.cos(h.ang) * v; }
    else { const a = h.shape === 'cone' ? h.ang + rand(-h.half, h.half) : rand(0, Math.PI * 2), r = rand(h.r0 || 0, h.r); x += Math.cos(a) * r; y += Math.sin(a) * r; }
    game.particles.emitElement(x, y, h.element, 2, { speed: 130 });
  }
}

export function drawHazards(ctx, game) {
  for (const h of game.hazards) {
    if (h.t < 0) continue;
    const k = Math.min(1, h.t / h.delay);
    ctx.save();
    ctx.translate(h.x, h.y);
    if (h.burning) {
      const left = h.delay + h.stay - h.t;
      ctx.globalAlpha = Math.min(1, left * 2) * (0.42 + Math.sin(game.time * 9 + h.x) * 0.08); ctx.fillStyle = h.color; shapePath(ctx, h); ctx.fill('evenodd');
      ctx.globalAlpha = Math.min(1, left * 2) * 0.8; ctx.strokeStyle = DANGER; ctx.lineWidth = 2; shapePath(ctx, h); ctx.stroke();
      ctx.restore();
      continue;
    }
    ctx.strokeStyle = h.dmgPlayer > 0 || h.owner ? DANGER : h.color; ctx.lineWidth = 2.5; ctx.globalAlpha = 0.85;
    ctx.setLineDash([6, 6]); ctx.lineDashOffset = -game.time * 80;
    shapePath(ctx, h); ctx.stroke();
    ctx.setLineDash([]);
    if (h.kind === 'boss') { ctx.globalAlpha = 0.2; ctx.fillStyle = DANGER; shapePath(ctx, h); ctx.fill('evenodd'); }
    ctx.globalAlpha = 0.35 * k; ctx.fillStyle = h.color;
    shapePath(ctx, h, k); ctx.fill('evenodd');
    ctx.globalAlpha = 1;
    ctx.restore();
    const fall = h.kind === 'meteor' && powerSprite('meteoro_cae');
    if (fall) {
      const q = k * k, sc = h.r / POWERS.meteoro.base.radius;
      ctx.save(); ctx.translate(h.x + 260 * (1 - q), h.y - 600 * (1 - q) - fall.fh * 0.25 * sc);
      ASSETS.put(ctx, fall, ASSETS.frame(fall, game.time), { k: sc });
      ctx.restore();
    } else if (h.kind === 'meteor') {
      const mx = h.x + 260 * (1 - k), my = h.y - 600 * (1 - k);
      ctx.strokeStyle = h.color; ctx.lineWidth = h.r * 0.3; ctx.lineCap = 'round'; ctx.globalAlpha = 0.5;
      ctx.beginPath(); ctx.moveTo(mx + 60, my - 130); ctx.lineTo(mx, my); ctx.stroke();
      ctx.globalAlpha = 1;
      ctx.fillStyle = h.color; ctx.beginPath(); ctx.arc(mx, my, h.r * 0.3, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff3b0'; ctx.beginPath(); ctx.arc(mx, my, h.r * 0.15, 0, Math.PI * 2); ctx.fill();
    } else if (h.kind === 'explosive') {
      ctx.font = `bold ${Math.round(h.r * 0.5)}px sans-serif`; ctx.textAlign = 'center'; ctx.fillStyle = '#fff';
      ctx.fillText('!', h.x, h.y + h.r * 0.18);
    }
  }
}

// Contorno de los ataques de jefe por encima de los enemigos: en un enjambre, el suelo casi no se ve.
export function drawHazardRims(ctx, game) {
  ctx.strokeStyle = DANGER; ctx.lineWidth = 2;
  for (const h of game.hazards) {
    if (h.kind !== 'boss' || h.t < 0 || h.burning) continue;
    ctx.save(); ctx.translate(h.x, h.y); ctx.globalAlpha = 0.35 + 0.5 * Math.min(1, h.t / h.delay); shapePath(ctx, h); ctx.stroke(); ctx.restore();
  }
  ctx.globalAlpha = 1;
}
