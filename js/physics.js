// Física de la pelota: gravedad, resistencia, Magnus, bote con fricción y rotación, red y vallas.
// Unidades SI. Red en z=0; la pista va de z=-11.885 a z=+11.885.
import { SURFACES } from './data/venues.js';

export const COURT = { L: 11.885, W: 4.115, SW: 4.115, DW: 5.485, S: 6.40, NC: .914, NP: 1.07, POST: 6.4, BACK: 25.4, SIDE: 15.4 };
export const R = .033;
export let G = 9.81;
export const setGravity = (k = 1) => { G = 9.81 * k; };
const K = .0357, CD = .53, ALPHA = .55;
export const SUB = 1 / 240;

export const netHeight = (x) => COURT.NC + (COURT.NP - COURT.NC) * Math.min(1, Math.abs(x) / 5.03);

export function makeBall() {
  return { x: 0, y: 1, z: 0, vx: 0, vy: 0, vz: 0, wx: 0, wy: 0, wz: 0, px: 0, py: 1, pz: 0, live: false, sup: null, tech: null, tt: 0, ts: 1 };
}
export const speedOf = (b) => Math.hypot(b.vx, b.vy, b.vz);

/** Técnicas elementales: alteran el vuelo de la bola hasta su primer bote */
export const TECH = { agua: { w: 7.4, a: 1.15 }, aire: { t: .42, up: .15, down: 2.15 }, cosmos: { a: .26, b: .62, k: .28 }, glam: { t: .34, a: .58, b: 1.42 }, loto: { t: .30, a: .70, b: 1.30 } };
/** Fuerzas de los jefes: viento lateral y pozo de gravedad */
export const AIRE = { x: 0, pozo: null };
/** Salto lateral de la bola: un portal la saca d metros a la derecha de su marcha */
const salta = (b, d) => { const h = Math.hypot(b.vx, b.vz) || 1; b.x += b.vz / h * d; b.z -= b.vx / h * d; };
export function integrate(b, dt) {
  let gk = 1, lat = 0;
  if (b.tech) {
    b.tt += dt; const t = b.tt; if (b.tm === 'doble') dt *= t < .16 ? 1.25 : t < .34 ? .55 : t < .5 ? 1.35 : t < .66 ? .7 : 1.25;
    if (b.tech === 'agua') lat = TECH.agua.w ** 2 * TECH.agua.a * Math.cos(TECH.agua.w * t) * b.ts;
    else if (b.tech === 'aire') gk = t < TECH.aire.t ? TECH.aire.up : TECH.aire.down;
    else if (b.tech === 'cosmos' && t > TECH.cosmos.a && t < TECH.cosmos.b) dt *= TECH.cosmos.k; else if (b.tech === 'loto') { dt *= t < TECH.loto.t ? TECH.loto.a : TECH.loto.b; if (t > TECH.loto.t && t < .55) gk = .3; } else if (b.tech === 'glam') dt *= t < TECH.glam.t ? TECH.glam.a : TECH.glam.b;
  }
  if (b.sup) {
    const t0 = b.tt; b.tt += dt; const t = b.tt, h = Math.hypot(b.vx, b.vz), ya = b.z * b.vz > 0, pasa = (q) => t0 < q && t >= q;
    if (b.sup === 'reloj') { if (t > .20) dt *= t < 1.05 ? .10 : 2.1; }
    else if (b.sup === 'zigzag') { if (h > 14 || t < .8) lat = 128 * (Math.cos(12.6 * t) > 0 ? 1 : -1) * b.ts; }
    else if (b.sup === 'canguro') gk = 1 + 3.6 * Math.cos(13.5 * t);
    else if (b.sup === 'eco') dt *= t < .28 ? .62 : t < .56 ? 1 : 1.75;
    else if (b.sup === 'doble') dt *= (t > .18 && t < .46) || (t > .62 && t < .92) ? .10 : 1.7;
    else if (b.sup === 'portal') { if (pasa(.40)) salta(b, 2.7 * b.ts); if (t > .40 && t < .50) dt *= .3; }
    else if (b.sup === 'espiral') { lat = 96 * Math.cos(14 * t) * b.ts; gk = 1 + 6.5 * Math.sin(14 * t); }
    else if (b.sup === 'guillotina') { if (ya && Math.abs(b.z) > 2.6) gk = 8; }
    else if (b.sup === 'quiebro') { if (ya) lat = 40 * b.ts; }
    else if (b.sup === 'columpio') lat = 52 * Math.cos(5.6 * t) * b.ts;
    else if (b.sup === 'dosmil') dt *= t < .20 ? 1 : t < .34 ? .16 : t < .60 ? 1.25 : 2.0;
    else if (b.sup === 'anillo') { if (pasa(.62)) salta(b, 2.4 * b.ts); dt *= t > .20 && t < .62 ? .06 : 1.55; }
    else if (b.sup === 'meteoro') { if (t > .34) gk = b.vy > 0 ? 2.4 : 6.5; }
  }
  const v = Math.hypot(b.vx, b.vy, b.vz), w = Math.hypot(b.wx, b.wy, b.wz);
  let ax = 0, ay = -G * gk, az = 0; if (lat) { const h = Math.hypot(b.vx, b.vz) || 1; ax += lat * b.vz / h; az -= lat * b.vx / h; }
  if (v > .1) {
    const d = K * CD * v;
    ax -= d * b.vx; ay -= d * b.vy; az -= d * b.vz;
    if (w > 1) {
      const cl = 1 / (2 + v / (R * w));
      const cx = b.wy * b.vz - b.wz * b.vy, cy = b.wz * b.vx - b.wx * b.vz, cz = b.wx * b.vy - b.wy * b.vx;
      const cm = Math.hypot(cx, cy, cz);
      if (cm > 1e-6) { const m = K * cl * v * v / cm; ax += m * cx; ay += m * cy; az += m * cz; }
    }
  }
  ax += AIRE.x; if (AIRE.pozo) { const q = AIRE.pozo, dx = q.x - b.x, dy = q.y - b.y, dz = q.z - b.z, k = q.k / Math.pow(dx * dx + dy * dy + dz * dz + 1.6, 1.5); ax += dx * k; ay += dy * k * .5; az += dz * k * .5; }
  b.px = b.x; b.py = b.y; b.pz = b.z;
  b.vx += ax * dt; b.vy += ay * dt; b.vz += az * dt;
  b.x += b.vx * dt; b.y += b.vy * dt; b.z += b.vz * dt;
}

