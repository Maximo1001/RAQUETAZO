"""Jefes gigantes: piezas esculpidas por hueso (coordenadas del juego: x lateral, y arriba, +z al frente) y guardadas en binario. Uso: python3 jefe.py dragon"""
import sys,json,struct
ID=sys.argv[1];sys.path.insert(0,'/home/claude/fig')
import taller as TA
globals().update({k:v for k,v in vars(TA).items() if not k.startswith('__')});ID=sys.argv[1]
import numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
HJ=json.load(open('/home/claude/fig/huesos_jefes.json'))[ID];BN=HJ['n'];BH=np.array(HJ['h'],float);MD=HJ['med'];ix=lambda n:BN.index(n);h0=lambda n:BH[ix(n)]
PZ=[];KM_={'piel':1,'pelo':6,'metal':2,'luz':4,'tela':0,'plas':0,'brillo':0}
two=lambda f:[f(1,'R'),f(-1,'L')]
def nvol(v,f): 
    v=np.asarray(v);s=0
    T=np.array([(q[0],q[i],q[i+1]) for q in f for i in range(1,len(q)-1)],int);a,b,c=v[T[:,0]],v[T[:,1]],v[T[:,2]];o=v.mean(0);return np.einsum('ij,ij->i',a-o,np.cross(b-o,c-o)).sum()
def saca(v,f): return [tuple(q)[::-1] for q in f] if nvol(v,f)<0 else [tuple(q) for q in f]
def pon(w,L,mat='brillo',gl=None,nom=None,L_=1.,ao=None,rad=.16,cerrado=True):
    """w: hueso (nombre) o funcion V->(i,j,mezcla). L_: largo real de la cuerda (se esculpe en 0..L_ y se guarda en 0..1)"""
    L=[(np.asarray(v,float),(saca(v,f) if cerrado else [tuple(q) for q in f]),c) for v,f,c in ([L] if isinstance(L,tuple) else L)]
    v,f,c=une(L);c=np.broadcast_to(hx(c) if isinstance(c,str) else c,(len(v),3))
    if isinstance(w,str): i=ix(w);W=(np.full(len(v),i),np.full(len(v),i),np.zeros(len(v)))
    else: W=w(v/np.array([1,L_,1]))
    PZ.append(dict(v=v,f=f,c=np.array(c),w=W,m=mat,gl=gl,n=nom or 'p%d'%len(PZ),L=L_,ao=ao or (w if isinstance(w,str) else 'g%d'%id(w)),rad=rad))
def cuer_(n):
    """reparto a lo largo de una cuerda ya normalizada (y 0..1)"""
    k=0
    while n+str(k) in BN: k+=1
    i0=ix(n+'0')
    def w(V): u=np.clip(V[:,1],0,1)*(k-1);i=np.minimum(k-2,np.floor(u)).astype(int);q=u-i;return i0+i,i0+i+1,suave(q)*.5+q*.5
    return w
def por(ns,fn):
    I=np.array([ix(n) for n in ns])
    def w(V): u=np.clip(fn(V),0,len(ns)-1);i=np.minimum(len(ns)-2,np.floor(u)).astype(int);return I[i],I[i+1],u-i
    return w
YS=np.array(MD['ys']);
def colu(V): u=np.interp(V[:,1],YS,np.arange(4));return u
COL=por(['e0','e1','e2','e3'],colu)
tab=lambda T:(lambda t:np.interp(t,np.linspace(0,1,len(T)),T))
# ---- piezas
def tb(L,r,col,n=None,m=12,up=(0,0,1),cap=True):
    """tubo por puntos. r: numero, lista o f(t,a); col: hex o f(t,a,V)"""
    p=spl(np.asarray(L,float),n or max(8,len(L)*5));rr=r if callable(r) else ((lambda t,q,R=tab(r):R(t)) if hasattr(r,'__len__') else (lambda t,q:0*t+r));v,f,t,a=tubo(p,rr,up=up,m=m,cap=cap);return (v,f,np.array(col(t,a,v)) if callable(col) else col)
