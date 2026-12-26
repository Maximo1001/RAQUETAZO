// Carácter de cada rival: cómo juega (costumbres que se pueden leer) y su punto débil.
import { CARAC } from './fichas.js';
import { COURT } from '../physics.js';
/** Puntos débiles. ok(m, r, p, o, H): r es tu golpe, p tú, o el rival, H tus tiros del punto. h: pista si aún no lo conoces */
export const DEBIL = {
  corte: { t: 'Los cortados', h: 'Mira qué hace cuando la bola no sube.', ok: (m, r) => r.type === 'slice' },
  globo: { t: 'Los globos', h: 'Tiene mucho espacio a la espalda.', ok: (m, r) => r.type === 'lob' && !r.weak },
  dejada: { t: 'Las dejadas', h: 'Le pesa mucho correr hacia delante.', ok: (m, r, p, o) => r.type === 'drop' && o.v > 9 },
  cargado: { t: 'Los tiros cargados del todo', h: 'Lo que viene fuerte de verdad le descoloca.', ok: (m, r) => r.chg >= .99 && !r.sup },
  reves: { t: 'Las bolas abiertas a su revés', h: 'Uno de sus dos lados cojea.', ok: (m, r, p, o) => r.target.x * o.side * o.hand < -2 },
  derecha: { t: 'Las bolas abiertas a su derecha', h: 'Uno de sus dos lados cojea.', ok: (m, r, p, o) => r.target.x * o.side * o.hand > 2 },
  cuerpo: { t: 'La bola al cuerpo', h: 'Necesita sitio para armar el brazo.', ok: (m, r, p, o) => r.type !== 'drop' && r.type !== 'lob' && Math.abs(r.target.x - o.x - o.vx * .3) < .95 },
  contrapie: { t: 'El contrapié', h: 'Cuando arranca, no sabe frenar.', ok: (m, r, p, o) => Math.abs(o.vx) > 1.3 && (r.target.x - o.x) * o.vx < 0 && Math.abs(r.target.x - o.x) > .5 },
  largo: { t: 'Los peloteos de más de 8 golpes', h: 'La paciencia no es lo suyo.', ok: (m) => m.rally >= 8 },
  arranque: { t: 'Un tiro cargado nada más empezar el punto', h: 'Tarda en entrar en calor.', ok: (m, r) => m.rally <= 4 && r.chg >= .8 },
  variar: { t: 'Tres tiros distintos seguidos', h: 'Se aprende lo que repites.', ok: (m, r, p, o, H) => H.length > 2 && new Set(H.slice(-3).map((q) => q.t)).size > 2 },
  repetir: { t: 'El mismo tiro tres veces seguidas', h: 'Le entra sueño con mucha facilidad.', ok: (m, r, p, o, H) => H.length > 2 && new Set(H.slice(-3).map((q) => q.t)).size === 1 },
  cambio: { t: 'Cambiarle de lado después de insistir en uno', h: 'Se fía de que sigas haciendo lo mismo.', ok: (m, r, p, o, H) => { const n = H.length; return n > 2 && Math.abs(H[n - 1].x) > .8 && H[n - 2].x * H[n - 3].x > 0 && H[n - 1].x * H[n - 2].x < 0; } },
  red: { t: 'Que subas a la red', h: 'No soporta que le invadan el terreno.', ok: (m, r, p) => p.v < 7.6 },
  contra: { t: 'Las contras', h: 'Respóndele a cada tiro con el que le gana.', ok: (m, r) => r.counter },
  aro: { t: 'Que atravieses un aro', h: 'Hay algo encima de la red que le distrae.', ev: 'ring' },
  zona: { t: 'Botar la bola en una zona viva', h: 'Hay partes del suelo que no controla.', ev: 'zone' },
  angulo: { t: 'Los ángulos cortos', h: 'Defiende bien el centro. Demasiado bien.', ok: (m, r) => r.type !== 'drop' && r.type !== 'lob' && Math.abs(r.target.x) > 2 && Math.abs(r.target.z) < 8.9 },
  fondo: { t: 'Las bolas profundas al centro', h: 'Quiere entrar en la pista. No le dejes.', ok: (m, r) => Math.abs(r.target.z) > 9.4 && Math.abs(r.target.x) < 1.7 },
  tecnica: { t: 'Las técnicas', h: 'Hay golpes que no salen en ningún manual.', ok: (m, r) => !!r.tech },
  callado: { t: 'Las bolas suaves: dejadas y cortados sin cargar', h: 'Haces demasiado ruido.', ok: (m, r) => (r.type === 'drop' || r.type === 'slice') && r.chg < .6 },
};
// n: nombre del estilo, q: cómo juega, d: punto débil, w: por qué, b: costumbres para la IA
const C = (n, q, d, w, b) => ({ n, q, d, w, b });
export const CARACTER = {
  ...Object.fromEntries(Object.entries(CARAC).map(([k, v]) => [k, C(...v)])),
  marlo: C('Apisonadora', 'Todo plano y todo al cuerpo. No tiene plan B.', 'contrapie', 'Con ese traje, frenar cuesta.', { ty: { flat: 1.2, slice: -1 }, aim: 'cuerpo', calma: .72, agg: .2 }),
  coral: C('Vaivén', 'Una a cada lado, siempre con efecto. Te pasea.', 'cuerpo', 'Se le enreda la bola en las astas.', { ty: { top: 1 }, aim: 'lado' }),
  bram: C('El Faro', 'No se mueve del centro y levanta globos cuando le aprietas.', 'angulo', 'Lo que pasa lejos del faro no lo alumbra.', { ty: { lob: 1.5 }, aim: 'centro', deep: .4, calma: .7 }),
  nilo: C('Saltarín', 'Entra a por todas de un salto, también a la red.', 'corte', 'Salta por encima de las bolas bajas.', { net: .62, hurry: .3, dash: 1 }),
  sira: C('Dentellada', 'Golpe fuerte y a la red. Siempre.', 'globo', 'Muerde hacia delante, nunca hacia atrás.', { net: .95, ty: { flat: .6 }, aim: 'abre' }),
  garza: C('Estatua', 'Tres golpes tranquilos y, al cuarto, acelera.', 'cambio', 'Se planta sobre una pata y ya no cambia.', { seq: ['top', 'top', 'slice', '!flat'], aim: 'reves' }),
  tao: C('Lector', 'Si repites tiro, te lo lee y te hace la contra.', 'variar', 'No le da tiempo a pasar tantas páginas.', { lee: 1 }),
  pluma: C('Sin freno', 'Ataca desde la primera bola. Cuanto más dura el punto, más falla.', 'largo', 'Se le acaba el combustible.', { ty: { flat: 1 }, hurry: .35, prisa: .06, agg: .3, calma: .8 }),
  cefiro: C('Brisa', 'Bolas altas y lentas para que pierdas el ritmo.', 'cargado', 'Una bola de verdad le arruga las mangas.', { ty: { lob: 1.6, top: .7, flat: -1 }, deep: .5 }),
  borrego: C('Topetazo', 'Carga desde el fondo con todo lo que tiene.', 'dejada', 'La lana mojada pesa lo suyo.', { ty: { flat: 1.1 }, deep: 1, agg: .2 }),
  lia: C('Equilibrista', 'Dejada y a la red. O al revés.', 'fondo', 'Al fondo de la pista no hay cable.', { ty: { drop: 1.8 }, net: .7 }),
  sopo: C('Mantra', 'El mismo tiro al mismo sitio, una y otra vez.', 'repetir', 'Dos mantras a la vez y se duerme.', { ty: { top: 1.8 }, aim: 'mismo', deep: .3 }),
  brasa: C('Martillo y yunque', 'Dos golpes duros y una dejada. Al compás de la fragua.', 'corte', 'Lo que no bota no se puede forjar.', { seq: ['flat', 'flat', '!drop'], aim: 'abre' }),
  fosforo: C('Mecha corta', 'Si pierde dos puntos seguidos se enciende: pega más y falla más.', 'contra', 'Le saca de quicio que le respondan.', { tilt: 2, hurry: .2 }),
  drako: C('Digestión lenta', 'Empieza dormido. Dale cuatro puntos y será otro.', 'arranque', 'Recién despierto no ve ni la red.', { frio: 4, ty: { top: .6 } }),
  ceniza: C('Vals', 'Un lado, el otro lado y dejada. Un, dos, tres.', 'red', 'En su salón no entra nadie sin invitación.', { seq: ['top', 'top', '!drop'], aim: 'lado' }),
  kagura: C('Redoble', 'Dos liftados y un trallazo desde la red.', 'aro', 'Si suena un aro, pierde el compás.', { seq: ['top', 'top', '!flat'], net: .5 }),
  hollin: C('Plan de campaña', 'Todo a tu revés hasta que te muevas; entonces, al hueco.', 'zona', 'Las zonas vivas no salen en su mapa.', { aim: 'reves2', ty: { top: .5 } }),
  gravo: C('Montaña', 'Juega pegado al fondo y lo devuelve todo.', 'dejada', 'Las montañas no corren hacia delante.', { deep: 1.7, ty: { drop: -2, top: .7 }, calma: .8 }),
  sauce: C('Paciencia de árbol', 'Mejora con cada golpe. No le des un peloteo largo.', 'arranque', 'Las raíces tardan en agarrar.', { tarde: 1, ty: { top: .6 } }),
  astado: C('Embestida', 'Va directo a donde estás tú.', 'contrapie', 'Un toro no gira en seco.', { aim: 'cuerpo', ty: { flat: .9 }, agg: .3, calma: .7 }),
  itzel: C('Emboscada', 'Se mete en la pista y te pilla a contrapié.', 'fondo', 'Sin sitio para saltar, no hay emboscada.', { deep: -1.3, hurry: .3, aim: 'contrapie' }),
  nono: C('Oído fino', 'Cuanto más fuerte le pegas, antes llega.', 'callado', 'Lo que no suena, no existe.', { oido: 1, net: .6 }),
  rita: C('Desenfunde', 'Quiere acabar en tres golpes. Saca como nadie.', 'largo', 'Nunca ha tenido que disparar nueve veces.', { ty: { flat: 1.1 }, prisa: .06, agg: .35, saque: 1 }),
  cometa: C('Aterrizaje', 'Saca y sube. Resta y sube. Respira y sube.', 'angulo', 'Con ese casco no ve los costados.', { net: 1, sv: 1 }),
  mirela: C('Profecía', 'Te espera donde sueles tirar.', 'cambio', 'El futuro también se equivoca.', { profeta: 1 }),
  umbra: C('Sigilo', 'Dejadas y contrapiés. Cuando miras, ya no está.', 'aro', 'Es un gato: si algo brilla, lo mira.', { ty: { drop: 1.5 }, aim: 'contrapie', dash: 1 }),
  quark: C('Copia exacta', 'Te devuelve el mismo tiro que le has mandado.', 'tecnica', 'Las técnicas no caben en la fórmula.', { copia: 1 }),
  cuervo: C('Último acto', 'Empieza flojo y se guarda el súper para el final.', 'reves', 'La capa le estorba.', { frio: 3, sup: 'guarda', calma: .85 }),
  nova: C('Solo de batería', 'Si gana dos puntos seguidos no hay quien la pare.', 'corte', 'Le baja el volumen.', { racha: 2, ty: { flat: .8 } }),
  boreas: C('Ancla', 'Cortados desde el centro. No se levanta por nadie.', 'reves', 'Por ese costado hace agua.', { ty: { slice: 2 }, aim: 'centro', calma: .75 }),
  pipa: C('Tobogán', 'Llega a todas, casi siempre pasándose de largo.', 'contrapie', 'Frenar sigue sin enseñárselo nadie.', { dash: 1, hurry: .2, ty: { top: .4 } }),
  nix: C('Fuego fatuo', 'Una por las nubes y otra a ras de suelo.', 'cargado', 'Un buen soplido apaga cualquier farol.', { seq: ['lob', 'slice'], aim: 'abre', calma: .8 }),
  tundra: C('Avalancha', 'Cada golpe del punto llega más fuerte que el anterior.', 'corte', 'Mide dos metros catorce: agáchala.', { crece: .09, ty: { flat: .5 }, calma: .75 }),
  nalani: C('Cresta', 'Aprovecha cualquier bola corta para subir y volear.', 'globo', 'Mira siempre al horizonte, nunca hacia arriba.', { ty: { slice: .7, top: .5 }, aim: 'abre', agg: .15 }),
  moku: C('Muralla de la isla', 'Saca como un derrumbe y espera a que falles.', 'angulo', 'Es de piedra. Girarse le lleva un rato.', { ty: { flat: 1, drop: -2 }, calma: .75 }),
  zahra: C('Aguijón', 'Bola alta para que mires arriba y latigazo por abajo.', 'derecha', 'Toda la ponzoña la guarda en el revés.', { seq: ['lob', '!flat', 'top'], aim: 'abre' }),
  rahim: C('Cazador', 'Vuela a la red a la mínima.', 'cuerpo', 'Con las alas plegadas no sabe qué hacer.', { net: .9, hurry: .25 }),
  anku: C('Balanza', 'Si va perdiendo, aprieta. Si va ganando, se relaja.', 'contra', 'Un golpe con la misma medida le deja sin cuentas.', { balanza: 1, aim: 'reves' }),
  kefer: C('Empujar', 'Todo profundo y al centro. Hasta que te canses.', 'red', 'Nadie se le había puesto delante de la bola.', { aim: 'centro', ty: { top: 1.2, drop: -1.5 }, calma: .75, deep: .5 }),
  leviatan: C('Remolino', 'Liftados que serpentean de un lado a otro.', 'contrapie', 'Tanto cuerpo tarda en dar la vuelta.', { ty: { top: 1 }, aim: 'lado' }),
  vendaval: C('Aletazo', 'Bolas altas y, cuando bajas la guardia, un picado.', 'corte', 'A ras de suelo no le sirven las alas.', { seq: ['top', 'lob', '!flat'] }),
  penon: C('Cantera', 'Lo devuelve todo profundo y al centro.', 'dejada', 'Agacharse le cuesta un siglo.', { aim: 'centro', ty: { top: 1, drop: -3 }, calma: .85 }),
  dragon: C('Horno', 'Cada golpe del punto quema más que el anterior.', 'contra', 'Si le respondes con la misma moneda, se atraganta.', { crece: .05, ty: { flat: 1 }, aim: 'cuerpo' }),
  ojo: C('Mirada fija', 'Copia tu último tiro y te espera donde sueles tirar.', 'variar', 'No puede mirar a tres sitios a la vez.', { copia: 1, profeta: 1 }),
  mamut: C('Estampida', 'Dos golpes de aviso y un trallazo.', 'cambio', 'Girar en el hielo con ese peso es complicado.', { seq: ['top', 'top', '!flat'] }),
  duna: C('Marea seca', 'Si va perdiendo, golpea más fuerte.', 'cargado', 'Un golpe fuerte de verdad le abre un agujero.', { balanza: 1, ty: { flat: .6 } }),
};
const NADA = { n: '', q: '', d: null, w: '', b: {} };
export const caracter = (id) => CARACTER[id] || NADA;
/** Preferencia extra de la IA por un golpe concreto. x: { oppU, oppVu, tx, last, st, air } */
export function costumbre(b, B, type, tu, td, x) {
  let s = b.ty && b.ty[type] ? b.ty[type] : 0; const free = !x.air && x.st < .6;
  if (b.seq && free) { const q = b.seq[B.si % b.seq.length], fast = q[0] === '!', k = fast ? q.slice(1) : q; if (type === k) s += k === 'lob' || k === 'drop' ? 4 : 3; }
  if (b.copia && free && x.last === type) s += 3.2;
  switch (b.aim) {
    case 'cuerpo': s += 1 - Math.abs(x.tx - x.oppU) * .42; break; case 'centro': s += .9 - Math.abs(tu) * 1.7; break; case 'abre': s += Math.abs(tu) * 1.1; break;
    case 'lado': s += tu * (B.lado || 1) * 1.7; break; case 'mismo': s += tu * (B.fijo || 1) * 2.2; break; case 'reves': s += tu * x.hand * 1.1; break;
    case 'reves2': s += (Math.abs(x.oppU + x.hand * 1.6) < 1.4 ? -tu : tu) * x.hand * 1.5; break; case 'contrapie': s += Math.abs(x.oppVu) > 1 ? -Math.sign(x.oppVu) * tu * 1.8 : Math.abs(tu) * .5; break;
  }
  return s;
}
void COURT;

