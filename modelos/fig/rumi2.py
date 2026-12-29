import sys;sys.path.insert(0,'/home/claude/fig')
from escena import *;from cara import *;from cuerpo import *
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline
import bmesh
rng=np.random.default_rng(7);PI_=np.pi
hx=lambda h:np.array([int(h.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)])
mix=lambda a,b,t:a+(b-a)*np.asarray(t)[...,None]
def suave(t): t=np.clip(t,0,1);return t*t*(3-2*t)
# ---------- cuerpo ----------
V,F=base()
for n,k in [('macrodetails/caucasian-female-young',1),('macrodetails/universal-female-young-averagemuscle-averageweight',.6),('macrodetails/universal-female-young-averagemuscle-minweight',.4),('macrodetails/proportions/female-young-averagemuscle-averageweight-idealproportions',1),
  ('neck/neck-scale-horiz-decr',.6),('neck/neck-scale-depth-decr',.5),('measure/measure-upperleg-height-incr',.5),('measure/measure-lowerleg-height-incr',.65),('measure/measure-shoulder-dist-decr',.35),('measure/measure-waist-circ-decr',.3)]: target(V,n,k)
for s in 'lr': target(V,f'armslegs/{s}-hand-scale-incr',.35)
P=conv(V);HU=huesos(P);B,W=pesos(len(P))
par={b:q['parent'] for b,q in SK['bones'].items()}
def baja(b,r):
    while b:
        if b==r: return True
        b=par[b]
    return False
iH=[i for i,b in enumerate(B) if baja(b,'head')];wh=W[:,iH].sum(1)
wa={s:W[:,[i for i,b in enumerate(B) if baja(b,'shoulder01.'+s) and not b.startswith('shoulder01')]].sum(1) for s in 'LR'}
wf={s:W[:,[i for i,b in enumerate(B) if baja(b,'foot.'+s)]].sum(1) for s in 'LR'}
FB=[f for g_,f in F if g_=='body'];cuer=np.array(sorted({i for f in FB for i in f}));T=cKDTree(P[cuer])
bon=lambda n:HU[n][0];pie=P[cuer][:,2].min()
def pw(Q,k=6,solo=None):
    if solo:
        w=np.zeros((len(Q),len(B)))
        for b,v in solo.items(): w[:,B.index(b)]=v
        return w
    d,i=T.query(Q,k);w=1/(d+1e-4);w/=w.sum(1,keepdims=True);return np.einsum('vk,vkb->vb',w,W[cuer[i]])
OB=[]  # (nombre, V, F, color/None, material, pesos, extras)
def mete(n,V_,F_,C=None,m='tela',w=None,uv=None,sub=0,sol=0,bis=0): OB.append(dict(n=n,V=np.asarray(V_,float),F=[tuple(int(i) for i in f) for f in F_],C=C,m=m,w=w,uv=uv,sub=sub,sol=sol,bis=bis))
def sub_malla(mask,off=0,it=0):
    """copia las caras del cuerpo cuyos vertices cumplen mask, separadas y alisadas"""
    fs=[f for f in FB if all(mask[i] for i in f)];ids=sorted({i for f in fs for i in f});m={i:k for k,i in enumerate(ids)};f2=[[m[i] for i in f] for f in fs];Q=P[ids].copy();N=normales(P,FB)[ids]
    nb=[set() for _ in ids];ed={}
    for f in f2:
        for a,b in zip(f,f[1:]+f[:1]): nb[a].add(b);nb[b].add(a);e=(min(a,b),max(a,b));ed[e]=ed.get(e,0)+1
    bo={i for e,c in ed.items() if c==1 for i in e};nb=[list(x) for x in nb];Q=Q+N*off
    for _ in range(it): Q=np.array([Q[i] if i in bo else .5*Q[i]+.5*Q[nb[i]].mean(0) for i in range(len(Q))])
    return Q,f2,np.array(ids)
def normales(Q,FF):
    N=np.zeros_like(Q)
    for f in FF:
        a=Q[f[0]];n=np.cross(Q[f[1]]-a,Q[f[2]]-a)
        for i in f: N[i]+=n
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def corta(Q,FF,planos):
    """corta la malla con planos (punto, normal): se queda lo que esta detras de la normal"""
    b=bmesh.new();vs=[b.verts.new(q) for q in Q]
    for f in FF:
        try: b.faces.new([vs[i] for i in f])
        except ValueError: pass
    for p,n in planos: bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=p,plane_no=n,clear_outer=True)
    b.verts.index_update();o=np.array([v.co[:] for v in b.verts]),[[v.index for v in f.verts] for f in b.faces];b.free();return o
