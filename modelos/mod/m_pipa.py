from kit import *
import lib
# Pipa, desde cero: pinguina de plastilina hecha a mano. Bola azul con antifaz de corazon pegado, cresta de churros dorados, espirales en las mejillas,
# gafas de ventisca, bufanda larguisima, chaleco acolchado y un pez de trapo por mochila. Todo con bultos y huellas de dedo.
KC=1.42
BASE=dict(g='f',piel='#3f62b4',piel2='#2a4488',mus=.30,peso=.60,pier=-2.1,hom=-.25,cint=-.3,H=.300,mano=.60,carisma=dict(cab=KC,baja=.062,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.25,pierna=1.,pie=1.3))
TOPE=80000
TRIS=dict(cenidoCuello=700,Cabeza=4600,PicoA=900,PicoB=600,Cuerpo=5200,Brazo=1300,Mano=1700,Pie=1900,PiernaB=700,Cola=500,Pez=2200)
PA,PB='#2c4894','#4a72c8';CR,C2='#fff4de','#e8d4bc';AM,A2,A3='#ffc83a','#f0952a','#ffe48a';NA,N2='#ff8a34','#c85a1c';RS,R2='#ff5a8c','#c4305e';TU,T2,T3='#2ec4b6','#168a8a','#9af4e4';VI='#8a5ce0';BL='#fffaf4';NE='#1c2444';LA=((1,'L'),(-1,'R'))
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def amasa(V,N,k=.004,f=9,s=0): return V+N*(k*ruido(V,f,s)+k*.45*ruido(V,f*2.3,s+3))[:,None]     # bultos de amasar a mano
def dedazo(V,N,L,r=.022,h=.006):
    """huellas de dedo: hoyo con reborde"""
    for p in L: d=np.linalg.norm(V-np.asarray(p,float),axis=1)/r;V=V+N*(-h*np.exp(-d**2)+h*.45*np.exp(-((d-1.45)/.35)**2))[:,None]
    return V
def churro(P,r,c,m=9,n=None,punta=None):
    """rollito de plastilina con las puntas redondas"""
    P=spl(P,n or 16);k=len(P);return (*tub(P,lambda t:r*np.sqrt(max(.02,1-max(0,1-t*(k-1)/1.6)**2))*np.sqrt(max(.02,1-max(0,1-(1-t)*(k-1)/1.6)**2))*(1-(.0 if punta is None else 1-punta)*t)*(1+.05*sin(t*17)),m),c)
def espiral(c,N,r,g,vu,col,s=1,m=7):
    x,y=base(N)[:,0],base(N)[:,1];n=int(vu*14);return churro([c+(x*cos(s*2*pi*vu*t)+y*sin(s*2*pi*vu*t))*(g*.5+(r-g)*t)+nor(N)*g*.35 for t in np.linspace(0,1,n)],g,col,m,int(n*1.2))
# ------------------------------------------------ cabeza
CC=(0.,.004,.150);RR=(.128,.120,.126)
def rayo(v,A,B,n=90):
    """primer corte de A hacia B con la superficie, afinado"""
    A,B=np.asarray(A,float),np.asarray(B,float);t=np.linspace(0,1,n);d,_=v.muestra(A+(B-A)*t[:,None]);i=max(1,int(np.argmax(d<0)));a,b=d[i-1],d[i];q=t[i-1]+(t[i]-t[i-1])*np.clip(a/(a-b+1e-9),0,1);return A+(B-A)*q
def sup(x,z,o=0.):
    """punto del frente de la bola de la cabeza"""
    k=1-(x/RR[0])**2-((z-CC[2])/RR[2])**2;return rayo(VH,E(x,-.155,z),E(x*.6,.03,z*.6+.05))+[0,-o,0]
