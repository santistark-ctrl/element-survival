import { CONFIG } from './config.js';
import { Input } from './input.js';
import { UI, rewardText } from './ui.js';
import { Save } from './save.js';
import { GameAudio } from './audio.js';
import { Grid } from './spatial.js';
import { GameMap } from './map.js';
import { Player } from './player.js';
import { Particles } from './particles.js';
import { MAPS } from './data/maps.js';
import { CLASSES } from './data/classes.js';
import { starterPowersOfElement } from './data/powers.js';
import { UPGRADES, upgradeCost } from './data/upgrades.js';
import { ITEMS } from './data/items.js';
import { MODES } from './data/modes.js';
import { DIFFICULTIES } from './data/difficulties.js';
import { ACHIEVEMENTS } from './data/achievements.js';
import { SKINS, skinKey, skinOn, skinSheets, ownsSkin } from './data/skins.js';
import { updateSpawner, updateEnemies } from './enemies.js';
import { updatePickups, updateOrbSpawner } from './pickups.js';
import { generateOptions, applyOption, generateChestOptions, chestBonus, optionKey } from './levelup.js';
import { checkEvolutions } from './synergies.js';
import { updateEvents, updateHazards, eventMods } from './events.js';
import { resetPlaces, updatePlaces } from './places.js';
import { resetAltars, updateAltars } from './altars.js';
import { resetTips, updateTips } from './tips.js';
import { render } from './render.js';
import { ASSETS, loadAssets } from './assets.js';
import { installIcons } from './icons.js';
import { lookSprite, oneShot, lineSprite, CHAIN, HOP } from './fxsprites.js';
import { setupTouch } from './touch.js';
import { dist2, rand } from './utils.js';

// Escalones de la calidad automática, del más liviano al completo.
// scale: con cuántos píxeles se dibuja (1 = todos).
const QUALITY = [
  { bloom: false, light: false, scale: 0.6 },
  { bloom: false, light: false, scale: 0.75 },
  { bloom: false, light: true, scale: 0.75 },
  { bloom: false, light: true, scale: 1 },
  { bloom: true, light: true, scale: 1 },
];

class Game {
  constructor() {
    this.canvas = document.getElementById('canvas');
    this.ctx = this.canvas.getContext('2d', { alpha: false }); // sin transparencia: el navegador no lo mezcla con la página
    this.save = new Save();
    this.input = new Input(this.save.data.keys);
    this.settings = this.save.data.settings;
    this.audio = new GameAudio(this.settings);
    this.particles = new Particles(CONFIG.limits.maxParticles);
    this.ui = new UI(this);
    this.state = 'menu';
    this.map = null;
    this.player = null;
    this.cam = { x: 0, y: 0, w: 1280, h: 720 };
    this.grid = new Grid(96);
    this.shake = 0;
    this.last = 0;
    this.frame = 0;
    this.menuT = 0;
    this.flashT = 0; this.flashDur = 1; this.flashColor = '#ffb74d';
    this.fps = 0; this.fpsAcc = 0; this.fpsFrames = 0;
    this.fxLevel = QUALITY.length - 1;
    this.event = null; this.hazards = [];
    this.resize();
    window.addEventListener('resize', () => this.resize());
    const unlock = () => { if (this.audio.ensure()) this.audio.startMusic(this.state === 'playing' ? 'game' : 'menu'); };
    window.addEventListener('pointerdown', unlock, { once: true });
    window.addEventListener('keydown', unlock, { once: true });
    window.addEventListener('blur', () => { if (this.state === 'playing') this.pause(); });
    this.ui.showMenu();
    setupTouch(this);
    loadAssets().then(() => { installIcons(); for (const id in SKINS) this.loadSkin(id); });
    requestAnimationFrame((t) => this.loop(t));
  }

  get quality() { return QUALITY[this.fxLevel]; }

  resize() {
    document.documentElement.style.setProperty('--fs', this.settings.textScale);
    const s = this.settings.pixel ? 0.5 : 1;
    // el mundo visible (cam) no cambia con la calidad: solo se dibuja con menos píxeles y se agranda
    const w = Math.round(window.innerWidth * s), h = Math.round(window.innerHeight * s);
    const q = this.settings.pixel ? 1 : this.quality.scale;
    this.canvas.width = Math.round(w * q); this.canvas.height = Math.round(h * q);
    this.canvas.classList.toggle('pixel', !!this.settings.pixel);
    this.ctx.imageSmoothingEnabled = !this.settings.pixel;
    this.cam.w = w; this.cam.h = h;
  }

