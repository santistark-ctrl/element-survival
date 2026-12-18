// Utilidades gráficas: ruido procedural, material de sprites (volumen, luz de borde, textura),
// mapa de luces dinámico, resplandor (bloom) y gradación de color por mapa.
// Todo se genera por código: no hay imágenes externas.

// ─── Ruido de valor (determinista) ───
export function hash2(x, y, seed = 0) {
  let h = Math.imul(x | 0, 374761393) + Math.imul(y | 0, 668265263) + Math.imul(seed | 0, 1442695041);
  h = Math.imul(h ^ (h >>> 13), 1274126177);
  h ^= h >>> 16;
  return (h >>> 0) / 4294967296;
}
const smooth = (t) => t * t * (3 - 2 * t);
export function valueNoise(x, y, seed = 0) {
  const xi = Math.floor(x), yi = Math.floor(y);
  const xf = x - xi, yf = y - yi;
  const a = hash2(xi, yi, seed), b = hash2(xi + 1, yi, seed);
  const c = hash2(xi, yi + 1, seed), d = hash2(xi + 1, yi + 1, seed);
  const u = smooth(xf), v = smooth(yf);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
}
export function fbm(x, y, oct = 4, seed = 0) {
  let s = 0, amp = 0.5, f = 1, norm = 0;
  for (let i = 0; i < oct; i++) { s += valueNoise(x * f, y * f, seed + i * 17) * amp; norm += amp; amp *= 0.5; f *= 2.03; }
  return s / norm;
}

