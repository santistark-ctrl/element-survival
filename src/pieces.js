// Piezas que comparten los poderes y sus características: el golpe a un enemigo, las explosiones,
// las zonas del piso y los proyectiles chicos. Lo que hace cada característica está en src/traits.js.
import { ELEMENT_INTERACTIONS, familyOf } from './data/elements.js';
import { rand, dist2 } from './utils.js';
import { damageEnemy, applyStatus } from './enemies.js';
import { drawGlow, shade } from './sprites.js';
import { ASSETS } from './assets.js';
import { poolTexture } from './fxtex.js';
import { powerSprite, putAimed, ringSprites, oneShot, tileLine, lineSprite } from './fxsprites.js';

const TAU = Math.PI * 2;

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
  if (enemy.dead) { if (power.on && power.on.kill) power.run('kill', enemy, plain); return; }
  const st = plain ? null : power.stats.status;
  if (st) for (const k in st) applyStatus(enemy, k, st[k]);
  if (st && st.poison && game.player.stats.flags.poisonSlow) applyStatus(enemy, 'slow', { factor: 0.6, dur: st.poison.dur });
  if (el === 'hielo' && enemy.status.wet) {
    applyStatus(enemy, 'stun', { dur: ELEMENT_INTERACTIONS.hieloFreezeOnWet });
    delete enemy.status.wet;
  }
  if (kb > 0 && !enemy.boss) { enemy.kx += kbx * kb; enemy.ky += kby * kb; }
}

// Daño en área alrededor de un punto. `skip` es el enemigo que ya recibió el golpe directo; `cb` se llama por cada golpeado.
export function splash(g, pw, x, y, r, dmg, { skip = null, kb = 0, plain = true, cb = null } = {}) {
  g.grid.query(x, y, r, (e) => {
    if (e === skip) return;
    const rr = r + e.size, d2 = dist2(x, y, e.x, e.y);
    if (d2 > rr * rr) return;
    const d = Math.sqrt(d2) || 1;
    hitEnemy(g, e, pw, dmg, (e.x - x) / d, (e.y - y) / d, kb, plain);
    if (cb) cb(e);
  });
}

// Llama a `cb(enemigo, distancia)` por cada uno que toca un tramo ancho (haces, grietas, arcos).
export function lineHit(g, x, y, a, len, w, cb) {
  const cx = Math.cos(a), cy = Math.sin(a), half = len / 2;
  g.grid.query(x + cx * half, y + cy * half, half + w, (e) => {
    const dx = e.x - x, dy = e.y - y, proj = dx * cx + dy * cy;
    if (proj < -e.size || proj > len + e.size) return;
    if (Math.abs(dx * cy - dy * cx) <= w / 2 + e.size) cb(e, proj);
  });
}

// Hasta `n` enemigos dentro de `r`, del más cercano al más lejano. `ok` filtra.
export function near(g, x, y, r, n = 1, ok = null) {
  const out = [];
  g.grid.query(x, y, r, (e) => { const d = dist2(x, y, e.x, e.y); if (d <= (r + e.size) * (r + e.size) && (!ok || ok(e))) out.push([d, e]); });
  return out.sort((a, b) => a[0] - b[0]).slice(0, n).map((q) => q[1]);
}

// Sprite de una característica: `<poder>_<característica>`. Las evoluciones usan el del poder del que salen (`de`),
// y un aspecto puede traer el suyo.
export function pieceOf(pw, tr, suf = '') {
  const own = !tr.de && pw.art !== pw.def.id && `${pw.art}_${tr.id}${suf}`;
  return own && powerSprite(own) ? own : `${tr.de || pw.def.id}_${tr.id}${suf}`;
}

