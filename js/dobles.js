// Dobles: cuatro en pista. Cada equipo tiene un jugador «activo» (P[equipo], el que va a por la bola) y su pareja, que cubre el hueco.
// El reparto se decide en cada golpe y puede cambiar mientras la bola vuela: si tú llegas mejor, es tuya.
import { Player } from './player.js';
import { AIBrain, HumanBrain, intercept } from './ai.js';
import { COURT } from './physics.js';
import { clamp } from './util.js';

const T0 = {}, T1 = {};
export const dobles = {
  /** cfg: c = tu pareja, d = la del rival, coop = el jugador 2 es tu pareja */
  montaDobles(cfg) {
    this.doble = true; this.coop = !!cfg.coop; const n = { easy: 'normal' }[cfg.level] || cfg.level, a = new Player(cfg.c, 0, 1), b = new Player(cfg.d, 1, -1); a.slot = 2; b.slot = 3; a.mate = b.mate = true;
    a.br = cfg.coop && cfg.input2 ? new HumanBrain(a, cfg.input2, this, cfg.settings) : new AIBrain(a, n, this); b.br = new AIBrain(b, cfg.level, this); a.arcade = b.arcade = this.P[0].arcade; if (a.br.in) { a.h = 1; a.arcade = true; }
    this.all.push(a, b); this.eq = [[this.P[0], a], [this.P[1], b]]; this.sirve = [1, 1]; this.sv0 = -1; this.debil = null; this.rep = 0;
  },
  otro(p) { const e = this.eq[p.idx]; return e[0] === p ? e[1] : e[0]; },
  usar(p) { this.P[p.idx] = p; this.brain[p.idx] = p.br; },
  /** Quién saca y quién resta: se turnan, y cada uno resta siempre desde su lado */
  turnoSaque() {
    const s = this.score, k = s.server + '|' + s.sets.length + '|' + s.cur.join(); if (k !== this.sv0 && !this.second) { this.sv0 = k; this.sirve[s.server] = 1 - this.sirve[s.server]; }
    this.usar(this.eq[s.server][this.sirve[s.server]]); this.usar(this.eq[1 - s.server][s.right ? 0 : 1]); const d = s.right ? 1 : -1, sm = this.otro(this.P[s.server]), rm = this.otro(this.P[1 - s.server]); sm.goal = { u: -d * 2.3, v: 3.4 }; rm.goal = { u: -d * 2.2, v: 6.6 }; this.all.forEach((p) => { p.red = p === sm; });
  },
  /** El rival que más cerca queda de un punto de su pista */
  cerca(t, x, z) { const [a, b] = this.eq[t]; return Math.hypot(a.x - x, (a.z - z) * .6) <= Math.hypot(b.x - x, (b.z - z) * .6) ? a : b; },
  vale(p, tr, out) {
    const c = intercept(p, tr, this.now, { bh: 0, prefV: p.v < 6.5 ? Math.max(1.5, p.v) : 12.2, hurry: .35, air: p.v < 6.5 ? -1 : 3.2, hi: this.chance === p.idx }, out); if (!c) return -9; const d = Math.hypot(c.u - p.u, c.v - p.v);
    return Math.min(c.margin, .5) - d * .075 + (p.v < 6.5 && c.air && c.margin > .05 ? .10 + p.data.style.net * .14 : 0) + (p.br.in ? .06 : 0);
  },
  /** La bola va hacia el equipo t: decide de quién es */
  elige(t, r) { const [a, b] = this.eq[t]; if (r.type !== 'serve') this.usar(this.vale(a, this.traj, T0) >= this.vale(b, this.traj, T1) ? a : b); const p = this.P[t], o = this.otro(p); o.br.has = false; o.br.pend = null; o.br.plan = null; o.chg = 0; o.prep = 0; this.rep = this.now + .12; this.emit('turno', { p }); },
  /** Con la bola en vuelo, el reparto se corrige según lo que hagáis los de verdad */
  reparte() {
    if (this.now < this.rep) return; this.rep = this.now + .09; const t = 1 - this.lastHitter, p = this.P[t], o = this.otro(p), r = this.lastShot; if (!r || r.type === 'serve' || (!p.br.in && !o.br.in) || p.br.swung || p.swing) return;
    const A = this.vale(p, this.traj, T0), B = this.vale(o, this.traj, T1), pide = o.br.in && (o.br.early && this.now - o.br.early.t < .4), aguanta = p.br.in && p.br.pend; if (B > A + (pide ? -.25 : aguanta ? .5 : .16)) { const e = o.br.early; this.usar(o); o.br.onIncoming(r); if (e && !o.br.pend) o.br.pend = e; p.br.has = false; p.br.pend = null; p.br.plan = null; p.chg = 0; p.prep = 0; this.emit('turno', { p: o, cambio: true }); }
  },
  /** Sitio de cada uno mientras no golpea: uno arriba y otro atrás, o los dos en paralelo, abrigados hacia la bola */
  puesto(p) {
    const o = this.otro(p), b = clamp(this.ball.x * p.side, -5, 5), s = p.u === o.u ? (p.slot > 1 ? 1 : -1) : p.u > o.u ? 1 : -1, sube = o.v < 7 ? p.data.style.net > .72 || (p.red && p.v < 5 && this.rally < 4) : p.red || p.data.style.net > .55 || p.v < 6; p.red = sube && !(this.lastShot && this.lastShot.type === 'lob' && this.lastHitter !== p.idx);
    return [clamp(s * 2.35 + b * .22, -4.6, 4.6), p.red ? 3.0 : 12.3];
  },
  /** Las parejas esperan quietas durante el saque */
  esperan(dt) { for (const p of this.all) if (p !== this.server && p !== this.receiver) { const I = p.br.in; if (I) p.move(I.du * .8, I.dv * .8, false, dt, this.surf); else p.move(0, 0, false, dt, this.surf); } },
};
export const ANCHO = (d) => { COURT.W = d ? COURT.DW : COURT.SW; };
