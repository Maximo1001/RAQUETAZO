import { RASGO } from './data/fichas.js';
// Sala de jefes y carácter de los rivales.
import { store } from './store.js';
import { playerById, ELEMENTS } from './data/players.js';
import { SLAMS, SITE } from './data/venues.js';
import { JEFES, JEFE_IDS } from './jefes.js';
import { caracter, DEBIL, CARACTER } from './data/caracter.js';
import { LEVELS } from './ai.js';
import { ico } from './data/emblemas.js';
import { vivid } from './hud.js';
import { check } from './data/rewards.js';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], LV = ['easy', 'normal', 'hard', 'expert'], MC = ['#d98a4a', '#d8dcec', '#dcf72e', '#8ff0ff'], vz = (id) => `url(${new URL(`assets/arena_${id}.png`, document.baseURI).href})`;
export const sabido = (id) => !!(store.d.weak || {})[id];
export const debiles = () => Object.keys(CARACTER).filter((id) => sabido(id) && !JEFES[id]).length;
export const jefes = {
  /** Línea con el estilo del rival y su punto débil, si ya lo has descubierto */
  estilo(id, corto) { const c = caracter(id), s = sabido(id); const rg = RASGO[id], r1 = rg ? `<div class="supc te" style="--c:#7fe0b0"><b>${rg[0]}</b><span>Rasgo propio · ${rg[1]}</span></div>` : ''; return corto ? `<section class="carac"><h3>${c.n}</h3><p>${c.q}</p><p class="${s ? 'ok' : 'no'}">Punto débil: ${s ? DEBIL[c.d].t.toLowerCase() : 'por descubrir'}</p></section>` : `${r1}<div class="supc te" style="--c:#dcf72e"><b>${c.n}</b><span>Como rival · ${c.q}</span></div><div class="supc te" style="--c:${s ? '#ff5a7a' : '#3d74ea'}"><b>${s ? DEBIL[c.d].t : 'Punto débil sin descubrir'}</b><span>${s ? `Punto débil · ${c.w}` : `Pista · ${DEBIL[c.d].h}`}</span></div>`; },
  /** Tras perder contra alguien cuyo punto débil no conoces */
  pista(r) { if (r.won || r.two || !r.rival || sabido(r.rival)) return ''; const c = caracter(r.rival); return c.d ? `<div class="pista">${ico('charla')}<p><b>Sobre ${playerById(r.rival).name}:</b> ${DEBIL[c.d].h}</p></div>` : ''; },
  jefes(sel) {
    this.menuBg(); const W = store.d.jefes || {}, id = typeof sel === 'string' ? sel : JEFE_IDS.find((k) => !W[k]) || JEFE_IDS[0], p = playerById(id), J = JEFES[id], L = store.d.last, me = playerById(L.me), lv = L.jlv || 'normal', n = JEFE_IDS.filter((k) => W[k]).length;
    this.paint(`<section class="scr arena jfs" style="--im:${vz(J.v)}"><div class="top"><h1>Jefes</h1><span class="stt">${n} de ${JEFE_IDS.length} derrotados</span><button class="btn" data-go="arcade">Volver</button></div><div class="jl">${JEFE_IDS.map((k) => { const q = playerById(k); return `<button data-j="${k}" aria-pressed="${k === id}" style="--c:${ELEMENTS[q.el].col}"><img alt="" src="${this.img[k]}"><b>${q.name}</b><span>${LV.map((_, i) => `<i style="--m:${(W[k] || 0) > i ? MC[i] : '#3d74ea'}"></i>`).join('')}</span></button>`; }).join('')}</div>
      <div class="jd"><div class="jt"><h2>${p.tag} · ${SLAMS[J.v].place}</h2><h1>${p.name}</h1><p>${p.desc}</p><ol class="rul">${J.f.map((f) => `<li><p><b>${f.n}.</b> ${f.d}</p></li>`).join('')}</ol></div><div class="opts"><div class="row"><div style="width:92px;flex:none;--c:${vivid(me)}" class="pl">${this.face(me.id)}</div><div style="flex:1"><h2>${me.name}</h2><span class="mute">${me.tag}</span></div><button class="btn" id="chg">Cambiar</button></div><div class="opt"><span>Dificultad</span><div class="seg">${LV.map((k) => `<button data-l="${k}" aria-pressed="${k === lv}">${LEVELS[k].name}</button>`).join('')}</div></div>${this.estilo(id)}<button class="btn main big" id="go">Pelear</button></div></div></section>`);
    const re = (k, f) => { this.jefes(k); $('.scr', this.el).style.animation = 'none'; const e = $(f, this.el); if (e) e.focus({ preventScroll: true }); }; $$('[data-j]', this.el).forEach((b) => { b.onclick = () => re(b.dataset.j, `[data-j="${b.dataset.j}"]`); }); $$('[data-l]', this.el).forEach((b) => { b.onclick = () => { L.jlv = b.dataset.l; store.save(); re(id, `[data-l="${b.dataset.l}"]`); }; }); $('#chg').onclick = () => this.pick({ title: 'Quién se atreve', cur: me.id, done: (k) => { L.me = k; store.save(); this.jefes(id); }, back: () => this.jefes(id), random: true }); $('#go').onclick = () => this.playJefe(id, lv); if (typeof sel !== 'string') $('#go').focus({ preventScroll: true });
  },
  jefeCfg(id) { const p = playerById(id); return { rival: id, venue: JEFES[id].v, jefe: id, format: 'jefe', bestOf: 1, quick: true, vivo: false, aros: true, head: 'Jefe', sub: p.name }; },
  ganaJefe(id, lv) { const W = store.d.jefes || (store.d.jefes = {}), k = LV.indexOf(lv) + 1, first = !W[id], up = k > (W[id] || 0); if (up) W[id] = k; const s = first ? 80 : up ? 40 : 0; store.d.soles += s; store.save(); return s; },
  playJefe(id, lv) {
    this.game.start({ ...this.jefeCfg(id), me: store.d.last.me, difficulty: lv, back: 'jefes' }, (r) => {
      const p = playerById(id), s = r.won ? this.ganaJefe(id, lv) : 0; this.end(); const L = this.loot(r, lv), nx = JEFE_IDS.find((k) => !(store.d.jefes || {})[k]); this.audio.sting(r.won ? 'title' : 'lose');
      this.paint(`<section class="scr res"><div class="wrap ce"><h2>${p.tag}</h2><h1 class="big ${r.won ? '' : 'bad'}">${r.won ? `¡${p.name} cae!` : 'Aplastado'}</h1><p class="lead">${r.won ? `Te han sobrado ${r.hp[0]} ${r.hp[0] === 1 ? 'corazón' : 'corazones'}.${s ? ` Cobras ${s} soles de recompensa.` : ''}` : `Has llegado a la fase ${r.fase + 1} de 3. Le quedaba un ${Math.round(r.hp[1] / r.max[1] * 100)} % de vida.`}</p>${L}<div class="row c">${r.won && nx ? '<button class="btn main big" id="nx">Siguiente jefe</button>' : `<button class="btn main big" id="ag">${r.won ? 'Repetir' : 'Otra vez'}</button>`}<button class="btn" id="ls">Jefes</button><button class="btn" data-go="menu">Menú</button></div></div></section>`); const on = (i, f) => { const e = $('#' + i); if (e) e.onclick = f; }; on('nx', () => this.jefes(nx)); on('ag', () => this.playJefe(id, lv)); on('ls', () => this.jefes(id)); $('.btn.main', this.el).focus(); this.news(check((i) => this.secreto(i)));
    });
  },
};
void SITE;
