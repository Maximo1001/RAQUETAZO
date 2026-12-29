cuerpo('cometa',g='m',mus=.55,peso=.42,pier=.20,hom=.42,cint=-.05,H=.300,piel='#2a2350',piel2='#171236',mano=.8)
BL,B2,B3,NA,N2,N3,NE,GR,G2,CY,C2,AM,VI,V2,V3,RS,OR,ON,AZ,RO,NO='#fbfaff','#d6d9ea','#a2a8c6','#f47a30','#b84c16','#ffb478','#242741','#8a90ae','#5a607e','#58ecf4','#1ca0b8','#ffd04a','#7a48dc','#43289c','#b48cff','#ff7ac8','#f2bc44','#a8781e','#3a7ae0','#e04438','#120e30'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.44);yn=bon('neck01')[1];C0=E3(0,-.004,.150);RR=.172*H_;rg=np.random.default_rng(7)
# ---- casco: cascaron blanco con franja, aro naranja con tornillos, visor con nebulosa, planeta, estrellas y mirada
na=56;ni=30;V_=[];cc=[];up=giro(-4)
for i in range(ni):
    th=PI_*(i/(ni-1))*.94
    for j in range(na):
        a=2*PI_*j/na;V_.append(np.array([np.sin(a)*np.sin(th),-np.cos(a)*np.sin(th),np.cos(th)]))
V_=np.array(V_);fd=nor(np.array([0,-1,-.03]));fro=(V_@fd)
def casq(k,lim): 
    ok=fro<lim;F_=[(i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na) for i in range(ni-1) for j in range(na)];return [q for q in F_ if ok[list(q)].all()]
F_=casq(1,.70);n0=normales(V_,F_);F_=F_ if (n0*V_).sum(1).mean()>0 else [q[::-1] for q in F_];x=V_[:,0];z=V_[:,2];cc=np.tile(hx(BL),(len(V_),1));cc[np.abs(x)<.13]=hx(NA);cc[(np.abs(np.abs(x)-.19)<.035)]=hx(B2);cc[(np.abs(z+.62)<.05)]=hx(GR);cab([(C0+V_*RR*[1,1,1.02],F_,cc),(C0+V_*RR*.965,[q[::-1] for q in F_],hx(G2))],'cascaron','brillo')
R=alinea([0,0,1],fd);rA=RR*np.sqrt(1-.68**2);cA=C0+fd*RR*.68
cab([(*tubo([cA+R@np.array([np.cos(q)*rA*1.02,np.sin(q)*rA*1.02,0]) for q in np.linspace(0,2*PI_,57)],.0165*H_,up=tuple(fd),m=9,cap=False)[:2],NA),(*tubo([cA+fd*.010+R@np.array([np.cos(q)*rA*.95,np.sin(q)*rA*.95,0]) for q in np.linspace(0,2*PI_,57)],.0070*H_,up=tuple(fd),m=7,cap=False)[:2],B2)]+[(*torno(cA+fd*.013+R@np.array([np.cos(q)*rA*1.03,np.sin(q)*rA*1.03,0]),[(0,.0075),(.004,.0070),(.006,.004)],8,R),OR) for q in np.arange(12)*PI_/6],'aroV','brillo')
# visor
nr,nt=26,72;V_=[];ph=[]
for i in range(nr):
    rr=i/(nr-1)
    for j in range(nt): t=2*PI_*j/nt;th=np.arcsin(.735)*rr*1.0;d=np.array([np.sin(th)*np.cos(t),np.sin(th)*np.sin(t),np.cos(th)]);V_.append(cA*0+C0+R@d*RR*.955);ph.append((rr,t))
