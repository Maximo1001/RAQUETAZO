from kit import *
import lib
# Murci, mayordomo del castillo, desde cero: murcielago estirado de orejas enormes y monoculo. Las alas plegadas son los faldones del frac, con el forro carmesi,
# pechera almidonada, chaleco a rayas, polainas, manojo de llaves, pano al brazo, plumero para las armaduras y una frasca de zumo de tomate (siempre es tomate).
KC=1.42
BASE=dict(g='m',edad=.5,piel='#6d5a94',piel2='#352a52',mus=.30,peso=.06,pier=.72,hom=.12,cint=.38,H=.295,mano=.62,carisma=dict(cab=KC,baja=.0,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.16,pierna=1.,pie=1.10))
TOPE=92000
TRIS=dict(cenidoCuello=1000,Cabeza=6000,Mandibula=700,Frac=2200,Frente=1100,Mano=1300,Zapato=1300,Pelvis=600)
PA,PB='#4a3c70','#8f7cbc';PM,PC='#c9bce4','#ece4fa';NE,N2,N3='#1a1630','#2c264c','#4a4278';RO,R2,R3='#c8283e','#7c1428','#f2586a';BL,B2,B3='#fdfbff','#d5cfe6','#a49cc4';OR,ON,OC='#f2bd48','#9e681c','#ffe9a4';RS,RD='#f0909c','#a83c5c';GR,G2='#8c86a8','#5a5478';PL,P2='#dfe5f2','#8a92ae';TM='#e8402c'
GESTOS=lambda:dict(man=E(0,-.030,.086),par=E(0,-.06,.16))
# ------------------------------------------------ cabeza
def cara(col):
    global VH;CFG['O']=CFG['O']+[0,-.002,-.014];cabk(KC);O=CFG['O'];VH=v=Vol(E(-.130,-.160,.015),E(.130,.130,.285),.0029)
    v.mas(v.ell(E(0,.012,.172),(.094,.092,.078)));v.mas(v.ell(E(0,-.018,.118),(.074,.074,.052)),.040)
    for s in(1,-1):
        v.mas(v.ell(E(s*.056,-.038,.124),(.040,.042,.034)),.026);v.mas(v.ell(E(s*.0200,-.094,.1140),(.0290,.0270,.0230)),.014);v.mas(v.tubo([E(s*.016,-.080,.196),E(s*.044,-.078,.206),E(s*.074,-.046,.204)],[.0085,.0125,.0090]),.022)
    v.mas(v.tubo([E(0,-.070,.182),E(0,-.096,.156),E(0,-.112,.140)],[.0180,.0170,.0170]),.018);v.menos(v.tubo([E(0,-.132,.122),E(0,-.126,.096)],[.0024,.0030]),.005)
    V,F=v.malla();N=nrm(V,F);q=V-O;x,y,z=q.T;ax=np.abs(x);C=tono(N,PA,PB);C=mix(C,tono(N,'#a090cc',PC),ss(-.074,-.100,y)*ss(.146,.128,z));C=mix(C,tono(N,'#9484c0',PM),np.exp(-(((ax-.046)/.030)**2+((z-.212)/.010)**2))*(y<-.03)*.7);pon('Cabeza',V,F,C,'piel','head')
    ojos_dib(v,[(E(s*.0480,-.0770,.1660),(s*.44,-.90,.08),s) for s in(1,-1)],.0385,.280,lambda V,N:tono(N,PA,PB),caja=(1.12,.98),ojo=('#8a3a08','#ffb028','#fff0a0'),blanco='#fffbea',ab=.62,baja=.70,inc=.018,R=.080,pest=.9,parpado='#a83c5c',ceja='#1a1630',cg=.021,cy=.548,cl=.170,cx=.080,ct=.040,ca=.036,tinta='#100c20',linea='#8a78b4',pliegue='#9a88c4',ojeras=1)
    # nariz de hoja, boca y colmillos
    G=[];nz=Vol(E(-.030,-.150,.115),E(.030,-.090,.185),.0017);nz.mas(nz.ell(E(0,-.126,.1400),(.0195,.0100,.0100)));nz.mas(nz.tubo([E(0,-.124,.144),E(0,-.112,.168)],[.0100,.0028]),.006)
    for s in(1,-1): nz.menos(nz.ell(E(s*.0085,-.1355,.1385),(.0042,.0050,.0032)),.002)
    V,F=nz.malla(1);G.append((V,F,tono(nrm(V,F),RD,RS)))
    for s in(1,-1):
        G.append((*tub(spl([E(0,-.1235,.1180),E(s*.010,-.1225,.1050),E(s*.026,-.1160,.1020),E(s*.042,-.0980,.1100)],10),lambda t:.0022*(1-.5*t),6),NE));G.append((*tub([E(s*.0170,-.1165,.1060),E(s*.0176,-.1200,.0880)],[.0052,.0006],7),'#ffffff'))
    pon('Hocico',*une(G),'coraza','head',imp=JUSTO)
    j=Vol(E(-.060,-.130,.030),E(.060,.030,.115),.0026);j.mas(j.tubo([E(0,-.012,.092),E(0,-.056,.086),E(0,-.080,.0880)],[.034,.0255,.0175]));j.menos(j.tubo([E(0,-.038,.109),E(0,-.108,.100)],[.018,.012]),.004);V,F=j.malla();pon('Mandibula',V,F,tono(nrm(V,F),'#a090cc',PC),'piel','head',gesto=('man',1.));pon('Boca',*une([(*bola(E(0,-.066,.0935),(.0185,.030,.0045),7,14),'#5c1428'),(*bola(E(0,-.078,.0950),(.0110,.022,.0035),6,10),RS)]),'piel','head',gesto=('man',1.),imp=JUSTO)
    # orejas enormes: concha con pliegues por dentro
    for s,n in LA:
        b=E(s*.060,.018,.214);t_=E(s*.186,.026,.392);ax_=t_-b;L=np.linalg.norm(ax_);d=ax_/L;xx=nor(np.cross((0,-1,0),d))*s;W_=lambda t:np.interp(t,[0,.10,.32,.58,.82,1.],[.044,.066,.080,.058,.026,.002])
        def g(u,t,o=0.): k=2*u-1;w=W_(t);return b+d*L*t+xx*k*w*1.0+V3(0,-1,0)*(.030*(k*k)*(1-.5*t)*1.0-.012*(1-k*k)-.018*t*t+o)
        T=np.linspace(0,1,17);Fz=lambda V:np.tile([0,-1.,0],(len(V),1));G=[];U,iu=tr([0,.10,.90,1.],[1,8,1],.004);V,F,p,q=m3(lambda u,t:g(u,t,.0),U,T,Fz);iu=np.array(iu);G.append((V,F,mix(np.tile(hx(RD),(len(V),1)),hx(RS),ss(.05,.75,T[q]))*np.where((iu[p]==1)[:,None],1.,.62)));V,F,_,_=m3(lambda u,t:g(u,t,-.0100*(1-(2*u-1)**4)),np.linspace(0,1,11),T,lambda V:-Fz(V));G.append((V,F,tono(nrm(V,F),PA,PB)))
        G.append((*tub([g(0,t) for t in T]+[g(1,t) for t in T[::-1][1:]],.0050,7),PB))
        for i in range(5): t=.16+.14*i;G.append((*tub([g(u,t+.05*abs(2*u-1),.0022) for u in np.linspace(.20,.80,7)],lambda q_:.0034*sin(pi*(.15+.7*q_)),5),RD))
        for i in range(4): G+=hoja_(g(.30+.13*i,.03,.004),d+V3(s*(.1*i-.15),-.15,0),(0,-1,0),.050-.004*i,.0070,PC,PM,-.06,False,5)
        pon('Oreja.'+n,*une(G),'piel','head',imp=JUSTO)
        G=[]   # patillas de caballero
        for i in range(5): G+=hoja_(E(s*(.082-.005*i),-.018+.013*i,.138-.015*i),V3(s*1.,.10,-.30-.22*i),(s*.4,-1,.2),.062-.005*i,.0165,[PM,PC][i%2],None,.12,True,6)
        pon('Patillas.'+n,*une(G),'pelo','head',imp=JUSTO)
    # pelo engominado con pico de viuda
    G=[]
    for i in range(11):   # hacia atras, con el pico en medio
        x0=(i-5)*.0155;ti=.60+.030*abs(i-5)**1.2-(.24 if i==5 else .07 if abs(i-5)==1 else 0);P=[]
        for th in np.linspace(ti,2.75,8): e=nor(V3(x0*(9.5+2*sin(th)),-cos(th),sin(th)));P.append(corte(v,E(0,.012,.168)+e*.19,E(0,.012,.168)+e*.02)+e*(.003+.007*sin(pi*(th-ti)/2.3)))
        G.append(guedeja(P,.0185,3,18,(NE,N2,'#6a5fa8'),.46,.12,.62,up=(0,0,1)))
    for s in(1,-1): G.append(guedeja([E(s*.020,-.0885,.1975+.004*(s>0)),E(s*.044,-.0880,.2110+.006*(s>0)),E(s*.068,-.0660,.2130+.006*(s>0)),E(s*.084,-.0440,.2060+.004*(s>0))],.0078,4,12,(NE,N2,'#6a5fa8'),.75,.12,.70,up=(0,-1,.2)))
    pon('Pelo',*une(G),'pelo','head',imp=JUSTO)
    # monoculo con cadena
    p=E(.0485,-.1080,.1640);n_=nor(V3(.40,-.92,.06));R=base(n_);G=[(*aro(p,R,.0345,.0046,30,8),OR),(*aro(p+n_*.002,R,.0300,.0016,28,5),OC),(*bola(p+R[:,0]*.0345*0+V3(.030,.012,-.020),(.0060,)*3,6,9),OR)];q=[p+V3(.030,.012,-.020),E(.094,-.066,.100),E(.092,-.040,.040),E(.070,-.030,.010)];S=spl(q,26);G+=[(*bola(k,(.0030,)*3,4,6),[OR,OC][i%2]) for i,k in enumerate(S)];pon('Monoculo',*une(G),'metal','head',imp=JUSTO)
