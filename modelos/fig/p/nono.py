cuerpo('nono',g='m',mus=.45,peso=.92,pier=-1,hom=.0,cint=-.8,H=.366,piel='#5a4866',piel2='#8a7494',mano=1,baj=.045)
FU,F2,F3,PI,PC,CR,AZ,A2,A3,CU,CO,C3,AM,AO,ME,M2,RO,R2,VE,V2,OR='#5e4b6c','#423350','#8c7698','#f09aa0','#ffc4c0','#f6efe2','#2f58ac','#1f3c7c','#6c96e4','#7e4e2e','#4c2c1a','#b07a48','#f4bc2c','#c8881a','#ccd2e4','#7e86a2','#d83c34','#96222a','#3f7450','#2a5238','#e8b440'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.32)
# ---- cabeza de topo: craneo ancho, mofletes, hocico largo respingon con trompa rosada
e=Esc(.0055);e.elip(E3(0,.030,.150),E3(.120,.118,.112),FU,k=.03).elip(E3(0,-.010,.085),E3(.104,.096,.070),F3,k=.05)
for s in(1,-1): e.elip(E3(s*.072,-.062,.095),E3(.050,.050,.044),F3,k=.035).elip(E3(s*.108,.030,.205),E3(.022,.014,.026),F2,k=.016);e.elip(E3(s*.112,.018,.206),E3(.012,.010,.016),PI,k=.006).resta()
e.cap([E3(0,-.075,.125),E3(0,-.130,.124),E3(0,-.180,.136),E3(0,-.212,.150)],[.056*H_,.044*H_,.032*H_,.024*H_],F3,k=.040,n=10)
V,Tq,N,C=esc_cab(e,4200,'craneo','pelo',filo_=.018)
t_=Esc(.0048);t_.elip(E3(0,-.222,.156),E3(.026,.022,.023),PI,k=.01)
for q in range(8): a=q*PI_/4+.2;t_.cap([E3(np.cos(a)*.012,-.232,.156+np.sin(a)*.011),E3(np.cos(a)*.030,-.238,.156+np.sin(a)*.028)],[.0085*H_,.0052*H_],PC,k=.006,n=4)
for s in(1,-1): t_.elip(E3(s*.0085,-.246,.158),E3(.0048,.006,.0058),R2,k=.002).resta()
esc_cab(t_,1500,'trompa','piel',filo_=.006)
b_=Esc(.0052);b_.cap([E3(0,-.045,.070),E3(0,-.105,.074),E3(0,-.158,.090)],[.050*H_,.036*H_,.020*H_],F3,k=.02,plano=((0,0,1),.62));esc_cab(b_,900,'mandibula','pelo','man');bo=Esc(.006);bo.cap([E3(0,-.07,.092),E3(0,-.13,.098),E3(0,-.165,.108)],[.034*H_,.026*H_,.014*H_],'#6a1e30',plano=((0,0,1),.45));esc_cab(bo,360,'boca','piel','man')
gestos(man=E3(0,-.010,.095),par=E3(0,-.100,.165));cab([(*caja(E3(s*.0105,-.176,.092),(.0092*H_,.0045*H_,.0195*H_),giro(-10,0,0)),'#fffbe8') for s in(1,-1)],'paletas','brillo')
for s in(1,-1): ojazo(E3(s*.054,-.092,.176),.0380*H_,(s*.10,-1,.05),lad=s,iris='#14404a',iris2='#5ad0e0',tam=.70,parp=F2,parp2=FU,sube=.70,baja=.20,ceja=3)
cab([(*tubo([E3(s*.034,-.185,.128+.008*i),E3(s*.080,-.205,.126+.020*i),E3(s*.128,-.190,.112+.032*i)],lambda t,q:.0026*(1-t*.7),m=4)[:2],CR) for s in(1,-1) for i in(-1,0,1)],'bigotes','plas')
dO=lambda q:np.min([np.linalg.norm(q-E3(s*.052,-.105,.168),axis=1) for s in(1,-1)],0)
pelusa(V,N,hw(V),lambda q:((dO(q)>.040*H_)&(q[:,1]>-.165*H_)&(q[:,2]<.225*H_)&(np.linalg.norm(np.abs(q)-E3(.110,.022,.206),axis=1)>.030)).astype(float),lambda q:.030,lambda q:C*(1+.10*ruido3(q,30)[:,None]),lambda q:np.stack([q[:,0]*4,.7+0*q[:,0],-.7+0*q[:,0]],1),n=430,nom='pelajeC',cab=True)
for s in(1,-1): P_=[gordo([E3(s*.098,-.030,.098-.018*j),E3(s*(.128+.006*j),-.020,.080-.022*j),E3(s*(.150+.004*j),.004,.052-.026*j)],.020,.012,col=[F3,FU,F2][j],pt=F2 if j<2 else FU,n=7,punta=.10,ref=E3(0,0,.1)) for j in range(3)]
# ---- gafas de culo de vaso atadas con cinta
AC=[];LE=[]
for s in(1,-1):
    d=nor([s*.34,-1,.05]);c=E3(s*.053,-.092,.168)+d*.026;R=alinea([0,0,1],d);AC.append((*torno(c,[(-.010,.040),(-.002,.0445),(.010,.0445),(.013,.040),(.008,.0365),(-.006,.0365)],22,R,cap=False),OR));AC+=[(*elip(c+R@np.array([np.cos(q)*.043,np.sin(q)*.043,.004]),.0040,4,6),AO) for q in np.arange(6)*PI_/3];LE.append((*tubo([c+R@np.array(x) for x in((-.022,.012,.004),(-.012,.022,.005),(.002,.026,.004))],.0026,m=4)[:2],'#ffffff'));Lk=spl([c+[s*.038,.010,0],E3(s*.128,-.02,.176),E3(s*.140,.050,.170),E3(s*.080,.140,.160),E3(0,.158,.156)],14);AC.append((*tubo(Lk,lambda t,q:np.sqrt(1/((np.cos(q)/.004)**2+(np.sin(q)/.010)**2)),up=lambda q:(q-E3(0,.03,.16))*[1,1,0],m=6)[:2],CO))
