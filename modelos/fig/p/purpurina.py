cuerpo('purpurina',g='m',mus=.50,peso=.22,pier=.70,hom=.30,cint=.60,H=.274,piel='#9a6040',piel2='#623a26',mano=.6)
cabeza(mand=1.05,menton=1.06,nariz=1.08,narizx=1.35,labio=1.15,pomulo=.6)
PE,P2,P3,BL,B2,B3,OR,ON,O3,RS,S2,S3,CY,C2,NE,MO,NA='#33221f','#1c1112','#5e4038','#fcf9ff','#d6d0ee','#aaa2cc','#f6c640','#b0802a','#fff0a8','#ff5ab0','#c02e80','#ffa8d8','#4ae0f0','#2a9ac0','#1e1830','#8a5cf0','#ff9a3c'
yn=bon('neck01')[1]
# ---- afro-planeta: cientos de rizos en muelle con brillos, peine dorado y anillo de Saturno
casco(lo=.80,lat=.46,nuca=.20,vol=.10,surcos=10,col=P2)
ca=np.array([0,.028,.190]);Rf=np.array([.205,.200,.185]);rg=np.random.default_rng(5);N_=300;gi=PI_*(3-5**.5);RZ=[]
for i in range(N_):
    z=1-2*(i+.5)/N_;r=np.sqrt(1-z*z);q=i*gi;d=np.array([r*np.cos(q),r*np.sin(q),z]);p=ca+d*Rf
    if (d[1]<-.02 and p[2]<.232 and abs(p[0])<.128) or p[2]<.035 or (p[2]<.10 and d[1]<.10): continue
    x=nor(np.cross(d,[.3,.2,1]));y=np.cross(d,x);nv=5;k=rg.uniform(.85,1.18);T_=np.linspace(0,1,10);L=np.array([p-d*.030+d*.052*t*k+(x*np.cos(t*nv*1.7+i)+y*np.sin(t*nv*1.7+i))*.0165*k*(1-.35*t) for t in T_]);v,f=tubo(L,lambda t,q:.0135*k*(1-.35*t),up=tuple(d),m=5)[:2];c0=[PE,P2,PE,'#40291f',P2][i%5];cc=np.tile(hx(c0),(len(v),1));cc[((v-ca)/Rf@nor([-.4,-.6,.75])>.97)]=hx(P3);RZ.append((v,f,cc))
cab(RZ,'afro','pelo');BR=[]
for i in range(56):
    d=nor(rg.normal(size=3)+[0,-.35,.5]);p=ca+d*(Rf+.014)
    if d[1]<0 and p[2]<.275 and abs(p[0])<.150: continue
    BR.append((*elip(p,(.0058,)*3,4,6),[CY,O3,S3,'#ffffff'][i%4]))
cab(BR,'brillosA','luz')
Rs=giro(-17,31);T8=np.linspace(0,2*PI_,73);cs_=ca+[0,0,.020];AN=[]
for r0,r1,c1 in((.262,.290,OR),(.294,.306,RS),(.310,.330,CY)):
    V_=np.concatenate([np.stack([np.cos(T8[:-1])*r,np.sin(T8[:-1])*r*.98,np.full(72,h)],1) for r,h in((r0,.004),(r1,.004),(r1,-.004),(r0,-.004))])@Rs.T+cs_;F_=[(a*72+j,a*72+(j+1)%72,((a+1)%4)*72+(j+1)%72,((a+1)%4)*72+j) for a in range(4) for j in range(72)];n0=normales(V_,F_);F_=F_ if (n0[:72]@Rs[:,2]).mean()>0 else [f[::-1] for f in F_];AN.append((V_,F_,c1))
AN+=[(*elip(cs_+Rs@np.array([np.cos(q)*.276,np.sin(q)*.270,.004]),(.0062,)*3,5,7),'#ffffff' if i%2 else O3) for i,q in enumerate(np.arange(20)*2*PI_/20)];cab(AN,'saturno','metal')
p=ca+[-.105,-.098,.145];Rp=giro(20,-34,18);L=[(*caja(p+Rp@np.array([0,0,.034]),(.030,.0055,.014),Rp,.3),OR)]+[(*tubo([p+Rp@np.array([x,0,.026]),p+Rp@np.array([x,0,-.050])],lambda t,q:.0038*(1-t*.5),m=5)[:2],OR) for x in(-.024,-.012,0,.012,.024)]+[(*elip(p+Rp@np.array([0,-.006,.036]),(.010,.004,.010),7,10),RS)];cab(L,'peine','metal')
# patillas, bigotazo, perilla corta y gafas de espejo en forma de estrella
for s in(1,-1):
    gordo([sobre(s*82,.56,.03),sobre(s*80,.36,.05),sobre(s*70,.20,.06),sobre(s*58,.145,.045)],.040,.013,col=PE,pt=P2,n=9,punta=.35);gordo([en(s*.012,.205,.010),en(s*.075,.200,.026),en(s*.150,.160,.026),en(s*.185,.105,.028)],.024,.015,col=PE,pt=P2,n=10,punta=.18)
