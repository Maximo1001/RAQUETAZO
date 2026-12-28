// Director del partido: une motor, vista, audio e interfaz. Presentación, sorteo, cambios de lado, repeticiones y final.
import { avisosM } from './ui4.js';
import { zonaDe } from './zonas.js';
import { Match } from './match.js';
import { Grada } from './grada.js';
import { playerById, PLAYERS, SUPERS, ELEMENTS } from './data/players.js';
import { SURFACES, SLAMS } from './data/venues.js';
import { look } from './data/rewards.js';
import { Arcade } from './arcade.js';
import { LEVELS } from './ai.js';
import { SHOTS, SERVES, TECHS, SPIN_COL } from './shots.js';
import { store } from './store.js';
import { TWO } from './controls.js';
import { MODS } from './data/modes.js';
import { pick, clamp } from './util.js';
import { WALL } from './arcade.js';
import { K as KF } from './fx.js';
import { DEBIL } from './data/caracter.js';

/** Pareja tuya y del rival: por defecto, alguien de la misma nación que no esté ya en pista */
export const parejas = (me, rv, quiero) => { const L = PLAYERS, el = (id) => playerById(id).el, busca = (id, no) => { const N = L.filter((p) => p.el === el(id) && !no.includes(p.id)), k = N.findIndex((p) => L.indexOf(p) > L.indexOf(playerById(id))); return (N[k < 0 ? 0 : k] || L.find((p) => !no.includes(p.id))).id; }; const c = quiero && quiero !== me && quiero !== rv ? quiero : busca(me, [me, rv]); return [c, busca(rv, [me, rv, c])]; };
const PACE = { lento: .68, normal: .8, real: .95 };
export class Game {
  constructor(view, ui, audio, input) {
    this.view = view; this.ui = ui; this.audio = audio; this.input = input; this.match = null; this.demo = false; this.paused = false; this.waits = []; this.token = 0; this.running = false; this.time = 0; this._pt = {};
    view.onStep = (i, s) => { if (!this.demo) audio.step(view.surface, clamp(s / 6, .2, 1) * (i ? .35 : 1)); }; view.onSlide = (i) => { if (!this.demo) audio.slide(view.surface); };
    view.onReplayEnd = () => { this.ui.hud.replay(false); this.skip(); };
  }
  // ---- Plaza: menú caminable ----
  async openHub() {
    this.stop(); const token = this.token; this.demo = true; const me = playerById(this.ui.hist ? 'maximo' : store.d.last.me), L = PLAYERS.filter((p) => p !== me).map((p) => p.id).sort(() => Math.random() - .5).slice(0, 7); L.push(...PLAYERS.filter((p) => p !== me && !L.includes(p.id) && p.el === 'desierto').map((p) => p.id).slice(0, 2), ...PLAYERS.filter((p) => p !== me && !L.includes(p.id) && p.el === 'hielo').map((p) => p.id).slice(0, 2));
    const zo = this.ui.zona && zonaDe(this.ui.zona), vale = () => token === this.token; if (!await (zo ? this.view.openZona(zo, me, look(me.id), vale) : this.view.openPlaza(me, look(me.id), L, vale))) return; this.atar(); this.view.onPasa = (id) => { this.atar(); this.ui.llegaAndando(id); };
    const Z = this.view.pz;
    if (this.ui.title) Z.set('title'); else if (this.ui.hubOn) Z.set('walk'); else Z.set('focus', this.ui.hz); Z.cut = true; this.hub = true; this.running = true; this.audio.ambient(.10); this.swapMe();
  }
  /** Conecta la zona actual con el sonido y la pantalla */
  atar() { const id = this.view.pz.zo ? this.view.pz.zo.id : '', zo = id && zonaDe(id); const Z = this.view.pz; Z.onStep = (f) => this.audio.step(zo ? zo.surf : 'agua', clamp(f / 9, .15, .7)); Z.onBird = () => this.audio.ui('hover'); { let tk = 0, av = avisosM(); Z.onState = () => { if (++tk > 20) { tk = 0; av = avisosM(); } return { perd: store.d.perd || {}, av }; }; Z.onBall = (i) => this.ui.pelota(i, Object.keys(store.d.perd || {}).length + 1); }  this.ui.zona = id; this.ui.enlaza(Z); }
  /** Si has cambiado de personaje o de equipo, sale el nuevo a la plaza */
  async swapMe() { const V = this.view, id = this.ui.hist ? 'maximo' : store.d.last.me, g = look(id), k = [id, g.id, g.coat, g.skin].join(); if (!this.hub || !V.pzOn || V.pz.meK === k) return; V.pz.meK = k; await V.pzMe(playerById(id), g, () => V.pz.meK === k); }
  stop() { this.hub = false; this.audio.lluvia(0, ''); this.audio.drums(0); this.dlv = 0; this.token++; this.waits = []; this.running = false; this.match = null; this.paused = false; this.input.on = false; if (this.input2) { this.input2.on = false; this.input2.releaseAll(); } this.input.force = null; this.view.replay = null; }

