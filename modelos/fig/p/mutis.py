cuerpo('mutis',g='m',mus=.35,peso=.10,pier=.62,hom=-.05,cint=.42,H=.286,piel='#fbf8fb',piel2='#c4b8d0',mano=.55)
cabeza(mand=.95,menton=1.0,nariz=.95,labio=.85,pomulo=.6)
PE,P2,P3,RO,R2,R3,NE,N2,N3,BL,B2,GR,AM,VE,OR='#2a2432','#15121c','#5a5068','#e02c3e','#a01a2c','#ff6a70','#221e2c','#3a3446','#565066','#fffdf8','#d8d0e2','#a8a0b8','#ffd23a','#3a9a50','#e8b84a'
yn=bon('neck01')[1]
# ---- pelo negro ondulado con caracolillos, boina de fieltro con caida, rabillo y chapa
casco(lo=.82,lat=.44,nuca=.18,vol=.060,surcos=20,col=PE,peina=.7)
for i,(a0,a1,u1,w_) in enumerate(((4,-16,.60,.032),(2,-36,.50,.034),(-2,-58,.36,.032),(8,24,.585,.030),(12,44,.47,.032),(16,62,.33,.030))): 
    b=sobre(a1,u1+.02,.18);s_=1 if a1>0 else -1;gordo([sobre(a0,.90,.08),sobre(a0+(a1-a0)*.4,.84,.18),sobre(a0+(a1-a0)*.8,.72,.205),b,b+[s_*.012,-.010,-.028],b+[s_*.026,-.008,-.040]],w_,.018,col=[PE,P2,PE][i%3],pt=P3,g0=.75,g1=1.,n=13,punta=.22)
for s in(1,-1):
    for j,(a,l_) in enumerate(((74,.105),(92,.085),(112,.080),(134,.078),(156,.078),(176,.076))): b=sobre(s*a,.42,.13);o=nor(np.array([np.sin(np.radians(s*a)),-np.cos(np.radians(s*a)),0]));gordo([sobre(s*a*.95,.80,.10),sobre(s*a,.58,.155),b,b+[0,0,-l_*.5]-o*.006,b+[0,0,-l_]+o*.012,b+[0,0,-l_*1.12]+o*.034],.036,.020,col=PE if j%2 else P2,pt=P3,g0=.75,g1=1.,n=12,punta=.20)
