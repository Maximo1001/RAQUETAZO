cuerpo('zeta',g='m',mus=.45,peso=.25,pier=.15,hom=.30,cint=.2,H=.325,piel='#3a3a52',piel2='#1e1e30',mano=.7)
BL,B2,B3,AM,A2,A3,NE,N2,N3,CY,C2,C3,OR,O2,ME,M2,M3,RO,VE='#f6f6fc','#c8ccde','#9298b4','#ffc62e','#d8901a','#ffe88a','#1c1c2a','#34344a','#565672','#38dcf0','#1690b0','#c0fbff','#ff7a2a','#c04c14','#c2cadc','#7a849e','#eef2fb','#e8404a','#6ad860'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.44);yn=bon('neck01')[1]
def pan(e,n,nom,mat='brillo',hx_=None): V,T_=e.malla(n);C=e.colores(V,.004);en_cabeza(V,T_,C,nom,mat,hx_);return V,T_
# ---- casco: cascara blanca partida, visera negra honda con cara de pixeles, orejeras, antena y luz giratoria
e=Esc(.0060);e.elip(E3(0,.006,.150),E3(.138,.140,.130),BL,k=.02);e.elip(E3(0,-.030,.062),E3(.096,.098,.050),B2,k=.03)
e.elip(E3(0,-.150,.146),E3(.108,.062,.070),N2,k=.012).resta()
for s in(1,-1): e.cap([E3(s*.052,-.13,.262),E3(s*.050,.03,.292),E3(s*.044,.13,.230)],[.006*H_,.006*H_,.006*H_],B3,k=.004,n=16).resta()
e.cap([E3(-.16,.050,.03),E3(-.14,.045,.14),E3(-.05,.06,.29),E3(.05,.06,.29),E3(.14,.045,.14),E3(.16,.050,.03)],[.0045*H_]*6,B3,k=.003,n=44).resta()
V,T_=e.malla(6400);N=norm_(V,T_);u=V/H_;C=e.colores(V,.004);w=np.abs(C-hx(BL)).sum(1)<.1;C[w&(np.abs(u[:,0])<.046)&(u[:,2]>.20)]=hx(AM);C[w&(u[:,1]>.055)&(u[:,2]<.12)]=hx(AM);en_cabeza(V,T_,C,'cascoZ','brillo');gestos(man=E3(0,-.10,.110),par=E3(0,-.120,.156))
v,f=elip(E3(0,-.050,.146),E3(.110,.092,.072),16,28);cab([(v,f,NE)],'pantalla','brillo');sc=lambda x,z,o=.003:E3(x,-.050-.092*np.sqrt(max(0,1-(x/.110)**2-((z-.146)/.072)**2))-o,z)
bd=[E3(np.sin(t)*.108*1.0,0,.146+np.cos(t)*.069) for t in np.linspace(0,2*PI_,49)];bd=[p*[1,0,1]+[0,-(.006+.140*np.sqrt(max(0,1-(p[0]/H_/.142)**2-((p[2]/H_-.150)/.134)**2)))*H_+.012*H_-.004,0] for p in bd];cab([(*tubo(bd,.0070*H_,up=lambda q:q-E3(0,0,.146),m=8,cap=False)[:2],N3)],'marcoZ','plas')
for s in(1,-1):
    for i,(hh,ww) in enumerate(((.0,.0),)):
        for dz,k in((0,CY),):
            L=[];
            for r_ in range(6):
                for c_ in range(4):
                    if (r_ in(0,5)) and (c_ in(0,3)): continue
                    p=sc(s*(.046+(c_-1.5)*.0098),.158+(r_-2.5)*.0098,.0025);q=sc(s*(.046+(c_-1.5)*.0098)+.001,.158+(r_-2.5)*.0098,.0025);L.append((*caja(p,E3(.0043,.0022,.0043),giro(0,0,s*(.046+(c_-1.5)*.0098)*560),.1),C3 if (c_==(1 if s>0 else 2) and r_==4) or (c_==(1 if s>0 else 2) and r_==3) else CY))
            v,f,c=une(L);en_cabeza(v,tri_(f),c,'ojoPx','luz')
    L=[(*caja(sc(s*(.046+(c_-1.5)*.0110),.158+(r_-2.5)*.0112,.0065),E3(.0062,.0012,.0062),giro(0,0,s*(.046+(c_-1.5)*.0110)*560),.05),NE) for r_ in range(6) for c_ in range(4)];v,f,c=une(L);v=(v-E3(0,-.12,.156))*1.0+E3(0,-.12,.156);R0=giro(-62);en_cabeza((v-E3(0,-.045,.156))@R0.T+E3(0,-.045,.156),tri_(f),c,'parPx','plas','par') if 0 else None
