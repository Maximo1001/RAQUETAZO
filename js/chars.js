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
import { SKINS, viste, prueba } from './data/skins.js';
export { frame };
const MODEL = new Map();
/** Esculpe el personaje una sola vez y lo guarda */
export function model(id, sk = 0) { const key = sk ? id + '#' + sk : id; let m = MODEL.get(key); if (!m) { const L = CAST[id], E = LOOK[id] || {}, R = ROSTRO[id], b = new Sculpt({ ...L.body, ...E.body, ...(R ? { cara: R.h } : {}) }); const kid = id === 'direte' ? 'gemelos' : id, pz = sk && sk < 77 ? prueba(b, kid, sk - 4) : null; b.sinCorona = sk === 77; (E.make || L.make)(b, L); if (E.add) E.add(b); if (sk && sk < 77) viste(b, SKINS[kid][sk - 4], kid, sk - 4, pz, !!R); m = { g: b.geometry(), O: b.O, rest: b.rest, strands: b.strands, stance: E.stance || {}, face: R ? paintFace({ iris: (E.face || {}).iris || L.face.iris, iris2: (E.face || {}).iris2, brow: L.face.brow, white: L.face.white, skin: b.p.sk, ...R.f }) : drawFace({ ...L.face, ...E.face }) }; MODEL.set(key, m); } return m; }
export async function loadChars(ids) { await loadMoves(); for (const id of new Set(ids)) { model(id); if (id === 'gemelos') model('direte'); } }
export const charReady = (id) => MODEL.has(id);
/** Trajes: 1 giro de color, 2 noche, 3 oro. La piel, el pelo y lo que brilla no cambian */
const HSL = {}, TC = new THREE.Color(), RAMP = [null, null, COATS.noche, COATS.oro];
const turn = (c, v) => { c.getHSL(HSL); return c.setHSL((HSL.h + .42) % 1, HSL.s, HSL.l); };
const paint = (h, v) => { TC.set(h); if (v === 1) return '#' + turn(TC, v).getHexString(); const L = Math.min(.999, (TC.r * .35 + TC.g * .5 + TC.b * .15) * 1.04) * 5; return RAMP[v][Math.floor(L)]; };
function suit(D, v) { D.v = D.v || {}; if (D.v[v]) return D.v[v]; const g = new THREE.BufferGeometry(); for (const k in D.g.attributes) g.setAttribute(k, k === 'aC' ? D.g.attributes.aC.clone() : D.g.attributes[k]); g.setIndex(D.g.index); const skip = (k, i) => k === 1 || k === 3 || k === 4 || g.attributes.aF.array[i * 2] >= 0; if (v === 1) { const c = g.attributes.aC.array, K = g.attributes.aK.array; for (let i = 0; i < c.length / 3; i++) if (!skip(K[i * 4 + 1], i)) { TC.setRGB(c[i * 3], c[i * 3 + 1], c[i * 3 + 2]); turn(TC); c[i * 3] = TC.r; c[i * 3 + 1] = TC.g; c[i * 3 + 2] = TC.b; } } else dye(g, RAMP[v], skip); return D.v[v] = { g, strands: D.strands.map((s) => (s.bone === 'head' ? s : { ...s, col: paint(s.col, v), ...(s.tip ? { tip: paint(s.tip, v) } : {}), ...(s.edge ? { edge: paint(s.edge, v) } : {}) })) }; }
export function buildCharacter(p, skin = 0) {
  if (skin > 3 && skin < 77 && !SKINS[p.id === 'direte' ? 'gemelos' : p.id]) skin = 0; const D0 = model(p.id, skin > 3 ? skin : 0), D = skin && skin < 4 ? { ...D0, ...suit(D0, skin) } : D0, ex = { value: 0 }, mat = charMat({ face: D.face, ex, side: THREE.DoubleSide }), ms = charMat({ skinned: false, side: THREE.DoubleSide }), sh = shadowMat(true), ss = shadowMat(false), G = new THREE.Group(), bones = {}, list = BONES.map((n) => { const b = new THREE.Bone(); b.matrixAutoUpdate = false; G.add(b); bones[n] = b; return b; }), skel = new THREE.Skeleton(list, BONES.map((n) => D.rest[n].clone().invert()));
  const meshes = [mat, sh].map((m, i) => { const s = new THREE.SkinnedMesh(i ? ligera(D.g, .045, true) : D.g, m); s.bind(skel, new THREE.Matrix4()); s.frustumCulled = false; s.renderOrder = i ? -1 : 0; G.add(s); return s; });
  return { g: D.g, group: G, bones, sk: skel, meshes, mats: [mat, ms, sh, ss], tint: [mat.uniforms, ms.uniforms], obj: ms, shade: ss, O: D.O, rest: D.rest, stance: D.stance, expr: ex, strands: D.strands.map((s) => ({ bone: s.bone, s: new Strand(s, G, ms, ss) })), hand: 1 };
}
