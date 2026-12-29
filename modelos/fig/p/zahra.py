cuerpo('zahra',g='f',mus=.60,peso=.26,pier=.55,hom=.05,cint=.50,H=.274,piel='#c47a4a',piel2='#844a2c',mano=.45)
cabeza(mand=.95,nariz=.98,labio=1.15,pomulo=.8,menton=1.02)
PE,P2,P3,QU,Q2,Q3,Q4,OR,ON,O3,TU,T2,LI,L2,L3,NE,VE='#2a1c28','#150d16','#54384c','#a02c44','#641a34','#d8566a','#ff9a96','#f2be48','#a87626','#ffe69a','#34ccc0','#1c8088','#f4e4c4','#d4b88c','#a8885c','#1c1220','#c8f03a'
yn=bon('neck01')[1]
def placaQ(c,R,rx,ry,h,col,bor=OR,cr=.0,n=9,m=18,ar=None):
    """placa de quitina: cupula con cresta y borde"""
    v,f=elip([0,0,0],(rx,ry,h),n,m,None,0,.5);v=v.copy();v[:,2]+=cr*np.exp(-(v[:,0]/(rx*.22))**2)*np.clip(v[:,2]/h,0,1);cc=np.tile(hx(col),(len(v),1));cc[v[:,2]>h*.80]=hx(Q3 if col==QU else col);e=v[-m:];L=[(v@R.T+c,f,cc)]
    if bor: L.append((*tubo(np.concatenate([e,e[:1]])@R.T+c,.0050 if ar is None else ar,up=R[:,2],m=6,cap=False)[:2],bor))
    return L
# ---- pelo negro con raya al medio, flequillo egipcio, coletas laterales con anillas, moño del que salen las pinzas
casco(lo=.82,lat=.44,nuca=.18,vol=.070,surcos=24,col=PE,peina=.9)
for i,a in enumerate((-40,-29,-18,-7,4,15,26,37)): gordo([sobre(a*.4,.95,.08),sobre(a*.8,.87,.165),sobre(a,.74,.185),sobre(a*1.03,.635,.165),sobre(a*1.04,.565-.0011*abs(a),.165)],.036,.018,col=PE if i%2 else P2,pt=P3 if i%3==0 else PE,n=10,punta=.62)
for s in(1,-1):
    for j,(a,l_) in enumerate(((58,.30),(72,.38),(88,.40))): k=f'la{s}{j}';b=sobre(s*a,.46,.15);LK=[b,b+[s*.010,-.016,-l_*.33],b+[s*.012,-.022,-l_*.66],b+[s*.018,-.018,-l_]];cadena(k,'head',np.array(LK)+O,r=.018,g=5,k=7,kf=.6,d=.9,c=1|2|32);gordo([sobre(s*a*.85,.82,.11),sobre(s*a,.62,.165)]+LK,.034,.019,col=PE if j%2 else P2,pt=QU,g0=.78,g1=.92,n=14,cad=k,punta=.42);Q=spl(np.array(LK),30);v,f,c=une([(*torno(Q[i],[(-.008,.0165),(-.006,.0200),(.006,.0200),(.008,.0165)],12,sy=.95),c_) for i,c_ in((11,OR),(19,TU),(26,OR))]);mete('anillaP',v+O,f,c,'metal',None,wc=reparte(k,v+O))
