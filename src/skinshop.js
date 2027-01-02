// Pantalla de aspectos: cada dibujo se ve animado como en la partida, antes de comprarlo con el oro juntado.
import { SKINS, skinOn, skinSheets, ownsSkin } from './data/skins.js';
import { POWERS } from './data/powers.js';
import { ELEMENTS } from './data/elements.js';
import { CLASSES } from './data/classes.js';
import { MAPS } from './data/maps.js';
import { ENEMY_TYPES } from './data/enemies.js';
import { ASSETS } from './assets.js';
import { powerSprite, lookSprite, putAimed, wholeRing, ringSprites, auraSprite, novaSprite, slashSprite, beamSprite, lineSprite, CHAIN, HOP } from './fxsprites.js';
import { computeStats, traitsAt, fallMark, fallSprite, SLASH } from './powers.js';
import { pieceOf } from './pieces.js';
import { DANGER } from './events.js';
import { steer } from './traits.js';
import { GameMap } from './map.js';
import { putHero } from './render.js';
import { drawSilhouette } from './character.js';
import { makeCanvas } from './gfx.js';
import { icon } from './icons.js';
import { locale } from './i18n.js';

const LEVELS = [1, 3, 6]; // donde cambia el dibujo
const STAGE = {}, THUMB = {}; // pedazo de mundo que se ve: en la escena grande y en las miniaturas
const MID = 0.568; // las llamas suben, así que el centro de la vista va un poco más abajo del medio
const STOP = 0.62; // en qué parte de un golpe en arco se frenan las miniaturas

const CLEAR = { x: 245, y: 195 }; // lugar despejado de la Pradera

// Un poder suelto, con lo justo para buscar sus dibujos (ver lookSprite y pieceOf).
function sample(power, skin, level) {
  const def = POWERS[power], traits = traitsAt(def, level);
  return { def, traits, has: Object.fromEntries(traits.map((tr) => [tr.id, tr])), art: skinSheets(power, skin), color: skin.color || ELEMENTS[def.element].color, look: 1 + traits.length, sprites: {} };
}

// La pieza que representa a un poder en las miniaturas: lo que cae, lo que se ve siempre o el golpe.
const face = (pw) => ['_cae', '', '_golpe'].find((suf) => lookSprite(pw, suf)) || '';

// Pone una lámina en (x, y). `angle`: hacia dónde apunta; `rot`: cuánto gira. Con `once` corre una sola vez, desde t = 0, y después no se ve.
// `light`: se suma a lo de abajo, menos las láminas con color propio (ver oneShot).
function put(ctx, e, x, y, t, { k = 1, angle = null, rot = 0, glow = 0.35, alpha = 1, once = false, light = false } = {}) {
  if (!e || t < 0 || (once && t * e.fps >= e.frames)) return;
  const f = once ? Math.floor(t * e.fps) : ASSETS.frame(e, t);
  ctx.save();
  if (light && !e.solido) ctx.globalCompositeOperation = 'lighter';
  ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha = once ? Math.min(1, (1 - (t * e.fps) / e.frames) * 5) : alpha;
  if (angle === null) ASSETS.put(ctx, e, f, { k, glow }); else putAimed(ctx, e, f, angle, { k, glow });
  ctx.restore();
}

// Línea que une puntos, con la misma regla; `light: false` es para las que tampoco se suman en la partida.
function bolt(ctx, e, pts, t, dur, { light = true, ...o } = {}) {
  if (!e || t < 0) return;
  ctx.save();
  if (light && !e.solido) ctx.globalCompositeOperation = 'lighter';
  lineSprite(ctx, e, pts, t, dur, o);
  ctx.restore();
}

// Lo que una característica deja un rato en el piso: aparece creciendo y al final se apaga.
function stain(ctx, pw, tr, x, y, r, t) {
  const e = powerSprite(pieceOf(pw, tr));
  if (e && t < tr.dur) put(ctx, e, x, y, t, { k: (r / e.r) * (0.5 + 0.5 * Math.min(1, t / 0.2)), glow: 0.1, alpha: 0.95 * Math.min(1, (tr.dur - t) / 0.4) });
}

// Pedazos sueltos que salen de (x, y), uno en cada ángulo de `dirs`, a `speed` y durante `life` segundos.
function spray(ctx, pw, tr, x, y, t, speed, life, dirs) {
  const e = powerSprite(pieceOf(pw, tr));
  if (e && t >= 0 && t < life) for (const a of dirs) put(ctx, e, x + Math.cos(a) * speed * t, y + Math.sin(a) * speed * t, t, { angle: a, glow: 0.4, alpha: Math.min(1, (life - t) / 0.12) });
}

// Un enemigo de muestra, parado en (x, y) o flotando a `z` del piso.
function dummy(ctx, x, y, t, z = 0, rot = 0) {
  const e = ASSETS.get('enemies', 'limo'), size = ENEMY_TYPES.limo.size;
  if (!e) return;
  ctx.save(); ctx.translate(x, y - z); ctx.rotate(rot);
  ASSETS.put(ctx, e, ASSETS.animFrame(ASSETS.anim(e, 'mover'), t), { k: (size * 2.4 * e.scale) / e.fh });
  ctx.restore();
}

