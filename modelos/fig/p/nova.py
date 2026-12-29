cuerpo('nova',g='f',mus=.50,peso=.24,pier=.45,hom=-.05,cint=.42,H=.286,piel='#fad8ba',piel2='#cc9478',mano=.5)
cabeza(mand=.94,nariz=.80,labio=1.0,pomulo=.4)
RS,R2,R3,CY,C2,C3,AM,A2,NE,N2,N3,VI,V2,V3,BL,B2,ME,M2,OR='#f4489c','#b42a78','#ff9ccc','#34d0e4','#1c8cb0','#a8f4ff','#ffd834','#d89c1c','#241f36','#3c3458','#5c5284','#7a4cf0','#4a2ca8','#b494ff','#fdf8ff','#d8d0e6','#c4cade','#7c84a0','#f0b83c'
yn=bon('neck01')[1]
# ---- pelo rosa: flequillo picado, dos estrellas de pelo con mechas, melena corta degradada en violeta, cascos amarillos
casco(lo=.82,lat=.44,nuca=.20,vol=.080,surcos=18,col=RS,peina=.6)
for i,(a,u1,c_,p_) in enumerate(((-52,.40,RS,R3),(-38,.50,R2,CY),(-25,.56,RS,R3),(-12,.60,CY,C3),(1,.575,RS,R3),(14,.61,R2,R3),(27,.55,RS,R3),(40,.49,VI,V3),(53,.40,RS,R3))): gordo([sobre(a*.4,.95,.09),sobre(a*.8,.87,.18),sobre(a,.74,.205),sobre(a*1.04+3*(-1)**i,u1+.04,.17),sobre(a*1.06,u1-.05,.185)],.040,.020,col=c_,pt=p_,g0=.62,g1=.88,n=11,punta=.08)
for s in(1,-1):
    for j,(a,l_,c_) in enumerate(((66,.20,RS),(80,.16,R2),(98,.17,RS),(118,.18,R2),(140,.18,RS),(164,.18,R2))): b=sobre(s*a,.42,.14);o=nor(np.array([np.sin(np.radians(s*a)),-np.cos(np.radians(s*a)),0]));gordo([sobre(s*a*.95,.78,.10),sobre(s*a,.58,.165),b,b+[0,0,-l_*.45]+o*.004,b+[0,0,-l_*.8]+o*.018,b+[0,0,-l_]+o*.050],.044,.022,col=c_,pt=VI if j%2 else CY,g0=.62,g1=.85,n=13,punta=.10)
    c=np.array([s*.094,.018,1.10*HC]);R=giro(0,s*26)@np.column_stack([[1,0,0],[0,0,1],[0,-1,0]]);r0,r1=.108,.050;V=[[0,0,.048],[0,0,-.048]];
    for i in range(10): a=i*PI_/5+PI_/2;V.append([np.cos(a)*(r0 if i%2==0 else r1),np.sin(a)*(r0 if i%2==0 else r1),0])
    V=np.array(V);F_=[(0,2+i,2+(i+1)%10) for i in range(10)]+[(1,2+(i+1)%10,2+i) for i in range(10)];VV=[];FF=[];CC=[]
    for q in F_:
        a,b_,d=V[list(q)]
        for k1 in range(3): pass
        n0=len(VV)
        ms=[a,b_,d,(a+b_)/2*1.03,(b_+d)/2,(d+a)/2*1.03]
        VV+=ms;FF+=[(n0,n0+3,n0+5),(n0+3,n0+1,n0+4),(n0+5,n0+4,n0+2),(n0+3,n0+4,n0+5)];CC+=[hx(CY if np.hypot(*m_[:2])>r0*.80 else (R2 if q[1]%2 else RS)) for m_ in ms]
    AC=[(np.array(VV)@R.T+c,FF,np.array(CC))];cab(AC,'estrellaP','pelo');cab([(*torno(c-R[:,1]*.060,[(-.012,.038),(-.004,.046),(.006,.046),(.012,.038)],14,alinea([0,0,1],R[:,1])),NE)]+[(*torno(c-R[:,1]*.060+alinea([0,0,1],R[:,1])@np.array([np.cos(q_)*.045,np.sin(q_)*.045,0]),[(-.004,.007),(.004,.006),(.014,.0)],6,alinea([0,0,1],nor(alinea([0,0,1],R[:,1])@np.array([np.cos(q_),np.sin(q_),0])))),ME) for q_ in np.arange(8)*PI_/4],'gomaT','metal')
    for j in range(3): k=f'cl{s}{j}';b=c-R[:,1]*.070+[s*.018*(j-1),.020,0];L=np.array([b,b+[s*(.050+.02*j),.030,-.020],b+[s*(.072+.02*j),.035,-.12],b+[s*(.066+.025*j),.030,-.24-.04*j]]);cadena(k,'head',L+O,r=.02,g=4,k=7,kf=.6,d=.89,c=1|32);gordo(L,.036,.022,col=[RS,R2,VI][j],pt=[CY,V3,C3][j],g0=.55,g1=.8,n=13,cad=k,punta=.10)
