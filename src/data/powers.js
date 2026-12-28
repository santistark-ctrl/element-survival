// Definición de poderes (ataques elementales).
//
//   kind       -> comportamiento (ver src/powers.js):
//                 projectile | aura | orbit | strike | chain | nova | beam | wanderer | melee | pool | mine
//   base       -> estadísticas en nivel 1
//   growth     -> se suma a cada estadística por cada nivel a partir del 2
//   milestones -> bonificaciones puntuales en un nivel dado
//   traits     -> características nuevas: { at: nivel, id, name, desc, ...números }. `name` y `desc` salen en la carta
//                 ("NUEVO") y en el compendio; los números los usa src/powers.js según el `id`. Sin `at` (evoluciones)
//                 está activa siempre y usa los dibujos del poder `de`. `dmg` es la fracción del daño del poder.
//   maxLevel   -> nivel máximo (por defecto 8)
//   evolved    -> true si solo se obtiene por sinergia (no aparece al subir de nivel)
//
// Estados en `status`: burn:{dps,dur} poison:{dps,dur} wet:{dur} slow:{factor,dur} stun:{dur} curse:{dur}

const P = (o) => o;

export const POWERS = {
  // ═══════════ FUEGO ═══════════
  bola_fuego: P({ id: 'bola_fuego', element: 'fuego', name: 'Bola de fuego', kind: 'projectile', aim: 'nearest',
    desc: 'Lanza una bola de fuego al enemigo más cercano que lo deja ardiendo.',
    base: { damage: 16, cooldown: 0.92, speed: 430, count: 1, pierce: 0, size: 9, range: 650, knockback: 60, status: { burn: { dps: 4.6, dur: 3 } } },
    growth: { damage: 4.6 }, milestones: { 4: { cooldown: -0.07 }, 5: { cooldown: -0.07 }, 7: { cooldown: -0.07, size: 3 }, 8: { count: 1 } },
    traits: [
      { at: 3, id: 'explota', name: 'Estallido', desc: 'La bola explota al pegar y daña a los que están cerca.', radius: 54, dmg: 0.5 },
      { at: 6, id: 'llamas', name: 'Suelo en llamas', desc: 'Cada explosión deja el piso ardiendo unos segundos.', radius: 42, dmg: 0.06, dur: 2.5, tick: 0.5, max: 4 },
    ] }),
  anillo_fuego: P({ id: 'anillo_fuego', element: 'fuego', name: 'Anillo de fuego', kind: 'aura',
    desc: 'Un anillo de llamas te rodea y quema a todo lo que se acerca.',
    base: { damage: 10, tick: 0.5, radius: 110, status: { burn: { dps: 5, dur: 2 } } },
    growth: { damage: 2.8, radius: 8 }, milestones: { 4: { tick: -0.1 }, 7: { tick: -0.1 } },
    traits: [
      { at: 3, id: 'brasas', name: 'Brasas al vuelo', desc: 'Cada tanto el anillo dispara brasas hacia afuera que prenden fuego al que tocan.', every: 2, n: 3, dmg: 0.6 },
      { at: 6, id: 'corona', name: 'Corona de fuego', desc: 'Cada 4 segundos el anillo estalla en una onda de llamas que llega mucho más lejos.', every: 4, reach: 1.6, dmg: 0.7 },
    ] }),
  meteoro: P({ id: 'meteoro', element: 'fuego', name: 'Meteoro', kind: 'strike', target: 'enemy',
    desc: 'Un meteoro cae sobre un enemigo con gran área de impacto.',
    base: { damage: 15.5, cooldown: 6.49, count: 1, radius: 95, delay: 0.8, knockback: 120, status: { burn: { dps: 1.7, dur: 3 } } },
    growth: { damage: 3, radius: 5 }, milestones: { 3: { count: 1 }, 5: { cooldown: -0.81 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'crater', name: 'Cráter en llamas', desc: 'Donde cae queda un cráter que sigue quemando unos segundos.', size: 0.65, dmg: 0.12, dur: 3, tick: 0.5, max: 4 },
      { at: 6, id: 'fragmentos', name: 'Lluvia de fragmentos', desc: 'Al estallar se parte en cuatro pedazos que caen alrededor y vuelven a explotar.', n: 4, radius: 46, dmg: 0.2 },
    ] }),

  // ═══════════ RAYO (sub fuego) ═══════════
  cadena_rayos: P({ id: 'cadena_rayos', element: 'rayo', name: 'Cadena de rayos', kind: 'chain',
    desc: 'Un rayo salta entre enemigos cercanos. Hace más daño a enemigos mojados.',
    base: { damage: 26, cooldown: 1.01, count: 3, range: 380, jumpRange: 180 },
    growth: { damage: 6 }, milestones: { 2: { count: 1 }, 4: { count: 1 }, 7: { count: 1 }, 8: { count: 1 } },
    traits: [
      { at: 3, id: 'descarga', name: 'Descarga final', desc: 'El último golpeado suelta una descarga que alcanza a los que tiene alrededor.', radius: 50, dmg: 0.15 },
      { at: 6, id: 'divide', name: 'Rayo doble', desc: 'Después del primer golpe el rayo se divide en dos, y cada punta termina en una descarga.' },
    ] }),
  rayo_celeste: P({ id: 'rayo_celeste', element: 'rayo', name: 'Rayo celeste', kind: 'strike', target: 'enemy',
    desc: 'Rayos caen del cielo sobre enemigos aleatorios.',
    base: { damage: 12, cooldown: 1.49, count: 1, radius: 38, delay: 0.15, status: { stun: { dur: 0.3 } } },
    growth: { damage: 2.3 }, milestones: { 3: { count: 1 }, 5: { count: 1 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'salta', name: 'Rayo saltarín', desc: 'Al caer salta a dos enemigos cercanos.', n: 2, radius: 130, dmg: 0.35 },
      { at: 6, id: 'rebote', name: 'Cae dos veces', desc: 'Un instante después cae otro rayo más grande en el mismo lugar.', wait: 0.5, size: 1.35, dmg: 0.4 },
    ] }),

  // ═══════════ AGUA ═══════════
  latigo_agua: P({ id: 'latigo_agua', element: 'agua', name: 'Látigo de agua', kind: 'melee',
    desc: 'Un latigazo de agua en arco hacia donde mirás. Moja a los enemigos.',
    base: { damage: 30, cooldown: 0.83, radius: 120, arc: 100, knockback: 90, status: { wet: { dur: 4 } } },
    growth: { damage: 4.5, radius: 6 }, milestones: { 3: { arc: 30 }, 5: { cooldown: -0.11 }, 7: { arc: 40 } },
    traits: [
      { at: 3, id: 'salpica', name: 'Salpicón', desc: 'La punta del látigo despide un filo de agua que atraviesa a varios enemigos.', dmg: 0.45 },
      { at: 6, id: 'vuelta', name: 'Ida y vuelta', desc: 'Después de cada latigazo pega otro hacia atrás.', dmg: 0.35 },
    ] }),
  ola: P({ id: 'ola', element: 'agua', name: 'Ola', kind: 'nova',
    desc: 'Una ola se expande desde tu posición empujando y mojando a los enemigos.',
    base: { damage: 18.5, cooldown: 4.22, radius: 220, duration: 0.5, knockback: 260, status: { wet: { dur: 4 } } },
    growth: { damage: 3, radius: 15 }, milestones: { 4: { cooldown: -0.53 }, 7: { cooldown: -0.53 } },
    traits: [
      { at: 3, id: 'resaca', name: 'Resaca', desc: 'La ola vuelve hacia vos: golpea otra vez y frena a los que agarra.', dmg: 0.45 },
      { at: 6, id: 'rompiente', name: 'Rompiente', desc: 'Donde termina la ola revientan ocho géiseres.', n: 8, radius: 45, dmg: 0.4 },
    ] }),
  burbujas: P({ id: 'burbujas', element: 'agua', name: 'Burbujas', kind: 'projectile', aim: 'random', homing: true,
    desc: 'Burbujas lentas que persiguen enemigos y los mojan.',
    base: { damage: 9, cooldown: 0.9, speed: 200, count: 2, pierce: 1, size: 8, range: 700, status: { wet: { dur: 4 } } },
    growth: { damage: 2.3 }, milestones: { 3: { count: 1 }, 5: { count: 1 }, 7: { count: 2 } },
    traits: [
      { at: 3, id: 'revienta', name: 'Reventón', desc: 'Al terminar, cada burbuja revienta y salpica a los que están cerca.', radius: 40, dmg: 0.3 },
      { at: 6, id: 'atrapa', name: 'Atrapados', desc: 'Encierra a los enemigos livianos en una burbuja que los deja flotando sin poder hacer nada.', dur: 1.6, max: 5, dmg: 0.6 },
    ] }),

  // ═══════════ HIELO (sub agua) ═══════════
  fragmento_hielo: P({ id: 'fragmento_hielo', element: 'hielo', name: 'Fragmento de hielo', kind: 'projectile', aim: 'nearest',
    desc: 'Esquirlas de hielo que ralentizan. Congelan a los enemigos mojados.',
    base: { damage: 11, cooldown: 0.74, speed: 500, count: 1, pierce: 1, size: 7, range: 600, status: { slow: { factor: 0.5, dur: 2 } } },
    growth: { damage: 2.6 }, milestones: { 3: { count: 1 }, 5: { count: 1 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'esquirlas', name: 'Esquirlas', desc: 'Al terminar se parte en tres esquirlas que siguen de largo.', n: 3, dmg: 0.3 },
      { at: 6, id: 'escarcha', name: 'Escarcha', desc: 'Cada tercer golpe al mismo enemigo lo congela y estalla en hielo.', hits: 3, freeze: 1, radius: 46, dmg: 0.4 },
    ] }),
  nova_helada: P({ id: 'nova_helada', element: 'hielo', name: 'Nova helada', kind: 'nova',
    desc: 'Una explosión de escarcha congela a todos los enemigos cercanos.',
    base: { damage: 18, cooldown: 4.36, radius: 200, duration: 0.6, status: { stun: { dur: 1.5 } } },
    growth: { damage: 3.3, radius: 12 }, milestones: { 4: { cooldown: -0.61 }, 7: { cooldown: -0.61 } },
    traits: [
      { at: 3, id: 'picos', name: 'Corona de hielo', desc: 'Donde pasó la nova queda un círculo de picos que lastima y frena.', dmg: 0.25, tick: 0.5, dur: 2.5 },
      { at: 6, id: 'quiebra', name: 'Quebradizos', desc: 'Los enemigos congelados que mueren se rompen en pedazos y dañan a los demás.', radius: 60, dmg: 0.5, dur: 1.6, max: 8 },
    ] }),

  // ═══════════ SANGRE (sub agua) ═══════════
  drenaje: P({ id: 'drenaje', element: 'sangre', name: 'Drenaje', kind: 'aura',
    desc: 'Un campo carmesí que desgasta a los enemigos y te cura con el daño.',
    base: { damage: 9.5, tick: 0.5, radius: 120, lifesteal: 0.25 },
    growth: { damage: 3.2, radius: 8 }, milestones: { 4: { lifesteal: 0.1 }, 7: { lifesteal: 0.15 } },
    traits: [
      { at: 3, id: 'latido', name: 'Latido', desc: 'El campo late cada 2 segundos y golpea fuerte a todos los que están adentro.', every: 2, dmg: 0.5 },
      { at: 6, id: 'festin', name: 'Festín', desc: 'Los enemigos que mueren adentro sueltan una gota de sangre que te cura.', heal: 1, wait: 0.6 },
    ] }),
  espinas_sangre: P({ id: 'espinas_sangre', element: 'sangre', name: 'Espinas de sangre', kind: 'projectile', aim: 'ring',
    desc: 'Espinas en todas direcciones que roban vida.',
    base: { damage: 11.5, cooldown: 1.26, speed: 520, count: 5, pierce: 1, size: 6, range: 380, lifesteal: 0.15 },
    growth: { damage: 2.5 }, milestones: { 3: { count: 2 }, 5: { count: 2 }, 7: { count: 3 } },
    traits: [
      { at: 3, id: 'clavadas', name: 'Clavadas', desc: 'Las espinas quedan clavadas y un segundo después revientan.', wait: 1, radius: 40, dmg: 0.2 },
      { at: 6, id: 'andanada', name: 'Segunda andanada', desc: 'Un instante después sale otra vuelta de espinas entre las primeras.', dmg: 0.35 },
    ] }),

  // ═══════════ TIERRA ═══════════
  rocas_orbitales: P({ id: 'rocas_orbitales', element: 'tierra', name: 'Rocas orbitales', kind: 'orbit',
    desc: 'Rocas que giran a tu alrededor golpeando a quien se acerque.',
    base: { damage: 30, count: 2, radius: 80, size: 12, rotSpeed: 2.5, hitCd: 0.5, knockback: 90 },
    growth: { damage: 4.5 }, milestones: { 2: { count: 1 }, 4: { count: 1 }, 6: { count: 1, rotSpeed: 0.5 }, 8: { count: 1 } },
    traits: [
      { at: 3, id: 'pedrada', name: 'Pedrada', desc: 'Cada tanto una roca sale disparada contra el enemigo más cercano y vuelve.', every: 2.5, range: 320, dmg: 0.4 },
      { at: 6, id: 'exterior', name: 'Anillo exterior', desc: 'Aparece un segundo anillo más lejos, que gira para el otro lado.', reach: 1.7, share: 0.5, dmg: 0.25 },
    ] }),
  estalagmita: P({ id: 'estalagmita', element: 'tierra', name: 'Estalagmita', kind: 'strike', target: 'enemy',
    desc: 'Pinchos de roca emergen bajo enemigos aleatorios y los aturden.',
    base: { damage: 14, cooldown: 3.67, count: 2, radius: 45, delay: 0.45, status: { stun: { dur: 0.8 } } },
    growth: { damage: 2.5 }, milestones: { 3: { count: 1 }, 5: { count: 1 }, 7: { count: 2 } },
    traits: [
      { at: 3, id: 'hilera', name: 'Hilera', desc: 'Atrás de cada pincho salen otros dos, uno después del otro.', n: 2, size: 0.7, dmg: 0.4 },
      { at: 6, id: 'revienta', name: 'Pinchos cargados', desc: 'El pincho queda clavado y al rato revienta en pedazos.', wait: 1.4, radius: 70, dmg: 0.4, max: 8 },
    ] }),
  terremoto: P({ id: 'terremoto', element: 'tierra', name: 'Terremoto', kind: 'nova',
    desc: 'Sacudís el suelo: gran radio, aturde a todo lo que alcanza.',
    base: { damage: 16.5, cooldown: 6.36, radius: 300, duration: 0.7, knockback: 80, status: { stun: { dur: 1.2 } } },
    growth: { damage: 3, radius: 15 }, milestones: { 4: { cooldown: -0.85 }, 7: { cooldown: -0.85 } },
    traits: [
      { at: 3, id: 'replica', name: 'Réplica', desc: 'Un momento después el suelo tiembla otra vez.', wait: 0.8, size: 0.8, dmg: 0.35 },
      { at: 6, id: 'grietas', name: 'Grietas', desc: 'Se abren cinco grietas que lastiman y frenan a los que las cruzan.', n: 5, dmg: 0.17, tick: 0.5, dur: 3 },
    ] }),

  // ═══════════ METAL (sub tierra) ═══════════
  cuchillas_metal: P({ id: 'cuchillas_metal', element: 'metal', name: 'Cuchillas de metal', kind: 'projectile', aim: 'nearest',
    desc: 'Hojas de metal que atraviesan filas enteras de enemigos.',
    base: { damage: 19.5, cooldown: 1.62, speed: 640, count: 2, spread: 24, pierce: 5, size: 8, range: 520 },
    growth: { damage: 3.6 }, milestones: { 3: { count: 1 }, 5: { pierce: 3 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'vuelve', name: 'Bumerán', desc: 'Al llegar al final las cuchillas vuelven hacia vos y cortan otra vez.', dmg: 0.3 },
      { at: 6, id: 'guardia', name: 'Guardia de filos', desc: 'Cuando vuelven se quedan girando un momento a tu alrededor.', time: 1.2, every: 0.4, dmg: 0.3 },
    ] }),
  escudo_metal: P({ id: 'escudo_metal', element: 'metal', name: 'Escudo de metal', kind: 'orbit',
    desc: 'Placas pesadas que orbitan lento y empujan con fuerza.',
    base: { damage: 41, count: 1, radius: 60, size: 18, rotSpeed: 1.6, hitCd: 0.6, knockback: 200 },
    growth: { damage: 8 }, milestones: { 3: { count: 1 }, 5: { size: 4 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'bloquea', name: 'Bloqueo', desc: 'Las placas frenan los disparos enemigos y los devuelven.', dmg: 0.6 },
      { at: 6, id: 'embiste', name: 'Embestida', desc: 'Cada 4 segundos las placas salen de golpe hacia afuera y barren todo lo que te rodea.', every: 4, time: 0.8, reach: 2.6, dmg: 0.6 },
    ] }),

  // ═══════════ ARENA (sub tierra) ═══════════
  tormenta_arena: P({ id: 'tormenta_arena', element: 'arena', name: 'Tormenta de arena', kind: 'wanderer',
    desc: 'Una tormenta errante que ralentiza y erosiona.',
    base: { damage: 5.5, cooldown: 5.38, count: 1, radius: 70, duration: 5, tick: 0.3, speed: 100, status: { slow: { factor: 0.5, dur: 1.5 } } },
    growth: { damage: 0.9 }, milestones: { 3: { count: 1 }, 5: { radius: 20 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'arrastra', name: 'Arrastre', desc: 'Se lleva a los enemigos livianos, que dan vueltas adentro.', force: 0.9 },
      { at: 6, id: 'crece', name: 'Se agranda', desc: 'Con cada enemigo que muere adentro crece y dura más.', grow: 0.04, most: 1.4, extra: 0.2, limit: 3 },
    ] }),
  arenas_movedizas: P({ id: 'arenas_movedizas', element: 'arena', name: 'Arenas movedizas', kind: 'pool', target: 'enemy',
    desc: 'Zonas de arena que atrapan y ralentizan a quien pise.',
    base: { damage: 2.7, cooldown: 4.53, count: 3, radius: 80, duration: 5, tick: 0.5, status: { slow: { factor: 0.4, dur: 1 } } },
    growth: { damage: 0.55, radius: 5 }, milestones: { 3: { count: 1 }, 5: { duration: 2 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'hunde', name: 'Se hunden', desc: 'Cuanto más tiempo pasan adentro, más se hunden y más daño reciben.', step: 0.25, most: 1.5 },
      { at: 6, id: 'derrumbe', name: 'Derrumbe', desc: 'Al terminar, la arena se cierra y aplasta a los que quedaron adentro.', dmg: 2.5 },
    ] }),

  // ═══════════ LAVA (sub tierra) ═══════════
  charco_lava: P({ id: 'charco_lava', element: 'lava', name: 'Charco de lava', kind: 'pool', target: 'self',
    desc: 'Dejás charcos de lava a tu paso que queman a quien los pise.',
    base: { damage: 8, cooldown: 2.2, count: 4, radius: 55, duration: 6, tick: 0.4, status: { burn: { dps: 4, dur: 2 } } },
    growth: { damage: 1.3, radius: 4 }, milestones: { 3: { count: 2 }, 5: { duration: 2 }, 7: { count: 2 } },
    traits: [
      { at: 3, id: 'salpica', name: 'Burbujas de lava', desc: 'Cada charco escupe gotas de lava a los enemigos que tiene cerca.', every: 1.1, range: 150, radius: 26, dmg: 0.5 },
      { at: 6, id: 'geiser', name: 'Géiser', desc: 'Antes de apagarse, el charco revienta en un géiser.', radius: 70, dmg: 2.4 },
    ] }),
  erupcion: P({ id: 'erupcion', element: 'lava', name: 'Erupción', kind: 'strike', target: 'random',
    desc: 'Erupciones de lava en el suelo cerca tuyo.',
    base: { damage: 30, cooldown: 2.19, count: 2, radius: 70, delay: 0.5, knockback: 100, status: { burn: { dps: 4.4, dur: 3 } } },
    growth: { damage: 4 }, milestones: { 3: { count: 1 }, 5: { count: 1 }, 7: { radius: 20 } },
    traits: [
      { at: 3, id: 'bombas', name: 'Bombas de lava', desc: 'Cada erupción lanza tres bombas que explotan alrededor.', n: 3, range: 160, radius: 34, dmg: 0.15 },
      { at: 6, id: 'volcan', name: 'Volcán', desc: 'Queda un volcán chico que sigue escupiendo bombas.', every: 0.5, size: 32, radius: 30, dmg: 0.06, dur: 3, max: 3 },
    ] }),

  // ═══════════ VIENTO ═══════════
  cuchillas_viento: P({ id: 'cuchillas_viento', element: 'aire', name: 'Cuchillas de viento', kind: 'projectile', aim: 'ring',
    desc: 'Cuchillas de aire salen en todas direcciones atravesando enemigos.',
    base: { damage: 11, cooldown: 1.4, speed: 600, count: 4, pierce: 2, size: 7, range: 450 },
    growth: { damage: 2.8 }, milestones: { 2: { count: 2 }, 4: { count: 2 }, 6: { count: 2 }, 8: { count: 4 } },
    traits: [
      { at: 3, id: 'espiral', name: 'Espiral', desc: 'Las cuchillas giran en espiral y barren todo alrededor tuyo.', turn: 6, open: 2, longer: 1.3 },
      { at: 6, id: 'remolino', name: 'Remolinos', desc: 'Al terminar su vuelo, cada cuchilla deja un remolino que sigue cortando.', radius: 28, dur: 0.8, tick: 0.25, dmg: 0.15, max: 10 },
    ] }),
  tornado: P({ id: 'tornado', element: 'aire', name: 'Tornado', kind: 'wanderer',
    desc: 'Un tornado vaga por el campo arrastrando y golpeando a los enemigos.',
    base: { damage: 6.5, cooldown: 4.22, count: 1, radius: 55, duration: 4, tick: 0.25, speed: 120, knockback: 40 },
    growth: { damage: 2.6 }, milestones: { 4: { count: 1 }, 5: { duration: 1 }, 8: { count: 1 } },
    traits: [
      { at: 3, id: 'levanta', name: 'Por los aires', desc: 'Levanta a los enemigos livianos y los lanza lejos: al caer se lastiman y golpean a otros.', every: 1, max: 2, dmg: 0.9, radius: 34 },
      { at: 6, id: 'parte', name: 'Tornado doble', desc: 'Al terminar se parte en dos tornados más chicos.', size: 0.6, dur: 2, dmg: 0.3 },
    ] }),
  rafaga: P({ id: 'rafaga', element: 'aire', name: 'Ráfaga', kind: 'nova',
    desc: 'Un vendaval que empuja lejos a todos los enemigos cercanos.',
    base: { damage: 10, cooldown: 2.99, radius: 240, duration: 0.4, knockback: 420 },
    growth: { damage: 4, radius: 12 }, milestones: { 4: { cooldown: -0.43 }, 7: { cooldown: -0.43 } },
    traits: [
      { at: 3, id: 'choque', name: 'Choque', desc: 'Los enemigos que salen volando se golpean contra los de atrás.', dmg: 0.65, max: 14 },
      { at: 6, id: 'favor', name: 'Viento a favor', desc: 'Después de cada ráfaga corrés más rápido un momento y el viento desvía los disparos.', time: 1.4, speed: 1.2 },
    ] }),

  // ═══════════ ESPÍRITU (sub viento) ═══════════
  proyeccion: P({ id: 'proyeccion', element: 'espiritu', name: 'Proyección espiritual', kind: 'projectile', aim: 'nearest',
    desc: 'Un espíritu que atraviesa a todos los enemigos en línea recta.',
    base: { damage: 9.5, cooldown: 2.43, speed: 380, count: 1, pierce: 99, size: 14, range: 700 },
    growth: { damage: 2.6, size: 1 }, milestones: { 3: { count: 1 }, 5: { cooldown: -0.45 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'espanto', name: 'Espanto', desc: 'Los enemigos que atraviesa salen corriendo asustados.', time: 1.2 },
      { at: 6, id: 'posee', name: 'Posesión', desc: 'El espíritu se mete en un enemigo, que pelea de tu lado 3 segundos y después revienta.', time: 3, dmg: 0.5, radius: 60, max: 1 },
    ] }),
  lamento: P({ id: 'lamento', element: 'espiritu', name: 'Lamento', kind: 'aura',
    desc: 'Un aura enorme y tenue que ralentiza y debilita.',
    base: { damage: 3, tick: 0.6, radius: 200, status: { slow: { factor: 0.7, dur: 1 } } },
    growth: { damage: 0.85, radius: 12 }, milestones: { 4: { tick: -0.15 }, 7: { tick: -0.15 } },
    traits: [
      { at: 3, id: 'grito', name: 'Grito', desc: 'Cada 3 segundos el lamento estalla en un grito que empuja y aturde.', every: 3, dmg: 2.1, push: 120, stun: 0.4 },
      { at: 6, id: 'almas', name: 'Almas en pena', desc: 'Del borde del aura salen almas que persiguen a los enemigos.', every: 0.9, dmg: 1.4, pierce: 1 },
    ] }),

  // ═══════════ LUZ ═══════════
  rayo_sagrado: P({ id: 'rayo_sagrado', element: 'luz', name: 'Rayo sagrado', kind: 'beam',
    desc: 'Un haz de luz continuo que sigue al enemigo más cercano.',
    base: { damage: 7, cooldown: 2.73, duration: 1.2, tick: 0.1, width: 22, range: 420 },
    growth: { damage: 0.85 }, milestones: { 3: { width: 6 }, 5: { duration: 0.4 }, 7: { width: 8 } },
    traits: [
      { at: 3, id: 'prisma', name: 'Refracción', desc: 'Al tocar al primer enemigo el haz se abre en dos rayos de colores.', open: 0.49, range: 200, width: 0.5, dmg: 0.25 },
      { at: 6, id: 'pilares', name: 'Pilares de luz', desc: 'Mientras dura el haz caen pilares de luz sobre los enemigos cercanos.', every: 0.3, range: 300, radius: 40, dmg: 1.8 },
    ] }),
  orbe_luz: P({ id: 'orbe_luz', element: 'luz', name: 'Orbe de luz', kind: 'projectile', aim: 'random', homing: true,
    desc: 'Orbes que persiguen a los enemigos.',
    base: { damage: 12, cooldown: 1.2, speed: 260, count: 1, pierce: 2, size: 9, range: 900 },
    growth: { damage: 2.6 }, milestones: { 2: { count: 1 }, 4: { count: 1 }, 6: { count: 1 }, 8: { count: 1 } },
    traits: [
      { at: 3, id: 'satelites', name: 'Satélites', desc: 'Dos estrellas giran alrededor de cada orbe y golpean lo que rozan.', n: 2, reach: 26, dmg: 0.25 },
      { at: 6, id: 'divide', name: 'Se divide', desc: 'Al terminar, el orbe se rompe en tres estrellas que buscan enemigos.', n: 3, dmg: 0.25 },
    ] }),
  destello: P({ id: 'destello', element: 'luz', name: 'Destello', kind: 'nova',
    desc: 'Un fogonazo que ciega y aturde brevemente a todo lo cercano.',
    base: { damage: 14.5, cooldown: 3.51, radius: 260, duration: 0.3, status: { stun: { dur: 0.7 } } },
    growth: { damage: 3.4, radius: 12 }, milestones: { 4: { cooldown: -0.44 }, 7: { cooldown: -0.44 } },
    traits: [
      { at: 3, id: 'marca', name: 'Marca de luz', desc: 'Los enemigos alcanzados quedan marcados y la marca estalla un segundo después.', wait: 0.9, radius: 30, dmg: 0.3, max: 16 },
      { at: 6, id: 'lanzas', name: 'Lanzas de luz', desc: 'El fogonazo lanza ocho lanzas de luz que atraviesan todo.', n: 8, pierce: 5, dmg: 0.4 },
    ] }),

  // ═══════════ ENERGÍA (sub luz) ═══════════
  pulso_energia: P({ id: 'pulso_energia', element: 'energia', name: 'Pulso de energía', kind: 'chain',
    desc: 'Descargas de energía que saltan entre muchos enemigos.',
    base: { damage: 14, cooldown: 0.72, count: 5, range: 400, jumpRange: 200 },
    growth: { damage: 2.3 }, milestones: { 3: { count: 2 }, 5: { count: 2 }, 7: { count: 3 } },
    traits: [
      { at: 3, id: 'carga', name: 'Carga creciente', desc: 'La descarga pega más fuerte con cada salto.', grow: 0.1 },
      { at: 6, id: 'red', name: 'Red eléctrica', desc: 'El camino de la descarga queda encendido y lastima a los que lo cruzan.', dmg: 0.1, tick: 0.25, dur: 0.8 },
    ] }),
  nucleo: P({ id: 'nucleo', element: 'energia', name: 'Núcleo', kind: 'orbit',
    desc: 'Un gran núcleo de energía que orbita rápido.',
    base: { damage: 28, count: 1, radius: 110, size: 20, rotSpeed: 3.5, hitCd: 0.4 },
    growth: { damage: 9 }, milestones: { 3: { size: 5 }, 5: { count: 1 }, 7: { rotSpeed: 1 } },
    traits: [
      { at: 3, id: 'arco', name: 'Arco eléctrico', desc: 'Un arco de energía te une al núcleo y lastima a los que quedan en el medio.', every: 0.25, dmg: 0.25 },
      { at: 6, id: 'pulso', name: 'Pulso', desc: 'Cada 2 segundos el núcleo suelta una onda de energía.', every: 2, radius: 90, dmg: 0.8 },
    ] }),

  // ═══════════ OSCURIDAD ═══════════
  dagas_sombra: P({ id: 'dagas_sombra', element: 'oscuridad', name: 'Dagas de sombra', kind: 'projectile', aim: 'behind',
    desc: 'Dagas que salen hacia atrás para cubrir tu retirada.',
    base: { damage: 11, cooldown: 0.9, speed: 560, count: 3, spread: 40, pierce: 1, size: 6, range: 400 },
    growth: { damage: 1.5 }, milestones: { 3: { count: 1 }, 5: { count: 1 }, 7: { count: 2 } },
    traits: [
      { at: 3, id: 'acechan', name: 'Acechan', desc: 'Las dagas giran en el aire hacia el enemigo más cercano.', wait: 0.12, range: 300, turn: 8, longer: 1.3 },
      { at: 6, id: 'doble', name: 'Doble de sombra', desc: 'Tu sombra aparece al lado tuyo y lanza más dagas hacia adelante.', dmg: 0.1 },
    ] }),
  abismo: P({ id: 'abismo', element: 'oscuridad', name: 'Abismo', kind: 'aura', starter: false,
    desc: 'Un campo oscuro que atrae a los enemigos hacia vos y los desgasta.',
    base: { damage: 3, tick: 0.4, radius: 150, pull: 120 },
    growth: { damage: 1.3, radius: 10 }, milestones: { 4: { pull: 60 }, 7: { pull: 60 } },
    traits: [
      { at: 3, id: 'tentaculos', name: 'Tentáculos', desc: 'Cada segundo salen tentáculos del abismo que golpean y aturden.', every: 1, n: 2, radius: 36, dmg: 1.3, stun: 0.3 },
      { at: 6, id: 'devora', name: 'Devora', desc: 'El abismo se traga a los enemigos comunes que están por morir.', under: 0.13 },
    ] }),
  maldicion: P({ id: 'maldicion', element: 'oscuridad', name: 'Maldición', kind: 'strike', target: 'enemy',
    desc: 'Marca enemigos: reciben más daño de todo.',
    base: { damage: 6, cooldown: 3.24, count: 3, radius: 60, delay: 0.2, status: { curse: { dur: 5 } } },
    growth: { damage: 1.6 }, milestones: { 3: { count: 2 }, 5: { radius: 20 }, 7: { count: 2 } },
    traits: [
      { at: 3, id: 'contagia', name: 'Contagio', desc: 'Si un maldito muere, la maldición pasa a los que tiene cerca.', n: 3, radius: 110, dmg: 0.8 },
      { at: 6, id: 'guadana', name: 'Guadaña', desc: 'Un segundo después una guadaña espectral corta en el mismo lugar.', wait: 1, size: 1.25, dmg: 0.4 },
    ] }),

  // ═══════════ VACÍO (sub oscuridad) ═══════════
  agujero_negro: P({ id: 'agujero_negro', element: 'vacio', name: 'Agujero negro', kind: 'pool', target: 'enemy',
    desc: 'Un vórtice que succiona y tritura a los enemigos.',
    base: { damage: 2.9, cooldown: 9.83, count: 1, radius: 130, duration: 3, tick: 0.25, pull: 220 },
    growth: { damage: 0.5, radius: 8 }, milestones: { 3: { duration: 1 }, 5: { count: 1 }, 7: { pull: 100 } },
    traits: [
      { at: 3, id: 'colapso', name: 'Colapso', desc: 'Al cerrarse, el agujero colapsa y estalla.', radius: 120, dmg: 7.2 },
      { at: 6, id: 'chorros', name: 'Púlsar', desc: 'Dos chorros de energía giran alrededor del agujero.', n: 2, range: 200, width: 22, spin: 2.2, dmg: 0.6 },
    ] }),
  grieta: P({ id: 'grieta', element: 'vacio', name: 'Grieta', kind: 'beam',
    desc: 'Una grieta en la realidad que maldice lo que toca.',
    base: { damage: 8, cooldown: 3.49, duration: 1.0, tick: 0.1, width: 30, range: 380, status: { curse: { dur: 3 } } },
    growth: { damage: 1.2 }, milestones: { 3: { width: 8 }, 5: { duration: 0.4 }, 7: { width: 10 } },
    traits: [
      { at: 3, id: 'garras', name: 'Garras', desc: 'De la grieta salen garras que atrapan a los que pasan cerca.', every: 0.35, reach: 60, radius: 30, dmg: 1.7, stun: 0.6 },
      { at: 6, id: 'fisura', name: 'Fisura', desc: 'La grieta queda abierta un momento, atrae a los enemigos y se cierra de golpe.', dur: 1.5, pull: 90, dmg: 1.3 },
    ] }),

  // ═══════════ NATURALEZA ═══════════
  enredadera: P({ id: 'enredadera', element: 'naturaleza', name: 'Enredadera', kind: 'melee',
    desc: 'Lianas que azotan en un arco amplio delante tuyo.',
    base: { damage: 26, cooldown: 0.94, radius: 130, arc: 140, knockback: 50, status: { slow: { factor: 0.6, dur: 1.5 } } },
    growth: { damage: 3.3, radius: 6 }, milestones: { 3: { arc: 40 }, 5: { cooldown: -0.14 }, 7: { arc: 60 } },
    traits: [
      { at: 3, id: 'brotes', name: 'Brotes', desc: 'Donde azota la liana crecen brotes espinosos.', n: 3, radius: 26, dur: 2, tick: 0.5, dmg: 0.15, max: 9 },
      { at: 6, id: 'flor', name: 'Flor carnívora', desc: 'Cada cuatro azotes crece una flor carnívora que muerde a los enemigos cercanos.', swings: 4, size: 30, range: 110, dur: 5, every: 0.7, dmg: 0.4, max: 3 },
    ] }),
  raices: P({ id: 'raices', element: 'naturaleza', name: 'Raíces', kind: 'mine',
    desc: 'Trampas de raíces que atrapan y aturden al primero que las pise.',
    base: { damage: 35, cooldown: 1.62, count: 4, radius: 30, blast: 80, status: { stun: { dur: 1.5 } } },
    growth: { damage: 8.1, blast: 5 }, milestones: { 3: { count: 2 }, 5: { count: 2 }, 7: { count: 2 } },
    traits: [
      { at: 3, id: 'extienden', name: 'Se extienden', desc: 'Al activarse, las raíces corren por el piso hasta otros dos enemigos.', n: 2, range: 190, radius: 34, dmg: 0.35 },
      { at: 6, id: 'siembra', name: 'Siembra', desc: 'Cada trampa que se activa deja tres semillas que plantan trampas más chicas.', n: 3, size: 0.7, dmg: 0.16, max: 12 },
    ] }),
  esporas: P({ id: 'esporas', element: 'naturaleza', name: 'Esporas', kind: 'projectile', aim: 'random', homing: true,
    desc: 'Esporas flotantes que buscan enemigos y los envenenan.',
    base: { damage: 7.5, cooldown: 0.61, speed: 180, count: 2, pierce: 0, size: 7, range: 600, status: { poison: { dps: 4.9, dur: 4 } } },
    growth: { damage: 2.5 }, milestones: { 3: { count: 1 }, 5: { count: 1 }, 7: { count: 2 } },
    traits: [
      { at: 3, id: 'nube', name: 'Nubecita', desc: 'Al reventar, cada espora deja una nubecita venenosa.', radius: 34, dur: 1.4, tick: 0.35, dmg: 0.15, max: 10 },
      { at: 6, id: 'brota', name: 'Brotan', desc: 'Los envenenados que mueren sueltan dos esporas más.', n: 2, dmg: 0.5, max: 14 },
    ] }),

  // ═══════════ VENENO (sub naturaleza) ═══════════
  nube_toxica: P({ id: 'nube_toxica', element: 'veneno', name: 'Nube tóxica', kind: 'pool', target: 'enemy',
    desc: 'Nubes de veneno sobre grupos de enemigos.',
    base: { damage: 3.7, cooldown: 3.71, count: 2, radius: 100, duration: 5, tick: 0.5, status: { poison: { dps: 5.5, dur: 3 } } },
    growth: { damage: 1.4, radius: 6 }, milestones: { 3: { count: 1 }, 5: { duration: 2 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'deriva', name: 'A la deriva', desc: 'La nube se mueve de a poco hacia los enemigos.', speed: 45, range: 320 },
      { at: 6, id: 'contagio', name: 'Contagio', desc: 'El veneno pasa de los que están en la nube a los que tienen al lado.', n: 1, radius: 90, dmg: 1 },
    ] }),
  dardos: P({ id: 'dardos', element: 'veneno', name: 'Dardos venenosos', kind: 'projectile', aim: 'nearest',
    desc: 'Dardos rápidos que envenenan con veneno concentrado.',
    base: { damage: 11, cooldown: 0.49, speed: 650, count: 1, pierce: 0, size: 5, range: 600, status: { poison: { dps: 11, dur: 3 } } },
    growth: { damage: 2.7 }, milestones: { 3: { count: 1 }, 5: { count: 1 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'rebota', name: 'Rebotan', desc: 'Cada dardo rebota hacia otro enemigo.', n: 1, range: 240, dmg: 0.5 },
      { at: 6, id: 'dosis', name: 'Sobredosis', desc: 'El cuarto dardo que recibe un enemigo lo hace reventar en veneno.', hits: 4, radius: 50, dmg: 1.5 },
    ] }),

  // ═══════════ PODERES EVOLUCIONADOS (solo por sinergia) ═══════════
  tormenta_ignea: P({ id: 'tormenta_ignea', element: 'fuego', kind: 'aura', evolved: true, name: 'Tormenta ígnea',
    desc: 'Un vendaval de llamas te rodea quemando todo.',
    base: { damage: 34, tick: 0.4, radius: 200, status: { burn: { dps: 19.5, dur: 3 } } } }),
  electrocucion: P({ id: 'electrocucion', element: 'rayo', kind: 'chain', evolved: true, name: 'Electrocución',
    desc: 'Rayos que saltan entre muchos enemigos y los aturden.',
    base: { damage: 59, cooldown: 0.63, count: 7, range: 450, jumpRange: 220, status: { stun: { dur: 0.4 } } } }),
  avalancha: P({ id: 'avalancha', element: 'hielo', kind: 'strike', target: 'enemy', evolved: true, name: 'Avalancha',
    desc: 'Bloques de hielo y roca caen con gran radio y congelan.',
    base: { damage: 54, cooldown: 4.18, count: 3, radius: 110, delay: 0.6, status: { stun: { dur: 1.5 } } } }),
  eclipse: P({ id: 'eclipse', element: 'oscuridad', kind: 'nova', evolved: true, name: 'Eclipse',
    desc: 'Una onda de luz y sombra arrasa todo alrededor.',
    base: { damage: 71, cooldown: 3.66, radius: 320, duration: 0.8, knockback: 120, status: { stun: { dur: 1 } } } }),
  magma: P({ id: 'magma', element: 'fuego', kind: 'orbit', evolved: true, name: 'Magma',
    desc: 'Rocas incandescentes orbitan y prenden fuego a los enemigos.',
    base: { damage: 101, count: 4, radius: 120, size: 16, rotSpeed: 2, hitCd: 0.4, knockback: 60, status: { burn: { dps: 30, dur: 3 } } } }),
  ventisca: P({ id: 'ventisca', element: 'hielo', kind: 'wanderer', evolved: true, name: 'Ventisca',
    desc: 'Tormentas de nieve que vagan congelando el campo.',
    base: { damage: 16.5, cooldown: 4.34, count: 2, radius: 90, duration: 6, tick: 0.25, speed: 100, status: { slow: { factor: 0.4, dur: 2 } } } }),
  lanza_glacial: P({ id: 'lanza_glacial', element: 'agua', kind: 'projectile', aim: 'nearest', evolved: true, name: 'Lanza glacial',
    desc: 'Lanzas de hielo que atraviesan filas enteras y congelan.',
    base: { damage: 59, cooldown: 1.25, speed: 700, count: 2, spread: 15, pierce: 12, size: 12, range: 800, status: { stun: { dur: 0.7 } } } }),
  juicio: P({ id: 'juicio', element: 'luz', kind: 'beam', evolved: true, name: 'Juicio',
    desc: 'Un haz enorme de luz eléctrica que paraliza.',
    base: { damage: 17.5, cooldown: 3.27, duration: 1.5, tick: 0.1, width: 40, range: 600, status: { stun: { dur: 0.3 } } } }),
  incendio_forestal: P({ id: 'incendio_forestal', element: 'naturaleza', kind: 'pool', target: 'enemy', evolved: true, name: 'Incendio forestal',
    desc: 'Zonas de bosque en llamas que consumen a los enemigos.',
    base: { damage: 12, cooldown: 3, count: 3, radius: 120, duration: 6, tick: 0.3, status: { burn: { dps: 8, dur: 3 } } } }),
  nube_letal: P({ id: 'nube_letal', element: 'veneno', kind: 'wanderer', evolved: true, name: 'Nube letal',
    desc: 'Una nube de veneno concentrado que recorre el campo.',
    base: { damage: 11, cooldown: 4.03, count: 2, radius: 110, duration: 7, tick: 0.25, speed: 90, status: { poison: { dps: 16.5, dur: 4 } } } }),
  pacto_sangre: P({ id: 'pacto_sangre', element: 'sangre', kind: 'aura', evolved: true, name: 'Pacto de sangre',
    desc: 'Un aura vampírica que desgarra y te cura.',
    base: { damage: 33, tick: 0.4, radius: 170, lifesteal: 0.5, status: { curse: { dur: 2 } } } }),
  tormenta_magnetica: P({ id: 'tormenta_magnetica', element: 'metal', kind: 'orbit', evolved: true, name: 'Tormenta magnética',
    desc: 'Cuchillas electrificadas que orbitan a toda velocidad.',
    base: { damage: 60, count: 6, radius: 130, size: 12, rotSpeed: 4.5, hitCd: 0.35, status: { stun: { dur: 0.3 } } } }),
  lodo: P({ id: 'lodo', element: 'arena', kind: 'pool', target: 'enemy', evolved: true, name: 'Lodo',
    desc: 'Pantanos que atrapan a los enemigos casi por completo.',
    base: { damage: 8, cooldown: 3, count: 4, radius: 120, duration: 7, tick: 0.4, status: { slow: { factor: 0.2, dur: 1 } } } }),
  choque_termico: P({ id: 'choque_termico', element: 'lava', kind: 'nova', evolved: true, name: 'Choque térmico',
    desc: 'Una onda que quema y congela a la vez.',
    base: { damage: 76, cooldown: 3.39, radius: 280, duration: 0.6, status: { stun: { dur: 1 }, burn: { dps: 12.5, dur: 3 } } } }),
  ascension: P({ id: 'ascension', element: 'espiritu', kind: 'beam', evolved: true, name: 'Ascensión',
    desc: 'Un haz espiritual que cruza toda la pantalla.',
    base: { damage: 14.5, cooldown: 2.65, duration: 1.6, tick: 0.1, width: 34, range: 900 } }),
  singularidad: P({ id: 'singularidad', element: 'vacio', kind: 'pool', target: 'enemy', evolved: true, name: 'Singularidad',
    desc: 'Un agujero negro colosal que devora todo.',
    base: { damage: 11.5, cooldown: 8.95, count: 1, radius: 220, duration: 4, tick: 0.2, pull: 350 } }),

  // ═══════════ TERCER PODER DE CADA SUBCONTROL ═══════════
  relampago_globular: P({ id: 'relampago_globular', element: 'rayo', name: 'Relámpago globular', kind: 'wanderer',
    desc: 'Una esfera de electricidad que vaga aturdiendo a todo lo que toca.',
    base: { damage: 6, cooldown: 5.12, count: 1, radius: 60, duration: 4, tick: 0.2, speed: 140, status: { stun: { dur: 0.3 } } },
    growth: { damage: 2.1 }, milestones: { 3: { count: 1 }, 5: { radius: 15 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'chispazo', name: 'Chispazos', desc: 'La esfera lanza chispazos a los enemigos que pasan cerca sin tocarla.', every: 0.8, n: 2, radius: 170, dmg: 1 },
      { at: 6, id: 'estalla', name: 'Sobrecarga', desc: 'Al terminar estalla y aturde a todos los que están alrededor.', radius: 105, dmg: 2.5 },
    ] }),
  carambanos: P({ id: 'carambanos', element: 'hielo', name: 'Carámbanos', kind: 'strike', target: 'enemy',
    desc: 'Estacas de hielo caen sobre los enemigos y los ralentizan.',
    base: { damage: 11.5, cooldown: 3.01, count: 2, radius: 50, delay: 0.5, status: { slow: { factor: 0.4, dur: 2 } } },
    growth: { damage: 3.3 }, milestones: { 3: { count: 1 }, 5: { count: 1 }, 7: { radius: 15 } },
    traits: [
      { at: 3, id: 'astillas', name: 'Astillas', desc: 'Al clavarse, cada carámbano despide seis astillas de hielo.', n: 6, dmg: 0.2 },
      { at: 6, id: 'hielo', name: 'Piso congelado', desc: 'Deja el piso helado: frena y lastima a los que lo pisan.', radius: 50, dmg: 0.08, tick: 0.5, dur: 3, max: 6 },
    ] }),
  sanguijuelas: P({ id: 'sanguijuelas', element: 'sangre', name: 'Sanguijuelas', kind: 'wanderer',
    desc: 'Enjambres de sanguijuelas que roban vida por vos.',
    base: { damage: 6.5, cooldown: 4.29, count: 2, radius: 50, duration: 5, tick: 0.3, speed: 130, lifesteal: 0.3 },
    growth: { damage: 1.8 }, milestones: { 3: { count: 1 }, 5: { lifesteal: 0.15 }, 7: { count: 1 } },
    traits: [
      { at: 3, id: 'prenden', name: 'Se prenden', desc: 'El enjambre se pega al enemigo con más vida y no lo suelta hasta matarlo.', radius: 200 },
      { at: 6, id: 'cria', name: 'Cría', desc: 'Cada cuatro muertes nace un enjambre más chico.', kills: 4, max: 2, size: 0.6, dur: 3, dmg: 0.45 },
    ] }),
  clavos: P({ id: 'clavos', element: 'metal', name: 'Clavos', kind: 'mine',
    desc: 'Trampas de púas metálicas que estallan al pisarlas.',
    base: { damage: 40, cooldown: 1.5, count: 5, radius: 28, blast: 90 },
    growth: { damage: 9.5, blast: 5 }, milestones: { 3: { count: 2 }, 5: { count: 2 }, 7: { count: 3 } },
    traits: [
      { at: 3, id: 'metralla', name: 'Metralla', desc: 'Al estallar, la trampa dispara ocho clavos alrededor.', n: 8, dmg: 0.18 },
      { at: 6, id: 'rearma', name: 'Se rearma', desc: 'Después de estallar queda otra trampa más chica en el mismo lugar.', size: 0.8, dmg: 0.6, arm: 0.9, max: 8 },
    ] }),
  dunas: P({ id: 'dunas', element: 'arena', name: 'Dunas', kind: 'nova',
    desc: 'Una onda de arena que frena y lastima a todo lo cercano.',
    base: { damage: 18, cooldown: 4.18, radius: 240, duration: 0.6, status: { slow: { factor: 0.4, dur: 3 } } },
    growth: { damage: 3.3, radius: 12 }, milestones: { 4: { cooldown: -0.56 }, 7: { cooldown: -0.56 } },
    traits: [
      { at: 3, id: 'medanos', name: 'Médanos', desc: 'La onda deja médanos que frenan y lastiman a los que los cruzan.', n: 5, radius: 48, dmg: 0.1, tick: 0.5, dur: 3.5, max: 10 },
      { at: 6, id: 'gusano', name: 'Gusano de arena', desc: 'Un gusano gigante sale de abajo del grupo más grande de enemigos.', radius: 75, dmg: 0.6, wait: 0.4 },
    ] }),
  rio_de_lava: P({ id: 'rio_de_lava', element: 'lava', name: 'Río de lava', kind: 'beam',
    desc: 'Un chorro de lava que quema todo a su paso.',
    base: { damage: 7, cooldown: 3.58, duration: 1.3, tick: 0.1, width: 26, range: 380, status: { burn: { dps: 4.1, dur: 3 } } },
    growth: { damage: 1.7 }, milestones: { 3: { width: 8 }, 5: { duration: 0.4 }, 7: { width: 10 } },
    traits: [
      { at: 3, id: 'gotas', name: 'Salpicaduras', desc: 'El chorro salpica gotas de lava hacia los costados.', every: 0.15, dmg: 0.55 },
      { at: 6, id: 'cauce', name: 'Cauce', desc: 'Donde pasó el chorro queda un río de lava que sigue quemando.', dmg: 0.3, tick: 0.4, dur: 2.5 },
    ] }),
  coro_de_almas: P({ id: 'coro_de_almas', element: 'espiritu', name: 'Coro de almas', kind: 'chain',
    desc: 'Almas que saltan entre enemigos y los debilitan.',
    base: { damage: 18.5, cooldown: 0.88, count: 4, range: 420, jumpRange: 220, status: { slow: { factor: 0.7, dur: 1.5 } } },
    growth: { damage: 4.7 }, milestones: { 3: { count: 2 }, 5: { count: 2 }, 7: { count: 2 } },
    traits: [
      { at: 3, id: 'alma', name: 'Alma suelta', desc: 'Los enemigos que mueren sueltan un alma que persigue a otro.', dmg: 0.5, max: 6 },
      { at: 6, id: 'eco', name: 'Eco', desc: 'Un momento después las almas vuelven por el mismo camino y golpean de nuevo.', wait: 0.25, dmg: 0.3 },
    ] }),
  rayo_de_energia: P({ id: 'rayo_de_energia', element: 'energia', name: 'Rayo de energía', kind: 'beam',
    desc: 'Un haz de energía pura de gran alcance.',
    base: { damage: 6, cooldown: 4.06, duration: 1.1, tick: 0.1, width: 20, range: 520 },
    growth: { damage: 1.6 }, milestones: { 3: { width: 8 }, 5: { duration: 0.4 }, 7: { range: 150 } },
    traits: [
      { at: 3, id: 'rebota', name: 'Rebote', desc: 'El haz rebota en la punta y sale hacia otro enemigo.', range: 260, width: 0.8, dmg: 0.5 },
      { at: 6, id: 'atras', name: 'Contrahaz', desc: 'Un segundo haz sale hacia el otro lado y te cubre la espalda.', width: 0.8, dmg: 0.5 },
    ] }),
  dagas_del_vacio: P({ id: 'dagas_del_vacio', element: 'vacio', name: 'Dagas del vacío', kind: 'projectile', aim: 'ring',
    desc: 'Dagas en todas direcciones que maldicen a quien tocan.',
    base: { damage: 13.5, cooldown: 1.32, speed: 540, count: 5, pierce: 1, size: 6, range: 400, status: { curse: { dur: 4 } } },
    growth: { damage: 2 }, milestones: { 3: { count: 2 }, 5: { count: 2 }, 7: { count: 3 } },
    traits: [
      { at: 3, id: 'portal', name: 'Portales', desc: 'Al terminar su vuelo, las dagas cruzan un portal y salen al lado de otro enemigo.', range: 320, dmg: 0.35 },
      { at: 6, id: 'implosion', name: 'Implosión', desc: 'El primer enemigo que tocan queda en el centro de un agujero que chupa a los demás y estalla.', radius: 70, dmg: 0.1, max: 5 },
    ] }),
  espinas_venenosas: P({ id: 'espinas_venenosas', element: 'veneno', name: 'Espinas venenosas', kind: 'melee',
    desc: 'Un barrido de espinas que envenena en un arco amplio.',
    base: { damage: 21, cooldown: 0.92, radius: 125, arc: 150, status: { poison: { dps: 9, dur: 3 } } },
    growth: { damage: 6, radius: 6 }, milestones: { 3: { arc: 40 }, 5: { cooldown: -0.15 }, 7: { arc: 60 } },
    traits: [
      { at: 3, id: 'puas', name: 'Púas al vuelo', desc: 'Cada barrido lanza cinco púas venenosas.', n: 5, reach: 0.35, dmg: 0.35 },
      { at: 6, id: 'erizo', name: 'Erizo', desc: 'Si te lastiman, las espinas salen de golpe en todas direcciones.', wait: 2, size: 1.2, dmg: 1.5 },
    ] }),

  // ═══════════ SINERGIAS DE TRES ELEMENTOS ═══════════
  apocalipsis: P({ id: 'apocalipsis', element: 'fuego', kind: 'strike', target: 'random', evolved: true, name: 'Apocalipsis',
    desc: 'Meteoros eléctricos caen sin parar alrededor tuyo.',
    base: { damage: 90, cooldown: 1.6, count: 3, radius: 120, delay: 0.5, knockback: 150, status: { burn: { dps: 10, dur: 3 }, stun: { dur: 0.5 } } } }),
  pacto_helado: P({ id: 'pacto_helado', element: 'hielo', kind: 'aura', evolved: true, name: 'Pacto helado',
    desc: 'Un aura de sangre congelada que cura y paraliza.',
    base: { damage: 47, tick: 0.4, radius: 230, lifesteal: 0.4, status: { slow: { factor: 0.3, dur: 1.5 } } } }),
  nucleo_planetario: P({ id: 'nucleo_planetario', element: 'lava', kind: 'orbit', evolved: true, name: 'Núcleo planetario',
    desc: 'Placas de magma y metal orbitan lentamente aplastando todo.',
    base: { damage: 101, count: 5, radius: 150, size: 24, rotSpeed: 1.8, hitCd: 0.4, knockback: 200, status: { burn: { dps: 18, dur: 3 }, stun: { dur: 0.6 } } } }),
  ascension_total: P({ id: 'ascension_total', element: 'luz', kind: 'beam', evolved: true, name: 'Ascensión total',
    desc: 'Un haz de luz, energía y espíritu que cruza la pantalla entera.',
    base: { damage: 20, cooldown: 3.14, duration: 2.0, tick: 0.1, width: 60, range: 1100, status: { stun: { dur: 0.3 } } } }),
  fin_de_los_tiempos: P({ id: 'fin_de_los_tiempos', element: 'vacio', kind: 'pool', target: 'enemy', evolved: true, name: 'Fin de los tiempos',
    desc: 'Un abismo venenoso que atrae, maldice y disuelve.',
    base: { damage: 16.5, cooldown: 7.37, count: 2, radius: 240, duration: 5, tick: 0.2, pull: 320, status: { poison: { dps: 11, dur: 4 }, curse: { dur: 4 } } } }),
  jardin_venenoso: P({ id: 'jardin_venenoso', element: 'naturaleza', kind: 'mine', evolved: true, name: 'Jardín venenoso',
    desc: 'Flores carnívoras que estallan en veneno y agua.',
    base: { damage: 120, cooldown: 0.9, count: 10, radius: 40, blast: 140, status: { poison: { dps: 12, dur: 4 }, wet: { dur: 4 } } } }),

  // ═══════════ EVOLUCIONES FINALES (poder al máximo + ítem) ═══════════
  sol_naciente: P({ id: 'sol_naciente', element: 'fuego', kind: 'projectile', aim: 'nearest', evolved: true, ultimate: true, name: 'Sol naciente',
    desc: 'Soles que atraviesan todo, explotan a su paso y dejan el piso en llamas.',
    base: { damage: 46, cooldown: 1, speed: 380, count: 3, spread: 30, pierce: 99, size: 18, range: 900, knockback: 120, status: { burn: { dps: 10, dur: 4 } } },
    traits: [{ id: 'explota', de: 'bola_fuego', radius: 70, dmg: 0.4, every: 0.5 }, { id: 'llamas', de: 'bola_fuego', radius: 50, dmg: 0.05, dur: 2.5, tick: 0.5, max: 8 }] }),
  infierno: P({ id: 'infierno', element: 'fuego', kind: 'aura', evolved: true, ultimate: true, name: 'Infierno',
    desc: 'Un anillo de fuego enorme que escupe brasas y estalla en ondas de llamas.',
    base: { damage: 73, tick: 0.3, radius: 260, status: { burn: { dps: 25, dur: 3 } } },
    traits: [{ id: 'brasas', de: 'anillo_fuego', every: 1.2, n: 8, dmg: 0.8 }, { id: 'corona', de: 'anillo_fuego', every: 2.5, reach: 1.5, dmg: 1.6 }] }),
  maremoto: P({ id: 'maremoto', element: 'agua', kind: 'melee', evolved: true, ultimate: true, name: 'Maremoto',
    desc: 'Latigazos de agua en todas direcciones, con filos que salen disparados y una segunda vuelta más grande.',
    base: { damage: 100, cooldown: 0.59, radius: 200, arc: 360, knockback: 200, status: { wet: { dur: 5 } } },
    traits: [{ id: 'salpica', de: 'latigo_agua', n: 8, size: 1.2, dmg: 0.3 }, { id: 'vuelta', de: 'latigo_agua', size: 1.3, dmg: 0.4 }] }),
  tsunami: P({ id: 'tsunami', element: 'agua', kind: 'nova', evolved: true, ultimate: true, name: 'Tsunami',
    desc: 'Una ola gigante que arrasa con todo, vuelve y revienta en géiseres.',
    base: { damage: 120, cooldown: 2.5, radius: 420, duration: 0.7, knockback: 500, status: { wet: { dur: 5 } } },
    traits: [{ id: 'resaca', de: 'ola', dmg: 0.3 }, { id: 'rompiente', de: 'ola', n: 14, radius: 60, dmg: 0.4 }] }),
  cinturon_asteroides: P({ id: 'cinturon_asteroides', element: 'tierra', kind: 'orbit', evolved: true, ultimate: true, name: 'Cinturón de asteroides',
    desc: 'Un anillo de asteroides gigantes que salen disparados, y otro más lejos que gira para el otro lado.',
    base: { damage: 82.5, count: 8, radius: 160, size: 22, rotSpeed: 3, hitCd: 0.3, knockback: 250, status: { stun: { dur: 0.5 } } },
    traits: [{ id: 'pedrada', de: 'rocas_orbitales', every: 1.2, range: 420, dmg: 0.8 }, { id: 'exterior', de: 'rocas_orbitales', reach: 1.6, share: 0.75, dmg: 0.35 }] }),
  falla_tectonica: P({ id: 'falla_tectonica', element: 'tierra', kind: 'strike', target: 'enemy', evolved: true, ultimate: true, name: 'Falla tectónica',
    desc: 'La tierra se abre bajo docenas de enemigos y los pinchos que quedan clavados revientan.',
    base: { damage: 42.5, cooldown: 2.03, count: 8, radius: 80, delay: 0.3, status: { stun: { dur: 1.2 } } },
    traits: [{ id: 'hilera', de: 'estalagmita', n: 1, size: 0.7, dmg: 0.3 }, { id: 'revienta', de: 'estalagmita', wait: 1.2, radius: 90, dmg: 0.3, max: 12 }] }),
  huracan_de_cuchillas: P({ id: 'huracan_de_cuchillas', element: 'aire', kind: 'projectile', aim: 'ring', evolved: true, ultimate: true, name: 'Huracán de cuchillas',
    desc: 'Una tormenta de cuchillas que giran en espiral y dejan remolinos por todos lados.',
    base: { damage: 27.2, cooldown: 0.7, speed: 700, count: 16, pierce: 6, size: 9, range: 600 },
    traits: [{ id: 'espiral', de: 'cuchillas_viento', turn: 5, open: 1.8, longer: 1.2 }, { id: 'remolino', de: 'cuchillas_viento', radius: 32, dur: 0.8, tick: 0.3, dmg: 0.2, max: 14 }] }),
  ciclon: P({ id: 'ciclon', element: 'aire', kind: 'wanderer', evolved: true, ultimate: true, name: 'Ciclón',
    desc: 'Tornados enormes que levantan todo a su paso y se parten en dos al terminar.',
    base: { damage: 20, cooldown: 3, count: 3, radius: 130, duration: 8, tick: 0.2, speed: 150, knockback: 120 },
    traits: [{ id: 'levanta', de: 'tornado', every: 1, max: 3, dmg: 1, radius: 40 }, { id: 'parte', de: 'tornado', size: 0.5, dur: 2.5, dmg: 0.4 }] }),
  luz_divina: P({ id: 'luz_divina', element: 'luz', kind: 'beam', evolved: true, ultimate: true, name: 'Luz divina',
    desc: 'Un haz colosal que se abre en rayos de colores mientras caen pilares de luz.',
    base: { damage: 17.6, cooldown: 2.42, duration: 2.5, tick: 0.1, width: 90, range: 800, status: { stun: { dur: 0.4 } } },
    traits: [{ id: 'prisma', de: 'rayo_sagrado', open: 0.45, range: 320, width: 0.4, dmg: 0.3 }, { id: 'pilares', de: 'rayo_sagrado', every: 0.2, range: 420, radius: 60, dmg: 1.8 }] }),
  constelacion: P({ id: 'constelacion', element: 'luz', kind: 'projectile', aim: 'random', homing: true, evolved: true, ultimate: true, name: 'Constelación',
    desc: 'Docenas de estrellas con satélites que persiguen a los enemigos y se dividen.',
    base: { damage: 36, cooldown: 0.6, speed: 340, count: 6, pierce: 4, size: 10, range: 1200 },
    traits: [{ id: 'satelites', de: 'orbe_luz', n: 2, reach: 28, dmg: 0.2 }, { id: 'divide', de: 'orbe_luz', n: 3, dmg: 0.25 }] }),
  tormenta_de_dagas: P({ id: 'tormenta_de_dagas', element: 'oscuridad', kind: 'projectile', aim: 'ring', evolved: true, ultimate: true, name: 'Tormenta de dagas',
    desc: 'Dagas de sombra que llueven en todas direcciones, doblan en el aire y no perdonan a nadie.',
    base: { damage: 21, cooldown: 0.53, speed: 650, count: 10, pierce: 3, size: 7, range: 550, status: { curse: { dur: 3 } } },
    traits: [{ id: 'acechan', de: 'dagas_sombra', wait: 0.12, range: 320, turn: 8, longer: 1.2 }, { id: 'doble', de: 'dagas_sombra', n: 6, dmg: 0.2 }] }),
  agujero_del_olvido: P({ id: 'agujero_del_olvido', element: 'oscuridad', kind: 'aura', evolved: true, ultimate: true, name: 'Agujero del olvido',
    desc: 'Un abismo que atrae a todo el mapa, lo golpea con tentáculos y se traga lo que queda.',
    base: { damage: 18, tick: 0.25, radius: 300, pull: 320, status: { curse: { dur: 2 } } },
    traits: [{ id: 'tentaculos', de: 'abismo', every: 0.7, n: 4, radius: 44, dmg: 2, stun: 0.3 }, { id: 'devora', de: 'abismo', under: 0.15 }] }),
  tormenta_electrica: P({ id: 'tormenta_electrica', element: 'rayo', kind: 'chain', evolved: true, ultimate: true, name: 'Tormenta eléctrica',
    desc: 'Un rayo doble que salta entre decenas de enemigos y estalla en las puntas.',
    base: { damage: 70, cooldown: 0.57, count: 16, range: 600, jumpRange: 260, status: { stun: { dur: 0.4 } } },
    traits: [{ id: 'descarga', de: 'cadena_rayos', radius: 60, dmg: 0.15 }, { id: 'divide' }] }),
  cero_absoluto: P({ id: 'cero_absoluto', element: 'hielo', kind: 'projectile', aim: 'nearest', evolved: true, ultimate: true, name: 'Cero absoluto',
    desc: 'Lanzas de hielo que congelan filas enteras y se parten en esquirlas.',
    base: { damage: 32, cooldown: 0.81, speed: 750, count: 4, spread: 40, pierce: 20, size: 10, range: 800, status: { stun: { dur: 1.2 } } },
    traits: [{ id: 'esquirlas', de: 'fragmento_hielo', n: 5, dmg: 0.25 }, { id: 'escarcha', de: 'fragmento_hielo', hits: 3, freeze: 1.2, radius: 60, dmg: 0.5 }] }),
  bosque_viviente: P({ id: 'bosque_viviente', element: 'naturaleza', kind: 'melee', evolved: true, ultimate: true, name: 'Bosque viviente',
    desc: 'Lianas gigantes que azotan en círculo completo y dejan brotes y flores carnívoras.',
    base: { damage: 116, cooldown: 0.67, radius: 210, arc: 360, knockback: 120, status: { slow: { factor: 0.4, dur: 2 } } },
    traits: [{ id: 'brotes', de: 'enredadera', n: 5, radius: 30, dur: 2, tick: 0.5, dmg: 0.1, max: 12 }, { id: 'flor', de: 'enredadera', swings: 4, size: 34, range: 150, dur: 5, every: 0.5, dmg: 0.5, max: 3 }] }),
  plaga: P({ id: 'plaga', element: 'naturaleza', kind: 'projectile', aim: 'random', homing: true, evolved: true, ultimate: true, name: 'Plaga',
    desc: 'Esporas letales que dejan nubes de veneno y brotan de cada enemigo que cae.',
    base: { damage: 27, cooldown: 0.33, speed: 220, count: 4, pierce: 2, size: 8, range: 800, status: { poison: { dps: 17, dur: 5 } } },
    traits: [{ id: 'nube', de: 'esporas', radius: 38, dur: 1.4, tick: 0.35, dmg: 0.12, max: 14 }, { id: 'brota', de: 'esporas', n: 2, dmg: 0.4, max: 20 }] }),
};

