// Vecinos fijos de la plaza: su aspecto, lo que cuentan y los encargos que dan.
export const V = (id, name, tag, x, z, f, height, L) => ({ id, name, short: name.toUpperCase(), tag, x, z, f, height, hand: 'R', bh: 1, racket: ['#fff', '#fff', '#222'], pose: 'cara', el: 'agua', nat: 'agua', L });
/** Dónde está cada uno y qué cuenta. {me} es tu personaje */
export const VECINOS = [
  V('camelia', 'Camelia', 'Mercader de las dunas', 49.6, 7.4, 3.0, 200, ['Todo lo que ves está rebajado. Lo que no ves, también, pero hay que pedirlo.', 'La alfombra de abajo vuela. La de arriba tiene vértigo.', 'Dicen que el coloso mueve un dedo cada cien años. Yo le vendí un anillo por si acaso.', '¿Has jugado en las Pirámides? Si pisas una losa trampa, mira hacia arriba y corre.']),
  V('tino', 'Tino', 'Entrenador retirado', 10.6, 11.2, 2.2, 158, ['En mis tiempos la bola pesaba el doble y la red era de verdad: tenía peces.', 'Contra es piedra, papel y tijera: liftado gana a cortado, cortado a plano, plano a liftado.', 'Cuando el rival está ¡ROTO!, no le des conversación. Remata.', 'El aro es para atravesarlo con el tiro de su color. Rodearlo no puntúa, ya lo he intentado.', 'Si no llegas, pulsa igual. Tirarse al suelo también es una técnica. Yo la inventé sin querer.']),
  V('sibila', 'Sibila', 'Adivina de ocho brazos', -8.6, 9.6, -2.4, 172, ['Veo… veo… una bola amarilla en tu futuro. Son cinco soles. Es broma. Son diez.', 'La bola de cristal es de tenis. La pinté yo.', 'Tienes ocho destinos posibles. Yo te doy la mano en todos.']),
  V('olga', 'Olga', 'Pescadora de la banquisa', -61.2, 15.4, 1.2, 206, ['Chsss. Me vas a espantar la merluza.', 'Llevo aquí desde el martes. No sé de qué año.', 'En el hielo se frena tarde. Empieza a parar antes de querer parar.', 'Bóreas dice que el barco zarpa mañana. Yo le digo que sí y le guardo la cena.']),
  V('cosme', 'Cosme', 'La Gaceta de la Raqueta', 6.8, -10.6, .5, 140, ['¡Exclusiva! No tengo ninguna. ¿Me das una?', 'Ayer vi a un caracol cruzar la pista del Bosque Farol. Sigue cruzándola.', 'Fuentes bien informadas dicen que Umbra perdió una vida jugando al parchís.']),
];
const tot = (k) => (d) => d.tot[k] || 0, ven = (...k) => (d) => k.reduce((a, v) => a + ((d.tot.ven || {})[v] || 0), 0);
/** Encargos en cadena por vecino: f mira el contador, g cuánto falta desde que lo aceptas, s soles */
export const ENCARGOS = [
  { id: 'tino1', w: 'tino', n: 'Calentamiento', t: 'Gana 2 partidos donde quieras. Con eso veo si sirves.', f: tot('win'), g: 2, s: 60 },
  { id: 'tino2', w: 'tino', n: 'Piedra, papel', t: 'Haz 8 contras. Mira el color de la bola y responde con el tiro que le gana.', f: tot('counters'), g: 8, s: 90 },
  { id: 'tino3', w: 'tino', n: 'Pelotas perdidas', t: 'Se me escaparon doce pelotas por la plaza y las islas. Tráeme diez.', f: (d) => Object.keys(d.perd || {}).length, g: 10, s: 150, abs: 1 },
  { id: 'tino4', w: 'tino', n: 'Rompe y remata', t: 'Remata 6 bolas entregadas. Sin piedad.', f: tot('fins'), g: 6, s: 140 },
  { id: 'cam1', w: 'camelia', n: 'Muestra de arena', t: 'Gana un partido en las Dunas, las Pirámides o el Coloso y tráeme arena en los zapatos.', f: ven('desierto', 'piramides', 'coloso'), g: 1, s: 60 },
  { id: 'cam2', w: 'camelia', n: 'Buen género', t: 'Atraviesa 15 aros. Los revendo como pulseras.', f: tot('aros'), g: 15, s: 90 },
  { id: 'cam3', w: 'camelia', n: 'El reloj del dios', t: 'Gana la Copa del Reloj. Solo quiero ver el reloj. Con las manos.', f: (d) => d.titles.filter((t) => t.slam === 'desierto').length, g: 1, s: 250, abs: 1 },
  { id: 'sib1', w: 'sibila', n: 'Lo he visto venir', t: 'Lanza 4 súper golpes. Ya sé que lo harás, pero hay que cumplir el trámite.', f: tot('supers'), g: 4, s: 70 },
  { id: 'sib2', w: 'sibila', n: 'Energías del suelo', t: 'Bota 8 bolas en zonas vivas. La pista quiere hablarte.', f: tot('zonas'), g: 8, s: 90 },
  { id: 'sib3', w: 'sibila', n: 'Los elementos', t: 'Usa 10 técnicas. El universo toma nota.', f: tot('techs'), g: 10, s: 120 },
  { id: 'olg1', w: 'olga', n: 'Pies fríos', t: 'Gana un partido en la Escarcha. Si resbalas, disimula.', f: ven('hielo'), g: 1, s: 60 },
  { id: 'olg2', w: 'olga', n: 'Al agua', t: 'Gana en el Arrecife y saluda a la ballena de mi parte.', f: ven('arrecife'), g: 1, s: 80 },
  { id: 'olg3', w: 'olga', n: 'Atados a la misma cuerda', t: 'Gana la Travesía del Cuerno y dile a Tundra que baje a cenar.', f: (d) => d.titles.filter((t) => t.slam === 'hielo').length, g: 1, s: 250, abs: 1 },
  { id: 'cos1', w: 'cosme', n: 'Foto de portada', t: 'Consigue 3 saques directos. El titular ya lo tengo: «¿Pero la ha visto alguien?».', f: (d) => d.career.aces, g: 3, s: 80 },
  { id: 'cos2', w: 'cosme', n: 'Prensa del corazón', t: 'Recoge 15 soles en una Caza de soles. La gente adora ver correr a los famosos.', f: (d) => d.arc.soles.best, g: 15, s: 90, abs: 1 },
  { id: 'cos3', w: 'cosme', n: 'Vuelta al mundo', t: 'Gana en 8 estadios distintos. Reportaje especial, doble página.', f: (d) => Object.keys(d.tot.ven || {}).length, g: 8, s: 200, abs: 1 },
];
/** Pelotas perdidas: rincones de la plaza y las islas */
export const PELOTAS = [[-24.6, -14.6], [24.4, -11.6], [-10.2, 18.6], [8.2, -15.0], [25.6, 6.0], [-16.4, -3.0], [18.6, 19.0], [67.4, 5.6], [55.6, 25.2], [-68.0, 8.0], [-52.6, 24.0], [-54.0, -3.6]];
