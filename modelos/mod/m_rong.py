from kit import *
# Rong, el Tigre (segundo diseno, sin nada en comun con los demas): una montana de hombre. Calva rayada, barba que le rodea la cara como el pelaje de un tigre,
# cara de tigre tatuada en la espalda desnuda, brazo izquierdo metido en una cabeza de tigre de bronce con garras, nueve bolas de piedra a la cintura y descalzo.
BASE=dict(g='m',mus=1,peso=.98,pier=-.45,hom=1.0,cint=-.30,H=.292,mano=1.0,carisma=dict(cab=1.17,baja=.030,pecho=[1.0,1.0],tripa=[1.0,1.0],cadera=[1.0,1.0],brazo=1.14,mano=1.40,pierna=1.05,pie=1.20))
TOPE=60000
TRIS=dict(cenidoCuello=1300,Cara=7000,Ojo=2016,Brillo=120,ParpadoA=460,ParpadoB=280,Torso=4900,Brazo=1500,Mano=1700,Pie=1700,Pelvis=700,Fiera=3500,Fauces=1500,Dientes=520,Ladrillo=300)
PA,PB='#a4603a','#d4935e';NA,N2,NE,CR='#f28a24','#ffb650','#1a1220','#fff0d2';BR,B2,B3='#c07a28','#f0b850','#6a3c18';GR,G2='#5c5468','#b4acc4';RJ,R2,R3='#8c1c30','#b42c40','#5a1022';LA=((1,'L'),(-1,'R'))
EY=(.0385,-.1060,.1370)
GESTOS=lambda:dict(man=E(0,-.015,.078),par=E(0,EY[1],EY[2]))
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def bz(x): return .0610-.0060*(np.abs(x)/.040)**1.8      # boca hacia abajo: gesto de pocos amigos
def tl(t): return sin(pi*(.03+.94*t))
def cara(col):
    cabk(1.17);O=CFG['O'];v=Vol(E(-.150,-.200,-.050),E(.150,.150,.315),.0028)
    v.mas(v.ell(E(0,.008,.186),(.100,.112,.106)));v.mas(v.ell(E(0,-.036,.116),(.096,.086,.082)),.05);v.mas(v.ell(E(0,-.036,.036),(.092,.078,.050)),.05);v.mas(v.ell(E(0,-.100,.008),(.050,.028,.026)),.035)
    v.mas(v.tubo([E(-.078,-.080,.172),E(-.040,-.116,.1690),E(0,-.121,.1640),E(.040,-.116,.1690),E(.078,-.080,.172)],[.014,.0195,.0165,.0195,.014]),.026)   # ceno de piedra
    for s in(1,-1):
        v.mas(v.ell(E(s*.074,-.024,.036),(.030,.046,.040)),.04);v.mas(v.ell(E(s*.060,-.080,.098),(.030,.026,.018),rot(0,s*-16,s*18)),.030);v.menos(v.ell(E(s*EY[0],-.138,EY[2]-.001),(.024,.022,.0135)),.012)
        # orejas de coliflor
        c=E(s*.104,.012,.112);v.mas(v.ell(c,(.014,.026,.033),rot(0,s*10,s*-18)),.010);v.mas(v.ell(c+[s*.007,-.006,.014],(.010,.015,.012)),.008);v.menos(v.ell(c+[s*.013,-.006,-.004],(.006,.010,.013)),.005)
    # nariz ancha y rota
    v.mas(v.tubo([E(0,-.116,.150),E(.0050,-.131,.130),E(-.0020,-.139,.104)],[.0115,.0155,.0200]),.018)
    for s in(1,-1): v.mas(v.ell(E(s*.0230,-.124,.0955),(.0165,.0150,.0120)),.010);v.menos(v.ell(E(s*.0125,-.136,.0865),(.0060,.0065,.0038)),.004)
    v.mas(v.ell(E(0,-.108,.056),(.046,.022,.026)),.026);v.menos(v.ell(E(0,-.132,.078),(.0050,.0050,.0065)),.006);v.menos(v.ell(E(0,-.124,.031),(.030,.008,.0055)),.012)
    # chichones del oficio y surcos de la frente
    v.mas(v.ell(E(-.026,-.094,.222),(.016,.010,.013)),.014);v.mas(v.ell(E(.034,-.088,.234),(.013,.009,.011)),.014)
    for h in(.196,.212): v.menos(v.tubo([E(x,-.112-.004*cos(x*40)+.9*x*x*6,h+.004*sin(x*60)) for x in np.linspace(-.046,.046,9)],[.0028]*9),.006)
    D0=v.D.copy();xs=np.linspace(-.042,.042,19);yy=lambda x:.017*(x/.042)**2
    for y in np.arange(-.156,-.080,.006): v.menos(v.tubo([E(x,y+yy(x),bz(x)) for x in xs],[.0020+.0018*tl(i/18) for i in range(19)]),.001)
    for y in np.arange(-.106,-.066,.006): v.menos(v.tubo([E(x,y+yy(x),bz(x)) for x in xs[2:-2]],[.0076]*15),.001)
    V,F=v.malla();N=nrm(V,F);Dc=v.D;v.D=D0;den=v.muestra(V)[0]<-.0023;q=V-O;x,y,z=q.T;ax=np.abs(x);C=tono(N,PA,PB)
    C=mix(C,hx('#d0603e'),np.exp(-(((ax-.060)/.026)**2+((z-.098)/.016)**2))*(y<-.03)*.32);C=mix(C,hx('#cc6240'),np.exp(-((x/.026)**2+((z-.102)/.014)**2))*(y<-.11)*.38);C=mix(C,hx('#c86a48'),np.exp(-(((x+.026)/.016)**2+((z-.222)/.013)**2))*(y<-.06)*.5)
    hond=den&(ax<.056)&(y<-.045)&(z>.030)&(z<.092);C[hond]=hx('#30101a');db=z-bz(x);w=np.where(ax<.043,(db<0)*1.,ss(.088,.040,z)*ss(.104,.046,ax));w=w*ss(.02,-.05,y);w=np.where(z<.040,np.maximum(w,ss(.02,-.05,y)*ss(.13,.06,ax)),w);pon('Cara',V,F,C,'piel','head',gesto=('man',w))
    def cae(x_,z_):
        A=np.array([E(x_,yy_,z_) for yy_ in np.linspace(-.19,.02,270)]);d,_=v.muestra(A);return A[int(np.argmax(d<.0002))]
    X_=np.linspace(-.045,.045,17);pon('LabioA',*tub(np.array([cae(x_,bz(x_)+.0034*tl(i/16)+.0006) for i,x_ in enumerate(X_)]),lambda t:.0034*tl(t)**.6+.0004,8,up=(0,-1,0),forma=lambda q:(1,.6)),'#7c3c2c','piel','head',imp=JUSTO)
    pon('LabioB',*tub(np.array([cae(x_,bz(x_)-.0052*tl(i/16)-.0006) for i,x_ in enumerate(X_)]),lambda t:.0048*tl(t)**.7+.0004,8,up=(0,-1,0),forma=lambda q:(1,.7)),'#96503a','piel','head',gesto=('man',1.),imp=JUSTO);G=[]
    for i in range(9):
        t=(i-4)/4;c=E(t*.034,-.116+.020*t*t,bz(t*.034)+.0042);vv=Vol(c-.014,c+.014,.0018);vv.mas(vv.caja(c,(.0041,.0034,.0062+.0030*(abs(i-4)==3)),.0018,rot(0,0,-t*34)));a,b=vv.malla(1);G.append((a,b,B2 if i==2 else '#fff6e4'))
    pon('Dientes',*une(G),'coraza','head');G=[];P3=lambda *L:[E(*p) for p in L]
    # rayas tatuadas en la calva y la marca de las tres garras
    for s in(1,-1):
        for P_,w_ in(([(s*.100,-.020,.226),(s*.070,-.040,.262),(s*.022,-.046,.284)],.0085),([(s*.106,.018,.218),(s*.076,.012,.266),(s*.018,.004,.292)],.0095),([(s*.104,.056,.206),(s*.072,.058,.258),(s*.018,.050,.284)],.0095),([(s*.096,.086,.184),(s*.062,.096,.226),(s*.016,.092,.258)],.0090),([(s*.078,.108,.150),(s*.046,.118,.186),(s*.012,.118,.214)],.0085),([(s*.094,-.048,.196),(s*.072,-.078,.216),(s*.046,-.090,.226)],.0070)): G.append(pega(v,P3(*P_),w_,NE,13,.0014,1))
    for k in(-1,0,1): G.append(pega(v,P3((k*.0205,-.070,.278-.006*abs(k)),(k*.0190,-.098,.250),(k*.0130,-.112,.214+.006*abs(k))),.0050,NE,10,.0014,2))
    for s in(1,-1): G.append(pega(v,P3((s*.050,-.092,.112),(s*.066,-.078,.106),(s*.084,-.050,.104)),.0044,NE,10,.0014,2));G.append(pega(v,P3((s*.052,-.098,.090),(s*.068,-.082,.084),(s*.086,-.052,.080)),.0044,NE,10,.0014,2))
    # tirita de tela en el puente roto
    G.append(pega(v,P3((-.026,-.110,.128),(.003,-.140,.126),(.030,-.110,.122)),.0066,'#f4e8d4',10,.0022,0));pon('MarcasCara',*une(G),'piel','head',imp=JUSTO)
    for s,n in LA:
        c=E(s*EY[0],EY[1],EY[2]);r=.0200;fo=(1.18,.86,.86);ojo(n,c,r,(s*.05,-1,-.03),('#fff4dc','#d8b494'),('#ffc02e','#b0480c'),'#120810',(15,42),0,fo);sk=pal('#643020','#84462a','#a05c38','#b4704a','#d09262');parpado(n,c,r,.30,14,s,sk,1,.0032,'#180a10','piel',fo);parpado(n,c,r,-.52,-4,s,sk,0,.0028,None,'piel',fo);G=[]
        # cejas de fiera: gruesas y con la punta disparada hacia arriba
        b=[E(s*.008,-.1400,.1600),E(s*.030,-.1430,.1690),E(s*.056,-.1290,.1800),E(s*.086,-.0980,.2020),E(s*.112,-.0800,.2300)];G.append(mecha(b,.0170,(0,-1,.2),NE,NA,9,.62,.80,(9,2)));G.append(mecha([E(s*.044,-.1380,.1800),E(s*.068,-.1240,.1960),E(s*.088,-.1060,.2260)],.0110,(0,-1,.2),NE,NA,7,.6,.72,(4,2)));pon('CejaF.'+n,*une(G),'pelo','head',imp=JUSTO)
    # aro grueso y colmillo colgante en una oreja
    c=E(.112,.004,.072);pon('Pendiente1',*une([(*aro(c,rot(0,90,0)@rot(0,0,0),.0170,.0048,18,6),B2),(*tub(spl([c+[0,0,-.016],c+[.003,-.006,-.038],c+[0,-.018,-.060]],8),lambda t:.0098*(1-t)**.6+.0006,8),'#fff6e0'),(*aro(c+[0,-.001,-.020],np.eye(3),.0096,.0030,12,5),B2)]),'metal','head',imp=JUSTO)