AC=[];AL=[]
for s in(1,-1):
    pe=en(s*.165,.415,0);p=np.array([pe[0]*1.02,pe[1]-.020,pe[2]]);Rg=alinea([0,0,1],nor([s*.26,-1,.02]));up=Rg.T@np.array([0,0,1.]);a0=np.arctan2(up[1],up[0]);st=[(np.cos(a0-i*PI_/5)*(.050 if i%2==0 else .031),np.sin(a0-i*PI_/5)*(.050 if i%2==0 else .031)) for i in range(10)];Q=np.array([[x,y,0] for x,y in st]);Qs=np.concatenate([Q[-2:],Q,Q[:3]]);Qs=spl(Qs,70);i0=8;V0=Q@Rg.T+p;AC.append((*tubo(np.concatenate([V0,V0[:1]]),.0048,up=Rg[:,2],m=6,cap=False)[:2],OR));m_=10;V_=np.concatenate([Q*.96+[0,0,-.0015],Q*.60+[0,0,.0035],[[0,0,.0050]]])@Rg.T+p;F_=[(j,(j+1)%m_,m_+(j+1)%m_,m_+j) for j in range(m_)]+[(m_+j,m_+(j+1)%m_,2*m_) for j in range(m_)];n0=normales(V_,F_);F_=F_ if (n0@Rg[:,2]).mean()>0 else [f[::-1] for f in F_];gg=np.clip((V_[:,2]-p[2])/.045*.5+.5,0,1);AL.append((V_,F_,mix(hx('#d8388c'),hx('#ffb050'),gg)));AL.append((*tubo([p+Rg@np.array([0,0,.0065])+[-.018,0,.004],p+Rg@np.array([0,0,.0065])+[-.004,0,.020]],.0030,m=4)[:2],'#fff6e0'));AC.append((*tubo([p+[s*.040,.004,.008],sobre(s*74,.44,.06),sobre(s*92,.42,.05)],.0040,m=6)[:2],OR))
AC.append((*tubo(spl([[-.026,-.113,.119],[0,-.120,.124],[.026,-.113,.119]],7),.0042,m=6)[:2],OR));cab(AC,'gafasE','metal');cab(AL,'lentesE','brillo');p=sobre(-90,.25,.02)+[-.012,0,-.006];cab([(*tubo([p+[0,np.cos(q)*.013,np.sin(q)*.013] for q in np.linspace(0,2*PI_,17)],.0036,up=(1,0,0),m=6,cap=False)[:2],OR)],'aroP','metal')
# ---- mono blanco abierto al pecho, solapas enormes, mangas de campana con forro rosa, estrellas y tachas de espejo
mo=lambda Q,c:np.where((Q[:,1]<cw0+.02)&(bw(c)<.5),np.abs(Q[:,0])-np.interp(c['z'],[.30,.52,.80,1.05],[-.02,.034,.072,.070]),1.)
MN=top(BL,z0=.06,manga=1.20,cuello=-.022,off=.010,arr=.45,dec=.42,sub=1,nom='mono',campo=mo,ribc=(OR,.0052,.009),gl=.12)
# solapas picudas
for s in(1,-1):
    P5=[[s*.074,yn+.044,Z(1.17)],[s*.088,yn-.030,Z(1.13)],frente(.92,s*.074,.026),frente(.62,s*.040,.026)];Pe=[[s*.112,yn+.070,Z(1.15)],[s*.215,yn-.052,Z(1.075)],frente(.90,s*.170,.042),frente(.60,s*.052,.034)];A5=spl(np.array(P5),13);B5=spl(np.array(Pe),13);W5=np.concatenate([A5,(A5+B5)/2+[0,-.014,.010],B5]);F5=[(a*13+j,a*13+j+1,(a+1)*13+j+1,(a+1)*13+j) for a in range(2) for j in range(12)];n5=normales(W5,F5);F5=F5 if n5[:,1].mean()<0 else [f[::-1] for f in F5];n5=normales(W5,F5);C5=np.tile(hx(BL),(39,1));bo=np.concatenate([A5[:1],B5,A5[-1:]]);fijo([(np.concatenate([W5+n5*.003,W5-n5*.003]),F5+[tuple(k+39 for k in f[::-1]) for f in F5],np.concatenate([C5,np.tile(hx(RS),(39,1))])),(*tubo(bo,.0055,up=(0,-1,0),m=6)[:2],OR)],{'spine01':.6,'spine02':.4},'solapaG','tela')
    for j,(z,x) in enumerate(((.92,.120),(.99,.150))): v,f=placa(np.array(frente(z,s*x,.062))+[0,-.004,0],estrella(.0135,.45),.003);fijo([(v,f,OR if j else CY)],'spine01','estS','metal')
