// Teclas configurables. Las flechas y Escape funcionan siempre, además de lo que se elija acá.
export const DEFAULT_KEYS = { up: 'KeyW', down: 'KeyS', left: 'KeyA', right: 'KeyD', skill: 'Space', reroll: 'KeyR', banish: 'KeyB', skip: 'KeyX', pause: 'KeyP' };
export const KEY_ACTIONS = [
  ['up', 'Arriba'], ['down', 'Abajo'], ['left', 'Izquierda'], ['right', 'Derecha'], ['skill', 'Habilidad'],
  ['reroll', 'Cambiar cartas'], ['banish', 'Desterrar carta'], ['skip', 'Saltar nivel'], ['pause', 'Pausa'],
];
// Teclas que ya tienen un uso fijo.
export const RESERVED_KEYS = new Set(['Escape', 'Enter', 'Tab', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Digit1', 'Digit2', 'Digit3', 'Digit4', 'MetaLeft', 'MetaRight', 'F5', 'F11', 'F12']);

const NAMES = { Space: 'Espacio', ShiftLeft: 'Shift', ShiftRight: 'Shift der.', ControlLeft: 'Ctrl', ControlRight: 'Ctrl der.', AltLeft: 'Alt', AltRight: 'Alt der.', Backspace: 'Borrar', CapsLock: 'Bloq Mayús', Semicolon: 'Ñ / ;', Comma: ',', Period: '.', Minus: '-', Slash: '/' };
export const keyName = (code) => NAMES[code] || code.replace(/^Key|^Digit/, '').replace(/^Numpad/, 'Num ');
