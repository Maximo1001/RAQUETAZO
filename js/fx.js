// Efectos elementales en píxeles: partículas opacas con colores planos por edad y tramado, estela y marcas de suelo.
import { COMO } from './data/ultis.js';
import * as THREE from 'three';
import { OJO } from './lod.js';
import { BAY, NOISE } from './px.js';
export const K = { humo: 0, fuego: 1, agua: 2, viento: 3, roca: 4, chispa: 5, destello: 6, astro: 7, gota: 8, hoja: 9, anillo: 10, rayo: 11, estallido: 12, corte: 13, burbuja: 14, corazon: 15, nota: 16, cuadro: 17, estrella: 18, copo: 19, naipe: 20, moneda: 21, engranaje: 22, pluma: 23, cristal: 24, calavera: 25, luna: 26, herradura: 27 };
const H = (h) => { const n = parseInt(h.slice(1), 16); return [(n >> 16 & 255) / 255, (n >> 8 & 255) / 255, (n & 255) / 255]; };
/** Colores de cada elemento: c materia, d polvo, f hoja, r fragmento, l luz */
export const EL = {
  agua: { c: H('#4ab8d8'), d: H('#dff4f0'), f: H('#ee8a38'), r: H('#8a7a96'), l: '#7fe4ee' }, aire: { c: H('#fff0c8'), d: H('#f6e2c0'), f: H('#f39a9a'), r: H('#d9a47c'), l: '#fff0b8' }, fuego: { c: H('#ff8a30'), d: H('#5a4048'), f: H('#ffa132'), r: H('#3c2a3c'), l: '#ffa132' },
  tierra: { c: H('#b4d066'), d: H('#e8b888'), f: H('#94b850'), r: H('#a85a44'), l: '#d8ee72' }, cosmos: { c: H('#b8a0ff'), d: H('#5a56b4'), f: H('#dca0d8'), r: H('#625e92'), l: '#b8c8ff' }, hielo: { c: H('#aeeaff'), d: H('#f4faff'), f: H('#ffffff'), r: H('#80b0d0'), l: '#c8f4ff' },
  neon: { c: H('#ff64a8'), d: H('#8a7ad0'), f: H('#4ce0e8'), r: H('#4ce0e8'), l: '#ff8ac0' }, glam: { c: H('#ff8ad0'), d: H('#c87ad8'), f: H('#ffd23a'), r: H('#8af0ff'), l: '#ffb0dc' }, loto: { c: H('#ffb05a'), d: H('#e8c8a0'), f: H('#ff8ab0'), r: H('#c8283c'), l: '#ffd08a' }, templo: { c: H('#ffb05a'), d: H('#d8c8b8'), f: H('#ff9ab8'), r: H('#c8283c'), l: '#ffc88a' }, runa: { c: H('#b4e84a'), d: H('#8a7ab8'), f: H('#7cc060'), r: H('#5c4878'), l: '#c8ff6a' }, desierto: { c: H('#f8dca0'), d: H('#f0c888'), f: H('#fff0c8'), r: H('#c87848'), l: '#ffe49c' },
  corona: { c: H('#ffc83a'), d: H('#e0b098'), f: H('#ff8a5a'), r: H('#a07c84'), l: '#ffe0a0' },
  piramides: { c: H('#ffc868'), d: H('#ecbca0'), f: H('#ff9c5c'), r: H('#b46c68'), l: '#ffdc98' }, coloso: { c: H('#f8b480'), d: H('#ffdc9c'), f: H('#fff0c8'), r: H('#b84c40'), l: '#ffc868' }, setas: { c: H('#a0ffd0'), d: H('#8cb4b8'), f: H('#f470a4'), r: H('#4c6884'), l: '#a0ffd0' }, arrecife: { c: H('#78d0d8'), d: H('#d0ece4'), f: H('#ff8c84'), r: H('#5088ac'), l: '#a0f0f0' },
};
const R = Math.random, TAU = 6.2832;
export class Fx {
  constructor(scene, n = 640) {
    this.n = n; this.i = 0; this.t = 0; this.until = 0; const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.instanceCount = n;
    this.b = {}; for (const [k, s] of [['aP', 4], ['aV', 4], ['aC', 4], ['aS', 4], ['aR', 2]]) { const a = new THREE.InstancedBufferAttribute(new Float32Array(n * s), s); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, a); this.b[k] = a; } this.b.aP.array.fill(-99);
    const m = this.m = new THREE.ShaderMaterial({ depthWrite: false, side: THREE.DoubleSide, uniforms: { uT: { value: 0 }, uL: { value: new THREE.Color(1, 1, 1) } }, vertexShader: `attribute vec4 aP,aV,aC,aS;attribute vec2 aR;uniform float uT;varying vec2 q;varying vec4 c;varying vec3 z;
      void main(){float t=uT-aP.w,a=t/aV.w;q=position.xy;c=aC;z=vec3(a,aR.x,t);if(a<0.||a>=1.){gl_Position=vec4(2.,2.,2.,1.);return;}
      float k=max(aS.w,.01),e=exp(-k*t);vec3 p=aP.xyz+aV.xyz*(1.-e)/k;p.y-=aS.z*t*t*.5;vec3 v=aV.xyz*e;v.y-=aS.z*t;float T=floor(aC.a+.5);if(p.y<.03&&T>3.5){p.y=.03;v*=.2;}
      float s=aS.x*(1.+aS.y*(1.-exp((T>9.5&&T<10.5?-6.:-3.)*a)));{float px=-(viewMatrix*vec4(p,1.)).z*.0026;s=max(s,px);}vec4 mv=viewMatrix*vec4(p,1.);vec2 o=position.xy;
      if(aR.y>0.){vec3 w=(viewMatrix*vec4(v,0.)).xyz;vec2 d=w.xy;float l=length(d);d=l>.001?d/l:vec2(0.,1.);o=vec2(-d.y,d.x)*o.x+d*o.y*(1.+aR.y*l);}else{float r=aR.x*6.283+t*(aR.x-.5)*(T==4.||T==9.?16.:1.6);if(T==1.)r=(aR.x-.5)*.9;o=mat2(cos(r),sin(r),-sin(r),cos(r))*o;if(T==9.)o.x*=cos(t*(5.+aR.x*6.));}
      mv.xy+=o*s;gl_Position=projectionMatrix*mv;}`,
      fragmentShader: `varying vec2 q;varying vec4 c;varying vec3 z;${BAY}${NOISE}
      void main(){float r=length(q),a=z.x,T=floor(c.a+.5),B=bay(gl_FragCoord.xy);vec3 C=c.rgb,W=vec3(1.,.98,.92);float al=1.;vec2 sd=vec2(z.y*37.,z.y*91.);if(r>1.&&T!=4.&&T!=3.&&T!=11.)discard;
      if(T==0.){float n=fb(q*1.6+sd);if(r>.62+.5*n)discard;al=1.15-a*1.3;C=mix(C*.72,mix(C,W,.4),step(.0,q.y*.7-q.x*.3+n*.6-.3));}
      else if(T==1.){vec2 p=q;p.x*=1.+.35*(q.y+1.);float n=fb(p*vec2(1.7,1.2)+sd-vec2(0.,z.z*3.));float d=1.35-length(p)*1.25-(1.-n)*.75-a*.95;if(d<0.)discard;C=d>.52?W:d>.34?vec3(1.,.88,.45):d>.17?vec3(1.,.60,.19):a>.55?vec3(.55,.12,.17):vec3(.90,.30,.13);}
      else if(T==2.){float n=fb(q*2.2+sd+vec2(0.,z.z));float d=n*.9+.55-r-a*.75;if(d<0.)discard;C=d<.12?W:d>.42?mix(C,W,.45):C;}
      else if(T==3.){float w=abs(q.x+sin(q.y*2.+z.y*6.)*.22);if(w>.10||abs(q.y)>1.-a*.6)discard;C=mix(C,W,.5);al=1.2-a;}
      else if(T==4.){vec2 e=abs(q);float s=.55+.25*fract(z.y*7.);if(max(e.x,e.y*1.2)>s||e.x+e.y>s*1.5)discard;C=q.y+q.x*.4>.15?mix(C,W,.35):q.y>-.25?C:C*.55;}
      else if(T==5.){if(abs(q.x)>.5+.5*(q.y))discard;C=q.y>.3?W:a>.6?C*.75:C;}
      else if(T==6.){float d=min(abs(q.x),abs(q.y))*7.+max(abs(q.x),abs(q.y));float k=(1.-a);if(r>.42*k&&d>k)discard;C=r<.30*k?W:mix(C,W,.35);}
      else if(T==7.){float d=min(abs(q.x),abs(q.y))*6.+max(abs(q.x),abs(q.y));if(d>sin(a*3.14))discard;C=r<.3?W:C;}
      else if(T==8.){C=q.y>-.1?mix(C,W,.6):C;}
      else if(T==10.){float w=.10*(1.-a)*(1.-a)+.03,g=atan(q.y,q.x);float e=.93-r+.05*sin(g*7.+z.y*40.);if(e<0.||e>w)discard;C=e<w*.4?W:C;al=1.7-a*1.5;}
      else if(T==11.){float k=floor(z.z*26.+z.y*9.),x=(hs(vec2(floor(q.y*4.+4.),k))-.5)*1.1,x2=(hs(vec2(floor(q.y*4.+4.)+1.,k))-.5)*1.1,m=mix(x,x2,fract(q.y*4.+4.)),d=abs(q.x-m);if(d>.30*(1.-a*.6)||abs(q.y)>1.)discard;C=d<.13?W:C;}
      else if(T==12.){float g=atan(q.y,q.x)/6.2832*(9.+floor(z.y*4.))+z.y,k=abs(fract(g)-.5)*2.,h=.46+.50*k*k*(.7+.3*hs(vec2(floor(g),z.y)));h*=a<.25?.7+a*1.2:1.;if(r>h||r<(a-.35)*1.5*h)discard;C=r<h*.52?W:r<h*.80?mix(C,W,.45):C;}
      else if(T==13.){float d=length(q-vec2(-.42,0.));if(r>.98||d<.86+.10*a)discard;C=r>.86?W:C;al=1.5-a*1.3;}
      else if(T==14.){if(r<.74&&!(q.x<-.2&&q.x>-.45&&q.y>.2&&q.y<.5))discard;C=q.y>.1?W:C;}
      else if(T==15.){vec2 p=q*1.15;p.y=-p.y+.15;p.x=abs(p.x);float d=p.y<-.0?length(p-vec2(.40,-.10))-.42:p.x*.78+p.y*.72-.62;if(d>0.)discard;C=length(q-vec2(-.34,.34))<.17?W:q.x+q.y*-.6>.45?C*.72:C;al=1.7-a*1.5;}
      else if(T==16.){float d=length((q-vec2(-.30,-.52))*vec2(.85,1.15))-.30;d=min(d,max(abs(q.x+.02)-.08,abs(q.y-.10)-.70));d=min(d,max(abs(q.x-.20)-.26,abs(q.y-.66+q.x*.45)-.17));if(d>0.)discard;C=q.y>.45?W:C;al=1.7-a*1.5;}
      else if(T==17.){vec2 e=abs(q);if(max(e.x,e.y)>.66*(1.-a*.7))discard;C=q.x<-.3||q.y>.3?mix(C,W,.55):q.x>.4||q.y<-.4?C*.65:C;}
      else if(T==18.){float g=abs(fract(atan(q.x,q.y)/1.2566+z.z*.4)-.5)*2.,d=.42+.52*g*g;if(r>d*(1.-a*.4))discard;C=r<d*.5?W:C;al=1.7-a*1.5;}
      else if(T==19.){float g=atan(q.y,q.x)+z.z,k=abs(fract(g/1.0472+.5)-.5)*1.0472*r;float d=min(k-.07,max(abs(r-.55)-.07,k-.24));if(d>0.||r>.95)discard;C=r<.3?W:C;al=1.7-a*1.5;}
      else if(T==20.){vec2 e=abs(q);if(e.x>.58||e.y>.86)discard;float m=e.x+e.y*.8;C=e.x>.48||e.y>.76?C*.55:m<.26?(z.y>.5?vec3(.90,.18,.28):vec3(.13,.11,.22)):C;al=1.7-a*1.5;}
      else if(T==21.){float k=max(.12,abs(cos(z.z*9.+z.y*6.)));vec2 p=vec2(q.x/k,q.y);float d=length(p);if(d>.86)discard;C=d>.68?C*.68:abs(p.x)<.14&&abs(p.y)<.42?C*.7:p.x+p.y<-.5?W:C;al=1.7-a*1.5;}
      else if(T==22.){float g=atan(q.y,q.x)+z.z*2.5,k=step(.0,sin(g*8.));if(r>.68+.22*k||r<.24)discard;C=r<.38?C*.6:q.y-q.x>.35?W:C;al=1.7-a*1.5;}
      else if(T==23.){float w=.34*(1.-q.y*q.y)*(q.y>-.5?1.:.35);if(abs(q.x)>w)discard;C=abs(q.x)<.05?C*.62:q.x>0.?C:mix(C,W,.5);if(fract(q.y*4.+q.x*2.)<.16&&abs(q.x)>.1)discard;al=1.6-a*1.4;}
      else if(T==24.){vec2 e=abs(q);if(e.x*1.7+e.y>.95)discard;C=q.x>.08?C*.70:q.x<-.14?W:C;al=1.7-a*1.5;}
      else if(T==25.){vec2 p=q-vec2(0.,.14);float d=length(p*vec2(1.,1.05));bool j=abs(q.x)<.36&&q.y<-.2&&q.y>-.74;if(d>.70&&!j)discard;C=length(vec2(abs(p.x)-.27,p.y+.06))<.18||(abs(q.x)<.08&&q.y>-.32&&q.y<-.16)||(j&&q.y<-.46&&fract(q.x*5.+.5)<.3)?vec3(.12,.10,.22):p.x+p.y>.3?W:C;al=1.7-a*1.5;}
      else if(T==26.){if(r>.88||length(q-vec2(.38,.16))<.72)discard;C=q.x<-.55?W:C;al=1.7-a*1.5;}
      else if(T==27.){float d=abs(length(q-vec2(0.,.12))-.56);if(d>.20||(q.y<-.55)||(q.y<-.1&&abs(q.x)<.34))discard;C=d<.06&&fract(atan(q.y,q.x)*2.2)<.35?C*.4:q.y>.3?W:C;al=1.7-a*1.5;}
      else{float w=abs(q.x)-.46*(1.-q.y*q.y);if(w>0.)discard;C=q.x>0.?C:C*.78;al=1.6-a*1.4;}
      if(al<B)discard;gl_FragColor=vec4(C,4./255.);}` });
    this.o = new THREE.Mesh(g, m); this.o.frustumCulled = false; this.o.renderOrder = 8; this.o.visible = false; scene.add(this.o);
  }
  /** Nace una partícula: tipo, sitio, velocidad, tamaño, vida, color y comportamiento */
  put(k, x, y, z, vx, vy, vz, s, life, c, grow = 0, g = 0, drag = 1.5, st = 0, wait = 0) {
    if (OJO.n > 1 && Math.random() < .18 * OJO.n) return;
    if (this.ojos) { const q = this.ojos, d = Math.hypot(x - q.x, y - q.y, z - q.z); if (d < 3.6) { s *= Math.max(.10, (d / 3.6) ** 1.5 * .8); grow *= .6; } } // En primera persona, lo que estalla delante de la cara no puede tapar la pista
    const i = this.i++ % this.n, B = this.b; B.aP.array.set([x, y, z, this.t + wait], i * 4); B.aV.array.set([vx, vy, vz, life], i * 4); B.aC.array.set([c[0], c[1], c[2], k], i * 4); B.aS.array.set([s, grow, g, drag], i * 4); B.aR.array.set([R(), st], i * 2); this.until = Math.max(this.until, this.t + life + wait); this.dirty = true;
  }
  step(dt) { this.t += dt; this.m.uniforms.uT.value = this.t; this.o.visible = this.t < this.until; if (this.dirty) { for (const k in this.b) this.b[k].needsUpdate = true; this.dirty = false; } if (this.t > 600 && !this.o.visible) { this.t = 0; this.until = 0; this.b.aP.array.fill(-99); this.dirty = true; } }
  /** Dirección al azar dentro de una esfera, sesgada hacia (dx,dy,dz) */
  each(n, f) { for (let i = 0; i < n; i++) { const a = R() * TAU, u = R() * 2 - 1, r = Math.sqrt(1 - u * u); f(Math.cos(a) * r, u, Math.sin(a) * r, i); } }
  flash(x, y, z, c, s = 1, life = .2) { this.put(K.destello, x, y, z, 0, 0, 0, s, life, c, .5, 0, 1); }
  sparks(x, y, z, n, c, sp, dx, dy, dz, g = 9, s = .016, life = .4) { this.each(n, (a, b, d) => { const v = sp * (.3 + R() * .8); this.put(K.chispa, x, y, z, (a * .7 + dx) * v, (b * .6 + dy) * v, (d * .7 + dz) * v, s * 1.5 * (.7 + R() * .7), life * (.5 + R() * .8), c, 0, g, 2.6, .55); }); }
  /** Impacto por capas: estallido, onda, esquirlas hacia donde sale la bola y humo que llega después */
  golpe(x, y, z, c, k = 1, dx = 0, dy = .1, dz = 0, el = null) {
    this.put(K.estallido, x, y, z, 0, 0, 0, .34 + .42 * k, .13 + .05 * k, c, .35, 0, 1); this.put(K.anillo, x, y, z, dx * .6, 0, dz * .6, .16 * k + .1, .26 + .06 * k, c, 2.6, 0, 1, 0, .02); if (k > .9) this.put(K.anillo, x, y, z, dx, 0, dz, .22 * k, .42, [1, 1, 1], 3.2, 0, 1, 0, .07);
    const n = Math.round(5 + k * 9); for (let i = 0; i < n; i++) { const a = R() * TAU, s = .25 + R() * .5, v = (7 + R() * 9) * (.6 + k * .4); this.put(K.chispa, x, y, z, (dx * 1.1 + Math.cos(a) * s) * v, (dy + Math.sin(a) * s) * v, (dz * 1.1 + Math.sin(a * 1.7) * s) * v, .030 + .014 * k * R(), .20 + R() * .22, R() < .4 ? [1, 1, 1] : c, 0, 3, 3.4, .16); }
    if (k > .7) for (let i = 0; i < 4; i++) { const a = i * 1.57 + R(); this.put(K.humo, x, y, z, Math.cos(a) * 1.5 + dx * 2, Math.sin(a) * 1.2, dz * 2, .10 * k, .42, el ? EL[el].d : [1, .97, .9], 2, 0, 3, 0, .05); }
  }
  /** Golpe con efecto comprado: cambia las esquirlas por la forma elegida */
  capricho(e, x, y, z, k = 1, dx = 0, dy = .1, dz = 0) { const n = Math.round(6 + k * 9); this.each(n, (a, b, d, i) => { const v = (2.6 + R() * 4) * (.6 + k * .5), c = e.c[i % e.c.length]; this.put(K[e.k], x, y, z, (a * .8 + dx * .9) * v, (Math.abs(b) * .9 + .25 + dy) * v * .8, (d * .8 + dz * .9) * v, (e.s || .13) * (.7 + R() * .6) * (.8 + k * .3), .55 + R() * .5, c, .2, e.g ?? 5, 2.2, 0, R() * .05); }); this.put(K.anillo, x, y, z, 0, 0, 0, .3 * k, .34, e.c[0], 2.6, 0, 1); }
  /** Partículas que va soltando la raqueta con aura */
  halito(e, x, y, z) { const c = e.c[Math.floor(R() * e.c.length)]; this.put(K[e.k], x + (R() - .5) * .22, y + (R() - .5) * .22, z + (R() - .5) * .22, (R() - .5) * .5, (e.v ?? .6) * (.6 + R() * .6), (R() - .5) * .5, (e.s || .07) * (.7 + R() * .6), .5 + R() * .4, c, .2, 0, 1.4); }
  /** Rayo de a hasta b por tramos */
  bolt(x0, y0, z0, x1, y1, z1, c, w = .3, life = .16) { const L = Math.hypot(x1 - x0, y1 - y0, z1 - z0) || 1, n = Math.max(1, Math.round(L / 1.6)), v = 6; for (let i = 0; i < n; i++) { const f = (i + .5) / n; this.put(K.rayo, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, z0 + (z1 - z0) * f, (x1 - x0) / L * .5, (y1 - y0) / L * .5, (z1 - z0) / L * .5, L / n * .52, life * (.7 + R() * .6), c, 0, 0, .1, .001, i * .008); } void v; }
  /** Onda que corre por el suelo levantando polvo */
  onda(x, z, c, k = 1, el = 'tierra') { const n = Math.round(14 + 10 * k), E = EL[el] || EL.tierra; for (let i = 0; i < n; i++) { const a = i / n * TAU, v = 7 * k; this.put(K.humo, x + Math.cos(a) * .3, .08, z + Math.sin(a) * .3, Math.cos(a) * v, .5, Math.sin(a) * v, .16 * k, .5 + R() * .25, E.d, 1.8, -.2, 2.6); if (i % 2) this.put(K.chispa, x, .1, z, Math.cos(a) * v * 1.7, 1.2 + R() * 2, Math.sin(a) * v * 1.7, .035, .4, c, 0, 5, 2.4, .2); } this.put(K.anillo, x, .5, z, 0, 0, 0, .5 * k, .4, c, 2.6, 0, 1); }
  dust(x, z, n, c, k = 1) { this.each(n, (a, b, d) => this.put(K.humo, x + a * .12, .06, z + d * .12, a * 1.5 * k, (.25 + R() * .7) * k, d * 1.5 * k, .13 * k * (.6 + R() * .8), .5 + R() * .5, c, 2.4, -.15, 3.2)); }
  /** Descarga de un elemento: la materia manda. k = fuerza, (dx,dz) = hacia dónde sale */
  blast(el, x, y, z, k = 1, dx = 0, dz = 0) {
    const E = EL[el]; el = { piramides: 'desierto', corona: 'desierto', coloso: 'desierto', setas: 'cosmos', arrecife: 'agua' }[el] || el; const n = (a) => Math.round(a * Math.min(1.8, .5 + k * .6)), low = y < .4;
    this.flash(x, y + .1, z, E.c, .9 * k + .3, .24); this.put(K.estallido, x, y + .15, z, 0, 0, 0, .55 * k + .15, .20, E.c, .4, 0, 1); this.put(K.anillo, x, y + .15, z, 0, 0, 0, .34 * k, .38, E.c, 2.6, 0, 1, 0, .04); if (k > 1.3) { this.put(K.anillo, x, y + .2, z, 0, 0, 0, .5 * k, .55, [1, 1, 1], 2.8, 0, 1, 0, .12); this.segunda(el, x, y, z, k); }
    if (el === 'agua') { this.each(n(9), (a, b, d) => this.put(K.agua, x, y, z, (a + dx) * 2.6 * k, (Math.abs(b) * (low ? 2.6 : 1.1) + .5) * 1.5 * k, (d + dz) * 2.6 * k, .24 * k * (.7 + R() * .6), .4 + R() * .35, E.c, 1.6, 5, 2.4)); this.each(n(16), (a, b, d) => this.put(K.gota, x, y, z, (a + dx) * 4.2 * k, (Math.abs(b) + .5) * 3.4 * k, (d + dz) * 4.2 * k, .018 + R() * .03, .5 + R() * .45, [.75, .95, 1], 0, 11, .8)); }
    else if (el === 'aire') { this.each(n(14), (a, b, d) => this.put(K.viento, x + a * .2, y + b * .1, z + d * .2, (-d * 1.4 + dx) * 4 * k, (Math.abs(b) * .5 + .2) * 2.4 * k, (a * 1.4 + dz) * 4 * k, .20 * k, .35 + R() * .3, E.c, .3, 0, 3, .55)); this.each(n(5), (a, b, d) => this.put(K.hoja, x, y + .1, z, a * 3 * k, 1.4 + R() * 2, d * 3 * k, .05, 1 + R() * .7, E.f, 0, 2.2, 2)); this.dust(x, z, low ? n(6) : 0, E.d, k); }
    else if (el === 'fuego') { this.each(n(11), (a, b, d) => this.put(K.fuego, x + a * .08, y + .1, z + d * .08, (a + dx) * 2.1 * k, (Math.abs(b) + .5) * 1.8 * k, (d + dz) * 2.1 * k, .27 * k * (.7 + R() * .7), .32 + R() * .3, E.c, 1.1, -2.2, 2.8)); this.sparks(x, y, z, n(16), [1, .63, .2], 7 * k, dx, .6, dz, 5, .014, .7); this.each(n(3), (a, b, d) => this.put(K.humo, x + a * .3, y + .7, z + d * .3, a * 1.2, 1.9, d * 1.2, .18 * k, .9 + R() * .5, E.d, 2.4, -.8, 2)); }
    else if (el === 'tierra') { this.each(n(15), (a, b, d) => this.put(K.roca, x + a * .15, Math.max(.06, y), z + d * .15, (a + dx) * 3.1 * k, (Math.abs(b) + .6) * 3.6 * k, (d + dz) * 3.1 * k, .035 + R() * .07 * k, .65 + R() * .4, E.r, 0, 12, .5)); this.dust(x, z, n(9), E.d, 1.2 * k); this.each(n(5), (a, b, d) => this.put(K.chispa, x, y, z, a * 3, 2 + R() * 3, d * 3, .014, .5, E.c, 0, 8, 1.6, .5)); }
    else if (el === 'hielo') { this.each(n(14), (a, b, d) => this.put(K.roca, x + a * .12, Math.max(.06, y), z + d * .12, (a + dx) * 3.4 * k, (Math.abs(b) + .5) * 3.4 * k, (d + dz) * 3.4 * k, .03 + R() * .06 * k, .6 + R() * .4, R() < .5 ? E.c : E.r, 0, 11, .6)); this.each(n(9), (a, b, d) => this.put(K.astro, x + a * .3, y + Math.abs(b) * .4, z + d * .3, a * 1.6 * k, .6 + b * .6, d * 1.6 * k, .08 + R() * .08, .6 + R() * .4, E.f, .2, .6, 2.4)); this.dust(x, z, n(9), E.d, 1.3 * k); }
    else if (el === 'desierto') { this.dust(x, z, n(14), E.d, 1.7 * k); this.each(n(12), (a, b, d) => this.put(K.gota, x, y, z, (a + dx) * 3.4 * k, (Math.abs(b) + .5) * 2.8 * k, (d + dz) * 3.4 * k, .02 + R() * .03, .6 + R() * .4, E.c, 0, 10, .8)); }
    else if (el === 'neon') { this.sparks(x, y, z, n(20), E.f, 7 * k, dx, .5, dz, 4, .016, .55); this.sparks(x, y, z, n(12), E.c, 6 * k, dx, .5, dz, 4, .016, .6); this.each(n(6), (a, b, d) => this.put(K.destello, x + a * .5 * k, y + Math.abs(b) * .5, z + d * .5 * k, 0, 0, 0, .14 * k, .3 + R() * .2, R() < .5 ? E.c : E.f, 0, 0, 1)); }
    else if (el === 'loto' || el === 'templo') { this.each(n(14), (a, b, d, i) => this.put([K.hoja, K.chispa, K.humo][i % 3], x + a * .15, y + .1, z + d * .15, (a + dx) * 4 * k, (Math.abs(b) + .4) * 3 * k, (d + dz) * 4 * k, .08 + R() * .08, .7, i % 3 ? E.f : E.c, .3, i % 3 === 0 ? 1.5 : 3, 1.2, i % 3 === 1 ? .3 : 0)); this.put(K.anillo, x, y + .2, z, 0, 0, 0, .5, .35, E.c, 2.4, 0, 1); }
    else if (el === 'runa') { this.each(n(12), (a, b, d, i) => this.put([K.hoja, K.luna, K.hoja][i % 3], x + a * .15, y + .1, z + d * .15, (a + dx) * 3.4 * k, (Math.abs(b) + .5) * 3 * k, (d + dz) * 3.4 * k, .07 + R() * .08, .7 + R() * .6, [E.c, [.54, 1, .82], E.f][i % 3], .1, 4, 1.8)); this.each(n(6), (a, b, d) => this.put(K.roca, x + a * .1, Math.max(.05, y), z + d * .1, a * 2.6 * k, (Math.abs(b) + .6) * 3 * k, d * 2.6 * k, .03 + R() * .05 * k, .6 + R() * .3, E.r, 0, 11, .6)); this.dust(x, z, n(7), E.d, 1.1 * k); }
    else if (el === 'glam') { this.each(n(12), (a, b, d, i) => this.put([K.estrella, K.corazon, K.astro][i % 3], x + a * .15, y + .1, z + d * .15, (a + dx) * 3.2 * k, (Math.abs(b) + .5) * 2.8 * k, (d + dz) * 3.2 * k, .12 + R() * .12, .6 + R() * .5, [E.c, E.f, E.r][i % 3], .2, 5, 2)); this.each(n(7), (a, b, d) => this.put(K.destello, x + a * .9 * k, y + Math.abs(b) * 1.1 * k, z + d * .9 * k, 0, 0, 0, .22 * k, .14 + R() * .12, [1, 1, 1], .4, 0, 1, 0, R() * .22)); }
    else { this.each(n(13), (a, b, d) => this.put(K.astro, x + a * .3 * k, y + b * .3 * k, z + d * .3 * k, a * 2.2 * k, b * 1.6 * k + .6, d * 2.2 * k, .09 + R() * .13, .5 + R() * .5, E.c, .4, 0, 3)); this.each(n(6), (a, b, d) => this.put(K.humo, x, y + .1, z, a * 1.6 * k, .5, d * 1.6 * k, .28 * k, .6 + R() * .3, E.d, 1.6, -.4, 3)); this.sparks(x, y, z, n(7), [.94, .98, 1], 6 * k, dx, .3, dz, 0, .013, .45); }
  }
  /** Segundo tiempo de las descargas grandes: lo que llega un instante después */
  segunda(el, x, y, z, k) {
    const e = { piramides: 'desierto', corona: 'desierto', coloso: 'desierto', setas: 'cosmos', arrecife: 'agua' }[el] || el, E = EL[el];
    if (e === 'fuego') { for (let i = 0; i < 12; i++) { const a = R() * TAU, r = R() * .5 * k; this.put(K.fuego, x + Math.cos(a) * r, y, z + Math.sin(a) * r, 0, 3.4 + R() * 3 * k, 0, .32 * k, .5 + R() * .3, E.c, .8, -2, 1.2, 0, .06 + R() * .16); } for (let i = 0; i < 6; i++) this.put(K.humo, x + (R() - .5) * k, y + 1, z + (R() - .5) * k, 0, 2.4, 0, .4 * k, 1.1, E.d, 1.8, -.4, 1.2, 0, .18 + R() * .2); }
    else if (e === 'agua') for (let i = 0; i < 18; i++) { const a = i / 18 * TAU; this.put(K.agua, x + Math.cos(a) * .5 * k, y, z + Math.sin(a) * .5 * k, Math.cos(a) * 1.4 * k, 4.2 + R() * 2.4 * k, Math.sin(a) * 1.4 * k, .22 * k, .6, E.c, 1, 9, .8, 0, .05); if (i % 3 === 0) this.put(K.burbuja, x, y + .2, z, (R() - .5) * 3, 1.5 + R() * 2, (R() - .5) * 3, .08 + R() * .1, 1, E.c, .3, -.5, 1.2, 0, .12); }
    else if (e === 'hielo') for (let i = 0; i < 9; i++) { const a = i / 9 * TAU; this.put(K.astro, x + Math.cos(a) * .9 * k, y + .3 + R() * .8, z + Math.sin(a) * .9 * k, 0, .4, 0, .26 * k, .6, E.c, .2, 0, 1, 0, .06 + i * .015); }
    else if (e === 'aire') for (let i = 0; i < 22; i++) { const a = i * .9, h = i / 22; this.put(K.viento, x + Math.cos(a) * (.3 + h) * k, y + h * 2.6 * k, z + Math.sin(a) * (.3 + h) * k, -Math.sin(a) * 6 * k, 1.6, Math.cos(a) * 6 * k, .24 * k, .4, E.c, .3, 0, 1, .4, h * .22); }
    else if (e === 'tierra' || e === 'desierto') { for (let i = 0; i < 12; i++) { const a = i / 12 * TAU, r = 1.1 * k; this.put(K.roca, x + Math.cos(a) * r, .1, z + Math.sin(a) * r, Math.cos(a), 4.5 + R() * 3, Math.sin(a), .10 + R() * .08 * k, .8, E.r, 0, 13, .3, 0, .10); this.put(K.humo, x + Math.cos(a) * r, .1, z + Math.sin(a) * r, Math.cos(a) * 1.4, 1, Math.sin(a) * 1.4, .24 * k, .8, E.d, 2, 0, 1.5, 0, .10); } }
    else for (let i = 0; i < 16; i++) { const a = R() * TAU, r = 1.6 * k; this.put(K.chispa, x + Math.cos(a) * r, y + (R() - .3) * r, z + Math.sin(a) * r, -Math.cos(a) * 9, 0, -Math.sin(a) * 9, .05, .22, E.c, 0, 0, .4, .2, .06); this.put(K.astro, x, y + .2, z, Math.cos(a) * 4, 1 + R() * 2, Math.sin(a) * 4, .2, .7, E.c, .3, 0, 1.5, 0, .24); }
  }
  /** Rastro que deja la bola */
  wake(el, x, y, z, k = 1) {
    const E = EL[el], D2 = el === 'desierto'; if (D2) { this.put(K.gota, x, y, z, (R() - .5) * 1.4, R() * .6, (R() - .5) * 1.4, .035 * k, .7, E.c, 0, 5, 1); if (R() < .4) this.put(K.humo, x, y, z, 0, .1, 0, .10 * k, .5, E.d, 1.6, 0, 2); return; } const j = () => (R() - .5); if (el === 'agua') { this.put(K.agua, x, y, z, j(), j(), j(), .13 * k, .36, E.c, 1.1, 1.5, 2); if (R() < .6) this.put(K.gota, x, y, z, j() * 1.4, j(), j() * 1.4, .02 + R() * .02, .5, [.75, .95, 1], 0, 8, 1); }
    else if (el === 'aire') this.put(K.viento, x + j() * .2, y + j() * .2, z + j() * .2, j() * 2, j() * 2, j() * 2, .16 * k, .34, E.c, .6, 0, 2, .4); else if (el === 'fuego') { this.put(K.fuego, x, y, z, j() * .6, .4, j() * .6, .17 * k, .34, E.c, .7, -1.6, 2); if (R() < .4) this.sparks(x, y, z, 1, [1, .63, .2], 2.4, 0, .3, 0, 3, .012, .5); }
    else if (el === 'tierra') { this.put(K.humo, x, y, z, j(), j() * .5, j(), .11 * k, .5, E.d, 1.6, 0, 2); if (R() < .45) this.put(K.roca, x, y, z, j() * 1.8, j(), j() * 1.8, .03 + R() * .03, .5, E.r, 0, 9, 1); } else if (el === 'hielo') { this.put(K.humo, x, y, z, j(), j() * .5, j(), .10 * k, .42, E.d, 1.5, 0, 2); if (R() < .7) this.put(K.astro, x + j() * .2, y + j() * .2, z + j() * .2, j() * 1.4, j() - .4, j() * 1.4, .08 * k, .5, E.f, 0, 1.5, 1); } else { this.put(K.astro, x + j() * .2, y + j() * .2, z + j() * .2, j(), j(), j(), .10 * k, .5, E.c, 0, 0, 1); }
  }
  /** Energía que sube alrededor de un jugador preparado */
  /** Estela de los súper: rayo eléctrico, embudo de viento, espiral de agua o lluvia de pétalos */
  superWake(kind, x, y, z, vx, vy, vz, c, t) {
    if (kind === 'anillo') { const L = Math.hypot(vx, vz) || 1, ax = -vz / L, az = vx / L; for (let i = 0; i < 7; i++) { const a = t * 11 + i * TAU / 7, r = .62; this.put(i ? K.astro : K.destello, x + ax * Math.cos(a) * r, y + Math.sin(a) * r, z + az * Math.cos(a) * r, -ax * Math.cos(a) * 1.4, -Math.sin(a) * 1.4, -az * Math.cos(a) * 1.4, .13, .34, i % 2 ? [.78, .28, 1] : [1, .82, .25], 0, 0, .6); } this.put(K.humo, x, y, z, 0, 0, 0, .26, .4, [.14, .06, .24], 1.2, 0, 1); }
    else if (kind === 'dosmil') { for (let i = 0; i < 3; i++) this.put(K.cuadro, x + (R() - .5) * .3, y + (R() - .5) * .3, z + (R() - .5) * .3, -vx * .08 + (R() - .5) * 2, 1 + R() * 2, -vz * .08 + (R() - .5) * 2, .08 + R() * .06, .7, i ? [.85, .78, .68] : [.2, .62, .58], 0, 8, .6); if (R() < .3) this.put(K.anillo, x, y, z, 0, 0, 0, .2, .3, [1, .42, .28], 2.2, 0, 1); }
    kind = COMO[kind] || kind;
    const L = Math.hypot(vx, vz) || 1, nx = -vz / L, nz = vx / L;
    if (kind === 'rayo') { for (let i = 0; i < 2; i++) { const a = R() * TAU, r = .5 + R() * .7; this.bolt(x, y, z, x + nx * Math.cos(a) * r - vx * .03, y + Math.sin(a) * r, z + nz * Math.cos(a) * r - vz * .03, c, .2, .12); } this.put(K.estallido, x, y, z, 0, 0, 0, .34, .10, c, .2, 0, 1); }
    else if (kind === 'tornado') for (let i = 0; i < 4; i++) { const a = t * 26 + i * 1.57, r = .55; this.put(K.fuego, x + nx * Math.cos(a) * r, y + Math.sin(a) * r, z + nz * Math.cos(a) * r, nx * -Math.sin(a) * 5, Math.cos(a) * 5, nz * -Math.sin(a) * 5, .24, .34, c, .6, 0, 2); if (i < 2) this.put(K.viento, x + nx * Math.cos(a) * r, y + Math.sin(a) * r, z + nz * Math.cos(a) * r, nx * -Math.sin(a) * 9, Math.cos(a) * 9, nz * -Math.sin(a) * 9, .24, .3, [1, .95, .85], .3, 0, 1, .3); }
    else if (kind === 'reloj') { this.put(K.anillo, x, y, z, 0, 0, 0, .20, .34, c, 1.1, 0, 1); for (let i = 0; i < 3; i++) { const a = t * 9 + i * 2.09, r = .46; this.put(K.astro, x + nx * Math.cos(a) * r, y + Math.sin(a) * r, z + nz * Math.cos(a) * r, 0, 0, 0, .13, .45, i ? c : [1, .88, .45], 0, 0, 1); } if (R() < .5) this.put(K.chispa, x, y, z, (R() - .5) * 3, (R() - .5) * 3, (R() - .5) * 3, .03, .5, [1, .85, .4], 0, 2, 1); }
    else if (kind === 'sombra') { for (let i = 0; i < 2; i++) this.put(K.humo, x + (R() - .5) * .2, .10 + R() * .1, z + (R() - .5) * .2, (R() - .5) * .8, .2, (R() - .5) * .8, .15, .5, i ? [.16, .12, .34] : c, 1.4, -.2, 2); if (R() < .25) this.put(K.astro, x, y, z, 0, 0, 0, .10, .3, c, 0, 0, 1); }
    else if (kind === 'gigante') { this.put(K.estallido, x - vx * .02, y, z - vz * .02, 0, 0, 0, .52, .12, c, .1, 0, 1); for (let i = 0; i < 3; i++) { const a = R() * TAU, r = .45; this.put(K.humo, x + nx * Math.cos(a) * r, y + Math.sin(a) * r, z + nz * Math.cos(a) * r, vx * .1, .3, vz * .1, .20, .5, [1, .92, .8], 1.2, 0, 2); } if (R() < .5) this.put(K.roca, x, y, z, (R() - .5) * 3, 1, (R() - .5) * 3, .06, .6, c, 0, 9, 1); }
    else if (kind === 'meteoro') { for (let i = 0; i < 4; i++) this.put(K.fuego, x + (R() - .5) * .2, y + (R() - .5) * .2, z + (R() - .5) * .2, -vx * .1 + (R() - .5), -vy * .1 + (R() - .5), -vz * .1, .30, .5, c, .8, -1, 1.6); this.put(K.humo, x, y, z, 0, 0, 0, .18, .8, [.36, .24, .30], 1.8, -.3, 1); if (R() < .6) this.put(K.roca, x, y, z, (R() - .5) * 2, 0, (R() - .5) * 2, .05, .6, [.5, .3, .28], 0, 9, .6); }
    else if (kind === 'zigzag') { this.put(K.corte, x, y, z, 0, 0, 0, .34, .22, c, .5, 0, 1); for (let i = 0; i < 3; i++) this.put(K.chispa, x, y, z, nx * (R() - .5) * 12, (R() - .5) * 3, nz * (R() - .5) * 12, .035, .3, i ? c : [1, 1, 1], 0, 2, 2, .16); }
    else if (kind === 'canguro') { if (R() < .5) this.put(K.anillo, x, y - .1, z, 0, -.6, 0, .13, .32, c, 1.6, 0, 1); for (let i = 0; i < 2; i++) this.put(K.estrella, x, y, z, (R() - .5) * 1.6, -1 - R(), (R() - .5) * 1.6, .11, .55, i ? [1, 1, .9] : c, 0, 3, 1); }
    else if (kind === 'miel') { for (let i = 0; i < 2; i++) this.put(K.gota, x + (R() - .5) * .12, y, z + (R() - .5) * .12, (R() - .5) * .8, -.3, (R() - .5) * .8, .06 + R() * .05, .9, i ? [1, .86, .4] : c, 0, 7, .6); this.put(K.agua, x, y, z, 0, 0, 0, .20, .34, c, .4, 1, 1); }
    else if (kind === 'bumeran') { for (let i = 0; i < 2; i++) { const a = t * 30 + i * Math.PI; this.put(K.corte, x + nx * Math.cos(a) * .3, y, z + nz * Math.cos(a) * .3, 0, 0, 0, .30, .20, i ? [1, 1, .8] : c, .3, 0, 1); } this.put(K.viento, x, y, z, nx * Math.cos(t * 30) * 4, .3, nz * Math.cos(t * 30) * 4, .18, .3, c, .4, 0, 1, .4); }
    else if (kind === 'petardo') { this.sparks(x, y, z, 4, [1, .85, .4], 4, 0, .3, 0, 5, .018, .35); this.put(K.cuadro, x, y, z, (R() - .5) * 2, R(), (R() - .5) * 2, .07, .8, [[1, .3, .4], [1, .82, .3], [.4, .9, .8]][Math.floor(R() * 3)], 0, 3, 1); if (R() < .35) this.put(K.estallido, x + (R() - .5) * .5, y + (R() - .5) * .5, z, 0, 0, 0, .22, .10, c, .5, 0, 1); }
    else if (kind === 'patin') { for (let i = 0; i < 2; i++) this.put(K.copo, x + (R() - .5) * .3, y + (R() - .5) * .3, z + (R() - .5) * .3, (R() - .5), -.2, (R() - .5), .11, .7, i ? [1, 1, 1] : c, 0, 1, 1); this.put(K.humo, x, y, z, 0, 0, 0, .14, .35, [.92, .98, 1], 1.4, 0, 1); }
    else if (kind === 'clones') { const q = Math.floor(t * 30) % 3; this.put(K.cuadro, x, y, z, (R() - .5) * 2, (R() - .5) * 2, (R() - .5) * 2, .10, .4, [c, [.4, .95, 1], [1, .85, .3]][q], .2, 0, 1); this.put(K.destello, x, y, z, 0, 0, 0, .22, .10, [1, 1, 1], 0, 0, 1); }
    else if (kind === 'onda') { if (R() < .6) this.put(K.anillo, x, y, z, vx * .12, 0, vz * .12, .22, .42, c, 2.6, 0, 1); if (R() < .4) this.put(K.nota, x, y, z, (R() - .5) * 2, 1, (R() - .5) * 2, .13, .8, R() < .5 ? c : [1, .95, .7], 0, 0, 1); }
    else if (kind === 'curva') for (let i = 0; i < 3; i++) { const a = t * 18 + i * 2.09, r = .42; this.put(K.agua, x + nx * Math.cos(a) * r, y + Math.sin(a) * r, z + nz * Math.cos(a) * r, 0, .4, 0, .20, .5, c, .8, 2, 1.5); if (R() < .4) this.put(K.burbuja, x, y, z, (R() - .5) * 2, 1, (R() - .5) * 2, .08 + R() * .08, .8, c, .2, -.6, 1); }
    else for (let i = 0; i < 2; i++) { this.put(K.hoja, x + (R() - .5) * .3, y, z + (R() - .5) * .3, (R() - .5) * 2.4, .6 + R(), (R() - .5) * 2.4, .11, 1.1 + R() * .6, i ? [1, .66, .78] : [1, .93, .96], 0, 1.6, 1.2); this.put(K.astro, x, y, z, (R() - .5), (R() - .5), (R() - .5), .16, .5, c, 0, 0, 1); }
  }
  /** Lo que pasa donde bota un súper */
  superBote(kind, x, z, c) {
    kind = COMO[kind] || kind;
    const y = .12, W = [1, 1, 1]; this.flash(x, y + .2, z, c, 1.1, .22); this.put(K.anillo, x, y, z, 0, 0, 0, .5, .5, c, 2.8, 0, 1);
    if (kind === 'gigante') { this.onda(x, z, c, 1.5); for (let i = 0; i < 14; i++) { const a = i / 14 * TAU; this.put(K.roca, x, .1, z, Math.cos(a) * 5, 4 + R() * 3, Math.sin(a) * 5, .10 + R() * .1, .9, [.8, .6, .42], 0, 13, .6); } }
    else if (kind === 'meteoro') { for (let i = 0; i < 16; i++) { const a = R() * TAU, r = R() * .7; this.put(K.fuego, x + Math.cos(a) * r, y, z + Math.sin(a) * r, Math.cos(a) * 2, 3 + R() * 5, Math.sin(a) * 2, .40, .5 + R() * .3, c, 1, -1, 1.6, 0, R() * .1); } this.onda(x, z, [1, .7, .4], 1.3); this.put(K.estallido, x, .6, z, 0, 0, 0, 1.4, .22, c, .4, 0, 1); }
    else if (kind === 'petardo') for (let k = 0; k < 4; k++) { const X = x + (R() - .5) * 1.6, Y = .6 + k * .5, Z = z + (R() - .5) * 1.2, q = [c, [1, .85, .35], [.45, .95, .85], [1, .6, .9]][k]; this.put(K.estallido, X, Y, Z, 0, 0, 0, .7, .2, q, .5, 0, 1, 0, k * .08); this.each(9, (a, b, d) => this.put(K.chispa, X, Y, Z, a * 6, b * 6, d * 6, .045, .6, q, 0, 5, 2, .12, k * .08)); }
    else if (kind === 'miel') for (let i = 0; i < 16; i++) { const a = i / 16 * TAU, r = .2 + R() * .9; this.put(K.agua, x + Math.cos(a) * r, .06, z + Math.sin(a) * r, 0, .3 + R(), 0, .26, 1.3, c, .5, 1.5, 1); this.put(K.gota, x, .2, z, Math.cos(a) * 3, 3 + R() * 2, Math.sin(a) * 3, .07, .8, [1, .86, .4], 0, 11, 1); }
    else if (kind === 'onda') for (let i = 0; i < 4; i++) { this.put(K.anillo, x, .3 + i * .1, z, 0, 0, 0, .7, .6, i % 2 ? W : c, 4.2, 0, 1, 0, i * .09); if (i < 3) this.put(K.nota, x, .5, z, (R() - .5) * 4, 3, (R() - .5) * 4, .24, 1, c, 0, 2, 1, 0, i * .06); }
    else if (kind === 'patin') { this.each(16, (a, b, d, i) => this.put(i % 2 ? K.copo : K.astro, x, .1, z, a * 4, Math.abs(b) * 2, d * 4, .15, .7, i % 3 ? c : W, 0, 2, 2)); this.dust(x, z, 8, [.94, .98, 1], 1.4); }
    else if (kind === 'canguro' || kind === 'tornado') for (let i = 0; i < 20; i++) { const a = i * .8, h = i / 20; this.put(K.viento, x + Math.cos(a) * (.2 + h * .6), .1 + h * 2, z + Math.sin(a) * (.2 + h * .6), -Math.sin(a) * 6, 2, Math.cos(a) * 6, .26, .4, c, .3, 0, 1, .4, h * .15); }
    else if (kind === 'bumeran') for (let i = 0; i < 8; i++) { const a = i / 8 * TAU; this.put(K.corte, x + Math.cos(a) * .3, .3, z + Math.sin(a) * .3, Math.cos(a) * 3, .5, Math.sin(a) * 3, .42, .35, i % 2 ? c : W, .5, 0, 1.5); }
    else if (kind === 'sombra' || kind === 'clones') { this.each(12, (a, b, d) => this.put(K.humo, x, .2, z, a * 3, Math.abs(b) * 2, d * 3, .30, .7, kind === 'sombra' ? [.22, .16, .42] : c, 1.4, 0, 2.4)); this.put(K.estallido, x, .3, z, 0, 0, 0, .6, .16, c, .4, 0, 1); }
    else if (kind === 'zigzag' || kind === 'rayo' || kind === 'curva') { for (let i = 0; i < 6; i++) { const a = i / 6 * TAU; this.bolt(x, .15, z, x + Math.cos(a) * 1.3, .15 + R() * .4, z + Math.sin(a) * 1.3, c, .22, .22); } this.sparks(x, .2, z, 14, W, 6, 0, .6, 0, 9, .02, .5); }
    else this.each(12, (a, b, d) => this.put(K.hoja, x, .2, z, a * 2.6, 1 + Math.abs(b) * 2, d * 2.6, .14, 1.1, c, 0, 2, 1.4));
  }
  /** Firma: la figura que dibuja cada personaje al soltar su súper. n cambia puntas y vueltas, k es la partícula, C sus tres colores */
  firma(fig, n, k, x, y, z, s, C) {
    const P = (u, v, w, i, sz = .17) => this.put(k, x + u * .5, y + v * .5, z - w * s * .3, u * 2.6, v * 2.6, -w * s, sz, .75, C[i % C.length], .2, 0, 2.6, 0, w * .02); const N = 40;
    for (let i = 0; i < N; i++) {
      const t = i / N, a = t * TAU;
      if (fig === 'estrella') { const q = Math.abs(((t * n) % 1) - .5) * 2, r = .7 + q * 1.1; P(Math.sin(a) * r, Math.cos(a) * r, 1, i); }
      else if (fig === 'espiral') { const b = t * TAU * 2.4, r = .2 + t * 1.8; for (let j = 0; j < 2; j++) P(Math.sin(b + j * Math.PI) * r, Math.cos(b + j * Math.PI) * r, t * 5, i + j, .14); }
      else if (fig === 'corona') { const q = Math.abs(((t * n) % 1) - .5) * 2; P((t - .5) * 3, .3 + q * 1.1, 1, i); if (i % 2) P((t - .5) * 3, .1, 1, i); }
      else if (fig === 'alas') { const g = i % 2 ? 1 : -1, r = .4 + t * 1.9; P(g * r, .2 + Math.sin(t * 2.6) * 1.1 - (i % 3) * .28 * t, -1 - t * 2, i, .20); }
      else if (fig === 'cruz') { const g = (i % 4) / 4 * TAU + n * .2, r = .2 + t * 1.9; P(Math.sin(g) * r, Math.cos(g) * r, 2, i); }
      else if (fig === 'corazon') P(Math.sin(a) ** 3 * 1.5, (13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a)) / 11, 1, i);
      else if (fig === 'flor') { const r = .5 + Math.abs(Math.cos(a * n / 2)) * 1.3; P(Math.sin(a) * r, Math.cos(a) * r, 1, i); }
      else if (fig === 'garra') { const g = (i % 3 - 1) * .55, u = t * 2 - 1; P(u * 1.3 + g, u * 1.5 + (1 - u * u) * .3, 4, i, .15); }
      else if (fig === 'columna') { this.put(k, x + Math.sin(a * n) * .6, t * .4, z + Math.cos(a * n) * .6, -Math.sin(a * n) * .4, 3 + t * 5, -Math.cos(a * n) * .4, .2, .8, C[i % C.length], .2, 1, 1, 0, t * .2); }
      else P(Math.sin(a) * 1.8, Math.sin(a * 2) * .8, 2, i);
    }
  }
  /** Energía que se junta en la raqueta mientras cargas */
  carga(x, y, z, c, k) { const a = R() * TAU, u = R() * 2 - 1, r = .7 + R() * .5, s = Math.sqrt(1 - u * u), T = .24; this.put(K.chispa, x + Math.cos(a) * s * r, y + u * r, z + Math.sin(a) * s * r, -Math.cos(a) * s * r / T, -u * r / T, -Math.sin(a) * s * r / T, .028 + .02 * k, T, c, 0, 0, .1, .12); }
  aura(el, x, z, k = 1) {
    if (el === 'desierto') { const a = R() * TAU, r = .5 + R() * .2, v = 2.4; this.put(K.gota, x + Math.cos(a) * r, .05 + R() * .3, z + Math.sin(a) * r, -Math.sin(a) * v, 1.6, Math.cos(a) * v, .045 * k, .7, EL.desierto.c, 0, .4, 1); return; }
    const E = EL[el], a = R() * TAU, r = .42 + R() * .22, X = x + Math.cos(a) * r, Z = z + Math.sin(a) * r, tx = -Math.sin(a) * 1.7, tz = Math.cos(a) * 1.7;
    if (el === 'agua') this.put(K.agua, X, .1 + R() * .4, Z, tx, 1.5, tz, .13 * k, .55, E.c, .6, -.6, 1.4); else if (el === 'aire') this.put(K.viento, X, .1 + R() * .9, Z, tx * 1.8, .9, tz * 1.8, .22 * k, .5, E.c, .3, 0, 1, .45); else if (el === 'fuego') this.put(K.fuego, X, .06, Z, tx * .3, 1.1, tz * .3, .17 * k, .5, E.c, .5, -1.4, 1.4);
    else if (el === 'tierra') this.put(K.roca, X, .05, Z, tx * .3, 1.4, tz * .3, .028 + R() * .04, .75, E.r, 0, -.6, .8); else if (el === 'hielo') { this.put(K.astro, X, .1 + R() * .8, Z, tx, .9, tz, .10 * k, .7, E.f, 0, 0, 1); if (R() < .4) this.put(K.humo, X, .05, Z, tx * .6, .2, tz * .6, .10 * k, .5, E.d, 1.4, 0, 2); } else this.put(K.astro, X, .1 + R() * 1.4, Z, tx * .4, .5, tz * .4, .10 * k, .7, E.c, 0, 0, 1);
  }
}
/** Estela de la bola: cinta de luz que se deshace con la forma de su elemento */
export class Trail {
  constructor(scene, N = 32) {
    this.N = N; this.H = new Float32Array(N * 3); this.k = 0; const g = new THREE.BufferGeometry(), I = [], uv = []; for (let i = 0; i < N; i++) { uv.push(0, i / (N - 1), 1, i / (N - 1)); if (i < N - 1) { const a = i * 2; I.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); } } this.P = new Float32Array(N * 6); g.setAttribute('position', new THREE.BufferAttribute(this.P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(I);
    this.u = { c: { value: new THREE.Color() }, w: { value: new THREE.Color('#fff') }, k: { value: 0 }, t: { value: 0 }, e: { value: 0 }, m: { value: 0 } };
    this.o = new THREE.Mesh(g, new THREE.ShaderMaterial({ depthWrite: false, side: THREE.DoubleSide, uniforms: this.u, vertexShader: 'varying vec2 q;void main(){q=uv;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 q;uniform vec3 c,w;uniform float k,t,e,m;${BAY}${NOISE}void main(){float s=abs(q.x*2.-1.),f=1.-q.y,B=bay(gl_FragCoord.xy);if(m>.5){float n=vn(vec2(q.y*(m<1.5?9.:m<2.5?3.:14.)-t*(m<1.5?14.:22.),q.x*(m<2.5&&m>1.5?9.:4.)+3.)),ed=m<1.5?f*(.35+.95*n):m<2.5?f*(.25+n*n*1.5):f*.95*(.6+.4*n);if(m>2.5&&s<.42&&s>.16)discard;if(s>ed||f*k*1.9<B*.9)discard;gl_FragColor=vec4(s<ed*.34&&f>.18?w:s<ed*.7?mix(c,w,.3):c,4./255.);return;}float ed=f*(1.-e*.35*sin(q.y*30.-t*30.));if(s>ed+.12||f*k*1.6<B)discard;gl_FragColor=vec4(s<ed*.45&&f>.25?w:mix(c,c*.7,step(f,.35)),4./255.);}` })); this.o.frustumCulled = false; this.o.renderOrder = 7; this.o.visible = false; scene.add(this.o);
  }
  reset() { this.k = 0; this.o.visible = false; }
  push(x, y, z, k, width, cam, dt) {
    const H = this.H, N = this.N; H.copyWithin(3, 0, (N - 1) * 3); if (Math.hypot(H[3] - x, H[4] - y, H[5] - z) > 4) for (let i = 0; i < N; i++) H.set([x, y, z], i * 3); H[0] = x; H[1] = y; H[2] = z; this.k += (k - this.k) * (1 - Math.exp(-12 * dt)); this.u.k.value = Math.min(1.5, .25 + this.k * .55); this.u.t.value += dt; this.o.visible = this.k > .03; if (!this.o.visible) return;
    const P = this.P; for (let i = 0; i < N; i++) { const a = Math.max(0, i - 1) * 3, e = Math.min(N - 1, i + 1) * 3, j = i * 3, tx = H[a] - H[e], ty = H[a + 1] - H[e + 1], tz = H[a + 2] - H[e + 2], cx = cam.x - H[j], cy = cam.y - H[j + 1], cz = cam.z - H[j + 2]; let nx = ty * cz - tz * cy, ny = tz * cx - tx * cz, nz = tx * cy - ty * cx; const l = Math.hypot(nx, ny, nz) || 1, w = width * (.35 + .65 * (1 - i / (N - 1))) / l; nx *= w; ny *= w; nz *= w; P[i * 6] = H[j] + nx; P[i * 6 + 1] = H[j + 1] + ny; P[i * 6 + 2] = H[j + 2] + nz; P[i * 6 + 3] = H[j] - nx; P[i * 6 + 4] = H[j + 1] - ny; P[i * 6 + 5] = H[j + 2] - nz; } this.o.geometry.attributes.position.needsUpdate = true;
  }
}
/** Barrido de la raqueta: un abanico de luz que sigue la cabeza mientras pega */
export class Swoosh {
  constructor(scene, N = 12, D = 4) {
    this.N = N; this.D = D; const M = this.M = (N - 1) * D + 1, g = new THREE.BufferGeometry(), I = [], uv = []; for (let i = 0; i < M; i++) { uv.push(0, i / (M - 1), 1, i / (M - 1)); if (i < M - 1) { const a = i * 2; I.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); } } this.P = new Float32Array(M * 6); g.setAttribute('position', new THREE.BufferAttribute(this.P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(I); this.h = []; this.k = 0;
    this.u = { c: { value: new THREE.Color('#fff') }, w: { value: new THREE.Color('#fff') }, k: { value: 0 }, n: { value: 1 } };
    this.o = new THREE.Mesh(g, new THREE.ShaderMaterial({ depthWrite: false, side: THREE.DoubleSide, uniforms: this.u, vertexShader: 'varying vec2 q;void main(){q=uv;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 q;uniform vec3 c,w;uniform float k,n;${BAY}void main(){float a=1.-q.y/n;if(a<=0.)discard;float B=bay(gl_FragCoord.xy),r=q.x,e=a*k*(.20+.95*r*r)*(.62+.75*step(.42,fract(r*6.+.4*sin(q.y*9.))));float s=step(.84,r)*step(.18,a*k)+step(.62,r)*step(r,.68)*step(.55,a*k);if(s<.5&&e<B)discard;gl_FragColor=vec4(s>.5&&a>.35?w:mix(c,w,step(.93,e)),4./255.);}` })); this.o.frustumCulled = false; this.o.renderOrder = 6; this.o.visible = false; scene.add(this.o);
  }
  reset() { this.h.length = 0; this.k = 0; this.o.visible = false; }
  /** a: cuello, b: punta (posiciones mundiales); on: si está barriendo */
  push(a, b, on, k, dt) {
    if (on) { if (!this.on) this.h.length = 0; this.h.unshift([a.x, a.y, a.z, b.x, b.y, b.z]); if (this.h.length > this.N) this.h.pop(); this.k = k; } else { this.k *= Math.exp(-dt * 15); if (this.k < .06) { this.h.length = 0; this.o.visible = false; } } this.on = on; const h = this.h, n = h.length; if (n < 2) { this.o.visible = false; return; } this.o.visible = true; this.u.k.value = this.k; this.u.n.value = (n - 1) / (this.N - 1);
    const P = this.P, D = this.D; for (let i = 0; i < this.M; i++) { const s = Math.min(n - 1, Math.floor(i / D)), f = s >= n - 1 ? 0 : (i % D) / D, p0 = h[Math.max(0, s - 1)], p1 = h[s], p2 = h[Math.min(n - 1, s + 1)], p3 = h[Math.min(n - 1, s + 2)], f2 = f * f, f3 = f2 * f; for (let j = 0; j < 6; j++) P[i * 6 + j] = .5 * (2 * p1[j] + (p2[j] - p0[j]) * f + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * f2 + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * f3); } this.o.geometry.attributes.position.needsUpdate = true;
  }
  dispose() { this.o.geometry.dispose(); this.o.material.dispose(); this.o.removeFromParent(); }
}
const PG = new THREE.PlaneGeometry(2, 2);
/** Marca sobre la pista. kind: 0 aro fino, 1 onda que se abre, 2 círculo de poder, 3 punto */
export function decal(kind, col, k = 1) {
  const u = { c: { value: new THREE.Color(col) }, k: { value: k }, t: { value: 0 } }, body = [
    'on=abs(r-.80)<max(.07,w)||(r<.80&&B<.16);',
    'float n=vn(vec2(atan(q.y,q.x)*3.,t*3.));on=abs(r-.86+.10*n*t)<max(.16*(1.-t),w)&&B<1.15-t;',
    'float g=atan(q.y,q.x);on=abs(r-.92)<max(.03,w)||abs(r-.62)<max(.022,w)||(r>.70&&r<.86&&cos((g+t*.7)*12.)>.55)||(r<.6&&abs(abs(sin((g-t)*2.))*.32+.26-r)<max(.035,w))||(r<.9&&B<.20);',
    'on=true;'][kind];
  const m = new THREE.Mesh(PG, new THREE.ShaderMaterial({ depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -6, uniforms: u, vertexShader: 'varying vec2 q;void main(){q=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 q;uniform vec3 c;uniform float k,t;${BAY}${NOISE}void main(){float r=length(q),w=fwidth(r)*.75,B=bay(gl_FragCoord.xy);if(r>1.)discard;bool on=false;${body}if(!on)discard;gl_FragColor=vec4(c,4./255.);}` })); m.rotation.x = -Math.PI / 2; m.position.y = .012; m.visible = false; m.renderOrder = 5; m.u = u; return m;
}
