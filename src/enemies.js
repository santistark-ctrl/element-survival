import { CONFIG } from './config.js';
import { ENEMY_TYPES, BOSSES, SPECIALS } from './data/enemies.js';
import { ELEMENTS } from './data/elements.js';
import { ELITE_CHEST_WEIGHTS } from './data/rarities.js';
import { ELITE_MODS, ELITE_MOD_LIST } from './data/events.js';
import { rand, weightedChoice, dist2, shuffle } from './utils.js';
import { spawnOrb, spawnCoin, spawnChest, spawnHeart } from './pickups.js';
import { getEnemySprite, shade } from './sprites.js';
import { ASSETS } from './assets.js';
import { updateBossAttacks } from './bossattacks.js';

let nextId = 1;
export const FINAL_BOSS_TIME = 1800; // 30 minutos del reloj de la partida (en el modo rápido, 15 reales)
export const FINAL_BOSS = 'avatar_ruina';

export class Enemy {
  constructor(game, type, x, y, opts = {}) {
    const def = opts.boss ? BOSSES[type] : ENEMY_TYPES[type];
    if (!def) throw new Error(`Enemigo desconocido: ${type}`);
    const m = game.difficulty();
    this.id = nextId++;
    this.game = game;
    this.type = type;
    this.def = def;
    this.name = def.name;
    this.x = x; this.y = y;
    this.elite = !!opts.elite;
    this.boss = !!opts.boss;
    this.final = !!def.final;
    this.ghost = !!def.ghost;
    this.maxHp = def.hp * (this.boss ? m.bossHp : m.hp) * (this.elite ? 8 : 1);
    this.speed = def.speed * (this.elite ? 1.1 : 1) * rand(0.9, 1.1);
    this.damage = def.damage * m.dmg * (this.elite ? 1.5 : 1);
    this.size = def.size * (this.elite ? 1.6 : 1);
    this.xp = def.xp * (this.elite ? 10 : 1);
    this.armor = (def.armor || 0) + (this.elite ? 1 : 0);
    this.color = def.color;
    this.shape = def.shape || 'blob';
    this.status = {};
    this.kx = 0; this.ky = 0;
    this.contactCd = 0;
    this.flash = 0; this.flashColor = '#ffe6b8'; // destello del color de lo que lo golpeó
    this.hurtAt = -9; // cuándo empezó la última pose de golpe
    this.spawnT = 0;
    this.burnTick = 0; this.poisonTick = 0; this.spreadTick = 0;
    this.dead = false;
    this.air = null; // { z, rot... } mientras un tornado lo tiene en el aire
    this.marks = null; // lo que tiene que pasar si muere (ver onDeath en src/pieces.js)
    this.fear = 0; // hasta cuándo huye (ver el espanto de la proyección espiritual)
    this.ally = null; // función que lo mueve mientras pelea de tu lado; en ese tiempo nadie lo puede golpear
    this.mem = {}; // lo que las características recuerdan de él: golpes de escarcha, espinas clavadas...
    this.wobble = rand(0, Math.PI * 2);
    this.summonDef = def.summon || null;
    this.summonTimer = this.summonDef ? this.summonDef.every : 0;
    this.dashCd = def.dash ? rand(1, def.dash.cd) : 0;
    this.dashT = 0; this.dashDx = 0; this.dashDy = 0;
    this.shootCd = def.shoot ? rand(0.5, def.shoot.cd) : 0;
    this.phase2 = false; this.ringCd = 0;
    this.healCd = def.heal ? rand(0.5, def.heal.every) : 0;
    this.guardT = 0; this.guardK = 0; this.side = this.id % 2 ? 1 : -1;
    // modificadores de élite
    this.mods = opts.mods || [];
    for (const id of this.mods) {
      const mod = ELITE_MODS[id];
      if (mod.speed) this.speed *= mod.speed;
      if (mod.armor) this.armor += mod.armor;
      if (mod.hp) this.maxHp *= mod.hp;
      if (mod.size) this.size *= mod.size;
      if (mod.regen) this.regen = mod.regen;
      if (mod.summon) { this.summonDef = { type, count: mod.summon.count, every: mod.summon.every }; this.summonTimer = 3; }
    }
    this.hp = this.maxHp;
  }
  get modLabel() { return this.mods.map((id) => ELITE_MODS[id].name).join(' · '); }
  get modColor() { return this.mods.length ? ELITE_MODS[this.mods[0]].color : '#ffd54f'; }
}