AC.append((*tubo([E3(-.020,-.128,.176),E3(0,-.134,.184),E3(.020,-.128,.176)],.0062,m=7)[:2],OR));cab(AC,'gafas','metal');cab(LE,'reflejos','luz')
# ---- casco de minero: copa con nervios, ala, foco, cable y barboquejo
hc=E3(0,.030,.212);Rh=giro(-9,4,0);T_=lambda v:hc+np.asarray(v)@Rh.T;r0=.132*H_
v,f=torno([0,0,0],[(-.004,r0),(.022,r0*1.01),(.052,r0*.95),(.080,r0*.78),(.100,r0*.50),(.108,r0*.22),(.110,0)],30);AC=[(T_(v*[1,1.06,1]),f,AM)];m_=36;a=np.linspace(0,2*PI_,m_,endpoint=False);al=lambda k,dz:np.stack([np.sin(a)*(r0+.030*k),-np.cos(a)*(r0*1.06+(.030+.032*(np.cos(a)>0)*np.cos(a)**2)*k),dz-.010*k+0*a],1);A_=[al(0,0),al(.5,.002),al(1,0),al(1,-.008),al(.5,-.008),al(0,-.010)];AC.append((T_(np.concatenate(A_)),[(i*m_+j,i*m_+(j+1)%m_,(i+1)*m_+(j+1)%m_,(i+1)*m_+j) for i in range(5) for j in range(m_)],AM))
pf=np.array([[r0*1.0,.020],[r0*.97,.052],[r0*.80,.082],[r0*.50,.104],[0,.114]]);
for q in(0,):
    L=np.array([[0,-y*1.06,z] for y,z in pf]+[[0,y*1.06,z] for y,z in pf[::-1][1:]]);AC.append((*tubo(T_(spl(L,22)),lambda t,qq:np.sqrt(1/((np.cos(qq)/.007)**2+(np.sin(qq)/.014)**2)),up=lambda p:p-hc,m=7)[:2],AO))
