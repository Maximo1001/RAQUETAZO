cuerpo('camelia',g='f',edad=.45,mus=.30,peso=.62,pier=.30,hom=-.05,cint=.15,H=.300,piel='#d8a468',piel2='#a06c3c',mano=.6,baj=.05)
PC,P2,P3,P4,CR,MO,M2,M3,RO,R2,R3,TU,T2,T3,OR,ON,O3,NE,BL,B2,CU,K2,NA,VE='#d8a468','#a06c3c','#ecc490','#6e4426','#f8e4c0','#6a3a94','#44226a','#9a68c4','#c8304a','#861c36','#f06a78','#1ea6a0','#0e6a70','#6ae0d0','#f2bc42','#a8741e','#ffe9a4','#241a2c','#fdf6e8','#dccdb4','#8a5230','#58301c','#f08a3a','#5aa84e'
H_=HC/.30;yn=bon('neck01')[1];rg=np.random.default_rng(4)
# ---- cabeza de dromedaria: cuello largo en curva, hocico caido con labio partido, parpados pesados
def colC(u,C):
    q=ruido3(u*H_,20,3);C=C.copy();C[(q>.24)&(np.abs(C[:,0]-hx(PC)[0])<.05)]=hx(P3);C[(q<-.30)&(u[:,1]>-.04)]=hx(P2);C[(u[:,2]>.225)&(u[:,1]>-.03)]=hx(P2);C[(u[:,1]>.055)&(u[:,2]<.12)&(q>-.1)]=hx(P2);C[(u[:,1]<-.02)&(u[:,2]<.045)]=hx(CR);return C
def extC(e,E3,E0):
    e.cap([E0(0,.050,-.080),E0(0,.052,-.010),E0(0,.044,.060),E0(0,.030,.130),E0(0,.016,.200)],[.082*H_,.066*H_,.058*H_,.056*H_,.066*H_],PC,k=.03,n=20)
    for s in(1,-1): e.elip(E3(s*.024,-.170,.108),E0(.026,.026,.026),CR,k=.010)
E3,E0,V,Tq,N,C,pj,K_=testaM(arz=(.040,.041,.014),craneo=(.088,.108,.082),cz=.172,ho=(.092,.046,.042,.036,.032),hz=.128,ha=.026,mej=.028,arco=.018,ojo=(.058,-.070,.182,.0250),col=colC,c1=PC,c2=CR,cm=P3,nar=(.012,.006,P4),boca='#5a2c24',dz=.085,n=5400,cuello_=.060,hocico2=1.10,quij=1.2,ext=extC)
cab([(*tubo([pj(E3(s*.012,-.175,.128)),pj(E3(s*.024,-.172,.136)),pj(E3(s*.034,-.160,.134))],lambda t,q:.0042*np.sin(PI_*np.clip(t*.8+.1,0,1)),m=6)[:2],P4) for s in(1,-1)]+[(*tubo([pj(E3(0,-.190,.112)),pj(E3(0,-.190,.090))],.0024,m=5)[:2],'#5a2c24')],'nariCa','piel')
for s in(1,-1):
    ojo3(E3(s*.0590,-.0720,.1820),.0325*H_,(s*.55,-1,-.04),'#fffaf0','#8a4a1c','#dc9240',tam=.80,parp=MO,parp2=M3,ceja=8,lad=s,sube=.10,baja=.62)
    G_=[]
    for i,a in enumerate(np.linspace(-.35,1.5,7)): b=E3(s*(.058+.031*np.sin(a)),-.098+.020*np.sin(a)**2,.188+.012*np.cos(a));d=np.array([s*(.25+.8*np.sin(a)),-.55,.25+.35*np.cos(a)]);G_.append((*tubo(spl([b,b+nor(d)*.016,b+nor(d)*.034+[0,0,.010]],6),lambda t,q:.0044*(1.04-t),m=5)[:2],NE))
    cab(G_,'pestCa','pelo');gordo([E3(s*.022,-.096,.222),E3(s*.056,-.086,.234),E3(s*.092,-.050,.224)],.013,.009,col=P4,pt=P4,n=9,punta=.2,ref=E3(0,0,.15))
    orejaT(f'orC{"d" if s>0 else "i"}',E3(s*.080,.040,.205),[s*1.,.25,-.10],[s*.1,-1,.1],.072*H_,.028*H_,PC,'#d08a78',pf=lambda t:np.sin(PI_*np.clip(t*.78+.18,0,1))**.8,hueco=.55,borde=P2,cad=dict(g=1.5,k=14));p=E3(s*.118,.045,.176);k=f'pnC{s}';cadena(k,'head',np.array([p,p-[0,0,.03],p-[0,0,.07]])+O,r=.01,g=7,k=6,kf=.6,d=.88,c=0);v,f,c=une([(*tubo([p+[0,np.sin(q)*.013,-.012+np.cos(q)*.013] for q in np.linspace(0,2*PI_,17)],.0032,up=(1,0,0),m=6,cap=False)[:2],OR),(*elip(p-[0,0,.036],(.0125,.0125,.0145),8,12),TU),(*torno(p-[0,0,.052],[(-.003,.012),(.003,.012)],12),OR)]+[(*tubo([p+[np.cos(a)*.009,np.sin(a)*.009,-.052],p+[np.cos(a)*.011,np.sin(a)*.011,-.078]],.0030,m=5)[:2],O3) for a in np.arange(6)*PI_/3]);mete('pendC',v+O,f,c,'metal',None,wc=reparte(k,v+O))
