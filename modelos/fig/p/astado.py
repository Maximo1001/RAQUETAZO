cuerpo('astado',g='m',mus=1,peso=.58,pier=.10,hom=.95,cint=.25,H=.305,piel='#7a4a34',piel2='#4a2a24',mano=.95)
MA,M2,M3,M4,CR,C2,NE,N2,OR,ON,O3,RO,R2,TU,T2,CU,K2,K3,AZ,A2,GP,G2,G3,BL='#7a4a34','#51302a','#a46a46','#34201f','#ecd2b0','#c8a27c','#241a22','#3c2e38','#f0ba40','#a8741e','#ffe79a','#cc4430','#8a2420','#2c9a98','#1a6468','#6e4228','#442618','#a8703e','#2e3158','#1e203c','#b4aab8','#e6dfe8','#7e7488','#fbf4e8'
yn=bon('neck01')[1];X['dibujo']=dict(cr=(1.12,1.,1.04),l=.80,w=1.50,h=1.45)
def colA(u,C):
    C=np.tile(hx(MA),(len(u),1));q=ruido3(u,18,3);C[q>.22]=hx(M3);C[q<-.26]=hx(M2);C[(u[:,1]<-.128)|((u[:,1]<-.10)&(u[:,2]<.110))]=hx(CR);C[(np.abs(u[:,0])<.020*np.clip((u[:,2]-.12)/.05,0,1))&(u[:,1]<-.05)&(u[:,2]<.236)&(u[:,2]>.140)]=hx(CR);C[(np.hypot(np.abs(u[:,0])-.060,u[:,2]-.180)<.036)&(u[:,1]<-.04)]=hx(M2);C[u[:,2]<.055]=hx(M2);return C
E3,E0,V,Tq,N,C,pj,K_=testaM(craneo=(.110,.120,.096),cz=.172,ho=(.082,.062,.050,.054,.042),hz=.110,ha=.020,mej=.040,arco=.020,ojo=(.060,-.092,.184,.0235),col=colA,c1=MA,c2=CR,cm=CR,nar=(.030,.0120,'#5a3230'),boca=M4,colm=0,n=5200,cuello_=.088,hocico2=1.05,quij=1.15)
H_=K_['H'];yf=K_['yf'];zp=K_['zp'];AC=[]
for s in(1,-1):
    ojo3(E3(s*.0600,-.0925,.1840),.0285*H_,(s*.50,-1,-.02),'#fff2d6','#e07a28','#ffc06a',tam=.76,parp=M2,parp2=MA,ceja=-22,lad=s,sube=.20,baja=.60)
    cab([(*elip(E3(s*.0400,yf-.012,zp+.026),E0(.0200,.012,.0165),9,14,giro(0,s*20)),'#5a3230'),(*elip(E3(s*.0410,yf-.0215,zp+.026),E0(.0125,.0060,.0100),7,11),NE)],'ollar','brillo')
    # cuernos inmensos anillados con fundas de oro
    L=spl([E3(s*.078,.006,.226),E3(s*.150,.012,.236),E3(s*.225,.006,.262),E3(s*.268,-.022,.330),E3(s*.262,-.060,.410)],40);v,f,t,a=tubo(L,lambda t,q:.0410*H_*(1-t)**.62*(1+.055*np.abs(np.sin(t*PI_*13))*(t<.62))+.0012,up=(0,-1,0),m=13);c=np.where((np.abs(np.sin(t*PI_*13))<.40)[:,None]&(t<.62)[:,None],hx(C2),hx(BL));c=np.where((t>.74)[:,None],hx(NE),np.where((t>.64)[:,None],hx('#8a6a50'),c));en_cabeza(v,tri_(f),c,'cuerno','brillo')
    for t_,k_ in((.17,OR),(.24,TU),(.31,OR),(.58,OR)): i=int(t_*39);r_=.0410*H_*(1-t_)**.62*1.05;v,f=torno(L[i],[(-.0085,r_*1.0),(-.006,r_*1.10),(.006,r_*1.10),(.0085,r_)],18,alinea([0,0,1],nor(L[i+1]-L[i-1])),cap=False)[:2];AC.append((v,f,k_))
    i=int(.31*39);b=L[i]-[0,0,.030];k=f'plc{s}';cadena(k,'head',np.array([b,b-[0,0,.045],b-[0,0,.105]])+O,r=.02,g=4,k=8,kf=.6,d=.88,c=0);v,f,c=une([(*tubo([b,b-[0,0,.022]],.0028,m=5)[:2],CU)]+[(*elip(b-[0,0,.026+.014*j],(.0075,.0075,.0070),6,9),[RO,OR,TU][j]) for j in range(3)]+[pluma1(b+[dx,0,-.062],[dx*8,0,-1],[0,-1,0],.075-.012*abs(dx)*90*.5,.0145,k_,pt=NE if k_==BL else BL,curva=.08,m=7) for dx,k_ in((-.007,BL),(.007,TU))]);mete('colgC',v+O,f,c,'pelo',None,wc=reparte(k,v+O))
    orejaT(f'orA{"d" if s>0 else "i"}',E3(s*.100,.022,.206),[s*1.,.10,-.16],[s*.05,-1,.18],.112*H_,.036*H_,MA,'#d89a80',pf=lambda t:np.sin(PI_*np.clip(t*.80+.16,0,1))**.8,hueco=.55,borde=M2,pt=M4,cad=dict(g=2,k=12),tp=.80);b=E3(s*.172,.026,.196);cab([(*tubo([b+[0,np.cos(q)*.0165,-.012+np.sin(q)*.0165] for q in np.linspace(0,2*PI_,19)],.0038,up=(1,0,0),m=6,cap=False)[:2],OR)],'aroA','metal')
    gordo([E3(s*.022,-.124,.206),E3(s*.056,-.116,.226),E3(s*.096,-.076,.222)],.019,.012,col=NE,pt=N2,n=8,punta=.15,ref=E3(0,0,.17))
    for j,(z,y,l_,w_) in enumerate(((.142,.012,.078,.030),(.112,.0,.100,.034),(.082,.006,.108,.034),(.120,.040,.085,.032),(.060,.020,.090,.030))): b=E3(s*.088,y,z);gordo([b-[s*.02,0,0],b+[s*l_*.42,.012,-l_*.18],b+[s*l_*.66,.026,-l_*.58],b+[s*l_*.60,.036,-l_*1.02]],w_,.017,col=[NE,M4,N2,NE,M4][j],pt=M3,n=9,g0=.55,g1=.95,punta=.08,ref=b-[s*.1,0,0])
