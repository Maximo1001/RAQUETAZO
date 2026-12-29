cuerpo('bigotes',g='m',mus=.9,peso=.45,pier=.30,hom=.75,cint=.15,H=.320,piel='#3a3e58',piel2='#1e2034',mano=.9)
AC_,A2,A3,A4,OR,ON,O3,NE,N2,RO,R2,R3,AZ,Z2,Z3,BL,B2,MR,M2,M3,RS,CU,K2,AM,A5='#aab6d2','#717c9e','#dfe6f8','#4a5276','#f2ba40','#a8741e','#ffe79a','#171527','#2c2c48','#d63a40','#8c1e2a','#ff7e72','#3460c4','#1e3a80','#84aaf0','#fbf7ee','#d6cebe','#a8744e','#744a30','#e0b48a','#f49cac','#74482c','#482a18','#ffcc3e','#e09a24'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.44);yn=bon('neck01')[1];rg=np.random.default_rng(2)
def met(V,N,s=0): C=np.tile(hx(AC_),(len(V),1));C[N[:,2]<-.30]=hx(A2);C[(N[:,2]>.62)]=hx(A3);C[ruido3(V,14,s)>.42]=hx(A2);return C
# ---- yelmo abierto: cuenco facetado con cresta, visera levantada articulada, babera, cabina con palancas
CC=E3(0,.004,.150)
na,ni=64,26;V_=[];
for i in range(ni):
    z=-.115+.262*i/(ni-1);r=np.interp(z,[-.115,-.080,-.02,.06,.105,.130,.143,.147],[.118,.132,.142,.140,.118,.084,.040,.0])
    for j in range(na): a=2*PI_*j/na;k=1+.030*np.exp(-((np.abs((a+PI_)%(2*PI_)-PI_)-PI_)/.10)**2);V_.append(np.array([np.sin(a)*r,-np.cos(a)*r*1.05*k,z]))
V_=np.array(V_)*H_+CC;an=np.arctan2(V_[:,0],-(V_[:,1]-CC[1]));zz=(V_[:,2]-CC[2])/H_;hue=(np.abs(an)<.94)&(zz>-.066)&(zz<.094);F_=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(ni-1) for j in range(na)];F_=[q for q in F_ if not hue[list(q)].any()];n0=normales(V_,F_);F_=F_ if ((V_-CC)*n0).sum(1).mean()>0 else [q[::-1] for q in F_];n0=normales(V_,F_);C=met(V_,n0,1);C[np.abs(((an/(2*PI_)*8)%1)-.0)<.035]=hx(A4);C[np.abs(zz+.092)<.012]=hx(OR);cab([(V_,F_,C),(V_*.96+CC*.04,[q[::-1] for q in F_],N2)],'yelmo','metal')
# marco del hueco
bd=[E3(np.sin(a)*.142,-np.cos(a)*.149,0)*1. for a in np.linspace(-.90,.90,15)];mk_=[CC+[q[0],q[1],-.072*H_] for q in bd]+[CC+[q[0]*k,q[1]*k,z*H_] for q,k,z in((bd[-1],1.0,-.03),(bd[-1],1.0,.03),(bd[-1],.96,.07))]+[CC+[q[0]*.93,q[1]*.93,.090*H_] for q in bd[::-1]]+[CC+[q[0]*k,q[1]*k,z*H_] for q,k,z in((bd[0],.96,.07),(bd[0],1.0,.03),(bd[0],1.0,-.03))];mk_=np.array(mk_+mk_[:1]);AC=[(*tubo(spl(mk_,80),.0088*H_,up=lambda q:(q-CC),m=8,cap=False)[:2],OR)]
# cabina
cab([(*elip(CC+E3(0,.010,-.004),E3(.126,.118,.100),12,22),NE)],'cabina','tela')
# visera levantada: placa con rendijas, pivotes
A_=np.linspace(-1.06,1.06,21);VV=[];Rv=giro(-58)
for k,(r,z) in enumerate(((.150,-.050),(.158,-.020),(.170,.010),(.158,.040),(.148,.060))): VV+=[CC+Rv@(E3(np.sin(a)*r,-np.cos(a)*(r*1.03+.030*np.exp(-(a/.42)**2)*(1-abs(k-2)*.4)),z)) for a in A_]
VV=np.array(VV);F_=[(i*21+j,i*21+j+1,(i+1)*21+j+1,(i+1)*21+j) for i in range(4) for j in range(20)];n0=normales(VV,F_);F_=F_ if ((VV-CC)*n0).sum(1).mean()>0 else [q[::-1] for q in F_];n0=normales(VV,F_);C=met(VV,n0,4);AC+=[(np.concatenate([VV+n0*.004,VV-n0*.004]),F_+[tuple(k+105 for k in q[::-1]) for q in F_],np.concatenate([C,np.tile(hx(A4),(105,1))]))]+[(*tubo(np.concatenate([VV[:21],VV[-21:][::-1],VV[:1]]),.0060*H_,up=lambda q:(q-CC),m=6,cap=False)[:2],OR)]
for z in(-.022,.004,.028):
    for s in(1,-1): AC.append((*tubo([CC+Rv@E3(np.sin(a)*.166*s*1.,-np.cos(a)*(.171+.024*np.exp(-(a/.42)**2)),z) for a in np.linspace(.16,.74,7)],lambda t,q:.0062*H_*np.sin(PI_*np.clip(t*.86+.07,0,1))**.5,up=(0,0,1),m=6)[:2],NE))
