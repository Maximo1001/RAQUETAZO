cuerpo('dorna',g='f',edad=.3,mus=1,peso=.62,pier=-1,hom=.55,cint=-.55,H=.375,piel='#e8ac84',piel2='#b87858',mano=.9,baj=.05)
cabeza(mand=1.18,menton=1.05,moflete=1.12,nariz=1.25,narizx=1.35,labio=.95,ceno=.35)
PE,P2,P3='#d8541a','#a83810','#ff9040';ME,M2,M3,AZ,A2,A3,OR,ON,CU,C2,C3,BR,BL,NE,RO='#c0c9da','#8089a2','#e8eef8','#2a6474','#1a4350','#4a94a4','#eab43c','#a8761e','#8a4e26','#54301a','#b87a40','#ff8a2a','#f4eee4','#2a2430','#c8382e'
# ---- pelo recogido con ondas, dos trenzas gruesas en corona y barba trenzada con anillas
casco(lo=.80,lat=.46,nuca=.20,vol=.085,surcos=13,col=PE,peina=.4)
for a0,a1,u1,w_,c_ in((-4,-30,.60,.036,PE),(-14,-52,.52,.040,P2),(-26,-70,.42,.038,PE),(6,26,.62,.034,P2),(16,48,.54,.040,PE),(28,68,.43,.038,P2)): gordo([sobre(a0*.4,.96,.09),sobre(a0,.88,.17),sobre((a0+a1)/2,.76,.205),sobre(a1,u1+.05,.20),sobre(a1+np.sign(a1)*12,u1-.02,.17)],w_,.018,col=c_,pt=P3,g0=.3,g1=.7,n=11,punta=.35)
for s in(1,-1):
    trenza(f'cor{s}',[sobre(s*82,.46,.16),sobre(s*110,.62,.19),sobre(s*140,.72,.19),sobre(s*172,.70,.17)],.034,PE,nud=10,goma=False);trenza(f'tl{s}',[sobre(s*84,.44,.16),sobre(s*86,.28,.24),[s*.175,-.035,-.02],[s*.180,-.075,-.17]],.034,PE,nud=10,gc=OR);gordo([sobre(s*80,.40,.05),en(s*.30,.24,.02),en(s*.26,.10,.028),en(s*.22,.02,.03)],.026,.016,col=PE,pt=P3,n=8,punta=.4)
barba2((PE,P2,P3),largo=.055,ancho=.32,ini=.33,vol=1.0,bigote=0,cae=0,punta_=.3,w=.024,capas=3,mosca=False)
for x,l_ in((-.075,.17),(.0,.23),(.075,.17)): p0=en(x,.015,.030);trenza(f'bt{x}',[p0,p0+[x*.15,-.020,-l_*.35],p0+[x*.25,-.016,-l_*.7],p0+[x*.3,-.004,-l_]],.022 if x else .027,PE,nud=8,gc=OR);cab([(*torno(p0+[x*.16,-.021,-l_*.40],[(-.010,.026 if x else .030),(0,.029 if x else .033),(.010,.026 if x else .030)],12),OR if x else ME)],f'anB{x}','metal')
for i,a in enumerate((130,155,180,205,230)): gordo([sobre(a,.72,.10),sobre(a,.42,.12),sobre(a,.18,.10),sobre(a,.08,.14)],.042,.019,col=PE if i%2 else P2,pt=P3,g0=.6,g1=.95,n=8,punta=.4)
# ---- gafas de forja en la frente: cuero, laton, lentes ahumadas
AC=[];AL=[];L=np.array([sobre(a,.79+.03*np.cos(np.radians(a)),.215) for a in np.linspace(-180,180,34,endpoint=False)]);AC.append((*tubo(np.concatenate([L,L[:1]]),lambda t,q:np.sqrt(1/((np.cos(q)/.0055)**2+(np.sin(q)/.0165)**2)),up=lambda q:q*[1,1,0],m=7,cap=False)[:2],C2))
for s in(1,-1):
    p=sobre(s*19,.805,.255);d=nor(p-np.array([0,.02,.64*HC]));Rr=alinea([0,0,1],d);AC+=[(*torno(p,[(-.034,.036),(-.020,.045),(.006,.049),(.016,.049),(.020,.042),(.012,.038)],22,Rr,cap=False),OR),(*torno(p,[(-.030,.041),(-.022,.047)],20,Rr),C2)]+[(*elip(p+Rr@np.array([np.sin(a)*.0475,np.cos(a)*.0475,.013]),.0052,5,6),ON) for a in np.arange(8)*PI_/4];AL+=[(*torno(p,[(.010,.039),(.018,.030),(.022,.0)],20,Rr),'#1e4a5a'),(*tubo([p+Rr@np.array([-.020,.008,.021]),p+Rr@np.array([-.010,.020,.021]),p+Rr@np.array([.006,.024,.020])],.0036,m=5)[:2],'#d8fbff')]
