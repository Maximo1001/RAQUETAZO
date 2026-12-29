// Motor de partido: fases, reglas del punto, saque, faltas y estadísticas. No depende de gráficos ni de DOM.
import { ULTI } from './data/ultis.js';
import { AIRE, setGravity, makeBall, makeTraj, predict, step, SURFACES, SUB, inSingles, inBox, COURT, speedOf, R, ZONES, inZone } from './physics.js';
import { Player } from './player.js';
import { Score } from './scoring.js';
import { AIBrain, HumanBrain } from './ai.js';
import { strike, strikeServe, resolveType, LEAD, BEATS } from './shots.js';
import { clamp, rnd, damp } from './util.js';
import { bless } from './data/perks.js';
import { caracter, DEBIL } from './data/caracter.js';
import { Jefe } from './jefes.js';
import { dobles, ANCHO } from './dobles.js';

const DT = 1 / 120;
export const TOSS = { vy: 5.55, ideal: .79, y: 1.55 };
const newStats = () => ({ aces: 0, df: 0, winners: 0, ue: 0, fe: 0, pts: 0, s1: 0, s1in: 0, s1w: 0, s2: 0, s2w: 0, bp: 0, bpw: 0, top: 0, net: 0, netw: 0, perfect: 0, shots: 0, dist: 0 });

const pickRule = (no) => { const L = ['turbo', 'luna', 'super', 'roto', 'bomba'].filter((k) => k !== no); return L[Math.floor(Math.random() * L.length)]; };
export class Match {
  /** cfg: {a, b (datos de jugador), surface, bestOf, format, finalTB, level, input|null, settings, levelA} */
  constructor(cfg) {
    ANCHO(cfg.doble); this.cfg = cfg; this.surf = SURFACES[cfg.surface]; this.wheel = cfg.mod === 'ruleta'; this.mod = this.wheel ? pickRule() : cfg.mod || 'normal'; AIRE.x = 0; AIRE.pozo = null; setGravity(this.surf.g * (this.mod === 'luna' ? .6 : 1)); this.score = new Score(cfg);
    this.P = [new Player(cfg.a, 0, 1), new Player(cfg.b, 1, -1)];
    this.ball = makeBall(); this.traj = makeTraj(); this.now = 0; this.acc = 0; this.scale = cfg.scale || .82;
    this.brain = [cfg.input ? new HumanBrain(this.P[0], cfg.input, this, cfg.settings) : new AIBrain(this.P[0], cfg.levelA || cfg.level, this), cfg.input2 ? new HumanBrain(this.P[1], cfg.input2, this, cfg.settings) : new AIBrain(this.P[1], cfg.level, this)];
    this.all = [...this.P]; this.yo = this.P[0]; this.all.forEach((p, i) => { p.slot = i; p.br = this.brain[i]; if (p.br.in) p.h = i; });
    this.stats = [newStats(), newStats()]; this.phase = 'idle'; this.t = 0; this.second = false; this.rally = 0; this.longest = 0; this.lastShot = null; this.lastHitter = 0;
    this.listeners = []; this.dead = null; this.points = 0; this.log = [];
    this.dom = 0; this.broken = -1; this.chance = -1; this.arcade = !!cfg.input; this.supers = !cfg.settings || cfg.settings.supers !== false; this.slow = 0; if (cfg.input) this.P[0].arcade = this.arcade; if (cfg.input2) this.P[1].arcade = true; this.two = !!cfg.input2; this.vivo = cfg.vivo !== false; this.aros = cfg.aros !== false; this.ring = null; ZONES.el = this.vivo ? cfg.surface : null; ZONES.list = []; this.clock = this.score.time; this.g0 = this.P.map((p) => p.gain); if (this.mod === 'super') this.P.forEach((p) => { p.gain = 3.4; p.sup = .6; }); bless(this, 0, cfg.perks); bless(this, 1, cfg.rperks); this.H = []; this.exN = 0; this.debil = !cfg.input2 && !cfg.arc && (cfg.input || cfg.sim) ? caracter(cfg.b.id).d : null; this.et = 0; if (cfg.eterno) { this.supers = false; this.debil = null; } this.jefe = cfg.jefe ? new Jefe(this, cfg.jefe, cfg.level) : null; if (cfg.doble) this.montaDobles(cfg);
  }
  /** La ruleta cambia la regla en vivo */
  setRule(k) { this.mod = k; setGravity(this.surf.g * (k === 'luna' ? .6 : 1)); this.P.forEach((p, i) => { p.gain = k === 'super' ? 3.4 : this.g0[i]; if (k === 'super') p.sup = Math.max(p.sup, .5); }); this.emit('rule', { k }); }
  /** Reloj de arena: corre mientras la bola está viva; al vaciarse se acaba el punto en juego y nada más */
  sand(dt) { const s = this.score; if (s.out) return; const a = Math.ceil(this.clock); this.clock -= dt / this.scale; if (this.clock <= 0) { this.clock = 0; s.out = true; this.emit('sand', { k: 0 }); } else if (this.clock < 6 && Math.ceil(this.clock) !== a) this.emit('sand', { k: Math.ceil(this.clock) }); }
  /** Mecha de la bola bomba: avisa cada vez más deprisa y estalla */
  burn(dt) { this.fuse -= dt; this.tic -= dt; if (this.fuse <= 0) { const b = this.ball, l = Math.sign(b.z || 1) === this.P[0].side ? 0 : 1; this.emit('boom', { x: b.x, y: b.y, z: b.z, l }); b.vx *= .1; b.vz *= .1; b.vy = 5; this.endPoint(1 - l, 'bomba'); } else if (this.tic <= 0) { this.tic = Math.max(.09, this.fuse * .14); this.emit('tic', { k: this.fuse }); } }
  /** Punto débil del rival: si le das donde le duele, pierde dominio y su siguiente golpe sale peor */
  hitWeak(p) { const o = this.P[1 - p.idx]; if (!this.debil || p.idx || this.phase !== 'rally' || this.broken >= 0 || this.exAt === this.rally) return; this.exAt = this.rally; const n = ++this.exN, g = [.15, .11, .08, .06][Math.min(3, n - 1)] * (o.v < 7 ? 1.7 : 1); this.dom = clamp(this.dom + g, -1, .999); this.brain[1].hurt(n); this.emit('weak', { p: o, n, k: this.debil }); }
  checkWeak(p, r) { if (p.idx || !this.debil) return; this.H.push({ t: r.type, x: r.target.x }); const D = DEBIL[this.debil]; if (r.type === 'serve' || r.weak || r.fin || !D.ok) return; if (D.ok(this, r, p, this.P[1], this.H.filter((q) => q.t !== 'serve'))) this.hitWeak(p); }
  on(f) { this.listeners.push(f); }
  emit(type, d) { for (const f of this.listeners) f(type, d || {}); }
  get heat() { return this.mod === 'turbo' ? clamp((this.rally - 1) * .14, 0, 1) : clamp((this.rally - 5) * .09, 0, 1); }
  get server() { return this.P[this.score.server]; }
  get receiver() { return this.P[1 - this.score.server]; }