// Aplica un estado (burn, poison, wet, slow, stun, curse) respetando el más fuerte.
// Aturdimiento con rendimiento decreciente: al terminar un aturdimiento el enemigo queda
// inmune un rato (más los jefes), así ninguna combinación de poderes lo deja congelado para siempre.
export const STUN_IMMUNITY = { normal: 0.6, elite: 1.2, boss: 3 };
export function applyStatus(enemy, kind, data) {
  if (kind === 'stun') {
    if (enemy.stunImmune > 0) return;
    if (enemy.boss) data = { dur: data.dur * 0.25 };
    else if (enemy.elite) data = { dur: data.dur * 0.6 };
  }
  const cur = enemy.status[kind];
  if (kind === 'burn' || kind === 'poison') {
    if (!cur || cur.dps <= data.dps) enemy.status[kind] = { t: data.dur, dps: data.dps };
    else cur.t = Math.max(cur.t, data.dur);
  } else if (kind === 'slow') {
    if (!cur || data.factor <= cur.factor) enemy.status.slow = { t: data.dur, factor: data.factor };
    else cur.t = Math.max(cur.t, data.dur);
  } else {
    enemy.status[kind] = { t: Math.max(cur ? cur.t : 0, data.dur) };
  }
}

// Daño directo. `source` es el id del poder (para las estadísticas de partida).
export function damageEnemy(game, e, dmg, element, source = null, silent = false, crit = false) {
  if (e.dead) return 0;
  if (e.guardT > 0) { dmg *= 1 - e.guardK; e.guardHit = 0.15; }
  if (e.armor) dmg = Math.max(dmg * 0.2, dmg - e.armor);
  e.hp -= dmg;
  e.flash = 0.1;
  if (ELEMENTS[element]) e.flashColor = ELEMENTS[element].color;
  if (!silent && game.time - e.hurtAt > (e.boss ? 1.8 : 0.5)) e.hurtAt = game.time; // con daño continuo no se queda clavado en la pose
  if (source) game.damageByPower[source] = (game.damageByPower[source] || 0) + dmg;
  if (game.settings.damageNumbers && (crit || ((!silent || Math.random() < 0.2) && (e.boss || e.elite || Math.random() < 0.5)))) {
    const col = crit ? '#ffeb3b' : (ELEMENTS[element] || {}).color || '#fff';
    game.addText(e.x + rand(-8, 8), e.y - e.size - 4, `${Math.round(dmg)}${crit ? '!' : ''}`, col, (e.boss ? 18 : 12) + (crit ? 6 : 0));
  }
  if (!silent) game.audio.hit(element);
  if (e.hp <= 0) killEnemy(game, e);
  return dmg;
}

