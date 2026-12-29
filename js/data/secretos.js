// Personajes secretos: no salen en la lista hasta que se ganan. Tres originales y dos de la historia.
import { PI } from '../sculpt.js';
import { both, star } from './moda.js';
const W = '#fff6e4', G = '#f2bc48', P = 'pelvis', T2 = PI * 2, S = Math.sin, C = Math.cos, fl = Math.floor, oval = (a, b) => (t, k = 1) => [S(t) * a * k, C(t) * b * k];
export const FICHAS_S = [
  ['glam', 'purpurina', 'Johnny Purpurina', 'efecto', 'R', 1, 192, 'La Última Noche', 'Cerraron la discoteca con él dentro. Cuando la abrieron, treinta años después, seguía en la misma canción.', ['eco', 'Fiebre del Jueves'], 'baile', ['#f8f4ff', '#ffd24a', '#ff4a94'], 6, { spd: 2 }],
  ['aire', 'niebla', 'Inspectora Niebla', 'tecnico', 'R', 1, 186, 'Caso Abierto', 'Ha resuelto todos sus casos menos uno: quién le cambia la raqueta de sitio por las noches.', ['sombra', 'El Culpable Eres Tú'], 'cara', ['#c8a474', '#4a7a94', '#8a2c44'], 5, { ant: 0 }],
  ['fuego', 'capitan', 'Capitán Volea', 'red', 'R', 1, 206, 'Héroe a Media Jornada', 'Salva el mundo de nueve a dos. Por las tardes da clases de volea a jubilados, y dice que es más difícil.', ['rayo', '¡Volea de Justicia!'], 'musculo', ['#2450b8', '#ff8a2a', '#e6f23c'], 1, {}],
];
export const RASGO_S = { purpurina: ['Que no pare la música', 'Cuanto más largo es el peloteo, antes se le llena el súper.', { hervor: 1 }], niebla: ['Lo vio venir', 'Llega a bolas que a los demás se les escapan.', { alc: .30 }], capitan: ['Aterrizaje heroico', 'Se levanta del suelo enseguida.', { alza: .5 }] };
export const CARAC_S = {
  purpurina: ['Al ritmo', 'Repite el paso: derecha, derecha, revés, giro. Y otra vez.', 'cambio', 'Cámbiale el ritmo y pisa a su pareja, que es él.', { aim: 'lado', ty: { top: .8 } }],
  niebla: ['Sigue la pista', 'Toma nota de lo que haces y te espera allí.', 'repetir', 'Piensa que hay un truco. Repite la misma bola y se volverá loca.', { calma: .9, deep: .5 }],
  capitan: ['¡Al rescate!', 'Sube a la red gritando su propio nombre.', 'globo', 'Vuela muy mal hacia atrás. La capa se le mete en los ojos.', { net: .9, hurry: .3 }],
};
export const FRASES_S = { purpurina: 'Uno, dos… no cuentes, nene. Siente.', niebla: 'Zapatillas gastadas por la izquierda. Has dormido mal. Vas a sacar abierto.', capitan: '¡Ciudadano, aparta! …Ah, que eres el rival. ¡Pues no te apartes!' };
export const LINEAS_S = {
  purpurina: [['La bola de espejos no gira, nene. Gira el mundo y ella se deja.', '¿El pelo? Dos horas. ¿El bigote? Nació conmigo.', 'La música se acabó en el ochenta. Yo no me he dado por enterado.'], ['Vinilo pincha mis canciones más deprisa. Le perdono porque es joven y porque no me ha pedido permiso.', 'Rumi me enseñó a hacerme una foto. Sale siempre el pelo.'], 'Tú y yo, última canción. No hace falta que sepas bailar. Hace falta que te quedes.'],
  niebla: [['Nadie es inocente hasta que bota dentro.', 'La niebla no me sigue. Llega antes y me guarda sitio.', 'Tengo tres sospechosos y dos bocadillos. Empecemos por los bocadillos.'], ['El Barón Cuervo tiene coartada para todas las noches. Eso es lo sospechoso.', 'Umbra me ayuda con los casos. Cobra en sardinas y no firma nada.'], 'He cerrado tu expediente. No ponía nada malo. He tenido que mirar tres veces.'],
  capitan: [['¡Los calzoncillos van por fuera porque la justicia no tiene nada que esconder!', 'Una vez paré un tren. Era de juguete, pero iba lanzado.', 'La capa no es para volar. Es para que se vea que he llegado.'], ['Candado y yo formamos equipo un verano. Ganamos todos los combates y perdimos todas las llaves.', 'El Mariscal Hollín me pasa mapas del mal. Siempre sale mi casa.'], 'Si algún día no puedes más, mira al cielo y grita. Tardaré, porque voy andando. Pero voy.'],
};
export const DUOS_S = [['purpurina', 'vinilo', ['Eso va muy rápido, nene.', 'Eso va a tiempo.', 'El tiempo es una sugerencia.']], ['niebla', 'umbra', ['¿Dónde estabas anoche?', 'Miau.', 'Lo que me temía.']], ['capitan', 'candado', ['¡Compañero!', '¿Has traído tú las llaves?', '…', '…']]];
export const SUELTAS_S = { purpurina: ['¡Au!', '(…chasquea los dedos…)'], niebla: ['Interesante.', '(…huele una farola…)'], capitan: ['¡No temáis!', '¿Alguien ha pedido ayuda? ¿No? ¿Seguro?'] };
export const MOCAP_S = { purpurina: ['run-anime', 'idle-shakeoff', 'dab', 'dance-body-roll', 'reject'], niebla: ['run-female', 'idle-subtle', 'head-nod', 'dance-simple', 'confused'], capitan: ['jog', 'idle-foldarms', 'cheer-one-arms', 'dance-arm-pump', 'angry'] };
export const DASH_S = { purpurina: ['nada', '', '#ffd24a', '#ff4a94', 'estrella', { r: .28, n: 70, g: .4 }], niebla: ['sombra', '', '#c8e0ec', '#5c6a94', 'humo', { r: .34, n: 80, g: -.1 }], capitan: ['nada', 'embiste', '#ff8a2a', '#2450b8', 'chispa', { r: .28, n: 70, g: 1 }] };
export const RAQ_S = {
  purpurina: ['Bola de Espejos', oval(.158, .158), (f) => { const O = '#ffd24a', R = '#ff4a94'; f.rim(.022, (a, t) => ((fl(t * 44) + (S(a * 3) > 0 ? 1 : 0)) % 2 ? '#ffffff' : '#a8c8f0'), { k: 2 }); f.rim(.007, O, { k: 1.10, m: 2 }); for (let i = 0; i < 8; i++) f.gem(i / 8 * T2, .012, ['#8af0ff', R, O][i % 3], { at: 1.16, k: 4 }); f.legs(.013, O, { k: 2 }); f.b.ell(P, [0, .212, 0], [.042, .042, .042], (a, t) => ((fl(a * 3 + 30) + fl(t * 9)) % 2 ? '#ffffff' : '#8ab0e0'), { sides: 18, n: 10, k: 2 }); f.grip('#f8f4ff', R, { n: 9, cap: O }); }, { c: '#fff4ff', p: 1 }, { k: 'gema', c: '#8af0ff', c2: '#ffd24a' }],
  niebla: ['Lupa del Nueve', oval(.150, .150), (f) => { const M = '#5a3a34'; f.rim(.018, G, { k: 2 }); f.rim(.009, '#a87a2c', { k: .90, z: .010, m: 2 }); f.gem(0, .018, '#c8f0ff', { at: 1.10, k: 4 }); f.legs(.013, G, { k: 2 }); f.b.lathe(P, [0, .205, 0], [[-.026, .022], [-.010, .034], [.010, .034], [.026, .022]], G, { sides: 12, k: 2 }); f.b.tube(P, [[.05, .262, .01], [.09, .20, .02], [.06, .12, .02]], [.012, .018, .008], '#4a7a94', { sides: 6, n: 8, flat: .4 }); f.grip(M, '#3a2428', { n: 4, cap: G }); }, { c: '#e0f4ff', p: 0 }, { k: 'reloj', c: '#f2bc48', c2: '#5a3a34' }],
  capitan: ['Escudo de Justicia', (t, k = 1) => { const c = C(t); return [S(t) * .162 * k * (c < 0 ? 1 + c * .22 : 1), c * .172 * k]; }, (f) => { const A = '#2450b8', N = '#ff8a2a', Y = '#e6f23c'; f.rim(.022, A); f.rim(.009, N, { k: 1.11 }); f.b.plate(P, star(.050, .45), .020, Y, { at: [0, f.pt(0, 1.18)[1], 0] }); both((s) => { const [x, y] = f.pt(s * 1.1, 1.06); f.leaf(x, y, .13, .032, -s * .8, N); f.leaf(x, y - .03, .10, .026, -s * 1.05, W, { z: .008 }); }); f.legs(.016, A); f.bar(N); f.b.lathe(P, [0, .205, 0], [[-.012, .040], [.012, .040]], Y, { r: [PI / 2, 0, 0], sides: 18 }); f.grip(N, '#d85a18', { n: 7, cap: A }); }, { c: '#fff8d8', p: 4 }, { k: 'ancla', c: '#2450b8', c2: '#ff8a2a' }],
};
const Sk = (n, d, r, x = '') => ({ n, d, r: r.split(' '), x: x ? x.split(' ') : [] });
export const SKINS_S = {
  purpurina: [Sk('Bañera de Champán', 'El albornoz también lleva lentejuelas', 'rosa perla oro', 'gafas'), Sk('Eclipse Disco', 'De negro, por respeto a las canciones lentas', 'tinta oro neon', 'aureola'), 'gana'],
  niebla: [Sk('Infiltrada en la Playa', 'Nadie sospecha de la señora del flotador', 'melon cian perla', 'gafas'), Sk('Caso de Medianoche', 'La gabardina de los casos que no salen en el periódico', 'tinta plata sangre', 'murcielago'), 'maestria'],
  capitan: [Sk('Ropa de Calle', 'La gente lo reconoce igual. Es la barbilla', 'bosque arena perla', 'gafas'), Sk('Capitán Dorado', 'La versión de la figura de coleccionista', 'oro lava perla', 'hombreras'), 'copa'],
};
export const EMB_S = {
  purpurina: (q) => { q.e([0, -.04, 0], [.27, .27, .24], '#c8d8f4'); for (let i = 0; i < 12; i++) q.e([S(i * 2.4) * .2 * (i % 3 ? 1 : .4), -.04 + C(i * 2.4) * .2 * (i % 3 ? 1 : .4), -.20], [.04, .04, .02], i % 2 ? '#ffffff' : '#8af0ff', { k: 4 }); q.t([[0, .22, 0], [0, .42, 0]], .02, '#ffd24a', { n: 2 }); },
  niebla: (q) => { q.t(Array.from({ length: 17 }, (_, i) => [S(i / 16 * T2) * .20, .10 + C(i / 16 * T2) * .20, 0]), .045, '#f2bc48', { n: 26 }); q.e([0, .10, 0], [.17, .17, .03], '#c8f0ff', { k: 4 }); q.t([[.14, -.06, 0], [.34, -.34, 0]], .055, '#5a3a34', { n: 3 }); },
  capitan: (q) => { q.e([0, 0, 0], [.24, .24, .16], '#e6f23c'); for (const s of [1, -1]) q.p([[0, .06], [s * .34, .22], [s * .42, .06], [s * .30, .08], [s * .34, -.06], [s * .16, -.04]], .06, '#ff8a2a', {}); },
};
/** Cómo se gana cada uno: f devuelve [llevas, hacen falta] */
export const SECRETO = {
  maximo: { t: 'Juega la historia y termina el primer capítulo.', f: (d, H) => [H('inter1') ? 1 : 0, 1] },
  purpurina: { t: 'Lanza 30 súper golpes. La música lo atrae.', f: (d) => [Math.min(30, (d.career && d.career.supers) || 0), 30] },
  niebla: { t: 'Gana con 8 personajes distintos. Está tomando nota de todos.', f: (d) => [Math.min(8, Object.keys((d.tot && d.tot.by) || {}).length), 8] },
  capitan: { t: 'Derrota a tres jefes gigantes. Llegará tarde, pero llegará.', f: (d) => [Math.min(3, Object.keys(d.jefes || {}).length), 3] },
  vespero: { t: 'Vence al rey de Altacorona en el capítulo cuatro de la historia.', f: (d, H) => [H('fin4') ? 1 : 0, 1] },
};
