import { RARITIES, ORB_COLORS } from './data/rarities.js';
import { ELEMENT_LIST, familyOf } from './data/elements.js';
import { ORB_SIZES } from './pickups.js';
import { getEnemySprite, getEnemyEmissive, drawGlow, setLightSink, FACING_ROTATE, SYMMETRIC, FLOATING, shade } from './sprites.js';
import { Lighting, Bloom, colorGrade, drawSoftShadow, parseColor, mix, rgb, makeCanvas } from './gfx.js';
import { drawSilhouette } from './character.js';
import { Pool, Wanderer, isGround } from './powers.js';
import { Patch } from './pieces.js';
import { ASSETS } from './assets.js';
import { drawIcon, iconId } from './icons.js';
import { auraTexture } from './fxtex.js';
import { drawHazards, drawHazardRims, DANGER } from './events.js';
import { tr } from './i18n.js';
import { drawPlaces } from './places.js';
import { drawAltarZones, drawAltars, drawMarks, altarLabel, altarSprite } from './altars.js';
import { powerSprite, lookSprite, putAimed, ringSprites, wholeRing, tileLine } from './fxsprites.js';

export { drawSilhouette };

// ═══════════════════════════════════════════════════════════
// Render principal
// ═══════════════════════════════════════════════════════════
// Aspecto por mapa: luz ambiente (lo que queda sin fuentes de luz), gradación de color y resplandor.
const MAP_LOOK = {
  pradera: { ambient: 'rgb(150,160,186)', bloom: 0.45, grade: { top: 'rgb(255,206,140)', bottom: 'rgb(24,40,96)', alpha: 0.32, vignette: 0.5 } },
  cripta: { ambient: 'rgb(98,90,138)', bloom: 0.6, grade: { top: 'rgb(170,140,255)', bottom: 'rgb(10,8,32)', alpha: 0.34, vignette: 0.62 } },
  volcan: { ambient: 'rgb(138,92,80)', bloom: 0.62, grade: { top: 'rgb(255,150,80)', bottom: 'rgb(40,8,16)', alpha: 0.38, vignette: 0.6 } },
  glaciar: { ambient: 'rgb(128,152,192)', bloom: 0.55, grade: { top: 'rgb(200,228,255)', bottom: 'rgb(10,26,64)', alpha: 0.32, vignette: 0.55 } },
  abismo: { ambient: 'rgb(84,66,124)', bloom: 0.7, grade: { top: 'rgb(200,130,255)', bottom: 'rgb(6,2,16)', alpha: 0.38, vignette: 0.66 } },
};
// Atenúa todo lo que se dibuje mientras está puesta, aunque cada poder fije su propia opacidad:
// reemplaza `globalAlpha` en este contexto por una versión multiplicada por k.
const ALPHA = Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype, 'globalAlpha');
function fade(ctx, k) {
  if (k >= 0.99) return;
  ctx.fadeK = k;
  Object.defineProperty(ctx, 'globalAlpha', { configurable: true, get() { return ALPHA.get.call(this) / k; }, set(v) { ALPHA.set.call(this, v * k); } });
  ctx.globalAlpha = 1;
}
function unfade(ctx) {
  if (!ctx.fadeK) return;
  delete ctx.globalAlpha; ctx.fadeK = 0;
  ctx.globalAlpha = 1;
}
// Cuántos efectos propios hay en pantalla: con muchos, los poderes se vuelven más transparentes.
function powerOpacity(game) {
  const n = game.projectiles.length + game.zones.length * 2 + game.effects.length;
  const auto = 1 - 0.5 * Math.min(1, Math.max(0, (n - 40) / 120));
  game.fxFade = (game.fxFade ?? 1) + (auto - (game.fxFade ?? 1)) * 0.06;
  return game.fxFade * (game.settings.fxOpacity ?? 1);
}

const lighting = new Lighting();
const bloom = new Bloom();
const lightSink = (x, y, r, color, a) => lighting.add(x, y, Math.min(r * 1.7, 420), color, Math.min(1, a * 1.15));

// Luces que no salen de un brillo dibujado: el jugador, el suelo del mapa, auras.
function addStaticLights(game, vis) {
  const p = game.player;
  const warm = rgb(mix(parseColor(p.cls.look.accent), [255, 226, 180], 0.6));
  lighting.add(p.x, p.y - 8, 400, warm, 0.95);
  lighting.add(p.x, p.y, 150, p.cls.look.accent, 0.45);
  for (const pw of p.allPowers()) if (pw.def.kind === 'aura') lighting.add(p.x, p.y, pw.stats.radius * 1.4, pw.color, 0.4);
  if (game.map.lights) game.map.lights(game.cam, game.time, lighting);
  for (const a of game.altars) if (vis(a.x, a.y, 200)) lighting.add(a.x, a.y - 10, 200, a.color, 0.7);
  for (const l of game.placesVisible || []) if (vis(l.x, l.y, 400)) lighting.add(l.x, l.y - 60, 420, l.color, 0.6);
  for (const b of game.aliveBosses) lighting.add(b.x, b.y, b.size * 5, b.color, 0.5);
}