// Topspin escalar relativo a la dirección de avance (positivo = liftado, negativo = cortado)
export function topOf(b) {
  const h = Math.hypot(b.vx, b.vz); if (h < .01) return 0;
  return (b.wx * b.vz - b.wz * b.vx) / h;
}

/** Zonas vivas de la arena: cambian el primer bote de la bola que cae dentro */
export const ZONES = { el: null, list: [] };
export const inZone = (x, z) => (ZONES.el ? ZONES.list.find((q) => (x - q.x) ** 2 + (z - q.z) ** 2 < q.r * q.r) : null);
function zone(b, q) {
  const h = (k, v) => { b.vx *= k; b.vz *= k; b.vy *= v; };
  switch (ZONES.el) { case 'agua': h(1.16, .56); break; case 'aire': h(.80, 1); b.vy = Math.max(b.vy * 1.25, 6.9); break; case 'fuego': h(1.30, 1.02); break; case 'tierra': h(.86, 1); b.vy = Math.max(b.vy, 4.6); b.vx += q.s * 3.4; break; case 'hielo': h(1.34, .52); break; case 'neon': h(1.04, 1.06); b.vx = -b.vx * 1.15 + q.s * 1.2; break; case 'piramides': h(.86, 1); b.vy = Math.max(b.vy * 1.3, 7.9); break; case 'coloso': h(.96, 1); b.vy = Math.max(b.vy, 4.4); b.vx += q.s * 4.2; break; case 'setas': h(.95, 1); b.vy = Math.max(b.vy * 1.35, 8.6); break; case 'templo': h(1.12, 1); b.vy = Math.max(b.vy * 1.18, 6.6); break; case 'arrecife': h(.62, 1); b.vy = Math.max(b.vy * 1.25, 6.2); break; case 'desierto': h(.52, 1); b.vy = Math.max(3.4, b.vy * .8); break; default: h(.66, 1); b.vy = Math.max(b.vy * 1.2, 5.6); }
}
export function bounce(b, surf) {
  const top = topOf(b), vyIn = -b.vy;
  // Con mucho topspin la bola "salta"; con slice se queda baja
  let e = surf.e * (1 - Math.max(0, vyIn - 6) * .012);
  e += top > 0 ? surf.kick * Math.min(1.4, top / 260) : Math.max(-.14, top / 1700);
  if (b.sup === 'tornado') e = Math.min(1.02, e + .2); else if (b.sup === 'seda') e *= .72; const su = b.sup;
  const sx = b.vx + b.wz * R, sz = b.vz - b.wx * R, s = Math.hypot(sx, sz);
  if (s > 1e-4) {
    const j = Math.min(surf.mu * (1 + e) * vyIn, s * ALPHA / (1 + ALPHA)) / s;
    const jx = -sx * j, jz = -sz * j;
    const h0 = Math.hypot(b.vx, b.vz);
    b.vx += jx; b.vz += jz;
    // Carácter de la superficie: conserva más o menos velocidad horizontal, sin superar nunca la de entrada
    const h1 = Math.hypot(b.vx, b.vz) || 1, k = Math.min(surf.keep, Math.max(1, h0 / h1));
    b.vx *= k; b.vz *= k;
    b.wx += -jz / (ALPHA * R); b.wz += jx / (ALPHA * R);
  }
  b.wy *= .6;
  b.vy = vyIn * e; if (b.sup === 'tornado') { b.vx *= 1.18; b.vz *= 1.18; } b.sup = null;
  switch (su) {
    case 'gigante': b.vx *= 1.24; b.vz *= 1.24; b.vy = Math.max(b.vy * 1.12, 5.4); break;
    case 'meteoro': { const h = Math.hypot(b.vx, b.vz) || 1, k = Math.max(1, 17 / h); b.vx *= k; b.vz *= k; b.vy = 3.1; break; }
    case 'canguro': b.vy = 9.2; b.vx *= .82; b.vz *= .82; break;
    case 'miel': b.vx *= .20; b.vz *= .20; b.vy = 2.3; b.wx = b.wy = b.wz = 0; break;
    case 'bumeran': b.vx *= -.25; b.vz *= -.34; b.vy = 5.2; b.wx = b.wz = 0; break;
    case 'petardo': b.vy = 5.8; b.vx = b.vx * .8 + b.ts * 7.4; b.vz *= .94; break;
    case 'patin': b.vy = 2.35; b.vx *= 1.12; b.vz *= 1.12; b.wx = b.wz = 0; break;
    case 'topo': { const h = Math.hypot(b.vx, b.vz) || 1; b.x += b.vx / h * 1.9 + b.vz / h * .9 * b.ts; b.z += b.vz / h * 1.9 - b.vx / h * .9 * b.ts; b.vx *= .46; b.vz *= .46; b.vy = 7.6; b.wx = b.wz = 0; break; }
    case 'muelle': b.vy = 7.9; b.vx = b.vx * .78 + b.ts * 5.2; b.vz *= .8; break;
    case 'guillotina': b.vy = Math.min(b.vy, 3.4); b.vx *= .8; b.vz *= .8; break;
    case 'dosmil': b.vx *= 1.26; b.vz *= 1.26; b.vy = Math.max(4.4, b.vy); break;
    case 'anillo': b.vx *= 1.08; b.vz *= 1.08; b.vy *= .9; break;
    case 'onda': b.vx *= 1.12; b.vz *= 1.12; break;
    case 'sombra': b.vy *= .88; break;
  }
  if (b.tech) {
    const t = b.tech; b.tech = null;
    if (t === 'agua') { b.vy *= .74; b.vx *= 1.06; b.vz *= 1.06; } else if (t === 'aire') b.vy = Math.max(b.vy, 6.4); else if (t === 'fuego') { b.vx *= 1.34; b.vz *= 1.34; b.vy *= .94; }
    else if (t === 'tierra') { b.vy = Math.max(b.vy * 1.1, 8.1); b.vx *= .74; b.vz *= .74; } else if (t === 'cosmos' || t === 'glam') { b.vx *= 1.16; b.vz *= 1.16; } else if (t === 'loto') { b.vx *= 1.24; b.vz *= 1.24; b.vy = Math.max(3.4, b.vy * .86); } else if (t === 'runa') { b.vx *= .46; b.vz *= .46; b.vy = Math.min(5, Math.max(3.9, b.vy)); } else if (t === 'desierto') { b.vx *= .72; b.vz *= .72; b.vy = Math.max(3.6, b.vy); } else if (t === 'hielo') { b.vy = Math.max(2.7, b.vy * .5); b.vx *= 1.1; b.vz *= 1.1; }
    switch (b.tm) { case 'raso': b.vy = Math.max(2.6, b.vy * .80); break; case 'alto': b.vy = Math.max(b.vy * 1.14, 5.6); break; case 'lado': b.vx += b.ts * 3.0; break; case 'veloz': b.vx *= 1.13; b.vz *= 1.13; break; case 'corto': b.vx *= .80; b.vz *= .80; break; } b.tm = null;
  }
  if (vyIn > 1.4 && b.live !== 0) { const q = inZone(b.x, b.z); if (q) zone(b, q); }
  b.y = R + (R - b.y) * .5;
}

