cuerpo('truco',g='m',mus=.30,peso=.12,pier=.45,hom=.15,cint=.35,H=.310,piel='#f8f4f6',piel2='#b8aec4',mano=.6)
BL,B2,B3,RS,R2,NE,N2,N3,MO,M2,M3,RO,O2,O3,OR,ON,O4,PG,CR='#fdfafb','#d8d0e0','#aaa0be','#f4a4b4','#c86c88','#1b1730','#342c56','#5a4e84','#6a34b4','#3c1a70','#a878ea','#e0304c','#94182e','#ff7c8a','#f2be44','#a8741e','#ffeaa4','#fbf2dc','#fff8ea'
H_=HC/.30;yn=bon('neck01')[1];rg=np.random.default_rng(5)
# ---- cabeza de conejo: hocico corto, mofletes, paletas, ojos de pillo
def colC2(u,C): q=ruido3(u*H_,18,4);C=C.copy();C[(q>.26)&(u[:,1]>-.03)]=hx(B2);C[(np.hypot((np.abs(u[:,0])-.055)/.044,(u[:,2]-.184)/.040)<1)&(u[:,1]<-.04)]=hx('#ece2f0');return C
E3,E0,V,Tq,N,C,pj,K_=testaM(arz=(.028,.042,.030),craneo=(.100,.106,.094),cz=.168,ho=(.036,.044,.036,.036,.026),hz=.116,ha=.008,mej=.040,arco=.010,ojo=(.054,-.084,.184,.0265),col=colC2,c1=BL,c2=BL,cm=BL,nar=(.0120,.0085,RS),boca=R2,colm=0,n=6000,cuello_=.056,hocico2=1.22)
cab([(*caja(E3(s*.0085,-.112,.076),E3(.0078,.0040,.0165),giro(-6),.3),CR) for s in(1,-1)],'paletasT','brillo')
for s in(1,-1):
    ojazo(E3(s*.0550,-.0790,.1880),.0380*H_,(s*.12,-1,.0),lad=s,iris='#5a1430',iris2='#e0486c',tam=.76,parp=B3,parp2=BL,sube=.46 if s>0 else .66,baja=.22,ceja=-4 if s>0 else 4)
    gordo([E3(s*.022,-.106,.224+.012*(s<0)),E3(s*.052,-.100,.242+.014*(s<0)),E3(s*.088,-.068,.226+.012*(s<0))],.014,.010,col=NE,pt=NE,n=9,punta=.18,ref=E3(0,0,.15))
    kk=[(s*.054,.030,.236),(s*.30,.10,1.),(s*.25,-1,.05)];orejaT(f'orT{"d" if s>0 else "i"}',E3(*kk[0]),kk[1],kk[2],.290*H_,.046*H_,BL,RS,pf=lambda t:np.sin(PI_*np.clip(t*.86+.12,0,1))**.62,hueco=.55,borde=B2,curva=.10 if s>0 else .42,cad=dict(g=1.2,k=11,d=.85),n=18)
    cab([(*tubo(spl([pj(E3(s*.024,-.17,.108-.006*k)),E3(s*(.085+.010*k),-.140+.010*k,.120-.018*k),E3(s*(.160+.008*k),-.100+.014*k,.130-.036*k)],9),lambda t,q:.0021*(1.05-t),m=4)[:2],B3) for k in range(3)],'bigoT','pelo')
    for j in range(4): b=pj(E3(s*(.096-.003*j),-.035+.020*j,.118-.014*j));o=nor([s,-.2+.2*j,-.5]);gordo([b-o*.008,b+o*.020,b+o*.042-[0,0,.008]],.030,.015,col=[BL,B2][j%2],pt=BL,n=7,punta=.15,ref=E3(0,0,.12))