def el(c,r,col,R=None,n=9,m=14,y0=0,y1=1): v,f=elip([0,0,0],(1,1,1),n,m,None,y0,y1);v=v*np.broadcast_to(r,3);v=v@np.asarray(R).T if R is not None else v;return (v+np.asarray(c,float),f,col)
def to(c,prof,col,ax=(0,1,0),m=20): return (*torno(c,prof,m,alinea([0,0,1],nor(np.asarray(ax,float)))),col)
def bx(c,s,col,R=None,b=.2): return (*caja(c,s,R,b),col)
def pl(poly,g,col,at=(0,0,0),R=None,sub=0):
    """poligono (x,y) extruido en z"""
    p=np.array(poly,float);n=len(p);ce=p.mean(0);v=np.concatenate([np.column_stack([p,np.full(n,g/2)]),np.column_stack([p,np.full(n,-g/2)]),[[*ce,g/2],[*ce,-g/2]]]);f=[(i,(i+1)%n,2*n) for i in range(n)]+[((i+1)%n+n,i+n,2*n+1) for i in range(n)]+[(i+n,(i+1)%n+n,(i+1)%n,i) for i in range(n)]
    v=v@np.asarray(R).T if R is not None else v;return (v+np.asarray(at,float),f,col)
def luna(r,g,col,at,R):
    """media luna en relieve por tiras"""
    n=13;V_=[]
    for z in(g/2,-g/2):
        for b in np.linspace(.75,5.53,n): V_+=[[np.cos(b)*r,np.sin(b)*r,z]]
        for b in np.linspace(1.10,5.18,n): V_+=[[.42*r+np.cos(b)*r*.80,np.sin(b)*r*.80,z]]
    f=[(i,i+1,n+i+1,n+i) for i in range(n-1)];f+=[tuple(2*n+k for k in q[::-1]) for q in f];f+=[(i+1,i,2*n+i,2*n+i+1) for i in range(n-1)]+[(n+i,n+i+1,3*n+i+1,3*n+i) for i in range(n-1)];return (np.array(V_)@np.asarray(R).T+np.asarray(at,float),f,col)
def pua(a,c,r,col,d=(0,0,0),k2=None,n=9,m=8,flat=1.,anill=0,up=(0,0,1)):
    """cuerno o pua curvada; k2 color de punta, anill nervios"""
    a,c,d=map(lambda q:np.asarray(q,float),(a,c,d));cf=lambda t,q,v:np.where((t>.66)[:,None],hx(k2 or col),np.where(((np.sin(t*anill*2*PI_)>.6) if anill else t<-1)[:,None],hx(col)*.78,hx(col)));return tb([a,(a+c)/2+d,c],lambda t,q:r*(1-t)**.85*(1+(.10*np.sin(t*anill*2*PI_) if anill else 0))*np.sqrt(1/((np.cos(q)/flat)**2+np.sin(q)**2))+.0012,cf,n,m,up)
def sdf(e,n,col=None,filo=.012,ruido=None):
    V,T=e.malla(n);C=e.colores(V,filo);N=norm_(V,T)
    if col: C=col(V,N,C)
    return V,[tuple(t) for t in T],C,N
