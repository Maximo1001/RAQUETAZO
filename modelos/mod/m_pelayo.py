from kit import *
import lib
# Pelayo, socorrista de guardia, desde cero: pelicano veterano de pecho de barril. El buche va lleno de pelotas (caben catorce), sombrero de paja de vigia,
# banador antiguo a rayas, salvavidas de corcho a la espalda, prismaticos, silbato, crema en el pico y las banderas verde y roja siempre a mano.
KC=1.36;SUBE=.092
BASE=dict(g='m',piel='#f6f2fa',piel2='#b8b2cc',mus=.55,peso=.40,pier=.15,hom=.55,cint=.0,H=.300,mano=.65,carisma=dict(cab=KC,baja=.0,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.16,pierna=1.,pie=1.3))
TOPE=92000
TRIS=dict(cenidoCuello=1500,Cabeza=5200,Torso=2600,Brazo=1100,Mano=1300,Pelvis=600,PiernaB=900)
PA,PB='#b9b4d0','#fffdf8';G1,G2='#d6d2e6','#8f8ab0';NE,N2='#1e1c34','#3a3860';AM,A2,A3='#ffcb46','#e08a22','#ffe79a';NA,N3='#ff8a3c','#c4501e';CO,C2,C3='#f4705c','#c03c40','#ffa890';RO,R2,R3='#e23c38','#9a1e2c','#ff7a68';CR,CS='#fff4dc','#dcc8a4';AZ,Z2,Z3='#2f6fd0','#1c3f8c','#7cc0ff';PJ,P2,P3='#ecc878','#b98a40','#fbe6a8';PE='#d8f03a';OR,ON='#f6c23e','#a66e1c';TU='#2cc0b4'
GESTOS=lambda:dict(man=E(0,-.045,.128),par=E(0,-.06,.18))
def plum(p,d,N,l,w,c,c2=None,pt=None,curva=.12,m=6): return hoja_(p,d,N,l,w,c,c2,curva,True,m,pt)
# ------------------------------------------------ cabeza
def ang_(t): return .30+.16*t      # caida del pico
def eje(t,L=.232): return E(0,-.074-L*t*cos(.30+.10*t),.146-L*t*sin(.30+.10*t))
BOL=[(.10,-.012,.0),(.20,.016,.004),(.31,-.014,.002),(.42,.013,.003),(.53,-.010,.001),(.64,.008,.0)]
def cara(col):
    global VH;CFG['O']=CFG['O']+[0,-.026,SUBE];cabk(KC);O=CFG['O'];VH=v=Vol(E(-.125,-.150,.015),E(.125,.130,.290),.0030)
    v.mas(v.ell(E(0,.018,.186),(.080,.088,.078)));v.mas(v.ell(E(0,.012,.110),(.060,.066,.060)),.050);v.mas(v.ell(E(0,-.056,.150),(.050,.046,.040)),.030)
    for s in(1,-1): v.mas(v.ell(E(s*.050,-.030,.140),(.034,.042,.038)),.028);v.mas(v.tubo([E(s*.018,-.072,.222),E(s*.050,-.062,.228),E(s*.078,-.024,.216)],[.010,.0145,.010]),.022)
    V,F=v.malla();N=nrm(V,F);q=V-O;x,y,z=q.T;C=tono(N,PA,PB);C=mix(C,tono(N,'#e0a066','#ffd8a0'),np.exp(-(((np.abs(x)-.056)/.030)**4+((z-.172)/.034)**4+((y+.05)/.05)**4))*.95);pon('Cabeza',V,F,C,'piel','head')
    ojos_dib(v,[(E(s*.0560,-.0560,.1780),(s*.62,-.78,.10),s) for s in(1,-1)],.0385,.262,lambda V,N:tono(N,'#e0a066','#ffd8a0'),caja=(1.08,.98),ojo=('#123a7a','#2f86e0','#a8e8ff'),blanco='#fffdf6',ab=.76,baja=.70,inc=-.012,R=.082,pest=.3,sinceja=1,parpado='#e07a4a',tinta='#1a1830',linea='#b0683a',pliegue='#c07a48')
    # cejas de pluma blanca y gris, despeinadas
    G=[]
    for s in(1,-1):
        for i,(x,z,a) in enumerate(((.022,.222,.10),(.036,.228,.30),(.052,.230,.52),(.067,.226,.80))): p=corte(v,E(s*x,-.16,z),E(s*x,.02,z));p=p if p is not None else E(s*x,-.06,z);G+=plum(p+[0,-.001,0],V3(s*(.75+.2*i),-.10+.30*i,.42-.16*i),(0,-1,.35),.040,.0115,['#6a6690',G2][i%2],NE,None,.10,5)
    pon('Cejas',*une(G),'pelo','head',imp=JUSTO)
    # pico de arriba: teja larga con lomo, canto y gancho
    n=22;T=np.linspace(0,1,n);w=lambda t:np.interp(t,[0,.12,.45,.82,.94,1.],[.040,.036,.029,.027,.022,.008]);h=lambda t:np.interp(t,[0,.15,.5,.9,1.],[.026,.018,.0115,.0110,.006])
    def pf(u,t,o=0.):   # u -1..1 a lo ancho
        c=eje(t);up=V3(0,-sin(.30+.2*t),cos(.30+.2*t));k=abs(u);return c+V3(u*(w(t)+o),0,0)+up*(h(t)*(1-k**1.7)+o*(1-k)+.004+.010*np.exp(-(u/.22)**2)*(1-.5*t))
    U=[-1,-.90,-.88,-.42,-.40,-.13,-.11,.11,.13,.40,.42,.88,.90,1];cu=[NA,NA,AM,AM,A3,A3,NA,NA,A3,A3,AM,AM,NA,NA];G=[]
    V=np.array([pf(u,t) for t in T for u in U]);nu=len(U);F=[(i*nu+j,i*nu+j+1,(i+1)*nu+j+1,(i+1)*nu+j) for i in range(n-1) for j in range(nu-1)];F=F if nrm(V,F)[:,2].mean()>0 else [q[::-1] for q in F];C=np.tile(np.array([hx(c) for c in cu]),(n,1));G.append((V,F,C));Vb=np.array([pf(u,t)*0+eje(t)+V3(u*w(t),0,.0015) for t in T for u in(-1,0,1)]);Fb=[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(n-1) for j in(0,1)];Fb=Fb if nrm(Vb,Fb)[:,2].mean()<0 else [q[::-1] for q in Fb];G.append((Vb,Fb,hx(C2)))
    for s in(1,-1): G.append((*tub([pf(s,t) for t in T],lambda t:.0036*(1-.4*t),6),N3))
    p=eje(.965);G.append((*tub(spl([eje(.90)+[0,0,.010],p+[0,-.012,.008],p+[0,-.022,-.010],p+[0,-.014,-.030]],10),lambda t:.0150*(1-t)**.6+.001,9,up=(1,0,0)),RO))
    for s in(1,-1): c=eje(.10);G.append((*tub([pf(s*.55,.10,.001),pf(s*.52,.17,.001)],[.0030,.0012],6),N3))
    pon('Pico',*une(G),'coraza','head',imp=JUSTO)
    # crema solar en el lomo del pico
    G=[]
    for t0,t1 in((.30,.42),(.46,.52)):
        f=lambda u,t:pf((2*u-1)*(.80-.10*sin(t*60)),t0+(t1-t0)*t+.012*sin(u*9),.0022);V,F,_,_=m3(f,np.linspace(0,1,13),np.linspace(0,1,4),lambda V:np.tile([0,-.3,1.],(len(V),1)));G.append((V,F,hx('#ffffff')))
    pon('Crema',*une(G),'tela','head',imp=JUSTO)
    # buche lleno: bolsa de costillas con los bultos de las pelotas
    dp=lambda t:np.interp(t,[0,.10,.30,.55,.80,.95,1.],[.060,.092,.108,.096,.060,.020,.006])
    def bf(q,t,o=0.):   # q 0..pi de lado a lado por abajo
        c=eje(t)-V3(0,0,.020);x,zz=cos(q)*(w(t)*1.02+.020*sin(pi*min(1,t*1.1))*sin(q)),-abs(sin(q))**.82*dp(t);p=c+V3(x,0,zz);k=0
        for a,b,_ in BOL: k+=np.exp(-(((t-a)/.055)**2+((cos(q)*w(t)-b*1.6)/.020)**2+((zz+.046+.02*sin(a*40))/.026)**2))
        n_=nor(V3(cos(q),0,-sin(q)-.02));return p+n_*(.0085*k+o)
    qs,iq=tr([0,.045,.20,.225,.38,.405,.485,.515,.595,.62,.775,.80,.955,1.],[1,2,1,2,1,1,1,1,1,2,1,2,1],.001);W=np.linspace(0,1,25);V,F,p_,q_=m3(lambda u,t:bf(pi*u,t),qs,W,lambda V:V-np.array([eje(t)-V3(0,0,.04) for t in np.repeat(W,len(qs))]));C=np.array([hx([CO,C3][i%2] if 0<i<12 else NA) for i in iq])[p_];pon('Buche',V,F,C,'piel','head',gesto=('man',.55),imp=JUSTO)
    G=[]
    for s in(1,-1): G.append((*tub([bf(0 if s>0 else pi,t)+[0,0,.001] for t in np.linspace(0,1,18)],lambda t:.0056*(1-.45*t),7),N3))
    pon('BordeB',*une(G),'coraza','head',gesto=('man',.55),imp=JUSTO);G=[]
    for k,(a,b,_) in enumerate(BOL+[(.15,-.034,0),(.27,.034,0),(.38,-.030,0)]):
        c=eje(a)+V3(b*1.25,0,-.0165);r=.0195;G.append((*bola(c,(r,r,r),9,14),PE));q=np.linspace(0,2*pi,25);S=nor(np.stack([np.cos(q)*.8,np.sin(q)*.8,.6*np.cos(2*q)],1))*r*1.01;G.append((*tub(S@rot(40*k,25*k,70*k).T+c,.0014,4,cap=False),'#ffffff'))
    pon('PelotasB',*une(G),'tela','head',gesto=('man',.42),imp=JUSTO)
    # copete alborotado
    G=[]
    for i,(x,a,l) in enumerate(((0,0,.110),(-.018,-.35,.095),(.018,.35,.095),(-.034,-.75,.075),(.034,.75,.075))): G+=plum(E(x,.086-.10*abs(x),.190-.012*(i>2)),V3(a,1,.10-.25*(i>2)),(0,.1,1),l,.0135,PB,G1,G2 if i%2 else NE,.35,7)
    pon('Copete',*une(G),'pelo','head',imp=JUSTO)