def cara(col):
    global VH;TA=lib.TA;CFG['O']=CFG['O']-[0,0,.052];cabk(KC);O=CFG['O'];VH=v=Vol(E(-.165,-.165,-.03),E(.165,.165,.31),.0036);v.mas(v.ell(E(*CC),RR));v.mas(v.ell(E(0,.004,.082),(.110,.104,.070)),.05)
    V,F=v.malla();N=nrm(V,F);V=dedazo(amasa(V,N,.0030,10,1),N,[E(-.07,.085,.235),E(.085,.070,.20),E(.04,.115,.13),E(-.095,.06,.12)],.020,.0055);N=nrm(V,F);pon('Cabeza',V,F,tono(N,PA,PB),'piel','head')
    # antifaz de corazon: una plancha pegada que lleva dibujados los ojos
    def bor(q):   # contorno polar (q=0 arriba)
        s=abs(sin(q));c=cos(q);return .098*(1-.36*np.exp(-((q if q<pi else 2*pi-q)/.36)**2))*(1+.06*s)*(1-.10*max(0,-c))
    R_=[0,.18,.36,.54,.70,.84,.93,.985,1.0,1.0];h_=[1,1,1,1,1,.98,.86,.55,.2,-.6];nq=72;Q=np.linspace(0,2*pi,nq,endpoint=False);ce=(0,.142);V=[]
    for r,h in zip(R_,h_):
        for q in Q: b=bor(q)*max(r,.004);V.append(sup(sin(q)*b*1.05,ce[1]+cos(q)*b,.0075*h))
    V=np.array(V);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(len(R_)-1) for j in range(nq)];F=F if nrm(V,F)[:,1].mean()<0 else [q[::-1] for q in F];q=V-O;He=.262;uv=np.stack([.5+q[:,0]/He,(q[:,2]-.044)/He],1)
    c0,k=CFG['cab'];of=[0,0,CFG['off']];W=(V-c0)*k+c0-of;C=mix(hx('#f2e0c8'),hx('#fffaf0'),np.clip((q[:,2]-.06)/.10,0,1));TA.mete('cabeza',W,F,C,'cara',TA.hw(W),uv=uv);TA.OB[-1]['fj']=True
    TA.caraw(piel='#fff4e4',ojo=('#1c3a6a','#2e86c8','#a0ecff'),ex=TA.EX*.98,ew=TA.EW*1.02,eh=TA.EH*1.22,R=.086,ab=.96,baja=.86,sinboca=1,sinnariz=1,ceja='#2a4488',cg=.024,cy=.560,cx=.090,cl=.150,ct=.004,ca=.030,casi=1.3,rubor=0,pest=.8,tinta='#1c2444',linea='#c89a80',pliegue='#d8b49a')
    # mofletes y espirales doradas a los lados
    G=[]
    for s in(1,-1): p=sup(s*.066,.094,.009);G.append((*bola(p,(.0175,.0060,.0135),8,14,rot(0,0,s*32)),'#ff9ab0'))
    pon('Mofletes',*une(G),'piel','head',imp=JUSTO);G=[]
    for s in(1,-1): d=nor(V3(s*.95,-.30,.02));p=E(*(np.array(CC)+d*np.array(RR)*1.0+[0,0,-.030]));G+=[espiral(p,d,.030,.0062,2.1,AM,s),(*bola(p,(.0070,)*3,6,9),NA)]
    pon('Espirales',*une(G),'tela','head',imp=JUSTO)
    # pico corto y ancho de dos piezas, con sonrisa
    c=sup(0,.116);w=lambda t:.0320*(1-t**2.0)**.55;xs=np.linspace(-1,1,17)
    v=Vol(c-[.05,.08,.04],c+[.05,.04,.04],.0024);v.mas(v.ell(c+[0,-.006,.006],(.0275,.034,.0150)));v.mas(v.tubo([c+[0,-.026,.005],c+[0,-.050,-.003]],[.0120,.0060]),.016);v.menos(v.ell(c+[0,-.020,-.0150],(.046,.050,.0130)),.003)
    for s in(1,-1): v.menos(v.ell(c+[s*.0085,-.026,.0165],(.0022,.0040,.0020)),.002)
    V,F=v.malla();pon('PicoA',V,F,tono(nrm(V,F),A2,AM),'coraza','head')
    v=Vol(c-[.05,.06,.05],c+[.05,.03,.03],.0024);v.mas(v.ell(c+[0,-.004,-.0040],(.0225,.028,.0110)));v.mas(v.ell(c+[0,-.024,-.0050],(.0110,.017,.0070)),.010);v.menos(v.ell(c+[0,-.012,.0085],(.040,.040,.0100)),.002);V,F=v.malla();pon('PicoB',V,F,tono(nrm(V,F),N2,NA),'coraza','head',gesto=('man',1.));pon('Boca',*une([(*bola(c+[0,-.002,-.0015],(.0240,.0200,.0045),7,14),'#7a1c34'),(*bola(c+[0,-.012,-.0035],(.0110,.0120,.0040),6,10),RS)]),'piel','head',gesto=('man',.8),imp=JUSTO)