// Explosión chica: daña alrededor, con su dibujo, chispas y sonido.
export function boom(g, pw, x, y, r, dmg, { spr = null, kb = 0, skip = null, status = false, low = false, mid = true, glow = 0.15, cb = null, n = 6 } = {}) {
  splash(g, pw, x, y, r, dmg, { skip, kb, plain: !status, cb });
  if (!spr || !oneShot(g, spr, x, y, { r, low, mid: mid && !low, glow })) g.addRing(x, y, r * 0.2, r, pw.color, 0.25);
  g.particles.emitElement(x, y, pw.def.element, n, { speed: 150 });
  g.audio.impact(pw.def.element);
}

// Golpe visible de los poderes que no lanzan proyectiles (`imp_<elemento>`), sin llenar la pantalla.
export function hitFx(g, pw, e, a, k = 0.9) {
  if (g.effects.length > 110 || g.time - (pw.fxT || 0) < 0.035) return;
  pw.fxT = g.time;
  oneShot(g, pw.imp, e.x - Math.cos(a) * e.size * 0.4, e.y - Math.sin(a) * e.size * 0.4, { k, angle: a });
}

// ─── Tiempo ────────────────────────────────────────────────
class Later {
  constructor(t, fn) { this.t = t; this.fn = fn; this.dead = false; }
  update(dt, g) { this.t -= dt; if (this.t <= 0) { this.dead = true; this.fn(g); } }
  draw() {}
}
export function later(g, t, fn) { g.zones.push(new Later(t, fn)); }

// Corre `step(g, dt, t)` en cada cuadro durante `dur` segundos.
class During {
  constructor(dur, step) { this.t = 0; this.dur = dur; this.step = step; this.dead = false; }
  update(dt, g) { this.t += dt; this.step(g, dt, this.t); if (this.t >= this.dur) this.dead = true; }
  draw() {}
}
export function during(g, dur, step) { g.zones.push(new During(dur, step)); }

// true cada `tr.every` segundos. El reloj se guarda en `o`: el poder, o el tornado, charco o haz que lo lleva.
export function every(o, tr, dt, first = 0.5) {
  const c = o.clocks || (o.clocks = {});
  c[tr.id] = (c[tr.id] ?? tr.every * first) - dt;
  if (c[tr.id] > 0) return false;
  c[tr.id] += tr.every;
  return true;
}

// `fn` se cumple si el enemigo muere antes de `dur` segundos, lo mate quien lo mate (ver killEnemy).
export function onDeath(g, e, key, dur, fn) { (e.marks || (e.marks = new Map())).set(key, { until: g.time + dur, fn }); }

// ─── Zonas del piso ────────────────────────────────────────
// Mancha que lastima cada tanto a los que la pisan. `o`: { id, spr, radius, dmg, tick, dur, status, kb, glow, tick0,
// once (el dibujo corre una sola vez en vez de repetirse), high (va arriba de los enemigos: vapor, estatuas), hit(e), step, end }
export class Patch {
  constructor(pw, x, y, o) {
    this.power = pw; this.id = o.id; this.spr = o.spr; this.x = x; this.y = y; this.r = o.radius; this.dmg = o.dmg; this.every = o.tick || 0.5;
    this.t = this.dur = o.dur; this.tick = o.tick0 ?? this.every; this.spin = rand(0, 6); this.plain = !o.status; this.kb = o.kb || 0;
    this.glow = o.glow ?? 0.12; this.step = o.step || null; this.end = o.end || null; this.born = o.born || 0.2; this.style = o.style || 'lava'; this.once = !!o.once;
    this.high = !!o.high; this.onHit = o.hit || null; this.dead = false; this.color = pw.color;
  }
  update(dt, g) {
    this.t -= dt; this.tick -= dt; this.spin += dt;
    if (this.tick <= 0) { this.tick += this.every; if (this.dmg) splash(g, this.power, this.x, this.y, this.r * 0.85, this.power.stats.damage * this.dmg, { plain: this.plain, kb: this.kb, cb: this.onHit }); }
    if (this.step) this.step(this, dt, g);
    if (this.t <= 0) { this.dead = true; if (this.end) this.end(this, g); }
  }
  draw(ctx) {
    const k = Math.min(1, (this.dur - this.t) / this.born), fade = Math.max(0, Math.min(1, this.t / 0.4)), r = this.r * (0.5 + 0.5 * k);
    const spr = powerSprite(this.spr);
    ctx.save();
    ctx.translate(this.x, this.y); ctx.globalAlpha = 0.95 * fade;
    if (spr) ASSETS.put(ctx, spr, this.once ? Math.min(spr.frames - 1, Math.floor((1 - this.t / this.dur) * spr.frames)) : ASSETS.frame(spr, this.spin), { k: r / spr.r, glow: 0.1 });
    else ctx.drawImage(poolTexture(this.color, this.style), -r, -r, r * 2, r * 2);
    ctx.restore(); ctx.globalAlpha = 1;
  }
}