for s in(1,-1): p=CC+E3(s*.142,.006,.018);R=giro(0,s*90);AC+=[(*torno(p,[(-.010,.034),(.004,.037),(.012,.030),(.016,.016),(.017,0)],22,R),OR),(*elip(p+[s*.016,0,0],(.010,)*3,8,12),RO)]+[(*elip(p+R@np.array([np.cos(q)*.029,np.sin(q)*.029,.008]),(.0042,)*3,5,7),ON) for q in np.arange(8)*PI_/4]
# cresta metalica y penacho rojo con huesos
AC+=[(*tubo([CC+E3(0,-np.sin(a)*.150,np.cos(a)*.150-.002) for a in np.linspace(.75,-1.35,22)],.0115*H_,up=(1,0,0),m=8)[:2],OR),(*torno(CC+E3(0,.010,.150),[(-.006,.020),(.012,.018),(.022,.012),(.030,.016),(.032,0)],16),ON)];cab(AC,'herrajeY','metal')
P0_=CC+E3(0,.012,.172)
for j,(dx,dy,h_,w_,k_) in enumerate(((0,.30,.200,.034,RO),(-.10,.42,.175,.030,R3),(.10,.42,.175,.030,R2),(-.04,.62,.165,.030,RO),(.06,.70,.150,.028,R3),(0,.10,.150,.026,R3))):
    L=spl([P0_,P0_+[dx*.25,dy*.05,h_*.50],P0_+[dx*.7,dy*.22,h_*.95],P0_+[dx*1.2,dy*.42,h_*.85],P0_+[dx*1.5,dy*.55,h_*.45]],20);k=f'pen{j}';cadena(k,'head',spl(L,4)+O,r=.02,g=2,k=9,kf=.55,d=.88,c=0);v,f,t,a=tubo(L,lambda t,q,w_=w_:(w_*np.sin(PI_*np.clip(t*.84+.12,0,1))**.7*(1+.16*np.sin(t*70))+.001)*np.sqrt(1/((np.cos(q)/.42)**2+np.sin(q)**2)),up=(1,.1,0),m=9);mete('penachoB',v+O,f,np.where((np.abs(np.cos(a))>.9)[:,None],hx('#ffb0a0') if k_!=R2 else hx(RO),np.where((t>.84)[:,None],hx(R2),hx(k_))),'pelo',None,wc=reparte(k,v+O))
