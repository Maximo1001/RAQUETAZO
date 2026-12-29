cuerpo('nix',g='f',mus=.46,peso=.16,pier=.72,hom=.0,cint=.5,H=.298,piel='#f8f5fd',piel2='#aeb8dc',mano=.6)
BL,B2,B3,CE,C2,NV,N2,N3,AZ,RO,R2,R3,OR,ON,O3,LU,NE,CU,K2='#fbf9ff','#dfe2f4','#b4bcdc','#8cc4ec','#4a8cc8','#263c66','#172544','#46669c','#6a94c8','#d43844','#8c1e30','#ff8a80','#f0bc44','#a8761e','#ffe9a0','#9af4ff','#161a2e','#7a5236','#4a3022'
yn=bon('neck01')[1]
def colN(u,C):
    C=np.tile(hx(BL),(len(u),1));q=ruido3(u,16,3);C[(q>.24)&(u[:,2]>.10)]=hx(B2);x=np.abs(u[:,0]);C[(np.abs(u[:,2]-(.176+.42*(x-.052)))<.0085+.0*x)&(x>.040)&(x<.092)&(u[:,1]<-.02)&(u[:,1]>-.12)]=hx(RO);C[(np.hypot(u[:,0]/.0095,(u[:,2]-.236)/.020)<1)&(u[:,1]<-.02)]=hx(RO);C[(u[:,1]<-.165)&(u[:,2]>.112)]=hx(B2);C[u[:,2]<.055]=hx(B2);return C
E3,E0,V,Tq,N,C,pj,K_=testaM(craneo=(.098,.106,.090),cz=.172,ho=(.086,.038,.032,.0195,.0165),hz=.122,ha=.022,mej=.034,arco=.011,ojo=(.052,-.084,.184,.0255),col=colN,c1=BL,c2=BL,cm=BL,nar=(.0145,.0108,NE),boca='#3a3f5e',colm=.012,n=6400,cuello_=.060)
H_=K_['H']
for s in(1,-1):
    ojo3(E3(s*.0520,-.0845,.1840),.0322*H_,(s*.46,-1,.0),'#f4fbff','#2f9cd8','#a8f0ff',tam=.80,parp='#e06a74',parp2=B2,ceja=-12,lad=s,sube=.34,baja=.60)
    cab([(*tubo([E3(s*(.066+.006*i),-.104+.012*i,.206-.0015*i),E3(s*(.080+.010*i),-.116+.014*i,.218+.001*i),E3(s*(.088+.012*i),-.117+.016*i,.231)],lambda t,q:.0038*(1.02-t),m=5)[:2],NE) for i in range(4)],'pestN','pelo')
    n_o='orN'+('d' if s>0 else 'i');orejaT(n_o,E3(s*.058,.012,.230),[s*.38,.05,1.],[s*.30,-1,.05],.165*H_,.055*H_,BL,CE,pf=lambda t:np.sin(PI_*np.clip(t*.62+.34,0,1))**.75,hueco=.55,borde=B2,pt=C2,cad=1,tp=.80,n=13)
    for j in range(5): b=E3(s*(.048+.008*j),-.006,.242);gordo([b,b+[s*.012,-.022,.032],b+[s*(.020+.003*j),-.024,.080-.008*j]],.0145,.007,col=BL if j%2 else B2,pt=BL,n=7,punta=.1,ref=b+[0,.1,0])
    b=E3(s*.058,.012,.230);d=nor([s*.38,.05,1.]);cab([(*tubo([b+d*(.075+.022*i)*H_+np.array([s*(.047-.004*i),-.012,-.018])*H_+np.array([np.cos(q),0,np.sin(q)])*.0115 for q in np.linspace(0,2*PI_,17)],.0034,up=(0,1,0),m=6,cap=False)[:2],OR) for i in range(2 if s>0 else 1)],'aroN','metal')
    for j,(z,y,l_,w_,k_) in enumerate(((.176,-.016,.060,.025,BL),(.154,-.024,.090,.031,B2),(.128,-.026,.116,.036,BL),(.100,-.020,.118,.035,BL),(.074,-.008,.092,.029,B2),(.144,.018,.088,.032,B3),(.108,.030,.092,.032,B2))): b=E3(s*(.088-.12*max(0,.11-z)),y,z);gordo([b-[s*.02,0,0],b+[s*l_*.50,.010,-l_*.10],b+[s*l_*.88,.026,-l_*.44],b+[s*l_*.98,.040,-l_*.86]],w_,.016,col=k_,pt=CE,n=10,g0=.66,g1=.92,punta=.08,ref=b-[s*.1,0,0])
    cab([(*tubo([E3(s*(.015+.004*i),K_['yf']+.014,.108+.006*i),E3(s*.055,K_['yf']+.020,.104+.013*i),E3(s*.090,K_['yf']+.055,.094+.021*i)],lambda t,q:.0020*(1.05-t),m=4)[:2],B3) for i in(-1,0,1)],'bigN','plas')