V_=np.array(V_);ph=np.array(ph);F_=[(i*nt+j,i*nt+(j+1)%nt,(i+1)*nt+(j+1)%nt,(i+1)*nt+j) for i in range(nr-1) for j in range(nt)];n0=normales(V_,F_);F_=F_ if (n0@fd).mean()>0 else [q[::-1] for q in F_];rr,t=ph.T;u=rr*np.cos(t);w=rr*np.sin(t);es=np.sin(2*np.arctan2(w-.05,u+.05)-7.5*np.hypot(w-.05,u+.05));q=ruido3(np.stack([u,w,0*u],1),4.2,3);cc=np.tile(hx(NO),(len(V_),1));den=es*.55+q*.9-1.0*rr+.35;cc[den>-.55]=hx('#241a5c');cc[den>-.20]=hx(V2);cc[den>.12]=hx(VI);cc[den>.42]=hx('#b85ae0');cc[den>.70]=hx(RS);cc[rr>.93]=hx('#0a0820');cab([(V_,F_,cc)],'visor','tela')
P0=lambda x,y,k=.965:C0+R@(np.array([x,y,np.sqrt(max(0,.98-x*x-y*y))])*RR*k);sg=1 if (R@np.array([0,1.,0]))[2]>0 else -1;X1=1 if (R@np.array([1.,0,0]))[0]>0 else -1;Q0=lambda x,y,k=.965:P0(X1*x,sg*y,k);LU=[]
for i in range(44):
    r_=np.sqrt(rg.uniform(.02,.42));a_=rg.uniform(0,2*PI_);x_,y_=r_*np.cos(a_),r_*np.sin(a_);s_=rg.choice([.0022,.0022,.0032,.0046]);LU.append((*elip(Q0(x_,y_,.968),(s_,)*3,4,5),['#ffffff',CY,AM,'#ffd8f4'][i%4]))
for x_,y_,s_ in((-.42,.38,.020),(.46,-.28,.015),(.10,.52,.013)): v,f=placa(np.zeros(3),estrella(s_,.30,4) if False else [(np.sin(k*PI_/4)*(s_ if k%2<1 else s_*.26),np.cos(k*PI_/4)*(s_ if k%2<1 else s_*.26)) for k in range(8)],.002);LU.append((v+Q0(x_,y_,.985),f,'#ffffff'))
cab(LU,'estrellasC','luz')
c=Q0(.40,.34,.975);cab([(*elip(c,(.021*H_,.012,.021*H_),10,16),AM),(*elip(c+[0,-.004,.004],(.0195*H_,.011,.006),7,14),NA)],'planetaC','brillo');cab([(*tubo([c+giro(0,-24)@(np.array([np.cos(a)*.036,-.004-np.sin(a)*.010,np.sin(a)*.009])*H_) for a in np.linspace(0,2*PI_,33)],.0026,up=(0,0,1),m=5,cap=False)[:2],CY)],'anilloC','luz')
gestos(man=Q0(0,-.20,.90),par=Q0(0,.04,.96))
v,f,k_=une([(*elip(Q0(s*.215,.05,.985),(.0175*H_,.006,.0275*H_),10,16),'#ffffff') for s in(1,-1)]+[(*elip(Q0(s*.215,.05,.985)+[0,-.003,-.002],(.0115*H_,.0055,.0190*H_),9,14),CY) for s in(1,-1)]+[(*elip(Q0(s*.215,.05,.985)+[-.004,-.0085,.012],(.0045*H_,.003,.0062*H_),6,8),'#ffffff') for s in(1,-1)]);en_cabeza(v,tri_(f),k_,'ojosC','luz','par')
v,f=tubo([Q0(x,-.21-.055*np.cos(x/.15*PI_/2),.985) for x in np.linspace(-.15,.15,13)],lambda t,q:.0052*H_*np.sin(PI_*np.clip(t*.86+.07,0,1))**.5,up=(0,-1,0),m=7)[:2];cab([(v,f,'#ffffff')],'bocaC','luz');v,f=elip(Q0(0,-.275,.978),(.0165*H_,.004,.0085*H_),7,12);en_cabeza(v,tri_(f),RS,'bocaC2','luz','man')
v,f,k_=une([(*tubo([Q0(s*.13,.27,.985),Q0(s*.22,.315,.985),Q0(s*.31,.27,.985)],lambda t,q:.0042*H_*np.sin(PI_*np.clip(t*.8+.1,0,1))**.6,up=(0,-1,0),m=6)[:2],CY) for s in(1,-1)]+[(*elip(Q0(s*.36,-.10,.980),(.0135*H_,.003,.0075*H_),6,10),RS) for s in(1,-1)]);cab([(v,f,k_)],'cejasC','luz')
cab([(*tubo([Q0(x_,y_,1.0) for x_,y_ in L_],.0040,up=(0,-1,0),m=5)[:2],'#ffffff') for L_ in(((-.56,.14),(-.50,.34),(-.36,.50)),((-.24,.58),(-.17,.605)))],'reflejoC','brillo')
AC=[]
for s in(1,-1):
    p=C0+[s*RR*.985,.012,-.004];Rr=giro(0,s*90);AC+=[(*torno(p,[(-.010,.050),(.008,.052),(.018,.046),(.022,.036)],24,Rr),NA),(*torno(p,[(.018,.034),(.028,.030),(.030,.018)],20,Rr),GR),(*torno(p,[(.028,.016),(.036,.013),(.037,0)],14,Rr),CY if s>0 else AM)]+[(*caja(p+[s*.010,-.052,.030],(.014,.030,.013),giro(18),.3),B2),(*torno(p+[s*.010,-.084,.021],[(-.003,.012),(.004,.0125),(.006,0)],14,giro(100)),AM)]