export function render(game) {
  // w y h son el tamaño del mundo visible; el lienzo puede tener menos píxeles (calidad automática)
  const ctx = game.ctx, w = game.cam.w, h = game.cam.h;
  ctx.setTransform(game.canvas.width / w, 0, 0, game.canvas.height / h, 0, 0);
  if (!game.map || !game.player) { drawMenuBackground(ctx, w, h, game.menuT); return; }

  const p = game.player;
  const sx = (Math.random() - 0.5) * game.shake * 2, sy = (Math.random() - 0.5) * game.shake * 2;
  const cam = game.cam;
  cam.x = p.x - w / 2 + sx; cam.y = p.y - h / 2 + sy; cam.w = w; cam.h = h;
  const vis = (x, y, m = 60) => x > cam.x - m && x < cam.x + cam.w + m && y > cam.y - m && y < cam.y + cam.h + m;

  ctx.save();
  ctx.translate(-cam.x, -cam.y);
  ASSETS.beginGlow(game.quality.light); // en los escalones livianos no se repite la capa de brillo
  game.map.draw(ctx, cam, game.time);
  drawPlaces(ctx, game, vis, false);

  // capa de suelo: zonas, trampas, sombras
  const fx = powerOpacity(game);
  fade(ctx, fx);
  for (const z of game.zones) if (isGround(z)) z.draw(ctx, game);
  unfade(ctx);
  drawAltarZones(ctx, game);
  // alcance de los enemigos de apoyo
  for (const e of game.enemies) {
    const a = e.def.guard || e.def.heal;
    if (!a || e.dead || e.boss || !vis(e.x, e.y, a.r)) continue;
    ctx.strokeStyle = e.color; ctx.fillStyle = e.color; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.arc(e.x, e.y, a.r, 0, Math.PI * 2);
    ctx.globalAlpha = 0.07; ctx.fill(); ctx.globalAlpha = 0.4; ctx.setLineDash([4, 8]); ctx.stroke(); ctx.setLineDash([]);
  }
  ctx.globalAlpha = 1;
  drawHazards(ctx, game);
  drawShadows(ctx, game, vis);
  drawAltars(ctx, game, vis);
  for (const ef of game.effects) if (ef.floor) ef.draw(ctx, Math.min(1, ef.t / ef.dur)); // restos de los jefes: debajo del botín
  drawPickups(ctx, game, vis);
  fade(ctx, fx);
  drawFields(ctx, game);
  for (const z of game.zones) if (!isGround(z)) z.draw(ctx, game);
  unfade(ctx);
  for (const ef of game.effects) if (ef.low) ef.draw(ctx, Math.min(1, ef.t / ef.dur)); // enemigos cayendo: debajo de los vivos
  drawEnemies(ctx, game, vis);
  fade(ctx, fx);
  game.particles.draw(ctx, cam, false);
  for (const pr of game.projectiles) if (vis(pr.x, pr.y)) pr.draw(ctx);
  for (const ef of game.effects) if (ef.mid) ef.draw(ctx, Math.min(1, ef.t / ef.dur));
  unfade(ctx);
  drawPlayer(ctx, game);
  drawPlaces(ctx, game, vis, true);
  fade(ctx, fx);
  for (const ef of game.effects) if (!ef.additive && !ef.low && !ef.mid && !ef.floor) ef.draw(ctx, Math.min(1, ef.t / ef.dur));
  unfade(ctx);
  drawEnemyShots(ctx, game, vis); // al final: ningún poder propio los tapa

  ctx.restore();

  // iluminación dinámica: luz ambiente del mapa + fuentes de luz, multiplicada sobre la escena
  const fog = game.event && game.event.id === 'niebla';
  const look = MAP_LOOK[game.map.def.id] || MAP_LOOK.pradera;
  const lit = game.settings?.lighting !== false && game.quality.light;
  if (lit) {
    addStaticLights(game, vis);
    lighting.begin(w, h);
    lighting.render(cam, fog ? 'rgb(88,92,108)' : look.ambient);
    lighting.apply(ctx, w, h);
    lighting.clear();
  }

  // capa aditiva: brillos, partículas luminosas y ojos que brillan en la oscuridad
  ctx.save();
  ctx.translate(-cam.x, -cam.y);
  ctx.globalCompositeOperation = 'lighter';
  if (lit) setLightSink(lightSink);
  fade(ctx, fx);
  for (const pr of game.projectiles) if (vis(pr.x, pr.y)) pr.drawGlow(ctx);
  unfade(ctx);
  drawGlows(ctx, game, vis);
  fade(ctx, fx);
  for (const ef of game.effects) if (ef.additive) ef.draw(ctx, Math.min(1, ef.t / ef.dur));
  unfade(ctx);
  setLightSink(null);
  game.particles.draw(ctx, cam, true);
  drawEmissive(ctx, game, vis);
  ASSETS.flushGlow(ctx);
  ctx.globalCompositeOperation = 'source-over';
  ctx.restore();

  // resplandor: lo más brillante de la escena se difumina y se suma
  if (game.settings?.bloom !== false && game.quality.bloom) bloom.apply(ctx, game.canvas, w, h, look.bloom ?? 0.5);

  ctx.save();
  ctx.translate(-cam.x, -cam.y);
  drawHazardRims(ctx, game);
  drawShotRims(ctx, game, vis);
  drawMarks(ctx, game, vis);
  drawTexts(ctx, game);
  ctx.restore();

  drawAmbient(ctx, game, w, h);

  if (lit && !fog) {
    colorGrade(ctx, w, h, look.grade);
  } else {
    // sin iluminación dinámica: viñeta oscura alrededor del jugador (más cerrada con niebla)
    const dark = fog ? 0.96 : (game.map.def.darkness ?? 0.5);
    const g = ctx.createRadialGradient(w / 2, h / 2, fog ? h * 0.12 : h * 0.25, w / 2, h / 2, fog ? h * 0.45 : Math.max(w, h) * 0.75);
    g.addColorStop(0, 'rgba(0,0,0,0)');
    g.addColorStop(1, fog ? 'rgba(120,125,140,0.96)' : `rgba(0,0,10,${dark})`);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
  }

  // bordes rojos: vida baja (pulso rápido) o jefe presente (pulso lento)
  const lowHp = p.hp / p.stats.maxHp < 0.25 && game.state !== 'dying';
  if (lowHp || (game.boss && !game.boss.dead)) {
    const a = lowHp ? 0.22 + Math.sin(game.time * 7) * 0.12 : 0.07 + Math.sin(game.time * 2.5) * 0.04;
    const g3 = ctx.createRadialGradient(w / 2, h / 2, h * 0.35, w / 2, h / 2, Math.max(w, h) * 0.72);
    g3.addColorStop(0, 'rgba(200,0,20,0)');
    g3.addColorStop(1, `rgba(200,0,20,${a})`);
    ctx.fillStyle = g3;
    ctx.fillRect(0, 0, w, h);
  }

  drawIndicators(ctx, game, w, h);

  // destellos de pantalla (daño, nivel, jefe)
  if (game.flashT > 0) {
    ctx.globalAlpha = Math.min(1, game.flashT / game.flashDur) * 0.55;
    ctx.fillStyle = game.flashColor;
    ctx.fillRect(0, 0, w, h);
    ctx.globalAlpha = 1;
  }
  if (game.introT > 0) {
    ctx.globalAlpha = Math.min(1, game.introT / 0.7);
    ctx.fillStyle = '#05060c';
    ctx.fillRect(0, 0, w, h);
    ctx.globalAlpha = 1;
  }
  if (p.hurtFlash > 0) {
    const g2 = ctx.createRadialGradient(w / 2, h / 2, h * 0.3, w / 2, h / 2, Math.max(w, h) * 0.7);
    g2.addColorStop(0, 'rgba(180,0,0,0)');
    g2.addColorStop(1, `rgba(180,0,0,${p.hurtFlash * 2.5})`);
    ctx.fillStyle = g2;
    ctx.fillRect(0, 0, w, h);
  }
}

// Flechas en el borde de la pantalla hacia cofres y jefe fuera de vista.
function drawIndicators(ctx, game, w, h) {
  const p = game.player, cam = game.cam;
  const targets = game.chests.map((c) => ({ x: c.x, y: c.y, color: RARITIES[c.rarity].color, icon: '🎁', spr: ASSETS.get('chests', c.rarity) }));
  if (p.hp / p.stats.maxHp < 0.5) for (const h of game.hearts) targets.push({ x: h.x, y: h.y, color: '#ff4d6d', icon: '❤️', spr: ASSETS.get('ui', 'heart') });
  for (const b of game.aliveBosses) targets.push({ x: b.x, y: b.y, color: '#ff1744', icon: '👑' });
  for (const a of game.altars) targets.push({ x: a.x, y: a.y, color: a.color, spr: altarSprite(a), icon: '✨' });
  for (const l of game.placesVisible || []) if (!game.placesFound.has(l.key)) targets.push({ x: l.x, y: l.y - 40, color: l.color, icon: '🗺️' });
  if (game.mission && game.mission.kind === 'presa') for (const e of game.mission.targets) targets.push({ x: e.x, y: e.y, color: game.mission.color, icon: '🎯' });
  const m = 34;
  for (const t of targets) {
    const sx = t.x - cam.x, sy = t.y - cam.y;
    if (sx > 0 && sx < w && sy > 0 && sy < h) continue;
    const dx = t.x - p.x, dy = t.y - p.y;
    const ang = Math.atan2(dy, dx);
    // intersección del rayo con el rectángulo interior
    const hw = w / 2 - m, hh = h / 2 - m;
    const k = Math.min(Math.abs(hw / (Math.cos(ang) || 1e-6)), Math.abs(hh / (Math.sin(ang) || 1e-6)));
    const ix = w / 2 + Math.cos(ang) * k, iy = h / 2 + Math.sin(ang) * k;
    const dist = Math.hypot(dx, dy);
    ctx.save();
    ctx.translate(ix, iy);
    ctx.globalAlpha = 0.85;
    ctx.rotate(ang);
    ctx.fillStyle = t.color;
    ctx.beginPath(); ctx.moveTo(14, 0); ctx.lineTo(-4, -8); ctx.lineTo(-4, 8); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(0,0,0,0.7)'; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.rotate(-ang);
    ctx.font = '14px sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    if (t.spr) {
      ctx.save(); ctx.translate(-Math.cos(ang) * 18, -Math.sin(ang) * 18);
      ASSETS.put(ctx, t.spr, 0, { k: Math.min(1, 22 / t.spr.fw) });
      ctx.restore();
    } else if (!drawIcon(ctx, iconId(t.icon), -Math.cos(ang) * 16, -Math.sin(ang) * 16)) ctx.fillText(t.icon, -Math.cos(ang) * 16, -Math.sin(ang) * 16);
    ctx.font = 'bold 10px "Nunito", sans-serif'; ctx.fillStyle = '#e8dcc4';
    ctx.fillText(`${Math.round(dist / 10) * 10}`, -Math.cos(ang) * 16, -Math.sin(ang) * 16 + 14);
    ctx.restore();
  }
  ctx.textBaseline = 'alphabetic';
}

