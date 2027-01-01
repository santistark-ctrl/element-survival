// Pantalla de aspectos: cada dibujo se ve animado como en la partida, antes de comprarlo con el oro juntado.
import { SKINS, skinOn, skinSheets, ownsSkin } from './data/skins.js';
import { POWERS } from './data/powers.js';
import { ELEMENTS } from './data/elements.js';
import { CLASSES } from './data/classes.js';
import { MAPS } from './data/maps.js';
import { ENEMY_TYPES } from './data/enemies.js';
import { ASSETS } from './assets.js';
import { powerSprite, lookSprite, putAimed, wholeRing, ringSprites, novaSprite, slashSprite } from './fxsprites.js';
import { computeStats, traitsAt, fallMark, fallSprite, SLASH } from './powers.js';
import { pieceOf } from './pieces.js';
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
  return { def, traits, art: skinSheets(power, skin), look: 1 + traits.length, sprites: {} };
}

// El dibujo que representa a un aspecto en su miniatura.
const face = (pw) => lookSprite(pw, '_cae') || lookSprite(pw);

// Pone una lámina en (x, y). `angle`: hacia dónde apunta; `rot`: cuánto gira. Con `once` corre una sola vez, desde t = 0, y después no se ve.
function put(ctx, e, x, y, t, { k = 1, angle = null, rot = 0, glow = 0.35, alpha = 1, once = false } = {}) {
  if (!e || t < 0 || (once && t * e.fps >= e.frames)) return;
  const f = once ? Math.floor(t * e.fps) : ASSETS.frame(e, t);
  ctx.save();
  ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha = once ? Math.min(1, (1 - (t * e.fps) / e.frames) * 5) : alpha;
  if (angle === null) ASSETS.put(ctx, e, f, { k, glow }); else putAimed(ctx, e, f, angle, { k, glow });
  ctx.restore();
}

