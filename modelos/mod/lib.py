# Taller de escultura: volumenes por distancia (SDF), laminas, tubos y pintura por vertice. Solo numpy + bpy: corre igual en cualquier Blender.
import bpy,numpy as np
from math import radians,pi,sin,cos
V3=lambda *a:np.array(a,float)
def nor(v): v=np.asarray(v,float);return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def hx(c):
    if not isinstance(c,str): return np.asarray(c,float)
    c=c.lstrip('#');return np.array([int(c[i:i+2],16)/255 for i in(0,2,4)])
def rot(x=0,y=0,z=0):
    a,b,c=map(radians,(x,y,z));X=np.array([[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]]);Y=np.array([[cos(b),0,sin(b)],[0,1,0],[-sin(b),0,cos(b)]]);Z=np.array([[cos(c),-sin(c),0],[sin(c),cos(c),0],[0,0,1]]);return Z@Y@X
def spl(P,n):
    P=np.asarray(P,float);m=len(P);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);t=np.linspace(0,m-1-1e-9,n);i=t.astype(int);u=(t-i)[:,None];a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3];return .5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3)
def ruido(P,f=8,s=0):
    q=np.asarray(P)*f+s*7.13;x,y,z=q[...,0],q[...,1],q[...,2];return(np.sin(x*1.0+1.7*np.sin(y*.9+s))+np.sin(y*1.3+1.3*np.sin(z*1.1+2))+np.sin(z*1.2+1.9*np.sin(x*.8+4)))/3
class Vol:
    def __init__(s,lo,hi,h=.006):
        s.lo=np.array(lo,float);s.h=h;n=np.ceil((np.array(hi)-s.lo)/h).astype(int)+1;s.P=np.stack(np.meshgrid(*[s.lo[i]+np.arange(n[i])*h for i in range(3)],indexing='ij'),-1).astype(np.float32);s.D=np.full(n,9.,np.float32)
    def ell(s,c,r,R=None):
        p=s.P-np.array(c,np.float32)
        if R is not None: p=p@np.asarray(R,np.float32)
        r=np.array(r,np.float32);a=np.linalg.norm(p/r,axis=-1);b=np.linalg.norm(p/(r*r),axis=-1);return a*(a-1)/(b+1e-9)
    def tubo(s,P,r):
        P=np.asarray(P,np.float32);r=np.broadcast_to(np.asarray(r,np.float32),(len(P),));d=np.full(s.D.shape,9.,np.float32)
        for i in range(len(P)-1):
            a,b=P[i],P[i+1];ab=b-a;t=np.clip(((s.P-a)@ab)/(ab@ab+1e-12),0,1);d=np.minimum(d,np.linalg.norm(s.P-a-t[...,None]*ab,axis=-1)-(r[i]+(r[i+1]-r[i])*t))
        return d
    def caja(s,c,b,rd=.01,R=None):
        p=s.P-np.array(c,np.float32)
        if R is not None: p=p@np.asarray(R,np.float32)
        q=np.abs(p)-np.array(b,np.float32)+rd;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-rd
    def plano(s,c,n): return(s.P-np.array(c,np.float32))@nor(n).astype(np.float32)
    def mas(s,d,k=0.): s.D=smin(s.D,d,k);return s
    def menos(s,d,k=0.): s.D=-smin(-s.D,d,k);return s
    def y(s,d,k=0.): s.D=-smin(-s.D,-d,k);return s
    def malla(s,it=2):
        D=s.D;S=D<0;C=[(i,j,k) for i in(0,1) for j in(0,1) for k in(0,1)];sl=lambda o,n:slice(o,n-1+o);n=D.shape;c={q:D[sl(q[0],n[0]),sl(q[1],n[1]),sl(q[2],n[2])] for q in C}
        A=np.zeros([m-1 for m in n]+[3],np.float32);W=np.zeros([m-1 for m in n],np.float32)
        for a in C:
            for ax in range(3):
                if a[ax]: continue
                b=list(a);b[ax]=1;b=tuple(b);x,y_=c[a],c[b];m=(x<0)!=(y_<0);t=np.where(m,x/np.where(m,x-y_,1),0);p=np.zeros(A.shape,np.float32);p[...]=a;p[...,ax]+=t;A+=p*m[...,None];W+=m
        M=W>0;I=np.full(M.shape,-1);I[M]=np.arange(M.sum());ix=np.argwhere(M);V=(ix+A[M]/W[M][:,None])*s.h+s.lo;F=[]
        for ax in range(3):
            o=[(1,2),(2,0),(0,1)][ax];a=S.take(range(n[ax]-1),ax);b=S.take(range(1,n[ax]),ax);e=np.argwhere(a!=b);e=e[(e[:,o[0]]>0)&(e[:,o[1]]>0)&(e[:,o[0]]<n[o[0]]-1)&(e[:,o[1]]<n[o[1]]-1)]
            def g(du,dv): q=e.copy();q[:,o[0]]-=du;q[:,o[1]]-=dv;return I[q[:,0],q[:,1],q[:,2]]
            Q=np.stack([g(1,1),g(0,1),g(0,0),g(1,0)],1);inv=~a[tuple(e.T)];Q[inv]=Q[inv][:,::-1];F.append(Q)
        F=np.vstack(F)
        for _ in range(it):  # reparte los vertices y los devuelve a la superficie
            T=np.zeros_like(V);w=np.zeros(len(V))
            for q in range(4):
                for z in(1,3): np.add.at(T,F[:,q],V[F[:,(q+z)%4]]);np.add.at(w,F[:,q],1)
            V=V*.35+.65*T/w[:,None];d,g_=s.muestra(V);V=V-g_*d[:,None]*.9
        return V,F
    def muestra(s,V):
        u=np.clip((V-s.lo)/s.h,0,np.array(s.D.shape)-1.001);i=u.astype(int);f=u-i;D=s.D;r=np.zeros(len(V));g=np.zeros((len(V),3))
        for a in(0,1):
            for b in(0,1):
                for c in(0,1):
                    q=D[i[:,0]+a,i[:,1]+b,i[:,2]+c];wx,wy,wz=(f[:,0] if a else 1-f[:,0]),(f[:,1] if b else 1-f[:,1]),(f[:,2] if c else 1-f[:,2]);r+=q*wx*wy*wz;g[:,0]+=q*(2*a-1)*wy*wz;g[:,1]+=q*wx*(2*b-1)*wz;g[:,2]+=q*wx*wy*(2*c-1)
        return r,nor(g)
