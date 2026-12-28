// Catálogo de golpes y ejecución: convierte intención + timing + estadísticas en velocidad y efecto de la bola.
import { solveShot, applyShot, COURT } from './physics.js';
import { clamp, gaussT } from './util.js';
import { SUPERS } from './data/supers.js';
import { ULTI } from './data/ultis.js';

export const SHOTS = {
  top: { name: 'Liftado', err: .95, clear: .5, depth: [7.2, 10.7] },
  flat: { name: 'Plano', err: 1.28, clear: .17, depth: [7.4, 10.7] },
  slice: { name: 'Cortado', err: .85, clear: .18, depth: [6.4, 10.5] },
  drop: { name: 'Dejada', err: .95, clear: .16, depth: [1.9, 3.6] },
  lob: { name: 'Globo', err: 1, clear: 2, depth: [8.6, 10.6] },
  volley: { name: 'Volea', err: .9, clear: .14, depth: [3.6, 10] },
  smash: { name: 'Remate', err: .95, clear: .14, depth: [5.5, 9.8] },
  def: { name: 'Defensivo', err: 1, clear: .9, depth: [7.5, 10.3] },
};
export const SERVES = {
  flat: { name: 'Saque plano', speed: 1, err: 1.12 },
  slice: { name: 'Saque cortado', speed: .87, err: .92 },
  kick: { name: 'Saque liftado', speed: .77, err: .68 },
};
/** Técnicas de cada nación: se gastan con la barra de chi y se suman a cualquier golpe */
export const TECHS = {
  loto: { name: 'Palma de hierro', col: '#ffb05a', desc: 'La bola sale lenta, se endereza a mitad de camino y al botar clava un golpe seco hacia delante' },
  runa: { name: 'Enredadera', col: '#b4e84a', desc: 'La bola echa raíces al botar y se queda corta: hay que correr hacia la red a por ella' },
  glam: { name: 'Purpurina', col: '#ff9ad0', desc: 'La bola sale despacio, posando para la foto, y a mitad de camino pega un tirón' },
  desierto: { name: 'Espejismo', col: '#ffe49c', desc: 'La bola se desvanece en el aire y reaparece al botar, corta y pesada' },
  hielo: { name: 'Ventisca', col: '#aeeaff', desc: 'La bola apenas bota, sale patinando y te deja los pies fríos' },
  agua: { name: 'Marejada', col: '#4fe6f0', desc: 'La bola serpentea en el aire y sale rasa del bote' }, aire: { name: 'Corriente', col: '#e8f7ff', desc: 'La bola flota y cae en picado' }, fuego: { name: 'Llamarada', col: '#ff7a1f', desc: 'La bola explota en el bote y acelera' },
  tierra: { name: 'Temblor', col: '#7fd06a', desc: 'Bote gigante que hace temblar al rival' }, cosmos: { name: 'Eclipse', col: '#b48aff', desc: 'La bola se congela en el aire y vuelve de golpe' },
};
export const TECH_COST = .3;
/** Duelo de efectos: cada golpe vence a uno y cae ante otro */
export const BEATS = { top: 'slice', slice: 'flat', flat: 'top' };
export const COUNTER = { slice: 'top', flat: 'slice', top: 'flat' };
export const SPIN_COL = { top: '#ff8a2a', flat: '#f4ecd8', slice: '#4fb4ff' };
export const LEAD = .15; // s entre el inicio del golpeo y el contacto
export const TIMING = { good: '', perfect: '', early: '', late: '' };
export const windows = (p) => (p.arcade ? { perfect: .058 + p.st.ctl * .0003, good: .5 } : { perfect: .042 + p.st.ctl * .0002, good: .13 });
export function judge(dev, p) {
  if (p.arcade) return 'good';
  const w = windows(p), a = Math.abs(dev);
  return a <= w.perfect ? 'perfect' : a <= w.good ? 'good' : dev < 0 ? 'early' : 'late';
}
const TM = { perfect: .5, good: 1, early: 1.55, late: 1.7 };

function accuracy(p, kind, type) {
  const s = p.st;
  if (type === 'smash') return (s.net + s.srv) / 2;
  if (type === 'volley') return (s.vol * .7 + s.net * .3);
  const wing = kind === 'fh' ? s.fhA : s.bhA;
  if (type === 'slice') return s.slc * .6 + s.ctl * .4;
  if (type === 'drop') return (s.ctl + s.slc + s.vol) / 3;
  if (type === 'lob') return s.ctl * .6 + s.def * .4;
  if (type === 'def') return s.def * .6 + s.ctl * .4;
  return wing * .75 + s.ctl * .25;
}

/** Decide el golpe real según la situación del contacto (volea, remate o recurso defensivo) */
export function resolveType(type, ctx) {
  if (ctx.air && ctx.y > 1.95 && type !== 'drop' && type !== 'lob') return 'smash';
  if (!ctx.air && ctx.y > 2.15 && type !== 'drop' && type !== 'lob' && type !== 'slice') return 'smash';
  if (type === 'drop' || type === 'lob') return type;
  if (ctx.air) return 'volley';
  if (type === 'volley') return 'def';
  if (ctx.stretch > .72 && type !== 'slice') return 'def';
  return type;
}

