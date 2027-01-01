import { CONFIG } from './config.js';
import { starterPowersOfElement, POWERS, POWER_LIST, STAT_NAMES, KIND_NAMES, powersOfElement } from './data/powers.js';
import { ITEMS } from './data/items.js';
import { ELEMENTS, ELEMENT_LIST } from './data/elements.js';
import { RARITIES } from './data/rarities.js';
import { MAPS } from './data/maps.js';
import { CLASS_LIST, CLASSES } from './data/classes.js';
import { SYNERGIES } from './data/synergies.js';
import { UPGRADE_LIST, upgradeCost } from './data/upgrades.js';
import { BOOSTS } from './data/boosts.js';
import { ACHIEVEMENTS } from './data/achievements.js';
import { EVOLUTIONS, evolutionOf } from './data/evolutions.js';
import { ITEM_SYNERGIES } from './data/itemSynergies.js';
import { ENEMY_TYPES, BOSSES } from './data/enemies.js';
import { EVENTS } from './data/events.js';
import { computeStats } from './powers.js';
import { synergyChanges, synergyProgress } from './synergies.js';
import { setLang, getLang, defaultLang, locale, tr } from './i18n.js';
import { fmtTime, fmtNum } from './utils.js';
import { drawSilhouette } from './character.js';
import { ASSETS } from './assets.js';
import { icon, itemIcon } from './icons.js';
import { lockedBy } from './unlocks.js';
import { MODES, MODE_LIST } from './data/modes.js';
import { DIFFICULTIES } from './data/difficulties.js';
import { ChestOpening } from './chestopen.js';
import { missionValue } from './altars.js';
import { markTip, tipPending } from './tips.js';
import { DEFAULT_KEYS, KEY_ACTIONS, RESERVED_KEYS, keyName } from './keys.js';
import { SkinShop } from './skinshop.js';

const OVERLAYS = ['menu', 'howto', 'classselect', 'options', 'levelup', 'chest', 'well', 'pause', 'gameover', 'compendium', 'upgrades', 'skins', 'achievements'];

export class UI {
  constructor(game) {
    this.game = game;
    this.$ = (id) => document.getElementById(id);
    this.slotSignature = '';
    this.announceTimer = null;
    this.optionsBack = 'menu';
    this.compendiumBack = 'menu';
    this.compendiumTab = 'elementos';
    this.previewT = 0;

    // mapas
    const sv = game.save.data;
    this.selectedMap = MAPS.some((m) => m.id === sv.lastMap) && !lockedBy(sv, 'map', sv.lastMap) ? sv.lastMap : MAPS[0].id;

    // clases
    this.selectedClass = CLASSES[sv.lastClass] && !lockedBy(sv, 'class', sv.lastClass) ? game.save.data.lastClass : 'fuego';
    const box = this.$('class-cards');
    box.innerHTML = CLASS_LIST.map((c) => {
      const el = ELEMENTS[c.element];
      return `<div class="class-card" data-id="${c.id}" style="--c:${el.color}">
        <canvas width="192" height="232"></canvas>
        <div class="class-name">${c.name}</div>
        <div class="class-el">${icon(el.icon)} ${el.name}</div>
        <div class="class-desc">${c.desc}</div>
        <div class="class-lock"></div>
        <div class="class-bonus">+${Math.round(c.bonus.damage * 100)}% daño y -${Math.round((1 - c.bonus.cooldown) * 100)}% recarga en su rama</div>
      </div>`;
    }).join('');
    [...box.children].forEach((el) => {
      el.onclick = () => { if (el.classList.contains('locked')) { game.audio.play('denied'); return; } this.selectedClass = el.dataset.id; this.refreshClassCards(); this.renderSetup(); game.audio.play('select'); };
      el.onmouseenter = () => game.audio.play('hover');
    });
    this.refreshClassCards();

    // botones
    const click = (id, fn) => { const el = this.$(id); el.onclick = () => { game.audio.play('select'); fn(); }; el.onmouseenter = () => game.audio.play('hover'); };
    click('btn-play', () => this.showClassSelect());
    click('btn-options', () => this.showOptions('menu'));
    click('btn-howto', () => this.showOnly('howto'));
    click('btn-howto-back', () => this.showMenu());
    click('btn-compendium', () => this.showCompendium('menu'));
    click('btn-upgrades', () => this.showUpgrades());
    click('btn-upgrades-back', () => this.showMenu());
    this.skins = new SkinShop(game);
    click('btn-skins', () => { this.showOnly('skins'); this.skins.open(); });
    click('btn-skins-back', () => this.showMenu());
    click('btn-achievements', () => this.showAchievements());
    click('btn-achievements-back', () => this.showMenu());
    this.achTab = 'logros';
    for (const tab of this.$('ach-tabs').children) {
      tab.onclick = () => { this.achTab = tab.dataset.tab; this.renderAchievements(); game.audio.play('select'); };
    }
    click('btn-start', () => game.startRun(this.selectedClass, this.selectedMap, { starter: this.selectedStarter, difficulty: this.selectedDifficulty, mode: game.save.data.lastMode, stash: this.selectedStash }));
    click('btn-class-back', () => this.showMenu());
    click('btn-options-back', () => this.closeOptions());
    click('btn-resume', () => game.resume());
    click('btn-pause-options', () => this.showOptions('pause'));
    click('btn-pause-compendium', () => this.showCompendium('pause'));
    click('btn-levelup-compendium', () => this.showCompendium('levelup'));
    click('btn-compendium-back', () => this.closeCompendium());
    click('btn-quit', () => game.gameOver());
    click('btn-menu', () => game.toMenu());
    click('btn-endless', () => game.continueEndless());
    click('btn-retry', () => game.retry());
    click('btn-reroll', () => game.rerollLevelUp());
    click('btn-skip', () => game.skipLevelUp());
    click('btn-banish', () => this.toggleBanish());
    click('btn-well-leave', () => game.closeWell());
    click('btn-banish-chest', () => this.toggleBanish());
    for (const tab of this.$('compendium-tabs').children) {
      tab.onclick = () => { this.compendiumTab = tab.dataset.tab; this.renderCompendium(); game.audio.play('select'); };
    }

    // opciones
    const st = game.settings;
    const bind = (id, key, isCheck = false) => {
      const el = this.$(id);
      if (isCheck) { el.checked = st[key]; el.onchange = () => { st[key] = el.checked; game.onSettingsChanged(); }; }
      else { el.value = st[key]; el.oninput = () => { st[key] = parseFloat(el.value); game.onSettingsChanged(); this.$(id + '-val').textContent = `${Math.round(st[key] * 100)}%`; }; this.$(id + '-val').textContent = `${Math.round(st[key] * 100)}%`; }
    };
    bind('opt-master', 'master'); bind('opt-music', 'music'); bind('opt-sfx', 'sfx');
    bind('opt-fx', 'fxOpacity'); bind('opt-text', 'textScale');
    bind('opt-ehp', 'enemyHp'); bind('opt-edmg', 'enemyDmg'); bind('opt-espd', 'enemySpeed');
    bind('opt-stop', 'hitStop', true); bind('opt-chest', 'chestAnim', true); bind('opt-dmg', 'damageNumbers', true); bind('opt-shake', 'screenShake', true); bind('opt-fps', 'showFps', true); bind('opt-pixel', 'pixel', true); bind('opt-light', 'lighting', true); bind('opt-bloom', 'bloom', true);
    this.$('opt-tips').checked = st.tips;
    this.$('opt-tips').onchange = (e) => { st.tips = e.target.checked; if (st.tips) game.save.data.tips = {}; game.onSettingsChanged(); };
    this.$('btn-test-sound').onclick = () => game.audio.play('levelup');
    for (const tab of this.$('opt-tabs').children) tab.onclick = () => { this.showOptTab(tab.dataset.tab); game.audio.play('select'); };
    // idioma: el elegido, o el del navegador si nunca se eligió
    const langs = [...this.$('opt-lang').children];
    const applyLang = (l) => { setLang(l); for (const b of langs) b.classList.toggle('active', b.dataset.lang === getLang()); };
    for (const b of langs) b.onclick = () => { st.lang = b.dataset.lang; applyLang(st.lang); game.save.write(); game.audio.play('select'); };
    applyLang(st.lang || defaultLang());
    this.setupKeys();
    this.setupSaveFile();

    this.$('game-title').textContent = CONFIG.gameName;
    document.title = CONFIG.gameName;
  }

