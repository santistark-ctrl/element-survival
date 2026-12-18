// Sprites de enemigos y brillos, dibujados una vez en canvas fuera de pantalla.
// Cada enemigo se pinta con formas orgánicas, después se le aplica un "material"
// (luz única desde arriba, luz de borde, textura y contorno de su color) y se separa
// una capa emisiva (ojos, núcleos) que brilla en la oscuridad.
import { applyMaterial, emissiveGlow, makeCanvas, parseColor, mix, rgb } from './gfx.js';

export function shade(hex, amt) {
  const [r0, g0, b0] = parseColor(hex);
  let r = r0, g = g0, b = b0;
  if (amt >= 0) { r += (255 - r) * amt; g += (255 - g) * amt; b += (255 - b) * amt; }
  else { r *= 1 + amt; g *= 1 + amt; b *= 1 + amt; }
  return `rgb(${r | 0},${g | 0},${b | 0})`;
}

// Nada de blanco puro: los colores muy claros se llevan a marfil.
function tame(hex) {
  const c = parseColor(hex);
  const mx = Math.max(c[0], c[1], c[2]), mn = Math.min(c[0], c[1], c[2]);
  if (mx > 225 && mx - mn < 40) return rgb(mix(c, [214, 200, 172], 0.55));
  return hex;
}

// ─── Brillos (radial) cacheados por color ───
const glowCache = new Map();
export function glowSprite(color) {
  let c = glowCache.get(color);
  if (c) return c;
  c = document.createElement('canvas');
  c.width = c.height = 64;
  const ctx = c.getContext('2d');
  const g = ctx.createRadialGradient(32, 32, 0, 32, 32, 32);
  g.addColorStop(0, color);
  g.addColorStop(0.3, color);
  g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.globalAlpha = 1;
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 64, 64);
  glowCache.set(color, c);
  return c;
}
// Mientras está activo, cada brillo que se dibuja también enciende una luz en el mapa de luces.
let lightSink = null;
export function setLightSink(fn) { lightSink = fn; }
export function drawGlow(ctx, x, y, r, color, alpha = 0.5) {
  if (lightSink) lightSink(x, y, r, color, alpha);
  ctx.globalAlpha = alpha;
  ctx.drawImage(glowSprite(color), x - r, y - r, r * 2, r * 2);
  ctx.globalAlpha = 1;
}

// ─── Sprites de enemigos ───
const RES = 2; // se dibujan al doble de resolución para que se vean nítidos
const TEXTURE = {
  orb: 'skin', blob: 'slime', worm: 'scales', wings: 'fur', spider: 'fur', mushroom: 'skin', tri: 'fur',
  ghost: 'ether', eye: 'skin', skull: 'stone', jelly: 'slime', star: 'crystal', square: 'stone', beetle: 'chitin',
  crystal: 'crystal', demon: 'scales',
};
const TYPE_TEXTURE = { yeti: 'fur', gargola: 'stone', dragon_igneo: 'scales', pinguino: 'fur', magmoide: 'stone' };

const spriteCache = new Map();
export function getEnemySprite(e, flash) {
  const key = `${e.type}|${e.boss ? 1 : 0}`;
  let sp = spriteCache.get(key);
  if (!sp) { sp = buildSprite(e); spriteCache.set(key, sp); }
  if (flash) {
    if (!sp.flash) {
      const f = makeCanvas(sp.canvas.width, sp.canvas.height);
      const x = f.getContext('2d');
      x.drawImage(sp.canvas, 0, 0);
      x.globalCompositeOperation = 'source-in';
      x.fillStyle = 'rgb(255,226,200)';
      x.fillRect(0, 0, f.width, f.height);
      sp.flash = { canvas: f, pad: sp.pad, size: sp.size };
    }
    return sp.flash;
  }
  return sp;
}
// Capa emisiva (ojos y núcleos con su brillo), o null si el enemigo no tiene.
export function getEnemyEmissive(e) {
  return getEnemySprite(e, false).emissive;
}

function buildSprite(e) {
  const def = e.def, s = def.size;
  const pad = Math.ceil(s * 2.6 + 14);
  const N = pad * 2 * RES;
  const color = tame(e.color);
  const c = makeCanvas(N, N);
  const cx = c.getContext('2d');
  cx.translate(pad * RES, pad * RES); cx.scale(RES, RES);
  drawEnemyShape(cx, e.shape, s, color, def, palette(color, def, false), e.type);
  applyMaterial(c, pad * RES, pad * RES, s * RES, {
    tint: color, texture: TYPE_TEXTURE[e.type] || TEXTURE[e.shape] || 'skin',
    texAlpha: e.shape === 'ghost' ? 0.35 : 0.5,
  });
  // capa emisiva
  const em = makeCanvas(N, N);
  const ex = em.getContext('2d');
  ex.translate(pad * RES, pad * RES); ex.scale(RES, RES);
  drawEnemyShape(ex, e.shape, s, color, def, palette(color, def, true), e.type);
  let emissive = null;
  if (hasPixels(em)) {
    const glow = emissiveGlow(em, Math.max(3, s * 0.18) * RES);
    emissive = { canvas: glow, pad, size: pad * 2 };
  }
  return { canvas: c, pad, size: pad * 2, emissive };
}

function hasPixels(c) {
  try {
    const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
    for (let i = 3; i < d.length; i += 16) if (d[i] > 8) return true;
  } catch { return true; }
  return false;
}

const T = 'rgba(0,0,0,0)';
// Paleta del enemigo. En modo emisivo solo quedan los colores que brillan.
function palette(color, def, em) {
  const base = parseColor(color);
  const glow = tame(def.eyeColor || '#ff5252');
  const P = {
    color, dark: shade(color, -0.38), darker: shade(color, -0.62), light: shade(color, 0.35),
    eyeW: '#efe2c6', pupil: '#140c1c', tooth: '#e8dcc2', bone: '#d6c8a8',
    mouth: '#2a0e1a', tongue: '#c2185b', moss: '#5f8a3a',
    glow, core: rgb(mix(base, [255, 236, 190], 0.4)), em,
  };
  if (em) {
    for (const k of Object.keys(P)) if (k !== 'glow' && k !== 'core' && k !== 'em') P[k] = T;
    P.core = rgb(mix(base, [255, 236, 190], 0.55));
  }
  return P;
}

// ─── Primitivas ───
function fill(ctx, col) { ctx.fillStyle = col; ctx.fill(); }
function stroke(ctx, col, w) { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke(); }
function ell(ctx, x, y, rx, ry, rot = 0) { ctx.beginPath(); ctx.ellipse(x, y, Math.max(0.1, rx), Math.max(0.1, ry), rot, 0, Math.PI * 2); }
function circ(ctx, x, y, r) { ctx.beginPath(); ctx.arc(x, y, Math.max(0.1, r), 0, Math.PI * 2); }
function radial(ctx, P, x, y, r, stops) {
  if (P.em) return T;
  const g = ctx.createRadialGradient(x - r * 0.35, y - r * 0.4, r * 0.05, x, y, r);
  for (const [k, c] of stops) g.addColorStop(k, c);
  return g;
}
function linear(ctx, P, x0, y0, x1, y1, stops) {
  if (P.em) return T;
  const g = ctx.createLinearGradient(x0, y0, x1, y1);
  for (const [k, c] of stops) g.addColorStop(k, c);
  return g;
}

