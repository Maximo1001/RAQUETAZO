cuerpo('bao',g='m',mus=.35,peso=.75,pier=-.60,hom=.05,cint=-.5,H=.370,piel='#c8532a',piel2='#8a2e1c',mano=.9,baj=.05)
RJ,R2,R3,CR,C2,NE,N2,N3,BL,B2,AZ,A2,A3,RO,O2,OR,ON,MD,M2,M3,VE,V2,ME,M4,NA='#c8532a','#8c321e','#ec8644','#fdf0dc','#e4c8a4','#2c1c22','#48303a','#6c4c54','#fdf9f0','#dcd4de','#2c3f80','#1a2650','#5c7cc0','#dc3a34','#96222a','#f0bc44','#a8741e','#d8a860','#a87638','#f0d090','#5cae50','#30743c','#c4cede','#7884a0','#f08a3a'
H_=HC/.30;yn=bon('neck01')[1];rg=np.random.default_rng(6)
# ---- cabeza de panda rojo: careta blanca, lagrimas rojizas, cejas claras, hocico corto
def colB(u,C):
    x,y,z=np.abs(u[:,0]),u[:,1],u[:,2];q=ruido3(u*H_,18,4);C=C.copy();j=np.abs(C-hx(RJ)).sum(1)<.2;C[j&(q>.26)]=hx(R3);C[j&(q<-.30)]=hx(R2)
    mof=(np.hypot((x-.100)/.046,(z-.108)/.040)<1.)&(y<.03);ce=(np.hypot((x-.056)/.030,(z-.250)/.015)<1.)&(y<.0);C[mof|ce]=hx(CR);la=(np.abs(x-(.066+.24*(.160-z)))<.0120)&(z<.150)&(z>.070)&(y<-.02);C[la]=hx(R2);C[(z<.050)&(y<.02)]=hx(NE);return C
E3,V,N,pj,pm,H_=carita(RJ,CR,cr=(.138,.118,.114),moz=(-.104,.108,.054,.046,.040),par=.026,moj=.058,col=colB,nar=(.0185,.0135,NE),nz=.024,ojo=(.0590,-.0900,.1880,.0390),ok=dict(iris='#4a2616',iris2='#9a5a2c',sube=.66,parp=R2,parp2=RJ,ceja=4),rub='#ff9a80',sonr=.022,abre=0)
for s in(1,-1):
    orejaT(f'orB{"d" if s>0 else "i"}',E3(s*.084,.020,.222),[s*.62,.08,.80],[s*.25,-1,.05],.098*H_,.052*H_,CR,NE,pf=lambda t:(1-t**2.4)**.6*.98+.02,hueco=.50,borde=CR,cad=1)
    for j in range(4): b=E3(s*(.092+.006*j),-.006,.236+.004*j);gordo([b,b+[s*.006,-.026,.020],b+[s*(.014+.010*j),-.030,.052-.008*j]],.020,.010,col=CR,pt=BL,n=7,punta=.15,ref=b+[0,.1,0])
    for j in range(5): b=pj(E3(s*(.122-.003*j),-.045+.020*j,.122-.016*j));o=nor([s,-.25+.2*j,-.45]);gordo([b-o*.010,b+o*.024,b+o*.050-[0,0,.010]],.036,.017,col=[CR,R3,RJ][j%3],pt=CR,n=7,punta=.15,ref=E3(0,0,.12))
    cab([(*tubo(spl([pj(E3(s*.026,-.17,.106-.006*k)),E3(s*(.080+.010*k),-.140+.010*k,.112-.018*k),E3(s*(.150+.008*k),-.100+.014*k,.116-.034*k)],8),lambda t,q:.0021*(1.05-t),m=4)[:2],BL) for k in range(3)],'bigoB','pelo');cab([(*elip(pj(E3(s*.094,-.10,.108),-.001),E3(.015,.006,.010),7,10,giro(0,0,s*30)),'#ffb49c')],'colB_','piel')