for i in range(7): a_=(i-3)/3;b=E3(a_*.040,-.060+.02*abs(a_),.246);gordo([b,b+[a_*.014,-.028,.022],b+[a_*.028+.008,-.048,.006],b+[a_*.034+.012,-.052,-.016]],.026,.014,col=[BL,B2,BL][i%3],pt=BL,n=9,punta=.12,ref=E3(0,0,.15))
# bigotito fino de ilusionista
for s in(1,-1): gordo([E3(s*.006,-.132,.100),E3(s*.030,-.136,.098),E3(s*.056,-.122,.106),E3(s*.070,-.108,.126),E3(s*.062,-.108,.138)],.010,.008,col=NE,pt=NE,n=14,punta=.3,ref=E3(0,.1,.1))
# ---- chistera entre las orejas, de la que asoma el brazo de OTRO mago con guante y as de corazones
hc=E3(0,-.010,.256);Rh=giro(-7,-7);T8=lambda v:hc+np.asarray(v,float)@Rh.T;n_=48;a=np.linspace(0,2*PI_,n_,endpoint=False);PF=[(-.004,.070,0),(-.002,.112,1),(.004,.118,1),(.008,.112,1),(.006,.074,0),(.060,.068,0),(.110,.070,0),(.146,.080,0),(.150,.083,0),(.152,.078,0),(.120,.070,0),(.110,0,0)];VV=np.concatenate([np.stack([np.sin(a)*r*(1+.05*w),-np.cos(a)*r,np.full(n_,z)+w*.014*np.cos(a*2)*-1],1)*H_ for z,r,w in PF]);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(len(PF)-1) for j in range(n_)];cc=np.tile(hx(NE),(len(VV),1));cc[-n_*3:]=hx(M2);cc[(np.tile(np.arange(n_),len(PF))%24<2)]=hx(N3);AC=[(T8(VV),F_,cc),(*tubo(T8([[np.sin(t)*.118*1.05*H_,-np.cos(t)*.118*H_,(.004-.014*np.cos(t*2))*H_] for t in np.linspace(0,2*PI_,49)]),.0042,up=Rh[:,2],m=6,cap=False)[:2],OR)];L=[[np.sin(t)*.0735*H_,-np.cos(t)*.0735*H_,.026*H_] for t in np.linspace(0,2*PI_,39)];AC.append((*tubo(T8(L),lambda t,q:np.sqrt(1/((np.cos(q)/.0045)**2+(np.sin(q)/.0170)**2)),up=lambda q:q-T8([0,0,.026*H_]),m=8,cap=False)[:2],RO));cab(AC,'chistera','brillo')
b=T8([0,0,.112*H_]);k='mag';up_=Rh@np.array([.05,-.06,1.]);L=np.array([b,b+up_*.090,b+up_*.150,b+up_*.215]);cadena(k,'head',L+O,r=.02,g=-.2,k=16,kf=.7,d=.82,c=0);w=b+up_*.135;X1=nor(np.cross(up_,[0,1,0]));Y1=np.cross(up_,X1);G_=[(*tubo([b,b+up_*.105],lambda t,q:.0300-.004*t,m=12)[:2],NE),(*torno(b+up_*.108,[(-.014,.030),(-.012,.035),(.010,.036),(.012,.028)],14,alinea([0,0,1],nor(up_))),BL),(*elip(b+up_*.108+Y1*.036*np.sign(-Y1[1]),(.007,)*3,6,8),OR),(*elip(w+up_*.022,(.026,.020,.030),10,14,Rh),BL)]
for i,(x,l_,ab) in enumerate(((-.018,.046,-.25),(-.006,.052,-.08),(.007,.050,.08),(.018,.040,.26))): p=w+X1*x+up_*.040;G_.append((*tubo(spl([p,p+up_*l_*.5+X1*ab*.02,p+up_*l_+X1*ab*.04+Y1*(.010 if i in(1,2) else 0)*np.sign(-Y1[1])],8),lambda t,q:.0092*(1.04-.35*t)*np.sqrt(np.clip(1-np.clip((t-.86)/.15,0,1)**2,.05,1)),m=8)[:2],BL))
p=w+X1*-.024+up_*.014;G_.append((*tubo(spl([p,p-X1*.018+up_*.020,p-X1*.014+up_*.042+Y1*.014*np.sign(-Y1[1])],8),lambda t,q:.0090*(1.04-.3*t),m=8)[:2],BL));Rc=Rh@giro(-10,-14);cp=w+up_*.075+Y1*.018*np.sign(-Y1[1])+X1*.004;G_+=[(*caja(cp,(.028,.0018,.040),Rc,.14),BL)];hrt=[(0,-.016),(.015,.003),(.012,.012),(.005,.013),(0,.007),(-.005,.013),(-.012,.012),(-.015,.003)];v,f=placa(np.zeros(3),hrt,.0015);G_.append((v@Rc.T+cp+Rc@np.array([0,-.0022,0]),f,RO));v,f,c=une(G_);mete('manoMago',v+O,f,c,'plas',None,wc=reparte(k,v+O))
# ---- frac de medianoche con solapas de raso, chaleco morado de rombos, pajarita roja, chorrera
CM=top(BL,z0=.0,manga=.1,cuello=-.010,off=.010,oculta=[lambda Q,c:np.where(Q[:,1]>cw0,.1,np.abs(Q[:,0])-.11)],arr=.4,dec=.5,sub=1,nom='camT')
VX=top(MO,z0=.02,manga=.05,cuello=-.10,pico=.16,pw_=.09,off=.018,arr=.5,dec=.40,sub=1,nom='chalT',oculta=[lambda Q,c:np.where(Q[:,1]>cw0,.1,np.abs(Q[:,0])-.12)],ribc=(OR,.0055,.010,'metal'),zonas=[(lambda Q,c:(.36-np.abs(((Q[:,0]/.052+.5)%1)-.5)-np.abs(((Q[:,2]/.074)%1)-.5))*.04,M2),(lambda Q,c:(.10-np.abs(((Q[:,0]/.052+.5)%1)-.5)-np.abs(((Q[:,2]/.074)%1)-.5))*.04,OR)]);botonera(VX,(.52,.40,.28,.16),(0,),r=.0105,col=OR,alza=.004)
FR=top(NE,z0=.08,manga=1.70,cuello=-.030,off=lambda Q,c:.024+.008*np.exp(-((bz(c)-1.5)/.25)**2)*(bw(c)>.4)+.014*np.exp(-((bz(c)-.10)/.16)**2)*(bw(c)>.3),abre=lambda z:.066+.050*suave((z-.40)/.45)+.03*suave((.30-z)/.2),arr=.8,dec=.42,sub=1,nom='fracT',forro=RO,mat='plas',gl=.3,sim=dict(frames=12,sobra=.03,rig=13),puno=(OR,.0055,.010,'metal'),frente_=(OR,.0050,.009,'metal'),bajo=(OR,.0050,.009,'metal'));aro('b',1.73,.016,.0130,BL,alto=.026)
for s in(1,-1):
    P5=[[s*.072,yn+.070,Z(1.14)],[s*.092,yn-.010,Z(1.14)],frente(.92,s*.110,.050),frente(.52,s*.072,.046)];Pe=[[s*.092,yn+.100,Z(1.17)],[s*.146,yn+.004,Z(1.16)],[s*.186,yn-.080,Z(1.02)],frente(.64,s*.130,.056)];A0,A1=spl(P5,16),spl(Pe,16);V_=np.array([A0[i]*(1-k)+A1[i]*k+[0,-.010*np.sin(PI_*k),.008*np.sin(PI_*k)] for i in range(16) for k in(0,.33,.67,1)]);F_=[(i*4+j,i*4+j+1,(i+1)*4+j+1,(i+1)*4+j) for i in range(15) for j in range(3)];n0=normales(V_,F_)
    if n0[:,1].mean()>0: F_=[q[::-1] for q in F_];n0=normales(V_,F_)
    v,f,k_=une([(np.concatenate([V_+n0*.004,V_-n0*.004]),F_+[tuple(k+64 for k in q[::-1]) for q in F_],np.concatenate([np.tile(hx(M2),(64,1)),np.tile(hx(NE),(64,1))])),(*tubo(np.concatenate([A0[:1],A1,A0[-1:]]),.0044,m=6)[:2],OR)]);mete('solapaT',v,f,k_,'brillo',pw(v,solo={'spine01':.75,'spine02':.25}))