// ─── Colores ───
export function parseColor(c) {
  if (Array.isArray(c)) return c;
  if (c[0] === '#') {
    let h = c.slice(1);
    if (h.length === 3) h = h.split('').map((x) => x + x).join('');
    const n = parseInt(h, 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }
  const m = c.match(/[\d.]+/g);
  return m ? [+m[0], +m[1], +m[2]] : [0, 0, 0];
}
export const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
export const rgb = (c, a = 1) => (a >= 1 ? `rgb(${c[0] | 0},${c[1] | 0},${c[2] | 0})` : `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`);

export function makeCanvas(w, h) {
  const c = document.createElement('canvas');
  c.width = Math.max(1, Math.ceil(w)); c.height = Math.max(1, Math.ceil(h));
  return c;
}

let filterOk = null;
export function supportsFilter() {
  if (filterOk !== null) return filterOk;
  try {
    const c = makeCanvas(2, 2).getContext('2d');
    c.filter = 'blur(2px)';
    filterOk = c.filter === 'blur(2px)';
  } catch { filterOk = false; }
  return filterOk;
}

// ─── Texturas para el material (se repiten con patrón) ───
const texCache = new Map();
function textureCanvas(kind) {
  let c = texCache.get(kind);
  if (c) return c;
  const S = 96;
  c = makeCanvas(S, S);
  const x = c.getContext('2d');
  const seed = kind.length * 31;
  if (kind === 'scales') {
    // escamas superpuestas
    for (let j = 0; j < 9; j++) for (let i = 0; i < 9; i++) {
      const px = i * 12 + (j % 2) * 6, py = j * 11;
      x.strokeStyle = 'rgba(0,0,0,0.55)'; x.lineWidth = 1.4;
      x.beginPath(); x.arc(px, py, 6.5, 0.15, Math.PI - 0.15); x.stroke();
      x.strokeStyle = 'rgba(255,240,220,0.35)'; x.lineWidth = 1;
      x.beginPath(); x.arc(px, py - 1.5, 5, Math.PI + 0.5, Math.PI * 2 - 0.5); x.stroke();
    }
  } else if (kind === 'fur') {
    // trazos cortos de pelaje
    for (let i = 0; i < 520; i++) {
      const px = hash2(i, 1, seed) * S, py = hash2(i, 2, seed) * S;
      const a = 1.2 + (hash2(i, 3, seed) - 0.5) * 0.9, l = 3 + hash2(i, 4, seed) * 4;
      x.strokeStyle = hash2(i, 5, seed) < 0.55 ? 'rgba(0,0,0,0.42)' : 'rgba(255,236,210,0.3)';
      x.lineWidth = 1;
      x.beginPath(); x.moveTo(px, py); x.lineTo(px + Math.cos(a) * l, py + Math.sin(a) * l); x.stroke();
    }
  } else if (kind === 'stone') {
    // granos, poros y vetas
    for (let i = 0; i < 700; i++) {
      const px = hash2(i, 1, seed) * S, py = hash2(i, 2, seed) * S, r = 0.5 + hash2(i, 3, seed) * 1.6;
      x.fillStyle = hash2(i, 4, seed) < 0.6 ? 'rgba(0,0,0,0.4)' : 'rgba(255,240,225,0.28)';
      x.beginPath(); x.arc(px, py, r, 0, Math.PI * 2); x.fill();
    }
    x.strokeStyle = 'rgba(0,0,0,0.5)'; x.lineWidth = 1.2;
    for (let i = 0; i < 6; i++) {
      let px = hash2(i, 9, seed) * S, py = hash2(i, 8, seed) * S;
      x.beginPath(); x.moveTo(px, py);
      for (let k = 0; k < 4; k++) { px += (hash2(i, k + 20, seed) - 0.5) * 22; py += (hash2(i, k + 30, seed) - 0.3) * 16; x.lineTo(px, py); }
      x.stroke();
    }
  } else if (kind === 'slime') {
    // burbujas y brillos internos
    for (let i = 0; i < 40; i++) {
      const px = hash2(i, 1, seed) * S, py = hash2(i, 2, seed) * S, r = 1.5 + hash2(i, 3, seed) * 5;
      x.strokeStyle = 'rgba(255,245,230,0.32)'; x.lineWidth = 1;
      x.beginPath(); x.arc(px, py, r, 0, Math.PI * 2); x.stroke();
      x.fillStyle = 'rgba(255,245,230,0.28)';
      x.beginPath(); x.arc(px - r * 0.35, py - r * 0.35, r * 0.3, 0, Math.PI * 2); x.fill();
      x.fillStyle = 'rgba(0,0,0,0.14)';
      x.beginPath(); x.arc(px + 2, py + 2, r * 0.8, 0, Math.PI * 2); x.fill();
    }
  } else if (kind === 'chitin') {
    // placas con líneas de crecimiento
    x.strokeStyle = 'rgba(0,0,0,0.4)'; x.lineWidth = 1;
    for (let i = 0; i < 14; i++) { x.beginPath(); x.moveTo(0, i * 7 + 2); x.bezierCurveTo(S * 0.3, i * 7 - 3, S * 0.7, i * 7 + 6, S, i * 7 + 1); x.stroke(); }
    for (let i = 0; i < 260; i++) {
      x.fillStyle = 'rgba(255,240,220,0.25)';
      x.fillRect(hash2(i, 1, seed) * S, hash2(i, 2, seed) * S, 1, 1);
    }
  } else if (kind === 'ether') {
    // vetas de humo
    for (let i = 0; i < 12; i++) {
      const py = hash2(i, 1, seed) * S;
      x.strokeStyle = i % 2 ? 'rgba(255,245,255,0.22)' : 'rgba(0,0,20,0.25)'; x.lineWidth = 2 + hash2(i, 2, seed) * 3;
      x.beginPath(); x.moveTo(-10, py);
      x.bezierCurveTo(S * 0.3, py - 14, S * 0.6, py + 14, S + 10, py - 4); x.stroke();
    }
  } else if (kind === 'crystal') {
    // facetas internas
    for (let i = 0; i < 18; i++) {
      const px = hash2(i, 1, seed) * S, py = hash2(i, 2, seed) * S;
      x.fillStyle = hash2(i, 3, seed) < 0.5 ? 'rgba(255,250,255,0.22)' : 'rgba(0,0,30,0.25)';
      x.beginPath(); x.moveTo(px, py); x.lineTo(px + 12, py + 5); x.lineTo(px + 4, py + 16); x.closePath(); x.fill();
    }
  } else {
    // piel lisa con poros
    for (let i = 0; i < 380; i++) {
      const px = hash2(i, 1, seed) * S, py = hash2(i, 2, seed) * S;
      x.fillStyle = hash2(i, 4, seed) < 0.6 ? 'rgba(0,0,0,0.28)' : 'rgba(255,240,225,0.22)';
      x.beginPath(); x.arc(px, py, 0.6 + hash2(i, 3, seed) * 1.1, 0, Math.PI * 2); x.fill();
    }
  }
  texCache.set(kind, c);
  return c;
}

// Copia la silueta (canal alfa) de `src` pintada de un color.
function silhouette(src, color) {
  const c = makeCanvas(src.width, src.height);
  const x = c.getContext('2d');
  x.drawImage(src, 0, 0);
  x.globalCompositeOperation = 'source-in';
  x.fillStyle = color;
  x.fillRect(0, 0, c.width, c.height);
  return c;
}

// Aplica volumen a un sprite plano. `c` ya tiene la figura dibujada con su centro en (cx, cy).
//   size: radio aproximado de la figura en píxeles del canvas.
//   o.tint: color base (para la luz de borde y el contorno), o.texture: tipo de textura.
export function applyMaterial(c, cx, cy, size, o = {}) {
  const x = c.getContext('2d');
  const W = c.width, H = c.height;
  const base = parseColor(o.tint || '#808080');
  const off = Math.max(1.5, size * 0.09);
  x.setTransform(1, 0, 0, 1, 0, 0);
  x.save();
  x.globalCompositeOperation = 'source-atop';

  // 1) textura del material
  if (o.texture !== 'none') {
    const tex = textureCanvas(o.texture || 'skin');
    const pat = x.createPattern(tex, 'repeat');
    x.globalAlpha = o.texAlpha ?? 0.55;
    x.fillStyle = pat;
    x.save(); x.translate(cx * 0.37, cy * 0.21); x.fillRect(-W, -H, W * 3, H * 3); x.restore();
    x.globalAlpha = 1;
  }

  // 2) luz única desde arriba a la izquierda: degradado de volumen
  const g = x.createLinearGradient(cx - size * 0.6, cy - size * 1.1, cx + size * 0.5, cy + size * 1.2);
  g.addColorStop(0, 'rgba(255,236,200,0.28)');
  g.addColorStop(0.45, 'rgba(0,0,0,0)');
  g.addColorStop(1, 'rgba(12,6,30,0.55)');
  x.fillStyle = g;
  x.fillRect(0, 0, W, H);
  // oclusión: oscurece los bordes de la silueta, deja el centro
  const ao = x.createRadialGradient(cx - size * 0.15, cy - size * 0.2, size * 0.35, cx, cy, size * 1.6);
  ao.addColorStop(0, 'rgba(0,0,0,0)');
  ao.addColorStop(1, 'rgba(8,4,20,0.45)');
  x.fillStyle = ao;
  x.fillRect(0, 0, W, H);

  // 3) luz de borde arriba-izquierda y sombra interna abajo-derecha
  const rimCol = rgb(mix(base, [255, 236, 200], 0.65));
  const rim = silhouette(c, rimCol);
  const rx = rim.getContext('2d');
  rx.globalCompositeOperation = 'destination-out';
  rx.drawImage(c, off, off * 1.2);
  x.globalAlpha = o.rimAlpha ?? 0.75;
  x.drawImage(rim, 0, 0);
  const sh = silhouette(c, 'rgb(10,5,25)');
  const sx = sh.getContext('2d');
  sx.globalCompositeOperation = 'destination-out';
  sx.drawImage(c, -off * 1.4, -off * 1.6);
  x.globalAlpha = 0.5;
  x.drawImage(sh, 0, 0);
  x.globalAlpha = 1;

  // 4) brillo especular pequeño
  if (o.specular !== false) {
    const sp = x.createRadialGradient(cx - size * 0.4, cy - size * 0.5, 0, cx - size * 0.4, cy - size * 0.5, size * 0.45);
    sp.addColorStop(0, 'rgba(255,246,225,0.45)');
    sp.addColorStop(1, 'rgba(255,246,225,0)');
    x.fillStyle = sp;
    x.fillRect(0, 0, W, H);
  }
  x.restore();

  // 5) contorno del color del enemigo (oscuro), por fuera de la silueta
  const lineCol = rgb(mix(base, [14, 8, 26], 0.82));
  const ow = Math.max(1.2, size * 0.075);
  const out = makeCanvas(W, H);
  const ox = out.getContext('2d');
  const sil = silhouette(c, lineCol);
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * Math.PI * 2;
    ox.drawImage(sil, Math.cos(a) * ow, Math.sin(a) * ow);
  }
  ox.drawImage(c, 0, 0);
  x.clearRect(0, 0, W, H);
  x.drawImage(out, 0, 0);
}

