cuerpo('rita',g='f',mus=.6,peso=.32,pier=.48,hom=.0,cint=.35,H=.280,piel='#e0a478',piel2='#a86c4c',mano=.55)
cabeza(mand=1.02,menton=1.04,nariz=.95,labio=.95,pomulo=.55)
PE,P2,P3,CU,C2,C3,C4,TU,T2,RO,R2,CR,CS,OR,ON,ME,AZ,A2,VE,NE='#a04e24','#74341a','#d07a3c','#845232','#573420','#b0764a','#d6a06c','#2eb0a4','#1c7a74','#dc4630','#9a2a20','#f8e9cc','#dcc49c','#f0bc44','#a87a22','#c0c8d8','#42609a','#2c4472','#6aa84a','#241a20'
yn=bon('neck01')[1]
# ---- melena cobriza: raya al lado, mechones ondulados y trenza de espiga con lazo de cuero
casco(lo=.82,lat=.46,nuca=.20,vol=.070,surcos=18,col=PE,peina=.7)
for i,(a0,a1,u1,w_) in enumerate(((6,-12,.62,.032),(4,-32,.52,.036),(2,-54,.38,.034),(10,28,.60,.032),(14,48,.44,.034))): gordo([sobre(a0,.90,.08),sobre(a0+(a1-a0)*.4,.84,.17),sobre(a0+(a1-a0)*.8,.72,.20),sobre(a1,u1+.06,.175),sobre(a1*1.12,u1-.05,.19),sobre(a1*1.04,u1-.13,.165)],w_,.018,col=[PE,P2,PE][i%3],pt=P3,g0=.45,g1=.8,n=13,punta=.25)
for s in(1,-1):
    k=f'la{s}';b=sobre(s*74,.44,.15);LK=[b,b+[s*.018,-.018,-.075],b+[s*.002,-.034,-.150],b+[s*.024,-.040,-.225]];cadena(k,'head',np.array(LK)+O,r=.02,g=5,k=8,kf=.6,d=.88,c=1|2|32);gordo([sobre(s*60,.80,.12),sobre(s*72,.62,.17)]+LK,.034,.019,col=PE,pt=P3,g0=.5,g1=.85,n=15,cad=k,punta=.2);gordo([sobre(s*84,.66,.12),sobre(s*88,.48,.15),sobre(s*86,.28,.15),sobre(s*82,.05,.17)],.030,.016,col=P2,pt=P3,g0=.6,g1=.9,n=11,punta=.2)
