// Cargador de assets opcional. Si existe assets/manifest.json y los archivos que
// nombra, el juego usa esas imágenes en lugar de los gráficos procedurales.
// Cualquier entrada que falte cae al dibujo por código, así se puede ir
// reemplazando el arte de a poco. Ver assets/README.md para el formato.

export const ASSETS = {
  loaded: false,
  data: {},          // { categoria: { id: entrada } }
  whites: new Map(), // versiones blancas (flash de daño)
  lazy: {},          // { grupo: [[categoria, id, def]] } láminas que se piden recién cuando hacen falta (`lazy` en el manifest)

  // Pide las láminas de un grupo (los aspectos y piezas de un poder). Mientras llegan se dibuja con lo que haya.
  need(group) {
    const l = this.lazy[group];
    if (!l) return Promise.resolve();
    return l.job || (l.job = (async () => {
      const got = await Promise.all(l.map(([cat, id, def]) => loadSprite(cat, id, def)));
      delete this.lazy[group];
      await trimAll(got.filter(Boolean));
    })());
  },

  get(cat, id) {
    const c = this.data[cat];
    return c ? c[id] || null : null;
  },

  // Índice de frame para animar una entrada según el tiempo.
  frame(entry, time, offset = 0) {
    if (entry.frames <= 1) return 0;
    return Math.floor(time * entry.fps + offset) % entry.frames;
  },

  // Dibuja un frame centrado en (0,0) del contexto actual, con altura destino `h`.
  draw(ctx, entry, frame, h, white = false) {
    const { fw, fh } = entry, k = h / fh, c = entry.cuadros ? entry.cells : null, i = frame * CELL;
    if (!c) ctx.drawImage(white ? this.white(entry) : entry.img, frame * fw, 0, fw, fh, -fw * k / 2, -h / 2, fw * k, h);
    else if (c[i + 2]) ctx.drawImage(white ? this.white(entry) : entry.img, c[i], c[i + 1], c[i + 2], c[i + 3], (c[i + 4] - fw / 2) * k, (c[i + 5] - fh / 2) * k, c[i + 2] * k, c[i + 3] * k);
  },

  // Lo que ocupa un cuadro adentro de su lugar en la lámina: x, y, ancho y alto.
  box(entry, frame) {
    const c = entry.cells, i = frame * CELL;
    return [c[i + 4], c[i + 5], c[i + 2], c[i + 3]];
  },

  // ─── Sprites con filas de animación, ancla y capa de brillo ───
  // Durante la escena, `glowQueue` junta las láminas con partes que brillan y cada una guarda en `pend`
  // cuáles; el render las repite después de la iluminación para que se vean en la oscuridad.
  // Van agrupadas por lámina (al sumarse, el orden no importa): así la placa de video cambia menos de imagen.
  glowQueue: null,
  beginGlow(on) {
    if (this.glowQueue) for (const e of this.glowQueue) e.pend.length = 0;
    this.glowQueue = on ? [] : null;
  },

  // Animación `name` de una entrada (o la tira entera si no tiene filas).
  anim(entry, name) {
    return (entry.anims && (entry.anims[name] || Object.values(entry.anims)[0])) || { row: 0, frames: entry.frames, fps: entry.fps, loop: true };
  },
  animFrame(an, t) {
    const f = Math.max(0, Math.floor(t * an.fps));
    return an.loop === false ? Math.min(f, an.frames - 1) : f % an.frames;
  },

  // Dibuja un frame con su ancla en (0,0), `k` px de mundo por px de sprite, sin suavizado.
  // `at`: [escala x, escala y, x, y] de la transformación en uso, si ya se sabe; pedírsela al lienzo cuesta.
  // `cut`: hasta qué columna de la lámina brilla; lo demás lo recorta quien la dibuja, pero el brillo va después y no se entera.
  put(ctx, entry, frame, { k = 1, row = 0, white = false, glow = 0.7, dw = 0, at = null, cut = Infinity } = {}) {
    const { ax, ay, cells: c } = entry, kx = dw ? dw / entry.fw : k, i = (row * entry.cols + frame) * CELL, w = c[i + 2], h = c[i + 3];
    const smooth = ctx.imageSmoothingEnabled;
    ctx.imageSmoothingEnabled = false;
    if (w) ctx.drawImage(white ? this.white(entry) : entry.img, c[i], c[i + 1], w, h, -ax * k + c[i + 4] * kx, -ay * k + c[i + 5] * k, w * kx, h * k);
    ctx.imageSmoothingEnabled = smooth;
    if (!entry.glow || !this.glowQueue || white || !(glow > 0)) return;
    const g = i + entry.rows * entry.cols * CELL, p = entry.pend, gw = Math.min(c[g + 2], cut - c[g + 4]);
    if (!(gw > 0)) return;
    if (!p.length) this.glowQueue.push(entry);
    const a = ctx.globalAlpha * (ctx.fadeK || 1) * glow;
    if (at) p.push(g, k, kx, a, at[0], 0, 0, at[1], at[2], at[3], gw);
    else { const m = ctx.getTransform(); p.push(g, k, kx, a, m.a, m.b, m.c, m.d, m.e, m.f, gw); }
  },

  // Repite la capa de brillo de todo lo dibujado con put(). El contexto ya debe estar en modo aditivo.
  flushGlow(ctx) {
    const q = this.glowQueue; this.glowQueue = null;
    if (!q || !q.length) return;
    ctx.save();
    ctx.imageSmoothingEnabled = false;
    for (const { img, ax, ay, cells: c, pend: p } of q) {
      for (let j = 0; j < p.length; j += 11) {
        const i = p[j], k = p[j + 1], kx = p[j + 2], w = p[j + 10], h = c[i + 3];
        ctx.setTransform(p[j + 4], p[j + 5], p[j + 6], p[j + 7], p[j + 8], p[j + 9]); ctx.globalAlpha = p[j + 3];
        ctx.drawImage(img, c[i], c[i + 1], w, h, -ax * k + c[i + 4] * kx, -ay * k + c[i + 5] * k, w * kx, h * k);
      }
      p.length = 0;
    }
    ctx.restore();
  },

  // Cuadro teñido, para el destello al recibir un golpe. Se guarda por cuadro y no la lámina entera:
  // cada poder tiñe de su color y una lámina por color ocuparía demasiada memoria.
  tints: 0,
  tint(entry, frame, row, color) {
    const m = entry.tint || (entry.tint = new Map()), key = color + (row * entry.cols + frame);
    let c = m.get(key);
    if (c) return c;
    if (++this.tints > 900) { for (const cat in this.data) for (const id in this.data[cat]) delete this.data[cat][id].tint; this.tints = 0; return this.tint(entry, frame, row, color); }
    const e = entry.cells, i = (row * entry.cols + frame) * CELL;
    c = document.createElement('canvas');
    c.x = e[i + 4]; c.y = e[i + 5]; c.width = Math.max(1, e[i + 2]); c.height = Math.max(1, e[i + 3]);
    const cx = c.getContext('2d'), pinta = () => cx.drawImage(entry.img, e[i], e[i + 1], c.width, c.height, 0, 0, c.width, c.height);
    pinta();
    cx.globalCompositeOperation = 'source-atop'; cx.globalAlpha = 0.6; cx.fillStyle = color; cx.fillRect(0, 0, c.width, c.height);
    cx.globalCompositeOperation = 'lighter'; cx.globalAlpha = 0.45; pinta(); // se aclara sin perder el dibujo
    m.set(key, c);
    return c;
  },
  putTint(ctx, entry, frame, row, k, color) {
    const c = this.tint(entry, frame, row, color), smooth = ctx.imageSmoothingEnabled;
    ctx.imageSmoothingEnabled = false;
    ctx.drawImage(c, (c.x - entry.ax) * k, (c.y - entry.ay) * k, c.width * k, c.height * k);
    ctx.imageSmoothingEnabled = smooth;
  },

  // Silueta blanca cacheada (para el parpadeo al recibir daño).
  white(entry) {
    let c = this.whites.get(entry);
    if (c) return c;
    c = document.createElement('canvas');
    c.width = entry.img.width; c.height = entry.cuadros ? entry.img.height : entry.fh * entry.rows; // en grilla, sin la mitad de brillo
    const cx = c.getContext('2d');
    cx.drawImage(entry.img, 0, 0);
    cx.globalCompositeOperation = 'source-in';
    cx.fillStyle = '#fff';
    cx.fillRect(0, 0, c.width, c.height);
    this.whites.set(entry, c);
    return c;
  },
};

