// Persistencia simple en localStorage: progreso, ajustes, estadísticas y logros.
import { DEFAULT_KEYS } from './keys.js';

const KEY = 'elementSurvival.save';
const APP = 'element-survival';

const DEFAULT_SETTINGS = {
  master: 0.8, music: 0.4, sfx: 0.8, damageNumbers: true, screenShake: true, hitStop: true, showFps: false, chestAnim: true, pixel: false, lighting: true, bloom: true,
  tips: true, lang: '', fxOpacity: 1, textScale: 1, enemyHp: 1, enemyDmg: 1, enemySpeed: 1,
};

const defaults = () => ({
  gold: 0, bestTime: 0, runs: 0, totalKills: 0, bestLevel: 0, bossesKilled: 0, wins: 0, totalTime: 0,
  upgrades: {},
  skins: {}, skinOn: {},     // aspectos comprados { 'poder-aspecto': 1 } y el que lleva cada poder { poder: aspecto }
  killsByEnemy: {}, bestTimeByClass: {}, synergiesSeen: {}, evolutionsSeen: {}, achievements: {}, bossKillsByType: {},
  settings: { ...DEFAULT_SETTINGS },
  keys: { ...DEFAULT_KEYS },
  lastClass: 'fuego', lastMap: 'pradera', lastStarter: {},
  stash: {}, lastStash: '',  // ítems guardados en el pozo { id: fecha } y el elegido para empezar
  tips: {},                  // avisos de la primera partida ya mostrados { id: 1 }
  unlockAll: false,          // partidas guardadas antes de los desbloqueos: se quedan con todo abierto
  maxDifficulty: 0, lastDifficulty: 0, lastMode: 'normal', winsByDifficulty: {},
});

// Un valor guardado solo se acepta si es del mismo tipo que el de fábrica. Los nombres y textos se
// limitan a identificadores simples: una partida importada puede venir de cualquier lado.
const okId = (s) => typeof s === 'string' && /^[\w-]{0,40}$/.test(s);
const okValue = (v) => (typeof v === 'number' ? Number.isFinite(v) && v >= 0 : typeof v === 'boolean' || okId(v));
function merge(data, saved) {
  if (!saved || typeof saved !== 'object') return data;
  if (saved.tips === undefined && saved.runs > 0) data.settings.tips = false; // quien ya venía jugando no los necesita
  if (saved.unlockAll === undefined && saved.runs > 0) { data.unlockAll = true; if (saved.wins > 0) data.maxDifficulty = 1; }
  for (const k in data) {
    const v = saved[k], d = data[k];
    if (v === undefined || v === null) continue;
    if (typeof d === 'object' && d !== null) {
      if (typeof v !== 'object') continue;
      for (const id of Object.keys(v)) {
        if (!okId(id) || !okValue(v[id]) || (id in d && typeof d[id] !== typeof v[id])) continue;
        d[id] = v[id];
      }
    } else if (typeof v === typeof d && okValue(v)) data[k] = v;
  }
  return data;
}

export class Save {
  constructor() {
    this.data = defaults();
    try {
      const raw = localStorage.getItem(KEY);
      if (raw) merge(this.data, JSON.parse(raw));
    } catch (_) { /* almacenamiento no disponible */ }
  }

  write() {
    try { localStorage.setItem(KEY, JSON.stringify(this.data)); } catch (_) { /* ignorar */ }
  }

  export() { return JSON.stringify({ app: APP, version: 1, data: this.data }, null, 1); }

  // Lee una partida exportada. Devuelve los datos ya revisados, o null si el archivo no sirve.
  parse(text) {
    try {
      const o = JSON.parse(text);
      if (!o || o.app !== APP || !o.data || typeof o.data !== 'object') return null;
      return merge(defaults(), o.data);
    } catch (_) { return null; }
  }
  reset() { return this.replace(defaults()); }
  replace(data) {
    try { localStorage.setItem(KEY, JSON.stringify(data)); return true; } catch (_) { return false; }
  }

  // En una partida que siguió después de ganar, `time`, `gold`, `kills` y `bosses` son solo lo nuevo;
  // `total` es el tiempo completo, para los récords.
  endRun({ time, total = time, gold, kills, level, bosses, cls, won, difficulty = 0, continued = false }) {
    const d = this.data;
    if (!continued) d.runs++; // seguir sin fin después de ganar es la misma partida
    d.gold += gold;
    d.totalKills += kills;
    d.bossesKilled += bosses;
    d.totalTime += time;
    time = total;
    if (won) {
      d.wins++;
      d.winsByDifficulty[difficulty] = (d.winsByDifficulty[difficulty] || 0) + 1;
      d.maxDifficulty = Math.max(d.maxDifficulty, Math.min(4, difficulty + 1));
    }
    if (time > d.bestTime) d.bestTime = time;
    if (level > d.bestLevel) d.bestLevel = level;
    if (cls && time > (d.bestTimeByClass[cls] || 0)) d.bestTimeByClass[cls] = time;
    this.write();
  }
}
