cuerpo('tenaza',g='m',mus=.85,peso=.45,pier=.05,hom=.75,cint=.0,H=.320,piel='#d8462e',piel2='#8e2222',mano=.85)
RO,R2,R3,R4,CR,C2,AZ,A2,A3,OR,ON,O3,BL,B2,NE,TU,CU='#dc4a30','#a02826','#f47c54','#6e1620','#fae0b8','#e0b684','#27396e','#172348','#4a66a8','#f0b83e','#a8741c','#ffe69a','#fbf5ea','#d6cab8','#17121e','#3cc0b4','#5c3622'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.40);yn=bon('neck01')[1]
def cas(V,N,s=0):
    C=np.tile(hx(RO),(len(V),1));q=ruido3(V,24,s);C[q>.26]=hx(R3);C[(q<-.28)]=hx(R2);C[(N[:,2]<-.35)]=hx(C2);return C
# ---- cabeza-caparazon ancha y plana, mejillas de cangrejo, bigotes de maxilipedos, ojos en tallo con huesos
e=Esc(.0060);e.elip(E3(0,.010,.130),E3(.156,.118,.088),RO,k=.03).elip(E3(0,.020,.060),E3(.110,.092,.060),RO,k=.05).elip(E3(0,-.060,.092),E3(.112,.072,.052),RO,k=.03)
for s in(1,-1):
    for i,(a,z) in enumerate(((58,.128),(78,.118),(98,.110))): d=E3(np.sin(np.radians(a))*s,-np.cos(np.radians(a)),0);d=d/np.linalg.norm(d);e.cap([E3(s*.128*np.sin(np.radians(a)),.010-.110*np.cos(np.radians(a)),z),E3(s*.176*np.sin(np.radians(a)),.010-.150*np.cos(np.radians(a)),z+.012)],[.020*H_,.004*H_],R3,k=.012)
V,Tq=e.malla(4600);N=norm_(V,Tq);C=cas(V,N,2);u=V/H_;C[(u[:,2]<.098+.10*u[:,0]**2*8)&(u[:,1]<-.03)]=hx(CR);C[(u[:,2]<.056)]=hx(R2);g_=np.array([[.05,.158],[.095,.140],[.0,.170],[-.05,.158],[-.095,.140],[.12,.150],[-.12,.150]])
for gx,gz in g_: C[(np.hypot(u[:,0]-gx,u[:,2]-gz)<.0085)&(u[:,1]<.0)]=hx(R3)
en_cabeza(V,Tq,C,'cangrejo','brillo');gestos(man=E3(0,-.060,.080),par=E3(0,-.110,.262))
j=Esc(.0056);j.elip(E3(0,-.076,.058),E3(.076,.060,.022),C2,k=.02);Vj,Tj=j.malla(600);en_cabeza(Vj,Tj,C2,'mandT','piel','man');cab([(*elip(E3(0,-.090,.080),E3(.070,.052,.014),8,16),R4)],'bocaT','piel')
tq=cKDTree(V);Lb=np.array([V[tq.query(E3(x,-.16,.090+.022*(abs(x)/.1)**2))[1]]+[0,-.002,0] for x in np.linspace(-.098,.098,17)]);Lb[1:-1]=(Lb[:-2]+Lb[1:-1]*2+Lb[2:])/4;cab([(*tubo(spl(Lb,30),lambda t,q:.0052*np.sin(PI_*np.clip(t*.9+.05,0,1))**.5,up=(0,-1,0),m=6)[:2],R4)]+[(*tubo([Lb[i],Lb[i]+[0,-.004,-.014],Lb[i]+[0,-.002,-.030]],lambda t,q:.0075*(1.03-t)**.7,m=6)[:2],BL) for i in(2,4,12,14)],'colmT','brillo')
for s in(1,-1):
    for j_,(x,l_) in enumerate(((.022,.075),(.040,.062))): L=[E3(s*x,-.126,.078),E3(s*(x+.014),-.150,.052),E3(s*(x+.010),-.150,.052-l_*.6),E3(s*(x-.004),-.136,.052-l_)];v,f,t,a=tubo(spl(L,14),lambda t,q:.0135*H_*(1-t*.75)*(1+.15*np.abs(np.sin(t*10))),m=8);en_cabeza(v,tri_(f),np.where((t>.70)[:,None],hx(R4),np.where((np.abs(((t*3)%1)-.5)<.12)[:,None],hx(OR),hx(R3))),'maxilip','brillo','man')
    # tallo + ojo
    b=E3(s*.058,-.070,.190);tp_=E3(s*.080,-.104,.258);v,f,t,a=tubo(spl([b,b*.5+tp_*.5+[s*.004,.004,0],tp_-[0,0,.018]],10),lambda t,q:.0185*H_*(1-.25*t)*(1+.10*np.sin(t*22)),m=11);cab([(v,f,np.where((np.sin(t*22)>.3)[:,None],hx(R3),hx(RO)))],'tallo','brillo')
    ojo3(E3(s*.080,-.110,.264),.0370*H_,(s*.24,-1,-.02),'#fffdf4','#2a7ab8','#8ad8f8',tam=.78,parp=RO,parp2=R3,ceja=-20,lad=s,sube=.22,baja=.62)
    gordo([E3(s*.048,-.142,.286),E3(s*.080,-.150,.300),E3(s*.116,-.130,.302)],.016,.011,col=NE,pt=A2,n=8,punta=.3,ref=E3(0,0,.25))
    b=E3(s*.030,-.112,.166);L=np.array([b,b+[s*.050,-.070,.070],b+[s*.130,-.090,.120],b+[s*.220,-.060,.110],b+[s*.290,-.010,.060]]);k=f'an{s}';cadena(k,'head',spl(L,5)+O,r=.012,g=.8,k=10,kf=.5,d=.9,c=0);v,f,t,a=tubo(spl(L,26),lambda t,q:.0065*(1-t*.75)+.0008,m=6);mete('antenaT',v+O,f,np.where((np.abs(((t*9)%1)-.5)<.18)[:,None],hx(OR),hx(RO)),'brillo',None,wc=reparte(k,v+O))