// Cómo se muestra cada tipo de poder según el reloj `t`. `view` es el pedazo de mundo que siempre entra (ancho y alto);
// `hero(x, y)` dibuja al héroe. Los tiempos y los tamaños son los del juego. `thumb` es para los que no se reconocen
// en una sola lámina: cuánto ocupa la miniatura y cómo se dibuja.
const SCENES = {
  // Lo que te rodea. Lo que sale del piso agarra a dos enemigos por vez; el que está por morir desaparece de un bocado.
  aura: { view: (pw, s) => [400, 440].map((v) => Math.max(v, 2 * s.radius + 100)), draw(ctx, pw, s, t, w, h, hero) {
    if (pw.has.grito) { wailing(ctx, pw, s, t, w, h, hero); return; }
    const { tentaculos: arms, devora: eat } = pw.has, x = w / 2, y = h * MID, e = lookSprite(pw);
    if (e) auraSprite(ctx, e, x, y, s.radius, t * 0.6, t, pw.color);
    if (!arms) { hero(x, y); return; }
    const foes = [[-0.56, -0.32], [0.52, -0.36], [0.46, 0.44], [-0.5, 0.42]].map(([a, b]) => [x + a * s.radius, y + b * s.radius]);
    const beat = Math.floor(t / arms.every), left = t - beat * arms.every - 0.28, now = foes.filter((_, i) => i % 2 === beat % 2);
    const gone = (i) => (eat ? (t + 11.45 - 3 * i) % 12 : 9); // hace cuánto se lo tragó: a uno cada tres segundos, recién golpeado
    const mark = powerSprite(pieceOf(pw, arms)), hit = powerSprite(pieceOf(pw, arms, '_golpe')), gulp = eat && powerSprite(pieceOf(pw, eat));
    if (left < 0) for (const p of now) warn(ctx, mark, ...p, arms.radius, 1 + left / 0.28, t);
    for (const [i, p] of foes.entries()) if (gone(i) < 0.1 || gone(i) > 1.3) dummy(ctx, ...p, t);
    hero(x, y);
    for (const p of now) put(ctx, hit, ...p, left, { once: true, k: hit ? arms.radius / hit.r : 1 });
    for (const [i, p] of foes.entries()) put(ctx, gulp, ...p, gone(i), { once: true, k: gulp ? (ENEMY_TYPES.limo.size * 1.6) / gulp.r : 1 });
  }, thumb: { size: () => [170, 92], draw(ctx, e, w, h, t) { // la parte de arriba de la ronda, girando
    const k = Math.max(1, 46 / e.fh); // las figuras chicas, un poco más grandes
    if (e.forma === 'aro') wholeRing(ctx, e, w / 2, h / 2 + e.r * 0.94 - 8, e.r, t);
    else ringSprites(ctx, e, w / 2, h / 2 + 100, 110, { t, rot: t * 0.3, k, n: Math.round((Math.PI * 220) / (e.paso * k)) });
  } } },

  // Un tiro atrás de otro hacia la derecha, a tres lugares. Donde pega se ve lo que suma cada nivel.
  projectile: { view: (pw) => (pw.has.divide ? [540, 430] : pw.def.id === 'orbe_luz' ? [440, 350] : pw.def.id === 'cuchillas_metal' ? [500, 340] : pw.def.id === 'proyeccion' ? [500, 370] : [400, 330]), draw(ctx, pw, s, t, w, h, hero) {
    if (pw.def.aim === 'random') { (pw.def.id === 'burbujas' ? scattered : seekers)(ctx, pw, s, t, w, h, hero); return; }
    if (pw.def.aim === 'behind') { backwards(ctx, pw, s, t, w, h, hero); return; }
    if (pw.def.id === 'cuchillas_metal') { returning(ctx, pw, s, t, w, h, hero); return; }
    if (pw.def.id === 'proyeccion') { haunting(ctx, pw, s, t, w, h, hero); return; }
    const { explota: boom, llamas: fire, esquirlas: bits, escarcha: frost } = pw.has, n = Math.round(s.count), x = w / 2 - 135, y = h / 2 + 35, far = bits ? 200 : 250, last = Math.floor(t / s.cooldown), shots = [];
    const spot = (i) => { const a = [-0.55, -0.1, 0.28][i % 3]; return [a, x + Math.cos(a) * far, y + Math.sin(a) * far]; };
    for (let i = Math.max(0, last - 5) * n; i < (last + 1) * n; i++) {
      const [a] = spot(i), age = t - Math.floor(i / n) * s.cooldown, d = Math.min(far, age * s.speed);
      shots.push({ a, t: age - far / s.speed, x: x + Math.cos(a) * d, y: y + Math.sin(a) * d, third: Math.floor(i / n) % 3 === i % 3 });
    }
    if (fire) for (const q of shots) if (q.t > 0) stain(ctx, pw, fire, q.x, q.y, fire.radius, q.t);
    if (frost) for (let i = 0; i < 3; i++) dummy(ctx, ...spot(i).slice(1), t);
    hero(x, y);
    const hit = powerSprite(boom ? pieceOf(pw, boom) : `imp_${pw.def.element}`);
    for (const q of shots) {
      if (q.t < 0) put(ctx, lookSprite(pw), q.x, q.y, t, { k: s.size / pw.def.base.size, angle: q.a, glow: 0.6 });
      else if (hit) put(ctx, hit, q.x, q.y, q.t, { once: true, k: boom ? boom.radius / hit.r : 0.5 + s.size / 18, angle: boom ? null : q.a });
      if (bits) spray(ctx, pw, bits, q.x, q.y, q.t, 430, 0.35, [-0.6, 0, 0.6].map((d) => q.a + d));
      if (frost && q.third) { const e = powerSprite(pieceOf(pw, frost)); put(ctx, e, q.x, q.y, q.t, { once: true, k: e ? frost.radius / e.r : 1 }); }
    }
  } },

  // Cae siempre en el mismo lugar, al lado del héroe.
  strike: { view: () => [460, 400], draw(ctx, pw, s, t, w, h, hero) {
    const { crater, fragmentos: bits, salta: leap, rebote: twice, astillas: chips, hielo: ice, contagia: curse, guadana: scythe } = pw.has, fall = lookSprite(pw, '_cae'), hit = lookSprite(pw, '_golpe');
    const sky = hit && hit.ay > 300, x = w / 2 + 45, y = h / 2 + (sky ? 95 : 20), r = s.radius, base = pw.def.base.radius; // las columnas que bajan del cielo pegan más abajo, para que entren
    const ends = curse && (scythe ? scythe.wait + 0.3 : 0.8); // cuándo muere el maldito: ahí la maldición pasa a los otros
    const age = t % (s.delay + (crater || ice || { dur: curse ? ends + 0.95 : 1.4 }).dur + (twice ? twice.wait : 0)), left = age - s.delay, near = leap ? [[x - 100, y - 45], [x + 105, y + 15]] : curse ? [[x - 98, y - 48], [x + 106, y + 8], [x + 12, y + 104]] : [];
    const drop = (r, left) => {
      if (left >= 0) put(ctx, hit, x, y, left, { once: true, k: r / ((hit && hit.r) || base) });
      else if (fall && left > -s.delay) fallSprite(ctx, fall, x, y, 1 + left / s.delay, r / (fall.r || base), t);
    };
    if (left < 0) { ctx.save(); ctx.translate(x, y); fallMark(ctx, r, age / s.delay, pw.color, t); ctx.restore(); }
    else if (crater) stain(ctx, pw, crater, x, y, r * crater.size, left);
    else if (ice) stain(ctx, pw, ice, x, y, ice.radius, left);
    else if (twice && left < twice.wait) {
      warn(ctx, powerSprite(pieceOf(pw, twice)), x, y, r * twice.size, left / twice.wait, left);
    } else if (scythe && left < scythe.wait) warn(ctx, powerSprite(pieceOf(pw, scythe, '_marca')), x, y, r * scythe.size, left / scythe.wait, left);
    for (const [a, b] of near) dummy(ctx, a, b, t);
    if (s.status?.curse && !(left >= ends)) dummy(ctx, x, y, t);
    hero(w / 2 - 150, h / 2 + (sky ? 135 : 105));
    if (leap) for (const p of near) { bolt(ctx, powerSprite(pieceOf(pw, leap)), [[x, y], p], left, 0.26, { k: 1 }); put(ctx, zap(pw, leap), ...p, left, { once: true, k: 0.8, light: true }); }
    drop(r, left);
    if (chips) spray(ctx, pw, chips, x, y, left, 380, 0.32, [...Array(chips.n).keys()].map((i) => 0.4 + (i * Math.PI * 2) / chips.n));
    if (twice) drop(r * twice.size, left - twice.wait);
    if (scythe) { const e = powerSprite(pieceOf(pw, scythe)); put(ctx, e, x, y, left - scythe.wait, { once: true, k: e ? (r * scythe.size) / e.r : 1 }); }
    if (curse) for (const p of near) bolt(ctx, powerSprite(pieceOf(pw, curse)), [[x, y], p], left - ends - 0.12, 0.4, { k: 1, light: false });
    if (bits && left >= 0) for (const a of [-0.6, 0.68, 2.3, 3.9]) { // los pedazos saltan en arco y estallan al caer
      const k = left / 0.52, d = r * 1.35 * Math.min(1, k), bx = x + Math.cos(a) * d, by = y + Math.sin(a) * d, end = powerSprite(pieceOf(pw, bits, '_golpe'));
      if (k < 1) put(ctx, powerSprite(pieceOf(pw, bits)), bx, by - 95 * 4 * k * (1 - k), left, { rot: left * 9, glow: 0.5 });
      else if (end) put(ctx, end, bx, by, left - 0.52, { once: true, k: bits.radius / end.r });
    }
  } },

  // Un golpe atrás de otro, a tres lugares.
  melee: { view: () => [480, 400], draw(ctx, pw, s, t, w, h, hero) {
    const [blade, back] = pw.traits, x = w / 2 - 65, y = h / 2 + 15, k = s.radius / pw.def.base.radius, e = lookSprite(pw), last = Math.floor(t / s.cooldown);
    for (let i = Math.max(0, last - 1); i <= last && e; i++) {
      const a = [-0.35, 0.3, 0][i % 3], age = t - i * s.cooldown, q = age / SLASH, q2 = (age - 0.18) / SLASH, d = s.radius * 0.6 + 430 * age;
      if (q < 1) slashSprite(ctx, e, x, y, q, a, k);
      if (back && q2 >= 0 && q2 < 1) slashSprite(ctx, e, x, y, q2, a + Math.PI, k);
      if (blade && age < 0.5) put(ctx, powerSprite(pieceOf(pw, blade)), x + Math.cos(a) * d, y + Math.sin(a) * d, age, { angle: a, glow: 0.4 });
    }
    hero(x, y);
  }, thumb: { size: (e) => { const b = ASSETS.box(e, Math.floor(STOP * e.frames)); return [b[3], b[2]]; }, draw(ctx, e, w, h, t) { // apuntando para arriba: barre de izquierda a derecha y se queda un momento
    const b = ASSETS.box(e, Math.floor(STOP * e.frames));
    slashSprite(ctx, e, w / 2 + e.ay - b[1] - b[3] / 2, h / 2 - e.ax + b[0] + b[2] / 2, Math.min(STOP, (t % 1.5) / 1.1), -Math.PI / 2, 1);
  } } },

  // La onda entera. Entre una y otra espera menos que en la partida.
  nova: { view: (pw, s) => [2 * s.radius + 110, 2 * s.radius + (pw.has.rompiente ? 170 : 110)], draw(ctx, pw, s, t, w, h, hero) {
    const { resaca: back, rompiente: burst, picos: crown, quiebra: crack, marca: brand, lanzas: spears } = pw.has, r = s.radius, x = w / 2 + Math.min(70, w / 2 - r - 55), y = h / 2 + (burst ? 30 : 0), { color } = pw, age = t % (crown ? 3.6 : 2.4), left = age - s.duration;
    if (left < 0) novaSprite(ctx, lookSprite(pw), x, y, r, age / s.duration, t, color);
    else if (back && left < 0.7) novaSprite(ctx, powerSprite(pieceOf(pw, back)), x, y, r, 1 - left / 0.7, t, color);
    else if (crown && left < crown.dur) { // el círculo que queda en el piso: sale creciendo y al final se apaga
      const e = powerSprite(pieceOf(pw, crown));
      if (e) { ctx.globalAlpha = Math.min(1, (crown.dur - left) / 0.35); ringSprites(ctx, e, x, y, r * 0.7, { t: left, rot: 0.3, k: 0.5 + 0.5 * Math.min(1, left / 0.2), glow: 0.25 }); ctx.globalAlpha = 1; }
    }
    for (const [i, [a, b]] of (crack || brand ? [[-0.4, -0.22], [0.4, -0.16], [-0.28, 0.36], [0.33, 0.38]] : []).entries()) {
      const p = [x + a * r, y + b * r], caught = Math.hypot(a, b) * s.duration;
      if (brand) { // la onda los marca y un rato después la marca estalla
        const q = age - caught, end = brand.wait + i * 0.07, e = powerSprite(pieceOf(pw, brand, '_golpe'));
        dummy(ctx, ...p, t);
        if (q >= 0 && q < end) put(ctx, powerSprite(pieceOf(pw, brand)), ...p, q, { glow: 0.4, alpha: Math.min(1, q / 0.1, (end - q) / 0.12 + 0.2) });
        put(ctx, e, ...p, q - end, { once: true, k: e ? brand.radius / e.r : 1, glow: 0.15 });
        continue;
      }
      const end = s.duration + 0.25 + i * 0.5, e = powerSprite(pieceOf(pw, crack)); // los agarra la onda, quedan duros y se rompen
      if (age < end) dummy(ctx, ...p, Math.min(t, t - age + caught)); else put(ctx, e, ...p, age - end, { once: true, k: e ? crack.radius / e.r : 1 });
    }
    if (spears) spray(ctx, pw, spears, x, y, age, 640, 0.6, [...Array(spears.n).keys()].map((i) => 0.3 + (i * Math.PI * 2) / spears.n));
    hero(x, y);
    const e = burst && powerSprite(pieceOf(pw, burst)), at = [...Array(e ? burst.n : 0).keys()].map((i) => [((i + 0.5) * Math.PI * 2) / burst.n, (i * 0.11) % 0.25]);
    for (const [a, wait] of at.sort((p, q) => Math.sin(p[0]) - Math.sin(q[0]))) put(ctx, e, x + Math.cos(a) * r, y + Math.sin(a) * r, left - wait, { once: true, k: burst.radius / e.r });
  }, thumb: { size: () => [170, 92], draw(ctx, e, w, h, t) {
    const x = w / 2, y = h / 2;
    if (e.mira) for (const [i, [a, b]] of [[-18, -22], [34, 2], [-36, 22]].entries()) put(ctx, e, x + a, y + b, t + i * 0.17); // en manada
    else if (e.forma === 'aro') { // la onda entera, achicada: se abre y se queda un momento en su mejor cuadro
      const best = Math.floor(e.frames * 0.45), k = 41 / (e.r * (e.desde + ((1 - e.desde) * best) / e.frames));
      put(ctx, e, x, y, Math.min(best + 0.5, (t % 1.6) * e.fps) / e.fps, { k });
    } else ringSprites(ctx, e, x, y + 122, 110, { t, rot: -Math.PI / 2, n: Math.round((Math.PI * 220) / e.paso) });
  } } },

  // De enemigo en enemigo. El rayo, en el nivel 6, se abre en dos después del primero. Las almas, desde el nivel 3, van menos seguido
  // que en la partida: el último golpeado muere y suelta la suya, que persigue a otro, y en el 6 la cadena vuelve por donde vino.
  chain: { view: () => [480, 350], draw(ctx, pw, s, t, w, h, hero) {
    const { descarga, divide, alma: soul, eco: echo } = pw.has, x = w / 2 - 150, y = h / 2 + 30, age = t % (soul ? 1.9 : s.cooldown), e = lookSprite(pw), fly = lookSprite(pw, '_vuela'), hop = fly ? HOP : 0;
    const [a, b, c, d, f] = [[100, -8], [180, -85], [290, -70], [185, 75], [300, 62]].map((p) => [x + p[0], y + p[1]]);
    const lines = divide ? [[0, [x, y], a], [hop, a, b, c], [hop, a, d, f]] : [[0, [x, y], a, b, c, f, ...(soul ? [d] : [])].slice(0, 2 + Math.round(s.count))];
    const gone = 5 * hop, imp = powerSprite(`imp_${pw.def.element}`), marks = []; // cuándo le llega al que muere
    for (const p of divide ? [b, c, a, f, d] : lines[0].slice(2)) if (!soul || p !== d || age < gone || age > 1.6) dummy(ctx, ...p, t);
    for (const [from, ...pts] of lines) bolt(ctx, e, pts, age - from, CHAIN, { fly });
    for (const [from, ...pts] of lines) for (let i = 1; i < pts.length; i++) {
      const last = descarga && i === pts.length - 1 && pts[i] !== a, end = last ? powerSprite(pieceOf(pw, descarga)) : lookSprite(pw, '_golpe');
      put(ctx, end, ...pts[i], age - from - i * hop, { once: true, k: last && end ? descarga.radius / end.r : 1, light: true });
    }
    hero(x, y);
    if (echo) {
      const back = lines[0].slice(2).reverse(), q = age - Math.max(echo.wait, gone);
      bolt(ctx, e, back, q, CHAIN, { fly });
      for (const [i, p] of back.entries()) { if (i && i < 4) put(ctx, lookSprite(pw, '_golpe'), ...p, q - i * hop, { once: true, light: true }); put(ctx, imp, ...p, q - i * hop, { once: true, k: 0.8 }); }
    }
    const o = soul && age > gone && chaser(...d, -2.4, age - gone, { speed: 290, turn: 8, life: 1.7, r: 10 }, () => [a, b, c, f], marks);
    if (o) put(ctx, powerSprite(pieceOf(pw, soul)), o.x, o.y, age, { angle: Math.atan2(o.vy, o.vx), glow: 0.4 });
    for (const [a, b, q, r] of marks) put(ctx, imp, a, b, q, { once: true, k: 0.9, angle: r });
  }, thumb: { size: () => [170, 92], draw(ctx, e, w, h, t, pw) { // el rayo y, en la punta, quien lo lleva o el golpe
    const fly = lookSprite(pw, '_vuela'), x = w / 2, y = h / 2, end = [x + (fly ? 42 : 56), y + 2];
    bolt(ctx, e, [[x - 82, y + 16], [x - 26, y - 16], end], t, Infinity);
    put(ctx, fly || lookSprite(pw, '_golpe'), ...end, fly ? t : t % 0.9, { angle: fly ? 0.26 : null, once: !fly, light: true });
  } } },

  // El haz hacia el enemigo más cercano. Desde el nivel 3 se abre en dos al tocarlo y en el 6 caen pilares mientras dura.
  beam: { view: () => [530, 380], draw(ctx, pw, s, t, w, h, hero) {
    const { prisma: open, pilares: falls } = pw.has, x = w / 2 - 205, y = h / 2 + 40, e = lookSprite(pw), age = t % (s.duration + 0.9), left = s.duration - age;
    const [first, ...foes] = [[150, -16], [262, -88], [272, 36], [350, -38], [92, 92], [198, 112]].map(([a, b]) => [x + a, y + b]), angle = Math.atan2(-16, 150), fade = Math.max(0, Math.min(1, left / 0.2, age / 0.12 + 0.2));
    const drops = falls ? [...Array(Math.floor(s.duration / falls.every)).keys()].map((i) => [foes[[3, 1, 4][i % 3]], age - (i + 1) * falls.every - 0.32]) : [];
    for (const [p, q] of drops) if (q < 0 && q > -0.32) warn(ctx, powerSprite(pieceOf(pw, falls)), ...p, falls.radius, 1 + q / 0.32, t);
    if (e && left > 0) {
      beamSprite(ctx, pw, e, x, y, angle, t, { range: s.range, width: s.width, fade });
      if (open) for (const side of [-1, 1]) beamSprite(ctx, pw, powerSprite(pieceOf(pw, open)) || e, ...first, angle + side * open.open, t, { range: open.range, width: s.width * open.width, fade, side: true });
    }
    for (const p of [foes[0], first, foes[2], foes[1], foes[3], foes[4]]) dummy(ctx, ...p, t);
    hero(x, y);
    for (const [p, q] of drops) { const hit = powerSprite(pieceOf(pw, falls, '_golpe')); put(ctx, hit, ...p, q, { once: true, k: hit ? falls.radius / hit.r : 1, glow: 0.15 }); }
  }, thumb: { size: () => [170, 92], draw(ctx, e, w, h, t, pw) { // entero, de donde sale a la punta
    beamSprite(ctx, pw, e, w / 2 - 92, h / 2 + 15, -0.16, t, { range: 160, width: pw.def.base.width });
  } } },

  // Da una vuelta cerca del héroe. Los chispazos van a los que tiene al alcance sin tocarlos.
  // El recorrido va corrido a la derecha para que los botones de nivel no lo tapen en la pantalla chica.
  wanderer: { view: (pw, s) => [340 + 2 * s.radius, 400], draw(ctx, pw, s, t, w, h, hero) {
    const { chispazo, estalla } = pw.has, R = s.radius, cx = w / 2 + 50, cy = h / 2 + 10, e = lookSprite(pw), age = t % (s.duration + (estalla ? 0.9 : 0.3)), left = s.duration - age;
    const at = (q) => { const p = q * 1.1 - Math.PI / 2; return [cx + 95 * Math.sin(p), cy + 70 * Math.sin(2 * p), Math.atan2(140 * Math.cos(2 * p), 95 * Math.cos(p))]; };
    const near = chispazo ? [[-130, -140], [170, 95], [-40, 135]].map((p) => [cx + p[0], cy + p[1]]) : [];
    if (e && left > 0) { const [x, y, a] = at(age); put(ctx, e, x, y, age, { k: R / pw.def.base.radius, rot: e.rumbo ? a : 0, glow: e.halo || 0.25, alpha: 0.92 * Math.min(1, age / 0.4, estalla ? 1 : left / 0.4) }); }
    for (const p of near) dummy(ctx, ...p, t);
    hero(cx - 95, cy);
    if (left <= 0 && estalla) { const [x, y] = at(s.duration), b = powerSprite(pieceOf(pw, estalla)); if (b) put(ctx, b, x, y, -left, { once: true, k: estalla.radius / b.r }); }
    const n = chispazo ? Math.floor(Math.min(age, s.duration - 0.01) / chispazo.every) : 0, q = n && age - n * chispazo.every;
    if (!n || q > 0.5) return;
    const from = at(n * chispazo.every).slice(0, 2), far = (p) => Math.hypot(p[0] - from[0], p[1] - from[1]);
    for (const p of near) if (far(p) > R + ENEMY_TYPES.limo.size && far(p) < chispazo.radius) { bolt(ctx, powerSprite(pieceOf(pw, chispazo)), [from, p], q, 0.24, { k: 1 }); put(ctx, zap(pw, chispazo), ...p, q, { once: true, k: 0.9, light: true }); }
  } },

  // Lo que gira alrededor. Desde el nivel 3 devuelve los disparos y en el 6 la órbita se abre de golpe, más seguido que en la partida.
  orbit: { view: (pw) => (pw.has.embiste ? [470, 430] : [400, 340]), draw(ctx, pw, s, t, w, h, hero) {
    const { bloquea: parry, embiste: charge } = pw.has, x = w / 2, y = h / 2 + 8, e = lookSprite(pw), hit = powerSprite(`imp_${pw.def.element}`), n = Math.round(s.count), loop = 2.8, beat = Math.floor(t / loop);
    const rush = (q) => (charge ? Math.min(1, (q - Math.floor(q / loop) * loop) / charge.time) : 1), turn = (q) => q * s.rotSpeed + (charge ? 5 * charge.time * (Math.floor(q / loop) + rush(q)) : 0);
    const plate = (q, i) => { const a = turn(q) + (i * Math.PI * 2) / n, R = s.radius * (charge ? 1 + (charge.reach - 1) * Math.sin(Math.PI * rush(q)) : 1); return [x + Math.cos(a) * R, y + Math.sin(a) * R, a]; };
    const foes = [[72, -30], [-62, -46], [-56, 54], [54, 56], ...(charge ? [[142, -62], [-136, -70], [-140, 46], [124, 88]] : [])].map(([a, b]) => [x + a, y + b]);
    if (charge) { const wide = powerSprite(pieceOf(pw, charge)); put(ctx, wide, x, y, t - beat * loop, { once: true, k: wide ? (s.radius * charge.reach) / wide.r : 1 }); }
    for (const p of foes) dummy(ctx, ...p, t);
    for (let i = 0; i < n; i++) { const [a, b, c] = plate(t, i); put(ctx, e, a, b, t + (i * 1.7) / (e ? e.fps : 1), { k: s.size / pw.def.base.size, angle: e && (e.rumbo || e.mira) ? c + Math.PI / 2 : null, glow: 0.7 }); }
    hero(x, y);
    for (let f = Math.ceil((t - 0.35) * 60); f <= t * 60; f++) for (let i = 0; i < n; i++) { // los golpes: cuando una placa llega a tocar a un enemigo
      const now = plate(f / 60, i), old = plate((f - 1) / 60, i), far = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1]) - s.size - ENEMY_TYPES.limo.size;
      for (const p of foes) if (far(p, now) < 0 && far(p, old) >= 0) { const a = Math.atan2(p[1] - now[1], p[0] - now[0]); put(ctx, hit, p[0] - Math.cos(a) * 6, p[1] - Math.sin(a) * 6, t - f / 60, { once: true, k: 0.9, angle: a }); }
    }
    if (!parry) return;
    const times = charge ? [1.35, 2.35] : [0.85, 2.3]; // los disparos vienen de donde va a estar una placa
    for (let b = beat - 1; b <= beat + 1; b++) for (const [j, wait] of times.entries()) {
      const at = b * loop + wait, q = t - at, [, , a] = plate(at, (b + j) & 1 ? n - 1 : 0), c = Math.cos(a), d = Math.sin(a), R = s.radius + 20;
      if (q < 0) bullet(ctx, x + c * (R - 210 * q), y + d * (R - 210 * q), a + Math.PI, t);
      else { put(ctx, hit, x + c * R, y + d * R, q, { once: true, k: 0.9, angle: a }); spray(ctx, pw, parry, x + c * R, y + d * R, q, 430, 0.9, [a]); }
    }
  } },

  // Trampas en el piso: los enemigos las pisan y estallan. En el nivel 6 queda una más chica en el mismo lugar, para el que viene atrás.
  mine: { view: (pw) => (pw.has.rearma ? [520, 430] : [480, 400]), draw(ctx, pw, s, t, w, h, hero) {
    const { metralla: bits, rearma: again } = pw.has, x = w / 2, y = h / 2 + 4, base = pw.def.base, boom = lookSprite(pw, '_golpe'), first = 2.5, second = again && first + again.arm + 1.1, loop = again ? 5.4 : 3.9;
    const spots = [[126, -58, -0.25], [-112, 48, Math.PI - 0.1], [92, 104, 1.25]].map(([a, b, from], i) => [x + a, y + b, from, (t + (i * loop) / 3) % loop]);
    const trap = (e, px, py, q, arm, k) => put(ctx, e, px, py, t, { k: (s.radius / base.radius) * k * Math.max(0.6, 1 - (1 - Math.min(1, q / arm)) * 0.4), alpha: q < arm ? 0.55 : 1, glow: 0.7 });
    for (const [a, b, , q] of spots) if (q < first) trap(lookSprite(pw), a, b, q, 0.4, 1); else if (again && q < second) trap(powerSprite(pieceOf(pw, again)), a, b, q - first, again.arm, again.size);
    for (const [a, b, from, q] of spots) for (const [end, k] of [[first, 1], [second, 0.8], [first + loop, 1]]) { // los que vienen caminando
      const d = s.radius * k + ENEMY_TYPES.limo.size + (end - q) * 62;
      if (end > q) dummy(ctx, a + Math.cos(from) * d, b + Math.sin(from) * d, t);
    }
    hero(x - 2, y - 12);
    for (const [a, b, , q] of spots) for (const [end, k] of [[first, 1], [second, again && again.size]]) {
      if (!k || q < end) continue;
      put(ctx, boom, a, b, q - end, { once: true, k: (s.blast * k) / base.blast });
      if (bits && k === 1) spray(ctx, pw, bits, a, b, q - end, 460, 0.42, [...Array(bits.n).keys()].map((i) => 0.3 + (i * Math.PI * 2) / bits.n));
    }
  } },
};

