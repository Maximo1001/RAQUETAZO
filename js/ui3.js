// Pantalla de inicio, plaza caminable, menú rápido, tablón y pantallas de carga. Se añade a la clase UI.
import { PLAYERS, ELEMENTS, SUPERS, playerById } from './data/players.js';
import { SLAMS, SURFACES, SLAM_ORDER } from './data/venues.js';
import { FORMATS } from './scoring.js';
import { store } from './store.js';
import { flag } from './flags.js';
import { vivid } from './hud.js';
import { ico } from './data/emblemas.js';
import { ZONES } from './hub.js';
import { avisos } from './ui4.js';
import { zonaDe } from './zonas.js';
import { FRASE } from './data/frases.js';
import { MODS, RETOS } from './data/modes.js';
import { look, daily, check, ACHS } from './data/rewards.js';
import { keyName } from './controls.js';
import { pick } from './util.js';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], vz = (id) => `url(${new URL(`assets/arena_${id}.png`, document.baseURI).href})`;
const stars = () => Object.values(store.d.viaje.s).reduce((a, b) => a + (b & 1) + (b >> 1 & 1) + (b >> 2 & 1), 0), coarse = () => document.documentElement.classList.contains('coarse');
export const TIPS = ['Mantén pulsado el tiro antes de que llegue la bola: sale cargado y pesa más.', 'La dirección que pulsas al golpear abre el ángulo. Arriba alarga, abajo acorta.', 'El cortado bota bajo. Contra rivales altos es veneno.', 'Una dejada con el rival en el fondo vale por dos carreras.', 'Si te da por subir a la red, sube después de un buen golpe, no antes.', 'Atravesar un aro llena la barra de súper más deprisa.', 'Cuando salga la estrella en el suelo, corre: toca rematar.', 'El acelerón gasta cargas y se recuperan solas. Guarda una para defender.', 'Un súper se puede devolver. Si le das justo a tiempo, vuelve el doble de enfadado.', 'Cada pista tiene zonas vivas. Bota ahí dentro y verás.', 'El globo no es de cobardes. Es de listos con prisa.', 'Las copas van por llaves: dieciséis entran y quien pierde se va a casa.', 'En la plaza puedes hablar con cualquiera y retarlo allí mismo.', 'Cada personaje sube de maestría jugando y desbloquea trajes.'];
const M = (id) => store.d.settings.keys[id];
export const plaza = {
  // ---- Carga ----
  /** Sin partido: portada de carga. Con partido: cartel con los dos jugadores, la arena y un consejo */
  loading(v, cfg) {
    const e = $('#load'); e.classList.remove('cg'); e.classList.toggle('off', !v); if (!v) return; this.title = false; const c = cfg || null;
    if (c && !c.arc) { const a = playerById(c.me), b = playerById(c.rival), s = SLAMS[c.venue], card = (p, r) => `<div class="lp ${r ? 'r' : ''}" style="--c:${vivid(p)}"><img alt="" src="${this.img[p.id]}"><div>${p.gig ? '' : ico(p.id)}<b>${p.short}</b><span>${p.tag}</span></div>${r && !c.two ? this.estilo(p.id, 1) : ''}</div>`; e.innerHTML = `<div class="lv" style="--im:${vz(c.venue)}">${card(a)}${card(b, 1)}<div class="lm"><span>${c.head || (c.slam ? SLAMS[c.slam].name : 'Partido libre')}</span><b>${s.place}</b><span>${flag(c.venue)} ${SURFACES[s.surface].name}${c.mod && c.mod !== 'normal' ? ` · ${MODS[c.mod].name}` : ''}${c.jefe ? ' · tres fases' : FORMATS[c.format] && FORMATS[c.format].pts ? ` · a ${FORMATS[c.format].pts} puntos` : ''}</span></div>${this.tip()}</div>`; }
    else if (c) e.innerHTML = `<div class="lv solo" style="--im:${vz(c.venue)}"><div class="lm">${ico(c.arc)}<b>${c.gt || 'Arcade'}</b><span>${c.goal || ''}</span></div>${this.tip()}</div>`;
    this.el.innerHTML = ''; this.room = null; this.hubOn = false; this.game.view.hidePlayer(); this.hud.open(true); this.hud.clear(); this.touch();
  },
  tip() { return `<div class="ltip"><i class="lball"></i><p>${pick(TIPS)}</p></div>`; },
  // ---- Inicio ----
  inicio() {
    if (this.zona) { this.zona = ''; this.game.demo = false; } this.menuBg(); this.hz = null; const c = store.d.career, me = playerById(store.d.last.me); this.paint(`<section class="ini"><div class="ilogo"><img class="lg" alt="RAKETAZO" src="assets/carga/logo.png" width="416" height="106"><span>Siete naciones. Una plaza. Tu raqueta.</span></div><div class="ibot"><button class="btn main big" id="in">${coarse() ? 'Toca para entrar' : 'Pulsa cualquier tecla'}</button><button class="btn big" id="hi">Modo historia</button><p>${ico(me.id)}${c.played ? `<span><b>${me.name}</b> te espera en la fuente</span>` : `<span>Empiezas con <b>${me.name}</b>. Hay otros sesenta y dos en el Vestuario.</span>`}</p></div></section>`);
    const Z = this.game.view.pz; if (Z) Z.set('title'); this.title = true; const go = (e) => { if (!this.title) return; if (e && e.type === 'keydown' && (e.ctrlKey || e.metaKey || e.altKey || /^F\d/.test(e.key))) return; if (e && e.type === 'keydown' && e.target && e.target.id === 'hi' && /Enter|Space/.test(e.code)) { return $('#hi').click(); } this.title = false; removeEventListener('keydown', go); this.audio.ui('ok'); this.menu(); }; addEventListener('keydown', go); $('.ini').onclick = go; $('#hi').onclick = (e) => { e.stopPropagation(); this.title = false; removeEventListener('keydown', go); this.audio.ui('ok'); this.historia(); };
  },
  // ---- Plaza ----
  menu() {
    if (this.hist) return this.hMenu();
    this.title = false; this.menuBg(); this.news(check((i) => this.secreto(i))); const LZ = this.zonasAqui(); const V = this.game.view, me = playerById(store.d.last.me), D = daily(), cup = store.d.cup, st = stars(), S = { torneos: cup && !cup.done ? '¡Copa en curso!' : '', viaje: st ? `${st} de 105 estrellas` : 'Empieza por aquí', arcade: D.done ? '' : '¡Reto del día!', players: '', copaD: store.d.titles.some((q) => q.slam === 'desierto') ? '' : '¡Copa nueva!', armeria: `${ACHS.filter((q) => store.d.ach[q.id]).length} de ${ACHS.length} logros` };
    this.paint(`<section class="plz">${LZ.map((z, i) => `<button class="zl ${/!/.test(S[z.id] || '') ? 'nw' : ''}" data-z="${i}" tabindex="-1">${ico(z.ic || z.id)}<b>${z.t}</b>${S[z.id] ? `<span>${S[z.id]}</span>` : ''}</button>`).join('')}<div id="act" hidden></div>
      <div class="ptop"><button class="pme" data-m="players" style="--c:${vivid(me)}" title="Cambiar de personaje">${this.face(me.id)}<div><b>${me.name}</b><span>${me.tag}</span></div></button><div class="pr"><span class="sol">${ico('sol')}${store.d.soles}</span><button class="btn" id="qk">Menú${coarse() ? '' : ' <kbd>M</kbd>'}</button></div></div>
      <canvas id="mini" width="166" height="${this.zona ? 96 : 58}"${this.zona ? ' class="zn"' : ''}></canvas>${this.rotuloZona()}<div id="bubs"></div><div class="phint">${coarse() ? 'Toca el suelo para caminar y un rótulo para entrar' : `<kbd>${keyName(M('up'))}</kbd><kbd>${keyName(M('left'))}</kbd><kbd>${keyName(M('down'))}</kbd><kbd>${keyName(M('right'))}</kbd> caminar <kbd>Mayús</kbd> correr <kbd>E</kbd> entrar o hablar`}</div></section>`);
    this.hubOn = true; this.busy = false; this.lz = $$('.zl', this.el); this.act = $('#act'); this.actK = null; if (V.pz) V.pz.set('walk'); this.hk = this.hk || new Set(); this.hk.clear(); this.hubKeys(); const h = $('.phint'); clearTimeout(this.ht); this.ht = setTimeout(() => h && h.classList.add('off'), 9000);
    this.lz.forEach((b) => { b.onclick = () => this.enterZone(this.zonasAqui()[+b.dataset.z]); }); $('#qk').onclick = () => this.quick(); $('.pme').onclick = () => this.enterZone(ZONES.find((z) => z.id === 'players')); const s = $('.plz'); s.onpointerdown = (e) => { if (e.target !== s || this.busy) return; const g = V.ground(e.clientX, e.clientY); if (g && V.pz) V.pz.tap(g[0], g[1]); };
    this.game.swapMe();
  },
  hubKeys() {
    if (this.hkOk) return; this.hkOk = true; const act = (c) => this.game.input.act(c);
    addEventListener('keydown', (e) => { if (!this.hubOn || !this.modal.hidden || this.busy || e.ctrlKey || e.metaKey || e.altKey) return; const a = act(e.code), mv = ['up', 'down', 'left', 'right'].includes(a); if (mv || /^Shift/.test(e.code)) { this.hk.add(mv ? a : 'run'); if (mv) e.preventDefault(); return; } if (e.repeat) return; if (e.code === 'KeyE' || e.code === 'Enter' || e.code === 'Space') { if (e.target.closest && e.target.closest('button')) { if (e.code !== 'KeyE') return; } e.preventDefault(); this.interact(); } else if (e.code === 'KeyM' || e.code === 'Tab' || e.code === 'Escape') { e.preventDefault(); this.quick(); } });
    addEventListener('keyup', (e) => { const a = act(e.code); this.hk.delete(a); if (/^Shift/.test(e.code)) this.hk.delete('run'); }); addEventListener('blur', () => this.hk && this.hk.clear());
  },
  /** Caza de soles: un minuto recogiendo monedas por la plaza; cada una regala tiempo */
  caza() {
    if (this.zona) { this.zona = ''; this.game.demo = false; } this.menu(); const Z = this.game.view.pz; if (!Z || !Z.me) { setTimeout(() => this.hubOn && this.caza(), 400); return; } $$('.zl,.phint,.pr,#mini', this.el).forEach((e) => { e.style.visibility = 'hidden'; }); this.hunt = 1; this.actK = null; this.act.hidden = true; const h = document.createElement('div'); h.id = 'hunt'; h.innerHTML = '<b>3</b><span>Prepárate</span>'; $('.plz').append(h); let c = 3; const tick = () => { if (!this.hunt || !h.isConnected) return; if (--c) { h.innerHTML = `<b>${c}</b><span>Prepárate</span>`; this.audio.ui('tick'); setTimeout(tick, 650); } else { this.audio.sting('point'); Z.hunt(30, (k, o) => this.cazaEv(k, o, h)); } }; setTimeout(tick, 650);
  },
  cazaEv(k, o, h) {
    if (!h.isConnected) { const Z = this.game.view.pz; if (Z) Z.hu = null; this.hunt = 0; return; }
    if (k === 'end') { this.hunt = 0; const A = store.d.arc.soles, n = o.n, rec = n > A.best; A.best = Math.max(A.best, n); store.d.soles += n; store.save(); this.audio.sting(rec ? 'title' : 'match'); const d = this.dialog(`<h1>${n} ${n === 1 ? 'sol' : 'soles'}</h1><p>${rec ? '¡Récord nuevo! ' : `Tu récord es ${A.best}. `}Te los quedas todos.</p><div class="row"><button class="btn main" id="ag">Otra vez</button><button class="btn" id="ok">A la plaza</button></div>`); this.news(check((i) => this.secreto(i))); $('#ag', d).onclick = () => { this.close(); this.caza(); }; $('#ok', d).onclick = () => { this.close(); this.menu(); }; $('#ag', d).focus(); return; }
    if (k === 'coin') this.audio.ring(Math.min(6, o.c), o.g); h.innerHTML = `<b>${Math.ceil(o.t)}</b><span>${ico('sol')}${o.n}${o.c > 2 ? ` · racha ×${o.c}` : ''}</span>`; h.className = o.t < 8 ? 'low' : '';
  },
  hubInput() { const k = this.hk, o = this._hi || (this._hi = { x: 0, z: 0, run: false }), on = this.hubOn && this.modal.hidden && !this.busy && k; o.x = on ? k.has('right') - k.has('left') : 0; o.z = on ? k.has('down') - k.has('up') : 0; o.run = !!(on && k.has('run')); const t = this.hist && on && this.hst; if (t && (t.x || t.z)) { o.x = t.x; o.z = t.z; o.run = !!t.run; } return o; },
  /** Coloca un rótulo que sigue a algo de la plaza: suave al moverse y clavado en un píxel entero al parar */
  pon(e, x, y, up, k = '') {
    const P = this._pon || (this._pon = new WeakMap()), t = performance.now(); let o = P.get(e), X, Y;
    if (!o || o.k !== k || t - o.t > 250 || Math.hypot(x - o.x, y - o.y) > 160) { P.set(e, o = { x, y, k, t, q: true }); X = Math.round(x); Y = Math.round(y); }
    else {
      const f = 1 - Math.exp(-(t - o.t) / 45); o.t = t; if (o.q) { if (Math.hypot(x - o.x, y - o.y) < 1.6) return; o.q = false; }
      o.x += (x - o.x) * f; o.y += (y - o.y) * f; X = o.x; Y = o.y; if (Math.hypot(x - X, y - Y) < .5) { o.q = true; X = o.x = Math.round(x); Y = o.y = Math.round(y); }
    }
    e.style.transform = `translate(${X.toFixed(2)}px,${Y.toFixed(2)}px) translate(-50%,${up})`;
  },
  /** Rótulos sobre los edificios y aviso de lo que tienes delante */
  hubTick() {
    if (this.hist && this.hubOn && this.game.view.pz && this.game.view.pz.zo) this.hTick(this.game.view.pz); if (!this.hubOn || !this.lz || this.hunt) return; const V = this.game.view, Z = V.pz, w = V.w, h = V.h, q = this._q || (this._q = {}); if (!Z || !Z.me) return; this.caminos(Z); if (!((this.mf = (this.mf || 0) + 1) % 8)) { this.mt = Math.floor(performance.now() / 420); this.mapDraw(); }
    this.bocadillos(Z, V, w, h, q); Z.zones.forEach((z, i) => { const e = this.lz[i]; if (!e) return; const N = Z.nr && Z.nr.z === z; V.project(z.ex ?? z.bx, Math.min(z.y - z.k * .62, 5.4), z.ez ?? z.bz, q); let x = q.x, y = q.y; const d = Math.hypot(z.x - Z.pos.x, z.z - Z.pos.z), off = !q.ok || x < -90 || x > w + 90 || y < -60 || y > h + 40; const show = !off && d < (e.hidden ? 16.4 : 17.4) && !N && !this.busy; if (e.hidden === show) e.hidden = !show; if (show) { x = Math.max(80, Math.min(w - 80, x)); y = Math.max(96, Math.min(h - 40, y)); this.pon(e, x, y, '-50%'); } });
    const n = this.busy || !this.modal.hidden ? null : Z.nr, k = n ? (n.z ? n.z.id + (n.z.a ?? '') : n.p ? n.p.k + n.p.x + n.p.t : n.n.d.id) : null, A = this.act; if (k !== this.actK) { this.actK = k; A.hidden = !n; if (n) { A.innerHTML = n.p ? `<button class="ac">${ico(n.p.ic)}<div><b>${n.p.t}</b><span>${n.p.s || ''}</span></div>${coarse() ? '<em>Vale</em>' : '<kbd>E</kbd>'}</button>` : n.z ? `<button class="ac">${ico(n.z.ic || n.z.id)}<div><b>${n.z.t}</b><span>${n.z.n}</span></div>${coarse() ? '<em>Entrar</em>' : '<kbd>E</kbd>'}</button>` : `<button class="ac" style="--c:${vivid(n.n.d)}">${ico(n.n.v ? 'charla' : n.n.d.id)}<div><b>${n.n.d.name}</b><span>${n.n.d.tag}</span></div>${coarse() ? '<em>Hablar</em>' : '<kbd>E</kbd>'}</button>`; A.firstChild.onclick = () => this.interact(); this.audio.ui('hover'); } }
    if (n) { const t = n.z ? Z.pos : n.p ? (n.p.k === 'deseo' ? Z.pos : n.p) : n.n; V.project(t.x, 2.9, t.z, q); this.pon(A, Math.max(130, Math.min(w - 130, q.x)), Math.max(120, q.y), '-100%', k); }
  },
  interact() { const n = this.game.view.pz && this.game.view.pz.nr; if (this.sentado) return this.levanta(); if (!n || this.busy || this.hunt || this.jue) return; if (n.p) this.punto(n.p); else if (n.z) this.enterZone(n.z); else if (this.hist) this.hTalk(n.n); else this.talk(n.n); },
  enterZone(z) { if (this.busy) return; if (z.pie) return this.puerta(z); this.busy = true; this.hz = z; this.hk && this.hk.clear(); const V = this.game.view; this.audio.ui('ok'); if (V.pz) V.pz.set('focus', z); if (this.act) this.act.hidden = true; $$('.zl,.ptop,.phint,#mini,#zt', this.el).forEach((e) => { e.style.visibility = 'hidden'; }); setTimeout(() => { this.busy = false; if (this.hubOn) this[z.id](z); }, store.d.settings.effects ? 420 : 0); },
  /** Todo a un clic, sin caminar */
  quick() {
    if (!this.hubOn || this.busy) return; if (this.sentado) return this.levanta(); if (this.jue) return this.dejaJuego(); if (this.hist) return this.hDiario(); if (this.hunt) { this.hunt = 0; if (this.game.view.pz) this.game.view.pz.hu = null; return this.menu(); } this.hk.clear(); const D = daily(), c = store.d.cup, n = Object.keys(store.d.retos).length, it = (k, i, t, s, on) => `<button data-q="${k}" class="${on ? 'nw' : ''}">${ico(i)}<div><b>${t}</b><span>${s}</span></div></button>`;
    const d = this.dialog(`<div class="qh"><h1>Menú</h1><button class="btn" id="qx">${this.zona ? 'Seguir paseando' : 'Volver a la plaza'}</button></div><div class="qg">${it('historia', 'h_anillo', 'Modo historia', store.d.hist ? 'Sigue donde lo dejaste' : 'El Anillo de las Tres Diosas', !store.d.hist)}${it('viajar', 'viaje', 'Otras zonas', 'Playa, ciudad, pirámides…')}${it('viaje', 'viaje', 'Viaje', stars() ? `${stars()} de 105 estrellas` : '35 paradas con tres estrellas')}${it('torneos', 'torneos', 'Torneos', c && !c.done ? 'Copa en curso' : 'Siete copas y la Corona', c && !c.done)}${it('arcade', 'arcade', 'Arcade', D.done ? 'Ocho formas de picarse' : 'Hay reto del día', !D.done)}${it('encargos', 'encargo', 'Encargos', 'Lo que te piden los vecinos', avisos().some((a) => a === 'listo'))}${it('jefes', 'king', 'Jefes', 'Siete criaturas gigantes')}${it('retos', 'retos', 'Retos', `${n} de ${RETOS.length} superados`)}${it('exhibition', 'libre', 'Partido libre', 'A tu manera')}${it('primera', 'primera', 'Primera persona', 'Desde los ojos de tu personaje')}${it('duo', 'duo', 'Dos jugadores', 'Un teclado, un sofá')}${it('players', 'players', 'Personajes', `${PLAYERS.length} fichas y sus trajes`)}${it('armeria', 'armeria', 'Colección', 'Raquetas, bazar y logros')}${it('settings', 'settings', 'Ajustes', 'Teclas y sonido')}${it('help', 'help', 'Cómo se juega', 'Tiros y técnicas')}${it('records', 'records', 'Historial', 'Partidos y récords')}${it('inicio', 'sol', 'Pantalla de inicio', 'Ver la plaza desde fuera')}</div>`); d.classList.add('qm'); $('#qx', d).onclick = () => this.close(); $$('[data-q]', d).forEach((b) => { b.onclick = () => { this.close(); const k = b.dataset.q; if (this.zona && !['viajar', 'encargos', 'historia'].includes(k)) { this.hz = this.game.view.pz.zones[0]; this[k](); return; } this.hz = ZONES.find((z) => z.id === k) || ZONES.find((z) => z.id === (k === 'primera' ? 'libre' : k === 'retos' || k === 'jefes' ? 'arcade' : 'tablon')); this[k](); }; });
  },
  tablon() {
    this.menuBg(); const c = store.d.career; this.paint(`<section class="scr solid"><div class="top"><h1>Tablón</h1><button class="btn" data-go="menu">Volver</button></div><div class="modes tb3">${[['settings', 'settings', 'Ajustes', 'Teclas, sonido, nitidez y ritmo de juego.', 'cosmos'], ['help', 'help', 'Cómo se juega', 'Los cinco tiros, la técnica, el súper y los aros.', 'tierra'], ['records', 'records', 'Historial', c.played ? `${c.played} partidos, ${c.won} ganados.` : 'Todavía sin partidos.', 'agua']].map(([k, i, t, s, v]) => `<button class="mode" data-go="${k}" style="background-image:${vz(v)}"><i class="em">${ico(i)}</i><b>${t}</b><span>${s}</span></button>`).join('')}</div></section>`); $('.mode').focus();
  }
};
void PLAYERS; void ELEMENTS; void SUPERS; void SLAM_ORDER; void look;
