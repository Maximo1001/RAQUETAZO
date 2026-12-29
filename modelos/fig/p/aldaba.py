cuerpo('aldaba',g='f',edad=.25,mus=.90,peso=.42,pier=.42,hom=.42,cint=.35,H=.280,piel='#8a5434',mano=.45)
cabeza(mand=1.10,menton=1.10,nariz=1.15,narizx=1.25,labio=1.15,ceno=.4,pomulo=.8)
PE,P2,P3='#d9d4e2','#b4acc4','#f6f2fb';AC,A2,A3,RO,R2,OR,ON,AZ,CU='#c9d2e6','#96a2c2','#5e6a90','#a31f3c','#6a1228','#e8b83a','#a8761e','#2a2c5c','#5a3424'
# ---- pelo trenzado en surcos hacia atras y trenza de guerra
casco(lo=.86,lat=.56,nuca=.30,vol=.040,surcos=16,col=PE,am=.012)
for a in(-52,-34,-17,0,17,34,52): trenza(f'cr{a}',[sobre(a*.9,.875,.055),sobre(a*.95,.965,.085),sobre(180-a*.55,.93,.095),sobre(180-a*.42,.74,.115)],.0125,PE if int(abs(a))%2==0 else P2,nud=11,gc=PE,goma=False) if 0 else gordo([sobre(a*.9,.870,.045),sobre(a*.95,.955,.085),sobre(180-a*.60,.955,.090),sobre(180-a*.45,.76,.105)],.019,.014,col=PE if int(abs(a))%2==0 else P2,pt=P3,g0=.3,g1=.6,n=12,punta=.9,pr=lambda t:1+.22*np.sin(t*62))
trenza('tr',[sobre(180,.66,.12),sobre(180,.42,.22),[.03,.17,.02],[.05,.18,-.14],[.05,.16,-.34]],.034,PE,nud=11,gc=OR);cab([(*torno(sobre(180,.60,.17),[(-.014,.040),(.0,.047),(.014,.042)],14,giro(-58)),OR)],'pasador','metal');[gordo([sobre(s*76,.56,.05),sobre(s*78,.44,.07),sobre(s*74,.32,.04)],.016,.008,col=PE,n=5) for s in(1,-1)]
for s in(1,-1): p=sobre(s*92,.30,.02);cab([(*torno(p+[s*.018,-.002,-.016],[(-.004,.0),(-.002,.009),(.002,.009),(.004,0)],10,giro(0,s*90)),OR),(*elip(p+[s*.018,-.002,-.034],(.006,.006,.010),6,8),'#e02a48')],'pend','metal')
# ---- gambeson acolchado (rombos), peto con aldabon y laminas del vientre
acol=lambda Q,c:.0030-np.minimum(np.abs(((Q[:,0]+Q[:,2])/.052)%1-.5),np.abs(((Q[:,0]-Q[:,2])/.052)%1-.5))*.052
PC=lambda Q,c:np.where(bw(c)>.40,-1,np.minimum(Q[:,2]-Z(.46),.03-(Q[:,2]-bon('neck01')[2])))
GA=top(AZ,z0=.0,manga=1.78,cuello=.012,off=.012,nom='gambeson',arr=.7,zonas=[(acol,'#3c3f7a')],dec=.6,sub=0,ribc=(OR,.006,.010,'metal'),oculta=[lambda Q,c:np.where(bw(c)>.2,-1,np.minimum(Q[:,2]-Z(.55),Z(.92)-Q[:,2]))])
CZ=coraza(AC,z0=.44,z1=-.030,off=.034,filo_=(OR,.0085,.0085),quilla=.014,forma=lambda Q,c:.010*np.exp(-((c['z']-.78)/.16)**2)*(Q[:,1]<cw0))
for q in(1,-1): costura(CZ,[frente(z,q*(.055+.050*max(0,min(1,(z-.55)/.4))),.05) for z in(.90,.80,.70,.62,.54,.48)],.0042,OR,alto=.0065,mat='metal',nom='nervio',n=20)
for i,z_ in enumerate((.34,.24,.14)): L_=prenda(f'lama{i}',lambda Q,c,z_=z_:np.where(bw(c)>.4,-1,np.minimum(Q[:,2]-Z(z_-.012)-.018*np.clip(np.abs(Q[:,0])/.13,0,1),Z(z_+.130)-Q[:,2])),lambda Q,c,z_=z_:.022+.012*np.clip((z_+.13-c['z'])/.14,0,1),AC if i%2 else A2,suav=6,sub=0,mat='metal',borde=.012,tapa=False,dec=.5);[filo(L_,l,.0050,OR,nom='fl',mat='metal') for l in L_.lz if L_.V[l][:,2].mean()<Z(z_+.05)]
p,n_,_=sobre_prenda(CZ,frente(.74,0,.03));p=p+[0,-.006,0];cose(CZ,[(*torno(p,[(-.008,.046),(.004,.050),(.012,.040),(.014,0)],20,giro(90)),OR)]+[(*elip(p+[np.sin(a)*.041,-.008,np.cos(a)*.041],.0055,5,7),ON) for a in np.linspace(0,2*PI_,9)[:-1]]+[(*elip(p+[0,-.016,.006],(.020,.014,.020),8,12),ON),(*elip(p+[-.008,-.030,.010],(.0035,.003,.004),5,6),AZ),(*elip(p+[.008,-.030,.010],(.0035,.003,.004),5,6),AZ),(*elip(p+[0,-.030,-.002],(.0065,.007,.005),6,8),OR)]+[(*tubo([p+[np.sin(a)*.028,-.030-.004*np.cos(a),-.022-.026*np.cos(a)] for a in np.linspace(0,2*PI_,19)],.0062,up=(0,-1,0),m=7,cap=False)[:2],OR)],nom='aldabon',mat='metal',ref=p)
# ---- hombros, brazos y piernas de acero
hombr2(AC,OR,r=.098,n=3,col2=A2,rem=ON,dz=.020);placasB(AC,(OR,.0052,.007,'metal'),tr=((.50,.88),(1.14,1.80)),off=.019);guante('#4a4468',1.78,off=.007)
for s in 'LR':
    k=nor(bon('finger3-1.'+s)-bon('wrist.'+s));dorso(AC,(.007,.032,.030),mat='metal',lados_=s,fuera=.020)