// Ojos con párpado enojado; brillan si el enemigo tiene ojos de color.
function eyes(ctx, P, s, y, o = {}) {
  const sp = o.spacing ?? 0.36, tilt = o.tilt ?? 0.35, r = o.r ?? 0.2, dx = o.dx ?? 0.06;
  const glowing = o.glow ?? false;
  for (const d of [-1, 1]) {
    ctx.save();
    ctx.translate(d * s * sp + s * dx, y);
    ctx.rotate(d * tilt);
    ell(ctx, 0, s * 0.02, s * r * 1.15, s * r * 0.85); fill(ctx, P.darker);
    if (glowing) {
      ell(ctx, 0, 0, s * r, s * r * 0.62); fill(ctx, P.glow);
      ell(ctx, s * 0.03, 0, s * r * 0.3, s * r * 0.5); fill(ctx, P.em ? P.core : P.pupil);
    } else {
      ell(ctx, 0, 0, s * r, s * r * 0.66); fill(ctx, P.eyeW);
      circ(ctx, s * 0.05 * (d > 0 ? 1 : 0.4), s * 0.01, s * r * 0.48); fill(ctx, P.pupil);
      circ(ctx, s * 0.02, -s * r * 0.25, s * r * 0.16); fill(ctx, P.eyeW);
    }
    // párpado superior enojado
    ctx.beginPath();
    ctx.moveTo(-s * r * 1.3, -s * r * 0.15);
    ctx.quadraticCurveTo(0, -s * r * 1.25, s * r * 1.3, -s * r * 0.95);
    ctx.lineTo(s * r * 1.3, -s * r * 1.4); ctx.lineTo(-s * r * 1.3, -s * r * 1.4); ctx.closePath();
    fill(ctx, P.dark);
    ctx.restore();
  }
}

function fangMouth(ctx, P, s, y, w, h, teeth = 4) {
  ctx.beginPath();
  ctx.moveTo(-w, y);
  ctx.quadraticCurveTo(0, y + h * 0.5, w, y);
  ctx.quadraticCurveTo(0, y + h * 1.6, -w, y);
  fill(ctx, P.mouth);
  for (let i = 0; i < teeth; i++) {
    const tx = -w * 0.75 + (i * w * 1.5) / Math.max(1, teeth - 1);
    const up = i % 2 === 0;
    ctx.beginPath();
    if (up) { ctx.moveTo(tx - s * 0.05, y + h * 0.12); ctx.lineTo(tx, y + h * 0.75); ctx.lineTo(tx + s * 0.05, y + h * 0.16); }
    else { ctx.moveTo(tx - s * 0.04, y + h * 1.05); ctx.lineTo(tx, y + h * 0.55); ctx.lineTo(tx + s * 0.04, y + h * 1.05); }
    ctx.closePath(); fill(ctx, P.tooth);
  }
}

// Pata articulada con dos segmentos que se afinan.
function leg(ctx, P, x0, y0, x1, y1, x2, y2, w) {
  ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); stroke(ctx, P.darker, w);
  ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); stroke(ctx, P.darker, w * 0.7);
  circ(ctx, x1, y1, w * 0.62); fill(ctx, P.dark);
  ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); stroke(ctx, P.dark, w * 0.35);
}

