// Los caminos del mundo: qué zona toca con cuál, las puertas que las unen, las visitas del día y la Vuelta al mundo a pie.
import * as THREE from 'three';
import { Build } from './court.js';
import { LIT } from './px.js';
import { rng } from './sculpt.js';
import { PLAYERS, playerById } from './data/players.js';
import { K as KF } from './fx.js';
import { ORDEN, lado, TRAMO, calzada } from './sendas.js';
const PI = Math.PI, p = 'pelvis';
/** Atajos: puertas al sur que llevan de un salto a la otra punta del mundo */
const ATAJO = { '': ['ciudad', 'bosque'], ciudad: [''], bosque: [''], castillo: [''], planeta: [''] };
const NOM = { '': 'La Plaza', playa: 'Playa Kahiko', marina: 'Bajamar', bosque: 'Bosque Farol', castillo: 'Castillo Sustón', feria: 'Feria Medialuna', ciudad: 'Distrito 88', planeta: 'Planeta Trupo', volcan: 'Cráter de Fragua', piramides: 'Valle de los Faraones' }, COL = { '': '#ffd978', playa: '#2fb0c0', marina: '#4fe0e8', bosque: '#6af0b8', castillo: '#a8f0c0', feria: '#ff7ab0', ciudad: '#ff3ca0', planeta: '#5af0c0', volcan: '#ff7a2a', piramides: '#ffc868' };
/** Dibujo de cada puerta: material de los postes y del arco */
const EST = { '': ['#e8d0b0', '#ae3344'], playa: ['#a8704c', '#f0cc90'], marina: ['#c8a878', '#ff8c84'], bosque: ['#5a3c34', '#e86aa0'], castillo: ['#6a7088', '#3e4660'], feria: ['#d8433c', '#ffd978'], ciudad: ['#33334a', '#4ce0e8'], planeta: ['#7a3a78', '#5af0c0'], volcan: ['#4a3a48', '#ff5a1e'], piramides: ['#dca670', '#2c4ca0'] };
const CACHE = {};
/** Puertas de una zona: a los lados sigue el camino a pie; al sur, los atajos. La posición se decide al construirla */
export const puertasDe = (id) => ORDEN.indexOf(id || '') < 0 ? [] : CACHE[id] || (CACHE[id] = [[lado(id, -1), -1, 0], [lado(id, 1), 1, 0], ...(ATAJO[id] || []).map((a, i, L) => [a, L.length > 1 ? i - .5 : .35, 1])].map(([a, dx, dz]) => ({ id: 'puerta', ic: 'viaje', a, dx, dz, pie: !dz, t: NOM[a], n: dz ? 'Atajo' : 'Camino a pie', x: 0, z: 0, bx: 0, bz: 0, y: 4.6, k: 1 })));
const libre = (S, x, z, m) => { const [a, b] = S.block(x, z, .5); return Math.hypot(a - x, b - z) < .06 && !m.some((q) => Math.hypot(q[0] - x, q[1] - z) < q[2]); };
/** Busca sitio para cada puerta y anota los tramos de camino */
export function elige(S) {
  const id = S.zo ? S.zo.id : '', L = puertasDe(id), evita = [...S.zones.map((z) => [z.x, z.z, 3.4]), ...(S.zo ? [] : S.seats.map((q) => [q[0], q[2], 1.2])), ...S.pts.map((q) => [q.x, q.z, 2.4]), ...(S.zo ? S.zo.npcs.map((n) => [n[1], n[2], 2]) : [])]; S.zones = [...S.zones, ...L]; S.sen = [];
  for (const g of L) {
    let mejor = null; const lat = !g.dz, C0 = S.zo ? S.zo.start[1] - 5.5 : 12, via = S.zones.find((q) => q.id === 'viajar'); for (let i = 0; i < 60; i++) {
      const s = (i % 2 ? 1 : -1) * Math.ceil(i / 2) * .5, q = lat ? C0 + s : (S.zo ? via.x : 0) + g.dx * 20 + s; if (lat && (q > C0 + 6.5 || q < C0 - 11)) continue;
      // Desde dentro hacia fuera hasta que se acaba el suelo
      let x = lat ? (S.zo ? 0 : g.dx * 50) : q, z = lat ? q : (S.zo ? via.z - 4 : 12); const dentro = (u, v) => { const [e, f] = S.dentro(u, v); return Math.hypot(e - u, f - v) < .02; }; if (!dentro(x, z)) continue; let n = 0; while (n++ < 260 && dentro(x + (lat ? g.dx * .25 : 0), z + (lat ? 0 : .25))) { if (lat) x += g.dx * .25; else z += .25; }
      const ix = lat ? -g.dx : 0, iz = lat ? 0 : -1, k = [.3, 1.4, 2.6, 3.8].filter((d) => libre(S, x + ix * d, z + iz * d, evita)).length + (lat ? Math.min(2, Math.abs(x) / 20) : 0) - Math.abs(s) * .02 - (S.shd.some((q) => q[4] > 1.6 && Math.abs(q[0] - x) < q[2] + 2 && q[1] + q[3] > z - 1 && q[1] - q[3] < z + 2 + q[4] * .75) ? 1.6 : 0); if (!mejor || k > mejor.k + .2) mejor = { k, x, z }; }
    const { x, z } = mejor || { x: 0, z: 0 }, ox = lat ? Math.sign(g.dx) : 0, oz = lat ? 0 : 1; g.x = x - ox * .3; g.z = z - oz * .3; g.ox = ox; g.oz = oz; g.f = lat ? ox * PI / 2 : 0; g.bx = g.x + ox * 1.2; g.bz = g.z + oz; g.ex = g.x + ox * .9; g.ez = g.z + (lat ? -.6 : .4); evita.push([g.x, g.z, 4]);
    if (lat) S.sen.push({ ox, x, z, bX: x + ox * TRAMO, a: g.a, g });
  }
  S.ar = S.sen.map((s) => [Math.min(s.x - s.ox * 1.6, s.bX + s.ox * 2.5), Math.max(s.x - s.ox * 1.6, s.bX + s.ox * 2.5), s.z - 1.2, s.z + 1.2]);
}
/** Levanta las puertas y los caminos ya elegidos */
export function puertas(S, img) {
  const id = S.zo ? S.zo.id : '', b = new Build(), cartel = []; if (!S.sen) elige(S);
  for (const g of puertasDe(id)) { const lat = !g.dz, ox = g.ox, oz = g.oz, x = g.x + ox * .3, z = g.z + oz * .3;
    // Arco (o postes bajos si queda delante de la cámara), camino que sale y cartel pintado con el destino
    const [A, B] = EST[g.a], c = COL[g.a], of = .9, X = x + ox * of, Z = z + oz * .9, w = 1.55, alto = lat ? 3.5 : 1.3; for (const s of [-1, 1]) { const px = X + (lat ? 0 : s * w), pz = Z + (lat ? s * w : 0); b.bx(px, .18, pz, .78, .36, .78, B); b.lathe(p, [px, .3, pz], [[0, .27], [alto * .5, .21], [alto - .4, .25], [alto - .3, .33], [alto - .15, .33]], A, { sides: 8 }); b.ell(p, [px, alto + .12, pz], [.24, .26, .24], c, { k: 4, sides: 9, n: 6 }); S.col.push([px, pz, .32]); }
    if (lat) { b.tube(p, [[X, alto - .1, Z - w], [X, alto + .85, Z - w * .5], [X, alto + 1.05, Z], [X, alto + .85, Z + w * .5], [X, alto - .1, Z + w]], [.17, .20, .24, .20, .17], B, { sides: 9, n: 16 }); b.ell(p, [X - ox * .05, alto + 1.05, Z], [.30, .34, .30], c, { k: 4, sides: 9, n: 6 }); }
    if (lat) calzada(S, b, S.sen.find((s) => s.g === g), c); else for (let i = 0; i < 6; i++) { const d = i * .92 + .1, k = 1 - i * .06; b.bx(x, .03 + i * .004, z + oz * d, 2.5 * k, .07, .82, i % 2 ? c : '#fff0cf'); }
    cartel.push([X + ox * (lat ? (of < 0 ? -.9 : 1.5) : 0), Z + oz * 1.4, lat ? 1 : 0, g.a]);
  }
  const m = b.mesh(S.wm); m.frustumCulled = false; S.own_(m.geometry); S.g.add(m);
  for (const [x, z, lat, a] of cartel) { if (!lat) continue; const t = S.own_(new THREE.Texture()); t.magFilter = THREE.NearestFilter; t.minFilter = THREE.LinearFilter; t.generateMipmaps = false; const i = new Image(); i.onload = () => { t.image = i; t.needsUpdate = true; }; i.src = img(a || 'plaza'); const o = S.add(new THREE.PlaneGeometry(4.4, 2.7), new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { ...LIT, tA: { value: t }, c: { value: new THREE.Color(COL[a]) } }, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform sampler2D tA;uniform vec3 c;varying vec2 u;void main(){vec2 q=min(u,1.-u)*vec2(4.4,2.7);float e=min(q.x,q.y);vec3 o=e<.09?vec3(.08,.07,.16):e<.20?c:texture2D(tA,.04+u*.92).rgb*1.06;gl_FragColor=vec4(o,7./255.);}' }), x, 2.0, z - 1.5); o.rotation.set(-.42, 0, 0); }
}
/** Personajes fijos nuevos de cada zona y dos visitas que cambian cada día */
const FIJOS = { playa: ['tenaza'], marina: ['tenaza'], ciudad: ['rumi', 'vinilo', 'yoru'], feria: ['candado', 'mutis', 'currito', 'racano'], castillo: ['finada', 'bigotes', 'forte', 'morrok'], bosque: ['trufo', 'melisa', 'baobab', 'ilmara'], piramides: ['espina', 'menguante'], planeta: ['polo'], volcan: ['shishi', 'cardo'] };
export function gentesDe(Z, me) {
  if (Z.hist) return [];
  const d = new Date(), D = d.getFullYear() * 400 + d.getMonth() * 32 + d.getDate(), R = rng(D * 13 + Z.id.length * 97 + Z.id.charCodeAt(1)), hay = new Set([me, ...Z.npcs.map((q) => q[0])]), out = []; for (const id of FIJOS[Z.id] || []) if (!hay.has(id)) { out.push(id); hay.add(id); } const L = PLAYERS.filter((q) => !hay.has(q.id)); for (let i = 0; i < 2 && L.length; i++) out.push(L.splice(Math.floor(R() * L.length), 1)[0].id); return out;
}
/** Sitio libre para cada uno, siempre el mismo durante el día */
export function sitios(S, ids) {
  const R = rng(ids.join('').length * 31 + S.zo.seed), a = S.zo.area[0], caja = a.length === 3 ? [a[0] - a[2] * .7, a[0] + a[2] * .7, a[1] - a[2] * .7, a[1] + a[2] * .7] : a, ev = [...S.zones.map((z) => [z.x, z.z, 3.2]), ...S.pts.map((q) => [q.x, q.z, 2]), ...S.zo.npcs.map((n) => [n[1], n[2], 2.6])]; if (S.zo.sup) ev.push([S.zo.sup.c[0], S.zo.sup.c[1], S.zo.sup.c[2] + .5]); if (S.zo.sim) ev.push([S.zo.sim.c[0], S.zo.sim.c[1], 4.6]);
  return ids.map((id) => { let x = 0, z = 0; for (let i = 0; i < 90; i++) { x = caja[0] + 1.5 + R() * (caja[1] - caja[0] - 3); z = caja[2] + 1.5 + R() * (caja[3] - caja[2] - 3); if (libre(S, x, z, ev)) break; } ev.push([x, z, 2.6]); return [id, x, z, R() * 6.28, { w: 1 }]; });
}
/** Coloca a quien llega junto a la puerta por la que ha entrado, mirando hacia dentro */
export function llega(S, desde) { const g = S.zones.find((q) => q.id === 'puerta' && q.a === desde); if (!g) return; const P = S.pos; [P.x, P.z] = S.block(g.x - g.ox * 2.3, g.z - g.oz * 2.3); P.vx = P.vz = 0; P.face = g.ox ? g.ox * PI / 2 : 0; if (S.me) { S.me.s.x = P.x; S.me.s.z = P.z; S.me.s.face = P.face; } S.goal = null; S.cut = true; }
/** Puerta que se está cruzando ahora mismo, o null */
export const cruce = (S) => { const P = S.pos; if (S.mode !== 'walk' || S.jg || S.hu) return null; for (const g of S.zones) if (g.id === 'puerta' && !g.pie && Math.hypot(P.x - g.x, P.z - g.z) < 1.15 && P.vx * g.ox + P.vz * g.oz > .4 - (S.goal ? .3 : 0)) return g; return null; };
/** Chispas del color del destino que se van por el camino */
export function aliento(S, dt) { for (const g of S.zones) { if (g.id !== 'puerta' || Math.hypot(g.x - S.pos.x, g.z - S.pos.z) > 15 || Math.random() > dt * 9) continue; const c = g.c3 || (g.c3 = new THREE.Color(COL[g.a])), a = (Math.random() - .5) * 2.4; S.F.put(KF.astro, g.x + g.ox * .4 + (g.ox ? 0 : a), .2 + Math.random() * 2.2, g.z + g.oz * .4 + (g.ox ? a : 0), g.ox * 1.8, .3, g.oz * 1.8, .15, 1.1, [c.r, c.g, c.b], 0, 0, .4); } }
export const nombreZ = (id) => NOM[id], colorZ = (id) => COL[id];
/** Mapa: posición de cada zona en tanto por ciento y caminos */
export const PLANO = Object.fromEntries(ORDEN.map((z, i) => [z, i < 5 ? [10.5 + i * 19.75, 26] : [89.5 - (i - 5) * 19.75, 76]]));
export const CAMINOS = ORDEN.map((z) => [z, lado(z, 1)]);
export const VUELTA = { ruta: [...ORDEN.slice(1), ''], med: [112, 135, 170] };
