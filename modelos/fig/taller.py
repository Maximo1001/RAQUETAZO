"""Taller de personajes de RAKETAZO: cuerpo, cabeza, pelo, ropa, calzado y accesorios. Metros, Z arriba, mirando a -Y; el lado L es +x."""
import re
import sys;sys.path.insert(0,'/home/claude/fig')
from escena import *;from cuerpo import *;import cara as CA_
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline,PchipInterpolator as PCH
import bmesh
from caras import guarda as guarda_,HOMBRE
caraw=lambda **k:guarda_(f'/home/claude/rk5/assets/{ID}_cara.webp',**{'piel':'#%02x%02x%02x'%tuple(int(v*255) for v in PIEL),**k})
PI_=np.pi;hx=lambda h:(np.array([int(h.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)]) if len(h)>5 else np.array([int(c,16)/15 for c in h.lstrip('#')])) if isinstance(h,str) else np.asarray(h,float)
mix=lambda a,b,t:a+(b-a)*np.asarray(t)[...,None]
def suave(t): t=np.clip(t,0,1);return t*t*(3-2*t)
def claro(c,k=.35): c=hx(c);m=max(c.max(),.05);t=np.clip(c/m*min(1,m*1.55+.12),0,1);return mix(mix(c[None],t[None],[min(1,k*1.6)]),np.array([1,1,.97]),[k*max(0,m-.45)*1.3])[0]
def oscuro(c,k=.35): c=hx(c);return np.clip(c*np.array([1-k,1-k*1.12,1-k*.85]),0,1)
ID='';OB=[];CADS={};TAPA=[];X={}
par={b:q['parent'] for b,q in SK['bones'].items()}
def baja(b,r):
    while b:
        if b==r: return True
        b=par[b]
    return False
def cuerpo(id,g='f',edad=0,nino=0,mus=.5,peso=.4,pier=.5,hom=0,cint=.2,H=.262,mano=.35,pie=0,piel='#f6c49c',piel2=None,pecho=0,cuello=.5,extra=[],baj=.074):
    """Crea el cuerpo base. mus y peso de 0 a 1; pier alarga piernas; hom ensancha hombros"""
    global ID,P,F,HU,B,W,iH,wh,wa,wl,wf,FB,cuer,T,PIEL,PIEL2,HC,O,z_cad,z_pec,TP,cw0,G_
    ID=id;G_=g;V,F=base();G='female' if g=='f' else 'male';ad=1-nino
    tr=lambda n,k:target(V,n,k) if abs(k)>.001 else None
    edades=[('young',ad*(1-edad)),('old',ad*edad),('child',nino)]
    ms=[('min',max(0,1-2*mus)),('average',1-abs(2*mus-1)),('max',max(0,2*mus-1))];ps=[('min',max(0,1-2*peso)),('average',1-abs(2*peso-1)),('max',max(0,2*peso-1))]
    for e,k in edades:
        tr(f'macrodetails/caucasian-{G}-{e}',k)
        for m,a in ms:
            for p,b in ps: tr(f'macrodetails/universal-{G}-{e}-{m}muscle-{p}weight',k*a*b);tr(f'macrodetails/proportions/{G}-{e}-{m}muscle-{p}weight-idealproportions',k*a*b*.8)
    tr('neck/neck-scale-horiz-decr',cuello*(1.2 if g=='f' else .4));tr('neck/neck-scale-depth-decr',cuello)
    for s in('incr' if pier>0 else 'decr',): tr('measure/measure-upperleg-height-'+s,abs(pier));tr('measure/measure-lowerleg-height-'+s,abs(pier))
    tr('measure/measure-shoulder-dist-'+('incr' if hom>0 else 'decr'),abs(hom));tr('measure/measure-waist-circ-'+('decr' if cint>0 else 'incr'),abs(cint))
    if pecho: tr('measure/measure-bust-circ-'+('incr' if pecho>0 else 'decr'),abs(pecho))
    for s in 'lr': tr(f'armslegs/{s}-hand-scale-incr',mano);tr(f'armslegs/{s}-foot-scale-incr',pie)
    for n,k in extra: tr(n,k)
    P=conv(V);HU=huesos(P);B,W=pesos(len(P));iH=[i for i,b in enumerate(B) if baja(b,'head')];wh=W[:,iH].sum(1)
    sm=lambda f:{s:W[:,[i for i,b in enumerate(B) if f(b,s)]].sum(1) for s in 'LR'}
    wa=sm(lambda b,s:baja(b,'shoulder01.'+s) and not b.startswith('shoulder01'));wl=sm(lambda b,s:baja(b,'upperleg01.'+s));wf=sm(lambda b,s:baja(b,'foot.'+s))
    FB=[f for g_,f in F if g_=='body'];cuer=np.array(sorted({i for f in FB for i in f}));T=cKDTree(P[cuer]);PIEL=hx(piel);PIEL2=hx(piel2) if piel2 else np.clip(PIEL*np.array([.86,.70,.68]),0,1)
    HC=H;CA_.H=H;h0=bon('head');O=np.array([0,h0[1]+.012,h0[2]-baj*H/.272]);z_cad=bon('upperleg01.L')[2];z_pec=bon('shoulder01.L')[2]
    TP=P[cuer][(wa['L']+wa['R']<.45)[cuer]&(wh<.3)[cuer]];cw0=TP[np.abs(TP[:,2]-z_cad)<.02][:,1].mean();X['N']=normales(P,FB)
bon=lambda n:HU[n][0]
z0=lambda b:bon(b)[2]
Z=lambda v:z_cad+(bon('upperarm01.L')[2]-z_cad)*v   # 0 cadera, 1 hombro
def pw(Q,k=6,solo=None):
    if solo:
        w=np.zeros((len(Q),len(B)))
        for b,v in solo.items(): w[:,B.index(b)]=v
        return w
    d,i=T.query(Q,k);w=1/(d+1e-4);w/=w.sum(1,keepdims=True);return np.einsum('vk,vkb->vb',w,W[cuer[i]])
def mete(n,V_,F_,C=None,m='tela',w=None,uv=None,wc=None,dec=0,torso=False,gl=None,nv=0): OB.append(dict(n=n,V=np.asarray(V_,float),F=[tuple(int(i) for i in f) for f in F_],C=None if C is None else np.broadcast_to(hx(C) if isinstance(C,str) else C,(len(V_),3)).copy(),m=m,w=w,uv=uv,wc=wc,dec=dec,torso=torso,gl=gl,nv=nv))
def normales(Q,FF):
    N=np.zeros_like(Q)
    for f in FF:
        a=Q[f[0]];n=np.cross(Q[f[1]]-a,Q[f[2]]-a)
        for i in f: N[i]+=n
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def spl(L,n):
    L=np.asarray(L,float);t=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1)+1e-6)]);t/=t[-1];return (CubicSpline(t,L) if len(L)>2 else lambda q:L[0]+(L[1]-L[0])*np.asarray(q)[:,None])(np.linspace(0,1,n))
def marco(L,up):
    t=np.gradient(L,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;u=up(L) if callable(up) else np.tile(np.asarray(up,float),(len(L),1));u=u-(u*t).sum(1,keepdims=True)*t;u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9;return t,u,np.cross(t,u)
def tubo(L,r,up=(0,-1,0),m=12,cap=True):
    L=np.asarray(L,float);n=len(L);t,u,v=marco(L,up);a=np.linspace(0,2*PI_,m,endpoint=False);tt=np.linspace(0,1,n);A,TT=np.meshgrid(a,tt);R=r(TT,A) if callable(r) else np.full(A.shape,r);R=np.broadcast_to(R,A.shape)
    Q=(L[:,None]+R[...,None]*(np.cos(A)[...,None]*u[:,None]+np.sin(A)[...,None]*v[:,None])).reshape(-1,3);f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]
    if cap: f+=[tuple(range(m))[::-1],tuple((n-1)*m+j for j in range(m))]
    return Q,f,TT.ravel(),A.ravel()
def une(L):
    V_=[];F_=[];C_=[];k=0
    for v,f,c in L: V_.append(v);F_+=[tuple(i+k for i in q) for q in f];C_.append(np.broadcast_to(hx(c),(len(v),3)));k+=len(v)
    return np.concatenate(V_),F_,np.concatenate(C_)
def elip(c,r,n=8,m=12,R=None,y0=0,y1=1):
    a=np.linspace(PI_*y0,PI_*y1,n);b=np.linspace(0,2*PI_,m,endpoint=False);A,BB=np.meshgrid(a,b,indexing='ij');r=np.broadcast_to(r,3);Q=np.stack([np.sin(A)*np.cos(BB)*r[0],np.sin(A)*np.sin(BB)*r[1],np.cos(A)*r[2]],-1).reshape(-1,3)
    if R is not None: Q=Q@np.asarray(R).T
    return Q+np.asarray(c,float),[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n-1) for j in range(m)]
def torno(c,prof,m=20,R=None,sx=1,sy=1,cap=True):
    """perfil [(z,radio)...]"""
    a=np.linspace(0,2*PI_,m,endpoint=False);Q=np.concatenate([np.stack([np.sin(a)*r*sx,-np.cos(a)*r*sy,np.full(m,z)],1) for z,r in prof]);n=len(prof)
    if R is not None: Q=Q@np.asarray(R).T
    f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]+([tuple(range(m))[::-1],tuple((n-1)*m+j for j in range(m))] if cap else []);return Q+np.asarray(c,float),f
def caja(c,s,R=None,b=.18):
    """caja con cantos matados; s: semilados"""
    s=np.asarray(s,float);Q=[]
    for z,k in((-1,1-b),(-1+b,1),(1-b,1),(1,1-b)):
        for x,y in((-1,-1+b),(-1+b,-1),(1-b,-1),(1,-1+b),(1,1-b),(1-b,1),(-1+b,1),(-1,1-b)): Q.append([x*k*s[0],y*k*s[1],z*s[2]])
    Q=np.array(Q);f=[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(3) for j in range(8)]+[tuple(range(8))[::-1],tuple(24+j for j in range(8))]
    if R is not None: Q=Q@np.asarray(R).T
    return Q+np.asarray(c,float),f
def placa(c,poly,g,R=None):
    """poligono (x,z) extruido g hacia -y"""
    p=np.array(poly,float);n=len(p);Q=np.concatenate([np.stack([p[:,0],np.full(n,-g/2),p[:,1]],1),np.stack([p[:,0],np.full(n,g/2),p[:,1]],1),[[*p.mean(0)[:1],-g/2,p.mean(0)[1]],[p.mean(0)[0],g/2,p.mean(0)[1]]]]);f=[(i,(i+1)%n,2*n) for i in range(n)]+[((i+1)%n+n,i+n,2*n+1) for i in range(n)]+[(i+n,(i+1)%n+n,(i+1)%n,i) for i in range(n)]
    if R is not None: Q=Q@np.asarray(R).T
    return Q+np.asarray(c,float),f
