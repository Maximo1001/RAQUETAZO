cuerpo('tizne',g='m',mus=.42,peso=.24,pier=.28,hom=-.05,cint=.25,H=.300,piel='#e8b48e',mano=.45)
cabeza(mand=.98,menton=1.0,nariz=.9,narizx=1.1,moflete=1.05,labio=.75)
PE,P2,P3='#4e2e22','#6e4430','#94603e';AZ,A2,A3,PA,PB,NA,N2,BL,RO,R2,CU,CO,C3,OR,HO='#34437e','#232c58','#5a6cae','#565e88','#3c4468','#e8822e','#b85a1a','#f8f1e6','#d23c30','#96221e','#8a5834','#56341e','#b47c48','#e8bc50','#242232'
# ---- greñas que asoman por debajo de la gorra
casco(lo=.80,lat=.44,nuca=.18,vol=.070,surcos=10,col=PE)
for a0,a1,u1,w,c in((-10,-24,.56,.032,PE),(-26,-48,.50,.036,P2),(-44,-66,.42,.032,PE),(4,16,.60,.026,P2),(18,38,.55,.036,PE),(36,58,.47,.034,P2),(-2,-10,.63,.018,P3)): gordo([sobre(a0*.7,.86,.10),sobre(a0,.80,.17),sobre((a0+a1)/2,(.80+u1)/2+.02,.225),sobre(a1,u1,.150)],w,.014,col=c,pt=P3,g0=.5,g1=.85,n=9,punta=.12)
for s in(1,-1):
    for a,u0,l,g in((68,.52,.060,26),(82,.46,.075,34),(97,.42,.080,38),(112,.38,.080,30)): e=sobre(s*a,u0,.15);d=np.array([np.sin(np.radians(s*(a+g*.3))),-np.cos(np.radians(s*(a+g*.3))),0]);gordo([sobre(s*a,.78,.10),e,e+d*.022+[0,0,-l*.6],e+d*.052+[0,0,-l*.85]],.034,.017,col=PE if a%2 else P2,pt=P3,g0=.55,g1=.9,n=9,punta=.12)
