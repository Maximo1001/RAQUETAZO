from kit import *
import lib
# Sheriff Espina, desde cero: un saguaro con placa. Columna de costillas de verdad, brazos de cactus por orejas, bigotazo blanco de herradura, sombrero de ala ancha
# con una flor que lo atraviesa y un mochuelo ayudante encima, gabardina de cuero abierta en dos faldones, canana de pelotas de tenis, zahones con flecos y guitarra.
KC=1.42
BASE=dict(g='m',edad=.4,piel='#3f9448',piel2='#1d5230',mus=.45,peso=.16,pier=.62,hom=.62,cint=.30,H=.300,mano=.85,carisma=dict(cab=KC,baja=.006,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.14,pierna=1.,pie=1.10))
TOPE=95000
TRIS=dict(Mandibula=600,Nariz=700,Frente=2200,Gabardina=2600,Mano=1300,Pantalon=2200,Bota=1500,Suela=500)
VO,VM,VC='#1f5c33','#3c9147','#86cf5e';CU,C2,C3='#9e5a2c','#64341a','#d0904c';CR='#fff3da';SO,S2,S3='#d2a868','#a0703a','#f0d29a';RO,R2,R3='#d83a34','#8e1c26','#ff7a5e';AZ,A2,A3='#2f4a86','#1c2c58','#5474b8';OR,ON,OC='#f6c23e','#a66e1c','#ffeca6';TU,T2='#2cb8ac','#13706e';PL,P2='#dfe6f2','#8a93ac';RS,RC='#f4568e','#ffb3cc';BL,B2='#fffdf6','#d9d6e4';NE='#22141c';ZA,Z2='#5e3222','#3c1e16';LA=((1,'L'),(-1,'R'))
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
GESTOS=lambda:dict(man=E(0,-.030,.080),par=E(0,-.06,.16))
NC=12;ax_=lambda V:(V-[0,0,0])
def costilla(q,n=NC): return np.abs(np.cos(np.asarray(q)*n/2.))       # 1 en la cresta, 0 en el surco
def cols_(n,k=1.):
    """columnas dobladas en cada franja de la costilla: surco, cuerpo, filo de luz"""
    A=[];I=[];d=2*pi/n
    for i in range(n):
        for a,b,c in((-.13,.13,0),(.13,.36,1),(.36,.64,2),(.64,.87,1)): A+=[(i-.5+a)*d+.0003,(i-.5+(a+b)/2)*d,(i-.5+b)*d-.0003];I+=[c]*3
    C=np.array([hx(x) for x in(VO,VM,VC)])[I];return np.array(A),C
def lama(P,m,A,C,k=None):
    """malla cerrada en vueltas de len(A) columnas"""
    nq=len(A);n=len(P)//nq;F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(n-1) for j in range(nq)];return P,F,np.tile(C,(n,1))
def verde(q,n=NC,k=1.):
    c=costilla(q,n);C=mix(np.tile(hx(VO),(len(c),1)),hx(VM),ss(.12,.42,c));C=mix(C,hx(VC),ss(.70,.97,c));return mix(np.tile(hx('#56ad50'),(len(c),1)),C,k)
def pincho(p,o,l=.022,n=3,g=.0022,s=0):
    """areola con puas ordenadas"""
    o=nor(np.asarray(o,float));x,y,_=ejesN(o);G=[(*bola(p,(.0050,.0050,.0032),4,6,base(o)),'#f0dca8')]
    for i in range(n): a=2*pi*i/n+pi/2+s;d=nor(o*.75+(x*cos(a)+y*sin(a))*.75);G.append((*tub([p,p+d*l],[g,.0003],4),BL))
    return G
def saguaro(P,r,n=8,m=26,ini=.0,amp=.13):
    """brazo de cactus con costillas y punta redonda. Devuelve malla y puntos de cresta"""
    P=spl(P,m);L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum();T=nor(np.gradient(P,axis=0));A,C=cols_(n);x=base(T[0])[:,0];V=[]
    for i,(p,d) in enumerate(zip(P,T)): x=nor(x-d*(x@d));y=np.cross(d,x);u=i/(m-1);R=r*(1-ini*(1-u))*np.sqrt(max(.0004,1-max(0,1-(1-u)*L/(r*.95))**2));k=R*(1+amp*(costilla(A,n)-.6));V.append(p+np.outer(np.cos(A)*k,x)+np.outer(np.sin(A)*k,y))
    V,F,C=lama(np.vstack(V),m,A,C);F=F if (nrm(V,F)*(V-np.repeat(P,len(A),0))).sum(1).mean()>0 else [f[::-1] for f in F];return V,F,C
def guedeja(P,w,n=7,m=30,cs=(BL,B2,'#b4aec8'),pl=.80,amp=.15,lleno=.50,up=(0,-1,.1)):
    """mechon ancho peinado: surcos a lo largo con franjas nitidas"""
    A=[];I=[];d=2*pi/n
    for i in range(n):
        for a,b,c in((-.14,.14,2),(.14,.40,1),(.40,.86,0)): A+=[(i+a)*d+.0004,(i+b)*d-.0004];I+=[c]*2
    A=np.array(A);S=spl(P,m);T=nor(np.gradient(S,axis=0));u=np.linspace(0,1,m);V=[]
    for p,q,t in zip(S,T,u):
        x=nor(np.cross(np.array(up,float),q));y=np.cross(q,x);k=(w*(lleno+(1-lleno)*sin(pi*min(1,t*1.7)*.5))*(1-max(0,t-.22)/.78)**.80+.0004)*(1+amp*(np.abs(np.sin(A*n/2))-.6))*(1 if t>0 else .4);V.append(p+np.outer(np.cos(A)*k,x)+np.outer(np.sin(A)*k*pl,y))
    V,F,C=lama(np.vstack(V),m,A,np.array([hx(cs[i]) for i in I]));F=F if (nrm(V,F)*(V-np.repeat(S,len(A),0))).sum(1).mean()>0 else [f[::-1] for f in F];return V,F,C