  // ---------- Preparación del punto ----------
  setupPoint(instant) {
    if (this.wheel && this.points && this.points % 3 === 0 && this.wp !== this.points) { this.wp = this.points; this.setRule(pickRule(this.mod)); }
    if (this.doble) this.turnoSaque(); const sv = this.server, rc = this.receiver, d = this.score.right ? 1 : -1;
    this.all.forEach((p) => { p.swing = null; p.prep = 0; p.mood = null; p.pose = 'ready'; p.dashT = 0; p.slowT = 0; p.downT = 0; p.dive = null; p.chg = 0; p.streak = 0; p.techOn = false; p.dashN = Math.min(p.dashM, p.dashN + 1); });
    this.H = []; this.exN = 0; this.exAt = -1; if (this.jefe) this.jefe.point(); this.ring = null; this.all.forEach((p) => { p.rc = 0; p.rn = 0; }); if (this.vivo) { const x = rnd(-2.7, 2.7), z = rnd(7.7, 9.6), s = Math.random() < .5 ? 1 : -1; ZONES.el = this.cfg.surface; { const rz = (q) => 1.45 * this.P.find((p) => p.side !== Math.sign(q)).zoneK; ZONES.list = [{ x, z, r: rz(z), s }, { x: -x, z: -z, r: rz(-z), s: -s }]; }; this.zt = this.now; }
    const deep = Math.max(12.3, 12.6 + (sv.st.srv - 85) * .055 + (this.surf.like === 'clay' ? 1 : this.surf.like === 'grass' ? -.2 : 0) + (rc.data.style.deep - 12.8) * .45) - (this.second ? .9 : 0);
    sv.goal = { u: d * .55, v: COURT.L + .12 }; rc.goal = { u: d * 3.55, v: deep };
    this.fuse = rnd(6, 12.5); this.tic = .6; this.dom = 0; this.broken = -1; this.chance = -1; this.phase = 'setup'; this.t = 0; this.ball.live = false; this.toss = null; this.let = false;
    this.all.forEach((p) => p.br.newPoint ? p.br.newPoint() : 0);
    if (instant) { this.all.forEach((p) => { p.u = p.goal.u; p.v = p.goal.v; p.stop(); }); }
  }
  beginServe() {
    this.all.forEach((p) => { p.stop(); p.goal && ((p.u = p.goal.u), (p.v = p.goal.v)); p.goal = null; });
    this.phase = 'serve'; this.t = 0; this.toss = null; this.charge = -1; this.rally = 0; this.lastShot = null; this.touched = false; this.bounces = 0; this.netTouched = false;
    this.server.pose = 'serve'; this.receiver.pose = 'ready';
    this.boxSign = this.score.right ? -this.server.side : this.server.side;
    this.aiServeAt = rnd(.55, .85); this.all.forEach((p) => p.br.in && p.br.in.flush());
    this.isPressure = this.score.pressure();
    this.emit('serveReady', { server: this.score.server, second: this.second });
  }
  /** Mantiene la bola en la mano (o botándola) antes del lanzamiento */
  holdBall(dt) {
    const p = this.server, b = this.ball, f = -p.side;
    const hx = p.x - p.hand * .3 * p.side, hz = p.z + f * .42;
    const prev = this.dribY || 0, cyc = (this.t % .62) / .62, on = this.t < 1.05 && this.charge < 0 && !this.toss;
    this.dribY = on ? 1 - Math.abs(cyc * 2 - 1) : 0;
    b.x = b.px = hx; b.z = b.pz = hz; b.y = b.py = on ? .98 - this.dribY ** 1.5 * .94 : 1.12; b.vx = b.vy = b.vz = 0;
    if (on && prev > .93 && this.dribY <= prev && !this.dribHit) { this.dribHit = true; this.emit('dribble', { x: b.x, z: b.z }); }
    if (this.dribY < .5) this.dribHit = false;
  }
  doToss() {
    const p = this.server, b = this.ball;
    b.x = b.px = p.x + p.hand * .12 * p.side; b.z = b.pz = p.z - p.side * .5; b.y = b.py = TOSS.y; b.vx = 0; b.vz = 0; b.vy = TOSS.vy - (1 - this.surf.g) * 9.81 * TOSS.ideal / 2; b.wx = b.wy = b.wz = 0;
    this.toss = { t0: this.now }; this.phase = 'toss'; this.emit('toss', {});
  }
  updateServe(dt) {
    const p = this.server, ai = !this.brain[p.idx].in, I = this.brain[p.idx].in;
    const rc = this.receiver; rc.move(0, 0, false, dt, this.surf); if (this.doble) this.esperan(dt);
    if (this.phase === 'serve') {
      this.holdBall(dt);
      if (ai) {
        p.move(0, 0, false, dt, this.surf);
        if (this.t > this.aiServeAt) { this.plan = this.brain[p.idx].serveChoice(); this.doToss(); }
      } else {
        const d = this.score.right ? 1 : -1, nu = p.u + I.du * dt * 1.6;
        p.vx = p.vz = 0; if (this.charge < 0) p.u = d > 0 ? clamp(nu, .12, 3.6) : clamp(nu, -3.6, -.12);
        // Una tecla lanza la bola y saca sola; la dirección se elige mientras sube
        let q; while ((q = I.take())) if (q.k === 'down' && q.shot !== 'super' && q.shot !== 'tech' && q.shot !== 'dash' && this.t > .2) { const k = q.shot; this.serveKind = this.second ? 'kick' : { top: 'kick', lob: 'kick', slice: 'slice', drop: 'slice', flat: 'flat' }[k] || 'flat'; this.plan = { power: this.second ? .5 : .85 }; I.resetAim(); this.doToss(); return; }
      }
      return;
    }
    // Bola en el aire
    const el = this.now - this.toss.t0;
    if (!p.swing) {
      if (ai) { if (el >= TOSS.ideal + this.plan.dev - LEAD) this.startServeSwing(p, this.plan.dev); }
      else { I.aimKeys(dt); if (el >= TOSS.ideal - LEAD) this.startServeSwing(p, 0); }
    } else if (!ai) I.aimKeys(dt);
    step(this.ball, dt / 2, this.surf); step(this.ball, dt / 2, this.surf);
    if (p.swing && this.now >= p.swing.tc) this.serveContact(p);
  }
  startServeSwing(p, dev) { p.swing = { kind: 'serve', shot: 'serve', tc: this.now + LEAD, c: { x: this.ball.x, y: 2.7, z: this.ball.z }, h: 1, hit: false, dev }; }
  serveContact(p) {
    const b = this.ball, I = this.brain[p.idx].in, sw = p.swing; sw.hit = true; sw.c = { x: b.x, y: b.y, z: b.z };
    const dev = clamp(sw.dev, -.25, .25);
    const q = I ? { serve: this.serveKind, tu: I.ax, td: .3 + I.ay * .5, power: this.plan.power, errMul: this.second ? .1 : .34 } : this.plan;
    if (this.jefe) this.jefe.pre(p, true); const r = strikeServe(p, b, { ...q, dev, deuce: this.score.right, second: this.second });
    const st = this.stats[p.idx]; if (this.second) st.s2++; else st.s1++;
    st.top = Math.max(st.top, r.speed * 3.6);
    this.phase = 'rally'; b.live = true; this.pushDom(p, r, {}, {}); this.afterHit(p, r, { tu: q.tu });
    this.emit('hit', { p, r, serve: true, power: r.speed / 62, x: b.x, y: b.y, z: b.z });
  }

