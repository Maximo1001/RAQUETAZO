// Cerebros: utilidades de intercepción, IA rival y control humano. Ambos usan exactamente el mismo motor de golpes.
import { COURT, TRAJ_DT } from './physics.js';
import { clamp, gauss, gaussT, rnd, lerp } from './util.js';
import { LEAD, COUNTER } from './shots.js';
import { caracter, costumbre, AJUSTE } from './data/caracter.js';

export const LEVELS = {
  easy: { name: 'Fácil', k: .85, react: .28, err: 1.3, sd: .085, temp: 1.2, noise: .42, power: .42, speed: .97, variety: .5, ant: .05, exploit: 0, dom: .8, ctr: .2, dive: .2, calm: .62, desc: 'Reacciona tarde, falla más y varía poco.' },
  normal: { name: 'Normal', k: .925, react: .215, err: 1.0, sd: .056, temp: .5, noise: .21, power: .7, speed: 1.025, variety: .7, ant: .2, exploit: .15, dom: 1, ctr: .34, dive: .34, calm: .5, desc: 'Rival equilibrado con buena colocación.' },
  hard: { name: 'Difícil', k: .95, react: .18, err: .88, sd: .046, temp: .3, noise: .13, power: .82, speed: 1.05, variety: 1, ant: .5, exploit: .5, dom: .9, ctr: .4, dive: .42, calm: .52, desc: 'Anticipa, varía y castiga las bolas cortas.' },
  expert: { name: 'Experto', k: .98, react: .13, err: .74, sd: .034, temp: .12, noise: .06, power: .95, speed: 1.1, variety: 1, ant: .85, exploit: 1, dom: .82, ctr: .42, dive: .55, calm: .42, desc: 'Lee tus patrones y ataca tu punto débil.' },
};

/** Instante en que la bola pasa por el plano de golpeo del jugador en su posición actual */
export function findContact(p, tr, now, out) {
  let best = 1e9, bi = -1; const i0 = Math.max(0, Math.ceil((now - tr.t0) / TRAJ_DT));
  const v = p.v - .42;
  for (let i = i0; i < Math.min(tr.n, tr.b2); i++) {
    const bv = tr.p[i * 3 + 2] * p.side, y = tr.p[i * 3 + 1];
    if (bv < .15) continue;
    const c = Math.abs(bv - v) + Math.max(0, y - 2.6) * 3 + Math.max(0, .18 - y) * 6 + (i - i0) * .0015;
    if (c < best) { best = c; bi = i; }
  }
  if (bi < 0) return null;
  out.t = tr.t0 + bi * TRAJ_DT; out.x = tr.p[bi * 3]; out.y = tr.p[bi * 3 + 1]; out.z = tr.p[bi * 3 + 2];
  // Refina entre muestras
  const bv = out.z * p.side; if (bi > i0) { const pv = tr.p[bi * 3 - 1] * p.side, dv = bv - pv; if (dv > .02) out.t -= clamp((bv - v) / dv, -.5, .5) * TRAJ_DT; }
  out.du = out.x * p.side - p.u; out.dv = bv - p.v; out.air = bi < tr.b1; out.cost = best; return out;
}

/** Mejor punto de intercepción alcanzable */
export function intercept(p, tr, now, o, out) {
  const vmax = p.maxSpeed(true), i0 = Math.max(0, Math.ceil((now - tr.t0) / TRAJ_DT));
  let best = 1e9; out.ok = false;
  for (let i = i0; i < Math.min(tr.n, tr.b2); i += 2) {
    const bv = tr.p[i * 3 + 2] * p.side; if (bv < .5) continue;
    const y = tr.p[i * 3 + 1]; if (y > 2.65 || y < .14) continue;
    const bu = tr.p[i * 3] * p.side + (o.nu || 0), t = tr.t0 + i * TRAJ_DT - now, air = i < tr.b1;
    for (let k = 0; k < 2; k++) {
      const h = k ? -1 : 1, pu = bu - h * p.hand * .74, pv = Math.max(.9, bv + .42);
      const d = Math.max(0, Math.hypot(pu - p.u, pv - p.v) - .3), need = d / vmax + .2 * Math.min(1, d);
      const m = t - need;
      let c = (m < .06 ? (.06 - m) * 26 : 0) + (o.hi ? Math.abs(y - 2.2) * 2.2 : Math.abs(y - (air ? 1.35 : 1)) * (y > 1.5 ? 1.7 : 1.1)) + (h < 0 ? o.bh || 0 : 0) + t * (o.hurry || .3) + Math.abs(pv - o.prefV) * .22;
      if (air && !o.hi) c += p.v < 6.5 ? -1.2 : y > 1.9 && pv < 9 ? -.6 : o.air ?? 3.2;
      if (c < best) { best = c; out.ok = true; out.u = pu; out.v = pv; out.t = tr.t0 + i * TRAJ_DT; out.h = h; out.margin = m; out.air = air; out.y = y; out.i = i; }
    }
  }
  return out.ok ? out : null;
}
export const landsOut = (tr, side, serveBox) => {
  if (tr.b1 < 0) return 0;
  const x = tr.p[tr.b1 * 3], z = tr.p[tr.b1 * 3 + 2] * side;
  if (serveBox) return Math.max(z - COURT.S, Math.abs(x) - COURT.SW, -x * serveBox);
  return Math.max(z - COURT.L, Math.abs(x) - COURT.W);
};

