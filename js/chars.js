// Monta cada personaje: lo esculpe a partir de su ficha (data/cast.js), le pinta el rostro y le pone esqueleto, telas y sombra.
import * as THREE from 'three';
import { ligera } from './lod.js';
import { loadMoves } from './mocap.js';
import { Sculpt, BONES, drawFace, frame } from './sculpt.js';
import { charMat, shadowMat } from './px.js';
import { Strand } from './strand.js';
import { CAST } from './data/cast.js';
import { LOOK } from './data/estilo.js';
import { ROSTRO } from './data/rostros.js';
import { paintFace } from './rostro.js';
import { COATS } from './data/rackets.js';
import { dye } from './racket.js';
import { nuevo, cargaNuevos, conRopa } from './nuevos.js';
export { conRopa };
import { Telas } from './telas.js';
export { frame };
const MODEL = new Map();
/** Ficha del personaje. Los vecinos de la calle se esculpen aquí a partir de data/aldea.js */
export function model(id) {
  let m = MODEL.get(id); if (m) return m; if ((m = nuevo(id))) { m.stance = (LOOK[id] || {}).stance || {}; MODEL.set(id, m); return m; }
  const L = CAST[id], R = ROSTRO[id], b = new Sculpt({ ...L.body, ...(R ? { cara: R.h } : {}) }); L.make(b, L); m = { g: b.geometry(), O: b.O, rest: b.rest, strands: b.strands, stance: {}, face: R ? paintFace({ iris: L.face.iris, brow: L.face.brow, white: L.face.white, skin: b.p.sk, ...R.f }) : drawFace(L.face) }; MODEL.set(id, m); return m;
}
/** lig: con la malla ligera basta (plaza, calles, público) */
export async function loadChars(ids, lig) { await Promise.all([loadMoves(), cargaNuevos(ids, lig)]); for (const id of new Set(ids)) { if (/_s\d/.test(id)) continue; model(id); if (id === 'gemelos') model('direte'); } }
/** Trajes: 1 giro de color, 2 noche, 3 oro. La piel, el pelo y lo que brilla no cambian */
const HSL = {}, TC = new THREE.Color(), RAMP = [null, null, COATS.noche, COATS.oro];
const turn = (c, v) => { c.getHSL(HSL); return c.setHSL((HSL.h + .42) % 1, HSL.s, HSL.l); };
const paint = (h, v) => { TC.set(h); if (v === 1) return '#' + turn(TC, v).getHexString(); const L = Math.min(.999, (TC.r * .35 + TC.g * .5 + TC.b * .15) * 1.04) * 5; return RAMP[v][Math.floor(L)]; };
function suit(D, v) { D.v = D.v || {}; if (D.v[v]) return D.v[v]; const g = new THREE.BufferGeometry(); for (const k in D.g.attributes) g.setAttribute(k, k === 'aC' ? D.g.attributes.aC.clone() : D.g.attributes[k]); g.setIndex(D.g.index); const skip = (k, i) => k === 1 || k === 3 || k === 4 || k === 6 || g.attributes.aF.array[i * 2] >= 0; if (v === 1) { const c = g.attributes.aC.array, K = g.attributes.aK.array; for (let i = 0; i < c.length / 3; i++) if (!skip(K[i * 4 + 1], i)) { TC.setRGB(c[i * 3], c[i * 3 + 1], c[i * 3 + 2]); turn(TC); c[i * 3] = TC.r; c[i * 3 + 1] = TC.g; c[i * 3 + 2] = TC.b; } } else dye(g, RAMP[v], skip); return D.v[v] = { g, strands: D.strands.map((s) => (s.bone === 'head' ? s : { ...s, col: paint(s.col, v), ...(s.tip ? { tip: paint(s.tip, v) } : {}), ...(s.edge ? { edge: paint(s.edge, v) } : {}) })) }; }
/** Malla de un personaje con tinte (1 a 3). Las skins (4 en adelante) son modelos propios */
const VEST = new WeakMap();
function vestida(id, g, v) {
  let M = VEST.get(g); if (!M) VEST.set(g, M = {}); if (M[v]) return M[v]; return M[v] = suit({ g, strands: [], v: {} }, v).g;
}
export function buildCharacter(p, skin = 0) {
  const ro = skin > 3 && nuevo(conRopa(p.id, skin)); if (ro) { ro.stance = (LOOK[p.id] || {}).stance || {}; skin = 0; } const D = ro || model(p.id), geo = D.real ? (q) => { const b = q ? D.l || D.g : D.g || D.l; return skin && skin < 4 ? vestida(D.id, b, skin) : b; } : null, g0 = geo ? geo(1) : D.g, ex = { value: 0 }, mat = charMat({ face: D.face, ex, side: THREE.DoubleSide }), ms = charMat({ skinned: false, side: THREE.DoubleSide }), sh = shadowMat(true), ss = shadowMat(false), G = new THREE.Group(), bones = {}, HU = D.extra ? [...BONES, ...D.extra] : BONES, list = HU.map((n) => { const b = new THREE.Bone(); b.matrixAutoUpdate = false; G.add(b); bones[n] = b; return b; }), skel = new THREE.Skeleton(list, HU.map((n) => D.rest[n].clone().invert()));
  const meshes = [mat, sh].map((m, i) => { const s = new THREE.SkinnedMesh(i ? ligera(g0, .045, true) : g0, m); s.bind(skel, new THREE.Matrix4()); s.frustumCulled = false; s.renderOrder = i ? -1 : 0; G.add(s); return s; });
  return { g: g0, geo, group: G, bones, sk: skel, meshes, mats: [mat, ms, sh, ss], tint: [mat.uniforms, ms.uniforms], obj: ms, shade: ss, O: D.O, rest: D.rest, stance: D.stance, expr: ex, real: !!D.real, cu: D.cu ? D.cu.map((v) => new THREE.Vector3(...v)) : null, gestos: D.gestos || null, telas: D.telas ? new Telas(D) : null, strands: D.strands.map((s) => ({ bone: s.bone, s: new Strand(s, G, ms, ss) })), hand: 1 };
}