L=np.array([sobre(178,.36,.13),[.0,.150,.045],[.030,.165,-.060],[.070,.150,-.190],[.105,.120,-.310],[.115,.095,-.420]]);trenza('tz',L,.030,PE,nud=15,g=5,k=7,d=.88);Q=spl(L,30);d=nor(Q[28]-Q[26]);G_=[(*torno(Q[27],[(-.014,.022),(-.012,.027),(.012,.027),(.014,.022)],12,alinea([0,0,1],d)),TU)]+[(*torno(Q[27]+d*z_,[(-.002,.0285),(.002,.0285)],12,alinea([0,0,1],d)),C2) for z_ in(-.006,.006)]+[(*tubo([Q[28],Q[29]+d*.02,Q[29]+d*.075],lambda t,q:.031*np.sin(PI_*np.clip(t*.8+.16,0,1))**.7+.0008,m=9)[:2],P3)]+[(*tubo([Q[27]+[s*.02,.01,0],Q[27]+[s*.036,.02,-.04],Q[27]+[s*.034,.026,-.09]],.0036,m=5)[:2],C2) for s in(1,-1)]+[(*elip(Q[27]+[s*.034,.026,-.095],(.007,.007,.009),6,8),TU) for s in(1,-1)];v,f,c=une(G_);mete('lazoT',v+O,f,c,'tela',None,wc=reparte('tz',v+O))
for s in(1,-1): p=sobre(s*90,.27,.03)+[s*.012,-.004,-.004];cab([(*elip(p,(.0065,)*3,6,8),ME),(*elip(p+[0,-.002,-.018],(.0085,.005,.0125),7,10),TU),(*tubo([p+[np.cos(q)*.0095,-.002,-.018+np.sin(q)*.0135] for q in np.linspace(0,2*PI_,15)],.0026,up=(0,1,0),m=5,cap=False)[:2],ME)],'pendT','brillo')
# ---- sombrero vaquero: copa con pliegues, ala curvada, cinta con conchas de plata y dos plumas
hc=np.array([0,.020,.885*HC]);Rh=giro(-9,4,0);T8=lambda v:hc+np.asarray(v,float)@Rh.T;nA=60;a_=np.linspace(0,2*PI_,nA,endpoint=False);V_=[];pf=[(.300,1),(.255,1),(.205,1),(.160,1),(.124,1)]
for i,(r_,_) in enumerate(pf): q=(r_-.124)/.176;rx=r_*(1-.10*q);ry=r_*1.02;V_.append(np.stack([np.sin(a_)*rx*(1-.16*q*np.sin(a_)**2),-np.cos(a_)*ry,.085*q**1.5*np.sin(a_)**2*np.abs(np.sin(a_))**.5-.050*q**1.6*np.cos(a_)**2+.002],1))
cp=[(0,1.0),(.035,.985),(.075,.93),(.108,.88),(.126,.80),(.128,.62),(.116,.40),(.108,.0)]
for z,k in cp: rx,ry=.118*k,.128*k;V_.append(np.stack([np.sin(a_)*rx*(1-.16*(z>.07)*np.exp(-((np.abs(a_-0)%(2*PI_)-0)/.5)**2)),-np.cos(a_)*ry,z+.022*(z>.07)*np.cos(a_)**2*k-.030*(z>.10)*np.exp(-(np.sin(a_)*k/.32)**2)*(1-.6*np.abs(np.cos(a_))*k)],1))
V_=np.concatenate(V_);nr=len(pf)+len(cp);F_=[(i*nA+j,i*nA+(j+1)%nA,(i+1)*nA+(j+1)%nA,(i+1)*nA+j) for i in range(nr-1) for j in range(nA)];n0=normales(V_,F_);F_=F_ if n0[:nA*4,2].mean()>0 else [f[::-1] for f in F_];n0=normales(V_,F_);m_=len(V_);C_=np.tile(hx(CU),(m_,1));C_[:nA]=hx(C2);C2_=np.tile(hx(C2),(m_,1));AC=[(T8(np.concatenate([V_+n0*.0035,V_-n0*.0045])),F_+[tuple(i+m_ for i in f[::-1]) for f in F_],np.concatenate([C_,C2_]))];bo=V_[:nA];AC.append((*tubo(T8(np.concatenate([bo,bo[:1]])),.0066,up=Rh[:,2],m=7,cap=False)[:2],C3))
for z_,al,c_ in((.018,.014,RO),(.018,.0055,CR)): AC.append((*tubo(T8([[np.sin(t)*(.1205 if c_==RO else .1225),-np.cos(t)*(.1305 if c_==RO else .1325),z_] for t in np.linspace(0,2*PI_,49)]),lambda t,q:np.sqrt(1/((np.cos(q)/.0045)**2+(np.sin(q)/al)**2)),up=lambda q:q-T8([0,0,.018]),m=8,cap=False)[:2],c_))
cab(AC,'vaquero','tela');G_=[]
for i,t in enumerate(np.linspace(-1.5,1.5,7)): p=T8([np.sin(t)*.127,-np.cos(t)*.137,.018]);R=Rh@alinea([0,0,1],nor([np.sin(t),-np.cos(t),0]));r_=.0185 if i==3 else .0125;G_+=[(*torno(p,[(-.003,.0),(-.002,r_),(.002,r_*.95),(.004,r_*.55),(.005,0)],12,R),ME),(*elip(p+R[:,2]*.005,(r_*.40,)*3,6,9),TU)]
cab(G_,'conchas','metal');cab([pluma1(T8([.124,.020,.022]),Rh@np.array([.40,.62,.75]),Rh@np.array([.9,-.4,0]),.200,.024,TU,pt=CR,curva=.16,m=10),pluma1(T8([.124,.036,.020]),Rh@np.array([.55,.80,.45]),Rh@np.array([.9,-.4,.1]),.165,.021,RO,pt=OR,curva=.18,m=9),pluma1(T8([.122,.006,.024]),Rh@np.array([.30,.40,.95]),Rh@np.array([.9,-.4,0]),.120,.017,CR,pt=C2,curva=.12,m=8)],'plumasV','tela')
e0=en(.045,.155,.004);cab([(*tubo([e0+[0,.012,0],e0+[.030,-.030,-.006],e0+[.066,-.066,.006]],.0028,m=5)[:2],'#d8c05a')]+[(*elip(e0+[.066,-.066,.006]+np.array([.55,-.5,.25])*(.006+.008*j)+np.array([0,0,(-1)**j*.0045]),(.0048,.0048,.0062),5,7),'#f0d878') for j in range(5)],'espiga','plas')
# ---- camisa vaquera, poncho tejido con greca y flecos, guardapolvo largo
CM=top(AZ,z0=.04,manga=1.86,cuello=-.004,off=.006,arr=.6,dec=.5,sub=0,nom='camisa',puno=(A2,.0085,.022),ribc=(A2,.0075,.014));botonera(CM,(.50,.38,.26,.14),(0,),r=.0080,col=ME)
def ry(t,a,v):
    d=np.degrees(a)%360;u=t*13;i=np.clip(u.astype(int),0,12);P7=[RO,RO,CR,TU,TU,CR,RO,R2,OR,CR,TU,T2,CR];C=np.array([hx(P7[k]) for k in i]);tri=np.abs(((d/20)%1)-.5)*2
    g1=(i>=3)&(i<=4)&(((u-3)/2)<tri*1.0);C[g1]=hx(CR);g2=(i==10)&(((d/10)%1)<.5);C[g2]=hx(CR);g3=(i>=6)&(i<=7)&(np.abs((u-6)/2-.5)+np.abs(((d/20)%1)-.5)<.42);C[g3]=hx(OR);return C
