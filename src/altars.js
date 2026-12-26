// Altares, desafíos y misiones: motivos para moverse por el mapa y arriesgarse.
import { CONFIG } from './config.js';
import { ELEMENTS, BASE_ELEMENTS, familyOf } from './data/elements.js';
import { ASSETS } from './assets.js';
import { rand, choice, dist, weightedChoice } from './utils.js';
import { currentPair, spawnAround, makeRoom } from './enemies.js';
import { spawnChest, spawnOrb } from './pickups.js';
import { drawIcon } from './icons.js';

const C = CONFIG.altars;

export function resetAltars(game) {
  game.altars = [];
  game.nextAltarAt = C.firstAt; game.nextShrineAt = C.challengeFirstAt; game.nextMissionAt = CONFIG.missions.firstAt;
  game.wellAt = CONFIG.stash.wellAt; game.wellUsed = false;
  game.mission = null; game.missionsDone = 0; game.altarsDone = 0; game.challengesDone = 0; game.orbsPicked = 0; game.elitesKilled = 0;
}

// ─── Aparición ───
function place(game, a) {
  const p = game.player, ang = rand(0, Math.PI * 2), r = rand(C.minDist, C.maxDist);
  game.altars.push({ x: p.x + Math.cos(ang) * r, y: p.y + Math.sin(ang) * r, charge: 0, t: 0, inside: false, ...a });
}

function pickElement(game) {
  const p = game.player;
  const taken = new Set(game.altars.map((a) => a.element));
  const mine = new Set([...p.elements].map(familyOf));
  const list = BASE_ELEMENTS.filter((e) => !taken.has(e.id) && (mine.has(e.id) ? (p.blessings[e.id] || 0) < C.maxBlessings : p.canUnlockElement(e.id)));
  return list.length ? weightedChoice(list, (e) => (mine.has(e.id) ? 3 : 1)).id : null;
}

export function updateAltars(game, dt) {
  const p = game.player, t = game.time;
  if (t >= game.nextAltarAt) {
    game.nextAltarAt = t + C.everySec;
    const element = game.altars.filter((a) => a.kind === 'elemental').length < C.maxAlive ? pickElement(game) : null;
    if (element) place(game, { kind: 'elemental', element, r: C.radius, need: C.chargeSec, color: ELEMENTS[element].color });
  }
  if (t >= game.nextShrineAt) {
    game.nextShrineAt = t + C.challengeEverySec;
    if (!game.finalBoss && !game.altars.some((a) => a.kind === 'desafio')) place(game, { kind: 'desafio', element: null, r: C.challengeRadius, need: C.challengeChargeSec, color: '#ff5a6a' });
  }

  // el pozo aparece una vez por partida y espera a que lo uses
  if (!game.wellUsed && t >= game.wellAt && !game.altars.some((a) => a.kind === 'pozo')) {
    game.wellAt = t + 60;
    place(game, { kind: 'pozo', element: null, r: 70, need: 1.2, color: '#8fc8ff' });
  }

  for (const a of game.altars) {
    a.t += dt;
    const d = dist(p.x, p.y, a.x, a.y);
    if (d > C.despawnDist) { a.dead = true; continue; }
    // un desafío no se puede empezar mientras haya otra misión en curso
    a.blocked = (a.kind === 'desafio' && !!game.mission) || (a.kind === 'pozo' && a.wait);
    if (a.wait && d > a.r) a.wait = false;
    a.inside = d < a.r && !a.blocked;
    if (!a.inside) { a.charge = Math.max(0, a.charge - dt * 0.5); continue; }
    a.charge += dt;
    if (a.kind === 'elemental') {
      // cargar un altar llama a más enemigos
      a.spawn = (a.spawn || 0) + dt * (C.extraRate + (game.prog / 60) * 0.4);
      while (a.spawn >= 1) { a.spawn--; if (game.enemies.length < CONFIG.enemies.maxAlive) spawnAround(game, choice(currentPair(game))); }
    }
    if (Math.random() < dt * 14) {
      const an = rand(0, Math.PI * 2);
      game.particles.emit(a.x + Math.cos(an) * a.r, a.y + Math.sin(an) * a.r, 1, { colors: [a.color], speed: 20, life: [0.4, 0.8], size: [2, 3.5], grav: -90, add: true });
    }
    if (a.kind === 'pozo') { if (a.charge >= a.need) { a.charge = 0; a.wait = true; game.openWell(a); return; } continue; }
    if (a.charge >= a.need) { a.dead = true; if (a.kind === 'elemental') bless(game, a); else startChallenge(game, a); }
  }
  game.altars = game.altars.filter((a) => !a.dead);
  updateMission(game, dt);
}