def manch(C,V,base,k,fq,u,s=0,tol=.06): m=(np.abs(C-hx(base)).sum(1)<tol)&(ruido3(V,fq,s)>u);C[m]=hx(k);return C
def esca(V,F_,N,dens,tam,dr,col,n=600,s=0,forma=(1.,1.3),alza=.30,jit=.07,sep=.80):
    """escamas o plumas cortas solapadas sobre una superficie. dens(V), tam(V), dr(V) direccion de caida, col(V)"""
    rg=np.random.default_rng(s);d=np.clip(np.broadcast_to(np.asarray(dens(V) if callable(dens) else dens,float),(len(V),)),0,1);tm=np.broadcast_to(np.asarray(tam(V) if callable(tam) else tam,float),(len(V),))
    # muestreo sobre triangulos para no depender de la malla
    T=np.array([(q[0],q[i],q[i+1]) for q in F_ for i in range(1,len(q)-1)],int);A=np.linalg.norm(np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]),axis=1)*(d[T].mean(1)>.05);M=n*14;k=rg.choice(len(T),M,p=A/A.sum());b=rg.dirichlet((1,1,1),M);Pp=np.einsum('ij,ijk->ik',b,V[T[k]]);Nn=np.einsum('ij,ijk->ik',b,N[T[k]]);tp=(b*tm[T[k]]).sum(1);dp=(b*d[T[k]]).sum(1);ok=np.ones(M,bool);tr=cKDTree(Pp);sel=[]
    for i in range(M):
        if not ok[i] or rg.random()>dp[i]+.02: continue
        sel.append(i);q=tr.query_ball_point(Pp[i],tp[i]*sep);ok[q]=False
        if len(sel)>=n: break
    sel=np.array(sel);P_=Pp[sel];N_=Nn[sel]/(np.linalg.norm(Nn[sel],axis=1,keepdims=True)+1e-9);D_=np.broadcast_to(np.asarray(dr(P_),float),P_.shape);D_=D_-N_*(D_*N_).sum(1,keepdims=True);D_/=np.linalg.norm(D_,axis=1,keepdims=True)+1e-9;Bn=np.cross(N_,D_);h=tp[sel][:,None];wd=h*.5*forma[0];lg=h*.62*forma[1]
    R=[P_-D_*lg*.55-N_*h*.06,P_-D_*lg*.05+Bn*wd+N_*h*.02,P_+D_*lg*.62+Bn*wd*.55+N_*h*alza*.62,P_+D_*lg*.98+N_*h*alza*.75,P_+D_*lg*.62-Bn*wd*.55+N_*h*alza*.62,P_-D_*lg*.05-Bn*wd+N_*h*.02,P_+D_*lg*.15+N_*h*(alza*.95+.06)]
    VV=np.stack(R,1).reshape(-1,3);C_=np.asarray(col(P_),float)*rg.uniform(1-jit,1+jit,(len(sel),1));CC=np.stack([C_*k for k in(.78,1,1.02,1.12,1.02,1,1.05)],1).reshape(-1,3);FF=[(7*i+a,7*i+b,7*i+6) for i in range(len(sel)) for a,b in((0,1),(1,2),(2,3),(3,4),(4,5),(5,0))];return (VV,FF,np.clip(CC,0,1))
