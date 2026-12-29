cuerpo('brasa',g='f',mus=.95,peso=.40,pier=.35,hom=.30,cint=.15,H=.282,piel='#8a5638',piel2='#5a3322',mano=.75)
cabeza(mand=1.04,nariz=1.0,narizx=1.3,labio=1.15,pomulo=.75)
NE,N2,CU,C2,C3,RO,R2,NA,AM,BL,ME,M2,M3,OR,ON,AZ,A2,LU,GR='#2a2032','#443450','#7c4a2c','#50301e','#b0764a','#d8402a','#96241e','#ff8a2a','#ffd84a','#fff4dc','#aeb6ca','#6e7690','#dfe5f2','#eeb440','#a8741c','#3a3e66','#262a48','#ffb02e','#5c5468'
yn=bon('neck01')[1]
# ---- cresta de fuego: mechones en tres filas del granate al amarillo, laterales rapados con rayos
casco(lo=.84,lat=.54,nuca=.30,vol=.008,surcos=30,col='#40222a',am=.004)
rg=np.random.default_rng(5)
for fila,(x_,l0,cs_) in enumerate(((0,.235,(RO,NA,RO)),(1,.185,(R2,RO,NA)),(-1,.185,(R2,RO,NA)))):
    for i,t in enumerate(np.linspace(.32,2.55,10 if fila==0 else 8)):
        b=np.array([x_*.034,.020-np.cos(t)*.105,.172+np.sin(t)*.108]) if t>-.05 else np.array([x_*.034,-.082+.0*t,.178+.05*t+.02]);b=np.array([x_*.034,.018-np.cos(t+.42)*.112,.168+np.sin(t+.42)*.112]) ;d=nor([x_*.26,-np.cos(t+.42)*.62+.18,np.sin(t+.42)*.95+.10]);l_=l0*(1-.30*abs(t-1.05)/1.6)*rg.uniform(.88,1.12);la=np.array([rg.uniform(-.5,.5),.35,0]);L=[b-d*.015,b+d*l_*.30+la*.010,b+d*l_*.58-la*.020,b+d*l_*.82+la*.022+[0,.012,0],b+d*l_+la*.050+[0,.030,0]]
        gordo(L,.060-.010*fila*(fila==1),.030,col=cs_[i%3],pt=AM if (i+fila)%2==0 else '#ffb83a',g0=.40,g1=.80,n=11,punta=.10)
for i,(a,l_) in enumerate(((-24,.075),(-4,.10),(16,.115))): b=sobre(a,.88,.03);gordo([b,b+[.004*a/6,-.045,.050],b+[.0024*a,-.088,.040],b+[.0034*a,-.098,.040-l_]],.034,.018,col=[RO,NA,R2][i],pt=AM,g0=.45,g1=.9,n=10,punta=.14)
for s in(1,-1):
    for k_ in range(2): q=[sobre(s*(62+22*k_),.74,.012),sobre(s*(72+22*k_),.68,.014),sobre(s*(66+22*k_),.64,.014),sobre(s*(80+22*k_),.56,.014)];cab([(*tubo(q,.0046,m=5)[:2],NA)],'rayoP','plas')
    p=sobre(s*90,.27,.02)+[s*.012,0,-.010];cab([(*tubo([p+[0,np.cos(q)*.019,np.sin(q)*.019-.012] for q in np.linspace(0,2*PI_,21)],.0050,up=(1,0,0),m=7,cap=False)[:2],OR),(*elip(p+[0,-.004,-.034],(.0075,.0075,.011),7,9),RO),(*elip(sobre(s*96,.42,.03)+[s*.012,0,.016],(.006,.006,.006),6,8),ME)],'aretes','metal')