GESTOS=lambda:dict(man=E(0,-.080,.118),par=E(0,-.10,.15))
def cresta(col):
    G=[]
    for i,(x,y,l,ab,r_,c) in enumerate(((0,-.052,.120,.10,.0165,AM),(-.030,-.040,.100,-.75,.0150,NA),(.030,-.040,.104,.80,.0150,A3),(-.056,-.020,.076,-1.25,.0130,AM),(.056,-.020,.078,1.25,.0130,NA),(.0,-.004,.094,-.35,.0150,A3),(-.026,.018,.076,-.9,.0130,AM),(.028,.018,.078,.95,.0130,AM))):
        b=E(x,y,CC[2]+RR[2]*np.sqrt(max(0,1-(x/RR[0])**2-((y-CC[1])/RR[1])**2))-.006);a=ab*.62;G.append(churro([b,b+[sin(a)*l*.45,-.004,cos(a)*l*.48],b+[sin(a*1.25)*l*.90,.010,cos(a*1.2)*l*.82],b+[sin(a*1.4)*l*1.12+.012*np.sign(ab),.034,cos(a*1.5)*l*.86],b+[sin(a*1.4)*l*1.10+.020*np.sign(ab),.044,cos(a*1.6)*l*.66]],r_,c,9,18,.62))
    G.append((*tub([E(cos(q)*.052,-.016+sin(q)*.040,CC[2]+RR[2]*.905) for q in np.linspace(0,2*pi,25)],.0085,7,cap=False),N2));pon('Cresta',*une(G),'tela','head',imp=JUSTO)
    # gafas de ventisca subidas: dos lentes redondas de caramelo y una correa a rayas
    G=[];L=[];zz=.238
    for s in(1,-1):
        d=nor(V3(s*.42,-.72,.60));p=E(*(np.array(CC)+d*np.array(RR)*1.02))+d*.004;R=base(d);G+=[(*aro(p+d*.006,R,.0330,.0095,26,8),TU),(*aro(p+d*.0135,R,.0330,.0040,26,5),BL)];L+=[(*bola(p+d*.004,(.0300,.0300,.0130),8,22,R),VI)];L+=[(*bola(p+d*.0165-R[:,0]*s*0+V3(-.010,-.002,.010),(.0085,.0050,.0032),6,10,R),'#ffffff')]
        for j,(c_,o_) in enumerate(((RS,-.0085),(AM,-.0185))): L.append((*tub([p+d*(.0168-.0002*k*k*1.2)+V3(k*.0044,0,0)*1+np.array([0,0,o_])*.8 for k in np.linspace(-4,4,9)],.0030,5),c_))
    a,b=[E(*(np.array(CC)+nor(V3(s*.10,-.74,.66))*np.array(RR)*1.05)) for s in(1,-1)];G.append(churro([a,(a+b)/2+[0,-.004,.004],b],.0085,TU,8,8));pon('Lentes',*une(L),'gema','head',imp=JUSTO)
    T,I=tr(np.linspace(0,1,24),[2]*23,.002);A=[radians(48)+radians(264)*t for t in T];P=[E(sin(q)*RR[0]*.90,CC[1]-cos(q)*RR[1]*.90,CC[2]+.060-.012*(1-abs(cos((q-pi)*.5)))+.0) for q in A];P=[p+nor((p-E(0,.004,.2))*[1,1,0])*.006 for p in P];V,F=tub(P,.0165,8,up=(0,0,1),forma=lambda q:(.40,1.));G.append((V,F,np.repeat(np.array([hx([NA,BL][i%2]) for i in I]),8,0)));pon('Gafas',*une(G),'coraza','head',imp=JUSTO)