  // ---------- Peloteo ----------
  /** Estirada: el cuerpo entero hacia la bola. Salva el punto, pero deja en el suelo un instante */
  startDive(p, c) { p.dive = { t: this.now, s: Math.sign(c.du) || 1, d: Math.max(0, Math.abs(c.du) - 1.15), f: c.f || 0, k: 0 }; p.downT = .62 * p.alza; this.emit('dive', { p }); }
  /** Dominio del punto, de -1 (rival) a 1 (jugador 0). Al llenarse, el otro queda roto y entrega la bola */
  pushDom(p, r, req, q) {
    if (this.cfg.eterno) return;
    const o = this.doble ? this.cerca(1 - p.idx, r.target.x, r.target.z) : this.P[1 - p.idx], sg = p.idx ? -1 : 1, lv = this.brain[p.idx].L; let g = 0;
    if (r.type === 'serve') g = clamp((r.speed - 40) / 22, 0, 1) * .16;
    else if (q.fin) { this.dom = sg * .3; return; }
    else if (!q.weak && r.type !== 'def') {
      const dx = r.target.x - (o.x + o.vx * .22), dz = r.target.z - o.z, run = clamp(Math.hypot(dx, dz * .35) / 6.4, 0, 1);
      g = .035 + run * .17 + (req.chg || 0) * .12 + (q.counter ? .1 + Math.min(3, p.streak - 1) * .035 : 0) + (r.tech ? .2 : 0) + (r.sup ? .8 : 0) + (r.type === 'volley' || r.type === 'smash' ? .09 : 0) - r.stretch * .12;
      if (r.type === 'slice' && this.dom * sg < 0) g += .07; // el cortado es el golpe para respirar
    }
    g = Math.max(0, g) * (this.mod === 'roto' ? 2 : this.two ? 1.6 : 1.1) * p.domK * (1 + .7 * this.heat) * (lv ? lv.dom : 1); this.dom = clamp(this.dom + sg * g, -1, 1); if (q.clash) this.dom = clamp(this.dom + sg * .45, -1, 1); r.gain = g;
    if (this.dom * sg >= 1 && this.broken < 0) { this.broken = 1 - p.idx; o.hurt = this.now; this.emit('broken', { p: o, by: p }); }
  }
  swingAt(p, c, req, tc) {
    const kind = c.du * p.hand >= 0 ? 'fh' : 'bh';
    p.swing = { kind, shot: req.type, tc: tc || c.t, c: { x: c.x, y: c.y, z: c.z }, h: kind === 'fh' ? 1 : -1, hit: false, req, air: c.air };
    const pre = resolveType(req.type, { air: c.air, y: c.y, stretch: 0 });
    if (req.sup) p.swing.sup = req.sup; if (this.chance === p.idx && req.type !== 'drop' && req.type !== 'lob') p.swing.big = 1;
    p.swing.anim = pre === 'smash' || (req.rem && req.type !== 'drop' && req.type !== 'lob') ? 'smash' : pre === 'volley' ? 'volley' : req.type;
  }
  /** Últimos pasos de ajuste mientras se golpea */
  settle(p, dt) {
    if (p.dive) { const D = p.dive, v = D.d / LEAD; p.vx = D.s * p.side * v; p.vz = D.f / LEAD * p.side; p.x += p.vx * dt; p.z += p.vz * dt; p.v = Math.max(.7, p.v); return; }
    const c = p.swing.c, du = c.x * p.side - p.u, h = Math.sign(du) || 1, want = c.x * p.side - h * .78, e = want - p.u;
    p.vx = damp(p.vx, clamp(e * 7, -2.6, 2.6) * p.side, 9, dt); p.vz = damp(p.vz, clamp((c.z * p.side + .42 - p.v) * 5, -1.8, 1.8) * p.side, 7, dt);
    p.x += p.vx * dt; p.z += p.vz * dt; p.v = Math.max(.7, p.v);
  }
  contact(p) {
    const b = this.ball, sw = p.swing, req = sw.req; sw.hit = true;
    if (this.phase !== 'rally' || this.lastHitter === p.idx) return;
    const du = b.x * p.side - p.u, dv = b.z * p.side - p.v, a = Math.abs(du);
    const dive = !!p.dive, reach = p.rx + p.alc + (dive ? 2.6 + p.palo : p.arcade ? 2.45 : 1.98 + (p.data.height - 185) * .003);
    if (a > reach || Math.abs(dv) > (req.rem ? 2 : 1.35) || b.y > 3.05 || b.z * p.side < -.05) { this.emit('whiff', { p }); if (p.br && p.br.falla) p.br.falla(req); return; }
    const jam = a < .32 ? (.32 - a) * 1.6 : 0;
    if (this.mod === 'luna') req.errMul = (req.errMul || 1) * .55; const stretch = clamp((a - 1.05 - p.alc) / .9 + jam * .6 + Math.max(0, .35 - b.y) * .6, 0, 1);
    const kind = du * p.hand >= 0 ? 'fh' : 'bh', air = this.bounces === 0;
    const hs = this.lastShot && this.lastShot.sup; if (hs) req.errMul = (req.errMul || 1) * (this.P[1 - p.idx].arcade ? 1.7 : 1.35);
    if (p.nerv) { req.errMul = (req.errMul || 1) * (1 + p.nerv); p.nerv = 0; } if (req.sup) { p.sup = p.keep; p.supOn = false; } if (p.edge && Math.abs(req.tu) > .5) { req.errMul = (req.errMul || 1) * .45; req.k = (req.k || 1) * 1.06; }
    if (req.tech && p.sup < p.tc) req.tech = null; if (hs === undefined && this.lastShot && this.lastShot.tech && !p.arcade) req.errMul = (req.errMul || 1) * 1.25;
    const L0 = this.lastShot, weak = this.broken === p.idx && !req.sup, fin = this.chance === p.idx && !weak && !dive && (req.sup || (p.arcade ? req.type !== 'drop' && req.type !== 'lob' && (req.rem || b.y > 1.4) : req.type === 'flat' || req.type === 'top' || req.type === 'smash')); if (this.chance === p.idx && !weak && !fin && !dive) { req.errMul = (req.errMul || 1) * .5; req.k = (req.k || 1) * 1.1; } if (weak) { req.tech = null; req.errMul = .1; }
    let type = req.sup ? 'flat' : resolveType(req.type, { air, y: b.y, stretch }); if (dive && !req.sup) type = b.y < 1.9 ? (req.type === 'lob' || req.type === 'drop' ? req.type : 'def') : type; if (weak) type = 'lob'; else if (!fin && req.rem && !req.sup && req.type !== 'drop' && req.type !== 'lob' && !dive) type = 'smash'; else if (fin && !req.sup) { type = 'smash'; req.errMul = (req.errMul || 1) * .45; }
    const counter = !air && !weak && !dive && L0 && BEATS[type] === L0.type;
    const pace = speedOf(b);
    sw.c.x = b.x; sw.c.y = b.y; sw.c.z = b.z;
    if (this.jefe) this.jefe.pre(p); const r = strike(p, b, { ...req, type, kind, weak, fin: fin && !req.sup, stretch: dive ? Math.max(.75, stretch) : stretch, air, run: clamp(p.speed / 7, 0, 1), pace, oppV: this.P[1 - p.idx].v, heat: this.heat });
    r.tech = req.tech && !req.sup ? req.tech : undefined; if (r.tech) { p.sup = Math.max(0, p.sup - p.tc); this.emit('tech', { p, el: r.tech, x: b.x, y: b.y, z: b.z }); } p.techOn = false; this.stop = req.sup ? .11 : r.tech ? .075 : type === 'smash' ? .06 : p.arcade && r.speed > 27 ? .028 : 0;
    r.weak = weak; r.fin = fin; r.counter = counter; r.dive = dive; r.chg = req.chg || 0; const saved = L0 && L0.fin; if (fin) { this.stop = Math.max(this.stop, .1); this.slow = Math.max(this.slow, .34); } else if (r.chg >= 1 && p.arcade) this.stop = Math.max(this.stop, .035);
    r.stretch = stretch; r.pressure = clamp((pace - 17) / 22, 0, 1) * .5 + stretch * .8;
    if (req.sup) { this.slow = .55; if (req.sup === 'reloj') this.all.forEach((q) => { if (q.idx !== p.idx) q.slowT = Math.max(q.slowT, 1.4); }); this.emit('super', { p, kind: req.sup }); } else if (!r.tech && this.supers && p.charge((p.arcade ? .095 : .08) * (p.hervor ? Math.min(2.2, .8 + this.rally * .12) : 1))) this.emit('superReady', { p });
    const st = this.stats[p.idx]; st.shots++; if (req.sup) st.sup = (st.sup || 0) + 1; 
    if (p.v < 6.5 && !p.netCount) { p.netCount = true; st.net++; }
    if (air && this.serveFlight) this.serveFlight = false;
    p.streak = counter ? (p.streak || 0) + 1 : 0; if (weak) { this.broken = -1; this.chance = 1 - p.idx; } else if (this.chance === p.idx) this.chance = -1;
    const clash = !!hs && !weak && !dive && (p.arcade || Math.random() < .22) && ((req.chg || 0) >= .99 || !!r.tech); if (clash) { this.slow = Math.max(this.slow, .4); this.stop = .12; if (this.supers) p.charge(.3); this.emit('clash', { p, x: b.x, y: b.y, z: b.z }); } this.pushDom(p, r, req, { weak, fin, counter, clash }); this.afterHit(p, r, req); if (weak) this.emit('chance', { p: this.P[1 - p.idx] }); if (counter) this.emit('counter', { p, type, n: p.streak }); if (fin) this.emit('finisher', { p }); if (saved) { this.dom = 0; if (this.supers && p.charge(.15)) this.emit('superReady', { p }); this.emit('saved', { p }); }
    this.emit('hit', { p, r, power: r.speed / 38, x: b.x, y: b.y, z: b.z });
  }
  afterHit(p, r, req) {
    this.hitAt = this.now; this.serveFlight = r.type === 'serve'; this.lastHitter = p.idx; this.lastShot = r; this.bounces = 0; this.rally++; this.netTouched = false; if (this.cfg.eterno && r.type !== 'serve') { this.et++; this.score.pts = [this.et, this.et]; this.emit('eterno', { n: this.et, p, x: this.ball.x, y: this.ball.y, z: this.ball.z }); if (this.et >= this.cfg.eterno) { this.score.winner = 0; this.score.fin = [this.et, this.et]; this.phase = 'over'; return; } }
    if (r.type !== 'serve' && p.idx !== this.score.server) this.touched = true;
    predict(this.ball, this.surf, this.traj, this.now);
    this.useRing(p, r, req); this.brain[p.idx].onOwnHit(r, req); if (this.doble) this.elige(1 - p.idx, r); this.brain[1 - p.idx].onIncoming(r); this.checkWeak(p, r); if (this.jefe) this.jefe.hit(p, r); p.prep = 0; const o = this.P[1 - p.idx]; if (this.aros && this.brain[o.idx].in && this.rally > 1 && !r.weak && !r.fin && (o.rc++ % 2 === 0 || o.ringK > 1)) this.newRing(o, r.type);
  }
  /** Aro sobre la red: se atraviesa con el tiro de su color hacia su lado */
  newRing(o, inc) {
    const T = this.traj, j = Math.min(T.b1 + 20, T.n - 1) * 3; if (T.b1 < 0) return; const cx = T.p[j], cz = Math.abs(T.p[j + 2]) || 10, q = Math.random(), ct = Object.keys(BEATS).find((k) => BEATS[k] === inc), type = ct && Math.random() < .65 ? ct : q < .42 ? 'top' : q < .74 ? 'flat' : q < .92 ? 'slice' : 'lob', side = Math.random() < .5 ? 1 : -1, f = cz / (cz + 9.4);
    this.ring = { x: clamp(cx + (side * 3 - cx) * f, -3.6, 3.6), y: { top: 1.85, flat: 1.45, slice: 1.6, lob: 3.7 }[type], type, side, p: o.idx, gold: Math.random() < .14, t: this.now, st: 0 };
  }
  useRing(p, r, req) {
    const G = this.ring; if (!G || G.p !== p.idx || G.st) return; if (r.type === 'serve' || r.weak || !req || req.type !== G.type || Math.sign(r.target.x) !== G.side) { G.st = 2; G.t2 = this.now; return; }
    const P = this.traj.p; for (let i = 1; i < this.traj.n; i++) { const a = P[i * 3 - 1], b = P[i * 3 + 2]; if ((a > 0) !== (b > 0)) { const f = Math.abs(a) / (Math.abs(a) + Math.abs(b) || 1); G.x = P[i * 3 - 3] + (P[i * 3] - P[i * 3 - 3]) * f; G.y = P[i * 3 - 2] + (P[i * 3 + 1] - P[i * 3 - 2]) * f; G.st = 1; return; } } G.st = 2; G.t2 = this.now;
  }
  passRing() {
    const G = this.ring, p = this.P[G.p], sg = p.idx ? -1 : 1; p.rn++; this.ring = null; this.dom = clamp(this.dom + sg * (.09 + .04 * Math.min(3, p.rn)), -.97, .97); if (this.supers && p.charge((G.gold ? .5 : .1 + .04 * Math.min(3, p.rn)) * p.ringK)) this.emit('superReady', { p }); if (this.debil === 'aro') this.hitWeak(p); this.emit('ring', { p, n: p.rn, gold: G.gold, type: G.type, x: G.x, y: G.y });
  }