/** Avanza un subpaso resolviendo colisiones. Devuelve null | 'bounce' | 'net' | 'cord' | 'wall' */
export function step(b, dt, surf) {
  integrate(b, dt);
  let ev = null;
  // Red: comprobación por segmento, no puede atravesarse
  if ((b.pz > 0) !== (b.z > 0) || b.z === 0) {
    const t = Math.abs(b.pz) / (Math.abs(b.pz) + Math.abs(b.z) || 1);
    const x = b.px + (b.x - b.px) * t, y = b.py + (b.y - b.py) * t;
    if (Math.abs(x) < COURT.POST) {
      const over = y - netHeight(x);
      if (over < -.012) {
        const side = Math.sign(b.pz) || 1;
        b.x = x; b.y = Math.max(R, y); b.z = side * .05;
        b.vz *= -.1; b.vx *= .22; b.vy = b.vy * .25; b.wx *= .2; b.wy *= .2; b.wz *= .2;
        ev = 'net'; b.tech = null;
      } else if (over < R) {
        const f = (over + .012) / (R + .012);
        b.vz *= .45 + .4 * f; b.vx *= .8; b.vy = Math.abs(b.vy) * .25 + 1.1 + f; b.wx *= .3; b.wz *= .3;
        ev = 'cord'; b.tech = null;
      }
    }
  }
  if (b.y < R && b.vy < 0) {
    if (b.vy > -.55) { b.y = R; b.vy = 0; b.vx *= .985; b.vz *= .985; b.wx *= .9; b.wz *= .9; b.wy *= .9; }
    else { bounce(b, surf); ev = ev || 'bounce'; }
  }
  // Vallas del fondo y laterales
  if (b.y < 3.2) {
    if (Math.abs(b.z) > COURT.BACK && b.z * b.vz > 0) { b.z = Math.sign(b.z) * COURT.BACK; b.vz *= -.32; b.vx *= .6; ev = ev || 'wall'; }
    if (Math.abs(b.x) > COURT.SIDE && b.x * b.vx > 0) { b.x = Math.sign(b.x) * COURT.SIDE; b.vx *= -.32; b.vz *= .6; ev = ev || 'wall'; }
  }
  return ev;
}

