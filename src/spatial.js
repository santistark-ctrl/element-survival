// Grilla espacial uniforme para consultas rápidas de enemigos cercanos.
// Las entidades grandes (jefes, élites agrandados) van a una lista aparte que
// se revisa siempre, así una consulta nunca se pierde a un enemigo enorme cuyo
// centro cae fuera de las celdas que toca el círculo.
const BIG = 40;     // tamaño a partir del cual una entidad va a la lista de grandes
const MARGIN = 40;  // margen fijo: cubre el radio de cualquier entidad chica

export class Grid {
  constructor(cell = 96) {
    this.cell = cell;
    this.map = new Map();
    this.big = [];
  }
  clear() { this.map.clear(); this.big.length = 0; }
  // Clave única para |cx|,|cy| < 32768 celdas (más de 3 millones de px).
  key(cx, cy) { return (cx + 32768) * 65536 + (cy + 32768); }
  insert(e) {
    if (e.size > BIG) { this.big.push(e); return; }
    const cx = Math.floor(e.x / this.cell), cy = Math.floor(e.y / this.cell);
    const k = this.key(cx, cy);
    let a = this.map.get(k);
    if (!a) { a = []; this.map.set(k, a); }
    a.push(e);
  }
  // Llama cb(e) para cada entidad que pueda tocar el círculo (x, y, r).
  // `r` es el radio del efecto: el margen por el tamaño del enemigo lo pone la grilla.
  query(x, y, r, cb) {
    const c = this.cell, rr = r + MARGIN;
    const x0 = Math.floor((x - rr) / c), x1 = Math.floor((x + rr) / c);
    const y0 = Math.floor((y - rr) / c), y1 = Math.floor((y + rr) / c);
    for (let cx = x0; cx <= x1; cx++) {
      for (let cy = y0; cy <= y1; cy++) {
        const a = this.map.get(this.key(cx, cy));
        if (!a) continue;
        for (let i = 0; i < a.length; i++) { const e = a[i]; if (!e.dead) cb(e); }
      }
    }
    for (let i = 0; i < this.big.length; i++) {
      const e = this.big[i];
      if (e.dead) continue;
      const dx = e.x - x, dy = e.y - y, m = r + e.size;
      if (dx * dx + dy * dy <= m * m) cb(e);
    }
  }
  // Enemigo vivo más cercano dentro de `range` (busca en anillos crecientes).
  nearest(x, y, range, exclude = null) {
    let best = null, bd = range * range;
    const test = (e) => {
      if (exclude && exclude.has(e.id)) return;
      const dx = e.x - x, dy = e.y - y, d = dx * dx + dy * dy;
      if (d < bd) { bd = d; best = e; }
    };
    for (let r = 160; ; r *= 2) {
      const lim = Math.min(r, range);
      this.query(x, y, lim, test);
      if (best || lim >= range) break;
    }
    return best;
  }
}
