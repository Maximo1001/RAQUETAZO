// Juegos de precisión sobre la misma física: Rompebloques y Dianas. Al otro lado no hay rival: la pared devuelve la bola.
import { Match, DT } from './match.js';
import { step, predict, SUB, speedOf } from './physics.js';
import { strike } from './shots.js';
import { clamp, rnd } from './util.js';
export const WALL = { z: -4.2, w: .92, h: .72, y: .14, cols: 9, rows: 4 };
/** Muros: 1 ladrillo, 2 acero (dos golpes), 3 basalto (tres), o oro, b bomba */
const M = [
  '....o....|..11111..|..11111..|.........', '1.1.1.1.1|.1.1b1.1.|1.1.1.1.1|.........', '..o...o..|.1111111.|.11b1b11.|..11111..', '222...222|111...111|11b.o.b11|111...111',
  '....2....|...2b2...|..21112..|.2111112.', 'o1111111o|1.......1|1..222..1|1..2b2..1', '1b1b1b1b1|.........|222222222|1111o1111', '33.....33|3b1111 b3|311oo 113|311111113',
  '2.2.2.2.2|.3.3.3.3.|2.b.o.b.2|.2.2.2.2.', '..33333..|.3b2o2b3.|.3222223.|..33333..', '222222222|2o2222 o2|22b222b22|333333333', '3b3b3b3b3|b3o3b3o3b|3b3b3b3b3|222222222',
];
const nope = () => {};
export class Arcade extends Match {
  constructor(cfg) {
    super({ ...cfg, bestOf: 1, format: 'king', vivo: false, aros: false }); this.arc = cfg.arc; this.score.server = 1; this.brain[1] = { in: null, L: null, newPoint: nope, onIncoming: nope, onOwnHit: nope, update: nope, noteUserError: nope }; this.all[1].br = this.brain[1]; this.pt = 0; this.combo = 0; this.best = 0; this.lv = cfg.lv || 1; this.lives = 3; this.time = 75; this.broke = 0; this.blocks = []; this.over = false;
    if (this.arc === 'bloques') this.build(); else { this.tg = []; this.tn = 0; for (let i = 0; i < 3; i++) this.newTarget(); }
  }
  // ---- Contenido ----
  build() {
    const S = M[(this.lv - 1) % M.length].split('|'), up = Math.floor((this.lv - 1) / M.length); this.blocks = []; S.forEach((r, j) => { for (let i = 0; i < WALL.cols; i++) { const c = r[i]; if (!c || c === '.' || c === ' ') continue; const n = +c || 1; this.blocks.push({ k: c === 'o' ? 'oro' : c === 'b' ? 'bomba' : 'ladrillo', hp: Math.min(3, (+c ? n + up : 1)), x: (i - (WALL.cols - 1) / 2) * WALL.w, y: WALL.y + (3 - j + .5) * WALL.h, row: j, col: i, t: this.now }); } }); this.ver = (this.ver || 0) + 1;
  }
  newTarget() { const k = this.tn++, gold = k % 7 === 6, sm = k % 3 === 2; let x, y, n = 0; do { x = rnd(-3.6, 3.6); y = rnd(1.0, 2.5); } while (n++ < 30 && this.tg.some((q) => Math.hypot(q.x - x, q.y - y) < 1.7)); this.tg.push({ x, y, x0: x, r: gold ? .62 : sm ? .68 : .92, gold, v: k < 4 ? 0 : rnd(.5, .9 + Math.min(1.1, k * .04)) * (Math.random() < .5 ? 1 : -1), t: this.now }); this.ver = (this.ver || 0) + 1; }
  // ---- Punto ----
  setupPoint(instant) {
    this.P.forEach((p) => { p.swing = null; p.prep = 0; p.mood = null; p.pose = 'ready'; p.dashT = p.slowT = p.downT = 0; p.dive = null; p.chg = 0; p.techOn = false; p.dashN = Math.min(p.dashM, p.dashN + 1); });
    const p = this.P[0], q = this.P[1]; p.goal = { u: 0, v: 12.3 }; q.x = 0; q.z = -9; q.stop(); if (instant) { p.u = 0; p.v = 12.3; p.stop(); } this.dom = 0; this.broken = this.chance = -1; this.phase = 'setup'; this.t = 0; this.rally = 0; this.lastShot = null; this.serveFlight = false; this.brain[0].newPoint(); const b = this.ball; b.live = false; b.x = b.px = 0; b.y = b.py = 1.4; b.z = b.pz = WALL.z - .3; b.vx = b.vy = b.vz = b.wx = b.wy = b.wz = 0; b.sup = b.tech = null;
  }
  beginServe() { this.phase = 'serve'; this.t = 0; this.P[0].goal = null; this.P[0].stop(); this.emit('serveReady', { server: 1 }); }
  updateServe(dt) { this.P[0].move(0, 0, false, dt, this.surf); if (this.t > .55) { this.phase = 'rally'; this.ball.live = true; this.reply(1); } }
  /** Devolución de la pared: más rápida y más abierta con el nivel */
  reply(first) {
    const p = this.P[1], b = this.ball, L = this.arc === 'bloques' ? this.lv - 1 + this.rally * .04 : (75 - this.time) / 14, k = clamp(L / 7, 0, 1); p.x = b.x + .8; p.z = Math.min(b.z, WALL.z) - .42; b.y = Math.max(.55, Math.min(1.7, b.y)); b.z = Math.min(b.z, WALL.z); p.swing = null; const tu = first ? rnd(-.3, .3) : clamp(rnd(-1, 1) * (.42 + .5 * k), -.95, .95), type = first ? 'top' : ['top', 'top', 'slice', 'flat'][Math.floor(Math.random() * (k > .15 ? 4 : 2))];
    b.vx = b.vy = b.vz = 0; const r = strike(p, b, { type, kind: 'fh', tu, td: rnd(.45, .9), power: .1 + k * .75, dev: 0, stretch: 0, run: 0, pace: 16, errMul: .05, k: .66 + k * .28, chg: 0, heat: 0 }); this.afterHit(p, r, { tu }); this.emit('wallHit', { x: b.x, y: b.y, z: b.z, r });
  }
  pushDom() {}
  // ---- Impactos ----
  /** La bola del jugador cruza el plano de la pared */
  cross(x, y) {
    const s = this.lastShot || {}; if (this.arc === 'dianas') return this.shoot(x, y, s); const L = this.blocks, n = L.length, tol = n <= 2 ? 4 : n <= 5 ? 1.5 : .62, D = (b) => Math.hypot(Math.max(0, Math.abs(b.x - x) - WALL.w / 2), Math.max(0, Math.abs(b.y - y) - WALL.h / 2)); let best = null, bd = tol; for (const b of L) { const d = D(b); if (d < bd) { bd = d; best = b; } }
    if (!best) { this.combo = 0; this.emit('arc', { k: 'gap', x, y, z: WALL.z }); return; }
    const hit = new Set([best]), pow = s.sup ? 3 : 1; if (s.sup) L.forEach((b) => { if (Math.hypot(b.x - best.x, b.y - best.y) < 1.55) hit.add(b); }); else if (s.tech) L.forEach((b) => { if (b.row === best.row && Math.abs(b.col - best.col) < 2) hit.add(b); }); else if ((s.chg || 0) >= .99) { const o = L.filter((b) => b !== best).sort((a, b) => Math.hypot(a.x - best.x, a.y - best.y) - Math.hypot(b.x - best.x, b.y - best.y))[0]; if (o && Math.hypot(o.x - best.x, o.y - best.y) < 1.2) hit.add(o); }
    this.combo++; const Q = [...hit]; while (Q.length) { const b = Q.shift(); b.hp -= pow; if (b.hp > 0) { this.pt += 20; b.t = this.now; this.emit('arc', { k: 'crack', b }); continue; } const i = L.indexOf(b); if (i < 0) continue; L.splice(i, 1); this.broke++; const g = 50 * Math.min(8, this.combo) * (b.k === 'oro' ? 4 : 1); this.pt += g; this.emit('arc', { k: 'break', b, g }); if (b.k === 'bomba') L.forEach((q) => { if (Math.hypot(q.x - b.x, q.y - b.y) < 1.4 && !Q.includes(q)) Q.push(q); }); if (b.k === 'oro') { if (this.lives < 3) { this.lives++; this.emit('arc', { k: 'heart', b }); } } }
    this.ver++; this.best = Math.max(this.best, this.combo); if (!L.length) { this.pt += 500 + this.lv * 100; this.phase = 'dead'; this.t = 0; this.dead = { t: 1.9, next: 1 }; this.P[0].mood = { k: 'happy', t: this.now }; this.brain[0].has = false; this.emit('arc', { k: 'clear', lv: this.lv }); }
  }
  shoot(x, y, s) {
    let b = null, bd = 1e9; const R = 1 + (s.sup ? .8 : (s.chg || 0) >= .99 ? .35 : .2); for (const q of this.tg) { const d = Math.hypot(q.x - x, q.y - y) / (q.r * R); if (d < 1 && d < bd) { bd = d; b = q; } } if (!b) { this.combo = 0; this.emit('arc', { k: 'gap', x, y, z: WALL.z }); return; }
    this.combo++; this.best = Math.max(this.best, this.combo); const g = (bd < .36 ? 150 : bd < .68 ? 100 : 60) * (b.gold ? 3 : 1) * Math.min(6, this.combo); this.pt += g; this.broke++; if (b.gold) this.time += 4; this.tg.splice(this.tg.indexOf(b), 1); this.emit('arc', { k: 'target', b, g, c: bd < .36, x, y }); this.newTarget();
  }
  // ---- Bola ----
  moveBall(dt) {
    const b = this.ball, n = Math.round(dt / SUB); for (let i = 0; i < n; i++) {
      const z0 = b.z, mine = this.phase === 'rally' && this.lastHitter === 0, ev = step(b, SUB, this.surf); if (mine && z0 > WALL.z && b.z <= WALL.z) { this.cross(b.x, b.y); if (this.phase === 'rally') this.reply(); return; }
      if (ev === 'bounce') this.onBounce(); else if (ev === 'net' || ev === 'cord') { this.emit('net', { cord: ev === 'cord', v: speedOf(b), x: b.x }); predict(b, this.surf, this.traj, this.now); if (ev === 'net' && this.phase === 'rally') { if (this.lastHitter === 0) this.lose('net'); else { this.phase = 'dead'; this.t = 0; this.dead = { t: .5 }; } } } else if (ev === 'wall' && this.phase === 'rally') { if (this.lastHitter === 0) this.lose('out'); else this.lose('miss'); }
    }
  }
  onBounce() {
    const b = this.ball; this.bounces++; this.emit('bounce', { x: b.x, z: b.z, v: Math.abs(b.vy), n: this.bounces, sx: b.vx, sz: b.vz }); if (this.phase !== 'rally') return;
    if (this.lastHitter === 0) { if (b.z > 0) this.lose('net'); else if (this.bounces === 2) { const hit = b.z < -1.5; if (hit) { this.cross(b.x, WALL.y + .3); if (this.phase === 'rally') this.reply(); } else this.lose('net'); } } else if (this.bounces === 2) this.lose('miss');
  }
  endPoint() { this.lose('miss'); }
  lose(how) {
    if (this.phase !== 'rally') return; this.longest = Math.max(this.longest, this.rally); this.phase = 'dead'; this.t = 0; this.combo = 0; this.P[0].supOn = false; if (this.arc === 'bloques') { this.lives--; if (this.lives < 1) this.over = true; } else this.time = Math.max(0, this.time - 3); this.dead = { t: this.over ? 1.6 : 1 }; this.P[0].mood = { k: this.over ? 'sad' : 'meh', t: this.now }; this.emit('arc', { k: 'lose', how, over: this.over });
  }
  tick(dt) {
    if (this.arc === 'dianas' && !this.over) { for (const q of this.tg) if (q.v) { q.x += q.v * dt; if (Math.abs(q.x) > 3.8) { q.x = 3.8 * Math.sign(q.x); q.v *= -1; } for (const o of this.tg) if (o !== q && Math.abs(o.y - q.y) < 1.5 && Math.abs(o.x - q.x) < (o.r + q.r) * 1.02 && (o.x - q.x) * q.v > 0) q.v *= -1; } if (this.phase === 'rally' || this.phase === 'serve') { const s = Math.ceil(this.time); this.time = Math.max(0, this.time - dt / this.scale); if (this.time < 10 && Math.ceil(this.time) !== s) this.emit('arc', { k: 'tick' }); if (this.time <= 0) { this.over = true; this.longest = Math.max(this.longest, this.rally); this.phase = 'dead'; this.t = 0; this.dead = { t: 1.6 }; this.P[0].mood = { k: 'happy', t: this.now }; this.emit('arc', { k: 'time' }); } } }
    if (this.phase === 'dead') { this.now += dt; this.t += dt; const p = this.P[0]; p.tickDash(dt); p.move(0, 0, false, dt, this.surf); if (!this.dead.next && !this.over) this.moveBall(dt); if (p.swing && this.now > p.swing.tc + .75) p.swing = null; if (p.dive && this.now > p.dive.t + .8) p.dive = null; if (this.t > this.dead.t) { if (this.over) { this.phase = 'wait'; this.emit('arcOver'); } else { if (this.dead.next) { this.lv++; this.build(); this.emit('arc', { k: 'level', lv: this.lv }); } this.setupPoint(); } } return; }
    super.tick(dt);
  }
  applySides() { this.P[0].side = 1; this.P[1].side = -1; }
}
void DT;