// ---- Predicción ----
export const TRAJ_DT = 1 / 60, TRAJ_N = 260;
export function makeTraj() { return { n: 0, t0: 0, b1: -1, b2: -1, p: new Float32Array(TRAJ_N * 3), top: 0 }; }
const T = makeBall();
const copy = (a, b) => { a.x = b.x; a.y = b.y; a.z = b.z; a.vx = b.vx; a.vy = b.vy; a.vz = b.vz; a.wx = b.wx; a.wy = b.wy; a.wz = b.wz; a.sup = b.sup; a.tech = b.tech; a.tt = b.tt; a.ts = b.ts; a.tm = b.tm; };
export { copy as copyBall };

export function predict(ball, surf, out, now) {
  copy(T, ball); out.t0 = now; out.b1 = out.b2 = -1; out.n = 0; out.top = topOf(ball);
  let bounces = 0;
  for (let i = 0; i < TRAJ_N; i++) {
    out.p[i * 3] = T.x; out.p[i * 3 + 1] = T.y; out.p[i * 3 + 2] = T.z; out.n = i + 1;
    if (bounces >= 2) break;
    for (let k = 0; k < 2; k++) {
      const ev = step(T, TRAJ_DT / 2, surf);
      if (ev === 'bounce') { bounces++; if (bounces === 1) out.b1 = i + 1; else if (bounces === 2) out.b2 = i + 1; }
    }
  }
  if (out.b2 < 0) out.b2 = out.n - 1;
  return out;
}

