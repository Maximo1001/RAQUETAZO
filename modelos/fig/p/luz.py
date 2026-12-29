cuerpo('luz',g='f',mus=.25,peso=.08,pier=.55,hom=-.10,cint=.55,H=.310,piel='#efe6da',piel2='#b8a8b4',mano=.5)
CR,C2,C3,IN,I2,I3,LI,L2,TU,T2,OR,ON,O3,NE,VI,V2,V3,BL,RS,CU,K2,LZ,L_3='#f4ecdc','#cfc0bc','#ffffff','#3c3270','#221c48','#6452a8','#a894dc','#7c68b8','#34b8ac','#16707a','#f2c04a','#a8741e','#ffeaa4','#16101e','#7a3ad0','#3e1a7c','#c89aff','#fdf8ff','#ffa8b8','#6a4a34','#3e2a20','#ffe06a','#fff6c4'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.40);yn=bon('neck01')[1];rg=np.random.default_rng(21)
# ---- cabeza de polilla: redonda y afelpada, ojos compuestos enormes con facetas y brillos, trompita enroscada, sonrisa
e=Esc(.0058);e.elip(E3(0,.010,.165),E3(.116,.110,.104),CR,k=.03).elip(E3(0,-.050,.120),E3(.074,.062,.050),CR,k=.045).elip(E3(0,.020,.070),E3(.070,.070,.060),CR,k=.05)
for s in(1,-1): e.elip(E3(s*.066,-.070,.178),E3(.050,.044,.054),CR,k=.010).resta()
V,Tq=e.malla(5200);N=norm_(V,Tq);u=V/H_;C=e.colores(V,.01);q=ruido3(V,18,4);C[q>.24]=hx(C3);C[(q<-.26)]=hx(C2);C[(np.abs(u[:,0])<.016)&(u[:,2]>.215)]=hx(LI);en_cabeza(V,Tq,C,'polilla','pelo');tr=cKDTree(V);pj=lambda p,o=.002:(lambda i:V[i]+N[i]*o)(tr.query(p)[1]);gestos(man=E3(0,-.040,.105),par=E3(0,-.075,.178))
for s in(1,-1):
    c=E3(s*.064,-.066,.178);r=np.array(E3(.052,.048,.056));v,f=elip([0,0,0],(1,1,1),26,34);d=nor([s*.42,-1,.02]);dd=v@d;C=np.tile(hx(VI),(len(v),1));C[dd<.35]=hx(V2);C[dd<-.1]=hx(NE);C[(v[:,2]>.25)&(dd>.35)]=hx('#5a24a8');C[(v[:,2]<-.35)&(dd>.45)]=hx(V3)
    x_=np.cross(d,[0,0,1]);a1=v@nor(x_);a2=v[:,2];hxg=(np.abs(((a1*7+a2*4)%1)-.5)<.10)|(np.abs(((a1*7-a2*4)%1)-.5)<.10);C[hxg&(dd>.2)]=C[hxg&(dd>.2)]*.72;pup=np.hypot((a1)/.42,(a2)/.50)<1;C[pup&(dd>0)]=hx(NE);en_cabeza(v*r+c,tri_(f),C,'ojoL','brillo',gl=.0)
    X1=nor(x_);Wq=lambda a_,b_,k_=1.02:c+(d*np.sqrt(max(0,1-a_*a_-b_*b_))*k_+X1*a_*k_+np.array([0,0,1])*b_*k_)*r
    cab([(*elip(Wq(-.16,.36),E3(.0135,.005,.0165),8,12,giro(0,0,s*24)),'#ffffff'),(*elip(Wq(.24,-.30),E3(.0062,.003,.0075),7,10,giro(0,0,s*24)),'#ffffff'),(*elip(Wq(.02,-.52),E3(.016,.003,.0050),7,10,giro(0,0,s*24)),V3)],'brilloL','luz')
    a=np.linspace(-PI_/2,PI_/2,17);q_=1.07;v2=np.array([[np.sin(x)*q_,-np.cos(x)*np.sin(g)*q_,np.cos(x)*np.cos(g)*q_] for g in np.linspace(np.radians(-60),np.radians(34),7) for x in a]);f2=[(i*17+j,i*17+j+1,(i+1)*17+j+1,(i+1)*17+j) for i in range(6) for j in range(16)];v2=v2@giro(0,s*8,s*22).T;en_cabeza(v2*r+c,tri_(f2),LI,'parL','piel','par')
    G_=[]
    for i,b_ in enumerate(np.linspace(-.75,.95,6)): p=c+np.array([s*np.sin(b_+.6)*1.05,-.35,np.cos(b_+.6)*1.05])*r;dn=nor([s*np.sin(b_+.6),-.5,np.cos(b_+.6)]);G_.append((*tubo(spl([p,p+dn*.016,p+dn*.032+[0,0,.007]],6),lambda t,q:.0042*(1.03-t),m=5)[:2],NE))
    cab(G_[1:],'pestL','pelo');cab([(*elip(pj(E3(s*.070,-.10,.112),-.001),E3(.016,.006,.010),8,12,giro(0,0,s*30)),RS)],'colL','piel')
    # antenas de pluma: raquis con barbas a ambos lados y huesos
    b=E3(s*.036,-.040,.258);L=np.array([b,b+[s*.040,-.030,.075],b+[s*.100,-.030,.140],b+[s*.170,.0,.170]]);k=f'anL{s}';cadena(k,'head',L+O,r=.015,g=.5,k=11,kf=.6,d=.86,c=0);LL=spl(L,30);TT=np.gradient(LL,axis=0);P_=[]
    for i in range(3,29):
        t=nor(TT[i]);n=nor(np.cross(t,[0,-1,0]));l_=.058*np.sin(PI_*np.clip(i/29*.80+.16,0,1))**.8
        for sg in(1,-1): P_.append(pluma1(LL[i],n*sg+t*.55,[0,-1,0],l_,.0060,[OR,CR][i%2],pt=O3,curva=.12,m=5))
    v,f,c_=une([cierra2(P_),(*tubo(LL,lambda t,q:.0062*(1.05-.7*t),m=6)[:2],ON)]);mete('antenaL',v+O,f,c_,'pelo',None,wc=reparte(k,v+O))
