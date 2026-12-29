cuerpo('capitan',g='m',mus=1,peso=.42,pier=.40,hom=1.0,cint=.75,H=.268,piel='#f0be94',piel2='#b8805a',mano=.7)
cabeza(mand=1.26,menton=1.26,nariz=1.05,labio=.9,ceno=.4,pomulo=.7)
PE,P2,P3,AZ,A2,A3,NA,N2,N3,AM,AK,BL,B2,OR,ON,NE,RO,ME='#4a2c1c','#2c1810','#8a5a38','#7a3ac8','#4c1f8c','#b07af4','#ff8a24','#c8581a','#ffb45c','#f4e83a','#b8b020','#fffaf0','#d8d4e8','#f2c044','#a87828','#1c1a34','#e43a34','#b8c0d6'
yn=bon('neck01')[1]
# ---- tupé de campeon: ola engominada con caracolillo, patillas en punta y laterales marcados
casco(lo=.83,lat=.48,nuca=.24,vol=.040,surcos=24,col=PE,peina=1.)
for i,(x,l_,w_,c_) in enumerate(((-.056,.085,.036,P2),(-.034,.110,.040,PE),(-.010,.130,.042,PE),(.014,.140,.042,'#5c3a26'),(.038,.128,.040,PE),(.060,.100,.036,P2))):
    b=np.array([x,-.092,.232]);gordo([b+[0,.030,-.010],b+[0,-.022,.026],b+[.006,-.036,.064],b+[.018,-.006,.090],b+[.026,.050,.086],b+[.024,.100,.062]],w_*1.15,.024,col=c_,pt=P3,g0=.35,g1=.8,n=14,punta=.40)
gordo([sobre(-6,.88,.10),sobre(-10,.80,.20),sobre(-13,.71,.215),sobre(-7,.645,.19),sobre(1,.655,.185),sobre(0,.70,.20),sobre(-6,.70,.215)],.017,.013,col=PE,pt=P3,n=18,punta=.25)
for s in(1,-1):
    for j,(u0_,u1_) in enumerate(((.78,.66),(.66,.52))): gordo([sobre(s*58,u0_,.05),sobre(s*84,u0_-.04,.08),sobre(s*112,u1_,.07),sobre(s*136,u1_-.04,.04)],.040,.014,col=PE if j else P2,pt=P3,n=10,punta=.25)
    gordo([sobre(s*78,.54,.04),sobre(s*76,.38,.05),sobre(s*66,.25,.035)],.034,.011,col=P2,pt=PE,n=8,punta=.08)
# antifaz moldeado naranja con aletas y filo amarillo
def msk(s):
    a=np.linspace(0,1,15);xi=np.interp(a,[0,.22,.5,.8,1],[.0,.08,.20,.31,.40]);ut=np.interp(a,[0,.22,.5,.8,1],[.470,.505,.525,.540,.600]);ub=np.interp(a,[0,.12,.32,.6,.85,1],[.345,.305,.285,.300,.400,.560]);rows=[ub+(ut-ub)*k for k in np.linspace(0,1,7)];V=[];
    for r in rows:
        for x,u in zip(xi,r): V.append(en(s*x,u,.010+.012*(x>.33)*(x-.33)/.07))
    V=np.array(V);F=[(i*15+j,i*15+j+1,(i+1)*15+j+1,(i+1)*15+j) for i in range(6) for j in range(14)];ex,eu=.168,.408;ke=[f for f in F if not all(((abs(np.tile(xi,7)[i])-ex)/.098)**2+((np.concatenate(rows)[i]-eu)/.083)**2<1 for i in f)];n0=normales(V,ke);ke=ke if n0[:,1].mean()<0 else [f[::-1] for f in ke];return V,ke,xi,ut,ub
L=[]
for s in(1,-1):
    V_,F_,xi,ut,ub=msk(s);L.append((V_,F_,NA));L+=[(*tubo([en(s*x,u,.013+.012*(x>.33)*(x-.33)/.07) for x,u in zip(xi,q)],.0036,m=5)[:2],AM) for q in(ut,ub)];tt=np.linspace(0,2*PI_,31);L.append((*tubo([en(s*(.168+.094*np.cos(t)),.408+.079*np.sin(t),.012) for t in tt],.0036,m=5,cap=False)[:2],N2));p=en(s*.40,.58,.022);L.append((*tubo([en(s*.35,.50,.012),p,p+[s*.034,.020,.034],p+[s*.056,.050,.070]],lambda t,q:np.sqrt(1/((np.cos(q)/(.0045))**2+(np.sin(q)/(.030*(1-t)**.8+.0008))**2)),up=(s*.8,-.5,0),m=8)[:2],NA))
