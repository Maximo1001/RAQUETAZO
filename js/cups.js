// Las siete copas. Todas son un cuadro de dieciséis por llaves: ganas y pasas, pierdes y a casa. Cada una tiene una sola cosa que la hace distinta.
import { PLAYERS, playerById } from './data/players.js';
import { createTournament, currentMatch, advance, ROUNDS } from './tournament.js';
import { FORMATS } from './scoring.js';
const LV = ['easy', 'normal', 'hard', 'expert'];
const N = 'normal';
/** n: nombre del formato, h: resumen, p: explicación. mod: regla de cada ronda; sede: pista de cada ronda; pares: se juega en parejas; reloj: a tiempo; sets: a sets */
export const CUPS = {
  agua: { k: 'agua', n: 'Copa clásica', h: 'Tenis sin trucos de principio a fin', p: ['Dieciséis jugadores y cuatro rondas. Si pierdes, estás fuera.', 'Es la mejor para empezar: reglas normales en todos los partidos.'] },
  aire: { k: 'aire', n: 'Copa de altura', h: 'En semifinales y final, la bola flota', p: ['Dieciséis jugadores y cuatro rondas. Si pierdes, estás fuera.', 'Las dos últimas rondas se juegan más arriba: media gravedad y botes por las nubes.'], mod: [N, N, 'luna', 'luna'] },
  fuego: { k: 'fuego', n: 'Copa ardiente', h: 'Cada golpe acelera la bola', p: ['Dieciséis jugadores y cuatro rondas. Si pierdes, estás fuera.', 'Todos los partidos se juegan con bola ardiente: cuanto más dura el punto, más corre.'], mod: ['turbo', 'turbo', 'turbo', 'turbo'] },
  tierra: { k: 'tierra', n: 'Copa a sets', h: 'La larga: juegos y sets de verdad', p: ['Dieciséis jugadores y cuatro rondas. Si pierdes, estás fuera.', 'Aquí se cuenta a la antigua, con quince, treinta y cuarenta. Tú eliges la duración.'], sets: 1 },
  cosmos: { k: 'cosmos', n: 'Copa de las lunas', h: 'Cada ronda, una luna y una regla', p: ['Dieciséis jugadores y cuatro rondas. Si pierdes, estás fuera.', 'Cada noche sale una luna distinta y cambia las reglas para los dos. Las cuatro se ven desde el principio.'], lunas: 1 },
  hielo: { k: 'hielo', n: 'Copa por parejas', h: 'Dieciséis parejas, dos contra dos', p: ['Dieciséis parejas y cuatro rondas. Si perdéis, estáis fuera.', 'Todos los partidos son de dobles. Elige bien con quién te atas a la cuerda.'], pares: 1 },
  desierto: { k: 'desierto', n: 'Copa del reloj', h: 'Contrarreloj y cambiando de estadio', p: ['Dieciséis jugadores y cuatro rondas. Si pierdes, estás fuera.', 'No se juega a puntos: gana quien vaya por delante cuando se vacíe el reloj.', 'Octavos en las Dunas, cuartos en las Pirámides, y semifinal y final bajo el Coloso.'], sede: ['desierto', 'piramides', 'coloso', 'coloso'], reloj: 1 },
};
const mix = (a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
/** Pareja por defecto: alguien de tu misma nación */
export const mate = (me) => { const L = PLAYERS.filter((p) => p.id !== me); return (mix(L.filter((p) => p.el === playerById(me).el))[0] || L[0]).id; };
export const LEN = [['duel', '5 puntos'], ['siete', '7 puntos'], ['once', '11 puntos']];
/** o: {difficulty, format, bestOf, pareja} */
export function newCup(slam, me, o) {
  const Q = CUPS[slam], bestOf = FORMATS[o.format].pts ? 1 : o.bestOf || 1, t = { v: 3, slam, me, difficulty: o.difficulty, format: o.format, bestOf, done: false, champion: null, i: 0, stats: { aces: 0, winners: 0, n: 0 } };
  t.b = createTournament(slam, me, { ...o, bestOf, fuera: Q.pares ? [o.pareja] : [] });
  if (Q.pares) { const main = t.b.rounds[0], L = mix(PLAYERS.map((p) => p.id).filter((id) => !main.includes(id) && id !== o.pareja)); t.par = Object.fromEntries(main.map((id) => { if (id === me) return [id, o.pareja]; const el = playerById(id).el, k = Math.max(0, L.findIndex((x) => playerById(x).el === el)); return [id, L.splice(k, 1)[0]]; })); }
  t.mod = Q.lunas ? mix(['luna', 'turbo', 'super', 'roto']) : Q.mod || [N, N, N, N];
  return t;
}
/** Próximo partido, con todo lo que cambia en esa ronda */
export function nextMatch(t) {
  if (t.done) return null; const c = currentMatch(t.b), r = t.b.round, Q = CUPS[t.slam], d = LV.indexOf(t.difficulty);
  return { rival: c.rival, lv: LV[Math.max(0, d - (r === 0 ? 1 : 0))], label: ROUNDS[r], round: r, mod: t.mod[r], venue: Q.sede ? Q.sede[r] : t.slam, pareja: t.par && t.par[t.me], rival2: t.par && t.par[c.rival] };
}
/** r: {won, text, stats}. Devuelve {res: 'next'|'champion'|'out', note} */
export function playCup(t, m, r) {
  t.stats.n++; t.stats.aces += r.stats[0].aces; t.stats.winners += r.stats[0].winners; const res = advance(t.b, r.won, r.text); t.i = t.b.round; if (res !== 'next') { t.done = true; t.champion = t.b.champion; }
  const nx = res === 'next' && playerById(currentMatch(t.b).rival); return { res, note: nx ? `Pasas a ${ROUNDS[t.b.round].toLowerCase()}. Te espera ${nx.name}.` : res === 'out' ? `La copa acaba siendo para ${playerById(t.champion).name}.` : '' };
}