// Deja una mancha en el piso. Si ya hay una igual casi en el mismo lugar la reaviva en vez de sumar otra,
// y si ya están todas las permitidas (`tr.max`) la más vieja se apaga.
export function lay(g, pw, tr, x, y, o = {}) {
  let n = 0, old = null;
  for (const z of g.zones) {
    if (!(z instanceof Patch) || z.power !== pw || z.id !== tr.id || z.dead) continue;
    if (dist2(z.x, z.y, x, y) < z.r * z.r * (o.gap ?? 0.6)) { z.t = Math.max(z.t, z.dur - 0.3); return z; }
    if (z.t <= 0.3) continue; // ya se está apagando
    n++;
    if (!old || z.t < old.t) old = z;
  }
  if (n >= (tr.max || 6)) { old.t = Math.min(old.t, 0.3); old.end = null; }
  const z = new Patch(pw, x, y, { spr: pieceOf(pw, tr), ...tr, ...o });
  g.zones.push(z);
  return z;
}

// Tira en el piso: lava por donde pasó el haz, una grieta abierta. `o`: { spr, len, w, dmg, tick, dur, status, pull, end, open, hit(e) }
export class Strip {
  constructor(pw, x, y, a, o) {
    this.power = pw; this.x = x; this.y = y; this.a = a; this.len = o.len; this.w = o.w; this.spr = o.spr; this.dmg = o.dmg || 0; this.every = o.tick || 0.4;
    this.t = this.dur = o.dur; this.tick = 0.1; this.plain = !o.status; this.pull = o.pull || 0; this.end = o.end || null; this.open = o.open ?? 0.25; this.onHit = o.hit || null;
    this.dead = false; this.color = pw.color; this.time = rand(0, 3);
  }
  update(dt, g) {
    this.t -= dt; this.tick -= dt; this.time += dt;
    const hit = this.tick <= 0 && this.dmg;
    if (this.tick <= 0) this.tick += this.every;
    if (this.pull) {
      const nx = -Math.sin(this.a), ny = Math.cos(this.a);
      lineHit(g, this.x, this.y, this.a, this.len, this.w + 130, (e) => {
        if (e.boss) return;
        const side = (e.x - this.x) * nx + (e.y - this.y) * ny, m = Math.sign(side) * Math.min(Math.abs(side), this.pull * dt);
        e.x -= nx * m; e.y -= ny * m;
      });
    }
    if (hit) lineHit(g, this.x, this.y, this.a, this.len, this.w, (e) => { hitEnemy(g, e, this.power, this.power.stats.damage * this.dmg, 0, 0, 0, this.plain); if (this.onHit) this.onHit(e); });
    if (this.t <= 0) { this.dead = true; if (this.end) this.end(this, g); }
  }
  draw(ctx) {
    const spr = powerSprite(this.spr), k = Math.min(1, (this.dur - this.t) / this.open), fade = Math.max(0, Math.min(1, this.t / 0.3));
    ctx.save(); ctx.translate(this.x, this.y); ctx.rotate(this.a); ctx.globalAlpha = 0.95 * fade;
    ctx.scale(1, k * (0.3 + 0.7 * fade));
    if (spr) tileLine(ctx, spr, this.len, ASSETS.frame(spr, this.time), this.w / (spr.ancho || spr.fh));
    else { ctx.fillStyle = shade(this.color, -0.4); ctx.fillRect(0, -this.w / 2, this.len, this.w); ctx.fillStyle = this.color; ctx.fillRect(0, -this.w / 4, this.len, this.w / 2); }
    ctx.restore(); ctx.globalAlpha = 1;
  }
}