def pluJ(p,d,up,l,w,col,pt=None,curva=0.,tp=.62,m=7): v,f,c=pluma1(p,d,up,l,w,col,pt=pt or col,curva=curva,tp=tp,m=m);return v,f,c
def plus(L): return cierra2(L)
# ---- manos: escultura unica con dedos segun los huesos
def manoJ(pre,q,palma,dedo,pulgar=None,n=3400,col=None,extra=None,mat='brillo',res=.010,filo=.012,gl=.45):
    """palma(e): pinta la palma en el Esc; dedo(e,i,x,z0,L): cada dedo; pulgar(e)"""
    H=pre+q;s=1 if q=='R' else -1;e=Esc(res);palma(e,s);D_=[];i=0
    while f'{H}{i}a' in BN: a,b=h0(f'{H}{i}a'),h0(f'{H}{i}b');L=(b[2]-a[2])/.48;D_.append((a[0],a[2],L));dedo(e,i,a[0],a[2],L,s);i+=1
    if pulgar and H+'pa' in BN: pulgar(e,h0(H+'pa'),h0(H+'pb'),s)
    V,F_,C,N=sdf(e,n,col,filo);m_=ix(H);ia=np.full(len(V),m_);ib=ia.copy();mx=np.zeros(len(V));X_=np.array([d[0] for d in D_]);z0_=np.array([d[1] for d in D_]);LL=np.array([d[2] for d in D_])
    j=np.abs(V[:,0,None]-X_*(1+.10*np.clip((V[:,2,None]-z0_)/LL,0,1))).argmin(1);k=(V[:,2]-z0_[j])/LL[j];A=np.array([ix(f'{H}{t}a') for t in range(len(D_))])[j];B_=np.array([ix(f'{H}{t}b') for t in range(len(D_))])[j]
    c1=(k>-.12)&(k<.12);ib[c1]=A[c1];mx[c1]=(k[c1]+.12)/.24;c2=k>=.12;ia[c2]=A[c2];ib[c2]=B_[c2];mx[c2]=np.clip((k[c2]-.34)/.28,0,1)
    if pulgar and H+'pa' in BN:
        a,b=h0(H+'pa'),h0(H+'pb');dx=(b-a)/np.linalg.norm(b-a);t=(V-a)@dx/np.linalg.norm(b-a);dd=np.linalg.norm(V-a-np.outer(np.clip(t,0,2.6),(b-a)),axis=1);th=(dd<.10*(abs(a[0])/.20))&(t>-.1)&(V[:,0]*np.sign(a[0])>abs(a[0])*.72);pa,pb_=ix(H+'pa'),ix(H+'pb');u=np.clip(t,0,2);ia[th]=np.where(u[th]<.55,m_,pa);ib[th]=np.where(u[th]<.55,pa,pb_);mx[th]=np.where(u[th]<.55,np.clip(u[th]/.55,0,1),np.clip((u[th]-.65)/.6,0,1))
    PZ.append(dict(v=V,f=F_,c=C,w=(ia,ib,mx),m=mat,gl=gl,n='mano'+H,L=1.,ao=H,rad=.12));return D_,(V,F_,N,(ia,ib,mx))