def spl(L,n):
    L=np.asarray(L,float);t=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1)+1e-6)]);t/=t[-1];return CubicSpline(t,L)(np.linspace(0,1,n))
def marco(L,up):
    t=np.gradient(L,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)
    u=up(L) if callable(up) else np.tile(np.asarray(up,float),(len(L),1));u=u-(u*t).sum(1,keepdims=True)*t;u/=np.linalg.norm(u,axis=1,keepdims=True);return t,u,np.cross(t,u)
def tubo(L,r,up=(0,-1,0),m=24,cap=True):
    """L: puntos. r(t,a)->radio. a=0 mira hacia up"""
    n=len(L);t,u,v=marco(L,up);a=np.linspace(0,2*PI_,m,endpoint=False);tt=np.linspace(0,1,n);A,TT=np.meshgrid(a,tt);R=r(TT,A)if callable(r) else np.full(A.shape,r);R=np.broadcast_to(R,A.shape)
    Q=(L[:,None]+R[...,None]*(np.cos(A)[...,None]*u[:,None]+np.sin(A)[...,None]*v[:,None])).reshape(-1,3);f=[]
    for i in range(n-1):
        for j in range(m): k=(j+1)%m;f.append((i*m+j,i*m+k,(i+1)*m+k,(i+1)*m+j))
    if cap: f+=[tuple(range(m))[::-1],tuple((n-1)*m+j for j in range(m))]
    return Q,f,TT.ravel(),A.ravel()
def une(L):
    V_=[];F_=[];C_=[];k=0
    for v,f,c in L: V_.append(v);F_+=[tuple(i+k for i in q) for q in f];C_.append(np.broadcast_to(c,(len(v),3)));k+=len(v)
    return np.concatenate(V_),F_,np.concatenate(C_)
def elip(c,r,n=14,m=20,R=None):
    a=np.linspace(0,PI_,n);b=np.linspace(0,2*PI_,m,endpoint=False);A,BB=np.meshgrid(a,b,indexing='ij');Q=np.stack([np.sin(A)*np.cos(BB)*r[0],np.sin(A)*np.sin(BB)*r[1],np.cos(A)*r[2]],-1).reshape(-1,3)
    if R is not None: Q=Q@np.asarray(R).T
    f=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n-1) for j in range(m)];return Q+c,f
PIEL,PIEL2=hx('#f6c49c'),hx('#d98c70');RO,RO2=hx('#ff4fa3'),hx('#c22b7d');BL,BL2=hx('#fff8fc'),hx('#cdbfe6');NA,ORO=hx('#2c2140'),hx('#ffc93a');AZ,LI=hx('#4fd6f2'),hx('#c29bff');RUB,RUB2,PK=hx('#ffd876'),hx('#d99a3a'),hx('#ff6fb8')
# piel: fuera cabeza y todo lo que tapa la ropa
z0=lambda b:bon(b)[2]
zc=z0('spine05')+.03;arr=P[:,2]
visto=(wh<.5)&~((wf['L']+wf['R'])>.5)
tors=(wa['L']+wa['R']<.5);z_cad=z0('upperleg01.L');z_pec=z0('shoulder01.L')
tapa=tors&((arr<z_pec-.05)&(arr>z0('spine03')+.055)|(arr<z0('spine04')-.03)&(arr>z_cad-.055))
tb={}
for s in 'LR':
    a_,b_=bon('upperarm01.'+s),bon('lowerarm01.'+s);k_=((P-a_)@(b_-a_))/((b_-a_)@(b_-a_));tapa|=(wa[s]>.5)&(k_<.80)
    a_,b_=bon('lowerleg01.'+s),bon('foot.'+s);tapa|=tors&(P[:,2]<a_[2]+(b_[2]-a_[2])*.44)&(P[:,0]*(1 if s=='L' else -1)>0)
for s in 'LR':
    a_,b_=bon('upperleg01.'+s),bon('lowerleg01.'+s);tapa|=tors&(P[:,2]<z_cad+.03)&(P[:,2]>a_[2]+(b_[2]-a_[2])*.17)