  onSettingsChanged() {
    this.fxLevel = QUALITY.length - 1; this.slowT = 0;
    this.audio.applyVolumes();
    this.resize();
    this.save.write();
  }

  // ─── Ciclo de vida de la partida ───
  // opts: { starter: poder inicial (null = al azar), difficulty: 0 a 4, mode: 'normal' | 'rapida', stash: ítem guardado que se paga }
  startRun(classId, mapId, opts = {}) {
    this.runCfg = { classId, mapId, opts };
    const cls = CLASSES[classId] || CLASSES.fuego;
    const def = MAPS.find((m) => m.id === mapId) || MAPS[0];
    this.save.data.lastClass = cls.id; this.save.data.lastMap = def.id; this.save.write();
    this.map = new GameMap(def);
    this.diff = DIFFICULTIES[opts.difficulty] || DIFFICULTIES[0];
    this.mode = MODES[opts.mode] || MODES.normal;
    this.endless = false; this.banked = null; // banked: lo ya guardado al ganar, si se sigue sin fin
    this.newRewards = []; // logros conseguidos en esta partida, para el resumen final
    this.time = 0;
    this.enemies = []; this.enemyShots = []; this.projectiles = []; this.zones = []; this.effects = []; this.texts = [];
    this.orbs = []; this.coins = []; this.chests = []; this.hearts = []; this.hazards = []; this.heartTimer = 30;
    this.particles.list = [];
    this.activeSynergies = []; this.tripleSynergies = 0;
    this.damageByPower = {};
    this.pendingLevelUps = 0; this.pendingChests = [];
    this.spawnAcc = 0; this.orbTimer = 0; this.hordesSpawned = 0; this.currentSegment = 0; this.eliteTimer = 40; this.chestDelay = 0;
    this.bosses = []; this.bossesSpawned = 0; this.bossesKilled = 0; this.finalBoss = null; this.won = false;
    this.event = null; this.nextEventAt = CONFIG.events.firstAt; this.lastEventId = null;
    resetAltars(this); resetPlaces(this); resetTips(this);
    this.freezeT = 0; this.slowMoT = 0;
    this.newborn = []; this.specialTimer = CONFIG.specials.everySec;
    this.achievementTimer = 1;
    this.shake = 0; this.flashT = 0;
    this.introT = 0.7; // fundido de entrada
    this.canvas.classList.remove('dying');
    this.banished = new Set(); // cartas desterradas en esta partida ('tipo:id')
    this.player = new Player(this, cls);
    const starters = starterPowersOfElement(cls.element);
    this.player.addPower((starters.find((s) => s.id === opts.starter) || starters[Math.floor(Math.random() * starters.length)]).id);
    // ítem guardado en el pozo: se paga cada vez que se lleva
    const st = opts.stash, cost = this.stashCost(st);
    if (st && this.save.data.stash[st] && this.save.data.gold >= cost) {
      this.save.data.gold -= cost; this.save.write();
      this.player.addItem(st);
    }
    this.state = 'playing';
    this.ui.showHud();
    this.ui.announce(`${cls.name}`, cls.look.accent, 2);
    this.audio.setIntensity(1);
    this.audio.startMusic('game');
  }

  // Jefe principal (para la barra y la música): el primero vivo. Puede haber más de uno a la vez.
  get boss() {
    if (!this.bosses) return null;
    for (const b of this.bosses) if (!b.dead) return b;
    return null;
  }
  get aliveBosses() { return this.bosses ? this.bosses.filter((b) => !b.dead) : []; }

  // Reloj de la partida: avanza más rápido que el tiempo real en el modo corto.
  get prog() { return this.time * this.mode.clock; }

  difficulty() {
    const m = this.prog / 60;
    // sin fin: después del minuto 30 crece cada vez más rápido
    const over = this.endless ? Math.max(0, m - 30) : 0;
    const eh = Math.pow(1.07, over), ed = Math.pow(1.045, over);
    const curse = this.player ? this.player.stats.curse : 0;
    const md = this.map ? this.map.def : {};
    const cm = (1 + curse * 0.5) * this.settings.enemyHp * this.diff.hp * eh;
    // Los jefes escalan en línea recta: con la curva de los enemigos comunes el jefe final
    // llegaba con más de 120.000 de vida y era casi imposible de matar.
    return {
      hp: (1 + m * 0.18 + (m / 10) * (m / 10) * 0.25) * cm * (md.hpMult || 1),
      bossHp: (1 + m * 0.15) * cm * (md.hpMult || 1),
      dmg: (1 + m * 0.05) * (md.dmgMult || 1) * this.diff.dmg * ed,
    };
  }

