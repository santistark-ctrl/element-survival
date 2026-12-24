// Idiomas. El juego está escrito en español; acá se traduce al mostrarlo:
//   · la interfaz (DOM) se traduce sola: un observador mira cada texto que aparece;
//   · lo que se dibuja en el canvas pasa por tr().
// El diccionario (src/lang/en.js) usa # en lugar de los números, así "+10% de daño" y "+20% de daño" son una sola entrada.
import { TEXTS, PATTERNS } from './lang/en.js';

let lang = 'es';
const dict = new Map(TEXTS.trim().split('\n').map((l) => { const i = l.indexOf(' | '); return [l.slice(0, i).trim(), l.slice(i + 3).trim()]; }));
const cache = new Map();
export const missing = new Set(); // textos sin traducir (para revisar durante el desarrollo)

export const getLang = () => lang;
export const locale = () => (lang === 'en' ? 'en-US' : 'es-AR');

const NUM = /\d+(?:[.,]\d+)*/g;
const LETTER = /[a-záéíóúüñ]/i;

// Traduce un texto normalizado (números como #). Si no está entero, prueba patrones y partes.
function look(s) {
  if (!LETTER.test(s) || s.length === 1) return s;
  const d = dict.get(s);
  if (d !== undefined) return d;
  for (const [re, fn] of PATTERNS) {
    const m = s.match(re);
    if (!m) continue;
    const parts = m.slice(1).map((x) => (x === undefined ? '' : look(x)));
    if (!parts.includes(null)) return fn(...parts);
  }
  for (const sep of [' · ', ', ', ': ', '. ']) {
    if (!s.includes(sep)) continue;
    const parts = s.split(sep).map(look);
    if (!parts.includes(null)) return parts.join(sep);
  }
  return null;
}

export function tr(text) {
  if (lang === 'es' || typeof text !== 'string') return text;
  const hit = cache.get(text);
  if (hit !== undefined) return hit;
  const [, a, body, b] = text.match(/^(\s*)([\s\S]*?)(\s*)$/);
  let out = text;
  if (LETTER.test(body)) {
    const nums = body.match(NUM) || [];
    const t = look(body.replace(/\s+/g, ' ').replace(NUM, '#'));
    if (t === null) missing.add(body);
    else { let i = 0; out = a + t.replace(/#/g, () => (nums[i++] || '').replace(/^[1-9]\d{0,2}(\.\d{3})+$/, (n) => n.replace(/\./g, ','))) + b; }
  }
  if (cache.size > 4000) cache.clear();
  cache.set(text, out);
  return out;
}

// ─── Interfaz ───
const nodes = new WeakMap(); // nodo de texto → { src, out }
function fix(n) {
  const st = nodes.get(n), src = st && n.data === st.out ? st.src : n.data;
  const out = tr(src);
  if (out === n.data && (!st || st.out === out)) { if (st) st.src = src; return; }
  nodes.set(n, { src, out });
  if (n.data !== out) n.data = out;
}
function walk(root) {
  if (root.nodeType === 3) { fix(root); return; }
  if (root.nodeType !== 1 || root.tagName === 'SCRIPT' || root.tagName === 'STYLE') return;
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) fix(n);
  for (const el of [root, ...root.querySelectorAll('[title]')]) {
    if (!el.title) continue;
    if (el.dataset.t === undefined) el.dataset.t = el.title;
    el.title = tr(el.dataset.t);
  }
}

let observer = null;
export function setLang(l) {
  lang = l === 'en' ? 'en' : 'es';
  cache.clear();
  document.documentElement.lang = lang;
  if (!observer) observer = new MutationObserver((list) => {
    if (lang === 'es') return;
    for (const m of list) if (m.type === 'characterData') fix(m.target); else for (const n of m.addedNodes) walk(n);
  });
  observer.disconnect();
  walk(document.body);
  observer.observe(document.body, { childList: true, subtree: true, characterData: true });
}

// Idioma para quien nunca eligió: el del navegador.
export const defaultLang = () => (/^es/i.test(navigator.language || 'es') ? 'es' : 'en');
