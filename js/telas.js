// Pelo y ropa que se mueven solos: cadenas de puntos con inercia que chocan con cabeza, torso, brazos y piernas, y mueven huesos de la malla.
import * as THREE from 'three';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), _q = new THREE.Quaternion(), _r = new THREE.Quaternion(), _a = V(), _b = V(), _c = V(), _d = V(), _u = V(1, 1, 1);
/** Con qué choca cada cadena (bits): 1 cabeza, 2 torso, 4 brazos, 8 antebrazos, 16 manos, 32 hombros, 64 muslos */
const FORMAS = (O) => [
  [1, 'head', [0, .03, .015], 'head', [0, -.03, .0], .138], [2, 'chest', [0, O.up * .55, .012], 'pelvis', [0, .06, .01], (O.tz || .155) - .03], [32, 'chest', [-O.w * .8, O.up * .92, .012], 'chest', [O.w * .8, O.up * .92, .012], .085],
  ...['R', 'L'].flatMap((s) => [[4, 'ua' + s, [0, .03, 0], 'ua' + s, [0, O.ua * .92, 0], .088], [8, 'fa' + s, [0, .02, 0], 'fa' + s, [0, O.fa, 0], .046], [16, 'ha' + s, [0, 0, .02], 'ha' + s, [0, 0, .10], .042], [64, 'th' + s, [0, -.02, 0], 'th' + s, [0, O.th * .92, 0], O.mu || .100], [64, 'sh' + s, [0, .02, 0], 'sh' + s, [0, O.sh * .95, 0], (O.mu || .100) * .98]])];
export class Telas {
  constructor(D) {
    this.F = FORMAS(D.O).map(([m, a, p, b, q, r]) => ({ m, a, b, p: V(...p), q: V(...q), r, A: V(), B: V() })); this.first = true;
    this.C = D.telas.map((t) => { const R = V().setFromMatrixPosition(D.rest[t.p]), P = t.pts.map((p) => V(...p)); const miem = !['pelvis', 'chest', 'head'].includes(t.p), I = miem && D.rest[t.p].clone().invert(); return { ...t, iq: miem ? new THREE.Quaternion().setFromRotationMatrix(I) : null, L: P.map((p) => miem ? p.clone().applyMatrix4(I) : p.clone().sub(R)), P: P.map(() => V()), Q: P.map(() => V()), T: P.map(() => V()), l: P.slice(1).map((p, i) => p.distanceTo(P[i])), dir: P.slice(1).map((p, i) => p.clone().sub(P[i]).normalize()) }; });
  }
  update(B, G, Gi, dt) {
    const S = G.getMaxScaleOnAxis(), n = Math.max(1, Math.min(4, Math.ceil(dt / .012))), h = Math.min(dt, .05) / n;
    for (const f of this.F) { f.A.copy(f.p).applyMatrix4(B[f.a].matrix).applyMatrix4(G); f.B.copy(f.q).applyMatrix4(B[f.b].matrix).applyMatrix4(G); }
    for (const c of this.C) {
      const M = B[c.p].matrix, P = c.P, Q = c.Q, T = c.T, N = P.length; for (let i = 0; i < N; i++) T[i].copy(c.L[i]).applyMatrix4(M).applyMatrix4(G);
      if (this.first || T[0].distanceToSquared(P[0]) > 1.5) { for (let i = 0; i < N; i++) { P[i].copy(T[i]); Q[i].copy(T[i]); } }
      if (c.p === 'pelvis') { const o = c.o || (c.o = V()); o.setFromMatrixPosition(M).applyMatrix4(G); o.subVectors(T[1], o); o.y = 0; o.normalize(); } // hacia fuera: la falda siempre queda por delante de la pierna
      if (dt > 0) { _d.subVectors(T[0], P[0]).multiplyScalar(1 / n); for (let s = 0; s < n; s++) {
        P[0].add(_d); const dm = c.d ** (h * 60);
        for (let i = 1; i < N; i++) { const p = P[i], q = Q[i]; _a.subVectors(p, q).multiplyScalar(dm); const v = _a.length(), mx = 9 * h * S; if (v > mx) _a.multiplyScalar(mx / v); q.copy(p); p.add(_a); p.y -= c.g * h * h; p.lerp(T[i], 1 - Math.exp(-c.k * c.k * h * .5 * (1 - c.kf * (i - 1) / (N - 1)))); }
        for (let it = 0; it < 2; it++) { for (let i = 1; i < N; i++) this.choca(c, P[i], P[i - 1], S, i / (N - 1)); for (let i = 1; i < N; i++) { _a.subVectors(P[i], P[i - 1]); const d = _a.length() || 1; P[i].addScaledVector(_a, c.l[i - 1] * S / d - 1); } }
      } }
      _r.setFromRotationMatrix(M); if (c.iq) _r.multiply(c.iq); for (let i = 0; i < N - 1; i++) { _a.copy(P[i]).applyMatrix4(Gi); _b.copy(P[i + 1]).applyMatrix4(Gi).sub(_a).normalize(); _c.copy(c.dir[i]).applyQuaternion(_r); _q.setFromUnitVectors(_c, _b).multiply(_r); const b = B[c.n + i]; b.matrix.compose(_a, _q, _u); b.matrixWorldNeedsUpdate = true; }
    }
    this.first = false;
  }
  choca(c, p, o, S, t) {
    for (const f of this.F) { if (!(f.m & c.c)) continue; _a.subVectors(f.B, f.A); _b.subVectors(p, f.A); const u = Math.max(0, Math.min(1, _b.dot(_a) / (_a.lengthSq() || 1))); _b.addScaledVector(_a, -u); const d = _b.length(), r = (f.r + c.r * (.6 + .4 * t)) * S; if (f.m === 64 && c.o) { const s = _b.dot(c.o), e = r * r - (d * d - s * s); if (e > 0) { const g = Math.sqrt(e) - s; if (g > 0 && g < .5 * S) p.addScaledVector(c.o, g); } continue; } if (d < r && d > 1e-5) p.addScaledVector(_b, (r - d) / d); }
    if (p.y < .04) p.y = .04; void o;
  }
}