// Corona de cosas clavadas en el piso (picos de hielo): lastima a los que tocan el borde.
export class RingZone {
  constructor(pw, x, y, o) {
    this.power = pw; this.x = x; this.y = y; this.r = o.r; this.band = o.band || 22; this.spr = o.spr; this.dmg = o.dmg; this.every = o.tick || 0.5;
    this.t = this.dur = o.dur; this.tick = 0.1; this.plain = !o.status; this.dead = false; this.color = pw.color; this.rot = rand(0, 6); this.onHit = o.hit || null;
  }
  update(dt, g) {
    this.t -= dt; this.tick -= dt;
    if (this.tick <= 0) {
      this.tick += this.every;
      g.grid.query(this.x, this.y, this.r + this.band, (e) => {
        const d = Math.hypot(e.x - this.x, e.y - this.y);
        if (Math.abs(d - this.r) > this.band + e.size) return;
        hitEnemy(g, e, this.power, this.power.stats.damage * this.dmg, 0, 0, 0, this.plain);
        if (this.onHit) this.onHit(e);
      });
    }
    if (this.t <= 0) this.dead = true;
  }
  draw(ctx) {
    const spr = powerSprite(this.spr), k = Math.min(1, (this.dur - this.t) / 0.2), fade = Math.max(0, Math.min(1, this.t / 0.35));
    ctx.globalAlpha = 0.95 * fade;
    if (spr) ringSprites(ctx, spr, this.x, this.y, this.r, { t: this.dur - this.t, rot: this.rot, k: 0.5 + 0.5 * k, glow: 0.25 });
    else { ctx.strokeStyle = this.color; ctx.lineWidth = 6; ctx.setLineDash([10, 8]); ctx.beginPath(); ctx.arc(this.x, this.y, this.r, 0, TAU); ctx.stroke(); ctx.setLineDash([]); }
    ctx.globalAlpha = 1;
  }
}

export const isGround = (z) => (z instanceof Patch && !z.high) || z instanceof Strip;

// ─── Cosas que vuelan o van pegadas a un enemigo (se dibujan arriba de los enemigos) ───
const MAX_SHOTS = 230; // con la pantalla llena, las características dejan de sumar proyectiles
export const room = (g) => g.projectiles.length < MAX_SHOTS;