// Preferencia por derecha: rodear el revés si es su mejor arma
const wingBias = (p) => clamp((p.st.fhP + p.st.fhA - p.st.bhP - p.st.bhA) / 40, -.1, .85);

export class AIBrain {
  constructor(p, level, match) {
    this.p = p; this.m = match; this.L = LEVELS[level]; this.level = level; p.speedMul = this.L.speed;
    this.ic = {}; this.fc = {}; this.reactAt = 0; this.next = 0; this.plan = null; this.ru = 0; this.rv = p.data.style.deep; this.atNet = false; this.last = null; this.tried = false;
    this.mem = { zones: [1, 1, 1], errF: 1, errB: 1 }; this.serveMem = [1, 1, 1]; this.C = caracter(p.data.id).b; this.si = 0; this.lado = 1; this.fijo = Math.random() < .5 ? 1 : -1; this.mo = this.humor(true); this.expo = 0; this.prevT = null;
  }
  /** Estado de ánimo al empezar el punto: rachas, enfados y arranques lentos. e: factor de error, p: potencia extra, r: reacción */
  humor(quiet) {
    const C = this.C, m = this.m, i = this.p.idx, L = m.log || [], q = { e: C.calma || 1, p: 0, r: 1, k: '' }; let n = 0, w = 0; for (let j = L.length - 1; j >= 0 && L[j] !== i; j--) n++; for (let j = L.length - 1; j >= 0 && L[j] === i; j--) w++;
    if (C.tilt && n >= C.tilt) { q.e *= 1.35; q.p = .4; q.k = '¡Se enciende!'; } if (C.racha && w >= C.racha) { q.e *= .72; q.p = .3; q.r = .85; q.k = '¡Está en racha!'; }
    if (C.frio) { if (L.length < C.frio) { q.e *= 1.35; q.r = 1.25; } else { q.e *= .72; q.r = .9; q.k = '¡Ya está despierto!'; } }
    if (C.balanza && m.stats) { const d = m.stats[1 - i].pts - m.stats[i].pts; q.e *= clamp(1 - d * .09, .68, 1.3); q.p = clamp(d * .07, -.2, .3); if (d >= 2) q.k = '¡Aprieta!'; }
    // El rival se crece si le vas ganando de largo y afloja si te está pasando por encima: los partidos llegan vivos al final
    if (m.stats && m.arcade && !m.two && i) { const d = clamp(m.stats[1 - i].pts - m.stats[i].pts, -6, 7), F = { easy: .055, normal: .05, hard: .035, expert: .02 }[this.level] || 0; q.e *= clamp(1 - d * F, .66, 1.3); q.r *= clamp(1 - d * F * .6, .78, 1.18); if (d > 2) q.p += (d - 2) * F; }
    { const j = AJUSTE[this.p.data.id]; if (j) { q.e *= j; q.r *= 1 + (j - 1) * .45; } }
    if (!quiet && q.k && q.k !== (this.mo && this.mo.k)) m.emit('humor', { p: this.p, t: q.k }); return q;
  }
  /** Te han tocado el punto débil: el siguiente golpe sale peor */
  hurt(n) { this.expo = 1; this.reactAt += .05 + .02 * n; }
  newPoint() { this.mo = this.humor(); this.si = 0; this.expo = 0; this.prevT = null; this.fijo = Math.random() < .5 ? 1 : -1; this.plan = null; this.atNet = false; this.swung = false; this.reactAt = 1e9; this.nu = 0; }
  /** El rival acaba de golpear */
  onIncoming(shot) {
    const S = this.p.data.style, serve = shot.type === 'serve';
    const skill = (serve ? S.ret : S.ant) / 100;
    this.reactAt = this.m.now + this.L.react * this.mo.r * (this.C.oido ? clamp(1.5 - (shot.speed - 14) * .055, .55, 1.4) : 1) * (1.35 - .55 * skill) * rnd(.85, 1.15) * (serve ? .8 : 1) + (shot.fin ? { easy: .34, normal: .27, hard: .2, expert: .14 }[this.level] : 0);
    this.nu = gaussT(2) * this.L.noise * (serve ? 1.15 : 1) * (1.5 - skill * .7);
    this.plan = null; this.swung = false; this.next = 0; this.serve = serve; this.tried = false; this.willDive = Math.random() < this.L.dive * (shot.fin ? .55 : 1); this.p.chg = 0;
    // Aprende hacia dónde tira el usuario
    const z = shot.target.x * this.p.side; this.mem.zones[z < -1.3 ? 0 : z > 1.3 ? 2 : 1]++;
  }
  onOwnHit(shot, req) {
    const p = this.p, S = p.data.style, m = this.m, tu = -shot.target.x * p.side, L = this.L;
    // Recuperación: bisectriz de los ángulos del rival, corregida por patrones aprendidos
    let ru = -(-shot.target.x * p.side) * -.12;
    const z = this.mem.zones, tot = z[0] + z[1] + z[2];
    ru += (z[2] - z[0]) / tot * (this.C.profeta ? 3.4 : L.ant * 1.1); this.si++; this.lado = -this.lado; if (this.C.aim === 'lado' && Math.abs(tu) > .8) this.lado = -Math.sign(tu);
    this.ru = clamp(ru, -(this.C.profeta ? 2.6 : 1.5), this.C.profeta ? 2.6 : 1.5);
    const deep = S.deep + (this.C.deep || 0) + (m.surf.like === 'clay' ? .7 : m.surf.like === 'grass' ? -.4 : 0);
    this.rv = deep;
    const attack = shot.type !== 'def' && shot.type !== 'lob' && shot.type !== 'drop';
    let go = 0;
    if (shot.type === 'serve') go = S.sv * (m.surf.like === 'grass' ? 1.08 : m.surf.like === 'clay' ? .55 : .9) * (m.second ? .75 : 1);
    else if (p.v < 6.5) go = 1;
    else if (attack && p.v < 11) go = S.net * (1.25 - (p.v - 7) * .14) + (req && Math.abs(req.tu) > .6 ? .15 : 0);
    else if (shot.type === 'drop') go = p.v < 9 ? .7 : .15;
    else if (attack) go = (S.net - .5) * .45;
    if (this.C.net !== undefined && attack) go = shot.type === 'serve' ? (this.C.sv ? .95 : go) : Math.max(go, this.C.net * (p.v < 13.5 ? 1 : .6));
    this.atNet = Math.random() < go * (this.C.net ? 1 : lerp(.55, 1, L.variety));
    if (this.atNet) { this.rv = 2.9; this.ru = clamp(shot.target.x * p.side * .34, -1.3, 1.3); }
    this.plan = null; this.reactAt = 1e9;
    this.oppStretch = 0;
  }
  update(dt) {
    const p = this.p, m = this.m, now = m.now, tr = m.traj;
    if (m.phase !== 'rally') return;
    const mia = m.P[p.idx] === p, incoming = m.lastHitter === 1 - p.idx && mia; if (m.doble && !(incoming && now >= this.reactAt) && !(p.swing && !p.swing.hit)) { [this.ru, this.rv] = m.puesto(p); this.atNet = p.red; }
    if (!incoming || now < this.reactAt) {
      if (incoming && now > this.reactAt - .12) { p.move(0, 0, false, dt, m.surf); return; } // split step
      p.goTo(this.ru, this.rv, dt, m.surf, this.atNet ? 1 : .82, this.atNet);
      return;
    }
    if (p.swing && !p.swing.hit) { m.settle(p, dt); return; }
    if (this.swung) { p.goTo(this.ru, this.rv, dt, m.surf, .6); return; }
    if (now >= this.next) {
      this.next = now + .12; this.nu *= .55;
      const S = p.data.style;
      const pref = { nu: this.nu, bh: wingBias(p), prefV: this.atNet ? Math.min(p.v, 4) : S.deep + (this.C.deep || 0) - (S.agg - .5) * 1.4, hurry: .3 + S.agg * .3 + (this.C.hurry || 0), air: 3.4 - S.net * 1.2, hi: m.chance === p.idx };
      this.plan = intercept(p, tr, now, pref, this.ic);
      // Dejar pasar bolas claramente fuera
      const out = landsOut(tr, p.side, this.serve ? m.boxSign : 0);
      if (tr.b1 * TRAJ_DT + tr.t0 > now) this.leave = !this.serve && out > .12 + this.L.noise * .7 * Math.abs(gauss());
      else this.leave = false;
    }
    const pl = this.plan;
    if (this.leave || !pl) { p.move(0, 0, false, dt, m.surf); return; }
    // Acelerón cuando no llega andando
    if (!this.tried && pl.margin < -.02 && pl.margin > -.75 && !this.serve) { this.tried = true; if (Math.random() < (this.C.dash ? 1.8 : 1) * { easy: .12, normal: .4, hard: .7, expert: .9 }[this.level] && p.dash(pl.u - p.u, pl.v - p.v)) m.emit('dash', { p }); }
    p.goTo(pl.u, pl.v, dt, m.surf, 1, pl.margin < .35);
    p.prep = clamp(p.prep + dt * 4, 0, 1); p.prepSide = pl.h; if (Math.abs(pl.u - p.u) < 1.2) p.chargeShot(dt * this.L.k);
    const c = findContact(p, tr, now, this.fc);
    if (c && c.t - now <= LEAD + .008 && !(this.serve && tr.t0 + tr.b1 * TRAJ_DT > now + LEAD)) {
      this.swung = true; const far = Math.abs(c.du); if (far > 1.9 && far < 3.5 && !this.serve && this.willDive && c.y < 1.9) { m.startDive(p, c); }
      const st = clamp((Math.abs(c.du) - 1) / .9, 0, 1), skill = p.st.ctl / 100, ret = this.serve ? p.data.style.ret / 100 : 1;
      let dev = gauss() * this.L.sd * (1.5 - .6 * skill) * (1 + st * .8) * (this.serve ? 1.9 - ret * .85 : 1) * (m.lastShot && m.lastShot.sup ? 1.8 : 1);
      if (Math.abs(dev) > .3) dev = Math.sign(dev) * .3;
      const ch = this.choose(c, st); ch.chg = p.chg; { const L0 = m.lastShot, k = L0 && COUNTER[L0.type]; if (k && !c.air && ch.type !== 'drop' && ch.type !== 'lob' && Math.random() < (this.C.lee ? (this.prevT === L0.type ? .95 : .1) : this.C.seq || this.C.copia ? this.L.ctr * .3 : this.L.ctr)) ch.type = k; if (L0) this.prevT = L0.type; } if (m.chance === p.idx && (ch.type === 'drop' || ch.type === 'lob')) ch.type = 'flat';
      // Domina: arriesga poco. Sufre: aparecen los fallos
      const pr = Math.max(0, p.idx ? m.dom : -m.dom); ch.errMul *= this.L.calm + pr * .75 + st * .45; { const C = this.C, R = m.rally; ch.errMul *= this.mo.e * (C.prisa ? 1 + C.prisa * R : 1) * (1 + clamp((R - 15) * .09, 0, 1.6)) * (C.tarde ? clamp(1.35 - R * .07, .62, 1.35) : 1) * (this.expo ? (p.v < 7 ? 4 : 1.9) : 1); const f = C.seq && C.seq[this.si % C.seq.length][0] === '!'; ch.power = clamp(ch.power + this.mo.p + (C.crece || 0) * R + (f ? .35 : 0) - (this.expo ? .3 : 0), .1, 1.15); if (C.crece) ch.k = (ch.k || 1) * (1 + Math.min(.16, R * .014)); this.expo = 0; }
      if (p.sup >= 1 && m.supers && st < .55 && !this.serve && !c.air && Math.random() < (this.C.sup === 'guarda' ? (m.stats[p.idx].pts + m.stats[1 - p.idx].pts > 5 || m.score.pressure() ? 2.5 : 0) : 1) * { easy: .12, normal: .35, hard: .6, expert: .8 }[this.level]) ch.sup = p.data.sup.kind; else if (p.sup >= p.tc && m.supers && st < .6 && !this.serve && !c.air && ch.type !== 'drop' && ch.type !== 'lob' && Math.random() < { easy: .05, normal: .13, hard: .24, expert: .32 }[this.level]) ch.tech = p.data.el;
      m.swingAt(p, c, { ...ch, dev });
    }
  }
  /** Elección táctica: puntúa combinaciones de golpe y destino */
  choose(c, st) {
    const p = this.p, m = this.m, o = m.P[1 - p.idx], S = p.data.style, L = this.L, s = p.st;
    const fh = c.du * p.hand > 0, W = fh ? s.fhP * .5 + s.fhA * .5 : s.bhP * .5 + s.bhA * .5;
    let oppU = -o.u, oppVu = -(o.vx * o.side), oppV = o.v; const y = c.y, inside = clamp((12.2 - p.v) / 5, -.4, 1);
    const rush = m.lastShot ? clamp((m.lastShot.speed - 24) / 20, 0, 1) : 0;
    let oNet = oppV < 6.5; const oWeakBh = (o.st.fhP + o.st.fhA - o.st.bhP - o.st.bhA) / 100;
    const big = m.score.pressure() ? 1 : 0;
    const agg = Math.min(1.4, S.agg + (this.C.agg || 0) + m.rally * .022), X = { oppU, oppVu, tx: 0, last: m.lastShot && m.lastShot.type, st, air: c.air, hand: o.hand }; // la impaciencia crece con el peloteo
    let best = null, bs = -1e9;
    const types = c.air ? ['volley', 'drop'] : ['top', 'flat', 'slice', 'drop', 'lob'];
    for (const type of types) {
      for (const tu of [-.95, -.6, 0, .6, .95]) {
        for (const td of [.35, .85]) {
          if ((type === 'lob' || type === 'slice' || type === 'def') && td < .5) continue;
          if (type === 'drop' && td > .5) continue;
          let sc = 0;
          const tx = tu * 3.7 * COURT.W / COURT.SW, tz = type === 'drop' ? 2.8 : td < .5 ? 7.6 : 10.3;
          const fl = type === 'top' ? .95 : type === 'flat' ? .78 : type === 'slice' ? 1.25 : type === 'drop' ? 1.1 : type === 'lob' ? 2 : c.y > 1.9 ? .45 : .8;
          if (m.doble) { const q = m.cerca(1 - p.idx, tx * p.side, -tz * p.side); oppU = -q.u; oppV = q.v; oppVu = -(q.vx * q.side); oNet = oppV < 6.5; } const ox = oppU + oppVu * .25;
          const run = Math.hypot(tx - ox, (type === 'drop' ? tz + 1.2 : 12.3) - oppV) / (fl + .45);
          sc += run * (.42 + agg * .45);
          // Riesgo: ángulo, tipo, estirada y presión
          const risk = (Math.abs(tu) ** 3 * .75 + (type === 'flat' ? .5 : type === 'drop' ? .55 : type === 'top' ? .16 : .1) + (td < .5 && type !== 'drop' ? .25 : 0)) * (1 + st * 2.4 + rush * .7) * (1.75 - W / 100);
          sc -= risk * (1.25 - agg * .5 + big * (.4 - (S.clutch - 80) / 60));
          if (type === 'flat') sc += S.flat * 1.3 - .55 + inside * 1.1 + (y > 1.15 ? .35 : y < .6 ? -.9 : 0);
          if (type === 'top') sc += .35 + s.spin / 160 + (m.surf.like === 'clay' ? .3 : m.surf.like === 'grass' ? -.2 : 0);
          if (type === 'slice') sc += S.slice * 1.35 - .75 + st * 1.2 + (y < .55 ? .55 : 0) + (m.surf.like === 'grass' ? .3 : 0) + (fh ? -.8 : 0);
          if (type === 'drop') sc += S.drop * 1.3 - 2.75 + (oppV > 13.4 ? .45 : oppV < 9 ? -3 : 0) + (p.v < 9.5 ? .7 : p.v > 12.3 ? -1.2 : 0) - st * 1.4 - rush * .8 + (c.air ? .35 : 0);
          if (type === 'lob') sc += S.lob * .7 - 1.75 + (oNet ? 2.1 + (oppV < 4 ? .5 : 0) : -.6) + st * 1.25;
          if (oNet && type !== 'lob') sc += Math.abs(tx - ox) * .55 + (type === 'top' ? .35 : 0) - (Math.abs(tx - ox) < 1.2 ? 1.6 : 0);
          // Debilidad del rival y castigo a patrones
          const toBh = tu * o.hand > 0 ? 1 : tu ? -1 : 0; // mi derecha es su izquierda
          sc += toBh * clamp(oWeakBh, -.3, .5) * (1.2 + L.exploit * 1.8);
          if (L.exploit > .4) sc += toBh * (this.mem.errB - this.mem.errF) / (this.mem.errB + this.mem.errF) * 1.3 * L.exploit;
          if (td > .5) sc += .4; else sc += (p.v < 10 ? .3 : -.3);
          if (st > .6 && Math.abs(tu) > .7) sc -= .9;
          if (this.last && this.last.type === type && this.last.tu === tu) sc -= .45 * L.variety;
          if (type === 'slice' || type === 'drop' || type === 'lob') sc -= (1 - L.variety) * .8;
          X.tx = tx; sc += costumbre(this.C, this, type, tu, td, X); sc += gauss() * L.temp * .8;
          if (sc > bs) { bs = sc; best = { type, tu, td }; }
        }
      }
    }
    this.last = best;
    const pw = clamp(L.power * (.8 + agg * .3) + inside * .25 - st * .3 + rnd(-.12, .12), .1, 1);
    return { type: best.type, tu: clamp(best.tu + gauss() * L.noise * .3, -1, 1), td: clamp(best.td + rnd(-.12, .12), 0, 1), power: pw, k: L.k, errMul: L.err * (big ? 1.25 - S.clutch / 400 : 1) };
  }
  /** Plan de saque */
  serveChoice() {
    const p = this.p, m = this.m, S = p.data.style, L = this.L, o = m.P[1 - p.idx];
    const second = m.second;
    let serve;
    const r = Math.random();
    if (second) serve = r < .62 + p.st.spin / 500 ? 'kick' : 'slice';
    else serve = r < .5 + (p.st.srv - 85) / 60 ? 'flat' : r < .85 ? 'slice' : 'kick';
    const deuce = m.score.right;
    // Con variedad: abierto, cuerpo o a la T; el experto busca el revés
    let tu = [-.92, 0, .92][Math.floor(Math.random() * 3)];
    if (Math.random() < L.exploit * .5) { const bhLeft = o.hand > 0; tu = bhLeft ? .92 : -.92; }
    if (L.variety < .5) tu *= .6;
    if (second) tu *= .7; if (this.C.saque && !second) { serve = 'flat'; tu = Math.random() < .5 ? .95 : -.95; }
    return { serve, tu, td: second ? .35 : .55, power: second ? rnd(.25, .5) : clamp(rnd(.7, 1) * (.7 + L.power * .4), 0, 1), dev: gauss() * L.sd * .8, errMul: L.err ** .55 * (second ? .72 : 1), deuce, k: L.k };
  }
  noteUserError(kind) { if (kind === 'fh') this.mem.errF++; else if (kind === 'bh') this.mem.errB++; }
}

