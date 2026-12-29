cuerpo('kagura',g='f',mus=.95,peso=.46,pier=.0,hom=.30,cint=.15,H=.294,piel='#e25040',piel2='#a42c30',mano=.75)
cabeza(mand=1.04,moflete=1.05,nariz=.90,narizx=1.15,labio=1.0,oreja_l=.02,ceno=.4)
PE,P2,P3,RO,R2,R3,AZ,A2,A3,OR,ON,O3,NE,N2,BL,B2,B3,MA,M2,EL,E2='#f8f4fa','#ccc4dc','#a49abc','#e25040','#a42c30','#ff8a70','#2c4088','#1c2858','#4c6cc8','#f4c23c','#a87824','#ffe898','#1e1a2c','#3a3450','#fdf8f2','#ded4e0','#b4a8c0','#8c3a26','#5a2218','#ffec5a','#7ae4ff'
yn=bon('neck01')[1]
# ---- melena de tormenta: picos blancos con punta electrica, mechones laterales, coleta salvaje; cuernos anillados, orejas en punta
orejaG(.120,.056,'#e25040','#c03a38',z=.42,sube=.30,atras=.40,aros=((1,.42,.013),(-1,.42,.013),(-1,.60,.011)),oro=OR)
casco(lo=.82,lat=.48,nuca=.24,vol=.10,surcos=14,col=P2,peina=.3)
rg=np.random.default_rng(6);k=0
for fila,(u_,l0,lev,n_,des) in enumerate(((.97,.17,1.30,5,30),(.90,.19,.92,8,10),(.78,.20,.50,9,40),(.60,.20,.12,8,66),(.42,.20,-.22,7,92))):
    for i in range(n_):
        a=(i*360/n_+des) if fila<2 else des+i*(360-2*des)/(n_-1);b=sobre(a,u_,.07);h=np.array([np.sin(np.radians(a)),-np.cos(np.radians(a)),0]);d=nor(h*np.cos(lev)+np.array([0,.16,np.sin(lev)]));l_=l0*rg.uniform(.88,1.15);x=nor(np.cross(d,[0,.3,1]));s_=(-1)**k;L=[b-d*.045,b+d*l_*.26+x*s_*.014,b+d*l_*.55-x*s_*.016,b+d*l_*.80+x*s_*.012+[0,0,.02],b+d*l_+x*s_*.022+[0,0,.045]];gordo(L,.082-.006*fila,.042,col=[PE,P2,PE,'#e6def0'][k%4],pt=[E2,A3,E2][k%3],g0=.62,g1=.88,n=11,punta=.08);k+=1
for i,(a0,a1,u1,w_) in enumerate(((-6,-22,.55,.044),(5,2,.60,.040),(12,26,.54,.044),(-16,-46,.44,.042),(20,48,.42,.042))): gordo([sobre(a0,.94,.12),sobre(a0+(a1-a0)*.35,.87,.24),sobre(a0+(a1-a0)*.7,.74,.25),sobre(a1,u1+.05,.18),sobre(a1*1.05,u1-.06,.21)],w_,.022,col=[PE,P2,PE][i%3],pt=E2,g0=.72,g1=.95,n=11,punta=.10)
kb=np.array([0,.115,.150])
for i in range(9): q=i*2.4;r_=.055*np.sqrt((i+.5)/9);o=np.array([np.cos(q)*r_*1.3,0,np.sin(q)*r_]);kn=f'co{i}';l_=.62+.10*np.sin(i*1.9);LK=np.array([kb+o,kb+o*1.4+[0,.10,.010],kb+o*2.2+[.02*np.sin(i),.18,-l_*.28],kb+o*2.8+[.04*np.sin(i*1.4),.22,-l_*.62],kb+o*3.3+[.06*np.sin(i*1.2),.27,-l_]]);cadena(kn,'head',LK+O,r=.03,g=2.8,k=6,kf=.6,d=.91,c=1|2|32);gordo(LK,.062,.034,col=[PE,P2,PE][i%3],pt=[E2,A3][i%2],g0=.70,g1=.92,n=16,cad=kn,punta=.10)
cab([(*torno(kb+[0,.030,0],[(-.018,.066),(-.010,.076),(.010,.076),(.018,.066)],18,giro(-90)),RO),(*tubo([kb+[np.cos(t)*.078,.030,np.sin(t)*.078] for t in np.linspace(0,2*PI_,31)],.0072,up=(0,1,0),m=6,cap=False)[:2],OR)],'gomaK','tela')
for s in(1,-1):
    b=sobre(s*30,.80,.05);L=spl([b-[0,0,.02],b+[s*.026,-.036,.040],b+[s*.044,-.044,.105],b+[s*.038,-.024,.175],b+[s*.018,.006,.225]],26);v,f,t,a=tubo(L,lambda t,q:.0310*(1-t)**.72*(1+.055*np.abs(np.sin(t*PI_*8))**.5*(t<.72))+.0008,up=(0,-1,0),m=12);c=np.where((t>.70)[:,None],hx(O3),np.where((t>.62)[:,None],hx(OR),mix(hx(M2),hx('#c83a30'),suave(t/.6))));AC=[(v,f,c)]
    for t_,g_ in((.10,.0355),(.60,.0215)): i=int(t_*25);d=nor(L[i+1]-L[i-1]);AC.append((*torno(L[i],[(-.009,g_*.92),(-.005,g_*1.06),(.005,g_*1.06),(.009,g_*.92)],14,alinea([0,0,1],d)),OR))
    cab(AC,'cuernosK','brillo')