def melena(col):
    """barba salvaje que rodea la cara como el pelaje de un tigre"""
    r=rs(9);G=[];Gm=[]
    def punto(a,k):   # a: 0 barbilla, +-1 sien
        t=abs(a);s=np.sign(a) or 1;x=np.interp(t,[0,.20,.42,.68,1.],[0,.046,.084,.102,.106]);z=np.interp(t,[0,.20,.42,.68,1.],[.018,.014,.030,.086,.164]);y=np.interp(t,[0,.20,.42,.68,1.],[-.120,-.108,-.066,-.036,-.024]);o=nor(V3(s*np.interp(t,[0,.25,.55,1],[.02,.36,.84,.92]),-.34+.30*t,np.interp(t,[0,.25,.55,.8,1],[-1,-.86,-.50,-.06,.40])));return E(s*x,y+.030*k,z-.010*k*(t<.5)),o
    def pelo_(P,w,up,c,q,cor,m=6):
        S=spl(P,60);T,I=tr([0,cor,1.],[4,2],.006);T=np.array(T);Q=np.stack([np.interp(T,np.linspace(0,1,60),S[:,k]) for k in range(3)],1);rr=[w*max(.03,min(1,.25+t*3.2))*(1-max(0,t-.32)/.68)**.80+.0005 for t in T];V,F=tub(Q,rr,m,up=tuple(up),forma=lambda q:(1,.42));return V,F,np.repeat(np.array([hx(c),hx(q)])[I],m,0)
    for k,(n,l,w) in enumerate(((44,.062,.0125),(46,.100,.0150),(44,.142,.0170),(36,.176,.0190))):
        for i in range(n):
            a=(((i+.5*(k%2))/(n-1+.5*(k%2)))*2-1)*(1.0+.03*k)+r.uniform(-.012,.012);p,o=punto(np.clip(a,-1.1,1.1),k);t=min(1,abs(a));sg=np.sign(a) or 1;p=p+V3(0,.010,0);l_=l*np.interp(t,[0,.12,.35,.65,1],[1.35,1.15,.92,1.0,.80])*r.uniform(.80,1.16);up=nor(np.cross(np.cross(o,(0,-1,0)),o));ab=nor(V3(sg*.22*np.interp(t,[0,.3,1],[-.6,.4,1.6]),-.05+.10*k,-1.));g=np.interp(t,[0,.5,.8,1],[.9,.62,.34,.12]);d1=nor(o+V3(0,-.30+.12*k,0));d2=nor(o*(1-g)+ab*g+V3(0,0,.34*ss(.6,1,t)))
            z=int((t*8.2+.35*k)%2);c,q=[('#ffe9c4','#ffffff'),(CR,'#ffffff')][i%2] if k==0 else ((NE,'#2e2238') if z and k>=1 else [(NA,N2),('#e47818',NA),(NA,NE)][i%3] if k<3 else [('#c8600e',NE),(NA,NE)][i%2]);c,q=(CR,'#ffffff') if (k==1 and t<.16) else (c,q)
            (Gm if t<.34 else G).append(pelo_([p-o*.016,p+d1*l_*.24,p+d1*l_*.36+d2*l_*.28,p+d1*l_*.34+d2*l_*.62+o*l_*.07],w*r.uniform(.85,1.15),up,c,q,r.uniform(.58,.74)))
    pon('MelenaM',*une(Gm),'pelo','head',gesto=('man',.85),imp=JUSTO);pon('Melena',*une(G),'pelo','head',imp=JUSTO)