# ---- el raton a los mandos: cabecita con gesto propio, orejas, gorro de aviador, bufanda, manos en las palancas
M0=CC+E3(0,-.064,-.022);E9=E3;H9=H_;E3=lambda *a:E9(*a)*1.72;H_=H9*1.72;E5=lambda x,y,z:M0+E3(x,y*.92,z);e=Esc(.0046)
e.elip(E5(0,.0,.020),E3(.046,.040,.040),MR,k=.012).elip(E5(0,-.030,.006),E3(.026,.028,.019),M3,k=.012).elip(E5(0,-.052,.004),E3(.014,.012,.0115),M3,k=.010).elip(E5(0,.010,-.046),E3(.034,.030,.040),MR,k=.02)
for s in(1,-1): e.elip(E5(s*.026,-.016,.004),E3(.018,.018,.016),M3,k=.010);e.elip(E5(s*.018,-.030,.027),E3(.0135,.013,.0135),MR,k=.004).resta()
V,Tq=e.malla(2400);C=e.colores(V,.004);en_cabeza(V,Tq,C,'raton','pelo');gestos(man=E5(0,-.016,-.004),par=E5(0,-.028,.027));v,f=elip(E5(0,-.040,-.010),E3(.0125,.017,.0065),7,12);en_cabeza(v,tri_(f),M3,'mandR','pelo','man');AC=[(*elip(E5(0,-.0655,.008),E3(.0085,.007,.0070),8,12),RS),(*elip(E5(0,-.040,-.0045),E3(.0105,.013,.003),6,12),'#5a2030')]
for s in(1,-1):
    ojazo(E5(s*.0185,-.0275,.0270),.0150*H_,(s*.10,-1,.0),lad=s,iris='#3a2018',iris2='#7a4a30',tam=.76,parp=MR,parp2=M3,ceja=-4,sube=.66,baja=.24);AC+=[(*tubo([E5(s*.008,-.040,.043),E5(s*.018,-.040,.048),E5(s*.030,-.032,.045)],lambda t,q:.0030*H_,m=6)[:2],M2)]+[(*tubo([E5(s*.010,-.052,.002+.003*i),E5(s*.034,-.050,.002+.008*i),E5(s*.056,-.036,.0+.012*i)],lambda t,q:.0012*H_,m=3)[:2],BL) for i in(-1,0,1)]+[(*caja(E5(s*.0030,-.0600,-.0085),E3(.0026,.002,.0050),None,.3),BL)]
    b=M0+E9(s*.066,-.030,.068);R=alinea([0,0,1],nor([s*.45,-1,.25]));h7=H9*1.22;AC+=[(*torno(b,[(-.006*h7,.026*h7),(-.002*h7,.030*h7),(.002*h7,.028*h7),(.0005*h7,.021*h7),(-.001*h7,0)],20,R),MR),(*torno(b,[(.0008*h7,.0205*h7),(.0012*h7,0)],18,R),RS)]
    # manitas y palancas
    AC+=[(*tubo([E5(s*.030,.0,-.050),E5(s*.050,-.022,-.044),E5(s*.052,-.044,-.034)],lambda t,q:.0100*H_*(1-.25*t),m=8)[:2],RO),(*elip(E5(s*.052,-.050,-.031),E3(.0115,.0105,.0105),8,12),RS),(*tubo([E5(s*.052,-.040,-.082),E5(s*.052,-.050,-.028)],.0036*H_,m=6)[:2],A2),(*elip(E5(s*.052,-.052,-.018),E3(.0085,.0085,.0085),8,12),[RO,AM][s>0])]
