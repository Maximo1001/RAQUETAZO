// Cuadro de 16: sorteo con cabezas de serie, simulación coherente de los demás partidos y avance de rondas.
import { PLAYERS, playerById } from './data/players.js';
import { SLAMS } from './data/venues.js';
import { FORMATS } from './scoring.js';

export const ROUNDS = ['Octavos de final', 'Cuartos de final', 'Semifinal', 'Final'];
export const ROUND_SHORT = ['Octavos', 'Cuartos', 'Semis', 'Final'];
const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

export const roundName = (t, r = t.round) => ROUNDS[r];
export const strength = (p, surface) => p.ovr * .55 + p.aff[surface] * .33 + p.style.clutch * .12;

/** Sorteo: 8 cabezas de serie repartidos por secciones; el resto, al azar. rounds[r] = lista de ids en orden de cuadro */
export function createTournament(slamId, me, opts) {
  const surf = SLAMS[slamId].surface;
  // Entran los de casa y los más fuertes, con algo de azar para que cada cuadro sea distinto
  const all = [playerById(me), ...PLAYERS.filter((p) => p.id !== me && !(opts.fuera || []).includes(p.id)).map((p) => [p, strength(p, surf) + Math.random() * 14 + (p.el === surf ? 5 : 0)]).sort((a, b) => b[1] - a[1]).slice(0, 15).map((q) => q[0])];
  const seeds = [...all].sort((a, b) => strength(b, surf) - strength(a, surf)).slice(0, 4), rest = shuffle(all.filter((p) => !seeds.includes(p))), slots = new Array(16).fill(null);
  slots[0] = seeds[0]; slots[15] = seeds[1]; const q = shuffle([seeds[2], seeds[3]]); slots[4] = q[0]; slots[11] = q[1]; for (let i = 0; i < 16; i++) if (!slots[i]) slots[i] = rest.pop();
  return {
    slam: slamId, me, round: 0, rounds: [slots.map((p) => p.id)], results: [[]], seeds: Object.fromEntries(seeds.map((p, i) => [p.id, i + 1])),
    bestOf: opts.bestOf, format: opts.format, difficulty: opts.difficulty, done: false, champion: null, night: !!opts.night, stats: { sets: [0, 0], aces: 0, winners: 0, ue: 0, pts: 0, time: 0, matches: [] },
  };
}
export function currentMatch(t) {
  const r = t.rounds[t.round], i = r.indexOf(t.me); if (i < 0) return null;
  const k = Math.floor(i / 2); return { k, me: t.me, rival: r[i % 2 ? i - 1 : i + 1] };
}
function simSet(pa, games) {
  // pa: probabilidad de que A gane un punto neutro; simula juego a juego con ventaja de saque
  let a = 0, b = 0, srv = Math.random() < .5;
  const g = (q) => { const o = 1 - q; return q ** 4 * (1 + 4 * o + 10 * o * o) + 20 * (q * o) ** 3 * q * q / (q * q + o * o); };
  for (;;) {
    const q = srv ? pa + .115 : pa - .115;
    if (Math.random() < g(Math.min(.92, Math.max(.08, q)))) a++; else b++;
    srv = !srv;
    if ((a >= games && a - b >= 2) || (b >= games && b - a >= 2)) return [a, b];
    if (a === games && b === games) return Math.random() < pa * 1.4 - .2 ? [a + 1, b] : [a, b + 1];
  }
}
export function simulateMatch(idA, idB, surface, bestOf, format) {
  const A = playerById(idA), B = playerById(idB), form = (Math.random() - .5) * 8;
  const pa = .5 + (strength(A, surface) - strength(B, surface) + form) * .0068;
  if (FORMATS[format].pts) { const n = FORMATS[format].pts, w = Math.random() < 1 / (1 + Math.exp(-(pa - .5) * 26)); return { w: w ? idA : idB, l: w ? idB : idA, score: `${n}-${Math.floor(Math.random() ** .8 * n)}` }; }
  const need = (bestOf + 1) / 2, sets = []; let w = [0, 0];
  while (w[0] < need && w[1] < need) { const s = simSet(pa, FORMATS[format].games); sets.push(s); w[s[0] > s[1] ? 0 : 1]++; }
  const win = w[0] > w[1] ? 0 : 1;
  return { w: win ? idB : idA, l: win ? idA : idB, score: sets.map((s) => `${s[win]}-${s[1 - win]}`).join(' ') };
}
/** Registra el resultado del usuario, simula el resto de la ronda y avanza. Devuelve 'next' | 'out' | 'champion' */
export function advance(t, userWon, scoreText) {
  const surf = SLAMS[t.slam].surface, r = t.rounds[t.round], res = [], next = [];
  for (let k = 0; k < r.length / 2; k++) {
    const a = r[k * 2], b = r[k * 2 + 1]; let m;
    if (a === t.me || b === t.me) { const o = a === t.me ? b : a; m = { w: userWon ? t.me : o, l: userWon ? o : t.me, score: scoreText, user: true }; }
    else m = simulateMatch(a, b, surf, t.bestOf, t.format);
    res.push(m); next.push(m.w);
  }
  t.results[t.round] = res; t.rounds.push(next); t.round++;
  if (!userWon) {
    // El torneo termina sin el usuario
    while (t.rounds[t.round].length > 1) {
      const q = t.rounds[t.round], rr = [], nn = [];
      for (let k = 0; k < q.length / 2; k++) { const m = simulateMatch(q[k * 2], q[k * 2 + 1], surf, t.bestOf, t.format); rr.push(m); nn.push(m.w); }
      t.results[t.round] = rr; t.rounds.push(nn); t.round++;
    }
    t.done = true; t.champion = t.rounds[t.round][0]; return 'out';
  }
  if (t.rounds[t.round].length === 1) { t.done = true; t.champion = t.me; return 'champion'; }
  return 'next';
}