/** Equilibrio entre personajes: cuánto falla de más o de menos cada uno cuando lo lleva la máquina (1: nada). Sale de miles de partidos simulados */
export const AJUSTE = { nalani: 1.90, gasha: 1.90, menguante: 1.70, tintero: 1.90, cometa: 1.90, vinilo: 1.90, forte: 1.26, espina: 1.90, sira: 1.90, nilo: 1.77, kagura: 1.87, nono: 1.87, rahim: 1.89, yoru: 1.51, currito: 1.90, cuervo: 1.31, butacon: 1.16, rumi: 1.25, baobab: .97, mirela: .88, coral: .95, drako: 1.08, syrra: 1.03, naftalina: 1.11, sauce: 1.17, cardo: .97, melisa: 1.06, fosforo: .90, garza: 1.16, tao: 1.18, sopo: 1.15, anku: .94, rastrojo: .92, shishi: 1.19, zahra: .95, gemelos: 1.05, mutis: .94, dorna: .97, gravo: 1.09, lia: 1.06, moku: .93, peaje: .96, tundra: .80, quark: .75, rita: .93, nix: .79, pluma: .88, hollin: 1.09, trufo: .87, ceniza: .61, umbra: .80, marlo: .51, minuta: .52, itzel: .72, nova: .77, finada: .36, borrego: .75, boreas: .36, morrok: .70, bram: .38, bigotes: .85, candado: .77, chinche: .78, brasa: .36, astado: .38, kefer: .36, racano: .36, tenaza: .87 };