# ---- gorro de papel plisado con banda, y cinta de rayon anudada
hc=E3(0,.016,.244);Rh=giro(-7,-6);T8=lambda v:hc+np.asarray(v,float)@Rh.T;n_=72;a=np.linspace(0,2*PI_,n_,endpoint=False);pl=1+.040*np.where(np.arange(n_)%4<2,1,-.4);AC=[]
PF=[(.014,.112,0),(.040,.124,1),(.070,.146,1),(.100,.152,1),(.122,.136,1),(.134,.096,.6),(.134,.050,.2),(.130,.0,0)];VV=np.concatenate([np.stack([np.sin(a)*r*(1+(pl-1)*w)+.024*(z-.03),-np.cos(a)*r*(1+(pl-1)*w)*1.02,np.full(n_,z)-.020*np.sin(a+.5)*(z>.06)],1)*H_ for z,r,w in PF]);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(7) for j in range(n_)];AC.append((T8(VV),F_,np.where(np.tile(np.arange(n_)%4==2,8)[:,None],hx(B2),hx(BL))))
v,f=torno([0,0,0],[(-.034*H_,.108*H_),(-.030*H_,.114*H_),(.020*H_,.116*H_),(.026*H_,.110*H_)],44,None,sy=1.03,cap=False);cc=np.where((np.abs(v[:,2]+.005*H_+.010*H_*np.sin(np.arctan2(v[:,0],-v[:,1])*14))<.0042*H_)[:,None],hx(BL),hx(AZ));AC.append((T8(v),f,cc));AC+=[(*tubo(T8([[np.sin(q)*.1165*H_,-np.cos(q)*.1165*1.03*H_,z*H_] for q in np.linspace(0,2*PI_,49)]),.0050,up=Rh[:,2],m=6,cap=False)[:2],RO) for z in(-.032,.022)];cab(AC,'gorroB','tela')
p=T8([0,-.124*H_,-.004*H_]);v,f=placa(np.zeros(3),[(np.sin(t)*.026,np.cos(t)*.026) for t in np.linspace(0,2*PI_,19)[:-1]],.005);AC=[(v+p,f,RO),(*tubo([p+[np.cos(q)*.016,-.008,-.002+np.sin(q)*.013] for q in np.linspace(PI_,2*PI_,11)],.0042,up=(0,-1,0),m=6)[:2],BL),(*tubo([p+[-.017,-.008,-.002],p+[.017,-.008,-.002]],.0036,up=(0,-1,0),m=6)[:2],BL)]+[(*tubo([p+[x+.0022*np.sin(z*600),-.008,z] for z in np.linspace(.004,.018,7)],.0018,m=4)[:2],BL) for x in(-.008,0,.008)];cab(AC,'chapaB','brillo')
# ---- casaca happi añil con olas, camiseta, mangas remangadas, hachimaki en el brazo
TI=top(BL,z0=.0,manga=.2,cuello=-.018,off=.012,arr=.6,dec=.5,sub=1,nom='camB',oculta=[lambda Q,c:np.where(Q[:,1]>cw0,.1,np.abs(Q[:,0])-.12)])
pan=lambda Q,c:.026+.046*np.exp(-((c['z']-.34)/.32)**2)*np.clip(-(Q[:,1]-cw0)/.1+.2,0,1)*(bw(c)<.4)
def ola(Q,c,k):
    x=np.arctan2(Q[:,0],-(Q[:,1]-cw0))*.17;fz=(Q[:,2]-Z(-.06))/.042;f_=np.floor(fz);xx=((x/.074+.5*(f_%2))%1-.5)*.074;d=np.hypot(xx,(fz-f_)*.042-.0);return np.where((bw(c)<.45)&(Q[:,2]<Z(.34)),k-np.abs((d%.0125)-.00625),-1)
