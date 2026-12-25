// Motor de pixel art: la escena 3D se dibuja en baja resolución, cada material pinta tonos de una rampa y el acabado añade contornos por pieza, paleta y tramado.
// El método (tono + rampa + número de pieza, contorno entre piezas) sigue la guía hi-bit de aimrdy (MIT); el código es propio.
import * as THREE from 'three';
import { PAL } from './data/pal.js';
import { TONOS } from './dashes.js';
THREE.ColorManagement.enabled = false; // todos los colores son los de la paleta, tal cual

export const INKC = '#14122a';
/** Número de pieza en el canal alfa: 0 paisaje, 1-9 sin contorno, 10-127 arquitectura, 128-255 personajes y objetos */
export const ID = { land: 0, soft: 4, net: 6, arch: 10, obj: 128 };
const hx = (h) => { const n = parseInt(h.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; };
const lin = (v) => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; };
const lab = (r, g, b) => { r = lin(r); g = lin(g); b = lin(b); const l = Math.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b), m = Math.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b), s = Math.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b); return [.2104542553 * l + .793617785 * m - .0040720468 * s, (1.9779984951 * l - 2.428592205 * m + .4505937099 * s) * 1.2, (.0259040371 * l + .7827717662 * m - .808675766 * s) * 1.2]; };
/** Tabla 32³: para cada color, los dos tonos de la paleta que mejor lo mezclan y en qué proporción */
const TAB = new Map();
export function palette(key) {
  if (TAB.has(key)) return TAB.get(key); const P = PAL[key], set = new Set(); for (const k in P) P[k].forEach((c) => set.add(c)); ['#ffffff', INKC, '#ffd978', '#e8402f'].forEach((c) => set.add(c)); const C = [...set].map(hx), L = C.map((c) => lab(...c)), N = 32, d = new Uint8Array(N * N * N * 4 * 2);
  for (let b = 0; b < N; b++) for (let g = 0; g < N; g++) for (let r = 0; r < N; r++) {
    const t = lab((r + .5) * 8, (g + .5) * 8, (b + .5) * 8); let a = 0, ad = 9; for (let i = 0; i < L.length; i++) { const e = (L[i][0] - t[0]) ** 2 + (L[i][1] - t[1]) ** 2 + (L[i][2] - t[2]) ** 2; if (e < ad) { ad = e; a = i; } }
    let bi = a, be = ad * 1.0, bm = 0; const A = L[a]; for (let i = 0; i < L.length; i++) { if (i === a) continue; const u = [L[i][0] - A[0], L[i][1] - A[1], L[i][2] - A[2]], l = u[0] * u[0] + u[1] * u[1] + u[2] * u[2]; if (l > .030) continue; const m = Math.max(0, Math.min(.5, ((t[0] - A[0]) * u[0] + (t[1] - A[1]) * u[1] + (t[2] - A[2]) * u[2]) / l)); const e = (A[0] + u[0] * m - t[0]) ** 2 + (A[1] + u[1] * m - t[1]) ** 2 + (A[2] + u[2] * m - t[2]) ** 2 + l * .012; if (e < be) { be = e; bi = i; bm = m; } }
    if (bm < .1) { bm = 0; bi = a; } const sw = L[bi][0] < L[a][0], lo = sw ? bi : a, hi = sw ? a : bi, m = sw ? 1 - bm : bm, o = ((b * N + g) * N + r) * 4, o2 = o + N * N * N * 4; for (let k = 0; k < 3; k++) { d[o + k] = C[lo][k]; d[o2 + k] = C[hi][k]; } d[o + 3] = m * 255; d[o2 + 3] = 255;
  }
  const t = new THREE.DataTexture(d, N, N * N * 2); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; TAB.set(key, t); return t;
}
export const BAY = `float b2_(vec2 a){a=floor(a);return fract(a.x*.5+a.y*a.y*.75);}float bay(vec2 a){return b2_(.5*a)*.25+b2_(a)+.03125;}`;