// Proyectil secundario: esquirlas, gotas, almas. `o`: { speed, life, r, dmg, pierce, turn, k, spin, plain, skip, kb, hit, end, drag, glow,
// fly(s, dt, g) (lo mueve o lo cambia en cada cuadro), upright (se dibuja derecho, sin girar con el rumbo) }
export class Shard {
  constructor(pw, spr, x, y, a, o = {}) {
    this.power = pw; this.spr = spr; this.x = x; this.y = y; this.a = a;
    this.speed = o.speed ?? 320; this.life = this.dur = o.life || 0.5; this.r = o.r || 8; this.dmg = o.dmg ?? 0.3; this.pierce = o.pierce || 0;
    this.turn = o.turn || 0; this.k = o.k || 1; this.spin = o.spin || 0; this.rot = 0; this.plain = o.plain !== false; this.kb = o.kb || 0; this.drag = o.drag || 0;
    this.onHit = o.hit || null; this.onEnd = o.end || null; this.fly = o.fly || null; this.upright = !!o.upright; this.glow = o.glow ?? 2.4; this.seekT = 0; this.target = null; this.range = o.range || 380;
    this.hit = new Set(o.skip instanceof Set ? o.skip : o.skip ? [o.skip.id] : []); this.dead = false; this.color = pw.color; this.time = rand(0, 1); this.child = true;
  }
  update(dt, g) {
    this.life -= dt; this.time += dt; this.rot += this.spin * dt;
    if (this.fly) this.fly(this, dt, g);
    if (this.turn) {
      this.seekT -= dt;
      if (this.seekT <= 0 || (this.target && this.target.dead)) { this.seekT = 0.15; this.target = g.nearestEnemy(this.x, this.y, this.range, this.hit); }
      if (this.target) {
        let d = Math.atan2(this.target.y - this.y, this.target.x - this.x) - this.a;
        d = Math.atan2(Math.sin(d), Math.cos(d));
        this.a += Math.sign(d) * Math.min(Math.abs(d), this.turn * dt);
      }
    }
    if (this.drag) this.speed *= Math.exp(-this.drag * dt);
    this.x += Math.cos(this.a) * this.speed * dt; this.y += Math.sin(this.a) * this.speed * dt;
    if (this.life <= 0) { this.finish(g); return; }
    g.grid.query(this.x, this.y, this.r, (e) => {
      if (this.dead || this.hit.has(e.id)) return;
      const rr = e.size + this.r;
      if (dist2(this.x, this.y, e.x, e.y) > rr * rr) return;
      this.hit.add(e.id);
      hitEnemy(g, e, this.power, this.power.stats.damage * this.dmg, Math.cos(this.a), Math.sin(this.a), this.kb, this.plain);
      if (this.onHit) this.onHit(e, this, g);
      hitFx(g, this.power, e, this.a, 0.7);
      if (this.pierce-- <= 0) this.finish(g);
    });
  }
  finish(g) { if (this.dead) return; this.dead = true; if (this.onEnd) this.onEnd(this, g); }
  draw(ctx) {
    const spr = powerSprite(this.spr), fade = Math.min(1, this.life / 0.12, (this.dur - this.life) / 0.05 + 0.3);
    ctx.save(); ctx.translate(this.x, this.y); ctx.globalAlpha = fade;
    if (spr) {
      if (this.spin || this.upright) { ctx.rotate(this.rot); ASSETS.put(ctx, spr, ASSETS.frame(spr, this.time), { k: this.k, glow: 0.4 }); }
      else putAimed(ctx, spr, ASSETS.frame(spr, this.time), this.a, { k: this.k, glow: 0.4 });
    } else {
      ctx.rotate(this.a); ctx.fillStyle = this.color; ctx.beginPath(); ctx.ellipse(0, 0, this.r * 1.3, this.r * 0.6, 0, 0, TAU); ctx.fill();
      ctx.fillStyle = shade(this.color, 0.5); ctx.beginPath(); ctx.ellipse(this.r * 0.2, 0, this.r * 0.7, this.r * 0.3, 0, 0, TAU); ctx.fill();
    }
    ctx.restore(); ctx.globalAlpha = 1;
  }
  drawGlow(ctx) { if (this.glow) drawGlow(ctx, this.x, this.y, this.r * this.glow, this.color, powerSprite(this.spr)?.lum ?? 0.4); }
}
export function shard(g, pw, spr, x, y, a, o) { if (room(g)) g.projectiles.push(new Shard(pw, spr, x, y, a, o)); }
// `n` proyectiles en abanico: arco completo por defecto, o `arc` radianes centrados en `a`.
export function fan(g, pw, spr, x, y, n, a, arc, o) {
  for (let i = 0; i < n; i++) shard(g, pw, spr, x, y, arc >= TAU ? a + (i * TAU) / n : a + (n > 1 ? (i / (n - 1) - 0.5) * arc : 0), o);
}

