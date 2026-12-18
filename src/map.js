// Mapa infinito sin obstáculos. El suelo se genera por código en trozos de 512×512
// que se dibujan una sola vez y se guardan: terreno con ruido, textura fina y decoración
// sombreada. Lo que se mueve (velas, lava, runas, brasas) se dibuja aparte cada cuadro
// y además enciende luces en el mapa de luces.
import { ASSETS } from './assets.js';
import { fbm, hash2, parseColor, mix, rgb, makeCanvas } from './gfx.js';

const CH = 512;          // lado de un trozo en píxeles del mundo
const NOISE = 8;         // un píxel de ruido cada 8 del mundo (luego se suaviza)
const MAX_CHUNKS = 48;
const TAU = Math.PI * 2;

const clamp01 = (v) => (v < 0 ? 0 : v > 1 ? 1 : v);
const sstep = (a, b, v) => { const t = clamp01((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const P = (c) => parseColor(c);

// ─── Paletas extra por estilo (siempre oscuras, nunca blanco) ───
const EXTRA = {
  grass: { dirt: '#3f3524', dirt2: '#54452d', moss: '#41783f', bark: '#4a3326', bark2: '#6b4a34', leaf: '#2f6b35', leaf2: '#4f9a4a' },
  stone: { mortar: '#141119', moss: '#37443a', bone: '#9c9184', wax: '#b9ac8f' },
  lava: { rock: '#24191a', rock2: '#3a2a26', crust: '#2b0f08', glow: '#ff6d00', hot: '#ffb04a' },
  ice: { snow: '#405b7d', snow2: '#567499', deep: '#0b2238', crystal: '#6fb6d6', crystal2: '#2f6f93' },
  void: { neb1: '#2c1257', neb2: '#0f2357', rock: '#1d1633', rock2: '#2e2450', rune: '#9e6cff', star: '#b9a2ff' },
};

// ─── Texturas finas repetibles (una por estilo) ───
const grainCache = new Map();
function grainTile(style, c) {
  if (grainCache.has(style)) return grainCache.get(style);
  const S = 256;
  const g = makeCanvas(S, S);
  const x = g.getContext('2d');
  let seed = 7;
  const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
  // dibuja en las 9 copias para que la textura empalme sin costuras
  const wrap = (fn) => { for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { x.save(); x.translate(dx, dy); fn(); x.restore(); } };
  if (style === 'grass') {
    const dark = rgb(mix(P(c.bg), [0, 0, 0], 0.45)), light = rgb(mix(P(c.decor), [210, 240, 160], 0.25));
    for (let i = 0; i < 900; i++) {
      const px = rnd() * S, py = rnd() * S, h = 3 + rnd() * 6, lean = (rnd() - 0.5) * 4, col = rnd() < 0.55 ? dark : light, al = 0.16 + rnd() * 0.12;
      wrap(() => {
        x.strokeStyle = col; x.globalAlpha = al; x.lineWidth = 1;
        x.beginPath(); x.moveTo(px, py); x.quadraticCurveTo(px + lean * 0.3, py - h * 0.6, px + lean, py - h); x.stroke();
      });
    }
  } else if (style === 'lava') {
    for (let i = 0; i < 1400; i++) {
      const px = rnd() * S, py = rnd() * S, r = 0.6 + rnd() * 1.6, k = rnd();
      const col = k < 0.04 ? 'rgba(255,120,40,0.35)' : k < 0.5 ? 'rgba(0,0,0,0.22)' : 'rgba(120,90,80,0.12)';
      wrap(() => { x.fillStyle = col; x.fillRect(px, py, r, r); });
    }
  } else if (style === 'ice') {
    for (let i = 0; i < 160; i++) {
      const px = rnd() * S, py = rnd() * S, a = rnd() * TAU, l = 6 + rnd() * 22, col = rnd() < 0.5 ? 'rgba(150,210,240,0.13)' : 'rgba(5,15,30,0.18)';
      wrap(() => {
        x.strokeStyle = col; x.lineWidth = 0.8;
        x.beginPath(); x.moveTo(px, py); x.lineTo(px + Math.cos(a) * l, py + Math.sin(a) * l); x.stroke();
      });
    }
    for (let i = 0; i < 600; i++) { const px = rnd() * S, py = rnd() * S; wrap(() => { x.fillStyle = 'rgba(160,215,240,0.12)'; x.fillRect(px, py, 1, 1); }); }
  } else if (style === 'void') {
    for (let i = 0; i < 900; i++) {
      const px = rnd() * S, py = rnd() * S, col = rnd() < 0.7 ? 'rgba(0,0,0,0.25)' : 'rgba(150,110,255,0.14)', w = 1 + rnd(), h = 1 + rnd();
      wrap(() => { x.fillStyle = col; x.fillRect(px, py, w, h); });
    }
  } else {
    for (let i = 0; i < 1600; i++) {
      const px = rnd() * S, py = rnd() * S, r = 0.6 + rnd() * 1.4, col = rnd() < 0.6 ? 'rgba(0,0,0,0.22)' : 'rgba(170,160,200,0.1)';
      wrap(() => { x.fillStyle = col; x.fillRect(px, py, r, r); });
    }
  }
  grainCache.set(style, g);
  return g;
}

// ─── Color del terreno en un punto del mundo ───
function terrainColor(style, c, wx, wy) {
  const n = fbm(wx / 430, wy / 430, 4, 11);
  const d = fbm(wx / 120, wy / 120, 3, 23);
  const e = EXTRA[style] || EXTRA.stone;
  let col;
  if (style === 'grass') {
    col = mix(P(c.patch), P(c.patch2), sstep(0.32, 0.7, n));
    col = mix(col, P(e.leaf2), sstep(0.58, 0.85, d) * 0.22);
    const dirt = fbm(wx / 650, wy / 650, 3, 41);
    col = mix(col, mix(P(e.dirt), P(e.dirt2), d), sstep(0.62, 0.74, dirt) * 0.85);
  } else if (style === 'lava') {
    col = mix(P(e.rock), P(e.rock2), sstep(0.3, 0.75, n));
    const ridge = 1 - Math.abs(fbm(wx / 260, wy / 260, 3, 5) * 2 - 1);
    col = mix(col, [78, 24, 12], sstep(0.93, 0.985, ridge) * 0.8);
    col = mix(col, [10, 6, 6], sstep(0.55, 0.8, d) * 0.35);
  } else if (style === 'ice') {
    col = mix(P(c.patch), P(c.patch2), sstep(0.3, 0.72, n));
    const snow = fbm(wx / 520, wy / 520, 4, 31);
    col = mix(col, mix(P(e.snow), P(e.snow2), d), sstep(0.56, 0.7, snow) * 0.9);
    col = mix(col, P(e.deep), sstep(0.68, 0.8, 1 - snow) * 0.45);
  } else if (style === 'void') {
    col = mix(P(c.bg), P(c.patch2), sstep(0.3, 0.8, n));
    const neb = fbm(wx / 700, wy / 700, 4, 9), neb2 = fbm(wx / 900, wy / 900, 3, 19);
    col = mix(col, P(e.neb1), Math.pow(sstep(0.45, 0.85, neb), 1.5) * 0.75);
    col = mix(col, P(e.neb2), Math.pow(sstep(0.5, 0.85, neb2), 1.5) * 0.6);
  } else {
    col = mix(P(c.patch), P(c.patch2), sstep(0.3, 0.75, n));
    col = mix(col, P(e.moss), sstep(0.64, 0.8, fbm(wx / 380, wy / 380, 3, 13)) * 0.5);
  }
  return col;
}

// ─── Utilidades de dibujo con volumen (luz desde arriba a la izquierda) ───
function shadow(x, px, py, rx, ry, a = 0.45) {
  const g = x.createRadialGradient(px, py, 0, px, py, rx);
  g.addColorStop(0, `rgba(4,2,10,${a})`);
  g.addColorStop(1, 'rgba(4,2,10,0)');
  x.save(); x.translate(px, py); x.scale(1, ry / rx); x.translate(-px, -py);
  x.fillStyle = g; x.beginPath(); x.arc(px, py, rx, 0, TAU); x.fill();
  x.restore();
}
function lit(x, px, py, r, col, k = 0.35) {
  const b = P(col);
  const g = x.createRadialGradient(px - r * 0.35, py - r * 0.4, r * 0.05, px, py, r * 1.15);
  g.addColorStop(0, rgb(mix(b, [255, 235, 200], k)));
  g.addColorStop(0.55, rgb(b));
  g.addColorStop(1, rgb(mix(b, [8, 4, 16], 0.55)));
  return g;
}
function rock(x, px, py, r, col, rnd, sides = 7) {
  shadow(x, px + r * 0.25, py + r * 0.55, r * 1.25, r * 0.55, 0.5);
  x.beginPath();
  for (let i = 0; i < sides; i++) {
    const a = (i / sides) * TAU, rr = r * (0.78 + rnd() * 0.32);
    const qx = px + Math.cos(a) * rr, qy = py + Math.sin(a) * rr * 0.72;
    i ? x.lineTo(qx, qy) : x.moveTo(qx, qy);
  }
  x.closePath();
  x.fillStyle = lit(x, px, py, r, col, 0.3); x.fill();
  x.strokeStyle = rgb(mix(P(col), [6, 3, 12], 0.7)); x.lineWidth = 1; x.stroke();
  x.fillStyle = rgb(mix(P(col), [255, 235, 200], 0.28), 0.6);
  x.beginPath(); x.ellipse(px - r * 0.3, py - r * 0.3, r * 0.32, r * 0.14, -0.4, 0, TAU); x.fill();
}
function tuft(x, px, py, s, c1, c2, rnd) {
  const n = 5 + ((rnd() * 4) | 0);
  shadow(x, px, py + 1, s * 0.7, s * 0.22, 0.35);
  for (let i = 0; i < n; i++) {
    const bx = px + (i - n / 2) * s * 0.14, h = s * (0.6 + rnd() * 0.6), lean = (rnd() - 0.5) * s * 0.8, w = s * 0.07;
    const g = x.createLinearGradient(bx, py, bx + lean, py - h);
    g.addColorStop(0, c1); g.addColorStop(1, c2);
    x.fillStyle = g;
    x.beginPath(); x.moveTo(bx - w, py); x.quadraticCurveTo(bx + lean * 0.2, py - h * 0.6, bx + lean, py - h); x.quadraticCurveTo(bx + lean * 0.3, py - h * 0.5, bx + w, py); x.closePath(); x.fill();
  }
}

// ─── Decoración por estilo: dibuja en el trozo y anota lo animado ───
function decorate(style, c, x, ox, oy, rnd, anims) {
  const e = EXTRA[style] || EXTRA.stone;
  const CELL = 64;
  const items = [];
  // celdas con un margen alrededor, para que lo que cruza el borde aparezca en los dos trozos
  for (let gy = -1; gy <= CH / CELL; gy++) {
    for (let gx = -1; gx <= CH / CELL; gx++) {
      const wx = ox + gx * CELL, wy = oy + gy * CELL;
      const px = gx * CELL + hash2(wx, wy, 4) * CELL, py = gy * CELL + hash2(wx, wy, 5) * CELL;
      const inside = px >= 0 && px < CH && py >= 0 && py < CH;
      items.push({ h: hash2(wx, wy, 3), h2: hash2(wx, wy, 6), px, py, inside, wx, wy });
    }
  }
  items.sort((a, b) => a.py - b.py); // lo de más abajo se dibuja encima

  // capa 1: manchas grandes (charcos, pozos de lava, placas de hielo, grietas al vacío)
  if (style !== 'stone') for (let gy = -1; gy <= CH / 256; gy++) for (let gx = -1; gx <= CH / 256; gx++) {
    const wx = Math.floor(ox / 256) * 256 + gx * 256, wy = Math.floor(oy / 256) * 256 + gy * 256;
    const h = hash2(wx, wy, 77);
    if (h > 0.32) continue;
    const px = wx - ox + hash2(wx, wy, 78) * 256, py = wy - oy + hash2(wx, wy, 79) * 256;
    const inside = px >= 0 && px < CH && py >= 0 && py < CH;
    const r = 34 + hash2(wx, wy, 80) * 46;
    let s2 = (hash2(wx, wy, 83) * 2147483646 + 1) | 0;
    const rr = () => { s2 = (s2 * 16807) % 2147483647; return s2 / 2147483647; };
    if (style === 'grass') {
      // charco: borde de barro, agua profunda en el centro, reflejos
      x.fillStyle = rgb(P(e.dirt), 0.85);
      x.beginPath(); x.ellipse(px, py, r * 1.12, r * 0.66, 0.2, 0, TAU); x.fill();
      const g = x.createRadialGradient(px - r * 0.2, py - r * 0.15, r * 0.1, px, py, r);
      g.addColorStop(0, rgb(mix(P(c.water), [90, 150, 190], 0.25)));
      g.addColorStop(0.7, c.water);
      g.addColorStop(1, rgb(mix(P(c.water), [5, 10, 20], 0.5)));
      x.fillStyle = g;
      x.beginPath(); x.ellipse(px, py, r, r * 0.58, 0.2, 0, TAU); x.fill();
      x.strokeStyle = 'rgba(140,200,235,0.28)'; x.lineWidth = 1.5;
      for (let i = 0; i < 3; i++) { x.beginPath(); x.ellipse(px - r * 0.15 + i * 6, py - r * 0.12 + i * 7, r * (0.45 - i * 0.1), r * 0.08, 0.2, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); }
      if (h < 0.15) {
        x.fillStyle = e.leaf; x.beginPath(); x.arc(px + r * 0.35, py + r * 0.1, 7, 0.4, TAU - 0.2); x.lineTo(px + r * 0.35, py + r * 0.1); x.fill();
        x.fillStyle = c.flower2 || '#f48fb1'; x.beginPath(); x.arc(px + r * 0.35, py + r * 0.06, 2.2, 0, TAU); x.fill();
      }
    } else if (style === 'lava') {
      x.fillStyle = e.crust;
      x.beginPath(); x.ellipse(px, py, r * 1.15, r * 0.7, 0.3, 0, TAU); x.fill();
      const g = x.createRadialGradient(px, py, 0, px, py, r);
      g.addColorStop(0, e.hot); g.addColorStop(0.45, c.water); g.addColorStop(0.85, '#8a1d06'); g.addColorStop(1, 'rgba(60,10,4,0)');
      x.save(); x.translate(px, py); x.scale(1, 0.6); x.translate(-px, -py);
      x.fillStyle = g; x.beginPath(); x.arc(px, py, r, 0, TAU); x.fill();
      x.restore();
      x.fillStyle = 'rgba(30,10,6,0.75)';
      for (let i = 0; i < 4; i++) { const a = rr() * TAU, d = rr() * r * 0.55; x.beginPath(); x.ellipse(px + Math.cos(a) * d, py + Math.sin(a) * d * 0.6, 4 + rr() * 6, 2 + rr() * 3, rr(), 0, TAU); x.fill(); }
      if (inside) anims.push({ k: 'pool', x: ox + px, y: oy + py, r, s: hash2(wx, wy, 81) * 10 });
    } else if (style === 'ice') {
      const g = x.createLinearGradient(px - r, py - r * 0.6, px + r, py + r * 0.6);
      g.addColorStop(0, rgb(mix(P(c.water), [90, 160, 200], 0.35)));
      g.addColorStop(1, rgb(mix(P(c.water), [2, 8, 18], 0.4)));
      x.fillStyle = g;
      x.beginPath(); x.ellipse(px, py, r * 1.1, r * 0.62, 0.25, 0, TAU); x.fill();
      x.strokeStyle = 'rgba(140,210,240,0.35)'; x.lineWidth = 1.2; x.stroke();
      x.strokeStyle = 'rgba(170,225,250,0.3)'; x.lineWidth = 2;
      x.beginPath(); x.moveTo(px - r * 0.55, py + r * 0.05); x.lineTo(px - r * 0.1, py - r * 0.2); x.stroke();
      x.beginPath(); x.moveTo(px - r * 0.3, py + r * 0.2); x.lineTo(px + r * 0.05, py); x.stroke();
      if (inside) anims.push({ k: 'glint', x: ox + px - r * 0.3, y: oy + py - r * 0.1, r, s: h * 20 });
    } else if (style === 'void') {
      x.fillStyle = 'rgba(3,1,8,0.95)';
      x.beginPath();
      for (let i = 0; i <= 12; i++) { const a = (i / 12) * TAU, q = r * (0.55 + hash2(wx + (i % 12), wy, 82) * 0.5); x.lineTo(px + Math.cos(a) * q, py + Math.sin(a) * q * 0.55); }
      x.fill();
      x.strokeStyle = 'rgba(158,108,255,0.45)'; x.lineWidth = 1.5; x.stroke();
      for (let i = 0; i < 9; i++) { x.fillStyle = i % 3 ? 'rgba(185,162,255,0.7)' : 'rgba(120,170,255,0.7)'; x.fillRect(px + (rr() - 0.5) * r * 0.9, py + (rr() - 0.5) * r * 0.4, 1.4, 1.4); }
      if (inside) anims.push({ k: 'rift', x: ox + px, y: oy + py, r, s: h * 20 });
    }
  }

  // capa 2: losas de la cripta
  if (style === 'stone') {
    const S = 64;
    const j0 = Math.floor(oy / S) - 1, j1 = Math.floor((oy + CH) / S) + 1;
    for (let j = j0; j <= j1; j++) {
      const shift = (j & 1) * S * 0.5;
      const i0 = Math.floor((ox - shift) / S) - 1, i1 = Math.floor((ox + CH - shift) / S) + 1;
      for (let i = i0; i <= i1; i++) {
        const wx = i * S + shift, wy = j * S;
        const hh = hash2(i, j, 91);
        if (hh < 0.06) continue; // losa faltante: se ve la tierra
        const lx = wx - ox, ly = wy - oy;
        const base = mix(P(c.patch2), P(c.decor), hash2(i, j, 92) * 0.55);
        const tone = mix(base, [0, 0, 0], fbm(wx / 300, wy / 300, 2, 3) * 0.35);
        x.fillStyle = rgb(tone);
        x.beginPath(); x.roundRect(lx + 2, ly + 2, S - 4, S - 4, 5); x.fill();
        x.fillStyle = 'rgba(190,175,230,0.08)'; x.fillRect(lx + 4, ly + 3, S - 10, 2); x.fillRect(lx + 3, ly + 4, 2, S - 10);
        x.fillStyle = 'rgba(0,0,0,0.3)'; x.fillRect(lx + 5, ly + S - 5, S - 9, 2.5); x.fillRect(lx + S - 5, ly + 5, 2.5, S - 9);
        if (hh > 0.82) {
          x.strokeStyle = 'rgba(8,5,14,0.7)'; x.lineWidth = 1.2;
          x.beginPath(); x.moveTo(lx + 8 + hash2(i, j, 93) * 20, ly + 4); x.lineTo(lx + 26, ly + 30); x.lineTo(lx + 22, ly + 44); x.lineTo(lx + 40, ly + S - 4); x.stroke();
        }
        if (hash2(i, j, 94) < 0.18) { x.fillStyle = rgb(P(e.moss), 0.55); x.beginPath(); x.ellipse(lx + (hash2(i, j, 95) > 0.5 ? 6 : S - 8), ly + S * 0.5, 7, 16, 0, 0, TAU); x.fill(); }
      }
    }
    // textura fina por encima de las losas
    const pat = x.createPattern(grainTile('stone', c), 'repeat');
    x.save(); x.translate(-(ox % 256 + 256) % 256, -(oy % 256 + 256) % 256);
    x.globalAlpha = 0.7; x.fillStyle = pat; x.fillRect(0, 0, CH + 256, CH + 256);
    x.restore();
  }

  // capa 3: detalles con volumen (cada uno con su propio azar, así empalma entre trozos)
  for (const it of items) {
    const { h, h2, px, py, inside, wx: cwx, wy: cwy } = it;
    let s3 = (hash2(cwx, cwy, 7) * 2147483646 + 1) | 0;
    rnd = () => { s3 = (s3 * 16807) % 2147483647; return s3 / 2147483647; };
    const wx = ox + px, wy = oy + py;
    const anim = (o) => { if (inside) anims.push(o); };
    if (style === 'grass') {
      if (h < 0.34) tuft(x, px, py, 9 + h2 * 9, rgb(mix(P(c.patch), [0, 0, 0], 0.3)), h2 < 0.5 ? c.decor : c.decor2, rnd);
      else if (h < 0.42) {
        for (let i = 0; i < 3; i++) {
          const fx = px + (rnd() - 0.5) * 16, fy = py + (rnd() - 0.5) * 8;
          x.strokeStyle = e.leaf; x.lineWidth = 1.2; x.beginPath(); x.moveTo(fx, fy); x.lineTo(fx, fy - 7); x.stroke();
          const fc = (h2 + i * 0.3) % 1 < 0.5 ? c.flower : c.flower2 || '#f48fb1';
          for (let j = 0; j < 5; j++) { const a = (j / 5) * TAU, qx = fx + Math.cos(a) * 2.4, qy = fy - 7 + Math.sin(a) * 2.4; x.fillStyle = lit(x, qx, qy, 2, fc, 0.25); x.beginPath(); x.arc(qx, qy, 1.9, 0, TAU); x.fill(); }
          x.fillStyle = '#6d4c1a'; x.beginPath(); x.arc(fx, fy - 7, 1.2, 0, TAU); x.fill();
        }
      } else if (h < 0.48) rock(x, px, py, 6 + h2 * 9, c.stone, rnd);
      else if (h < 0.53) {
        shadow(x, px + 4, py + 6, 22, 8, 0.5);
        for (let i = 0; i < 6; i++) {
          const bx = px + Math.cos(i * 1.1) * 9, by = py - 4 + Math.sin(i * 1.7) * 5, br = 8 + rnd() * 4;
          x.fillStyle = lit(x, bx, by, br, i % 2 ? e.leaf : rgb(mix(P(e.leaf), P(e.leaf2), 0.4)), 0.25);
          x.beginPath(); x.arc(bx, by, br, 0, TAU); x.fill();
        }
        if (h2 < 0.4) for (let i = 0; i < 4; i++) { x.fillStyle = '#a3172f'; x.beginPath(); x.arc(px + (rnd() - 0.5) * 18, py - 6 + (rnd() - 0.5) * 10, 1.8, 0, TAU); x.fill(); }
      } else if (h < 0.55) {
        const L = 26 + h2 * 16;
        shadow(x, px + 3, py + 6, L * 0.6, 6, 0.55);
        const g = x.createLinearGradient(px, py - 7, px, py + 7);
        g.addColorStop(0, e.bark2); g.addColorStop(0.5, e.bark); g.addColorStop(1, '#22160f');
        x.fillStyle = g; x.beginPath(); x.roundRect(px - L / 2, py - 6, L, 12, 6); x.fill();
        x.fillStyle = '#7a5a3e'; x.beginPath(); x.ellipse(px + L / 2, py, 4, 6, 0, 0, TAU); x.fill();
        x.strokeStyle = '#4a3326'; x.lineWidth = 1; x.beginPath(); x.ellipse(px + L / 2, py, 2, 3.2, 0, 0, TAU); x.stroke();
        x.fillStyle = rgb(P(e.moss), 0.8); x.beginPath(); x.ellipse(px - L * 0.15, py - 5, L * 0.22, 3, 0, Math.PI, TAU); x.fill();
      } else if (h < 0.58) {
        for (let i = 0; i < 3; i++) {
          const mx = px + i * 6 - 6, my = py + (i % 2) * 3, mr = 3 + rnd() * 2;
          x.fillStyle = '#8d7b66'; x.fillRect(mx - 1, my - mr, 2, mr);
          x.fillStyle = lit(x, mx, my - mr, mr, '#a33c2c', 0.3); x.beginPath(); x.arc(mx, my - mr, mr, Math.PI, TAU); x.fill();
        }
      } else if (h < 0.63) anim({ k: 'firefly', x: wx, y: wy, s: h2 * 30 });
    } else if (style === 'lava') {
      if (h < 0.16) {
        const r = 8 + h2 * 10;
        shadow(x, px + r * 0.5, py + 3, r * 1.4, r * 0.45, 0.55);
        x.beginPath(); x.moveTo(px - r, py + 2); x.lineTo(px - r * 0.35, py - r * 1.7); x.lineTo(px + r * 0.2, py - r * 2.1); x.lineTo(px + r, py + 2); x.closePath();
        const g = x.createLinearGradient(px - r, 0, px + r, 0);
        g.addColorStop(0, e.rock2); g.addColorStop(0.55, e.rock); g.addColorStop(1, '#0e0909');
        x.fillStyle = g; x.fill();
        x.strokeStyle = 'rgba(255,110,40,0.45)'; x.lineWidth = 1; x.beginPath(); x.moveTo(px - r * 0.2, py); x.lineTo(px, py - r); x.stroke();
      } else if (h < 0.3) rock(x, px, py, 5 + h2 * 9, e.rock2, rnd, 6);
      else if (h < 0.46) {
        const pts = [[px, py]];
        for (let i = 0; i < 4; i++) pts.push([pts[i][0] + 8 + rnd() * 10, pts[i][1] + (rnd() - 0.5) * 12]);
        x.strokeStyle = '#120806'; x.lineWidth = 4; x.lineJoin = 'round';
        x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.stroke();
        x.strokeStyle = '#7a1f08'; x.lineWidth = 1.6; x.stroke();
        anim({ k: 'crack', x: wx, y: wy, pts: pts.map(([a, b]) => [a + ox, b + oy]), s: h2 * 10 });
      } else if (h < 0.53) anim({ k: 'ember', x: wx, y: wy, s: h2 * 30 });
      else if (h < 0.56) {
        x.strokeStyle = '#5d5049'; x.lineWidth = 3; x.lineCap = 'round';
        x.beginPath(); x.moveTo(px - 7, py); x.lineTo(px + 7, py - 2); x.stroke(); x.lineCap = 'butt';
        x.fillStyle = '#6d5f55'; x.beginPath(); x.arc(px - 8, py, 2.6, 0, TAU); x.arc(px + 8, py - 2, 2.6, 0, TAU); x.fill();
      }
    } else if (style === 'ice') {
      if (h < 0.14) {
        shadow(x, px + 6, py + 3, 18, 6, 0.5);
        for (let i = 0; i < 3; i++) {
          const cx = px + (i - 1) * 6, ch = 12 + rnd() * 14, cw = 4 + rnd() * 2, lean = (i - 1) * 3;
          x.fillStyle = e.crystal;
          x.beginPath(); x.moveTo(cx - cw, py); x.lineTo(cx + lean - cw * 0.3, py - ch); x.lineTo(cx + lean, py - ch - 4); x.lineTo(cx + lean, py); x.closePath(); x.fill();
          x.fillStyle = e.crystal2;
          x.beginPath(); x.moveTo(cx + lean, py); x.lineTo(cx + lean, py - ch - 4); x.lineTo(cx + lean + cw * 0.4, py - ch); x.lineTo(cx + cw, py); x.closePath(); x.fill();
          x.strokeStyle = 'rgba(180,230,250,0.5)'; x.lineWidth = 1; x.beginPath(); x.moveTo(cx - cw * 0.5, py - 2); x.lineTo(cx + lean - cw * 0.2, py - ch + 2); x.stroke();
        }
        anim({ k: 'shine', x: wx, y: wy - 14, s: h2 * 20 });
      } else if (h < 0.3) {
        const r = 10 + h2 * 12;
        shadow(x, px + 3, py + 2, r * 1.2, r * 0.3, 0.4);
        const g = x.createLinearGradient(px, py - r * 0.6, px, py);
        g.addColorStop(0, e.snow2); g.addColorStop(1, e.snow);
        x.fillStyle = g; x.beginPath(); x.ellipse(px, py, r, r * 0.45, 0, Math.PI, 0); x.fill();
      } else if (h < 0.4) rock(x, px, py, 5 + h2 * 8, c.stone, rnd);
      else if (h < 0.5) {
        x.strokeStyle = 'rgba(8,20,36,0.7)'; x.lineWidth = 1.3;
        x.beginPath(); x.moveTo(px, py); x.lineTo(px + 10, py + 6); x.lineTo(px + 20, py + 2); x.moveTo(px + 10, py + 6); x.lineTo(px + 12, py + 16); x.stroke();
        x.strokeStyle = 'rgba(130,200,235,0.2)'; x.beginPath(); x.moveTo(px, py - 1); x.lineTo(px + 10, py + 5); x.stroke();
      } else if (h < 0.55) anim({ k: 'snowfleck', x: wx, y: wy, s: h2 * 30 });
    } else if (style === 'void') {
      if (h < 0.12) {
        const r = 7 + h2 * 9;
        shadow(x, px, py + r * 1.6, r, r * 0.3, 0.6);
        x.beginPath(); x.moveTo(px - r, py); x.lineTo(px - r * 0.3, py - r * 0.9); x.lineTo(px + r * 0.8, py - r * 0.5); x.lineTo(px + r, py + r * 0.2); x.lineTo(px + r * 0.1, py + r * 1.1); x.closePath();
        x.fillStyle = lit(x, px, py, r, e.rock2, 0.15); x.fill();
        x.strokeStyle = 'rgba(158,108,255,0.55)'; x.lineWidth = 1.2; x.stroke();
      } else if (h < 0.22) {
        x.strokeStyle = 'rgba(70,45,130,0.7)'; x.lineWidth = 1.4;
        x.beginPath(); x.arc(px, py, 9, 0, TAU); x.moveTo(px, py - 9); x.lineTo(px, py + 9); x.moveTo(px - 6, py - 4); x.lineTo(px + 6, py + 4); x.stroke();
        anim({ k: 'rune', x: wx, y: wy, s: h2 * 20 });
      } else if (h < 0.36) anim({ k: 'star', x: wx, y: wy, s: h2 * 30 });
      else if (h < 0.4) {
        shadow(x, px + 4, py + 2, 12, 4, 0.5);
        x.fillStyle = '#4a2a8c'; x.beginPath(); x.moveTo(px - 5, py); x.lineTo(px, py - 18); x.lineTo(px, py); x.fill();
        x.fillStyle = '#28145a'; x.beginPath(); x.moveTo(px, py); x.lineTo(px, py - 18); x.lineTo(px + 5, py); x.fill();
        anim({ k: 'vshine', x: wx, y: wy - 8, s: h2 * 20 });
      } else if (h < 0.42) anim({ k: 'eye', x: wx, y: wy, s: h2 * 30 });
    } else {
      if (h < 0.08) {
        shadow(x, px + 6, py + 2, 16, 5, 0.6);
        const g = x.createLinearGradient(px - 9, 0, px + 9, 0);
        g.addColorStop(0, rgb(mix(P(c.decor2), [0, 0, 0], 0.2))); g.addColorStop(1, rgb(mix(P(c.decor), [0, 0, 0], 0.35)));
        x.fillStyle = g; x.beginPath(); x.roundRect(px - 9, py - 22, 18, 24, [9, 9, 1, 1]); x.fill();
        x.strokeStyle = 'rgba(8,5,14,0.6)'; x.lineWidth = 1.5;
        x.beginPath(); x.moveTo(px, py - 17); x.lineTo(px, py - 6); x.moveTo(px - 4, py - 13); x.lineTo(px + 4, py - 13); x.stroke();
        x.fillStyle = rgb(P(e.moss), 0.6); x.beginPath(); x.ellipse(px - 4, py, 6, 2.5, 0, Math.PI, TAU); x.fill();
      } else if (h < 0.16) {
        for (let i = 0; i < 1 + ((h2 * 3) | 0); i++) {
          const vx = px + i * 7, vh = 8 + ((i * 5 + h2 * 9) % 7);
          shadow(x, vx + 1, py + 1, 4, 1.6, 0.5);
          const g = x.createLinearGradient(vx - 2.5, 0, vx + 2.5, 0);
          g.addColorStop(0, '#cfc3a5'); g.addColorStop(1, '#7f7560');
          x.fillStyle = g; x.fillRect(vx - 2.5, py - vh, 5, vh);
          x.fillStyle = '#d8cdb1'; x.beginPath(); x.ellipse(vx, py - vh, 2.5, 1, 0, 0, TAU); x.fill();
          anim({ k: 'candle', x: ox + vx, y: oy + py - vh, s: h2 * 10 + i });
        }
      } else if (h < 0.22) {
        x.strokeStyle = e.bone; x.lineWidth = 2.5; x.lineCap = 'round';
        x.beginPath(); x.moveTo(px - 7, py); x.lineTo(px + 7, py + 2); x.stroke(); x.lineCap = 'butt';
        x.fillStyle = e.bone; x.beginPath(); x.arc(px - 8, py, 2.4, 0, TAU); x.arc(px + 8, py + 2, 2.4, 0, TAU); x.fill();
        if (h2 < 0.5) {
          x.fillStyle = lit(x, px + 12, py - 4, 5, e.bone, 0.2); x.beginPath(); x.arc(px + 12, py - 4, 5, 0, TAU); x.fill();
          x.fillStyle = '#16121c'; x.beginPath(); x.arc(px + 10, py - 4, 1.3, 0, TAU); x.arc(px + 14, py - 4, 1.3, 0, TAU); x.fill();
        }
      } else if (h < 0.26) rock(x, px, py, 5 + h2 * 6, c.decor, rnd);
      else if (h < 0.3) anim({ k: 'wisp', x: wx, y: wy, s: h2 * 30 });
    }
  }
}

export class GameMap {
  constructor(def) {
    this.def = def;
    this.chunks = new Map();
    this.frame = 0;
  }

  chunk(ci, cj, tile) {
    const key = ci + ',' + cj;
    let ch = this.chunks.get(key);
    if (ch) { ch.used = this.frame; return ch; }
    ch = this.bake(ci, cj, tile);
    ch.used = this.frame;
    this.chunks.set(key, ch);
    if (this.chunks.size > MAX_CHUNKS) {
      let oldK = null, oldU = Infinity;
      for (const [k, v] of this.chunks) if (v.used < oldU) { oldU = v.used; oldK = k; }
      this.chunks.delete(oldK);
    }
    return ch;
  }

  bake(ci, cj, tile) {
    const c = this.def.colors, style = this.def.decorStyle;
    const ox = ci * CH, oy = cj * CH;
    const cv = makeCanvas(CH, CH);
    const x = cv.getContext('2d');
    if (!tile) {
      // terreno: ruido a baja resolución, suavizado al agrandarlo (con un píxel de margen para empalmar)
      const N = CH / NOISE + 2;
      const nc = makeCanvas(N, N);
      const nx = nc.getContext('2d');
      const img = nx.createImageData(N, N);
      for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
        const col = terrainColor(style, c, ox + (i - 1 + 0.5) * NOISE, oy + (j - 1 + 0.5) * NOISE);
        const o = (j * N + i) * 4;
        img.data[o] = col[0]; img.data[o + 1] = col[1]; img.data[o + 2] = col[2]; img.data[o + 3] = 255;
      }
      nx.putImageData(img, 0, 0);
      x.imageSmoothingEnabled = true;
      x.drawImage(nc, 1, 1, N - 2, N - 2, 0, 0, CH, CH);
      if (style !== 'stone') {
        // textura fina alineada al mundo
        const pat = x.createPattern(grainTile(style, c), 'repeat');
        x.save(); x.translate(-(ox % 256 + 256) % 256, -(oy % 256 + 256) % 256);
        x.fillStyle = pat; x.fillRect(0, 0, CH + 256, CH + 256);
        x.restore();
      }
    }
    const anims = [];
    x.save();
    x.beginPath(); x.rect(0, 0, CH, CH); x.clip();
    decorate(style, c, x, ox, oy, null, anims);
    x.restore();
    return { canvas: cv, anims, ox, oy };
  }

  visibleChunks(cam) {
    const i0 = Math.floor(cam.x / CH), i1 = Math.floor((cam.x + cam.w) / CH);
    const j0 = Math.floor(cam.y / CH), j1 = Math.floor((cam.y + cam.h) / CH);
    return [i0, i1, j0, j1];
  }

  draw(ctx, cam, time) {
    this.frame++;
    const tile = ASSETS.get('tiles', this.def.id);
    if (tile) {
      if (!this.pattern) this.pattern = ctx.createPattern(tile.img, 'repeat');
      ctx.fillStyle = this.pattern;
      ctx.fillRect(cam.x, cam.y, cam.w, cam.h);
    }
    const [i0, i1, j0, j1] = this.visibleChunks(cam);
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const ch = this.chunk(i, j, tile);
      ctx.drawImage(ch.canvas, ch.ox, ch.oy);
    }
    // adelanta un trozo vecino cada dos cuadros para que no haya tirones al caminar
    if (this.frame % 2 === 0) {
      for (let j = j0 - 1; j <= j1 + 1; j++) for (let i = i0 - 1; i <= i1 + 1; i++) {
        if (!this.chunks.has(i + ',' + j)) { this.chunk(i, j, tile); j = j1 + 2; break; }
      }
    }
    this.drawAnims(ctx, time, i0, i1, j0, j1);
  }

  // Lo que se mueve: llamas, lava que late, brasas, runas, estrellas.
  drawAnims(ctx, t, i0, i1, j0, j1) {
    const c = this.def.colors;
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const ch = this.chunks.get(i + ',' + j);
      if (!ch) continue;
      for (const a of ch.anims) {
        const s = a.s;
        switch (a.k) {
          case 'candle': {
            const fl = 0.75 + Math.sin(t * 9 + s * 3) * 0.15 + Math.sin(t * 23 + s) * 0.1;
            ctx.fillStyle = '#ff9a2e';
            ctx.beginPath(); ctx.ellipse(a.x + Math.sin(t * 5 + s) * 0.6, a.y - 4, 2.4 * fl, 4.5 * fl, 0, 0, TAU); ctx.fill();
            ctx.fillStyle = '#ffdc8a';
            ctx.beginPath(); ctx.ellipse(a.x + Math.sin(t * 5 + s) * 0.6, a.y - 3, 1.2 * fl, 2.4 * fl, 0, 0, TAU); ctx.fill();
            break;
          }
          case 'pool': {
            ctx.globalAlpha = 0.55 + Math.sin(t * 1.6 + s) * 0.25;
            ctx.fillStyle = '#ffb04a';
            ctx.beginPath(); ctx.ellipse(a.x, a.y, a.r * 0.35, a.r * 0.2, 0.3, 0, TAU); ctx.fill();
            ctx.globalAlpha = 1;
            const bt = (t * 0.7 + s) % 1;
            if (bt < 0.3) {
              ctx.strokeStyle = `rgba(255,190,90,${0.8 - bt * 2.5})`; ctx.lineWidth = 1.5;
              ctx.beginPath(); ctx.arc(a.x + Math.cos(s * 7) * a.r * 0.3, a.y + Math.sin(s * 5) * a.r * 0.15, 2 + bt * 14, 0, TAU); ctx.stroke();
            }
            break;
          }
          case 'crack': {
            ctx.globalAlpha = 0.45 + Math.sin(t * 2.2 + s) * 0.35;
            ctx.strokeStyle = '#ff7a1a'; ctx.lineWidth = 1.3;
            ctx.beginPath(); a.pts.forEach(([px, py], k) => (k ? ctx.lineTo(px, py) : ctx.moveTo(px, py))); ctx.stroke();
            ctx.globalAlpha = 1;
            break;
          }
          case 'ember': {
            const life = (t * 0.6 + s) % 1;
            ctx.globalAlpha = Math.sin(life * Math.PI) * 0.9;
            ctx.fillStyle = life < 0.5 ? '#ffb04a' : '#ff6d00';
            ctx.fillRect(a.x + Math.sin(t * 2 + s) * 4, a.y - life * 40, 2, 2);
            ctx.globalAlpha = 1;
            break;
          }
          case 'firefly': {
            const b = Math.max(0, Math.sin(t * 1.7 + s));
            if (b < 0.05) break;
            ctx.globalAlpha = b * 0.9;
            ctx.fillStyle = '#d6ff7a';
            ctx.beginPath(); ctx.arc(a.x + Math.sin(t * 0.8 + s) * 14, a.y - 10 + Math.cos(t * 1.1 + s) * 8, 1.6, 0, TAU); ctx.fill();
            ctx.globalAlpha = 1;
            break;
          }
          case 'rune': {
            const g = Math.max(0, Math.sin(t * 0.9 + s));
            ctx.globalAlpha = g * 0.85;
            ctx.strokeStyle = EXTRA.void.rune; ctx.lineWidth = 1.5;
            ctx.beginPath(); ctx.arc(a.x, a.y, 9, 0, TAU); ctx.moveTo(a.x, a.y - 9); ctx.lineTo(a.x, a.y + 9); ctx.moveTo(a.x - 6, a.y - 4); ctx.lineTo(a.x + 6, a.y + 4); ctx.stroke();
            ctx.globalAlpha = 1;
            break;
          }
          case 'star': case 'vshine': case 'shine': case 'glint': case 'snowfleck': {
            const tw = Math.max(0, Math.sin(t * (a.k === 'star' ? 2.4 : 1.3) + s));
            if (tw < 0.4) break;
            ctx.globalAlpha = (tw - 0.4) * 1.4;
            ctx.fillStyle = a.k === 'star' ? EXTRA.void.star : a.k === 'vshine' ? '#c9a2ff' : '#bfe9ff';
            const r = a.k === 'star' ? 1.2 : 1.6;
            ctx.beginPath(); ctx.moveTo(a.x, a.y - r * 3); ctx.lineTo(a.x + r * 0.6, a.y); ctx.lineTo(a.x, a.y + r * 3); ctx.lineTo(a.x - r * 0.6, a.y); ctx.closePath(); ctx.fill();
            ctx.beginPath(); ctx.moveTo(a.x - r * 3, a.y); ctx.lineTo(a.x, a.y + r * 0.6); ctx.lineTo(a.x + r * 3, a.y); ctx.lineTo(a.x, a.y - r * 0.6); ctx.closePath(); ctx.fill();
            ctx.globalAlpha = 1;
            break;
          }
          case 'rift': {
            ctx.globalAlpha = 0.3 + Math.sin(t * 1.5 + s) * 0.2;
            ctx.strokeStyle = '#b388ff'; ctx.lineWidth = 2;
            ctx.beginPath(); ctx.ellipse(a.x, a.y, a.r * 0.75, a.r * 0.38, 0, 0, TAU); ctx.stroke();
            ctx.globalAlpha = 1;
            break;
          }
          case 'eye': {
            const open = Math.max(0, Math.sin(t * 0.5 + s));
            ctx.strokeStyle = c.decor2; ctx.lineWidth = 1.2;
            ctx.beginPath(); ctx.ellipse(a.x, a.y, 7, 0.5 + open * 3, 0, 0, TAU); ctx.stroke();
            if (open > 0.5) { ctx.fillStyle = '#ea80fc'; ctx.beginPath(); ctx.arc(a.x, a.y, 1.6, 0, TAU); ctx.fill(); }
            break;
          }
          case 'wisp': {
            const b = Math.max(0, Math.sin(t * 0.8 + s));
            if (b < 0.1) break;
            ctx.globalAlpha = b * 0.6;
            ctx.fillStyle = '#9d8cff';
            ctx.beginPath(); ctx.arc(a.x + Math.sin(t * 0.6 + s) * 18, a.y - 14 + Math.cos(t * 0.9 + s) * 6, 2, 0, TAU); ctx.fill();
            ctx.globalAlpha = 1;
            break;
          }
        }
      }
    }
  }

  // Luces del suelo para el mapa de luces (en coordenadas del mundo).
  lights(cam, t, L) {
    const [i0, i1, j0, j1] = this.visibleChunks({ x: cam.x - 160, y: cam.y - 160, w: cam.w + 320, h: cam.h + 320 });
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const ch = this.chunks.get(i + ',' + j);
      if (!ch) continue;
      for (const a of ch.anims) {
        switch (a.k) {
          case 'candle': L.add(a.x, a.y - 4, 120, '#ffa53a', 0.55 + Math.sin(t * 9 + a.s * 3) * 0.08); break;
          case 'pool': L.add(a.x, a.y, a.r * 4, '#ff6a1a', 0.6 + Math.sin(t * 1.6 + a.s) * 0.15); break;
          case 'crack': L.add(a.pts[2][0], a.pts[2][1], 70, '#ff5a10', 0.25 + Math.sin(t * 2.2 + a.s) * 0.12); break;
          case 'ember': L.add(a.x, a.y - 10, 40, '#ff8a2a', 0.3); break;
          case 'firefly': { const b = Math.max(0, Math.sin(t * 1.7 + a.s)); if (b > 0.2) L.add(a.x + Math.sin(t * 0.8 + a.s) * 14, a.y - 10, 50, '#b8ff5a', b * 0.4); break; }
          case 'rune': L.add(a.x, a.y, 80, '#8c5cff', Math.max(0, Math.sin(t * 0.9 + a.s)) * 0.5); break;
          case 'rift': L.add(a.x, a.y, a.r * 3, '#7a4dff', 0.35); break;
          case 'vshine': case 'shine': L.add(a.x, a.y, 60, a.k === 'vshine' ? '#a77bff' : '#7fd0ff', 0.3); break;
          case 'wisp': L.add(a.x, a.y - 14, 60, '#9d8cff', Math.max(0, Math.sin(t * 0.8 + a.s)) * 0.35); break;
        }
      }
    }
  }
}
