// Parámetros globales del juego. Tocá estos números para balancear rápido.
export const CONFIG = {
  gameName: 'Element Survival',
  player: {
    baseHp: 100,
    baseSpeed: 220,       // px por segundo
    baseRegen: 0,         // sin regeneración: solo corazones e ítems curan
    pickupRadius: 110,    // radio de atracción de orbes
    maxPowers: 6,         // slots de poderes activos
    maxItems: 8,          // slots de ítems
    maxElements: 4,       // elementos desbloqueables por partida (incluye el de la clase)
    invulnAfterHit: 0.5,  // segundos de invulnerabilidad tras recibir daño
    rerolls: 2,           // rerolls de cartas por partida (los ítems pueden sumar)
    banishes: 2,          // cartas que se pueden desterrar por partida (no vuelven a aparecer)
    skipGold: 20,         // oro por saltar una subida de nivel
  },
  enemies: {
    maxAlive: 900,        // tope de enemigos vivos (enjambres grandes)
    maxShots: 90,         // con tantos disparos en el aire, los enemigos comunes esperan (élites y jefes no)
    contactCooldown: 1.0,
    despawnDist: 2200,    // si un enemigo queda más lejos, se reubica cerca del jugador
    rotationSec: 150,     // cada cuántos segundos cambia el par de enemigos (2,5 min)
    baseRate: 5.0,        // enemigos por segundo al inicio
    ratePerMinute: 1.6,   // cuánto sube la tasa por minuto
    hordeEverySec: 300,   // horda en anillo cada 5 minutos
    eliteEverySec: 55,    // un élite (con cofre) cada tantos segundos al inicio; baja con el tiempo
  },
  boss: {
    intervalSec: 360,     // un jefe cada 6 minutos (6, 12, 18 y 24): así aparecen los 4 jefes de cada mapa
    enrageSec: 75,        // si el jefe sigue vivo después de esto se enfurece (ignorarlo no conviene)
    leashDist: 1300,      // si el jefe queda más lejos, reaparece cerca del borde de la pantalla
  },
  orbs: {
    maxAlive: 45,
    spawnEvery: 0.6,
    despawnDist: 2400,
    weights: { azul: 70, morado: 22, dorado: 8 }, // rojo: solo jefes
    values: { azul: 4, morado: 14, dorado: 45, rojo: 250 },
  },
  places: { cell: 2000, chance: 0.6, coins: 4 }, // lugares únicos del mapa: tamaño de la grilla y probabilidad por celda
  specials: { everySec: 7, perMinute: 0.2, minSec: 2.5 }, // cada cuánto aparece un enemigo de apoyo (menos segundos por minuto jugado)
  // Pozo de los recuerdos: guarda un ítem de la partida; después se puede empezar con él pagando oro
  stash: { max: 8, wellAt: 210, cost: { gris: 80, verde: 120, azul: 200, morado: 400, dorado: 700, rojo: 1200, blanco: 2500 } },
  // Eventos, altares y misiones: uno de cada tipo cada 2,5 minutos, con el primero corrido para que no caigan juntos
  events: { firstAt: 150, everySec: 150 },
  altars: {
    firstAt: 45, everySec: 150,        // segundos: primer altar y cada cuánto aparece otro
    maxAlive: 2,
    minDist: 620, maxDist: 950,        // a qué distancia del jugador aparecen
    despawnDist: 3200,
    radius: 120, chargeSec: 10,        // zona y segundos adentro para cargarlo (afuera se descarga a la mitad de velocidad)
    extraRate: 3,                      // enemigos extra por segundo mientras se carga
    maxBlessings: 5,                   // bendiciones por rama
    blessDamage: 0.12, blessArea: 0.05,
    challengeFirstAt: 150, challengeEverySec: 210,
    challengeRadius: 80, challengeChargeSec: 2.5, challengeEnemies: 12, challengeSec: 50,
  },
  missions: { firstAt: 100, everySec: 150, afterSec: 30, gold: 25, goldPerMinute: 4 },
  hearts: {
    dropChance: 0.005,    // probabilidad por enemigo común muerto
    spawnEvery: 45,       // segundos entre corazones que aparecen solos por el mapa
    heal: 15,             // vida fija que cura
    healPct: 0.08,        // más este porcentaje de la vida máxima
  },
  chest: {
    rewards: { gris: 1, verde: 1, azul: 2, morado: 2, dorado: 3, rojo: 4, blanco: 5 },
  },
  limits: { maxTexts: 120, maxEffects: 260, maxParticles: 1000 },
};