export function killEnemy(game, e) {
  if (e.dead) return;
  e.dead = true;
  if (e.marks) for (const m of e.marks.values()) if (m.until >= game.time) m.fn(game, e); // características que esperan esta muerte
  const p = game.player;
  const ev = game.eventMods();
  p.kills++;
  if (e.elite) game.elitesKilled++;
  p.gainXp(e.xp * ev.xpMult);
  const kb = game.save.data.killsByEnemy;
  kb[e.type] = (kb[e.type] || 0) + 1;
  if (e.boss) {
    spawnCoin(game, e.x, e.y, 100);
    spawnOrb(game, e.x + 30, e.y, 'rojo');
    for (let i = 0; i < 3; i++) spawnHeart(game, e.x + rand(-60, 60), e.y + rand(30, 70));
    spawnChest(game, e.x - 30, e.y, game.bossesKilled >= 2 && Math.random() < 0.15 ? 'blanco' : 'rojo');
    const bk = game.save.data.bossKillsByType; bk[e.type] = (bk[e.type] || 0) + 1;
    game.onBossKilled(e);
  } else if (e.elite) {
    spawnCoin(game, e.x + 12, e.y, 15);
    spawnChest(game, e.x, e.y, weightedChoice(Object.keys(ELITE_CHEST_WEIGHTS), (k) => ELITE_CHEST_WEIGHTS[k]));
    if (Math.random() < 0.5) spawnOrb(game, e.x - 14, e.y, 'dorado');
    spawnHeart(game, e.x, e.y + 26);
    if (e.mods.includes('explosivo')) {
      game.hazards.push({ x: e.x, y: e.y, t: 0, delay: 0.75, r: 140, dmgEnemy: 0, dmgPlayer: e.damage * 1.5, color: '#ff7043', element: 'fuego', source: null, kind: 'explosive' });
    }
  } else if (Math.random() < ev.coinChance) {
    spawnCoin(game, e.x, e.y, 1 + Math.floor(Math.random() * 3));
  } else if (Math.random() < CONFIG.hearts.dropChance) {
    spawnHeart(game, e.x, e.y);
  }
  if (e.def.split && !e.boss) {
    const s = e.def.split, n = s.count * (e.elite ? 2 : 1);
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2 + rand(-0.3, 0.3), o = new Enemy(game, s.type, e.x + Math.cos(a) * e.size * 0.6, e.y + Math.sin(a) * e.size * 0.6);
      o.kx = Math.cos(a) * 260; o.ky = Math.sin(a) * 260; o.spawnT = 1;
      game.newborn.push(o); // se suman al final del cuadro: acá se puede estar recorriendo la lista
    }
  }
  // animación de muerte: el sprite se infla y desvanece + partículas
  const spr = ASSETS.get(e.boss ? 'bosses' : 'enemies', e.type);
  const sp = spr ? null : getEnemySprite(e, false);
  const scale = e.size / e.def.size, x = e.x, y = e.y;
  const flip = p.x < e.x ? -1 : 1;
  const big = e.boss || e.elite, tint = e.flashColor;
  const die = spr && spr.anims && spr.anims.muerte, z = e.air ? e.air.z : 0;
  if (die) {
    const dur = die.frames / die.fps, rest = e.boss ? 3 : 0;
    const pose = (ctx, f, alpha, up = 0) => {
      ctx.save(); ctx.translate(x, y - up); ctx.scale(flip, 1);
      ctx.globalAlpha = alpha;
      ASSETS.put(ctx, spr, f, { k: scale, row: die.row });
      if (f === 0) { ctx.globalAlpha = 0.9; ASSETS.putTint(ctx, spr, f, die.row, scale, tint); }
      ctx.restore(); ctx.globalAlpha = 1;
    };
    game.addEffect({ dur, low: !e.boss, draw(ctx, k) { pose(ctx, Math.min(die.frames - 1, Math.floor(k * die.frames)), rest ? 1 : Math.min(1, (1 - k) * 4), z * (1 - k)); } });
    // lo que queda de un jefe (la corona, el martillo, la espada) sigue unos segundos en el piso, debajo del botín
    if (rest) game.addEffect({ dur: dur + rest, floor: true, draw(ctx, k) { const t = k * (dur + rest); if (t >= dur) pose(ctx, die.frames - 1, Math.min(1, dur + rest - t)); } });
  } else game.addEffect({ dur: big ? 0.5 : 0.28, draw(ctx, k) {
    ctx.save(); ctx.translate(x, y - k * 10); ctx.scale(flip * scale * (1 + k * 0.5), scale * (1 - k * 0.4));
    ctx.globalAlpha = (1 - k) * 0.9;
    if (spr && k < 0.25) ASSETS.putTint(ctx, spr, 0, 0, 1, tint); else if (spr) ASSETS.put(ctx, spr, 0); else ctx.drawImage(sp.canvas, -sp.pad, -sp.pad, sp.size, sp.size);
    ctx.restore(); ctx.globalAlpha = 1;
  } });
  if (game.particles.list.length < game.particles.max * 0.85 || big) {
    game.particles.emit(x, y, big ? 40 : 7, { colors: [e.color, shade(e.color, 0.45)], speed: big ? 260 : 120, life: [0.3, 0.7], size: [2, big ? 6 : 4], grav: 120, drag: 2, shape: 'square', jitter: e.size * 0.4 });
  }
  if (e.boss) { game.impact(0.12, 0.7); game.shakeScreen(16); game.flash('#ffd9a0', 0.35); }
  else if (e.elite) { game.impact(0.07); game.shakeScreen(6); }
  if (big) { game.addRing(x, y, e.size, e.size * 3, e.color, 0.5); game.audio.play(e.boss ? 'bossDead' : 'eliteDead'); }
}

// ─── Aparición ─────────────────────────────────────────────
export function currentPair(game) {
  const map = game.map.def;
  const seg = Math.floor(game.prog / CONFIG.enemies.rotationSec);
  const r = map.roster;
  if (seg < r.length) return r[seg];
  const span = r.length - map.loopFrom;
  return r[map.loopFrom + ((seg - map.loopFrom) % span)];
}

