cuerpo('kuku',g='m',mus=.40,peso=.28,pier=-.10,hom=-.20,cint=.05,H=.312,piel='#f2c49c',piel2='#c08a62',mano=.55)
cabeza(mand=1.0,moflete=1.12,nariz=.80,narizx=1.1,labio=.9,oreja_g=1.35)
PA,P2,P3,P4,NA,N2,N3,RO,R2,R3,OR,ON,MA,M2,M3,BL,B2,B3,VE='#eac876','#c49a4a','#a07a34','#fae6a4','#f79a30','#cc6a1a','#ffc05c','#c23830','#8a2226','#e8604a','#f0bc44','#a87426','#8a5a34','#5a3820','#b48050','#fbf4e4','#dccdb8','#b8a890','#5a9a48'
yn=bon('neck01')[1]
# ---- cabeza rapada con pelusilla, puntos de novicio, mechon unico rebelde
casco(lo=.86,lat=.60,nuca=.38,vol=.004,surcos=40,col='#a88a78',am=.002);gordo([sobre(0,.965,.0),sobre(0,.93,.09)+[0,0,.020],sobre(6,.86,.18)+[0,0,.030],sobre(16,.78,.20)],.022,.013,col='#4a3228',pt='#7a5640',n=10,punta=.12)
# ---- sombrero de paja gigantesco trenzado, con parche, flor, remate y barboquejo rojo
hc=np.array([0,.016,.80*HC]);Rh=giro(-10,3,0);T8=lambda v:hc+np.asarray(v,float)@Rh.T;nA=96;a_=np.linspace(0,2*PI_,nA,endpoint=False);pf=[(.300,-.034),(.296,-.028),(.262,-.010),(.222,.014),(.182,.042),(.142,.072),(.104,.102),(.068,.130),(.036,.152),(.012,.164),(.0,.166)];V_=[];C_=[]
rg=np.random.default_rng(3)
for i,(r_,z_) in enumerate(pf): w_=(.010*np.sin(a_*3+.6)+.006*np.sin(a_*7))*(r_/.3)**2;hr=(.0022*np.where(np.arange(nA)%2==0,1,-1))*(i>1)*(r_>.03);V_.append(np.stack([np.sin(a_)*r_,-np.cos(a_)*r_,z_+w_+hr],1));sh_=((np.arange(nA)//2+i)%2==0);C_.append(np.where(sh_[:,None],hx(PA),hx(P2 if i%3==0 else '#dcb862')))
V_=np.concatenate(V_);nr=len(pf);F_=[(i*nA+j,i*nA+(j+1)%nA,(i+1)*nA+(j+1)%nA,(i+1)*nA+j) for i in range(nr-1) for j in range(nA)];n0=normales(V_,F_);F_=F_ if n0[:,2].mean()>0 else [f[::-1] for f in F_];n0=normales(V_,F_);m_=len(V_);C_=np.concatenate(C_);ci=np.tile(hx(P3),(m_,1));ci[np.tile(np.arange(nA)%8<2,nr)]=hx(M3);AC=[(T8(np.concatenate([V_+n0*.002,V_-n0*.005])),F_+[tuple(i+m_ for i in f[::-1]) for f in F_],np.concatenate([C_,ci]))]
for r_,z_,g_,c_ in((.301,-.030,.0085,P2),(.222,.018,.0040,P3),(.142,.076,.0040,P3),(.068,.133,.0040,P3)): AC.append((*tubo(T8([[np.sin(t)*r_,-np.cos(t)*r_,z_+(.010*np.sin(t*3+.6)+.006*np.sin(t*7))*(r_/.3)**2] for t in np.linspace(0,2*PI_,73)]),g_,up=Rh[:,2],m=6,cap=False)[:2],c_))
AC+=[(*tubo([T8([np.sin(q)*.299,-np.cos(q)*.299,-.030]),T8([np.sin(q)*(.299+l_),-np.cos(q)*(.299+l_),-.040+dz])],lambda t,z:.0030*(1-t)+.0006,m=4)[:2],P4 if i%2 else P2) for i,(q,l_,dz) in enumerate(zip(rg.uniform(0,2*PI_,30),rg.uniform(.02,.045,30),rg.uniform(-.015,.018,30)))]
cab(AC,'sombreroP','tela');nz=nor(np.array([0,.028,.040]));G_=[(*elip(T8([0,0,.172]),(.020,.020,.018),8,12),RO),(*torno(T8([0,0,.158]),[(-.004,.030),(.004,.028),(.008,.018)],16,Rh),OR)]
p=T8([-.115,-.125,.047]);R=Rh@alinea([0,0,1],nor([-.40,-.44,.80]));q=[(-.034,-.030),(.032,-.034),(.036,.030),(-.028,.034)];v,f=placa(np.zeros(3),q,.004);v=v@np.array([[1,0,0],[0,0,1],[0,-1,0]],float).T@R.T+p;G_.append((v,f,R3));G_+=[(*tubo([p+R@np.array([a*.93+.006*np.sign(-a)*k_,b*.93,.004]),p+R@np.array([a*1.18,b*1.18,.002])],.0024,m=4)[:2],BL) for a,b in q for k_ in(0,1)]
cab(G_,'remate','tela');p=T8([.150,-.130,.030]);cab(list(flor(p+[0,-.004,.010],.036,BL,OR,n=6,N=nor([.4,-.6,.8])))+[hoja1(p+[.01,0,.004],[s,.1,.3],[.3,-.5,.8],.052,.015,VE,nerv='#9ad070',m=6) for s in(1,-1)],'florS','tela')
for s in(1,-1):
    L=np.array([T8([s*.115,-.010,.060]),sobre(s*92,.62,.06),sobre(s*84,.30,.05),sobre(s*58,.02,.06),[s*.010,-.086,-.028]]);cab([(*tubo(spl(L,18),.0062,m=6)[:2],RO)],'barboq','tela')
q=np.array([0,-.088,-.030]);cab([(*elip(q,(.0125,.0105,.0125),7,11),OR)],'cuentaB','brillo');cinta('bbq','head',np.array([q,q+[.004,-.012,-.05],q+[.0,-.014,-.105]])+O,.0062,RO,th=1.,seg=2,g=6,k=6,c=1|2,nn=7);v,f=tubo([q+[0,-.014,-.105],q+[0,-.014,-.150]],lambda t,z:.007+.007*t,m=9)[:2];mete('borlaB',v+O,f,np.tile(hx(R3),(len(v),1)),'tela',None,wc=reparte('bbq',v+O))
# ---- camisola interior crema cruzada, tunica azafran a un hombro con pliegues, banda granate, rosario
tn=lambda Q,c:np.where(bw(c)>.42,-1,np.minimum(Q[:,2]-Z(.0),(Z(1.10)+(Q[:,0]-.02)*1.55)-Q[:,2]))
CM=top(BL,z0=.02,manga=.62,cuello=-.018,off=.011,arr=1.1,dec=.46,sub=0,nom='camisola',pico=.09,pw_=.06,sim=dict(frames=14,sobra=.05,rig=10),oculta=[tn],puno=(N3,.0080,.014),ribc=(B2,.0065,.012))
TN=prenda('tunica',tn,lambda Q,c:.030+.010*np.exp(-((c['z']-.1)/.2)**2),NA,suav=10,dec=.42,sub=1,borde=.016,forro=N2,sim=dict(frames=16,sobra=.05,rig=10),pliegues=arruga(1.0),zonas=[(lambda Q,c:np.where(bw(c)>.4,-1,.0040-np.abs((((Z(1.10)+(Q[:,0]-.02)*1.55)-Q[:,2])/.060)%1-.5)*.060),N2)]);[filo(TN,l_,.0105,RO,alto=.018,nom='ribT') for l_ in TN.lz]
p,n_,_=sobre_prenda(TN,frente(.88,-.0+.028,.05));fijo([(*elip(p+n_*.010,(.022,.014,.022),9,14),OR),(*tubo([p+n_*.018+np.array([np.cos(t)*.015,0,np.sin(t)*.015]) for t in np.linspace(0,2*PI_,19)],.0032,up=(0,1,0),m=5,cap=False)[:2],ON),(*elip(p+n_*.022,(.007,.005,.007),6,9),RO)],'spine02','brocheT','metal')
RS_=[];L=np.array([[np.sin(a)*.090,yn-np.cos(a)*.12,Z(1.08)-.36*(.5+.5*np.cos(a))**2.0] for a in np.linspace(0,2*PI_,200)]);s0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];U=une_m(CM,TN)
for i in range(30): p,n_,_=sobre_prenda(U,L[np.searchsorted(s0,i/30*s0[-1])]);RS_.append((*elip(p+nor(n_)*.017,(.0165 if i else .021,)*3,7,11),(M3 if i%2 else MA) if i else OR))
fijo(RS_,'spine01','rosario','brillo')
# ---- faldon de la tunica en picos con pespunte, faja de cuerda con calabaza y campanilla
tf=lambda t,a,v:np.where((t>.91)[:,None],hx(RO),np.where(((t>.80)&(t<.835)&(np.sin(np.degrees(a)*.9)>-.2))[:,None],hx(BL),np.where((np.abs(((np.degrees(a)/24)%1)-.5)<.09)[:,None],hx(N2),hx(NA))));falda(.05,.42,.13,tf,ang=(16,374),off=.030,nc=12,seg=2,n='fal',filas=26,forro=N2,r=.045,nt=20,tabla=.008)
e_=elipse(.055,.052)
for j in range(3): fijo([(*tubo([e_(a)+np.array([np.sin(a),-np.cos(a),0])*.007*np.cos(a*18+j*2.09)+[0,0,.010*np.sin(a*18+j*2.09)] for a in np.linspace(0,2*PI_,91)],.0074,up=(0,0,1),m=5,cap=False)[:2],[BL,B2,B3][j])],'spine05','cuerdaF','tela')
q=e_(-.25)+[0,-.014,0];fijo([(*elip(q,(.020,.017,.017),8,12),BL)],'spine05','nudoC','tela');[cinta(f'cu{i}','pelvis',[q,q+[dx,-.022,-l_*.5],q+[dx*1.6,-.034,-l_]],.0080,BL,th=1.,seg=2,g=6,k=7,c=64,nn=7,pt=RO) for i,(dx,l_) in enumerate(((-.02,.20),(.018,.16)))]
q=e_(1.25)+[.010,0,-.050];cadena('cal','pelvis',np.array([q+[0,0,.05],q,q+[0,0,-.075]]),r=.03,g=6,k=9,kf=.6,d=.85,c=64);v,f,c=une([(*torno(q,[(-.076,.0),(-.072,.024),(-.048,.041),(-.020,.036),(-.004,.021),(.012,.024),(.028,.019),(.036,.011),(.050,.0105)],16),'#d8923a'),(*torno(q,[(.048,.013),(.062,.012),(.064,0)],10),M2),(*tubo([q+[np.cos(t)*.023,np.sin(t)*.023,-.003] for t in np.linspace(0,2*PI_,19)],.0055,up=(0,0,1),m=6,cap=False)[:2],RO)]);mete('calabaza',v,f,c,'brillo',None,wc=reparte('cal',v))
# ---- escoba enorme cruzada a la espalda con ramas, atada con cuerda
b=espalda(.55,0,.090);d=nor([.60,.05,.80]);p0,p1=b-d*.52,b+d*.44;L=[(*tubo([p0,b,p1],lambda t,q:.0125*(1+.10*np.sin(t*60)*np.sin(q*2)),m=9)[:2],MA)]+[(*torno(p0+d*(.05+.13*i),[(-.006,.0135),(0,.0150),(.006,.0135)],10,alinea([0,0,1],d)),M2) for i in range(6)];x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x)
for i in range(46): q_=i*2.4;r_=.030*np.sqrt((i+1)/46);o=x*np.cos(q_)*1.35+y*np.sin(q_)*.8;l_=.26+.05*np.sin(i*1.7);L.append((*tubo([p1-d*.02+o*r_,p1+d*.05+o*r_*1.05,p1+d*l_*.6+o*r_*2.4,p1+d*l_+o*r_*4.2+[0,0,-.012]],lambda t,q:.0056*(1-t*.72),m=5)[:2],[P2,P3,PA,M3][i%4]))
for z_ in(.0,.030,.056): L.append((*torno(p1+d*z_,[(-.006,.036),(0,.042),(.006,.036)],16,alinea([0,0,1],d),cap=False),RO if z_==.03 else M2))
fijo(L,'spine02','escoba','tela');correa((CM,TN),[frente(1.02,.095,.05),frente(.80,.060,.06),frente(.50,-.02,.06),frente(.22,-.115,.06),[-.18,cw0+.02,Z(.12)],espalda(.30,-.09,.05),espalda(.60,0,.05),espalda(.92,.085,.05),[.105,cw0+.02,Z(1.08)]],.0055,M2,alto=.0125,alza=.007,nom='correaE')
# ---- vendas en antebrazos con cuentas, pantalon bombacho remendado, vendas en las piernas, sandalias de paja
funda2('b',1.22,2.05,.010,BL,nom='vendaB',suav=2,sub=1,dec=.55,arr=1.0,zonas=[(lambda Q,c:.0026-np.abs(((bz(c)*.232+.018*np.sin(np.arctan2(Q[:,1]-cw0,Q[:,2])))/.030)%1-.5)*.030,B3)],alto_=(B2,.0065,.010,'tela'));aro('b',1.95,.014,.0085,MA,lados='R',alto=.009);fijo([(*elip(rama('L','b')(1.93)+np.array([.0,np.cos(q)*.042,np.sin(q)*.042]),(.0115,)*3,6,9),[MA,OR,M3][i%3]) for i,q in enumerate(np.arange(11)*2*PI_/11)],{'lowerarm01.L':1},'pulseraC','brillo')
PT=pant(B2,z1=.08,t1=1.20,off=.018,ancho=(.8,.7,.038),sim=dict(frames=14,sobra=.06,rig=9),nom='pantalon',dec=.5,sub=0,arr=1.1,bajo=(N2,.0085,.016));p,n_,_=sobre_prenda(PT,rama('L','p')(.86)+[.0,-.14,0]);parche(PT,lambda Q,c:.036-np.maximum(np.abs(Q[:,0]-p[0]),np.abs(Q[:,2]-p[2]))*(1)-1.*(Q[:,1]>cw0-.01),.007,RO,canto=BL,nom='remiendo') if 1 else 0
funda2('p',1.18,2.0,.012,BL,nom='vendaP',suav=2,sub=1,dec=.55,arr=1.0,zonas=[(lambda Q,c:.0030-np.abs(((Q[:,2]+.10*np.sin(np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.165)))/.034)%1-.5)*.034,B3)])
piesE('#f2c49c','#c08a62','#ffe4d0',ancho=.96,largo=1.02)
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];sg=1 if s=='L' else -1;x0=q[:,0].mean()+sg*.004;zb=q[:,2].min();yb=bon('foot.'+s)[1];L=[]
    for k_ in range(7): r_=.0095;f_=1-.13*k_;ly=.118*(1-.115*k_*.8);lx=.058*f_;L.append((*tubo([[x0+np.sin(t)*max(.004,lx),yb-.052-np.cos(t)*ly,zb-.006-.0012*(k_%2)] for t in np.linspace(0,2*PI_,29)],.0088,up=(0,0,1),m=5,cap=False)[:2],[PA,P2][k_%2])) if k_<6 else None
    to=np.array([x0-sg*.012,yb-.118,zb+.012]);L+=[(*tubo(spl([to,[x0-sg*.030,yb-.086,zb+.058],[x0-sg*.046,yb-.030,zb+.060],[x0-sg*.052,yb+.006,zb+.012]],12),.0085,m=7)[:2],RO),(*tubo(spl([to,[x0+sg*.020,yb-.080,zb+.062],[x0+sg*.044,yb-.030,zb+.060],[x0+sg*.054,yb+.006,zb+.012]],12),.0085,m=7)[:2],RO)];fijo(L,{'foot.'+s:1},'sandalia','tela')
X['suela']=.016
def mk(k,po,**q): return [po([(np.sin(t)*.010+x,.690+y+np.cos(t)*.012) for t in np.linspace(0,2*PI_,11)[:-1]],'#c23830',.9) for x,y in((0,.034),(.036,.0),(-.036,.0))] if k else [po([(-.29,.345),(-.21,.365),(-.20,.330),(-.28,.310)],'#fff6e6',.95),po([(-.262,.372),(-.240,.376),(-.228,.300),(-.250,.296)],'#fff6e6',.95)]
termina();caraw(**{**HOMBRE,**dict(ojo=('#5a2a10','#b8742a','#ffe0a0'),ceja='#5a4038',cg=.024,ct=-.02,cy=.535,labio='#d0685a',labio2='#e89080',pecas=5,rubor=.50,rub='#ff7a60',bs='sonrisa',bw=.13,eh=.088,R=.074,pest=.7,marcas=mk)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'kuku')
