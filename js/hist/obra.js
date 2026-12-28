// Taller de los lugares de la historia: piezas de caras planas, materiales pintados a píxeles (sillería, teja, madera, yeso…), sombras del suelo en un mapa y cámara al hombro.
import * as THREE from 'three';
import { parte } from '../lod.js';
import { Build } from '../court.js';
import { LIT, NOISE, BAY, worldMat } from '../px.js';
const PI = Math.PI, C = new THREE.Color(), V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), clamp = (v, a, b) => Math.max(a, Math.min(b, v)), giro = (d) => Math.atan2(Math.sin(d), Math.cos(d));
/** Materiales: el número viaja en cada vértice y el sombreador dibuja la textura en píxeles de 4,5 cm */
export const MT = { liso: 0, sillar: 10, ladrillo: 11, tabla: 12, tablaH: 13, teja: 14, yeso: 15, tela: 16, paja: 17, hoja: 18, metal: 19, viga: 20, vigaH: 21, roca: 22, arena: 23, marmol: 24, oro: 25, tapiz: 26 };

export class Obra extends Build {
  constructor() { super(); this.pila = []; this.ry = 0; this.M = this.rest.pelvis; this.murs = []; }
  /** Todo lo que se construya dentro queda colocado en (x, y, z) y girado ry */
  en(x, y, z, ry, f) { const a = this.rest.pelvis, r0 = this.ry; this.rest.pelvis = a.clone().multiply(new THREE.Matrix4().makeRotationY(ry).setPosition(x, y, z)); this.ry += ry; f(this); this.rest.pelvis = a; this.ry = r0; }
  pt(x, y, z) { return V(x, y, z).applyMatrix4(this.rest.pelvis); }
  _v(p, n, c, id, k, mt) { const D = this.d; D.p.push(p.x, p.y, p.z); D.n.push(n.x, n.y, n.z); D.c.push(c.r, c.g, c.b); D.k.push(id, k, 1, mt); return D.p.length / 3 - 1; }
  /** Cara plana de tres o más puntos, en orden antihorario vista de frente */
  cara(P, col, mt = 0, o = {}) { const q = P.map((p) => (p.isVector3 ? p : this.pt(...p))), n = V().subVectors(q[1], q[0]).cross(V().subVectors(q[2], q[0])).normalize(), id = o.id || this.id(); C.set(col); const c = C.clone(), i = q.map((p) => this._v(p, n, c, id, o.k || 0, mt)); for (let j = 1; j + 1 < i.length; j++) this.d.i.push(i[0], i[j], i[j + 1]); return id; }
  /** Caja de aristas vivas. y es la base. o: {r: [x,y,z] giro, tx/tz: cuánto estrecha arriba, k: 4 luz propia, sin: caras que no se ven} */
  c(x, y, z, w, h, d, col, mt = 0, o = {}) {
    const a = w / 2, b = d / 2, u = a * (1 - (o.tx || 0)), v = b * (1 - (o.tz ?? o.tx ?? 0)), R = o.r ? new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(...o.r)) : null, id = o.id || this.id(), f = (X, Y, Z) => { const p = V(X, Y, Z); if (R) { p.y -= h / 2; p.applyMatrix4(R); p.y += h / 2; } return p.add(V(x, y, z)).applyMatrix4(this.rest.pelvis); };
    const A = [f(-a, 0, b), f(a, 0, b), f(a, 0, -b), f(-a, 0, -b)], B = [f(-u, h, v), f(u, h, v), f(u, h, -v), f(-u, h, -v)], S = o.sin || '', q = { ...o, id }, t = o.top || col, m2 = o.mt2 ?? mt;
    if (!S.includes('s')) this.cara([A[0], A[1], B[1], B[0]], col, mt, q); if (!S.includes('e')) this.cara([A[1], A[2], B[2], B[1]], col, mt, q); if (!S.includes('n')) this.cara([A[2], A[3], B[3], B[2]], col, mt, q); if (!S.includes('o')) this.cara([A[3], A[0], B[0], B[3]], col, mt, q); if (!S.includes('t')) this.cara([B[0], B[1], B[2], B[3]], t, m2, q); if (S.includes('b')) this.cara([A[3], A[2], A[1], A[0]], col, mt, q); return id;
  }
  /** Tejado a dos aguas con la cumbrera a lo largo de x. Aleros al y fondo por debajo */
  tej(x, y, z, w, h, d, col, o = {}) {
    const a = w / 2 + (o.al ?? .4), b = d / 2 + (o.fr ?? .5), e = o.g ?? .16, id = this.id(), dy = -h * (b - d / 2) / (d / 2), P = (X, Y, Z) => [x + X, y + Y, z + Z], mt = o.mt ?? MT.teja;
    this.cara([P(-a, dy, b), P(a, dy, b), P(a, h, 0), P(-a, h, 0)], col, mt, { id }); this.cara([P(a, dy, -b), P(-a, dy, -b), P(-a, h, 0), P(a, h, 0)], col, mt, { id }); const i2 = this.id(), v = o.v || '#5a3428'; for (const s of [1, -1]) { const X = s * a, q = [P(X, dy - e, b), P(X, h - e * 1.2, 0), P(X, h, 0), P(X, dy, b)], r = [P(X, h - e * 1.2, 0), P(X, dy - e, -b), P(X, dy, -b), P(X, h, 0)]; for (const L of [q, r]) this.cara(s > 0 ? [...L].reverse().slice() : L, v, MT.viga, { id: i2 }); }
    this.cara([P(-a, dy - e, b), P(a, dy - e, b), P(a, dy, b), P(-a, dy, b)], v, 0, { id: i2 }); this.cara([P(a, dy - e, -b), P(-a, dy - e, -b), P(-a, dy, -b), P(a, dy, -b)], v, 0, { id: i2 }); this.cara([P(-a, h - e * 1.2, 0), P(a, h - e * 1.2, 0), P(a, dy - e, b), P(-a, dy - e, b)], v, MT.tabla, { id: i2 }); this.cara([P(a, h - e * 1.2, 0), P(-a, h - e * 1.2, 0), P(-a, dy - e, -b), P(a, dy - e, -b)], v, MT.tabla, { id: i2 });
    this.c(x, y + h - .06, z, a * 2 + .06, .16, .26, o.cu || col, 0); if (o.pi !== 0) for (const s of [1, -1]) { const X = x + s * w / 2, q = [[X, y, z + d / 2 * s], [X, y, z - d / 2 * s], [X, y + h - .02, z]]; this.cara(q, o.pc || '#e8d0b0', o.pm ?? MT.yeso); }
  }
  /** Tejado a cuatro aguas o aguja */
  aguja(x, y, z, w, h, d, col, o = {}) { const a = w / 2 + (o.al ?? .3), b = d / 2 + (o.al ?? .3), id = this.id(), r = (o.r || 0), T = [x, y + h, z], P = [[x - a, y, z + b], [x + a, y, z + b], [x + a, y, z - b], [x - a, y, z - b]]; void r; for (let i = 0; i < 4; i++) this.cara([P[i], P[(i + 1) % 4], T], col, o.mt ?? MT.teja, { id }); this.cara([P[3], P[2], P[1], P[0]], o.v || '#5a3428', MT.tabla); }
  /** Cuerpo de revolución: perfil [[y, r]…]. facet: caras planas */
  rev(x, y, z, P, col, mt = 0, o = {}) {
    const n = o.n || 12, id = o.id || this.id(), m = mt ? mt + (o.cu === 0 ? 0 : clamp(Math.max(...P.map((q) => q[1])) / 20, .04, .96)) : 0, fn = typeof col === 'function', a0 = o.a0 ?? 0, a1 = o.a1 ?? 2 * PI, sx = o.sx || 1, sz = o.sz || 1; const N = [];
    for (let i = 0; i < P.length; i++) { const A = P[Math.max(0, i - 1)], B = P[Math.min(P.length - 1, i + 1)], dy = B[0] - A[0], dr = B[1] - A[1], l = Math.hypot(dy, dr) || 1; N.push([dy / l, -dr / l]); }
    const rot = this.rest.pelvis; for (let i = 0; i + 1 < P.length; i++) { const dy = P[i + 1][0] - P[i][0], dr = P[i + 1][1] - P[i][1], l = Math.hypot(dy, dr) || 1, fl = [dy / l, -dr / l], s0 = N[i][0] * fl[0] + N[i][1] * fl[1] > .82 ? N[i] : fl, s1 = N[i + 1][0] * fl[0] + N[i + 1][1] * fl[1] > .82 ? N[i + 1] : fl; let pa = null; for (let j = 0; j <= n; j++) { const a = a0 + (a1 - a0) * j / n, S = Math.sin(a), K = Math.cos(a), sh = o.shape ? o.shape(a, i / (P.length - 1)) : 1, sh1 = o.shape ? o.shape(a, (i + 1) / (P.length - 1)) : 1; C.set(fn ? col(a, i, j) : col); const c = C.clone(), q = [s0, s1].map((e, k) => this._v(this.pt(x + S * P[i + k][1] * sx * (k ? sh1 : sh), y + P[i + k][0], z + K * P[i + k][1] * sz * (k ? sh1 : sh)), V(S * e[0], e[1], K * e[0]).transformDirection(rot), c, id, o.k || 0, m)); if (pa) this.d.i.push(pa[0], q[0], q[1], pa[0], q[1], pa[1]); pa = q; } } if (o.tapa) { const y1 = P[P.length - 1]; this.cara(Array.from({ length: n }, (_, j) => { const a = j / n * 2 * PI; return [x + Math.sin(a) * y1[1] * sx, y + y1[0], z + Math.cos(a) * y1[1] * sz]; }), typeof o.tapa === 'string' ? o.tapa : fn ? '#888' : col, o.mt2 ?? mt, { id, k: o.kt || 0 }); } return id;
  }
  /** Palo entre dos puntos */
  palo(a, b, r, col, mt = 0, n = 6, o = {}) { const A = this.pt(...a), B = this.pt(...b), T = V().subVectors(B, A).normalize(), X = Math.abs(T.y) > .9 ? V(1, 0, 0) : V(0, 1, 0), S = V().crossVectors(X, T).normalize(), U = V().crossVectors(T, S), id = o.id || this.id(), R = Array.isArray(r) ? r : [r, r]; C.set(col); const c = C.clone(); let pa = null; for (let j = 0; j <= n; j++) { const q = j / n * 2 * PI, N = S.clone().multiplyScalar(Math.cos(q)).addScaledVector(U, Math.sin(q)), e = [this._v(A.clone().addScaledVector(N, R[0]), N, c, id, o.k || 0, mt), this._v(B.clone().addScaledVector(N, R[1]), N, c, id, o.k || 0, mt)]; if (pa) this.d.i.push(pa[0], e[0], e[1], pa[0], e[1], pa[1]); pa = e; } }
  /** Arco de medio punto con dovelas: hueco de ancho w y arranque a h; grosor g y fondo d */
  arco(x, y, z, w, h, g, d, col, mt = 0, o = {}) { const r = w / 2, n = o.n || 9, c2 = o.c2 || col; if (h > 0) for (const s of [1, -1]) this.c(x + s * (r + g / 2), y, z, g, h, d, col, mt); for (let i = 0; i < n; i++) { const a0 = -PI / 2 + i / n * PI, a1 = -PI / 2 + (i + 1) / n * PI, f = (a, R, Z) => [x + Math.sin(a) * R, y + h + Math.cos(a) * R, z + Z], id = this.id(), cc = i % 2 ? c2 : col, R1 = r + g * (i === (n - 1) / 2 ? 1.25 : 1); this.cara([f(a0, r, d / 2), f(a1, r, d / 2), f(a1, R1, d / 2), f(a0, R1, d / 2)].reverse(), cc, 0, { id }); this.cara([f(a0, r, -d / 2), f(a1, r, -d / 2), f(a1, R1, -d / 2), f(a0, R1, -d / 2)], cc, 0, { id }); this.cara([f(a0, r, d / 2), f(a0, r, -d / 2), f(a1, r, -d / 2), f(a1, r, d / 2)].reverse(), cc, 0, { id }); this.cara([f(a0, R1, d / 2), f(a0, R1, -d / 2), f(a1, R1, -d / 2), f(a1, R1, d / 2)], cc, 0, { id }); } }
  /** Polígono plano con grosor, mirando a +z */
  pl(x, y, z, P, th, col, mt = 0, o = {}) { const L = new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(...(o.r || [0, 0, 0]))).setPosition(x, y, z), id = o.id || this.id(), f = (p, Z) => V(p[0], p[1], Z).applyMatrix4(L).applyMatrix4(this.rest.pelvis), n = P.length; let ar = 0; for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n]; ar += a[0] * b[1] - b[0] * a[1]; } const Q = ar > 0 ? P : [...P].reverse(), T = THREE.ShapeUtils.triangulateShape(Q.map((p) => new THREE.Vector2(...p)), []); C.set(col); const c = C.clone(), N = V(0, 0, 1).transformDirection(L).transformDirection(this.rest.pelvis), M = N.clone().negate(), A = Q.map((p) => this._v(f(p, th / 2), N, c, id, o.k || 0, mt)), B = o.solo ? null : Q.map((p) => this._v(f(p, -th / 2), M, c, id, o.k || 0, mt)); for (const [i, j, k] of T) { this.d.i.push(A[i], A[j], A[k]); if (B) this.d.i.push(B[i], B[k], B[j]); } if (!o.solo) for (let i = 0; i < n; i++) { const a = Q[i], b = Q[(i + 1) % n]; this.cara([f(a, -th / 2), f(b, -th / 2), f(b, th / 2), f(a, th / 2)], o.ce || col, 0, { id, k: o.k || 0 }); } return id; }
  /** Mueve con el viento los vértices creados desde k0. f(x, y, z): cuánto */
  viento(k0, f) { const D = this.d; for (let i = k0; i < D.p.length / 3; i++) D.w[i] = f(D.p[i * 3], D.p[i * 3 + 1], D.p[i * 3 + 2]); }
  get n() { return this.d.p.length / 3; }
  /** Reparte la malla en casillas para que solo se dibuje lo que se ve */
  trozos(S, lado = 14) {
    S.trz = []; parte(S, this.mesh(S.wm).geometry, S.wm, S.g, lado);
  }
}