  showOnly(id) {
    for (const o of OVERLAYS) this.$(o).classList.toggle('hidden', o !== id);
  }
  hideOverlays() { this.showOnly(null); }

  // ─── Menú ───
  showMenu() {
    const d = this.game.save.data;
    this.$('hud').classList.add('hidden');
    this.$('menu-meta').innerHTML =
      `<span>${icon('🪙')} <b>${d.gold}</b> oro</span><span>${icon('⏱️')} <b>${fmtTime(d.bestTime)}</b> mejor tiempo</span><span>${icon('⭐')} <b>${d.bestLevel}</b> mejor nivel</span>` +
      `<span>${icon('🎮')} <b>${d.runs}</b> partidas</span><span>${icon('☠️', 'calavera')} <b>${d.totalKills}</b> bajas</span><span>${icon('👑')} <b>${d.bossesKilled}</b> jefes</span>`;
    this.showOnly('menu');
  }

  showClassSelect() {
    this.showOnly('classselect');
    this.refreshClassCards();
    this.renderSetup();
  }

  // Preparación de la partida: filas de botones (poder inicial, mapa) con la descripción de lo elegido.
  renderSetup() {
    const d = this.game.save.data;
    const starters = starterPowersOfElement(CLASSES[this.selectedClass].element);
    const last = d.lastStarter[this.selectedClass];
    this.selectedStarter = starters.some((s) => s.id === last) ? last : null;
    this.selectedDifficulty = Math.min(d.lastDifficulty, d.maxDifficulty, DIFFICULTIES.length - 1);
    const rows = [
      { key: 'starter', label: 'Poder inicial', value: this.selectedStarter || '', options: [{ id: '', name: 'Al azar', desc: 'Un poder de tu elemento, distinto en cada partida.' }, ...starters],
        pick: (id) => { if (id) d.lastStarter[this.selectedClass] = id; else delete d.lastStarter[this.selectedClass]; } },
      { key: 'difficulty', label: 'Dificultad', value: String(this.selectedDifficulty), options: DIFFICULTIES.map((x, i) => (i <= d.maxDifficulty ? x : { ...x, lock: `Ganá en ${DIFFICULTIES[i - 1].name} para abrirla` })),
        pick: (id) => { d.lastDifficulty = Number(id); } },
      { key: 'mode', label: 'Duración', value: MODES[d.lastMode] ? d.lastMode : 'normal', options: MODE_LIST, pick: (id) => { d.lastMode = id; } },
      { key: 'map', label: 'Mapa', value: this.selectedMap, options: MAPS.map((m) => { const req = lockedBy(d, 'map', m.id); return req ? { ...m, lock: req.desc } : m; }), pick: (id) => { this.selectedMap = id; } },
    ];
    // ítems del pozo (la fila aparece recién cuando hay alguno guardado)
    const kept = Object.keys(d.stash).filter((id) => ITEMS[id]);
    this.selectedStash = kept.includes(d.lastStash) && d.gold >= this.game.stashCost(d.lastStash) ? d.lastStash : '';
    if (kept.length) {
      rows.push({ key: 'stash', wide: true, label: `Ítem del pozo · tenés ${d.gold} de oro`, value: this.selectedStash, pick: (id) => { d.lastStash = id; },
        options: [{ id: '', name: 'Ninguno', desc: 'Empezás sin ítems.' }, ...kept.map((id) => {
          const it = ITEMS[id], cost = this.game.stashCost(id);
          return { id, name: `${itemIcon(it)} ${it.name} · ${cost}`, desc: `Empezás con ${it.name} (${it.desc(1)}). Cuesta ${cost} de oro cada vez.`, lock: d.gold < cost ? `te faltan ${cost - d.gold} de oro` : null };
        })] });
    }
    const box = this.$('run-setup');
    box.innerHTML = rows.map((r) => `<div class="setup-row ${r.wide ? 'wide' : ''}" data-key="${r.key}"><div class="setup-label">${r.label}</div><div>
      <div class="chips">${r.options.map((o) => `<button class="chip ${o.id === r.value ? 'active' : ''} ${o.lock ? 'locked' : ''}" data-id="${o.id}" title="${o.lock || ''}">${o.lock ? icon('🔒') + ' ' : ''}${o.name}</button>`).join('')}</div>
      <div class="setup-desc">${(r.options.find((o) => o.id === r.value) || {}).desc || ''}</div></div></div>`).join('');
    for (const r of rows) for (const b of box.querySelectorAll(`[data-key="${r.key}"] .chip`)) {
      b.onclick = () => {
        const o = r.options.find((x) => x.id === b.dataset.id);
        if (o.lock) { // bloqueado: se cuenta cómo abrirlo
          this.game.audio.play('denied');
          box.querySelector(`[data-key="${r.key}"] .setup-desc`).innerHTML = `${icon('🔒')} ${o.name}: ${o.lock}`;
          return;
        }
        this.game.audio.play('select'); r.pick(b.dataset.id); this.renderSetup();
      };
      b.onmouseenter = () => this.game.audio.play('hover');
    }
  }

  refreshClassCards() {
    for (const el of this.$('class-cards').children) {
      const req = lockedBy(this.game.save.data, 'class', el.dataset.id);
      el.classList.toggle('selected', el.dataset.id === this.selectedClass);
      el.classList.toggle('locked', !!req);
      el.querySelector('.class-lock').innerHTML = req ? `${icon('🔒')} ${req.desc}` : '';
    }
  }

