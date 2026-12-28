// Campo de pruebas. Solo va en el link de prueba (lo agrega tools/prueba/armar.sh), no en el juego.
// Muestra todos los poderes sin jugar una partida entera: personaje invencible, enemigos sin fin
// y botones para cambiar de elemento, de poder, de nivel y de enemigo.
import { PowerInstance } from './src/powers.js';
import { POWERS } from './src/data/powers.js';
import { ELEMENTS } from './src/data/elements.js';
import { ENEMY_TYPES } from './src/data/enemies.js';
import { evolutionOf } from './src/data/evolutions.js';
import { SYNERGIES } from './src/data/synergies.js';
import { Enemy } from './src/enemies.js';
import { icon } from './src/icons.js';

const ENEMIGOS = ['limo', 'murcielago', 'hongo'];
const VIVOS = 34;
// Cuánto aguantan según el nivel, para que se vean los golpes y también las muertes.
const VIDA = { 1: 1.5, 3: 2.2, 6: 4, 8: 8, evo: 24 }, VIDA_SIN = { 1: 5, 2: 8 };
const poderesDe = (el) => Object.values(POWERS).filter((p) => p.element === el && !p.evolved);
const evolucion = (id) => POWERS[evolutionOf(id)?.result];
const sinergia = () => sel.elemento === 'sinergias' && SYNERGIES.find((x) => x.grants === sel.poder);

const css = `
#muestra { position: absolute; top: calc(8px + env(safe-area-inset-top)); left: 50%; transform: translateX(-50%); z-index: 7; display: flex; flex-wrap: wrap; justify-content: center; gap: 6px 14px; width: max-content; max-width: min(860px, calc(100vw - 16px)); box-sizing: border-box; padding: 8px 10px; background: rgba(10,10,18,0.8); border: 1px solid #3a4054; border-radius: 12px; }
#muestra .fila { display: flex; flex-wrap: wrap; justify-content: center; gap: 5px; }
#muestra .chip { padding: 7px 10px; }
#muestra .chip .ico { --ico: 18px; }
#muestra .chip:disabled { opacity: 0.35; }
#muestra .solo { padding: 7px 8px; }
#muestra .solo.active { border-color: var(--c); }
#muestra .par { display: flex; gap: 1px; padding: 7px 7px; }
#mu-nota { flex-basis: 100%; margin: 0; text-align: center; font-size: calc(13px * var(--fs, 1)); line-height: 1.35; color: var(--muted); }
#mu-nota b { color: var(--c); }
.muestra .hud-top, .muestra #timer, .muestra #stats, .muestra #slots, .muestra #tip, .muestra #touch-pause { display: none !important; }
@media (max-width: 500px), (max-height: 480px) { #muestra { padding: 6px; gap: 5px 10px; } #muestra .chip { padding: 6px 8px; font-size: 12px; } #muestra .solo, #muestra .par { padding: 5px 6px; } #mu-nota { font-size: 12px; } }
@media (max-height: 480px) { #muestra { max-width: calc(100vw - 16px); } #muestra .chip { padding: 4px 7px; } #muestra .par { padding: 3px 5px; } #muestra .bicho { display: none; } }`;

const sel = { elemento: 'fuego', poder: 'bola_fuego', nivel: 3, enemigo: 'todos' };
let game, panel, copia, timer = 0, abierto = false, plegado = false;

function nota() {
  const d = POWERS[sel.poder], ev = evolucion(sel.poder), t = (d.traits || []).find((x) => x.at === sel.nivel), syn = sinergia();
  if (syn) {
    const con = syn.elements.map((id) => ELEMENTS[id].name).join(' + ');
    return sel.nivel === 1 ? `<b>${syn.name}</b> (${con} a nivel ${syn.minLevel}) ${d.desc}` : `<b>${syn.name}: ${t.name}</b> (${con} a nivel ${syn.upLevel}) ${t.desc}`;
  }
  if (sel.nivel === 'evo') return `<b>${ev.name}</b> ${ev.desc}`;
  if (t) return `<b>${t.name}</b> ${t.desc}`;
  return sel.nivel === 1 ? `<b>${d.name}</b> ${d.desc}` : '<b>Nivel máximo</b> Con las dos características y todo el daño.';
}

function dibujar() {
  const chip = (k, id, txt, clase = '', tit = '') => `<button class="chip ${clase} ${sel[k] === id ? 'active' : ''}" data-k="${k}" data-id="${id}"${tit && ` title="${tit}" aria-label="${tit}"`}>${txt}</button>`;
  const syn = sinergia();
  panel.style.setProperty('--c', ELEMENTS[POWERS[sel.poder].element].color);
  const plegar = `<button class="chip" data-k="plegar">${plegado ? 'Más' : 'Menos'}</button>`;
  panel.innerHTML = (plegado ? '' :
    `<div class="fila">${Object.entries(ELEMENTS).filter(([id]) => poderesDe(id).length).map(([id, e]) => chip('elemento', id, icon(e.icon), 'solo', e.name)).join('')}${chip('elemento', 'sinergias', 'Sinergias')}</div>` +
    `<div class="fila">${syn ? SYNERGIES.map((x) => chip('poder', x.grants, x.elements.map((id) => icon(ELEMENTS[id].icon)).join(''), 'par', x.name)).join('') : poderesDe(sel.elemento).map((p) => chip('poder', p.id, p.name)).join('')}</div>`) +
    `<div class="fila">${syn ? chip('nivel', 1, 'Activa') + chip('nivel', 2, 'Mejorada') : [1, 3, 6, 8].map((n) => chip('nivel', n, `Nivel ${n}`)).join('') + (evolucion(sel.poder) ? chip('nivel', 'evo', 'Evolución') : '<button class="chip" disabled title="Este poder no evoluciona solo">Evolución</button>')}</div>` +
    `<div class="fila">${plegado ? '' : chip('enemigo', 'todos', 'Todos', 'bicho') + ENEMIGOS.map((id) => chip('enemigo', id, ENEMY_TYPES[id].name, 'bicho')).join('')}${plegar}<button class="chip" data-k="salir">Salir</button></div>` +
    `<p id="mu-nota">${nota()}</p>`;
}