# ------------------------------------------------ cuerpo
def torso(col):
    y,zc,L=medidas();z1=zc+L;aw=abs(hue('upperarm01.L',0)[0]);v=Vol((-aw-.16,y-.30,zc-.16),(aw+.16,y+.28,z1+.18),.0060);k=aw/.19;Z=lambda h:zc+L*h
    for h,a,b,d,g in((1.00,.172,.100,.006,.082),(.84,.208,.138,.002,.110),(.62,.194,.128,.002,.110),(.42,.172,.124,.0,.105),(.26,.170,.128,-.002,.095),(.13,.168,.128,-.002,.070)): v.mas(v.ell((0,y+d,Z(h)),(a*k,b,g)),.07)
    for s,n in LA:
        a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.06,y,z1+.010),a+[0,0,.004]],[.080,.092]),.05);v.mas(v.tubo([(s*.03,y+.036,z1+.090),(s*.110,y+.024,z1+.066),(s*.185*k,y+.012,z1+.030)],[.040,.050,.040]),.05)
        v.mas(v.ell((s*.094*k,y-.108,Z(.80)),(.098*k,.062,.072),rot(0,s*10,s*-10)),.012);v.mas(v.ell((s*.172*k,y+.030,Z(.62)),(.052,.090,.130)),.03);v.mas(v.ell((s*.105*k,y+.112,Z(.82)),(.088*k,.040,.100)),.024);v.mas(v.tubo([(s*.034,y+.140,Z(.70)),(s*.034,y+.134,Z(.40)),(s*.036,y+.118,Z(.16))],[.026,.030,.026]),.024)
        for h,w_ in((.560,.043),(.430,.042),(.300,.040)): v.mas(v.ell((s*.0435,y-.116,Z(h)),(w_,.034,L*.060)),.009)
        v.mas(v.ell((s*.120*k,y-.070,Z(.36)),(.050,.060,.080)),.03)
    v.menos(v.tubo([(0,y-.182,Z(.92)),(0,y-.160,Z(.66)),(0,y-.156,Z(.24))],[.010,.007,.005]),.016);v.menos(v.ell((0,y-.140,Z(.215)),(.009,.014,.010)),.008);v.menos(v.tubo([(0,y+.172,Z(.96)),(0,y+.164,Z(.55)),(0,y+.150,Z(.14))],[.012,.010,.010]),.022)
    V,F=v.malla();N=nrm(V,F);H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.055);pon('Torso',V,F,tono(N,PA,PB),'piel',H);cuello(.0940,.0760,PA,PB,nuez=1,musc=1.7,trap=.125);G=[];global SUP,VT,KK;VT=v;KK=k;SUP=superf(v,y,zc,L)
    q=lambda P,w,c=NE,sep=.0020,pu=1,n=13:G.append(pega(v,P,w,c,n,sep,pu))
    X=.0
    for s in(1,-1):   # costados y pecho
        for P,w in(([(s*.235*k,y-.02,Z(.94)),(s*.180*k,y-.12,Z(.95)),(s*.105*k,y-.15,Z(.92))],.0130),([(s*.245*k,y+.0,Z(.78)),(s*.195*k,y-.11,Z(.79)),(s*.135*k,y-.16,Z(.745))],.0135),([(s*.225*k,y+.0,Z(.60)),(s*.180*k,y-.10,Z(.60)),(s*.110*k,y-.14,Z(.565))],.0130),([(s*.200*k,y+.0,Z(.44)),(s*.165*k,y-.10,Z(.43)),(s*.100*k,y-.14,Z(.395))],.0125),([(s*.190*k,y+.0,Z(.28)),(s*.155*k,y-.10,Z(.26)),(s*.090*k,y-.15,Z(.235))],.0120)): q(P,w)
    # CARA DE TIGRE en la espalda
    B=lambda *L:[V3(a*k*1.22,y+.17,Z(.60+(h-.60)*1.22)) for a,h in L]
    for s in(1,-1):
        q(B((s*.030,.665),(s*.080,.705),(s*.142,.790)),.0300,NE,.0018,2,16);q(B((s*.040,.675),(s*.082,.706),(s*.132,.774)),.0190,'#ffc83a',.0032,2,16);q(B((s*.081,.735),(s*.082,.706),(s*.083,.672)),.0068,NE,.0046,2,8)   # ojos
        q(B((s*.020,.735),(s*.070,.790),(s*.150,.880)),.0140,NE,.0022);q(B((s*.018,.830),(s*.062,.870),(s*.120,.950)),.0130,NE,.0022);q(B((s*.170,.800),(s*.186,.700),(s*.166,.600)),.0150,NE,.0022,2)
        q(B((s*.014,.540),(s*.020,.600),(s*.024,.660)),.0065,NE,.0022,2);q(B((s*.0,.470),(s*.034,.425),(s*.082,.450)),.0085,NE,.0022,1);q(B((s*.082,.450),(s*.112,.480),(s*.128,.540)),.0070,NE,.0022,2)
        for j in range(3): q(B((s*.070,.535-.040*j),(s*.120,.545-.055*j),(s*.178,.590-.085*j)),.0095,NE,.0022,1)
        q(B((s*.046,.432),(s*.049,.385),(s*.044,.325)),.0125,'#fff6e0',.0034,1,10);q(B((s*.046,.442),(s*.050,.385),(s*.043,.305)),.0175,NE,.0018,1,10)
        q(B((s*.020,.300),(s*.070,.270),(s*.130,.300)),.0110,NE,.0022,1);q(B((s*.022,.225),(s*.066,.195),(s*.116,.220)),.0100,NE,.0022,1)
    q(B((-.040,.530),(0,.505),(.040,.530)),.0190,NE,.0024,2,12);q(B((0,.510),(0,.485),(0,.462)),.0060,NE,.0024,0,6)
    for j in(-1,0,1): q(B((j*.026,.985),(j*.022,.910),(j*.012,.825)),.0085,NE,.0024,2,9)
    pon('TatuajeTorso',*une(G),'piel',H,imp=JUSTO)