// Cosa que vuela en arco desde un punto hasta otro y hace `land(g, x, y)` al caer.
export class Lob {
  constructor(pw, spr, x0, y0, x1, y1, { t = 0.5, h = 80, k = 1, spin = 0, land, delay = 0 } = {}) {
    this.power = pw; this.spr = spr; this.x0 = this.x = x0; this.y0 = this.y = y0; this.x1 = x1; this.y1 = y1;
    this.t = -delay; this.dur = t; this.h = h; this.k = k; this.spin = spin; this.land = land; this.dead = false; this.color = pw.color; this.z = 0; this.child = true;
  }
  update(dt, g) {
    this.t += dt;
    const k = Math.max(0, Math.min(1, this.t / this.dur));
    this.x = this.x0 + (this.x1 - this.x0) * k; this.y = this.y0 + (this.y1 - this.y0) * k; this.z = this.h * 4 * k * (1 - k);
    if (this.t >= this.dur) { this.dead = true; if (this.land) this.land(g, this.x1, this.y1); }
  }
  draw(ctx) {
    if (this.t < 0) return;
    const spr = powerSprite(this.spr), k = this.t / this.dur;
    ctx.globalAlpha = 0.25; ctx.fillStyle = '#000'; ctx.beginPath(); ctx.ellipse(this.x, this.y, 7 * this.k, 3.5 * this.k, 0, 0, TAU); ctx.fill(); ctx.globalAlpha = 1;
    ctx.save(); ctx.translate(this.x, this.y - this.z);
    if (spr) {
      if (this.spin) ctx.rotate(this.t * this.spin); else ctx.rotate(Math.atan2(this.y1 - this.y0 - this.h * 4 * (1 - 2 * k), this.x1 - this.x0));
      ASSETS.put(ctx, spr, ASSETS.frame(spr, this.t), { k: this.k, glow: 0.5 });
    } else { ctx.fillStyle = this.color; ctx.beginPath(); ctx.arc(0, 0, 7 * this.k, 0, TAU); ctx.fill(); }
    ctx.restore();
  }
  drawGlow(ctx) { if (this.t > 0) drawGlow(ctx, this.x, this.y - this.z, 20 * this.k, this.color, 0.45); }
}
export function lob(g, pw, spr, x0, y0, x1, y1, o) { if (room(g)) g.projectiles.push(new Lob(pw, spr, x0, y0, x1, y1, o)); }

// Dibujo pegado a un enemigo durante `dur` segundos; al terminar llama a `end(g, enemigo)`, y si muere antes a `lost`.
export class Cling {
  constructor(pw, spr, e, { dur = 1, k = 0, up = 0, end = null, lost = null, step = null, once = false } = {}) {
    this.power = pw; this.spr = spr; this.e = e; this.t = 0; this.dur = dur; this.k = k; this.up = up; this.end = end; this.lost = lost; this.step = step; this.once = once;
    this.x = e.x; this.y = e.y; this.dead = false; this.color = pw.color; this.child = true;
  }
  update(dt, g) {
    this.t += dt;
    if (this.e.dead) { this.dead = true; if (this.lost) this.lost(g, this.e); return; }
    this.x = this.e.x; this.y = this.e.y;
    if (this.step) this.step(g, this.e, dt, this);
    if (this.t >= this.dur) { this.dead = true; if (this.end) this.end(g, this.e); }
  }
  draw(ctx) {
    const spr = powerSprite(this.spr); if (!spr) return;
    const k = this.k || (spr.r ? this.e.size / spr.r : 1);
    ctx.save(); ctx.translate(this.x, this.y - this.up * this.e.size - (this.e.air ? this.e.air.z : 0)); ctx.globalAlpha = Math.min(1, this.t / 0.1, (this.dur - this.t) / 0.12 + 0.2);
    ASSETS.put(ctx, spr, this.once ? Math.min(spr.frames - 1, Math.floor((this.t / this.dur) * spr.frames)) : ASSETS.frame(spr, this.t), { k, glow: 0.4 });
    ctx.restore(); ctx.globalAlpha = 1;
  }
  drawGlow() {}
}
export function cling(g, pw, spr, e, o) { if (room(g)) { const c = new Cling(pw, spr, e, o); g.projectiles.push(c); return c; } if (o.end) later(g, o.dur, () => { if (!e.dead) o.end(g, e); }); return null; }