AC.append((*tubo([E3(np.sin(a)*.026,yf-.020-.010*np.cos(a)*0,zp-.008-np.cos(a)*.026) for a in np.linspace(-2.45,2.45,21)],.0054*H_,up=(0,-1,0),m=8)[:2],OR));cab(AC,'fundas','metal')
# melena: tupe alborotado sobre la frente, crin hasta la espalda y chiva trenzada con aro
rg=np.random.default_rng(3)
for i,(a,l_,y) in enumerate(((-.034,.074,-.092),(-.016,.092,-.100),(.004,.098,-.102),(.024,.088,-.098),(.040,.066,-.088),(-.024,.080,-.070),(.0,.100,-.066),(.026,.082,-.070))): b=E3(a*.7,y*.55,.262);gordo([b-[0,-.012,.016],b+[a*.5,-.030,.026],b+[a*1.1,-.062+.02*(i>4),.006],b+[a*1.5+.008*np.sin(i*2),-.070+.03*(i>4),-l_*.62]],.032,.019,col=[NE,M4,N2][i%3],pt=M3,n=10,punta=.10,ref=b-[0,-.1,.1])
for i in range(22): t=i/21;b=E3(.030*np.sin(i*2.3),.030+.112*np.sin(t*1.65),.268-.245*t);o=nor([.45*np.sin(i*2.3),.55+.45*t,.75-1.1*t]);gordo([b-o*.014,b+o*.038,b+o*.062+[0,.016,-.030],b+o*.060+[0,.020,-.085]],.038,.021,col=[NE,M4,N2][i%3],pt=M3 if i%2 else M2,n=9,punta=.1,ref=b-o)
for i in range(5): b=E3((i-2)*.015,-.120-.004*abs(i-2),.058);gordo([b+[0,0,.016],b+[(i-2)*.004,-.014,-.024],b+[(i-2)*.002,-.006,-.066+.006*abs(i-2)]],.022,.015,col=NE if i%2 else M4,pt=M3,n=8,punta=.3,ref=b+[0,.1,0])
q=E3(0,-.124,.010);cadena('chv','head',np.array([q+[0,0,.02],q-[0,0,.030],q-[0,0,.085]])+O,r=.02,g=5,k=9,kf=.6,d=.87,c=1|2);v,f,c=une([(*elip(q-[np.sin(i*PI_)*.0+(-1)**i*.0055,0,.012*i],(.0135,.0125,.0115),7,10),NE if i%2 else M4) for i in range(4)]+[(*torno(q-[0,0,.050],[(-.010,.0125),(-.007,.0150),(.007,.0150),(.010,.0125)],14),OR),(*tubo([q-[0,0,.056],q-[0,0,.080],q-[0,0,.110]],lambda t,qq:.0145*np.sin(PI_*np.clip(t*.7+.28,0,1))+.001,m=8)[:2],NE)]);mete('chivaT',v+O,f,c,'pelo',None,wc=reparte('chv',v+O))
# ---- torso desnudo con pecho marcado, banda tejida cruzada, manto de lobo con cuentas
torsoM(MA,M4,k=1.3,z0=.05,ab=1);BA=[RO,CR,TU,CR,OR,R2,CR,T2]
bnd=lambda Q:(Q[:,2]-Z(.62))*.80-Q[:,0]*.60*np.where(Q[:,1]<cw0,1,-1)
PN=prenda('poncho',lambda Q,c:np.where(bw(c)>.40,-1,np.minimum(.112-np.abs(bnd(Q)),c_cuello(Q,-.03))),lambda Q,c:.024+.002*np.sin(bnd(Q)*170),RO,suav=8,dec=.55,sub=1,borde=.013,forro=R2,zonas=[(lambda Q,c,i=i:.0125-np.abs(bnd(Q)-(-.098+.028*i)),BA[i]) for i in range(8)]+[(lambda Q,c,i=i:np.where(np.abs(bnd(Q)-(-.098+.028*i))<.013,.0075-np.abs(((Q[:,0]*.8+Q[:,2]*.6)/.034)%1-.5)*.034-np.abs(bnd(Q)-(-.098+.028*i))*.8,-1),k_) for i,k_ in((1,TU),(3,RO),(6,OR))])
[filo(PN,l_,.0070,OR,alto=.011,nom='ribPn') for l_ in PN.lz]
PC=[[(.196+.012*abs(np.sin(a)))*np.sin(a),yn+.010-.146*np.cos(a),Z(1.055)+.030*abs(np.sin(a))-.026*np.cos(a)] for a in np.linspace(0,2*PI_,30,endpoint=False)]
P_=[]
for f_,(k,dz,l_,w_,n_f) in enumerate(((1.0,-.022,.175,.036,30),(.86,.010,.165,.036,27),(.70,.040,.145,.034,23),(.55,.060,.110,.030,18))):
    for i in range(n_f):
        a=(i+.5*(f_%2))/n_f*2*PI_;o=np.array([np.sin(a),-np.cos(a),0]);b=np.array([(.200*k+.014*abs(np.sin(a)))*np.sin(a),yn+.012-.152*k*np.cos(a),Z(1.06)+dz+.040*abs(np.sin(a))-.022*np.cos(a)]);kk=l_*rg.uniform(.80,1.22)*(1+.25*abs(np.sin(a)));gordo_=None;P_.append((*tubo(spl([b-o*.02+[0,0,.012],b+o*kk*.30+[0,0,-kk*.16],b+o*kk*.46+[rg.uniform(-.01,.01),0,-kk*.56],b+o*kk*.44+[rg.uniform(-.02,.02),0,-kk*1.0]],8),lambda t,q,w_=w_:(w_*np.clip(np.sin(PI_*np.clip(t*.62+.34,0,1)),0,1)**.8*(1-t**4)+.0012)*np.sqrt(1/((np.cos(q)/.42)**2+np.sin(q)**2)),up=tuple(o+[0,0,.4]),m=7)[:2],np.concatenate([np.tile(hx([GP,G3,GP,G2][(i+f_)%4]),(7*8,1)),np.tile(hx(G2),(9,1))])[:0] if 0 else [GP,G3,'#9a90a2',G2][(i*3+f_)%4]))