# ------------------------------------------------ brazos
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);d=nor(w-b);e=nor(b-a);o=nor(V3(s*.55,-.25,.8));o=nor(o-e*(o@e));x=np.cross(e,o)
        def ex(v): v.mas(v.ell(a+e*.060+o*.022,(.080,.078,.088)),.03);v.mas(v.ell(a+(b-a)*.60+V3(0,-.030,0),(.064,.060,.074)),.03);v.mas(v.ell(a+(b-a)*.60+V3(0,.030,0),(.060,.056,.080)),.03);v.mas(v.ell(b+(w-b)*.30+o*.006,(.074,.074,.088)),.035)
        v,P=miembro('Brazo.'+n,[a+[-s*.02,0,.004],a,a+(b-a)*.5,b,b+(w-b)*.35,b+(w-b)*.7,w],[.082,.086,.076,.064,.072,.060,.050],lambda V,N,t:tono(N,PA,PB),'piel',U,.055,extra=ex);G=[]
        if s<0:   # brazo derecho: rayado hasta la muneca
            for i,t in enumerate((.18,.36,.54,.72,.90)):
                c=a+(b-a)*t
                for sg in(1,-1): G.append(pega(v,[c+(o*cos(q)+x*sin(q))*.095+e*.022*sin(q*1.4) for q in np.linspace(.12*sg,2.5*sg,6)],.0125-.0006*i,NE,14,.0020,1))
            for i,t in enumerate((.18,.34)):
                c=b+(w-b)*t;o2=nor(o-d*(o@d));x2=np.cross(d,o2)
                for sg in(1,-1): G.append(pega(v,[c+(o2*cos(q)+x2*sin(q))*.085+d*.020*sin(q*1.4) for q in np.linspace(.12*sg,2.5*sg,6)],.0115,NE,14,.0020,1))
            pon('TatuajeBrazo.'+n,*une(G),'piel',cerca(U,.055),imp=JUSTO);G=[]
            # tres anillas de hierro macizo y cuerda de canamo en el puno
            for k in range(3): c=b+(w-b)*(.52+.150*k);r_=.0745-.0050*k;G+=tiras_t(c,base(d),[(r_,-.0135,r_+.013,-.0085,'#767e9a'),(r_+.013,-.0085,r_+.013,.0085,['#a8b0c8','#c8d0e4','#a8b0c8'][k]),(r_+.013,.0085,r_,.0135,'#767e9a')],24)
            pon('Anillas.'+n,*une(G),'metal',cerca(U[2:],.03),imp=JUSTO)
        else:   # brazo izquierdo: antebrazo de bronce con laminas
            Lf=np.linalg.norm(w-b);BS=base(d);f=lambda u,t:b+d*Lf*(.10+.84*t)+(BS[:,0]*cos(2*pi*u)+BS[:,1]*sin(2*pi*u))*(np.interp(t,[0,.3,1],[.086,.092,.066])+.010*((t*4)%1)*(t<.995));W,iw=tr(np.linspace(0,1,5),2);V,F,p_,q_=m3(f,np.linspace(0,1,21),W,lambda V:V-(b+d*((V-b)@d)[:,None]));t=(np.array(W)[q_]*4)%1;C=np.where((t>.85)[:,None],hx(B2),hx('#c8802c'));G=[(V,F,C)];o2=nor(o-d*(o@d));x2=np.cross(d,o2)
            for k in range(3): c=b+d*Lf*(.24+.22*k)+o2*(.094-.006*k);G.append((*tub(spl([c-d*.01,c+o2*.018+d*.004,c+o2*.034+d*.026],7),lambda t:.0150*(1-t)**.6+.0008,8),CR))   # puas de colmillo
            pon('Brazal.'+n,*une(G),'coraza',cerca(U[2:],.03),imp=JUSTO)
        DE=mano(n,.0205,lambda V,N:tono(N,PA,PB),'piel',(.042,.0320),h=.0034);G=[]
        if s<0:
            for k in range(5): c=w-d*(.026-.0165*k);R=base(d);G.append((*tub([c+(R[:,0]*cos(t)+R[:,1]*sin(t))*(.0560-.0012*k)+d*.005*sin(t+k*2) for t in np.linspace(0,2*pi,21)],.0108,6,cap=False),['#e8cc90','#c8a868'][k%2]))
            pon('Cuerda.'+n,*une(G),'tela',{'lowerarm02.'+n:.5,'wrist.'+n:.5},imp=JUSTO)
        else:   # guantelete: placa y cuatro garras
            M=[hue(f'metacarpal{k}.{n}',1) for k in(1,2,3,4)];w1=hue('wrist.'+n,1);K=np.mean(M,0);fw=nor(K-w1);lt=nor(M[0]-M[3]);lt=nor(lt-fw*(lt@fw));up=np.cross(fw,lt);up=up if up@V3(s*.4,.3,1)>0 else -up
            f=lambda u,t:w1*(1-t)+K*t-fw*.030*(1-t)+lt*(u-.5)*(.078+.040*t)+up*(.0330+.0300*sin(pi*u)-.004*t);V,F,p_,q_=m3(f,np.linspace(0,1,9),[0,.06,.07,.5,.93,.94,1.],lambda V:np.tile(up,(len(V),1)));G.append((V,F,np.where(np.isin(q_,(0,1,5,6))[:,None],hx(B2),tono(nrm(V,F),'#8e5420',BR))));G.append((V-up*.006,[q[::-1] for q in F],hx(B3)))
            for k in range(4): p=np.array(f((k+.5)/4,.97));p=p-up*.004;G.append((*aro(p,base(fw),.0135,.0045,10,5),B2));G.append((*tub(spl([p-fw*.006,p+fw*.050+up*.018,p+fw*.098+up*.010,p+fw*.128-up*.020],10),lambda t:.0128*(1-t)**.55+.0006,8,up=tuple(lt),forma=lambda q:(1.25,.7)),'#fff4dc'))
            pon('Zarpa.'+n,*une(G),'coraza',{f'metacarpal2.{n}':.5,'wrist.'+n:.5},imp=JUSTO)