  eventMods() { return eventMods(this); }

  pause() { if (this.state === 'playing') { this.state = 'paused'; this.ui.showPause(this); } }
  resume() { if (this.state === 'paused') { this.state = 'playing'; this.ui.hideOverlays(); } }

  // Muerte: animación breve con el mundo congelado y después el resumen.
  gameOver() {
    if (this.state === 'gameover' || this.state === 'dying' || !this.player) return;
    this.state = 'dying';
    this.dyingT = 0;
    this.canvas.classList.add('dying');
    this.ui.hideOverlays();
    const p = this.player;
    this.particles.emit(p.x, p.y, 40, { colors: [p.cls.look.accent, '#fff', '#ff5252'], speed: 220, life: [0.5, 1.2], size: [2, 5], grav: 60, drag: 1.5, add: true });
    this.addRing(p.x, p.y, 10, 260, p.cls.look.accent, 0.9);
    this.shakeScreen(10);
    this.flash('#3a0010', 0.8);
    this.audio.play('death');
    this.audio.stopMusic();
  }

  // Victoria: se derrotó al jefe final.
  victory() {
    if (this.state !== 'playing') return;
    this.won = true; this.wonAt = this.time;
    this.state = 'dying';
    this.dyingT = -1.4; // celebración más larga
    this.ui.hideOverlays();
    this.ui.announce('¡VICTORIA!', '#ffd54f', 3);
    this.flash('#ffb74d', 0.7);
    this.shakeScreen(8);
    this.audio.stopMusic();
    this.audio.play('victory');
    this.checkAchievements();
  }

  finishGameOver() {
    this.state = 'gameover';
    const d = this.save.data;
    const won = this.won;
    const bonus = won ? Math.round((1000 + this.player.level * 10) * this.mode.bonus * this.diff.gold) : 0;
    this.player.gold += bonus;
    const stats = { time: this.time, level: this.player.level, kills: this.player.kills, bosses: this.bossesKilled, gold: this.player.gold, cls: this.player.cls.id, won, bonus, difficulty: DIFFICULTIES.indexOf(this.diff) };
    const before = d.maxDifficulty;
    const records = [];
    if (stats.time > d.bestTime && d.runs > 0) records.push('Nuevo récord de tiempo');
    if (stats.level > d.bestLevel && d.runs > 0) records.push('Nuevo récord de nivel');
    if (stats.time > (d.bestTimeByClass[stats.cls] || 0) && d.runs > 0 && !records.length) records.push(`Mejor tiempo con ${this.player.cls.name}`);
    const b = this.banked;
    this.save.endRun(b ? { ...stats, total: stats.time, time: stats.time - b.time, gold: stats.gold - b.gold, kills: stats.kills - b.kills, bosses: stats.bosses - b.bosses, continued: true } : stats);
    this.banked = { time: stats.time, gold: stats.gold, kills: stats.kills, bosses: stats.bosses };
    this.checkAchievements(true);
    this.ui.showGameOver(stats, this.damageByPower, records, won, this.newRewards.map(rewardText).concat(d.maxDifficulty > before ? [`Dificultad ${DIFFICULTIES[d.maxDifficulty].name}`] : []));
    this.audio.play(won ? 'victory' : records.length ? 'record' : 'select');
    this.audio.setIntensity(0);
    this.audio.startMusic('menu');
  }

  // Después de ganar: la misma partida sigue sin fin, cada vez más difícil. Lo ganado ya quedó guardado.
  continueEndless() {
    if (this.state !== 'gameover' || !this.won) return;
    this.won = false; this.endless = true;
    this.newRewards = [];
    const p = this.player;
    p.hp = p.stats.maxHp; p.invuln = 3;
    this.enemyShots = []; this.hazards = [];
    this.canvas.classList.remove('dying');
    this.state = 'playing';
    this.ui.showHud();
    this.ui.announce('Sin fin', '#ce93d8', 3, '🌌');
    this.audio.startMusic('game');
  }

  buyUpgrade(id) {
    const def = UPGRADES[id];
    const d = this.save.data;
    const lvl = d.upgrades[id] || 0;
    const cost = upgradeCost(def, lvl);
    if (lvl >= def.max || d.gold < cost) { this.audio.play('denied'); return false; }
    d.gold -= cost;
    d.upgrades[id] = lvl + 1;
    this.save.write();
    this.audio.play('buy');
    this.checkAchievements(true);
    return true;
  }

