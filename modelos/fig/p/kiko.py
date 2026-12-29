cuerpo('kiko',g='m',mus=.30,peso=.75,pier=-.30,hom=.10,cint=-.55,H=.330,piel='#f0642e',piel2='#b43a20',mano=.8,baj=.05)
RO,R2,R3,R4,CR,C2,TU,T2,T3,AM,A2,OR,ON,O3,BL,B2,NE,VE,V2,V3,RS,FU,CU,K2,ME,M2='#f0622c','#b83a1e','#ff9a5c','#7a2018','#fde6be','#e8bc88','#1aa8b0','#0e6c80','#74e4dc','#ffd23e','#e89a1c','#f2bc42','#a8741e','#ffe9a4','#fdf9f0','#d8d2dc','#1c1626','#48b058','#2a7640','#a4e078','#ff7aa8','#d83a80','#8a5a34','#57341e','#ccd6e4','#8490a8'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.42);yn=bon('neck01')[1];rg=np.random.default_rng(3)
# ---- cabeza: caparazon apaisado, mofletes, sonrisa enorme con dientes, ojos en tallo muy vivos
e=Esc(.0062);e.elip(E3(0,.010,.112),E3(.176,.122,.082),RO,k=.03).elip(E3(0,.015,.062),E3(.120,.098,.062),RO,k=.05).elip(E3(0,-.060,.084),E3(.128,.074,.056),RO,k=.03)
for s in(1,-1):
    e.elip(E3(s*.104,-.056,.092),E3(.050,.048,.042),RO,k=.03)
    for i,(a,z) in enumerate(((50,.146),(66,.136),(82,.124),(98,.112))): q=np.radians(a);e.cap([E3(s*.150*np.sin(q),.010-.105*np.cos(q),z),E3(s*.196*np.sin(q),.010-.140*np.cos(q),z+.020)],[.019*H_,.0045*H_],R3,k=.012)