def dedo_w(H,i): return f'{H}{i}b',f'{H}{i}a'
# ---- ojos
def ojosJ(c,r,k):
    """k: blanco, iris, iris2, pup, raja (0 redonda, 1 rendija), parp, parp2, ceja, cuenca, mira"""
    x,y,z=c
    def lado(s,q):
        o=np.array([s*x,y,z]);R=giro(0,s*k.get('gira',12));rr=np.array(np.broadcast_to(r,3),float);r1=rr.max()
        inc=giro(0,-s*k.get('inc',0))
        if 'luz' in k:
            # ojo de luz: almendra encendida en una cuenca oscura, sin globo ni pupila realistas
            kl=[hx(q_) for q_ in k['luz']];pon('cab',[el(o-[0,0,.012],rr*1.12,k.get('cuenca','#1c1030'),R,12,20)],'plas',.05,'cuencaL',ao='ojo');v,f_,_c=el([0,0,0],rr,kl[0],None,16,26);u_=np.hypot(v[:,0]/rr[0],v[:,1]/rr[1])*(v[:,2]>0)+1.*(v[:,2]<=0);C=np.where((u_<.34)[:,None],kl[2],np.where((u_<.68)[:,None],kl[1],kl[0]));V_=v@R.T+o;pon('cab',(V_,f_,C),'luz',0,'ojoL')
            if k.get('brillo'): L_=lambda a,b,e:o+(np.array([a*rr[0],b*rr[1],np.sqrt(max(.05,1-a*a-b*b))*rr[2]])*1.0)@R.T;pon('cab',[el(L_(-.30,.36,1),(r1*.24,r1*.24,r1*.10),'#ffffff',R,7,12),el(L_(.30,-.34,1),(r1*.12,r1*.12,r1*.06),'#bfe4ff',R,6,9)],'luz',0,'brilloL')
        else: pon('cab',[el(o,rr,k.get('blanco','#fff6d8'),R,14,22)],'brillo',.8,'globo',ao='ojo')
        d=nor([s*k.get('ab',.16),0,1]);ri=r1*k.get('tam',.66);a=np.linspace(0,2*PI_,25)[:-1];U=np.cross([0,1,0],d);W_=np.cross(d,U);cap=[]
        def disco(rad,col,al,sx=1.): 
            V_=[o+d*(np.sqrt(max(0,1-0))*0)];V_=[]
            for t in(1.,.55,0): 
                for b in a: p=U*np.cos(b)*rad*t*sx+W_*np.sin(b)*rad*t;h=np.sqrt(max(0,1-(np.linalg.norm(p)/r1)**2))*r1*.985;V_.append(o+p+d*(h+al))
            n=24;F_=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(2) for j in range(n)];return (np.array(V_),F_ if normales(np.array(V_),F_)[0]@d>0 else [q_[::-1] for q_ in F_],col)
        if 'luz' not in k:
         G=[disco(ri,np.array([.45,.35,.35])*hx(k['iris']),.002),disco(ri*.86,k['iris'],.005),disco(ri*.60,k['iris2'],.008)]
         pon('pu',G,'brillo',.6,'iris',ao='ojo2',cerrado=False);pon('pu',[disco(ri*.46 if not k.get('raja') else ri*.80,k.get('pup','#140c16'),.012,1. if not k.get('raja') else .24)],'brillo',.6,'pupila',ao='ojo2',cerrado=False)
         pb=o+U*(-ri*.34)+W_*ri*.40+d*(np.sqrt(max(0,r1**2-(ri*.52)**2))+.016);pon('pu',[el(pb,(r1*.17,r1*.17,r1*.05),'#ffffff',None,6,9)],'luz',0,'brilloJ',ao='ojo3')
        # parpados: medias esferas con canto grueso que giran sobre el eje x del ojo
        for h,y0,y1,kk,g_ in(('pa',0,.5,k['parp'],1.10),('pb',.5,1.,k.get('parp2',k['parp']),1.075)):
            th=np.linspace(0,PI_/2,8);ph=np.linspace(0,2*PI_,27)[:-1];sg=1 if h=='pa' else -1;V_=np.array([[np.sin(t)*np.cos(p),sg*np.cos(t),np.sin(t)*np.sin(p)] for t in th for p in ph])*np.array([rr[0]*g_*1.03,max(rr[1],rr[2])*g_,max(rr[1],rr[2])*g_])+o;n=26;F_=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(7) for j in range(n)];V_=(V_-o)@inc.T+o;n0=normales(V_,F_);F_=F_ if ((V_-o)*n0).sum()>0 else [q_[::-1] for q_ in F_];ed=V_[-26:];pon(h,[(V_,F_,kk),(*tubo(np.concatenate([ed,ed[:1]]),r1*.075,up=(0,1,0),m=7,cap=False)[:2],np.clip(hx(kk)*.72,0,1))],'piel',.1,'parpJ'+h,ao='parp'+h,cerrado=False)
        if k.get('ceja'):
            cj=k.get('cejap') or [(1.7,1.32,-.20),(.6,1.42,.62),(-.55,1.02,.92),(-1.4,.55,.80)];pon('ce'+q,[tb([[s*(x+a_*r1),y+b_*r1,z+c_*r1] for a_,b_,c_ in cj],lambda t,q_:r1*(.10+.38*np.sin(PI_*np.clip(t*.9+.05,0,1))**.7),k['ceja'],14,10)]+[pua([s*(x+a_*r1),y+(b_+.25)*r1,z+c_*r1],[s*(x+a_*1.35*r1),y+(b_+1.0)*r1,z+(c_-.35)*r1],r1*.20,k['ceja']) for a_,b_,c_ in(k.get('cejapuas') or ())],'plas',.2,'cejaJ')
    two(lado)