// ---- Resolución de golpes: busca la velocidad inicial que lleva la bola al objetivo ----
const S = makeBall();
const L = { d: 0, x: 0, z: 0, clear: 9, t: 0 };
function launch(b, speed, el, az, top, side) {
  const c = Math.cos(el), dx = Math.sin(az), dz = Math.cos(az);
  b.vx = speed * c * dx; b.vz = speed * c * dz; b.vy = speed * Math.sin(el);
  // w = top * (up x dir) + side * up
  b.wx = top * dz; b.wz = -top * dx; b.wy = side;
}
function fly(from, speed, el, az, top, side) {
  S.tech = from.tech || null; S.tm = from.tm || null; S.sup = from.sup && from.sup !== 'reloj' ? from.sup : null; S.tt = 0; S.ts = from.ts || 1; S.x = from.x; S.y = from.y; S.z = from.z; launch(S, speed, el, az, top, side);
  L.clear = 9; let t = 0; const dt = 1 / 100;
  for (let i = 0; i < 500; i++) {
    integrate(S, dt); t += dt;
    if ((S.pz > 0) !== (S.z > 0)) {
      const k = Math.abs(S.pz) / (Math.abs(S.pz) + Math.abs(S.z) || 1);
      L.clear = S.py + (S.y - S.py) * k - netHeight(S.px + (S.x - S.px) * k) - R;
    }
    if (S.y < R && S.vy < 0) {
      const k = (S.py - R) / (S.py - S.y || 1);
      L.x = S.px + (S.x - S.px) * k; L.z = S.pz + (S.z - S.pz) * k; break;
    }
  }
  L.t = t; L.d = Math.hypot(L.x - from.x, L.z - from.z);
  return L.d;
}
/** opts: {speed} golpe por velocidad | {angle} golpe por elevación (globo, dejada). Devuelve {speed, el, az, clear, t} */
export function solveShot(from, to, o) {
  const { top = 0, side = 0, minClear = .12 } = o;
  const D = Math.hypot(to.x - from.x, to.z - from.z);
  let az = Math.atan2(to.x - from.x, to.z - from.z), speed = o.speed || 12, el = o.angle || 0;
  for (let pass = 0, np = from.tech || from.sup ? 4 : 2; pass < np; pass++) {
    if (o.angle !== undefined) {
      let lo = 3, hi = 48;
      for (let i = 0; i < 15; i++) { speed = (lo + hi) / 2; if (fly(from, speed, el, az, top, side) < D) lo = speed; else hi = speed; }
    } else {
      for (let tries = 0; tries < 22; tries++) {
        let lo = -.4, hi = .72;
        if (speed < 24 && fly(from, speed, hi, az, top, side) < D) { speed *= 1.12; continue; }
        for (let i = 0; i < 13; i++) { el = (lo + hi) / 2; if (fly(from, speed, el, az, top, side) < D) lo = el; else hi = el; }
        fly(from, speed, el, az, top, side);
        if (L.clear >= minClear || speed < 9) break;
        speed *= .95;
      }
    }
    const got = Math.atan2(L.x - from.x, L.z - from.z), want = Math.atan2(to.x - from.x, to.z - from.z);
    let d = want - got; if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI;
    if (Math.abs(d) < .002) break;
    az += d;
  }
  return { speed, el, az, clear: L.clear, t: L.t };
}
export function applyShot(ball, sol, top, side) { launch(ball, sol.speed, sol.el, sol.az, top, side); }

export const inSingles = (x, z, sideSign) => Math.abs(x) <= COURT.W + R && z * sideSign >= -.001 && Math.abs(z) <= COURT.L + R;
/** Cuadro de saque: sideSign = mitad del restador, xs = signo de x del cuadro */
export const inBox = (x, z, sideSign, xs) => Math.abs(x) <= COURT.SW + R && x * xs >= -R && z * sideSign >= -.001 && Math.abs(z) <= COURT.S + R;
export { SURFACES };