// Resplandor de una capa emisiva (ojos, núcleos): devuelve un canvas con el brillo difuso.
export function emissiveGlow(src, radius) {
  const c = makeCanvas(src.width, src.height);
  const x = c.getContext('2d');
  if (supportsFilter()) {
    x.filter = `blur(${radius}px)`;
    x.drawImage(src, 0, 0);
    x.drawImage(src, 0, 0);
    x.filter = 'none';
  } else {
    x.globalAlpha = 0.25;
    for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2; x.drawImage(src, Math.cos(a) * radius * 0.6, Math.sin(a) * radius * 0.6); }
    x.globalAlpha = 1;
  }
  x.drawImage(src, 0, 0);
  return c;
}

// ─── Mapa de luces ───
// Se pinta un lienzo con la luz ambiente del mapa, se suman las fuentes de luz y se
// multiplica sobre la escena. Va a menor resolución: la luz es suave y así cuesta poco.
const lightCache = new Map();
function lightSprite(color) {
  let c = lightCache.get(color);
  if (c) return c;
  c = makeCanvas(128, 128);
  const x = c.getContext('2d');
  const col = parseColor(color);
  const hot = mix(col, [255, 240, 215], 0.45);
  const g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
  g.addColorStop(0, rgb(hot, 1));
  g.addColorStop(0.25, rgb(col, 0.75));
  g.addColorStop(0.6, rgb(col, 0.25));
  g.addColorStop(1, rgb(col, 0));
  x.fillStyle = g;
  x.fillRect(0, 0, 128, 128);
  lightCache.set(color, c);
  return c;
}