export function updateSpawner(game, dt) {
  const t = game.prog;
  const pair = currentPair(game);
  const minutes = t / 60;
  const ev = game.eventMods();
  let rate = (CONFIG.enemies.baseRate + minutes * CONFIG.enemies.ratePerMinute) * (1 + game.player.stats.curse) * ev.spawnRate;
  // mientras un jefe está fresco aparecen menos enemigos; si se enfurece (lo estás ignorando), vuelven todos
  const bossNow = game.boss;
  if (bossNow && !bossNow.enraged) rate *= bossNow.final ? 0.35 : 0.6;
  game.spawnAcc += rate * dt;
  while (game.spawnAcc >= 1) {
    game.spawnAcc -= 1;
    // durante la pelea final hay como mucho la mitad de enemigos, para poder concentrarse en el jefe
    const cap = bossNow && bossNow.final ? CONFIG.enemies.maxAlive * 0.5 : CONFIG.enemies.maxAlive;
    if (game.enemies.length < cap) spawnAround(game, ev.forcedType || pair[Math.floor(Math.random() * pair.length)]);
  }

  // enemigos de apoyo: curanderos, guardianes, bombas y limos madre
  const S = CONFIG.specials;
  game.specialTimer -= dt * game.mode.clock * (1 + game.player.stats.curse);
  if (game.specialTimer <= 0) {
    game.specialTimer = Math.max(S.minSec, S.everySec - minutes * S.perMinute);
    const list = SPECIALS.filter((s) => minutes >= s.from && game.enemies.filter((e) => e.type === s.type).length < s.max);
    if (list.length && !(bossNow && bossNow.final)) { makeRoom(game, 1); spawnAround(game, weightedChoice(list, (s) => s.weight).type); }
  }

  // aviso cuando cambia el par de enemigos
  const seg = Math.floor(t / CONFIG.enemies.rotationSec);
  if (seg !== game.currentSegment) {
    game.currentSegment = seg;
    if (seg > 0 && !game.finalBoss) {
      const names = pair.map((id) => ENEMY_TYPES[id].name).join(' y ');
      game.ui.announce(`Nuevos enemigos: ${names}`, '#ffab91', 3);
    }
  }

  // élites con cofre y modificadores
  game.eliteTimer -= dt * game.mode.pace;
  if (game.eliteTimer <= 0) {
    game.eliteTimer = Math.max(25, CONFIG.enemies.eliteEverySec - minutes * 1.5) * game.diff.elites;
    const n = minutes >= 15 ? 2 : 1;
    for (let i = 0; i < n; i++) {
      const modCount = (minutes >= 12 ? 2 : 1) + game.diff.mods;
      const mods = shuffle(ELITE_MOD_LIST.map((m) => m.id)).slice(0, modCount);
      const e = spawnAround(game, pair[Math.floor(Math.random() * pair.length)], true, null, { mods });
      void e;
    }
  }

  // hordas en anillo cada 5 minutos (salvo los minutos de jefe)
  const hordeIdx = Math.floor(t / CONFIG.enemies.hordeEverySec);
  if (hordeIdx >= 1 && hordeIdx > game.hordesSpawned) {
    game.hordesSpawned = hordeIdx;
    if (!game.finalBoss) {
      // Antes la horda no aparecía si ya había 900 enemigos (pasa desde el minuto 6) pero igual se anunciaba.
      // Ahora se hace lugar sacando a los enemigos comunes más lejanos (están fuera de pantalla).
      const n = 80 + hordeIdx * 20;
      makeRoom(game, n);
      const count = Math.min(n, Math.max(0, CONFIG.enemies.maxAlive - game.enemies.length));
      for (let i = 0; i < count; i++) spawnAround(game, pair[i % pair.length], false, (i * Math.PI * 2) / count);
      if (count > 0) { game.ui.announce('¡Horda!', '#ff8a65'); game.audio.play('horde'); }
    }
  }

  const bossIdx = Math.floor(t / CONFIG.boss.intervalSec);
  if (bossIdx >= 1 && bossIdx > game.bossesSpawned) {
    game.bossesSpawned = bossIdx;
    for (const id of bossesAt(game, bossIdx)) if (id !== FINAL_BOSS) spawnBoss(game, id); else if (!game.finalBoss) spawnBoss(game, id, true);
  }
  // sus láminas son grandes: se piden un minuto antes de que lleguen
  for (const id of bossesAt(game, Math.floor((t + 60) / CONFIG.boss.intervalSec))) if (ASSETS.lazy[id]) ASSETS.need(id);
}