estrella=lambda r,k=.45,n=5:[(np.sin(i*PI_/n)*(r if i%2==0 else r*k),np.cos(i*PI_/n)*(r if i%2==0 else r*k)) for i in range(2*n)]
circ=lambda r,n=14,sx=1:[(np.sin(i/n*2*PI_)*r*sx,np.cos(i/n*2*PI_)*r) for i in range(n)]
giro=lambda x=0,y=0,z=0:rot((0,0,1),np.radians(z))@rot((0,1,0),np.radians(y))@rot((1,0,0),np.radians(x))
# ================= cabeza =================
EX,EU,EW,EH=CA_.EX,CA_.EU,CA_.EW,CA_.EH;g=CA_.g;U_=np.array(CA_.U)
def cabeza(mand=1.,menton=1.,moflete=1.,fondo=1.,nariz=1.,narizx=1.,labio=1.,ancho=1.,ceno=0,orejas=1,oreja_l=0,oreja_g=1.,pomulo=0,na=38,nu=40,col=None,arr=1.):
    """cabeza humana con parametros; deja listas las funciones sup/en/sobre"""
    H=HC;WX=np.array(CA_.WX)*ancho;WX[:4]*=np.array([menton,.5*menton+.5*mand,mand,.6*mand+.4]);WX[3:6]*=moflete;YF=np.array(CA_.YF)*fondo;YF[0]*=1+.06*(menton-1);wx,yf,yb=PCH(U_,WX),PCH(U_,YF),PCH(U_,np.array(CA_.YB)*fondo)
    def sup(a,u,f=True):
        s,c=np.sin(a),np.cos(a);w=wx(u);n=np.where(c>0,.86,1.);x=w*np.sign(s)*np.abs(s)**np.where(c>0,.94,1.);y=np.where(c>0,-yf(u)*np.abs(c)**n,yb(u)*np.abs(c))
        if f:
            F_=np.where(c>0,1.,0.)*np.clip(c*3,0,1);ax=np.abs(x);d=.044*nariz*g(x,.026*narizx)*np.where(u>.268,g(u-.268,.034*(1+.5*(nariz-1))),g(u-.268,.017))+.013*(1+1.2*(nariz-1))*g(x,.020*narizx)*np.clip((u-.27)/.05,0,1)*np.clip((.47-u)/.12,0,1)+.007*nariz*g(ax-.028*narizx,.014*narizx)*g(u-.254,.013)
            d=d+labio*(.024*g(x,.062)*g(u-.147,.034)+.012*g(ax-.018,.024)*g(u-.160,.011)+.017*g(x,.036)*g(u-.131,.012)-.012*g(x,.070)*g(u-.1455,.0042))-.008*g(ax-.080,.012)*g(u-.150,.012)-.008*g(x,.05)*g(u-.108,.013)+.010*menton*g(x,.045)*g(u-.055,.03)
            e=np.sqrt(((ax-EX)/.115)**2+((u-EU)/.090)**2);d=d-.022*np.exp(-.5*(e/.62)**4)+.010*g(ax-EX,.08)*g(u-(EU+.083),.016)+.010*moflete*g(ax-.19,.06)*g(u-.29,.05)+.008*g(ax-.15,.09)*g(u-.565,.03)+ceno*.022*g(ax-.09,.10)*g(u-(EU+.10),.026)+pomulo*.014*g(ax-.22,.05)*g(u-.33,.03)-pomulo*.012*g(ax-.20,.05)*g(u-.21,.05)
            y=y-d*F_
        return np.stack([x,y,u],-1)
    def en(x,u,f=0):
        x=np.asarray(x,float);u=np.asarray(u,float);r=np.clip(np.abs(x)/wx(u),0,.999)**(1/.94);p=sup(np.arcsin(r)*np.sign(x),u);return np.stack([p[...,0],p[...,1]-f,p[...,2]],-1)*H
    X.update(sup=sup,en=en,wx=wx);t=np.linspace(0,1,nu);u=np.sort(np.concatenate([np.linspace(0,.6,int(nu*.72)),np.linspace(.6,1,nu-int(nu*.72)+1)[1:]]));q=np.linspace(-1,1,na,endpoint=False);a=PI_*np.sign(q)*np.abs(q)**1.35;A,UU=np.meshgrid(a,u);V=sup(A,UU).reshape(-1,3)*H;n=len(u);F_=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(n-1) for j in range(na)];V=np.concatenate([V,[[0,.0,.02*H]]]);c=len(V)-1;F_+=[(c,(j+1)%na,j) for j in range(na)]
    uv=np.stack([np.where(V[:,1]<.004,.5+V[:,0]/H,.5+np.sign(V[:,0])*.48),V[:,2]/H],1);C=np.tile(PIEL if col is None else hx(col),(len(V),1));u_=V[:,2]/H;C=mix(C,PIEL2,.55*suave((.05-u_)/.05)+.22*suave((np.abs(V[:,0])/H-.27)/.09));mete('cabeza',V+O,F_,C,'cara',hw(V),uv=uv)
    if orejas:
        L=[]
        for s in(1,-1):
            b=sup(np.array(s*PI_*.53),np.array(.40),False)*H
            if oreja_l: # puntiaguda
                p=spl([b+[s*-.004,-.004,-.012],b+[s*.020,.010,.012],b+[s*(.030+oreja_l*.5),.022+oreja_l*.25,.030+oreja_l*.45],b+[s*(.034+oreja_l),.030+oreja_l*.5,.040+oreja_l*.8]],8);v,f,t_,a_=tubo(p,lambda t,q:(.026*oreja_g*(1-t)**.8*np.clip(t*5+.5,0,1)+.001)*np.sqrt(1/((np.cos(q)/.42)**2+np.sin(q)**2)),up=(0,-1,.3),m=8);L.append((v,f,mix(np.tile(PIEL,(len(v),1)),PIEL2,.8*(np.abs(a_)<.9))))
            else:
                v,f=elip(b+[s*.006,.006,0],(.011*oreja_g,.022*oreja_g,.034*oreja_g),7,10,giro(0,s*12,s*-18));L.append((v,f,PIEL));v,f=elip(b+[s*.013*oreja_g,.000,.004],(.006,.012*oreja_g,.020*oreja_g),5,8,giro(0,s*12,s*-18));L.append((v,f,PIEL2))
        v,f,c=une(L);mete('orejas',v+O,f,c,'piel',hw(v))
hw=lambda Q:pw(Q,solo={'head':1})
def sup(a,u,f=True): return X['sup'](np.asarray(a,float),np.asarray(u,float),f)
def en(x,u,f=0): return X['en'](x,u,f)
def sobre(a,u,f): return sup(np.radians(a),u,False)*HC*np.array([1+f,1+f,1])+np.array([0,0,f*.35*HC*max(0,(u-.6)/.4)])
cab=lambda L,n='cosa',m='plas',**k:(lambda v,f,c:mete(n,v+O,f,c,m,hw(v),**k))(*une(L))   # piezas pegadas a la cabeza, en su espacio
def fijo(L,hueso,n='pieza',m='plas',**k): v,f,c=une(L);mete(n,v,f,c,m,pw(v,solo={hueso:1}) if isinstance(hueso,str) else pw(v,solo=hueso),**k)
# ================= pelo =================
PL=[]
def gordo(L,w,th,col='#ffd876',pt=None,g0=.55,g1=.9,n=9,ref=None,som=1.,punta=.8,pr=None,cad=None,brillo=.45):
    """mechon macizo y limpio. cad: cadena que lo mueve"""
    col=hx(col);Lp=spl(L,n);cc=np.array([0,.018,.60*HC]) if ref is None else np.asarray(ref,float);t,u,v=marco(Lp,lambda q:q-cc);tt=np.linspace(0,1,n);pr=pr or (lambda t:(.55+.55*np.sin(PI_*np.clip(t*.95+.02,0,1))**.8));k=pr(tt)*(1-suave((tt-punta)/(1-punta+1e-6))*.94);W_=w*k;T_=th*k
    S=np.array([(-1,0),(-.62,.72),(0,1.0),(.62,.72),(1,0),(.5,-.5),(-.5,-.5)]);m=7;Q=(Lp[:,None]+W_[:,None,None]*S[None,:,0,None]*v[:,None]+T_[:,None,None]*S[None,:,1,None]*u[:,None]).reshape(-1,3);f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]+[tuple(range(m))[::-1],tuple((n-1)*m+j for j in range(m))]
    TT=np.repeat(tt,m);J=np.tile(np.arange(m),n);c=np.tile(col,(len(Q),1));c=mix(c,claro(col,brillo),1.*np.isin(J,[1])*(TT>.12))
    if pt is not None: pt=hx(pt);corte=TT+np.array([.02,.10,-.04,.06,.0,.05,-.03])[J]>(g0+g1)/2;c[corte]=pt;c[corte&(J==1)]=claro(pt,.4)
    c=mix(c,c*np.array([.74,.62,.62]),som*(.85*np.isin(J,[4,5,6])+.45*np.isin(J,[3])));PL.append((Q,f,np.clip(c,0,1),cad))
def casco(lo=.80,lat=.46,nuca=.12,vol=.10,surcos=8,col='#5a3a24',am=.024,na=40,nu=12,alto=.012,ent=0,peina=0):
    """casco de pelo: lo = altura del nacimiento delante, lat = en las sienes, nuca = detras (en altura de cabeza)"""
    col=hx(col);A_=np.linspace(-180,180,na,endpoint=False);V=[]
    for i in range(nu):
        k=i/(nu-1)
        for a in A_:
            b=lo+ent*np.exp(-((abs(a)-26)/14)**2);l=b+(lat-lo)*suave((abs(a)-34)/42)+(nuca-lat)*suave((abs(a)-80)/60);u=min(l+(1-l)*k,.9995);gr=.5+.5*np.cos(np.radians(a*surcos)+peina*k*3);V.append(sobre(a,u,vol+am*gr*(1-k**4)+.03*np.sin(PI_*min(k*1.1,1)))+[0,0,alto*k])
    V=np.array(V);f=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nu-1) for j in range(na)];ph=np.radians(np.tile(A_,nu)*surcos);kk=np.repeat(np.linspace(0,1,nu),na);ph=ph+peina*kk*3;c=mix(np.tile(col,(len(V),1)),oscuro(col,.32),1.*(np.cos(ph)<-.45)*(kk<.85));c=mix(c,claro(col,.35),1.*(np.cos(ph)>.5)*(np.abs(kk-.62)<.14));PL.append((V,f,c,None))
def flequillo(L,col,ray=6,pt=None,sal=.17,**k):
    """L: (a0,a1,u1,ancho,grosor)"""
    for a0,a1,u1,w,th in L: gordo([sobre(ray*.5+(a0-ray)*.25,.995,.10),sobre(a0*.72,.93,.16),sobre(a0,.80,.20),sobre((a0+a1)/2,(.80+u1)/2,sal+.05),sobre(a1,u1,sal)],w,th,col=col,pt=pt,punta=.55,**k)
def puas(L,col,pt=None,**k):
    """pelo de punta: (angulo, altura de nacimiento, largo, elevacion, ancho)"""
    for a,u,l,e,w in L:
        b=sobre(a,u,.04);r=np.radians(a);d=np.array([np.sin(r)*np.cos(np.radians(e)),-np.cos(r)*np.cos(np.radians(e)),np.sin(np.radians(e))]);gordo([b-d*.01,b+d*l*.35+[0,0,.004],b+d*l*.72+[0,0,.004],b+d*l],w,w*.62,col=col,pt=pt,n=5,punta=.35,pr=lambda t:1.05-.35*t,**k)
def cadena(n,padre,pts,r=.03,g=7,k=7,kf=.75,d=.9,c=59): CADS[n]=dict(padre=padre,pts=np.asarray(pts,float),r=r,g=g,k=k,kf=kf,d=d,c=c);return n
def cierra_pelo(m='pelo',n='pelo'):
    if not PL: return
    v,f,c=une([q[:3] for q in PL]);wc=[]
    for q,_f,_c,cd in PL: wc+=reparte(cd,q+O) if cd else [None]*len(q)
    mete(n,v+O,f,c,m,hw(v),wc=wc if any(q[3] for q in PL) else None);PL.clear()
def reparte(cd,Q):
    """pesos de cada punto sobre los huesos de una cadena"""
    p=CADS[cd]['pts'];sg=p[1:]-p[:-1];t=np.einsum('vsk,sk->vs',Q[:,None]-p[None,:-1],sg)/(sg**2).sum(1);d=np.linalg.norm(Q[:,None]-(p[None,:-1]+np.clip(t,0,1)[...,None]*sg[None]),axis=2);a=d.argmin(1);u=a+np.clip(t[np.arange(len(Q)),a],0,1)-.5;l=np.floor(u).astype(int);f=suave(u-l);n=len(sg);return [((cd,li,1-fi),(cd,min(li+1,n-1),fi)) for li,fi in zip(l,f)]