  // Aspectos de los poderes: comprar uno lo deja puesto.
  buySkin(power, id) {
    const d = this.save.data, skin = SKINS[power].find((s) => s.id === id);
    if (ownsSkin(d, power, skin) || d.gold < skin.cost) { this.audio.play('denied'); return false; }
    d.gold -= skin.cost;
    d.skins[skinKey(power, id)] = 1;
    this.useSkin(power, id, 'buy');
    return true;
  }
  useSkin(power, id, sound = 'select') {
    const d = this.save.data;
    if (!ownsSkin(d, power, SKINS[power].find((s) => s.id === id))) { this.audio.play('denied'); return; }
    d.skinOn[power] = id;
    this.save.write();
    this.audio.play(sound);
    this.loadSkin(power);
  }
  // Pide de antemano las láminas del aspecto puesto, para que esté listo cuando salga el poder.
  loadSkin(power) {
    const art = skinSheets(power, skinOn(this.save.data, power));
    if (art !== power) ASSETS.need(art);
  }

  toMenu() {
    this.state = 'menu';
    this.map = null;
    this.canvas.classList.remove('dying');
    this.ui.showMenu();
    this.audio.startMusic('menu');
  }

  onBossKilled(e) {
    this.bossesKilled++;
    this.shakeScreen(12);
    this.flash('#ffb74d', 0.45);
    if (e.final) { this.finalBoss = null; this.victory(); return; }
    this.ui.announce('¡Jefe derrotado!', '#ffd54f', 3);
    this.audio.play('bossDead');
    this.audio.setIntensity(Math.min(3, 1 + Math.floor(this.time / 180)));
  }

  shakeScreen(v) { if (this.settings.screenShake) this.shake = Math.max(this.shake, v); }
  flash(color, dur) { this.flashColor = color; this.flashDur = dur; this.flashT = dur; }

  // ─── Logros ───
  runSnapshot() {
    const p = this.player;
    return {
      time: this.time, kills: p.kills, bosses: this.bossesKilled, level: p.level, items: p.items.length, elements: p.elements.size,
      synergies: p.evolved.length, tripleSynergies: this.tripleSynergies, evolutions: p.evolutionsDone, won: this.won, endless: this.endless ? this.time - this.wonAt : 0, difficulty: DIFFICULTIES.indexOf(this.diff),
      altars: this.altarsDone, missions: this.missionsDone, challenges: this.challengesDone,
      map: this.map ? this.map.def.id : null, noDamageTime: p.noDamageTime,
    };
  }

  checkAchievements(silentSave = false) {
    const d = this.save.data;
    const run = this.player && this.map ? this.runSnapshot() : { time: 0, kills: 0, bosses: 0, level: 0, items: 0, elements: 0, synergies: 0, tripleSynergies: 0, evolutions: 0, endless: 0, altars: 0, missions: 0, challenges: 0, won: false, map: null, noDamageTime: 0 };
    let any = false;
    for (const a of ACHIEVEMENTS) {
      if (d.achievements[a.id]) continue;
      let ok = false;
      try { ok = a.check(d, run); } catch (_) { ok = false; }
      if (!ok) continue;
      d.achievements[a.id] = Date.now();
      any = true;
      if (this.newRewards) this.newRewards.push(a);
      this.ui.announce(`Logro: ${a.name}`, '#ffd54f', 3, '🏆');
      this.audio.play('achievement');
    }
    if (any || silentSave) this.save.write();
  }

  // ─── Subida de nivel y cofres ───
  startLevelUp() {
    this.state = 'levelup';
    this.overlayT = 0;
    this.audio.play('levelup');
    this.flash('#ffcc80', 0.3);
    const p = this.player;
    this.addRing(p.x, p.y, 10, 160, '#ffd54f', 0.5);
    this.particles.emit(p.x, p.y, 30, { colors: ['#ffd54f', '#fff', p.cls.look.accent], speed: 180, life: [0.4, 0.9], size: [2, 4], grav: -60, add: true });
    this.offerLevelUp();
  }

  retry() { const r = this.runCfg; this.startRun(r.classId, r.mapId, r.opts); }

  offerLevelUp() {
    this.options = generateOptions(this, 3);
    this.ui.showLevelUp(this.player.level, this.options, (opt) => this.pickLevelUp(opt));
  }

