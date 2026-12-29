cuerpo('mico',g='m',edad=.7,mus=.35,peso=.45,pier=-.45,hom=.05,cint=-.2,H=.345,piel='#d8604a',piel2='#94342e',mano=.8,baj=.05)
GR,G2,G3,G4,RJ,R2,R3,AZ,A2,A3,A4,BL,B2,CR,NE,AM,A5,NA,MD,M2,OR,VE,RO='#bcb4b0','#8a8288','#e4dcd4','#5e5864','#ee8266','#c25a4c','#ffb096','#3a72c0','#20427e','#74a8ea','#162a54','#fdfaf4','#d8d2dc','#f4e8d0','#241c26','#ffd23c','#e89a1c','#f08030','#c89454','#8a5a30','#f0be4a','#5a9c5c','#d83c44'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.36);yn=bon('neck01')[1];rg=np.random.default_rng(2)
# ---- cabeza de macaco: careta roja en corazon, arco de cejas, hocico ancho, arrugas de anciano, ojos risueños
e=Esc(.0056);e.elip(E3(0,.018,.172),E3(.110,.114,.102),GR,k=.03).elip(E3(0,-.060,.166),E3(.080,.052,.070),RJ,k=.03).elip(E3(0,-.092,.112),E3(.058,.044,.044),RJ,k=.035).elip(E3(0,.020,.070),E3(.086,.084,.070),GR,k=.05)
e.cap([E3(-.074,-.084,.206),E3(-.036,-.106,.216),E3(0,-.102,.210),E3(.036,-.106,.216),E3(.074,-.084,.206)],[.010*H_,.015*H_,.012*H_,.015*H_,.010*H_],RJ,k=.014)
for s in(1,-1): e.elip(E3(s*.060,-.074,.138),E3(.030,.030,.026),RJ,k=.022);e.elip(E3(s*.040,-.100,.180),E3(.026,.024,.023),RJ,k=.010).resta()
e.cap([E3(0,-.110,.182),E3(0,-.126,.150)],[.0085*H_,.013*H_],RJ,k=.012);[e.elip(E3(s*.0095,-.139,.143),E3(.0052,.006,.0042),NE,k=.003).resta() for s in(1,-1)]
e.elip(E3(0,.0,.150),E3(.112,.100,.090),RJ if 0 else GR,k=.04)
V,Tq=e.malla(6800);N=norm_(V,Tq);C=e.colores(V,.008);u=V/H_;x,y,z=np.abs(u[:,0]),u[:,1],u[:,2]
car=(y<-.030)&(np.hypot(x/.082,(z-.150)/.088)<1.)&~((x<.014)&(z>.212));C[:]=hx(GR);C[car]=hx(RJ);C[car&(ruido3(V,22,3)>.28)]=hx(R3);C[car&(np.hypot((x-.040)/.031,(z-.178)/.028)<1)]=hx(R2);C[(y<-.06)&(z<.108)&(np.hypot(x/.060,(z-.100)/.045)<1)]=hx(R3);en_cabeza(V,Tq,C,'macaco','piel');tr=cKDTree(V);pj=lambda p,o=.002:(lambda i:V[i]+N[i]*o)(tr.query(p)[1]);gestos(man=E3(0,-.040,.096),par=E3(0,-.100,.180))
Lb=[pj(E3(x_,-.17,.106-.018*np.cos(x_/.052*1.5)),.002) for x_ in np.linspace(-.052,.052,13)];cab([(*tubo(spl(Lb,24),lambda t,q:.0046*H_*np.sin(PI_*np.clip(t*.86+.07,0,1))**.5,up=(0,-1,0),m=6)[:2],'#6a1c22')],'bocaM','piel');v,f=elip(E3(0,-.106,.080),E3(.036,.024,.014),9,16);en_cabeza(v,tri_(f),R3,'labioM','piel','man');cab([(*elip(E3(0,-.112,.092),E3(.030,.016,.008),8,14),'#6a1c22')],'bocaM2','piel')
for s in(1,-1):
    cab([(*elip(E3(s*.0410,-.0900,.1800),E3(.030,.026,.027),10,16),R3)],'parpM','piel');cab([(*tubo(spl([E3(s*(.041+x_),-.1190+.30*abs(x_)+.10*x_*0,.1800+.0140-26*x_*x_) for x_ in np.linspace(-.026,.026,9)],16),lambda t,q:.0052*H_*np.sin(PI_*np.clip(t*.84+.08,0,1))**.6,up=(0,-1,0),m=7)[:2],'#4a1a20')],'risaM','plas');cab([(*elip(pj(E3(s*.070,-.09,.136),-.001),E3(.017,.008,.011),7,12,giro(0,0,s*26)),'#ff8a80')],'colorM','plas')
    G_=[(*tubo(spl([pj(E3(s*(.066+.006*k),-.09,.186-.012*k)),pj(E3(s*(.078+.004*k),-.07,.186-.014*k)),pj(E3(s*(.086+.003*k),-.05,.190-.020*k))],7),lambda t,q:.0032*np.sin(PI_*np.clip(t*.8+.1,0,1)),m=5)[:2],R2) for k in range(0)]+[(*tubo(spl([pj(E3(s*.028,-.14,.150)),pj(E3(s*.050,-.13,.132)),pj(E3(s*.062,-.12,.108))],8),lambda t,q:.0036*np.sin(PI_*np.clip(t*.8+.1,0,1)),m=5)[:2],R2)];cab(G_,'arrugaM','piel')
    b=E3(s*.108,.010,.160);cab([(*elip(b,E3(.018,.030,.034),10,14,giro(0,s*8)),R2),(*elip(b+E3(s*.008,-.010,0),E3(.012,.020,.024),8,12),R3)],'orejaM','piel')
    for j in range(6): b=E3(s*(.016+.012*j),-.108+.0022*j*j*.8,.226+.010*np.sin(j*.6));gordo([b+[0,.008,-.004],b+[s*.008,-.016,.014],b+[s*(.020+.006*j),-.022,.020-.010*j],b+[s*(.030+.009*j),-.018,.004-.018*j]],.020,.012,col=BL if j%2 else G3,pt=BL,n=9,punta=.12,ref=b+[0,.1,0])