def trenza(n,pts,r,col,padre='head',nud=9,goma=None,gc='#ffd23a',**k):
    """trenza con huesos: pts en espacio de cabeza"""
    p=np.asarray(pts,float);cadena(n,padre,p+O,r=r*1.1,**k);L=spl(p,nud);col=hx(col)
    for i in range(nud-1):
        d=L[i+1]-L[i];l=np.linalg.norm(d);z=d/l;x=np.cross(z,[0,1,0]);x/=np.linalg.norm(x)+1e-9;R=np.stack([x,np.cross(z,x),z],1);q=1-.35*(i/nud)
        for s in(1,-1): v,f=elip(L[i]+d*.5+x*s*r*.42*q,(r*.72*q,r*.80*q,l*.82),6,8,R@giro(0,s*28,0));PL.append((v,f,mix(np.tile(col,(len(v),1)),oscuro(col,.3),1.*(((v-L[i])@x)*s<0)),n))
    if goma!=0: v,f=elip(L[-1],(r*.75,r*.75,r*.5),6,8);PL.append((v,f,np.tile(hx(gc),(len(v),1)),n));gordo([L[-1],L[-1]+(L[-1]-L[-2])*.8,L[-1]+(L[-1]-L[-2])*1.7],r*.7,r*.6,col=col,n=5,cad=n)
def moño(c,r,col,palo=None):
    col=hx(col);v,f=elip(c,(r,r*.95,r*.88),10,16);a=np.arctan2(v[:,0]-c[0],v[:,1]-c[1]);PL.append((v,f,mix(np.tile(col,(len(v),1)),oscuro(col,.3),1.*(np.sin(a*3+(v[:,2]-c[2])/r*4)<-.35)),None))
def barba(col,largo=.05,vol=.016,x1=.30,u1=.30,bigote=True,nl=7,w=None,punta=.6,converge=.55):
    """barba: capa pegada a la mandibula y mechones que cuelgan"""
    col=hx(col);m=19;n=6;V=[]
    for i in range(n):
        k=i/(n-1)
        for j in range(m): q=j/(m-1)*2-1;top=.172+(u1-.172)*suave((abs(q)-.36)/.5);u=top*(1-k)+.012*k;V.append(en(q*x1*(1-.12*k),u,vol*np.sin(PI_*min(1,k*.7+.16))+.002))
    V=np.array(V);f=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(n-1) for j in range(m-1)];PL.append((V,f,np.tile(col*.93,(len(V),1)),None));w=w or .34*x1*HC*2.4/nl*2.1
    for i in range(nl):
        q=(i/(nl-1)*2-1) if nl>1 else 0;c=1-abs(q)**1.6*punta;top=.150+(u1-.16)*suave((abs(q)-.40)/.5);a=en(q*x1*.96,top,vol*.7);b=en(q*x1*.90,max(.03,top*.45),vol*1.35);L=largo*c*1.5;e=b*np.array([1-(1-converge)*.6,1,1])+[0,-.006,-.030-L*.55];z=b*np.array([converge,1,1])+[0,.004,-.034-L];gordo([a,b,e,z],w,.016,col=col,n=8,ref=[0,.02,.10*HC],punta=.30,pr=lambda t:.75+.35*np.sin(PI_*np.clip(t*1.1,0,1)))
    if bigote: bigotes(col)
def bigotes(col,l=.085,w=.016,caida=.03,sube=0):
    for s in(1,-1): gordo([en(s*.008,.192,.010),en(s*.05,.188,.018),en(s*l,.178-caida*.6+sube*.3,.014),en(s*(l+.022),.165-caida+sube,.010)],w*HC/.262*1.15,.013,col=col,n=6,ref=[0,.0,.19*HC],punta=.5)
# ================= ropa =================
def anillos(za,zb,off,n=14,m=36,ab=0.,pts=None,ce=None,arco=0):
    """prenda por anillos horizontales alrededor del torso"""
    pts=TP if pts is None else pts;zs=np.linspace(za,zb,n);g_=np.linspace(-PI_,PI_,73);R=np.zeros((n,72));cy_=[]
    for i,z in enumerate(zs):
        q=pts[np.abs(pts[:,2]-z)<.014];q=q if len(q)>8 else pts[np.argsort(np.abs(pts[:,2]-z))[:60]];c_=np.interp(z,[z_cad,z0('spine02'),z_pec,z0('neck01')+.02],[cw0,bon('spine03')[1]-.005,bon('spine02')[1],bon('neck01')[1]]);cy_.append(c_);a=np.arctan2(q[:,0],-(q[:,1]-c_));d=np.hypot(q[:,0],q[:,1]-c_);b=np.digitize(a,g_)-1
        for k in range(72): x=d[(np.minimum((b-k)%72,(k-b)%72)<=1)];R[i,k]=x.max() if len(x) else np.nan
        k=np.isnan(R[i]);R[i,k]=np.interp(np.flatnonzero(k),np.flatnonzero(~k),R[i,~k],period=72)
    for _ in range(5): R=(np.roll(R,1,1)+2*R+np.roll(R,-1,1))/4;R[1:-1]=(R[:-2]+2*R[1:-1]+R[2:])/4
    gc=(g_[:-1]+g_[1:])/2;Q=[];cl=not callable(ab) and ab==0;AA=[]
    for i,z in enumerate(zs):
        t=i/(n-1);w0=ab(t) if callable(ab) else ab;a=np.linspace(-np.radians(arco),np.radians(arco),m) if arco else np.linspace(-PI_,PI_,m,endpoint=False) if cl else np.linspace(w0,2*PI_-w0,m);o_=off(t,a) if callable(off) else off;r_=np.interp((a+PI_)%(2*PI_)-PI_,gc,R[i],period=2*PI_)+o_;Q.append(np.stack([np.sin(a)*r_,cy_[i]-np.cos(a)*r_,np.full(m,z)],1));AA.append(a)
    return np.concatenate(Q),[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m if cl and not arco else m-1)],np.repeat(np.linspace(0,1,n),m),np.concatenate(AA),n,m
def pinta_(c,n,t,a,v): 
    """c: color o funcion(t,a,v)->color por vertice"""
    return np.array(c(t,a,v),float) if callable(c) else np.tile(hx(c),(n,1))
def sombrea(c,v,f,ce,k=.5):
    N=normales(v,f);N*=np.sign(((v-ce)*N*[1,1,0]).sum(1).mean()+1e-12);return mix(c,c*np.array([.72,.66,.80]),k*suave((-N[:,2]+.05)))
def torso(z0_,z1_,off,col,n=12,m=36,ab=0,nom='torso',mat='tela',arr=0,cubre=True,tapa=False,gl=None,arco=0):
    """z0_,z1_ en escala Z(): 0 cadera, 1 hombro, ~1.25 base del cuello"""
    za,zb=Z(z0_),Z(z1_);Q,f,t,a,n_,m_=anillos(za,zb,(lambda t,a:off+arr*np.sin(t*25+.7*np.cos(a*2))*(1-suave((t-.65)/.3))) if arr and not callable(off) else off,n,m,ab,arco=arco);c=pinta_(col,len(Q),t,a,Q);c=sombrea(c,Q,f,np.array([0,cw0,(za+zb)/2]),.4)
    if arr: c=mix(c,c*np.array([.70,.62,.78]),.8*(np.sin(t*25+.7*np.cos(a*2))<-.35)*(t<.8))
    mete(nom,Q,f,c,mat,None,torso=True,gl=gl)
    if cubre: TAPA.append(('t',za+.015,zb-(.03 if z1_<1.15 else -.0)))
    return Q.reshape(n_,m_,3)
def ribete(L,r,col,up=None,m=6,alto=None,nom='ribete',mat='tela',w=None,torso_=True,cier=False,pat=None,n=None):
    """cordon o banda a lo largo de una linea"""
    L=np.asarray(L,float);L=spl(L,n) if n else L;L=np.concatenate([L,L[:1]]) if cier else L;up=up or (lambda q:(q-[0,cw0,0])*[1,1,0]+[1e-6,0,0]);v,f,t,a=tubo(L,(lambda t,q:np.sqrt(1/((np.cos(q)/r)**2+(np.sin(q)/alto)**2))) if alto else r,up=up,m=m,cap=not cier);c=pinta_(pat or col,len(v),t,a,v);mete(nom,v,f,c,mat,w,torso=torso_ and w is None)
RAMA={}
def rama(s,k):
    """linea del brazo ('b') o pierna ('p'): funcion t (0 raiz, 1 codo/rodilla, 2 muñeca/tobillo) -> punto"""
    J=[bon(x+s) for x in(('upperarm01.','lowerarm01.','wrist.') if k=='b' else ('upperleg01.','lowerleg01.','foot.'))]
    return lambda t:J[0]+(J[1]-J[0])*t if t<=1 else J[1]+(J[2]-J[1])*(t-1)