/** Luz común de la escena: sol, tinte de sombra y de luz, neblina */
export const LIT = { uSun: { value: new THREE.Vector3(-.4, .7, .6).normalize() }, uCool: { value: new THREE.Color('#5a4a8a') }, uWarm: { value: new THREE.Color('#ffe0a0') }, uGlow: { value: new THREE.Vector4(0, -50, 0, 0) }, uGlowC: { value: new THREE.Color('#fff') }, uTime: { value: 0 }, uTintC: { value: new THREE.Color('#fff') }, uTintK: { value: 0 }, uNoc: { value: 0 }, uNub: { value: 0 }, uFoc: { value: 0 }, uMoj: { value: 0 }, uTipo: { value: 0 }, uRay: { value: 0 }, uCie: { value: 1 } };
/** Noche y nublado: todo se apaga menos lo que alcanzan los focos */
export const NOCHE = `uniform float uNoc,uNub,uFoc,uRay;vec3 noche(vec3 o,vec3 P){if(uNoc+uNub<.01)return o;float g=dot(o,vec3(.3,.59,.11));o=mix(o,mix(o,vec3(g),.42)*vec3(.84,.89,.98),uNub*.8);float d=length(max(abs(P.xz)-vec2(9.5,17.),0.)),F=uFoc*(1.-.94*smoothstep(0.,12.,d))*(1.-.85*smoothstep(5.,13.,P.y));vec3 n=o*vec3(.20,.25,.48)+vec3(.010,.018,.055);o=mix(o,mix(n,o*vec3(1.03,1.01,.97),F),uNoc);return o+uRay*vec3(.16,.18,.26);}`;
export function setLight(T) { LIT.uSun.value.set(...T.sun).normalize(); LIT.uCool.value.set(T.cool); LIT.uWarm.value.set(T.warm); }

const SKIN = '#include <common>\n#include <skinning_pars_vertex>\n';
/** Material de pieza: color por vértice, cinco tonos planos, filo de luz y número de pieza para el contorno.
 *  aK = [pieza, clase (0 tela, 1 piel, 2 metal, 3 pelo, 4 luz propia), oclusión, brillo]; aF = uv del rostro (x<0: sin rostro) */
