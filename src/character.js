// Personaje con vestimenta por clase. Se dibuja con degradados (luz desde arriba a la
// izquierda) en un lienzo aparte al doble de resolución y después se le agrega contorno
// y luz de borde, para que tenga volumen y se despegue del suelo.
import { drawGlow } from './sprites.js';
import { parseColor, mix, rgb, makeCanvas } from './gfx.js';

const TAU = Math.PI * 2;
const SZ = 46; // medio lado del lienzo en unidades del personaje
const IVORY = [255, 236, 205], INK = [14, 9, 24];
const bufs = new Map();
function buffers(res) {
  let b = bufs.get(res);
  if (!b) {
    const n = SZ * 2 * res;
    const mk = () => { const c = makeCanvas(n, n); return [c, c.getContext('2d')]; };
    const [a, ax] = mk(), [s, sx] = mk(), [o, ox] = mk();
    b = { n, a, ax, s, sx, o, ox };
    bufs.set(res, b);
  }
  return b;
}

const HAIR = { flames: '#3a1712', sash: '#13243f', staff: '#5a3d1e', pads: '#2a1c14', halo: '#9a7434', hood: '#1a0f33' };
const lin = (x, x0, y0, x1, y1, stops) => { const g = x.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, c]) => g.addColorStop(o, c)); return g; };

function pose(t, moving) {
  return {
    swing: moving ? Math.sin(t) * 6 : 0,
    bob: moving ? Math.abs(Math.sin(t)) * 2.2 : Math.sin(t * 0.5) * 0.8,
    breathe: moving ? 0 : Math.sin(t * 0.5) * 0.4,
    flutter: Math.sin(t * 0.9) * (moving ? 3 : 1.2),
  };
}

