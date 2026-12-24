// Apertura del cofre: tiembla, va subiendo de rareza hasta la que le toca, se abre y saltan las cartas.
import { RARITY_LIST, rarityTier } from './data/rarities.js';
import { ASSETS } from './assets.js';

const STEP = 0.2, WAIT = 0.35, OPEN = 0.55; // segundos por rareza, antes de abrir y de la apertura
const HINGE = 0.44;                         // a qué altura del dibujo termina la tapa

export class ChestOpening {
  constructor(game, canvas, rarity, onStep, onOpen) {
    Object.assign(this, { game, canvas, onStep, onOpen, tier: rarityTier(rarity), t: 0, shown: -1, opened: false, openT: 0, parts: [], done: false });
    canvas.width = 480; canvas.height = 340;
    this.step(0);
  }
  step(i) {
    this.shown = i; this.pop = 1;
    this.onStep(RARITY_LIST[i], i === this.tier);
    this.game.audio.play(`chestStep${i}`);
    this.burst(6 + i * 3, 120 + i * 30);
  }
  burst(n, speed) {
    const c = RARITY_LIST[this.shown].color;
    for (let i = 0; i < n; i++) {
      const a = Math.random() * Math.PI * 2, v = speed * (0.4 + Math.random() * 0.8);
      this.parts.push({ x: 0, y: 0, vx: Math.cos(a) * v, vy: Math.sin(a) * v - 60, t: 0, life: 0.5 + Math.random() * 0.6, s: 3 + Math.random() * 4, c: Math.random() < 0.3 ? '#ffe9b8' : c });
    }
  }
  open() {
    if (this.opened) return;
    if (this.shown !== this.tier) this.step(this.tier);
    this.opened = true;
    this.burst(30 + this.tier * 14, 260 + this.tier * 30);
    this.game.audio.play(`chestOpen${this.tier}`);
    this.onOpen();
  }
  update(dt) {
    this.t += dt; this.pop = Math.max(0, this.pop - dt * 5);
    if (!this.opened) {
      const i = Math.min(this.tier, Math.floor(this.t / STEP));
      if (i > this.shown) this.step(i);
      if (this.t >= this.tier * STEP + WAIT) this.open();
    } else this.openT += dt;
    for (const p of this.parts) { p.t += dt; p.x += p.vx * dt; p.y += p.vy * dt; p.vy += 380 * dt; }
    this.parts = this.parts.filter((p) => p.t < p.life);
    this.draw();
  }
  draw() {
    const { canvas } = this, ctx = canvas.getContext('2d'), r = RARITY_LIST[this.shown], o = Math.min(1, this.openT / OPEN), ease = 1 - Math.pow(1 - o, 3);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.save(); ctx.translate(canvas.width / 2, canvas.height * 0.66);
    // rayos de luz: más y más largos cuanto mejor es el cofre
    const rays = 6 + this.shown * 2, len = (60 + this.shown * 18) * (this.opened ? 0.6 + ease : 0.45);
    ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < rays; i++) {
      const a = (i / rays) * Math.PI * 2 + this.t * 0.5, w = 0.09;
      const g = ctx.createRadialGradient(0, -20, 10, 0, -20, len * 1.8); g.addColorStop(0, r.color + '66'); g.addColorStop(1, r.color + '00');
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(0, -20); ctx.lineTo(Math.cos(a - w) * len * 1.8, -20 + Math.sin(a - w) * len * 1.8); ctx.lineTo(Math.cos(a + w) * len * 1.8, -20 + Math.sin(a + w) * len * 1.8); ctx.fill();
    }
    const g = ctx.createRadialGradient(0, -10, 4, 0, -10, 130); g.addColorStop(0, r.color + (this.opened ? 'aa' : '55')); g.addColorStop(1, r.color + '00');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, -10, 130, 0, Math.PI * 2); ctx.fill();
    ctx.globalCompositeOperation = 'source-over';

    // cofre: tiembla cada vez más; al abrirse, la tapa salta y queda inclinada
    const shake = this.opened ? 0 : 1.5 + (this.t / (this.tier * STEP + WAIT)) * 4;
    ctx.translate(Math.sin(this.t * 55) * shake, Math.abs(Math.sin(this.t * 38)) * -shake);
    const k = 4 * (1 + this.pop * 0.12), spr = ASSETS.get('chests', r.id);
    ctx.scale(k, k); ctx.imageSmoothingEnabled = false;
    if (spr && spr.img) {
      const fr = ASSETS.frame(spr, this.t), sx = fr * spr.fw, cut = Math.round(spr.fh * HINGE), x = -spr.fw / 2, y = -spr.fh + 16;
      ctx.drawImage(spr.img, sx, cut, spr.fw, spr.fh - cut, x, y + cut, spr.fw, spr.fh - cut);
      if (this.opened) { ctx.fillStyle = '#fff1c4'; ctx.globalAlpha = 0.9 - ease * 0.35; ctx.fillRect(x + 5, y + cut - 2 - ease * 4, spr.fw - 10, 3 + ease * 4); ctx.globalAlpha = 1; }
      ctx.translate(0, y + cut - ease * 13 - Math.sin(o * Math.PI) * 8); ctx.rotate(-0.2 * ease);
      ctx.drawImage(spr.img, sx, 0, spr.fw, cut, x, -cut, spr.fw, cut);
    } else {
      ctx.fillStyle = r.color; ctx.fillRect(-16, -8, 32, 20); ctx.fillStyle = '#5a3a1a'; ctx.fillRect(-16, -16 - ease * 12, 32, 8);
    }
    ctx.restore();

    ctx.save(); ctx.translate(canvas.width / 2, canvas.height * 0.6);
    for (const p of this.parts) { ctx.globalAlpha = 1 - p.t / p.life; ctx.fillStyle = p.c; ctx.fillRect(p.x - p.s / 2, p.y - p.s / 2, p.s, p.s); }
    ctx.restore();
  }
}