def flor(p,N,k,cs=(RS,RC),n=8,seed=0):
    x,y,N=ejesN(N);G=[]
    for c,l,ab,g in((cs[0],1.,.95,0.),(cs[1],.74,.60,pi/n)):
        for i in range(n): a=2*pi*i/n+g+seed;d=x*cos(a)+y*sin(a);G+=hoja_(p+d*k*.10,d*sin(ab)+N*cos(ab)*.9,N*sin(ab)-d*cos(ab)*.4,k*l,k*.27,c,None,-.18 if c==cs[0] else -.05,True,5,'#fff0f6' if c==cs[1] else None)
    G.append((*bola(p+N*k*.18,(k*.24,k*.24,k*.20),6,10,base(N)),OR))
    for i in range(9): a=2*pi*i/9;d=x*cos(a)+y*sin(a);G.append((*tub([p+N*k*.22+d*k*.12,p+N*k*.52+d*k*.26],[k*.018]*2,4),OC));G.append((*bola(p+N*k*.54+d*k*.27,(k*.045,)*3,4,6),'#ff9a2a'))
    return G
# ------------------------------------------------ cabeza
def cara(col):
    global VH;CFG['O']=CFG['O']+[0,-.002,.020];cabk(KC);VH=v=Vol(E(-.135,-.150,-.035),E(.135,.125,.300),.0030)
    Z=[-.012,.03,.08,.14,.20,.245,.272];v.mas(v.tubo([E(0,.004,z) for z in Z],[.074,.092,.101,.102,.099,.086,.060]))
    for s in(1,-1): v.mas(v.ell(E(s*.050,-.070,.104),(.040,.034,.030)),.024);v.menos(v.ell(E(s*.046,-.122,.160),(.030,.026,.024)),.016)
    v.mas(v.tubo([E(-.070,-.082,.192),E(0,-.098,.190),E(.070,-.082,.192)],[.012,.015,.012]),.022)
    A,CB=cols_(NC);nq=len(A);ZZ=np.r_[-.040,-.026,-.008,np.linspace(.014,.262,24)];V=[];CO=[]
    for z in ZZ:
        z1=max(z,-.004);kz=1. if z>=-.004 else np.sqrt(max(.02,1-((-.004-z)/.040)**2))
        for q in A:
            e=V3(sin(q),-cos(q),0);p=corte(v,E(0,.004,z1)+e*.17,E(0,.004,z1)+e*.01);r=np.linalg.norm(p-E(0,.004,z1));fr=float(ss(1.15,.70,abs((q+pi)%(2*pi)-pi))*ss(.055,.085,z)*ss(.225,.205,z));V.append(E(0,.004,z)+e*(r*kz+.0120*(costilla(q)**.8-.62)*(1-.92*fr)));CO.append(1-.62*fr)
    V=np.array(V);n=len(ZZ);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(n-1) for j in range(nq)]+[tuple(range(nq))[::-1]];C=np.tile(CB,(n,1));C=mix(np.tile(hx('#4fa64c'),(len(V),1)),C,np.array(CO));C=C*(.80+.20*ss(-.03,.05,V[:,2]-E(0,0,0)[2]))[:,None];pon('Cabeza',V,F,C,'piel','head',imp=JUSTO)
    def fondo(V,N): q=np.arctan2(V[:,0],-(V[:,1]-E(0,.004,0)[1]));return mix(np.tile(hx('#4fa64c'),(len(V),1)),verde(q),.38)
    ojos_dib(v,[(E(s*.0445,-.098,.1560),(s*.36,-.93,.02),s) for s in(1,-1)],.0370,.262,fondo,caja=(1.12,.96),ojo=('#7a3c10','#d98a24','#ffd86a'),blanco='#fff6e2',ab=.66,baja=.62,inc=-.045,R=.090,pest=.2,sinceja=1,parpado='#2f7a3e',ceja='#fffdf6',cg=.050,cy=.535,cl=.170,cx=.082,ct=.022,ca=.020,tinta='#1a1214',linea='#256b38',pliegue='#256b38')
    # narizota de cactus
    v2=Vol(E(-.05,-.185,.085),E(.05,-.06,.195),.0024);v2.mas(v2.tubo([E(0,-.092,.180),E(0,-.112,.150),E(0,-.130,.128)],[.0125,.0165,.0240]));[v2.mas(v2.ell(E(s*.019,-.118,.120),(.0125,.0135,.0105)),.010) for s in(1,-1)];V,F=v2.malla();N=nrm(V,F);C=tono(N,'#3f9a46','#8ed262');C=mix(C,hx('#e88a6a'),np.exp(-(((V-E(0,-.150,.130))/[.022,.02,.018])**2).sum(1))*.55);pon('Nariz',V,F,C,'piel','head')
    # mandibula, boca y espiga
    j=Vol(E(-.07,-.150,.000),E(.07,.02,.100),.0026);j.mas(j.ell(E(0,-.070,.046),(.056,.046,.032)));j.mas(j.ell(E(0,-.100,.048),(.028,.022,.022)),.018);j.menos(j.ell(E(0,-.098,.082),(.036,.030,.012)),.004);V,F=j.malla();q=np.arctan2(V[:,0],-(V[:,1]-E(0,.004,0)[1]));pon('Mandibula',V,F,mix(np.tile(hx('#4fa64c'),(len(V),1)),verde(q),.45),'piel','head',gesto=('man',1.))
    pon('Boca',*une([(*bola(E(0,-.088,.074),(.032,.024,.008),7,14),'#6a1a2c'),(*bola(E(0,-.096,.070),(.017,.016,.006),6,10),'#f07a86')]),'piel','head',gesto=('man',.7),imp=JUSTO)
    a,b=E(-.020,-.110,.072),E(-.098,-.190,.050);d=nor(b-a);G=[(*tub([a,b],.0022,5),'#e0b04a')];x,yy,_=ejesN(d)
    for i in range(5):
        for sg in(1,-1): p=b+d*(.007*i-.006);G+=hoja_(p,d+x*sg*.55,yy,.018,.0050,'#ffd86a','#d89a2c',0,True,4)
    G+=hoja_(b+d*.028,d,yy,.018,.005,'#ffd86a','#d89a2c',0,True,4);pon('Espiga',*une(G),'pelo','head',gesto=('man',1.),imp=JUSTO)
    # bigote de herradura
    G=[]
    for s in(1,-1):   # dos guedejas anchas y peinadas por lado, bien juntas
        for P,w,n_,c in(([E(s*.006,-.132,.094),E(s*.030,-.142,.084),E(s*.056,-.128,.058),E(s*.070,-.112,.030),E(s*.074,-.108,.008)],.0215,7,0),([E(s*.002,-.138,.108),E(s*.030,-.150,.106),E(s*.066,-.134,.088),E(s*.098,-.106,.078),E(s*.116,-.094,.098),E(s*.110,-.096,.114)],.0250,8,1)):
            G.append(guedeja(P,w,n_))
        G.append(guedeja([E(s*.012,-.112,.1835),E(s*.030,-.124,.1870),E(s*.056,-.112,.1960),E(s*.080,-.086,.1965),E(s*.094,-.066,.1880)],.0125,5,16,pl=.85,lleno=.72,up=(0,-1,.2)))
    pon('Bigote',*une(G),'pelo','head',imp=JUSTO)
    # pinchos en las crestas y brazos por orejas
    G=[]
    for i in range(NC):
        q=2*pi*i/NC;fr=abs((q+pi)%(2*pi)-pi)<1.2
        for z in np.arange(.010,.235,.046)+.023*(i%2):
            if fr and z>.05: continue
            e=V3(sin(q),-cos(q),0);p=corte(v,E(0,.004,z)+e*.17,E(0,.004,z)+e*.01);G+=pincho(p+e*.0045,e+[0,0,.1],.021,3)
    for s,P,r in((1,[E(.080,.010,.088),E(.128,.008,.086),E(.158,.006,.106),E(.163,.006,.146),E(.160,.006,.186)],.0270),(-1,[E(-.080,.010,.052),E(-.120,.008,.050),E(-.146,.006,.066),E(-.150,.006,.098),E(-.148,.006,.124)],.0235)):
        V,F,C=saguaro(P,r);pon('BrazoC.'+('L' if s>0 else 'R'),V,F,C,'piel','head',imp=JUSTO);Q=spl(P,20)
        for k in((9,12,15,18) if s>0 else (9,13,17)):
            for a in(0,pi/2,pi,3*pi/2): B=base(nor(Q[min(19,k+1)]-Q[k-1]));o=B[:,0]*cos(a)+B[:,1]*sin(a);G+=pincho(Q[k]+o*r*1.04*(1 if k<18 else .8),o,.017,3,.0019)
        if s>0: G+=flor(Q[-1]-[0,0,.004],(.15,-.35,1),.034)
        else: G+=[(*bola(Q[-1]+[0,0,.002],(.0105,.0105,.0150),6,9),RS),(*bola(Q[-1]+[.004,0,.012],(.0060,.0060,.0085),5,8),RC)]
    pon('Pinchos',*une(G),'pelo','head',imp=JUSTO)