def smin(a,b,k):
    if k<=0: return np.minimum(a,b)
    h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
def tub(P,r,m=10,up=(0,0,1),forma=None,cap=True):
    """tubo a lo largo de P; r numero, lista o funcion(t). forma(q)->(a,b) escala la seccion"""
    P=np.asarray(P,float);n=len(P);T=nor(np.gradient(P,axis=0));t=np.linspace(0,1,n);R=np.array([r(x) for x in t]) if callable(r) else np.broadcast_to(np.asarray(r,float),(n,));U=np.asarray(up,float);V=[];F=[]
    x=nor(np.cross(U if abs(nor(U)@T[0])<.95 else V3(1,0,0),T[0]))
    for i in range(n):
        x=nor(x-T[i]*(x@T[i]));y=np.cross(T[i],x)
        for q in np.linspace(0,2*pi,m,endpoint=False):
            a,b=forma(q) if forma else(1,1);V.append(P[i]+R[i]*(x*cos(q)*a+y*sin(q)*b))
    for i in range(n-1):
        for j in range(m): a=i*m+j;b=i*m+(j+1)%m;F.append((a,b,b+m,a+m))
    if cap: F+=[tuple(range(m))[::-1],tuple(range((n-1)*m,n*m))]
    return np.array(V),F
def bola(c,r,a=10,b=16,R=None):
    r=np.broadcast_to(r,(3,));V=[];F=[]
    for i in range(1,a):
        for j in range(b): f=pi*i/a;q=2*pi*j/b;V.append([sin(f)*cos(q),sin(f)*sin(q),cos(f)])
    V+=[[0,0,1],[0,0,-1]];n=len(V)
    for i in range(a-2):
        for j in range(b): F.append((i*b+j,(i+1)*b+j,(i+1)*b+(j+1)%b,i*b+(j+1)%b))
    for j in range(b): F.append((n-2,j,(j+1)%b));F.append((n-1,(a-2)*b+(j+1)%b,(a-2)*b+j))
    V=np.array(V)*r
    if R is not None: V=V@np.asarray(R).T
    return V+np.asarray(c),F
def une(L):
    V=[];F=[];C=[];k=0
    for v,f,c in L: V.append(v);F+=[tuple(int(i)+k for i in q) for q in f];C.append(np.tile(hx(c),(len(v),1)) if isinstance(c,str) or np.ndim(c)==1 else c);k+=len(v)
    return np.vstack(V),F,np.vstack(C)