def fiera(col):
    """hombrera: cabeza de tigre de bronce que muerde el brazo izquierdo"""
    n='L';s=1;a,b,w,U=ejes(n);ea=nor(b-a);e=nor(V3(.60,-.78,.10));o=nor(V3(.16,.02,1.));o=nor(o-e*(o@e));x=np.cross(e,o);R=np.stack([x,e,o],1);Es=1.16;X=lambda i,j,k:a+o*.012+ea*.052+(x*i*1.12+e*j*.84+o*k)*Es;H={'shoulder01.L':.35,'upperarm01.L':.65}
    v=Vol(a-[.26,.26,.24],a+[.30,.26,.30],.0052);v.mas(v.ell(X(0,.010,.050),np.array((.112,.108,.092))*Es,R));v.mas(v.ell(X(0,.100,.082),np.array((.062,.078,.044))*Es,R),.04)
    for q in(1,-1):
        v.mas(v.ell(X(q*.034,.150,.074),np.array((.040,.042,.036))*Es,R),.016);v.mas(v.ell(X(q*.088,.040,.026),np.array((.044,.078,.062))*Es,R),.03);v.mas(v.tubo([X(q*.012,.088,.126),X(q*.048,.066,.142),X(q*.092,.022,.128)],[.016,.0225,.014]),.018);v.menos(v.ell(X(q*.046,.094,.112),np.array((.022,.022,.0165))*Es,R),.008)
    v.mas(v.tubo([X(0,.060,.134),X(0,.160,.106)],[.022,.018]),.018);v.menos(v.tubo([a-ea*.14,a+ea*.30],[.100,.092]),.010);v.menos(v.ell(X(0,.150,.010),np.array((.060,.090,.040))*Es,R),.010);V,F=v.malla();N=nrm(V,F);u=(V-a)@R;C=tono(N,'#a85c18','#ec9c30');den=(np.linalg.norm(np.cross(V-a,ea),axis=1)<.1035)|((N@o<-.45)&(u[:,1]>.05)&(u[:,2]<.050));C[den]=hx('#4a1018');pon('Fiera',V,F,C,'coraza',H);G=[];Q=[]
    for q in(1,-1):
        c=X(q*.046,.094,.110);G+=[(*bola(c,(.0195,.0175,.0170),10,16,R),'#ffd23a'),(*bola(c+e*.0145+o*.004,(.0052,.0050,.0135),7,10,R),NE),(*bola(c+e*.0165+o*.009-x*q*.005,(.0040,.0034,.0040),5,8,R),'#ffffff')]
        r0=X(q*.086,-.030,.128);RR=np.stack([x,nor(o+e*.2),nor(e-o*.2)],1);G+=[(*bola(r0,(.040,.042,.018),10,16,RR),'#e08e2a'),(*bola(r0+RR[:,2]*.009,(.026,.028,.014),9,14,RR),'#7a1c24'),(*aro(r0,RR,.039,.0052,20,6),B2)]
        for i,(j,l,g) in enumerate(((.168,.074,.0155),(.120,.034,.0095),(.088,.030,.0085))): p=X(q*(.046+.010*i),j,.046-.008*i);Q.append((*tub(spl([p+o*.010,p-o*l*.5+e*.010,p-o*l-e*.004],8),lambda t:g*(1-t)**.55+.0006,8),'#fff6e0'))
        for i in range(2): p=X(q*(.012+.018*i),.186-.006*i,.044);Q.append((*tub([p+o*.006,p-o*.022],[.0085,.0010],7),'#fff6e0'))
        for P_,g in(([X(q*.018,.020,.150),X(q*.060,-.004,.150),X(q*.112,-.010,.100)],.0110),([X(q*.016,-.040,.150),X(q*.058,-.056,.142),X(q*.106,-.050,.086)],.0115),([X(q*.112,.080,.060),X(q*.124,.040,.056),X(q*.126,-.004,.050)],.0095),([X(q*.104,.082,.028),X(q*.122,.044,.018),X(q*.126,.002,.010)],.0090)): Q.append(pega(v,P_,g,NE,12,.0026,1))
        for i in range(3): Q.append((*tub(spl([X(q*.058,.170-.012*i,.066-.012*i),X(q*.110,.176-.030*i,.076-.022*i),X(q*.150,.150-.040*i,.066-.034*i)],7),lambda t:.0036*(1-.7*t),5),B2))
    for q in(1,-1):
        for P_,g in(([X(q*.010,.100,.150),X(q*.048,.076,.166),X(q*.094,.028,.150)],.0085),([X(q*.070,.110,.070),X(q*.096,.078,.074),X(q*.114,.040,.082)],.0085)): Q.append(pega(v,P_,g,NE,12,.0026,1))
        for i in range(5): z_=.060-.026*i;b_=X(q*(.112-.004*i),.030-.006*i,z_);d_=nor(x*q+o*(.10-.22*i)-e*.25);Q.append(mecha([b_-d_*.012,b_+d_*.030,b_+d_*.058-o*.012],.0200,e,[CR,'#f0d4a0'][i%2],'#ffffff',6,.5,.7,(3,1)))
    G.append((*bola(X(0,.192,.092),(.0230,.0140,.0150),9,14,R),NE))
    for i in(-1,0,1): Q.append(pega(v,[X(i*.020,.052,.140),X(i*.018,.030,.150),X(i*.014,.004,.150)],.0060,NE,8,.0028,2))
    pon('Ornato',*une(G),'coraza',H,imp=JUSTO);pon('ColmillosFiera',*une(Q),'coraza',H,imp=JUSTO)
    # correa cruzada al pecho que la sujeta
    y,zc,L=medidas();G=[];Pp=[SUP(xx*KK,h,.010) for xx,h in((.180,1.00),(.120,.86),(.030,.72),(-.070,.58),(-.150,.45))];G.append((*tub(spl(Pp,26),.0215,8,forma=lambda q:(.32,1.),up=(0,-1,0)),'#4a2418'))
    for t in(.18,.42,.66,.88): p=spl(Pp,26)[int(t*25)];G.append((*bola(p+[0,-.008,0],(.0105,.0080,.0105),6,10),B2))
    pon('Correa',*une(G),'cuero',cerca(TR+['shoulder01.L'],.055),imp=JUSTO)
