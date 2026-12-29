// Ataques propios de los jefes: dos por jefe (tres el final). Todos avisan en el suelo antes de pegar.
// Las zonas son "hazards" (ver events.js) con distintas formas: circle, line, cone y ring (la dona se
// esquiva adentro o afuera). `p2` indica que el jefe ya está en la segunda fase.
import { rand, dist } from './utils.js';

const TAU = Math.PI * 2;
const ELEM = { titan_roca: 'tierra', reina_murcielago: 'aire', ojo_ancestral: 'sangre', coloso_espectral: 'espiritu', orbe_primordial: 'luz', dragon_igneo: 'fuego', gigante_escarcha: 'hielo', heraldo_vacio: 'vacio', avatar_ruina: 'sangre' };

function zone(g, e, h, delay, wait = 0) {
  g.hazards.push({ t: -wait, delay, dmgEnemy: 0, dmgPlayer: e.damage * 0.75, color: e.color, element: ELEM[e.type] || 'oscuridad', source: null, kind: 'boss', shape: 'circle', owner: e, ...h });
}
const circle = (g, e, x, y, r, delay, wait, o) => zone(g, e, { x, y, r, ...o }, delay, wait);
const line = (g, e, x, y, ang, len, w, delay, wait, o) => zone(g, e, { shape: 'line', x, y, ang, r: len, w, ...o }, delay, wait);
const cone = (g, e, ang, half, len, delay, wait, o) => zone(g, e, { shape: 'cone', x: e.x, y: e.y, ang, half, r: len, ...o }, delay, wait);
const ring = (g, e, x, y, r0, r1, delay, wait) => zone(g, e, { shape: 'ring', x, y, r0, r: r1 }, delay, wait);
const aim = (g, e) => Math.atan2(g.player.y - e.y, g.player.x - e.x);
// Hacia dónde va a estar el jugador dentro de `s` segundos si sigue caminando igual.
function ahead(g, s) {
  const p = g.player, v = p.moving ? 220 * p.stats.speedMult * s : 0;
  return { x: p.x + p.facing.x * v, y: p.y + p.facing.y * v };
}