mc=lambda t,u,v:np.where((t>.93)[:,None],hx(OR),np.where((t>.80)[:,None],hx(RS),np.where((t>.70)[:,None],hx(CY),hx(BL))))
aro('b',1.12,.016,.0062,OR,alto=.012,mat='metal');mangaG(mc,t0=1.04,t1=1.80,r0=.048,r1=.058,cae=.135,forro=RS,canto=OR,k=9,g=5,ond=.004)
rg=np.random.default_rng(9);LE=[]
for i in range(150):
    s_=rg.integers(2);z=rg.uniform(.08,.98);x=rg.uniform(-.17,.17);p0=frente(z,x,.03) if s_ else espalda(z,x,.03)
    if s_ and abs(x)<np.interp(z,[.3,.52,.8],[.0,.055,.10]): continue
    p,n_,_=sobre_prenda(MN,p0);LE.append((*torno(np.asarray(p)+nor(n_)*.002,[(-.001,.0068),(.0018,.0056),(.0024,0)],5,alinea([0,0,1],nor(n_))),[CY,S3,O3,'#ffffff',OR][rg.integers(5)]))
cose(MN,LE,nom='lentej',mat='brillo')
emblema(MN,.64,0,estrella(.088,.46),OR,atras=True,mat='metal',nom='estE',canto=RS,alza=.008);emblema(MN,.64,0,estrella(.052,.46),CY,atras=True,mat='brillo',nom='estE2',alza=.016)
# pecho: cadenas gordas y medallon-bola de espejos
for j,(zb,r_,n_c) in enumerate(((.80,.0062,30),(.66,.0085,30))):
    LL=spl([[-.066,yn-.030,Z(1.13)],frente(np.mean([zb,1.0])+.03,-.044,.018),frente(zb,0,.024),frente(np.mean([zb,1.0])+.03,.044,.018),[.066,yn-.030,Z(1.13)]],n_c);fijo([(*elip(q,(r_,)*3,5,8),OR if i%2 else O3) for i,q in enumerate(LL)],'spine01','cadenaP','metal')
q=frente(.66,0,.052)+[0,0,-.040];cadena('bol','spine02',np.array([q+[0,.01,.04],q,q+[0,0,-.03]]),r=.03,g=7,k=8,kf=.5,d=.88,c=2);R0=.036;L=[]
v,f=elip([0,0,0],(R0,)*3,10,18);L.append((v+q,f,'#8a90b4'))
for a in range(1,10):
    ph=a*PI_/10;nn_=max(6,int(18*np.sin(ph)))
    for j in range(nn_): q_=j/nn_*2*PI_;d=np.array([np.sin(ph)*np.cos(q_),np.sin(ph)*np.sin(q_),np.cos(ph)]);L.append((*caja(q+d*R0,(.0046,.0046,.0016),alinea([0,0,1],d),.1),['#ffffff','#cdd6f4',CY,S3,'#e8ecff',O3][(a*7+j*5)%6]))