HP=top(AZ,z0=-.06,manga=1.12,cuello=-.030,off=lambda Q,c:pan(Q,c)+.030*np.clip(bz(c)/1.1,0,1)*(bw(c)>.35),abre=lambda z:.052+.040*suave((z-.4)/.5),arr=1.2,dec=.36,sub=1,nom='happi',forro=A2,sim=dict(frames=16,sobra=.05,rig=10),puno=(BL,.0100,.018),zonas=[(lambda Q,c:ola(Q,c,.0022),BL),(lambda Q,c:np.where(bw(c)>.4,.040-np.abs(bz(c)-.98),-1),RO)],frente_=(BL,.0110,.026))
R=giro(0);p,n1,_=sobre_prenda(HP,espalda(.72,0,.06));p=np.asarray(p)+[0,.004,0];v,f=placa(np.zeros(3),[(np.sin(t)*.070,np.cos(t)*.070) for t in np.linspace(0,2*PI_,27)[:-1]],.005);cose(HP,[(v*[1,-1,1]+p,[q[::-1] for q in f],RO),(*tubo([p+[np.cos(q)*.046,.009,-.006+np.sin(q)*.038] for q in np.linspace(PI_,2*PI_,15)],.0085,up=(0,1,0),m=7)[:2],BL),(*tubo([p+[-.050,.009,-.006],p+[.050,.009,-.006]],.0070,up=(0,1,0),m=7)[:2],BL)]+[(*tubo([p+[x+.006*np.sin(z*210),.009,z] for z in np.linspace(.010,.050,9)],.0042,m=5)[:2],BL) for x in(-.024,0,.024)],nom='bolB',mat='tela')
PT=parche(TI,lambda Q,c:np.minimum(.092-np.abs(Q[:,0]),Z(.86)-Q[:,2])*(Q[:,1]<cw0)-(Q[:,1]>=cw0),.010,BL,nom='petoB',canto=RO,rc=.0050)
p,n1,_=sobre_prenda(TI,frente(.66,0,.05));p=np.asarray(p)+[0,-.014,0];v,f=placa(np.zeros(3),[(np.sin(t)*.036,np.cos(t)*.036) for t in np.linspace(0,2*PI_,23)[:-1]],.004);cose(TI,[(v+p,f,RO),(*tubo([p+[np.cos(q)*.022,-.006,-.004+np.sin(q)*.018] for q in np.linspace(PI_,2*PI_,13)],.0055,up=(0,-1,0),m=6)[:2],BL),(*tubo([p+[-.024,-.006,-.004],p+[.024,-.006,-.004]],.0046,up=(0,-1,0),m=6)[:2],BL)]+[(*tubo([p+[x+.004*np.sin(z*330),-.006,z] for z in np.linspace(.005,.026,8)],.0026,m=4)[:2],BL) for x in(-.011,0,.011)],nom='bordB',mat='tela')
# ---- mandil blanco con peto, manchas y bordado; paño, cucharon, palillos y especias al cinto
md=lambda t,a,v:np.where((t>.93)[:,None],hx(RO),np.where((np.abs(np.abs(np.degrees(a))-68)<3)[:,None],hx(RO),np.where((ruido3(v,13,5)>.46)[:,None],hx('#f4d8a0'),hx(BL))))
falda(.24,.42,.070,md,ang=(-80,80),off=.098,nc=9,seg=3,n='manB',filas=22,nt=0,r=.045,forro=B2);cinto(.24,RO,off=.098,alto=.018,g=.0100,mat='tela')
b=elipse(.24,.112)(.95);R=giro(8,12);cadena('cuc','pelvis',np.array([b,b-[0,0,.10],b-[0,0,.24]]),r=.035,g=8,k=9,kf=.6,d=.86,c=64);v,f,k_=une([(*tubo(spl([b+[0,-.010,.05],b+[.004,-.012,-.06],b+[.012,-.012,-.17]],10),.0075,m=8)[:2],MD),(*torno(b+[.012,-.030,-.200],[(-.034,.0),(-.030,.024),(-.014,.040),(.004,.045),(.006,.041),(-.010,.034),(-.020,.0)],18,giro(28)),ME),(*tubo([b+[0,-.010,.05]+np.array([np.sin(q)*.010,0,.010-np.cos(q)*.010]) for q in np.linspace(0,2*PI_,11)],.003,m=5,cap=False)[:2],ME)]);mete('cucharon',v,f,k_,'metal',None,wc=reparte('cuc',v))
b=elipse(.24,.110)(-.85);cinta('panB','spine05',[b+[0,0,.01],b+[-.006,-.020,-.10],b+[-.010,-.026,-.22]],lambda t:.036,lambda t,a,v:np.where((np.abs(((t*5)%1)-.5)<.14)[:,None],hx(RO),hx(BL)),th=.20,seg=3,g=7,k=8,c=64,up=(0,-1,0),nn=14)
q0=elipse(.24,.114);G_=[]
for a,k in((-1.45,RO),(-1.75,VE)): q=q0(a);G_+=[(*torno(q+[0,0,-.020],[(-.034,.0),(-.032,.020),(.018,.020),(.026,.012),(.034,.012)],12),k),(*torno(q+[0,0,.018],[(-.004,.014),(.012,.014),(.014,.0)],12),NE),(*torno(q+[0,0,-.026],[(-.010,.0206),(.010,.0206)],12,cap=False),CR)]
q=q0(1.6);G_+=[(*torno(q+[0,0,-.02],[(-.05,.0),(-.048,.024),(.030,.026),(.032,.022),(.0,0)],14),MD)]+[(*tubo([q+[x,y,-.04],q+[x*2.6,y*2.4-.006,.085]],.0042,m=6)[:2],k) for x,y,k in((-.008,.0,RO),(.002,-.006,RO),(.010,.006,NE))];fijo(G_,'spine05','especB','brillo')
# ---- torre de vaporeras de bambu a la espalda con bollitos
b=espalda(.66,0,.150);hT={'spine01':.3,'spine02':.45,'spine03':.25};L=[]
for i in range(3):
    c=b+[0,0,-.155+.098*i];r=.128-.004*i;v,f=torno(c,[(-.040,.0),(-.040,r),(.040,r),(.040,r-.012),(.010,r-.014),(.010,.0)],30);a_=np.arctan2(v[:,0],v[:,1]);k_=np.where((np.abs(((a_/(2*PI_)*30)%1)-.5)<.10)[:,None],hx(M2),hx(MD));L.append((v,f,k_));L+=[(*tubo([c+[np.cos(q)*(r+.003),np.sin(q)*(r+.003),z] for q in np.linspace(0,2*PI_,37)],.0058,up=(0,0,1),m=6,cap=False)[:2],M2 if z<0 else M3) for z in(-.034,.034)]
