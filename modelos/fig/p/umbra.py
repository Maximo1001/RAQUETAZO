cuerpo('umbra',g='f',mus=.44,peso=.10,pier=.85,hom=-.05,cint=.58,H=.290,piel='#2a2044',piel2='#171029',mano=.55)
NE,N2,N3,N4,VI,V2,V3,LI,CY,C2,RS,TE,T2,ME,M2,BL,OR,ON='#2a2044','#171029','#44346e','#6a54a0','#6a3cd0','#432490','#9a68f8','#c8a4ff','#4af0dc','#1c9c98','#f07cc0','#1d1832','#322a54','#b4bcd8','#68708e','#f8f4ff','#f4c044','#a8761e'
yn=bon('neck01')[1]
def colU(u,C):
    C=np.tile(hx(NE),(len(u),1));x=np.abs(u[:,0]);q=ruido3(u,22,5);C[(q>.26)&(u[:,1]>-.05)]=hx(N3);C[(u[:,2]<.128)&(u[:,1]<-.080)]=hx(N3);C[(np.abs(u[:,2]-(.158-.10*(x-.05)))<.0050)&(x>.066)&(u[:,1]<-.0)]=hx(V3);C[(np.abs(u[:,2]-(.142-.20*(x-.05)))<.0045)&(x>.066)&(u[:,1]<-.0)]=hx(V3);C[(np.abs(x-.014)<.0040)&(u[:,2]>.215)&(u[:,1]<-.0)]=hx(V3);C[(x<.0035)&(u[:,2]>.212)&(u[:,1]<.02)]=hx(CY);C[u[:,2]<.06]=hx(N2);return C
E3,E0,V,Tq,N,C,pj,K_=testaM(craneo=(.108,.104,.092),cz=.170,ho=(.030,.040,.032,.030,.023),hz=.118,ha=.010,mej=.030,arco=.010,ojo=(.056,-.084,.182,.0290),col=colU,c1=NE,c2=N3,cm=N3,nar=(.0130,.0090,RS),boca='#0c0818',colm=.018,hocico2=1.12,n=5600,cuello_=.056)
H_=K_['H']
for s in(1,-1):
    ojo3(E3(s*.0560,-.0845,.1820),.0385*H_,(s*.42,-1,.0),'#fffbd0','#f8c424','#fff28a',raja=1,tam=.90,parp=V2,parp2=N3,ceja=-14,lad=s,sube=.40,baja=.66)
    cab([(*tubo([E3(s*(.074+.006*i),-.108+.012*i,.206-.001*i),E3(s*(.090+.010*i),-.118+.014*i,.220+.002*i),E3(s*(.100+.012*i),-.118+.016*i,.236+.002*i)],lambda t,q:.0044*(1.02-t),m=5)[:2],'#0c0818') for i in range(3)],'pestU','pelo')
    n_o='orU'+('d' if s>0 else 'i');b=E3(s*.064,.010,.232);d=nor([s*.40,.06,1.]);orejaT(n_o,b,d,[s*.30,-1,.05],.190*H_,.060*H_,NE,RS,pf=lambda t:(1-t**1.9)**.75*.98+.02,hueco=.52,borde=N4,pt=N2,cad=dict(g=.5,k=14),tp=.82,n=14)
    K=[]
    for t_,g_ in((.46,.0062),(.58,.0055),(.70,.0050)):
        w_=.060*H_*((1-t_**1.9)**.75*.98+.02);c=b+d*.190*H_*t_;fr=nor(np.array([s*.30,-1,.05])-d*(np.array([s*.30,-1,.05])@d));x=np.cross(d,fr);K.append((*tubo([c+x*np.cos(q)*(w_+.006)+fr*(np.sin(q)*(w_*.30+.010)-w_*.22) for q in np.linspace(0,2*PI_,29)],g_,up=tuple(d),m=7,cap=False)[:2],CY))
    v,f,c=une(K[:3 if s>0 else 2]);mete('aroNeon',v+O,f,c,'luz',None,wc=reparte(n_o+'_',v+O))
    for j in range(4): bb=E3(s*(.054+.010*j),-.008,.244);gordo([bb,bb+[s*.012,-.018,.030],bb+[s*(.020+.003*j),-.020,.072-.006*j]],.013,.006,col=N4 if j%2 else N3,pt=LI,n=7,punta=.1,ref=bb+[0,.1,0])
    cab([(*tubo([E3(s*(.022+.004*i),K_['yf']+.004+.003*i,.108+.008*i),E3(s*.080,K_['yf']+.002,.108+.018*i),E3(s*.150,K_['yf']+.034,.098+.032*i)],lambda t,q:.0023*(1.05-t),m=4)[:2],LI) for i in(-1,0,1)],'bigU','plas')
    for j,(z,y,l_,w_) in enumerate(((.156,-.014,.070,.025),(.128,-.020,.092,.029),(.100,-.014,.088,.027),(.138,.022,.072,.026))): bb=E3(s*(.094-.10*max(0,.11-z)),y,z);gordo([bb-[s*.02,0,0],bb+[s*l_*.5,.012,-l_*.08],bb+[s*l_*.90,.028,-l_*.36],bb+[s*l_*1.02,.044,-l_*.74]],w_,.014,col=N3 if j%2 else NE,pt=V3,n=10,g0=.62,g1=.95,punta=.06,ref=bb-[s*.1,0,0])
