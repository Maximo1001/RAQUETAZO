// Animaciones de Mesh2Motion (CC0): direcciones de hueso por fotograma, válidas para cualquier cuerpo.
import { getJSON } from './stat.js';
import { MOCAP_C } from './data/fichas.js';
let M = null, W = 52, load = null;
const dec = (s) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new Int16Array(u.buffer); };
export function loadMoves() { return load || (load = getJSON('assets/mo.json').then((j) => { M = {}; W = j.w; for (const k in j.c) { const c = j.c[k]; M[k] = { n: c.n, d: c.d, loop: !!c.l, s: c.s || 0, q: dec(c.q) }; } }).catch((e) => { load = null; throw e; })); }
export const FR = 52;
export const move = (k) => M && M[k];
/** Muestrea el clip en t segundos (o fase 0-1 si ph) y lo suma a out con peso w */
export function sample(c, t, w, out, ph = false) { let f = ph ? t * c.n : c.loop ? (t / c.d) * c.n : Math.min(c.n - 1.001, t / c.d * (c.n - 1)); if (c.loop || ph) f = ((f % c.n) + c.n) % c.n; else f = Math.max(0, f); const i = Math.floor(f), g = f - i, a = i * W, b = (c.loop || ph ? (i + 1) % c.n : Math.min(c.n - 1, i + 1)) * W, k = w * 2 / 32767; for (let j = 0; j < W; j++) out[j] += (c.q[a + j] * (1 - g) + c.q[b + j] * g) * k; }
/** Personalidad: carrera, reposo, punto ganado, victoria y derrota */
export const STYLE = {
  ...MOCAP_C,
  nalani: ['run-female', 'idle-subtle', 'dance-body-roll', 'dance-reach-hip', 'idle-hurt'], moku: ['jog', 'idle-foldarms', 'chest-open', 'attack-ground-pound', 'tired-kneeling'],
  zahra: ['run-female', 'idle-subtle', 'kick-spin', 'dance-reach-hip', 'reject'], rahim: ['sprint', 'idle-foldarms', 'salute', 'victory', 'angry'], anku: ['jog', 'idle-sword', 'bow', 'levitate-idle', 'reject'], kefer: ['jog', 'idle-a', 'yes', 'dance-charleston', 'confused'],
  boreas: ['jog', 'idle-a', 'head-nod', 'victory-fist-pump', 'tired-hunched'], pipa: ['run-anime', 'idle-shakeoff', 'cheer-two-arms', 'dance-simple', 'sit-ground-crying'], nix: ['run-stealth', 'idle-foldarms', 'bow', 'dance-body-roll', 'reject'], tundra: ['sprint', 'idle-a', 'chest-open', 'attack-ground-pound', 'tired-kneeling'],
  marlo: ['jog', 'idle-a', 'head-nod', 'victory-fist-pump', 'tired-hunched'], coral: ['run-female', 'idle-subtle', 'yes', 'dance-reach-hip', 'idle-hurt'], bram: ['jog', 'idle-a', 'clapping', 'cheer-two-arms', 'tired-hunched'], nilo: ['sprint', 'idle-shakeoff', 'dab', 'backflip', 'confused'], sira: ['sprint', 'idle-a', 'chest-open', 'victory', 'angry'], garza: ['jog', 'idle-sword', 'bow', 'salute', 'reject'],
  tao: ['jog', 'idle-subtle', 'head-nod', 'levitate-idle', 'confused'], pluma: ['sprint', 'idle-shakeoff', 'cheer-one-arms', 'dance-arm-pump', 'idle-hurt'], cefiro: ['run-anime', 'idle-subtle', 'bow', 'dance-body-roll', 'reject'], borrego: ['jog', 'idle-a', 'clapping', 'cheer-two-arms', 'tired-hunched'], lia: ['run-anime', 'idle-subtle', 'kick-spin', 'backflip', 'sit-ground-crying'], sopo: ['jog', 'idle-a', 'bow', 'dance-simple', 'kneel'],
  brasa: ['sprint', 'idle-shakeoff', 'chest-open', 'power-burst', 'angry'], fosforo: ['run-anime', 'idle-shakeoff', 'moonwalk', 'dance-arm-pump', 'angry'], drako: ['sprint', 'idle-a', 'victory-fist-pump', 'attack-ground-pound', 'attack-ground-pound'], ceniza: ['run-female', 'idle-subtle', 'yes', 'dance-reach-hip', 'reject'], kagura: ['run-female', 'idle-sword', 'cheer-one-arms', 'dance-charleston', 'angry'], hollin: ['jog', 'idle-subtle', 'salute', 'victory', 'reject'],
  gravo: ['jog', 'idle-a', 'head-nod', 'attack-ground-pound', 'tired-hunched'], sauce: ['run-female', 'idle-subtle', 'bow', 'levitate-idle', 'kneel'], astado: ['sprint', 'idle-a', 'chest-open', 'victory-fist-pump', 'tired-kneeling'], itzel: ['sprint', 'idle-sword', 'cheer-two-arms', 'victory', 'angry'], nono: ['jog', 'fighting-idle', 'dab', 'dance-simple', 'confused'], rita: ['run-female', 'idle-shakeoff', 'head-nod', 'dance-charleston', 'reject'],
  cometa: ['jog', 'idle-a', 'cheer-one-arms', 'moonwalk', 'confused'], mirela: ['run-female', 'idle-subtle', 'bow', 'levitate-idle', 'kneel'], umbra: ['run-stealth', 'idle-shakeoff', 'kick-spin', 'backflip', 'idle-hurt'], quark: ['jog', 'idle-a', 'yes', 'dance-arm-pump', 'sit-ground-crying'], cuervo: ['run-stealth', 'idle-foldarms', 'bow', 'dance-body-roll', 'reject'], nova: ['sprint', 'idle-shakeoff', 'chest-open', 'dance-arm-pump', 'angry'],
};
