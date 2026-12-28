// Mallas ligeras para lo que se ve pequeño: mismos vértices, menos triángulos. Funde los vértices que caen en el mismo hueco de `c` metros.
import * as THREE from 'three';
let RE = new Uint32Array(0), VI = new Uint32Array(0), vu = 0;
const H = new Map(), LIG = new Map();
/** Índice reducido. Solo mira los vértices que usa la pieza, aunque los comparta con todo el escenario. Solo junta vértices de la misma pieza, hueso, color y orientación, así la silueta y los colores no cambian */
function indice(g, c, som) {
  const P = g.attributes.position.array, N = g.attributes.normal.array, C = g.attributes.aC && g.attributes.aC.array, K = g.attributes.aK || g.attributes.aQ, F = g.attributes.aF && g.attributes.aF.array, S = g.attributes.skinIndex && g.attributes.skinIndex.array, n = P.length / 3, I = g.index.array, k = K && K.array; if (RE.length < n) { RE = new Uint32Array(n); VI = new Uint32Array(n); vu = 0; } const R = RE; vu++; H.clear();
  for (let u = 0; u < I.length; u++) {
    const i = I[u]; if (VI[i] === vu) continue; VI[i] = vu; const a = i * 3; if (!som && F && F[i * 2] >= 0) { R[i] = i; continue; }
    const x = Math.floor(P[a] / c), y = Math.floor(P[a + 1] / c), z = Math.floor(P[a + 2] / c), nx = N[a], ny = N[a + 1], nz = N[a + 2], ax = Math.abs(nx), ay = Math.abs(ny), az = Math.abs(nz), o = ax > ay && ax > az ? (nx > 0 ? 0 : 1) : ay > az ? (ny > 0 ? 2 : 3) : nz > 0 ? 4 : 5;
    let q = (x * 73856093) ^ (y * 19349663) ^ (z * 83492791); if (S) q ^= S[i * 4] * 2654435; let e;
    if (som) e = (S ? S[i * 4] : 0); else e = (k ? k[i * 4] : 0) * 8 + o + (S ? S[i * 4] * 4096 : 0) + (C ? (Math.round(C[a] * 31) * 1024 + Math.round(C[a + 1] * 31) * 32 + Math.round(C[a + 2] * 31)) * 262144 : 0);
    const key = q * 4503599 + e, L = H.get(key); if (L === undefined) { H.set(key, i); R[i] = i; } else { const b = L * 3; R[i] = Math.abs(P[a] - P[b]) + Math.abs(P[a + 1] - P[b + 1]) + Math.abs(P[a + 2] - P[b + 2]) < c * 3 ? L : i; }
  }
  const out = []; for (let i = 0; i < I.length; i += 3) { const a = R[I[i]], b = R[I[i + 1]], d = R[I[i + 2]]; if (a !== b && b !== d && a !== d) out.push(a, b, d); } H.clear(); return new (n > 65535 ? THREE.Uint32BufferAttribute : THREE.Uint16BufferAttribute)(out, 1);
}
/** Versión ligera de una geometría; comparte los datos con la original y se guarda para la próxima vez */
export function ligera(g, c, som = false) {
  const k = g.uuid + c + som; let q = LIG.get(k); if (q) return q; q = new THREE.BufferGeometry(); for (const a in g.attributes) q.setAttribute(a, g.attributes[a]); q.setIndex(indice(g, c, som)); q.boundingSphere = g.boundingSphere; q.boundingBox = g.boundingBox; LIG.set(k, q); g.addEventListener('dispose', () => { q.dispose(); LIG.delete(k); }); return q;
}
/** Desde dónde se mira y cuántos píxeles ocupa un metro a un metro de distancia */
export const OJO = { x: 0, y: 0, z: 0, k: 1e9, n: 0, b: 0, d: 1, g: 1 };
export const mide = (cam, alto) => { OJO.x = cam.position.x; OJO.y = cam.position.y; OJO.z = cam.position.z; OJO.k = alto / 2 / Math.tan(cam.fov * Math.PI / 360) * [1, .8, .62, .5][OJO.n]; };
/** Píxeles por metro en un punto */
export const nitidez = (x, y, z) => OJO.k / Math.max(.5, Math.hypot(x - OJO.x, y - OJO.y, z - OJO.z));
/** Parte una malla grande en casillas de `lado` metros que comparten vértices: solo se dibujan las que se ven, y las lejanas van aligeradas */
export function parte(S, geo, mat, G, lado = 16, c = .06) {
  const I = geo.index.array, P = geo.attributes.position.array, M = new Map(), L = S.trz || (S.trz = []), out = []; for (let i = 0; i < I.length; i += 3) { const a = I[i] * 3, b = I[i + 1] * 3, d = I[i + 2] * 3, k = Math.floor((P[a] + P[b] + P[d]) / 3 / lado) * 4096 + Math.floor((P[a + 2] + P[b + 2] + P[d + 2]) / 3 / lado); let q = M.get(k); if (!q) M.set(k, q = []); q.push(I[i], I[i + 1], I[i + 2]); }
  for (const q of M.values()) {
    const g = new THREE.BufferGeometry(); for (const k in geo.attributes) g.setAttribute(k, geo.attributes[k]); g.setIndex(q); let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, z0 = 1e9, z1 = -1e9; for (const i of q) { const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2]; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; if (z < z0) z0 = z; if (z > z1) z1 = z; }
    g.boundingSphere = new THREE.Sphere(new THREE.Vector3((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), Math.hypot(x1 - x0, y1 - y0, z1 - z0) / 2 + .6); const o = new THREE.Mesh(g, mat); o.userData = { g, c, n: q.length }; o.matrixAutoUpdate = false; S.own_(g); G.add(o); L.push(o); out.push(o);
  }
  S.own_(geo); return out;
}
/** Cambia las casillas lejanas a su versión ligera; como mucho prepara una por fotograma para no dar tirones */
export function afina(S) {
  const L = S.trz; if (!L || !L.length) return; let hecho = 0; const Z = S.zo, lej = Z && Z.lejos && !(S.cine && OJO.y > 9) ? Z.lejos * (S.cine ? 1.25 : 1) * ([1, .9, .8, .7][OJO.n] || .6) * OJO.d : 0; for (const o of L) { const u = o.userData; if (Z && Z.lejos) { const q = u.g.boundingSphere, c = q.center; o.visible = !lej || c.y + q.radius > 17 || Math.hypot(c.x - OJO.x, c.z - OJO.z) - q.radius < lej; if (!o.visible) continue; } if (u.n < 1500) continue; const s = u.g.boundingSphere, d = Math.max(1, Math.hypot(s.center.x - OJO.x, s.center.y - OJO.y, s.center.z - OJO.z) - s.radius), f = OJO.k / d * u.c < (o.geometry === u.g ? .95 : 1.05); if (f && !u.l) { if (hecho || !u.g.attributes.aC) continue; hecho = 1; u.l = ligera(u.g, u.c); } o.geometry = f && u.l ? u.l : u.g; }
}
