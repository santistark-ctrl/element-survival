// Características que ganan los poderes en los niveles 3 y 6. Los textos y los números están en `traits`
// (src/data/powers.js); acá está lo que hacen. La clave es `<poder>.<característica>` y cada función responde
// a un momento del poder, siempre con (g, pw, tr, a, b):
//   fire  -> se lanzó                    hit  -> golpeó al enemigo `a`      kill -> mató al enemigo `a`
//   tick  -> cada cuadro (`a` = dt, `b` = el errante, charco o haz)         fly  -> cada cuadro de un proyectil (`a`)
//   land  -> cayó o estalló en el suelo  end  -> terminó (`a` = lo que terminó)   hurt -> te lastimaron
// Bola de fuego, cadena de rayos y tornado tienen las suyas dentro de src/powers.js.
import { rand, dist2 } from './utils.js';
import { applyStatus } from './enemies.js';
import { oneShot } from './fxsprites.js';
import { hitEnemy, hitFx, near, boom, every, later, onDeath, lay, RingZone, Strip, shard, fan, lob, cling, hold, fetchDrop, link, pieceOf } from './pieces.js';
import { Projectile, Strike, Nova, Wanderer, Mine, slash, orbHit, canLift } from './powers.js';

const TAU = Math.PI * 2;
const around = (x, y, r, a = rand(0, TAU)) => [x + Math.cos(a) * r, y + Math.sin(a) * r];
const children = (g, cls, pw) => g.zones.reduce((n, z) => n + (z instanceof cls && z.power === pw && z.child && !z.dead ? 1 : 0), 0);
const light = (e) => !e.boss && !e.elite && e.size <= 22;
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
        lob(g, pw, spr, z.x, z.y, x, y, { t: rand(0.42, 0.62), h: 95, spin: 9, land: (gg, lx, ly) => boom(gg, pw, lx, ly, tr.radius, pw.stats.damage * tr.dmg, { spr: spr + '_golpe', kb: 50 }) });
      }
    },
  },

  // ═══ Rayo ═══
  'rayo_celeste.salta': {
    land(g, pw, tr, z) {
      for (const e of near(g, z.x, z.y, tr.radius, tr.n, (o) => Math.hypot(o.x - z.x, o.y - z.y) > z.r + o.size)) {
        link(g, [[z.x, z.y], [e.x, e.y]], pieceOf(pw, tr), pw.color, { dur: 0.26 });
        oneShot(g, 'imp_rayo', e.x, e.y, { k: 0.8, angle: 0 });
        hitEnemy(g, e, pw, pw.stats.damage * tr.dmg);
      }
    },
  },
  'rayo_celeste.rebote': { land(g, pw, tr, z) { g.zones.push(new Strike(pw, z.x, z.y, { r: z.r * tr.size, dmg: tr.dmg, delay: tr.wait, mark: pieceOf(pw, tr) })); } },
  'relampago_globular.chispazo': {
    tick(g, pw, tr, dt, w) {
      if (!every(w, tr, dt)) return;
      for (const e of near(g, w.x, w.y, tr.radius, tr.n, (o) => Math.hypot(o.x - w.x, o.y - w.y) > w.radius + o.size)) {
        link(g, [[w.x, w.y], [e.x, e.y]], pieceOf(pw, tr), pw.color, { dur: 0.24 });
        oneShot(g, 'imp_rayo', e.x, e.y, { k: 0.9, angle: 0 });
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
};

function lavaBomb(g, pw, tr, x0, y0, x, y) {
  lob(g, pw, 'erupcion_bombas', x0, y0, x, y, { t: rand(0.45, 0.65), h: 100, spin: 8, land: (gg, lx, ly) => boom(gg, pw, lx, ly, tr.radius, pw.stats.damage * tr.dmg, { spr: 'erupcion_bombas_golpe', status: true, kb: 40, n: 5 }) });
}
