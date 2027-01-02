// Dibujo de los poderes con sprites de assets/powers. Cada función devuelve false si
// falta el sprite, y entonces el poder se dibuja por código como siempre.
import { ASSETS } from './assets.js';
import { auraTexture } from './fxtex.js';

const TAU = Math.PI * 2;

export const powerSprite = (id) => ASSETS.get('powers', id);

// Sprite de un poder según su nivel: `<id>_2` desde la primera característica y `<id>_3` desde la segunda.
// Si ese dibujo no existe usa el anterior. `suf` elige una pieza ('_golpe', '_punta'...).
// Con un aspecto puesto (`pw.art`) busca primero sus láminas; lo que no traiga queda con el dibujo de siempre.
export function lookSprite(pw, suf = '') {
  let e = pw.sprites[suf];
  if (e !== undefined) return e;
  e = null;
  for (const id of pw.art === pw.def.id ? [pw.art] : [pw.art, pw.def.id]) {
    for (let n = pw.look; n > 1 && !e; n--) e = powerSprite(`${id}_${n}${suf}`);
    e = e || powerSprite(id + suf);
  }
  if (ASSETS.loaded && !ASSETS.lazy[pw.def.id] && !ASSETS.lazy[pw.art]) pw.sprites[suf] = e;
  return e;
}

// Deja el lienzo apuntando en `angle`. Hacia la izquierda se espeja, para que el dibujo no quede cabeza abajo.
// `mira`: figura de perfil que corre. No gira con el rumbo: mira hacia el lado al que va y se inclina apenas.
function aim(ctx, entry, angle, left = Math.cos(angle) < 0) {
  if (entry.mira) { if (left) ctx.scale(-1, 1); ctx.rotate(Math.sin(angle) * entry.mira); return; }
  ctx.rotate(angle);
  if (left) ctx.scale(1, -1);
}

// Sprite que apunta en `angle`. `left`: de qué lado mira, para las figuras de perfil que van casi derecho para arriba o para abajo.
export function putAimed(ctx, entry, frame, angle, opts = {}) {
  aim(ctx, entry, angle, entry.mira ? opts.left : undefined);
  ASSETS.put(ctx, entry, frame, opts);
}

// Figuras repartidas en círculo: de pie (forma 'pie') o apuntando hacia afuera ('radial'). `ronda`: miran para donde va la vuelta.
export function ringSprites(ctx, entry, x, y, r, { t = 0, rot = 0, k = 1, n = 0, glow = 0.6 } = {}) {
  n = Math.max(5, Math.min(44, n || Math.round((TAU * r) / entry.paso)));
  const alt = entry.alterna && powerSprite(entry.alterna);
  if (alt && n % 2) n++;
  const items = [];
  for (let i = 0; i < n; i++) items.push([rot + (i * TAU) / n, i]);
  if (entry.forma === 'pie') items.sort((a, b) => Math.sin(a[0]) - Math.sin(b[0]));
  for (const [a, i] of items) {
    const e = alt && i % 2 ? alt : entry;
    const f = Math.floor(t * e.fps + i * 2.6) % e.frames;
    ctx.save();
    ctx.translate(x + Math.cos(a) * r, y + Math.sin(a) * r);
    if (entry.mira) aim(ctx, entry, entry.ronda ? a + Math.PI / 2 : a); else if (entry.forma === 'pie') { if (i % 2) ctx.scale(-1, 1); } else { ctx.rotate(a); if (entry.derecho && Math.cos(a) < 0) ctx.scale(1, -1); }
    ASSETS.put(ctx, e, f, { k, glow });
    ctx.restore();
  }
}

// Anillo entero en una sola lámina (forma 'aro'), dibujado para un radio `r`. `gira`: radianes por segundo;
// `base`: otra lámina que va debajo sin girar, para lo que siempre sube (las llamas).
// `encima`: figuras que recorren el anillo despacio (`cuantos`).
export function wholeRing(ctx, entry, x, y, r, t, glow = 0.35) {
  const b = entry.base && powerSprite(entry.base);
  ctx.save();
  ctx.translate(x, y);
  if (b) ASSETS.put(ctx, b, ASSETS.frame(b, t), { k: r / b.r, glow });
  if (entry.gira) ctx.rotate(t * entry.gira);
  ASSETS.put(ctx, entry, ASSETS.frame(entry, t), { k: r / entry.r, glow });
  ctx.restore();
  const o = entry.encima && powerSprite(entry.encima);
  if (o) ringSprites(ctx, o, x, y, r, { t, rot: t * 0.3, k: r / entry.r, n: entry.cuantos, glow });
}