# ---- casco kabuto: cuenco de laminas con nervios, visera, luna de oro, cubrenuca colgante y cordon rojo
hc=E3(0,.018,.166);Rh=giro(-7);n_=64;a=np.linspace(0,2*PI_,n_,endpoint=False);PF=[(.0,.142),(.022,.143),(.050,.130),(.074,.100),(.088,.060),(.094,.022),(.095,0)];uu=np.linspace(0,1,14);zz=np.interp(uu,np.linspace(0,1,7),[q[0] for q in PF]);rr=np.interp(uu,np.linspace(0,1,7),[q[1] for q in PF]);V_=np.concatenate([np.stack([np.sin(a)*r*(1+.018*(np.arange(n_)%8==0)),-np.cos(a)*r*.90*(1+.018*(np.arange(n_)%8==0)),np.full(n_,z)],1)*H_ for z,r in zip(zz,rr)]);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(13) for j in range(n_)];cc=np.where((np.tile(np.arange(n_)%8==0,14))[:,None],hx(OR),np.where((np.tile((np.arange(n_)//8)%2==0,14))[:,None],hx(AZ),hx(A2)));cab([(V_@Rh.T+hc,F_,cc)],'kabuto','brillo')
Hq=lambda x,y,z:hc+Rh@(np.array([x,y,z])*H_);AC=[(*tubo([Hq(np.sin(t)*.147,-np.cos(t)*.133,.002) for t in np.linspace(0,2*PI_,53)],lambda t,q:np.sqrt(1/((np.cos(q)/.0075)**2+(np.sin(q)/.0125)**2)),up=lambda q:(q-hc)*[1,1,0],m=8,cap=False)[:2],OR),(*torno(Hq(0,0,.095),[(-.004,.016),(.006,.015),(.012,.008),(.014,0)],14,Rh),OR)]
vi=[];AA=np.linspace(-1.02,1.02,19)
for k,(r,z) in enumerate(((.142,.004),(.176,-.010),(.172,-.018),(.142,-.008))): vi+=[Hq(np.sin(t)*r,-np.cos(t)*r*.92,z) for t in AA]
vi=np.array(vi);F_=[(i*19+j,i*19+j+1,((i+1)%4)*19+j+1,((i+1)%4)*19+j) for i in range(4) for j in range(18)];n0=normales(vi,F_);F_=F_ if (n0[:19,2]).mean()>0 else [q[::-1] for q in F_];AC.append((vi,F_,AZ));AC.append((*tubo([Hq(np.sin(t)*.176,-np.cos(t)*.176*.92,-.014) for t in AA],.0058,up=(0,0,1),m=6)[:2],OR))
c=Hq(0,-.142,.052);ma=[(np.cos(t)*.088,np.sin(t)*.080+.030) for t in np.linspace(PI_*.93,PI_*2.07,24)];mb=[(np.cos(t)*.066,np.sin(t)*.058+.040) for t in np.linspace(PI_*2.07,PI_*.93,22)];v,f=placa(np.zeros(3),[(x*H_,z*H_) for x,z in ma+mb],.009);AC.append((v@giro(-10).T+c,f,O3));AC.append((*torno(c+[0,-.006,-.032*H_],[(-.004,.020),(.006,.022),(.011,.016),(.012,0)],18,giro(80)),OR));AC.append((*elip(c+[0,-.018,-.032*H_],(.012,.007,.012),8,12),RO));cab(AC,'doradosT','metal')
for r_ in range(3):
    V_=[];A5=np.linspace(np.radians(96),np.radians(264),25)
    for k,dz in((0,0),(1,-.030)): V_+=[Hq(np.sin(t)*(.146+.016*r_+.012*k),.004-np.cos(t)*(.134+.016*r_+.012*k),-.006-.026*r_+dz) for t in A5]
    V_=np.array(V_);F_=[(j,j+1,25+j+1,25+j) for j in range(24)];n0=normales(V_,F_);F_=F_ if ((V_-hc)*n0*[1,1,0]).sum(1).mean()>0 else [q[::-1] for q in F_];n0=normales(V_,F_);cab([(np.concatenate([V_+n0*.003,V_-n0*.003]),F_+[tuple(k+50 for k in q[::-1]) for q in F_],AZ if r_%2 else A3),(*tubo(V_[25:],.0048,up=(0,0,1),m=5)[:2],OR)],'cubrenuca','brillo')
# ---- coraza: caparazon enorme a la espalda con puas, vientre segmentado crema, cuello de cuerda
e=Esc(.0085);b=espalda(.56,0,.0);e.elip(b+[0,.030,.02],[.262,.150,.270],RO,k=.02);e.elip(b+[0,-.115,.02],[.30,.14,.32],C2,k=.012).resta()
for i,t in enumerate(np.linspace(-1.9,1.9,11)): d=np.array([np.sin(t),0,np.cos(t)]);p=b+[0,.012,.02]+d*[.246,0,.254];e.cap([p-d*.02,p+d*.046+[0,.010,0]],[.028,.006],R3,k=.014)
V,Tq=e.malla(3600);N=norm_(V,Tq);C=cas(V,N,5);C[N[:,1]<-.35]=hx(C2);q=(V-b-[0,0,.02]);rr=np.hypot(q[:,0]/.262,q[:,2]/.270)
for gx,gz,gr_ in((0,.13,.030),(-.10,.08,.024),(.10,.08,.024),(0,.02,.036),(-.13,-.03,.022),(.13,-.03,.022),(-.07,-.10,.026),(.07,-.10,.026),(0,-.17,.020)): h=np.hypot(q[:,0]-gx,q[:,2]-gz);C[(h<gr_)&(N[:,1]>0)]=hx(R3);C[(h<gr_*.45)&(N[:,1]>0)]=hx(CR)
C[(np.abs(rr-.88)<.028)&(N[:,1]>-.2)]=hx(R2);fijo([(V,[tuple(t) for t in Tq],C)],{'spine01':.6,'spine02':.4},'caparazonT','brillo')
VT=top(CR,z0=-.06,manga=.05,cuello=-.03,off=lambda Q,c:.016+.0120*np.abs(np.sin(np.clip((c['z']+.06)/.145,0,9)*PI_))**.6*(bw(c)<.4),arr=0,dec=.55,sub=1,nom='vientreT',mat='brillo',gl=.3,zonas=[(lambda Q,c:np.where((bw(c)<.4),.0075-np.abs(((c['z']+.06)/.145+.5)%1-.5)*.056,-1),C2),(lambda Q,c:np.where(bw(c)<.5,np.abs(np.degrees(np.arctan2(Q[:,0],-(Q[:,1]-cw0))))*.0021-.135,.1),RO)])
for s in(1,-1): costura(VT,[[s*.100,yn-.030,Z(1.04)],frente(.80,s*.125,.05),frente(.50,s*.118,.05),frente(.20,s*.112,.05),frente(.0,s*.112,.05)],.0095,R3,alto=.016,nom='ribVT',n=26,mat='brillo')
rib=[[np.sin(t)*.116,yn-.006-np.cos(t)*.120,Z(1.16)-.020*np.cos(t)] for t in np.linspace(0,2*PI_,30,endpoint=False)];ribete(rib,.0225,BL,cier=True,m=10,nom='cuerdaN',pat=lambda t,a,v:np.where((np.sin(t*2*PI_*16+a*2)>.2)[:,None],hx(BL),hx(B2)))
for x in(-.055,0,.055):
    q=np.array([x,yn-.146+abs(x)*.25,Z(1.11)]);Zg=[q,q+[.010,-.006,-.022],q+[-.010,-.010,-.044],q+[.008,-.012,-.070],q+[-.004,-.012,-.094]];fijo([(*tubo(Zg,lambda t,qq:np.sqrt(1/((np.cos(qq)/.003)**2+(np.sin(qq)/.0145)**2)),up=(0,-1,0),m=8)[:2],BL)],'spine01','papelT','tela')
# ---- hombreras de laminas con cordones, patitas traseras con huesos
hombr2(AZ,OR,r=.108,n=4,dz=.015,paso=.036,mat='brillo',col2=A3,rem=RO,inc=24)
pt_=lambda t,a,v:np.where((t>.80)[:,None],hx(R4),np.where((np.abs(((t*3)%1)-.0)<.06)[:,None],hx(OR),np.where((np.sin(a)>.4)[:,None],hx(R3),hx(RO))))
for s in(1,-1):
    for i in range(3):
        b2=np.array([s*.165,cw0+.045,Z(.62-.24*i)]);k=f'pt{s}{i}';L=np.array([b2,b2+[s*.110,.010,.080-.02*i],b2+[s*.205,.0,.010-.03*i],b2+[s*.235,-.030,-.120-.02*i]]);cadena(k,'spine02',L,r=.02,g=.8,k=15,kf=.32,d=.84,c=0);v,f,t,a=tubo(spl(L,24),lambda t,q:.0265*(1-.80*t)*(1+.20*np.exp(-(((t*3)%1-.5)/.3)**2)),up=(0,1,0),m=9);mete('patitaT',v,f,pt_(t,a,v),'brillo',None,wc=reparte(k,v))
# ---- brazo derecho con guantelete; izquierdo acaba en una tenaza descomunal que abre y cierra
def quit(k,t0,t1,nm,off,nb,ld='LR'): return funda2(k,t0,t1,lambda Q,c:off+.0085*np.abs(np.sin(((bz(c) if k=='b' else pz(c))-t0)/(t1-t0)*nb*PI_))**.6,RO,lados=ld,nom=nm,suav=3,sub=1,dec=.55,mat='brillo',gl=.4,zonas=[(lambda Q,c:.0065-np.abs((((bz(c) if k=='b' else pz(c))-t0)/(t1-t0)*nb+.5)%1-.5)*.07,R2),(lambda Q,c:np.where(ruido3(Q,26,3)>.30,.01,-1),R3)])
quit('b',.10,.94,'brazoT',.010,2);quit('b',1.04,1.40,'antebT',.013,1,'R');quit('p',.30,.94,'musloT',.013,2);quit('p',1.06,1.30,'espinT',.012,1)
funda2('b',1.32,1.84,.018,AZ,lados='R',nom='koteT',suav=3,sub=1,dec=.5,mat='brillo',alto_=(OR,.0085,.014,'metal'),bajo=(OR,.0085,.014,'metal'),zonas=[(lambda Q,c:.0050-np.abs(((bz(c)-1.32)/.13)%1-.5)*.032,OR)]);funda2('b',1.80,2.40,.0070,A2,lados='R',nom='mitonT',suav=2,sub=1,dec=.55,bajo=(OR,.0045,.006))
fn=rama('L','b');d=nor(fn(1.9)-fn(1.1));w=bon('wrist.L');k3=bon('finger3-1.L');kk=bon('finger5-1.L')-bon('finger2-1.L');kk=nor(kk-(kk@d)*d);n=np.cross(d,kk);n=n if n@(bon('finger3-3.L')-k3)<0 else -n
quit('b',1.04,1.50,'antebT',.014,1,'L');c0=w+d*.045;R=np.column_stack([n,kk,d]);T0=lambda x,y,z:c0+R@np.array([x,y,z],float)
e=Esc(.0078);e.elip(T0(0,0,-.060),[.066,.060,.070],RO,k=.02,R=R).elip(T0(.010,0,.060),[.112,.078,.120],RO,k=.04,R=R).cap([T0(.052,0,.120),T0(.086,0,.205),T0(.070,0,.290),T0(.018,0,.345)],[.070,.056,.036,.008],RO,k=.03,n=14,plano=(tuple(kk),.86))
for i in range(5): e.elip(T0(.046-.004*i,0,.175+.032*i),[.014-.0012*i,.017,.013],CR,k=.006,R=R)
for i,(x,z) in enumerate(((.108,.02),(.128,.09),(.136,.16))): e.cap([T0(x-.02,0,z),T0(x+.032,0,z+.022)],[.024,.005],R3,k=.012)
V,Tq=e.malla(3000);N=norm_(V,Tq);C=e.colores(V,.006);q=ruido3(V,18,4);sel=np.abs(C-hx(RO)).sum(1)<.05;C[sel&(q>.24)]=hx(R3);C[sel&(q<-.26)]=hx(R2);u=(V-c0)@R;C[(np.abs(u[:,2]+.012)<.012)&sel]=hx(OR);C[u[:,2]>.318]=hx(R4);fijo([(V,[tuple(t) for t in Tq],C)],{'wrist.L':1},'tenazaA','brillo')
e=Esc(.0072);e.cap([T0(-.052,0,.095),T0(-.098,0,.165),T0(-.098,0,.245),T0(-.034,0,.325)],[.046,.040,.028,.006],R3,k=.02,n=14,plano=(tuple(kk),.86))
for i in range(4): e.elip(T0(-.056+.004*i,0,.175+.034*i),[.012-.001*i,.015,.012],CR,k=.006,R=R)
e.elip(T0(-.050,0,.092),[.036,.066,.036],OR,k=.006,R=R);V,Tq=e.malla(1500);C=e.colores(V,.005);C[((V-c0)@R)[:,2]>.300]=hx(R4);fijo([(V,[tuple(t) for t in Tq],C)],{'finger3-1.L':1},'tenazaB','brillo')
cP=coord(P,W);TAPA.append(('m',(cP['bLw']>.4)&(cP['bL']>1.88)))
# ---- faldar de laminas azules, faja con nudo, katana; grebas, patas de cangrejo
fd=lambda t,a,v:np.where((np.abs(((t*4)%1)-.0)<.12)[:,None]|(t>.95)[:,None],hx(OR),np.where((np.floor(t*4)%2==0)[:,None],hx(AZ),hx(A3)));[falda(.06,.36,.10,fd,ang=(a0,a1),off=.040,nc=3,seg=2,n=f'kus{i}_',filas=17,forro=R2,r=.05) for i,(a0,a1) in enumerate(((-30,30),(36,84),(276,324),(90,140),(220,270),(146,214)))]
cinto(.09,BL,off=.044,alto=.042,g=.0120,mat='tela');cinto(.09,RO,off=.058,alto=.0085,g=.0050,mat='tela');q=elipse(.09,.074)(-.50);fijo([(*elip(q,(.027,.020,.027),8,11),B2)],'spine05','nudoF','tela')
for i,(dx,l_) in enumerate(((-.020,.44),(.030,.34))): cinta(f'fj{i}','pelvis',[q+[0,-.006,-.01],q+[dx*.6,-.034,-l_*.35],q+[dx,-.046,-l_*.7],q+[dx*1.2,-.040,-l_]],lambda t:.028+.012*t,lambda t,a,v:np.where((t>.92)[:,None],hx(OR),np.where(((t>.80)&(t<.86))[:,None],hx(RO),hx(BL))),th=.15,seg=3,g=6,k=7,c=64,up=(-.3,-1,0),nn=13)
b0=np.array([-.195,-.140,Z(.30)]);b1=np.array([-.270,.360,Z(-.16)]);Lk=spl([b0,(b0+b1)/2+[-.014,0,.026],b1],26);v,f,t,a=tubo(Lk,lambda t,q:.0165*(1-.12*t)*np.sqrt(1/((np.cos(q)/.75)**2+np.sin(q)**2)),up=(1,0,0),m=9);cc=np.tile(hx(NE),(len(v),1));cc[t<.27]=hx(BL);cc[(t<.25)&((np.sin(t*95+a*2)>0))]=hx(RO);cc[(np.abs(t-.45)<.018)|(np.abs(t-.95)<.03)]=hx(OR);L=[(v,f,cc)];d=nor(Lk[8]-Lk[6]);L.append((*torno(Lk[7],[(-.006,.036),(-.003,.041),(.003,.041),(.006,.036)],12,alinea([0,0,1],d)),OR));fijo(L,'spine05','katanaT','brillo')
pant(A2,z1=.03,t1=.42,off=.008,sim=None,arr=.3,dec=.6,sub=0,nom='short')
funda2('p',1.22,1.84,lambda Q,c:.018+.010*np.exp(-(((np.degrees(np.arctan2(np.abs(Q[:,0])-.13,-(Q[:,1]-cw0+.01))))/26)**2)),AZ,nom='suneT',suav=4,sub=1,dec=.5,mat='brillo',alto_=(OR,.0095,.015,'metal'),bajo=(OR,.0090,.014,'metal'),zonas=[(lambda Q,c:.0050-np.abs(((pz(c)-1.22)/.155)%1-.5)*.066,OR)])
for s in 'LR': k=bon('lowerleg01.'+s)+[0,-.074,.004];fijo([(*elip(k,(.050,.028,.054),10,16),OR),(*elip(k+[0,-.016,.004],(.030,.018,.034),9,13),RO)],{'lowerleg01.'+s:.6,'upperleg01.'+s:.4},'rodT','metal')
for s in 'LR':
    an=bon('foot.'+s);z_=P[cuer][(wf[s][cuer]>.5)][:,2].min();xc=P[cuer][(wf[s][cuer]>.5)][:,0].mean();yb=an[1];e=Esc(.0062);e.cap([an+[0,.004,.095],an+[0,.002,.045],[xc,yb-.020,z_+.044]],[.040,.040,.046],RO,k=.03);e.elip([xc,yb-.030,z_+.036],[.058,.066,.034],RO,k=.03)
    for a_,l_ in((-.50,.165),(.50,.165),(-1.35,.120),(1.35,.120),(PI_,.095)): t_=np.array([xc+np.sin(a_)*l_,yb-.026-np.cos(a_)*l_,z_+.004]);m_=np.array([xc+np.sin(a_)*l_*.55,yb-.026-np.cos(a_)*l_*.55,z_+.050]);e.cap([[xc+np.sin(a_)*.03,yb-.030-np.cos(a_)*.03,z_+.036],m_,t_],[.026,.024,.0055],R3,k=.010,n=9)
    e.caja([xc,yb-.04,z_-.058],[.4,.5,.060],R4,k=.004).resta();v,t=e.malla(1900);C=e.colores(v,.004);C[(np.hypot(v[:,0]-xc,v[:,1]-yb+.026)>.120)&(v[:,2]<z_+.035)]=hx(R4);fijo([(v,[tuple(i) for i in t],C)],{'foot.'+s:1},'pataT','brillo');TAPA.append(('pie',s))
X['suela']=0;X['unas']=None;cuelloB(.076,R2,z_=.98,anill=.05);sincuerpo()
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=RO)
