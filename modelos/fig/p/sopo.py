cuerpo('sopo',g='m',edad=.35,mus=.55,peso=1,pier=-.35,hom=.60,cint=-1,H=.296,piel='#ecb084',piel2='#b0704c',mano=.8,extra=[('stomach/stomach-pregnant-incr',.75)])
cabeza(mand=1.22,menton=1.05,moflete=1.28,nariz=1.1,narizx=1.5,labio=1.0,oreja_g=1.55)
NA,N2,N3,GR,G2,G3,OR,ON,O3,MA,M2,M3,BL,B2,B3,CU,C2,C3,VE,NE='#f39a34','#c0641c','#ffc468','#8e2446','#5e1430','#b84066','#f4c446','#a87622','#fff0a4','#7a4a2a','#4a2a1a','#b47a48','#faf2e2','#dccab0','#b8a48a','#c89a3c','#8a6424','#ffdc84','#5aa08a','#2a1c1c'
yn=bon('neck01')[1]
# ---- cabeza rapada brillante, cejas de anciano al viento, lunar, pendientes de campanilla, perilla trenzada
casco(lo=.88,lat=.64,nuca=.44,vol=.003,surcos=40,col='#d89c78',am=.001)
for s in(1,-1):
    for j,(du,l_) in enumerate(((.0,.085),(.022,.070),(-.018,.060))): p=en(s*.150,.535+du,.006);gordo([en(s*.075,.520+du,.006),p,en(s*.235,.535+du,.018),en(s*.300,.500+du,.040)+[0,-.010,-.01],en(s*.300,.500+du,.040)+[s*.022,-.012,-l_]],.026-.004*j,.013,col=[BL,B2,BL][j],pt='#ffffff',n=12,punta=.12)
    p=sobre(s*90,.215,.03)+[s*.014,-.004,-.010];k=f'pe{s}';cadena(k,'head',np.array([p,p+[0,0,-.03],p+[0,0,-.07]])+O,r=.01,g=7,k=6,kf=.4,d=.9,c=0);v,f,c=une([(*tubo([p+[0,np.cos(q)*.014,np.sin(q)*.014] for q in np.linspace(0,2*PI_,17)],.0042,up=(1,0,0),m=6,cap=False)[:2],OR),(*torno(p+[0,0,-.040],[(-.024,.0255),(-.020,.0250),(-.006,.0190),(.010,.0150),(.018,.008),(.022,.0)],14),OR),(*torno(p+[0,0,-.040],[(-.013,.0225),(-.009,.0212)],14),ON),(*elip(p+[0,0,-.068],(.0065,)*3,6,8),RO:='#d8402e')]);mete('campanilla',v+O,f,c,'metal',None,wc=reparte(k,v+O))