  // ---- Utilidades de secuencia ----
  wait(sec, skippable = true) { const token = this.token; return new Promise((res) => { this.waits.push({ t: this.time + sec, res, skippable, token }); }).then(() => { if (token !== this.token) throw new Stopped(); }); }
  skip() { let any = false; for (const w of this.waits) if (w.skippable) { w.t = 0; any = true; } return any; }
  /** cfg: {me, rival, surface, venue, night, difficulty, bestOf, format, slam?} */
  async start(cfg, onEnd) {
    this.stop(); this.rise = null; const token = this.token; this.demo = false; this.quick = !!(cfg.king || cfg.quick); this.down = 0; this.tally = { counters: 0, fins: 0, saves: 0, dives: 0, techs: 0, supers: 0, broken: 0, rosca: 0, clash: 0, dash: 0, weak: 0, aros: 0, zonas: 0, kinds: {} }; document.body.classList.toggle('two', !!cfg.two); this.input2.flip = cfg.coop ? 1 : -1; { const L = store.d.last; if (cfg.doble === undefined && L.doble && !cfg.arc && !cfg.jefe) cfg = { ...cfg, doble: true }; if (cfg.doble && (cfg.arc || cfg.jefe)) cfg = { ...cfg, doble: false }; if (cfg.doble) { const [c, d] = parejas(cfg.me, cfg.rival, cfg.pareja || L.pareja); cfg = { ...cfg, pareja: c, rival2: cfg.rival2 || d }; } } this.input.force = cfg.two ? TWO[0] : null; this.input2.force = cfg.two ? TWO[1] : null; this.cfg = cfg; this.onEnd = onEnd; const me = playerById(cfg.me), rv = playerById(cfg.rival), S = store.d.settings; const slam = cfg.slam && SLAMS[cfg.slam];
    this.ui.loading(true, cfg); const t1 = performance.now(); await new Promise((r) => setTimeout(r, 60)); if (token !== this.token) return;
    const venue = SLAMS[cfg.venue], el = venue.id; 
    try { if (!await this.view.load(venue, me, rv, look(me.id), () => token === this.token, { noche: cfg.hora ? cfg.hora === 'noche' : S.clima === 'noche' || (S.clima !== 'dia' && (/^final$/i.test(cfg.round || '') || Math.random() < .3)), pareja: cfg.doble ? [playerById(cfg.pareja), playerById(cfg.rival2)] : null, quieto: cfg.quieto || S.clima === 'dia' || S.clima === 'noche' })) return; } catch (e) { console.error(e); this.ui.loading(false); this.ui.menu(); this.ui.alert('No se ha podido cargar el partido', 'Falló la descarga de la arena o de los personajes. Comprueba la conexión y vuelve a intentarlo.'); return; }
    await new Promise((r) => setTimeout(r, Math.max(0, 900 - performance.now() + t1))); if (token !== this.token) return; if (slam) this.view.stadium.ads([me.short, rv.short], slam.name);
    const m = this.match = new (cfg.arc ? Arcade : Match)({ a: me, b: rv, doble: cfg.doble, coop: cfg.coop, c: cfg.doble && playerById(cfg.pareja), d: cfg.doble && playerById(cfg.rival2), surface: el, perks: cfg.perks, rperks: cfg.rperks, arc: cfg.arc, lv: cfg.lv, level: cfg.difficulty, bestOf: cfg.bestOf, format: cfg.format, finalTB: slam && !slam.finals ? 10 : 7, input: this.input, input2: cfg.two ? this.input2 : null, jefe: cfg.jefe, mod: cfg.mod, vivo: cfg.vivo ?? S.vivo, aros: cfg.aros ?? S.aros, settings: S, scale: PACE[S.pace] || .8 });
    this.view.primera(cfg.fp ? me : null, look(me.id)); document.body.classList.toggle('fp', !!cfg.fp);
    this.grada = this.view.stadium ? new Grada(this.view, this.audio, m, () => this.crowdK) : null;
    this.t0 = performance.now(); this.played = 0; m.on((t, d) => this.event(t, d)); this.input.flush(); this.running = true; this.ui.loading(false); this.audio.music(false); this.audio.ambient(.62); this.crowdK = 1; { const V = this.view, A = this.audio; V.onFoco = (i) => { A.play('switch', .5) || A.hit && A.foco && A.foco(i); }; V.onRayo = () => A.play('thunder', .42, .8 + Math.random() * .4, .25); if (V.clima) V.clima.aviso = (e) => this.ui.hud.tiempo(e.k, e.n); }
    try { await this.intro(m, venue, slam); this.nextPoint(true); } catch (e) { if (!(e instanceof Stopped)) throw e; }
  }
  async intro(m, venue, slam) {
    const [a, b] = m.P, ui = this.ui;
    a.side = 1; b.side = -1; a.x = 1.3; a.z = 2.4; b.x = -1.3; b.z = -2.4; if (m.doble) { const [, , c, d] = m.all; c.x = 2.7; c.z = 3.1; d.x = -2.7; d.z = -3.1; } m.phase = 'idle'; ui.hud.show(false); this.audio.applause(.8, 4);
    if (this.cfg.arc) { m.P[0].x = 0; m.P[0].z = 12.3; this.view.setCam('fly', { dur: 1.8 }); ui.hud.banner(this.cfg.gt, 'gold', 1.9, this.cfg.goal); this.audio.sting('vs'); await this.wait(1.9); return; }
    if (m.jefe) { const G = this.view.av[1]; a.x = 0; a.z = 12.4; b.x = 0; b.z = -12.4; G.sube = 0; G.reset(); this.view.setCam('gig', { dur: 2.6 }); this.audio.drums(3, -4); await this.wait(.7); if (this.view.esc) { this.view.esc.entra(); this.view.esc.onRayo = () => this.audio.play('thunder', .5, .8 + Math.random() * .4); } this.rise = { to: 1, k: 1.5 }; this.audio.finisher(); this.view.shake(.3); await this.wait(1.1); G.ruge(1.7); this.ruge(); ui.hud.title(b.data.name, b.data.tag); await this.wait(2.0); ui.hud.title(null); this.audio.drums(0); this.rise = null; G.sube = 1; m.score.server = 0; m.applySides(); this.faseCartel(); return; }
    if (!this.quick && store.d.settings.intro) { this.view.setCam('fly', { dur: 4.6 }); ui.hud.title(venue.place, slam ? `${slam.name} · ${this.cfg.round}` : `Pista: ${SURFACES[venue.surface].name.toLowerCase()}`); await this.wait(4); ui.hud.title(null); }
    ui.hud.versus(a.data, b.data, slam ? slam.name : this.cfg.king ? `Supervivencia · Rival ${this.cfg.king}` : this.cfg.head || venue.place, slam ? this.cfg.round : this.cfg.mod && this.cfg.mod !== 'normal' ? 'Regla: ' + MODS[this.cfg.mod].name + (this.cfg.mod === 'ruleta' ? ' · ' + MODS[m.mod].name : '') : this.cfg.sub || SURFACES[venue.surface].name, this.ui.img, m.doble ? [m.all[2].data, m.all[3].data] : null); this.audio.sting('vs'); await this.wait(2.8); ui.hud.versus(null);
    const server = Math.random() < .5 ? 0 : 1; m.score.server = server; m.applySides(); if (this.cfg.goal) { ui.hud.banner(this.cfg.gt || 'RETO', 'gold', 2.6, this.cfg.goal); return; } ui.hud.banner(server === 0 && !this.cfg.two ? 'SACAS TÚ' : 'SACA ' + m.P[server].data.short, 'neutral', 1.1);
  }
  /** Rugido: el altavoz tiembla y el público se calla */
  ruge() { const A = this.audio; A.finisher(); A.superFx('tornado'); this.view.shake(.35); this.view.punch(1.2, 1, '#ffffff'); this.view.stadium.excite = 1; }
  faseCartel() { const f = this.match.jefe.fase, n = this.match.jefe.f + 1; this.ui.hud.banner(f.n.toUpperCase(), 'gold', 3.2, `Fase ${n}. ${f.d}`); }
  /** Cambio de fase: el gigante ruge y se anuncia la regla nueva */
  async fase() { const m = this.match, G = this.view.av[1], ui = this.ui; ui.hud.score(m); this.view.setCam('gig', { dur: 1.6 }); await this.wait(.35, false); G.gesto('furia'); await this.wait(.7, false); G.ruge(1.6); this.ruge(); this.view.impacto('#ffffff', .06); if (this.view.esc) this.view.esc.fase(m.jefe.f); this.view.blast(m.P[1].data.el, G.x, 6, -17, 3); this.faseCartel(); await this.wait(2.7); this.view.setCam('play'); }
  jefeFx(t, d) {
    const m = this.match, A = this.audio, V = this.view, ui = this.ui, el = m.P[1].data.el, a = el === 'desierto' ? 'tierra' : el; switch (t) {
      case 'jefeAvisa': if (d.k === 'mano' || d.k === 'roca') A.ui('tick'); else if (d.k === 'lava') A.play('zip', .4); break;
      case 'jefeBum': V.blast(d.k === 'lava' ? 'fuego' : 'tierra', d.x, .2, d.z, d.k === 'mano' ? 2.6 : 2); V.shock(d.x, d.z, d.k === 'lava' ? '#ff8a2a' : '#ffe0b0', d.r * 1.2); V.shake(d.k === 'mano' ? .26 : .15); A.finisher(); V.puff(d.x, d.z, 18, 1.4); break;
      case 'jefeDa': this.tally.golpes = (this.tally.golpes || 0) + 1; V.shake(.12); V.punch(.8, .3, '#ff3a5a'); A.broken(false); this.fxText({ ola: '¡Arrastrado!', nieve: '¡Paf!', tornado: '¡Por los aires!', lava: '¡Quema!', roca: '¡Crac!', mano: '¡Aplastado!' }[d.k], 'late', d.x, 2, d.z); if (d.k === 'nieve') V.spray(d.x, 1, d.z, 26, '#ffffff', '#cfe8ff', 7); else if (d.k !== 'ola') V.blast(a, d.x, .4, d.z, 1); break;
      case 'esquiva': A.ring(3, false); this.fxText('¡ESQUIVADA!', 'perfect', d.p.x, 2, d.p.z); if (d.roto) V.spray(d.x, .7, d.z, 34, '#ffffff', '#cfe8ff', 9); if (m.supers) m.P[0].charge(.08); break;
      case 'viento': A.play('zip', .5, .7); V.lines = Math.max(V.lines, .3); break;
      case 'jefeMuro': V.shake(.10); A.broken(true); break;
      case 'muroRoto': V.blast('tierra', d.x, d.y, d.z, 2.6); V.spray(d.x, d.y, d.z, 40, '#b89a84', '#ffd45a', 11, 0, .5, 0, 11, 2, .7); V.shake(.2); A.finisher(); this.fxText('¡ROTA!', 'perfect', d.x, 2.4, d.z); break;
      case 'muroPara': V.puff(d.x, d.z, 12, 1); A.bounce('hard', 9, false); this.fxText('¡La roca te la devuelve!', 'late', d.x, 2.2, d.z); break;
    } void ui;
  }
  async nextPoint(first) {
    const m = this.match, ui = this.ui; if (!m) return; m.applySides(); ui.hud.show(true); this.refresh(); this.input.on = true; this.input2.on = !!this.cfg.two;
    if (first) { m.setupPoint(true); this.view.setCam('play'); if (this.cfg.two && !this.twoShown) { this.twoShown = true; this.paused = true; ui.twoHelp(() => { this.paused = false; }); } else if (!store.d.tutorial6 && !this.cfg.two) { this.paused = true; ui.tutorial(() => { store.d.tutorial6 = true; store.save(); this.paused = false; }); } } else { m.setupPoint(); if (this.view.mode !== 'play') this.view.setCam('play', { cut: true }); }
    m.final = !!this.cfg.slam && this.cfg.round === 'Final' || !!this.cfg.campeonato; if (m.score.goldenPoint && !m.score.king) { ui.hud.banner('PUNTO DE ORO', 'gold', 1.3); this.audio.sting('point'); return; } if (m.score.king) { const p = m.score.pressure(); if (p && p.kind === 'MATCH POINT') { this.audio.sting('point'); ui.hud.banner(m.score.goldenPoint ? 'PUNTO DE ORO' : m.final ? 'PUNTO DE CAMPEONATO' : 'PUNTO DE PARTIDO', 'gold', 1.2, m.score.goldenPoint ? 'El que lo gane, gana' : this.nm(p.i)); } return; }
    const S0 = m.score, vt = !S0.tb && !S0.king && S0.pts[0] > 2 && S0.pts[1] > 2 && S0.pts[0] !== S0.pts[1] ? (S0.pts[0] > S0.pts[1] ? 0 : 1) : -1; const p = m.score.pressure(); if (!p && S0.deuce) ui.hud.banner(S0.pts[0] === 3 ? '40 IGUALES' : 'IGUALES', 'neutral', 1.1, S0.pts[0] === 3 ? 'Hay que ganar dos puntos seguidos' : ''); else if (!p && vt >= 0) ui.hud.banner('VENTAJA', vt ? 'bad' : 'good', 1.1, this.nm(vt)); if (p) { this.audio.sting('point'); ui.hud.banner({ 'MATCH POINT': m.final ? 'PUNTO DE CAMPEONATO' : 'PUNTO DE PARTIDO', 'SET POINT': 'BOLA DE SET', 'BREAK POINT': 'BOLA DE BREAK' }[p.kind] || p.kind, p.kind === 'MATCH POINT' ? 'gold' : 'warn', 1.3, (vt >= 0 ? 'Ventaja ' : '') + this.nm(p.i)); this.audio.ambient(.16 * this.crowdK); } else this.audio.ambient(.62 * this.crowdK); // el público calla en los puntos clave
  }
  refresh() { const m = this.match; this.ui.hud.score(m); const s = m.score; if (this.cfg.arc) { if (this.view.stadium) this.view.stadium.screen(['PUNTOS', 'RÉCORD'], [String(m.pt), String(store.d.arc[m.arc].best)], 'Arcade'); return; } if (this.view.stadium) this.view.stadium.screen(m.all.slice(0, 2).map((p) => p.data.short), [0, 1].map((i) => `${s.sets.map((x) => x[i]).join(' ')}  ${s.label(i)}`), this.cfg.slam ? SLAMS[this.cfg.slam].name : this.view.venue.place); }

