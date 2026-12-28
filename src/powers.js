import { ELEMENTS, ELEMENT_INTERACTIONS, familyOf } from './data/elements.js';
import { CONFIG } from './config.js';
import { ITEMS } from './data/items.js';
import { rand, dist2, shuffle } from './utils.js';
import { damageEnemy, applyStatus } from './enemies.js';
import { drawGlow, shade } from './sprites.js';

// Reflejo claro teñido del color del poder (sin blanco puro).
const HL = new Map();
function hl(c, k = 0.6) { const key = c + k; let v = HL.get(key); if (!v) { v = shade(c, k); HL.set(key, v); } return v; }
// Relleno con volumen: gradiente radial con luz arriba a la izquierda.
function ball(ctx, x, y, r, c) {
  const g = ctx.createRadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r);
  g.addColorStop(0, hl(c, 0.55)); g.addColorStop(0.55, c); g.addColorStop(1, shade(c, -0.35));
  return g;
}
import { ASSETS } from './assets.js';
import { poolTexture } from './fxtex.js';
import { powerSprite, lookSprite, putAimed, waveSprites, oneShot, tileLine } from './fxsprites.js';

// Estilo visual de los proyectiles por elemento.
const VISUAL = {
  fuego: 'flame', lava: 'flame', agua: 'shard', hielo: 'shard', sangre: 'drop', tierra: 'rock', arena: 'rock',
  metal: 'blade', aire: 'blade', espiritu: 'wisp', luz: 'orb', energia: 'orb', rayo: 'bolt',
  oscuridad: 'dagger', vacio: 'dagger', naturaleza: 'leaf', veneno: 'dart',
};

// ─── Estadísticas por nivel ────────────────────────────────
export function computeStats(def, level) {
  const s = JSON.parse(JSON.stringify(def.base));
  for (let l = 2; l <= level; l++) {
    if (def.growth) for (const k in def.growth) s[k] = (s[k] || 0) + def.growth[k];
    const m = def.milestones && def.milestones[l];
    if (m) for (const k in m) s[k] = (s[k] || 0) + m[k];
  }
  return s;
}

// Características activas de un poder. Cuentan los niveles propios y no los que suman los ítems,
// así la carta que dice "NUEVO" siempre estrena algo.
export const traitsAt = (def, level) => (def.traits || []).filter((t) => !t.at || level >= t.at);

// ─── Golpe a un enemigo (daño + estados + empuje + interacciones) ──
// `plain`: golpe secundario (explosiones, brasas, caídas), sin los estados del poder.
export function hitEnemy(game, enemy, power, dmg, kbx = 0, kby = 0, kb = 0, plain = false) {
  if (enemy.dead) return;
  const el = power.def.element;
  const fam = familyOf(el);
  let mult = 1;
  if ((el === 'rayo' || el === 'energia') && enemy.status.wet) mult *= ELEMENT_INTERACTIONS.rayoVsWet;
  if ((fam === 'fuego' || el === 'lava') && enemy.status.stun) mult *= ELEMENT_INTERACTIONS.fuegoVsStun;
  if (enemy.status.curse) mult *= ELEMENT_INTERACTIONS.curseMult;
  // golpe crítico: 5% base + suerte
  const crit = Math.random() < Math.min(0.5, 0.05 + game.player.stats.luck * 0.1);
  if (crit) mult *= 2;
  const dealt = damageEnemy(game, enemy, dmg * mult, el, power.def.id, false, crit);
  const steal = (power.stats.lifesteal || 0) + game.player.stats.lifesteal;
  if (steal > 0 && dealt > 0) game.player.leech(dealt * steal);
  if (game.particles.list.length < game.particles.max * 0.7 && Math.random() < 0.6) {
    game.particles.emitElement(enemy.x, enemy.y, el, 2, { speed: 90, jitter: enemy.size * 0.4 });
  }
  if (enemy.dead) return;
  const st = plain ? null : power.stats.status;
  if (st) for (const k in st) applyStatus(enemy, k, st[k]);
  if (st && st.poison && game.player.stats.flags.poisonSlow) applyStatus(enemy, 'slow', { factor: 0.6, dur: st.poison.dur });
  if (el === 'hielo' && enemy.status.wet) {
    applyStatus(enemy, 'stun', { dur: ELEMENT_INTERACTIONS.hieloFreezeOnWet });
    delete enemy.status.wet;
  }
  if (kb > 0 && !enemy.boss) { enemy.kx += kbx * kb; enemy.ky += kby * kb; }
}

// Daño en área alrededor de un punto. `skip` es el enemigo que ya recibió el golpe directo.
export function splash(g, pw, x, y, r, dmg, { skip = null, kb = 0 } = {}) {
  g.grid.query(x, y, r, (e) => {
    if (e === skip) return;
    const rr = r + e.size, d2 = dist2(x, y, e.x, e.y);
    if (d2 > rr * rr) return;
    const d = Math.sqrt(d2) || 1;
    hitEnemy(g, e, pw, dmg, (e.x - x) / d, (e.y - y) / d, kb, true);
  });
}

// Sprite de una característica: `<poder>_<característica>`. Las evoluciones usan el del poder del que salen (`de`).
const pieceOf = (pw, tr) => `${tr.de || pw.def.id}_${tr.id}`;

// Deja el piso en llamas. Si ya hay fuego de este poder casi en el mismo lugar lo reaviva en vez de sumar otro.
function ignite(g, pw, x, y, tr) {
  let n = 0, old = null;
  for (const z of g.zones) {
    if (!(z instanceof Embers) || z.power !== pw || z.dead) continue;
    if (dist2(z.x, z.y, x, y) < z.r * z.r * 0.6) { z.t = Math.max(z.t, z.dur - 0.3); return; }
    if (z.t <= 0.3) continue; // ya se está apagando
    n++;
    if (!old || z.t < old.t) old = z;
  }
  if (n >= tr.max) old.t = Math.min(old.t, 0.3); // el más viejo se apaga
  g.zones.push(new Embers(pw, x, y, tr));
}

// ─── Instancia de poder del jugador ────────────────────────
export const MAX_LEVEL_BONUS = 3;
export const MIN_COOLDOWN_FACTOR = 0.4;
export class PowerInstance {
  constructor(game, def, level = 1) {
    this.game = game;
    this.def = def;
    this.level = level;
    this.timer = 0.3;
    this.angle = 0;
    this.tick = 0;
    this.emitT = 0;
    this.orbs = [];
    this.orbTrails = [];
    this.hitTimes = new Map();
    this.recompute();
  }
  get element() { return ELEMENTS[this.def.element]; }
  get color() { return this.element.color; }
  get maxLevel() { return this.def.maxLevel || 8; }

  recompute() {
    const p = this.game.player;
    const ps = p.stats;
    // Los niveles extra de ítems (Bastón, Lágrima) se topean en +3 para no estirar los poderes sin límite.
    const bonus = this.def.evolved ? 0 : Math.min(MAX_LEVEL_BONUS, ps.powerLevelBonus);
    const s = computeStats(this.def, this.level + bonus);
    const cd0 = s.cooldown;
    s.flags = {};
    s.damage *= ps.damageMult;
    if (s.radius) s.radius *= ps.areaMult;
    if (s.size) s.size *= ps.areaMult;
    if (s.width) s.width *= ps.areaMult;
    if (s.blast) s.blast *= ps.areaMult;
    if (s.duration) s.duration *= ps.durationMult;
    if (s.knockback) s.knockback *= ps.knockbackMult;
    if (s.status) for (const k in s.status) if (s.status[k].dur) s.status[k].dur *= ps.durationMult * ps.statusDurMult;
    if (this.def.kind === 'projectile') { s.count += ps.extraProjectiles; s.speed *= ps.projSpeedMult; }
    if (familyOf(this.def.element) === p.cls.element) {
      s.damage *= 1 + p.cls.bonus.damage;
      if (s.cooldown != null) s.cooldown *= p.cls.bonus.cooldown;
    }
    const bl = p.blessings[familyOf(this.def.element)];
    if (bl) {
      s.damage *= 1 + CONFIG.altars.blessDamage * bl;
      for (const k of ['radius', 'size', 'width', 'blast']) if (s[k]) s[k] *= 1 + CONFIG.altars.blessArea * bl;
    }
    for (const it of p.items) { const d = ITEMS[it.id]; if (d.powerMod) d.powerMod(s, this.def, it.level); }
    for (const sy of p.itemSynergies || []) if (sy.powerMod) sy.powerMod(s, this.def);
    // Tope de recarga: entre clase, ítems y mejoras, como mucho -60% (antes se apilaban hasta -75% o más).
    if (s.cooldown != null) s.cooldown = Math.max(0.12, cd0 * MIN_COOLDOWN_FACTOR, s.cooldown * ps.cooldownMult);
    s.traits = {};
    const active = traitsAt(this.def, this.level), area = ps.areaMult * (bl ? 1 + CONFIG.altars.blessArea * bl : 1);
    for (const t of active) {
      const c = s.traits[t.id] = { ...t };
      if (c.radius) c.radius *= area;
      if (c.dur) c.dur *= ps.durationMult;
    }
    this.look = this.def.evolved ? 1 : 1 + active.length; // aspecto: cambia con cada característica
    this.sprites = {}; // ver lookSprite
    this.stats = s;
  }