b=C0+[RR*.98,.030,.050];AC+=[(*tubo([b,b+[.006,.006,.10],b+[.002,.010,.20]],lambda t,q:.0085*(1-.55*t),m=8)[:2],B3),(*elip(b+[.002,.010,.212],(.0165,)*3,9,13),RO)];b=C0+[-RR*.98,.030,.040];AC+=[(*tubo([b,b+[-.012,.006,.055]],.0065,m=7)[:2],B3),(*torno(b+[-.014,.006,.075],[(-.018,.004),(-.012,.020),(.0,.030),(.003,.031)],16,giro(0,-50)),B2),(*elip(b+[-.030,.006,.090],(.0065,)*3,6,9),NA)];cab(AC,'orejerasC','brillo')
# ---- traje: tela blanca hinchada con pliegues por aros, golilla metalica, panel de mandos, mangueras
TR=top(BL,z0=-.10,manga=1.66,cuello=-.030,off=lambda Q,c:.024+.012*np.exp(-((c['z']-.10)/.22)**2)*(bw(c)<.4)+.016*np.abs(np.sin(np.clip(bz(c)-.62,0,.62)*PI_/.155))**.6*(bw(c)>.35)*(bz(c)>.62)*(bz(c)<1.24)+.008*(bw(c)>.4),arr=1.2,dec=.42,sub=1,nom='trajeC',sim=None,gl=.12,zonas=[(lambda Q,c:np.where((bw(c)>.35)&(bz(c)>.60)&(bz(c)<1.26),.0075-np.abs((((bz(c)-.62)/.155))%1-.0)*.04,-1),B3),(lambda Q,c:np.where(bw(c)<.35,.0095-np.abs(np.abs(Q[:,0])-.105+.10*np.clip(.5-c['z'],0,1)*0),-1),NA)])
for t_,k_,g_ in((.40,NA,.0130),(.54,NA,.0130),(1.30,NA,.0120)): aro('b',t_,.036 if t_<1 else .034,g_,k_,alto=.018)
c=np.array([0,yn+.004,Z(1.135)]);fijo([(*torno(c,[(-.026,.158),(-.018,.166),(.010,.160),(.022,.150),(.030,.138)],40,giro(-4),sy=.94,cap=False),B2),(*torno(c,[(-.008,.168),(.002,.1675)],40,giro(-4),sy=.94,cap=False),NA)]+[(*elip(c+giro(-4)@np.array([np.cos(a)*.163,np.sin(a)*.163*.94,-.018]),(.0068,)*3,5,7),OR) for a in np.arange(18)*PI_/9],'spine01','golillaC','metal')
p=frente(.62,0,.062);w=lambda x,z,k=0:p+np.array([x,-k,z]);L=[(*caja(p,(.098,.026,.070),giro(3),.28),B2),(*caja(w(0,0,.020),(.086,.010,.058),giro(3),.2),NE)]+[(*caja(w(-.050+.0245*i,.040,.031),(.0095,.004,.0075),None,.25),[RO,AM,CY,V3][i]) for i in range(4)]+[(*torno(w(.056,.028,.030),[(0,.017),(.008,.015),(.010,0)],14,giro(90)),B3),(*caja(w(.056,.028,.041),(.0020,.002,.012),giro(0,30)),NA)]+[(*torno(w(-.056+.030*i,-.040,.028),[(0,.0085),(.010,.0075),(.012,0)],10,giro(90)),[NA,GR,GR][i]) for i in range(3)]+[(*caja(w(.052,-.032,.030),(.020,.003,.016),None,.2),B3)]+[(*caja(w(.052,-.042+.0065*i,.033),(.016,.0016,.0016)),NE) for i in range(4)];fijo(L,{'spine02':.7,'spine01':.3},'panelC','plas');fijo([(*caja(w(-.022,-.002,.030),(.048,.003,.018),None,.2),C2)]+[(*tubo([w(-.066+.011*i,-.004+[0,.002,-.002,.012,-.010,.004,0,.001,0][i],.034) for i in range(9)],.0022,up=(0,-1,0),m=4)[:2],CY),(*caja(w(.052,-.010,.031),(.0085,.003,.0085),None,.3),RO)],{'spine02':.7,'spine01':.3},'pantallaC','luz')
for s in(1,-1):
    Lm=spl([w(s*.092,-.030,.0),w(s*.140,-.075,.006),[s*.190,cw0-.100,Z(.30)],[s*.205,cw0+.020,Z(.40)],[s*.150,cw0+.190,Z(.55)]],52);v,f,t,a=tubo(Lm,lambda t,q:.0135*(1+.14*np.sin(t*2*PI_*22)),m=8);fijo([(v,f,np.where((np.sin(t*2*PI_*22)>0)[:,None],hx(NA if s>0 else GR),hx(N2 if s>0 else G2))),(*torno(Lm[1],[(-.010,.019),(.010,.019)],12,alinea([0,0,1],nor(Lm[2]-Lm[0]))),OR)],{'spine02':.6,'spine03':.4},'mangueraC','plas')