def sombrero(col):
    c=E(0,.022,.242);R=rot(-15,4,0);T=lambda x,y,z:c+R@V3(x,y,z);o=R[:,2];G=[]
    ala=lambda u,v,z=0.:(lambda q,r:T(sin(q)*r,-cos(q)*r*1.04,.004-.026*max(0,(r-.082)/.09)**1.6+.007*sin(q*3+1)*v+z))(2*pi*u,.080+.098*v)
    tej=lambda i,j:[PJ,P3,PJ,P2][(i+2*(j%2)+ (j//2))%4];G.append(mosaico(lambda u,v:ala(u,v,.0035),64,9,tej,o));G.append(mosaico(lambda u,v:ala(u,v,-.0035),48,6,lambda i,j:[P2,'#a0722e'][(i+j)%2],-o));G.append((*tub([ala(u,1.) for u in np.linspace(0,1,65)],.0062,7,cap=False),P2))
    H=[(.083,.0),(.082,.026),(.079,.044),(.070,.062),(.052,.074),(.028,.079),(.001,.080)];cz=np.array(H);cp=lambda u,v:(lambda q,k:(lambda i:T(*(lambda rr,hh:(sin(q)*rr,-cos(q)*rr*1.06,hh-.012*np.exp(-(rr*sin(q)/.022)**2)*(rr<.06)*(1-rr/.06)))(np.interp(k,range(7),cz[:,0]),np.interp(k,range(7),cz[:,1]))))(0))(2*pi*u,6*v)
    V,F,C=mosaico(cp,48,12,lambda i,j:[PJ,P3,PJ,P2][(i+2*(j%2)+(j//2))%4],o);ce=T(0,0,.02);F=[f if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(V[list(f)].mean(0)-ce)>=0 else f[::-1] for f in F];G.append((V,F,C));pon('Paja',*une(G),'tela','head',imp=JUSTO);G=[]
    W,iw=tr([0,.18,.82,1.],1);V,F,_,q=m3(lambda u,w:T(sin(2*pi*u)*(.0855+.002*sin(pi*w)),-cos(2*pi*u)*(.0895+.002*sin(pi*w)),.004+.028*w),np.linspace(0,1,45),W,lambda V:V-T(0,0,.015));G.append((V,F,np.array([hx(x) for x in(CR,RO,CR)])[np.array(iw)[q]]));pon('CintaP',*une(G),'tela','head',imp=JUSTO)
    p=T(0,-.095,.019);RR=np.stack([R[:,0],R[:,2],-R[:,1]],1);G=[(*aro(p,RR,.0165,.0058,24,8),RO)]+[(*tub([p+(RR[:,0]*cos(a)+RR[:,1]*sin(a))*.0165+(RR[:,0]*cos(a+.24*e)+RR[:,1]*sin(a+.24*e)-RR[:,0]*cos(a)-RR[:,1]*sin(a))*.0165 for e in(-1,0,1)],.0063,8),'#ffffff') for a in(.785,2.356,3.927,5.498)]+[(*bola(p,(.0070,.0030,.0070),6,10),OR)];pon('Insignia',*une(G),'coraza','head',imp=JUSTO)
    # gafas de sol de espejo sobre la copa
    G=[];L=[]
    for s in(1,-1):
        d=T(s*.030,-.076,.060);n_=nor(R@V3(s*.25,-1,.62));RR=base(n_);L.append((*bola(d,(.0245,.0195,.0050),8,20,np.stack([nor(np.cross((0,0,1),n_)),nor(np.cross(n_,np.cross((0,0,1),n_))),n_],1)),AZ));X=np.stack([nor(np.cross((0,0,1),n_)),nor(np.cross(n_,np.cross((0,0,1),n_))),n_],1);G.append((*tub([d+X[:,0]*cos(a)*.0250+X[:,1]*sin(a)*.0200 for a in np.linspace(0,2*pi,25)],.0036,6,cap=False),NE));L.append((*tub([d+X[:,0]*-.010+X[:,1]*.006+n_*.0052,d+X[:,0]*.002+X[:,1]*.010+n_*.0046],.0022,5),'#ffffff'));G.append((*tub([d+X[:,0]*s*.024,T(s*.074,-.030,.050),T(s*.082,.010,.040)],.0030,5),NE))
    G.append((*tub([T(-.008,-.084,.064),T(0,-.086,.068),T(.008,-.084,.064)],.0034,6),NE));pon('GafasP',*une(G),'coraza','head',imp=JUSTO);pon('GafasE',*une(L),'metal','head',imp=JUSTO)
    q=[E(.080,.010,.240),E(.084,.0,.150),E(.066,-.014,.080),E(.030,-.030,.040)];pon('Barbo',*une([(*tub(spl(q+[a*[-1,1,1] for a in q[::-1]],30),.0030,5),R2),(*bola(E(0,-.034,.036),(.0075,)*3,6,9),OR)]),'cuero','head',imp=JUSTO)
# ------------------------------------------------ cuello y tronco
SEC=((1.02,.140,.094,.004,.075),(.80,.192,.142,-.020,.100),(.54,.200,.160,-.030,.105),(.26,.186,.150,-.022,.095),(.02,.158,.124,-.004,.090))
def torso(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;O=CFG['O'];v=Vol((-.29,y-.25,zc-.13),(.29,y+.21,z1+.12),.0050)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.060)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.05,y+.002,z1+.004),a+[-s*.026,0,.002]],[.056,.056]),.050)
    SUP,RAD=medidas_v(v,y,zc,L);V,F=v.malla();N=nrm(V,F);C=tono(N,PA,PB);b_=V[:,2]<zc+.030;C[b_]=tono(N,R2,RO)[b_];pon('Torso',V,F,C,'pelo',cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05));H=cerca(TR,.05)
    p0=hue('neck01',0);P=spl([V3(0,p0[1]+.012,z1-.05),V3(0,p0[1]+.016,z1+.05),V3(0,O[1]*.5+p0[1]*.5+.026,(z1+O[2]+.12)/2),O+V3(0,.022,.110)],16);v2=Vol(np.min(P,0)-.15,np.max(P,0)+.13,.0044);v2.mas(v2.tubo(P,np.interp(np.linspace(0,1,16),[0,.3,.65,1],[.092,.074,.064,.072])));V,F=v2.malla();N=nrm(V,F);C=tono(N,PA,PB);C=mix(C,tono(N,'#c8a070','#ffe2b0'),ss(p0[1]+.02,p0[1]+.09,V[:,1])*.75);pon('cenidoCuello',V,F,C,'piel','neck01')
    # gorguera de plumas en dos vueltas
    G=[]
    for j,(n,r,z,l,w_) in enumerate(((17,.090,z1+.012,.120,.030),(15,.078,z1+.052,.105,.028))):
        for i in range(n): a=2*pi*(i+.5*(j%2))/n;o=V3(sin(a),-cos(a),0);G+=plum(V3(0,y+.004,z)+o*r,o*.72+V3(0,0,-1),o+V3(0,0,.45),l*(1+.25*max(0,cos(a))),w_,[PB,'#f2eefa'][i%2],G1,None,.10,6)
    pon('Gorguera',*une(G),'pelo',{'spine01':1.},imp=JUSTO)
    # banador a rayas: filas nitidas alrededor del tronco
    e_=.0068;ti=lambda q:.70+.06*max(0,cos(q))+.02*max(0,-cos(q));f=lambda u,w,o=0.:(lambda q:RAD(q,zc+L*(-.05+(ti(q)+.05)*w),.0085+.0025*sin(pi*((w*9)%1.))+o))(2*pi*u);ed=[k/9 for k in range(10)];W,iw=tr(ed,[2]*9,.0010);V,F,_,q=m3(f,np.linspace(0,1,57),W,fuera_((0,y,0)));G=[(V,F,np.array([hx([RO,CR][k%2]) for k in range(9)])[np.array(iw)[q]])];G.append((*tub([f(u,1.,.001) for u in np.linspace(0,1,57)],.0068,7,cap=False),Z2))
    for s,n in LA:
        a=hue('upperarm01.'+n,0);S=spl([f(s*.092%1.,1.),SUP(s*.104,.88,.0120),SUP(s*.108,.98,.0140),V3(s*.112,y-.030,z1+.074),V3(s*.112,y+.034,z1+.072),SUP(s*.108,.98,.0140,True),SUP(s*.104,.88,.0120,True),f((s*.405)%1.,1.)],26);G.append((*tub(S,.0225,10,up=(1,0,0),forma=lambda q:(.30,1.05)),RO));G+=[(*tub(S+[s*k,0,.0025],.0036,5),Z2) for k in(.0235,-.0235)]
    pon('Banador',*une(G),'tela',cerca(TR+['clavicle.L','clavicle.R'],.05),imp=JUSTO)
    # insignia del pecho: olas
    p=SUP(.0,.40,.0150)
def equipo(col):
    y,zc,L=medidas();z1=zc+L;HS={'spine02':.75,'spine03':.25};H={'spine02':.6,'spine01':.4}
    # prismaticos
    c=SUP(.0,.52,.050)+[0,-.012,0];G=[];K=[];R=np.stack([V3(1,0,0),V3(0,.22,-1),V3(0,-1,-.22)],1);R=np.stack([nor(R[:,k]) for k in range(3)],1)
    for s in(1,-1): p=c+R[:,0]*s*.031;ax=R[:,1];G+=[torno(p,[(.0,-.044),(.0200,-.044),(.0215,-.036),(.0190,-.030),(.0190,-.004),(.0240,.006),(.0275,.036),(.0290,.044),(.0250,.046),(0,.040)],base(ax),18,cols=[N2,N2,NE,NE,NE,N2,N2,OR,NE,Z3])];K.append((*bola(p+ax*.043,(.0240,.0240,.006),6,16,base(ax)),Z3))
    G+=[torno(c-R[:,1]*.010,[(0,-.020),(.0100,-.018),(.0100,.018),(0,.020)],base(R[:,1]),12,cols=[ON,OR,OR,ON]),(*tub([c-R[:,0]*.022+R[:,1]*.016,c+R[:,0]*.022+R[:,1]*.016],.0070,7),N2)];pon('Prismaticos',*une(G),'coraza',H,imp=JUSTO);pon('Lentes',*une(K),'metal',H,imp=JUSTO)
    G=[(*tub(spl([c+R[:,0]*s*.034-R[:,1]*.020,SUP(s*.062,.74,.024),SUP(s*.080,.93,.024),V3(s*.082,y+.010,z1+.066),V3(s*.050,y+.088,z1+.060)],18),.0072,6,forma=lambda q:(1.2,.5)),'#6a3a22') for s in(1,-1)]
    # silbato con cordon trenzado
    q=[V3(-.060,y-.066,z1+.050),SUP(-.100,.90,.026),SUP(-.122,.70,.030),SUP(-.112,.56,.040)];S=spl(q,28)
    for ph in(0,pi): t=np.linspace(0,1,28);G.append((*tub(S+np.stack([np.cos(t*38+ph)*.0030,0*t,np.sin(t*38+ph)*.0030],1),.0030,5),[AZ,'#ffffff'][ph>1]))
    p=S[-1]-[0,.002,.016];G.append((*aro(S[-1],FRONTAL,.0060,.0018,12,5),OR));pon('Cordones',*une(G),'cuero',cerca(TR,.05),imp=JUSTO);pon('Silbato',*une([(*tub([p+[-.014,0,0],p+[.014,0,0]],.0150,14),OR),(*tub([p+[.012,-.002,.0085],p+[.038,-.006,.0085]],[.0068,.0060],8),OR),(*bola(p+[0,-.0125,.006],(.0055,.004,.0055),6,9),NE)]),'metal',H,imp=JUSTO)
    # salvavidas de corcho a la espalda
    c=V3(0,y+.205,zc+L*.66);R=TRASERO@rot(-5,0,12);r,g=.235,.052;G=[];K=[];n=64;U,iu=tr([k/8 for k in range(9)],[8]*8,.0006);V=[];C=[];m=12
    for u,i in zip(U,iu):
        a=2*pi*u;d=R[:,0]*cos(a)+R[:,1]*sin(a)
        for q in np.linspace(0,2*pi,m,endpoint=False): V.append(c+d*(r+g*cos(q))+R[:,2]*g*.72*sin(q));C.append(hx([NA,CR][i%2]))
    V=np.array(V);k_=len(U);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(k_-1) for j in range(m)];ce=np.repeat(np.array([c+(R[:,0]*cos(2*pi*u)+R[:,1]*sin(2*pi*u))*r for u in U]),m,0);F=F if (nrm(V,F)*(V-ce)).sum(1).mean()>0 else [q[::-1] for q in F];G.append((V,F,np.array(C)))
    for i in range(4):
        a=pi/2*i+pi/8*1.;d=lambda a:R[:,0]*cos(a)+R[:,1]*sin(a);t=nor(np.cross(R[:,2],d(a)));G.append((*tub([c+d(a)*(r+(g+.004)*cos(q))+R[:,2]*(g*.72+.004)*sin(q) for q in np.linspace(0,2*pi,17)],.0135,7,cap=False,up=tuple(t),forma=lambda q:(1.,.35)),R2));K.append(rollo([c+d(a+pi/2*u)*(r+g+.004+.014*sin(pi*u))+R[:,2]*.004 for u in np.linspace(0,1,9)],.0085,P2,7,14))
    for i,a in enumerate(np.linspace(-.62,.62,9)+pi/2): K.append((plano_(c,R,0,0,0,0,CR)[0]*0+np.array([c+(R[:,0]*cos(a+da)+R[:,1]*sin(a+da))*(r+dr)+R[:,2]*(g*.72+.0025) for da,dr in((-.045,-.018),(.045,-.018),(.045,.018),(-.045,.018))]),[(0,1,2,3)] if np.cross(-R[:,0]*sin(a)+R[:,1]*cos(a),R[:,0]*cos(a)+R[:,1]*sin(a))@R[:,2]>0 else [(3,2,1,0)],np.tile(hx(Z2),(4,1)))) if i%4!=2 else None
    pon('Salvavidas',*une(G),'coraza',HS,imp=JUSTO);pon('Cabos',*une(K),'cuero',HS,imp=JUSTO);S=spl([c+R@V3(-.12,.18,.0),V3(.118,y+.060,z1+.080),V3(.122,y-.030,z1+.080),SUP(.112,.84,.032),SUP(.062,.64,.030),SUP(-.020,.42,.036),SUP(-.090,.24,.030),RAD(-1.35,zc+L*.18,.030),c+R@V3(.12,-.18,.0)],50);G=[]
    for ph in(0,2.1,4.2): t=np.linspace(0,1,50);T=nor(np.gradient(S,axis=0));B=np.array([base(d)[:,:2] for d in T]);G.append((*tub(S+B[:,:,0]*(np.cos(t*60+ph)*.0052)[:,None]+B[:,:,1]*(np.sin(t*60+ph)*.0052)[:,None],.0064,5),[CS,CR,P2][int(ph//2)]))
    pon('Soga',*une(G),'cuero',cerca(TR+['clavicle.L'],.05),imp=JUSTO)
    # banderas verde y roja en su tubo
    p=V3(-.160,y+.235,zc+L*.40);d=nor(V3(-.34,.10,1));G=[(*tub([p-d*.13,p+d*.12],.0300,12),Z2)]+[(*aro(p+d*h,base(d),.0310,.0050,18,6),OR) for h in(-.12,0.,.12)];
    for i,(dx,co,cd) in enumerate(((-.012,'#3cc46a','#1f8a48'),(.012,RO,R2))):
        a=p+V3(dx,0,0)+d*.08;dd=nor(d+V3(.16*(i*2-1),.05,0));b=a+dd*(.42+.05*i);G+=[(*tub([a,b],.0068,7),P2),(*bola(b,(.0115,)*3,7,10),OR)];sg=-1 if i==0 else -1;cinta_('Bandera%d'%i,'bd%d'%i,'spine02',lambda u,v,b=b,dd=dd:b-dd*(.015+.150*u)+V3(-.24*v,.03*sin(v*5+i)+.05*v,-.05*v-.02*sin(v*6)),[0,.12,.88,1.],[cd,co,co,cd] if 0 else [cd,co,cd],V3(0,1,.0),4,5,k=8,g=2)
    pon('Tubo',*une(G),'coraza',HS,imp=JUSTO)
def plano_(c,R,x0,x1,y0,y1,co,z=0.): return np.array([c+R@V3(a,b,z) for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]),[(0,1,2,3)],np.tile(hx(co),(4,1))
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);e=nor(b-a);d=nor(w-b);miembro('Brazo.'+n,[a+[-s*.034,.002,.006],a+[-s*.004,0,.002],a+(b-a)*.42,a+(b-a)*.75,b,b+(w-b)*.35,w],[.056,.064,.060,.052,.046,.046,.034],lambda V,N,t:tono(N,PA,PB),'pelo',U,.05,h=.0044);G=[];K=[];at=nor(V3(0,1,-.55))
        # alas: coberteras cortas y remeras largas con punta negra
        for i in range(9): t=i/8;p=a+(b-a)*(.10+.88*t);G+=plum(p+at*.040,at*.75+e*.55+V3(0,0,-.35),V3(s*.7,.2,.6),.150-.010*i,.030,PB,G1,None,.10)
        for i in range(9): t=i/8;p=a+(b-a)*(.12+.86*t)+V3(s*.02,0,.03);G+=plum(p+at*.026,at*.8+e*.6,V3(s*.75,.1,.65),.085,.026,'#f2eefa',G1,None,.10,5)
        for i in range(10): t=i/9;p=b+(w-b)*(.02+.90*t);K+=plum(p+at*.030,at*(.95-.30*t)+d*(.35+.55*t)+V3(0,0,-.2),V3(s*.7,.2,.6),.150+.050*t,.0285,[PB,'#f2eefa'][i%2],G1,NE,.12,7)
        for i in range(8): t=i/7;p=b+(w-b)*(.05+.80*t);K+=plum(p+at*.018+V3(s*.01,0,.02),at*.8+d*.6,V3(s*.75,.1,.65),.080,.023,PB,G1,None,.10,5)
        Bz=base(e);By=base(d)
        for j,(tt,rr) in enumerate(((.04,.064),(.32,.061),(.60,.053),(.84,.047))):
            for i in range(11): q=2*pi*(i+.5*(j%2))/11;o=Bz[:,0]*cos(q)+Bz[:,1]*sin(q);G+=plum(a+(b-a)*tt+o*rr*.94,e+o*.30,o-e*.25,.098,.0235,[PB,'#f2eefa'][(i+j)%2],G1,None,.10,5)
        for j,(tt,rr) in enumerate(((.10,.045),(.34,.043),(.58,.038))):
            for i in range(9): q=2*pi*(i+.5*(j%2))/9;o=By[:,0]*cos(q)+By[:,1]*sin(q);K+=plum(b+(w-b)*tt+o*rr*.94,d+o*.26,o-d*.25,.088,.0220,[PB,'#f2eefa'][(i+j)%2],G1,None,.10,5)
        pon('AlaA.'+n,*une(G),'pelo',cerca(U[:3],.04),imp=JUSTO);pon('AlaB.'+n,*une(K),'pelo',cerca(U[1:],.04),imp=JUSTO)
        DE=mano(n,.0140,lambda V,N:tono(N,'#9a94b8','#f6f2fc'),'pelo',(.0290,.0225),h=.0028)
        for k,D in enumerate(DE): e_=nor(D[3]-D[2]);pon(f'Una{k+1}.{n}',*une(plum(D[3]-e_*.016+V3(0,-.0,.006),e_,V3(0,0,1),.036,.0125,NE,N2,None,.15,5)),'pelo',f'finger{k+1}-3.{n}',imp=JUSTO)
        G=[(*aro(w-d*.030,base(d),.0400,.0085,22,7),RO if s>0 else AZ),(*aro(w-d*.048,base(d),.0415,.0055,22,6),CR)];pon('Munequera.'+n,*une(G),'tela',{U[3]:.7,'wrist.'+n:.3},imp=JUSTO)
def piernas(col):
    y,zc,L=medidas();pantalon(pal(RO,RO,RO,RO,RO),[.076,.080],.30,lambda V,N,C:tono(N,R2,RO),'tela',0.,46,.066,n='Pelvis')
    for s,n in LA:
        h,k,t,U=ejesp(n);P=spl([h+[0,0,.02],h+(k-h)*.30,h+(k-h)*.52],30)
        def f(u,v,o=0.): q=2*pi*u;x_=np.clip(v,0,1)*29;i=min(28,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(v,[0,.3,1.],[.074,.092,.086])*(1+.02*sin(q*5))+.0025*sin(pi*((v*5)%1.))+o;return V3(c[0]+s*cos(q)*r,c[1]+sin(q)*r,c[2])
        ed=[k_/5 for k_ in range(6)];W,iw=tr(ed,[2]*5,.001);V,F,_,q=m3(lambda u,v:f(u,v),np.linspace(0,1,33),W,fuera_((P[10][0],P[10][1],0)));G=[(V,F,np.array([hx([CR,RO][i%2]) for i in range(5)])[np.array(iw)[q]]),(*tub([f(u,1.) for u in np.linspace(0,1,33)],.0072,7,cap=False),Z2)];pon('Pernera.'+n,*une(G),'tela',cerca(U,.05),imp=JUSTO)
        # muslo de plumon y zanca con escamas
        G=[]
        for j in range(3):
            for i in range(11): a=2*pi*(i+.5*(j%2))/11;c=h+(k-h)*(.46+.13*j);o=V3(cos(a),sin(a),0);G+=plum(c+o*(.068-.010*j),o*.35+V3(0,0,-1),o+V3(0,0,.2),.092-.008*j,.0235,[PB,'#f2eefa'][i%2],G1,None,.14,5)
        pon('Plumon.'+n,*une(G),'pelo',cerca(U[:2],.05),imp=JUSTO);d=nor(t-k);miembro('PiernaB.'+n,[h+(k-h)*.45,k-[0,0,-.03],k,k+(t-k)*.12,k+(t-k)*.5,t+[0,.004,.01]],[.052,.034,.0375,.0275,.0245,.0290],lambda V,N,tt:tono(N,A2,AM),'piel',U,.04,h=.0040);G=[]
        for i in range(9): c=k+(t-k)*(.14+.088*i);G.append((*tub([c+V3(sin(a)*.0275,-cos(a)*.0275,-.004*abs(sin(a))) for a in np.linspace(-1.15,1.15,9)],.0048,5),NA))
        pon('Escamas.'+n,*une(G),'coraza',cerca(U[2:],.04),imp=JUSTO)
        # pie palmeado
        f0=hue('foot.'+n,0);q=V3(f0[0],f0[1]+.022,0);T=[(-.085,-.150),(-.004,-.195),(.082,-.150)];G=[];top=q+[0,-.01,.040];dz=.018
        for x,yy in T: x=x*1.0+s*.006;G.append((*tub(spl([top+[0,.01,.004],q+[x*.45,yy*.45,.034],q+[x*.85,yy*.85,.022],q+[x,yy,.018]],10),lambda t_:.0190*(1-.35*t_),9),NA));G.append((*tub([q+[x,yy,.020],q+[x*1.04,yy-.020,.018],q+[x*1.06,yy-.034,.006]],[.0095,.0075,.0010],7),NE))
        Vw=[];Fw=[];nw=9
        for a_,b_ in((0,1),(1,2)):
            for sg in(0,1):
                B=len(Vw)
                for i in range(nw):
                    r=i/(nw-1)
                    for j in range(6): m_=j/5;x=(T[a_][0]*(1-m_)+T[b_][0]*m_)*r+s*.006*r;yy=(T[a_][1]*(1-m_)+T[b_][1]*m_)*r*(1-.16*sin(pi*m_)*r);Vw.append(q+[x,yy,(.036*(1-r)+.017*r)-.006*sin(pi*m_)-(.010 if sg else 0)])
                Fw+=[((B+i*6+j,B+i*6+j+1,B+(i+1)*6+j+1,B+(i+1)*6+j)[::(1 if sg==0 else -1)]) for i in range(nw-1) for j in range(5)]
        Vw=np.array(Vw);n_=nrm(Vw,Fw);Fw=Fw if n_[:nw*6][:,2].mean()>0 else [x[::-1] for x in Fw];G.append((Vw,Fw,hx(AM)));G+=[(*bola(top+[0,.012,-.006],(.032,.036,.030),9,14),NA),(*tub([top+[0,.02,-.01],q+[0,.052,.018],q+[0,.070,.012]],[.016,.0125,.004],8),NA)];pon('Pie.'+n,*une(G),'piel','foot.'+n,imp=JUSTO)
    # cola corta en abanico
    G=[]
    for i in range(7): a=(i-3)*.26;G+=plum(V3(sin(a)*.05,y+.112,zc+.030),V3(sin(a)*.8,1,-.42),(0,.42,1),.165-.012*abs(i-3),.034,[PB,'#f2eefa'][i%2],G1,NE,.10,6)
    pon('Cola',*une(G),'pelo','root',imp=JUSTO)
PARTES=[cara,sombrero,torso,equipo,brazos,piernas]
