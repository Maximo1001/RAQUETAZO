cuerpo('kefer',g='m',mus=.4,peso=.70,pier=-.35,hom=.15,cint=-.45,H=.340,piel='#1f6a78',piel2='#123848',mano=.75)
TE,T2,T3,TC,VI,V2,CR,C2,C3,OR,ON,O3,RO,R2,CU,K2,K3,NE,BL,AR,A2='#1f7484','#123e50','#36a8a8','#5ee0c4','#7a4cc8','#4a2c8c','#f4dcaa','#d8b478','#fff0cc','#f0b83e','#a8741c','#ffe69a','#d2442e','#8c2820','#7a4a2c','#4c2c1a','#a87444','#141a28','#fffaf0','#d8a860','#b07c40'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.36);yn=bon('neck01')[1]
def iris(V,N,s=0,b=(T2,TE,T3,TC,VI)):
    k=N[:,2]*.55-N[:,1]*.30+.25*np.sin(V[:,2]*16+s)+.10*ruido3(V,12,s);C=np.tile(hx(b[1]),(len(V),1));C[k<-.30]=hx(b[0]);C[k>.20]=hx(b[2]);C[k>.62]=hx(b[3]);C[(k<-.02)&(k>-.14)]=hx(b[4]);return C
# ---- cabeza: capsula lacada con rastrillo dentado, cuerno, ojos saltones con aro de oro, mandibulas moviles y antenas en abanico
e=Esc(.0060);e.elip(E3(0,.012,.145),E3(.126,.118,.112),TE,k=.03).elip(E3(0,-.070,.110),E3(.092,.070,.062),TE,k=.04).elip(E3(0,.030,.060),E3(.084,.082,.070),T2,k=.04)
e.elip(E3(0,-.092,.236),E3(.092,.066,.020),TE,k=.03,R=giro(16))
for i in range(5): a=(i-2)*.42;e.elip(E3(np.sin(a)*.094,-.092-np.cos(a)*.072,.224-.006*abs(i-2)),E3(.017,.022,.013),TE,k=.010)
for s in(1,-1): e.elip(E3(s*.060,-.086,.168),E3(.043,.034,.043),TE,k=.010).resta()
V,Tq=e.malla(4600);N=norm_(V,Tq);C=iris(V,N);u=V/H_;C[(u[:,2]<.118)&(u[:,1]<-.04)]=hx(CR);C[(np.abs(u[:,2]-.118)<.005)&(u[:,1]<-.02)]=hx(OR);en_cabeza(V,Tq,C,'capsula','brillo');gestos(man=E3(0,-.060,.082),par=E3(0,-.090,.170))
for s in(1,-1):
    ojo3(E3(s*.0610,-.092,.170),.0420*H_,(s*.28,-1,.0),'#fffdf4','#a8481c','#f0963a',pup='#120c18',tam=.80,parp=T3,parp2=TE,ceja=8,lad=s,sube=.42,baja=.70)
    c=E3(s*.0610,-.100,.170);dm=nor([s*.28,-1,0]);R=alinea([0,0,1],dm);cab([(*tubo([c+R@np.array([np.cos(q)*.0445*H_,np.sin(q)*.0445*H_,0]) for q in np.linspace(0,2*PI_,33)],.0062,up=tuple(dm),m=7,cap=False)[:2],OR)],'aroOj','metal')
    L=[E3(s*.022,-.128,.092),E3(s*.046,-.158,.082),E3(s*.040,-.180,.072),E3(s*.012,-.186,.068)];v,f,t,a=tubo(spl(L,12),lambda t,q:.0165*H_*(1-t)**.6+.002,up=(0,0,1),m=9);en_cabeza(v,tri_(f),np.where((t>.62)[:,None],hx(NE),hx(OR)),'mandK','brillo','man')
    gordo([E3(s*.030,-.128,.222),E3(s*.062,-.126,.232),E3(s*.098,-.100,.222)],.015,.010,col=T2,pt=TE,n=8,punta=.3,ref=E3(0,0,.18))
    b=E3(s*.082,-.020,.236);L=np.array([b,b+[s*.030,-.020,.062],b+[s*.074,-.030,.104],b+[s*.120,-.036,.096]]);k=f'ant{s}';cadena(k,'head',L+O,r=.015,g=-.4,k=11,kf=.55,d=.88,c=0);v,f,t,a=tubo(spl(L,18),lambda t,q:.0062*(1+.30*np.abs(np.sin(t*30))),m=7);G_=[(v,f,np.where((np.sin(t*60)>.3)[:,None],hx(TE),hx(T2)))]
    for j in range(4): d=nor(np.array([s*(.9-.1*j),-.15,-.35+.42*j]));q=L[-1];G_.append((*tubo([q,q+d*.030,q+d*.058],lambda t,qq:(.0030+.0090*t)*np.sqrt(1/((np.cos(qq)/.45)**2+np.sin(qq)**2)),up=(0,-1,0),m=8)[:2],[RO,OR,RO,OR][j]));G_.append((*elip(q+d*.060,(.0095,.006,.0095),6,9),O3))
    v,f,c=une(G_);mete('antenaK',v+O,f,c,'brillo',None,wc=reparte(k,v+O))