  tickPreviews(dt) {
    if (this.opening) { if (this.game.state === 'chest') this.opening.update(dt); else this.opening = null; }
    if (!this.$('skins').classList.contains('hidden')) this.skins.tick(dt);
    if (this.$('classselect').classList.contains('hidden')) return;
    this.previewT += dt * 6;
    for (const el of this.$('class-cards').children) {
      const c = CLASSES[el.dataset.id];
      const cv = el.querySelector('canvas');
      const ctx = cv.getContext('2d');
      ctx.clearRect(0, 0, cv.width, cv.height);
      const sel = el.dataset.id === this.selectedClass;
      const spr = ASSETS.get('player', c.id);
      if (spr) {
        const an = ASSETS.anim(spr, sel ? 'caminar' : 'reposo');
        ctx.save(); ctx.translate(cv.width / 2, 128);
        ASSETS.put(ctx, spr, ASSETS.animFrame(an, this.previewT / 6), { k: 3, row: an.row });
        ctx.restore();
      } else drawSilhouette(ctx, c.look, cv.width / 2, 132, 3.8, this.previewT, sel, 1, false);
    }
  }

  // ─── Logros y estadísticas ───
  showAchievements() {
    this.renderAchievements();
    this.showOnly('achievements');
  }
  renderAchievements() {
    for (const tab of this.$('ach-tabs').children) tab.classList.toggle('active', tab.dataset.tab === this.achTab);
    const d = this.game.save.data;
    const body = this.$('ach-body');
    if (this.achTab === 'logros') {
      const done = ACHIEVEMENTS.filter((a) => d.achievements[a.id]).length;
      this.$('ach-sub').textContent = `${done} de ${ACHIEVEMENTS.length} logros desbloqueados`;
      body.innerHTML = `<div class="ach-grid">` + ACHIEVEMENTS.map((a) => {
        const ok = !!d.achievements[a.id];
        return `<div class="ach-card ${ok ? 'done' : ''}"><div class="ach-icon">${icon(ok ? a.icon : '🔒')}</div><div><div class="ach-name">${a.name}</div><div class="ach-desc">${a.desc}</div><div class="ach-reward">${ok ? '' : a.reward.text ? 'Da: ' : 'Abre: '}${rewardText(a)}</div></div></div>`;
      }).join('') + `</div>`;
    } else {
      this.$('ach-sub').textContent = 'Todo lo que jugaste hasta ahora';
      const cls = CLASS_LIST.map((c) => `<div class="stat-row"><span>${icon(ELEMENTS[c.element].icon)} ${c.name}</span><b>${fmtTime(d.bestTimeByClass[c.id] || 0)}</b></div>`).join('');
      const kills = Object.entries(d.killsByEnemy).sort((a, b) => b[1] - a[1]).slice(0, 14).map(([id, n]) => `<div class="stat-row"><span>${(ENEMY_TYPES[id] || BOSSES[id] || { name: id }).name}</span><b>${n.toLocaleString(locale())}</b></div>`).join('') || '<div class="muted">Todavía nada</div>';
      const bosses = Object.entries(d.bossKillsByType).map(([id, n]) => `<div class="stat-row"><span>${icon('👑')} ${(BOSSES[id] || { name: id }).name}</span><b>${n}</b></div>`).join('') || '<div class="muted">Ninguno todavía</div>';
      const synCount = Object.keys(d.synergiesSeen).length, evoCount = Object.keys(d.evolutionsSeen).length;
      body.innerHTML = `<div class="stats-cols">
        <div><h3>General</h3>
          <div class="stat-row"><span>Partidas</span><b>${d.runs}</b></div><div class="stat-row"><span>Victorias</span><b>${d.wins}</b></div>
          <div class="stat-row"><span>Tiempo total jugado</span><b>${fmtTime(d.totalTime)}</b></div><div class="stat-row"><span>Mejor tiempo</span><b>${fmtTime(d.bestTime)}</b></div>
          <div class="stat-row"><span>Mejor nivel</span><b>${d.bestLevel}</b></div><div class="stat-row"><span>Bajas totales</span><b>${d.totalKills.toLocaleString(locale())}</b></div>
          <div class="stat-row"><span>Jefes derrotados</span><b>${d.bossesKilled}</b></div><div class="stat-row"><span>Oro actual</span><b>${d.gold}</b></div>
          <div class="stat-row"><span>Sinergias descubiertas</span><b>${synCount} / ${SYNERGIES.length}</b></div><div class="stat-row"><span>Evoluciones descubiertas</span><b>${evoCount} / ${EVOLUTIONS.length}</b></div>
          <h3>Jefes</h3>${bosses}</div>
        <div><h3>Mejor tiempo por clase</h3>${cls}<h3>Bajas por enemigo</h3>${kills}</div>
      </div>`;
    }
  }

  // ─── Mejoras permanentes ───
  showUpgrades() {
    this.renderUpgrades();
    this.showOnly('upgrades');
  }
  renderUpgrades() {
    const d = this.game.save.data;
    const ups = d.upgrades || {};
    this.$('upgrades-gold').innerHTML = `${icon('🪙')} <b>${d.gold}</b> oro disponible`;
    const box = this.$('upgrades-list');
    box.innerHTML = UPGRADE_LIST.map((u) => {
      const lvl = ups[u.id] || 0;
      const maxed = lvl >= u.max;
      const cost = maxed ? 0 : upgradeCost(u, lvl);
      const can = !maxed && d.gold >= cost;
      const pips = Array.from({ length: u.max }, (_, i) => `<i class="${i < lvl ? 'on' : ''}"></i>`).join('');
      return `<div class="up-row ${maxed ? 'maxed' : ''}">
        <div class="up-icon">${icon(u.icon)}</div>
        <div class="up-info"><div class="up-name">${u.name} <span class="muted">${lvl}/${u.max}</span></div><div class="up-desc">${lvl ? u.desc(lvl) : 'Sin comprar'}${!maxed ? ` → <b>${u.desc(lvl + 1)}</b>` : ''}</div><div class="up-pips">${pips}</div></div>
        <button class="btn ${can ? 'primary' : ''}" data-id="${u.id}" ${can ? '' : 'disabled'}>${maxed ? 'Máximo' : `${icon('🪙')} ${cost}`}</button>
      </div>`;
    }).join('');
    for (const b of box.querySelectorAll('button')) b.onclick = () => { this.game.buyUpgrade(b.dataset.id); this.renderUpgrades(); };
  }

  showOptions(back) { this.optionsBack = back; this.showOnly('options'); }
  showOptTab(id) {
    for (const t of this.$('opt-tabs').children) t.classList.toggle('active', t.dataset.tab === id);
    for (const p of document.querySelectorAll('.opt-page')) p.classList.toggle('hidden', p.dataset.page !== id);
  }

