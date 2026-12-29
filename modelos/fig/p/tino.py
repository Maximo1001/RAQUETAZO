cuerpo('tino',g='m',edad=.6,mus=.35,peso=.85,pier=-1.0,hom=.05,cint=-.8,H=.395,piel='#6fae4e',piel2='#3c7434',mano=.8,baj=.05)
VC,V2,V3,V4,CR,C2,RO,R2,R3,BL,B2,AZ,A2,A3,CP,Q2,Q3,Q4,OR,ON,O3,NE,GR,G2='#6fae4e','#3c7434','#a4d070','#285428','#f4e6b0','#d4b878','#dc3a34','#98202a','#ff7a62','#fdf8ee','#d8d0dc','#2a3c70','#182448','#5a7ac0','#b07440','#744826','#dca460','#4a2c1a','#f2c042','#a8761e','#fff0b0','#1e1a28','#c4ccd8','#7c8698'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.34);yn=bon('neck01')[1];rg=np.random.default_rng(8)
# ---- cabeza de tortuga: craneo ancho, pico corneo, arrugas de viejo, papada con pliegues, cejas pobladas
e=Esc(.0056);e.elip(E3(0,.012,.172),E3(.112,.118,.094),VC,k=.03).elip(E3(0,-.062,.128),E3(.078,.070,.052),VC,k=.05)
e.cap([E3(0,.045,-.050),E3(0,.045,.0),E3(0,.030,.080)],[.076*H_,.070*H_,.074*H_],V3,k=.035,n=14)
for z in(-.040,-.012,.016,.044): e.toro(E3(0,.044,z),.070*H_,.0085*H_,V3,k=.008) if hasattr(e,'toro') else e.elip(E3(0,.040,z),E3(.080,.078,.0095),V3,k=.008)
for s in(1,-1):
    e.elip(E3(s*.080,-.040,.128),E3(.036,.050,.040),VC,k=.03);e.cap([E3(s*.020,-.094,.206),E3(s*.056,-.090,.224),E3(s*.094,-.052,.216)],[.013*H_,.017*H_,.011*H_],V2,k=.015)