D_=np.array([[np.sin(t)*.128,.012,.120+np.cos(t)*.182] for t in np.linspace(-1.6,1.6,29)]);cab([(*tubo(D_,lambda t,q:np.sqrt(1/((np.cos(q)/.007)**2+(np.sin(q)/.0160)**2)),up=lambda q:q-[0,.012,.12],m=8)[:2],NE)],'diademaN','plas')
for s in(1,-1):
    p=np.array([s*.120,.008,.112]);R=giro(0,s*90);cc=AM if s>0 else CY;cab([(*torno(p,[(-.016,.030),(-.010,.045),(.004,.046),(.010,.038)],20,R),NE),(*torno(p,[(.006,.040),(.012,.049),(.026,.048),(.034,.038),(.036,0)],22,R),cc),(*torno(p,[(.015,.0505),(.021,.0505)],22,R,cap=False),NE)],'cascosN','brillo');v,f=placa(np.zeros(3),estrella(.026,.45),.004);v=v@np.array([[0,1,0],[-1,0,0],[0,0,1.]]).T;cab([(v+p+[s*.038,0,0],f,RS)],'estrellaN','luz')
# ---- camiseta con calavera-gatito, chupa negra con tachas, pinchos, parches e imperdibles; collar de pinchos
q_=lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.35,c_manga(c,1.66),Q[:,2]-Z(.26)),c_cuello(Q,.000)),c_abre(Q,c,lambda z:.060+.030*suave((z-.55)/.4)+.02*suave((.5-z)/.3)))
CM=top(AM,z0=.0,manga=.10,cuello=-.026,off=.008,arr=.8,dec=.5,sub=1,nom='camiseta',ribc=(NE,.0055,.011),zonas=[(lambda Q,c:np.where(bw(c)>.4,-1,Z(.10)+.030*np.abs(((np.degrees(np.arctan2(Q[:,0],-(Q[:,1]-cw0)))/16)%1)-.5)*2-Q[:,2]),RS)]);emblema(CM,.58,0,[(-.040,-.018),(-.022,-.040),(.022,-.040),(.040,-.018),(.046,.014),(.044,.050),(.024,.034),(-.024,.034),(-.044,.050),(-.046,.014)],BL,nom='gato',canto=NE)
for s in(1,-1): emblema(CM,.58,0,[(s*.018+np.sin(a)*.0095,.004+np.cos(a)*.0115) for a in np.arange(10)*PI_/5],NE,nom='gatoC',alza=.0125)
emblema(CM,.58,0,[(-.006,-.010),(.006,-.010),(0,-.018)],RS,nom='gatoC',alza=.0125);[emblema(CM,.58,0,[(x-.0016,-.024),(x+.0016,-.024),(x+.0016,-.036),(x-.0016,-.036)],NE,nom='gatoC',alza=.0125) for x in(-.012,0,.012)]
CH=prenda('chupa',q_,lambda Q,c:.026+.016*np.exp(-((c['z']-.30)/.16)**2)+.010*(bw(c)>.5),NE,suav=14,dec=.42,sub=1,borde=.018,forro=VI,mat='plas',gl=.26,pliegues=arruga(1.3),sim=dict(frames=16,sobra=.06,rig=11),zonas=[(lambda Q,c:np.where(bw(c)>.4,np.minimum(bz(c)-.42,.70-bz(c))*.25,-1),RS)]);[filo(CH,l_,.0075,N2,alto=.014,mat='plas',nom='ribCh') for l_ in CH.lz]
for s in(1,-1):
    P5=[[s*.064,yn+.060,Z(1.15)],[s*.084,yn-.014,Z(1.13)],frente(.92,s*.086,.048),frente(.62,s*.062,.050)];Pe=[[s*.080,yn+.090,Z(1.20)],[s*.134,yn+.0,Z(1.20)],[s*.182,yn-.070,Z(1.02)],frente(.66,s*.120,.058)];A5=spl(np.array(P5),13);B5=spl(np.array(Pe),13);W5=np.concatenate([A5,(A5+B5)/2+[0,-.010,.010],B5]);F5=[(a*13+j,a*13+j+1,(a+1)*13+j+1,(a+1)*13+j) for a in range(2) for j in range(12)];n5=normales(W5,F5);F5=F5 if n5[4:,1].mean()<0 else [f[::-1] for f in F5];n5=normales(W5,F5);fijo([(np.concatenate([W5+n5*.004,W5-n5*.004]),F5+[tuple(k+39 for k in f[::-1]) for f in F5],np.concatenate([np.tile(hx(N2),(39,1)),np.tile(hx(VI),(39,1))]))],{'spine01':.7,'spine02':.3},'solapaN','plas');fijo([(*torno(B5[i]*.82+A5[i]*.18+n5[13+i]*.006,[(-.004,.0072),(.002,.0070),(.010,.0)],4,alinea([0,0,1],nor(n5[13+i]))),ME) for i in range(3,13)],{'spine01':.7,'spine02':.3},'tachasS','metal')
    costura(CH,[frente(z,s*np.interp(z,[.26,.55,.9],[.082,.062,.088]),.05) for z in(.62,.5,.4,.28)],.0052,ME,alto=.009,mat='metal',nom='cremallera')
    G_=[]
    for z,x in((.52,.128),(.46,.150)): p,n_,_=sobre_prenda(CH,frente(z,s*x,.05));G_.append((*tubo([np.asarray(p)+nor(n_)*.006+[-s*.022,0,-.012],np.asarray(p)+nor(n_)*.007+[s*.020,0,.012]],.0036,m=5)[:2],ME))
    cose(CH,G_,nom='bolsilloCr',mat='metal')