# ------------------------------------------------ sombrero
def sombrero(col):
    global HT;c=E(0,.012,.242);R=rot(-2,-5,0);nq=56;A=np.linspace(0,2*pi,nq+1);T=lambda x,y,z:c+R@V3(x,y,z)
    def ala(u,w,o=0.): q=2*pi*u;r=.094+w*(.128-.016*abs(sin(q))**3);k=abs(sin(q));return T(sin(q)*r,-cos(q)*r*1.05,.006+k**2.4*w**1.7*.078-(1-k*k)*w**1.3*.026*(1 if cos(q)>0 else .6)+o)
    up=lambda V:np.tile([0,0,1.],(len(V),1));G=[];W,iw=tr([0,.86,.90,1.],[6,1,1]);V,F,_,q=m3(lambda u,w:ala(u,w,.0045*(1-w**6*.6)),np.linspace(0,1,nq+1),W,up);G.append((V,F,np.array([hx(x) for x in(SO,S2,S3)])[np.array(iw)[q]]));V,F,_,_=m3(lambda u,w:ala(u,w,-.0045*(1-w**6*.6)),np.linspace(0,1,nq+1),np.linspace(0,1,8),lambda V:-up(V));G.append((V,F,hx('#8e5e34')));G.append((*tub([ala(u,1.) for u in np.linspace(0,1,nq+1)],.0062,7,cap=False),S2))
    H=[(.0985,.0),(.0985,.018),(.0980,.036),(.0950,.062),(.0890,.086),(.0790,.103),(.060,.112),(.034,.113),(.0,.112)]
    def copa(q,i,o=0.): r,h=H[i];t=h/.112;pz=.20*np.exp(-((abs((q+pi)%(2*pi)-pi)-.62)/.34)**2)*ss(.35,.9,t);r=(r+o)*(1-pz);x,y_=sin(q)*r,-cos(q)*r*1.04;return T(x,y_,h-.030*float(ss(.72,1.,t))*np.exp(-(x/.026)**2)-.010*float(ss(.6,1.,t))*(cos(q)<0)*(r>.03))
    V=np.array([copa(q,i) for i in range(len(H)) for q in A[:-1]]);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(len(H)-1) for j in range(nq)];F=F if (nrm(V,F)*(V-T(0,0,.03))).sum(1).mean()>0 else [q[::-1] for q in F];z_=np.repeat([h for _,h in H],nq);cr=np.exp(-((((V-c)@R)[:,0])/.016)**2)*(z_>.09);G.append((V,F,mix(np.tile(hx(SO),(len(V),1)),hx(S2),cr*.75)));pon('Sombrero',*une(G),'tela','head',imp=JUSTO)
    G=[];r_=lambda q,h,o:T(sin(q)*(.0985+o),-cos(q)*(.0985+o)*1.04,h);ex=lambda V:V-T(0,0,.02);W,iw=tr([0,.16,.84,1.],1);V,F,_,q=m3(lambda u,w:r_(2*pi*u,.006+.028*w,.0045+.002*sin(pi*w)),np.linspace(0,1,49),W,ex);G.append((V,F,np.array([hx(x) for x in(OR,R2,OR)])[np.array(iw)[q]]));M=[]
    for i in range(11): q=2*pi*i/11+.29;o=nor(R@V3(sin(q),-cos(q),0));p=r_(q,.020,.0075);M+=[torno(p,[(.0,-.002),(.0125,-.001),(.0118,.0030),(.0060,.0045),(0,.0050)],base(o),12,cols=[P2,P2,PL,PL,PL]),(*bola(p+o*.0045,(.0052,.0052,.0036),5,8,base(o)),TU)]
    pon('CintaS',*une(G),'cuero','head',imp=JUSTO);pon('Conchas',*une(M),'metal','head',imp=JUSTO)
    # la flor que atraviesa la copa
    t0=T(.004,-.004,.070);t1=T(.004,-.004,.112);V,F,C=saguaro([t0,(t0+t1)/2,t1],.0205,7,10);G=[(V,F,C)]+flor(t1-R[:,2]*.002,R@V3(.05,-.38,1),.066);pon('FlorS',*une(G),'pelo','head',imp=JUSTO);HT=(T,R,ala)
    # barboquejo con cuenta
    P=[E(.098,-.018,.234),E(.104,-.040,.12),E(.080,-.070,.020),E(.030,-.110,-.028),E(0,-.118,-.036)];P2_=P+[p*[-1,1,1] for p in P[-2::-1]];pon('Barboquejo',*une([(*tub(spl(P2_,34),.0030,5),C2),(*bola(E(0,-.118,-.040),(.0085,.0085,.0105),6,9),TU)]),'cuero','head',imp=JUSTO)