AC.append((*tubo([sobre(-7,.80,.265),sobre(0,.82,.275),sobre(7,.80,.265)],.0095,m=8)[:2],ON));cab(AC,'gafas','metal');cab(AL,'lentes','brillo')
for s in(1,-1): p=sobre(s*92,.30,.02);cab([(*tubo([p+[s*.016,np.sin(q)*.016,-.020+np.cos(q)*.018] for q in np.linspace(0,2*PI_,17)],.0046,up=(1,0,0),m=6,cap=False)[:2],OR),(*elip(p+[s*.016,0,-.042],(.0075,.0075,.0075),6,8),BR)],'aro','metal')
# ---- camisola acolchada, peto grabado con runas incandescentes y laminas
GB=top(AZ,z0=.0,manga=1.02,cuello=.0,off=.013,nom='gambeson',arr=.8,sub=0,dec=.55,puno=(C2,.010,.018),infla=((.6,.35,.012),),zonas=[(lambda Q,c:.0030-np.minimum(np.abs(((Q[:,0]+Q[:,2])/.050)%1-.5),np.abs(((Q[:,0]-Q[:,2])/.050)%1-.5))*.050,A3)],oculta=[lambda Q,c:np.where(bw(c)>.2,-1,np.minimum(Q[:,2]-Z(.50),Z(.90)-Q[:,2]))])
CZ=coraza(ME,z0=.40,z1=-.030,off=lambda Q,c:.034+.012*np.exp(-((c['z']-.62)/.2)**2)*(Q[:,1]<cw0),filo_=(OR,.0095,.0100),quilla=.010) if 0 else coraza(ME,z0=.40,z1=-.030,off=.038,filo_=(OR,.0095,.0100),quilla=.010)
ru=[((-.10,.78),(-.10,.62)),((-.10,.78),(-.070,.72)),((-.070,.72),(-.10,.67)),((.10,.78),(.10,.62)),((.10,.70),(.068,.76)),((.10,.70),(.068,.64)),((0,.84),(0,.58)),((0,.80),(-.030,.74)),((0,.80),(.030,.74)),((-.030,.64),(.030,.64))]
for (x0,z0_),(x1,z1_) in ru: costura(CZ,[frente(z0_,x0,.05),frente((z0_+z1_)/2,(x0+x1)/2,.05),frente(z1_,x1,.05)],.0052,BR,alto=.0060,alza=.0015,mat='luz',nom='runa',n=7)
for x,z in((-.145,.84),(.145,.84),(-.150,.50),(.150,.50),(-.05,.46),(.05,.46)): botonera(CZ,(z,),(x,),r=.0125,col=OR,alza=.004)
for i,z_ in enumerate((.30,.20,.10)): L_=prenda(f'lama{i}',lambda Q,c,z_=z_:np.where(bw(c)>.4,-1,np.minimum(Q[:,2]-Z(z_-.012),Z(z_+.135)-Q[:,2])),lambda Q,c,z_=z_:.024+.014*np.clip((z_+.135-c['z'])/.145,0,1),ME if i%2 else M2,suav=6,sub=0,mat='metal',borde=.013,tapa=False,dec=.5);[filo(L_,l_,.0062,OR,nom='fl',mat='metal') for l_ in L_.lz if L_.V[l_][:,2].mean()<Z(z_+.05)]
hombr2(AZ,OR,r=.112,n=3,col2=A2,rem=OR,dz=.024);placasB(ME,(OR,.0065,.009,'metal'),tr=((1.10,1.78),),off=.026)
guante(C2,1.74,off=.010);dorso(ME,(.009,.042,.038),mat='metal',fuera=.026)
# ---- mandil de herrera: cuero con remiendos, quemaduras y tachuelas; escarcelas de acero
mf=lambda t,a,v:np.where((t>.93)[:,None],hx(C2),np.where((np.abs(np.abs(np.degrees(a))-50)<4)[:,None],hx(C2),np.where((ruido3(v,24,4)>.60)[:,None],hx(C2),np.where((ruido3(v,20,9)>.66)[:,None],hx(NE),hx(CU)))))
falda(.06,.50,.085,mf,ang=(-60,60),off=.052,nc=7,seg=3,n='man',filas=24,nt=9,r=.045,forro=C2,mat='plas');M_=[o for o in OB if o['n']=='man'][0];mt=cKDTree(M_['V']);G_=[]
for i,j in enumerate(np.flatnonzero(M_['V'][:,2]<M_['V'][:,2].min()+.012)[::2]): p=M_['V'][j];o=nor((p-[0,cw0,p[2]])*[1,1,0]);G_.append((*elip(p+o*.004+[0,0,.022],(.0085,.0085,.0085),5,7),OR))
v,f,c=une(G_);_,ix=mt.query(v);mete('tachas',v,f,c,'metal',None,wc=[M_['wc'][i] for i in ix])
for q in(1,-1):
    for j,(l_,o_) in enumerate(((.34,.048),(.22,.062))): falda(.06,l_,.08,lambda t,a,v:np.where((t>.86)[:,None],hx(OR),np.where((np.abs(((t*3)%1)-.5)>.44)[:,None],hx(M2),hx(ME))),ang=(q*62,q*132),off=o_,nc=3,seg=1,n=f'esc{j}'+('a' if q>0 else 'b'),mat='metal',filas=11)
