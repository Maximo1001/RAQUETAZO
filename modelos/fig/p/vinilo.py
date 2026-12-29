cuerpo('vinilo',g='m',mus=.48,peso=.16,pier=.60,hom=.26,cint=.5,H=.290,piel='#37385a',piel2='#22233c',mano=.75)
RO,R2,R3,NE,N2,N3,AZ,A2,A3,NA,O2,O3,BL,B2,CY,C2,OR,ON,ME,M2='#e23a34','#9c2024','#ff7a62','#191722','#34324a','#58567a','#28397c','#18224e','#4a62b8','#ff8c36','#c45a18','#ffc27a','#fdf8ee','#d6d0de','#3ee0ea','#1c9ab0','#f0c044','#a87a22','#c8cede','#7c84a2'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.30);Rf=giro(90);yn=bon('neck01')[1]
# ---- cabeza: tocadiscos de maleta; carcasa lacada con canto crema, plato hundido, cantoneras y asa de cuero
e=Esc(.0062);e.caja(E3(0,.010,.155),E3(.166,.088,.142),RO,k=.01,rd=.030*H_);e.caja(E3(0,-.094,.155),E3(.146,.012,.122),R2,k=.004,rd=.016*H_).resta();e.caja(E3(0,.100,.155),E3(.120,.022,.098),R2,k=.02,rd=.018*H_)
V,Tq,N,C=esc_cab(e,5200,'maleta','plas',filo_=.004)
AC=[]
def marcoR(w,h,r,y,g,n=10):
    q=[];
    for cx,cz,a0 in((w-r,h-r,0),(-w+r,h-r,90),(-w+r,-h+r,180),(w-r,-h+r,270)): q+=[E3(cx+np.cos(np.radians(a0+t))*r,y,.155+cz+np.sin(np.radians(a0+t))*r) for t in np.linspace(0,90,n)]
    return tubo(np.array(q+q[:1]),g,up=(0,1,0),m=6,cap=False)[:2]
AC+=[(*marcoR(.1680,.1440,.031,-.030,.0050),BL),(*marcoR(.1680,.1440,.031,.052,.0042),BL),(*marcoR(.1480,.1240,.018,-.080,.0036),ME)];cab(AC,'cantoB','brillo');AC=[]
for x in(-1,1):
    for z in(-1,1):
        p=E3(x*.140,-.080,.155+z*.116);AC+=[(*torno(p+E3(x*.004,0,z*.004),[(-.002,.0075),(.005,.0075),(.007,.005)],10,Rf),ME),(*caja(p+E3(x*.004,-.0072,z*.004),(.0046,.0012,.0013),giro(0,40*x*z)),NE)]
        for y in(-.076,.096): AC.append((*elip(E3(x*.156,y,.155+z*.132),E3(.020,.016,.020),8,12),OR))