def mochuelo(col):
    """el ayudante: un mochuelo de cactus con su propia estrella"""
    T,R,ala=HT;k=.0135;c=ala(.735,.60,.0045)+[0,-.006,.0];B=np.eye(3)@rot(0,0,14);X=lambda x,y,z:c+B@(V3(x,y,z)*k);G=[];v=Vol(c-[.05,.05,.01],c+[.05,.05,.105],.0024);v.mas(v.ell(X(0,0,2.1),(2.05*k,1.80*k,2.3*k)));v.mas(v.ell(X(0,-.1,4.6),(1.95*k,1.70*k,1.55*k)),.010);V,F=v.malla();N=nrm(V,F);q=(V-c)@B/k;C=tono(N,'#6a4226','#b07a48');C=np.where(((q[:,1]<-.7)&(q[:,2]<3.3)&(np.abs(q[:,0])<1.35))[:,None],hx('#fbe8c6'),C);pon('Mochuelo',V,F,C,'pelo','head',imp=2.)
    for s in(1,-1):
        o=nor(B@V3(s*.36,-1,.05));p=corte(v,X(s*.84,-3.4,4.65),X(s*.60,0,4.65));p=X(s*.8,-1.6,4.65) if p is None else p;RR=base(o);G+=[(*bola(p,(1.02*k,1.02*k,.30*k),6,16,RR),'#fff0d2'),(*bola(p+o*.12*k,(.70*k,.70*k,.32*k),6,14,RR),OR),(*bola(p+o*.30*k,(.36*k,.36*k,.22*k),6,12,RR),NE),(*bola(p+o*.50*k+[-.16*k,0,.18*k],(.12*k,)*3,5,7),'#ffffff')]
        G.append((*tub([X(s*1.0,-.2,5.7),X(s*1.5,-.3,6.7)],[.55*k,.02*k],6),'#6a4226'));G.append((*tub(spl([X(s*.15,-1.75,5.35),X(s*.9,-1.75,5.75),X(s*1.7,-1.0,6.1)],6),lambda t:.20*k*(1-.6*t),5),'#fbe8c6'))
        for i in range(4): G+=hoja_(X(s*1.75,.2+.25*i,3.2-.35*i),B@V3(s*.10,.25,-1),B@V3(s,-.15,.1),(2.5-.25*i)*k,.55*k,['#8a5a34','#a8703e'][i%2],None,.1,True,5,'#fbe8c6')
        for d in(-.35,0,.35): G.append((*tub([X(s*.7+d,-.6,.20),X(s*.7+d*1.5,-1.35,.10)],[.22*k,.12*k],5),OR))
    for j in range(3):
        for i in range(3-j%2): G+=hoja_(X((i-(2-j%2)/2)*.75,-1.82+.05*j,3.0-.62*j),B@V3(0,-.1,-1),B@V3(0,-1,.1),.55*k,.24*k,'#b07a48',None,0,False,4)
    G.append((*tub([X(0,-1.80,4.75),X(0,-2.20,4.45),X(0,-2.05,4.05)],[.34*k,.26*k,.02*k],6),'#ffb02e'));G+=lamina(estrella_(.62*k),X(.78,-1.75,2.3),FRONTAL,.10*k,OR,OC,.06*k);pon('MochueloD',*une(G),'pelo','head',imp=JUSTO)
# ------------------------------------------------ cuello y tronco
def cuelloC(col):
    y,zc,L=medidas();z1=zc+L;O=CFG['O'];p0=hue('neck01',0);P=spl([V3(0,p0[1]+.004,z1-.05),V3(0,p0[1]+.002,z1+.05),O+V3(0,.012,.070)],14);nq=NC*4;V,F=tub(P,1,4);V,F,C=saguaro(P,.0800,NC,16,0,.10);pon('cenidoCuello',V,F,C*.86,'piel','neck01',imp=JUSTO)
