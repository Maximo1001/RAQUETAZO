cuerpo('chinche',g='f',mus=.35,peso=.28,pier=-.8,hom=-.25,cint=.35,H=.372,piel='#5ab48a',piel2='#33795c',mano=.75)
cabeza(mand=.94,menton=1.02,nariz=.8,narizx=1.05,labio=.95,oreja_l=.02,pomulo=.75,moflete=.95)
RS,R2,R3,AM,A2,VI,V2,V3,CU,C2,C3,CR,CS,TU,ME,M2,OR,ON,NE,NA,VP='#ee3a98','#a81c6c','#ff8cc6','#cdee3a','#84a81c','#5a3498','#38206a','#8a62d0','#7a4a30','#4a2a1c','#b07a4c','#fbf2e6','#d8c4b4','#3ae0d0','#aeb6cc','#6a7290','#ecb83c','#a8741c','#241c34','#ff9a2e','#5ab48a'
# ---- cabeza: orejones con aros, nariz respingona, pecas; pelo fucsia electrizado con puntas verde acido
orejaG(.250,.130,VP,'#d88aa4',z=.42,sube=.40,atras=.22,muesca=((-1,.62),),aros=((1,.42,.022),(-1,.40,.018),(-1,.54,.018)),oro=OR);narizG(.052,.022,.018,VP,gancho=-.18,punta='#d07a98')
casco(lo=.82,lat=.50,nuca=.26,vol=.075,surcos=14,col=RS)
for i,(a,u1,w_) in enumerate(((-30,.50,.034),(-16,.60,.036),(-3,.54,.038),(11,.62,.034),(25,.49,.036),(-46,.42,.030),(42,.40,.030))): gordo([sobre(a*.4,.95,.10),sobre(a*.75,.86,.19),sobre(a,.72,.20),sobre(a*1.12,u1+.04,.165),sobre(a*1.2-3,u1-.02,.175)],w_,.018,col=[RS,R2,RS][i%3],pt=AM if i%2==0 else R3,g0=.66,g1=.92,n=11,punta=.12)
for i,(a,l_) in enumerate(((0,.10),(26,.07),(-24,.085),(160,.08),(200,.09),(180,.07),(130,.06),(-130,.065))): r=sobre(a,.95,.06);d=nor(r-np.array([0,.02,.62*HC]));gordo([r-d*.02,r+d*l_*.5+[.01*np.sin(i*3),0,0],r+d*l_+[.022*np.sin(i*2.3),.012,.0]],.030,.017,col=RS if i%2 else R2,pt=AM,g0=.55,g1=.85,n=8,punta=.08)
for i,a in enumerate((104,124,142,160,180,200,218,236,256)): gordo([sobre(a*.98+3,.90,.09),sobre(a,.70,.17),sobre(a,.46,.19),sobre(a+(4 if i%2 else -4),.22-.05*(i%2),.17),sobre(a+(7 if i%2 else -7),.10-.05*(i%2),.215)],.040,.020,col=[RS,R2,RS][i%3],pt=AM,g0=.70,g1=.94,n=10,punta=.10)
# coletas-explosion: cada una con cadena, quince mechones en abanico, goma de tuerca y puntas chamuscadas
for s in(1,-1):
    b=sobre(s*62,.84,.10);k=f'co{s}';Lk=np.array([b,b+[s*.080,.010,.060],b+[s*.175,.015,.060],b+[s*.260,.018,.0]]);cadena(k,'head',Lk+O,r=.045,g=3,k=13,d=.86,c=0);ej=nor(Lk[1]-b);x=nor(np.cross(ej,[0,1,0]));y=np.cross(ej,x)
    for j in range(17):
        q=j*2.4;r_=.012+.030*np.sqrt(j/17);o=x*np.cos(q)+y*np.sin(q);l_=.27-.10*(j/17)+.03*np.sin(j*1.9);p0=b+ej*.020+o*r_*.5;L=[p0,p0+ej*l_*.32+o*(r_*1.5+.018),p0+ej*l_*.62+o*(r_*2.4+.022)+[s*.018,0,.012],p0+ej*l_*.86+o*(r_*3.1+.022)+[s*.045,0,-.004],p0+ej*l_+o*(r_*3.6+.018)+[s*.075,0,-.030+.02*np.sin(q)]]
        gordo(L,.036-.010*j/17,.022,col=[RS,R2,RS,R3][j%4],pt=[AM,AM,A2][j%3],g0=.62,g1=.78,n=10,cad=k,punta=.10)
    R=alinea([0,0,1],ej);cab([(*torno(b+ej*.030,[(-.014,.036),(-.014,.050),(.014,.050),(.014,.036)],6,R),ME)]+[(*torno(b+ej*.030,[(.013,.046),(.018,.040),(.018,.030)],18,R),M2)],'tuercaG','metal')