def funda(k,s,t0,t1,off,col,n=10,m=14,infl=0,nom=None,mat='tela',arr=0,cubre=True,sube=0,gl=None,ajuste=1.,minr=0,cap=False):
    """manga (k='b') o pernera (k='p') que envuelve el miembro de t0 a t1. off: holgura o funcion(t,a); infl: abombado"""
    fn=rama(s,k);ts=np.linspace(t0,t1,n);L=np.array([fn(t) for t in ts]);L=np.concatenate([L[:1],(L[:-2]+2*L[1:-1]+L[2:])/4,L[-1:]]) if n>3 else L;L=L+np.array([0,0,1])*(sube*np.exp(-ts*3))[:,None] if sube else L
    wq=(wa if k=='b' else wl)[s];LP=P[cuer][(wq>.5)[cuer]];t,u,v=marco(L,(0,-1,0));a=np.linspace(0,2*PI_,m,endpoint=False);R=np.zeros((n,m))
    for i in range(n):
        d=LP-L[i];h=d@t[i];q=d[np.abs(h)<.016];q=q if len(q)>6 else d[np.argsort(np.abs(h))[:24]];x,y=q@u[i],q@v[i];an=np.arctan2(y,x);r=np.hypot(x,y)
        for j in range(m): df=np.abs((an-a[j]+PI_)%(2*PI_)-PI_);z=r[df<.45];R[i,j]=np.percentile(z,90) if len(z) else np.percentile(r,70)
    md=np.median(R,1,keepdims=True);R=np.minimum(R,md*1.35)
    for _ in range(2): R=(np.roll(R,1,1)+2*R+np.roll(R,-1,1))/4;R[1:-1]=(R[:-2]+2*R[1:-1]+R[2:])/4
    tt=np.linspace(0,1,n);A,TT=np.meshgrid(a,tt);R=R*ajuste+(off(TT,A) if callable(off) else off)+infl*np.sin(PI_*np.clip(TT*.94+.05,0,1))**.8
    if k=='b' and t0<.12: R[0]*=.36;R[1]*=.74;R[2]*=.93
    if arr: R=R+arr*np.sin(TT*n*1.15+.7*np.cos(A))
    R=np.maximum(R,minr);Q=(L[:,None]+R[...,None]*(np.cos(A)[...,None]*u[:,None]+np.sin(A)[...,None]*v[:,None])).reshape(-1,3);f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]
    if cap: f+=[tuple((n-1)*m+j for j in range(m))]
    if k=='b' and t0<.12: f+=[tuple(range(m))[::-1]]
    c=pinta_(col,len(Q),np.repeat(ts,m),A.ravel(),Q);c=sombrea(c,Q,f,L[n//2],.35)
    if arr: c=mix(c,c*np.array([.70,.62,.78]),.7*(np.sin(TT.ravel()*n*1.15+.7*np.cos(A.ravel()))<-.4))
    te=np.repeat(ts,m);b1,b2=(('upperarm01.','lowerarm01.') if k=='b' else ('upperleg01.','lowerleg01.'));w=np.zeros((len(Q),len(B)));e=suave((te-1+.16)/.32);w[:,B.index(b1+s)]=1-e;w[:,B.index(b2+s)]=e;mete(nom or ('manga' if k=='b' else 'pern')+s,Q,f,c,mat,w,gl=gl)
    if cubre: TAPA.append((k,s,t0+.02 if t0>.05 else -9,t1-.05))
    return L,R
def mangas(t0,t1,off,col,**k):
    for s in 'LR': funda('b',s,t0,t1,off,col,**k)
def perneras(t0,t1,off,col,**k):
    for s in 'LR': funda('p',s,t0,t1,off,col,**k)
def cadera(z1_,off,col,bajo=-.16,**k): torso(bajo,z1_,off,col,nom='cadera',**{'n':8,'m':28,**k})
def pantalon(z1_,t1,off,col,pat=None,nom='panta',mat='tela',gl=None,suelto=0,s=None,dec=.5):
    """pantalon que sigue el cuerpo de la cintura (z1_) a t1 (1 rodilla, 2 tobillo); suelto: separa la pernera segun baja"""
    m=((wa['L']+wa['R']<.5)&(P[:,2]<Z(z1_))&(wl['L']+wl['R']<=.5))|zona('p',s,-9,t1);fs=[f for f in FB if all(m[i] for i in f)];ids=sorted({i for f in fs for i in f});d={i:k for k,i in enumerate(ids)};N=X['N'][ids];h=np.clip((z_cad-P[ids][:,2])/(z_cad-z0('foot.L')),0,1);Q=P[ids]+N*(off+suelto*h)[:,None]
    nb=[set() for _ in ids]
    for f in fs:
        for a,b in zip(f,f[1:]+f[:1]): nb[d[a]].add(d[b]);nb[d[b]].add(d[a])
    nb=[list(x) for x in nb]
    for _ in range(3): Q=np.array([.5*Q[i]+.5*Q[nb[i]].mean(0) if len(nb[i])>3 else Q[i] for i in range(len(Q))])
    t_=np.zeros(len(Q))
    for q in 'LR':
        a,b,c=[bon(x+q) for x in('upperleg01.','lowerleg01.','foot.')];pp=P[ids];u1=((pp-a)@(b-a))/((b-a)@(b-a));u2=((pp-b)@(c-b))/((c-b)@(c-b));t_=np.where(wl[q][ids]>.4,np.where(u1<1,u1,1+np.maximum(u2,0)),t_)
    c=pinta_(pat or col,len(Q),t_,N,Q);c=mix(c,c*np.array([.72,.66,.80]),.5*suave((-N[:,2]+.05)))
    mete(nom,Q,[[d[i] for i in f] for f in fs],c,mat,W[ids],gl=gl,dec=dec);TAPA.append(('m',m&~((t_all:=zona('p',s,t1-.06,9)))))
def aro(k,t,r,g,col,lados='LR',alto=None,mat='tela',m=6,n=14,pat=None):
    """pulsera, puño o banda en un miembro"""
    for s in lados:
        fn=rama(s,k);c=fn(t);d=fn(min(2,t+.05))-fn(max(0,t-.05));d/=np.linalg.norm(d);x=np.cross(d,[0,1,0]);x/=np.linalg.norm(x);y=np.cross(d,x);wq=(wa if k=='b' else wl)[s];LP=P[cuer][(wq>.5)[cuer]]-c;q=LP[np.abs(LP@d)<.014];c=c+(q.mean(0)-d*(q.mean(0)@d) if len(q)>5 else 0);q=q-(q.mean(0)-d*(q.mean(0)@d)) if len(q)>5 else q;rr=(np.percentile(np.linalg.norm(q-np.outer(q@d,d),axis=1),85) if len(q)>5 else .04)+r;a=np.linspace(0,2*PI_,n+1);v,f,t_,a_=tubo(c+np.outer(np.cos(a)*rr,x)+np.outer(np.sin(a)*rr,y),(lambda t,q:np.sqrt(1/((np.cos(q)/g)**2+(np.sin(q)/alto)**2))) if alto else g,up=lambda q:q-c,m=m,cap=False);b=(('upperarm01.','lowerarm01.') if k=='b' else ('upperleg01.','lowerleg01.'))[t>1];mete('aro'+s,v,f,pinta_(pat or col,len(v),t_,a_,v),mat,pw(v,solo={b+s:1}))
def cenido(mask,col,off=.004,nom='cenido',mat='tela',gl=None,pat=None):
    """prenda pegada: copia las caras del cuerpo que cumplen mask (vector por vertice)"""
    fs=[f for f in FB if all(mask[i] for i in f)];ids=sorted({i for f in fs for i in f});m={i:k for k,i in enumerate(ids)};Q=P[ids]+X['N'][ids]*off;c=pinta_(pat or col,len(Q),None,None,Q);c=mix(c,c*np.array([.74,.68,.80]),.4*suave((-X['N'][ids][:,2]+.1)));mete(nom,Q,[[m[i] for i in f] for f in fs],c,mat,W[ids],gl=gl,dec=.6 if pat is None else 0);TAPA.append(('m',mask.copy()))
def zona(k,s=None,t0=-9,t1=9):
    """mascara del cuerpo: 'b' brazo, 'p' pierna, 'm' mano, 't' torso, 'pie'"""
    if k=='t': return (wa['L']+wa['R']<.5)&(wh<.5)&(P[:,2]>Z(t0))&(P[:,2]<Z(t1))
    r=np.zeros(len(P),bool)
    for q in(s or 'LR'):
        if k=='m': r|=W[:,[i for i,b in enumerate(B) if baja(b,'wrist.'+q)]].sum(1)>.35;continue
        if k=='pie': r|=wf[q]>.4;continue
        a,b,c=[bon(x+q) for x in(('upperarm01.','lowerarm01.','wrist.') if k=='b' else ('upperleg01.','lowerleg01.','foot.'))];u1=((P-a)@(b-a))/((b-a)@(b-a));u2=((P-b)@(c-b))/((c-b)@(c-b));t=np.where(u1<1,np.minimum(u1,1),1+np.maximum(u2,0));r|=((wa if k=='b' else wl)[q]>.5)&(t>t0)&(t<t1)
    return r
def panel(n,padre,arriba,abajo,col,ang,nc=8,seg=2,filas=6,ce=None,tabla=0,nt=0,borde=None,pat=None,r=.028,g=6,k=12,kf=.3,d=.84,c=64,grueso=0,cierra=None,mat='tela',dient=0,cubre=False,gl=None,rec=None,forro=None):
    """tela colgante (falda, faldones, capa): arriba(a)->punto, abajo(a)->punto, ang=(a0,a1) grados con 0 delante; nc cadenas con seg huesos"""
    a0,a1=np.radians(ang);full=abs(a1-a0)>=2*PI_-.01 if cierra is None else cierra;AC=np.linspace(a0,a1,nc,endpoint=not full);FN=rec or (lambda a,t:arriba(a)+(abajo(a)-arriba(a))*t+(np.array([np.sin(a),-np.cos(a),0])*.0)*t)
    for i,a in enumerate(AC): cadena(f'{n}{i}_',padre,[FN(a,q) for q in np.linspace(0,1,seg+1)],r=r,g=g,k=k,kf=kf,d=d,c=c)
    M=(nt*3 if tabla else max(16,nc*3));AN=np.linspace(a0,a1,M,endpoint=not full);V=[];wc=[];C=[];tt=np.linspace(0,1,filas)
    for i,t in enumerate(tt):
        for j,a in enumerate(AN):
            p=np.array(FN(a,t));e=np.array([np.sin(a),-np.cos(a),0]);
            if tabla: p=p+e*tabla*(.3+t)*(-.5 if j%3==2 else .5 if j%3==0 else .3)
            if dient and i==filas-1: p=p+np.array([0,0,dient*(1 if j%2 else -.2)])
            V.append(p);u=(a-a0)/(a1-a0)*(nc if full else nc-1);l=int(np.floor(u+1e-6));f=u-l;s=min(seg-1,int(t*seg-1e-6));l2=(l+1)%nc if full else min(l+1,nc-1);l=min(l,nc-1);wc.append(((f'{n}{l}_',s,1-f),(f'{n}{l2}_',s,f)))
    V=np.array(V);t_=np.repeat(tt,M);a_=np.tile(AN,filas);c_=pinta_(pat or col,len(V),t_,a_,V)
    if tabla>.001: c_=mix(c_,c_*.62,1.*(np.tile(np.arange(M),filas)%3==2))
    if borde is not None: c_[t_>=tt[-2]-1e-6]=hx(borde)
    f=[(i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j) for i in range(filas-1) for j in range(M if full else M-1)];mete(n,V,f,c_,mat,None,wc=wc,nv=1,gl=gl)
    if forro is not None: _g=V.reshape(filas,M,3);_n=np.cross(np.gradient(_g,axis=0),np.gradient(_g,axis=1)).reshape(-1,3);_n/=np.linalg.norm(_n,axis=1,keepdims=True)+1e-9;_h=np.stack([np.sin(a_),-np.cos(a_),0*a_],1);_s=np.sign((_n*_h).sum(1,keepdims=True));_n=_n*np.where(_s==0,1,_s);V2=V-(_n+_h*.4)*.0085;mete(n+'forro',V2,[(q[0],q[3],q[2],q[1]) for q in f],forro,mat,None,wc=wc,nv=-1)
def elipse(z,off=0.,pts=None):
    """funcion angulo->punto del contorno del torso a la altura z (escala Z)"""
    z=Z(z);q=TP[np.abs(TP[:,2]-z)<.014];rx=np.abs(q[:,0]).max()+off;ry=(q[:,1].max()-q[:,1].min())/2+off;cy=(q[:,1].max()+q[:,1].min())/2;return lambda a:np.array([np.sin(a)*rx,cy-np.cos(a)*ry,z])
def falda(z1_,largo,vuelo,col,ang=(0,360),off=.012,nc=12,seg=None,n='f',caida=0,**k):
    """falda desde la cintura (z1_) con largo en metros y vuelo hacia fuera"""
    e=elipse(z1_,off);h=elipse(.0,off+.008);zc=Z(0);seg=seg or max(1,int(round(largo/.24)))
    def rec(a,t):
        p=e(a);z=p[2]-largo*t;q=h(a);u=suave((p[2]-z)/max(.03,p[2]-zc)) if p[2]>zc+.02 else 1.;b=p*(1-u)+q*u;d=np.array([np.sin(a),-np.cos(a),0]);return np.array([b[0],b[1],z])+d*vuelo*t**1.15
    panel(n,'pelvis',None,None,col,ang,nc=nc,seg=seg,rec=rec,c=80 if seg==1 else 64,k=16 if seg==1 else 11,**{'filas':max(4,seg*2+1),**k})
def capa(largo,col,ang=(105,255),z1_=1.02,off=.03,vuelo=.10,nc=6,seg=4,n='capa',**k):
    e=elipse(min(z1_,.93),off);sh=bon('upperarm01.L')
    def rec(a,t):
        p=e(a);q=np.array([np.sin(a)*(abs(sh[0])+.035)*1.0,cw0-np.cos(a)*.10,Z(z1_)]);b=q*(1-suave(t*5))+np.array([p[0],p[1],0])*suave(t*5)+np.array([0,0,0]);d=np.array([np.sin(a),-np.cos(a),0]);z=Z(z1_)-largo*t;return np.array([b[0],b[1],z])+d*(.022+vuelo*t)
    panel(n,'spine01',None,None,col,ang,nc=nc,seg=seg,rec=rec,**{'c':2|32|64,'k':6,'kf':.5,'g':7,'d':.90,'r':.03,'filas':seg*2+1,**k})
def cinta(n,padre,pts,w,col,th=.35,seg=None,pt=None,mat='tela',up=None,m=6,punta=1.,r=None,g=7,k=6,kf=.8,d=.9,c=59,nn=None,gl=None):
    """tira suelta con huesos (bufanda, lazo, cola, cinta del pelo)"""
    m=8 if th<=.2 else m;p=np.asarray(pts,float);seg=seg or len(p)-1;cadena(n,padre,spl(p,seg+1),r=r or (.02 if callable(w) else w*.7),g=g,k=k,kf=kf,d=d,c=c);L=spl(p,nn or seg*2+1);v,f,t,a=tubo(L,lambda t,q:(w*(1-(1-punta)*t) if not callable(w) else w(t))*np.sqrt(1/((np.cos(q)/th)**2+np.sin(q)**2)),up=up or (0,-1,.2),m=m);cc=pinta_(col,len(v),t,a,v)
    if pt is not None: cc[t>.8]=hx(pt)
    mete(n,v,f,cc,mat,None,wc=reparte(n,v),gl=gl)
def cinturon(z_,alto,col,hebilla=None,off=.012,g_=.006,mat='tela',heb=(.026,.020),forma='caja'):
    e=elipse(z_,off);L=np.array([e(a) for a in np.linspace(0,2*PI_,30,endpoint=False)]);ribete(L,g_,col,alto=alto,cier=True,nom='cinto',mat=mat,torso_=False,w=pw(np.zeros((31*6,3)),solo={'spine05' if z_<.35 else 'spine03':1}))
    if hebilla: p=e(0);v,f=caja(p+[0,-g_-.002,0],(heb[0],.006,heb[1])) if forma=='caja' else elip(p+[0,-g_-.002,0],(heb[0],.008,heb[1]),7,12);fijo([(v,f,hebilla)],'spine05' if z_<.35 else 'spine03','hebilla','metal')
def zapato(col='#ffffff',suela='#e8e4ee',punta=None,talon=None,banda=None,alto=.022,caña=.05,cordon=None,ancho=1.,largo=0.,mat='plas',plat=None,puntera=0.,tacon=0,sh=1.):
    """zapato o zapatilla. alto: suela; caña: altura del empeine; puntera: alarga y afila"""
    X['suela']=alto
    for s in 'LR':
        sg=1 if s=='L' else -1;q=P[cuer][(wf[s][cuer]>.5)];y0,y1=q[:,1].min()-.018-largo,q[:,1].max()+.014;xc=q[:,0].mean();zt=q[:,2].min();n2=18;a=np.linspace(0,2*PI_,n2,endpoint=False);wd0=(q[:,0].max()-q[:,0].min())/2*.94+.006
        def horma(k,z,so=0):
            c_,s_=np.cos(a),np.sin(a);yy=(-np.sign(c_)*np.abs(c_)**.80);w=wd0*ancho*(1-.14*suave((yy+.1)/.8)+.06*suave((-yy-.2)/.6)-puntera*suave((-yy-.35)/.65));return np.stack([xc+sg*.006*(-yy)+np.sign(s_)*np.abs(s_)**.72*(w+so)*k,(y0+y1)/2+yy*((y1-y0)/2+so),np.full(n2,z)],1)
        ZS=[(-alto,1,.003),(-alto*.86,1,.007),(-alto*.62,1,.007),(-alto*.60,1,.0085),(-alto*.36,1,.0085),(-alto*.34,1,.006),(.0,1,.004)];bd=hx(banda) if banda is not None else hx(suela);cl=[hx(suela)]*3+[bd]*2+[hx(suela)]*2;rg=[horma(k,zt+z,so) for z,k,so in ZS]
        if tacon:
            for r in rg: r[:,2]+=0
        v=np.concatenate(rg);c=np.repeat(np.array(cl),n2,0);f=[(i*n2+j,i*n2+(j+1)%n2,(i+1)*n2+(j+1)%n2,(i+1)*n2+j) for i in range(6) for j in range(n2)]+[tuple(range(n2))[::-1],tuple(6*n2+j for j in range(n2))];Z_=[(v,f,c)];up=[];cc=[]
        for t in np.linspace(0,1,6):
            hh=horma(1,0,-.002);yy=(hh[:,1]-y0)/(y1-y0);al=(.034+(caña-.0)*suave((yy-.12)/.55))*sh;ce=np.array([xc,y0+(y1-y0)*.66]);k=1-.10*t**2-.45*suave((t-.72)/.28)*(yy<.55)-.14*suave((t-.6)/.4);h2=hh.copy();h2[:,:2]=ce+(hh[:,:2]-ce)*k[:,None];h2[:,2]=zt-.002+al*np.sin(t*PI_/2)**.8;up.append(h2);q_=np.tile(hx(col),(n2,1))
            if punta is not None: q_[yy<.24]=hx(punta)
            if talon is not None: q_[yy>.80]=hx(talon)
            cc.append(q_)
        v=np.concatenate(up);f=[(i*n2+j,i*n2+(j+1)%n2,(i+1)*n2+(j+1)%n2,(i+1)*n2+j) for i in range(5) for j in range(n2)]+[tuple(5*n2+j for j in range(n2))];Z_.append((v,f,np.concatenate(cc)))
        if cordon is not None:
            for i in range(3): t=.34+i*.10;yy=y0+(y1-y0)*t;zz=zt+.034+caña*suave((t-.12)/.55)+.001;L_=spl([[xc-.024,yy,zz-.007],[xc,yy-.002,zz+.003],[xc+.024,yy,zz-.007]],5);v,f,_t,_a=tubo(L_,.0055,up=(0,-.5,1),m=5);Z_.append((v,f,cordon))
        v,f,c=une(Z_);mete('zapa'+s,v,f,c,mat,pw(v,solo={'foot.'+s:1}));TAPA.append(('pie',s))
def bota(t0,off,col,vuelta=None,**k):
    """caña de la bota desde t0 (1 rodilla) hasta el tobillo; usar junto a zapato"""
    perneras(t0,1.98,off,col,nom='cana',**{'n':8,'m':14,**k})
    if vuelta: aro('p',t0+.02,off+.004,.010,vuelta,alto=.020)
def sin_calzado(): X['suela']=0
def guantes(col,t=1.75,off=.004,mat='tela',puno=None): m=zona('m')|zona('b',None,t,9);cenido(m,col,off,'guante',mat)
def boton(p,r,col,n=(0,-1,0)): v,f=elip(p,(r,r*.5,r),5,8);return (v,f,col)
def frente(z_,x=0,off=.0):
    """punto del pecho a la altura z_"""
    z=Z(z_);q=TP[(np.abs(TP[:,2]-z)<.016)&(np.abs(TP[:,0]-x)<.02)];q=q if len(q)>2 else TP[TP[:,1]<bon('neck01')[1]][np.argsort((np.abs(TP[TP[:,1]<bon('neck01')[1]][:,2]-z)+np.abs(TP[TP[:,1]<bon('neck01')[1]][:,0]-x)))[:4]];return np.array([x,q[:,1].min()-off,z])
def corte_(z,x):
    for k in range(40):
        q=TP[(np.abs(TP[:,2]-z)<.016+.0005*k)&(np.abs(TP[:,0]-x*(1-.024*k))<.02)]
        if len(q): return q
def espalda(z_,x=0,off=0.): z=Z(z_);q=corte_(z,x);return np.array([x,q[:,1].max()+off,z])
def hombreras(r,col,borde=None,mat='metal',capas=1,dz=.01,gl=None):
    for s,q in(('L',1),('R',-1)):
        a,b=bon('upperarm01.'+s),bon('lowerarm01.'+s);L=[]
        for i in range(capas):
            c=a+(b-a)*(.04+.20*i)+[q*.006,0,dz];k=1-.08*i;v,f=elip(c,(r*k,r*1.05*k,r*.82*k),6,14,giro(0,q*38,0),0,.56);cc=np.tile(hx(col),(len(v),1))
            if borde: cc[-28:]=hx(borde)
            L.append((v,f,cc))
        fijo(L,{'upperarm01.'+s:.75,'shoulder01.'+s:.25} if 0 else {'upperarm01.'+s:1},'hombrera'+s,mat,gl=gl)
def termina():
    """piel: quita lo que tapa la ropa y cierra el pelo"""
    cierra_pelo();ar=P[:,2];tors=(wa['L']+wa['R']<.5)&(wl['L']+wl['R']<.35);v=(wh<.5);ix=np.zeros(len(P),bool)
    for q in TAPA:
        if q[0]=='t': ix|=(wa['L']+wa['R']<.5)&(ar>q[1])&(ar<q[2])&(wh<.4)
        elif q[0] in 'bp' and len(q)==4: ix|=zona(q[0],q[1],.14 if q[0]=='b' and q[2]<0 and not any(k[0]=='t' and k[2]>Z(1.06) for k in TAPA) else q[2],q[3])
        elif q[0]=='m': ix|=q[1]
        elif q[0]=='pie': ix|=zona('pie',q[1])
    if any(q[0]=='t' and q[2]>Z(1.13) for q in TAPA): ix|=(np.abs(P[:,0])>.30*abs(bon('upperarm01.L')[0])+.03)&(ar>z_pec-.08)&(wa['L']+wa['R']<=.5)&(wh<.3)
    m=v&~ix;fs=[f for f in FB if all(m[i] for i in f)]
    if not fs: return
    ids=sorted({i for f in fs for i in f});d={i:k for k,i in enumerate(ids)};Q=P[ids];N=X['N'][ids];c=np.tile(PIEL,(len(Q),1));c=mix(c,PIEL2,.42*suave((-N[:,2]-.1)/.9)+.26*suave((N[:,1]+.1)/1.1));c=mix(c,PIEL2,.45*suave((Q[:,2]-(z0('head')-.115))/.07)*(np.abs(Q[:,0])<.08));u=X.get('unas')
    if u is not None:
        for s in 'LR':
            for k in range(1,6): h,t,_=HU[f'finger{k}-3.{s}'];ax=(t-h)/np.linalg.norm(t-h);q=((Q-h)@ax)/np.linalg.norm(t-h);dd=np.linalg.norm(Q-h-np.outer((Q-h)@ax,ax),axis=1);c[(q>.62)&(dd<.012)]=hx(u)
    if 'pinta_piel' in X: c=X['pinta_piel'](Q,N,c)
    mete('piel',Q,[[d[i] for i in f] for f in fs],c,X.get('piel_m','piel'),W[ids],dec=X.get('dec_piel',.44))
# ================= atajos de alto nivel =================
def camisa(col,manga=1.8,off=.012,z0_=.02,z1_=1.2,mo=None,puño=None,infl=0,arr=0,pat=None,colm=None,gl=None,patm=None,n=11,arrt=0):
    torso(z0_,z1_,off,pat or col,n=n,arr=arrt,gl=gl)
    if manga: mangas(.0,manga,(mo if mo is not None else off+.002),patm or colm or col,n=max(5,int(manga*6)),infl=infl,arr=arr,gl=gl)
    if puño and manga: aro('b',manga,(mo if mo is not None else off)+.002,.010,puño,alto=.016)
def abierta(col,borde=None,manga=1.8,z0_=.14,z1_=1.2,off=.024,ab=.50,mo=.016,puño=None,infl=0,gl=.052,n=13,pat=None,rm='tela',rb=.007,arr=0):
    J=torso(z0_,z1_,off,pat or col,n=n,m=38,ab=(lambda t:ab+.16*suave((t-.55)/.4)) if not callable(ab) else ab,nom='chaqueta',gl=gl)
    if borde: [ribete(J[:,k]+[0,-.003,0],rb,borde,up=(0,-1,0),n=15,nom='borde',mat=rm) for k in(0,-1)]
    if manga: mangas(.0,manga,mo,pat if 0 else col,n=max(5,int(manga*6)),infl=infl,gl=gl,arr=arr)
    if puño: aro('b',manga,mo+.002,.011,puño,alto=.018)
    return J
def cuello_(col,r=.022,z_=1.17,ab=0,alto=None,ra=.082,pat=None,m=8,mat='tela'):
    """cuello, bufanda corta o pañuelo alrededor del cuello; ab: apertura delantera en grados"""
    a=np.radians(np.linspace(ab,360-ab,26));c=np.array([0,bon('neck01')[1]-.004,Z(z_)]);L=np.stack([np.sin(a)*ra,c[1]-np.cos(a)*(ra+.006),c[2]+.012*np.cos(a)],1);ribete(L,r,col,up=lambda q:(q-[0,c[1],0])*[1,1,0]+[1e-6,0,0],alto=alto,m=m,nom='cuello',pat=pat,mat=mat)
def cuelloalto(J,col,borde=None,h=.07,abre=1.22,dentro=None):
    q=J[-1];n=len(q);ce=q.mean(0)*[0,1,0];k=lambda s,z:(q-ce)*[s,s,1]+ce+[0,0,z];M=np.concatenate([k(1,-.008),k(1+(abre-1)*.5,h*.5),k(abre,h)]);C=np.concatenate([np.tile(hx(col),(n,1)),np.tile(hx(dentro or col),(n,1)),np.tile(hx(borde or col),(n,1))]);mete('cuelloalto',M,[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(2) for j in range(n-1)],C,'tela',None,torso=True)
def solapas(col,z_=.86,x=.09,k=1.):
    for s in(1,-1): fijo([(*placa(frente(z_,s*x,.034),[(-.028*s*k,-.11*k),(.030*s*k,-.02*k),(.034*s*k,.09*k),(-.004*s*k,.10*k)][::1 if s>0 else -1],.007,giro(0,0,s*20)),col)],'spine01','solapa','tela')
def botones(col,zs,x=(0,),r=.008,off=.014,mat='metal'): fijo([boton(frente(z,s,off),r,col) for z in zs for s in x],'spine02','botones',mat)
def bandolera(col,s=1,off=.03,alto=.014,bolsa=None,zf=.25):
    L=[espalda(.25,s*.13,off*.8),espalda(.65,-s*.0,off*.8),espalda(1.0,-s*.10,off*.7),[-s*.115,bon('neck01')[1]-.01,Z(1.12)+off*.6],frente(1.0,-s*.09,off),frente(.75,-s*.02,off+.004),frente(.5,s*.06,off+.002),frente(zf,s*.13,off)];ribete(np.array(L),.005,col,alto=alto,up=lambda q:(q-[0,cw0,0])*[1,1,0]+[0,0,.02],n=26,nom='correa')
    if bolsa: p=np.array([s*.19,cw0,Z(.05)]);fijo([(*caja(p,(.030,.065,.055)),bolsa),(*caja(p+[s*.004,0,.030],(.032,.068,.028)),oscuro(bolsa,.2))],'spine05','bolsa','tela')
def gafas(r=.040,col='#2c2140',lente=None,x=.165,u=.405,puente=True,sube=0,mat='brillo',g_=.0045):
    AC=[]
    for s in(1,-1):
        c=en(s*x,u,.024);n=np.array([s*.30,-1,.0]);n/=np.linalg.norm(n);e1=np.cross([0,0,1],n);e1/=np.linalg.norm(e1);a=np.linspace(0,2*PI_,17);R=np.outer(np.cos(a)*r,e1)+np.outer(np.sin(a)*r*.92,[0,0,1]);AC.append((*tubo(c+R,g_,up=n,m=5,cap=False)[:2],col))
        if lente: v=np.concatenate([c+R[:-1],[c+n*.006]]);AC.append((v,[(i,(i+1)%16,16) for i in range(16)],lente))
        AC.append((*tubo([c+e1*r*-s if 0 else c+np.array([s*r*.95,.012,0]),sobre(s*88,u,.05)],g_*.8,m=4)[:2],col))
    if puente: AC.append((*tubo([en(-x+r*.95/HC*1,u,.020),en(0,u+.02,.018),en(x-r*.95/HC,u,.020)],g_,m=5)[:2],col))
    cab(AC,'gafas',mat)
def antiparras(col,lente,u=.80,banda='#4a3024',f=.155,r=.034,a=19):
    AC=[];L=np.array([sobre(x,u,f) for x in np.linspace(-180,180,26,endpoint=False)]);AC.append((*tubo(np.concatenate([L,L[:1]]),lambda t,q:np.sqrt(1/((np.cos(q)/.005)**2+(np.sin(q)/.013)**2)),up=lambda q:q*[1,1,0],m=6,cap=False)[:2],banda))
    for s in(1,-1): p=sobre(s*a,u,f+.035);d=nor(p-np.array([0,.02,(u-.12)*HC]));Rr=alinea([0,0,1],d);AC.append((*torno(p,[(-.016,r+.002),(.010,r+.005),(.014,r)],14,Rr),col));AC.append((*torno(p+d*.010,[(0,r-.004),(.006,r-.006),(.008,.0)],14,Rr),lente))
    cab(AC,'antiparras','brillo')
def sombrero(col,ala=.20,alto=.11,cinta_=None,r=.118,u=.80,incl=(-6,0,0),curva=.0,pico=1.,forma='copa',borde=None,ondula=0,mat='tela'):
    """sombrero de ala"""
    Rg=giro(*incl);c=np.array([0,-.002,u*HC]);r*=HC/.262;cp={'copa':[(0,r*1.02),(alto*.5,r*.96*pico),(alto*.92,r*.90*pico),(alto,r*.74*pico),(alto*1.0,0)],'bombin':[(0,r*1.02),(alto*.45,r),(alto*.8,r*.78),(alto*.97,r*.4),(alto,0)],'cono':[(0,r*1.05),(alto*.5,r*.62),(alto*.95,r*.10),(alto,0)],'vaquero':[(0,r*1.02),(alto*.5,r*.95),(alto*.95,r*.80),(alto*.86,r*.45),(alto*.80,0)]}[forma];AC=[(*torno(c,cp,18,Rg,sy=1.08),col)]
    if ala:
        m=28;a=np.linspace(0,2*PI_,m,endpoint=False);V=[];rs=[(r*.98,.0),(r*.5+ala*.5,.004),(ala,0),(ala-.004,-.010),(r*.5+ala*.5,-.006)]
        for q,z in rs: k=(q-r)/(ala-r);V.append(np.stack([np.sin(a)*q,-np.cos(a)*q*1.04,z+curva*np.abs(np.sin(a))**2*k**2+ondula*np.sin(a*5)*k],1))
        V=np.concatenate(V)@Rg.T+c;f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(4) for j in range(m)];C=np.tile(hx(col),(len(V),1));
        if borde: C[2*m:4*m]=hx(borde)
        AC.append((V,f,C))
    if cinta_: AC.append((*torno(c,[(.004,r*1.045),(.030,r*1.03)],18,Rg,sy=1.08),cinta_))
    cab(AC,'sombrero',mat);return c,Rg
def gorra(col,visera=None,u=.80,alto=.085,r=.122,vis=1,incl=(-4,0,0),boton_=None,atras=False,plana=False):
    Rg=giro(*incl);c=np.array([0,-.002,u*HC]);r*=HC/.262;P_c=[(-.03,r*1.03),(.0,r*1.04),(alto*.5,r*.93),(alto*.85,r*.6),(alto,0)] if not plana else [(-.02,r*1.02),(.0,r*1.04),(.018,r*1.32),(alto*.5,r*1.38),(alto*.8,r*1.1),(alto*.95,.0)];AC=[(*torno(c,P_c,18,Rg,sy=1.08),col)]
    if vis: s=1 if atras else -1;m=12;a=np.linspace(-1.05,1.05,m);V=np.concatenate([np.stack([np.sin(a)*q*1.0,s*np.cos(a)*q*1.06+s*w*np.cos(a*1.4),0*a+z],1) for q,w,z in((r*1.02,0,-.018),(r*1.05,.060,-.022),(r*1.05,.064,-.030),(r*1.0,0,-.028))])@Rg.T+c;AC.append((V,[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(3) for j in range(m-1)],visera or col))
    if boton_: AC.append((*elip(c+np.array([0,0,alto])@Rg.T,.014,5,8),boton_))
    cab(AC,'gorra','tela');return c,Rg
def cinta_pelo(col,u=.66,f=.15,alto=.018,pat=None,tilt=.03):
    L=np.array([sobre(a,u+tilt*np.cos(np.radians(a)),f) for a in np.linspace(-180,180,28,endpoint=False)]);v,fc,t,a=tubo(np.concatenate([L,L[:1]]),lambda t,q:np.sqrt(1/((np.cos(q)/.007)**2+(np.sin(q)/alto)**2)),up=lambda q:q*[1,1,0],m=8,cap=False);cab([(v,fc,pinta_(pat or col,len(v),t,a,v))],'cinta','tela')
def cuernos(L,r,col,punta=None,anillos_=0,n=10,mat='plas'):
    """L: puntos del cuerno derecho en espacio de cabeza (x>0); se refleja"""
    AC=[]
    for s in(1,-1): v,f,t,a=tubo(spl(np.array(L)*[s,1,1],n),lambda t,q:r*(1-t)**.8+.003+anillos_*np.sin(t*40)*(1-t),up=(0,-1,.2),m=8);c=np.tile(hx(col),(len(v),1));c[t>.72]=hx(punta or col);AC.append((v,f,c))
    cab(AC,'cuernos',mat)
def orejas(tipo,tam,col,dentro,a=52,u=.86,abre=20,mat='piel',caida=0):
    """orejas de animal"""
    AC=[];col=hx(col)
    for s in(1,-1):
        b=sobre(s*a,u,.02);R=giro(0,s*abre,s*-18)
        if tipo=='redonda': v,f=elip(b+np.array([0,.0,tam*.55])@R.T,(tam*.75,tam*.22,tam*.78),7,12,R);AC.append((v,f,col));v,f=elip(b+np.array([0,-tam*.12,tam*.55])@R.T,(tam*.52,tam*.16,tam*.54),6,10,R);AC.append((v,f,dentro))
        else:
            k=1. if tipo in('punta','gato') else .62;L=np.array([[0,0,-.01],[0,0,tam*.35],[0,caida*.3,tam*.72],[s*caida,-caida*.6,tam*(1.02-caida*2)]])@R.T+b;L=spl(L,8)
            for w,dy,c in((1,0,col),(.62,-.010,dentro)): v,f,t,q=tubo(L+np.array([0,dy,.0]),lambda t,q:(tam*(.52*(1-t)**.72 if tipo=='gato' else .42*k*(np.sin(PI_*np.clip(t*.80+.20,0,1))**.7*(1-t*.2)))*w+.001)*np.sqrt(1/((np.cos(q)/.30)**2+np.sin(q)**2)),up=np.array([0,-1,0])@R.T,m=8);AC.append((v,f,c))
    cab(AC,'orejasA',mat)
def hocico(l,rx,rz,col,nariz='#2a1a24',u=.215,rn=.017,boca=True,mandib=True,dientes=0,ncol=2,caida=0):
    """morro de animal pegado a la cara: l largo"""
    b=en(0,u,0);AC=[];col=hx(col);v,f=elip(b+[0,-l*.35,0],(rx,l*.72+.012,rz),9,14,giro(-caida));c=np.tile(col,(len(v),1));AC.append((v,f,c))
    if mandib: v,f=elip(b+[0,-l*.22,-rz*.62],(rx*.78,l*.58+.008,rz*.52),7,12);AC.append((v,f,col*.90))
    AC2=[(*elip(b+[0,-l*1.02-.006,rz*.42],(rn*1.25,rn*.8,rn*.85),6,10),nariz)]
    if boca:
        for s in(1,-1): AC2.append((*tubo([b+[0,-l*1.05,-rz*.10],b+[s*rx*.35,-l*.98,-rz*.38],b+[s*rx*.74,-l*.60,-rz*.32]],.0032,m=4)[:2],'#2a1420'))
    if dientes:
        for s in(1,-1): AC2.append((*tubo([b+[s*rx*.45,-l*.90,-rz*.35],b+[s*rx*.45,-l*.93,-rz*.35-dientes]],lambda t,q:.007*(1-t)+.001,m=5)[:2],'#fffaf0'))
    cab(AC,'hocico','piel');cab(AC2,'nariz','plas');return b
def pico(l,rx,rz,col,punta=None,u=.24,curva=.02,abajo=True):
    b=en(0,u,-.01);AC=[]
    for s,z,k in((1,rz*.35,1.),(-1,-rz*.45,.82))[:2 if abajo else 1]:
        L=spl([b+[0,.01,z],b+[0,-l*.45*k,z+curva*.3],b+[0,-l*.85*k,z-curva*.7],b+[0,-l*k,z-curva*1.6]],8);v,f,t,a=tubo(L,lambda t,q:(1-t**1.4)*np.sqrt(1/((np.cos(q)/(rz*(.75 if s>0 else .5)))**2+(np.sin(q)/rx)**2))+.002,up=(0,0,1),m=10);c=np.tile(hx(col),(len(v),1));c[t>.7]=hx(punta or col);AC.append((v,f,c*(1 if s>0 else .82)))
    cab(AC,'pico','plas')
def ojos3d(r,x,u,col='#fff',iris='#2a1a30',sale=.4,sube=0,ri=.5,parp=None,anillo=None):
    """ojos saltones de volumen"""
    AC=[]
    for s in(1,-1):
        c=en(s*x,u,r*sale)+[0,0,sube];AC.append((*elip(c,r,8,12),col));d=nor([s*.18,-1,.02]);Rr=alinea([0,0,1],d);AC.append((*torno(c+d*r*.90,[(-.002,r*ri),(.004,r*ri*.9),(.006,0)],12,Rr),iris));AC.append((*elip(c+d*r*.98+[-.2*r,-.002,.28*r],r*.16,5,7),'#fff'))
        if parp: v,f=elip(c,r*1.08,7,12,giro(-28),0,.42);AC.append((v,f,parp))
        if anillo: AC.append((*torno(c+d*r*.55,[(-.004,r*1.10),(.004,r*1.14),(.006,r*1.0)],14,Rr,cap=False),anillo))
    cab(AC,'ojos3d','brillo')
def cola(pts,r,col,punta=None,n='cola',pr=None,pat=None,g=3,k=7,seg=None,m=8,rel=True,mat='pelo',d=.9,corte=.72):
    """cola de animal con huesos; pts relativos a la rabadilla"""
    b=espalda(.06,0,-.01) if rel else np.zeros(3);p=b+np.array(pts,float);seg=seg or len(p)-1;cadena(n,'pelvis',spl(p,seg+1),r=(r if not callable(r) else .04)*.8,g=g,k=k,kf=.7,d=d,c=2|64);L=spl(p,seg*2+3);v,f,t,a=tubo(L,(lambda t,q:r*pr(t)) if pr else (lambda t,q:r*(1-t*.75)),up=(0,0,1),m=m);c=pinta_(pat or col,len(v),t,a,v)
    if punta is not None: c[t>corte]=hx(punta)
    mete(n,v,f,c,mat,None,wc=reparte(n,v))
def ala(poly,col,x=.05,z_=.85,ang=35,incl=0,pat=None,n='ala',g_=.006,mancha=None,k=14,mat='tela'):
    """ala: poligono (x hacia fuera, z) para el lado L; se refleja"""
    for s in(1,-1):
        b=espalda(z_,s*x*.6,.02);p=np.array(poly,float);R=giro(incl,0,s*ang);Q=np.stack([p[:,0]*s,0*p[:,0],p[:,1]],1)@R.T+b;c=Q.mean(0);m=len(Q);e=(Q[p[:,0].argmax()]);cadena(n+('L' if s>0 else 'R'),'spine01',[b,(b+e)/2,e],r=.02,g=.5,k=k,kf=.4,d=.86,c=0);N=R@np.array([0,1,0.]);V=np.concatenate([Q-N*g_/2,Q+N*g_/2,[c-N*g_,c+N*g_],.5*(Q+c)-N*g_*.9,.5*(Q+c)+N*g_*.9]);f=[]
        for i in range(m): j=(i+1)%m;f+=[(i,j,2*m+2+j,2*m+2+i),(2*m+2+i,2*m+2+j,2*m),(j+m,i+m,3*m+2+i,3*m+2+j),(3*m+2+j,3*m+2+i,2*m+1),(i+m,j+m,j,i)]
        C=np.tile(hx(col),(len(V),1));C[2*m:]=hx(mancha or col);
        if pat: C=pinta_(pat,len(V),None,None,(V-b)@R*[s,1,1])
        mete('ala',V,f,C,mat,None,wc=reparte(n+('L' if s>0 else 'R'),V))
def plumas(n,L0,col,punta,x=.05,z_=.9,ang=30,a0=20,a1=-80,w=.045,nom='plumas',medio=None):
    """ala de plumas"""
    for s in(1,-1):
        b=espalda(z_,s*x,.02);k_=nom+('L' if s>0 else 'R');R=giro(0,0,s*ang);e=np.array([s*np.cos(np.radians(-25)),0,np.sin(np.radians(-25))])@R.T;cadena(k_,'spine01',[b,b+e*L0*.5,b+e*L0],r=.03,g=.6,k=13,kf=.4,d=.86,c=0);V=[]
        for j,(cp,sc,dy) in enumerate(((n,1,0),(n-1,.58,-.012))):
            for i in range(cp):
                t=i/(cp-1);an=np.radians(a0+(a1-a0)*t);d=np.array([s*np.cos(an),0,np.sin(an)])@R.T;o=b+np.array([s*.09*(1-t),0,.05*(1-t)])@R.T+(np.array([0,1,0])@R.T)*dy;l=L0*sc*(.72+.28*np.sin(PI_*(t*.7+.25)));L=spl([o,o+d*l*.5+[0,.01,0],o+d*l],6);v,f,tt,a=tubo(L,lambda t,q:(w*np.sin(PI_*np.clip(t*.80+.14,0,1))**.6+.001)*np.sqrt(1/((np.cos(q)/.14)**2+np.sin(q)**2)),up=R@np.array([0,1,0.]),m=4);c=np.tile(hx(col if j==0 else (medio or claro(col,.3))),(len(v),1));c[tt>.66]=hx(punta if j==0 else col);V.append((v,f,c))
        v,f,c=une(V);mete('plumas',v,f,c,'tela',None,wc=reparte(k_,v))
def pelaje(L,col,l=.05,w=.02,n=26,punta=None,hueso='spine01',baja=.7,filas=2,nom='pelaje',sal=.02):
    """cuello de piel o melena: mechones a lo largo de una linea cerrada L (puntos) hacia abajo y fuera"""
    G=[];ce=np.asarray(L).mean(0);L=spl(np.concatenate([L,L[:1]]),n*filas+1)[:-1];col=hx(col)
    for i,p in enumerate(L): d=(p-ce)*[1,1,0];d/=np.linalg.norm(d)+1e-9;l_=l*(.8+.4*((i*7)%5)/4)*(1 if i%2 else .75);e=p+d*(sal+l_*(1-baja))+[0,0,-l_*baja];v,f,t,a=tubo([p+[0,0,.012],p+d*sal*.7+[0,0,-.004],(p+e)/2+d*sal,e],lambda t,q:w*(1-t**1.6)+.001,up=d,m=5);c=np.tile(col*(1 if i%2 else .88),(len(v),1));c[t>.7]=hx(punta) if punta else c[t>.7];G.append((v,f,c))
    fijo(G,hueso,nom,'tela')
def vendas(k,t0,t1,col,n=6,g_=.008,lados='LR'):
    for i in range(n): aro(k,t0+(t1-t0)*i/(n-1),.003,g_,mix(hx(col)[None],oscuro(col,.18)[None],[i%2])[0],lados=lados,alto=.016,n=10,m=5)
def perlas(col,r,z_=1.05,ra=None,n=16,off=.02,mat='brillo',cae=.0):
    e=elipse(min(z_,.93),off);V=[]
    for i in range(n): a=(i/n)*2*PI_;p=(e(a) if ra is None else np.array([np.sin(a)*ra,bon('neck01')[1]-np.cos(a)*ra,0]));p[2]=Z(z_)-cae*(.5+.5*np.cos(a))**2;V.append((*elip(p,r,5,7),col))
    fijo(V,'spine01','perlas',mat)
def flor(p,r,col,centro='#ffd23a',n=5,N=(0,-1,0)):
    R=alinea([0,0,1],N);return [(*elip(np.asarray(p)+R@np.array([np.cos(i/n*2*PI_)*r*.62,np.sin(i/n*2*PI_)*r*.62,0]),(r*.5,r*.5,r*.2),5,8,R),col) for i in range(n)]+[(*elip(np.asarray(p)+R@np.array([0,0,r*.12]),r*.3,5,8),centro)]
def pies(tipo,col,una='#f0e8d8',r=.012):
    """pies no humanos: 'garra' (ave), 'pata' (zarpa), 'pezuña'"""
    X['suela']=0
    for s in 'LR':
        q=P[cuer][(wf[s][cuer]>.5)];xc=q[:,0].mean();z=q[:,2].min();an=bon('foot.'+s);V=[(*tubo([an+[0,.004,.075],an+[0,.004,.03],[xc,an[1]-.004,z+.045],[xc,an[1]-.012,z+.022]],lambda t,q:.034-(.010 if tipo=='garra' else 0)*t,m=9)[:2],col)]
        if tipo=='garra':
            for dx,l in((-.045,.10),(0,.13),(.045,.10)): V.append((*tubo([[xc,an[1],z+.05],[xc+dx*.5,an[1]-l*.5,z+.030],[xc+dx,an[1]-l,z+.012]],lambda t,q:r*1.3*(1-t*.4),up=(0,0,1),m=6)[:2],col));V.append((*tubo([[xc+dx,an[1]-l+.004,z+.014],[xc+dx*1.15,an[1]-l-.030,z+.003]],lambda t,q:r*.8*(1-t)+.001,up=(0,0,1),m=5)[:2],una))
            V.append((*tubo([[xc,an[1],z+.05],[xc,an[1]+.05,z+.01]],lambda t,q:r*(1-t*.6),up=(0,0,1),m=6)[:2],col))
        elif tipo=='pata':
            V.append((*elip([xc,an[1]-.045,z+.036],(.052,.090,.042),7,12),col))
            for dx in(-.03,0,.03): V.append((*elip([xc+dx,an[1]-.125,z+.022],(.018,.026,.022),6,8),col));V.append((*tubo([[xc+dx,an[1]-.146,z+.020],[xc+dx,an[1]-.166,z+.006]],lambda t,q:.007*(1-t)+.001,up=(0,0,1),m=4)[:2],una))
        else: V.append((*torno([xc,an[1]-.03,z],[(0,.060),(.03,.058),(.075,.042),(.09,.0)],12,sy=1.2),col))
        fijo(V,{'foot.'+s:1},'pie','piel');TAPA.append(('pie',s))
def garras(col,l=.028):
    """uñas largas en las manos"""
    for s in 'LR':
        for k in range(1,6): h,t,_=HU[f'finger{k}-3.{s}'];d=nor(t-h);v,f,tt,a=tubo([t-d*.006,t+d*l*.5,t+d*l],lambda q,_a:.0075*(1-q)+.001,up=(0,0,1),m=5);fijo([(v,f,col)],{f'finger{k}-3.{s}':1},'garra','plas')

def medias(t0,t1,c1,c2,n=14,off=.004,s=None):
    """medias a rayas"""
    for q in(s or 'LR'): funda('p',q,t0,t1,off,None,n=n,m=12,nom='media') if 0 else funda('p',q,t0,t1,off,lambda t,a,v:np.where((np.round((t-t0)/(t1-t0)*(n-1))%2<1)[:,None],hx(c1),hx(c2)),n=n,m=12,nom='media')
    TAPA.append(('m',zona('p',s,t0+.03,9)))
def melena(col,pt=None,angs=(110,135,160,180,200,225,250),l=.4,w=.036,u=.32,lat=.64,g0=.6,g1=.85,abre=.03,r=.024,th=.018,n=10,ond=0):
    """melena larga suelta con huesos"""
    for i,a in enumerate(angs):
        e=sobre(a,u,.16);k=f'me{len(CADS)}';d=np.array([np.sin(np.radians(a)),-np.cos(np.radians(a)),0]);l_=l*(1 if abs(180-a%360)<45 else .88);L=[e,e+d*abre*.6+[ond,0,-l_*.33],e+d*abre+[-ond,0,-l_*.66],e+d*abre+[0,0,-l_]];cadena(k,'head',np.array(L)+O,r=r,g=7,k=7,d=.9);gordo([sobre(a,.92,.11),sobre(a,lat,.16)]+L,w,th,col=col,pt=pt,g0=g0,g1=g1,n=n,cad=k)
def lados(col,pt=None,a=88,l=.30,w=.026,g0=.6,g1=.85,n=10):
    """mechon largo a cada lado de la cara"""
    for s in(1,-1): e=sobre(s*a,.34,.18);k=f'la{len(CADS)}';L=[e,e+[s*.010,-.010,-l*.33],e+[s*.016,-.014,-l*.66],e+[s*.02,-.010,-l]];cadena(k,'head',np.array(L)+O,r=.022,g=8,k=9,d=.9);gordo([sobre(s*a*.6,.95,.12),sobre(s*a,.72,.19)]+L,w,.016,col=col,pt=pt,g0=g0,g1=g1,n=n,cad=k)

def bestia(W=.42,F=.40,B=.44,n=2.3,jaw=.25,cor=.1,uc=.5,top=1.,mof=0,um=.32,na=34,nu=24,col=None):
    """cabeza de animal: huevo con mandibula (jaw), coronilla (cor), mofletes (mof a la altura um). Deja listas sup/en/sobre"""
    H=HC
    def wx(u):
        u=np.asarray(u,float);t=np.where(u<uc,(uc-u)/uc,(u-uc)/(top-uc));r=np.clip(1-np.clip(t,0,1)**n,0,1)**(1/n);return np.maximum(W*r*(1-jaw*suave((uc-u)/uc)*(u<uc)-cor*suave((u-uc)/(top-uc))*(u>uc))+mof*np.exp(-((u-um)/.10)**2)*(r>.05),1e-4)
    def sup(a,u,f=True): a=np.asarray(a,float);u=np.asarray(u,float);w=wx(u);k=w/W;return np.stack(np.broadcast_arrays(w*np.sin(a),np.where(np.cos(a)>0,-F*k*np.cos(a),-B*k*np.cos(a)),u),-1)
    def en(x,u,f=0): x=np.asarray(x,float);u=np.asarray(u,float);r=np.clip(np.abs(x)/wx(u),0,.999);p=sup(np.arcsin(r)*np.sign(x),u);return np.stack([p[...,0],p[...,1]-f,p[...,2]],-1)*H
    X.update(sup=sup,en=en,wx=wx);u=top*(.5-.5*np.cos(np.linspace(.03,PI_-.02,nu)));a=np.linspace(-PI_,PI_,na,endpoint=False);A,UU=np.meshgrid(a,u);V=sup(A,UU).reshape(-1,3)*H;F_=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nu-1) for j in range(na)];V=np.concatenate([V,[[0,0,0],[0,0,top*H]]]);c=len(V)-2;F_+=[(c,(j+1)%na,j) for j in range(na)]+[(c+1,(nu-1)*na+j,(nu-1)*na+(j+1)%na) for j in range(na)]
    uv=np.stack([np.where(V[:,1]<.004,.5+V[:,0]/H,.5+np.sign(V[:,0])*.48),V[:,2]/H],1);C=np.tile(PIEL if col is None else hx(col),(len(V),1));C=mix(C,PIEL2,.5*suave((.10-V[:,2]/H)/.10));mete('cabeza',V+O,F_,C,'cara',hw(V),uv=uv)