export function charMat({ skinned = true, face = null, ex = { value: 0 }, side = THREE.FrontSide } = {}) {
  return new THREE.ShaderMaterial({
    side, uniforms: { ...LIT, tF: { value: face }, uEx: ex, uDi: { value: new THREE.Vector3(0, 0, 0) }, uDc: { value: new THREE.Color('#fff') }, uDd: { value: new THREE.Color('#fff') } }, vertexShader: `${SKIN}attribute vec3 aC;attribute vec4 aK;attribute vec2 aF;flat varying vec3 vC;varying vec3 vN,vP,vO;varying vec4 vK;varying vec2 vF;
    void main(){vO=position;vC=aC;vK=aK;vF=aF;vec3 transformed=position,objectNormal=normal;
    ${skinned ? '#include <skinbase_vertex>\nvec4 sv=bindMatrix*vec4(transformed,1.);mat4 sm=skinWeight.x*boneMatX+skinWeight.y*boneMatY;transformed=(bindMatrixInverse*sm*sv).xyz;objectNormal=(bindMatrixInverse*sm*bindMatrix*vec4(objectNormal,0.)).xyz;' : ''}
    vec4 w=modelMatrix*vec4(transformed,1.);vP=w.xyz;vN=mat3(modelMatrix)*objectNormal;gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: `uniform vec3 uSun,uCool,uWarm,uGlowC,uTintC;uniform vec4 uGlow;uniform float uEx,uTintK;uniform sampler2D tF;flat varying vec3 vC;varying vec3 vN,vP,vO;varying vec4 vK;varying vec2 vF;${BAY}
    float hs(vec3 p){return fract(sin(dot(p,vec3(12.99,78.23,37.72)))*43758.55);}float wv(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hs(i),hs(i+vec3(1,0,0)),f.x),mix(hs(i+vec3(0,1,0)),hs(i+vec3(1,1,0)),f.x),f.y),mix(mix(hs(i+vec3(0,0,1)),hs(i+vec3(1,0,1)),f.x),mix(hs(i+vec3(0,1,1)),hs(i+vec3(1,1,1)),f.x),f.y),f.z);}
    ${TONOS}
    void main(){vec3 n=normalize(vN),v=normalize(cameraPosition-vP),c=vC;if(!gl_FrontFacing)n=-n;float k=floor(vK.y+.5),id=floor(vK.x+.5);
    if(vF.x>=0.){float e=floor(uEx+.5);vec4 f=texture2D(tF,vec2((clamp(vF.x,.01,.99)+e)/5.,vF.y));vec3 q=f.rgb/max(f.a,.01);c=mix(c,q,f.a>.42?1.:f.a>.05?f.a:0.);if(f.a>.42)k=5.;}
    if(k==4.){tono(c,vO,vP,gl_FragCoord.xy,id);gl_FragColor=vec4(c,(128.+id)/255.);return;}
    // Arrugas de tela y vetas: tuercen la normal y la sombra sale a pinceladas
    if(k==0.&&vK.w<.05){vec3 p=vO*vec3(1.,.55,1.);float a=wv(p*21.+vK.x*3.1),b=wv(p.zyx*34.+7.3);n=normalize(n+(vec3(a-.5,(b-.5)*.8,a*.6+b*.4-.5))*.44);}
    else if(k==1.){float a=wv(vO*11.+2.);n=normalize(n+vec3(a-.5)*.16);}
    float d=dot(n,uSun),L=(d*.5+.5)*mix(.55,1.,vK.z)+(n.y*.07);L+=(bay(gl_FragCoord.xy)-.5)*.05;
    if(vF.x>=0.)L=mix(L,.67,.28);float lm=smoothstep(.12,.55,dot(c,vec3(.3,.59,.11)));vec3 cw=c*c*1.02+c*.10,sh=k==1.||k==5.?mix(c*vec3(.78,.50,.54),c*uCool*1.6,.22)+vec3(.02,0.,.02):mix(cw*.62,c*uCool*1.7,.50)+uCool*.055,dp=sh*.56+uCool*.055,li=mix(c,uWarm,.03+.14*lm)*(1.06+.07*lm)+uWarm*(.012+.03*lm),hi=mix(c,uWarm,.60)*1.15;
    vec3 o=L>.815?li:L>.535?c:L>.27?sh:dp;if(k==5.&&L<=.535)o=mix(c,sh,.55);
    float nv=max(0.,dot(n,v));vec3 h=normalize(uSun+v);float nh=max(0.,dot(n,h));
    if(k==2.){float q=reflect(-v,n).y;o=q>.55?mix(c,vec3(1.),.62):q>.18?li:q>-.10?c*.56+uCool*.04:q>-.45?c*.84:dp;if(nh>.955)o=vec3(1.,.98,.92);}
    else if(k==3.){float w=sin(atan(vO.x,vO.z)*17.+vO.y*9.),b=n.y-.40+w*.10;if(abs(b)<.10&&L>.40&&nv>.30)o=hi;else if(w>.72&&L>.3)o=mix(o,L>.535?sh:dp,.55);}
    else if(nh>1.-vK.w*.10&&vK.w>.05&&L>.5)o=hi;
    // Contraluz: filo cálido del lado del sol y filo frío en la sombra
    float ed=1.-nv;if(k!=5.){if(ed>.56&&dot(n,uSun)>.02)o=mix(o,mix(c,uWarm,.40+.26*lm)*1.18,.88);else if(ed>.66&&dot(n,uSun)<-.15)o=mix(o,c*.5+uCool*.75,.55);}
    vec3 g=uGlow.xyz-vP;float gd=length(g),gk=uGlow.w*max(0.,dot(n,g/gd)*.7+.3)/(1.+gd*gd*.5);if(gk>.25)o=mix(o,mix(c,uGlowC,.6)*1.2,min(.75,floor(gk*4.)/4.));
    tono(o,vO,vP,gl_FragCoord.xy,id);o=mix(o,uTintC*(.35+dot(o,vec3(.3,.59,.11))),uTintK);gl_FragColor=vec4(min(o,vec3(1.)),(128.+id)/255.);}` });
}
/** Sombra dura proyectada sobre el suelo, sin mapas de sombra */
export function shadowMat(skinned = true) {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, stencilWrite: true, stencilRef: 1, stencilFunc: THREE.NotEqualStencilFunc, stencilZPass: THREE.ReplaceStencilOp, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendSrc: THREE.ZeroFactor, blendDst: THREE.SrcColorFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor, uniforms: LIT,
    vertexShader: `${SKIN}uniform vec3 uSun;varying float vH;void main(){vec3 transformed=position;${skinned ? '\n#include <skinbase_vertex>\nvec4 sv=bindMatrix*vec4(transformed,1.);transformed=(bindMatrixInverse*(skinWeight.x*boneMatX+skinWeight.y*boneMatY)*sv).xyz;' : ''}vec4 w=modelMatrix*vec4(transformed,1.);vec3 s=uSun;s.y=max(s.y,.42);w.xz-=s.xz/s.y*max(0.,w.y-.01);w.y=.014;gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: 'uniform vec3 uCool;void main(){gl_FragColor=vec4(mix(vec3(.50),uCool*1.05,.55),1.);}' });
}
/** Material de arquitectura y suelo: rampa de cinco tonos por vértice; el acabado lo lleva a la paleta con tramado.
 *  aR = [r,g,b] color base claro, aQ = [pieza, luz propia, brillo, ruido] */