export function drawEnemyShape(ctx, shape, s, color, def, P, type) {
  ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  const glowEyes = !!def.eyeColor || !!def.boss;
  switch (shape) {
    case 'orb': {
      if (def.spikes) { // púas curvas
        const n = def.spikes;
        for (let i = 0; i < n; i++) {
          const a = (i / n) * Math.PI * 2 + 0.2;
          const ca = Math.cos(a), sa = Math.sin(a);
          ctx.beginPath();
          ctx.moveTo(ca * s * 0.8 - sa * s * 0.28, sa * s * 0.8 + ca * s * 0.28);
          ctx.quadraticCurveTo(ca * s * 1.35 + sa * s * 0.15, sa * s * 1.35 - ca * s * 0.15, ca * s * 1.62 + sa * s * 0.3, sa * s * 1.62 - ca * s * 0.3);
          ctx.quadraticCurveTo(ca * s * 1.2, sa * s * 1.2, ca * s * 0.8 + sa * s * 0.28, sa * s * 0.8 - ca * s * 0.28);
          ctx.closePath();
          fill(ctx, linear(ctx, P, ca * s * 0.8, sa * s * 0.8, ca * s * 1.6, sa * s * 1.6, [[0, P.darker], [1, P.light]]));
        }
      }
      if (def.ring) { // anillo: mitad de atrás
        ctx.save(); ctx.rotate(-0.45);
        ctx.beginPath(); ctx.ellipse(0, 0, s * 1.6, s * 0.5, 0, Math.PI, Math.PI * 2);
        stroke(ctx, P.dark, Math.max(2.5, s * 0.18));
        ctx.restore();
      }
      circ(ctx, 0, 0, s);
      fill(ctx, radial(ctx, P, 0, 0, s * 1.05, [[0, P.light], [0.5, P.color], [1, P.darker]]));
      ctx.globalAlpha = 0.55; // venas de energía
      for (let i = 0; i < 5; i++) {
        const a = i * 1.26 + 0.4;
        ctx.beginPath(); ctx.moveTo(Math.cos(a) * s * 0.95, Math.sin(a) * s * 0.95);
        ctx.quadraticCurveTo(Math.cos(a + 0.4) * s * 0.6, Math.sin(a + 0.4) * s * 0.6, Math.cos(a + 0.2) * s * 0.35, Math.sin(a + 0.2) * s * 0.35);
        stroke(ctx, P.core, Math.max(1, s * 0.05));
      }
      ctx.globalAlpha = 1;
      eyes(ctx, P, s, -s * 0.12, { spacing: 0.36, tilt: 0.4, glow: glowEyes });
      fangMouth(ctx, P, s, s * 0.32, s * 0.42, s * 0.28, 5);
      if (def.ring) { // anillo: mitad de adelante
        ctx.save(); ctx.rotate(-0.45);
        ctx.beginPath(); ctx.ellipse(0, 0, s * 1.6, s * 0.5, 0, 0, Math.PI);
        stroke(ctx, P.light, Math.max(2.5, s * 0.18));
        ctx.beginPath(); ctx.ellipse(0, 0, s * 1.6, s * 0.5, 0, 0.3, Math.PI - 0.3);
        stroke(ctx, P.core, Math.max(1, s * 0.05));
        ctx.restore();
      }
      break;
    }
    case 'blob': { // limo gelatinoso que gotea
      ctx.beginPath();
      ctx.moveTo(-s * 1.1, s * 0.6);
      ctx.bezierCurveTo(-s * 1.3, -s * 0.3, -s * 0.8, -s * 1.05, -s * 0.05, -s * 1.0);
      ctx.bezierCurveTo(s * 0.75, -s * 1.05, s * 1.3, -s * 0.35, s * 1.1, s * 0.55);
      ctx.quadraticCurveTo(s * 1.0, s * 0.8, s * 0.78, s * 0.72);
      ctx.quadraticCurveTo(s * 0.7, s * 1.05, s * 0.55, s * 0.74);
      ctx.quadraticCurveTo(s * 0.15, s * 0.9, -s * 0.2, s * 0.76);
      ctx.quadraticCurveTo(-s * 0.34, s * 1.12, -s * 0.5, s * 0.78);
      ctx.quadraticCurveTo(-s * 0.9, s * 0.82, -s * 1.1, s * 0.6);
      ctx.closePath();
      fill(ctx, radial(ctx, P, -s * 0.1, -s * 0.2, s * 1.3, [[0, P.light], [0.55, P.color], [1, P.dark]]));
      ctx.globalAlpha = 0.45; ell(ctx, s * 0.15, s * 0.25, s * 0.45, s * 0.32); fill(ctx, P.darker); ctx.globalAlpha = 1;
      ctx.globalAlpha = 0.8; // reflejo húmedo
      ctx.beginPath(); ctx.moveTo(-s * 0.85, s * 0.05); ctx.quadraticCurveTo(-s * 0.85, -s * 0.7, -s * 0.2, -s * 0.82);
      stroke(ctx, P.light, s * 0.1);
      circ(ctx, s * 0.55, -s * 0.55, s * 0.08); fill(ctx, P.light);
      ctx.globalAlpha = 1;
      eyes(ctx, P, s, -s * 0.2, { spacing: 0.32, tilt: 0.25, glow: glowEyes });
      fangMouth(ctx, P, s, s * 0.15, s * 0.32, s * 0.22, 3);
      break;
    }
    case 'worm': { // mira hacia +x: cuerpo segmentado
      const segs = 5;
      for (let i = segs; i >= 1; i--) {
        const r = s * (0.95 - i * 0.12);
        const x = -i * s * 0.62, y = Math.sin(i * 1.3) * s * 0.22;
        ell(ctx, x, y, r * 1.05, r);
        fill(ctx, radial(ctx, P, x, y, r * 1.1, [[0, i % 2 ? P.color : P.light], [1, P.dark]]));
        ctx.beginPath(); ctx.ellipse(x, y, r * 0.9, r * 0.82, 0, 0.6, Math.PI - 0.6); stroke(ctx, P.darker, Math.max(1, s * 0.07));
        if (i === segs) {
          ctx.beginPath(); ctx.moveTo(x - r * 0.8, y - r * 0.4); ctx.lineTo(x - r * 2.0, y + s * 0.05); ctx.lineTo(x - r * 0.8, y + r * 0.4); ctx.closePath(); fill(ctx, P.dark);
        }
      }
      ctx.beginPath(); // cabeza
      ctx.moveTo(-s * 0.6, -s * 0.8);
      ctx.bezierCurveTo(s * 0.4, -s * 1.0, s * 1.25, -s * 0.5, s * 1.2, 0);
      ctx.bezierCurveTo(s * 1.25, s * 0.5, s * 0.4, s * 1.0, -s * 0.6, s * 0.8);
      ctx.quadraticCurveTo(-s * 0.9, 0, -s * 0.6, -s * 0.8);
      fill(ctx, radial(ctx, P, 0, 0, s * 1.2, [[0, P.light], [0.6, P.color], [1, P.dark]]));
      ctx.beginPath(); ctx.moveTo(-s * 0.2, -s * 0.75); ctx.quadraticCurveTo(s * 0.5, -s * 0.3, s * 0.3, 0); stroke(ctx, P.dark, Math.max(1, s * 0.07));
      ctx.beginPath(); ctx.moveTo(-s * 0.2, s * 0.75); ctx.quadraticCurveTo(s * 0.5, s * 0.3, s * 0.3, 0); stroke(ctx, P.dark, Math.max(1, s * 0.07));
      ctx.beginPath(); ctx.moveTo(s * 1.15, s * 0.02); ctx.quadraticCurveTo(s * 1.45, s * 0.1, s * 1.6, -s * 0.12);
      ctx.moveTo(s * 1.45, s * 0.07); ctx.lineTo(s * 1.65, s * 0.25); stroke(ctx, P.tongue, Math.max(1.2, s * 0.08));
      for (const d of [-1, 1]) {
        ell(ctx, s * 0.5, d * s * 0.38, s * 0.24, s * 0.19); fill(ctx, P.darker);
        ell(ctx, s * 0.53, d * s * 0.38, s * 0.18, s * 0.14); fill(ctx, glowEyes ? P.glow : P.eyeW);
        ell(ctx, s * 0.58, d * s * 0.38, s * 0.05, s * 0.12); fill(ctx, P.pupil);
      }
      break;
    }
    case 'wings': { // murciélago / gárgola / dragón: alas membranosas con dedos
      for (const d of [-1, 1]) {
        const tip = [d * s * 2.25, -s * 0.55];
        ctx.beginPath();
        ctx.moveTo(d * s * 0.45, -s * 0.25);
        ctx.quadraticCurveTo(d * s * 1.2, -s * 1.45, tip[0], tip[1]);
        ctx.quadraticCurveTo(d * s * 1.95, -s * 0.05, d * s * 1.85, s * 0.3);
        ctx.quadraticCurveTo(d * s * 1.55, s * 0.05, d * s * 1.35, s * 0.55);
        ctx.quadraticCurveTo(d * s * 1.05, s * 0.2, d * s * 0.85, s * 0.6);
        ctx.quadraticCurveTo(d * s * 0.65, s * 0.25, d * s * 0.4, s * 0.35);
        ctx.closePath();
        fill(ctx, linear(ctx, P, 0, -s * 1.3, 0, s * 0.6, [[0, P.dark], [1, P.darker]]));
        for (const [ex, ey] of [[1.85, 0.3], [1.35, 0.55], [0.85, 0.6]]) {
          ctx.beginPath(); ctx.moveTo(d * s * 0.5, -s * 0.2); ctx.quadraticCurveTo(d * s * (ex * 0.6 + 0.3), -s * 0.55, d * s * ex, s * ey);
          stroke(ctx, P.color, Math.max(1.2, s * 0.08));
        }
        ctx.beginPath(); ctx.moveTo(d * s * 0.45, -s * 0.25); ctx.quadraticCurveTo(d * s * 1.2, -s * 1.45, tip[0], tip[1]); stroke(ctx, P.light, Math.max(1.5, s * 0.11));
        ctx.beginPath(); ctx.moveTo(tip[0], tip[1]); ctx.lineTo(tip[0] + d * s * 0.22, tip[1] - s * 0.25); ctx.lineTo(tip[0] - d * s * 0.05, tip[1] - s * 0.05); fill(ctx, P.bone);
      }
      ctx.beginPath(); // cuerpo
      ctx.moveTo(0, -s * 0.95);
      ctx.bezierCurveTo(s * 0.75, -s * 0.9, s * 0.85, s * 0.3, s * 0.35, s * 0.85);
      ctx.quadraticCurveTo(0, s * 1.1, -s * 0.35, s * 0.85);
      ctx.bezierCurveTo(-s * 0.85, s * 0.3, -s * 0.75, -s * 0.9, 0, -s * 0.95);
      fill(ctx, radial(ctx, P, 0, -s * 0.1, s, [[0, P.light], [0.6, P.color], [1, P.dark]]));
      for (const d of [-1, 1]) { // orejas
        ctx.beginPath(); ctx.moveTo(d * s * 0.55, -s * 0.55); ctx.quadraticCurveTo(d * s * 0.6, -s * 1.15, d * s * 0.38, -s * 1.4); ctx.quadraticCurveTo(d * s * 0.22, -s * 0.95, d * s * 0.08, -s * 0.78); ctx.closePath(); fill(ctx, P.color);
        ctx.beginPath(); ctx.moveTo(d * s * 0.45, -s * 0.65); ctx.quadraticCurveTo(d * s * 0.45, -s * 1.0, d * s * 0.36, -s * 1.15); ctx.quadraticCurveTo(d * s * 0.28, -s * 0.9, d * s * 0.18, -s * 0.8); ctx.closePath(); fill(ctx, P.tongue);
      }
      ctx.globalAlpha = 0.5; ell(ctx, 0, s * 0.35, s * 0.38, s * 0.42); fill(ctx, P.light); ctx.globalAlpha = 1;
      for (const d of [-1, 1]) {
        ell(ctx, d * s * 0.26, -s * 0.28, s * 0.17, s * 0.12, d * 0.4); fill(ctx, P.darker);
        ell(ctx, d * s * 0.26, -s * 0.28, s * 0.13, s * 0.085, d * 0.4); fill(ctx, P.glow);
        ctx.beginPath(); ctx.moveTo(d * s * 0.2, s * 0.08); ctx.lineTo(d * s * 0.13, s * 0.42); ctx.lineTo(d * s * 0.06, s * 0.08); fill(ctx, P.tooth);
      }
      ctx.beginPath(); ctx.moveTo(-s * 0.08, -s * 0.12); ctx.lineTo(0, -s * 0.02); ctx.lineTo(s * 0.08, -s * 0.12); stroke(ctx, P.darker, Math.max(1, s * 0.06));
      break;
    }
    case 'spider': {
      for (let i = 0; i < 4; i++) {
        const a = -0.95 + i * 0.62;
        for (const d of [-1, 1]) {
          const kx = d * Math.cos(a) * s * 1.35, ky = Math.sin(a) * s * 1.1 - s * 0.55;
          const fx = d * Math.cos(a) * s * 2.05, fy = Math.sin(a) * s * 1.3 + s * 0.5;
          leg(ctx, P, d * s * 0.3, -s * 0.35, kx, ky, fx, fy, Math.max(2.2, s * 0.17));
        }
      }
      ell(ctx, 0, s * 0.45, s * 0.9, s * 0.78); // abdomen
      fill(ctx, radial(ctx, P, 0, s * 0.35, s * 0.95, [[0, P.light], [0.55, P.color], [1, P.darker]]));
      ctx.beginPath(); ctx.moveTo(-s * 0.22, s * 0.1); ctx.lineTo(s * 0.22, s * 0.1); ctx.lineTo(0, s * 0.48); ctx.lineTo(s * 0.22, s * 0.85); ctx.lineTo(-s * 0.22, s * 0.85); ctx.lineTo(0, s * 0.48); ctx.closePath();
      fill(ctx, P.em ? T : '#9c1c1c');
      for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.ellipse(0, s * 0.45, s * (0.5 + i * 0.13), s * (0.45 + i * 0.1), 0, 0.3, Math.PI - 0.3); stroke(ctx, P.dark, Math.max(1, s * 0.05)); }
      ell(ctx, 0, -s * 0.48, s * 0.55, s * 0.48); // cefalotórax
      fill(ctx, radial(ctx, P, 0, -s * 0.5, s * 0.6, [[0, P.color], [1, P.darker]]));
      for (const [x, y, r] of [[-0.24, -0.58, 0.12], [0.24, -0.58, 0.12], [-0.1, -0.76, 0.08], [0.1, -0.76, 0.08], [-0.38, -0.46, 0.07], [0.38, -0.46, 0.07]]) {
        circ(ctx, x * s, y * s, r * s * 1.25); fill(ctx, P.darker);
        circ(ctx, x * s, y * s, r * s); fill(ctx, P.glow);
      }
      for (const d of [-1, 1]) { ctx.beginPath(); ctx.moveTo(d * s * 0.22, -s * 0.2); ctx.quadraticCurveTo(d * s * 0.28, s * 0.05, d * s * 0.05, s * 0.12); ctx.lineTo(d * s * 0.12, -s * 0.18); fill(ctx, P.bone); }
      break;
    }
    case 'mushroom': {
      ctx.beginPath(); // pie con cara
      ctx.moveTo(-s * 0.42, -s * 0.05);
      ctx.bezierCurveTo(-s * 0.55, s * 0.5, -s * 0.6, s * 0.9, -s * 0.35, s * 1.0);
      ctx.lineTo(s * 0.35, s * 1.0);
      ctx.bezierCurveTo(s * 0.6, s * 0.9, s * 0.55, s * 0.5, s * 0.42, -s * 0.05);
      ctx.closePath();
      fill(ctx, linear(ctx, P, -s * 0.5, 0, s * 0.5, 0, [[0, '#d9c7aa'], [0.6, '#c9b493'], [1, '#8f7a5d']]));
      eyes(ctx, P, s, s * 0.32, { spacing: 0.2, tilt: 0.3, r: 0.14, glow: glowEyes });
      fangMouth(ctx, P, s, s * 0.6, s * 0.2, s * 0.16, 3);
      ctx.beginPath(); ctx.ellipse(0, s * 0.02, s * 1.08, s * 0.22, 0, 0, Math.PI); fill(ctx, P.em ? T : '#7d6650');
      ctx.globalAlpha = 0.6;
      for (let i = -5; i <= 5; i++) { ctx.beginPath(); ctx.moveTo(i * s * 0.08, s * 0.02); ctx.lineTo(i * s * 0.18, s * 0.18); stroke(ctx, P.em ? T : '#4e3b2c', 1); }
      ctx.globalAlpha = 1;
      ctx.beginPath(); // sombrero
      ctx.moveTo(-s * 1.22, s * 0.02);
      ctx.bezierCurveTo(-s * 1.35, -s * 0.75, -s * 0.6, -s * 1.15, 0, -s * 1.12);
      ctx.bezierCurveTo(s * 0.6, -s * 1.15, s * 1.35, -s * 0.75, s * 1.22, s * 0.02);
      ctx.quadraticCurveTo(0, -s * 0.18, -s * 1.22, s * 0.02);
      fill(ctx, radial(ctx, P, -s * 0.1, -s * 0.6, s * 1.3, [[0, P.light], [0.55, P.color], [1, P.darker]]));
      for (const [x, y, r] of [[-0.62, -0.42, 0.2], [0.05, -0.82, 0.16], [0.62, -0.45, 0.18], [-0.2, -0.45, 0.11], [0.35, -0.18, 0.09]]) {
        ell(ctx, x * s + s * 0.03, y * s + s * 0.04, r * s, r * s * 0.8); fill(ctx, P.darker);
        ell(ctx, x * s, y * s, r * s, r * s * 0.8); fill(ctx, P.em ? T : '#e3d3b5');
      }
      break;
    }
    case 'tri': { // lobo visto desde arriba, mira hacia +x
      ctx.beginPath(); ctx.moveTo(-s * 0.7, -s * 0.15); // cola
      ctx.quadraticCurveTo(-s * 1.6, -s * 0.35, -s * 1.95, s * 0.15);
      ctx.quadraticCurveTo(-s * 1.45, s * 0.05, -s * 0.7, s * 0.2); ctx.closePath(); fill(ctx, P.dark);
      for (const [x, d] of [[0.55, -1], [0.55, 1], [-0.45, -1], [-0.45, 1]]) { ell(ctx, x * s, d * s * 0.62, s * 0.22, s * 0.16); fill(ctx, P.darker); }
      ctx.beginPath(); // cuerpo
      ctx.moveTo(-s * 0.95, 0);
      ctx.bezierCurveTo(-s * 0.95, -s * 0.65, s * 0.45, -s * 0.7, s * 0.75, -s * 0.35);
      ctx.lineTo(s * 0.75, s * 0.35);
      ctx.bezierCurveTo(s * 0.45, s * 0.7, -s * 0.95, s * 0.65, -s * 0.95, 0);
      fill(ctx, radial(ctx, P, 0, 0, s * 1.1, [[0, P.light], [0.6, P.color], [1, P.dark]]));
      ctx.beginPath(); ctx.ellipse(-s * 0.1, 0, s * 0.75, s * 0.2, 0, 0, Math.PI * 2); fill(ctx, P.dark);
      ctx.beginPath(); // cabeza con hocico
      ctx.moveTo(s * 0.55, -s * 0.48);
      ctx.quadraticCurveTo(s * 1.05, -s * 0.5, s * 1.15, -s * 0.18);
      ctx.lineTo(s * 1.55, -s * 0.08); ctx.quadraticCurveTo(s * 1.65, 0, s * 1.55, s * 0.08);
      ctx.lineTo(s * 1.15, s * 0.18);
      ctx.quadraticCurveTo(s * 1.05, s * 0.5, s * 0.55, s * 0.48);
      ctx.closePath();
      fill(ctx, radial(ctx, P, s * 0.9, 0, s * 0.7, [[0, P.light], [1, P.color]]));
      circ(ctx, s * 1.58, 0, s * 0.07); fill(ctx, P.pupil);
      for (const d of [-1, 1]) { ctx.beginPath(); ctx.moveTo(s * 0.7, d * s * 0.3); ctx.lineTo(s * 0.45, d * s * 0.72); ctx.lineTo(s * 0.92, d * s * 0.4); ctx.closePath(); fill(ctx, P.dark); }
      for (const d of [-1, 1]) { ctx.beginPath(); ctx.moveTo(s * 1.0, d * s * 0.3); ctx.lineTo(s * 1.22, d * s * 0.17); ctx.lineTo(s * 1.0, d * s * 0.14); ctx.closePath(); fill(ctx, P.glow); }
      break;
    }
    case 'ghost': {
      ctx.beginPath(); // cuerpo con jirones de humo
      ctx.moveTo(-s, -s * 0.15);
      ctx.bezierCurveTo(-s, -s * 1.35, s, -s * 1.35, s, -s * 0.15);
      ctx.bezierCurveTo(s * 1.0, s * 0.5, s * 0.75, s * 0.9, s * 0.95, s * 1.35);
      ctx.quadraticCurveTo(s * 0.45, s * 1.05, s * 0.35, s * 1.25);
      ctx.quadraticCurveTo(s * 0.05, s * 0.9, -s * 0.15, s * 1.45);
      ctx.quadraticCurveTo(-s * 0.4, s * 0.95, -s * 0.7, s * 1.2);
      ctx.bezierCurveTo(-s * 0.85, s * 0.8, -s * 1.0, s * 0.4, -s, -s * 0.15);
      ctx.closePath();
      if (!P.em) {
        const g = ctx.createLinearGradient(0, -s * 1.2, 0, s * 1.4);
        g.addColorStop(0, P.light); g.addColorStop(0.45, P.color); g.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = g; ctx.fill();
      }
      for (const d of [-1, 1]) {
        ell(ctx, d * s * 0.36, -s * 0.38, s * 0.22, s * 0.3, d * 0.2); fill(ctx, P.pupil);
        circ(ctx, d * s * 0.36, -s * 0.34, s * 0.1); fill(ctx, P.glow);
      }
      ell(ctx, 0, s * 0.18, s * 0.17, s * 0.3); fill(ctx, P.pupil);
      break;
    }
    case 'eye': {
      for (let i = 0; i < 7; i++) { // tentáculos
        const a = (i / 7) * Math.PI * 2 + 0.3;
        ctx.beginPath();
        ctx.moveTo(Math.cos(a) * s * 0.8, Math.sin(a) * s * 0.7);
        ctx.quadraticCurveTo(Math.cos(a + 0.35) * s * 1.35, Math.sin(a + 0.35) * s * 1.2, Math.cos(a + 0.1) * s * 1.6, Math.sin(a + 0.1) * s * 1.45);
        stroke(ctx, P.dark, Math.max(2, s * 0.16));
        circ(ctx, Math.cos(a + 0.1) * s * 1.6, Math.sin(a + 0.1) * s * 1.45, s * 0.07); fill(ctx, P.glow);
      }
      ell(ctx, 0, 0, s, s * 0.88); // globo ocular, marfil
      fill(ctx, radial(ctx, P, 0, 0, s, [[0, '#eadcc0'], [0.7, '#d8c3a5'], [1, '#9c7f6a']]));
      for (let i = 0; i < 9; i++) {
        const a = (i / 9) * Math.PI * 2;
        ctx.beginPath(); ctx.moveTo(Math.cos(a) * s * 0.97, Math.sin(a) * s * 0.85);
        ctx.quadraticCurveTo(Math.cos(a + 0.25) * s * 0.78, Math.sin(a + 0.25) * s * 0.68, Math.cos(a + 0.1) * s * 0.58, Math.sin(a + 0.1) * s * 0.5);
        stroke(ctx, P.em ? T : 'rgba(170,30,50,0.75)', Math.max(0.8, s * 0.035));
      }
      circ(ctx, 0, 0, s * 0.55); // iris
      fill(ctx, radial(ctx, P, 0, 0, s * 0.58, [[0, P.light], [0.6, P.color], [1, P.darker]]));
      ctx.globalAlpha = 0.6;
      for (let i = 0; i < 18; i++) { const a = (i / 18) * Math.PI * 2; ctx.beginPath(); ctx.moveTo(Math.cos(a) * s * 0.2, Math.sin(a) * s * 0.2); ctx.lineTo(Math.cos(a) * s * 0.52, Math.sin(a) * s * 0.52); stroke(ctx, P.darker, 1); }
      ctx.globalAlpha = 1;
      circ(ctx, 0, 0, s * 0.56); stroke(ctx, P.glow, Math.max(1, s * 0.05));
      ell(ctx, 0, 0, s * 0.13, s * 0.38); fill(ctx, P.em ? T : '#0b0610');
      circ(ctx, -s * 0.2, -s * 0.22, s * 0.09); fill(ctx, P.eyeW);
      ctx.beginPath(); ctx.ellipse(0, 0, s * 1.03, s * 0.9, 0, Math.PI * 1.05, Math.PI * 1.95); // párpados
      ctx.quadraticCurveTo(0, -s * 0.35, -s * 1.0, -s * 0.28); ctx.closePath(); fill(ctx, P.dark);
      ctx.beginPath(); ctx.ellipse(0, 0, s * 1.03, s * 0.9, 0, Math.PI * 0.15, Math.PI * 0.85);
      ctx.quadraticCurveTo(0, s * 0.62, s * 0.9, s * 0.45); ctx.closePath(); fill(ctx, P.dark);
      break;
    }
    case 'skull': {
      ctx.beginPath(); // cráneo con pómulos
      ctx.moveTo(-s * 0.72, s * 0.35);
      ctx.bezierCurveTo(-s * 1.15, -s * 0.2, -s * 0.85, -s * 1.12, 0, -s * 1.12);
      ctx.bezierCurveTo(s * 0.85, -s * 1.12, s * 1.15, -s * 0.2, s * 0.72, s * 0.35);
      ctx.quadraticCurveTo(s * 0.5, s * 0.45, s * 0.45, s * 0.6);
      ctx.lineTo(-s * 0.45, s * 0.6);
      ctx.quadraticCurveTo(-s * 0.5, s * 0.45, -s * 0.72, s * 0.35);
      fill(ctx, radial(ctx, P, 0, -s * 0.4, s * 1.2, [[0, P.light], [0.6, P.color], [1, P.dark]]));
      ctx.beginPath(); ctx.moveTo(-s * 0.5, s * 0.55); ctx.quadraticCurveTo(-s * 0.5, s * 1.0, 0, s * 1.02); ctx.quadraticCurveTo(s * 0.5, s * 1.0, s * 0.5, s * 0.55); ctx.closePath();
      fill(ctx, P.dark);
      for (let i = -2; i <= 2; i++) { ctx.beginPath(); ctx.roundRect(i * s * 0.17 - s * 0.07, s * 0.5, s * 0.14, s * 0.24, s * 0.04); fill(ctx, P.tooth); }
      ctx.beginPath(); ctx.moveTo(-s * 0.15, -s * 1.1); ctx.lineTo(-s * 0.05, -s * 0.8); ctx.lineTo(-s * 0.25, -s * 0.62); ctx.lineTo(-s * 0.18, -s * 0.5); stroke(ctx, P.darker, Math.max(1, s * 0.06));
      ctx.beginPath(); ctx.moveTo(s * 0.7, -s * 0.5); ctx.lineTo(s * 0.5, -s * 0.42); stroke(ctx, P.darker, Math.max(1, s * 0.05));
      for (const d of [-1, 1]) {
        ctx.beginPath(); ctx.ellipse(d * s * 0.38, -s * 0.2, s * 0.27, s * 0.3, d * 0.25, 0, Math.PI * 2); fill(ctx, P.pupil);
        circ(ctx, d * s * 0.36, -s * 0.16, s * 0.11); fill(ctx, P.glow);
      }
      ctx.beginPath(); ctx.moveTo(0, s * 0.08); ctx.lineTo(-s * 0.12, s * 0.33); ctx.lineTo(s * 0.12, s * 0.33); ctx.closePath(); fill(ctx, P.pupil);
      break;
    }
    case 'jelly': {
      for (let i = -3; i <= 3; i++) { // tentáculos
        ctx.beginPath(); ctx.moveTo(i * s * 0.25, s * 0.35);
        ctx.bezierCurveTo(i * s * 0.35 + s * 0.2, s * 0.8, i * s * 0.2 - s * 0.2, s * 1.1, i * s * 0.3 + (i % 2 ? s * 0.15 : -s * 0.15), s * 1.6);
        ctx.globalAlpha = 0.85; stroke(ctx, i % 2 ? P.color : P.light, Math.max(1.5, s * (i % 2 ? 0.08 : 0.12))); ctx.globalAlpha = 1;
      }
      for (const d of [-1, 1]) { // brazos con volados
        ctx.beginPath(); ctx.moveTo(d * s * 0.15, s * 0.3);
        for (let k = 1; k <= 5; k++) ctx.lineTo(d * (s * 0.15 + (k % 2 ? s * 0.18 : 0)), s * 0.3 + k * s * 0.18);
        stroke(ctx, P.dark, Math.max(2, s * 0.14));
      }
      ctx.beginPath(); ctx.moveTo(-s * 1.05, s * 0.3); // campana
      ctx.bezierCurveTo(-s * 1.15, -s * 0.9, s * 1.15, -s * 0.9, s * 1.05, s * 0.3);
      for (let k = 0; k < 6; k++) { const x0 = s * 1.05 - (k * s * 2.1) / 6; ctx.quadraticCurveTo(x0 - s * 0.175, s * 0.52, x0 - s * 0.35, s * 0.3); }
      ctx.closePath();
      fill(ctx, radial(ctx, P, 0, -s * 0.2, s * 1.15, [[0, P.light], [0.6, P.color], [1, P.dark]]));
      ctx.globalAlpha = 0.85; // órganos que brillan
      for (const [x, y, r] of [[-0.35, -0.05, 0.16], [0, -0.2, 0.2], [0.35, -0.05, 0.16]]) { circ(ctx, x * s, y * s, r * s); fill(ctx, P.core); }
      ctx.globalAlpha = 1;
      eyes(ctx, P, s, -s * 0.38, { spacing: 0.32, tilt: 0.2, r: 0.16, glow: glowEyes });
      break;
    }
    case 'star': {
      ctx.beginPath(); // puntas redondeadas
      for (let i = 0; i < 5; i++) {
        const a = (i / 5) * Math.PI * 2 - Math.PI / 2, a2 = a + Math.PI / 5;
        if (i === 0) ctx.moveTo(Math.cos(a - Math.PI / 5) * s * 0.62, Math.sin(a - Math.PI / 5) * s * 0.62);
        ctx.quadraticCurveTo(Math.cos(a - 0.12) * s * 1.2, Math.sin(a - 0.12) * s * 1.2, Math.cos(a) * s * 1.45, Math.sin(a) * s * 1.45);
        ctx.quadraticCurveTo(Math.cos(a + 0.12) * s * 1.2, Math.sin(a + 0.12) * s * 1.2, Math.cos(a2) * s * 0.62, Math.sin(a2) * s * 0.62);
      }
      ctx.closePath();
      fill(ctx, radial(ctx, P, 0, 0, s * 1.4, [[0, P.light], [0.5, P.color], [1, P.dark]]));
      for (let i = 0; i < 5; i++) { // facetas
        const a = (i / 5) * Math.PI * 2 - Math.PI / 2;
        ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a) * s * 1.35, Math.sin(a) * s * 1.35); ctx.lineTo(Math.cos(a + Math.PI / 5) * s * 0.6, Math.sin(a + Math.PI / 5) * s * 0.6); ctx.closePath();
        ctx.globalAlpha = 0.3; fill(ctx, P.darker); ctx.globalAlpha = 1;
        ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a) * s * 1.3, Math.sin(a) * s * 1.3); stroke(ctx, P.light, Math.max(1, s * 0.05));
      }
      circ(ctx, 0, 0, s * 0.42); fill(ctx, P.core);
      eyes(ctx, P, s, -s * 0.05, { spacing: 0.2, tilt: 0.3, r: 0.15, dx: 0, glow: glowEyes });
      fangMouth(ctx, P, s, s * 0.17, s * 0.18, s * 0.14, 3);
      break;
    }
    case 'square': { // gólem / yeti: cuerpo de bloques irregulares
      const yeti = type === 'yeti';
      for (const d of [-1, 1]) { // brazos y puños
        ctx.beginPath(); ctx.moveTo(d * s * 0.85, -s * 0.5); ctx.lineTo(d * s * 1.35, -s * 0.25); ctx.lineTo(d * s * 1.42, s * 0.55); ctx.lineTo(d * s * 1.15, s * 0.85); ctx.lineTo(d * s * 0.85, s * 0.5); ctx.closePath();
        fill(ctx, radial(ctx, P, d * s * 1.1, 0, s * 0.8, [[0, P.color], [1, P.darker]]));
        ctx.beginPath(); ctx.moveTo(d * s * 1.05, s * 0.7); ctx.lineTo(d * s * 1.5, s * 0.72); ctx.lineTo(d * s * 1.45, s * 1.08); ctx.lineTo(d * s * 1.02, s * 1.05); ctx.closePath(); fill(ctx, P.dark);
      }
      ctx.beginPath(); // torso
      ctx.moveTo(-s * 0.92, -s * 0.75); ctx.lineTo(-s * 0.35, -s * 1.05); ctx.lineTo(s * 0.45, -s * 1.0); ctx.lineTo(s * 0.95, -s * 0.65);
      ctx.lineTo(s * 1.0, s * 0.35); ctx.lineTo(s * 0.62, s * 0.98); ctx.lineTo(-s * 0.55, s * 1.0); ctx.lineTo(-s * 1.02, s * 0.4); ctx.closePath();
      fill(ctx, radial(ctx, P, 0, -s * 0.2, s * 1.3, [[0, P.light], [0.55, P.color], [1, P.darker]]));
      ctx.beginPath(); // uniones
      ctx.moveTo(-s * 0.98, -s * 0.05); ctx.lineTo(-s * 0.3, s * 0.05); ctx.lineTo(s * 0.1, -s * 0.1); ctx.lineTo(s * 0.98, s * 0.02);
      ctx.moveTo(-s * 0.3, s * 0.05); ctx.lineTo(-s * 0.2, s * 0.98); ctx.moveTo(s * 0.1, -s * 0.1); ctx.lineTo(s * 0.05, -s * 1.0);
      stroke(ctx, P.darker, Math.max(1.2, s * 0.06));
      if (yeti) {
        for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; ctx.beginPath(); ctx.moveTo(Math.cos(a) * s * 0.8, Math.sin(a) * s * 0.8); ctx.lineTo(Math.cos(a + 0.12) * s * 1.08, Math.sin(a + 0.12) * s * 1.08); ctx.lineTo(Math.cos(a + 0.25) * s * 0.85, Math.sin(a + 0.25) * s * 0.85); fill(ctx, P.light); }
      } else {
        ctx.beginPath(); ctx.moveTo(-s * 0.92, -s * 0.75); ctx.quadraticCurveTo(-s * 0.6, -s * 1.15, -s * 0.1, -s * 0.98); ctx.quadraticCurveTo(-s * 0.3, -s * 0.75, -s * 0.5, -s * 0.85); ctx.quadraticCurveTo(-s * 0.7, -s * 0.6, -s * 0.92, -s * 0.75); fill(ctx, P.moss);
      }
      for (const d of [-1, 1]) {
        ctx.beginPath(); ctx.moveTo(d * s * 0.62, -s * 0.48); ctx.lineTo(d * s * 0.18, -s * 0.38); ctx.lineTo(d * s * 0.22, -s * 0.2); ctx.lineTo(d * s * 0.58, -s * 0.26); ctx.closePath(); fill(ctx, P.darker);
        ctx.beginPath(); ctx.moveTo(d * s * 0.55, -s * 0.42); ctx.lineTo(d * s * 0.24, -s * 0.34); ctx.lineTo(d * s * 0.27, -s * 0.25); ctx.lineTo(d * s * 0.52, -s * 0.3); ctx.closePath(); fill(ctx, P.glow);
      }
      ctx.beginPath(); ctx.moveTo(0, s * 0.3); ctx.lineTo(-s * 0.14, s * 0.5); ctx.lineTo(0, s * 0.7); ctx.lineTo(s * 0.14, s * 0.5); ctx.closePath(); stroke(ctx, P.glow, Math.max(1.2, s * 0.06));
      break;
    }
    case 'beetle': {
      for (let i = -1; i <= 1; i++) for (const d of [-1, 1]) leg(ctx, P, d * s * 0.45, i * s * 0.45, d * s * 1.05, i * s * 0.5 - s * 0.1, d * s * 1.4, i * s * 0.6 + s * 0.35, Math.max(2, s * 0.14));
      for (const d of [-1, 1]) { ctx.beginPath(); ctx.moveTo(d * s * 0.15, -s * 1.2); ctx.quadraticCurveTo(d * s * 0.6, -s * 1.6, d * s * 0.75, -s * 1.95); stroke(ctx, P.darker, Math.max(1, s * 0.06)); }
      for (const d of [-1, 1]) { // élitros
        ctx.beginPath(); ctx.moveTo(0, -s * 0.55);
        ctx.bezierCurveTo(d * s * 1.15, -s * 0.6, d * s * 1.05, s * 0.9, 0, s * 1.15);
        ctx.closePath();
        fill(ctx, radial(ctx, P, d * s * 0.45, -s * 0.1, s * 1.0, [[0, P.light], [0.5, P.color], [1, P.darker]]));
        ctx.globalAlpha = 0.55;
        ctx.beginPath(); ctx.moveTo(d * s * 0.2, -s * 0.4); ctx.quadraticCurveTo(d * s * 0.75, -s * 0.2, d * s * 0.6, s * 0.5); stroke(ctx, P.core, Math.max(1, s * 0.08));
        ctx.globalAlpha = 1;
      }
      ctx.beginPath(); ctx.moveTo(0, -s * 0.55); ctx.lineTo(0, s * 1.12); stroke(ctx, P.darker, Math.max(1.5, s * 0.07));
      ell(ctx, 0, -s * 0.72, s * 0.62, s * 0.32); fill(ctx, radial(ctx, P, 0, -s * 0.75, s * 0.6, [[0, P.color], [1, P.darker]]));
      ell(ctx, 0, -s * 1.05, s * 0.36, s * 0.24); fill(ctx, P.dark);
      ctx.beginPath(); ctx.moveTo(-s * 0.15, -s * 1.15); ctx.quadraticCurveTo(-s * 0.05, -s * 1.7, s * 0.12, -s * 1.95); ctx.quadraticCurveTo(s * 0.05, -s * 1.5, s * 0.15, -s * 1.15); ctx.closePath(); fill(ctx, P.dark);
      for (const d of [-1, 1]) { circ(ctx, d * s * 0.2, -s * 1.08, s * 0.08); fill(ctx, P.glow); }
      break;
    }
    case 'crystal': {
      for (const [d, h] of [[-1, 0.9], [1, 0.75]]) { // fragmentos laterales
        ctx.beginPath(); ctx.moveTo(d * s * 0.55, s * 0.95); ctx.lineTo(d * s * 1.15, -s * h * 0.4); ctx.lineTo(d * s * 1.0, -s * h); ctx.lineTo(d * s * 0.62, -s * h * 0.35); ctx.closePath();
        fill(ctx, linear(ctx, P, d * s, -s, d * s * 0.6, s, [[0, P.light], [1, P.dark]]));
      }
      const pts = [[0, -1.5], [0.82, -0.45], [0.62, 0.98], [-0.62, 0.98], [-0.82, -0.45]];
      ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x * s, y * s) : ctx.moveTo(x * s, y * s))); ctx.closePath();
      fill(ctx, P.color);
      const facets = [[[0, -1.5], [0.82, -0.45], [0.1, -0.1]], [[0, -1.5], [-0.82, -0.45], [0.1, -0.1]], [[0.82, -0.45], [0.62, 0.98], [0.1, -0.1]], [[-0.82, -0.45], [-0.62, 0.98], [0.1, -0.1]], [[-0.62, 0.98], [0.62, 0.98], [0.1, -0.1]]];
      const fc = [P.light, P.color, P.dark, P.color, P.darker];
      facets.forEach((f, i) => { ctx.beginPath(); f.forEach(([x, y], j) => (j ? ctx.lineTo(x * s, y * s) : ctx.moveTo(x * s, y * s))); ctx.closePath(); ctx.globalAlpha = 0.85; fill(ctx, fc[i]); ctx.globalAlpha = 1; });
      for (const f of facets) { ctx.beginPath(); ctx.moveTo(f[0][0] * s, f[0][1] * s); ctx.lineTo(f[2][0] * s, f[2][1] * s); stroke(ctx, P.light, Math.max(1, s * 0.04)); }
      circ(ctx, s * 0.1, s * 0.1, s * 0.22); fill(ctx, P.core);
      for (const d of [-1, 1]) { ctx.beginPath(); ctx.moveTo(d * s * 0.45, s * 0.3); ctx.lineTo(d * s * 0.12, s * 0.4); ctx.lineTo(d * s * 0.42, s * 0.5); ctx.closePath(); fill(ctx, P.glow); }
      break;
    }
    case 'demon': {
      for (const d of [-1, 1]) { // alas pequeñas
        ctx.beginPath(); ctx.moveTo(d * s * 0.6, -s * 0.2); ctx.quadraticCurveTo(d * s * 1.6, -s * 1.1, d * s * 1.75, -s * 0.1); ctx.quadraticCurveTo(d * s * 1.35, -s * 0.15, d * s * 1.3, s * 0.3); ctx.quadraticCurveTo(d * s * 1.0, s * 0.05, d * s * 0.75, s * 0.4); ctx.closePath();
        fill(ctx, P.darker);
      }
      for (const d of [-1, 1]) { // cuernos curvos
        ctx.beginPath(); ctx.moveTo(d * s * 0.55, -s * 0.6);
        ctx.bezierCurveTo(d * s * 1.25, -s * 0.95, d * s * 1.15, -s * 1.6, d * s * 0.75, -s * 1.8);
        ctx.bezierCurveTo(d * s * 0.95, -s * 1.4, d * s * 0.75, -s * 1.05, d * s * 0.2, -s * 0.85);
        ctx.closePath();
        fill(ctx, linear(ctx, P, 0, -s * 0.6, 0, -s * 1.8, [[0, '#3a2a22'], [1, P.bone]]));
      }
      ctx.beginPath(); // cuerpo
      ctx.moveTo(0, -s * 1.0);
      ctx.bezierCurveTo(s * 1.05, -s * 1.0, s * 1.15, s * 0.3, s * 0.55, s * 0.95);
      ctx.quadraticCurveTo(0, s * 1.15, -s * 0.55, s * 0.95);
      ctx.bezierCurveTo(-s * 1.15, s * 0.3, -s * 1.05, -s * 1.0, 0, -s * 1.0);
      fill(ctx, radial(ctx, P, 0, -s * 0.3, s * 1.2, [[0, P.light], [0.55, P.color], [1, P.darker]]));
      ctx.beginPath(); ctx.moveTo(-s * 0.7, -s * 0.45); ctx.quadraticCurveTo(0, -s * 0.05, s * 0.7, -s * 0.45); ctx.lineTo(s * 0.7, -s * 0.6); ctx.quadraticCurveTo(0, -s * 0.25, -s * 0.7, -s * 0.6); ctx.closePath(); fill(ctx, P.dark);
      for (const d of [-1, 1]) { ctx.beginPath(); ctx.moveTo(d * s * 0.62, -s * 0.38); ctx.lineTo(d * s * 0.12, -s * 0.16); ctx.lineTo(d * s * 0.55, -s * 0.02); ctx.closePath(); fill(ctx, P.glow); }
      fangMouth(ctx, P, s, s * 0.32, s * 0.5, s * 0.32, 5);
      for (const d of [-1, 1]) for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.moveTo(d * s * (0.7 + k * 0.1), s * 0.7); ctx.lineTo(d * s * (0.78 + k * 0.12), s * 1.05); ctx.lineTo(d * s * (0.82 + k * 0.1), s * 0.68); fill(ctx, P.bone); }
      break;
    }
    default: {
      circ(ctx, 0, 0, s); fill(ctx, radial(ctx, P, 0, 0, s, [[0, P.light], [1, P.dark]]));
      eyes(ctx, P, s, -s * 0.1, { glow: glowEyes });
    }
  }
}

export const FACING_ROTATE = new Set(['tri', 'worm']);
export const SYMMETRIC = new Set(['orb', 'star', 'crystal', 'eye', 'spider', 'beetle', 'square']);
export const FLOATING = new Set(['wings', 'ghost', 'eye', 'jelly', 'orb', 'star']);