for s in(1,-1): e.elip(E3(s*.057,-.090,.184),E3(.030,.029,.029),VC,k=.010).resta()
V,Tq=e.malla(6200);N=norm_(V,Tq);C=e.colores(V,.008);u=V/H_;q=ruido3(V,20,2);ver=np.abs(C-hx(VC)).sum(1)<.2
an=np.arctan2(u[:,0],-u[:,1]);es=np.abs(((an*3.2+.5*np.floor(u[:,2]/.030))%1)-.5);ez=np.abs(((u[:,2]/.030)%1)-.5);pl=ver&(u[:,1]>-.055)&(u[:,2]>.10);C[pl&((es>.44)|(ez>.43))]=hx(V2);C[pl&(es<.22)&(ez<.24)]=hx(V3);C[ver&(u[:,1]<-.055)&(q>.25)]=hx(V3);C[(u[:,2]<.09)&(np.abs(((u[:,2]+.040)/.028)%1-.5)>.42)]=hx(C2);en_cabeza(V,Tq,C,'tortuga','piel');tr=cKDTree(V);pj=lambda p,o=.002:(lambda i:V[i]+N[i]*o)(tr.query(p)[1])
pk=Esc(.0046)
for t in np.linspace(0,1,7): pk.elip(E3(0,-.075-.062*t,.133+.004*t-.010*t*t),E3(.062-.030*t,.026,.030-.010*t),CR,k=.018)
pk.elip(E3(0,-.142,.112),E3(.012,.010,.016),CR,k=.010);pk.caja(E3(0,-.10,.075),E3(.2,.2,.0305),C2,k=.004).resta()
for s in(1,-1): pk.elip(E3(s*.013,-.152,.136),E3(.0055,.007,.0040),Q2,k=.003).resta()
Vp,Tp=pk.malla(1700);Cp=pk.colores(Vp,.004);Cp[(np.abs(((Vp[:,2]/H_+.3*np.abs(Vp[:,0]/H_))/.016)%1-.5)<.07)]=hx(C2);en_cabeza(Vp,Tp,Cp,'picoT','brillo')
pb=Esc(.0048)
for t in np.linspace(0,1,6): pb.elip(E3(0,-.060-.066*t,.092+.004*t),E3(.060-.028*t,.024,.017-.004*t),C2,k=.018)
Vb,Tb=pb.malla(1000);en_cabeza(Vb,Tb,pb.colores(Vb,.01),'picoT2','brillo','man');v,f=elip(E3(0,-.088,.105),E3(.036,.044,.0050),7,12);en_cabeza(v,tri_(f),'#e8788a','lenguaT','piel','man');v,f=elip(E3(0,-.075,.106),E3(.050,.050,.010),8,14);cab([(v,f,'#6a2430')],'bocaT','piel');gestos(man=E3(0,-.020,.100),par=E3(0,-.088,.184))
for s in(1,-1):
    ojo3(E3(s*.0565,-.0895,.1840),.0325*H_,(s*.40,-1,.0),'#fffbe8','#b86a1c','#ffc050',tam=.76,parp=V2,parp2=VC,ceja=6,lad=s,sube=.30,baja=.60)
    for j in range(7): b=E3(s*(.018+.013*j),-.112+.0022*j*j*.55,.216+.011*np.sin(j*.55));gordo([b+[0,.008,-.004],b+[s*.010,-.016,.016],b+[s*(.022+.004*j),-.018,.030-.006*j]],.022,.013,col=BL if j%2 else B2,pt=GR,n=8,punta=.15,ref=b+[0,.1,0])
    G_=[(*tubo([pj(E3(s*(.092-.004*k),-.066+.012*k,.186-.011*k)),pj(E3(s*(.106-.002*k),-.040+.012*k,.180-.013*k)),pj(E3(s*(.110-.002*k),-.018+.012*k,.180-.016*k))],lambda t,q:.0030*np.sin(PI_*np.clip(t*.8+.1,0,1)),m=5)[:2],V2) for k in range(3)];cab(G_,'arrugaT','piel')
    cab([(*tubo(spl([E3(s*.058,-.088,.106),E3(s*.072,-.066,.112),E3(s*.082,-.046,.126)],8),lambda t,q:.0040*(1.05-.6*t),m=6)[:2],V4)],'comisT','piel')
    # bigotillo de entrenador
    gordo([E3(s*.008,-.158,.122),E3(s*.030,-.156,.112),E3(s*.054,-.140,.094),E3(s*.066,-.126,.078)],.024,.016,col=BL,pt=B2,n=12,punta=.15,ref=E3(0,0,.12));gordo([E3(s*.006,-.160,.114),E3(s*.024,-.158,.100),E3(s*.040,-.146,.082)],.018,.013,col=B2,pt=GR,n=10,punta=.15,ref=E3(0,0,.12))
