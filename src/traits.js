// Características que ganan los poderes en los niveles 3 y 6, y las sinergias al mejorar. Los textos y los números están en `traits`
// (src/data/powers.js); acá está lo que hacen. La clave es `<poder>.<característica>` y cada función responde
// a un momento del poder, siempre con (g, pw, tr, a, b):
//   fire  -> se lanzó                    hit  -> golpeó al enemigo `a`      kill -> mató al enemigo `a`
//   tick  -> cada cuadro (`a` = dt, `b` = el errante, charco o haz)         fly  -> cada cuadro de un proyectil (`a`)
//   land  -> cayó o estalló en el suelo  end  -> terminó (`a` = lo que terminó)   hurt -> te lastimaron
// Bola de fuego, cadena de rayos y tornado tienen las suyas dentro de src/powers.js.
import { rand, dist2 } from './utils.js';
import { applyStatus, damageEnemy } from './enemies.js';
import { oneShot, lookSprite, HOP } from './fxsprites.js';
import { hitEnemy, hitFx, lineHit, near, boom, every, later, during, onDeath, lay, Patch, RingZone, Strip, Shard, shard, fan, lob, cling, hold, fetchDrop, link, loop, pieceOf } from './pieces.js';
import { Projectile, Strike, Nova, Beam, Wanderer, Mine, slash, orbHit, canLift } from './powers.js';

const TAU = Math.PI * 2;
const around = (x, y, r, a = rand(0, TAU)) => [x + Math.cos(a) * r, y + Math.sin(a) * r];
const children = (g, cls, pw) => g.zones.reduce((n, z) => n + (z instanceof cls && z.power === pw && z.child && !z.dead ? 1 : 0), 0);
const shards = (g, pw, spr) => g.projectiles.reduce((n, o) => n + (o instanceof Shard && o.power === pw && o.spr === spr && !o.dead ? 1 : 0), 0);
const patches = (g, pw, id) => g.zones.reduce((n, z) => n + (z instanceof Patch && z.power === pw && z.id === id && !z.dead ? 1 : 0), 0);
const pick = (l) => l[Math.floor(Math.random() * l.length)];
// Gira la velocidad de un proyectil hacia el ángulo `a`, como mucho `max` radianes.
export function steer(b, a, max) {
  const v = Math.atan2(b.vy, b.vx), d = Math.atan2(Math.sin(a - v), Math.cos(a - v)), n = v + Math.sign(d) * Math.min(Math.abs(d), max);
  b.vx = Math.cos(n) * b.speed; b.vy = Math.sin(n) * b.speed;
}
// Remata a un enemigo: le saca justo la vida que le queda, sin que la armadura lo salve.
function finish(g, pw, e) { e.armor = e.guardT = 0; damageEnemy(g, e, e.hp + 0.01, pw.def.element, pw.def.id); if (pw.on.kill) pw.run('kill', e, true); }
// Haz secundario que acompaña a otro: `place(haz)` lo ubica en cada cuadro y devuelve false si no tiene por dónde salir.
function sideBeam(g, pw, tr, main, width, place) {
  g.zones.push(new Beam(pw, main.angle, { spr: pieceOf(pw, tr), dmg: tr.dmg, range: tr.range || main.range, width, dur: main.dur, plain: true,
    step: (h) => { if (main.dead) h.t = 0; h.off = main.dead || place(h) === false; } }));
}
// Golpe de un chispazo suelto: el del aspecto, si lo trae, o el de siempre.
function zap(g, pw, tr, e, k) { if (!oneShot(g, pieceOf(pw, tr, '_golpe'), e.x, e.y, { k })) oneShot(g, 'imp_rayo', e.x, e.y, { k, angle: 0 }); }
const light = (e) => !e.boss && !e.elite && e.size <= 22;
// Deja que un proyectil que atraviesa vuelva a golpear a los mismos cada `cd` segundos.
function again(s, dt, cd) { s.again = (s.again ?? cd) - dt; if (s.again <= 0) { s.again = cd; s.hit.clear(); } }
// El enemigo con más compañía entre los que están a menos de `R` del jugador.
function crowd(g, R, r) {
  const c = near(g, g.player.x, g.player.y, R, 400), step = Math.max(1, c.length >> 4);
  let best = null, top = 0;
  for (let i = 0; i < c.length; i += step) { let n = 0; g.grid.query(c[i].x, c[i].y, r, () => { n++; }); if (n > top) { top = n; best = c[i]; } }
  return best;
}

