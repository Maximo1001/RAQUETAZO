// Animaciones de efectos dibujadas en píxeles (assets/fx.png) y puestas en pista con los colores de cada personaje. Todas salen en un solo dibujado.
import * as THREE from 'three';
import { image } from './court.js';
import { ULTI } from './data/ultis.js';
import { PODER, PODER_EL } from './data/poderes.js';
import { EL, K } from './fx.js';
export const HOJA = ['estallido', 'llamarada', 'corona', 'ola', 'cristales', 'roca', 'torbellino', 'rayo', 'nova', 'circulo', 'hojas', 'humo', 'tajo', 'garras', 'mordisco', 'flor', 'tinta', 'arena', 'burbujas', 'confeti', 'plumas', 'grietas', 'portal', 'chispazo', 'geiser', 'notas', 'engranes', 'telar', 'lunas', 'monedas', 'naipes', 'puno', 'espadas', 'soles', 'zarzas', 'tentaculos', 'miel', 'esferas', 'foto', 'fallo', 'corazones', 'pergamino', 'espectro'];
const IX = Object.fromEntries(HOJA.map((n, i) => [n, i])), COLS = 24, FILAS = 22;
/** Cómo se planta cada una: P de pie en el suelo, C centrada mirando a cámara, S tumbada en el suelo. Ancho y alto de serie */
const MODO = { circulo: 'S', grietas: 'S', telar: 'C', llamarada: 'P', corona: 'P', ola: 'P', cristales: 'P', roca: 'P', torbellino: 'P', rayo: 'P', geiser: 'P', arena: 'P', burbujas: 'P', confeti: 'P', zarzas: 'P', tentaculos: 'P', miel: 'P', monedas: 'P', corazones: 'P', pergamino: 'P', espectro: 'P', hojas: 'P' };
const ALTO = { rayo: 1.9, geiser: 1.9, torbellino: 1.25, llamarada: 1.35, cristales: 1.15, ola: .95, tentaculos: 1.2, zarzas: 1.1 }, VIDA = { estallido: .55, chispazo: .42, puno: .5, tajo: .42, garras: .45, rayo: .5, grietas: 1.1, circulo: 1.1, portal: 1.0, telar: .9, tentaculos: 1.0, zarzas: 1.0, espectro: 1.0, lunas: .85, soles: .8, esferas: .95, foto: .7, cristales: .85, mordisco: .6 };
const R = Math.random, TAU = Math.PI * 2, C = new THREE.Color(), hex = (h) => { C.set(h); return [C.r, C.g, C.b]; }, mix = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k), lum = (c) => c[0] * .3 + c[1] * .59 + c[2] * .11, NOCHE = [.035, .02, .09], LUZ = [1, .98, .92];
const PAL = new Map();
/** Cuatro tonos a partir de tres colores: sombra, los dos vivos y la luz */
export function tonos(c, viva) { const k = c.join() + viva; let p = PAL.get(k); if (!p) { const L = c.map(hex).sort((x, y) => lum(x) - lum(y)), v = viva ? hex(viva) : L[1], es = (q) => Math.abs(q[0] - v[0]) + Math.abs(q[1] - v[1]) + Math.abs(q[2] - v[2]) < .01, hi = L[2]; PAL.set(k, p = es(hi) ? [mix(L[0], NOCHE, .55), lum(L[1]) < .02 ? mix(hi, NOCHE, .45) : L[1], hi, mix(hi, LUZ, .75)] : [mix(L[0], NOCHE, es(L[0]) ? .65 : .5), v, mix(v, hi, .55), mix(hi, LUZ, .7)]); } return p; }
export class Anims {
  constructor(scene, n = 96) {
    this.n = n; this.i = 0; this.t = 0; this.until = 0; const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, 0, 0, 1, 0, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.instanceCount = n; this.b = {};
    for (const [k, s] of [['aP', 4], ['aS', 4], ['aM', 4], ['c1', 3], ['c2', 3], ['c3', 3], ['c4', 3], ['aV', 3]]) { const a = new THREE.InstancedBufferAttribute(new Float32Array(n * s), s); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, a); this.b[k] = a; } this.b.aP.array.fill(-99);
    this.tx = { value: null }; image('assets/fx.png').then((im) => { const t = new THREE.Texture(im); t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; t.flipY = false; t.colorSpace = THREE.NoColorSpace; t.needsUpdate = true; this.tx.value = t; }).catch(() => {});
    const m = this.m = new THREE.ShaderMaterial({ depthWrite: false, side: THREE.DoubleSide, uniforms: { uT: { value: 0 }, tx: this.tx }, vertexShader: `attribute vec4 aP,aS,aM;attribute vec3 c1,c2,c3,c4,aV;uniform float uT;varying vec2 q;varying vec3 a1,a2,a3,a4;
      void main(){float t=uT-aP.w,a=t/aS.z;if(a<0.||a>=1.){gl_Position=vec4(2.,2.,2.,1.);return;}a1=c1;a2=c2;a3=c3;a4=c4;
      float f=floor(a*12.),r=aM.x,x=(position.x*aM.y+1.)*.5;q=vec2((mod(floor(r/${FILAS}.),2.)*12.+f+mix(.004,.996,x))/${COLS}.,(mod(r,${FILAS}.)+mix(.996,.004,position.y))/${FILAS}.);
      vec3 p=aP.xyz+aV*t;float W=aS.x,H=aS.y,s=sin(aM.w),c=cos(aM.w);
      if(aM.z>1.5){vec2 o=vec2(position.x,position.y*2.-1.);p.xz+=vec2(c*o.x-s*o.y,s*o.x+c*o.y)*W;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);return;}
      vec4 v=viewMatrix*vec4(p,1.);if(aM.z<.5){v=viewMatrix*vec4(p.x,p.y+position.y*H,p.z,1.);v.x+=position.x*W*.5;v.y+=position.y*H*.22;}else{vec2 o=vec2(position.x*W,(position.y*2.-1.)*H)*.5;v.xy+=vec2(c*o.x-s*o.y,s*o.x+c*o.y);v.z+=.25;}gl_Position=projectionMatrix*v;}`,
      fragmentShader: `uniform sampler2D tx;varying vec2 q;varying vec3 a1,a2,a3,a4;void main(){float k=texture2D(tx,q).r*4.25;if(k<.5)discard;gl_FragColor=vec4(k<1.5?a1:k<2.5?a2:k<3.5?a3:a4,4./255.);}` });
    this.o = new THREE.Mesh(g, m); this.o.frustumCulled = false; this.o.renderOrder = 8; this.o.visible = false; scene.add(this.o);
  }
  /** Nace una animación. w: ancho en metros; o: { h alto, T vida, r giro, wait espera, v velocidad, flip, modo } */
  put(tipo, x, y, z, w, col, o = {}) {
    const r = IX[tipo]; if (r === undefined || !this.tx.value) return; const M = { P: 0, C: 1, S: 2 }[o.modo || MODO[tipo] || 'C'];
    if (this.ojos) { const d = Math.hypot(x - this.ojos.x, z - this.ojos.z); if (d < 3.4 && M < 2) { if (d < 1.6) return; w *= .45; } }
    const i = this.i++ % this.n, B = this.b, T = o.T || VIDA[tipo] || .7, wait = o.wait || 0; B.aP.array.set([x, M === 0 ? y : M === 2 ? .022 + (i % 8) * .0015 : y, z, this.t + wait], i * 4); B.aS.array.set([w, o.h || w * (M ? 1 : ALTO[tipo] || 1), T, 0], i * 4); B.aM.array.set([r, o.flip ?? (R() < .5 ? -1 : 1), M, o.r || 0], i * 4); B.aV.array.set(o.v || [0, 0, 0], i * 3);
    for (let k = 0; k < 4; k++) B['c' + (k + 1)].array.set(col[k], i * 3); this.until = Math.max(this.until, this.t + T + wait); this.dirty = true;
  }
  step(dt) { this.t += dt; this.m.uniforms.uT.value = this.t; this.o.visible = this.t < this.until && !!this.tx.value; if (this.dirty) { for (const k in this.b) this.b[k].needsUpdate = true; this.dirty = false; } if (this.t > 600 && !this.o.visible) { this.t = 0; this.until = 0; this.b.aP.array.fill(-99); this.dirty = true; } }
  limpia() { this.until = 0; this.b.aP.array.fill(-99); this.dirty = true; }
}
/** Lo que hace cada personaje con esas animaciones */
export class Poderes {
  constructor(v) { this.v = v; this.A = new Anims(v.scene); }
  de(d) { const u = ULTI[d.id], P = PODER[d.id] || PODER_EL[d.el] || PODER_EL.cosmos, e = EL[d.el]; let c = this._c?.get(d.id); if (!c) { c = u ? tonos(u.c, u.col) : tonos(d.pal && d.pal.length > 2 ? d.pal.slice(0, 3) : [e.l, '#5a4a8a', '#ffffff'], e.l); (this._c || (this._c = new Map())).set(d.id, c); } return { P, c }; }
  par(P) { return K[P.k] ?? K.astro; }
  /** Contacto con la bola. k: 0,35 un toque … 1,5 el súper */
  golpe(d, x, y, z, k, dx, dz, fp) {
    const { P, c } = this.de(d), A = this.A; if (k < .5) return; const giro = Math.atan2(dx, Math.abs(dz)) * -.6 + (R() - .5) * .5, w = (1 + k * 1.35) * (fp ? .6 : 1);
    A.put(P.golpe, x + dx * .3, y, z + dz * .5, w, c, { modo: 'C', r: MODO[P.golpe] === 'P' ? 0 : giro, T: .30 + k * .16 });
  }
  /** Mientras carga: su energía sube desde los pies */
  carga(d, x, z) { const { P, c } = this.de(d), A = this.A; A.put(P.carga, x, 0, z - .25, MODO[P.carga] === 'S' ? 1.2 : 1.9, c, { modo: MODO[P.carga] || 'P', T: .7 }); }
  /** Bote de un golpe fuerte sin técnica */
  bote(d, x, z, k = 1) { const { P, c } = this.de(d); this.A.put(P.bote, x, MODO[P.bote] ? 0 : .5 * k, z, 1.5 * k * (MODO[P.bote] === 'S' ? .6 : 1), c); }
  /** Técnica: al soltarla y donde bota */
  suelta(d, x, z, sd) { const { P, c } = this.de(d), A = this.A; A.put('circulo', x, 0, z, 1.7, c, { T: .9 }); for (let i = 0; i < 3; i++) { const a = (i - 1) * 1.5; A.put(P.carga, x + a, .4, z + .3 + sd * .4 * Math.abs(i - 1), 1.25, c, { wait: .05 * Math.abs(i - 1), modo: MODO[P.carga] === 'S' ? 'S' : 'P', T: .75 }); } }
  cae(d, x, z, sd) { const { P, c } = this.de(d), A = this.A, S = MODO[P.tec] === 'S'; A.put(P.tec, x, S || MODO[P.tec] === 'P' ? 0 : 1.3, z, S ? 2 : 3.1, c, { T: 1 }); for (const q of [-1, 1]) A.put(P.golpe, x + q * 1.7, MODO[P.golpe] === 'P' ? 0 : .8, z - sd * .6, 1.6, c, { wait: .10 }); A.put('grietas', x, 0, z, 1.5, c, { T: 1.2 }); }
  /** Punto ganado: su emblema estalla detrás y le rodea su propia materia */
  gana(d, x, z, k = 1) {
    const { P, c } = this.de(d), A = this.A, F = this.v.F, kP = this.par(P); A.put('circulo', x, 0, z, 1.9 * k, c, { T: 1.6 }); const s0 = P.sup.find((n) => MODO[n] !== 'S') || 'nova'; A.put(s0, x, MODO[s0] === 'P' ? 0 : 1.7, z - .8, 3.4 * k, c, { wait: .15, T: 1.1 });
    for (let i = 0; i < 6; i++) { const a = i / 6 * TAU, n = i % 2 ? P.golpe : P.carga; if (MODO[n] === 'S') continue; A.put(n, x + Math.sin(a) * 1.9 * k, MODO[n] === 'P' ? 0 : 1.1, z + Math.cos(a) * 1.2 * k - .4, 1.4 * k, c, { wait: .30 + i * .07 }); }
    for (let i = 0; i < 26 * k; i++) { const a = R() * TAU, r = R() * 2.4; F.put(kP, x + Math.sin(a) * r, 3.4 + R() * 1.6, z + Math.cos(a) * r, (R() - .5) * .8, -.4, (R() - .5) * .8, .13 + R() * .10, 1.6 + R(), c[1 + i % 3], 0, 1.4, 1.4, 0, .3 + R() * .8); }
  }
  /** Rastro: cada poco, una animación suya se queda atrás */
  rastro(d, b, dt, sup) { this.rt = (this.rt || 0) + dt; if (this.rt < (sup ? .055 : .10)) return; this.rt = 0; const { P, c } = this.de(d), n = sup ? P.sup[Math.floor(R() * P.sup.length)] : P.golpe; this.A.put(n, b.x, b.y, b.z, sup ? 1.25 : .8, c, { modo: 'C', T: sup ? .42 : .34, r: MODO[n] === 'P' ? 0 : R() * 6 }); }
  /** Saque del súper: columna, sello y coro de animaciones alrededor de quien lo lanza */
  lanza(d, x, z, sd) { const { P, c } = this.de(d), A = this.A; A.put('circulo', x, 0, z, 2.6, c, { T: 1.4 }); A.put('geiser', x, 0, z - .7, 2.6, c, { h: 6.5, T: .9 }); for (let i = 0; i < 6; i++) { const a = i / 6 * TAU, n = P.sup[i % P.sup.length]; A.put(n, x + Math.sin(a) * 2.3, MODO[n] === 'P' ? 0 : 1, z + Math.cos(a) * 1.5, 1.6, c, { wait: i * .035, modo: MODO[n] === 'S' ? 'S' : undefined }); } }
  /** Bote del súper: cada personaje reparte sus animaciones con su propia colocación */
  super(d, x, z, sd, esc = 1) {
    const { P, c } = this.de(d), A = this.A, S = P.sup, F = this.v.F, kP = this.par(P), sit = (n, px, pz, w, wait, o = {}) => { const m = MODO[n]; const g = w > 4 ? 1 : 1.12 * (.85 + R() * .35); w *= g; A.put(n, px, m === 'P' ? 0 : m === 'S' ? 0 : w * .42 + (w > 4 ? 0 : R() * 1.7), pz, m === 'S' ? w * .6 : w, c, { wait, r: m || w > 4 ? 0 : (R() - .5) * .9, ...o }); };
    const e = esc; sit(S[0], x, z - sd * .2, 4.6 * e, 0, { T: 1.05 }); A.put('grietas', x, 0, z, 2.6 * e, c, { T: 1.6 });
    const f = P.forma, b = S[1] || S[0], g = S[2] || S[0], q = (n, w) => w * (n === 'geiser' || n === 'rayo' ? .8 : 1);
    if (f === 'corro') for (let r = 0; r < 2; r++) for (let i = 0; i < 5; i++) { const a = (i + r * .5) / 5 * TAU, l = (1.9 + r * 1.5) * e, n = r ? g : b; sit(n, x + Math.sin(a) * l, z + Math.cos(a) * l * .8, q(n, 2.0 - r * .3) * e, .10 + r * .14 + i * .012); }
    else if (f === 'fila') for (let i = 1; i < 8; i++) { const n = i % 2 ? b : g; sit(n, x + (i % 2 ? .5 : -.5) * e, z - sd * i * 1.25 * -1 * e, q(n, 2.6 - i * .15) * e, i * .055); sit(S[0], x, z + sd * i * 1.0 * e, 1.7 * e, i * .06); }
    else if (f === 'muralla') for (let i = -4; i <= 4; i++) { const n = i % 2 ? b : S[0]; sit(n, x + i * 1.25 * e, z + sd * .5 + Math.abs(i) * -.12 * sd, q(n, 2.9 - Math.abs(i) * .28) * e, Math.abs(i) * .05); if (i % 2 === 0) sit(g, x + i * 1.25 * e, z - sd * 1.1, 1.7 * e, .16 + Math.abs(i) * .04); }
    else if (f === 'espiral') for (let i = 0; i < 13; i++) { const a = i * .85, l = (.7 + i * .25) * e, n = i % 2 ? b : g; sit(n, x + Math.sin(a) * l, z + Math.cos(a) * l * .8, q(n, 1.5 + (i % 3) * .3) * e, i * .038); }
    else if (f === 'lluvia') for (let i = 0; i < 11; i++) { const a = i * 2.4, l = (.8 + (i % 4) * .85) * e, px = x + Math.sin(a) * l, pz = z + Math.cos(a) * l * .8, w = i * .05; for (let k = 0; k < 4; k++) F.put(K.chispa, px - 1.2, 5.5 + k * .5, pz, 7, -30, 0, .11, .18, c[2 + k % 2], 0, 0, .1, .28, w); sit(i % 3 ? b : g, px, pz, q(b, 1.9) * e, .16 + w); }
    else if (f === 'abanico') for (let r = 0; r < 3; r++) for (let i = -r - 1; i <= r + 1; i += 1) { if (r === 2 && i % 2 === 0) continue; const a = i * .42, l = (1.5 + r * 1.35) * e, n = r === 1 ? g : b; sit(n, x + Math.sin(a) * l, z + sd * Math.cos(a) * l * .8, q(n, 1.8) * e, r * .10 + Math.abs(i) * .02); }
    else if (f === 'ondas') { for (let i = 0; i < 4; i++) A.put('nova', x, .06, z, (1.6 + i * .9) * e, c, { modo: 'S', wait: i * .12, T: .7 }); for (let i = 0; i < 8; i++) { const a = i / 8 * TAU, n = i % 2 ? b : g; sit(n, x + Math.sin(a) * 2.6 * e, z + Math.cos(a) * 2.0 * e, q(n, 1.8) * e, .16 + (i % 2) * .14); } }
    else if (f === 'cruz') for (let i = 1; i < 4; i++) for (let k = 0; k < 4; k++) { const a = k * TAU / 4 + TAU / 8, n = i % 2 ? b : g; sit(n, x + Math.sin(a) * i * 1.3 * e, z + Math.cos(a) * i * 1.1 * e, q(n, 2.2 - i * .25) * e, i * .08); }
    else if (f === 'saltos') for (let i = 0; i < 5; i++) { const px = x + (i % 2 ? 1 : -1) * (.5 + i * .35) * e, pz = z + sd * i * .85 * e, w = .08 + i * .13; sit(b, px, pz, q(b, 2.4) * e, w); A.put('nova', px, .06, pz, 1.1 * e, c, { modo: 'S', wait: w, T: .5 }); if (i % 2) sit(g, px, pz, 1.7 * e, w + .06); }
    else { sit(b, x, z + sd * .3, q(b, 5.6) * e, .10, { T: 1.1 }); for (const k of [-1, 1]) { sit(g, x + k * 2.5 * e, z, q(g, 2.8) * e, .20); sit(S[0], x + k * 3.9 * e, z + sd * .5, 1.9 * e, .30); } }
    for (let i = 0; i < 30; i++) { const a = R() * TAU, v = 3 + R() * 5; F.put(kP, x, .3, z, Math.sin(a) * v, 3 + R() * 6, Math.cos(a) * v, .14 + R() * .14, .9 + R() * .7, c[1 + i % 3], 0, 9, .9, 0, R() * .12); }
  }
  // ---- Jefes: todo a lo grande ----
  /** Una marca de su ataque especial: su figura cae y la pista revienta alrededor */
  jefeCata(d, x, z, r) { const { P, c } = this.de(d), A = this.A, n = P.sup[Math.floor(R() * 3)], k = MODO[n]; A.put(n, x, k === 'P' ? 0 : 1.5, z - .1, r * 3.2, c, { T: .85 }); A.put('grietas', x, 0, z, r * 1.5, c, { T: 1.4 }); A.put('nova', x, .06, z, r * 1.7, c, { modo: 'S', T: .5 }); if (this.i2 = (this.i2 || 0) + 1, this.i2 % 3 === 0) A.put('geiser', x, 0, z - .3, r * 2, c, { h: 7, T: .7, wait: .05 }); }
  /** Aviso del ataque especial: el sello del jefe cubre su lado y sube su energía */
  jefeCarga(d, G) { const { P, c } = this.de(d), A = this.A; A.put('circulo', G.x, 0, -13.2, 5.6, c, { T: 2 }); A.put('circulo', G.x, 0, -13.2, 3.4, c, { T: 1.8, wait: .15 }); for (let i = 0; i < 10; i++) { const q = (i % 2 ? 1 : -1) * Math.ceil(i / 2 + .5), n = P.sup[i % 3]; A.put(MODO[n] === 'S' ? P.bote : n, G.x + q * 1.9, MODO[n] === 'P' || MODO[n] === 'S' ? 0 : 2.4, -14.6, 3.6, c, { wait: Math.abs(q) * .10, T: 1 }); } }
  /** Golpes de fase: lava, manos y rocas */
  jefeBum(d, k, x, z, r) { const { P, c } = this.de(d), A = this.A, L = { lava: ['geiser', 'llamarada', 'estallido'], mano: ['arena', 'grietas', 'arena'], roca: ['roca', 'grietas', 'humo'] }[k] || P.sup; A.put(L[0], x, 0, z, r * 3, c, { T: .8 }); A.put('grietas', x, 0, z, r * 1.7, c, { T: 1.6 }); A.put('nova', x, .06, z, r * 2, c, { modo: 'S', T: .5 }); for (let i = 0; i < 5; i++) { const a = i / 5 * TAU + R(), n = L[1 + i % 2]; if (MODO[n] !== 'S') A.put(n, x + Math.sin(a) * r * 1.25, MODO[n] === 'P' ? 0 : .8, z + Math.cos(a) * r, r * 1.5, c, { wait: .06 + R() * .10 }); } }
  /** Cambio de fase: una pared de su elemento recorre el fondo, estalla el centro y la pista se llena de sellos */
  jefeFase(d, G, f) {
    const { P, c } = this.de(d), A = this.A, S = P.sup, x0 = G.x; A.put('nova', x0, 5.5, -15, 15, c, { T: .8 }); A.put('estallido', x0, 5, -14.8, 10, c, { T: .7, wait: .05 }); A.put('circulo', 0, 0, -8, 7, c, { T: 2.2 });
    for (let i = -6; i <= 6; i++) { const n = S[Math.abs(i) % 3], m = MODO[n]; A.put(m === 'S' ? P.bote : n, i * 1.9, m === 'P' || m === 'S' ? 0 : 2.6, -13.6 - Math.abs(i % 2) * .8, 4.6, c, { wait: .12 + Math.abs(i) * .09, T: 1.1 }); }
    for (let k = 0; k < 1 + f; k++) for (const q of [-1, 1]) A.put('geiser', q * (4.4 + k * 3.4), 0, -12, 3, c, { h: 11, wait: .35 + k * .22, T: 1.2 });
    const F = this.v.F, kP = this.par(P); for (let i = 0; i < 70; i++) { const a = R() * TAU, v = 5 + R() * 9; F.put(kP, x0, 5, -14.5, Math.cos(a) * v, Math.sin(a) * v + 3, 2 + R() * 6, .3 + R() * .3, 1.4 + R(), c[1 + i % 3], 0, 6, .8, 0, R() * .25); }
  }
  /** Le duele: impacto enorme sobre él, con el sello de quien se lo ha hecho */
  jefeDuele(d, yo, G, n) { const A = this.A, m = this.de(yo), j = this.de(d), y = 5.4 + R() * 1.6, x = G.x + (R() - .5) * 2.4; A.put('estallido', x, y, -14.4, 5 + n * 1.6, m.c, { T: .5 }); const g = m.P.golpe; A.put(MODO[g] === 'S' ? 'nova' : g, x, y, -14.2, 5.4 + n, m.c, { modo: 'C', T: .7, wait: .05, r: MODO[g] === 'P' ? 0 : (R() - .5) }); if (n > 1) for (let i = 0; i < 4; i++) A.put('chispazo', x + (R() - .5) * 6, y + (R() - .5) * 5, -14, 3.2, i % 2 ? m.c : j.c, { wait: .10 + i * .07 }); }
  /** Cae el jefe: explosiones encadenadas, columnas de luz y lluvia de todo lo que era */
  jefeCae(d, yo, G) {
    const j = this.de(d), m = this.de(yo), A = this.A, F = this.v.F; for (let i = 0; i < 16; i++) { const c = i % 3 ? j.c : m.c; A.put(['estallido', 'nova', 'estallido', 'chispazo'][i % 4], G.x + (R() - .5) * 11, 1.5 + R() * 9, -14.2 + R(), 3.6 + R() * 3.6, c, { wait: i * .14 + R() * .06, T: .6 }); }
    for (let i = 0; i < 6; i++) A.put('geiser', G.x + (i - 2.5) * 2.7, 0, -15 + (i % 2), 3, i % 2 ? j.c : m.c, { h: 14, wait: .9 + i * .14, T: 1.3 }); A.put('nova', G.x, 5.5, -13.6, 20, m.c, { wait: 2.2, T: 1 }); A.put('circulo', G.x, 0, -13, 7, m.c, { wait: 1.6, T: 2 });
    const kP = this.par(j.P); for (let i = 0; i < 160; i++) F.put(i % 2 ? kP : K.estrella, G.x + (R() - .5) * 18, 12 + R() * 5, -16 + R() * 12, (R() - .5) * 2, -1, (R() - .5), .22 + R() * .2, 2.2 + R(), i % 2 ? j.c[1 + i % 3] : m.c[1 + i % 3], 0, 2, 1.2, 0, 1 + R() * 2);
  }
  /** Siempre encendido: a partir de la segunda fase su energía brota a los lados */
  jefeVivo(d, G, f, dt) { this.jt = (this.jt || 0) - dt; if (this.jt > 0) return; this.jt = [2.2, 1.0, .5][f] * (.7 + R() * .6); const { P, c } = this.de(d), n = [P.bote, P.carga, P.golpe][Math.floor(R() * (1 + f))], m = MODO[n], q = R() < .5 ? -1 : 1; this.A.put(n, G.x + q * (4.6 + R() * 4), m === 'P' ? 0 : m === 'S' ? 0 : 1.6 + R() * 2, -15.6 + R() * 1.6, m === 'S' ? 2 : 2.6 + f * .8, c, { T: .95 }); }
  /** Olas, bolas de nieve y tornados sueltan su propia espuma */
  jefeEstela(d, h, dt) { h.pf = (h.pf || 0) - dt; if (h.pf > 0) return; h.pf = .13; const { c } = this.de(d), n = { ola: 'ola', nieve: 'humo', tornado: 'torbellino' }[h.k]; if (n) this.A.put(n, h.x + (h.k === 'ola' ? 0 : (R() - .5) * .6), n === 'humo' ? .7 : 0, h.z + (h.k === 'ola' ? (R() - .5) * 13 : 0), h.k === 'tornado' ? 3 : h.k === 'ola' ? 1.9 : 1.5, c, { T: .5, flip: h.k === 'ola' ? Math.sign(h.v) || 1 : undefined }); }
}