def piedra(c,r,cols,s=0,R=None,np_=16,n=13,m=20,mus=None,est=5.,duro=.045,grieta=.5):
    """roca tallada: elipsoide cortado por planos, con caras de tono propio, estratos, cantos claros y musgo arriba"""
    g=np.random.default_rng(s+7);c=np.asarray(c,float);r=np.broadcast_to(np.asarray(r,float),3);v,f=elip([0,0,0],(1,1,1),n,m);d=v/np.linalg.norm(v,axis=1,keepdims=True);gl_=PI_*(1+5**.5);i=np.arange(np_)+.5;ph=np.arccos(1-2*i/np_);th=gl_*i+g.random()*6;Q=np.column_stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)])+g.normal(0,.16,(np_,3));Q/=np.linalg.norm(Q,axis=1,keepdims=True);h=g.uniform(.80,1.0,np_);K=np.where(d@Q.T>.05,h/np.maximum(d@Q.T,.05),9.);j=K.argmin(1);K2=np.sort(K,1);rad=K2[:,0]-duro*np.exp(-(K2[:,1]-K2[:,0])/.05);v=d*rad[:,None];tn=g.uniform(-.09,.09,np_)
    v=v*r;v=v@np.asarray(R).T if R is not None else v;v=v+c;A,B__,D__=map(hx,cols[:3]);C=np.tile(A,(len(v),1));q=ruido3(v,est*.8,s);st=((v[:,1]*est+.9*q+.15*v[:,0]*est)%1);C=np.where((st<.20)[:,None],D__,np.where((st>.78)[:,None],B__,C));C=C*(1+tn[j])[:,None];can=(K2[:,1]-K2[:,0])<.035;C=np.where((can&(v[:,1]>c[1]-r[1]*.2))[:,None],C*.5+hx(cols[3] if len(cols)>3 else '#e4dce0')*.5,C);C=np.where((np.abs(ruido3(v,est*.55,s+3))<.018*grieta*2)[:,None],D__*.62,C)
    if mus: nn=normales(v,f);nn=nn if nvol(v,f)>0 else -nn;w=nn[:,1]+.35*ruido3(v,6,s+5);C=np.where((w>.62)[:,None],np.where((ruido3(v,11,s)>.1)[:,None],hx(mus[1]),hx(mus[0])),C)
    return (v,f,np.clip(C,0,1))
def gema(a,b,r,k,k2='#ffffff',m=6,s=0):
    """cristal facetado de a hacia b"""
    a,b=np.asarray(a,float),np.asarray(b,float);h=np.linalg.norm(b-a);v,f=torno(a,[(-.02,r*.72),(h*.14,r),(h*.62,r*.86),(h*.90,r*.36),(h,.004)],m,alinea([0,0,1],(b-a)/h));t=(v-a)@(b-a)/h/h;fa=np.arctan2(*((v-a)@alinea([0,0,1],(b-a)/h))[:,:2].T);C=np.where((np.round(fa/(2*PI_)*m)%2==0)[:,None],hx(k),mix(hx(k)[None],hx(k2)[None],[.45])[0]);C=np.where((t>.6)[:,None],C*.45+hx(k2)*.55,C);return (v,f,C)
def placasJ(R_,L0,n,y0,y1,cols,ang=.95,sal=.045,m=13,alto=None):
    """placas del vientre a lo largo de una cuerda: arcos solapados. R_(t) radio"""
    G=[];h=alto or (y1-y0)/n*.62
    for i in range(n):
        y=y0+(y1-y0)*i/(n-1);r=R_(y/L0);aa=np.linspace(-1.,1.,m);V_=[]
        for dy,dr in((h*1.0,-.02),(h*.7,sal*.5),(-h*.3,sal*1.2),(-h*.72,sal),(-h*.75,-.01)): V_+=[[np.sin(x*ang)*(r+dr)*.99,y+dy-h*.3*x*x,np.cos(x*ang)*(r+dr)] for x in aa]
        V_=np.array(V_);ff=[(k*m+j,k*m+j+1,(k+1)*m+j+1,(k+1)*m+j) for k in range(4) for j in range(m-1)];nn=normales(V_,ff);ff=ff if nn[:,2].mean()>0 else [q[::-1] for q in ff];G.append((V_,ff,np.repeat(np.array([hx(cols[0]),hx(cols[0]),hx(cols[1]),hx(cols[2]),hx(cols[0])]),m,0)))
    return G