# antiparras de alquimista levantadas: una lente grande con lupa giratoria
AC=[];AL=[];L=np.array([sobre(a,.755+.05*np.cos(np.radians(a)),.115) for a in np.linspace(-180,180,34,endpoint=False)]);AC.append((*tubo(np.concatenate([L,L[:1]]),lambda t,q:np.sqrt(1/((np.cos(q)/.0052)**2+(np.sin(q)/.0150)**2)),up=lambda q:q*[1,1,0],m=7,cap=False)[:2],C2))
for s in(1,-1):
    p=sobre(s*19,.835,.215);d=nor(p-np.array([0,.02,.62*HC]));Rr=alinea([0,0,1],d);R_=1.0 if s>0 else .84;AC+=[(*torno(p,[(-.034,.036*R_),(-.020,.046*R_),(.006,.049*R_),(.016,.048*R_),(.019,.041*R_),(.012,.038*R_)],20,Rr,cap=False),OR if s>0 else ME)]+[(*elip(p+Rr@np.array([np.sin(a)*.047*R_,np.cos(a)*.047*R_,.012]),.0050,5,6),ON if s>0 else M2) for a in np.arange(6)*PI_/3];AL+=[(*torno(p,[(.009,.039*R_),(.017,.029*R_),(.021,.0)],20,Rr),TU if s>0 else NA),(*tubo([p+Rr@np.array([-.020,.006,.020]),p+Rr@np.array([-.009,.019,.020])],.0040,m=5)[:2],'#ffffff')]
    if s>0: q=p+Rr@np.array([.050,.012,.010]);AC+=[(*tubo([q,q+Rr@np.array([.020,.022,.012]),q+Rr@np.array([.022,.046,.018])],.0042,m=6)[:2],ME),(*tubo([q+Rr@np.array([.022+np.cos(z)*.019,.064+np.sin(z)*.019,.018]) for z in np.linspace(0,2*PI_,19)],.0040,up=Rr[:,2],m=6,cap=False)[:2],ME)];AL.append((*torno(q+Rr@np.array([.022,.064,.018]),[(-.002,.017),(.002,.017),(.004,.0)],14,Rr),'#ffb8e0'))
AC.append((*tubo([sobre(-6,.83,.225),sobre(0,.845,.232),sobre(6,.83,.225)],.0085,m=8)[:2],C3));cab(AC,'gafas','metal');cab(AL,'lentes','brillo')
cab(setaG(sobre(-118,.90,.13),.036,.044,'#e84a3a',inc=(0,-34))+setaG(sobre(-104,.93,.10),.024,.030,TU,inc=(8,-20))+setaG(sobre(150,.93,.10),.030,.040,NA,inc=(-20,14)),'setasC','plas')
# ---- blusa de mangas farol con lunares, corse de cuero con cordones y hebillas, gola
yn=bon('neck01')[1]
BL_=top(CR,z0=.30,manga=.62,cuello=-.004,off=.013,infla=((.30,.34,.055),),sim=dict(frames=14,sobra=.05,rig=11),nom='blusa',dec=.42,sub=1,arr=1.1,ribc=(RS,.0075,.013));aro('b',.63,.014,.0095,RS,alto=.020);
for s in 'LR':
    fn=rama(s,'b');d=nor(fn(.75)-fn(.55));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);c=fn(.67);v,f,t,a=tubo([c+(x*np.cos(q)+y*np.sin(q))*(.058+.006*np.sin(q*9))+d*(.010*np.cos(q*9)) for q in np.linspace(0,2*PI_,46)],lambda t,q:np.sqrt(1/((np.cos(q)/.007)**2+(np.sin(q)/.019)**2)),up=d,m=6,cap=False);fijo([(v,f,CR)],{'upperarm01.'+s:.6,'lowerarm01.'+s:.4},'volante','tela')