# flequillo rizado y penacho de la nuca
for i,(x,y,l_) in enumerate(((-.030,-.062,.05),(0,-.068,.06),(.030,-.062,.05),(-.052,-.040,.045),(.052,-.040,.045))): b=E3(x,y,.242);gordo([b,b+[x*.3,-.028,.012],b+[x*.5+.006,-.046,-l_*.35],b+[x*.4,-.036,-l_*.7]],.026,.016,col=P2 if i%2 else P4,pt=P3,n=11,punta=.25,ref=E3(0,0,.12))
G_=[]
for i in range(34): t=i/34;y=.085+.012*np.sin(i*2.3);z=.180-.30*t;o=np.array([np.sin(i*2.1)*.6,1,-.3]);G_.append(pluma1(E3(np.sin(i*2.1)*.030,y,z),o*.5+[0,0,-1],o,.050,.018,[P2,P4,P2][i%3],pt=P3 if i%4==0 else P4,curva=-.2,m=6))
v,f,c=cierra2(G_);cab([(v,f,c)],'crinC','pelo')
# ---- turbante de pliegues trenzados en dos telas, joya, pluma, velo con monedas
hc=E3(0,.026,.236);Rh=giro(-12,-4);T8=lambda v:hc+np.asarray(v,float)@Rh.T;AC=[(T8(elip([0,0,.034*H_],(.090*H_,.096*H_,.070*H_),12,26)[0]),elip([0,0,0],(1,1,1),12,26)[1],R2)]
for j in range(9):
    al=-.42+.105*j;L=[]
    for t in np.linspace(0,2*PI_,46): r=(.108-.0035*j-.0009*j*j)*H_;L.append([np.sin(t)*r,-np.cos(t)*r*1.05,(.004+.0098*j)*H_+al*.050*H_*np.sin(t+(.6 if j%2 else -.5))+.012*H_*np.cos(t*1)*(-1)**j])
    kk=(RO,TU,RO,R3,RO,TU,RO,R3,R2)[j];v,f,t,a=tubo(T8(L),lambda t,q:.0185*H_*(1+.10*np.sin(q*3+t*40)),up=Rh[:,2],m=10,cap=False);AC.append((v,f,np.where((np.sin(a*3+t*40)<-.72)[:,None],oscuro(kk,.32),np.where((np.sin(t*2*PI_*23)>.96)[:,None]&(j%4==1),hx(OR),hx(kk)))))
