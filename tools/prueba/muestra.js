// Campo de pruebas. Solo va en el link de prueba (lo agrega tools/prueba/armar.sh), no en el juego.
// Muestra los enemigos, los jefes y los poderes sin jugar una partida entera: personaje invencible,
// enemigos sin fin y botones para cambiar de mapa, de enemigo, de elemento, de poder y de nivel.
import { PowerInstance } from './src/powers.js';
import { POWERS } from './src/data/powers.js';
import { ELEMENTS } from './src/data/elements.js';
import { ENEMY_TYPES, BOSSES, SPECIALS } from './src/data/enemies.js';
import { MAPS } from './src/data/maps.js';
import { evolutionOf } from './src/data/evolutions.js';
import { SKINS, skinOn, skinSheets } from './src/data/skins.js';
import { SYNERGIES } from './src/data/synergies.js';
import { Enemy, FINAL_BOSS } from './src/enemies.js';
import { BOSS_ATTACKS } from './src/bossattacks.js';
import { ASSETS } from './src/assets.js';
import { icon } from './src/icons.js';

const VIVOS = 34;
// Cuánto aguantan según el nivel, para que se vean los golpes y también las muertes.
const VIDA = { 1: 1.5, 3: 2.2, 6: 4, 8: 8, evo: 24 }, VIDA_SIN = { 1: 5, 2: 8 };
// Aire alrededor del personaje según el tipo de poder: si los enemigos se le amontonan encima, no se ve volar nada.
const AIRE = { projectile: 150, strike: 110 };
const mapa = () => MAPS.find((m) => m.id === sel.mapa);
const bichos = () => [...new Set(mapa().roster.flat()), ...SPECIALS.map((s) => s.type)].filter((id, i, l) => l.indexOf(id) === i);
const jefes = () => [...mapa().bosses, FINAL_BOSS];
const poderesDe = (el) => Object.values(POWERS).filter((p) => p.element === el && !p.evolved);
const evolucion = (id) => POWERS[evolutionOf(id)?.result];
const puesto = (id) => skinOn(game.save.data, id)?.id || '';
const sinergia = () => sel.elemento === 'sinergias' && SYNERGIES.find((x) => x.grants === sel.poder);

const css = `
#muestra { position: absolute; top: calc(8px + env(safe-area-inset-top)); left: 50%; transform: translateX(-50%); z-index: 7; display: flex; flex-wrap: wrap; justify-content: center; gap: 6px 14px; width: max-content; max-width: min(860px, calc(100vw - 16px)); box-sizing: border-box; padding: 8px 10px; background: rgba(10,10,18,0.8); border: 1px solid #3a4054; border-radius: 12px; }
#muestra .fila { display: flex; flex-wrap: wrap; justify-content: center; gap: 5px; }
#muestra .chip { padding: 7px 10px; }
#muestra .chip .ico { --ico: 18px; }
#muestra .chip:disabled { opacity: 0.35; }
#muestra .bicho { padding: 3px; line-height: 0; }
#muestra .bicho canvas { width: 32px; height: 32px; }
#muestra .solo { padding: 7px 8px; }
#muestra .solo.active { border-color: var(--c); }
#muestra .par { display: flex; gap: 1px; padding: 7px 7px; }
#mu-nota { flex-basis: 100%; margin: 0; text-align: center; font-size: calc(13px * var(--fs, 1)); line-height: 1.35; color: var(--muted); }
#mu-nota b { color: var(--c); }
#mu-tienda { position: absolute; top: 10px; right: 10px; display: flex; flex-direction: column; align-items: flex-end; gap: 6px; }
.muestra .hud-top, .muestra #timer, .muestra #stats, .muestra #slots, .muestra #tip, .muestra #touch-pause { display: none !important; }
@media (max-width: 500px), (max-height: 480px) { #muestra { padding: 6px; gap: 5px 10px; } #muestra .chip { padding: 6px 8px; font-size: 12px; } #muestra .solo, #muestra .par { padding: 5px 6px; } #muestra .bicho { padding: 2px; } #muestra .bicho canvas { width: 30px; height: 30px; } #mu-nota { font-size: 12px; } }
@media (max-height: 480px) { #muestra { max-width: calc(100vw - 16px); } #muestra .chip { padding: 4px 7px; } #muestra .par { padding: 3px 5px; } #muestra .bicho { padding: 1px; } #muestra .bicho canvas { width: 26px; height: 26px; } }`;