for i,(a,l_) in enumerate(((-.026,.070),(-.008,.095),(.012,.105),(.030,.078),(.0,.070))): b=E3(a*.8,-.058+.018*(i>3),.252);gordo([b-[0,-.01,.016],b+[a*.6-.010,-.024,.030],b+[a*1.1-.030,-.036,.022],b+[a*1.2-.050,-.034,-.012-.2*l_]],.027,.015,col=[N3,NE,N3][i%3],pt=V3,n=10,g0=.55,punta=.08,ref=b-[0,-.08,.2])
# ---- bufanda kilometrica violeta con cabos de neon y cascabel de oro
yc=np.array([0,yn+.004,Z(1.13)])
for i,(r,z,g_) in enumerate(((.098,-.018,.029),(.088,.020,.028),(.077,.052,.022))): ribete([yc+[np.sin(a)*r*1.05,-np.cos(a)*r*1.08,z-.022*np.cos(a)+.008*np.sin(a*3+i*2)] for a in np.linspace(0,2*PI_,34,endpoint=False)],g_,VI,cier=True,m=10,nom='bufU',pat=lambda t,a,v,i=i:np.where((np.abs(((a/(2*PI_)*4+.3*np.sin(t*26+i))%1)-.5)<.10)[:,None],hx(V2),np.where((np.abs(((a/(2*PI_)*4+.3*np.sin(t*26+i))%1)-.2)<.05)[:,None],hx(LI),hx(VI))))
b=yc+[.0,.100,-.0];fijo([(*elip(b,(.034,.026,.030),9,12),V2)],'spine01','nudoU','tela')
fl=lambda t,a,v:np.where((t>.90)[:,None],hx(CY),np.where(((t>.80)&(t<.84))[:,None],hx(CY),np.where((t>.68)[:,None],hx(LI),np.where((t>.50)[:,None],hx(V3),hx(VI)))))
for i,(dx,l_,w_) in enumerate(((.10,1.05,.058),(-.13,.92,.052))): cinta(f'bu{i}','spine01',[b,b+[dx*.5,.085,.010],b+[dx,.165,-l_*.16],b+[dx*1.4,.215,-l_*.38],b+[dx*1.7,.250,-l_*.60],b+[dx*1.9,.275,-l_*.82],b+[dx*2.0,.290,-l_]],lambda t,w_=w_:w_*(.62+.55*t),fl,th=.12,seg=6,g=2.0,k=3.8,d=.925,c=2|32|64,up=(0,1,.1),nn=27)
p=yc+[0,-.118,-.052];fijo([(*elip(p,(.0215,.0215,.0205),10,16),OR),(*tubo([p+[np.cos(q)*.0220,np.sin(q)*.0220,.002] for q in np.linspace(0,2*PI_,25)],.0030,up=(0,0,1),m=5,cap=False)[:2],ON),(*caja(p+[0,-.0195,-.007],(.0135,.003,.0022),None,.3),N2),(*elip(p+[0,-.0205,-.007],(.0048,.003,.0048),6,9),N2),(*tubo([p+[0,0,.018],p+[0,.006,.036]],.0058,m=7)[:2],ON)],'spine01','cascabelU','metal')
# ---- mono tactico con costuras de neon, chaleco corto violeta, arnes con ganzuas
MO=top(TE,z0=-.10,manga=1.66,cuello=-.030,off=.007,arr=.35,dec=.5,sub=1,nom='monoU',mat='plas',gl=.36,zonas=[(lambda Q,c:np.where(bw(c)<.4,np.abs(Q[:,0])-.092-.030*np.clip((c['z']-.3)/.6,0,1)+.020*np.exp(-((c['z']-.3)/.15)**2),-1),T2)])
nl=lambda s,o=0:[frente(z,s*(np.interp(z,[-.05,.1,.3,.6,.95],[.080,.078,.068,.096,.118])+o),.04) for z in(.88,.72,.55,.40,.28,.15,.02)]
for s in(1,-1): costura(MO,nl(s),.0046,CY,alto=.0062,mat='luz',nom='neonU',n=34);costura(MO,[espalda(z,s*np.interp(z,[-.05,.1,.3,.6,.95],[.050,.050,.045,.066,.080]),.04) for z in(.80,.60,.42,.28,.12,.0)],.0044,CY,alto=.006,mat='luz',nom='neonU',n=30)
CH=prenda('chalU',lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.36,-1,Q[:,2]-Z(.58)-.05*np.clip(1-np.abs(Q[:,0])/.1,0,1)*(Q[:,1]<cw0)),c_cuello(Q,-.05)),c_abre(Q,c,lambda z:.030+.055*suave((z-.62)/.35))),lambda Q,c:.022,VI,suav=10,dec=.5,sub=1,borde=.016,forro=V2,mat='plas',gl=.30,zonas=[(lambda Q,c:.016-np.abs(Q[:,2]-Z(.70)),V2)]);[filo(CH,l_,.0066,CY,alto=.0100,mat='luz',nom='ribChU') for l_ in CH.lz]
for s in(1,-1): bolsillo(CH,s*.098,.80,.026,.022,V2,V3,solapa=V3,boton_=CY,nom='bolU')
hombr2(V2,CY,r=.068,n=2,dz=.012,paso=.030,mat='plas',col2=VI,inc=20)
correa((MO,CH),[frente(.99,.105,.05),frente(.76,.052,.05),frente(.46,-.030,.05),frente(.14,-.098,.05),espalda(.18,-.092,.05),espalda(.58,.0,.05),espalda(.99,.098,.05)],.0062,N2,alto=.016,alza=.008,nom='arnesU',n=56);L=[]
for i,z in enumerate((.60,.52,.44,.36)): x=np.interp(z,[.14,.46,.76],[-.098,-.030,.052]);p,n_,_=sobre_prenda(MO,frente(z,x,.05));n_=nor(n_);p=np.asarray(p)+n_*.021;d=nor([.72,0,.70]);L+=[(*tubo([p-d*.030,p+d*.022],.0040,m=6)[:2],ME),(*tubo([p+d*.022,p+d*.030+[-.006,0,.004]] if i%2 else [p+d*.022,p+d*.034],.0036,m=5)[:2],ME),(*tubo([p-d*.046,p-d*.026],.0072,m=8)[:2],[CY,V3,RS,OR][i])]
fijo(L,'spine03','ganzuas','metal')
# ---- brazos con bandas, guanteletes de garras retractiles, cinturon con gancho y cuerda
for t,k_,mt in((.40,CY,'luz'),(1.02,CY,'luz'),(1.62,CY,'luz')): aro('b',t,.010,.0062,k_,alto=.0085,mat=mt)
funda2('b',1.10,1.60,lambda Q,c:.011+.0055*np.abs(np.sin(bz(c)*25)),VI,nom='bandaU',suav=2,sub=1,dec=.55,zonas=[(lambda Q,c:.0065-np.abs(((bz(c)-1.1)/.125)%1-.5)*.031,V2)])
funda2('b',1.66,2.36,.0080,TE,nom='mitonU',suav=2,sub=1,dec=.55,mat='plas',bajo=(V3,.0045,.006))
for s in 'LR':
    w=bon('wrist.'+s);k3=bon('finger3-1.'+s);k2=bon('finger2-1.'+s);k5=bon('finger5-1.'+s);d=nor(k3-w);kk=nor((k5-k2)-((k5-k2)@d)*d);n=np.cross(d,kk);n=n if n@(bon('finger3-3.'+s)-k3)<0 else -n;R=np.column_stack([kk,d,n]);p=w*.45+k3*.55+n*.022;fijo([(*caja(p,(.027,.026,.0055),R,.35),M2)],{'wrist.'+s:1},'placaU','metal');fijo([(*caja(p+n*.0055,(.018,.0045,.0022),R,.2),CY)],{'wrist.'+s:1},'luzM','luz')
