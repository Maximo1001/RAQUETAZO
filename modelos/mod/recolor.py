"""recolor.py id... : skins s0 y s1 como recolores del modelo nuevo, con las rampas de skins.js"""
import sys,json,struct,re,subprocess,numpy as np
A='/home/claude/rk5/assets/'
SK=json.loads(subprocess.run(['node','--import','/home/claude/t/ldr.mjs','--input-type=module','-e',"import {SKINS,RAMPA} from '/home/claude/rk5/js/data/skins.js';console.log(JSON.stringify([Object.fromEntries(Object.entries(SKINS).map(([k,v])=>[k,v.filter(q=>q&&q.r).map(q=>q.r)])),RAMPA]))"],capture_output=True,text=True).stdout)
SK,RA=SK
hx=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],float)
def hsv(c):
    c=c/255;M=c.max(1);m=c.min(1);d=M-m;h=np.zeros(len(c));q=d>1e-6;r,g,b=c.T;h=np.where(M==r,((g-b)/np.where(q,d,1))%6,np.where(M==g,(b-r)/np.where(q,d,1)+2,(r-g)/np.where(q,d,1)+4))*60;return np.where(q,h,0),d/np.maximum(M,1e-6),c@[.3,.59,.11]
def hace(id):
    f=open(A+id+'.bin','rb').read();hl=struct.unpack('<I',f[:4])[0];H=json.loads(f[4:4+hl]);n,t=H['v'],H['t'];o=4+hl+n*6+n*4+(t*12 if H.get('w')==4 else t*6+(2 if t*3%2 else 0))+n*3;C=np.frombuffer(f,'u1',n*3,o).reshape(-1,3).astype(float);K=np.frombuffer(f,'u1',n*4,o+n*3).reshape(-1,4);fj=json.load(open(f'/home/claude/mod/pid_{id}.json'));fx=np.array([fj[(p-21)%255] if (p-21)%255<len(fj) else True for p in K[:,0]]) if len(fj)<=234 else np.zeros(n,bool)
    h,s,l=hsv(C);z=np.stack([np.cos(np.radians(h))*s,np.sin(np.radians(h))*s],1);u=~fx;rng=np.random.RandomState(1);Z=z[u];c=Z[rng.choice(len(Z),1)]
    for _ in range(3): d=((Z[:,None]-c[None])**2).sum(-1).min(1);c=np.vstack([c,Z[d.argmax()]])
    for _ in range(12): a=((Z[:,None]-c[None])**2).sum(-1).argmin(1);c=np.array([Z[a==k].mean(0) if (a==k).any() else c[k] for k in range(len(c))])
    or_=np.argsort(-np.bincount(a,minlength=4));rk=np.empty(4,int);rk[or_]=[0,1,2,1]
    for k,r in enumerate(SK.get(id,[])[:2]):
        N=C.copy();U=np.flatnonzero(u)
        for q in range(4):
            i=U[a==q]
            if not len(i): continue
            R=np.array([hx(x) for x in RA[r[rk[q]%len(r)]]]);lo,hi=np.percentile(l[i],[4,96]);w=np.clip((l[i]-lo)/max(hi-lo,.12),0,1)*3.2+.55;j=np.minimum(w.astype(int),3);g=(w-j)[:,None];N[i]=R[j]*(1-g)+R[j+1]*g
        b=bytearray(f);b[o:o+n*3]=np.clip(N,0,255).round().astype('u1').tobytes();open(f'{A}{id}_s{k}.bin','wb').write(b)
    print(id,'recolores',len(SK.get(id,[])[:2]),SK.get(id))
for i in sys.argv[1:]: hace(i)