const sel = { modo: 'enemigos', mapa: 'pradera', enemigo: 'todos', elemento: 'fuego', poder: 'bola_fuego', nivel: 3, aspecto: '' };
let game, panel, copia, timer = 0, abierto = false, plegado = false, turno = 0;

function notaEnemigo() {
  const j = BOSSES[sel.enemigo], d = ENEMY_TYPES[sel.enemigo], y = (l) => l.length > 1 ? `${l.slice(0, -1).join(', ')} y ${l[l.length - 1]}` : l[0];
  if (j) return `<b>${j.name}</b> Ataques: ${y(BOSS_ATTACKS[sel.enemigo].map((a) => a.name))}.`;
  if (!d) return `<b>${mapa().name}</b> Todos sus enemigos mezclados. Tocá uno para verlo solo.`;
  const hace = [d.flank && 'te rodea', d.dash && 'embiste', d.shoot && 'dispara', d.fuse && 'se enciende y explota', d.heal && 'cura a los que tiene cerca', d.guard && 'protege a los que tiene cerca', d.split && 'se divide al morir'].filter(Boolean);
  const t = y(hace.length ? hace : ['te persigue']);
  return `<b>${d.name}</b> ${t[0].toUpperCase()}${t.slice(1)}.`;
}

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
  const niveles = syn ? chip('nivel', 1, 'Activa') + chip('nivel', 2, 'Mejorada') : [1, 3, 6, 8].map((n) => chip('nivel', n, `Nivel ${n}`)).join('') + (evolucion(sel.poder) ? chip('nivel', 'evo', 'Evolución') : '<button class="chip" disabled title="Este poder no evoluciona solo">Evolución</button>');
  const aspectos = sel.nivel !== 'evo' && SKINS[sel.poder] ? SKINS[sel.poder].map((s) => chip('aspecto', s.id, s.name)).join('') : '';
  const filas = sel.modo === 'enemigos' ? (plegado ? [] : [
    MAPS.map((m) => chip('mapa', m.id, m.name.split(' ')[0])).join(''),
    chip('enemigo', 'todos', 'Todos') + bichos().map((id) => chip('enemigo', id, `<canvas width="64" height="64" data-id="${id}"></canvas>`, 'bicho', ENEMY_TYPES[id].name)).join(''),
    jefes().map((id) => chip('enemigo', id, BOSSES[id].name)).join(''),
  ]) : (plegado ? [niveles, aspectos] : [
    Object.entries(ELEMENTS).filter(([id]) => poderesDe(id).length).map(([id, e]) => chip('elemento', id, icon(e.icon), 'solo', e.name)).join('') + chip('elemento', 'sinergias', 'Sinergias'),
    syn ? SYNERGIES.map((x) => chip('poder', x.grants, x.elements.map((id) => icon(ELEMENTS[id].icon)).join(''), 'par', x.name)).join('') : poderesDe(sel.elemento).map((p) => chip('poder', p.id, p.name)).join(''),
    niveles, aspectos,
  ]);
  panel.innerHTML = `<div class="fila">${chip('modo', 'enemigos', 'Enemigos')}${chip('modo', 'poderes', 'Poderes')}${plegar}<button class="chip" data-k="salir">Salir</button></div>` +
    filas.filter(Boolean).map((f) => `<div class="fila">${f}</div>`).join('') + `<p id="mu-nota">${sel.modo === 'enemigos' ? notaEnemigo() : nota()}</p>`;
  for (const c of panel.querySelectorAll('canvas')) retrato(c, c.dataset.id);
}