for s in(1,-1): L=np.array([[s*.060,-y*.98,z-.006] for y,z in pf[:-1]*[.93,1]]+[[s*.060,y*.98,z-.006] for y,z in (pf[:-1]*[.93,1])[::-1]]);AC.append((*tubo(T_(spl(L,18)),.0052,up=lambda p:p-hc,m=6)[:2],AO))
AC.append((*tubo(T_(np.concatenate([al(1,-.004),al(1,-.004)[:1]])),.0058,up=(0,0,1),m=6,cap=False)[:2],AO));cab(AC,'cascoM','plas')
d=nor(Rh@np.array([0,-1,.16]));c=T_([0,-r0*1.04,.036]);R=alinea([0,0,1],d);AC=[(*torno(c,[(-.010,.026),(.004,.030),(.026,.038),(.032,.039),(.034,.034),(.028,.031)],20,R,cap=False),ME),(*torno(c,[(-.012,.020),(-.004,.034),(.000,.034)],16,R),M2)]+[(*elip(c+R@np.array([np.cos(q)*.0365,np.sin(q)*.0365,.030]),.0042,5,6),OR) for q in np.arange(6)*PI_/3]+[(*tubo([T_([0,-r0*.80,.080]),T_([.018,-.03,.128]),T_([.030,.05,.118]),T_([.020,.125,.050])],.0052,m=6)[:2],F2),(*caja(T_([.020,r0*1.06,.030]),(.026,.014,.020),Rh),M2)];cab(AC,'foco','metal');cab([(*torno(c,[(.024,.0315),(.031,.026),(.034,.0)],18,R),'#fff6b8')],'luzF','luz')
Lk=spl([T_([s_*r0*1.0,-.02,.0]) if k==0 else p for k,(s_,p) in enumerate(((1,None),(1,E3(.122,-.030,.080)),(1,E3(.060,-.055,.016)),(1,E3(0,-.062,.004)),(1,E3(-.060,-.055,.016)),(1,E3(-.122,-.030,.080)),(1,T_([-r0*1.0,-.02,.0]))))],26);cab([(*tubo(Lk,lambda t,q:np.sqrt(1/((np.cos(q)/.004)**2+(np.sin(q)/.009)**2)),up=lambda q:q-E3(0,.03,.12),m=6)[:2],CO)],'barboquejo','plas')
# ---- cuerpo de peluche: brazos y cuello con pelo
Vc,Tc,Nc,wc_=cuerpo_t(1);cc_=coord(Vc,wc_);bt=np.where(cc_['bLw']>cc_['bRw'],cc_['bL'],cc_['bR']);bajaD=np.tile([0,0,-1.],(len(Vc),1))
for s in 'LR': r=rama(s,'b');w_=cc_['b'+s+'w']>.4;bajaD[w_]=nor(r(2)-r(0))
pelusa(Vc,Nc,wc_,lambda q:(((cc_['bLw']+cc_['bRw']>.5)&(bt>.62)&(bt<1.86))|((cc_['bLw']+cc_['bRw']<.3)&(Vc[:,2]>Z(1.12)))).astype(float),lambda q:.032,lambda q:mix(np.tile(hx(FU),(len(q),1)),hx(F3)[None],.6*suave((ruido3(q,24)+.1)/.5)),lambda q:bajaD,n=520,nom='pelajeB')
# ---- camiseta con mangas dobladas, panuelo de lunares
pch=lambda Q,c:np.where((Q[:,1]<cw0+.03)&(bw(c)<.35),np.minimum(np.minimum(Q[:,2]-Z(.34),Z(.92)-Q[:,2]),.118-np.abs(Q[:,0])+.35*np.clip(Z(.62)-Q[:,2],0,1)),-1)
CM=top(CR,z0=.36,manga=.62,cuello=-.004,off=.014,sim=dict(frames=18,sobra=.04,rig=10),nom='camiseta',dec=.40,infla=((.4,.25,.012),),zonas=[(lambda Q,c:np.where(bw(c)>.35,-1,.0095-np.abs((Q[:,2]/.052)%1-.5)*.052),'#d8ccb4')],oculta=[pch]);aro('b',.58,.022,.014,'#e2d6c0',alto=.024)
ribete([[np.sin(a)*.112,bon('neck01')[1]-.004-np.cos(a)*.114,Z(1.135)+.008*np.sin(a*3)-.018*np.cos(a)] for a in np.linspace(0,2*PI_,28,endpoint=False)],.030,RO,m=9,cier=True,nom='panuelo',alto=.036,pat=lambda t,a,v:np.where((np.hypot((t*22)%1-.5,((a/1.05)%1)-.5)<.24)[:,None],hx(CR),hx(RO)))
q=np.array([.0,bon('neck01')[1]-.150,Z(1.075)]);fijo([(*elip(q,(.024,.020,.022),7,10),R2)],'spine01','nudo','tela')
for i,(dx,l_) in enumerate(((.042,.10),(-.040,.085))): cinta(f'pico{i}','spine01',[q,q+[dx*.6,-.018,-l_*.45],q+[dx,-.014,-l_]],lambda t:.012+.024*np.sin(PI_*np.clip(t*.8+.05,0,1)),RO,th=.30,g=5,k=7,c=2,d=.9,up=(0,-1,.2),seg=2,nn=8,pt=CR)
# ---- peto de trabajo de una pieza: pechera, tirantes con hebilla, bolsillos, costuras y remiendo
PN=pant(AZ,z1=.42,t1=1.30,off=.022,ancho=(.7,.6,.014),sim=dict(frames=16,sobra=.035,rig=12,grav=.5),dec=.36,forro=A2);aro('p',1.26,.026,.020,A3,alto=.032);aro('p',1.32,.020,.010,AZ,alto=.012)
PT=prenda('pechera',pch,.034,AZ,suav=14,dec=.5,sub=0,borde=.013,forro=A2,pliegues=arruga(.6));[filo(PT,l_,.0052,A3,alto=.0085,nom='ribP') for l_ in PT.lz];bolsillo(PT,0,.62,.062,.046,'#3a68c0',A3,solapa=A2,boton_=OR);p,n_,_=sobre_prenda(PT,frente(.70,.030,.03));cose(PT,[(*tubo([p+n_*.014,p+n_*.016+[0,0,.052]],.0062,m=6)[:2],AM),(*tubo([p+n_*.016+[0,0,.052],p+n_*.016+[0,0,.066]],lambda t,q:.0062*(1-t)+.0006,m=6)[:2],CR),(*tubo([p+n_*.014+[-.022,0,0],p+n_*.016+[-.026,0,.044]],.0055,m=6)[:2],ME)],nom='lapices',mat='plas',ref=p)
for s in(1,-1):
    ribete([frente(.90,s*.094,.040),frente(1.0,s*.112,.034),[s*.120,bon('neck01')[1]-.01,Z(1.135)],espalda(1.0,s*.090,.024),espalda(.70,s*.02,.024),espalda(.42,-s*.07,.030)],.0065,AZ,alto=.020,up=lambda q:(q-[0,cw0,0])*[.2,1,0]+[0,1e-3,.35],n=26,nom='tir');p=frente(.90,s*.094,.052);fijo([(*tubo([p+[np.sin(q)*.018,-.002,np.cos(q)*.016] for q in np.linspace(0,2*PI_,13)],.0042,up=(0,-1,0),m=5,cap=False)[:2],OR),(*elip(p+[0,-.004,-.018],(.011,.007,.011),6,9),OR)],'spine01','hebT','metal')
