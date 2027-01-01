// Íconos de la interfaz. Los datos del juego siguen usando emojis: acá se traducen a los
// dibujos de assets/icons/iconos.png. Si la lámina no está, queda a la vista el emoji.
import { ASSETS } from './assets.js';

const POR_EMOJI = {
  '🔥': 'fuego', '💧': 'agua', '🪨': 'tierra', '🌪': 'aire', '✨': 'luz', '🌑': 'oscuridad',
  '🌿': 'naturaleza', '⚡': 'rayo', '❄': 'hielo', '🩸': 'sangre', '⚙': 'metal', '🏜': 'arena',
  '🌋': 'lava', '👻': 'espiritu', '🔮': 'energia', '🕳': 'vacio', '☠': 'veneno', '💥': 'estallido',
  '🌊': 'marea', '💨': 'rafaga_veloz', '🧱': 'muralla', '🌞': 'destello_cegador', '⚔': 'dano', '❤': 'vida',
  '👟': 'velocidad', '💗': 'corazones', '🔍': 'area', '⏳': 'recarga', '🛡': 'defensa', '🍀': 'suerte',
  '🧲': 'iman', '📖': 'sabiduria', '🎯': 'punteria', '🕯': 'duracion', '🪙': 'oro', '🎲': 'dado',
  '🕊': 'paloma', '☄': 'meteoros', '🌫': 'niebla', '👾': 'enemigos', '💎': 'gemas', '🥾': 'pasos',
  '🏆': 'trofeo', '💀': 'calavera', '👑': 'corona', '⭐': 'estrella', '🌟': 'definitiva', '🎒': 'mochila',
  '🌈': 'arcoiris', '🌌': 'galaxia', '🗺': 'mapa', '🎮': 'mando', '🎓': 'birrete', '🛠': 'herramientas',
  '⏱': 'tiempo', '🔒': 'candado', '✅': 'listo', '🧩': 'combinacion', '🎁': 'cofre', '❔': 'duda',
  '👹': 'jefe', '⚖': 'balanza', '🚫': 'destierro', '🎨': 'paleta',
};

const limpio = (emoji) => emoji.replace(/\uFE0F/g, '');
export const iconId = (emoji) => POR_EMOJI[limpio(emoji)];

// HTML de un ícono. `id` elige un dibujo puntual cuando el emoji no alcanza para distinguirlo.
export const icon = (emoji, id = iconId(emoji)) => `<i class="ico" data-i="${id || ''}">${emoji}</i>`;
export const itemIcon = (item) => icon(item.icon, `i_${item.id}`);

const lamina = () => { const e = ASSETS.get('icons', 'iconos'); return e && e.ids ? e : null; };

// Una regla CSS por ícono: así también cambian los que ya estaban en pantalla al cargar la lámina.
export function installIcons() {
  const e = lamina();
  if (!e) return;
  const pos = (i, n) => (n > 1 ? (i / (n - 1)) * 100 : 0).toFixed(3) + '%';
  const st = document.createElement('style');
  st.textContent = `${e.ids.map((id) => `.ico[data-i="${id}"]`).join(',')} { width: var(--ico, 1.4em); height: var(--ico, 1.4em); overflow: hidden; text-indent: 200%; white-space: nowrap; background: url("${e.img.src}") 0 0 / ${e.frames * 100}% ${e.rows * 100}% no-repeat; }\n`
    + e.ids.map((id, i) => `.ico[data-i="${id}"] { background-position: ${pos(i % e.frames, e.frames)} ${pos(Math.floor(i / e.frames), e.rows)}; }`).join('\n');
  document.head.appendChild(st);
}

// Lo mismo sobre el canvas, centrado en (x, y). Devuelve false si no hay dibujo.
export function drawIcon(ctx, id, x, y, size = 24) {
  const e = lamina();
  const i = e ? e.ids.indexOf(id) : -1;
  if (i < 0) return false;
  const smooth = ctx.imageSmoothingEnabled;
  ctx.imageSmoothingEnabled = size < e.fw;
  ctx.drawImage(e.img, (i % e.frames) * e.fw, Math.floor(i / e.frames) * e.fh, e.fw, e.fh, x - size / 2, y - size / 2, size, size);
  ctx.imageSmoothingEnabled = smooth;
  return true;
}
