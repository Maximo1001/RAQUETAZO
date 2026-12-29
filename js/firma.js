// Firma de cada jugador: cómo arma el brazo, cómo termina el golpe y cómo espera la bola. Se aplica encima de las poses de golpes.js sin tocar el contacto.
// Poses de derecha de diestro; el revés usa las mismas en espejo salvo que lleve la suya.
const PI2 = Math.PI * 2, C = 'C', m3 = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k);
/** Cómo arma: h suma a la mano, rd dirección nueva de la raqueta, y giro extra, c flexión, l salto, o mano libre, b espalda */
const ARMA = {
  clasico: {},
  alto: { h: [.02, .30, -.06], rd: [-.05, .98, .05], y: .05 },
  bajo: { h: [.04, -.38, .10], rd: [.45, -.45, .76], y: .12, c: .10 },
  grande: { h: [-.06, .06, .24], rd: [.10, .20, .97], y: .48, p: .22, b: -.05 },
  corto: { h: [.0, -.12, -.30], rd: [.40, .72, .50], y: -.42, p: -.2 },
  escorpion: { h: [-.10, .42, -.14], rd: [-.30, .30, -.90], y: .15, b: .08 },
  lado: { h: [.16, .10, -.12], rd: [.96, .20, .15], y: .10, o: [-.62, 1.52, -.10] },
  dos: { h: [-.20, .22, -.04], rd: [.05, .60, .80], y: .30, two: 1 },
  salto: { h: [.0, .16, .04], rd: [.10, .85, .45], y: .14, l: .15, c: .06 },
  agazapado: { h: [.06, -.22, .06], rd: [.80, .10, .60], y: .16, c: .20, b: -.14 },
  sable: { h: [.10, -.52, .12], rd: [.20, -.92, .35], y: .22, c: .04, o: [.10, 1.62, -.50] },
  flamenco: { h: [-.14, .50, -.02], rd: [-.72, .30, .62], y: .26, b: .12, o: [.20, 1.10, -.56] },
  tiro: { h: [.10, .14, .22], rd: [.05, .05, .99], y: .34, o: [.10, 1.46, -.66], b: .05 },
  balanza: { h: [.14, .18, .10], rd: [.60, .75, .20], y: .12, o: [-.66, 1.50, .02], c: .02 },
};
/** Cómo termina: poses para .125, .25 y .40 s tras el contacto. a y d son los pies de atrás y de delante */
const FIN = {
  corona: [{ h: [.10, 1.98, -.34], rd: [-.45, .85, -.25] }, { h: [.24, 2.10, .02], rd: [-.92, .20, .34], y: .5, b: .12, o: [-.66, 1.46, .02] }, { h: [.30, 2.06, .06], rd: [-.60, .40, .70], y: .35, b: .14, o: [-.70, 1.62, .0] }],
  torero: [{ h: [-.40, 1.0, -.46], rd: [-.72, -.45, -.52], y: 1.1 }, { h: [-.58, .86, .08], rd: [-.45, -.60, .66], y: 1.5, b: .18, o: [.10, 1.90, -.28], c: .02 }, { h: [-.54, .86, .14], rd: [-.40, -.70, .60], y: 1.35, b: .22, o: [.12, 2.0, -.20], c: -.02, d: [-.08, -.34], a: [.16, .30, .05, .8] }],
  esgrima: [{ h: [.06, 1.36, -.90], rd: [-.10, .06, -.99], y: .55 }, { h: [.02, 1.40, -.96], rd: [-.05, .02, -1], y: .62, c: .26, o: [-.40, 1.66, .56], d: [-.12, -.92], a: [.30, .66, .06, .9] }, { h: [.04, 1.42, -.92], rd: [.0, .10, -.99], y: .55, c: .24, o: [-.42, 1.74, .52], d: [-.12, -.90], a: [.30, .64, .06, .9] }],
  funda: [{ h: [-.26, 1.36, -.56], rd: [-.95, .20, -.10], y: 1.0 }, { h: [-.36, 1.02, -.16], rd: [-.30, -.34, .88], y: 1.2, c: .20, b: -.05 }, { h: [-.32, .98, -.10], rd: [-.22, -.42, .88], y: .9, c: .10, o: [-.42, 1.0, -.24] }],
  rodilla: [{ h: [-.16, 1.30, -.60], rd: [-.88, .20, -.40], y: .9, c: .16 }, { h: [-.46, .86, -.26], rd: [-.62, -.35, .70], y: 1.4, c: .34, o: [.52, .90, -.10], b: -.10, d: [-.20, -.60], a: [.40, .52, .03, 1.0] }, { h: [-.44, .84, -.22], rd: [-.60, -.35, .72], y: 1.25, c: .33, o: [.50, .92, -.10], b: -.08, d: [-.20, -.60], a: [.40, .50, .03, 1.0] }],
  bailaor: [{ h: [-.10, 1.80, -.40], rd: [-.60, .78, .10], y: .9 }, { h: [-.10, 2.04, .02], rd: [-.80, .10, .58], y: 1.0, b: .16, o: [-.40, .98, .12], q: -.12, a: [.10, -.02, .10, .9], c: .0 }, { h: [-.06, 2.08, .04], rd: [-.70, .20, .66], y: .8, b: .20, o: [-.40, .98, .12], q: -.14, a: [.10, -.06, .12, 1.0], c: -.02 }],
  garza: [{ h: [-.20, 1.76, -.36], rd: [-.50, .80, .20], y: 1.0, l: .05 }, { h: [-.36, 1.96, .06], rd: [-.40, .60, .70], y: 1.0, a: [.16, -.24, .58, .2], c: -.02, o: [-.72, 1.40, .0], l: .04 }, { h: [-.32, 1.98, .06], rd: [-.36, .66, .66], y: .85, a: [.16, -.28, .60, .1], c: -.02, o: [-.74, 1.44, .0] }],
  molino: [{ h: [-.30, 1.50, -.40], rd: [-.90, .10, .20], y: 1.0 }, { h: [-.30, 1.06, -.10], rd: [-.20, -.90, .30], y: .9, o: [-.56, 1.3, .1] }, { h: [.30, .98, -.44], rd: [.74, -.42, -.50], y: .15, o: [-.50, 1.2, .0] }],
  abrazo: [{ h: [-.30, 1.62, -.30], rd: [-.60, .40, .60], y: 1.3 }, { h: [-.48, 1.70, .20], rd: [.40, -.30, .86], y: 2.05, p: 1.5, b: .05, o: [-.40, 1.10, .46], q: -.08 }, { h: [-.46, 1.68, .22], rd: [.46, -.34, .82], y: 1.95, p: 1.4, b: .05, o: [-.38, 1.10, .44], q: -.08 }],
  patada: [{ h: [-.22, 1.62, -.40], rd: [-.70, .60, .10], a: [.34, .60, .36, 1.3] }, { h: [-.46, 1.64, .04], rd: [-.30, -.40, .86], y: 1.4, a: [.36, .78, .66, 1.7], b: -.16, o: [-.60, 1.24, .20] }, { h: [-.42, 1.58, .0], rd: [-.30, -.30, .88], y: 1.2, a: [.34, .60, .40, 1.5], b: -.10, o: [-.60, 1.22, .20] }],
  brinco: [{ h: [-.16, 1.66, -.38], rd: [-.50, .85, .14], l: .16, a: [.26, .16, .10, 1.0], d: [-.22, -.12, .06, .8] }, { h: [-.44, 1.66, .04], rd: [-.30, -.44, .84], y: 1.3, l: .22, a: [.30, .30, .26, 1.2], d: [-.24, -.02, .16, 1.0], o: [-.66, 1.40, .10] }, { h: [-.40, 1.54, .0], rd: [-.34, -.30, .88], y: 1.1, l: .0, c: .22, a: [.30, .06], d: [-.30, -.10], o: [-.62, 1.20, .10] }],
  peonza: [{ h: [-.10, 1.46, -.60], rd: [-.80, .30, -.40], y: .9, s: 1.7, o: [-.62, 1.32, .16] }, { h: [.10, 1.44, -.60], rd: [-.30, .55, -.70], y: .7, s: 4.6, o: [-.62, 1.30, .0], l: .06, a: [.16, .14, .14, .9], d: [-.14, -.10, .08, .9] }, { h: [.24, 1.30, -.50], rd: [.10, .70, -.66], y: .3, s: PI2, o: [-.50, 1.18, -.16], c: .18, a: [.30, .02], d: [-.30, -.06] }],
  seco: [{ h: [.10, 1.26, -.80], rd: [.10, .66, -.74], y: .4, p: .4 }, { h: [.10, 1.24, -.72], rd: [.16, .74, -.62], y: .3, p: .3, c: .2 }, { h: [.12, 1.18, -.56], rd: [.02, .78, -.56], y: .15, p: .15, c: .2 }],
  alas: [{ h: [.30, 1.66, -.56], rd: [.50, .70, -.50], y: .3, o: [-.66, 1.40, .10] }, { h: [.66, 1.74, -.06], rd: [.90, .40, .10], y: .05, b: .20, o: [-.72, 1.74, .10], a: [.24, .34, .05, .8] }, { h: [.68, 1.64, .02], rd: [.92, .32, .16], y: .0, b: .22, o: [-.74, 1.64, .12], a: [.24, .30, .05, .8] }],
  hacha: [{ h: [-.12, .94, -.66], rd: [-.40, -.70, -.58], y: .9, c: .16, b: -.10 }, { h: [-.44, .62, -.12], rd: [-.36, -.80, .46], y: 1.35, c: .26, b: -.20, o: [-.50, 1.10, .40] }, { h: [-.42, .66, -.06], rd: [-.34, -.80, .48], y: 1.2, c: .22, b: -.16, o: [-.48, 1.10, .36] }],
  flor: [{ h: [.20, 1.80, -.50], rd: [.10, .97, -.20], y: .4 }, { h: [.24, 2.0, -.26], rd: [.36, .90, .20], y: .25, b: .16, o: [-.30, 1.94, -.24], q: .08, a: [.10, .20, .04, .9] }, { h: [.32, 1.98, -.18], rd: [.60, .76, .24], y: .15, b: .20, o: [-.36, 1.92, -.18], q: .10, a: [.06, .14, .05, 1.0] }],
  hombro2: [{ h: [-.14, 1.64, -.40], rd: [-.45, .86, .14], y: 1.05 }, { h: [-.44, 1.62, .06], rd: [-.30, -.48, .82], y: 1.6 }, { h: [-.42, 1.58, .04], rd: [-.32, -.42, .86], y: 1.5 }],
  cuello: [{ h: [-.10, 1.86, -.36], rd: [-.40, .90, .10], y: .8 }, { h: [-.10, 1.86, .10], rd: [-.70, -.50, .50], y: 1.0, b: .08, o: [-.58, 1.24, .24] }, { h: [-.06, 1.84, .12], rd: [-.74, -.46, .50], y: .9, b: .10, o: [-.56, 1.22, .22] }],
  gancho: [{ h: [.08, 1.92, -.52], rd: [.10, .98, .10], y: .3, c: -.02 }, { h: [.16, 2.16, -.16], rd: [-.10, .72, .68], y: .15, b: .20, l: .06, o: [-.56, .92, .20] }, { h: [.24, 2.08, -.06], rd: [-.20, .60, .76], y: .05, b: .20, o: [-.54, .92, .16] }],
};
/** id: [armado, final de derecha, final de derecha alterno, final de revés, viveza (amplitud), aguante (s que se queda en la pose)] */
export const FIRMA = {
  marlo: ['grande', 'hombro2', 'rodilla', 'abrazo', 1.1, .10], coral: ['balanza', 'bailaor', 'flor', 'alas', 1, .12], bram: ['corto', 'seco', 'cuello', 'seco', .8, .04], nilo: ['salto', 'brinco', 'peonza', 'brinco', 1.1, .02], sira: ['tiro', 'esgrima', 'patada', 'hacha', 1.05, .08],
  garza: ['balanza', 'garza', 'torero', 'garza', 1, .18], tao: ['corto', 'funda', 'flor', 'flor', .85, .14], pluma: ['lado', 'alas', 'brinco', 'alas', 1.1, .10], cefiro: ['flamenco', 'flor', 'corona', 'alas', 1, .14], borrego: ['agazapado', 'hacha', 'abrazo', 'rodilla', 1.1, .06],
  lia: ['salto', 'patada', 'peonza', 'brinco', 1.1, .04], sopo: ['bajo', 'cuello', 'seco', 'seco', .8, .10], brasa: ['grande', 'gancho', 'abrazo', 'hacha', 1.15, .08], fosforo: ['escorpion', 'peonza', 'molino', 'patada', 1.15, .02], drako: ['bajo', 'hacha', 'rodilla', 'hacha', 1.05, .08],
  ceniza: ['sable', 'torero', 'funda', 'torero', 1, .16], kagura: ['flamenco', 'peonza', 'bailaor', 'flor', 1.05, .08], hollin: ['tiro', 'esgrima', 'funda', 'esgrima', .95, .14], gravo: ['bajo', 'hacha', 'seco', 'abrazo', .95, .12], sauce: ['balanza', 'flor', 'garza', 'alas', .9, .20],
  astado: ['agazapado', 'gancho', 'hacha', 'gancho', 1.15, .06], itzel: ['tiro', 'esgrima', 'brinco', 'patada', 1.1, .06], nono: ['dos', 'cuello', 'brinco', 'rodilla', .95, .04], rita: ['sable', 'molino', 'corona', 'molino', 1.05, .08], cometa: ['salto', 'corona', 'alas', 'alas', 1, .14],
  mirela: ['balanza', 'flor', 'torero', 'flor', .9, .20], umbra: ['agazapado', 'funda', 'peonza', 'funda', 1.05, .08], quark: ['alto', 'seco', 'corona', 'seco', .9, .12], cuervo: ['sable', 'torero', 'abrazo', 'alas', 1.05, .14], nova: ['escorpion', 'molino', 'patada', 'gancho', 1.15, .06],
  boreas: ['bajo', 'hacha', 'cuello', 'hacha', .95, .10], pipa: ['dos', 'brinco', 'peonza', 'brinco', .95, .02], nix: ['sable', 'garza', 'funda', 'flor', 1, .14], tundra: ['grande', 'gancho', 'rodilla', 'abrazo', 1.15, .06], zahra: ['escorpion', 'bailaor', 'peonza', 'torero', 1.05, .10],
  rahim: ['alto', 'esgrima', 'corona', 'alas', 1, .10], anku: ['alto', 'funda', 'seco', 'esgrima', .9, .18], kefer: ['corto', 'cuello', 'rodilla', 'cuello', .95, .06], nalani: ['flamenco', 'bailaor', 'corona', 'flor', 1.05, .10], moku: ['bajo', 'hombro2', 'hacha', 'abrazo', .95, .14],
  tintero: ['lado', 'corona', 'abrazo', 'molino', 1.1, .06], minuta: ['alto', 'molino', 'seco', 'molino', .95, .08], gemelos: ['salto', 'peonza', 'patada', 'brinco', 1.15, .02], rastrojo: ['lado', 'abrazo', 'garza', 'patada', 1.15, .06], naftalina: ['balanza', 'alas', 'flor', 'alas', .95, .16],
  samovar: ['grande', 'gancho', 'rodilla', 'hacha', 1, .08], butacon: ['corto', 'abrazo', 'seco', 'cuello', .9, .08], yoru: ['sable', 'funda', 'garza', 'esgrima', 1.05, .12], baobab: ['bajo', 'cuello', 'hombro2', 'flor', .85, .18], finada: ['flamenco', 'torero', 'bailaor', 'flor', 1, .18],
  tenaza: ['agazapado', 'hacha', 'gancho', 'hacha', 1.1, .06], espina: ['tiro', 'esgrima', 'molino', 'torero', .95, .16], trufo: ['dos', 'rodilla', 'cuello', 'abrazo', .95, .06], bigotes: ['sable', 'esgrima', 'hacha', 'corona', 1.1, .10], melisa: ['salto', 'alas', 'garza', 'brinco', 1, .06],
  shishi: ['escorpion', 'peonza', 'corona', 'patada', 1.15, .02], polo: ['lado', 'bailaor', 'molino', 'alas', 1.1, .08], rumi: ['lado', 'bailaor', 'patada', 'garza', 1.05, .10], currito: ['flamenco', 'torero', 'bailaor', 'torero', 1.05, .20], candado: ['grande', 'gancho', 'rodilla', 'abrazo', 1.15, .08],
  forte: ['balanza', 'flor', 'corona', 'alas', 1, .20], vinilo: ['escorpion', 'molino', 'peonza', 'bailaor', 1.1, .06], mutis: ['corto', 'seco', 'garza', 'seco', .85, .20],
  menguante: ['tiro', 'esgrima', 'torero', 'funda', 1, .16], cardo: ['corto', 'hacha', 'seco', 'hacha', 1.05, .06],
  morrok: ['bajo', 'hacha', 'gancho', 'hacha', 1.05, .10], gasha: ['tiro', 'patada', 'esgrima', 'hacha', 1.15, .04], ilmara: ['lado', 'garza', 'flor', 'alas', 1, .18], syrra: ['sable', 'bailaor', 'funda', 'torero', 1, .16], racano: ['salto', 'brinco', 'molino', 'abrazo', 1.1, .02], chinche: ['escorpion', 'peonza', 'patada', 'flor', 1.1, .04], dorna: ['alto', 'hacha', 'seco', 'gancho', 1, .10], peaje: ['grande', 'hombro2', 'molino', 'abrazo', .95, .14],
  maximo: ['grande', 'hombro2', 'gancho', 'cuello', 1.1, .06], vespero: ['sable', 'torero', 'esgrima', 'torero', 1, .20], kairos: ['balanza', 'funda', 'flor', 'flor', .95, .18],
};
const DEF = ['clasico', 'hombro2', 'cuello', 'cuello', 1, .06], mx = ([x, ...r]) => [-x, ...r];
const cam = (q, f, F, uno) => { const o = {}, s = f ? 1 : -1, ab = !f && uno && F.h && F.h[0] > 0, e = (v) => (f || ab ? v : mx(v)), g = (v) => (f ? v : mx(v)); if (F.h) o.h = e(F.h); if (F.rd) o.rd = e(F.rd); if (F.o) o.o = q.o === 2 ? 2 : e(F.o); for (const k of ['y', 'p', 'q']) if (F[k] !== undefined) o[k] = F[k] * s; for (const k of ['c', 'l', 'b']) if (F[k] !== undefined) o[k] = F[k]; if (F.s !== undefined) o.s = F.s * s; const L = f ? 'L' : 'R', R = f ? 'R' : 'L'; if (F.d) o[L] = g(F.d); if (F.a) o[R] = g(F.a); return o; };
const arma = (K, f, A, am) => K.map((q) => { if (q.h === C || q.t > -.1) return q; const s = f ? 1 : -1, o = { ...q }; if (A.h) o.h = [q.h[0] + A.h[0] * s * am, q.h[1] + A.h[1] * am, q.h[2] + A.h[2] * am]; if (A.rd) o.rd = m3(q.rd, f ? A.rd : mx(A.rd), .85); o.y = q.y * (.9 + .1 * am) + -(A.y || 0) * s * am; o.p = q.p - (A.p || 0) * s * am; o.c = q.c + (A.c || 0); o.b = q.b + (A.b || 0); if (A.l && q.t > -.3) { o.l = q.l + A.l * .4; } else if (A.l) { o.l = A.l; const L = f ? 'L' : 'R'; o[L] = [q[L][0], q[L][1], .14, .5]; } if (A.o && q.o !== 2) o.o = f ? A.o : mx(A.o); return o; });
const fin = (K, f, F, hold, am, uno) => { let s0 = 0; const P = []; for (const q of K) { const i = q.t < .09 || q.t > .55 ? -1 : q.t < .2 ? 0 : q.t < .33 ? 1 : 2; if (q.t > .55) { P.push({ ...q, t: q.t + hold * .15, s: s0 }); continue; } if (i < 0) { P.push(q); continue; } const c0 = cam(q, f, F[i], uno), o = { ...q, l: 0, q: 0, ...c0 }; if (q.h !== C) { const K3 = (n, k) => { if (c0[n] && q[n] && q[n] !== 2 && c0[n] !== 2) o[n] = c0[n].map((v, j) => (q[n][j] || 0) + (v - (q[n][j] || 0)) * k); }; K3('h', .55); K3('rd', .6); K3('o', .5); K3('L', .4); K3('R', .4); for (const n of ['y', 'p', 'c']) o[n] = q[n] + (o[n] - q[n]) * .55; for (const n of ['b', 'q', 'l']) o[n] *= .5; } if (am !== 1 && i) { o.h = [o.h[0] * (.8 + .2 * am), o.h[1], o.h[2]]; o.y *= am; } if (i === 2) o.t = q.t + hold * .3; s0 = o.s || 0; P.push(o); } return P; };
const MEM = new Map(), QUITA = /baja|alta|corre|atras|agachado|raso|cuerpo|super|saque|remate|dejada|globo|volea/;
/** Viste el gesto elegido con la firma del jugador. tipo = lo que ha tocado, para respetar los golpes de apuro */
export function firma(K, d, f, tipo, chg) {
  const F = FIRMA[d.id] || DEF, apuro = QUITA.test(tipo), corta = /cortado/.test(tipo); if (/saque|remate|super|volea|dejada/.test(tipo)) return K;
  const n = apuro || corta ? '' : f ? (Math.random() < .62 ? F[1] : F[2]) : F[3], vuelo = chg && /vuelo|tijera|giro/.test(tipo), k = d.id + tipo + f + n + (chg ? 1 : 0); let L = MEM.get(K); if (!L) MEM.set(K, L = new Map()); let r = L.get(k); if (r) return r;
  r = apuro ? K : arma(K, f, ARMA[F[0]] || {}, F[4]); if (n && !vuelo && FIN[n]) r = fin(r, f, FIN[n], F[5], F[4], d.bh === 1); L.set(k, r); return r;
}
/** Preparación: el armado de cada uno, ya desde que elige lado */
const PRE = new Map();
export const prepara = (Q, d, f) => { const k = d.id + f; let r = PRE.get(k); if (!r) { const F = FIRMA[d.id] || DEF; r = arma([Q], f, ARMA[F[0]] || {}, F[4])[0]; PRE.set(k, { ...r, l: 0 }); r = PRE.get(k); } return r; };
/** Cómo espera cada uno: a apertura, c agachado, h altura de la raqueta, x lado, rd dirección, r ritmo, b botes, s balanceo, m remolino de muñeca */
const G = (a, c, h, x, rd, r, b, s, m, o) => ({ a, c, h, x, rd, r, b, s, m, o });
export const GUARDIA = {
  chulo: G(1.15, .02, -.10, .22, [.45, .35, -.82], 2.4, 0, .07, .5, [-.34, .98, -.12]), pasarela: G(.8, -.04, .02, .06, [-.35, .80, -.45], 2.2, 0, .06, .15), pesado: G(1.35, .08, -.12, .0, [-.10, .55, -.82], 1.9, 0, .09, 0), saltarin: G(1.0, .02, .06, .0, [-.20, .85, -.42], 6.4, .085, .02, .3),
  sigilo: G(1.45, .20, -.22, .10, [.62, .10, -.78], 1.7, 0, .11, .1, [-.40, .80, -.34]), marcial: G(.95, .02, .10, .0, [0, .96, -.22], 2.0, 0, .01, 0), anciano: G(.85, .05, -.14, .04, [-.10, .40, -.90], 1.5, 0, .04, 0), flota: G(.6, -.06, .06, .10, [.20, .85, -.40], 1.5, .05, .06, .15, [-.44, 1.22, -.20]),
  robot: G(1.0, .02, .02, .0, [0, .30, -.95], 3.2, .02, .03, 0), baila: G(1.1, .04, .02, .06, [-.30, .82, -.40], 4.4, .03, .12, .35), bruto: G(1.5, .14, -.16, .12, [.30, .20, -.92], 2.8, .02, .10, .2, [-.42, .86, -.30]), alegre: G(1.0, .02, .04, .0, [-.18, .80, -.50], 4.8, .05, .05, .2),
};