// cast: segundos que el jefe se queda quieto preparando el ataque
export const BOSS_ATTACKS = {
  titan_roca: [
    { name: 'Fisuras', cast: 1.1, run(g, e, p2) { const a = aim(g, e), n = p2 ? 5 : 3; for (let i = 0; i < n; i++) line(g, e, e.x, e.y, a + (i - (n - 1) / 2) * 0.42, 760, 74, 1.1); } },
    { name: 'Derrumbe', cast: 0.7, run(g, e, p2) { const p = g.player; circle(g, e, p.x, p.y, 95, 1.1); for (let i = 0; i < (p2 ? 11 : 7); i++) { const a = rand(0, TAU), r = rand(130, 360); circle(g, e, p.x + Math.cos(a) * r, p.y + Math.sin(a) * r, 80, 1.1, 0.12 * i); } } },
  ],
  reina_murcielago: [
    { name: 'Picada', cast: 0.85, run(g, e, p2) { charge(g, e, p2 ? 3 : 2, 0.85, 700); } },
    { name: 'Chillido', cast: 1, run(g, e, p2) { const a = aim(g, e); cone(g, e, a, 0.62, 520, 1); if (p2) cone(g, e, a + Math.PI, 0.62, 520, 1, 0.5); } },
  ],
  ojo_ancestral: [
    { name: 'Mirada fulminante', cast: 1, run(g, e, p2) { const a = aim(g, e), n = p2 ? 3 : 2; for (let i = 0; i < n; i++) line(g, e, e.x, e.y, a + (i % 2 ? 0.3 : -0.3) * (i > 0 ? 1 : 0), 1000, 96, 1, i * 0.45, { track: 0.6 }); } },
    { name: 'Pupila', cast: 1.2, run(g, e, p2) { ring(g, e, e.x, e.y, 150, 520, 1.2); if (p2) circle(g, e, e.x, e.y, 175, 0.9, 1.2); } },
  ],
  coloso_espectral: [
    { name: 'Manos del más allá', cast: 0.8, run(g, e, p2) { for (const off of p2 ? [-0.35, 0, 0.35] : [0]) { const a = aim(g, e) + off; for (let i = 1; i <= 7; i++) circle(g, e, e.x + Math.cos(a) * i * 105, e.y + Math.sin(a) * i * 105, 72, 0.8, i * 0.13); } } },
    { name: 'Paso espectral', cast: 0.3, run(g, e, p2) { blink(g, e, 1.1, p2 ? 190 : 150); } },
  ],
  orbe_primordial: [
    { name: 'Cruz solar', cast: 1.1, run(g, e, p2) { const a = rand(0, TAU); for (let k = 0; k < (p2 ? 3 : 2); k++) for (let i = 0; i < 4; i++) line(g, e, e.x, e.y, a + k * 0.4 + (i * TAU) / 4, 800, 84, 1.1, k * 0.75); } },
    { name: 'Colapso', cast: 1.3, run(g, e, p2) { circle(g, e, e.x, e.y, 210, 1.1); ring(g, e, e.x, e.y, 210, 420, 1, 0.8); if (p2) ring(g, e, e.x, e.y, 420, 640, 1, 1.6); } },
  ],
  dragon_igneo: [
    { name: 'Aliento de fuego', cast: 1, run(g, e, p2) { const a = aim(g, e); cone(g, e, a, p2 ? 0.55 : 0.42, 560, 1); for (let i = 0; i < 4; i++) circle(g, e, e.x + Math.cos(a + (i % 2 ? 0.2 : -0.2)) * (170 + i * 110), e.y + Math.sin(a + (i % 2 ? 0.2 : -0.2)) * (170 + i * 110), 62, 1.05, 0, { stay: p2 ? 5 : 3.5 }); } },
    { name: 'Bombardeo', cast: 0.5, run(g, e, p2) { const p = g.player, f = Math.atan2(p.facing.y, p.facing.x); for (let i = -1; i < (p2 ? 7 : 5); i++) circle(g, e, p.x + Math.cos(f) * i * 120, p.y + Math.sin(f) * i * 120, 85, 1.1, (i + 1) * 0.16, i % 3 === 1 ? { stay: 3 } : null); } },
  ],
  gigante_escarcha: [
    { name: 'Onda glacial', cast: 1.1, run(g, e, p2) { for (let i = 0; i < (p2 ? 4 : 3); i++) ring(g, e, e.x, e.y, 80 + i * 170, 80 + (i + 1) * 170, 1, i * 0.6); } },
    { name: 'Estalactitas', cast: 0.4, run(g, e, p2) { for (let i = 0; i < (p2 ? 8 : 5); i++) circle(g, e, 0, 0, 88, 0.85, i * 0.42, { follow: true }); } },
  ],
  heraldo_vacio: [
    { name: 'Grietas del vacío', cast: 0.8, run(g, e, p2) { const p = g.player; for (let i = 0; i < (p2 ? 7 : 5); i++) { const a = rand(0, TAU), o = rand(-140, 140); line(g, e, p.x - Math.cos(a) * 520 - Math.sin(a) * o, p.y - Math.sin(a) * 520 + Math.cos(a) * o, a, 1040, 62, 1.15, i * 0.2); } } },
    { name: 'Horizonte de sucesos', cast: 1.7, run(g, e, p2) { e.pullT = 1.6; e.pullF = p2 ? 150 : 115; circle(g, e, e.x, e.y, p2 ? 300 : 250, 1.7); } },
  ],
  avatar_ruina: [
    { name: 'Juicio de la ruina', cast: 1.1, run(g, e, p2) { const a = aim(g, e); for (let i = 0; i < 8; i++) line(g, e, e.x, e.y, a + (i * TAU) / 8, 900, 78, 1.1); if (p2) for (let i = 0; i < 8; i++) line(g, e, e.x, e.y, a + ((i + 0.5) * TAU) / 8, 900, 78, 1, 0.9); } },
    { name: 'Tierra quemada', cast: 0.6, run(g, e, p2) { for (let i = 0; i < (p2 ? 7 : 5); i++) circle(g, e, 0, 0, 92, 0.9, i * 0.4, { follow: true, stay: 4 }); } },
    { name: 'Sello final', cast: 1.4, run(g, e, p2) { ring(g, e, e.x, e.y, 170, 380, 1.3); circle(g, e, e.x, e.y, 170, 1, 1.1); ring(g, e, e.x, e.y, 380, 600, 1, 1.1); if (p2) charge(g, e, 2, 0.8, 640, 2.2); } },
  ],
};