SEC=((1.0,.158,.092,.004,.070),(.80,.170,.112,-.004,.090),(.56,.146,.104,-.004,.085),(.32,.140,.106,0,.085),(.06,.146,.114,0,.090))
ab_=lambda t:np.interp(t,[0,.35,.70,.95,1.1],[.088,.074,.062,.052,.050])     # media abertura de la gabardina
def torso(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;v=Vol((-.29,y-.22,zc-.13),(.29,y+.20,z1+.12),.0048)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.055)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.05,y+.002,z1+.004),a+[-s*.026,0,.004]],[.056,.060]),.045)
    SUP,RAD=medidas_v(v,y,zc,L);V,F=v.malla();N=nrm(V,F);t=(V[:,2]-zc)/L;ax=np.abs(V[:,0]);cen=((V[:,1]<y-.01)&(ax<ab_(t)+.012))|((V[:,2]>z1+.030)&(ax<.078));H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05);C=tono(N,C2,CU);C=mix(C,hx(C3),.35*ss(.1,.5,ruido(V,11,4))*(N[:,2]>-.2));ch=tono(N,A2,AZ);cam=(ax<.004+.16*np.clip(t-.76,0,1))&(t>.76);ch[cam]=tono(N,'#e0ccaa',CR)[cam];C[cen]=ch[cen];V=V+N*(.0135*~cen)[:,None];lados(V,F,cen,'Frente','Gabardina',C,'tela','cuero',H,AZ,CU);ex=lambda V:np.tile([0,-1.,0],(len(V),1));G=[];M=[]
    for s in(1,-1):   # chaleco: escote con vivo, bolsillo, borde inferior en pico
        [G.append((*tub([SUP(s*x_,h_,.0030) for h_ in np.linspace(.14,.66,6)],.0016,4),A3)) for x_ in(.022,.044)];G.append((*tub([SUP(s*a,.30-.02*(a-.03)/.04,.0055) for a in np.linspace(.030,.068,5)],.0045,6),A2))
    for i in range(5): M.append((*bola(SUP(0,.61-.112*i,.0070),(.0088,.0050,.0088),6,10),OR))
    P=[SUP(0,.386,.012),SUP(.018,.31,.013),SUP(.036,.278,.013),SUP(.050,.300,.010)];M+=[(*tub(spl(P,14),.0028,5),OC),(*aro(P[2]-[0,.004,.006],FRONTAL,.0075,.0022,12,5),OR)];pon('Vivos',*une(G),'tela',H,imp=JUSTO)
    # solapas anchas en pico y canto hasta la cintura
    G=[]
    for s in(1,-1):
        f=lambda u,w:SUP(s*(ab_(1.00-.96*u)-.004+w*float(np.interp(u,[0,.12,.36,.40,.46,1.],[.040,.064,.084,.050,.017,.015]))),1.00-.96*u+.055*w*float(np.interp(u,[0,.30,.38,.46],[0,.2,1.,0])),.0200+.0050*sin(pi*w));W,iw=tr([0,.12,.84,1.],[1,2,1]);V,F,_,q=m3(f,np.r_[np.linspace(0,.34,8),.37,.40,.43,.47,np.linspace(.55,1,6)],W,ex);G.append((V,F,np.array([hx(x) for x in(C3,C2,C3)])[np.array(iw)[q]]))
        for k in range(3): M.append((*bola(SUP(s*(ab_(.44-.14*k)+.024),.44-.14*k,.0230),(.0100,.0055,.0100),6,10),PL if s<0 else ON))
    # canesu con flecos
    FL=[]
    S=spl([RAD(q,zc+L*h,.0190) for q,h in((1.75,.78),(2.2,.70),(2.75,.60),(pi,.545),(2*pi-2.75,.60),(2*pi-2.2,.70),(2*pi-1.75,.78))],33);G.append((*tub(S,.0052,6),C3))
    for i in range(33): p=S[i];o=nor((p-[0,y,0])*[1,1,0]);FL.append((*tub([p,p+o*.006-[0,0,.030],p+o*.003-[0,0,.060+.018*sin(pi*i/32)]],[.0052,.0044,.0012],4),[C3,CU][i%2]))
    pon('Solapas',*une(G),'cuero',H,imp=JUSTO);pon('Flecos',*une(FL),'cuero',H,imp=JUSTO)
    # estrella de sheriff
    p=SUP(.104,.80,.0330);o=nor(V3(.22,-1,.10));x,yy,o=ejesN(o);RR=np.stack([x,yy,o],1)@rot(0,0,8);M.append((*aro(p,RR,.0390,.0046,26,7),ON));M+=lamina(estrella_(.0500,5,.50),p+o*.0030,RR,.0042,OR,OC,.0022);M+=[(*bola(p+o*.0045+(RR[:,0]*sin(2*pi*i/5)+RR[:,1]*cos(2*pi*i/5))*.0510,(.0068,)*3,6,9),OC) for i in range(5)]+[(*bola(p+o*.0070,(.0105,.0105,.0045),7,12,base(o)),RO)];pon('Metal',*une(M),'metal',H,imp=JUSTO)
    # cuello subido de la gabardina
    f=lambda u,w,o=0.:(lambda q:V3(sin(q)*(.116+.024*w+o),y+.004-cos(q)*(.108+.022*w+o),z1+.022-.020*(1+cos(q))*.5+(.098-.040*(1+cos(q))*.5)*w))(.80+(2*pi-1.6)*u);exr=lambda V:(V-[0,y,0])*[1,1,0];W,iw=tr([0,.84,1.],[3,1]);V,F,_,q=m3(lambda u,w:f(u,w,.0055),np.linspace(0,1,29),W,exr);G=[(V,F,np.array([hx(x) for x in(CU,C3)])[np.array(iw)[q]])];V,F,_,_=m3(lambda u,w:f(u,w,-.0055),np.linspace(0,1,29),np.linspace(0,1,4),lambda V:-exr(V));G.append((V,F,hx(R2)));G.append((*tub([f(u,1.) for u in np.linspace(0,1,29)],.0068,6),C3));pon('CuelloG',*une(G),'cuero',{'spine01':1.},imp=JUSTO)
def panuelo(col):
    y,zc,L=medidas();z1=zc+L;G=[];fr=lambda q:max(0.,cos(q))
    def f(u,w,o=0.): q=2*pi*u;c=fr(q);d=.040+.120*c**2.2;r=.0985+.004*sin(q*7)*w+.016*sin(pi*min(1,w*1.6))+.052*w*c+o;return V3(sin(q)*r*(1-.10*c*w),y+.002-cos(q)*r*.98,z1+.052-.006*cos(q)-d*w)
    ex=lambda V:(V-[0,y,0])*[1,1,0]+[0,0,.02];W,iw=tr([0,.10,.84,.91,1.],[1,5,1,1]);V,F,_,q=m3(f,np.linspace(0,1,53),W,ex);G.append((V,F,np.array([hx(x) for x in(R2,RO,BL,RO)])[np.array(iw)[q]]));V,F,_,_=m3(lambda u,w:f(u,w,-.007),np.linspace(0,1,37),np.linspace(0,1,5),lambda V:-ex(V));G.append((V,F,hx(R2)));G.append((*tub([f(u,.0) for u in np.linspace(0,1,37)],.0085,7,cap=False),RO))
    for u,w in((0.,.26),(0.,.62),(.055,.44),(.945,.44),(.105,.24),(.895,.24),(.17,.50),(.83,.50),(.24,.35),(.76,.35)): g=lambda dx,dz,o,u=u,w=w:f(u+dx/.60,w-dz/.15,o);G.append(calca_(g,circulo_(.0088,9),BL,.0035,3))
    kn=V3(0,y+.118,z1+.040);G.append((*bola(kn,(.024,.018,.022),8,12),RO));pon('Panuelo',*une(G),'tela',{'spine01':1.},imp=JUSTO)
