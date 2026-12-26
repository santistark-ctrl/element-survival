// Mide cuánto tarda en dibujarse un cuadro con muchos enemigos (con el servidor andando).
//   node tools/simulador/dibujo.cjs [url] [mapa] [cantidades] [frenado de CPU] [perfil]
// "js" es lo que cuesta mandar los dibujos; "total" incluye que el navegador los termine.
const { chromium } = require('playwright');
const [url = 'http://localhost:8080/', mapa = 'pradera', cant = '100,300,600,900', freno = '1', perfil] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await pg.route('**/fonts.g*/**', (r) => r.abort());
  await pg.goto(url); await pg.waitForFunction(() => window.game); await pg.waitForTimeout(1500);
  const c = await pg.context().newCDPSession(pg);
  await c.send('Emulation.setCPUThrottlingRate', { rate: Number(freno) });
  await pg.evaluate(async (mapa) => {
    window.requestAnimationFrame = () => 0; // el juego no avanza solo: los cuadros los pide la prueba
    let s = 12345; Math.random = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
    const nivel = new URLSearchParams(location.search).get('nivel'); if (nivel) { game.fxLevel = Number(nivel); game.resize(); }
    game.save.data.unlockAll = true; game.startRun('fuego', mapa, {});
    window.R = (await import('/src/render.js')).render; window.E = await import('/src/enemies.js'); window.M = (await import('/src/data/maps.js')).MAPS;
    const pw = await import('/src/powers.js'); void pw;
  }, mapa);
  if (perfil) { await c.send('Profiler.enable'); await c.send('Profiler.start'); }
  for (const n of cant.split(',').map(Number)) {
    const r = await pg.evaluate(({ n, mapa }) => {
      const g = game, p = g.player, tipos = [...new Set(M.find((m) => m.id === mapa).roster.flat())];
      g.enemies.length = 0; g.state = 'playing'; p.x = p.y = 0; g.time = 100;
      const cada = Math.ceil(Math.sqrt(n * 16 / 9));
      for (let i = 0; i < n; i++) { // todos en pantalla, repartidos
        const e = new E.Enemy(g, tipos[i % tipos.length], (i % cada + 0.5) / cada * 1240 - 620, (Math.floor(i / cada) + 0.5) / Math.ceil(n / cada) * 680 - 340, {});
        e.spawnT = 1; g.enemies.push(e);
        if (i % 6 === 0) e.status.burn = { t: 9, dps: 0 }; if (i % 9 === 0) e.status.slow = { t: 9, k: 0.5 }; if (i % 11 === 0) e.status.wet = { t: 9 };
      }
      const js = [], tot = [];
      for (let i = 0; i < 25; i++) {
        g.time += 1 / 60; g.shake = 0;
        const a = performance.now(); R(g); const m = performance.now(); g.ctx.getImageData(0, 0, 1, 1); const z = performance.now();
        if (i > 4) { js.push(m - a); tot.push(z - a); }
      }
      const med = (l) => l.sort((x, y) => x - y)[l.length >> 1];
      return [med(js), med(tot)];
    }, { n, mapa });
    console.log(`${mapa} ${String(n).padStart(4)} enemigos: js ${r[0].toFixed(1)} ms, total ${r[1].toFixed(1)} ms`);
  }
  if (perfil) {
    const { profile } = await c.send('Profiler.stop'), t = {}, ids = {};
    for (const n of profile.nodes) ids[n.id] = n.callFrame;
    profile.samples.forEach((s, i) => { const f = ids[s], k = `${f.functionName || '(anónima)'} ${f.url.split('/').pop()}:${f.lineNumber + 1}`; t[k] = (t[k] || 0) + profile.timeDeltas[i]; });
    // drawImage por quién lo llama
    const padre = {}; for (const n of profile.nodes) for (const h of n.children || []) padre[h] = n.id;
    profile.samples.forEach((s, i) => { if (ids[s].functionName === 'drawImage') { const f = ids[padre[s]], g = ids[padre[padre[s]]], k = `   drawImage desde ${f.functionName}:${f.lineNumber + 1} < ${g ? g.functionName : ''}`; t[k] = (t[k] || 0) + profile.timeDeltas[i]; } });
    for (const [k, v] of Object.entries(t).sort((a, b) => b[1] - a[1]).slice(0, 22)) console.log((v / 1000).toFixed(0).padStart(6) + ' ms  ' + k);
  }
  await b.close();
})();