// ─── Partículas de ambiente (luciérnagas en la pradera, polvo y brasas en la cripta) ───
// Se calculan a partir del tiempo y la cámara: no guardan estado ni se actualizan.
function drawAmbient(ctx, game, w, h) {
  const t = game.time, cam = game.cam;
  const style = game.map.def.decorStyle;
  const grass = style === 'grass';
  if (style === 'lava' || style === 'ice' || style === 'void') return drawAmbientExtra(ctx, game, w, h, style);
  const n = grass ? 26 : 34;
  const W = w + 120, H = h + 120;
  ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) {
    const s1 = ((i * 7919) % 1000) / 1000, s2 = ((i * 6131) % 1000) / 1000, s3 = ((i * 3571) % 1000) / 1000;
    const depth = 0.55 + s3 * 0.6; // paralaje: las más "cercanas" se mueven más con la cámara
    let x = s1 * W - cam.x * depth + Math.sin(t * (0.25 + s2 * 0.4) + i) * 26;
    let y = s2 * H - cam.y * depth + (grass ? Math.cos(t * (0.2 + s1 * 0.3) + i * 2) * 22 : -t * (8 + s3 * 16));
    x = ((x % W) + W) % W - 60; y = ((y % H) + H) % H - 60;
    if (grass) {
      const blink = Math.max(0, Math.sin(t * (0.7 + s3) + i * 1.7));
      if (blink < 0.05) continue;
      drawGlow(ctx, x, y, 7 + s3 * 5, '#d4ff7a', 0.5 * blink);
      ctx.globalAlpha = blink * 0.9; ctx.fillStyle = '#f4ffc9';
      ctx.fillRect(x - 1, y - 1, 2, 2);
    } else {
      const ember = i % 5 === 0;
      const a = 0.25 + Math.sin(t * (0.5 + s1) + i) * 0.15;
      drawGlow(ctx, x, y, ember ? 8 : 5 + s3 * 4, ember ? '#ffb74d' : '#b9a9e8', ember ? a + 0.2 : a);
    }
  }
  ctx.globalAlpha = 1;
  ctx.globalCompositeOperation = 'source-over';
}

// Ambiente de los mapas nuevos: brasas que suben (volcán), nevada azulada (glaciar) y motas del vacío (abismo).
function drawAmbientExtra(ctx, game, w, h, style) {
  const t = game.time, cam = game.cam;
  const n = style === 'ice' ? 60 : 36;
  const W = w + 120, H = h + 120;
  ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) {
    const s1 = ((i * 7919) % 1000) / 1000, s2 = ((i * 6131) % 1000) / 1000, s3 = ((i * 3571) % 1000) / 1000;
    const depth = 0.55 + s3 * 0.6;
    let x, y;
    if (style === 'lava') {
      x = s1 * W - cam.x * depth + Math.sin(t * (0.8 + s2) + i) * 14;
      y = s2 * H - cam.y * depth - t * (25 + s3 * 45);
    } else if (style === 'ice') {
      x = s1 * W - cam.x * depth + Math.sin(t * (0.4 + s2 * 0.5) + i) * 30 + t * 12;
      y = s2 * H - cam.y * depth + t * (30 + s3 * 35);
    } else {
      x = s1 * W - cam.x * depth + Math.cos(t * (0.15 + s2 * 0.2) + i) * 40;
      y = s2 * H - cam.y * depth + Math.sin(t * (0.12 + s1 * 0.2) + i * 2) * 40;
    }
    x = ((x % W) + W) % W - 60; y = ((y % H) + H) % H - 60;
    if (style === 'lava') {
      const a = 0.35 + Math.sin(t * (2 + s1 * 2) + i) * 0.25;
      drawGlow(ctx, x, y, 4 + s3 * 6, i % 3 ? '#ff6d00' : '#ffab40', a);
    } else if (style === 'ice') {
      ctx.globalAlpha = 0.25 + s3 * 0.35; ctx.fillStyle = '#9fd8ef';
      const r = 1 + s3 * 1.6;
      ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
    } else {
      const a = 0.2 + Math.sin(t * (0.6 + s1) + i) * 0.15;
      drawGlow(ctx, x, y, 5 + s3 * 7, i % 4 ? '#7c4dff' : '#ea80fc', a);
    }
  }
  ctx.globalAlpha = 1;
  ctx.globalCompositeOperation = 'source-over';
}

// ─── Fondo animado del menú ───
const MENU_ORBS = [];
for (let i = 0; i < 30; i++) {
  const el = ELEMENT_LIST[i % ELEMENT_LIST.length];
  MENU_ORBS.push({ x: Math.random(), y: Math.random(), r: 6 + Math.random() * 22, color: el.color, sp: 0.01 + Math.random() * 0.03, ph: Math.random() * 6 });
}
const MENU_NEBULAS = [
  { x: 0.18, y: 0.3, r: 0.55, color: '#ff6b35', a: 0.16, sp: 0.07, ph: 0 },
  { x: 0.82, y: 0.28, r: 0.6, color: '#4fc3f7', a: 0.15, sp: 0.05, ph: 2 },
  { x: 0.5, y: 0.92, r: 0.7, color: '#9575cd', a: 0.2, sp: 0.04, ph: 4 },
  { x: 0.72, y: 0.75, r: 0.4, color: '#81c784', a: 0.1, sp: 0.09, ph: 1 },
];
function drawMenuBackground(ctx, w, h, t) {
  const g = ctx.createLinearGradient(0, 0, 0, h);
  g.addColorStop(0, '#080a14'); g.addColorStop(0.6, '#0e0b1c'); g.addColorStop(1, '#170d22');
  ctx.fillStyle = g; ctx.fillRect(0, 0, w, h);
  ctx.globalCompositeOperation = 'lighter';
  // nebulosas de colores que derivan despacio
  const m = Math.max(w, h);
  for (const nb of MENU_NEBULAS) {
    const x = (nb.x + Math.sin(t * nb.sp + nb.ph) * 0.06) * w, y = (nb.y + Math.cos(t * nb.sp * 0.8 + nb.ph) * 0.05) * h;
    drawGlow(ctx, x, y, nb.r * m * (1 + Math.sin(t * nb.sp * 2 + nb.ph) * 0.06), nb.color, nb.a);
  }
  // estrellas en dos capas con parpadeo
  ctx.fillStyle = '#c9d4ff';
  for (let i = 0; i < 130; i++) {
    const far = i % 3 !== 0;
    const x = (((i * 977) % 1000) / 1000 * w + t * (far ? 2 : 5)) % w, y = ((i * 613) % 1000) / 1000 * h;
    ctx.globalAlpha = (far ? 0.18 : 0.4) + Math.sin(t * (far ? 1.2 : 2.2) + i) * (far ? 0.12 : 0.3);
    const s = far ? 1.2 : 2;
    ctx.fillRect(x, y, s, s);
  }
  // estrella fugaz cada pocos segundos
  const cyc = t % 7;
  if (cyc < 0.9) {
    const k = cyc / 0.9, seed = Math.floor(t / 7);
    const sx = (((seed * 733) % 100) / 100 * 0.7 + 0.15) * w, sy = (((seed * 419) % 100) / 100 * 0.35 + 0.05) * h;
    const x = sx + k * w * 0.32, y = sy + k * h * 0.2;
    const lg = ctx.createLinearGradient(x, y, x - w * 0.11, y - h * 0.07);
    lg.addColorStop(0, `rgba(220,228,255,${0.9 * Math.sin(k * Math.PI)})`); lg.addColorStop(1, 'rgba(180,190,255,0)');
    ctx.globalAlpha = 1; ctx.strokeStyle = lg; ctx.lineWidth = 2; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - w * 0.11, y - h * 0.07); ctx.stroke();
    drawGlow(ctx, x, y, 14, '#b9c6ff', 0.7 * Math.sin(k * Math.PI));
  }
  // orbes elementales que suben, con estela
  for (const o of MENU_ORBS) {
    const x = ((o.x + Math.sin(t * o.sp * 8 + o.ph) * 0.03) % 1) * w;
    const y = ((o.y - t * o.sp * 0.5 + 10) % 1) * h;
    const pulse = 1 + Math.sin(t * 2 + o.ph) * 0.12;
    drawGlow(ctx, x, y, o.r * 2.4 * pulse, o.color, 0.24);
    ctx.fillStyle = o.color;
    for (let k = 1; k <= 4; k++) {
      ctx.globalAlpha = 0.3 - k * 0.06;
      ctx.beginPath(); ctx.arc(x - Math.cos(t * o.sp * 8 + o.ph) * k * 2, y + k * o.r * 0.42, o.r * 0.3 * (1 - k * 0.16), 0, Math.PI * 2); ctx.fill();
    }
    ctx.globalAlpha = 0.95;
    ctx.beginPath(); ctx.arc(x, y, o.r * 0.35 * pulse, 0, Math.PI * 2); ctx.fill();
    ctx.globalAlpha = 0.8; ctx.fillStyle = shade(o.color, 0.6);
    ctx.beginPath(); ctx.arc(x - o.r * 0.1, y - o.r * 0.1, o.r * 0.12, 0, Math.PI * 2); ctx.fill();
  }
  ctx.globalCompositeOperation = 'source-over';
  ctx.globalAlpha = 1;
  // viñeta para concentrar la vista en el centro
  const vg = ctx.createRadialGradient(w / 2, h / 2, h * 0.3, w / 2, h / 2, m * 0.75);
  vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,6,0.6)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, w, h);
}