def brazos(col):
    y,zc,L=medidas()
    for s,n in LA:
        a,b,w,U=ejes(n);e=nor(b-a);d=nor(w-b);B1=base(d);Lf=np.linalg.norm(w-b)
        manga_(n,s,[.064,.070,.068,.063,.067,.075],[0,.80,.84,.96,1.],[CU,C3,C2,C3],fin=.16,dentro=R2,cae=.004,nu=31,pliegue=.030,np_=6)
        V,F,C=saguaro([b-e*.05,b+d*.02,b+d*Lf*.5,w+d*.01],.0430,8,14,-.0,.12);V=V;pon('AnteC.'+n,V,F,C,'piel',cerca(U,.035),imp=JUSTO);G=[]
        for t in(.30,.46):
            for i in range(4): q=2*pi*(i+.5*(t>.4))/4+.4;o=B1[:,0]*cos(q)+B1[:,1]*sin(q);G+=pincho(b+d*Lf*t+o*.0440,o,.018,3,.0020,i)
        pon('PinchosA.'+n,*une(G),'pelo',cerca(U[2:],.03),imp=JUSTO)
        DE=mano(n,.0142,lambda V,N:tono(N,S2,SO),'cuero',(.0300,.0235),h=.0028)
        # manopla acampanada con flecos y estrella
        G=[];cb=lambda u,t,o=0.:b+d*Lf*(.60+.44*t)+(B1[:,0]*cos(2*pi*u)+B1[:,1]*sin(2*pi*u))*(np.interp(t,[0,.55,1.],[.0680,.0500,.0400])+o);ex=lambda V:V-(b+d*((V-b)@d)[:,None]);W,iw=tr([0,.12,.24,.84,1.],[1,1,3,1]);V,F,_,q=m3(cb,np.linspace(0,1,25),W,ex);G.append((V,F,np.array([hx(x) for x in(C2,TU,SO,C2)])[np.array(iw)[q]]));V,F,_,_=m3(lambda u,t:cb(u,t*.6,-.005),np.linspace(0,1,25),[0,.5,1.],lambda V:-ex(V));G.append((V,F,hx(C2)));G.append((*tub([cb(u,0.,-.002) for u in np.linspace(0,1,25)],.0048,6,cap=False),C2))
        o=nor(V3(s*.55,.75,.2)-d*(V3(s*.55,.75,.2)@d));u0=np.arctan2(o@B1[:,1],o@B1[:,0])/(2*pi)
        for i in range(8): p=cb(u0,.06+.10*i,.001);q_=nor(o*.6+V3(0,0,-1)-d*(V3(0,0,-1)@d)*.6);G.append((*tub([p,p+q_*.026+o*.008,p+q_*(.052-.002*i)],[.0044,.0038,.0010],4),[SO,S2][i%2]))
        pon('Manopla.'+n,*une(G),'cuero',{U[3]:.75,'wrist.'+n:.25},imp=JUSTO);k3=DE[2][0];k2=DE[1][0];k5=DE[4][0];dd=nor(k3-w);kk=nor((k5-k2)-dd*((k5-k2)@dd));nn=nor(np.cross(dd,kk));nn=nn if nn@(DE[2][3]-DE[2][0])<0 else -nn;p=w*.52+k3*.48+nn*.0245;pon('EstrellaM.'+n,*une(lamina(estrella_(.0190,5,.48),p,np.stack([kk,dd,nn],1),.0028,TU,OC,.0014)),'metal','wrist.'+n,imp=JUSTO)
# ------------------------------------------------ cadera, faldones y piernas
def faldones(col):
    y,zc,L=medidas();z0=zc+L*.16;zk=hue('lowerleg01.L',0)[2];l_=z0-(zk-.105)
    for s,n in LA:
        def f(u,v,o=0.):
            q=(.50+.16*v)+(pi-.50-.16*v+.10*(1-v)-.05*v)*u;k=1+.0*v;w=.0100*sin(u*pi*7)*min(1,v*1.6);vu=.105*v+.020*sin(pi*min(1,v*1.2));r=1+0;e0=.010*(1-min(1,v*16));return V3(s*sin(q)*(.166-e0+vu+w+o),y+.004-cos(q)*(.140-e0+vu+w+o),z0-l_*v+.010*sin(u*pi)*v)
        us=[.03,.35,.68,.97];pa=['upperleg01.'+n]*3+['pelvis'];H=('cads',[cadena(f'gb{n}{i}_',pa[i],[f(u,v) for v in np.linspace(0,1,5)],r=.030,g=7,k=16,kf=.5,d=.86,c=60)[1] for i,u in enumerate(us)]);ex=lambda V:(V-[0,y,0])*[1,1,0];W,iw=tr([0,.88,.905,.955,1.],[8,1,1,1]);U,iu=tr([0,.055,.945,1.],[1,20,1]);V,F,p,q=m3(lambda u,v:f(u,v,.0055),U,W,ex);iu,iw=np.array(iu),np.array(iw);cc=lambda a,b:C3 if a!=1 or b in(1,3) else C2 if b==2 else CU;C=np.array([hx(cc(iu[a],iw[b])) for a,b in zip(p,q)]);G=[(V,F,C)];V,F,_,q=m3(lambda u,v:f(u,v,-.0075),U,np.linspace(0,1,12),lambda V:-ex(V));G.append((V,F,np.array([hx([RO,R2][int(x)%2 and 0]) for x in q])*.9))
        for e in(0,1.): G.append((*tub([f(e,v) for v in np.linspace(0,1,12)],.0072,6),C3))
        G.append((*tub([f(u,1.) for u in np.linspace(0,1,21)],.0072,6),C3));pon('Faldon.'+n,*une(G),'cuero',H,imp=JUSTO)
    G=[(*tub([V3(sin(q)*.163,y+.004-cos(q)*.137,z0+.002) for q in np.linspace(.50,2*pi-.50,33)],.0125,8,forma=lambda a:(.45,1.)),C2)]+[(*bola(V3(s*sin(2.7)*.166,y+.004-cos(2.7)*.140,z0+.002),(.0105,.0075,.0105),6,9),PL) for s in(1,-1)];pon('Trabilla',*une(G),'cuero',{'root':.5,'spine05':.5},imp=JUSTO)
