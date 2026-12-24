// Levanta el juego real en Node, sin navegador: el DOM, el canvas y el sonido son objetos vacíos.
const nada = () => new Proxy(function () {}, {
  get(t, k) {
    if (k === Symbol.toPrimitive) return () => 0;
    if (k === Symbol.iterator) return function* () {};
    if (k === 'length') return 0;
    if (k in t && k !== 'name') return t[k];
    return (t[k] = nada());
  },
  set(t, k, v) { t[k] = v; return true; },
  apply: () => nada(),
  construct: () => nada(),
  has: () => true,
});
const g = globalThis;
const guardado = {};
g.window = g;
g.innerWidth = 1280; g.innerHeight = 720;
g.addEventListener = () => {};
g.document = nada();
g.localStorage = { getItem: (k) => guardado[k] ?? null, setItem: (k, v) => { guardado[k] = String(v); }, removeItem: (k) => { delete guardado[k]; } };
Object.defineProperty(g, 'navigator', { value: { language: 'es', maxTouchPoints: 0 }, configurable: true });
g.requestAnimationFrame = () => 0;
g.CanvasRenderingContext2D = class { get globalAlpha() { return 1; } set globalAlpha(v) {} };
g.Image = function () { return nada(); };
g.MutationObserver = class { observe() {} disconnect() {} };
g.fetch = async () => { throw new Error('sin red'); };

// azar con semilla, para poder repetir una partida
export function sembrar(n) {
  let a = n >>> 0;
  Math.random = () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
sembrar(1);

const raiz = process.env.JUEGO || new URL('../../', import.meta.url).pathname;
const adv = console.warn; console.warn = () => {};
await import(raiz + 'src/main.js');
console.warn = adv;
export const game = g.game;
export const mod = (f) => import(raiz + 'src/' + f);

// la interfaz y el sonido no hacen nada; las cartas las elige el bot
export const mesa = { cartas: null, elegir: null };
game.ui = new Proxy({}, { get(t, k) {
  if (k === 'showLevelUp') return (n, o, f) => { mesa.cartas = o; mesa.elegir = f; };
  if (k === 'showChest') return (r, o, b, f) => { mesa.cartas = o; mesa.elegir = f; };
  return () => {};
} });
game.audio = new Proxy({}, { get: (t, k) => (k === 'intensity' || k === 'bossMode' ? t[k] : () => {}), set: (t, k, v) => { t[k] = v; return true; } });
game.particles.emit = game.particles.emitElement = () => {};
game.settings.damageNumbers = false; game.settings.hitStop = false;