function drawShadows(ctx, game, vis) {
  for (const e of game.enemies) {
    if (e.dead || !vis(e.x, e.y, e.size * 2)) continue;
    const fl = FLOATING.has(e.shape);
    const k = e.air ? 1 - e.air.z / 160 : 1; // más chica cuanto más alto
    drawSoftShadow(ctx, e.x, e.y + e.size * (fl ? 1.05 : 0.8), e.size * (fl ? 0.85 : 1.1) * k, e.size * (fl ? 0.3 : 0.42) * k, (fl ? 0.4 : 0.6) * k);
  }
}

function drawPickups(ctx, game, vis) {
  const t = game.time;
  for (const o of game.orbs) {
    if (!vis(o.x, o.y, 30)) continue;
    const col = ORB_COLORS[o.type];
    const s = ORB_SIZES[o.type];
    const bob = Math.sin(t * 3 + o.bob) * 2;
    const oa = ASSETS.get('orbs', o.type);
    if (oa) {
      ctx.save(); ctx.translate(o.x, o.y + bob);
      ASSETS.put(ctx, oa, ASSETS.frame(oa, t, o.bob), { k: oa.scale, glow: 0.45 });
      ctx.restore();
      continue;
    }
    ctx.save();
    ctx.translate(o.x, o.y + bob);
    ctx.rotate(Math.sin(t * 2 + o.bob) * 0.2);
    // gema con facetas
    ctx.fillStyle = shade(col, -0.25);
    ctx.beginPath(); ctx.moveTo(0, -s * 1.3); ctx.lineTo(s, 0); ctx.lineTo(0, s * 1.3); ctx.lineTo(-s, 0); ctx.closePath(); ctx.fill();
    ctx.fillStyle = shade(col, 0.55);
    ctx.beginPath(); ctx.moveTo(0, -s * 1.3); ctx.lineTo(-s, 0); ctx.lineTo(0, 0); ctx.closePath(); ctx.fill();
    ctx.fillStyle = col;
    ctx.beginPath(); ctx.moveTo(0, -s * 1.3); ctx.lineTo(s, 0); ctx.lineTo(0, 0); ctx.closePath(); ctx.fill();
    ctx.fillStyle = shade(col, -0.55);
    ctx.beginPath(); ctx.moveTo(0, s * 1.3); ctx.lineTo(s, 0); ctx.lineTo(0, 0); ctx.closePath(); ctx.fill();
    ctx.fillStyle = shade(col, 0.7); ctx.globalAlpha = 0.9;
    ctx.beginPath(); ctx.moveTo(-s * 0.15, -s * 0.85); ctx.lineTo(-s * 0.45, -s * 0.25); ctx.lineTo(-s * 0.25, -s * 0.2); ctx.closePath(); ctx.fill();
    ctx.globalAlpha = 1;
    ctx.strokeStyle = shade(col, -0.65); ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(0, -s * 1.3); ctx.lineTo(s, 0); ctx.lineTo(0, s * 1.3); ctx.lineTo(-s, 0); ctx.closePath(); ctx.stroke();
    ctx.restore();
    // destello
    const sp = (Math.sin(t * 4 + o.bob) + 1) / 2;
    if (sp > 0.8) {
      ctx.strokeStyle = shade(col, 0.6); ctx.lineWidth = 1.5; ctx.globalAlpha = (sp - 0.8) * 5;
      ctx.beginPath(); ctx.moveTo(o.x - s * 0.5, o.y - s + bob); ctx.lineTo(o.x - s * 0.5, o.y - s * 2 + bob); ctx.moveTo(o.x - s, o.y - s * 1.5 + bob); ctx.lineTo(o.x, o.y - s * 1.5 + bob); ctx.stroke();
      ctx.globalAlpha = 1;
    }
  }
  for (const h of game.hearts) {
    if (!vis(h.x, h.y, 24)) continue;
    const bob = Math.sin(t * 3 + h.bob) * 2;
    const ha = ASSETS.get('ui', 'heart');
    if (ha) { ctx.save(); ctx.translate(h.x, h.y + bob); ASSETS.put(ctx, ha, ASSETS.frame(ha, t, h.bob), { k: ha.scale }); ctx.restore(); continue; }
    const beat = 1 + (Math.sin(t * 5 + h.bob) > 0.7 ? 0.15 : 0);
    ctx.save();
    ctx.translate(h.x, h.y + bob);
    ctx.scale(beat, beat);
    ctx.fillStyle = '#ff4d6d';
    ctx.beginPath();
    ctx.moveTo(0, 7);
    ctx.bezierCurveTo(-11, -2, -9, -11, -2, -8);
    ctx.bezierCurveTo(0, -7, 0, -6, 0, -5);
    ctx.bezierCurveTo(0, -6, 0, -7, 2, -8);
    ctx.bezierCurveTo(9, -11, 11, -2, 0, 7);
    ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(80,0,20,0.8)'; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.fillStyle = 'rgba(255,190,205,0.75)';
    ctx.beginPath(); ctx.ellipse(-4, -5, 2.2, 1.4, -0.6, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  for (const c of game.coins) {
    if (!vis(c.x, c.y, 20)) continue;
    const ca = ASSETS.get('ui', 'coin');
    if (ca) { ctx.save(); ctx.translate(c.x, c.y); ASSETS.put(ctx, ca, ASSETS.frame(ca, t, c.x), { k: ca.scale }); ctx.restore(); continue; }
    const sq = Math.abs(Math.cos(t * 4 + c.x));
    ctx.fillStyle = '#ffd54f';
    ctx.beginPath(); ctx.ellipse(c.x, c.y, 6 * sq + 1, 6, 0, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = '#c79100'; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.fillStyle = '#ffb300';
    ctx.beginPath(); ctx.ellipse(c.x, c.y, 3 * sq + 0.5, 3, 0, 0, Math.PI * 2); ctx.fill();
  }
  for (const ch of game.chests) {
    if (!vis(ch.x, ch.y, 40)) continue;
    const r = RARITIES[ch.rarity];
    const bob = Math.sin(t * 3 + ch.bob) * 3;
    ctx.save();
    ctx.translate(ch.x, ch.y + bob);
    const cha = ASSETS.get('chests', ch.rarity);
    if (cha) {
      ASSETS.put(ctx, cha, ASSETS.frame(cha, t, ch.bob), { k: cha.scale });
      ctx.restore();
      ctx.font = 'bold 11px sans-serif'; ctx.textAlign = 'center'; ctx.fillStyle = r.color;
      ctx.fillText(tr(r.name), ch.x, ch.y - cha.ay * cha.scale - 6 + bob);
      continue;
    }
    ctx.fillStyle = '#4e342e';
    ctx.beginPath(); ctx.roundRect(-17, -10, 34, 22, 4); ctx.fill();
    ctx.strokeStyle = '#2b1a14'; ctx.lineWidth = 2; ctx.stroke();
    ctx.fillStyle = '#6d4c41';
    ctx.fillRect(-17, -2, 34, 3);
    ctx.fillStyle = r.color;
    ctx.beginPath(); ctx.roundRect(-17, -15, 34, 9, 4); ctx.fill();
    ctx.strokeStyle = shade(r.color === '#ffffff' ? '#cccccc' : r.color, -0.4); ctx.stroke();
    ctx.fillStyle = '#ffd54f';
    ctx.beginPath(); ctx.roundRect(-3.5, -7, 7, 9, 2); ctx.fill();
    ctx.fillStyle = '#5d4037';
    ctx.beginPath(); ctx.arc(0, -3, 1.5, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
    ctx.font = 'bold 11px sans-serif'; ctx.textAlign = 'center';
    ctx.fillStyle = r.color;
    ctx.fillText(tr(r.name), ch.x, ch.y - 22 + bob);
  }
}

// Brillos aditivos: orbes, cofres, órbitas, auras.
function drawGlows(ctx, game, vis) {
  const t = game.time;
  const og = ASSETS.get('orbs', 'azul') ? 0.7 : 1, cg = ASSETS.get('chests', 'gris') ? 0.5 : 1; // los sprites ya traen su brillo
  for (const o of game.orbs) if (vis(o.x, o.y, 30)) drawGlow(ctx, o.x, o.y + Math.sin(t * 3 + o.bob) * 2, ORB_SIZES[o.type] * 3, ORB_COLORS[o.type], (0.4 + Math.sin(t * 4 + o.bob) * 0.1) * og);
  for (const ch of game.chests) if (vis(ch.x, ch.y, 40)) drawGlow(ctx, ch.x, ch.y, 44, RARITIES[ch.rarity].color, (0.35 + Math.sin(t * 3) * 0.1) * cg);
  for (const h of game.hearts) if (vis(h.x, h.y, 30)) drawGlow(ctx, h.x, h.y + Math.sin(t * 3 + h.bob) * 2, 26, '#ff4d6d', 0.45 + Math.sin(t * 5 + h.bob) * 0.15);
  for (const pw of game.player.allPowers()) {
    if (pw.def.kind === 'orbit') { const solid = familyOf(pw.def.element) === 'tierra'; for (const [ox, oy] of pw.orbs) drawGlow(ctx, ox, oy, pw.stats.size * (solid ? 1.8 : 2.4), pw.color, solid ? 0.12 : 0.3); }
  }
  for (const z of game.zones) {
    if (z instanceof Patch) { if (z.glow && vis(z.x, z.y, z.r)) drawGlow(ctx, z.x, z.y, z.r * 1.35, z.color, z.glow * Math.min(1, z.t / 0.5)); continue; }
    if (z instanceof Wanderer) { const l = lookSprite(z.power)?.halo; if (l && vis(z.x, z.y, z.radius)) drawGlow(ctx, z.x, z.y, z.radius * 1.5, z.color, l * 0.6 * Math.min(1, z.t / 0.4, (z.dur - z.t) / 0.4)); continue; }
    if (!(z instanceof Pool) || !vis(z.x, z.y, z.power.stats.radius)) continue;
    const glow = z.style === 'lava' ? (z.power.look > 1 ? 0.2 : 0.42) : z.style === 'bubbles' ? 0.22 : z.style === 'vortex' ? 0.18 : 0;
    if (glow) drawGlow(ctx, z.x, z.y, z.power.stats.radius * 1.25, z.color, glow * Math.min(1, z.t / 0.5));
  }
  for (const s of game.enemyShots) if (vis(s.x, s.y, 20)) drawGlow(ctx, s.x, s.y, s.size * 3, s.color, 0.5);
  const p = game.player;
  drawGlow(ctx, p.x, p.y, 70, p.cls.look.accent, 0.12);
  for (const b of game.aliveBosses) {
    const angry = b.phase2 || b.enraged;
    drawGlow(ctx, b.x, b.y, b.size * (angry ? 3 : 2.2), angry ? '#ff1744' : b.color, angry ? 0.35 + Math.sin(t * 6) * 0.1 : 0.25);
    if (b.enraged) {
      // anillo de furia: llamas rojas que giran alrededor del jefe
      const R = b.size * 1.5, n = 14;
      ctx.save();
      ctx.globalCompositeOperation = 'lighter';
      ctx.strokeStyle = '#ff1744'; ctx.lineWidth = 3;
      ctx.globalAlpha = 0.55 + Math.sin(t * 8) * 0.2;
      ctx.beginPath();
      for (let i = 0; i <= n * 2; i++) {
        const a = (i / (n * 2)) * Math.PI * 2 + t * 1.6;
        const r = i % 2 ? R : R + 10 + Math.sin(t * 10 + i) * 4;
        const x = b.x + Math.cos(a) * r, y = b.y + Math.sin(a) * r;
        i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
      }
      ctx.stroke();
      ctx.restore();
    }
  }
  for (const e of game.enemies) if (e.elite && !e.dead && vis(e.x, e.y, e.size * 2)) drawGlow(ctx, e.x, e.y, e.size * 2.4, e.modColor, 0.22);
}

// Auras y órbitas dibujadas desde las instancias de poder.
function drawFields(ctx, game) {
  const p = game.player;
  for (const pw of game.player.allPowers()) {
    const s = pw.stats;
    const spr = lookSprite(pw);
    if (pw.def.kind === 'aura') {
      const pulse = 1 + Math.sin(game.time * 4) * 0.03;
      const r = s.radius * pulse;
      if (spr && spr.forma === 'aro') { wholeRing(ctx, spr, p.x, p.y, s.radius, game.time); continue; }
      if (spr) {
        ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(pw.angle * 0.6); ctx.globalAlpha = 0.4;
        ctx.drawImage(auraTexture(pw.color), -r, -r, r * 2, r * 2);
        ctx.restore();
        ringSprites(ctx, spr, p.x, p.y, r * 0.93, { t: game.time, rot: pw.angle * 0.5 });
        continue;
      }
      const tex = auraTexture(pw.color);
      ctx.save(); ctx.translate(p.x, p.y);
      ctx.globalAlpha = 0.6; ctx.rotate(pw.angle * 0.6);
      ctx.drawImage(tex, -r, -r, r * 2, r * 2);
      ctx.globalAlpha = 0.3; ctx.rotate(-pw.angle * 1.5);
      ctx.drawImage(tex, -r * 0.97, -r * 0.97, r * 1.94, r * 1.94);
      ctx.restore();
      // runas que orbitan sobre el borde
      for (let i = 0; i < 6; i++) {
        const a = pw.angle + (i * Math.PI * 2) / 6;
        const gx = p.x + Math.cos(a) * r * 0.93, gy = p.y + Math.sin(a) * r * 0.93;
        ctx.globalAlpha = 0.9; ctx.fillStyle = shade(pw.color, 0.35);
        ctx.save(); ctx.translate(gx, gy); ctx.rotate(a);
        ctx.beginPath(); ctx.moveTo(0, -4.5); ctx.lineTo(2.6, 0); ctx.lineTo(0, 4.5); ctx.lineTo(-2.6, 0); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = shade(pw.color, -0.5); ctx.lineWidth = 1; ctx.stroke();
        ctx.restore();
      }
      ctx.globalAlpha = 1;
    } else if (pw.def.kind === 'orbit') {
      const solid = familyOf(pw.def.element) === 'tierra';
      // arcos que te unen a cada uno, si alguna característica los suma
      const te = pw.tether && ASSETS.get('powers', pw.tether);
      if (te) for (const [ox, oy] of pw.orbs) {
        const len = Math.hypot(ox - p.x, oy - p.y) - s.size * 0.6;
        if (len < 8) continue;
        ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(Math.atan2(oy - p.y, ox - p.x)); tileLine(ctx, te, len, ASSETS.frame(te, game.time), 1, true); ctx.restore();
      }
      // y los que unen a cada uno con el que sigue
      const fe = pw.fence && ASSETS.get('powers', pw.fence);
      if (fe && pw.orbs.length > 1) pw.orbs.forEach(([ax, ay], i) => {
        const [bx, by] = pw.orbs[(i + 1) % pw.orbs.length];
        ctx.save(); ctx.translate(ax, ay); ctx.rotate(Math.atan2(by - ay, bx - ax)); tileLine(ctx, fe, Math.hypot(bx - ax, by - ay), (ASSETS.frame(fe, game.time) + i) % fe.frames, 1, true); ctx.restore();
      });
      for (let oi = 0; oi < pw.orbs.length; oi++) {
        const [ox, oy] = pw.orbs[oi];
        if (spr) {
          ctx.save(); ctx.translate(ox, oy);
          ASSETS.put(ctx, spr, ASSETS.frame(spr, game.time, oi * 1.7), { k: s.size / pw.def.base.size });
          ctx.restore();
          continue;
        }
        if (solid) { drawRock(ctx, ox, oy, s.size, pw.color, game.time * 2 + oi * 1.7, oi); continue; }
        ctx.fillStyle = volume(ctx, ox, oy, s.size, shade(pw.color, -0.2));
        ctx.beginPath(); ctx.arc(ox, oy, s.size, 0, Math.PI * 2); ctx.fill();
        ctx.strokeStyle = shade(pw.color, -0.6); ctx.lineWidth = 1.5; ctx.stroke();
        ctx.fillStyle = shade(pw.color, 0.45); ctx.globalAlpha = 0.8;
        ctx.beginPath(); ctx.ellipse(ox - s.size * 0.32, oy - s.size * 0.36, s.size * 0.3, s.size * 0.18, -0.7, 0, Math.PI * 2); ctx.fill();
        ctx.globalAlpha = 1;
      }
      // segundo anillo, si alguna característica lo suma
      const out = pw.outer, os = out && ASSETS.get('powers', out.spr);
      if (os) out.at.forEach(([x, y], i) => { ctx.save(); ctx.translate(x, y); ASSETS.put(ctx, os, ASSETS.frame(os, game.time, i * 1.7), { k: out.k }); ctx.restore(); });
    }
  }
}

// Movimiento propio de cada forma (girar hacia el jugador, rebotar, flotar, aplastarse).
function enemyTransform(ctx, e, p, t) {
  const dx = p.x - e.x, dy = p.y - e.y;
  const bob = FLOATING.has(e.shape) ? Math.sin(t * 5 + e.wobble) * 3 : 0;
  ctx.translate(e.x, e.y + bob);
  if (FACING_ROTATE.has(e.shape)) ctx.rotate(Math.atan2(dy, dx));
  else if (!SYMMETRIC.has(e.shape) && dx < 0) ctx.scale(-1, 1);
  if (e.shape === 'star') ctx.rotate(t * 2 + e.wobble);
  else if (e.shape === 'crystal' || e.shape === 'orb') ctx.rotate(Math.sin(t * 2 + e.wobble) * 0.12);
  else if (e.shape === 'blob' || e.shape === 'mushroom' || e.shape === 'jelly') { const w = Math.sin(t * 6 + e.wobble) * 0.08; ctx.scale(1 + w, 1 - w); }
  else if (e.shape === 'spider' || e.shape === 'beetle' || e.shape === 'skull' || e.shape === 'square') { ctx.translate(0, Math.abs(Math.sin(t * 9 + e.wobble)) * -2.5); }
  if (e.dashT > 0) ctx.scale(1.15, 0.9);
}

// Ojos y núcleos de los enemigos, sumados después de la luz para que brillen en la oscuridad.
function drawEmissive(ctx, game, vis) {
  const p = game.player, t = game.time;
  for (const e of game.enemies) {
    if (e.dead || !vis(e.x, e.y, e.size * (e.boss ? 3 : 2) + 40)) continue;
    if (ASSETS.get(e.boss ? 'bosses' : 'enemies', e.type)) continue;
    const em = getEnemyEmissive(e);
    if (!em) continue;
    const spawnK = Math.min(1, e.spawnT / 0.35);
    const k = (e.size / e.def.size) * (0.5 + spawnK * 0.5) * (e.flash > 0 ? 1 + e.flash * 1.8 : 1);
    ctx.save();
    enemyTransform(ctx, e, p, t);
    ctx.scale(k, k);
    ctx.globalAlpha = 0.75 * spawnK;
    ctx.drawImage(em.canvas, -em.pad, -em.pad, em.size, em.size);
    ctx.restore();
  }
  ctx.globalAlpha = 1;
}

// Marcas de estado de los enemigos. Con cientos en pantalla, dibujar cada círculo de cero era de lo
// más caro del cuadro: se dibujan una vez por tamaño y después se copian.
const MARKS = {
  aturdido: { fill: 'rgba(179,229,252,0.45)' }, estrellita: { stroke: '#e1f5fe', lw: 1.5 },
  llama: { fill: 'rgba(255,107,53,0.85)' }, veneno: { fill: 'rgba(174,213,129,0.85)' },
  mojado: { stroke: 'rgba(79,195,247,0.8)', lw: 2 }, lento: { stroke: 'rgba(128,222,234,0.7)', lw: 2, dash: [4, 4] },
};
const markCache = new Map();
function mark(ctx, kind, x, y, r) {
  r = Math.round(r * 2) / 2;
  const key = kind + r;
  let c = markCache.get(key);
  if (!c) {
    const m = MARKS[kind], h = r + 2;
    c = makeCanvas(h * 4, h * 4); // al doble, para que se vea nítido
    const g = c.getContext('2d');
    g.scale(2, 2); g.beginPath(); g.arc(h, h, r, 0, Math.PI * 2);
    if (m.fill) { g.fillStyle = m.fill; g.fill(); }
    if (m.stroke) { g.strokeStyle = m.stroke; g.lineWidth = m.lw; if (m.dash) g.setLineDash(m.dash); g.stroke(); }
    markCache.set(key, c);
  }
  ctx.drawImage(c, x - r - 2, y - r - 2, r * 2 + 4, r * 2 + 4);
}

// Llamitas sobre un enemigo que se quema: una, o dos si es grande.
function burnFlames(ctx, e, t) {
  const fl = powerSprite('estado_quemado'), s = e.size, k = Math.min(1.6, 0.5 + s / 40);
  if (!fl) return false;
  for (let i = s > 15 ? 1 : 0; i >= 0; i--) {
    const x = e.x + (i ? -0.5 : 0.3) * s, y = e.y + (i ? 0.15 : -0.4) * s;
    ctx.translate(x, y);
    ASSETS.put(ctx, fl, ASSETS.frame(fl, t, e.wobble + i), { k, glow: 0 });
    ctx.translate(-x, -y);
  }
  return true;
}

// Cuadro que le toca a un enemigo: ataque, golpe recibido o movimiento. Los que solo tienen una tira usan esa.
const HURT_POSE = 0.16;
function enemyPose(e, asset, t) {
  const A = asset.anims;
  if (A && A.golpe && e.air) return [A.golpe.row, 0];
  if (A && A.ataque && e.fuseT > 0) return [A.ataque.row, Math.min(A.ataque.frames - 1, Math.floor((1 - e.fuseT / e.def.fuse.delay) * A.ataque.frames))]; // se infla hasta explotar
  if (A && A.carga && e.castPose && !(e.dashT > 0)) return [A.carga.row, ASSETS.animFrame(A.carga, t)]; // el jefe prepara su ataque
  if (A && A.ataque && (e.atkT > 0 || e.dashT > 0)) return [A.ataque.row, e.dashT > 0 ? 1 + (Math.floor(t * 8) % 2) : ASSETS.animFrame(A.ataque, 0.45 - e.atkT)];
  if (A && A.golpe && t - e.hurtAt < HURT_POSE) return [A.golpe.row, ASSETS.animFrame(A.golpe, t - e.hurtAt)];
  const an = ASSETS.anim(asset, 'mover');
  return [an.row, ASSETS.animFrame(an, t + e.wobble)];
}

function drawEnemies(ctx, game, vis) {
  const p = game.player, t = game.time, M = ctx.getTransform(); // la cámara: solo escala y corrimiento
  for (const e of game.enemies) {
    if (e.dead || !vis(e.x, e.y, e.size * (e.boss ? 3 : 2) + 40)) continue;
    const st = e.status;
    const asset = ASSETS.get(e.boss ? 'bosses' : 'enemies', e.type);
    const sp = asset ? null : getEnemySprite(e, false);
    const scale = e.size / e.def.size;
    const spawnK = Math.min(1, e.spawnT / 0.35);
    let at = null;
    if (asset && !e.air && !(e.sinkT > t)) {
      // casi todos: se ubica, se espeja y se estira al embestir de una sola vez. Con cientos de enemigos, guardar y recuperar el estado del lienzo se nota.
      const dash = e.dashT > 0, y = e.y + (FLOATING.has(e.shape) ? Math.sin(t * 5 + e.wobble) * 3 : 0);
      at = [M.a * (p.x < e.x ? -1 : 1) * (dash ? 1.1 : 1), M.d * (dash ? 0.94 : 1), M.a * e.x + M.e, M.d * y + M.f];
      ctx.setTransform(at[0], 0, 0, at[1], at[2], at[3]);
    } else {
      ctx.save();
      if (asset) {
        ctx.translate(e.x, e.y + (FLOATING.has(e.shape) ? Math.sin(t * 5 + e.wobble) * 3 : 0) - (e.air ? e.air.z : 0));
        if (e.air) ctx.rotate(e.air.rot);
        else { ctx.beginPath(); ctx.rect(-e.size * 3, -e.size * 5, e.size * 6, e.size * 5.75); ctx.clip(); ctx.translate(0, e.size * e.sink); } // se hunde en la arena
        if (p.x < e.x) ctx.scale(-1, 1);
        if (e.dashT > 0) ctx.scale(1.1, 0.94);
      } else enemyTransform(ctx, e, p, t);
    }
    ctx.globalAlpha = (e.ghost ? 0.82 : 1) * spawnK * (e.air && !e.air.fly && Math.sin(e.air.a) < 0 ? 0.6 : 1); // detrás del tornado se ve a través del viento
    if (asset) {
      // sprite de assets/: animado por tiempo, escalado al tamaño del enemigo
      const k = ((e.size * 2.4 * asset.scale) / asset.fh) * (0.5 + spawnK * 0.5) * (e.flash > 0 ? 1 + e.flash * 0.6 : 1);
      const [row, fr] = enemyPose(e, asset, t);
      ASSETS.put(ctx, asset, fr, { k, row, at });
      if (e.flash > 0) { ctx.globalAlpha = Math.min(1, e.flash / 0.06) * (e.boss ? 0.5 : 1); ASSETS.putTint(ctx, asset, fr, row, k, e.flashColor); }
    } else {
      const pop = e.flash > 0 ? 1 + e.flash * 1.8 : 1; // el enemigo "salta" un instante al recibir un golpe
      ctx.scale(scale * (0.5 + spawnK * 0.5) * pop, scale * (0.5 + spawnK * 0.5) * pop);
      ctx.drawImage(sp.canvas, -sp.pad, -sp.pad, sp.size, sp.size);
      if (e.flash > 0) {
        const fs = getEnemySprite(e, true);
        ctx.globalAlpha = 0.85;
        ctx.drawImage(fs.canvas, -fs.pad, -fs.pad, fs.size, fs.size);
      }
    }
    if (at) { ctx.setTransform(M); ctx.globalAlpha = 1; } else ctx.restore();
    if (e.air) continue;

    // indicadores de estado
    const s = e.size;
    // alto real del sprite, para que barras y nombres no lo tapen
    const top = asset ? Math.max(s, (asset.alto ?? asset.fh * 0.5) * ((s * 2.4 * asset.scale) / asset.fh) - 4) : s;
    if (e.guardT > 0) { // cubierto por un guardián
      ctx.strokeStyle = '#7fb8ff'; ctx.lineWidth = e.guardHit > 0 ? 3 : 1.5; ctx.globalAlpha = e.guardHit > 0 ? 0.95 : 0.5;
      ctx.beginPath(); ctx.arc(e.x, e.y, s + 5, -2.4, -0.7); ctx.stroke(); ctx.globalAlpha = 1;
    }
    if (e.fuseT > 0) { ctx.globalAlpha = 0.35 + 0.35 * Math.sin(t * 40); ctx.fillStyle = '#ff5a3a'; ctx.beginPath(); ctx.arc(e.x, e.y, s + 3, 0, Math.PI * 2); ctx.fill(); ctx.globalAlpha = 1; }
    if (st.stun) {
      mark(ctx, 'aturdido', e.x, e.y, s + 2);
      for (let i = 0; i < 3; i++) { const a = t * 3 + (i * Math.PI * 2) / 3; mark(ctx, 'estrellita', e.x + Math.cos(a) * (s + 6), e.y - s * 0.6 + Math.sin(a) * 4, 2); }
    }
    if (st.burn && !burnFlames(ctx, e, t)) for (let i = 0; i < 3; i++) mark(ctx, 'llama', e.x + Math.sin(t * 10 + i * 2) * s * 0.5, e.y - s - 4 - ((t * 40 + i * 9) % 12), 3);
    if (st.poison) for (let i = 0; i < 2; i++) mark(ctx, 'veneno', e.x + Math.cos(t * 6 + i * 3) * s * 0.6, e.y - s - 2 - ((t * 25 + i * 7) % 10), 2.5);
    if (st.wet) mark(ctx, 'mojado', e.x, e.y, s + 4);
    if (st.slow) mark(ctx, 'lento', e.x, e.y, s + 7);
    if (st.curse) { ctx.fillStyle = '#b388ff'; ctx.font = `${Math.max(10, s * 0.7)}px sans-serif`; ctx.textAlign = 'center'; if (!drawIcon(ctx, 'calavera', e.x, e.y - s - 12, 16)) ctx.fillText('☠', e.x, e.y - s - 8); }
    if (e.elite && !e.boss) {
      const mc = e.modColor;
      ctx.strokeStyle = mc; ctx.lineWidth = 2.5; ctx.globalAlpha = 0.9;
      ctx.beginPath(); ctx.arc(e.x, e.y, s + 6, t * 3, t * 3 + 4.5); ctx.stroke();
      if (e.mods.length > 1) { ctx.strokeStyle = '#ffd54f'; ctx.beginPath(); ctx.arc(e.x, e.y, s + 10, -t * 2, -t * 2 + 3.5); ctx.stroke(); }
      ctx.globalAlpha = 1;
      ctx.fillStyle = 'rgba(0,0,0,0.6)'; ctx.fillRect(e.x - s, e.y - top - 12, s * 2, 4);
      ctx.fillStyle = mc; ctx.fillRect(e.x - s, e.y - top - 12, s * 2 * (e.hp / e.maxHp), 4);
      if (e.mods.length) {
        ctx.font = 'bold 11px "Nunito", sans-serif'; ctx.textAlign = 'center';
        ctx.fillStyle = '#000'; ctx.fillText(tr(e.modLabel), e.x + 1, e.y - top - 16);
        ctx.fillStyle = mc; ctx.fillText(tr(e.modLabel), e.x, e.y - top - 17);
      }
    }
    if (e.boss) {
      const col = e.phase2 ? '#ff1744' : e.final ? '#b71c1c' : '#ff1744';
      ctx.strokeStyle = col; ctx.lineWidth = 3; ctx.globalAlpha = 0.7;
      ctx.beginPath(); ctx.arc(e.x, e.y, s + 8, -t * 2, -t * 2 + 5); ctx.stroke();
      if (e.phase2) {
        ctx.lineWidth = 2; ctx.globalAlpha = 0.5 + Math.sin(t * 8) * 0.3;
        ctx.beginPath(); ctx.arc(e.x, e.y, s + 16 + Math.sin(t * 6) * 4, t * 3, t * 3 + 4); ctx.stroke();
      }
      ctx.globalAlpha = 1;
      if (asset) continue; // el sprite ya se distingue solo; la vida está en la barra de arriba
      ctx.font = `${s * 0.6}px sans-serif`; ctx.textAlign = 'center'; ctx.fillText(e.final ? '💀' : '👑', e.x, e.y - top - 8);
    }
  }
}

// Roca facetada que gira (órbitas de tierra, metal y arena).
function drawRock(ctx, x, y, r, c, rot, seed) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot);
  const pts = [];
  for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2; const k = 0.78 + (((seed * 7 + i * 13) % 5) / 5) * 0.3; pts.push([Math.cos(a) * r * k, Math.sin(a) * r * k]); }
  ctx.beginPath(); pts.forEach(([px, py], i) => (i ? ctx.lineTo(px, py) : ctx.moveTo(px, py))); ctx.closePath();
  ctx.fillStyle = shade(c, -0.15); ctx.fill();
  ctx.strokeStyle = shade(c, -0.65); ctx.lineWidth = 1.5; ctx.stroke();
  ctx.restore();
  // caras iluminadas fijas respecto de la luz (no giran con la roca)
  ctx.save(); ctx.translate(x, y);
  ctx.rotate(rot); ctx.clip();
  ctx.rotate(-rot);
  const g = ctx.createLinearGradient(-r, -r, r, r);
  g.addColorStop(0, shade(c, 0.35)); g.addColorStop(0.5, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.45)');
  ctx.fillStyle = g; ctx.fillRect(-r, -r, r * 2, r * 2);
  ctx.rotate(rot);
  ctx.strokeStyle = shade(c, -0.5); ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(-r * 0.4, -r * 0.1); ctx.lineTo(r * 0.1, r * 0.2); ctx.lineTo(r * 0.3, r * 0.55); ctx.stroke();
  ctx.restore();
}

// Relleno esférico: luz arriba a la izquierda, sombra abajo a la derecha.
function volume(ctx, x, y, r, c) {
  const g = ctx.createRadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r);
  g.addColorStop(0, shade(c, 0.45)); g.addColorStop(0.6, c); g.addColorStop(1, shade(c, -0.4));
  return g;
}