def rec(a,t): sh=abs(bon('upperarm01.L')[0]);d=np.array([np.sin(a),-np.cos(a),0]);q=np.array([d[0]*.080,yn-.002+d[1]*.088,Z(1.17)-.010*np.cos(a)]);l=.40+.28*(np.abs(np.cos(a))**3);r=np.array([d[0]*(sh+.115-.03*l),cw0*.7+d[1]*(.205),Z(.90-l*.66)]);return q*(1-t)+r*t+np.array([0,0,(.070+.034*np.sin(a)**2)*np.sin(PI_*min(1,t*1.03))])+d*.008*np.sin(a*9)*t
panel('poncho','spine01',None,None,CR,(0,360),nc=12,seg=2,filas=27,nt=24,tabla=.003,rec=rec,pat=ry,c=4|2|32,k=13,kf=.35,g=5,r=.024,d=.84,forro=CS);PO=[o for o in OB if o['n']=='poncho'][0];VP=PO['V'].reshape(27,-1,3);bo=VP[-1];mP=len(bo);G_=[];rg=np.random.default_rng(1)
for j in range(0,mP): p=(bo[j]+bo[(j+1)%mP])/2;o=nor((p-[0,cw0,p[2]])*[1,1,0]);G_.append((*tubo([p+[0,0,.006],p+o*.006+[0,0,-.022],p+o*.004+[.004*np.sin(j*2),0,-.044*rg.uniform(.85,1.15)]],lambda t,q:.0058*(1-t*.25),m=5)[:2],[CR,RO,CR,TU][j%4]))
cosef('poncho',G_,'flecosP','tela');ribete([[np.sin(a)*.084,yn-.004-np.cos(a)*.092,Z(1.165)-.014*np.cos(a)] for a in np.linspace(0,2*PI_,26,endpoint=False)],.0150,RO,m=8,cier=True,nom='cuelloP',alto=.022,pat=lambda t,a,v:np.where((np.sin(t*2*PI_*15)>.35)[:,None],hx(OR),hx(RO)));q=np.array([0,yn-.112,Z(1.10)]);v,f=placa(q,estrella(.028,.48),.006);fijo([(v,f,ME),(*elip(q+[0,-.007,0],(.008,.005,.008),7,9),TU)],'spine01','estrellaS','metal')
falda(.16,.94,.13,lambda t,a,v:np.where((t>.93)[:,None],hx(C2),np.where((np.abs(np.abs(np.degrees((a+PI_)%(2*PI_)-PI_))-180)<3.4)[:,None]&(t>.35)[:,None],hx(C2),hx(CU))),ang=(52,308),off=.030,nc=9,seg=4,n='gab',filas=20,forro=C3,r=.040,nt=13,tabla=.004)
# ---- vaqueros, zahones de cuero con flecos y conchas, cinto con hebilla, lazo y funda con pelotas
pant(AZ,z1=.16,t1=1.6,off=.008,sim=None,arr=.9,nom='vaquero',dec=.5,sub=0)
zh=lambda Q,c:np.where(pz(c)<-.5,-1,np.minimum(1.62-pz(c),.02+np.minimum((np.abs(Q[:,0])-.052-.03*np.clip(1-pz(c)*2.2,0,1))*3,Z(.03)-Q[:,2]+.03)*2)*.1)
for ld in 'LR': pant(C3,z1=.06,t1=1.70,off=.024,ancho=(1.4,.7,.026),sim=None,arr=.8,nom='zahon'+ld,dec=.5,sub=0,lados=ld,mat='plas',gl=.10,campo=None) if 0 else None
ZA=funda2('p',.16,1.72,lambda Q,c:.024+.030*suave((pz(c)-.9)/.7),C3,nom='zahon',suav=4,sub=1,dec=.45,arr=.9,gl=.12,mat='plas',bajo=(C2,.0085,.016,'plas'),zonas=[(lambda Q,c:np.where(np.abs(Q[:,0])<.105,.02,-.02),CU)])
for s,q_ in(('L',1),('R',-1)):
    r=rama(s,'p');LL=[r(t)+[q_*np.interp(t,[.2,1,1.65],[.116,.092,.100]),.010,0] for t in np.linspace(.20,1.62,7)];hu=lambda t:{('upperleg01.' if t<1 else 'lowerleg01.')+s:1};Q=spl(LL,22);T_=np.linspace(.20,1.62,22)
    for parte,(i0,i1) in enumerate(((0,12),(12,22))):
        G_=[]
        for i in range(i0,i1): 
            for k_ in(-.008,.008): p=Q[i]+[0,k_,k_];G_.append((*tubo([p,p+[q_*.030,.006,-.018],p+[q_*.036,.010,-.060-.008*np.sin(i*2+k_*300)]],lambda t,q:np.sqrt(1/((np.cos(q)/.0022)**2+(np.sin(q)/(.0062*(1-t*.5)))**2)),up=(0,1,0),m=4)[:2],[C3,C2,C4][i%3]))
        fijo(G_,{('upperleg01.' if parte==0 else 'lowerleg01.')+s:1},'flecosZ','tela')
    for t in(.35,.68,1.22,1.48): p=r(t)+[q_*(np.interp(t,[.2,1,1.65],[.112,.090,.098])),-.016,0];R=giro(0,q_*90);fijo([(*torno(p,[(-.003,.0),(-.002,.0165),(.003,.0155),(.006,.008),(.007,0)],12,R),ME),(*elip(p+[q_*.006,0,0],(.004,.006,.006),6,8),TU)],hu(t),'conchaZ','metal')
