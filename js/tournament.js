// Cuadro de 16: sorteo con cabezas de serie, simulación coherente de los demás partidos y avance de rondas.
import { PLAYERS, playerById } from './data/players.js';
import { SLAMS } from './data/venues.js';
import { FORMATS } from './scoring.js';

export const ROUNDS = ['Octavos de final', 'Cuartos de final', 'Semifinal', 'Final'];
export const ROUND_SHORT = ['Octavos', 'Cuartos', 'Semis', 'Final'];
const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

export const FROUNDS = ['Grupo · Jornada 1', 'Grupo · Jornada 2', 'Grupo · Jornada 3', 'Semifinal', 'Final'];
export const roundName = (t, r = t.round) => (t.finals ? FROUNDS : ROUNDS)[r];
export const strength = (p, surface) => p.ovr * .55 + p.aff[surface] * .33 + p.style.clutch * .12;

/** Sorteo: 8 cabezas de serie repartidos por secciones; el resto, al azar. rounds[r] = lista de ids en orden de cuadro */
export function createTournament(slamId, me, opts) {
  const surf = SLAMS[slamId].surface;
  // Entran los de casa y los más fuertes, con algo de azar para que cada cuadro sea distinto
  const all = [playerById(me), ...PLAYERS.filter((p) => p.id !== me).map((p) => [p, strength(p, surf) + Math.random() * 9 + (p.el === surf ? 3 : 0)]).sort((a, b) => b[1] - a[1]).slice(0, 15).map((q) => q[0])];
  const seeds = [...all].sort((a, b) => strength(b, surf) - strength(a, surf)).slice(0, 4), rest = shuffle(all.filter((p) => !seeds.includes(p))), slots = new Array(16).fill(null);
  slots[0] = seeds[0]; slots[15] = seeds[1]; const q = shuffle([seeds[2], seeds[3]]); slots[4] = q[0]; slots[11] = q[1]; for (let i = 0; i < 16; i++) if (!slots[i]) slots[i] = rest.pop();
  return {
    slam: slamId, me, round: 0, rounds: [slots.map((p) => p.id)], results: [[]], seeds: Object.fromEntries(seeds.map((p, i) => [p.id, i + 1])),
    bestOf: opts.bestOf, format: opts.format, difficulty: opts.difficulty, done: false, champion: null, night: !!opts.night, stats: { sets: [0, 0], aces: 0, winners: 0, ue: 0, pts: 0, time: 0, matches: [] },
  };
}
/** Finals: ocho jugadores en dos grupos de cuatro; pasan los dos primeros de cada uno */
export function createFinals(me, opts) {
  const top = [playerById(me), ...PLAYERS.filter((p) => p.id !== me).map((p) => [p, strength(p, 'cosmos') + Math.random() * 10]).sort((a, b) => b[1] - a[1]).slice(0, 7).map((q) => q[0])].sort((a, b) => strength(b, 'cosmos') - strength(a, 'cosmos')).map((p) => p.id); const G = [[top[0]], [top[1]]]; for (let i = 2; i < 8; i += 2) { const pr = shuffle([top[i], top[i + 1]]); G[0].push(pr[0]); G[1].push(pr[1]); }
  return { slam: 'cosmos', finals: true, me, round: 0, groups: G, games: [], semis: null, final: null, results: [], bestOf: opts.bestOf, format: opts.format, difficulty: opts.difficulty, done: false, champion: null, night: true, stats: { sets: [0, 0], aces: 0, winners: 0, ue: 0, pts: 0, time: 0, matches: [] } };
}
const PAIR = [[[0, 3], [1, 2]], [[0, 2], [1, 3]], [[0, 1], [2, 3]]];
export function standings(t, g) { return t.groups[g].map((id) => { const M = t.games.filter((m) => m.g === g && (m.w === id || m.l === id)); return { id, p: M.length, w: M.filter((m) => m.w === id).length, s: M.reduce((a, m) => a + (m.w === id ? m.sd : -m.sd), 0), gd: M.reduce((a, m) => a + (m.w === id ? m.gd : -m.gd), 0) }; }).sort((a, b) => b.w - a.w || b.s - a.s || b.gd - a.gd); }
const diffs = (score) => { let sd = 0, gd = 0; for (const s of score.trim().split(/\s+/)) { const [a, b] = s.split('-').map((x) => parseInt(x, 10)); sd += a > b ? 1 : -1; gd += a - b; } return { sd, gd }; };
function currentF(t) { const g = t.groups[0].includes(t.me) ? 0 : 1; if (t.round < 3) { const G = t.groups[g], q = PAIR[t.round].find((p) => G[p[0]] === t.me || G[p[1]] === t.me); return { k: g, me: t.me, rival: G[q[0]] === t.me ? G[q[1]] : G[q[0]] }; } const list = t.round === 3 ? t.semis : [t.final]; const k = list.findIndex((m) => m.includes(t.me)); return k < 0 ? null : { k, me: t.me, rival: list[k][0] === t.me ? list[k][1] : list[k][0] }; }
function advanceF(t, won, score) {
  const cm = currentF(t), play = (a, b) => (a === t.me || b === t.me) && cm ? { w: won ? t.me : cm.rival, l: won ? cm.rival : t.me, score, user: true } : simulateMatch(a, b, 'cosmos', t.bestOf, t.format);
  if (t.round < 3) { for (const g of [0, 1]) for (const [i, j] of PAIR[t.round]) { const m = play(t.groups[g][i], t.groups[g][j]); t.games.push({ ...m, g, r: t.round, ...diffs(m.score) }); } t.round++; if (t.round < 3) return 'next'; const A = standings(t, 0), B = standings(t, 1); t.semis = [[A[0].id, B[1].id], [B[0].id, A[1].id]]; if (t.semis.flat().includes(t.me)) return 'next'; won = false; }
  if (t.round === 3) { t.semiR = t.semis.map(([a, b]) => play(a, b)); t.final = t.semiR.map((m) => m.w); t.round = 4; if (t.final.includes(t.me)) return 'next'; }
  t.finalR = play(...t.final); t.champion = t.finalR.w; t.done = true; return t.champion === t.me ? 'champion' : 'out';
}
export function currentMatch(t) {
  if (t.finals) return currentF(t);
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
  if (t.finals) return advanceF(t, userWon, scoreText);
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