k='bar';L=np.array([en(0,.045,.012),en(0,.02,.022)+[0,-.010,-.035],en(0,.02,.018)+[0,-.030,-.095],en(0,.02,.018)+[0,-.040,-.165],en(0,.02,.018)+[0,-.044,-.225]]);trenza(k,L,.0165,BL,nud=11,g=5,k=8,d=.88,c=2);Q=spl(L,30);v,f,c=une([(*torno(Q[24],[(-.009,.013),(-.006,.018),(.006,.018),(.009,.013)],12),OR),(*tubo([Q[25],Q[29],Q[29]+[0,0,-.040]],lambda t,q:.017*np.sin(PI_*np.clip(t*.8+.15,0,1))**.7+.0006,m=9)[:2],B2)]);mete('gomaB',v+O,f,c,'tela',None,wc=reparte(k,v+O))
# ---- tunica azafran a un hombro sobre la barriga, con cenefa granate, franja de nubes y pliegues; pecho y hombro al aire
TO=torsoM('#ecb084','#b0704c',k=.35,z0=.0,ab=0)
tn=lambda Q,c:np.where(bw(c)>.45,np.where(Q[:,0]>0,c_manga(c,.34),-1),np.minimum(Q[:,2]-Z(-.02),(Z(.98)+(Q[:,0]-.03)*1.15)-Q[:,2]))
al_=lambda Q:(Z(.98)+(Q[:,0]-.03)*1.15)-Q[:,2]
TN=prenda('tunica',tn,.034,NA,suav=12,dec=.42,sub=1,borde=.018,forro=N2,pliegues=arruga(1.1),sim=dict(frames=18,sobra=.05,rig=10),zonas=[(lambda Q,c:np.where(bw(c)>.45,-1,.062-al_(Q)),GR),(lambda Q,c:np.where(bw(c)>.45,-1,.0055-np.abs(al_(Q)-.068)),OR),(lambda Q,c:np.where(bw(c)>.45,-1,np.where(al_(Q)>.10,.0042-np.abs((al_(Q)/.085)%1-.5)*.085,-1)),N2)]);[filo(TN,l_,.0115,OR,alto=.020,nom='ribT') for l_ in TN.lz]
U=une_m(TO,TN)
# rosario gigantesco: cuentas como puños, borla y placa de laton
L=np.array([[np.sin(a)*.150,yn-np.cos(a)*.16,Z(1.12)-.40*(.5+.5*np.cos(a))**1.8] for a in np.linspace(0,2*PI_,240)]);PP=np.array([np.asarray(sobre_prenda(U,p)[0])+nor(sobre_prenda(U,p)[1])*.034 for p in L])
for _ in range(8): PP=(np.roll(PP,1,0)+2*PP+np.roll(PP,-1,0))/4
s0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(PP,axis=0),axis=1))];CU_=[]
for i in range(19):
    p=PP[min(239,np.searchsorted(s0,i/19*s0[-1]))];r_=.050 if i==0 else .0405;c_=OR if i==0 else [MA,M3,MA,NA][i%4] if i%5 else VE;CU_.append((*elip(p,(r_,)*3,10,15),c_))
    if i in(0,4,8,11,15): CU_+=[(*tubo([p+[np.cos(t)*r_*1.01,np.sin(t)*r_*.0-0,np.sin(t)*r_*1.01] for t in np.linspace(0,2*PI_,21)],.0055,up=(0,1,0),m=6,cap=False)[:2],ON if i==0 else OR)]
fijo(CU_,'spine02','cuentasS','brillo');q=PP[0]+[0,-.004,-.048];cadena('bor','spine03',np.array([q,q+[0,-.012,-.06],q+[0,-.014,-.15]]),r=.02,g=7,k=7,kf=.5,d=.88,c=2);v,f,c=une([(*elip(q+[0,-.004,-.018],(.020,)*3,8,11),VE),(*torno(q+[0,-.008,-.052],[(.014,.008),(.008,.018),(-.010,.020),(-.014,.015)],12),OR),(*tubo([q+[0,-.008,-.064],q+[0,-.012,-.170]],lambda t,z:.017+.014*t,m=12)[:2],GR)]);mete('borlaS',v,f,c,'tela',None,wc=reparte('bor',v))
# ---- campana del templo a la espalda: relieve, tachones, badajo, travesaño y cuerdas trenzadas
b=np.array([0,espalda(.55,0,.0)[1]+.245,Z(.60)]);pr=[(-.330,.232),(-.322,.240),(-.300,.236),(-.270,.214),(-.150,.200),(.0,.192),(.120,.180),(.190,.150),(.225,.105),(.240,.050),(.245,.0)];L=[(*torno(b,pr,34),CU),(*torno(b,[(-.328,.212),(-.260,.196),(-.100,.170)],28,cap=False),M2)]
for z,r_,g_ in((-.306,.240,.013),(-.246,.213,.0080),(-.060,.199,.0070),(.085,.190,.0080),(.160,.171,.0060)): L.append((*tubo([b+[np.cos(t)*r_,np.sin(t)*r_,z] for t in np.linspace(0,2*PI_,45)],g_,up=(0,0,1),m=7,cap=False)[:2],OR))
for i in range(4):
    a0=i*PI_/2+PI_/4
    for j in range(3):
        for k_ in range(3): a=a0+(j-1)*.26;z=.055-.036*k_;o=np.array([np.cos(a),np.sin(a),0]);L.append((*elip(b+o*(.196)+[0,0,z],(.0125,.0125,.0125),6,9),C3))
    for da in(-.52,.52): a=a0+da;o=np.array([np.cos(a),np.sin(a),0]);L.append((*tubo([b+o*.206+[0,0,-.24],b+o*.198+[0,0,-.06]],.0065,m=6)[:2],OR))