def nrm(V,F):
    N=np.zeros_like(V)
    for q in {len(f) for f in F}:
        A=np.array([f for f in F if len(f)==q]);n=np.cross(V[A[:,1]]-V[A[:,0]],V[A[:,2]]-V[A[:,0]]) if q==3 else np.cross(V[A[:,2]]-V[A[:,0]],V[A[:,3]]-V[A[:,1]])
        for i in range(q): np.add.at(N,A[:,i],n)
    return nor(N)
def mix(a,b,t): t=np.clip(np.asarray(t,float),0,1);t=t[:,None] if t.ndim else t;return a*(1-t)+b*t
MATS={'tela':(.85,0,.2),'coraza':(.24,.12,.7),'cuero':(.55,0,.4),'metal':(.28,.75,.6),'cuerno':(.38,0,.5),'ojo':(.08,0,.8),'luz':(.3,0,.3),'pelo':(.62,0,.35),'gema':(.10,.05,.9)}
def mate(n):
    k='K2_'+n;m=bpy.data.materials.get(k)
    if m: return m
    r,mt,sp=MATS[n];m=bpy.data.materials.new(k);m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');v=t.nodes.new('ShaderNodeVertexColor');v.layer_name='Col';v.location=(-500,200);t.links.new(v.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=mt;b.inputs['Specular IOR Level'].default_value=sp
    if n=='coraza': b.inputs['Coat Weight'].default_value=.6;b.inputs['Coat Roughness'].default_value=.12
    return m
OBS={};PIEZ=[];CAD={};CFG=dict(cab=(np.array([0,-.02,1.64]),1.),HU={},off=0.,ver=1)
def cadena(n,padre,pts,r=.03,g=7,k=7,kf=.8,d=.9,c=59):
    """huesos sueltos con fisica (capas, colas, cintas, pelo). Luego hueso=('cad',n)"""
    p=np.asarray(pts,float)
    if padre=='head': c0,k0=CFG['cab'];p=(p-c0)*k0+c0
    CAD[n]=dict(padre=padre,pts=p,r=r,g=g,k=k,kf=kf,d=d,c=c);return('cad',n)
def reparte(cd,Q):
    p=CAD[cd]['pts'];sg=p[1:]-p[:-1];t=np.einsum('vsk,sk->vs',Q[:,None]-p[None,:-1],sg)/(sg**2).sum(1);d=np.linalg.norm(Q[:,None]-(p[None,:-1]+np.clip(t,0,1)[...,None]*sg[None]),axis=2);a=d.argmin(1);u=a+np.clip(t[np.arange(len(Q)),a],0,1)-.5;l=np.floor(u).astype(int);f=u-l;f=f*f*(3-2*f);n=len(sg);return [((cd,int(li),float(1-fi)),(cd,int(min(li+1,n-1)),float(fi))) for li,fi in zip(l,f)]
def pon(nom,V,F,C,mat,hueso,col=None,sub=0,liso=True,gesto=None,enc=None,imp=1.):
    """guarda la pieza. hueso: nombre | {nombre:peso} | funcion(V)->[(nombre,pesos)] | ('cad',nombre) | ('cads',[nombres]) reparte entre varias cadenas. gesto: ('man'|'par', peso). enc: True si va en la escala de la cabeza. imp: importancia al aligerar"""
    V=np.asarray(V,float).copy();cb=hueso=='head' or bool(enc) or (isinstance(hueso,tuple) and enc is None and CAD[hueso[1] if isinstance(hueso[1],str) else hueso[1][0]]['padre']=='head')
    if cb: c0,k0=CFG['cab'];V=(V-c0)*k0+c0
    C=np.tile(hx(C),(len(V),1)) if isinstance(C,str) or np.ndim(C)==1 else np.asarray(C,float).copy();F=[tuple(int(i) for i in f) for f in F];wc=None
    if isinstance(hueso,tuple):
        if isinstance(hueso[1],str): wc=reparte(hueso[1],V)
        else:   # lamina repartida entre dos cadenas vecinas segun cercania
            L=hueso[1];D=[]
            for q in L:
                p=CAD[q]['pts'];sg=p[1:]-p[:-1];t=np.clip(np.einsum('vsk,sk->vs',V[:,None]-p[None,:-1],sg)/(sg**2).sum(1),0,1);D.append(np.linalg.norm(V[:,None]-(p[None,:-1]+t[...,None]*sg[None]),axis=2).min(1))
            D=np.array(D);o=np.argsort(D,0)[:2] if len(L)>1 else np.zeros((1,len(V)),int);R=[reparte(q,V) for q in L];wc=[]
            for v in range(len(V)):
                if len(L)==1: wc.append(R[0][v]);continue
                a,b=o[0][v],o[1][v];w=D[b][v]/(D[a][v]+D[b][v]+1e-9);wc.append(tuple((x,y,z*w) for x,y,z in R[a][v])+tuple((x,y,z*(1-w)) for x,y,z in R[b][v]))
        pa_=CAD[hueso[1] if isinstance(hueso[1],str) else hueso[1][0]]['padre'];W=[('root' if pa_=='pelvis' else pa_,np.ones(len(V)))]
    else: W=hueso(V) if callable(hueso) else [(k,np.full(len(V),float(w))) for k,w in(hueso.items() if isinstance(hueso,dict) else [(hueso,1.)])]
    PIEZ[:]=[p for p in PIEZ if p['n']!=nom];PIEZ.append(dict(n=nom,V=V,F=F,C=np.clip(C,0,1),m=mat,W=W,wc=wc,sub=sub,liso=liso,gesto=gesto,cab=cb,imp=imp))
