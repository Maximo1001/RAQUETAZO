// Skins de cada personaje: nombre, frase y colores. El modelo de cada una está en assets/m/<id>_s0 y _s1. Dos por personaje: una se compra, la otra se gana.
/** Rampas de cinco tonos, de oscuro a claro */
import { SKINS_C } from './fichas.js';
import { TRAJES_H } from '../hist/fichas.js';
export const RAMPA = {
  tinta: ['#0f0d20', '#1f1c3a', '#3a3660', '#6a6490', '#b8b0d8'], hueso: ['#4a3a40', '#8a7468', '#c8b496', '#ecdcbc', '#fff8e6'], sangre: ['#2a0c18', '#6a1424', '#b81f34', '#e8503c', '#ffdccc'], lava: ['#2a1018', '#7a1f1c', '#d8481c', '#ff9a2a', '#ffe88a'], oro: ['#4a2814', '#96601e', '#dca02c', '#ffd45a', '#fff4c0'], plata: ['#2c3048', '#5a6284', '#98a4c4', '#d0daec', '#ffffff'],
  mar: ['#0c2038', '#14486a', '#1c80a0', '#48c0cc', '#b8f4ec'], hielo: ['#1c3458', '#3c6c98', '#74b0d8', '#b4e0f4', '#f4feff'], menta: ['#0f3434', '#1c6e62', '#38b492', '#8ce8bc', '#e6fff0'], bosque: ['#14281c', '#28522c', '#4c8a3c', '#90c458', '#e0f49a'], lima: ['#1c2c0c', '#4a7412', '#8cc41c', '#ccf03c', '#f8ffb0'], rosa: ['#481838', '#96305e', '#e0588e', '#ff9ac0', '#ffe6f0'],
  uva: ['#1c1038', '#442474', '#7a40b4', '#b47cf0', '#ecd0ff'], neon: ['#160c34', '#3a1470', '#d81c8c', '#ff5ac8', '#ffd8fa'], cian: ['#0c1c34', '#0e4a70', '#14a0c4', '#3cf0f0', '#e0ffff'], melon: ['#4a1c20', '#a8483c', '#f08058', '#ffb88a', '#fff0d8'], arena: ['#3c2420', '#7a5038', '#bc8a56', '#e8c088', '#fff0cc'], choco: ['#1c100c', '#442418', '#7a4428', '#b47848', '#ecc490'],
  militar: ['#1c2018', '#3c4428', '#6c7440', '#a4a868', '#e0dca8'], jean: ['#141c38', '#283c70', '#4868a8', '#84a4d8', '#d4e4fa'], pastel: ['#5a4a78', '#9a80b8', '#d0a8dc', '#f4ccec', '#fff4fc'], toxico: ['#0c1c14', '#1c5c2c', '#38c04c', '#8cff5c', '#f0ffc0'], azafran: ['#4c1c10', '#a44414', '#ec8418', '#ffbc3c', '#fff0b0'], perla: ['#3c3450', '#7c7094', '#b8b0cc', '#e4e0f0', '#ffffff'], cobre: ['#2c1414', '#6c3020', '#b4603c', '#e49c68', '#ffe0bc'], petroleo: ['#0a1418', '#142c34', '#20505c', '#3c8890', '#94d4d0'],
};
/** S(nombre, frase, rampas [ropa principal, segunda, detalle], prendas) */
const S = (n, d, r, x) => ({ n, d, r: r.split(' '), x: x ? x.split(' ') : [] });
/** Cómo se gana la segunda skin: [tipo, cantidad] */
export const SKINS = {
  ...SKINS_C,
  marlo: [S('Buzo de Gala', 'Traje de boda con presión para tres mil metros', 'tinta perla oro', 'copa gola'), S('Abisal', 'Lo que brilla abajo del todo', 'petroleo cian toxico', 'cristales antenas'), 'copa'],
  coral: [S('Sirena de Neón', 'Canta en la planta 88', 'neon cian lima', 'estrellas'), S('Perla Negra', 'La ostra la guardó cien años', 'tinta perla uva', 'corona capa'), 'amigo'],
  bram: [S('Capitán Pirata', 'El impermeable ya era sospechoso', 'sangre choco oro', 'pirata medallon'), S('Faro Fantasma', 'Avisa de rocas que ya no están', 'hielo plata cian', 'aureola capita'), 'gana'],
  nilo: [S('Rana Cocinera', 'Hoy no hay ancas', 'perla sangre bosque', 'faja bufanda'), S('Príncipe', 'El beso no hizo falta', 'uva oro rosa', 'corona capa'), 'maestria'],
  sira: [S('Tormenta', 'El pronóstico es ella', 'tinta cian plata', 'brazales capita'), S('Marea Dorada', 'Oleaje de dieciocho quilates', 'oro mar perla', 'alas medallon'), 'copa'],
  garza: [S('Mayordomo', 'La cena se servirá en el fondo de la pista', 'tinta perla sangre', 'gola'), S('Garza de Jade', 'Mil grullas y una con mala leche', 'menta oro bosque', 'alas'), 'amigo'],
  tao: [S('Maestro en Pijama', 'La iluminación, mejor durmiendo', 'jean pastel oro', 'dormir'), S('Búho Astral', 'Ve el saque antes de que saques', 'tinta uva cian', 'aureola cristales'), 'maestria'],
  pluma: [S('Acróbata Aérea', 'Sin red. Sin seguro. Sin problema', 'rosa cian oro', 'mariposa'), S('As Rojo', 'Doce globos derribados', 'sangre tinta oro', 'jetpack bufanda'), 'gana'],
  cefiro: [S('Luthier del Viento', 'Afina las corrientes', 'choco azafran hueso', 'engranajes'), S('Cierzo', 'El que tira las macetas', 'hielo plata tinta', 'murcielago'), 'copa'],
  borrego: [S('Lana de Domingo', 'Lavado en frío', 'pastel rosa perla', 'bufanda'), S('Carnero de Oro', 'Lo buscan cincuenta argonautas', 'oro sangre perla', 'hombreras capa'), 'maestria'],
  lia: [S('Relámpago Pop', 'Primera del cartel', 'neon lima cian', 'estrellas brazales'), S('Halcón Nocturno', 'Reparte de noche', 'tinta petroleo cian', 'alas grebas'), 'gana'],
  sopo: [S('Luchador Enmascarado', 'Nadie sabe quién es. Todos saben quién es', 'mar oro sangre', 'antifaz capita'), S('Nube de Tormenta', 'Meditó sobre un pararrayos', 'uva cian plata', 'aureola brazales'), 'amigo'],
  brasa: [S('Mecánica', 'Le cambia el aceite a un volcán', 'jean azafran plata', 'mochila'), S('Forja Azul', 'La llama que más quema', 'tinta cian hielo', 'hombreras brazales'), 'copa'],
  fosforo: [S('Pirotécnico', 'Tiene permiso. Casi seguro', 'uva lima azafran', 'bandera'), S('Fuego Fatuo', 'Sale en las fotos, no en los espejos', 'toxico tinta lima', 'aureola'), 'gana'],
  drako: [S('Dragón Contable', 'El tesoro, por partida doble', 'tinta perla sangre', 'gafas'), S('Dragón Celeste', 'Desciende los días festivos', 'mar oro perla', 'cristales medallon'), 'maestria'],
  ceniza: [S('Bruja de Menta', 'Hechizos con aroma fresco', 'menta perla uva', 'medallon'), S('Viuda Escarlata', 'Los siete murieron de susto', 'sangre tinta oro', 'capa gola'), 'amigo'],
  kagura: [S('Flor de Cerezo', 'Dura una semana. Aprovecha', 'rosa perla bosque', 'mariposa'), S('Luna de Sangre', 'Baila cuando nadie mira', 'sangre tinta plata', 'cuernos capita'), 'copa'],
  hollin: [S('Mariscal de Campo', 'Medallas por desayunar', 'militar oro sangre', 'banda hombreras'), S('Reactor', 'No tocar con las manos mojadas', 'petroleo toxico plata', 'jetpack'), 'gana'],
  gravo: [S('Mármol', 'Lo firmó un renacentista', 'oro perla plata', 'banda'), S('Obsidiana', 'Enfriado a toda prisa', 'lava tinta sangre', 'cristales'), 'maestria'],
  sauce: [S('Otoño Tardío', 'Se le cae la hoja, no la clase', 'azafran sangre oro', 'bufanda'), S('Raíz Lunar', 'Solo florece a las tres de la mañana', 'uva hielo perla', 'mariposa'), 'amigo'],
  astado: [S('Ciervo Navideño', 'Contrato temporal', 'sangre perla bosque', 'bufanda mochila'), S('Espíritu del Bosque', 'Pisa y crece algo', 'menta toxico perla', 'aureola cristales'), 'copa'],
  itzel: [S('Jaguar de Asfalto', 'La selva, pero con semáforos', 'jean neon lima', 'mochila'), S('Sol de Obsidiana', 'El calendario acababa en él', 'tinta oro lava', 'alas brazales'), 'gana'],
  nono: [S('Topo Turista', 'Ha salido a ver qué es el sol', 'azafran cian perla', 'flotador'), S('Minero de Cristal', 'Encontró la veta buena', 'uva cian rosa', 'cristales'), 'maestria'],
  rita: [S('Rita de Rodeo', 'Ocho segundos y subiendo', 'jean sangre arena', 'medallon'), S('Forajida', 'Se busca. Viva, por favor', 'tinta cobre oro', 'capita banda'), 'amigo'],
  cometa: [S('Turista Espacial', 'Trae imanes para la nevera', 'azafran cian lima', 'mochila'), S('Supernova', 'Se apagó hace mil años y aquí sigue', 'tinta lava oro', 'jetpack brazales'), 'copa'],
  mirela: [S('Adivina Digital', 'Su bola tiene actualizaciones', 'cian neon perla', 'brazales'), S('Reina de Copas', 'La carta ya la tenías en la mano', 'perla sangre oro', 'capa medallon'), 'maestria'],
  umbra: [S('Sombra de Día', 'Se ha puesto protección', 'perla hielo oro', 'bufanda'), S('Eclipse Total', 'No la mires sin gafas', 'tinta lava oro', 'murcielago aureola'), 'gana'],
  quark: [S('Tostadora', 'Dos rebanadas, modo tenis', 'sangre plata perla', 'bandera'), S('Prototipo Cero', 'El que borraron', 'tinta toxico plata', 'jetpack engranajes'), 'amigo'],
  cuervo: [S('Barón de Verano', 'El ala del sombrero tapa lo justo', 'arena cian melon', 'flotador'), S('Rey sin Trono', 'Lo empeñó', 'uva oro sangre', 'capa medallon'), 'copa'],
  nova: [S('Patio de Recreo', 'Bocadillo incluido', 'lima rosa cian', 'mochila'), S('Punk Estelar', 'Tres acordes y un agujero negro', 'tinta neon plata', 'pinchos'), 'maestria'],
  boreas: [S('Pescador', 'Hoy pican', 'azafran militar perla', 'mochila'), S('Rey del Invierno', 'Ha venido a quedarse', 'hielo plata mar', 'capa hombreras'), 'gana'],
  pipa: [S('Botones de Hotel', 'Subo las maletas. A su ritmo', 'sangre oro perla', 'medallon'), S('Cohete', 'Los pingüinos no vuelan. Este sí', 'plata lava cian', 'jetpack antenas'), 'amigo'],
  nix: [S('Ladrona de Guante Blanco', 'Solo se lleva lo que ganas', 'tinta perla sangre', 'antifaz'), S('Zorro Ártico Real', 'Nueve inviernos, nueve colas', 'uva plata oro', 'corona capa'), 'copa'],
  tundra: [S('Yeti en la Playa', 'Lleva dos minutos y ya se arrepiente', 'melon cian lima', 'flotador'), S('Avalancha', 'Baja por ti', 'mar hielo plata', 'cristales hombreras'), 'maestria'],
  zahra: [S('Escorpión de Feria', 'Tres tiros, un peluche', 'rosa lima cian', 'medallon'), S('Aguijón de Rubí', 'Pica en francés', 'sangre oro tinta', 'pinchos capita'), 'gana'],
  rahim: [S('Mensajero Urgente', 'Entrega en 24 horas. O en 3000 años', 'azafran jean perla', 'mochila'), S('Sol Naciente', 'Cada mañana, el mismo numerito', 'oro lava perla', 'hombreras aureola'), 'amigo'],
  anku: [S('Juez de Silla', 'La balanza ha pitado fuera', 'jean perla sangre', 'bufanda'), S('Noche Eterna', 'Pesa tu corazón y te cobra el envío', 'tinta cian plata', 'capa brazales'), 'copa'],
  kefer: [S('Escarabajo Taxi', 'Bajada de bandera: tres soles', 'oro tinta perla', 'bandera'), S('Joya Viva', 'Tasado en un reino pequeño', 'menta uva cian', 'cristales'), 'maestria'],
  nalani: [S('Surf Nocturno', 'La ola tampoco duerme', 'neon uva cian', 'medallon'), S('Diosa del Volcán', 'No le lleves la contraria en su isla', 'lava tinta oro', 'cristales brazales'), 'gana'],
  moku: [S('Moai de Vacaciones', 'Lleva mil años sin pedir un día', 'melon cian lima', 'flotador gafas'), S('Ídolo de Jade', 'Pulido por cuarenta generaciones', 'oro menta bosque', 'medallon hombreras'), 'amigo'],
};
{ Object.defineProperty(SKINS, 'maximo', { value: TRAJES_H, enumerable: false }); }
export const COMO = { copa: ['Gana una copa con', (d, id) => (d.titles || []).filter((t) => t.me === id).length, 1], gana: ['Gana 12 partidos con', (d, id) => (d.vic || {})[id] || 0, 12], amigo: ['Llega a 4 corazones de amistad con', (d, id) => (((d.mundo || {}).am || {})[id] || 0), 22], maestria: ['Llega a maestría 4 con', (d, id) => (d.mast || {})[id] || 0, 1000] };
export const PRECIO_SKIN = 350;