for i,(a,l_,y) in enumerate(((-.030,.085,-.080),(-.012,.112,-.088),(.010,.120,-.088),(.030,.090,-.080),(-.018,.084,-.050),(.020,.090,-.050),(.0,.080,-.020))): b=E3(a*.8,y*.7,.254);gordo([b-[0,-.01,.018],b+[a*.6+.014,-.026,.030],b+[a*1.1+.040,-.034+.03*(i>3),.020],b+[a*1.3+.066,-.018+.04*(i>3),-.020-.2*l_]],.030,.017,col=[BL,B2,BL][i%3],pt=CE,n=10,g0=.6,punta=.08,ref=b-[0,-.08,.2])
for i in range(14): t=i/13;b=E3(.022*np.sin(i*2.3),.046+.080*np.sin(t*1.7),.258-.215*t);o=nor([.25*np.sin(i*2.3),.55+.5*t,.45-1.1*t]);gordo([b-o*.012,b+o*.028,b+o*.044+[0,.012,-.034]],.032,.018,col=[BL,B2,B3][i%3],pt=CE,n=7,punta=.1,ref=b-o)
# ---- gola de pelo, chaqueta cruzada marino con vivos, gema helada
JK=top(NV,z0=.06,manga=1.70,cuello=-.030,off=lambda Q,c:.013+.010*np.exp(-((bz(c)-1.45)/.25)**2)*(bw(c)>.4),arr=1.0,dec=.42,sub=1,nom='chaqN',sim=dict(frames=14,sobra=.035,rig=12),puno=(RO,.0115,.026),bajo=(OR,.0060,.010,'metal'),zonas=[(lambda Q,c:np.where((bw(c)<.4)&(Q[:,1]<cw0+.02),.058-.045*np.clip((.8-c['z'])/.7,0,1)-np.abs(Q[:,0]),-1),BL),(lambda Q,c:np.where(bw(c)>.4,(bz(c)-1.40)*.25,-1),N2)])
aro('b',1.40,.020,.0058,OR,alto=.009,mat='metal')
for s in(1,-1):
    costura(JK,[[s*.076,yn-.030,Z(1.06)],frente(.84,s*.062,.04),frente(.55,s*.040,.04),frente(.30,s*.026,.04),frente(.10,s*.016,.04)],.0060,OR,alto=.0095,mat='metal',nom='vivoN',n=26);costura(JK,[[s*.092,yn-.026,Z(1.05)],frente(.84,s*.078,.04),frente(.55,s*.056,.04),frente(.30,s*.042,.04),frente(.10,s*.032,.04)],.0060,RO,alto=.0130,nom='vivoN2',n=26)
    for z in(.72,.54,.36,.20): x=np.interp(z,[.1,.3,.55,.84],[.034,.044,.058,.080]);botonera(JK,(z,),(s*(x+.016),),r=.0088,col=OR,alza=.006);costura(JK,[frente(z,s*(x+.016),.04),frente(z+.012,s*(x+.042),.04),frente(z,s*(x+.064),.04)],.0036,O3,alto=.005,mat='metal',nom='alamN',n=9)
p=frente(.80,0,.034);R=giro(84);fijo([(*tubo([p+[np.sin(a)*.027,-.004,np.cos(a)*.036] for a in np.linspace(0,2*PI_,5)],.0056,up=(0,1,0),m=6,cap=False)[:2],OR)],'spine02','engaste','metal');V_=np.array([p+[0,-.004,.030],p+[.021,-.004,0],p+[0,-.004,-.030],p+[-.021,-.004,0],p+[0,-.024,.004]]);fijo([(V_,[(0,3,4),(3,2,4),(2,1,4),(1,0,4)],np.array([hx(LU),hx(CE),hx(C2),hx('#d8ffff'),hx(LU)]))],'spine02','gemaN','luz')
rg=np.random.default_rng(3);P_=[]
for f_,(r0_,dz,l_,w_,n_f) in enumerate(((.158,-.030,.125,.031,26),(.134,.005,.115,.031,24),(.108,.035,.095,.028,20),(.084,.055,.070,.024,16))):
    for i in range(n_f):
        a=(i+.5*(f_%2))/n_f*2*PI_;o=np.array([np.sin(a),-np.cos(a),0]);b=np.array([(r0_+.020*abs(np.sin(a)))*np.sin(a),yn+.008-r0_*.86*np.cos(a),Z(1.085)+dz+.026*abs(np.sin(a))-.016*np.cos(a)]);kk=l_*rg.uniform(.85,1.18);P_.append((*tubo(spl([b-o*.02+[0,0,.010],b+o*kk*.34+[0,0,-kk*.10],b+o*kk*.52+[rg.uniform(-.01,.01),0,-kk*.46],b+o*kk*.52+[rg.uniform(-.02,.02),0,-kk*.86]],8),lambda t,q,w_=w_:(w_*np.clip(np.sin(PI_*np.clip(t*.62+.34,0,1)),0,1)**.8*(1-t**4)+.0012)*np.sqrt(1/((np.cos(q)/.45)**2+np.sin(q)**2)),up=tuple(o+[0,0,.4]),m=7)[:2],[BL,B2,BL,B3][(i*3+f_)%4]))