# ---- vendas en el pecho, chaqueta corta sin mangas con rayos y ribete, cuerda sagrada con papeletas
VN=top(BL,z0=.12,manga=-.10,cuello=-.066,off=.012,arr=.3,dec=.5,sub=1,nom='vendas',suav=4,zonas=[(lambda Q,c:.0026-np.abs(((c['z']+.30*np.abs(Q[:,0])*np.where(Q[:,1]<cw0,1,-.6))/.095)%1-.5)*.030,B3)])
hp=lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.35,c_manga(c,.10),Q[:,2]-Z(.02)),c_cuello(Q,-.010)),c_abre(Q,c,lambda z:.066+.030*suave((z-.5)/.5)))
HP=prenda('happi',hp,lambda Q,c:.026+.014*np.exp(-((c['z']-.05)/.22)**2),A2,suav=12,dec=.44,sub=1,borde=.016,forro=R2,pliegues=arruga(1.),sim=dict(frames=14,sobra=.05,rig=11),zonas=[(lambda Q,c:np.where(bw(c)>.4,-1,Z(.20)+.018*np.abs(((np.degrees(np.arctan2(Q[:,0],-(Q[:,1]-cw0)))/18)%1)-.5)*2-Q[:,2]),EL),(lambda Q,c:np.where(bw(c)>.4,-1,Z(.165)+.018*np.abs(((np.degrees(np.arctan2(Q[:,0],-(Q[:,1]-cw0)))/18)%1)-.5)*2-Q[:,2]),AZ)]);[filo(HP,l_,.0105,OR if i==0 else RO,alto=.019,nom='ribH') for i,l_ in enumerate(HP.lz)]
rayo=lambda k:[(-.05*k,.62*k),(.34*k,.62*k),(.10*k,.12*k),(.36*k,.12*k),(-.22*k,-.70*k),(-.05*k,-.08*k),(-.32*k,-.08*k)]
emblema(HP,.62,0,[(np.sin(a)*.082,np.cos(a)*.082) for a in np.arange(28)*2*PI_/28],BL,atras=True,mat='tela',nom='kamon',canto=OR,alza=.006);emblema(HP,.62,0,rayo(.100),RO,atras=True,mat='tela',nom='kamonR',alza=.013)
for s in(1,-1): emblema(HP,.70,s*.128,rayo(.042),EL,mat='tela',nom='rayoP',alza=.006)
e_=elipse(.06,.050);G_=[]
for j in range(3): G_.append((*tubo([e_(a)+np.array([np.sin(a),-np.cos(a),0])*.012*np.cos(a*13+j*2.09)+[0,0,.016*np.sin(a*13+j*2.09)] for a in np.linspace(0,2*PI_,85)],.0140,up=(0,0,1),m=6,cap=False)[:2],['#f0dca8','#d8bc80','#fff0cc'][j]))
q=e_(0)+[0,-.020,0];G_+=[(*elip(q,(.036,.028,.030),9,13),'#f0dca8')]+[(*tubo(spl([q,q+[s*.060,-.012,.026],q+[s*.088,-.004,-.006],q+[s*.050,-.006,-.026],q],14),.0125,up=(0,1,0),m=7)[:2],'#d8bc80') for s in(1,-1)];fijo(G_,'spine05','shime','tela')
for i,a in enumerate((-1.05,-.52,.52,1.05)):
    p=e_(a)+np.array([np.sin(a),-np.cos(a),0])*.018;k=f'pp{i}';cadena(k,'pelvis',np.array([p,p+[0,-.006,-.075],p+[0,-.012,-.155]]),r=.02,g=6,k=6,kf=.6,d=.88,c=64);x=np.array([np.cos(a),np.sin(a),0]);V_=[];w_=.020
    for j,(dx,z) in enumerate(((-.0,0),(0,-.045),(.022,-.045),(.022,-.095),(.0,-.095),(0,-.150))): V_+=[p+x*(dx-w_)+[0,-.003*j,z],p+x*(dx+w_)+[0,-.003*j,z]]
    V_=np.array(V_);F_=[(2*j,2*j+1,2*j+3,2*j+2) for j in range(5)];nf=[f[::-1] for f in F_];v=np.concatenate([V_,V_+[0,.0015,0]]);mete('papel',v,F_+[tuple(k_+12 for k_ in f) for f in nf],np.tile(hx(BL),(24,1)),'tela',None,wc=reparte(k,v))