p,n1,_=sobre_prenda(FR,frente(.70,.150,.05));p=np.asarray(p)+[0,-.010,0];L=[(*elip(p+[np.cos(q)*.014,-.004,np.sin(q)*.014],(.0125,.008,.0125),7,10),RO if i%2 else O3) for i,q in enumerate(np.arange(5)*2*PI_/5)]+[(*elip(p+[0,-.012,0],(.010,.007,.010),7,10),O2)];cose(FR,L,nom='rosaT',mat='tela')
p=np.array([0,yn-.108,Z(1.07)]);fijo([(*tubo([p,p+[s*.026,-.008,.005],p+[s*.060,-.004,.006]],lambda t,q:(.010+.024*t)*np.sqrt(1/((np.cos(q)/.4)**2+np.sin(q)**2)),up=(0,-1,0),m=12)[:2],RO) for s in(1,-1)]+[(*elip(p+[0,-.010,0],(.013,.011,.015),8,11),O2)]+[(*placa([s*.030,yn-.088,Z(1.125)],[(-.026,.016),(.026,.022),(.014*s,-.030)] if s>0 else [(-.026,.022),(.026,.016),(.014*s,-.030)],.006,giro(-26,s*14)),BL) for s in(1,-1)],{'spine01':.8,'neck01':.2},'pajT','tela')
for i in range(4): z=.92-.095*i;p=frente(z,0,.024);fijo([(*tubo([p+[-.034+.004*i,.0,-.008],p+[-.016,-.014,.004],p+[0,-.006,-.006],p+[.016,-.014,.004],p+[.034-.004*i,.0,-.008]],lambda t,q:np.sqrt(1/((np.cos(q)/.004)**2+(np.sin(q)/.015)**2)),up=(0,-1,.4),m=8)[:2],BL if i%2 else B2)],{'spine01':.6,'spine02':.4},'chorT','tela')
QL=[np.asarray(sobre_prenda(VX,frente(z,x,.05))[0])+[0,-.010,0] for z,x in((.40,.0),(.31,.030),(.28,.062),(.34,.088))];fijo([(*tubo(spl(QL,18),lambda t,q:.0032+.0013*np.sin(t*150),m=6)[:2],OR)],{'spine03':1},'cadT','metal')
# ---- faldones con naipes y capa de vuelo con forro de estrellas y cuello alto
for s in(1,-1): falda(.10,.62,.08,NE,ang=(112,178) if s>0 else (182,248),off=.022,nc=4,seg=3,n=f'ft{"d" if s>0 else "i"}',filas=22,forro=RO,r=.045)
capa(1.02,lambda t,a,v:np.where((t>.965)[:,None],hx(OR),np.where((np.abs(((np.degrees(a)/12)%1)-.5)<.05)[:,None],hx(N3),hx(N2))),ang=(100,260),z1_=1.05,off=.05,vuelo=.20,nc=8,seg=4,n='capaT',filas=30,forro=RO);cuelloV([(.108,-.010),(.135,.055),(.168,.125)],N2,col2=RO,canto=OR,ab=1.55,ond=.012,nom='cueT')
rg2=np.random.default_rng(3)
def naipe(p,R,pal,k): 
    L=[(*caja(p,(.030,.0018,.042),R,.14),BL)]
    P_=dict(c=hrt,d=[(0,.017),(.012,0),(0,-.017),(-.012,0)],p=[(0,.017),(.015,-.002),(.010,-.011),(.003,-.008),(.007,-.017),(-.007,-.017),(-.003,-.008),(-.010,-.011),(-.015,-.002)])[pal]
    for sg in(1,-1): v,f=placa(np.zeros(3),P_ if sg>0 else P_,.0015);v=v*[1,sg,1];f=f if sg>0 else [q[::-1] for q in f];L.append((v@R.T+p+R@np.array([0,-.0022*sg,0]),f,k))
    return L
