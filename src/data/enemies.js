// Enemigos. Vienen en enjambres grandes: poca vida individual, poca XP cada uno.
// Sus estadísticas escalan con el tiempo (ver Game.difficulty()).
//
// shape: orb | blob | wings | ghost | square | tri | spider | eye | skull | star | crystal | worm | demon | beetle | mushroom | jelly
// Comportamientos opcionales:
//   ghost: true                        atraviesa (visual translúcido)
//   armor: n                           reduce n de daño por golpe
//   dash: { cd, speed, dur, range }    embiste al jugador
//   shoot: { cd, speed, dmg, range, count, spread }  dispara proyectiles
//   summon: { type, count, every }     invoca (jefes)
//   heal: { every, r, pct }            cura a los enemigos cercanos (pct de su vida máxima)
//   guard: { r, reduce }                los enemigos cercanos reciben menos daño (él no)
//   split: { type, count }              al morir se divide
//   flank: true                         rodea al jugador en vez de ir derecho
//   keep: n                             se queda a esa distancia
//   fuse: { r, dmg, delay }             se enciende al lado del jugador y explota
//   ring: true / spikes: n             detalles visuales de las esferas
export const ENEMY_TYPES = {
  // ─── Esferas (estilo Magic Survival) ───
  orbe_azul:     { name: 'Esfera azul',     hp: 8,   speed: 95,  damage: 4,  size: 14, xp: 0.4, color: '#2979ff', shape: 'orb', eyeColor: '#ffffff' },
  orbe_verde:    { name: 'Esfera verde',    hp: 16,  speed: 75,  damage: 6,  size: 17, xp: 0.8, color: '#43a047', shape: 'orb' },
  orbe_rojo:     { name: 'Esfera roja',     hp: 20,  speed: 130, damage: 8,  size: 16, xp: 1.2, color: '#e53935', shape: 'orb', spikes: 8 },
  orbe_violeta:  { name: 'Esfera violeta',  hp: 18,  speed: 65,  damage: 7,  size: 17, xp: 1.2, color: '#8e24aa', shape: 'orb', ring: true,
                   shoot: { cd: 2.8, speed: 200, dmg: 6, range: 380, count: 1 } },
  orbe_dorado:   { name: 'Esfera dorada',   hp: 60,  speed: 55,  damage: 12, size: 24, xp: 2.5, color: '#ffb300', shape: 'orb', ring: true, spikes: 6 },
  orbe_negro:    { name: 'Esfera negra',    hp: 120, speed: 45,  damage: 18, size: 32, xp: 4,   color: '#37474f', shape: 'orb', ring: true, armor: 2, eyeColor: '#ff1744' },
  esfera_gemela: { name: 'Esfera gemela',   hp: 26,  speed: 85,  damage: 8,  size: 18, xp: 1.6, color: '#00acc1', shape: 'orb', ring: true,
                   split: { type: 'orbe_azul', count: 2 } },

  // ─── Monstruos ───
  limo:       { name: 'Limo',        hp: 9,   speed: 65,  damage: 5,  size: 17, xp: 0.4, color: '#7cb342', shape: 'blob' },
  larva:      { name: 'Larva',       hp: 5,   speed: 110, damage: 3,  size: 11, xp: 0.3, color: '#c0ca33', shape: 'worm' },
  murcielago: { name: 'Murciélago',  hp: 6,   speed: 150, damage: 4,  size: 12, xp: 0.4, color: '#795548', shape: 'wings' },
  arana:      { name: 'Araña',       hp: 16,  speed: 95,  damage: 8,  size: 14, xp: 0.8, color: '#4e342e', shape: 'spider' },
  hongo:      { name: 'Hongo',       hp: 24,  speed: 40,  damage: 7,  size: 17, xp: 1.2, color: '#ab47bc', shape: 'mushroom',
                shoot: { cd: 3.2, speed: 150, dmg: 5, range: 340, count: 3, spread: 50 } },
  lobo:       { name: 'Lobo',        hp: 26,  speed: 120, damage: 12, size: 17, xp: 1.2, color: '#a1887f', shape: 'tri', flank: true,
                dash: { cd: 3.5, speed: 380, dur: 0.4, range: 320 } },
  serpiente:  { name: 'Serpiente',   hp: 20,  speed: 135, damage: 10, size: 14, xp: 1.2, color: '#2e7d32', shape: 'worm' },
  espectro:   { name: 'Espectro',    hp: 20,  speed: 105, damage: 10, size: 17, xp: 1.2, color: '#9575cd', shape: 'ghost', ghost: true },
  ojo:        { name: 'Ojo errante', hp: 30,  speed: 60,  damage: 9,  size: 18, xp: 1.6, color: '#d81b60', shape: 'eye',
                shoot: { cd: 2.4, speed: 240, dmg: 7, range: 420, count: 1 } },
  calavera:   { name: 'Calavera',    hp: 22,  speed: 140, damage: 11, size: 15, xp: 1.6, color: '#e0e0e0', shape: 'skull', eyeColor: '#69f0ae', flank: true },
  medusa:     { name: 'Medusa',      hp: 45,  speed: 50,  damage: 10, size: 23, xp: 2,   color: '#26c6da', shape: 'jelly' },
  estrella:   { name: 'Estrella',    hp: 36,  speed: 90,  damage: 12, size: 17, xp: 2,   color: '#fdd835', shape: 'star' },
  golem:      { name: 'Gólem',       hp: 80,  speed: 42,  damage: 18, size: 28, xp: 2.5, color: '#78909c', shape: 'square', armor: 1, eyeColor: '#ffb300' },
  escarabajo: { name: 'Escarabajo',  hp: 60,  speed: 70,  damage: 13, size: 20, xp: 2.5, color: '#1565c0', shape: 'beetle', armor: 3 },
  cristal:    { name: 'Cristal',     hp: 90,  speed: 55,  damage: 16, size: 23, xp: 3,   color: '#4dd0e1', shape: 'crystal', armor: 2 },
  sombra:     { name: 'Sombra',      hp: 40,  speed: 150, damage: 14, size: 17, xp: 2.5, color: '#4527a0', shape: 'ghost', ghost: true, flank: true, eyeColor: '#ea80fc' },
  gargola:    { name: 'Gárgola',     hp: 75,  speed: 95,  damage: 18, size: 22, xp: 3,   color: '#607d8b', shape: 'wings', eyeColor: '#ffab40',
                dash: { cd: 4, speed: 420, dur: 0.45, range: 380 } },
  // ─── Volcán ───
  salamandra:  { name: 'Salamandra',   hp: 14,  speed: 140, damage: 7,  size: 13, xp: 0.6, color: '#ff7043', shape: 'worm', flank: true },
  magmoide:    { name: 'Magmoide',     hp: 40,  speed: 55,  damage: 11, size: 21, xp: 1.8, color: '#e64a19', shape: 'blob', armor: 1, split: { type: 'salamandra', count: 2 },
                 shoot: { cd: 3.4, speed: 190, dmg: 8, range: 380, count: 3, spread: 40 } },
  diablillo:   { name: 'Diablillo',    hp: 30,  speed: 125, damage: 12, size: 15, xp: 1.4, color: '#ff5722', shape: 'demon', eyeColor: '#ffeb3b',
                 dash: { cd: 3.2, speed: 400, dur: 0.35, range: 300 } },
  // ─── Glaciar ───
  pinguino:    { name: 'Pingüino de escarcha', hp: 10, speed: 100, damage: 5, size: 13, xp: 0.5, color: '#4fc3f7', shape: 'blob', eyeColor: '#0d47a1' },
  espiritu_hielo: { name: 'Espíritu helado', hp: 28, speed: 80, damage: 9, size: 17, xp: 1.4, color: '#80deea', shape: 'ghost', ghost: true, eyeColor: '#01579b',
                 shoot: { cd: 3.0, speed: 220, dmg: 7, range: 420, count: 1 } },
  yeti:        { name: 'Yeti',         hp: 110, speed: 60,  damage: 20, size: 29, xp: 3.5, color: '#90a4ae', shape: 'square', armor: 2, eyeColor: '#4fc3f7',
                 dash: { cd: 5, speed: 360, dur: 0.5, range: 360 } },
  // ─── Abismo ───
  devorador:   { name: 'Devorador',    hp: 42,  speed: 90,  damage: 14, size: 20, xp: 2,   color: '#6a1b9a', shape: 'eye', eyeColor: '#ea80fc',
                 dash: { cd: 3.8, speed: 420, dur: 0.4, range: 340 } },
  vacuo:       { name: 'Vacuo',        hp: 70,  speed: 70,  damage: 16, size: 22, xp: 2.5, color: '#311b92', shape: 'crystal', armor: 2,
                 shoot: { cd: 3, speed: 210, dmg: 10, range: 450, count: 4, spread: 360 } },

  demonio:    { name: 'Demonio',     hp: 95,  speed: 80,  damage: 19, size: 27, xp: 4.5,  color: '#c62828', shape: 'demon',
                shoot: { cd: 3.5, speed: 240, dmg: 9, range: 450, count: 3, spread: 40 } },
  // ─── De apoyo: aparecen de a pocos en cualquier mapa (ver SPECIALS) ───
  curandero:    { name: 'Chamán',       hp: 70,  speed: 80,  damage: 6,  size: 20, xp: 4, color: '#66bb6a', shape: 'mushroom', keep: 300, heal: { every: 2.5, r: 170, pct: 0.18 } },
  guardian:     { name: 'Guardián',     hp: 150, speed: 62,  damage: 14, size: 26, xp: 5, color: '#5c8fd6', shape: 'square', armor: 2, guard: { r: 150, reduce: 0.6 } },
  limo_gigante: { name: 'Limo madre',   hp: 140, speed: 55,  damage: 14, size: 32, xp: 4, color: '#4fb08a', shape: 'blob', split: { type: 'limo', count: 4 } },
  bomba:        { name: 'Calabomba',    hp: 34,  speed: 165, damage: 6,  size: 17, xp: 2, color: '#ff7a1a', shape: 'orb', fuse: { r: 105, dmg: 26, delay: 0.8 } },
};

