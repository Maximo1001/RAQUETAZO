cuerpo('fosforo',g='m',mus=.45,peso=.18,pier=.55,hom=.05,cint=.35,H=.290,piel='#f8d2b0',piel2='#cc8c6a',mano=.55)
cabeza(mand=.97,menton=1.04,nariz=1.0,narizx=1.05,labio=.9,pomulo=.6)
RO,R2,R3,NA,AM,A2,BL,B2,NE,N2,N3,ME,M2,OR,MD,CR='#e23226','#a01e20','#ff6a3c','#ff962a','#ffd43a','#d89a1c','#fdf6ec','#d6cbd4','#262238','#3c3654','#17142a','#aeb6ca','#6e7690','#f2be3e','#e8c088','#f6e2ba'
yn=bon('neck01')[1]
# ---- pelo-llamarada: mechones gruesos que nacen granates y acaban en amarillo, con patillas y flequillo partido
casco(lo=.82,lat=.50,nuca=.20,vol=.060,surcos=20,col=R2,peina=.4)
rg=np.random.default_rng(7);k=0
for fila,(u_,l0,lev,n_,des) in enumerate(((.985,.205,1.38,3,0),(.93,.185,1.05,7,12),(.84,.150,.70,9,0),(.70,.120,.30,8,70),(.54,.095,-.10,6,100))):
    for i in range(n_):
        a=(i*360/n_+des) if fila<3 else (des+i*(360-2*des)/(n_-1));fr_=abs((a+180)%360-180)
        if fila in(2,) and fr_<34: continue
        b=sobre(a,u_,.045);h=np.array([np.sin(np.radians(a)),-np.cos(np.radians(a)),0]);d=nor(h*np.cos(lev)+np.array([0,.10,np.sin(lev)]));l_=l0*rg.uniform(.88,1.15);cu=np.array([0,.10,.0])*l_*(fr_>60)+np.array([0,0,.38*l_*(lev<.9)]);x=nor(np.cross(d,[0,.3,1]));s_=(-1)**(i+fila);L=[b-d*.030,b+d*l_*.28+x*s_*.010,b+d*l_*.58-x*s_*.012+cu*.35,b+d*l_*.84+x*s_*.012+cu*.75,b+d*l_+cu*1.1+x*s_*.020];gordo(L,.062-.006*fila,.034,col=[RO,R2,RO,R3][k%4],pt=[AM,NA,AM][k%3],g0=.38,g1=.74,n=11,punta=.10);k+=1
for i,(a0,a1,u1,w_) in enumerate(((-10,-40,.52,.036),(-3,-18,.60,.030),(8,20,.575,.032),(14,44,.50,.036),(-24,-62,.40,.030),(26,64,.38,.030))): gordo([sobre(a0,.93,.10),sobre(a0+(a1-a0)*.3,.87,.21),sobre(a0+(a1-a0)*.7,.75,.23),sobre(a1,u1+.06,.17),sobre(a1*1.06,u1-.04,.20)],w_,.019,col=[RO,R3,RO,R2][i%4],pt=NA if i%2 else AM,g0=.60,g1=.90,n=11,punta=.12)
# auriculares de estudio: diadema acolchada, copas con vinilo de fuego y luz
D_=np.array([[np.sin(t)*.134,.018,.130+np.cos(t)*.178] for t in np.linspace(-1.62,1.62,31)]);cab([(*tubo(D_,lambda t,q:np.sqrt(1/((np.cos(q)/.0075)**2+(np.sin(q)/.0190)**2)),up=lambda q:q-[0,.018,.13],m=8)[:2],AM),(*tubo(D_[7:24]*[1,1,1]+[0,0,-.008],.0135,up=lambda q:q-[0,.018,.13],m=9)[:2],NE)],'diadema','plas')
for s in(1,-1):
    p=np.array([s*.122,.010,.115]);R=giro(0,s*90)@giro(0,0,0);cab([(*torno(p,[(-.018,.030),(-.012,.046),(.004,.047),(.010,.040)],20,R),NE),(*torno(p,[(.006,.040),(.012,.050),(.030,.050),(.038,.043),(.040,.032)],24,R),AM),(*torno(p,[(.018,.0512),(.024,.0512)],24,R),RO),(*torno(p,[(.036,.034),(.041,.032),(.042,.0)],20,R),R2)],'copasA','brillo')
    fl=[(0,-.024),(.014,-.016),(.018,.0),(.010,.010),(.012,.024),(.002,.012),(-.004,.032),(-.014,.010),(-.018,-.002),(-.012,-.016)];v,f=placa(np.zeros(3),fl,.004);v=v@np.array([[0,1,0],[-1,0,0],[0,0,1.]]).T;v=v*[1,1,1];cab([(v+p+[s*.043,0,0],f,'#ffc23a')],'llamaA','luz')
