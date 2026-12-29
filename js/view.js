// Vista 3D: renderizador, cámaras, bola, efectos, repeticiones, sala de selección y retratos.
import { Poderes } from './poderes.js';
import { ULTI } from './data/ultis.js';
import { Ultis } from './ultis.js';
import * as THREE from 'three';
import { mide, afina, OJO } from './lod.js';
import { Avatar, POSE_N } from './avatar.js';
import { Stadium, loadArena, backdrop, image } from './court.js';
import { cargaJefe } from './nuevos.js';
import { VECINOS } from './data/vecinos.js';
import { SKINS } from './data/skins.js';
import { lado } from './sendas.js';
import { zonaDe } from './zonas.js';
import { Tecnicas } from './tecnicas.js';
import { Plaza } from './hub.js';
import { gentesDe } from './puertas.js';
import { Post, LIT, setLight, mixLight, BAY } from './px.js';
import { Fx, K as KF, Trail, Swoosh, decal, EL } from './fx.js';
import { loadChars, conRopa } from './chars.js';
import { trophy } from './trophy.js';
import { Gigante } from './gigantes.js';
import { JefeVista } from './jefesv.js';
import { suelta, DASH } from './dashes.js';
import { FIRMA } from './data/supers.js';
import { Clima } from './clima.js';
import { Escena } from './escenas.js';
import { charMat } from './px.js';
import { preparaGente, gentesZona, PUEBLO } from './hist/aldeanos.js';
import { racketGeo, racketMat, stringMat, tickRackets } from './racket.js';
import { WALL } from './arcade.js';
import { Sculpt } from './sculpt.js';
import { Primera } from './primera.js';
import { SUPERS, ELEMENTS } from './data/players.js';
import { COURT, ZONES } from './physics.js';
import { SHOTS, SPIN_COL } from './shots.js';
import { clamp, damp, smooth, lerp } from './util.js';
const QUIETO = { x: 0, z: 0, run: false };

const Q = { minima: 0, baja: 0, media: 1, alta: 2 };
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const h0 = (m) => { const b = m.yo.br; return b.in && b.ic && b.ic.ok ? b.ic : null; };
export class View {
  constructor(canvas, settings) {
    this.set = settings; this.canvas = canvas; this.q = Q[settings().quality];
    this.r = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance', stencil: true, depth: true });
    this.r.outputColorSpace = THREE.LinearSRGBColorSpace; this.r.setClearColor(0, 0); this.post = new Post(this.r); this.post.pal('agua');
    this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(40, 1, .15, 1100); this.cp = V(0, 5, 20); this.cl = V(0, 1, 0); this.fov = 40; this.mode = 'menu'; this.camT = 0; this.av = []; this.t = 0; this.shakeK = 0;
    this.ballParts(); this.showroom(); this.applyQuality(); this.resize(); addEventListener('resize', () => this.resize());
    this.rec = { n: 480, i: 0, len: 0, t: new Float32Array(480), b: new Float32Array(480 * 3), p: new Float32Array(480 * POSE_N * 4) }; this.replay = null; this._p = new Float32Array(POSE_N);
  }
  applyQuality() { const s = this.set(); this.q = Q[s.quality] ?? 1; this.min = s.quality === 'minima'; OJO.b = this.min ? 3 : s.quality === 'baja' ? 1 : 0; OJO.n = Math.max(OJO.n, OJO.b); if (!OJO.b) OJO.n = 0; OJO.d = { corta: .62, normal: 1, larga: 1.5 }[s.dist] || 1; OJO.g = { poca: .4, normal: 1, mucha: 1.4 }[s.gente] || 1; if (this.min) { OJO.d *= .8; OJO.g *= .5; } this.resize(); }
  /** La historia se ve más de cerca: píxel más gordo al pasear y más aún en las escenas */
  pixel(m) { if (this.pxm === m) return; this.pxm = m; this.resize(); }
  /** Un solo tamaño de píxel para toda la imagen, igual en todos los mapas y modos. Solo depende de la pantalla y de la calidad elegida */
  resize() {
    const w = innerWidth, h = innerHeight, dpr = Math.max(1, devicePixelRatio || 1), W = Math.round(w * dpr), H = Math.round(h * dpr), rows = (matchMedia('(pointer:coarse)').matches ? [420, 640, 900] : [540, 900, 1300])[this.q] * (this.min ? .76 : 1);
    const co = matchMedia('(pointer:coarse)').matches, fi = this.pxm === 'cine' ? (co ? 270 : 480) : this.pxm === 'paseo' ? (co ? 400 : 640) : 0, k = this.kk || Math.max(1, Math.round(Math.min(W, H) / (fi ? fi * [.8, 1, 1.15][this.q] * (this.min ? .84 : 1) : rows))), lw = Math.ceil(W / k), lh = Math.ceil(H / k); this.px = k / dpr; this.r.setPixelRatio(1); this.r.setSize(lw, lh, false); this.canvas.style.width = lw * k / dpr + 'px'; this.canvas.style.height = lh * k / dpr + 'px'; this.cam.aspect = lw / lh; this.cam.updateProjectionMatrix(); this.w = w; this.h = h; this.lh = lh; this.post.size(lw, lh);
  }
  /** Fotograma de impacto a dos tintas: un parpadeo, solo en los golpes grandes */
  impacto(col, n = .055) { if (!this.set().effects) return; this.ivT = n * 2; this.ivN = n; this.post.U.uIc.value.set(col); }
  /** Baja la luz de la escena y deja un foco sobre la bola y sobre ti */
  foco(sec, col = '#14102c') { if (!this.set().effects || (this.jv && this.jv.osc > .1)) return; this.foT = sec; this.foS = sec; this.foC = col; }
  /** Empujón de cámara en la dirección del golpe */
  kick(x, y, z) { if (!this.set().effects || !this.set().shake) return; const k = this.kv || (this.kv = V()); k.x += x; k.y += y; k.z += z; }
  draw(sc, cam) { const P = this.post; P.U.uIv.value = this.ivT > this.ivN ? 1 : this.ivT > 0 ? 2 : 0;
    if (this.foT > 0) { const k = Math.min(1, (this.foS - this.foT) / .10, this.foT / .22) * .72; if (k > P.U.uOk.value || this.foOn) { this.foOn = true; const H = this.lh, sc2 = H / this.h, pr = (q, r, u) => { const o = this.project(q.x, q.y, q.z, this._q2 || (this._q2 = {})); u.set(o.x * sc2, H - o.y * sc2, r); }; P.U.uOk.value = k; P.U.uOc.value.set(this.foC); pr(this.ball.position, H * .24, P.U.uO1.value); if (this.av[0]) { const g = this.av[0].group.position; pr({ x: g.x, y: 1.1, z: g.z }, H * .30, P.U.uO2.value); } } } else if (this.foOn) { this.foOn = false; if (!this.jv) P.U.uOk.value = 0; } P.flash = this.flashK > .02 ? Math.min(.85, this.flashK) : 0; P.U.uSp.value = this.set().effects ? Math.min(1, this.punchK * .7 + (this.lines || 0) * .8) : 0; P.U.uTk.value = this.palT > 0 ? Math.min(.8, this.palT * 2.2) : 0; P.render(sc, cam, this.t); }