  // ─── Teclas ───
  setupKeys() {
    const keys = this.game.save.data.keys;
    this.capturing = null;
    const box = this.$('key-list');
    const draw = () => {
      box.innerHTML = KEY_ACTIONS.map(([id, name]) => `<div class="key-row"><span>${name}</span><button class="chip ${this.capturing === id ? 'active' : ''}" data-id="${id}">${this.capturing === id ? 'Presioná una tecla' : keyName(keys[id])}</button></div>`).join('');
      for (const b of box.querySelectorAll('button')) b.onclick = () => { this.capturing = this.capturing === b.dataset.id ? null : b.dataset.id; draw(); };
      for (const k of document.querySelectorAll('[data-key]')) k.textContent = keyName(keys[k.dataset.key]);
    };
    // en captura: la tecla elegida no llega al juego
    window.addEventListener('keydown', (e) => {
      if (!this.capturing) return;
      e.preventDefault(); e.stopImmediatePropagation();
      if (e.code === 'Escape') { this.capturing = null; draw(); return; }
      if (!e.code || RESERVED_KEYS.has(e.code)) { this.game.audio.play('denied'); return; }
      const other = Object.keys(keys).find((k) => keys[k] === e.code && k !== this.capturing);
      if (other) keys[other] = keys[this.capturing]; // si ya la usaba otra acción, se intercambian
      keys[this.capturing] = e.code;
      this.capturing = null;
      this.game.save.write(); this.game.audio.play('select');
      draw();
    }, true);
    this.$('btn-keys-reset').onclick = () => { Object.assign(keys, DEFAULT_KEYS); this.capturing = null; this.game.save.write(); this.game.audio.play('select'); draw(); };
    this.stopCapture = () => { if (this.capturing) { this.capturing = null; draw(); } };
    draw();
  }

