cuerpo('rahim',g='m',mus=.9,peso=.24,pier=.40,hom=.50,cint=.70,H=.272,piel='#b87246',piel2='#74442c',mano=.6)
cabeza(mand=1.07,menton=1.07,nariz=1.22,narizx=1.05,labio=.95,ceno=.5,pomulo=.75)
PE,P2,P3,MA,M2,M3,M4,CR,C2,AZ,A2,A3,TU,T2,OR,ON,O3,RO,BL,B2,NE='#2a1c1c','#160e10','#54382e','#8e5834','#5a3626','#c88a54','#e8b878','#fdf0d4','#d8c09a','#2a58c8','#1a3888','#5a8cf0','#34c4b8','#1c8088','#f2be44','#a87626','#ffe69a','#d8432e','#fffaf0','#d8d0dc','#1c1418'
yn=bon('neck01')[1]
# ---- cresta de plumas de halcon hacia atras, pelo corto negro, diadema con pluma lapislazuli, plumas tras las orejas
casco(lo=.83,lat=.48,nuca=.24,vol=.028,surcos=26,col=PE,am=.010,peina=.6)
PL2=[]
for fila,(u_,l0,lev,n_,am_) in enumerate(((.985,.150,1.15,5,50),(.95,.165,.95,7,70),(.88,.150,.70,9,96),(.78,.125,.40,9,104),(.66,.100,.10,8,100))):
    for i in range(n_):
        a=180+(i/(n_-1)-.5)*2*am_ if fila else 180+(i/(n_-1)-.5)*2*150;b=sobre(a,u_,.02);h=np.array([np.sin(np.radians(a)),-np.cos(np.radians(a)),0]);d=nor(h*np.cos(lev)*.8+np.array([0,.55,np.sin(lev)]));PL2.append(pluma1(b-d*.012,d,nor(np.cross(d,np.cross([0,0,1],d))),l0*(1+.06*np.sin(i*2)),.0190,[MA,M3,MA,M2,M4][fila],pt=[CR,M2,NE,M4,M2][fila],tp=.66,curva=.10,m=8))
for i,a in enumerate((-38,-22,-7,8,23,38)): b=sobre(a,.93,.02);PL2.append(pluma1(b,nor([np.sin(np.radians(a))*.35,.45,.86]),[0,-1,.4],.105-.0010*abs(a),.0175,M3 if i%2 else MA,pt=CR,tp=.7,curva=-.08,m=8))
for s in(1,-1):
    for j in range(4): b=sobre(s*(88+10*j),.62-.10*j,.04);PL2.append(pluma1(b,nor([s*.55,.80,.30-.35*j]),[s,-.4,0],.115-.012*j,.0165,[M3,MA,M4,M2][j],pt=[NE,CR,M2,CR][j],curva=.06,m=8))