// El golpe de un chispazo suelto: el del aspecto, si lo trae, o el de siempre.
const zap = (pw, tr) => powerSprite(pieceOf(pw, tr, '_golpe')) || powerSprite('imp_rayo');

// Miniatura de los golpes: quietos un momento en su mejor cuadro. De los que son una columna se ve la parte de abajo.
const column = (e) => e.ay > 300;
const HIT = { size: (e) => [e.fw, column(e) ? 132 : e.fh], draw(ctx, e, w, h, t) {
  const [x, y] = column(e) ? [w / 2, h - 32] : [(w - e.fw) / 2 + e.ax, (h - e.fh) / 2 + e.ay];
  put(ctx, e, x, y, Math.min(Math.floor(e.frames * 0.45) + 0.5, (t % 1.6) * e.fps) / e.fps, { glow: 0.3 });
} };

// Aviso en el piso de un golpe que está por llegar: crece con `q`, de 0 a 1 (ver Strike.draw).
function warn(ctx, e, x, y, r, q, t) { if (e) put(ctx, e, x, y, t, { k: (r / e.r) * (0.7 + 0.3 * q), alpha: Math.min(1, q * 4), glow: 0.3 }); }

// Un disparo enemigo que va hacia `a`, con el borde rojo que llevan todos.
function bullet(ctx, x, y, a, t) {
  put(ctx, ASSETS.get('shots', 'orbe_violeta'), x, y, t, { angle: a, glow: 0.5 });
  ctx.beginPath(); ctx.arc(x, y, 7.5 + Math.sin(t * 12) * 0.8, 0, Math.PI * 2);
  ctx.strokeStyle = 'rgba(20,0,6,0.85)'; ctx.lineWidth = 4.5; ctx.stroke();
  ctx.strokeStyle = DANGER; ctx.lineWidth = 2.2; ctx.stroke();
}

