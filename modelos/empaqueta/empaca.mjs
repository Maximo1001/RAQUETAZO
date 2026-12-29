// Empaqueta los modelos: assets/<id>.bin -> assets/m/<id>.json (detalle) y assets/m/<id>_l.json (ligero para la plaza). Uso: node empaca.mjs [id...]
import { MeshoptSimplifier as S, MeshoptEncoder as E } from 'meshoptimizer'; import fs from 'fs'; import zlib from 'zlib'; await S.ready; await E.ready;
const R = '/home/claude/rk5/assets/', J = new Set(['dragon', 'leviatan', 'vendaval', 'penon', 'ojo', 'mamut', 'duna']), T0 = +(process.env.LIG || 15000), T1 = 42000, TID = { purpurina: 80000, kagura: 80000, rong: 80000, kuku: 80000, nalani: 90000, pipa: 90000, camelia: 100000, yoru: 100000, espina: 100000, vinilo: 100000, pelayo: 100000, garza: 100000, butacon: 100000, murci: 100000, cometa: 100000, samovar: 100000, tintero: 100000, naftalina: 100000 }, T2 = new Set(); fs.mkdirSync(R + 'm', { recursive: true });
const ids = process.argv.length > 2 ? process.argv.slice(2) : fs.readdirSync(R).filter((f) => f.endsWith('.bin')).map((f) => f.slice(0, -4)); let tot = 0, tl = 0;
function lee(id) {
  const f = fs.readFileSync(R + id + '.bin'), b = f.buffer.slice(f.byteOffset, f.byteOffset + f.length), hl = new DataView(b).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, hl))), n = H.v; let o = 4 + hl; const L = (T, k) => { const a = new T(b, o, k); o += a.byteLength; return a; }, j = J.has(id), M = { H, n, j };
  const p = L(Int16Array, n * 3), esc = j ? H.esc : 20000; if (j) { if (n * 3 % 2) o += 2; } M.f = j ? null : L(Int16Array, n * 2); M.i = Uint32Array.from(H.w === 4 ? (() => { const a = new Uint32Array(b.slice(o, o + H.t * 12)); o += H.t * 12; return a; })() : L(Uint16Array, H.t * 3)); if (H.w !== 4 && H.t * 3 % 2) o += 2; M.nr = L(Int8Array, n * 3); M.c = L(Uint8Array, n * 3); M.k = L(Uint8Array, n * 4); M.si = L(Uint8Array, n * 2); M.sw = L(Uint8Array, n * 2); M.p = Float32Array.from(p, (v) => v / esc); return M;
}
const zz = (v) => (v << 1) ^ (v >> 31), delta = (a, w, W) => { const n = a.length / w, out = []; for (let k = 0; k < w; k++) { const hi = Buffer.alloc(n), lo = Buffer.alloc(n); let q = 0; for (let i = 0; i < n; i++) { const v = a[i * w + k], d = W === 2 ? zz(((v - q) << 16) >> 16) & 65535 : (v - q) & 255; q = v; lo[i] = d & 255; hi[i] = d >> 8; } out.push(lo); if (W === 2) out.push(hi); } return Buffer.concat(out); };
function sale(M, I0, fich) {
  // vertices en orden de uso, para que los saltos sean pequenos
  let I = E.reorderMesh ? null : null; const g = Uint32Array.from(I0), [rm, u] = E.reorderMesh(g, true, true); const inv = new Uint32Array(u); for (let i = 0; i < rm.length; i++) if (rm[i] !== 0xffffffff) inv[rm[i]] = i;
  const coge = (a, w, T) => { const r = new T(u * w); for (let i = 0; i < u; i++) for (let k = 0; k < w; k++) r[i * w + k] = a[inv[i] * w + k]; return r; }, H = M.H, e = M.j ? 5000 : 6000;
  const p = coge(M.p, 3, Float32Array).map((v) => v * e), P = Int16Array.from(p, Math.round), ix = g, id = new Int32Array(ix.length); let mx = 0; for (let i = 0; i < ix.length; i++) { id[i] = mx - ix[i]; if (ix[i] === mx) mx++; }
  const ib = Buffer.alloc(ix.length * 2); let malo = 0; for (let i = 0; i < ix.length; i++) { const v = id[i]; if (v < 0 || v > 65535) malo++; ib[i] = v & 255; ib[ix.length + i] = v >> 8; } if (malo) throw new Error('indices');
  const N = coge(M.nr, 3, Int8Array), O = new Int16Array(u * 2); for (let i = 0; i < u; i++) { let x = N[i * 3], y = N[i * 3 + 1], z = N[i * 3 + 2]; const s = Math.abs(x) + Math.abs(y) + Math.abs(z) || 1; x /= s; y /= s; if (z < 0) { const a = (1 - Math.abs(y)) * (x >= 0 ? 1 : -1), b = (1 - Math.abs(x)) * (y >= 0 ? 1 : -1); x = a; y = b; } O[i * 2] = Math.round(x * 127); O[i * 2 + 1] = Math.round(y * 127); }
  const f = M.f ? coge(M.f, 2, Int16Array) : null, w = coge(M.sw, 2, Uint8Array), w1 = new Uint8Array(u); for (let i = 0; i < u; i++) w1[i] = Math.round(w[i * 2] / (w[i * 2] + w[i * 2 + 1] || 1) * 255);
  const col = coge(M.c, 3, Uint8Array).map((v) => Math.min(255, Math.round(v / 3) * 3)), kk = coge(M.k, 4, Uint8Array).map((v, i) => (i % 4 < 2 ? v : Math.min(255, Math.round(v / 6) * 6)));
  const h = { ...H, v: u, t: ix.length / 3, e }; delete h.esc; delete h.w; const hd = Buffer.from(JSON.stringify(h)), hl = Buffer.alloc(4); hl.writeUInt32LE(hd.length);
  const all = Buffer.concat([hl, hd, ib, delta(P, 3, 2), ...(f ? [delta(f, 2, 2)] : []), delta(O, 2, 1), delta(col, 3, 1), delta(kk, 4, 1), delta(coge(M.si, 2, Uint8Array), 2, 1), delta(w1, 1, 1)]), z = zlib.deflateRawSync(all, { level: 9, memLevel: 9 }); fs.writeFileSync(R + 'crudo/' + fich + '.json', JSON.stringify(z.toString('base64'))); return [z.length, ix.length / 3, u];
}
for (const id of ids) {
  const M = lee(id); let l = '', a;
  if (M.j) { a = sale(M, M.i, id); tot += a[0]; } else {
    // malla ligera: conserva color, normal y hueso; la cara se toca lo menos posible
    const A = new Float32Array(M.n * 7), lk = new Uint8Array(M.n); for (let i = 0; i < M.n; i++) { for (let k = 0; k < 3; k++) { A[i * 7 + k] = M.nr[i * 3 + k] / 127; A[i * 7 + 3 + k] = M.c[i * 3 + k] / 255; } A[i * 7 + 6] = M.f[i * 2] >= 0 ? 1 : 0; }
    const te = new Set(); for (const q of M.H.telas) if (!(q.g > 0 && q.g < 1)) for (let i = 0; i < q.pts.length - 1; i++) te.add(q.b + i); for (let i = 0; i < M.n; i++) if (M.k[i * 4 + 1] !== 6 && (te.has(M.si[i * 2]) || te.has(M.si[i * 2 + 1]))) lk[i] = 1; // la tela colgante y su forro no se tocan: si se simplifican por separado se atraviesan
    const [I1] = M.i.length > (TID[id.split("_")[0]] || T1) * 3 ? S.simplifyWithAttributes(M.i, M.p, 3, A, 7, [.12, .12, .12, .55, .55, .55, .6], lk, (TID[id.split('_')[0]] || T1) * 3, .02, ['Prune']) : [M.i]; a = sale(M, I1, id); tot += a[0];
    let fij = 0; for (let i = 0; i < M.i.length; i += 3) if (lk[M.i[i]] && lk[M.i[i + 1]] && lk[M.i[i + 2]]) fij++;
    const [I, er] = S.simplifyWithAttributes(M.i, M.p, 3, A, 7, [.12, .12, .12, .55, .55, .55, .6], lk, Math.max(T0, fij + 11000) * 3, .007, ['LockBorder'].slice(1).concat('Prune')); const b = sale(M, I, id + '_l'); tl += b[0]; l = `ligero ${b[0] >> 10} KB ${b[1]} tri err ${er.toFixed(4)}`;
  }
  if (ids.length < 12) console.log(id, a[0] >> 10, 'KB', a[1], 'tri', a[2], 'v', l);
}
console.log('TOTAL MB', (tot / 1e6).toFixed(1), 'ligeros', (tl / 1e6).toFixed(1));