tapa|=(np.abs(P[:,0])>.088)&(arr>z_pec-.06)&(wa['L']+wa['R']<=.5)
Q,f,ids=sub_malla(visto&~tapa)
c=np.tile(PIEL,(len(Q),1));N=normales(P,FB)[ids];c=mix(c,PIEL2,.42*suave((-N[:,2]-.1)/.9)+.30*suave((N[:,1]+.1)/1.1));c=mix(c,hx('#ff9f88'),.45*np.exp(-.5*((Q[:,2]-z0('lowerleg01.L')-.015)/.028)**2)*(Q[:,1]<bon('lowerleg01.L')[1]))
c=mix(c,PIEL2,.62*suave((Q[:,2]-(z0('head')-.125))/.075)*(np.abs(Q[:,0])<.07))
# uñas
for s in 'LR':
    for d in range(1,6):
        h,t,_=HU[f'finger{d}-3.{s}'];ax=(t-h)/np.linalg.norm(t-h);k=((Q-h)@ax)/np.linalg.norm(t-h);dd=np.linalg.norm(Q-h-np.outer((Q-h)@ax,ax),axis=1);c[(k>.62)&(dd<.012)]=AZ if d!=4 else RO
mete('piel',Q,f,c,'piel',W[ids])
# ---------- cabeza ----------
h0=bon('head');O=np.array([0,h0[1]+.012,h0[2]-.074]);Vc,Fc,uv=cabeza(38,40);mete('cabeza',Vc+O,Fc,None,'cara',pw(Vc,solo={'head':1}),uv=uv)
hw=lambda Q:pw(Q,solo={'head':1})
# ---------- pelo ----------
cen=np.array([0,.018,.60*H])
def mechon(L,w,th,pr=None,col=RUB,pt=PK,g0=.55,g1=.95,n=26,ref=None,lift=0,rz=0,som=1.):
    """mechon macizo: seccion de gota con lomo. L puntos en espacio de cabeza"""
    Lp=spl(L,n);cc=cen if ref is None else np.asarray(ref);t,u,v=marco(Lp,lambda q:q-cc);tt=np.linspace(0,1,n)
    if rz: a=rz*tt;u,v=u*np.cos(a)[:,None]+v*np.sin(a)[:,None],v*np.cos(a)[:,None]-u*np.sin(a)[:,None]
    pr=pr or (lambda t:np.sin(PI_*np.clip(.16+.84*t,0,1))**.75*(1-.25*t)+.02);W_=w*pr(tt)*(1-suave((tt-.80)/.2)*.92);T_=th*pr(tt)*(1-suave((tt-.80)/.2)*.92)
    S=[(-1,0),(-.72,.50),(-.34,.86),(-.10,.74),(.12,1.0),(.48,.82),(.80,.44),(1,0),(.55,-.42),(0,-.55),(-.55,-.42)];m=len(S);S=np.array(S)
    Q=(Lp[:,None]+W_[:,None,None]*S[None,:,0,None]*v[:,None]+T_[:,None,None]*S[None,:,1,None]*u[:,None]).reshape(-1,3);f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]+[tuple(range(m))[::-1],tuple((n-1)*m+j for j in range(m))]
    TT=np.repeat(tt,m);J=np.tile(np.arange(m),n);c=mix(np.tile(col,(len(Q),1)),RUB2 if col is RUB else col*.72,som*(.55*np.isin(J,[3])+.60*np.isin(J,[8,9,10])+.30*np.isin(J,[0,7])+.35*np.exp(-TT/.10)));br=np.exp(-.5*((TT-.30)/.07)**2)*np.isin(J,[2,4,5]);c=mix(c,hx('#fff3c4'),.65*br)
    if pt is not None: k=suave((TT-g0)/(g1-g0));c=mix(c,pt*np.where(np.isin(J,[3,8,9,10])[:,None],.74,1.),k)
    return Q,f,np.clip(c,0,1)