// ---------- Material ----------
const TEX = `float mk=vQ.z-10.;if(mk>-.5){float fr=fract(vQ.z+.01)-.01;bool cu=fr>.025;mk=floor(mk+.02);vec3 upv=abs(n.y)>.94?vec3(0.,0.,1.):vec3(0.,1.,0.),tn=normalize(cross(upv,n)),bn=cross(n,tn);vec2 u=cu?vec2(atan(n.x,n.z)*max(.45,fr*20.),vP.y):vec2(dot(vP,tn),dot(vP,bn));float far=smoothstep(9.,34.,dst),nk=1.-far*.75;vec2 g=(floor(u*22.)+.5)/22.,tx=floor(u*22.);float r0=hs(tx*.37+3.1);
 if(mk<.5||mk>1.5&&mk<1.6){float ro=floor(g.y/.46),x=g.x+(mod(ro,2.)*.5+hs(vec2(ro,1.))*.3)*.95;vec2 ce=vec2(floor(x/.95),ro),f=vec2(fract(x/.95)*.95,fract(g.y/.46)*.46);float h=hs(ce+7.);q+=(h-.5)*.24;c*=.90+.18*hs(ce+3.);if(f.x<.05||f.y<.05)q-=.30*nk;else if(f.y>.41||f.x<.10)q+=.12*nk;if(r0>.93)q-=.12*nk;if(vP.y<1.3&&vn(g*2.1+5.)>.45+vP.y*.4)c=mix(c,vec3(.42,.50,.34),.5);}
 else if(mk<1.5){float ro=floor(g.y/.18),x=g.x+mod(ro,2.)*.18;vec2 ce=vec2(floor(x/.36),ro),f=vec2(fract(x/.36)*.36,fract(g.y/.18)*.18);q+=(hs(ce+2.)-.5)*.30;c*=.88+.22*hs(ce+9.);if(f.x<.045||f.y<.045)q-=.26*nk;}
 else if(mk<3.5){vec2 w=mk<2.5?g:g.yx;float k=floor(w.x/.27),f=fract(w.x/.27)*.27,h=hs(vec2(k,4.));q+=(h-.5)*.22;float gr=vn(vec2(w.x*23.+k*7.,w.y*1.6+h*9.));q+=(gr-.5)*.26*nk;if(f<.045)q-=.34*nk;float cl=fract(w.y/1.4+h);if(cl<.035&&abs(f-.15)<.03)q-=.3;}
 else if(mk<4.5){float ro=floor(g.y/.34);float x=g.x+mod(ro,2.)*.16;vec2 ce=vec2(floor(x/.32),ro),f=vec2(fract(x/.32)-.5,fract(g.y/.34));float h=hs(ce+1.);q+=(h-.5)*.26;c*=.88+.22*hs(ce+5.);float bo=.12+.42*f.x*f.x*4.*.5;if(f.y<bo)q-=.34*nk;else if(f.y<bo+.16)q+=.14*nk;if(abs(f.x)>.44)q-=.14*nk;if(h>.93)c=mix(c,vec3(.46,.54,.36),.5);}
 else if(mk<5.5){float a=vn(g*.8+3.),e=vn(g*1.7+11.);q+=(a-.5)*.20+(r0>.9?-.07:0.)*nk;if(abs(e-.5)<.012+.01*a&&a>.56)q-=.16*nk;float ba=vP.y-.9-vn(g*1.3)*.9;if(ba<0.)c=mix(c,c*vec3(.80,.74,.76),.75);if(vn(g*.55+21.)>.80){float ro=floor(g.y/.18),x=g.x+mod(ro,2.)*.18;vec2 f=vec2(fract(x/.36)*.36,fract(g.y/.18)*.18);c=mix(vec3(.66,.36,.30),vec3(.78,.46,.36),hs(vec2(floor(x/.36),ro)));if(f.x<.045||f.y<.045)q-=.2;}}
 else if(mk<6.5){q+=sin(g.x*5.+vn(g*.9)*4.)*.10;if(mod(tx.x+tx.y,2.)<1.)q-=.035*nk;}
 else if(mk<7.5){float k=hs(vec2(tx.x,floor(g.y*2.3+hs(vec2(tx.x,2.))*3.)));q+=(k-.5)*.42*nk;}
 else if(mk<8.5){float a=vn(g*4.6),e=vn(g*9.+4.);q+=(a-.5)*.60+(e-.5)*.34*nk;if(r0>.94)q+=.18*nk;}
 else if(mk<9.5){float a=vn(g*vec2(1.2,3.));q+=(a-.5)*.44;vec2 f=abs(fract(g/.6)-.5);if(max(f.x,f.y)<.07)q+=.3*nk;}
 else if(mk<11.5){vec2 w=mk<10.5?g:g.yx;float gr=vn(vec2(w.x*26.,w.y*1.4)),k=vn(w*vec2(9.,1.1)+3.);q+=(gr-.5)*.28*nk+(k-.5)*.14;if(vn(w*vec2(3.,2.)+9.)>.80)q-=.16*nk;}
 else if(mk<12.5){float a=vn(g*.35),e=vn(g*vec2(.9,.6)+a*4.),z=vn(vec2(g.x*.5,g.y*2.2)+7.),y=vn(g*3.1+2.);q+=(floor(e*5.)/5.-.4)*.40+(z-.5)*.26+(y-.5)*.16;if(abs(e-.5)<.02||abs(z-.52)<.018)q-=.26*nk;if(y>.72&&a>.5)c=mix(c,vec3(.42,.50,.36),.6);}
 else if(mk<13.5){q+=(vn(g*1.1)-.5)*.22+(r0>.92?.10:r0<.06?-.10:0.)*nk;}
 else if(mk<14.5){float a=vn(g*.9+vn(g*2.)*2.);q+=(vn(g*.6)-.5)*.12;if(abs(a-.5)<.018)q-=.14*nk;if(r0>.97)q+=.1*nk;}
 else if(mk<15.5){float y=reflect(-v,n).y+(vn(g*3.)-.5)*.3;q=y>.4?.96:y>.05?.74:y>-.35?.46:.30;}
 else{vec2 w=g/.5,f=fract(w)-.5;float d=abs(f.x)+abs(f.y);if(d<.18)q+=.26;else if(abs(d-.42)<.07)q-=.22;q+=sin(g.x*4.)*.05;}
}else q+=(vn(vP.xz*.9+vP.y*.7)-.5)*.10;q-=.20*(1.-smoothstep(0.,.55,vP.y))*step(abs(n.y),.6);q+=.05;float lz=lumb(vP,n);q+=lz*.34;c=mix(c,c*vec3(1.22,1.02,.70)+vec3(.06,.03,0.),min(.7,lz*.6));`;
/** Doce luces como mucho: las más cercanas a la cámara */
const LUZ = { uLz: { value: Array.from({ length: 10 }, () => new THREE.Vector4(0, -99, 0, 0)) }, uLk: { value: 1 } };
const LUZG = 'uniform vec4 uLz[10];uniform float uLk;float lumb(vec3 P,vec3 n){float s=0.;for(int i=0;i<10;i++){vec3 d=uLz[i].xyz-P;float r=dot(d,d);if(r<30.)s+=uLz[i].w*(.35+.65*max(0.,dot(n,d)/sqrt(r+.01)))*max(0.,1.-r/30.)/(1.+r*.42);}return s*uLk;}';
export function luces(S, dt) { if (!S.luz || !S.luz.length) return; S.lzT = (S.lzT || 0) - dt; if (S.lzT > 0) return; S.lzT = .25; const c = S.cam.p, l = S.cam.l, X = c.x + (l.x - c.x) * 1.2, Z = c.z + (l.z - c.z) * 1.2, L = S.luz.map((q) => [Math.hypot(q[0] - X, q[2] - Z), q]).sort((a, b) => a[0] - b[0]); LUZ.uLz.value.forEach((v, i) => { const q = L[i]; if (q && q[0] < 34) v.set(q[1][0], q[1][1], q[1][2], q[1][3]); else v.set(0, -99, 0, 0); }); }
export const matObra = (S, o = {}) => S.own_(worldMat({ side: THREE.DoubleSide, haze: S.T.haze, hz: o.hz, uniforms: LUZ, vert: 'w.xyz+=vec3(sin(uTime*2.3+position.z*1.7+position.y),.35*sin(uTime*3.1+position.x*2.+position.z),cos(uTime*1.9+position.x*1.3+position.y*2.))*aQ.w*.16;', decl: LUZG, frag: TEX }));