v,f,c=une(P_);zq=None;fijo([(v,f,c)],{'spine01':.9,'spine02':.1},'mantoL','pelo')
G_=[];CL=spl(np.array([[-.150,yn-.120,Z(1.06)],[-.080,frente(.86,-.080,.075)[1],Z(.86)],[0,frente(.74,0,.080)[1],Z(.76)],[.080,frente(.86,.080,.075)[1],Z(.86)],[.150,yn-.120,Z(1.06)]]),19)
for i,p in enumerate(CL): G_.append((*elip(p,(.0135,.0125,.0135) if i%3 else (.0165,.0145,.0165),7,11),[RO,BL,TU,BL,OR,BL][i%6]))
for i in(5,7,9,11,13): p=CL[i];G_.append((*tubo([p+[0,-.004,-.010],p+[(i-9)*.002,-.012,-.030],p+[(i-9)*.004,-.006,-.056-.010*(i==9)]],lambda t,q:.0105*(1.03-t)**.7,m=8)[:2],BL))
fijo(G_,'spine01','cuentasA','brillo')
# ---- brazos: brazaletes, muñequeras de cuero con placas; piel con pelo
aro('b',.50,.012,.0135,OR,alto=.020,mat='metal');aro('b',.62,.010,.0095,RO,alto=.012);aro('b',.42,.012,.0080,TU,alto=.010)
funda2('b',1.22,1.84,.014,CU,nom='brazalA',suav=3,sub=1,dec=.55,mat='plas',alto_=(OR,.0095,.015,'metal'),bajo=(OR,.0095,.015,'metal'),zonas=[(lambda Q,c:.0040-np.abs(np.abs(bz(c)-1.53)-.17)*.25,K2)])
for s in 'LR':
    fn=rama(s,'b');q=1 if s=='L' else -1;d=nor(fn(1.8)-fn(1.3));o=nor(np.array([q,-.5,0])-d*(np.array([q,-.5,0])@d));c=fn(1.53)+o*.070;R=alinea([0,0,1],o);fijo([(*torno(c,[(-.008,.030),(.004,.033),(.009,.026),(.010,0)],18,R),OR),(*elip(c+o*.010,(.014,.014,.014),7,11),TU)]+[(*elip(c+R@np.array([np.cos(a)*.026,np.sin(a)*.026,.007]),(.0042,)*3,5,7),ON) for a in np.arange(8)*PI_/4],{'lowerarm01.'+s:1},'placaA','metal')