ribete([[np.sin(a)*(.070+.013*(np.sin(a*11)>0)),yn-.004-np.cos(a)*(.074+.013*(np.sin(a*11)>0)),Z(1.20)-.010*np.cos(a)+.008*np.cos(a*11)] for a in np.linspace(0,2*PI_,66,endpoint=False)],.0075,CR,m=6,cier=True,nom='gola',alto=.021,n=88,pat=lambda t,a,v:np.where((np.sin(a)>.80)[:,None],hx(RS),hx(CR)))
cr=lambda Q,c:np.where(bw(c)>.30,-1,np.minimum(Q[:,2]-Z(.06)+.040*np.clip(1-np.abs(Q[:,0])/.07,0,1)*(Q[:,1]<cw0),Z(.60)+.030*np.sin(np.clip(np.abs(Q[:,0])/.11,0,1)*PI_)*(Q[:,1]<cw0+.03)-Q[:,2]))
CO=prenda('corse',cr,.026,CU,suav=10,dec=.5,sub=1,borde=.014,forro=C2,mat='plas',gl=.24,pliegues=arruga(.5),zonas=[(lambda Q,c:np.where(Q[:,1]<cw0,.030-np.abs(Q[:,0]),-1),V2)]);[filo(CO,l_,.0065,C3,alto=.010,nom='ribCo') for l_ in CO.lz]
for s in(1,-1): costura(CO,[frente(z,s*.034,.04) for z in(.60,.46,.32,.18,.05)],.0040,OR,alto=.007,mat='metal',nom='ojal');costura(CO,[frente(z,s*np.interp(z,[.1,.6],[.082,.100]),.04) for z in(.60,.46,.32,.18,.08)],.0032,C3,alto=.005,nom='ballena')
for i,z in enumerate((.52,.40,.28,.16)): costura(CO,[frente(z,-.036,.04),frente(z-.03,0,.05),frente(z-.06,.036,.04)],.0042,AM,alza=.008,nom='cordon',n=8);costura(CO,[frente(z,.036,.04),frente(z-.03,0,.05),frente(z-.06,-.036,.04)],.0042,AM,alza=.010,nom='cordon',n=8)
emblema(CO,.30,-.105,[(np.sin(a)*.018,np.cos(a)*.018) for a in np.arange(9)*2*PI_/9],RS,nom='chapa',mat='brillo',canto=OR)
# ---- bandolera de pociones: matraces de tres formas con corcho, liquido y etiqueta
correa((BL_,CO),[frente(.99,.130,.03),frente(.82,.085,.03),frente(.62,.010,.03),frente(.42,-.075,.03),frente(.26,-.140,.03),[-.165,cw0+.03,Z(.22)],espalda(.36,-.110,.03),espalda(.60,-.01,.03),espalda(.85,.095,.03),[.140,cw0+.01,Z(1.06)]],.0062,C2,alto=.0175,alza=.007,nom='bandol')
def frasco(p,tipo,c,R=None):
    R=np.eye(3) if R is None else R;pr=dict(bola=[(-.034,.0),(-.032,.012),(-.020,.0235),(-.004,.0245),(.010,.016),(.018,.0085),(.034,.0085)],cono=[(-.032,.0),(-.030,.0255),(-.024,.0265),(.004,.0150),(.018,.0085),(.034,.0085)],tubo=[(-.044,.0),(-.040,.009),(-.034,.0115),(.030,.0115),(.034,.0135)])[tipo];z1=pr[-1][0];lq=[(z,r*1.0) for z,r in pr if z<=(.006 if tipo!='tubo' else .031)];L=[(*torno(p,pr,12,R),'#dff4f4'),(*torno(p,[(z,r+.0012) for z,r in pr[:-2] if z<.008]+[(.0,.0)],12,R),c),(*torno(p+R@np.array([0,0,z1]),[(-.004,.0110),(.002,.0112),(.003,.0098),(.016,.0105),(.017,0)],9,R),C3)];return L+[(*elip(p+R@np.array([-.010,-.021 if tipo!='tubo' else -.0105,-.004]),(.0032,.0022,.0085),5,6,R),'#ffffff')]