# ---- arco de siete tambores del trueno con rayos y chispas
ca=np.array([0,yn+.170,Z(.96)]);R0=.50;AR=[ca+[np.sin(a)*R0,.0,np.cos(a)*R0] for a in np.linspace(-2.05,2.05,45)];L=[(*tubo(AR,.0165,m=9)[:2],M2),(*tubo([p+[0,-.013,0] for p in AR],.0065,m=6)[:2],OR)]+[(*tubo([espalda(.80,s*.05,.02),ca+[s*.10,-.02,-.10],ca+[s*.34,0,-R0*.72]],.0125,m=8)[:2],M2) for s in(1,-1)]+[(*tubo([espalda(.80,s*.05,.02),ca+[s*.06,-.01,.12],ca+[s*.10,0,R0*.97]],.0110,m=8)[:2],M2) for s in(1,-1)];fijo(L,'spine01','arcoT','plas')
for i in range(7):
    a=-1.86+i*.62;c=ca+[np.sin(a)*R0,-.012,np.cos(a)*R0];r_=.088 if i==3 else .078;R=np.column_stack([[1,0,0],[0,0,1],[0,-1,0]]);L=[(*torno(c,[(-.046,r_*.86),(-.038,r_*.98),(0,r_*1.10),(.038,r_*.98),(.046,r_*.86)],20,R),RO),(*torno(c,[(.040,r_*.99),(.050,r_*.97),(.052,r_*.86),(.050,.0)],20,R),BL),(*torno(c,[(-.050,.0),(-.052,r_*.86),(-.050,r_*.97),(-.040,r_*.99)],20,R),BL)]+[(*tubo([c+R@np.array([np.cos(t)*r_*1.0,np.sin(t)*r_*1.0,z]) for t in np.linspace(0,2*PI_,27)],.0065,up=R[:,2],m=6,cap=False)[:2],OR) for z in(.043,-.043)]+[(*elip(c+R@np.array([np.cos(t)*r_*1.02,np.sin(t)*r_*1.02,z]),(.0062,)*3,4,6),O3) for t in np.arange(10)*PI_/5 for z in(.028,-.028)]
    for y_ in(-.056,): v,f=placa(np.zeros(3),rayo(r_*.95),.004);L.append((v+c+[0,y_,0],f,NE if i%2==0 else AZ))
    fijo(L,'spine01','tambor','brillo')
for i in range(8):
    a=-1.55+i*.443;p=ca+[np.sin(a)*(R0+.15),-.01,np.cos(a)*(R0+.15)];k=f'ch{i}';cadena(k,'spine01',np.array([p-[0,0,.05],p,p+[0,0,.03]]),r=.01,g=0,k=4.5,kf=.3,d=.90,c=0);v,f=placa(np.zeros(3),rayo(.055 if i%2 else .075),.006);v=v@giro(0,np.degrees(a)).T+p;mete('chispaT',v,f,np.tile(hx(EL if i%2 else E2),(len(v),1)),'luz',None,wc=reparte(k,v))
# ---- brazos con vendas, muñequeras de cuentas, garras; hakama enorme con nubes de tormenta y rayos bordados
aro('b',.50,.012,.0120,OR,alto=.022,mat='metal');aro('b',.57,.010,.0070,AZ,alto=.012);funda2('b',1.16,2.10,.0105,BL,nom='vendaB',suav=2,sub=1,dec=.55,arr=1.,zonas=[(lambda Q,c:.0028-np.abs(((bz(c)*.232+.020*np.sin(np.arctan2(Q[:,1]-cw0,Q[:,2]-.3)))/.032)%1-.5)*.032,B3)],alto_=(RO,.0075,.014,'tela'));garras(NE,.026);X['unas']=NE
for s in 'LR':
    fn=rama(s,'b');d=nor(fn(1.95)-fn(1.8));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);fijo([(*elip(fn(1.90)+(x*np.cos(q)+y*np.sin(q))*.050,(.0170,)*3,7,10),[NE,OR,NE,RO][i%4]) for i,q in enumerate(np.arange(12)*PI_/6)],{'lowerarm01.'+s:1},'cuentasK','brillo')