# ------------------------------------------------ cintura
def cintura(col):
    y,zc,L=medidas();z=zc+L*.10;rx,ry=.186*KK,.160;G=[];ex=lambda V:(V-[0,y,0])*[1,1,0];HC={'root':.5,'spine05':.5}
    for k in range(3): f=lambda u,v:V3(sin(2*pi*u)*(rx+.007*sin(pi*v)),y-.006-cos(2*pi*u)*(ry+.007*sin(pi*v)),z-.050+.032*k+.040*v+.010*(1 if k%2 else -1)*sin(2*pi*u));V,F,p_,q_=m3(f,np.linspace(0,1,37),[0,.5,1.],ex);G.append((V,F,np.array([hx('#140e1c'),hx('#33283e'),hx('#241a30')])[q_]))
    p=V3(.075,y-ry-.016,z);G.append((*bola(p,(.036,.024,.038),9,14),'#33283e'));pon('Cinturon',*une(G),'tela',HC,imp=JUSTO)
    for j,(x0,x1,l) in enumerate(((.092,.128,.30),(.062,.050,.36))):   # puntas del cinturon negro con los danes en oro
        f=lambda u,v:V3(x0+(x1-x0)*v+(u-.5)*(.046+.008*v),y-ry-.030-.030*v+.006*sin(pi*u),z-.010-l*v);H=cads('cn%d'%j,'pelvis',f,[.5],3,c=80,r=.022,k=11);W,iw=tr([0,.62,.67,.73,.78,.84,.89,1.],1);af=lambda V:np.tile([0,-1.,0],(len(V),1));V,F,p_,q_=m3(f,np.linspace(0,1,5),W,af);S=[(V,F,np.array([hx(c) for c in('#2a2034',B2,'#2a2034',B2,'#2a2034',B2,'#2a2034')])[np.array(iw)[q_]])];V,F,_,_=m3(f,np.linspace(0,1,3),np.linspace(0,1,5),af,-.006);S.append((V,F,hx('#120c18')));pon('Dan%d'%j,*une(S),'tela',H,imp=JUSTO)
    # nueve bolas de piedra en una soga, mas caidas por delante
    G=[];K=[];n=9;pt=lambda a:V3(sin(a)*(rx+.054),y-.006-cos(a)*(ry+.056),z-.066-.034*(.5+.5*cos(a))-.010*abs(sin(a)));pon('Soga',*tub([pt(a) for a in np.linspace(0,2*pi,49)],.0150,7,cap=False),'#7a4c28','cuero','root',imp=JUSTO)
    for i in range(n):
        a=2*pi*(i+.5)/n-.12;p=pt(a);r=.0570;V,F=bola(p,(r,)*3,11,18);N=nrm(V,F);V=V+N*(.0024*ruido(V,30,i))[:,None];G.append((V,F,tono(N,GR,G2)));o=nor(V3(sin(a),-cos(a),.06));T=nor(np.cross((0,0,1),o))
        for sg in(1,-1): K.append((*aro(p+T*sg*r*.80,base(T),r*.64,.0066,12,4),B2))
        up=np.cross(o,T)
        for ka,kb,kc in(((-.021,.021),(0,.005),(.021,.021)),((-.017,.0),(0,-.014),(.017,.0)),((-.010,-.019),(0,-.031),(.010,-.019))): K.append((*tub([p+o*np.sqrt(r*r-q[0]**2-q[1]**2)*1.02+T*q[0]+up*q[1] for q in(ka,kb,kc)],.0052,5),B2))
    pon('Bolas',*une(G),'coraza','root',imp=JUSTO);pon('BolasOro',*une(K),'metal','root',imp=JUSTO)
    # medio ladrillo de amuleto en la cadera derecha
    c=V3(-(rx+.050),y-.085,z-.170);vv=Vol(c-.075,c+.075,.0055);R=rot(8,6,24);vv.mas(vv.caja(c,(.024,.050,.032),.004,R));vv.menos(vv.ell(c+R@V3(.004,-.056,.024),(.030,.026,.024)),.006);V,F=vv.malla();pon('Ladrillo',V,F,tono(nrm(V,F),'#8e3a26','#c8603e'),'cuero','root');pon('CuerdaLad',*une([(*tub(spl([c+[0,0,.030],c+[.010,.0,.066],V3(-(rx+.020),y-.075,z-.030)],8),.0065,6),'#d8b878'),(*aro(c,R@rot(90,0,0),.0400,.0058,16,5,ab=(.72,.95)),'#d8b878')]),'tela','root',imp=JUSTO)