cab([(*elip(E3(0,-.126,.094),E3(.030,.014,.012),7,12),K2)],'bocaK','piel')
L=spl([E3(0,-.064,.246),E3(0,-.120,.318),E3(0,-.110,.392),E3(0,-.050,.462)],30);v,f,t,a=tubo(L,lambda t,q:.0420*H_*(1-t)**.62*(1+.05*np.abs(np.sin(t*24))*(t<.5))+.0014,up=(1,0,0),m=13);n0=normales(v,f);cab([(v,f,np.where((t>.80)[:,None],hx(NE),iris(v,n0,2)))],'cuernoK','brillo');AC=[]
for t_ in(.06,.20): i=int(t_*29);r_=.0420*H_*(1-t_)**.62+.002;AC.append((*torno(L[i],[(-.008,r_),(-.005,r_*1.10),(.005,r_*1.10),(.008,r_)],20,alinea([0,0,1],nor(L[i+1]-L[i])),cap=False)[:2],OR))
AC.append((*elip(L[6]+[0,-.036,-.0],(.009,.007,.009),7,10),RO));cab(AC,'aroCu','metal')
# gafas de explorador en la frente
# ---- caparazon: pronoto con reborde, elitros abombados partidos por linea de oro, puntas de alas ambar
e=Esc(.0080);z9=Z(1.0);e.elip([0,yn+.026,Z(1.06)],[.232,.196,.088],TE,k=.02);e.elip([0,yn-.02,Z(1.20)],[.100,.115,.062],T2,k=.01).resta()
for s in(1,-1): e.elip([s*.205,yn+.004,Z(1.02)],[.066,.110,.066],TE,k=.04)
V,Tq=e.malla(2600);N=norm_(V,Tq);C=iris(V,N,1);fijo([(V,[tuple(t) for t in Tq],C)],{'spine01':1},'pronoto','brillo');fijo([(*tubo([[np.sin(a)*(.236+.036*abs(np.sin(a))**4),yn+.026-np.cos(a)*.198,Z(1.03)-.020*abs(np.sin(a))] for a in np.linspace(0,2*PI_,61)],.0088,up=(0,0,1),m=7,cap=False)[:2],OR)]+[(*elip([np.sin(a)*(.240+.036*abs(np.sin(a))**4),yn+.026-np.cos(a)*.202,Z(1.03)-.020*abs(np.sin(a))],(.0105,)*3,6,9),[RO,TC][i%2]) for i,a in enumerate(np.linspace(-1.3,1.3,9))],'spine01','ribPro','metal')
b=espalda(.44,0,.0)
for s in(1,-1):
    R=giro(2,s*4,s*7);e=Esc(.0080);c=b+[s*.108,.040,-.020];e.elip(c,[.150,.155,.340],TE,k=.01,R=R);e.elip(c+[0,-.110,.02],[.16,.11,.36],T2,k=.012,R=R).resta();e.caja(c+[-s*.216,.0,0],[.106+.0,.3,.5],T2,k=.004).resta()
    V,Tq=e.malla(1900);N=norm_(V,Tq);C=iris(V,N,s*2+3);g_=np.abs((((V[:,0]-b[0])*s)/.034)%1-.5);C[(g_<.09)&(N[:,1]>-.2)]=hx(T2);C[N[:,1]<-.45]=hx(V2);k=f'el{s}';p0=b+[s*.075,.02,.24];cadena(k,'spine02',np.array([p0,p0+[s*.010,.02,-.22],p0+[s*.014,.02,-.46]]),r=.05,g=.8,k=17,kf=.35,d=.82,c=0);mete('elitro',V,[tuple(t) for t in Tq],C,'brillo',None,wc=reparte(k,V))
    ed=spl([b+[s*.008,.080,.290],b+[s*.007,.150,.170],b+[s*.007,.176,.0],b+[s*.009,.150,-.190],b+[s*.030,.085,-.310]],26);v,f=tubo(ed,.0068,up=(1,0,0),m=6)[:2];mete('ribEl',v,f,OR,'metal',None,wc=reparte(k,v))
    for j in range(3): d=nor([s*(.16+.14*j),.26,-1]);k2=[OR,'#ffc86a',C2][j];v,f,c_=cierra2([pluma1(b+[s*(.040+.040*j),.060,-.160],d,[0,1,.2],.340-.03*j,.054,k2,pt=RO,curva=-.03,m=8,tp=.85)]);mete('alaAm',v,f,c_,'pelo',None,wc=reparte(k,v))