export class Lighting {
  constructor() {
    this.scale = 0.25;
    this.canvas = null;
    this.lights = [];
  }
  begin(w, h) {
    const lw = Math.ceil(w * this.scale), lh = Math.ceil(h * this.scale);
    if (!this.canvas || this.canvas.width !== lw || this.canvas.height !== lh) {
      this.canvas = makeCanvas(lw, lh);
      this.ctx = this.canvas.getContext('2d');
    }
  }
  clear() { this.lights.length = 0; }
  // x, y en coordenadas del mundo; r en píxeles del mundo; k = intensidad 0..1+
  add(x, y, r, color, k = 1) {
    if (this.lights.length < 260) this.lights.push(x, y, r, color, k);
  }
  render(cam, ambient) {
    const x = this.ctx, s = this.scale;
    x.globalCompositeOperation = 'source-over';
    x.globalAlpha = 1;
    x.fillStyle = ambient;
    x.fillRect(0, 0, this.canvas.width, this.canvas.height);
    x.globalCompositeOperation = 'lighter';
    const L = this.lights;
    for (let i = 0; i < L.length; i += 5) {
      const r = L[i + 2] * s;
      const px = (L[i] - cam.x) * s, py = (L[i + 1] - cam.y) * s;
      if (px < -r || py < -r || px > this.canvas.width + r || py > this.canvas.height + r) continue;
      x.globalAlpha = Math.min(1, L[i + 4]);
      x.drawImage(lightSprite(L[i + 3]), px - r, py - r, r * 2, r * 2);
    }
    x.globalAlpha = 1;
    x.globalCompositeOperation = 'source-over';
  }
  // Multiplica la luz sobre la escena (en coordenadas de pantalla).
  apply(ctx, w, h) {
    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.globalCompositeOperation = 'multiply';
    ctx.imageSmoothingEnabled = true;
    ctx.drawImage(this.canvas, 0, 0, w, h);
    ctx.restore();
  }
}