pant(AZ,z1=.12,t1=1.98,off=.009,sim=None,dec=.35,sub=0,zonas=[(acol,'#3c3f7a')]);placasB(AC,(OR,.0055,.008,'metal'),tr=((.46,.86),(1.14,1.90)),off=.020,k='p',cop=.062)
calza(AC,A3,punta=A2,vira=OR,cordon=None,cana=.030,alto=.024,ancho=1.02,puntera=.018,afila=.55,dientes=0,mat='metal',zonas=[(lambda v,y,z,x:np.maximum(.0022-np.abs(y-.34)*.2,.0022-np.abs(y-.46)*.2),A3)])
# ---- tabardo, escarcelas, capa y cinturon con llaves de la ciudad
hj=lambda t,a,v:np.where((t>.90)[:,None],hx(OR),np.where((np.abs(np.degrees(a))>32)[:,None],hx(R2),np.where(((np.abs(np.abs(np.degrees(a))-26)<2.6)|(np.abs(np.degrees(a))/13+np.abs(t-.50)/.17<1)&(np.abs(np.degrees(a))/7+np.abs(t-.50)/.09>1))[:,None],hx(OR),hx(RO))));falda(.10,.52,.07,hj,ang=(-42,42),off=.034,nc=5,seg=3,n='tab',filas=26,nt=8,r=.045,forro=R2);falda(.10,.50,.07,lambda t,a,v:np.where((t>.90)[:,None],hx(OR),hx(RO)),ang=(126,234),off=.034,nc=4,seg=3,n='tab2',filas=12,forro=R2)
for q in(1,-1):
    for j,(l_,o_) in enumerate(((.27,.040),(.18,.050))): falda(.10,l_,.06,lambda t,a,v:np.where((t>.86)[:,None],hx(OR),np.where((np.sin(t*24)>.75)[:,None],hx(A3),hx(AC))),ang=(q*46,q*120),off=o_,nc=3,seg=1,n=f'esc{j}'+('a' if q>0 else 'b'),mat='metal',filas=10)
capa(1.02,RO,nc=8,seg=5,vuelo=.14,dient=.018,filas=22,forro=R2,off=.050,pat=lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((np.abs(t-.86)<.018)[:,None],hx(OR),hx(RO))));fijo([(*torno([s*.125,bon('neck01')[1]-.052,Z(1.10)],[(-.006,.024),(.006,.026),(.011,.018),(.012,0)],14,giro(62,0,s*28)),OR) for s in(1,-1)],'spine01','fibula','metal')
cinto(.12,CU,off=.044,alto=.020,heb='placa',heb_col=OR,tach=ON);q=elipse(.06,.080)(-1.1);v,f,_,_=tubo([q+[np.sin(a)*.004,np.cos(a)*.026,np.sin(a)*.026] for a in np.linspace(0,2*PI_,15)],.0036,up=(1,0,0),m=5,cap=False);fijo([(v,f,A3)]+[x for i,(dy,l) in enumerate(((-.014,.085),(.004,.100),(.020,.075))) for x in((*tubo([q+[0,dy,-.020],q+[-.004,dy*1.5,-.020-l]],.0042,m=6)[:2],OR if i%2 else ON),(*caja(q+[-.004,dy*1.5+.008,-.014-l],(.003,.009,.004)),OR if i%2 else ON),(*caja(q+[-.004,dy*1.5+.007,-.000-l],(.003,.007,.004)),OR if i%2 else ON))],'spine05','llaves','metal')
termina();caraw(ojo=('#5a3a10','#c88a2a','#ffe9a0'),ceja='#c8c2d4',cg=.019,ct=.055,eh=.068,R=.064,labio='#8a3a40',labio2='#b05a58',arrugas=1,rubor=.12,pest=.7,bs='seria',marcas=lambda k,tr,**q:(tr([(-.240,.37),(-.19,.27),(-.17,.19)],.010,'#5a2c20'),tr([(-.225,.30),(-.185,.32)],.006,'#5a2c20')) if k else None)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'aldaba')
