// Jefes gigantes: criaturas de quince metros con esqueleto propio. Cumple el mismo contrato que Avatar.
// Orden: gestos por claves → muelles del cuerpo → manos → pose guardada → huesos. La repetición solo rehace el último paso.
import * as THREE from 'three';
import { charMat, LIT } from './px.js';
import { POSE_N } from './avatar.js';
import { clamp, smooth } from './util.js';
import { V, Rig, tiende, curva, brazo, Colgajo, pista } from './rig.js';
import { bicho, MED } from './bichos.js';
import { gesto as GES } from './gestos.js';
const PI = Math.PI, S = 5.4, M4 = THREE.Matrix4, lerp = (a, b, t) => a + (b - a) * t, two = (f) => { f(1, 'R', 0); f(-1, 'L', 1); };
/** Pistas con muelle (arrastran un poco y se pasan de largo) y pistas directas */
const MU = ['pit', 'rol', 'tor', 'y', 'sq', 'hx', 'hy', 'hz', 'hp', 'hr'], DI = ['boca', 'par', 'cej', 'cl', 'ab', 'fl', 'up', 'out', 'fw', 'rx', 'ry', 'rz', 'lx', 'ly', 'lz', 'mx', 'my', 'nin', 'ola', 'pat', 'tro', 'ore', 'ten', 'humo', 'pelo', 'arena', 'sp', 'col'];
const cero = () => { const o = {}; for (const k of MU) o[k] = k === 'sq' ? 1 : 0; for (const k of DI) o[k] = 0; return o; };
const _a = V(), _b = V(), _c = V(), _d = V(), _e = V(), _t = new M4(), _u = new M4(), _eu = new THREE.Euler(), UP = V(0, 1, 0), FR = V(0, 0, 1);
/** El vientre de una cuerda mira al frente si va de pie y al suelo si va tumbada */
const vientre = (T, o) => o.set(0, -T.z, T.y);
export class Gigante {
  constructor(data) {
    this.id = data.id; const D = this.D = MED[data.id], B = this.B = bicho(data.id); this.gig = true; this.group = new THREE.Group(); this.group.scale.setScalar(S); this.mat = charMat({ skinned: true, side: THREE.DoubleSide }); this.rig = new Rig(B, this.mat, this.group); this.mesh = this.rig.mesh; this.has = (n) => B.i[n] !== undefined;
    this.hands = [1, -1].map((s) => ({ s, p: V(), pl: V(), st: null, rx: 0, ry: 0, cl: 0, ab: 0 })); this.P = new Float32Array(POSE_N); this.phase = 0; this.lastStep = 0; this.slid = false; this.x = 0; this.z = -23.9; this.t = Math.random() * 9; this.sube = 1; this.stun = 0; this.wStun = 0; this.boca = 0; this.wBoca = 0; this.golpeT = 9; this.cierra = 0; this.wCierra = 0; this.act = 0; this.furia = 0; this.slam = [null, null]; this.hy = 0; this.hp = 0; this.muere = 0; this.mu = 0; this.incl = 0;
    this.o = cero(); this.q = cero(); this.v = cero(); this.v.sq = 0; this.ges = null; this.gw = 0; this.spin = 0; this.vx = 0; this.ox = 0; this.fk = [0, 0]; this.fv = [0, 0]; this.oc = 6; this.moodT = null; this.onPisa = null; this.M = { racket: new THREE.Object3D() }; this.c = { meshes: [this.mesh, this.mesh], expr: { value: 0 } };
    this.mat.uniforms.uTintK = { value: 0 }; this.mat.uniforms.uTintC = { value: new THREE.Color('#fff') }; this.E = Array.from({ length: 4 }, () => new M4()); this.H = V(); this.pts = {}; this.fl = [0, 0, 0]; this.cj = {}; this.tA = null; this.colgajos(); this.reset();
  }
  /** Partes con inercia de cada criatura */
  colgajos() {
    const c = this.cj, id = this.id; if (id === 'dragon') c.q = new Colgajo(10, 2.9, { duro: 34, freno: 6 });
    else if (id === 'leviatan') { c.q = new Colgajo(7, 1.75, { duro: 30, freno: 5 }); two((s, q) => { c['g' + q] = new Colgajo(7, .95, { duro: 60, freno: 5 }); }); }
    else if (id === 'vendaval') { for (let i = 0; i < 5; i++) c['cola' + i] = new Colgajo(6, 1.55 - Math.abs(i - 2) * .16, { duro: 44, freno: 6 }); for (let i = 0; i < 3; i++) c['cr' + i] = new Colgajo(5, .62 - Math.abs(i - 1) * .10, { duro: 90, freno: 7 }); }
    else if (id === 'ojo') { for (let i = 0; i < 9; i++) c['h' + i] = new Colgajo(5, .58 + (i % 2) * .16, { duro: 80, freno: 7 }); for (let i = 0; i < 6; i++) c['t' + i] = new Colgajo(7, 1.15 + (i % 2) * .30, { duro: 26, freno: 4 }); }
    else if (id === 'mamut') c.t = new Colgajo(9, 1.42, { duro: 60, freno: 9 }); else if (id === 'duna') c.v = new Colgajo(5, .46, { duro: 70, freno: 6 });
  }
  reset() { this.mu = 0; this.muere = 0; this.ges = null; this.gw = 0; for (const h of this.hands) { h.p.set(this.x + h.s * this.D.rest[0] * S, this.D.rest[1] * S, this.z + this.D.rest[2] * S); h.pl.copy(h.p); h.st = null; h.o0 = null; } }
  ruge() { this.pon('ruge'); }
  hit(k = 1) { this.golpeT = 0; this.v.pit -= 2.6 * k; this.v.sq -= 2.2 * k; this.v.hz -= 3 * k; this.v.rol += (Math.random() - .5) * 4 * k; this.pon('duele'); for (const c of Object.values(this.cj)) c.tira((Math.random() - .5) * 9, 3, -7 * k); }
  /** Gesto pedido por la regla del jefe. La furia no se interrumpe */
  gesto(k) { if (this.mu || (this.ges && (this.ges.k === 'furia' || this.ges.k === 'ruge') && k !== 'furia')) return; this.pon(k); }
  pon(k) { const G = GES(this.id, k); if (!G || this.mu) return; this.ges = { k, G, t: 0, idle: k.startsWith('idle') }; this.oc = 5 + Math.random() * 5; }
  cae() { this.mu = 1; this.ges = null; this.v.pit -= 1.5; }
  /** Gesto en curso, inercia, preparación del manotazo y muelles */
  cuerpo(dt, st, tt, sw) {
    const o = this.o, q = this.q, v = this.v, h = this.ges; for (const k of MU) o[k] = k === 'sq' ? 1 : 0; for (const k of DI) o[k] = 0; const vx = (this.x - this.ox) / Math.max(dt, .004); this.ox = this.x; this.vx += (clamp(vx, -9, 9) - this.vx) * (1 - Math.exp(-dt * 8)); const busy = sw || st.prep > .12 || st.pose === 'toss';
    if (h) {
      const G = h.G, u0 = h.t / G.d; h.t += dt; const u = h.t / G.d; if (G.at && u0 < G.at && u >= G.at && this.onPisa) this.onPisa(h.k); this.gw += ((h.idle && busy ? 0 : 1) - this.gw) * Math.min(1, dt * (h.idle && busy ? 9 : 16)); if (u >= 1 || (h.idle && busy && this.gw < .05)) { this.ges = null; this.gw = 0; }
      else { const w = this.gw; for (const k in G.k) { if (o[k] === undefined) continue; const x = pista(G.k[k], u); o[k] = k === 'sq' ? 1 + (x - 1) * w : x * w; } if (o.col) { const s = o.col * dt * 60; for (const n of ['q', 'cola1', 'cola3']) if (this.cj[n]) this.cj[n].tira(s * .6, Math.abs(s) * .15, 0); } }
    } else if (!busy && !this.stun && st.pose !== 'serve') { this.oc -= dt; if (this.oc < 0) this.pon(Math.random() < .5 ? 'idle1' : 'idle2'); }
    const md = st.mood; if (md && md.t !== this.moodT) { this.moodT = md.t; if (!(this.ges && !this.ges.idle)) { if (md.k === 'happy' || md.k === 'win') this.pon('festeja'); else if (md.k === 'sad') this.pon('rabia'); } }
    const s = this.act ? -1 : 1; o.rol -= this.vx * .024; o.tor += this.vx * .02; if (sw && tt < 0) { o.pit -= .06; o.tor += s * .34; o.rol += s * .06; o.hz -= .08; } else if (sw && tt < .30) { const k = 1 - tt / .30; o.pit += .20 * k; o.tor -= s * .50 * k; o.rol -= s * .10 * k; o.hz += .20 * k; o.sq -= .05 * k; } else if (st.prep > .12) { o.pit -= .06 * st.prep; o.tor += s * .26 * st.prep; o.rol += s * .05 * st.prep; o.sq += .03 * st.prep; }
    const w = this.wStun; o.rol += this.incl + Math.sin(this.t * 2.6) * .10 * w; o.pit += .16 * w; o.hr += Math.sin(this.t * 2.6 - .8) * .30 * w;
    for (const k of MU) for (let i = 0, n = Math.ceil(dt / .012), d = dt / n; i < n; i++) { v[k] += ((o[k] - q[k]) * 230 - v[k] * 21) * d; q[k] += v[k] * d; } const e = Math.min(1, dt * 15); for (const k of DI) q[k] += (o[k] - q[k]) * e;
    this.spin += dt * o.sp; if (this.mu) this.muere = Math.min(1, this.muere + dt / 2.8); for (let i = 0; i < 2; i++) { const g = this.furia > i ? 1 : 0; this.fv[i] += ((g - this.fk[i]) * 120 - this.fv[i] * 11) * dt; this.fk[i] += this.fv[i] * dt; }
    const f = this.golpeT < .14 ? 1 - this.golpeT / .14 : 0; this.mat.uniforms.uTintK.value = Math.max(LIT.uTintK.value, f * .9); this.mat.uniforms.uTintC.value.copy(LIT.uTintC.value); if (f) this.mat.uniforms.uTintC.value.set('#ffffff');
  }
  /** Mundo: posición de la boca, para el fuego */
  bocaW(o) { return o.set(0, -.08, .95).applyMatrix4(this.rig.M('cab')).applyMatrix4(this.group.matrixWorld); }
  update(dt, st) {
    dt = Math.min(dt, .05); this.t += dt; const D = this.D, T = this.t, e = (k) => 1 - Math.exp(-k * dt); this.golpeT += dt; this.wStun += (this.stun - this.wStun) * e(6); this.wCierra += (this.cierra - this.wCierra) * e(5); const w = this.wStun, libre = D.ala || D.orbe;
    this.x += (clamp(st.x * .42, -3, 3) - this.x) * e(2.4); this.z += (-23.9 + clamp((st.z + 12.5) * .3, -1, 1.6) - this.z) * e(2.2); const sw = st.swing, tt = sw ? st.now - sw.tc : 9; this.cuerpo(dt, st, tt, sw); const q = this.q, cx = sw && sw.c ? sw.c.x : st.x + (st.prepSide || 1) * -.7; if (tt > .34 || tt < -.14) this.act = cx > this.x ? 0 : 1; const L = _a, gs = this.ges && this.gw > .1;
    this.hands.forEach((h, i) => {
      const R = D.rest, sl = this.slam[i], s = h.s; let k = 6, cl = .16, ab = 0, suelo = 0; h.on = false; if (!h.o0) h.o0 = h.p.clone(); L.set(this.x + s * R[0] * S, R[1] * S, this.z + R[2] * S);
      if (libre) { L.y += D.ala ? Math.sin(T * 3.2) * 1.7 : Math.sin(T * 1.3 + i * 2) * .5; L.z += D.ala ? Math.cos(T * 3.2) * .7 : Math.cos(T * .9 + i) * .35; }
      else { // Manos plantadas: solo dan un paso cuando el cuerpo se ha ido lejos
        const d = Math.hypot(L.x - h.pl.x, L.z - h.pl.z); if (!h.st && d > 1.15 && !(this.hands[1 - i].st)) h.st = { t: 0, x: h.pl.x, z: h.pl.z }; if (h.st) { const b = h.st; b.t += dt / .34; const u = Math.min(1, b.t), g = smooth(u); h.pl.x = lerp(b.x, L.x, g); h.pl.z = lerp(b.z, L.z, g); L.set(h.pl.x, L.y + Math.sin(u * PI) * 1.5, h.pl.z); k = 26; cl = .5 * Math.sin(u * PI); if (u >= 1) h.st = null; } else L.set(h.pl.x, L.y, h.pl.z); suelo = 1; }
      const g = i ? [q.lx, q.ly, q.lz] : [q.rx, q.ry, q.rz], ux = q.out + g[0], uy = q.up + g[1], uz = q.fw + g[2]; if (gs) { L.x += s * (s > 0 ? 1 : 1) * (q.out + (i ? q.lx : q.rx)) * 4.6; L.y += uy * 5.2; L.z += uz * 4.6; k = 14; cl = q.cl; ab = q.ab; L.y = Math.max(L.y, R[1] * S * .55); void ux; }
      if (w > .3) { L.y = .9; L.x += s * 1.6; k = 4; cl = .3; }
      else if (sl) { const u = (st.now - sl.t) / (sl.at - sl.t); if (u < .72) { L.set(sl.x + s * .6, 9.2 + Math.sin(T * 26) * .10 * u, sl.z - 1.2); k = 9; ab = .9; cl = -.2; } else { L.set(sl.x, .85, sl.z - 1.0); k = 38; ab = 1; cl = -.12; } if (st.now > sl.at + .40) this.slam[i] = null; h.on = true; }
      else if (i === this.act && sw && tt < .34) { const c = sw.c || { x: st.x, y: 2.4, z: st.z }; if (tt < 0) { const u = clamp((tt + .15) / .15, 0, 1); if (!h.w0) h.w0 = h.p.clone(); L.copy(h.w0).lerp(_b.set(c.x, c.y, c.z - 1.1), u * u * u); L.y += Math.sin(u * PI) * .5; k = 1e3; } else { const u = tt / .34; L.set(c.x - s * 3.4 * smooth(u * 1.3), c.y + 2.0 * Math.sin(u * 2.2), c.z - 1.1 + 2.4 * Math.sin(u * 2.7)); k = 40; } ab = .8; cl = .1; h.on = true; }
      else if (i === this.act && (st.pose === 'toss' || (sw && sw.kind === 'serve'))) { L.set(st.x + s * 1.0, 7.0, st.z - 3.4); k = 9; ab = .6; } else if (i === this.act && st.pose === 'serve') { L.set(st.ball.x + s * .5, 1.9 + Math.sin(T * 2.4) * .3, st.ball.z - 1.5); k = 7; cl = .55; }
      else if (i === this.act && st.prep > .12) { L.set(st.x + s * (1.6 + 1.3 * st.prep), 3.4 + 1.5 * st.prep, st.z - 3.2 - 1.2 * st.prep); k = 8; ab = .7; cl = -.05; }
      if (!(i === this.act && sw && tt < 0)) h.w0 = null; if (k > 900) h.p.copy(L); else h.p.lerp(L, e(k)); if (suelo && !h.st && Math.hypot(h.p.x - h.pl.x, h.p.z - h.pl.z) > 3) { h.pl.x = lerp(h.pl.x, h.p.x, .02); }
      const iv = 1 / Math.max(dt, .004), z = e(15); h.rx += (clamp((h.p.y - h.o0.y) * iv * .026, -.9, .9) - h.rx) * z; h.ry += (clamp((h.p.x - h.o0.x) * iv * .022, -.8, .8) - h.ry) * z; h.o0.copy(h.p); h.cl += (cl - h.cl) * e(16); h.ab += (ab - h.ab) * e(14);
    });
    const b = st.ball || L, Hy = D.hAt[1] * S, Hz = this.z + D.hAt[2] * S, ty = clamp(Math.atan2(b.x - this.x, Math.max(2, b.z - Hz + 6)), -.9, .9), tp = clamp(Math.atan2(Hy - (b.y || 1), Math.max(4, b.z - Hz + 8)), -.3, .62), vo = gs && !this.ges.idle ? .45 : 1; this.gx = ty; this.gy = tp; this.hy += (ty * (1 - w) * vo - this.hy) * e(6); this.hp += ((tp * .8 * vo + w * .35) - this.hp) * e(6);
    this.wBoca += (Math.max(q.boca, this.boca, sw && Math.abs(tt) < .2 ? (sw.sup ? 1 : .45) : .08 + Math.max(0, Math.sin(T * 1.1)) * .10) - this.wBoca) * e(14); if (this.pis && T > this.pis) this.pis = 0; if (!this.pes || T > this.pes + .16) { if (T > (this.pes || 0) + 2 && Math.random() < dt * .45) this.pes = T; } this.phase += dt; this.write();
  }
  /** Guarda la pose (75 números) y la aplica */
  write() {
    const p = this.P, q = this.q, H = this.hands, T = this.t, bl = this.pes && T < this.pes + .15 ? Math.sin((T - this.pes) / .15 * PI) : 0; p[0] = this.x; p[1] = this.z; H.forEach((h, i) => { p[2 + i * 3] = h.p.x; p[3 + i * 3] = h.p.y; p[4 + i * 3] = h.p.z; p[30 + i * 2] = h.cl; p[31 + i * 2] = h.ab; p[34 + i * 2] = h.rx; p[35 + i * 2] = h.ry; });
    p[8] = this.hy; p[9] = this.hp; p[10] = this.wBoca; p[11] = this.wStun; p[12] = this.wCierra; p[13] = Math.max(0, 1 - this.golpeT / .5); p[14] = this.sube; p[15] = T; p[16] = q.pit; p[17] = q.rol; p[18] = q.y; p[19] = clamp(q.sq, .74, 1.28); p[20] = q.hz; p[21] = q.fl; p[22] = this.muere; p[23] = this.spin; p[24] = q.tor; p[25] = q.hx; p[26] = q.hy; p[27] = q.hr; p[28] = Math.max(q.par, bl, this.wStun * .55); p[29] = Math.max(q.cej, this.furia * .22); p[38] = q.mx + clamp((this.gx - this.hy) * 1.6, -1, 1); p[39] = q.my + clamp((this.gy - this.hp) * -1.2, -1, 1); p[40] = q.nin; p[42] = q.ola; p[43] = q.pat; p[44] = q.tro; p[45] = q.ore; p[46] = q.ten; p[47] = q.hp; p[48] = Math.max(.001, this.fk[0]); p[49] = Math.max(.001, this.fk[1]); p[50] = q.pelo; this.apply(p);
  }
  /** Punto del tronco ya doblado */
  en(o, x, y, z) { const Y = this.D.ys, E = this.E; let i = 0; while (i < 2 && y > Y[i + 1]) i++; const u = clamp((y - Y[i]) / (Y[i + 1] - Y[i]), 0, 1); o.set(x, y - Y[i], z).applyMatrix4(E[i]); _e.set(x, y - Y[i + 1], z).applyMatrix4(E[i + 1]); return o.lerp(_e, u); }
  rot(m, x, y, z, o = 'YXZ') { return m.makeRotationFromEuler(_eu.set(x, y, z, o)); }
  /** Hueso hijo: padre · salto entre reposos · giro · escala */
  hijo(n, par, rx, ry, rz, s = 1, dx = 0, dy = 0, dz = 0, o = 'YXZ') { const R = this.rig, a = R.h[R.i[n]], b = par.isMatrix4 ? [0, 0, 0] : R.h[R.i[par]], m = R.M(n); m.multiplyMatrices(par.isMatrix4 ? par : R.M(par), _u.makeTranslation(a[0] - b[0] + dx, a[1] - b[1] + dy, a[2] - b[2] + dz)); if (rx || ry || rz) m.multiply(this.rot(_u, rx, ry, rz, o)); if (s !== 1) m.scale(_e.set(s, s, s)); return m; }
  /** Cuerda libre: raíz y direcciones de reposo → huesos */
  cuelga(n, dt, a, rep, ref, rad = 1) { return tiende(this.rig, n, this.cj[n.replace(/_$/, '')].paso(dt, a, rep), ref, rad); }
  apply(p) {
    const D = this.D, R = this.rig, T = p[15], w = p[11], gp = p[13], id = this.id, dt = clamp(this.tA === null ? .016 : T - this.tA, 0, .05); this.tA = T; const f1 = p[48], f2 = p[49], G = this.group, k = 1 + (f1 + f2) * .035, sc = S * k, fl = (D.vuela ? D.vuela + Math.sin(T * 1.7) * .11 : 0) + p[18], sq = p[19] || 1, ws = 1 / Math.sqrt(sq); G.scale.setScalar(sc); G.rotation.set(0, 0, 0); G.position.set(p[0], -(D.baja || 0) * .72 - (1 - p[14]) * 20 - w * (D.vuela ? 1.6 : .5), p[1] - gp * 1.2);
    // Columna
    const br = Math.sin(T * 1.35), Y = D.ys, wt = D.vuela ? [.55, .15, .15, .15] : [0, .28, .36, .36], bw = [0, .010, .030, .016], ro = this._ro || (this._ro = new M4()); ro.makeTranslation(0, Y[0] + fl, 0);
    for (let i = 0; i < 4; i++) { if (i) ro.multiply(_t.makeTranslation(0, (Y[i] - Y[i - 1]) * sq * (1 + br * .008), 0)); ro.multiply(this.rot(_t, p[16] * wt[i], p[24] * wt[i], p[17] * wt[i])); const s = ws * (1 + br * bw[i]); this.E[i].copy(ro).scale(_e.set(s, sq, s * (1 + br * bw[i]))); R.M('e' + i).copy(this.E[i]); }
    // Cabeza
    const H = this.H; this.en(H, D.hAt[0], Math.min(D.hAt[1], Y[3]), D.hAt[2]); H.y += Math.max(0, D.hAt[1] - Y[3]) * sq; H.x += p[25] + Math.sin(p[8]) * .22 + Math.sin(T * .8) * (id === 'leviatan' ? .20 : .02); H.y += p[26] + Math.sin(T * 1.35 - .5) * .028 - w * .42 - Math.max(0, p[9] + p[47]) * .10; H.z += p[20] + w * .30 - gp * .22 + (id === 'leviatan' ? Math.sin(T * .9 + 1) * .10 : 0); const C = R.M('cab'); this.rot(C, p[9] + p[47] + p[16] * .35 - gp * .25, p[8] * .85 + p[24] * .5, p[27] + p[17] * .6); const hs = 1 + p[10] * .04; C.scale(_e.set(hs, hs, hs)).setPosition(H);
    if (this.has('man')) this.hijo('man', 'cab', p[10] * .58, 0, 0); this.cara(p, T, w); if (D.cu) { this.en(_a, ...D.cu); _b.set(0, .02, -.10).applyMatrix4(C); const e3 = id === 'leviatan' ? this.E[0] : this.E[3]; _c.set(...D.tan[0]).transformDirection(e3).multiplyScalar(Math.hypot(...D.tan[0])); _d.set(...D.tan[1]).transformDirection(C).multiplyScalar(Math.hypot(...D.tan[1])); if (id === 'leviatan') { _c.x += Math.sin(T * 1.1) * .22; _d.x += Math.sin(T * 1.1 + 1.4) * .14; } const n = this.nn || (this.nn = this.B.h.length && this.cuenta('c')); tiende(R, 'c', curva(this.pts.c || (this.pts.c = []), _a, _c, _b, _d, n), vientre); }
    // Brazos y manos
    two((s, q, i) => { const m = _a.set((p[2 + i * 3] - G.position.x) / sc, (p[3 + i * 3] - G.position.y) / sc, (p[4 + i * 3] - G.position.z) / sc), hp = this['_h' + q] || (this['_h' + q] = V()); hp.copy(m); this.brazo(s, q, 'b', 'm', hp, p[30 + i * 2], p[31 + i * 2], p[34 + i * 2], p[35 + i * 2], T, 1, w, p); });
    this[id](p, T, dt, f1, f2, w); for (const x of this.B.ex) { const s = x.f === 1 ? f1 : f2, m = R.M(x.n); m.multiplyMatrices(R.M(x.par), _u.makeTranslation(...x.d)).scale(_e.set(s, s, s)); } this.fin(p[22], T); R.sube();
  }
  cuenta(n) { let i = 0; while (this.has(n + i)) i++; return i; }
  brazo(s, q, b, m, hp, cl, ab, lx, ly, T, r, w, p) {
    const D = this.D, R = this.rig, M = R.M(m + q), E = this.E[id0(this.id)]; if (this.has(b + q + '0')) {
      const as = clamp((hp.z - 1) * .10, -.05, .22), up = clamp((hp.y - .5) * .09, -.06, .20); this.en(_a, s * D.sh[0], Math.min(D.sh[1], D.ys[3]), D.sh[2] + as); _a.y += Math.max(0, D.sh[1] - D.ys[3]) + up - w * .10; _b.copy(hp); if (!D.ala) _b.z -= .02; _c.set(s * D.pole[0], D.pole[1], D.pole[2]); if (D.ala) _c.y -= Math.max(0, hp.y - 1.6) * .8; const n = this['n' + b] || (this['n' + b] = this.cuenta(b + q)), P = this.pts[b + q] || (this.pts[b + q] = []); brazo(P, _a, _b, D.br[0], D.br[1], _c, n); void E;
      if (D.ala) { tiende(R, b + q, P, _d.set(s * -.15, -.12, 1), r); _c.copy(P[n - 1]).sub(P[n - 2]).normalize(); _d.set(0, -.10, 1).addScaledVector(_c, .12 * s - _c.z).normalize(); const x = _e.crossVectors(_c, _d).normalize(); M.makeBasis(x, _d.crossVectors(_c, x).normalize(), _c.clone()).multiply(this.rot(_t, lx * .5, 0, 0)).setPosition(hp); }
      else tiende(R, b + q, P, _d.copy(_c).negate(), r);
    } if (!D.ala) { this.rot(M, clamp((hp.y - .3) * -.55, -1.25, .3) + lx, clamp((hp.x - s * .9) * .32, -.8, .8) + ly, p[17] * .5 - ly * .5 + s * -.06, 'XYZ'); if (r !== 1) M.scale(_e.set(r, r, r)); M.setPosition(hp); }
    for (let i = 0; this.has(`${m}${q}${i}a`); i++) { const n = this['d' + m] || (this['d' + m] = this.dedos(m + q)), u = n > 1 ? i / (n - 1) - .5 : 0, tap = Math.max(0, Math.sin(T * 5.2 - i * .9 + s)) * Math.max(0, Math.sin(T * .45 + s * 1.7) - .72) * 1.5, c = D.ala ? cl * .25 + Math.sin(T * 3.2 - 1.2) * .16 : cl * 1.15 - ab * .10 + Math.sin(T * 1.6 + i * .7 + s) * .035 - tap; this.hijo(`${m}${q}${i}a`, m + q, c, u * (ab * .75 + (D.ala ? .85 + Math.sin(T * 3.2) * .10 : 0)), 0); this.hijo(`${m}${q}${i}b`, `${m}${q}${i}a`, D.ala ? c * .8 : cl * 1.35 + ab * .12 + tap * .6, 0, 0); }
    if (this.has(m + q + 'pa')) { this.hijo(m + q + 'pa', m + q, cl * .5, s * (cl * .5 - ab * .45), 0); this.hijo(m + q + 'pb', m + q + 'pa', cl * .5, s * cl * .8, 0); }
  }
  dedos(n) { let i = 0; while (this.has(n + i + 'a')) i++; return i; }
  /** Párpados, cejas y pupilas */
  cara(p, T, w) {
    const c = clamp(Math.max(p[28], p[12]), -.3, 1), cj = p[29], mx = clamp(p[38], -1, 1), my = clamp(p[39], -1, 1), orb = this.D.orbe; if (!this.has('pu')) return; if (orb) { const M = R0(this).M('cab'); _t.makeTranslation(0, 0, .40).multiply(this.rot(_u, -my * .42, mx * .48, 0)).multiply(_u.makeTranslation(0, 0, -.40)); this.rig.M('pu').multiplyMatrices(M, _t); const s = clamp(1 + p[40] * .35 - p[10] * .15, .35, 1.6), N = this.rig.M('ni'); N.copy(this.rig.M('pu')).multiply(_u.makeTranslation(0, 0, .84)).scale(_e.set(s, s, 1)); } else this.hijo('pu', 'cab', 0, 0, 0, 1, mx * .028, my * .018, 0);
    const q = Math.max(c, 0), a = -1.32 * (1 - q) + .10 * q + cj * .34 * (1 - q) - (c < 0 ? -c * .2 : 0), b = 1.30 * (1 - q) - .06 * q - cj * .10; this.hijo('pa', 'cab', a, 0, 0); this.hijo('pb', 'cab', b, 0, 0); two((s, n) => { if (this.has('ce' + n) && !orb) this.hijo('ce' + n, 'cab', 0, 0, s * (cj * .34 - Math.max(0, w) * .4), 1, s * -cj * .012, -cj * .030 + q * -.012 + p[10] * .012, 0); });
  }
  // ---------- Lo propio de cada criatura ----------
  dragon(p, T, dt, f1, f2, w) {
    const A = this.fl, d = [Math.sin(T * 2.0) * .20, Math.sin(T * 2.0 - .8) * .26, Math.sin(T * 2.0 - 1.6) * .30], k = [16, 10, 7], g = p[21] * .62 + p[10] * .10 - w * .5 + f2 * .10; for (let i = 0; i < 3; i++) A[i] += (g - A[i]) * Math.min(1, dt * k[i]); const M = this.E[3];
    two((s, q) => { const r = R0(this).M('a' + q + 0); r.multiplyMatrices(M, _u.makeTranslation(s * this.D.wAt[0], this.D.wAt[1] - this.D.ys[3], this.D.wAt[2])).multiply(this.rot(_t, 0, s * (.42 - A[0] * .5), s * (d[0] + A[0] - .12))); r.scale(_e.set(1 + f2 * .10, 1 + f2 * .10, 1)); this.hijo(`a${q}1`, `a${q}0`, 0, s * (.10 - A[1] * .30), s * (d[1] * .8 + A[1] * .55 - .10)); this.hijo(`a${q}2`, `a${q}1`, 0, s * (.16 - A[2] * .2), s * (d[2] * .8 + A[2] * .6 - .10)); });
    this.en(_a, .10, -.42, -.70); this.cuelga('q', dt, _a, (i, o) => { const t = i / 8, a = lerp(-.75, 1.05, smooth(t * 1.1)), v = Math.sin(T * 1.7 - i * .62) * (.16 + t * .34); o.set(Math.cos(a), Math.max(-.02, (t - .45) * 1.9) + v * .5 * t, Math.sin(a) + v * .6); }, vientre);
  }
  leviatan(p, T, dt, f1, f2) {
    const o = 1 + p[42] * .55, P = this.pts, ol = [['l0', -1.55, -.30, .82, 1.0], ['l1', 1.55, -.30, .82, 1.0], ['l2', -2.75, -.70, .52, .66], ['l3', 2.75, -.70, .52, .66]]; ol.forEach(([n, x, z, r, h], j) => { const L = P[n] || (P[n] = Array.from({ length: 9 }, () => V())), s = Math.sign(x), fa = T * 1.15 - Math.abs(x) * 1.1, hh = h * (1 + Math.sin(fa) * .20 * o) * (.75 + .25 * o), dx = Math.sin(fa * .7) * .16; for (let i = 0; i < 9; i++) { const a = i / 8 * PI, v = Math.sin(fa * 1.6 - i * .55 * s) * .07 * o; L[i].set(x + dx - s * Math.cos(a) * r, -.45 + Math.sin(a) * (hh + v), z + Math.sin(a * 2 + fa) * .08); } _d.set(x + dx, -.45, z); tiende(this.rig, n, L, (Tn, u, i) => u.copy(_d).sub(L[i]), 1); void j; });
    this.cuelga('q', dt, _a.set(3.45, -.5, -.85), (i, u) => { const t = i / 6; u.set(.35 + Math.sin(T * 1.4 - i * .5) * .30, 1 - t * .3, Math.cos(T * 1.1 - i * .4) * .25); }, (Tn, u) => u.set(-Tn.y, Tn.x, 0)); const C = this.rig.M('cab');
    two((s, q) => { _a.set(s * .15, -.02, .80).applyMatrix4(C); this.cuelga('g' + q, dt, _a, (i, u) => { const t = i / 5; u.set(s * (1 - t * .5), .30 - t * .9 + Math.sin(T * 2.4 - i * .8 + s) * .28, .55 - t * 1.5).transformDirection(C); }, UP);
      const g = Math.min(1, f2), E = _e.set(s * (1.28 + Math.sin(T * .9 + s) * .10), lerp(-1.1, 1.42 + Math.sin(T * 1.2 + s * 2) * .10 + p[26] * .5 + p[10] * .06, g), .52 + Math.sin(T * 1.1 + s) * .10 + p[20] * .5).clone(), K = this.rig.M('k' + q), sz = Math.max(.001, .60 * g); this.rot(K, p[9] * .8 + .10 + Math.sin(T * 1.7 + s) * .06 + p[47] * .6, p[8] * .9 - s * .24, s * -.12 + Math.sin(T * 1.3 + s) * .08).scale(_c.set(sz, sz, sz)).setPosition(E); this.hijo('j' + q, 'k' + q, Math.max(p[10] * .5, Math.max(0, Math.sin(T * 1.5 + s * 2)) * .28), 0, 0); _a.set(s * .30, -.55, -.12); _b.set(0, .02, -.10).applyMatrix4(K); _c.set(s * .9, .55, -.25); _d.set(0, .22, .30); tiende(this.rig, 'n' + q, curva(P['n' + q] || (P['n' + q] = []), _a, _c, _b, _d, 8), vientre, Math.max(.001, .72 * g)); });
  }
  vendaval(p, T, dt, f1, f2) {
    for (let i = 0; i < 5; i++) { const u = i - 2; this.en(_a, u * .09, .42, -.38); this.cuelga('cola' + i + '_', dt, _a, (j, o) => o.set(u * (.30 + p[21] * .12) + Math.sin(T * 1.6 - j * .5 + i) * .10, -1 + j * .06, -.55 + Math.sin(T * 1.9 - j * .6) * .16), FR); } const C = this.rig.M('cab'); for (let i = 0; i < 3; i++) { _a.set((i - 1) * .06, .33 - Math.abs(i - 1) * .02, .02 - i * .02).applyMatrix4(C); this.cuelga('cr' + i + '_', dt, _a, (j, o) => o.set((i - 1) * .34, 1 - j * .16 + p[29] * .3, -.35 - j * .26 + p[21] * .1).transformDirection(C), _d.set(1, 0, 0).transformDirection(C)); }
    two((s, q) => { this.en(_a, s * .27, .44, .06); const pt = p[43], y = Math.sin(T * 3.2 + 1) * .03; _b.set(s * (.32 + pt * .06), .02 + pt * .22 + y + p[18] * .9 + this.D.vuela * 0 + .32, .14 + pt * .34); _c.set(s * .04, -.16, .16); _d.set(0, -.18, -.02); tiende(this.rig, 'p' + q, curva(this.pts['p' + q] || (this.pts['p' + q] = []), _a, _c, _b, _d, 5), FR); this.rot(this.rig.M('z' + q), .35 - pt * .6 + Math.sin(T * 3.2) * .06, s * .10, 0).setPosition(_b);
      const g = Math.max(.001, f2), f = Math.sin(T * 3.2 - .9) * .55; this.en(_a, s * .46, 1.02, -.24); _b.set(s * (.46 + 1.25 * g), _a.y + (-.10 + f) * g, -.62); _c.set(s * .5 * g, .38 * g, -.10); _d.set(s * .5 * g, (-.10 + f * .6) * g, 0); tiende(this.rig, 'w' + q, curva(this.pts['w' + q] || (this.pts['w' + q] = []), _a, _c, _b, _d, 6), _e.set(0, -.1, 1).clone(), g); });
  }
  penon(p, T, dt, f1, f2) { for (let i = 0; i < 5; i++) { const a = T * (.35 + f2 * .35) + i * 1.257 + p[23], r = 1.75 + (i % 2) * .25, g = Math.max(.001, f1), m = this.rig.M('o' + i); this.rot(m, T * .6 + i, T * .4 + i * 2, 0).scale(_e.set(g, g, g)).setPosition(_a.set(Math.sin(a) * r, 1.35 + (i % 3) * .42 + Math.sin(T * 1.4 + i * 2) * .10 - (1 - Math.min(1, f1)) * 1.6, Math.cos(a) * r * .55 - .35)); } void dt; }
  ojo(p, T, dt, f1, f2) {
    const R = this.rig, C = R.M('cab'), y = this.H.y; this.rot(R.M('r1'), .62 + Math.sin(T * .5) * .16, T * .55 + p[23], .28 + Math.sin(T * .4) * .2, 'XZY').setPosition(this.H); this.rot(R.M('r2'), .80 + Math.sin(T * .37 + 2) * .16, -T * .38 - p[23] * .7, -.40 + Math.sin(T * .31) * .2, 'XZY').setPosition(this.H); { const g = Math.max(.001, f2); this.rot(R.M('r3'), PI / 2 + Math.sin(T * .8) * .25, T * 1.1 + p[23], 0, 'XZY').scale(_e.set(g, g, g)).setPosition(this.H); }
    for (let i = 0; i < 9; i++) { const a = -1.35 + i / 8 * 2.7; _a.set(Math.sin(a) * .74, Math.cos(a) * .74, .22).applyMatrix4(C); this.cuelga('h' + i + '_', dt, _a, (j, o) => o.set(Math.sin(a) + Math.sin(T * 1.8 - j * .7 + i) * .14, Math.cos(a) + .1, -.12 - j * .22 + p[40] * .3).transformDirection(C), _d.set(0, 0, 1).transformDirection(C)); }
    for (let i = 0; i < 6; i++) { const a = i / 6 * 2 * PI + .3; _a.set(Math.sin(a) * .42, -.76, Math.cos(a) * .38).applyMatrix4(C); const e = p[46]; this.cuelga('t' + i + '_', dt, _a, (j, o) => { const v = Math.sin(T * (1.9 + e * 3) - j * .75 + i * 1.3) * (.34 + e * .3); o.set(Math.sin(a) * (.35 + e * .9) + v * Math.cos(a), -1 + j * (.10 + e * .22), Math.cos(a) * (.30 + e * .8) - v * Math.sin(a)); }, _d.set(Math.sin(a), 0, Math.cos(a))); }
    for (let i = 0; i < 4; i++) { const a = T * .7 + i * PI / 2 + p[23] * .5, g = Math.max(.001, f1), m = R.M('s' + i); this.rot(m, p[9] + Math.sin(T * 2 + i) * .15, p[8] + Math.sin(T * 1.3 + i * 2) * .3, Math.sin(T * 1.6 + i) * .25).scale(_e.set(g, g, g)).setPosition(_a.set(Math.sin(a) * 1.75, y + Math.cos(a) * .95 + Math.sin(T * 1.9 + i) * .06, .35 + Math.sin(a * 2) * .25)); }
  }
  mamut(p, T, dt) {
    const C = this.rig.M('cab'); _a.set(0, -.14, .54).applyMatrix4(C); const tr = p[44] + p[10] * .12; this.cuelga('t', dt, _a, (i, o) => { const a = .10 + i * .11 + tr * (.55 + i * .22) - Math.sin(T * .9) * .05; o.set(Math.sin(T * 1.1 - i * .45) * (.12 + i * .025), -Math.cos(a), Math.sin(a)).transformDirection(C); }, (Tn, o) => o.set(0, -Tn.z, Tn.y).addScaledVector(UP, .001));
    two((s, q) => { const f = Math.sin(T * 1.5 + s * .4) * .10 + Math.max(0, Math.sin(T * .7 + s) - .85) * Math.sin(T * 14) * 1.4 + p[45] * .55; const m = this.rig.M('u' + q + 0); m.multiplyMatrices(C, _u.makeTranslation(s * .44, .14, -.10)).multiply(this.rot(_t, 0, s * (.50 - f), s * (.16 + p[45] * .10))); this.ea = this.ea || [0, 0]; const i = s > 0 ? 0 : 1; this.ea[i] += (f - this.ea[i]) * Math.min(1, dt * 9); this.hijo(`u${q}1`, `u${q}0`, 0, s * (f - this.ea[i]) * 1.6 + s * .12, 0); });
  }
  duna(p, T, dt, f1, f2, w) {
    const R = this.rig; _a.set(0, 0, -.04); this.rot(R.M('g0'), 0, T * .55 + p[23], 0).setPosition(_a.set(0, p[18] * .2, -.04)); R.M('g1').copy(this.E[0]).multiply(_t.makeTranslation(0, -this.D.ys[0], -.04)).multiply(this.rot(_u, 0, -T * .4 - p[23] * .6, 0)); const M = R.M('man'); _a.set(0, -.18, .22).applyMatrix4(M); this.cuelga('v', dt, _a, (i, o) => o.set(Math.sin(T * 1.7 - i * .6) * .12, -1, .22 + i * .10).transformDirection(R.M('cab')), _d.set(0, 0, 1).transformDirection(R.M('cab')));
    const g = Math.max(.001, f2); two((s, q, i) => { const o = 1 - i, z = Math.sin(T * 1.5 + s * 1.2); _a.set(s * lerp(.5, 1.52 + z * .10, g), lerp(.8, 1.98 + Math.cos(T * 1.2 + s) * .14 + p[18] * .5, g), .42 + z * .10); const hp = this['_n' + q] || (this['_n' + q] = V()); hp.copy(_a); this.brazo(s, q, 'd', 'n', hp, .25 + Math.sin(T * 1.8 + s) * .25 + p[30 + o * 2] * .3, .5, Math.sin(T * 1.5) * .12, s * .3, T, g * .80, w, p); }); this.rot(R.M('r1'), 0, T * .9, 0).premultiply(this.rot(_u, p[9] * .8, 0, p[27])).scale(_e.set(g, g, g)).setPosition(_a.set(0, .62 + Math.sin(T * 1.6) * .03, -.02).applyMatrix4(R.M('cab')));
  }
  /** Huesos de una misma mano o tentáculo comparten número: así viajan juntos y la malla no se estira */
  grupoHueso(i) { if (!this._gh) { const g = new Map(); this._gh = Object.keys(this.rig.i).map((n) => { const k = /^[mn][RL]/.test(n) ? n.slice(0, 2) : /^p[uab]$|^ni$|^x/.test(n) ? 'cab' : n.replace(/_\d+$/, ''); if (!g.has(k)) g.set(k, k === 'cab' ? 0 : g.size % 4); return g.get(k); }); } return this._gh[i]; }
  /** Colocación final según cómo cae cada criatura. d va de 0 a 1 */
  fin(d, T) {
    if (d <= 0) return; const G = this.group, E = smooth(d), id = this.id, L = this.rig.m, at = (m, f) => { const e = m.elements; _a.set(e[12], e[13], e[14]); f(_a, m); m.setPosition(_a); };
    if (id === 'penon') L.forEach((m, i) => at(m, (a) => { const h = (i * .618) % 1, t = clamp((d - h * .30) / .6, 0, 1), fu = smooth(clamp((d - .78) / .22, 0, 1)) * 2.4; a.y = Math.max(-.35 + h * .4, a.y - t * t * 4.2) - fu; a.x += (h - .5) * t * 2.2; a.z += t * (.3 + h * .9); m.multiply(this.rot(_t, t * (2 + h * 3), 0, t * (h - .5) * 5)); }));
    else if (id === 'ojo') { const k = d < .35 ? 1 + Math.sin(d * 70) * .07 * d / .35 : Math.max(.002, 1 - smooth((d - .35) / .55)); L.forEach((m, i) => at(m, (a) => { a.sub(this._f || (this._f = V(0, 1.9, .2))).applyAxisAngle(FR, E * 8 * (1 + this.grupoHueso(i) * .15)).multiplyScalar(k).add(this._f); m.multiply(this.rot(_t, 0, 0, E * 8)).scale(_e.set(k, k, k)); })); }
    else if (id === 'duna') L.forEach((m, i) => at(m, (a) => { const h = (i * .618) % 1, t = smooth(clamp((d - h * .28) / .66, 0, 1)); a.y = lerp(a.y, -.45, t); a.x *= 1 + t * .7; a.z *= 1 + t * .4; const e = m.elements; for (const c of [1, 5, 9]) e[c] *= Math.max(.03, 1 - t); for (const c of [0, 4, 8, 2, 6, 10]) e[c] *= 1 + t * .5; }));
    else if (id === 'mamut') { const f = d < .26 ? -.10 * Math.sin(d / .26 * PI) : Math.min(1, ((d - .26) / .32) ** 2.4); G.rotation.z = f * 1.25 + (d > .58 ? Math.sin((d - .58) * 40) * .06 * (1 - d) : 0); G.position.x -= f * 2; G.position.y += f * 2.5 - smooth(clamp((d - .75) / .25, 0, 1)) * 17; }
    else if (id === 'vendaval') { G.rotation.y = E * 13; G.rotation.z = Math.sin(d * PI) * .5; G.position.y += Math.sin(Math.min(1, d * 2.4) * PI) * 3 - E * 20; G.position.x += Math.sin(E * 13) * 3; }
    else { const lv = id === 'leviatan', up = Math.sin(clamp(d / .5, 0, 1) * PI), f = smooth(clamp((d - .3) / .5, 0, 1)); G.rotation.x = -up * .26 + f * (lv ? .25 : .50); G.rotation.z = Math.sin(d * 22) * .05 * (1 - d) + f * (lv ? -.3 : .16); G.position.y += up * 2.5 - f * f * 5 - smooth(clamp((d - .62) / .38, 0, 1)) * 18; G.position.z += f * (lv ? -2 : 5); }
    void T;
  }
  edge(a, b) { const h = this.hands[this.act].p; a.set(h.x - 1.1, h.y, h.z + 1.4); b.set(h.x + 1.1, h.y + .4, h.z + 1.4); }
  dispose() { this.group.removeFromParent(); this.mesh.skeleton.dispose(); this.mat.dispose(); }
}
const R0 = (g) => g.rig, id0 = () => 3;