AC+=[(*tubo([E5(np.sin(a)*.037,.006-np.cos(a)*.034,-.016-.004*np.cos(a)) for a in np.linspace(0,2*PI_,25)],.0105*H_,up=(0,0,1),m=8,cap=False)[:2],AZ),(*tubo([E5(.010,-.030,-.020),E5(.016,-.040,-.036),E5(.014,-.040,-.054)],lambda t,q:.0080*H_,m=7)[:2],Z3)];cab(AC,'ratonP','pelo')
E5=lambda x,y,z:CC+E9(0,-.076,.022)+E9(x,y,z);E3=E9;H_=H9;AC=[(*caja(E5(0,-.030,-.092),E3(.078,.030,.014),giro(18),.3),A4)]+[(*torno(E5(x,-.052,-.078),[(0,.0095*H_),(.005,.0085*H_),(.006,0)],12,giro(66)),k_) for x,k_ in((-.026,OR),(0,AZ),(.026,OR))]+[(*elip(E5(x,-.050,-.070),E3(.0045,.0035,.0045),5,8),k_) for x,k_ in((-.013,'#5af08a'),(.013,RO))];cab(AC,'consola','metal');E3=E9;H_=H9;cab([(*elip(CC+E3(s*.092,-.030,.050),E3(.012,.012,.014),8,12),AM) for s in(1,-1)],'faroles','luz')
# ---- armadura: peto con escudo del queso, escarcelas, hombreras con reborde, codales, manoplas articuladas; tornillos y remiendos
MA=top(N2,z0=-.08,manga=1.75,cuello=-.03,off=.004,nom='mallaB',arr=0,dec=.6,sub=0,mat='metal',gl=.3)
PT=prenda('petoB',lambda Q,c:np.minimum(np.where(bw(c)>.33,-1,Q[:,2]-Z(.16)+.030*np.clip(np.abs(Q[:,0])/.12,0,1)*(Q[:,1]<cw0)),c_cuello(Q,-.045)),lambda Q,c:.030+.020*np.exp(-(Q[:,0]/.040)**2)*(Q[:,1]<cw0)*np.clip(1.1-c['z'],0,1)+.012*np.exp(-((c['z']-.70)/.22)**2),AC_,suav=16,dec=.5,sub=1,borde=.016,forro=A4,mat='metal',gl=.55,zonas=[(lambda Q,c:np.where(ruido3(Q,12,3)>.34,.01,-1),A2),(lambda Q,c:.0040-np.abs(Q[:,2]-Z(.42)+.03*np.abs(Q[:,0])/.1),A4)]);[filo(PT,l_,.0085,OR,alto=.014,mat='metal',nom='ribPe') for l_ in PT.lz]
es=[(-.050,.052),(0,.062),(.050,.052),(.052,.0),(.030,-.044),(0,-.066),(-.030,-.044),(-.052,.0)];emblema(PT,.70,0,es,AZ,nom='escudoB',canto=OR,alza=.012,mat='brillo');emblema(PT,.70,0,[(-.034,-.012),(.034,-.018),(.034,.010),(-.030,.026)],AM,nom='quesoB',alza=.020,mat='brillo',canto=A5)
for x,z,r in((-.012,.004,.0070),(.012,-.006,.0055),(.022,.004,.0042),(-.022,-.004,.0040)): emblema(PT,.70,x*1.,[(np.sin(a)*r,z+np.cos(a)*r) for a in np.arange(10)*PI_/5],A5,nom='quesoB2',alza=.0265,mat='brillo')
for s in(1,-1):
    for z in(.94,.62,.40,.24): p,n1,_=sobre_prenda(PT,frente(z,s*np.interp(z,[.2,.6,.95],[.118,.140,.120]),.05));n1=nor(n1);cose(PT,[(*torno(np.asarray(p)+n1*.002,[(-.003,.0095),(.003,.0090),(.006,.005),(.0065,0)],12,alinea([0,0,1],n1)),OR)],nom='remB',mat='metal')