# ---- vientre en segmentos, brazos y piernas acorazados, cuatro patitas con huesos
VT=top(CR,z0=-.12,manga=.05,cuello=-.03,off=lambda Q,c:.012+.046*np.exp(-((c['z']-.30)/.30)**2)*(bw(c)<.4)*np.clip((cw0+.03-Q[:,1])/.10,0,1)+.0105*np.abs(np.sin(np.clip((c['z']+.12)/.155,0,9)*PI_))**.6*(bw(c)<.4),arr=0,dec=.55,sub=1,nom='vientreK',mat='plas',gl=.2,zonas=[(lambda Q,c:np.where((bw(c)<.4),.0085-np.abs(((c['z']+.12)/.155+.5)%1-.5)*.060,-1),C2),(lambda Q,c:np.where(bw(c)<.5,np.abs(np.degrees(np.arctan2(Q[:,0],-(Q[:,1]-cw0))))*.0021-.150,.1),TE)])
pt_=lambda t,a,v:np.where((t>.80)[:,None],hx(NE),np.where((np.abs(((t*5)%1)-.5)<.12)[:,None],hx(OR),hx(TE)))
for s in(1,-1):
    for i in range(2):
        b2=np.array([s*.150,cw0-.050,Z(.58-.30*i)]);k=f'pt{s}{i}';L=np.array([b2,b2+[s*.095,-.040,.052],b2+[s*.150,-.075,-.020],b2+[s*.140,-.110,-.100]]);cadena(k,'spine03',L,r=.02,g=.8,k=15,kf=.32,d=.84,c=0);v,f,t,a=tubo(spl(L,24),lambda t,q:.0205*(1-.55*t)*(1+.22*np.exp(-(((t*3)%1-.5)/.3)**2)),up=(0,1,0),m=9);G_=[(v,f,pt_(t,a,v))]+[(*tubo([L[-1],L[-1]+[s*dx,-.014,-.022],L[-1]+[s*dx*1.4,-.012,-.042]],lambda t,q:.0060*(1.03-t),m=5)[:2],NE) for dx in(-.012,.012)];v,f,c=une(G_);mete('patita',v,f,c,'brillo',None,wc=reparte(k,v))