e=Esc(.0062);hc=np.array([-.020,.018,.955*HC]);e.elip([0,.018,.86*HC],[.116,.126,.050],RO,k=.02).elip(hc+[-.012,0,.012],[.162,.160,.044],RO,k=.030,R=giro(-6,-13)).elip(hc+[-.075,.02,-.008],[.095,.115,.046],RO,k=.04,R=giro(0,-20));e.caja([0,0,.60*HC],[.3,.3,.0555],R2,k=.004).resta();e.elip([0,.010,.62*HC],[.112,.124,.105],R2,k=.004).resta();V,T_=e.malla(3200);N_=norm_(V,T_);a=np.arctan2(V[:,0]-hc[0],V[:,1]-hc[1]);rr=np.hypot(V[:,0]-hc[0],V[:,1]-hc[1]);V=V+N_*(.0045*np.sin(a*9+rr*30)*suave((rr-.05)/.08)*(N_[:,2]>-.2))[:,None];C=np.tile(hx(RO),(len(V),1));C[N_[:,2]<-.35]=hx(R2);C[(np.sin(a*9+rr*30)<-.80)&(rr>.075)]=hx('#c4223a');en_cabeza(V,T_,C,'boina','tela')
A8=np.linspace(0,2*PI_,41);cab([(*tubo([[np.sin(t)*.117,.018-np.cos(t)*.127,.80*HC+.004*np.cos(t)] for t in A8],lambda t,q:np.sqrt(1/((np.cos(q)/.0065)**2+(np.sin(q)/.0105)**2)),up=lambda q:q*[1,1,0],m=8,cap=False)[:2],NE),(*tubo([hc+[-.024,0,.048],hc+[-.022,.0,.066],hc+[-.012,-.004,.082]],lambda t,q:.0062*(1-t*.3),m=7)[:2],R2)],'boinaR','tela');p=np.array([.070,-.092,.865*HC]);R=alinea([0,0,1],nor([.6,-.78,.2]));cab([(*torno(p,[(-.004,.019),(.003,.019),(.006,.014),(.007,0)],18,R),OR),(*torno(p,[(.0055,.0135),(.0075,.0)],16,R),BL)]+[(*elip(p+R@np.array([x,.004,.0075]),(.0022,.0036,.0012),5,6,R),NE) for x in(-.0045,.0045)]+[(*tubo([p+R@np.array([np.sin(t)*.0075,-np.cos(t)*.0065,.0080]) for t in np.linspace(-1.1,1.1,7)],.0012,m=4)[:2],NE)],'chapaB','metal')
# ---- jersey marinero de rayas, cuello barco, tirantes rojos con pinzas de laton, panuelo y margarita
ray=lambda Q,c:np.where(bw(c)>.45,.0118-np.abs(((bz(c)*.232)/.050)%1-.5)*.050,.0118-np.abs((Q[:,2]/.050)%1-.5)*.050)
JR=top(BL,z0=.10,manga=1.66,cuello=-.026,off=.009,arr=.75,dec=.42,sub=2,nom='jersey',ribc=(NE,.0062,.012),puno=(NE,.0070,.014),zonas=[(ray,NE)],sim=dict(frames=12,sobra=.03,rig=13))
for s in(1,-1):
    correa((JR,),[frente(.10,s*.082,.02),frente(.40,s*.084,.02),frente(.72,s*.092,.02),frente(.98,s*.092,.02),[s*.096,yn+.01,Z(1.10)],espalda(.90,s*.070,.02),espalda(.55,s*.030,.02),espalda(.10,-s*.060,.02)],.0052,RO,alto=.0120,alza=.006,cier=False,n=52,nom='tirante',pat=lambda t,a,v:np.where((np.abs(np.cos(a))<.35)[:,None],hx(R3),hx(RO)));p,n_,_=sobre_prenda(JR,frente(.24,s*.083,.02));cose(JR,[(*caja(p+[0,-.010,0],(.014,.005,.015),None,.2),OR),(*caja(p+[0,-.015,.003],(.009,.003,.005),None,.2),BL)],nom='pinzaT',mat='metal')
    fijo([(*caja(p+[s*k*.013,-.010,-.045],(.0055,.004,.026),giro(0,s*k*14),.2),C_) for k,C_ in((1,'#7a4a30'),(-1,'#7a4a30'))]+[(*elip(p+[s*k*.018,-.013,-.066],(.0085,.005,.0085),6,10),BL) for k in(1,-1)],'spine05','lengueta','plas')
