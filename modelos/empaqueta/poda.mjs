// Quita declaraciones e importaciones que ya nadie usa. node poda.mjs <raiz js> <entradas...>
import fs from 'fs';import path from 'path';import * as A from 'acorn';import * as W from 'acorn-walk';
const R=process.argv[2],dry=process.env.DRY,files=[];(function f(d){for(const x of fs.readdirSync(d)){const p=path.join(d,x);fs.statSync(p).isDirectory()?f(p):x.endsWith('.js')&&files.push(p)}})(R);
const extra=process.argv.slice(3).flatMap(d=>fs.readdirSync(d).filter(x=>x.endsWith('.html')).map(x=>fs.readFileSync(path.join(d,x),'utf8'))).join('\n');
const pats=(n,o)=>{if(!n)return;if(n.type==='Identifier')o.push(n.name);else if(n.type==='ObjectPattern')n.properties.forEach(q=>pats(q.value||q.argument,o));else if(n.type==='ArrayPattern')n.elements.forEach(q=>pats(q,o));else if(n.type==='AssignmentPattern')pats(n.left,o);else if(n.type==='RestElement')pats(n.argument,o)};
let ronda=0,total=0;
for(;;){ronda++;const M=new Map();
 for(const f of files){if(!fs.existsSync(f))continue;const s=fs.readFileSync(f,'utf8');M.set(f,{s,a:A.parse(s,{ecmaVersion:'latest',sourceType:'module'})})}
 const uso=new Map(),pon=(f,n)=>{if(!uso.has(f))uso.set(f,new Set());uso.get(f).add(n)};
 const quien=new Set();
 for(const[f,{s,a}]of M){for(const n of a.body)if(n.source){const t=path.resolve(path.dirname(f),n.source.value);if(!M.has(t))continue;quien.add(t);if(n.type==='ImportDeclaration')n.specifiers.forEach(q=>pon(t,q.type==='ImportNamespaceSpecifier'?'*':q.type==='ImportDefaultSpecifier'?'default':q.imported.name));else if(n.type==='ExportNamedDeclaration')n.specifiers.forEach(q=>pon(t,q.local.name));else if(n.type==='ExportAllDeclaration')pon(t,'*')}
  W.simple(a,{ImportExpression(n){if(n.source.type==='Literal'){const t=path.resolve(path.dirname(f),n.source.value);quien.add(t);pon(t,'*')}}})}
 let cam=0;
 for(const[f,{s,a}]of M){const b=path.basename(f);if(b==='main.js')continue;if(!quien.has(f)&&!extra.includes(b)){console.log('SIN USO',path.relative(R,f));if(!dry){fs.unlinkSync(f)}cam++;total++;continue}
  const U=uso.get(f)||new Set(),todo=U.has('*'),ids=a.body.map(n=>{const s_=new Set();W.full(n,q=>{if(q.type==='Identifier')s_.add(q.name)});return s_});
  // referencias por nombre: identificadores en otras sentencias (o en la misma para var multiple)
  const cuenta=new Map();a.body.forEach((n,i)=>{if(n.type==='ImportDeclaration')return;const v=[];W.full(n,q=>{if(q.type==='Identifier')v.push(q.name)});if(n.type==='ExportNamedDeclaration'&&!n.source)n.specifiers.forEach(q=>v.push(q.local.name));for(const x of new Set(v)){if(!cuenta.has(x))cuenta.set(x,new Set());cuenta.get(x).add(i)}});
  const cortes=[],usa=(x,i)=>{const c=cuenta.get(x);return c&&[...c].some(j=>j!==i)};
  const patron=(d)=>{const o=[];pats(d.id,o);return o};
  a.body.forEach((n,i)=>{const coment=()=>{let k=n.start;const m=s.slice(0,k).match(/(?:^|\n)((?:[ \t]*(?:\/\/[^\n]*|\/\*\*(?:[^*]|\*(?!\/))*\*\/)[ \t]*\n)+)[ \t]*$/);if(m&&i>0&&/\/\*\*/.test(m[1])){const q=m[1].match(/[ \t]*\/\*\*(?:[^*]|\*(?!\/))*\*\/[ \t]*\n$/);if(q)k=n.start-q[0].length-(s.slice(0,n.start).match(/[ \t]*$/)[0].length)}return k};
   if(n.type==='ImportDeclaration'){if(!n.specifiers.length)return;const v=n.specifiers.filter(q=>cuenta.has(q.local.name));if(v.length===n.specifiers.length)return;cam++;total++;if(!v.length){const t=path.resolve(path.dirname(f),n.source.value),m=M.get(t),ef=m&&m.a.body.some(q=>['ExpressionStatement','ForInStatement','ForOfStatement','BlockStatement','ForStatement'].includes(q.type));cortes.push([n.start,n.end+(s[n.end]==='\n'?1:0),ef?`import ${n.source.raw};\n`:'']);if(ef)console.log('efecto',path.relative(R,f),n.source.raw)}else cortes.push([n.start,n.end,`import { ${v.map(q=>q.imported.name===q.local.name?q.local.name:q.imported.name+' as '+q.local.name).join(', ')} } from ${n.source.raw};`]);return}
   const ex=n.type==='ExportNamedDeclaration',d=ex?n.declaration:n;if(!d||ex&&n.source)return;const otro=(x)=>todo&&[...M].some(([g,q])=>g!==f&&new RegExp('\\b'+x+'\\b').test(q.s));const vivo=(x)=>(ex&&(U.has(x)||otro(x)||extra.includes(x)&&extra.includes(b)))||usa(x,i);
   if(d.type==='FunctionDeclaration'||d.type==='ClassDeclaration'){if(!vivo(d.id.name)){cortes.push([coment(),n.end+(s[n.end]==='\n'?1:0),'']);cam++;total++}return}
   if(d.type==='VariableDeclaration'){const mu=d.declarations.filter(q=>!patron(q).some(x=>{if(vivo(x))return true;return d.declarations.some(r=>r!==q&&r.init&&(()=>{let y=0;W.full(r.init,z=>{if(z.type==='Identifier'&&z.name===x)y=1});return y})())}));const puro=q=>{let y=1;if(q.init)W.simple(q.init,{},undefined);return y};if(!mu.length)return;cam++;total++;
    if(mu.length===d.declarations.length)cortes.push([coment(),n.end+(s[n.end]==='\n'?1:0),'']);else{const v=d.declarations.filter(q=>!mu.includes(q));cortes.push([n.start,n.end,(ex?'export ':'')+d.kind+' '+v.map(q=>s.slice(q.start,q.end)).join(', ')+';'])}}
  });
  if(cortes.length&&!dry){let t=s;for(const[a_,z,x]of cortes.sort((p,q)=>q[0]-p[0]))t=t.slice(0,a_)+x+t.slice(z);fs.writeFileSync(f,t)}
 }
 console.log('ronda',ronda,'cambios',cam);if(!cam||dry||ronda>30)break}
console.log('total',total);