  // ─── Exportar e importar la partida ───
  setupSaveFile() {
    const msg = (t) => { this.$('save-msg').textContent = t; };
    const file = this.$('import-file'), btn = this.$('btn-import');
    let pending = null;
    const reset = () => { pending = null; btn.textContent = 'Importar partida'; btn.classList.remove('danger'); file.value = ''; };
    this.$('btn-export').onclick = () => {
      const a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([this.game.save.export()], { type: 'application/json' }));
      a.download = 'element-survival-partida.json';
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 5000);
      msg('Partida exportada: guardá ese archivo para importarlo después.');
    };
    btn.onclick = () => {
      if (!pending) { file.click(); return; }
      this.game.save.data = pending; // para que nada vuelva a escribir lo viejo antes de recargar
      if (this.game.save.replace(pending)) location.reload(); else { msg('El navegador no deja guardar datos.'); reset(); }
    };
    // empezar de cero: pide confirmación en el mismo botón
    const wipe = this.$('btn-wipe');
    wipe.onclick = () => {
      if (!wipe.classList.contains('danger')) { wipe.classList.add('danger'); wipe.textContent = 'Sí, borrar todo mi progreso'; msg('Se pierden el oro, las mejoras, los logros y lo desbloqueado. No se puede deshacer: exportá antes si dudás.'); return; }
      if (this.game.save.reset()) location.reload();
    };
    file.onchange = async () => {
      const f = file.files[0];
      if (!f) return;
      const data = this.game.save.parse(await f.text());
      if (!data) { this.game.audio.play('denied'); msg('Ese archivo no es una partida de Element Survival.'); reset(); return; }
      pending = data;
      btn.textContent = 'Sí, reemplazar mi progreso'; btn.classList.add('danger');
      msg(`Partida con ${data.gold} de oro y ${data.runs} partidas jugadas. Reemplaza todo tu progreso actual.`);
    };
  }
  closeOptions() {
    this.stopCapture();
    this.game.save.write();
    if (this.optionsBack === 'pause') this.showOnly('pause');
    else this.showMenu();
  }

  // ─── Compendio ───
  showCompendium(back) {
    this.compendiumBack = back;
    this.renderCompendium();
    this.showOnly('compendium');
  }
  closeCompendium() {
    const b = this.compendiumBack;
    if (b === 'menu') this.showMenu(); else this.showOnly(b);
  }
  renderCompendium() {
    for (const tab of this.$('compendium-tabs').children) tab.classList.toggle('active', tab.dataset.tab === this.compendiumTab);
    const p = this.game.player;
    const body = this.$('compendium-body');
    if (this.compendiumTab === 'elementos') {
      body.innerHTML = ELEMENT_LIST.map((el) => {
        const state = !p ? '' : p.hasElement(el.id) ? 'owned' : p.canUnlockElement(el.id) ? 'available' : 'locked';
        const label = !p ? '' : p.hasElement(el.id) ? 'Desbloqueado' : p.canUnlockElement(el.id) ? 'Disponible' : el.parent && !p.hasElement(el.parent) ? `Requiere ${ELEMENTS[el.parent].name}` : 'Bloqueado';
        const powers = powersOfElement(el.id).map((pw) => {
          const own = p && p.powers.find((x) => x.def.id === pw.id);
          return `<li>${pw.name}${own ? ` <b>Nv.${own.level}</b>` : ''} <span class="muted">· ${KIND_NAMES[pw.kind]}</span></li>`;
        }).join('');
        return `<div class="comp-card ${state}" style="--c:${el.color}">
          <div class="comp-head"><span class="comp-icon">${icon(el.icon)}</span><div><div class="comp-title">${el.name}</div><div class="comp-sub">${el.parent ? `Subcontrol de ${ELEMENTS[el.parent].name}` : 'Control base'}${label ? ` · ${label}` : ''}</div></div></div>
          <div class="comp-desc">${el.desc}</div><ul class="comp-list">${powers}</ul></div>`;
      }).join('');
    } else if (this.compendiumTab === 'magias') {
      body.innerHTML = POWER_LIST.filter((pw) => !pw.evolved).map((pw) => {
        const el = ELEMENTS[pw.element];
        const own = p && p.powers.find((x) => x.def.id === pw.id);
        const state = !p ? '' : own ? 'owned' : p.hasElement(pw.element) ? 'available' : 'locked';
        const s = pw.base;
        const stats = ['damage', 'cooldown', 'count', 'radius', 'range', 'duration'].filter((k) => s[k] != null).map((k) => `${STAT_NAMES[k]} ${fmtNum(s[k])}`).join(' · ');
        const traits = (pw.traits || []).map((t) => `<div class="comp-trait ${own && own.level >= t.at ? 'on' : ''}"><b>Nv.${t.at}</b> <strong>${t.name}</strong> <span>${t.desc}</span></div>`).join('');
        return `<div class="comp-card ${state}" style="--c:${el.color}">
          <div class="comp-head"><span class="comp-icon">${icon(el.icon)}</span><div><div class="comp-title">${pw.name}${own ? ` <b>Nv.${own.level}</b>` : ''}</div><div class="comp-sub">${el.name} · ${KIND_NAMES[pw.kind]}</div></div></div>
          <div class="comp-desc">${pw.desc}</div>${traits}<div class="comp-stats">${stats}</div></div>`;
      }).join('');
    } else if (this.compendiumTab === 'evoluciones') {
      body.innerHTML = EVOLUTIONS.map((ev) => {
        const base = POWERS[ev.power], item = ITEMS[ev.item], res = POWERS[ev.result];
        const el = ELEMENTS[res.element];
        const own = p && p.powers.find((x) => x.def.id === ev.power);
        const done = p && p.powers.some((x) => x.def.id === ev.result);
        const hasItem = p && p.items.some((it) => it.id === ev.item);
        const state = done ? 'owned' : (own || hasItem) ? 'available' : '';
        return `<div class="comp-card ${state}" style="--c:${el.color}">
          <div class="comp-head"><span class="comp-icon">${icon(el.icon)}</span><div><div class="comp-title">${res.name}${done ? ` ${icon('✅')}` : ''}</div><div class="comp-sub">${KIND_NAMES[res.kind]} · ${el.name}</div></div></div>
          <div class="syn-req"><span class="syn-part ${own && own.level >= own.maxLevel ? 'ok' : ''}" style="--c:${el.color}">${icon(el.icon)} ${base.name} nivel máx.${own ? ` (${own.level}/${own.maxLevel})` : ''}</span><span class="syn-plus">+</span><span class="syn-part ${hasItem ? 'ok' : ''}" style="--c:${RARITIES[item.rarity].color}">${itemIcon(item)} ${item.name}</span></div>
          <div class="comp-desc">${res.desc}</div></div>`;
      }).join('');
    } else if (this.compendiumTab === 'objetos') {
      body.innerHTML = ITEM_SYNERGIES.map((sy) => {
        const active = p && p.itemSynergies.some((s) => s.id === sy.id);
        const parts = sy.items.map((id) => { const it = ITEMS[id]; const has = p && p.items.some((x) => x.id === id); return `<span class="syn-part ${has ? 'ok' : ''}" style="--c:${RARITIES[it.rarity].color}">${itemIcon(it)} ${it.name}</span>`; }).join('<span class="syn-plus">+</span>');
        return `<div class="comp-card ${active ? 'owned' : ''}" style="--c:#80cbc4">
          <div class="comp-head"><span class="comp-icon">${icon('🧩')}</span><div><div class="comp-title">${sy.name}${active ? ` ${icon('✅')}` : ''}</div><div class="comp-sub">Sinergia de ítems</div></div></div>
          <div class="syn-req">${parts}</div><div class="comp-desc">${sy.desc}</div></div>`;
      }).join('');
    } else {
      body.innerHTML = SYNERGIES.map((syn) => {
        const pw = POWERS[syn.grants], st = synergyProgress(p, syn), t = pw.traits && pw.traits[0];
        const parts = st.have.map(({ el: id, level }) => {
          const el = ELEMENTS[id];
          return `<span class="syn-part ${level >= st.need ? 'ok' : ''}" style="--c:${el.color}">${icon(el.icon)} ${el.name}${p ? ` ${level}/${st.need}` : ` Nv.${st.need}`}</span>`;
        }).join('<span class="syn-plus">+</span>');
        const trait = t ? `<div class="comp-trait ${st.up ? 'on' : ''}"><b>Todos a Nv.${syn.upLevel}</b> <strong>${t.name}</strong> <span>${t.desc}</span></div>` : '';
        return `<div class="comp-card ${st.pw ? 'owned' : ''}" style="--c:${ELEMENTS[pw.element].color}">
          <div class="comp-head"><span class="comp-icon">${icon(ELEMENTS[pw.element].icon)}</span><div><div class="comp-title">${syn.name}${st.pw ? ` ${icon('✅')}` : ''}</div><div class="comp-sub">Otorga: ${pw.name} (${KIND_NAMES[pw.kind]})</div></div></div>
          <div class="syn-req">${parts}</div><div class="comp-desc">${pw.desc}</div>${trait}</div>`;
      }).join('');
    }
  }

  showHud() {
    this.hideOverlays();
    this.$('hud').classList.remove('hidden');
    this.slotSignature = '';
    if (this.hudEls) this.hudEls.last = {};
    this.$('cine').classList.add('hidden');
  }

  // Barras de cine cuando aparece un jefe.
  bossIntro() {
    const c = this.$('cine');
    c.classList.add('hidden');
    void c.offsetWidth; // reinicia la animación
    c.classList.remove('hidden');
    clearTimeout(this.cineTimer);
    this.cineTimer = setTimeout(() => c.classList.add('hidden'), 2900);
  }

  // ─── HUD ───
  updateHud(game) {
    const p = game.player;
    // solo se toca el DOM cuando el valor cambió (antes se reescribía todo en cada cuadro)
    const h = this.hudEls || (this.hudEls = (() => {
      const hud = this.$('hud'), hp = hud.querySelector('.bar.hp'), xp = hud.querySelector('.bar.xp');
      return { hp, hpFill: hp.querySelector('.fill'), hpGhost: hp.querySelector('.ghost'), hpLabel: hp.querySelector('.label'), xp, xpFill: xp.querySelector('.fill'), xpLabel: xp.querySelector('.label'), timer: this.$('timer'), stats: this.$('stats'), last: {} };
    })());
    const set = (key, value, apply) => { if (h.last[key] !== value) { h.last[key] = value; apply(value); } };
    const hpPct = Math.max(0, Math.min(100, (p.hp / p.stats.maxHp) * 100));
    set('hpW', hpPct.toFixed(1), (v) => { h.hpFill.style.width = `${v}%`; if (h.hpGhost) h.hpGhost.style.width = `${v}%`; });
    set('hpT', `${Math.ceil(p.hp)} / ${Math.round(p.stats.maxHp)}`, (v) => { h.hpLabel.textContent = v; });
    set('hpLow', hpPct < 25 && game.state !== 'dying', (v) => h.hp.classList.toggle('low', v));
    set('xpW', ((p.xp / p.xpNext) * 100).toFixed(1), (v) => { h.xpFill.style.width = `${v}%`; });
    set('xpT', `Nivel ${p.level} · ${Math.floor(p.xp)} / ${p.xpNext} XP`, (v) => { h.xpLabel.textContent = v; });
    set('lvl', p.level, (v) => { if (v > 1) { h.xp.classList.remove('gain'); void h.xp.offsetWidth; h.xp.classList.add('gain'); } });
    set('time', fmtTime(game.time), (v) => { h.timer.textContent = v; });
    set('min', Math.floor(game.time / 60), (v) => { if (v > 0) { h.timer.classList.remove('tick'); void h.timer.offsetWidth; h.timer.classList.add('tick'); } });
    set('stats', `<span>${icon('☠️', 'calavera')} ${p.kills}</span><span>${icon('🪙')} ${p.gold}</span><span>${icon('👾')} ${game.enemies.length}</span>${game.settings.showFps ? `<span>${game.fps} fps</span>` : ''}`, (v) => { h.stats.innerHTML = v; });

    const sig = p.powers.map((x) => x.def.id + x.level).join() + '|' + p.items.map((x) => x.id + x.level).join() + '|' + p.evolved.map((x) => x.def.id + x.level).join() + '|' + [...p.elements].join();
    if (sig !== this.slotSignature) {
      this.slotSignature = sig;
      this.$('element-slots').innerHTML = [...p.elements].map((id) => {
        const el = ELEMENTS[id];
        return `<div class="slot small" style="--c:${el.color}" title="${el.name}">${icon(el.icon)}</div>`;
      }).join('') + `<div class="slot small empty" title="Elementos">${p.elements.size}/${CONFIG.player.maxElements}</div>`;
      this.$('power-slots').innerHTML = p.powers.map((pw) =>
        `<div class="slot" style="--c:${pw.element.color}" title="${pw.def.name} Nv.${pw.level}">${icon(pw.element.icon)}<span class="lvl">${pw.level}</span></div>`).join('');
      this.$('item-slots').innerHTML = p.items.map((it) => {
        const d = ITEMS[it.id], r = RARITIES[d.rarity];
        return `<div class="slot" style="--c:${r.color}" title="${d.name} Nv.${it.level}">${itemIcon(d)}<span class="lvl">${it.level}</span></div>`;
      }).join('');
      this.$('synergy-slots').innerHTML = p.evolved.map((pw) =>
        `<div class="slot synergy${pw.level > 1 ? ' up' : ''}" style="--c:${pw.color}">${icon(pw.element.icon)} ${pw.def.name}</div>`).join('');
    }

    // evento activo
    const eb = this.$('event-badge');
    if (game.event) {
      const ev = game.event;
      set('ev', `<span class="ev-icon">${icon(ev.def.icon)}</span><span class="ev-name">${ev.id === 'oleada' ? `Oleada de ${ev.data.name}` : ev.def.name}</span><span class="ev-time">${Math.ceil(ev.dur - ev.t)}s</span>`, (v) => {
        eb.classList.remove('hidden');
        eb.style.setProperty('--c', ev.def.color);
        eb.innerHTML = v;
      });
    } else set('ev', '', () => eb.classList.add('hidden'));
    // misión en curso
    const mb = this.$('mission');
    set('msOn', !!game.mission, (v) => mb.classList.toggle('hidden', !v));
    if (game.mission) {
      const m = game.mission, v = missionValue(game, m);
      set('ms', m.kind, () => { mb.style.setProperty('--c', m.color); mb.querySelector('.ms-name').textContent = m.name; });
      set('msV', `${m.desc}: ${Math.floor(v)}/${m.goal}`, (t) => { mb.querySelector('.ms-desc').textContent = t; mb.querySelector('.ms-bar i').style.width = `${(v / m.goal) * 100}%`; });
      set('msT', `${Math.max(0, Math.ceil(m.dur - m.t))}s`, (t) => { mb.querySelector('.ms-time').textContent = t; });
    }
    // habilidad activa
    const sk = this.$('skill-hud');
    if (p.skill) {
      sk.classList.remove('hidden');
      const k = p.skillCd / p.skill.cd;
      sk.style.setProperty('--cd', `${Math.round(k * 100)}%`);
      sk.classList.toggle('ready', p.skillCd <= 0);
      sk.querySelector('.sk-icon').innerHTML = icon(p.skill.icon, p.skill.id);
      sk.querySelector('.sk-name').textContent = p.skillCd > 0 ? `${p.skillCd.toFixed(1)}s` : p.skill.name;
      // en táctil, el botón de habilidad muestra el ícono de la clase y cuánto falta
      const tb = this.$('touch-skill');
      set('tsk', p.skill.id, () => { tb.innerHTML = icon(p.skill.icon, p.skill.id) + '<span></span>'; });
      set('tcd', p.skillCd > 0 ? Math.ceil(p.skillCd) : '', (v) => { tb.classList.toggle('waiting', v !== ''); tb.querySelector('span').textContent = v; });
      tb.style.setProperty('--cd', `${Math.round(k * 100)}%`);
    }

    const bb = this.$('boss-bar');
    if (game.boss && !game.boss.dead) {
      bb.classList.remove('hidden');
      const others = game.aliveBosses.length - 1;
      const tag = game.boss.enraged ? ' · FURIA' : game.boss.phase2 ? ' · fase 2' : '';
      bb.querySelector('.name').textContent = `${game.boss.name}${tag}${others > 0 ? `  (+${others} jefe${others > 1 ? 's' : ''})` : ''}`;
      bb.classList.toggle('enraged', !!(game.boss.enraged || game.boss.phase2));
      bb.querySelector('.fill').style.width = `${Math.max(0, (game.boss.hp / game.boss.maxHp) * 100)}%`;
    } else bb.classList.add('hidden');
  }

  announce(text, color = '#efe7fa', dur = 2.5, emoji = '') {
    const a = this.$('announce');
    a.textContent = text; a.style.color = color;
    if (emoji) a.insertAdjacentHTML('afterbegin', `${icon(emoji)} `);
    const len = tr(text).length;
    a.style.fontSize = `calc(${len > 22 ? 26 : len > 14 ? 34 : 42}px * var(--fs, 1))`;
    a.classList.remove('show');
    void a.offsetWidth; // reinicia la animación
    a.classList.add('show');
    clearTimeout(this.announceTimer);
    this.announceTimer = setTimeout(() => a.classList.remove('show'), dur * 1000);
  }

  // ─── Cartas ───
  cardHtml(opt, clickable = true, i = 0) {
    const cls = `card${clickable ? '' : ' static'}`;
    const style = (c) => `style="--c:${c}; animation-delay:${i * 70}ms"`;
    if (opt.type === 'power') {
      const d = POWERS[opt.id], el = ELEMENTS[d.element];
      const body = opt.isNew ? d.desc : newTraitHtml(d, opt.level) + synergyHtml(this.game, d.id, opt.level) + levelDiffHtml(d, opt.level);
      const ev = evolutionOf(d.id);
      const evoTag = ev ? ` · evoluciona con ${itemIcon(ITEMS[ev.item])} ${ITEMS[ev.item].name}` : '';
      return `<div class="${cls}" ${style(el.color)}>
        <div class="card-head"><div class="card-icon">${icon(el.icon)}</div><div><div class="card-title">${d.name}</div><div class="card-sub">${el.name} · ${opt.isNew ? 'Nuevo poder' : `Nivel ${opt.level}`}</div></div></div>
        <div class="card-desc">${body}</div>
        <div class="card-tag">${KIND_NAMES[d.kind] || d.kind} · máx. nivel ${d.maxLevel || 8}${evoTag}</div></div>`;
    }
    if (opt.type === 'element') {
      const el = ELEMENTS[opt.id];
      const list = powersOfElement(opt.id).map((p) => p.name).join(', ');
      return `<div class="${cls} element" ${style(el.color)}>
        <div class="card-head"><div class="card-icon">${icon(el.icon)}</div><div><div class="card-title">${el.name}</div><div class="card-sub">${el.parent ? `Subcontrol de ${ELEMENTS[el.parent].name}` : 'Nuevo elemento'}</div></div></div>
        <div class="card-desc">${el.desc}<br><br>Desbloquea: ${list}.</div>
        <div class="card-tag">Elementos: ${this.game.player.elements.size}/${CONFIG.player.maxElements}</div></div>`;
    }
    if (opt.type === 'stat') {
      const b = BOOSTS[opt.id];
      const times = this.game.player.boosts[opt.id] || 0;
      return `<div class="${cls} stat" ${style('#80cbc4')}>
        <div class="card-head"><div class="card-icon">${icon(b.icon)}</div><div><div class="card-title">${b.name}</div><div class="card-sub">Aumento de stats${times ? ` · elegido ${times}×` : ''}</div></div></div>
        <div class="card-desc">${b.desc}</div>
        <div class="card-tag">Permanente durante la partida · no ocupa slot</div></div>`;
    }
    if (opt.type === 'item') {
      const d = ITEMS[opt.id], r = RARITIES[d.rarity];
      return `<div class="${cls} rarity-${d.rarity}" ${style(r.color)}>
        <div class="card-head"><div class="card-icon">${itemIcon(d)}</div><div><div class="card-title">${d.name}</div><div class="card-sub">${r.name} · ${opt.isNew ? 'Nuevo ítem' : `Nivel ${opt.level}`}</div></div></div>
        <div class="card-desc">${d.desc(opt.level)}</div>
        <div class="card-tag">${d.category === 'power' ? 'Modificador de poderes' : 'Ítem de personaje'} · máx. nivel ${d.maxLevel}</div></div>`;
    }
    if (opt.type === 'gold') {
      return `<div class="${cls}" ${style('#ffd54f')}><div class="card-head"><div class="card-icon">${icon('🪙')}</div><div><div class="card-title">Oro</div><div class="card-sub">Bonificación</div></div></div><div class="card-desc">+${opt.amount} de oro${opt.extra ? ' y vida completa' : ''}.</div></div>`;
    }
    return `<div class="${cls}" ${style('#ef5350')}><div class="card-head"><div class="card-icon">${icon('❤️')}</div><div><div class="card-title">Curación</div><div class="card-sub">Bonificación</div></div></div><div class="card-desc">Recuperás el 30% de tu vida máxima.</div></div>`;
  }

  // Dibuja las cartas y maneja los clics. En modo desterrar, el clic saca la carta en vez de elegirla.
  dealCards(boxId, options, onPick, fresh = -1) {
    const box = this.$(boxId);
    this.deal = { boxId, options, onPick };
    box.innerHTML = options.map((o, i) => this.cardHtml(o, true, fresh < 0 ? i : 0)).join('');
    const openedAt = performance.now();
    [...box.children].forEach((el, i) => {
      if (fresh >= 0 && i !== fresh) el.style.animation = 'none';
      // un clic apurado justo al aparecer las cartas no cuenta (evita elegir sin querer)
      el.onclick = () => {
        if (performance.now() - openedAt < 300) return;
        if (this.banishing) {
          const next = this.game.banish(i);
          if (next === false) return;
          this.banishing = false;
          this.dealCards(boxId, options, onPick, next ? i : options.length);
          this.refreshBanish();
          return;
        }
        this.game.audio.play('select'); onPick(options[i]);
      };
      el.onmouseenter = () => this.game.audio.play('hover');
    });
    this.refreshBanish();
  }

  kbd(action) { return `<kbd>${keyName(this.game.save.data.keys[action])}</kbd>`; }

  toggleBanish() {
    if (this.chestOpening) return;
    if (this.game.player.banishesLeft <= 0) { this.game.audio.play('denied'); return; }
    this.banishing = !this.banishing;
    this.refreshBanish();
  }
  refreshBanish() {
    const left = this.game.player.banishesLeft;
    if (left <= 0) this.banishing = false;
    for (const id of ['btn-banish', 'btn-banish-chest']) {
      const b = this.$(id);
      b.innerHTML = this.banishing ? 'Elegí la carta a desterrar' : `Desterrar ${this.kbd('banish')} (${left})`;
      b.disabled = left <= 0;
      b.classList.toggle('danger', !!this.banishing);
    }
    for (const id of ['levelup-cards', 'chest-rewards']) this.$(id).classList.toggle('banishing', !!this.banishing);
  }

  showLevelUp(level, options, onPick) {
    this.banishing = false;
    const p = this.game.player;
    this.$('levelup-title').textContent = `¡Nivel ${level}!`;
    // la primera vez se explica acá mismo cómo elegir
    const first = tipPending(this.game, 'cartas');
    this.$('levelup-sub').innerHTML = !first ? 'Elegí una mejora' : this.game.input.isTouchDevice ? 'Tocá una carta para quedarte con esa mejora' : 'Elegí una mejora con un clic o con <kbd>1</kbd><kbd>2</kbd><kbd>3</kbd>';
    this.$('levelup-sub').classList.toggle('tip-line', first);
    this.dealCards('levelup-cards', options, (o) => { markTip(this.game, 'cartas'); onPick(o); });
    const rr = this.$('btn-reroll');
    rr.innerHTML = `Reroll ${this.kbd('reroll')} (${p.rerollsLeft})`;
    rr.disabled = p.rerollsLeft <= 0;
    this.$('btn-skip').innerHTML = `Saltar ${this.kbd('skip')} (+${CONFIG.player.skipGold} oro)`;
    this.showOnly('levelup');
  }

  showWell(items, onPick) {
    const box = this.$('well-items');
    const full = Object.keys(this.game.save.data.stash).length >= CONFIG.stash.max;
    this.$('well-note').textContent = full ? `El pozo está lleno (${CONFIG.stash.max}): si guardás uno nuevo, se pierde el más viejo.` : '';
    box.innerHTML = items.map((it) => {
      const d = ITEMS[it.id], r = RARITIES[d.rarity];
      return `<div class="card mini rarity-${d.rarity}" style="--c:${r.color}"><div class="card-head"><div class="card-icon">${itemIcon(d)}</div><div><div class="card-title">${d.name}</div><div class="card-sub">Nivel ${it.level} · recuperarlo cuesta ${this.game.stashCost(it.id)}</div></div></div></div>`;
    }).join('');
    const openedAt = performance.now();
    [...box.children].forEach((el, i) => { el.onclick = () => { if (performance.now() - openedAt > 300) onPick(i); }; el.onmouseenter = () => this.game.audio.play('hover'); });
    this.showOnly('well');
  }

  showChest(rarity, options, bonus, onPick) {
    const title = (r) => { this.$('chest-title').innerHTML = getLang() === 'en' ? `<span style="color:${r.color}">${r.name}</span> chest` : `Cofre <span style="color:${r.color}">${r.name}</span>`; panel.style.setProperty('--c', r.color); };
    const panel = this.$('chest').querySelector('.panel');
    const extra = bonus ? ` · Además: ${bonus.heal ? 'vida completa y ' : ''}+${bonus.gold} de oro` : '';
    this.$('chest-sub').textContent = `Elegí un ítem${extra}`;
    this.banishing = false;
    this.$('chest-rewards').innerHTML = '';
    const reveal = () => { // aparecen las cartas; desde acá vuelve a contar el tiempo contra clics apurados
      panel.classList.remove('opening');
      this.game.overlayT = 0;
      this.dealCards('chest-rewards', options, onPick);
    };
    this.showOnly('chest');
    const anim = this.game.settings.chestAnim;
    this.$('chest-stage').classList.toggle('hidden', !anim);
    this.opening = null;
    if (!anim) { title(RARITIES[rarity]); reveal(); return; }
    panel.classList.add('opening');
    this.opening = new ChestOpening(this.game, this.$('chest-stage'), rarity, title, reveal);
    // un toque durante la animación la adelanta
    panel.onclick = () => this.skipChestAnim();
  }
  get chestOpening() { return !!this.opening && !this.opening.opened; }
  skipChestAnim() { if (this.chestOpening && this.opening.t > 0.25) this.opening.open(); }

  showPause(game) {
    const p = game.player;
    const s = p.stats;
    const powers = p.powers.map((pw) => `${icon(pw.element.icon)} ${pw.def.name} <b>Nv.${pw.level}</b> <span class="muted">(${fmtNum(Math.round(pw.stats.damage))} daño)</span>`).join('<br>') || '—';
    const items = p.items.map((it) => `${itemIcon(ITEMS[it.id])} ${ITEMS[it.id].name} <b>Nv.${it.level}</b>`).join('<br>') || '—';
    const boosts = Object.entries(p.boosts).map(([id, n]) => `${icon(BOOSTS[id].icon)} ${BOOSTS[id].name} <b>×${n}</b>`).join(', ') || '—';
    const elements = [...p.elements].map((id) => `${icon(ELEMENTS[id].icon)} ${ELEMENTS[id].name}`).join(', ');
    const evolved = p.evolved.map((pw) => {
      const { up, need, have } = synergyProgress(p, SYNERGIES.find((x) => x.grants === pw.def.id));
      return `${icon(pw.element.icon)} ${pw.def.name} ` + (up ? `<b>${pw.def.traits[0].name}</b>` : `<span class="muted">mejora con ${have.map((h) => `${icon(ELEMENTS[h.el].icon)} ${h.level}/${need}`).join(' ')}</span>`);
    }).join('<br>') || '—';
    const bless = Object.entries(p.blessings).map(([id, n]) => `${icon(ELEMENTS[id].icon)} ${ELEMENTS[id].name} <b>×${n}</b>`).join(', ') || '—';
    const itemSyn = p.itemSynergies.map((s) => `${icon('🧩')} ${s.name}`).join(', ') || '—';
    const skill = p.skill ? `${icon(p.skill.icon, p.skill.id)} ${p.skill.name} <span class="muted">(${keyName(this.game.save.data.keys.skill)}, ${p.skill.cd}s)</span>` : '—';
    const stats = `Daño ${pct(s.damageMult)} · Área ${pct(s.areaMult)} · Recarga ${pct(s.cooldownMult)} · Velocidad ${pct(s.speedMult)}<br>` +
      `Armadura ${s.armor} · Regen ${s.regen.toFixed(1)}/s · Suerte ${pct(s.luck, true)} · XP ${pct(s.xpMult)} · Maldición ${pct(s.curse, true)}<br>` +
      `Robo de vida ${pct(s.lifesteal, true)} · Revives ${s.revives - p.revivesUsed} · Rerolls ${p.rerollsLeft} · Destierros ${p.banishesLeft}`;
    this.$('pause-summary').innerHTML =
      `<div class="cols"><div><b>Elementos</b><br>${elements}<br><br><b>Habilidad</b><br>${skill}<br><br><b>Poderes</b><br>${powers}<br><br><b>Sinergias activas</b><br>${evolved}</div>` +
      `<div><b>Ítems</b><br>${items}<br><br><b>Sinergias de ítems</b><br>${itemSyn}<br><br><b>Bendiciones de altares</b><br>${bless}<br><br><b>Aumentos de stats</b><br>${boosts}<br><br><b>Estadísticas</b><br>${stats}</div></div>`;
    this.showOnly('pause');
  }

  showGameOver(stats, damageByPower, records = [], won = false, rewards = []) {
    const title = this.$('gameover').querySelector('h2');
    title.textContent = won ? '¡Victoria!' : 'Has caído';
    title.classList.toggle('danger', !won);
    title.classList.toggle('glow-title', won);
    if (won) records = [`Venciste al jefe final · +${stats.bonus} de oro`, ...records];
    const rows = Object.entries(damageByPower).sort((a, b) => b[1] - a[1]).slice(0, 8).map(([id, dmg]) => {
      const d = POWERS[id];
      const name = d ? `${icon(ELEMENTS[d.element].icon)} ${d.name}` : id === 'quemadura' ? `${icon('🔥')} Quemaduras` : id === 'veneno' ? `${icon('☠️')} Veneno` : id === 'habilidad' ? `${icon('✨')} Habilidad de clase` : id === 'meteoros' ? `${icon('☄️')} Meteoros` : id;
      return `<div class="dmg-row"><span>${name}</span><span>${Math.round(dmg).toLocaleString(locale())}</span></div>`;
    }).join('') || '—';
    this.$('gameover-stats').innerHTML =
      (records.length ? `<div class="record">${icon('🏆')} ${records.join(' · ')}</div>` : '') +
      `<div class="go-grid"><div><span>Tiempo</span><b>${fmtTime(stats.time)}</b></div><div><span>Nivel</span><b>${stats.level}</b></div><div><span>Bajas</span><b>${stats.kills}</b></div><div><span>Jefes</span><b>${stats.bosses}</b></div><div><span>Oro</span><b style="color:#ffd54f">${stats.gold}</b></div></div>` +
      (rewards.length ? `<div class="rewards"><b>Desbloqueaste</b>${rewards.map((r) => `<span>${r}</span>`).join('')}</div>` : '') +
      `<br><b>Daño por poder</b>${rows}`;
    this.$('btn-endless').classList.toggle('hidden', !won);
    this.showOnly('gameover');
  }
}