L=[(*caja(sc(x,.112+.0098*z,.0025),E3(.0043,.0022,.0043),giro(0,0,x*560),.1),CY) for x,z in((-.034,1),(-.024,0),(-.014,-1+.0),(-.0045,-1),(.0053,-1),(.0150,-1),(.0248,0),(.0346,1))];v,f,c=une(L);en_cabeza(v,tri_(f),c,'bocaPx','luz');L=[(*caja(sc(x,.106,.0015),E3(.0043,.0022,.0043),giro(0,0,x*560),.1),C2) for x in(-.0045,.0053)];v,f,c=une(L);en_cabeza(v,tri_(f),c,'bocaPx2','luz','man');cab([(*caja(sc(s*(.076),.124,.0020),E3(.0085,.0018,.0032),giro(0,0,s*46),.2),RO) for s in(1,-1)],'colZ','luz')
cab([(*elip(sc(-.070,.196,.0)+E3(0,-.001,0),E3(.018,.003,.006),6,10,giro(0,-24,-38)),'#5a5a7a')],'refl','brillo')
for s in(1,-1):
    p=E3(s*.134,.012,.146);R=giro(0,s*90);cab([(*torno(p,[(-.014,.044),(-.006,.052),(.008,.052),(.014,.044),(.016,.034),(.012,.030),(.012,0)],26,R),AM),(*torno(p,[(.012,.026),(.020,.024),(.022,.016),(.022,0)],20,R),N2),(*torno(p,[(.022,.014),(.025,.012),(.026,0)],16,R),CY)]+tuercas(p,R,.043,6,.0055,M2,.010),'orejeraZ','brillo')
p=E3(.134,.045,.196);k='antZ';L=np.array([p,p+[.020,.012,.075],p+[.030,.026,.150]]);cadena(k,'head',L+O,r=.01,g=.5,k=14,kf=.6,d=.84,c=0);v,f,k_=une([(*tubo(spl(L,14),lambda t,q:.0048-.002*t+.0025*(np.abs(((t*9)%1)-.5)<.15),m=7)[:2],N3),(*elip(L[-1],(.0135,)*3,8,12),OR),(*torno(p,[(-.008,.012),(.010,.009),(.012,.0)],12),M2)]);mete('antena',v+O,f,k_,'brillo',None,wc=reparte(k,v+O))
p=E3(0,.020,.282);cab([(*torno(p,[(-.008,.034),(.004,.032),(.008,.026)],20),N2),(*torno(p,[(.006,.025),(.026,.024),(.036,.016),(.040,.0)],20),OR)]+[(*tubo([p+[np.cos(q)*.028,np.sin(q)*.028,.004],p+[np.cos(q)*.022,np.sin(q)*.022,.036],p+[0,0,.046]],.0026,m=5)[:2],M2) for q in np.arange(4)*PI_/2],'sirena','brillo')
# ---- torso: peto de cascara con pantalla de ruta, abdomen de fuelle, bandas reflectantes, hombreras
FU=top(N2,z0=-.02,manga=.0,cuello=-.02,off=lambda Q,c:.004+.008*np.abs(np.sin(c['z']*30))*(c['z']<.6),arr=0,dec=.6,sub=1,nom='fuelleZ',mat='plas')
def cs(cz,h,w_,d_,rd,k): return None
e=Esc(.0072);zc=Z(.74);e.caja([0,cw0-.012,zc],[.178,.118,.118],BL,k=.02,rd=.062);e.caja([0,cw0-.125,zc+.004],[.112,.030,.080],AM,k=.008,rd=.024);e.caja([0,cw0-.152,zc+.012],[.080,.014,.044],NE,k=.003,rd=.010).resta()
for s in(1,-1):
    e.elip([s*.172,cw0,zc+.050],[.055,.080,.072],BL,k=.004).resta();e.cap([[s*.140,cw0-.120,zc-.10],[s*.136,cw0-.125,zc+.0],[s*.120,cw0-.115,zc+.09]],[.005]*3,B3,k=.003,n=16).resta()