for s in 'LR':
    sg=1 if s=='L' else -1;fn=rama(s,'b');G_=[]
    for t,n_c in((-.02,4),(.12,5),(.26,5)):
        for i in range(n_c): a=(i/(n_c-1)-.5)*1.9;d=nor([sg*(.62+.2*t),np.sin(a)*.9,.80*np.cos(a)]);p=fn(t)+np.array([0,0,.012])+d*np.array([.066,.076,.074]);G_.append((*torno(p,[(-.008,.0145),(.002,.0135),(.026,.006),(.048,.0)],8,alinea([0,0,1],d)),ME))
    fijo(G_,{'upperarm01.'+s:.85,'spine01':.15},'pinchos','metal')
v=estrella(.074,.46);emblema(CH,.66,0,v,AM,atras=True,nom='estE',canto=RS,alza=.008);emblema(CH,.66,0,estrella(.040,.46),CY,atras=True,nom='estE2',alza=.016)
for x,z,c_,pl in((-.120,.76,CY,[(np.sin(a)*.020,np.cos(a)*.020) for a in np.arange(12)*PI_/6]),(.128,.74,RS,estrella(.024,.5)),(-.128,.36,V3,[(0,-.020),(.022,.002),(.018,.016),(.006,.018),(0,.008),(-.006,.018),(-.018,.016),(-.022,.002)])): emblema(CH,z,x,pl,c_,nom='pin',mat='brillo',canto=NE)
fijo([(*tubo([[np.sin(a)*.060,yn-.004-np.cos(a)*.064,Z(1.185)-.006*np.cos(a)] for a in np.linspace(0,2*PI_,31)],lambda t,q:np.sqrt(1/((np.cos(q)/.0050)**2+(np.sin(q)/.0130)**2)),up=lambda q:q-[0,yn,0],m=8,cap=False)[:2],NE)]+[(*torno([np.sin(a)*.065,yn-.004-np.cos(a)*.069,Z(1.185)-.006*np.cos(a)],[(-.002,.0072),(.004,.006),(.022,.0)],6,alinea([0,0,1],nor([np.sin(a),-np.cos(a),0]))),ME) for a in np.arange(10)*PI_/5+.3]+[(*tubo([[np.cos(t)*.012,yn-.078,Z(1.15)-.010+np.sin(t)*.012] for t in np.linspace(0,2*PI_,15)],.0032,up=(0,1,0),m=5,cap=False)[:2],OR)],'neck01','collarN','metal')
# ---- guitarra estrella a la espalda con correa de rayo
b=espalda(.34,0,.085);Rg=giro(0,-38);U=lambda v:b+np.asarray(v,float)@Rg.T;L=[];v,f=placa(np.zeros(3),estrella(.150,.50),.020);v=v*[1,-1,1];L.append((U(v+[0,.010,-.02]),[q[::-1] for q in f],RS));v,f=placa(np.zeros(3),estrella(.112,.52),.004);v=v*[1,-1,1];L.append((U(v+[0,.0345,-.02]),[q[::-1] for q in f],BL))
def ad(a_,c_): L.append((U(a_[0]),a_[1],c_))
ad(caja([0,.030,.215],(.0165,.011,.185),None,.2),NE);ad(caja([0,.028,.425],(.030,.010,.036),giro(0,14),.2),CY)
for z in np.linspace(.09,.37,9): ad(caja([0,.0415,z],(.0165,.0018,.0016),None,.1),ME)
for z in(.030,-.030): ad(caja([0,.040,z],(.034,.006,.011),None,.25),NE)
ad(caja([0,.041,-.085],(.026,.006,.008),None,.2),ME)
for x in(-.0105,-.0035,.0035,.0105): ad(tubo([[x*1.4,.0475,-.083],[x,.0465,.20],[x,.0450,.42]],.0015,m=4),O3:='#fff0b0')
for s in(1,-1): 
    for z in(.405,.425,.445): ad(elip([s*.036+.0*z,.028,z],(.009,.006,.006),5,7),ME)
