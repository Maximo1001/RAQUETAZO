export const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (t) => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
export const damp = (a, b, k, dt) => a + (b - a) * (1 - Math.exp(-k * dt));
export const rnd = (a = 1, b) => (b === undefined ? Math.random() * a : a + Math.random() * (b - a));
export const pick = (a) => a[Math.floor(Math.random() * a.length)];
export function gauss() { let u = 0; while (!u) u = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(6.28318 * Math.random()); }
/** Normal truncada: evita errores absurdos */
export const gaussT = (m = 2.4) => clamp(gauss(), -m, m);
let IC, IM; /** Iconos de la cabeza de todos los personajes: llegan juntos en un archivo. Mapa id → imagen */
export const iconos = () => (IC ??= fetch('assets/ico.json').then((r) => r.json()).then((q) => new Map(Object.entries(q).map(([k, v]) => { const g = new Image(); g.decoding = 'async'; g.src = 'data:image/webp;base64,' + v; return [k, g]; }))).then((m) => (IM = m)).catch((e) => { IC = null; console.warn('iconos', e); return new Map(); }));
/** Dirección del icono de alguien; si aún no han llegado, la del retrato */
export const icono = (id) => (IM && IM.has(id) ? IM.get(id).src : `assets/face/${id}.webp`);
