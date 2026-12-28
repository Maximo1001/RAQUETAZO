// Lo propio del capítulo cuatro: el cuadro de las eliminatorias, la ronda de los guardias del castillo, el cristal que avanza por Andaluna y las despedidas.
import * as THREE from 'three';
import { store } from '../store.js';
import { playerById } from '../data/players.js';
import { Avatar } from '../avatar.js';
import { loadChars } from '../chars.js';
import { Build } from '../court.js';
import { vivid } from '../hud.js';
import { rng } from '../sculpt.js';
import { cristalG } from './cine.js';
const $ = (s, r = document) => r.querySelector(s), H = () => store.d.hist, PI = Math.PI, giro = (d) => Math.atan2(Math.sin(d), Math.cos(d));
const ADIOS = {
  yaya: ['He puesto cuatro cazos. Uno es para el largo. No me mires así: *ya lo sabíamos todos.* Tú tráelo.', 'abraza'],
  fragua: ['Dame la raqueta. Seis remiendos… No le voy a poner el séptimo. Esta noche no se va a *romper.* Se lo he dicho a ella y me ha hecho caso.', 'ofrece'],
  baobab: ['El primer día barriste ocho hojas y te enfadaste con doce. Hoy no has mirado *ninguna.* Ya puedes salir a la pista.', 'reverencia2'],
  syrra: ['Mi tela se quedó parada en una pelota en el aire. Llevo diez años sin saber cómo se termina. No te pido que ganes. Te pido que *acabe.*', 'mira_manos'],
  aldaba: ['He dado orden de abrir todas las puertas. Todas. Si esta noche sale mal, que la gente pueda *irse.* Y si sale bien, que pueda *volver.*', 'pecho']
};
/** Rondas de los guardias: por dónde pasan */
const RONDAS = [[[-4.8, 5.4], [4.8, 5.4], [4.8, 8.4], [-4.8, 8.4]], [[-5.6, 2.4], [5.6, 2.4], [5.6, -4.8], [-5.6, -4.8]], [[-9.0, 2.0], [-9.0, -5.8], [-11.0, -5.8], [-11.0, 2.0]]];
export const finalUI = {
  /** Los dieciséis: quince del ranking y el rey. Se sortea una vez y se guarda */
  hCua() {
    const h = H(); if (h.cua) return h.cua; const k = this.hRk(), F = ['maximo', 'quark', 'cuervo', 'rumi'], ord = () => Object.keys(k).sort((a, b) => k[b][0] - k[a][0] || k[b][1] - k[a][1]); const FUERA = ['kagura', 'cometa', 'pluma', 'shishi']; const corte = k[ord()[11]]; for (const id of F) if (ord().indexOf(id) > 13) k[id] = [corte[0], corte[1]];
    const L = ord().filter((i) => !F.includes(i) && !FUERA.includes(i)).slice(0, 11), r = rng(4171), s = ['maximo', 'quark', 'cuervo', L[0], 'rumi', L[1], L[2], L[3], 'vespero', L[4], L[5], L[6], L[7], L[8], L[9], L[10]], R = [s]; const gana = (a, b) => (a === 'maximo' || b === 'maximo' ? 'maximo' : [a, b].includes('vespero') ? 'vespero' : [a, b].includes('rumi') ? 'rumi' : [a, b].includes('cuervo') ? 'cuervo' : r() < 1 / (1 + Math.exp(-(playerById(a).ovr - playerById(b).ovr) / 4)) ? a : b), res = [];
    for (let i = 0; i < 3; i++) { const Q = R[i], W = [], G = []; for (let j = 0; j < Q.length; j += 2) { const w = gana(Q[j], Q[j + 1]); W.push(w); const p = 2 + Math.floor(r() * 5); G.push({ w, user: Q[j] === 'maximo', score: `7-${Math.min(6, p)}` }); } R.push(W); res.push(G); } h.cua = { r: R, x: res }; store.save(); return h.cua;
  },
  /** Cuadro en pantalla. Se ve hasta donde se ha jugado */
  hCuadro(f, t = '') {
    const c = this.hCua(), h = H(), n = Math.max(0, Math.min(3, h.jor - 8)), b = { rounds: c.r.slice(0, n + 1), results: c.x.slice(0, n) };
    const fila = (id, x) => { if (!id) return '<div class="fi no"><i></i><em>Por decidir</em></div>'; const p = playerById(id); return `<div class="fi ${x && x.w !== id ? 'cae' : x ? 'pasa' : ''} ${id === 'maximo' ? 'yo' : ''}" style="--c:${vivid(p)}"><span class="mini">${this.face(id)}</span><em>${p.short}</em>${x ? `<b>${x.score.split('-')[x.w === id ? 0 : 1]}</b>` : ''}</div>`; };
    const llave = (r, k) => { const R = b.rounds[r], x = (b.results[r] || [])[k], a = R && R[k * 2], q = R && R[k * 2 + 1], mio = R && [a, q].includes('maximo'); return `<div class="ll ${mio && r === n ? 'now' : ''} ${mio ? 'mio' : ''}" data-ll="${r}:${k}">${fila(a, x)}${fila(q, x)}</div>`; }, col = (r, d, s) => `<div class="cl r${r} ${d < 4 && s ? 'dch' : ''}">${Array.from({ length: d }, (_, i) => llave(r, i + (s ? d : 0))).join('')}</div>`;
    const d = this.dialog(`<div class="htop"><h1>Eliminatorias<small>${t} · el perdedor se queda fuera</small></h1><button class="btn main" id="ok">Seguir</button></div><div class="cuadro hcua"><svg aria-hidden="true"></svg>${col(0, 4, 0)}${col(1, 2, 0)}${col(2, 1, 0)}<div class="cl fin">${llave(3, 0)}</div>${col(2, 1, 1)}${col(1, 2, 1)}${col(0, 4, 1)}</div>`); d.classList.add('hdlg', 'ancho'); this.lineas(b, d); this.audio.play('taikoM', .6); this.audio.sting('match'); $('#ok', d).onclick = () => { this.close(); if (f) f(); }; $('#ok', d).focus({ preventScroll: true }); const C = $('.cuadro', d), w = $('.ll.now', d); if (w && C.scrollWidth > C.clientWidth) C.scrollLeft = w.offsetLeft - C.clientWidth / 2 + w.offsetWidth / 2;
  },
  /** Cristal negro que ha entrado en el campamento */
  hHielo(Z) { const L = [[5.6, 3.6, 2.4, 18], [-6.6, -5.0, 1.8, 14], [10, -8, 3.4, 22], [18, -20, 4.2, 26], [27.4, -31, 3.4, 20], [36.8, -34, 3.0, 18]], g = Z.hielo = new THREE.Group(); for (const [x, z, r, n] of L) { const m = cristalG(Z.wm, x, 0, z, r, n); m.frustumCulled = false; g.add(m); } Z.scene.add(g); },
  /** Última tarde: cinco personas con algo que decir */
  hAdios(n, id) { const h = H(); if (h.sm.despedida !== 'on' || !ADIOS[id] || h.f['a_' + id]) return false; this.hDice(n, ADIOS[id][0], () => { h.f['a_' + id] = 1; store.save(); if (Object.keys(ADIOS).every((k) => h.f['a_' + k])) this.hMision('despedida'); else { this.hPinta(1); this.hPrepara(this.game.view.pz); } }, ADIOS[id][1]); return true; },
  /** Guardias que hacen la ronda con un farol. Si pisas su luz, vuelta a la entrada */
  async hRonda() {
    const Z = this.game.view.pz; await loadChars(['guardia']); if (this.game.view.pz !== Z || this.hron) return; const G = RONDAS.map((P, i) => {
      const a = new Avatar(playerById('guardia'), {}); Z.scene.add(a.group); a.racket.visible = false; const s = { x: P[0][0], z: P[0][1], vx: 0, vz: 0, face: 0, now: 3 + i, swing: null, prep: 0, prepSide: 1, pose: 'ready', sliding: 0, ball: null, mood: null, relaxed: false, look: null, freeFace: 0 }, q = { d: playerById('guardia'), a, s, x: s.x, z: s.z, cine: 1 }; Z.hex.push(q); Z.npc.push(q);
      const b = new Build(), T = 22; for (let k = 0; k < T; k++) { const u = k / T * 2 * PI, v = (k + .72) / T * 2 * PI; b.tube('pelvis', [[Math.sin(u) * 1.5, .07, Math.cos(u) * 1.5], [Math.sin(v) * 1.5, .07, Math.cos(v) * 1.5]], .045, '#ffd24a', { k: 4, sides: 4 }); } b.lathe('pelvis', [0, .05, 0], [[0, .16], [.02, .16]], '#ffe9a0', { k: 4, sides: 8 }); const m = b.mesh(Z.wm); m.frustumCulled = false; Z.scene.add(m); const l = [s.x, 1.2, s.z, 2.6]; if (Z.luz && Z.luz.push && !(Z.luz[0] && Z.luz[0].isMesh)) Z.luz.push(l); return { P, i: 1, s, a, q, m, l, w: 0 }; });
    let l = performance.now(), pau = 1.5; const fin = () => { this.hron = null; G.forEach((g) => { g.m.removeFromParent(); g.m.geometry.dispose(); }); };
    this.hron = (z) => {
      if (z !== Z || !this.hist) return fin(); const now = performance.now(), dt = Math.min(.05, (now - l) / 1000); l = now; const quieto = Z.cine || this.busy || !this.modal.hidden; G.forEach((g) => { g.m.visible = !Z.cine; }); if (quieto) return; pau -= dt;
      for (const g of G) {
        const s = g.s; s.now += dt; if (g.w > 0) { g.w -= dt; s.vx = s.vz = 0; s.relaxed = true; } else { const T = g.P[g.i], dx = T[0] - s.x, dz = T[1] - s.z, m = Math.hypot(dx, dz), f = Math.atan2(-dx, -dz), e = giro(f - s.face); s.face += e * (1 - Math.exp(-dt * 5)); if (m < .12) { g.i = (g.i + 1) % g.P.length; g.w = .9; } else { const v = Math.abs(e) > .6 ? .5 : 1.7; s.x += dx / m * v * dt; s.z += dz / m * v * dt; s.vx = -Math.sin(s.face) * v; s.vz = -Math.cos(s.face) * v; s.relaxed = false; } }
        g.q.x = s.x; g.q.z = s.z; g.a.group.visible = true; g.a.update(dt, s); const X = s.x - Math.sin(s.face) * 2.1, Y = s.z - Math.cos(s.face) * 2.1; g.m.position.set(X, 0, Y); g.l[0] = X; g.l[2] = Y; const p = Z.pos;
        if (pau <= 0 && (Math.hypot(p.x - X, p.z - Y) < 1.45 || Math.hypot(p.x - s.x, p.z - s.z) < .95)) { pau = 1.6; this.audio.broken(false); this.game.view.shake(.2); this.cartel('¿Quién anda ahí?', 'Te ha visto el guardia. No pises el círculo de luz', '#ff7a7a', 2600); const q = p.z < -8 ? [0, -9.4] : p.z < 4 ? [0, 3.0] : [0, 10.6]; p.x = q[0]; p.z = q[1]; p.vx = p.vz = 0; Z.goal = null; Z.cut = true; }
      }
    };
  }
};