melena2((112,130,148,166,184,202,220,238,250),(P2,PE,P2,PE),(.40,.46,.50,.52,.52,.50,.46,.40),'me',w=.042,th=.021,u0=.32,sal=.14,pt=QU,abre=.030,ond=.006,seg=4,n=14,g=5,g0=.80)
# pinzas de escorpion articuladas a modo de tocado
for s in(1,-1):
    b=sobre(s*36,.93,.06);J_=[b,b+[s*.034,.004,.050],b+[s*.080,-.004,.085],b+[s*.104,-.016,.140]];L=[]
    for i in range(3): p,q=np.array(J_[i]),np.array(J_[i+1]);d=nor(q-p);R=alinea([0,0,1],d);l=np.linalg.norm(q-p);L+=[(*torno((p+q)/2,[(-l*.50,.010),(-l*.40,.0175),(-l*.05,.0195),(l*.34,.0205),(l*.50,.013)],11,R),QU if i!=1 else Q2),(*torno((p+q)/2,[(l*.30,.0220),(l*.42,.0215)],11,R),OR)]
    pw_=np.array(J_[3]);d=nor([s*.10,-.30,1.]);x=nor(np.cross(d,[0,1,0]));x=x*np.sign(x[0]*s);y=np.cross(d,x);e=Esc(.0050);e.elip(pw_+d*.030,[.034,.026,.036],QU,k=.012).cap([pw_+d*.040+x*.014,pw_+d*.080+x*.036,pw_+d*.125+x*.030,pw_+d*.152+x*.004],[.022,.021,.014,.002],QU,k=.012,n=10).cap([pw_+d*.036-x*.018,pw_+d*.072-x*.026,pw_+d*.108-x*.018,pw_+d*.138-x*.001],[.017,.015,.010,.002],Q3,k=.008,n=10)
    for t_,sg in((.080,1),(.098,1),(.114,1)): e.elip(pw_+d*t_+x*(.016-.02*(t_-.08)),[.006,.006,.005],O3,k=.004)
    v,t=e.malla(1300);L.append((v,[tuple(i) for i in t],e.colores(v,.0035)));L.append((*tubo([pw_+d*.012+(x*np.cos(q)+y*np.sin(q))*.0215 for q in np.linspace(0,2*PI_,19)],.0045,up=d,m=6,cap=False)[:2],OR));cab(L,'pinzas','brillo')
# diadema de oro con escarabajo de turquesa y velo de cuentas
hc=np.array([0,.018,.74*HC]);AC=[(*tubo([hc+[np.sin(t)*.127,-np.cos(t)*.140,.010*np.cos(t)] for t in np.linspace(0,2*PI_,49)],lambda t,q:np.sqrt(1/((np.cos(q)/.0052)**2+(np.sin(q)/.0120)**2)),up=lambda q:q-hc,m=8,cap=False)[:2],OR)];p=hc+[0,-.150,.016];AC+=[(*elip(p,(.021,.012,.026),10,14),TU),(*elip(p+[0,-.003,.024],(.013,.009,.009),8,11),T2),(*tubo([p+[0,-.0125,.014],p+[0,-.0125,-.022]],.0016,m=4)[:2],T2),(*tubo([p+[np.cos(t)*.0225,.001,np.sin(t)*.0275] for t in np.linspace(0,2*PI_,23)],.0040,up=(0,1,0),m=6,cap=False)[:2],OR)]+[pluma1(p+[s*.018,.004,.004],[s*.95,-.0,.28-.30*j],[0,-1,.1],.056-.008*j,.0105,OR if j%2==0 else TU,pt=O3,curva=.12,m=6) for s in(1,-1) for j in range(3)];cab(AC,'diademaZ','metal')
for i in range(-5,6):
    if abs(i)<2: continue
    t=i*.17;q=hc+[np.sin(t)*.133,-np.cos(t)*.147,-.006];l_=.020+.010*(abs(i)%2);cab([(*elip(q-[0,0,l_*k_],(.0040,)*3,5,7),TU if k_==1. else OR) for k_ in(.3,.65,1.)],'cuentasD','brillo')