# ------------------------------------------------ piernas
def piernas(col):
    y,zc,L=medidas();pantalon(pal(RJ,RJ,RJ,RJ,RJ),[.120,.108,.070],.40,lambda V,N,C:tono(N,'#6e1426',R2),'tela',0.,46,.112,n='Pelvis')
    for s,n in LA:
        h,k,t,U=ejesp(n);fin=k+(t-k)*.30;P=spl([h+[0,0,.03],h+(k-h)*.45+[s*.018,0,0],k+[s*.022,-.004,.03],fin+[s*.014,0,0]],60);nu=41
        def f(u,v_):
            q=2*pi*u;x_=np.clip(v_,0,1)*59;i=min(58,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(v_,[0,.06,.30,.60,.84,.93,1.],[.112,.130,.148,.158,.150,.118,.124]);pl=1+.045*sin(q*9)*sin(pi*min(1,v_*.95));return V3(c[0]+s*cos(q)*r*pl,c[1]+sin(q)*r*pl*1.02,c[2]-.010*sin(pi*v_)-(.012*(1 if int(round(u*40))%2 else -1) if v_>.985 else 0))
        W,iw=tr([0,.895,.935,1.],[11,1,2]);ex=lambda V:(V-[P[30][0],P[30][1],0])*[1,1,0];V,F,p_,q_=m3(f,np.linspace(0,1,nu),W,ex);ce=V3(P[30][0],P[30][1],0);G=[(V,F,np.array([hx(c) for c in(R2,'#e0bc78',RJ)])[np.array(iw)[q_]])]
        # remiendo cosido en una rodilla y garras negras en la otra
        if s>0:
            for i in range(3): G.append(sobre(f,[(-.33+.045*i,.40+.02*i),(-.30+.045*i,.55),(-.29+.045*i,.72-.02*i)],.0130,NE,ce,12,.0050,2))
        else:
            for i in range(4):
                G.append(sobre(f,[(-.10+.02*i,.52+.085*i),(-.20,.545+.085*i),(-.33,.50+.085*i)],.0125,NE,ce,12,.0050,1));G.append(sobre(f,[(.14,.56+.085*i),(.05,.585+.085*i),(-.03,.55+.085*i)],.0110,NE,ce,12,.0050,1))
        V,F,_,_=m3(f,np.linspace(0,1,21),np.linspace(.80,1,4),ex,-.006);G.append((V,F,hx(R3)));pon('Pantalon.'+n,*une(G),'tela',cerca(U,.05),imp=JUSTO)
        v,_=miembro('PiernaB.'+n,[k+(t-k)*.05,k+(t-k)*.35,k+(t-k)*.7,t+[0,0,-.02]],[.074,.078,.060,.052],lambda V,N,t_:tono(N,PA,PB),'piel',[U[2],U[3]],.05);G=[];d=nor(t-k);B=base(d)
        for i,q_ in enumerate((.42,.56,.70)):
            c=k+(t-k)*q_
            for sg in(1,-1): G.append(pega(v,[c+(B[:,0]*cos(a_)+B[:,1]*sin(a_))*.080+d*.016*sin((a_-1.6)*1.4)*sg for a_ in np.linspace(1.6 if sg>0 else 1.4,1.6+2.4*sg,6)],.0100,NE,12,.0020,1))
        pon('TatuajePierna.'+n,*une(G),'piel',[0][0:0] or cerca([U[2],U[3]],.05),imp=JUSTO);G=[]
        for k_ in range(4): c=t+d*(-.040+.0165*k_);G.append((*aro(c,base(d),.0590-.0010*k_,.0105,18,6),['#e8cc90','#c8a868'][k_%2]))
        pon('CuerdaTob.'+n,*une(G),'tela',{U[3]:.6,'foot.'+n:.4},imp=JUSTO)
        pata(n,s,pal(PA,PA,PB,PB,PB),dedos_=tuple((s*q[0]*s,q[1],q[2]) for q in((-.050,-.172,.0265),(-.011,-.184,.0190),(.017,-.178,.0180),(.042,-.165,.0168),(.063,-.146,.0155))),ancho=1.02,talon=.046,mat='piel',fc=lambda V,N,C:tono(N,PA,PB),garra=None,cana=.04)
PARTES=[cara,melena,torso,brazos,fiera,cintura,piernas]
TRIS.update(PiernaB=700)