def cadera(col):
    y,zc,L=medidas();z=zc+L*.045;HC={'root':.6,'spine05':.4};rx,ry=.160,.134;f=lambda q,h,o=0.:V3(sin(q)*(rx+o),y-cos(q)*(ry+o),z+h-.010*cos(q));ex=lambda V:(V-[0,y,0])*[1,1,0];W,iw=tr([0,.14,.86,1.],1);V,F,_,q=m3(lambda u,w:f(2*pi*u,.052*(w-.5),.004*sin(pi*w)),np.linspace(0,1,41),W,ex);G=[(V,F,np.array([hx(x) for x in(C3,'#5a2c18',C3)])[np.array(iw)[q]])];M=[];B=[]
    for s in(1,-1):   # canana: pelotas de tenis en vez de balas
        for i in range(4):
            q=s*(.36+.235*i);p=f(q,.004,.0215);o=nor(V3(sin(q),-cos(q),0));B.append((*bola(p,(.0205,)*3,9,14),'#d6f03c'));x=nor(np.cross(o,(0,0,1)));B.append((*tub([p+(o*cos(t)*.9+x*sin(t)*.7+V3(0,0,1)*.42*cos(2*t))/np.linalg.norm(o*cos(t)*.9+x*sin(t)*.7+V3(0,0,1)*.42*cos(2*t))*.0206 for t in np.linspace(-1.5,1.5,11)],.0017,4),BL))
            for h in(-.010,): G.append((*aro(p+[0,0,h],np.eye(3),.0215,.0058,18,6,forma=lambda a:(.6,1.3)),CU))
    pb=f(0,0,.010);M+=[torno(pb,[(0,-.004),(.036,-.004),(.040,0),(.036,.006),(.030,.0045),(0,.0060)],np.stack([V3(1,0,0),V3(0,0,.80),V3(0,-1,0)],1),22,cols=[ON,ON,OR,OC,OR,OR])]+lamina(estrella_(.0215,5,.46),pb-[0,.0085,0],FRONTAL,.0030,TU,OC,.0014);pon('Canana',*une(G),'cuero',HC,imp=JUSTO);pon('Pelotas',*une(B),'pelo',HC,imp=JUSTO);pon('Hebilla',*une(M),'metal',HC,imp=JUSTO)
    # cantimplora de fieltro, por fuera de la gabardina
    p=V3(-.190,y+.040,z+.010);c=p-[.055,0,.150];W=cadena('cant','pelvis',[p,(p+c)/2,c,c-[0,0,.07]],r=.055,g=8,k=14,kf=.6,d=.88,c=60);o=nor(V3(-1,-.22,0));B0=base(o);N0=np.stack([nor(np.cross((0,0,1),o)),V3(0,0,1),o],1);G=[torno(c,[(0,-.024),(.040,-.022),(.058,-.010),(.061,0),(.058,.010),(.040,.022),(0,.024)],B0,24,cols=[T2,T2,T2,PL,TU,TU,TU]),(*aro(c+o*.0205,B0,.034,.0034,24,5),OR),torno(c+[0,0,.058],[(.013,-.004),(.014,.014),(.018,.015),(.018,.028),(.010,.032),(0,.032)],None,12,cols=[P2,PL,P2,PL,PL,PL])]+lamina(estrella_(.0220,5,.48),c+o*.0235,N0,.0026,OR,OC,.0013)
    for sg in(1,-1): G.append((*tub(spl([p+[0,.012*sg,.02],c+N0[:,0]*sg*.036+[0,0,.066],c+N0[:,0]*sg*.0605+[0,0,.004]],9),.0052,6,forma=lambda q:(.6,1.3)),C2))
    pon('Cantimplora',*une(G),'cuero',W,imp=JUSTO)