def sobre(a,u,f): return sup(np.radians(a),u,False)*H*np.array([1+f,1+f,1])+np.array([0,0,f*.35*H*max(0,(u-.6)/.4)])
exec(open('/home/claude/fig/pelo2.py').read())
# diadema, flor, coleteros, gafas y pendientes
AC=[]
L_=np.array([sup(np.array(PI_/2*np.sign(q)),np.array(u),False)*H*[1.135,1,1]+[0,-.022,.0] for q,u in [(-1,u) for u in np.linspace(.50,.93,12)]]+[[x,-.020,H*(1.045+.030*(1-(x/.075)**2))] for x in np.linspace(-.055,.055,7)]+[sup(np.array(PI_/2),np.array(u),False)*H*[1.135,1,1]+[0,-.022,.0] for u in np.linspace(.93,.50,12)]);L_=spl(L_,60);v,f,tt,aa=tubo(L_,lambda t,a:np.sqrt(1/((np.cos(a)/.0065)**2+(np.sin(a)/.0135)**2)),up=lambda q:q-[0,-.02,.45*H],m=14);AC.append((v,f,BL))
for s in(1,-1):
    b=np.array([s*.108,.048,.925*H])
    a=np.linspace(0,2*PI_,40);R_=.034;c0=np.stack([np.zeros(40),np.cos(a)*R_,np.sin(a)*R_],1)+b;v,f,_t,_a=tubo(c0,lambda t,q:.013+.0035*np.cos(q*3+t*70),up=(1,0,0),m=12,cap=False);AC.append((v,f,AZ if s<0 else ORO))
    # estrella colgando
    e=np.array([s*.128,-.004,.235*H]);st=[];n=10
    for i in range(n): r=.021 if i%2==0 else .0095;q=i/n*2*PI_;st.append([0,np.sin(q)*r,np.cos(q)*r])
    st=np.array(st);v=np.concatenate([st+[.0,0,0],[[s*.007,0,0],[-s*.007,0,0]]])+e;f=[(i,(i+1)%n,n) for i in range(n)]+[((i+1)%n,i,n+1) for i in range(n)];AC.append((v,f,ORO));v,f,_t,_a=tubo(np.array([e+[0,0,.02],e+[0,0,.034],e+[0,0,.05]]),.0016,up=(0,1,0),m=8);AC.append((v,f,ORO))
fl=sobre(-44,.86,.30);ff=[]
nz=(fl-cen)/np.linalg.norm(fl-cen);t1=np.cross(nz,[0,0,1]);t1/=np.linalg.norm(t1);t2=np.cross(nz,t1);R=np.stack([t1,t2,nz],1)
for i in range(5): q=i/5*2*PI_+.3;p=fl+(t1*np.cos(q)+t2*np.sin(q))*.027;v,f=elip(p,(.024,.019,.009),10,14,R@rot([0,0,1],q));AC.append((v,f,mix(hx('#ff9ad2')[None],RO,[.45*(i%2)])[0]))
v,f=elip(fl+nz*.007,(.013,.013,.009),10,14,R);AC.append((v,f,ORO))
v,f,c=une(AC);mete('adornos',v+O,f,c,'plas',hw(v))
# gafas de sol subidas
GA=[]
for s in(1,-1):
    c0=np.array([s*.050,-.108,.915*H]);n=np.array([s*.26,-.74,.60]);n/=np.linalg.norm(n);x=np.cross([0,0,1],n);x/=np.linalg.norm(x);y=np.cross(n,x);a=np.linspace(0,2*PI_,44,endpoint=False);rr=1+.10*np.cos(2*a)
    ring=c0+np.outer(np.cos(a)*.041*rr,x)+np.outer(np.sin(a)*.030*rr,y);rg=np.concatenate([ring,ring[:1]]);v,f,_t,_a=tubo(rg,.0050,up=n,m=10,cap=False);GA.append((v,f,NA));v=np.concatenate([ring,[c0+n*.006]]);GA.append((v,[(i,(i+1)%44,44) for i in range(44)],hx('#8a5cff')))
