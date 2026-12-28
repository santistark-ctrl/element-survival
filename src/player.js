import { CONFIG } from './config.js';
import { ITEMS } from './data/items.js';
import { POWERS } from './data/powers.js';
import { ELEMENTS } from './data/elements.js';
import { UPGRADES } from './data/upgrades.js';
import { BOOSTS } from './data/boosts.js';
import { ITEM_SYNERGIES } from './data/itemSynergies.js';
import { PowerInstance } from './powers.js';
import { hitEnemy } from './pieces.js';
import { applyStatus } from './enemies.js';
import { waveSprites, ringSprites, powerSprite, oneShot } from './fxsprites.js';

import { applyRewards } from './unlocks.js';

export const ARMOR_MIN_TAKEN = 0.3;
export const LEECH_PER_SEC = 0.05;

export function xpForLevel(l) {
  return Math.floor(8 + l * 7 + l * l * 0.9);
}

export class Player {
  constructor(game, cls) {
    this.game = game;
    this.cls = cls;
    this.x = 0; this.y = 0;
    this.size = 13;
    this.facing = { x: 1, y: 0 };
    this.moving = false;
    this.walk = 0;
    this.level = 1;
    this.xp = 0;
    this.xpNext = xpForLevel(1);
    this.elements = new Set([cls.element]);
    this.powers = [];   // poderes activos (ocupan slot)
    this.evolved = [];  // poderes de sinergia (no ocupan slot)
    this.items = [];    // { id, level }
    this.blessings = {}; // { rama: cantidad } bendiciones de altares
    this.boosts = {};   // { id: veces elegido } aumentos de stats de subida de nivel
    this.itemSynergies = [];
    this.evolvedFrom = new Set();
    this.evolutionsDone = 0;
    this.kills = 0;
    this.gold = 0;
    this.invuln = 0;
    this.hurtFlash = 0;
    this.castT = 0; this.skillT = 0; // poses de lanzar (solo visual)
    this.revivesUsed = 0;
    this.lastHitTime = 0;
    // habilidad activa de la clase
    this.skill = cls.skill;
    this.skillCd = 0;
    this.dashT = 0; this.dashVx = 0; this.dashVy = 0;
    this.ghosts = []; // estelas del dash (solo visual)
    this.stats = null;
    this.hp = 0;
    this.recomputeStats();
    this.hp = this.stats.maxHp;
    this.rerollsLeft = this.stats.rerolls;
    this.banishesLeft = this.stats.banishes;
  }

  recomputeStats() {
    const s = {
      damageMult: 1, speedMult: 1, maxHp: CONFIG.player.baseHp, maxHpMult: 1, regen: CONFIG.player.baseRegen,
      areaMult: 1, cooldownMult: 1, pickupMult: 1, pickupRadius: CONFIG.player.pickupRadius,
      armor: 0, luck: 0, xpMult: 1, durationMult: 1, extraProjectiles: 0, projSpeedMult: 1, knockbackMult: 1,
      goldMult: 1, curse: 0, lifesteal: 0, revives: 0, fullRevives: 0, rerolls: CONFIG.player.rerolls, banishes: CONFIG.player.banishes, orbValueMult: 1,
      statusDurMult: 1, powerLevelBonus: 0, slowAura: 0, heartMult: 1, flags: {},
    };
    for (const k in this.cls.stats) s[k] += this.cls.stats[k];
    const ups = this.game.save.data.upgrades || {};
    for (const id in ups) { const d = UPGRADES[id]; if (d && ups[id] > 0) d.apply(s, ups[id]); }
    applyRewards(this.game.save.data, s);
    s.goldMult *= this.game.diff.gold;
    s.xpMult *= this.game.mode.xp;
    for (const it of this.items) { const d = ITEMS[it.id]; if (d.apply) d.apply(s, it.level); }
    // sinergias de ítems activas
    this.itemSynergies = ITEM_SYNERGIES.filter((sy) => sy.items.every((id) => this.items.some((it) => it.id === id)));
    for (const sy of this.itemSynergies) {
      if (sy.apply) sy.apply(s);
      if (sy.flags) for (const f of sy.flags) s.flags[f] = true;
    }
    for (const id in this.boosts) for (let i = 0; i < this.boosts[id]; i++) BOOSTS[id].apply(s);
    s.maxHp *= s.maxHpMult;
    s.pickupRadius *= s.pickupMult;
    const prev = this.stats;
    this.stats = s;
    if (prev) {
      if (s.maxHp > prev.maxHp) this.hp += s.maxHp - prev.maxHp;
      if (s.rerolls > prev.rerolls) this.rerollsLeft += s.rerolls - prev.rerolls;
    }
    this.hp = Math.min(this.hp, s.maxHp);
    for (const p of this.allPowers()) p.recompute();
  }