def nub(Q,c): a=np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.17);return a
nb=lambda b0,am,ph:(lambda Q,c:np.where(pz(c)>.1,(pz(c)-b0)*.40+am*np.abs(np.sin(nub(Q,c)*2.5+ph))-am*.5,-1))
HK=pant(AZ,z1=.12,t1=1.32,off=.024,ancho=(.95,.75,.110),sim=dict(frames=20,sobra=.08,rig=7),nom='hakama',dec=.42,sub=1,arr=1.2,bajo=(OR,.0120,.024),zonas=[(nb(.62,.075,0),A3),(nb(.68,.075,0),A2),(nb(.98,.060,1.2),OR),(nb(1.02,.060,1.2),NE)])
for s in 'LR':
    sg=1 if s=='L' else -1
    for t,ax,k_ in((.45,-.05,.085),(.78,-.10,.062)): p,n_,_=sobre_prenda(HK,rama(s,'p')(t)+[sg*.10,-.24,0]);n_=nor(n_*[1,1,.3]);R=np.column_stack([nor(np.cross([0,0,1],-n_)),-n_,nor(np.cross(-n_,nor(np.cross([0,0,1],-n_))))]);v,f=placa(np.zeros(3),rayo(k_),.004);fijo([(v@R.T+np.asarray(p)+n_*.010,f,EL)],{'upperleg01.'+s:1},'rayoH','tela')
falda(.05,.52,.05,lambda t,a,v:np.where((t>.90)[:,None]|(np.abs(np.degrees(a))>10.6)[:,None],hx(OR),np.where((np.abs(((t*7+np.abs(np.degrees(a))/14)%1)-.5)<.22)[:,None],hx(R2),hx(RO))),ang=(-13,13),off=.118,nc=4,seg=2,n='del',filas=26,nt=8,forro=R2,r=.05)
funda2('p',1.28,2.02,.012,BL,nom='vendaP',suav=2,sub=1,dec=.55,arr=1.,zonas=[(lambda Q,c:.0030-np.abs(((Q[:,2]+.10*np.sin(np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.165)))/.034)%1-.5)*.034,B3)])
piesE('#e25040',R2,NE,ancho=1.02,largo=1.0,garra=.008)
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];sg=1 if s=='L' else -1;x0=q[:,0].mean()+sg*.004;zb=q[:,2].min();yb=bon('foot.'+s)[1];L=[(*caja([x0,yb-.050,zb-.012],[.060,.128,.012],None,.35),MA)]+[(*caja([x0,yb+dy,zb-.046],[.056,.016,.026],None,.2),M2) for dy in(-.105,.012)];to=np.array([x0-sg*.012,yb-.118,zb+.014]);L+=[(*tubo(spl([to,[x0-k_*sg*.030,yb-.086,zb+.062],[x0-k_*sg*.050,yb-.028,zb+.060],[x0-k_*sg*.056,yb+.006,zb+.006]],12),.0095,m=7)[:2],RO) for k_ in(1,-1)];fijo(L,{'foot.'+s:1},'geta','plas')
X['suela']=.072
def mk(k,po,**q):
    if k: return [po([(s*.310,.372),(s*.205,.338),(s*.215,.322),(s*.310,.332)],'#fff0c8',.95) for s in(1,-1)]+[po([(s*.310,.312),(s*.220,.290),(s*.228,.276),(s*.310,.280)],'#fff0c8',.95) for s in(1,-1)]+[po([(-.016,.745),(.020,.745),(.006,.700),(.022,.700),(-.014,.625),(-.004,.682),(-.020,.682)],'#ffec5a',.98)]+[po([(s*.050,.715),(s*.066,.708),(s*.078,.655),(s*.066,.655)],'#fff0c8',.95) for s in(1,-1)]
    return None
termina();caraw(ojo=('#8a5a00','#ffcc2e','#fff8b0'),pup=.34,ceja='#fbf6fa',cg=.032,ct=.11,cy=.520,labio='#7a1220',labio2='#b02a38',boca1='#4a0812',colm=1,bw=.13,nariz='#8a1c20',linea='#8a2024',pliegue='#b03234',rubor=0,bs='sonrisa',pest=1.0,marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'kagura')