for x,z,k1,k2 in((-.125,.92,AZ,'r'),(.125,.92,NA,'e')):
    ci=[(np.sin(a)*.030,np.cos(a)*.030) for a in np.arange(18)*PI_/9];emblema(TR,z,x,ci,k1,nom='parcheC',canto=BL if 0 else OR,alza=.008);emblema(TR,z,x,[(np.sin(a)*.013,np.cos(a)*.013) for a in np.arange(12)*PI_/6] if k2=='r' else estrella(.022,.45),AM if k2=='r' else BL,nom='parcheC',alza=.014)
# ---- mochila cohete con propulsores encendidos, capa-bandera a franjas, cinturon de herramientas
b=espalda(.62,0,.155);L=[(*caja(b,(.135,.062,.170),None,.30),B2),(*caja(b+[0,.052,.030],(.090,.020,.095),None,.35),BL),(*caja(b+[0,.074,.030],(.052,.006,.052),None,.3),NE),(*caja(b+[0,.020,.176],(.100,.040,.016),None,.4),NA)]+[(*caja(b+[x,.081,.062-.030*i],(.013,.003,.0085),None,.3),[CY,AM,RO,V3][(i*2+(x>0))%4]) for i in range(3) for x in(-.022,.022)]
LL=[]
for s in(1,-1):
    q=b+[s*.110,.050,.0];L+=[(*torno(q,[(-.150,.030),(-.140,.044),(.110,.044),(.140,.036),(.165,.016),(.172,0)],20),BL),(*torno(q,[(.060,.0455),(.090,.0455)],20,cap=False),NA),(*torno(q,[(-.090,.0455),(-.070,.0455)],20,cap=False),NA),(*torno(q,[(-.205,.052),(-.200,.055),(-.170,.040),(-.145,.032)],20,cap=False),GR),(*torno(q,[(-.200,.050),(-.170,.034),(-.169,0)],20),NE)]+[(*placa(q+giro(0,0,a_)@np.array([0,.0,0]),[(.040,-.150),(.085,-.190),(.080,-.130),(.040,-.070)],.008,giro(0,0,a_)),NA) for a_ in((0,60,-60) if s>0 else (180,120,-120))]
    k=f'lla{s}';p0=q-[0,0,.170];cadena(k,'spine02',np.array([p0,p0-[0,-.01,.080],p0-[0,-.03,.190]]),r=.03,g=2,k=14,kf=.4,d=.80,c=0)
    v,f,k_=une([(*tubo([p0,p0-[0,-.006,.050],p0-[.004,-.014,.110],p0-[0,-.030,.190]],lambda t,qq,m_=m_:m_*np.sin(PI_*np.clip(t*.76+.24,0,1))**.9+.0008,m=10)[:2],kk) for m_,kk in((.042,NA),)]+[(*tubo([p0+[0,.004,0],p0-[0,-.012,.040],p0-[.0,-.016,.080],p0-[0,-.024,.130]],lambda t,qq:.028*np.sin(PI_*np.clip(t*.76+.24,0,1))**.9+.0008,m=9)[:2],AM)]);mete('llamaC',v,f,k_,'luz',None,wc=reparte(k,v))