// Dónde está cada cuadro: x, y, ancho y alto dentro de la lámina, y su corrimiento x, y desde la esquina
// del cuadro. Primero el cuerpo y después el brillo, fila por fila; ancho 0 = cuadro vacío.
// Las láminas compactas lo traen en el manifest (`cuadros`); en una grilla se calcula acá.
const CELL = 6;
function gridCells({ img, fw, fh, cols }) {
  const rows = Math.max(1, Math.floor(img.height / fh)), out = new Int16Array(rows * cols * CELL);
  for (let r = 0, i = 0; r < rows; r++) for (let f = 0; f < cols; f++, i += CELL) { out[i] = f * fw; out[i + 1] = r * fh; out[i + 2] = fw; out[i + 3] = fh; }
  return out;
}

// Ajusta los cuadros de una grilla a lo que no es transparente. Con cientos de enemigos, no pintar lo
// vacío ahorra buena parte del dibujo. Si el navegador no deja leer la imagen, se dibuja el cuadro entero.
function trimCells(e) {
  const { img, fw, fh } = e, out = gridCells(e);
  const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
  const cx = c.getContext('2d', { willReadFrequently: true });
  cx.drawImage(img, 0, 0);
  const px = new Uint32Array(cx.getImageData(0, 0, c.width, c.height).data.buffer), W = c.width;
  for (let i = 0; i < out.length; i += CELL) {
    const sx = out[i], sy = out[i + 1];
    let x0 = fw, y0 = fh, x1 = -1, y1 = -1;
    for (let y = 0; y < fh; y++) for (let x = 0, p = (sy + y) * W + sx; x < fw; x++, p++) {
      if (!(px[p] >>> 24)) continue;
      if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; y1 = y;
    }
    if (x1 < 0) { out[i + 2] = 0; continue; }
    out[i] = sx + x0; out[i + 1] = sy + y0; out[i + 2] = x1 - x0 + 1; out[i + 3] = y1 - y0 + 1; out[i + 4] = x0; out[i + 5] = y0;
  }
  return out;
}