def morro(l,w,h,u=.24,col=None,nariz='#2a1a24',rn=.022,punta=.62,labio=None,sonrisa=.01,x=.0,sube=.0,mandib=True):
    """hocico alargado con mandibula; w y h semianchos en la base"""
    col=PIEL if col is None else hx(col);b=en(0,u,-.02);k=lambda t:(1-(1-punta)*t)*np.sqrt(np.clip(1-np.clip((t-.72)/.30,0,1)**2,0.02,1));AC=[(*tubo([b,b+[0,-l*.45,sube*.4],b+[0,-l*.85,sube*.9],b+[0,-l-.02,sube]],lambda t,q:k(t)*np.sqrt(1/((np.cos(q)/h)**2+(np.sin(q)/w)**2)),up=(0,0,1),m=14)[:2],col)]
    L=spl([b,b+[0,-l*.45,sube*.4],b+[0,-l*.85,sube*.9],b+[0,-l-.02,sube]],8)
    AC=[(*tubo(L,lambda t,q:k(t)*np.sqrt(1/((np.cos(q)/h)**2+(np.sin(q)/w)**2)),up=(0,0,1),m=14)[:2],col)]
    if mandib: AC.append((*tubo(L[:-1]+[0,.004,-h*.62],lambda t,q:k(t*.95)*.90*np.sqrt(1/((np.cos(q)/(h*.55))**2+(np.sin(q)/w)**2)),up=(0,0,1),m=12)[:2],mix(col[None],PIEL2[None],[.35])[0]))
    cab(AC,'hocico','piel');e=L[-1];D=[(*elip(e+[0,.004,h*punta*.42],(rn*1.25,rn*.85,rn*.85),7,10),nariz)] if rn else []
    if labio:
        for s in(1,-1): t=np.linspace(.08,.86,6);D.append((*tubo([L[int(round(q*7))]*0+np.array([np.interp(q,np.linspace(0,1,8),L[:,0]),np.interp(q,np.linspace(0,1,8),L[:,1]),np.interp(q,np.linspace(0,1,8),L[:,2])])+[s*w*k(q)*.97,0,-h*.36*k(q)+sonrisa*(1-q)**2] for q in t],.0036,m=4)[:2],labio))
    if D: cab(D,'nariz','plas')
    return b,e
