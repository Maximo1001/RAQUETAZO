// Tenista 3D articulado por geometrías: esqueleto procedural con cinemática inversa en brazos y piernas.
// La pose se escribe en un Float32Array (P) para poder grabarla y reproducirla en las repeticiones.
import * as THREE from 'three';
import { ligera, nitidez } from './lod.js';
import { clamp, lerp, smooth, damp } from './util.js';
import { dashDe, TONO, MOV } from './dashes.js';
import { clipFor, PREP, sampleClip, newPose, spinAt } from './golpes.js';
import { buildCharacter, frame } from './chars.js';
import { racketGeo, stringMat, racketMat } from './racket.js';
import { raqSkin } from './data/raqtraje.js';
import { Strand } from './strand.js';
import { FR, move, sample, STYLE } from './mocap.js';
import { anima, ANDA } from './anima.js';
import { GUARDIA } from './firma.js';

const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
// Índices de la pose (3 floats por punto)
const _cu = new THREE.Matrix4(), _cv = new THREE.Matrix4(), _cw = new THREE.Matrix4();
/** Tope blando: libre hasta el 65 % y luego frena sin pasar nunca de `l` */
const tope = (x, l) => { const a = Math.abs(x), k = l * .65; return a <= k ? x : Math.sign(x) * (k + (l - k) * (1 - Math.exp(-(a - k) / (l - k)))); };
const J = { root: 0, pel: 1, che: 2, tR: 3, hR: 4, head: 5, hdir: 6, sR: 7, sL: 8, eR: 9, eL: 10, wR: 11, wL: 12, jR: 13, jL: 14, kR: 15, kL: 16, aR: 17, aL: 18, fR: 19, fL: 20, rd: 21, rn: 22 };
export const POSE_N = 25 * 3; // 23: inclinación x, z y estirón; 24: altura
const XT = 69;
/** Repertorio común: cada uno mezcla lo suyo con esto para no repetirse */
const POOL = { happy: ['victory-fist-pump', 'cheer-one-arms', 'chest-open', 'clapping', 'dab', 'cheer-two-arms', 'kick-spin', 'power-up'], nod: ['head-nod', 'yes', 'idle-shakeoff', 'chest-open'], sad: ['angry', 'confused', 'reject', 'tired-hunched', 'idle-hurt', 'kneel'], win: ['dance-arm-pump', 'dance-charleston', 'dance-simple', 'cheer-two-arms', 'dance-body-roll', 'clapping'], idle: ['idle-shakeoff', 'idle-foldarms', 'idle-subtle', 'idle-a'] };

const k = (t, h, rd, yaw, cr = .06, off = null, lean = 0) => ({ t, h, rd, yaw, cr, off, lean }), RS = 1.2, RL = .445 * RS;
const READY = k(0, [.14, 1.05, -.42], [-.18, .72, -.5], 0, .16, 2);
const SERVE_READY = k(0, [.2, 1.02, -.36], [-.1, .45, -.85], -.75, .05, [.02, 1.06, -.42]);