k='cab';L=np.array([[.128,.004,.070],[.120,-.030,.010],[.108,-.070,-.070],[.100,-.098,-.170]]);cadena(k,'head',L+O,r=.012,g=6,k=6,c=2);Q=spl(L,46);v,f,_,_=tubo(np.array([q+np.array([np.sin(i*1.5),np.cos(i*1.5),0])*.0062 for i,q in enumerate(Q)]),.0030,m=5);mete('cableA',v+O,f,np.tile(hx(NE),(len(v),1)),'plas',None,wc=reparte(k,v+O))
# ---- camiseta con llama, plumifero rojo acolchado abierto con cuello alto, tiras y parche
CM=top(BL,z0=.0,manga=.30,cuello=-.012,off=.009,arr=.9,dec=.5,sub=1,nom='camiseta',ribc=(RO,.0055,.011));emblema(CM,.60,0,[(0,-.060),(.034,-.048),(.050,-.014),(.036,.012),(.040,.036),(.018,.022),(.010,.066),(-.012,.034),(-.026,.044),(-.030,.012),(-.048,-.010),(-.036,-.046)],RO,mat='tela',canto=NA,nom='llamaC');emblema(CM,.555,0,[(0,-.032),(.020,-.024),(.026,-.002),(.012,.010),(.004,.032),(-.010,.010),(-.026,-.004),(-.018,-.024)],AM,mat='tela',nom='llamaC2',alza=.014)
chq=lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.35,c_manga(c,1.62),Q[:,2]-Z(.18)),c_cuello(Q,.006)),c_abre(Q,c,lambda z:.050+.034*suave((z-.55)/.4)+.03*suave((.45-z)/.3)))
ca=lambda t:np.abs(np.sin(t*PI_))**.55
PL_=prenda('plumifero',chq,lambda Q,c:np.where(bw(c)>.4,.018+.040*ca(bz(c)*3.9+.12)*suave((bz(c)+.10)/.25),.022+.034*ca((Q[:,2]-Z(.18))/.082)),RO,suav=4,dec=.40,sub=1,borde=.020,forro=AM,gl=.10,mat='plas',pliegues=None,zonas=[(lambda Q,c:np.where(bw(c)>.4,np.minimum(bz(c)-1.05,1.31-bz(c))*.25,-1),NE),(lambda Q,c:np.where(bw(c)>.4,-1,Q[:,2]-Z(.79)),R2),(lambda Q,c:np.where(bw(c)>.4,-1,.010-np.abs(Q[:,2]-Z(.78))),AM)]);[filo(PL_,l_,.0095,NE,alto=.018,nom='ribPl') for l_ in PL_.lz]
cuelloV([(.090,-.012),(.118,.012),(.128,.040),(.124,.064),(.134,.090)],RO,col2=AM,canto=AM,ab=2.20,ond=.030,rc=.0075,mat='plas')
for s in(1,-1):
    costura(PL_,[frente(z,s*np.interp(z,[.2,.5,.9],[.075,.056,.086]),.07) for z in(.92,.76,.60,.44,.28,.20)],.0052,OR,alto=.009,mat='metal',nom='cremallera',alza=.004);p,n_,_=sobre_prenda(PL_,frente(.62,s*.062,.08));cose(PL_,[(*tubo([p+[0,-.008,0],p+[s*.004,-.014,-.034]],.0048,m=6)[:2],OR)],nom='tirador',mat='metal')