P_=lambda s,*a:V3(s*a[0],a[1],a[2])
def hue(n,h): return np.array(CFG['HU'][n][h],float)+V3(0,0,CFG['off'])
def cerca(L,suav=.05):
    """pesos por cercania a los huesos de L"""
    A=[(n,hue(n,0),hue(n,1)) for n in L]
    def f(V):
        D=[]
        for n,a,b in A: ab=b-a;t=np.clip((V-a)@ab/(ab@ab),0,1);D.append(np.linalg.norm(V-a-t[:,None]*ab,axis=1))
        D=np.array(D);W=np.exp(-((D-D.min(0))/suav)*2.2);W/=W.sum(0);W[W<.04]=0;W/=W.sum(0);return[(n,W[i]) for i,(n,_,_) in enumerate(A)]
    return f
TR=['root','spine05','spine04','spine03','spine02','spine01']
def base(d,ref=(0,-1,0)): d=nor(d);ref=(0,0,1) if abs(nor(ref)@d)>.98 else ref;x=nor(np.cross(ref,d));return np.stack([x,np.cross(d,x),d],1)
def aro(c,R,r,g,m=32,k=8,forma=None,ab=(1,1)): return tub([c+R[:,0]*cos(a)*r*ab[0]+R[:,1]*sin(a)*r*ab[1] for a in np.linspace(0,2*pi,m+1)],g,k,up=tuple(R[:,2]),cap=False,forma=forma)
def malla2(f,nu,nv,gros=0,cerrada=False):
    """lamina f(u,v)->punto, con grosor opcional. Devuelve V,F,u,v,cara(0 fuera,1 dentro)"""
    U=np.linspace(0,1,nu);W=np.linspace(0,1,nv);V=np.array([f(u,w) for w in W for u in U]);F=[(i*nu+j,i*nu+j+1,(i+1)*nu+j+1,(i+1)*nu+j) for i in range(nv-1) for j in range(nu-1)];uu=np.tile(U,nv);vv=np.repeat(W,nu);ca=np.zeros(len(V))
    if gros:
        N=nrm(V,F);n=len(V);V=np.vstack([V,V-N*gros]);G=[tuple(k+n for k in q[::-1]) for q in F];ix=lambda i,j:i*nu+j;B=[]
        for j in range(nu-1): B.append((ix(0,j+1),ix(0,j),ix(0,j)+n,ix(0,j+1)+n));B.append((ix(nv-1,j),ix(nv-1,j+1),ix(nv-1,j+1)+n,ix(nv-1,j)+n))
        for i in range(nv-1): B.append((ix(i,0),ix(i+1,0),ix(i+1,0)+n,ix(i,0)+n));B.append((ix(i+1,nu-1),ix(i,nu-1),ix(i,nu-1)+n,ix(i+1,nu-1)+n))
        F=F+G+B;uu=np.tile(uu,2);vv=np.tile(vv,2);ca=np.repeat([0,1],n)
    return V,F,uu,vv,ca