def bigotesA(x,u,col='#f4f0ff',l=.11,f=.05,n=3):
    cab([(*tubo([en(s*x,u+.03*i,f),en(s*(x+l*.45),u+.05*i,f+.02),en(s*min(.30,x+l),u+.05*i,.0)+[s*l*.35,0,.0]],lambda t,q:.0026*(1-t*.6),m=4)[:2],col) for s in(1,-1) for i in np.linspace(-1,1,n)],'bigotesA')

def tramo(k,t0,t1,w,d,col,lados_='LR',mat='plas',b=.18,w2=None,cil=False,off=(0,0,0),nom='tramo',m=14):
    """bloque o cilindro rigido a lo largo de un miembro (k 'b'/'p'), de t0 a t1; w,d semianchos"""
    for s in lados_:
        q=1 if s=='L' else -1;r=rama(s,k);p0,p1=r(t0),r(t1);o=np.array([off[0]*q,off[1],off[2]]);p0=p0+o;p1=p1+o;l=np.linalg.norm(p1-p0)/2;R=alinea([0,0,1],p1-p0);h=(('upperarm01.','lowerarm01.') if k=='b' else ('upperleg01.','lowerleg01.'))[int((t0+t1)/2>1)]+s;e=(w2 or w)/w
        if cil: V=torno((p0+p1)/2,[(-l,w*.82),(-l*.86,w),(l*.86,w*e),(l,w*e*.82)],m,R)
        else:
            v,f=caja([0,0,0],(w,d,l),None,b);k_=1+(e-1)*(v[:,2]/l*.5+.5);v=v*np.stack([k_,k_,1+0*k_],1);V=(v@R.T+(p0+p1)/2,f)
        fijo([(*V,col)],{h:1},nom,mat)
