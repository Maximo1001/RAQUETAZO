// Las siete copas: cada una se juega de una forma. Aquí solo hay reglas; las pantallas están en ui2.js.
import { PLAYERS, playerById } from './data/players.js';
import { strength, createTournament, createFinals, currentMatch, advance, roundName } from './tournament.js';
import { FORMATS } from './scoring.js';
import { offer, PERK_IDS } from './data/perks.js';
const LV = ['easy', 'normal', 'hard', 'expert'], lvl = (d, k) => LV[Math.max(0, Math.min(3, LV.indexOf(d) + k))], mix = (a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
export const CUPS = {
  agua: { k: 'regata', n: 'Regata', h: 'Seis barcas, cinco largos y una final', p: ['Seis barcas en el lago. En cada largo te enfrentas a un rival distinto.', 'Ganar hace avanzar tu barca cinco cuerpos, o seis si ganas de tres puntos o más. Perder la mueve la mitad de lo que hayas anotado.', 'Las dos barcas que lleguen más lejos juegan la final. La primera sale con un punto de ventaja.'] },
  aire: { k: 'ascenso', n: 'Ascenso', h: 'Siete pisos y tres vidas', p: ['Una torre de siete pisos. En cada uno hay dos puertas con un rival detrás: tú eliges.', 'La puerta tranquila da a elegir entre dos bendiciones. La brava tiene un rival más duro y bendecido, pero ofrece cuatro.', 'Tienes tres vidas. En la azotea espera el Guardián del Viento.'] },
  fuego: { k: 'caldera', n: 'Rey de la Caldera', h: 'Seis rivales y una sola barra de vida', p: ['Seis rivales seguidos, cada vez más duros.', 'Llevas veinte ascuas. Cada punto que pierdes apaga una y no vuelven solas: ganar a un rival enciende dos.', 'Si te quedas sin ascuas, se acabó. Si pierdes un partido pero te quedan, lo repites.'] },
  tierra: { k: 'zigurat', n: 'Zigurat', h: 'Dieciséis en la base, uno en la cima', p: ['Eliminatoria clásica de dieciséis subiendo los cuatro escalones del zigurat.', 'Aquí se juega a sets, como toda la vida. Una derrota y estás fuera.', 'Entre ronda y ronda eliges una bendición.'] },
  cosmos: { k: 'eclipse', n: 'Las Lunas', h: 'Grupos, semifinal y final; cada noche, una luna', p: ['Los ocho mejores en dos grupos. Pasan dos de cada uno a semifinales.', 'Cada noche sale una luna distinta y cambia las reglas para todos.', 'Entre partido y partido eliges una bendición.'] },
  hielo: { k: 'cordada', n: 'Cordada', h: 'Tres contra tres, cuatro campos y una cumbre', p: ['Subes con un equipo de tres. En cada campo espera otra cordada de tres.', 'Antes de cada duelo eliges quién sale. Quien gana se queda con menos aliento; quien pierde cae y no vuelve hasta el campo siguiente.', 'Con poco aliento se corre menos, a los dos lados de la red. Si caen tus tres, se acaba la subida. Arriba aguardan los locales.'] },
  desierto: { k: 'arena', n: 'Reloj de Arena', h: 'Tres estadios, contrarreloj y con apuestas', p: ['Aquí no se juega a puntos: cada partido dura lo que tarda en vaciarse el reloj. Gana quien vaya por delante.', 'Llevas doce granos de sol. Antes de salir apuestas: la diferencia de puntos se multiplica por uno, dos o tres, para bien y para mal.', 'Dunas, Pirámides y Coloso, dos rivales en cada uno. Si te quedas sin granos se acabó. En la final, cada diez granos son un punto de ventaja.'] },
};
/** Estadios de la copa del desierto, en orden */
export const RUTA = ['desierto', 'desierto', 'piramides', 'piramides', 'coloso', 'coloso'];
const TEAM = { agua: 'Los del Muelle', aire: 'La Cometa Rota', fuego: 'Los Tiznados', tierra: 'La Cuadrilla', cosmos: 'La Última Comparsa', hielo: 'Los de la Cumbre' };
/** Aliento máximo de los tuyos y de cada rival */
export const AIR = [4, 3];
const cold = (a) => (a > 2 ? [] : a > 1 ? ['frio1'] : ['frio2']);
/** Compañeros de cuerda por defecto: uno de casa y otro al azar */
export const mates = (me) => { const L = mix(PLAYERS.filter((p) => p.id !== me).map((p) => p.id)), h = L.find((id) => playerById(id).el === 'hielo'); return [h, L.find((id) => id !== h)]; };
export const LEN = [['duel', '5 puntos'], ['siete', '7 puntos'], ['once', '11 puntos']];
const field = (el, me, n) => PLAYERS.filter((p) => p.id !== me).map((p) => [p.id, strength(p, el) + Math.random() * 12 + (p.el === el ? 6 : 0)]).sort((a, b) => b[1] - a[1]).slice(0, n).map((q) => q[0]);
/** o: {difficulty, format, bestOf} */
export function newCup(slam, me, o) {
  const k = CUPS[slam].k, F = FORMATS[o.format], t = { v: 2, k, slam, me, difficulty: o.difficulty, format: o.format, bestOf: F.pts ? 1 : o.bestOf || 1, perks: [], offer: null, done: false, champion: null, i: 0, log: [], stats: { aces: 0, winners: 0, n: 0 } };
  if (k === 'regata') { t.b = [me, ...field(slam, me, 5)]; t.pos = [0, 0, 0, 0, 0, 0]; t.sch = Array.from({ length: 5 }, (_, r) => { const q = [1, 2, 3, 4, 5], R = q.map((_, j) => q[(j + r) % 5]); return [[0, R[0]], [R[1], R[4]], [R[2], R[3]]]; }); }
  else if (k === 'ascenso') { const f = mix(field(slam, me, 15)).sort((a, b) => strength(playerById(a), slam) - strength(playerById(b), slam)); t.fl = Array.from({ length: 6 }, (_, i) => mix(f.slice(i * 2, i * 2 + 2))); const top = PLAYERS.filter((p) => p.el === 'aire' && p.id !== me).sort((a, b) => b.ovr - a.ovr)[0].id; t.fl.forEach((q) => q.forEach((id, j) => { if (id === top) q[j] = f[12] === top ? f[13] : f[12]; })); t.fl.push([top]); t.lives = 3; t.rp = t.fl.map(() => mix(PERK_IDS.filter((x) => x !== 'escudo'))[0]); }
  else if (k === 'caldera') { t.r = field(slam, me, 6).sort((a, b) => strength(playerById(a), slam) - strength(playerById(b), slam)); t.hp = t.max = 20; }
  else if (k === 'arena') { t.g = 12; const top = mix(PLAYERS.filter((p) => p.el === 'desierto' && p.id !== me).map((p) => p.id))[0]; t.r = field(slam, me, 12).filter((id) => id !== top).slice(0, 5).sort((a, b) => strength(playerById(a), slam) - strength(playerById(b), slam)); t.r.push(top); }
  else if (k === 'cordada') {
    t.team = [me, ...(o.team || mates(me))]; t.air = [AIR[0], AIR[0], AIR[0]]; t.rk = 0; t.ra = [AIR[1], AIR[1], AIR[1]]; const av = (q) => q.reduce((a, id) => a + strength(playerById(id), slam), 0), of = (el) => mix(PLAYERS.filter((p) => p.el === el && !t.team.includes(p.id)).map((p) => p.id)), so = (q) => q.sort((a, b) => strength(playerById(a), slam) - strength(playerById(b), slam)), last = of('hielo').slice(0, 3);
    t.rv = mix(['agua', 'aire', 'fuego', 'tierra', 'cosmos']).slice(0, 3).map((el) => ({ el, n: TEAM[el], ids: so(of(el).slice(0, 3)) })).sort((a, b) => av(a.ids) - av(b.ids)); const used = t.rv.flatMap((q) => q.ids); for (const id of field(slam, me, 33)) if (last.length < 3 && !last.includes(id) && !t.team.includes(id) && !used.includes(id)) last.push(id); t.rv.push({ el: 'hielo', n: TEAM.hielo, ids: so(last) });
  }
  else if (k === 'zigurat') t.b = createTournament(slam, me, { ...o, bestOf: t.bestOf });
  else { t.b = createFinals(me, { ...o, bestOf: t.bestOf }); t.moon = ['normal', ...mix(['luna', 'turbo', 'super', 'roto'])]; }
  return t;
}
/** Próximo partido: {rival, lv, label, mod, rperks, head}. En el Ascenso, puerta = 0 tranquila, 1 brava */
export function nextMatch(t, door = 0) {
  if (t.done) return null; const d = t.difficulty;
  switch (t.k) {
    case 'regata': return t.i < 5 ? { rival: t.b[t.sch[t.i][0][1]], lv: lvl(d, t.i < 2 ? -1 : 0), label: `Largo ${t.i + 1} de 5` } : { rival: t.b[t.fin.find((x) => x)], lv: d, label: 'Final', perks: t.fin[0] === 0 ? ['salida'] : [], rperks: t.fin[0] === 0 ? [] : ['salida'] };
    case 'ascenso': { const q = t.fl[t.i], b = t.i > 5; return { rival: q[b ? 0 : door], lv: lvl(d, b ? 0 : (t.i < 3 ? -1 : 0) + door), label: b ? 'Azotea' : `Piso ${t.i + 1} de 7`, rperks: b || door ? [t.rp[t.i]] : [], door, boss: b }; }
    case 'caldera': return { rival: t.r[t.i], lv: lvl(d, t.i < 2 ? -1 : t.i > 4 && d !== 'easy' ? 1 : 0), label: `Rival ${t.i + 1} de 6` };
    case 'arena': { const f = t.i > 4, h = f ? Math.min(4, Math.floor(t.g / 10)) : 0; return { rival: t.r[t.i], lv: lvl(d, t.i < 2 ? -1 : 0), label: f ? 'Final' : `Reloj ${t.i + 1} de 6`, venue: RUTA[t.i], bet: f ? 0 : door + 1, perks: Array(h).fill('salida'), head: h, final: f }; }
    case 'cordada': { const w = t.air[door] > 0 ? door : t.air.findIndex((a) => a > 0); return { me: t.team[w], who: w, rival: t.rv[t.i].ids[t.rk], lv: lvl(d, t.i < 2 ? -1 : 0), label: t.i > 2 ? 'La cumbre' : `Campo ${t.i + 1} de 4`, perks: cold(t.air[w]), rperks: cold(t.ra[t.rk]), tired: 1 }; }
    case 'zigurat': return { rival: currentMatch(t.b).rival, lv: d, label: roundName(t.b) };
    default: { const c = currentMatch(t.b); return { rival: c.rival, lv: d, label: roundName(t.b), mod: t.moon[t.b.round] }; }
  }
}
const chance = (a, b, el) => 1 / (1 + Math.exp((strength(playerById(b), el) - strength(playerById(a), el)) * .16));
/** r: {won, pts:[yo, rival], text, stats}. Devuelve {res: 'next'|'champion'|'out', note, offer} */
export function playCup(t, m, r) {
  t.stats.n++; t.stats.aces += r.stats[0].aces; t.stats.winners += r.stats[0].winners; let res = 'next', note = '', n = 3; const need = FORMATS[t.format].pts || 5; t.log.push({ rival: m.rival, won: r.won, text: r.text });
  if (t.k === 'regata') {
    const mv = (i, w, a, b) => { const g = w ? (a - b >= 3 ? 6 : 5) : Math.round(a / need * 2.5); t.pos[i] += g; return g; };
    if (t.i < 5) { const [, o] = t.sch[t.i][0], g = mv(0, r.won, r.pts[0], r.pts[1]); mv(o, !r.won, r.pts[1], r.pts[0]); for (const [a, b] of t.sch[t.i].slice(1)) { const w = Math.random() < chance(t.b[a], t.b[b], t.slam), l = Math.floor(Math.random() * need), W = w ? a : b, L = w ? b : a; mv(W, 1, need, l); mv(L, 0, l, need); } t.last = g; t.i++; note = `Tu barca avanza ${g} ${g === 1 ? 'cuerpo' : 'cuerpos'}.`;
      if (t.i > 4) { const o2 = [0, 1, 2, 3, 4, 5].sort((a, b) => t.pos[b] - t.pos[a] || a - b); t.fin = o2.slice(0, 2); if (!t.fin.includes(0)) { t.done = true; t.champion = Math.random() < chance(t.b[t.fin[0]], t.b[t.fin[1]], t.slam) ? t.b[t.fin[0]] : t.b[t.fin[1]]; res = 'out'; note += ` Acabas ${o2.indexOf(0) + 1}.º y la final la juegan otros.`; } else note += t.fin[0] === 0 ? ' Llegas en cabeza: final y un punto de ventaja.' : ' Llegas segundo: hay final.'; } }
    else { t.done = true; t.champion = r.won ? t.me : m.rival; res = r.won ? 'champion' : 'out'; note = r.won ? '' : `${playerById(m.rival).name} cruza la meta primero.`; }
  } else if (t.k === 'ascenso') {
    if (r.won) { t.i++; if (t.i > 6) { t.done = true; t.champion = t.me; res = 'champion'; } else { n = m.door ? 4 : 2; note = m.door ? 'Puerta brava superada: cuatro bendiciones donde elegir.' : 'Subes un piso.'; } } else { t.lives--; if (t.lives < 1) { t.done = true; t.champion = m.rival; res = 'out'; note = `Te quedas en el piso ${t.i + 1}.`; } else { n = 0; note = t.lives === 1 ? 'Te queda una vida. La puerta sigue ahí.' : `Te quedan ${t.lives} vidas. La puerta sigue ahí.`; } }
  } else if (t.k === 'caldera') {
    t.hp = Math.max(r.won ? 1 : 0, t.hp - r.pts[1]); if (t.hp < 1) { t.done = true; t.champion = m.rival; res = 'out'; note = `Sin ascuas ante el rival ${t.i + 1}.`; } else if (r.won) { t.i++; if (t.i > 5) { t.done = true; t.champion = t.me; res = 'champion'; } else { t.hp = Math.min(t.max, t.hp + 2); note = `${r.pts[1] === 1 ? 'Se apaga 1' : r.pts[1] ? `Se apagan ${r.pts[1]}` : 'No se apaga ninguna'} y enciendes 2. Te quedan ${t.hp} ascuas.`; } } else { n = 0; note = `Te quedan ${t.hp} ascuas. Toca repetir contra ${playerById(m.rival).name}.`; }
  } else if (t.k === 'arena') {
    const df = r.pts[0] - r.pts[1], un = (q) => `${q} ${q === 1 ? 'grano' : 'granos'}`; if (m.final) { t.done = true; t.champion = r.won ? t.me : m.rival; res = r.won ? 'champion' : 'out'; note = r.won ? '' : `${playerById(m.rival).name} se queda el reloj.`; } else { const g = df * m.bet; t.last = g; t.g += g; t.i++; n = t.i === 2 || t.i === 4 ? 3 : 0; if (t.g < 1) { t.g = 0; t.done = true; t.champion = t.r[5]; res = 'out'; note = 'Se te ha escapado el último grano.'; } else note = `${g > 0 ? `Ganas ${un(g)}` : `Pierdes ${un(-g)}`}${m.bet > 1 ? ` con la apuesta por ${m.bet === 2 ? 'dos' : 'tres'}` : ''}. Te ${t.g === 1 ? 'queda 1' : `quedan ${t.g}`}.`; }
  } else if (t.k === 'cordada') {
    const w = m.who, me = playerById(t.team[w]).name; n = 0; if (r.won) { t.air[w] = Math.max(1, t.air[w] - (r.pts[1] >= need - 1 ? 2 : 1)); t.rk++; if (t.rk > 2) { t.i++; if (t.i > 3) { t.done = true; t.champion = t.me; res = 'champion'; } else { t.rk = 0; t.ra = [AIR[1], AIR[1], AIR[1]]; t.air = t.air.map((a) => (a ? Math.min(AIR[0], a + 2) : 2)); n = 3; note = 'Campo conquistado. Tu equipo recupera el aliento y los caídos vuelven a la cuerda.'; } } else note = `${me} sigue en pie, con menos aliento.`; }
    else { t.air[w] = 0; t.ra[t.rk] = Math.max(1, t.ra[t.rk] - (r.pts[0] >= need - 1 ? 2 : 1)); const q = t.air.filter((a) => a > 0).length; if (!q) { t.done = true; t.champion = t.rv[3].ids[2]; res = 'out'; note = `Os quedáis en ${t.i > 2 ? 'la puerta de la cumbre' : `el campo ${t.i + 1}`}.`; } else note = `${me} cae. ${q === 1 ? 'Queda una persona' : 'Quedan dos personas'} en la cuerda.`; }
  } else { res = advance(t.b, r.won, r.text); t.i = t.b.round; if (res !== 'next') { t.done = true; t.champion = t.b.champion; note = res === 'out' ? `Campeón: ${playerById(t.champion).name}.` : ''; } else note = r.won ? 'Sigues adelante.' : 'Derrota, pero el grupo sigue vivo.'; if (!r.won) n = 2; }
  t.offer = res === 'next' && n ? offer(t.perks, n) : null; if (t.offer && !t.offer.length) t.offer = null; return { res, note };
}
export function takePerk(t, k) { t.perks.push(k); t.offer = null; }