  allPowers() { return this.powers.concat(this.evolved); }

  hasElement(id) { return this.elements.has(id); }

  canUnlockElement(id) {
    const e = ELEMENTS[id];
    if (!e || this.elements.has(id)) return false;
    if (this.elements.size >= CONFIG.player.maxElements) return false;
    return !e.parent || this.elements.has(e.parent);
  }

  unlockElement(id) { this.elements.add(id); }

  addPower(id) {
    const ex = this.powers.find((p) => p.def.id === id);
    if (ex) { ex.levelUp(); return ex; }
    const p = new PowerInstance(this.game, POWERS[id], 1);
    this.powers.push(p);
    return p;
  }

  addEvolved(id) {
    if (this.evolved.some((p) => p.def.id === id)) return null;
    const p = new PowerInstance(this.game, POWERS[id], 1);
    this.evolved.push(p);
    return p;
  }

  addBoost(id) {
    this.boosts[id] = (this.boosts[id] || 0) + 1;
    this.recomputeStats();
  }

  addItem(id) {
    const ex = this.items.find((i) => i.id === id);
    if (ex) ex.level = Math.min(ex.level + 1, ITEMS[id].maxLevel);
    else this.items.push({ id, level: 1 });
    this.recomputeStats();
  }

  gainXp(v) {
    this.xp += v * this.stats.xpMult;
    while (this.xp >= this.xpNext) {
      this.xp -= this.xpNext;
      this.level++;
      this.xpNext = xpForLevel(this.level);
      this.game.pendingLevelUps++;
    }
  }

  takeDamage(d) {
    if (this.invuln > 0 || this.dashT > 0 || this.hp <= 0) return;
    // La armadura resta daño plano, pero siempre pasa al menos el 30% del golpe
    // (antes, apilando armadura, casi todo hacía 1 de daño).
    d *= this.game.settings.enemyDmg;
    const dmg = Math.max(1, d * ARMOR_MIN_TAKEN, d - this.stats.armor);
    this.hp -= dmg;
    this.invuln = CONFIG.player.invulnAfterHit;
    this.hurtFlash = 0.2;
    this.lastHitTime = this.game.time;
    this.game.addText(this.x, this.y - 30, `-${Math.round(dmg)}`, '#ff5252', 15);
    this.game.shakeScreen(4);
    this.game.audio.play('hurt');
    this.game.particles.emit(this.x, this.y, 6, { colors: ['#ff5252', '#b71c1c'], speed: 120, life: [0.3, 0.5], size: [2, 4], grav: 200 });
    for (const pw of this.allPowers()) if (pw.on.hurt) pw.run('hurt', dmg);
    if (this.hp <= 0) {
      if (this.stats.revives - this.revivesUsed > 0) this.revive();
      else { this.hp = 0; this.game.gameOver(); }
    } else if (this.hp / this.stats.maxHp < 0.25) {
      this.game.audio.play('heartbeat');
    }
  }

  revive() {
    this.revivesUsed++;
    // Renacer (sinergia) revive siempre con toda la vida; la Pluma de fénix lo hace una vez;
    // el resto de las vidas extra vuelven con la mitad.
    let full = !!this.stats.flags.reviveFull;
    if (!full && (this.fullRevivesUsed || 0) < (this.stats.fullRevives || 0)) { full = true; this.fullRevivesUsed = (this.fullRevivesUsed || 0) + 1; }
    this.hp = full ? this.stats.maxHp : this.stats.maxHp * 0.5;
    this.invuln = full ? 5 : 2.5;
    for (const e of this.game.enemies) {
      const dx = e.x - this.x, dy = e.y - this.y, d = Math.hypot(dx, dy) || 1;
      if (d < 400 && !e.boss) { e.kx += (dx / d) * 700; e.ky += (dy / d) * 700; }
    }
    this.game.addRing(this.x, this.y, 20, 420, '#ffd54f', 0.6);
    this.game.ui.announce('¡Reviviste!', '#ffd54f', 2.5);
    this.game.audio.play('revive');
  }