p=espalda(.46,0,.012);fijo([(*caja(p,(.022,.006,.022),giro(0,45),.2),'#7a4a30'),(*elip(p+[0,.006,0],(.007,.004,.007),6,9),OR)],'spine03','crucetaT','plas')
ribete([[np.sin(a)*.082,yn-.008-np.cos(a)*.092,Z(1.17)+.010*np.sin(a*2)-.016*np.cos(a)] for a in np.linspace(0,2*PI_,24,endpoint=False)],.0225,RO,m=9,cier=True,nom='panuelo',alto=.030,pat=lambda t,a,v:np.where((np.sin(t*2*PI_*13)*np.cos(a*2)>.72)[:,None],hx(BL),hx(RO)));q=np.array([.050,yn-.090,Z(1.10)]);fijo([(*elip(q,(.017,.016,.015),8,11),R2)],'spine01','nudoP','tela')
for i,(dx,l_) in enumerate(((.040,.105),(.004,.090))): cinta(f'pu{i}','spine01',[q,q+[dx*.6,-.020,-l_*.45],q+[dx,-.018,-l_]],lambda t:.010+.024*np.sin(PI_*np.clip(t*.75+.03,0,1)),RO,th=.16,seg=2,g=5,k=7,c=2,d=.88,nn=9,pt=BL)
p,n_,_=sobre_prenda(JR,frente(.80,-.100,.03));n_=nor(n_+[0,-.3,.2]);fijo(list(flor(p+n_*.024,.030,BL,AM,n=9,N=n_))+[(*tubo([p+n_*.018,p+[.006,-.014,-.045],p+[.0,-.012,-.095]],.0042,m=6)[:2],VE),hoja1(p+[.004,-.014,-.050],[-.8,-.3,.35],[0,-1,0],.038,.011,VE,nerv='#8ad06a',m=6)],'spine02','margarita','tela')
# ---- guantes blancos con costuras, puño de volante; pantalon negro de talle alto con raya y tobillera
funda2('b',1.84,9,.0065,BL,nom='guanteM',suav=2,sub=0,dec=.45,alto_=(BL,.0095,.018,'tela'))
for s in 'LR':
    w=bon('wrist.'+s);k_=[bon(f'finger{i}-1.{s}') for i in(2,3,4)];d=nor(k_[1]-w);x=nor(np.cross(d,k_[2]-k_[0]));q0=bon('finger3-3.'+s)-k_[1];x=-x if x@q0>0 else x;fijo([(*tubo([k_[i]*.92+w*.08+x*.0155,k_[i]*.55+w*.45+x*.020],.0024,m=5)[:2],N3) for i in range(3)],{'wrist.'+s:1},'costuraG','tela')
PA=pant(NE,z1=.30,t1=1.90,off=.013,ancho=(.55,.6,.012),sim=dict(frames=14,sobra=.05,rig=11),nom='pantalon',dec=.42,sub=1,arr=1.1,bajo=(N2,.0075,.014),cintura=(N2,.0085,.020))
for s in(1,-1):
    for x_ in(.040,): fijo([(*elip(frente(z,s*x_,.020),(.0085,.005,.0085),6,10),BL) for z in(.20,.10)],'spine05','botonP','plas')
    costura(PA,[rama('L' if s>0 else 'R','p')(t)+[0,-.12,0] for t in np.linspace(.15,1.85,9)],.0026,N3,alto=.004,nom='raya',n=26)
aro('p',1.96,.010,.010,BL,alto=.020)
calza(BL,'#1c1824',punta=NE,talon=NE,vira=NE,cordon=NE,lengua=BL,cana=.016,alto=.022,ancho=.98,afila=.15,mat='brillo',ojal=OR)
def mk(k,po,E,**q):
    L=[po([(s*(EX-.014),.462),(s*(EX+.014),.462),(s*(EX+.003),.615),(s*(EX-.003),.615)],'#221e2c') for s in(1,-1)]+[po([(s*(EX-.012),.325),(s*(EX+.012),.325),(s*EX,.205)],'#221e2c') for s in(1,-1)] if (EX:=globals().get('EX',.165)) else [];L.append(E(.26 if k else -.26,.265,.034,.030,'#ff8a9a',.85,'b1'));return L
termina();caraw(**{**HOMBRE,**dict(ojo=('#2a3458','#5a78a8','#dcecff'),piel='#fbf8fb',ceja='#221e2c',cg=.012,ca=.06,cy=.57,ct=0,eh=.086,R=.066,ab=1.0,lb=1.0,labio='#c81e34',labio2='#ec4456',bw=.066,bs='sonrisa',boca1='#5a0a18',rubor=0,pest=.8,nariz='#a898b8',linea='#a898b8',pliegue='#c4b8d0',marcas=mk)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'mutis')