  // Destierra una carta de la oferta actual: no vuelve a salir en la partida y otra ocupa su lugar.
  // Devuelve la carta nueva (o null si no quedan) o false si no se pudo.
  banish(i) {
    const p = this.player, opt = this.options && this.options[i];
    if ((this.state !== 'levelup' && this.state !== 'chest') || !opt || opt.id == null || p.banishesLeft <= 0) { this.audio.play('denied'); return false; }
    p.banishesLeft--;
    this.banished.add(optionKey(opt));
    const keep = this.options.filter((_, j) => j !== i);
    const next = (this.state === 'levelup' ? generateOptions(this, keep.length + 1, keep) : generateChestOptions(this, this.chestRarity, keep))[0]
      || (keep.length ? null : { type: 'gold', amount: 50 });
    if (next) this.options[i] = next; else this.options.splice(i, 1);
    this.audio.play('banish');
    return next;
  }

  // Aplica una elección (nivel o cofre) y anuncia sinergias, evoluciones y sinergias de ítems.
  afterPick(opt) {
    const p = this.player;
    const beforeItemSyn = new Set(p.itemSynergies.map((s) => s.id));
    const syn = applyOption(this, opt);
    if (opt.type === 'element') this.audio.play('element');
    for (const { syn: s, up } of syn) {
      this.ui.announce(up ? `¡Sinergia mejorada: ${s.name}!` : `¡Sinergia: ${s.name}!`, '#ce93d8', 3);
      this.audio.play('synergy'); this.flash('#ce93d8', 0.4);
      if (!up) continue;
      this.addRing(p.x, p.y, 20, 260, '#ce93d8', 0.7);
      for (const el of s.elements) this.particles.emitElement(p.x, p.y, el, 22, { speed: 240 });
    }
    const evos = checkEvolutions(this);
    for (const ev of evos) {
      this.ui.announce(`¡Evolución: ${ev.to.name}!`, '#ffd54f', 3.5);
      this.audio.play('evolution');
      this.flash('#ffb74d', 0.55);
      this.addRing(p.x, p.y, 20, 320, '#ffd54f', 0.8);
      this.particles.emitElement(p.x, p.y, ev.to.element, 50, { speed: 260 });
    }
    for (const s of p.itemSynergies) if (!beforeItemSyn.has(s.id)) { this.ui.announce(`Sinergia de ítems: ${s.name}`, '#80cbc4', 3); this.audio.play('synergy'); }
    this.checkAchievements();
  }

  pickLevelUp(opt) {
    this.afterPick(opt);
    this.finishLevelUp();
  }

  rerollLevelUp() {
    if (this.state !== 'levelup' || this.player.rerollsLeft <= 0) return;
    this.player.rerollsLeft--;
    this.offerLevelUp();
  }

  skipLevelUp() {
    if (this.state !== 'levelup') return;
    this.player.gold += CONFIG.player.skipGold;
    this.audio.play('skip');
    this.finishLevelUp();
  }

  finishLevelUp() {
    this.pendingLevelUps--;
    this.state = 'playing';
    this.ui.hideOverlays();
  }

  // ─── Pozo de los recuerdos ───
  stashCost(id) { return ITEMS[id] ? CONFIG.stash.cost[ITEMS[id].rarity] : 0; }

  openWell(altar) {
    if (!this.player.items.length) { this.ui.announce('Todavía no tenés ítems para guardar', '#8fc8ff', 2.5, '🎒'); return; }
    this.state = 'well'; this.overlayT = 0; this.well = altar;
    this.audio.play('event');
    this.ui.showWell(this.player.items, (i) => this.depositItem(i));
  }

  depositItem(i) {
    const p = this.player, it = p.items[i], stash = this.save.data.stash;
    if (this.state !== 'well' || !it) return;
    if (!stash[it.id] && Object.keys(stash).length >= CONFIG.stash.max) { // lleno: sale el más viejo
      delete stash[Object.keys(stash).sort((a, b) => stash[a] - stash[b])[0]];
    }
    stash[it.id] = Date.now();
    this.save.data.lastStash = '';
    this.save.write();
    p.items.splice(i, 1);
    p.recomputeStats();
    p.hp = Math.min(p.hp, p.stats.maxHp);
    this.wellUsed = true;
    this.well.dead = true; this.altars = this.altars.filter((a) => a !== this.well);
    this.audio.play('altar');
    this.addRing(this.well.x, this.well.y, 10, 200, '#8fc8ff', 0.7);
    this.ui.announce(`${ITEMS[it.id].name} te espera en el pozo`, '#8fc8ff', 3, '🎒');
    this.closeWell();
  }