emblema(PL_,.62,0,estrella(.062,.48),AM,atras=True,nom='estrellaE',canto=NE,alza=.012);emblema(PL_,.30,-.135,[(np.sin(a)*.020,np.cos(a)*.020) for a in np.arange(14)*2*PI_/14],AM,nom='chapa',mat='brillo',canto=NE,alza=.010)
aro('b',1.63,.018,.0145,NE,alto=.024)
G_=[];LL=spl([[-.062,yn-.040,Z(1.12)],frente(.97,-.045,.026),frente(.84,0,.032),frente(.97,.045,.026),[.062,yn-.040,Z(1.12)]],19)
for i in range(19): G_.append((*elip(LL[i],(.0086,.0086,.0086) if i%2==0 else (.0058,)*3,6,9),OR))
q=LL[9];G_+=[(*caja(q+[0,-.006,-.030],(.013,.005,.018),None,.2),RO),(*caja(q+[0,-.0085,-.034],(.0135,.004,.006),None,.1),BL),(*elip(q+[0,-.004,-.010],(.006,.006,.006),6,8),OR)];fijo(G_,'spine02','cadenaO','metal')
# ---- mochila-caja de cerillas con cerillas gigantes (una encendida)
b=espalda(.50,0,.088);L=[(*caja(b+[0,.030,-.01],(.092,.040,.105),None,.12),BL),(*caja(b+[0,.030,-.01],(.096,.043,.070),None,.10),RO),(*caja(b+[0,.0725,-.01],(.060,.004,.044),None,.15),AM),(*caja(b+[.0945,.030,-.01],(.005,.034,.060),None,.1),'#6a4a3a'),(*caja(b+[-.0945,.030,-.01],(.005,.034,.060),None,.1),'#6a4a3a')];[correa((CM,PL_),[frente(1.0,s*.116,.05),frente(.84,s*.128,.07),frente(.62,s*.140,.07),[s*.200,cw0+.01,Z(.46)],espalda(.40,s*.095,.06),espalda(.62,s*.075,.06),espalda(.88,s*.085,.06),[s*.112,cw0+.02,Z(1.08)]],.0062,NE,alto=.0150,alza=.006,nom='tiranteC') for s in(1,-1)];fijo(L,'spine02','cajaC','plas');v,f=placa(np.zeros(3),[(x*1.15,y*1.15) for x,y in fl],.004);fijo([(v+b+[0,.078,-.01],f,RO)],'spine02','llamaCj','tela')
M_=[];F2=[]
for i,(x_,y_,l_,ix) in enumerate(((-.060,.020,.150,-10),(-.026,.040,.200,-4),(.010,.018,.165,3),(.034,.044,.225,7),(.066,.024,.140,13))): p0=b+[x_,y_,.085];d=nor([np.sin(np.radians(ix)),.10,1]);p1=p0+d*l_;M_+=[(*tubo([p0,p1],.0092,m=5)[:2],MD),(*elip(p1+d*.012,(.0185,.0185,.0250),8,12,alinea([0,0,1],d)),RO if i!=3 else NE)]
fijo(M_,'spine02','cerillas','plas');p0=p1=b+[.034,.044,.085]+nor([np.sin(np.radians(7)),.10,1])*.240
cadena('fue','spine02',np.array([p0,p0+[.004,.004,.055],p0+[0,.010,.120]]),r=.015,g=-3,k=6,kf=.4,d=.84,c=0);fz=lambda r_,l2,c_:(*tubo([p0+[0,0,-.030],p0+[0,0,0],p0+[.004,.003,l2*.45],p0+[-.003,.008,l2]],lambda t,q:r_*np.sin(PI_*np.clip(t*.78+.16,0,1))**1.1*(1+.10*np.sin(q*3+t*6))+.0006,m=10)[:2],c_);v,f,c=une([fz(.040,.125,NA),fz(.0425,.070,R3)]);mete('fuegoC',v,f,c,'luz',None,wc=reparte('fue',v));v,f,c=une([fz(.026,.085,AM)]);mete('fuegoD',v+[0,-.022,0],f,c,'luz',None,wc=reparte('fue',v))
# ---- mitones con nudilleras, pantalon cargo negro con llamas en los bajos, cadenas y zapatillas de bota
funda2('b',1.72,2.42,.0065,NE,nom='miton',suav=2,sub=0,dec=.6,bajo=(R2,.0045,.007),alto_=(AM,.0070,.012,'tela'))
fl_=lambda Q,am,b0,f1:pz(None) if 0 else None
def lm(b0,am,fr,ph): return lambda Q,c:(pz(c)-b0-am*np.sin(np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.165)*fr+ph)-am*.5*np.sin(np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.165)*fr*2+ph*2))*.35
PA=pant(NE,z1=.13,t1=1.80,off=.016,ancho=(.8,.7,.018),sim=dict(frames=16,sobra=.06,rig=10),nom='cargo',dec=.42,sub=1,arr=1.2,bajo=(N3,.0085,.016),zonas=[(lm(1.34,.12,5,0),R2),(lm(1.45,.12,5,.5),RO),(lm(1.56,.11,5,1.0),NA),(lm(1.68,.09,5,1.5),AM)])
for s in(1,-1): bolsillo(PA,s*.232,-.34,.040,.050,N2,N3,solapa=N2,boton_=OR) if 0 else None
for s in 'LR':
    sg=1 if s=='L' else -1;p,n_,_=sobre_prenda(PA,rama(s,'p')(.62)+[sg*.12,0,0]);fijo([(*caja(p+[sg*.004,0,-.010],(.013,.046,.050),None,.25),N2),(*caja(p+[sg*.008,0,.034],(.014,.049,.013),None,.25),N3),(*elip(p+[sg*.022,0,.030],(.005,.008,.008),6,9),OR)],{'upperleg01.'+s:1},'bolsoC','tela')