v,f,_t,_a=tubo(spl([[-.014,-.116,.915*H],[0,-.120,.925*H],[.014,-.116,.915*H]],8),.0045,up=(0,-1,0),m=8);GA.append((v,f,NA));v,f,c=une(GA);mete('gafas',v+O,f,c,'brillo',hw(v))
# ---------- ropa ----------
cx_=lambda z:np.array([0,np.interp(z,[z_cad,z0('spine01')],[bon('spine05')[1],bon('spine02')[1]])+0,z])
TP=P[cuer][(wa['L']+wa['R']<.45)[cuer]&(wh<.3)[cuer]]
def funda(za,zb,off,n=40,m=96,ab=0.,ce=None,zmax=None):
    """prenda por anillos: radio = lo que mide el torso en cada angulo + holgura. ab: apertura delantera (rad) funcion de t"""
    zs=np.linspace(za,zb,n);g_=np.linspace(-PI_,PI_,73);R=np.zeros((n,72));cy_=[]
    for i,z in enumerate(zs):
        q=TP[np.abs(TP[:,2]-min(z,zmax or 9))<.014];c_=np.interp(z,[z_cad,z0('spine02'),z_pec,z0('neck01')+.02],[cw0,bon('spine03')[1]-.005,bon('spine02')[1]-.0,bon('neck01')[1]]);cy_.append(c_);a=np.arctan2(q[:,0],-(q[:,1]-c_));d=np.hypot(q[:,0],q[:,1]-c_);b=np.digitize(a,g_)-1
        for k in range(72): x=d[(np.minimum((b-k)%72,(k-b)%72)<=1)];R[i,k]=x.max() if len(x) else np.nan
        k=np.isnan(R[i]);R[i,k]=np.interp(np.flatnonzero(k),np.flatnonzero(~k),R[i,~k],period=72)
    for _ in range(5): R=(np.roll(R,1,1)+2*R+np.roll(R,-1,1))/4;R[1:-1]=(R[:-2]+2*R[1:-1]+R[2:])/4
    gc=(g_[:-1]+g_[1:])/2;Q=[];cl=ab==0
    for i,z in enumerate(zs):
        t=i/(n-1);w0=ab(t) if callable(ab) else ab;a=np.linspace(-PI_,PI_,m,endpoint=False) if cl else np.linspace(w0,2*PI_-w0,m);o_=off(t,a) if callable(off) else off;r_=np.interp((a+PI_)%(2*PI_)-PI_,gc,R[i],period=2*PI_)+o_;Q.append(np.stack([np.sin(a)*r_,cy_[i]-np.cos(a)*r_,np.full(m,z)],1))
    f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m if cl else m-1)];return np.concatenate(Q),f,np.repeat(np.linspace(0,1,n),m),n,m
cw0=TP[np.abs(TP[:,2]-z_cad)<.02][:,1].mean()
zt=z_pec-.030;zb=z0('spine03')+.040;Q,f,tt,n_,m_=funda(zb,zt,lambda t,a:.009+.014*np.exp(-t/.13)+.0045*np.sin(a*9+t*9)*np.exp(-t/.30),13,40)
N=normales(Q,f);N*=np.sign((N*(Q-[0,cw0,0])*[1,1,0]).sum(1).mean());an=np.arctan2(Q[:,0],-(Q[:,1]-cw0));Q[:,2]+=.010*np.cos(an)*suave((tt-.8)/.2)-.012*np.cos(an)*(1-suave(tt/.2));plie=np.sin(an*9+tt*9)*np.exp(-tt/.35);c=mix(np.tile(BL,(len(Q),1)),BL2,np.clip(.55*suave((-N[:,2]+.12))+.40*suave(-plie)*np.exp(-tt/.4)+.25*suave((N[:,1]+.2)),0,1));c[tt>.955]=RO;mete('camiseta',Q,f,c,'tela',None)
# lazo de corazones
yb_=lambda x,z:Q[np.argmin((Q[:,0]-x)**2+(Q[:,2]-z)**2+(Q[:,1]>0)*9)][1]
zl=z_pec-.075;LZ=[]
for s in(1,-1):
    a=np.linspace(0,2*PI_,30,endpoint=False);hxx=.0165*16*np.sin(a)**3/16;hzz=.0165*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))/16;q=np.stack([hxx*1.25,np.zeros(30),hzz*1.25],1)@rot([0,1,0],s*PI_*.44).T;c0=np.array([s*.027,yb_(s*.027,zl)-.010,zl]);v=np.concatenate([q+c0,q*.72+c0+[0,-.010,0],q+c0+[0,.008,0]]);v=np.concatenate([v,[c0+[0,-.012,0]]]);f=[(i,(i+1)%30,30+(i+1)%30,30+i) for i in range(30)]+[(60+i,60+(i+1)%30,(i+1)%30,i) for i in range(30)]+[(30+i,30+(i+1)%30,90) for i in range(30)];LZ.append((v,f,RO))
v,f=elip(np.array([0,yb_(0,zl)-.012,zl]),(.011,.010,.012));LZ.append((v,f,ORO));v,f,c=une(LZ);mete('lazo',v,f,c,'plas',None)
# chaqueta bomber abierta
def leop(p,s=1.):
    q=np.sin(p[:,0]*210+np.sin(p[:,2]*160)*1.6)*np.sin(p[:,2]*190+p[:,1]*150+np.sin(p[:,0]*120));c=np.tile(hx('#ffce8a'),(len(p),1));c[q>.26]=hx('#c47a34');c[q>.50]=hx('#5b3024');return c