// Primer cuadro del enemigo, entero y centrado en el botón.
function retrato(cv, id) {
  const e = ASSETS.get('enemies', id), g = cv.getContext('2d');
  if (!e) { g.font = '700 34px sans-serif'; g.textAlign = 'center'; g.fillStyle = ENEMY_TYPES[id].color; g.fillText(ENEMY_TYPES[id].name[0], 32, 44); return; }
  const [x, y, w, h] = e.cells, k = Math.min(1.6, 62 / Math.max(w, h));
  g.imageSmoothingQuality = 'high'; g.imageSmoothingEnabled = k < 1;
  g.drawImage(e.img, x, y, w, h, 32 - w * k / 2, 32 - h * k / 2, w * k, h * k);
}

function poner(limpiar) {
  const evo = sel.nivel === 'evo', id = evo ? evolucion(sel.poder).id : sel.poder;
  for (const pw of game.player.powers) pw.stats.traits = {}; // lo que quedó en el aire del poder anterior ya no deja nada
  game.player.powers = [new PowerInstance(game, POWERS[id], evo ? 1 : sel.nivel)];
  game.projectiles = []; game.zones = [];
  if (!evo && SKINS[id]) { // se prueba cualquiera, sin comprarlo
    const pw = game.player.powers[0];
    pw.art = skinSheets(id, SKINS[id].find((x) => x.id === sel.aspecto) || SKINS[id][0]); pw.sprites = {};
    ASSETS.need(pw.art);
  }
  if (limpiar) { game.enemies = []; game.bosses = []; game.enemyShots = []; game.hazards = []; turno++; llenar(true); }
}

function llenar(primera) {
  const p = game.player, vida = (sinergia() ? VIDA_SIN : VIDA)[sel.nivel];
  if (BOSSES[sel.enemigo]) { llenarJefe(primera, vida); return; }
  const tipos = sel.enemigo === 'todos' ? bichos() : [sel.enemigo], borde = Math.min(460, Math.max(game.cam.w, game.cam.h) / 2 + 40);
  for (let n = primera ? VIVOS : 3; n > 0 && game.enemies.length < VIVOS; n--) {
    const a = Math.random() * Math.PI * 2, r = primera ? 130 + Math.random() * 260 : borde;
    const e = new Enemy(game, tipos[Math.floor(Math.random() * tipos.length)], p.x + Math.cos(a) * r, p.y + Math.sin(a) * r);
    e.hp = e.maxHp = (6 + e.size * 0.4) * vida; // parecida para todos: acá se viene a mirarlos
    game.enemies.push(e);
  }
}

// Los enemigos se frenan antes de llegar, y el que entra embistiendo vuelve a salir.
function frenar() {
  const p = game.player, aire = (sel.modo === 'poderes' && AIRE[p.powers[0].def.kind]) || 0;
  for (const e of game.enemies) {
    const dx = e.x - p.x, dy = e.y - p.y, d = Math.hypot(dx, dy) || 1;
    e.paso ??= e.speed;
    e.speed = d < aire ? 0 : e.paso;
    if (d < aire * 0.7) { e.kx = (dx / d) * 170; e.ky = (dy / d) * 170; }
  }
}

// Un jefe por vez. Cuando cae, el siguiente espera a que termine de verse la muerte.
function llenarJefe(primera, vida) {
  if (!primera && (game.aliveBosses.length || game.time < game.proximoJefe)) return;
  game.proximoJefe = Infinity;
  const id = sel.enemigo, t = turno;
  ASSETS.need(id).then(() => {
    if (!abierto || t !== turno) return;
    const p = game.player, a = Math.random() * 0.5, r = Math.min(260, game.cam.w * 0.34);
    const e = new Enemy(game, id, p.x + Math.cos(a) * r, p.y + Math.sin(a) * r, { boss: true });
    e.hp = e.maxHp = 650 * vida;
    game.enemies.push(e); game.bosses.push(e);
  });
}