// Qué jefes llegan en el turno `i` (uno cada `boss.intervalSec`): el del mapa, el final a los 30 minutos
// o, en el modo sin fin, dos juntos cada vez.
function bossesAt(game, i) {
  const list = game.map.def.bosses;
  if (i < 1) return [];
  if (game.endless) return [list[i % list.length], list[(i + 1) % list.length]];
  return [i * CONFIG.boss.intervalSec >= FINAL_BOSS_TIME ? FINAL_BOSS : list[(i - 1) % list.length]];
}

// Saca (sin botín) a los enemigos comunes más lejanos para dejar `n` lugares libres.
export function makeRoom(game, n) {
  const free = CONFIG.enemies.maxAlive - game.enemies.length;
  if (free >= n) return;
  const p = game.player;
  const commons = game.enemies.filter((e) => !e.dead && !e.boss && !e.elite);
  commons.sort((a, b) => dist2(b.x, b.y, p.x, p.y) - dist2(a.x, a.y, p.x, p.y));
  const k = Math.min(commons.length, n - free);
  for (let i = 0; i < k; i++) commons[i].dead = true;
  game.enemies = game.enemies.filter((e) => !e.dead);
}

export function spawnAround(game, type, elite = false, angle = null, opts = {}) {
  const p = game.player, cam = game.cam;
  const r = Math.max(cam.w, cam.h) / 2 + rand(60, 260);
  const a = angle != null ? angle : rand(0, Math.PI * 2);
  const e = new Enemy(game, type, p.x + Math.cos(a) * r, p.y + Math.sin(a) * r, { elite, ...opts });
  game.enemies.push(e);
  return e;
}

function spawnBoss(game, type, final = false) {
  const e = spawnAround(game, type, false, null, { boss: true });
  game.bosses.push(e);
  if (final) {
    game.finalBoss = e;
    // despeja la mitad de los enemigos lejanos para la pelea final
    makeRoom(game, CONFIG.enemies.maxAlive * 0.5);
    game.ui.announce(`¡JEFE FINAL: ${e.name}!`, '#ff1744', 4);
    game.flash('#3a0010', 0.8);
  } else {
    game.ui.announce(`¡JEFE: ${e.name}!`, '#ef5350', 3.5);
    game.flash('#3a0010', 0.5);
  }
  game.shakeScreen(10);
  game.ui.bossIntro();
  game.audio.play('boss');
}

// ─── Actualización ─────────────────────────────────────────
// Enemigo por el aire (lo levantó un tornado): da vueltas subiendo, sale despedido lejos del jugador y cae.
// Mientras tanto no camina, no dispara ni lastima. `z` es la altura, solo para el dibujo.
const AIR = { spin: 0.55, flight: 0.45, height: 62, throwDist: 170 };
function updateAir(game, e, dt) {
  const a = e.air;
  a.t += dt;
  if (a.hold) { // adentro de una burbuja: flota en el lugar hasta que revienta
    a.z = Math.min(24, a.t * 80) + Math.sin(a.t * 4) * 3; a.rot = Math.sin(a.t * 3) * 0.25;
    if (a.t >= a.hold) { e.air = null; e.kx = e.ky = 0; a.land(game); }
    return;
  }
  a.rot += dt * 13 * e.side;
  if (!a.fly && a.t < AIR.spin && !a.by.dead) {
    const k = a.t / AIR.spin, r = a.r + (a.by.radius * 0.5 - a.r) * k;
    a.a += dt * 11;
    e.x = a.by.x + Math.cos(a.a) * r; e.y = a.by.y + Math.sin(a.a) * r * 0.6;
    a.z = AIR.height * k * (2 - k);
    return;
  }
  if (!a.fly) {
    const out = Math.atan2(e.y - game.player.y, e.x - game.player.x) + rand(-0.8, 0.8), v = AIR.throwDist * rand(0.75, 1.15) / AIR.flight;
    a.fly = { vx: Math.cos(out) * v, vy: Math.sin(out) * v, t: 0, z: a.z };
  }
  const f = a.fly;
  f.t = Math.min(1, f.t + dt / AIR.flight);
  e.x += f.vx * dt; e.y += f.vy * dt;
  a.z = f.z * (1 - f.t * f.t) + 40 * f.t * (1 - f.t);
  if (f.t < 1) return;
  e.air = null; e.kx = e.ky = 0;
  a.land(game);
}