p=np.asarray(sobre_prenda(PT,espalda(.62,0,.05))[0]);fijo([(*caja(p+[0,.016,0],(.060,.014,.066),None,.3),A2),(*caja(p+[0,.030,0],(.044,.006,.050),None,.2),A4)]+[(*caja(p+[0,.037,.030-.015*i],(.034,.003,.0036),None,.3),NE) for i in range(5)]+[(*tubo([p+[s*.075,.020,-.02],p+[s*.085,.034,.090]],.0165,m=11)[:2],A2) for s in(1,-1)]+[(*torno(p+[s*.0855,.035,.094],[(-.010,.018),(.008,.022),(.010,.016),(.002,.012)],14,giro(-7)),OR) for s in(1,-1)],{'spine01':.5,'spine02':.5},'motorB','metal')
hombr2(AC_,OR,r=.118,n=4,dz=.018,paso=.038,mat='metal',col2=A2,rem=RO,inc=24)
rib=np.array([0,yn+.004,Z(1.10)]);fijo([(*torno(rib,[(-.030,.150),(-.018,.156),(.010,.140),(.040,.118),(.062,.112),(.068,.106)],36,giro(-3),cap=False),AC_),(*torno(rib,[(.054,.1145),(.066,.1125)],36,giro(-3),cap=False),OR),(*torno(rib,[(-.032,.155),(-.020,.160)],36,giro(-3),cap=False),OR)],'spine01','gorjal','metal')
placasB(AC_,(OR,.0085,.014,'metal'),tr=((.40,.88),(1.14,1.78)),off=.020,codo=True,mat='metal',k='b',cop=.058);placasB(AC_,(OR,.0085,.014,'metal'),tr=((.30,.86),(1.14,1.84)),off=.022,codo=True,mat='metal',k='p',cop=.066)
funda2('b',1.66,2.02,lambda Q,c:.022+.012*np.clip((1.95-bz(c))/.3,0,1),AC_,nom='punoB',suav=4,sub=1,dec=.5,mat='metal',gl=.5,alto_=(OR,.0095,.015,'metal'));dedosR(A2,NE,r=.0142,mat='metal',palma=A4,c3=AC_)
for s in 'LR':
    w=bon('wrist.'+s);k3=bon('finger3-1.'+s);k2=bon('finger2-1.'+s);k5=bon('finger5-1.'+s);d=nor(k3-w);kk=nor((k5-k2)-((k5-k2)@d)*d);n=np.cross(d,kk);n=n if n@(bon('finger3-3.'+s)-k3)<0 else -n;R=np.column_stack([kk,d,n]);fijo([(*caja(w*(1-t)+k3*t+n*(.026-.004*i),(.042,.016,.0055),R@giro(-14),.35),AC_ if i%2==0 else A2) for i,t in enumerate((.30,.55,.82))]+[(*elip(w*.45+k3*.55+n*.034,(.0072,)*3,6,9),OR)],{'wrist.'+s:1},'dorsoB','metal')
# ---- sobrevesta azul y blanca, cinturon, escarcelas; capa roja con quesos bordados y borde comido
cinto(.10,CU,off=.050,alto=.028,g=.0100,heb='caja',heb_col=OR,tach=OR)
sv=lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((np.degrees((a+PI_)%(2*PI_)-PI_)>0)[:,None]^(t>.48)[:,None],hx(AZ),hx(BL)))
falda(.10,.60,.09,sv,ang=(-34,34),off=.040,nc=5,seg=3,n='del',filas=20,forro=Z2,r=.055,nt=12,tabla=.004);falda(.10,.56,.09,lambda t,a,v:np.where((t>.93)[:,None],hx(OR),hx(AZ)),ang=(146,214),off=.040,nc=5,seg=3,n='tra',filas=14,forro=Z2,r=.055)
for q0 in(1,-1): falda(.10,.30,.12,lambda t,a,v:np.where((np.abs(((t*3)%1)-0)<.12)[:,None],hx(OR),np.where((np.floor(t*3)%2==0)[:,None],hx(AC_),hx(A2))),ang=(q0*46,q0*128),off=.046,nc=3,seg=1,n=f'esc{"a" if q0>0 else "b"}',filas=16,forro=A4,mat='metal',r=.05)
capa(1.12,RO,nc=9,seg=5,vuelo=.30,ang=(98,262),filas=26,forro=R2,z1_=1.02,off=.080,nt=20,tabla=.010,dient=.045,pat=lambda t,a,v:np.where((t>.94)[:,None],hx(OR),np.where((t>.90)[:,None],hx(R2),hx(RO))))
for i,(ang,z,r) in enumerate(((150,Z(.20),.034),(205,Z(.05),.040),(168,Z(-.22),.036),(228,Z(-.28),.034),(128,Z(-.35),.036),(192,Z(-.55),.040))):
    p,n=enfal('capa',ang,z,.010);x=nor(np.cross([0,0,1],n));y=np.cross(n,x);y=y if y[2]>0 else -y;w=lambda u,h,k:p+x*u*r+y*h*r+n*k;Q=[(-1,-.42),(1,-.55),(1,.25),(-.85,.72)];V_=np.array([w(a_,b_,0) for a_,b_ in Q]);F_=[(0,1,2,3)];nn=normales(V_,F_);fl=(nn[0]@n)>0;L=[(V_,F_ if fl else [F_[0][::-1]],AM)]
    for u,h,q_ in((-.3,.05,.20),(.35,-.20,.16),(.62,.02,.11)): V_=np.array([w(u+np.sin(k*PI_/5)*q_,h+np.cos(k*PI_/5)*q_,.003) for k in range(10)]);F_=[tuple(range(10))];nn=normales(V_,F_);L.append((V_,F_ if (nn[0]@n)>0 else [F_[0][::-1]],A5))
    cosef('capa',L,'quesoC','tela')