v,f,c=une(P_);fijo([(v,f,c)],'spine01','golaN','pelo')
# ---- capa azul de noche forrada de rojo, bordes de llamas frias y estrellas de escarcha
cp=lambda t,a,v:np.where((t>.955)[:,None],hx(OR),np.where((t>.80+.055*np.sin(np.degrees(a)/4.2))[:,None],hx(RO),np.where((t>.70+.055*np.sin(np.degrees(a)/4.2+.6))[:,None],hx(R2),np.where((t>.40+.05*np.sin(np.degrees(a)/6))[:,None],hx(N2),hx(NV)))))
capa(.96,NV,nc=9,seg=4,vuelo=.26,ang=(98,262),filas=24,forro=RO,z1_=1.02,off=.055,pat=cp,tabla=.008,nt=18,dient=.03)
rg=np.random.default_rng(6)
for i in range(16):
    ang=rg.uniform(112,248);z=Z(.75)-rg.uniform(.02,.52);p,n=enfal('capa',ang,z,.008);x=nor(np.cross(n,[0,0,1]));y=np.cross(x,n);r=rg.uniform(.012,.026);L=[]
    for k in range(3): a=k*PI_/3;d=x*np.cos(a)+y*np.sin(a);L.append((*tubo([p-d*r,p+d*r],.0026,up=tuple(n),m=4)[:2],LU))
    cosef('capa',L,'copoN','luz')