c=b+[0,0,.140];tp=[]
for x,y in((-.056,-.03),(.052,-.036),(.0,.050),(-.004,-.002)):
    p=c+[x,y,-.050];n_=20;v,f=torno(p,[(-.028,.0),(-.026,.036),(.0,.046),(.022,.036),(.036,.012),(.042,.005),(.046,0)],n_);a_=np.arctan2(v[:,0]-p[0],v[:,1]-p[1]);v=v+np.stack([np.sin(a_),np.cos(a_),0*a_],1)*(.0035*np.cos(a_*9+(v[:,2]-p[2])*60)*(v[:,2]>p[2]))[:,None];L.append((v,f,np.where((v[:,2]>p[2]+.036)[:,None],hx(C2),hx(BL))));L.append((*elip(p+[0,-.030,.016],(.006,.004,.004),4,6),RO))
Rt=giro(-24,10);c=b+[0,.034,.205];v,f=torno(c,[(-.012,.126),(.010,.128),(.022,.110),(.034,.050),(.038,.0)],30,Rt);L+=[(v,f,np.where((np.abs(((np.arctan2(v[:,0]-c[0],v[:,1]-c[1])/(2*PI_)*26)%1)-.5)<.12)[:,None],hx(M2),hx(M3))),(*tubo([c+Rt@np.array([np.cos(q)*.014,0,.040+np.sin(q)*.014]) for q in np.linspace(0,PI_,9)],.006,m=6)[:2],M2)];fijo(L,hT,'vaporera','plas')
fijo([(*tubo(spl([b+[s*.110,-.040,.14],b+[s*.135,.0,.0],b+[s*.110,-.040,-.18]],9),.0095,m=7)[:2],O2) for s in(1,-1)],hT,'cuerdaV','tela')
for s in(1,-1): correa((TI,HP),[espalda(.98,s*.100,.05),[s*.112,yn+.0,Z(1.12)],frente(.92,s*.118,.06),frente(.62,s*.128,.08),frente(.36,s*.170,.08),espalda(.36,s*.13,.05)],.0080,O2,alto=.0165,alza=.010,cier=False,n=38,nom='corB')
k='vap';p=b+[-.02,.0,.170];cadena(k,'spine01',np.array([p,p+[.01,.0,.07],p+[-.01,.0,.15]]),r=.01,g=-2,k=4,kf=.4,d=.88,c=0);v,f,c_=une([(*tubo(spl([p+[x,y,0],p+[x+.022,y,.050],p+[x-.012,y,.095],p+[x+.010,y,.140+z]],14),lambda t,q:.0135*np.sin(PI_*np.clip(t*.92+.05,0,1))+.0008,m=7)[:2],BL) for x,y,z in((-.045,.0,.0),(.040,.01,.02),(.0,.04,.01))]);mete('vaporB',v,f,c_,'plas',None,wc=reparte(k,v))
# ---- cola anillada enorme, brazos negros de pelo, pantalon ancho, zuecos
an=lambda t:CR if (t*7)%1<.40 else RJ if t<.90 else NE
colaT([[0,.0,-.04],[.02,.150,-.10],[.09,.310,-.04],[.18,.400,.12],[.22,.400,.30]],.098,an,n='colaB',nm=150,l=.105,w=.030,g=.6,k=11,seg=5)
pelajeC(lambda Q,c,b,p:((b>.95)&(b<2.02)),(NE,N2,N3),tam=.034,n=260,nom='pelBr');X['unas']=NE;garras(N2,.018)
funda2('b',1.00,9,.0025,NE,nom='pielB',suav=1,sub=0,dec=.7,mat='pelo');funda2('p',1.5,2.0,.004,NE,nom='pielPB',suav=1,sub=0,dec=.7,mat='pelo')
pant(A2,z1=.10,t1=1.62,off=.024,ancho=(.9,.6,.030),sim=dict(frames=14,sobra=.06,rig=9),arr=1.1,dec=.42,sub=1,nom='panB2',bajo=(O2,.0085,.015),zonas=[(lambda Q,c:np.where((np.abs(((Q[:,0]/.030)%1)-.5)<.05)&(pz(c)>.1),.01,-1),A3)])
huellaP(NE,N2,'#e8dcc8',anc=1.10,largo=1.0,garra=.008)
for s in 'LR': 
    q=P[cuer][(wf[s][cuer]>.5)];cx=q[:,0].mean()+(1 if s=='L' else -1)*.004;yb=bon('foot.'+s)[1];z_=q[:,2].min();fijo([(*caja([cx,yb-.045,z_-.006],(.056,.120,.010),None,.3),MD),(*caja([cx,yb-.100,z_-.026],(.054,.014,.016),None,.2),M2),(*caja([cx,yb+.015,z_-.026],(.054,.014,.016),None,.2),M2),(*tubo(spl([[cx-.056,yb-.030,z_+.004],[cx-.030,yb-.066,z_+.070],[cx,yb-.100,z_+.058],[cx+.030,yb-.066,z_+.070],[cx+.056,yb-.030,z_+.004]],15),.0105,m=8)[:2],RO)],{'foot.'+s:1},'geta','plas')
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=RJ)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'bao')