for i,a in enumerate(range(126,240,19)): e=sobre(a,.36,.14);d=np.array([np.sin(np.radians(a)),-np.cos(np.radians(a)),0]);gordo([sobre(a,.76,.10),e,e+d*.014+[0,0,-.045],e+d*.044+[0,0,-.070]],.040,.018,col=PE if i%2 else P2,pt=P3,g0=.6,g1=.9,n=9,punta=.15)
# ---- gorra de cartero: ocho gajos con costuras, visera, insignia de sobre y pluma
c=np.array([.004,.004,.90*HC]);Rg=giro(-9,9,0);T_=lambda v:c+np.asarray(v)@Rg.T;AC=[]
pf=[(-.006,.122),(.010,.126),(.026,.158),(.044,.176),(.060,.170),(.078,.128),(.088,.070),(.092,.0)];v,f=torno([0,0,0],pf,32);an=np.arctan2(v[:,0],-v[:,1]);r_=np.hypot(v[:,0],v[:,1]);v=v*(1-.045*(np.cos(an*8)>.92)*(r_>.1))[:,None]*[1,1.05,1];v[:,2]-=.018*np.sin(an+.5)*(r_/.17);AC.append((T_(v),f,np.where((np.floor((an+PI_)/(PI_/4))%2<1)[:,None],hx(AZ),hx('#2c3970'))))
for k_ in range(8): q=k_*PI_/4+.002;AC.append((*tubo(T_([[np.sin(q)*r,-np.cos(q)*r*1.05,z+.0015-.018*np.sin(q+.5)*(r/.17)] for z,r in pf[2:-1]]),.0030,m=4)[:2],A2))
AC+=[(*tubo(T_([[np.sin(q)*.126,-np.cos(q)*.132,.000] for q in np.linspace(0,2*PI_,37)]),lambda t,q:np.sqrt(1/((np.cos(q)/.006)**2+(np.sin(q)/.014)**2)),up=lambda q:(q-c)*[1,1,0],m=8,cap=False)[:2],RO),(*elip(T_([0,0,.094]),(.013,.013,.008),7,10),RO)]
u_=np.linspace(-1.12,1.12,17);vi=lambda r,h,k:np.array([[np.sin(q)*r,-np.cos(q)*(r+k*np.cos(q*1.35)**1),h-.030*k/.075*np.cos(q*1.2)] for q in u_]);A1,B1=vi(.124,-.004,.0),vi(.124,-.006,.078);n=len(u_);V_=np.concatenate([A1,(A1+B1)/2+[0,0,.008],B1,B1-[0,0,.007],(A1+B1)/2+[0,0,-.001],A1-[0,0,.009]]);F_=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(5) for i in range(n-1)];AC.append((T_(V_),F_,HO))
cab(AC,'gorra','tela');cab([(*tubo(T_(B1-[0,0,.003]),.0042,up=(0,0,1),m=6)[:2],OR),(*placa(T_([0,-.139,.022]),[(-.027,-.017),(.027,-.017),(.027,.017),(-.027,.017)],.006,Rg),OR),(*tubo(T_([[-.025,-.1435,.037],[0,-.1445,.019],[.025,-.1435,.037]]),.0026,m=5)[:2],'#8a5a18')]+[(*elip(T_([s*.127,-.030,.0]),(.008,.008,.008),6,9),OR) for s in(1,-1)],'insignia','metal')
b=T_([.112,.045,.022]);cadena('pluma','head',np.array([b,b+[.040,.010,.070],b+[.052,.055,.135],b+[.020,.110,.180]])+O,r=.03,g=1.5,k=11,kf=.6,d=.87,c=0);LL=spl([b,b+[.040,.010,.070],b+[.052,.055,.135],b+[.020,.110,.180]],18);v,f,t,a=tubo(LL,lambda t,q:(.030*np.sin(PI_*np.clip(t*.88+.10,0,1))**.7*(1+.15*np.sin(t*70))+.001)*np.sqrt(1/((np.cos(q)/.30)**2+np.sin(q)**2)),up=(1,.2,0),m=8);mete('pluma',v+O,f,np.where((np.abs(np.cos(a))>.92)[:,None],hx(C3),np.where((t>.72)[:,None],hx(HO),np.where((np.sin(t*34)>.6)[:,None],hx('#d8c8b0'),hx(BL)))),'pelo',None,wc=reparte('pluma',v+O))
# ---- camiseta marinera, chaleco naranja y chaqueta corta abierta
ab_=lambda z:.066+.030*suave((z-.2)/.7);abC=lambda z:.012+.055*suave((z-.62)/.3)
cha=lambda Q,c:np.minimum(np.minimum(c_abre(Q,c,ab_),c_bajo(Q,c,.20)),c_cuello(Q,.0))
chl=lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.35,-1,Q[:,2]-Z(.14)),c_cuello(Q,-.034)),c_abre(Q,c,abC))
CM=top(BL,z0=.10,manga=1.30,cuello=-.034,off=.009,nom='marinera',sub=1,dec=.5,arr=.7,zonas=[(lambda Q,c:np.where(bw(c)>.35,-1,.0085-np.abs((Q[:,2]/.044)%1-.5)*.044),A3)],oculta=[cha,chl])
CL=prenda('chaleco',chl,.018,NA,suav=12,dec=.45,sub=0,forro=N2,borde=.012,oculta=[cha],pliegues=arruga(.8));[filo(CL,l,.0050,N2,alto=.008,nom='ribCh') for l in CL.lz];botonera(CL,(.24,.34,.44,.54),(.024,),r=.0095,col=OR,alza=.004)
CQ=top(AZ,z0=.17,manga=1.42,cuello=-.022,off=lambda Q,c:.030+.010*np.exp(-((c['z']-.22)/.14)**2),abre=ab_,sim=dict(frames=20,sobra=.036,rig=10),infla=((1.2,.35,.008),),nom='chaqueta',dec=.36,forro=C3,borde=.014,bajo=(A2,.0075,.014),frente_=(A2,.0060,.0095),zonas=[(lambda Q,c:np.where(bw(c)>.35,np.minimum(bz(c)-.62,.72-bz(c))*.25,-1),NA)])
for s in(1,-1): bolsillo(CQ,s*.128,.36,.030,.036,'#3d4d8c',A2,solapa=A2,boton_=OR)
aro('b',1.36,.020,.018,A3,alto=.034,pat=lambda t,a,v:np.where((np.cos(a)>.2)[:,None],hx(A3),hx(AZ)));aro('b',1.42,.015,.009,A2,alto=.012)
parche(CQ,lambda Q,c:np.where((c['bLw']>.5),.028-np.hypot((c['bL']-1.02)*.22,Q[:,2]-rama('L','b')(1.02)[2]),-1),.007,NA,canto=BL,nom='codera')
# cuello con solapas
0 and cuelloV([(.090,-.012),(.104,.022),(.128,.006),(.146,-.040)],AZ,A2,canto=A3,ab=2.30)
# ---- panuelo al cuello con nudo y puntas al viento
ribete([[np.sin(a)*.074,bon('neck01')[1]-.004-np.cos(a)*.078,Z(1.185)+.010*np.sin(a*2)-.016*np.cos(a)] for a in np.linspace(0,2*PI_,26,endpoint=False)],.022,RO,m=8,cier=True,nom='panuelo',alto=.028,pat=lambda t,a,v:np.where((np.sin(a*3+t*50)>.75)[:,None],hx(R2),hx(RO)))
q=np.array([.020,bon('neck01')[1]-.100,Z(1.135)]);fijo([(*elip(q,(.021,.017,.019),7,10),R2)],'spine01','nudo','tela')
for i,(dx,l) in enumerate(((.035,.115),(-.030,.090))): cinta(f'pico{i}','spine01',[q,q+[dx*.5,-.016,-l*.45],q+[dx,-.014,-l]],lambda t:.010+.020*np.sin(PI_*np.clip(t*.8+.05,0,1)),RO,th=.30,g=5,k=7,c=2,d=.9,up=(0,-1,.2),seg=2,pt=BL,nn=8)
# ---- cartera cruzada rebosando cartas
L=[[-.062,bon('neck01')[1]-.030,Z(1.13)],frente(.98,-.064,.040),frente(.78,-.020,.044),frente(.56,.040,.050),frente(.36,.095,.055),elipse(.20,.070)(1.25),elipse(.18,.070)(1.75),elipse(.24,.060)(2.3),espalda(.45,.06,.045),espalda(.76,-.02,.042),espalda(1.0,-.060,.040)];correa((CQ,CL,CM),L,.0050,CO,alto=.0150,alza=.008,nom='correa')
q=elipse(.02,.080)(1.42);Rq=giro(0,0,81);cj=lambda d,m,col,g=0:(*caja(q+Rq@np.array(d),m,Rq@giro(0,g)),col);fijo([cj((0,0,-.040),(.072,.026,.056),CU),cj((0,-.028,-.010),(.075,.006,.036),C3),cj((0,-.030,-.046),(.076,.005,.005),CO),cj((-.074,0,-.040),(.004,.028,.058),CO),cj((.074,0,-.040),(.004,.028,.058),CO)]+[cj((x,y,z),(.034,.0022,.026),cc,g) for x,y,z,g,cc in((-.030,.010,.026,8,BL),(.020,.004,.032,-10,'#f4e2b8'),(-.006,-.008,.022,3,BL),(.036,.014,.024,14,'#c8e0f0'))]+[cj((x,-.036,-.042),(.006,.004,.017),CO) for x in(-.040,.040)],'spine05','cartera','plas');fijo([cj((x,-.041,-.036),(.009,.003,.008),OR) for x in(-.040,.040)]+[(*elip(q+Rq@np.array([.026,.000,.036]),(.007,.007,.007),6,8),RO)],'spine05','hebC','metal')
# ---- escobillon de deshollinador a la espalda
e=espalda(.72,0,.085);d=nor(np.array([.34,0,.90]));t0,t1=e-d*.36,e+d*.44;L=[(*tubo([t0,t1],.0088,up=(0,-1,0),m=7)[:2],'#a8743e'),(*tubo([e-d*.05,e+d*.06],.0115,up=(0,-1,0),m=8)[:2],RO),(*tubo([t1-d*.02,t1+d*.02],.018,m=9)[:2],'#8a90a8')];rg=np.random.default_rng(4);u_=np.cross(d,[0,1,0])
for i in range(58):
    z=1-2*(i+.5)/58;r=np.sqrt(1-z*z);g=i*2.39996;w_=np.array([r*np.cos(g),r*np.sin(g),z*.72]);l=.088*rg.uniform(.86,1.08);v,f,_,_=tubo([t1+w_*.014,t1+w_*l*.6,t1+w_*l+[0,0,-.012]],lambda t,q:.0062*(1-t*.45),up=(.3,.9,.1),m=4);L.append((v,f,HO if i%3 else '#4a4a68'))