export function updateEnemies(game, dt) {
  const p = game.player;
  const toAdd = [];
  const slowAura = p.stats.slowAura;
  const despawn2 = CONFIG.enemies.despawnDist * CONFIG.enemies.despawnDist;
  const frameParity = game.frame & 1;
  const ev = game.eventMods();
  const burnSpread = !!p.stats.flags.burnSpread;
  const diff = game.difficulty();

  for (const e of game.enemies) {
    if (e.dead) continue;
    e.flash = Math.max(0, e.flash - dt);
    e.spawnT += dt;
    if (e.regen) e.hp = Math.min(e.maxHp, e.hp + e.maxHp * e.regen * dt);

    // estados
    const st = e.status;
    if (e.stunImmune > 0) e.stunImmune -= dt;
    for (const k in st) {
      st[k].t -= dt;
      if (st[k].t <= 0) {
        delete st[k];
        if (k === 'stun') e.stunImmune = e.boss ? STUN_IMMUNITY.boss : e.elite ? STUN_IMMUNITY.elite : STUN_IMMUNITY.normal;
      }
    }
    if (st.burn) {
      e.burnTick -= dt;
      if (e.burnTick <= 0) { e.burnTick = 0.5; damageEnemy(game, e, st.burn.dps * 0.5, 'fuego', 'quemadura', true); if (e.dead) continue; }
      if (burnSpread) {
        e.spreadTick -= dt;
        if (e.spreadTick <= 0) {
          e.spreadTick = 1;
          const dps = st.burn.dps, dur = st.burn.t;
          game.grid.query(e.x, e.y, 70, (o) => { if (o !== e && !o.status.burn && dist2(o.x, o.y, e.x, e.y) < 70 * 70) applyStatus(o, 'burn', { dps, dur: Math.max(1, dur) }); });
        }
      }
    }
    if (st.poison) {
      e.poisonTick -= dt;
      if (e.poisonTick <= 0) { e.poisonTick = 0.5; damageEnemy(game, e, st.poison.dps * 0.5, 'veneno', 'veneno', true); if (e.dead) continue; }
    }

    if (e.air) { updateAir(game, e, dt); continue; }
    if (e.ally) { e.ally(dt); continue; }

    const dx = p.x - e.x, dy = p.y - e.y, d = Math.hypot(dx, dy) || 1;

    // reubicar si quedó demasiado lejos (mapa infinito)
    if (!e.boss && d * d > despawn2) {
      const a = rand(0, Math.PI * 2), r = Math.max(game.cam.w, game.cam.h) / 2 + rand(80, 200);
      e.x = p.x + Math.cos(a) * r; e.y = p.y + Math.sin(a) * r;
      e.spawnT = 0;
      continue;
    }

    if (e.boss) {
      e.bossT = (e.bossT || 0) + dt;
      // correa: un jefe que quedó muy lejos reaparece en el borde de la pantalla
      if (d > CONFIG.boss.leashDist) {
        const a = Math.atan2(-dy, -dx), r = Math.max(game.cam.w, game.cam.h) / 2 + 80;
        e.x = p.x + Math.cos(a) * r; e.y = p.y + Math.sin(a) * r;
        game.addRing(e.x, e.y, e.size, e.size * 2.5, e.color, 0.5);
        continue;
      }
      // furia: ignorar al jefe ya no hace la partida más fácil
      if (!e.enraged && !e.final && e.bossT >= CONFIG.boss.enrageSec) {
        e.enraged = true;
        e.speed *= 1.35; e.damage *= 1.25; e.ringCd = Math.min(e.ringCd || 2, 2);
        game.ui.announce(`¡${e.name} pierde la paciencia!`, '#ff1744', 3);
        game.flash('#5a0010', 0.4); game.shakeScreen(6);
        game.audio.play('phase');
        game.addRing(e.x, e.y, e.size, e.size * 4, '#ff1744', 0.7);
      }
    }

    // fase 2 de jefes al 50% de vida
    if (e.boss && !e.phase2 && e.hp < e.maxHp * 0.5) {
      e.phase2 = true;
      e.speed *= 1.3; e.damage *= 1.2; e.ringCd = 1.5;
      game.ui.announce(`¡${e.name} se enfurece!`, '#ff1744', 3);
      game.flash('#5a0010', 0.5); game.shakeScreen(8);
      game.audio.play('phase');
      game.addRing(e.x, e.y, e.size, e.size * 4, '#ff1744', 0.7);
    }

    let sp = e.speed * ev.enemySpeed * game.settings.enemySpeed * game.diff.speed;
    if (st.slow) sp *= st.slow.factor;
    if (slowAura && d < 260) sp *= 1 - slowAura;
    if (st.stun) sp = 0;
    const casting = e.boss && !st.stun && updateBossAttacks(game, e, dt);
    if (casting) sp = 0;

    const flee = e.fear > game.time;

    // embestida
    if (e.def.dash && !st.stun && !casting && !flee) {
      e.dashCd -= dt;
      if (e.dashT > 0) {
        e.dashT -= dt;
        e.x += e.dashDx * e.def.dash.speed * dt; e.y += e.dashDy * e.def.dash.speed * dt;
        sp = 0;
      } else if (e.dashCd <= 0 && d < e.def.dash.range && d > 40) {
        e.dashCd = e.def.dash.cd * (e.phase2 ? 0.5 : 1); e.dashT = e.def.dash.dur;
        e.dashDx = dx / d; e.dashDy = dy / d;
        game.addRing(e.x, e.y, e.size, e.size * 2, e.color, 0.25);
      }
    }

    if (e.atkT > 0) e.atkT -= dt; // pose de ataque del jefe (solo visual)
    // disparo
    if (e.def.shoot && !st.stun && !casting) {
      e.shootCd -= dt;
      const sh = e.def.shoot;
      if (d < sh.range) sp *= 0.5;
      if (e.shootCd <= 0 && d < sh.range && !e.boss && !e.elite && game.enemyShots.length >= CONFIG.enemies.maxShots) e.shootCd = rand(0.4, 1.4);
      if (e.shootCd <= 0 && d < sh.range) {
        e.shootCd = sh.cd; e.atkT = 0.45;
        const n = sh.count || 1, spread = ((sh.spread || 0) * Math.PI) / 180;
        const base = Math.atan2(dy, dx);
        for (let i = 0; i < n; i++) {
          const a = n === 1 ? base : base - spread / 2 + (spread * i) / (n - 1);
          game.enemyShots.push({ x: e.x, y: e.y, vx: Math.cos(a) * sh.speed, vy: Math.sin(a) * sh.speed, dmg: sh.dmg * diff.dmg, life: sh.range / sh.speed + 0.5, color: e.color, size: e.boss ? 8 : 5, type: e.type });
        }
        game.audio.play('enemyShot');
      }
    }
    // anillo de disparos: solo si el jefe perdió la paciencia (la fase 2 mejora sus ataques propios)
    if (e.enraged && !st.stun) {
      e.ringCd -= dt;
      if (e.ringCd <= 0) {
        e.ringCd = e.phase2 ? 2.5 : 4; e.atkT = 0.45;
        for (let i = 0; i < 12; i++) {
          const a = (i / 12) * Math.PI * 2 + game.time;
          game.enemyShots.push({ x: e.x, y: e.y, vx: Math.cos(a) * 200, vy: Math.sin(a) * 200, dmg: 12 * diff.dmg, life: 3, color: '#ff1744', size: 7, type: 'furia' });
        }
        game.addRing(e.x, e.y, e.size, e.size * 2.5, '#ff1744', 0.4);
        game.audio.play('enemyShot');
      }
    }

    if (e.guardT > 0) e.guardT -= dt;
    if (e.guardHit > 0) e.guardHit -= dt;
    // guardián: cubre a los que tiene cerca (no a otros guardianes)
    if (e.def.guard && !st.stun) {
      const g = e.def.guard, r2 = g.r * g.r;
      if ((e.id + game.frame) % 6 === 0) game.grid.query(e.x, e.y, g.r, (o) => { if (!o.def.guard && !o.boss && dist2(o.x, o.y, e.x, e.y) < r2) { o.guardT = 0.35; o.guardK = g.reduce; } });
    }
    // chamán: cura a los heridos de alrededor
    if (e.def.heal && !st.stun) {
      e.healCd -= dt;
      if (e.healCd <= 0) {
        const h = e.def.heal, r2 = h.r * h.r;
        let n = 0;
        game.grid.query(e.x, e.y, h.r, (o) => {
          if (o === e || o.boss || o.dead || o.hp >= o.maxHp || dist2(o.x, o.y, e.x, e.y) > r2) return;
          o.hp = Math.min(o.maxHp, o.hp + o.maxHp * h.pct * (o.elite ? 0.25 : 1));
          if (n++ < 10) game.particles.emit(o.x, o.y - o.size, 2, { colors: ['#69f07a', '#c8ffb8'], speed: 20, life: [0.4, 0.7], size: [2, 4], grav: -80, add: true });
        });
        e.healCd = n ? h.every : 0.5;
        if (n) { game.addRing(e.x, e.y, 20, h.r, '#69f07a', 0.45); e.atkT = 0.45; } // levanta el bastón (solo visual)
      }
    }
    // bomba: se enciende cuando te alcanza y explota donde está
    if (e.def.fuse && !st.stun) {
      const f = e.def.fuse;
      if (e.fuseT > 0) {
        e.fuseT -= dt; sp = 0;
        if (e.fuseT <= 0) { e.dead = true; continue; } // la explosión la hace la zona; no da experiencia
      } else if (d < e.size + p.size + 34) {
        e.fuseT = f.delay;
        game.hazards.push({ x: e.x, y: e.y, t: 0, delay: f.delay, r: f.r, dmgEnemy: f.dmg * diff.hp, dmgPlayer: f.dmg * diff.dmg, color: e.color, element: 'fuego', source: null, kind: 'fuse', owner: e });
        game.audio.play('fuse');
      }
    }

    if (sp > 0) {
      let ux = dx / d, uy = dy / d;
      if (e.def.flank && d > 110 && d < 620) { // rodea: se abre hacia su lado y cierra cuando está cerca
        const k = 1.05 * Math.min(1, (d - 110) / 160) * e.side, c = Math.cos(k), s = Math.sin(k), x = ux;
        ux = x * c - uy * s; uy = x * s + uy * c;
      } else if (e.def.keep && d < e.def.keep + 30) { // mantiene distancia y camina de costado
        const back = d < e.def.keep - 30 ? -1 : 0, x = ux;
        ux = x * back - uy * 0.5 * e.side; uy = uy * back + x * 0.5 * e.side;
      }
      if (flee) { ux = -dx / d * 1.3; uy = -dy / d * 1.3; }
      e.x += ux * sp * dt; e.y += uy * sp * dt;
    }

    if (e.kx || e.ky) {
      e.x += e.kx * dt; e.y += e.ky * dt;
      const f = Math.exp(-8 * dt);
      e.kx *= f; e.ky *= f;
      if (Math.abs(e.kx) < 1) e.kx = 0;
      if (Math.abs(e.ky) < 1) e.ky = 0;
    }

    // separación entre enemigos (frames alternados para soportar enjambres)
    if (!e.boss && (e.id & 1) === frameParity) {
      game.grid.query(e.x, e.y, e.size * 2, (o) => {
        if (o === e) return;
        const ox = e.x - o.x, oy = e.y - o.y;
        const d2 = ox * ox + oy * oy;
        const min = (e.size + o.size) * 0.8;
        if (d2 < min * min && d2 > 0.01) {
          const dd = Math.sqrt(d2);
          const push = (min - dd) * 0.6;
          e.x += (ox / dd) * push; e.y += (oy / dd) * push;
        }
      });
    }

    // daño por contacto
    e.contactCd -= dt;
    if (!e.boss && !(e.atkT > 0) && e.contactCd <= 0.15 && !st.stun && d < e.size + p.size + 24) e.atkT = 0.45; // pose de ataque al llegar
    if (e.contactCd <= 0) {
      const r = e.size + p.size;
      if (dist2(e.x, e.y, p.x, p.y) < r * r) {
        e.contactCd = CONFIG.enemies.contactCooldown;
        p.takeDamage(e.damage);
      }
    }

    // invocaciones (jefes y élites invocadores)
    if (e.summonDef) {
      e.summonTimer -= dt;
      if (e.summonTimer <= 0) {
        e.summonTimer = e.summonDef.every;
        const count = e.summonDef.count * (e.phase2 ? 2 : 1);
        for (let i = 0; i < count; i++) {
          const a = rand(0, Math.PI * 2);
          toAdd.push(new Enemy(game, e.summonDef.type, e.x + Math.cos(a) * 70, e.y + Math.sin(a) * 70));
        }
        game.addRing(e.x, e.y, e.size, e.size * 2.5, e.color, 0.4);
      }
    }
  }
  toAdd.push(...game.newborn); game.newborn.length = 0;
  for (const e of toAdd) if (game.enemies.length < CONFIG.enemies.maxAlive + 50) game.enemies.push(e);

  // proyectiles enemigos
  for (const s of game.enemyShots) {
    s.x += s.vx * dt; s.y += s.vy * dt; s.life -= dt;
    if (s.life <= 0) { s.dead = true; continue; }
    const r = s.size + p.size;
    if (dist2(s.x, s.y, p.x, p.y) < r * r) { s.dead = true; p.takeDamage(s.dmg); }
  }
  game.enemyShots = game.enemyShots.filter((s) => !s.dead);
}