for i in range(4): e.cap([[-.050+.0333*i,cw0-.158,zc-.056],[-.050+.0333*i,cw0-.158,zc-.066]],[.0075,.0075],NE,k=.003).resta()
V,T_=e.malla(5200);C=e.colores(V,.004);w=np.abs(C-hx(BL)).sum(1)<.1;C[w&(V[:,2]<zc-.088)]=hx(AM);C[w&(np.abs(V[:,2]-zc+.082)<.006)]=hx(B3);hP={'spine01':.45,'spine02':.45,'spine03':.1};fijo([(V,[tuple(t) for t in T_],C)],hP,'petoZ','brillo')
c=np.array([0,cw0-.140,zc+.012]);L=[(*caja(c,(.079,.004,.043),None,.1),'#0c2432')]+[(*tubo([c+[x0,-.005,z0],c+[x1,-.005,z1]],.0032,m=5)[:2],k) for x0,z0,x1,z1,k in((-.060,-.026,-.030,-.026,VE),(-.030,-.026,-.030,.006,VE),(-.030,.006,.014,.006,VE),(.014,.006,.014,.026,VE),(.014,.026,.040,.026,VE))]+[(*tubo([c+[x,-.0045,-.040],c+[x,-.0045,.040]],.0009,m=4)[:2],C2) for x in(-.06,-.03,0,.03,.06)]+[(*tubo([c+[-.076,-.0045,z],c+[.076,-.0045,z]],.0009,m=4)[:2],C2) for z in(-.03,-.01,.01,.03)]+[(*elip(c+[.044,-.008,.030],(.0075,.004,.0075),6,9),RO),(*elip(c+[-.060,-.008,-.026],(.006,.004,.006),6,9),CY)];fijo(L,hP,'rutaZ','luz')
e=Esc(.0075);zd=Z(-.02);e.caja([0,cw0,zd],[.140,.108,.062],BL,k=.02,rd=.045);[e.elip([s*.112,cw0,zd-.075],[.080,.13,.070],BL,k=.006).resta() for s in(1,-1)];e.caja([0,cw0-.104,zd+.010],[.045,.018,.030],AM,k=.006,rd=.010);V,T_=e.malla(2000);C=e.colores(V,.004);fijo([(V,[tuple(t) for t in T_],C)],{'spine05':1},'pelvisZ','brillo');cinto(.10,NE,off=.036,alto=.018,g=.0110,heb='caja',heb_col=ME)
q0=elipse(.10,.056);fijo([(*caja(q0(a)+[0,0,-.030],(.022,.018,.030),giro(0,0,-np.degrees(a)*-1),.25),k) for a,k in((-1.05,N2),(1.05,N2),(1.55,OR))]+[(*caja(q0(a)+[0,0,-.006],(.024,.020,.007),giro(0,0,np.degrees(a)),.3),N3) for a in(-1.05,1.05,1.55)],'spine05','bolsasZ','plas')
for s in 'LR':
    sg=1 if s=='L' else -1;sh=rama(s,'b')(.06);e=Esc(.0066);c=sh+[sg*.012,0,.016];e.elip(c,[.082,.086,.078],AM,k=.02);e.caja(c+[0,0,-.090],[.2,.2,.062],AM,k=.004).resta();e.cap([c+[sg*.0,-.09,.035],c+[sg*.05,0,.072],c+[0,.09,.035]],[.0055]*3,A2,k=.003,n=20).resta();V,T_=e.malla(1500);C=e.colores(V,.004);C[np.abs(V[:,2]-c[2]+.016)<.0075]=hx(NE);fijo([(V,[tuple(t) for t in T_],C)],{'upperarm01.'+s:.8,'spine01':.2},'hombrZ','brillo');v,f=placa(np.zeros(3),estrella(.018,.45),.004)
