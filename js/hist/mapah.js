// Mapa pequeño del modo historia: la zona dibujada una vez con sus calles, y encima tú, Rumi y lo que buscas.
const ES = { ciudadela: [1.12, 0, 0], cumbre: [1.18, -3, 0], estadio: [1.36, 0, -22] };
export class MapaH {
  constructor(c) { this.c = c; this.x = c.getContext('2d'); this.b = null; this.t = 0; }
  zona(Z) {
    if (this.id === Z.zo.id && this.b) return; this.id = Z.zo.id; const [k, cx, cz] = ES[this.id] || [1.1, 0, 0]; this.k = k; this.cx = cx; this.cz = cz; const n = 104, b = this.b = document.createElement('canvas'); b.width = b.height = n; const x = b.getContext('2d'), im = x.createImageData(n, n), M = Z.zo.mapa || ['#b88a78', '#3a2450'], h = (s) => [1, 3, 5].map((i) => parseInt(s.slice(i, i + 2), 16)), S = h(M[0]), F = h(M[1]), den = (X, Y) => Z.zo.area.some((a) => (a.length === 3 ? (X - a[0]) ** 2 + (Y - a[1]) ** 2 < a[2] ** 2 : X > a[0] && X < a[1] && Y > a[2] && Y < a[3])), q = new Uint8Array(n * n);
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) q[j * n + i] = den((i - n / 2) / k + cx, (j - n / 2) / k + cz) ? 1 : 0;
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const p = j * n + i, o = p * 4, d = Math.hypot(i - n / 2 + .5, j - n / 2 + .5), bor = q[p] ? 0 : (q[p - 1] || q[p + 1] || q[p - n] || q[p + n]); let c = q[p] ? S : bor ? F.map((v) => v * .5) : F; if (this.id === 'ciudadela' && !q[p]) { const X = (i - n / 2) / k, Y = (j - n / 2) / k, r = Math.hypot(X, Y); if (r < 14.4) c = r < 6 ? [255, 210, 110] : [150, 110, 140]; else if (r < 19.3) c = [70, 110, 160]; } im.data[o] = c[0]; im.data[o + 1] = c[1]; im.data[o + 2] = c[2]; im.data[o + 3] = d < 51 ? 235 : 0; } x.putImageData(im, 0, 0);
  }
  pinta(Z, m, am) {
    this.t++; if (this.t % 4 || !this.b || !this.c.isConnected) return; const x = this.x, n = 104, k = this.k, P = (a, b) => [Math.round((a - this.cx) * k + n / 2), Math.round((b - this.cz) * k + n / 2)], cu = (a, b, r, c) => { x.fillStyle = '#14122a'; x.fillRect(a - r - 1, b - r - 1, r * 2 + 3, r * 2 + 3); x.fillStyle = c; x.fillRect(a - r, b - r, r * 2 + 1, r * 2 + 1); }; x.clearRect(0, 0, n, n); x.drawImage(this.b, 0, 0);
    if (am && !am.oc) { const [a, b] = P(am.x, am.z); cu(a, b, 1, '#ff6aa8'); } if (m) { let [a, b] = P(m.x, m.z); const d = Math.hypot(a - n / 2, b - n / 2); if (d > 46) { a = Math.round(n / 2 + (a - n / 2) / d * 46); b = Math.round(n / 2 + (b - n / 2) / d * 46); } if (this.t % 48 < 34) cu(a, b, 2, '#ff3a5a'); } const [a, b] = P(Z.pos.x, Z.pos.z), f = Z.pos.face, u = -Math.sin(f), v = -Math.cos(f); cu(a, b, 1, '#ffe25a'); x.fillStyle = '#fff6d0'; for (let i = 2; i < 5; i++) x.fillRect(Math.round(a + u * i), Math.round(b + v * i), 1, 1);
  }
}