function bless(game, a) {
  const p = game.player, el = ELEMENTS[a.element];
  game.altarsDone++;
  let text;
  if (p.canUnlockElement(a.element)) { p.unlockElement(a.element); text = `Elemento desbloqueado: ${el.name}`; }
  else {
    p.blessings[a.element] = Math.min(C.maxBlessings, (p.blessings[a.element] || 0) + 1);
    p.recomputeStats();
    text = `Bendición de ${el.name} (${p.blessings[a.element]}/${C.maxBlessings})`;
  }
  spawnOrb(game, a.x - 24, a.y + 10, 'morado'); spawnOrb(game, a.x + 24, a.y + 10, 'morado');
  game.ui.announce(text, a.color, 3, el.icon);
  game.audio.play('altar');
  game.flash(a.color, 0.3);
  game.addRing(a.x, a.y, 20, a.r * 2.4, a.color, 0.7);
  game.particles.emitElement(a.x, a.y, a.element, 40, { speed: 240 });
}

// ─── Desafíos y misiones ───
function startChallenge(game, a) {
  const n = C.challengeEnemies, pair = currentPair(game);
  makeRoom(game, n);
  const m = { kind: 'desafio', name: 'Desafío', desc: 'Derrotá a los marcados', color: a.color, dur: C.challengeSec, t: 0, goal: n, targets: [], x: a.x, y: a.y };
  for (let i = 0; i < n; i++) {
    const e = spawnAround(game, pair[i % pair.length], false, (i * Math.PI * 2) / n);
    e.marked = true; e.maxHp *= 3; e.hp = e.maxHp; e.size *= 1.25; e.damage *= 1.25;
    m.targets.push(e);
  }
  game.mission = m;
  game.ui.announce('¡Desafío!', a.color, 2.5, '☠️');
  game.audio.play('horde');
  game.shakeScreen(6);
  game.addRing(a.x, a.y, 20, 360, a.color, 0.7);
}

const MISSIONS = {
  caceria: { name: 'Cacería', desc: 'Enemigos derrotados', color: '#ff8a65', dur: 40, goal: (m) => Math.min(400, Math.round(35 + m * 14)), value: (g) => g.player.kills },
  gemas: { name: 'Recolección', desc: 'Gemas recogidas', color: '#64b5f6', dur: 45, goal: () => 10, value: (g) => g.orbsPicked },
  intacto: { name: 'Intocable', desc: 'Segundos sin recibir daño', color: '#80cbc4', dur: 40, goal: () => 20, value: (g, m) => Math.min(m.t, g.player.noDamageTime), absolute: true },
  presa: { name: 'Presa', desc: 'Derrotá al élite marcado', color: '#ffd54f', dur: 50, goal: () => 1 },
};

function startMission(game) {
  const id = choice(Object.keys(MISSIONS).filter((k) => k !== game.lastMission));
  const d = MISSIONS[id], min = game.prog / 60;
  const m = { kind: id, name: d.name, desc: d.desc, color: d.color, dur: d.dur, t: 0, goal: d.goal(min) };
  if (d.value && !d.absolute) m.from = d.value(game);
  if (id === 'presa') {
    makeRoom(game, 1);
    const e = spawnAround(game, choice(currentPair(game)), true);
    e.marked = true; m.targets = [e];
  }
  game.lastMission = id;
  game.mission = m;
  game.ui.announce(`Misión: ${d.name}`, d.color, 2.5, '🎯');
  game.audio.play('event');
}

export function missionValue(game, m) {
  if (m.targets) return m.targets.filter((e) => e.dead).length;
  const d = MISSIONS[m.kind];
  return Math.max(0, Math.min(m.goal, d.value(game, m) - (m.from || 0)));
}

function updateMission(game, dt) {
  const m = game.mission, t = game.time;
  if (!m) {
    if (t < game.nextMissionAt || game.boss || game.finalBoss) return;
    game.nextMissionAt = t + CONFIG.missions.everySec;
    startMission(game);
    return;
  }
  m.t += dt;
  const done = missionValue(game, m) >= m.goal;
  if (!done && m.t < m.dur) return;
  game.mission = null;
  game.nextMissionAt = Math.max(game.nextMissionAt, t + CONFIG.missions.afterSec); // un respiro después de una misión o un desafío
  if (m.targets) for (const e of m.targets) e.marked = false;
  if (!done) { game.ui.announce(m.kind === 'desafio' ? 'Desafío perdido' : 'Misión fallida', '#b0a4b8', 2); game.audio.play('denied'); return; }
  const p = game.player, min = game.prog / 60;
  if (m.kind === 'desafio') {
    game.challengesDone++;
    const a = rand(0, Math.PI * 2);
    spawnChest(game, p.x + Math.cos(a) * 90, p.y + Math.sin(a) * 90, min < 8 ? 'azul' : min < 16 ? 'morado' : 'dorado');
    game.ui.announce('¡Desafío superado!', '#ffd54f', 2.5, '🎁');
  } else {
    game.missionsDone++;
    const gold = Math.round((CONFIG.missions.gold + min * CONFIG.missions.goldPerMinute) * p.stats.goldMult);
    p.gold += gold;
    spawnOrb(game, p.x + 60, p.y - 20, 'dorado'); spawnOrb(game, p.x - 60, p.y - 20, 'morado');
    game.ui.announce(`Misión cumplida: +${gold} de oro`, '#ffd54f', 2.5, '🎯');
  }
  game.audio.play('mission');
}