def quit(k,t0,t1,nm,off,nb): return funda2(k,t0,t1,lambda Q,c:off+.008*np.abs(np.sin(((bz(c) if k=='b' else pz(c))-t0)/(t1-t0)*nb*PI_))**.6,TE,nom=nm,suav=3,sub=1,dec=.55,mat='plas',gl=.4,zonas=[(lambda Q,c:.0065-np.abs((((bz(c) if k=='b' else pz(c))-t0)/(t1-t0)*nb+.5)%1-.5)*.07,T2),(lambda Q,c:np.where(Q[:,1]<cw0-.02,.010,-1) if 0 else -np.ones(len(Q)),TC)])
quit('b',.02,.92,'brazoK',.012,3);quit('b',1.06,1.80,'antebK',.014,3);quit('p',.10,.92,'musloK',.014,3);quit('p',1.08,1.90,'espinK',.014,3)
aro('b',1.80,.018,.0110,OR,alto=.018,mat='metal');aro('b',.95,.012,.0090,OR,alto=.014,mat='metal');aro('p',.94,.014,.0110,OR,alto=.018,mat='metal')
for s in 'LR':
    fn=rama(s,'p');q=1 if s=='L' else -1;k=bon('lowerleg01.'+s)+[0,-.066,.004];fijo([(*elip(k,(.048,.028,.052),10,16),OR),(*elip(k+[0,-.016,.004],(.026,.018,.030),9,13),RO)],{'lowerleg01.'+s:.6,'upperleg01.'+s:.4},'rodKe','metal');d=nor(fn(1.8)-fn(1.2));L=[]
    for t_ in(1.30,1.48,1.66): p=fn(t_)+[q*.064,.010,0];L.append((*tubo([p-[q*.012,0,0],p+[q*.020,.004,-.006],p+[q*.036,.006,-.022]],lambda t,qq:.0125*(1.03-t),m=7)[:2],NE))
    fijo(L,{'lowerleg01.'+s:1},'espinasK','brillo');fb=rama(s,'b');L=[]
    for t_ in(1.20,1.40,1.60): p=fb(t_);o=nor(np.array([q*.5,.8,.2]));L.append((*tubo([p+o*.050,p+o*.078,p+o*.094-[0,0,.012]],lambda t,qq:.0115*(1.03-t),m=7)[:2],NE))
    fijo(L,{'lowerarm01.'+s:1},'espinasB','brillo')
piesA(TE,T2,NE,g=.0200,l=(.110,.135,.110,.070),tarso=1.80,anc=.044);garras(NE,.018);X['unas']=NE
# ---- equipo de explorador: cinturon, faltriqueras, cantimplora, correa y pañuelo rojo; bola de arena con reliquias en su arnes
cinto(.03,CU,off=.046,alto=.026,g=.0090,heb='caja',heb_col=OR,trab=K2)
for a,w in((.95,.030),(-.95,.030),(1.7,.026)):
    p=elipse(.03,.062)(a)+[0,0,-.020];R=giro(0,0,np.degrees(a));fijo([(*caja(p,(w,.020,.034),R,.3),CU),(*caja(p+R@np.array([0,-.006,.022]),(w*1.08,.019,.013),R,.4),K3),(*elip(p+R@np.array([0,-.026,.014]),.0065,6,9),OR)],'spine05','faltK','plas')