cab(AC,'turbC','tela');p=T8([.0,-.128*H_,.030*H_]);R=giro(78);AC=[(*torno(p,[(-.008,.027),(.004,.030),(.010,.023),(.012,.0)],20,R),OR),(*elip(p+[0,-.014,.002],(.0175,.011,.0205),8,12),TU),(*elip(p+[-.006,-.023,.010],(.005,.003,.005),5,7),'#dffff8')]+[(*elip(p+R@np.array([np.cos(q)*.0265,np.sin(q)*.0265,.008]),(.0045,)*3,5,7),O3) for q in np.arange(10)*PI_/5]+[(*tubo([p+[0,-.006,-.026],p+[0,-.012,-.040]],.003,m=5)[:2],OR),(*elip(p+[0,-.013,-.048],(.0085,.0085,.0115),7,9),R3)]
cab(AC,'joyaC','metal');P_=[]
for i,(a,l_,k1) in enumerate(((0,.200,NA),(-.30,.150,TU),(.30,.155,M3))): d=giro(0,np.degrees(a))@np.array([0,.10,1.]);P_.append(pluma1(p+[a*.03,.004,.014],d,[0,1,-.1],l_,.026,k1,pt=OR,curva=.38,tp=.72,m=9))
v,f,c=cierra2(P_);cab([(v,f,c)],'plumaC','pelo')
bv=T8([0,.118*H_,.040*H_]);panel('velo','head',lambda a:bv+[np.sin(a)*.085,np.cos(a)*.0-.02*abs(np.sin(a))+.004,.0]+O,lambda a:bv+[np.sin(a)*.200,.10,-.46]+O,lambda t,a,v:np.where((t>.90)[:,None],hx(OR),np.where((np.abs(((t*9)%1)-.5)<.10)[:,None],hx(T3),hx(TU))),(-72,72),nc=5,seg=3,filas=18,g=4,k=8,borde=None,forro=T2,c=64)
def bulto(L,ks,nom,mat,**q): v,f,c=une(L);mete(nom,v,f,c,mat,None,wc=reparte(ks,v))
# ---- caftan: tunica crema bordada, chaleco morado largo con galon de oro y volutas, mangas de campana
TN=top(CR,z0=.0,manga=.2,cuello=-.030,off=.012,oculta=[lambda Q,c:np.where(Q[:,1]>cw0,.1,np.abs(Q[:,0])-.120)],arr=.6,dec=.5,sub=1,nom='tunC',ribc=(OR,.0065,.011,'metal'),zonas=[(lambda Q,c:np.where(Q[:,1]<cw0,.012-np.abs(np.abs(Q[:,0])-.030),-1),TU),(lambda Q,c:np.where(Q[:,1]<cw0,.0035-np.abs(np.abs(Q[:,0])-.030),-1),OR)])
CH=top(MO,z0=.0,manga=1.02,cuello=-.040,off=lambda Q,c:.027+.030*np.clip(bz(c)/1.,0,1)*(bw(c)>.35),abre=lambda z:.074+.020*suave((z-.5)/.4),arr=1.1,dec=.42,sub=1,nom='chalC',forro=RO,sim=dict(frames=16,sobra=.05,rig=11),frente_=(OR,.0085,.016,'metal'),puno=(OR,.0085,.014,'metal'),ribc=(OR,.0085,.014,'metal'),zonas=[(lambda Q,c:np.where(bw(c)>.4,.055-np.abs(bz(c)-.90),-1),TU),(lambda Q,c:np.where((bw(c)<.3)&(np.abs(((Q[:,0]/.062+.5)%1)-.5)+np.abs(((Q[:,2]/.074)%1)-.5)<.13),.01,-1),M3)])
for s in(1,-1):
    for z,v_ in((.86,1),(.66,-1),(.40,1)): voluta(CH,z,s*(.128+.012*(z<.5)),.026,s=s,v=v_,col=OR,g=.0040)
mangaG(lambda t,u,v:np.where((t>.90)[:,None],hx(OR),np.where((t>.78)[:,None],hx(TU),np.where((np.abs(((t*7)%1)-.5)+np.abs(((u*3)%1)-.5)<.22)[:,None],hx(M3),hx(MO)))),t0=.86,t1=1.62,r0=.062,r1=.074,cae=.17,forro=RO,canto=OR,n='mc',ond=.006)
# collares de monedas en tres vueltas
for j,(r0,z0_,c_) in enumerate(((.108,1.00,OR),(.130,.90,O3),(.150,.79,OR))):
    G_=[];n_=13+3*j;Lc=[]
    for i in range(n_): a=-1.12+2.24*i/(n_-1);x=np.sin(a)*r0;z=z0_+.24*(1-np.cos(a))*1.1;Lc.append(np.array([x,-.3,Z(z)]))
    QL=[sobre_prenda(une_m(TN,CH),q)[:2] for q in Lc]
    for i,(p,n1) in enumerate(QL): n1=nor(np.asarray(n1));p=np.asarray(p)+n1*.010;R=alinea([0,0,1],n1);G_.append((*torno(p+[0,-.006,-.006],[(-.002,.0),(-.0019,.0125),(.002,.0130),(.003,.0085),(.0032,0)],12,giro(90)),c_) if (i+j)%4 else (*elip(p,(.0110,)*3,6,9),[TU,R3,M3][j]))
    G_.append((*tubo(spl([q[0]+nor(np.asarray(q[1]))*.008+[0,0,.007] for q in QL],40),.0024,m=5)[:2],ON));fijo(G_,{'spine01':.6,'spine02':.4},'monedas','metal')