// ---------- Choques con piezas giradas ----------
export const obras = {
  /** Muro: caja girada con altura. Choca, da sombra y frena la cámara */
  mur(x, z, w, d, h = 4, ry = 0, o = {}) { const c = Math.cos(ry), s = Math.sin(ry); if (!o.libre) { if (Math.abs(ry % (PI / 2)) < .001) { const q = Math.abs(Math.sin(ry)) > .5; this.col.push([x, z, (q ? d : w) / 2, (q ? w : d) / 2]); } else this.col.push([x, z, w / 2, d / 2, c, s]); } if (h) this.som.push([x, z, w / 2, d / 2, c, s, h]); if (h > 1.9 && !o.fino) this.tap.push([x, z, w / 2, d / 2, c, s, h, o.y0 || 0]); },
  pil(x, z, r, h = 3, o = {}) { if (!o.libre) this.col.push([x, z, r]); if (h) this.som.push([x, z, r, h]); if (h > 1.9 && r > .55) this.tap.push([x, z, r, r, 1, 0, h, 0]); }
};
/** Saca (X, Z) de una caja girada */
export function sacaG(c, X, Z, r) { const dx = X - c[0], dz = Z - c[1], u = dx * c[4] - dz * c[5], v = dx * c[5] + dz * c[4], ox = c[2] + r - Math.abs(u), oz = c[3] + r - Math.abs(v); if (ox <= 0 || oz <= 0) return null; let a = u, b = v; if (ox < oz) a += Math.sign(u) * ox; else b += Math.sign(v) * oz; return [c[0] + a * c[4] + b * c[5], c[1] - a * c[5] + b * c[4]]; }