fijo(L,{'spine01':.5,'spine02':.5},'mochilaC','brillo')
FR=[CY,AM,RS,VI,NA,BL];cp=lambda t,a,v:np.where((t>.95)[:,None],hx(OR),np.array([hx(FR[int(min(5,max(0,(np.degrees(x)-100)/160*6)))]) for x in a]))
capa(1.06,CY,nc=8,seg=5,vuelo=.26,ang=(100,260),filas=26,forro=V2,z1_=1.02,off=.070,pat=cp,nt=22,tabla=.006);rg=np.random.default_rng(3)
for i in range(9):
    ang=112+i*17;p,n=enfal('capa',ang,Z(-.30)-.16*(i%3),.010);x_=nor(np.cross(n,[0,0,1]));y_=np.cross(x_,n);Q=estrella(.026 if i%2 else .036,.45);V_=np.array([p+x_*a_+y_*b_ for a_,b_ in Q]+[p+n*.004]);F_=[(j,(j+1)%10,10) for j in range(10)];nn=normales(V_,F_);cosef('capa',[(V_,F_ if (nn[10]@n)>0 else [q[::-1] for q in F_],BL if i%2 else NE)],'estCapa','tela')
for s in(1,-1): q=np.array([s*.150,yn-.088,Z(1.10)]);dq=nor([s*.6,-1,.2]);fijo([(*torno(q,[(-.006,.022),(.004,.025),(.010,.018),(.011,0)],16,alinea([0,0,1],dq)),OR),(*elip(q+dq*.010,(.010,)*3,7,11),CY)],'spine01','brocheC2','metal')
cinto(.02,NA,off=.056,alto=.030,g=.0110,mat='plas');p=elipse(.02,.070)(0);fijo([(*caja(p,(.044,.012,.034),None,.3),B2),(*caja(p+[0,-.012,0],(.030,.005,.021),None,.25),NE)],'spine05','hebC','metal');fijo([(*caja(p+[0,-.017,0],(.022,.003,.013),None,.25),CY)],'spine05','hebCl','luz')
for a_,k_ in((.80,B2),(-.80,B2),(1.35,NA),(-1.35,B2)): q=elipse(.02,.082)(a_)+[0,0,-.020];Rr=giro(0,0,np.degrees(a_));fijo([(*caja(q,(.030,.022,.038),Rr,.3),k_),(*caja(q+Rr@np.array([0,-.006,.026]),(.032,.021,.013),Rr,.4),GR),(*elip(q+Rr@np.array([0,-.028,.018]),.0065,6,9),OR)],'spine05','faltC','plas')
# ---- pantalon hinchado con aros, rodilleras, botas lunares, guantes
PN=pant(BL,z1=.0,t1=1.56,off=lambda Q,c:.026+.016*np.abs(np.sin(np.clip(pz(c)-.70,0,.60)*PI_/.150))**.6*(pz(c)>.70)*(pz(c)<1.30),sim=None,arr=1.1,dec=.42,sub=1,nom='panC',gl=.12,zonas=[(lambda Q,c:np.where((pz(c)>.68)&(pz(c)<1.32),.0085-np.abs(((pz(c)-.70)/.150)%1-.0)*.06,-1),B3),(lambda Q,c:np.where((pz(c)>.04)&(pz(c)<.66),.0085-np.abs(np.degrees(np.arctan2(Q[:,1]-cw0-.004,np.abs(Q[:,0])-.095)))*.0011,-1),NA)])
for t_ in(.50,.62,1.40): aro('p',t_,.038,.0130,NA,alto=.020)
for s in 'LR':
    k=bon('lowerleg01.'+s)+[0,-.104,.0];fijo([(*caja(k,(.056,.020,.062),None,.4),GR),(*caja(k+[0,-.014,0],(.040,.014,.044),None,.4),B2)]+[(*caja(k+[0,-.029,z_],(.026,.003,.0036),None,.3),NA) for z_ in(-.018,0,.018)],{'lowerleg01.'+s:.6,'upperleg01.'+s:.4},'rodC','plas');fn=rama(s,'p');q=1 if s=='L' else -1;p=fn(.30)+[q*.134,-.0,0]
    if s=='R': fijo([(*caja(p,(.010,.046,.036),giro(0,q*-6),.2),NE)]+[(*caja(p+[q*.010,-.026+.026*j,.012-.024*i],(.003,.0085,.0075),None,.3),[CY,AM,NA,V3,CY,RS][i*3+j]) for i in range(2) for j in range(3)],{'upperleg01.'+s:1},'tecladoC','plas')
funda2('p',1.50,1.94,.034,B2,nom='canaC',suav=4,sub=1,dec=.5,mat='brillo',alto_=(NA,.0135,.022))
calza(BL,NE,punta=B3,talon=NA,banda=NA,vira=GR,cordon=None,cana=.060,alto=.050,ancho=1.40,mat='brillo',taco=.010)
funda2('b',1.60,1.90,.030,B2,nom='punoC',suav=4,sub=1,dec=.5,mat='brillo',alto_=(NA,.0120,.019),bajo=(GR,.0095,.014));funda2('b',1.84,9,.0105,NE,nom='guanteC',suav=3,sub=0,dec=.8);X['unas']=NA
for s in 'LR':
    for k in range(1,6): h,t,_=HU[f'finger{k}-3.{s}'];fijo([(*elip(h*.35+t*.65,(.0170,.0170,.0170),7,10),NA)],{f'finger{k}-3.{s}':1},'yemaC','plas')
cuelloB(.070,B3,z_=.98,anill=.08)
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel='#2a2350')

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'cometa')