EL=[];zb=z0('spine03')+.028;zj=z0('neck01')+.004;abr=lambda t:.62-.16*suave(t/.5)+.10*suave((t-.6)/.4)
Q,f,tt,n_,m_=funda(zb,zj,lambda t,a:.024+.020*np.exp(-.5*((t-.14)/.12)**2)+.0095*np.sin(t*25+.7*np.cos(a*2))*(1-suave((t-.62)/.3)),23,38,ab=abr)
N=normales(Q,f);N*=np.sign((N*(Q-[0,cw0,0])*[1,1,0]).sum(1).mean());an=np.arctan2(Q[:,0],-(Q[:,1]-cw0));q=np.sin(tt*25+.7*np.cos(an*2));c=mix(np.tile(RO,(len(Q),1)),RO2,np.clip(.45*suave((-N[:,2]+.05))+.34*suave(-q)*(1-suave((tt-.62)/.3))+.25*suave(N[:,1]),0,1));mete('chaqueta',Q,f,c,'tela',None)
G=Q.reshape(n_,m_,3)
v,f,t_,a_=tubo(spl(G[0],44)+[0,0,-.016],lambda t,a:np.sqrt(1/((np.cos(a)/.012)**2+(np.sin(a)/.023)**2)),up=lambda q:(q-[0,cw0,0])*[1,1,0],m=8);EL.append((v,f,leop(v)))
v,f,t_,a_=tubo(spl(G[-1],30)+[0,0,.014],lambda t,a:np.sqrt(1/((np.cos(a)/.011)**2+(np.sin(a)/.024)**2)),up=lambda q:(q-[0,bon('neck01')[1],0])*[1,1,0]+[0,0,-.03],m=8);EL.append((v,f,leop(v)))
for k in(0,-1): v,f,t_,a_=tubo(spl(G[:,k],22)+[0,-.004,0],.0062,up=(0,-1,0),m=6);EL.append((v,f,mix(np.tile(ORO,(len(v),1)),hx('#c98a1e'),.8*(np.sin(t_*260)>0))))
# mangas abullonadas
for s in 'LR':
    a,b=bon('upperarm01.'+s),bon('lowerarm01.'+s);sg=1 if s=='L' else -1;L_=spl([a+(a-b)*.10+[0,0,.004],a+(b-a)*.35,a+(b-a)*.70,a+(b-a)*.93],20);r=lambda t,q:(.064+.032*np.sin(PI_*np.clip(t*.92+.10,0,1))**.8)*(1-.32*suave((t-.82)/.18))*(.62+.38*suave(t/.22))+.0045*1.7*np.sin(t*21+.7*np.cos(q))*np.sin(PI_*t)+.0025*np.cos(q*9)*suave((t-.6)/.4)
    v,f,tt,aa=tubo(L_,r,up=(0,-1,0),m=18,cap=False);N=normales(v,f);N*=np.sign(((v-L_[10])*N).sum(1).mean());q=np.sin(tt*21+.7*np.cos(aa));c=mix(np.tile(RO,(len(v),1)),RO2,.50*suave((-N[:,2]+.1))+.32*suave(-q)*np.sin(PI_*tt)+.25*suave(N[:,1]));mete('manga'+s,v,f,c,'tela',pw(v,solo={'upperarm01.'+s:.55,'upperarm02.'+s:.45}))
    # banda blanca en el hombro y puño de leopardo
    k=(np.abs(aa-PI_*(.5 if s=='L' else 1.5))<.16);
    L2=spl([a+(b-a)*.90,a+(b-a)*.96,a+(b-a)*1.02],5);v,f,tt,aa=tubo(L2,lambda t,q:.053+.009*np.sin(PI_*t)+.0012*0*q,up=(0,-1,0),m=26,cap=False);mete('puno'+s,v,f,leop(v),'tela',pw(v,solo={'upperarm02.'+s:.7,'lowerarm01.'+s:.3}))
v,f,c=une(EL);mete('elastico',v,f,c,'tela',None)
# falda plisada de cuadros
zw=z0('spine04')+.010;zh=z_cad-.078;cy=(P[cuer][(np.abs(P[cuer][:,2]-zw)<.01)&(np.abs(P[cuer][:,0])<.2)][:,1]).mean()
def an_c(z,off):
    q=P[cuer];q=q[(np.abs(q[:,2]-z)<.012)&(np.abs(q[:,0])<.24)];return np.abs(q[:,0]).max()+off,(q[:,1].max()-q[:,1].min())/2+off,(q[:,1].max()+q[:,1].min())/2
