// Primera persona: la cámara a la altura de los ojos, la mirada que persigue la bola sin perder la pista y la raqueta en la mano.
import * as THREE from 'three';
import { Sculpt } from './sculpt.js';
import { charMat } from './px.js';
import { raqSkin } from './data/raqtraje.js';
import { racketGeo, racketMat, stringMat } from './racket.js';
import { CAST } from './data/cast.js';
import { decal } from './fx.js';
import { TRAJ_DT } from './physics.js';
import { clamp, damp, lerp, smooth } from './util.js';
// Posturas de la raqueta delante de los ojos: [x, y, z, cabeceo, giro, ladeo]. La x va hacia el lado del golpe
const REPOSO = [.60, -.46, -1.0, -.42, -.10, -.12], ATRAS = [.86, -.30, -.85, -.30, -.95, -.62], DADA = [.46, -.26, -1.10, -.42, .05, -1.05], FIN = [-.52, -.02, -.95, .10, .85, .85], ALTO = [.42, -.10, -.86, .42, .0, -.12], MARTILLO = [.14, -.10, -1.10, -.95, .0, .05], ABAJO = [-.30, -.50, -.95, -1.5, .3, .5], CORTE0 = [.58, -.02, -.88, .10, -.5, -.55], CORTE1 = [-.24, -.42, -1.0, -.75, .4, -.2];
const mezcla = (a, b, k, o) => { for (let i = 0; i < 6; i++) o[i] = lerp(a[i], b[i], k); return o; };
export class Primera {
  constructor(view, data, gear) {
    this.v = view; this.d = data; const G = this.g = new THREE.Group(), R = this.r = new THREE.Group(), q = racketGeo(gear && gear.racket ? gear.racket : gear && gear.id ? (gear.id === data.id && raqSkin(data.id, gear.skin || 0)) || gear.id : data.id, gear ? gear.coat : null), rm = this.rm = racketMat(), hm = this.hm = charMat({ skinned: false, side: THREE.DoubleSide });
    for (const [a, m] of [[q.g, rm], [q.s, stringMat(q.str)]]) { const e = new THREE.Mesh(a, m); e.frustumCulled = false; R.add(e); }
    // Mano y manga con los colores del personaje
    const b = new Sculpt(), sk = (CAST[data.id] && CAST[data.id].body && CAST[data.id].body.sk) || '#d8986c', ma = data.racket[0], P = 'pelvis', E = (p, r, c, o = {}) => b.ell(P, p, r, c, { sides: 12, n: 8, ...o }); E([0, -.085, .012], [.046, .055, .040], sk, { k: 1 }); for (let i = 0; i < 4; i++) E([.004, -.050 - i * .026, -.034], [.040, .0145, .018], sk, { k: 1, id: 30 + i }); E([-.036, -.045, -.010], [.016, .034, .018], sk, { k: 1, id: 36, r: [0, 0, .4] }); b.tube(P, [[0, -.12, .03], [.02, -.24, .13], [.05, -.42, .30]], [.036, .046, .060], sk, { k: 1, sides: 12, n: 8 }); b.tube(P, [[.012, -.19, .09], [.055, -.45, .33]], [.062, .086], ma, { sides: 14, n: 6 }); b.lathe(P, [.012, -.19, .09], [[-.016, .066], [.016, .066]], data.racket[1], { r: [-.65, 0, 0], sides: 14 });
    const h = this.h = new THREE.Mesh(b.geometry(), hm); h.frustumCulled = false; R.add(h); R.scale.setScalar(.98); G.add(R); view.scene.add(G); G.visible = false; this.k = [...REPOSO]; this.o = [...REPOSO]; this.p = new THREE.Vector3(); this.dir = new THREE.Vector3(0, 0, -1); this.yaw = 0; this.pit = -.1; this.paso = 0; this.ini = true;
    // Marca de adónde ir: aro en el suelo donde hay que esperar la bola
    this.m = decal(2, '#8affc8', .9); view.scene.add(this.m); this.lado = 1;
  }
  dispose() { this.g.removeFromParent(); this.m.removeFromParent(); this.h.geometry.dispose(); this.rm.dispose(); this.hm.dispose(); this.m.material.dispose(); }
  hide() { this.g.visible = this.m.visible = false; this.ini = true; }
  /** Coloca la cámara. p: posición, l: punto al que mira. Devuelve el ángulo */
  mira(dt, m, p, l) {
    const v = this.v, a = m.yo, s = a.side, b = m.ball, asp = v.w / v.h, alto = clamp(a.data.height / 188 * 1.86, 1.62, 2.1), viva = b.live || m.phase === 'toss';
    // Los ojos van algo por detrás de los hombros: así la bola se ve hasta el momento del golpe
    p.set(a.x, alto - (a.dive ? .5 : 0) - (a.sliding > .4 ? .12 : 0), a.z + s * 1.25); this.paso += Math.hypot(a.vx, a.vz) * dt * 1.5; p.y += Math.sin(this.paso * 2) * Math.min(.028, Math.hypot(a.vx, a.vz) * .005);
    // Mirada: parte del centro de la pista rival y se deja llevar por la bola, con topes para que el suelo siempre se vea
    const cx = -p.x * s, cz = 13 + a.v * .35, y0 = Math.atan2(cx * .62, cz); let y = y0, q = -.085;
    if (viva) { const dx = (b.x - p.x) * s, dz = Math.max(.9, (p.z - b.z) * s), h = Math.hypot(dx, dz), yb = Math.atan2(dx, dz), qb = Math.atan2(b.y - p.y, Math.max(2.2, h)), cerca = clamp((9 - h) / 7, 0, 1); y = lerp(y0, yb, .55 + cerca * .15); y = clamp(y, y0 - .52, y0 + .52); q = clamp(lerp(q, qb, .62), -.30, .24); }
    const k = this.ini ? 1 : 1 - Math.exp(-dt * (viva ? 8.5 : 3)); this.yaw += (y - this.yaw) * k; this.pit += (q - this.pit) * k; this.ini = false; const c = Math.cos(this.pit); l.set(p.x + Math.sin(this.yaw) * c * 10 * s, p.y + Math.sin(this.pit) * 10, p.z - Math.cos(this.yaw) * c * 10 * s);
    return (asp < 1 ? 74 : asp < 1.5 ? 58 : 50) - (m.slow > 0 ? 5 : 0) + Math.min(5, a.dashT > 0 ? 5 : 0);
  }
  /** Raqueta en la mano: espera, armado, golpe y salida */
  paso_(dt, m) {
    const a = m.yo, br = a.br, now = m.now + m.acc, w = a.swing, c = this.v.cam, H = a.hand, K = this.k; this.g.visible = true; this.g.position.copy(c.position); this.g.quaternion.copy(c.quaternion); let sx = this.lado, vel = 14;
    if (w) {
      sx = w.kind === 'serve' ? H : (w.kind === 'fh' ? 1 : -1) * H; const u = now - w.tc, arriba = w.kind === 'serve' || w.shot === 'smash', corte = ['slice', 'drop'].includes(w.shot), A0 = arriba ? ALTO : corte ? CORTE0 : ATRAS, A1 = arriba ? MARTILLO : DADA, A2 = arriba ? ABAJO : corte ? CORTE1 : FIN; if (u < 0) mezcla(A0, A1, smooth(clamp(1 + u / .13, 0, 1)), K); else mezcla(A1, A2, smooth(clamp(u / .16, 0, 1)), K); if (u > .34) mezcla(A2, REPOSO, smooth(clamp((u - .34) / .3, 0, 1)), K); vel = 60;
    } else if (m.score.server === a.idx && (m.phase === 'serve' || m.phase === 'toss')) { sx = H; mezcla(REPOSO, ALTO, m.phase === 'toss' ? smooth(clamp((now - (m.toss ? m.toss.t0 : now)) / .5, 0, 1)) : .12, K); }
    else { const k = a.prep || 0; if (k > .1) sx = (a.prepSide || 1) * H; mezcla(REPOSO, ATRAS, smooth(k), K); }
    if (sx !== this.lado && !w) { this.lado += Math.sign(sx - this.lado) * Math.min(Math.abs(sx - this.lado), dt * 14); } else this.lado = sx;
    const e = 1 - Math.exp(-dt * vel), O = this.o, L = this.lado, asp = this.v.w / this.v.h, ab = clamp(asp / 1.7, .42, 1.05); for (let i = 0; i < 6; i++) { const t = i === 0 || i > 3 ? K[i] * L : K[i]; O[i] += (t - O[i]) * e; }
    const bal = Math.sin(this.paso) * .012, R = this.r; R.position.set(O[0] * ab + bal, O[1] + Math.abs(bal) * .8 - (a.dashT > 0 ? .05 : 0), O[2]); R.rotation.set(O[3], O[4], O[5], 'YXZ'); this.h.scale.x = H;
    // Aro de espera: solo cuando la bola viene hacia ti y todavía hay tiempo de moverse
    const pl = br && br.plan, on = m.phase === 'rally' && br && br.has && pl && !a.swing; this.m.visible = !!on; if (on) { const s = a.side, x = pl.u * s, z = pl.v * s, d = Math.hypot(x - a.x, z - a.z); this.m.position.set(x, .014, z); this.m.scale.setScalar(.62 + Math.min(.5, d * .12)); this.m.u.t.value = this.v.t; this.m.u.c.value.set(d < .9 ? '#8affc8' : '#ffcf5e'); }
  }
  /** Dónde está la bola si se sale de la pantalla: [x, y, giro] o null */
  flecha(m) { const b = m.ball, v = this.v; if (!b.live || m.phase !== 'rally') return null; const q = this.p.set(b.x, b.y, b.z).project(v.cam), at = q.z > 1; let x = q.x, y = q.y; if (!at && Math.abs(x) < .97 && Math.abs(y) < .95) return null; if (at) { x = -x; y = -Math.abs(y); } const k = Math.max(Math.abs(x) / .90, Math.abs(y) / .80, 1e-3); x /= k; y /= k; return [(x + 1) / 2, (1 - y) / 2, Math.atan2(x, y)]; }
}
void TRAJ_DT; void damp;