// Algo que sale de (x, y) hacia `a` y dobla hacia el más cercano que no tocó, paso a paso como en la partida. `at(q)` dice dónde están
// los enemigos a los `q` segundos. Devuelve cómo va a los `age` segundos, o nada si ya terminó, y suma a `marks` los golpes que dio.
function chaser(x, y, a, age, { speed, turn, life, r, pierce = 0 }, at, marks) {
  const o = { x, y, speed, vx: Math.cos(a) * speed, vy: Math.sin(a) * speed }, hit = new Set(), step = 1 / 60;
  for (let q = 0; q < age; q += step) {
    if (q >= life) return null;
    const foes = at(q), far = foes.map((p, i) => (hit.has(i) ? Infinity : Math.hypot(p[0] - o.x, p[1] - o.y))), i = far.indexOf(Math.min(...far));
    if (far[i] < 460) steer(o, Math.atan2(foes[i][1] - o.y, foes[i][0] - o.x), turn * step);
    o.x += o.vx * step; o.y += o.vy * step;
    if (far[i] > r + ENEMY_TYPES.limo.size) continue;
    marks.push([o.x, o.y, age - q, Math.atan2(o.vy, o.vx)]); hit.add(i);
    if (hit.size > pierce) return null;
  }
  return o;
}

// El aura que grita: cada tres segundos una onda empuja y aturde a los que están cerca. En el nivel 6 además salen almas del borde.
function wailing(ctx, pw, s, t, w, h, hero) {
  const { grito: scream, almas: souls } = pw.has, x = w / 2, y = h / 2, R = s.radius, { size } = ENEMY_TYPES.limo, e = lookSprite(pw), imp = powerSprite(`imp_${pw.def.element}`), marks = [], far = R * 1.05, dur = 0.45;
  const at = (now) => [[-0.52, -0.3], [0.5, -0.38], [0.42, 0.42], [-0.44, 0.46]].map(([a, b]) => { // el empujón, y después vuelven caminando
    const d = Math.hypot(a, b) * R, q = (now % scream.every) - (dur * (d - size - 20)) / (far - 20), k = 1 + (q > 0 ? ((scream.push / 8) * (1 - Math.exp(-8 * q)) * Math.max(0, Math.min(1, 1.6 - q))) / d : 0);
    return [x + a * R * k, y + b * R * k];
  });
  if (e) auraSprite(ctx, e, x, y, R, t * 0.6, t, pw.color);
  const q = (t % scream.every) / dur;
  if (q < 1) novaSprite(ctx, powerSprite(pieceOf(pw, scream)), x, y, far, (20 + (far - 20) * q) / far, t, pw.color);
  for (const p of at(t)) dummy(ctx, ...p, t);
  hero(x, y);
  if (!souls) return;
  for (let i = Math.max(0, Math.ceil((t - 2.6) / souls.every)); i * souls.every <= t; i++) {
    const a = [-2.7, -0.5, -1.9, 0.25, -1.2, 2.95][i % 6], from = i * souls.every;
    const o = chaser(x + Math.cos(a) * R * 0.95, y + Math.sin(a) * R * 0.95, a, t - from, { speed: 270, turn: 6, life: 2.2, r: 11, pierce: souls.pierce }, (q) => at(from + q), marks);
    if (o) put(ctx, powerSprite(pieceOf(pw, souls)), o.x, o.y, t, { angle: Math.atan2(o.vy, o.vx), glow: 0.4, alpha: Math.min(1, (2.2 - t + from) / 0.12) });
  }
  for (const [a, b, q, r] of marks) put(ctx, imp, a, b, q, { once: true, k: 0.9, angle: r });
}