  /** Lo que el súper de cada uno le hace al rival, o a sí mismo, cuando bota */
  efecto(u, p, L) {
    if (!u) return; const s = p.idx ? -1 : 1, lento = (t) => L.forEach((q) => { q.slowT = Math.max(q.slowT, t); });
    switch (u.e) { case 'empuja': L.forEach((q) => { q.v = Math.min(17, q.v + 1.1); }); lento(.22); break; case 'pega': lento(.85); break; case 'hiela': lento(.7); break; case 'aturde': lento(.5); L.forEach((q) => { q.nerv = .2; }); break; case 'drena': L.forEach((q) => { const r = Math.min(.25, q.sup); q.sup -= r; p.charge(r * .8 / (p.gain || 1)); }); break; case 'corre': p.dashN = p.dashM; break; case 'aire': p.energy = Math.min(1, p.energy + .45); break; case 'dom': this.dom = clamp(this.dom + s * .16, -.97, .97); break; case 'racha': p.charge(.22 / (p.gain || 1)); break; case 'nervio': L.forEach((q) => { q.nerv = .55; }); break; }
  }
  onBounce() {
    const b = this.ball, h = this.lastHitter, hp = this.P[h], op = this.P[1 - h];
    this.bounces++; if (this.bounces === 1 && this.phase === 'rally' && this.lastShot && this.lastShot.tech) { if (this.lastShot.tech === 'tierra') op.slowT = .5; else if (this.lastShot.tech === 'hielo') op.slowT = .32; this.emit('techBounce', { el: this.lastShot.tech, x: b.x, z: b.z, p: hp }); }
    if (this.bounces === 1 && this.phase === 'rally' && this.lastShot && this.lastShot.sup) { const k = this.lastShot.sup, L = this.all.filter((q) => q.idx !== h); if (k === 'miel') L.forEach((q) => { q.slowT = Math.max(q.slowT, .8); }); else if (k === 'onda' || k === 'gigante') L.forEach((q) => { q.v = Math.min(17, q.v + (k === 'onda' ? 1.1 : .5)); q.slowT = Math.max(q.slowT, .25); }); this.efecto(ULTI[hp.data.id], hp, L); this.emit('superBounce', { kind: k, x: b.x, z: b.z, p: hp }); }
    if (this.bounces === 1 && this.phase === 'rally' && this.vivo && inZone(b.x, b.z) && Math.sign(b.z) !== hp.side && inSingles(b.x, b.z, op.side) && (this.debil !== 'zona' || (this.hitWeak(hp), 1))) this.emit('zone', { p: hp, el: ZONES.el, x: b.x, z: b.z });
    this.emit('bounce', { x: b.x, z: b.z, v: Math.abs(b.vy), n: this.bounces, sx: b.vx, sz: b.vz });
    if (this.phase !== 'rally') return;
    if (this.bounces === 1) {
      const own = Math.sign(b.z) === hp.side;
      if (this.serveFlight) {
        const good = !own && inBox(b.x, b.z, op.side, this.boxSign);
        if (good && this.netTouched) { this.phase = 'dead'; this.dead = { let: true, t: 1.1 }; this.t = 0; this.emit('let'); return; }
        if (!good) return this.fault();
        if (!this.second) this.stats[h].s1in++;
        this.serveFlight = false; return;
      }
      if (own || !inSingles(b.x, b.z, op.side)) this.endPoint(1 - h, own ? 'net' : 'out');
      else if (Math.min(Math.abs(Math.abs(b.x) - COURT.W), Math.abs(Math.abs(b.z) - COURT.L)) < .07) this.emit('line', { x: b.x, z: b.z });
    } else if (this.bounces === 2) this.endPoint(h, 'winner');
  }
  fault() {
    const s = this.score.server;
    if (this.second) { this.stats[s].df++; this.endPoint(1 - s, 'df'); return; }
    this.phase = 'dead'; this.t = 0; this.dead = { fault: true, t: .95 }; this.emit('fault', { net: this.netHit });
  }
  endPoint(w, how) {
    if (this.phase !== 'rally') return;
    // Peloteo que nadie debe ganar: si la bola se escapa, se vuelve a sacar y se sigue contando
    if (this.cfg.eterno) { const mia = w === 1; if (mia) this.et = Math.max(0, this.et - 2); this.score.pts = [this.et, this.et]; this.score.server = mia ? 1 : 0; this.phase = 'dead'; this.dead = { let: true, t: 1.2 }; this.t = 0; this.second = false; this.ring = null; this.emit('cae', { mia, n: this.et }); return; }
    if (this.P[1 - w].shield > 0) { this.P[1 - w].shield--; this.phase = 'dead'; this.dead = { let: true, t: 1.5 }; this.t = 0; this.second = false; this.ring = null; this.emit('shield', { p: this.P[1 - w] }); return; }
    const l = 1 - w, st = this.stats, sv = this.score.server, r = this.lastShot;
    let label = null, kind = how;
    if (how === 'winner') {
      if (w === sv && this.rally === 1) { st[w].aces++; st[w].winners++; label = 'ACE'; kind = 'ace'; }
      else if (w === sv && this.rally === 1 + 0) label = 'WINNER';
      else { st[w].winners++; label = 'WINNER'; }
    } else if (how === 'bomba') { st[w].winners++; label = 'BOOM'; }
    else if (how !== 'df') {
      const returned = this.rally === 2 && l !== sv;
      if (returned && r.pressure > .3) { kind = 'unret'; label = how === 'out' ? 'OUT' : null; st[l].fe++; }
      else if (r.pressure > .52) { st[l].fe++; kind = 'forced'; label = how === 'out' ? 'OUT' : null; }
      else { st[l].ue++; kind = 'unforced'; label = how === 'out' ? 'OUT' : null; }
      this.brain[w].noteUserError(r.kind);
    }
    st[w].pts++; this.points++;
    if (w === sv) st[w][this.second ? 's2w' : 's1w']++;
    this.P.forEach((p, i) => { if (p.netCount && i === w) st[i].netw++; p.netCount = false; });
    this.longest = Math.max(this.longest, this.rally);
    const pr = this.isPressure; if (pr && pr.kind !== 'SET POINT' && pr.kind !== 'MATCH POINT') { st[pr.i].bp++; if (w === pr.i) st[w].bpw++; }
    else if (!this.score.tb && this.score.would(1 - sv) !== null) { st[1 - sv].bp++; if (w === 1 - sv) st[w].bpw++; }
    if (this.jefe) this.score.dmg = this.jefe.damage(w, how); const before = this.score.server, res = this.score.point(w);
    this.phase = 'dead'; this.t = 0; this.second = false; this.ring = null;
    const important = !!pr || res.level === 'set' || res.level === 'match' || this.rally >= 9;
    this.dead = { point: true, w, how, kind, label, res, t: res.level === 'match' ? 2.6 : res.level === 'set' ? 2.4 : this.rally > 7 ? 1.5 : 1.15, important, rally: this.rally, broke: res.level && !this.wasTB && w !== before };
    this.wasTB = this.score.tb;
    this.P[w].mood = { k: res.level === 'match' ? 'win' : res.level || kind === 'ace' || this.rally > 7 || pr ? 'happy' : 'nod', t: this.now };
    this.P[l].mood = { k: res.level || pr || kind === 'unforced' ? 'sad' : 'meh', t: this.now };
    this.log.push(w); if (this.supers) { if (this.P[w].charge(kind === 'ace' ? .3 : label === 'WINNER' ? .22 : .12)) this.emit('superReady', { p: this.P[w] }); this.P[l].charge(.09); } this.all.forEach((q) => { q.supOn = false; }); if (this.doble) this.all.forEach((q) => { if (q !== this.P[q.idx]) q.mood = { ...this.P[q.idx].mood }; });
    this.emit('point', this.dead);
  }

