// Reglas especiales, retos y torneo de la Corona.
import { PLAYERS } from './players.js';
export const MODS = {
  normal: { name: 'Clásicas', desc: 'Tenis sin trucos.' },
  turbo: { name: 'Bola ardiente', desc: 'Cada golpe acelera la bola desde el primero. Los puntos acaban en incendio.' },
  luna: { name: 'Media gravedad', desc: 'La bola flota, bota por las nubes y los globos no bajan nunca.' },
  super: { name: 'Chi desatado', desc: 'La barra se llena tres veces más rápido. Súper golpes sin parar.' },
  roto: { name: 'Sin defensa', desc: 'El dominio sube el doble: romper y rematar es cuestión de segundos.' },
  bomba: { name: 'Bola bomba', desc: 'La bola lleva mecha. Cuando estalla, pierde el punto quien la tenga en su campo.' },
  ruleta: { name: 'Ruleta', desc: 'Cada tres puntos la ruleta gira y sale otra regla.' },
};
/** g: resumen {won, tally, stats, longest, score}. need: progreso mostrado al fallar */
const S = (g) => g.stats[0], T = (g) => g.tally, only = (g, ...k) => Object.keys(T(g).kinds).filter((x) => !['serve', 'def', 'volley', 'smash'].includes(x)).every((x) => k.includes(x));
export const RETOS = [
  { n: 'Primera sangre', v: 'agua', r: 'nilo', lv: 'easy', f: 'king', goal: 'Gana el duelo', ok: (g) => g.won },
  { n: 'Contra y contra', v: 'tierra', r: 'gravo', lv: 'easy', f: 'duel', goal: 'Gana y haz 4 contras', ok: (g) => g.won && T(g).counters >= 4, p: (g) => `${T(g).counters} de 4 contras` },
  { n: 'Demolición', v: 'fuego', r: 'drako', lv: 'easy', f: 'duel', mod: 'roto', goal: 'Gana con 2 remates a bola entregada', ok: (g) => g.won && T(g).fins >= 2, p: (g) => `${T(g).fins} de 2 remates` },
  { n: 'A cuchillo', v: 'agua', r: 'bram', lv: 'normal', f: 'king', goal: 'Gana usando solo el cortado', ok: (g) => g.won && only(g, 'slice'), p: (g) => (only(g, 'slice') ? 'Solo cortados: bien' : 'Se te escapó otro tiro') },
  { n: 'Efecto rosca', v: 'aire', r: 'lia', lv: 'normal', f: 'duel', goal: 'Gana con 3 tiros con rosca', ok: (g) => g.won && T(g).rosca >= 3, p: (g) => `${T(g).rosca} de 3 roscas` },
  { n: 'Peloteo eterno', v: 'tierra', r: 'sauce', lv: 'normal', f: 'duel', goal: 'Gana y juega un peloteo de 14 golpes', ok: (g) => g.won && g.longest >= 14, p: (g) => `El más largo: ${g.longest} de 14` },
  { n: 'Tormenta de chi', v: 'aire', r: 'sopo', lv: 'normal', f: 'duel', mod: 'super', goal: 'Gana con 3 súper golpes', ok: (g) => g.won && T(g).supers >= 3, p: (g) => `${T(g).supers} de 3 súper` },
  { n: 'Intocable', v: 'fuego', r: 'brasa', lv: 'normal', f: 'king', goal: 'Gana sin ceder ni un punto', ok: (g) => g.won && g.score[1] === 0, p: (g) => `Has cedido ${g.score[1]}` },
  { n: 'Elementalista', v: 'cosmos', r: 'quark', lv: 'normal', f: 'duel', goal: 'Gana con 3 técnicas elementales', ok: (g) => g.won && T(g).techs >= 3, p: (g) => `${T(g).techs} de 3 técnicas` },
  { n: 'Dueño de la red', v: 'agua', r: 'sira', lv: 'normal', f: 'duel', goal: 'Gana 3 puntos subiendo a la red', ok: (g) => g.won && S(g).netw >= 3, p: (g) => `${S(g).netw} de 3 en la red` },
  { n: 'Pies de fuego', v: 'fuego', r: 'fosforo', lv: 'hard', f: 'duel', mod: 'turbo', goal: 'Gana con la bola ardiente', ok: (g) => g.won },
  { n: 'No pasarás', v: 'tierra', r: 'rita', lv: 'hard', f: 'duel', goal: 'Gana salvando un remate', ok: (g) => g.won && T(g).saves >= 1, p: (g) => `${T(g).saves} de 1 salvada` },
  { n: 'Fuego contra fuego', v: 'cosmos', r: 'cuervo', lv: 'hard', f: 'duel', mod: 'super', goal: 'Gana y haz un contra-súper', ok: (g) => g.won && T(g).clash >= 1, p: (g) => `${T(g).clash} de 1: devuelve su súper con el tiro cargado` },
  { n: 'Media luna', v: 'cosmos', r: 'mirela', lv: 'hard', f: 'duel', mod: 'luna', goal: 'Gana sin usar la dejada ni el globo', ok: (g) => g.won && only(g, 'top', 'flat', 'slice'), p: (g) => (only(g, 'top', 'flat', 'slice') ? 'Sin dejadas ni globos: bien' : 'Se te escapó una dejada o un globo') },
  { n: 'El último examen', v: 'fuego', r: 'ceniza', lv: 'expert', f: 'duel', goal: 'Gana en experto', ok: (g) => g.won },
];
/** La Corona: cinco guardianes, cinco arenas, cinco reglas y tres vidas */
export const CORONA = [
  { v: 'agua', mod: 'normal', lv: ['easy', 'normal', 'hard'] }, { v: 'aire', mod: 'luna', lv: ['easy', 'normal', 'hard'] }, { v: 'tierra', mod: 'roto', lv: ['normal', 'normal', 'hard'] }, { v: 'fuego', mod: 'turbo', lv: ['normal', 'hard', 'expert'] }, { v: 'cosmos', mod: 'super', lv: ['normal', 'hard', 'expert'] }];