L.append((*torno(q+[0,0,R0],[(-.002,.012),(.005,.010),(.008,.004)],10),OR));v,f,c=une(L);mete('bolaE',v,f,c,'brillo',None,wc=reparte('bol',v))
# ---- cinturon-trofeo, pantalon campana con cuchillas de colores y estrellas, plataformas transparentes con purpurina
cinto(.10,OR,off=.028,alto=.030,g=.0090,heb=None,mat='metal');q=elipse(.10,.040)(0);fijo([(*torno(q+[0,-.006,0],[(-.006,.0),(-.005,.050),(.003,.051),(.008,.042),(.009,.0)],26,giro(90)),OR),(*tubo([q+[np.cos(z)*.046,-.014,np.sin(z)*.046] for z in np.linspace(0,2*PI_,31)],.0042,up=(0,1,0),m=6,cap=False)[:2],RS)]+[(*elip(q+[np.cos(z)*.046,-.018,np.sin(z)*.046],(.0045,)*3,5,7),'#ffffff') for z in np.arange(12)*PI_/6],'spine05','hebD','metal');v,f=placa(q+[0,-.018,0],estrella(.034,.46),.006);fijo([(v,f,RS),(*elip(q+[0,-.026,0],(.009,.005,.009),7,10),CY)],'spine05','hebDE','brillo')
fijo([(*elip(elipse(.10,.040)(a),(.0085,)*3,6,9),[CY,RS,'#ffffff'][i%3]) for i,a in enumerate(np.linspace(.55,2*PI_-.55,20))],'spine05','gemasC','brillo')
an_=lambda Q:np.arctan2(Q[:,1]-cw0,(Q[:,0]-np.sign(Q[:,0])*np.interp(Q[:,2],[rama('L','p')(1.9)[2],rama('L','p')(.2)[2]],[.175,.140]))*np.sign(Q[:,0]));cu_=lambda t0,w:(lambda Q,c:np.where(pz(c)>t0,w*(pz(c)-t0)-np.abs(an_(Q)-0)*.10,-1)*.5)
PT=pant(BL,z1=.16,t1=1.93,off=lambda Q,c:.009+.075*suave((pz(c)-1.05)/.85)**1.25*(pz(c)>.9),sim=None,arr=.35,nom='campana',dec=.42,sub=1,gl=.12,bajo=(OR,.0075,.013),zonas=[(cu_(.98,.150),OR),(cu_(1.06,.135),RS),(cu_(1.22,.110),CY),(cu_(1.42,.085),MO)])
LE=[]
for i in range(110):
    s='LR'[rg.integers(2)];t=rg.uniform(.05,1.85);a=rg.uniform(0,2*PI_);c0=rama(s,'p')(t);p,n_,_=sobre_prenda(PT,c0+np.array([np.cos(a),np.sin(a),0])*.12);LE.append((*torno(np.asarray(p)+nor(n_)*.002,[(-.001,.0068),(.0018,.0056),(.0024,0)],5,alinea([0,0,1],nor(n_))),[CY,S3,O3,'#ffffff',OR][rg.integers(5)]))
cose(PT,LE,nom='lentejP',mat='brillo')
for s in 'LR':
    sg=1 if s=='L' else -1
    for t,r_ in((.30,.024),(.56,.018),(.80,.014)): p,n_,_=sobre_prenda(PT,rama(s,'p')(t)+[sg*.14,-.02,0]);n_=nor(n_);R=np.column_stack([nor(np.cross([0,0,1],-n_)),-n_,nor(np.cross(-n_,nor(np.cross([0,0,1],-n_))))]);v,f=placa(np.zeros(3),estrella(r_,.46),.003);fijo([(v@R.T+np.asarray(p)+n_*.005,f,OR)],{'upperleg01.'+s:1},'estP','metal')
calza(RS,CY,punta=OR,talon=OR,vira=OR,cordon=None,cana=.030,alto=.080,ancho=1.06,mat='brillo',puntera=.10,taco=.035);X['unas']=OR
for s in 'LR':
    for k_,j_ in((2,1),(4,1)) if s=='L' else ((3,1),(1,1)): h,t,_=HU[f'finger{k_}-{j_}.{s}'];d=nor(t-h);x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);c=h*.45+t*.55;fijo([(*tubo([c+(x*np.cos(q)+y*np.sin(q))*.0128 for q in np.linspace(0,2*PI_,15)],.0040,up=d,m=6,cap=False)[:2],OR)],{f'finger{k_}-{j_}.{s}':1},'anilloD','metal')
termina();caraw(**{**HOMBRE,**dict(ojo=('#3a1c0a','#8a5424','#f8c880'),ceja='#241614',cg=.028,cy=.565,ct=.06,bs='sonrisa',bw=.13,rubor=.14,vello='#241614',vu=.10,lb=.8,labio='#7a3a30',labio2='#b0604e')})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'purpurina')