  // ---------- Bucle ----------
  update(real) {
    if (this.stop > 0) { this.stop -= real; this.k = .02; return; }
    if (this.slow > 0) this.slow -= real; const k = this.slow > 0 ? .28 : 1; this.acc += Math.min(real, .06) * this.scale * k; this.k = k;
    while (this.acc >= DT) { this.acc -= DT; this.tick(DT); }
  }
  tick(dt) {
    this.now += dt; this.t += dt; for (const p of this.all) p.tickDash(dt);
    switch (this.phase) {
      case 'setup': {
        let ok = true;
        for (const p of this.all) if (p.goal) ok = p.goTo(p.goal.u, p.goal.v, dt, this.surf, .9) && ok;
        if (this.t > .3 && (ok || this.t > 1.25)) this.beginServe(); break;
      }
      case 'serve': case 'toss': this.updateServe(dt); break;
      case 'rally': if (this.doble) this.reparte(); for (const p of this.all) p.br.update(dt); this.moveBall(dt); if (this.mod === 'bomba' && this.phase === 'rally') this.burn(dt); if (this.score.time) this.sand(dt); if (this.jefe) this.jefe.tick(dt); break;
      case 'dead': {
        for (const p of this.all) { p.move(0, 0, false, dt, this.surf); }
        this.moveBall(dt);
        if (this.t > this.dead.t) {
          const d = this.dead;
          if (d.fault) { this.second = true; this.phase = 'idle'; this.setupPoint(); }
          else if (d.let) { this.phase = 'idle'; this.setupPoint(); }
          else { this.phase = 'wait'; this.all.forEach((p) => p.rest(.16)); this.emit('pointDone', d); }
        } break;
      }
      case 'walk': { let ok = true; for (const p of this.all) if (p.goal) ok = p.goTo(p.goal.u, p.goal.v, dt, this.surf, .42) && ok; break; }
      default: for (const p of this.all) p.move(0, 0, false, dt, this.surf);
    }
    for (const p of this.all) {
      if (p.swing && !p.swing.hit && p.swing.kind !== 'serve' && this.now >= p.swing.tc) this.contact(p);
      if (p.swing && this.now > p.swing.tc + .75) { p.swing = null; } if (p.dive && this.now > p.dive.t + .8) p.dive = null;
      if (!p.swing && this.phase !== 'rally') p.prep = Math.max(0, p.prep - dt * 3);
    }
  }
  moveBall(dt) {
    const b = this.ball, n = Math.round(dt / SUB);
    for (let i = 0; i < n; i++) {
      const ev = step(b, SUB, this.surf); if (this.ring && this.ring.st === 1 && ev !== 'net' && (b.pz > 0) !== (b.z > 0)) this.passRing(); if (this.jefe && this.jefe.ball(b)) return;
      if (ev === 'bounce') { this.onBounce(); }
      else if (ev === 'net' || ev === 'cord') {
        this.emit('net', { cord: ev === 'cord', v: speedOf(b), x: b.x }); this.netTouched = true; this.netHit = ev === 'net';
        predict(b, this.surf, this.traj, this.now);
        if (ev === 'net' && this.phase === 'rally' && this.lastHitter !== undefined) { if (this.serveFlight) this.fault(); else this.endPoint(1 - this.lastHitter, 'net'); }
      } else if (ev === 'wall') { this.emit('wall', {}); if (this.phase === 'rally' && this.bounces === 0) { if (this.serveFlight) this.fault(); else this.endPoint(1 - this.lastHitter, 'out'); } }
    }
  }
  /** Cambia los extremos según el marcador */
  applySides() { const s = this.score.swapped ? -1 : 1; for (const p of this.all) p.side = p.idx ? -s : s; }
  /** Avanza sin director (simulación y menú) */
  autoNext() { this.applySides(); if (this.score.winner < 0) { this.phase = 'idle'; this.setupPoint(true); } else this.phase = 'over'; }
}
Object.assign(Match.prototype, dobles);
export { DT, R };