for s in(1,-1): q=np.array([s*.150,yn-.092,Z(1.08)]);dq=nor([s*.6,-1,.2]);fijo([(*torno(q,[(-.006,.026),(.004,.029),(.012,.021),(.013,0)],18,alinea([0,0,1],dq)),OR),(*elip(q+dq*.012,(.012,)*3,8,12),AZ)],'spine01','brocheB','metal')
# ---- botas de placas con puntera, espada-tenedor al cinto; todo hueco por dentro
calza(A2,A4,punta=AC_,talon=AC_,vira=OR,cordon=None,cana=.050,alto=.026,ancho=1.22,mat='metal',dientes=0,puntera=.014,afila=.4)
for s in 'LR':
    q=P[cuer][wf[s][cuer]>.5];xc=q[:,0].mean()+(.004 if s=='L' else -.004);y0_=q[:,1].min();zf=q[:,2].min();fijo([(*tubo([[xc+np.cos(a)*.052*k,y0_+.045+.036*i-abs(np.cos(a))*-.012,zf+.030+np.sin(a)*(.042+.012*i)] for a in np.linspace(.15,PI_-.15,13)],lambda t,qq:np.sqrt(1/((np.cos(qq)/.0050)**2+(np.sin(qq)/.0165)**2)),up=lambda q,c0=np.array([xc,y0_+.045+.036*i,zf+.030]):q-c0,m=8)[:2],AC_ if i%2==0 else A3) for i,k in((0,1.0),(1,1.02),(2,1.0))],{'foot.'+s:1},'laminaB','metal')
b0=np.array([.215,-.150,Z(.28)]);b1=np.array([.290,.330,Z(-.24)]);d=nor(b1-b0);R=alinea([0,0,1],d);L=[(*tubo([b0+d*.10,b1],lambda t,q:np.sqrt(1/((np.cos(q)/.011)**2+(np.sin(q)/(.026-.006*t))**2)),up=(1,0,0),m=9)[:2],CU),(*tubo([b0-d*.02,b0+d*.085],.0125,m=9)[:2],K2),(*elip(b0-d*.032,(.019,)*3,9,14),OR),(*tubo([b0+d*.092-[0,.0,.062],b0+d*.092+[0,0,.062]],.0095,m=8)[:2],OR),(*tubo([b1-d*.03,b1+d*.012],lambda t,q:.022*(1-t)+.004,m=9)[:2],OR)]+[(*tubo([b0+d*(.0+.022*i)+R@np.array([np.cos(a)*.0132,np.sin(a)*.0132,0]) for a in np.linspace(0,2*PI_,13)],.0024,m=4,cap=False)[:2],OR) for i in range(4)];fijo(L,'spine05','espadaB','metal')
sincuerpo(False);X['suela']=.026;X['unas']=None
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel='#3a3e58')

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'bigotes')