# ---- visera de entrenador translucida con cinta de rizo y mechones canosos
hc=E3(0,.014,.238);Rh=giro(-10);T8=lambda v:hc+np.asarray(v,float)@Rh.T;a=np.linspace(0,2*PI_,56,endpoint=False);r=.102*H_
AC=[]
for z,g_,k in((-.010,.0088,BL),(.004,.0100,RO),(.018,.0088,BL)): v,f,t,aa=tubo(T8([[np.sin(q)*r,-np.cos(q)*r*1.05,z*H_] for q in np.linspace(0,2*PI_,57)]),lambda t,q:g_*H_*(1+.10*np.sin(t*2*PI_*60)),up=Rh[:,2],m=8,cap=False);AC.append((v,f,k))
cab(AC,'cintaT','tela');A6=np.linspace(-1.15,1.15,23);VV=np.concatenate([np.stack([np.sin(A6)*(r+q*.030*np.cos(A6*.9)**.8),-np.cos(A6)*(r*1.05+q*.082*np.cos(A6*.92)**.8),(-.006-q*.018)*H_+0*A6],1) for q in(0,.35,.7,1)]);F_=[(i*23+j,i*23+j+1,(i+1)*23+j+1,(i+1)*23+j) for i in range(3) for j in range(22)];n0=normales(VV,F_);F_=F_ if n0[:,2].mean()>0 else [q[::-1] for q in F_];n0=normales(VV,F_);qq=np.repeat([0,.35,.7,1],23);cab([(T8(np.concatenate([VV+n0*.003,VV-n0*.003])),F_+[tuple(k+92 for k in q[::-1]) for q in F_],np.where((np.tile(qq,2)>.6)[:,None],hx(R3),hx(RO))),(*tubo(T8(VV[-23:]),.0052,m=6)[:2],BL)],'viseraT','brillo')
v,f=placa(np.zeros(3),estrella(.017*H_,.45),.004);p=T8([0,-r*1.05-.010,.004*H_]);cab([(v@Rh.T+p,f,OR)],'estT','metal')
for i in range(12): a_=1.0+(2*PI_-2.0)*i/11;b=T8([np.sin(a_)*r*.98,-np.cos(a_)*r*1.02,-.012*H_]);o=np.array([np.sin(a_),-np.cos(a_),0]);gordo([b+[0,0,.004],b+o*.018-[0,0,.018],b+o*.030-[0,0,.044]],.030,.016,col=[BL,B2,GR][i%3],pt=BL,n=8,punta=.2,ref=E3(0,0,.15))
# ---- plastron: tronco con placas de vientre, chandal retro abierto con franjas, dorsal y cremallera
PLA=top(CR,z0=-.02,manga=.1,cuello=-.030,off=lambda Q,c:.012+.062*np.exp(-((c['z']-.34)/.34)**2)*np.clip(-(Q[:,1]-cw0)/.1+.2,0,1),oculta=[lambda Q,c:np.where(Q[:,1]>cw0,.1,np.abs(Q[:,0])-.130)],arr=0,dec=.6,sub=1,nom='plastT',mat='plas',gl=.4,zonas=[(lambda Q,c:.0045-np.abs((((Q[:,2]-Z(0))/.082)%1)-.5)*.082,Q2),(lambda Q,c:np.where(Q[:,1]<cw0,.0040-np.abs(Q[:,0]),-1),Q2),(lambda Q,c:np.where((np.abs((((Q[:,2]-Z(0))/.082+.5)%1)-.5)<.27)&(np.abs(np.abs(Q[:,0])-.050)<.026),.01,-1),'#fff6d4')])
bandas=[(lambda Q,c:np.where(bw(c)>.4,(.020-np.abs(np.degrees(np.arctan2(np.abs(Q[:,1]-rama('L','b')(.8)[1]),1.))*0+(Q[:,1]-rama('L','b')(1.)[1])*.9)),-1)*(bz(c)>-.2),BL)]
JK=top(RO,z0=.0,manga=1.80,cuello=-.025,off=lambda Q,c:.026+.016*np.exp(-((bz(c)-1.6)/.18)**2)*(bw(c)>.4)+.050*np.exp(-((c['z']-.34)/.34)**2)*np.clip(-(Q[:,1]-cw0)/.1+.2,0,1),abre=lambda z:.098+.012*suave((z-.5)/.4),arr=1.2,dec=.40,sub=1,nom='chanT',forro=AZ,sim=dict(frames=16,sobra=.05,rig=11),puno=(BL,.0145,.030),frente_=(GR,.0055,.010,'metal'),bajo=(BL,.0145,.028),zonas=[(lambda Q,c:np.where((bw(c)<.5)&(bz(c)<.2),np.minimum(Q[:,2]-Z(.80),Z(.93)-Q[:,2]),-1),AZ),(lambda Q,c:np.where((bw(c)<.5)&(bz(c)<.2),np.maximum(.0055-np.abs(Q[:,2]-Z(.79)),.0055-np.abs(Q[:,2]-Z(.94))),-1),BL),(lambda Q,c:np.where(bw(c)>.5,np.maximum(.040-np.abs(bz(c)-.62),-1),-1),AZ),(lambda Q,c:np.where(bw(c)>.5,np.maximum(.016-np.abs(bz(c)-.54),.016-np.abs(bz(c)-.70)),-1),BL)])
cuelloV([(.104,-.010),(.110,.030),(.118,.055)],RO,col2=AZ,canto=BL,ab=2.1,ond=.0,nom='cueT')
emblema(JK,.70,.140,[(np.sin(t)*.028,np.cos(t)*.032) for t in np.linspace(0,2*PI_,19)[:-1]],BL);emblema(JK,.70,.140,[(x*.9,z*.9) for x,z in estrella(.022,.46)],OR,alza=.012);bolsillo(JK,-.140,.10,.044,.040,R2,BL,nom='bolT')
# ---- silbato, cronometro y carpeta de tacticas
cc=np.array([0,yn,Z(1.12)]);k='silb';q0=frente(.86,0,.075);p=frente(.62,.012,.085);cadena(k,'spine01',np.array([q0,(q0+p)/2,p]),r=.02,g=6,k=9,kf=.6,d=.86,c=2)
ribete([[s_*.100*np.sin(t),yn+.005-.105*np.cos(t),Z(1.14)] for s_,t in [(1,t) for t in np.linspace(.5,2*PI_-.5,26)]],.0055,OR,nom='cordT',m=6,alto=.007);L=[(*tubo(spl([[s*.048,yn-.092,Z(1.14)],[s*.040,q0[1]+.012,Z(1.0)],q0*.5+p*.5+[s*.010,0,0],p+[0,0,.012]],16),.0048,m=6)[:2],OR) for s in(1,-1)];c=p+[0,-.012,-.018];L+=[(*torno(c,[(-.013,.0),(-.012,.022),(.012,.022),(.013,0)],18,giro(0,90)),O3),(*caja(c+[0,-.024,.012],(.0125,.026,.0085),None,.2),OR),(*caja(c+[0,-.012,.022],(.0085,.006,.003),None,.2),NE),(*elip(c,(.014,.012,.012),6,9),RO)];v,f,c_=une(L);w=reparte(k,v);mete('silbato',v,f,c_,'metal',None,wc=w)
p,n1,_=sobre_prenda(JK,frente(.34,-.150,.09));
b=elipse(.05,.100)(-1.05);cadena('cro','spine05',np.array([b,b-[0,0,.07],b-[0,0,.15]]),r=.03,g=7,k=8,kf=.6,d=.87,c=64);c=b-[0,.006,.112];R=giro(90);v,f,k_=une([(*tubo([b,c+[0,0,.040]],.0046,m=5)[:2],NE),(*torno(c,[(-.012,.0),(-.011,.030),(.006,.033),(.011,.029),(.012,.0)],22,R),GR),(*torno(c,[(.0115,.0255),(.0128,.025),(.013,0)],22,R),BL),(*caja(c+[0,0,.038],(.007,.006,.007),None,.3),RO),(*tubo([c+[0,-.0145,0],c+[.012,-.0145,.014]],.0020,m=4)[:2],RO),(*tubo([c+[0,-.0145,0],c+[-.004,-.0145,.018]],.0020,m=4)[:2],NE)]+[(*elip(c+[np.sin(t)*.020,-.0138,np.cos(t)*.020],(.0020,.001,.0020),4,5),NE) for t in np.arange(8)*PI_/4]);mete('crono',v,f,k_,'metal',None,wc=reparte('cro',v))
b=elipse(.10,.115)(1.45);R=giro(4,8,86);L=[(*caja(b+[0,0,-.050],(.066,.006,.088),R,.12),Q3),(*caja(b+R@np.array([0,-.008,-.004])+[0,0,-.050],(.058,.002,.078),R,.05),BL),(*caja(b+R@np.array([0,-.012,.080])+[0,0,-.050],(.026,.006,.010),R,.3),GR)]+[(*tubo([b+[0,0,-.050]+R@np.array([x0,-.011,z0]),b+[0,0,-.050]+R@np.array([x1,-.011,z1])],.0024,m=4)[:2],k) for x0,z0,x1,z1,k in((-.040,.050,.040,.050,AZ),(-.040,-.060,.040,-.060,AZ),(-.040,.050,-.040,-.060,AZ),(.040,.050,.040,-.060,AZ),(-.040,-.005,.040,-.005,AZ),(-.024,.034,.020,.010,RO),(.020,.010,-.012,-.036,RO))]+[(*elip(b+[0,0,-.050]+R@np.array([x,-.011,z]),(.0055,.0055,.0055),5,6),k) for x,z,k in((-.024,.034,VC),(-.012,-.036,OR))];fijo(L,'spine05','carpeta','plas')
# ---- caparazon: cupula con escudos en relieve, borde festoneado, copa de campeon y pegatinas de torneos
S0=espalda(.46,0,.020);Ra=giro(-4);nu_,nv_=28,60;V_=[];A_=[]
for i in range(nu_):
    r=i/(nu_-1)
    for j in range(nv_): a=2*PI_*j/nv_;h=.165*np.sqrt(max(0,1-r**2.3));V_.append(S0+Ra@np.array([np.sin(a)*r*.250,h*1.12,np.cos(a)*r*.315]));A_.append((r*np.sin(a)*.190,r*np.cos(a)*.262,r,a))