def membr(R0_,R1_,n=5,pan=.06,kA='#4fd0c8',kB='#1f7a90',borde=None,mord=.18,g=.014,lat=(1,0,0)):
    """tela entre dos radios (listas de puntos) con borde mordido y panza lateral; dos caras"""
    m=len(R0_);V_=[];C_=[];lat=np.asarray(lat,float)
    for u in np.linspace(0,1,n):
        for j in range(m): t=j/(m-1);p=R0_[j]*(1-u)+R1_[j]*u;ba=R0_[0]*(1-u)+R1_[0]*u;p=p+(ba-p)*(mord*np.sin(PI_*u)*t**2)+lat*pan*np.sin(PI_*u)*np.sin(PI_*t*.9);V_.append(p);C_.append(hx(borde) if borde and t>.93 else mix(hx(kB)[None],hx(kA)[None],[min(1,t*1.2)])[0])
    V_=np.array(V_);C_=np.array(C_);ff=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(n-1) for j in range(m-1)];nn=normales(V_,ff);M_=len(V_);return (np.concatenate([V_+nn*g/2,V_-nn*g/2]),ff+[tuple(x+M_ for x in q[::-1]) for q in ff],np.concatenate([C_,C_*.86]))
def cresta(pts,alto,kE,kA,kB,borde=None,g=.03,incl=.35,m=8,pan=.03,mord=.25,eje=1,sal=(0,0,-1),nt=4):
    """aleta dorsal: radios curvos en los puntos dados y tela entre ellos. alto(i,t)"""
    S=[];n=len(pts);G=[];sal=np.asarray(sal,float);tg=np.zeros(3);tg[eje]=1
    for i,p in enumerate(pts): t=i/(n-1);h=alto(t)*(1 if i%2==0 else .82);p=np.asarray(p,float);S.append(spl([p-sal*.03,p+sal*h*.55+tg*h*incl*.35,p+sal*h+tg*h*incl],m));G.append(tb(S[-1],lambda t_,q:g*(1.08-t_)+.002,kE,m,7))
    return [membr(S[i],S[i+1],nt,pan,kA,kB,borde,mord,lat=np.cross(sal,tg)) for i in range(n-1)],G
def abani(P0_,R,rad,kE,kA,kB,borde=None,s=1,g=.028,m=10,pan=.05,mord=.24,curv=.06,nt=5):
    """abanico: radios [(x,y)] en el plano local de R, con tela mordida"""
    S=[];G=[];P0_=np.asarray(P0_,float)
    for x,y in rad: q=np.array([s*x,y,0]);b=q*.10;S.append(P0_+spl([b*.3,q*.5+np.array([0,curv,.04]),q],m)@R.T);G.append(tb(S[-1],lambda t_,q_:g*(1.08-t_)+.002,kE,m,7))
    return [membr(S[i],S[i+1],nt,pan,kA,kB,borde,mord,lat=R[:,2]) for i in range(len(S)-1)],G