cinto(.09,BL,off=.036,alto=.018,g=.007,heb=(.034,.024),heb_col=OR,trab=N2);e_=elipse(.07,.048)
for i,(a0,a1,l_,r_) in enumerate(((.35,1.50,.115,.0068),(.42,1.42,.165,.0052))): A_=e_(a0);B_2=e_(a1);k=f'cd{i}';M2_=(A_+B_2)/2+[.030,-.012,-l_];cadena(k,'pelvis',np.array([(A_+B_2)/2+[.012,-.004,.0],(A_+B_2)/2+[.022,-.008,-l_*.5],M2_]),r=.012,g=6,k=9,kf=.6,d=.85,c=64);Q=spl([A_,A_*.7+M2_*.3+[0,-.004,-.045],M2_,B_2*.7+M2_*.3+[.006,-.0,-.045],B_2],21);G_=[(*tubo([Q[j]*.92+Q[j+1]*.08,Q[j]*.08+Q[j+1]*.92],r_*(1 if j%2 else .62),m=6)[:2],OR if i==0 else ME) for j in range(20)];v,f,c=une(G_);mete('cadenaP',v,f,c,'metal',None,wc=reparte(k,v))
calza(RO,BL,punta=BL,talon=AM,banda=NE,vira=AM,cordon=BL,lengua=AM,cana=.085,alto=.042,ancho=1.16,plataforma=.0,mat='brillo',ojal=OR,zonas=[(lambda v,y,z,x:.010-np.abs(v[:,2]-z-.048-(v[:,1]-bon('foot.L')[1])*.55),NE)])
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];sg=1 if s=='L' else -1;x0,y1,zb=q[:,0].mean(),q[:,1].max(),q[:,2].min();fijo([pluma1([x0+sg*.052,y1-.030,zb+.050+.024*j],[sg*.35,1,.42+.22*j],[sg,.1,0],.060-.006*j,.0125,[NA,AM,NA][j],pt=BL,curva=-.1,m=6) for j in range(3)],{'foot.'+s:1},'alasZ','tela')
def mk(k,po,**q): return [po([(.185,.300),(.180,.335),(.198,.328),(.206,.375),(.222,.338),(.240,.352),(.246,.310),(.216,.285)],'#ff9a2a',.95),po([(.205,.300),(.206,.325),(.216,.338),(.228,.315),(.218,.298)],'#ffd43a',.95)] if k else [po([(-.285,.350),(-.200,.366),(-.200,.348),(-.285,.330)],'#fff6e8',.95),po([(-.255,.375),(-.235,.378),(-.225,.330),(-.245,.326)],'#fff6e8',.95)]
termina();caraw(**{**HOMBRE,**dict(ojo=('#a03800','#ff8a1a','#fff08a'),ceja='#a01e20',cg=.026,ct=.08,ca=-.02,bs='sonrisa',bw=.13,colm=1,rubor=.24,pecas=4,eh=.076,pest=.6,labio='#c0685a',labio2='#e09080',lb=.7,marcas=mk)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'fosforo')
