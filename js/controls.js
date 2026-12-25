// Entrada: teclado (dos juegos de teclas a la vez, reasignable) y táctil. Entrega acciones sin conocer las reglas del juego.
import { clamp } from './util.js';
export const ACTIONS = [['up', 'Subir a la red'], ['down', 'Atrás'], ['left', 'Izquierda'], ['right', 'Derecha'], ['top', 'Liftado'], ['flat', 'Plano'], ['slice', 'Cortado'], ['drop', 'Dejada'], ['lob', 'Globo'], ['dash', 'Acelerón'], ['tech', 'Técnica elemental'], ['super', 'Súper'], ['pause', 'Pausa']];
export const SHOT_KEYS = ['top', 'flat', 'slice', 'drop', 'lob', 'super', 'tech', 'dash'];
/** Segundo juego fijo: flechas para moverse y fila inferior para tirar */
export const ALT = { ArrowUp: 'up', ArrowDown: 'down', ArrowLeft: 'left', ArrowRight: 'right', KeyZ: 'top', KeyX: 'flat', KeyC: 'slice', KeyV: 'drop', KeyB: 'lob', KeyN: 'tech', ShiftRight: 'dash' };
export const altKey = (a) => Object.keys(ALT).find((k) => ALT[k] === a);
export const keyName = (c) => (!c ? '' : { Space: 'Espacio', ShiftLeft: 'Mayús', ShiftRight: 'Mayús der.', Escape: 'Esc', ArrowUp: '↑', ArrowDown: '↓', ArrowLeft: '←', ArrowRight: '→', ControlLeft: 'Ctrl', AltLeft: 'Alt', Enter: 'Intro', Semicolon: 'Ñ' }[c] || c.replace(/^Key|^Digit/, ''));
/** Dos jugadores en un teclado: mitad izquierda y mitad derecha */
export const TWO = [
  { KeyW: 'up', KeyS: 'down', KeyA: 'left', KeyD: 'right', KeyF: 'top', KeyG: 'flat', KeyV: 'slice', KeyB: 'drop', KeyT: 'lob', KeyR: 'super', KeyE: 'tech', ShiftLeft: 'dash' },
  { ArrowUp: 'up', ArrowDown: 'down', ArrowLeft: 'left', ArrowRight: 'right', KeyJ: 'top', KeyK: 'flat', KeyL: 'slice', KeyM: 'drop', KeyI: 'lob', KeyO: 'super', KeyP: 'tech', ShiftRight: 'dash' }];
export const twoKey = (i, a) => keyName(Object.keys(TWO[i]).find((k) => TWO[i][k] === a));
export class Controls {
  constructor(el, settings, second = false) { this.force = null; this.flip = second ? -1 : 1; this.second = second;
    this.set = settings; this.down = new Set(); this.q = []; this.ax = 0; this.ay = .7; this.on = false; this.selected = 'top'; this.touch = { x: 0, y: 0 }; this.capture = null; this.onPause = null; this.usedTouch = false;
    addEventListener('keydown', (e) => this.key(e, true)); addEventListener('keyup', (e) => this.key(e, false)); addEventListener('blur', () => this.releaseAll()); el.addEventListener('contextmenu', (e) => e.preventDefault());
  }
  act(code) { if (this.force) return this.force[code] || (!this.second && this.set().keys.pause === code ? 'pause' : undefined); if (this.second) return undefined; const K = this.set().keys; return Object.keys(K).find((k) => K[k] === code) || ALT[code]; }
  key(e, d) {
    if (this.capture) { if (d) { e.preventDefault(); const f = this.capture; this.capture = null; f(e.code); } return; }
    if (e.target && /INPUT|SELECT|TEXTAREA/.test(e.target.tagName) && !this.on) return; const a = this.act(e.code);
    if (a === 'pause' && d && !e.repeat && this.onPause) { if (this.onPause()) e.preventDefault(); return; }
    if (!this.on) return; if (a) e.preventDefault(); if (e.ctrlKey || e.metaKey) return;
    if (d) { if (e.repeat) return; this.down.add(e.code); if (SHOT_KEYS.includes(a)) this.press(a); } else this.down.delete(e.code);
  }
  press(s) { if (s !== 'super' && s !== 'tech' && s !== 'dash') this.selected = s; this.q.push({ k: 'down', shot: s }); } release() {}
  releaseAll() { this.down.clear(); } take() { return this.q.shift(); } flush() { this.q.length = 0; } update() {}
  held(a) { if (this.force) { for (const c of this.down) if (this.force[c] === a) return 1; return 0; } const K = this.set().keys; if (this.down.has(K[a])) return 1; for (const c of this.down) if (ALT[c] === a && !Object.values(K).includes(c)) return 1; return 0; }
  get du() { return this.flip * clamp(this.held('right') - this.held('left') + this.touch.x, -1, 1); } get dv() { return this.flip * clamp(this.held('down') - this.held('up') + this.touch.y, -1, 1); }
  resetAim() { this.ax = 0; this.ay = .72; }
  /** La dirección pulsada abre el ángulo; arriba alarga y abajo acorta */
  aimKeys(dt) { const x = this.du, y = this.dv; this.ax = clamp(this.ax + (x ? x * dt * 5.2 : -this.ax * dt * 1.5), -1, 1); this.ay = clamp(this.ay + (y ? -y * dt * 3.2 : (.72 - this.ay) * dt * 2), 0, 1); }
}