function loadImage(src) {
  return new Promise((resolve) => {
    const img = new Image();
    img.onload = () => resolve(img);
    img.onerror = () => resolve(null);
    img.src = src;
  });
}

async function loadSprite(cat, id, def) {
  const img = await loadImage('assets/' + def.file);
  if (!img) { console.warn(`[assets] no se pudo cargar ${def.file}`); return null; }
  const fh = def.fh || img.height;
  const fw = def.fw || fh;
  const cols = def.cols || Math.max(1, Math.floor(img.width / fw));
  const e = {
    ...def, img, fw, fh, cols, frames: def.frames || cols, fps: def.fps || 6, scale: def.scale || 1,
    rows: def.rows || 1, ax: def.ax ?? fw / 2, ay: def.ay ?? fh / 2, pend: [],
  };
  e.cells = def.cuadros ? Int16Array.from(def.cuadros) : gridCells(e);
  return ASSETS.data[cat][id] = e;
}

// Ajusta las grillas de a poco, sin trabar el juego.
async function trimAll(list) {
  let t = performance.now();
  for (const e of list) {
    if (e.cuadros || e.fw > 512) continue;
    try { e.cells = trimCells(e); } catch (_) { return false; }
    if (performance.now() - t > 6) { await new Promise((r) => setTimeout(r)); t = performance.now(); }
  }
  return true;
}

export async function loadAssets() {
  let manifest;
  try {
    const r = await fetch('assets/manifest.json', { cache: 'no-store' });
    if (!r.ok) return;
    manifest = await r.json();
  } catch (_) { return; }
  const jobs = [];
  for (const cat in manifest) {
    ASSETS.data[cat] = {};
    for (const id in manifest[cat]) {
      const def = manifest[cat][id];
      if (def.lazy) (ASSETS.lazy[def.lazy] || (ASSETS.lazy[def.lazy] = [])).push([cat, id, def]);
      else jobs.push(loadSprite(cat, id, def));
    }
  }
  await Promise.all(jobs);
  ASSETS.loaded = true;
  // las que vinieron en grilla se ajustan de a poco mientras se ve el menú
  trimAll(Object.keys(ASSETS.data).filter((c) => c !== 'tiles' && c !== 'icons').flatMap((c) => Object.values(ASSETS.data[c]))).then((ok) => { if (ok) ASSETS.boxed = true; });
  const n = Object.values(ASSETS.data).reduce((a, c) => a + Object.keys(c).length, 0);
  if (n) console.log(`[assets] ${n} sprites cargados`);
}