# gafas de soldar subidas con cristales rojizos y correa
AC=[];AL=[];L=np.array([[np.sin(a)*.112,.020-np.cos(a)*.126,.205-.012*np.cos(a+PI_)] for a in np.linspace(-PI_,PI_,40)]);AC.append((*tubo(L,lambda t,q:np.sqrt(1/((np.cos(q)/.0045)**2+(np.sin(q)/.0135)**2)),up=lambda q:q*[1,1,0],m=7,cap=False)[:2],NE))
for s in(1,-1):
    p=np.array([s*.044,-.112,.214]);d=nor([s*.32,-1,.30]);Rr=alinea([0,0,1],d);AC+=[(*torno(p,[(-.024,.034),(-.012,.042),(.010,.044),(.020,.043),(.024,.036),(.016,.033)],8,Rr,cap=False),M2),(*torno(p,[(.008,.0455),(.016,.0455)],8,Rr),OR)]+[(*elip(p+Rr@np.array([np.sin(a)*.040,np.cos(a)*.040,.0215]),.0040,5,6),ME) for a in np.arange(8)*PI_/4+PI_/8];AL+=[(*torno(p,[(.013,.034),(.020,.024),(.023,.0)],16,Rr),LU),(*tubo([p+Rr@np.array([-.018,.004,.023]),p+Rr@np.array([-.009,.015,.023])],.0042,m=5)[:2],'#ffffff')]