fijo(L,'spine01','cepillo','tela');correa((CQ,CL,CM),[[.050,bon('neck01')[1]+.02,Z(1.13)],espalda(1.0,.075,.040),espalda(.72,.03,.045),espalda(.50,-.04,.045),espalda(.34,-.10,.045)],.0045,C3,alto=.010,alza=.006,cier=False,n=20,nom='correaE')
# ---- mitones, pantalon de trabajo con remiendos cosidos, calcetines y botas
guante('#3a3044',1.66,off=.006,dedos=False) if 0 else funda2('b',1.66,2.42,.006,'#3f3650',alto_=(NA,.006,.011),nom='miton',suav=3,dec=.6)
PN=pant(PA,z1=.22,t1=1.42,off=.014,ancho=(1.0,.40,.012),sim=True,dec=.34,forro=PB)
for s,x,k in((1,'L',.0),(-1,'R',.10)):
    kn=rama(x,'p')(1.0+k);parche(PN,lambda Q,c,kn=kn,x=x,s=s:np.where((Q[:,1]<kn[1]+.01)&(c['p'+x+'w']>.4),.044-np.maximum(np.abs((Q[:,0]-kn[0])*.97+(Q[:,2]-kn[2])*.2*s),np.abs((Q[:,2]-kn[2])*.97-(Q[:,0]-kn[0])*.2*s)),-1),.007,NA if s>0 else RO,canto=BL,nom=f'rem{s}')