def bola_(k,t,r,col,lados_='LR',mat='plas',hueso=None,nom='rotula'):
    for s in lados_: h=hueso or (('upperarm01.','lowerarm01.') if k=='b' else ('upperleg01.','lowerleg01.'))[int(t>=1)];fijo([(*elip(rama(s,k)(t),r,8,12),col)],{h+s:1},nom,mat)
def pie_(col,s_=(.055,.105,.040),suela=None,lados_='LR',mat='plas',b=.2):
    """pie de bloque"""
    X['suela']=0
    for s in lados_:
        q=P[cuer][(wf[s][cuer]>.5)];xc=q[:,0].mean();z=q[:,2].min();an=bon('foot.'+s);L=[(*caja([xc,an[1]-.045,z+s_[2]+(.012 if suela else 0)],s_,None,b),col)]
        if suela: L.append((*caja([xc,an[1]-.045,z+.009],(s_[0]*1.08,s_[1]*1.06,.010),None,.1),suela))
        fijo(L,{'foot.'+s:1},'pieB',mat);TAPA.append(('pie',s))
def sincuerpo(manos=True):
    """oculta el cuerpo (robots, piedra); deja las manos"""
    TAPA.append(('m',~zona('m') if manos else np.ones(len(P),bool)))

def cuelloB(r,col,mat='plas',z_=1.02,anill=0,sy=1.):
    """cuello para robots y piedra: une torso y cabeza y se dobla con ellos"""
    y=bon('neck01')[1];L=spl([[0,y,Z(z_)],[0,(y+O[1])/2,(Z(z_)+O[2])/2+.01],[0,O[1],O[2]+.16*HC]],9);v,f,t,a=tubo(L,lambda t,q:r*(1+anill*np.sin(t*44))*np.sqrt(1/(np.cos(q)**2/sy**2+np.sin(q)**2)),up=(0,-1,0),m=14);mete('cuelloB',v,f,np.tile(hx(col),(len(v),1)),mat,pw(v,k=12))