for s in(1,-1): p=sobre(s*84,.25,.05)+[s*.012,-.006,-.006];cab([(*tubo([p+[0,np.cos(q)*.0185,np.sin(q)*.0185-.012] for q in np.linspace(0,2*PI_,21)],.0050,up=(1,0,0),m=7,cap=False)[:2],OR),(*elip(p+[0,-.0,-.038],(.008,.006,.011),7,10),TU)],'aroZ','metal')
# ---- coraza de quitina: peto de cupulas, segmentos ventrales solapados, espaldar de placas, gorguera de oro
CM=top(Q2,z0=.0,manga=.02,cuello=-.045,off=.005,arr=0,dec=.6,sub=0,nom='base',gl=.2)
fz=lambda Q,c:np.where(bw(c)>.35,-1,np.minimum(Z(.86)+.030*np.sin(np.clip(np.abs(Q[:,0])/.125,0,1)*PI_)*(Q[:,1]<cw0+.03)-Q[:,2],Q[:,2]-Z(.02)))
PT=prenda('coraza',fz,lambda Q,c:.017+.007*np.abs(np.sin(np.clip((.60-c['z'])/.108,0,9)*PI_))**.6*(c['z']<.60),QU,suav=4,dec=.5,sub=1,borde=.014,forro=Q2,gl=.28,mat='plas',pliegues=None,zonas=[(lambda Q,c:np.where(c['z']<.605,.0062-np.abs((((.60-c['z'])/.108)+.5)%1-.5)*.040,-1),Q2),(lambda Q,c:np.where((c['z']<.60)&(Q[:,1]<cw0),.040+.012*c['z']-np.abs(Q[:,0]),-1),Q3)]);[filo(PT,l_,.0064,OR,alto=.011,mat='metal',nom='ribCz') for l_ in PT.lz]
for i in range(6): z=.60-.108*i;costura(PT,[frente(z+.028,-.108,.04),frente(z+.004,-.052,.04),frente(z-.012,0,.045),frente(z+.004,.052,.04),frente(z+.028,.108,.04)],.0040,OR,alza=.004,alto=.007,mat='metal',nom='filoV',n=20)
p,n_,_=sobre_prenda(PT,frente(.70,0,.03));p=np.asarray(p);fijo([(*elip(p+[0,-.010,0],(.024,.014,.030),10,15),TU),(*tubo([p+[np.cos(t)*.0255,-.012,np.sin(t)*.0315] for t in np.linspace(0,2*PI_,25)],.0048,up=(0,1,0),m=6,cap=False)[:2],OR)]+[(*tubo(spl([p+[s*.024,-.008,.010],p+[s*.056,-.002,.026],p+[s*.086,.006,.012]],9),lambda t,q:.0058*(1-t*.7),m=6)[:2],OR) for s in(1,-1)]+[(*tubo(spl([p+[s*.022,-.008,-.012],p+[s*.050,-.0,-.030],p+[s*.078,.010,-.022]],9),lambda t,q:.0050*(1-t*.7),m=6)[:2],OR) for s in(1,-1)],'spine02','broche','metal')
for i in range(6): z=.92-.150*i;q=espalda(z,0,.016);R=giro(-90)@giro(0,0,180);fijo(placaQ(q,np.column_stack([[1,0,0],[0,.28,.96],[0,.96,-.28]]),.078-.005*i,.060,.030,QU if i%2==0 else Q2,cr=.012,n=7,m=16),{'spine01':max(0,1-i*.25),'spine03':min(1,i*.25)} if i<4 else {'spine04':.6,'spine05':.4},'espaldarQ','brillo')
GO=[(OR,.0078),(TU,.0072),(OR,.0066),(LI,.0066),(OR,.0062)]
US=[]
for j,(c_,g_) in enumerate(GO):
    L=[[np.sin(a)*(.070+.0185*j)*1.12,yn-.004-np.cos(a)*(.066+.021*j),Z(1.16-.024*j-.052*j*max(0,np.cos(a))-.030*j*max(0,-np.cos(a)))] for a in np.linspace(0,2*PI_,30,endpoint=False)];correa((CM,PT),L,g_,c_,alto=.0125,alza=.008+.0012*j,n=60,mat='metal' if c_==OR else 'tela',nom='usej',pat=None if j!=3 else (lambda t,a,v:np.where((np.sin(t*2*PI_*24)>0)[:,None],hx(Q3),hx(LI))));US=L