# ---- cierre: normales, oclusion y binario
def guarda():
    dirs=[];g_=(1+5**.5)/2
    for i in range(22): zc=1-(i+.5)/22;a=2*PI_*i/g_;s=np.sqrt(1-zc*zc);dirs.append((s*np.cos(a),s*np.sin(a),zc))
    dirs=np.array(dirs);AR={}
    for q in PZ: AR.setdefault(q['ao'],[]).append(q)
    Ps,Ns,Cs,Ks,SI,SW,IXS=[[] for _ in range(7)];b=0
    for k,L in AR.items():
        vs=[];ts=[];o=0
        for q in L: t=np.array([(f[i],f[i+1],f[0]) for f in q['f'] for i in range(1,len(f)-1)],int);q['T']=t;vs.append(q['v']);ts.append(t+o);o+=len(q['v'])
        bv=BVHTree.FromPolygons([Vector(p) for p in np.concatenate(vs)],[tuple(int(i) for i in t) for t in np.concatenate(ts)])
        for q in L:
            v,t=q['v'],q['T'];fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);N=np.zeros_like(v)
            for j in range(3): np.add.at(N,t[:,j],fn)
            N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;q['N']=N
            if q['m']=='luz' : q['O']=np.ones(len(v));continue
            tx=np.cross(N,np.where(np.abs(N[:,:1])>.8,[[0,1,0]],[[1,0,0]]));tx/=np.linalg.norm(tx,axis=1,keepdims=True)+1e-9;ty=np.cross(N,tx);O_=np.zeros(len(v));rd=q['rad'];eps=.004
            for i in range(len(v)):
                p=Vector(v[i]+N[i]*eps);h=0
                for d in dirs:
                    r=bv.ray_cast(p,Vector(tx[i]*d[0]+ty[i]*d[1]+N[i]*d[2]),rd)
                    if r[0] is not None: h+=1-r[3]/rd*.7
                O_[i]=1-h/len(dirs)
            q['O']=np.clip(O_/max(np.percentile(O_,80),.3),0,1)**.8*.75+.25*np.clip(O_,0,1)
    for pid,q in enumerate(PZ):
        n=len(q['v']);v=q['v']/np.array([1,q['L'],1]);N=q['N']/np.array([1,q['L'],1]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;kl=KM_[q['m']];gl=q['gl'] if q['gl'] is not None else (.5 if q['m'] in('plas','brillo') else 0 if kl else .05)
        Ps.append(v);Ns.append(N);Cs.append(np.clip(q['c'],0,1));Ks.append(np.column_stack([np.full(n,((pid*7)%230+20)/255),np.full(n,kl/255),q['O'],np.full(n,gl)]));SI.append(np.column_stack(q['w'][:2]).astype(int));SW.append(np.column_stack([1-q['w'][2],q['w'][2]]));IXS.append(q['T']+b);b+=n
    c_=np.concatenate;P_=c_(Ps);nt=sum(map(len,IXS));esc=32000/max(1.6,np.abs(P_).max());hd=json.dumps(dict(v=b,t=nt,esc=esc,n=BN,h=BH.round(5).tolist(),ex=HJ['ex'],w=4 if b>65535 else 2)).encode();hd+=b' '*((-len(hd))%4);u8=lambda a:np.round(np.clip(a,0,1)*255).astype('u1').tobytes()
    with open(f'/home/claude/rk5/assets/{ID}.bin','wb') as f: f.write(struct.pack('<I',len(hd))+hd+np.round(P_*esc).astype('<i2').tobytes()+(b'\0\0' if b*3%2 else b'')+c_(IXS).astype('<u4' if b>65535 else '<u2').tobytes()+(b'\0\0' if nt*3%2 and b<=65535 else b'')+np.round(c_(Ns)*127).astype('i1').tobytes()+u8(c_(Cs))+u8(c_(Ks))+c_(SI).astype('u1').tobytes()+u8(c_(SW)))
    print(ID,'TRI',nt,'VERT',b,'nan',bool(np.isnan(P_).any()),'max',round(float(np.abs(P_).max()),2));cu={}
    for q in PZ: cu[q['n']]=cu.get(q['n'],0)+len(q['v'])
    print(sorted(cu.items(),key=lambda x:-x[1])[:14])
exec(compile(open(f'/home/claude/fig/j/{ID}.py').read(),ID+'.py','exec'),globals())
import os
if os.path.exists(f'/home/claude/mod/j_{ID}.py'):
    sys.path.insert(0,'/home/claude/mod');import kj;exec(compile(open(f'/home/claude/mod/j_{ID}.py').read(),'j_'+ID+'.py','exec'),{**{k:v for k,v in vars(kj).items() if not k.startswith('__')},'pon':pon,'h0':h0,'BN':BN,'cuer_':cuer_})
guarda()