// Lo que una característica deja un rato en el piso: aparece creciendo y al final se apaga.
function stain(ctx, pw, tr, x, y, r, t) {
  const e = powerSprite(pieceOf(pw, tr));
  if (e && t < tr.dur) put(ctx, e, x, y, t, { k: (r / e.r) * (0.5 + 0.5 * Math.min(1, t / 0.2)), glow: 0.1, alpha: 0.95 * Math.min(1, (tr.dur - t) / 0.4) });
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
  aura: { view: () => [400, 440], draw(ctx, pw, s, t, w, h, hero) {
    const e = lookSprite(pw);
    if (e) wholeRing(ctx, e, w / 2, h * MID, s.radius, t);
    hero(w / 2, h * MID);
  } },

  // Un tiro atrás de otro hacia la derecha, a tres lugares. Donde pega se ve lo que suma cada nivel.
  projectile: { view: () => [400, 330], draw(ctx, pw, s, t, w, h, hero) {
    if (pw.def.aim === 'random') { scattered(ctx, pw, s, t, w, h, hero); return; }
    const [boom, fire] = pw.traits, x = w / 2 - 135, y = h / 2 + 35, far = 250, last = Math.floor(t / s.cooldown), shots = [];
    for (let i = Math.max(0, last - 5); i <= last; i++) {
      const a = [-0.55, -0.1, 0.28][i % 3], age = t - i * s.cooldown, d = Math.min(far, age * s.speed);
      shots.push({ a, t: age - far / s.speed, x: x + Math.cos(a) * d, y: y + Math.sin(a) * d });
    }
    if (fire) for (const q of shots) if (q.t > 0) stain(ctx, pw, fire, q.x, q.y, fire.radius, q.t);
    hero(x, y);
    const hit = powerSprite(boom ? pieceOf(pw, boom) : `imp_${pw.def.element}`);
    for (const q of shots) {
      if (q.t < 0) put(ctx, lookSprite(pw), q.x, q.y, t, { k: s.size / pw.def.base.size, angle: q.a, glow: 0.6 });
      else if (hit) put(ctx, hit, q.x, q.y, q.t, { once: true, k: boom ? boom.radius / hit.r : 0.5 + s.size / 18, angle: boom ? null : q.a });
    }
  } },

  // Cae siempre en el mismo lugar, al lado del héroe.
  strike: { view: () => [460, 400], draw(ctx, pw, s, t, w, h, hero) {
    const [crater, bits] = pw.traits, x = w / 2 + 45, y = h / 2 + 20, r = s.radius, base = pw.def.base.radius;
    const age = t % (s.delay + (crater ? crater.dur : 1.4)), left = age - s.delay, fall = lookSprite(pw, '_cae'), hit = lookSprite(pw, '_golpe');
    if (left < 0) { ctx.save(); ctx.translate(x, y); fallMark(ctx, r, age / s.delay, ELEMENTS[pw.def.element].color, t); ctx.restore(); }
    else if (crater) stain(ctx, pw, crater, x, y, r * crater.size, left);
    hero(w / 2 - 150, h / 2 + 105);
    if (left < 0) { if (fall) fallSprite(ctx, fall, x, y, age / s.delay, r / (fall.r || base), t); return; }
    if (hit) put(ctx, hit, x, y, left, { once: true, k: r / (hit.r || base) });
    if (bits) for (const a of [-0.6, 0.68, 2.3, 3.9]) { // los pedazos saltan en arco y estallan al caer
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
  nova: { view: (pw, s) => [2 * s.radius + 110, 2 * s.radius + (pw.traits[1] ? 170 : 110)], draw(ctx, pw, s, t, w, h, hero) {
    const [back, burst] = pw.traits, r = s.radius, x = w / 2 + Math.min(70, w / 2 - r - 55), y = h / 2 + (burst ? 30 : 0), color = ELEMENTS[pw.def.element].color, age = t % 2.4, left = age - s.duration;
    if (left < 0) novaSprite(ctx, lookSprite(pw), x, y, r, age / s.duration, t, color);
    else if (back && left < 0.7) novaSprite(ctx, powerSprite(pieceOf(pw, back)), x, y, r, 1 - left / 0.7, t, color);
    hero(x, y);
    const e = burst && powerSprite(pieceOf(pw, burst)), at = [...Array(e ? burst.n : 0).keys()].map((i) => [((i + 0.5) * Math.PI * 2) / burst.n, (i * 0.11) % 0.25]);
    for (const [a, wait] of at.sort((p, q) => Math.sin(p[0]) - Math.sin(q[0]))) put(ctx, e, x + Math.cos(a) * r, y + Math.sin(a) * r, left - wait, { once: true, k: burst.radius / e.r });
  }, thumb: { size: () => [170, 92], draw(ctx, e, w, h, t) { ringSprites(ctx, e, w / 2, h / 2 + 122, 110, { t, rot: -Math.PI / 2, n: Math.round((Math.PI * 220) / e.paso) }); } } },
};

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
    this.thumbs = -1;
    this.tick(0);
  }

  tick(dt) {
    this.t += dt;
    this.drawView();
    const n = Math.floor(this.t * 16); // las láminas cambian a este ritmo o más despacio: no hace falta repetir las miniaturas más seguido
    if (n === this.thumbs) return;
    this.thumbs = n;
    const list = SKINS[this.power].map((s) => face(sample(this.power, s, 1))), own = SCENES[POWERS[this.power].kind].thumb;
    const sizes = list.filter(Boolean).map((e) => (own ? own.size(e) : [e.fw, e.fh])); // todas a la misma escala: entra la más grande
    THUMB.w = 8 + Math.max(52, ...sizes.map((z) => z[0])); THUMB.h = 8 + Math.max(32, ...sizes.map((z) => z[1]));
    [...this.$('skin-list').children].forEach((b, i) => paint(b.firstChild, THUMB, (ctx, w, h) => {
      const e = list[i];
      if (!e) return;
      if (own) { own.draw(ctx, e, w, h, this.t); return; }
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