// Embestidas encadenadas: cada una marca su carril antes de salir.
function charge(g, e, n, delay, len, wait = 0) { e.charges = { n, delay, len, wait, t: 0 }; }
function updateCharge(g, e, dt) {
  const c = e.charges;
  if (c.wait > 0) { c.wait -= dt; return false; }
  if (!c.on) {
    if (c.n-- <= 0) { e.charges = null; e.castPose = false; return false; }
    c.on = true; c.t = 0; c.ang = aim(g, e);
    line(g, e, e.x, e.y, c.ang, c.len, e.size * 1.5, c.delay, 0, { dmgPlayer: 0, quiet: true });
  }
  c.t += dt;
  if (c.t >= c.delay) {
    const sp = c.len / 0.4;
    e.x += Math.cos(c.ang) * sp * dt; e.y += Math.sin(c.ang) * sp * dt; e.dashT = 0.05;
    if (c.t >= c.delay + 0.4) { c.on = false; g.addRing(e.x, e.y, e.size, e.size * 2.2, e.color, 0.3); }
  }
  return true;
}

// Desaparece y vuelve a aparecer donde va a estar el jugador, con una explosión.
function blink(g, e, delay, r) {
  const q = ahead(g, 0.45);
  circle(g, e, q.x, q.y, r, delay);
  g.addRing(e.x, e.y, e.size * 1.5, e.size * 0.3, e.color, 0.4);
  e.blink = { x: q.x, y: q.y, t: delay };
}

// Devuelve true si el jefe está ocupado (no camina).
export function updateBossAttacks(g, e, dt) {
  const list = BOSS_ATTACKS[e.type];
  if (!list) return false;
  const p = g.player;
  if (e.pullT > 0) { // el vacío arrastra al jugador
    e.pullT -= dt;
    const d = dist(p.x, p.y, e.x, e.y);
    if (d > 40 && p.dashT <= 0) { p.x += ((e.x - p.x) / d) * e.pullF * dt; p.y += ((e.y - p.y) / d) * e.pullF * dt; }
    if (Math.random() < dt * 40) { const a = rand(0, TAU); g.particles.emit(e.x + Math.cos(a) * 260, e.y + Math.sin(a) * 260, 1, { colors: [e.color, '#ea80fc'], speed: 5, life: [0.4, 0.6], size: [2, 4], add: true }); }
  }
  if (e.blink) {
    e.blink.t -= dt;
    if (e.blink.t <= 0) { e.x = e.blink.x; e.y = e.blink.y; e.blink = null; e.spawnT = 0; }
    return true;
  }
  if (e.charges && updateCharge(g, e, dt)) return true;
  if (e.castT > 0) { e.castT -= dt; e.atkT = 0.3; if (e.castT <= 0) e.castPose = false; return true; }
  e.skillCd = (e.skillCd ?? 3) - dt;
  if (e.skillCd > 0 || dist(p.x, p.y, e.x, e.y) > 780) return false;
  const at = list[(e.skillN = (e.skillN ?? Math.floor(rand(0, list.length))) + 1) % list.length];
  e.skillCd = (e.phase2 ? 3.6 : 5.2) + at.cast;
  e.castT = at.cast; e.atkT = 0.45; e.castPose = true;
  at.run(g, e, e.phase2);
  g.addText(e.x, e.y - e.size - 34, at.name, '#ff8a94', 17);
  g.audio.play('bossCast');
  return true;
}