// Tiros que atraviesan a todos. Desde el nivel 3 los que tocan huyen un momento, con el susto encima, y en el 6 el primero queda
// poseído: corre a pelear con los otros y después revienta. Ahí salen menos seguido que en la partida, para que se entienda.
function haunting(ctx, pw, s, t, w, h, hero) {
  const { espanto: fear, posee: own } = pw.has, { size, speed } = ENEMY_TYPES.limo, x = w / 2 - 175, y = Math.max(h / 2 + 42, 252), n = Math.round(s.count), e = lookSprite(pw), imp = powerSprite(`imp_${pw.def.element}`), step = 1 / 60;
  const loop = own ? 5.4 : fear ? 3 : s.cooldown, age = t % loop, marks = [], foes = [[114, -14], [168, 38], [206, -52], [252, 4], [300, 62]].map(([a, b]) => ({ x: x + a, y: y + b, to: [x + a, y + b], scare: -9 }));
  const shots = [...Array(n).keys()].map((i) => ({ x, y, a: n > 1 ? (i / (n - 1) - 0.5) * 0.35 : 0, free: new Set(foes) }));
  const move = (p, a, d) => { p.x += Math.cos(a) * d; p.y += Math.sin(a) * d; }, far = (p, o) => Math.hypot(o.x - p.x, o.y - p.y);
  let slave = null, caught = 0, bite = 0;
  for (let q = 0; q < age; q += step) {
    for (const b of shots) {
      move(b, b.a, s.speed * step);
      for (const p of b.free) if (far(b, p) < s.size + size) {
        b.free.delete(p); marks.push([b.x, b.y, age - q, b.a, 0.5 + s.size / 18]);
        if (own && !slave) { slave = p; caught = q; } else if (fear && q - p.scare > fear.time) p.scare = q;
      }
    }
    for (const p of foes) {
      if (p === slave && q - caught < own.time) { // persigue al más cercano y lo golpea seguido
        const foe = foes.filter((o) => o !== p).sort((a, b) => far(p, a) - far(p, b))[0], a = Math.atan2(foe.y - p.y, foe.x - p.x), d = far(p, foe);
        if (d > size * 2) move(p, a, 170 * step);
        if ((bite -= step) > 0 || d > size * 2 + 8) continue;
        bite = 0.35; foe.push = [a, q]; marks.push([foe.x - Math.cos(a) * 7, foe.y - Math.sin(a) * 7, age - q, a, 0.9]);
      } else if (p === slave) { // reventó: al rato llega otro caminando
        if (!p.end) { p.end = [p.x, p.y, age - q]; p.x = x + w; p.y = p.to[1]; }
        if (q - caught > own.time + 0.6) move(p, Math.PI, Math.min(p.x - p.to[0], 210 * step));
      } else if (q - p.scare < fear?.time) move(p, Math.atan2(p.y - y, p.x - x), speed * 1.3 * step);
      else move(p, Math.atan2(p.to[1] - p.y, p.to[0] - p.x), Math.min(Math.hypot(p.to[0] - p.x, p.to[1] - p.y), speed * 1.6 * step));
      if (p.push) move(p, p.push[0], 90 * Math.exp(-8 * (q - p.push[1])) * step);
    }
  }
  for (const p of foes) dummy(ctx, p.x, p.y, t);
  hero(x, y);
  const stuck = (spr, p, q, dur, o) => { if (q < dur) put(ctx, spr, p.x, p.y - (o.up || 0), q, { k: o.k, glow: 0.4, alpha: Math.min(1, q / 0.1, (dur - q) / 0.12 + 0.2) }); };
  for (const p of foes) if (p !== slave && fear) stuck(powerSprite(pieceOf(pw, fear)), p, age - p.scare, fear.time, { k: 1, up: size * 1.7 });
  if (slave) stuck(powerSprite(pieceOf(pw, own)), slave, age - caught, own.time, { k: size / 15 });
  for (const b of shots) put(ctx, e, b.x, b.y, t, { k: s.size / pw.def.base.size, angle: b.a, glow: 0.6 });
  for (const [a, b, q, r, k] of marks) put(ctx, imp, a, b, q, { once: true, k, angle: r });
  if (slave?.end) { const [a, b, q] = slave.end, boom = powerSprite(pieceOf(pw, own, '_golpe')); put(ctx, boom, a, b, q, { once: true, k: boom ? own.radius / boom.r : 1 }); }
}