  // ---- Reacciones a eventos del motor ----
  event(t, d) {
    const m = this.match, A = this.audio, ui = this.ui, V = this.view; if (!m) return;
    switch (t) {
      case 'toss': break;
      case 'jefeAvisa': case 'jefeBum': case 'jefeDa': case 'esquiva': case 'viento': case 'jefeMuro': case 'muroRoto': case 'muroPara': this.jefeFx(t, d); break;
      case 'humor': if (this.cfg.two) break; this.fxText(d.t, 'late', d.p.x, 2.3, d.p.z); break;
      case 'weak': { this.tally.weak++; const W = store.d.weak || (store.d.weak = {}), id = d.p.data.id, nw = !W[id], g = d.p.data.gig, D = DEBIL[d.k]; A.counter(Math.min(3, d.n)); V.spray(d.p.x, 1.3, d.p.z, 16, '#ff5a7a', '#ffffff', 7); if (nw) { W[id] = 1; store.save(); ui.hud.banner('¡PUNTO DÉBIL!', 'gold sm', 2.2, D.t); A.ring(5, true); } else if (d.n < 4) this.fxText('¡PUNTO DÉBIL!', 'ctr', d.p.x, g ? 6 : 2.4, g ? -16 : d.p.z); break; }
      case 'dribble': A.bounce(m.surf.like, 2.2, m.score.server === 1); break;
      case 'hit': {
        const me = d.p.idx === 0, r = d.r; A.hit(r.type, d.power, !me, false);
        { const L = Math.hypot(m.ball.vx, m.ball.vy, m.ball.vz) || 1, ux = m.ball.vx / L, uy = m.ball.vy / L, uz = m.ball.vz / L, big = r.sup || r.fin, k = r.sup ? 1.5 : r.fin ? 1.4 : r.tech ? 1.2 : r.chg >= 1 || r.type === 'smash' ? 1.15 : clamp(.35 + d.power * .4, .35, .85), c = r.sup ? SUPERS[r.sup].col : r.tech ? TECHS[r.tech].col : SPIN_COL[r.type] || '#fff3c0'; if (V.set().effects && d.p === m.yo && V.gear && V.gear.golpe) V.F.capricho(V.gear.golpe, d.x, d.y, d.z, k, ux, uy + .1, uz); if (V.set().effects) V.X.trazo(d.serve ? 'serve' : r.type === 'def' ? 'lob' : r.type, d.x, d.y, d.z, ux, uy, uz, V.hdr(c), k); if (V.set().effects) V.F.golpe(d.x, d.y, d.z, V.hdr(c), k * (me ? 1 : .8), ux, uy + .1, uz, d.p.data.el); V.kick(ux * k * .55, uy * k * .3, uz * k * .9); V.sqT = m.now ? V.t - .03 : 0; if (r.sup && V.set().effects) V.X.sello(d.p.data.el, d.p.x, d.p.z, 2.6, SUPERS[r.sup].col, 1.4); const a = V.av[d.p.slot], o = V.av[m.P[1 - d.p.idx].slot]; if (a.goma) a.goma(big ? 3.4 : 1.1 + k); if (o.salto && m.P[1 - d.p.idx].speed < 4.5) o.salto(big ? 1.5 : .9); if (big) { V.impacto(c, r.sup ? .06 : .045); V.foco(r.sup ? .75 : .5, '#1a1034'); if (V.set().effects) V.F.onda(d.p.x, d.p.z, V.hdr(c), r.sup ? 1.3 : 1, d.p.data.el); } } if (r.sup) { V.shake(.13); V.punch(1.2, 1, SUPERS[r.sup].col); V.shock(d.x, d.z, SUPERS[r.sup].col, 1.5); V.blast(d.p.data.el, d.x, d.y, d.z - d.p.side * 1.9, 1, 0, -d.p.side * 1.2); } else if (r.type === 'smash') { V.shake(.07); V.punch(.7, .7); } else if (d.power > 1.05 || r.type === 'smash') V.shake(me ? .05 : .025);
        { const T = this.tally, c1 = r.sup ? SUPERS[r.sup].col : r.tech ? TECHS[r.tech].col : SPIN_COL[r.type] || '#fff3c0', n = r.sup ? 34 : r.fin ? 30 : r.tech ? 22 : r.chg >= 1 || r.type === 'smash' ? 14 : 6; if (!r.sup && (r.tech || r.fin || r.chg >= 1)) V.blast(r.tech || d.p.data.el, d.x, d.y, d.z - d.p.side * (r.tech || r.fin ? 1.3 : .3), r.tech ? 1.0 : r.fin ? 1.0 : .55, 0, -d.p.side * .7); V.spray(d.x, d.y, d.z, n, c1, '#ffffff', r.sup || r.fin ? 13 : 5 + d.power * 5, 0, .1, -d.p.side * .5, 7, r.sup || r.fin ? 1.7 : 1); if (r.rosca && me) { T.rosca++; this.fxText('¡ROSCA!', 'ctr', d.x, d.y + .2, d.z); } if (me) { T.kinds[r.type] = (T.kinds[r.type] || 0) + 1; if (r.sup) T.supers++; } }
        if (r.sup) { ui.hud.superBanner(d.p.data, this.ui.img); } else if (d.serve) ui.hud.serveSpeed(r.speed * 3.6, SERVES[r.serve].name, me);
        else if (me && !d.p.mate) { const s = r.type === 'volley' ? `Volea de ${r.kind === 'fh' ? 'derecha' : 'revés'}` : r.type === 'smash' ? 'Remate' : r.type === 'drop' || r.type === 'lob' || r.type === 'def' ? SHOTS[r.type].name : `${r.kind === 'fh' ? 'Derecha' : 'Revés'} · ${SHOTS[r.type].name.toLowerCase()}`; ui.hud.shot(s, ''); }
        V.burst(d.x, d.y, d.z, r.sup ? SUPERS[r.sup].col : ELEMENTS[d.p.data.el].lite, r.sup ? 1.2 : (.7 + d.power * .45) * (me ? 1 : .75)); ui.hud.rally(m.rally, m.heat); if (!d.serve) A.rallyNote(m.rally, me); const lv = m.rally < 4 ? 0 : m.rally < 8 ? 1 : m.rally < 13 ? 2 : m.rally < 19 ? 3 : 4; if (lv !== this.dlv) { this.dlv = lv; A.drums(lv, { agua: 0, aire: 2, fuego: -2, tierra: -4, cosmos: 1, hielo: 3, neon: 0, desierto: -3, piramides: -3, corona: -2, coloso: -5, setas: 2, arrecife: 1 }[V.surface]); }
        const mile = { 8: 'CALIENTE', 13: 'EN LLAMAS', 19: 'LOCURA', 27: 'LEYENDA' }[m.rally]; if (mile) { ui.hud.mile(mile); V.punch(.5, .6); A.crowd('cheer', (.3 + lv * .15) * this.crowdK); V.stadium.excite = Math.max(V.stadium.excite, .2 + lv * .12); }
        if (r.chg >= 1 && !r.sup && !r.fin) { V.shock(d.x, d.z, SPIN_COL[r.type] || '#fff', .7, d.y); if (me) V.punch(.35, .22); }
        if (r.tech) this.fxText('¡' + TECHS[r.tech].name.toUpperCase() + '!', 'tech ' + r.tech, d.x, d.y + .5, d.z); else if (r.fin) this.fxText('¡REMATE!', 'perfect', d.x, d.y, d.z); else if (r.counter || r.weak || r.dive) ; else if (r.sup) this.fxText('¡' + d.p.data.sup.name.toUpperCase() + '!', 'perfect', d.x, d.y + 2.1, d.z); if (V.stadium && m.rally > 7) V.stadium.excite = Math.max(V.stadium.excite, .12); if (m.rally === 12) A.crowd('cheer', .35 * this.crowdK); break;
      }
      case 'bounce': A.bounce(m.surf.like, d.v, d.z * m.P[0].side < 0); if (m.phase !== 'toss') { V.mark(d.x, d.z, d.sx, d.sz); if (V.set().effects && m.lastShot && (m.lastShot.type === 'smash' || m.lastShot.fin) && m.lastShot !== this.rj) { this.rj = m.lastShot; V.X.raja(d.x, d.z, V.stadium.T.acc || '#ffffff', m.lastShot.fin ? 2.2 : 1.5); V.puff(d.x, d.z, 16, 1.5); } } break;
      case 'net': A.net(d.cord); V.stadium.hitNet(d.x, clamp(d.v / 18, .2, 1)); break;
      case 'wall': A.bounce('hard', 4, true); break;
      case 'super': A.superFx(d.kind); V.firma(d.p, SUPERS[d.kind].col); A.crowd('cheer', this.crowdK); V.stadium.excite = 1; if (d.p.idx === 0) store.d.career.supers++; break;
      case 'clash': { const me = d.p.idx === 0; V.impacto('#ffffff', .07); A.finisher(); A.crowd('cheer', this.crowdK); V.shake(.2); V.punch(1.5, 1, '#ffffff'); V.shock(d.x, d.z, '#ffffff', 2.2); V.spray(d.x, d.y, d.z, 40, '#ffe27a', '#ffffff', 16, 0, .3, 0, 5, 2, .6); V.blast(d.p.data.el, d.x, d.y, d.z, 2); V.stadium.excite = 1; ui.hud.banner('¡CONTRA-SÚPER!', me ? 'gold sm' : 'bad sm', 1.1); if (me) this.tally.clash++; break; }
      case 'tech': { if (d.p.idx === 0) this.tally.techs++; const T = TECHS[d.el]; V.punch(.6, .55); V.shake(.05); V.shock(d.p.x, d.p.z, T.col, 1.1); V.blast(d.el, d.p.x, .2, d.p.z, 1.1); if (V.set().effects) V.X.invoca(d.el, d.p.x, d.p.z, T.col, V.fp && d.p === m.yo); A.superFx({ agua: 'curva', aire: 'seda', fuego: 'rayo', tierra: 'tornado', cosmos: 'seda', hielo: 'patin', desierto: 'miel', glam: 'clones', runa: 'bumeran' }[d.el]); V.stadium.excite = Math.max(V.stadium.excite, .3); if (d.p.idx === 0) store.d.career.techs = (store.d.career.techs || 0) + 1; break; }
      case 'superBounce': { const c = SUPERS[d.kind].col, G = { gigante: 1, meteoro: 1, petardo: .7, onda: .6 }[d.kind] || 0; V.shock(d.x, d.z, c, 1.3 + G * .7); if (V.set().effects) { V.F.superBote(d.kind, d.x, d.z, V.hdr(c)); V.X.sello(G ? 'tierra' : m.P[m.lastHitter].data.el, d.x, d.z, 2 + G, c, 1.5, G ? 8 : undefined); if (d.kind === 'meteoro') V.X.columna(2, d.x, d.z, 1.3, 5, c, 1.1); else if (d.kind === 'tornado') V.X.columna(1, d.x, d.z, 1.4, 5, c, 1.3); else if (d.kind === 'curva') V.X.columna(0, d.x, d.z, 1.1, 4.6, c, 1.1); else if (d.kind === 'patin') V.X.puas(d.x, d.z, 16, 1.9, 1.6, '#9fe0ff', '#eefaff', 1.2); else if (d.kind === 'gigante') V.X.puas(d.x, d.z, 16, 2.4, 1.8, '#a85a44', '#e0a878', 1.2); } V.lightUp(c, d.x, .8, d.z, 26); if (G) V.shake(.07 + G * .09); A.superBote(d.kind); break; }
      case 'techBounce': { const c = TECHS[d.el].col; V.shock(d.x, d.z, c, d.el === 'tierra' ? 1.8 : 1.1); V.blast(d.el, d.x, .12, d.z, 1.5); if (V.set().effects) V.X.desata(d.el, d.x, d.z, c); if (d.el === 'tierra') V.shake(.12); break; }
      case 'dash': { const a = V.av[d.p.slot]; if (a.goma) a.goma(-2.4); if (V.set().effects) V.F.put(10, d.p.x, .5, d.p.z, 0, 0, 0, .28, .3, V.hdr('#ffffff'), 2.6, 0, 1); } if (d.p.idx === 0) this.tally.dash++; A.slide(V.surface); V.puff(d.p.x, d.p.z, 12, 1.1); if (d.p.idx === 0) V.lines = Math.max(V.lines, .35); break;
      case 'charged': A.charged(); if (V.set().effects) { V.F.put(12, d.p.x, 1.4, d.p.z, 0, 0, 0, .5, .18, [1, 1, .9], .5, 0, 1); V.F.put(10, d.p.x, 1.2, d.p.z, 0, 0, 0, .3, .32, [1, .95, .7], 2.4, 0, 1); } V.av[d.p.slot].goma && V.av[d.p.slot].goma(1.6); V.shock(d.p.x, d.p.z, '#fff', .55); break;
      case 'counter': if (d.p.idx === 0) { this.tally.counters++; A.counter(d.n); if (d.n > 1) this.fxText('CONTRA ×' + d.n, 'ctr', d.p.x, 2.1, d.p.z); } break;
      case 'dive': if (d.p.idx === 0) this.tally.dives++; A.slide(V.surface); if (d.p.idx === 0) V.lines = Math.max(V.lines, .3); break;
      case 'broken': { const me = d.by.idx === 0; if (me) this.tally.broken++; V.spray(d.p.x, 1.2, d.p.z, 26, me ? '#ffd23a' : '#ff3a2a', '#ffffff', 9, 0, .5, 0, 9, 1.5, .5); A.broken(me); m.slow = Math.max(m.slow, .1); V.shake(.07); V.punch(.8, .7); V.shock(d.p.x, d.p.z, me ? '#ffd23a' : '#ff3a2a', 1.6); V.impacto(me ? '#ffd23a' : '#ff3a2a', .04); for (let i = 0; i < 12; i++) V.F.put(4, d.p.x, 1.3, d.p.z, (Math.random() - .5) * 9, 2 + Math.random() * 5, (Math.random() - .5) * 9, .09, .8, V.hdr(me ? '#fff0b0' : '#ffb0a0'), 0, 13, .5); if (V.set().effects) V.F.put(10, d.p.x, 1.2, d.p.z, 0, 0, 0, .5, .45, V.hdr(me ? '#ffd23a' : '#ff3a2a'), 2.8, 0, 1); this.fxText('¡ROTO!', me ? 'perfect' : 'late', d.p.x, 2.2, d.p.z); break; }
      case 'chance': A.chance(d.p.idx === 0); if (this.cfg.two) ui.hud.banner(`¡REMATA, ${d.p.data.short.toUpperCase()}!`, 'gold sm', .9); else if (d.p.idx === 0) ui.hud.banner('¡REMATA!', 'gold sm', .9); else ui.hud.banner('¡DEFIENDE!', 'bad sm', .9); V.stadium.excite = Math.max(V.stadium.excite, .5); break;
      case 'finisher': A.finisher(); V.shake(.16); V.punch(1.3, 1, '#e8203a'); V.shock(d.p.x, d.p.z, '#ffd23a', 1.2); if (d.p.idx === 0) this.tally.fins++; if (d.p.idx === 0) store.d.career.fins = (store.d.career.fins || 0) + 1; break;
      case 'saved': ui.hud.banner('¡SALVADA!', d.p.idx === 0 ? 'good sm' : 'neutral sm', 1.1); A.crowd('cheer', this.crowdK); A.applause(.6 * this.crowdK, 1.6); V.stadium.excite = 1; V.punch(.8, .8); if (d.p.idx === 0) this.tally.saves++; if (d.p.idx === 0) store.d.career.saves = (store.d.career.saves || 0) + 1; break;
      case 'techArmed': V.foco(.35, '#14102c'); A.ready(); break;
      case 'turno': if (d.p.idx === 0 && !this.cfg.two && d.p.mate && (d.cambio || Math.random() < .22)) this.fxText(pick(['¡Mía!', '¡La tengo!', '¡Voy yo!', '¡Déjamela!']), 'ctr', d.p.x, 2.2, d.p.z); else if (d.p.idx === 0 && !d.p.mate && d.cambio && !this.cfg.two) this.fxText('¡Tuya!', 'mine', d.p.x, 2.3, d.p.z); break;
      case 'superReady': if (d.p.idx === 0 && !d.p.mate) { A.ready(); ui.hud.superReady(); } break;
      case 'superArmed': A.ready(); break;
      case 'superNo': A.ui('back'); break;
      case 'whiff': if (d.p.idx === 0) A.whiff(); if (d.p.idx === 0) ui.hud.shot('No llegas', 'late'); break;
      case 'ring': { const me = d.p.idx === 0, c = d.gold ? '#ffd978' : SPIN_COL[d.type] || '#b8a0ff'; if (me) this.tally.aros++; A.ring(d.n, d.gold); V.ringHit(d.x, d.y, c); V.spray(d.x, d.y, 0, d.gold ? 34 : 20, c, '#fff', 8, 0, .1, -d.p.side * .6, 5, 1.3, .5); if (me || this.cfg.two) this.fxText(d.gold ? '¡ARO DE ORO!' : d.n > 1 ? 'ARO ×' + d.n : '¡ARO!', d.gold ? 'perfect' : 'ctr', d.x, d.y + .4, 0); V.stadium.excite = Math.max(V.stadium.excite, .2 + d.n * .1); break; }
      case 'zone': { const me = d.p.idx === 0; if (me) this.tally.zonas++; V.blast(d.el, d.x, .12, d.z, 1.7); V.shock(d.x, d.z, V.stadium.T.acc, 1.5); V.shake(.09); A.charged(); this.fxText({ agua: '¡CHARCO!', aire: '¡CORRIENTE!', fuego: '¡GÉISER!', tierra: '¡RAÍZ!', cosmos: '¡POZO!', hielo: '¡PLACA!', neon: '¡PANEL!', desierto: '¡ARENA!', piramides: '¡TRAMPA!', coloso: '¡REMOLINO!', setas: '¡BOING!', arrecife: '¡BURBUJA!' }[d.el], me ? 'tech ' + d.el : 'late', d.x, .8, d.z); break; }
      case 'sand': if (d.k) A.ui('tick'); else { A.sting('point'); ui.hud.banner('¡ÚLTIMA BOLA!', 'gold sm', 1.4, m.score.pts[0] === m.score.pts[1] ? 'Quien la gane, gana' : 'Cuando acabe este punto, se acabó'); } break;
      case 'tic': A.ui('tick'); if (d.k < 2) V.shock(m.ball.x, m.ball.z, '#ff5a2a', .5); break;
      case 'boom': A.finisher(); V.blast('fuego', d.x, d.y, d.z, 2.4); V.spray(d.x, d.y, d.z, 40, '#ffd23a', '#ff5a2a', 13, 0, .5, 0, 9, 2, .6); V.shock(d.x, d.z, '#ff8a2a', 2.6); V.shake(.24); V.punch(1.4, 1, '#ffffff'); this.fxText('¡BUM!', 'perfect', d.x, d.y + .6, d.z); if (d.l) store.d.tot.boom = (store.d.tot.boom || 0) + 1; break;
      case 'rule': ui.hud.banner(MODS[d.k].name.toUpperCase(), 'gold sm', 2, MODS[d.k].desc); A.sting('point'); break;
      case 'shield': ui.hud.banner('¡ESCUDO!', d.p.idx ? 'bad sm' : 'good sm', 1.2, 'Ese punto no cuenta'); A.finisher(); V.shock(d.p.x, d.p.z, '#6ab0ff', 1.8); break;
      case 'arc': this.arcEvent(d); break;
      case 'wallHit': A.hit('slice', .5, true, false); V.burst(d.x, d.y, d.z, '#fff0cf', .8); break;
      case 'arcOver': this.arcEnd(); break;
      case 'let': ui.hud.banner('RED', 'neutral', 1.2, 'Se repite'); A.call('fault'); break;
      case 'fault': ui.hud.banner('FALTA', 'warn', 1.1, d.net ? 'Red' : 'Segundo saque'); A.call('fault'); break;
      case 'serveReady': this.refresh(); ui.hud.serving(m.server === m.yo, d.second); break;
      case 'point': this.point(d); break;
      case 'pointDone': this.after(d).catch((e) => { if (!(e instanceof Stopped)) throw e; }); break;
    }
  }
  arcEvent(d) {
    const m = this.match, A = this.audio, ui = this.ui, V = this.view, b = d.b, z = WALL.z + .3; ui.hud.score(m); if (d.k === 'break' || d.k === 'target') this.refresh();
    switch (d.k) {
      case 'break': { const c = b.k === 'oro' ? '#ffd23a' : b.k === 'bomba' ? '#ff5a2a' : '#fff0cf'; V.spray(b.x, b.y, z, 16, c, V.stadium.T.acc || '#ff8a2a', 8, 0, .4, .8, 12, 1.8, .6); V.burst(b.x, b.y, z, c, 1.2); V.shake(b.k === 'bomba' ? .16 : .05); if (b.k === 'bomba') { V.blast('fuego', b.x, b.y, z, 1.8); V.punch(.9, .6); A.finisher(); } else if (b.k === 'oro') A.ring(4, true); else A.ring(Math.min(6, m.combo)); this.fxText('+' + d.g, m.combo > 3 ? 'ctr' : 'mine', b.x, b.y, z); V.stadium.excite = Math.max(V.stadium.excite, .2 + m.combo * .06); if (m.combo === 5 || m.combo === 10 || m.combo === 20) { ui.hud.banner('RACHA ×' + m.combo, 'gold sm', .9); A.crowd('cheer', .8); } break; }
      case 'crack': V.spray(b.x, b.y, z, 8, '#d8dcec', '#ffffff', 5, 0, .3, .8, 9, 1); A.bounce('hard', 9, false); this.fxText('+20', 'mine', b.x, b.y, z); break;
      case 'target': V.spray(d.x, d.y, z, d.c ? 26 : 14, d.c ? '#ffd23a' : '#ff8a7a', '#ffffff', 8, 0, .4, .8, 9, 1.6, .5); V.burst(d.x, d.y, z, '#fff0cf', d.c ? 1.8 : 1.1); V.shock(d.x, z, '#ffd23a', d.c ? 1.2 : .7, .03); A.ring(Math.min(6, m.combo), d.b.gold || d.c); this.fxText((d.c ? '¡CENTRO! +' : '+') + d.g, d.c ? 'ctr' : 'mine', d.x, d.y, z); if (d.b.gold) ui.hud.banner('+4 SEGUNDOS', 'good sm', .8); break;
      case 'heart': ui.hud.banner('+1 VIDA', 'good sm', 1); break;
      case 'gap': A.whiff(); this.fxText(m.arc === 'bloques' ? 'Hueco' : 'Fuera', 'late', d.x, d.y, z); break;
      case 'lose': A.crowd('groan', .5); ui.hud.banner(d.over ? 'SE ACABÓ' : d.how === 'net' ? 'RED' : d.how === 'out' ? 'FUERA' : 'SE ESCAPA', 'bad', d.over ? 1.6 : .9, d.over ? '' : m.arc === 'bloques' ? (m.lives === 1 ? 'Queda 1 vida' : `Quedan ${m.lives} vidas`) : '−3 segundos'); break;
      case 'clear': A.sting('set'); A.crowd('cheer', 1); A.applause(.8, 2); V.stadium.excite = 1; V.punch(1, .8); ui.hud.banner('¡MURO CAÍDO!', 'gold', 1.6); break;
      case 'level': A.sting('point'); ui.hud.banner('MURO ' + d.lv, 'neutral', 1.1); break;
      case 'tick': A.ui('tick'); break;
      case 'time': A.sting('match'); A.crowd('cheer', 1); ui.hud.banner('¡TIEMPO!', 'gold', 1.6); break;
    }
  }
  arcEnd() { const m = this.match; this.input.on = false; m.phase = 'over'; this.audio.drums(0); this.onEnd({ arc: m.arc, me: this.cfg.me, pt: m.pt, lv: m.lv, broke: m.broke, best: m.best, tally: this.tally, longest: m.longest, won: false, pts: [m.broke, 0] }); }
  fxText(txt, cls, x, y, z) { const q = this.view.project(x, y + .5, z, this._pt); if (q.ok) this.ui.hud.float(txt, cls, q.x, q.y); }
  point(d) { this.dlv = 0; this.view.recEnd = this.view.t; if (this.match) this.refresh(); this.audio.drums(0); if (this.match.jefe) this.golpeJefe(d);
    const m = this.match, A = this.audio, ui = this.ui, me = d.w === 0 || !!this.cfg.two, K = this.crowdK, lv = d.res.level, V = this.view; this.input.flush(); this.input2.flush(); if (d.w === 0 && m.lastShot && m.lastHitter === 0 && d.how === 'winner') this.tally.win = m.lastShot.type; let sub = '';
    if (d.kind === 'df') { ui.hud.banner('DOBLE FALTA', 'bad', 1.6); A.call('df'); A.crowd('groan', .6 * K); }
    else if (d.kind === 'ace') { ui.hud.banner('ACE', me ? 'gold' : 'neutral', 1.7, Math.round(m.lastShot.speed * 3.6) + ' km/h'); A.sting('ace'); A.crowd('cheer', K); A.applause(.9 * K, 2.4); }
    else if (d.label === 'WINNER') { ui.hud.banner(m.lastShot && m.lastShot.fin ? (me ? '¡DEMOLIDO!' : 'REMATE') : me ? pick(['¡TOMA!', '¡IMPARABLE!', '¡BRUTAL!']) : 'PUNTAZO', me ? 'good' : 'neutral', 1.5); A.crowd('cheer', (.5 + Math.min(.5, d.rally * .05)) * K); A.applause(.75 * K, 2); }
    else if (d.label === 'BOOM') { ui.hud.banner(me ? '¡LE ESTALLA!' : '¡TE ESTALLA!', me ? 'good' : 'bad', 1.5); A.crowd('cheer', .8 * K); A.applause(.7 * K, 2); }
    else { if (d.label === 'OUT') A.call('out'); sub = ''; ui.hud.banner(d.label === 'OUT' ? 'FUERA' : d.kind === 'unret' ? 'SAQUE GANADOR' : 'RED', me ? 'good' : 'bad', 1.4, sub && d.label ? sub : ''); if (d.kind === 'unforced') A.crowd('groan', .45 * K); A.applause((d.rally > 6 ? .7 : .35) * K, 1.7); }
    V.stadium.excite = clamp(.18 + d.rally * .035 + (lv ? .3 : 0), 0, 1); { const big = lv || d.label === 'WINNER' || d.kind === 'ace' || d.rally > 9; V.stadium.reac(d.w, big ? 1 : .72, lv ? (lv === 'match' ? 9 : 4.5) : d.rally > 12 ? 3 : 0); if (big && V.set().effects) V.stadium.tira(V.F, KF, d.w, V.hdr(ELEMENTS[m.P[d.w].data.el].lite), lv ? 60 : 26); } if (lv || d.label === 'WINNER' || d.kind === 'ace') V.confeti(ELEMENTS[m.P[d.w].data.el].col, lv === 'match'); this.ui.hud.score(m);
    this.ui.hud.rally(0); if (lv && !(m.score.king)) { const nm = this.nm(d.w); setTimeoutSafe(this, 1.05, () => { if (lv === 'match') { ui.hud.banner('¡PARTIDO!', 'gold', 3, nm); A.sting(me ? 'match' : 'lose'); } else if (lv === 'set') { ui.hud.banner('SET', 'gold', 2, nm); A.sting('set'); } else { ui.hud.banner('JUEGO', me ? 'good' : 'neutral', 1.5, nm + (d.broke ? ' · break' : '')); A.sting('game'); } A.applause((lv === 'match' ? 1.2 : .8) * K, lv === 'match' ? 6 : 3); A.crowd('cheer', K); }); }
    this.down = Math.max(this.down, m.stats[1].pts - m.stats[0].pts); const c = store.d.career; c.pointsPlayed++; if (d.w === 0) c.pointsWon++; c.longest = Math.max(c.longest, d.rally);
  }
  /** Daño en la barra del jefe o corazón perdido */
  golpeJefe(d) { const m = this.match, G = this.view.av[1], s = m.score; m.jefe.end(); if (d.w === 0) { const n = s.dmg; G.hit(.7 + n * .3); if (n > 1) this.view.impacto('#ffd23a', .05); if (this.view.set().effects) this.view.F.golpe(G.x, 8.5, -16, [1, .85, .35], 5 + n, 0, .2, .3); this.view.spray(G.x, 9, -17, 30 + n * 14, '#ffd23a', '#ffffff', 13, 0, .3, .4, 7, 2.2, .7); this.view.shock(G.x, -16, '#ffd23a', 2 + n * .5); this.fxText('−' + n, 'perfect', G.x, 10.5, -16); if (n > 1) this.view.shake(.12 * n); } else { this.view.punch(.8, .3, '#ff3a5a'); } }
  async after(d) {
    const m = this.match, ui = this.ui, S = store.d.settings, lv = d.res.level; this.input.on = false; 
    if (!this.quick && S.replays && d.kind !== 'df' && ((d.how === 'winner' && m.lastShot && m.lastShot.sup) || d.rally > 13 || (lv === 'match' && d.how === 'winner'))) { if (this.view.startReplay(Math.min(5.2, 1.6 + d.rally * .5), m.P[d.w].side * -1, m.points % 2)) { ui.hud.replay(true); await this.wait(12); if (this.view.replay) { this.view.replay = null; this.view.setCam('play'); } ui.hud.replay(false); } }
    if (lv === 'match') return this.finish(); if (m.jefe && m.jefe.check()) await this.fase();
    if (d.res.swap || lv === 'set') await this.changeover(lv === 'set', d.res.swap);
    if (d.res.tbStart) { ui.hud.banner('TIE-BREAK', 'gold', 2, m.score.tbTarget === 10 ? 'A 10 puntos' : ''); await this.wait(1.6); }
    this.nextPoint();
  }
  async changeover(set, swap) {
    const m = this.match, ui = this.ui; await ui.fade(true); m.all.forEach((p) => p.rest(set ? .5 : .3)); m.applySides(); m.phase = 'walk'; m.all.forEach((p, k) => { const i = p.idx; p.stop(); p.swing = null; p.mood = null; p.x = -6.7 - (k > 1 ? 1.1 : 0); p.z = p.side * (2.2 + (k > 1 ? 1.3 : 0)); p.goal = { u: p.side * -1.2 * (i ? -1 : 1) + (k > 1 ? 2.4 : 0), v: 11.6 }; }); m.ball.live = false; m.ball.x = -7.1; m.ball.y = .55; m.ball.z = .9; m.ball.vx = m.ball.vy = m.ball.vz = 0;
    this.view.setCam('change'); this.audio.ambient(.7 * this.crowdK); ui.hud.show(true); ui.hud.breakCard(m, set, swap); await ui.fade(false); await this.wait(set ? 4 : 2.6); ui.hud.breakCard(null);
  }
  async finish() {
    const m = this.match, w = m.score.winner; if (w === 0 && !this.cfg.two) { const V = store.d.vic || (store.d.vic = {}); V[this.cfg.me] = (V[this.cfg.me] || 0) + 1; } if (m.jefe) { m.phase = 'over'; m.jefe.end(); const G = this.view.av[1]; this.ui.hud.score(m); this.view.setCam('gig', { dur: 1.2 }); if (w === 0) { G.stun = 1; await this.wait(.5, false); G.ruge(1.2); this.ruge(); await this.wait(1.1, false); G.cae(); for (let i = 0; i < 6; i++) { if (i === 3) this.view.impacto('#ffd23a', .07); this.view.blast(m.P[1].data.el, G.x + (i - 1.5) * 3, 2 + i, -17, 2.6); this.view.shake(.25); this.audio.finisher(); await this.wait(.36, false); } if (this.view.esc) this.view.esc.sale(); this.view.confeti(ELEMENTS[m.P[0].data.el].col, true); } else { G.ruge(2); this.ruge(); await this.wait(2, false); } } m.phase = 'over'; m.all.forEach((p) => { p.mood = { k: p.idx === w ? 'win' : 'sad', t: m.now }; }); if (m.doble) { const [a, b] = m.eq[w]; m.P[w] = a; b.x = a.x + 1.5; b.z = a.z - a.side * .4; b.stop(); } { const g = m.P[w]; if (!m.jefe || !w) { g.z = g.side * Math.max(7.8, Math.abs(g.z)); g.x = clamp(g.x, -4.2, 4.2); g.stop(); } } this.view.setCam('win', { i: w }); this.audio.crowd('cheer', this.crowdK); this.view.stadium.excite = 1; this.ui.hud.show(false); const iv = this.time; this.cheer = iv + 7; await this.wait(this.quick ? 2 : 5.2);
    if (this.quick) { this.input.on = false; this.input2.on = false; { const c = store.d.career, a = m.stats[0]; c.aces += a.aces; c.winners += a.winners; c.topServe = Math.max(c.topServe, Math.round(a.top)); } this.onEnd({ venue: this.cfg.venue, hp: m.score.jefe ? [...m.score.hp] : null, max: m.score.max, fase: m.jefe ? m.jefe.f : 0, won: w === 0, score: m.score.fin, pts: m.score.fin, down: this.down, text: `${m.score.fin[w]}-${m.score.fin[1 - w]}`, tally: this.tally, stats: m.stats, longest: m.longest, me: this.cfg.me, rival: this.cfg.rival, ...this.duos() }); return; }
    if (this.cfg.two) { this.input.on = this.input2.on = false; this.onEnd({ two: true, ...this.duos(), me: this.cfg.me, rival: this.cfg.rival, won: w === 0, score: m.score.text(w), sets: m.score.sets, setsWon: m.score.won, tbs: m.score.tbs, stats: m.stats.map((s) => ({ ...s })), longest: m.longest, slam: null, level: 'normal' }); return; }
    const st = m.stats, r = { ...this.duos(), me: this.cfg.me, rival: this.cfg.rival, won: w === 0, score: m.score.text(w), sets: m.score.sets, setsWon: m.score.won, tbs: m.score.tbs, stats: st.map((s) => ({ ...s })), longest: m.longest, tally: this.tally, pts: st.map((q) => q.pts), down: this.down, surface: this.cfg.venue, venue: this.cfg.venue, slam: this.cfg.slam || null, round: this.cfg.round || null, level: this.cfg.difficulty, minutes: Math.max(1, Math.round(this.played / 60)), date: new Date().toLocaleDateString('es-ES') };
    const c = store.d.career, a = st[0]; c.played++; if (r.won) c.won++; c.aces += a.aces; c.df += a.df; c.winners += a.winners; c.ue += a.ue; c.topServe = Math.max(c.topServe, Math.round(a.top)); const bp = c.byPlayer[r.me] || (c.byPlayer[r.me] = { p: 0, w: 0 }); bp.p++; if (r.won) bp.w++;
    store.d.history.unshift({ me: r.me, rival: r.rival, won: r.won, score: r.score, surface: r.surface, slam: r.slam, round: r.round, level: r.level, date: r.date }); store.d.history.length = Math.min(store.d.history.length, 40); store.save();
    this.input.on = false; this.onEnd(r);
  }
  nm(i) { const m = this.match; return m.doble ? `${m.all[i].data.short} y ${m.all[i + 2].data.short}` : m.P[i].data.short; }
  duos() { const c = this.cfg; return c.doble ? { doble: true, coop: !!c.coop, pareja: c.pareja, rival2: c.rival2 } : {}; }
  pause(v) { if (!this.match || this.demo) return; this.audio.drums(v ? 0 : this.dlv || 0); this.paused = v; this.input2.on = !v && !!this.cfg.two; this.input2.flush(); this.input2.down.clear(); this.input.on = !v && ['serve', 'toss', 'rally', 'setup', 'dead'].includes(this.match.phase); this.input.flush(); this.input.down.clear(); }
  update(dt) {
    if (this.hub) { this.view.framePlaza(dt, this.ui.hubInput()); this.ui.hubTick(); return; }
    if (!this.running || !this.match) return; if (this.paused) { this.view.frame(0, this.match); return; }
    this.time += dt; if (!this.demo) this.played += dt; const m = this.match; this.input.update(dt); if (!this.view.replay) m.update(dt);
    for (let i = this.waits.length - 1; i >= 0; i--) { const w = this.waits[i]; if (w.t <= this.time) { this.waits.splice(i, 1); w.res(); } }
    if (this.grada && this.match && this.grada.m === this.match && this.view.stadium === this.grada.s && !this.paused) this.grada.update(dt || 0);
    if (!this.match) return; this.audio.lluvia(this.view.clima && !this.paused ? this.view.clima.s.pre : 0, this.view.clima ? this.view.clima.tipo : ''); if (this.rise) { const G = this.view.av[1], R = this.rise; if (G && G.gig) { G.sube += Math.sign(R.to - G.sube) * Math.min(Math.abs(R.to - G.sube), dt * R.k * .7); if (Math.abs(R.to - G.sube) > .02) { this.view.shake(.10); this.view.puff((Math.random() - .5) * 12, -15.5, 3, 2.2); } } } if (!this.demo) this.ui.hud.live(m, this.view, this.input); if (this.cheer > this.time && this.view.stadium) this.view.stadium.excite = 1; this.view.frame(dt, m);
  }
}
class Stopped extends Error {}
function setTimeoutSafe(g, s, f) { g.wait(s, false).then(f).catch(() => {}); }
export { LEVELS };
