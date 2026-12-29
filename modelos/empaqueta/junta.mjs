// Junta los archivos sueltos de assets/m en los que se sirven (assets/m):
//   <id>.json completo · <id>_l.json {m: ligero, c: cara} · sk_<n>.json {<id>_s0: [completo, ligero], ...} de dos en dos (Maximo, uno por traje)
import fs from 'fs';
const A = '/home/claude/rk5/assets/crudo/', D = '/home/claude/rk5/assets/m/', J = (f) => JSON.parse(fs.readFileSync(A + f, 'utf8')), W = (f, v) => fs.writeFileSync(D + f, JSON.stringify(v)); fs.mkdirSync(D, { recursive: true }); const P = {}, N = [...fs.readFileSync('/home/claude/rk5/js/nuevos.js', 'utf8').match(/NUEVOS = new Set\(\[(.*?)\]/s)[1].matchAll(/'(\w+)'/g)].map((m) => m[1]);
for (const f of fs.readdirSync(A)) {
  if (!f.endsWith('.json') || f.endsWith('_l.json')) continue; const id = f.slice(0, -5), [b, s] = id.split('_'), li = fs.existsSync(A + id + '_l.json');
  if (s) (P[b === 'maximo' ? id : 'sk_' + (N.indexOf(b) >> 1)] ??= {})[b === 'maximo' ? s : id] = [J(f), J(id + '_l.json')]; else { fs.copyFileSync(A + f, D + f); if (li) W(id + '_l.json', { m: J(id + '_l.json'), c: fs.readFileSync(A + id + '_cara.webp').toString('base64') }); }
}
for (const k in P) W(k + '.json', P[k]); console.log(fs.readdirSync(D).length);
const I = '/home/claude/rk5/assets/ico/', Q = {}; for (const f of fs.readdirSync(I)) Q[f.slice(0, -5)] = fs.readFileSync(I + f).toString('base64'); fs.writeFileSync('/home/claude/rk5/assets/ico.json', JSON.stringify(Q));