function abrir() {
  if (abierto) cerrar();
  copia = JSON.stringify(game.save.data);
  game.startRun('fuego', sel.mapa, { starter: 'bola_fuego' });
  abierto = true;
  // nada que no sea la muestra: ni oleadas, ni eventos, ni cartas, ni logros, ni cofres
  game.mode = { ...game.mode, clock: 0 };
  game.nextEventAt = game.nextMissionAt = game.nextAltarAt = game.nextShrineAt = game.wellAt = 1e9;
  game.eliteTimer = game.specialTimer = game.heartTimer = 1e9; game.spawnAcc = -1e9;
  game.startLevelUp = () => { game.pendingLevelUps = 0; };
  game.checkAchievements = () => {};
  game.onBossKilled = () => { game.orbs = []; game.coins = []; game.hearts = []; game.chests = []; game.shakeScreen(12); game.flash('#ffb74d', 0.45); game.proximoJefe = game.time + 4; };
  game.player.takeDamage = (d) => { for (const pw of game.player.powers) if (pw.on.hurt) pw.run('hurt', d); }; // no lastima, pero avisa (Erizo)
  // salir por cualquier camino devuelve el juego a la normalidad
  for (const f of ['toMenu', 'startRun']) game[f] = (...a) => { cerrar(); return game[f](...a); };
  game.gameOver = () => game.toMenu();
  document.body.classList.add('muestra'); panel.classList.remove('hidden');
  dibujar(); poner(true);
  timer = setInterval(() => { if (game.state === 'playing') { llenar(false); frenar(); } }, 250);
}

function cerrar() {
  clearInterval(timer); abierto = false;
  for (const f of ['startLevelUp', 'checkAchievements', 'onBossKilled', 'proximoJefe', 'toMenu', 'startRun', 'gameOver']) delete game[f];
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
    if (k === 'mapa') { sel.enemigo = 'todos'; abrir(); return; }
    if (k === 'modo' || k === 'aspecto') { dibujar(); poner(false); return; }
    if (k === 'enemigo' && innerHeight <= 480) plegado = true; // con el celular acostado, el panel taparía a los grandes
    if (k === 'elemento') {
      const van = id === 'sinergias';
      sel.poder = van ? SYNERGIES[0].grants : poderesDe(id)[0].id;
      if (van) sel.nivel = Math.min(2, sel.nivel === 'evo' ? 2 : sel.nivel); else if (sel.nivel === 2) sel.nivel = 3;
    }
    if (sel.nivel === 'evo' && !evolucion(sel.poder)) sel.nivel = 8;
    if (k === 'elemento' || k === 'poder') sel.aspecto = puesto(sel.poder);
    dibujar(); poner(k === 'nivel' || k === 'enemigo');
  });
  document.getElementById('btn-play').insertAdjacentHTML('afterend', '<button id="btn-muestra" class="btn big">Campo de pruebas</button>');
  document.getElementById('btn-muestra').onclick = () => { game.audio.play('select'); sel.aspecto = puesto(sel.poder); abrir(); };
  // en la tienda: oro para probar las compras, y ver con enemigos el aspecto elegido
  document.querySelector('.skin-stage').insertAdjacentHTML('beforeend', '<div id="mu-tienda"><button id="mu-ver" class="chip">Ver con enemigos</button><button id="mu-oro" class="chip">+10.000 de oro</button></div>');
  const tienda = game.ui.skins;
  document.getElementById('mu-oro').onclick = () => { game.save.data.gold += 10000; game.save.write(); game.audio.play('buy'); tienda.render(); };
  document.getElementById('mu-ver').onclick = () => {
    game.audio.play('select');
    Object.assign(sel, { modo: 'poderes', elemento: POWERS[tienda.power].element, poder: tienda.power, nivel: tienda.level, aspecto: tienda.skin.id, enemigo: 'todos' });
    plegado = true;
    abrir();
  };
}
iniciar();