def tobillo(col,r=.040,mat='plas'):
    for s in 'LR':
        q=P[cuer][(wf[s][cuer]>.5)];xc=q[:,0].mean();z=q[:,2].min();an=bon('foot.'+s);fijo([(*tubo([an+[0,0,.05],an,[xc,an[1]-.02,z+.03]],r,m=10)[:2],col)],{'foot.'+s:.6,'lowerleg01.'+s:.4},'tobillo',mat)
def dorso(col,s_=(.034,.050,.050),mat='plas',lados_='LR',b=.25,fuera=.012):
    """bloque en el dorso de la mano"""
    for s in lados_: a=bon('wrist.'+s);e=bon('finger3-1.'+s);k=bon('finger5-1.'+s)-bon('finger2-1.'+s);d=nor(e-a);k=nor(k-(k@d)*d);n=np.cross(d,k);q=bon('finger3-3.'+s)-e;n=-n if q@n>0 else n;R=np.column_stack([n,k,d]);fijo([(*caja((a*.45+e*.55)+n*fuera,s_,R,b),col)],{'wrist.'+s:1},'dorso',mat)

exec(compile(open('/home/claude/fig/esculpe.py').read(),'esculpe.py','exec'),globals())
exec(compile(open('/home/claude/fig/ropa.py').read(),'ropa.py','exec'),globals())