export const POWER_LIST = Object.values(POWERS);
export const powersOfElement = (el) => POWER_LIST.filter((p) => p.element === el && !p.evolved);
// Poderes con los que se puede empezar una partida (excluye los que serían suicidas en nivel 1).
export const starterPowersOfElement = (el) => powersOfElement(el).filter((p) => p.starter !== false);

// Nombres en español para mostrar cambios de estadísticas al subir de nivel.
export const STAT_NAMES = {
  damage: 'Daño', cooldown: 'Recarga', count: 'Cantidad', pierce: 'Perforación', radius: 'Radio', size: 'Tamaño',
  speed: 'Velocidad', duration: 'Duración', range: 'Alcance', knockback: 'Empuje', rotSpeed: 'Rotación', width: 'Ancho',
  pull: 'Atracción', jumpRange: 'Salto', tick: 'Intervalo', spread: 'Dispersión', delay: 'Retraso', hitCd: 'Recarga por golpe',
  arc: 'Arco', blast: 'Explosión', lifesteal: 'Robo de vida',
};

export const KIND_NAMES = {
  projectile: 'Proyectil', aura: 'Aura', orbit: 'Órbita', strike: 'Impacto', chain: 'Cadena', nova: 'Onda',
  beam: 'Haz', wanderer: 'Errante', melee: 'Cuerpo a cuerpo', pool: 'Zona', mine: 'Trampa',
};