AC.append((*tubo([[-.014,-.132,.217],[0,-.136,.220],[.014,-.132,.217]],.0078,m=8)[:2],ME));cab(AC,'gafasS','metal');cab(AL,'lentesS','brillo')
# ---- camiseta sin mangas, mandil de cuero con peto remachado, bolsillo con herramientas y correas
CM=top(R2,z0=.02,manga=.06,cuello=-.022,off=.009,arr=.7,dec=.5,sub=1,nom='camiseta',ribc=(NE,.0055,.011),puno=(NE,.006,.012))
pt=lambda Q,c:np.where((bw(c)>.4)|(Q[:,1]>cw0+.055),-1,np.minimum(np.minimum(Q[:,2]-Z(.02),Z(.86)-Q[:,2]),np.interp(c['z'],[0,.35,.62,.86],[.185,.170,.150,.082])-np.abs(Q[:,0])))
PT=prenda('peto',pt,lambda Q,c:.026+.012*np.exp(-((c['z']-.25)/.2)**2),CU,suav=10,dec=.42,sub=1,borde=.016,forro=C2,mat='plas',gl=.15,pliegues=arruga(.6),zonas=[(lambda Q,c:.032-np.maximum(np.abs(Q[:,0]+.085),np.abs(Q[:,2]-Z(.70))),C3)]);[filo(PT,l_,.0072,C3,alto=.012,mat='plas',nom='ribP') for l_ in PT.lz];
for l_ in PT.lz: cose(PT,[(*elip(PT.V[l_[i]]+PT.N[l_[i]]*.008,(.0062,.0062,.0062),6,8),OR) for i in range(0,len(l_),max(1,len(l_)//20))],nom='remP',mat='metal')
for s in(1,-1): correa((CM,PT),[frente(.84,s*.070,.03),[s*.092,yn-.030,Z(1.06)],[s*.080,yn+.050,Z(1.08)],espalda(.80,s*.030,.02),espalda(.45,-s*.075,.02),espalda(.12,-s*.120,.03)],.0060,C2,alto=.0135,alza=.006,cier=False,n=40,nom='tirante');p=frente(.835,s*.072,.040);fijo([(*tubo([p+[np.cos(q)*.0165,-.006,np.sin(q)*.0165] for q in np.linspace(0,2*PI_,19)],.0046,up=(0,1,0),m=6,cap=False)[:2],OR),(*elip(p+[0,-.004,0],(.008,.006,.008),7,9),ME)],'spine02','anillaP','metal')
bolsillo(PT,.020,.40,.070,.048,C2,C3,boton_=None);p,n_,_=sobre_prenda(PT,frente(.50,.0,.03));cose(PT,[(*tubo([p+[-.030,-.012,-.03],p+[-.034,-.018,.050]],.0062,m=7)[:2],C3),(*tubo([p+[-.034,-.018,.045],p+[-.036,-.020,.085]],.0042,m=6)[:2],ME),(*tubo([p+[.018,-.012,-.03],p+[.020,-.018,.030]],.0060,m=7)[:2],RO),(*torno(p+[.021,-.019,.050],[(-.018,.0045),(-.004,.0045),(.0,.013),(.010,.014),(.012,.006)],6),ME),(*tubo([p+[.058,-.010,-.02],p+[.060,-.016,.044]],.0052,m=7)[:2],AM),(*tubo([p+[.060,-.016,.044],p+[.060,-.016,.060]],lambda t,q:.0052*(1-t)+.0006,m=7)[:2],NE)],nom='herram',mat='metal',ref=p)
emblema(PT,.70,-.085,[(0,-.022),(.014,-.014),(.017,.0),(.009,.012),(.010,.022),(.0,.012),(-.004,.030),(-.013,.010),(-.018,-.002),(-.013,-.015)],NA,nom='llamaE',mat='tela',canto=AM)
md=lambda t,a,v:np.where((t>.90)[:,None],hx(C3),np.where((t>.86)[:,None],hx(C2),hx(CU)));falda(.05,.52,.05,md,ang=(-64,64),off=.040,nc=7,seg=3,n='man',filas=24,nt=9,forro=C2,r=.045)
A_=[]
for i in range(9): q,n_=enfal('man',-58+i*14.5,Z(.05)-.485,.004);A_.append((*elip(q,(.0066,)*3,6,8),OR))
for an_,z_,r_ in((-26,.30,.022),(-14,.36,.014),(8,.42,.018)): q,n_=enfal('man',an_,Z(.05)-z_,.003);R=alinea([0,0,1],n_);A_.append((*torno(q,[(-.002,r_),(.002,r_*.9),(.003,0)],8,R,sx=1.2),NE))
cosef('man',A_,'tachM','plas')
cinto(.07,NE,off=.052,alto=.024,g=.008,heb=(.040,.030),heb_col=OR,trab=C3);q=elipse(.07,.064)(0);fijo(engr(q+[0,-.016,0],.026,9,giro(90),ME,M2,g=.004,rad=0),'spine05','hebEng','metal')
# ---- bufanda-capa de llamas: cuello enrollado y dos colas al viento
ribete([[np.sin(a)*.096,yn-.004-np.cos(a)*.104,Z(1.14)+.012*np.sin(a*2)-.016*np.cos(a)] for a in np.linspace(0,2*PI_,26,endpoint=False)],.026,RO,m=9,cier=True,nom='bufanda',alto=.032,pat=lambda t,a,v:np.where((np.sin(a*4+t*44)>.70)[:,None],hx(R2),hx(RO)));ribete([[np.sin(a)*.128,yn-.004-np.cos(a)*.128,Z(1.05)-.012*np.sin(a*2)-.026*np.cos(a)] for a in np.linspace(0,2*PI_,26,endpoint=False)],.022,RO,m=8,cier=True,nom='bufanda',alto=.026,pat=lambda t,a,v:np.where((np.sin(a*3-t*40)>.72)[:,None],hx(NA),hx(RO)))
for i,(dx,l_) in enumerate(((.075,.62),(-.055,.52),(.01,.44))):
    q=np.array([dx*.5,yn+.088,Z(1.04)]);k=f'buf{i}';L=np.array([q,q+[dx*.6,.075,-.05],q+[dx*1.1,.115,-l_*.42],q+[dx*1.4,.135,-l_*.72],q+[dx*1.8,.150,-l_]]);cinta(k,'spine01',L,lambda t:.052*(1-t*.15),RO,th=.12,seg=4,g=4,k=6,c=2|64,nn=17,m=9,up=(0,-1,.1));o=OB[-1];tq=np.clip((L[0][2]-o['V'][:,2])/l_,0,1);o['C'][:]=mix(np.tile(hx(R2 if i==2 else RO),(len(tq),1)),hx(NA),suave((tq-.45)/.3));o['C'][tq>.86]=hx(AM);e=L[-1];G_=[(*tubo([e+[x,.0,.020],e+[x*1.15,.004,-.030],e+[x*1.2+.006,.010,-.030-l2]],lambda t,qq:np.sqrt(1/((np.cos(qq)/(.0175*(1-t)+.0008))**2+(np.sin(qq)/.005)**2)),up=(0,1,0),m=7)[:2],AM) for x,l2 in((-.030,.050),(0,.085),(.030,.040))];v,f,c=une(G_);mete('llamasB',v,f,c,'tela',None,wc=reparte(k,v))
# ---- brazo-horno izquierdo: hombro de engranaje, bielas, caldera con rejilla al rojo, escape con humo y mano de acero
TAPA.append(('b','L',.10,9));TAPA.append(('m',zona('m','L')));fn=rama('L','b');u1={'upperarm01.L':1};u2={'lowerarm01.L':1}
c=fn(.04)+np.array([.014,0,.034]);R=giro(0,34);fijo([(*torno(c,[(-.030,.092),(-.024,.099),(.004,.094),(.026,.070),(.038,.036),(.041,0)],28,R),ME),(*torno(c,[(-.040,.088),(-.028,.097)],28,R),M2),(*torno(c,[(-.004,.0975),(.006,.0955)],28,R),OR)]+tuercas(c,R,.080,10,.0062,OR,.018),u1,'hombroH','metal');fijo(engr(c+R@np.array([0,0,.044]),.044,12,R,OR,ON,g=.006,rad=5),u1,'engrH','metal')
tramo('b',.10,.92,.040,.040,M2,cil=True,m=18,mat='metal',lados_='L');[tramo('b',a,a+.07,.0475,.0475,c_,cil=True,m=18,mat='metal',lados_='L') for a,c_ in((.30,ME),(.52,OR),(.72,ME))];bola_('b',1,.052,M2,mat='metal',lados_='L');fijo(engr(fn(1.0)+[.050,-.002,0],.036,10,giro(0,90),OR,ON,g=.006,rad=4)+engr(fn(1.0)-np.array([.050,.002,0]),.030,9,giro(0,90),ME,M2,g=.005,rad=4),u2,'engrC','metal');piston('b',.16,.86,(.010,-.050,.0),.0105,M3,OR,lados_='L');piston('b',.16,.86,(.0,.050,.0),.0105,M3,OR,lados_='L')
d=nor(fn(1.8)-fn(1.2));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);Rb=np.column_stack([x,y,d]);cb=fn(1.42);tramo('b',1.10,1.80,.070,.070,ME,cil=True,w2=.078,m=22,mat='metal',lados_='L');L=[(*torno(cb+d*z_,[(-.010,.080*k_),(-.006,.086*k_),(.006,.086*k_),(.010,.080*k_)],24,Rb,cap=False),c_) for z_,k_,c_ in((-.066,.90,OR),(.074,1.0,OR))];L+=[(*elip(cb+d*z_+(x*np.cos(q)+y*np.sin(q))*.087*k_,(.0058,)*3,5,7),ON) for z_,k_ in((-.066,.90),(.074,1.0)) for q in np.arange(10)*PI_/5]
dl=nor(np.array([.25,-1,0])-d*(np.array([.25,-1,0])@d));sd=np.cross(d,dl);Rg=np.column_stack([sd,dl,d]);gc=cb+dl*.062;L+=[(*caja(gc,(.050,.022,.056),Rg,.2),M2)]+[(*caja(gc+dl*.020+d*z_,(.044,.0065,.0055),Rg,.2),ME) for z_ in(-.044,-.022,0,.022,.044)]+[(*elip(gc+dl*.021+sd*a_*.043+d*b_*.049,(.0062,)*3,6,8),OR) for a_ in(1,-1) for b_ in(1,-1)];fijo(L,u2,'calderaB','metal');fijo([(*caja(gc+dl*.012,(.043,.010,.049),Rg,.1),NA)]+[(*elip(gc+dl*.018+sd*a_+d*b_,(.012,.006,.009),6,8,Rg),AM) for a_,b_ in((-.022,-.034),(.014,-.012),(-.010,.012),(.024,.034),(.0,.034))],u2,'fuegoB','luz')
ba=-dl;q=cb+ba*.070;L=[(*tubo(spl([q-d*.03,q+ba*.030-d*.01,q+ba*.042+d*-.050,q+ba*.044-d*.105],12),.0165,m=11)[:2],M2),(*torno(q+ba*.044-d*.105,[(-.006,.0165),(.0,.023),(.018,.024),(.020,.017)],14,alinea([0,0,1],-d)),OR),(*torno(cb+sd*.080+d*.02,[(-.004,.026),(.006,.028),(.010,.022)],16,alinea([0,0,1],sd)),OR),(*torno(cb+sd*.080+d*.02,[(.006,.022),(.0085,.0)],16,alinea([0,0,1],sd)),BL),(*tubo([cb+sd*.090+d*.02,cb+sd*.090+d*.034+dl*.008],.0026,m=5)[:2],RO)];fijo(L,u2,'escape','metal')
h0=q+ba*.044-d*.130;cadena('humB','lowerarm01.L',np.array([h0,h0-d*.03+[.006,.010,.050],h0-d*.03+[-.006,.024,.120]]),r=.02,g=-3,k=4,kf=.4,d=.86,c=0);v,f,c=une([(*elip(h0-d*.02+np.array(o),(r_,r_,r_*.9),7,10),c_) for o,r_,c_ in(((0,0,.006),.018,'#d8d0dc'),((.014,.006,.034),.021,'#f0eaf0'),((-.010,.012,.058),.019,'#cfc6d6'),((.006,.020,.088),.016,'#f0eaf0'),((-.004,.026,.116),.010,'#ffffff'))]);mete('humoB',v,f,c,'plas',None,wc=reparte('humB',v))
dedosR(ME,M2,r=.0155,lados_='L',palma=M2,c3=OR,mat='metal')
# ---- brazo derecho: guante largo de forja con hebillas, brazalete y tatuaje de brasas
funda2('b',1.24,9,.0085,C2,lados='R',nom='guanteF',suav=2,sub=0,dec=.7,gl=.18,mat='plas',alto_=(C3,.0105,.022,'plas'));fr_=rama('R','b')
for t_ in(1.42,1.62): aro('b',t_,.016,.0062,C3,lados='R',alto=.012);fijo([(*tubo([fr_(t_)+[np.cos(q)*.015,-.052+.012*(t_-1.4),np.sin(q)*.013] for q in np.linspace(0,2*PI_,5)],.0040,up=(0,1,0),m=5,cap=False)[:2],OR)],{'lowerarm01.R':1},'hebF','metal')
aro('b',.62,.008,.0090,OR,lados='R',alto=.016,mat='metal');X['pinta_piel']=lambda Q,N,c:np.where(((Q[:,0]<-.17)&(Q[:,2]>rama('R','b')(.56)[2])&(Q[:,2]<rama('R','b')(.16)[2])&(np.sin(np.arctan2(Q[:,1]-cw0,Q[:,0]+.22)*4+Q[:,2]*70)>.42))[:,None],hx('#ff8a2a'),c)
# ---- pantalon de trabajo con rodilleras de acero, botas con puntera y espinilleras
PA=pant(AZ,z1=.14,t1=1.36,off=.014,ancho=(.75,.5,.012),sim=dict(frames=14,sobra=.05,rig=10),nom='pantalon',dec=.42,sub=1,arr=1.2,zonas=[(lambda Q,c:np.where(pz(c)>.3,.006-np.abs(np.abs(Q[:,0])-.235),-1),A2)])
for s in 'LR':
    r=rama(s,'p');sg=1 if s=='L' else -1;c=r(1.0)+[0,-.030,0];fijo([(*elip(c,(.062,.046,.070),11,16),M2),(*elip(c+[0,-.018,.002],(.048,.038,.054),10,14),ME),(*torno(c+[0,-.055,0],[(-.004,.020),(.004,.020),(.008,.012),(.009,0)],14,giro(90)),OR)]+[(*elip(c+[sx*.036,-.040,sz*.036],(.0058,)*3,5,7),OR) for sx in(1,-1) for sz in(1,-1)],{'lowerleg01.'+s:.5,'upperleg01.'+s:.5},'rodilleraA','metal')
aro('p',.90,.018,.0085,C2,alto=.015);aro('p',1.13,.018,.0085,C2,alto=.015)
funda2('p',1.28,1.98,.022,C2,nom='botaF',sub=1,dec=.48,arr=1.0,gl=.22,mat='plas',alto_=(C3,.0115,.026,'plas'))
for t_ in(1.46,1.64,1.82):
    aro('p',t_,.019,.0070,NE,alto=.013)
    for s in 'LR': r=rama(s,'p');fijo([(*caja(r(t_)+[(.02 if s=='L' else -.02),-.064+.010*(t_-1.4),0],(.013,.006,.012),None,.2),OR)],{'lowerleg01.'+s:1},'hebBo','metal')
calza(C2,'#1c1218',punta=ME,talon=M2,vira=OR,cordon=None,cana=.050,alto=.042,ancho=1.22,mat='plas')
def mk(k,po,**q): return [po([(.10,.33),(.245,.37),(.25,.325),(.12,.285)],'#2a1a20',.55)] if k else [po([(-.17,.60),(-.145,.60),(-.185,.49),(-.200,.49)],'#4a2a1c',.75)]
termina();caraw(ojo=('#a03800','#ff8a1e','#ffe88a'),ceja='#5a1a18',cg=.024,ct=.09,ca=-.03,labio='#8a3230',labio2='#b85a50',pest=.9,parpado='#c84a2a',rubor=.18,bs='torcida',colm=0,bw=.115,marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'brasa')
