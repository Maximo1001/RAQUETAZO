// Pruebas de la historia: cada una abre con una ficha que dice qué hay que hacer, cómo se juega y cuándo se gana. Hoja de ruta para las siguientes: ficha → prueba → resultado con pista.
import { Plaza } from '../hub.js';
import { Build } from '../court.js';
import { ico } from '../data/emblemas.js';
import { pol } from './atrezo.js';
import { K as KF } from '../fx.js';
import { Cine } from './cine.js';
import { pong } from './pong.js';
import { cesta } from './cesta.js';
import { LUGAR } from './ensanche.js';
import { playerById } from '../data/players.js';
import { store } from '../store.js';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], R = Math.random, P0 = 'pelvis', PI = Math.PI;
export const coarse = () => document.documentElement.classList.contains('coarse');
export const tecla = (k) => `<kbd>${k}</kbd>`;

/** Barrer las hojas: ponerse debajo a tiempo y barrer justo antes de que toquen el suelo. Es lo mismo que colocarse para una bola */
export const juegosH = {
  i_hojas(J) {
    if (!this.hj) this.hj = [0, 1, 2].map(() => {
      const b = new Build(); b.plate(P0, [[0, .34], [.10, .16], [.30, .20], [.20, .02], [.26, -.16], [.08, -.12], [0, -.34], [-.08, -.12], [-.26, -.16], [-.20, .02], [-.30, .20], [-.10, .16]], .05, '#e8402c', { k: 4 });
      const r = new Build(); r.lathe(P0, [0, .05, 0], [[0, 1.18], [.05, 1.18], [.05, 1.02], [0, 1.02]], '#ffd24a', { k: 4, sides: 26, cap0: 0, cap1: 0 }); const q = new Build(); q.lathe(P0, [0, .06, 0], [[0, 1], [.03, 1], [.03, .9], [0, .9]], '#fff6e4', { k: 4, sides: 26, cap0: 0, cap1: 0 });
      const o = { m: b.mesh(this.wm), a: r.mesh(this.wm), c: q.mesh(this.wm), on: 0 }; for (const m of [o.m, o.a, o.c]) { m.frustumCulled = false; m.visible = false; this.own_(m.geometry); this.g.add(m); } return o;
    });
    J.n = 0; J.ok = 0; J.w = 1.0; J.k0 = J.k1 = 0; J.cb('go', J);
  },
  j_hojas(dt, J) {
    const P = this.pos, H = this.hj, fin = (k) => { H.forEach((h) => { h.on = 0; h.m.visible = h.a.visible = h.c.visible = false; }); this.jg = null; J.cb(k, J); };
    J.w -= dt; if (J.w < 0 && J.n < J.T) { const h = H.find((q) => !q.on && !q.fuera); if (h) { let x, z, i = 0; do { const a = R() * 6.28, r = .4 + R() * 1.7; [x, z] = this.block(J.c[0] + Math.sin(a) * r, J.c[1] + Math.cos(a) * r, .5); } while (i++ < 12 && (Math.hypot(x - P.x, z - P.z) < 1.2 || H.some((q) => q.on && Math.hypot(q.x - x, q.z - z) < 1.9))); const v = J.n / J.T; Object.assign(h, { on: 1, x, z, t: 0, D: 2.5 - v * .8, f: R() * 6 }); J.n++; J.w = 1.75 - v * .65; } }
    let cerca = null; for (const h of H) {
      if (h.fuera) { h.fuera -= dt; h.m.position.x += h.vx * dt; h.m.position.z += h.vz * dt; h.m.position.y += (h.fuera - .35) * 7 * dt; h.m.rotation.y += dt * 14; if (h.fuera <= 0) { h.fuera = 0; h.m.visible = false; } continue; } if (!h.on) continue;
      h.t += dt; const u = h.t / h.D, y = Math.max(.12, 7.5 * (1 - u)); h.m.visible = h.a.visible = h.c.visible = true; h.m.position.set(h.x + Math.sin(h.t * 3.4 + h.f) * .5 * (1 - u), y, h.z + Math.cos(h.t * 2.6 + h.f) * .3 * (1 - u)); h.m.rotation.set(Math.sin(h.t * 4) * .8 + 1.2, h.t * 2, Math.cos(h.t * 3) * .7); h.a.position.set(h.x, 0, h.z); h.c.position.set(h.x, 0, h.z); h.c.scale.set(1 + (1 - u) * 1.9, 1, 1 + (1 - u) * 1.9);
      const d = Math.hypot(P.x - h.x, P.z - h.z); if (d < 1.5 && (!cerca || h.t / h.D > cerca.t / cerca.D)) cerca = h;
      if (u > 1.06) { h.on = 0; h.m.visible = h.a.visible = h.c.visible = false; this.F.dust(h.x, h.z, 6, [.7, .5, .4], .6); J.mal = (J.mal || 0) + 1; J.cb('mal', J); if (J.mal > J.T - J.G) return fin('fin'); }
    }
    J.ya = cerca && cerca.t / cerca.D > .74; J.cb('t', J);
    if (J.pul) { J.pul = 0; const s = this.me.s, f = P.face; s.swing = { kind: 'fh', shot: 'slice', anim: 'slice', tc: s.now + .12, c: { x: P.x + Math.cos(f) * .75 - Math.sin(f) * .4, y: .45, z: P.z - Math.sin(f) * .75 - Math.cos(f) * .4 }, h: 1 }; J.fs = .6; J.cb('barre', J); if (cerca) { if (J.ya) { const h = cerca; h.on = 0; h.a.visible = h.c.visible = false; h.fuera = .7; const a = f + (R() - .5); h.vx = -Math.sin(a) * 7; h.vz = -Math.cos(a) * 7; J.ok++; this.F.sparks(h.x, .5, h.z, 14, [1, .8, .3], 5, 0, .5, 0, 6, .05, .6); for (let i = 0; i < 5; i++) this.F.put(KF.cuadro, h.x, .3, h.z, h.vx * R(), 1 + R() * 2, h.vz * R(), .08, .7, [.9, .3, .2], 3, 0, .4); J.cb('bien', J); } else J.cb('pronto', J); } }
    if (J.fs) { J.fs -= dt; if (J.fs <= 0) { J.fs = 0; this.me.s.swing = null; } }
    if (J.ok >= J.G) return fin('gana'); if (J.n >= J.T && !H.some((h) => h.on)) return fin('fin');
  }
};
Object.assign(Plaza.prototype, juegosH);