yc=np.array([0,yn+.004,Z(1.06)]);fijo([(*torno(yc,[(-.020,.150),(-.006,.142),(.018,.106),(.030,.086),(.034,.074),(.020,.070)],30,None,sy=.86,cap=False),BL),(*torno(yc,[(.026,.0905),(.036,.084),(.042,.074)],30,None,sy=.86,cap=False),AM)],{'spine01':1},'golaZ','brillo')
G_=[]
for i,z in enumerate((.42,.30,.18)): q=elipse(z,.016)(0);G_+=[(*caja(q+[0,-.004,0],(.066-.006*i,.013,.0215),None,.3),[BL,B2,BL][i]),(*caja(q+[0,-.013,0],(.020,.007,.010),None,.3),[AM,OR,AM][i])]+[(*tubo([elipse(z,.010)(s*.62),elipse(z,.013)(s*1.05),elipse(z,.010)(s*1.5)],.0085,m=8)[:2],N3) for s in(1,-1)]
fijo(G_,{'spine04':.5,'spine03':.5},'absZ','brillo')
# ---- brazos y piernas: cañas blancas, juntas negras, guantes y espinilleras amarillas, pistones
funda2('b',.10,2.0,.0,N2,nom='juntaB',suav=2,sub=0,dec=.7,zonas=[(lambda Q,c:.006-np.abs((bz(c)*14)%1-.5)*.03,NE)]);funda2('p',.10,1.98,.0,N2,nom='juntaP',suav=2,sub=0,dec=.7,zonas=[(lambda Q,c:.006-np.abs((pz(c)*14)%1-.5)*.04,NE)])
fl=(NE,.0065,.010)
funda2('b',.34,.82,.014,BL,nom='bicZ',mat='brillo',suav=8,sub=1,dec=.5,gl=.4,bajo=fl,alto_=fl,zonas=[(lambda Q,c:.030-np.abs(bz(c)-.58),OR)]);funda2('b',1.16,1.86,lambda Q,c:.018+.014*np.exp(-((bz(c)-1.45)/.24)**2),AM,nom='antZa',mat='brillo',suav=8,sub=1,dec=.5,gl=.4,bajo=fl,alto_=fl,zonas=[(lambda Q,c:.022-np.abs(bz(c)-1.72),NE)])
funda2('p',.40,.86,.018,BL,nom='musZ',mat='brillo',suav=8,sub=1,dec=.5,gl=.4,bajo=fl,alto_=fl,zonas=[(lambda Q,c:.020-np.abs(pz(c)-.66),AM)]);funda2('p',1.14,1.86,lambda Q,c:.020+.020*np.exp(-((pz(c)-1.42)/.26)**2),AM,nom='espZ',mat='brillo',suav=8,sub=1,dec=.5,gl=.4,bajo=fl,alto_=fl,zonas=[(lambda Q,c:.026-np.abs(pz(c)-1.70),BL),(lambda Q,c:.006-np.abs(np.abs(pz(c)-1.70)-.032),NE)])
for s in 'LR':
    sg=1 if s=='L' else -1;k=bon('lowerleg01.'+s);fijo([(*torno(k,[(-.060,0),(-.058,.030),(-.046,.038),(.046,.038),(.058,.030),(.060,0)],18,giro(0,90)),N3),(*torno(k,[(-.064,.016),(.064,.016),(.065,0)],12,giro(0,90)),CY),(*elip(k+[0,-.060,.0],(.034,.020,.040),9,14),BL)],{'lowerleg01.'+s:.5,'upperleg01.'+s:.5},'rodZ','brillo');j=rama(s,'b')(1.);fijo([(*elip(j,(.044,)*3,10,14),N3),(*torno(j,[(-.050,.0),(-.049,.018),(.049,.018),(.050,0)],12,giro(0,90)),CY)],{'lowerarm01.'+s:.5,'upperarm01.'+s:.5},'codoZ','brillo')
piston('p',.50,1.14,(.0,.066,0),.0105,M2,M3);piston('b',.50,1.16,(.0,.050,0),.0080,M2,M3);dedosR(N2,ME,r=.0140,palma=BL,c3=OR)
# ---- zapatillas robot con ruedas luminosas
for s in 'LR':
    sg=1 if s=='L' else -1;q=P[cuer][(wf[s][cuer]>.5)];xc=q[:,0].mean();yb=bon('foot.'+s)[1];z_=q[:,2].min();e=Esc(.0060);e.elip([xc,yb-.050,z_+.052],[.056,.104,.044],BL,k=.02).elip([xc,yb+.006,z_+.078],[.050,.056,.050],BL,k=.03).elip([xc,yb-.118,z_+.046],[.052,.044,.036],AM,k=.012);e.caja([xc,yb-.04,z_+.026],[.052,.130,.012],NE,k=.004,rd=.010);e.caja([xc,yb-.04,z_-.058+.014],[.4,.4,.060],NE,k=.003).resta();V,T_=e.malla(1900);C=e.colores(V,.004);w=np.abs(C-hx(BL)).sum(1)<.1;C[w&(np.abs(V[:,1]-yb+.052)<.010)]=hx(OR);L=[(V,[tuple(t) for t in T_],C)]
    for y in(yb-.116,yb-.040,yb+.040): L+=[(*torno([xc,y,z_+.018],[(-.056,.0),(-.055,.018),(-.040,.022),(.040,.022),(.055,.018),(.056,0)],16,giro(0,90)),N2),(*torno([xc,y,z_+.018],[(-.058,.0),(-.0575,.011),(.0575,.011),(.058,0)],12,giro(0,90)),CY)]
    fijo(L,{'foot.'+s:1},'patinZ','brillo');TAPA.append(('pie',s))