UM=une_m(CM,PT);GT=[]
for i,a in enumerate(np.linspace(-1.35,1.35,17)):
    p,n_,_=sobre_prenda(UM,[np.sin(a)*.166,yn-.004-np.cos(a)*.166,Z(1.035-.27*max(0,np.cos(a)))]);n_=nor(n_);p=np.asarray(p)+n_*.012;GT.append((*tubo([p+[0,0,.004],p+n_*.004-[0,0,.014],p+n_*.004-[0,0,.032]],lambda t,q:.0072*np.sin(PI_*np.clip(t*.75+.08,0,1))+.0004,m=6)[:2],TU if i%2 else OR))
fijo(GT,'spine01','gotasU','brillo')
# hombreras de tres placas con pincho, brazales segmentados y garras de oro
for s in 'LR':
    sg=1 if s=='L' else -1;fn=rama(s,'b');d=nor(fn(.8)-fn(.1));L=[]
    for i in range(3): R=giro(0,sg*(24+16*i));L+=placaQ(fn(.02+.155*i)+np.array([sg*.004,0,.030-.012*i]),R,.076-.009*i,.080-.009*i,.052,QU if i%2==0 else Q2,cr=.012,n=7,m=18)
    p=fn(.02)+np.array([sg*.018,0,.078]);L.append((*tubo(spl([p,p+[sg*.018,.0,.030],p+[sg*.052,.004,.056]],8),lambda t,q:.0135*(1-t)**.8+.0006,m=8)[:2],O3));fijo(L,{'upperarm01.'+s:.85,'spine01':.15},'hombroQ','brillo')
seg=lambda Q,c:.0040-np.abs(((bz(c)-1.16)/.135)%1-.5)*.030
funda2('b',1.16,1.92,lambda Q,c:.013+.006*np.abs(np.sin((bz(c)-1.16)/.135*PI_))**.6,QU,nom='brazalQ',suav=2,sub=1,dec=.55,gl=.28,mat='plas',zonas=[(lambda Q,c:.0055-np.abs(((bz(c)-1.16)/.135+.5)%1-.5)*.031,OR)],alto_=(OR,.0075,.014,'metal'),bajo=(OR,.0062,.011,'metal'));aro('b',.66,.009,.0085,OR,alto=.015,mat='metal');[fijo([(*elip(rama(s,'b')(.66)+[0,-.058,0],(.012,.009,.014),8,11),TU)],{'upperarm01.'+s:1},'gemaB','brillo') for s in 'LR']
for s in 'LR': fn=rama(s,'b');fijo([(*tubo([fn(1.30)+[0,.044,.01],fn(1.20)+[0,.074,.02],fn(1.08)+[0,.090,.03]],lambda t,q:.0125*(1-t)**.8+.0006,m=8)[:2],O3)],{'lowerarm01.'+s:1},'espolon','brillo')
garras(OR,.024);X['unas']=OR
# ---- faldellin: plaquetas de quitina, pano de lino delantero bordado, panos traseros, cinturon de oro con colgantes
def ln(t,a,v): d=np.degrees(a)%360;d=np.where(d>180,d-360,d);e_=np.minimum(np.abs(d+0),180);b=(t>.94);zg=np.abs(((d/9)%1)-.5)*2;return np.where(b[:,None],hx(OR),np.where(((t>.80)&(t<.92))[:,None],np.where((zg*.10<(t-.80))[:,None],hx(TU),hx(QU)),np.where(((t>.765)&(t<=.80))[:,None],hx(OR),hx(LI))))
falda(.02,.86,.05,ln,ang=(-24,24),off=.030,nc=5,seg=4,n='del',filas=36,nt=10,forro=L2,r=.045)
falda(.02,.92,.12,ln,ang=(118,242),off=.026,nc=8,seg=4,n='tra',filas=36,nt=18,tabla=.004,forro=L2,r=.045)
e_=elipse(.04,.036);
for s in(1,-1):
    for j,a0 in enumerate((.62,1.02,1.42,1.82)):
        k=f'pl{s}{j}';a=s*a0;p=e_(a);o=np.array([np.sin(a),-np.cos(a),0]);x=np.array([np.cos(a),np.sin(a),0]);kk=np.array([p,p+o*.030+[0,0,-.13],p+o*.050+[0,0,-.27]]);cadena(k,'pelvis',kk,r=.045,g=6,k=10,kf=.5,d=.85,c=64);L=[]
        for i in range(4): c=p+o*(.016+.013*i)+[0,0,-.030-.066*i];dn=nor([0,0,-1.]+o*.18);R=np.column_stack([x,np.cross(nor(np.cross(x,dn)),x),nor(np.cross(x,dn))]);R=R if R[:,2]@o>0 else np.column_stack([-x,R[:,1],-R[:,2]]);L+=placaQ(c,R,.052-.005*i,.050,.020,QU if i%2==0 else Q2,cr=.008,n=6,m=14,ar=.0040)
        v,f,c=une(L);mete('plaquetas',v,f,c,'brillo',None,wc=reparte(k,v))
