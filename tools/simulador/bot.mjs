// Dos formas de jugar:
//   bueno:  reacciona en 0,1 s, busca cofres, corazones y altares, y arma el equipo con criterio
//   nuevo:  reacciona en 0,3 s, ve menos lejos, elige cartas al azar y no usa altares
import { game, mesa, mod } from './juego.mjs';
const { hazardHits } = await mod('events.js');
const { POWERS } = await mod('data/powers.js');
const { SYNERGIES } = await mod('data/synergies.js');
const { EVOLUTIONS } = await mod('data/evolutions.js');

const DIRS = Array.from({ length: 16 }, (_, i) => [Math.cos(i * Math.PI / 8), Math.sin(i * Math.PI / 8)]).concat([[0, 0]]);
const PERFILES = {
  bueno: { cada: 3, ve: 260, altares: true, elige: elegirBien, habilidad: 0.75 },
  nuevo: { cada: 9, ve: 170, altares: false, elige: (o) => o[Math.floor(Math.random() * o.length)], habilidad: 0.45 },
};

function valorCarta(o) {
  const p = game.player;
  if (o.type === 'power') {
    if (!o.isNew) return 10 + o.level * 0.4 + (EVOLUTIONS.some((e) => e.power === o.id && p.items.some((i) => i.id === e.item)) ? 4 : 0);
    const el = POWERS[o.id].element, mio = p.powers.some((x) => x.def.element === el);
    const sin = SYNERGIES.some((s) => s.elements.includes(el) && s.elements.some((x) => x !== el && p.powers.some((w) => w.def.element === x)));
    return p.powers.length < 4 ? 12 + (sin && !mio ? 3 : 0) : 8;
  }
  if (o.type === 'element') return p.elements.size < 2 ? 11 : p.elements.size < 3 ? 9 : 4;
  if (o.type === 'stat') return { fuerza: 9.5, celeridad: 9.5, amplitud: 9, vitalidad: 9 }[o.id] || 5;
  if (o.type === 'item') return 5 + (EVOLUTIONS.some((e) => e.item === o.id && p.powers.some((x) => x.def.id === e.power)) ? 10 : 0) + ({ gris: 0, verde: 1, azul: 2, morado: 3, dorado: 4, rojo: 5, blanco: 6 }[o.rarity] || 0) - (o.id === 'calavera_maniaca' ? 8 : 0);
  return 1;
}
function elegirBien(ops) {
  let b = ops[0], v = -1;
  for (const o of ops) { const x = valorCarta(o); if (x > v) { v = x; b = o; } }
  return b;
}

let paso = [0, 0];
function meta(P, falta) {
  const p = game.player;
  let mejor = null, val = 0;
  const ver = (o, peso, max) => { const d = Math.hypot(o.x - p.x, o.y - p.y); if (d < max) { const v = peso / (d + 120); if (v > val) { val = v; mejor = o; } } };
  for (const c of game.chests) ver(c, 5, 1500);
  for (const h of game.hearts) ver(h, falta > 0.5 ? 9 : falta > 0.2 ? 4 : 0.2, 1100);
  for (const o of game.orbs) ver(o, { azul: 1, morado: 1.8, dorado: 3, rojo: 6 }[o.type], 700);
  if (P.altares && falta < 0.6) for (const a of game.altars) if (a.kind !== 'pozo' && !a.blocked && (a.kind === 'elemental' || game.player.hp > game.player.stats.maxHp * 0.7)) ver(a, 6, 1300);
  return mejor;
}

