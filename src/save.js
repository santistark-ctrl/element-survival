// Persistencia simple en localStorage: progreso, ajustes, estadísticas y logros.
import { DEFAULT_KEYS } from './keys.js';

const KEY = 'elementSurvival.save';
const APP = 'element-survival';

const DEFAULT_SETTINGS = {
  master: 0.8, music: 0.4, sfx: 0.8, damageNumbers: true, screenShake: true, showFps: false, pixel: false, lighting: true, bloom: true,
  fxOpacity: 1, textScale: 1, enemyHp: 1, enemyDmg: 1, enemySpeed: 1,
};

const defaults = () => ({
  gold: 0, bestTime: 0, runs: 0, totalKills: 0, bestLevel: 0, bossesKilled: 0, wins: 0, totalTime: 0,
  upgrades: {},
  killsByEnemy: {}, bestTimeByClass: {}, synergiesSeen: {}, evolutionsSeen: {}, achievements: {}, bossKillsByType: {},
  settings: { ...DEFAULT_SETTINGS },
  keys: { ...DEFAULT_KEYS },
  lastClass: 'fuego', lastMap: 'pradera', lastStarter: {},
});

// Un valor guardado solo se acepta si es del mismo tipo que el de fábrica. Los nombres y textos se
// limitan a identificadores simples: una partida importada puede venir de cualquier lado.
const okId = (s) => typeof s === 'string' && /^[\w-]{0,40}$/.test(s);
const okValue = (v) => (typeof v === 'number' ? Number.isFinite(v) && v >= 0 : typeof v === 'boolean' || okId(v));
function merge(data, saved) {
  if (!saved || typeof saved !== 'object') return data;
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
  replace(data) {
    try { localStorage.setItem(KEY, JSON.stringify(data)); return true; } catch (_) { return false; }
  }

  endRun({ time, gold, kills, level, bosses, cls, won }) {
    const d = this.data;
    d.runs++;
    d.gold += gold;
    d.totalKills += kills;
    d.bossesKilled += bosses;
    d.totalTime += time;
    if (won) d.wins++;
    if (time > d.bestTime) d.bestTime = time;
    if (level > d.bestLevel) d.bestLevel = level;
    if (cls && time > (d.bestTimeByClass[cls] || 0)) d.bestTimeByClass[cls] = time;
    this.write();
  }
}