Lb=[pj(E3(x,-.14,.103-.016*np.cos(x/.034*1.5)),.002) for x in np.linspace(-.034,.034,11)];cab([(*tubo(spl(Lb,14),lambda t,q:.0046*H_*np.sin(PI_*np.clip(t*.86+.07,0,1))**.6,up=(0,-1,0),m=6)[:2],'#6a3a50')]+[(*tubo([E3(0,-.112,.124)+E3(0,-np.sin(t)*(.004+.0016*t),-.004+np.cos(t)*(.004+.0016*t)) for t in np.linspace(0,8.5,26)],lambda t,q:.0044*(1.05-.5*t),up=(1,0,0),m=6)[:2],LI)],'trompa','piel');v,f=elip(E3(0,-.102,.082),E3(.024,.012,.0065),7,12);en_cabeza(v,tri_(f),C2,'labL','piel','man')
pelusa(V,N,hw(V),lambda q:((q[:,1]>-.045*H_)|(q[:,2]>.228*H_)).astype(float)*(q[:,2]>.02),lambda q:.034,lambda q:np.where((ruido3(q,22,3)>.14)[:,None],hx(C2),np.where((ruido3(q,20,5)>.10)[:,None],hx(LI),hx(CR))),lambda q:np.stack([q[:,0]*2,.6+0*q[:,0],-.9+0*q[:,0]],1),n=300,nom='felpaL',forma=(.6,2.1),cab=True)
for i in range(7): a_=(i-3)/3;b=E3(a_*.050,-.050+.02*abs(a_),.258-.012*abs(a_));gordo([b,b+[a_*.012,-.026,.016],b+[a_*.024,-.044,.006],b+[a_*.030,-.050,-.014]],.026,.014,col=[CR,C3,LI][i%3],pt=C3,n=9,punta=.12,ref=E3(0,0,.15))
# ---- sombrerito de farolera ladeado
hc=E3(-.040,.030,.272);Rh=giro(-10,-20);T8=lambda v:hc+np.asarray(v,float)@Rh.T;v,f=torno([0,0,0],[(-.004,.0),(-.004,.070),(.002,.076),(.006,.070),(.008,.046),(.052,.040),(.058,.036),(.060,.0)],26);c=np.where((v[:,2]>.009)[:,None]&(v[:,2]<.022)[:,None],hx(OR),hx(I2));cab([(T8(v),f,c),(*tubo(T8([[np.sin(t)*.0755,-np.cos(t)*.0755,.002] for t in np.linspace(0,2*PI_,33)]),.0036,up=Rh[:,2],m=6,cap=False)[:2],OR),(*tubo(T8([[np.sin(t)*.0465,-np.cos(t)*.0465,.016] for t in np.linspace(0,2*PI_,29)]),lambda t,q:np.sqrt(1/((np.cos(q)/.003)**2+(np.sin(q)/.0085)**2)),up=Rh[:,2],m=7,cap=False)[:2],TU),(*elip(T8([.016,-.045,.018]),(.010,.006,.012),8,11),LZ)],'sombL','tela')
# ---- alas de terciopelo indigo con ventanas de luz
oc=lambda r:[(r,NE),(r*.86,OR),(r*.66,I2),(r*.46,LZ),(r*.22,L_3)]
for s in(1,-1):
    R=giro(0,0,s*22);alaM(f'aL{s}',espalda(.86,s*.036,.026),R,[(0,-.01),(.05,.14),(.15,.34),(.27,.50),(.40,.56),(.46,.46),(.42,.30),(.35,.15),(.20,.02),(.07,-.05)],(I3,L2,IN,OR),[(.310,.385,oc(.066)),(.165,.170,oc(.032))],LI,ON,s=s,g=.3,festón=8);alaM(f'aM{s}',espalda(.72,s*.036,.018),R,[(0,.01),(.13,.0),(.29,-.06),(.36,-.20),(.33,-.36),(.27,-.54),(.21,-.62),(.185,-.44),(.12,-.28),(.03,-.12)],(I3,L2,IN,OR),[(.245,-.215,oc(.050)),(.235,-.400,[(.022,OR),(.014,LZ)])],LI,ON,s=s,g=.6,festón=7)