cab(L,'antifaz','plas')
# ---- mono azul con musculos marcados, cuello alto, emblema de pelota-relampago, costados oscuros y costuras
pz_=lambda x:.655+.085*np.clip(np.abs(x)/.13,0,1)**2.4;frt=lambda Q,c:(Q[:,1]<cw0+.03)&(bw(c)<.45);li=lambda g,w:(lambda Q,c:np.where(frt(Q,c),w-np.abs(g(Q,c)),-1))
def of(Q,c):
    x=np.abs(Q[:,0]);z=c['z'];f=np.clip((cw0+.03-Q[:,1])/.06,0,1)*(bw(c)<.45);p=.024*np.exp(-(((x-.074)/.064)**2+((z-.80)/.120)**2)**1.6);q=0
    for zz in(.22,.34,.455): q=q+.0105*np.exp(-(((x-.034)/.027)**2+((z-zz)/.048)**2)**1.8)
    b=bz(c)*(bw(c)>.4);return .007+f*(p+q)+.018*np.exp(-((b-.18)/.20)**2)*(b>.01)+.014*np.exp(-((b-.62)/.18)**2)*(b>.01)
MO_=prenda('mono',lambda Q,c:np.minimum(np.minimum(c_bajo(Q,c,.0),c_manga(c,1.7)),c_cuello(Q,-.040)),of,AZ,suav=3,sub=1,dec=.55,gl=.20,zonas=[(lambda Q,c:np.where(bw(c)>.4,-1,np.abs(Q[:,0])-.128-.030*np.clip((c['z']-.45)/.4,-.3,1)),A2),(li(lambda Q,c:np.where((c['z']>.56)&(c['z']<.92),Q[:,0],1),.0026),A2),(li(lambda Q,c:np.where(np.abs(Q[:,0])<.150,(c['z']-pz_(Q[:,0]))*.42,1),.0042),A2),(li(lambda Q,c:np.where((c['z']>.14)&(c['z']<.56),Q[:,0],1),.0024),A2)]+[(li(lambda Q,c,zz=zz:np.where(np.abs(Q[:,0])<.066,(c['z']-zz-.05*np.abs(Q[:,0])/.07)*.42,1),.0024),A2) for zz in(.28,.398,.510)]);[filo(MO_,l_,.0065,NA,alto=.013,nom='ribM') for l_ in MO_.lz[:1]] if 0 else None
ribete([[np.sin(a)*.082,yn-.004-np.cos(a)*.088,Z(1.13)-.022*np.cos(a)] for a in np.linspace(0,2*PI_,30,endpoint=False)],.0110,NA,m=8,cier=True,nom='cuelloC',alto=.020)
emblema(MO_,.795,0,[(np.sin(a)*.070,np.cos(a)*.062) for a in np.arange(28)*2*PI_/28],NA,mat='brillo',nom='emb0',canto=AM,alza=.007,g=.006);emblema(MO_,.795,0,[(np.sin(a)*.052,np.cos(a)*.046) for a in np.arange(24)*2*PI_/24],AM,mat='brillo',nom='emb1',alza=.014,g=.006)
p,n_,_=sobre_prenda(MO_,frente(.795,0,.03));cg=np.array(p)+[0,-.022,0]
fijo([(*tubo([cg+[s*(.046-.030*np.cos(t)),-.001-.008*np.cos(t),.040*np.sin(t)] for t in np.linspace(-1.05,1.05,11)],.0032,m=5)[:2],BL) for s in(1,-1)]+[(*placa(cg+[0,-.006,0],[(-.004,.050),(.022,.050),(.008,.012),(.024,.012),(-.014,-.052),(-.004,-.008),(-.022,-.008)],.005),RO)],'spine02','rayoE','brillo')
# ---- capa con vida propia: dos capas de tela ancha con cuello alzado y broches de rayo
def cp(t,a,v): d=np.degrees(a)%360;w=t+.028*np.sin(np.radians(d)*13)*(t>.6);return np.where((w>.93)[:,None],hx(AM),np.where((w>.86)[:,None],hx(N3),mix(hx(NA),hx('#ff7418'),suave((t-.3)/.6))))
sh=abs(bon('upperarm01.L')[0])
def rc(a,t): d=np.array([np.sin(a),-np.cos(a),0]);q=np.array([d[0]*(sh+.028),yn+.012+max(0,d[1])*.100-.020,Z(1.09)-.012*abs(d[0])]);o=nor(d*[.55,1,0]);l=1.18;return q+o*(.030+.050*suave(t*3)+.26*t**1.4)+np.array([d[0]*.16*t,0,-l*t+.055*t*np.sin(a*4)*0])+d*.022*np.sin(a*11)*t
panel('capa','spine01',None,None,NA,(98,262),nc=9,seg=5,filas=26,nt=14,tabla=.006,rec=rc,pat=cp,c=2|32|64,g=3.4,k=4.6,kf=.55,d=.925,r=.035,forro=RO,cierra=False,dient=.045)
cuelloV([(.105,-.020),(.128,.020),(.142,.062),(.158,.104)],NA,col2=RO,canto=AM,ab=1.75,ond=.020,rc=.0070,yo=.020)
for s in(1,-1): p=np.array([s*.118,yn-.075,Z(1.045)]);fijo([(*elip(p,(.027,.016,.027),9,14),OR),(*tubo([p+[np.cos(t)*.027,-.004,np.sin(t)*.027] for t in np.linspace(0,2*PI_,21)],.0045,up=(0,1,0),m=6,cap=False)[:2],AM),(*placa(p+[0,-.017,0],[(-.002,.019),(.009,.019),(.003,.004),(.010,.004),(-.006,-.020),(-.002,-.004),(-.009,-.004)],.003),RO)],'spine01','broche','metal')
# ---- calzoncillos por fuera con costuras, cinturon-trofeo, bolsas, termo y silbato
sl=lambda Q,c:np.minimum(np.where(bw(c)>.4,-1,Z(.13)-Q[:,2]),np.minimum(Q[:,2]-Z(-.30),(.32-pz(c))*.24+.24*np.clip(1-np.abs(Q[:,0])/.11,0,1)*(pz(c)>0)*.5-.10*np.clip((np.abs(Q[:,0])-.10)/.06,0,1)))
SL=prenda('calzon',lambda Q,c:np.where(bw(c)>.4,-1,np.minimum(Z(.14)-Q[:,2],.030+(np.where(pz(c)>0,.30-pz(c),.30))*.30-.55*np.clip(np.abs(Q[:,0])-.055,0,1)*suave((Z(.10)-Q[:,2])/.10))),.016,NA,suav=8,dec=.45,sub=1,borde=.012,forro=N2,pliegues=arruga(.4),gl=.16);[filo(SL,l_,.0062,AM,alto=.010,nom='ribS') for l_ in SL.lz]
cinto(.10,AM,off=.030,alto=.030,g=.0100,heb=None,mat='brillo',trab=None);q=elipse(.10,.044)(0);fijo([(*torno(q+[0,-.006,0],[(-.006,.0),(-.005,.044),(.004,.045),(.009,.036),(.010,.0)],8,giro(90)@giro(0,0,22.5)),OR),(*tubo([q+[np.cos(z)*.040,-.016,np.sin(z)*.040] for z in np.linspace(PI_/8,2*PI_+PI_/8,9)],.0045,up=(0,1,0),m=6,cap=False)[:2],ON),(*placa(q+[0,-.020,0],[(-.004,.030),(.014,.030),(.005,.008),(.015,.008),(-.008,-.031),(-.002,-.006),(-.014,-.006)],.004),RO)],'spine05','hebR','metal')
e_=elipse(.09,.052);G_=[]
for a in(.62,.98,-.62,-.98): q=e_(a);R=giro(0,0,np.degrees(a));G_+=[(*caja(q+[0,0,-.010],(.021,.014,.028),R,.3),AK),(*caja(q+[np.sin(a)*.004,-np.cos(a)*.004,.010],(.0225,.0145,.012),R,.3),AM),(*elip(q+[np.sin(a)*.019,-np.cos(a)*.019,.004],(.005,.005,.005),6,8),RO)]
fijo(G_,'spine05','bolsasC','plas');q=e_(1.45)+[.022,0,-.045];fijo([(*torno(q,[(-.062,.0),(-.060,.026),(.030,.027),(.036,.022),(.038,.022)],14),'#3aa06a'),(*torno(q,[(.036,.0235),(.064,.0220),(.066,.0)],14),ME),(*torno(q,[(-.022,.0278),(-.008,.0278)],14),BL),(*tubo([q+[0,-.026,.024],q+[0,-.048,.010],q+[0,-.048,-.024],q+[0,-.026,-.036]],.0050,m=6)[:2],NE)],'spine05','termo','brillo')
# ---- guanteletes con tres aletas, reloj de fichar, mallas, botas con vuelta y alas de rayo
funda2('b',1.62,9,.0085,NA,nom='guanteC',suav=2,sub=0,dec=.55,gl=.25,mat='plas');funda2('b',1.12,1.74,lambda Q,c:.016+.040*suave((1.72-bz(c))/.60),NA,nom='manopla',suav=3,sub=1,dec=.55,mat='plas',gl=.22,alto_=(AM,.0095,.017,'plas'),zonas=[(lambda Q,c:.010-np.abs(bz(c)-1.60)*.22,AM)])
for s in 'LR':
    sg=1 if s=='L' else -1;fn=rama(s,'b');d=nor(fn(1.7)-fn(1.2));G_=[]
    for i,t in enumerate((1.24,1.40,1.56)): p=fn(t)+[0,.052-.014*i,0];G_.append((*tubo([p,p-d*.028+[0,.028,0],p-d*.074+[0,.046-.006*i,0]],lambda tt,q:np.sqrt(1/((np.cos(q)/(.0062))**2+(np.sin(q)/(.024*(1-tt)**.8+.0008))**2)),up=nor(np.cross(d,[0,1,0])),m=8)[:2],AM))
    fijo(G_,{'lowerarm01.'+s:1},'aletasG','plas')
