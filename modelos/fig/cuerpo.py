"""Base humana CC0 de MakeHuman con mezclas (targets), estilizado, esqueleto y pose. Metros, Z arriba, mirando a -Y."""
import numpy as np, json, os
D='/home/claude/bases/makehuman/makehuman/data/'
def base():
    V=[];F=[];g='';UV=[];FU=[]
    for l in open(D+'3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': V.append([float(x) for x in p[1:4]])
        elif p[0]=='vt': UV.append([float(x) for x in p[1:3]])
        elif p[0]=='g': g=p[1]
        elif p[0]=='f': q=[x.split('/') for x in p[1:]];F.append((g,[int(x[0])-1 for x in q]));FU.append([int(x[1])-1 for x in q])
    return np.array(V),F
def target(V,n,k=1.):
    for l in open(D+'targets/'+n+'.target'):
        if l[0]=='#': continue
        p=l.split()
        if len(p)==4: V[int(p[0])]+=k*np.array([float(x) for x in p[1:]])
def conv(V): return np.stack([V[:,0],-V[:,2],V[:,1]],1)*.1
SK=json.load(open(D+'rigs/default.mhskel'));WG=json.load(open(D+'rigs/default_weights.mhw'))['weights']
def huesos(P):
    J={k:P[v].mean(0) for k,v in SK['joints'].items()}
    return {b:(J[q['head']],J[q['tail']],q['parent']) for b,q in SK['bones'].items()}
def pesos(n):
    B=list(SK['bones']);W=np.zeros((n,len(B)))
    for i,b in enumerate(B):
        for v,w in WG.get(b,[]): W[v,i]=w
    s=W.sum(1,keepdims=True);W/=np.where(s>0,s,1);return B,W
def rot(ax,a):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);x,y,z=ax;c,s=np.cos(a),np.sin(a);C=1-c
    return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
def nor(v): v=np.asarray(v,float);return v/np.linalg.norm(v)
def alinea(a,b):
    a,b=nor(a),nor(b);v=np.cross(a,b);s=np.linalg.norm(v);co=a@b
    if s<1e-8: return np.eye(3)
    return rot(v/s,np.arctan2(s,co))
def posa(H,pose,hijo={}):
    """pose[hueso] = lista de: (eje,grados) en reposo | ('dir',v,giro) apunta el hueso a v | ('marco',(d0,c0),(d1,c1)) lleva un marco a otro"""
    M={}
    def m(b):
        if b in M: return M[b]
        h,t,p=H[b];A=m(p).copy() if p else np.eye(4);R=np.eye(3);Rp=A[:3,:3]
        for e in pose.get(b,[]):
            if isinstance(e[0],str) and e[0]=='dir':
                d0=H[hijo[b]][0]-h if b in hijo else t-h;Rm=alinea(Rp@R@d0,e[1]);
                if len(e)>2: Rm=rot(e[1],np.radians(e[2]))@Rm
                R=Rp.T@Rm@Rp@R
            elif isinstance(e[0],str):
                f=lambda d,c:np.stack([nor(d),nor(np.asarray(c,float)-(np.asarray(c,float)@nor(d))*nor(d)),np.cross(nor(d),nor(np.asarray(c,float)-(np.asarray(c,float)@nor(d))*nor(d)))],1);R=Rp.T@f(*e[2])@f(*e[1]).T
            else: R=rot(e[0],np.radians(e[1]))@R
        L=np.eye(4);L[:3,:3]=R;L[:3,3]=h-R@h;M[b]=A@L;return M[b]
    for b in H: m(b)
    return M
def piel(P,W,B,M):
    T=np.einsum('vb,bij->vij',W,np.array([M[b] for b in B]));Q=np.concatenate([P,np.ones((len(P),1))],1);return np.einsum('vij,vj->vi',T,Q)[:,:3]