# ---- cuello de borra enorme, abrigo largo de farolera entallado con botones, forro turquesa
AB=top(IN,z0=.0,manga=1.66,cuello=-.030,off=lambda Q,c:.015+.010*np.exp(-((bz(c)-1.5)/.25)**2)*(bw(c)>.4)+.018*np.exp(-((bz(c)-.12)/.16)**2)*(bw(c)>.3),arr=1.,dec=.42,sub=1,nom='abrL',forro=T2,sim=dict(frames=14,sobra=.04,rig=12),puno=(TU,.0120,.030),zonas=[(lambda Q,c:np.where((Q[:,1]<cw0)&(bw(c)<.4),.030-np.abs(Q[:,0]),-1),T2),(lambda Q,c:np.where((Q[:,1]<cw0)&(bw(c)<.4),.0040-np.abs(np.abs(Q[:,0])-.030),-1),OR),(lambda Q,c:np.where(bw(c)<.4,.0030-np.abs(np.abs(Q[:,0])-.095-.03*np.cos((Q[:,2]-Z(.4))*9)),-1),I2)])
botonera(AB,(.78,.62,.46,.30,.14),(.050,-.050),r=.0105,col=OR,alza=.004);[voluta(AB,z,s*.072,.016,s=s,v=v_,col=OR,g=.0030) for s in(1,-1) for z,v_ in((.70,1),(.38,-1))]
P_=[]
for f_,(r_,zz_,l_,w_,n_f,cae) in enumerate(((.140,.950,.120,.026,26,-.9),(.124,1.005,.115,.025,24,-.62),(.106,1.055,.100,.023,22,-.30),(.088,1.095,.080,.020,20,.05))):
    for i in range(n_f): a_=(i+.5*(f_%2))/n_f*2*PI_;o=np.array([np.sin(a_),-np.cos(a_)*.86,0]);b=np.array([o[0]*(r_+.030*abs(o[0])),yn+.006+o[1]*r_,Z(zz_)+.020*abs(o[0])]);P_.append(pluma1(b,o*.9+[0,0,cae+.16*np.sin(i*2.3)],[o[0]*.5,o[1]*.5,1.],l_*(1+.14*np.sin(i*1.7)),w_,[CR,C3,C2][(i+f_)%3],pt=[C3,LI,C3][(i*2+f_)%3],curva=.16,tp=.66))