F_=[]
for z,x_,tp,c_,inc in((.90,.110,'bola',TU,14),(.72,.050,'cono',RS,20),(.52,-.035,'bola',AM,24),(.34,-.108,'cono',NA,26)): p,n_,_=sobre_prenda(CO if z<.6 else BL_,frente(z,x_,.03));F_+=frasco(p+nor(n_*[1,1,0])*.036+[0,0,-.012],tp,c_,giro(6,0)@giro(0,inc*.5));F_.append((*tubo([p+nor(n_*[1,1,0])*.014+[-.026,0,.006],p+nor(n_*[1,1,0])*.058+[0,0,.004],p+nor(n_*[1,1,0])*.014+[.026,0,.006]],.0050,up=(0,0,1),m=6)[:2],CU))
fijo(F_,'spine02','frascos','brillo')
# ---- mochila-alambique: caldero de cobre, matraz que brilla, serpentin, chimenea y manometro
b=espalda(.62,0,.085);Rf=giro(-90);L=[(*torno(b+[-.030,.020,-.02],[(-.095,.0),(-.090,.045),(-.055,.078),(.0,.082),(.040,.066),(.058,.036),(.066,.036),(.070,.046),(.078,.046),(.084,.0)],24),C3),(*torno(b+[-.030,.020,-.02],[(-.012,.0855),(.006,.0855)],24),OR)]+[(*elip(b+[-.030+np.cos(q)*.086,.020+np.sin(q)*.086,-.023],.0052,5,6),ON) for q in np.arange(14)*2*PI_/14]
L+=[(*torno(b+[-.070,.010,.06],[(0,.020),(.120,.018),(.124,.028),(.146,.030),(.150,.020)],14,giro(4,-8)),ME),(*torno(b+[-.070,.010,.06],[(.052,.0225),(.064,.0225)],14,giro(4,-8)),OR),(*tubo(spl([b+[-.02,.02,.05],b+[-.01,.03,.110],b+[.050,.035,.120],b+[.094,.030,.080],b+[.098,.028,.034]],16),.0100,m=8)[:2],OR),(*torno(b+[-.030,.104,-.03],[(-.004,.030),(.006,.032),(.010,.026)],18,Rf),OR),(*tubo([b+[-.030,.116,-.03],b+[-.018,.117,-.014]],.0028,m=5)[:2],'#d8323e')]
L+=[(*caja(b+[0,-.032,-.02],(.105,.014,.125),None,.2),C2)];correa((BL_,CO),[frente(1.0,-.118,.03),frente(.86,-.128,.03),frente(.66,-.140,.03),[-.165,cw0+.02,Z(.50)],espalda(.46,-.110,.03),espalda(.66,-.085,.03),espalda(.90,-.090,.03),[-.112,cw0+.02,Z(1.07)]],.0058,C2,alto=.0135,alza=.005,nom='tirante');fijo(L,'spine02','alambique','metal');fijo([(*torno(b+[-.030,.106,-.03],[(-.003,.026),(.002,.0)],16,Rf),'#fff6e0')],'spine02','esfera','plas')
fijo([(*torno(b+[.092,.028,-.02],[(-.068,.0),(-.064,.030),(-.040,.046),(-.012,.046),(.014,.026),(.030,.014),(.054,.014),(.058,.019)],18),'#dff4f4')],'spine02','matraz','brillo');fijo([(*torno(b+[.092,.028,-.02],[(-.067,.010),(-.063,.032),(-.040,.0475),(-.020,.0480),(-.018,.0)],18),AM)]+[(*elip(b+[.092+x,.028+.047*1.0,-.036+z],r_,5,7),'#f4ffb0') for x,z,r_ in((.0,-.008,.0085),(.018,.004,.006),(-.016,.010,.005))],'spine02','liquido','luz')
# humo de la chimenea: tres bolas de colores que flotan con cadena
p=b+[-.092,.022,.215];cadena('hum','spine02',np.array([p,p+[-.010,.012,.070],p+[.006,.020,.140]]),r=.02,g=-2,k=5,kf=.4,d=.86,c=0)
v,f,c=une([(*elip(p+np.array(o)*1.0,(r_,r_,r_*.9),8,12),c_) for o,r_,c_ in(((0,0,.004),.024,V3),((.018,.004,.024),.022,R3),((-.018,.010,.034),.026,RS),((.004,.014,.062),.030,V3),((.026,.018,.084),.022,R3),((-.010,.020,.104),.024,'#ffd0ea'),((.008,.022,.138),.015,'#fff0fa'))]);mete('humo',v,f,c,'plas',None,wc=reparte('hum',v))
# ---- falda morada de picos con lunas y costuras, delantal chamuscado con manchas, enagua y cinturon
ff=lambda t,a,v:np.where((t>.90)[:,None],hx(AM),np.where((t>.80)[:,None],hx(V3),np.where((np.abs(((np.degrees(a)/20)%1)-.5)<.10)[:,None],hx(V2),hx(VI))))
falda(.13,.40,.17,ff,off=.030,nc=13,seg=2,n='fal',filas=20,forro=RS,r=.04,nt=18,tabla=.013)
A_=[]
for i,an_ in enumerate((48,82,118,150,206,240,274,310)):
    q,n_=enfal('fal',an_,Z(.13)-.205-.05*(i%2),.006);R=alinea([0,0,1],n_)@giro(0,0,i*40);r_=.034;A_.append((*placa(np.zeros(3),[(np.sin(a)*r_,np.cos(a)*r_) for a in np.linspace(-2.4,2.4,11)]+[(np.sin(a)*r_*.70+.0,np.cos(a)*r_*.70+.009) for a in np.linspace(2.2,-2.2,9)],.0035),OR));v=A_[-1][0]@np.array([[1,0,0],[0,0,1],[0,1,0]],float)@R.T+q;A_[-1]=(v,A_[-1][1],OR)
