// Los 73 personajes, todos inventados para este juego. Para añadir uno: entrada aquí y su aspecto en data/cast.js.
import { FICHAS } from './fichas.js';
import { FICHAS_H, GENTE_H } from '../hist/fichas.js';
export const STATS = [['fhP', 'Potencia de derecha'], ['fhA', 'Precisión de derecha'], ['bhP', 'Potencia de revés'], ['bhA', 'Precisión de revés'], ['srv', 'Saque'], ['spd', 'Velocidad'], ['acc', 'Aceleración'], ['sta', 'Resistencia'], ['vol', 'Volea'], ['ctl', 'Control'], ['spin', 'Efecto'], ['slc', 'Cortado'], ['def', 'Defensa'], ['net', 'Red']];
/** Resumen para las fichas */
export const BARS = [['Fuerza', (s) => (s.fhP + s.bhP) / 2], ['Velocidad', (s) => (s.spd + s.acc) / 2], ['Control', (s) => (s.ctl + s.fhA + s.bhA) / 3], ['Saque', (s) => s.srv], ['Red', (s) => (s.vol + s.net) / 2], ['Defensa', (s) => (s.def + s.sta) / 2]];
import { SUPERS } from './supers.js';
import { ULTI } from './ultis.js';
import { FICHAS_S } from './secretos.js';
export { SUPERS };
export const ELEMENTS = {
  agua: { name: 'Agua', nation: 'Tribus de la Marea', col: '#3d7f9b', col2: '#1c2b57', lite: '#9ad6c4' }, aire: { name: 'Aire', nation: 'Monasterios del Viento', col: '#dc9334', col2: '#5e3024', lite: '#ffe6ba' }, fuego: { name: 'Fuego', nation: 'Imperio de la Brasa', col: '#c0283a', col2: '#43264f', lite: '#ffa132' },
  tierra: { name: 'Tierra', nation: 'Reino de la Cantera', col: '#4f9448', col2: '#1f4a44', lite: '#d0dc72' }, cosmos: { name: 'Eclipse', nation: 'Orden del Eclipse', col: '#5c44a0', col2: '#1c1a48', lite: '#c4b8ff' }, hielo: { name: 'Escarcha', nation: 'Pueblo de la Escarcha', col: '#5a9cc4', col2: '#1c2a48', lite: '#d8f0f8' }, desierto: { name: 'Arena', nation: 'Caravanas del Sol', col: '#d08038', col2: '#462440', lite: '#ffe49c' },
  glam: { name: 'Farándula', nation: 'La Farándula', col: '#d8408c', col2: '#3a1450', lite: '#ffd0e8' },
  loto: { name: 'Loto', nation: 'La Escuela del Loto', col: '#c8283c', col2: '#2a1a28', lite: '#ffe0b0' },
  runa: { name: 'Umbría', nation: 'Clanes de la Umbría', col: '#7a9a24', col2: '#2c2048', lite: '#dcff7a' },
};
// Arquetipos: [estadísticas] y [agresividad, red, saque-volea, dejada, globo, cortado, plano, profundidad, resto, anticipación, temple]
const T = {
  fuerza: [[96, 82, 90, 80, 94, 77, 77, 84, 78, 79, 82, 70, 78, 76], [.82, .24, .08, .15, .12, .15, .6, 13, 80, 80, 86]],
  veloz: [[84, 86, 84, 86, 82, 99, 99, 93, 85, 89, 85, 80, 94, 84], [.6, .4, .08, .5, .35, .25, .4, 12.8, 90, 90, 84]],
  tecnico: [[86, 95, 87, 95, 85, 87, 87, 88, 91, 98, 84, 95, 88, 90], [.62, .5, .2, .75, .45, .55, .4, 12.3, 90, 95, 91]],
  muro: [[84, 89, 86, 93, 80, 89, 87, 99, 80, 94, 88, 84, 99, 78], [.42, .16, .04, .35, .6, .3, .3, 13.6, 95, 93, 94]],
  red: [[90, 84, 81, 83, 95, 87, 89, 82, 98, 91, 76, 88, 78, 99], [.86, .92, .85, .5, .25, .4, .55, 12.1, 80, 88, 88]],
  efecto: [[93, 88, 89, 88, 85, 90, 90, 93, 83, 90, 100, 84, 91, 80], [.66, .28, .06, .4, .35, .25, .1, 13.3, 88, 90, 90]],
};
const BEATS = { agua: 'fuego', fuego: 'aire', aire: 'tierra', tierra: 'agua', cosmos: 'cosmos', hielo: 'hielo', desierto: 'desierto', glam: 'glam', runa: 'runa', loto: 'loto' };
function P(el, id, name, type, hand, bh, height, tag, desc, sup, pose, racket, rst = 0, mod = {}) {
  const [st, sy] = T[type], stats = {}; STATS.forEach(([k], i) => { stats[k] = Math.min(100, st[i] + ((id.charCodeAt(i % id.length) * (i + 3)) % 5) - 2 + (mod[k] || 0)); }); const v = Object.values(stats), b = [...v].sort((x, y) => y - x), ovr = Math.round(v.reduce((x, y) => x + y, 0) / 14 * .55 + b.slice(0, 7).reduce((x, y) => x + y, 0) / 7 * .45);
  const [agg, net, sv, drop, lob, slice, flat, deep, ret, ant, clutch] = sy, aff = {}; for (const e in ELEMENTS) aff[e] = e === el ? 99 : e === BEATS[el] ? 92 : BEATS[e] === el ? 80 : 86; aff.neon = el === 'glam' ? 97 : type === 'veloz' || type === 'red' ? 92 : 86; for (const k of ['piramides', 'coloso']) aff[k] = el === 'desierto' ? 97 : type === 'tecnico' || type === 'muro' ? 90 : 86; aff.setas = el === 'runa' ? 97 : type === 'fuerza' || el === 'tierra' ? 92 : 86; aff.templo = el === 'loto' ? 97 : type === 'tecnico' || type === 'veloz' ? 92 : 86; aff.arrecife = el === 'agua' ? 96 : type === 'efecto' ? 91 : 86;
  return { id, name, short: name.toUpperCase(), el, nat: el, group: el, type, hand, bh, height, tag, desc, stats, ovr, style: { agg, net, sv, drop, lob, slice, flat, deep, ret, ant, clutch }, aff, sup: { kind: ULTI[id] ? ULTI[id].v : sup[0], name: sup[1] }, pose, racket, rst };
}
export const TYPES = { fuerza: 'Pegador', veloz: 'Velocista', tecnico: 'Técnico', muro: 'Muro', red: 'Rey de la red', efecto: 'Mago del efecto' };
export const PLAYERS = [
  P('agua', 'marlo', 'Marlo', 'fuerza', 'R', 1, 198, 'El Buzo', 'Bajó a por un tesoro y volvió con una red de tenis. Dice que ha salido ganando.', ['rayo', 'Presión Total'], 'musculo', ['#c9743a', '#f0b060', '#3b3f5c'], 3),
  P('agua', 'coral', 'Coral', 'efecto', 'R', 1, 186, 'La Dama del Arrecife', 'Las corrientes le cuentan dónde vas a sacar. Tú todavía no lo sabes.', ['curva', 'Resaca'], 'arco', ['#f07a94', '#8fe6d6', '#2ba7a6'], 5),
  P('agua', 'bram', 'Capitán Bram', 'muro', 'R', 1, 184, 'El Último Farero', 'Cuarenta años contra el temporal. Tu derecha no le va a mover del sitio.', ['onda', 'Galerna'], 'cara', ['#f2b92e', '#d8483a', '#2b4570'], 0),
  P('agua', 'nilo', 'Nilo', 'veloz', 'R', 2, 172, 'Salto de Charca', 'Ha probado a perder. No le gustó. Tampoco le gustan las moscas de aquí.', ['canguro', 'Lengüetazo'], 'bajo', ['#6fae4a', '#e6c16a', '#b5442f'], 4),
  P('agua', 'sira', 'Sira', 'red', 'R', 2, 182, 'Dentellada', 'Surfea tormentas y muerde en la red. Avisa siempre: sonríe.', ['zigzag', 'Aleta'], 'apunta', ['#5d7391', '#ff7a3a', '#1d2f4c'], 1),
  P('agua', 'garza', 'Garza', 'tecnico', 'R', 1, 202, 'El Duelista del Juncal', 'Puede pasar una hora quieto. Luego tardas en entender por dónde ha pasado la bola.', ['seda', 'Una Sola Pata'], 'arco', ['#c9d6e2', '#f0a83a', '#28304e'], 7),
  P('aire', 'tao', 'Maestro Tao', 'tecnico', 'R', 1, 180, 'Biblioteca de Noche', 'Ha leído todos los libros de tenis. Los malos los ha corregido a pluma.', ['zigzag', 'Nota al Pie'], 'cara', ['#a8713e', '#e8b040', '#3d3a78'], 2),
  P('aire', 'pluma', 'Pluma', 'veloz', 'R', 2, 176, 'Sin Paracaídas', 'Estrelló tres avionetas y una de papel. De la de papel no quiere hablar.', ['meteoro', 'Picado'], 'apunta', ['#e2503a', '#f3e6cc', '#5e3024'], 7),
  P('aire', 'cefiro', 'Céfiro', 'efecto', 'R', 1, 192, 'Príncipe del Monzón', 'Se cambia de mangas según el viento. Se cambia de rival según lo que tarda en vencerlo.', ['tornado', 'Abanico'], 'cara', ['#f4f1fb', '#6fb0d8', '#8a6ad0'], 2),
  P('aire', 'borrego', 'Borrego', 'fuerza', 'R', 1, 204, 'Pastor de Nubes', 'Esquila cumulonimbos. La lana le sale húmeda, pero no se queja nadie.', ['canguro', 'Estampida'], 'musculo', ['#f6f0e4', '#c25a3a', '#3a7f8a'], 3),
  P('aire', 'lia', 'Lía', 'red', 'R', 2, 166, 'Trapecio Mayor', 'Caminó de cumbre a cumbre por una cinta. La red le parece ancha.', ['seda', 'Triple Mortal'], 'baile', ['#ffcf3f', '#e0406a', '#28b8b0'], 6),
  P('aire', 'sopo', 'Sopo', 'muro', 'R', 1, 194, 'La Campana', 'Medita durante el peloteo. A veces se le olvida que hay partido y aun así gana.', ['onda', 'Badajo'], 'musculo', ['#ee8a28', '#f0c048', '#8a2a3a'], 0),
  P('fuego', 'brasa', 'Brasa', 'fuerza', 'R', 2, 184, 'La Herrera', 'Se forja sus propias raquetas. Las tuyas las usa de leña.', ['meteoro', 'Yunque'], 'musculo', ['#9a9cb0', '#e03828', '#7a4430'], 1),
  P('fuego', 'fosforo', 'Fósforo', 'veloz', 'R', 2, 190, 'Mecha Corta', 'Se enciende rápido. El truco es que no se apaga.', ['petardo', 'Chispazo'], 'apunta', ['#e23a2a', '#ffc830', '#231c30'], 1),
  P('fuego', 'drako', 'Drako', 'muro', 'R', 1, 196, 'Sangre Caliente', 'Duerme la siesta en un cráter. Despertarlo cuenta como saque.', ['gigante', 'Colada'], 'bajo', ['#c0482e', '#e8a030', '#2a2236'], 3),
  P('fuego', 'ceniza', 'Madame Ceniza', 'tecnico', 'R', 1, 190, 'La Viuda del Volcán', 'El volcán se apagó el día que ella dejó de hablarle.', ['seda', 'Último Vals'], 'arco', ['#221b2e', '#ff8a30', '#c0283a'], 2),
  P('fuego', 'kagura', 'Kagura', 'red', 'R', 2, 186, 'Tambor de Guerra', 'Marca el ritmo del partido golpeando el suelo. Si pierdes el compás, pierdes el punto.', ['onda', 'Redoble'], 'bajo', ['#f8f0e0', '#d2503e', '#25304f'], 6),
  P('fuego', 'hollin', 'Mariscal Hollín', 'efecto', 'R', 1, 192, 'Bigote de Pólvora', 'Planea cada saque sobre un mapa. En el mapa siempre gana él.', ['petardo', 'Maniobra'], 'apunta', ['#b02434', '#f2be48', '#231e34'], 0),
  P('tierra', 'gravo', 'Gravo', 'muro', 'R', 1, 206, 'Piedra Antes que Nada', 'Estaba aquí antes que la pista. La pista se hizo a su alrededor.', ['gigante', 'Alud'], 'musculo', ['#8c8296', '#6fa045', '#ffd45a'], 3),
  P('tierra', 'sauce', 'Sauce', 'efecto', 'R', 1, 192, 'Raíz y Rama', 'Crece un centímetro por torneo ganado. Va por los dos metros con astas.', ['miel', 'Otoño'], 'arco', ['#a8784c', '#a4cc4c', '#6a4428'], 4),
  P('tierra', 'astado', 'Astado', 'fuerza', 'R', 1, 208, 'El Laberinto', 'Salió del laberinto por la pared. No vio la puerta ni le interesó.', ['gigante', 'Embestida'], 'musculo', ['#7a4630', '#f0b840', '#c2442e'], 3),
  P('tierra', 'itzel', 'Itzel', 'veloz', 'R', 2, 178, 'Garra del Sol', 'El jaguar de la capucha se la regaló. Siguen siendo amigos.', ['rayo', 'Mediodía'], 'bajo', ['#f2b83a', '#2fb0a4', '#d8412e'], 6),
  P('tierra', 'nono', 'Nono', 'red', 'R', 2, 158, 'Galería Tres', 'No ve la bola. La oye. Tú haces muchísimo ruido.', ['patin', 'Túnel'], 'apunta', ['#f6c23a', '#8c8ea0', '#35589a'], 0),
  P('tierra', 'rita', 'Rita Polvo', 'tecnico', 'R', 1, 184, 'La Más Rápida del Cañón', 'Nunca ha empezado un duelo. Terminarlos, los termina todos.', ['bumeran', 'Desenfunde'], 'cara', ['#b07a44', '#e8c060', '#c83a34'], 0),
  P('cosmos', 'cometa', 'Cometa', 'red', 'R', 2, 190, 'Piloto Sin Rostro', 'Aterrizó en mitad de una final. Pidió raqueta por señas.', ['meteoro', 'Reentrada'], 'musculo', ['#f4f0ec', '#ff7a34', '#2c2a58'], 6),
  P('cosmos', 'mirela', 'Mirela', 'muro', 'R', 1, 188, 'La Suma Luna', 'Predijo este partido hace un siglo. Juega por educación.', ['curva', 'Plenilunio'], 'arco', ['#f6f2fc', '#f2d27a', '#4a3a90'], 2),
  P('cosmos', 'umbra', 'Umbra', 'veloz', 'R', 2, 176, 'Siete Vidas Menos Una', 'Cuando la ves, ya se ha ido. Cuando no la ves, está sacando.', ['sombra', 'A Oscuras'], 'bajo', ['#8a5ae0', '#3ae0c8', '#1c1830'], 2),
  P('cosmos', 'quark', 'Quark', 'tecnico', 'R', 1, 188, 'Unidad de Precisión', 'Calcula doscientas jugadas por segundo. Elige siempre la más elegante.', ['zigzag', 'Cálculo Exacto'], 'cara', ['#c8ccdc', '#ff9a3a', '#34345a'], 3),
  P('cosmos', 'cuervo', 'Barón Cuervo', 'efecto', 'R', 1, 200, 'El Que Cierra la Función', 'Se quita la chistera antes de cada punto de partido. Contra ti, ya se la ha quitado.', ['clones', 'Bandada'], 'arco', ['#443a66', '#f0c050', '#7a3ab0'], 7),
  P('cosmos', 'nova', 'Nova', 'fuerza', 'R', 2, 174, 'Ruido de Fondo', 'Su banda se separó porque golpeaba la batería demasiado fuerte.', ['rayo', 'Bis'], 'apunta', ['#ff5aa8', '#3ad8f0', '#241e3a'], 6),
  P('hielo', 'boreas', 'Bóreas', 'muro', 'R', 1, 192, 'Contramaestre de la Banquisa', 'Lleva cien años al mando de un barco que no se mueve. Tú tampoco lo vas a mover a él.', ['tornado', 'Rompehielos'], 'musculo', ['#24365c', '#f0c050', '#cc4450'], 0),
  P('hielo', 'pipa', 'Pipa', 'veloz', 'R', 2, 150, 'Barriga Primero', 'Baja glaciares de barriga y llega a todas. Frenar todavía no se lo ha enseñado nadie.', ['rayo', 'Tobogán'], 'bajo', ['#ff8a2a', '#e0406a', '#1ea4a4'], 4),
  P('hielo', 'nix', 'Nix', 'efecto', 'R', 1, 184, 'El Farolero de las Tres Colas', 'Enciende las auroras a mano. Si parpadean durante tu saque, no ha sido el viento.', ['curva', 'Fuego Fatuo'], 'arco', ['#24507a', '#8ae8f8', '#cc4450'], 2),
  P('hielo', 'tundra', 'Tundra', 'fuerza', 'R', 1, 214, 'Primera de Cordada', 'Ha subido todas las cumbres del norte. En la última dejó una red puesta, por si acaso.', ['rayo', 'Avalancha'], 'musculo', ['#7aa8d4', '#e8604a', '#fbf8f2'], 3),
  P('desierto', 'zahra', 'Zahra', 'efecto', 'R', 1, 182, 'Aguijón de Medianoche', 'Medio mujer, medio escorpión, entera paciencia. El golpe malo siempre viene por arriba.', ['miel', 'Aguijonazo'], 'arco', ['#7a2440', '#f2bc48', '#e8705c'], 2),
  P('desierto', 'rahim', 'Rahim', 'red', 'R', 1, 192, 'Correo del Faraón', 'Medio hombre, medio halcón. Nunca ha perdido una carta ni ha llegado tarde a una volea.', ['rayo', 'Picado Real'], 'apunta', ['#7a4a34', '#2c4ca0', '#f2bc48'], 7),
  P('desierto', 'anku', 'Anku', 'tecnico', 'R', 1, 210, 'Guardián de la Balanza', 'Pesa cada bola contra una pluma. La tuya siempre sale más pesada.', ['reloj', 'Juicio Final'], 'musculo', ['#2c2438', '#f2bc48', '#2c4ca0'], 3),
  P('desierto', 'kefer', 'Kefer', 'muro', 'R', 1, 174, 'Empuja y Calla', 'Lleva toda la vida empujando una bola cuesta arriba. Devolverla por encima de una red le parece un descanso.', ['gigante', 'Bola de Sol'], 'bajo', ['#1f6a78', '#7ae8c8', '#f2bc48'], 0),
  // La isla
  P('agua', 'nalani', 'Nalani', 'red', 'R', 1, 184, 'Reina de las Olas', 'Coge la ola antes de que exista. A la red llega bailando y se va con el punto.', ['curva', 'Ola Larga'], 'baile', ['#e0344c', '#8cc85a', '#ffd23a'], 5, { spd: 3, acc: 3 }),
  P('tierra', 'moku', 'Moku', 'fuerza', 'R', 1, 214, 'Guardián de Piedra', 'Miró al mar ochocientos años. Un día le cayó una pelota en la nariz y se levantó.', ['tornado', 'Mirada al Mar'], 'musculo', ['#8f8a94', '#d8283a', '#ffc62e'], 3, { srv: 3, spd: -4, acc: -4 }),
  // La cuadrilla
  ...FICHAS.map((f) => P(...f)),
];
/** Quién juega con la izquierda: la mitad de la plantilla, repartida por grupos */
const ZURDOS = new Set('yoru tintero tenaza garza sira naftalina melisa baobab lia pluma kagura gemelos brasa drako trufo bigotes butacon nono moku nova mirela umbra finada pipa boreas nix anku zahra candado rumi vinilo menguante gasha syrra chinche peaje'.split(' ')); for (const p of PLAYERS) p.hand = ZURDOS.has(p.id) ? 'L' : 'R';
export const GROUPS = Object.fromEntries(Object.entries(ELEMENTS).map(([k, v]) => [k, v.name]));
/** Jefes gigantes: no se pueden elegir. Asoman por el fondo de la pista y golpean con zarpas, alas o puños */
const J = (...a) => Object.assign(P(...a), { gig: 1 });
export const GIGANTES = [
  J('agua', 'leviatan', 'Leviatán', 'efecto', 'R', 2, 215, 'La Marea que Muerde', 'Duerme en el fondo del lago. Alguien le ha botado una bola encima.', ['curva', 'Maremoto'], 'cara', ['#2a8a9a', '#9ff0e0', '#123a5a'], 0),
  J('aire', 'vendaval', 'Vendaval', 'veloz', 'R', 2, 215, 'El Pájaro del Trueno', 'Cuando estira las alas, cambia el tiempo. Cuando las cierra, también.', ['tornado', 'Ojo de la Tormenta'], 'cara', ['#e8a83a', '#fff0cf', '#4a3a8a'], 0),
  J('tierra', 'penon', 'Peñón', 'muro', 'R', 2, 215, 'El Gigante de la Cantera', 'Lo tomaron por una montaña durante mil años. No le corregía a nadie.', ['rayo', 'Desprendimiento'], 'cara', ['#8a8478', '#7ab04a', '#ffd45a'], 0),
  J('fuego', 'dragon', 'Ignívoro', 'fuerza', 'R', 2, 215, 'El Dragón de la Caldera', 'Desayuna lava y cena raquetas. Has llegado a la hora de cenar.', ['rayo', 'Fogonazo'], 'cara', ['#c0283a', '#ffb03a', '#3a1428'], 0),
  J('cosmos', 'ojo', 'Penumbra', 'tecnico', 'R', 2, 215, 'El Ojo del Eclipse', 'Lo ha visto todo, menos una dejada bien tirada.', ['curva', 'Parpadeo'], 'cara', ['#6a4ad0', '#ffe08a', '#141030'], 0),
  J('hielo', 'mamut', 'Glaciar', 'fuerza', 'R', 2, 215, 'El Mamut de la Cumbre', 'La última glaciación terminó. A él nadie le ha avisado.', ['rayo', 'Pisotón'], 'cara', ['#8ac0e0', '#fff6e4', '#2a4a78'], 0),
  J('desierto', 'duna', 'Duna', 'fuerza', 'R', 2, 215, 'El Titán de Arena', 'Se deshace cada noche y se levanta de peor humor cada mañana.', ['tornado', 'Tormenta Seca'], 'cara', ['#d8a058', '#ffe49c', '#7a3a3a'], 0),
];
export const isGiant = (id) => GIGANTES.some((g) => g.id === id);
/** Los de la historia: Maximo y Véspero juegan, el resto habla. No salen en listas ni en sorteos */
export const REPARTO = [...FICHAS_H.map((f) => P(...f)), ...GENTE_H];
/** Secretos: se ganan. Salen en su propia pestaña y no entran en sorteos ni torneos */
export const SECRETOS = [...FICHAS_S.map((f) => P(...f)), ...REPARTO.filter((p) => p.id === 'maximo' || p.id === 'vespero')];
const BY_ID = Object.fromEntries([...PLAYERS, ...SECRETOS, ...GIGANTES, ...REPARTO].map((p) => [p.id, p]));
/** Personajes de versiones anteriores que aún salgan en el historial */
const OLD = { ...PLAYERS[0], name: 'Leyenda retirada', short: 'RETIRADO' };
export const isPlayer = (id) => PLAYERS.some((p) => p.id === id) || SECRETOS.some((p) => p.id === id);
export const playerById = (id) => BY_ID[id] || OLD;