v,f,c=cierra2(P_);fijo([(v,f,c)],{'spine01':.85,'neck01':.15},'borraL','pelo')
cinto(.20,I2,off=.022,alto=.018,g=.0080,heb='redonda',heb_col=OR)
fd=lambda t,a,v:np.where((t>.95)[:,None],hx(OR),np.where((t>.88)[:,None],hx(TU),np.where((np.hypot((((np.degrees(a)/17)+.5*np.floor(t*7))%1)-.5,((t*7)%1)-.5)<.085)[:,None],hx(LZ),hx(IN))));falda(.16,.86,.15,fd,ang=(14,346),off=.022,nc=12,seg=4,n='abf',filas=38,forro=T2,nt=22,tabla=.008,r=.05)
# ---- pertiga con farol y chispero a la cintura; polillitas de luz alrededor
b=elipse(.18,.050)(1.35);cadena('faL','pelvis',np.array([b,b-[-.02,0,.08],b-[-.03,0,.20]]),r=.05,g=7,k=8,kf=.6,d=.88,c=64);c=b+[.045,-.012,-.170];v0=[]
v,f,k_=une([(*torno(c,[(-.080,.0),(-.079,.030),(-.066,.044),(-.058,.044),(-.056,.034)],8),ON),(*torno(c,[(-.056,.034),(-.050,.036),(.020,.044),(.026,.044)],8,cap=False),L_3),(*torno(c,[(.024,.050),(.032,.052),(.056,.028),(.066,.014),(.076,.012),(.080,.0)],8),ON),(*elip(c+[0,0,-.018],(.017,.017,.027),9,12),LZ),(*tubo([c+[np.sin(q)*.018,0,.092+np.cos(q)*.018] for q in np.linspace(0,2*PI_,17)],.0042,up=(0,1,0),m=6,cap=False)[:2],OR),(*tubo([b,c+[0,0,.108]],.0045,m=5)[:2],K2)]+[(*tubo([c+[np.cos(q)*.0365,np.sin(q)*.0365,-.056],c+[np.cos(q)*.0455,np.sin(q)*.0455,.026]],.0046,m=6)[:2],OR) for q in np.arange(8)*PI_/4]);mete('farol',v,f,k_,'luz',None,wc=reparte('faL',v))
b=elipse(.18,.046)(-1.25);fijo([(*tubo(spl([b+[0,.02,.06],b+[-.012,.0,-.10],b+[-.018,-.010,-.30],b+[-.020,-.014,-.42]],14),.0075,m=7)[:2],CU),(*torno(b+[-.020,-.015,-.43],[(-.020,.0),(-.018,.011),(.010,.012),(.014,.007)],10),OR),(*tubo(spl([b+[-.018,-.012,-.37],b+[-.018,-.050,-.38],b+[-.018,-.060,-.41]],8),.0050,m=6)[:2],ON)]+[(*torno(b+[-.006*i,.010-.006*i,.04-.09*i],[(-.006,.0098),(.006,.0098)],10,cap=False),OR) for i in range(3)],'spine05','pertiga','plas')
# ---- medias rayadas, botines, guantes de felpa y chispas
pant(NE,z1=.10,t1=1.95,off=.004,sim=None,arr=.2,dec=.6,sub=1,nom='medL',zonas=[(lambda Q,c:.010-np.abs((pz(c)*8)%1-.5)*.05,I3)]);funda2('p',1.50,1.96,.012,I2,nom='botL',dec=.5,sub=1,suav=4,mat='brillo',alto_=(OR,.0070,.013,'metal'));calza(I2,NE,punta=TU,talon=OR,vira=OR,cordon=OR,cana=.060,alto=.022,ancho=.98,taco=.020,afila=.3,mat='brillo')
Vc,Tc,Nc,wc_=cuerpo_t(1);X['unas']=LI
for i,(x,y,z,k) in enumerate(((.30,-.10,.52,1),(-.32,-.05,.70,-1),(.24,.10,1.06,1))):
    p=np.array([x,y,Z(z)]);kk=f'ch{i}';cadena(kk,'spine01',np.array([p,p+[0,0,.03],p+[0,0,.07]]),r=.01,g=-1,k=4,kf=.4,d=.9,c=0);P_=[pluma1(p,[s*1.,.1,.55*w],[0,-1,0],.034,.011,O3,pt=LZ,curva=.1,m=5) for s in(1,-1) for w in(1,-.4)];v,f,c=une([cierra2(P_),(*elip(p,(.006,.006,.011),7,9),LZ)]);mete('chispa',v,f,c,'luz',None,wc=reparte(kk,v))
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=CR)