parche(PN,lambda Q,c:np.where((Q[:,1]>cw0)&(Q[:,0]<0)&(c['pRw']>.3),.034-np.maximum(np.abs(Q[:,0]+.078),np.abs(Q[:,2]-Z(-.10))),-1),.007,A3,canto=BL,nom='remT')
aro('p',1.35,.010,.018,PB,alto=.030);aro('p',1.42,.006,.010,PA,alto=.010)
cinto(.22,CO,off=.034,alto=.016,heb='caja',heb_col=OR,tach=None)
funda2('p',1.34,1.98,.007,BL,nom='calcetin',sub=1,dec=.5,zonas=[(lambda Q,c:.0100-np.abs((Q[:,2]/.040)%1-.5)*.040,RO)])
calza('#8a5a38','#2c1c18',punta='#6a4026',talon='#6a4026',lengua='#a8724a',vira=CO,cordon='#f0d8a0',cana=.075,alto=.028,ancho=1.10,ojal=OR)
termina();caraw(**{**HOMBRE,**dict(ojo=('#1a4a8a','#3a8ae0','#bfeaff'),ceja='#3a2018',cg=.022,ct=.03,cy=.53,eh=.082,R=.070,labio='#c8685a',pecas=4,rubor=.42,bs='sonrisa',marcas=lambda k,E,po,**q:(po([(.15,.31),(.25,.34),(.255,.285),(.165,.255)],'#3a3044',.72),po([(-.05,.62),(.05,.66),(.03,.61)],'#3a3044',.6)) if k else po([(-.27,.26),(-.19,.24),(-.21,.21)],'#3a3044',.6))})
