// Mide un poder solo, sin bonus de clase, con un jugador que esquiva como el bot pero no puede morir.
//   node tools/simulador/poder.mjs bola_fuego,tornado niveles=1,3,6,8 [semillas=2]
// Con JUEGO=/ruta/a/otra/copia/ se mide otra versión, para comparar antes y después.
// Para probar números sin tocar los datos:  cambio=traits.0.dmg:0.5,base.damage:18
// Con ítems encima (id:nivel):  items=polvora:1,lupa:3
// Columnas: daño por segundo con las oleadas del minuto 4, 8 y 20, contra un jefe solo (girando cerca), y el puntaje
// (media geométrica de minuto 8, minuto 20 y jefe x4: así no gana el que solo sirve para una cosa).
import { spawn } from 'node:child_process';
import { cpus } from 'node:os';

if (process.argv[2] === '--uno') {
  const { game, sembrar, mod } = await import('./juego.mjs');
  const { PowerInstance } = await mod('powers.js');
  const { POWERS } = await mod('data/powers.js');
  const { Enemy } = await mod('enemies.js');
  const { caminar } = await import('./bot.mjs');
  game.save.data.unlockAll = true;
  game.checkAchievements = () => {};
  process.on('message', ({ id, nivel, min, semilla, cambio, items }) => {
    sembrar(semilla * 7919);
    for (const c of (cambio || '').split(',').filter(Boolean)) {
      const [ruta, v] = c.split(':'), k = ruta.split('.'), fin = k.pop();
      let o = POWERS[id]; for (const x of k) o = o[x] ||= {};
      if (v === 'no') delete o[fin]; else o[fin] = Number(v);
    }
    const def = POWERS[id], clase = ['tierra', 'luz'].find((c) => c !== def.element);
    game.startRun(clase, 'pradera');
    const p = game.player;
    p.takeDamage = () => {}; p.gainXp = () => {};
    game.nextEventAt = game.nextMissionAt = game.nextAltarAt = game.nextShrineAt = 1e9;
    p.powers = [new PowerInstance(game, def, nivel)];
    for (const it of (items || '').split(',').filter(Boolean)) { const [i, n = 1] = it.split(':'); for (let k = 0; k < n; k++) p.addItem(i); }
    const jefe = min < 0;
    game.time = jefe ? 1 : min * 60;
    let a = 0, eje = { x: 0, y: 0 };
    game.input.axis = () => eje;
    if (jefe) {
      const e = new Enemy(game, 'titan_roca', 260, 0, { boss: true });
      e.def = { ...e.def, dash: null, shoot: null, summon: null }; e.summonDef = null; e.hp = e.maxHp = 1e9; e.armor = 3;
      game.enemies.push(e); game.bosses.push(e);
    }
    const suma = () => Object.values(game.damageByPower).reduce((x, y) => x + y, 0);
    const corre = (s) => {
      for (let i = 0; i < s * 30; i++) {
        if (jefe) { game.spawnAcc = -1e9; game.eliteTimer = game.specialTimer = 1e9; }
        else { game.bossesSpawned = 99; game.chests.length = 0; }
        game.pendingChests.length = 0; game.pendingLevelUps = 0; game.state = 'playing';
        game.frame++; eje = jefe ? { x: Math.cos(a += 0.8 / 30), y: Math.sin(a) } : caminar(); game.update(1 / 30);
      }
    };
    corre(jefe ? 2 : 12);
    const antes = suma(); corre(jefe ? 40 : 50);
    process.send((suma() - antes) / (jefe ? 40 : 50));
  });
  process.send('listo');
} else {
  const [ids, ...resto] = process.argv.slice(2);
  const op = Object.fromEntries(resto.map((x) => x.split('=')));
  const casos = [], S = Number(op.semillas || 2), T = [4, 8, 20, -1];
  for (const id of ids.split(',')) for (const n of (op.niveles || '8').split(',').map(Number)) for (const min of T) for (let s = 1; s <= S; s++) casos.push({ id, nivel: n, min, semilla: s, cambio: op.cambio, items: op.items });
  const tot = {};
  let i = 0;
  const una = (c) => new Promise((fin) => { // un proceso por medición: medir dos veces da siempre lo mismo
    const h = spawn(process.execPath, ['--no-warnings', new URL(import.meta.url).pathname, '--uno'], { stdio: ['ignore', 'inherit', 'inherit', 'ipc'] });
    h.on('message', (m) => {
      if (m === 'listo') return h.send(c);
      ((tot[`${c.id} ${c.nivel}`] ||= {})[c.min] ||= []).push([c.semilla, m]); h.kill();
    });
    h.on('exit', fin);
  });
  await Promise.all(Array.from({ length: cpus().length }, async () => { while (i < casos.length) await una(casos[i++]); }));
  console.log('poder                    nivel   min 4   min 8  min 20    jefe  puntaje');
  for (const id of ids.split(',')) for (const n of (op.niveles || '8').split(',')) {
    const v = T.map((t) => { const l = tot[`${id} ${n}`][t].sort((a, b) => a[0] - b[0]); return l.reduce((a, b) => a + b[1], 0) / l.length; });
    console.log(`${id.padEnd(24)} ${n.padStart(5)} ${v.map((x) => x.toFixed(0).padStart(7)).join(' ')} ${Math.cbrt(v[1] * v[2] * v[3] * 4).toFixed(0).padStart(8)}`);
  }
}
