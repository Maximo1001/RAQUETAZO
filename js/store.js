// Persistencia en localStorage (tolerante a fallos).
import { isPlayer } from './data/players.js';
const KEY = 'raketazo.v1';
export const DEFAULTS = {
  settings: {
    quality: 'media', scale: 1, fps: 60, master: .8, sfx: .9, amb: .6, music: .35, musicOn: true, difficulty: 'normal', pace: 'normal', assist: 'soft', intro: true, supers: true,
    effects: true, clima: 'cambia', reticle: true, aros: true, vivo: true, replays: true, shake: true,
    keys: { up: 'KeyW', down: 'KeyS', left: 'KeyA', right: 'KeyD', top: 'KeyJ', flat: 'KeyK', slice: 'KeyL', drop: 'KeyI', lob: 'KeyO', dash: 'ShiftLeft', tech: 'KeyE', super: 'Space', pause: 'Escape' },
  },
  last: { me: 'pluma', rival: 'coral', venue: 'agua', difficulty: 'normal', bestOf: 1, format: 'flash', doble: false, pareja: '', rival2: '', coop: false },
  tournament: null, history: [], titles: [], gear: { owned: [], equip: null },
  career: { played: 0, won: 0, pointsWon: 0, pointsPlayed: 0, aces: 0, df: 0, winners: 0, ue: 0, perfect: 0, topServe: 0, longest: 0, supers: 0, byPlayer: {} },
  tutorial6: false, king: { best: 0, bestBy: null }, retos: {}, corona: { run: null, won: [] }, viaje: { s: {} },
  soles: 0, mast: {}, skins: {}, bag: {}, ach: {}, eq: { trail: null, ball: null, cele: null, coat: '' }, daily: { last: '', n: 0, streak: 0 }, arc: { bloques: { best: 0, lv: 0 }, dianas: { best: 0 }, soles: { best: 0 } }, cup: null,
  tot: { play: 0, win: 0, zero: 0, back: 0, aros: 0, zonas: 0, counters: 0, fins: 0, supers: 0, techs: 0, clash: 0, saves: 0, rosca: 0, dives: 0, by: {} }, v11: false,
};
const clone = (o) => JSON.parse(JSON.stringify(o));
function merge(a, b) {
  for (const k in b) {
    if (b[k] && typeof b[k] === 'object' && !Array.isArray(b[k]) && a[k] && typeof a[k] === 'object' && !Array.isArray(a[k])) merge(a[k], b[k]);
    else a[k] = b[k];
  }
  return a;
}
let data = clone(DEFAULTS), ok = true;
try { const raw = localStorage.getItem(KEY); if (raw) merge(data, JSON.parse(raw)); } catch { ok = false; }
// Partidas guardadas con el plantel antiguo
if (!isPlayer(data.last.me)) data.last.me = 'pluma'; if (!isPlayer(data.last.rival)) data.last.rival = 'coral'; if (data.tournament && /"me":"(\w+)"/.test(JSON.stringify(data.tournament)) && ![data.tournament.me, ...(JSON.stringify(data.tournament).match(/"rival":"(\w+)"/g) || []).map((x) => x.slice(9, -1)), ...((data.tournament.rounds || [])[0] || []), ...(data.tournament.groups || []).flat()].every(isPlayer)) data.tournament = null;
// Lo ganado antes de la versión 11 cuenta para los totales
if (!data.v11) { data.v11 = true; data.tot.win = Math.max(data.tot.win, data.career.won || 0); data.tot.play = Math.max(data.tot.play, data.career.played || 0); for (const k in data.career.byPlayer) if (data.career.byPlayer[k].w && isPlayer(k)) data.tot.by[k] = 1; data.tot.supers = data.career.supers || 0; data.tot.fins = data.career.fins || 0; data.tot.saves = data.career.saves || 0; }
export const store = {
  get d() { return data; },
  get works() { return ok; },
  save() { try { localStorage.setItem(KEY, JSON.stringify(data)); ok = true; } catch { ok = false; } },
  resetProgress() {
    const s = data.settings; data = clone(DEFAULTS); data.v11 = true; data.settings = s; this.save();
  },
  resetSettings() { data.settings = clone(DEFAULTS.settings); this.save(); },
};