AC+=[(*caja(E3(s*.052,.010,.302),E3(.012,.016,.008),None,.3),OR) for s in(1,-1)]+[(*tubo(spl([E3(-.052,.010,.306),E3(-.048,.010,.334),E3(0,.010,.346),E3(.048,.010,.334),E3(.052,.010,.306)],15),lambda t,q:np.sqrt(1/((np.cos(q)/.0075)**2+(np.sin(q)/.014)**2)),up=(0,1,0),m=8)[:2],NE)]+[(*torno(E3(x*.040,.108,.155+z*.050),[(0,.012),(.014,.010),(.016,0)],10,giro(-90)),N2) for x in(-1.8,1.8) for z in(-1,1)]+[(*caja(E3(0,.122,.170-.018*i),E3(.050,.003,.0042),None,.3),NE) for i in range(5)];cab(AC,'herrajesV','metal')
# plato: aro con puntos de luz, disco con surcos y dos brillos, galleta naranja con carita
c=E3(-.012,-.086,.155);r0=.120*H_;dis=[(*torno(c,[(-.004,r0*1.045),(.006,r0*1.045),(.009,r0*1.01)],44,Rf),ME)];cab(dis,'plato','metal')
u=np.linspace(0,2*PI_,73)[:-1];rs=np.array([1.0,.985,.94,.90,.86,.82,.78,.74,.70,.66,.62,.58,.54,.44])*r0;V_=np.concatenate([np.stack([c[0]+np.sin(u)*r,np.full(72,c[1]-.0125-.0012*(i%2)),c[2]+np.cos(u)*r],1) for i,r in enumerate(rs)]);F_=[(i*72+j,(i+1)*72+j,(i+1)*72+(j+1)%72,i*72+(j+1)%72) for i in range(len(rs)-1) for j in range(72)];n0=normales(V_,F_);F_=F_ if n0[:,1].mean()<0 else [f[::-1] for f in F_];cc=np.tile(hx(NE),(len(V_),1));iu=np.tile(np.degrees(u),len(rs));ir=np.repeat(np.arange(len(rs)),72)
br=lambda a,w:np.abs((iu-a+180)%360-180)<w
cc[ir%2==0]=hx('#26243a');cc[br(48,17)|br(228,17)]=hx('#4c4a70');cc[br(48,8)|br(228,8)]=hx('#8a88b8');cc[(ir==4)|(ir==8)]=hx('#100e18');cc[ir<1]=hx(N3);cab([(V_,F_,cc)],'disco','tela')
g=c+[0,-.0135,0];cab([(*elip(g,(r0*.47,.0042,r0*.47),9,36,Rf@np.diag([1,1,1.]) if 0 else None),NA),(*tubo([g+[np.sin(a)*r0*.44,-.0034,np.cos(a)*r0*.44] for a in np.linspace(0,2*PI_,41)],.0022,up=(0,1,0),m=5,cap=False)[:2],BL)],'galleta','plas')
gestos(man=g+E3(0,.010,-.012),par=g+E3(0,-.002,.014))
v,f,k_=une([(*elip(g+E3(s*.0205,-.0045,.013),E3(.0082,.0034,.0135),9,12),NE) for s in(1,-1)]+[(*elip(g+E3(s*.0205-.0028,-.0082,.0185),E3(.0030,.0016,.0042),6,8),BL) for s in(1,-1)]);en_cabeza(v,tri_(f),k_,'ojosV','brillo','par')
v,f,k_=une([(*tubo([g+E3(x,-.0050,-.0165-.0125*np.cos(x/.029*PI_/2)) for x in np.linspace(-.029,.029,13)],lambda t,q:.0040*np.sin(PI_*np.clip(t*.86+.07,0,1))**.5,up=(0,-1,0),m=7)[:2],NE)]+[(*tubo([g+E3(s*.0345,-.0050,-.011),g+E3(s*.027,-.0050,-.0185)],.0030,up=(0,-1,0),m=6)[:2],NE) for s in(1,-1)]);en_cabeza(v,tri_(f),k_,'sonrisa','plas')
v,f=elip(g+E3(0,-.0035,-.0265),E3(.017,.0028,.0095),7,14);en_cabeza(v,tri_(f),NE,'bocaV','plas','man');v,f=elip(g+E3(0,-.0062,-.0320),E3(.0095,.0018,.0045),6,10);en_cabeza(v,tri_(f),R3,'lenguaV','plas','man')
v,f,k_=une([(*elip(g+E3(s*.0400,-.0035,-.0035),E3(.0062,.0020,.0046),6,9),R3) for s in(1,-1)]+[(*tubo([g+E3(s*.011,-.0046,.036),g+E3(s*.021,-.0050,.0405),g+E3(s*.031,-.0046,.035)],lambda t,q:.0034*np.sin(PI_*np.clip(t*.8+.1,0,1))**.6,up=(0,-1,0),m=6)[:2],NE) for s in(1,-1)]);en_cabeza(v,tri_(f),k_,'cejasV','plas')
cab([(*elip(c+[np.sin(a)*r0*1.028,-.0095,np.cos(a)*r0*1.028],(.0026,.0022,.0026),4,6),CY if i%4 else BL) for i,a in enumerate(np.arange(36)*PI_/18)],'estrobo','luz')
# brazo de la aguja con contrapeso, capsula naranja, mando de velocidad y deslizador
b=E3(.128,-.086,.252);L=[(*torno(b,[(-.004,.025),(.006,.025),(.010,.021),(.016,.019),(.020,.012),(.024,0)],20,Rf),ME),(*torno(b,[(.006,.0205),(.0125,.0205)],20,Rf,cap=False),NE)];pa=spl([b+E3(.004,-.024,.030),b+E3(0,-.024,0),b+E3(.006,-.024,-.070),b+E3(.004,-.023,-.120),b+E3(-.020,-.022,-.146)],22);L.append((*tubo(pa,.0052,up=(0,-1,0),m=8)[:2],BL));L.append((*torno(b+E3(.004,-.024,.030),[(-.012,.011),(-.010,.0135),(.010,.0135),(.012,.011)],14,giro(0,6)),N3));L.append((*torno(b+E3(.004,-.024,.030),[(-.003,.0142),(.003,.0142)],14,giro(0,6),cap=False),OR));d=nor(pa[-1]-pa[-3]);L.append((*caja(pa[-1]+d*.014,(.0095,.0062,.019),alinea([0,0,1],d),.25),NA));L.append((*tubo([pa[-1]+d*.024,pa[-1]+d*.030+[0,.012,0]],.0024,m=5)[:2],ME));L.append((*tubo([pa[-1]+d*.006+[.006,0,0],pa[-1]+d*.006+[.024,-.004,.008]],.0020,m=5)[:2],ME));cab(L,'brazoV','metal')
L=[(*caja(E3(.133,-.083,.088),E3(.0085,.004,.034),None,.25),NE),(*caja(E3(.133,-.090,.098),E3(.0105,.005,.0060),None,.3),BL)]+[(*torno(E3(x,-.083,z),[(0,.0125),(.010,.0115),(.012,.009),(.0125,0)],14,Rf),k_) for x,z,k_ in((-.132,.046,OR),(-.132,.262,NA))]+[(*caja(E3(x,-.0935,z+.005),(.0016,.0014,.006)),NE) for x,z in((-.132,.046),(-.132,.262))];cab(L,'mandosV','plas');cab([(*elip(E3(.133,-.084,.040),E3(.0075,.005,.0075),7,10),RO),(*elip(E3(.110,-.084,.040),E3(.0055,.004,.0055),6,9),CY)],'pilotosV','luz')
# cascos enormes con almohadilla, anillo de luz y diadema acolchada; cable en espiral con clavija
AC=[]
for s in(1,-1):
    R=giro(0,s*90);p=E3(s*.166,.004,.150);AC+=[(*torno(p,[(.000,.060),(.006,.072),(.022,.075),(.032,.066),(.034,.052)],30,R),N2),(*torno(p,[(.028,.062),(.044,.061),(.056,.052),(.060,.040)],30,R),CY),(*torno(p,[(.056,.043),(.064,.040),(.066,.028)],26,R),NE),(*torno(p,[(.060,.029),(.068,.026),(.070,0)],22,R),NA)]+[(*caja(p+[s*.046,0,.072*H_],(.010,.016,.030),None,.3),NE)]
    v,f=placa(np.zeros(3),estrella(.018,.45),.003);v=v@np.array([[0,1,0],[-1,0,0],[0,0,1.]]).T;AC.append((v+p+[s*.071,0,0],f if s>0 else [q[::-1] for q in f],BL))
