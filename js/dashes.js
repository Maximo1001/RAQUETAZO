// Acelerón propio de cada personaje: en qué se convierte el cuerpo, cómo se mueve y qué va soltando.
// t: tono del cuerpo (GLSL), m: movimiento, c: color principal, c2: segundo color, p: partícula, n: cuántas, g: gravedad, r: tamaño
import { K } from './fx.js';
import { DASH_C } from './data/fichas.js';
const D = (t, m, c, c2, p, o = {}) => ({ t, m, c, c2, p, n: 70, g: 2, r: .09, ...o });
export const TONO = { nada: 0, polvo: 1, sombra: 2, rayo: 3, agua: 4, hielo: 5, fuego: 6, glitch: 7, metal: 8 };
export const DASH = {
  marlo: D('agua', '', '#bff4ff', '#4ac0e0', 'burbuja', { n: 60, g: -3, r: .10 }), coral: D('agua', '', '#8fe6d6', '#ff9ab8', 'agua', { r: .16, n: 46 }), bram: D('polvo', '', '#eef4f8', '#b8c8dc', 'humo', { r: .20, n: 40, g: -.4 }),
  nilo: D('nada', 'salto', '#9adf6a', '#d8fff0', 'gota', { g: 9, r: .06 }), sira: D('nada', 'hunde', '#c8f4ff', '#4a9ac8', 'agua', { r: .20, n: 60, g: 7, suelo: 1 }), garza: D('polvo', '', '#ffffff', '#28304e', 'hoja', { r: .12, g: .8 }),
  tao: D('polvo', 'giro', '#fff6e0', '#e8b040', 'hoja', { r: .13, g: .6 }), pluma: D('nada', 'giro', '#ffffff', '#e2503a', 'humo', { r: .15, n: 60, g: 0 }), cefiro: D('polvo', '', '#eaf6ff', '#8a6ad0', 'viento', { r: .30, n: 50, g: 0 }),
  borrego: D('polvo', '', '#ffffff', '#cfe0f4', 'humo', { r: .24, n: 46, g: -.3 }), lia: D('nada', 'giro', '#ffcf3f', '#e0406a', 'hoja', { r: .11, n: 90, g: 1.4, arco: ['#ffcf3f', '#e0406a', '#28b8b0', '#ffffff'] }), sopo: D('nada', 'rueda', '#ffd98a', '#ee8a28', 'humo', { r: .16, n: 40 }),
  brasa: D('metal', '', '#ffb040', '#ff5a1e', 'chispa', { r: .035, n: 110, g: 9 }), fosforo: D('fuego', '', '#ffb030', '#ff4a1e', 'fuego', { r: .15, n: 60, g: -4 }), drako: D('fuego', '', '#ff8a2a', '#c8281e', 'fuego', { r: .17, n: 50, g: -2 }),
  ceniza: D('polvo', '', '#7a6a78', '#ff8a30', 'humo', { r: .13, n: 70, g: -.8, bras: 1 }), kagura: D('rayo', '', '#fff4b0', '#ffd23a', 'rayo', { r: .42, n: 9, g: 0 }), hollin: D('polvo', '', '#4a4258', '#ffb040', 'humo', { r: .24, n: 50, g: -.5, bras: 1 }),
  gravo: D('nada', 'hunde', '#a89ab0', '#6fa045', 'roca', { r: .11, n: 60, g: 13, suelo: 1 }), sauce: D('polvo', '', '#a4cc4c', '#f0a03a', 'hoja', { r: .13, n: 80, g: .9 }), astado: D('nada', 'embiste', '#e8c89a', '#c2442e', 'humo', { r: .26, n: 60, g: 0, suelo: 1 }),
  itzel: D('rayo', '', '#ffe06a', '#ff9a2a', 'astro', { r: .16, n: 50, g: 0, corte: 1 }), nono: D('nada', 'hunde', '#a87a4a', '#6a4a30', 'roca', { r: .09, n: 80, g: 12, suelo: 1 }), rita: D('polvo', '', '#e8c48a', '#c08a54', 'humo', { r: .22, n: 60, g: -.2 }),
  cometa: D('nada', 'embiste', '#8ae4ff', '#ff9a4a', 'fuego', { r: .14, n: 60, g: 1, pies: 1 }), mirela: D('sombra', '', '#c8b0ff', '#5a3ac0', 'astro', { r: .15, n: 60, g: -.6 }), umbra: D('sombra', 'charco', '#3ae0c8', '#1a1430', 'humo', { r: .16, n: 50, g: 0, suelo: 1 }),
  quark: D('glitch', '', '#5af0ff', '#ff4a9a', 'chispa', { r: .03, n: 90, g: 0 }), cuervo: D('polvo', '', '#2a2240', '#a86ae0', 'hoja', { r: .15, n: 90, g: .5 }), nova: D('rayo', 'giro', '#ff8ae0', '#5af0ff', 'astro', { r: .18, n: 60, g: 0 }),
  boreas: D('nada', 'panza', '#ffffff', '#a8dcff', 'gota', { r: .05, n: 90, g: 8, suelo: 1 }), pipa: D('nada', 'panza', '#e8faff', '#8ad8f4', 'gota', { r: .05, n: 90, g: 8, suelo: 1 }), nix: D('polvo', '', '#ffffff', '#8ad8f4', 'astro', { r: .11, n: 80, g: 1 }), tundra: D('hielo', 'rueda', '#ffffff', '#a8dcff', 'humo', { r: .20, n: 50, g: 1 }),
  nalani: D('agua', '', '#8ff0f0', '#ffffff', 'agua', { r: .19, n: 60, g: 5 }), moku: D('nada', 'embiste', '#c8c0c8', '#8f8a94', 'roca', { r: .10, n: 70, g: 12, suelo: 1 }),
  zahra: D('polvo', 'giro', '#ffb06a', '#c8303a', 'chispa', { r: .024, n: 170, g: 3 }), rahim: D('polvo', '', '#ffe49a', '#f0a03a', 'hoja', { r: .14, n: 70, g: .5 }), anku: D('sombra', '', '#ffd23a', '#14102c', 'chispa', { r: .035, n: 90, g: 1 }), kefer: D('polvo', '', '#ffdf98', '#d89a4a', 'chispa', { r: .021, n: 260, g: 5 }),
};
for (const k in DASH_C) DASH[k] = D(...DASH_C[k]);
const BASE = D('polvo', '', '#ffffff', '#c8c0e0', 'viento', { r: .3 });
export const dashDe = (id) => DASH[id] || BASE;
/** Cuánto baja, gira o rueda el cuerpo. u: avance de 0 a 1 */
export const MOV = { hunde: 1, charco: 2, rueda: 3, panza: 4, giro: 5, salto: 6, embiste: 7 };
/** Tonos del cuerpo durante el acelerón. uDi: cantidad, tono, tiempo; uDc y uDd: los dos colores */
export const TONOS = `uniform vec3 uDi,uDc,uDd;
bool tono(inout vec3 o,vec3 p,vec3 w,vec2 fc,float id){float k=uDi.x;if(k<=.01)return false;float T=uDi.y,t=uDi.z,B=bay(fc);
if(T<.5)return false;
if(T<1.5){float n=wv(p*17.+vec3(0.,-t*5.,0.))*.62+wv(p*43.)*.38,h=n*.86+.10;if(h<k*.60)discard;if(h<k*.60+.30)o=B>.5?uDc:uDd;else o=mix(o,mix(uDd,uDc,step(.55,n)),step(B,k*.95));return false;}
if(T<2.5){float e=wv(p*9.+vec3(0.,t*4.,0.));if(e*.8+B*.2<k*.34)discard;o=mix(o,mix(uDd,uDc,step(.80,e)),step(B,k*1.1));return false;}
if(T<3.5){o=mix(o,mix(uDc,vec3(1.),step(.5,fract(w.y*7.+t*20.+wv(p*12.)*2.))),step(B,k*1.2));if(wv(p*26.+t*30.)<k*.42)discard;return false;}
if(T<4.5){float s=sin(w.y*26.-t*22.+wv(p*8.)*5.);o=mix(o,s>.72?vec3(1.):s>-.1?uDc:uDd,step(B,k*1.1));if(B>1.12-k*.38)discard;return false;}
if(T<5.5){float f=wv(floor(p*15.)/15.*9.);o=mix(o,f>.62?vec3(1.):f>.38?uDc:uDd,step(B,k*1.2));return false;}
if(T<6.5){float f=wv(p*9.+vec3(0.,-t*9.,0.));if(f<k*.36)discard;o=mix(o,f<k*.50?uDd:f<.60?uDc:vec3(1.,.95,.62),step(B,k*1.2));return false;}
if(T<7.5){float r=floor(w.y*22.)+floor(t*24.);float h=fract(sin(r*91.7)*4375.5);if(h<k*.42)discard;o=mix(o,h>.72?uDc:h>.52?uDd:o,step(B,k));return false;}
o=mix(o,mix(uDd,mix(uDc,vec3(1.),.5),wv(p*11.+t*6.)),step(B,k*1.15));return false;}`;
/** Partículas del acelerón: k 1 al salir, 0 en carrera, 2 al volver a formarse */
export function suelta(F, d, x, z, vx, vz, S, dt, k, hdr) {
  const R = Math.random, C = [hdr(d.c), hdr(d.c2)], q = K[d.p], A = d.arco && d.arco.map(hdr), v = Math.hypot(vx, vz) || 1, n = k === 1 ? d.n * .30 : k === 2 ? d.n * .26 : d.n * dt * 9;
  for (let i = Math.floor(n) + (R() < n % 1 ? 1 : 0); i--;) {
    const a = R() * 6.283, r = Math.sqrt(R()) * .30 * S, h = d.suelo ? R() * .25 : d.pies ? .15 + R() * .2 : .1 + R() * 1.65 * S, px = x + Math.cos(a) * r, pz = z + Math.sin(a) * r, c = A ? A[Math.floor(R() * A.length)] : C[R() < .66 ? 0 : 1], s = d.r * (.7 + R() * .7) * (q === K.humo ? .74 : 1), hu = q === K.humo ? .62 : 1; if (q === K.humo && R() < .3) continue;
    if (k === 2) { const L = .5 + R() * .5, T = .16; F.put(q, px + Math.cos(a) * L, h, pz + Math.sin(a) * L, -Math.cos(a) * L / T, 0, -Math.sin(a) * L / T, s, T, c, 0, 0, .1, q === K.chispa ? .1 : 0); continue; }
    const back = k === 1 ? .06 : .16, sp = k === 1 ? 2.4 : 1.1; F.put(q, px, h, pz, -vx * back + Math.cos(a) * sp, (d.suelo ? 2.4 : .6) + R() * (d.suelo ? 2.6 : 1.4), -vz * back + Math.sin(a) * sp, s, (.35 + R() * .45) * hu, c, q === K.humo || q === K.fuego ? 1 : 0, d.g, 1.8, q === K.chispa ? .16 : q === K.viento ? .4 : 0);
    if (d.bras && R() < .4) F.put(K.chispa, px, h, pz, Math.cos(a) * 2, 1 + R() * 2, Math.sin(a) * 2, .03, .5, C[1], 0, -1, 1.5, .12);
  }
  if (d.p === 'rayo' && k === 0 && R() < dt * 40) F.bolt(x - vx * .05, .2 + R() * 1.4, z - vz * .05, x - vx * .13 + (R() - .5), .1 + R() * 1.6, z - vz * .13 + (R() - .5), C[0], .2, .14);
  if (d.corte && k === 1) for (let i = -1; i <= 1; i++) F.put(K.corte, x, 1.0 + i * .24, z, vx * .3, 0, vz * .3, .5, .24, C[0], .6, 0, 1);
  void v;
}
