// Pantalla de aspectos: cada dibujo se ve animado como en la partida, antes de comprarlo con el oro juntado.
import { SKINS, skinOn, skinSheets, ownsSkin } from './data/skins.js';
import { POWERS } from './data/powers.js';
import { ELEMENTS } from './data/elements.js';
import { CLASSES } from './data/classes.js';
import { MAPS } from './data/maps.js';
import { ASSETS } from './assets.js';
import { powerSprite, wholeRing } from './fxsprites.js';
import { computeStats, traitsAt } from './powers.js';
import { GameMap } from './map.js';
import { putHero } from './render.js';
import { drawSilhouette } from './character.js';
import { makeCanvas } from './gfx.js';
import { icon } from './icons.js';
import { locale } from './i18n.js';

const LEVELS = [1, 3, 6];          // donde cambia el dibujo
const VIEW = { w: 400, h: 440 };   // pedazo de mundo que siempre entra en la vista: el anillo más grande, completo
const THUMB = { w: 300, h: 300 };
const MID = 0.568;                 // las llamas suben, así que el centro va un poco más abajo del medio

const CLEAR = { x: 245, y: 195 };  // lugar despejado de la Pradera

// Cómo se muestra cada tipo de poder alrededor de (x, y).
const DRAW = {
  aura: (ctx, e, x, y, s, t) => wholeRing(ctx, e, x, y, s.radius, t),
};

const sheet = (power, skin, level) => skinSheets(power, skin) + ['', '_2', '_3'][traitsAt(POWERS[power], level).length];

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
    const n = Math.floor(this.t * 12.5); // las láminas cambian a este ritmo: no hace falta repetir las miniaturas más seguido
    if (n === this.thumbs) return;
    this.thumbs = n;
    for (const b of this.$('skin-list').children) {
      const e = powerSprite(sheet(this.power, SKINS[this.power].find((s) => s.id === b.dataset.id), 1));
      paint(b.firstChild, THUMB, (ctx, w, h) => { if (e) this.drawPower(ctx, e, 1, w, h); });
    }
  }

  drawPower(ctx, e, level, w, h) {
    const def = POWERS[this.power];
    DRAW[def.kind](ctx, e, w / 2, h * MID, computeStats(def, level), this.t);
  }

  drawView() {
    const e = powerSprite(sheet(this.power, this.skin, this.level)), cls = CLASSES[this.game.save.data.lastClass] || CLASSES.fuego;
    paint(this.$('skin-view'), VIEW, (ctx, w, h) => {
      ctx.drawImage(this.ground(w, h), 0, 0, w, h);
      if (e) this.drawPower(ctx, e, this.level, w, h);
      const x = w / 2, y = h * MID, spr = ASSETS.get('player', cls.id);
      ctx.fillStyle = 'rgba(0,0,0,0.35)';
      ctx.beginPath(); ctx.ellipse(x, y + 21, 13, 4.5, 0, 0, Math.PI * 2); ctx.fill();
      if (spr) putHero(ctx, spr, x, y, 1, 'reposo', this.t); else drawSilhouette(ctx, cls.look, x, y, 1, this.t, false);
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