cosef('fal',A_,'lunas','metal')
dl=lambda t,a,v:np.where((t>.90)[:,None],hx('#5a4a44'),np.where((np.abs(np.degrees(a))>27)[:,None],hx(CS),hx(CR)))
falda(.13,.34,.17,dl,ang=(-33,33),off=.046,nc=5,seg=2,n='del',filas=16,nt=6,forro=CS,r=.04);pegada('del','fal')
A_=[]
for an_,z_,r_,c_ in((-14,.22,.020,AM),(-6,.255,.011,AM),(15,.18,.016,TU),(20,.27,.024,RS),(9,.285,.010,RS),(-22,.13,.012,NA)): q,n_=enfal('del',an_,Z(.13)-z_,.004);R=alinea([0,0,1],n_);A_.append((*torno(q,[(-.002,r_),(.0015,r_*.9),(.003,0)],9,R,sx=1.15),c_))
q,n_=enfal('del',0,Z(.13)-.10,.006);R=alinea([0,0,1],n_);A_+=[(*torno(q+[0,0,-.0],[(-.003,.045),(.006,.042),(.008,0)],4,R@giro(0,0,45)),CS),(*tubo([q+R@np.array([-.032,.032,.006]),q+R@np.array([.032,.032,.006])],.0050,m=6)[:2],RS)];cosef('del',A_,'manchas','tela');cosef('del',[(*tubo([q+[.012,-.004,.0],q+[.018,-.008,.066]],.0052,m=6)[:2],C3),(*elip(q+[.019,-.009,.076],(.012,.006,.017),6,9),C3)]+frasco(q+[-.012,-.010,.046],'tubo',TU),'cuchara','brillo')
cinto(.10,C2,off=.046,alto=.022,g=.007,heb=(.030,.024),heb_col=OR,trab=C3)
q0=elipse(.08,.066);G_=[];q=q0(1.42);G_+=[(*torno(q+[.012,0,-.055],[(-.050,.0),(-.046,.030),(-.020,.040),(.006,.028),(.012,.016),(.020,.022),(.024,.024)],14),V3),(*torno(q+[.012,0,-.055],[(.004,.026),(.014,.0205)],14),AM)];q=q0(-1.35);G_+=[(*caja(q+[-.006,0,-.050],(.016,.040,.050),None,.15),'#8a2a3a'),(*caja(q+[-.006,0,-.050],(.0125,.0415,.046),None,.05),'#fff0d0'),(*caja(q+[-.0235,0,-.050],(.0022,.020,.022),None,.1),OR)];fijo(G_,'spine05','bolsas','tela');fijo(setaG(q0(1.05)+[0,-.006,.010],.026,.030,TU,inc=(26,10)),'spine05','setaT','plas')
# ---- guantes largos de cuero remendados, medias a rayas con agujero, botas de hebillas
funda2('b',1.36,9,.006,CU,nom='guanteC',suav=2,sub=0,dec=.75,gl=.22,mat='plas',alto_=(C3,.0095,.020,'plas'));aro('b',1.62,.012,.0065,OR,alto=.011,mat='metal')
for s in 'LR':
    fn=rama(s,'b');sg=1 if s=='L' else -1;p=fn(1.62)+[sg*.0,-.050,0];fijo([(*tubo([p+[np.cos(z)*.014,0,np.sin(z)*.013] for z in np.linspace(0,2*PI_,5)],.0040,up=(0,1,0),m=5,cap=False)[:2],OR)],{'lowerarm01.'+s:1},'hebG','metal')