parche(PN,lambda Q,c:np.where((Q[:,1]<bon('lowerleg01.L')[1])&(c['pLw']>.4),.046-np.maximum(np.abs(Q[:,0]-rama('L','p')(.98)[0]),np.abs(Q[:,2]-rama('L','p')(.98)[2])),-1),.008,CR,canto=RO,nom='remiendo')
cinto(.36,CU,off=.050,alto=.022,heb='caja',heb_col=OR,tach=OR)
# martillo y farol al cinto
q=elipse(.30,.085)(-1.15);fijo([(*tubo([q+[0,0,.03],q+[0,-.004,-.120]],.0095,m=7)[:2],C3),(*caja(q+[0,0,.040],(.032,.013,.014)),ME),(*tubo([q+[-.014,-.012,.010],q+[.014,-.012,.010]],.007,m=6)[:2],CO)],'spine05','martillo','metal')
q=elipse(.26,.095)(1.20);fijo([(*torno(q+[0,0,-.060],[(-.006,.026),(.004,.030),(.010,.024)],14),M2),(*torno(q+[0,0,.006],[(-.006,.024),(.006,.030),(.020,.012),(.028,.0)],14),M2),(*tubo([q+[np.sin(b)*.020,0,.026+np.cos(b)*.018] for b in np.linspace(-1.7,1.7,11)],.0032,m=5)[:2],OR)]+[(*tubo([q+[np.cos(b)*.025,np.sin(b)*.025,-.052],q+[np.cos(b)*.025,np.sin(b)*.025,.002]],.0030,m=5)[:2],OR) for b in np.arange(4)*PI_/2+.4],'spine05','farol','metal');fijo([(*elip(q+[0,0,-.026],(.017,.017,.026),8,10),'#ffd860')],'spine05','llama','luz')
# ---- manoplas rosadas de cavar, enormes, con unas
gu=funda2('b',1.80,3.0,lambda Q,c:.006+.012*np.clip((bz(c)-1.95)/.4,0,1),PI,nom='palaM',suav=4,dec=.6,zonas=[(lambda Q,c:np.minimum(bz(c)-1.80,1.90-bz(c))*.25,FU)]) if 0 else guante(PI,1.86,off=.012);garras('#fff4dc',.050);aro('b',1.80,.012,.013,CU,alto=.024,mat='plas');[fijo([(*elip(rama(s,'b')(1.80)+[0,-.060,.0],(.010,.006,.010),6,8),OR)],{'lowerarm01.'+s:1},'hebM','metal') for s in 'LR']
# ---- mochila de expedicion: cuerpo, tapa, bolsillos, petate, mapa, pico y cazo
b=espalda(.60,0,.110);BX=lambda d,m,c,R=None,rd=.2:(*caja(b+np.array(d,float),m,R,rd),c);L=[BX((0,0,-.01),(.120,.066,.140),VE),BX((0,.002,.122),(.128,.074,.034),V2),BX((0,.070,-.050),(.070,.022,.052),'#568a66'),BX((0,.078,-.006),(.074,.018,.016),V2)]+[BX((s*.126,0,-.055),(.018,.044,.048),'#568a66') for s in(1,-1)]+[BX((s*.056,.076,.060),(.0085,.004,.072),CU) for s in(1,-1)]+[(*tubo([b+[-.140,.0,.190],b+[.140,.0,.190]],.040,m=14)[:2],'#d8a868'),(*tubo([b+[-.142,0,.190],b+[-.1405,0,.190]],.028,m=12)[:2],C3),(*tubo([b+[.1405,0,.190],b+[.142,0,.190]],.028,m=12)[:2],C3)]+[(*tubo([b+[s*.070+x,0,.190] for x in(-.008,.008)],.0425,m=14)[:2],RO) for s in(1,-1)]+[(*tubo([b+[-.152,.010,-.06],b+[-.158,.0,.200]],.016,m=9)[:2],CR),(*tubo([b+[-.156,.002,.05],b+[-.157,.0,.07]],.0175,m=9)[:2],RO)]
fijo(L,'spine02','mochila','tela');L=[(*caja(b+[s*.056,.082,.030],(.013,.004,.011)),OR) for s in(1,-1)]
p0,p1=b+[.172,.02,-.22],b+[.166,.0,.285];L+=[(*tubo([p1+[0,-.115,-.035],p1+[0,-.055,.004],p1+[0,.0,.012],p1+[0,.055,.004],p1+[0,.125,-.050]],lambda t,q:(.017*np.sin(PI_*np.clip(t*.92+.04,0,1))**.6+.0015),up=(1,0,0),m=7)[:2],ME),(*torno(p1,[(-.022,.017),(.022,.017)],10),M2)];v,f,t,a=tubo([b+[-.090,.100,-.120]+np.array([0,0,0]),b+[-.090,.104,-.085]],lambda t,q:.034,m=14);L+=[(v,f,ME),(*tubo([b+[-.090,.102,-.080],b+[-.088,.102,.030]],.0048,m=6)[:2],M2)]
fijo(L,'spine02','metalesM','metal');fijo([(*tubo([p0,p1],.0125,m=8)[:2],C3)],'spine02','mangoPico','plas')
for s in(1,-1): ribete([espalda(1.0,s*.100,.030),[s*.150,bon('neck01')[1]+.0,Z(1.10)],frente(1.0,s*.150,.036),frente(.80,s*.165,.036),frente(.56,s*.190,.030),elipse(.42,.03)(s*2.0)],.0062,CU,alto=.017,up=lambda q:(q-[0,cw0,0])*[.6,1,0]+[0,1e-3,.3],n=24,nom='correaM',mat='plas')
# ---- rabito y botas de faena
cola([[0,.03,-.05],[0,.09,-.06],[.02,.15,-.03],[.03,.19,.02]],.020,PI,k=9)
calza('#8a5834',CO,punta=ME,talon='#6a4026',lengua=C3,vira=CO,cordon=AM,cana=.080,alto=.036,ancho=1.20,ojal=OR)
termina();caraw(ojo=('#1a1420','#4a3a5a','#c8b0e0'),piel=FU,sinojos=1,sinceja=1,sinboca=1,sinnariz=1,rubor=0,pest=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'nono')