for a in(PI_/2,PI_,0): 
    o=np.array([np.cos(a),np.sin(a),0]);c=b+o*.206+[0,0,-.150];R=alinea([0,0,1],o);L+=[(*torno(c,[(-.006,.052),(.004,.052),(.010,.040),(.011,.0)],20,R),OR)]+[(*elip(c+R@np.array([np.cos(t)*.030,np.sin(t)*.030,.012]),(.013,.013,.006),6,9,R),C3) for t in np.arange(6)*PI_/3]+[(*elip(c+R@np.array([0,0,.014]),(.012,.012,.008),7,10,R),ON)]
L+=[(*tubo(spl([b+[-.060,0,.235],b+[-.055,0,.290],b+[0,0,.330],b+[.055,0,.290],b+[.060,0,.235]],14),.0175,up=(0,1,0),m=9)[:2],C2)];fijo(L,'spine02','campanaS','metal');cadena('bad','spine02',np.array([b+[0,0,-.12],b+[0,0,-.27],b+[0,0,-.41]]),r=.03,g=8,k=4.5,kf=.4,d=.95,c=0);v,f,c=une([(*tubo([b+[0,0,-.12],b+[0,0,-.34]],.0105,m=7)[:2],M2),(*elip(b+[0,0,-.375],(.048,.048,.048),10,15),C2)]);mete('badajo',v,f,c,'metal',None,wc=reparte('bad',v))
def soga(L,r,n,nom,peso,cs=(BL,B2)):
    Q=spl(L,n);t_=nor(np.gradient(Q,axis=0));G=[];u=nor(np.cross(t_,np.tile([.1,.2,1.],(n,1))));u=u/np.linalg.norm(u,axis=1,keepdims=True);t_=t_/np.linalg.norm(t_,axis=1,keepdims=True);w=np.cross(t_,u)
    for ph in range(3): a=np.arange(n)*.62+ph*2.094;G.append((*tubo(Q+u*(np.cos(a)*r*.52)[:,None]+w*(np.sin(a)*r*.52)[:,None],r*.62,m=6)[:2],cs[ph%2] if ph<2 else B3))
    fijo(G,peso,nom,'tela')
for s in(1,-1):
    top_=np.asarray(sobre_prenda(U,[s*.165,yn+.01,Z(1.06)])[0])+[0,0,.030];F1=np.asarray(sobre_prenda(U,frente(.80,s*.185,.03))[0])+[0,-.030,0];F2=np.asarray(sobre_prenda(U,frente(.50,s*.215,.03))[0])+[s*.012,-.026,0];F3=np.asarray(sobre_prenda(U,[s*.260,cw0+.04,Z(.30)])[0])+[s*.026,0,0];soga([b+[s*.050,-.03,.300],b+[s*.10,-.12,.24],top_+[0,.05,.0],top_,F1,F2,F3,b+[s*.200,-.04,-.20]],.021,64,'sogaS','spine02')
fijo([(*tubo([b+[-.215,-.02,-.215],b+[.215,-.02,-.215]],.0001,m=4)[:2],MA)],'spine02','nada','plas') if 0 else None
# ---- faldon de la tunica, delantal granate con sello, faja de cuerda y nudo
tf=lambda t,a,v:np.where((t>.90)[:,None],hx(GR),np.where(((t>.86)&(t<=.90))[:,None],hx(OR),np.where((np.abs(((np.degrees(a)/24)%1)-.5)<.08)[:,None],hx(N2),hx(NA))));falda(-.02,.44,.10,tf,off=.040,nc=12,seg=2,n='fal',filas=20,forro=N2,r=.05,nt=22,tabla=.009)
falda(-.01,.42,.07,lambda t,a,v:np.where((t>.90)[:,None]|(np.abs(np.degrees(a))>25)[:,None],hx(OR),mix(hx(GR),hx(G3),suave(t*.7))),ang=(-29,29),off=.060,nc=5,seg=2,n='del',filas=18,nt=9,forro=G2,r=.05);q,n_=enfal('del',0,Z(-.01)-.215,.006);R=alinea([0,0,1],n_);A_=[(*torno(q,[(-.003,.0),(-.002,.068),(.003,.066),(.004,0)],24,R),OR),(*torno(q,[(.003,.052),(.005,.050),(.006,0)],22,R),GR)]+[(*elip(q+R@np.array([np.cos(t)*.027,np.sin(t)*.027,.007]),(.0175,.0100,.004),6,9,R@giro(0,0,np.degrees(t))),O3) for t in np.arange(8)*PI_/4]+[(*elip(q+R@np.array([0,0,.009]),(.011,.011,.005),7,10,R),OR)];cosef('del',A_,'loto','metal')
e_=elipse(-.01,.058)
for dz in(-.018,.018): 
    L=np.array([e_(a)+[0,0,dz] for a in np.linspace(0,2*PI_,121)]);o=np.array([[np.sin(a),-np.cos(a),0] for a in np.linspace(0,2*PI_,121)]);fijo([(*tubo(L+o*(np.cos(np.linspace(0,2*PI_,121)*20+j*2.09)*.0075)[:,None]+np.outer(np.sin(np.linspace(0,2*PI_,121)*20+j*2.09)*.0095,[0,0,1]),.0098,up=(0,0,1),m=5,cap=False)[:2],[BL,B2,B3][j]) for j in range(3)],'spine05','sogaF','tela')