cab(PL2,'crestaH','pelo')
hc=np.array([0,.018,.735*HC]);AC=[(*tubo([hc+[np.sin(t)*.117,-np.cos(t)*.130,.008*np.cos(t)] for t in np.linspace(0,2*PI_,49)],lambda t,q:np.sqrt(1/((np.cos(q)/.0055)**2+(np.sin(q)/.0125)**2)),up=lambda q:q-hc,m=8,cap=False)[:2],OR)]+[(*elip(hc+[np.sin(t)*.1225,-np.cos(t)*.1355,.008*np.cos(t)],(.0062,.0062,.0062),5,8),TU if i%2 else RO) for i,t in enumerate(np.linspace(-1.5,1.5,13)) if i!=6];p=hc+[0,-.138,.010];AC+=[(*elip(p,(.016,.010,.020),9,13),AZ),(*tubo([p+[np.cos(t)*.0175,-.001,np.sin(t)*.0215] for t in np.linspace(0,2*PI_,21)],.0038,up=(0,1,0),m=6,cap=False)[:2],OR)];cab(AC,'diademaH','metal');cab([pluma1(p+[0,.004,.012],[0,.10,1],[0,-1,0],.135,.020,AZ,pt=TU,tp=.72,curva=-.05,m=9)]+[pluma1(p+[s*.012,.005,.010],[s*.34,.12,.9],[0,-1,0],.092,.015,A2,pt=O3,tp=.75,curva=-.05,m=8) for s in(1,-1)],'plumaD','tela')
for s in(1,-1): p=sobre(s*90,.25,.02)+[s*.012,-.002,-.006];cab([(*tubo([p+[0,np.cos(q)*.0125,np.sin(q)*.0125-.004] for q in np.linspace(0,2*PI_,17)],.0040,up=(1,0,0),m=6,cap=False)[:2],OR)],'aroH','metal')
# ---- torso con pectorales y plumon en los hombros, usej de colores, arnes de mensajero
TO=torsoM('#b87246','#7a452b',k=1.25,z0=.02)
rg=np.random.default_rng(4)
for s in 'LR':
    sg=1 if s=='L' else -1;fn=rama(s,'b');d=nor(fn(.8)-fn(.1));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);G_=[]
    for f_,(t,l_,c1,c2) in enumerate(((.62,.150,M2,NE),(.42,.135,MA,M2),(.24,.120,M3,MA),(.08,.100,CR,M3))):
        for i in range(12): q=(i+.5*(f_%2))/12*2*PI_;o=x*np.cos(q)+y*np.sin(q);
        for i in range(12):
            q=(i+.5*(f_%2))/12*2*PI_;o=x*np.cos(q)+y*np.sin(q)
            if f_==3 and o@np.array([-sg,0,0])>.55: continue
            G_.append(pluma1(fn(t)+o*.058+np.array([0,0,.012*(f_==3)]),d+o*.30,o,l_,.024,c1,pt=c2,tp=.68,curva=.14,m=7))
    fijo(G_,{'upperarm01.'+s:1},'plumonH','pelo');G_=[]
    for f_,(t,l_,c1,c2) in enumerate(((1.66,.110,M2,NE),(1.50,.115,MA,M2),(1.34,.115,M3,MA),(1.18,.110,M4,M3))):
        for i in range(10): q=(i+.5*(f_%2))/10*2*PI_;o=x*np.cos(q)+y*np.sin(q);bk=max(0,o[1]);G_.append(pluma1(fn(t)+o*.044,d+o*(.22+.45*bk),o,l_*(1+.55*bk),.0205,c1,pt=c2,tp=.68,curva=.10,m=7))
    fijo(G_,{'lowerarm01.'+s:1},'plumonB','pelo')
aro('b',1.08,.016,.0100,OR,alto=.017,mat='metal');aro('b',1.92,.012,.0095,OR,alto=.017,mat='metal');[fijo([(*elip(rama(s,'b')(1.92)+[0,-.046,0],(.010,.008,.011),7,10),TU)],{'lowerarm01.'+s:1},'gemaM','brillo') for s in 'LR']
BD=[(OR,.0085),(AZ,.0092),(OR,.0070),(TU,.0092),(RO,.0080),(OR,.0078)];
for j,(c_,g_) in enumerate(BD):
    L=[[np.sin(a)*(.074+.0195*j)*1.12,yn-.004-np.cos(a)*(.070+.022*j),Z(1.13-.018*j-.036*j*max(0,np.cos(a))-.022*j*max(0,-np.cos(a)))] for a in np.linspace(0,2*PI_,30,endpoint=False)];correa((TO,),L,g_,c_,alto=.0135,alza=.010+.001*j,n=60,mat='metal' if c_==OR else 'tela',nom='usejH',pat=(lambda t,a,v:np.where((np.sin(t*2*PI_*26)>.2)[:,None],hx(A3),hx(AZ))) if j==1 else (lambda t,a,v:np.where((np.sin(t*2*PI_*30)>.2)[:,None],hx(CR),hx(TU))) if j==3 else None)
