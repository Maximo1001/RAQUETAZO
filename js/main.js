// Arranque: crea vista, audio, entrada, interfaz y bucle principal.
import { Musica } from './hist/musica.js';
import { View } from './view.js';
import { UI } from './ui.js';
import { AudioFX } from './audio.js';
import { Controls } from './controls.js';
import { Game } from './game.js';
import { store } from './store.js';
import { menus } from './menupx.js';
menus();

/* global CARGA */
const $ = (i) => document.getElementById(i), S = () => store.d.settings;
// En pantallas táctiles no hay foco visible ni saltos de desplazamiento al abrir un menú
if (matchMedia('(pointer:coarse)').matches) { document.documentElement.classList.add('coarse'); const f = HTMLElement.prototype.focus; HTMLElement.prototype.focus = function () { f.call(this, { preventScroll: true }); }; }
async function boot() {
  try { await Promise.race([Promise.all([document.fonts.load('400 40px "Jersey 10"'), document.fonts.load('400 40px "Pista"'), document.fonts.load('900 40px "PistaXL"'), document.fonts.load('400 14px "DM Mono"')]), new Promise((r) => setTimeout(r, 1500))]).catch(() => {}); } catch (e) { CARGA.mal('No se han podido cargar los personajes. Recarga la página.'); console.error(e); return; }
  let view; try { view = new View($('gl'), S); } catch (e) { CARGA.mal('Tu navegador no puede iniciar gráficos 3D (WebGL). Activa la aceleración por hardware o prueba con otro.'); console.error(e); return; }
  const audio = new AudioFX(); audio.mus9 = new Musica(audio); const ui = new UI(audio), input = new Controls($('gl'), S), input2 = new Controls($('gl'), S, true), game = new Game(view, ui, audio, input); game.input2 = input2; ui.game = game; ui.applySettings();
  const unlock = () => audio.unlock(); addEventListener('pointerdown', (e) => { if (e.pointerType === 'touch' && !input.usedTouch) { input.usedTouch = true; if (game.match && !game.demo) ui.touch(); } unlock(); }, true); addEventListener('keydown', unlock, true);
  input.onPause = () => { if (ui.title) return false; if (ui.hubOn && ui.modal.hidden) return false; if (!ui.modal.hidden && !game.paused) { if (!ui.tut) ui.close(); return true; } return ui.pause(); };
  // Espacio, Intro o clic saltan presentaciones y repeticiones
  const skip = () => { if (game.paused || game.demo || !game.match) return; if (view.replay) { view.endReplay(); return; } if (!input.on) game.skip(); };
  addEventListener('keydown', (e) => { if ((e.code === 'Space' || e.code === 'Enter') && !e.repeat && !(e.target.closest && e.target.closest('button'))) skip(); }); $('gl').addEventListener('pointerdown', skip);
  document.addEventListener('visibilitychange', () => { if (document.hidden && game.match && !game.demo && !game.paused) ui.pause(); if (audio.ctx) document.hidden ? audio.ctx.suspend() : audio.ctx.resume(); });
  // Ritmo fijo: 60 (o 30) imágenes por segundo en pista y 30 en los menús, para no calentar el equipo. Sin foco no se dibuja nada
  let last = performance.now(), due = 0, blur = false; const rect = {}; addEventListener('blur', () => { blur = true; }); addEventListener('focus', () => { blur = false; });
  function loop(t) {
    requestAnimationFrame(loop); if (window.__hold || document.hidden) return; const menu = ui.room || (game.demo && !ui.hist), fps = menu || game.paused || view.lento ? 30 : S().fps, step = 1000 / (blur && menu ? 5 : fps); if (t < due - 2.5) return; due = Math.max(due + step, t);
    const dt = Math.min(.05, Math.max(.001, (t - last) / 1000)); if (!menu && !game.paused) view.tune(t - last, 1000 / fps); last = t;
    if (ui.room) { const st = $('stage'); let r = null; if (st) { const b = st.getBoundingClientRect(); rect.x = b.left; rect.y = b.top; rect.w = b.width; rect.h = b.height; r = rect; } view.frameRoom(dt, r); } else game.update(dt);
  }
  ui.inicio(); requestAnimationFrame(loop); const t0 = performance.now(), open = () => { if (game.running || performance.now() - t0 > 20000) { CARGA.fin(); setTimeout(() => { const L = $('load'); if (!L.classList.contains('cg')) return; L.classList.add('off'); setTimeout(() => { if (L.classList.contains('off')) { L.classList.remove('cg'); L.innerHTML = ''; } }, 600); }, 320); } else setTimeout(open, 60); }; open();
  window.GST = { game, view, ui, audio, input, store };
}
boot();