# ------------------------------------------------ frac
SEC=((1.0,.126,.080,.004,.062),(.82,.142,.100,-.006,.086),(.58,.120,.090,-.002,.080),(.32,.108,.082,0,.085),(.06,.120,.096,0,.090))
ab_=lambda t:np.interp(t,[0,.26,.45,.75,1.0,1.12],[.128,.100,.060,.056,.060,.056])
def torso(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;v=Vol((-.27,y-.21,zc-.13),(.27,y+.19,z1+.12),.0046)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.055)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.05,y+.002,z1+.006),a+[-s*.026,0,.004]],[.048,.048]),.045)
    SUP,RAD=medidas_v(v,y,zc,L);V,F=v.malla();N=nrm(V,F);t=(V[:,2]-zc)/L;ax=np.abs(V[:,0]);cen=((V[:,1]<y-.01)&(ax<ab_(t)+.010))|((V[:,2]>z1+.028)&(ax<.066));H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05);C=tono(N,NE,N2);ch=tono(N,R2,RO);cam=(ax<.004+.16*np.clip(t-.56,0,1))&(t>.56);ch[cam]=tono(N,B2,BL)[cam];ch[V[:,2]>z1]=tono(N,B2,BL)[V[:,2]>z1];C[cen]=ch[cen];V=V+N*(.0120*~cen)[:,None];lados(V,F,cen,'Frente','Frac',C,'tela','tela',H,RO,N2);cuello(.0480,.0430,PA,PB,nuez=0,musc=.6,trap=.060);ex=lambda V:np.tile([0,-1.,0],(len(V),1));G=[];M=[]
    # pechera plisada con botones de perla
    for i in range(-3,4):
        P=[(i*.0125,h) for h in np.linspace(.60+.055*abs(i),1.02,8)];G.append((*tub([SUP(x,h,.0030) for x,h in P],.0024,4),B3 if i%2 else B2))
    for h in(.70,.79,.88): M.append((*bola(SUP(0,h,.0060),(.0068,.0042,.0068),6,10),PL))
    # chaleco: rayas, escote con vivo, botones y cadena
    for s in(1,-1):
        for x in(.014,.030,.046): G.append((*tub([SUP(s*x,h,.0032) for h in np.linspace(.12,.52 if x<.02 else .60+.08*(x>.04),6)],.0019,4),R3))
        G.append((*tub([SUP(s*(.004+.16*max(0,u-.56)),u,.0058) for u in np.linspace(.54,.92,9)],.0052,6),OC));G.append(rollo([SUP(s*.004,.085,.006),SUP(s*.040,.110,.006),SUP(s*.080,.170,.006)],.0052,OC,6,8))
    for i in range(4): M.append((*bola(SUP(0,.49-.105*i,.0075),(.0085,.0050,.0085),6,10),OR))
    P=[SUP(0,.285,.012),SUP(.022,.22,.013),SUP(.048,.21,.013),SUP(.062,.25,.010)];M+=[(*tub(spl(P,14),.0027,5),OC)]
    # solapas de raso y canto del frac
    for s in(1,-1):
        f=lambda u,w:SUP(s*(ab_(1.04-.60*u)-.004+w*float(np.interp(u,[0,.15,.42,.48,.56,1.],[.034,.056,.074,.048,.060,.012]))),1.04-.60*u+.050*w*float(np.interp(u,[0,.34,.44,.50],[0,.2,1.,0])),.0180+.0060*sin(pi*w));W,iw=tr([0,.88,1.],[3,1]);V,F,_,q=m3(f,np.r_[np.linspace(0,.40,8),.42,.45,.48,.52,.56,np.linspace(.64,1,5)],W,ex);G.append((V,F,np.array([hx(N3),hx('#7a6ec0')])[np.array(iw)[q]]));G.append((*tub([SUP(s*(ab_(h)+.006),h,.0150) for h in np.linspace(.44,.06,9)],.0056,6),N3))
        for h in(.40,.28,.16): M.append((*bola(SUP(s*(ab_(h)+.026),h,.0175),(.0098,.0055,.0098),6,10),OR))
    # panuelo de bolsillo y rosa seca
    p=SUP(.100,.80,.0200);G+=[h for a in(-.35,0,.35) for h in hoja_(p,V3(a,-.1,1),(0,-1,.1),.036,.0125,BL,B2,0,False,4)];p=SUP(-.098,.86,.0260);o=nor(V3(-.3,-1,.2));G+=[(*bola(p,(.0135,.0110,.0135),8,12),RO),espiral_(p+o*.009,o,.0105,.0030,1.6,R2,1,5)]+hoja_(p,V3(-.7,-.2,-1),o,.030,.0085,'#4a8a5a','#2c5c3c',0,True,5);pon('Pechera',*une(G),'tela',H,imp=JUSTO);pon('BotonesF',*une(M),'metal',H,imp=JUSTO)
    # cuello de puntas y pajarita
    fc=lambda q,w,o=0.:V3(sin(q)*(.0600+.004*w+o),y-.004-cos(q)*(.0600+.004*w+o),z1+.022+.058*w-.014*cos(q));W=[0,.5,1.];U=np.linspace(.30,2*pi-.30,29);G=[]
    for o,sg in((.0035,1),(-.0025,-1)): V,F,_,_=m3(lambda q,w:fc(q,w,o),U,W,lambda V:sg*(V-[0,y,0])*[1,1,0]);G.append((V,F,hx(BL if sg>0 else B2)))
    G.append((*tub([fc(q,1.) for q in U],.0042,6),BL))
    for s in(1,-1): a=fc(s*.30,1.) if s>0 else fc(2*pi-.30,1.);b=fc(s*.62,1.) if s>0 else fc(2*pi-.62,1.);c=V3(s*.050,y-.094,z1+.040);V=np.array([a,b,c]);G.append((np.vstack([V,V+[0,.002,0]]),[(0,1,2)] if np.cross(b-a,c-a)[1]<0 else [(2,1,0)],hx(BL)))
    pon('CuelloP',*une(G),'tela',{'spine01':1.},imp=JUSTO);kn=V3(0,y-.082,z1+.024);G=[]
    for s in(1,-1):
        f=lambda u,w:kn+V3(s*(.006+.066*u),-.010*sin(pi*u)-.006*(1-u),(w-.5)*(.020+.046*u**1.2)+.004*sin(w*pi*4)*u);W,iw=tr([0,.12,.88,1.],[1,3,1])
        for o in(1,-1): V,F,_,q=m3(lambda u,w:f(u,w)+V3(0,-.006*o*(1-(2*w-1)**2)*sin(pi*min(1,u*1.1+.1)),0),np.linspace(0,1,7),W,lambda V:np.tile([0,-1.*o,0],(len(V),1)));G.append((V,F,np.array([hx(c) for c in(R2,RO,R2)])[np.array(iw)[q]]))
    G+=[(*bola(kn+[0,-.008,0],(.0125,.0115,.0145),8,12),R3)];pon('Pajarita',*une(G),'tela',{'spine01':1.},imp=JUSTO)