X['suela']=0
# ---- mochila termica: caja con tapa, cremallera, logo de rombo luminoso, cierres, pegatinas y banderin
b=espalda(.52,0,.150);R=giro(-3);T9=lambda x,y,z:b+R@np.array([x,y,z],float);hT={'spine01':.35,'spine02':.45,'spine03':.2};e=Esc(.0085);e.caja(b,[.176,.128,.208],AM,k=.01,rd=.026,R=R) if 0 else e.caja(b,[.176,.128,.208],AM,k=.01,rd=.026);e.caja(b+[0,0,.150],[.190,.140,.006],NE,k=.003).resta();V,T_=e.malla(3000);C=e.colores(V,.005);C[V[:,2]<b[2]-.165]=hx(NE);C[(V[:,2]>b[2]+.155)]=hx(A3);C[(np.abs(V[:,2]-b[2]+.120)<.016)]=hx(ME);fijo([(V@np.eye(3),[tuple(t) for t in T_],C)],hT,'cajaZ','tela')
d=lambda r:[(0,r),(r,0),(0,-r),(-r,0)];rv=lambda x,z,p,g,k,y=.132:(lambda v,f:(v*[1,-1,1]+b+[x,y,z],[q[::-1] for q in f],k))(*placa(np.zeros(3),p,g));L=[rv(0,.015,d(.092),.004,NE),rv(0,.015,d(.074),.004,CY,.136),rv(0,.015,d(.050),.004,NE,.140),rv(0,.015,d(.026),.004,CY,.144)];fijo(L,hT,'logoZ','luz');L=[(*caja(b+[s*.090,.134,.150],(.018,.010,.026),None,.25),N3) for s in(1,-1)]+[(*tubo(spl([b+[-.060,0,.206],b+[-.050,0,.246],b+[.050,0,.246],b+[.060,0,.206]],14),.0115,m=8)[:2],NE)]+[(*caja(b+[s*.180,0,-.02],(.010,.070,.080),None,.2),N2) for s in(1,-1)]
v,f=placa(np.zeros(3),[(np.sin(t)*.030,np.cos(t)*.030) for t in np.linspace(0,2*PI_,19)[:-1]],.003);L+=[(v@giro(0,0,90).T+b+[.192,-.01,.050],f,OR),(*caja(b+[.192,.0,-.035],(.002,.036,.018),giro(8),.1),BL)];fijo(L,hT,'cierresZ','plas')
p=b+[-.150,.060,.205];k='banZ';cadena(k,'spine01',np.array([p,p+[0,.01,.14],p+[0,.02,.30]]),r=.01,g=.3,k=14,kf=.6,d=.84,c=0);tr_=[(0,.0),(.0,.075),(-.105,.040)];v,f=placa(np.zeros(3),[(-.105,.040),(0,.075),(0,.0)],.003);v,f,k_=une([(*tubo([p,p+[0,.02,.30]],.0042,m=6)[:2],ME),(v+p+[0,.018,.222],f,OR),(*elip(p+[0,.02,.305],(.009,)*3,6,9),A3)]);mete('banderin',v,f,k_,'tela',None,wc=reparte(k,v))
[fijo([(*tubo(spl([[s*.100,cw0+.10,Z(1.02)],[s*.112,cw0-.02,Z(1.14)],[s*.112,cw0-.110,Z(1.02)],[s*.112,cw0-.142,Z(.80)],[s*.128,cw0-.130,Z(.58)],[s*.180,cw0-.03,Z(.44)],[s*.150,cw0+.10,Z(.46)]],30),lambda t,q:np.sqrt(1/((np.cos(q)/.0075)**2+(np.sin(q)/.0170)**2)),up=lambda q:(q-np.array([0,cw0,Z(.75)])),m=9)[:2],NE)],hP,'tiraZ','tela') for s in(1,-1)]
cuelloB(.060,N3,z_=.98,anill=.12);sincuerpo(False)
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=N2)