  closeWell() { this.state = 'playing'; this.ui.hideOverlays(); }

  startChest() {
    this.freezeT = this.slowMoT = 0;
    this.state = 'chest';
    this.overlayT = 0;
    const rarity = this.pendingChests.shift();
    const options = this.options = generateChestOptions(this, rarity);
    this.chestRarity = rarity;
    const bonus = chestBonus(rarity);
    this.ui.showChest(rarity, options, bonus, (opt) => {
      this.afterPick(opt);
      if (bonus) { if (bonus.heal) this.player.heal(this.player.stats.maxHp); this.player.gold += bonus.gold; }
      this.state = 'playing';
      this.ui.hideOverlays();
    });
  }

  // ─── Utilidades para otros módulos ───
  nearestEnemy(x, y, range = Infinity, exclude = null) {
    // con alcance finito usa la grilla espacial (los proyectiles teledirigidos la llaman cada frame)
    if (range !== Infinity && range <= 2400) return this.grid.nearest(x, y, range, exclude);
    let best = null, bd = range * range;
    for (const e of this.enemies) {
      if (e.dead || (exclude && exclude.has(e.id))) continue;
      const d = dist2(x, y, e.x, e.y);
      if (d < bd) { bd = d; best = e; }
    }
    return best;
  }

  addText(x, y, text, color = '#fff', size = 13) {
    if (this.texts.length >= CONFIG.limits.maxTexts) this.texts.shift();
    this.texts.push({ x, y, text, color, size: size * this.settings.textScale, t: 0, life: 0.75 });
  }

  // `wait`: segundos que pasan antes de que se vea.
  addEffect(ef) {
    if (this.effects.length >= CONFIG.limits.maxEffects) this.effects.shift();
    if (ef.wait) { const { wait, dur, draw } = ef; ef.dur += wait; ef.draw = (ctx, k) => { const t = k * ef.dur - wait; if (t >= 0) draw(ctx, t / dur); }; }
    ef.t = 0;
    this.effects.push(ef);
  }

  addRing(x, y, r0, r1, color, dur = 0.3) {
    this.addEffect({ dur, additive: true, draw(ctx, k) {
      ctx.strokeStyle = color; ctx.lineWidth = 5 * (1 - k) + 1; ctx.globalAlpha = 1 - k;
      ctx.beginPath(); ctx.arc(x, y, r0 + (r1 - r0) * k, 0, Math.PI * 2); ctx.stroke();
      ctx.strokeStyle = '#ffe6b8'; ctx.lineWidth = 1.5 * (1 - k) + 0.5; ctx.globalAlpha = (1 - k) * 0.8;
      ctx.beginPath(); ctx.arc(x, y, (r0 + (r1 - r0) * k) * 0.94, 0, Math.PI * 2); ctx.stroke();
      ctx.globalAlpha = 1;
    } });
  }

  // Rayo que une `pts`. Si el aspecto trae una figura que vuela (`_vuela`), lo va dibujando ella de un punto al otro.
  // `wait`: cuánto espera para salir. Devuelve cuándo llega a la punta.
  addLightning(pts, pw, endHit = true, wait = 0) {
    const spr = lookSprite(pw), color = pw.color;
    if (spr) {
      const hit = lookSprite(pw, '_golpe'), fly = lookSprite(pw, '_vuela'), hop = fly ? HOP : 0, trip = hop * (pts.length - 1), dur = trip + CHAIN;
      for (let i = 1; i < pts.length - (endHit ? 0 : 1); i++) oneShot(this, hit, pts[i][0], pts[i][1], { additive: true, wait: wait + i * hop });
      const solid = !!spr.solido; // `solido`: figuras con color propio (almas), que sumadas quedarían blancas
      this.addEffect({ dur, wait, additive: !solid, mid: solid, draw(ctx, k) { lineSprite(ctx, spr, pts, k * dur, CHAIN, { fly }); } });
      return wait + trip;
    }
    const jag = [];
    for (let i = 1; i < pts.length; i++) {
      const [ax, ay] = pts[i - 1], [bx, by] = pts[i];
      const segs = [];
      for (let j = 1; j < 4; j++) { const k = j / 4; segs.push([ax + (bx - ax) * k + rand(-9, 9), ay + (by - ay) * k + rand(-9, 9)]); }
      jag.push(segs);
    }
    this.addEffect({ dur: 0.2, additive: true, draw(ctx, k) {
      ctx.globalAlpha = 1 - k;
      ctx.lineCap = 'round';
      for (const [w, col] of [[6, color], [2.5, '#ffeccc']]) {
        ctx.strokeStyle = col; ctx.lineWidth = w;
        ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
        for (let i = 1; i < pts.length; i++) { for (const [jx, jy] of jag[i - 1]) ctx.lineTo(jx, jy); ctx.lineTo(pts[i][0], pts[i][1]); }
        ctx.stroke();
      }
      ctx.globalAlpha = 1;
    } });
    return 0;
  }