# melena de patriarca en abanico alrededor de la careta, y perilla larga
P_=[]
for f_,(r_,y,l_,w_,n_f) in enumerate(((.100,-.034,.075,.017,30),(.106,-.004,.080,.018,28),(.104,.030,.080,.018,24))):
    for i in range(n_f):
        a_=(i+.5*(f_%2))/n_f*2*PI_;o=np.array([np.sin(a_),0,np.cos(a_)]);
        if f_==0 and abs(((a_+PI_)%(2*PI_))-PI_)>2.55: continue
        b=E3(o[0]*r_*.98,y,.158+o[2]*r_*.96);P_.append(pluma1(b,o*.85+[0,.38,-.10],[0,-1,.1],l_*(1+.2*np.sin(i*2.3)+.25*(o[2]<-.2)),w_,[GR,G3,G2][(i+f_)%3],pt=[BL,BL,G3][(i+f_)%3],curva=-.12,tp=.60))
v,f,c=cierra2(P_);cab([(v,f,c)],'melenaM','pelo')
for i,(x_,l_) in enumerate(((0,.150),(-.022,.120),(.022,.125),(-.040,.09),(.040,.09))): b=E3(x_,-.110+abs(x_)*.4,.070);gordo([b,b+[x_*.2,-.024,-l_*.35],b+[x_*.3,-.022,-l_*.7],b+[x_*.1,-.004,-l_]],.036,.022,col=[BL,G3,G3,GR,GR][i],pt=BL,n=12,punta=.08,ref=E3(0,.1,.1))
pelusa(V,N,hw(V),lambda q:((q[:,1]>.0*H_)&(q[:,2]>.03)).astype(float),lambda q:.036,lambda q:np.where((ruido3(q,22,3)>.12)[:,None],hx(G2),hx(GR)),lambda q:np.stack([q[:,0]*2,.5+0*q[:,0],-.9+0*q[:,0]],1),n=200,nom='pelM',forma=(.6,2.2),cab=True)
# ---- toalla doblada en la cabeza con patito de goma, vapor
hc=E3(0,.0,.262);Rh=giro(-7,3);T8=lambda v:hc+np.asarray(v,float)@Rh.T;AC=[]
for i,(z_,w_,d_) in enumerate(((.012,.094,.074),(.034,.092,.072),(.055,.090,.070))): v,f=caja([0,0,0],E3(w_,d_,.0125),None,.55);v=v+np.stack([0*v[:,0],0*v[:,0],-.9*v[:,0]**2-.7*v[:,1]**2+z_*H_],1);AC.append((T8(v),f,np.where((np.abs(np.abs(v[:,0])-.062*H_)<.011)[:,None],hx(AZ),hx([BL,'#f0f0fa',BL][i]))))
AC+=[(*tubo([T8([s*.093*H_,y_,.034*H_]),T8([s*.100*H_,y_*1.02,.006*H_])],.0042,m=5)[:2],BL if i%2 else AZ) for s in(1,-1) for i,y_ in enumerate(np.linspace(-.066,.066,11)*H_)];cab(AC,'toallaM','tela')
p=T8([.006,-.012,.072*H_]);D9=lambda x,y,z:p+Rh@(np.array([x,y,z]));e=Esc(.0036);e.elip(D9(0,.006,.022),[.031,.038,.022],AM,k=.01).elip(D9(0,-.016,.056),[.021,.021,.021],AM,k=.012).cap([D9(0,.036,.026),D9(0,.054,.044)],[.012,.004],AM,k=.012)
for s in(1,-1): e.elip(D9(s*.029,.010,.026),[.007,.022,.013],A5,k=.004)
v,f=e.malla(1500);cab([(v,[tuple(t) for t in f],e.colores(v,.002)),(*elip(D9(0,-.040,.053),(.012,.012,.0045),7,12),NA),(*elip(D9(0,-.038,.049),(.010,.009,.0035),6,10),'#c85a1c')]+[(*elip(D9(s*.0115,-.032,.063),(.0042,.0036,.0050),6,8),NE) for s in(1,-1)]+[(*elip(D9(s*.0110-.001,-.0355,.0650),(.0014,)*3,4,5),BL) for s in(1,-1)],'patito','brillo')
k='vaM';p=E3(.0,.03,.330);cadena(k,'head',np.array([p,p+[.01,.0,.07],p+[-.01,.0,.15]])+O,r=.01,g=-2,k=4,kf=.4,d=.88,c=0);v,f,c=une([(*tubo(spl([p+[x_,y_,-.03],p+[x_+.020,y_,.020],p+[x_-.014,y_,.062],p+[x_+.008,y_,.105+z_]],14),lambda t,q:.0125*np.sin(PI_*np.clip(t*.92+.05,0,1))+.0008,m=7)[:2],BL) for x_,y_,z_ in((-.070,.0,.0),(.078,.02,.03))]);mete('vaporM',v+O,f,c,'plas',None,wc=reparte(k,v+O))
# ---- yukata azul con olas y peces, cuello cruzado, toalla al hombro, faja con abanico y cubito de madera
PE=[(-.13,.62,1),(.12,.80,-1),(.14,.30,1),(-.10,.22,-1)]
def oz(Q,c,k): x=np.where(bw(c)<.45,np.arctan2(Q[:,0],-(Q[:,1]-cw0))*.17,Q[:,1]);fz=(Q[:,2]-Z(-.2))/.050;f_=np.floor(fz);xx=((x/.088+.5*(f_%2))%1-.5)*.088;d=np.hypot(xx,(fz-f_)*.050);return k-np.abs((d%.0148)-.0074)
YK=top(AZ,z0=-.02,manga=1.02,cuello=-.044,pico=.13,pw_=.085,off=lambda Q,c:.018+.030*np.clip(bz(c)/1.1,0,1)*(bw(c)>.35),arr=1.2,dec=.34,sub=1,nom='yukata',forro=A2,sim=dict(frames=16,sobra=.05,rig=10),puno=(BL,.0085,.015),zonas=[(lambda Q,c:np.where(bw(c)<.45,.0052-np.abs(Q[:,2]-Z(.30)-.016*np.abs(np.sin(np.arctan2(Q[:,0],-(Q[:,1]-cw0))*5))),-1),BL),(lambda Q,c:np.where(bw(c)<.45,Z(.30)+.016*np.abs(np.sin(np.arctan2(Q[:,0],-(Q[:,1]-cw0))*5))-Q[:,2],-1),A2),(lambda Q,c:np.where(bw(c)>.4,(.05-np.abs(bz(c)-.86))*.3,-1),A2)])
for j,(k_,dx,al) in enumerate(((BL,.0,.012),(A4,.015,.007))):
    for s in(1,-1): L=[[s*(.074+dx),yn+.036,Z(1.13)],[s*(.084+dx),yn-.030,Z(1.07)],frente(.80,s*(.056+dx),.04),frente(.52,s*(.004+dx),.05)]+([frente(.30,s*(-.050+dx),.05)] if s<0 else []);costura(YK,L,.0080,k_,alto=.0145,alza=al,nom='cueM',n=24)