falda(.06,.44,.07,lambda t,a,v:np.where((t>.90)[:,None],hx(OR),hx(A2)),ang=(132,228),off=.050,nc=5,seg=3,n='tras',filas=12,forro=NE)
cinto(.07,C2,off=.066,alto=.032,heb='placa',heb_col=OR,tach=OR)
q=elipse(.02,.112)(1.15);fijo([(*tubo([q+[0,0,.05],q+[.004,-.004,-.150]],.0100,m=8)[:2],C3),(*caja(q+[0,0,.066],(.046,.017,.020),None,.3),ME),(*caja(q+[.050,0,.066],(.008,.020,.023),None,.3),M2),(*tubo([q+[-.017,-.014,.018],q+[.017,-.014,.018]],.0085,m=6)[:2],CU)],'spine05','martillito','metal')
q=elipse(.02,.112)(-1.15);fijo([(*tubo([q+[s*.018,-.004,.05],q+[s*.006,-.006,-.02],q+[-s*.012,-.006,-.110]],.0070,m=7)[:2],M2) for s in(1,-1)]+[(*elip(q+[0,-.010,-.016],(.011,.008,.011),6,9),OR),(*tubo([q+[-.024,-.014,.020],q+[.024,-.014,.020]],.0085,m=6)[:2],CU)],'spine05','tenazas','metal')
# ---- martillo de guerra a la espalda, con cabeza al rojo
e=espalda(.62,0,.115);d=nor(np.array([.52,0,.86]));x=nor(np.cross(d,[0,1,0]));R=np.column_stack([x,np.cross(d,x),d]);t0,t1=e-d*.42,e+d*.34;c=t1+d*.030;L=[(*tubo([t0,t1],.0155,m=10)[:2],C2)]+[(*tubo([e+d*q,e+d*(q+.030)],.0190,m=10)[:2],C3) for q in(-.30,-.20,-.10,.0,.10)]+[(*torno(t0,[(-.016,.0),(-.012,.022),(.010,.024),(.018,.017)],12,R),OR),(*caja(c,(.108,.062,.062),R,.26),M2)]+[(*caja(c+x*s*.098,(.022,.074,.074),R,.22),ME) for s in(1,-1)]+[(*caja(c+x*s*.060,(.008,.068,.068),R,.22),OR) for s in(1,-1)]+[(*torno(c+d*.062,[(-.004,.026),(.010,.024),(.022,.010),(.024,0)],12,R),OR)];fijo(L,'spine01','maza','metal')
fijo([(*caja(c+R@np.array([sx*.022,sy*.064,0]),(.0055,.003,.034),R),BR) for sx in(1,-1) for sy in(1,-1)]+[(*caja(c+R@np.array([0,sy*.064,sz*.018]),(.026,.003,.0055),R@giro(0,sz*24)),BR) for sy in(1,-1) for sz in(1,-1)]+[(*caja(c+x*s*.121,(.0022,.050,.050),R,.3),'#ffb43a') for s in(1,-1)],'spine01','mazaL','luz')
correa((CZ,GB),[[-.10,bon('neck01')[1]-.02,Z(1.13)],frente(.98,-.105,.05),frente(.80,-.055,.05),frente(.60,.015,.05),frente(.44,.085,.05),elipse(.30,.05)(1.35),espalda(.40,.10,.05),espalda(.66,.0,.05),espalda(.94,-.085,.045)],.0060,C2,alto=.020,alza=.012,nom='correaM')
# ---- botas herradas con remate de borrego, grebas y pantalon
pant(NE,z1=.1,t1=1.4,off=.012,sim=None,arr=.9,dec=.4,sub=0);placasB(ME,(OR,.0070,.0095,'metal'),tr=((1.20,1.86),),off=.030,k='p',cop=.070)
for s in 'LR': r=rama(s,'p');pieles([r(1.10)+np.array([np.sin(a)*.082,-np.cos(a)*.086,0]) for a in np.linspace(0,2*PI_,14)[:-1]],.062,.017,(BL,'#dcd0c0',BL),n=16,filas=3,ce=r(1.10),hueso={'lowerleg01.'+s:1},nom='borrego',s=7,cae=.75,sal=.55)
calza(C2,'#1c1214',punta=ME,talon=M2,vira=OR,cordon=None,cana=.050,alto=.040,ancho=1.24,ojal=OR)
termina();caraw(ojo=('#1a3a7a','#3a78d8','#c0e0ff'),ceja='#a83c12',cg=.030,ct=.05,cy=.53,eh=.070,R=.062,labio='#b0504a',labio2='#c87060',pecas=5,rubor=.40,pest=.6,bs='sonrisa',arrugas=.6,marcas=lambda k,po,**q:(po([(.15,.30),(.25,.33),(.26,.27),(.17,.24)],'#3a2a30',.65),po([(-.12,.64),(-.02,.68),(-.03,.63)],'#3a2a30',.5)) if k else None)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'dorna')