export const CORONA_LV = ['Aspirante', 'Campeón', 'Leyenda'];
/** Guardián de cada nación: el más fuerte que no seas tú */
export const guardians = (me) => CORONA.map((c) => PLAYERS.filter((p) => p.el === c.v && p.id !== me).sort((a, b) => b.ovr - a.ovr)[0].id);

/** Objetivos de las estrellas del Viaje: [texto, condición, progreso] */
const O = {
  aros2: ['Atraviesa 2 aros', (g) => T(g).aros >= 2], aros4: ['Atraviesa 4 aros', (g) => T(g).aros >= 4], aros6: ['Atraviesa 6 aros', (g) => T(g).aros >= 6], zona1: ['Bota una bola en la zona viva', (g) => T(g).zonas >= 1], zona2: ['Bota 2 bolas en la zona viva', (g) => T(g).zonas >= 2], zona3: ['Bota 3 bolas en la zona viva', (g) => T(g).zonas >= 3],
  largo8: ['Juega un peloteo de 8 golpes', (g) => g.longest >= 8], largo12: ['Juega un peloteo de 12 golpes', (g) => g.longest >= 12], contra2: ['Haz 2 contras', (g) => T(g).counters >= 2], contra4: ['Haz 4 contras', (g) => T(g).counters >= 4], cede3: ['Cede 3 puntos como mucho', (g) => g.score[1] <= 3], cede1: ['Cede un punto como mucho', (g) => g.score[1] <= 1], cero: ['No cedas ni un punto', (g) => g.score[1] === 0],
  tecnica: ['Usa 2 técnicas', (g) => T(g).techs >= 2], tecnica3: ['Usa 3 técnicas', (g) => T(g).techs >= 3], super1: ['Lanza un súper golpe', (g) => T(g).supers >= 1], super2: ['Lanza 2 súper golpes', (g) => T(g).supers >= 2], remate: ['Remata una bola entregada', (g) => T(g).fins >= 1], remate2: ['Remata 2 bolas entregadas', (g) => T(g).fins >= 2], red: ['Gana un punto en la red', (g) => S(g).netw >= 1], rosca: ['Haz un tiro con rosca', (g) => T(g).rosca >= 1], cor3: ['Acaba con 3 corazones o más', (g) => (g.hp || [0])[0] >= 3], cor4: ['Acaba con 4 corazones o más', (g) => (g.hp || [0])[0] >= 4], debil: ['Dale 3 veces en su punto débil', (g) => (T(g).weak || 0) >= 3], salva: ['Salva un remate', (g) => T(g).saves >= 1], clash: ['Haz un contra-súper', (g) => T(g).clash >= 1],
};
const N = (v, r, n, lv, f, a, b, mod, boss) => ({ v, r, n, lv, f, goals: [O[a], O[b]], mod, boss });
/** El Viaje: 35 paradas por las siete naciones. La última de cada una es el jefe */
export const VIAJE = [
  N('agua', 'nilo', 'La charca', 'easy', 'king', 'aros2', 'cede1'), N('agua', 'sira', 'El rompiente', 'easy', 'king', 'zona1', 'largo8'), N('agua', 'coral', 'Aguas claras', 'easy', 'duel', 'contra2', 'aros4'), N('agua', 'marlo', 'Fondo negro', 'easy', 'duel', 'remate', 'cede3', 'luna'), N('agua', 'leviatan', 'Lo que duerme en el lago', 'easy', 'jefe', 'tecnica', 'cor4', null, 1),
  N('aire', 'pluma', 'Pista de despegue', 'easy', 'king', 'aros2', 'cero'), N('aire', 'lia', 'La cinta', 'easy', 'duel', 'red', 'zona2'), N('aire', 'borrego', 'Cumulonimbo', 'normal', 'king', 'contra2', 'cede1', 'roto'), N('aire', 'sopo', 'La hora del gong', 'normal', 'duel', 'largo12', 'aros4'), N('aire', 'vendaval', 'El nido del trueno', 'easy', 'jefe', 'rosca', 'cor3', null, 1),
  N('tierra', 'nono', 'Galería tres', 'normal', 'king', 'zona1', 'cede1'), N('tierra', 'astado', 'El laberinto', 'normal', 'duel', 'contra4', 'zona2'), N('tierra', 'itzel', 'Mediodía', 'normal', 'duel', 'aros4', 'super1', 'super'), N('tierra', 'gravo', 'La cantera', 'normal', 'duel', 'remate2', 'largo12', 'roto'), N('tierra', 'penon', 'La montaña se levanta', 'normal', 'jefe', 'remate2', 'cor3', null, 1),
  N('fuego', 'fosforo', 'La mecha', 'normal', 'king', 'aros2', 'cero', 'turbo'), N('fuego', 'kagura', 'Tambores', 'normal', 'duel', 'super2', 'contra4', 'super'), N('fuego', 'drako', 'Siesta en el cráter', 'hard', 'duel', 'zona2', 'aros4'), N('fuego', 'brasa', 'La fragua', 'hard', 'duel', 'remate2', 'cede3', 'roto'), N('fuego', 'dragon', 'La hora de la cena', 'hard', 'jefe', 'debil', 'cor3', null, 1),
  N('cosmos', 'cometa', 'Reentrada', 'hard', 'king', 'zona1', 'cede1', 'luna'), N('cosmos', 'umbra', 'A oscuras', 'hard', 'duel', 'aros4', 'contra4'), N('cosmos', 'nova', 'Bis', 'hard', 'duel', 'super2', 'zona3', 'super'), N('cosmos', 'cuervo', 'La función', 'hard', 'duel', 'clash', 'largo12', 'super'), N('cosmos', 'ojo', 'El ojo que todo lo ve', 'hard', 'jefe', 'aros6', 'cor3', null, 1),
  N('hielo', 'pipa', 'Barriga al hielo', 'hard', 'king', 'aros2', 'zona1'), N('hielo', 'drako', 'Un volcán de vacaciones', 'hard', 'duel', 'contra4', 'remate2', 'bomba'), N('hielo', 'nix', 'Farol apagado', 'hard', 'duel', 'tecnica', 'aros4', 'ruleta'), N('hielo', 'boreas', 'La tripulación', 'expert', 'duel', 'largo12', 'super2'), N('hielo', 'mamut', 'La última glaciación', 'hard', 'jefe', 'super2', 'cor3', null, 1),
  N('desierto', 'kefer', 'La bola cuesta arriba', 'hard', 'duel', 'largo12', 'aros4'), N('piramides', 'rahim', 'Correo urgente', 'hard', 'duel', 'red', 'contra4', 'turbo'), N('piramides', 'anku', 'La balanza', 'hard', 'reloj', 'tecnica', 'zona2'), N('coloso', 'zahra', 'Veneno', 'expert', 'duel', 'super2', 'cede3', 'roto'), N('coloso', 'duna', 'El titán despierta', 'expert', 'jefe', 'debil', 'remate2', null, 1),
];
