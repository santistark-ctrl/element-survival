import { SYNERGIES } from './data/synergies.js';
import { EVOLUTIONS } from './data/evolutions.js';
import { POWERS } from './data/powers.js';
import { PowerInstance } from './powers.js';

// Nivel con que un poder cuenta para las sinergias: un definitivo salió de un poder al máximo y vale como tal.
export const rankOf = (pw) => (pw.def.evolved ? pw.maxLevel : pw.level);
const bestRank = (p, el) => p.powers.reduce((m, pw) => (pw.def.element === el ? Math.max(m, rankOf(pw)) : m), 0);
// 0: falta algún elemento · 1: activa · 2: mejorada. La etapa es también el nivel de su poder.
const stageOf = (syn, rank) => { const m = Math.min(...syn.elements.map(rank)); return m >= syn.upLevel ? 2 : m >= syn.minLevel ? 1 : 0; };

// Revisa qué sinergias se activan o mejoran con los poderes que tenés. Devuelve [{ syn, up }].
export function checkSynergies(game) {
  const p = game.player, news = [];
  for (const syn of SYNERGIES) {
    const stage = stageOf(syn, (el) => bestRank(p, el));
    if (!stage) continue;
    let pw = p.evolved.find((e) => e.def.id === syn.grants);
    if (!pw) {
      pw = p.addEvolved(syn.grants);
      game.activeSynergies.push(syn);
      if (syn.elements.length >= 3) game.tripleSynergies++;
      const seen = game.save.data.synergiesSeen;
      if (seen) seen[syn.id] = true;
      news.push({ syn, up: false });
    }
    if (stage > pw.level) { pw.level = stage; pw.recompute(); news.push({ syn, up: true }); }
  }
  return news;
}

// Qué sinergias activaría o mejoraría tener el poder `id` en `level` (para avisarlo en la carta).
export function synergyChanges(game, id, level) {
  const p = game.player, el = POWERS[id].element, now = (e) => bestRank(p, e), then = (e) => (e === el ? Math.max(now(e), level) : now(e));
  return SYNERGIES.filter((syn) => syn.elements.includes(el) && stageOf(syn, then) > stageOf(syn, now)).map((syn) => ({ syn, up: stageOf(syn, then) === 2 }));
}

// Evoluciones finales: poder al máximo + ítem -> versión definitiva en el mismo slot.
export function checkEvolutions(game) {
  const p = game.player;
  const out = [];
  for (const ev of EVOLUTIONS) {
    const idx = p.powers.findIndex((pw) => pw.def.id === ev.power);
    if (idx < 0) continue;
    const pw = p.powers[idx];
    if (pw.level < pw.maxLevel) continue;
    if (!p.items.some((it) => it.id === ev.item)) continue;
    const np = new PowerInstance(game, POWERS[ev.result], 1);
    p.powers[idx] = np;
    p.evolvedFrom.add(ev.power);
    p.evolutionsDone++;
    const seen = game.save.data.evolutionsSeen;
    if (seen) seen[ev.result] = true;
    out.push({ from: pw.def, to: np.def });
  }
  return out;
}

// Progreso de una sinergia (para pausa y compendio): su poder si ya la tenés y cuánto falta para el paso siguiente.
export function synergyProgress(p, syn) {
  const pw = p ? p.evolved.find((e) => e.def.id === syn.grants) : null, need = pw ? syn.upLevel : syn.minLevel;
  return { pw, up: !!pw && pw.level > 1, need, have: syn.elements.map((el) => ({ el, level: p ? bestRank(p, el) : 0 })) };
}