def alas(col):
    """alas de murcielago plegadas: hacen de faldones del frac"""
    y,zc,L=medidas();z1=zc+L;zt=hue('foot.L',0)[2]
    for s,n in LA:
        top=lambda u:V3(s*(.012+.150*u**.8),y+.118-.066*u**1.5,z1-.030-.055*sin(pi*u*.5)-.02*u);la=(z1-zt)*.80;hem=lambda u:1.-.115*abs(sin(pi*u*3))**.8-.10*u
        def f(u,v,o=0.): a=v*hem(u);p=top(u);q=V3(s*(.020+.255*u),y+.150-.150*u**1.7,z1-la);k=a**.85;m=p*(1-k)+q*k;r=.026*sin(pi*u*3)**2*sin(pi*min(1,v*1.1+.08));n_=nor(V3(s*(.15+1.0*u),1.-.55*u,0));return V3(m[0],m[1],z1-.03-(z1-.03-m[2]))+n_*(o-r+.030*sin(pi*min(1,v))*(1-u*.4))
        us=[0.,1/3,2/3,1.];H=('cads',[cadena(f'al{n}{i}_','spine02',[f(u,v) for v in np.linspace(0,1,5)],r=.034,g=5,k=18,kf=.6,d=.86,c=60)[1] for i,u in enumerate(us)]);fu=lambda V:np.stack([s*(.15+(V[:,0]*s)*4),np.ones(len(V))*.8,0*V[:,0]],1);W,iw=tr([0,.93,1.],[11,1]);U=np.linspace(0,1,25);V,F,_,q=m3(lambda u,v:f(u,v,.0040),U,W,fu);G=[(V,F,np.array([hx(N2),hx(N3)])[np.array(iw)[q]])];V,F,_,q=m3(lambda u,v:f(u,v,-.0040),U,W,lambda V:-fu(V));G.append((V,F,np.array([hx(RO),hx(R3)])[np.array(iw)[q]]))
        for i,u in enumerate(us): P=[f(u,v,.007) for v in np.linspace(0,1.,12)];G.append((*tub(P,lambda t:.0095*(1-.60*t),8),PA if i in(1,2) else PB));e=nor(P[-1]-P[-2]);G.append((*tub([P[-1]-e*.004,P[-1]+e*.018,P[-1]+e*.032],[.0062,.0045,.0006],6),PL))
        for u0 in(1/6,.5,5/6):
            for v0 in(.35,.60): G.append((*tub([f(u0-1/6*.92,v0-.05,.0055),f(u0,v0+.03,.0055),f(u0+1/6*.92,v0-.05,.0055)],.0020,4),'#6a5fa8'))
        G.append((*tub([f(u,1.) for u in np.linspace(0,1,37)],.0042,6),N3));pon('Ala.'+n,*une(G),'tela',H,imp=JUSTO)
        # codo del ala con garra, por encima del hombro
        P=spl([f(0,.02,.004)+[0,.004,0],V3(s*.075,y+.150,z1+.030),V3(s*.150,y+.140,z1+.140),V3(s*.205,y+.105,z1+.090),V3(s*.200,y+.080,z1-.060)],24);V,F=tub(P,lambda t:.0195*(1-.45*t),9);G=[(V,F,tono(nrm(V,F),PA,PB))];p=P[13];G+=[(*bola(p,(.0215,)*3,8,12),PB),(*tub(spl([p,p+V3(s*.012,-.006,.040),p+V3(s*.040,-.020,.058),p+V3(s*.056,-.032,.040)],9),lambda t:.0105*(1-t)**.7+.0006,7),PL),(*aro(P[8],base(P[9]-P[7]),.0225,.0060,16,6),OR)];a,b=P[13:],None
        mz=lambda u,v:P[int(round(4+19*u))]*(1-v)+(f(min(1,u*1.0),.10,.002))*v;V,F,_,_=m3(mz,np.linspace(0,1,20),np.linspace(0,1,4),lambda V:np.tile([0,1.,0],(len(V),1)));G+=[(V,F,hx(N2)),(V-[0,.003,0],[q_[::-1] for q_ in F],hx(RO))];pon('Codo.'+n,*une(G),'piel',{'spine02':.45,'spine01':.55},imp=JUSTO)
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);d=nor(w-b);B1=base(d);Lf=np.linalg.norm(w-b);manga_(n,s,[.056,.062,.056,.050,.050,.052,.049],[0,.30,.45,.55,.66,.80,.90,.93,1.],[N2]*6+[OR,N2],fin=.84,dentro=NE,cae=.0,nu=33,pliegue=.030,np_=5,mez=.90);G=[];cb=lambda u,t,o=0.:b+d*Lf*(.82+.16*t)+(B1[:,0]*cos(2*pi*u)+B1[:,1]*sin(2*pi*u))*(.0425+.004*t+o);ex=lambda V:V-(b+d*((V-b)@d)[:,None]);V,F,_,_=m3(cb,np.linspace(0,1,23),[0,.5,1.],ex);G+=[(V,F,hx(BL)),(*tub([cb(u,1.,-.001) for u in np.linspace(0,1,23)],.0048,6,cap=False),B2)];o=nor(V3(s*.8,.4,-.2)-d*(V3(s*.8,.4,-.2)@d));p=b+d*Lf*.915+o*.047;G.append((*bola(p,(.0085,)*3,6,10),RO));G.append((*aro(p-o*.002,base(o),.0085,.0026,14,5),OR));pon('Puno.'+n,*une(G),'tela',{U[3]:.75,'wrist.'+n:.25},imp=JUSTO)
        for k in range(3): p=b+d*Lf*(.62+.07*k)+nor(V3(s*.6,.7,0)-d*(V3(s*.6,.7,0)@d))*.0525;pon('BotM%d.%s'%(k,n),*bola(p,(.0068,)*3,6,9),OR,'metal',U[3],imp=JUSTO)
        DE=mano(n,.0130,lambda V,N:tono(N,B2,BL),'tela',(.0275,.0215),h=.0027);k3=DE[2][0];k2=DE[1][0];k5=DE[4][0];dd=nor(k3-w);kk=nor((k5-k2)-dd*((k5-k2)@dd));nn=nor(np.cross(dd,kk));nn=nn if nn@(DE[2][3]-DE[2][0])<0 else -nn;c=w*.50+k3*.50;pon('Costuras.'+n,*une([(*tub([c+kk*x-dd*.018+nn*(.0215-.6*abs(x)*.12),c+kk*x*1.1+dd*.022+nn*(.0205-.6*abs(x)*.12)],.0019,4),B3) for x in(-.013,0,.013)]),'tela','wrist.'+n,imp=JUSTO)
        if s<0:   # pano de servir en el antebrazo
            m=b+d*Lf*.48;o=V3(0,0,1);x=nor(np.cross(d,o));cl=lambda u,v:m+d*(u-.5)*.115+(x*sin((v-.5)*2.2)*.062+o*cos((v-.5)*2.2)*.058 if abs(v-.5)<.5 else 0)
            f=lambda u,v:m+d*(u-.5)*(.120+.01*v)+x*(.060+.010*sin(u*9)*v)+V3(0,0,.020-.125*v);g=lambda u,v:m+d*(u-.5)*(.120+.01*v)-x*(.060+.010*sin(u*9+2)*v)+V3(0,0,.020-.095*v)
            V,F,_,_=m3(lambda u,t:m+d*(u-.5)*.120+x*cos(pi*t)*.060+V3(0,0,.020+.044*sin(pi*t)),np.linspace(0,1,5),np.linspace(0,1,9),lambda V:np.tile([0,0,1.],(len(V),1)));pon('PanoA',V,F,BL,'tela',U[3],imp=JUSTO)
            tira_fija('PanoB',U[3],f,[0,.66,.74,.82,.90,1.],[BL,RO,BL,RO,BL],x);tira_fija('PanoC',U[3],g,[0,.60,.70,.80,.90,1.],[BL,RO,BL,RO,BL],-x)
