// Características que ganan los poderes en los niveles 3 y 6. Los textos y los números están en `traits`
// (src/data/powers.js); acá está lo que hacen. La clave es `<poder>.<característica>` y cada función responde
// a un momento del poder, siempre con (g, pw, tr, a, b):
//   fire  -> se lanzó                    hit  -> golpeó al enemigo `a`      kill -> mató al enemigo `a`
//   tick  -> cada cuadro (`a` = dt, `b` = el errante, charco o haz)         fly  -> cada cuadro de un proyectil (`a`)
//   land  -> cayó o estalló en el suelo  end  -> terminó (`a` = lo que terminó)   hurt -> te lastimaron
// Bola de fuego, cadena de rayos y tornado tienen las suyas dentro de src/powers.js.
import { rand } from './utils.js';
import { applyStatus } from './enemies.js';
import { oneShot } from './fxsprites.js';
import { hitEnemy, near, boom, every, lay, fan, lob, link, pieceOf } from './pieces.js';
import { Strike, Nova } from './powers.js';

const TAU = Math.PI * 2;
const around = (x, y, r, a = rand(0, TAU)) => [x + Math.cos(a) * r, y + Math.sin(a) * r];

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
};