# ---- fajin de seda con monedas, falda en capas: morada con cenefa, sobrefalda roja abierta y delantal de alfombra
pat=lambda t,a,v:np.where((np.sin(a*4+t*70)>.8)[:,None],hx(T2),np.where((np.sin(a*4+t*70)<-.85)[:,None],hx(T3),hx(TU)))
cinto(.16,TU,off=.044,alto=.052,g=.0150,mat='tela',pat=pat);cinto(.075,OR,off=.052,alto=.0085,g=.0060,mat='metal');G_=[]
for i in range(26): a=i/26*2*PI_;p=elipse(.075,.062)(a)-[0,0,.018];o=nor(np.array([np.sin(a),-np.cos(a),0]));G_.append((*torno(p,[(-.0016,.0115),(.0016,.0115),(.0026,.0070),(.0027,0)],11,alinea([0,0,1],o)),OR if i%2 else O3))
fijo(G_,'spine05','monFa','metal');q=elipse(.15,.064)(-.62);fijo([(*elip(q,(.032,.022,.030),9,12),T2)],'spine05','nudoC','tela')
for i,(dx,l_) in enumerate(((-.018,.44),(-.070,.32))):
    L=[q,q+[dx*.5,-.040,-l_*.4],q+[dx,-.050,-l_*.75],q+[dx*1.1,-.044,-l_]];cinta(f'fj{i}','spine05',L,lambda t:.032+.012*t,lambda t,a,v:np.where((t>.92)[:,None],hx(OR),np.where((np.abs(((t*6)%1)-.5)<.13)[:,None],hx(T3),hx(TU))),th=.16,seg=3,g=6,k=7,c=64,up=(0,-1,0),nn=16);e_=np.array(L[-1]);v,f,k=une([(*tubo([e_+[x,0,.006],e_+[x*1.05,-.002,-.040]],.0050,m=5)[:2],[OR,RO][j%2]) for j,x in enumerate(np.linspace(-.038,.038,8))]);mete('flecC',v,f,k,'tela',None,wc=reparte(f'fj{i}',v))
