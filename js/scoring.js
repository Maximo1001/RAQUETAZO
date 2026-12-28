// Reglas de puntuación: juego, ventaja, tie-break, sets y cambios de lado.
export const FORMATS = {
  full: { id: 'full', name: 'Completo', games: 6, desc: 'Sets a 6 juegos, tie-break a 6-6' },
  short: { id: 'short', name: 'Corto', games: 4, desc: 'Sets a 4 juegos, con ventajas' },
  flash: { id: 'flash', name: 'Rápido', games: 3, desc: 'Sets a 3 juegos, con ventajas' },
  duel: { id: 'duel', name: 'Duelo', games: 1, pts: 5, winBy: 1, golden: true, desc: 'El primero que llega a 5 puntos' },
  siete: { id: 'siete', name: 'A 7 puntos', games: 1, pts: 7, winBy: 1, golden: true, desc: 'El primero que llega a 7 puntos' },
  once: { id: 'once', name: 'A 11 puntos', games: 1, pts: 11, winBy: 1, golden: true, desc: 'El primero que llega a 11 puntos' },
  reloj45: { id: 'reloj45', name: '45 segundos', games: 1, pts: 99, winBy: 1, golden: true, time: 45, desc: 'Gana quien lleve más puntos cuando se vacíe el reloj' },
  reloj: { id: 'reloj', name: 'Un minuto', games: 1, pts: 99, winBy: 1, golden: true, time: 60, desc: 'Gana quien lleve más puntos cuando se vacíe el reloj' },
  reloj90: { id: 'reloj90', name: 'Minuto y medio', games: 1, pts: 99, winBy: 1, golden: true, time: 90, desc: 'Gana quien lleve más puntos cuando se vacíe el reloj' },
  jefe: { id: 'jefe', name: 'Jefe', games: 1, pts: 99, winBy: 1, golden: true, jefe: true, desc: 'Vacía su barra de vida antes de quedarte sin corazones' },
  eterno: { id: 'eterno', name: 'Sin final', games: 1, pts: 9999, winBy: 1, golden: true, desc: 'Nadie gana. Que la bola no caiga' },
  king: { id: 'king', name: 'Supervivencia', games: 1, pts: 3, winBy: 1, golden: true, desc: 'El primero que llega a 3 puntos' },
};
export class Score {
  constructor({ bestOf = 3, format = 'full', finalTB = 7 } = {}) {
    this.bestOf = bestOf; this.need = (bestOf + 1) / 2; const F = FORMATS[format]; this.games = F.games; this.golden = !!F.golden; this.need1 = F.pts || 4; this.king = !!F.pts; this.time = F.time || 0; this.out = false; this.winBy = F.winBy || 2; this.format = format; this.finalTB = finalTB;
    this.pts = [0, 0]; this.sets = [[0, 0]]; this.won = [0, 0]; this.tbs = []; this.server = 0; this.tb = false; this.tbFirst = 0; this.winner = -1;
    this.jefe = !!F.jefe; this.hp = [5, 12]; this.max = [5, 12]; this.dmg = 1;
    this.swapped = false; // extremos cambiados respecto al inicio
  }
  get cur() { return this.sets[this.sets.length - 1]; }
  get tbTarget() { return this.won[0] === this.need - 1 && this.won[1] === this.need - 1 ? this.finalTB : 7; }
  get right() { return (this.pts[0] + this.pts[1]) % 2 === 0; } // lado de iguales (derecha del sacador)
  /** Resultado hipotético: 'game' | 'set' | 'match' | null si i gana el punto */
  would(i) {
    const p = [...this.pts]; p[i]++; const o = 1 - i; if (this.jefe) return this.hp[o] <= 1 ? 'match' : null; if (this.time) return this.out && p[i] > p[o] ? 'match' : null;
    const game = this.tb ? p[i] >= this.tbTarget && p[i] - p[o] >= 2 : p[i] >= this.need1 && (this.golden || p[i] - p[o] >= 2);
    if (!game) return null;
    const g = [...this.cur]; g[i]++;
    const set = this.tb || (g[i] >= this.games && g[i] - g[o] >= this.winBy);
    if (!set) return 'game';
    return this.won[i] + 1 >= this.need ? 'match' : 'set';
  }
  /** Devuelve {level, swap} */
  point(i) {
    if (this.jefe) { const o = 1 - i; this.pts[i]++; this.hp[o] = Math.max(0, this.hp[o] - this.dmg); if ((this.pts[0] + this.pts[1]) % 2 === 0) this.server = 1 - this.server; if (!this.hp[o]) { this.winner = i; this.won[i]++; this.fin = [...this.pts]; return { level: 'match', swap: false, tbStart: false }; } return { level: null, swap: false, tbStart: false }; }
    if (this.time) { this.pts[i]++; if ((this.pts[0] + this.pts[1]) % 2 === 0) this.server = 1 - this.server; const [a, b] = this.pts; if (this.out && a !== b) { this.winner = a > b ? 0 : 1; this.won[this.winner]++; this.fin = [a, b]; return { level: 'match', swap: false, tbStart: false }; } return { level: null, swap: false, tbStart: false }; }
    const level = this.would(i), res = { level, swap: false, tbStart: false };
    this.pts[i]++; if (level) this.fin = [...this.pts];
    if (!level) {
      if (this.tb) { const n = this.pts[0] + this.pts[1]; if (n % 2 === 1) this.server = 1 - this.server; if (n % 6 === 0) res.swap = true; } else if (this.king && (this.pts[0] + this.pts[1]) % 2 === 0) this.server = 1 - this.server;
      if (res.swap) this.swapped = !this.swapped;
      return res;
    }
    const tbs = this.tb ? [...this.pts] : null;
    this.cur[i]++;
    const total = this.cur[0] + this.cur[1];
    if (this.tb) this.server = 1 - this.tbFirst; else this.server = 1 - this.server;
    this.pts = [0, 0]; this.tb = false;
    res.swap = total % 2 === 1;
    if (level !== 'game') {
      this.tbs.push(tbs); this.won[i]++;
      if (level === 'match') { this.winner = i; res.swap = false; if (this.king) this.pts = [...this.fin]; return res; }
      this.sets.push([0, 0]);
    } else if (this.cur[0] === this.games && this.cur[1] === this.games) { this.tb = true; this.tbFirst = this.server; res.tbStart = true; }
    if (res.swap) this.swapped = !this.swapped;
    return res;
  }
  label(i) {
    const a = this.pts[i], b = this.pts[1 - i];
    if (this.tb || this.king) return String(a);
    if (a >= 3 && b >= 3) return a > b ? 'V' : a === b ? '40' : '';
    return ['0', '15', '30', '40'][a];
  }
  get goldenPoint() { return !this.jefe && this.golden && !this.tb && this.pts[0] === this.need1 - 1 && this.pts[1] === this.need1 - 1; }
  get deuce() { return !this.tb && !this.king && this.pts[0] >= 3 && this.pts[0] === this.pts[1]; }
  /** Situación especial del punto: {kind:'MATCH POINT'|'SET POINT'|'BREAK POINT', i} */
  pressure() {
    for (const k of ['match', 'set']) for (const i of [0, 1]) if (this.would(i) === k) return { kind: k === 'match' ? 'MATCH POINT' : 'SET POINT', i };
    const r = 1 - this.server;
    if (!this.tb && this.would(r) === 'game') return { kind: 'BREAK POINT', i: r };
    return null;
  }
  text(i = 0) {
    if (this.king) { const f = this.fin || this.pts; return `${f[i]}-${f[1 - i]}`; }
    return this.sets.filter((s) => s[0] + s[1] > 0).map((s, k) => `${s[i]}-${s[1 - i]}${this.tbs[k] ? `(${Math.min(...this.tbs[k])})` : ''}`).join('  ');
  }
}