/**
 * req: {type, kind, power 0-1, tu -1..1, td 0..1 (profundidad), dev, stretch 0-1, air, run 0-1, errMul}
 * Modifica ball y devuelve el resumen del golpe.
 */
export function strike(p, ball, req) {
  if (req.sup) { ball.tech = null; return strikeSuper(p, ball, req); }
  const s = p.st, type = req.type, S = SHOTS[type], tq = judge(req.dev, p), fh = req.kind === 'fh'; ball.sup = null; ball.tech = req.tech || null; ball.tm = req.tech && ULTI[p.data.id] ? ULTI[p.data.id].t.m : null; ball.tt = 0; ball.ts = Math.random() < .5 ? 1 : -1;
  const P = fh ? s.fhP : s.bhP, hs = Math.sign((ball.x - p.x) * p.side) || 1;
  let speed = 20, top = 0, side = 0, angle;
  const pw = req.power;
  const oneHandSlice = !fh && p.data.bh === 1 ? 1.12 : 1;
  switch (type) {
    case 'top': speed = 19.5 + P * .1 + pw * 7.5; top = 130 + s.spin * 2.1 * (fh ? 1 : .8) + pw * 25; break;
    case 'flat': speed = 22.5 + P * .11 + pw * 7.5; top = 55 + s.spin * .45; break;
    case 'slice': speed = 15.5 + P * .03 + s.slc * .025 + pw * 3; top = -(70 + s.slc * 1.5 * oneHandSlice); side = -hs * 30; break;
    case 'drop': angle = clamp(.4 + (p.v - 6) * .012, .3, .62); top = -(90 + s.slc * 1.5); break;
    case 'lob': angle = req.stretch > .4 ? 1 : .88; top = req.stretch > .4 ? -40 : 90 + s.spin * .9; break;
    case 'volley': speed = 12.5 + s.vol * .07 + pw * 8; top = -(30 + s.slc * .5); break;
    case 'smash': speed = 28 + s.srv * .1 + pw * 7; top = 40; break;
    case 'def': speed = 15.5 + s.def * .055 + pw * 2; top = fh ? 60 : -70; break;
  }
  // Timing: temprano cruza la bola, tarde la abre y resta potencia
  const dn = clamp(req.dev / .2, -1, 1);
  if (tq === 'perfect') speed *= 1.1; else if (tq === 'late') speed *= .84; else if (tq === 'early') speed *= .9;
  if (req.fin) { speed = (40 + s.srv * .05) * (p.arcade ? 1 : .86); top = 70; angle = undefined; }
  const heat = req.heat || 0; if (type !== 'lob' && type !== 'drop') speed *= 1 + .34 * heat; // el peloteo largo calienta la bola
  speed *= (1 - .16 * req.stretch * req.stretch) * (req.k || 1) * (1 + .13 * (req.chg || 0)); if (req.tech) speed *= req.tech === 'fuego' ? 1.1 : req.tech === 'tierra' ? .97 : 1.04;
  // Tiro con rosca: cargado del todo y abierto, la bola sale por fuera y vuelve a entrar
  const rosca = p.arcade && (req.chg || 0) >= .99 && !req.fin && !req.weak && Math.abs(req.tu) > .55 && (type === 'top' || type === 'flat' || type === 'slice'); if (rosca) side = Math.sign(req.tu) * 430;
  const wide = type === 'drop' ? 3.4 : type === 'def' ? 2.6 : type === 'lob' ? 3 : 3.72, an = COURT.W / COURT.SW;
  let tu = clamp(req.tu, -1, 1) * wide * an;
  if (tq !== 'perfect' && !p.arcade) tu += dn * hs * .9;
  let depth = S.depth[0] + (S.depth[1] - S.depth[0]) * clamp(req.td, 0, 1);
  if (type === 'volley' && p.v > 7) depth = Math.max(depth, 7);
  if (type === 'lob' && req.oppV !== undefined) depth = Math.max(depth, Math.min(10.6, req.oppV + 5));
  // Bola entregada: el que ha perdido el dominio solo puede levantarla, corta y centrada
  if (req.weak) { angle = .80; top = 50; side = 0; tu *= .5; depth = 6.2; }
  const to = { x: tu * p.side, z: -depth * p.side };
  let sol = solveShot(ball, to, { speed, angle, top, side, minClear: S.clear * (p.v < 8 ? .6 : 1) });
  // Con cualquier gravedad y desde cualquier sitio, el tiro que has pedido tiene que poder pasar la red
  for (let a = angle ?? .12, n = 0; sol.clear < (type === 'drop' ? .20 : .09) && n < 12; n++) sol = solveShot(ball, to, { angle: a += .06, top, side, minClear: S.clear });
  // Dispersión física: se aplica a la salida, así la bola puede irse larga, ancha o a la red
  const A = accuracy(p, req.kind, type);
  let sg = (.5 + (100 - A) * .021) * S.err * TM[tq] * (1 + 1.25 * req.stretch * req.stretch) * (1 + .3 * req.run) * (1 + .4 * (1 - p.energy));
  sg *= (1 + .7 * Math.max(0, pw - .5)) * (req.errMul || 1) * (1 + clamp((req.pace - 13) / 26, 0, .5)) * (1 + .95 * heat);
  const D = Math.PI / 180;
  if (p.arcade && type === 'drop') sg *= .5; sol.az += gaussT() * sg * D; sol.el += (gaussT() * sg * .7 + (tq === 'early' ? .35 : tq === 'late' ? -.25 : 0)) * D; sol.speed *= 1 + gaussT() * sg * .013;
  applyShot(ball, sol, top, side);
  return { rosca, type, kind: req.kind, timing: tq, speed: sol.speed, top, target: to, sigma: sg, clear: sol.clear, flight: sol.t };
}