  // ---------- Bola y efectos ----------
  ballGeo(f) { const bs = new Sculpt(); bs.ell('pelvis', [0, 0, 0], [.036, .036, .036], f || ((a, t) => (Math.abs(t - .5 - Math.sin(a * 2) * .22) < .06 ? '#ffffff' : '#e6f23c')), { sides: 14, n: 12, k: 4 }); return bs.geometry(); }
  setBallSkin(f) { if (this.bf === f) return; this.bf = f; this.ball.geometry.dispose(); this.ball.geometry = this.ballGeo(f); }
  ballParts() {
    this.bf = null; this.ball = new THREE.Mesh(this.ballGeo(null), new THREE.ShaderMaterial({ vertexShader: 'attribute vec3 aC;varying vec3 c,n;void main(){c=aC;n=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 c,n;void main(){gl_FragColor=vec4(normalize(n).y<-.25?c*vec3(.72,.62,.5):c,250./255.);}' }));
    this.blob = new THREE.Mesh(new THREE.CircleGeometry(.1, 16), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.ZeroFactor, blendDst: THREE.SrcColorFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor, uniforms: { k: { value: .4 } }, vertexShader: 'void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform float k;void main(){gl_FragColor=vec4(vec3(1.-k)*vec3(.86,.82,1.),1.);}' })); this.blob.rotation.x = -Math.PI / 2;
        this.flashK = 0; this.F = new Fx(this.scene, 1100); this.X = new Tecnicas(this); this.U = new Ultis(this); this.pod = new Poderes(this); this.trail = new Trail(this.scene); this.dt2 = [0, 1, 2, 3, 4, 5, 6, 7].map(() => new Trail(this.scene, 14)); this.sw = [0, 1, 2, 3].map(() => new Swoosh(this.scene)); this._e1 = V(0, 0, 0); this._e2 = V(0, 0, 0); this.tcol = new THREE.Color();
    this.star = decal(2, '#ffcf5e', 1.5); this.scene.add(this.star);
    this.markN = 40; this.marks = new THREE.InstancedMesh(new THREE.CircleGeometry(.06, 10), new THREE.ShaderMaterial({ depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, uniforms: { c: { value: new THREE.Color('#fff') } }, vertexShader: 'void main(){gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}', fragmentShader: 'uniform vec3 c;void main(){gl_FragColor=vec4(c,0.);}' }), this.markN); this.marks.renderOrder = 3; this.marks.frustumCulled = false; this.markI = 0;
    this.aim = decal(0, '#ffe6a0', 1.1); this.aim2 = decal(3, '#ffe6a0', .8); this.land = decal(0, '#dfeaff', .55); this.aim2.scale.setScalar(.16);
    this.scene.add(this.ball, this.blob, this.marks, this.aim, this.aim2, this.land); this._o = new THREE.Object3D(); this.clearFx();
    this.halo2 = decal(2, '#ffd978', 1); this.halo2.position.y = .014; this.scene.add(this.halo2); this.halo = decal(3, '#fff', 1); this.halo.rotation.set(0, 0, 0); this.scene.add(this.halo);
    { const b = new Sculpt(), p = []; for (let i = 0; i <= 28; i++) { const a = i / 28 * 2 * Math.PI; p.push([Math.sin(a) * .62, Math.cos(a) * .62, 0]); } b.tube('pelvis', p, .065, '#ffffff', { sides: 6, n: 40, cap0: 0, cap1: 0 }); for (let i = 0; i < 4; i++) { const a = i / 4 * 2 * Math.PI; b.box('pelvis', [Math.sin(a) * .62, Math.cos(a) * .62, 0], [.10, .10, .10], '#ffffff', { r: [0, 0, -a + .785] }); } this.ringM = new THREE.Mesh(b.geometry(), new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { c: { value: new THREE.Color('#fff') }, k: { value: 1 } }, vertexShader: 'varying vec3 n,p;void main(){n=mat3(modelMatrix)*normal;p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `uniform vec3 c;uniform float k;varying vec3 n,p;${BAY}void main(){if(bay(gl_FragCoord.xy)>k)discard;float d=normalize(n).y;gl_FragColor=vec4(d>.45?mix(c,vec3(1.),.6):d>-.4?c:c*vec3(.62,.5,.62),k>.98?240./255.:4./255.);}` })); this.ringM.visible = false; this.ringM.frustumCulled = false; this.scene.add(this.ringM); this.pops = 0; }
    // Ondas de choque de técnicas y súper golpes
    this.shocks = Array.from({ length: 5 }, () => { const m = decal(1, '#fff', 1.2); m.userData.t = 9; m.position.y = .02; this.scene.add(m); return m; }); this.si = 0; this.palT = 0; this.punchK = 0; this.lines = 0;
  }
  /** Chispas de color; (dx,dy,dz) dirección preferente */
  spray(x, y, z, n, c1, c2, sp = 7, dx = 0, dy = .4, dz = 0, g = 9, k = 1, life = .38) { if (this.set().effects) this.F.sparks(x, y, z, n, this.hdr(c1), sp, dx, dy, dz, g, .013 * k, life); }
  /** Color propio de quien ha tirado el súper */
  colS(m) { const p = m.P[m.lastHitter], u = p && ULTI[p.data.id]; return this.cS = u ? u.col : SUPERS[m.lastShot.sup].col; }
  hdr(c) { const C = this._sc || (this._sc = new THREE.Color()); C.set(c); return [C.r, C.g, C.b]; }
  /** El elemento sale de verdad: agua, viento, fuego, roca o luz */
  blast(el, x, y, z, k, dx = 0, dz = 0) { if (!this.set().effects) return; this.F.blast(el, x, y, z, k, dx, dz); this.lightUp(EL[el].l, x, Math.max(.5, y), z, 26 * k); }
  /** Fogonazo que ilumina la pista y a los jugadores */
  lightUp(c, x, y, z, k) { LIT.uGlowC.value.set(c); LIT.uGlow.value.set(x, y, z, LIT.uGlow.value.w); this.gk = Math.max(this.gk || 0, Math.min(2.4, k * .09)); }
  shock(x, z, col, k = 1, y = .02) { if (!this.set().effects) return; const m = this.shocks[this.si++ % 5]; m.position.set(x, y, z); m.u.c.value.set(col); m.userData = { t: 0, k }; m.visible = true; }
  /** Golpe de cámara, líneas de velocidad y viñeta a dos tintas */
  punch(k, lines = 0, pal = null) { if (!this.set().effects) return; this.punchK = Math.max(this.punchK, k); this.lines = Math.max(this.lines, lines); if (pal) { this.post.U.uTc.value.set(pal); this.palT = .34; } }
  /** Aro atravesado: onda vertical en la red */
  ringHit(x, y, c) { this.F.flash(x, y, 0, this.hdr(c), 1.1, .28); this.shock(x, 0, c, .9, .03); this.lightUp(c, x, y, 0, 16); }
  /** Aro activo y zonas vivas del suelo */
  vivo(m, dt) {
    const R = this.ringM, G = m.ring, o = this.mode === 'play' && G && !this.replay; R.visible = !!o; if (o) { const a = m.now - G.t, out = G.st === 2 ? clamp((m.now - G.t2) / .25, 0, 1) : 0, s = Math.min(1, a / .18) * (G.st === 1 ? 1.12 : 1) * (1 + Math.sin(this.t * 9) * .03); if (this.rg !== G) { this.rg = G; R.position.set(G.x, G.y, 0); } const e = 1 - Math.exp(-dt * 16); R.position.x += (G.x - R.position.x) * e; R.position.y += (G.y - R.position.y) * e; R.scale.setScalar(Math.max(.01, s)); R.rotation.z = this.t * (G.st === 1 ? 7 : 1.6); R.material.uniforms.c.value.set(G.gold && Math.floor(this.t * 6) % 2 ? '#ffffff' : SPIN_COL[G.type] || '#b8a0ff'); R.material.uniforms.k.value = 1 - out; if (out >= 1) R.visible = false; }
    const U = this.stadium.fm.uniforms.uMech.value, on = m.vivo && ZONES.el && !['over', 'walk'].includes(m.phase); for (let i = 0; i < 2; i++) { const z = ZONES.list[i]; if (on && z) { const g = smooth(clamp((m.now - (m.zt || 0)) / .5, 0, 1)); U[i].set(z.x, z.z, z.r * g, 1); if (dt > 0 && this.set().effects && Math.random() < dt * 9) { const a = Math.random() * 6.28, q = Math.sqrt(Math.random()) * z.r; this.F.aura(this.surface, z.x + Math.cos(a) * q, z.z + Math.sin(a) * q, .8); } } else U[i].w = 0; }
  }
  clearFx() { if (this.X) { this.X.limpia(); this.U.limpia(); this.pod.A.limpia(); } const o = this._o; o.position.set(0, -50, 0); o.scale.setScalar(.001); o.updateMatrix(); for (let i = 0; i < this.markN; i++) this.marks.setMatrixAt(i, o.matrix); this.trail.reset(); this.dt2.forEach((q) => q.reset()); this.foT = 0; this.ivT = 0; this.sw.forEach((q) => q.reset()); this.marks.instanceMatrix.needsUpdate = true; }
  burst(x, y, z, col, k = 1) { if (this.set().effects) this.F.flash(x, y, z, this.hdr(col), .42 * k + .12, .16); }
  mark(x, z, vx, vz) { const s = this.surface; if (Math.abs(z) > 18 || Math.abs(x) > 9.5) return; const o = this._o; o.position.set(x, .007, z); o.rotation.set(-Math.PI / 2, 0, Math.atan2(vx, vz)); const k = Math.hypot(vx, vz) / 22; o.scale.set(1, 1 + k * 1.4, 1); o.updateMatrix(); this.marks.setMatrixAt(this.markI++ % this.markN, o.matrix); o.rotation.set(0, 0, 0); this.marks.instanceMatrix.needsUpdate = true; { const v = Math.hypot(vx, vz); this.sqT = this.t; if (this.set().effects) { const c = this.tcol.set(this.tint || '#fff'); this.F.put(KF.anillo, x, .09, z, 0, 0, 0, .10 + v * .006, .26, [c.r, c.g, c.b], 2.4, 0, 1); if (v > 16) for (let i = 0; i < 6; i++) this.F.put(KF.chispa, x, .06, z, vx * .35 + (Math.random() - .5) * 5, 1.5 + Math.random() * 2.5, vz * .35 + (Math.random() - .5) * 5, .022, .3, [1, 1, .95], 0, 9, 2, .2); } } this.puff(x, z, s === 'tierra' ? 14 : 9, s === 'aire' ? .7 : 1.05); this.touch(x, z, Math.hypot(vx, vz)); }
  /** Papelillos desde las dos gradas; con fuegos artificiales si se acaba el partido */
  confeti(col, big) { if (!this.set().effects) return; const F = this.F, R = Math.random, C = [this.hdr(col), this.hdr('#fff0cf'), this.hdr('#ffd23a')]; for (const s of [-1, 1]) for (let i = 0; i < (big ? 46 : 16); i++) F.put(KF.hoja, s * 11.4, 1.4, (R() * 2 - 1) * 12, -s * (3 + R() * 6), 6 + R() * 6, (R() - .5) * 4, .08 + R() * .05, 2 + R() * 1.6, C[i % 3], 0, 4.2, 1.1); if (big) this.fw = { n: 9, t: .3, C }; }
  fuegos(dt) { const f = this.fw; if (!f) return; f.t -= dt; if (f.t > 0) return; f.t = .38 + Math.random() * .4; if (--f.n < 0) { this.fw = null; return; } const s = this.av[0] ? 1 : 1, x = (Math.random() * 2 - 1) * 17, y = 11 + Math.random() * 6, z = -24 * s + Math.random() * 4, c = f.C[f.n % 3]; this.F.flash(x, y, z, c, 2.4, .3); this.F.each(38, (a, b, d) => { const v = 7 + Math.random() * 2.5; this.F.put(KF.chispa, x, y, z, a * v, b * v, d * v, .10, 1.1 + Math.random() * .5, c, 0, 3.4, 1.5, .5); }); if (this.onBoom) this.onBoom(); }
  /** Cada pista responde al bote con lo suyo */
  touch(x, z, v) { if (!this.set().effects) return; const F = this.F, el = this.surface, E = EL[el], n = v > 7 ? 7 : 4, R = Math.random; if (el === 'agua' || el === 'arrecife') { this.shock(x, z, '#dffaf4', .34, .012); for (let i = 0; i < n; i++) F.put(KF.gota, x, .05, z, (R() - .5) * 2.6, 1.6 + R() * 2, (R() - .5) * 2.6, .022, .5, [.78, .96, 1], 0, 9, .6); } else if (el === 'fuego') F.sparks(x, .06, z, n + 2, [1, .63, .2], 4, 0, .7, 0, 8, .016, .5); else if (el === 'tierra') for (let i = 0; i < n; i++) F.put(KF.roca, x, .05, z, (R() - .5) * 2.4, 1.5 + R() * 1.6, (R() - .5) * 2.4, .026, .5, E.r, 0, 10, .6); else if (el === 'neon') { this.shock(x, z, '#ff64a8', .45, .012); F.sparks(x, .06, z, n + 2, [.3, .88, .91], 4, 0, .7, 0, 8, .016, .45); } else if (el === 'desierto' || el === 'piramides' || el === 'coloso') F.dust(x, z, n - 2, E.d, .8); else if (el === 'cosmos' || el === 'hielo' || el === 'setas') for (let i = 0; i < n; i++) F.put(KF.astro, x + (R() - .5) * .3, .1, z + (R() - .5) * .3, (R() - .5) * 1.5, .9 + R(), (R() - .5) * 1.5, .08, .6, E.c, 0, 0, 1.5); else for (let i = 0; i < 4; i++) F.put(KF.viento, x, .12, z, Math.cos(i * 1.6) * 2.6, .5, Math.sin(i * 1.6) * 2.6, .14, .35, E.c, .4, 0, 3, .5); }
  puff(x, z, n, k) { if (this.set().effects) this.F.dust(x, z, Math.ceil(n * .5), EL[this.surface || 'tierra'].d, k * .8); }

  // ---------- Montaje ----------
  /** Descarga lo necesario y monta la escena; vigente() evita montar algo que ya se ha cancelado */
  async load(venue, a, b, gear, vigente = () => true, hora = {}) {
    const P2 = hora.pareja || [];
    const skR = [b, ...P2].map((d) => (!d.gig && d.id !== a.id && SKINS[d.id] && Math.random() < .35 ? 4 + (Math.random() < .5) : 0)), skA = gear ? gear.skin || 0 : 0;
    const [A] = await Promise.all([loadArena(venue.id), loadChars(b.gig ? [conRopa(a.id, skA)] : [conRopa(a.id, skA), ...[b, ...P2].map((p, i) => conRopa(p.id, skR[i]))]), b.gig ? cargaJefe(b.id) : 0]); if (!vigente()) return false; this.unload(); const surface = this.surface = venue.id; this.stadium = new Stadium(this.scene, b.gig ? { ...venue, jefe: b.id } : venue, this.q, A, this.r); this.esc = b.gig ? new Escena(this, b.id, venue.id) : null; this.post.pal(venue.id); this.clima = b.gig ? null : new Clima(this, venue.id, hora); this.venue = venue; this.gear = gear || null; this.setBallSkin(gear ? gear.ball : null); this.arcClear();
    this.av = [a, b, ...P2].map((d, i) => { const v = d.gig ? new Gigante(d) : new Avatar(d, i ? { skin: skR[i - 1] } : { racket: gear, skin: gear ? gear.skin : 0, cele: gear && gear.cele ? gear.cele.k : null }); this.scene.add(v.group); return v; }); this.stadium.teams(ELEMENTS[a.el].col, ELEMENTS[b.el].col, [a.short, b.short]); this.ta = 0;
    this.marks.material.uniforms.c.value.set({ agua: '#2f6f86', aire: '#94443a', fuego: '#ffa132', tierra: '#94503a', cosmos: '#a6e2dc', hielo: '#daf2f4', neon: '#ff64a8', desierto: '#1c5466', piramides: '#20407c', corona: '#1c2c5c', coloso: '#5c1c44', setas: '#34184c', templo: '#5c1a24', arrecife: '#b88450' }[surface]); this.clearFx(); this.rec.len = 0; this.replay = null; await this.warm(); return vigente();
  }
  /** Prepara sombreadores y texturas tras la pantalla de carga: así el primer golpe no da tirones */
  async warm() {
    const F = [this.F.o, this.pod.A.o, ...this.X.piezas, ...this.U.piezas, this.trail.o, ...this.dt2.map((q) => q.o), this.halo2, ...this.sw.map((q) => q.o), this.star, this.aim, this.aim2, this.land, this.halo, ...this.shocks, ...(this.clima ? [this.clima.haz, this.clima.dest, this.clima.tr].filter(Boolean) : [])], v = F.map((o) => o.visible); F.forEach((o) => { o.visible = true; }); this.r.setRenderTarget(this.post.rt);
    try { const w = this.r.compileAsync(this.scene, this.cam); this.r.setRenderTarget(null); await Promise.race([w, new Promise((r) => setTimeout(r, 9000))]); if (this.stadium) { F.forEach((o) => { o.visible = true; }); this.draw(this.scene, this.cam); } } catch (e) { console.warn(e); } this.r.setRenderTarget(null); F.forEach((o, i) => { o.visible = v[i]; });
  }
  /** Plaza: se construye una vez; los personajes se cargan al entrar y se sueltan al jugar */
  async openPlaza(me, gear, ids, vigente = () => true) {
    await preparaGente(gentesZona(''));
    const [A, G] = await Promise.all([loadArena('agua'), image('assets/gente.png'), loadChars([conRopa(me.id, gear ? gear.skin : 0), ...ids, ...VECINOS.filter((n) => !n.zona).map((n) => n.id)], 1)]); if (!vigente()) return false; this.unload(); this.hidePlayer(); if (!this.pl) this.pl = new Plaza(A, this.q, G); this.pz = this.pl; this.idsP = ids; this.pz.enter(me, gear, ids); this.pzOn = true; this.post.pal('plaza'); this.resize(); return true;
  }
  idsZona(Z, me) { return [...Z.npcs.map((q) => q[0]), ...gentesDe(Z, me), ...VECINOS.filter((n) => n.zona === Z.id).map((n) => n.id)]; }
  plaza_(id) { return id ? (this.zc && this.zc.get(id)) || null : this.pl || null; }
  /** Levanta las zonas de al lado mientras paseas, por partes, para poder cruzar sin cortes */
  async adelanta(id, me, gear) {
    if (id && zonaDe(id).hist) return;
    const k = this.adK = (this.adK || 0) + 1, vale = () => k === this.adK && this.pzOn, espera = (t) => new Promise((r) => setTimeout(r, t)), G = await image('assets/gente.png');
    const P = this.pz.pos, L = [lado(id, -1), lado(id, 1)]; if (P.x > 0) L.reverse(); { const C = this.zc || new Map(); for (const [q, z] of C) if (q !== id && !L.includes(q)) { C.delete(q); z.sleep(); if (z.F.dispose) z.F.dispose(); z.dispose(); } if (this.pl && id && !L.includes('')) this.pl.sleep(); }
    for (const a of L) {
      let Z = this.plaza_(a); if (Z && Z.lista) continue; const z = a ? zonaDe(a) : null, ids = a ? this.idsZona(z, me.id) : [...(this.idsP || []), ...VECINOS.filter((n) => !n.zona).map((n) => n.id)]; await espera(250); if (!vale()) return; const A = await loadArena(a ? z.pano : 'agua'); for (const c of ids) { if (!vale()) return; await loadChars([c], 1).catch(() => 0); await espera(12); }
      if (!vale()) return; await preparaGente(a ? (z.gente && z.gente.length ? gentesZona(a) : []) : gentesZona('')); if (!Z) { Z = a ? new Plaza(A, this.q, G, z) : (this.pl = new Plaza(A, this.q, G)); if (a) (this.zc || (this.zc = new Map())).set(a, Z); await espera(60); if (!vale()) return; }
      if (a) Z.enterZona(me, null, true); else Z.enter(me, null, (this.idsP || []).filter((c) => c !== me.id), true); Z.mode = 'vecino'; Z.cam.l.set(999, 0, 999); await espera(30); if (!vale()) return; try { this.r.setRenderTarget(this.post.rt); const w = this.r.compileAsync(Z.scene, this.cam); this.r.setRenderTarget(null); await Promise.race([w, espera(6000)]); } catch (e) { console.warn(e); } if (vale() && Z.despierta) Z.lista = 1;
    }
  }
  /** Zona de al lado que asoma por la frontera, y a qué distancia está */
  vecina(Z) {
    if (Z.mode !== 'walk' || Z.vuelo || Z.hu || !Z.sen) return null; for (const s of Z.sen) { const d = (Z.pos.x - s.bX) * s.ox; if (d < -27) continue; const N = this.plaza_(s.a); if (!N || !N.lista || N === Z) return null; const t = N.sen.find((q) => q.a === (Z.zo ? Z.zo.id : '') && q.ox === -s.ox); if (!t) return null; const v = this._ve || (this._ve = {}); v.N = N; v.s = s; v.d = d; v.dx = s.bX - t.bX; v.dz = s.z - t.z; return v; } return null;
  }
  /** Cruza la frontera andando: el personaje, la cámara y el rumbo pasan tal cual a la otra zona */
  pasa(v) {
    const Z = this.pz, N = v.N, M = Z.me, a = N.zo ? N.zo.id : ''; if (N.me) { N.me.a.group.removeFromParent(); N.me.a.dispose(); } Z.me = null; M.a.group.removeFromParent(); N.scene.add(M.a.group); N.me = M; M.s.x -= v.dx; M.s.z -= v.dz; Object.assign(N.pos, Z.pos); N.pos.x -= v.dx; N.pos.z -= v.dz; N.goal = Z.goal ? { ...Z.goal, x: Z.goal.x - v.dx, z: Z.goal.z - v.dz } : null; Z.goal = null; N.cam.p.copy(Z.cam.p); N.cam.l.copy(Z.cam.l); N.cam.f = Z.cam.f; for (const q of [N.cam.p, N.cam.l]) { q.x -= v.dx; q.z -= v.dz; } N.sw_ = 1.4; N.cut = false; N.meK = Z.meK; Z.meK = null; N.mode = 'walk'; Z.mode = 'vecino'; Z.lista = 1; N.lista = 0; this.pz = N; this.zn = N.zo ? N : null; this.post.pal(N.zo ? N.zo.pal : 'plaza'); if (this.onPasa) this.onPasa(a);
  }
  /** Una zona del mundo: las últimas visitadas se quedan en memoria */
  async openZona(Z, me, gear, vigente = () => true) {
    await preparaGente(Z.hist ? Z.tipos || PUEBLO : Z.gente && Z.gente.length ? gentesZona(Z.id) : []);
    const ids = this.idsZona(Z, me.id), [A, G] = await Promise.all([loadArena(Z.pano), image('assets/gente.png'), loadChars([conRopa(me.id, gear ? gear.skin : 0), ...ids], 1)]); if (!vigente()) return false; this.unload(); this.hidePlayer(); if (this.pl === undefined) this.pl = this.pz || null; { const C = this.zc || (this.zc = new Map()); this.zn = C.get(Z.id) || null; if (this.zn) C.delete(Z.id); else this.zn = new Plaza(A, this.q, G, Z); C.set(Z.id, this.zn); const tope = 3; for (const [k, z] of C) { if (C.size <= tope) break; C.delete(k); z.sleep(); if (z.F.dispose) z.F.dispose(); z.dispose(); } } this.pz = this.zn; this.pz.enterZona(me, gear); this.pzOn = true; this.post.pal(Z.pal); this.resize(); return true;
  }
  async pzMe(d, gear, vigente) { await loadChars([conRopa(d.id, gear ? gear.skin : 0)]); if (this.pzOn && vigente()) this.pz.setMe(d, gear); }
  closePlaza() { this.adK = (this.adK || 0) + 1; if (this.pl) this.pl.sleep(); if (this.zc) for (const z of this.zc.values()) z.sleep(); this.pzOn = false; this.post.otra = null; this.post.mezcla(null, 0); }
  framePlaza(dt, inp) {
    this.t += dt; tickRackets(this.t); const c = this.cam, d1 = Math.max(.001, dt); this.pz.step(d1, inp, this.w / this.h); let v = this.vecina(this.pz); if (v && v.d > 0) { this.pasa(v); v = this.vecina(this.pz); }
    const Z = this.pz, P = this.post; c.position.copy(Z.cam.p); c.lookAt(Z.cam.l); if (Math.abs(c.fov - Z.cam.f) > .01 || c.near !== .15) { c.fov = Z.cam.f; c.near = this.nr = .15; c.updateProjectionMatrix(); } setLight(Z.T); mide(c, this.lh || this.h); afina(Z);
    if (v) {
      // Dos zonas en la misma imagen: cada una con su escena y la cámara puesta en sus coordenadas; la luz y la paleta se funden en el camino
      const N = v.N, k = this.cam2 || (this.cam2 = c.clone()), x = clamp((v.d + 9) / 18, 0, 1), m = x * x * (3 - 2 * x); N.pos.x = Z.pos.x - v.dx; N.pos.z = Z.pos.z - v.dz; N.pos.vx = N.pos.vz = 0; N.cam.l.set(Z.cam.l.x - v.dx, Z.cam.l.y, Z.cam.l.z - v.dz); N.step(d1, QUIETO, this.w / this.h); LIT.uTime.value = Z.t; mixLight(Z.T, N.T, m); k.copy(c, false); k.position.x -= v.dx; k.position.z -= v.dz; k.updateMatrixWorld(); N.sky.visible = false; Z.fo.value = N.fo.value = 1; P.otra = [N.scene, k]; P.mezcla(N.zo ? N.zo.pal : 'plaza', m);
    } else { P.otra = null; P.mezcla(null, 0); if (Z.fo) Z.fo.value = 0; Z.sky.visible = true; }
    LIT.uGlow.value.w = 0; const a = this.punchK, b = this.lines; this.punchK = this.lines = 0; this.palT = 0; this.flashK = 0; this.draw(Z.scene, c); this.punchK = a; this.lines = b; P.otra = null; if (v) P.mezcla(null, 0);
  }
  /** Punto del suelo bajo el dedo o el ratón */
  ground(px, py) { const v = this._pv || (this._pv = V()); v.set(px / this.w * 2 - 1, 1 - py / this.h * 2, .5).unproject(this.cam).sub(this.cam.position); if (v.y > -.02) return null; const k = -this.cam.position.y / v.y; return [this.cam.position.x + v.x * k, this.cam.position.z + v.z * k]; }
  unload() { this.alivia(); this.finPrimera(); if (this.clima) { this.clima.dispose(); this.clima = null; } if (this.esc) { this.esc.dispose(); this.esc = null; } if (this.jv) { this.jv.dispose(); this.jv = null; } this.ladeo = 0; this.fw = null; this.closePlaza(); this.takeTrophy(); this.arcClear(); if (this.stadium) this.stadium.dispose(); this.stadium = null; this.av.forEach((v) => v.dispose()); this.av = []; }

  // ---------- Cámaras ----------
  /** Primera persona: el cuerpo propio pasa a una capa que la cámara no mira; la sombra se queda */
  primera(d, gear) { this.finPrimera(); if (!d) return; this.fp = new Primera(this, d, gear); const A = this.av[0], c = A.c, sh = [c.mats[2], c.mats[3]]; A.group.traverse((o) => { if (o.isMesh && !sh.includes(o.material)) o.layers.set(1); }); }
  finPrimera() { this.F.ojos = this.pod.A.ojos = null; if (this.fp) { this.fp.dispose(); this.fp = null; } this.cam.layers.enable(1); }
  setCam(mode, o = {}) { this.mode = mode; this.camO = o; this.camT = 0; if (o.cut !== false) this.camCut = true; }
  camera(dt, m) {
    if (this.stadium) this.stadium.show = ['fly', 'vs', 'win'].includes(this.mode) ? 1 : 0;
    this.camT += dt; const t = this.camT, o = this.camO || {}, p = this._cp || (this._cp = V()), l = this._cl || (this._cl = V()); let k = 5, fov = 40; const asp = this.w / this.h; const P = m && m.P;
    this.nr = .15;
    switch (this.mode) {
      case 'play': {
        if (this.fp) { fov = this.fp.mira(dt, m, p, l); this.nr = .12; this.rollT = clamp(m.yo.vx * m.yo.side, -7, 7) * -.0035; k = 26; break; }
        if (m.coop) { const q = m.yo, w = m.all[2], s = q.side, port = clamp(1.25 - asp, 0, .7); p.set((q.x + w.x) * .28, 7.6 + port * 5, (28 + port * 6) * s); l.set((q.x + w.x) * .2, 1.0, 1.2 * s); fov = 30 + port * 20 - (m.slow > 0 ? 3 : 0); k = 4.5; this.nr = 11.4 + port * 6; this.rollT = 0; break; }
        if (m.two) { const s = P[0].side, q = m.yo, w = m.all[1]; p.set((q.x + w.x) * .16, 8.6, Math.min(27, Math.max(q.v, 11.4) + 11.4) * s); l.set((q.x + w.x) * .12, .9, -.6 * s); fov = 42; k = 4.5; this.rollT = 0; break; }
        if (m.arc) { const q = P[0]; p.set(q.x * .62, 3.75 + Math.max(0, 1.25 - asp) * 4, Math.max(q.v, 11.4) + 7.8 + Math.max(0, 1.25 - asp) * 7); l.set(q.x * .42, .95, -1); fov = 41 + Math.max(0, 1.25 - asp) * 22 - (m.slow > 0 ? 6 : 0); k = 5; this.rollT = 0; break; }
        const a = m.yo, s = a.side, u = a.u, bu = clamp(m.ball.x * s, -6, 6), portrait = clamp(1.25 - asp, 0, .7);
        // Teleobjetivo: la cámara se aleja y cierra el ángulo, así el rival se ve casi el doble de grande y tú igual
        const back = Math.min(38, Math.max(a.v, 11.2) + 16.2); p.set((u * .64) * s, 6.7 + portrait * 5 + Math.max(0, a.v - 12) * .12, (back + portrait * 6) * s); l.set((u * .40 + bu * .08) * s, 1.05 - portrait * 1.2, 1.5 * s); k = 5; const ht = m.phase === 'rally' ? m.heat : 0; p.y -= ht * .4; fov = (m.doble ? 29.4 : 27.4) + portrait * 20 - ht * 1.2 - (m.slow > 0 ? 4 : 0); this.nr = 11.4 + portrait * 6; this.rollT = clamp(a.vx * s, -7, 7) * -.0045 * (1 + ht); if (m.slow > 0) { k = 9; this.rollT += (m.lastShot && m.lastShot.target.x > 0 ? 1 : -1) * .05; } if (m.jefe) { p.y += .3; p.z += 1.1 * s; l.y += 2.2; fov += 10.2 - portrait * 5; } break;
      }
      case "menu": { const a = t * .045 + .55; const q = P[0]; void a; p.set(q.x + 1.2 + Math.sin(t * .2) * .5, 1.7 + Math.sin(t * .13) * .25, q.z - 4.6 + Math.sin(t * .17) * .4); l.set(q.x + (asp > 1 ? 1.15 : 0), 1.25, q.z + .3); fov = 40; k = 3.2; break; }
      case 'fly': { this.nr = 1; const f = smooth(t / (o.dur || 4)); p.set(lerp(-17, 1, f), lerp(13, 5.4, f), lerp(40, 21, f)); l.set(lerp(3, 0, f), lerp(3, 1.6, f), lerp(-20, -6, f)); fov = 52; k = 40; break; }
      case 'face': { const a = P[o.i], s = a.side; const q = t * .1; p.set(a.x + Math.sin(.42 + q) * 3.5 * s, 1.55, a.z - Math.cos(.42 + q) * 3.7 * s); l.set(a.x - (asp > 1 ? .55 * s : 0), 1.18, a.z); fov = 36; k = 40; break; }
      case 'vs': { const f = t * .16; p.set(4.6 - f, 1.35 + f * .2, -2.6 + f); l.set(0, 1.2, 0); fov = 46; k = 40; break; }
      case 'gig': { const f = smooth(clamp(t / (o.dur || 2.6), 0, 1)), G = this.av[1]; p.set(lerp(5.5, 3.2, f), lerp(1.6, 3.2, f), lerp(1.5, -1.5, f)); l.set(G.x || 0, lerp(3, 10.2, f), -21); fov = 56; k = 40; break; }
      case 'coin': { p.set(4.6 - t * .08, 1.75, 6.6); l.set(0, 1.15, 0); fov = 38; k = 40; break; }
      case 'change': { this.nr = .6; const f = t / 6; p.set(lerp(4.5, 6.2, f), 1.5 + f * .5, lerp(9.5, 6.5, f)); l.set(-3.4, 1, lerp(-1, 1, f)); fov = 40; k = 40; break; }
      case 'win': { this.nr = .6; if (o.i === 1 && this.av[1] && this.av[1].gig) { p.set(4 - t * .3, 2.4, 2); l.set(this.av[1].x, 9, -21); fov = 54; k = 40; break; } const a = P[o.i], n = o.near, q = n ? Math.sin(t * .35) * .6 : .5 + t * .24, D = n ? 4.3 : 4.9; p.set(a.x + Math.sin(q) * D, (n ? .75 : 1.1) + Math.sin(t * .3) * .2, a.z - Math.cos(q) * D * a.side); l.set(a.x, n ? 1.5 : 1.75, a.z); fov = n ? 52 : 48; k = 40; break; }
      case 'replay': { // Esquina alta detrás de quien gana el punto: entran la pista entera, los dos jugadores y la bola; en el golpe final se acerca un poco
        const b = this.ball.position, q = this.replay, e = q ? smooth(clamp(1 - (q.end - q.t - .4) / 1.4, 0, 1)) : 1, bz = clamp(b.z, -13, 13), bx = clamp(b.x, -5, 5), port = clamp(1.25 - asp, 0, .7), sg = -Math.sign(o.side || -1); if (!o.t0) { o.t0 = 1; this._ra = bz; this._rx = bx; const g = m && m.P[sg > 0 ? 0 : 1]; o.sx = g && g.x * 1 > 1.2 ? -1 : 1; } const sx = o.sx || 1; this._ra = damp(this._ra, bz, 3, dt); this._rx = damp(this._rx, bx, 3, dt); const y = this._ra * sg; p.set(sx * lerp(8.6, 7.2, e), lerp(6.4, 4.7, e) + port * 4, sg * (lerp(18.6, 16.4, e) + port * 8)); l.set(this._rx * .3 - sx * .9, lerp(.4, .9, e), sg * lerp(2.2, y * .34 + .8, .32)); fov = lerp(42, 37, e) + port * 12; k = 7; this.nr = .8; break; }
    }
    if (this.camCut) { this.cp.copy(p); this.cl.copy(l); this.fov = fov; this.camCut = false; } else { const e = 1 - Math.exp(-k * dt); this.cp.lerp(p, e); this.cl.lerp(l, e); this.fov = damp(this.fov, fov, 5, dt); }
    this.shakeK *= Math.exp(-dt * 9); this.cam.position.copy(this.cp); if (this.kv) { const k = this.kv, o = this.ko || (this.ko = V()); for (const a of ['x', 'y', 'z']) { k[a] += (-o[a] * 260 - k[a] * 20) * Math.min(dt, .03); o[a] += k[a] * Math.min(dt, .03); } this.cam.position.add(o); } if (this.shakeK > .001) { this.cam.position.x += Math.sin(this.t * 71) * this.shakeK; this.cam.position.y += Math.sin(this.t * 89) * this.shakeK; }
    { const f = LIT.uSun.value, T = this.stadium && this.stadium.T; if (T && T.sun) { const c = this.cp, l = this.cl; this.key(T.sun, c.x - l.x, c.z - l.z); } void f; }
    this.cam.lookAt(this.cl); this.roll = damp(this.roll || 0, (this.mode === 'play' && this.set().shake ? this.rollT || 0 : 0) + (this.ladeo || 0), 6, dt); if (Math.abs(this.roll) > .0005) this.cam.rotateZ(this.roll); this.punchK *= Math.exp(-dt * 7); const fv = this.fov - this.punchK * (this.mode === 'play' ? 4.5 : 7); if (Math.abs(this.cam.fov - fv) > .01 || this.cam.near !== this.nr) { this.cam.near = this.nr; this.cam.fov = fv; this.cam.updateProjectionMatrix(); }
  }
  shake(k) { if (this.set().shake && this.set().effects) this.shakeK = Math.max(this.shakeK, k); }

  /** Si el equipo no llega a 45 fotogramas por segundo, baja la nitidez poco a poco; la recupera si sobra margen */
  /** Si el equipo no llega al ritmo pedido se quita trabajo por pasos: menos gente y detalle a lo lejos, menos partículas y, si no basta, 30 imágenes por segundo. La nitidez no se toca nunca */
  tune(ms, goal = 17) { if (ms > 250 || this.lento) return; this.ta = this.ta ? this.ta * .96 + ms * .04 : ms; this.tn = (this.tn || 0) + 1; if (this.tn < 120) return; this.tn = 0; if (this.ta > goal * 1.22) { if (OJO.n < 3) OJO.n++; else if (this.ta > goal * 1.5) this.lento = true; } this.ta = 0; }
  /** Al cambiar de sitio se vuelve a probar con más detalle */
  alivia() { OJO.n = Math.max(OJO.b || 0, OJO.n - 1); this.lento = false; this.tn = -60; this.ta = 0; }
  // ---------- Fotograma ----------
  frame(dt, m, ui) {
    this.t += dt; tickRackets(this.t); if (this.stadium) { this.stadium.update(dt, this.t); if (dt > 0 && this.set().effects) this.stadium.spawn(this.F, dt, KF); if (this.esc) this.esc.update(dt); if (this.clima) this.clima.update(dt, m); if (m && m.ball) this.stadium.bz = m.ball.z; }
    if (this.replay) this.playReplay(dt); else if (m) this.live(dt, m, ui);
    this.camera(dt, m); if (this.fp) { const on = this.mode === 'play' && m && !this.replay; this.cam.layers[on ? 'disable' : 'enable'](1); this.F.ojos = this.pod.A.ojos = on ? this.cam.position : null; if (on) { this.cam.updateMatrixWorld(); this.fp.paso_(dt, m); } else this.fp.hide(); } mide(this.cam, this.lh || this.h); if (this.stadium) afina(this.stadium); this.draw(this.scene, this.cam);
  }
  /** La luz principal acompaña a la cámara: el sol queda detrás, pero las caras no se apagan */
  key(sun, dx, dz) { const v = LIT.uSun.value, l = Math.hypot(dx, dz) || 1, n = Math.hypot(sun[0], sun[2]) || 1, d = (sun[0] * dx + sun[2] * dz) / l / n, k = d < .2 ? .55 : 0; v.set(sun[0] / n * .62 + dx / l * k, sun[1] * 1.15, sun[2] / n * .62 + dz / l * k); const m = Math.hypot(v.x, v.z); if (m < .35) { v.x += -dz / l * .5; v.z += dx / l * .5; } v.normalize(); }
  /** Con la cámara casi quieta, encaja su posición a la rejilla de píxeles para que nada vibre */
  snap() { }
  live(dt, m, ui) {
    const sdt = dt * m.scale * (m.k || 1), b = m.ball, now = m.now + m.acc, st = this._s || (this._s = {});
    m.all.forEach((p, k) => {
      const i = p.idx, br = p.br, act = m.P[i] === p, srv = m.score.server === i && act, face = p.side > 0 ? 0 : Math.PI; st.x = p.x; st.z = p.z; st.vx = p.vx; st.vz = p.vz; st.face = face; st.now = now; st.swing = p.swing; st.prep = p.prep; st.prepSide = p.prepSide; st.sliding = p.sliding; st.mood = m.phase === 'dead' || m.phase === 'over' || m.phase === 'wait' ? p.mood : null; st.hurt = p.hurt ? now - p.hurt : -1; st.pose = srv && (m.phase === 'serve' || m.phase === 'toss') ? m.phase : 'ready'; st.tossT = m.toss ? now - m.toss.t0 : 0; st.ball = b; st.relaxed = m.phase === 'setup' || m.phase === 'walk' || m.phase === 'idle' || m.phase === 'wait'; st.freeFace = undefined;
      const c = br.ic && br.ic.ok ? br.ic : br.fc; st.expY = c && c.y ? c.y : 1; st.split = m.phase === 'rally' && m.lastHitter === 1 - i && act && (br.in ? now - (m.hitAt || 0) < .2 : now < (br.reactAt || 0)) ? 1 : 0;
      if (m.phase === 'walk' && p.speed > .4) { const a = Math.atan2(-p.vx, -p.vz); let d = a - face; d = Math.atan2(Math.sin(d), Math.cos(d)); st.freeFace = clamp(d, -3, 3); }
      const o = m.P[1 - i]; st.look = b.live || m.phase === 'toss' || (srv && m.phase === 'serve' && m.t < 1.1) ? b : this._l || (this._l = V(0, 0, 0)); if (st.look !== b) st.look.set(o.x, 1.5, o.z); if (m.phase === 'walk' || m.phase === 'over') st.look = null;
      let dk = 0; if (p.dive) { const q = now - p.dive.t; dk = q < .5 ? smooth(q / .15) : 1 - smooth((q - .5) / .28); } st.tilt = p.dive ? -p.dive.s * p.side * dk * 1.02 : 0; st.tiltY = dk * .1;
      st.dash = p.dashT > 0; st.chg = p.swing ? 0 : (br.in ? (br.pend ? p.chg : 0) : p.prep > .5 ? p.chg * .8 : 0); st.stun = m.broken === i && act && m.phase === 'rally' ? 1 : 0; this.av[k].update(Math.max(.0001, sdt), st); if (!this.av[k].gig) this.cuerpo(k, p, br, m, dt, st);
      { const w = p.swing, u = w ? now - w.tc : 9, W = this.sw[k], r = w && w.req, on = !!w && u > -.085 && u < .13 && m.phase !== 'over'; if (on && !W.on) { const c = w.sup ? SUPERS[w.sup].col : r && r.tech ? EL[r.tech].l : w.big ? '#ffd23a' : k === 0 && this.gear && this.gear.trail ? this.gear.trail.c[0] : 0; const mi = this.pod.de(p.data).c; if (c) W.u.c.value.set(c); else W.u.c.value.setRGB(...mi[1]); if (w.sup || w.big) W.u.w.value.set('#ffffff'); else W.u.w.value.setRGB(...mi[3]); } if (this.set().effects && this.av[k].group.visible) { this.av[k].edge(this._e1, this._e2); if (k === 0 && this.gear && this.gear.aura && dt > 0 && Math.random() < dt * 16) this.F.halito(this.gear.aura, (this._e1.x + this._e2.x) / 2, (this._e1.y + this._e2.y) / 2, (this._e1.z + this._e2.z) / 2); W.push(this._e1, this._e2, on, w && (w.sup || w.big) ? 1.5 : r && r.chg >= .99 ? 1.2 : w && w.kind === 'serve' ? 1.1 : .8, dt); } }
      if (p.dive && !this.av[k].gig) { const q = now - p.dive.t, g = (this.av[k].activo || this.av[k]).group; g.rotateOnWorldAxis(this._z || (this._z = V(0, 0, 1)), st.tilt); g.position.y += dk * .1; if (q > .12 && q < .3) this.puff(p.x + p.dive.s * p.side * .8, p.z, 2, .8); }
      // Pasos y derrapes
      const a = this.av[k]; if (a.gig) return; const ph = Math.floor(a.phase / Math.PI); if (ph !== a.lastStep) { a.lastStep = ph; if (p.speed > 1.2 && this.onStep) this.onStep(i, p.speed); if (this.surface === 'tierra' && p.speed > 3.5) this.puff(p.x, p.z, 2, .5); } if (p.dashT > 0) this.puff(p.x, p.z, 1, .7);
      if (p.sliding > .5 && !a.slid) { a.slid = true; if (this.onSlide) this.onSlide(i); if (this.surface === 'tierra') this.puff(p.x, p.z, 10, .9); } else if (p.sliding < .1) a.slid = false;
    });
    this.trailSup = m.lastShot && m.lastShot.sup && m.phase === 'rally' ? m.lastShot.sup : null; this.trailTech = m.phase === 'rally' && m.lastShot && m.lastShot.tech || null; this.heat = m.phase === 'rally' ? m.heat : 0; { const L = m.lastShot, on = m.phase === 'rally' && L; this.tk = on ? (L.fin ? 2.3 : L.weak ? .5 : .75 + (L.chg || 0) * .75) : 0; this.tint = on ? (L.fin ? '#ffd23a' : SPIN_COL[L.type] || '#f4ffa8') : '#f4ffa8'; } this.kindT = m.phase === 'rally' && m.lastShot ? { top: 1, flat: 2, slice: 3, smash: 2, serve: 2, volley: 2 }[m.lastShot.type] || 0 : 0; if ((this.trailSup || this.trailTech) && b.live && dt > 0 && this.set().effects) this.pod.rastro(m.P[m.lastHitter].data, b, dt, this.trailSup); if (this.trailSup && b.live && dt > 0 && this.set().effects) this.F.superWake(this.trailSup, b.x, b.y, b.z, b.vx, b.vy, b.vz, this.hdr(this.colS(m)), this.t); this.mine = m.lastHitter === 0 && m.P[0] === m.yo; this.setBall(b.x, b.y, b.z, b, dt * (m.k || 1)); this.fx(dt);
    // Halo, rastro elemental de la bola y energía del jugador preparado
    { const g = b.live && b.tech === 'desierto' ? b.tt : 0; const o = b.live && b.sup === 'sombra' && m.phase === 'rally' ? b.tt : 0; this.ball.visible = !(g > .16 || o > .16) || ((g || o) < .34 && Math.floor(this.t * 40) % 2 === 0); if (g > .16 || o > .16) this.tk = 0; this.oculta = o > .16; this.clones(b, m.phase === 'rally'); }
    { const L = m.lastShot, on = m.phase === 'rally' && L && this.set().effects, el = L ? L.tech || m.P[m.lastHitter]?.data.el : null, c = !on ? null : m.mod === 'bomba' ? (Math.sin(this.t * (m.fuse < 2 ? 40 : m.fuse < 4 ? 22 : 11)) > 0 ? '#ff3a1a' : '#ffd23a') : L.sup ? this.colS(m) : L.tech ? EL[L.tech].l : L.fin ? '#ffd27a' : this.heat > .45 ? '#ff9a4a' : null, H = this.halo; H.visible = !!c && !this.oculta; if (c) { H.position.copy(this.ball.position); H.quaternion.copy(this.cam.quaternion); H.u.c.value.set(c); H.scale.setScalar((L.sup ? .26 : L.tech ? .19 : L.fin ? .19 : .10 + this.heat * .08) * (Math.floor(this.t * 20) % 2 ? 1 : 1.15)); if (L.sup || L.tech) this.lightUp(c, b.x, Math.max(.5, b.y), b.z, L.sup ? 20 : 11); }
      const w = on && b.live && dt > 0 ? m.mod === 'bomba' && m.fuse < 3.5 ? 1 : (L.sup ? 1.5 : L.tech ? 1.25 : L.fin ? 1.1 : L.chg >= 1 ? .7 : 0) : 0; if (w) { const v = Math.hypot(b.vx || 0, b.vy || 0, b.vz || 0), n = w > 1 ? 2 : 1; for (let i = 0; i < n; i++) { const f = i / n * dt; this.F.wake(m.mod === 'bomba' && !L.tech ? 'fuego' : el, b.x - (b.vx || 0) * f, b.y - (b.vy || 0) * f, b.z - (b.vz || 0) * f, w); } void v; }
      if (dt > 0 && this.set().effects) m.all.forEach((p) => { const k = p.supOn ? 1.35 : p.techOn ? 1.1 : p.chg >= 1 && m.lastHitter !== p.idx ? .7 : 0; if (k && Math.random() < k * 34 * dt) this.F.aura(p.data.el, p.x, p.z, k); }); }
    // Bola entregada: estrella donde hay que ir a rematarla
    { const me = m.phase === 'rally' && m.yo.br.in && m.yo.br.rem, S = this.star; S.visible = !!me && this.mode === 'play'; if (S.visible) { const q = me; S.position.set(q.u * m.P[0].side, .02, q.v * m.P[0].side); S.u.t.value = this.t; S.scale.setScalar(1.35 + Math.sin(this.t * 7) * .05); } }
    // Mira y punto de bote
    const h = m.yo.br, show = this.set().reticle && h.in && this.mode === 'play'; let av = false, lv = false;
    if (show) {
      const I = h.in, s = m.yo.side;
      if ((m.phase === 'serve' || m.phase === 'toss') && m.server === m.yo) { const k = (I.ax + 1) / 2, u = m.score.right ? lerp(-3.8, -.32, k) : lerp(.32, 3.8, k); av = true; this.aim.position.set(u * s, .012, -(5.05 + .85 * (.3 + I.ay * .5)) * s); av = m.phase === 'toss'; }
      else if (m.phase === 'rally' && h.has) { const D = SHOTS[I.selected] ? SHOTS[I.selected].depth : SHOTS.top.depth; av = !!(h.planted && h.pend) || !!(m.yo.swing && !m.yo.swing.hit); this.aim.position.set(I.ax * 3.72 * COURT.W / COURT.SW * s, .012, -lerp(D[0], D[1], I.ay) * s); if (m.bounces === 0 && m.traj.b1 > 0) { lv = true; const i = m.traj.b1 * 3; this.land.position.set(m.traj.p[i], .012, m.traj.p[i + 2]); } }
    }
    this.aim.visible = av; this.aim2.visible = av; this.land.scale.setScalar(.27); if (av) { this.aim2.position.copy(this.aim.position); this.aim.scale.setScalar(.46 + Math.sin(this.t * 5) * .025); } this.land.visible = lv;
    this.vivo(m, sdt); if (m.arc) this.arcSync(m); if (m.jefe) { if (!this.jv) this.jv = new JefeVista(this, m); this.jv.sync(m, sdt); } if (m.phase === 'rally' || m.phase === 'dead' || m.phase === 'toss') this.record(b);
  }
  /** Todo lo que rodea al cuerpo: cintas del acelerón, energía de la carga y estrellas del aturdido */
  cuerpo(i, p, br, m, dt, st) {
    const fx = this.set().effects && dt > 0, A = this.dt2[i * 2], B = this.dt2[i * 2 + 1], on = fx && p.dashT > 0, E = EL[p.data.el], S = this.av[i].S, F = this.F, R = Math.random; A.u.c.value.set(this.av[i].dd.c); B.u.c.value.set(this.av[i].dd.c2); A.u.m.value = B.u.m.value = 2; A.push(p.x, 1.25 * S, p.z, on ? 2.4 : 0, .26, this.cam.position, dt); B.push(p.x, .55 * S, p.z, on ? 2.4 : 0, .20, this.cam.position, dt); if (!fx) return;
    { const a = this.av[i], q = a.dq, d = a.dd; if (on) suelta(F, d, p.x, p.z, p.vx, p.vz, S, dt, 0, (c) => this.hdr(c)); if (q.ev) { suelta(F, d, p.x, p.z, p.vx, p.vz, S, dt, q.ev, (c) => this.hdr(c)); if (q.ev === 2) F.dust(p.x, p.z, 4, EL[this.surface].d, 1); q.ev = 0; } }
    const k = st.chg; if (i === 0) { const H = this.halo2; H.visible = k > .08 && this.mode === 'play'; if (H.visible) { const c = p.techOn ? EL[p.data.el].l : p.supOn ? (ULTI[p.data.id] || SUPERS[p.data.sup.kind]).col : k >= 1 ? '#ffffff' : SPIN_COL[br.pend && br.pend.type] || '#ffd978'; H.position.x = p.x; H.position.z = p.z; H.scale.setScalar(.35 + .75 * k + (k >= 1 ? Math.sin(this.t * 22) * .05 : 0)); H.u.c.value.set(c); H.u.t.value = this.t * (1 + k * 3); } }
    if (k > .1 && R() < dt * (20 + 50 * k)) { this.av[i].edge(this._e1, this._e2); const c = this.hdr(k >= 1 ? '#ffffff' : p.data.el === 'aire' ? '#fff0c8' : EL[p.data.el].l); F.carga(this._e2.x, this._e2.y, this._e2.z, c, k); }
    if (st.stun) { const a = this.t * 5; for (let j = 0; j < 3; j++) if (R() < dt * 30) F.put(KF.astro, p.x + Math.cos(a + j * 2.09) * .42, 1.98 * S, p.z + Math.sin(a + j * 2.09) * .42, 0, 0, 0, .15, .22, [1, .85, .3], 0, 0, 1); }
    if (p.speed > 5 && this.av[i].phase && Math.floor(this.av[i].phase / Math.PI) !== this.av[i].ds) { this.av[i].ds = Math.floor(this.av[i].phase / Math.PI); F.put(KF.humo, p.x - p.vx * .05, .08, p.z - p.vz * .05, -p.vx * .18, .5, -p.vz * .18, .13, .4, EL[this.surface].d, 1.8, 0, 2); }
  }
  // ---------- Rompebloques y Dianas ----------
  arcClear() { if (!this.arcG) return; this.arcG.traverse((o) => { if (o.geometry && !o.geometry.userData.keep) o.geometry.dispose(); }); this.arcG.removeFromParent(); this.arcG = null; this.arcM = null; }
  arcGeo(k) {
    const C = this._ag || (this._ag = {}); if (C[k]) return C[k]; const b = new Sculpt(), P = 'pelvis', [t, a, c] = k.split('|'), w = WALL.w / 2 - .025, h = WALL.h / 2 - .025, bx = (p, s, q, o) => b.box(P, p, s, q, o);
    if (t === 'b') { const hp = +c; if (a === 'oro') { bx([0, 0, 0], [w, h, .20], '#f0c048', { k: 2 }); bx([0, 0, .19], [w * .55, h * .5, .05], '#ffe07c', { k: 2 }); for (const s of [-1, 1]) bx([s * w * .78, 0, .19], [.05, h * .7, .04], '#b8762a', { k: 2 }); } else if (a === 'bomba') { bx([0, 0, 0], [w, h, .20], '#2a2440', {}); b.ell(P, [0, 0, .20], [.17, .17, .10], '#ff5a2a', { k: 4, sides: 10, n: 6 }); for (let i = 0; i < 4; i++) { const u = i * 1.57 + .785; bx([Math.cos(u) * .26, Math.sin(u) * .20, .20], [.05, .05, .02], '#ffd23a', { k: 4 }); } } else if (hp > 1) { const M = hp > 2 ? ['#4a4468', '#6a6490', '#2f2a48'] : ['#a8aec8', '#d8dcec', '#6a6e90']; bx([0, 0, 0], [w, h, .22], M[0], { k: hp > 2 ? 0 : 2 }); bx([0, 0, .21], [w * .8, h * .66, .03], M[1], { k: hp > 2 ? 0 : 2 }); for (const s of [-1, 1]) for (const q of [-1, 1]) bx([s * w * .86, q * h * .8, .22], [.035, .035, .02], M[2], {}); } else { bx([0, 0, 0], [w, h, .18], a, {}); bx([-w * .35, h * .35, .17], [w * .45, .05, .02], '#fff0cf', {}); } }
    else { const R = [.92, .68, .62][+a], K = c === '1' ? ['#ffd23a', '#d64a46', '#fff6d0'] : ['#fff0cf', '#d64a46', '#ffd978']; [[1, 0, .05], [.68, 1, .09], [.36, 2, .13]].forEach(([r, i, z]) => b.lathe(P, [0, 0, 0], [[-.05, R * r * .98], [z, R * r]], K[i], { r: [Math.PI / 2, 0, 0], sides: 22 })); for (const s of [-1, 1]) bx([s * R * .55, -R - .16, -.04], [.04, .24, .04], '#7a4430', {}); }
    const g = b.geometry(); g.userData.keep = 1; return (C[k] = g);
  }
  arcSync(m) {
    if (!this.arcG) { this.arcG = new THREE.Group(); this.scene.add(this.arcG); this.arcM = new Map(); this.arcV = -1; this.am = this.am || charMat({ skinned: false, side: THREE.DoubleSide }); const b = new Sculpt(); b.plate('pelvis', [[-.30, 0], [0, .34], [.30, 0], [0, .10]], .06, '#ffd23a', { k: 4 }); this.arcA = new THREE.Mesh(b.geometry(), this.am); this.arcG.add(this.arcA); this.av[1].group.visible = false; }
    const L = m.arc === 'bloques' ? m.blocks : m.tg, M = this.arcM, col = ['#d64a46', '#ff9a3a', '#4f9ac0', '#8a6ac8'], el = this.surface; const RC = { agua: ['#d64a46', '#f0a04a', '#fff0cf', '#4fa8a0'], aire: ['#e86a5a', '#f8c060', '#6ab0e0', '#8a7ad0'], fuego: ['#ffd35c', '#ff8a2a', '#5aa0b8', '#c0a0e0'], tierra: ['#e8604a', '#f0c048', '#8ed88a', '#4a90b8'], cosmos: ['#ff6a9a', '#ffc85a', '#6ae0d8', '#a88af0'], hielo: ['#ee7060', '#f4bc58', '#ffffff', '#2e6a70'], neon: ['#ff3ca0', '#ffd23c', '#3ce8f0', '#58ffa8'], desierto: ['#d8433c', '#28a0a0', '#fff0cf', '#a05048'] }[el] || col;
    if (this.arcV !== m.ver) { this.arcV = m.ver; for (const [k, o] of M) if (!L.includes(k)) { o.removeFromParent(); M.delete(k); } for (const q of L) { const k = m.arc === 'bloques' ? `b|${q.k === 'ladrillo' ? RC[q.row] : q.k}|${q.hp}` : `t|${q.gold ? 2 : q.r > .8 ? 0 : 1}|${q.gold ? 1 : 0}`, G = this.arcGeo(k); let o = M.get(q); if (!o) { o = new THREE.Mesh(G, this.am); M.set(q, o); this.arcG.add(o); } else o.geometry = G; } }
    for (const [q, o] of M) { const a = m.now - q.t, s = m.arc === 'bloques' ? (a < .25 ? .4 + .6 * smooth(a / .25) : 1) : Math.min(1, smooth(a / .22)); o.position.set(q.x, q.y, WALL.z); o.scale.setScalar(s); o.rotation.z = a < .3 ? Math.sin(a * 60) * .05 * (1 - a / .3) : 0; if (m.arc !== 'bloques') o.rotation.y = a < .5 ? (1 - smooth(a / .5)) * 3 : Math.sin(this.t * 1.4 + q.x0) * .12; }
    const p = m.P[0], A = this.arcA; A.visible = this.aim.visible; if (A.visible) { const f = (p.z - WALL.z) / (p.z - this.aim.position.z || 1); A.position.set(clamp(p.x + (this.aim.position.x - p.x) * f, -4.2, 4.2), .10 + Math.abs(Math.sin(this.t * 7)) * .12 + (m.arc === 'bloques' ? 2.62 : 0), WALL.z + .35); A.rotation.z = m.arc === 'bloques' ? Math.PI : 0; if (m.arc === 'bloques') A.position.y += .4; }
  }
  /** Dos bolas de mentira que se abren hacia los lados y se deshacen al botar */
  clones(b, on) {
    if (!this.clon) { this.clon = [0, 1].map(() => { const o = new THREE.Mesh(this.ball.geometry, this.ball.material); o.visible = false; this.ball.parent.add(o); return o; }); }
    const f = on && b.live && b.sup === 'clones', h = Math.hypot(b.vx, b.vz) || 1; this.clon.forEach((o, i) => { o.visible = f; if (!f) return; const q = (i ? 1 : -1) * Math.min(2.3, b.tt * 3.4), y = Math.max(.06, b.y + Math.sin(b.tt * 7 + i * 2) * .10); o.position.set(b.x + b.vz / h * q, y, b.z - b.vx / h * q); o.quaternion.copy(this.ball.quaternion); o.scale.copy(this.ball.scale); if (this.set().effects && Math.random() < .7) this.F.superWake('clones', o.position.x, y, o.position.z, b.vx, b.vy, b.vz, this.hdr(SUPERS.clones.col), this.t); });
  }
  /** Firma del personaje al soltar su súper: figura, partícula y colores propios */
  firma(p, col) {
    if (!this.set().effects) return; const d = p.data, D = DASH[d.id] || DASH.marlo, n = [...d.id].reduce((a, c) => a * 31 + c.charCodeAt(0) >>> 0, 7), k = { humo: 'astro', gota: 'gota', chispa: 'destello' }[D.p] || D.p || 'astro', s = -p.side;
    this.F.firma(FIRMA[n % FIRMA.length], 4 + (n >> 5) % 5, KF[k] ?? KF.astro, p.x, 1.25, p.z + s * .4, 6 * -s, [this.hdr(col), this.hdr(d.pal ? d.pal[0] : d.racket[0]), this.hdr(d.racket[1])]);
  }
  setBall(x, y, z, b, dt) {
    const B = this.ball, d = this.cam.position.distanceTo(B.position), k = 1.6 * clamp(d / 13, 1, 2.3) * (b && b.live && b.sup === 'gigante' ? 1 + Math.min(1, b.tt * 3) * 3.4 : 1); B.position.set(x, Math.max(y, .033 * k), z); { const v = b && b.live ? Math.hypot(b.vx, b.vy, b.vz) : 0, q = this.t - (this.sqT || -9), sq = q < .09 ? 1 - .42 * (1 - q / .09) : 1, e = q < .09 ? 1 : 1 + Math.min(.95, Math.max(0, v - 13) * .034); if (e > 1.02 && this.set().effects) { this._bd = (this._bd || V()).set(b.vx, b.vy, b.vz).normalize(); B.quaternion.setFromUnitVectors(this._up || (this._up = V(0, 1, 0)), this._bd); B.scale.set(k / Math.sqrt(e), k * e, k / Math.sqrt(e)); this.stre = 1; } else { if (this.stre || q < .1) { B.rotation.set(0, 0, 0); this.stre = 0; } B.scale.set(k / Math.sqrt(sq), k * sq, k / Math.sqrt(sq)); } } if (b && !this.stre) { B.rotation.x += b.wx * dt * .25; B.rotation.z += b.wz * dt * .25; B.rotation.y += b.wy * dt * .2; }
    this.blob.position.set(x, .009, z); const s = clamp(1.25 - y * .13, .55, 1.25) * (k * .55 + .4); this.blob.scale.setScalar(s); this.blob.material.uniforms.k.value = clamp(.55 - y * .05, .2, .55); this.blob.visible = Math.abs(z) < 19 && Math.abs(x) < 10;
    const sp = this.trailSup, heat = this.heat || 0, U = this.trail.u; U.c.value.set(sp ? this.cS || SUPERS[sp].col : this.trailTech ? EL[this.trailTech].l : heat > .8 ? '#ff7a2a' : this.tint || '#f4ffa8'); if (sp || this.trailTech) { void 0; } { const g = this.mine && this.gear, t = g && g.trail; if (t && !sp && !this.trailTech) { U.c.value.set(t.c[Math.floor(this.t * (t.k || 6)) % t.c.length]); U.w.value.set(t.w); this.tk = Math.max(this.tk || 0, b && b.live ? 1.15 : 0); if (t.el && b && b.live && dt > 0 && this.set().effects && Math.random() < dt * 34) this.F.wake(t.el, x, y, z, .6); } else U.w.value.set(g && g.tint ? g.tint : '#ffffff'); } U.e.value = sp || this.trailTech ? 1 : .45; U.m.value = this.trailTech ? 1 : sp ? (sp === 'rayo' || sp === 'zigzag' || sp === 'petardo' ? 2 : sp === 'patin' || sp === 'bumeran' ? 3 : 1) : this.kindT || 0;
    this.trail.push(x, Math.max(y, .033 * k), z, b && b.live && !this.oculta && this.set().effects ? (sp ? 2.4 : this.trailTech ? 2.1 : (this.tk || 0) + heat * .6) : 0, (sp ? .30 : this.trailTech ? .24 : this.kindT ? .13 + Math.min(.05, heat * .06) : .06) * Math.min(1.5, k * .7), this.cam.position, dt);
  }
  fx(dt) {
    if (this.ivT > 0) this.ivT -= dt; if (this.foT > 0) this.foT -= dt; this.fuegos(dt); this.F.step(dt); this.pod.A.step(dt); this.X.step(dt); this.U.step(dt); if (this.lines > 0) this.lines = Math.max(0, this.lines - dt * 2.4); if (this.palT > 0) this.palT -= dt; this.gk = (this.gk || 0) * Math.exp(-dt * 7); LIT.uGlow.value.w = this.gk > .05 ? this.gk : 0; this.flashK *= Math.exp(-dt * 9);
    for (const m of this.shocks) if (m.visible) { const u = m.userData; u.t += dt; const q = u.t / .55; if (q > 1) { m.visible = false; continue; } m.scale.setScalar(u.k * (.5 + 2.7 * (1 - (1 - q) ** 3))); m.u.t.value = q; }
  }
  project(x, y, z, out) { const v = this._pv || (this._pv = V()); v.set(x, y, z).project(this.cam); out.x = (v.x + 1) / 2 * this.w; out.y = (1 - v.y) / 2 * this.h; out.ok = v.z < 1; return out; }

  // ---------- Repetición ----------
  record(b) { const R = this.rec, i = R.i; if (this.t - (this.recT || 0) < 1 / 62) return; this.recT = this.t; R.t[i] = this.t; R.b[i * 3] = b.x; R.b[i * 3 + 1] = b.y; R.b[i * 3 + 2] = b.z; for (let j = 0; j < this.av.length; j++) R.p.set((this.av[j].activo || this.av[j]).P, (i * 4 + j) * POSE_N); R.i = (i + 1) % R.n; R.len = Math.min(R.n, R.len + 1); }
  startReplay(sec, side, alt) { const R = this.rec; if (R.len < 60) return false; let last = (R.i - 1 + R.n) % R.n, len = R.len; const fin = Math.min(R.t[last], (this.recEnd || R.t[last]) + .7); while (len > 60 && R.t[last] > fin) { last = (last - 1 + R.n) % R.n; len--; } const end = R.t[last]; if (len < 45) return false; let k = 1; while (k < len && end - R.t[(last - k + R.n) % R.n] < sec) k++; this.replay = { i: (last - k + 1 + R.n) % R.n, left: k - 1, t: R.t[(last - k + 1 + R.n) % R.n], end }; this.prevMode = [this.mode, this.camO]; this.setCam('replay', { side, alt }); document.body.classList.add('repe'); this.ringM.visible = this.aim.visible = this.aim2.visible = this.land.visible = this.star.visible = false; return true; }
  playReplay(dt) {
    const R = this.rec, q = this.replay; q.t += dt * (q.end - q.t < 1.3 ? .42 : .85); while (q.left > 1 && R.t[(q.i + 1) % R.n] < q.t) { q.i = (q.i + 1) % R.n; q.left--; } const a = q.i, b = (a + 1) % R.n, f = clamp((q.t - R.t[a]) / (R.t[b] - R.t[a] || 1), 0, 1);
    this.setBall(lerp(R.b[a * 3], R.b[b * 3], f), lerp(R.b[a * 3 + 1], R.b[b * 3 + 1], f), lerp(R.b[a * 3 + 2], R.b[b * 3 + 2], f), null, dt); this.ball.scale.multiplyScalar(1.35);
    for (let k = 0; k < this.av.length; k++) { const A = (a * 4 + k) * POSE_N, B = (b * 4 + k) * POSE_N; for (let i = 0; i < POSE_N; i++) this._p[i] = lerp(R.p[A + i], R.p[B + i], f); { const g = R.p[A + 1], d = R.p[B + 1] - g; this._p[1] = g + Math.atan2(Math.sin(d), Math.cos(d)) * f; } this.av[k].apply(this._p); if (this.av[k].par) this.av[k].sigue(this._p); } if (q.left <= 1) this.endReplay();
  }
  endReplay() { document.body.classList.remove('repe'); if (!this.replay) return; this.replay = null; this.setCam(this.prevMode[0], this.prevMode[1]); if (this.onReplayEnd) this.onReplayEnd(); }

  // ---------- Sala de selección ----------
  showroom() {
    const s = this.room = new THREE.Scene(), b = new Sculpt(); b.lathe('pelvis', [0, 0, 0], [[-.42, 1.18], [-.30, 1.22], [-.12, 1.10], [-.02, 1.30], [0, 1.30], [.001, .01]], (a, t) => (t > .5 ? '#5a4a78' : '#3a2f5c'), { sides: 34 }); b.lathe('pelvis', [0, 0, 0], [[-.05, 1.315], [-.02, 1.33]], '#ffdc98', { sides: 34, k: 2, cap0: 0, cap1: 0 }); this.disc = new THREE.Mesh(b.geometry(), charMat({ skinned: false, side: THREE.DoubleSide })); s.add(this.disc);
    this.rcam = new THREE.PerspectiveCamera(30, 1, .1, 60); this.ra = null; this.rt = 0;
  }
  /** Fondo de la sala: el paisaje de la nación del personaje, desenfocado */
  async setRoom(el) { if (el === 'glam') el = 'neon'; if (el === 'runa') el = 'setas'; if (el === 'loto') el = 'templo'; if (this.roomK === el) return; this.roomK = el; let b; try { b = await backdrop(el); } catch (e) { console.error(e); this.roomK = null; return; } if (this.roomK !== el) { b.dispose(); return; } if (this.bd) this.bd.dispose(); this.bd = b; this.room.add(b.sky); }
  async showPlayer(d, gear) { const k = gear ? [gear.id, gear.coat, gear.skin, gear.cele && gear.cele.k].join() : ''; this.want = d; if (this.ra && this.ra.d === d && this.rk === k) return; try { await loadChars([conRopa(d.id, gear ? gear.skin : 0)]); } catch (e) { console.error(e); return; } if (this.want !== d || (this.ra && this.ra.d === d && this.rk === k)) return; if (this.ra) this.ra.dispose(); this.hideTrophy(); this.hideRacket(); this.rk = k; this.ra = new Avatar(d, gear ? { racket: gear, skin: gear.skin || 0, cele: gear.cele ? gear.cele.k : null } : {}); this.room.add(this.ra.group); this.setRoom(d.el); this.rt = 0; this.rs = { x: 0, z: 0, vx: 0, vz: 0, face: Math.PI, now: 0, swing: null, prep: 0, prepSide: 1, pose: 'ready', sliding: 0, ball: null, par: 1 }; }
  /** Trofeo en la peana; tier = metal según la dificultad */
  showTrophy(id, tier) { this.hidePlayer(); this.tro = trophy(id, tier); this.tro.scale.setScalar(1.55); this.room.add(this.tro); this.setRoom(id); }
  hideTrophy() { if (this.tro) { this.tro.userData.dispose(); this.tro.removeFromParent(); this.tro = null; } }
  /** Entrega: el trofeo se sujeta sobre la cabeza del campeón */
  giveTrophy(id, tier) { this.takeTrophy(); const a = this.av[0], t = trophy(id, tier); this.gt = t; t.scale.setScalar(.62); a.group.add(t); t.userData.shade.visible = false; a.racket.visible = false; const O = a.O; t.position.set(0, O.dy + 2.02, -.2); }
  takeTrophy() { if (this.gt) { this.gt.userData.dispose(); this.gt.removeFromParent(); this.gt = null; } }
  /** Raqueta en primer plano, en la armería */
  showRacket(id, coat, el) { this.limpiaFx(); this.hidePlayer(); const g = racketGeo(id, coat), G = new THREE.Group(), I = new THREE.Group(), m = this.rmat || (this.rmat = racketMat()); I.add(new THREE.Mesh(g.g, m), new THREE.Mesh(g.s, stringMat(g.str))); const c = new THREE.Mesh(g.cg, m); c.position.set(0, -.235, .01); const cd = new Sculpt(); cd.tube('pelvis', [[0, -.165, 0], [.006, -.20, .01], [0, -.236, .01]], .0065, g.charm.c2, { sides: 5, n: 5 }); I.add(new THREE.Mesh(cd.geometry(), m)); c.scale.setScalar(1.35); I.add(c); I.position.y = -.24; G.add(I); G.userData = { c, I }; G.position.y = 1.16; G.scale.setScalar(2.35); this.rk3 = G; this.room.add(G); this.disc.visible = false; this.setRoom(el); this.rt = 0; }
  hideRacket() { if (this.rk3) { this.rk3.removeFromParent(); this.rk3 = null; this.disc.visible = true; } }
  limpiaFx() { this.pvFx = null; if (this.Fr) for (let i = 0; i < 60; i++) this.Fr.step(.1); }
  hidePlayer() { this.want = null; this.pvMood = null; this.pvFx = null;  this.limpiaFx(); this.hideTrophy(); this.hideRacket(); if (this.ra) { this.ra.dispose(); this.ra = null; } }
  /** rect: zona libre de la interfaz donde se encuadra al tenista */
  frameRoom(dt, rect) { OJO.k = 1e9;
    this.t += dt; tickRackets(this.t); if (this.rk3) { this.rt += dt; const G = this.rk3; G.rotation.y = Math.sin(this.rt * .55) * 1.05; G.rotation.z = -.16 + Math.sin(this.rt * .8) * .03; G.userData.c.rotation.z = .16 + Math.sin(this.rt * 2.1) * .22; } const s = this.rs, a = this.ra; if (a) {
      this.rt += dt; s.now += dt; const cyc = this.rt % 8; s.relaxed = cyc >= 4.6 && !s.swing;
      if (!this.pvMood && cyc > 5 && cyc < 5.1 && !s.swing) { const seq = ['top', 'serve', 'bh', 'slice', 'volley']; const k = seq[Math.floor(this.rt / 8) % 5]; const h = k === 'bh' || k === 'slice' ? -1 : 1, X = k === 'serve' ? .2 : .82 * h; s.swing = { kind: k === 'serve' ? 'serve' : h > 0 ? 'fh' : 'bh', shot: k === 'bh' ? 'top' : k, anim: k === 'bh' ? 'top' : k, tc: s.now + .5, c: { x: -X * a.hand, y: k === 'serve' ? 2.75 : 1.02, z: .5 }, h }; }
      if (s.swing && s.now > s.swing.tc + .7) s.swing = null; s.mood = this.pvMood ? { k: this.pvMood, t: s.now - (this.rt % 5) } : cyc < 4.6 ? { k: 'pose', t: s.now - cyc - .3 } : null; s.face = Math.PI + .25 + Math.sin(this.rt * .35) * .3; s.look = null; a.update(dt * .8, s); if (/^gemelos/.test((a.d && a.d.id) || '')) a.group.position.x -= .24; { const e = this.pvFx; if (e || this.Fr) { if (!this.Fr) this.Fr = new Fx(this.room, 260); if (e) { a.edge(this._e1, this._e2); const X = (this._e1.x + this._e2.x) / 2, Y = e[0] === 'golpe' ? 1.35 : (this._e1.y + this._e2.y) / 2, Z = (this._e1.z + this._e2.z) / 2; if (e[0] === 'aura') { if (Math.random() < dt * 22) this.Fr.halito(e[1], X, Y, Z); } else { this.pvT = (this.pvT || 0) - dt; if (this.pvT < 0) { this.pvT = .85; this.Fr.capricho(e[1], X, Y, Z, .9, 0, .2, .4); } } } this.Fr.step(dt); } }
    }
    const w = this.w, h = this.h, c = this.rcam; c.aspect = w / h; const R = rect || { x: 0, y: 0, w, h }; const k = Math.min(R.w * 1.7, R.h) / h; const ty = this.tro && !this.ra ? .95 : 1.16; c.position.set(0, ty + .15, 5.1 / clamp(k, .2, 1)); c.lookAt(0, ty, 0); if (this.tro) { this.tro.rotation.y += dt * .7; } c.setViewOffset(w, h, w / 2 - (R.x + R.w / 2), h / 2 - (R.y + R.h / 2), w, h); c.updateProjectionMatrix(); const P = this.post, T = this.bd && this.bd.T, sx = this.palT, lx = this.lines, px = this.punchK; if (T) { setLight(T); P.pal(this.bd.id); LIT.uSun.value.set(-.55, .62, .62).normalize(); } LIT.uGlow.value.w = 0; LIT.uTime.value = this.t; this.palT = 0; this.lines = 0; this.punchK = 0; this.draw(this.room, c); this.palT = sx; this.lines = lx; this.punchK = px; if (this.stadium) { setLight(this.stadium.T); P.pal(this.stadium.id); if (this.clima) this.clima.on = ''; } else if (this.pzOn) P.pal('plaza');
  }
}
export { COURT };