// ---------- Suelo con sombras en un mapa ----------
/** Dibuja en un lienzo la sombra que echa cada muro y una mancha suave al pie */
function mapaSombras(S, L) {
  const N = L > 120 ? 2560 : L > 75 ? 1536 : 1024, k = N / (2 * L), cv = document.createElement('canvas'); cv.width = cv.height = N; const x = cv.getContext('2d'); x.fillStyle = '#000'; x.fillRect(0, 0, N, N); const s = LIT.uSun.value.clone().set(...S.T.sun).normalize(), dx = -s.x / s.y, dz = -s.z / s.y, P = (a, b) => [(a + L) * k, (b + L) * k];
  const casco = (Q) => { Q.sort((a, b) => a[0] - b[0] || a[1] - b[1]); const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), H = []; for (const p of Q) { while (H.length > 1 && cr(H[H.length - 2], H[H.length - 1], p) <= 0) H.pop(); H.push(p); } const n = H.length + 1; for (let i = Q.length - 2; i >= 0; i--) { const p = Q[i]; while (H.length >= n && cr(H[H.length - 2], H[H.length - 1], p) <= 0) H.pop(); H.push(p); } H.pop(); return H; };
  const esq = (b, m = 0) => [[1, 1], [1, -1], [-1, -1], [-1, 1]].map(([i, j]) => { const u = i * (b[2] + m), v = j * (b[3] + m); return [b[0] + u * b[4] + v * b[5], b[1] - u * b[5] + v * b[4]]; });
  // La mancha del pie se pinta entera y se difumina una sola vez: hacerlo pieza a pieza tardaba más que construir la ciudad
  const cs = document.createElement('canvas'); cs.width = cs.height = N; const y = cs.getContext('2d'); y.fillStyle = 'rgb(0,130,0)'; for (const b of S.som) { y.beginPath(); if (b.length === 4) y.arc(...P(b[0], b[1]), (b[2] + .35) * k, 0, 7); else esq(b, .4).forEach((q, i) => (i ? y.lineTo(...P(...q)) : y.moveTo(...P(...q)))); y.fill(); }
  x.filter = 'blur(5px)'; x.drawImage(cs, 0, 0); x.filter = 'none'; x.globalCompositeOperation = 'lighter'; y.clearRect(0, 0, N, N); y.fillStyle = 'rgb(255,0,0)';
  for (const b of S.som) { const h = Math.min(b[b.length - 1], 13); let Q; if (b.length === 4) { Q = []; for (let i = 0; i < 12; i++) { const a = i / 12 * 2 * PI, X = b[0] + Math.sin(a) * b[2], Z = b[1] + Math.cos(a) * b[2]; Q.push(P(X, Z), P(X + dx * h, Z + dz * h)); } } else { Q = []; for (const [X, Z] of esq(b)) Q.push(P(X, Z), P(X + dx * h, Z + dz * h)); } y.beginPath(); casco(Q).forEach((q, i) => (i ? y.lineTo(...q) : y.moveTo(...q))); y.fill(); } x.drawImage(cs, 0, 0);
  const t = S.own_(new THREE.CanvasTexture(cv)); t.flipY = false; t.minFilter = THREE.LinearFilter; t.magFilter = THREE.NearestFilter; t.generateMipmaps = false; return t;
}
/** Funciones de ayuda para los suelos: s(p) piedra, l(p) losas… cada una deja color y tono */
const SUELOS = `float seg(vec2 p,vec2 a,vec2 b){vec2 d=b-a,q=p-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.));}float caja(vec2 p,vec2 c,vec2 s){vec2 d=abs(p-c)-s;return max(d.x,d.y);}
 void canto(vec2 p,vec3 a,vec3 b,inout vec3 c,inout float q){vec2 t=p*1.9,k=floor(t),f=fract(t);float m=9.,m2=9.;vec2 id=k;for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){vec2 g=vec2(float(i),float(j)),o=vec2(hs(k+g),hs(k+g+31.))*.62+.19;float d=length(g+o-f);if(d<m){m2=m;m=d;id=k+g;}else if(d<m2)m2=d;}float e=m2-m,h=hs(id+5.);c=mix(a,b,h);q=.60+(h-.5)*.26-m*.16;if(e<.11)q=.30;else if(e<.2)q-=.08;}
 void losa(vec2 p,vec2 s,vec3 a,vec3 b,inout vec3 c,inout float q){vec2 t=p/s;t.x+=mod(floor(t.y),2.)*.5;vec2 k=floor(t),f=fract(t)*s;float h=hs(k+3.);c=mix(a,b,h);q=.62+(hs(k+8.)-.5)*.22;if(min(f.x,f.y)<.055)q-=.30;else if(f.x<.11||f.y>s.y-.06)q+=.08;if(vn(p*1.6+h*20.)>.78&&abs(vn(p*2.7+h*9.)-.5)<.02)q-=.24;}
 void tabl(vec2 p,vec3 a,vec3 b,inout vec3 c,inout float q){float k=floor(p.y/.30),h=hs(vec2(k,2.)),x=p.x+h*3.;c=mix(a,b,hs(vec2(floor(x/2.4),k)));q=.60+(vn(vec2(p.x*1.5+h*9.,p.y*22.))-.5)*.24;if(fract(p.y/.30)*.30<.045||fract(x/2.4)*2.4<.045)q-=.30;}
 void arena(vec2 p,vec3 a,vec3 b,inout vec3 c,inout float q){float n=fb(p*.5);c=mix(a,b,n);q=.62+(vn(p*vec2(1.2,3.)+n*3.)-.5)*.22+(hs(floor(p*22.))>.94?-.10:0.);}
 void hierba(vec2 p,vec3 a,vec3 b,inout vec3 c,inout float q){float n=vn(p*.8),m=hs(floor(p*vec2(16.,8.)));c=mix(a,b,n);q=.56+(vn(p*3.4)-.5)*.34+(m>.90?.14:m<.1?-.12:0.);}`;