cinto(.03,OR,off=.040,alto=.026,g=.0090,heb=None,mat='metal');q=e_(0)+[0,-.012,0];fijo([(*elip(q,(.034,.016,.034),10,16),TU),(*tubo([q+[np.cos(t)*.035,-.004,np.sin(t)*.035] for t in np.linspace(0,2*PI_,27)],.0065,up=(0,1,0),m=7,cap=False)[:2],OR)]+[(*tubo(spl([q+[s*.036,0,0],q+[s*.060,.002,.022],q+[s*.074,.008,.044],q+[s*.056,.004,.056]],10),lambda t,qq:.0085*(1-t*.7),m=7)[:2],OR) for s in(1,-1)]+[(*elip(e_(a)+np.array([np.sin(a),-np.cos(a),0])*.012,(.010,.010,.012),7,10),TU if i%2 else Q3) for i,a in enumerate(np.linspace(.8,2*PI_-.8,14))],'spine05','hebZ','brillo')
# ---- cola de escorpion: ocho anillos articulados que se arquean por encima, ampolla de veneno y aguijon
b=espalda(-.02,0,.030);kc=np.array([b,b+[0,.130,-.055],b+[0,.280,-.030],b+[0,.400,.110],b+[0,.460,.300],b+[0,.460,.500],b+[0,.390,.690],b+[0,.260,.840],b+[0,.090,.920]]);cadena('col','pelvis',kc,r=.05,g=0,k=24,kf=.25,d=.84,c=0);L=[]
for i in range(8):
    p,q=kc[i],kc[i+1];d=nor(q-p);R=np.column_stack([[1,0,0],np.cross(d,[1,0,0]),d]);l=np.linalg.norm(q-p);r_=.066*(1-.058*i);c=(p+q)/2;L+=[(*torno(c,[(-l*.52,r_*.50),(-l*.44,r_*.84),(-l*.10,r_*.98),(l*.28,r_*1.06),(l*.44,r_*.96),(l*.52,r_*.62)],16,R,sx=1.08,sy=.88),QU if i%2==0 else Q2),(*torno(c,[(l*.24,r_*1.10),(l*.34,r_*1.10)],16,R,sx=1.08,sy=.88,cap=False),OR)]+[(*elip(c+R@np.array([sx*r_*.70,sy*r_*.62,l*.12]),(.0085,.0085,.0085),5,8),O3) for sx in(1,-1) for sy in(1,-1)]