function decidir(P) {
  const p = game.player, sp = 220 * p.stats.speedMult, falta = 1 - p.hp / p.stats.maxHp;
  const cerca = [];
  game.grid.query(p.x, p.y, P.ve, (e) => { cerca.push(e, Math.hypot(e.x - p.x, e.y - p.y) - e.size); });
  const balas = game.enemyShots.filter((s) => Math.abs(s.x - p.x) < 220 && Math.abs(s.y - p.y) < 220);
  const m = meta(P, falta);
  let md = 0, mx = 0, my = 0;
  if (m) { mx = m.x - p.x; my = m.y - p.y; md = Math.hypot(mx, my) || 1; mx /= md; my /= md; }
  const enAltar = m && m.need && md < (m.r || 0) * 0.7;
  let mejor = DIRS[16], costo = Infinity;
  for (const d of DIRS) {
    let c = 0;
    for (const t of [0.15, 0.4, 0.75]) {
      const x = p.x + d[0] * sp * t, y = p.y + d[1] * sp * t;
      for (let i = 0; i < cerca.length; i += 2) {
        const e = cerca[i], q = Math.max(1, cerca[i + 1] + e.size);
        const av = Math.min(q, (e.status.stun ? 0 : e.speed) * t); // avanza hacia donde estoy ahora
        const ex = e.x + (p.x - e.x) / q * av, ey = e.y + (p.y - e.y) / q * av;
        const h = Math.hypot(ex - x, ey - y) - e.size - p.size;
        if (h < 70) c += (h < 4 ? 14 : (1 - h / 70) * 2) * (e.boss ? 3 : e.elite ? 1.6 : 1) / (0.5 + t);
      }
      for (const s of balas) if (Math.hypot(s.x + s.vx * t - x, s.y + s.vy * t - y) < s.size + p.size + 10) c += 12;
      for (const h of game.hazards) if (h.dmgPlayer > 0 && hazardHits(h, x, y, p.size + 8)) c += 40;
    }
    if (m) c -= enAltar ? (d === DIRS[16] ? 2 : 0) : (d[0] * mx + d[1] * my) * 3;
    c -= (d[0] * paso[0] + d[1] * paso[1]) * 0.8; // evita temblar
    if (c < costo) { costo = c; mejor = d; }
  }
  paso = mejor;
  return cerca;
}

// Dirección en la que camina el bot en este cuadro, para usarlo en otras mediciones.
export function caminar(perfil = 'bueno') {
  if (game.frame % PERFILES[perfil].cada === 0) decidir(PERFILES[perfil]);
  return { x: paso[0], y: paso[1] };
}

// Juega una partida entera. Devuelve un resumen.
export function jugar({ clase, mapa, perfil = 'bueno', dificultad = 0, modo = 'normal', mejoras = 0, hasta = 3000, cadaCuadro }) {
  const P = PERFILES[perfil], D = game.save.data;
  D.upgrades = {}; D.achievements = {}; D.unlockAll = true;
  if (mejoras) for (const [id, max] of [['vitalidad', 10], ['fuerza', 10], ['agilidad', 5], ['regeneracion', 5], ['corazones', 5], ['armadura', 5], ['area', 5], ['recarga', 5], ['suerte', 5], ['sabiduria', 5], ['codicia', 5], ['iman', 5], ['revivir', 1]]) D.upgrades[id] = Math.floor(max * mejoras);
  game.checkAchievements = () => {}; // los premios de logros no se mezclan en la medición
  game.startRun(clase, mapa, { difficulty: dificultad, mode: modo });
  const p = game.player, golpes = {}, jefes = [], vida = [], ultimos = [];
  const td = p.takeDamage.bind(p);
  p.takeDamage = (d) => { const h = p.hp; td(d); const l = h - p.hp; if (l > 0) { const f = (new Error().stack.split('\n')[2] || '').match(/(\w+)\.js:(\d+)/); const k = f ? (f[1] === 'events' ? 'zonas' : 'enemigos') : '?'; golpes[k] = (golpes[k] || 0) + l; ultimos.push([Math.round(game.time * 10) / 10, k + (f ? ':' + f[2] : ''), Math.round(l)]); if (ultimos.length > 8) ultimos.shift(); } };
  let eje = { x: 0, y: 0 }, vistos = 0, muertos = 0, tJefe = 0, min = 0;
  game.input.axis = () => eje;
  while (game.time < hasta) {
    if (game.state === 'levelup' || game.state === 'chest') { mesa.elegir(P.elige(mesa.cartas)); continue; }
    if (game.state === 'well') { game.closeWell(); continue; }
    if (game.state !== 'playing') break;
    game.frame++;
    if (game.frame % P.cada === 0) {
      const cerca = decidir(P);
      eje = { x: paso[0], y: paso[1] };
      if (p.skillCd <= 0 && (p.hp < p.stats.maxHp * P.habilidad || cerca.length > 36)) p.useSkill();
    }
    game.update(1 / 30);
    if (cadaCuadro) cadaCuadro(game);
    if (game.bossesSpawned > vistos) { vistos = game.bossesSpawned; tJefe = game.time; }
    if (game.bossesKilled > muertos) { muertos = game.bossesKilled; jefes.push(Math.round(game.time - tJefe)); }
    if (game.time / 60 >= min + 1) { min++; vida.push([min, p.level, Math.round(p.hp / p.stats.maxHp * 100), game.enemies.length]); }
  }
  for (const k in golpes) golpes[k] = Math.round(golpes[k]);
  return { clase, mapa, perfil, t: Math.round(game.time), gano: game.won, nivel: p.level, bajas: p.kills, oro: p.gold, jefes, aparecieron: vistos, golpes, vida, vidaMax: Math.round(p.stats.maxHp), ultimos };
}