/** Súper golpe: siempre limpio, con física propia según el tipo */
function strikeSuper(p, ball, req) {
  const k = req.sup, s = p.st, P = req.kind === 'fh' ? s.fhP : s.bhP, Q = SUPERS[k], top = Q.top; let side = 0, angle, tu = clamp(req.tu, -1, 1) * (k === 'petardo' || k === 'zigzag' || k === 'muelle' || k === 'topo' || k === 'espiral' ? 2.5 : 3.55) * COURT.W / COURT.SW;
  const speed = Q.v ? Q.v + P * Q.vp : undefined; if (Q.ang) angle = k === 'seda' ? clamp(Q.ang + (p.v - 6) * .012, .34, .64) : Q.ang;
  if (Q.side) { const d = Math.sign(tu || .5); side = d * Q.side; tu = d * Math.max(Q.min, Math.abs(tu)); }
  const type = k === 'seda' ? 'drop' : k === 'meteoro' ? 'lob' : k === 'bumeran' || k === 'topo' ? 'slice' : k === 'guillotina' ? 'flat' : k === 'rayo' || k === 'onda' ? 'flat' : 'top';
  ball.sup = k; ball.tt = 0; ball.tm = null; ball.ts = k === 'petardo' || k === 'muelle' || k === 'quiebro' ? (tu * p.side > .2 ? 1 : tu * p.side < -.2 ? -1 : Math.random() < .5 ? 1 : -1) : Math.random() < .5 ? 1 : -1;
  const to = { x: tu * p.side, z: -Q.d * p.side }; let sol = solveShot(ball, to, { speed, angle, top, side, minClear: .14 }); for (let a = angle ?? .22, n = 0; sol.clear < .06 && n < 6; n++) sol = solveShot(ball, to, { angle: a += .13, top: k === 'seda' ? -330 : top, side, minClear: .14 }); applyShot(ball, sol, top, side);
  return { type, kind: req.kind, timing: 'perfect', speed: sol.speed, top, target: to, sigma: 0, clear: sol.clear, flight: sol.t + (k === 'reloj' ? .6 : 0), sup: k };
}
/** Saque. req: {serve, power, tu -1..1 dentro del cuadro, td, dev, deuce, errMul, second} */
export function strikeServe(p, ball, req) {
  ball.tech = null; const s = p.st, V = SERVES[req.serve], tq = judge(req.dev, p);
  let speed = (40.5 + s.srv * .215) * V.speed * (.76 + .24 * req.power);
  if (tq === 'perfect') speed *= 1.03; else if (tq !== 'good') speed *= .88;
  speed *= req.k ? 1 - (1 - req.k) * 1.1 : 1; const top = req.serve === 'kick' ? 200 + s.spin * 1.7 : req.serve === 'slice' ? 70 : 45;
  const side = req.serve === 'slice' ? p.hand * (160 + s.slc * 1.5) : req.serve === 'kick' ? -p.hand * 60 : 0;
  const lo = -3.8, hi = -.32, k = clamp((req.tu + 1) / 2, 0, 1);
  const u = req.deuce ? lo + (hi - lo) * k : -hi + (hi - lo) * k;
  const depth = 5.05 + .85 * clamp(req.td, 0, 1);
  const sol = solveShot(ball, { x: u * p.side, z: -depth * p.side }, { speed, top, side, minClear: req.serve === 'kick' ? .28 : .1 });
  const sg = (1.16 + (100 - s.srv) * .02) * V.err * TM[tq] * (.72 + .55 * req.power * req.power) * (req.errMul || 1) * (1 + .3 * (1 - p.energy));
  const D = Math.PI / 180;
  sol.az += gaussT() * sg * .9 * D; sol.el += gaussT() * sg * .62 * D;
  applyShot(ball, sol, top, side);
  return { type: 'serve', serve: req.serve, kind: 'serve', timing: tq, speed: sol.speed, top, target: { x: u * p.side, z: -depth * p.side }, sigma: sg };
}
export { COURT };