# ------------------------------------------------ cuerpo
SEC=((.96,.122,.110,.004,.095),(.62,.170,.156,-.004,.150),(.20,.216,.200,-.012,.215),(-.18,.196,.184,-.004,.180))
def cuerpo(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;v=Vol((-.30,y-.29,zc-.36),(.30,y+.29,z1+.14),.0060)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.09)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.05,y,z1-.03),a+[-s*.02,0,0]],[.060,.050]),.05)
    vb=v
    SUP=lambda x,t,o=0.,at=False:rayo(vb,(x,y-.275,zc+L*t),(x,y+.02,zc+L*t))+[0,-o,0]
    def RAD(q,z,o=0.):
        e=V3(sin(q),-cos(q),0);return rayo(vb,V3(0,y,z)+e*.275,V3(0,y,z)+e*.03)+e*o
    V,F=v.malla();N=nrm(V,F);V=dedazo(amasa(V,N,.0022,8,2),N,[RAD(2.6,zc+L*.10),RAD(-2.5,zc-L*.05),RAD(1.7,zc-L*.02)],.024,.006);N=nrm(V,F);HB=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.06);pon('Cuerpo',V,F,tono(N,PA,PB),'piel',HB);cuello(.086,.080,PA,PB,nuez=0,musc=.9,trap=.080)
    # barriga: otra plancha pegada
    nq=48;R_=[.004,.25,.5,.72,.88,.96,1.,1.];h_=[1,1,1,1,.9,.6,.15,-.8];Q=np.linspace(0,2*pi,nq,endpoint=False);V=np.array([SUP(sin(q)*.142*r*(1+.12*cos(q+pi)),.27+.62*r*cos(q),.0095*h) for r,h in zip(R_,h_) for q in Q]);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(7) for j in range(nq)];F=F if nrm(V,F)[:,1].mean()<0 else [q[::-1] for q in F];pon('Barriga',V,F,mix(hx('#ecd8c0'),hx(CR),np.clip(nrm(V,F)[:,2]*.8+.7,0,1)),'piel',HB,imp=JUSTO)
    p=RAD(pi,zc-L*.12);v=Vol(p-.12,p+.12,.0044);v.mas(v.tubo([p+[0,-.03,.01],p+[0,.040,.004],p+[0,.080,.034]],[.052,.038,.014]));V,F=v.malla();V=amasa(V,nrm(V,F),.003,12,5);pon('Cola',V,F,tono(nrm(V,F),PA,PB),'piel','root')
