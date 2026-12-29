// Dibujo en píxel de la interfaz del partido: letras del logo, pendones de cada nación, marcador de feria, raqueta de energía y fichas.
import { ELEMENTS } from './data/players.js';
const K = new Map(), hx = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)), mz = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t), css = (c) => `rgb(${c.map((v) => Math.round(Math.max(0, Math.min(255, v)))).join()})`, B4 = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
const lz = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingEnabled = false; return [c, x]; };
/** Guarda cada dibujo ya hecho: {u: dirección, w, h} en píxeles del dibujo */
const guarda = (k, f, e = 1) => { let r = K.get(k); if (!r) { const c = f(); r = { u: c.toDataURL(), w: c.width * e, h: c.height * e }; if (K.size > 420) K.delete(K.keys().next().value); K.set(k, r); } return r; };
export const INK = '#120c2a';
export const TONO = { gold: [['#fffce0', '#ffe14a', '#ff9420'], '#b03a10'], good: [['#fcffd8', '#d8f53a', '#58c83c'], '#1c6040'], bad: [['#ffe6c0', '#ff7c3c', '#e02c50'], '#701438'], warn: [['#fff2c8', '#ffb03a', '#f0562c'], '#8a2418'], neutral: [['#ffffff', '#c6e6ff', '#62a8ff'], '#20389a'], cal: [['#ffffff', '#fff6e2', '#ecd8bc'], '#4a3468'] };
/** Tonos de rótulo a partir de un color */
export const tono = (c) => { const q = hx(c), h = (v) => '#' + v.map((n) => Math.round(Math.max(0, Math.min(255, n))).toString(16).padStart(2, '0')).join(''), l = Math.max(...q) < 150 ? 1.35 : 1; return [[h(mz(q, [255, 255, 240], .84)), h(mz(q.map((v) => v * l), [255, 240, 190], .34)), h(q.map((v) => v * l))], h(mz(q, [40, 12, 70], .62))]; };
/** Letras con volumen, como las del logo. h: alto de letra; f: 'xl' ancha o 'px' de píxel fino */
export function rotulo(txt, { h = 24, t = TONO.gold, f = 'xl', pr = 4, ink = INK } = {}) {
  const g2 = f === 'px' ? 2 : 1; if (g2 > 1) { h *= 2; pr *= 2; }
  return guarda(`r|${txt}|${h}|${f}|${pr}|${t[0]}|${t[1]}`, () => {
    const fo = f === 'xl' ? `900 ${h}px "PistaXL","Pista",sans-serif` : f === 'pi' ? `400 ${Math.round(h * 1.3)}px "Pista",sans-serif` : `400 ${h}px "Jersey 10",sans-serif`, [, m] = lz(4, 4); m.font = fo; const W = Math.ceil(m.measureText(txt).width) + 8 * g2, H = Math.ceil(h * (g2 > 1 ? 1.0 : 1.24)) + pr + 6, [c, x] = lz(W, H); x.font = fo; x.textBaseline = 'alphabetic'; x.fillStyle = '#fff'; const by = Math.round(h * (g2 > 1 ? .70 : .98)) + 2; x.fillText(txt, 4 * g2, by);
    const D = x.getImageData(0, 0, W, H).data, M = new Uint8Array(W * H), u = f === 'px' ? 100 : 118; for (let i = 0; i < W * H; i++) M[i] = D[i * 4 + 3] > u ? 1 : 0; const at = (i, j) => i >= 0 && j >= 0 && i < W && j < H && M[j * W + i], E = new Uint8Array(W * H);
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { if (at(i, j)) { E[j * W + i] = 2; continue; } for (let k = 1; k <= pr; k++) if (at(i, j - k)) { E[j * W + i] = 1; break; } }
    const o = x.createImageData(W, H), g = t[0].map(hx), d = hx(t[1]), d2 = mz(d, hx(ink), .45), I = hx(ink), y0 = Math.round(by - h * .74), y1 = by, on = (i, j) => i >= 0 && j >= 0 && i < W && j < H && E[j * W + i];
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
      const q = j * W + i, e = E[q]; let k = null;
      if (e === 2) { const v = Math.max(0, Math.min(1, (j - y0) / (y1 - y0))) * 2 + (B4[(j & 3) * 4 + (i & 3)] / 16 - .5) * .42; k = g[v < .62 ? 0 : v < 1.36 ? 1 : 2]; if (!at(i, j - 1)) k = mz(k, [255, 255, 255], .75); else if (!at(i, j + 1)) k = mz(k, d, .42); }
      else if (e === 1) k = at(i, j - pr) && !at(i, j - pr + 1) ? d2 : d; else { let n = 0; for (let a = -1; a < 2 && !n; a++) for (let b = -1; b < 2; b++) if (on(i + a, j + b)) { n = 1; break; } if (g2 > 1 && !n) for (let a = -2; a < 3 && !n; a++) for (let b = -2; b < 3; b++) if (Math.abs(a) + Math.abs(b) < 4 && on(i + a, j + b)) { n = 1; break; } if (n) k = I; }
      if (k) { o.data[q * 4] = k[0]; o.data[q * 4 + 1] = k[1]; o.data[q * 4 + 2] = k[2]; o.data[q * 4 + 3] = 255; }
    }
    x.putImageData(o, 0, 0); return c;
  }, 1 / g2);
}
/** Imagen lista para insertar, al tamaño de píxel de la interfaz. e: escala extra */
export const img = (r, cl = '', alt = '', e = 1) => `<img class="px ${cl}" alt="${alt}" src="${r.u}" style="--w:${r.w * e};--h:${r.h * e}">`;
export const letras = (txt, o = {}, cl = '', e = 1) => img(rotulo(txt, o), cl, txt.replace(/"/g, ''), e);
// ---- dibujo de cada nación: 1 claro, 2 medio, 3 oscuro
const MO = {
  agua: ['....11......', '..11..1.....', '.1.....1....', '1......1...1', '......1...1.', '11..11..11..', '..11..11..11', '............'],
  aire: ['.....111....', '....1...1...', '........1...', '11111111....', '............', '.11111111...', '.........1..', '.......11...'],
  fuego: ['.....1......', '....11......', '...111..1...', '..1121.11...', '..12211121..', '.112222221..', '.1122332211.', '..11233211..'],
  tierra: ['.....1......', '....111.....', '...11211....', '..1121211...', '...11211....', '.....1......', '....111.....', '..1112111...'],
  cosmos: ['...1111.....', '..11....1...', '.11....111..', '.11.....1...', '.11.........', '..11....1...', '...1111.....', '............'],
  hielo: ['.....1......', '..1..1..1...', '...1.1.1....', '....111.....', '.1111.1111..', '....111.....', '...1.1.1....', '..1..1..1...'],
  desierto: ['.....1......', '..1..1..1...', '...12221....', '..1222221...', '1122222221.1', '..1222221...', '...12221....', '..1..1..1...'],
  glam: ['.....1......', '.....1......', '....111.....', '.111121111..', '...12221....', '...11211....', '..11...11...', '..1.....1...'],
  loto: ['.....1......', '....121.....', '.1..121..1..', '.11.121.11..', '..1212121...', '..1221221...', '...11211....', '....111.....'],
  runa: ['...11111....', '..1121211...', '.112111211..', '.111121111..', '....121.....', '....121.....', '...11211....', '............'],
};
/** Borde inferior de la tela, distinto en cada nación: cuánto baja en la columna i */
const FIN = { agua: (i) => 2 + Math.round(2 * Math.sin(i * .62)), aire: (i) => Math.round(2.4 * Math.abs(Math.sin(i * .21 + .4)) + 1), fuego: (i) => [0, 2, 4, 5, 3, 1][i % 6], tierra: (i) => [1, 3, 4, 4, 3, 1, 0][i % 7], cosmos: (i) => [4, 2, 1, 0, 0, 0, 1, 2][i % 8], hielo: (i) => [0, 1, 5, 1, 0, 3, 0][i % 7], desierto: (i) => Math.abs(i % 10 - 5), glam: (i) => [1, 1, 4, 4, 1, 1, 0, 0][i % 8], loto: (i) => [0, 2, 3, 4, 4, 3, 2, 0][i % 8], runa: (i) => [3, 1, 4, 0, 2, 5, 1, 0, 3][i % 9] };
const paleta = (el) => { const e = ELEMENTS[el] || ELEMENTS.agua, c = hx(e.col), d = hx(e.col2), l = hx(e.lite); return { c, d, l, s: mz(c, d, .45), s2: mz(c, d, .75), a: mz(c, l, .38) }; };
const punto = (x, c, i, j, w = 1, h = 1) => { x.fillStyle = Array.isArray(c) ? css(c) : c; x.fillRect(i, j, w, h); };
/** Pendón de tela colgado de su barra. lado 1 = a la derecha */
export const pendon = (el, lado, W = 104, H = 34) => guarda(`p|${el}|${lado}|${W}|${H}`, () => {
  const [c, x] = lz(W, H), P = paleta(el), m = MO[el] || MO.agua, F = FIN[el] || FIN.agua, B = H - 7;
  for (let i = 3; i < W - 3; i++) { const u = lado ? W - 1 - i : i, y1 = B + F(u), pl = Math.sin(i * .19 + .6) + .5 * Math.sin(i * .47); for (let j = 3; j < y1; j++) { const n = (B4[(j & 3) * 4 + (i & 3)] / 16 - .5) * .5, v = pl * .42 + n + (j < 7 ? -.7 : 0) - (j > B - 3 ? .25 : 0); let k = v > .52 ? P.a : v > -.34 ? P.c : v > -.86 ? P.s : P.s2; const fr = (u - 30) % 15; if (u > 28 && u < W - 8) { const q = m[j - 14] && m[j - 14][fr]; if (q && q !== '.') k = mz(k, q === '1' ? P.l : P.d, q === '1' ? .34 : .3); } if (j === y1 - 1) k = P.l; if (j === y1 - 2) k = mz(P.l, P.c, .5); punto(x, k, i, j); } punto(x, INK, i, y1); }
  for (const i of [2, W - 3]) for (let j = 3; j < B + 2; j++) punto(x, INK, i, j);
  const G = ['#fff2b0', '#f6c23c', '#b06a1c']; punto(x, INK, 0, 0, W, 6); punto(x, G[1], 1, 1, W - 2, 4); punto(x, G[0], 1, 1, W - 2, 1); punto(x, G[2], 1, 4, W - 2, 1); for (let i = 8; i < W - 6; i += 12) { punto(x, G[2], i, 1, 2, 4); punto(x, G[0], i, 1, 1, 3); } return c;
});
/** Marco de madera y oro del retrato, con el fondo de la nación */
export const marco = (el, S = 38) => guarda(`m|${el}|${S}`, () => {
  const [c, x] = lz(S, S), P = paleta(el), G = ['#fff2b0', '#f6c23c', '#b06a1c']; const cr = (i, j) => { const a = Math.min(i, S - 1 - i), b = Math.min(j, S - 1 - j); return a + b < 3 ? -1 : Math.min(a, b, a + b - 3); };
  for (let j = 0; j < S; j++) for (let i = 0; i < S; i++) { const r = cr(i, j); if (r < 0) continue; let k; if (r < 1) k = INK; else if (r < 4) k = r === 1 ? (i + j < S ? G[0] : G[1]) : r === 2 ? G[1] : G[2]; else if (r < 5) k = INK; else { const v = Math.hypot(i - S * .5, j - S * .62) / S + (B4[(j & 3) * 4 + (i & 3)] / 16 - .5) * .16; k = v < .24 ? P.l : v < .4 ? P.a : v < .56 ? P.c : P.s; } punto(x, k, i, j); }
  for (const [i, j] of [[S >> 1, 2], [2, S >> 1], [S - 3, S >> 1], [S >> 1, S - 3]]) { punto(x, INK, i - 2, j - 2, 5, 5); punto(x, P.l, i - 1, j - 1, 3, 3); punto(x, '#ffffff', i - 1, j - 1, 1, 1); punto(x, P.c, i + 1, j + 1, 1, 1); } return c;
});
/** Tablero central: caja de feria con bombillas */
export const tablero = (W = 70, H = 38, luz = 0) => guarda(`t|${W}|${H}|${luz}`, () => {
  const [c, x] = lz(W, H), M = ['#7a4a34', '#5a3230', '#3a2030'], cr = (i, j) => { const a = Math.min(i, W - 1 - i), b = Math.min(j, H - 1 - j); return a + b < 3 ? -1 : Math.min(a, b, a + b - 3); };
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const r = cr(i, j); if (r < 0) continue; punto(x, r < 1 ? INK : r < 2 ? '#a8704a' : r < 6 ? M[(Math.sin(j * 1.7 + Math.floor(i / 9) * 2) > .3 ? 1 : 0) + (j > H - 6 ? 1 : 0)] : r < 7 ? INK : '#1c1638', i, j); }
  const L = []; for (let i = 6; i < W - 4; i += 6) L.push([i, 3], [i, H - 5]); for (let j = 9; j < H - 6; j += 6) L.push([3, j], [W - 5, j]); L.forEach(([i, j], n) => { const on = (n + luz) % 2; punto(x, INK, i - 1, j - 1, 4, 4); punto(x, on ? '#ffe76a' : '#b8742c', i, j, 2, 2); if (on) punto(x, '#fffde0', i, j); }); return c;
});
/** Casilla del número, con su bisagra */
export const casilla = (c0, W = 26, H = 26) => guarda(`c|${c0}|${W}|${H}`, () => {
  const [c, x] = lz(W, H), q = hx(c0), a = mz(q, [255, 255, 255], .18), b = mz(q, [18, 12, 42], .42); punto(x, INK, 0, 0, W, H); for (let j = 1; j < H - 1; j++) for (let i = 1; i < W - 1; i++) punto(x, j < 3 ? a : j < H / 2 ? q : j < H - 3 ? mz(q, b, .45) : b, i, j); punto(x, INK, 0, H / 2 - 1, W, 1); punto(x, a, 1, H / 2, W - 2, 1); for (const i of [0, W - 3]) punto(x, '#f6c23c', i, H / 2 - 2, 3, 3); return c;
});
/** Raqueta de energía: marco y, aparte, la máscara de las cuerdas que se llena */
const R0 = [42, 58], ovalo = (i, j) => Math.hypot((i - 20.5) / 18.5, (j - 21) / 20.5);
export const raqueta = (col) => guarda(`q|${col}`, () => {
  const [c, x] = lz(...R0), q = hx(col), l = mz(q, [255, 255, 255], .55), d = mz(q, [18, 12, 42], .5), dentro = (i, j) => { const r = ovalo(i, j); return r <= 1 && r > .80; }, M = new Map(), pon = (i, j, k) => M.set(i + ',' + j, [i, j, k]);
  for (let j = 0; j < 42; j++) for (let i = 0; i < 42; i++) if (dentro(i, j)) { const a = Math.atan2(j - 21, i - 20.5), r = ovalo(i, j); pon(i, j, Math.floor((a + 3.2) / .39) % 4 === 0 ? '#fff6e0' : r > .94 ? d : i + j < 40 ? l : q); }
  for (let j = 38; j < 58; j++) for (let i = 16; i < 26; i++) { const w = j < 44 ? 5 - (j - 38) * .35 : 3; if (Math.abs(i - 20.5) <= w && !(j < 41 && Math.abs(i - 20.5) < 2)) pon(i, j, j < 44 ? (i < 20 ? l : q) : (j - 44) % 4 < 2 ? '#f4e6d0' : '#a8604a'); }
  punto(x, '#f6c23c', 0, 0, 0, 0); for (const [i, j] of M.values()) for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) if (!M.has((i + a) + ',' + (j + b))) punto(x, INK, i + a, j + b); for (const [i, j, k] of M.values()) punto(x, k, i, j); return c;
});
export const cuerdas = (vacia) => guarda(`k|${vacia}`, () => { const [c, x] = lz(...R0); for (let j = 0; j < 42; j++) for (let i = 0; i < 42; i++) { const r = ovalo(i, j); if (r >= .80) continue; const g = i % 4 === 0 || j % 4 === 1; if (vacia) punto(x, g ? '#8f86b8' : 'rgba(18,12,42,.72)', i, j); else punto(x, '#fff', i, j); } return c; });
/** Relleno: líquido con cresta y burbujas; se desplaza hacia arriba */
export const liquido = (col) => guarda(`l|${col}`, () => { const [c, x] = lz(84, 46), q = hx(col), l = mz(q, [255, 255, 255], .6), d = mz(q, [40, 12, 70], .34); for (let i = 0; i < 84; i++) { const y = 2 + Math.round(1.6 * Math.sin(i / 84 * 6.2832 * 3)); for (let j = y; j < 46; j++) punto(x, j - y < 1 ? '#ffffff' : j - y < 3 ? l : (i % 4 === 0 || j % 4 === 1) ? l : B4[(j & 3) * 4 + (i & 3)] < j * .34 ? d : q, i, j); } for (const [i, j] of [[9, 12], [30, 20], [52, 10], [70, 26], [18, 32], [61, 36]]) { punto(x, l, i, j, 2, 2); punto(x, '#fff', i, j); } return c; });
/** Llamas de cuatro fotogramas para cuando está llena */
export const llamas = (col) => guarda(`f|${col}`, () => { const [c, x] = lz(240, 70), q = hx(col), T = [mz(q, [40, 10, 60], .3), q, mz(q, [255, 240, 150], .55), [255, 255, 236]]; for (let f = 0; f < 4; f++) for (let i = 0; i < 60; i++) { const u = Math.abs(i - 29.5) / 29.5, s = Math.sin(i * .9 + f * 1.57) * .5 + Math.sin(i * .37 - f * 1.57) * .5, h = (1 - u * u) * 52 * (.74 + .26 * s) + 6 * (i % 5 === f % 5 ? 1 : 0); for (let j = 0; j < h; j++) { const v = j / h + u * .5 + (B4[(j & 3) * 4 + (i & 3)] / 16 - .5) * .24; punto(x, T[v < .26 ? 3 : v < .52 ? 2 : v < .8 ? 1 : 0], f * 60 + i, 66 - j); } } return c; });
/** Ficha redonda de tiro */
export const ficha = (P, col, on, S = 24) => guarda(`o|${P.join('')}|${col}|${on}|${S}`, () => {
  const [c, x] = lz(S, S + 3), q = hx(col), bg = on ? q : [44, 34, 84], a = mz(bg, [255, 255, 255], on ? .5 : .2), b = mz(bg, [18, 12, 42], .5), r0 = S / 2 - .5, D = (i, j) => Math.hypot(i - r0, j - r0);
  for (let j = 0; j < S + 3; j++) for (let i = 0; i < S; i++) { const r = D(i, j), r2 = D(i, j - 3); if (r <= r0 + .3) punto(x, r > r0 - .9 ? INK : r > r0 - 2.6 ? (i + j < S ? (on ? '#ffffff' : '#ffe9a0') : (on ? '#fff0b0' : '#c8862c')) : r > r0 - 3.6 ? INK : i + j < S * .72 ? a : i + j > S * 1.3 ? b : bg, i, j); else if (r2 <= r0 + .3) punto(x, r2 > r0 - .9 ? INK : '#8a4a1c', i, j); }
  const o = Math.round((S - 9) / 2); P.forEach((f, y) => [...f].forEach((s, i) => { if (s !== '.') { punto(x, INK, o + i, o + y + 1); } })); P.forEach((f, y) => [...f].forEach((s, i) => { if (s !== '.') punto(x, on ? INK : q, o + i, o + y); })); return c;
});
/** Cinta de tela para los rótulos */
export const cinta = (W, H, col) => guarda(`n|${W}|${H}|${col}`, () => {
  const [c, x] = lz(W + 28, H + 6), q = hx(col), a = mz(q, [255, 255, 255], .3), b = mz(q, [18, 12, 42], .38), b2 = mz(q, [18, 12, 42], .62);
  for (const s of [0, 1]) for (let i = 0; i < 20; i++) { const X = s ? W + 27 - i : i, n = i < 7 ? Math.abs(0) : 0, k = Math.max(0, 6 - i), m = H / 2 + 5; for (let j = 5; j < H + 5; j++) { if (Math.abs(j - m) < k - n) continue; const e = j === 5 || j === H + 4 || Math.abs(j - m) < k + 1; punto(x, e ? INK : j < 8 ? b : b2, X, j); } }
  for (let i = 0; i < W; i++) for (let j = 0; j < H; j++) { const e = i === 0 || i === W - 1 || j === 0 || j === H - 1; punto(x, e ? INK : j === 1 ? a : j === 2 || j === H - 3 ? '#fff2c0' : j === H - 2 ? b : ((i + j) % 8 < 4 && j > 3 && j < H - 4) ? q : mz(q, b, .22), 14 + i, j); } return c;
});
export const corazon = (on) => guarda(`h|${on}`, () => { const [c, x] = lz(13, 12), F = ['..11...11..', '.1221.1221.', '122222222 1'.replace(' ', '2'), '12322222221', '12222222221', '.122222221.', '..1222221..', '...12221...', '....121....', '.....1.....']; F.forEach((f, j) => [...f].forEach((s, i) => { if (s !== '.') punto(x, s === '1' ? INK : s === '3' ? (on ? '#ffffff' : '#6a5c94') : (on ? (j < 4 ? '#ff6a78' : '#e02c50') : '#3a2f66'), i + 1, j + 1); })); return c; });
/** Barra de vida de los jefes, con remates del elemento */
export const barraJefe = (el, W = 210) => guarda(`j|${el}|${W}`, () => {
  const H = 26, [c, x] = lz(W, H), P = paleta(el), m = MO[el] || MO.agua, G = ['#fff2b0', '#f6c23c', '#b06a1c']; for (let i = 0; i < W; i++) for (let j = 6; j < 22; j++) { const a = Math.min(i, W - 1 - i), b = Math.min(j - 6, 21 - j), r = a + b < 3 ? -1 : Math.min(a, b); if (r < 0) continue; if (r < 1) punto(x, INK, i, j); else if (r < 3) punto(x, r === 1 ? (j < 12 ? G[0] : G[1]) : G[2], i, j); else if (r < 4) punto(x, INK, i, j); }
  for (let k = 0; k < 3; k++) { const X = [2, W / 2 - 6 | 0, W - 14][k]; for (let j = 0; j < 8; j++) for (let i = 0; i < 12; i++) { const s = m[j][i]; if (s !== '.') { punto(x, INK, X + i - 1, j + (k === 1 ? 0 : 1), 3, 2); } } for (let j = 0; j < 8; j++) for (let i = 0; i < 12; i++) { const s = m[j][i]; if (s !== '.') punto(x, s === '1' ? P.l : s === '2' ? P.a : P.c, X + i, j + (k === 1 ? 0 : 1)); } } return c;
});
/** Baldosa de fondo con el dibujo de la nación */
export const baldosa = (el) => guarda(`b|${el}`, () => { const [c, x] = lz(32, 32), P = paleta(el), m = MO[el] || MO.agua; for (let j = 0; j < 32; j++) for (let i = 0; i < 32; i++) punto(x, B4[(j & 3) * 4 + (i & 3)] < ((i + j) % 32) * .5 ? P.c : mz(P.c, P.s, .55), i, j); for (const [a, b] of [[2, 3], [18, 19]]) m.forEach((f, j) => [...f].forEach((s, i) => { if (s !== '.') punto(x, s === '1' ? P.a : P.s, (a + i) % 32, (b + j) % 32); })); return c; });
/** Rayas de velocidad del corte del súper */
export const rayas = (col) => guarda(`y|${col}`, () => { const [c, x] = lz(128, 48), q = hx(col), a = mz(q, [255, 255, 255], .45), b = mz(q, [30, 10, 60], .45); punto(x, q, 0, 0, 128, 48); for (let j = 0; j < 48; j += 1) { const n = (j * 37) % 11; if (n < 3) punto(x, a, (j * 53) % 90, j, 38 + n * 12, 1); else if (n > 7) punto(x, b, (j * 29) % 100, j, 60, 1); } return c; });
export const listas = Promise.all(['900 24px "PistaXL"', '400 20px "Jersey 10"', '400 20px "Pista"'].map((f) => document.fonts.load(f, 'AÑ1'))).then(() => K.clear()).catch(() => {});