Dd=np.array([[np.sin(t)*.214*H_,.004,.150*H_+.030+np.cos(t)*.200*H_] for t in np.linspace(-1.36,1.36,31)]);v,f,t,a=tubo(Dd,lambda t,q:np.sqrt(1/((np.cos(q)/(.0105+.007*np.exp(-((t-.5)/.22)**4)))**2+(np.sin(q)/.026)**2)),up=lambda q:q-[0,.004,.15*H_],m=10);k_=np.tile(hx(NE),(len(v),1));k_[np.abs(t-.5)<.26]=hx(CY);k_[(np.abs(t-.5)<.26)&((t*46).astype(int)%4==0)]=hx(C2);AC.append((v,f,k_));cab(AC,'cascosV','brillo')
cab([(*tubo([E3(s*.166,.004,.150)+[s*.0455,np.cos(q)*.0605,np.sin(q)*.0605] for q in np.linspace(0,2*PI_,31)],.0034,up=(1,0,0),m=5,cap=False)[:2],BL) for s in(1,-1)],'aroLuz','luz')
p0=E3(.196,.010,.082)+O;L=np.array([p0,p0+[.012,.012,-.10],p0+[.004,.020,-.21],p0+[.012,.016,-.32]]);cadena('cab_','head',L,r=.018,g=7,k=7,kf=.6,d=.9,c=1|2|32);Q=spl(L,90);t=np.linspace(0,1,90);Q=Q+np.stack([np.cos(t*2*PI_*15)*.011,np.sin(t*2*PI_*15)*.011,0*t],1)*np.clip(np.minimum(t*8,(1-t)*8),0,1)[:,None];v,f,t_,a_=tubo(Q,.0040,m=5);mete('cable',v,f,NE,'plas',None,wc=reparte('cab_',v));q=L[-1];v,f,k_=une([(*torno(q,[(-.034,.0085),(-.030,.010),(.0,.0095),(.004,.006)],12),OR),(*torno(q,[(-.060,.0),(-.056,.0042),(-.048,.0036),(-.034,.0046)],10),ME),(*torno(q,[(-.044,.0050),(-.042,.0050)],10),NE)]);mete('clavija',v,f,k_,'metal',None,wc=reparte('cab_',v))
# ---- cuello de canalé, camiseta crema con ecualizador luminoso, bomber de raso con forro naranja
cuelloB(.030,N2,z_=1.06,anill=.10)
CM=top(BL,z0=.02,manga=.12,cuello=-.022,off=.008,arr=.9,dec=.5,sub=1,nom='camisetaV',ribc=(NA,.0050,.010));EQ=[(-.060,3),(-.036,6),(-.012,8),(.012,5),(.036,7),(.060,4)]
for x,n_ in EQ:
    for j in range(n_): 
        on=1;emblema(CM,.42+.066*j,x,[(-.0104,-.0070),(.0104,-.0070),(.0104,.0070),(-.0104,.0070)],[CY,CY,CY,CY,OR,OR,NA,RO][j] if on else B2,nom='ecuaV' if on else 'ecuaN',mat='luz' if on else 'tela',alza=.0065)