d=nor(kc[-1]-kc[-2]);t0_=kc[-1]+d*.050;L+=[(*elip(t0_,(.050,.050,.062),12,18,alinea([0,0,1],d)),Q3),(*elip(t0_+[0,0,.004],(.0505,.0505,.030),10,18,alinea([0,0,1],d)),VE),(*torno(kc[-1],[(-.012,.030),(.0,.040),(.012,.034)],16,alinea([0,0,1],d)),OR)]+[(*tubo(spl([t0_+d*.052,t0_+d*.100+[0,0,-.012],t0_+d*.135+[0,0,-.060],t0_+d*.128+[0,0,-.112]],14),lambda t,q:.0245*(1-t)**.75+.0006,m=10)[:2],O3),(*elip(t0_+d*.128+[0,0,-.122],(.0085,.0085,.013),7,10),VE)]
v,f,c=une(L);mete('colaE',v,f,c,'brillo',None,wc=reparte('col',v))
# ---- grebas segmentadas con rodillera de espina, sandalias de oro
funda2('p',1.10,1.92,lambda Q,c:.014+.008*np.abs(np.sin((pz(c)-1.10)/.137*PI_))**.6,QU,nom='grebaQ',suav=2,sub=1,dec=.55,gl=.28,mat='plas',alto_=(OR,.0085,.016,'metal'),bajo=(OR,.0070,.012,'metal'),zonas=[(lambda Q,c:.0060-np.abs(((pz(c)-1.10)/.137+.5)%1-.5)*.050,OR)])
for s in 'LR': r=rama(s,'p');c=r(1.02)+[0,-.040,0];L=placaQ(c+[0,-.012,0],giro(88),.056,.066,.040,QU,cr=.014,n=8,m=18);L.append((*tubo(spl([c+[0,-.050,.010],c+[0,-.078,.030],c+[0,-.086,.066]],8),lambda t,q:.0140*(1-t)**.8+.0006,m=8)[:2],O3));fijo(L,{'lowerleg01.'+s:.5,'upperleg01.'+s:.5},'rodillaQ','brillo')
aro('p',.42,.010,.0092,OR,alto=.017,mat='metal');[fijo([(*elip(rama(s,'p')(.42)+[0,-.092,0],(.013,.010,.015),8,11),TU)],{'upperleg01.'+s:1},'gemaP','brillo') for s in 'LR'];pant(Q2,z1=.04,t1=.30,off=.006,sim=None,arr=0,dec=.7,sub=0,nom='short')
piesE('#c47a4a','#844a2c',OR,ancho=.84,largo=.98);X['suela']=.016
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];sg=1 if s=='L' else -1;x0=q[:,0].mean()+sg*.004;zb=q[:,2].min();yb=bon('foot.'+s)[1];v,f=caja([x0,yb-.048,zb-.009],[.052,.118,.009],None,.4);L=[(v,f,ON)]+[(*tubo([[x0+np.sin(t)*(.052+.002*k_),yb-.095+.050*k_,zb+.018+(.056-.004*k_)*np.cos(t)] for t in np.linspace(-1.5,1.5,13)],lambda t,q:np.sqrt(1/((np.cos(q)/.0042)**2+(np.sin(q)/.0095)**2)),up=lambda q:q-[x0,0,zb],m=8)[:2],OR) for k_ in(0,1)];L.append((*elip([x0,yb-.095,zb+.080],(.011,.013,.007),7,10),TU));fijo(L,{'foot.'+s:1},'sandaliaZ','metal')
def mk(k,po,**q):
    if k: return [po([(0,.715),(.013,.675),(0,.635),(-.013,.675)],'#34ccc0',.95)]+[po([(s*.030,.688),(s*.040,.672),(s*.030,.656),(s*.020,.672)],'#f2be48',.95) for s in(1,-1)]
    return [po([(s*.245,.415),(s*.375,.470),(s*.362,.440),(s*.255,.392)],'#1c1220') for s in(1,-1)]+[po([(s*.165,.310),(s*.185,.310),(s*.190,.230),(s*.178,.205),(s*.168,.230)],'#1c1220',.9) for s in(1,-1)]
termina();caraw(ojo=('#8a3a00','#f4a42a','#fff0a0'),pup=.42,ceja='#1c1018',cg=.022,ct=.10,ca=.01,labio='#8a1a34',labio2='#c83a54',parpado='#34b8b0',inc=.052,ab=.82,pest=1.4,rubor=.18,bs='torcida',marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'zahra')