mg=lambda t,u,v:np.where((t>.90)[:,None],hx(BL),np.where((np.abs(np.hypot(((t*5)%1)-.5,((u*3+.5*np.floor(t*5))%1)-.5)-.30)<.07)[:,None],hx(A3),hx(AZ)));mangaG(mg,t0=.80,t1=1.52,r0=.058,r1=.070,cae=.15,forro=A2,canto=BL,n='mm',ond=.005)
def kf(t,a,v):
    d=np.degrees(a);C=np.tile(hx(AZ),(len(t),1));C[t>.52+.035*np.abs(np.sin(d/14))]=hx(A2)
    for k0,am in((.52,.035),(.64,.030),(.76,.026)): w_=k0+am*np.abs(np.sin(d/14+k0*30));C[np.abs(t-w_)<.012]=hx(BL);C[(t-w_>.012)&(t-w_<.030)]=hx(A3)
    q=(np.hypot(((d/40+.3)%1-.5)*1.6,(t-.26-.05*np.sin(np.floor(d/40+.3)*2.1))/.16)<.36);C[q]=hx(BL);q=(np.hypot(((d/40+.3)%1-.5)*1.6,(t-.26-.05*np.sin(np.floor(d/40+.3)*2.1))/.16)<.20);C[q]=hx(RO);C[t>.94]=hx(BL);return C