def chaleco(col):
    """chaleco acolchado de rollos, abierto por delante"""
    y,zc,L=medidas();H=cerca(TR,.06);a0,a1=radians(43),radians(317);ex=lambda V:(V-[0,y,0])*[1,1,0];nf=5;hi=.02
    def ht(q): d=min(abs(q-pi/2),abs(q-3*pi/2));return .60+.36*ss(.28,.72,d)-.05*np.exp(-((q-a0)/.25)**2)-.05*np.exp(-((q-a1)/.25)**2)
    f=lambda u,v:(lambda q:RAD(q,zc+L*(hi+(ht(q)-hi)*v),.010+.022*abs(sin(pi*nf*v))**.55))(a0+(a1-a0)*u)
    U=np.linspace(0,1,49);W=np.linspace(0,1,nf*6+1);V,F,p,q=m3(f,U,W,ex);CO=[NA,NA,'#ff9d4e',NA,NA,N2];G=[(V,F,np.array([hx(NA if i//6!=2 or i%6==0 else TU) if i%6 else hx(N2) for i in range(len(W))])[q])];V,F,_,_=m3(lambda u,v:f(u,v),U,W[::3],ex,-.004);G.append((V,F,hx(T2)))
    for P in([f(u,0.) for u in U],[f(u,1.) for u in U],[f(0,w) for w in W[::2]],[f(1,w) for w in W[::2]]): G.append((*tub(P,.0105,7),TU))
    pon('Chaleco',*une(G),'tela',H,imp=JUSTO);G=[]
    for s in(1,-1):
        q=radians(62)*s;p=RAD(q,zc+L*.18,.040);d=nor(V3(sin(q),-cos(q),0));R=np.stack([np.cross((0,0,1),d),V3(0,0,1),d],1);v=Vol(p-.07,p+.07,.0042);v.mas(v.caja(p,(.030,.026,.0080),.009,R));V,F=v.malla(1);G.append((V,F,tono(nrm(V,F),N2,'#ffa860')));G.append((*tub([p+R@V3(x,.012,.0105) for x in np.linspace(-.029,.029,7)],.0058,6),TU));G.append((*bola(p+R@V3(0,.002,.012),(.0062,.0062,.0045),6,9,R),BL))
    # chapas: estrella, copo y pescadito
    def ch(q,h,P,c,cb=BL): p=RAD(q,zc+L*h,.034);d=nor(V3(sin(q),-cos(q),.10));R=np.stack([nor(np.cross((0,0,1),d)),np.cross(d,nor(np.cross((0,0,1),d))),d],1);G.append((*bola(p,(.0225,.0225,.0055),7,18,R),cb));G.extend(lamina(P,p+d*.0055,R,.0022,c))
    ch(radians(50),.62,[(sin(pi*i/5)*(.0165 if i%2==0 else .0075),cos(pi*i/5)*(.0165 if i%2==0 else .0075)) for i in range(10)],AM);ch(-radians(52),.66,[(.016*cos(a)*(1 if abs(a)<2.6 else .5),.0085*sin(a)) for a in np.linspace(-2.7,2.7,11)]+[(-.018,.008),(-.018,-.008)],'#3ab4f0');ch(-radians(60),.44,[(sin(pi*i/6)*(.0165 if i%2==0 else .006),cos(pi*i/6)*(.0165 if i%2==0 else .006)) for i in range(12)],VI)
    for s,a in((1,a0),(-1,a1)):
        for h in(.16,.34,.52): G.append((*bola(RAD(a+s*.05,zc+L*h,.034),(.0100,.0100,.0100),7,11),AM))
    pon('Bolsillos',*une(G),'coraza',H,imp=JUSTO)
def bufanda(col):
    y,zc,L=medidas();z1=zc+L;G=[];HS={'spine01':1.}
    def raya(P,g,n,fl=1.,m=10,cs=(RS,CR,R2,CR)):
        S=spl(P,160);T,I=tr(np.linspace(0,1,n+1),[2]*n,.0015);Q=np.stack([np.interp(T,np.linspace(0,1,160),S[:,k]) for k in range(3)],1);V,F=tub(Q,[g*(1+.05*sin(t*40)) for t in T],m,forma=lambda q:(fl,1.),cap=True);return V,F,np.repeat(np.array([hx(cs[i%len(cs)]) for i in I]),m,0)
    for r,z,g,ph in((.118,z1+.020,.0350,0.),(.104,z1+.066,.0330,1.)): G.append(raya([(sin(a)*r,y-.004-cos(a)*r*.98,z-.012*cos(a)+.006*sin(a*2+ph)) for a in np.linspace(ph,ph+2*pi,20)],g,24))
    kn=V3(.072,y-.128,z1+.018);v=Vol(kn-.07,kn+.07,.0044);v.mas(v.ell(kn,(.038,.034,.040)));V,F=v.malla(1);G.append((V,F,tono(nrm(V,F),R2,RS)));pon('Bufanda',*une(G),'tela',HS,imp=JUSTO)
    # una punta delante y otra larguisima detras, con flecos
    for j,(b,D,l,w) in enumerate(((kn+[.006,-.016,-.012],V3(.18,-.30,0),.36,.046),(V3(-.085,y+.100,z1+.040),V3(-.30,.85,0),.80,.052))):
        x=V3(1,0,0) if j==0 else nor(V3(1,.25,0));o=V3(0,-1,0) if j==0 else V3(0,1,0)
        f=lambda u,v:b+D*(.10*v**.5 if j==0 else .34*sin(min(1,v*1.4)*pi/2)*.72)+x*(u-.5)*w*2*(.72+.28*min(1,v*3))+V3(0,0,-l*v+(.02*sin(min(1,v*6)*pi) if j else 0))
        H=cads('vb%d'%j,'spine01',f,[.5],4 if j==0 else 6,c=80,r=.028,g=4,k=7);af=lambda V:np.tile(o,(len(V),1));n=6 if j==0 else 12;W,iw=tr(np.linspace(0,1,n*2+1),[2]*(n*2),.002);cs=[RS,CR,R2,CR];S=[]
        for g in(.0085,-.0085):
            V,F,p,q=m3(lambda u,v:np.array(f(u,v))+o*g*np.sqrt(max(.0,1-(2*u-1)**4)),np.linspace(0,1,7),W,af);F=F if g>0 else [t[::-1] for t in F];S.append((V,F,np.array([hx(cs[i%4]) for i in iw])[q]*(1 if g>0 else .86)))
        for k in range(7): u=(k+.5)/7;p=np.array(f(u,1.));S.append(churro([p+[0,0,.006],p+[0,0,-.022],p+x*(u-.5)*.02+[0,0,-.044]],.0068,[RS,CR,R2][k%3],6,6))
        pon('Punta%d'%j,*une(S),'tela',H,imp=JUSTO)
def aletas(col):
    for s,n in LA:
        a,b,w,U=ejes(n);miembro('Brazo.'+n,[a+[-s*.040,0,-.004],a,a+(b-a)*.5,b,b+(w-b)*.5,w],[.054,.060,.058,.055,.050,.041],lambda V,N,t:tono(N,PA,PB),'piel',U,.06)
        d=nor(w-b);G=[(*aro(w-d*(.030-.016*j),base(d),.0405,.0110,20,8),[TU,BL,TU][j]) for j in range(3)];pon('Puno.'+n,*une(G),'tela',{'lowerarm02.'+n:.7,'wrist.'+n:.3},imp=JUSTO)
        mano(n,.0215,lambda V,N:tono(N,'#1a9a94','#40dccc'),'tela',(.036,.034),gordo=1.5,h=.0040)
        G=[]
        w1=hue('wrist.'+n,1);m2=hue('metacarpal2.'+n,1);m3_=hue('metacarpal3.'+n,1);e=nor((m2+m3_)/2-w1);u=nor(np.cross(hue('metacarpal1.'+n,1)-hue('metacarpal4.'+n,1),e));
        for sg in(1,-1): p=w1*.45+(m2+m3_)*.275+u*sg*.0440;R=base(u*sg);G+=lamina([(sin(pi*i/5)*(.0150 if i%2==0 else .0065),cos(pi*i/5)*(.0150 if i%2==0 else .0065)) for i in range(10)],p,R,.0028,AM)
        pon('Estrella.'+n,*une(G),'coraza','wrist.'+n,imp=JUSTO)
def patas(col):
    for s,n in LA:
        h,k,t,U=ejesp(n);miembro('PiernaB.'+n,[h+[0,0,-.02],k,t+[0,.006,-.01]],[.078,.064,.046],lambda V,N,t_:tono(N,PA,PB),'piel',U,.05);d=nor(t-k)
        G=[(*aro(t-d*(.062-.0195*j),base(nor(d+V3(.05*(1 if j%2 else -1),0,0))),[.0530,.0550,.0530][j],.0145,22,8),[RS,CR,RS][j]) for j in range(3)];pon('Calentador.'+n,*une(G),'tela',{U[3]:.8,'foot.'+n:.2},imp=JUSTO)
        f=hue('foot.'+n,0);q=V3(f[0],f[1]+.010,0);v=Vol(q+[-.15,-.26,-.004],q+[.15,.10,f[2]+.09],.0052);v.mas(v.tubo([f+[0,.004,.03],q+[0,.010,.050]],[.036,.044]));v.mas(v.ell(q+[s*.004,-.050,.026],(.066,.088,.027)),.04)
        for x,y_,r in((-.066,-.165,.0270),(s*.004,-.196,.0290),(.066,-.165,.0270)): v.mas(v.tubo([q+[s*.004+x*.35,-.050,.032],q+[s*.006+x,y_,.028]],[.034,r]),.034)
        v.y(v.plano((0,0,.004),(0,0,-1)),.008);V,F=v.malla();N=nrm(V,F);m=V[:,2]>.012;V=V+(amasa(V,N,.0030,12,s+4)-V)*m[:,None];N=nrm(V,F);pon('Pie.'+n,V,F,tono(N,A2,AM),'piel',cerca(['lowerleg02.'+n,'foot.'+n],.04))
def pez(col):
    """pez de trapo de mochila, con cara de susto"""
    y,zc,L=medidas();c=RAD(pi,zc+L*.46)+[0,.106,.0];R=rot(-8,0,0)
    X=lambda a,b,d:c+R@V3(a,b,d);HS={'spine02':.6,'spine03':.4};v=Vol(c-.24,c+.24,.0060);v.mas(v.ell(c,(.118,.084,.150),R));v.mas(v.tubo([X(0,0,-.10),X(0,.0,-.175)],[.050,.024]),.05);V,F=v.malla();N=nrm(V,F);V=amasa(V,N,.004,8,7);N=nrm(V,F);pon('Pez',V,F,tono(N,'#2a7ed0','#5ac8ff'),'tela',HS);G=[]
    su=lambda x,z:np.sqrt(max(0,1-(x/.118)**2-(z/.150)**2))*.084
    for j in range(5):   # escamas: discos de plastilina montados
        z=.030-.034*j;m=5-(j%2)-(j>3)
        for i in range(m): x=(i-(m-1)/2)*.040;yy=su(x,z);n_=nor(V3(x/.118**2,yy/.084**2,z/.150**2-6));G.append((*bola(X(x,yy+.001,z),(.0225,.0225,.0060),6,12,R@base(n_)),['#8ae4ff','#3aa4e8',T3][(i+j)%3]))
    for s in(1,-1):
        p=X(s*.050,su(.05,.085)+.010,.085);G+=[(*bola(p,(.034,.026,.034),10,16),BL),(*bola(p+[s*.006,.022,.004],(.0145,.0080,.0165),8,12),NE),(*bola(p+[s*.006-.005,.030,.011],(.0045,.003,.0045),5,8),'#ffffff')]
        P=[(0,.035),(.045,.060),(.085,.045),(.070,.012),(.088,-.020),(.045,-.030),(0,-.022)];G+=lamina([(a*s,b) for a,b in P][::s],X(s*.105,0,-.01),R@np.stack([V3(1,0,0),V3(0,0,1),V3(0,-1,0)],1),.0095,AM,NA,.0085)
    zb=.040;G+=[(*aro(X(0,su(0,zb)+.006,zb),R@base(V3(0,1,-.2)),.0190,.0095,20,8,ab=(1.35,.80)),RS),(*bola(X(0,su(0,zb)+.002,zb),(.018,.006,.012),6,12),'#7a1c34')]
    G+=lamina([(0,.040),(.050,-.010),(.098,-.058),(.050,-.052),(0,-.030),(-.050,-.052),(-.098,-.058),(-.050,-.010)],X(0,.004,-.190),R@TRASERO,.0100,AM,NA,.0085)
    for i in range(4): G.append(churro([X(0,.030-.0*i,.142),X((i-1.5)*.020,.045,.172),X((i-1.5)*.040,.040,.198-.010*abs(i-1.5))],.0105,[NA,AM][i%2],8,9))
    pon('PezCosas',*une(G),'tela',HS,imp=JUSTO)
    pon('Tirantes',*une([(*tub(spl([X(s*.060,-.07,.10),V3(s*.090,y+.05,zc+L*1.08),V3(s*.108,y-.050,zc+L*1.04),RAD(s*radians(47),zc+L*.72,.040),RAD(s*radians(75),zc+L*.42,.040),RAD(s*radians(125),zc+L*.24,.040),X(s*.050,-.06,-.08)],30),.0140,8,forma=lambda q:(.55,1.2)),VI) for s in(1,-1)]),'cuero',cerca(TR,.05),imp=JUSTO)
PARTES=[cara,cresta,cuerpo,chaleco,bufanda,aletas,patas,pez]