q_=lambda Q,c:np.minimum(np.minimum(np.minimum(np.where(bw(c)>.35,c_manga(c,1.70),Q[:,2]-Z(.12)),c_cuello(Q,-.012)),c_abre(Q,c,lambda z:.074+.030*suave((z-.55)/.4)-.012*suave((.35-z)/.3))),1.)
CH=prenda('bomber',q_,lambda Q,c:.026+.020*np.exp(-((c['z']-.20)/.12)**2)+.016*np.exp(-((bz(c)-1.35)/.35)**2)*(bw(c)>.5)+.006*(bw(c)>.5),AZ,suav=14,dec=.42,sub=1,borde=.018,forro=NA,mat='plas',gl=.34,pliegues=arruga(1.5),sim=dict(frames=16,sobra=.07,rig=10),zonas=[(lambda Q,c:np.where(bw(c)>.4,np.minimum(bz(c)-.44,.60-bz(c))*.25,-1),NA),(lambda Q,c:np.where(bw(c)>.4,np.minimum(bz(c)-.66,.76-bz(c))*.25,-1),BL),(lambda Q,c:np.where((bw(c)<.8)&(Q[:,1]>cw0-.01),np.minimum(Q[:,2]-Z(.90),Q[:,1]-cw0+.005),-1),RO)])
rib=lambda t,a,v:np.where((np.sin(t*2*PI_*42)>0)[:,None],hx(NE),hx(N2))
for l_ in CH.lz:
    m=CH.V[l_].mean(0)
    if abs(m[0])>.12: filo(CH,l_,.0120,NE,alto=.030,mat='tela',nom='ribP',m=8);filo(CH,l_,.0132,NA,alto=.0060,mat='tela',nom='ribP2',m=6)
    else:
        filo(CH,l_,.0085,NE,alto=.016,mat='tela',nom='ribB',m=6)
for s in(1,-1):
    costura(CH,[frente(z,s*np.interp(z,[.14,.35,.6,.95],[.066,.080,.088,.108]),.05) for z in(.84,.68,.5,.32,.18)],.0050,ME,alto=.0085,mat='metal',nom='cremalleraV')
    bolsillo(CH,s*.132,.30,.030,.034,A2,NA,solapa=A2,boton_=OR,nom='bolB')