falda(.16,.62,.085,kf,ang=(6,372),off=.024,nc=12,seg=3,n='yf',filas=40,forro=A2,r=.05)
cinto(.17,NE,off=.036,alto=.040,g=.0110,mat='tela',pat=lambda t,a,v:np.where((np.abs(((t*26)%1)-.5)+np.abs(np.sin(a))*.35<.28)[:,None],hx(OR),hx(A4)));q=elipse(.17,.052)(-.60);fijo([(*elip(q,(.028,.020,.028),9,12),A4)],'spine05','nudoM','tela')
for i,(dx,l_) in enumerate(((-.020,.30),(.022,.22))): cinta(f'fm{i}','spine05',[q,q+[dx*.6,-.026,-l_*.45],q+[dx,-.032,-l_]],lambda t:.024+.006*t,lambda t,a,v:np.where((t>.90)[:,None],hx(OR),hx(A4)),th=.16,seg=3,g=6,k=7,c=64,up=(0,-1,0),nn=12)
q=elipse(.24,.050)(.62);R=giro(-8,-24);v,f=torno([0,0,0],[(-.004,.0),(-.004,.058),(.004,.058),(.004,0)],24,giro(90));cab_=[(v@R.T+q+R@np.array([0,-.006,.082]),f,CR),(*tubo([q+R@np.array([0,-.006,-.06]),q+R@np.array([0,-.006,.06])],.0065,m=7)[:2],MD)]+[(*tubo([q+R@np.array([np.cos(t)*.057,-.006,.082+np.sin(t)*.057]) for t in np.linspace(0,2*PI_,27)],.0042,up=(0,-1,0),m=6,cap=False)[:2],RO)]+[(*elip(q+R@np.array([.012,-.012,.090]),(.022,.003,.022),7,14),RO)];fijo(cab_,'spine04','abaniM','tela')
b=elipse(.14,.075)(1.45);cadena('cum','pelvis',np.array([b,b-[0,0,.08],b-[0,0,.18]]),r=.045,g=8,k=9,kf=.6,d=.86,c=64);c=b+[.035,-.004,-.165];v0,f0=torno(c,[(-.052,.0),(-.051,.050),(.044,.056),(.044,.048),(.0,.044),(.0,.0)],24);k0=np.where((np.abs(((np.arctan2(v0[:,0]-c[0],v0[:,1]-c[1])/(2*PI_)*12)%1)-.5)<.10)[:,None],hx(M2),hx(MD));v,f,k_=une([(v0,f0,k0)]+[(*torno(c,[(z_-.005,r_),(z_+.005,r_+.001)],24,cap=False),OR) for z_,r_ in((-.034,.0530),(.022,.0565))]+[(*torno(c,[(.018,.0),(.0185,.048)],20),A3),(*tubo(spl([c+[-.052,0,.030],c+[-.050,0,.080],c+[.050,0,.080],c+[.052,0,.030]],14),.0062,m=7)[:2],M2),(*tubo([b,c+[0,0,.082]],.0045,m=5)[:2],CR),(*caja(c+[.012,-.012,.034],(.018,.012,.010),giro(20,14),.4),'#ffd0dc'),(*elip(c+[-.020,.012,.026],(.014,.014,.012),7,10),BL)]);mete('cuboM',v,f,k_,'plas',None,wc=reparte('cum',v))
# ---- chanclas de madera, brazos y piernas peludos, manos rojas, rabito
pelajeC(lambda Q,c,b,p:((b>1.0)&(b<1.94))|((p>.9)&(p<1.90)),(GR,G3,G2),tam=.036,n=430,nom='pelMi')
funda2('b',.9,1.86,.0015,GR,nom='bpM',suav=1,sub=0,dec=.7,mat='pelo');funda2('p',.6,1.88,.0015,GR,nom='ppM',suav=1,sub=0,dec=.7,mat='pelo')
piesE(RJ,R2,NE,ancho=1.05,largo=1.05,garra=.004);X['suela']=0;X['unas']=NE
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];cx=q[:,0].mean()+(1 if s=='L' else -1)*.004;yb=bon('foot.'+s)[1];zs_=q[:,2].min();fijo([(*caja([cx,yb-.045,zs_-.006],(.056,.120,.010),None,.3),MD),(*caja([cx,yb-.095,zs_-.028],(.054,.013,.018),None,.2),M2),(*caja([cx,yb+.015,zs_-.028],(.054,.013,.018),None,.2),M2),(*tubo(spl([[cx-.056,yb-.030,zs_+.004],[cx-.030,yb-.066,zs_+.070],[cx,yb-.100,zs_+.058],[cx+.030,yb-.066,zs_+.070],[cx+.056,yb-.030,zs_+.004]],15),.0100,m=8)[:2],A2)],{'foot.'+s:1},'getaM','plas')
panel('toh','spine01',lambda a:np.array([.118+.052*a,yn+.030,Z(1.10)-.020*abs(a)]),lambda a:np.array([.118+.058*a,cw0+.165,Z(.52)]),lambda t,a,v:np.where((np.abs(t-.86)<.05)[:,None],hx(RO),np.where((np.abs(t-.72)<.02)[:,None],hx(RO),hx(BL))),np.degrees((-1.,1.)),nc=3,seg=2,filas=16,g=7,k=9,cierra=False,forro=B2,c=2) if 0 else None
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=RJ)