// Lo que abre un logro, en palabras.
export function rewardText(a) {
  const r = a.reward;
  return r.class ? `Clase ${CLASSES[r.class].name}` : r.map ? `Mapa ${MAPS.find((m) => m.id === r.map).name}` : r.text;
}

function pct(v, add = false) { return `${Math.round((add ? v : v - 1) * 100)}%`.replace(/^(\d)/, '+$1'); }

// Características del poder que se estrenan justo en ese nivel.
const newTraitHtml = (def, level) => (def.traits || []).filter((t) => t.at === level)
  .map((t) => `<div class="card-new"><b>Nuevo</b><strong>${t.name}</strong><span>${t.desc}</span></div>`).join('');

// Sinergias que se activan o mejoran si elegís esta carta.
const synergyHtml = (game, id, level) => synergyChanges(game, id, level).map(({ syn, up }) => {
  const pw = POWERS[syn.grants];
  return `<div class="card-new syn"><b>${up ? 'Sinergia mejorada' : 'Sinergia'}</b><strong>${syn.name}</strong><span>${up ? pw.traits[0].desc : pw.desc}</span></div>`;
}).join('');

// Describe qué cambia entre el nivel anterior y el nuevo.
function levelDiffHtml(def, level) {
  const a = computeStats(def, level - 1), b = computeStats(def, level);
  const rows = [];
  for (const k in b) {
    if (typeof b[k] !== 'number' || a[k] === b[k]) continue;
    rows.push(`<li>${STAT_NAMES[k] || k}: ${fmtNum(a[k])} → <b>${fmtNum(b[k])}</b></li>`);
  }
  return rows.length ? `<ul>${rows.join('')}</ul>` : 'Mejora general.';
}