// Tiros que atraviesan a los de la derecha. Desde el nivel 3 pegan la vuelta y en el 6 se quedan un rato girando alrededor tuyo,
// paso a paso como en la partida. El alcance es más corto, así se ve dónde doblan.
function returning(ctx, pw, s, t, w, h, hero) {
  const { vuelve: back, guardia: guard } = pw.has, x = w / 2 - 95, y = h / 2 + (guard ? 26 : 12), n = Math.round(s.count), e = lookSprite(pw), hit = powerSprite(`imp_${pw.def.element}`), step = 1 / 60, last = Math.floor(t / s.cooldown), blades = [], marks = [];
  const foes = [[128, -50], [146, 24], [204, -76], [212, -4], [192, 74], [268, -40], [262, 46], ...(guard ? [[34, -70], [28, 74]] : [])].map(([a, b]) => [x + a, y + b]);
  const fly = (a, age, slot) => {
    const b = { x, y, vx: Math.cos(a) * s.speed, vy: Math.sin(a) * s.speed };
    let leg = 0, life = 250 / s.speed, again = 0, free = new Set(foes); // ida, vuelta (1) y guardia (2)
    for (let q = 0; q < age; q += step) {
      const dx = x - b.x, dy = y - b.y, d = Math.hypot(dx, dy) || 1;
      if (leg === 1 && d < 30) { if (!guard) return; leg = 2; life = guard.time; }
      if (leg === 2) {
        const c = slot + (t - age + q) * 7.5, k = step * 14;
        if ((again -= step) <= 0) { again = guard.every; free = new Set(foes); }
        b.x += (x + Math.cos(c) * 58 - b.x) * k; b.y += (y + Math.sin(c) * 58 - b.y) * k; b.vx = -Math.sin(c); b.vy = Math.cos(c);
      } else if (leg) { b.vx += ((dx / d) * s.speed - b.vx) * step * 9; b.vy += ((dy / d) * s.speed - b.vy) * step * 9; }
      if (leg < 2) { b.x += b.vx * step; b.y += b.vy * step; }
      if ((life -= step) <= 0) { if (leg || !back) return; leg = 1; life = 2.5; free = new Set(foes); }
      for (const p of free) if (Math.hypot(p[0] - b.x, p[1] - b.y) < s.size + ENEMY_TYPES.limo.size) { free.delete(p); marks.push([b.x, b.y, age - q, Math.atan2(b.vy, b.vx)]); }
    }
    blades.push(b);
  };
  for (let i = Math.max(0, last - 1); i <= last; i++) for (let j = 0; j < n; j++) fly([-0.2, 0.16, 0][i % 3] + ((j / (n - 1 || 1) - 0.5) * s.spread * Math.PI) / 180, t - i * s.cooldown, ((j + 1) * Math.PI * 2) / n);
  for (const p of foes) dummy(ctx, ...p, t);
  hero(x, y);
  for (const b of blades) put(ctx, e, b.x, b.y, t, { k: s.size / pw.def.base.size, angle: Math.atan2(b.vy, b.vx), glow: 0.6 });
  for (const [a, b, q, r] of marks) put(ctx, hit, a, b, q, { once: true, k: 0.5 + s.size / 18, angle: r });
}

// Tiros hacia atrás: los que te corren están a la izquierda. Desde el nivel 3 doblan hacia el más cercano, así que esperan
// más abiertos; en el 6 tu doble tira para el lado del que te corta el paso. Cada tiro se mueve paso a paso, como en la partida.
function backwards(ctx, pw, s, t, w, h, hero) {
  const { acechan: seek, doble: twin } = pw.has, x = w / 2 + 40, y = h / 2 + 20, n = Math.round(s.count), e = lookSprite(pw), hit = powerSprite(`imp_${pw.def.element}`), reach = s.size + ENEMY_TYPES.limo.size;
  const foes = (seek ? [[-130, -112], [-222, 4], [-136, 112]] : [[-202, -74], [-215, 0], [-202, 74]]).map(([a, b]) => [x + a, y + b]), last = Math.floor(t / s.cooldown), shots = [], marks = [];
  if (twin) foes.push([x + 168, y - 14]);
  const shoot = (px, py, a, age, seek) => {
    const b = { x: px, y: py, vx: Math.cos(a) * s.speed, vy: Math.sin(a) * s.speed, speed: s.speed }, free = new Set(foes), end = (s.range / s.speed) * (seek ? seek.longer : 1);
    const dist = (p) => Math.hypot(p[0] - b.x, p[1] - b.y);
    for (let q = 0; q < age; q += 1 / 60) {
      const dt = Math.min(1 / 60, age - q), near = [...free].sort((p, o) => dist(p) - dist(o))[0];
      if (q > end) return;
      if (seek && q > seek.wait && near && dist(near) < seek.range) steer(b, Math.atan2(near[1] - b.y, near[0] - b.x), seek.turn * dt);
      b.x += b.vx * dt; b.y += b.vy * dt;
      if (!near || dist(near) > reach) continue;
      marks.push([b.x, b.y, age - q, Math.atan2(b.vy, b.vx)]); free.delete(near);
      if (foes.length - free.size > s.pierce) return;
    }
    shots.push(b);
  };
  for (const p of foes) dummy(ctx, ...p, t);
  hero(x, y);
  for (let i = Math.max(0, last - 1); i <= last; i++) {
    const age = t - i * s.cooldown;
    for (let j = 0; j < n; j++) shoot(x, y, Math.PI + (n > 1 ? j / (n - 1) - 0.5 : 0) * ((s.spread * Math.PI) / 180), age, seek);
    if (!twin) continue;
    const a = Math.atan2(-14, 168), b = a + (i % 2 ? 1.3 : -1.3), tx = x + Math.cos(b) * 44, ty = y + Math.sin(b) * 44;
    put(ctx, powerSprite(pieceOf(pw, twin)), tx, ty, age, { once: true });
    for (let j = 0; j < n; j++) shoot(tx, ty, a + (n > 1 ? j / (n - 1) - 0.5 : 0) * 0.7, age - 0.14, null);
  }
  for (const b of shots) put(ctx, e, b.x, b.y, t, { k: s.size / pw.def.base.size, angle: Math.atan2(b.vy, b.vx), glow: 0.6 });
  for (const [a, b, q, r] of marks) put(ctx, hit, a, b, q, { once: true, k: 0.5 + s.size / 18, angle: r });
}

