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
      await findAllBoxes(got.filter(Boolean));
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
    const img = white ? this.white(entry) : entry.img;
    const w = h * (entry.fw / entry.fh);
    ctx.drawImage(img, frame * entry.fw, 0, entry.fw, entry.fh, -w / 2, -h / 2, w, h);
  },

  // ─── Sprites con filas de animación, ancla y capa de brillo ───
  // Durante la escena, `glowQueue` guarda qué partes brillan; el render las repite
  // después de la iluminación para que se vean en la oscuridad.
  glowQueue: null,

  // Animación `name` de una entrada (o la tira entera si no tiene filas).
  anim(entry, name) {
    return (entry.anims && (entry.anims[name] || Object.values(entry.anims)[0])) || { row: 0, frames: entry.frames, fps: entry.fps, loop: true };
  },
  animFrame(an, t) {
    const f = Math.max(0, Math.floor(t * an.fps));
    return an.loop === false ? Math.min(f, an.frames - 1) : f % an.frames;
  },

  // Dibuja un frame con su ancla en (0,0), `k` px de mundo por px de sprite, sin suavizado.
  put(ctx, entry, frame, { k = 1, row = 0, white = false, glow = 0.7, dw = 0 } = {}) {
    const { fw, fh, ax, ay } = entry, kx = dw ? dw / fw : k;
    const smooth = ctx.imageSmoothingEnabled;
    ctx.imageSmoothingEnabled = false;
    const b = entry.boxes, i = (row * entry.cols + frame) * 4;
    const x = b ? b[i] : 0, y = b ? b[i + 1] : 0, w = b ? b[i + 2] : fw, h = b ? b[i + 3] : fh;
    if (w) ctx.drawImage(white ? this.white(entry) : entry.img, frame * fw + x, row * fh + y, w, h, -ax * k + x * kx, -ay * k + y * k, w * kx, h * k);
    ctx.imageSmoothingEnabled = smooth;
    if (entry.glow && this.glowQueue && !white && glow > 0 && (!b || b[((row + entry.rows) * entry.cols + frame) * 4 + 2])) this.glowQueue.push([entry, frame, row, k, dw, ctx.globalAlpha * (ctx.fadeK || 1) * glow, ctx.getTransform()]);
  },

  // Repite la capa de brillo de todo lo dibujado con put(). El contexto ya debe estar en modo aditivo.
  flushGlow(ctx) {
    const q = this.glowQueue; this.glowQueue = null;
    if (!q || !q.length) return;
    ctx.save();
    ctx.imageSmoothingEnabled = false;
    for (const [e, frame, row, k, dw, alpha, m] of q) {
      ctx.setTransform(m); ctx.globalAlpha = alpha;
      const { fw, fh, ax, ay, boxes: b } = e, r = row + e.rows, i = (r * e.cols + frame) * 4, kx = dw ? dw / fw : k;
      const x = b ? b[i] : 0, y = b ? b[i + 1] : 0, w = b ? b[i + 2] : fw, h = b ? b[i + 3] : fh;
      ctx.drawImage(e.img, frame * fw + x, r * fh + y, w, h, -ax * k + x * kx, -ay * k + y * k, w * kx, h * k);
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
    const { fw, fh, boxes: b } = entry, i = (row * entry.cols + frame) * 4;
    c = document.createElement('canvas');
    c.x = b ? b[i] : 0; c.y = b ? b[i + 1] : 0; c.width = Math.max(1, b ? b[i + 2] : fw); c.height = Math.max(1, b ? b[i + 3] : fh);
    const cx = c.getContext('2d'), pinta = () => cx.drawImage(entry.img, frame * fw + c.x, row * fh + c.y, c.width, c.height, 0, 0, c.width, c.height);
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
    c.width = entry.img.width; c.height = entry.fh * entry.rows; // sin la mitad de brillo
    const cx = c.getContext('2d');
    cx.drawImage(entry.img, 0, 0);
    cx.globalCompositeOperation = 'source-in';
    cx.fillStyle = '#fff';
    cx.fillRect(0, 0, c.width, c.height);
    this.whites.set(entry, c);
    return c;
  },
};

// Caja justa de cada cuadro (x, y, ancho, alto de lo que no es transparente), cuerpo y brillo.
// Con cientos de enemigos, no pintar lo vacío ahorra buena parte del dibujo. Si el navegador no
// deja leer la imagen, se dibuja el cuadro entero como siempre.
function findBoxes(e) {
  const { img, fw, fh, cols } = e, rows = Math.floor(img.height / fh);
  const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
  const cx = c.getContext('2d', { willReadFrequently: true });
  cx.drawImage(img, 0, 0);
  const px = new Uint32Array(cx.getImageData(0, 0, c.width, c.height).data.buffer), W = c.width;
  const out = new Int16Array(rows * cols * 4);
  for (let r = 0, i = 0; r < rows; r++) for (let f = 0; f < cols; f++, i += 4) {
    let x0 = fw, y0 = fh, x1 = -1, y1 = -1;
    for (let y = 0; y < fh; y++) for (let x = 0, p = (r * fh + y) * W + f * fw; x < fw; x++, p++) {
      if (!(px[p] >>> 24)) continue;
      if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; y1 = y;
    }
    if (x1 >= 0) { out[i] = x0; out[i + 1] = y0; out[i + 2] = x1 - x0 + 1; out[i + 3] = y1 - y0 + 1; }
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
  return ASSETS.data[cat][id] = {
    ...def, img, fw, fh, frames: def.frames || Math.max(1, Math.floor(img.width / fw)), fps: def.fps || 6, scale: def.scale || 1,
    cols: Math.floor(img.width / fw), rows: def.rows || 1, ax: def.ax ?? fw / 2, ay: def.ay ?? fh / 2,
  };
}

// Calcula las cajas de a poco, sin trabar el juego.
async function findAllBoxes(list) {
  let t = performance.now();
  for (const e of list) {
    if (e.fw > 512) continue;
    try { e.boxes = findBoxes(e); } catch (_) { return false; }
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
  // las cajas se calculan de a poco mientras se ve el menú
  findAllBoxes(Object.keys(ASSETS.data).filter((c) => c !== 'tiles' && c !== 'icons').flatMap((c) => Object.values(ASSETS.data[c]))).then((ok) => { if (ok) ASSETS.boxed = true; });
  const n = Object.values(ASSETS.data).reduce((a, c) => a + Object.keys(c).length, 0);
  if (n) console.log(`[assets] ${n} sprites cargados`);
}