cu_=[]
A5=np.linspace(np.radians(58),np.radians(302),41);rc=lambda a,k:np.array([np.sin(a)*(.088+.034*k),yn-np.cos(a)*(.092+.036*k)*(1 if np.cos(a)<0 else 1.0),Z(1.14)+.056*np.sin(PI_*k)*.9-.004*k-.055*max(0,np.cos(a))]);V_=np.array([rc(a,k) for k in np.linspace(0,1,6) for a in A5]);F_=[(i*41+j,i*41+j+1,(i+1)*41+j+1,(i+1)*41+j) for i in range(5) for j in range(40)];n0=normales(V_,F_);F_=F_ if n0[:,2].mean()>0 else [f[::-1] for f in F_];n0=normales(V_,F_);k_=np.tile(np.where((np.arange(41)%2==0)[:,None],hx(NE),hx(N2)),(6,1));k_[82:123]=hx(NA);fijo([(np.concatenate([V_+n0*.004,V_-n0*.004]),F_+[tuple(i+len(V_) for i in f[::-1]) for f in F_],np.concatenate([k_,k_]))],{'spine01':.75,'neck01':.25},'cuelloV_','tela')
# espalda bordada: disco con rayo y chapas
ci=lambda r,n=28:[(np.sin(a)*r,np.cos(a)*r) for a in np.arange(n)*2*PI_/n]
for r,k_,al in((.088,NE,.007),(.066,N2,.0125),(.060,NE,.0150),(.040,NA,.0200)): emblema(CH,.66,0,ci(r),k_,atras=True,nom='discoE',alza=al,canto=OR if r==.088 else None,mat='brillo')
emblema(CH,.66,0,[(.012,.034),(-.018,-.004),(-.002,-.002),(-.012,-.034),(.018,.006),(.002,.004)],BL,atras=True,nom='rayoE',alza=.026)
for x,z,k_,pl in((.150,.80,CY,ci(.017,14)),(.150,.80,NE,ci(.006,10)),(-.150,.82,OR,estrella(.022,.48)),(-.142,.66,RO,[(-.018,.012),(.018,.012),(.018,-.012),(-.018,-.012)])): emblema(CH,z,x,pl,k_,nom='chapaV',mat='brillo',alza=.008 if len(pl)!=10 or k_==OR else .014,canto=NE if k_!=NE else None)
# ---- bandolera con bolsa de vinilos: portadas asomando
BS=[frente(1.0,.115,.06),frente(.78,.070,.06),frente(.52,.0,.06),frente(.28,-.080,.06),frente(.10,-.150,.06)];BT=[espalda(.08,-.150,.07),espalda(.17,-.03,.07),espalda(.36,.10,.07),espalda(.70,.158,.07),espalda(1.02,.125,.07)]
correa((CM,CH),BS+BT,.0075,NE,alto=.022,alza=.008,nom='bandolV',n=64);correa((CM,CH),BS+BT,.0082,NA,alto=.005,alza=.010,nom='bandolV2',n=64)
cb=np.array([-.262,.020,Z(-.13)]);Rb=giro(0,5,84);W3=lambda *q:cb+Rb@np.array(q,float);L=[(*caja(W3(0,0,0),(.105,.030,.088),Rb,.22),A2),(*caja(W3(0,-.032,-.012),(.098,.004,.066),Rb,.3),AZ),(*tubo([W3(x,0,.088+.0*x) if 0 else W3(np.cos(q)*.105,np.sin(q)*.031,.088) for q in np.linspace(0,2*PI_,27)],.0055,m=6,cap=False)[:2],NA)]
v,f=placa(np.zeros(3),ci(.044,24),.004);L.append((np.array([W3(*(q+[0,-.038,-.012])) for q in v]),f,NE));v,f=placa(np.zeros(3),ci(.018,16),.004);L.append((np.array([W3(*(q+[0,-.041,-.012])) for q in v]),f,CY));L+=[(*caja(W3(s*.092,-.032,.060),(.010,.005,.014),Rb,.3),OR) for s in(1,-1)];fijo(L,{'spine05':.55,'upperleg01.R':.45},'bolsaV','tela');PL_=[]
for i,(y,k_,k2,h) in enumerate(((-.018,NA,NE,.050),(-.006,CY,RO,.062),(.006,OR,A2,.044),(.017,RO,BL,.057))):
    PL_.append((*caja(W3(.004*(-1)**i,y,.060+h*.5),(.088,.0042,.040+h*.5),Rb@giro(0,(-1)**i*2.5),.04),k_));PL_.append((*caja(W3(.004*(-1)**i-.030,y-.0046,.088+h*.55),(.030,.0012,h*.28),Rb,.1),k2));PL_.append((*caja(W3(.004*(-1)**i+.036,y-.0046,.088+h*.55),(.018,.0012,h*.10),Rb,.1),BL))