exec(open('/home/claude/fig/falda2.py').read())
# pantalon corto debajo
for s in 'LR':
    a_,b_=bon('upperleg01.'+s),bon('lowerleg01.'+s);sg=1 if s=='L' else -1;L_=spl([a_+[-sg*.004,.0,.012],a_+(b_-a_)*.10,a_+(b_-a_)*.25],7);LP=P[cuer][(P[cuer][:,0]*sg>0)&(wa['L']+wa['R']<.3)[cuer]]
    rr=[np.percentile(np.hypot(*(LP[np.abs(LP[:,2]-p[2])<.012]-p)[:,:2].T),97) for p in L_];v,f,tt,aa=tubo(L_,lambda t,q:np.interp(t,np.linspace(0,1,7),np.minimum(rr,np.interp(np.linspace(0,1,7),[0,.5,1],[.082,.092,.11])))+.009+.006*t,m=20,cap=True);c=np.tile(NA,(len(v),1));c[tt>.93]=RO;mete('short'+s,v,f,c,'tela',pw(v,solo={'upperleg01.'+s:1}))
# cinturon y colgantes
CI=[];a=np.linspace(0,2*PI_,121);a=np.linspace(0,2*PI_,49);L_=np.stack([np.sin(a)*(xw+.006),cw-np.cos(a)*(yw+.006),zw-.012+0*a],1);v,f,_t,_a=tubo(L_,lambda t,q:np.sqrt(1/((np.cos(q)/.006)**2+(np.sin(q)/.017)**2)),up=lambda q:(q-[0,cw,0])*[1,1,0],m=12,cap=False);CI.append((v,f,BL))
v,f=elip(np.array([0,cw-yw-.022,zw-.012]),(.026,.008,.020));CI.append((v,f,ORO))
for r0 in(.040,.062):
    a=np.linspace(-1.35,.15,13);L_=np.stack([np.sin(a)*(xw+.034),cw-np.cos(a)*(yw+.036),zw-.02-r0*np.sin(PI_*np.linspace(0,1,13))],1)
    for i in range(12):
        p=(L_[i]+L_[i+1])/2;d_=L_[i+1]-L_[i];d_/=np.linalg.norm(d_);q=np.linspace(0,2*PI_,7);nn=np.cross(d_,[0,0,1]) if i%2 else np.array([0,0,1.]);nn=nn-(nn@d_)*d_;nn/=np.linalg.norm(nn);c0=p+np.outer(np.cos(q)*.0115,d_)+np.outer(np.sin(q)*.0070,nn);v,f,_t,_a=tubo(c0,.0032,up=np.cross(d_,nn),m=4,cap=False);CI.append((v,f,ORO))