  addBurst(x, y, color, n) {
    this.particles.emit(x, y, n, { colors: [color, '#fff'], speed: 160, life: [0.3, 0.6], size: [2, 4], drag: 2, add: true });
  }

  // ─── Bucle ───
  loop(ts) {
    const dt = Math.min(0.05, (ts - this.last) / 1000 || 0);
    this.last = ts;
    this.frame++;
    this.menuT += dt;
    this.overlayT = (this.overlayT || 0) + dt;
    this.fpsAcc += dt; this.fpsFrames++;
    if (this.fpsAcc >= 0.5) {
      this.fps = Math.round(this.fpsFrames / this.fpsAcc); this.fpsAcc = 0; this.fpsFrames = 0;
      // calidad automática: si la máquina no llega a ~45 cuadros por 3 s seguidos, baja un escalón (solo en esta sesión)
      if (this.state === 'playing' && this.fxLevel > 0) {
        this.slowT = this.fps < 45 ? (this.slowT || 0) + 0.5 : 0;
        if (this.slowT >= 3) { this.fxLevel--; this.slowT = 0; this.resize(); }
      }
    }
    this.input.pollGamepad();
    if (this.input.wasPressed('Escape') || this.input.did('pause')) {
      if (this.state === 'playing') this.pause();
      else if (this.state === 'paused') this.resume();
      else if (this.state === 'well') this.closeWell();
    }
    this.handleShortcuts();
    if (this.state === 'playing') this.update(this.impactTime(dt));
    else if (this.state === 'dying') this.updateDying(dt);
    render(this);
    if (this.map && this.player && this.state !== 'menu') this.ui.updateHud(this);
    this.ui.tickPreviews(dt);
    this.input.endFrame();
    requestAnimationFrame((t) => this.loop(t));
  }

  // Peso de los golpes grandes: el tiempo se frena un instante (élites) o pasa en cámara lenta (jefes).
  impact(freeze, slowMo = 0) {
    if (!this.settings.hitStop) return;
    this.freezeT = Math.max(this.freezeT, freeze);
    this.slowMoT = Math.max(this.slowMoT, slowMo);
  }
  impactTime(dt) {
    if (this.freezeT > 0) { this.freezeT -= dt; return dt * 0.04; }
    if (this.slowMoT > 0) { this.slowMoT -= dt; return dt * 0.35; }
    return dt;
  }

  // Atajos: 1/2/3/4 elige carta, R reroll, X saltar, Espacio habilidad (solo en juego), Enter reintenta.
  // Espacio ya no salta la subida de nivel: se usaba para la habilidad y se perdían niveles sin querer.
  // Además, las cartas ignoran el teclado durante un instante después de aparecer.
  handleShortcuts() {
    const inp = this.input;
    if ((this.state === 'levelup' || this.state === 'chest' || this.state === 'well') && this.overlayT < 0.35) return;
    if (this.state === 'playing') {
      if (inp.did('skill') || inp.wasPressed('Skill') || inp.wasPressed('GamepadA')) this.player.useSkill();
    } else if (this.state === 'levelup') {
      const cards = document.querySelectorAll('#levelup-cards .card');
      for (let i = 0; i < 3; i++) if (inp.wasPressed(`Digit${i + 1}`) && cards[i]) cards[i].click();
      if (inp.did('reroll')) this.rerollLevelUp();
      if (inp.did('skip')) this.skipLevelUp();
      if (inp.did('banish')) this.ui.toggleBanish();
    } else if (this.state === 'well') {
      const cards = document.querySelectorAll('#well-items .card');
      for (let i = 0; i < 9; i++) if (inp.wasPressed(`Digit${i + 1}`) && cards[i]) cards[i].click();
    } else if (this.state === 'chest' && this.ui.chestOpening) {
      if (inp.did('skill') || inp.wasPressed('Enter') || inp.wasPressed('GamepadA') || [1, 2, 3, 4].some((n) => inp.wasPressed(`Digit${n}`))) this.ui.skipChestAnim();
    } else if (this.state === 'chest') {
      if (inp.did('banish')) this.ui.toggleBanish();
      const cards = document.querySelectorAll('#chest-rewards .card');
      for (let i = 0; i < 4; i++) if (inp.wasPressed(`Digit${i + 1}`) && cards[i]) cards[i].click();
    } else if (this.state === 'gameover') {
      if (inp.wasPressed('Enter')) document.getElementById('btn-retry').click();
    }
  }