def kf(t,a,v): d=np.degrees(a);C=np.tile(hx(MO),(len(t),1));C[(np.abs(((d/15)%1)-.5)+np.abs(((t*7)%1)-.5)*1.<.16)&(t<.70)]=hx(M3);C[t>.72]=hx(TU);C[(t>.72)&(t<.745)]=hx(OR);z=np.abs(((d/12)%1)-.5)*2;C[(t>.76)&(t<.90)&(np.abs((t-.83)/.07)<1-z)]=hx(CR);C[(t>.76)&(t<.90)&(np.abs((t-.83)/.035)<.8-z)]=hx(RO);C[t>.915]=hx(OR);return C
falda(.10,.74,.17,kf,off=.030,nc=14,seg=3,n='fld',filas=44,nt=24,tabla=.010,forro=M2,r=.055)
falda(.10,.50,.15,lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((t>.84)[:,None],hx(NA),np.where((np.abs(((np.degrees(a)/11)%1)-.5)+np.abs(((t*6)%1)-.5)<.15)[:,None],hx(R3),hx(RO)))),ang=(48,312),off=.046,nc=11,seg=2,n='sob',filas=26,forro=R2,nt=18,tabla=.008,r=.06)
# ---- joroba con alfombras: manta bordada, dos alfombras enrolladas, tetera, farol, anfora y cojin
jb=espalda(.66,0,.080);e=Esc(.009);e.elip(jb+[0,-.01,.02],[.135,.115,.165],PC,k=.03).elip(jb+[0,.010,.11],[.080,.080,.085],PC,k=.05);Vj,Tj=e.malla(3600);Nj=norm_(Vj,Tj);uu=np.arctan2(Vj[:,0],Vj[:,1]-jb[1]+.05);zz=Vj[:,2]-jb[2];Cj=np.tile(hx(RO),(len(Vj),1));Cj[np.abs(((zz/.060)%1)-.5)<.07]=hx(OR);ro=np.abs(((uu/.42)%1)-.5)*2;zq=np.abs((((zz+.03)/.060)%1)-.5)*2;Cj[(ro+zq<.85)]=hx(TU);Cj[(ro+zq<.42)]=hx(CR);Cj[zz>.158]=hx(P2);Cj[(zz>.146)&(zz<.158)]=hx(OR);Cj[zz<-.112]=hx(M2);mete('joroba',Vj,[tuple(t) for t in Tj],Cj,'tela',pw(Vj,solo={'spine01':.35,'spine02':.45,'spine03':.2}))
hC={'spine01':.35,'spine02':.45,'spine03':.2};G_=[]
for i in range(18): a=-1.35+2.7*i/17;p=jb+[np.sin(a)*.128,-.02+np.cos(a)*.112,-.108];G_+=[(*tubo([p,p-[0,0,.036]],lambda t,q:.0050+.0045*np.exp(-((t-.25)/.15)**2),m=6)[:2],[OR,TU,R3][i%3])]
fijo(G_,hC,'flecJ','tela')
def rollo(c,l_,r,cs,R): 
    L=[]
    v,f,t,a=tubo([c+R@np.array([x,0,0]) for x in np.linspace(-l_,l_,25)],lambda t,q:r*(1+.012*np.sin(q*2)),up=tuple(R[:,2]),m=16);b=np.abs(((t*9)%1)-.5)*2;d=np.abs(((a/(2*PI_)*6)%1)-.5)*2;C=np.tile(hx(cs[0]),(len(v),1));C[b+d<.75]=hx(cs[1]);C[b+d<.36]=hx(cs[2]);C[(t<.06)|(t>.94)]=hx(cs[3]);L.append((v,f,C))
    for s in(1,-1):
        w=[c+R@np.array([s*(l_+.003),np.cos(q)*r*(1-q/17),np.sin(q)*r*(1-q/17)]) for q in np.linspace(0,15,60)];L.append((*tubo(w,.0042,up=tuple(R[:,0]),m=5)[:2],cs[1]));L+=[(*tubo([c+R@np.array([s*l_,np.cos(q)*r*.85,np.sin(q)*r*.85]),c+R@np.array([s*(l_+.030),np.cos(q)*r*.90,np.sin(q)*r*.90-.004])],.0036,m=5)[:2],CR) for q in np.arange(14)*PI_/7]
    for x in(-.6,.6): L.append((*tubo([c+R@np.array([x*l_,np.cos(q)*(r+.004),np.sin(q)*(r+.004)]) for q in np.linspace(0,2*PI_,19)],.0055,up=tuple(R[:,0]),m=6,cap=False)[:2],CU))
    return L