export const TRAITS = {
  // ═══ Fuego ═══
  'anillo_fuego.brasas': {
    tick(g, pw, tr, dt) {
      if (!every(pw, tr, dt)) return;
      const p = g.player, R = pw.stats.radius * 0.85, a0 = rand(0, TAU);
      for (let i = 0; i < tr.n; i++) { const a = a0 + (i * TAU) / tr.n; fan(g, pw, pieceOf(pw, tr), ...around(p.x, p.y, R, a), 1, a, 0, { speed: 330, life: 0.5, r: 10, dmg: tr.dmg, plain: false, kb: 40 }); }
    },
  },
  'anillo_fuego.corona': {
    tick(g, pw, tr, dt) {
      if (!every(pw, tr, dt)) return;
      const R = pw.stats.radius;
      g.zones.push(new Nova(pw, { from: R * 0.7, r: R * tr.reach, dur: 0.5, dmg: tr.dmg, kb: 110, plain: true, spr: pieceOf(pw, tr) }));
      g.audio.impact('fuego');
    },
  },
  'meteoro.crater': { land(g, pw, tr, z) { lay(g, pw, tr, z.x, z.y, { status: true, radius: z.r * tr.size, glow: 0.2 }); } },
  'meteoro.fragmentos': {
    land(g, pw, tr, z) {
      const a0 = rand(0, TAU), spr = pieceOf(pw, tr);
      for (let i = 0; i < tr.n; i++) {
        const [x, y] = around(z.x, z.y, z.r * rand(1.15, 1.6), a0 + (i * TAU) / tr.n + rand(-0.3, 0.3));
        lob(g, pw, spr, z.x, z.y, x, y, { t: rand(0.42, 0.62), h: 95, spin: 9, land: (gg, lx, ly) => boom(gg, pw, lx, ly, tr.radius, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr, '_golpe'), kb: 50 }) });
      }
    },
  },

  // ═══ Rayo ═══
  'rayo_celeste.salta': {
    land(g, pw, tr, z) {
      for (const e of near(g, z.x, z.y, tr.radius, tr.n, (o) => Math.hypot(o.x - z.x, o.y - z.y) > z.r + o.size)) {
        link(g, [[z.x, z.y], [e.x, e.y]], pieceOf(pw, tr), pw.color, { dur: 0.26 });
        zap(g, pw, tr, e, 0.8);
        hitEnemy(g, e, pw, pw.stats.damage * tr.dmg);
      }
    },
  },
  'rayo_celeste.rebote': { land(g, pw, tr, z) { g.zones.push(new Strike(pw, z.x, z.y, { r: z.r * tr.size, dmg: tr.dmg, delay: tr.wait, fall: 'igual', mark: pieceOf(pw, tr) })); } },
  'relampago_globular.chispazo': {
    tick(g, pw, tr, dt, w) {
      if (!every(w, tr, dt)) return;
      for (const e of near(g, w.x, w.y, tr.radius, tr.n, (o) => Math.hypot(o.x - w.x, o.y - w.y) > w.radius + o.size)) {
        link(g, [[w.x, w.y], [e.x, e.y]], pieceOf(pw, tr), pw.color, { dur: 0.24 });
        zap(g, pw, tr, e, 0.9);
        hitEnemy(g, e, pw, pw.stats.damage * tr.dmg);
      }
    },
  },
  'relampago_globular.estalla': { end(g, pw, tr, w) { boom(g, pw, w.x, w.y, tr.radius, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr), status: true, kb: 90, n: 14 }); } },

  // ═══ Agua ═══
  'latigo_agua.salpica': {
    fire(g, pw, tr, a) {
      const p = g.player, n = tr.n || 1;
      for (let i = 0; i < n; i++) { const b = a + (i * TAU) / n; shard(g, pw, pieceOf(pw, tr), ...around(p.x, p.y, pw.stats.radius * 0.6, b), b, { speed: 430, life: 0.5, r: 24, pierce: 3, dmg: tr.dmg, plain: false, kb: 60, k: tr.size || 1 }); }
    },
  },
  'latigo_agua.vuelta': { fire(g, pw, tr, a) { later(g, 0.18, () => slash(pw, a + Math.PI, { dmg: tr.dmg, k: tr.size || 1 })); } },
  'ola.resaca': {
    end(g, pw, tr, w) {
      g.zones.push(new Nova(pw, { x: w.x, y: w.y, r: w.maxR, back: true, dur: 0.7, dmg: tr.dmg, kb: 0, plain: true, spr: pieceOf(pw, tr), hit: (e) => applyStatus(e, 'slow', { factor: 0.5, dur: 1.5 }) }));
    },
  },
  'ola.rompiente': {
    end(g, pw, tr, w) {
      const a0 = rand(0, TAU), spr = pieceOf(pw, tr);
      for (let i = 0; i < tr.n; i++) {
        const [x, y] = around(w.x, w.y, w.maxR, a0 + (i * TAU) / tr.n);
        later(g, rand(0, 0.25), (gg) => boom(gg, pw, x, y, tr.radius, pw.stats.damage * tr.dmg, { spr, status: true, kb: 60, n: 4 }));
      }
    },
  },
  'burbujas.revienta': { end(g, pw, tr, b) { boom(g, pw, b.x, b.y, tr.radius, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr), status: true, kb: 40, n: 4 }); } },
  'burbujas.atrapa': {
    hit(g, pw, tr, e) {
      pw.held = (pw.held || []).filter((o) => o.air && !o.dead);
      if (!canLift(e) || pw.held.length >= tr.max || e.mem.bubble > g.time) return;
      e.mem.bubble = g.time + tr.dur + 3; pw.held.push(e);
      hold(e, tr.dur, (gg) => { hitEnemy(gg, e, pw, pw.stats.damage * tr.dmg, 0, 0, 0, true); oneShot(gg, pieceOf(pw, tr, '_golpe'), e.x, e.y - 10, { r: e.size * 1.5 }); });
      cling(g, pw, pieceOf(pw, tr), e, { dur: tr.dur, k: e.size / 14 });
    },
  },

  // ═══ Hielo ═══
  'fragmento_hielo.esquirlas': { end(g, pw, tr, b) { fan(g, pw, pieceOf(pw, tr), b.x, b.y, tr.n, Math.atan2(b.vy, b.vx), 1.2, { speed: 430, life: 0.35, r: 8, dmg: tr.dmg, skip: b.hit }); } },
  'fragmento_hielo.escarcha': {
    hit(g, pw, tr, e) {
      e.mem.frost = (e.mem.frost || 0) + 1;
      if (e.mem.frost < tr.hits) return;
      e.mem.frost = 0;
      applyStatus(e, 'stun', { dur: tr.freeze });
      boom(g, pw, e.x, e.y, tr.radius, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr), status: true });
    },
  },
  'nova_helada.picos': {
    end(g, pw, tr, w) {
      g.zones.push(new RingZone(pw, w.x, w.y, { r: w.maxR * 0.7, spr: pieceOf(pw, tr), dmg: tr.dmg, tick: tr.tick, dur: tr.dur, hit: (e) => applyStatus(e, 'slow', { factor: 0.5, dur: 1 }) }));
    },
  },
  'nova_helada.quiebra': {
    fire(g, pw, tr) { tr.left = tr.max; }, // tope por nova: en una multitud se rompían todos en cadena
    hit(g, pw, tr, e) { onDeath(g, e, 'quiebra', tr.dur, (gg, o) => { if (tr.left-- > 0) boom(gg, pw, o.x, o.y, tr.radius, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr), kb: 60, n: 5 }); }); },
  },
  'carambanos.astillas': { land(g, pw, tr, z) { fan(g, pw, pieceOf(pw, tr), z.x, z.y, tr.n, rand(0, TAU), TAU, { speed: 380, life: 0.32, r: 8, dmg: tr.dmg }); } },
  'carambanos.hielo': { land(g, pw, tr, z) { lay(g, pw, tr, z.x, z.y, { status: true, glow: 0.06 }); } },

  // ═══ Sangre ═══
  'drenaje.latido': {
    tick(g, pw, tr, dt) {
      if (every(pw, tr, dt)) g.zones.push(new Nova(pw, { from: 12, r: pw.stats.radius * 1.15, dur: 0.38, dmg: tr.dmg, kb: 0, plain: true, spr: pieceOf(pw, tr) }));
    },
  },
  'drenaje.festin': {
    hit(g, pw, tr, e) {
      onDeath(g, e, 'festin', 0.8, (gg, o) => {
        if (gg.time < (pw.feastT || 0)) return;
        pw.feastT = gg.time + tr.wait;
        fetchDrop(gg, pw, pieceOf(pw, tr), o.x, o.y, (g2) => g2.player.heal(tr.heal));
      });
    },
  },
  'espinas_sangre.clavadas': {
    hit(g, pw, tr, e) {
      if (e.mem.thorn > g.time) return;
      e.mem.thorn = g.time + tr.wait + 0.05;
      const pop = (gg, o) => boom(gg, pw, o.x, o.y, tr.radius, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr, '_golpe'), status: true, n: 5 });
      cling(g, pw, pieceOf(pw, tr), e, { dur: tr.wait, k: Math.max(0.7, e.size / 16), end: pop, lost: pop });
    },
  },
  'espinas_sangre.andanada': {
    fire(g, pw, tr) {
      later(g, 0.16, (gg) => {
        const p = gg.player, s = pw.stats, n = Math.max(1, Math.round(s.count)), a0 = rand(0, TAU);
        for (let i = 0; i < n; i++) { const a = a0 + (i * TAU) / n; gg.projectiles.push(new Projectile(pw, p.x, p.y, Math.cos(a), Math.sin(a), { damage: s.damage * tr.dmg, size: s.size * 0.8, child: true })); }
      });
    },
  },
  'sanguijuelas.prenden': {
    tick(g, pw, tr, dt, w) {
      if (w.prey && (w.prey.dead || Math.hypot(w.prey.x - w.x, w.prey.y - w.y) > tr.radius * 1.6)) w.prey = null;
      w.seekT = (w.seekT || 0) - dt;
      if (!w.prey && w.seekT <= 0) { w.seekT = 0.35; w.prey = near(g, w.x, w.y, tr.radius, 40).reduce((a, e) => (!a || e.hp > a.hp ? e : a), null); }
      w.pace = w.prey ? 0 : 1;
      if (!w.prey) return;
      const dx = w.prey.x - w.x, dy = w.prey.y - w.y, d = Math.hypot(dx, dy) || 1, m = Math.min(d, 260 * dt);
      w.x += (dx / d) * m; w.y += (dy / d) * m;
    },
  },
  'sanguijuelas.cria': {
    kill(g, pw, tr, e) {
      pw.brood = (pw.brood || 0) + 1;
      if (pw.brood < tr.kills || children(g, Wanderer, pw) >= tr.max) return;
      pw.brood = 0;
      g.zones.push(new Wanderer(pw, { x: e.x, y: e.y, a: rand(0, TAU), dur: tr.dur, size: tr.size, dmg: tr.dmg }));
    },
  },

  // ═══ Tierra ═══
  'rocas_orbitales.pedrada': {
    tick(g, pw, tr, dt) {
      const p = g.player, s = pw.stats, n = Math.max(1, Math.round(s.count)), w = pw.away;
      if (!w) {
        if (!every(pw, tr, dt) || !pw.orbs.length) return;
        const t = near(g, p.x, p.y, tr.range, 1)[0];
        if (!t) return;
        let i = 0;
        pw.orbs.forEach(([x, y], k) => { if (dist2(x, y, t.x, t.y) < dist2(pw.orbs[i][0], pw.orbs[i][1], t.x, t.y)) i = k; });
        const [x, y] = pw.orbs[i];
        pw.away = { i, x, y, a: Math.atan2(t.y - y, t.x - x), t: 0, hit: new Set() };
        return;
      }
      w.t += dt;
      const out = 0.42, a = pw.angle + (w.i * TAU) / n, dx = p.x + Math.cos(a) * s.radius - w.x, dy = p.y + Math.sin(a) * s.radius - w.y, d = Math.hypot(dx, dy) || 1;
      const v = w.t < out ? 760 : 420 + 900 * (w.t - out);
      if (w.t >= out && !w.back) { w.back = true; w.hit.clear(); }
      if (w.i >= n || (w.back && d < v * dt + 8)) { pw.away = null; return; }
      if (w.back) w.a = Math.atan2(dy, dx);
      w.x += Math.cos(w.a) * v * dt; w.y += Math.sin(w.a) * v * dt;
      for (const e of near(g, w.x, w.y, s.size, 12, (o) => !w.hit.has(o.id))) {
        w.hit.add(e.id);
        hitEnemy(g, e, pw, s.damage * tr.dmg, Math.cos(w.a), Math.sin(w.a), s.knockback || 0);
        hitFx(g, pw, e, w.a);
      }
    },
  },
  'rocas_orbitales.exterior': {
    tick(g, pw, tr) {
      const p = g.player, s = pw.stats, n = Math.max(2, Math.round(s.count * tr.share)), R = s.radius * tr.reach, size = s.size * 0.8;
      const o = pw.outer || (pw.outer = { spr: pieceOf(pw, tr), at: [], times: new Map() });
      o.k = size / pw.def.base.size; o.at.length = 0;
      for (let i = 0; i < n; i++) { const q = around(p.x, p.y, R, -pw.angle * 0.8 + (i * TAU) / n); o.at.push(q); orbHit(pw, q[0], q[1], { size, dmg: tr.dmg, times: o.times, plain: true }); }
      if (o.times.size > 3000) o.times.clear();
    },
  },
  'estalagmita.hilera': {
    land(g, pw, tr, z) {
      const p = g.player, a = Math.atan2(z.y - p.y, z.x - p.x) + rand(-0.4, 0.4);
      for (let i = 1; i <= tr.n; i++) { const [x, y] = around(z.x, z.y, z.r * 1.35 * i, a); g.zones.push(new Strike(pw, x, y, { r: z.r * tr.size, dmg: tr.dmg, delay: 0.13 * i })); }
    },
  },
  'estalagmita.revienta': {
    land(g, pw, tr, z) {
      lay(g, pw, tr, z.x, z.y, { radius: z.r, dmg: 0, dur: tr.wait, born: 0.1, end: (o, gg) => boom(gg, pw, o.x, o.y, tr.radius, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr, '_golpe'), kb: 60, n: 10 }) });
    },
  },
  'terremoto.replica': {
    end(g, pw, tr, w) { g.zones.push(new Nova(pw, { x: w.x, y: w.y, r: w.maxR * tr.size, dur: 0.6, delay: tr.wait, dmg: tr.dmg, plain: true, spr: pieceOf(pw, tr) })); g.shakeScreen(3); },
  },
  'terremoto.grietas': {
    fire(g, pw, tr) {
      const p = g.player, a0 = rand(0, TAU), R = pw.stats.radius;
      for (let i = 0; i < tr.n; i++) {
        const a = a0 + (i * TAU) / tr.n + rand(-0.2, 0.2);
        g.zones.push(new Strip(pw, ...around(p.x, p.y, 34, a), a, { spr: pieceOf(pw, tr), len: R * 0.72, w: 30, dmg: tr.dmg, tick: tr.tick, dur: tr.dur, open: 0.4, hit: (e) => applyStatus(e, 'slow', { factor: 0.6, dur: 0.8 }) }));
      }
    },
  },

  // ═══ Metal ═══
  // Las cuchillas pasan por etapas (`b.leg`): de ida, 1 de vuelta y 2 girando alrededor tuyo.
  'cuchillas_metal.vuelve': {
    end(g, pw, tr, b) {
      if (b.leg) return;
      b.leg = 1; b.dead = false; b.life = 2.5; b.pierce = 99; b.damage *= tr.dmg; b.hit.clear();
    },
    fly(g, pw, tr, b, dt) {
      if (b.leg !== 1) return;
      const p = g.player, dx = p.x - b.x, dy = p.y - b.y, d = Math.hypot(dx, dy) || 1;
      if (d < 30) { if (pw.on.end.length > 1) pw.run('end', b); else b.dead = true; return; }
      const k = Math.min(1, dt * 9); // gira de a poco, no se da vuelta de golpe
      b.vx += ((dx / d) * b.speed - b.vx) * k; b.vy += ((dy / d) * b.speed - b.vy) * k; b.pierce = 99;
    },
  },
  'cuchillas_metal.guardia': {
    end(g, pw, tr, b) {
      if (b.leg !== 1 || dist2(b.x, b.y, g.player.x, g.player.y) > 1600) return;
      b.leg = 2; b.dead = false; b.guard = tr.time; b.damage = pw.stats.damage * tr.dmg; b.again = 0;
      b.slot = ((pw.slot = (pw.slot || 0) + 1) * TAU) / Math.max(2, Math.round(pw.stats.count)); // repartidas alrededor tuyo
    },
    fly(g, pw, tr, b, dt) {
      if (b.leg !== 2) return;
      const p = g.player, k = Math.min(1, dt * 14), a = b.slot + g.time * 7.5, [x, y] = around(p.x, p.y, 58, a);
      b.guard -= dt; b.again -= dt; b.life = 1; b.pierce = 99;
      if (b.guard <= 0) { b.dead = true; return; }
      if (b.again <= 0) { b.again = tr.every; b.hit.clear(); }
      b.x += (x - b.x) * k; b.y += (y - b.y) * k; b.vx = -Math.sin(a); b.vy = Math.cos(a);
    },
  },
  'escudo_metal.bloquea': {
    tick(g, pw, tr) {
      const p = g.player, r0 = pw.stats.size * 1.3;
      for (const s of g.enemyShots) for (const [x, y] of pw.orbs) {
        if (s.dead || dist2(s.x, s.y, x, y) > (r0 + s.size) ** 2) continue;
        s.dead = true;
        const a = Math.atan2(s.y - p.y, s.x - p.x);
        shard(g, pw, pieceOf(pw, tr), s.x, s.y, a, { speed: 430, life: 0.9, r: 9, dmg: tr.dmg });
        oneShot(g, 'imp_metal', s.x, s.y, { k: 0.9, angle: a }); g.audio.impact('metal');
      }
    },
  },
  'escudo_metal.embiste': {
    tick(g, pw, tr, dt) {
      if (every(pw, tr, dt)) {
        pw.rush = tr.time; pw.hitTimes.clear();
        oneShot(g, pieceOf(pw, tr), g.player.x, g.player.y, { r: pw.stats.radius * tr.reach, follow: g.player, low: true }); g.audio.impact('metal');
      }
      if (!(pw.rush > 0)) return;
      pw.rush -= dt; pw.angle += dt * 5; pw.force = tr.dmg;
      pw.reach = 1 + (tr.reach - 1) * Math.sin(Math.PI * Math.min(1, 1 - pw.rush / tr.time));
    },
  },
  'clavos.metralla': { land(g, pw, tr, m) { fan(g, pw, pieceOf(pw, tr), m.x, m.y, tr.n, rand(0, TAU), TAU, { speed: 460, life: 0.42, r: 8, pierce: 1, dmg: tr.dmg }); } },
  'clavos.rearma': { land(g, pw, tr, m) { if (children(g, Mine, pw) < tr.max) g.zones.push(new Mine(pw, m.x, m.y, { k: tr.size, dmg: tr.dmg, arm: tr.arm, spr: pieceOf(pw, tr) })); } },

  // ═══ Arena ═══
  'tormenta_arena.arrastra': {
    tick(g, pw, tr, dt, w) {
      const v = pw.stats.speed * tr.force, vx = Math.cos(w.a) * v, vy = Math.sin(w.a) * v;
      g.grid.query(w.x, w.y, w.radius, (e) => {
        if (!light(e) || e.air) return;
        const dx = e.x - w.x, dy = e.y - w.y, d = Math.hypot(dx, dy) || 1;
        if (d > w.radius + e.size) return;
        const inw = d > w.radius * 0.7 ? 60 : 0;
        e.x += (vx - (dy / d) * 95 - (dx / d) * inw) * dt; e.y += (vy + (dx / d) * 95 - (dy / d) * inw) * dt;
      });
    },
  },
  'tormenta_arena.crece': {
    kill(g, pw, tr, e) {
      for (const w of g.zones) {
        if (!(w instanceof Wanderer) || w.power !== pw || w.dead || Math.hypot(e.x - w.x, e.y - w.y) > w.radius + e.size * 2) continue;
        w.k = Math.min(tr.most, w.k + tr.grow);
        const more = Math.min(tr.extra, tr.limit - (w.more || 0));
        w.more = (w.more || 0) + more; w.t += more; w.dur += more;
        return;
      }
    },
  },
  'arenas_movedizas.hunde': {
    hit(g, pw, tr, e) {
      const m = e.mem;
      m.sink = g.time - (m.sinkAt ?? -9) < pw.stats.tick * 1.8 ? m.sink + 1 : 0; m.sinkAt = g.time;
      const k = Math.min(tr.most, m.sink * tr.step);
      if (!e.boss) { e.sinkT = g.time + pw.stats.tick * 1.4; e.sink = 0.2 + 0.8 * (k / tr.most); }
      if (k) hitEnemy(g, e, pw, pw.stats.damage * k, 0, 0, 0, true);
    },
  },
  'arenas_movedizas.derrumbe': { end(g, pw, tr, z) { const r = pw.stats.radius; boom(g, pw, z.x, z.y, r, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr), n: 14 }); g.shakeScreen(2); } },
  'dunas.medanos': {
    end(g, pw, tr, w) {
      const a0 = rand(0, TAU);
      for (let i = 0; i < tr.n; i++) lay(g, pw, tr, ...around(w.x, w.y, w.maxR * rand(0.5, 0.85), a0 + (i * TAU) / tr.n), { status: true });
    },
  },
  'dunas.gusano': {
    fire(g, pw, tr) {
      const e = crowd(g, 420, tr.radius);
      if (e) g.zones.push(new Strike(pw, e.x, e.y, { r: tr.radius, dmg: tr.dmg, delay: tr.wait, spr: pieceOf(pw, tr), mark: 'dunas_medanos', kb: 120 }));
    },
  },

  // ═══ Lava ═══
  'charco_lava.salpica': {
    tick(g, pw, tr, dt, z) {
      if (!every(z, tr, dt, rand(0.2, 1))) return;
      const c = near(g, z.x, z.y, tr.range, 12), e = c[Math.floor(Math.random() * c.length)], spr = pieceOf(pw, tr);
      if (e) lob(g, pw, spr, z.x, z.y, e.x, e.y, { t: 0.45, h: 55, land: (gg, x, y) => boom(gg, pw, x, y, tr.radius, pw.stats.damage * tr.dmg, { spr: spr + '_golpe', status: true, n: 4 }) });
    },
  },
  'charco_lava.geiser': { end(g, pw, tr, z) { boom(g, pw, z.x, z.y, tr.radius, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr), status: true, kb: 80, n: 12 }); } },
  'erupcion.bombas': {
    land(g, pw, tr, z) {
      const c = near(g, z.x, z.y, tr.range, 20, (e) => dist2(e.x, e.y, z.x, z.y) > z.r * z.r), a0 = rand(0, TAU);
      for (let i = 0; i < tr.n; i++) {
        const e = c.length ? c.splice(Math.floor(Math.random() * c.length), 1)[0] : null, [x, y] = e ? [e.x, e.y] : around(z.x, z.y, rand(z.r, tr.range), a0 + (i * TAU) / tr.n);
        lavaBomb(g, pw, tr, z.x, z.y, x, y);
      }
    },
  },
  'erupcion.volcan': {
    land(g, pw, tr, z) {
      lay(g, pw, tr, z.x, z.y, { radius: tr.size, dmg: 0, step: (o, dt, gg) => {
        if (!every(o, { id: 'bomba', every: tr.every }, dt)) return;
        const c = near(gg, o.x, o.y, 220, 14), e = c[Math.floor(Math.random() * c.length)];
        if (e) lavaBomb(gg, pw, tr, o.x, o.y - 14, e.x, e.y);
      } });
    },
  },
  'rio_de_lava.gotas': {
    tick(g, pw, tr, dt, b) {
      if (!every(b, tr, dt)) return;
      const d = rand(50, b.range * 0.95), side = Math.random() < 0.5 ? -1 : 1;
      shard(g, pw, pieceOf(pw, tr), b.x + Math.cos(b.angle) * d, b.y + Math.sin(b.angle) * d, b.angle + side * rand(0.9, 1.7), { speed: rand(230, 330), life: 0.38, r: 9, pierce: 1, dmg: tr.dmg, plain: false, drag: 1.5 });
    },
  },
  'rio_de_lava.cauce': { end(g, pw, tr, b) { g.zones.push(new Strip(pw, b.x + Math.cos(b.angle) * 14, b.y + Math.sin(b.angle) * 14, b.angle, { spr: pieceOf(pw, tr), len: b.range - 14, w: b.width * 1.15, dmg: tr.dmg, tick: tr.tick, dur: tr.dur, status: true })); } },
  // ═══ Aire ═══
  'cuchillas_viento.espiral': {
    fly(g, pw, tr, b, dt) {
      if (!b.longer) { b.longer = true; b.life *= tr.longer; }
      const w = tr.turn * Math.exp(-b.age * tr.open) * dt, c = Math.cos(w), s = Math.sin(w), x = b.vx;
      b.vx = x * c - b.vy * s; b.vy = x * s + b.vy * c;
    },
  },
  'cuchillas_viento.remolino': { end(g, pw, tr, b) { lay(g, pw, tr, b.x, b.y, { glow: 0.05, tick0: 0.1 }); } },
  'rafaga.choque': {
    hit(g, pw, tr, e, w) {
      if (e.boss || e.dead) return;
      if (!w.mob) {
        w.mob = [];
        let left = tr.max;
        const hurt = new Set();
        during(g, 0.6, (gg) => {
          for (const m of w.mob) {
            if (left <= 0) return;
            if (m.done || m.e.dead || Math.hypot(m.e.x - m.x, m.e.y - m.y) < 14) continue; // primero tiene que haber volado un poco
            const o = near(gg, m.e.x, m.e.y, m.e.size + 4, 1, (q) => q !== m.e && !hurt.has(q.id))[0];
            if (!o) continue;
            const a = Math.atan2(o.y - m.e.y, o.x - m.e.x), dmg = pw.stats.damage * tr.dmg;
            m.done = true; left--; hurt.add(o.id);
            oneShot(gg, pieceOf(pw, tr), (o.x + m.e.x) / 2, (o.y + m.e.y) / 2, { angle: a, mid: true, k: 0.9 });
            hitEnemy(gg, o, pw, dmg, Math.cos(a), Math.sin(a), 160, true);
            hitEnemy(gg, m.e, pw, dmg, 0, 0, 0, true);
          }
        });
      }
      w.mob.push({ e, x: e.x, y: e.y, done: false });
    },
  },
  'rafaga.favor': {
    fire(g, pw, tr) {
      const p = g.player, R = pw.stats.radius * 0.6;
      p.wind = tr.speed; p.windT = tr.time;
      loop(g, pieceOf(pw, tr), p, tr.time, { r: 34 });
      during(g, tr.time, (gg) => {
        for (const s of gg.enemyShots) {
          const dx = s.x - p.x, dy = s.y - p.y, d = Math.hypot(dx, dy) || 1;
          if (s.blown || d > R) continue;
          const v = Math.hypot(s.vx, s.vy) * 1.3;
          s.blown = true; s.vx = (dx / d) * v; s.vy = (dy / d) * v; s.life = Math.min(s.life, 0.7);
        }
      });
    },
  },

  // ═══ Espíritu ═══
  'proyeccion.espanto': {
    hit(g, pw, tr, e) {
      if (e.dead || e.boss || e.elite || e.fear > g.time) return;
      e.fear = g.time + tr.time;
      cling(g, pw, pieceOf(pw, tr), e, { dur: tr.time, k: 1, up: 1.7 });
    },
  },
  'proyeccion.posee': {
    hit(g, pw, tr, e) {
      pw.puppets = (pw.puppets || []).filter((o) => !o.dead && o.ally);
      if (e.dead || e.ally || e.air || e.boss || e.elite || e.size > 26 || e.fuseT > 0 || pw.puppets.length >= tr.max) return;
      pw.puppets.push(e);
      let t = 0, seek = 0, bite = 0, foe = null;
      e.ally = (dt) => {
        t += dt; seek -= dt; bite -= dt;
        if (t >= tr.time) { e.ally = null; finish(g, pw, e); return; } // el espíritu lo deja y se deshace
        if (seek <= 0 || !foe || foe.dead) { seek = 0.4; foe = g.nearestEnemy(e.x, e.y, 320); }
        if (!foe) return;
        const dx = foe.x - e.x, dy = foe.y - e.y, d = Math.hypot(dx, dy) || 1, r = e.size + foe.size;
        if (d > r) { const v = Math.max(170, e.speed * 1.6) * dt; e.x += (dx / d) * v; e.y += (dy / d) * v; }
        if (d > r + 8 || bite > 0) return;
        bite = 0.35; e.atkT = 0.3;
        hitEnemy(g, foe, pw, pw.stats.damage * tr.dmg, dx / d, dy / d, 90, true); hitFx(g, pw, foe, Math.atan2(dy, dx));
      };
      onDeath(g, e, 'posee', tr.time + 1, (gg, o) => { o.ally = null; boom(gg, pw, o.x, o.y, tr.radius, pw.stats.damage * tr.dmg * 2, { spr: pieceOf(pw, tr, '_golpe'), kb: 80, n: 12 }); });
      cling(g, pw, pieceOf(pw, tr), e, { dur: tr.time, k: Math.max(0.8, e.size / 15) });
    },
  },
  'lamento.grito': {
    tick(g, pw, tr, dt) {
      if (!every(pw, tr, dt)) return;
      g.zones.push(new Nova(pw, { from: 20, r: pw.stats.radius * 1.05, dur: 0.45, dmg: tr.dmg, kb: tr.push, plain: true, spr: pieceOf(pw, tr), hit: (e) => applyStatus(e, 'stun', { dur: tr.stun }) }));
      g.audio.impact('espiritu');
    },
  },
  'lamento.almas': {
    tick(g, pw, tr, dt) {
      if (!every(pw, tr, dt)) return;
      const p = g.player, a = rand(0, TAU);
      shard(g, pw, pieceOf(pw, tr), ...around(p.x, p.y, pw.stats.radius * 0.95, a), a, { speed: 270, turn: 6, life: 2.2, r: 11, pierce: tr.pierce, dmg: tr.dmg, range: 460 });
    },
  },
  'coro_de_almas.alma': {
    kill(g, pw, tr, e) {
      const spr = pieceOf(pw, tr);
      if (shards(g, pw, spr) < tr.max) shard(g, pw, spr, e.x, e.y, rand(0, TAU), { speed: 290, turn: 8, life: 1.7, r: 10, dmg: tr.dmg, skip: e, range: 420 });
    },
  },
  'coro_de_almas.eco': {
    end(g, pw, tr, path) {
      const back = path.slice(1).reverse(), hop = lookSprite(pw, '_vuela') ? HOP : 0, wait = Math.max(0, hop * back.length - tr.wait); // el dibujo que va volando sale de vuelta cuando llegó a la punta
      if (back.length > 1) later(g, tr.wait, (gg) => {
        gg.addLightning(back, pw, false, wait);
        for (const [i, [x, y]] of back.entries()) { const e = near(gg, x, y, 34, 1)[0]; if (e) { hitEnemy(gg, e, pw, pw.stats.damage * tr.dmg, 0, 0, 0, true); oneShot(gg, 'imp_espiritu', e.x, e.y, { k: 0.8, angle: rand(0, TAU), wait: wait + i * hop }); } }
      });
    },
  },

  // ═══ Luz ═══
  'rayo_sagrado.prisma': {
    fire(g, pw, tr, b) {
      // el haz se abre en dos al tocar al primer enemigo
      const front = () => {
        if (b.frontAt === g.time) return b.front;
        b.frontAt = g.time; b.front = 0;
        lineHit(g, b.x, b.y, b.angle, b.range, b.width, (e, d) => { if (!b.front || d < b.front) b.front = Math.max(20, d); });
        return b.front;
      };
      for (const side of [-1, 1]) sideBeam(g, pw, tr, b, pw.stats.width * tr.width, (h) => {
        const d = front();
        if (!d) return false;
        h.x = b.x + Math.cos(b.angle) * d; h.y = b.y + Math.sin(b.angle) * d; h.angle = b.angle + side * tr.open;
      });
    },
  },
  'rayo_sagrado.pilares': {
    tick(g, pw, tr, dt, b) {
      if (!every(b, tr, dt)) return;
      const e = pick(near(g, g.player.x, g.player.y, tr.range, 40)), spr = pieceOf(pw, tr);
      if (e) g.zones.push(new Strike(pw, e.x, e.y, { r: tr.radius, dmg: tr.dmg, delay: 0.32, spr: spr + '_golpe', mark: spr, plain: true }));
    },
  },
  'orbe_luz.satelites': {
    fly(g, pw, tr, b, dt) {
      const o = b.moons || (b.moons = { spr: pieceOf(pw, tr), at: [], times: new Map(), a: rand(0, TAU) });
      o.k = b.size / pw.def.base.size; o.a += dt * 9; o.at.length = 0;
      for (let i = 0; i < tr.n; i++) { const q = around(b.x, b.y, tr.reach * o.k, o.a + (i * TAU) / tr.n); o.at.push(q); orbHit(pw, q[0], q[1], { size: 8 * o.k, dmg: tr.dmg, times: o.times, cd: 0.4, plain: true }); }
    },
  },
  'orbe_luz.divide': { end(g, pw, tr, b) { fan(g, pw, pieceOf(pw, tr), b.x, b.y, tr.n, rand(0, TAU), TAU, { speed: 310, turn: 9, life: 1, r: 8, dmg: tr.dmg, skip: b.hit, range: 280 }); } },
  'destello.marca': {
    fire(g, pw, tr) { tr.left = tr.max; },
    hit(g, pw, tr, e) {
      if (e.dead || tr.left <= 0) return;
      tr.left--;
      const pop = (gg, o) => boom(gg, pw, o.x, o.y, tr.radius, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr, '_golpe'), n: 4 });
      cling(g, pw, pieceOf(pw, tr), e, { dur: tr.wait + rand(0, 0.25), k: Math.max(0.8, e.size / 15), end: pop, lost: pop });
    },
  },
  'destello.lanzas': { fire(g, pw, tr) { const p = g.player; fan(g, pw, pieceOf(pw, tr), p.x, p.y, tr.n, rand(0, TAU), TAU, { speed: 640, life: 0.6, r: 11, pierce: tr.pierce, dmg: tr.dmg }); } },

  // ═══ Energía ═══
  'pulso_energia.carga': {
    jump(g, pw, tr, e, n) { pw.gain += tr.grow; if (n > 2) oneShot(g, pieceOf(pw, tr), e.x, e.y, { k: 0.45 + n * 0.07, mid: true }); },
  },
  'pulso_energia.red': {
    end(g, pw, tr, path) {
      for (let i = 1; i < path.length; i++) {
        const [ax, ay] = path[i - 1], [bx, by] = path[i], len = Math.hypot(bx - ax, by - ay);
        if (len > 8) g.zones.push(new Strip(pw, ax, ay, Math.atan2(by - ay, bx - ax), { spr: pieceOf(pw, tr), len, w: 24, dmg: tr.dmg, tick: tr.tick, dur: tr.dur, open: 0.08 }));
      }
    },
  },
  'nucleo.arco': {
    tick(g, pw, tr, dt) {
      const p = g.player;
      pw.tether = pieceOf(pw, tr);
      if (!every(pw, tr, dt)) return;
      for (const [x, y] of pw.orbs) lineHit(g, p.x, p.y, Math.atan2(y - p.y, x - p.x), Math.hypot(x - p.x, y - p.y), 18, (e) => { hitEnemy(g, e, pw, pw.stats.damage * tr.dmg, 0, 0, 0, true); hitFx(g, pw, e, rand(0, TAU)); });
    },
  },
  'nucleo.pulso': {
    tick(g, pw, tr, dt) {
      if (every(pw, tr, dt)) for (const [x, y] of pw.orbs) g.zones.push(new Nova(pw, { x, y, from: 10, r: tr.radius, dur: 0.35, dmg: tr.dmg, kb: 60, plain: true, spr: pieceOf(pw, tr) }));
    },
  },
  'rayo_de_energia.rebota': {
    fire(g, pw, tr, b) {
      let foe = null, seek = 0;
      sideBeam(g, pw, tr, b, pw.stats.width * tr.width, (h) => {
        const x = b.x + Math.cos(b.angle) * b.range, y = b.y + Math.sin(b.angle) * b.range;
        if (!foe || foe.dead || g.time > seek) { seek = g.time + 0.25; foe = g.nearestEnemy(x, y, tr.range); }
        if (!foe) return false;
        const a = Math.atan2(foe.y - y, foe.x - x), d = Math.atan2(Math.sin(a - h.angle), Math.cos(a - h.angle));
        h.angle = h.aimed ? h.angle + Math.sign(d) * Math.min(Math.abs(d), 0.09) : a;
        h.aimed = true; h.x = x; h.y = y;
      });
    },
  },
  'rayo_de_energia.atras': { fire(g, pw, tr, b) { sideBeam(g, pw, tr, b, pw.stats.width * tr.width, (h) => { h.x = b.x; h.y = b.y; h.angle = b.angle + Math.PI; }); } },

  // ═══ Oscuridad ═══
  'dagas_sombra.acechan': {
    fly(g, pw, tr, b, dt) {
      if (!b.longer) { b.longer = true; b.life *= tr.longer; }
      const e = b.age > tr.wait && g.nearestEnemy(b.x, b.y, tr.range, b.hit);
      if (e) steer(b, Math.atan2(e.y - b.y, e.x - b.x), tr.turn * dt);
    },
  },
  'dagas_sombra.doble': {
    fire(g, pw, tr) {
      const p = g.player, s = pw.stats, n = tr.n || Math.max(1, Math.round(s.count)), e = g.nearestEnemy(p.x, p.y, 460), a = e ? Math.atan2(e.y - p.y, e.x - p.x) : Math.atan2(p.facing.y, p.facing.x);
      const [x, y] = around(p.x, p.y, 44, a + (Math.random() < 0.5 ? 1.3 : -1.3));
      oneShot(g, pieceOf(pw, tr), x, y, { mid: true });
      later(g, 0.14, (gg) => {
        for (let i = 0; i < n; i++) { const b = a + (n > 1 ? i / (n - 1) - 0.5 : 0) * 0.7; gg.projectiles.push(new Projectile(pw, x, y, Math.cos(b), Math.sin(b), { damage: s.damage * tr.dmg, child: true })); }
      });
    },
  },
  'abismo.tentaculos': {
    tick(g, pw, tr, dt) {
      if (!every(pw, tr, dt)) return;
      const p = g.player, c = near(g, p.x, p.y, pw.stats.radius, 80), spr = pieceOf(pw, tr);
      for (let i = Math.min(tr.n, c.length); i > 0; i--) {
        const e = c.splice(Math.floor(Math.random() * c.length), 1)[0];
        g.zones.push(new Strike(pw, e.x, e.y, { r: tr.radius, dmg: tr.dmg, delay: 0.28, spr: spr + '_golpe', mark: spr, plain: true, hit: (o) => applyStatus(o, 'stun', { dur: tr.stun }) }));
      }
    },
  },
  'abismo.devora': {
    hit(g, pw, tr, e) {
      if (e.dead || e.boss || e.elite || e.hp > e.maxHp * tr.under) return;
      if (g.effects.length < 130) oneShot(g, pieceOf(pw, tr), e.x, e.y, { r: e.size * 1.6, mid: true });
      finish(g, pw, e);
    },
  },
  'maldicion.contagia': {
    hit(g, pw, tr, e) {
      const st = pw.stats.status.curse, spr = pieceOf(pw, tr);
      const infect = (o) => onDeath(g, o, 'contagia', st.dur, (gg, d) => later(gg, 0.12, (g2) => {
        for (const q of near(g2, d.x, d.y, tr.radius, tr.n, (z) => !z.status.curse)) {
          link(g2, [[d.x, d.y], [q.x, q.y]], spr, pw.color, { dur: 0.4, additive: false });
          applyStatus(q, 'curse', st); infect(q);
          hitEnemy(g2, q, pw, pw.stats.damage * tr.dmg, 0, 0, 0, true);
        }
      }));
      if (!e.dead) infect(e);
    },
  },
  'maldicion.guadana': { land(g, pw, tr, z) { g.zones.push(new Strike(pw, z.x, z.y, { r: z.r * tr.size, dmg: tr.dmg, delay: tr.wait, spr: pieceOf(pw, tr), mark: pieceOf(pw, tr, '_marca'), plain: true, kb: 40 })); } },

  // ═══ Vacío ═══
  'agujero_negro.colapso': { end(g, pw, tr, z) { boom(g, pw, z.x, z.y, tr.radius, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr), kb: 160, n: 16 }); g.shakeScreen(3); } },
  'agujero_negro.chorros': {
    tick(g, pw, tr, dt, z) {
      if (z.jets) return;
      z.jets = true;
      const a0 = rand(0, TAU), t0 = g.time;
      for (let i = 0; i < tr.n; i++) g.zones.push(new Beam(pw, a0, { spr: pieceOf(pw, tr), dmg: tr.dmg, range: tr.range, width: tr.width, dur: z.t, plain: true,
        step: (h) => { h.x = z.x; h.y = z.y; h.angle = a0 + (i * TAU) / tr.n + (g.time - t0) * tr.spin; if (z.dead) h.t = 0; } }));
    },
  },
  'grieta.garras': {
    tick(g, pw, tr, dt, b) {
      if (!every(b, tr, dt)) return;
      const c = [], spr = pieceOf(pw, tr);
      lineHit(g, b.x, b.y, b.angle, b.range, b.width + tr.reach * 2, (e) => c.push(e));
      const e = pick(c);
      if (e) g.zones.push(new Strike(pw, e.x, e.y, { r: tr.radius, dmg: tr.dmg, delay: 0.16, spr, mark: 'grieta_garras_marca', plain: true, hit: (o) => applyStatus(o, 'stun', { dur: tr.stun }) }));
    },
  },
  'grieta.fisura': {
    end(g, pw, tr, b) {
      const x = b.x + Math.cos(b.angle) * 14, y = b.y + Math.sin(b.angle) * 14, len = b.range - 14, w = b.width;
      g.zones.push(new Strip(pw, x, y, b.angle, { spr: pieceOf(pw, tr), len, w: w * 1.1, dur: tr.dur, pull: tr.pull, end: (z, gg) => {
        lineHit(gg, x, y, b.angle, len, w * 1.6, (e) => hitEnemy(gg, e, pw, pw.stats.damage * tr.dmg, 0, 0, 0, true));
        for (let d = 40; d < len; d += 85) oneShot(gg, pieceOf(pw, tr, '_golpe'), x + Math.cos(b.angle) * d, y + Math.sin(b.angle) * d, { angle: b.angle, k: w / 34, mid: true });
        gg.audio.impact('vacio'); gg.shakeScreen(2);
      } }));
    },
  },
  'dagas_del_vacio.portal': {
    end(g, pw, tr, b) {
      const e = !b.jumped && g.nearestEnemy(b.x, b.y, tr.range, b.hit);
      if (!e) return;
      const a = rand(0, TAU), spr = pieceOf(pw, tr);
      oneShot(g, spr, b.x, b.y, { mid: true, k: 0.8 });
      [b.x, b.y] = around(e.x, e.y, 90, a);
      oneShot(g, spr, b.x, b.y, { mid: true });
      b.jumped = true; b.dead = false; b.life = 0.45; b.pierce = pw.stats.pierce || 0; b.damage *= tr.dmg; b.trail.length = 0;
      b.vx = -Math.cos(a) * b.speed; b.vy = -Math.sin(a) * b.speed;
    },
  },
  'dagas_del_vacio.implosion': {
    hit(g, pw, tr, e, b) {
      if (b.burst || patches(g, pw, tr.id) >= tr.max) return;
      b.burst = true;
      const R = tr.radius * pw.game.player.stats.areaMult;
      g.zones.push(new Patch(pw, e.x, e.y, { id: tr.id, spr: pieceOf(pw, tr), radius: R, dmg: 0, dur: 0.5, born: 0.05, once: true, glow: 0.08,
        step: (z, dt, gg) => gg.grid.query(z.x, z.y, R, (o) => { const dx = z.x - o.x, dy = z.y - o.y, d = Math.hypot(dx, dy) || 1; if (!o.boss && d < R + o.size) { const m = Math.min(d, 190 * dt); o.x += (dx / d) * m; o.y += (dy / d) * m; } }),
        end: (z, gg) => boom(gg, pw, z.x, z.y, R, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr, '_golpe'), n: 5 }) }));
    },
  },

  // ═══ Naturaleza ═══
  'enredadera.brotes': {
    fire(g, pw, tr, a) {
      const p = g.player, arc = Math.min((pw.stats.arc * Math.PI) / 180, TAU);
      for (let i = 0; i < tr.n; i++) lay(g, pw, tr, ...around(p.x, p.y, pw.stats.radius * rand(0.6, 0.9), a + ((i + 0.5) / tr.n - 0.5) * arc), { status: true, glow: 0.05 });
    },
  },
  'enredadera.flor': {
    fire(g, pw, tr, a) {
      pw.swings = (pw.swings || 0) + 1;
      if (pw.swings < tr.swings) return;
      pw.swings = 0;
      const p = g.player, spr = pieceOf(pw, tr);
      lay(g, pw, tr, ...around(p.x, p.y, 70, a), { radius: tr.size, dmg: 0, gap: 0.2, glow: 0.05, step: (z, dt, gg) => {
        if (!every(z, { id: 'mordida', every: tr.every }, dt, 0.8)) return;
        const e = near(gg, z.x, z.y, tr.range, 1)[0];
        if (!e) return;
        link(gg, [[z.x, z.y - 16], [e.x, e.y]], spr + '_tallo', pw.color, { dur: 0.3, additive: false });
        oneShot(gg, spr + '_golpe', e.x, e.y, { r: Math.max(18, e.size * 1.4), mid: true });
        hitEnemy(gg, e, pw, pw.stats.damage * tr.dmg, 0, 0, 0, true); gg.audio.impact('naturaleza');
      } });
    },
  },
  'raices.extienden': {
    land(g, pw, tr, m) {
      const far = pw.stats.blast * 0.8, spr = pieceOf(pw, tr);
      for (const e of near(g, m.x, m.y, tr.range, tr.n, (o) => Math.hypot(o.x - m.x, o.y - m.y) > far)) {
        link(g, [[m.x, m.y], [e.x, e.y]], spr, pw.color, { dur: 0.7, additive: false });
        g.zones.push(new Strike(pw, e.x, e.y, { r: tr.radius, dmg: tr.dmg, delay: 0.16, spr: spr + '_golpe', mark: 'raices_extienden_marca' }));
      }
    },
  },
  'raices.siembra': {
    land(g, pw, tr, m) {
      const spr = pieceOf(pw, tr), a0 = rand(0, TAU);
      for (let i = Math.min(tr.n, tr.max - children(g, Mine, pw)); i > 0; i--) {
        const [x, y] = around(m.x, m.y, rand(75, 130), a0 + (i * TAU) / tr.n);
        lob(g, pw, spr, m.x, m.y, x, y, { t: 0.5, h: 60, spin: 7, land: (gg, lx, ly) => gg.zones.push(new Mine(pw, lx, ly, { k: tr.size, dmg: tr.dmg, arm: 0.6 })) });
      }
    },
  },
  'esporas.nube': { end(g, pw, tr, b) { lay(g, pw, tr, b.x, b.y, { status: true, glow: 0.06, tick0: 0.1 }); } },
  'esporas.brota': {
    hit(g, pw, tr, e) {
      onDeath(g, e, 'brota', pw.stats.status.poison.dur, (gg, o) => {
        const spr = pieceOf(pw, tr);
        if (shards(gg, pw, spr) < tr.max) fan(gg, pw, spr, o.x, o.y, tr.n, rand(0, TAU), TAU, { speed: 200, turn: 7, life: 2.2, r: 9, dmg: tr.dmg, plain: false, range: 360 });
      });
    },
  },

  // ═══ Veneno ═══
  'nube_toxica.deriva': {
    tick(g, pw, tr, dt, z) {
      z.seekT = (z.seekT || 0) - dt;
      if (z.seekT <= 0) { z.seekT = 0.5; z.prey = near(g, z.x, z.y, tr.range, 1, (e) => Math.hypot(e.x - z.x, e.y - z.y) > pw.stats.radius * 0.35)[0]; }
      if (!z.prey || z.prey.dead) return;
      const dx = z.prey.x - z.x, dy = z.prey.y - z.y, d = Math.hypot(dx, dy) || 1, m = Math.min(d, tr.speed * dt);
      z.x += (dx / d) * m; z.y += (dy / d) * m;
    },
  },
  'nube_toxica.contagio': {
    hit(g, pw, tr, e) {
      if (g.time < (e.mem.cough || 0) || g.time < (pw.coughT || 0)) return;
      e.mem.cough = g.time + 1; pw.coughT = g.time + 0.06;
      const st = pw.stats.status.poison, spr = pieceOf(pw, tr);
      for (const o of near(g, e.x, e.y, tr.radius, tr.n, (q) => q !== e && !q.status.poison)) {
        applyStatus(o, 'poison', st);
        link(g, [[e.x, e.y], [o.x, o.y]], spr, pw.color, { dur: 0.45, additive: false });
        hitEnemy(g, o, pw, pw.stats.damage * tr.dmg, 0, 0, 0, true);
      }
    },
  },
  'dardos.rebota': {
    hit(g, pw, tr, e, b) {
      b.jumps = (b.jumps || 0) + 1;
      if (b.jumps > tr.n) return;
      const o = g.nearestEnemy(b.x, b.y, tr.range, b.hit);
      if (!o) return;
      b.pierce++; b.damage = pw.stats.damage * tr.dmg; b.life = Math.max(b.life, 0.5);
      steer(b, Math.atan2(o.y - b.y, o.x - b.x), Math.PI);
    },
  },
  'dardos.dosis': {
    hit(g, pw, tr, e) {
      e.mem.dose = (e.mem.dose || 0) + 1;
      if (e.mem.dose < tr.hits) return;
      e.mem.dose = 0;
      boom(g, pw, e.x, e.y, tr.radius, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr), status: true, n: 8 });
    },
  },
  'espinas_venenosas.puas': {
    fire(g, pw, tr, a) {
      const p = g.player, arc = Math.min(((pw.stats.arc - 30) * Math.PI) / 180, 4.4);
      fan(g, pw, pieceOf(pw, tr), p.x + Math.cos(a) * 24, p.y + Math.sin(a) * 24, tr.n, a, arc, { speed: 520, life: tr.reach, r: 8, dmg: tr.dmg, plain: false });
    },
  },
  'espinas_venenosas.erizo': {
    hurt(g, pw, tr) {
      if (g.time < (pw.bristleT || 0)) return;
      pw.bristleT = g.time + tr.wait;
      const p = g.player;
      boom(g, pw, p.x, p.y, pw.stats.radius * tr.size, pw.stats.damage * tr.dmg, { spr: pieceOf(pw, tr), status: true, kb: 160, n: 14 });
    },
  },

  // ═══ Sinergias: lo que estrenan al mejorar ═══
  'tormenta_ignea.remolinos': {
    tick(g, pw, tr, dt) {
      if (!every(pw, tr, dt)) return;
      const { x: cx, y: cy } = g.player, a0 = rand(0, TAU);
      for (let i = 0; i < tr.n; i++) {
        const a = a0 + (i * TAU) / tr.n;
        shard(g, pw, pieceOf(pw, tr), ...around(cx, cy, pw.stats.radius * 0.8, a), a, { speed: 290, life: 2.3, r: 24, pierce: 99, dmg: tr.dmg, plain: false, kb: 30, upright: true, glow: 1.6,
          fly: (s, d) => { s.a = Math.atan2(s.y - cy, s.x - cx) + 1.1; again(s, d, 0.5); } }); // se abre en espiral desde donde nació
      }
    },
  },
  'electrocucion.charcos': {
    jump(g, pw, tr, e, n) { if (n % 2) lay(g, pw, tr, e.x, e.y, { glow: 0.08, tick0: 0.1 }); },
  },
  'avalancha.bola': {
    land(g, pw, tr, z) {
      const e = near(g, z.x, z.y, 360, 1, (o) => Math.hypot(o.x - z.x, o.y - z.y) > z.r)[0], a = e ? Math.atan2(e.y - z.y, e.x - z.x) : rand(0, TAU), spr = pieceOf(pw, tr), big = pw.stats.radius / pw.def.base.radius;
      shard(g, pw, spr, z.x, z.y, a, { speed: 250, life: tr.time, spin: Math.cos(a) < 0 ? -8 : 8, pierce: 99, kb: 150, glow: 0,
        fly: (s) => { const q = 1 - s.life / s.dur; s.k = big * (0.5 + 0.6 * q); s.r = 30 * s.k; s.dmg = tr.dmg * (0.6 + 0.8 * q); },
        end: (s, gg) => oneShot(gg, spr + '_golpe', s.x, s.y, { k: s.k, mid: true }) });
    },
  },
  'eclipse.sol': {
    end(g, pw, tr) {
      const p = g.player, e = crowd(g, 420, 150) || { x: p.x, y: p.y - 130 }, o = { x: e.x, y: e.y, size: 30, dead: false }, spr = pieceOf(pw, tr);
      cling(g, pw, spr, o, { dur: tr.dur, k: 1, up: 1.6, step: (gg, _, dt, me) => {
        if (!every(me, tr, dt)) return;
        for (const q of near(gg, o.x, o.y, tr.radius, tr.n)) {
          link(gg, [[o.x, o.y - 48], [q.x, q.y]], spr + '_rayo', '#ffd75a', { dur: 0.2, k: 0.8, additive: false });
          oneShot(gg, 'imp_luz', q.x, q.y, { k: 0.8, angle: rand(0, TAU) });
          hitEnemy(gg, q, pw, pw.stats.damage * tr.dmg, 0, 0, 0, true);
        }
      } });
    },
  },
  'magma.reguero': {
    tick(g, pw, tr, dt) {
      if (!every(pw, tr, dt) || !pw.orbs.length) return;
      pw.drip = ((pw.drip || 0) + 1) % pw.orbs.length;
      lay(g, pw, tr, ...pw.orbs[pw.drip], { born: 0.12, hit: (e) => applyStatus(e, 'burn', { dps: tr.burn, dur: 2 }) });
    },
  },
  'ventisca.granizo': {
    tick(g, pw, tr, dt, w) {
      if (!every(w, tr, dt)) return;
      const e = pick(near(g, w.x, w.y, w.radius * 1.2, 20)), spr = pieceOf(pw, tr), [x, y] = e ? [e.x, e.y] : around(w.x, w.y, w.radius * Math.sqrt(Math.random()));
      g.zones.push(new Strike(pw, x, y, { r: tr.radius, dmg: tr.dmg, delay: 0.3, spr: spr + '_golpe', fall: spr, bare: true }));
    },
  },
  'lanza_glacial.surco': {
    fly(g, pw, tr, b) {
      const a = Math.atan2(b.vy, b.vx);
      if (!b.ice || Math.abs(b.ice.a - a) > 0.05) { // si cambia de rumbo empieza otro tramo
        b.ice = new Strip(pw, b.x, b.y, a, { spr: pieceOf(pw, tr), len: 1, w: tr.width, dmg: tr.dmg, tick: tr.tick, dur: tr.dur, hit: (e) => applyStatus(e, 'slow', { factor: 0.5, dur: 1 }) });
        g.zones.push(b.ice);
      }
      b.ice.len = Math.hypot(b.x - b.ice.x, b.y - b.ice.y);
    },
  },
  'juicio.sentencia': {
    hit(g, pw, tr, e, b) {
      const l = b.marked || (b.marked = new Set());
      for (const o of l) if (o.dead) l.delete(o);
      if (e.dead || l.has(e) || l.size >= tr.max) return;
      l.add(e);
      cling(g, pw, pieceOf(pw, tr), e, { dur: 9, k: 1, up: 1.9, step: (gg, o, dt, c) => { if (b.dead) c.dead = true; } });
    },
    end(g, pw, tr, b) {
      let i = 0;
      for (const e of b.marked || []) later(g, 0.06 * i++, (gg) => { if (!e.dead) gg.zones.push(new Strike(pw, e.x, e.y, { r: tr.radius, dmg: tr.dmg, delay: 0.12, spr: pieceOf(pw, tr, '_golpe'), bare: true, plain: true })); });
    },
  },
  'incendio_forestal.arbol': {
    tick(g, pw, tr, dt, z) {
      if (!every(z, tr, dt, rand(0.2, 0.9))) return;
      const R = pw.stats.radius, e = pick(near(g, z.x, z.y, R * 0.6 + tr.radius, 30, (o) => Math.hypot(o.x - z.x, o.y - z.y) > R * 0.5));
      if (!e) return;
      const a = Math.atan2(e.y - z.y, e.x - z.x), [x, y] = around(z.x, z.y, R * 0.55, a), L = tr.radius, w = L * 0.3, spr = pieceOf(pw, tr);
      oneShot(g, spr + '_cae', x + (Math.cos(a) * L) / 2, y + (Math.sin(a) * L) / 2, { angle: a, r: L / 2 });
      later(g, 0.32, (gg) => { // tarda eso en caer
        lineHit(gg, x, y, a, L, w * 1.3, (o) => hitEnemy(gg, o, pw, pw.stats.damage * tr.dmg, 0, 0, 0, true));
        gg.zones.push(new Strip(pw, x, y, a, { spr, len: L, w, dmg: tr.burn, tick: tr.tick, dur: tr.dur, status: true, open: 0.01 }));
        gg.audio.impact('naturaleza'); gg.shakeScreen(2);
      });
    },
  },
  'nube_letal.respira': {
    tick(g, pw, tr, dt, w) {
      const R = w.radius * tr.reach;
      w.breath = (w.breath ?? tr.every * 0.6) - dt;
      if (w.breath > tr.time) return;
      if (!w.inhale) { w.inhale = true; w.pace = 0.3; loop(g, pieceOf(pw, tr, '_marca'), w, tr.time, { r: R }); }
      if (w.breath > 0) {
        g.grid.query(w.x, w.y, R, (e) => {
          const dx = w.x - e.x, dy = w.y - e.y, d = Math.hypot(dx, dy) || 1;
          if (e.boss || e.air || d > R + e.size || d < 14) return;
          e.x += (dx / d) * tr.pull * dt; e.y += (dy / d) * tr.pull * dt;
        });
        return;
      }
      w.breath += tr.every; w.inhale = false; w.pace = 1;
      g.zones.push(new Nova(pw, { x: w.x, y: w.y, from: 20, r: R, dur: 0.45, dmg: tr.dmg, kb: 120, spr: pieceOf(pw, tr) }));
      g.audio.impact('veneno');
    },
  },
  'pacto_sangre.murcielagos': {
    kill(g, pw, tr, e) {
      const spr = pieceOf(pw, tr);
      if (shards(g, pw, spr) >= tr.max) return;
      shard(g, pw, spr, e.x, e.y, rand(0, TAU), { speed: 340, turn: 9, life: 2.4, r: 11, dmg: tr.dmg, skip: e, range: 460, hit: (o) => fetchDrop(g, pw, spr, o.x, o.y, (gg) => gg.player.leech(tr.heal)) });
    },
  },
  'tormenta_magnetica.cerca': {
    tick(g, pw, tr, dt) {
      pw.fence = pieceOf(pw, tr);
      if (!every(pw, tr, dt) || pw.orbs.length < 2) return;
      pw.orbs.forEach(([x, y], i) => {
        const [bx, by] = pw.orbs[(i + 1) % pw.orbs.length];
        lineHit(g, x, y, Math.atan2(by - y, bx - x), Math.hypot(bx - x, by - y), 16, (e) => { hitEnemy(g, e, pw, pw.stats.damage * tr.dmg, 0, 0, 0, true); hitFx(g, pw, e, rand(0, TAU)); });
      });
    },
  },
  'lodo.manos': {
    tick(g, pw, tr, dt, z) {
      if (!every(z, tr, dt)) return;
      for (const e of near(g, z.x, z.y, pw.stats.radius * 0.9, tr.n, (o) => !o.boss && !o.elite && !(o.mem.mud > g.time))) {
        const { x, y } = e;
        e.mem.mud = g.time + tr.time * 2;
        cling(g, pw, pieceOf(pw, tr), e, { dur: tr.time, k: Math.max(0.8, e.size / 16), step: (gg, o, d, c) => {
          if (!o.air) { o.x = x; o.y = y; }
          if (every(c, { id: 'aprieta', every: 0.4 }, d)) hitEnemy(gg, o, pw, pw.stats.damage * tr.dmg, 0, 0, 0, true);
        } });
      }
    },
  },
  'choque_termico.vapor': {
    fire(g, pw, tr) { tr.left = tr.n; },
    hit(g, pw, tr, e) {
      if (tr.left <= 0 || Math.random() > 0.4) return; // salteado, para que no salgan todas pegadas a vos
      const z = lay(g, pw, tr, e.x, e.y, { high: true, gap: 1.4, glow: 0.05, tick0: 0.1, hit: (o) => applyStatus(o, 'burn', pw.stats.status.burn) });
      if (z.t === z.dur) tr.left--;
    },
  },
  'ascension.plumas': {
    tick(g, pw, tr, dt, b) {
      if (!every(b, tr, dt)) return;
      const d = rand(30, Math.min(b.range, 480)), side = Math.random() < 0.5 ? -1 : 1;
      shard(g, pw, pieceOf(pw, tr), b.x + Math.cos(b.angle) * d, b.y + Math.sin(b.angle) * d, b.angle + side * rand(0.9, 1.6), { speed: 300, turn: 7, life: 1.5, r: 10, pierce: 1, dmg: tr.dmg, range: 420 });
    },
  },
  'singularidad.disco': {
    tick(g, pw, tr, dt, z) {
      if (z.disk) return;
      z.disk = true;
      const R = pw.stats.radius * 0.72, a0 = rand(0, TAU), t0 = g.time;
      for (let i = 0; i < tr.n; i++) {
        const a = () => a0 + (i * TAU) / tr.n + (g.time - t0) * tr.spin;
        shard(g, pw, pieceOf(pw, tr), ...around(z.x, z.y, R, a()), 0, { speed: 0, life: 1.2, r: 16, pierce: 99, dmg: tr.dmg, spin: 3, fly: (s, d) => {
          again(s, d, 0.35);
          if (!z.dead) { s.life = 1; [s.x, s.y] = around(z.x, z.y, R, a()); } else if (!s.speed) { s.speed = 560; s.a = a() + 1.2; s.life = 0.8; }
        } });
      }
    },
  },
  'apocalipsis.cataclismo': {
    fire(g, pw, tr) {
      pw.rains = (pw.rains || 0) + 1;
      if (pw.rains < tr.rains) return;
      pw.rains = 0;
      const p = g.player, e = crowd(g, 420, 160), [x, y] = e ? [e.x, e.y] : around(p.x, p.y, 180), spr = pieceOf(pw, tr);
      g.zones.push(new Strike(pw, x, y, { r: tr.radius, dmg: tr.dmg, delay: tr.wait, kb: 260, spr: spr + '_golpe', fall: spr + '_cae', mark: spr + '_marca', land: (z, gg) => {
        for (const o of near(gg, x, y, z.r * 2, tr.n, (q) => Math.hypot(q.x - x, q.y - y) > z.r)) {
          link(gg, [[x, y], [o.x, o.y]], spr + '_rayo', '#ffe14a', { dur: 0.3 });
          oneShot(gg, 'imp_rayo', o.x, o.y, { angle: 0 });
          hitEnemy(gg, o, pw, pw.stats.damage * tr.bolt);
        }
        gg.zones.push(new Nova(pw, { x, y, from: z.r * 0.8, r: z.r * 2, dur: 0.5, dmg: tr.wind, kb: 220, plain: true, spr: spr + '_viento' }));
        gg.shakeScreen(7);
      } }));
    },
  },
  'pacto_helado.estatuas': {
    kill(g, pw, tr, e, plain) {
      if (plain || patches(g, pw, tr.id) >= tr.max) return;
      const spr = pieceOf(pw, tr);
      lay(g, pw, tr, e.x, e.y, { dmg: 0, high: true, born: 0.1, gap: 0, radius: 34, end: (z, gg) => {
        boom(gg, pw, z.x, z.y, tr.radius, pw.stats.damage * tr.dmg, { spr: spr + '_golpe', status: true, n: 8 });
        fan(gg, pw, spr + '_astilla', z.x, z.y, tr.n, rand(0, TAU), TAU, { speed: 380, life: 0.4, r: 8, dmg: tr.chip });
      } });
    },
  },
  'nucleo_planetario.lunas': {
    tick(g, pw, tr) {
      const o = pw.outer || (pw.outer = { spr: pieceOf(pw, tr), at: [], times: new Map() }), k = o.k = pw.stats.size / pw.def.base.size;
      o.at.length = 0;
      pw.orbs.forEach(([x, y], i) => {
        for (let j = 0; j < tr.n; j++) { const q = around(x, y, tr.reach * k, g.time * tr.spin + i * 1.3 + (j * TAU) / tr.n); o.at.push(q); orbHit(pw, q[0], q[1], { size: 11 * k, dmg: tr.dmg, times: o.times, plain: true }); }
      });
      if (o.times.size > 3000) o.times.clear();
    },
  },
  'ascension_total.anillos': {
    tick(g, pw, tr, dt, b) {
      if (!every(b, tr, dt, 0)) return;
      let d = 30;
      shard(g, pw, pieceOf(pw, tr), b.x, b.y, b.angle, { speed: 0, life: b.range / tr.speed, r: tr.radius, k: tr.radius / 74, pierce: 99, dmg: tr.dmg, kb: 90, glow: 0,
        fly: (s, t) => { d += tr.speed * t; if (b.dead) s.life = Math.min(s.life, 0.15); s.a = b.angle; s.x = b.x + Math.cos(b.angle) * d; s.y = b.y + Math.sin(b.angle) * d; } });
    },
  },
  'fin_de_los_tiempos.campanadas': {
    tick(g, pw, tr, dt, z) {
      if (!every(z, tr, dt)) return;
      z.toll = (z.toll || 0) + 1;
      g.zones.push(new Nova(pw, { x: z.x, y: z.y, from: 20, r: pw.stats.radius * (0.55 + 0.15 * z.toll), dur: 0.5, dmg: tr.dmg * z.toll, kb: 0, spr: pieceOf(pw, tr) }));
      g.audio.impact('vacio');
    },
  },
  'jardin_venenoso.escupen': {
    tick(g, pw, tr, dt, m) {
      if (!every(m, tr, dt, rand(0.2, 1))) return;
      const e = pick(near(g, m.x, m.y, tr.range, 6, (o) => Math.hypot(o.x - m.x, o.y - m.y) > pw.stats.radius + o.size)), spr = pieceOf(pw, tr);
      if (e) lob(g, pw, spr, m.x, m.y - 14, e.x, e.y, { t: 0.45, h: 50, land: (gg, x, y) => boom(gg, pw, x, y, tr.radius, pw.stats.damage * tr.dmg, { spr: spr + '_golpe', status: true, n: 4 }) });
    },
  },
};

function lavaBomb(g, pw, tr, x0, y0, x, y) {
  lob(g, pw, 'erupcion_bombas', x0, y0, x, y, { t: rand(0.45, 0.65), h: 100, spin: 8, land: (gg, lx, ly) => boom(gg, pw, lx, ly, tr.radius, pw.stats.damage * tr.dmg, { spr: 'erupcion_bombas_golpe', status: true, kb: 40, n: 5 }) });
}