pelajeC(lambda Q,c,b,p:((b>.70)&(b<1.24))|((p>.98)&(p<1.80)),(MA,M3,M2),tam=.040,n=520,nom='pelA')
# ---- cinturon de campeon con medallon de toro, taparrabos tejido, bombacho añil, pezuñas con aros; macana y cola
cinto(.11,CU,off=.036,alto=.050,g=.0105,mat='plas');cinto(.215,OR,off=.036,alto=.0075,g=.0090,mat='metal');cinto(.0,OR,off=.044,alto=.0075,g=.0090,mat='metal')
for x,r in((0,.066),(-.66,.036),(.66,.036),(1.5,.030),(-1.5,.030)):
    p=elipse(.11,.056)(x);o=nor(np.array([np.sin(x),-np.cos(x),0]));R=alinea([0,0,1],o);L=[(*torno(p,[(-.010,r),(.005,r*1.03),(.012,r*.84),(.0125,0)],26,R),OR)]+[(*elip(p+R@np.array([np.cos(a)*r*.90,np.sin(a)*r*.90,.0095]),(r*.085,)*3,5,7),O3) for a in np.arange(14)*PI_/7]
    if x==0:
        w=lambda u,h_,k=.016:p+np.array([u,0,h_])+o*k;L+=[(*elip(w(0,-.004),(.0165,.012,.0225),9,13),CU),(*elip(w(0,-.021,.022),(.0125,.009,.0095),7,11),CR)]+[(*tubo(spl([w(s*.010,.014),w(s*.034,.016),w(s*.044,.034)],9),lambda t,q:.0085*(1.04-t)**.7,m=7)[:2],BL) for s in(1,-1)]+[(*elip(w(s*.0075,.004,.028),(.0032,)*3,5,7),RO) for s in(1,-1)]
    else: L.append((*elip(p+o*.012,(r*.42,)*3,7,11),[TU,RO][int(abs(x)>1)]))
    fijo(L,'spine05','medallon','metal')