// Cuándo empiezan a aparecer los de apoyo (minuto), con qué peso y cuántos puede haber vivos a la vez.
export const SPECIALS = [
  { type: 'limo_gigante', from: 2,   weight: 3, max: 6 },
  { type: 'bomba',        from: 3.5, weight: 4, max: 8 },
  { type: 'curandero',    from: 5,   weight: 3, max: 5 },
  { type: 'guardian',     from: 7,   weight: 3, max: 5 },
];

// Jefes. Aparecen cada 6 minutos (4 por mapa) y sueltan un cofre mítico y un orbe rojo.
// Si siguen vivos después de 75 s se enfurecen; si quedan muy lejos reaparecen cerca.
export const BOSSES = {
  titan_roca:       { name: 'Titán de Roca',    hp: 2500, speed: 70,  damage: 35, size: 66, xp: 60,  color: '#78909c', shape: 'square', armor: 3, eyeColor: '#ffb300',
                      dash: { cd: 6, speed: 300, dur: 0.6, range: 500 } },
  reina_murcielago: { name: 'Reina Murciélago', hp: 3200, speed: 130, damage: 30, size: 55, xp: 80,  color: '#5d4037', shape: 'wings',
                      summon: { type: 'murcielago', count: 8, every: 7 } },
  ojo_ancestral:    { name: 'Ojo Ancestral',    hp: 3800, speed: 60,  damage: 30, size: 60, xp: 100, color: '#d81b60', shape: 'eye',
                      shoot: { cd: 1.8, speed: 280, dmg: 14, range: 600, count: 5, spread: 70 } },
  coloso_espectral: { name: 'Coloso Espectral', hp: 4500, speed: 90,  damage: 45, size: 76, xp: 120, color: '#7e57c2', shape: 'ghost', ghost: true, eyeColor: '#ea80fc',
                      summon: { type: 'espectro', count: 5, every: 9 } },
  orbe_primordial:  { name: 'Esfera Primordial', hp: 5500, speed: 75, damage: 40, size: 80, xp: 140, color: '#ffb300', shape: 'orb', ring: true, spikes: 10,
                      summon: { type: 'orbe_rojo', count: 6, every: 7 }, shoot: { cd: 2.5, speed: 220, dmg: 15, range: 520, count: 8, spread: 360 } },
  dragon_igneo:     { name: 'Dragón Ígneo',     hp: 4200, speed: 110, damage: 38, size: 70, xp: 110, color: '#d84315', shape: 'wings', eyeColor: '#ffeb3b',
                      shoot: { cd: 2.2, speed: 260, dmg: 16, range: 560, count: 5, spread: 60 }, dash: { cd: 6.5, speed: 340, dur: 0.6, range: 520 } },
  gigante_escarcha: { name: 'Gigante de Escarcha', hp: 5200, speed: 65, damage: 42, size: 80, xp: 130, color: '#4fc3f7', shape: 'crystal', armor: 3,
                      summon: { type: 'pinguino', count: 10, every: 8 }, shoot: { cd: 2.8, speed: 200, dmg: 14, range: 520, count: 10, spread: 360 } },
  heraldo_vacio:    { name: 'Heraldo del Vacío', hp: 6000, speed: 85, damage: 44, size: 78, xp: 150, color: '#4a148c', shape: 'orb', ring: true, spikes: 12, eyeColor: '#ea80fc',
                      summon: { type: 'esfera_gemela', count: 8, every: 7 }, shoot: { cd: 2.3, speed: 240, dmg: 16, range: 560, count: 8, spread: 360 },
                      dash: { cd: 7, speed: 330, dur: 0.6, range: 560 } },
  // Jefe final de los 30 minutos: al matarlo se gana la partida.
  avatar_ruina:     { name: 'Avatar de la Ruina', hp: 16000, speed: 85, damage: 42, size: 92, xp: 500, color: '#263238', shape: 'demon', eyeColor: '#ff1744', armor: 4, final: true,
                      summon: { type: 'demonio', count: 2, every: 12 }, shoot: { cd: 2.2, speed: 260, dmg: 18, range: 650, count: 6, spread: 90 },
                      dash: { cd: 7, speed: 320, dur: 0.7, range: 600 } },
};