cinto(.10,C2,off=.044,alto=.024,g=.008,heb=None,trab=C3);q=elipse(.10,.056)(0);fijo([(*elip(q+[0,-.006,0],(.046,.010,.033),10,20),ME),(*tubo([q+[np.cos(z)*.042,-.014,np.sin(z)*.029] for z in np.linspace(0,2*PI_,31)],.0042,up=(0,1,0),m=6,cap=False)[:2],OR)],'spine05','hebillaV','metal');v,f=placa(q+[0,-.018,0],estrella(.021,.46),.004);fijo([(v,f,OR)],'spine05','hebEst','metal')
q=elipse(.06,.095)(1.45);cadena('laz','pelvis',np.array([q+[0,0,.02],q+[.006,0,-.09],q+[.012,0,-.20]]),r=.03,g=6,k=9,kf=.6,d=.85,c=64);G_=[]
for j,(rr,dx) in enumerate(((.086,0),(.080,.012),(.090,.022),(.083,.034))): z0_=q+[.004+dx,.004*j,-.100];G_.append((*tubo([z0_+[.006*np.sin(t*3+j),np.cos(t)*rr*.72,np.sin(t)*rr*1.12] for t in np.linspace(0,2*PI_,33)],.0082,up=(1,0,0),m=6,cap=False)[:2],[C4,'#c08a54',C4,'#e0b47e'][j]))
G_.append((*tubo([q+[.018+np.cos(t)*.026,0,.004+np.sin(t)*.0]+np.array([0,np.sin(t)*.018,0]) for t in np.linspace(0,2*PI_,15)],.0075,up=(0,0,1),m=6,cap=False)[:2],C2));v,f,c=une(G_);mete('lazoV',v,f,c,'tela',None,wc=reparte('laz',v))
q=elipse(.05,.085)(-1.40);fijo([(*caja(q+[-.006,0,-.075],(.026,.040,.090),giro(0,6),.3),CU),(*caja(q+[-.020,0,-.045],(.018,.044,.014),giro(0,6),.3),C2),(*elip(q+[-.034,0,-.045],(.005,.010,.010),6,10),ME)]+[(*elip(q+[-.004-.002*i,.0,.026+.050*i],(.031,.031,.031),9,13),'#d8f03a') for i in range(1)]+[(*tubo([q+[-.004,0,.026]+np.array([np.cos(t)*.0315,np.sin(t)*.0315,.010*np.sin(2*t)]) for t in np.linspace(0,2*PI_,23)],.0024,m=4,cap=False)[:2],CR)],{'spine05':.5,'upperleg01.R':.5},'fundaP','plas')
# ---- guantes de montar con manopla bordada, botas camperas con pespuntes, espuelas que brillan
funda2('b',1.80,9,.0065,C2,nom='guanteR',suav=2,sub=0,dec=.6,mat='plas',gl=.2);funda2('b',1.52,1.88,lambda Q,c:.020+.030*suave((1.86-bz(c))/.34),C3,nom='manopla',suav=2,sub=0,dec=.8,mat='plas',gl=.16,alto_=(C2,.0075,.013,'plas'))
for s in 'LR':
    fn=rama(s,'b');p=fn(1.66)+[0,-.066,.004];v,f=placa(p,estrella(.017,.45),.004,giro(10));fijo([(v,f,ME)],{'lowerarm01.'+s:1},'estrellaG','metal')