V,Tq=e.malla(5600);N=norm_(V,Tq);u=V/H_;C=e.colores(V,.006);sel=np.abs(C-hx(RO)).sum(1)<.05;q=ruido3(V,20,2);C[sel&(q>.24)]=hx(R3);C[sel&(q<-.28)&(u[:,1]>-.05)]=hx(R2);C[(u[:,2]<.030)]=hx(C2);C[(np.abs(u[:,2]-.030)<.0035)]=hx(R2)
for gx,gz,g in((0,.176,.012),(.05,.168,.010),(-.05,.168,.010),(.095,.156,.008),(-.095,.156,.008),(.028,.186,.007),(-.028,.186,.007)): h=np.hypot(u[:,0]-gx,u[:,2]-gz);C[(h<g)&(u[:,1]<.02)]=hx(R3);C[(h<g*.5)&(u[:,1]<.02)]=hx(CR)
en_cabeza(V,Tq,C,'cangrejo','brillo');tr=cKDTree(V);pj=lambda p,o=.002:(lambda i:V[i]+N[i]*o)(tr.query(p)[1]);fr2=V[:,1]<-.035*H_;Vf,Nf=V[fr2],N[fr2];t2=cKDTree(Vf[:,[0,2]]);pf=lambda x,z,o=.002:(lambda d,i:(Vf[i]*(1/(d+1e-4))[:,None]).sum(0)/(1/(d+1e-4)).sum()*[0,1,0]+[x*H_,-o,z*H_])(*t2.query([x*H_,z*H_],5));gestos(man=E3(0,-.050,.080),par=E3(0,-.110,.262))
zc=lambda x:.066+.040*(abs(x)/.098)**2
Vb=[];xs=np.linspace(-.094,.094,25);
for f_ in np.linspace(0,1,6): Vb+=[pf(x,zc(x)+.012+(-.034*np.sqrt(max(0,1-(x/.0965)**2)))*(1-f_)+.006*np.sqrt(max(0,1-(x/.0965)**2))*f_,.0035) for x in xs]
Vb=np.array(Vb);F_=[(i*25+j,i*25+j+1,(i+1)*25+j+1,(i+1)*25+j) for i in range(5) for j in range(24)];n0=normales(Vb,F_);F_=F_ if n0[:,1].mean()<0 else [q[::-1] for q in F_];C=np.tile(hx('#7a1c28'),(len(Vb),1));tt=np.repeat(np.linspace(0,1,6),25);C[tt>.70]=hx(BL);C[(tt<.25)]=hx('#ff8a90');cab([(Vb,F_,C)],'bocaK','brillo')
cab([(*tubo(np.concatenate([Vb[-25:],Vb[1:24][::-1],Vb[-25:-24]]),.0052,up=(0,-1,0),m=6)[:2],R4)]+[(*tubo([Vb[-25+k],Vb[-25+k]*.62+Vb[k]*.38],.0014,up=(0,-1,0),m=4)[:2],B2) for k in range(3,23,3)]+[(*tubo(spl([pf(s*.092,.128),pf(s*.104,.124),pf(s*.112,.108)],7),.0045,m=6)[:2],R4) for s in(1,-1)]+[(*elip(pj(E3(s*.118,-.09,.090),-.001),E3(.017,.008,.011),8,12),RS) for s in(1,-1)],'labiosK','brillo');v,f=elip(E3(0,-.110,.052),E3(.060,.040,.012),8,16);en_cabeza(v,tri_(f),R3,'barbK','brillo','man')
for s in(1,-1):
    b=E3(s*.052,-.062,.170);tp_=E3(s*.066,-.094,.268);v,f,t,a=tubo(spl([b,b*.5+tp_*.5+[s*.010,.004,0],tp_-[0,0,.016]],12),lambda t,q:.0190*H_*(1-.20*t)*(1+.10*np.sin(t*26)),m=11);cab([(v,f,np.where((np.sin(t*26)>.3)[:,None],hx(R3),hx(RO)))],'tallo','brillo')
    ojo3(E3(s*.066,-.100,.276),.0430*H_,(s*.12,-1,-.06),'#fffdf4','#1a8a7a','#7ae8c4',tam=.80,parp=RO,parp2=R3,ceja=12,lad=s,sube=.56,baja=.74);gordo([E3(s*.030,-.128,.312+.006*(s>0)),E3(s*.064,-.138,.330+.012*(s>0)),E3(s*.102,-.116,.316+.010*(s>0))],.018,.012,col=NE,pt=NE,n=9,punta=.25,ref=E3(0,0,.25))
    b=E3(s*.026,-.110,.158);L=np.array([b,b+[s*.040,-.060,.060],b+[s*.110,-.080,.090],b+[s*.170,-.060,.050]]);k=f'anK{s}';cadena(k,'head',spl(L,4)+O,r=.012,g=.8,k=10,kf=.5,d=.9,c=0);v,f,t,a=tubo(spl(L,20),lambda t,q:.0060*(1-t*.75)+.0008,m=6);mete('antenaK',v+O,f,np.where((np.abs(((t*7)%1)-.5)<.18)[:,None],hx(CR),hx(R3)),'brillo',None,wc=reparte(k,v+O))