q=e_(.62)+[0,-.022,0];fijo([(*elip(q,(.036,.030,.032),9,13),BL)],'spine05','nudoS','tela');[cinta(f'cs{i}','pelvis',[q,q+[dx,-.034,-l_*.5],q+[dx*1.6,-.046,-l_]],.0155,BL,th=1.,seg=2,g=6,k=7,c=64,nn=8,pt=GR) for i,(dx,l_) in enumerate(((.022,.27),(-.020,.21)))]
# ---- vendas en los antebrazos con pulsera de cuentas, bombachos, vendas de piernas, geta de tabla
funda2('b',1.16,2.08,.013,BL,nom='vendaB',suav=2,sub=1,dec=.55,arr=1.,zonas=[(lambda Q,c:.0030-np.abs(((bz(c)*.232+.018*np.sin(np.arctan2(Q[:,1]-cw0,Q[:,2]-.3)))/.034)%1-.5)*.034,B3)],alto_=(OR,.0080,.015,'metal'))
fn=rama('R','b');d=nor(fn(1.95)-fn(1.8));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);fijo([(*elip(fn(1.88)+(x*np.cos(a)+y*np.sin(a))*.060,(.0200,)*3,7,10),[MA,OR,M3,NA][i%4]) for i,a in enumerate(np.arange(12)*PI_/6)],{'lowerarm01.R':1},'pulseraS','brillo')
pant(N2,z1=.02,t1=1.30,off=.022,ancho=(.8,.7,.050),sim=dict(frames=16,sobra=.07,rig=8),nom='bombacho',dec=.5,sub=0,arr=1.2,bajo=(GR,.0110,.020))
funda2('p',1.26,2.0,.014,BL,nom='vendaP',suav=2,sub=1,dec=.55,arr=1.,zonas=[(lambda Q,c:.0032-np.abs(((Q[:,2]+.10*np.sin(np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.165)))/.036)%1-.5)*.036,B3)])
piesE('#ecb084','#b0704c','#ffe0c8',ancho=1.12,largo=1.05,alto=1.1)
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];sg=1 if s=='L' else -1;x0=q[:,0].mean()+sg*.004;zb=q[:,2].min();yb=bon('foot.'+s)[1];L=[(*caja([x0,yb-.050,zb-.012],[.068,.138,.013],None,.3),M3)]+[(*caja([x0,yb+dy,zb-.040],[.064,.018,.020],None,.2),MA) for dy in(-.105,.012)];to=np.array([x0-sg*.014,yb-.122,zb+.018]);L+=[(*tubo(spl([to,[x0-k_*sg*.034,yb-.088,zb+.072],[x0-k_*sg*.058,yb-.028,zb+.066],[x0-k_*sg*.064,yb+.006,zb+.006]],12),.0125,m=7)[:2],GR) for k_ in(1,-1)];fijo(L,{'foot.'+s:1},'geta','plas')
X['suela']=.060
def mk(k,po,**q): return [po([(np.sin(t)*r_+x,.690+y+np.cos(t)*r_*1.15) for t in np.linspace(0,2*PI_,11)[:-1]],'#c08a2a',.9) for x,y,r_ in((0,.050,.011),(.042,.018,.010),(-.042,.018,.010),(0,-.006,.010))] if k else None
termina();caraw(**{**HOMBRE,**dict(ojo=('#2a1408','#6a3e1c','#d8a868'),ceja='#f4ece0',cg=.001,cy=.545,ct=-.01,eh=.054,R=.050,ab=.80,bs='sonrisa',bw=.13,rubor=.45,arrugas=1.3,gb=1,pest=.4,labio='#b8705a',labio2='#d8947c',marcas=mk)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'sopo')