q=elipse(.10,.046)(.85);L=[]
for i,(a_,pal,k) in enumerate(((-34,'d',RO),(-16,'p',NE),(2,'c',RO),(20,'p',NE))): R=giro(-6,a_,-46);L+=naipe(q+[.006*i-.01,-.006*i,.045]+R@np.array([0,0,.016]),R,pal,k)
fijo(L,'spine05','abanicoT','plas');cinto(.09,NE,off=.022,alto=.014,g=.0070,heb='caja',heb_col=OR)
for i,(x,y,z,pal,k,a_) in enumerate(((.38,-.16,.70,'c',RO,20),(-.40,-.10,.92,'p',NE,-28),(.34,.05,1.22,'d',RO,-14))): p=np.array([x,y,Z(z)]);kk=f'nv{i}';cadena(kk,'spine01',np.array([p,p+[0,0,.03],p+[0,0,.07]]),r=.01,g=-.5,k=4,kf=.4,d=.9,c=0);v,f,c=une(naipe(p,giro(12,a_,a_*1.5),pal,k));mete('naipeV',v,f,c,'plas',None,wc=reparte(kk,v))
# varita al cinto con chispas
q=elipse(.10,.050)(-1.15);d=nor([-.25,-.12,1.]);L=[(*tubo([q-d*.17,q+d*.13],.0082,m=9)[:2],NE),(*tubo([q+d*.13,q+d*.170],.0090,m=9)[:2],BL),(*tubo([q-d*.17,q-d*.135],.0090,m=9)[:2],BL)];v,f=placa(np.zeros(3),estrella(.020,.42),.006);L.append((v+q+d*.195,f,O4));fijo(L,'spine05','varitaT','brillo')
# ---- pantalon de raya de raso, polainas, zapatos de charol, guantes blancos, rabito pompon
pant(NE,z1=.09,t1=1.90,off=.009,sim=dict(frames=10,sobra=.025,rig=12,grav=.5),arr=.8,dec=.42,sub=1,nom='panT',zonas=[(lambda Q,c:np.where(pz(c)>-.1,.0085-np.abs(np.degrees(np.arctan2(Q[:,1]-cw0,np.abs(Q[:,0])-.095)))*.0011,-1),M3)]);funda2('p',1.76,2.0,.013,BL,nom='polT',dec=.5,sub=1,suav=4)
calza(NE,'#0c0a18',punta=BL,talon=NE,vira=OR,cordon=None,cana=.030,alto=.018,ancho=1.0,afila=.4,taco=.018,puntera=.15,mat='brillo');funda2('b',1.88,9,.0048,BL,nom='guanT',suav=2,sub=0,dec=.6);X['unas']=None
b=espalda(.02,0,.050);L=[(*elip(b,(.040,)*3,9,14),B2)]
for i in range(70): z=1-2*(i+.5)/70;q=i*2.39996;s_=np.sqrt(1-z*z);d=np.array([s_*np.cos(q),s_*np.sin(q),z]);L.append((*tubo([b+d*.030,b+d*.058*rg.uniform(.9,1.1)],lambda t,qq:.0100*(1-.5*t),m=5)[:2],[BL,BL,B2][i%3]))
fijo(L,'spine05','rabito','pelo')
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=BL)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'truco')
