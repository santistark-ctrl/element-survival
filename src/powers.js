import { ELEMENTS, familyOf } from './data/elements.js';
import { CONFIG } from './config.js';
import { ITEMS } from './data/items.js';
import { SYNERGIES } from './data/synergies.js';
import { evolutionOf } from './data/evolutions.js';
import { skinOn, skinSheets } from './data/skins.js';
import { rand, dist2, shuffle } from './utils.js';
import { drawGlow, shade } from './sprites.js';
import { hitEnemy, splash, lineHit, hitFx, lay, pieceOf, isGround as groundPiece } from './pieces.js';
import { TRAITS } from './traits.js';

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
import { lookSprite, putAimed, novaSprite, slashSprite, oneShot, tileLine } from './fxsprites.js';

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
    this.els = SYNERGIES.find((s) => s.grants === def.id)?.elements || [def.element]; // de qué elementos está hecho
    this.fxN = 0;
    // las láminas de los aspectos y de las características se piden recién cuando tenés el poder
    ASSETS.need(def.id);
    for (const t of def.traits || []) if (t.de) ASSETS.need(t.de);
    this.wear(skinOn(game.save.data, def.id));
    this.recompute();
  }
  // Se pone un aspecto: cómo se llaman sus láminas y de qué color es su luz.
  wear(skin) {
    this.art = skin ? skinSheets(this.def.id, skin) : this.def.id;
    this.tone = skin && skin.color;
    this.sprites = {};
    ASSETS.need(this.art);
  }
  get element() { return ELEMENTS[this.def.element]; }
  get color() { return this.tone || this.element.color; }
  get maxLevel() { return this.def.maxLevel || 8; }
  // Dibujo del golpe: las sinergias alternan los de sus elementos.
  get imp() { return 'imp_' + this.els[this.fxN++ % this.els.length]; }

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
    this.on = {}; // lo que hace cada característica activa, por momento del poder (ver src/traits.js)
    const active = traitsAt(this.def, this.level), area = ps.areaMult * (bl ? 1 + CONFIG.altars.blessArea * bl : 1);
    for (const t of active) {
      const c = s.traits[t.id] = { ...t };
      if (c.radius) c.radius *= area;
      if (c.dur) c.dur *= ps.durationMult;
      const does = TRAITS[`${t.de || this.def.id}.${t.id}`];
      if (does) for (const ev in does) (this.on[ev] || (this.on[ev] = [])).push([does[ev], c]);
    }
    this.look = this.def.ultimate ? 1 : 1 + active.length; // el dibujo cambia con cada característica (un definitivo ya tiene el suyo)
    if (this.level >= this.maxLevel - 2) ASSETS.need(evolutionOf(this.def.id)?.result); // está cerca de evolucionar
    this.sprites = {}; // ver lookSprite
    this.stats = s;
  }

  // Avisa a las características que pasó algo: fire, hit, kill, tick, land, end, hurt.
  run(ev, a, b) {
    const l = this.on[ev];
    if (l) for (const [fn, tr] of l) fn(this.game, this, tr, a, b);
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
    this.vx = dx * s.speed; this.vy = dy * s.speed; this.side = opts.side ?? dx;
    this.size = opts.size ?? s.size;
    this.damage = opts.damage ?? s.damage;
    this.pierce = opts.pierce ?? (s.pierce || 0);
    this.life = opts.life ?? (s.range || 600) / s.speed;
    this.homing = !!pw.def.homing;
    this.kb = s.knockback || 0;
    this.isSplit = !!opts.isSplit;
    this.child = this.isSplit || !!opts.child; // salió de otra característica: no dispara las suyas
    this.range = this.life;
    this.hit = new Set();
    this.dead = false;
    this.color = pw.color;
    this.light = shade(pw.color, 0.5);
    this.visual = VISUAL[pw.def.element] || 'orb';
    this.spin = rand(0, Math.PI * 2); this.age = 0;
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
    if (pw.stats.traits.llamas && !this.isSplit) lay(g, pw, pw.stats.traits.llamas, this.x, this.y);
  }
  // Dibujo del golpe: el de su elemento (`imp_<elemento>`) o, si no existe, una chispa por código.
  impact(g) {
    if (g.effects.length >= 180) return;
    const ix = this.x, iy = this.y, col = this.light, sz = this.size, rot = this.spin;
    if (oneShot(g, this.power.imp, ix, iy, { k: 0.5 + sz / 18, angle: Math.atan2(this.vy, this.vx) })) return;
    g.addEffect({ dur: 0.16, additive: true, draw(ctx, k) {
      ctx.globalAlpha = 1 - k; ctx.strokeStyle = col; ctx.lineWidth = 2.5 * (1 - k) + 0.5; ctx.lineCap = 'round';
      ctx.beginPath();
      for (let i = 0; i < 4; i++) { const a = rot + i * 1.5708, c = Math.cos(a), s = Math.sin(a); ctx.moveTo(ix + c * sz * (0.8 + k * 1.6), iy + s * sz * (0.8 + k * 1.6)); ctx.lineTo(ix + c * sz * (1.8 + k * 3.4), iy + s * sz * (1.8 + k * 3.4)); }
      ctx.stroke(); ctx.globalAlpha = 1;
    } });
  }
  update(dt, g) {
    this.age += dt;
    this.boomT -= dt;
    const pw = this.power, own = !this.child;
    if (own && pw.on.fly) pw.run('fly', this, dt); // puede cambiar el rumbo o terminar el vuelo
    if (this.dead) return;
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
    if (this.life <= 0) { this.finish(); return; }
    const flags = this.power.stats.flags;
    g.grid.query(this.x, this.y, this.size, (e) => {
      if (this.dead || this.hit.has(e.id)) return;
      const r = e.size + this.size;
      if (dist2(this.x, this.y, e.x, e.y) > r * r) return;
      this.hit.add(e.id);
      const l = Math.hypot(this.vx, this.vy) || 1;
      hitEnemy(g, e, this.power, this.damage, this.vx / l, this.vy / l, this.kb);
      if (own && pw.on.hit) pw.run('hit', e, this);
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
      if (this.pierce <= 0) { this.finish(); return; }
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
  // Terminó: gastó los golpes o llegó al final. Una característica puede revivirlo (el que vuelve, el que se queda girando).
  finish() {
    this.dead = true;
    if (!this.child) this.power.run('end', this);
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
      putAimed(ctx, spr, ASSETS.frame(spr, this.spin / 12), spr.derecho ? 0 : ang, { k: s / this.power.def.base.size, left: (Math.abs(this.vx) < this.speed * 0.4 ? this.side : this.vx) < 0 }); // `derecho`: no gira con el rumbo
      ctx.restore();
      const o = this.moons, m = o && ASSETS.get('powers', o.spr); // lo que gira alrededor del proyectil
      if (m) o.at.forEach(([x, y], i) => { ctx.save(); ctx.translate(x, y); ASSETS.put(ctx, m, ASSETS.frame(m, this.spin / 12, i * 0.7), { k: o.k, glow: 0.4 }); ctx.restore(); });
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
  // `lum` en el sprite: cuánta luz tira (los de colores claros usan menos, para que no queden blancos).
  // Al nacer tira menos: cuando salen varios juntos del mismo punto, las luces se suman.
  drawGlow(ctx) { drawGlow(ctx, this.x, this.y, this.size * 3.2, this.color, (lookSprite(this.power)?.lum ?? 0.55) * Math.min(1, 0.15 + this.age * 4)); }
}

// ─── Zonas transitorias ────────────────────────────────────
// Lo que está por caer, `k` de 0 a 1: el círculo que avisa en el piso y el dibujo que baja hasta (x, y), en diagonal o `recto`.
export function fallMark(ctx, r, k, color, time) {
  ctx.strokeStyle = color; ctx.lineWidth = 2; ctx.globalAlpha = 0.75;
  ctx.setLineDash([8, 6]); ctx.lineDashOffset = -time * 60;
  ctx.beginPath(); ctx.arc(0, 0, r, 0, Math.PI * 2); ctx.stroke();
  ctx.setLineDash([]);
  ctx.globalAlpha = 0.35 * k; ctx.fillStyle = color;
  ctx.beginPath(); ctx.arc(0, 0, r * k, 0, Math.PI * 2); ctx.fill();
}
export function fallSprite(ctx, e, x, y, k, scale, time) {
  const q = 1 - k * k;
  ctx.save();
  ctx.translate(x + (e.recto ? 0 : 260 * q), y - 560 * q - e.fh * 0.25 * scale);
  ASSETS.put(ctx, e, ASSETS.frame(e, time), { k: scale });
  ctx.restore();
}
export class Strike {
  // `o` es para los que salen de una característica: { r, dmg, delay, plain, kb, spr (golpe), fall (lo que cae; 'igual': lo mismo que la primera vez), mark (aviso en el piso),
  // bare (sin aviso: cosas chicas que caen seguido), hit(e), land(z, g) }
  constructor(pw, x, y, o = null) {
    const s = pw.stats;
    this.power = pw; this.x = x; this.y = y; this.child = !!o; o = o || {};
    this.delay = o.delay ?? s.delay; this.t = this.delay;
    this.r = o.r || s.radius; this.dmg = o.dmg ?? 1; this.plain = !!o.plain; this.kb = o.kb ?? (s.knockback || 0);
    this.spr = o.spr || null; this.fall = o.fall || null; this.mark = o.mark || null; this.bare = !!o.bare; this.onHit = o.hit || null; this.onLand = o.land || null;
    this.dead = false; this.color = pw.color;
    const el = pw.def.element;
    this.style = (el === 'fuego' || el === 'lava') && s.delay >= 0.5 ? 'meteor'
      : (el === 'rayo' || el === 'luz' || el === 'energia') ? 'column'
      : (el === 'tierra' || el === 'hielo' || el === 'metal' || el === 'naturaleza' || el === 'arena') ? 'spikes' : 'blast';
  }
  update(dt, g) {
    this.t -= dt;
    if (this.t > 0) return;
    const pw = this.power, s = pw.stats, own = !this.child && pw.on.hit;
    g.grid.query(this.x, this.y, this.r, (e) => {
      const r = this.r + e.size;
      if (dist2(this.x, this.y, e.x, e.y) <= r * r) {
        const dx = e.x - this.x, dy = e.y - this.y, d = Math.hypot(dx, dy) || 1;
        hitEnemy(g, e, pw, s.damage * this.dmg, dx / d, dy / d, this.kb, this.plain);
        if (own) pw.run('hit', e, this);
        if (this.onHit) this.onHit(e);
      }
    });
    const el = pw.def.element, color = this.color, x = this.x, y = this.y, r = this.r, style = this.style;
    const spr = (this.spr && ASSETS.get('powers', this.spr)) || lookSprite(pw, '_golpe');
    const rico = pw.look > 1 || pw.def.evolved || spr?.onda; // estos dibujos ya traen su onda y su luz
    if (!spr || !(rico || this.child)) g.addRing(x, y, r * 0.3, r * 1.25, color, 0.35);
    g.particles.emitElement(x, y, el, this.child ? 7 : 14, { speed: 180, jitter: r * 0.3 });
    if (spr && oneShot(g, spr, x, y, { k: spr.r ? r / spr.r : r / pw.def.base.radius, glow: rico ? 0.15 : 0.35 })) {
      const big = rico ? 0.5 : 1;
      if (style === 'column') g.addEffect({ dur: 0.28, additive: true, draw(ctx, k) { drawGlow(ctx, x, y, r * 1.6, color, 0.8 * big * (1 - k)); } });
      else g.addEffect({ dur: 0.25, additive: true, draw(ctx, k) { drawGlow(ctx, x, y, r * 1.8, color, 0.6 * big * (1 - k)); } });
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
    g.shakeScreen(this.child ? 1 : style === 'meteor' ? 5 : 2);
    g.audio.impact(el);
    this.dead = true;
    if (!this.child) pw.run('land', this);
    else if (this.onLand) this.onLand(this, g);
  }
  draw(ctx, g) {
    const k = 1 - this.t / this.delay;
    if (k < 0) return;
    ctx.save();
    ctx.translate(this.x, this.y);
    const mark = this.mark && ASSETS.get('powers', this.mark);
    if (mark) { ctx.globalAlpha = Math.min(1, k * 4); ASSETS.put(ctx, mark, ASSETS.frame(mark, g.time), { k: (this.r / mark.r) * (0.7 + 0.3 * k), glow: 0.3 }); }
    else if (this.bare) { ctx.globalAlpha = 0.1 + 0.25 * k; ctx.fillStyle = '#000'; ctx.beginPath(); ctx.ellipse(0, 0, this.r * 0.5 * k, this.r * 0.25 * k, 0, 0, Math.PI * 2); ctx.fill(); }
    else fallMark(ctx, this.r, k, this.color, g.time);
    ctx.globalAlpha = 1;
    ctx.restore();
    const again = this.fall === 'igual', fall = !this.child || again ? lookSprite(this.power, '_cae') : this.fall && ASSETS.get('powers', this.fall);
    const q = again ? 1 - this.t / this.power.stats.delay : k;
    if (fall) { if (q >= 0) fallSprite(ctx, fall, this.x, this.y, q, this.r / (fall.r || this.power.def.base.radius), g.time); }
    else if (this.style === 'meteor' && !this.child && !lookSprite(this.power, '_golpe')) {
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
  // `o` es para las ondas que lanza una característica: { x, y, r, from, dur, delay, dmg, kb, plain, spr, back (se cierra), hit(e) }
  constructor(pw, o = null) {
    const p = o && o.x !== undefined ? o : pw.game.player, s = pw.stats;
    this.power = pw; this.x = p.x; this.y = p.y; this.child = !!o; o = o || {};
    this.t = -(o.delay || 0); this.dur = o.dur || s.duration; this.maxR = o.r || s.radius; this.from = o.from || 0; this.back = !!o.back;
    this.dmg = o.dmg ?? 1; this.kb = o.kb ?? (s.knockback || 0); this.plain = !!o.plain; this.spr = o.spr || null; this.onHit = o.hit || null;
    this.hit = new Set(); this.dead = false; this.color = pw.color;
  }
  get r() { const k = Math.max(0, Math.min(1, this.t / this.dur)); return this.back ? this.maxR * (1 - k) : this.from + (this.maxR - this.from) * k; }
  update(dt, g) {
    this.t += dt;
    if (this.t < 0) return;
    const pw = this.power, r = this.r, s = pw.stats, own = !this.child && pw.on.hit;
    g.grid.query(this.x, this.y, this.back ? this.maxR : r, (e) => {
      if (this.hit.has(e.id)) return;
      const d2 = dist2(this.x, this.y, e.x, e.y), rr = r + e.size;
      if (this.back ? Math.sqrt(d2) < r - e.size || Math.sqrt(d2) > this.maxR + e.size : d2 > rr * rr) return;
      this.hit.add(e.id);
      const dx = e.x - this.x, dy = e.y - this.y, d = Math.hypot(dx, dy) || 1;
      hitEnemy(g, e, pw, s.damage * this.dmg, dx / d, dy / d, this.kb, this.plain);
      if (own) pw.run('hit', e, this);
      if (this.onHit) this.onHit(e, g);
    });
    if (g.particles.list.length < g.particles.max * 0.7) {
      for (let i = 0; i < (this.child ? 1 : 3); i++) { const a = rand(0, Math.PI * 2); g.particles.emitElement(this.x + Math.cos(a) * r, this.y + Math.sin(a) * r, pw.def.element, 1, { speed: 60, angle: a, arc: 0.4 }); }
    }
    if (this.t >= this.dur) { this.dead = true; if (!this.child) pw.run('end', this); }
  }
  draw(ctx, g) {
    if (this.t < 0) return;
    const r = this.r, k = r / this.maxR;
    if (novaSprite(ctx, (this.spr && ASSETS.get('powers', this.spr)) || lookSprite(this.power), this.x, this.y, this.maxR, k, g.time, this.color)) return;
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
  // `o` es para los haces que salen de una característica: { spr, dmg, range, width, dur, plain, step(haz, dt, g) }.
  // `step` lo ubica en cada cuadro; con `off` en true ese cuadro ni pega ni se ve.
  constructor(pw, angle, o = null) {
    const p = pw.game.player, s = pw.stats;
    this.power = pw; this.angle = angle; this.child = !!o; this.o = o = o || {};
    this.x = p.x; this.y = p.y; this.spr = o.spr || null; this.dmg = o.dmg ?? 1; this.plain = !!o.plain;
    this.t = o.dur || s.duration; this.dur = this.t; this.tick = 0;
    this.dead = false; this.off = false; this.color = pw.color;
  }
  get range() { return this.o.range || this.power.stats.range; }
  get width() { return this.o.width || this.power.stats.width; }
  update(dt, g) {
    const p = g.player, pw = this.power, s = pw.stats, range = this.range, width = this.width;
    this.t -= dt; this.tick -= dt;
    if (this.o.step) this.o.step(this, dt, g);
    else {
      this.x = p.x; this.y = p.y;
      const tgt = g.nearestEnemy(p.x, p.y, range);
      if (tgt) {
        const ta = Math.atan2(tgt.y - p.y, tgt.x - p.x);
        let da = ta - this.angle;
        while (da > Math.PI) da -= Math.PI * 2;
        while (da < -Math.PI) da += Math.PI * 2;
        this.angle += Math.sign(da) * Math.min(Math.abs(da), 2.5 * dt);
      }
    }
    if (this.tick <= 0 && !this.off) {
      this.tick = s.tick;
      const own = !this.child && pw.on.hit;
      lineHit(g, this.x, this.y, this.angle, range, width, (e, proj) => { hitEnemy(g, e, pw, s.damage * this.dmg, 0, 0, 0, this.plain); if (own) { this.proj = proj; pw.run('hit', e, this); } });
      if (g.particles.list.length < g.particles.max * 0.7) {
        const d = rand(20, range);
        g.particles.emitElement(this.x + Math.cos(this.angle) * d, this.y + Math.sin(this.angle) * d, pw.def.element, this.child ? 1 : 2, { speed: 40 });
      }
    }
    if (!this.child && pw.on.tick) pw.run('tick', dt, this);
    if (this.t <= 0) { this.dead = true; if (!this.child) pw.run('end', this); }
  }
  draw(ctx, g) {
    if (this.off) return;
    const p = this.child ? this : g.player, range = this.range, width = this.width, def = this.power.def;
    const fade = Math.max(0, Math.min(1, this.t / 0.2, (this.dur - this.t) / 0.12 + 0.2));
    const flick = 1 + Math.sin(g.time * 40) * 0.12;
    ctx.save();
    ctx.translate(p.x, p.y); ctx.rotate(this.angle);
    const own = this.spr && ASSETS.get('powers', this.spr), spr = own || lookSprite(this.power), tip = lookSprite(this.power, '_punta');
    if (spr) {
      const k = (own && own.ancho ? width / own.ancho : width / def.base.width) * (0.85 + 0.15 * flick);
      ctx.globalAlpha = 0.06 * fade; ctx.fillStyle = this.color;
      ctx.fillRect(0, -width * 0.8 * flick, range, width * 1.6 * flick);
      ctx.globalAlpha = 0.95 * fade;
      ctx.scale(1, 0.4 + 0.6 * fade);
      const gap = this.child ? 0 : 14;
      ctx.translate(gap, 0);
      tileLine(ctx, spr, range - gap, ASSETS.frame(spr, g.time), k);
      const kt = width / def.base.width;
      if (tip) for (const [d, sc] of [[4, 0.6], [range - gap, 1]]) { ctx.save(); ctx.translate(d, 0); ASSETS.put(ctx, tip, ASSETS.frame(tip, g.time), { k: kt * sc, glow: 0.3 }); ctx.restore(); }
      ctx.restore();
      ctx.globalAlpha = 1;
      drawGlow(ctx, p.x + Math.cos(this.angle) * range, p.y + Math.sin(this.angle) * range, width * 1.5, this.color, 0.5 * fade);
      return;
    }
    ctx.globalAlpha = 0.28 * fade; ctx.fillStyle = this.color;
    ctx.fillRect(0, -width * 0.8 * flick, range, width * 1.6 * flick);
    ctx.globalAlpha = 0.6 * fade;
    ctx.fillRect(0, -width / 2, range, width);
    ctx.globalAlpha = 0.95 * fade; ctx.fillStyle = hl(this.color, 0.7);
    ctx.fillRect(0, -width / 6 * flick, range, width / 3 * flick);
    ctx.restore();
    ctx.globalAlpha = 1;
    drawGlow(ctx, p.x + Math.cos(this.angle) * range, p.y + Math.sin(this.angle) * range, width * 1.5, this.color, 0.7 * fade);
    drawGlow(ctx, p.x, p.y, width * 1.2, this.color, 0.6 * fade);
  }
}

// Un tornado solo levanta a los livianos: ni jefes, ni élites, ni enemigos grandes, ni bombas ya encendidas.
export const canLift = (e) => !e.dead && !e.air && !e.boss && !e.elite && e.size <= 22 && !(e.fuseT > 0);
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
  // `o` es para los que salen de otro (el tornado que se parte, la cría de sanguijuelas): { x, y, a, dur, size, dmg }
  constructor(pw, o = null) {
    const p = o || pw.game.player;
    this.power = pw; this.x = p.x; this.y = p.y;
    this.a = o ? o.a : rand(0, Math.PI * 2);
    this.child = !!o; this.k = o ? o.size : 1; this.dmg = o ? o.dmg : 1;
    this.t = o ? o.dur : pw.stats.duration; this.dur = this.t; this.tick = 0; this.turn = o ? 0.7 : 0; this.spin = 0;
    this.liftT = 0.3; this.pace = 1; // `pace`: cuánto de su velocidad usa (0 si está prendido a alguien)
    this.face = this.a; // hacia dónde mira el dibujo: gira de a poco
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
    const pw = this.power, own = !this.child, da = this.a - this.face;
    this.face += Math.atan2(Math.sin(da), Math.cos(da)) * Math.min(1, dt * 7);
    if (own && pw.on.tick) pw.run('tick', dt, this);
    this.x += Math.cos(this.a) * s.speed * this.pace * dt;
    this.y += Math.sin(this.a) * s.speed * this.pace * dt;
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
          if (own && pw.on.hit) pw.run('hit', e, this);
          if (grab && canLift(e)) { grab--; lift(e, this, up); }
        }
      });
      if (g.particles.list.length < g.particles.max * 0.7) g.particles.emitElement(this.x, this.y, this.power.def.element, 2, { speed: 80, jitter: R * 0.6 });
    }
    if (this.t > 0) return;
    this.dead = true;
    if (own) pw.run('end', this);
    const tr = s.traits.parte;
    if (!tr || this.child) return;
    for (const d of [-1, 1]) g.zones.push(new Wanderer(this.power, { x: this.x, y: this.y, a: this.a + d * 1.3, dur: tr.dur, size: tr.size, dmg: tr.dmg }));
    if (!oneShot(g, pieceOf(this.power, tr), this.x, this.y, { r: R })) g.addRing(this.x, this.y, R * 0.4, R * 1.4, this.color, 0.35);
  }
  draw(ctx) {
    const R = this.radius;
    const bang = !this.child && this.power.on.end; // la que termina con un estallido no se apaga antes
    const fade = Math.max(0, Math.min(1, bang ? 1 : this.t / 0.4, (this.dur - this.t) / (this.child ? 0.15 : 0.4)));
    const spr = lookSprite(this.power);
    if (spr) {
      ctx.globalAlpha = 0.1 * fade; ctx.fillStyle = this.color;
      ctx.beginPath(); ctx.arc(this.x, this.y, R, 0, Math.PI * 2); ctx.fill();
      ctx.save(); ctx.translate(this.x, this.y); ctx.globalAlpha = 0.92 * fade;
      if (spr.rumbo) ctx.rotate(this.face);
      ASSETS.put(ctx, spr, ASSETS.frame(spr, this.dur - this.t), { k: R / this.power.def.base.radius, glow: spr.halo || 0.25 });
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

export const SLASH = 0.26; // lo que dura un golpe en arco
export class MeleeSlash {
  constructor(pw, angle, k = 1) {
    this.power = pw; this.angle = angle; this.t = this.dur = SLASH; this.k = k;
    this.dead = false; this.color = pw.color;
    const p = pw.game.player; this.x = p.x; this.y = p.y;
  }
  update(dt) { this.t -= dt; if (this.t <= 0) this.dead = true; }
  draw(ctx, g) {
    const p = g.player, s = this.power.stats;
    const k = this.t / this.dur;
    const spr = lookSprite(this.power), R = s.radius * this.k;
    if (spr) { slashSprite(ctx, spr, p.x, p.y, 1 - k, this.angle, R / this.power.def.base.radius); return; }
    const half = ((s.arc / 2) * Math.PI) / 180;
    const sweep = (1 - k) * 2 - 1; // -1..1: el borde blanco barre el arco
    ctx.save();
    ctx.translate(p.x, p.y);
    ctx.globalAlpha = 0.45 * k; ctx.fillStyle = this.color;
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, R, this.angle - half, this.angle + half); ctx.closePath(); ctx.fill();
    for (let i = 0; i < 3; i++) {
      ctx.globalAlpha = (0.9 - i * 0.25) * k; ctx.strokeStyle = i === 0 ? hl(this.color, 0.65) : this.color; ctx.lineWidth = 4 - i;
      ctx.beginPath(); ctx.arc(0, 0, R * (0.95 - i * 0.12), this.angle - half, this.angle + half * Math.min(1, sweep + 1)); ctx.stroke();
    }
    ctx.restore();
    ctx.globalAlpha = 1;
  }
}

// Un golpe en arco. `o` es para los que salen de una característica: { dmg, k (tamaño), kb }
export function slash(pw, angle, o = null) {
  const g = pw.game, p = g.player, s = pw.stats, own = !o && pw.on.hit, { dmg = 1, k = 1, kb = s.knockback || 0 } = o || {};
  const half = ((s.arc / 2) * Math.PI) / 180, R = s.radius * k;
  g.grid.query(p.x, p.y, R, (e) => {
    const dx = e.x - p.x, dy = e.y - p.y, d = Math.hypot(dx, dy) || 1;
    if (d > R + e.size) return;
    let da = Math.atan2(dy, dx) - angle;
    while (da > Math.PI) da -= Math.PI * 2;
    while (da < -Math.PI) da += Math.PI * 2;
    if (Math.abs(da) > half) return;
    hitEnemy(g, e, pw, s.damage * dmg, dx / d, dy / d, kb);
    hitFx(g, pw, e, angle + da);
    if (own) pw.run('hit', e, angle);
  });
  g.zones.push(new MeleeSlash(pw, angle, k));
  for (let i = 0; i < 6; i++) { const a = angle + rand(-half, half); g.particles.emitElement(p.x + Math.cos(a) * R * 0.8, p.y + Math.sin(a) * R * 0.8, pw.def.element, 1, { speed: 90, angle: a, arc: 0.5 }); }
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
    const pw = this.power, s = pw.stats;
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
      if (doHit) { hitEnemy(g, e, this.power, s.damage); if (pw.on.hit) pw.run('hit', e, this); }
    });
    if (pw.on.tick) pw.run('tick', dt, this);
    if (doHit && g.particles.list.length < g.particles.max * 0.6) {
      const a = rand(0, Math.PI * 2), d = rand(0, s.radius * 0.9);
      g.particles.emitElement(this.x + Math.cos(a) * d, this.y + Math.sin(a) * d, this.power.def.element, 1, { speed: 25 });
    }
    if (this.t <= 0) { this.dead = true; pw.run('end', this); }
  }
  draw(ctx) {
    const s = this.power.stats, r = s.radius;
    const fade = Math.min(1, this.t / 0.5, (this.dur - this.t) / 0.3 + 0.2);
    ctx.save();
    ctx.translate(this.x, this.y);
    const grow = Math.min(1, (this.dur - this.t) / 0.25);
    const rr = r * (0.6 + 0.4 * grow) * 1.12;
    const spr = lookSprite(this.power);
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

export class Mine {
  // `o` es para las que salen de una característica: { k (tamaño), dmg, arm (cuánto tarda en armarse), spr }
  constructor(pw, x, y, o = null) {
    this.power = pw; this.x = x; this.y = y; this.child = !!o; o = o || {}; this.k = o.k || 1; this.dmg = o.dmg ?? 1; this.wait = o.arm || 0.4; this.spr = o.spr || null;
    this.arm = this.wait; this.spin = rand(0, 6);
    this.dead = false; this.color = pw.color;
  }
  update(dt, g) {
    const pw = this.power, s = pw.stats, R = s.radius * this.k, blast = s.blast * this.k;
    this.arm -= dt; this.spin += dt * 2;
    if (this.arm > 0) return;
    if (!this.child && pw.on.tick) pw.run('tick', dt, this);
    let triggered = false;
    g.grid.query(this.x, this.y, R, (e) => {
      const r = R + e.size;
      if (dist2(this.x, this.y, e.x, e.y) <= r * r) triggered = true;
    });
    if (!triggered) return;
    splash(g, pw, this.x, this.y, blast, s.damage * this.dmg, { kb: s.knockback || 0, plain: false });
    g.addRing(this.x, this.y, 8, blast, this.color, 0.35);
    g.particles.emitElement(this.x, this.y, pw.def.element, this.child ? 8 : 16, { speed: 200 });
    const x = this.x, y = this.y, color = this.color, dark = shade(this.color, -0.4), spr = lookSprite(pw, '_golpe');
    if (!spr || !oneShot(g, spr, x, y, { k: blast / pw.def.base.blast })) g.addEffect({ dur: 0.45, draw(ctx, k) {
      const h = k < 0.3 ? k / 0.3 : 1 - (k - 0.3) / 0.7;
      for (let i = 0; i < 8; i++) {
        const a = (i / 8) * Math.PI * 2 + 0.3;
        const len = blast * 0.9 * h;
        ctx.strokeStyle = i % 2 ? color : dark; ctx.lineWidth = 4; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + Math.cos(a + 0.4) * len * 0.6, y + Math.sin(a + 0.4) * len * 0.6, x + Math.cos(a) * len, y + Math.sin(a) * len); ctx.stroke();
      }
    } });
    g.audio.impact(pw.def.element);
    this.dead = true;
    if (!this.child) pw.run('land', this);
  }
  draw(ctx) {
    const s = this.power.stats, ready = Math.max(0.6, Math.min(1, 1 - (this.arm / this.wait) * 0.4));
    const spr = (this.spr && ASSETS.get('powers', this.spr)) || lookSprite(this.power);
    if (spr) {
      const k = (s.radius / this.power.def.base.radius) * this.k * ready;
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

// Zonas que se dibujan en el piso, debajo de todo lo demás.
export const isGround = (z) => z instanceof Pool || z instanceof Mine || groundPiece(z);

// ─── Comportamientos por tipo ──────────────────────────────
export function activeOf(g, cls, pw) { let n = 0; for (const z of g.zones) if (z instanceof cls && z.power === pw && !z.child) n++; return n; }

// Golpe de algo que gira alrededor tuyo o de otra cosa: a cada enemigo le pega como mucho una vez cada `cd` segundos.
export function orbHit(pw, x, y, { size = pw.stats.size, dmg = 1, times = pw.hitTimes, cd = pw.stats.hitCd, plain = false, cb = null } = {}) {
  const g = pw.game, p = g.player, s = pw.stats;
  g.grid.query(x, y, size, (e) => {
    const r = e.size + size;
    if (dist2(x, y, e.x, e.y) > r * r || g.time - (times.get(e.id) ?? -99) < cd) return;
    times.set(e.id, g.time);
    const dx = e.x - p.x, dy = e.y - p.y, d = Math.hypot(dx, dy) || 1;
    hitEnemy(g, e, pw, s.damage * dmg, dx / d, dy / d, s.knockback || 0, plain);
    hitFx(g, pw, e, Math.atan2(e.y - y, e.x - x));
    if (cb) cb(e);
  });
}

const KINDS = {
  projectile: {
    fire(pw) {
      const p = pw.game.player;
      const dirs = aimDirs(pw), side = dirs.reduce((sum, d) => sum + d[0], 0); // los de una misma tanda miran para el mismo lado
      for (const [dx, dy] of dirs) pw.game.projectiles.push(new Projectile(pw, p.x + dx * 12, p.y + dy * 12, dx, dy, { side }));
      pw.run('fire');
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
      pw.run('fire');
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
        hitEnemy(g, e, pw, s.damage * (pw.on.jump ? pw.gain : 1));
        if (pw.on.jump) pw.run('jump', e, hit.size);
        g.particles.emitElement(e.x, e.y, pw.def.element, 3, { speed: 120 });
      };
      pw.gain = 1; // lo que sube el golpe con cada salto, si alguna característica lo cambia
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
      const fork = s.traits.divide ? g.addLightning(trunk, pw) : 0, ends = new Map(); // la punta de cada rama y cuándo llega el dibujo
      for (const path of paths) ends.set(path[path.length - 1], path.length > 1 ? g.addLightning(path, pw, !tr, fork) : fork); // la descarga ya dibuja el golpe de la punta
      // la descarga sale del último golpeado de cada rama
      if (tr) for (const [[x, y], wait] of ends) {
        splash(g, pw, x, y, tr.radius, s.damage * tr.dmg, { kb: 50 });
        if (!oneShot(g, pieceOf(pw, tr), x, y, { r: tr.radius, additive: true, wait })) g.addRing(x, y, 8, tr.radius, pw.color, 0.25);
        g.particles.emitElement(x, y, pw.def.element, 6, { speed: 190 });
        g.audio.impact(pw.def.element);
      }
      pw.run('end', trunk);
    },
  },
  nova: {
    fire(pw) {
      const g = pw.game;
      g.zones.push(new Nova(pw));
      pw.run('fire');
      g.particles.emitElement(g.player.x, g.player.y, pw.def.element, 10, { speed: 200 });
    },
  },
  beam: {
    fire(pw) {
      const g = pw.game, p = g.player;
      const t = g.nearestEnemy(p.x, p.y, pw.stats.range);
      const a = t ? Math.atan2(t.y - p.y, t.x - p.x) : Math.atan2(p.facing.y, p.facing.x);
      const b = new Beam(pw, a);
      g.zones.push(b);
      pw.run('fire', b);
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
      slash(pw, angle);
      pw.run('fire', angle);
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
      pw.reach = pw.force = 1; // estiran la órbita y suben el golpe por un momento (ver la embestida del escudo)
      if (pw.on.tick) pw.run('tick', dt);
      const n = Math.max(1, Math.round(s.count)), R = s.radius * pw.reach;
      pw.orbs.length = 0;
      for (let i = 0; i < n; i++) {
        const a = pw.angle + (i * Math.PI * 2) / n;
        if (pw.away && pw.away.i === i) { pw.orbs.push([pw.away.x, pw.away.y]); continue; } // salió disparada y la mueve su característica
        const ox = p.x + Math.cos(a) * R, oy = p.y + Math.sin(a) * R;
        pw.orbs.push([ox, oy]);
        orbHit(pw, ox, oy, { dmg: pw.force, cb: pw.on.hit ? (e) => pw.run('hit', e, i) : null });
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
      if (pw.on.tick) pw.run('tick', dt);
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
        if (doHit) { hitEnemy(g, e, pw, s.damage); if (pw.on.hit) pw.run('hit', e); }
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