fijo(PL_,{'spine05':.55,'upperleg01.R':.45},'portadasV','brillo')
# ---- pantalon de chandal con franja luminosa, cadena, deportivas gordas, mitones cian
an_=lambda Q:np.abs(np.degrees(np.arctan2(Q[:,1]-cw0-.004,np.abs(Q[:,0])-.095)))
pant('#26233e',z1=.12,t1=1.80,off=.013,ancho=(1.0,.7,.014),sim=dict(frames=14,sobra=.05,rig=10,grav=.5),dec=.42,sub=1,nom='chandal',bajo=(NE,.0095,.020),zonas=[(lambda Q,c:np.where(pz(c)>.06,.0135-np.abs(an_(Q))*.0011*1.4,-1),BL),(lambda Q,c:np.where(pz(c)>.06,.0058-np.abs(an_(Q))*.0011*1.4,-1),CY),(lambda Q,c:np.where(pz(c)>.5,np.minimum(.020-np.abs(pz(c)-1.0+.10*np.abs(np.degrees(np.arctan2(Q[:,0]-np.sign(Q[:,0])*.13,-(Q[:,1]-cw0))))/60)*.4*.5,(cw0-Q[:,1])),-1),A2)])
pj=lambda s,t,x:rama(s,'p')(t)
cinto(.12,NE,off=.036,alto=.018,g=.0070,heb='placa',heb_col=ME);e_=elipse(.12,.050)
for i,(a0,a1,l_,r_) in enumerate(((.42,1.45,.13,.0056),)): A_=e_(a0);B_2=e_(a1);M3_=(A_+B_2)/2+[.034,-.012,-l_];cadena('cdV','pelvis',np.array([(A_+B_2)/2+[.012,0,0],(A_+B_2)/2+[.026,-.008,-l_*.5],M3_]),r=.012,g=6,k=9,kf=.6,d=.85,c=64);Q=spl([A_,A_*.7+M3_*.3+[0,-.004,-.045],M3_,B_2*.7+M3_*.3+[.006,0,-.045],B_2],21);v,f,k_=une([(*tubo([Q[j]*.92+Q[j+1]*.08,Q[j]*.08+Q[j+1]*.92],r_*(1 if j%2 else .62),m=5)[:2],ME) for j in range(20)]);mete('cadenaV',v,f,k_,'metal',None,wc=reparte('cdV',v))
calza(BL,B2,punta=NA,talon=CY,banda=RO,vira=NE,cordon=NA,lengua=AZ,cana=.066,alto=.044,ancho=1.20,ojal=OR,mat='brillo',zonas=[(lambda v,y,z,x:np.minimum(.010-np.abs((v[:,2]-z-.045)-(y-.62)*.12),np.minimum(y-.42,.80-y)*.2),AZ)])
funda2('b',1.74,2.40,.0065,CY,nom='mitonV',suav=2,sub=1,dec=.55,bajo=(NE,.0045,.007),alto_=(NE,.0070,.012,'tela'));X['unas']=None
for s in 'LR':
    w=bon('wrist.'+s);k3=bon('finger3-1.'+s);k2=bon('finger2-1.'+s);k5=bon('finger5-1.'+s);d=nor(k3-w);kk=nor((k5-k2)-((k5-k2)@d)*d);n=np.cross(d,kk);n=n if n@(bon('finger3-3.'+s)-k3)<0 else -n;R=np.column_stack([kk,d,n]);p=w*.42+k3*.58+n*.0185;fijo([(*torno(p,[(-.004,.019),(.002,.019),(.004,.016),(.0045,0)],18,R),NE),(*torno(p,[(.003,.0075),(.0060,.0075),(.0065,0)],12,R),NA)],{'wrist.'+s:1},'disquito','brillo')
    fn=rama(s,'b');d=nor(fn(1.8)-fn(1.6));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x)
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=RO)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'vinilo')