V_=np.array(V_);A_=np.array(A_);F_=[(i*nv_+j,i*nv_+(j+1)%nv_,(i+1)*nv_+(j+1)%nv_,(i+1)*nv_+j) for i in range(nu_-1) for j in range(nv_)];n0=normales(V_,F_);F_=F_ if (n0[:,1]).mean()>0 else [q[::-1] for q in F_];n0=normales(V_,F_)
CE=np.array([(0,.175),(0,.060),(0,-.060),(0,-.175),(.105,.120),(.118,.0),(.105,-.120),(-.105,.120),(-.118,0),(-.105,-.120)]);dd=np.linalg.norm(A_[:,None,:2]*[1.05,1]-CE[None],axis=2);o_=np.sort(dd,1);bo=o_[:,1]-o_[:,0];ce_=o_[:,0];V_=V_+n0*(.013*suave(bo/.022)+.006*suave((.030-ce_)/.02))[:,None];n0=normales(V_,F_);C=np.tile(hx(CP),(len(V_),1));an_=np.abs(((ce_/.019)%1)-.5);C[an_<.13]=hx(Q2);C[ce_<.018]=hx(Q3);C[ruido3(V_,16,5)>.33]=hx(Q3);C[bo<.0075]=hx(Q4);C[A_[:,2]>.93]=hx(Q2)
MB=[(V_,F_,C)];
for i in range(24):
    a=(i+.5)/24*2*PI_;p=S0+Ra@np.array([np.sin(a)*.256,.004,np.cos(a)*.321]);R=np.column_stack([np.array([np.cos(a),0,-np.sin(a)]),[0,1,0],np.array([np.sin(a),0,np.cos(a)])]);MB.append((*elip(p,(.034,.024,.028),7,10,Ra@R),Q3 if i%2 else CP))