# ------------------------------------------------ piernas y trastos
def piernas(col):
    y,zc,L=medidas();pantalon(pal(NE,NE,N2,N2,N2),[.054,.062,.056],.40,lambda V,N,C:tono(N,'#2e2a48','#4a4568'),'tela',0.,46,.050,n='Pelvis')
    for s,n in LA:
        h,k,t,U=ejesp(n);P=spl([h+[0,0,.02],h+(k-h)*.5+[s*.004,0,0],k,k+(t-k)*.5+[s*.002,.004,0],t+[0,.004,.012]],60)
        def f(u,v,o=0.): q=2*pi*u;x_=np.clip(v,0,1)*59;i=min(58,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(v,[0,.15,.48,.75,.95,1.],[.058,.072,.056,.053,.056,.054])*(1+.010*sin(v*40))+o;return V3(c[0]+s*cos(q)*r,c[1]+sin(q)*r*1.02,c[2])
        m=22;Uu,iu=tr(np.sort(np.r_[np.arange(m)/m,np.arange(m)/m+.62/m,1.]),[1]*(2*m),.0004);iu=np.array(iu);V,F,p,q=m3(f,Uu,np.linspace(0,1,17),fuera_((P[30][0],P[30][1],0)));G=[(V,F,np.array([hx(G2),hx('#38345a')])[iu[p]%2]),(*tub([f(.0,v,.003) for v in np.linspace(.03,.97,14)],.0048,5),NE),(*tub([f(u,1.) for u in np.linspace(0,1,25)],.0055,6,cap=False),NE)];pon('Pantalon.'+n,*une(G),'tela',cerca(U,.05),imp=JUSTO)
        # zapato de charol con polaina
        f0=hue('foot.'+n,0);x0,y0=f0[0],f0[1];HF=cerca([U[3],'foot.'+n],.03);v=Vol((x0-.09,y0-.225,-.006),(x0+.09,y0+.12,f0[2]+.07),.0042);v.mas(v.tubo([t+[0,.010,.022],f0+[0,.012,.012],V3(x0,y0+.012,.056)],[.041,.043,.046]));v.mas(v.ell((x0,y0-.030,.050),(.042,.088,.042)),.028);v.mas(v.ell((x0+s*.003,y0-.128,.042),(.043,.078,.032)),.026);v.y(v.plano((0,0,.020),(0,0,-1)),.004);V,F=v.malla();N=nrm(V,F);C=tono(N,NE,'#3c3668');po=(V[:,1]>y0-.080-.55*(V[:,2]-.05))&(V[:,2]>.026);C[po]=tono(N,B2,BL)[po];C[(~po)&(N[:,2]>.80)&(V[:,1]<y0-.12)]=hx('#8f86d0');pon('Zapato.'+n,V,F,C,'cuero',HF);G=[]
        for i in range(4): z=.040+.020*i;p=corte(v,V3(x0+s*.12,y0-.018+.006*i,z),V3(x0,y0-.018+.006*i,z));G.append((*bola(p,(.0062,)*3,6,9),OR))
        so=lambda q,z,o:V3(x0+s*.003*(cos(q)>0)+sin(q)*(.044+o),y0-.056-cos(q)*(.146+o),z);nq=32;Q=np.linspace(0,2*pi,nq+1);V,F,_,_=m3(lambda u,z:so(2*pi*u,z,.003),Q/(2*pi),[.002,.022],fuera_((x0,y0-.05,0)));G.append((V,F,hx('#2a1a24')))
        for z,w in((.002,-1),(.022,1)): V=np.array([so(q,z,.003) for q in Q[:-1]]+[V3(x0,y0-.05,z)]);F=[(i,(i+1)%nq,nq) for i in range(nq)];F=F if nrm(V,F)[nq][2]*w>0 else [a[::-1] for a in F];G.append((V,F,hx('#2a1a24')))
        G.append((*tub([V3(x0-.044,y0-.030,.026),V3(x0,y0-.030,.018),V3(x0+.044,y0-.030,.026)],.0045,5),NE));pon('Suela.'+n,*une(G),'cuero','foot.'+n,imp=JUSTO)
def trastos(col):
    y,zc,L=medidas();HC={'root':.7,'spine05':.3}
    # manojo de llaves del castillo
    p=V3(.128,y-.085,zc+L*.04);W=cadena('llav','root',[p,p+[.018,-.01,-.055],p+[.022,-.012,-.115],p+[.022,-.012,-.190]],r=.03,g=8,k=13,kf=.6,d=.88,c=70);c=p+[.021,-.012,-.085];G=[(*tub([p,p+[.018,-.010,-.048]],.0036,5),OC),(*aro(c,FRONTAL@rot(0,25,0),.0360,.0044,26,7),PL)]
    for i,a in enumerate((-.75,-.25,.25,.75)):
        d=V3(sin(a)*.8,-.05+.05*i,-cos(a));q=c+V3(sin(a)*.036,-.002*i,-cos(a)*.036);l=.085+.012*(i%2);k=[OR,PL,'#c87a4a',OR][i];x=nor(np.cross(d,(0,1,0)));G+=[(*aro(q+d*.016,FRONTAL,.0140,.0040,14,6),k),(*tub([q+d*.028,q+d*(.028+l)],.0046,7),k),(*bola(q+d*.034,(.0072,)*3,5,8),k)]+[(*tub([q+d*(.020+l-.018*j),q+d*(.020+l-.018*j)+x*(.018-.004*j)],[.0050,.0050],5),k) for j in range(2)]
    pon('Llaves',*une(G),'metal',W,imp=JUSTO)
    # frasca de zumo de tomate con su apio
    p=V3(-.142,y-.066,zc+L*.05);c=p+[-.030,-.014,-.085];W=cadena('fras','root',[p,c+[0,0,.03],c-[0,0,.03],c-[0,0,.09]],r=.04,g=8,k=14,kf=.6,d=.88,c=70);G=[torno(c,[(0,-.056),(.034,-.056),(.046,-.044),(.048,-.018),(.046,.004)],None,22,cols=['#8c1c14','#8c1c14','#b8281c',TM,TM]),torno(c,[(.046,.0045),(.038,.024),(.018,.038),(.0165,.056),(.022,.060),(.022,.066),(.014,.067)],None,22,cols=['#ff7a58','#e8f4ff','#cfe6f8','#e8f4ff','#ffffff','#e8f4ff','#a8c8e0']),(*tub([c+[.030,-.034,-.036],c+[.032,-.037,-.004]],[.0030,.0042],5),'#ffb09c')]
    G+=[(*tub([c+[.004,0,.050],c+[.014,.004,.108]],[.0066,.0052],7),'#8ed05a')]+[h for a in(-.6,0,.6) for h in hoja_(c+[.014,.004,.104],V3(a,.1,1),(0,-1,0),.036,.0100,'#5cae3c','#3c7a2c',.05,True,4)];o=V3(-.35,-.94,0);RR=np.stack([V3(-o[1],o[0],0),V3(0,0,1),o],1);G+=[(*bola(c+o*.044-[0,0,.018],(.0230,.0230,.0050),8,16,RR),BL),(*bola(c+o*.0485-[0,0,.020],(.0125,.0115,.0040),7,12,RR),TM)]+hoja_(c+o*.0520-[0,0,.010],V3(.3,-.2,1),o,.011,.0050,'#5cae3c','#3c7a2c',0,False,4)+[(*aro(c+[0,0,.046],np.eye(3),.0195,.0042,16,6),OR),(*tub([p,c+[0,.004,.048]],.0036,5),OC)];pon('Frasca',*une(G),'coraza',W,imp=JUSTO)
    # plumero cruzado a la espalda
    HS={'spine02':.8,'spine03':.2};a=V3(.150,y+.150,zc+L*.10);d=nor(V3(-.52,.14,1));b=a+d*.40;G=[(*tub([a-d*.06,a+d*.05],[.0135,.0120],9),'#7a4226'),(*tub([a+d*.05,b],.0085,8),'#a8602f'),(*bola(a-d*.064,(.0165,)*3,7,11),OR),(*aro(a+d*.05,base(d),.0125,.0046,14,6),OR),(*tub([b-d*.012,b+d*.026],[.0150,.0220],10),OR)];x,yy,_=ejesN(d);pon('PlumeroM',*une(G),'cuero',HS,imp=JUSTO);G=[]
    for j,(m,l,ab) in enumerate(((11,.150,1.05),(9,.165,.62),(6,.175,.22))):
        for i in range(m): q=2*pi*(i+.5*(j%2))/m;e=x*cos(q)+yy*sin(q);G+=hoja_(b+d*.022+e*.012,d*cos(ab)+e*sin(ab),e*cos(ab)-d*sin(ab)*.6,l,.0300,['#ff9a3c','#ffb95e'][(i+j)%2],None,.30,True,6,'#fff0c8')
    pon('Plumero',*une(G),'pelo',HS,imp=JUSTO)
PARTES=[cara,torso,alas,brazos,piernas,trastos]