function poner(limpiar) {
  const evo = sel.nivel === 'evo', id = evo ? evolucion(sel.poder).id : sel.poder;
  for (const pw of game.player.powers) pw.stats.traits = {}; // lo que quedó en el aire del poder anterior ya no deja nada
  game.player.powers = [new PowerInstance(game, POWERS[id], evo ? 1 : sel.nivel)];
  game.projectiles = []; game.zones = [];
  if (limpiar) { game.enemies = []; game.enemyShots = []; llenar(true); }
}

function llenar(primera) {
  const p = game.player, tipos = sel.enemigo === 'todos' ? [...ENEMIGOS, 'limo', 'murcielago'] : [sel.enemigo], // menos hongos: con muchos, sus esporas tapan todo
    borde = Math.min(460, Math.max(game.cam.w, game.cam.h) / 2 + 40);
  for (let n = primera ? VIVOS : 3; n > 0 && game.enemies.length < VIVOS; n--) {
    const a = Math.random() * Math.PI * 2, r = primera ? 130 + Math.random() * 260 : borde;
    const e = new Enemy(game, tipos[Math.floor(Math.random() * tipos.length)], p.x + Math.cos(a) * r, p.y + Math.sin(a) * r);
    e.hp = e.maxHp *= (sinergia() ? VIDA_SIN : VIDA)[sel.nivel];
    game.enemies.push(e);
  }
}

function abrir() {
  if (abierto) cerrar();
  copia = JSON.stringify(game.save.data);
  game.startRun('fuego', 'pradera', { starter: 'bola_fuego' });
  abierto = true;
  // nada que no sea la muestra: ni jefes, ni eventos, ni cartas, ni logros
  game.mode = { ...game.mode, clock: 0 };
  game.nextEventAt = game.nextMissionAt = game.nextAltarAt = game.nextShrineAt = game.wellAt = 1e9;
  game.eliteTimer = game.specialTimer = game.heartTimer = 1e9; game.spawnAcc = -1e9;
  game.startLevelUp = () => { game.pendingLevelUps = 0; };
  game.checkAchievements = () => {};
  game.player.takeDamage = (d) => { for (const pw of game.player.powers) if (pw.on.hurt) pw.run('hurt', d); }; // no lastima, pero avisa (Erizo)
  // salir por cualquier camino devuelve el juego a la normalidad
  for (const f of ['toMenu', 'startRun']) game[f] = (...a) => { cerrar(); return game[f](...a); };
  game.gameOver = () => game.toMenu();
  document.body.classList.add('muestra'); panel.classList.remove('hidden');
  dibujar(); poner(true);
  timer = setInterval(() => { if (game.state === 'playing') llenar(false); }, 250);
}

function cerrar() {
  clearInterval(timer); abierto = false;
  for (const f of ['startLevelUp', 'checkAchievements', 'toMenu', 'startRun', 'gameOver']) delete game[f];
  // lo que pasó acá no cuenta para la partida guardada, salvo las opciones
  const d = JSON.parse(copia);
  for (const k in d) if (k !== 'settings' && k !== 'keys') game.save.data[k] = d[k];
  game.save.write();
  document.body.classList.remove('muestra'); panel.classList.add('hidden');
}

function iniciar() {
  game = window.game;
  if (!game) { setTimeout(iniciar, 100); return; }
  document.head.insertAdjacentHTML('beforeend', `<style>${css}</style>`);
  document.getElementById('game').insertAdjacentHTML('beforeend', '<div id="muestra" class="hidden"></div>');
  panel = document.getElementById('muestra');
  panel.addEventListener('click', (e) => {
    const b = e.target.closest('.chip');
    if (!b) return;
    b.blur(); game.audio.play('select');
    const { k, id } = b.dataset;
    if (k === 'salir') { game.toMenu(); return; }
    if (k === 'plegar') { plegado = !plegado; dibujar(); return; } // en el celular el panel tapa media pantalla
    sel[k] = k === 'nivel' && id !== 'evo' ? Number(id) : id;
    if (k === 'elemento') {
      const van = id === 'sinergias';
      sel.poder = van ? SYNERGIES[0].grants : poderesDe(id)[0].id;
      if (van) sel.nivel = Math.min(2, sel.nivel === 'evo' ? 2 : sel.nivel); else if (sel.nivel === 2) sel.nivel = 3;
    }
    if (sel.nivel === 'evo' && !evolucion(sel.poder)) sel.nivel = 8;
    dibujar(); poner(k === 'nivel' || k === 'enemigo');
  });
  document.getElementById('btn-play').insertAdjacentHTML('afterend', '<button id="btn-muestra" class="btn big">Probar los poderes</button>');
  document.getElementById('btn-muestra').onclick = () => { game.audio.play('select'); abrir(); };
}
iniciar();