export const RAD = 1.35; // radio del círculo de remate
/** Control humano: te mueves tú, eliges el tiro con una tecla y la dirección pulsada apunta. Sin anillos ni ventanas de tiempo. */
export class HumanBrain {
  constructor(p, input, match, settings) { this.p = p; this.in = input; this.m = match; this.set = settings; this.fc = {}; this.ic = {}; this.pend = null; this.has = false; this.swung = false; this.next = 0; this.early = null; p.speedMul = 1.22; }
  newPoint() { this.pend = null; this.early = null; this.has = false; this.swung = false; this.plan = null; this.rem = null; this.p.chg = 0; this.in.flush(); this.in.resetAim(); }
  onIncoming(shot) { this.p.chg = 0; this.swung = false; this.next = 0; this.serve = shot.type === 'serve'; this.has = true; this.plan = null; this.pend = this.early && this.m.now - this.early.t < .5 ? this.early : null; this.early = null; this.in.resetAim(); }
  onOwnHit() { this.p.chg = 0; this.has = false; this.pend = null; this.early = null; }
  /** Golpe al aire: si la bola sigue viva, se puede volver a intentar con el mismo tiro */
  falla(req) { if (!this.has || this.m.bounces > 1) return; this.swung = false; this.next = 0; this.pend = { type: req.type, t: this.m.now, t0: this.m.now }; }
  update(dt) {
    const p = this.p, m = this.m, now = m.now, I = this.in, A = this.set.assist; if (m.phase !== 'rally') return;
    const incoming = this.has && m.lastHitter !== p.idx; let e; while ((e = I.take())) { if (e.k !== 'down') continue; if (e.shot === 'super') { this.fireSuper(); if (!p.supOn) continue; } if (e.shot === 'tech') { this.armTech(); continue; } if (e.shot === 'dash') { const pl = this.plan; let x = I.du, y = I.dv; if (!x && !y && incoming && pl) { x = pl.u - p.u; y = pl.v - p.v; } if (!p.swing && p.dash(x, y)) m.emit('dash', { p }); else m.emit('noDash', { p }); continue; } const q = { type: e.shot === 'super' ? 'top' : e.shot, t: now }; if (incoming && !this.swung) { if (!this.pend) q.t0 = now; else q.t0 = this.pend.t0 || this.pend.t; this.pend = q; } else this.early = q; }
    if (p.swing && !p.swing.hit) { I.aimKeys(dt); m.settle(p, dt); p.swing.req.tu = I.ax; p.swing.req.td = I.ay; return; }
    if (!incoming || this.swung) this.rem = null; let c = incoming ? findContact(p, m.traj, now, this.fc) : null; { const R = this.rem; if (R && Math.abs(p.u - R.u) < RAD && Math.abs(p.v - R.v) < RAD && R.t > now) { const T = m.traj, i = R.i * 3; c = this.fc; c.t = R.t; c.x = T.p[i]; c.y = T.p[i + 1]; c.z = T.p[i + 2]; c.du = c.x * p.side - p.u; c.dv = c.z * p.side - p.v; c.air = R.air; c.cost = 0; c.rem = 1; } else if (c) c.rem = 0; } let du = I.du, dv = I.dv; const lat = Math.abs(du) > .1, dep = Math.abs(dv) > .1;
    if (incoming && !this.swung && now >= this.next) { this.next = now + .08; this.plan = intercept(p, m.traj, now, { bh: wingBias(p) * .3, prefV: Math.min(12.6, p.v + .4), hurry: .3, air: p.v < 7 ? 0 : 3.6, hi: false }, this.ic); this.remate(incoming, now); }
    if (this.pend && incoming && !this.swung && p.chargeShot(dt)) m.emit('charged', { p });
    const pl = incoming && !this.swung ? this.plan : null, T = m.traj;
    // Bola corta que se escapa: sprint hacia delante y, si está a punto de botar dos veces, estirada con el tiro que hayas pedido
    const corta = !!pl && !this.serve && pl.v < p.v - .9; p.speedMul = corta ? 1.42 : 1.22;
    if (this.pend && pl && !this.serve && p.downT <= 0) { const i = Math.round((now + LEAD - T.t0) / TRAJ_DT); if (i > 0 && i < T.n && i >= T.b2 - 4 && i <= T.b2) { const x = T.p[i * 3], y = T.p[i * 3 + 1], z = T.p[i * 3 + 2], du2 = x * p.side - p.u, dv2 = z * p.side - p.v; if (z * p.side > .1 && Math.abs(du2) < 3.6 + p.rx && Math.abs(dv2) > 1.0 && Math.abs(dv2) < 3.6) { const q = this.pend, k = { t: now + LEAD, x, y, z, du: du2, dv: dv2, air: i < T.b1, f: dv2 + .42 }; this.swung = true; this.pend = null; m.startDive(p, k); m.swingAt(p, k, { type: q.type, tu: I.ax, td: I.ay, power: .4 + .6 * p.chg, chg: p.chg, dev: 0, sup: null, tech: null, errMul: m.two ? .6 : .2 }, now + LEAD); return; } } }
    // Con el tiro pedido y la bola al alcance, los pies se plantan y las flechas pasan a apuntar
    this.planted = !!(this.pend && c && !corta && c.t - now < .5 && Math.abs(c.du) < 1.9 && c.cost < 1.4); if (this.planted) I.aimKeys(dt);
    if (p.dashT > 0) p.move(0, 0, true, dt, m.surf); else if (this.planted) { const h = Math.sign(c.du) || p.hand, gu = c.du - h * .8, gv = pl ? pl.v - p.v : 0; p.move(clamp(gu * 2.4, -1, 1), clamp(gv * 2, -.8, .8), true, dt, m.surf); }
    else if (lat || dep) { if (A !== 'off' && !incoming && !dep) dv = this.vuelta(); if (A !== 'off' && pl && !dep && (this.pend || pl.t - now < .75)) { dv = clamp((pl.v - p.v) * 1.2, corta ? -1 : -.85, .85); if (corta) du *= clamp(Math.abs(pl.u - p.u) / Math.max(.5, p.v - pl.v), .25, 1); } if (A !== 'off' && c && c.t - now < .4 && Math.abs(c.du) < .5) du -= (Math.sign(c.du) || p.hand) * .4; p.move(du, dv, true, dt, m.surf); }
    else if (pl && A === 'full' && !(landsOut(m.traj, p.side, 0) > .5 && !this.serve)) p.goTo(pl.u, pl.v, dt, m.surf, 1, true);
    else if (pl && A !== 'off' && (this.pend || pl.t - now < .75)) { const near = Math.abs(pl.u - p.u) < 1.5; p.move(near || corta && this.pend ? clamp((pl.u - p.u) * 2.2, -.9, .9) : 0, clamp((pl.v - p.v) * 1.2, corta ? -1 : -.85, .85), true, dt, m.surf); }
    else if (!incoming && A === 'full') p.goTo(0, p.v < 6 ? 3 : 12.6, dt, m.surf, .8); else p.move(0, A !== 'off' && !incoming ? this.vuelta() : 0, false, dt, m.surf);
    if (!incoming || this.swung) return;
    if (this.pend || (c && c.t - now < .5)) { p.prep = clamp(p.prep + dt * (this.pend ? 6 : 2.5), 0, this.pend ? 1 : .5); if (c) p.prepSide = Math.sign(c.du * p.hand) || 1; }
    if (!c || !this.pend) return; if (now < c.t - LEAD - .004) return; if (this.serve && m.traj.b1 > 0 && m.traj.t0 + m.traj.b1 * TRAJ_DT > now + LEAD) return;
    const far = Math.abs(c.du); if (far > (m.lastShot && m.lastShot.fin ? 3.8 : 3.7) + p.rx || c.t < now - .05) return; if (!c.rem && Math.abs(c.dv + p.vz * p.side * -LEAD) > 1.25) return; const q = this.pend; this.swung = true; this.pend = null; if (!c.rem && far > 2.3 + p.rx * .5 && c.y < 2) m.startDive(p, c);
    m.swingAt(p, c, { type: q.type, tu: I.ax, td: I.ay, power: .4 + .6 * p.chg, chg: p.chg, dev: 0, sup: p.supOn ? p.data.sup.kind : null, tech: p.techOn ? p.data.el : null, errMul: m.two ? .6 : .2, rem: !!c.rem }, Math.max(c.t, now + .06));
  }
  /** Bola alta para rematar: se elige un punto y ahí se queda el círculo. Dentro de él, cualquier tiro que no sea dejada ni globo es remate */
  remate(incoming, now) {
    const m = this.m, p = this.p, T = m.traj, S = m.lastShot; if (!incoming || !S || this.serve || !(m.chance === p.idx || S.type === 'lob')) { this.rem = null; return; }
    const R = this.rem; if (R && R.t0 === T.t0 && R.t > now + .05 && Math.hypot(R.u - p.u, R.v - p.v) - RAD < p.maxSpeed(true) * 1.1 * (R.t - now)) { Object.assign(this.ic, R); return; }
    const q = intercept(p, T, now, { bh: .4, prefV: p.v, hurry: .25, air: 0, hi: true }, this.ir || (this.ir = {})); this.rem = q && q.y > 1.7 && q.margin > -.12 ? { ...q, t0: T.t0 } : null; if (this.rem) { Object.assign(this.ic, this.rem); this.plan = this.ic; }
  }
  /** Tú decides dónde te plantas: nadie te devuelve a la línea de fondo */
  vuelta() { return 0; }
  /** Con la barra llena, el siguiente golpe es el súper */
  fireSuper() { const p = this.p; if (p.supOn) return; if (p.sup < 1 || !this.m.supers) { this.m.emit('superNo', { p }); return; } p.supOn = true; this.m.emit('superArmed', { p }); }
  /** Técnica de tu nación en el próximo golpe; volver a pulsar la cancela */
  armTech() { const p = this.p; if (p.techOn) { p.techOn = false; return; } if (p.sup < p.tc || !this.m.supers) { this.m.emit('superNo', { p }); return; } p.techOn = true; this.m.emit('techArmed', { p }); }
  noteUserError() {}
}