/** Los materiales del suelo se eligen primero y se calculan una sola vez al final: el sombreador queda diez veces más corto, compila antes y pesa menos en tarjetas flojas */
const TIPO = { canto: 1, losa: 2, tabl: 3, arena: 4, hierba: 5 };
export function difiere(s) {
  let o = '', i = 0; const re = /\b(canto|losa|tabl|arena|hierba)\(/g; let m;
  while ((m = re.exec(s))) {
    let d = 1, k = re.lastIndex, a = k; const P = []; for (; d; k++) { const ch = s[k]; if (ch === '(') d++; else if (ch === ')') { d--; if (!d) P.push(s.slice(a, k)); } else if (ch === ',' && d === 1) { P.push(s.slice(a, k)); a = k + 1; } }
    o += s.slice(i, m.index); const n = P.length; if (P[n - 2] === 'c' && P[n - 1] === 'q') { const L = m[1] === 'losa'; o += `{mP=${P[0]};${L ? `mS=${P[1]};` : ''}mA=${P[L ? 2 : 1]};mB=${P[L ? 3 : 2]};mT=${TIPO[m[1]]};mK=0.;mM=1.;mD=0.;}`; if (s[k] === ';') k++; } else o += s.slice(m.index, k); i = k; re.lastIndex = k;
  } o += s.slice(i);
  return o.replace(/\bc=mix\(c,/g, 'c_mix(').replace(/\bc\*=([^;]*);/g, 'mM*=$1;').replace(/\bc=([^;]*);/g, '{mA=$1;mT=0;mK=0.;mM=1.;mD=0.;mQ=.62;}').replace(/\bq\+=([^;]*);/g, 'mD+=$1;').replace(/\bq-=([^;]*);/g, 'mD-=$1;').replace(/\bq=([^;]*);/g, '{mQ=$1;mR=1;}').replace(/c_mix\(/g, 'mez(');
}
const DIFG = 'int mT=1,mR=0;vec2 mP=vec2(0.),mS=vec2(1.);vec3 mA=vec3(.5),mB=vec3(.5),mC=vec3(0.);float mK=0.,mM=1.,mD=0.,mQ=.62;void mez(vec3 a,float k){mC=a;mK=k;}', DIFM = 'if(mT==1)canto(mP,mA,mB,c,q);else if(mT==2)losa(mP,mS,mA,mB,c,q);else if(mT==3)tabl(mP,mA,mB,c,q);else if(mT==4)arena(mP,mA,mB,c,q);else if(mT==5)hierba(mP,mA,mB,c,q);else{c=mA;q=mQ;}q+=mD;c=mix(c,mC,mK)*mM;';
export function pisoObra(S, Z) {
  const uHi = { value: new THREE.Vector4(0, 0, 1.5, 0) }, uTap = { value: new THREE.Vector3(0, 0, 9) }, L = Z.plano || 50, sombra = { value: mapaSombras(S, L) }, mat = (suelo) => S.own_(new THREE.ShaderMaterial({ uniforms: { ...LIT, ...LUZ, tP: { value: S.pt }, tS: sombra, uHi, uTap, uHaze: { value: new THREE.Color(S.T.haze) } },
    vertexShader: 'varying vec3 w;void main(){w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',
    fragmentShader: `${LUZG}uniform vec3 uSun,uCool,uWarm,uTap,uHaze;uniform vec4 uHi;uniform float uTime;uniform sampler2D tS;varying vec3 w;${NOISE}${BAY}${SUELOS}${DIFG}
    void main(){vec2 p=(floor(w.xz*22.)+.5)/22.;vec3 c=vec3(.5),v=normalize(w-cameraPosition);float dst=length(w-cameraPosition),q=.62,glow=0.,sm=1.;${Z.coronas ? difiere(suelo) + DIFM : suelo}
    vec2 su=(w.xz/${L.toFixed(1)}+1.)*.5;vec2 sh=max(su.x,su.y)<1.&&min(su.x,su.y)>0.?texture2D(tS,su).rg:vec2(0.);q=mix(q,.6,smoothstep(16.,46.,dst)*.6);{float lz=lumb(w,vec3(0.,1.,0.));q+=lz*.30;c=mix(c,c*vec3(1.22,1.02,.70)+vec3(.06,.03,0.),min(.7,lz*.6));}
    if(uHi.w>.01){float d=length(w.xz-uHi.xy);float k=abs(d-uHi.z*(1.+.05*sin(uTime*4.)));if(k<.06){c=vec3(1.,.88,.5);glow=1.;}}
    if(uTap.z<.5){float d=abs(length(w.xz-uTap.xy)-.2-uTap.z*.7);if(d<.05){c=vec3(1.);glow=1.;}}
    vec3 dk=mix(c*.42,uCool,.42),md=mix(c*.72,uCool,.20),lt=mix(c,uWarm,.20)*1.08;vec3 o=q<.45?mix(dk,md,smoothstep(.22,.45,q)):q<.66?mix(md,c,smoothstep(.42,.60,q)):mix(c,lt,smoothstep(.68,.95,q));o*=1.-sh.g*.75*sm;if(sh.r*sm>.5)o=o*vec3(.70,.63,.80)+uCool*.05;if(glow>.5)o=c;o=mix(o,uHaze,1.-exp(-max(0.,dst-26.)*${(Z.hz ?? .0022).toFixed(4)}));gl_FragColor=vec4(min(o,vec3(1.)),0.);}` }));
  const pon = (geo, m) => { const g = S.add(geo.rotateX(-PI / 2), m); g.position.y = Z.py || 0; g.renderOrder = 1.1; m.depthFunc = THREE.LessDepth; g.frustumCulled = false; return m; };
  // Una zona grande reparte el suelo en coronas: cada una compila y dibuja solo lo suyo
  if (Z.coronas) for (const [r0, r1, s] of Z.coronas) { const m = pon(new THREE.RingGeometry(r0, r1, 72, 1), mat(Z.suelo + s)); if (!S.fm) S.fm = m; } else S.fm = pon(new THREE.PlaneGeometry(L * 2, L * 2), mat(Z.suelo));
}

// ---------- Cámara al hombro ----------
/** Sigue al jugador por detrás, se gira sola al doblar una esquina y se acerca si hay un muro */
export function camaraH(S, dt, asp) {
  const c = S.cam, p = S.pos, y0 = p.y || 0, Z = S.zo, o = S.oj || (S.oj = { y: p.face, p: .16, d: 5, m: 0, f: 0 }), por = Math.max(0, 1.2 - asp), v = Math.hypot(p.vx, p.vz); o.m -= dt; if (S.cut) { o.y = S.yaw0 ?? p.face; o.p = .16; o.d = 5; S.yaw0 = undefined; }
  if (o.m < 0 && v > .8 && !(S.jg && S.jg.alta)) { const d = giro(p.face - o.y); o.y = giro(o.y + d * (1 - Math.exp(-dt * (.35 + 1.55 * Math.abs(Math.sin(d))) * Math.min(1, v / 5) * (Math.abs(d) > 2.5 ? .15 : 1)))); if (o.m < -1.2) o.p += (.16 - o.p) * (1 - Math.exp(-dt * .8)); }
  const mu = Z.muneca, J = mu || (S.jg && S.jg.alta), IN = mu ? .98 : .82, D = mu ? 9.2 + por * 5 : J ? 8.6 + por * 3 : (Z.camd || 4.9) + por * 2.0, h = 1.52, te = typeof S.techo === 'function' ? S.techo(p.x, p.z) : S.techo;
  if (mu) { o.y = 0; o.m = -1; } let sy = Math.sin(o.y), cy = Math.cos(o.y);
  // Distancia libre hacia atrás con una inclinación dada
  const libre = (pi) => { const cp = Math.cos(pi), by = Math.sin(pi); let L = D; for (let t = .5; t <= D; t += .24) if (!mu && dentroMuro(S, p.x + sy * cp * t, p.z + cy * cp * t, y0 + h + .25 + by * t, .28)) { L = t - .3; break; } if (te && by > .01) L = Math.min(L, (te - y0 - .45 - h - .25) / by); return Math.max(.9, L); };
  // Con la espalda contra una pared, la cámara sube y mira desde arriba en vez de meterse en la nuca
  let L = libre(J ? IN : o.p + (o.e || 0)); { let ex = 0; if (!J) { const L0 = o.e ? libre(o.p) : L; if (L0 < D * .6) { let me = L0 + .5; for (const q of [.2, .4, .58]) { const w = libre(Math.min(.8, o.p + q)); if (w > me + .35) { me = w; ex = q; } if (w > D * .8) break; } } } o.e = (o.e || 0) + (ex - (o.e || 0)) * (1 - Math.exp(-dt * (ex > (o.e || 0) ? 7 : 2.2))); if (o.e < .004) o.e = 0; if (S.cut) { o.e = ex; L = libre(o.p + ex); } }
  if (!J && L < D * .4 && (o.m < 0 || S.cut)) { let me = L + .8, mg = 0; const y1 = o.y; for (const g of [.5, -.5, .95, -.95, 1.4, -1.4]) { const a = y1 + g, xs = Math.sin(a), zc = Math.cos(a), cp = Math.cos(o.p); let l = D; for (let t = .5; t <= D; t += .3) if (dentroMuro(S, p.x + xs * cp * t, p.z + zc * cp * t, y0 + h + .4, .28)) { l = t - .3; break; } if (l > me) { me = l; mg = g; } } if (mg) { if (S.cut) { o.y = giro(o.y + mg); o.e = 0; o.d = me; L = me; } else o.y = giro(o.y + Math.sign(mg) * Math.min(Math.abs(mg), dt * 2.2)); } }
  sy = Math.sin(o.y); cy = Math.cos(o.y); o.jp = J ? (o.jp ?? o.p) + (IN - (o.jp ?? o.p)) * (1 - Math.exp(-dt * 4)) : undefined; const pi = Math.min(J ? 1.2 : Math.max(.8, o.p), J ? o.jp : o.p + o.e), cp = Math.cos(pi), sp = Math.sin(pi), bx = sy * cp, by = sp, bz = cy * cp;
  o.d += (L - o.d) * (1 - Math.exp(-dt * (L < o.d ? 16 : 2.6))); if (S.cut) o.d = L;
  let lad = J ? 0 : .34 * (1 - Math.min(1, por * 1.4)); if (lad && dentroMuro(S, p.x + bx * o.d + cy * lad, p.z + bz * o.d - sy * lad, y0 + h + .25 + by * o.d, .2)) lad = 0; o.lad = o.lad === undefined ? lad : o.lad + (lad - o.lad) * (1 - Math.exp(-dt * 9)); lad = o.lad; const P = S._cp || (S._cp = V()), T = S._cl || (S._cl = V()); P.set(p.x + bx * o.d + cy * lad, y0 + h + .25 + by * o.d, p.z + bz * o.d - sy * lad); T.set(p.x - bx * 3 + cy * lad, y0 + h + .12 - by * 3, p.z - bz * 3 - sy * lad); const f = 50 + por * 13 + (v > 6 ? 4 : 0); o.f += ((v > 1 ? Math.sin(S.t * v * 1.9) * .018 : 0) - o.f) * .3; P.y += o.f;
  const e = S.cut ? 1 : 1 - Math.exp(-dt * 13); S.cut = false; c.p.lerp(P, e); c.l.lerp(T, e); c.f += (f - c.f) * (1 - Math.exp(-dt * 4));
}
export function dentroMuro(S, x, z, y, r) { for (const b of S.tap) { if (y > b[6] || y < b[7]) continue; const dx = x - b[0], dz = z - b[1]; if (Math.abs(dx) + Math.abs(dz) > b[2] + b[3] + 2) continue; const u = dx * b[4] - dz * b[5], w = dx * b[5] + dz * b[4]; if (Math.abs(u) < b[2] + r && Math.abs(w) < b[3] + r) return true; } return false; }
/** Gira la vista a mano */
export const mirar = (S, dx, dy) => { const o = S.oj; if (!o) return; o.y = giro(o.y - dx); o.p = clamp(o.p + dy, -.12, .95); o.m = 1.6; };
/** Pasa la dirección de la pantalla a la del mundo */
export const aMundo = (S, x, z) => { const y = S.oj ? S.oj.y : 0, s = Math.sin(y), c = Math.cos(y); return [x * c + z * s, -x * s + z * c]; };
void clamp;
