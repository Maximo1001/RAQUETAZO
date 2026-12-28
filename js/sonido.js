// Fábrica de sonidos: cada muestra se calcula una vez, sumando los modos propios del material (cuerda, metal, madera, piedra, cristal...) y ruido con forma.
const TAU = Math.PI * 2, R = Math.random;
/** Resonancias de cada material: [proporción, fuerza, caída en segundos] */
const MODO = {
  cuerda: [[1, 1, .055], [1.62, .55, .035], [2.41, .42, .028], [3.7, .22, .018], [5.2, .14, .012]],
  metal: [[1, 1, .9], [2.0, .6, .7], [2.76, .5, .55], [3.76, .35, .4], [5.40, .3, .3], [8.93, .18, .16]],
  yunque: [[1, .8, .5], [2.32, 1, .45], [3.18, .7, .35], [4.25, .6, .3], [6.63, .45, .2], [9.4, .3, .12]],
  madera: [[1, 1, .09], [2.57, .6, .06], [4.95, .3, .035], [7.3, .15, .02]],
  piedra: [[1, 1, .14], [1.47, .8, .11], [2.09, .7, .09], [2.95, .45, .06], [4.4, .25, .04]],
  hielo: [[1, .7, .35], [2.71, .8, .3], [4.17, .7, .22], [6.02, .55, .16], [8.21, .4, .11], [11.6, .25, .07]],
  piel: [[1, 1, .28], [1.59, .55, .2], [2.14, .45, .15], [2.65, .3, .11], [3.5, .18, .07]],
};
export class Sonido {
  constructor(ctx) { this.c = ctx; this.m = new Map(); this.sr = ctx.sampleRate; }
  /** Buffer de s segundos relleno por f(datos, sr) y normalizado a pico p */
  hace(k, s, f, p = .9) { let b = this.m.get(k); if (b) return b; b = this.c.createBuffer(1, Math.ceil(s * this.sr), this.sr); const d = b.getChannelData(0); f(d, this.sr); let mx = 0; for (let i = 0; i < d.length; i++) mx = Math.max(mx, Math.abs(d[i])); if (mx) for (let i = 0; i < d.length; i++) d[i] *= p / mx * Math.min(1, (d.length - i) / 400); this.m.set(k, b); return b; }
  /** Golpear un material: f0 grave, duro = cuánto clic, n = ruido del impacto */
  modal(d, sr, mat, f0, { g = 1, at = 0, cae = 1, clic = .5, baja = 0 } = {}) { const i0 = at * sr | 0; for (const [q, a, t] of MODO[mat]) { const w = TAU * f0 * q * (1 + (R() - .5) * .012) / sr, dk = Math.exp(-1 / (t * cae * sr)); let e = a * g, ph = 0; for (let i = i0; i < d.length && e > .0004; i++) { ph += w * (1 - baja * Math.min(1, (i - i0) / sr * 6)); d[i] += Math.sin(ph) * e; e *= dk; } } const n = sr * .006 | 0; for (let i = 0; i < n && i0 + i < d.length; i++) d[i0 + i] += (R() * 2 - 1) * clic * g * (1 - i / n) ** 2; }
  /** Ruido que pasa por un filtro que se mueve: f(t) frecuencia, e(t) volumen, 0..1 */
  soplo(d, sr, f, e, q = 1.2, at = 0, dur = 0) { let lo = 0, ba = 0; const i0 = at * sr | 0, n = Math.min(d.length - i0, (dur || d.length / sr) * sr | 0); for (let i = 0; i < n; i++) { const t = i / n, w = Math.min(.9, 2 * Math.sin(Math.PI * Math.min(.24, f(t) / sr))), x = R() * 2 - 1, hi = x - lo - ba / q; ba += w * hi; lo += w * ba; d[i0 + i] += ba * e(t); } }
  grave(d, sr, f0, f1, t, g, at = 0) { let ph = 0; const i0 = at * sr | 0, n = Math.min(d.length - i0, t * sr | 0); for (let i = 0; i < n; i++) { const k = i / n; ph += TAU * (f0 * (f1 / f0) ** Math.min(1, k * 1.6)) / sr; d[i0 + i] += Math.sin(ph) * g * (1 - k) ** 1.8 * Math.min(1, i / 60); } }
  golpe(tipo) {
    const S = { top: [330, .7, 1], flat: [400, 1, 1.15], slice: [290, .35, .8], drop: [360, .15, .6], volley: [470, .6, .6], lob: [260, .4, 1.1], def: [250, .5, 1], serve: [380, 1.2, 1.2], smash: [340, 1.5, 1.3] }[tipo] || [330, .7, 1], v = Math.floor(R() * 3);
    return this.hace('g_' + tipo + v, .42, (d, sr) => { const f = S[0] * (1 + (v - 1) * .035); this.modal(d, sr, 'cuerda', f, { cae: S[2], clic: .55 * S[1] + .15, baja: .04 }); this.grave(d, sr, 190, 70, .10, .55 * S[1] + .12); this.soplo(d, sr, (t) => (tipo === 'slice' ? 3800 - 1800 * t : 2100 - 1300 * t), (t) => (tipo === 'slice' ? .34 : .26 * S[1]) * (1 - t) ** (tipo === 'slice' ? 1.6 : 5), 1.4); this.modal(d, sr, 'madera', 760, { g: .16 + .10 * S[1], clic: 0 }); });
  }
  /** Lo que suena cuando la figura de un súper toca la pista */
  materia(k) {
    return this.hace('m_' + k, 1.5, (d, sr) => {
      const P = {
        metal: () => { this.modal(d, sr, 'yunque', 330, { clic: .8 }); this.grave(d, sr, 120, 38, .5, .9); },
        campana: () => { this.modal(d, sr, 'metal', 196, { cae: 1.5, clic: .4 }); this.modal(d, sr, 'metal', 197.6, { cae: 1.5, g: .6, clic: 0 }); this.grave(d, sr, 90, 40, .4, .6); },
        piedra: () => { this.modal(d, sr, 'piedra', 105, { clic: 1 }); this.grave(d, sr, 95, 28, .8, 1.1); for (let i = 0; i < 16; i++) this.modal(d, sr, 'piedra', 220 + R() * 500, { g: .16 * R(), at: .06 + R() * .6, clic: .5 }); this.soplo(d, sr, (t) => 420 - 260 * t, (t) => .5 * (1 - t) ** 2); },
        madera: () => { this.modal(d, sr, 'madera', 170, { clic: .7, cae: 1.6 }); this.grave(d, sr, 110, 45, .35, .7); for (let i = 0; i < 9; i++) this.modal(d, sr, 'madera', 380 + R() * 500, { g: .2 * R(), at: .05 + R() * .35 }); },
        agua: () => { this.soplo(d, sr, (t) => 500 + 1500 * Math.sin(t * 3.1), (t) => Math.sin(Math.min(1, t * 5) * 1.57) * (1 - t) ** 1.4, .9); for (let i = 0; i < 26; i++) { const f = 380 + R() * 900, at = .05 + R() * .9; this.grave(d, sr, f, f * 2.1, .05 + R() * .05, .20 * R(), at); } this.grave(d, sr, 90, 42, .5, .6); },
        fuego: () => { this.soplo(d, sr, (t) => 300 + 900 * (1 - t), (t) => Math.min(1, t * 14) * (1 - t) ** 1.5 * 1.1, .7); for (let i = 0; i < 60; i++) { const a = (R() ** 1.5 * 1.3) * sr | 0, n = 20 + R() * 90 | 0, g = R() * .5; for (let j = 0; j < n && a + j < d.length; j++) d[a + j] += (R() * 2 - 1) * g * (1 - j / n); } this.grave(d, sr, 110, 34, .6, .9); },
        hielo: () => { this.modal(d, sr, 'hielo', 620, { clic: .7 }); for (let i = 0; i < 14; i++) this.modal(d, sr, 'hielo', 900 + R() * 1800, { g: .22 * R(), at: .03 + R() * .55, cae: .6, clic: .2 }); this.grave(d, sr, 130, 50, .3, .5); },
        viento: () => { this.soplo(d, sr, (t) => 380 + 1500 * Math.sin(Math.min(1, t * 1.3) * 3.1), (t) => Math.sin(t * 3.14) ** .8 * (1 - t * .4), 2.6); this.soplo(d, sr, (t) => 900 + 2200 * t * (1 - t) * 4, (t) => .5 * Math.sin(t * 3.14), 4); },
        magia: () => { for (let i = 0; i < 9; i++) { const f = 440 * 2 ** ([0, 7, 12, 16, 19, 24, 28, 31, 36][i] / 12); this.modal(d, sr, 'metal', f, { g: .26, at: i * .05, cae: .45, clic: 0 }); } this.soplo(d, sr, (t) => 2500 + 4000 * t, (t) => .18 * (1 - t) ** 2, 3); this.grave(d, sr, 160, 55, .5, .5); },
        tambor: () => { for (const [t, f, g] of [[0, 82, 1], [.13, 98, .6], [.26, 74, 1.1]]) { this.modal(d, sr, 'piel', f, { at: t, g, clic: .5, baja: .10 }); } },
        blando: () => { this.grave(d, sr, 150, 60, .22, 1); this.soplo(d, sr, (t) => 700 - 400 * t, (t) => .55 * (1 - t) ** 4, .8); },
        bicho: () => { let ph = 0; for (let i = 0; i < sr * .7; i++) { const t = i / sr, f = 150 + 90 * Math.sin(t * 9) - 60 * t; ph += TAU * f / sr; const s = Math.sin(ph + 2.4 * Math.sin(ph * .5) + Math.sin(ph * 3) * .8); d[i] += s * Math.min(1, t * 20) * (1 - t / .7) ** 1.3 * .7; } this.soplo(d, sr, (t) => 900 - 500 * t, (t) => .4 * (1 - t) ** 2, 1.6, 0, .7); this.grave(d, sr, 95, 40, .5, .8, .05); },
        cristal: () => { for (let i = 0; i < 34; i++) this.modal(d, sr, 'hielo', 1200 + R() * 3200, { g: .3 * R() * (1 - i / 40), at: R() ** 2 * .7, cae: .4, clic: .3 }); this.soplo(d, sr, () => 5200, (t) => .4 * (1 - t) ** 5, 1); },
        musica: () => { [0, 4, 7, 12].forEach((n, i) => { const f = 131 * 2 ** (n / 12); let ph = 0, p2 = 0; for (let j = 0; j < sr * 1.2; j++) { const t = j / sr, e = Math.min(1, t * 60) * (1 - t / 1.2) ** 1.6 * .3; ph += f / sr; p2 += f * 1.006 / sr; d[j + (i * .012 * sr | 0)] += ((ph % 1) * 2 - 1 + ((p2 % 1) * 2 - 1)) * e * .6; } }); let y = 0; for (let i = 0; i < d.length; i++) { y += (d[i] - y) * (.35 - .28 * i / d.length); d[i] = y; } this.grave(d, sr, 120, 40, .5, .9); },
      }[k]; (P || (() => this.grave(d, sr, 120, 40, .5, 1)))();
    }, .85);
  }
  /** Zumbido que acompaña a la bola de un súper hasta que bota */
  vuelo(k) {
    return this.hace('v_' + k, 1.1, (d, sr) => {
      if (k === 'silbido') { let ph = 0; for (let i = 0; i < d.length; i++) { const t = i / sr; ph += TAU * (1900 - 1250 * t) / sr; d[i] += Math.sin(ph + .3 * Math.sin(t * 60)) * .28 * Math.min(1, t * 8) * (1 - t / 1.1); } this.soplo(d, sr, (t) => 2600 - 1700 * t, (t) => .5 * Math.sin(t * 3.14), 3); }
      else if (k === 'giro') this.soplo(d, sr, (t) => 700 + 500 * Math.sin(t * 88), (t) => (.55 + .45 * Math.sin(t * 88)) * Math.sin(t * 3.14), 2.4);
      else if (k === 'vacio') { let ph = 0; for (let i = 0; i < d.length; i++) { const t = i / sr / 1.1, f = 90 + 420 * t * t; ph += TAU * f / sr; d[i] += Math.sin(ph + 3 * (1 - t) * Math.sin(ph * 1.51)) * t ** 1.4 * Math.min(1, (1 - t) * 14) * .7; } }
      else this.soplo(d, sr, (t) => 500 + 1900 * Math.sin(t * 3.14), (t) => Math.sin(t * 3.14) ** 1.3, 2);
    }, .7);
  }
  /** Bote de la pelota: goma, y encima la superficie */
  bote(sup) { const v = Math.floor(R() * 3); return this.hace('b_' + sup + v, .22, (d, sr) => { this.grave(d, sr, 260 + v * 14, 95, .07, 1); this.modal(d, sr, 'piel', 210 + v * 10, { g: .4, cae: .22, clic: .25 }); if (sup === 'clay') this.soplo(d, sr, (t) => 1500 - 900 * t, (t) => .55 * (1 - t) ** 3, .8); else if (sup === 'grass') this.soplo(d, sr, (t) => 700 - 400 * t, (t) => .4 * (1 - t) ** 4, .8); else this.modal(d, sr, 'madera', 900 + v * 40, { g: .28, clic: .3 }); }); }
}
/** De qué está hecha la figura de cada súper */
export const MATERIA = { ancla: 'metal', concha: 'agua', faro: 'agua', rana: 'bicho', aleta: 'agua', pluma: 'viento', libro: 'blando', helice: 'viento', abanico: 'viento', oveja: 'bicho', aro: 'magia', campana: 'campana', yunque: 'metal', cohete: 'fuego', craneo: 'fuego', rosa: 'magia', tambor: 'tambor', cañon: 'fuego', roca: 'piedra', arbol: 'madera', toro: 'bicho', sol: 'fuego', taladro: 'piedra', estrella: 'metal', satelite: 'metal', luna: 'magia', gato: 'bicho', engranaje: 'metal', cuervo: 'viento', guitarra: 'musica', proa: 'hielo', trineo: 'hielo', farol: 'magia', nieve: 'hielo', aguijon: 'bicho', halcon: 'viento', balanza: 'campana', ola: 'agua', moai: 'piedra', tentaculo: 'agua', reloj: 'campana', calabaza: 'madera', aguja: 'metal', tetera: 'metal', sillon: 'blando', shuriken: 'metal', loto: 'campana', lapida: 'piedra', pinza: 'agua', cactus: 'madera', olla: 'metal', casco: 'metal', abeja: 'bicho', leon: 'tambor', helado: 'blando', foto: 'cristal', capote: 'viento', candado: 'metal', nota: 'musica', disco: 'musica', vidrio: 'cristal', dunas: 'viento', pesa: 'metal', pan: 'blando', lanza: 'madera', hojas: 'viento', arana: 'magia', cofre: 'madera', matraz: 'cristal', escudo: 'campana', puente: 'madera', muro: 'piedra', corona: 'campana', esfera: 'cristal', lupa: 'cristal', puno: 'metal', grulla: 'viento', zarpa: 'piedra', escoba: 'viento', serpiente: 'bicho', meteoro: 'fuego', ojo: 'magia', colmillo: 'hielo', mano: 'piedra' };
export const VUELO = { meteoro: 'silbido', guillotina: 'silbido', dosmil: 'silbido', espiral: 'giro', bumeran: 'giro', tornado: 'giro', zigzag: 'giro', columpio: 'giro', anillo: 'vacio', portal: 'vacio', reloj: 'vacio', sombra: 'vacio', doble: 'vacio' };