def piernas(col):
    y,zc,L=medidas();pantalon(pal(A2,A2,AZ,A3,A3),[.064,.064,.054,.050],1.62,lambda V,N,C:mix(tono(N,A2,AZ),hx(A3),.5*ss(.15,.5,ruido(V,13,2))),'tela',.004,46,.055,n='Pantalon')
    for s,n in LA:
        h,k,t,U=ejesp(n);P=spl([h+[s*.004,0,-.035],h+(k-h)*.5+[s*.006,0,0],k+[s*.004,0,.0],k+(t-k)*.5+[s*.003,.006,0],k+(t-k)*.86+[s*.002,.004,0]],50)
        def f(q,v,o=0.): x_=np.clip(v,0,1)*49;i=min(48,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(v,[0,.25,.52,.80,1.],[.090,.084,.074,.080,.098])*(1+.030*sin(q*5+v*4)*v)+o;return V3(c[0]+s*cos(q)*r,c[1]+sin(q)*r,c[2])
        q0,q1=-2.45,.95;g=lambda u,v,o=0.:f(q0+(q1-q0)*u-.55*max(0,.12-v)/.12*0,v,o);ex=lambda V:(V-[P[25][0],P[25][1],0])*[1,1,0];U_,iu=tr([0,.07,.93,1.],[1,12,1]);W,iw=tr([0,.04,.93,.955,1.],[1,10,1,1]);V,F,p,q=m3(lambda u,v:g(u,v,.004),U_,W,ex);iu,iw=np.array(iu),np.array(iw);C=np.array([hx(Z2 if a!=1 or b!=1 else ZA) if b!=3 else hx(C3) for a,b in zip(iu[p],iw[q])]);G=[(V,F,C)];V,F,_,_=m3(lambda u,v:g(u,v,-.004),np.linspace(0,1,11),np.linspace(0,1,9),lambda V:-ex(V));G.append((V,F,hx('#5a2c18')));G+=[(*tub([g(e_,v) for v in np.linspace(0,1,12)],.0058,6),C3) for e_ in(0,1)]+[(*tub([g(u,1.) for u in np.linspace(0,1,15)],.0058,6),C3)];M=[]
        for i in range(15): v=.07+.060*i;p=f(.40,v,.007);o=nor(V3(s*cos(.40),sin(.40),0));G.append((*tub([p,p+o*.030-[0,0,.018],p+o*.036-[0,0,.052+.008*(i%2)]],[.0056,.0048,.0012],4),[C3,ZA][i%2]))
        for v in(.16,.36,.60,.80): p=f(-.12,v,.0075);o=nor(V3(s*cos(.12),-sin(.12),0));M+=[torno(p,[(0,-.002),(.0150,-.001),(.0140,.0035),(.0070,.0050),(0,.0055)],base(o),12,cols=[P2,P2,PL,PL,PL]),(*bola(p+o*.0050,(.0058,.0058,.0038),5,8,base(o)),TU)]
        pon('Zahones.'+n,*une(G),'cuero',cerca(U,.05),imp=JUSTO)
        f0=hue('foot.'+n,0)
        def bc(V,N,C): C=tono(N,'#5a1c1c','#a83a2c');pt=V[:,1]<f0[1]-.150;C[pt]=tono(N,ON,OR)[pt];z_=V[:,2];q=np.arctan2(V[:,1]-f0[1],V[:,0]-f0[0]);C[(np.abs(z_-(f0[2]+.055))<.007)&(V[:,1]>f0[1]-.09)]=hx(OR);return C
        bota(n,s,pal('#5a1c1c','#7a2620','#a83a2c'),cana=.13,radio=(.062,.050),pie=(.050,.106,.046),punta=1.12,suela=('#2a1410','#7a4a2a'),fc=bc,alza=.010)
        p=f0*[1,1,0]+[0,.062,.060];M+=[(*tub(spl([p+[-.050,-.075,.004],p+[-.046,-.02,0],p+[0,.018,0],p+[.046,-.02,0],p+[.050,-.075,.004]],15),.0052,6),PL),(*tub([p+[0,.018,0],p+[0,.044,.006]],.0048,6),PL)]+lamina(estrella_(.0235,8,.45),p+[0,.056,.006],np.stack([V3(0,1,0),V3(0,0,1),V3(1,0,0)],1),.0026,OR,OC,.0010);pon('Espuelas.'+n,*une(M[8:]),'metal','foot.'+n,imp=JUSTO);pon('ConchasZ.'+n,*une(M[:8]),'metal',cerca(U,.05),imp=JUSTO)
def guitarra(col):
    y,zc,L=medidas();HS={'spine02':.8,'spine03':.2};c=V3(.015,y+.175,zc+L*.36);R=np.stack([V3(-1,0,0),V3(0,0,1),V3(0,1,0)],1)@rot(-5,0,-36);X=lambda a,b,o=0.:c+R[:,0]*a+R[:,1]*b+R[:,2]*o
    T=-.005-.145*np.cos(np.linspace(0,pi,27));from scipy.interpolate import PchipInterpolator as PI_;w=lambda b,W=PI_([-.150,-.146,-.130,-.085,-.030,.022,.062,.098,.124,.137,.140],[0.,.036,.074,.104,.096,.066,.064,.076,.058,.024,0.]):float(W(b));Us,IU=tr([-1,-.93,-.74,-.45,.45,.74,.93,1],1,.001);G=[];ex=lambda V:np.tile(R[:,2],(len(V),1));V=np.array([X(u*w(b),b,.034-.003*abs(u)**6) for b in T for u in Us]);nu=len(Us);F=[(i*nu+j,i*nu+j+1,(i+1)*nu+j+1,(i+1)*nu+j) for i in range(26) for j in range(nu-1)];F=F if (nrm(V,F)@R[:,2]).mean()>0 else [q[::-1] for q in F];cs=np.array([hx(x) for x in(CR,'#a83a1c','#e8842c','#ffc45a','#e8842c','#a83a1c',CR)])[IU];G.append((V,F,np.tile(cs,(27,1))));V=np.array([X(sg*w(b),b,o) for sg in(1,-1) for b in T for o in(.034,-.030)]);F=[(k*54+2*i,k*54+2*i+1,k*54+2*i+3,k*54+2*i+2) for k in(0,1) for i in range(26)];N=nrm(V,F);F=[f if N[f[0]]@(V[f[0]]-X(0,V[f[0]]@R[:,1]*0+0))>0 else f[::-1] for f in F];G.append((V,F,hx('#7a3418')))
    G+=[torno(X(0,.030,.0345),[(.0,.001),(.0300,.001)],R,20,cols=[NE,NE]),(*aro(X(0,.030,.036),R,.0330,.0038,24,5),TU),(*aro(X(0,.030,.036),R,.0410,.0024,24,5),OR)];pl=lambda a0,a1,b0,b1,o0,o1,co:(np.array([X(a,b,o) for o in(o0,o1) for a,b in((a0,b0),(a1,b0),(a1,b1),(a0,b1))]),[(4,5,6,7),(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],co);G+=[pl(-.030,.030,-.080,-.066,.033,.043,NE),pl(-.0155,.0155,.060,.360,.028,.046,'#4a2218')]+[pl(-.0157,.0157,b,b+.0035,.046,.0472,PL) for b in np.linspace(.090,.335,9)]+lamina([(-.018,.355),(-.030,.385),(-.026,.440),(0,.452),(.026,.440),(.030,.385),(.018,.355)],c,R,.012,'#a83a1c','#5a1c10',.003)
    for sg in(1,-1):
        for i in range(3): p=X(sg*.030,.383+.022*i,.0);G+=[(*tub([p,p+R[:,0]*sg*.018],.0032,5),PL),(*bola(p+R[:,0]*sg*.021,(.0075,.0055,.0075),5,8,R),OR)]
    for a in(-.0090,-.003,.003,.0090): G.append((*tub([X(a,-.073,.0445),X(a,.365,.0495)],.0010,3),BL))
    pon('Guitarra',*une(G),'cuero',HS,imp=JUSTO);pon('FlorG',*une(flor(X(.052,-.092,.036),R[:,2],.028)),'pelo',HS,imp=JUSTO)
    LZ=[X(.020,.300,.0),V3(-.120,y+.090,zc+L*1.06),V3(-.135,y+.010,zc+L*1.18),SUP(-.128,1.02,.026),SUP(-.080,.74,.034),SUP(0,.52,.024),SUP(.085,.34,.036),RAD(1.05,zc+L*.26,.036),RAD(1.7,zc+L*.20,.036),RAD(2.4,zc+L*.14,.05),X(-.050,-.135,.0)];S=spl(LZ,48);G=[(*tub(S,.0120,8,forma=lambda q:(.38,1.2)),R2)];pon('Correa',*une(G),'cuero',cerca(TR,.05),imp=JUSTO)
PARTES=[cara,sombrero,mochuelo,cuelloC,torso,panuelo,brazos,faldones,cadera,piernas,guitarra]