function figure(x, look, t, moving, dir) {
  const { swing, bob, breathe, flutter } = pose(t, moving);
  const C = parseColor(look.cloth), A = parseColor(look.accent), TR = parseColor(look.trim);
  const cL = rgb(mix(C, IVORY, 0.28)), cM = rgb(C), cD = rgb(mix(C, INK, 0.5)), cDD = rgb(mix(C, INK, 0.75));
  const pants = rgb(mix(C, INK, 0.72)), boot = rgb(mix(look.feature === 'pads' ? [70, 50, 34] : [52, 36, 28], C, 0.15));
  const face = mix(C, INK, 0.82);
  const hair = HAIR[look.feature] || rgb(mix(C, INK, 0.7));
  x.lineCap = 'round'; x.lineJoin = 'round';
  x.translate(0, -bob);
  x.scale(dir, 1);

  // capa detrás (ondea), con forro del color de acento
  x.fillStyle = lin(x, -8, -10, -14, 18, [[0, cD], [1, cDD]]);
  x.beginPath();
  x.moveTo(-7, -10);
  x.quadraticCurveTo(-17 - flutter, 2, -14 - flutter * 1.6, 17 + flutter * 0.4);
  x.quadraticCurveTo(-8, 15, -2, 13);
  x.closePath(); x.fill();
  x.strokeStyle = rgb(A, 0.55); x.lineWidth = 1.2;
  x.beginPath(); x.moveTo(-14 - flutter * 1.6, 17 + flutter * 0.4); x.quadraticCurveTo(-8, 15, -2, 13); x.stroke();

  // bastón detrás (viento)
  if (look.feature === 'staff') {
    x.strokeStyle = lin(x, -14, 0, -8, 0, [[0, '#7a5638'], [1, '#3a2618']]); x.lineWidth = 3;
    x.beginPath(); x.moveTo(-13, -28); x.quadraticCurveTo(-12, -4, -9, 21); x.stroke();
    x.strokeStyle = '#2a1a10'; x.lineWidth = 1.2;
    x.beginPath(); x.moveTo(-15, -26); x.quadraticCurveTo(-13, -29, -11, -26); x.stroke();
    const g = x.createRadialGradient(-14.5, -31.5, 0.5, -13.5, -30, 4.5);
    g.addColorStop(0, rgb(mix(A, IVORY, 0.5))); g.addColorStop(0.6, rgb(A)); g.addColorStop(1, rgb(mix(A, INK, 0.5)));
    x.fillStyle = g; x.beginPath(); x.arc(-13.5, -30, 4, 0, TAU); x.fill();
  }

  // piernas y botas
  for (const s of [-1, 1]) {
    const fx = s * 4 + (s < 0 ? swing : -swing);
    x.strokeStyle = s < 0 ? pants : rgb(mix(parseColor(pants), IVORY, 0.08)); x.lineWidth = 5.5;
    x.beginPath(); x.moveTo(s * 4, 6); x.lineTo(fx, 17); x.stroke();
    x.fillStyle = lin(x, fx - 4, 15, fx + 4, 21, [[0, rgb(mix(parseColor(boot), IVORY, 0.25))], [1, rgb(mix(parseColor(boot), INK, 0.5))]]);
    x.beginPath(); x.ellipse(fx + 0.8, 18.8, 4.4, 2.6, 0, 0, TAU); x.fill();
    x.fillStyle = rgb(TR, 0.7); x.fillRect(fx - 3, 15.5, 6, 1.2);
  }

  // brazo trasero
  x.strokeStyle = cD; x.lineWidth = 4.5;
  x.beginPath(); x.moveTo(-6, -6); x.lineTo(-10 - swing * 0.4, 4); x.stroke();
  x.fillStyle = rgb(face); x.beginPath(); x.arc(-10 - swing * 0.4, 5.5, 2.1, 0, TAU); x.fill();

  // túnica con volumen y pliegues
  x.fillStyle = lin(x, -10, -12, 11, 13, [[0, cL], [0.45, cM], [1, cD]]);
  x.beginPath();
  x.moveTo(-8, -10 - breathe); x.quadraticCurveTo(0, -12 - breathe, 8, -10 - breathe);
  x.quadraticCurveTo(10, 1, 12, 12); x.quadraticCurveTo(0, 14.5, -12, 12);
  x.quadraticCurveTo(-10, 1, -8, -10 - breathe);
  x.closePath(); x.fill();
  x.strokeStyle = rgb(mix(C, INK, 0.6), 0.55); x.lineWidth = 1;
  x.beginPath(); x.moveTo(-5, 5); x.quadraticCurveTo(-6, 9, -7, 12.5); x.moveTo(5, 5); x.quadraticCurveTo(6.5, 9, 7, 13); x.stroke();
  x.strokeStyle = rgb(TR); x.lineWidth = 1.6;
  x.beginPath(); x.moveTo(-12, 12); x.quadraticCurveTo(0, 14.5, 12, 12); x.stroke();
  x.beginPath(); x.moveTo(1, -10); x.lineTo(1, 12.5); x.stroke();
  // cuello
  x.fillStyle = cD; x.beginPath(); x.ellipse(0, -10 - breathe, 5, 2, 0, 0, TAU); x.fill();

  // cinturón con hebilla metálica
  x.fillStyle = lin(x, 0, 0.5, 0, 4.5, [[0, rgb(mix(C, INK, 0.55))], [1, rgb(mix(C, INK, 0.8))]]);
  x.beginPath(); x.roundRect(-10, 0.5, 20, 3.6, 1.5); x.fill();
  x.fillStyle = lin(x, -2, 0, 2, 5, [[0, rgb(mix(TR, IVORY, 0.35))], [1, rgb(mix(TR, INK, 0.45))]]);
  x.beginPath(); x.roundRect(-2, 0, 4.5, 4.6, 1); x.fill();

  // rasgos de clase
  if (look.feature === 'sash') {
    x.strokeStyle = lin(x, -8, -6, 12, 18, [[0, rgb(mix(A, IVORY, 0.2))], [1, rgb(mix(A, INK, 0.35))]]); x.lineWidth = 3.2;
    x.beginPath(); x.moveTo(-8, -7); x.quadraticCurveTo(2, 2, 9, 8); x.stroke();
    x.beginPath(); x.moveTo(9, 8); x.quadraticCurveTo(14, 12 + flutter * 0.5, 12, 19 + flutter * 0.3); x.stroke();
  } else if (look.feature === 'pads') {
    for (const px of [-14.5, 6.5]) {
      x.fillStyle = lin(x, px, -14, px + 8, -5, [[0, rgb(mix(A, IVORY, 0.25))], [1, rgb(mix(A, INK, 0.5))]]);
      x.beginPath(); x.moveTo(px, -6); x.quadraticCurveTo(px + 1, -14, px + 4, -14); x.quadraticCurveTo(px + 8, -13, px + 8, -6); x.closePath(); x.fill();
      x.strokeStyle = rgb(mix(A, INK, 0.6)); x.lineWidth = 0.8;
      x.beginPath(); x.moveTo(px + 2, -11); x.lineTo(px + 4, -8); x.lineTo(px + 6.5, -10); x.stroke();
      x.fillStyle = rgb(TR, 0.8); x.beginPath(); x.ellipse(px + 3, -12.5, 2, 0.9, -0.4, 0, TAU); x.fill();
    }
  } else if (look.feature === 'flames') {
    for (const [fx, h] of [[-9, 6], [-5, 9], [-1, 6.5], [3, 9], [7, 6]]) {
      const fl = h + Math.sin(t * 2.5 + fx) * 1.5;
      x.fillStyle = lin(x, fx, -8, fx, -8 - fl, [[0, rgb(A)], [0.7, rgb(mix(A, [255, 210, 90], 0.5))], [1, 'rgba(255,200,80,0.2)']]);
      x.beginPath(); x.moveTo(fx - 2.2, -8); x.quadraticCurveTo(fx + 1.2, -8 - fl * 0.5, fx, -8 - fl); x.quadraticCurveTo(fx + 1.2, -8 - fl * 0.4, fx + 2.2, -8); x.fill();
    }
  }

  // brazo delantero con puño
  const hx = 10 + swing * 0.4, hy = 6;
  x.strokeStyle = cM; x.lineWidth = 4.5;
  x.beginPath(); x.moveTo(6, -6); x.lineTo(hx, hy - 1.5); x.stroke();
  x.strokeStyle = rgb(TR); x.lineWidth = 1.4;
  x.beginPath(); x.moveTo(hx - 2.2, hy - 3.2); x.lineTo(hx + 1.6, hy - 2.2); x.stroke();
  // energía elemental en la mano
  const eg = x.createRadialGradient(hx - 0.8, hy - 0.8, 0.3, hx, hy, 3.4);
  eg.addColorStop(0, rgb(mix(A, IVORY, 0.55))); eg.addColorStop(0.6, rgb(A)); eg.addColorStop(1, rgb(mix(A, INK, 0.3)));
  x.fillStyle = eg; x.beginPath(); x.arc(hx, hy, 3.1, 0, TAU); x.fill();

  // cabeza: cara en sombra (mago misterioso) con volumen
  const hy0 = -17 - breathe;
  const hg = x.createRadialGradient(-2.5, hy0 - 3, 1, 0, hy0, 8.5);
  hg.addColorStop(0, rgb(mix(face, IVORY, 0.22))); hg.addColorStop(0.7, rgb(face)); hg.addColorStop(1, rgb(mix(face, INK, 0.6)));
  x.fillStyle = hg; x.beginPath(); x.arc(0, hy0, 7.8, 0, TAU); x.fill();

  if (look.feature === 'hood') {
    x.fillStyle = lin(x, -10, -30, 10, -12, [[0, cL], [0.5, cM], [1, cD]]);
    x.beginPath(); x.moveTo(-10, -11); x.quadraticCurveTo(-10, -30, 2, -28.5); x.quadraticCurveTo(11.5, -26, 10, -11);
    x.lineTo(6.5, -11); x.quadraticCurveTo(5.5, -22, 0.5, -22.5); x.quadraticCurveTo(-5.5, -22, -6.5, -11); x.closePath(); x.fill();
    x.fillStyle = 'rgba(6,3,14,0.55)';
    x.beginPath(); x.moveTo(-6.5, -11); x.quadraticCurveTo(-5.5, -22, 0.5, -22.5); x.quadraticCurveTo(5.5, -22, 6.5, -11); x.closePath(); x.fill();
  } else if (look.feature === 'halo') {
    x.fillStyle = lin(x, -8, -27, 8, -14, [[0, rgb(mix(parseColor(hair), IVORY, 0.35))], [1, hair]]);
    x.beginPath(); x.moveTo(-8, -15); x.quadraticCurveTo(-9, -27, 1, -26.5); x.quadraticCurveTo(9.5, -26, 8.5, -16); x.quadraticCurveTo(4, -21, -1, -20); x.quadraticCurveTo(-5, -20, -8, -15); x.fill();
  } else {
    // pelo con mechón
    x.fillStyle = lin(x, -8, -28, 8, -14, [[0, rgb(mix(parseColor(hair), IVORY, 0.22))], [1, hair]]);
    x.beginPath(); x.moveTo(-8.5, -17); x.quadraticCurveTo(-3, -29, 8.5, -21); x.lineTo(9, -16.5); x.quadraticCurveTo(2, -21, -7, -14); x.closePath(); x.fill();
    x.beginPath(); x.moveTo(3.5, -23); x.quadraticCurveTo(8, -28, 10, -28); x.quadraticCurveTo(9, -24, 8.5, -19.5); x.closePath(); x.fill();
  }
  // ojos que brillan
  x.fillStyle = rgb(mix(A, IVORY, 0.35));
  x.beginPath(); x.ellipse(3, hy0, 1.5, 1.8, 0, 0, TAU); x.ellipse(6.5, hy0, 1.5, 1.8, 0, 0, TAU); x.fill();
  return { hx, hy, bob, breathe };
}