for s in(1,-1): q=np.array([s*.150,yn-.090,Z(1.05)]);fijo([(*torno(q,[(-.006,.024),(.004,.027),(.010,.019),(.011,0)],18,alinea([0,0,1],nor([s*.5,-1,.3]))),OR),(*elip(q+nor([s*.5,-1,.3])*.010,(.012,.012,.012),8,12),C2)],'spine01','brocheN','metal')
L=spl(np.array([[-.140,yn-.105,Z(1.045)],[-.06,frente(.90,-.06,.070)[1],Z(.945)],[.06,frente(.90,.06,.070)[1],Z(.945)],[.140,yn-.105,Z(1.045)]]),22);v,f,c=une([(*tubo([L[j]*.92+L[j+1]*.08,L[j]*.08+L[j+1]*.92],.0052*(1 if j%2 else .62),m=5)[:2],OR) for j in range(21)]);fijo([(v,f,c)],'spine01','cadenaN','metal')
# ---- faja roja, faldones, farol de luz fria con llama azul colgado de su cadena
cinto(.12,RO,off=.028,alto=.034,g=.0095,mat='tela');cinto(.12,OR,off=.040,alto=.0070,g=.0046,mat='metal');q=elipse(.12,.056)(.52);fijo([(*elip(q,(.021,.017,.021),8,11),R2)],'spine05','nudoF','tela')
for i,(dx,l_) in enumerate(((.012,.48),(.050,.38))): cinta(f'fj{i}','pelvis',[q+[0,-.006,-.01],q+[dx*.6,-.034,-l_*.35],q+[dx,-.042,-l_*.7],q+[dx*1.2,-.036,-l_]],lambda t:.024+.012*t,lambda t,a,v:np.where((t>.92)[:,None],hx(OR),np.where(((t>.80)&(t<.86))[:,None],hx(OR),hx(RO))),th=.15,seg=3,g=6,k=7,c=64,up=(.3,-1,0),nn=13)
fd=lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((t>.80)[:,None],hx(RO),np.where((np.abs(np.abs(np.degrees((a+PI_)%(2*PI_)-PI_))-60)<4)[:,None],hx(N3),hx(NV))));[falda(.10,.36,.09,fd,ang=(q_*36,q_*128),off=.030,nc=4,seg=2,n=f'fd{"a" if q_>0 else "b"}',filas=14,forro=R2,r=.05) for q_ in(1,-1)]
b=elipse(.09,.075)(-.95);cadena('far','pelvis',np.array([b,b+[-.004,-.006,-.055],b+[-.006,-.010,-.13]]),r=.035,g=6,k=9,kf=.6,d=.88,c=64);c=b+[-.006,-.010,-.115];L=[(*tubo([b,b+[-.004,-.006,-.030]],.0038,m=6)[:2],OR),(*tubo([c+[np.cos(t)*.022,0,.056+np.sin(t)*.024] for t in np.linspace(0,PI_,13)],.0042,up=(0,1,0),m=6)[:2],OR),(*torno(c,[(.030,.036),(.036,.038),(.042,.030),(.054,.016),(.062,.010),(.064,0)],6),OR),(*torno(c,[(-.046,.0),(-.045,.034),(-.036,.038),(-.030,.034)],6),OR)]+[(*tubo([c+[np.cos(a)*.032,np.sin(a)*.032,-.032],c+[np.cos(a)*.032,np.sin(a)*.032,.032]],.0040,m=5)[:2],OR) for a in np.arange(6)*PI_/3];v,f,k_=une(L);mete('farolN',v,f,k_,'metal',None,wc=reparte('far',v));v,f,k_=une([(*tubo([c+[0,0,-.030],c+[.002,0,-.012],c+[-.002,0,.008],c+[.001,0,.028]],lambda t,q:.0175*np.sin(PI_*np.clip(t*.78+.20,0,1))**.9+.0006,m=9)[:2],LU),(*elip(c+[0,-.012,-.012],(.007,.007,.012),6,9),'#ffffff')]);mete('llamaN',v,f,k_,'luz',None,wc=reparte('far',v))
# ---- pantalon con franja, polainas vendadas con cruzado, zapatos de nieve, guantes; tres colas con punta celeste
pant(N2,z1=.12,t1=1.18,off=.012,ancho=(.7,.5,.014),sim=dict(frames=12,sobra=.045,rig=10,grav=.5),dec=.42,sub=1,nom='panN',bajo=(OR,.0080,.014,'metal'),zonas=[(lambda Q,c:np.where(pz(c)>.05,.0060-np.abs(np.degrees(np.arctan2(Q[:,1]-cw0-.004,np.abs(Q[:,0])-.095)))*.0011,-1),RO)])
ve_=lambda Q,c:(pz(c)*9+.35*np.sin(np.arctan2(Q[:,1]-cw0,np.abs(Q[:,0])-.13)))%1
funda2('p',1.12,1.90,lambda Q,c:.011+.0060*np.abs(ve_(Q,c)),BL,nom='vendaN',suav=1,sub=1,dec=.55,zonas=[(lambda Q,c:.0050-np.abs(ve_(Q,c)-.5)*.03,B3)])
for s in 'LR':
    fn=rama(s,'p');G_=[]
    for sg in(1,-1): G_.append((*tubo([fn(1.18+.70*t)+[np.sin(sg*t*2.2*2*PI_+PI_)*.074*(1-.22*t),-np.cos(sg*t*2.2*2*PI_+PI_)*.078*(1-.22*t)+.010*t,0] for t in np.linspace(0,1,40)],.0046,m=5)[:2],RO))
    fijo(G_,{'lowerleg01.'+s:1},'cruzN','tela')
calza(NV,N2,punta=N2,talon=RO,vira=BL,cordon=RO,lengua=N3,cana=.060,alto=.022,ancho=1.04,ojal=OR,mat='brillo');X['unas']=None
for s in 'LR': an=bon('foot.'+s);lana([an+[np.sin(a)*.062,-np.cos(a)*.066,.062] for a in np.linspace(0,2*PI_,24,endpoint=False)],.017,BL,n=22,nom='pelZ',pesos={'lowerleg01.'+s:.7,'foot.'+s:.3} if 0 else (lambda V_,s=s:pw(V_,solo={'lowerleg01.'+s:1})),col2=B2,filas=2)
funda2('b',1.62,9,.0050,N3,nom='guanteN',suav=2,sub=0,dec=.42);garras('#dff4ff',.016)
for i,(x,y) in enumerate(((-.21,.0),(.0,.12),(.21,.0))): colaT([[0,0,0],[x*.5,.13,-.03],[x*1.25,.28,.05+y*.4],[x*1.85,.38,.22+y],[x*2.05,.37,.40+y],[x*1.9,.30,.54+y]],.082,lambda t:C2 if t>.86 else CE if t>.72 else (B2 if (t*37)%1>.7 else BL),n=f'co{i}',nm=64,l=.105,w=.030,s=i)
termina();caraw(sinojos=1,sinceja=1,sinboca=1,sinnariz=1,piel=BL,rubor=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'nix')
