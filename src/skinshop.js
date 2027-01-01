// Pantalla de aspectos: cada dibujo se ve animado como en la partida, antes de comprarlo con el oro juntado.
import { SKINS, skinOn, skinSheets, ownsSkin } from './data/skins.js';
import { POWERS } from './data/powers.js';
import { ELEMENTS } from './data/elements.js';
import { CLASSES } from './data/classes.js';
import { MAPS } from './data/maps.js';
import { ASSETS } from './assets.js';
import { powerSprite, lookSprite, putAimed, wholeRing } from './fxsprites.js';
import { computeStats, traitsAt, fallMark, fallSprite } from './powers.js';
import { pieceOf } from './pieces.js';
import { GameMap } from './map.js';
import { putHero } from './render.js';
import { drawSilhouette } from './character.js';
import { makeCanvas } from './gfx.js';
import { icon } from './icons.js';
import { locale } from './i18n.js';

const LEVELS = [1, 3, 6]; // donde cambia el dibujo
const THUMB = { w: 0, h: 0 }; // pedazo de mundo de las miniaturas: se ajusta al aspecto más grande del poder
const MID = 0.568; // las llamas suben, así que el centro de la vista va un poco más abajo del medio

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

// Cómo se muestra cada tipo de poder según el reloj `t`. `view` es el pedazo de mundo que siempre entra;
// `hero(x, y)` dibuja al héroe. Los tiempos y los tamaños son los del juego.
const SCENES = {
  aura: { view: { w: 400, h: 440 }, draw(ctx, pw, s, t, w, h, hero) {
    const e = lookSprite(pw);
    if (e) wholeRing(ctx, e, w / 2, h * MID, s.radius, t);
    hero(w / 2, h * MID);
  } },

  // Un tiro atrás de otro hacia la derecha, a tres lugares. Donde pega se ve lo que suma cada nivel.
  projectile: { view: { w: 400, h: 330 }, draw(ctx, pw, s, t, w, h, hero) {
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
  strike: { view: { w: 460, h: 400 }, draw(ctx, pw, s, t, w, h, hero) {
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
};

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

    const powers = this.$('skin-powers');
    powers.innerHTML = Object.keys(SKINS).map((id) => `<button class="chip ${id === power ? 'active' : ''}" data-id="${id}">${icon(ELEMENTS[POWERS[id].element].icon)} ${POWERS[id].name}</button>`).join('');
    for (const b of powers.children) b.onclick = () => { game.audio.play('select'); this.pick(b.dataset.id); this.open(); };

    const own = ownsSkin(d, power, skin), short = own ? 0 : Math.max(0, skin.cost - d.gold);
    this.$('skin-info').innerHTML = `<div><div class="up-name">${skin.name}</div><div class="up-desc">${skin.desc}</div></div>
      <button class="btn ${skin === on || short ? '' : 'primary'}" ${skin === on || short ? 'disabled' : ''}>${skin === on ? 'En uso' : own ? 'Usar' : short ? `Te faltan ${icon('🪙')} ${num(short)}` : `Comprar por ${icon('🪙')} ${num(skin.cost)}`}</button>`;
    this.$('skin-info').querySelector('button').onclick = () => { if (own) game.useSkin(power, skin.id); else game.buySkin(power, skin.id); this.render(); };

    const list = this.$('skin-list');
    list.style.setProperty('--cols', SKINS[power].length > 4 ? 3 : 2);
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
    const list = SKINS[this.power].map((s) => face(sample(this.power, s, 1)));
    THUMB.w = Math.max(60, ...list.map((e) => (e ? e.fw + 8 : 0))); THUMB.h = Math.max(40, ...list.map((e) => (e ? e.fh + 8 : 0)));
    [...this.$('skin-list').children].forEach((b, i) => paint(b.firstChild, THUMB, (ctx, w, h) => {
      const e = list[i];
      if (!e) return;
      const x = (w - e.fw) / 2 + e.ax, y = (h - e.fh) / 2 + e.ay;
      if (e.forma === 'aro') wholeRing(ctx, e, x, y, e.r, this.t); else put(ctx, e, x, y, this.t, { glow: 0.5 });
    }));
  }

  drawView() {
    const { power, level } = this, def = POWERS[power], show = SCENES[def.kind], cls = CLASSES[this.game.save.data.lastClass] || CLASSES.fuego;
    paint(this.$('skin-view'), show.view, (ctx, w, h) => {
      ctx.drawImage(this.ground(w, h), 0, 0, w, h);
      show.draw(ctx, sample(power, this.skin, level), computeStats(def, level), this.t, w, h, (x, y) => {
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
