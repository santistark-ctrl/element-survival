// Corre muchas partidas en paralelo y resume.
//   node tools/simulador/medir.mjs salida.jsonl semillas=2 clases=fuego,agua mapas=pradera perfiles=bueno,nuevo dificultades=0 modos=normal mejoras=0
// Para sumar partidas a un archivo que ya existe: desde=3 arranca en la semilla 3.
import { spawn } from 'node:child_process';
import { appendFileSync, readFileSync, existsSync } from 'node:fs';
import { cpus } from 'node:os';

const [salida, ...resto] = process.argv.slice(2);
const op = Object.fromEntries(resto.map((x) => x.split('=')));
const lista = (k, d) => (op[k] || d).split(',');

if (salida === '--uno') { // proceso hijo: juega una sola partida, así la misma semilla da siempre la misma
  const { sembrar } = await import('./juego.mjs');
  const { jugar } = await import('./bot.mjs');
  process.on('message', (c) => { sembrar(c.semilla); process.send({ ...c, ...jugar(c) }); });
  process.send('listo');
} else if (!salida) { console.log('Falta el archivo de salida'); process.exit(1); } else {
  const casos = [];
  const desde = Number(op.desde || 1);
  for (let s = desde; s < desde + Number(op.semillas || 1); s++) for (const mapa of lista('mapas', 'pradera')) for (const perfil of lista('perfiles', 'bueno,nuevo')) for (const dificultad of lista('dificultades', '0').map(Number)) for (const modo of lista('modos', 'normal')) for (const mejoras of lista('mejoras', '0').map(Number)) for (const clase of lista('clases', 'fuego,agua,aire,tierra,luz,oscuridad')) casos.push({ semilla: s * 1000 + 7, mapa, perfil, dificultad, modo, mejoras, clase, hasta: Number(op.hasta || 2400) });
  const antes = existsSync(salida) ? readFileSync(salida, 'utf8').split('\n').filter(Boolean).map(JSON.parse) : [];
  const res = [];
  let i = 0;
  const una = (c) => new Promise((fin) => {
    const h = spawn(process.execPath, ['--no-warnings', new URL(import.meta.url).pathname, '--uno'], { stdio: ['ignore', 'inherit', 'inherit', 'ipc'] });
    h.on('message', (m) => {
      if (m === 'listo') return h.send(c);
      res.push(m); appendFileSync(salida, JSON.stringify(m) + '\n'); h.kill();
    });
    h.on('exit', fin);
  });
  await Promise.all(Array.from({ length: Number(op.procesos) || cpus().length }, async () => { while (i < casos.length) await una(casos[i++]); }));
  resumen(antes.concat(res));
}

function resumen(todo) {
  const grupos = {};
  for (const r of todo) (grupos[[r.modo, 'dif' + r.dificultad, 'mejoras' + r.mejoras, r.mapa, r.perfil].join(' ')] ||= []).push(r);
  const mm = (s) => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, '0')}`;
  for (const [k, l] of Object.entries(grupos)) {
    const t = l.map((r) => r.t).sort((a, b) => a - b), n = (f) => l.reduce((a, r) => a + f(r), 0) / l.length;
    console.log(`${k.padEnd(44)} n=${l.length} gana ${Math.round(n((r) => (r.gano ? 100 : 0)))}%  tiempo mediano ${mm(t[t.length >> 1])} (${mm(t[0])} a ${mm(t[t.length - 1])})  nivel ${n((r) => r.nivel).toFixed(0)}  jefes ${n((r) => r.jefes.length).toFixed(1)}  golpes: enemigos ${n((r) => r.golpes.enemigos || 0).toFixed(0)}, zonas ${n((r) => r.golpes.zonas || 0).toFixed(0)}`);
  }
}