// El poder que te rodea, para un radio `r`: un anillo entero, o figuras en ronda sobre un campo de su color. `angle`: cuánto giró.
export function auraSprite(ctx, e, x, y, r, angle, t, color) {
  if (e.forma === 'aro') { wholeRing(ctx, e, x, y, r, t); return; }
  r *= 1 + Math.sin(t * 4) * 0.03;
  ctx.save(); ctx.translate(x, y); ctx.rotate(angle * 0.6); ctx.globalAlpha = 0.4;
  ctx.drawImage(auraTexture(color), -r, -r, r * 2, r * 2);
  ctx.restore();
  ringSprites(ctx, e, x, y, r * 0.93, { t, rot: angle * 0.5 });
}

// Onda que se abre: usada por las novas y las habilidades de clase. `k` va de 0 a 1; `id` puede ser el sprite ya elegido.
export function waveSprites(ctx, id, x, y, maxR, k, t, spin = 0) {
  const e = typeof id === 'string' ? powerSprite(id) : id;
  if (!e) return false;
  if (e.forma === 'aro') { // la onda entera en una lámina: sus cuadros van del radio `desde` al final, ya con el fuego deshaciéndose
    const q = Math.max(0, (k - e.desde) / (1 - e.desde)), f = Math.min(e.frames - 1, Math.floor(q * e.frames));
    ctx.save(); ctx.translate(x, y);
    ASSETS.put(ctx, e, f, { k: (maxR * k) / (e.r * (e.desde + ((1 - e.desde) * f) / e.frames)), glow: 0.35 });
    ctx.restore();
    return true;
  }
  const alpha = ctx.globalAlpha;
  ctx.globalAlpha = alpha * Math.min(1, (1 - k) / 0.3);
  ringSprites(ctx, e, x, y, maxR * k, { t, rot: spin * k, k: 0.45 + 0.65 * k, n: Math.round((TAU * maxR * 0.8) / e.paso) });
  ctx.globalAlpha = alpha;
  return true;
}

// La onda de un poder: su frente y, adentro, un velo de color que se apaga a medida que se abre.
export function novaSprite(ctx, e, x, y, maxR, k, t, color) {
  if (!waveSprites(ctx, e, x, y, maxR, k, t, 0.5)) return false;
  ctx.globalAlpha = 0.16 * (1 - k); ctx.fillStyle = color;
  ctx.beginPath(); ctx.arc(x, y, maxR * k, 0, TAU); ctx.fill();
  ctx.globalAlpha = 1;
  return true;
}

// Golpe en arco: la lámina entera dura lo que dura el golpe. `q` es cuánto avanzó, de 0 a 1.
export function slashSprite(ctx, e, x, y, q, angle, k) {
  ctx.save(); ctx.translate(x, y);
  ctx.globalAlpha = Math.min(1, (1 - q) * 3);
  putAimed(ctx, e, Math.min(e.frames - 1, Math.floor(q * e.frames)), angle, { k, glow: 0.35 });
  ctx.restore(); ctx.globalAlpha = 1;
}

// Animación de una sola vez (impactos y explosiones) como efecto del juego. `id` puede ser el sprite ya elegido.
// `r`: radio en el mundo, para los sprites que guardan el suyo. `low`: se dibuja en el piso, debajo de los enemigos.
// `mid`: encima de los enemigos pero debajo del jugador, para que las explosiones no lo tapen. `wait`: segundos que espera.
// `additive`: se suma a lo que hay abajo, como la luz; las láminas con color propio (`solido`) quedarían blancas y van encima sin sumarse.
export function oneShot(game, id, x, y, { k = 1, r = 0, angle = null, follow = null, additive = false, low = false, mid = false, glow = 0.35, wait = 0 } = {}) {
  const e = typeof id === 'string' ? powerSprite(id) : id;
  if (!e) return false;
  if (r && e.r) k = r / e.r;
  if (additive && e.solido) { additive = false; mid = true; }
  game.addEffect({ dur: e.frames / e.fps, wait, additive, low, mid, draw(ctx, q) {
    ctx.save();
    ctx.globalAlpha = Math.min(1, (1 - q) * 5);
    ctx.translate(follow ? follow.x : x, follow ? follow.y : y);
    const f = Math.min(e.frames - 1, Math.floor(q * e.frames));
    if (angle === null) ASSETS.put(ctx, e, f, { k, glow }); else putAimed(ctx, e, f, angle, { k, glow });
    ctx.restore(); ctx.globalAlpha = 1;
  } });
  return true;
}