// Tiros que salen para cualquier lado y doblan hacia el enemigo más cercano que no tocaron, paso a paso como en la partida.
// Desde el nivel 3 llevan dos cosas girando alrededor; en el 6, al terminar se parten en tres que también persiguen, y salen
// menos seguido para que se entienda.
function seekers(ctx, pw, s, t, w, h, hero) {
  const { satelites: moons, divide: split } = pw.has, x = w / 2, y = h / 2 + 8, n = Math.round(s.count), every = split ? 2.1 : s.cooldown, last = Math.floor(t / every), k = s.size / pw.def.base.size, step = 1 / 60;
  const wide = split ? 1.35 : 1, foes = [[90, 24], [15, 80], [-82, 38], [-115, -31], [-12, -62], [100, -49]].map(([a, b]) => [x + a * wide, y + b * wide]), marks = [], orbs = [], bits = [], hit = powerSprite(`imp_${pw.def.element}`);
  const nearest = (b, free, far) => { let best = null, d = far; for (const p of free) { const q = Math.hypot(p[0] - b.x, p[1] - b.y); if (q < d) { d = q; best = p; } } return [best, d]; };
  // Vuela hasta `age` o hasta que termina; `turn` lo hace doblar. Devuelve cuándo terminó, o nada si sigue volando.
  const fly = (b, free, age, life, size, pierce, turn) => {
    for (let q = 0; q < age; q += step) {
      if (q >= life) return q;
      const [p, d] = nearest(b, free, 420);
      if (p) turn(b, p, d);
      b.x += b.vx * step; b.y += b.vy * step;
      if (!p || Math.hypot(p[0] - b.x, p[1] - b.y) > size + ENEMY_TYPES.limo.size) continue;
      marks.push([b.x, b.y, age - q, Math.atan2(b.vy, b.vx)]); free.delete(p);
      if (pierce-- <= 0) return q;
    }
    return null;
  };
  const chase = (b, p, d) => { b.vx += ((p[0] - b.x) / d) * s.speed * 3 * step; b.vy += ((p[1] - b.y) / d) * s.speed * 3 * step; const l = s.speed / (Math.hypot(b.vx, b.vy) || 1); b.vx *= l; b.vy *= l; };
  const life = s.range / s.speed;
  for (let i = Math.max(0, last - Math.ceil((life + 1.4) / every)) * n; i < (last + 1) * n; i++) {
    const age = t - Math.floor(i / n) * every, a = i * 2.4 + 0.9, b = { x, y, vx: Math.cos(a) * s.speed, vy: Math.sin(a) * s.speed }, free = new Set(foes), end = fly(b, free, age, life, s.size, s.pierce, chase);
    if (end === null) { orbs.push([b, age, i]); continue; }
    if (split) for (let j = 0; j < split.n; j++) {
      const c = i * 1.7 + (j * Math.PI * 2) / split.n, o = { x: b.x, y: b.y, speed: 310, vx: Math.cos(c) * 310, vy: Math.sin(c) * 310 };
      if (fly(o, new Set(free), age - end, 1, 8, 0, (o, p) => steer(o, Math.atan2(p[1] - o.y, p[0] - o.x), 9 * step)) === null) bits.push([o, age - end]);
    }
  }
  for (const p of foes) dummy(ctx, ...p, t);
  const e = lookSprite(pw), moon = moons && powerSprite(pieceOf(pw, moons)), bit = split && powerSprite(pieceOf(pw, split));
  for (const [b, age, i] of orbs) {
    put(ctx, e, b.x, b.y, t, { k, angle: e && e.derecho ? 0 : Math.atan2(b.vy, b.vx), glow: 0.6 });
    for (let j = 0; moon && j < moons.n; j++) { const a = i + age * 9 + (j * Math.PI * 2) / moons.n; put(ctx, moon, b.x + Math.cos(a) * moons.reach * k, b.y + Math.sin(a) * moons.reach * k, t + j * 0.7, { k, glow: 0.4 }); }
  }
  for (const [o, age] of bits) put(ctx, bit, o.x, o.y, t, { angle: Math.atan2(o.vy, o.vx), glow: 0.4, alpha: Math.min(1, (1 - age) / 0.12, age / 0.05 + 0.3) });
  hero(x, y);
  for (const [a, b, q, r] of marks) put(ctx, hit, a, b, q, { once: true, k: 0.5 + s.size / 18, angle: r });
}

// Tiros que salen para cualquier lado. El que encierra (nivel 6) lo muestra con tres enemigos que están en el camino.
function scattered(ctx, pw, s, t, w, h, hero) {
  const [boom, cage] = pw.traits, x = w / 2, y = h / 2 + 8, n = Math.round(s.count), last = Math.floor(t / s.cooldown), e = lookSprite(pw);
  const spot = (i) => { const a = i * 2.4 + 0.3, d = 0.72 + 0.28 * ((i * 5) % 12) / 11; return [x + Math.cos(a) * 168 * d, y + Math.sin(a) * 128 * d]; };
  const caught = {}, busy = [3, 6, 10], shots = [];
  for (let i = Math.max(0, last - 4) * n; i < (last + 1) * n; i++) {
    const at = i % 12, [tx, ty] = spot(at), age = t - Math.floor(i / n) * s.cooldown, far = Math.hypot(tx - x, ty - y), d = Math.min(1, (age * s.speed) / far);
    shots.push({ x: x + (tx - x) * d, y: y + (ty - y) * d, a: Math.atan2(ty - y, tx - x), t: age - far / s.speed });
    if (age * s.speed > far) caught[at] = age - far / s.speed;
  }
  if (cage) for (const i of busy) {
    const [ex, ey] = spot(i), q = caught[i] ?? 9, held = q < cage.dur, z = held ? Math.min(24, q * 80) + Math.sin(q * 4) * 3 : 0, end = powerSprite(pieceOf(pw, cage, '_golpe'));
    dummy(ctx, ex, ey, t, z, held ? Math.sin(q * 3) * 0.25 : 0);
    if (held) put(ctx, powerSprite(pieceOf(pw, cage)), ex, ey - z, q, { k: ENEMY_TYPES.limo.size / 14, glow: 0.4 });
    else if (end) put(ctx, end, ex, ey - 10, q - cage.dur, { once: true, k: (ENEMY_TYPES.limo.size * 1.5) / end.r });
  }
  hero(x, y);
  const hit = powerSprite(boom ? pieceOf(pw, boom) : `imp_${pw.def.element}`);
  for (const q of shots) {
    if (q.t < 0) put(ctx, e, q.x, q.y, t, { k: s.size / pw.def.base.size, angle: e && e.derecho ? 0 : q.a, glow: 0.6 });
    else if (hit) put(ctx, hit, q.x, q.y, q.t, { once: true, k: boom ? boom.radius / hit.r : 0.5 + s.size / 18, angle: boom ? null : q.a });
  }
}

export class SkinShop {
  constructor(game) {
    this.game = game;
    this.$ = (id) => document.getElementById(id);
    this.t = 0;
    this.level = 1;
    this.pick(Object.keys(SKINS)[0]);
    const levels = this.$('skin-levels');
    levels.innerHTML = LEVELS.map((n) => `<button class="chip" data-n="${n}">Nivel ${n}</button>`).join('');
    for (const b of levels.children) b.onclick = () => { this.level = Number(b.dataset.n); game.audio.play('select'); this.render(); };
  }

  // Elige un poder; queda a la vista el aspecto que lleva puesto.
  pick(power) { this.power = power; this.skin = skinOn(this.game.save.data, power); }

