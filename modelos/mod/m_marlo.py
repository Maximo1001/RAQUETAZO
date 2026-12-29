from kit import *
# El Buzo: lleva el fondo del mar encima. Botellas de laton con manometro, manguera, un pulpo que se le ha encarinado y el cofre en una red.
TOPE=15000;CARISMA={'cab':1.10,'pecho':[1.12,1.10],'brazo':1.12,'mano':1.22,'pierna':1.10,'pie':1.30}
OR,ON,CU='#e8a83c','#9c6420','#c8743c'
def botellas(col):
    G=[];pr=[(.010,-.165),(.046,-.150),(.058,-.120),(.060,.095),(.050,.130),(.024,.150),(.016,.156),(.016,.182),(.026,.186),(.026,.200),(0,.202)];cs=[ON,CU,OR,OR,OR,OR,ON,ON,CU,CU,CU]
    for s in(1,-1):
        c=bk(s*.066,.56,.060);G.append(torno(c,pr,m=22,cols=cs))
        for z in(-.085,.055): G.append((*aro(c+[0,0,z],np.eye(3),.0610,.0075,26,8),ON))
        for i in range(8): a=2*pi*i/8;G.append((*bola(c+V3(cos(a)*.064,sin(a)*.064,-.085),.0060,5,7),OR))
    c=bk(0,.92,.070);G.append((*tub(spl([bk(.066,.56,.060)+[0,0,.195],c+[.03,0,.045],c+[0,0,.05],c+[-.03,0,.045],bk(-.066,.56,.060)+[0,0,.195]],18),.0115,9),CU));R=base(V3(0,1,0));m=bk(0,.62,.130);G.append((*tub([m-[0,.015,0],m+[0,.006,0]],[.036,.034],24),OR));G.append((*tub([m+[0,.006,0],m+[0,.0085,0]],[.029,.029],22),'#fbf0dc'));G.append((*tub([m+[0,.011,0],m+[.016,.011,.014]],[.0035,.0010],6),'#d83030'))
    pon('Botellas',*une(G),'metal',ESP,imp=1.2);o=CFG['O'];P=spl([c+[0,0,.045],c+[.10,.02,.06],o+V3(.200,.110,-.02),o+V3(.165,.060,.12)],30);V,F=tub(P,lambda t:.0165*(1+.10*sin(t*150)),11);pon('Manguera',V,F,mix(hx('#6a3a24'),hx('#a86a40'),(np.repeat(np.arange(30),11)%2).astype(float)),'cuero',ESP);pon('CorreasB',*une(correas_esp('#5a3420',.125)),'cuero',ESP)
def pulpo(col):
    # agarrado al casco, mirando con ojitos, un tentaculo por delante del cristal
    o=CFG['O'];c=o+V3(-.120,-.020,.330);A,B_,D='#ff8a4c','#e0562c','#ffd0a0';v=Vol(c-.14,c+.14,.0042);v.mas(v.ell(c+[0,.006,.030],(.056,.056,.062)));v.mas(v.ell(c+[0,0,-.012],(.050,.050,.034)),.03);r=rs(2);T=[]
    for i in range(8):
        a=2*pi*i/8+.3;d=V3(cos(a),sin(a),0);P=spl([c+d*.030-[0,0,.016],c+d*.070+[0,0,-.034],c+d*(.105)+[0,0,-.075-.02*r.rand()],c+d*(.110)+V3(-d[1],d[0],0)*.035+[0,0,-.120]],14);T.append((*tub(P,lambda t:.0185*(1-t)**.7+.003,9),B_ if i%2 else A))
    V,F=v.malla();N=nrm(V,F);C=mix(hx(B_),hx(A),np.clip(N[:,2]*.6+.6,0,1));C=mix(C,hx(D),np.clip(ruido(V,60,1)*2-1.1,0,1));pon('Pulpo',*une([(V,F,C)]+T),'coraza','head',imp=1.3)
    for s,n in((1,'PL'),(-1,'PR')): e=c+V3(s*.024,-.050,.022);ojo(n,e,.0170,(s*.1,-1,.05),('#fffdf0','#ffd8a8'),('#2a1a40','#1a1030'),tam=(26,34),brillo=1.2)
    pon('GorroPulpo',*une([(*tub([c+[.0,.01,.084],c+[.002,.012,.112]],[.024,.022],14),'#1f4a78'),(*tub([c+[0,.004,.084],c+[0,.004,.089]],[.036,.036],16),'#fbf0dc')]),'tela','head')
def botin(col):
    y,zc,L=medidas();p=V3(-.225,y+.010,zc-.050);W=cadena('red','pelvis',[p+[.03,-.0,.120],p+[0,0,.05],p+[0,0,-.075]],r=.06,g=7,k=9,kf=.4,d=.88,c=64);R=rot(8,0,68);v=Vol(p-.11,p+.11,.0050);v.mas(v.caja(p+[0,0,-.018],(.058,.040,.034),.006,R));G=[]
    V,F=v.malla();u=(V-p-[0,0,-.018])@R;N=nrm(V,F);C=sombra(V,N,pal('#3a1c10','#6a3a1c','#9c5c2c','#c88444'),20);C[np.abs(np.abs(u[:,0])-.036)<.007]=hx(OR);C[np.abs(u[:,2]-.008)<.004]=hx('#3a1c10');G.append((V,F,C));V,F=bola(p+[0,0,.012],(.060,.042,.032),10,18,R);G.append((V,F,mix(hx('#6a3a1c'),hx('#b87038'),np.clip(nrm(V,F)[:,2],0,1))));G.append((*bola(p+R@V3(0,-.042,-.012),(.012,.006,.014),7,10,R),OR));pon('Cofre',*une(G),'cuero',W)
    G=[]
    for i in range(7): a=pi*i/7;G.append((*tub([p+[0,0,-.012]+V3(cos(a)*cos(t),sin(a)*cos(t),sin(t)*.92)*.070 for t in np.linspace(0,2*pi,25)],.0036,5,cap=False),'#e8d8a8'))
    for z in(-.035,0,.035): G.append((*aro(p+[0,0,-.012+z],np.eye(3),.070*sq(z/.066),.0036,24,5),'#e8d8a8'))
    G.append((*tub([p+[0,0,.050],p+[.03,0,.120]],.0065,7),'#c89858'));pon('RedTesoro',*une(G),'tela',W);pon('Monedas',*une([(*tub([p+q,p+q+d*.004],[.013,.013],12),OR) for q,d in((V3(-.03,-.045,.045),nor(V3(-.3,-1,.6))),(V3(.01,-.05,.048),nor(V3(.2,-1,.8))),(V3(-.055,0,.040),nor(V3(-1,-.1,.5))))]),'metal',W)
PARTES=[botellas,pulpo,botin]