pt_=lambda t,a,v:np.array([hx((BA+[RO,OR])[int(min(9,x*9.99))]) for x in t])
falda(.06,.62,.07,pt_,ang=(-27,27),off=.034,nc=4,seg=3,n='del',filas=30,r=.05,forro=R2);falda(.06,.58,.07,pt_,ang=(153,207),off=.034,nc=4,seg=3,n='tra',filas=26,r=.05,forro=R2)
for b_,a0,a1 in(('del',-24,24),('tra',156,204)):
    L=[]
    for i in range(11): a=a0+(a1-a0)*i/10;p,n=enfal(b_,a,Z(-.60),.0);z0_=[o for o in OB if o['n']==b_][0]['V'][:,2].min();q=np.array([p[0],p[1],z0_]);L.append((*tubo([q+[0,0,.008],q+[0,-.002,-.022],q+[0,0,-.050]],.0058,m=5)[:2],[CR,OR,RO][i%3]))
    cosef(b_,L,'flecoA','tela')
pant(AZ,z1=.06,t1=1.08,off=.018,ancho=(.65,.5,.026),sim=dict(frames=12,sobra=.05,rig=9,grav=.5),dec=.42,sub=1,nom='bombA',bajo=(OR,.0115,.022,'metal'),zonas=[(lambda Q,c:np.where(pz(c)>.72,.0075-np.abs((pz(c)-.88)*.40-.022*(np.abs(((np.degrees(np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.105))/36)%1)-.5)*2-.5)),-1),OR),(lambda Q,c:np.where(pz(c)>.6,.0050-np.abs(pz(c)-.72)*.40,-1),TU)])
pezunas('#2a1c22',NE,M3,oro=OR)
e=elipse(.02,.095)(2.2)+[0,.02,-.02];d=nor([.62,.30,-.55]);Lm=spl([e-d*.26,e,e+d*.30],24);R=alinea([0,0,1],d);fijo([(*tubo(Lm,lambda t,q:np.interp(t,[0,.05,.45,.75,.95,1],[.018,.0155,.0165,.036,.046,.030]),m=12)[:2],K3),(*torno(e-d*.262,[(-.012,.014),(-.004,.023),(.008,.021)],12,R),OR)]+[(*torno(e+d*x,[(-.007,r),(.007,r)],14,R,cap=False),k_) for x,r,k_ in((-.20,.019,RO),(-.14,.019,CR),(-.08,.019,RO),(.12,.036,OR),(.24,.050,OR))]+[(*torno(e+d*(.165+.045*(j%2))+R@np.array([np.cos(a)*.040,np.sin(a)*.040,0]),[(-.008,.010),(.004,.009),(.026,0)],7,alinea([0,0,1],R@np.array([np.cos(a),np.sin(a),0]))),BL) for j,a in enumerate(np.arange(8)*PI_/4)],'spine05','macana','plas')
cola([[0,.0,0],[0,.10,-.04],[.03,.17,-.18],[.05,.20,-.34],[.05,.21,-.46]],.024,MA,k=8,g=3,seg=4,pr=lambda t:1-t*.45,m=9,corte=2);b=espalda(.06,0,-.01)+[.05,.21,-.46];L=[]
for i in range(12): a=i/12*2*PI_;o=np.array([np.cos(a),np.sin(a),0]);L.append((*tubo([b+[0,0,.03]+o*.006,b+o*.030+[0,0,-.030],b+o*.034+[0,0,-.090],b+o*.012+[0,0,-.160-.012*(i%3)]],lambda t,q:.0155*np.sin(PI_*np.clip(t*.72+.24,0,1))**.8+.001,m=6)[:2],[NE,M4,N2][i%3]))
v,f,c=une(L);mete('borlonC',v,f,c,'pelo',None,wc=reparte('cola',v));X['unas']='#1c1418'
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=MA)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'astado')