funda2('p',1.55,2.0,.013,C2,nom='botaC',sub=0,dec=.8,gl=.22,mat='plas')
calza(C2,'#2a1810',punta=C3,talon=CU,vira=C4,cordon=None,cana=.050,alto=.022,ancho=1.0,afila=.75,puntera=.12,taco=.030,mat='plas',zonas=[(lambda v,y,z,x:.0035-np.abs(np.abs(v[:,0]-np.sign(v[:,0])*bon('foot.L')[0])-.022-.012*np.sin(v[:,1]*70)),OR)])
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];x0,y1,zb=q[:,0].mean(),q[:,1].max(),q[:,2].min();an=np.array([x0,y1,zb+.064]);L=[(*tubo([an+[np.sin(t)*.046,-.040+np.cos(t)*.062,0] for t in np.linspace(-2.0,2.0,19)],.0062,up=(0,0,1),m=6)[:2],ME),(*tubo([an+[0,.018,0],an+[0,.052,.004]],.0058,m=6)[:2],ME)];v,f=placa(np.zeros(3),estrella(.030,.42,8),.0035,giro(0,0,90));L+=[(v+an+[0,.062,.004],f,OR),(*elip(an+[0,.062,.004],(.008,.007,.007),6,9),ME)];fijo(L,{'foot.'+s:1},'espuela','metal')
def mk(k,po,**q): return None if k else [po([(-.255,.330),(-.235,.342),(-.180,.285),(-.200,.272)],'#c0523e',.8),po([(-.200,.340),(-.180,.330),(-.232,.275),(-.250,.285)],'#c0523e',.8)]
termina();caraw(ojo=('#1a5a3a','#3aa86e','#ccffc0'),ceja='#7a3a1c',cg=.021,ct=.07,labio='#b8483c',labio2='#dc7a6a',pecas=8,rubor=.36,bs='torcida',pest=1.0,marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'rita')