  heal(v) { this.hp = Math.min(this.stats.maxHp, this.hp + v); }

  // Robo de vida con tope: como mucho cura un 5% de la vida máxima por segundo.
  // Sin tope, con mucho daño en área el robo de vida te hacía inmortal.
  leech(v) {
    const t = this.game.time, cap = this.stats.maxHp * LEECH_PER_SEC;
    this.leechBudget = Math.min(cap, (this.leechBudget ?? cap) + (t - (this.leechT ?? t)) * cap);
    this.leechT = t;
    const h = Math.min(v, this.leechBudget);
    if (h <= 0) return;
    this.leechBudget -= h;
    this.heal(h);
  }

  get noDamageTime() { return this.game.time - this.lastHitTime; }

  // ─── Habilidad activa (Espacio) ───
  useSkill() {
    if (!this.skill || this.skillCd > 0 || this.dashT > 0) return false;
    const g = this.game, s = this.stats, lvl = this.level;
    const fake = (element, damage, status, kb = 0) => ({ def: { element, id: 'habilidad', kind: 'skill' }, stats: { damage, status, lifesteal: 0, flags: {}, knockback: kb } });
    const hitAround = (radius, pw) => {
      g.grid.query(this.x, this.y, radius, (e) => {
        const dx = e.x - this.x, dy = e.y - this.y, d = Math.hypot(dx, dy) || 1;
        if (d <= radius + e.size) hitEnemy(g, e, pw, pw.stats.damage, dx / d, dy / d, pw.stats.knockback || 0);
      });
    };
    const el = this.cls.element;
    // onda dibujada con sprites, desde donde se lanzó
    const wave = (id, r, dur) => { const x = this.x, y = this.y; if (powerSprite(id)) g.addEffect({ dur, draw(ctx, k) { waveSprites(ctx, id, x, y, r, k, k * dur, 0.4); } }); };
    this.skillT = 0.36;
    switch (this.skill.id) {
      case 'estallido': {
        const r = 240 * s.areaMult;
        hitAround(r, fake('fuego', (70 + lvl * 8) * s.damageMult, { burn: { dps: 8, dur: 4 } }, 260));
        g.addRing(this.x, this.y, 20, r, '#ff6b35', 0.5); wave('hab_estallido', r, 0.55);
        g.particles.emitElement(this.x, this.y, 'fuego', 40, { speed: 260 });
        g.flash('#ff8a50', 0.25); g.shakeScreen(7);
        break;
      }
      case 'marea': {
        this.heal(s.maxHp * 0.2);
        const r = 280 * s.areaMult;
        hitAround(r, fake('agua', (25 + lvl * 3) * s.damageMult, { wet: { dur: 5 } }, 380));
        g.addRing(this.x, this.y, 20, r, '#4fc3f7', 0.6); wave('hab_marea', r, 0.65);
        g.particles.emitElement(this.x, this.y, 'agua', 40, { speed: 220 });
        g.addText(this.x, this.y - 40, `+${Math.round(s.maxHp * 0.2)}`, '#69f0ae', 16);
        break;
      }
      case 'rafaga_veloz': {
        this.dashT = 0.22;
        this.dashVx = this.facing.x * 1150; this.dashVy = this.facing.y * 1150;
        this.invuln = Math.max(this.invuln, 0.6);
        oneShot(g, 'hab_rafaga', this.x, this.y, { angle: Math.atan2(this.facing.y, this.facing.x) });
        g.particles.emitElement(this.x, this.y, 'aire', 18, { speed: 150 });
        break;
      }
      case 'muralla': {
        this.invuln = Math.max(this.invuln, 3);
        const r = 220 * s.areaMult;
        hitAround(r, fake('tierra', (30 + lvl * 3) * s.damageMult, { stun: { dur: 1.6 } }, 200));
        g.addRing(this.x, this.y, 20, r, '#a1887f', 0.5); wave('terremoto', r, 0.5);
        // piedras que giran alrededor mientras dura la invulnerabilidad
        const wall = powerSprite('hab_muralla');
        if (wall) g.addEffect({ dur: 3, draw: (ctx, k) => {
          ctx.globalAlpha = Math.min(1, k * 12, (1 - k) * 8);
          ringSprites(ctx, wall, this.x, this.y, 54, { t: k * 3, rot: k * 5, n: 7, k: 0.75 });
          ctx.globalAlpha = 1;
        } });
        g.particles.emitElement(this.x, this.y, 'tierra', 30, { speed: 200 });
        g.shakeScreen(6);
        break;
      }
      case 'destello_cegador': {
        hitAround(700, fake('luz', (15 + lvl * 2) * s.damageMult, { stun: { dur: 2.2 } }));
        g.addRing(this.x, this.y, 30, 700, '#fff59d', 0.6); wave('hab_destello', 700, 0.6);
        g.flash('#ffe2b0', 0.35);
        break;
      }
      case 'paso_sombrio': {
        const ox = this.x, oy = this.y;
        for (let i = 0; i < 5; i++) this.ghosts.push({ x: ox + this.facing.x * 46 * i, y: oy + this.facing.y * 46 * i, at: g.time - 0.05 * (4 - i) });
        g.particles.emitElement(ox, oy, 'oscuridad', 25, { speed: 120 });
        this.x += this.facing.x * 230; this.y += this.facing.y * 230;
        this.invuln = Math.max(this.invuln, 0.5);
        const pw = fake('oscuridad', (20 + lvl * 3) * s.damageMult, { curse: { dur: 5 } });
        g.grid.query(ox, oy, 260, (e) => { if (Math.hypot(e.x - ox, e.y - oy) <= 220 + e.size) hitEnemy(g, e, pw, pw.stats.damage); });
        g.addRing(ox, oy, 10, 220, '#9575cd', 0.4); oneShot(g, 'hab_sombra', ox, oy); oneShot(g, 'hab_sombra', this.x, this.y, { k: 0.6 });
        g.particles.emitElement(this.x, this.y, 'oscuridad', 25, { speed: 120 });
        break;
      }
      default: return false;
    }
    void el; void applyStatus;
    this.skillCd = this.skill.cd;
    g.audio.play('skill');
    return true;
  }

