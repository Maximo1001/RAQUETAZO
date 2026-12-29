// Menús con el mismo dibujo que el marcador: marcos, vigas, tela y títulos con las letras del logo.
import { letras, rotulo, TONO, INK, pendon, listas } from './hudpx.js';
import { playerById } from './data/players.js';
const lz = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }, G = ['#fff2b0', '#f6c23c', '#b06a1c'];
const pon = (n, w, h, f) => { const [c, x] = lz(w, h); f((k, i, j, a = 1, b = 1) => { x.fillStyle = k; x.fillRect(i, j, a, b); }); document.documentElement.style.setProperty(n, `url(${c.toDataURL()})`); };
/** Marco de 21 px partido en 7: esquinas con remache y filo de oro o de otro metal */
const marco = (n, T, joya) => pon(n, 21, 21, (p) => {
  for (let j = 0; j < 21; j++) for (let i = 0; i < 21; i++) { const a = Math.min(i, 20 - i), b = Math.min(j, 20 - j), r = a + b < 2 ? -1 : Math.min(a, b); if (r < 0 || r > 4) continue; p(r === 0 || r === 4 ? INK : r === 1 ? (i + j < 20 ? T[0] : T[1]) : r === 2 ? T[1] : T[2], i, j); }
  for (const i of [0, 14]) for (const j of [0, 14]) { p(INK, i + 1, j, 5, 7); p(INK, i, j + 1, 7, 5); p(T[1], i + 1, j + 1, 5, 5); p(T[0], i + 1, j + 1, 4, 1); p(T[0], i + 1, j + 1, 1, 4); p(T[2], i + 2, j + 5, 4, 1); p(T[2], i + 5, j + 2, 1, 4); p(INK, i + 2, j + 2, 3, 3); p(joya, i + 3, j + 3); }
});
export function pinta() {
  marco('--mko', G, '#ff6a5a'); marco('--mkv', ['#a994ff', '#6350c4', '#3a2c82'], '#ffd23a'); marco('--mkh', ['#fffce0', '#ffe14a', '#ff9420'], '#ffffff');
  // Bola de tenis
  const B = ['..11111..', '.1233341.', '123344331', '133433331', '134333331', '143333351', '133333551', '.1335551.', '..11111..'], KB = { 1: INK, 2: '#ffffff', 3: '#dcf72e', 4: '#fffde0', 5: '#a9c414' };
  pon('--bpx', 9, 9, (p) => B.forEach((f, j) => [...f].forEach((s, i) => { if (s !== '.') p(KB[s], i, j); })));
  // Viga dorada con clavos
  pon('--viga', 24, 7, (p) => { p(INK, 0, 0, 24, 7); p(G[1], 0, 1, 24, 5); p(G[0], 0, 1, 24, 1); p(G[2], 0, 5, 24, 1); p(G[2], 10, 1, 4, 5); p(G[0], 11, 2, 2, 2); p(INK, 9, 1, 1, 5); p(INK, 14, 1, 1, 5); });
  // Tela de fondo: rayas en diagonal, trama y raquetas tejidas
  pon('--tela', 64, 64, (p) => {
    const A = '#2a1f5c', C = '#30246a', D = '#3a2d7a'; p(A, 0, 0, 64, 64); for (let j = 0; j < 64; j++) for (let i = 0; i < 64; i++) { const v = (i + j) % 32; if (v < 16) p(C, i, j); if ((v === 0 || v === 16) && (i & 1)) p(D, i, j); }
    const r = (X, Y) => { for (let j = -7; j < 8; j++) for (let i = -6; i < 7; i++) { const d = Math.hypot(i / 5.4, j / 6.6); if (d <= 1.02 && (d > .78 || (i % 2 === 0 && j % 2 === 0))) p(D, X + i, Y + j); } p(D, X - 1, Y + 7, 3, 2); p(D, X, Y + 9, 1, 6); p(D, X - 1, Y + 11, 3, 4); }; r(16, 14);
    for (let j = -3; j < 4; j++) for (let i = -3; i < 4; i++) { const d = Math.hypot(i, j); if (d < 3.5 && Math.abs(i * .8 + j * .8 - 1.4) > .9) p(D, 48 + i, 48 + j); }
  });
  // Pespunte para separar
  pon('--punt', 8, 3, (p) => { p(INK, 0, 0, 6, 3); p('#8f7ae0', 1, 1, 4, 1); });
}
const TT = (e) => e.classList.contains('bad') ? TONO.bad : TONO.gold, u = () => innerHeight <= 480 || innerWidth <= 560 ? 2 : 3;
const corta = (t, n) => { const L = []; let a = ''; for (const w of t.split(/\s+/)) { if (a && (a + ' ' + w).length > n) { L.push(a); a = w; } else a = a ? a + ' ' + w : w; } if (a) L.push(a); return L; };
/** Cambia el texto de un título por letras dibujadas. h: alto de letra en píxeles; n: letras por línea */
export function titulo(e, h, n = 99, t) {
  if (e.dataset.px || e.querySelector('img.px')) return; const s = [...e.children].filter((c) => !/^(BR|WBR|I)$/.test(c.tagName)), tx = [...e.childNodes].filter((c) => c.nodeType === 3 || c.tagName === 'BR').map((c) => c.nodeType === 3 ? c.data : ' ').join('').replace(/\u00ad/g, '').replace(/\s+/g, ' ').trim(); if (!tx) return;
  e.dataset.px = 1; const mv = u() < 3; if (mv) h = innerWidth <= 560 ? Math.min(h > 24 ? 22 : 13, h) : Math.min(h > 24 ? 20 : 14, h); let li = corta(tx, n); const aw = e.isConnected ? Math.min(e.clientWidth || 1e4, e.parentElement.clientWidth || 1e4) / u() : 1e4, mide = (k) => Math.max(...li.map((q) => rotulo(q.toUpperCase(), { h: k, t: t || TT(e) }).w)); const h0 = h; while (h > 11 && mide(h) > aw) h--; if (mide(h) > aw && li.length < 2 && tx.includes(' ')) { li = corta(tx, Math.ceil(tx.length / 2) + 2); h = Math.min(h0, 13); while (h > 9 && mide(h) > aw) h--; }
  const L = li.map((q) => letras(q.toUpperCase(), { h, t: t || TT(e) })).join(''); e.setAttribute('aria-label', tx); for (const c of [...e.childNodes]) if (!s.includes(c)) c.remove(); const b = document.createElement('span'); b.className = 'tpx'; b.innerHTML = L; const em = s.find((c) => c.classList.contains('emb')); if (em) em.after(b); else e.prepend(b);
}
const RE = [
  ['.slamhero h1,.hpor h1', 26, 13], ['.res h1.big,.champ h1', 34, 14], ['.rew h1', 22, 14], ['.rd h1,.rh h1', 17, 16], ['.vi h1', 15, 20], ['.det h1', 13, 18], ['.pick .top h1', 15], ['.top h1,.htop h1,#modal>div>h1:not(.pxt)', 17, 24], ['.secr h2,.secr h1', 15, 20], ['#modal>div>h2:first-child', 14, 24], ['.tk1 .tn h2', 12, 20], ['.hpan h1', 22, 18], ['.jfs h1', 19, 20], ['.mg1 b', 15, 99, 'cal'], ['.side .nm', 13, 13], ['.lp b', 22, 12], ['#car b', 17, 26], ['.tcap b', 34, 16], ['#telon .tt b', 28, 18],
];
export function viste(r) { if (!r.querySelectorAll) return; for (const [s, h, n, t] of RE) { const L = r.matches && r.matches(s) ? [r] : r.querySelectorAll(s); for (const e of L) titulo(e, h, n, t && TONO[t]); } const m = r.matches && r.matches('.pme') ? r : r.querySelector('.pme'); if (m && !m.querySelector('.pdn')) ficha(m); }
/** El personaje de la plaza, con el pendón de su nación */
function ficha(m) { const d = m.dataset.m ? playerById(window.GST && GST.store.d.last.me) : playerById('maximo'), P = pendon((d && d.el) || 'hielo', 0, 92, 31); m.insertAdjacentHTML('afterbegin', `<i class="pdn"><img class="px" alt="" src="${P.u}" style="--w:${P.w};--h:${P.h}"></i>`); }
export function menus() { pinta(); const o = new MutationObserver((M) => { for (const q of M) for (const n of q.addedNodes) if (n.nodeType === 1 && !n.dataset.px && !n.closest('#hud,#touch')) viste(n); }); listas.then(() => { viste(document.body); o.observe(document.body, { childList: true, subtree: true }); }); }
