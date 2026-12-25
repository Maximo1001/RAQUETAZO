// Jugador lógico: posición, aceleración, resistencia y estado del golpe. Sin gráficos.
// Coordenadas locales: u = lateral (derecha del jugador mirando a la red), v = distancia a la red (>0 en su mitad).
import { clamp } from './util.js';
import { TECH_COST } from './shots.js';
import { RASGO } from './data/fichas.js';

export class Player {
  constructor(data, idx, side) {
    this.data = data; this.st = data.stats; this.idx = idx; this.side = side; this.hand = data.hand === 'L' ? -1 : 1;
    this.x = 0; this.z = side * 12.5; this.vx = 0; this.vz = 0; this.energy = 1; this.dist = 0;
    this.swing = null; this.prep = 0; this.prepSide = 1; this.mood = null; this.sliding = 0; this.goal = null; this.running = false; this.pose = 'ready';
    this.speedMul = 1; this.sup = 0; this.supOn = false; this.techOn = false; this.arcade = false; this.dashN = 2; this.dashT = 0; this.dx = 0; this.dz = 0; this.slowT = 0; this.chg = 0; this.downT = 0; this.dive = null;
    // Lo que cambian las bendiciones
    this.cg = 1; this.domK = 1; this.keep = 0; this.rx = 0; this.tc = TECH_COST; this.dashM = 2; this.dashK = 1; this.shield = 0; this.ringK = 1; this.zoneK = 1; this.edge = 0;
    // Lo que tiene de especial cada uno (RASGO en data/fichas.js)
    const q = (RASGO[data.id] || [])[2] || {}; this.alc = q.alc || 0; this.palo = q.palo || 0; this.alza = q.alza || 1; this.cansa = q.cansa || 1; this.hervor = q.hervor || 0; if (q.dash) this.dashM = this.dashN = 2 + q.dash; if (q.carga) this.cg = q.carga;
  }
  get u() { return this.x * this.side; } set u(a) { this.x = a * this.side; }
  get v() { return this.z * this.side; } set v(a) { this.z = a * this.side; }
  get speed() { return Math.hypot(this.vx, this.vz); }
  maxSpeed(run) {
    const s = (2.55 + this.st.spd * .0275) * (run ? 1.12 : .93);
    return s * (.8 + .2 * this.energy) * this.speedMul * (this.slowT > 0 ? .55 : 1);
  }
  /** Acelerón: dos cargas que se recuperan solas. Devuelve si ha salido */
  dash(du, dv) { const m = Math.hypot(du, dv); if (this.dashN < 1 || this.dashT > 0 || this.downT > 0 || m < .05) return false; this.dashN--; this.dashT = .17; this.dx = du / m * this.side; this.dz = dv / m * this.side; return true; }
  tickDash(dt) { this.dashN = Math.min(this.dashM, this.dashN + dt * .42 * this.dashK); if (this.slowT > 0) this.slowT -= dt; if (this.downT > 0) this.downT -= dt; }
  /** Carga del golpe: llena rápido con los pies plantados y despacio a la carrera. Devuelve true al llenarse */
  chargeShot(dt) { const f = this.chg >= 1; this.chg = Math.min(1, this.chg + dt * this.cg * (this.speed < 2.4 ? 1.9 : .7)); return !f && this.chg >= 1; }
  /** du,dv: dirección deseada en local (módulo<=1) */
  move(du, dv, run, dt, surf) {
    if (this.dashT > 0) { this.dashT -= dt; const v = (10.4 + this.st.acc * .022) * (this.dashT > 0 ? 1 : .58); this.vx = this.dx * v; this.vz = this.dz * v; this.x += this.vx * dt; this.z += this.vz * dt; this.u = clamp(this.u, -9.8, 9.8); this.v = clamp(this.v, .7, 19); this.running = true; this.dist += v * dt; return; }
    if (this.downT > .12) { du = dv = 0; }
    const m = Math.hypot(du, dv); if (m > 1) { du /= m; dv /= m; }
    const canRun = run && this.energy > .06;
    let vm = this.maxSpeed(canRun);
    if (dv > .3 && Math.abs(du) < .5) vm *= .82; // hacia atrás se corre menos
    if (this.prep > .3) vm *= .9;
    const tx = du * vm * this.side, tz = dv * vm * this.side;
    const braking = tx * this.vx + tz * this.vz < this.vx * this.vx + this.vz * this.vz - .5;
    let a = (7 + this.st.acc * .12) * (this.arcade ? 1.7 : 1);
    if (braking) a *= surf.slide < .6 ? .62 : surf.slide < 1 ? .85 : 1.15;
    const dx = tx - this.vx, dz = tz - this.vz, d = Math.hypot(dx, dz), stepA = a * dt;
    if (d <= stepA) { this.vx = tx; this.vz = tz; } else { this.vx += dx / d * stepA; this.vz += dz / d * stepA; }
    const sp = this.speed;
    this.sliding = surf.slide < .6 && braking && sp > 2.6 ? Math.min(1, this.sliding + dt * 8) : Math.max(0, this.sliding - dt * 5);
    this.x += this.vx * dt; this.z += this.vz * dt;
    this.u = clamp(this.u, -9.8, 9.8); this.v = clamp(this.v, .7, 19);
    this.running = canRun && sp > 3; this.dist += sp * dt;
    const sta = this.st.sta / 100, cap = clamp(1.06 - this.dist / (5200 + 9000 * sta), .55, 1);
    const drain = (sp / 6) ** 2 * (this.arcade ? .035 : run ? .085 : .04) * (1.65 - sta) * this.cansa;
    this.energy = clamp(this.energy + (sp < 1.5 ? .05 * (.5 + sta) : -drain) * dt, 0, cap);
  }
  charge(k) { k *= this.gain || 1; const f = this.sup >= 1; this.sup = clamp(this.sup + k, 0, 1); return !f && this.sup >= 1; }
  rest(k) { const sta = this.st.sta / 100; this.energy = Math.min(clamp(1.06 - this.dist / (5200 + 9000 * sta), .55, 1), this.energy + k * (.5 + sta * .7)); }
  /** Desplazamiento automático a un punto; devuelve true al llegar */
  goTo(u, v, dt, surf, factor = 1, run = false) {
    const du = u - this.u, dv = v - this.v, d = Math.hypot(du, dv);
    const vmax = this.maxSpeed(run) * factor, want = Math.min(vmax, d * 5.5), k = d > .02 ? want / this.maxSpeed(run) / d : 0;
    this.move(du * k, dv * k, run, dt, surf);
    return d < .12;
  }
  stop() { this.vx = this.vz = 0; }
}