  levelUp() {
    if (this.level < this.maxLevel) { this.level++; this.recompute(); }
  }

  update(dt) {
    const k = KINDS[this.def.kind];
    if (!k) return;
    if (k.passive) { k.update(this, dt); return; }
    this.timer -= dt;
    if (this.timer <= 0) { this.timer += this.stats.cooldown; k.fire(this); this.game.player.castT = 0.36; this.game.audio.cast(this.def.element, this.def.kind); }
  }
}

// ─── Direcciones de disparo ────────────────────────────────
function aimDirs(pw) {
  const g = pw.game, p = g.player, s = pw.stats;
  const n = Math.max(1, Math.round(s.count));
  const dirs = [];
  const aim = pw.def.aim || 'nearest';
  if (aim === 'ring') {
    const off = rand(0, Math.PI * 2);
    for (let i = 0; i < n; i++) { const a = off + (i * Math.PI * 2) / n; dirs.push([Math.cos(a), Math.sin(a)]); }
    return dirs;
  }
  if (aim === 'random') {
    for (let i = 0; i < n; i++) { const a = rand(0, Math.PI * 2); dirs.push([Math.cos(a), Math.sin(a)]); }
    return dirs;
  }
  let bx, by;
  if (aim === 'facing') { bx = p.facing.x; by = p.facing.y; }
  else if (aim === 'behind') { bx = -p.facing.x; by = -p.facing.y; }
  else {
    const t = g.nearestEnemy(p.x, p.y, s.range || 700);
    if (t) { const d = Math.hypot(t.x - p.x, t.y - p.y) || 1; bx = (t.x - p.x) / d; by = (t.y - p.y) / d; }
    else { bx = p.facing.x; by = p.facing.y; }
  }
  const base = Math.atan2(by, bx);
  const spread = ((s.spread || 20) * Math.PI) / 180;
  for (let i = 0; i < n; i++) {
    const a = n === 1 ? base : base - spread / 2 + (spread * i) / (n - 1);
    dirs.push([Math.cos(a), Math.sin(a)]);
  }
  return dirs;
}