/** Rivales de la Mesa Coja, de más fácil a más difícil: [quién, nivel, lo que dice] */
export const MESA = [['butacon', 0, 'Yo juego sentado. No es una ventaja, es una *filosofía.*'], ['rumi', 1, 'Aviso: soy malísima perdiendo. Y peor *ganando.*'], ['currito', 1, 'La pelotita, maestro, se torea. No se *golpea.*'], ['minuta', 2, 'Quince segundos entre punto y punto. Los *cuento.*'], ['yoru', 3, 'No mires la bola. Mira mi *codo.* …No, no lo mires.'], ['samovar', 4, 'Aprendí esto en el ejército. O en un crucero. El té se enfría: *saque.*']];
/** Partidos de las Canchas: [clave, nombre, tu equipo, rivales, nivel] */
export const CALLE = [['uno', 'Uno contra uno', ['maximo'], ['candado'], 0, 'Candado'], ['dos', 'Dos contra dos', ['maximo', 'rumi'], ['currito', 'espina'], 1, 'Currito y Espina'], ['tres', 'Tres contra tres', ['maximo', 'rumi', 'butacon'], ['yoru', 'melisa', 'polo'], 2, 'Yoru, Melisa y Polo'], ['final', 'La final de la calle', ['maximo', 'rumi', 'baobab'], ['cometa', 'kagura', 'trufo'], 3, 'Cometa, Kagura y Trufo']];
export const pruebasUI = {
  hCancha() {
    const h = store.d.hist, g = h.calle || (h.calle = []), T = tecla; const mov = coarse(), d = this.dialog(`<div class="secr hfic mesa"><h2>Las Canchas</h2><p>Baloncesto de calle a 11 puntos. Dos dentro del arco, tres desde fuera. Quien encaja, saca.</p><div class="mrv cal">${CALLE.map(([k, n, eq, ri, nv, t], i) => `<button data-i="${i}" ${i <= g.length ? '' : 'disabled'} class="${g.includes(k) ? 'ok' : ''}"><div>${ri.map((q) => `<img src="${this.img[q]}" alt="">`).join('')}</div><b>${n}</b><span>${g.includes(k) ? 'Ganado' : i <= g.length ? `Contra ${t}` : 'Bloqueado'}</span></button>`).join('')}</div><ul><li>${mov ? 'Tirar' : T('J')}: mantén y suelta con la barra en verde. Cerca del aro y corriendo, haces un mate.</li><li>${mov ? 'Pasar' : T('K')}: pasa a quien esté en la dirección que marcas.</li><li>Sin la bola, ${mov ? 'los mismos botones' : `${T('J')} salta a taponar y ${T('K')} intenta robar`}. ${mov ? 'Regate' : T('Mayús')} da un acelerón en ataque y en defensa.</li></ul><div class="row"><button class="btn" id="ok">Luego vuelvo</button></div></div>`); $('#ok', d).onclick = () => this.close(); $$('[data-i]', d).forEach((b) => { b.onclick = () => { this.close(); this.hCesta(CALLE[+b.dataset.i]); }; });
  },
  hCesta([k, n, eq, ri, nv]) {
    const C = pol(...LUGAR.canchas), ang = LUGAR.canchas[0] * PI / 180 + PI; this.hMini(async (c) => {
      c.despeja(...C, 11); c.vacia(); const co = Math.cos(ang), si = Math.sin(ang), W = (x, z) => [C[0] + x * co + z * si, C[1] - x * si + z * co]; await Promise.all([...eq.map((id, i) => c.entra(id, ...W(-1.6 - (i % 2) * .8, (i - (eq.length - 1) / 2) * 1.7), ang - PI / 2)), ...ri.map((id, i) => c.entra(id, ...W(1.6 + (i % 2) * .8, (i - (ri.length - 1) / 2) * 1.7), ang + PI / 2))]); c.toca('epica'); { const [px, pz] = W(-.4, 6.4), [lx, lz] = W(.3, -.4); c.plano({ p: [px, 1.7, pz], l: [lx, 1.5, lz], f: 46, orb: 3 }); } await c.di(ri[0], { candado: 'A once. Sin *empujar.* Bueno. Empujando poco.', currito: 'Aquí la bola es más grande. El *arte*, el mismo.', yoru: 'Tres contra tres. No *parpadees.*', cometa: 'No me acordaba de jugar al tenis. Pero a esto, *sí.*' }[ri[0]] || 'Vamos.', { g: 'jarras' }); const r = await cesta(c, { C, ang, eq: [eq, ri], nivel: nv, ui: this }); if (r.sal) return r; c.g('maximo', r.gana ? 'celebra' : 'suspira', 2); await c.espera(.5); return r;
    }, (r) => { if (r.sal) { this.hplanJ = null; return; } const h = store.d.hist, g = h.calle || (h.calle = []); let ex = ''; if (r.gana && !g.includes(k)) { g.push(k); const m = 30 + nv * 20; h.cor += m; ex = `<p>+${m} coronas</p>`; if (g.length === CALLE.length) { h.pe += 1; ex += '<p>Campeón de la calle: un punto de mejora.</p>'; } store.save(); } this.hPinta(); const d = this.dialog(`<div class="secr"><h2>${r.gana ? '¡Ganas' : 'Pierdes'} ${r.pts[0]} a ${r.pts[1]}${r.gana ? '!' : ''}</h2>${ex}<div class="row"><button class="btn main" id="ag">Otro partido</button><button class="btn" id="ok">Seguir</button></div></div>`); $('#ok', d).onclick = () => { this.close(); if (this.hplanJ) this.hplanJ(); }; $('#ag', d).onclick = () => { this.close(); this.hCancha(); }; });
  },
  /** Lanza un minijuego dentro de una escena: prepara el sitio, juega y devuelve el resultado */
  async hMini(fn, f) { const Z = this.game.view.pz; if (Z.cine || this.jue) return; if (this.act) this.act.hidden = true; const c = new Cine(this, Z, (k) => (k ? this.hMus().toca(k) : this.hMus().calla())); let r = null; await c.rueda(async (q) => { document.body.classList.add('enmini'); try { r = await fn(q); } finally { document.body.classList.remove('enmini'); } }); store.save(); if (this.hist && f) f(r || { sal: 1 }); },
  hMesa() {
    const h = store.d.hist, g = h.mesa || (h.mesa = []), n = MESA.map(([id, nv, t], i) => ({ id, nv, t, i, ok: g.includes(id), ab: i <= g.length })), mov = coarse(); const d = this.dialog(`<div class="secr hfic mesa"><h2>La Mesa Coja</h2><p>Ping-pong bajo la parra. Partidos a 7 puntos. Gana a uno y se apunta el siguiente.</p><div class="mrv">${n.map((q) => `<button data-i="${q.i}" ${q.ab ? '' : 'disabled'} class="${q.ok ? 'ok' : ''}"><img src="${this.img[q.id]}" alt=""><b>${q.ab ? playerById(q.id).name : '???'}</b><span>${q.ok ? 'Ganado' : q.ab ? ['Fácil', 'Normal', 'Difícil', 'Muy difícil', 'Leyenda'][q.nv] : 'Bloqueado'}</span></button>`).join('')}</div><ul><li>Mantén un golpe para cargarlo y apunta con la dirección mientras cargas. El círculo amarillo marca adónde irá la bola.</li><li>Si el círculo parpadea, te has pasado: la bola se irá fuera.</li><li>Cada efecto bota distinto: liftado salta, cortado se frena, dejada muere cerca de la red.</li><li>Al llenar la barra, ${mov ? 'toca Concentración' : `pulsa ${tecla('Espacio')}`}: el tiempo se frena y tu golpe sale imparable.</li></ul><div class="row"><button class="btn" id="ok">Luego vuelvo</button></div></div>`); $('#ok', d).onclick = () => this.close(); $$('[data-i]', d).forEach((b) => { b.onclick = () => { this.close(); this.hPong(n[+b.dataset.i]); }; });
  },
  hPong({ id, nv, t }) {
    const [x, z] = pol(...LUGAR.mesas), an = LUGAR.mesas[0] * PI / 180 + PI, C = [x + Math.sin(an) * .4, z + Math.cos(an) * .4], ang = an + PI / 2; this.hMini(async (c) => {
      const f = [-Math.sin(ang), -Math.cos(ang)]; c.despeja(...C, 9); c.vacia(); await c.entra('maximo', C[0] - f[0] * 2.6, C[1] - f[1] * 2.6, ang); await c.entra(id, C[0] + f[0] * 2.6, C[1] + f[1] * 2.6, ang + PI); c.toca('penalta'); c.plano({ cara: id, lado: 14, d: 2.2, f: 30 }); await c.di(id, t, { g: 'jarras', e: 2 }); const r = await pong(c, { C, ang, rival: id, nivel: nv, ui: this }); if (r.sal) return r; c.plano({ dos: ['maximo', id], lado: 1, d: 3.6, alt: .3 }); c.g(r.gana ? 'maximo' : id, 'celebra', 2); if (r.gana) await c.di(id, id === 'rumi' ? 'Me has *ganado.* A mí. …Repetimos. Ahora. *Sin besos.*' : id === 'butacon' ? 'Bien jugado. Me voy a *tumbar.* Es como sentarse, pero en serio.' : id === 'minuta' ? 'Anotado. Con tinta. Me *duele* la tinta.' : id === 'samovar' ? 'Magnífico. Hacía cuarenta años que no se me enfriaba un *té.*' : 'Buen partido. La próxima *no* te aviso.', { g: 'reverencia2' }); else await c.di(id, id === 'rumi' ? '¡GANÉ! Ven aquí, que te doy el *premio de consolación.*' : 'Otra vez será. La mesa no se *mueve.* Bueno. Un poco.', { g: 'encoge', e: 2 }); return r;
    }, (r) => { if (r.sal) { this.hplanJ = null; return; } const h = store.d.hist, g = h.mesa || (h.mesa = []); let ex = ''; if (r.gana && !g.includes(id)) { g.push(id); const n = 20 + nv * 15; h.cor += n; ex = `<p>+${n} coronas</p>`; if (g.length === MESA.length) { h.cor += 100; h.pe += 1; ex += '<p>Has ganado a toda la Mesa Coja: +100 coronas y un punto de mejora.</p>'; } store.save(); } this.hPinta(); const d = this.dialog(`<div class="secr"><h2>${r.gana ? '¡Ganas' : 'Pierdes'} ${r.pts[0]} a ${r.pts[1]}${r.gana ? '!' : ''}</h2>${ex}<div class="row"><button class="btn main" id="ag">Otra partida</button><button class="btn" id="ok">Seguir</button></div></div>`); $('#ok', d).onclick = () => { this.close(); if (this.hplanJ) this.hplanJ(); }; $('#ag', d).onclick = () => { this.close(); this.hMesa(); }; });
  },
  /** Ficha previa de cualquier prueba: qué hay que hacer, cómo se juega y qué se gana */
  hGuia({ t, ic = 'encargo', que, como, meta, premio, no = 'Luego vuelvo', si = 'Empezar' }, f) {
    const d = this.dialog(`<div class="secr hfic"><i>${ico(ic)}</i><h2>${t}</h2><p>${que}</p><ul>${como.map((q) => `<li>${q}</li>`).join('')}</ul><p class="dmt"><b>Objetivo</b> ${meta}</p>${premio ? `<p class="dmt"><b>Premio</b> ${premio}</p>` : ''}<div class="row"><button class="btn main" id="ag">${si}</button><button class="btn" id="ok">${no}</button></div></div>`);
    $('#ok', d).onclick = () => { this.close(); this.audio.ui('back'); }; $('#ag', d).onclick = () => { this.close(); this.audio.ui('ok'); f(); }; $('#ag', d).focus();
  },
  hEntrena() {
    const Z = this.game.view.pz; if (this.jue || Z.cine) return; const mov = coarse();
    this.hGuia({ t: 'Barrer es entrenar', ic: 'h_bota', que: 'Caen hojas del árbol rojo. Baobab quiere que barras cada una justo antes de que toque el suelo. Es lo mismo que llegar a una bola: primero te colocas y luego pegas.', como: [`Corre al círculo amarillo del suelo: ahí va a caer la hoja (${mov ? 'arrastra a la izquierda' : tecla('W') + tecla('A') + tecla('S') + tecla('D')}).`, `Cuando el aro blanco se cierre sobre el amarillo, barre (${mov ? 'toca el botón Barrer' : tecla('Espacio')}).`], meta: 'barre 8 hojas de 12.', premio: 'un punto de mejora y coronas.' }, () => this.hHojas());
  },
  hHojas() {
    const Z = this.game.view.pz, e = document.createElement('div'), A = this.audio; e.id = 'hunt'; $('.plz').append(e); this.jue = 'hojas'; if (this.act) this.act.hidden = true; $$('.obj,.phint,.flob', this.el).forEach((q) => { q.style.visibility = 'hidden'; }); Z.set('walk'); const [cx, cz] = pol(134, 31.9); Z.pos.face = 134 * PI / 180 + PI; if (Z.oj) { Z.oj.y = 134 * PI / 180 + PI; } Z.pos.x = cx; Z.pos.z = cz; Z.pos.vx = Z.pos.vz = 0; let J = null, av = '', at = 0;
    const pega = () => { if (J) J.pul = 1; }, te = (ev) => { if (['Space', 'KeyE', 'KeyJ', 'KeyK', 'Enter'].includes(ev.code)) { ev.preventDefault(); ev.stopPropagation(); if (!ev.repeat) pega(); } }; addEventListener('keydown', te, true); const bt = document.createElement('button'); bt.className = 'btn main hbar'; bt.textContent = 'Barrer'; bt.onpointerdown = (ev) => { ev.preventDefault(); ev.stopPropagation(); pega(); }; if (coarse()) $('.plz').append(bt);
    const fin = () => { this.jue = 0; Z.jg = null; Z.finJuego(); if (Z.me) Z.me.s.swing = null; e.remove(); bt.remove(); removeEventListener('keydown', te, true); $$('.obj,.phint,.flob', this.el).forEach((q) => { q.style.visibility = ''; }); };
    Z.juego('hojas', (k, j) => { J = j; if (!e.isConnected) { fin(); return; } if (k === 'gana') { fin(); A.sting('match'); this.hEscena('baobab2', () => this.hMision('baobab')); return; } if (k === 'fin' || k === 'fuera') { fin(); if (k === 'fuera') return; A.ui('back'); const d = this.dialog(`<div class="secr"><h2>Has barrido ${j.ok}</h2><p>Hacen falta 8. Truco: no persigas la hoja, corre a donde va a caer y espera al aro blanco.</p><div class="row"><button class="btn main" id="ag">Otra vez</button><button class="btn" id="ok">Luego vuelvo</button></div></div>`); $('#ok', d).onclick = () => { this.close(); if (this.hplanJ) this.hplanJ(); }; $('#ag', d).onclick = () => { this.close(); this.hHojas(); }; return; }
      if (k === 'bien') { A.ring(Math.min(6, j.ok)); av = '¡Bien!'; at = Z.t + .7; } else if (k === 'mal') { A.bounce('grass', 4); av = 'Se ha escapado'; at = Z.t + .9; } else if (k === 'pronto') { av = 'Demasiado pronto'; at = Z.t + .8; } else if (k === 'barre') A.play('swM', .5, 1.2);
      const tx = Z.t < at ? av : j.ya ? '¡Barre!' : 'Al círculo amarillo'; const s = `<b>${j.ok}<small>/8</small></b><span>${tx}</span>`; if (e._s !== s) { e._s = s; e.innerHTML = s; } }, { T: 12, G: 8, c: [cx, cz], alta: 1 });
  }
};