ad(torno([.060,.040,-.075],[(-.004,.012),(.006,.011),(.007,0)],10,giro(-90)),AM);fijo(L,'spine02','guitarra','brillo')
# ---- minifalda de cuadros con tablas y cadenas, cinturon de balas-estrella, media de rejilla y media de rayas, calentadores
def tar(t,a,v): d=np.degrees(a)%360;x=((d/22.5)%1);y=(t*3.4)%1;c=np.tile(hx(RS),(len(v),1));m1=(x<.42);m2=(y<.42);c[m1^m2]=hx(R2);c[m1&m2]=hx(NE);c[(np.abs(x-.71)<.05)|(np.abs(y-.71)<.05)]=hx(C3);c[t>.93]=hx(NE);return c
falda(.10,.31,.12,tar,off=.022,nc=12,seg=2,n='fal',filas=22,forro=NE,r=.045,nt=40,tabla=.010)
cinto(.10,NE,off=.038,alto=.022,g=.0080,heb=(.034,.028),heb_col=ME,trab=None);e_=elipse(.10,.050);fijo([(*torno(e_(a),[(-.004,.0092),(.003,.0088),(.012,.0)],4,alinea([0,0,1],nor([np.sin(a),-np.cos(a),0]))),ME) for a in np.linspace(.5,2*PI_-.5,24)],'spine05','tachasC','metal')
for i,(a0,a1,l_,r_) in enumerate(((-.40,-1.50,.13,.0062),(-.50,-1.40,.19,.0050))): A_=e_(a0);B_2=e_(a1);k=f'cd{i}';M3_=(A_+B_2)/2+[-.034,-.012,-l_];cadena(k,'pelvis',np.array([(A_+B_2)/2+[-.012,0,0],(A_+B_2)/2+[-.026,-.008,-l_*.5],M3_]),r=.012,g=6,k=9,kf=.6,d=.85,c=64);Q=spl([A_,A_*.7+M3_*.3+[0,-.004,-.045],M3_,B_2*.7+M3_*.3+[-.006,0,-.045],B_2],21);v,f,c=une([(*tubo([Q[j]*.92+Q[j+1]*.08,Q[j]*.08+Q[j+1]*.92],r_*(1 if j%2 else .62),m=5)[:2],ME if i==0 else OR) for j in range(20)]);mete('cadenaP',v,f,c,'metal',None,wc=reparte(k,v))
an_=lambda Q:np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.16)
pant(NE,z1=.06,t1=.30,off=.007,sim=None,arr=0,dec=.7,sub=0,nom='short')
pant('#f0c8ac',z1=.02,t1=1.55,off=.003,sim=None,arr=0,dec=.35,sub=2,lados='L',nom='rejilla',mat='piel',zonas=[(lambda Q,c:np.maximum(.0026-np.abs(((an_(Q)*7/PI_+Q[:,2]/.036)%1)-.5)*.030,.0026-np.abs(((an_(Q)*7/PI_-Q[:,2]/.036)%1)-.5)*.030),NE)])
pant(VI,z1=.02,t1=1.55,off=.005,sim=None,arr=0,dec=.45,sub=1,lados='R',nom='rayasN',zonas=[(lambda Q,c:.0135-np.abs((Q[:,2]/.068)%1-.5)*.068,NE)])
aro('p',.44,.010,.0105,NE,lados='L',alto=.018);fijo([(*torno(rama('L','p')(.44)+[np.sin(a)*.118,-np.cos(a)*.116,0],[(-.004,.009),(.003,.008),(.016,.0)],6,alinea([0,0,1],nor([np.sin(a),-np.cos(a),0]))),ME) for a in np.linspace(-1.6,1.6,7)],{'upperleg01.L':1},'ligaP','metal')
for ld,c_,c2 in(('L',CY,C2),('R',RS,R2)): funda2('p',1.34,1.96,lambda Q,c:.024+.018*np.abs(np.sin((pz(c)-1.34)*13)),c_,lados=ld,nom='calent',suav=2,sub=1,dec=.55,arr=1.2,zonas=[(lambda Q,c:.0060-np.abs(((pz(c)-1.34)*4.1)%1-.5)*.040,NE)],alto_=(c2,.0105,.020,'tela'),bajo=(c2,.0095,.016,'tela'))
calza(NE,RS,punta=RS,talon=CY,vira=ME,cordon=AM,lengua=VI,cana=.080,alto=.080,ancho=1.14,mat='brillo',ojal=ME);[fijo([(*caja([bon('foot.'+s)[0]+(.05 if s=='L' else -.05),bon('foot.'+s)[1]-.02,P[cuer][(wf[s][cuer]>.5)][:,2].min()+z],(.010,.014,.011),None,.2),ME) for z in(.06,.095)],{'foot.'+s:1},'hebZ','metal') for s in 'LR']
# ---- mitones de rayas, muñequeras de pinchos, uñas de colores
funda2('b',1.70,2.40,.0065,VI,nom='miton',suav=2,sub=1,dec=.55,bajo=(NE,.0045,.007),alto_=(NE,.0070,.012,'tela'),zonas=[(lambda Q,c:np.where(bz(c)<2.0,.0085-np.abs(((bz(c)*.232)/.034)%1-.5)*.034,-1),NE)]);X['unas']=CY
for s in 'LR':
    fn=rama(s,'b');d=nor(fn(1.8)-fn(1.6));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);R=np.column_stack([x,y,d]);fijo([(*torno(fn(1.60),[(-.015,.054),(-.011,.059),(.011,.058),(.015,.053)],20,R),NE)]+[(*torno(fn(1.60)+(x*np.cos(q)+y*np.sin(q))*.057,[(-.002,.0085),(.004,.007),(.024,.0)],6,alinea([0,0,1],nor(x*np.cos(q)+y*np.sin(q)))),ME) for q in np.arange(9)*2*PI_/9],{'lowerarm01.'+s:1},'munequeraN','metal')
def mk(k,po,**q):
    st=lambda x,u,r,c:po([(x+np.sin(i*PI_/5)*(r if i%2<1 else r*.45),u+np.cos(i*PI_/5)*(r*1.1 if i%2<1 else r*.5)) for i in range(10)],c,.98)
    return [st(.235,.295,.034,'#ffd834'),st(.275,.335,.016,'#34d0e4')] if k else [po([(-.305,.318),(-.200,.340),(-.200,.318),(-.305,.296)],'#fff2e4',.95),po([(-.270,.352),(-.245,.356),(-.232,.284),(-.256,.280)],'#fff2e4',.95)]
termina();caraw(ojo=('#1a5ab0','#2ad0f8','#e0fff8'),ceja='#a02a6c',cg=.020,ct=.08,ca=.01,labio='#e03a7a',labio2='#ff8ab4',parpado='#34d0e4',rubor=.36,bs='sonrisa',colm=1,pest=1.5,bw=.115,eh=.090,marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'nova')