// ─── Proyectiles ───────────────────────────────────────────
export class Projectile {
  constructor(pw, x, y, dx, dy, opts = {}) {
    const s = pw.stats;
    this.power = pw;
    this.x = x; this.y = y;
    this.speed = s.speed;
    this.vx = dx * s.speed; this.vy = dy * s.speed;
    this.size = opts.size ?? s.size;
    this.damage = opts.damage ?? s.damage;
    this.pierce = opts.pierce ?? (s.pierce || 0);
    this.life = opts.life ?? (s.range || 600) / s.speed;
    this.homing = !!pw.def.homing;
    this.kb = s.knockback || 0;
    this.isSplit = !!opts.isSplit;
    this.hit = new Set();
    this.dead = false;
    this.color = pw.color;
    this.light = shade(pw.color, 0.5);
    this.visual = VISUAL[pw.def.element] || 'orb';
    this.spin = rand(0, Math.PI * 2);
    this.trail = [];
    this.emitT = 0;
    this.boomT = 0;
  }
  // Explota donde está, por la característica del poder (`tr`), por el ítem de pólvora o por los dos.
  explode(g, skip, tr, item) {
    if (tr && tr.every) { if (this.boomT > 0) return; this.boomT = tr.every; }
    const pw = this.power, r = tr ? tr.radius * (item ? 1.1 : 1) : 55 * g.player.stats.areaMult;
    splash(g, pw, this.x, this.y, r, this.damage * ((tr ? tr.dmg : 0) + (item ? 0.5 : 0)), { skip: tr ? null : skip, kb: tr ? this.kb * 0.6 : 0 }); // la explosión propia también alcanza al que recibió la bola
    if (!tr || !oneShot(g, pieceOf(pw, tr), this.x, this.y, { r, mid: true, glow: 0.1 })) g.addRing(this.x, this.y, 6, r, this.color, 0.25);
    g.particles.emitElement(this.x, this.y, pw.def.element, 8, { speed: 160 });
    if (!tr) return;
    g.audio.impact(pw.def.element);
    if (pw.stats.traits.llamas && !this.isSplit) ignite(g, pw, this.x, this.y, pw.stats.traits.llamas);
  }
  // Dibujo del golpe: el de su elemento (`imp_<elemento>`) o, si no existe, una chispa por código.
  impact(g) {
    if (g.effects.length >= 180) return;
    const ix = this.x, iy = this.y, col = this.light, sz = this.size, rot = this.spin;
    if (oneShot(g, 'imp_' + this.power.def.element, ix, iy, { k: 0.5 + sz / 18, angle: Math.atan2(this.vy, this.vx) })) return;
    g.addEffect({ dur: 0.16, additive: true, draw(ctx, k) {
      ctx.globalAlpha = 1 - k; ctx.strokeStyle = col; ctx.lineWidth = 2.5 * (1 - k) + 0.5; ctx.lineCap = 'round';
      ctx.beginPath();
      for (let i = 0; i < 4; i++) { const a = rot + i * 1.5708, c = Math.cos(a), s = Math.sin(a); ctx.moveTo(ix + c * sz * (0.8 + k * 1.6), iy + s * sz * (0.8 + k * 1.6)); ctx.lineTo(ix + c * sz * (1.8 + k * 3.4), iy + s * sz * (1.8 + k * 3.4)); }
      ctx.stroke(); ctx.globalAlpha = 1;
    } });
  }
  update(dt, g) {
    this.boomT -= dt;
    if (this.homing) {
      const t = g.nearestEnemy(this.x, this.y, 420, this.hit);
      if (t) {
        const d = Math.hypot(t.x - this.x, t.y - this.y) || 1;
        this.vx += ((t.x - this.x) / d) * this.speed * 3 * dt;
        this.vy += ((t.y - this.y) / d) * this.speed * 3 * dt;
        const l = Math.hypot(this.vx, this.vy) || 1;
        this.vx = (this.vx / l) * this.speed; this.vy = (this.vy / l) * this.speed;
      }
    }
    this.trail.push(this.x, this.y);
    if (this.trail.length > 14) this.trail.splice(0, 2);
    this.x += this.vx * dt; this.y += this.vy * dt;
    this.life -= dt; this.spin += dt * 12;
    this.emitT -= dt;
    if (this.emitT <= 0 && g.particles.list.length < g.particles.max * 0.6) {
      this.emitT = 0.06;
      g.particles.emitElement(this.x, this.y, this.power.def.element, 1, { speed: 30, life: [0.15, 0.35], size: [1, this.size * 0.4] });
    }
    if (this.life <= 0) { this.dead = true; return; }
    const flags = this.power.stats.flags;
    g.grid.query(this.x, this.y, this.size, (e) => {
      if (this.dead || this.hit.has(e.id)) return;
      const r = e.size + this.size;
      if (dist2(this.x, this.y, e.x, e.y) > r * r) return;
      this.hit.add(e.id);
      const l = Math.hypot(this.vx, this.vy) || 1;
      hitEnemy(g, e, this.power, this.damage, this.vx / l, this.vy / l, this.kb);
      const boom = this.power.stats.traits.explota;
      if ((boom || flags.explode) && (!this.isSplit || g.player.stats.flags.splitExplode)) this.explode(g, e, boom, flags.explode);
      else this.impact(g);
      if (flags.split && !this.isSplit) {
        const a = Math.atan2(this.vy, this.vx);
        for (const off of [-0.6, 0.6]) {
          g.projectiles.push(new Projectile(this.power, this.x, this.y, Math.cos(a + off), Math.sin(a + off),
            { damage: this.damage * 0.5, size: this.size * 0.75, pierce: 0, life: 0.5, isSplit: true }));
        }
      }
      if (this.pierce <= 0) { this.dead = true; return; }
      this.pierce--;
      if (flags.bounce) {
        const t = g.nearestEnemy(this.x, this.y, 350, this.hit);
        if (t) {
          const d = Math.hypot(t.x - this.x, t.y - this.y) || 1;
          this.vx = ((t.x - this.x) / d) * this.speed; this.vy = ((t.y - this.y) / d) * this.speed;
          this.life = Math.max(this.life, 0.8);
        }
      }
    });
  }
  draw(ctx) {
    const s = this.size, c = this.color, v = this.visual;
    const ang = Math.atan2(this.vy, this.vx);
    const spr = lookSprite(this.power);
    // estela
    const tr = this.trail, n = tr.length / 2;
    if (n > 1) {
      ctx.strokeStyle = c; ctx.lineCap = 'round';
      for (let i = 1; i < n; i++) {
        const k = i / n;
        ctx.globalAlpha = k * (spr ? 0.22 : 0.45); ctx.lineWidth = s * 1.6 * k;
        ctx.beginPath(); ctx.moveTo(tr[(i - 1) * 2], tr[(i - 1) * 2 + 1]); ctx.lineTo(tr[i * 2], tr[i * 2 + 1]); ctx.stroke();
      }
      ctx.globalAlpha = 1;
    }
    ctx.save();
    ctx.translate(this.x, this.y);
    if (spr) {
      putAimed(ctx, spr, ASSETS.frame(spr, this.spin / 12), ang, { k: s / this.power.def.base.size });
      ctx.restore();
      return;
    }
    const asset = ASSETS.get('projectiles', this.power.def.element);
    if (asset) {
      ctx.rotate(ang);
      ASSETS.draw(ctx, asset, ASSETS.frame(asset, this.spin / 12, 0), s * 3 * asset.scale);
      ctx.restore();
      return;
    }
    switch (v) {
      case 'flame': {
        ctx.rotate(ang);
        ctx.fillStyle = c; ctx.globalAlpha = 0.6;
        ctx.beginPath(); ctx.moveTo(-s * 2.6, 0); ctx.quadraticCurveTo(-s, -s * 1.1, s * 0.4, -s * 0.6); ctx.quadraticCurveTo(-s, s * 1.1, -s * 2.6, 0); ctx.fill();
        ctx.globalAlpha = 1;
        ctx.fillStyle = ball(ctx, 0, 0, s, c); ctx.beginPath(); ctx.arc(0, 0, s, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#ffe9a8'; ctx.beginPath(); ctx.arc(s * 0.15, 0, s * 0.5, 0, Math.PI * 2); ctx.fill();
        break;
      }
      case 'shard': {
        ctx.rotate(ang);
        ctx.fillStyle = c;
        ctx.beginPath(); ctx.moveTo(s * 2.2, 0); ctx.lineTo(0, -s * 0.9); ctx.lineTo(-s * 1.6, 0); ctx.lineTo(0, s * 0.9); ctx.closePath(); ctx.fill();
        ctx.fillStyle = hl(c, 0.6); ctx.globalAlpha = 0.85;
        ctx.beginPath(); ctx.moveTo(s * 1.6, 0); ctx.lineTo(0, -s * 0.4); ctx.lineTo(-s * 0.8, 0); ctx.lineTo(0, s * 0.4); ctx.closePath(); ctx.fill();
        break;
      }
      case 'drop': {
        ctx.rotate(ang);
        ctx.fillStyle = c;
        ctx.beginPath(); ctx.moveTo(s * 1.8, 0); ctx.quadraticCurveTo(0, -s * 1.2, -s * 0.9, 0); ctx.quadraticCurveTo(0, s * 1.2, s * 1.8, 0); ctx.fill();
        ctx.fillStyle = hl(c, 0.6); ctx.globalAlpha = 0.6; ctx.beginPath(); ctx.arc(-s * 0.2, -s * 0.3, s * 0.3, 0, Math.PI * 2); ctx.fill();
        break;
      }
      case 'rock': {
        ctx.rotate(this.spin);
        ctx.fillStyle = ball(ctx, 0, 0, s, c);
        ctx.beginPath();
        for (let i = 0; i < 7; i++) { const a = (i / 7) * Math.PI * 2; const r = s * (0.8 + ((i * 7) % 3) * 0.15); ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); }
        ctx.closePath(); ctx.fill();
        ctx.strokeStyle = shade(c, -0.4); ctx.lineWidth = 2; ctx.stroke();
        ctx.fillStyle = hl(c, 0.5); ctx.globalAlpha = 0.45; ctx.beginPath(); ctx.arc(-s * 0.3, -s * 0.3, s * 0.3, 0, Math.PI * 2); ctx.fill();
        break;
      }
      case 'blade': {
        ctx.rotate(ang);
        ctx.fillStyle = c;
        ctx.beginPath(); ctx.arc(0, 0, s * 2, -1.2, 1.2); ctx.arc(s * 0.9, 0, s * 1.5, 1.0, -1.0, true); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = hl(c, 0.6); ctx.lineWidth = 1.5; ctx.globalAlpha = 0.9;
        ctx.beginPath(); ctx.arc(0, 0, s * 2, -1.1, 1.1); ctx.stroke();
        ctx.globalAlpha = 1;
        break;
      }
      case 'wisp': {
        ctx.globalAlpha = 0.75;
        ctx.fillStyle = ball(ctx, 0, 0, s, c); ctx.beginPath(); ctx.arc(0, 0, s, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = shade(c, -0.6); ctx.globalAlpha = 0.9;
        ctx.beginPath(); ctx.arc(-s * 0.3, -s * 0.2, s * 0.15, 0, Math.PI * 2); ctx.arc(s * 0.3, -s * 0.2, s * 0.15, 0, Math.PI * 2); ctx.fill();
        ctx.globalAlpha = 1;
        break;
      }
      case 'bolt': {
        ctx.rotate(ang);
        ctx.strokeStyle = hl(c, 0.65); ctx.lineWidth = s * 0.5; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(-s * 2, 0); ctx.lineTo(-s * 0.8, -s * 0.7); ctx.lineTo(0, s * 0.5); ctx.lineTo(s * 1.4, -s * 0.3); ctx.stroke();
        ctx.strokeStyle = c; ctx.lineWidth = s * 0.25; ctx.stroke();
        break;
      }
      case 'dagger': {
        ctx.rotate(ang);
        ctx.fillStyle = shade(c, -0.3);
        ctx.beginPath(); ctx.moveTo(s * 2.4, 0); ctx.lineTo(-s * 0.5, -s * 0.6); ctx.lineTo(-s * 1.4, 0); ctx.lineTo(-s * 0.5, s * 0.6); ctx.closePath(); ctx.fill();
        ctx.fillStyle = c;
        ctx.beginPath(); ctx.moveTo(s * 2.4, 0); ctx.lineTo(-s * 0.5, -s * 0.25); ctx.lineTo(-s * 0.5, s * 0.25); ctx.closePath(); ctx.fill();
        break;
      }
      case 'leaf': {
        ctx.rotate(ang + Math.sin(this.spin) * 0.3);
        ctx.fillStyle = c;
        ctx.beginPath(); ctx.ellipse(0, 0, s * 1.8, s * 0.8, 0, 0, Math.PI * 2); ctx.fill();
        ctx.strokeStyle = shade(c, -0.4); ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.moveTo(-s * 1.6, 0); ctx.lineTo(s * 1.6, 0); ctx.stroke();
        break;
      }
      case 'dart': {
        ctx.rotate(ang);
        ctx.strokeStyle = shade(c, -0.3); ctx.lineWidth = s * 0.7; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(-s * 2, 0); ctx.lineTo(s * 1.5, 0); ctx.stroke();
        ctx.fillStyle = c; ctx.beginPath(); ctx.moveTo(s * 2.4, 0); ctx.lineTo(s * 0.8, -s * 0.7); ctx.lineTo(s * 0.8, s * 0.7); ctx.closePath(); ctx.fill();
        break;
      }
      default: { // orb
        ctx.rotate(this.spin);
        ctx.strokeStyle = c; ctx.lineWidth = 2; ctx.globalAlpha = 0.7;
        ctx.beginPath();
        for (let i = 0; i < 4; i++) { const a = (i / 4) * Math.PI * 2; ctx.moveTo(Math.cos(a) * s * 0.6, Math.sin(a) * s * 0.6); ctx.lineTo(Math.cos(a) * s * 2.2, Math.sin(a) * s * 2.2); }
        ctx.stroke();
        ctx.globalAlpha = 1;
        ctx.fillStyle = ball(ctx, 0, 0, s, c); ctx.beginPath(); ctx.arc(0, 0, s, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = hl(c, 0.7); ctx.beginPath(); ctx.arc(-s * 0.15, -s * 0.15, s * 0.4, 0, Math.PI * 2); ctx.fill();
      }
    }
    ctx.restore();
  }
  drawGlow(ctx) { drawGlow(ctx, this.x, this.y, this.size * 3.2, this.color, 0.55); }
}

// ─── Zonas transitorias ────────────────────────────────────
export class Strike {
  constructor(pw, x, y) {
    this.power = pw; this.x = x; this.y = y;
    this.delay = pw.stats.delay; this.t = this.delay;
    this.r = pw.stats.radius;
    this.dead = false; this.color = pw.color;
    const el = pw.def.element;
    this.style = (el === 'fuego' || el === 'lava') && this.delay >= 0.5 ? 'meteor'
      : (el === 'rayo' || el === 'luz' || el === 'energia') ? 'column'
      : (el === 'tierra' || el === 'hielo' || el === 'metal' || el === 'naturaleza' || el === 'arena') ? 'spikes' : 'blast';
  }
  update(dt, g) {
    this.t -= dt;
    if (this.t > 0) return;
    const s = this.power.stats;
    g.grid.query(this.x, this.y, this.r, (e) => {
      const r = this.r + e.size;
      if (dist2(this.x, this.y, e.x, e.y) <= r * r) {
        const dx = e.x - this.x, dy = e.y - this.y, d = Math.hypot(dx, dy) || 1;
        hitEnemy(g, e, this.power, s.damage, dx / d, dy / d, s.knockback || 0);
      }
    });
    const el = this.power.def.element, color = this.color, x = this.x, y = this.y, r = this.r, style = this.style;
    g.addRing(x, y, r * 0.3, r * 1.25, color, 0.35);
    g.particles.emitElement(x, y, el, 14, { speed: 180, jitter: r * 0.3 });
    const id = this.power.def.id;
    if (oneShot(g, id + '_golpe', x, y, { k: r / this.power.def.base.radius })) {
      if (style === 'column') g.addEffect({ dur: 0.28, additive: true, draw(ctx, k) { drawGlow(ctx, x, y, r * 1.6, color, 0.8 * (1 - k)); } });
      else g.addEffect({ dur: 0.25, additive: true, draw(ctx, k) { drawGlow(ctx, x, y, r * 1.8, color, 0.6 * (1 - k)); } });
    } else if (style === 'column') {
      g.addEffect({ dur: 0.28, additive: true, draw(ctx, k) {
        const w = r * 0.5 * (1 - k) + 2;
        ctx.globalAlpha = 1 - k;
        ctx.fillStyle = color; ctx.fillRect(x - w, y - 900, w * 2, 900);
        ctx.fillStyle = hl(color, 0.7); ctx.fillRect(x - w * 0.35, y - 900, w * 0.7, 900);
        drawGlow(ctx, x, y, r * 1.6, color, 0.8 * (1 - k));
        ctx.globalAlpha = 1;
      } });
    } else if (style === 'spikes') {
      const spikes = [];
      for (let i = 0; i < 7; i++) { const a = rand(0, Math.PI * 2), d = rand(0, r * 0.75); spikes.push([x + Math.cos(a) * d, y + Math.sin(a) * d, rand(r * 0.35, r * 0.7), rand(-0.4, 0.4)]); }
      const dark = shade(color, -0.35);
      g.addEffect({ dur: 0.5, draw(ctx, k) {
        const h = k < 0.3 ? k / 0.3 : 1 - (k - 0.3) / 0.7;
        ctx.globalAlpha = 1;
        for (const [sx, sy, sh, tilt] of spikes) {
          ctx.fillStyle = dark;
          ctx.beginPath(); ctx.moveTo(sx - sh * 0.3, sy); ctx.lineTo(sx + tilt * sh, sy - sh * h); ctx.lineTo(sx + sh * 0.3, sy); ctx.closePath(); ctx.fill();
          ctx.fillStyle = color;
          ctx.beginPath(); ctx.moveTo(sx - sh * 0.3, sy); ctx.lineTo(sx + tilt * sh, sy - sh * h); ctx.lineTo(sx, sy); ctx.closePath(); ctx.fill();
        }
      } });
    } else {
      g.addEffect({ dur: 0.25, additive: true, draw(ctx, k) { drawGlow(ctx, x, y, r * 1.8, color, 0.9 * (1 - k)); } });
    }
    g.shakeScreen(style === 'meteor' ? 5 : 2);
    g.audio.impact(el);
    this.dead = true;
  }
  draw(ctx, g) {
    const k = 1 - this.t / this.delay;
    ctx.save();
    ctx.translate(this.x, this.y);
    ctx.strokeStyle = this.color; ctx.lineWidth = 2; ctx.globalAlpha = 0.75;
    ctx.setLineDash([8, 6]); ctx.lineDashOffset = -g.time * 60;
    ctx.beginPath(); ctx.arc(0, 0, this.r, 0, Math.PI * 2); ctx.stroke();
    ctx.setLineDash([]);
    ctx.globalAlpha = 0.35 * k; ctx.fillStyle = this.color;
    ctx.beginPath(); ctx.arc(0, 0, this.r * k, 0, Math.PI * 2); ctx.fill();
    ctx.globalAlpha = 1;
    ctx.restore();
    const fall = powerSprite(this.power.def.id + '_cae');
    if (fall) {
      const q = k * k, sc = this.r / this.power.def.base.radius;
      ctx.save();
      ctx.translate(this.x + (fall.recto ? 0 : 260 * (1 - q)), this.y - 560 * (1 - q) - fall.fh * 0.25 * sc);
      ASSETS.put(ctx, fall, ASSETS.frame(fall, g.time), { k: sc });
      ctx.restore();
    } else if (this.style === 'meteor' && !powerSprite(this.power.def.id + '_golpe')) {
      const mx = this.x + 320 * (1 - k), my = this.y - 520 * (1 - k);
      ctx.strokeStyle = this.color; ctx.lineWidth = this.r * 0.35; ctx.lineCap = 'round'; ctx.globalAlpha = 0.5;
      ctx.beginPath(); ctx.moveTo(mx + 70, my - 110); ctx.lineTo(mx, my); ctx.stroke();
      ctx.globalAlpha = 1;
      ctx.fillStyle = this.color; ctx.beginPath(); ctx.arc(mx, my, this.r * 0.32, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#fff3b0'; ctx.beginPath(); ctx.arc(mx, my, this.r * 0.16, 0, Math.PI * 2); ctx.fill();
    }
  }
}

export class Nova {
  constructor(pw) {
    const p = pw.game.player;
    this.power = pw; this.x = p.x; this.y = p.y;
    this.t = 0; this.dur = pw.stats.duration; this.maxR = pw.stats.radius;
    this.hit = new Set(); this.dead = false; this.color = pw.color;
  }
  update(dt, g) {
    this.t += dt;
    const r = this.maxR * Math.min(1, this.t / this.dur);
    const s = this.power.stats;
    g.grid.query(this.x, this.y, r, (e) => {
      if (this.hit.has(e.id)) return;
      const rr = r + e.size;
      if (dist2(this.x, this.y, e.x, e.y) <= rr * rr) {
        this.hit.add(e.id);
        const dx = e.x - this.x, dy = e.y - this.y, d = Math.hypot(dx, dy) || 1;
        hitEnemy(g, e, this.power, s.damage, dx / d, dy / d, s.knockback || 0);
      }
    });
    if (g.particles.list.length < g.particles.max * 0.7) {
      for (let i = 0; i < 3; i++) { const a = rand(0, Math.PI * 2); g.particles.emitElement(this.x + Math.cos(a) * r, this.y + Math.sin(a) * r, this.power.def.element, 1, { speed: 60, angle: a, arc: 0.4 }); }
    }
    if (this.t >= this.dur) this.dead = true;
  }
  draw(ctx, g) {
    const k = Math.min(1, this.t / this.dur);
    const r = this.maxR * k;
    if (waveSprites(ctx, this.power.def.id, this.x, this.y, this.maxR, k, g.time, 0.5)) {
      ctx.globalAlpha = 0.16 * (1 - k); ctx.fillStyle = this.color;
      ctx.beginPath(); ctx.arc(this.x, this.y, r, 0, Math.PI * 2); ctx.fill();
      ctx.globalAlpha = 1;
      return;
    }
    ctx.strokeStyle = this.color; ctx.lineWidth = 14 * (1 - k) + 3; ctx.globalAlpha = 1 - k * 0.6;
    ctx.beginPath(); ctx.arc(this.x, this.y, r, 0, Math.PI * 2); ctx.stroke();
    ctx.strokeStyle = hl(this.color, 0.65); ctx.lineWidth = 3 * (1 - k) + 1;
    ctx.beginPath(); ctx.arc(this.x, this.y, r * 0.96, 0, Math.PI * 2); ctx.stroke();
    ctx.globalAlpha = 0.2 * (1 - k); ctx.fillStyle = this.color;
    ctx.beginPath(); ctx.arc(this.x, this.y, r, 0, Math.PI * 2); ctx.fill();
    ctx.globalAlpha = 1;
  }
}

export class Beam {
  constructor(pw, angle) {
    this.power = pw; this.angle = angle;
    this.t = pw.stats.duration; this.dur = this.t; this.tick = 0;
    this.dead = false; this.color = pw.color;
  }
  update(dt, g) {
    const p = g.player, s = this.power.stats;
    this.t -= dt; this.tick -= dt;
    const tgt = g.nearestEnemy(p.x, p.y, s.range);
    if (tgt) {
      const ta = Math.atan2(tgt.y - p.y, tgt.x - p.x);
      let da = ta - this.angle;
      while (da > Math.PI) da -= Math.PI * 2;
      while (da < -Math.PI) da += Math.PI * 2;
      this.angle += Math.sign(da) * Math.min(Math.abs(da), 2.5 * dt);
    }
    if (this.tick <= 0) {
      this.tick = s.tick;
      const cx = Math.cos(this.angle), cy = Math.sin(this.angle);
      // solo revisa los enemigos del círculo que envuelve al haz (no toda la lista)
      const half = s.range / 2;
      g.grid.query(p.x + cx * half, p.y + cy * half, half + s.width, (e) => {
        const dx = e.x - p.x, dy = e.y - p.y;
        const proj = dx * cx + dy * cy;
        if (proj < -e.size || proj > s.range + e.size) return;
        const perp = Math.abs(dx * cy - dy * cx);
        if (perp <= s.width / 2 + e.size) hitEnemy(g, e, this.power, s.damage);
      });
      if (g.particles.list.length < g.particles.max * 0.7) {
        const d = rand(20, s.range);
        g.particles.emitElement(p.x + cx * d, p.y + cy * d, this.power.def.element, 2, { speed: 40 });
      }
    }
    if (this.t <= 0) this.dead = true;
  }
  draw(ctx, g) {
    const p = g.player, s = this.power.stats;
    const fade = Math.min(1, this.t / 0.2, (this.dur - this.t) / 0.12 + 0.2);
    const flick = 1 + Math.sin(g.time * 40) * 0.12;
    ctx.save();
    ctx.translate(p.x, p.y); ctx.rotate(this.angle);
    const spr = powerSprite(this.power.def.id), tip = powerSprite(this.power.def.id + '_punta');
    if (spr) {
      const k = (s.width / this.power.def.base.width) * (0.85 + 0.15 * flick);
      ctx.globalAlpha = 0.06 * fade; ctx.fillStyle = this.color;
      ctx.fillRect(0, -s.width * 0.8 * flick, s.range, s.width * 1.6 * flick);
      ctx.globalAlpha = 0.95 * fade;
      ctx.scale(1, 0.4 + 0.6 * fade);
      ctx.translate(14, 0);
      tileLine(ctx, spr, s.range - 14, ASSETS.frame(spr, g.time), k);
      if (tip) for (const [d, sc] of [[4, 0.6], [s.range - 14, 1]]) { ctx.save(); ctx.translate(d, 0); ASSETS.put(ctx, tip, ASSETS.frame(tip, g.time), { k: k * sc, glow: 0.3 }); ctx.restore(); }
      ctx.restore();
      ctx.globalAlpha = 1;
      drawGlow(ctx, p.x + Math.cos(this.angle) * s.range, p.y + Math.sin(this.angle) * s.range, s.width * 1.5, this.color, 0.5 * fade);
      return;
    }
    ctx.globalAlpha = 0.28 * fade; ctx.fillStyle = this.color;
    ctx.fillRect(0, -s.width * 0.8 * flick, s.range, s.width * 1.6 * flick);
    ctx.globalAlpha = 0.6 * fade;
    ctx.fillRect(0, -s.width / 2, s.range, s.width);
    ctx.globalAlpha = 0.95 * fade; ctx.fillStyle = hl(this.color, 0.7);
    ctx.fillRect(0, -s.width / 6 * flick, s.range, s.width / 3 * flick);
    ctx.restore();
    ctx.globalAlpha = 1;
    drawGlow(ctx, p.x + Math.cos(this.angle) * s.range, p.y + Math.sin(this.angle) * s.range, s.width * 1.5, this.color, 0.7 * fade);
    drawGlow(ctx, p.x, p.y, s.width * 1.2, this.color, 0.6 * fade);
  }
}

// Un tornado solo levanta a los livianos: ni jefes, ni élites, ni enemigos grandes, ni bombas ya encendidas.
const canLift = (e) => !e.dead && !e.air && !e.boss && !e.elite && e.size <= 22 && !(e.fuseT > 0);
// Lo que pasa en el aire está en updateAir (src/enemies.js); acá se define el golpe al caer.
function lift(e, w, tr) {
  const pw = w.power;
  e.air = { by: w, t: 0, a: Math.atan2(e.y - w.y, e.x - w.x), r: Math.hypot(e.x - w.x, e.y - w.y), z: 0, rot: 0,
    land(g) {
      splash(g, pw, e.x, e.y, tr.radius, pw.stats.damage * w.dmg * tr.dmg);
      if (!oneShot(g, 'caida', e.x, e.y + e.size * 0.5, { r: tr.radius, low: true })) g.addRing(e.x, e.y, 5, tr.radius, pw.color, 0.22);
      g.particles.emit(e.x, e.y + e.size * 0.6, 5, { colors: ['rgba(190,180,160,0.55)'], speed: 70, life: [0.25, 0.5], size: [2, 5], grav: -20 });
    } };
}

export class Wanderer {
  // `o` es para los que salen de un tornado que se partió: { x, y, a, dur, size, dmg }
  constructor(pw, o = null) {
    const p = o || pw.game.player;
    this.power = pw; this.x = p.x; this.y = p.y;
    this.a = o ? o.a : rand(0, Math.PI * 2);
    this.child = !!o; this.k = o ? o.size : 1; this.dmg = o ? o.dmg : 1;
    this.t = o ? o.dur : pw.stats.duration; this.dur = this.t; this.tick = 0; this.turn = o ? 0.7 : 0; this.spin = 0;
    this.liftT = 0.3;
    this.dead = false; this.color = pw.color;
    const el = pw.def.element;
    this.style = el === 'aire' ? 'tornado' : 'cloud';
  }
  get radius() { return this.power.stats.radius * this.k; }
  update(dt, g) {
    const s = this.power.stats, R = this.radius, up = s.traits.levanta;
    this.t -= dt; this.turn -= dt; this.spin += dt * 7; this.liftT -= dt;
    if (this.turn <= 0) {
      this.turn = rand(0.5, 1.5);
      const tgt = g.nearestEnemy(this.x, this.y, 320);
      if (tgt && Math.random() < 0.6) this.a = Math.atan2(tgt.y - this.y, tgt.x - this.x);
      else this.a += rand(-1.5, 1.5);
    }
    this.x += Math.cos(this.a) * s.speed * dt;
    this.y += Math.sin(this.a) * s.speed * dt;
    this.tick -= dt;
    if (this.tick <= 0) {
      this.tick = s.tick;
      let grab = up && this.liftT <= 0 ? Math.max(1, Math.round(up.max * this.k)) : 0;
      if (grab) this.liftT = up.every;
      g.grid.query(this.x, this.y, R, (e) => {
        const r = R + e.size;
        if (dist2(this.x, this.y, e.x, e.y) <= r * r) {
          const dx = e.x - this.x, dy = e.y - this.y, d = Math.hypot(dx, dy) || 1;
          hitEnemy(g, e, this.power, s.damage * this.dmg, dx / d, dy / d, s.knockback || 0);
          if (grab && canLift(e)) { grab--; lift(e, this, up); }
        }
      });
      if (g.particles.list.length < g.particles.max * 0.7) g.particles.emitElement(this.x, this.y, this.power.def.element, 2, { speed: 80, jitter: R * 0.6 });
    }
    if (this.t > 0) return;
    this.dead = true;
    const tr = s.traits.parte;
    if (!tr || this.child) return;
    for (const d of [-1, 1]) g.zones.push(new Wanderer(this.power, { x: this.x, y: this.y, a: this.a + d * 1.3, dur: tr.dur, size: tr.size, dmg: tr.dmg }));
    if (!oneShot(g, pieceOf(this.power, tr), this.x, this.y, { r: R })) g.addRing(this.x, this.y, R * 0.4, R * 1.4, this.color, 0.35);
  }
  draw(ctx) {
    const R = this.radius;
    const fade = Math.max(0, Math.min(1, this.t / 0.4, (this.dur - this.t) / (this.child ? 0.15 : 0.4)));
    const spr = lookSprite(this.power);
    if (spr) {
      ctx.globalAlpha = 0.1 * fade; ctx.fillStyle = this.color;
      ctx.beginPath(); ctx.arc(this.x, this.y, R, 0, Math.PI * 2); ctx.fill();
      ctx.save(); ctx.translate(this.x, this.y); ctx.globalAlpha = 0.92 * fade;
      ASSETS.put(ctx, spr, ASSETS.frame(spr, this.dur - this.t), { k: R / this.power.def.base.radius, glow: 0.25 });
      ctx.restore(); ctx.globalAlpha = 1;
      return;
    }
    if (this.style === 'tornado') {
      for (let i = 0; i < 5; i++) {
        const r = R * (0.3 + i * 0.18);
        ctx.strokeStyle = i % 2 ? hl(this.color, 0.6) : this.color; ctx.lineWidth = 3; ctx.globalAlpha = (0.7 - i * 0.1) * fade;
        ctx.beginPath(); ctx.ellipse(this.x + Math.sin(this.spin + i) * 4, this.y - i * R * 0.35, r, r * 0.4, this.spin * 0.3, this.spin + i, this.spin + i + 4.5); ctx.stroke();
      }
    } else {
      for (let i = 0; i < 6; i++) {
        const a = this.spin * 0.5 + (i * Math.PI * 2) / 6;
        const r = R * 0.45;
        ctx.fillStyle = this.color; ctx.globalAlpha = 0.28 * fade;
        ctx.beginPath(); ctx.arc(this.x + Math.cos(a) * r, this.y + Math.sin(a) * r * 0.7, R * 0.5, 0, Math.PI * 2); ctx.fill();
      }
    }
    ctx.globalAlpha = 0.12 * fade; ctx.fillStyle = this.color;
    ctx.beginPath(); ctx.arc(this.x, this.y, R, 0, Math.PI * 2); ctx.fill();
    ctx.globalAlpha = 1;
  }
}

export class MeleeSlash {
  constructor(pw, angle) {
    this.power = pw; this.angle = angle; this.t = 0.26; this.dur = 0.26;
    this.dead = false; this.color = pw.color;
    const p = pw.game.player; this.x = p.x; this.y = p.y;
  }
  update(dt) { this.t -= dt; if (this.t <= 0) this.dead = true; }
  draw(ctx, g) {
    const p = g.player, s = this.power.stats;
    const k = this.t / this.dur;
    const spr = powerSprite(this.power.def.id);
    if (spr) {
      ctx.save(); ctx.translate(p.x, p.y);
      ctx.globalAlpha = Math.min(1, k * 3);
      putAimed(ctx, spr, Math.min(spr.frames - 1, Math.floor((1 - k) * spr.frames)), this.angle, { k: s.radius / this.power.def.base.radius, glow: 0.35 });
      ctx.restore(); ctx.globalAlpha = 1;
      return;
    }
    const half = ((s.arc / 2) * Math.PI) / 180;
    const sweep = (1 - k) * 2 - 1; // -1..1: el borde blanco barre el arco
    ctx.save();
    ctx.translate(p.x, p.y);
    ctx.globalAlpha = 0.45 * k; ctx.fillStyle = this.color;
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, s.radius, this.angle - half, this.angle + half); ctx.closePath(); ctx.fill();
    for (let i = 0; i < 3; i++) {
      ctx.globalAlpha = (0.9 - i * 0.25) * k; ctx.strokeStyle = i === 0 ? hl(this.color, 0.65) : this.color; ctx.lineWidth = 4 - i;
      ctx.beginPath(); ctx.arc(0, 0, s.radius * (0.95 - i * 0.12), this.angle - half, this.angle + half * Math.min(1, sweep + 1)); ctx.stroke();
    }
    ctx.restore();
    ctx.globalAlpha = 1;
  }
}

export class Pool {
  constructor(pw, x, y) {
    this.power = pw; this.x = x; this.y = y;
    this.t = pw.stats.duration; this.dur = this.t; this.tick = 0.05; this.spin = rand(0, 6);
    this.dead = false; this.color = pw.color;
    const el = pw.def.element;
    this.style = el === 'lava' || el === 'fuego' || el === 'naturaleza' ? 'lava' : el === 'veneno' ? 'bubbles' : el === 'vacio' || el === 'energia' ? 'vortex' : 'sand';
    this.bubbles = [];
    for (let i = 0; i < 8; i++) this.bubbles.push([rand(-0.8, 0.8), rand(-0.8, 0.8), rand(0, 6), rand(0.4, 1)]);
  }
  update(dt, g) {
    const s = this.power.stats;
    this.t -= dt; this.tick -= dt; this.spin += dt;
    const doHit = this.tick <= 0;
    if (doHit) this.tick = s.tick;
    g.grid.query(this.x, this.y, s.radius, (e) => {
      const r = s.radius + e.size * 0.5;
      const d2 = dist2(this.x, this.y, e.x, e.y);
      if (d2 > r * r) return;
      if (s.pull && !e.boss) {
        const d = Math.sqrt(d2) || 1;
        e.x -= ((e.x - this.x) / d) * s.pull * dt;
        e.y -= ((e.y - this.y) / d) * s.pull * dt;
      }
      if (doHit) hitEnemy(g, e, this.power, s.damage);
    });
    if (doHit && g.particles.list.length < g.particles.max * 0.6) {
      const a = rand(0, Math.PI * 2), d = rand(0, s.radius * 0.9);
      g.particles.emitElement(this.x + Math.cos(a) * d, this.y + Math.sin(a) * d, this.power.def.element, 1, { speed: 25 });
    }
    if (this.t <= 0) this.dead = true;
  }
  draw(ctx) {
    const s = this.power.stats, r = s.radius;
    const fade = Math.min(1, this.t / 0.5, (this.dur - this.t) / 0.3 + 0.2);
    ctx.save();
    ctx.translate(this.x, this.y);
    const grow = Math.min(1, (this.dur - this.t) / 0.25);
    const rr = r * (0.6 + 0.4 * grow) * 1.12;
    const spr = powerSprite(this.power.def.id);
    if (spr) {
      ctx.globalAlpha = 0.95 * Math.max(0, fade);
      ASSETS.put(ctx, spr, ASSETS.frame(spr, this.spin), { k: (r / this.power.def.base.radius) * (0.6 + 0.4 * grow), glow: 0.14 });
      ctx.restore(); ctx.globalAlpha = 1;
      return;
    }
    ctx.save();
    ctx.rotate(this.style === 'vortex' ? -this.spin * 0.8 : this.spin * 0.05);
    ctx.globalAlpha = 0.9 * fade;
    ctx.drawImage(poolTexture(this.color, this.style), -rr, -rr, rr * 2, rr * 2);
    ctx.restore();
    if (this.style === 'lava') {
      for (const [bx, by, ph, sz] of this.bubbles) {
        const k = ((this.spin * 1.5 + ph) % 2) / 2;
        ctx.globalAlpha = (1 - k) * 0.8 * fade; ctx.fillStyle = shade(this.color, 0.4);
        ctx.beginPath(); ctx.arc(bx * r * 0.8, by * r * 0.8, r * 0.12 * sz * (0.4 + k), 0, Math.PI * 2); ctx.fill();
      }
    } else if (this.style === 'bubbles') {
      for (const [bx, by, ph, sz] of this.bubbles) {
        const k = ((this.spin + ph) % 2) / 2;
        ctx.globalAlpha = (1 - k) * 0.7 * fade; ctx.strokeStyle = shade(this.color, 0.4); ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.arc(bx * r * 0.7, by * r * 0.7 - k * r * 0.5, r * 0.08 * sz, 0, Math.PI * 2); ctx.stroke();
      }
    } else if (this.style === 'vortex') {
      ctx.strokeStyle = shade(this.color, 0.3); ctx.lineWidth = 2; ctx.globalAlpha = 0.7 * fade;
      for (let arm = 0; arm < 3; arm++) {
        ctx.beginPath();
        for (let i = 0; i <= 20; i++) { const k = i / 20; const a = -this.spin * 2.5 + arm * 2.09 + k * 4; const rr = r * k; ctx.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); }
        ctx.stroke();
      }

    } else {
      ctx.strokeStyle = shade(this.color, 0.25); ctx.lineWidth = 2; ctx.lineCap = 'round';
      for (let i = 0; i < 5; i++) {
        const a0 = this.spin * (0.9 + i * 0.15) + i * 1.3, rr2 = r * (0.3 + i * 0.13);
        ctx.globalAlpha = 0.4 * fade;
        ctx.beginPath(); ctx.arc(0, 0, rr2, a0, a0 + 1.4); ctx.stroke();
      }
    }
    ctx.restore();
    ctx.globalAlpha = 1;
  }
}

// Piso en llamas que deja una explosión.
export class Embers {
  constructor(pw, x, y, tr) {
    this.power = pw; this.piece = pieceOf(pw, tr); this.x = x; this.y = y; this.r = tr.radius; this.dmg = tr.dmg; this.every = tr.tick;
    this.t = this.dur = tr.dur; this.tick = tr.tick; this.spin = rand(0, 6);
    this.dead = false; this.color = pw.color;
  }
  update(dt, g) {
    this.t -= dt; this.tick -= dt; this.spin += dt;
    if (this.tick <= 0) { this.tick += this.every; splash(g, this.power, this.x, this.y, this.r * 0.85, this.power.stats.damage * this.dmg); }
    if (this.t <= 0) this.dead = true;
  }
  draw(ctx) {
    const k = Math.min(1, (this.dur - this.t) / 0.2), fade = Math.max(0, Math.min(1, this.t / 0.4)), r = this.r * (0.5 + 0.5 * k);
    const spr = powerSprite(this.piece);
    ctx.save();
    ctx.translate(this.x, this.y); ctx.globalAlpha = 0.95 * fade;
    if (spr) ASSETS.put(ctx, spr, ASSETS.frame(spr, this.spin), { k: r / spr.r, glow: 0.1 });
    else ctx.drawImage(poolTexture(this.color, 'lava'), -r, -r, r * 2, r * 2);
    ctx.restore(); ctx.globalAlpha = 1;
  }
}

export class Mine {
  constructor(pw, x, y) {
    this.power = pw; this.x = x; this.y = y; this.arm = 0.4; this.spin = rand(0, 6);
    this.dead = false; this.color = pw.color;
  }
  update(dt, g) {
    const s = this.power.stats;
    this.arm -= dt; this.spin += dt * 2;
    if (this.arm > 0) return;
    let triggered = false;
    g.grid.query(this.x, this.y, s.radius, (e) => {
      const r = s.radius + e.size;
      if (dist2(this.x, this.y, e.x, e.y) <= r * r) triggered = true;
    });
    if (!triggered) return;
    g.grid.query(this.x, this.y, s.blast, (e) => {
      const r = s.blast + e.size;
      if (dist2(this.x, this.y, e.x, e.y) <= r * r) {
        const dx = e.x - this.x, dy = e.y - this.y, d = Math.hypot(dx, dy) || 1;
        hitEnemy(g, e, this.power, s.damage, dx / d, dy / d, s.knockback || 0);
      }
    });
    g.addRing(this.x, this.y, 8, s.blast, this.color, 0.35);
    g.particles.emitElement(this.x, this.y, this.power.def.element, 16, { speed: 200 });
    const x = this.x, y = this.y, blast = s.blast, color = this.color, dark = shade(this.color, -0.4);
    if (!oneShot(g, this.power.def.id + '_golpe', x, y, { k: blast / this.power.def.base.blast })) g.addEffect({ dur: 0.45, draw(ctx, k) {
      const h = k < 0.3 ? k / 0.3 : 1 - (k - 0.3) / 0.7;
      for (let i = 0; i < 8; i++) {
        const a = (i / 8) * Math.PI * 2 + 0.3;
        const len = blast * 0.9 * h;
        ctx.strokeStyle = i % 2 ? color : dark; ctx.lineWidth = 4; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + Math.cos(a + 0.4) * len * 0.6, y + Math.sin(a + 0.4) * len * 0.6, x + Math.cos(a) * len, y + Math.sin(a) * len); ctx.stroke();
      }
    } });
    g.audio.impact(this.power.def.element);
    this.dead = true;
  }
  draw(ctx) {
    const s = this.power.stats;
    const spr = powerSprite(this.power.def.id);
    if (spr) {
      const k = (s.radius / this.power.def.base.radius) * (this.arm > 0 ? 1 - this.arm : 1);
      ctx.save(); ctx.translate(this.x, this.y); ctx.globalAlpha = this.arm > 0 ? 0.55 : 1;
      ASSETS.put(ctx, spr, ASSETS.frame(spr, this.spin / 2), { k });
      ctx.restore(); ctx.globalAlpha = 1;
      return;
    }
    ctx.save();
    ctx.translate(this.x, this.y); ctx.rotate(this.spin);
    ctx.strokeStyle = shade(this.color, -0.3); ctx.lineWidth = 2.5; ctx.lineCap = 'round'; ctx.globalAlpha = this.arm > 0 ? 0.4 : 0.9;
    ctx.beginPath();
    for (let i = 0; i < 5; i++) { const a = (i / 5) * Math.PI * 2; ctx.moveTo(0, 0); ctx.quadraticCurveTo(Math.cos(a + 0.5) * s.radius * 0.5, Math.sin(a + 0.5) * s.radius * 0.5, Math.cos(a) * s.radius * 0.9, Math.sin(a) * s.radius * 0.9); }
    ctx.stroke();
    ctx.fillStyle = this.color;
    ctx.beginPath(); ctx.arc(0, 0, 5 + Math.sin(this.spin * 4) * 1.5, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
    ctx.globalAlpha = 1;
  }
}

// ─── Comportamientos por tipo ──────────────────────────────
function activeOf(g, cls, pw) { let n = 0; for (const z of g.zones) if (z instanceof cls && z.power === pw && !z.child) n++; return n; }

const KINDS = {
  projectile: {
    fire(pw) {
      const p = pw.game.player;
      for (const [dx, dy] of aimDirs(pw)) pw.game.projectiles.push(new Projectile(pw, p.x + dx * 12, p.y + dy * 12, dx, dy));
    },
  },
  strike: {
    fire(pw) {
      const g = pw.game, p = g.player, s = pw.stats;
      const n = Math.max(1, Math.round(s.count));
      const cands = pw.def.target === 'random' ? [] : shuffle(g.enemies.filter((e) => !e.dead && dist2(e.x, e.y, p.x, p.y) < 520 * 520));
      for (let i = 0; i < n; i++) {
        let x, y;
        if (i < cands.length) { x = cands[i].x; y = cands[i].y; }
        else { const a = rand(0, Math.PI * 2), r = rand(60, 260); x = p.x + Math.cos(a) * r; y = p.y + Math.sin(a) * r; }
        g.zones.push(new Strike(pw, x, y));
      }
    },
  },
  chain: {
    fire(pw) {
      const g = pw.game, p = g.player, s = pw.stats;
      const first = g.nearestEnemy(p.x, p.y, s.range);
      if (!first) return;
      const hit = new Set();
      // Un salto del rayo: golpea a `e` y lo suma al recorrido.
      const jump = (path, e) => {
        hit.add(e.id); path.push([e.x, e.y]);
        hitEnemy(g, e, pw, s.damage);
        g.particles.emitElement(e.x, e.y, pw.def.element, 3, { speed: 120 });
      };
      const trunk = [[p.x, p.y]], n = Math.max(1, Math.round(s.count));
      jump(trunk, first);
      // con Rayo doble hay dos ramas que saltan por turnos desde el primer golpeado
      const paths = [trunk];
      if (s.traits.divide) paths[0] = [trunk[1]], paths.push([trunk[1]]);
      let live = paths.slice();
      for (let i = 1; i < n && live.length; i++) {
        const path = live[(i - 1) % live.length], [x, y] = path[path.length - 1];
        const next = g.nearestEnemy(x, y, s.jumpRange, hit);
        if (next) jump(path, next); else { live = live.filter((q) => q !== path); i--; }
      }
      const tr = s.traits.descarga;
      if (s.traits.divide) g.addLightning(trunk, pw);
      const ends = new Set();
      for (const path of paths) {
        if (path.length > 1) g.addLightning(path, pw, !tr); // la descarga ya dibuja el golpe de la punta
        ends.add(path[path.length - 1]);
      }
      // la descarga sale del último golpeado de cada rama
      if (tr) for (const [x, y] of ends) {
        splash(g, pw, x, y, tr.radius, s.damage * tr.dmg, { kb: 50 });
        if (!oneShot(g, pieceOf(pw, tr), x, y, { r: tr.radius, additive: true })) g.addRing(x, y, 8, tr.radius, pw.color, 0.25);
        g.particles.emitElement(x, y, pw.def.element, 6, { speed: 190 });
        g.audio.impact(pw.def.element);
      }
    },
  },
  nova: {
    fire(pw) {
      const g = pw.game;
      g.zones.push(new Nova(pw));
      g.particles.emitElement(g.player.x, g.player.y, pw.def.element, 10, { speed: 200 });
    },
  },
  beam: {
    fire(pw) {
      const g = pw.game, p = g.player;
      const t = g.nearestEnemy(p.x, p.y, pw.stats.range);
      const a = t ? Math.atan2(t.y - p.y, t.x - p.x) : Math.atan2(p.facing.y, p.facing.x);
      g.zones.push(new Beam(pw, a));
    },
  },
  wanderer: {
    fire(pw) {
      const g = pw.game;
      if (activeOf(g, Wanderer, pw) < Math.round(pw.stats.count)) g.zones.push(new Wanderer(pw));
    },
  },
  melee: {
    fire(pw) {
      const g = pw.game, p = g.player, s = pw.stats;
      // Apunta al enemigo más cercano (si hay uno a tiro); si no, hacia donde mirás.
      // Antes siempre iba hacia donde mirabas: al escapar de un enjambre el latigazo pegaba al aire.
      const near = g.nearestEnemy(p.x, p.y, s.radius * 1.6);
      const angle = near ? Math.atan2(near.y - p.y, near.x - p.x) : Math.atan2(p.facing.y, p.facing.x);
      const half = ((s.arc / 2) * Math.PI) / 180;
      g.grid.query(p.x, p.y, s.radius, (e) => {
        const dx = e.x - p.x, dy = e.y - p.y, d = Math.hypot(dx, dy) || 1;
        if (d > s.radius + e.size) return;
        let da = Math.atan2(dy, dx) - angle;
        while (da > Math.PI) da -= Math.PI * 2;
        while (da < -Math.PI) da += Math.PI * 2;
        if (Math.abs(da) <= half) hitEnemy(g, e, pw, s.damage, dx / d, dy / d, s.knockback || 0);
      });
      g.zones.push(new MeleeSlash(pw, angle));
      for (let i = 0; i < 6; i++) { const a = angle + rand(-half, half); g.particles.emitElement(p.x + Math.cos(a) * s.radius * 0.8, p.y + Math.sin(a) * s.radius * 0.8, pw.def.element, 1, { speed: 90, angle: a, arc: 0.5 }); }
    },
  },
  pool: {
    fire(pw) {
      const g = pw.game, p = g.player, s = pw.stats;
      if (activeOf(g, Pool, pw) >= Math.round(s.count)) return;
      let x = p.x, y = p.y;
      if (pw.def.target === 'enemy') {
        const cands = g.enemies.filter((e) => !e.dead && dist2(e.x, e.y, p.x, p.y) < 500 * 500);
        if (cands.length) { const e = cands[Math.floor(Math.random() * cands.length)]; x = e.x; y = e.y; }
        else { const a = rand(0, Math.PI * 2), r = rand(80, 250); x += Math.cos(a) * r; y += Math.sin(a) * r; }
      }
      g.zones.push(new Pool(pw, x, y));
    },
  },
  mine: {
    fire(pw) {
      const g = pw.game, p = g.player, s = pw.stats;
      if (activeOf(g, Mine, pw) >= Math.round(s.count)) return;
      g.zones.push(new Mine(pw, p.x + rand(-30, 30), p.y + rand(-30, 30)));
    },
  },
  orbit: {
    passive: true,
    update(pw, dt) {
      const g = pw.game, p = g.player, s = pw.stats;
      pw.angle += s.rotSpeed * dt;
      const n = Math.max(1, Math.round(s.count));
      pw.orbs.length = 0;
      for (let i = 0; i < n; i++) {
        const a = pw.angle + (i * Math.PI * 2) / n;
        const ox = p.x + Math.cos(a) * s.radius, oy = p.y + Math.sin(a) * s.radius;
        pw.orbs.push([ox, oy]);
        g.grid.query(ox, oy, s.size, (e) => {
          const r = e.size + s.size;
          if (dist2(ox, oy, e.x, e.y) > r * r) return;
          const last = pw.hitTimes.get(e.id) ?? -99;
          if (g.time - last < s.hitCd) return;
          pw.hitTimes.set(e.id, g.time);
          const dx = e.x - p.x, dy = e.y - p.y, d = Math.hypot(dx, dy) || 1;
          hitEnemy(g, e, pw, s.damage, dx / d, dy / d, s.knockback || 0);
        });
      }
      pw.emitT -= dt;
      if (pw.emitT <= 0 && g.particles.list.length < g.particles.max * 0.6) {
        pw.emitT = 0.08;
        const [ox, oy] = pw.orbs[Math.floor(Math.random() * pw.orbs.length)];
        g.particles.emitElement(ox, oy, pw.def.element, 1, { speed: 20, life: [0.2, 0.4] });
      }
      if (pw.hitTimes.size > 3000) pw.hitTimes.clear();
    },
  },
  aura: {
    passive: true,
    update(pw, dt) {
      const g = pw.game, p = g.player, s = pw.stats;
      pw.tick -= dt;
      pw.angle += dt * 0.6;
      const doHit = pw.tick <= 0;
      if (doHit) pw.tick = s.tick;
      g.grid.query(p.x, p.y, s.radius, (e) => {
        const r = s.radius + e.size * 0.5;
        const d2 = dist2(p.x, p.y, e.x, e.y);
        if (d2 > r * r) return;
        if (s.pull && !e.boss) {
          const d = Math.sqrt(d2) || 1;
          if (d > s.radius * 0.5) {
            e.x -= ((e.x - p.x) / d) * s.pull * dt;
            e.y -= ((e.y - p.y) / d) * s.pull * dt;
          }
        }
        if (doHit) hitEnemy(g, e, pw, s.damage);
      });
      pw.emitT -= dt;
      if (pw.emitT <= 0 && g.particles.list.length < g.particles.max * 0.6) {
        pw.emitT = 0.1;
        const a = rand(0, Math.PI * 2), d = rand(s.radius * 0.5, s.radius);
        g.particles.emitElement(p.x + Math.cos(a) * d, p.y + Math.sin(a) * d, pw.def.element, 1, { speed: 25, life: [0.4, 0.9] });
      }
    },
  },
};