// Tramo que se repite en línea recta desde (0,0) hacia +x.
export function tileLine(ctx, entry, len, frame, k, fit = false) {
  let w = entry.fw * k, n = Math.ceil(len / w);
  if (fit) { n = Math.max(1, Math.round(len / w)); w = len / n; }
  ctx.save();
  if (!fit) { ctx.beginPath(); ctx.rect(0, -entry.fh * k, len, entry.fh * k * 2); ctx.clip(); }
  // cada tramo pisa medio píxel al siguiente para que no se vean costuras al rotar
  ctx.translate(entry.ax * k, 0);
  for (let i = 0; i < n; i++) { ASSETS.put(ctx, entry, frame, { k, dw: w + 0.6, glow: 0.2, cut: fit ? Infinity : ((len - i * w) * entry.fw) / (w + 0.6) }); ctx.translate(w, 0); }
  ctx.restore();
}

// Haz desde (x, y) hacia `angle`: el tramo que se repite, con un adorno al empezar y otro en la punta. Si el aspecto trae de dónde
// sale (`_origen`: la nave, el ojo), esa figura va a `lejos` del centro y el haz arranca en ella. `side`: el que se abre de otro haz.
export function beamSprite(ctx, pw, e, x, y, angle, t, { range, width, fade = 1, side = false }) {
  const base = pw.def.base.width, flick = 1 + Math.sin(t * 40) * 0.12, tip = lookSprite(pw, '_punta'), org = side ? null : lookSprite(pw, '_origen');
  const gap = side ? 0 : org ? org.lejos : 14, ends = [[range - gap, 1]];
  if (!org) ends.unshift([4, 0.6]);
  ctx.save(); ctx.translate(x, y); ctx.rotate(angle);
  ctx.globalAlpha = 0.06 * fade; ctx.fillStyle = pw.color;
  ctx.fillRect(0, -width * 0.8 * flick, range, width * 1.6 * flick);
  ctx.globalAlpha = 0.95 * fade;
  ctx.scale(1, 0.4 + 0.6 * fade);
  ctx.translate(gap, 0);
  tileLine(ctx, e, range - gap, ASSETS.frame(e, t), (width / (e.ancho || base)) * (0.85 + 0.15 * flick));
  if (tip) for (const [d, k] of ends) { ctx.save(); ctx.translate(d, 0); ASSETS.put(ctx, tip, ASSETS.frame(tip, t), { k: (width / base) * k, glow: 0.3 }); ctx.restore(); }
  ctx.restore();
  if (org) {
    ctx.save(); ctx.globalAlpha = fade; ctx.translate(x + Math.cos(angle) * gap, y + Math.sin(angle) * gap);
    putAimed(ctx, org, ASSETS.frame(org, t), org.derecho ? 0 : angle, { glow: 0.4 });
    ctx.restore();
  }
  ctx.globalAlpha = 1;
}

export const CHAIN = 0.24, HOP = 0.075; // lo que tarda en apagarse una cadena, y en ir de un punto al otro la figura que vuela

// Tramo que se repite a lo largo de una línea quebrada, a los `t` segundos; se apaga en `dur`. `k`: escala; sin ella, las
// láminas con color propio se achican en los saltos cortos para no aplastarse. Con una figura que vuela (`fly`) la línea
// crece detrás de ella y cada parte se apaga por su lado.
export function lineSprite(ctx, e, pts, t, dur, { k = 0, fly = null } = {}) {
  const hop = fly ? HOP : 0, f = Math.floor(t * e.fps);
  const leg = (i) => { const [ax, ay] = pts[i - 1], [bx, by] = pts[i]; return [ax, ay, Math.hypot(bx - ax, by - ay), Math.atan2(by - ay, bx - ax)]; };
  for (let i = 1; i < pts.length; i++) {
    const [x, y, len, a] = leg(i), go = fly ? Math.min(1, t / hop - i + 1) : 1, q = Math.max(0, t - i * hop) / dur;
    if (len * go < 1 || q >= 1) continue;
    ctx.save(); ctx.globalAlpha = 1 - q * q; ctx.translate(x, y); ctx.rotate(a);
    if (e.derecho && Math.cos(a) < 0) ctx.scale(1, -1); // lo que cuelga del tramo queda para abajo
    tileLine(ctx, e, len * go, (f + i) % e.frames, k || (e.solido ? Math.max(0.5, Math.min(1, len / e.fw)) : 1), true);
    ctx.restore();
  }
  const i = fly ? Math.floor(t / hop) + 1 : pts.length;
  if (i >= pts.length) return;
  const [x, y, len, a] = leg(i), d = len * (t / hop - i + 1);
  ctx.save(); ctx.translate(x + Math.cos(a) * d, y + Math.sin(a) * d);
  putAimed(ctx, fly, ASSETS.frame(fly, t), a, { glow: 0.35 });
  ctx.restore();
}
