// Junta los archivos sueltos de assets/m en los que se sirven (assets/m):
//   <id>.json completo · <id>_l.json {m: ligero, c: cara} · <id>_sk.json {s0: [completo, ligero], s1: ...} (Maximo, uno por traje)
import fs from 'fs';
const A = '/home/claude/rk5/assets/crudo/', D = '/home/claude/rk5/assets/m/', J = (f) => JSON.parse(fs.readFileSync(A + f, 'utf8')), W = (f, v) => fs.writeFileSync(D + f, JSON.stringify(v)); fs.mkdirSync(D, { recursive: true }); const P = {};
for (const f of fs.readdirSync(A)) {
  if (!f.endsWith('.json') || f.endsWith('_l.json')) continue; const id = f.slice(0, -5), [b, s] = id.split('_'), li = fs.existsSync(A + id + '_l.json');
  if (s) (P[b === 'maximo' ? id : b + '_sk'] ??= {})[s] = [J(f), J(id + '_l.json')]; else { fs.copyFileSync(A + f, D + f); if (li) W(id + '_l.json', { m: J(id + '_l.json'), c: fs.readFileSync(A + id + '_cara.webp').toString('base64') }); }
}
for (const k in P) W(k + '.json', P[k]); console.log(fs.readdirSync(D).length);
