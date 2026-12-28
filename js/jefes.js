// Jefes: duelo por vida en tres fases, cada una con su propia regla sobre la pista. Solo lógica; el dibujo está en jefesv.js.
import { AIRE, predict, setGravity } from './physics.js';
import { clamp, rnd } from './util.js';
const pick = (a) => a[Math.floor(Math.random() * a.length)];
/** id de personaje → arena, título, vida y fases. m: mecánicas activas y su fuerza */
export const JEFES = {
  leviatan: { v: 'agua', f: [
    { n: 'Sube la marea', d: 'Las olas cruzan tu campo y te arrastran. Atraviésalas con el acelerón.', m: { olas: 1 } },
    { n: 'Reflejos', d: 'Ves dos bolas y una es mentira. La de verdad marca el bote.', m: { reflejo: 1 } },
    { n: 'Luna llena', d: 'Olas más seguidas y reflejos a la vez.', m: { olas: 1.5, reflejo: 1 } }] },
  vendaval: { v: 'aire', f: [
    { n: 'Viento de costado', d: 'Cada aletazo dobla la bola y te empuja.', m: { viento: 1 } },
    { n: 'Pluma al viento', d: 'Casi no hay gravedad: la bola flota y bota altísima.', m: { viento: .5, luna: 1 } },
    { n: 'Tornado', d: 'Un remolino te persigue por la pista. No dejes que te levante.', m: { viento: 1.2, tornado: 1 } }] },
  penon: { v: 'tierra', f: [
    { n: 'Paredón', d: 'Una roca tapa parte de la red y te devuelve la bola. Rómpela con un tiro cargado del todo.', m: { muro: 1 } },
    { n: 'Desfiladero', d: 'Dos rocas, y se mueven.', m: { muro: 2, mueve: 1 } },
    { n: 'Derrumbe', d: 'Rocas en la red y pedruscos del cielo. Aléjate de las sombras.', m: { muro: 1, mueve: 1, golpe: 1 } }] },
  dragon: { v: 'fuego', f: [
    { n: 'Aliento', d: 'El suelo se pone al rojo antes de estallar. Quita los pies de ahí.', m: { golpe: 1 } },
    { n: 'Sangre caliente', d: 'La bola arde y cada golpe la acelera.', m: { golpe: 1, turbo: 1 } },
    { n: 'Erupción', d: 'Tres llamaradas seguidas.', m: { golpe: 3 } }] },
  ojo: { v: 'cosmos', f: [
    { n: 'Pozo de gravedad', d: 'Un agujero negro tuerce la bola cuando pasa cerca.', m: { pozo: 1 } },
    { n: 'Apagón', d: 'El ojo se cierra. Solo ves lo que hay cerca de ti y de la bola.', m: { oscuro: 1 } },
    { n: 'Horizonte', d: 'A oscuras y con el pozo encendido.', m: { oscuro: 1, pozo: 1.2 } }] },
  mamut: { v: 'hielo', f: [
    { n: 'Bolas de nieve', d: 'Bajan rodando hacia ti. Apártate o crúzalas con el acelerón.', m: { nieve: 1 } },
    { n: 'Ventisca', d: 'La niebla tapa el otro lado y el viento empuja.', m: { niebla: 1, viento: .7 } },
    { n: 'Alud', d: 'Bolas de nieve de tres en tres.', m: { nieve: 2.2, niebla: .5 } }] },
  duna: { v: 'coloso', f: [
    { n: 'Suelo que cede', d: 'La pista se ladea: bola y piernas se van cuesta abajo.', m: { inclina: 1 } },
    { n: 'Manotazos', d: 'Cuando veas la sombra de una mano, corre.', m: { mano: 1 } },
    { n: 'Tormenta de arena', d: 'La pista se ladea y las manos caen de dos en dos.', m: { inclina: 1, mano: 2 } }] },
};
/** Cataclismo: el ataque enorme de cada jefe. Avisa en el suelo, cae por turnos y siempre deja un hueco. s: orden de caída */
export const CATA = {
  leviatan: { n: 'La gran marea', d: 'Una muralla de agua. Busca el hueco.', s: 'muro' }, vendaval: { n: 'Mil plumas', d: 'Caen en corro a tu alrededor. No te muevas de donde estás.', s: 'corro' },
  penon: { n: 'Media montaña', d: 'Una sí y una no. Colócate entre las sombras.', s: 'dama' }, dragon: { n: 'Lluvia de fuego', d: 'Barre la pista de lado a lado.', s: 'barre' },
  ojo: { n: 'La mirada', d: 'Un rayo cruza la pista. Sal de la línea.', s: 'raya' }, mamut: { n: 'Alud', d: 'Baja por el centro y se abre. Vete a una esquina.', s: 'abre' }, duna: { n: 'Las manos del desierto', d: 'Se cierran sobre ti. Al centro.', s: 'cierra' },
};
export const JEFE_IDS = Object.keys(JEFES);
const HP = { easy: 9, normal: 12, hard: 15, expert: 18 }, CO = { easy: 6, normal: 6, hard: 5, expert: 5 };
export class Jefe {
  constructor(m, id, lv) {
    this.m = m; this.id = id; this.D = JEFES[id]; this.lv = lv; this.f = 0; this.haz = []; this.muros = []; this.n = 0; this.t = 0; this.next = 0; this.ladeo = 0; this.lk = 0; this.golpes = 0; this.hurtN = 0;
    const s = m.score; s.max = [CO[lv] || 6, HP[lv] || 12]; s.hp = [...s.max]; this.hard = { easy: .8, normal: 1, hard: 1.15, expert: 1.3 }[lv] || 1; m.P[1].domK *= .9; { const k = { vendaval: 1.5, mamut: 1.12, duna: 1.15, leviatan: 1.05, penon: .72, dragon: .82 }[id] || 1, L = m.brain[1].L; m.brain[1].L = { ...L, err: L.err * k }; } this.M = this.D.f[0].m;
  }
  get fase() { return this.D.f[this.f]; }
  corte(f) { const h = this.m.score.max[1]; return Math.round(h * (2 - f) / 3); }
  /** Daño del punto: rematar y tocar el punto débil duelen más. Nunca se salta una fase */
  damage(w, how) {
    const m = this.m, s = m.score; if (w) return 1; const L = m.lastShot; let d = 1; if (how === 'winner' && L && (L.fin || L.sup)) d++; if (m.exN) d++; const min = this.corte(this.f); d = Math.min(d, Math.max(1, s.hp[1] - min)); this.last = d; return d;
  }
  /** Tras cada punto: ¿cambia de fase? */
  check() { const s = this.m.score; if (this.f < 2 && s.hp[1] > 0 && s.hp[1] <= this.corte(this.f)) { this.f++; this.M = this.fase.m; s.hp[0] = Math.min(s.max[0], s.hp[0] + 1); const g = this.m.surf.g; setGravity(g * (this.M.luna ? .6 : 1)); this.m.mod = this.M.turbo ? 'turbo' : 'normal'; this.m.brain[1].L = { ...this.m.brain[1].L, err: this.m.brain[1].L.err * .93 }; return true; } return false; }
  point() { this.haz = []; this.golpes = 0; this.t = 0; this.next = 1.1; this.cataOk = 5 + Math.floor(Math.random() * 3); AIRE.x = 0; AIRE.pozo = null; this.lk = 0; this.muros = []; this.n++; }
  end() { this.haz = []; this.muros = []; AIRE.x = 0; AIRE.pozo = null; this.lk = 0; }
  /** Justo antes de cada golpe: las fuerzas cambian aquí, así cada vuelo es coherente de principio a fin */
  pre(p, serve) {
    const M = this.M, m = this.m; if (serve) { AIRE.x = 0; AIRE.pozo = null; return; }
    if (M.viento && p.idx === 1) { const s = Math.random() < .5 ? 1 : -1; AIRE.x = s * rnd(3.5, 6) * M.viento * Math.min(1.1, this.hard); m.emit('viento', { x: AIRE.x }); }
    if (M.inclina && this.golpes % 3 === 0) { this.lk = -(Math.sign(this.lk) || (Math.random() < .5 ? 1 : -1)); AIRE.x = this.lk * 4.2 * this.hard; m.emit('viento', { x: AIRE.x, tilt: 1 }); }
    if (M.pozo && this.golpes % 3 === 0) AIRE.pozo = { x: rnd(-2.6, 2.6), y: 1.9, z: rnd(1, 4.5) * (Math.random() < .5 ? 1 : -1), k: 22 * M.pozo, t: m.now };
    this.golpes++;
  }
  hit(p, r) {
    const M = this.M, m = this.m, P = m.P[0];
    if (M.muro && p.idx === 1 && r.type !== 'serve') { if (!this.muros.length) { const n = M.muro, a = rnd(-2.6, 2.6); for (let i = 0; i < n; i++) this.muros.push({ x: n > 1 ? (i ? 1 : -1) * rnd(1.6, 2.8) : a, w: n > 1 ? .95 : 1.25, h: 2.35, z: -P.side * 1.1, t: m.now, ph: rnd(0, 6), x0: 0 }); this.muros.forEach((q) => { q.x0 = q.x; }); m.emit('jefeMuro', {}); } }
  }
  tick(dt) {
    const m = this.m, M = this.M, p = m.P[0], now = m.now; this.t += dt;
    if (AIRE.x && m.rally > 1) p.x = clamp(p.x + AIRE.x * dt * .20, -9.8, 9.8);
    if (M.mueve) for (const q of this.muros) q.x = clamp(q.x0 + Math.sin((now - q.t) * 1.1 + q.ph) * 1.2, -4, 4);
    if (this.cataOk && m.rally >= this.cataOk && m.lastHitter === 1 && this.t > 2) { this.cataOk = 0; this.cataclismo(); } else if (this.t > this.next && m.rally > 1) this.spawn();
    for (const h of this.haz) {
      if (h.k === 'ola') { h.x += h.v * dt; if (!h.hit && Math.abs(h.x - p.x) < .7) { h.hit = 1; if (p.dashT > 0) m.emit('esquiva', { p }); else { p.slowT = Math.max(p.slowT, .55); h.push = .45; m.emit('jefeDa', { k: 'ola', x: p.x, z: p.z }); } } if (h.push > 0) { h.push -= dt; p.x = clamp(p.x + h.v * .62 * dt, -9.8, 9.8); } if (Math.abs(h.x) > 11) h.off = 1; }
      else if (h.k === 'nieve') { h.z += h.v * dt; h.x += (h.d || 0) * dt; const d = Math.hypot(h.x - p.x, h.z - p.z); if (!h.hit && d < h.r + .42) { h.hit = 1; if (p.dashT > 0) { h.off = 1; m.emit('esquiva', { p, roto: 1, x: h.x, z: h.z }); } else { h.off = 1; this.golpea('nieve', h); } } if (Math.abs(h.z) > 19) h.off = 1; }
      else if (h.k === 'tornado') { const dx = p.x - h.x, dz = p.z - h.z, d = Math.hypot(dx, dz) || 1; h.x += dx / d * h.v * dt; h.z += dz / d * h.v * dt; if (d < .85 && now > (h.cd || 0)) { h.cd = now + 2.2; if (p.dashT > 0) m.emit('esquiva', { p }); else { this.golpea('tornado', h); h.x -= dx / d * 4; h.z -= dz / d * 4; } } }
      else if (!h.done && now >= h.at) { h.done = 1; m.emit('jefeBum', { k: h.k, x: h.x, z: h.z, r: h.r }); if (Math.hypot(h.x - p.x, h.z - p.z) < h.r + .15 && !(p.dashT > 0)) this.golpea(h.k, h); } else if (h.done && now > h.at + .55) h.off = 1;
    }
    if (this.haz.some((h) => h.off)) this.haz = this.haz.filter((h) => !h.off);
  }
  cataclismo() {
    const m = this.m, p = m.P[0], s = p.side, C = CATA[this.id], L = [], X = [-4.8, -2.4, 0, 2.4, 4.8], v0 = clamp(p.v, 5, 13.2), add = (x, dv, t) => L.push([x, clamp(v0 + dv, 1.8, 15.6), t]); let g = X.map((x, i) => [Math.abs(x - p.x) + Math.random() * 2.4, i]).filter((q) => Math.abs(X[q[1]] - p.x) > .9).sort((a, b) => a[0] - b[0])[0][1];
    if (C.s === 'muro') X.forEach((x, i) => { if (i !== g) { add(x, -1.2, 0); add(x, 1.2, .08); } });
    else if (C.s === 'barre') { const d = g > 2 ? 1 : -1; X.forEach((x, i) => { if (i !== g) { const q = d > 0 ? i : 4 - i; add(x, -1.0, q * .17); add(x, 1.4, q * .17 + .08); } }); }
    else if (C.s === 'dama') X.forEach((x, i) => { add(x, i % 2 ? -1.3 : 1.3, (i % 2) * .4); if (i % 2 === 0) add(x, -3.6, .2); });
    else if (C.s === 'corro') for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283; L.push([clamp(p.x + Math.sin(a) * 2.7, -7, 7), clamp(v0 + Math.cos(a) * 2.7, 1.8, 16), i % 2 * .22]); }
    else if (C.s === 'raya') { const d = Math.random() < .5 ? 1 : -1; for (let i = 0; i < 8; i++) L.push([(-6.3 + i * 1.8) * d, clamp(v0 + (i - 3.5 - p.x * d / 1.8 * .5) * .55, 1.8, 16), i * .07]); }
    else if (C.s === 'abre') { add(0, -1.2, 0); add(0, 1.2, .06); for (const q of [-1, 1]) { add(q * 2.3, -1.2, .20); add(q * 2.3, 1.2, .26); } }
    else for (const q of [-1, 1]) { add(q * 6.6, 0, 0); add(q * 4.5, -1.3, .22); add(q * 4.5, 1.3, .28); add(q * 2.5, 0, .5); }
    const lag = 1.5 / (.8 + this.hard * .2); for (const [x, v, t] of L) this.haz.push({ k: 'cata', x, z: v * s, r: 1.18, t: m.now, at: m.now + lag + t }); this.next = Math.max(this.next, this.t + lag + 2); m.emit('cata', { n: C.n, d: C.d, id: this.id });
  }
  /** Una trampa te alcanza: te frena, te quita dominio y te corta la carga */
  golpea(k, h) { const m = this.m, p = m.P[0]; this.hurtN++; p.slowT = Math.max(p.slowT, k === 'tornado' ? .8 : .7); p.downT = Math.max(p.downT, .28); p.chg = 0; p.hurt = m.now; m.dom = clamp(m.dom - .16, -1, 1); m.emit('jefeDa', { k, x: p.x, z: p.z }); void h; }
  spawn() {
    const m = this.m, M = this.M, p = m.P[0], s = p.side, H = this.hard, pl = m.brain[0].plan, q = pl && pl.ok ? { x: pl.u * s, z: pl.v * s } : { x: p.x, z: p.z };
    if (M.olas) { const d = Math.random() < .5 ? 1 : -1; this.haz.push({ k: 'ola', x: -d * 8.6, v: d * (3.9 + H * .7), z: s * 11.5, t: m.now }); this.next = this.t + rnd(2.6, 3.6) / M.olas; m.emit('jefeAvisa', { k: 'ola', d }); }
    if (M.nieve) { const n = M.nieve > 2 ? 3 : 1, x = clamp(p.x + rnd(-1.4, 1.4), -4.5, 4.5); for (let i = 0; i < n; i++) this.haz.push({ k: 'nieve', x: x + (i - (n - 1) / 2) * 2.5, z: s * 1.2, v: s * (4.6 + H * 1.1), d: rnd(-.5, .5), r: .62, t: m.now }); this.next = this.t + rnd(2.1, 3.1); }
    if (M.tornado && !this.haz.length) { this.haz.push({ k: 'tornado', x: rnd(-6, 6), z: s * 17, v: 1.7 + H * .45, t: m.now }); this.next = 1e9; }
    const golpe = (k, n, r, lag) => { for (let i = 0; i < n; i++) { const a = rnd(0, 6.28), o = i === 0 ? rnd(0, .5) : rnd(1.6, 2.7), c = i % 2 ? q : p; this.haz.push({ k, x: clamp(c.x + Math.cos(a) * o, -6, 6), z: clamp((c.z + Math.sin(a) * o) * s, 2, 15.5) * s, r, t: m.now, at: m.now + (lag + i * (M.golpe > 2 ? .34 : .12)) / (.75 + H * .25) }); } m.emit('jefeAvisa', { k }); };
    if (M.golpe) { golpe(this.id === 'penon' ? 'roca' : 'lava', M.golpe > 2 ? 3 : 1, 1.15, 1.0); this.next = this.t + rnd(1.9, 2.8); }
    if (M.mano) { golpe('mano', M.mano, 1.5, 1.15); this.next = this.t + rnd(2.3, 3.2); }
    if (!M.olas && !M.nieve && !M.tornado && !M.golpe && !M.mano) this.next = 1e9;
  }
  /** Rocas junto a la red: devuelven la bola salvo que venga cargada. Devuelve true si la ha parado */
  ball(b) {
    const m = this.m; if (!this.muros.length || m.phase !== 'rally' || m.lastHitter !== 0 || m.bounces) return false;
    for (const q of this.muros) if ((b.pz - q.z) * (b.z - q.z) < 0 && Math.abs(b.x - q.x) < q.w && b.y < q.h) {
      const L = m.lastShot; if (L.chg >= .99 || L.sup || L.fin || L.tech) { this.muros = this.muros.filter((w) => w !== q); m.dom = clamp(m.dom + .12, -1, .99); m.emit('muroRoto', { x: q.x, y: 1.2, z: q.z }); return false; }
      const s = m.P[0].side; b.z = b.pz; b.vz = s * rnd(9.5, 12); b.vx = rnd(-2.2, 2.2) - b.x * .25; b.vy = rnd(3.6, 4.8); b.wx = b.wy = b.wz = 0; b.tech = null; b.sup = null; m.ring = null; m.lastHitter = 1; m.bounces = 0; m.rally++; predict(b, m.surf, m.traj, m.now); const j = Math.max(0, m.traj.b1) * 3, r = { type: 'def', kind: 'fh', speed: 12, target: { x: m.traj.p[j], z: m.traj.p[j + 2] }, pressure: .3, stretch: 0, chg: 0, muro: 1 }; m.lastShot = r; m.brain[1].reactAt = 1e9; m.brain[1].plan = null; m.brain[0].onIncoming(r); m.emit('muroPara', { x: q.x, y: b.y, z: q.z }); return true;
    }
    return false;
  }
}
void pick;