const _dm = new THREE.Matrix4(), _tg = new Float32Array(12);
const _m8 = new THREE.Matrix4(), _m9 = new THREE.Matrix4();
/** Formas de la mano libre: [dedos, índice, pulgar] */
const MANO = { r: [.42, .30, .35], a: [.06, .02, .0], p: [1.35, 1.35, 1.05], i: [1.30, .02, .95], c: [.72, .62, .55] };
export class Avatar {
  constructor(data, opts = {}) {
    this.opts = opts; this.d = data; this.hand = data.hand === 'L' ? -1 : 1; this.group = new THREE.Group(); this.S = data.height / 188 * 1.22;
    this.P = new Float32Array(POSE_N); this.phase = 0; this.head = 0; this.yawV = 0; this.legYaw = 0; this.dd = dashDe(data.id); this.dq = { t: 9, k: 0, on: 0, u: 0 }; this.sp = { x: 0, z: 0, q: 1, vx: 0, vz: 0, vq: 0, h: 9, hk: 0, ox: 0, oz: 0, lift: 0 }; this.crouch = 0; 
    this.bh = data.bh; this.cur = { h: V(.1, 1.05, -.4), rd: V(0, .7, -.6), yaw: 0, cr: .08, off: V(-.1, 1.05, -.4), lean: 0, two: 1 }; this.look = V(0, 1, -5); this.stepPhase = 0; this.t = Math.random() * 9;
    this.fr = new Float32Array(FR); this.f0 = new Float32Array(FR); this.fs = new Float32Array(FR); this.tp = new Float32Array(POSE_N); this.wL = 0; this.wU = 0; this.cy = 0; this.ck = ''; this.cb = 1; this.sty = STYLE[data.id] || STYLE.brasa; if (opts.cele) { this.sty = [...this.sty]; this.sty[3] = opts.cele; } this.mats = []; this.K = newPose(); this.K2 = newPose(); this.build(); if (data.id === 'gemelos') { this.par = new Avatar({ ...data, id: 'direte' }, { ...opts, racket: { ...(opts.racket || {}), id: opts.racket && opts.racket.id !== 'gemelos' ? opts.racket.id : 'gemelos' } }); this.tu = 0; this.kA = 0; this.lado = -1; } this._v = Array.from({ length: 14 }, () => V()); this._q = new THREE.Quaternion(); this._m = new THREE.Matrix4();
  }
  build() {
const c = this.c = buildCharacter(this.d, this.opts.skin), sk = this.opts.racket; this.O = c.O; this.group.add(c.group); this.mats = c.mats; const R = this.racket = new THREE.Group(), kid = this.d.id === 'direte' ? 'gemelos' : this.d.id, rq0 = sk ? sk.id : kid, g = racketGeo((rq0 === kid && raqSkin(kid, this.opts.skin || 0)) || rq0, sk ? sk.coat : null), rm = racketMat(); this.mats.push(rm); c.tint.push(rm.uniforms);
    for (const [q, m] of [[g.g, rm], [g.s, stringMat(g.str)], [g.g, c.shade]]) { const e = new THREE.Mesh(q, m); e.frustumCulled = false; if (m === c.shade) e.renderOrder = -1; R.add(e); }
    R.scale.setScalar(RS); this.group.add(R); this.M = { racket: R }; this.cord = new Strand({ n: 3, len: .085, w: .0065, taper: 0, wind: .25, g: 7, r: 0, at: [0, -.168, 0], dir: [0, -1, 0], side: [1, 0, 0], col: g.charm.c2 }, this.group, rm, c.shade); this.charm = new THREE.Mesh(g.cg, rm); this.charm.frustumCulled = false; this.charm.matrixAutoUpdate = false; this.group.add(this.charm); this.group.scale.setScalar(this.S); this._f = Array.from({ length: 8 }, () => new THREE.Matrix4()); this._x = Array.from({ length: 12 }, () => V()); this.gripZ = .075 * ((c.hand || 1)); this._gi = new THREE.Matrix4(); this.sdt = 1 / 60;
  }
  /** Saltito de apoyo antes de reaccionar al golpe del rival */
  salto(k = 1) { const q = this.sp; if (q.h > .3) { q.h = 0; q.hk = k; } }
  /** Estirón o aplastón instantáneo que luego rebota */
  goma(k) { this.sp.vq += k; }
  /** Cuánto dura convertido: entra en un parpadeo, aguanta la carrera y se rehace al frenar */
  acel(dt, s) {
    const q = this.dq, on = s.dash ? 1 : 0; if (on && !q.on) { q.t = 0; q.ev = 1; } else if (!on && q.on) q.ev = 2; q.on = on; q.t += dt; const full = s.swing ? .55 : 1; q.k = on ? Math.min(full, q.k + dt / .045) : Math.max(0, q.k - dt / .20); if (q.k > full) q.k = full; q.u = on ? Math.min(1, q.t / .17) : q.k > 0 ? 1 : 0; const P = this.P; P[XT + 4] = q.k; P[XT + 5] = s.swing ? 0 : on ? q.u : 1 + (1 - q.k);
  }
  /** Lo que hace el cuerpo mientras dura */
  forma(P) {
    const k = P[XT + 4], u = P[XT + 5], G = this.group, D = this.dd, U = this.du || (this.du = [...this.c.tint, ...this.rmats()].map((q) => q)); if (k > 0 || this.dk0) { for (const q of U) if (q.uDi) { q.uDi.value.set(k, TONO[D.t], this.t); if (!this.dk0) { q.uDc.value.set(D.c); q.uDd.value.set(D.c2); } } this.dk0 = k > 0 ? 1 : 0; const vs = !(k > .5 && ['polvo', 'sombra', 'glitch', 'rayo'].includes(D.t)); if (vs !== this.vs) { this.vs = vs; this.racket.traverse((o) => { if (o.isMesh && !(o.material.uniforms && o.material.uniforms.uDi)) o.visible = vs; }); } } if (!(k > 0) || !u) return;
    const w = u <= 1 ? Math.min(1, u * 4) : Math.max(0, 2 - u), m = MOV[D.m] || 0, dir = P[1], e = u <= 1 ? u : 1; if (!m) return;
    if (m === 1) G.position.y -= 1.42 * this.S * w; else if (m === 2) { G.scale.y *= 1 - .93 * w; G.scale.x *= 1 + .5 * w; G.scale.z *= 1 + .5 * w; } else if (m === 5) G.rotation.y += e * 6.2832; else if (m === 6) { G.position.y += Math.sin(Math.min(1, u * .5) * Math.PI) * 1.0; G.scale.y *= 1 + .16 * w; } else if (m === 7) { G.rotation.x += .42 * w * Math.cos(this.head || 0); } else { const c = .82 * this.S, a = m === 3 ? -e * 6.2832 : -1.28 * w, hx = this.head || 0; void hx; G.rotation.x += a; const y = c - c * Math.cos(a), z = -c * Math.sin(a) * -1; G.position.y += y * (m === 3 ? .82 : .72); G.position.x += Math.sin(dir) * z * -1; G.position.z += Math.cos(dir) * z * -1; }
  }
  rmats() { const L = []; this.racket.traverse((o) => { if (o.material && o.material.uniforms && o.material.uniforms.uDi) L.push(o.material.uniforms); }); return L; }
  /** Inercia del cuerpo entero: se inclina al arrancar, frena hacia atrás, rebota al caer y tiembla al cargar */
  inercia(dt, s, sp, lx, lz, lift) {
    const q = this.sp, P = this.P, d = Math.max(dt, 1 / 240), ax = clamp((lx - q.ox) / d, -40, 40), az = clamp((lz - q.oz) / d, -40, 40); q.ox = lx; q.oz = lz; const run = clamp((sp - 2.4) / 3, 0, 1), ds = s.dash ? 1 : 0, st = s.stun || 0, cy = this.cy * 6.2832, sw = s.swing ? .35 : 1;
    let tx = (clamp(az * .0105, -.17, .20) + lz * .012 * run - (ds ? lz * .020 : 0)) * sw, tz = (clamp(-ax * .0105, -.18, .18) - lx * .014 * run - (ds ? lx * .024 : 0)) * sw + Math.sin(cy) * .045 * run * sw; if (st) { tx += Math.sin(this.t * 5.1) * .08; tz += Math.sin(this.t * 4.1) * .16; }
    for (const [a, v, t, k, c] of [['x', 'vx', tx, 190, 17], ['z', 'vz', tz, 190, 17], ['q', 'vq', 1 - (s.chg || 0) * .055 - (s.split ? .03 : 0) + (ds ? -.05 : 0), 420, 19]]) for (let i = 0, n = Math.ceil(d / .009), h = d / n; i < n; i++) { q[v] += ((t - q[a]) * k - q[v] * c) * h; q[a] += q[v] * h; }
    const dl = lift - q.lift; q.lift = lift; if (dl < -.0005 && lift < .03 && q.air) { q.vq -= 2.6; q.air = 0; } else if (lift > .12) q.air = 1; if (dl > .004) q.vq += dl * 9;
    q.h += dt; const H = .24, u = q.h / H; let y = u < 1 ? Math.sin(u * Math.PI) * .13 * q.hk : 0; if (u >= 1 && q.hk) { q.vq -= 1.5 * q.hk; q.hk = 0; } y += Math.abs(Math.sin(cy)) * .055 * run; q.q = clamp(q.q, .78, 1.22); const tr = (s.chg || 0) >= .99 ? Math.sin(this.t * 90) * .006 : 0;
    P[XT] = clamp(q.x, -.5, .5); P[XT + 1] = clamp(q.z, -.5, .5) + tr; P[XT + 2] = q.q; P[XT + 3] = y + (s.alto || 0);
  }
  // ---- Pose -----------------------------------------------------------------
  /** s: {x,z,face (yaw base), vx,vz, now, swing, prep, prepSide, pose, ball, mood, sliding, energy} */
  /** Dime y Direte: dos cuerpos para un jugador. Pega uno, el otro espera detrás, y al terminar el golpe se cambian */
  update(dt, s) {
    if (!this.par) { if (this.d.id === 'rastrojo') this.suelto(dt, s); return this.mueve(dt, s); } const B = this.par, sc = this.group.parent; if (B.group.parent !== sc) { if (sc) sc.add(B.group); else B.group.removeFromParent(); } B.group.visible = this.group.visible;
    const w = s.swing; if (w && w !== this.uw) { this.uw = w; this.ut = w.tc + .30; } if (this.ut !== undefined && (!w || s.now > this.ut || s.now < this.ut - 3)) { this.ut = undefined; this.tu ^= 1; this.lado = s.x > .4 ? -1 : s.x < -.4 ? 1 : this.lado; }
    const k0 = this.kA; this.kA = damp(this.kA, this.tu, 7.5, dt); const v = dt > 1e-4 ? (this.kA - k0) / dt : 0, cf = Math.cos(s.face), sf = Math.sin(s.face), junto = s.par, lx = (junto ? .92 : 1.15) * (this.ld = damp(this.ld ?? this.lado, junto ? -1 : this.lado, 5, dt)), lz = junto ? 0 : .95, X = lx * cf + lz * sf, Z = -lx * sf + lz * cf, c0 = junto ? .5 : 0;
    [this, B].forEach((a, i) => { const k = (i ? 1 - this.kA : this.kA) - c0, on = this.tu === i, q = a._st || (a._st = {}); Object.assign(q, s); q.x = s.x + X * k; q.z = s.z + Z * k; q.vx = s.vx + X * v * (i ? -1 : 1); q.vz = s.vz + Z * v * (i ? -1 : 1); if (!on) { q.swing = null; q.prep = 0; q.chg = 0; q.stun = 0; q.tilt = q.tiltY = 0; if (q.pose !== 'ready') q.pose = 'ready'; } a.mueve(dt, q); });
  }
  /** Quién lleva la raqueta ahora */
  get activo() { return this.par && this.tu ? this.par : this; }
  /** Rastrojo se desmonta cuando no llega, cuando se tira y en el acelerón */
  suelto(dt, s) { const w = s.swing, lejos = w && w.c && Math.abs(s.now - w.tc) < .26 ? clamp((Math.hypot(w.c.x - s.x, w.c.z - s.z) - .95) / .55, 0, 1) : 0, on = Math.max(lejos, s.tilt ? 1 : 0, s.dash ? 1 : 0, s.mood && s.mood.k === 'win' ? .5 + .5 * Math.sin(this.t * 5) : 0); this.dm = damp(this.dm || 0, on, on > (this.dm || 0) ? 26 : 9, dt); }
  desmonta(B, P) {
    const k = this.dm, t = this.t, m = _dm; const up = (n, y, x = 0, z = 0) => { const e = B[n].matrix.elements; e[12] += x; e[13] += y; e[14] += z; }; up('head', .34 * k + .05 * k * Math.sin(t * 19), .05 * k * Math.sin(t * 13)); m.makeRotationY(k * Math.sin(t * 9) * 1.1); { const e = B.head.matrix.elements, x = e[12], y = e[13], z = e[14]; B.head.matrix.premultiply(m).setPosition(x, y, z); }
    up('chest', .13 * k); const o = this.hand > 0 ? 'L' : 'R', q = o === 'R' ? 1 : -1; for (const s of ['R', 'L']) { up('ua' + s, .10 * k, (s === 'R' ? .07 : -.07) * k); up('sh' + s, -.03 * k); } up('fa' + o, .10 * k + .06 * k * Math.sin(t * 15), q * .16 * k); up('ha' + o, .26 * k + .08 * k * Math.cos(t * 12), q * .24 * k); void P;
  }
  mueve(dt, s) {
    const c = this.cur, hd = this.hand, v = this._v, S = this.S, O = this.O; this.sdt = dt; this.t += dt;
    const sp = Math.hypot(s.vx, s.vz);
    // Orientación: mira a la red y se gira hacia la carrera cuando corre
    const cf = Math.cos(s.face), sf = Math.sin(s.face), lx = s.vx * cf - s.vz * sf, lz = s.vx * sf + s.vz * cf; // local: frente = -z
    let want = 0; if (sp > 1.6) { const a = Math.atan2(-lx, -lz); want = clamp(a, -1.25, 1.25) * clamp((sp - 1.6) / 2.6, 0, 1); if (lz > Math.abs(lx)) want *= .25; }
    if (s.swing) want *= .35; if (s.freeFace !== undefined) want = s.freeFace;
    this.head = damp(this.head, want, s.swing ? 14 : 8, dt); let clip = null; if (s.swing) { const w = s.swing; if (!w._k) { const dx = (w.c.x - s.x) / S * cf - (w.c.z - s.z) / S * sf; w._k = clipFor(w, this.d, !!(w.req && w.req.chg >= .99), { y: w.c.y / S, x: dx, side: dx * lx > 0 ? Math.abs(lx) : 0, back: lz }, this.vm || (this.vm = {})); } clip = w._k; } const face = s.face + this.head + (clip ? spinAt(clip, s.now - s.swing.tc) * hd : 0); let kf0 = 0;
    const ch = Math.cos(face), sh = Math.sin(face);
    const toLocal = (o, x, y, z) => { const dx = (x - s.x) / S, dz = (z - s.z) / S; return o.set(dx * ch - dz * sh, y / S, dx * sh + dz * ch); };
    // Objetivo de brazos
    let lun = 0, lunK = 0; let tgt = this._t || (this._t = { h: V(), rd: V(), yaw: 0, cr: 0, off: V(), lean: 0, two: 0 }), rate = 10, lift = 0;
    const setK = (q, mir = hd) => { tgt.h.set(q.h[0] * mir, q.h[1] + O.dy, q.h[2]); tgt.rd.set(q.rd[0] * mir, q.rd[1], q.rd[2]); tgt.yaw = q.yaw * mir; tgt.hy = tgt.yaw * .45; tgt.b = 0; tgt.cr = q.cr; tgt.two = q.off === 2 ? 1 : 0; if (q.off && q.off !== 2) tgt.off.set(q.off[0] * mir, q.off[1] + O.dy, q.off[2]); else tgt.off.set(-.35 * mir, 1.02 + O.dy, -.15); };
    const m = s.mood, mt = m ? s.now - m.t : 0; let moodPose = null;
    if (s.swing) {
      const sw = s.swing, t = s.now - sw.tc, Q = this.K; rate = t > .3 ? 26 : 400; kf0 = 1;
      let cwx = sw.c.x, cwy = sw.c.y; if (s.tilt) { const a = s.tilt, dx = cwx - s.x, dy = cwy - s.tiltY, c = Math.cos(a), q = Math.sin(a); cwx = s.x + dx * c + dy * q; cwy = -dx * q + dy * c; } const cp = toLocal(v[0], cwx, cwy, sw.c.z);
      { const ex = s.tilt ? 0 : clamp(Math.abs(cp.x) - 1.12, 0, .95); lunK = smooth(1 - Math.abs(t) / .34); lun = Math.sign(cp.x) * ex * lunK; }
      // La pose de contacto depende de la bola; las de armado suben o bajan con ella
      const hy = sw.kind === 'serve' || sw.anim === 'smash' ? 0 : clamp((cp.y - 1.05) * .55, -.5, .45), lf = sw.anim === 'smash' ? clamp((cp.y - 2.3 - O.dy) / (sw.big ? .8 : .34), .15, 1) : 1, con = (q, j) => { if (q.h !== 'C') return j === 0 ? q.h[0] * hd : j === 1 ? q.h[1] + O.dy + q.l * lf + (q.t < 0 ? hy : 0) : q.h[2]; const l = Math.hypot(...q.rd) || 1; return j === 0 ? cp.x - q.rd[0] / l * RL * hd : j === 1 ? cp.y - q.rd[1] / l * RL : cp.z - q.rd[2] / l * RL; };
      sampleClip(clip, t, con, Q); if (lf < 1) { Q.l *= lf; Q.L[2] *= lf; Q.R[2] *= lf; } tgt.h.set(Q.h[0], Q.h[1], Q.h[2]); tgt.rd.set(Q.rd[0] * hd, Q.rd[1], Q.rd[2]); tgt.yaw = Q.y * hd; tgt.hy = Q.p * hd; tgt.b = Q.b;
      tgt.cr = Q.c + (sw.kind === 'serve' ? 0 : clamp(1.05 - cp.y, 0, .75) * .46 * (1 - clamp(Math.abs(t) * 2.2, 0, 1))); tgt.two = Q.two; tgt.off.set(Q.o[0] * hd, Q.o[1] + O.dy + Q.l, Q.o[2]); lift = Math.max(0, Q.l);
    } else if (s.pose === 'toss') {
      // Trofeo: la mano libre acompaña la bola, la raqueta sube
      const q = clamp(s.tossT / .5, 0, 1), e = smooth(q); setK(SERVE_READY); rate = 26;
      tgt.h.set(lerp(.2, .38, e) * hd, lerp(1.0, 1.66, smooth(q * 1.2 - .2)) + O.dy, lerp(-.3, .26, e)); tgt.rd.set(lerp(0, .1, e) * hd, lerp(.2, .85, e), lerp(-.8, .3, e)); tgt.yaw = -lerp(.75, 1.15, e) * hd; tgt.cr = .06 + Math.sin(clamp(s.tossT / .75, 0, 1) * Math.PI) * .26; tgt.two = 0; tgt.hy = -lerp(.5, .95, e) * hd; tgt.b = .20 * e;
      tgt.off.set(-.05 * hd, lerp(1.1, 2.12, smooth(s.tossT / .3)) + O.dy, -.36);
    } else if (s.pose === 'serve') { setK(SERVE_READY); if (s.ball) { const bl = toLocal(v[0], s.ball.x, s.ball.y, s.ball.z); tgt.off.set(bl.x, clamp(bl.y + .05, .82, 1.2), bl.z); } rate = 12; }
    else if (m && mt > .25 && (moodPose = this.mood(m.k, mt - .25, tgt, hd))) { rate = 8; lift = moodPose.lift || 0; }
    else {
      setK(READY); { const g = this.guar || (this.guar = GUARDIA[ANDA[this.d.id]] || GUARDIA.alegre), y = Math.sin(this.t * g.r + 1) * (g.s * .22 + .010); tgt.h.x += g.x * hd; tgt.h.y += g.h + y; tgt.rd.set(g.rd[0] * hd, g.rd[1] + y * 1.4, g.rd[2]); tgt.cr += g.c; if (g.o) { tgt.two = 0; tgt.off.set(g.o[0] * hd, g.o[1] + O.dy - y, g.o[2]); } rate = 9; }
      if (s.prep > 0) { const Q0 = PREP(s.prepSide, this.d), q = { h: Q0.h, rd: Q0.rd, yaw: Q0.y, cr: Q0.c, off: Q0.o }, e = smooth(s.prep); const by = s.expY ? clamp((s.expY / S - 1) * .55, -.45, .45) : 0; tgt.h.lerp(v[1].set(q.h[0] * hd, q.h[1] + by + O.dy, q.h[2]), e); tgt.rd.lerp(v[1].set(q.rd[0] * hd, q.rd[1], q.rd[2]), e); tgt.yaw = lerp(0, q.yaw * hd, e); tgt.hy = lerp(0, Q0.p * hd, e); tgt.b = Q0.b * e; tgt.cr = lerp(.12, q.cr, e); if (q.off !== 2) { tgt.two = 1 - e; tgt.off.set(q.off[0] * hd, q.off[1] + O.dy, q.off[2]); } rate = 14; }
      else if (sp > 3) { const a = Math.sin(this.phase); tgt.h.set((.36 + O.w * .4) * hd, 1.02 + a * .1 + O.dy, -.1 + a * .34 * hd); tgt.rd.set(.35 * hd, .5, .55 - a * .4 * hd); tgt.two = 0; tgt.off.set(-(.3 + O.w * .4) * hd, 1.1 - a * .14 + O.dy, -.16 - a * .4 * hd); }
      else if (s.relaxed) { tgt.h.set((.22 + O.w) * hd, .92 + O.dy, -.12); tgt.rd.set(.3 * hd, -.5, -.8); tgt.two = 0; tgt.off.set(-(.17 + O.w) * hd, .9 + O.dy, -.06); tgt.cr = .03; }
    }
    { const o = this.lu || 0, q = 9 * dt; lun = this.lu = o + clamp(lun - o, -q, q); if (Math.abs(lun) < .002) lun = this.lu = 0; } // la estirada entra y sale sin saltos
    // Transferencia de peso: cargar sobre la pierna de atrás, soltar hacia delante y acabar de puntillas
    let wLoad = 0, wGo = 0; if (0) { const t = s.now - s.swing.tc; wLoad = Math.exp(-(((t + .2) / .11) ** 2)); wGo = smooth(clamp((t + .13) / .17, 0, 1)) * (1 - smooth(clamp((t - .28) / .28, 0, 1))); }
    const kf = 1 - Math.exp(-rate * dt); this.sigueB(c, tgt, rate, dt, s); this.wf = kf0 ? damp(this.wf || 0, 1 - clamp((sp - 2.6) / 2.4, 0, .85), 34, dt) : damp(this.wf || 0, 0, 7.5, dt); const wf = this.wf, KP = this.K; c.two = lerp(c.two, tgt.two, 1 - Math.exp(-Math.min(rate, 40) * dt));
    // ---- Piernas: ciclo ligado a la distancia recorrida
    const run = clamp(sp / 5.5, 0, 1), stride = lerp(.52, 1.05, run); this.phase += sp * dt / stride * Math.PI; if (sp < .3) this.phase = damp(this.phase, Math.round(this.phase / Math.PI) * Math.PI, 8, dt);
    const dl = sp > .05 ? v[4].set((s.vx * ch - s.vz * sh) / sp, 0, (s.vx * sh + s.vz * ch) / sp) : v[4].set(0, 0, 0);
    const slide = s.sliding || 0, amp = stride * .46 * clamp(sp / 1.2, 0, 1) * (1 - slide), split = s.split || 0;
    const bob = Math.abs(Math.cos(this.phase)) * .045 * run + Math.sin(this.t * 6.2) * .008 * (1 - run);
    const cr = c.cr + wLoad * .085 - wGo * .045 + Math.abs(lun) * .28 + run * .05 + slide * .16 + split * .05, pelY = O.pel - cr * .9 + bob + lift; const P = this.P, set = (i, x, y, z) => { P[i * 3] = x; P[i * 3 + 1] = y; P[i * 3 + 2] = z; };
    set(J.root, s.x, 0, s.z); // y del root se usa para la elevación global
    const lean = clamp(sp * .045, 0, .24), lnx = dl.x * lean * (1 - slide * 1.6), lnz = dl.z * lean * (1 - slide * 1.6) - .05 - cr * .35 - (moodPose && moodPose.bow ? moodPose.bow : 0); this.bk = damp(this.bk || 0, moodPose && moodPose.back ? moodPose.back : (tgt.b || 0) * 1.7, kf0 ? 40 : 8, dt); this.sk = damp(this.sk || 0, moodPose && moodPose.sway ? moodPose.sway * hd : 0, 8, dt);
    const hy = c.hy, ty = c.yaw; const hrx = Math.cos(hy), hrz = -Math.sin(hy), trx = Math.cos(ty), trz = -Math.sin(ty);
    const px = dl.x * lean * .15 + lun * .72 + this.sk + wf * (KP.L[0] + KP.R[0]) * .5 * hd, pz = .04 + cr * .12 + wf * (KP.L[1] + KP.R[1]) * .5;
    set(J.pel, px, pelY, pz); set(J.hR, hrx, 0, hrz); set(J.tR, trx, 0, trz);
    const cx = px + lnx * .42 + lun * .34 - this.sk * .9, cz = pz + lnz * .5 + this.bk * .5, cy = pelY + O.ch * Math.sqrt(Math.max(.5, 1 - (lnx * lnx + lnz * lnz)));
    set(J.che, cx, cy, cz);
    // Cabeza: mira a la bola
    const ulen = Math.hypot(cx - px, cy - pelY, cz - pz) || 1, ux = (cx - px) / ulen, uy = (cy - pelY) / ulen, uz = (cz - pz) / ulen; const hx = cx + ux * O.head + this.sk * .12, hyy = cy + uy * O.head, hz = cz + uz * O.head - .03; set(J.head, hx, hyy, hz);
    let lk = v[5]; if (s.look) toLocal(lk, s.look.x, s.look.y, s.look.z).sub(v[6].set(hx, hyy, hz)); else lk.set(0, -.05, -1); if (moodPose && moodPose.hd) lk.set(...moodPose.hd);
    lk.normalize(); { let ya = Math.atan2(-lk.x, -lk.z); ya = clamp(ya, -1.3, 1.3); const pi = clamp(Math.asin(clamp(lk.y, -1, 1)), -.7, .9); lk.set(-Math.sin(ya) * Math.cos(pi), Math.sin(pi), -Math.cos(ya) * Math.cos(pi)); } this.look.lerp(lk, 1 - Math.exp(-14 * dt)).normalize(); set(J.hdir, this.look.x, this.look.y, this.look.z);
    // Hombros y brazos
    const w = O.w, shy = cy + uy * O.up, sx0 = cx + ux * O.up, sz0 = cz + uz * O.up; const sR = v[6].set(sx0 + trx * w, shy - ux * w * .7, sz0 + trz * w), sL = v[7].set(sx0 - trx * w, shy + ux * w * .7, sz0 - trz * w);
    const hM = v[8].copy(c.h); hM.y += (kf0 ? 0 : lift * .4) + (s.swing ? 0 : bob * .5 - (cr - .1) * .4);
    const n = v[12].set(c.yaw * -.2, .05, -1); n.addScaledVector(c.rd, -n.dot(c.rd)); if (n.lengthSq() < .05) n.set(1, 0, 0).addScaledVector(c.rd, -c.rd.x); n.normalize();
    const R = hd > 0, main = R ? sR : sL, oth = R ? sL : sR, ms = R ? 'R' : 'L', os = R ? 'L' : 'R', X = this._x;
    main.y += clamp((hM.y - main.y) * .22, -.02, .075); oth.y += clamp((c.off.y - oth.y) * .22, -.02, .075);
    { // Codos vivos: fuera del contacto ningún brazo va estirado del todo
      const t = s.swing ? Math.abs(s.now - s.swing.tc) : 9, L = O.ua + O.fa, k = s.pose === 'toss' || (s.swing && s.swing.kind === 'serve') ? 0 : smooth(clamp((t - .03) / .09, 0, 1)), cor = (a, h, q, w) => { if (w < .01) return; X[1].subVectors(h, a); const d = X[1].length(), m = L * q; if (d > m * .8) { const e = m * .8 + m * .2 * (1 - Math.exp(-(d - m * .8) / (m * .2))); h.addScaledVector(X[1], (e / d - 1) * w); } }; cor(main, hM, .90, k); cor(oth, c.off, .86, s.pose === 'toss' ? 0 : 1); }
    const pm = this.palm(X[0], ms, c.rd, n, X[1].subVectors(hM, main)), wM = this.wristFrom(X[2], ms, hM, c.rd, pm);
    const eM = v[10], eO = v[11]; ik(main, wM, O.ua, O.fa, X[3].set(hd * .55, -.75, .45), eM);
    const hO = v[9].copy(c.off); if (c.two > .01) { X[4].copy(hM).addScaledVector(c.rd, .125); X[5].subVectors(X[4], oth); const po = this.palm(X[6], os, c.rd, n, X[5]); this.wristFrom(X[7], os, X[4], c.rd, po); hO.lerp(X[7], c.two); }
    ik(oth, hO, O.ua, O.fa, X[3].set(-hd * .6, -.75, .3), eO);
    const put = (i, q) => set(i, q.x, q.y, q.z); put(J.sR, sR); put(J.sL, sL); put(R ? J.eR : J.eL, eM); put(R ? J.eL : J.eR, eO); put(R ? J.wR : J.wL, wM); put(R ? J.wL : J.wR, hO);
    set(J.rd, c.rd.x, c.rd.y, c.rd.z); set(J.rn, n.x, n.y, n.z); P[2] = c.two;
    // Pies
    const wide = lerp(.235, .13, run) + O.hip - .1 + (s.swing && s.swing.kind !== 'serve' ? .1 : 0) + slide * .16 + split * .08;
    for (const q of [1, -1]) {
      const ph = this.phase + (q > 0 ? 0 : Math.PI), ju = q > 0 ? J.jR : J.jL; const jx = px + hrx * O.hip * q, jz = pz + hrz * O.hip * q, jy = pelY - .06; set(ju, jx, jy, jz);
      let fx = hrx * wide * q + dl.x * Math.sin(ph) * amp, fz = hrz * wide * q * .8 + dl.z * Math.sin(ph) * amp + .02, fy = O.an + Math.max(0, Math.cos(ph)) * (.06 + .3 * run * run) * clamp(sp / 1, 0, 1) * (1 - slide);
      if (lun) { if (q * lun > 0) fx += lun * 1.25; else fx -= lun * .1; }
      let heel = 0; if (wGo > .01 && !lun && sp < 3.4 && s.swing) { const front = q === -(s.swing.h || 1) * 1; if (front) { fz -= .19 * wGo; fx -= .03 * q * wGo; } else { fz += .17 * wGo; fy += .075 * wGo; heel = .75 * wGo; } }
      if (slide > .05) { const lead = q * (dl.x || 1) > 0 ? 1 : -.4; fx += dl.x * .3 * lead * slide; fz += dl.z * .25 * lead * slide; }
      if (wf > .01 && !(moodPose)) { const F = q === hd ? KP.R : KP.L; fx = lerp(fx, F[0] * hd + (lun ? (q * lun > 0 ? lun * 1.25 : -lun * .1) : 0), wf); fz = lerp(fz, F[1], wf); fy = lerp(fy, O.an + F[2], wf); heel = Math.max(heel, F[3] * wf); } else if (lift > 0) fy += lift * (q === hd ? 1.35 : .8), fz += q === hd ? lift * 1.6 : 0;
      if (moodPose && moodPose.knee) { fy = .12; fz = .42; } if (moodPose && moodPose.feet && sp < .4) { const F = moodPose.feet[q === hd ? 0 : 1]; fx = F[0] * hd; fz = F[1]; fy = O.an + (F[2] || 0) + (lift || 0); }
      const an = v[12].set(fx, fy, fz), hp = v[13].set(jx, jy, jz); const kn = v[3]; ik(hp, an, O.th, O.sh, v[2].set(hrx * (.34 - run * .2) * q - dl.x * .02, 0, -1), kn); set(q > 0 ? J.kR : J.kL, kn.x, kn.y, kn.z); set(q > 0 ? J.aR : J.aL, an.x, an.y, an.z);
      const pitch = Math.max(0, -Math.sin(ph)) * run * .8 * (fy > .09 ? 1 : 0); set(q > 0 ? J.fR : J.fL, hy * .9 + q * .12 * -1, moodPose && moodPose.knee ? 1.3 : pitch * (1 - wf) + heel + (lift > .2 && wf < .01 ? .9 : 0), 0);
    }
    P[1] = face; P[J.fR * 3 + 2] = s.z;
    { const k = s.mood ? s.mood.k : '', e = this.c.expr, hit = s.swing && Math.abs(s.now - s.swing.tc) < .16; this.bl = (this.bl ?? 2) - dt; if (this.bl < -.13) this.bl = 1.6 + Math.random() * 3.4; e.value = k === 'happy' || k === 'win' || k === 'trophy' ? (k === 'win' ? 3 : 2) : hit ? 3 : this.bl < 0 || (k === 'sad' && this.t % 3 < 1.6) ? 1 : k === 'sad' || (sp > 5.5 && s.pose === 'ready') ? 4 : 0; }
    this.animate(dt, s, sp, dl, lun, lift, slide); this.inercia(dt, s, sp, lx, lz, lift); this.gesto(dt, s, sp); this.planta(dt, s, sp); this.acel(dt, s); this.funde(dt, s); this.apply(P);
  }
  /** Enlace entre animaciones: si una parte del cuerpo da un salto que nadie podría dar, lo que falta se guarda y se reparte en unas décimas. Los brazos en pleno golpe ya llevan su propio muelle */
  funde(dt, s) {
    const P = this.P, R0 = this.fp0, O = this.fo || (this.fo = new Float32Array(POSE_N)); if (!R0 || this.fuera || Math.hypot(P[0] - R0[0], P[53] - R0[53]) > 1.4) { this.fp0 = Float32Array.from(P); O.fill(0); this.fuera = false; return; }
    const w = s.swing && Math.abs(s.now - s.swing.tc) < .34, k = Math.exp(-(w ? 24 : 13) * dt);
    for (let i = 1; i < POSE_N; i++) {
      if (i === 2 || i === 53) continue; const j = (i / 3) | 0, brazo = j >= 9 && j <= 14 || j === 21 || j === 22; let d = P[i] - R0[i]; if (i === 1) { d = Math.atan2(Math.sin(d), Math.cos(d)); } const L = (i === 1 ? 16 : brazo ? 15 : j === 6 || j === 3 || j === 4 ? 10 : j >= 15 && j <= 20 ? 7.5 : j === 5 || j === 7 || j === 8 ? 4.6 : 3.2) * dt + .002;
      R0[i] = P[i]; if (Math.abs(d) > L && !(brazo && w)) O[i] -= d - Math.sign(d) * L; O[i] *= k; if (brazo && w) O[i] *= k; if (O[i] < 1e-4 && O[i] > -1e-4) O[i] = 0; else P[i] += O[i];
    }
    R0[0] = P[0]; R0[53] = P[53];
  }
  /** Los brazos van con muelle: arrancan, se pasan un poco y asientan. Al empezar un golpe, lo que faltaba se reparte hasta el contacto en vez de saltar */
  sigueB(c, t, rate, dt, s) {
    const Q = this.mu || (this.mu = { x: new Float32Array(12), v: new Float32Array(12), o: new Float32Array(12), t: 9 }), X = Q.x, V0 = Q.v, O = Q.o, T = _tg; const rd = c.rd; void rd; T[0] = t.h.x; T[1] = t.h.y; T[2] = t.h.z; const l = t.rd.length() || 1; T[3] = t.rd.x / l; T[4] = t.rd.y / l; T[5] = t.rd.z / l; T[6] = t.off.x; T[7] = t.off.y; T[8] = t.off.z; T[9] = t.yaw; T[10] = t.hy || 0; T[11] = t.cr;
    if (!Q.on) { Q.on = 1; X.set(T); } const h = Math.max(dt, 1e-4); Q.t += dt;
    if (rate > 100) { if (Q.sw !== s.swing) { Q.sw = s.swing; Q.t = 0; for (let i = 0; i < 12; i++) O[i] = X[i] - T[i]; } const u = clamp(Q.t / .115, 0, 1), k = 1 - u * u * u * (u * (6 * u - 15) + 10); for (let i = 0; i < 12; i++) { const n = T[i] + O[i] * k; V0[i] = clamp((n - X[i]) / h, -14, 14); X[i] = n; } }
    else { const w = rate * 1.55; for (let i = 0; i < 12; i++) { const z = i < 3 || (i > 5 && i < 9) ? .82 : .95, k = w * w * h; V0[i] = (V0[i] + (T[i] - X[i]) * k) / (1 + 2 * z * w * h + k * h); X[i] += V0[i] * h; } }
    c.h.set(X[0], X[1], X[2]); c.rd.set(X[3], X[4], X[5]); if (c.rd.lengthSq() < .01) c.rd.set(0, 1, 0); c.rd.normalize(); c.off.set(X[6], X[7], X[8]); c.yaw = X[9]; c.hy = X[10]; c.cr = X[11];
  }
  /** Mezcla la animación capturada: piernas al moverse, cuerpo entero al correr libre, descansar o celebrar */
  animate(dt, s, sp, dl, lun, lift, slide) {
    if (!move('jog')) return; const Y = this.sty, m = s.mood, mt = m ? s.now - m.t - .2 : -1, F = this.fs, busy = !!s.swing || s.pose === 'toss' || s.pose === 'serve'; let key = '', wl = 0, wu = 0, hold = 0; F.fill(0);
    if (m && this.mk !== m.t) { this.mk = m.t; const own = { happy: Y[2], win: Y[3], sad: Y[4], nod: 'head-nod' }[m.k], L = POOL[m.k]; this.emo = L && Math.random() > (m.k === 'win' ? 2 : .45) ? L[Math.floor(Math.random() * L.length)] : own; this.emo2 = POOL.win[Math.floor(Math.random() * POOL.win.length)]; } const emo = m && mt > 0 && !busy && sp < 1.2 ? this.emo : null, C = emo && move(emo);
    if (s.hurt >= 0 && s.hurt < .7 && !s.swing) { key = 'hit-knockback'; sample(move(key), s.hurt, 1, F); wl = wu = 1; hold = 1; }
    else if (s.stun && !busy && sp < 1.4) { key = 'dizzy'; sample(move(key), this.t * 1.3, 1, F); wl = wu = 1; hold = 1; }
    else if (C && (C.loop || mt < C.d + (m.k === 'win' ? 99 : .1))) { key = emo; if (!C.loop && mt > C.d) { key = m.k === 'win' ? this.emo2 : Y[1]; sample(move(key), s.now, 1, F); } else sample(C, mt, 1, F); wl = wu = 1; hold = 1; }
    else if (s.clip && sp < .35 && !(m && mt < 1.6 && emo) && move(s.clip)) { key = s.clip; sample(move(key), this.t * (s.clipV || 1), 1, F); wl = wu = 1; hold = 1; }
    else if (sp > .35) {
      const run = move(Y[0]), wk = move('walk'), bk = move('walk-backwards'), sl = move('strafe-left'), sr = move('strafe-right'), fw = clamp(-dl.z, 0, 1) ** 2, bw = clamp(dl.z, 0, 1) ** 2, sd = 1 - fw - bw, r = clamp((sp - 1.6) / 1.8, 0, 1), cs = (c, k) => Math.max((c.s || 3.8) * .84 * this.S, sp * k);
      const len = fw * lerp(cs(wk, .5), cs(run, .46), r) + bw * cs(bk, .5) + sd * cs(sl, .46); this.cy = (this.cy + sp * dt / Math.max(.4, len)) % 1; const q = this.cy; if (fw > .01) { if (r < 1) sample(wk, q, fw * (1 - r), F, true); if (r > 0) sample(run, q, fw * r, F, true); } if (bw > .01) sample(bk, q, bw, F, true); if (sd > .01) sample(dl.x > 0 ? sr : sl, q, sd, F, true);
      key = 'loc'; wl = clamp((sp - .35) / .8, 0, 1) * (1 - slide); if (lun || lift > .02) wl = 0; wu = busy || s.prep > .05 ? 0 : wl * (fw * .95 + .25 * (1 - fw)) * clamp((sp - 1.4) / 1.6, 0, 1); if (s.freeFace !== undefined) wu = wl;
    } else if (s.relaxed && !m) { this.fi = (this.fi ?? 3 + Math.random() * 6) - dt; if (this.fi < 0) { this.fk = this.fk ? null : POOL.idle[Math.floor(Math.random() * 4)]; this.fi = this.fk ? 2.6 : 4 + Math.random() * 7; } key = this.fk || Y[1]; sample(move(key), this.t, 1, F); wl = wu = 1; }
    else if (!busy && !(m && m.k === 'pose') && !(m && m.k === 'trophy')) { key = 'fighting-idle'; sample(move(key), this.t * (1.1 + (s.split || 0)), 1, F); wl = .85; }
    const k = 1 - Math.exp(-dt * (busy ? 26 : 12)); this.wL += (wl - this.wL) * k; this.wU += (wu - this.wU) * (1 - Math.exp(-dt * (busy ? 40 : 11))); if (this.wL < .004) return;
    if (key) { if (key !== this.ck) { this.ck = key; this.cb = 0; this.f0.set(this.fr); } this.cb = Math.min(1, this.cb + dt / .22); const e = smooth(this.cb); for (let i = 0; i < FR; i++) this.fr[i] = this.f0[i] + (F[i] - this.f0[i]) * e; }
    const f = this.fr, O = this.O, P = this.P, T = this.tp, X = this._x, leg = O.th + O.sh, u = (o, i) => o.set(f[i], f[i + 1], f[i + 2]).normalize(), put = (i, q) => { T[i * 3] = q.x; T[i * 3 + 1] = q.y; T[i * 3 + 2] = q.z; }, a = this.wL, b = this.wU, hR = u(X[0], 3), sp1 = u(X[1], 6), tR = u(X[2], 9), sp2 = u(X[3], 12), pel = X[4].set(f[0] * leg, 0, f[2] * leg + .02); void hold;
    let lo = 1e9; for (const q of [1, -1]) { const h = X[5].copy(pel).addScaledVector(hR, O.hip * q); h.y -= .06; put(q > 0 ? J.jR : J.jL, h); h.addScaledVector(u(X[6], q > 0 ? 30 : 33), O.th); put(q > 0 ? J.kR : J.kL, h); h.addScaledVector(u(X[6], q > 0 ? 36 : 39), O.sh); put(q > 0 ? J.aR : J.aL, h); lo = Math.min(lo, h.y); }
    const up = O.an + f[1] * leg - lo; pel.y = up; for (const i of [J.jR, J.jL, J.kR, J.kL, J.aR, J.aL]) T[i * 3 + 1] += up; put(J.pel, pel);
    const che = X[5].copy(pel).addScaledVector(sp1, O.ch); put(J.che, che); put(J.head, X[6].copy(che).addScaledVector(sp2, O.head)); put(J.hR, hR); put(J.tR, tR); put(J.hdir, u(X[6], 15)); const w = O.w;
    const ST = this.c.stance || {}, se = this.se = damp(this.se || 0, key === Y[1] ? 1 : 0, 6, dt), le = (ST.lean || 0) * se;
    for (const q of [1, -1]) { const h = X[6].copy(che).addScaledVector(sp2, O.up).addScaledVector(tR, w * q); put(q > 0 ? J.sR : J.sL, h); h.addScaledVector(u(X[7], q > 0 ? 18 : 21), O.ua); put(q > 0 ? J.eR : J.eL, h); h.addScaledVector(u(X[7], q > 0 ? 24 : 27), O.fa); put(q > 0 ? J.wR : J.wL, h); } { // La raqueta no tapa la cara: se baja en reposo y va por delante al correr
      const K = key === 'loc' ? [.5, .1, -.85, .45] : key === Y[1] ? [.34, -.85, -.4, 0] : [.62, -.35, -.35, .55], R = u(X[6], 46), q = this.rq || (this.rq = V(.4, -.5, -.5)); R.multiplyScalar(K[3]); R.x += K[0]; R.y += K[1]; R.z += K[2]; q.lerp(R.normalize(), 1 - Math.exp(-dt * 9)).normalize(); put(J.rd, q); put(J.rn, u(X[6], 49)); }
    // Postura propia en reposo: apertura de pies, cadera, inclinación y cabeza
    this.roll = 0; if (se > .01) { const hp = (ST.hip || 0) * se, ws = 1 + ((ST.w || 1) - 1) * se, y0 = pel.y; for (const i of [J.aR, J.aL]) T[i * 3] = pel.x + (T[i * 3] - pel.x) * ws; for (const i of [J.kR, J.kL]) T[i * 3] = pel.x + (T[i * 3] - pel.x) * (1 + (ws - 1) * .5); for (const i of [J.che, J.head, J.sR, J.sL, J.eR, J.eL, J.wR, J.wL]) T[i * 3 + 2] -= le * (T[i * 3 + 1] - y0) * 1.6, T[i * 3] += hp * .3; T[J.pel * 3] += hp * 1.3; T[J.head * 3] -= (ST.head || 0) * .10 * se; T[J.hdir * 3] -= (ST.yaw || 0) * .35 * se; this.roll = (ST.head || 0) * se; }
    // Torso y brazos
    const mix = (i, e) => { for (let j = i * 3; j < i * 3 + 3; j++) P[j] += (T[j] - P[j]) * e; }, dir = (i, e) => { mix(i, e); const j = i * 3, l = Math.hypot(P[j], P[j + 1], P[j + 2]) || 1; P[j] /= l; P[j + 1] /= l; P[j + 2] /= l; }, pj = X[8].set(P[J.pel * 3], P[J.pel * 3 + 1], P[J.pel * 3 + 2]);
    if (b > .004) { for (const i of [J.pel, J.che, J.head, J.sR, J.sL, J.eR, J.eL, J.wR, J.wL]) mix(i, b); for (const i of [J.hR, J.tR, J.rd, J.rn]) dir(i, b); { const d = J.rd * 3, mn = -(Math.max(.02, P[J.wR * 3 + 1] - .12)) / .68; if (P[d + 1] < mn) { P[d + 1] = mn; const h = Math.hypot(P[d], P[d + 2]), z = Math.sqrt(Math.max(0, 1 - mn * mn)); if (h > .02) { P[d] *= z / h; P[d + 2] *= z / h; } else P[d] = z; } } { const d = J.rd * 3, n = J.rn * 3, k2 = P[d] * P[n] + P[d + 1] * P[n + 1] + P[d + 2] * P[n + 2]; for (let i = 0; i < 3; i++) P[n + i] -= P[d + i] * k2; let l = Math.hypot(P[n], P[n + 1], P[n + 2]); if (l < .05) { P[n] = -P[d + 2]; P[n + 1] = 0; P[n + 2] = P[d]; l = Math.hypot(P[n], P[n + 2]) || 1; } P[n] /= l; P[n + 1] /= l; P[n + 2] /= l; } dir(J.hdir, b * (m && mt > 0 ? .85 : .25)); P[2] *= 1 - b; }
    // Piernas: tobillos de la captura bajo la cadera actual y rodilla por cinemática
    const nx = P[J.pel * 3] - T[J.pel * 3], nz = P[J.pel * 3 + 2] - T[J.pel * 3 + 2]; void pj; for (const q of [1, -1]) { const j = q > 0 ? J.jR : J.jL, kn = q > 0 ? J.kR : J.kL, an = q > 0 ? J.aR : J.aL, ff = (q > 0 ? J.fR : J.fL) * 3, g = (A, i, o) => o.set(A[i * 3], A[i * 3 + 1], A[i * 3 + 2]); const H = X[0].set(P[J.pel * 3] + P[J.hR * 3] * O.hip * q, P[J.pel * 3 + 1] - .06, P[J.pel * 3 + 2] + P[J.hR * 3 + 2] * O.hip * q), A = g(P, an, X[1]), TA = g(T, an, X[2]); TA.x += nx; TA.z += nz; A.lerp(TA, a); const pole = g(T, kn, X[3]).sub(X[6].addVectors(g(T, j, X[6]), g(T, an, X[7])).multiplyScalar(.5)); if (pole.lengthSq() < 1e-4) pole.set(0, 0, -1); pole.normalize(); X[9].subVectors(g(P, kn, X[9]), X[7].addVectors(H, g(P, an, X[7])).multiplyScalar(.5)).normalize(); pole.lerp(X[9], 1 - a); ik(H, A, O.th, O.sh, pole, X[10]); const set = (i, v) => { P[i * 3] = v.x; P[i * 3 + 1] = v.y; P[i * 3 + 2] = v.z; }; set(j, H); set(kn, X[10]); set(an, A); const o = q > 0 ? 42 : 44; P[ff] += (f[o] * 2 - P[ff]) * a; P[ff + 1] += (f[o + 1] * 2 - P[ff + 1]) * a; }
  }
  mood(kind, t, T, hd) {
    const dy = this.O.dy, set = (h, rd, o, yaw = 0, cr = .03) => { T.h.set(h[0] * hd, h[1] + dy, h[2]); T.rd.set(rd[0] * hd, rd[1], rd[2]); T.off.set(o[0] * hd, o[1] + dy, o[2]); T.yaw = yaw * hd; T.cr = cr; T.two = 0; }, b = Math.sin(t * 7), pump = Math.abs(b);
    if (kind === 'nod') { if (t > 1.2) return null; set([.34, .95, -.12], [.3, -.4, -.8], [-.26, 1.2 + pump * .08, -.34]); return {}; }
    if (kind === 'meh') { set([.36, .85, -.05], [.2, -.6, -.7], [-.3, .84, .02]); return { hd: [.25, -.35, -1], bow: .06 }; }
    if (kind === 'sad') { const v = this.d.id.length % 3; if (v === 0) set([.3, .95, .02], [.4, -.75, .3], [-.12, 1.62, -.2]); else if (v === 1) set([.34, .8, -.12], [.2, -.75, -.5], [-.3, .8, -.05]); else set([.34, .8, -.2], [.1, -.85, -.35], [-.26, .8, -.12], 0, .16); return { hd: [0, -.7, -1], bow: .16 }; }
    if (kind === 'win' && t < 1.3) { set([.42, 2.0, -.05], [.2, .98, 0], [-.42, 2.0, -.05]); return { lift: Math.abs(Math.sin(t * 5.2)) * .34, hd: [0, .4, -1] }; }
    if (kind === 'trophy') { set([.17, 1.98 + b * .015, -.2], [.9, .25, .3], [-.17, 1.98 + b * .015, -.2]); return { hd: [0, .45, -1], back: .1, feet: [[.26, .02], [-.26, -.02]] }; }
    // Poses propias, exageradas y con mucha cadera
    switch (this.d.pose) {
      case 'apunta': set([.36, 1.5, .02], [-.35, .75, .55], [-.22, 1.42, -.62], .55, .08); return { hd: [.1, .02, -1], sway: .07, feet: [[.3, .12], [-.26, -.2]] };
      case 'cara': set([.52, .98, .1], [.75, -.35, .3], [-.02, 1.6, -.26], -.5, .06); return { hd: [.35, -.12, -1], sway: -.1, back: .12, feet: [[.12, -.12], [-.34, .12]] };
      case 'arco': set([.22, 1.86, .16], [-.55, .6, .5], [-.52, 1.1, -.18], -.75, .14); return { hd: [-.35, .12, -1], back: .3, sway: .1, feet: [[.34, .18], [-.2, -.28]] };
      case 'alto': set([.26, 2.02, -.05], [.12, 1, -.05], [-.24, 1.02, -.04], .25, .02); return { hd: [.15, .3, -1], sway: -.1, feet: [[.12, -.1], [-.3, .08]] };
      case 'bajo': set([.4, 1.42, .1], [-.9, .12, .1], [-.42, .95, -.3], .35, .3); return { hd: [0, .08, -1], feet: [[.46, .0], [-.46, -.05]] };
      case 'gira': set([.3, 1.45, -.02], [-.2, .8, .5], [-.34, 1.0, .1], 1.15, .06); return { hd: [.5, .05, -.9], sway: .1, back: .06, feet: [[.22, .15], [-.22, -.12]] };
      case 'baile': set([.4, 1.35 + b * .3, -.2], [.4, .8, -.3], [-.4, 1.35 - b * .3, -.2], b * .35, .08 + pump * .08); return { hd: [b * .3, .1, -1], sway: b * .11, feet: [[.3, 0, Math.max(0, b) * .1], [-.3, 0, Math.max(0, -b) * .1]] };
      case 'musculo': set([.46, 1.58, -.06], [-.25, .9, .2], [-.46, 1.58, -.1], .15, .12); return { hd: [-.2, .1, -1], back: .06, feet: [[.4, 0], [-.4, 0]] };
      case 'flota': set([.42, 1.15, -.3], [.3, .75, -.5], [-.42, 1.15, -.3], 0, .02); return { hd: [0, .1, -1], lift: .2 + Math.sin(t * 2) * .06, feet: [[.12, .1, .1], [-.1, .16, .2]] };
      default: set([.4, 1.12, -.3], [.3, .8, -.35], [-.3, 1.32 + pump * .16, -.36], .2, .1); return { hd: [0, .12, -1], sway: .06, feet: [[.32, .08], [-.28, -.12]] };
    }
  }
  palm(out, s, rd, n, fore) { _c.crossVectors(n, rd); return out.copy(n).multiplyScalar(_c.dot(fore) >= 0 ? 1 : -1); }
  wristFrom(out, s, grip, rd, palm) { _c.crossVectors(palm, rd); return out.copy(grip).addScaledVector(_c, -this.gripZ); }
  /** Lleva la pose almacenada a los huesos */
  /** De lejos lleva la malla ligera: con el personaje a pocos píxeles no se nota y pesa la mitad */
  malla() { const c = this.c, p = this.group.position, n = nitidez(p.x, 1, p.z), m = c.meshes[0], k = m.geometry === c.g ? 1 : 1.12, q = c.geo ? (n * k < 30 ? 3 : n * k < 74 ? 1 : 0) : n * k < 26 ? 2 : n * k < 52 ? 1 : 0; if (c.geo) { const g = q === 3 ? ligera(c.g, .022) : c.geo(q); if (g !== m.geometry) m.geometry = g; this.nm = q; } else if (q !== this.nm) { this.nm = q; m.geometry = q ? ligera(c.g, q > 1 ? .036 : .018) : c.g; } }
  /** El cuello manda: la cabeza nunca se sale de donde llega un cuello de verdad, venga la pose de donde venga. Mide cabeza contra pecho y suaviza lo que se pasa */
  cuello(B) {
    const O = this.O, C = B.chest.matrix.elements, H = B.head.matrix.elements, y0 = O.up, z0 = .008, dx = H[12] - C[12], dy = H[13] - C[13], dz = H[14] - C[14], vx = C[0] * dx + C[1] * dy + C[2] * dz, vy = C[4] * dx + C[5] * dy + C[6] * dz - y0, vz = C[8] * dx + C[9] * dy + C[10] * dz - z0, l0 = Math.hypot(O.head - y0, O.hz - z0);
    const a = tope(Math.atan2(vx, Math.max(.01, vy)), .17), b0 = Math.atan2(z0 - O.hz, O.head - y0), b = b0 + tope(Math.atan2(-vz, Math.max(.01, vy)) - b0, .30), l = clamp(Math.hypot(vx, vy, vz), l0 * .95, l0 * 1.07), cb = Math.cos(b), x = Math.sin(a) * cb * l, y = y0 + Math.cos(a) * cb * l, z = z0 - Math.sin(b) * l;
    const hx = C[12] + C[0] * x + C[4] * y + C[8] * z, hy = C[13] + C[1] * x + C[5] * y + C[9] * z, hz = C[14] + C[2] * x + C[6] * y + C[10] * z;
    _cu.extractRotation(B.chest.matrix); _cv.copy(_cu).transpose().multiply(_cw.extractRotation(B.head.matrix)); _e.setFromRotationMatrix(_cv, 'YXZ'); const q = this.cue || (this.cue = { y: _e.y, p: _e.x, r: _e.z, g: _e.y }), v = Math.max(this.sdt || 0, .001); let g = _e.y + Math.round((q.g - _e.y) / 6.28319) * 6.28319; if (Math.abs(g) > 4) g = _e.y; q.g = g;
    const paso = (o, w, k) => o + clamp(w - o, -k * v, k * v); q.y = paso(q.y, tope(g, 1.08), 12); q.p = paso(q.p, tope(_e.x, _e.x > 0 ? .48 : .60), 10); q.r = paso(q.r, tope(_e.z, .24), 7);
    B.head.matrix.makeRotationFromEuler(_e.set(q.p, q.y, q.r, 'YXZ')).premultiply(_cu).setPosition(hx, hy, hz);
    if (this.c.cu && B.cue) { // Modelos nuevos: el cuello nace del pecho, se dobla la mitad que la cabeza y la cabeza se apoya en él; nunca al revés
      const [n0, n1] = this.c.cu, hr = this.c.rest.head.elements, X = this._cx || (this._cx = [V(), V(), V(), new THREE.Quaternion(), new THREE.Quaternion(), new THREE.Euler()]);
      X[5].set(q.p * .45 - (b - b0) * .5, q.y * .42, q.r * .5 - a * .6, 'YXZ'); X[3].setFromEuler(X[5]); X[4].setFromRotationMatrix(_cu).multiply(X[3]); X[0].set(n0.x, n0.y - O.ch, n0.z).applyMatrix4(B.chest.matrix); B.cue.matrix.makeRotationFromQuaternion(X[4]).setPosition(X[0]);
      X[1].subVectors(n1, n0).applyQuaternion(X[4]).add(X[0]); X[2].set(hr[12] - n1.x, hr[13] - n1.y, hr[14] - n1.z).applyMatrix4(_cw.extractRotation(B.head.matrix)); B.head.matrix.setPosition(X[1].add(X[2])); B.cue.matrixWorldNeedsUpdate = true;
    }
    if (this.c.gestos) { // Criaturas: mandíbula y párpados de verdad
      const e = Math.round(this.c.expr.value), G = this.gst || (this.gst = { man: 0, par: 0, t: 0 }), k = 1 - Math.exp(-v * 22), T = (G.t += v), man = [.03, .03, .30, .95, .34, .16 + .34 * Math.abs(Math.sin(T * 11) * Math.sin(T * 4.3 + 1))][e] || 0, par = [.08, 1, .52, .0, .46, .08][e] || 0;
      G.man += (man - G.man) * k; G.par += (par - G.par) * Math.min(1, k * 1.6);
      for (const n in this.c.gestos) if (B[n]) { const p = this.c.gestos[n]; B[n].matrix.makeRotationX(n === 'man' ? -G.man * .62 : -G.par * 1.42).setPosition(p[0], p[1], p[2]).premultiply(B.head.matrix); B[n].matrixWorldNeedsUpdate = true; }
    }
  }
  apply(P) {
    this.malla();
    const B = this.c.bones, X = this._x, O = this.O, g = (i, o) => o.set(P[i * 3], P[i * 3 + 1], P[i * 3 + 2]), F = this._f; this.group.position.set(P[0], P[XT + 3], P[J.fR * 3 + 2]); this.group.rotation.set(P[XT], P[1], P[XT + 1], 'YXZ'); { const q = P[XT + 2] || 1, w = 1 / Math.sqrt(q); this.group.scale.set(this.S * w, this.S * q, this.S * w); } this.forma(P);
    const pel = g(J.pel, X[0]), che = g(J.che, X[1]), up = X[2].subVectors(che, pel).normalize(), tR = g(J.tR, X[3]), hR = g(J.hR, X[4]);
    frame(pel, X[5].set(0, 1, 0).addScaledVector(up, .6), hR, B.pelvis.matrix); frame(che, up, tR, B.chest.matrix); const hd = g(J.head, X[5]);
    const d = g(J.hdir, X[7]); _e.set(Math.asin(clamp(d.y, -1, 1)), Math.atan2(-d.x, -d.z), up.x * -.35 + (this.roll || 0), 'YXZ'); B.head.matrix.makeRotationFromEuler(_e).setPosition(hd); this.cuello(B);
    const rd = g(J.rd, X[9]), rn = g(J.rn, X[10]), two = P[2]; const ms = this.hand > 0 ? 'R' : 'L';
    for (const s of ['R', 'L']) {
      const q = s === 'R' ? 1 : -1, S = g(J['s' + s], _1), E = g(J['e' + s], _2), W = g(J['w' + s], _3), real = this.c.real; if (real) this.aparta(B, S, E, W, s, s === ms, s === ms ? 1 : two, rd, rn); const u = _4.subVectors(E, S), f = _5.subVectors(W, E), lu = u.length() || .1, lf = f.length() || .1;
      
      const Rr = this.c.rest, ur = _r1.setFromMatrixColumn(Rr['ua' + s], 1), cR = F[4].extractRotation(B.chest.matrix), um = B['ua' + s].matrix, fm = B['fa' + s].matrix; // giro más corto desde el reposo: el hombro no se retuerce
      _r2.copy(ur).applyMatrix4(cR); _q1.setFromUnitVectors(_r2, _r3.copy(u).multiplyScalar(1 / lu)); F[5].makeRotationFromQuaternion(_q1).multiply(cR); um.copy(F[6].extractRotation(Rr['ua' + s])).premultiply(F[5]).setPosition(S); _r2.setFromMatrixColumn(um, 1); _q2.setFromUnitVectors(_r2, _r3.copy(f).multiplyScalar(1 / lf)); fm.makeRotationFromQuaternion(_q2).multiply(F[7].extractRotation(um)).setPosition(E); um.scale(_8.set(1, lu / O.ua, 1)); const nat = F[0].multiplyMatrices(F[1].extractRotation(fm), real && s === 'R' ? REL2 : REL);
      let hm = nat; const k = s === ms ? 1 : two; if (k > .02) { const pm = this.palm(_7, s, rd, rn, f); F[2].makeBasis(pm, rd, _8.crossVectors(pm, rd)); if (real && s === 'L') F[2].multiply(RZ); if (k > .98) hm = F[2]; else { _q1.setFromRotationMatrix(nat); _q2.setFromRotationMatrix(F[2]); hm = F[2].makeRotationFromQuaternion(_q1.slerp(_q2, k)); } }
      { const fd = _8.copy(f).multiplyScalar(1 / lf), a = _6.setFromMatrixColumn(nat, 0), b = _7.setFromMatrixColumn(hm, 0); a.addScaledVector(fd, -a.dot(fd)); b.addScaledVector(fd, -b.dot(fd)); if (a.lengthSq() > .01 && b.lengthSq() > .01) { const an = Math.atan2(_9.crossVectors(a, b).dot(fd), a.dot(b)); F[3].makeRotationAxis(fd, clamp(an, -2.2, 2.2) * .5); fm.premultiply(F[3]).setPosition(E); } } fm.scale(_9.set(1, lf / O.fa, 1)); B['ha' + s].matrix.copy(hm).setPosition(W);
      const H = g(J['j' + s], _1), K = g(J['k' + s], _2), A = g(J['a' + s], _3), Fy = P[J['f' + s] * 3], pt = P[J['f' + s] * 3 + 1]; const sx = _9.set(-Math.cos(Fy), 0, Math.sin(Fy)); _4.subVectors(K, H); _5.subVectors(A, K); const lt = _4.length(), ls = _5.length(); frame(H, _4, sx, B['th' + s].matrix); B['th' + s].matrix.scale(_6.set(1, lt / O.th, 1)); frame(K, _5, sx, B['sh' + s].matrix); B['sh' + s].matrix.scale(_6.set(1, ls / O.sh, 1));
      _e.set(-pt, Fy - q * .16, 0, 'YXZ'); B['ft' + s].matrix.makeRotationFromEuler(_e).setPosition(A);
    }
    if (this.dm > .02) this.desmonta(B, P);
    // Dedos: empuñan la raqueta o hablan con la mano abierta
    { const D = this.ded || (this.ded = { R: [.4, .4, .3], L: [.4, .4, .3] }), h = this.handK || (this.handK = this.c.handK || 1), t = this.t; for (const s of ['R', 'L']) { if (!B['de' + s]) break; const gr = (s === ms && this.racket.visible) || (s !== ms && two > .5), A = this.manoA, w = A && !gr ? (s === ms ? A[0] : A[1]) : null, T = gr ? [1.22, 1.22, .95] : MANO[w] || MANO.r, q = D[s], lf = gr ? 0 : Math.sin(t * 1.7 + (s === 'R' ? 0 : 2)) * .05; for (let i = 0; i < 3; i++) q[i] += (T[i] + (i < 2 ? lf : 0) - q[i]) * .16; const H = B['ha' + s].matrix, R0 = this.c.rest, rel = (n, m, a, y = 0) => { const L = this.dR || (this.dR = {}), key = n + s, o = L[key] || (L[key] = new THREE.Matrix4().copy(R0[m + s]).invert().multiply(R0[n + s])); _m9.makeRotationY(a); if (y) _m9.multiply(_m8.makeRotationX(y)); B[n + s].matrix.copy(B[m + s].matrix).multiply(o).multiply(_m9); }; void H; rel('de', 'ha', q[0]); rel('dd', 'de', q[0] * 1.15); rel('in', 'ha', q[1]); rel('id', 'in', q[1] * 1.15); rel('pu', 'ha', q[2] * .5, (q[2] - .25) * (this.c.real && s === 'R' ? .9 : -.9)); } void h; }
    const hm = B['ha' + ms].matrix, zl = this.c.real && ms === 'L' ? -1 : 1, gp = _1.set(this.c.real ? .024 : 0, 0, this.gripZ).applyMatrix4(hm), pn = _2.setFromMatrixColumn(hm, 0).multiplyScalar(zl), ax = _3.setFromMatrixColumn(hm, 1).multiplyScalar(zl); this._m.makeBasis(_4.crossVectors(ax, pn), ax, pn); this.racket.quaternion.setFromRotationMatrix(this._m); this.racket.position.copy(gp);
    for (const n in B) B[n].matrixWorldNeedsUpdate = true;
    { this.group.updateMatrix(); const G = this.group.matrix; this._gi.copy(G).invert(); this.racket.updateMatrix(); const q = this.cord, on = this.racket.visible; q.m.visible = q.k.visible = this.charm.visible = on; if (on) { q.update(this.racket.matrix, G, this._gi, this.sdt); const a = _1.copy(q.pts[2]).applyMatrix4(this._gi), b = _2.copy(q.pts[3]).applyMatrix4(this._gi), up = _3.subVectors(a, b).normalize(), z = _4.setFromMatrixColumn(this.racket.matrix, 2); z.addScaledVector(up, -z.dot(up)); if (z.lengthSq() < .01) z.set(0, 0, 1); z.normalize(); this.charm.matrix.makeBasis(_5.crossVectors(up, z), up, z).scale(_6.setScalar(1.35)).setPosition(b); this.charm.matrixWorldNeedsUpdate = true; } if (this.c.telas) this.c.telas.update(B, G, this._gi, this.sdt); for (const q of this.c.strands) q.s.update(B[q.bone].matrix, G, this._gi, this.sdt); }
  }
  /** Modelos nuevos: codos y mano libre no entran en el cuerpo, y la mano se separa lo que ocupa el mango */
  aparta(B, S, E, W, s, main, agarra, rd, rn) {
    const O = this.O, q = s === 'R' ? 1 : -1, C = _apC.copy(B.chest.matrix), I = _apI.copy(C).invert(), sal = (p, rx, rz, y0, y1) => { _ap.copy(p).applyMatrix4(I); if (_ap.y < y0 || _ap.y > y1) return; const x = _ap.x / rx, z = (_ap.z - .005) / rz, d = Math.hypot(x, z); if (d >= 1) return; const k = 1 / Math.max(d, .25); if (d < .25) _ap.x = q * rx; else { _ap.x *= k; _ap.z = .005 + (_ap.z - .005) * k; } p.copy(_ap.applyMatrix4(C)); };
    sal(E, Math.max(O.w + .045, (O.tx || 0) + .03), Math.max(.185, (O.tz || 0) + .02), -O.ch - .10, O.up); if (!main && !(agarra > .3)) sal(W, Math.max(.195, (O.tx || 0) + .02), Math.max(.175, (O.tz || 0) + .02), -O.ch - .14, O.up + .05);
    if (agarra > .5) { _ap.subVectors(W, E); const pm = this.palm(_apP, s, rd, rn, _ap); W.addScaledVector(pm, (s === 'L' ? 1 : -1) * .024); }
  }
  /** Cuello y punta de la raqueta en el mundo */
  edge(a, b) { if (this.par && this.tu) return this.par.edge(a, b); this.group.updateMatrixWorld(false); const m = this.racket.matrix; a.set(0, .33, 0).applyMatrix4(m).applyMatrix4(this.group.matrix); b.set(0, .655, 0).applyMatrix4(m).applyMatrix4(this.group.matrix); }
  /** En la repetición, el segundo gemelo copia al primero a su lado */
  sigue(P) { const B = this.par, Q = this._pq || (this._pq = new Float32Array(POSE_N)); Q.set(P); const dx = 1.2 * (this.ld || 1), n = (POSE_N - 9) / 3; for (let i = 0; i < 1; i++) Q[0] += dx; void n; Q[J.fR * 3 + 2] += .5; B.apply(Q); }
  dispose() { if (this.par) this.par.dispose(); this.cord.dispose(); this.c.strands.forEach((q) => q.s.dispose()); this.c.sk.dispose(); this.mats.forEach((m) => m.dispose()); this.group.removeFromParent(); }
}
const REL = new THREE.Matrix4().makeBasis(V(-1, 0, 0), V(0, 0, 1), V(0, 1, 0));
const RZ = new THREE.Matrix4().makeRotationZ(Math.PI), REL2 = REL.clone().multiply(RZ), _ap = V(), _apP = V(), _apC = new THREE.Matrix4(), _apI = new THREE.Matrix4();
const _r1 = V(), _r2 = V(), _r3 = V(), _1 = V(), _2 = V(), _3 = V(), _4 = V(), _5 = V(), _6 = V(), _7 = V(), _8 = V(), _9 = V(), _c = V(), _e = new THREE.Euler(), _q1 = new THREE.Quaternion(), _q2 = new THREE.Quaternion();
const _a = V(), _b = V();
/** IK de dos huesos: deja en out la articulación intermedia; acorta el alcance si hace falta moviendo t */
function ik(a, t, l1, l2, pole, out) {
  _a.subVectors(t, a); let d = _a.length(); const mx = (l1 + l2) * 1.04; if (d > mx) { t.copy(a).addScaledVector(_a, mx / d); d = mx; } if (d < .08) d = .08;
  _a.normalize(); const full = d >= l1 + l2 - .002, x = full ? d * l1 / (l1 + l2) : clamp((d * d + l1 * l1 - l2 * l2) / (2 * d), -l1, l1), h = full ? 0 : Math.sqrt(Math.max(0, l1 * l1 - x * x));
  _b.copy(pole).addScaledVector(_a, -pole.dot(_a)); if (_b.lengthSq() < 1e-5) _b.set(0, 0, -1); _b.normalize(); out.copy(a).addScaledVector(_a, x).addScaledVector(_b, h);
}
Object.assign(Avatar.prototype, anima);