// Deja a un enemigo liviano flotando en el lugar `dur` segundos (ver updateAir en src/enemies.js).
export function hold(e, dur, land) { e.air = { hold: dur, t: 0, z: 0, rot: 0, a: 1, land }; }

// Algo que sale de un enemigo y vuela hasta el jugador; al llegar llama a `done(g)`.
class Fetch {
  constructor(pw, spr, x, y, done) { this.power = pw; this.spr = spr; this.x = x; this.y = y; this.done = done; this.v = -90; this.t = 0; this.dead = false; this.color = pw.color; this.child = true; }
  update(dt, g) {
    const p = g.player, dx = p.x - this.x, dy = p.y - this.y, d = Math.hypot(dx, dy) || 1;
    this.t += dt; this.v += 700 * dt; this.a = Math.atan2(dy, dx);
    this.x += (dx / d) * this.v * dt; this.y += (dy / d) * this.v * dt;
    if (d < 16 || this.t > 4) { this.dead = true; if (d < 60) this.done(g); }
  }
  draw(ctx) {
    const spr = powerSprite(this.spr);
    ctx.save(); ctx.translate(this.x, this.y);
    if (spr) putAimed(ctx, spr, ASSETS.frame(spr, this.t), this.a || 0, { glow: 0.4 });
    else { ctx.fillStyle = this.color; ctx.beginPath(); ctx.arc(0, 0, 5, 0, TAU); ctx.fill(); }
    ctx.restore();
  }
  drawGlow(ctx) { drawGlow(ctx, this.x, this.y, 16, this.color, 0.45); }
}
export function fetchDrop(g, pw, spr, x, y, done) { if (room(g)) g.projectiles.push(new Fetch(pw, spr, x, y, done)); }

// ─── Dibujos ───────────────────────────────────────────────
// Dibujo en bucle pegado a `o` durante `dur` segundos, debajo de los enemigos.
export function loop(g, spr, o, dur, { r = 0, k = 1, alpha = 0.9 } = {}) {
  const e = powerSprite(spr);
  if (!e) return;
  if (r && e.r) k = r / e.r;
  g.addEffect({ dur, low: true, draw(ctx, q) {
    const t = q * dur;
    ctx.save(); ctx.translate(o.x, o.y); ctx.globalAlpha = alpha * Math.max(0, Math.min(1, t / 0.15, (dur - t) / 0.25));
    ASSETS.put(ctx, e, ASSETS.frame(e, t), { k, glow: 0.3 });
    ctx.restore(); ctx.globalAlpha = 1;
  } });
}

// Línea quebrada que une puntos por un instante (chispazos, hilos). `pts`: [[x, y], …]
export function link(g, pts, spr, color, { dur = 0.22, k = 1, additive = true } = {}) {
  const solid = additive && !!powerSprite(spr)?.solido; // los que tienen color propio no se suman
  g.addEffect({ dur, additive: additive && !solid, mid: solid, draw(ctx, q) {
    const e = powerSprite(spr);
    if (e) { lineSprite(ctx, e, pts, q * dur, dur, { k }); return; }
    ctx.globalAlpha = 1 - q * q; ctx.strokeStyle = color; ctx.lineWidth = 3;
    for (let i = 1; i < pts.length; i++) {
      const [ax, ay] = pts[i - 1], [bx, by] = pts[i], len = Math.hypot(bx - ax, by - ay), w = i % 2 ? 7 : -7;
      if (len < 1) continue;
      ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo((ax + bx) / 2 - ((by - ay) / len) * w, (ay + by) / 2 + ((bx - ax) / len) * w); ctx.lineTo(bx, by); ctx.stroke();
    }
    ctx.globalAlpha = 1;
  } });
}