// ─── Resplandor (bloom) ───
// Copia la escena a un lienzo chico, se queda con lo más brillante, la difumina y la suma.
export class Bloom {
  constructor() { this.a = null; }
  apply(ctx, src, w, h, strength = 0.55) {
    if (!supportsFilter()) return;
    const bw = Math.ceil(w / 5), bh = Math.ceil(h / 5);
    if (!this.a || this.a.width !== bw || this.a.height !== bh) {
      this.a = makeCanvas(bw, bh); this.ax = this.a.getContext('2d');
      this.b = makeCanvas(bw, bh); this.bx = this.b.getContext('2d');
    }
    const ax = this.ax, bx = this.bx;
    // umbral barato: multiplicar la imagen por sí misma deja sólo lo brillante (x⁴)
    ax.globalCompositeOperation = 'copy';
    ax.drawImage(src, 0, 0, bw, bh);
    bx.globalCompositeOperation = 'copy';
    bx.drawImage(this.a, 0, 0);
    ax.globalCompositeOperation = 'multiply';
    ax.drawImage(this.b, 0, 0);
    bx.drawImage(this.a, 0, 0);
    ax.drawImage(this.b, 0, 0);
    ax.globalCompositeOperation = 'source-over';
    bx.filter = 'blur(4px)';
    bx.drawImage(this.a, 0, 0);
    bx.filter = 'none';
    bx.globalCompositeOperation = 'source-over';
    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.globalCompositeOperation = 'lighter';
    ctx.globalAlpha = strength;
    ctx.imageSmoothingEnabled = true;
    ctx.drawImage(this.b, 0, 0, w, h);
    ctx.restore();
  }
}

// ─── Gradación de color por mapa ───
// Un tinte suave (luz cálida arriba, fría en las sombras) y una viñeta.
export function colorGrade(ctx, w, h, grade) {
  if (!grade) return;
  ctx.save();
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalCompositeOperation = 'soft-light';
  const g = ctx.createLinearGradient(0, 0, w * 0.4, h);
  g.addColorStop(0, grade.top);
  g.addColorStop(1, grade.bottom);
  ctx.globalAlpha = grade.alpha ?? 0.5;
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, w, h);
  ctx.globalAlpha = 1;
  ctx.globalCompositeOperation = 'source-over';
  const v = ctx.createRadialGradient(w / 2, h / 2, Math.min(w, h) * 0.38, w / 2, h / 2, Math.hypot(w, h) * 0.56);
  v.addColorStop(0, 'rgba(0,0,0,0)');
  v.addColorStop(1, `rgba(4,2,10,${grade.vignette ?? 0.55})`);
  ctx.fillStyle = v;
  ctx.fillRect(0, 0, w, h);
  ctx.restore();
}

// Sombra suave cacheada (elipse con degradado), para enemigos y personaje.
let shadowSprite = null;
export function drawSoftShadow(ctx, x, y, rx, ry, alpha = 0.45) {
  if (!shadowSprite) {
    shadowSprite = makeCanvas(64, 64);
    const s = shadowSprite.getContext('2d');
    const g = s.createRadialGradient(32, 32, 0, 32, 32, 32);
    g.addColorStop(0, 'rgba(4,2,12,0.85)');
    g.addColorStop(0.55, 'rgba(4,2,12,0.5)');
    g.addColorStop(1, 'rgba(4,2,12,0)');
    s.fillStyle = g; s.fillRect(0, 0, 64, 64);
  }
  ctx.globalAlpha = alpha;
  ctx.drawImage(shadowSprite, x - rx, y - ry, rx * 2, ry * 2);
  ctx.globalAlpha = 1;
}
