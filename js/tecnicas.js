// Técnicas en grande: sellos que se dibujan en el suelo, columnas de agua, fuego, viento o luz, púas que brotan y el trazo propio de cada golpe.
import * as THREE from 'three';
import { BAY, NOISE } from './px.js';
import { K, EL } from './fx.js';
const PI = Math.PI, TAU = PI * 2, R = Math.random, W = [1, 1, 1];
const TIPO = { agua: 0, aire: 1, fuego: 2, tierra: 3, cosmos: 4, hielo: 5, desierto: 6, glam: 7, runa: 4, loto: 2, templo: 2, arrecife: 0, neon: 7, piramides: 6, corona: 6, coloso: 6, setas: 4 };
const VS = 'varying vec2 u;varying vec3 w;void main(){u=uv;vec4 q=modelMatrix*vec4(position,1.);w=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}';
const SELLO = `uniform vec3 c,c2;uniform float a,t,T;varying vec2 u;varying vec3 w;${BAY}${NOISE}
float rad(vec2 p,float n){return abs(fract(atan(p.x,p.y)/6.2832*n)-.5)*2.;}
void main(){vec2 p=(u-.5)*2.;p=floor(p*46.+.5)/46.;float r=length(p),g=atan(p.x,p.y),k=0.,b=0.;if(r>1.)discard;float A=smoothstep(0.,.16,a);
if(T<.5){float s=sin(r*24.-t*9.+sin(g*5.+t)*1.5);k=step(.35,s);b=step(.88,s);k*=step(r,.96);}
else if(T<1.5){float s=fract(g/6.2832*4.+r*1.5-t*1.3);k=step(s,.30)*step(.12,r);b=step(s,.07)*step(.12,r);if(abs(r-.93)<.03)k=1.;}
else if(T<2.5){float f=.60+.30*pow(rad(p,9.),1.6)*(.8+.3*sin(t*9.+floor(g*1.43)*2.));k=step(r,f)*step(.34,r);b=step(r,f*.80)*step(.42,r);if(abs(r-.24)<.05)k=1.;}
else if(T<3.5){vec2 q=p*3.4;q.x+=mod(floor(q.y),2.)*.5;vec2 i=floor(q),f=abs(fract(q)-.5);float h=hs(i+3.);k=step(max(f.x,f.y),.42-.12*h)*step(r+h*.22,.98);b=k*step(.72,h);}
else if(T<4.5){for(int i=0;i<3;i++){float R_=.34+.27*float(i),o=t*(1.6-.5*float(i))+float(i)*2.;if(abs(r-R_)<.018)k=1.;vec2 d=p-R_*vec2(sin(o),cos(o));if(length(d)<.085){k=1.;b=1.;}}if(r<.13){k=1.;b=1.;}if(rad(p,8.)>.93&&r>.9)k=1.;}
else if(T<5.5){float s=abs(fract(g/1.0472+.5)-.5)*1.0472*r;float x=r*cos((fract(g/1.0472+.5)-.5)*1.0472);if(s<.045)k=1.;for(int i=0;i<3;i++){float X=.38+.22*float(i);if(s<.30&&abs(x-s*.9-X)<.045)k=1.;}if(r<.16)k=1.;b=k*step(s,.018);k*=step(r,.97);}
else if(T<6.5){float q=0.;for(int i=0;i<3;i++){float o=t*.5*(i==1?-1.:1.)+float(i)*.4;vec2 z=mat2(cos(o),sin(o),-sin(o),cos(o))*p;float m=max(abs(z.x),abs(z.y));if(abs(m-(.24+.2*float(i)))<.03)k=1.;}if(r>.80&&rad(p,16.)>.55)k=1.;if(r<.12){k=1.;b=1.;}q=k;}
else if(T<7.5){float f=.40+.52*pow(rad(p*mat2(cos(t),sin(t),-sin(t),cos(t)),5.),2.);k=step(r,f)*step(f*.62,r);b=step(r,f*.36);k=max(k,b);if(r>.86&&rad(p,20.)>.5)k=1.;}
else{float n=floor(g/6.2832*9.+.5),j=(hs(vec2(floor(r*7.),n))-.5)*.34,s=abs(g/6.2832*9.+j-n)*r;k=step(s,.075*(1.05-r))*step(r,.7+.3*hs(vec2(n,4.)));b=0.;if(r<.20)k=1.;}
if(k<.5)discard;float al=min(A*(1.35-r*.5),(1.-a)*2.6);if(al<bay(gl_FragCoord.xy))discard;gl_FragColor=vec4(b>.5?mix(c,vec3(1.,.99,.94),.75):T>7.5?c2:c,4./255.);}`;
const TUBO = `uniform vec3 c,c2;uniform float a,t,T;varying vec2 u;varying vec3 w;${BAY}${NOISE}
void main(){float v=u.y,g=u.x,n,k,al;vec3 o;float x=g*6.2832;vec2 q=vec2(cos(x),sin(x));
if(T<.5){n=fb(vec2(g*14.,v*2.2-t*5.));k=1.25-v*1.1-a*.7+(n-.5)*1.3;if(k<.28)discard;o=n>.60?vec3(.96,1.,1.):n>.45?mix(c,vec3(1.),.35):c;al=1.4-a*1.1;}
else if(T<1.5){float s=fract(g*3.+v*2.4-t*2.6);if(s>.34+.10*sin(v*9.))discard;o=s<.10?vec3(1.,.99,.94):c;al=(1.25-a)*(1.3-v*.7);}
else if(T<2.5){n=fb(vec2(g*9.,v*2.-t*3.6)+q*.6);k=1.2-v*1.25-a*.8+(n-.5)*1.5;if(k<.12)discard;o=k>.85?vec3(1.,.97,.78):k>.55?vec3(1.,.82,.34):k>.30?vec3(1.,.52,.14):vec3(.78,.20,.14);al=2.;}
else if(T<3.5){n=fb(vec2(g*8.+t*2.,v*4.-t*1.2));k=.75-abs(v-.45)*.9-a*.8+(n-.5)*1.1;if(k<.25)discard;o=n>.55?mix(c,vec3(1.),.35):c;al=1.2-a;}
else{float s=fract(g*10.+t*.4);vec2 z=vec2(floor(g*36.),floor(v*22.+t*9.));float h=hs(z);if(h>.93){o=vec3(1.);al=1.4-a*1.2;}else{if(s>.5)discard;o=mix(c,vec3(1.),.35);al=(.55-a*.5)*(1.2-v);}}
if(al<bay(gl_FragCoord.xy))discard;gl_FragColor=vec4(o,4./255.);}`;
export class Tecnicas {
  constructor(v) {
    this.v = v; const S = v.scene, mk = (fs, o) => new THREE.ShaderMaterial({ side: THREE.DoubleSide, depthWrite: false, vertexShader: VS, fragmentShader: fs, uniforms: { c: { value: new THREE.Color() }, c2: { value: new THREE.Color('#2a1c30') }, a: { value: 1 }, t: { value: 0 }, T: { value: 0 } }, ...o });
    const pl = new THREE.PlaneGeometry(2, 2).rotateX(-PI / 2), cy = new THREE.CylinderGeometry(1, .72, 1, 26, 1, true).translate(0, .5, 0), pool = (n, g, fs, o) => Array.from({ length: n }, () => { const m = new THREE.Mesh(g, mk(fs, o)); m.visible = false; m.frustumCulled = false; m.userData = { t: 9, T: 1, r: 1, h: 1 }; S.add(m); return m; });
    this.S = pool(4, pl, SELLO, { polygonOffset: true, polygonOffsetFactor: -5, polygonOffsetUnits: -5 }); this.S.forEach((m) => { m.renderOrder = 3; }); this.C = pool(3, cy, TUBO); this.C.forEach((m) => { m.renderOrder = 7; }); this.i = this.j = this.k = 0;
    // Púas: hielo, roca o cristal que salen del suelo y se hunden
    const g = new THREE.ConeGeometry(.5, 1, 5, 1).translate(0, .5, 0).toNonIndexed(); g.computeVertexNormals(); this.N = 40; this.P = new THREE.InstancedMesh(g, new THREE.ShaderMaterial({ vertexShader: 'varying vec3 n,q;void main(){q=vec3(0.,position.y,0.);n=normalize(mat3(modelMatrix)*mat3(instanceMatrix)*normal);\n#ifdef USE_INSTANCING_COLOR\nq=instanceColor;\n#endif\ngl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 n,q;void main(){float d=dot(normalize(n),normalize(vec3(-.5,.6,.6)));gl_FragColor=vec4(d>.45?mix(q,vec3(1.),.55):d>.0?q:q*vec3(.55,.52,.68),240./255.);}' }), this.N); this.P.frustumCulled = false; this.P.visible = false; this.P.setColorAt(0, new THREE.Color('#fff')); S.add(this.P); this.pu = Array.from({ length: this.N }, () => ({ t: 9 })); this.o = new THREE.Object3D(); this.cc = new THREE.Color();
  }
  get piezas() { return [...this.S, ...this.C, this.P]; }
  sello(el, x, z, r, col, vida = 1.1, tipo = TIPO[el] ?? 4) { const m = this.S[this.i++ % 4], d = m.userData; m.position.set(x, .018 + (this.i % 4) * .002, z); m.rotation.y = R() * 6; m.scale.setScalar(.01); d.t = 0; d.T = vida; d.r = r; m.material.uniforms.c.value.set(col); m.material.uniforms.T.value = tipo; m.visible = true; }
  columna(tipo, x, z, r, h, col, vida = .9) { const m = this.C[this.j++ % 3], d = m.userData; m.position.set(x, 0, z); d.t = 0; d.T = vida; d.r = r; d.h = h; m.material.uniforms.c.value.set(col); m.material.uniforms.T.value = tipo; m.visible = true; }
  puas(x, z, n, r, h, c1, c2, vida = 1) { for (let i = 0; i < n; i++) { const a = i / n * TAU + R() * .5, q = r * (.35 + R() * .75), p = this.pu[this.k % this.N]; Object.assign(p, { t: -q * .10, T: vida, x: x + Math.sin(a) * q, z: z + Math.cos(a) * q, h: h * (.55 + R() * .7), w: .22 + R() * .24, a, l: .25 + R() * .35 }); this.P.setColorAt(this.k % this.N, this.cc.set(R() < .5 ? c1 : c2)); this.k++; } this.P.instanceColor.needsUpdate = true; this.P.visible = true; }
  /** Preparar la técnica: el sello del elemento aparece bajo los pies. yo: en primera persona no se levanta nada delante de los ojos */
  invoca(el, x, z, col, yo) {
    const F = this.v.F, E = EL[el] || EL.cosmos; this.sello(el, x, z, 2.1, col, 1.3); const T = TIPO[el]; if (yo) return; if (T < 3 || T === 6) this.columna(T === 6 ? 3 : T, x, z, 1.05, 2.5, col, .8); else if (T !== 3 && T !== 5) this.columna(4, x, z, 1.0, 3.4, col, .9); else this.puas(x, z, 10, 1.5, .7, T === 5 ? '#aeeaff' : '#a85a44', T === 5 ? '#f4faff' : '#e8b888', .8);
    for (let i = 0; i < 18; i++) { const a = i / 18 * TAU, r = 2.2; F.put(K.chispa, x + Math.sin(a) * r, .2 + R() * 1.6, z + Math.cos(a) * r, -Math.sin(a) * 7, 1.2, -Math.cos(a) * 7, .045, .26, E.c, 0, 0, .5, .2, i * .008); }
  }
  /** Donde bota la técnica, el elemento se desata */
  desata(el, x, z, col) {
    const F = this.v.F, E = EL[el] || EL.cosmos, T = TIPO[el]; this.sello(el, x, z, 2.7, col, 1.5);
    if (T === 0) { this.columna(0, x, z, .95, 4.4, col, 1.0); for (let i = 0; i < 16; i++) { const a = i / 16 * TAU; F.put(K.agua, x + Math.sin(a) * .8, .1, z + Math.cos(a) * .8, Math.sin(a) * 3.4, 4.6, Math.cos(a) * 3.4, .26, .8, E.c, .8, 10, .5, 0, .08); } }
    else if (T === 1) { this.columna(1, x, z, 1.25, 4.6, col, 1.2); for (let i = 0; i < 26; i++) { const a = i * .7, h = i / 26; F.put(R() < .4 ? K.hoja : K.viento, x + Math.sin(a) * (.5 + h), h * 3.6, z + Math.cos(a) * (.5 + h), Math.cos(a) * 7, 1.4, -Math.sin(a) * 7, .20, .7, i % 3 ? E.c : E.f, .2, 0, 1, .3, h * .3); } }
    else if (T === 2) { this.columna(2, x, z, 1.15, 4.2, col, 1.0); this.sello(el, x, z, 3.0, '#ff8a2a', 2.0, 8); for (let i = 0; i < 12; i++) F.put(K.roca, x, .1, z, (R() - .5) * 8, 5 + R() * 5, (R() - .5) * 8, .08 + R() * .1, 1.1, R() < .5 ? [1, .6, .2] : E.r, 0, 13, .3); }
    else if (T === 3) { this.sello(el, x, z, 3.0, col, 1.8, 8); this.puas(x, z, 18, 2.2, 1.7, '#a85a44', '#d89a6a', 1.2); for (let i = 0; i < 10; i++) F.put(K.hoja, x + (R() - .5) * 2, .3, z + (R() - .5) * 2, (R() - .5) * 3, 3 + R() * 2, (R() - .5) * 3, .12, 1.4, E.f, 0, 3, 1); }
    else if (T === 5) { this.puas(x, z, 20, 2.1, 1.9, '#9fe0ff', '#eefaff', 1.3); for (let i = 0; i < 16; i++) F.put(K.copo, x + (R() - .5) * 3, 1 + R() * 2, z + (R() - .5) * 3, (R() - .5), .4, (R() - .5), .16, 1.3, i % 2 ? W : E.c, 0, .8, 1, 0, R() * .3); }
    else if (T === 6) { this.columna(3, x, z, 1.5, 3.6, '#f0c888', 1.3); this.puas(x, z, 9, 1.8, 1.3, '#dca670', '#f8dca0', 1.1); F.onda(x, z, E.c, 1.1, 'desierto'); }
    else if (T === 7) { this.columna(4, x, z, 1.1, 5.4, col, 1.2); for (let k = 0; k < 4; k++) { const X = x + (R() - .5) * 2.6, Y = 1.2 + k * .7, Z = z + (R() - .5) * 2, c = [E.c, E.f, E.r, W][k]; F.put(K.estallido, X, Y, Z, 0, 0, 0, .8, .22, c, .5, 0, 1, 0, .1 + k * .1); for (let i = 0; i < 9; i++) { const a = i / 9 * TAU; F.put([K.estrella, K.corazon, K.cuadro][i % 3], X, Y, Z, Math.cos(a) * 4, Math.sin(a) * 4, (R() - .5) * 3, .13, .9, c, 0, 5, 2, 0, .1 + k * .1); } } }
    else { this.columna(4, x, z, .9, 5.6, col, 1.2); for (let i = 0; i < 26; i++) { const a = R() * TAU, r = 2.4 + R(); F.put(K.astro, x + Math.sin(a) * r, .3 + R() * 2.4, z + Math.cos(a) * r, -Math.sin(a) * 6, 0, -Math.cos(a) * 6, .16, .5, i % 3 ? E.c : W, 0, 0, .3, 0, R() * .2); } F.put(K.anillo, x, 1.2, z, 0, 0, 0, 1.4, .5, E.c, 1.6, 0, 1, 0, .45); }
  }
  /** Trazo de cada golpe: la figura que deja en el aire. d: dirección de salida; k: fuerza */
  trazo(tipo, x, y, z, dx, dy, dz, c, k = 1) {
    const F = this.v.F, L = Math.hypot(dx, dz) || 1, nx = -dz / L, nz = dx / L, s = .8 + k * .4;
    if (tipo === 'top') for (let i = 0; i < 14; i++) { const a = i * .75, q = i / 14; F.put(K.chispa, x + dx * q * 1.6 + nx * Math.cos(a) * .34, y + q * .5 + Math.sin(a) * .34, z + dz * q * 1.6 + nz * Math.cos(a) * .34, dx * 5 + nx * -Math.sin(a) * 3, 1.4 + Math.cos(a) * 3, dz * 5 + nz * -Math.sin(a) * 3, .075 * s, .36, i % 3 ? c : W, 0, 0, 1.6, .24, q * .07); }
    else if (tipo === 'slice') { for (let i = 0; i < 3; i++) F.put(K.corte, x + dx * i * .3, y - i * .06, z + dz * i * .3, dx * 5, -.3, dz * 5, (.46 - i * .08) * s, .26, i ? c : W, .3, 0, 1.4, 0, i * .035); for (let i = 0; i < 6; i++) F.put(K.humo, x + (R() - .5) * .3, y - .1, z + (R() - .5) * .3, dx * 3, -.2, dz * 3, .09 * s, .45, c, 1.6, 0, 2); }
    else if (tipo === 'flat' || tipo === 'serve') { for (let i = 0; i < 4; i++) F.put(K.anillo, x + dx * i * .5, y + dy * i * .5, z + dz * i * .5, dx * 9, dy * 9, dz * 9, (.30 - i * .045) * s, .26 + i * .04, i % 2 ? W : c, 1.7, 0, 2.4, 0, i * .03); for (let i = 0; i < 8; i++) F.put(K.chispa, x + nx * (R() - .5) * .5, y + (R() - .5) * .5, z + nz * (R() - .5) * .5, dx * 17, dy * 17, dz * 17, .06 * s, .22, W, 0, 0, 1.2, .30, R() * .06); }
    else if (tipo === 'drop') for (let i = 0; i < 9; i++) F.put(i % 2 ? K.burbuja : K.astro, x + (R() - .5) * .5, y + (R() - .5) * .4, z + (R() - .5) * .5, dx * .9 + (R() - .5), .6 + R() * .6, dz * .9 + (R() - .5), .13 + R() * .10, .9, i % 3 ? c : W, .2, .5, 1.2);
    else if (tipo === 'lob') for (let i = 0; i < 12; i++) { const q = i / 12; F.put(i % 3 ? K.astro : K.estrella, x + dx * q * 1.2, y + q * 2.3, z + dz * q * 1.2, dx * 1.2, 1.6, dz * 1.2, (.26 - q * .09) * s, .65, i % 2 ? c : W, 0, 0, 1.2, 0, q * .16); }
    else if (tipo === 'volley') { for (let i = 0; i < 4; i++) { const a = i * PI / 2 + .785; F.put(K.chispa, x, y, z, nx * Math.cos(a) * 9, Math.sin(a) * 9, nz * Math.cos(a) * 9, .06 * s, .20, W, 0, 0, 2, .30); } F.put(K.estrella, x, y, z, 0, 0, 0, .34 * s, .22, c, .5, 0, 1); }
    else if (tipo === 'smash') { for (let i = 0; i < 9; i++) { const a = i / 9 * TAU; F.put(K.chispa, x + Math.cos(a) * 1.5, y + .9, z + Math.sin(a) * 1.5, -Math.cos(a) * 8, -5, -Math.sin(a) * 8, .06, .18, W, 0, 0, .6, .25); } F.put(K.estallido, x, y, z, 0, 0, 0, .85 * s, .20, c, .4, 0, 1); for (let i = 0; i < 3; i++) F.put(K.anillo, x + dx * i * .7, y + dy * i * .7, z + dz * i * .7, dx * 8, dy * 8, dz * 8, .34, .30, i % 2 ? c : W, 2, 0, 2, 0, i * .04); }
  }
  /** Bote de un remate: la pista se raja */
  raja(x, z, col, r = 1.6) { this.sello('tierra', x, z, r, col, 1.7, 8); }
  step(dt) {
    for (const m of this.S) { if (!m.visible) continue; const d = m.userData, U = m.material.uniforms; d.t += dt; const a = d.t / d.T; if (a >= 1) { m.visible = false; continue; } const g = Math.min(1, d.t / .22); m.scale.setScalar(d.r * (1 - (1 - g) ** 3) + .01); U.a.value = a; U.t.value = d.t; }
    for (const m of this.C) { if (!m.visible) continue; const d = m.userData, U = m.material.uniforms; d.t += dt; const a = d.t / d.T; if (a >= 1) { m.visible = false; continue; } const g = 1 - (1 - Math.min(1, d.t / .26)) ** 3; m.scale.set(d.r * (.6 + g * .4 + a * .25), d.h * (.15 + .85 * g), d.r * (.6 + g * .4 + a * .25)); U.a.value = a; U.t.value = d.t; }
    if (this.P.visible) { let on = false; const o = this.o; this.pu.forEach((p, i) => { p.t += dt; const T = p.T || 1, q = p.t; if (q < 0 || q > T) { if (q < 0) on = true; o.position.set(0, -30, 0); o.scale.setScalar(.001); } else { on = true; const e = q < .12 ? 1 - (1 - q / .12) ** 2 : q > T - .3 ? (T - q) / .3 : 1; o.position.set(p.x, -.05, p.z); o.rotation.set(Math.cos(p.a) * p.l, p.a, -Math.sin(p.a) * p.l); o.scale.set(p.w, Math.max(.001, p.h * e), p.w); } o.updateMatrix(); this.P.setMatrixAt(i, o.matrix); }); this.P.instanceMatrix.needsUpdate = true; this.P.visible = on; }
  }
  limpia() { for (const m of [...this.S, ...this.C]) m.visible = false; this.pu.forEach((p) => { p.t = 99; }); this.P.visible = false; }
}