export function drawSilhouette(ctx, look, x, y, scale, t, moving, dir = 1, hurt = false) {
  const res = scale > 1.6 ? 4 : 2;
  const B = buffers(res), n = B.n;
  // 1) figura en el lienzo aparte
  const a = B.ax;
  a.setTransform(1, 0, 0, 1, 0, 0); a.clearRect(0, 0, n, n);
  a.setTransform(res, 0, 0, res, SZ * res, SZ * res);
  const info = figure(a, look, t, moving, dir);
  a.setTransform(1, 0, 0, 1, 0, 0);
  if (hurt) { a.globalCompositeOperation = 'source-atop'; a.fillStyle = 'rgba(190,30,30,0.6)'; a.fillRect(0, 0, n, n); a.globalCompositeOperation = 'source-over'; }
  // 2) luz de borde arriba a la izquierda
  const s = B.sx, o = B.ox;
  const C = parseColor(look.cloth);
  s.globalCompositeOperation = 'copy'; s.drawImage(B.a, 0, 0);
  s.globalCompositeOperation = 'source-in'; s.fillStyle = rgb(mix(parseColor(look.accent), IVORY, 0.55)); s.fillRect(0, 0, n, n);
  s.globalCompositeOperation = 'destination-out'; s.drawImage(B.a, res * 1.1, res * 1.3);
  a.globalAlpha = 0.6; a.globalCompositeOperation = 'source-atop'; a.drawImage(B.s, 0, 0);
  a.globalAlpha = 1; a.globalCompositeOperation = 'source-over';
  // 3) contorno oscuro del color de la ropa
  s.globalCompositeOperation = 'copy'; s.drawImage(B.a, 0, 0);
  s.globalCompositeOperation = 'source-in'; s.fillStyle = rgb(mix(C, INK, 0.85)); s.fillRect(0, 0, n, n);
  s.globalCompositeOperation = 'source-over';
  const w = res * 1.1;
  o.clearRect(0, 0, n, n);
  o.drawImage(B.s, w, 0);
  for (const [dx, dy] of [[-w, 0], [0, w], [0, -w], [w * 0.7, w * 0.7], [-w * 0.7, w * 0.7], [w * 0.7, -w * 0.7], [-w * 0.7, -w * 0.7]]) o.drawImage(B.s, dx, dy);
  o.drawImage(B.a, 0, 0);

  ctx.save();
  ctx.translate(x, y);
  ctx.scale(scale, scale);
  // sombra suave en el suelo
  const sg = ctx.createRadialGradient(0, 20.5, 0, 0, 20.5, 14);
  sg.addColorStop(0, 'rgba(4,2,10,0.55)'); sg.addColorStop(1, 'rgba(4,2,10,0)');
  ctx.save(); ctx.translate(0, 20.5); ctx.scale(1, 0.34); ctx.translate(0, -20.5);
  ctx.fillStyle = sg; ctx.beginPath(); ctx.arc(0, 20.5, 14, 0, TAU); ctx.fill();
  ctx.restore();
  ctx.drawImage(B.o, -SZ, -SZ, SZ * 2, SZ * 2);
  // brillos (mano, ojos, halo, gema del bastón)
  const ga = ctx.globalAlpha;
  ctx.translate(0, -info.bob); ctx.scale(dir, 1);
  drawGlow(ctx, info.hx, info.hy, 10, look.accent, (0.55 + Math.sin(t * 1.5) * 0.15) * ga);
  for (let i = 0; i < 3; i++) {
    const an = t * 0.8 + (i * TAU) / 3;
    ctx.fillStyle = look.trim; ctx.globalAlpha = 0.85 * ga;
    ctx.beginPath(); ctx.arc(info.hx + Math.cos(an) * 5.5, info.hy + Math.sin(an) * 3.2, 1, 0, TAU); ctx.fill();
  }
  ctx.globalAlpha = ga;
  drawGlow(ctx, 4.8, -17 - info.breathe, 6, look.accent, 0.4 * ga);
  if (look.feature === 'halo') {
    drawGlow(ctx, 0, -30, 13, look.accent, 0.4 * ga);
    ctx.strokeStyle = look.trim; ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.ellipse(0, -30 + Math.sin(t * 0.7), 8.5, 2.6, 0, 0, TAU); ctx.stroke();
    ctx.strokeStyle = look.accent; ctx.lineWidth = 0.9;
    ctx.beginPath(); ctx.ellipse(0, -30.6 + Math.sin(t * 0.7), 8.2, 2.2, 0, Math.PI, TAU); ctx.stroke();
  } else if (look.feature === 'staff') drawGlow(ctx, -13.5, -30, 9, look.accent, 0.5 * ga);
  ctx.restore();
}