// ─── Dibujo ───
// Zona de carga en el suelo: borde que gira, relleno y arco de progreso.
export function drawAltarZones(ctx, game) {
  for (const a of game.altars) {
    const k = a.charge / a.need, t = game.time;
    ctx.save(); ctx.translate(a.x, a.y + 8);
    ctx.globalAlpha = a.inside ? 0.2 : 0.1; ctx.fillStyle = a.color;
    ctx.beginPath(); ctx.arc(0, 0, a.r, 0, Math.PI * 2); ctx.fill();
    ctx.globalAlpha = a.inside ? 0.95 : 0.6; ctx.strokeStyle = a.color; ctx.lineWidth = 2.5;
    ctx.setLineDash([14, 9]); ctx.lineDashOffset = -t * (a.inside ? 60 : 18);
    ctx.beginPath(); ctx.arc(0, 0, a.r, 0, Math.PI * 2); ctx.stroke();
    ctx.setLineDash([]);
    if (k > 0) {
      ctx.globalAlpha = 1; ctx.lineWidth = 7; ctx.strokeStyle = 'rgba(0,0,0,0.55)';
      ctx.beginPath(); ctx.arc(0, 0, a.r - 8, -Math.PI / 2, Math.PI * 1.5); ctx.stroke();
      ctx.strokeStyle = a.color; ctx.lineWidth = 5;
      ctx.beginPath(); ctx.arc(0, 0, a.r - 8, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * Math.min(1, k)); ctx.stroke();
    }
    ctx.restore();
  }
  ctx.globalAlpha = 1;
}

export const altarSprite = (a) => ASSETS.get('altars', a.element || a.kind);

export function drawAltars(ctx, game, vis) {
  for (const a of game.altars) {
    if (!vis(a.x, a.y, 90)) continue;
    const spr = altarSprite(a);
    ctx.save(); ctx.translate(a.x, a.y);
    if (spr) ASSETS.put(ctx, spr, ASSETS.frame(spr, game.time, a.t), { k: 1 });
    else {
      ctx.fillStyle = '#34323f'; ctx.beginPath(); ctx.ellipse(0, 14, 24, 10, 0, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = a.color; ctx.beginPath(); ctx.moveTo(0, -26); ctx.lineTo(9, -8); ctx.lineTo(0, 8); ctx.lineTo(-9, -8); ctx.closePath(); ctx.fill();
    }
    ctx.restore();
  }
}

export function altarLabel(a) {
  if (a.kind === 'pozo') return 'Pozo de los recuerdos: guardá un ítem para otra partida';
  if (a.kind === 'desafio') return a.blocked ? 'Terminá la misión en curso' : 'Desafío: derrotá a los marcados y ganá un cofre';
  return `Altar de ${ELEMENTS[a.element].name}: quedate adentro para cargarlo`;
}

// Calavera sobre los enemigos que pide la misión.
export function drawMarks(ctx, game, vis) {
  if (!game.mission || !game.mission.targets) return;
  for (const e of game.mission.targets) {
    if (e.dead || !vis(e.x, e.y, 60)) continue;
    const y = e.y - e.size - 26 + Math.sin(game.time * 5) * 3;
    ctx.strokeStyle = game.mission.color; ctx.lineWidth = 2; ctx.globalAlpha = 0.9;
    ctx.beginPath(); ctx.ellipse(e.x, e.y + e.size * 0.8, e.size * 1.2, e.size * 0.5, 0, 0, Math.PI * 2); ctx.stroke();
    ctx.globalAlpha = 1;
    if (!drawIcon(ctx, 'punteria', e.x, y, 20)) { ctx.fillStyle = game.mission.color; ctx.beginPath(); ctx.moveTo(e.x, y + 8); ctx.lineTo(e.x - 7, y - 4); ctx.lineTo(e.x + 7, y - 4); ctx.closePath(); ctx.fill(); }
  }
}