# ---- sombrilla de coctel en la coronilla, rodaja de piña, cereza y flor
p=E3(0,.010,.190);up_=nor([.05,.10,1]);R=alinea([0,0,1],up_);L=[(*tubo([p-up_*.02,p+up_*.215],.0050,m=7)[:2],'#e8c890'),(*elip(p+up_*.222,(.0095,)*3,7,10),RO)];n_=48;a=np.linspace(0,2*PI_,n_,endpoint=False);VV=[];cc=[]
for q in np.linspace(0,1,9): r=.205*q;z=.212-.075*q**1.5;k=1-.055*(np.abs(np.sin(a*4))<.0)-0*a;VV.append(np.stack([np.sin(a)*r,-np.cos(a)*r,np.full(n_,z)-.012*q*np.abs(np.cos(a*4))],1));C_=np.where(((np.arange(n_)//6)%2==0)[:,None],hx(FU),hx(AM));C_=C_ if q<.99 else np.tile(hx(BL),(n_,1));cc.append(np.where((np.abs(q-.72)<.05),1.,0.)*hx(BL)+(1-np.where((np.abs(q-.72)<.05),1.,0.))*C_)
VV=np.concatenate(VV);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(8) for j in range(n_)];n0=normales(VV,F_);F_=F_ if n0[:,2].mean()>0 else [q[::-1] for q in F_];cc=np.concatenate(cc);L+=[((VV-[0,0,.0])@R.T+p,F_,cc),((VV-[0,0,.004])@R.T+p,[q[::-1] for q in F_],cc*.75)]+[(*tubo([(R@np.array([np.sin(t)*.01,-np.cos(t)*.01,.206]))+p,(R@np.array([np.sin(t)*.196,-np.cos(t)*.196,.136-.004]))+p],.0024,m=4)[:2],'#c89a5c') for t in np.arange(8)*PI_/4];cab(L,'sombK','tela')
p=E3(-.105,-.050,.176);Rg=giro(20,-28,-30);L=[(*torno(p,[(-.007,.0),(-.006,.040),(.006,.040),(.007,0)],22,Rg@giro(90)),AM),(*torno(p,[(-.0065,.041),(-.0065,.046),(.0065,.046),(.0065,.041)],22,Rg@giro(90),cap=False),CU)]+[(*tubo([p+Rg@np.array([np.sin(t)*.010,-.0085,np.cos(t)*.010]),p+Rg@np.array([np.sin(t)*.034,-.0085,np.cos(t)*.034])],.0018,m=4)[:2],A2) for t in np.arange(9)*2*PI_/9];cab(L,'pinaK','brillo')
p=pj(E3(.105,-.050,.170),.006);L=[(*elip(p+giro(-30,20)@np.array([np.cos(q)*.026,-.004,np.sin(q)*.026]),(.021,.008,.021),8,11,giro(-30,20)),BL if i%2 else '#fff0f4') for i,q in enumerate(np.arange(5)*2*PI_/5)]+[(*elip(p+[0,-.012,.004],(.011,.009,.011),7,10),AM)];v,f,k=cierra2([hoja1(p,[s*.8,-.2,s_*.6],[0,-1,.3],.060,.018,VE,V2) for s,s_ in((1,.6),(-.6,1.),(.8,-.7))]) if 0 else cierra2([pluma1(p,[x,-.15,z],[0,-1,.3],.062,.019,VE,pt=V2,curva=.1) for x,z in((1,.5),(.2,1.),(.9,-.5))]);L.append((v,f,k));cab(L,'florK','brillo')
# ---- vientre segmentado y camisa de flores abierta con cuello de solapa
VT=top(CR,z0=-.06,manga=.05,cuello=-.03,off=lambda Q,c:.016+.050*np.exp(-((c['z']-.36)/.34)**2)*np.clip(-(Q[:,1]-cw0)/.1+.2,0,1)+.010*np.abs(np.sin(np.clip((c['z']+.06)/.17,0,9)*PI_))**.6*(bw(c)<.4),arr=0,dec=.55,sub=1,nom='vientreK',mat='brillo',gl=.3,oculta=[lambda Q,c:np.where(Q[:,1]>cw0,.1,np.abs(Q[:,0])-.135)],zonas=[(lambda Q,c:np.where((bw(c)<.4),.0065-np.abs(((c['z']+.06)/.17+.5)%1-.5)*.056,-1),C2)])
fl=[(x+.035*(j%2),z) for j,z in enumerate(np.arange(-.02,1.1,.17)) for x in np.arange(-.25,.26,.105)]
def flz(Q,c,r,k=5): 
    d=np.full(len(Q),-1.)
    for x,z in fl: dx=Q[:,0]-x;dz=Q[:,2]-Z(z);h=np.hypot(dx,dz);an=np.arctan2(dz,dx);d=np.maximum(d,r*(.72+.28*np.cos(an*k+x*9))-h)
    return np.where(bw(c)<.9,d,-1)
def flb(Q,c,r):
    d=np.full(len(Q),-1.)
    for s in(1,-1):
        r0=rama('L' if s>0 else 'R','b')
        for i,(t,y,z) in enumerate(((.35,-.06,.0),(.55,.05,.02),(.75,-.055,.01),(.50,-.02,.07),(.28,.06,.03),(.80,.03,.06))): q=r0(t)+[s*z*.3,y,z];h=np.linalg.norm(Q-q,axis=1);d=np.maximum(d,r-h)
    return np.where(bw(c)>.35,d,-1)
CS=top(TU,z0=-.04,manga=.95,cuello=-.028,off=lambda Q,c:.028+.048*np.exp(-((c['z']-.36)/.34)**2)*np.clip(-(Q[:,1]-cw0)/.1+.2,0,1)+.034*np.clip(bz(c),0,1)*(bw(c)>.35),abre=lambda z:.104+.016*suave((z-.5)/.4),arr=1.2,dec=.40,sub=1,nom='camK',forro=T2,sim=dict(frames=16,sobra=.05,rig=10),puno=(BL,.0070,.012),frente_=(BL,.0070,.013),bajo=(BL,.0070,.012),zonas=[(lambda Q,c:np.maximum(flz(Q,c,.046),flb(Q,c,.052)),BL),(lambda Q,c:np.maximum(flz(Q,c,.032),flb(Q,c,.036)),FU),(lambda Q,c:np.maximum(flz(Q,c,.012),flb(Q,c,.014)),AM)])
cuelloV([(.104,.0),(.128,.030),(.150,.018)],TU,col2=T2,canto=BL,ab=2.2,ond=.0,nom='cuelK')
# pajarita tropical al cuello
p=np.array([0,yn-.130,Z(1.06)]);fijo([(*tubo([p,p+[s*.026,-.006,.004],p+[s*.058,-.002,.004]],lambda t,q:(.010+.020*t)*np.sqrt(1/((np.cos(q)/.4)**2+np.sin(q)**2)),up=(0,-1,0),m=9)[:2],FU) for s in(1,-1)]+[(*elip(p+[0,-.008,0],(.013,.011,.015),7,10),'#a02460')]+[(*elip(p+[s*x,-.014,.004+z],(.0042,.003,.0042),5,7),AM) for s in(1,-1) for x,z in((.028,.006),(.046,-.008),(.050,.012))],'spine01','pajK','tela')
# ---- barra ambulante: delantal corto con coctelera, copa de coctel, limas y abrebotellas
md=lambda t,a,v:np.where((t>.90)[:,None],hx(FU),np.where((np.abs(((np.degrees(a)/16)%1)-.5)<.22)[:,None],hx('#fff0c8'),hx(BL)));falda(.10,.34,.075,md,ang=(-70,70),off=.062,nc=7,seg=2,n='manK',filas=18,forro=B2,r=.05);cinto(.10,CU,off=.064,alto=.024,g=.0100,heb='redonda',heb_col=OR)
b=elipse(.09,.100)(1.12);cadena('coc','pelvis',np.array([b,b-[0,0,.08],b-[0,0,.17]]),r=.04,g=8,k=9,kf=.6,d=.86,c=64);c=b+[.010,-.004,-.085];v,f,k_=une([(*torno(c,[(-.082,.0),(-.081,.030),(-.070,.034),(.020,.042),(.024,.044),(.028,.040),(.056,.026),(.060,.027),(.064,.020),(.084,.018),(.090,.0)],20),ME),(*torno(c,[(.018,.0435),(.026,.0445)],20,cap=False),OR),(*torno(c,[(-.050,.0370),(-.030,.0385)],20,cap=False),TU),(*tubo([b,c+[0,.03,.02]],.006,m=6)[:2],K2)]);mete('coctelera',v,f,k_,'metal',None,wc=reparte('coc',v))
b=elipse(.09,.096)(-1.15);cadena('cop','pelvis',np.array([b,b-[0,0,.07],b-[0,0,.15]]),r=.04,g=8,k=9,kf=.6,d=.86,c=64);c=b+[-.022,-.010,-.095];v,f,k_=une([(*torno(c,[(-.070,.0),(-.068,.036),(-.062,.036),(-.058,.007),(-.010,.007),(.0,.020),(.040,.046),(.052,.044),(.050,.040),(.036,.0)],20),'#c8f4ff'),(*torno(c,[(.006,.0265),(.030,.0415),(.044,.0465)],20,cap=False),NA_:='#ff8a4a'),(*torno(c,[(.040,.0),(.0405,.041)],20),AM),(*tubo([c+[.012,0,.03],c+[.030,-.010,.115],c+[.050,-.014,.120]],.0040,m=6)[:2],FU),(*torno(c+[-.034,-.012,.056],[(-.003,.0),(-.003,.022),(.003,.022),(.003,0)],14,giro(70,0,20)),V3),(*torno(c+[-.034,-.012,.056],[(-.0034,.022),(.0034,.022)],14,giro(70,0,20),cap=False),V2),(*elip(c+[.004,-.028,.052],(.011,)*3,7,10),RO),(*tubo([b,c+[0,.02,.03]],.005,m=5)[:2],K2)]);mete('copaK',v,f,k_,'brillo',None,wc=reparte('cop',v))
q0=elipse(.10,.082);fijo([(*elip(q0(a)+[0,-.006,-.004],(.020,.018,.021),8,12),k) for a,k in((-.62,VE),(-.32,AM),(.42,VE))]+[(*elip(q0(a)+[0,-.006,.016],(.005,.005,.005),5,6),V2) for a in(-.62,-.32,.42)],'spine05','limas','brillo')
# paño a rayas al hombro
sh=bon('upperarm01.R');panel('panoK','spine01',lambda a:sh+[.050+.030*0+a*.045,-.050+.10*0,.090],lambda a:sh+[.050+a*.050,-.140,-.180],lambda t,a,v:np.where((np.abs(a)>.75)[:,None]|(t>.93)[:,None],hx(TU),np.where((np.abs(((t*7)%1)-.5)<.12)[:,None],hx(T3),hx(BL))),np.degrees((-1,1)),nc=2,seg=2,filas=12,g=7,k=8,forro=B2,cierra=False,c=2) if 0 else None
# ---- patitas traseras, brazos segmentados y tenazas
pt_=lambda t,a,v:np.where((t>.82)[:,None],hx(R4),np.where((np.sin(a)>.4)[:,None],hx(R3),hx(RO)))
for s in(1,-1):
    for i in range(2):
        b2=np.array([s*.165,cw0+.055,Z(.46-.26*i)]);k=f'pk{s}{i}';L=np.array([b2,b2+[s*.120,.020,.070-.02*i],b2+[s*.210,.010,-.010-.03*i],b2+[s*.235,-.020,-.130-.02*i]]);cadena(k,'spine03',L,r=.02,g=.8,k=15,kf=.32,d=.84,c=0);v,f,t,a=tubo(spl(L,24),lambda t,q:.0280*(1-.80*t)*(1+.20*np.exp(-(((t*3)%1-.5)/.3)**2)),up=(0,1,0),m=9);mete('patitaK',v,f,pt_(t,a,v),'brillo',None,wc=reparte(k,v))
def quit(k,t0,t1,nm,off,nb): return funda2(k,t0,t1,lambda Q,c:off+.0085*np.abs(np.sin(((bz(c) if k=='b' else pz(c))-t0)/(t1-t0)*nb*PI_))**.6,RO,nom=nm,suav=3,sub=1,dec=.55,mat='brillo',gl=.4,zonas=[(lambda Q,c:.0065-np.abs((((bz(c) if k=='b' else pz(c))-t0)/(t1-t0)*nb+.5)%1-.5)*.07,R2),(lambda Q,c:np.where(ruido3(Q,26,3)>.30,.01,-1),R3)])
quit('b',.60,.98,'brazK',.008,1);quit('b',1.03,1.90,'antK',.008,2);quit('p',.80,.98,'musK',.010,1);quit('p',1.03,1.98,'espK',.010,2);pinzaC('L',1.12,(RO,R2,R3,R4,CR));pinzaC('R',.92,(RO,R2,R3,R4,CR))
# ---- bermudas blancas con palmeras y chanclas con calcetin
pant(BL,z1=.08,t1=.95,off=.024,ancho=(.5,.4,.020),sim=dict(frames=12,sobra=.04,rig=10),arr=1,dec=.45,sub=1,nom='berK',bajo=(TU,.0085,.018),zonas=[(lambda Q,c:np.where(np.abs(((Q[:,2]+.02*np.abs((((np.abs(Q[:,0])+.01)/.045)%1)-.5)*2)/.075)%1-.5)<.09,.01,-1),T3)])
piesE(RO,R2,R4,ancho=1.10,largo=1.0,dedos=((-.45,1.15),(.45,1.15)),garra=.018,mat='brillo');X['suela']=0
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];cx=q[:,0].mean();yb=bon('foot.'+s)[1];z_=q[:,2].min();n_=26;al=[(cx+np.sin(t)*.056,yb-.045-np.cos(t)*.112) for t in np.linspace(0,2*PI_,n_,endpoint=False)];V_=np.array([[x,y,z] for z in(z_-.012,z_+.012) for x,y in al]);F_=[(j,(j+1)%n_,n_+(j+1)%n_,n_+j) for j in range(n_)]+[tuple(range(n_))[::-1],tuple(range(n_,2*n_))];fijo([(V_,F_,TU),(*tubo([[cx-.056,yb-.02,z_+.012],[cx-.030,yb-.060,z_+.072],[cx,yb-.085,z_+.060],[cx+.030,yb-.060,z_+.072],[cx+.056,yb-.02,z_+.012]],.0105,m=8)[:2],FU)],{'foot.'+s:1},'chancla','plas')
cuelloB(.076,R2,z_=.98,anill=.05);sincuerpo()
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=RO)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'kiko')