  updateDying(dt) {
    this.dyingT += dt;
    this.particles.update(dt);
    if (this.won && this.dyingT < 1.4 && Math.random() < 0.3) {
      // fuegos artificiales de victoria
      const p = this.player;
      this.particles.emit(p.x + rand(-300, 300), p.y + rand(-250, 150), 18, { colors: ['#ffd54f', '#ff6b35', '#4fc3f7', '#ce93d8', '#fff'], speed: 200, life: [0.5, 1.1], size: [2, 4], grav: 80, drag: 1.5, add: true });
    }
    for (const ef of this.effects) ef.t += dt;
    this.effects = this.effects.filter((ef) => ef.t < ef.dur);
    for (const t of this.texts) { t.t += dt; t.y -= 45 * dt; }
    this.texts = this.texts.filter((t) => t.t < t.life);
    this.shake = Math.max(0, this.shake - 30 * dt);
    this.flashT = Math.max(0, this.flashT - dt);
    if (this.dyingT >= 1.6) this.finishGameOver();
  }

  update(dt) {
    this.time += dt;
    if (this.introT > 0) this.introT -= dt;
    this.player.update(dt);

    this.grid.clear();
    for (const e of this.enemies) if (!e.ally) this.grid.insert(e);

    updateSpawner(this, dt);
    updateOrbSpawner(this, dt);
    updateEvents(this, dt);
    updatePlaces(this);
    updateAltars(this, dt);
    if (this.state !== 'playing') return; // se abrió el pozo
    updateEnemies(this, dt);
    if (this.state !== 'playing') return;
    updateHazards(this, dt);
    if (this.state !== 'playing') return;

    for (const pw of this.player.allPowers()) pw.update(dt);
    for (const pr of this.projectiles) pr.update(dt, this);
    for (const z of this.zones) z.update(dt, this);
    this.projectiles = this.projectiles.filter((p) => !p.dead);
    this.zones = this.zones.filter((z) => !z.dead);
    this.enemies = this.enemies.filter((e) => !e.dead);
    if (this.state !== 'playing') return; // victoria durante el update

    updatePickups(this, dt);
    this.particles.update(dt);

    for (const t of this.texts) { t.t += dt; t.y -= 45 * dt; }
    this.texts = this.texts.filter((t) => t.t < t.life);
    for (const ef of this.effects) ef.t += dt;
    this.effects = this.effects.filter((ef) => ef.t < ef.dur);
    this.shake = Math.max(0, this.shake - 30 * dt);
    this.flashT = Math.max(0, this.flashT - dt);

    const target = this.boss ? 3 : Math.min(2, 1 + Math.floor(this.time / 180));
    if (this.audio.intensity !== target) this.audio.setIntensity(target);
    const bossOn = !!this.boss;
    if (this.audio.bossMode !== bossOn) this.audio.setBossMode(bossOn);

    updateTips(this, dt);
    this.achievementTimer -= dt;
    if (this.achievementTimer <= 0) { this.achievementTimer = 2; this.checkAchievements(); }

    if (this.pendingLevelUps > 0) this.startLevelUp();
    else if (this.pendingChests.length) {
      if (!this.chestDelay) {
        this.chestDelay = 0.5;
        const p = this.player;
        this.particles.emit(p.x, p.y, 24, { colors: ['#ffd54f', '#fff'], speed: 160, life: [0.3, 0.7], size: [2, 4], grav: -80, add: true });
        this.addRing(p.x, p.y, 10, 120, '#ffd54f', 0.5);
        this.audio.play('chest');
      } else {
        this.chestDelay -= dt;
        if (this.chestDelay <= 0) { this.chestDelay = 0; this.startChest(); }
      }
    }
  }
}

window.game = new Game();