GT=[]
for i,a in enumerate(np.linspace(-1.45,1.45,19)): p,n_,_=sobre_prenda(TO,[np.sin(a)*.190,yn-.004-np.cos(a)*.180,Z(1.02-.215*max(0,np.cos(a)))]);n_=nor(n_);p=np.asarray(p)+n_*.013;GT.append((*tubo([p+[0,0,.006],p+n_*.005-[0,0,.016],p+n_*.004-[0,0,.038]],lambda t,q:.0082*np.sin(PI_*np.clip(t*.75+.08,0,1))+.0004,m=6)[:2],[OR,AZ,TU][i%3]))
fijo(GT,'spine01','gotasH','brillo')
correa((TO,),[frente(.86,-.150,.03),frente(.66,-.095,.03),frente(.42,.0,.03),frente(.20,.105,.03),[.175,cw0,Z(.10)],espalda(.22,.09,.03),espalda(.50,-.02,.03),espalda(.86,-.125,.03),[-.150,cw0+.02,Z(1.02)]],.0062,M2,alto=.0165,alza=.010,nom='arnes');G_=[]
for z,x in((.70,-.108),(.52,-.045),(.34,.028)): 
    p,n_,_=sobre_prenda(TO,frente(z,x,.03));p=np.asarray(p)+nor(n_)*.026;d=nor([-.75,-.1,.62]);R=alinea([0,0,1],d);G_+=[(*torno(p,[(-.044,.0),(-.043,.0135),(.043,.0135),(.044,.0)],10,R),CR),(*torno(p,[(-.047,.0085),(.047,.0085)],8,R),C2),(*torno(p,[(-.008,.0150),(.008,.0150)],10,R),RO),(*elip(p+np.array([0,-.015,0]),(.0065,.004,.0065),6,9),OR)]
fijo(G_,'spine02','papiros','tela')
# ---- alas grandes plegadas con anillas de oro
for s in(1,-1): alaP(f'ala{"d" if s>0 else "i"}',s,espalda(.84,s*.055,.012),ab=.44,al=.17,l=.98,oro=OR,k=12,g=.8,atras=.12)
# ---- shenti plisado con pano central bordado, faja con nudo, bolsa de correo con sello
ff=lambda t,a,v:np.where((t>.92)[:,None],hx(OR),np.where((t>.82)[:,None],hx(AZ),np.where((t>.77)[:,None],hx(TU),hx(BL))));falda(.08,.50,.10,ff,off=.022,nc=12,seg=2,n='fal',filas=26,forro=B2,r=.045,nt=26,tabla=.010)
def fp(t,a,v): d=np.degrees(a);z=t*7;k_=np.floor(z).astype(int);C=np.array([hx(c) for c in(AZ,TU,CR,RO,OR)])[k_%5];ch=np.abs((z%1)-.5)<.27;c=np.where(ch[:,None],C,hx(A2));return np.where(((np.abs(d)>15.5)|(t>.95))[:,None],hx(OR),c)
falda(.09,.70,.06,fp,ang=(-19,19),off=.036,nc=4,seg=3,n='del',filas=46,nt=10,forro=A2,r=.045)
[cinto(z_,c_,off=.030,alto=.0125,g=.0080) for z_,c_ in((.09,OR),(.145,AZ),(.20,OR))];q=elipse(.145,.046)(0);fijo([(*elip(q+[0,-.004,0],(.032,.015,.030),10,16),RO),(*tubo([q+[np.cos(t)*.033,-.008,np.sin(t)*.031] for t in np.linspace(0,2*PI_,27)],.0060,up=(0,1,0),m=7,cap=False)[:2],OR)]+[pluma1(q+[s*.026,.002,.004-.012*j],[s*1.,.15,.30-.22*j],[0,-1,0],.085-.012*j,.0140,OR if j%2==0 else TU,pt=O3,curva=.12,m=7) for s in(1,-1) for j in range(3)],'spine05','hebH','metal')
q=elipse(.08,.105)(1.35);cadena('bol','pelvis',np.array([q+[0,0,.05],q+[0,0,-.05],q+[.004,0,-.15]]),r=.05,g=6,k=9,kf=.6,d=.85,c=64);L=[(*caja(q+[.004,0,-.070],(.030,.066,.056),None,.25),MA),(*caja(q+[.010,0,-.046],(.031,.069,.036),None,.25),M3),(*torno(q+[.043,0,-.074],[(-.004,.016),(.003,.016),(.005,.010)],14,giro(0,90)),RO),(*elip(q+[.047,0,-.074],(.004,.006,.006),6,8),OR)]+[(*torno(q+[.002,-.036+.024*i,-.004+.010*(i%2)],[(-.03,.0095),(.03,.0095),(.031,0)],9,giro(8*i-12)),[CR,BL,CR,C2][i]) for i in range(4)];v,f,c=une(L);mete('bolsaH',v,f,c,'plas',None,wc=reparte('bol',v))
# ---- muslos con plumon, patas de rapaz doradas con garras
for s in 'LR':
    r=rama(s,'p');G_=[]
    for f_,(t,rr,l_,c1,c2) in enumerate(((.98,.078,.150,M2,NE),(.80,.086,.160,MA,M2),(.60,.092,.160,M3,MA),(.40,.098,.150,M4,M3))):
        for i in range(13): q=(i+.5*(f_%2))/13*2*PI_;o=np.array([np.sin(q),-np.cos(q),0]);G_.append(pluma1(r(t)+o*rr,o*.22+[0,0,-1],o,l_,.026,c1,pt=c2,tp=.70,curva=.10,m=7))
    fijo(G_,{'upperleg01.'+s:1} ,'plumonP','pelo')