pant(RS,z1=.12,t1=1.55,off=.006,sim=None,arr=.0,dec=.45,sub=1,zonas=[(lambda Q,c:.0115-np.abs((Q[:,2]/.066)%1-.5)*.066,CR)],nom='medias')
funda2('p',.10,.52,.034,CR,nom='bombacho',sub=0,dec=.7,arr=1.0,alto_=(RS,.010,.018,'tela'));aro('p',.55,.030,.013,CR,alto=.026)
funda2('p',1.38,1.98,.020,V2,nom='botaB',sub=1,dec=.5,arr=1.1,gl=.26,mat='plas',alto_=(AM,.0095,.018,'tela'))
for t_ in(1.52,1.68):
    aro('p',t_,.026,.0062,C2,alto=.013)
    for s in 'LR': p=rama(s,'p')(t_);sg=1 if s=='L' else -1;q=P[cuer][(wf[s][cuer]>.5)];fijo([(*caja([p[0]+sg*.012,p[1]-.066,p[2]],(.013,.005,.012),None,.2),OR)],{'lowerleg01.'+s:1},'hebB','metal')
calza(V2,NE,punta=AM,talon=RS,vira=C3,cordon=None,cana=.050,alto=.036,ancho=1.22,mat='brillo',ojal=OR)
sm=lambda k,po,**q:[po([(x-.010,u),(x,u+.012),(x+.012,u+.002),(x+.002,u-.012)],'#33795c',.75) for x,u in(((.13,.30),(.18,.33),(.21,.28),(.16,.26)) if k else ((-.13,.30),(-.18,.33),(-.21,.28)))]+([po([(-.25,.20),(-.17,.24),(-.15,.21),(-.22,.17)],'#2a2438',.35)] if not k else [po([(.10,.64),(.17,.67),(.19,.64),(.13,.61)],'#2a2438',.30)])
termina();caraw(ojo=('#7a1a8a','#e85af0','#ffd8ff'),ceja='#a81c6c',cg=.022,ct=.07,cy=.545,ca=.04,labio='#8a2a5a',labio2='#b84a7a',boca1='#2a1428',sinnariz=1,linea='#2e7458',pliegue='#46987a',rub='#f06ab0',rubor=.40,bs='sonrisa',colm=1,bw=.125,pest=1.3,eh=.092,R=.078,ew=.092,dientes='#fffbe0',marcas=sm)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'chinche')