def pluma(p,d,n,L,w,c,c2=None,pt=None,curva=.0,m=11):
    """pluma: hoja plana con nervio. p base, d direccion, n normal"""
    d=nor(d);n=nor(np.asarray(n,float)-d*(np.asarray(n,float)@d));P=np.array([p+d*L*t+n*(.012*sin(pi*t)+curva*t*t) for t in np.linspace(0,1,m)]);V,F=tub(P,lambda t:w*(np.clip(sin(pi*min(1,.10+t*.88)),0,1)**.62)+.0006,10,up=tuple(n),forma=lambda q:(1,.16));t=np.repeat(np.linspace(0,1,m),10);C=mix(hx(c),hx(c2 or c),t**1.5)
    if pt: C=mix(C,hx(pt),np.clip((t-.74)*9,0,1))
    V2,F2=tub(P+n*w*.17,lambda t:.0022*(1-t)+.0004,5);return une([(V,F,C),(V2,F2,mix(C[:1],hx('#ffffff'),np.array([.35]))[0]*np.ones((len(V2),1)))])
def radio(v,z,a,y0=.0):
    d=V3(sin(a),-cos(a),0);t=np.linspace(.02,.32,151);P=V3(0,y0,z)+d*t[:,None];r,_=v.muestra(P);i=np.argmax(r>0);return P[i],d
def tira(P,O,w,c,c2,g=.0045,bord=None,ond=.06):
    """venda: cinta de ancho w sobre los puntos P con normales O"""
    P=np.asarray(P);O=nor(np.asarray(O));T=nor(np.gradient(P,axis=0));B=np.cross(O,T);n=len(P);U=np.array([-1,-.92,-.5,0,.5,.92,1]);V=[];C=[]
    for i in range(n):
        for u in U: V.append(P[i]+B[i]*u*w/2+O[i]*(g*(1-.35*u*u)));C.append(mix(hx(c),hx(c2),np.array([np.clip(abs(u)**4*.8+.05*sin(i*.7+u*3)+ond,0,1)]))[0])
    k=len(V);V=np.array(V);F=[(i*7+j,i*7+j+1,(i+1)*7+j+1,(i+1)*7+j) for i in range(n-1) for j in range(6)]
    if (nrm(V,F)*np.repeat(O,7,0)).sum(1).mean()<0: F=[q[::-1] for q in F]
    V=np.vstack([V,V-np.repeat(O,7,0)*g*1.6]);F+= [tuple(x+k for x in q[::-1]) for q in F]
    for j,z in((0,1),(6,0)):
        for i in range(n-1): q=(i*7+j,(i+1)*7+j,(i+1)*7+j+k,i*7+j+k);F.append(q if not z else q[::-1])
    return V,F,np.vstack([C,C])
def enrolla(v,P,z0,z1,n,w,c='#efe0be',c2='#a98a5e',g=.0034,des=0,sem=0,extra=.0015):
    """vendas en espiral sobre un tubo de eje P (dentro del volumen v)"""
    P=np.asarray(P);m=len(P);G=[];r=np.random.RandomState(sem);T=nor(np.gradient(P,axis=0));L=n*30;Q=[];O=[];x=nor(np.cross(T[0],V3(.2,1,.1)))
    for i in range(L):
        t=z0+(z1-z0)*i/(L-1);k=min(m-1,t*(m-1));j=int(min(m-2,k));p=P[j]+(P[j+1]-P[j])*(k-j);d=T[j];x=nor(x-d*(x@d));y=np.cross(d,x);a=i*2*pi/30+des;o=x*cos(a)+y*sin(a);tt=np.linspace(.01,.16,90);q,_=v.muestra(p+o*tt[:,None]);h=int(np.argmax(q>0));Q.append(p+o*(tt[h]+extra+.0022*((i//30)%2))+d*.006*sin(a*1.0+(i//30)*1.7));O.append(o)
    return tira(Q,O,w,c,c2,g)

TELA=dict(r=.028,g=6,k=12,kf=.3,d=.84,c=64)
def cads(pre,padre,f,us,seg=4,**k):
    """varias cadenas bajando por la lamina f(u,v)"""
    L=[]
    for i,u in enumerate(us): cadena(f'{pre}{i}_',padre,[f(u,v) for v in np.linspace(0,1,seg+1)],**{**TELA,**k});L.append(f'{pre}{i}_')
    return('cads',L)

def E(x,y,z): return CFG['O']+V3(x,y,z)   # punto en el espacio de la cabeza
def cabk(k): CFG['cab']=(CFG['O']+V3(0,0,.02),k)   # tamano de la cabeza