w=rama('L','b')(1.70);fijo([(*torno(w+[.0,-.046,.010],[(-.004,.021),(.004,.021),(.007,.017)],16,giro(84)),NE),(*torno(w+[.0,-.046,.010],[(.006,.017),(.0075,.0)],16,giro(84)),BL),(*tubo([w+[0,-.055,.010],w+[0,-.055,.022]],.0018,m=4)[:2],NE),(*tubo([w+[0,-.055,.010],w+[.009,-.055,.012]],.0018,m=4)[:2],RO)],{'lowerarm01.L':1},'reloj','brillo')
pant(AZ,z1=.05,t1=1.6,off=lambda Q,c:.006+.010*np.exp(-((pz(c)-.42)/.24)**2)*(pz(c)>0),sim=None,arr=0,nom='mallas',dec=.5,sub=1,gl=.18,zonas=[(lambda Q,c:np.where(pz(c)>.1,np.abs(Q[:,0])-.205-.0*Q[:,2],-1),A2)])
funda2('p',1.16,2.0,lambda Q,c:.012+.016*np.exp(-((pz(c)-1.42)/.22)**2),NA,nom='botaH',suav=3,sub=1,dec=.5,arr=.3,gl=.24,mat='plas',alto_=(AM,.0110,.022,'plas'),zonas=[(lambda Q,c:np.where((np.abs(Q[:,0])<.5)&(Q[:,1]<cw0),.006-np.abs(np.abs(Q[:,0])-rama('L','p')(1.5)[0])*1.0,-1),N2)])
for s in 'LR':
    sg=1 if s=='L' else -1;r=rama(s,'p');p=r(1.26)+[sg*.074,.004,0];fijo([pluma1(p+[0,.004*j,-.030*j],[sg*.55,.55,.75-.30*j],[sg*.8,-.5,0],.120-.022*j,.020,[AM,BL,AM][j],pt=RO,curva=-.06,m=7) for j in range(3)],{'lowerleg01.'+s:1},'alasB','plas');v,f=placa(r(1.30)+[0,-.090,0],[(-.004,.036),(.017,.036),(.006,.009),(.018,.009),(-.010,-.038),(-.003,-.007),(-.017,-.007)],.006);fijo([(v,f,AM)],{'lowerleg01.'+s:1},'rayoB','brillo')
calza(NA,NE,punta=N2,talon=AM,vira=AM,cordon=None,cana=.044,alto=.032,ancho=1.14,mat='brillo')
termina();caraw(**{**HOMBRE,**dict(ojo=('#1a4a9a','#3a90e8','#d0f0ff'),ceja='#3a2014',cg=.030,ct=.08,cy=.548,eh=.062,bs='sonrisa',bw=.145,rubor=.16,labio='#b87058',labio2='#d8947a',gb=1,pest=.5)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'capitan')