v,f,c=une(CI);mete('cinturon',v,f,c,'metal',pw(v,solo={'spine05':1}))
# colgante del cuello
a=np.linspace(-PI_,PI_,60);
# calentadores y plataformas
for s in 'LR':
    kn,an_=bon('lowerleg01.'+s),bon('foot.'+s);sg=1 if s=='L' else -1;L_=spl([kn+(an_-kn)*.34,kn+(an_-kn)*.62+[0,.006,0],kn+(an_-kn)*.88,an_+[0,.004,-.022]],27)
    r=lambda t,q:.055+.028*t**1.5+.0135*np.abs(np.sin(t*PI_*4.5+.5*np.sin(q+sg)))**.8*suave(t/.12)-.012*suave((.06-t)/.06)
    v,f,tt,aa=tubo(L_,r,up=(0,-1,0),m=20,cap=False);rb=np.cos(aa*30);h_=np.abs(np.sin(tt*PI_*4.5+.5*np.sin(aa+sg)))**.8;c=mix(np.tile(BL,(len(v),1)),hx('#e9a9d6'),.70*suave(1-h_*1.5));c=c;c[(tt<.075)]=RO;mete('calenta'+s,v,f,c,'tela',pw(v,solo={'lowerleg01.'+s:.3,'lowerleg02.'+s:.7}))
    # zapatilla
    q=P[cuer][(wf[s][cuer]>.5)];y0,y1=q[:,1].min()-.024,q[:,1].max()+.016;xc=q[:,0].mean();zt_=q[:,2].min();mx=(q[:,0].max()-q[:,0].min())/2;S=[];n2=22;ypr=lambda t:y0+(y1-y0)*t
    a=np.linspace(0,2*PI_,n2,endpoint=False);pl_=[]
    def horma(k,z,so=0):
        """contorno del pie en planta"""
        X,Y=[],[]
        for e in a:
            c_,s_=np.cos(e),np.sin(e);yy=(-np.sign(c_)*np.abs(c_)**.80);wd=.058-.008*suave((yy+.1)/.8)+.004*suave((-yy-.2)/.6);X.append(xc+sg*.006*(-yy)+np.sign(s_)*np.abs(s_)**.72*(wd+so)*k);Y.append((y0+y1)/2+yy*((y1-y0)/2+so))
        return np.stack([X,Y,np.full(n2,z)],1)
    ZS=[(-.076,1.0,.004),(-.066,1.0,.009),(-.046,1.0,.008),(-.044,1.0,.0105),(-.030,1.0,.0105),(-.028,1.0,.008),(-.004,1.0,.007),(.0,1.0,.003)];rg=[horma(k,zt_+z,so) for z,k,so in ZS];v=np.concatenate(rg);col=[BL,BL,BL,AZ,AZ,BL,BL,BL];c=np.repeat(np.array(col),n2,0);f=[(i*n2+j,i*n2+(j+1)%n2,(i+1)*n2+(j+1)%n2,(i+1)*n2+j) for i in range(len(rg)-1) for j in range(n2)]+[tuple(range(n2))[::-1],tuple((len(rg)-1)*n2+j for j in range(n2))];PZ=[(v,f,c)]
    up=[];cc=[]
    for t in np.linspace(0,1,7):
        hh=horma(1,0,-.002);yy=(hh[:,1]-y0)/(y1-y0);alt=.036+.050*suave((yy-.12)/.55)+.006*suave((yy-.8)/.2);ce=np.array([xc,y0+(y1-y0)*.66]);k=1-.10*t**2-.45*suave((t-.72)/.28)*(yy<.55)-.14*suave((t-.6)/.4);h2=hh.copy();h2[:,:2]=ce+(hh[:,:2]-ce)*k[:,None];h2[:,2]=zt_-.002+alt*np.sin(t*PI_/2)**.8;up.append(h2);cl=np.tile(hx('#ff86c4'),(n2,1));cl[yy<.20]=BL;cl[(yy>.80)]=RO;cl[np.abs(yy-.58)<.05]=AZ;cc.append(cl)
    v=np.concatenate(up);f=[(i*n2+j,i*n2+(j+1)%n2,(i+1)*n2+(j+1)%n2,(i+1)*n2+j) for i in range(6) for j in range(n2)]+[tuple(6*n2+j for j in range(n2))];PZ.append((v,f,np.concatenate(cc)))
    for i in range(4):
        t=.30+i*.085;yy=y0+(y1-y0)*t;zz=zt_+.036+.050*suave((t-.12)/.55)+.002;L_=spl([[xc-.027,yy,zz-.008],[xc,yy-.002,zz+.003],[xc+.027,yy,zz-.008]],10);v,f,_t,_a=tubo(L_,lambda t,q:np.sqrt(1/((np.cos(q)/.0045)**2+(np.sin(q)/.0075)**2)),up=(0,-.5,1),m=10);PZ.append((v,f,BL))
    v,f,c=une(PZ);mete('zapa'+s,v,f,c,'plas',pw(v,solo={'foot.'+s:1}),bis=.0025)
    # pulseras
    wr,el=bon('wrist.'+s),bon('lowerarm01.'+s);d_=(wr-el)/np.linalg.norm(wr-el);PU=[]
    for i,co in enumerate([ORO,LI,AZ] if s=='L' else [RO,BL,ORO]):
        c0=wr-d_*(.020+i*.0135);x=np.cross(d_,[0,1,0]);x/=np.linalg.norm(x);y=np.cross(d_,x);q=np.linspace(0,2*PI_,15);v,f,_t,_a=tubo(c0+np.outer(np.cos(q)*.034,x)+np.outer(np.sin(q)*.031,y),.0068,up=d_,m=6,cap=False);PU.append((v,f,co))
    v,f,c=une(PU);mete('pulsera'+s,v,f,c,'plas',pw(v,solo={'lowerarm02.'+s:1}))