garras(LI,.026);X['unas']=LI
cinto(.08,V2,off=.024,alto=.022,g=.0080,heb='placa',heb_col=ME,tach=CY);[fijo([(*caja(elipse(.08,.046)(a)+[0,0,-.022],(.021,.015,.028),giro(0,0,np.degrees(a)),.3),T2),(*caja(elipse(.08,.054)(a)+[0,0,-.004],(.022,.012,.011),giro(0,0,np.degrees(a)),.35),VI),(*elip(elipse(.08,.067)(a)+[0,0,-.006],.0050,5,7),CY)],'spine05','faltriq','plas') for a in(-1.15,-1.75,1.95)]
p=elipse(.06,.070)(1.05)+[0,0,-.045];fijo([(*tubo([p+[np.cos(q)*(.030+.0045*np.sin(q*3+i)),np.cos(q)*.006+.007*(i-1),np.sin(q)*.044] for q in np.linspace(0,2*PI_,25)],.0062,up=(0,1,0),m=6,cap=False)[:2],[LI,V3,LI][i]) for i in range(3)]+[(*tubo(spl([p+[.010,-.018,.0],p+[.012,-.022,-.050],p+[.030,-.022,-.074],p+[.046,-.022,-.052]],12),lambda t,q:.0070*(1-.6*t),m=6)[:2],ME),(*torno(p+[.010,-.018,.004],[(-.008,.010),(.008,.010)],10),M2)],'spine05','garfio','metal')
fq=lambda t,a,v:np.where((t>.90)[:,None],hx(CY),np.where((t>.62)[:,None],hx(V3),hx(VI)));falda(.06,.54,.07,fq,ang=(148,212),off=.030,nc=4,seg=3,n='cola2',filas=16,forro=V2,r=.04,dient=.05);falda(.06,.32,.05,fq,ang=(-19,19),off=.026,nc=3,seg=2,n='del',filas=12,forro=V2,r=.045,dient=.03)
# ---- mallas con lineas de neon, rodilleras, calentadores a rayas, zarpas; cola con punta luminosa
PN=pant(TE,z1=.02,t1=1.24,off=.0062,sim=None,arr=.3,dec=.45,sub=1,nom='mallaU',mat='plas',gl=.36,zonas=[(lambda Q,c:np.where(pz(c)>.05,.0165-np.abs(np.degrees(np.arctan2(Q[:,1]-cw0-.004,np.abs(Q[:,0])-.095)))*.0011,-1),T2),(lambda Q,c:np.where(pz(c)>.05,.0042-np.abs(np.degrees(np.arctan2(Q[:,1]-cw0-.004,np.abs(Q[:,0])-.095)))*.0011,-1),CY)])
aro('p',.52,.010,.0065,V3,lados='R',alto=.012);aro('p',.60,.010,.0055,CY,lados='R',alto=.0075,mat='luz')
for s in 'LR':
    k=bon('lowerleg01.'+s)+[0,-.060,.004];fijo([(*elip(k,(.044,.024,.056),10,16),M2),(*elip(k+[0,-.010,.004],(.030,.020,.038),9,14),ME)],{'lowerleg01.'+s:.6,'upperleg01.'+s:.4},'rodU','metal');fijo([(*placa(k+[0,-.031,.004],[(-.004,-.020),(.004,-.020),(.004,.020),(-.004,.020)],.003),CY)],{'lowerleg01.'+s:.6,'upperleg01.'+s:.4},'rodLu','luz')
funda2('p',1.26,1.88,lambda Q,c:.018+.012*np.abs(np.sin((pz(c)-1.26)*15)),VI,nom='calentU',suav=2,sub=1,dec=.5,zonas=[(lambda Q,c:.0085-np.abs(((pz(c)-1.26)/.209)%1-.5)*.080,LI)],alto_=(CY,.0070,.010,'luz'),bajo=(V2,.0095,.016))
huellaP(NE,N2,LI,anc=1.02,largo=1.06,garra=.012)
cola([[0,-.01,0],[.03,.12,-.07],[.09,.25,-.08],[.13,.36,.04],[.11,.42,.20],[.04,.42,.36],[-.04,.36,.46],[-.09,.28,.50]],.0290,NE,seg=7,g=.6,k=8.5,pr=lambda t:(1-t*.18)*(1+.05*np.sin(t*60)),m=10,pat=lambda t,a,v:np.where((t>.84)[:,None],hx(CY),np.where((np.abs(((t*8)%1)-.5)<.14)[:,None],hx(V3),hx(NE))))
termina();caraw(sinojos=1,sinceja=1,sinboca=1,sinnariz=1,piel=NE,rubor=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'umbra')
