// La grada como un jugador más: calla en el saque, sube con el peloteo, canta por los suyos, hace la ola y saca pancartas con tu cara.
import * as THREE from 'three';
import { iconos } from './util.js';
import { LIT } from './px.js';
import { K as KF } from './fx.js';
const R = Math.random;
export class Grada {
  constructor(view, audio, m, k = () => 1) {
    this.v = view; this.a = audio; this.m = m; this.k = k; this.s = view.stadium; this.ph = ''; this.t = 0; this.ra = 0; this.ult = -1; this.seg = 0; this.ca = [0, 0]; this.co = 0; this.ola = null; this.am = 0; this.pend = [];
    m.on((t, d) => this.oye(t, d)); if (!m.arc) this.pancartas();
  }
  oye(t, d) {
    const A = this.a; if (t === 'point') this.w = d.w; else if (t === 'net' && d.cord && this.m.phase === 'rally') { A.uy(.8 * this.k()); this.s.excite = Math.max(this.s.excite, .3); }
    else if (t === 'dive') A.uy(.55 * this.k());
    else if (t === 'super') this.canta(d.p.idx, 1.6);
  }
  /** La hinchada del lado i se pone a cantar s segundos */
  canta(i, s) { this.ca[i] = Math.max(this.ca[i], s); this.ca[1 - i] = 0; }
  haceOla() { if (!this.ola) this.ola = { z: -34, n: 2 }; }
  update(dt) {
    const m = this.m, A = this.a, S = this.s, C = S.cu, K = this.k(); if (!C || !C.uCa) return; this.t += dt; const ph = m.phase;
    if (ph !== this.ph) {
      if (ph === 'serve') { this.ca[0] = this.ca[1] = 0; this.fija(.20 * K); S.excite = Math.min(S.excite, .1); }
      else if (ph === 'rally') this.fija(.5 * K);
      else if (ph === 'dead' || ph === 'over') { this.fija(.95 * K); this.pend.push([1.0, () => this.punto()]); if (ph === 'over') this.haceOla(); }
      this.ph = ph;
    }
    if (ph === 'rally' && m.rally !== this.ra) { this.ra = m.rally; this.fija((.45 + Math.min(.55, this.ra * .045)) * K); if (this.ra === 10 || this.ra === 18) this.haceOla(); }
    this.pend = this.pend.filter((q) => { q[0] -= dt; if (q[0] > 0) return true; q[1](); return false; });
    // Cánticos: palmas a compás y brazos arriba a la vez
    let on = -1; for (let i = 0; i < 2; i++) { this.ca[i] = Math.max(0, this.ca[i] - dt); if (this.ca[i] > 0) on = i; const a = i ? 'y' : 'x', v = C.uCa.value[a]; C.uCa.value[a] = v + Math.max(-dt * 3, Math.min(dt * 3, (this.ca[i] > 0 ? 1 : 0) - v)); }
    if (on >= 0) { const b = Math.floor(this.t * 2); if (b !== this.co) { this.co = b; const p = b % 8; A.palma(K * .9, [0, 1, 2, 4, 5].includes(p) ? 1 : 0, p % 4 === 0 ? (p ? 5 : 0) : -1); } }
    if (this.ola) { const o = this.ola; o.z += dt * 30; if (o.z > 36) { o.z = -34; if (--o.n <= 0) this.ola = null; } if (this.ola && !o.s && o.z > -30) { o.s = 1; A.ola(K); } if (this.ola && o.z < -30) o.s = 0; C.uOl.value = this.ola ? o.z : -99; }
    if (this.pm) this.pm.uK.value += ((ph === 'serve' || ph === 'toss' ? .15 : ph === 'rally' ? .35 : 1) - this.pm.uK.value) * Math.min(1, dt * 4);
    // Bengalas del color de cada uno cuando se juega el partido
    if (this.ben > 0 && this.v.set().effects) { this.ben -= dt; this.bt = (this.bt || 0) - dt; if (this.bt < 0) { this.bt = .10; const q = this.bs; for (const s of q) this.v.F.put(KF.humo, s[0], s[1] + 1.5, s[2], (R() - .5) * .8, 1.4 + R(), (R() - .5) * .8, .34, 2.2, s[3], 2.2, -.2, .8); } }
  }
  fija(k) { if (Math.abs(k - this.am) > .04) { this.am = k; this.a.ambient(k); } }
  punto() {
    const m = this.m, w = this.w ?? -1; if (w < 0) return; this.seg = w === this.ult ? this.seg + 1 : 1; this.ult = w; const pr = m.score && m.score.pressure && m.score.pressure(); if (this.seg >= 2 || m.rally > 8 || pr) this.canta(w, 2.6 + Math.min(2, this.seg * .4)); if (pr && (pr.kind === 'MATCH POINT' || R() < .4)) this.bengalas();
  }
  bengalas() { if (this.ben > 0) return; this.ben = 7; const S = this.s.seats, c = [this.s.cu.uA.value, this.s.cu.uB.value]; this.bs = []; for (let i = 0; i < 40 && this.bs.length < 6; i++) { const s = S[Math.floor(R() * S.length)]; if (!s || Math.abs(s[2]) > 16) continue; const l = s[0] < 0 ? 0 : 1; if (this.bs.filter((q) => q[4] === l).length > 2) continue; this.bs.push([s[0], s[1], s[2], [c[l].r, c[l].g, c[l].b], l]); } }
  /** Carteles con la cara de cada jugador, repartidos por su mitad de la grada */
  async pancartas() {
    const ids = [this.m.P[0].data, this.m.P[1].data], S = this.s, c = document.createElement('canvas'); c.width = 128; c.height = 64; const x = c.getContext('2d'); x.imageSmoothingEnabled = false;
    await Promise.all(ids.map((d, i) => new Promise((ok) => { x.fillStyle = '#fff4e0'; x.fillRect(i * 64, 0, 64, 64); x.fillStyle = '#' + (i ? S.cu.uB : S.cu.uA).value.getHexString(); x.fillRect(i * 64 + 3, 3, 58, 58); const im = new Image(); im.onload = () => { x.drawImage(im, i * 64 + 4, 4, 56, 56); ok(); }; im.onerror = ok; const f = new URL(`assets/face/${d.id}.webp`, document.baseURI).href; if (d.gig) im.src = f; else iconos().then((q) => { im.src = q.has(d.id) ? q.get(d.id).src : f; }); })));
    if (this.v.stadium !== S || !S.seats.length) return; const L = []; for (const s of [-1, 1]) for (let i = 0, n = 0; i < 90 && n < 9; i++) { const q = S.seats[Math.floor(R() * S.seats.length)]; if (q[0] * s < 0 || Math.abs(q[2]) > 19 || L.some((o) => Math.abs(o[2] - q[2]) < 2.4 && o[0] * s > 0)) continue; L.push([q[0], q[1], q[2], R()]); n++; }
    const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-.5, 0, 0, .5, 0, 0, .5, 1, 0, -.5, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.setAttribute('aP', new THREE.InstancedBufferAttribute(new Float32Array(L.flat()), 4)); g.instanceCount = L.length; const t = S.own_(new THREE.CanvasTexture(c)); t.magFilter = THREE.NearestFilter; t.minFilter = THREE.LinearFilter; t.generateMipmaps = false; this.pm = { uK: { value: .3 }, tA: { value: t } };
    const o = S.add(g, new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { ...LIT, ...this.pm }, vertexShader: 'attribute vec4 aP;uniform float uTime,uK;varying vec2 q;varying float s;void main(){s=step(0.,aP.x);q=position.xy;float w=uTime*(1.6+uK*4.)+aP.w*20.,t=sin(w)*(.05+.16*uK);vec3 r=normalize(vec3(viewMatrix[0][0],0.,viewMatrix[2][0]));vec2 p=vec2(position.x*1.30,position.y*1.85);p=mat2(cos(t),sin(t),-sin(t),cos(t))*p;gl_Position=projectionMatrix*viewMatrix*vec4(aP.xyz+r*p.x+vec3(0.,p.y+.75+abs(sin(w))*.22*uK,0.),1.);}', fragmentShader: 'uniform sampler2D tA;uniform float uNoc;varying vec2 q;varying float s;void main(){vec3 c;if(q.y<.30){if(abs(q.x)>.045)discard;c=vec3(.45,.28,.24);}else{vec2 u=vec2(q.x+.5,(q.y-.30)/.70);c=texture2D(tA,vec2((u.x+s)*.5,u.y)).rgb;}gl_FragColor=vec4(mix(c,c*vec3(.7,.72,.9),uNoc*.6),7./255.);}' })); o.frustumCulled = false;
  }
}
