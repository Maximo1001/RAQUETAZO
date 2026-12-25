// Esqueleto de los gigantes: una sola malla con huesos, cuerdas que se doblan (cuello, brazos, colas) y péndulos con inercia.
import * as THREE from 'three';
import { Sculpt } from './sculpt.js';
import { clamp, smooth } from './util.js';
export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const M4 = THREE.Matrix4, A = V(), B = V(), C = V(), X = V(), Y = V(), Z = V();
/** Montador: cada pieza se esculpe con Sculpt y luego se reparte entre huesos */
export class Plano {
  constructor() { this.b = new Sculpt({ raw: 1 }); this.h = []; this.i = {}; }
  /** Hueso con su origen de reposo */
  hueso(n, x = 0, y = 0, z = 0) { this.i[n] = this.h.length; this.h.push([x, y, z]); return this.i[n]; }
  /** Pieza rígida (nombre) o repartida: w(x, y, z) devuelve [hueso, hueso, mezcla] */
  pon(w, f) {
    const D = this.b.d, a = D.p.length / 3; f(this.b); const n = D.p.length / 3, k = typeof w === 'string' ? this.i[w] : 0; if (k === undefined) throw new Error('hueso ' + w);
    for (let i = a; i < n; i++) { let q = [k, k, 0]; if (typeof w === 'function') q = w(D.p[i * 3], D.p[i * 3 + 1], D.p[i * 3 + 2]); D.si[i * 4] = q[0]; D.si[i * 4 + 1] = q[1]; D.sw[i * 4] = 1 - q[2]; D.sw[i * 4 + 1] = q[2]; }
  }
  /** Serie de huesos sobre y entre a y b: las piezas se esculpen rectas y se doblan después */
  cuerda(n, k, a = 0, b = 1) { const i0 = this.h.length; for (let i = 0; i < k; i++) this.hueso(n + i, 0, a + (b - a) * i / (k - 1), 0); return (x, y) => { const u = clamp((y - a) / (b - a), 0, 1) * (k - 1), i = Math.min(k - 2, Math.floor(u)); return [i0 + i, i0 + i + 1, smooth(u - i) * .5 + (u - i) * .5]; }; }
  /** Reparto por una coordenada cualquiera entre huesos ya creados */
  por(ns, f) { const I = ns.map((n) => this.i[n]); return (x, y, z) => { const u = clamp(f(x, y, z), 0, ns.length - 1), i = Math.min(ns.length - 2, Math.floor(u)); return [I[i], I[i + 1], u - i]; }; }
  fin() { const g = this.b.geometry(); g.computeBoundingSphere(); return { g, h: this.h, i: this.i }; }
}
/** Malla lista para mover: M(nombre) es la matriz del hueso en el espacio de la criatura */
export class Rig {
  constructor(P, mat, grupo) {
    this.i = P.i; this.g = grupo; this.m = P.h.map(() => new M4()); const bs = P.h.map(() => { const b = new THREE.Bone(); b.matrixAutoUpdate = false; b.matrixWorldAutoUpdate = false; return b; }), inv = P.h.map(([x, y, z]) => new M4().makeTranslation(-x, -y, -z)); this.b = bs; this.h = P.h;
    this.mesh = new THREE.SkinnedMesh(P.g, mat); this.mesh.frustumCulled = false; this.mesh.bind(new THREE.Skeleton(bs, inv), new M4()); grupo.add(this.mesh);
  }
  M(n) { return this.m[this.i[n]]; }
  /** Lleva las matrices al mundo. Se llama una vez por fotograma */
  sube() { this.g.updateWorldMatrix(true, false); const W = this.g.matrixWorld; for (let i = 0; i < this.m.length; i++) this.b[i].matrixWorld.multiplyMatrices(W, this.m[i]); this.mesh.skeleton.update(); }
}
/** Base ortonormal con y a lo largo de T y z lo más cerca posible de ref */
export function marco(m, p, T, ref, r = 1, l = 1, rz = r) { Y.copy(T).normalize(); Z.copy(ref).addScaledVector(Y, -ref.dot(Y)); if (Z.lengthSq() < 1e-5) Z.set(0, 1, .01).addScaledVector(Y, -Y.y); Z.normalize(); X.crossVectors(Y, Z); return m.makeBasis(X.multiplyScalar(r), Y.multiplyScalar(l), Z.multiplyScalar(rz)).setPosition(p); }
/** Coloca los huesos de una cuerda sobre una curva dada por puntos. rad(t) escala el grosor */
export function tiende(rig, n, pts, ref, rad = 1) {
  const i0 = rig.i[n + '0'], k = pts.length; let L = 0; for (let i = 1; i < k; i++) L += pts[i].distanceTo(pts[i - 1]);
  for (let i = 0; i < k; i++) { A.copy(pts[Math.min(k - 1, i + 1)]).sub(pts[Math.max(0, i - 1)]); const r = typeof rad === 'function' ? rad(i / (k - 1)) : rad; marco(rig.m[i0 + i], pts[i], A, typeof ref === 'function' ? ref(A.normalize(), C, i) : ref, r, L, r); }
  return L;
}
/** Curva cúbica muestreada en k puntos */
export function curva(o, a, ta, b, tb, k) { while (o.length < k) o.push(V()); for (let i = 0; i < k; i++) { const t = i / (k - 1), q = 1 - t; o[i].set(0, 0, 0).addScaledVector(a, q * q * q).addScaledVector(A.copy(a).add(ta), 3 * q * q * t).addScaledVector(B.copy(b).sub(tb), 3 * q * t * t).addScaledVector(b, t * t * t); } return o; }
/** Brazo con codo: dos huesos que se estiran si no llegan. pole: hacia dónde apunta el codo */
export function brazo(o, a, b, l1, l2, pole, k) {
  while (o.length < k) o.push(V()); C.subVectors(b, a); let d = C.length(); const mx = (l1 + l2) * .985, s = d > mx ? d / mx : 1; l1 *= s; l2 *= s; C.divideScalar(d || 1); const x = clamp((d * d + l1 * l1 - l2 * l2) / (2 * d), .02, l1), h = Math.sqrt(Math.max(0, l1 * l1 - x * x)); A.copy(pole).addScaledVector(C, -pole.dot(C)); if (A.lengthSq() < 1e-6) A.set(0, 1, 0); A.normalize(); const E = o.codo || (o.codo = V()); E.copy(a).addScaledVector(C, x).addScaledVector(A, h);
  for (let i = 0; i < k; i++) { const t = i / (k - 1), w = .16; if (t < .5 - w) o[i].lerpVectors(a, E, t * 2); else if (t > .5 + w) o[i].lerpVectors(E, b, t * 2 - 1); else { const u = (t - .5 + w) / (2 * w), q = 1 - u; A.lerpVectors(a, E, 1 - w * 2); B.lerpVectors(E, b, w * 2); o[i].set(0, 0, 0).addScaledVector(A, q * q).addScaledVector(E, 2 * q * u).addScaledVector(B, u * u); } }
  return o;
}
/** Péndulo: tramos con dirección propia que persiguen su reposo con muelle. Da arrastre y rebote a colas, orejas y bigotes */
export class Colgajo {
  constructor(k, L, o = {}) { this.k = k; this.L = L / (k - 1); this.d = Array.from({ length: k - 1 }, () => V(0, 0, 0)); this.v = this.d.map(() => V()); this.p = Array.from({ length: k }, () => V()); this.o = { duro: 46, freno: 7, peso: 0, ...o }; this.ini = false; }
  /** a: raíz; rep(i, out): dirección de reposo del tramo i en el espacio de la criatura */
  paso(dt, a, rep) {
    const { duro, freno, peso } = this.o, n = Math.max(1, Math.ceil(dt / .016)), h = dt / n; for (let i = 0; i < this.k - 1; i++) { rep(i, C); C.normalize(); C.y -= peso; const d = this.d[i], v = this.v[i], k = duro / (1 + i * .38); if (!this.ini) { d.copy(C).normalize(); v.set(0, 0, 0); continue; } for (let s = 0; s < n; s++) { v.x += ((C.x - d.x) * k - v.x * freno) * h; v.y += ((C.y - d.y) * k - v.y * freno) * h; v.z += ((C.z - d.z) * k - v.z * freno) * h; d.addScaledVector(v, h); } }
    this.ini = true; this.p[0].copy(a); for (let i = 1; i < this.k; i++) this.p[i].copy(this.p[i - 1]).addScaledVector(A.copy(this.d[i - 1]).normalize(), this.L); return this.p;
  }
  /** Empujón repentino */
  tira(x, y, z) { this.v.forEach((v, i) => { const k = (i + 1) / this.k; v.x += x * k; v.y += y * k; v.z += z * k; }); }
}
/** Pistas de animación: {pista: [t, valor, t, valor…]} con paso suave por cada clave */
export function pista(K, u) {
  let i = 0; const n = K.length / 2; while (i < n - 1 && K[i * 2 + 2] <= u) i++; if (i >= n - 1) return K[n * 2 - 1]; if (u <= K[0]) return K[1]; const t0 = K[i * 2], t1 = K[i * 2 + 2], a = K[i * 2 + 1], b = K[i * 2 + 3], h = t1 - t0, s = (u - t0) / h, d = (b - a) / h;
  const m = (j) => { if (j <= 0 || j >= n - 1) return 0; const l = (K[j * 2 + 1] - K[j * 2 - 1]) / (K[j * 2] - K[j * 2 - 2]), r = (K[j * 2 + 3] - K[j * 2 + 1]) / (K[j * 2 + 2] - K[j * 2]); return l * r <= 0 ? 0 : 2 * l * r / (l + r); }, ma = m(i), mb = m(i + 1), s2 = s * s, s3 = s2 * s; void d;
  return (2 * s3 - 3 * s2 + 1) * a + (s3 - 2 * s2 + s) * h * ma + (-2 * s3 + 3 * s2) * b + (s3 - s2) * h * mb;
}