  update(dt) {
    this.skillCd = Math.max(0, this.skillCd - dt);
    if (this.windT > 0) this.windT -= dt; // viento a favor: corre más rápido por un momento
    if (this.dashT > 0) {
      this.dashT -= dt;
      this.ghosts.push({ x: this.x, y: this.y, at: this.game.time });
      if (this.ghosts.length > 8) this.ghosts.shift();
      this.x += this.dashVx * dt; this.y += this.dashVy * dt;
      this.moving = true; this.walk += dt * 12;
      this.game.particles.emit(this.x, this.y, 2, { colors: ['#ffffff', this.cls.look.accent], speed: 40, life: [0.2, 0.4], size: [2, 4], add: true });
    } else {
      const ax = this.game.input.axis();
      const sp = CONFIG.player.baseSpeed * this.stats.speedMult * (this.windT > 0 ? this.wind : 1);
      this.moving = !!(ax.x || ax.y);
      if (this.moving) {
        this.x += ax.x * sp * dt;
        this.y += ax.y * sp * dt;
        { const l = Math.hypot(ax.x, ax.y) || 1; this.facing = { x: ax.x / l, y: ax.y / l }; } // normalizado: el dash no se acorta con el joystick a medias
        this.walk += dt * 9;
        this.dustT = (this.dustT || 0) - dt;
        if (this.dustT <= 0) {
          this.dustT = 0.12;
          this.game.particles.emit(this.x - ax.x * 8, this.y + 16, 1, { colors: ['rgba(150,140,120,0.35)'], speed: 20, life: [0.3, 0.5], size: [2, 3.5], grav: -10 });
        }
      } else {
        this.walk += dt * 2;
      }
    }
    this.invuln = Math.max(0, this.invuln - dt);
    this.hurtFlash = Math.max(0, this.hurtFlash - dt);
    this.castT = Math.max(0, this.castT - dt); this.skillT = Math.max(0, this.skillT - dt);
    this.heal(this.stats.regen * dt);
  }
}
