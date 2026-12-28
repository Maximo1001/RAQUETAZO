// Música de la historia: temas cortos tocados nota a nota con el sintetizador del juego. Cada personaje y cada lugar tiene el suyo.
const N = { c: 0, d: 2, e: 4, f: 5, g: 7, a: 9, b: 11 };
/** «d5:2 - f+5» → notas. + sostenido, _ bemol, :n duración en pasos, - silencio */
const lee = (t) => { let p = 0; const o = []; for (const q of t.trim().split(/\s+/)) { const [n, d] = q.split(':'), l = +(d || 1); if (n[0] !== '-') { const m = n.match(/^([a-g])([+_]?)(\d)$/); o.push([p, N[m[1]] + (m[2] === '+' ? 1 : m[2] === '_' ? -1 : 0) + (+m[3] - 4) * 12 - 9, l]); } p += l; } o.l = p; return o; };
const T = (bpm, paso, v) => ({ s: 60 / bpm / paso, v: v.map(([i, g, t, l = 0]) => ({ i, g, l, n: lee(t) })) });
const TEMAS = {
  // ---- Fuera de la historia. El cuarto dato es el nivel de peloteo desde el que entra cada voz: la pista empieza sola y se va llenando
  menu: T(118, 2, [['laud', .040, 'd4:2 a4 b4 d5:3 b4 a4:2 f+4:2 e4 f+4 a4:2 g4:2 b4 d5 e5:3 d5 b4:4 a4:4 d4:2 a4 b4 d5:3 f+5 e5:2 d5:2 b4 a4 b4:2 g4:2 a4:2 b4:2 a4:2 d4:8'], ['arpa', .026, 'd3 a3 d4 f+4 d4 a3 d4 a3 d3 a3 d4 f+4 d4 a3 d4 a3 g3 b3 d4 g4 d4 b3 d4 b3 a3 c+4 e4 a4 e4 c+4 e4 c+4 d3 a3 d4 f+4 d4 a3 d4 a3 b2 f+3 b3 d4 b3 f+3 b3 f+3 g3 b3 d4 g4 a3 c+4 e4 a4 d3 a3 d4 f+4 a4 f+4 d4 a3'], ['bajo', .080, 'd3:3 d3 a2:2 d3:2 d3:3 d3 a2:2 f+2:2 g2:3 g2 d3:2 g2:2 a2:3 a2 e3:2 a2:2 d3:3 d3 a2:2 d3:2 b2:3 b2 f+2:2 b2:2 g2:4 a2:4 d3:3 a2 d3:4'], ['pand', .024, 'c4 - c4 c4 - c4 c4 -'], ['campana', .010, '-:24 d6:8 -:24 a5:8']]),
  m_agua: T(126, 2, [['bajo', .080, 'g2 - g2 d3 - g2 - f3 c3 - c3 g3 - c3 d3 -'], ['pand', .022, 'c4 - c4 c4 c4 - c4 -', 1], ['arpa', .026, 'g4 b4 d5 b4 g4 b4 d5 f5 c5 e5 g5 e5 c5 e5 d5 a4', 1], ['flauta', .034, 'd5:3 b4 g4:2 a4:2 g4:3 e4 d4:4 g4:3 a4 b4:2 d5:2 e5:4 d5:4 f5:3 e5 d5:2 b4:2 c5:3 a4 g4:4 e4:2 g4:2 a4:2 b4:2 g4:8', 2], ['caja', .034, '-:2 c4 - -:2 c4 c4', 3]]),
  m_fuego: T(142, 2, [['bajo', .090, 'e3 e3 - e3 g3 e3 - d3 e3 e3 - e3 b_3 a3 g3 d3'], ['caja', .034, 'c4 - c4 c4 - c4 c4 -', 1], ['cuerda', .024, 'e4 - e4 - g4 - e4 - e4 - e4 - b_4 a4 g4 -', 1], ['metal', .032, 'e4:3 g4 a4:2 b_4:2 a4:3 g4 e4:4 e4:3 g4 a4:2 b4:2 d5:4 b4:4 e5:3 d5 b4:2 a4:2 b_4:3 a4 g4:4 e4:2 g4:2 d4:2 f+4:2 e4:8', 2], ['pand', .030, 'c4 c4 c4 c4', 3]]),
  m_viento: T(120, 2, [['arpa', .032, 'a3 e4 a4 c5 b4 a4 e4 c4 f3 c4 f4 a4 g4 f4 c4 a3 c4 g4 c5 e5 d5 c5 g4 e4 g3 d4 g4 b4 a4 g4 d4 b3'], ['bajo', .075, 'a2:4 a2:2 e3:2 f2:4 f2:2 c3:2 c3:4 c3:2 g2:2 g2:4 g2:2 b2:2', 1], ['campana', .016, 'e6:2 -:2 c6:2 -:2 a5:2 -:2 c6:2 -:2', 1], ['flauta', .038, 'e5:4 d5:2 c5:2 a4:6 c5:2 g5:4 e5:2 d5:2 d5:8 e5:4 g5:2 a5:2 f5:6 e5:2 e5:2 d5:2 c5:2 g4:2 a4:8', 2], ['pand', .026, 'c4 - c4 c4 - c4 - c4', 3]]),
  m_arena: T(112, 2, [['bajo', .085, 'd3:2 d3 - e_3:2 d3 - d3:2 d3 c3 d3:2 a2:2'], ['pand', .034, 'c4 - c4 c4 - c4 c4 - c4 c4 - c4 c4 - c4 -'], ['laud', .032, 'd4 - d4 e_4 f+4 - e_4 d4 a4 - g4 f+4 e_4 d4 e_4 -', 1], ['flauta', .038, 'd5:3 e_5 f+5:2 g5:2 a5:3 g5 f+5:2 e_5:2 f+5:3 e_5 d5:2 c5:2 d5:8 a5:3 b_5 a5:2 g5:2 f+5:2 g5 f+5 e_5:4 d5:3 e_5 f+5:2 e_5:2 d5:8', 2], ['caja', .034, 'c4 - - c4 - - c4 -', 3]]),
  m_neon: T(136, 2, [['bajo', .090, 'a2 a3 a2 a3 a2 a3 a2 a3 f2 f3 f2 f3 f2 f3 f2 f3 c3 c4 c3 c4 c3 c4 c3 c4 g2 g3 g2 g3 g2 g3 g2 g3'], ['clave', .022, 'a4 c5 e5 a5 e5 c5 a4 e5 f4 a4 c5 f5 c5 a4 f4 c5 c5 e5 g5 c6 g5 e5 c5 g5 g4 b4 d5 g5 d5 b4 g4 d5', 1], ['caja', .040, '-:2 c4 - -:2 c4 -', 1], ['metal', .030, 'a4:3 c5 e5:4 d5:3 c5 a4:4 g4:3 c5 e5:4 d5:4 b4:4 a4:3 c5 e5:2 a5:2 g5:3 f5 e5:4 e5:2 d5:2 c5:2 e5:2 d5:4 b4:4', 2], ['pand', .026, 'c4 c4 c4 c4', 3]]),
  m_bosque: T(116, 2, [['arpa', .032, 'e3 b3 e4 g4 e4 b3 d4 b3 d3 a3 d4 f+4 d4 a3 c+4 a3'], ['bajo', .080, 'e2:3 e2 b2:2 e2:2 d2:3 d2 a2:2 d2:2', 1], ['pand', .030, 'c4 - c4 - c4 c4 - c4', 1], ['laud', .036, 'e4:2 g4 a4 b4:3 a4 g4:2 e4:2 f+4:2 d4:2 e4:2 g4 a4 b4:2 d5:2 a4:4 f+4:4 e5:3 d5 b4:2 g4:2 a4:3 b4 a4:2 f+4:2 g4:2 e4:2 f+4:2 d4:2 e4:8', 2], ['caja', .032, 'c4 - c4 c4', 3]]),
  m_templo: T(128, 2, [['laud', .038, 'a3 - a4 - e4 - g4 e4 d4 - g4 - a4 g4 e4 d4 a3 - a4 - c5 - a4 g4 e4 g4 a4 e4 d4 c4 a3 -'], ['pand', .034, 'c4 - - c4 c4 - c4 -'], ['bajo', .085, 'a2:4 a2:2 g2:2 d3:4 d3:2 e3:2 a2:4 f2:2 g2:2 a2:4 e2:2 g2:2', 1], ['flauta', .042, 'a4:2 c5 d5 e5:4 g5:2 e5 d5 c5:2 d5:2 e5:3 d5 c5:2 a4:2 g4:2 a4:6 e5:2 g5 a5 g5:2 e5:2 d5:3 e5 d5:2 c5:2 a4:2 c5 d5 e5:2 d5 c5 a4:8', 2], ['caja', .040, 'c4 - c4 c4 - - c4 -', 3], ['campana', .014, 'a5:16 e5:16', 1]]),
  m_jefe: T(138, 2, [['bajo', .100, 'c3 c3 - c3 e_3 - c3 - c3 c3 - g_3 f3 e_3 c3 b_2'], ['caja', .040, 'c4 - c4 c4 - c4 c4 c4'], ['cuerda', .030, 'c4:4 e_4:4 g_4:4 f4:4 c4:4 a_3:4 b_3:4 b3:4', 1], ['metal', .040, 'c4:4 g4:3 g_4 f4:4 e_4:4 c4:4 a_4:3 g4 g_4:4 g4:4 c5:4 b_4:3 a_4 g4:4 e_4:4 f4:2 e_4:2 d4:2 b3:2 c4:8', 1], ['pand', .034, 'c4 c4 c4 c4', 3]]),

  // Andaluna: flauta de pastor sobre arpa, compás de tres
  penalta: T(92, 2, [['flauta', .050, 'd5:3 e5 f+5:2 a5:4 g5:2 f+5:3 e5 d5:2 e5:6 b4:3 d5 e5:2 g5:4 f+5:2 e5:3 d5 c+5:2 d5:6'], ['arpa', .040, 'd3 a3 d4 f+4 d4 a3 g3 d4 g4 b4 g4 d4 b3 f+4 b4 d5 b4 f+4 a3 e4 a4 c+5 a4 e4 g3 d4 g4 b4 g4 d4 e3 b3 e4 g4 e4 b3 a3 e4 a4 c+5 a4 e4 d3 a3 d4 f+4 d4 a3'], ['bajo', .075, 'd3:6 g3:6 b2:6 a2:6 g2:6 e3:6 a2:6 d3:6']]),
  // Altacorona: laúd y pandero, modo dórico
  corona: T(116, 2, [['laud', .046, 'd4 - a4 a4 g4 f4 e4 f4 g4:2 e4 c4 d4:4 d4 - a4 a4 c5 b4 a4 g4 a4:3 g4 f4:2 e4:2 f4 - f4 g4 a4:2 c5:2 g4 f4 e4 c4 e4:4 d4 e4 f4 d4 e4 c4 a3 c4 d4:3 d4 d4:4'], ['arpa', .024, 'd3:2 a3:2 d3:2 a3:2 c3:2 g3:2 d3:2 a3:2 d3:2 a3:2 c3:2 g3:2 a3:2 e4:2 a3:2 e4:2 f3:2 c4:2 f3:2 c4:2 c3:2 g3:2 c3:2 g3:2 d3:2 a3:2 c3:2 g3:2 d3:2 a3:2 d3:4'], ['pand', .030, 'c4:2 c4 c4 c4:2 c4:2'], ['bajo', .060, 'd3:8 c3:4 d3:4 d3:4 c3:4 a2:8 f2:8 c3:8 d3:4 c3:4 d3:8']]),
  // La Umbría: flauta y arpa en modo mixolidio, paso de camino, con campana de fondo
  umbria: T(104, 2, [['flauta', .044, 'g4:2 a4 b4 d5:3 e5 d5:2 b4 a4 g4:4 a4:2 b4 a4 f4:3 g4 a4:4 -:4 g4:2 a4 b4 d5:3 g5 f5:2 e5 d5 e5:4 d5:2 b4 a4 g4:3 a4 g4:4 -:4'], ['arpa', .034, 'g3 d4 g4 b4 g4 d4 g3 d4 c4 g4 c5 e5 g4 c4 g3 d4 f3 c4 f4 a4 f4 c4 f3 c4 d3 a3 d4 f4 d4 a3 d3 a3 g3 d4 g4 b4 g4 d4 g3 d4 c4 g4 c5 e5 g4 c4 c4 g4 f3 c4 f4 a4 f4 c4 d3 a3 g3 d4 g4 b4 g4 d4 g3 d4'], ['campana', .014, 'd6:8 -:8 a5:8 -:8'], ['pand', .018, 'c4:2 -:1 c4 c4:2 -:2'], ['bajo', .066, 'g2:4 d3:4 c3:4 g2:4 f2:4 c3:4 d3:8 g2:4 d3:4 c3:8 f2:4 d3:4 g2:8']]),
  // Véspero: vals de clave, elegante y torcido
  vespero: T(138, 1, [['clave', .036, 'g4:2 a_4 g4:2 f+4 g4 c5 e_5 d5:3 f4:2 g4 a_4:2 b4 c5:3 -:3 e_5:2 d5 c5:2 b4 c5 a_4 f4 e_4:3 d4 f4 a_4 g4 b4 d5 c5:3 -:3'], ['cuerda', .026, 'c3 e_4 g4 c3 e_4 g4 g2 d4 g4 g2 d4 f4 f2 c4 a_4 g2 b3 f4 c3 e_4 g4 c3 e_4 g4 a_2 c4 e_4 a_2 c4 e_4 f2 a_3 c4 c3 e_4 g4 f2 a_3 d4 g2 b3 f4 c3 e_4 g4 c3:3'], ['bajo', .070, 'c3:3 c3:3 g2:3 g2:3 f2:3 g2:3 c3:3 c3:3 a_2:3 a_2:3 f2:3 c3:3 f2:3 g2:3 c3:3 c3:3']]),
  // Misterio: gotas y una nota que no se resuelve
  misterio: T(76, 2, [['campana', .034, 'e5:3 b4:3 c5:2 -:4 g+4:4 e5:3 b4:3 f5:2 -:8'], ['cuerda', .030, 'a3:8 f3:8 a3:8 e3:8'], ['bajo', .070, 'a2:4 -:4 f2:4 -:4 a2:4 -:4 e2:4 -:4']]),
  // Peligro
  tension: T(132, 2, [['bajo', .090, 'd3 d3 - d3 d3 - e_3 d3 d3 d3 - d3 f3 - e_3 c3'], ['pand', .030, 'c4 -:2 c4 -:2 c4 c4'], ['cuerda', .024, 'd4:8 e_4:8 d4:8 c+4:8'], ['clave', .020, 'a5 - a_5 - a5 - f5 - a5 - a_5 - b_5 - a5 -']]),
  // Maximo decide: la melodía del pueblo, en marcha
  epica: T(124, 2, [['metal', .038, 'd4:3 e4 f+4:2 a4:4 g4:2 f+4:2 e4:2 e4:3 f+4 g4:2 b4:4 a4:2 g4:2 f+4:2 b4:3 a4 g4:2 f+4:2 e4:2 d4:2 c+4:2 e4:2 d4:6 a3:2 d4:8'], ['cuerda', .026, 'd4 d4 f+4 d4 a4 d4 f+4 d4 g3 g3 b3 g3 d4 g3 b3 g3 e4 e4 g4 e4 b4 e4 g4 e4 a3 a3 c+4 a3 e4 a3 c+4 a3'], ['bajo', .085, 'd3:2 d3 d3 a2:2 d3:2 g2:2 g2 g2 d3:2 g2:2 e3:2 e3 e3 b2:2 e3:2 a2:2 a2 a2 e3:2 a2:2'], ['caja', .040, 'c4:2 c4 c4 c4:2 c4:2 c4:2 c4 c4 c4 c4 c4 c4']]),
  // Recuerdo de Kairós
  recuerdo: T(66, 2, [['caja_m', .042, 'f+5:3 e5 d5:4 a4:3 b4 d5:4 e5:3 d5 b4:4 a4:8 f+5:3 e5 d5:4 g5:3 f+5 e5:4 d5:2 c+5:2 b4:2 c+5:2 d5:8'], ['cuerda', .024, 'd4:8 f+4:8 g4:8 e4:8 b3:8 g4:8 e4:8 d4:8'], ['bajo', .055, 'd3:8 b2:8 g2:8 a2:8 b2:8 g2:8 a2:8 d3:8']]),
  // Rumi: ritmo de móvil con purpurina
  rumi: T(128, 2, [['clave', .030, 'g5 - e5 g5 - c6 b5 g5 a5 - f5 a5 - c6 - a5 g5 - e5 g5 - c6 d6 e6 d6:2 b5:2 g5:4'], ['arpa', .024, 'c4 e4 g4 e4 c4 e4 g4 e4 f4 a4 c5 a4 f4 a4 c5 a4 c4 e4 g4 e4 a3 c4 e4 c4 g3 b3 d4 b3 g3 b3 d4 f4'], ['bajo', .075, 'c3 - c3 - g2 - c3 - f2 - f2 - c3 - f2 - c3 - c3 - a2 - a2 - g2 - g2 - g2 - b2 -'], ['pand', .024, 'c4 - c4 c4 - c4 c4 -']])
};
const S = Math.random;
export class Musica {
  constructor(a) { this.a = a; this.k = ''; this.h = null; }
  /** Tema de partido según la pista */
  partido(el, jefe) { this.toca(jefe ? 'm_jefe' : 'm_' + ({ arrecife: 'agua', coloso: 'fuego', aire: 'viento', hielo: 'viento', desierto: 'arena', piramides: 'arena', cosmos: 'neon', tierra: 'bosque', setas: 'bosque', corona: 'fuego' }[el] || el)); }
  toca(k) { if (k === this.k) return; this.k = k; clearInterval(this.h); this.h = null; const T_ = TEMAS[k], a = this.a; if (!T_ || !a) return; const st = T_.v.map(() => ({ i: 0, b: 0 })); let t0 = 0; const go = () => { if (!a.ctx || a.ctx.state !== 'running') { t0 = 0; return; } const now = a.t; if (!t0 || now - t0 > 60 * 60) { t0 = now + .12; st.forEach((q) => { q.i = 0; q.b = 0; }); } T_.v.forEach((v, j) => { const q = st[j]; for (let z = 0; z < 40; z++) { const n = v.n[q.i], t = t0 + (q.b + n[0]) * T_.s; if (t > now + .35) break; if (t > now - .08 && v.l <= (a.dl || 0)) this.nota(v.i, n[1], n[2] * T_.s, v.g, Math.max(0, t - now)); q.i++; if (q.i >= v.n.length) { q.i = 0; q.b += v.n.l; } } }); }; this.h = setInterval(go, 90); go(); }
  nota(i, n, d, g, at) {
    const a = this.a, f = 440 * 2 ** (n / 12), m = a.mus, t = (k, l, v, w, e = 0) => a.tone(f * k, f * k, l, v, w, at + e, m); switch (i) {
      case 'flauta': t(1, d * .98, g, 'sine'); t(2, d * .7, g * .22, 'sine'); a.hiss(f * 2, 3, d * .4, g * .10, 'bandpass', at, m, .02); break;
      case 'arpa': t(1, .9, g, 'triangle'); t(2, .4, g * .3, 'sine'); break;
      case 'laud': t(1, .42, g, 'triangle'); t(1.004, .30, g * .5, 'square'); t(3, .10, g * .3, 'sine'); break;
      case 'clave': t(1, .34, g * .7, 'sawtooth'); t(2.003, .22, g * .45, 'square'); break;
      case 'cuerda': t(1, d * 1.05, g, 'triangle'); t(1.006, d, g * .4, 'sawtooth'); break;
      case 'campana': t(1, 1.8, g, 'sine'); t(2.76, .9, g * .35, 'sine'); t(5.4, .3, g * .15, 'sine'); break;
      case 'caja_m': t(2, 1.4, g, 'sine'); t(4, .5, g * .35, 'triangle'); break;
      case 'metal': t(1, d * .92, g * .8, 'sawtooth'); t(.5, d * .9, g * .6, 'square'); t(1.005, d * .9, g * .5, 'sawtooth'); break;
      case 'bajo': t(1, Math.min(d, .8), g, 'sine'); t(1, Math.min(d, .25), g * .35, 'triangle'); break;
      case 'pand': a.hiss(6200, 1.4, .05, g * (.7 + S() * .4), 'bandpass', at, m); a.tone(180, 90, .08, g * .8, 'sine', at, m); break;
      case 'caja': a.hiss(1900, .7, .09, g, 'bandpass', at, m); break;
    }
  }
  calla() { this.k = ''; clearInterval(this.h); this.h = null; }
}