funda2('p',.96,2.05,.004,OR,nom='pataH',suav=2,sub=1,dec=.5,mat='plas',gl=.2,zonas=[(lambda Q,c:np.where(Q[:,1]<cw0+.02,.0032-np.abs(((pz(c)*.40+.012*np.abs(((Q[:,0]*60)%1)-.5))/.042)%1-.5)*.042,-1),ON)]);TAPA.append(('m',zona('p','L',.30,9)|zona('p','R',.30,9))) if 0 else None
aro('p',1.80,.016,.0095,AZ,alto=.017);aro('p',1.72,.014,.0062,TU,alto=.010)
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];sg=1 if s=='L' else -1;x0=q[:,0].mean();zb=q[:,2].min();yb=bon('foot.'+s)[1];e=Esc(.0058);L=[];e.elip([x0,yb-.004,zb+.050],[.040,.046,.042],OR,k=.02)
    for a_,l_ in((-.52,.120),(0,.140),(.52,.120),(PI_,.075)):
        d=np.array([np.sin(a_),-np.cos(a_),0]);p0=np.array([x0,yb-.004,zb+.040]);p1=p0+d*l_*.45+[0,0,.004];p2=p0+d*l_-[0,0,.014];e.cap([p0,p1,p2],[.026,.0215,.0195],OR,k=.012,n=7)
        for t in(.45,.62,.80): c=p0+d*l_*t+[0,0,.020-.010*t];L.append((*tubo([c+np.cross(d,[0,0,1])*k_*.018-[0,0,.006*k_*k_] for k_ in(-1,0,1)],.0032,m=5)[:2],ON))
        L.append((*tubo(spl([p2+d*.006+[0,0,.004],p2+d*.034+[0,0,.004],p2+d*.056+[0,0,-.022]],8),lambda t,q:.0145*(1-t)**.75+.0006,m=8)[:2],NE))
    e.caja([x0,yb-.03,zb-.057],[.3,.4,.058],ON,k=.004).resta();v,t=e.malla(1500);fijo([(v,[tuple(i) for i in t],OR)]+L,{'foot.'+s:1},'garraH','plas');TAPA.append(('pie',s))
def mk(k,po,**q):
    if k: return [po([(0,.715),(.012,.680),(0,.640),(-.012,.680)],'#f2be44',.95)]+[po([(s*.300,u),(s*.205,u-.004),(s*.215,u-.018),(s*.300,u-.018)],'#f2be44',.95) for s in(1,-1) for u in(.300,.262)]
    return [po([(s*.250,.410),(s*.385,.460),(s*.375,.430),(s*.258,.388)],'#1c1418') for s in(1,-1)]+[po([(s*.150,.325),(s*.190,.325),(s*.200,.245),(s*.225,.205),(s*.180,.215),(s*.160,.255)],'#1c1418',.95) for s in(1,-1)]
termina();caraw(**{**HOMBRE,**dict(ojo=('#8a5400','#f4b42e','#fff4b0'),pup=.36,ceja='#1e1212',cg=.028,ct=.10,cy=.510,eh=.064,R=.058,bs='seria',rubor=.06,labio='#8a4a34',labio2='#b06e50',marcas=mk)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'rahim')