hT={'spine02':.45,'spine03':.35,'spine01':.2};fijo(MB,hT,'caparazon','brillo');v,f=elip(S0-[0,.004,0],(.246,.020,.309),6,30);fijo([(v,f,CR)],hT,'capaDen','plas')
sT=cKDTree(V_)
def pega(x,z,poly,k,al=.004,s=1): i=np.argmin(np.hypot(A_[:,0]-x,A_[:,1]-z));p=V_[i]+n0[i]*al;n=n0[i];xx=nor(np.cross([0,0,1],n));y=np.cross(n,xx);v,f=placa(np.zeros(3),poly,.004);q=np.array([p+xx*w[0]*-1*s+y*w[2]-n*w[1] for w in v]);nn=normales(q,f);return (q,f if ((q-q.mean(0))*nn).sum()>0 else [w[::-1] for w in f],k)
ci=lambda r,n=16:[(np.sin(t)*r,np.cos(t)*r) for t in np.linspace(0,2*PI_,n+1)[:-1]]
fijo([pega(.105,.120,ci(.034),OR),pega(.105,.120,ci(.026),RO,.008),pega(.105,.120,estrella(.020,.45),BL,.012),pega(-.118,.0,[(-.034,-.022),(.034,-.022),(.034,.022),(-.034,.022)],BL),pega(-.118,.0,[(-.030,-.018),(.030,-.018),(.030,-.004),(-.030,-.004)],AZ,.008),pega(-.118,.0,[(-.030,.004),(.030,.004),(.030,.018),(-.030,.018)],RO,.008),pega(-.105,-.120,[(-.026,.026),(.026,.026),(.026,-.006),(0,-.032),(-.026,-.006)],'#ffd23a'),pega(-.105,-.120,estrella(.016,.45),NE,.008),pega(.105,-.120,ci(.026),'#b8e84a'),pega(0,.060,[(-.020,-.028),(-.006,-.028),(-.006,.016),(-.020,.008)],BL,.006) ,pega(0,.060,[(.004,-.028),(.022,-.028),(.022,-.016),(.012,-.016),(.022,.004),(.022,.018),(.004,.018),(.004,.006),(.012,.006),(.004,-.014)],BL,.006)],hT,'pegat','brillo')
fijo([(*tubo([pega(.105,-.120,ci(.02),BL,.011)[0].mean(0)+np.array(o) for o in [(-.02,.004,.010),(-.004,.008,.002),(.014,.006,.012)]],.0024,m=5)[:2],BL)],hT,'pelo_pel','plas')
# ---- pantalon de chandal azul con trabilla, zapatillas vintage y calcetin
pant(AZ,z1=.06,t1=1.84,off=.018,ancho=(1.0,.5,.012),sim=dict(frames=14,sobra=.05,rig=10,grav=.5),arr=1.1,dec=.42,sub=1,nom='panT',bajo=(A2,.0125,.022),zonas=[(lambda Q,c:np.where(pz(c)>-.1,.0190-np.abs(np.degrees(np.arctan2(Q[:,1]-cw0-.004,np.abs(Q[:,0])-.095)))*.0011,-1),BL),(lambda Q,c:np.where(pz(c)>-.1,.0085-np.abs(np.degrees(np.arctan2(Q[:,1]-cw0-.004,np.abs(Q[:,0])-.095)))*.0011,-1),RO)])
cola([[0,0,-.02],[0,.070,-.05],[0,.125,-.075]],.030,V2,punta=V3,n='colaT',pr=lambda t:1.05-t,seg=2,m=9,mat='piel')
funda2('p',1.80,1.98,.010,BL,nom='calT',dec=.7);calza(BL,'#e8c890',punta=B2,talon=RO,banda=RO,vira=RO,cordon=BL,lengua=RO,cana=.045,alto=.030,ancho=1.24,zonas=[(lambda v,y,z,x:np.minimum(.0060-np.abs(((v[:,2]-z-.040)+(y-.55)*.16)),np.minimum(y-.34,.70-y)*.2),AZ)])
Vc,Tc,Nc,wc_=cuerpo_t(1);cc_=coord(Vc,wc_);bzz=np.where(cc_['bLw']>cc_['bRw'],cc_['bL'],cc_['bR']);dB=np.zeros_like(Vc)
for q in 'LR': r=rama(q,'b');dB[cc_['b'+q+'w']>.4]=nor(r(2)-r(1))
dB[np.abs(dB).sum(1)<.1]=[0,0,-1.];escamas(Vc,Nc,wc_,lambda q:((np.maximum(cc_['bLw'],cc_['bRw'])>.4)&(bzz>1.80)&(bzz<2.35)).astype(float),lambda q:.017,lambda q:np.where((ruido3(q,30)>.05)[:,None],hx(V3),hx(V2)),lambda q:dB,n=170,nom='escT',alza=.10)
garras(CR,.020)
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=VC)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'tino')
