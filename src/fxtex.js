// Texturas procedurales para efectos de poderes (charcos y auras).
// Se hornean una vez por color/estilo con ImageData y se reutilizan.
import { fbm, parseColor, mix, makeCanvas } from './gfx.js';

const cache = new Map();
const clamp = (v, a = 0, b = 1) => (v < a ? a : v > b ? b : v);
const sstep = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };

// Charco orgánico: borde irregular, centro más oscuro, vetas según el estilo.
export function poolTexture(color, style) {
  const key = 'pool|' + color + '|' + style;
  let c = cache.get(key);
  if (c) return c;
  const N = 128, H = N / 2;
  c = makeCanvas(N, N);
  const x = c.getContext('2d');
  const img = x.createImageData(N, N), d = img.data;
  const base = parseColor(color);
  const dark = mix(base, [8, 4, 10], 0.65);
  const hot = mix(base, [255, 236, 180], 0.45);
  const seed = (color.length * 31 + style.length * 7) % 97;
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
    const u = (i - H + 0.5) / H, v = (j - H + 0.5) / H;
    const r = Math.hypot(u, v), a = Math.atan2(v, u);
    const edge = 0.84 + (fbm(Math.cos(a) * 1.6 + 5, Math.sin(a) * 1.6 + 5, 3, seed) - 0.5) * 0.32;
    const inside = 1 - sstep(edge - 0.06, edge, r);
    if (inside <= 0) continue;
    const n = fbm(u * 3 + 11, v * 3 + 7, 4, seed + 3);
    let col, alpha;
    if (style === 'lava') {
      const vein = Math.abs(fbm(u * 2.4, v * 2.4, 4, seed + 9) - 0.5);
      const crust = sstep(0.06, 0.17, vein) * sstep(0.25, 0.55, n + 0.15);
      const molten = mix(base, [255, 210, 90], 0.5 - vein * 2);
      col = mix(molten, mix(dark, base, 0.18), crust);
      alpha = 0.92;
    } else if (style === 'bubbles') {
      col = mix(mix(base, dark, 0.45), base, n);
      col = mix(col, hot, sstep(0.66, 0.8, n) * 0.5);
      alpha = 0.8;
    } else if (style === 'vortex') {
      const sw = Math.sin(a * 3 + r * 9 + n * 4) * 0.5 + 0.5;
      col = mix(dark, base, sw * (1 - r) + 0.15);
      col = mix(col, [4, 2, 8], sstep(0.32, 0.06, r));
      alpha = 0.85;
    } else { // arena / lodo
      const rip = Math.sin(r * 26 + n * 6) * 0.5 + 0.5;
      col = mix(mix(base, dark, 0.35), mix(base, hot, 0.25), rip * 0.6 + n * 0.4);
      alpha = 0.82;
    }
    // ribete más claro en el borde y sombra hacia el centro
    const rim = sstep(edge - 0.16, edge - 0.04, r) * (1 - sstep(edge - 0.04, edge, r));
    col = mix(col, hot, rim * 0.35);
    const k = (j * N + i) * 4;
    d[k] = col[0]; d[k + 1] = col[1]; d[k + 2] = col[2]; d[k + 3] = 255 * alpha * inside;
  }
  x.putImageData(img, 0, 0);
  cache.set(key, c);
  return c;
}

// Anillo de aura: banda luminosa con lenguas de energía irregulares.
export function auraTexture(color) {
  const key = 'aura|' + color;
  let c = cache.get(key);
  if (c) return c;
  const N = 256, H = N / 2;
  c = makeCanvas(N, N);
  const x = c.getContext('2d');
  const img = x.createImageData(N, N), d = img.data;
  const base = parseColor(color);
  const hot = mix(base, [255, 238, 200], 0.4);
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
    const u = (i - H + 0.5) / H, v = (j - H + 0.5) / H;
    const r = Math.hypot(u, v);
    if (r > 1) continue;
    const a = Math.atan2(v, u);
    const n = fbm(Math.cos(a) * 3 + 20, Math.sin(a) * 3 + r * 4, 4, 41);
    const flame = sstep(0.8 - n * 0.16, 0.95, r) * (1 - sstep(0.96, 1, r));
    const band = Math.exp(-Math.pow((r - 0.93) / 0.035, 2));
    const inner = sstep(0.4, 0.95, r) * 0.07;
    const al = clamp(flame * (0.35 + n * 0.5) + band * 0.9 + inner);
    const col = mix(base, hot, band * 0.7 + flame * n * 0.3);
    const k = (j * N + i) * 4;
    d[k] = col[0]; d[k + 1] = col[1]; d[k + 2] = col[2]; d[k + 3] = 255 * al;
  }
  x.putImageData(img, 0, 0);
  cache.set(key, c);
  return c;
}
