// Rejilla de choque sacada de las propias paredes: se pisa todo lo que se ve libre y no se atraviesa nada. Sin muros invisibles ni bolsas donde quedarse encerrado.
const Q = .25, BAJO = .46, ALTO = 1.5, INF = 1e6, RAD = .36;
export class Rejilla {
  /** d: datos de la obra ({p, i}); L: medio lado; ini: puntos desde los que se tiene que poder andar; radio: borde del mundo */
  constructor(d, L, ini, radio, agua, cajas = []) {
    const n = this.n = Math.ceil(2 * L / Q), sol = new Uint8Array(n * n), P = d.p, I = d.i, pon = (x, z) => { const i = Math.floor((x + L) / Q), j = Math.floor((z + L) / Q); if (i >= 0 && j >= 0 && i < n && j < n) sol[j * n + i] = 1; }; this.L = L;
    const lin = (a, b, c, e) => { const k = Math.ceil(Math.hypot(c - a, e - b) / (Q * .7)) || 1; for (let i = 0; i <= k; i++) pon(a + (c - a) * i / k, b + (e - b) * i / k); };
    const T = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], C = [];
    for (let t = 0; t < I.length; t += 3) {
      let y0 = 1e9, y1 = -1e9; for (let k = 0; k < 3; k++) { const o = I[t + k] * 3; T[k][0] = P[o]; T[k][1] = P[o + 1]; T[k][2] = P[o + 2]; if (P[o + 1] < y0) y0 = P[o + 1]; if (P[o + 1] > y1) y1 = P[o + 1]; } if (y1 < BAJO || y0 > ALTO) continue;
      C.length = 0; for (let k = 0; k < 3; k++) { const a = T[k], b = T[(k + 1) % 3], ia = a[1] >= BAJO && a[1] <= ALTO; if (ia) C.push(a[0], a[2]); const dy = b[1] - a[1]; if (Math.abs(dy) > 1e-6) { const s = []; for (const y of [BAJO, ALTO]) { const u = (y - a[1]) / dy; if (u > 0 && u < 1) s.push(u); } if (s.length > 1 && s[0] > s[1]) s.reverse(); for (const u of s) C.push(a[0] + (b[0] - a[0]) * u, a[2] + (b[2] - a[2]) * u); } }
      const m = C.length / 2; for (let k = 0; k < m; k++) { const q = (k + 1) % m; lin(C[k * 2], C[k * 2 + 1], C[q * 2], C[q * 2 + 1]); }
    }
    if (radio) for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) if (Math.hypot((i + .5) * Q - L, (j + .5) * Q - L) > radio) sol[j * n + i] = 1;
    for (const [x, z, w, e, c, s] of cajas) for (const [a, b, u, v] of [[-w, -e, w, -e], [w, -e, w, e], [w, e, -w, e], [-w, e, -w, -e]]) lin(x + a * c + b * s, z - a * s + b * c, x + u * c + v * s, z - u * s + v * c);
    if (agua) for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) if (agua((i + .5) * Q - L, (j + .5) * Q - L)) sol[j * n + i] = 1;
    this.sol = sol; this.mide(); this.alcanza(ini);
  }
  mide() { // Distancia a la pared más cercana, en metros
    const n = this.n, D = this.D = new Float32Array(n * n), s = this.sol, a = 1, b = 1.4142; for (let i = 0; i < D.length; i++) D[i] = s[i] ? 0 : 99;
    for (let j = 1; j < n - 1; j++) for (let i = 1; i < n - 1; i++) { const p = j * n + i; let v = D[p]; if (!v) continue; v = Math.min(v, D[p - 1] + a, D[p - n] + a, D[p - n - 1] + b, D[p - n + 1] + b); D[p] = v; }
    for (let j = n - 2; j > 0; j--) for (let i = n - 2; i > 0; i--) { const p = j * n + i; let v = D[p]; if (!v) continue; v = Math.min(v, D[p + 1] + a, D[p + n] + a, D[p + n + 1] + b, D[p + n - 1] + b); D[p] = v; }
    for (let i = 0; i < D.length; i++) D[i] = Math.max(0, D[i] - .5) * Q;
  }
  alcanza(ini) { // Lo que se puede pisar de verdad y, para el resto, la casilla buena más cercana
    const n = this.n, V = this.V = new Int32Array(n * n).fill(-1), C = new Int32Array(n * n), D = this.D, W = [1, -1, n, -n]; let a = 0, b = 0; for (const [x, z] of ini) { let p = this.casa(x, z), k = 0; while (D[p] < RAD && k < 400) { k++; const an = k * 2.4, r = Math.sqrt(k) * .2; p = this.casa(x + Math.sin(an) * r, z + Math.cos(an) * r); } if (V[p] < 0) { V[p] = p; C[b++] = p; } }
    while (a < b) { const p = C[a++]; for (const w of W) { const q = p + w; if (q > n && q < V.length - n && V[q] < 0 && D[q] >= RAD) { V[q] = q; C[b++] = q; } } } this.libres = b; a = 0;
    while (a < b) { const p = C[a++]; for (const w of W) { const q = p + w; if (q > 0 && q < V.length && V[q] < 0) { V[q] = V[p]; C[b++] = q; } } }
  }
  casa(x, z) { const n = this.n, i = Math.max(1, Math.min(n - 2, Math.floor((x + this.L) / Q))), j = Math.max(1, Math.min(n - 2, Math.floor((z + this.L) / Q))); return j * n + i; }
  pisa(x, z) { const p = this.casa(x, z); return this.V[p] === p; }
  cerca(x, z) { const p = this.casa(x, z), v = this.V[p]; if (v === p || v < 0) return [x, z]; return [(v % this.n + .5) * Q - this.L, (Math.floor(v / this.n) + .5) * Q - this.L]; }
  dist(x, z) { const n = this.n, u = (x + this.L) / Q - .5, v = (z + this.L) / Q - .5, i = Math.max(0, Math.min(n - 2, Math.floor(u))), j = Math.max(0, Math.min(n - 2, Math.floor(v))), f = u - i, g = v - j, p = j * n + i, D = this.D; return (D[p] * (1 - f) + D[p + 1] * f) * (1 - g) + (D[p + n] * (1 - f) + D[p + n + 1] * f) * g; }
  /** Aparta de la pared un punto que se ha metido en ella: se resbala a lo largo, no se frena */
  aparta(x, z, r) {
    r = Math.min(r, .40); let [X, Z] = this.cerca(x, z); for (let k = 0; k < 4; k++) { const d = this.dist(X, Z); if (d >= r) break; const e = .3, gx = this.dist(X + e, Z) - this.dist(X - e, Z), gz = this.dist(X, Z + e) - this.dist(X, Z - e), l = Math.hypot(gx, gz); if (l < 1e-4) break; X += gx / l * (r - d); Z += gz / l * (r - d); } return this.pisa(X, Z) || this.V[this.casa(X, Z)] < 0 ? [X, Z] : this.cerca(X, Z);
  }
}
