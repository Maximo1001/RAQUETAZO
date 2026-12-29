// Personajes modelados en Blender: se cargan ya hechos (assets/m/<id>.json, <id>_l.json la ligera con la cara, sk_<n>.json las skins de dos en dos) y usan el esqueleto y las animaciones del juego.
import * as THREE from 'three';
export const NUEVOS = new Set(['aldaba','anku','astado','bao','baobab','berta','bigotes','bombarda','boreas','borrego','bram','brasa','butacon','camelia','candado','capitan','cardo','cefiro','ceniza','chinche','cometa','coral','cosme','cuervo','currito','direte','dorna','drako','espina','finada','forte','fosforo','fragua','fugu','garza','gasha','gemelos','glup','gravo','guardia','hanxue','hollin','ilmara','itzel','kagura','kairos','kefer','kiko','kuku','lia','linse','liren','luz','marlo','maximo','melisa','menguante','mico','minuta','mirela','moku','morrok','murci','musgo','mutis','naftalina','nalani','nefru','niebla','nilo','nix','nono','nova','olga','ovi','peaje','pelayo','perla','pipa','pluma','polo','purpurina','quark','racano','rahim','rastrojo','regaliz','rita','rong','samovar','sauce','shishi','sibila','sira','sopo','susto','syrra','tao','tenaza','tino','tintero','tizne','tola','truco','trufo','tundra','umbra','vendo','vespero','vinilo','yaya','yoru','zahra','zeta','rumi']);
const D = new Map(), VA = new Map();
/** Ficha viva de un personaje: g malla de detalle, l malla ligera (se rellenan según se piden) */
export const nuevo = (id) => D.get(id);
/** Nombre de la ficha según la ropa: 4 en adelante son trajes completos con su propio modelo */
export const conRopa = (id, sk) => (sk > 3 ? `${id}_s${sk - 4}` : id);
/** lig: solo la malla ligera, para sitios con mucha gente. Sin lig carga las dos */
export async function cargaNuevos(ids, lig) {
  const L = [...new Set(ids.flatMap((i) => (/^gemelos/.test(i) ? [i, i.replace('gemelos', 'direte')] : [i])))].filter((i) => NUEVOS.has(i.split('_s')[0])), una = (i, l) => { const k = i + (l ? '_l' : ''); if (!VA.has(k)) VA.set(k, carga(i, l).catch((e) => { VA.delete(k); console.warn('modelo', k, e); })); return VA.get(k); };
  await Promise.all([...L.flatMap((i) => (lig ? [una(i, 1)] : [una(i, 1), una(i, 0)])), ...ids.filter((i) => JEFES.has(i)).map((i) => cargaJefe(i))]);
}
const AR = new Map(), archivo = (f) => { if (!AR.has(f)) AR.set(f, fetch(`assets/m/${f}.json`).then((r) => { if (!r.ok) throw r.status; return r.json(); }).catch((e) => { AR.delete(f); throw e; }).finally(() => setTimeout(() => AR.delete(f), 5000))); return AR.get(f); };
/** Texto de un modelo: el completo va suelto, el ligero lleva la cara y las skins van juntas de dos en dos personajes */
async function trozo(f) {
  const [id, s, q] = f.split('_'); if (!s) { const r = await archivo(f); AR.delete(f); return r; } if (s === 'l') return (await archivo(f)).m;
  return (await archivo(id === 'maximo' ? `${id}_${s}` : `sk_${[...NUEVOS].indexOf(id) >> 1}`))[id === 'maximo' ? s : `${id}_${s}`][q ? 1 : 0];
}
/** Abre un modelo empaquetado: planos de bytes con diferencias, comprimidos */
async function abre(f) {
  const s = atob(await trozo(f)), z = new Uint8Array(s.length); for (let i = 0; i < z.length; i++) z[i] = s.charCodeAt(i);
  const b = new Uint8Array(await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer()), hl = b[0] | b[1] << 8 | b[2] << 16, H = JSON.parse(new TextDecoder().decode(b.subarray(4, 4 + hl))); let o = 4 + hl; const n = H.v, m = H.t * 3;
  const ix = n > 65535 ? new Uint32Array(m) : new Uint16Array(m); for (let i = 0, mx = 0; i < m; i++) { const v = mx - (b[o + i] | b[o + m + i] << 8); ix[i] = v; if (v === mx) mx++; } o += m * 2;
  const c16 = (w) => { const a = new Int16Array(n * w); for (let k = 0; k < w; k++) { let q = 0; for (let i = 0; i < n; i++) { const d = b[o + i] | b[o + n + i] << 8; q += (d >>> 1) ^ -(d & 1); a[i * w + k] = q; q = a[i * w + k]; } o += n * 2; } return a; }, c8 = (w, T = Uint8Array) => { const a = new T(n * w); for (let k = 0; k < w; k++) { let q = 0; for (let i = 0; i < n; i++) { q = (q + b[o + i]) & 255; a[i * w + k] = q; } o += n; } return a; };
  const g = new THREE.BufferGeometry(), A = (q, a, k) => g.setAttribute(q, new THREE.BufferAttribute(a, k)), P = c16(3), F = H.rest ? c16(2) : null, O = c8(2, Int8Array), C = c8(3), K = c8(4), S = c8(2), W = c8(1), p = new Float32Array(n * 3), af = new Float32Array(n * 2).fill(-1), nr = new Float32Array(n * 3), ac = new Float32Array(n * 3), ak = new Float32Array(n * 4), si = new Uint16Array(n * 4), sw = new Float32Array(n * 4);
  for (let i = 0; i < n; i++) {
    let x = O[i * 2] / 127, y = O[i * 2 + 1] / 127; const z = 1 - Math.abs(x) - Math.abs(y); if (z < 0) { const u = (1 - Math.abs(y)) * (x >= 0 ? 1 : -1); y = (1 - Math.abs(x)) * (y >= 0 ? 1 : -1); x = u; } const l = Math.hypot(x, y, z) || 1; nr[i * 3] = x / l; nr[i * 3 + 1] = y / l; nr[i * 3 + 2] = z / l;
    for (let k = 0; k < 3; k++) { p[i * 3 + k] = P[i * 3 + k] / H.e; ac[i * 3 + k] = C[i * 3 + k] / 255; } if (F) { af[i * 2] = F[i * 2] / 20000; af[i * 2 + 1] = F[i * 2 + 1] / 20000; } ak[i * 4] = K[i * 4]; ak[i * 4 + 1] = K[i * 4 + 1]; ak[i * 4 + 2] = K[i * 4 + 2] / 255; ak[i * 4 + 3] = K[i * 4 + 3] / 255;
    si[i * 4] = S[i * 2]; si[i * 4 + 1] = S[i * 2 + 1]; sw[i * 4] = W[i] / 255; sw[i * 4 + 1] = 1 - sw[i * 4];
  }
  A('position', p, 3); A('aF', af, 2); A('normal', nr, 3); A('aC', ac, 3); A('aK', ak, 4); A('skinIndex', si, 4); A('skinWeight', sw, 4); g.setIndex(new THREE.BufferAttribute(ix, 1)); return { g, H };
}
async function carga(id, lig) {
  const [{ g, H }, t] = await Promise.all([abre(id + (lig ? '_l' : '')), cara(id.split('_s')[0])]); let E = D.get(id);
  if (!E) { const rest = {}; for (const k in H.rest) rest[k] = new THREE.Matrix4().fromArray(H.rest[k]); for (const q of H.telas) for (let i = 0; i < q.pts.length - 1; i++) rest[q.n + i] = new THREE.Matrix4().makeTranslation(...q.pts[i]); E = { id, g: null, l: null, O: { ...H.O, ...(H.tr ? { tx: H.tr.tx, tz: H.tr.tz, mu: H.tr.m } : {}) }, rest, face: t, telas: H.telas, extra: H.extra, strands: [], real: true, cu: H.cuello, gestos: H.gestos && Object.keys(H.gestos).length ? H.gestos : null }; D.set(id, E); }
  E[lig ? 'l' : 'g'] = g;
}
const CR = new Map(), cara = (id) => { if (!CR.has(id)) CR.set(id, new Promise((ok, no) => { const m = new Image(); m.onload = () => { const c = document.createElement('canvas'); c.width = m.width; c.height = m.height; c.getContext('2d').drawImage(m, 0, 0); const t = new THREE.CanvasTexture(c); t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.premultiplyAlpha = true; t.anisotropy = 4; ok(t); }; m.onerror = no; archivo(id + '_l').then((r) => { m.src = 'data:image/webp;base64,' + r.c; }, no); })); return CR.get(id); };

/** Jefes: la malla llega hecha y repartida entre los huesos de su esqueleto propio (posición, normal, color, clase y dos pesos) */
export const JEFES = new Set(['dragon', 'leviatan', 'vendaval', 'penon', 'ojo', 'mamut', 'duna']); const DJ = new Map();
export const jefeHecho = (id) => DJ.get(id);
export async function cargaJefe(id) {
  if (DJ.has(id)) return; const { g, H } = await abre(id); g.computeBoundingSphere(); DJ.set(id, { g, h: H.h, i: Object.fromEntries(H.n.map((k, i) => [k, i])), ex: H.ex });
}