rib=[[np.sin(a)*.100,yn-.022-np.cos(a)*(.112+.045*(np.cos(a)>0)*np.cos(a)),Z(1.215)-.040*np.cos(a)+.005*np.sin(a*4)] for a in np.linspace(0,2*PI_,30,endpoint=False)];ribete(rib,.021,RO,cier=True,m=9,nom='panK',alto=.026,pat=lambda t,a,v:np.where((np.hypot((t*18)%1-.5,((a/1.05)%1)-.5)<.24)[:,None],hx(CR),hx(RO)));q=np.array([.0,yn-.178,Z(1.165)]);fijo([(*elip(q,(.021,.016,.019),7,11),R2)],'spine01','nudoK','tela')
for i,(dx,l_) in enumerate(((-.022,.095),(.026,.110))): cinta(f'pk{i}','spine01',[q,q+[dx*.7,-.024,-l_*.5],q+[dx*1.1,-.022,-l_]],lambda t:.012+.020*np.sin(PI_*np.clip(t*.7+.1,0,1)),RO,th=.3,seg=2,g=6,k=9,c=64,up=(0,-1,0),nn=9,pt=OR)
c=b+[-.030,.265,.400];rb=.158;v,f=elip([0,0,0],1.,22,34);v=v*rb*(1+.030*np.sin(v[:,:1]*9+2)*np.cos(v[:,2:]*8));q_=ruido3(v,34,2);sp2=(np.arctan2(v[:,1],v[:,0])*3/PI_+v[:,2]*9)%1;k_=np.tile(hx(AR),(len(v),1));k_[q_>.22]=hx('#ecc482');k_[q_<-.25]=hx(A2);k_[np.abs(sp2-.5)<.10]=hx(A2);BO=[(v+c,f,k_)]
def pon(d,L): d=nor(d);R=alinea([0,0,1],d);BO.extend([(np.asarray(x[0])@R.T+c+d*rb*.98,x[1],x[2]) for x in L])
pon([.6,.5,.7],[(*torno([0,0,0],[(-.004,.022),(.006,.022),(.008,.016),(.0085,0)],16),OR),(*torno([0,0,.007],[(0,.009),(.003,.008),(.0035,0)],6),RO)]);pon([-.7,.6,.35],[(*tubo([[0,0,-.01],[.006,0,.030],[.016,.006,.056]],lambda t,q:.0085*(1.05-t*.4),m=7)[:2],BL),(*elip([.010,.006,.058],.0105,6,9),BL),(*elip([.022,.006,.056],.0105,6,9),BL)]);pon([.2,1,-.1],[(*caja([0,0,.004],(.022,.016,.010),giro(0,0,25),.3),TC),(*caja([0,0,.013],(.013,.008,.003),giro(0,0,25),.2),O3)]);pon([-.3,.3,.95],[(*torno([0,0,-.004],[(0,.010),(.026,.012),(.034,.020),(.040,.016),(.041,0)],12,giro(12,8)),RO)]);pon([.95,.2,.0],[(*elip([0,0,.002],(.014,.010,.010),7,10),VI)])
fijo(BO,{'spine01':1},'bolaA','tela');L=[]
for ax in(0,1,2):
    R=[np.eye(3),giro(90),giro(0,0,0)@giro(0,90)][ax];L.append((*tubo([c+R@np.array([np.cos(q)*rb*1.045,np.sin(q)*rb*1.045,0]) for q in np.linspace(0,2*PI_,45)],lambda t,q:np.sqrt(1/((np.cos(q)/.0045)**2+(np.sin(q)/.0095)**2)),up=lambda q:(q-c),m=8,cap=False)[:2],CU))
for s in(1,-1): L.append((*tubo(spl([c+[s*.080,-.090,.040],[s*.110,yn+.130,Z(1.25)],[s*.130,yn-.020,Z(1.262)],[s*.125,yn-.150,Z(1.16)],[s*.118,cw0-.175,Z(.90)],[s*.112,cw0-.160,Z(.66)]],24),lambda t,q:np.sqrt(1/((np.cos(q)/.006)**2+(np.sin(q)/.0130)**2)),up=lambda q:(q-np.array([0,yn+.02,Z(1.0)])),m=8)[:2],CU));L.append((*caja([s*.122,cw0-.180,Z(.98)],(.017,.007,.014),giro(20),.3),OR))
fijo(L,{'spine01':1},'arnesK','plas')
cuelloB(.066,T2,z_=.98,anill=.08);sincuerpo()
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=TE)