export function worldMat(opts = {}) {
  return new THREE.ShaderMaterial({ side: opts.side ?? THREE.FrontSide, uniforms: { ...LIT, uHaze: { value: new THREE.Color(opts.haze || '#b8a0b0') }, uHz: { value: opts.hz ?? .0022 }, ...(opts.uniforms || {}) }, defines: opts.defines || {},
    vertexShader: `attribute vec3 aC;attribute vec4 aQ;varying vec3 vC,vN,vP;varying vec4 vQ;uniform float uTime;
    void main(){vC=aC;vQ=aQ;vec4 w=vec4(position,1.);vec3 nn=normal;
    #ifdef USE_INSTANCING
    w=instanceMatrix*w;nn=mat3(instanceMatrix)*nn;
    #endif
    ${opts.vert || ''}w=modelMatrix*w;vP=w.xyz;vN=mat3(modelMatrix)*nn;gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: `uniform vec3 uSun,uCool,uWarm,uGlowC,uHaze;uniform vec4 uGlow;uniform float uTime,uHz;varying vec3 vC,vN,vP;varying vec4 vQ;
    ${NOISE}${NOCHE}
    void main(){vec3 n=normalize(vN),v=normalize(cameraPosition-vP),c=vC;if(!gl_FrontFacing)n=-n;float dst=length(cameraPosition-vP);
    if(vQ.y>.5){gl_FragColor=vec4(c,vQ.x/255.);return;}
    float L=max(0.,dot(n,uSun)),q=.30+.62*L+.12*max(0.,n.y);
    ${opts.frag || ''}
    vec3 dk=mix(c*.42,uCool,.42),lt=mix(c,uWarm,.16)*1.10;vec3 o=q<.45?mix(dk,mix(c*.72,uCool,.20),smoothstep(.22,.45,q)):q<.72?mix(mix(c*.72,uCool,.20),c,smoothstep(.45,.70,q)):mix(c,lt,smoothstep(.76,.95,q));
    vec3 g=uGlow.xyz-vP;float gd=length(g),gk=uGlow.w*max(0.,dot(n,g/gd)*.7+.3)/(1.+gd*gd*.4);o=mix(o,mix(c,uGlowC,.65)*1.1,min(.7,gk));
    o=mix(o,uHaze,1.-exp(-max(0.,dst-26.)*uHz));o=noche(o,vP);gl_FragColor=vec4(min(o,vec3(1.)),vQ.x/255.);}` });
}
export const NOISE = `float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1.,0.)),f.x),mix(hs(i+vec2(0.,1.)),hs(i+vec2(1.,1.)),f.x),f.y);}float fb(vec2 p){return vn(p)*.55+vn(p*2.1+7.3)*.29+vn(p*4.3+3.1)*.16;}`;

/** Acabado: contornos, paleta con tramado, destellos y ampliación a píxeles enteros */
export class Post {
  constructor(r) {
    this.r = r; this.w = 0; this.flash = 0; this.wipe = 0;
    this.U = { tC: { value: null }, tP: { value: null }, uS: { value: new THREE.Vector2(1, 1) }, uFl: { value: 0 }, uFc: { value: new THREE.Color('#fff0cf') }, uSp: { value: 0 }, uTk: { value: 0 }, uTc: { value: new THREE.Color('#fff') }, uTime: { value: 0 }, uInk: { value: new THREE.Color(INKC) }, uOk: { value: 0 }, uO1: { value: new THREE.Vector3(0, 0, 1) }, uO2: { value: new THREE.Vector3(0, 0, 1) }, uOc: { value: new THREE.Color('#0c0a24') }, uR: { value: 1 }, uOf: { value: new THREE.Vector2(0, 0) }, uK: { value: 1 }, uFu: { value: new THREE.Vector2(1, 1) }, uLe: { value: 0 }, tZ: { value: null }, uZs: { value: new THREE.Vector2(1, 1) }, uIV: { value: new THREE.Matrix4() }, uPz: { value: new THREE.Vector2(1, .3) }, uIv: { value: 0 }, uIc: { value: new THREE.Color('#ffd23a') } };
    this.m = new THREE.ShaderMaterial({ uniforms: this.U, depthTest: false, depthWrite: false, vertexShader: 'void main(){gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: `uniform sampler2D tC,tP;uniform vec2 uS;uniform float uFl,uSp,uTk,uTime;uniform vec3 uFc,uTc,uInk,uOc,uO1,uO2;uniform float uOk,uIv,uR,uK,uLe;uniform vec2 uOf,uZs,uPz,uFu;uniform vec3 uIc;uniform highp sampler2D tZ;uniform mat4 uIV;${BAY}
      bool cerca(ivec2 q){q=clamp(q,ivec2(0),ivec2(uZs)-1);float z=texelFetch(tZ,q,0).r;vec4 w=uIV*vec4((vec2(q)+.5)/uZs*2.-1.,z*2.-1.,1.);return w.z/w.w*uPz.x>uPz.y;}
      vec3 osc(vec3 o,vec2 p,float B){if(uOk<=0.)return o;float d=min(length(p-uO1.xy)/uO1.z,length(p-uO2.xy)/uO2.z);return mix(o,uOc,uOk*smoothstep(.72,1.22,d+(B-.5)*.22));}
      vec4 T(ivec2 p){return texelFetch(tC,clamp(p,ivec2(0),ivec2(uS)-1),0);}
      void main(){vec2 G=gl_FragCoord.xy-uOf;
      if(uLe>.5){ivec2 q=ivec2(gl_FragCoord.xy/uLe);if(cerca(q)||cerca(q+ivec2(1,0))||cerca(q-ivec2(1,0))||cerca(q+ivec2(0,1))||cerca(q-ivec2(0,1)))discard;}
      ivec2 p=ivec2(G/uR);vec2 P=(vec2(p)+uOf)/uK;vec4 c=T(p);float id=floor(c.a*255.+.5);
      vec4 a=T(p+ivec2(1,0)),b=T(p-ivec2(1,0)),d=T(p+ivec2(0,1)),e=T(p-ivec2(0,1));vec4 I=floor(vec4(a.a,b.a,d.a,e.a)*255.+.5);
      float B=bay(vec2(p));vec3 o=c.rgb;float mx=max(max(I.x,I.y),max(I.z,I.w));
      if(uIv>.5){float L=dot(o,vec3(.3,.59,.11));bool ch=id>=128.;if(ch&&dot(step(vec4(id+.5),I),vec4(1.))>.5){gl_FragColor=vec4(uIv<1.5?uFc:uIc,1.);return;}float k=ch?(L>.42?1.:0.):(L+(B-.5)*.30>.62?1.:0.);vec3 A=uIv<1.5?(ch?uFc:uIc):(ch?uInk:uFc),Z=uInk;gl_FragColor=vec4(uIv<1.5?(k>.5?A:Z):(k>.5&&(ch||L+(B-.5)*.2>.80)?(ch?uFc:uIc):uInk),1.);return;}
      if(id<128.&&mx>=128.&&(id<.5||id>=10.||id==3.)){gl_FragColor=vec4(uInk,1.);return;}
      if(id>=128.){vec4 g=step(vec4(id+.5),I);if(dot(g,vec4(1.))>.5)o=o*.46+vec3(.03,.02,.07);if(uTk>0.)o=mix(o,uTc*(.3+dot(o,vec3(.3,.59,.11))),uTk);
        if(id<240.)o=osc(o,P,B);vec3 q=floor(o*31.+B)/31.;gl_FragColor=vec4(mix(q,uFc,step(B,uFl)),1.);return;}
      if(id==7.){o=osc(o,P,B);vec3 q=floor(o*31.+B)/31.;gl_FragColor=vec4(mix(q,uFc,step(B,uFl)),1.);return;}
      if(id>=10.){vec4 g=step(vec4(id+.5),I)*(1.-step(vec4(127.5),I));if(dot(g,vec4(1.))>.5)o=mix(o*.62,uInk,.22);}
      if(uSp>.09){vec2 u=(P+.5)/uFu-.5;float g=atan(u.y,u.x)*46.,n=fract(sin(floor(g)*91.7+floor(uTime*22.))*43758.5);float r=length(u*vec2(1.,.8));if(n>.86&&r>.40+.22*fract(n*37.)-.10*uSp&&abs(fract(g)-.5)<.22)o=uFc;}
      if(uTk>0.)o=mix(o,uTc*(.2+dot(o,vec3(.3,.59,.11))),uTk);
      if(uOk>0.){vec3 o2=osc(o,P,B);if(o2!=o){vec3 q=floor(o2*31.+B)/31.;gl_FragColor=vec4(mix(q,uFc,step(B,uFl)),1.);return;}}
      ivec3 k=ivec3(clamp(o,0.,.999)*32.);int y=k.b*32+k.g;vec4 lo=texelFetch(tP,ivec2(k.r,y),0),hi=texelFetch(tP,ivec2(k.r,y+1024),0);o=lo.a>B?hi.rgb:lo.rgb;
      gl_FragColor=vec4(mix(o,uFc,step(B,uFl)),1.);}` });
    this.q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.m); this.q.frustumCulled = false; this.s = new THREE.Scene(); this.s.add(this.q); this.c = new THREE.Camera();
  }
  /** w, h: imagen base; r: cuántos píxeles del lienzo ocupa cada uno de los suyos. Con r>1 el campo lejano se dibuja aparte, a r veces más detalle */
  size(w, h, r = 1) {
    if (this.w === w && this.h === h && this.r2 === r) return; this.free(); this.w = w; this.h = h; this.r2 = r; const mk = (a, b, z) => { const o = { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, stencilBuffer: true, generateMipmaps: false }; if (z) { const d = new THREE.DepthTexture(a, b); d.format = THREE.DepthStencilFormat; d.type = THREE.UnsignedInt248Type; d.minFilter = d.magFilter = THREE.NearestFilter; o.depthTexture = d; } return new THREE.WebGLRenderTarget(a, b, o); };
    this.rt = mk(w, h, r > 1); if (r > 1) this.rf = mk(w * r, h * r); this.U.tC.value = this.rt.texture; this.U.uS.value.set(w, h); this.U.uFu.value.set(w, h); this.U.uZs.value.set(w, h);
  }
  pal(key) { this.U.tP.value = palette(key); }
  /** lejos: { s, z } separa los dos campos en ese plano; el de allá va con el mismo detalle por personaje que el de aquí */
  render(sc, cam, t, to = null, lejos = null) {
    const U = this.U, r = this.r, k = to ? 1 : this.r2 || 1; U.uTime.value = t; U.uFl.value = this.flash; U.uR.value = k; U.uK.value = 1; U.uOf.value.set(0, 0); U.uLe.value = 0; U.tC.value = this.rt.texture; U.uS.value.set(this.w, this.h); r.setRenderTarget(this.rt); r.clear(); r.render(sc, cam); r.setRenderTarget(to); r.render(this.s, this.c);
    if (lejos && k > 1 && this.rf) {
      // Franja de arriba hasta la línea de la red
      const W = this.w * k, H = this.h * k, v = this.v3 || (this.v3 = new THREE.Vector3()); let y = 1; for (const x of [-40, -11, 11, 40]) { v.set(x, -.4, lejos.z * lejos.s).project(cam); if (Math.abs(v.x) < 1.6 && v.z < 1) y = Math.min(y, v.y); } const h = Math.min(H, Math.max(8, Math.ceil((1 - y) / 2 * H) + k * 2)); if (y >= 1) { r.setRenderTarget(null); return; }
      U.uIV.value.copy(cam.projectionMatrix).multiply(cam.matrixWorldInverse).invert(); U.tZ.value = this.rt.depthTexture; U.uPz.value.set(lejos.s, lejos.z);
      cam.setViewOffset(W, H, 0, 0, W, h); this.rf.viewport.set(0, 0, W, h); this.rf.scissor.set(0, 0, W, h); this.rf.scissorTest = true; r.setRenderTarget(this.rf); r.clear(); r.render(sc, cam); cam.clearViewOffset();
      U.tC.value = this.rf.texture; U.uS.value.set(W, h); U.uR.value = 1; U.uK.value = k; U.uOf.value.set(0, H - h); U.uLe.value = k; const a = r.autoClear; r.autoClear = false; r.setRenderTarget(null); r.setViewport(0, H - h, W, h); r.setScissor(0, H - h, W, h); r.setScissorTest(true); r.render(this.s, this.c); r.setScissorTest(false); r.setViewport(0, 0, W, H); r.autoClear = a; U.tZ.value = null;
    }
    r.setRenderTarget(null);
  }
  free() { if (this.rt) { if (this.rt.depthTexture) this.rt.depthTexture.dispose(); this.rt.dispose(); } if (this.rf) this.rf.dispose(); this.rt = this.rf = null; this.w = 0; }
}