  open() {
    this.pick(this.power);
    for (const s of SKINS[this.power]) ASSETS.need(skinSheets(this.power, s));
    this.render();
  }

  render() {
    const { game, power, skin } = this, d = game.save.data, on = skinOn(d, power);
    const num = (n) => n.toLocaleString(locale());
    this.$('skins-gold').innerHTML = `${icon('🪙')} <b>${num(d.gold)}</b> oro disponible`;
    for (const b of this.$('skin-levels').children) b.classList.toggle('active', Number(b.dataset.n) === this.level);

    const all = Object.keys(SKINS), el = POWERS[power].element, of = (x) => all.filter((id) => POWERS[id].element === x);
    const els = this.$('skin-elements'), powers = this.$('skin-powers');
    els.innerHTML = [...new Set(all.map((id) => POWERS[id].element))].map((x) => `<button class="chip ${x === el ? 'active' : ''}" data-id="${of(x)[0]}" title="${ELEMENTS[x].name}" aria-label="${ELEMENTS[x].name}">${icon(ELEMENTS[x].icon)}${x === el ? ` ${ELEMENTS[x].name}` : ''}</button>`).join('');
    powers.innerHTML = of(el).map((id) => `<button class="chip ${id === power ? 'active' : ''}" data-id="${id}">${POWERS[id].name}</button>`).join('');
    for (const b of [...els.children, ...powers.children]) b.onclick = () => { game.audio.play('select'); this.pick(b.dataset.id); this.open(); };

    const own = ownsSkin(d, power, skin), short = own ? 0 : Math.max(0, skin.cost - d.gold);
    this.$('skin-info').innerHTML = `<div><div class="up-name">${skin.name}</div><div class="up-desc">${skin.desc}</div></div>
      <button class="btn ${skin === on || short ? '' : 'primary'}" ${skin === on || short ? 'disabled' : ''}>${skin === on ? 'En uso' : own ? 'Usar' : short ? `Te faltan ${icon('🪙')} ${num(short)}` : `Comprar por ${icon('🪙')} ${num(skin.cost)}`}</button>`;
    this.$('skin-info').querySelector('button').onclick = () => { if (own) game.useSkin(power, skin.id); else game.buySkin(power, skin.id); this.render(); };

    const list = this.$('skin-list');
    list.classList.toggle('many', SKINS[power].length > 4);
    list.innerHTML = SKINS[power].map((s) => {
      const has = ownsSkin(d, power, s);
      return `<button class="skin-card ${s === skin ? 'active' : ''} ${s === on ? 'on' : ''}" data-id="${s.id}"><canvas></canvas><b>${s.name}</b><span>${s === on ? 'En uso' : has ? (s.cost ? 'Comprado' : 'Gratis') : `${icon('🪙')} ${num(s.cost)}`}</span></button>`;
    }).join('');
    for (const b of list.children) b.onclick = () => { game.audio.play('select'); this.skin = SKINS[power].find((s) => s.id === b.dataset.id); this.render(); };
    for (const b of this.$('skins').querySelectorAll('.skin-picks .active, .skin-card.active')) b.scrollIntoView({ block: 'nearest', inline: 'nearest' }); // en el celular las filas se desplazan
    this.thumbs = -1;
    this.tick(0);
  }

  tick(dt) {
    this.t += dt;
    this.drawView();
    const n = Math.floor(this.t * 16); // las láminas cambian a este ritmo o más despacio: no hace falta repetir las miniaturas más seguido
    if (n === this.thumbs) return;
    this.thumbs = n;
    const pws = SKINS[this.power].map((s) => sample(this.power, s, 1)), suf = face(pws[0]), list = pws.map((pw) => lookSprite(pw, suf));
    const own = suf === '_golpe' ? HIT : list.every((e) => !e || e.forma === 'aro') ? null : SCENES[POWERS[this.power].kind].thumb; // si todos son un anillo entero, entran completos
    const sizes = list.filter(Boolean).map((e) => (own ? own.size(e) : [e.fw, e.fh])); // todas a la misma escala: entra la más grande
    THUMB.w = 8 + Math.max(52, ...sizes.map((z) => z[0])); THUMB.h = 8 + Math.max(32, ...sizes.map((z) => z[1]));
    [...this.$('skin-list').children].forEach((b, i) => paint(b.firstChild, THUMB, (ctx, w, h) => {
      const e = list[i];
      if (!e) return;
      if (own) { own.draw(ctx, e, w, h, this.t, pws[i]); return; }
      const x = (w - e.fw) / 2 + e.ax, y = (h - e.fh) / 2 + e.ay;
      if (e.forma === 'aro') wholeRing(ctx, e, x, y, e.r, this.t); else put(ctx, e, x, y, this.t, { glow: 0.5 });
    }));
  }

  drawView() {
    const { power, level } = this, def = POWERS[power], show = SCENES[def.kind], cls = CLASSES[this.game.save.data.lastClass] || CLASSES.fuego;
    const pw = sample(power, this.skin, level), stats = computeStats(def, level);
    [STAGE.w, STAGE.h] = show.view(pw, stats);
    paint(this.$('skin-view'), STAGE, (ctx, w, h) => {
      ctx.drawImage(this.ground(w, h), 0, 0, w, h);
      show.draw(ctx, pw, stats, this.t, w, h, (x, y) => {
        const spr = ASSETS.get('player', cls.id);
        ctx.fillStyle = 'rgba(0,0,0,0.35)';
        ctx.beginPath(); ctx.ellipse(x, y + 21, 13, 4.5, 0, 0, Math.PI * 2); ctx.fill();
        if (spr) putHero(ctx, spr, x, y, 1, 'reposo', this.t); else drawSilhouette(ctx, cls.look, x, y, 1, this.t, false);
      });
    });
  }

  // Suelo de la Pradera, quieto y oscurecido. Se rehace si cambia el tamaño o cuando llegan los dibujos.
  ground(w, h) {
    const key = [w, h, ASSETS.loaded].join();
    if (this.groundKey === key) return this.groundCv;
    const cv = makeCanvas(w, h), ctx = cv.getContext('2d'), cam = { x: CLEAR.x - Math.round(w / 2), y: CLEAR.y - Math.round(h * MID), w, h };
    ctx.translate(-cam.x, -cam.y);
    new GameMap(MAPS[0]).draw(ctx, cam, 0);
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    const g = ctx.createRadialGradient(w / 2, h / 2, 60, w / 2, h / 2, Math.max(w, h) * 0.7);
    g.addColorStop(0, 'rgba(6,8,22,0.3)'); g.addColorStop(1, 'rgba(6,8,22,0.72)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, w, h);
    this.groundKey = key;
    return this.groundCv = cv;
  }
}

// Dibuja una escena en `cv`, ocupando todo el elemento. `min` es lo que tiene que entrar sí o sí. Se pinta agrandada
// un número entero de veces y después se achica: así los píxeles quedan parejos en cualquier pantalla.
function paint(cv, min, draw) {
  const d = Math.min(2, window.devicePixelRatio || 1), cw = Math.round(cv.clientWidth * d), ch = Math.round(cv.clientHeight * d);
  if (!cw || !ch) return;
  if (cv.width !== cw || cv.height !== ch) { cv.width = cw; cv.height = ch; }
  let s = Math.min(cw / min.w, ch / min.h);
  if (s > 1 && s < 1.25) s = 1; // casi a tamaño real: mejor exacto
  const q = Math.max(1, Math.ceil(s)), w = Math.ceil(cw / s), h = Math.ceil(ch / s), work = min.work || (min.work = makeCanvas(1, 1)), ctx = work.getContext('2d');
  if (work.width !== w * q || work.height !== h * q) { work.width = w * q; work.height = h * q; }
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalCompositeOperation = 'source-over';
  ctx.clearRect(0, 0, w * q, h * q);
  ctx.setTransform(q, 0, 0, q, 0, 0);
  ctx.imageSmoothingEnabled = false;
  ASSETS.beginGlow(true);
  draw(ctx, w, h);
  ctx.globalCompositeOperation = 'lighter';
  ASSETS.flushGlow(ctx);
  const out = cv.getContext('2d');
  out.imageSmoothingEnabled = q !== s; out.imageSmoothingQuality = 'high';
  out.clearRect(0, 0, cw, ch);
  out.drawImage(work, 0, 0, w * s, h * s);
}
