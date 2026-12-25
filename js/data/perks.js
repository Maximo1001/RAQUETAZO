// Bendiciones: ventajas que se eligen entre partidos y duran hasta el final de la copa.
/** f(p, m, o): p = quien la lleva, o = su rival */
export const PERKS = {
  pies: { n: 'Botas de viento', d: 'Corres un 10 % más rápido.', i: 'pies', c: '#8ae0ff', f: (p) => { p.speedMul *= 1.1; } },
  carga: { n: 'Muñeca rápida', d: 'Los tiros se cargan en la mitad de tiempo.', i: 'carga', c: '#ffb040', f: (p) => { p.cg = 2; } },
  ariete: { n: 'Ariete', d: 'Rompes al rival un tercio antes.', i: 'ariete', c: '#ff6a4a', f: (p) => { p.domK = 1.35; } },
  chispa: { n: 'Chispa previa', d: 'Empiezas cada partido con el súper al 60 %.', i: 'chispa', c: '#ffd23a', f: (p) => { p.sup = Math.max(p.sup, .6); } },
  eco: { n: 'Eco', d: 'Después de un súper conservas el 40 % de la barra.', i: 'eco', c: '#b48aff', f: (p) => { p.keep = .4; } },
  cano: { n: 'Cañón', d: 'Tu saque sale mucho más rápido y más preciso.', i: 'cano', c: '#ff8a7a', f: (p) => { p.st = { ...p.st, srv: p.st.srv + 26 }; } },
  brazo: { n: 'Brazo largo', d: 'Llegas a bolas medio metro más lejos y te tiras más lejos.', i: 'brazo', c: '#7fd06a', f: (p) => { p.rx = .5; } },
  sabio: { n: 'Sabio del chi', d: 'Tu técnica elemental cuesta la mitad.', i: 'sabio', c: '#4fe6f0', f: (p) => { p.tc *= .5; } },
  tercera: { n: 'Tercera zancada', d: 'Un acelerón más y se recuperan antes.', i: 'tercera', c: '#e8f7ff', f: (p) => { p.dashM += 1; p.dashN = p.dashM; p.dashK = 1.5; } },
  escudo: { n: 'Escudo', d: 'El primer punto que pierdas en cada partido no cuenta.', i: 'escudo', c: '#6ab0ff', f: (p) => { p.shield = 1; } },
  salida: { n: 'Pole', d: 'Empiezas cada partido con un punto a favor.', i: 'salida', c: '#ffd978', f: (p, m) => { m.score.pts[p.idx]++; } },
  aros: { n: 'Lluvia de aros', d: 'Sale un aro en cada bola y llena el doble.', i: 'aros', c: '#ff8ad0', f: (p) => { p.ringK = 2; } },
  jardin: { n: 'Jardín salvaje', d: 'La zona viva del campo rival es mucho más grande.', i: 'jardin', c: '#8ed88a', f: (p) => { p.zoneK = 1.6; } },
  barro: { n: 'Barro ajeno', d: 'El rival corre un 9 % más lento.', i: 'barro', c: '#c08a5a', f: (p, m, o) => { o.speedMul *= .91; } },
  sed: { n: 'Sed de chi', d: 'La barra de súper se llena un 70 % más rápido.', i: 'sed', c: '#ff5aa8', f: (p) => { p.gain = (p.gain || 1) * 1.7; } },
  rosca: { n: 'Filo', d: 'Los tiros a las líneas casi nunca se van fuera y salen más rápidos.', i: 'rosca', c: '#f4ecd8', f: (p) => { p.edge = 1; } },
  frio1: { n: 'Aliento corto', d: 'Corre un 5 % más lento y empieza sin barra.', i: 'barro', c: '#8ac8e8', oculto: 1, f: (p) => { p.speedMul *= .95; p.sup = 0; } },
  frio2: { n: 'Helado', d: 'Corre un 11 % más lento y la barra se llena despacio.', i: 'barro', c: '#d8f0ff', oculto: 1, f: (p) => { p.speedMul *= .89; p.sup = 0; p.gain = (p.gain || 1) * .65; } },
};
export const PERK_IDS = Object.keys(PERKS).filter((k) => !PERKS[k].oculto);
/** Tres distintas que no lleves ya */
export const offer = (have, n = 3) => { const l = PERK_IDS.filter((k) => !have.includes(k)); for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } return l.slice(0, n); };
export const bless = (m, i, ids) => (ids || []).forEach((k) => PERKS[k] && PERKS[k].f(m.P[i], m, m.P[1 - i]));
/** Iconos de 12×12: cada letra es un color. a = color propio, w = crema, k = tinta, d = tono oscuro */
const ART = {
  pies: '............|....aa......|....aaw.....|....aaw.....|w...aaw..w..|.ww.aaa.....|...waaaaa...|www.aaaaaaa.|....aawwwww.|..w.kkkkkkk.|............|............',
  carga: '............|.....aa.....|....aaaa....|...aa..aa...|..aa....aa..|..a..ww..a..|..a..ww..a..|..aa....aa..|...aa..aa...|....aaaa....|.....aa.....|............',
  ariete: '............|............|ww........a.|waa......aa.|waaaaaaaaaaa|waaaaaaaaaaa|waaaaaaaaaaa|waa......aa.|ww........a.|............|............|............',
  chispa: '......aa....|.....aaw....|....aaw.....|...aaw......|..aaaaaaa...|..wwwaaaw...|....aaaw....|....aaw.....|...aaw......|...aw.......|...w........|............',
  eco: '............|....aaaa....|..aa....aa..|.a..wwww..a.|.a.w....w.a.|a..w.aa.w..a|a..w.aa.w..a|.a.w....w.a.|.a..wwww..a.|..aa....aa..|....aaaa....|............',
  cano: '............|.........aa.|.......aaaa.|.....aaaaaw.|...aaaaaaw..|..aaaaaaw...|..aaaaaw....|.kkaaaw.....|k..kaw......|k..k........|.kk.........|............',
  brazo: '............|.a..........|aaa......w.w|aaaaaaaa.w.w|.aaaaaaaaaaa|..www...aaaa|.........aaa|........a.a.|............|............|............|............',
  sabio: '............|.....aa.....|....a..a....|...a.ww.a...|..a.w..w.a..|.a..w..w..a.|.a..wwww..a.|..a......a..|...a.kk.a...|....akka....|.....aa.....|............',
  tercera: '............|a..a..a.....|aa.aa.aa....|.aa.aa.aa...|..aa.aa.aa..|...aaaaaaww.|...aaaaaaww.|..aa.aa.aa..|.aa.aa.aa...|aa.aa.aa....|a..a..a.....|............',
  escudo: '............|.aaaa..aaaa.|.awwwaaaaaa.|.awwaaaaaaa.|.awaaaaaaaa.|.awaaaaaaaa.|..aaaaaaaa..|..aaaaaaaa..|...aaaaaa...|....aaaa....|.....aa.....|............',
  salida: '............|..k.........|..kwakawak..|..kawakawa..|..kwakawak..|..kawakawa..|..kwakawak..|..k.........|..k.........|..k.........|.kkk........|............',
  aros: '............|....aaaa....|..aaawwaaa..|..aa....aa..|.aa......aa.|.aa......aa.|.aa......aa.|..aa....aa..|..aaa..aaa..|....aaaa....|............|............',
  jardin: '............|.....aa.....|..aa.aa.aa..|..aaawwaaa..|...awwwwa...|..aaawwaaa..|..aa.aa.aa..|.....aa.....|..kk.k.kk...|...kkkkk....|.....k......|............',
  barro: '............|............|....w.......|....w..w....|...aa..w....|..aaaa.aa...|.aaaaaaaaaa.|aaaawaaaaaaa|aaaaaaawaaaa|.aaaaaaaaaa.|............|............',
  sed: '............|.....aa.....|.....aa.....|....aaaa....|...aaaaaa...|...awaaaa...|..awwaaaaa..|..awaaaaaa..|..aaaaaaaa..|...aaaaaa...|....aaaa....|............',
  rosca: '..........aa|.........aaw|........aaw.|.......aaw..|......aaw...|.....aaw....|....aaw.....|.k.aaw......|..kaw.......|..kk........|.k..k.......|k...........',
};
export const icon = (id, col, art = ART) => { const g = art[id] || art.aros, R = g.split('|'); let h = ''; R.forEach((r, y) => { for (let x = 0; x < r.length; x++) { const c = r[x]; if (c === '.') continue; let w = 1; while (r[x + w] === c) w++; h += `<rect x="${x}" y="${y}" width="${w}" height="1" fill="${{ a: col, w: '#fff0cf', k: '#8a6a86', d: '#74294a' }[c]}"/>`; x += w - 1; } }); return `<svg class="ico" viewBox="0 0 12 12" shape-rendering="crispEdges" aria-hidden="true">${h}</svg>`; };
export const perkIcon = (k) => icon(PERKS[k].i, PERKS[k].c);