fijo(rollo(jb+[0,.065,.170],.190,.046,(TU,CR,RO,OR),giro(0,7))+rollo(jb+[.010,.128,.110],.165,.038,(NA,M2,CR,RO),giro(0,-6)),hC,'alfomb','tela')
def cuelga(k,p,L,mat): cadena(k,'spine02',np.array([p,p-[0,0,.07],p-[0,0,.16]]),r=.03,g=7,k=8,kf=.6,d=.87,c=64);bulto([(*tubo([p,p-[0,0,.045]],.0040,m=5)[:2],CU)]+L,k,'cach'+k,mat)
p=jb+[.158,.030,.085];c=p-[0,0,.105];cuelga('tet',p,[(*torno(c,[(-.050,.0),(-.048,.030),(-.040,.034),(-.022,.050),(.004,.052),(.026,.036),(.034,.022),(.040,.026),(.050,.014),(.056,.006),(.064,.009),(.068,0)],20),OR),(*tubo(spl([c+[.040,0,-.014],c+[.072,0,.004],c+[.080,0,.032],c+[.096,0,.044]],12),lambda t,q:.0130*(1-.5*t),m=8)[:2],OR),(*tubo(spl([c+[-.034,0,.024],c+[-.074,0,.026],c+[-.074,0,-.020],c+[-.044,0,-.026]],12),.0058,m=6)[:2],ON),(*tubo([c+[np.cos(q)*.0525,np.sin(q)*.0525,-.006] for q in np.linspace(0,2*PI_,25)],.0038,m=5,cap=False)[:2],TU)],'metal')
p=jb+[-.158,.030,.085];c=p-[0,0,.110];cuelga('far',p,[(*torno(c,[(-.056,.0),(-.054,.030),(-.044,.036),(-.040,.030)],6),ON),(*torno(c,[(-.040,.027),(.020,.030)],6,cap=False),'#ffd86a'),(*torno(c,[(.018,.034),(.026,.036),(.048,.016),(.056,.010),(.064,.0)],6),ON)]+[(*tubo([c+[np.cos(q)*.031,np.sin(q)*.031,-.042],c+[np.cos(q)*.034,np.sin(q)*.034,.022]],.0038,m=5)[:2],OR) for q in np.arange(6)*PI_/3]+[(*tubo([c+[np.sin(q)*.011,0,.070+np.cos(q)*.011] for q in np.linspace(0,2*PI_,13)],.0030,up=(0,1,0),m=5,cap=False)[:2],OR)],'brillo')
p=jb+[.128,.095,-.020];c=p-[0,0,.095];cuelga('anf',p,[(*torno(c,[(-.062,.0),(-.060,.016),(-.050,.020),(-.020,.044),(.010,.046),(.030,.030),(.040,.018),(.054,.017),(.060,.024),(.066,.022),(.060,.0)],18),'#c8683c'),(*torno(c,[(-.012,.0475),(.004,.0480)],18,cap=False),NE),(*torno(c,[(-.018,.0465),(-.014,.0475)],18,cap=False),CR),(*torno(c,[(.006,.0480),(.010,.0475)],18,cap=False),CR)]+[(*tubo(spl([c+[s*.018,0,.050],c+[s*.050,0,.046],c+[s*.046,0,.010]],9),.0055,m=6)[:2],'#a04e2a') for s in(1,-1)],'plas')
p=jb+[-.128,.095,-.020];cuelga('bol',p,[(*elip(p-[0,0,.085],(.044,.040,.046),9,14),M3),(*tubo([p+[np.cos(q)*.024,np.sin(q)*.022,-.046] for q in np.linspace(0,2*PI_,17)],.0065,m=6,cap=False)[:2],OR),(*elip(p-[0,0,.036],(.026,.024,.014),6,12),M3)]+[(*elip(p-[np.sin(q)*.034,-.026,.085+np.cos(q)*.018],(.007,.005,.007),5,7),OR) for q in np.arange(4)*PI_/2],'tela')
for s in(1,-1): correa((TN,CH),[frente(1.02,s*.105,.06),frente(.74,s*.112,.06),frente(.44,s*.140,.06),espalda(.34,s*.10,.05)],.0075,CU,alto=.0155,alza=.014,cier=False,n=34,nom='corrC');p,n1,_=sobre_prenda(CH,frente(.74,s*.112,.06));cose(CH,[(*caja(np.asarray(p)+nor(np.asarray(n1))*.022,(.017,.005,.015),None,.3),OR)],nom='hebC',mat='metal')
# ---- bombachos de seda, patas de camello de dos dedos con ajorcas, brazaletes y anillos
pant(CR,z1=.05,t1=1.70,off=.014,ancho=(1.35,.35,.030),sim=dict(frames=12,sobra=.05,rig=8),arr=1,dec=.5,sub=1,nom='bombC',bajo=(OR,.0085,.014,'metal'))
piesE(PC,P4,'#4a2e22',ancho=1.32,largo=1.0,alto=1.15,dedos=((-.52,1.0),(.52,1.0)),garra=.012,mat='pelo');X['suela']=0
for s in 'LR':
    fn=rama(s,'p');G_=[(*tubo([fn(t_)+[np.sin(a)*.056,-np.cos(a)*.058,.003*np.sin(a+t_*9)] for a in np.linspace(0,2*PI_,27)],.0070,up=(0,0,1),m=7,cap=False)[:2],k) for t_,k in((1.80,OR),(1.85,O3),(1.90,OR))]+[(*elip(fn(1.93)+[np.sin(a)*.060,-np.cos(a)*.062,-.012],(.0085,)*3,6,8),OR) for a in np.arange(9)*2*PI_/9];fijo(G_,{'lowerleg01.'+s:1},'ajorca','metal')
for t_,k,g_ in((1.70,OR,.0058),(1.75,TU,.0050),(1.80,OR,.0058)): aro('b',t_,.013,g_,k,mat='metal')
pelajeC(lambda Q,c,b,p:((b>1.5)&(b<1.98)),(PC,P2,P3),tam=.030,n=110,nom='pelCa');X['unas']='#6a3a94'
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=PC)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'camelia')