function drawEnemyShots(ctx, game, vis) {
  for (const s of game.enemyShots) {
    if (!vis(s.x, s.y, 20)) continue;
    const spr = ASSETS.get('shots', s.type);
    if (spr) {
      ctx.save(); ctx.translate(s.x, s.y);
      putAimed(ctx, spr, ASSETS.frame(spr, game.time, s.x * 0.01), Math.atan2(s.vy, s.vx), { k: s.size / spr.r });
      ctx.restore();
      continue;
    }
    drawGlow(ctx, s.x, s.y, s.size * 2.6, s.color, 0.35);
    ctx.fillStyle = volume(ctx, s.x, s.y, s.size, s.color);
    ctx.beginPath(); ctx.arc(s.x, s.y, s.size, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = 'rgba(0,0,0,0.7)'; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.fillStyle = shade(s.color, 0.65);
    ctx.beginPath(); ctx.arc(s.x - s.size * 0.25, s.y - s.size * 0.25, s.size * 0.35, 0, Math.PI * 2); ctx.fill();
  }
}

// Borde rojo igual para todos los disparos enemigos. Va después de la luz y el resplandor,
// así se ve igual de claro en un mapa oscuro o debajo de una explosión.
function drawShotRims(ctx, game, vis) {
  if (!game.enemyShots.length) return;
  const pulse = 2.5 + Math.sin(game.time * 12) * 0.8;
  ctx.beginPath();
  for (const s of game.enemyShots) if (vis(s.x, s.y, 20)) { const r = s.size + pulse; ctx.moveTo(s.x + r, s.y); ctx.arc(s.x, s.y, r, 0, Math.PI * 2); }
  ctx.strokeStyle = 'rgba(20,0,6,0.85)'; ctx.lineWidth = 4.5; ctx.stroke();
  ctx.strokeStyle = DANGER; ctx.lineWidth = 2.2; ctx.stroke();
}

// Mago con sprites: `name` es la animación y `time` su tiempo.
export function putHero(ctx, spr, x, y, dir, name, time, alpha = 1, white = 0) {
  const an = ASSETS.anim(spr, name), fr = ASSETS.animFrame(an, time);
  ctx.save(); ctx.translate(Math.round(x * 2) / 2, y);
  if (dir < 0) ctx.scale(-1, 1);
  ctx.globalAlpha = alpha;
  const k = (52 * spr.scale) / spr.fh;
  ASSETS.put(ctx, spr, fr, { k, row: an.row });
  if (white) { ctx.globalAlpha = white; ASSETS.put(ctx, spr, fr, { k, row: an.row, white: true }); }
  ctx.restore();
}

function drawPlayer(ctx, game) {
  const p = game.player;
  const asset = ASSETS.get('player', p.cls.id);
  const dir = p.facing.x < 0 ? -1 : 1;
  if (asset && game.state === 'dying') {
    if (game.won) { putHero(ctx, asset, p.x, p.y, dir, 'lanzar', ((game.dyingT + 1.4) * 0.7) % 0.6); return; }
    const d = Math.max(0, game.dyingT);
    putHero(ctx, asset, p.x, p.y, dir, 'muerte', d, 1 - Math.max(0, d - 1.1) / 0.5);
    return;
  }
  if (game.state === 'dying' && game.won) {
    drawSilhouette(ctx, p.cls.look, p.x, p.y, 1, p.walk, false, p.facing.x < 0 ? -1 : 1, false);
    return;
  }
  if (game.state === 'dying') {
    // desvanecimiento con elevación
    const k = Math.min(1, Math.max(0, game.dyingT) / 1.0);
    ctx.globalAlpha = 1 - k;
    drawSilhouette(ctx, p.cls.look, p.x, p.y - k * 30, 1 + k * 0.3, p.walk, false, p.facing.x < 0 ? -1 : 1, true);
    ctx.globalAlpha = 1;
    return;
  }
  const blink = p.invuln > 0 && Math.floor(game.time * 30) % 2 === 0;
  // estelas del dash y del paso sombrío
  if (p.ghosts && p.ghosts.length) {
    for (const gh of p.ghosts) {
      const age = game.time - gh.at;
      if (age < 0 || age > 0.3) continue;
      ctx.globalAlpha = (1 - age / 0.3) * 0.42;
      if (asset) { putHero(ctx, asset, gh.x, gh.y, dir, 'caminar', gh.at * 1.4, ctx.globalAlpha); continue; }
      drawSilhouette(ctx, p.cls.look, gh.x, gh.y, 1, p.walk, false, dir, false);
    }
    ctx.globalAlpha = 1;
    if (game.time - p.ghosts[0].at > 0.3) p.ghosts.shift();
  }
  // anillo del color de la clase bajo los pies
  const ringK = 0.5 + Math.sin(game.time * 3) * 0.5;
  ctx.strokeStyle = p.cls.look.accent; ctx.lineWidth = 2; ctx.globalAlpha = 0.28 + ringK * 0.2;
  ctx.beginPath(); ctx.ellipse(p.x, p.y + 20, 19 + ringK * 3, 6.5 + ringK, 0, 0, Math.PI * 2); ctx.stroke();
  ctx.globalAlpha = 0.07; ctx.strokeStyle = p.cls.look.accent; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.arc(p.x, p.y, p.stats.pickupRadius, 0, Math.PI * 2); ctx.stroke();
  ctx.globalAlpha = 1;
  if (asset) {
    ctx.fillStyle = 'rgba(0,0,0,0.35)';
    ctx.beginPath(); ctx.ellipse(p.x, p.y + 21, 13, 4.5, 0, 0, Math.PI * 2); ctx.fill();
    let name = 'reposo', time = game.time;
    if (p.hurtFlash > 0) { name = 'dano'; time = 0.2 - p.hurtFlash; }
    else if (p.skillT > 0) { name = 'lanzar'; time = 0.36 - p.skillT; }
    else if (p.moving) { name = 'caminar'; time = p.walk / 9; }
    else if (p.castT > 0) { name = 'lanzar'; time = 0.36 - p.castT; }
    putHero(ctx, asset, p.x, p.y, dir, name, time, blink ? 0.35 : 1, p.hurtFlash > 0 ? 0.45 : 0);
  } else if (!blink) {
    drawSilhouette(ctx, p.cls.look, p.x, p.y, 1, p.walk, p.moving, p.facing.x < 0 ? -1 : 1, p.hurtFlash > 0);
  }
  if (p.hp < p.stats.maxHp) {
    ctx.fillStyle = 'rgba(0,0,0,0.6)'; ctx.beginPath(); ctx.roundRect(p.x - 17, p.y + 24, 34, 5, 2); ctx.fill();
    ctx.fillStyle = p.hp / p.stats.maxHp > 0.3 ? '#66bb6a' : '#ef5350';
    ctx.beginPath(); ctx.roundRect(p.x - 16, p.y + 25, 32 * (p.hp / p.stats.maxHp), 3, 1); ctx.fill();
  }
}

function drawAltarLabels(ctx, game) {
  const p = game.player;
  ctx.textAlign = 'center';
  ctx.font = `bold ${Math.round(12 * game.settings.textScale)}px "Nunito", sans-serif`;
  for (const a of game.altars) {
    if (Math.hypot(p.x - a.x, p.y - a.y) > 420) continue;
    const s = tr(altarLabel(a));
    ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(0,0,0,0.75)'; ctx.strokeText(s, a.x, a.y - 58);
    ctx.fillStyle = a.color; ctx.fillText(s, a.x, a.y - 58);
  }
}

function drawTexts(ctx, game) {
  drawAltarLabels(ctx, game);
  ctx.textAlign = 'center';
  for (const t of game.texts) {
    const s = tr(t.text);
    const k = t.t / t.life;
    const scale = k < 0.15 ? 1 + (0.15 - k) * 3 : 1;
    ctx.globalAlpha = 1 - k;
    ctx.font = `bold ${Math.round(t.size * scale)}px "Nunito", sans-serif`;
    ctx.fillStyle = '#000';
    ctx.fillText(s, t.x + 1, t.y + 1);
    ctx.fillStyle = t.color;
    ctx.fillText(s, t.x, t.y);
  }
  ctx.globalAlpha = 1;
}
