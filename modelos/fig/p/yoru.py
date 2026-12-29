cuerpo('yoru',g='m',mus=.72,peso=.10,pier=.62,hom=.20,cint=.65,H=.290,piel='#2f2a48',piel2='#1c1830',mano=.6)
NE,N2,N3,N4,RO,R2,R3,BL,B2,OR,ON,ME,M2,TE,T2,T3,VE,RS='#2f2a48','#1c1830','#4c4674','#6e68a0','#e02c40','#961a30','#ff7a72','#f6f2fa','#c6bfd6','#f0bc42','#a8741e','#d4d8ea','#7e84a4','#221e38','#352f56','#14101f','#d8f03a','#f08aa4'
yn=bon('neck01')[1]
def colY(u,C):
    q=ruido3(u*HC/.30,30,5);C=np.where((np.abs(q-.20)<.055)[:,None]&((u[:,2]>.17)|(u[:,1]>-.02))[:,None],hx(N3),np.tile(hx(NE),(len(u),1)));C=np.where(((u[:,2]<.128)&(u[:,1]<-.085))[:,None],hx(N3),C);return np.where((u[:,2]<.075)[:,None],hx(N2),C)
E3,E0,V,Tq,N,C,pj,K_=testaM(craneo=(.106,.108,.092),cz=.170,ho=(.040,.044,.036,.034,.026),hz=.120,ha=.010,mej=.036,arco=.015,ojo=(.056,-.088,.186,.0270),col=colY,c1=NE,c2=N3,cm=N3,nar=(.0165,.0110,RS),boca=T3,colm=.024,hocico2=1.12)
for s in(1,-1):
    ojo3(E3(s*.0555,-.0885,.186),.0345*K_['H'],(s*.42,-1,.0),'#fbffd0','#c8e02a','#f4ff9a',raja=1,tam=.86,parp=N2,parp2=N3,ceja=-20,lad=s,sube=.28,baja=.62)
    orejaT(f'orY{"d" if s>0 else "i"}',E3(s*.064,.012,.236),[s*.42,.04,1.],[s*.30,-1,.05],.108*K_['H'],.054*K_['H'],NE,'#b8587c',pf=lambda t:(1-t**2.2)**.62*.98+.02,hueco=.50,borde=N3,pt=T3,cad=1,tp=.80)
    for j in range(3): b=E3(s*(.056+.012*j),-.006,.246);gordo([b,b+[s*.012,-.014,.030],b+[s*.020,-.018,.056]],.012,.006,col=N4 if j%2 else N3,pt=BL,n=7,punta=.1,ref=b+[0,.1,0])
    cab([(*tubo([E3(s*(.026+.004*i),K_['yf']+.004+.004*i,.112+.009*i),E3(s*(.085),K_['yf']+.004,.112+.018*i),E3(s*(.150),K_['yf']+.030,.100+.030*i)],lambda t,q:.0024*(1.05-t),m=4)[:2],BL) for i in(-1,0,1)]+[(*elip(E3(s*(.022+.007*(i%2)),K_['yf']-.0005+.003*(i%2),.110+.008*i),(.0026,)*3,4,6),T3) for i in(-1,0,1)],'bigotesY','plas')
    for j,(z,y,l_) in enumerate(((.130,-.030,.050),(.108,-.020,.056),(.088,-.008,.050))): b=E3(s*.086,y,z);gordo([b-[s*.01,0,0],b+[s*l_*.5,.018,-.006],b+[s*l_*.85,.040,-.026]],.020,.010,col=N2 if j%2 else NE,pt=N3,n=8,punta=.08,ref=b+[0,.1,0])
# ---- cinta frontal con placa de acero grabada, nudo y dos colas largas
Lc=[E3(np.sin(a)*(.1115-.004*np.cos(a)),.018-np.cos(a)*.1155,.226-.016*(1-np.cos(a))*.5-.012*(np.cos(a)<-.2)) for a in np.linspace(0,2*PI_,45)];cab([(*tubo(Lc,lambda t,q:np.sqrt(1/((np.cos(q)/.0052)**2+(np.sin(q)/.0170)**2)),up=lambda q:q-E3(0,.018,.21),m=8,cap=False)[:2],RO)],'cintaY','tela')
A_=np.linspace(-.52,.52,9);V_=[];
for h in(-.021,-.017,.017,.021):
    for a in A_: r=.006+(.004 if abs(h)<.02 else 0);q=E3(np.sin(a)*(.1115+r),.018-np.cos(a)*(.1155+r),.226+h+.003);V_.append(q)
V_=np.array(V_);F_=[(i*9+j,i*9+j+1,(i+1)*9+j+1,(i+1)*9+j) for i in range(3) for j in range(8)];n0=normales(V_,F_);F_=F_ if n0[:,1].mean()<0 else [f[::-1] for f in F_];cab([(V_,F_,ME)]+[(*elip(E3(np.sin(a)*.1205,.018-np.cos(a)*.1245,.229+z),(.0042,.003,.0042),5,8),M2) for a in(-.44,.44) for z in(-.011,.011)],'placaY','metal');v,f=placa(np.zeros(3),[(np.sin(i*PI_/4)*(.0165 if i%2<1 else .0052),np.cos(i*PI_/4)*(.0165 if i%2<1 else .0052)) for i in range(8)],.003);cab([(v+E3(0,-.1095,.229),f,R2)],'lunaY','brillo')
b=E3(0,.140,.212);cab([(*elip(b,(.018,.014,.016),8,11),R2)],'nudoY','tela')
for i,(dx,l_) in enumerate(((-.05,.44),(.05,.36))): cinta(f'ci{i}','head',O+b+np.array([[0,0,0],[dx*.6,.055,.000],[dx*1.2,.110,-l_*.30],[dx*1.7,.135,-l_*.65],[dx*2.0,.140,-l_]]),lambda t:.018+.008*t,RO,th=.16,seg=4,g=2.2,k=5,c=1|2|32,up=(0,1,.2),nn=15,pt=OR)
# ---- bufanda roja enroscada con dos colas inmensas que ondean
yc=np.array([0,yn+.004,Z(1.13)]);rg=np.random.default_rng(1)
for i,(r,z,g_) in enumerate(((.092,-.020,.026),(.084,.012,.024),(.076,.040,.020))): ribete([yc+[np.sin(a)*r*1.05,-np.cos(a)*r*1.06,z-.018*np.cos(a)+.006*np.sin(a*3+i*2)] for a in np.linspace(0,2*PI_,34,endpoint=False)],g_,RO,cier=True,m=10,nom='bufY',pat=lambda t,a,v,i=i:np.where((np.abs(((a/(2*PI_)*5+.25*np.sin(t*30+i))%1)-.5)<.13)[:,None],hx(R2),hx(RO)))
b=yc+[.045,.090,-.005];fijo([(*elip(b,(.028,.024,.030),9,12),R2)],'spine01','nudoB','tela')
fl=lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where(((t>.80)&(t<.86))[:,None],hx(OR),np.where((t>.62)[:,None],hx(R2),hx(RO))))
for i,(dx,l_,w_) in enumerate(((.05,.86,.052),(-.07,.70,.046))): cinta(f'bu{i}','spine01',[b,b+[dx*.5,.080,.004],b+[dx,.150,-l_*.22],b+[dx*1.3,.185,-l_*.48],b+[dx*1.5,.200,-l_*.74],b+[dx*1.6,.205,-l_]],lambda t,w_=w_:w_*(.62+.50*t),fl,th=.13,seg=5,g=2.2,k=4,d=.92,c=2|32|64,up=(0,1,.1),nn=23)
# ---- chaleco de laminas lacadas con vivos rojos, malla debajo, hombreras de tres placas
MA=top(T2,z0=.0,manga=.62,cuello=-.030,off=.006,nom='mallaY',arr=0,dec=.33,sub=1,zonas=[(lambda Q,c:np.where(bw(c)>.30,.0030-np.abs(((bz(c)*.27+Q[:,1]*.6)/.020)%1-.5)*.020,-1),N4),(lambda Q,c:np.where(bw(c)>.30,.0030-np.abs(((bz(c)*.27-Q[:,1]*.6)/.020)%1-.5)*.020,-1),N4)])
lam=lambda Q,c:np.minimum(np.where(bw(c)>.38,-1,Q[:,2]-Z(.04)+.03*np.abs(Q[:,0])/.1),c_cuello(Q,-.052))
PT=prenda('petoY',lam,lambda Q,c:.018+.0075*(((c['z']-.04)/.135)%1)**.7*(bw(c)<.38),TE,suav=4,dec=.45,sub=1,borde=.014,forro=T3,mat='plas',gl=.42,zonas=[(lambda Q,c:.0042-np.abs((((c['z']-.04)/.135)+.0)%1-.0)*.05*0-np.abs(((((c['z']-.04)/.135)+.5)%1)-.5)*.048,R2)])
[filo(PT,l_,.0062,RO,alto=.011,mat='tela',nom='ribY') for l_ in PT.lz]
for z in(.11,.245,.38,.515,.65,.785):
    for x in(-.105,-.060,-.015,.030,.075,.115): emblema(PT,z,x,[(-.0034,-.013),(.0034,-.013),(.0034,.013),(-.0034,.013)],RO,nom='atado',alza=.0055)
correa((PT,),[frente(1.02,.115,.05),frente(.76,.055,.05),frente(.46,-.045,.05),frente(.16,-.120,.05),espalda(.20,-.115,.05),espalda(.58,.0,.05),espalda(1.0,.110,.05)],.0068,R2,alto=.017,alza=.010,nom='correaY',n=56)
L=[]
for i,(z,x) in enumerate(((.86,.080),(.66,.030),(.46,-.045))):
    p,n_,_=sobre_prenda(PT,frente(z,x,.05));n_=nor(n_);R=alinea([0,0,1],n_);p=np.asarray(p)+n_*.024;Q=[(np.sin(k*PI_/4+.2*i)*(.030 if k%2<1 else .0085),np.cos(k*PI_/4+.2*i)*(.030 if k%2<1 else .0085)) for k in range(8)];V_=np.array([p+R@np.array([a,b_,0]) for a,b_ in Q]+[p+n_*.008]+[p+R@np.array([a,b_,-.004]) for a,b_ in Q]);F_=[(k,(k+1)%8,8) for k in range(8)]+[(k+9,(k+1)%8+9,(k+1)%8,k) for k in range(8)];n0=normales(V_[:9],F_[:8]);F_=F_ if (n0[8]@n_)>0 else [f[::-1] for f in F_];L.append((V_,F_,np.concatenate([np.where((np.arange(9)%2==0)[:,None],hx(BL),hx(ME)),np.tile(hx(M2),(8,1))])));L.append((*elip(p+n_*.007,(.0055,)*3,6,9),RO))
fijo(L,{'spine02':.6,'spine01':.4},'shuriken','metal')
hombr2(TE,RO,r=.086,n=3,dz=.014,paso=.034,mat='plas',col2=T2,rem=OR,inc=22)
# ---- brazos vendados, manoplas con garras de acero, faja con caidas, bolsa de kunais
def vent(Q,c,k): return ((pz(c) if k=='p' else bz(c))*(10 if k=='p' else 12)+.35*np.sin(np.arctan2(Q[:,1]-cw0,np.abs(Q[:,0])-(.13 if k=='p' else .3))))%1
funda2('b',1.02,1.76,lambda Q,c:.008+.0050*np.abs(vent(Q,c,'b')),BL,nom='vendaY',suav=1,sub=1,dec=.55,zonas=[(lambda Q,c:.0045-np.abs(vent(Q,c,'b')-.5)*.03,B2)],alto_=(B2,.006,.010))
funda2('b',1.66,2.36,.0095,TE,nom='mitonY',suav=2,sub=1,dec=.55,mat='plas',alto_=(RO,.0070,.012),bajo=(RO,.0045,.006))
for s in 'LR':
    w=bon('wrist.'+s);k3=bon('finger3-1.'+s);k2=bon('finger2-1.'+s);k5=bon('finger5-1.'+s);d=nor(k3-w);kk=nor((k5-k2)-((k5-k2)@d)*d);n=np.cross(d,kk);n=n if n@(bon('finger3-3.'+s)-k3)<0 else -n;R=np.column_stack([kk,d,n]);p=w*.45+k3*.55+n*.024;fijo([(*caja(p,(.030,.028,.0050),R,.3),ME)]+[(*elip(p+R@np.array([a*.021,b_*.019,.005]),(.0038,)*3,5,7),M2) for a in(-1,1) for b_ in(-1,1)],{'wrist.'+s:1},'placaM','metal')
garras(ME,.024);X['unas']=ME
cinto(.10,RO,off=.034,alto=.036,g=.0105,mat='tela');cinto(.10,OR,off=.046,alto=.0075,g=.0048,mat='tela');q=elipse(.10,.062)(-.45);fijo([(*elip(q,(.024,.018,.024),8,11),R2)],'spine05','nudoF','tela')
for i,(dx,l_) in enumerate(((-.018,.46),(.028,.37))): cinta(f'fj{i}','pelvis',[q+[0,-.006,-.01],q+[dx*.6,-.034,-l_*.35],q+[dx,-.042,-l_*.7],q+[dx*1.2,-.036,-l_]],lambda t:.026+.012*t,lambda t,a,v:np.where((t>.92)[:,None],hx(OR),np.where(((t>.80)&(t<.86))[:,None],hx(OR),hx(RO))),th=.15,seg=3,g=6,k=7,c=64,up=(-.3,-1,0),nn=13)
fn=rama('L','p');p=fn(.42)+[.098,-.012,0];fijo([(*caja(p,(.018,.038,.050),None,.3),T2),(*caja(p+[.010,0,.030],(.013,.040,.018),None,.35),R2)]+[(*tubo([p+[.004,y,.040],p+[.006,y,.075]],.0052,m=6)[:2],T3) for y in(-.022,0,.022)]+[(*tubo([p+[.006+.0*q_,y+np.cos(q_)*.0085,.084+np.sin(q_)*.0085] for q_ in np.linspace(0,2*PI_,13)],.0030,up=(1,0,0),m=5,cap=False)[:2],ME) for y in(-.022,0,.022)],{'upperleg01.L':1},'bolsaK','plas');aro('p',.36,.018,.0085,R2,lados='L',alto=.016);aro('p',.50,.018,.0085,R2,lados='L',alto=.016)
# ---- pantalon ajustado al tobillo con vendas y sandalias tabi; cola larga
pant(TE,z1=.12,t1=1.26,off=.014,ancho=(.75,.55,.020),sim=dict(frames=12,sobra=.05,rig=10,grav=.5),dec=.42,sub=1,nom='panY',zonas=[(lambda Q,c:np.where(pz(c)>.05,.0065-np.abs(np.degrees(np.arctan2(Q[:,1]-cw0-.004,np.abs(Q[:,0])-.095)))*.0011,-1),RO)])
funda2('p',1.18,1.90,lambda Q,c:.010+.0060*np.abs(vent(Q,c,'p')),BL,nom='vendaZ',suav=1,sub=1,dec=.55,zonas=[(lambda Q,c:.0050-np.abs(vent(Q,c,'p')-.5)*.03,B2)],alto_=(RO,.0085,.014))
calza(TE,'#d8b878',punta=T2,talon=RO,vira=RO,cordon=None,cana=.050,alto=.020,ancho=1.04,mat='tela',dientes=0)
for s in 'LR':
    q=P[cuer][wf[s][cuer]>.5];xc=q[:,0].mean()+(.004 if s=='L' else -.004);y0_=q[:,1].min();zf=q[:,2].min();an=bon('foot.'+s);fijo([(*tubo(spl([[xc-(.012 if s=='L' else -.012),y0_+.020,zf+.030],[xc-(.010 if s=='L' else -.010),y0_+.040,zf+.072],[xc+k*.050,y0_+.115,zf+.056],[xc+k*.056,an[1]-.010,zf+.018]],12),.0078,m=7)[:2],RO) for k in(1,-1)]+[(*tubo([[xc-(.012 if s=='L' else -.012),y0_-.014,zf+.046],[xc-(.012 if s=='L' else -.012),y0_+.026,zf+.074]],.0032,m=5)[:2],T3)],{'foot.'+s:1},'tiraY','tela')
cola([[0,-.01,0],[.03,.10,-.08],[.08,.22,-.12],[.12,.34,-.04],[.12,.41,.10],[.07,.42,.25],[.02,.38,.34]],.0265,NE,seg=6,g=.6,k=9,pr=lambda t:(1-t*.22)*(1+.06*np.sin(t*60)),m=10,pat=lambda t,a,v:np.where((t>.88)[:,None],hx(T3),np.where((np.abs(((t*7)%1)-.5)<.12)[:,None],hx(N3),hx(NE))))
# ---- espalda: katana corta con guarda, gran pergamino de mision
e=espalda(.72,0,.085);d=nor([-1,0,1.05]);Rk=alinea([0,0,1],d);L=[(*tubo([e-d*.36,e+d*.12],lambda t,q:np.sqrt(1/((np.cos(q)/.013)**2+(np.sin(q)/.021)**2)),up=(0,1,0),m=9)[:2],T3),(*torno(e+d*.128,[(-.006,.036),(-.003,.040),(.003,.040),(.006,.036)],8,Rk),OR),(*tubo([e+d*.13,e+d*.32],lambda t,q:.0165*(1-.12*np.sin(t*PI_)),up=(0,1,0),m=9)[:2],BL),(*torno(e+d*.33,[(-.010,.019),(.006,.019),(.010,.012),(.011,0)],12,Rk),OR),(*torno(e-d*.365,[(-.014,.0),(-.013,.016),(.010,.023),(.014,.021)],10,Rk),OR)]+[(*torno(e-d*(.04+.12*i),[(-.008,.0225),(.008,.0225)],10,Rk,cap=False),RO if i%2 else OR) for i in range(3)]
for i in range(6): 
    for q_ in range(4): a=q_*PI_/2+.4;L.append((*caja(e+d*(.150+.030*i)+Rk@np.array([np.cos(a)*.0150,np.sin(a)*.0150,0]),(.0062,.0062,.0085),Rk@giro(45),.2),RO))
fijo(L,{'spine01':.6,'spine02':.4},'espadaY','plas')
e=espalda(.42,.0,.075);d=nor([1,0,.55]);Rk=alinea([0,0,1],d);fijo([(*torno(e,[(-.165,0),(-.163,.037),(.163,.037),(.165,0)],18,Rk),'#f4e6c4')]+[(*torno(e+d*x,[(-.014,.041),(-.008,.045),(.008,.045),(.014,.041)],18,Rk),k_) for x,k_ in((-.10,RO),(0,TE),(.10,RO))]+[(*torno(e+d*s*.178,[(-.014,.022),(-.006,.028),(.010,.026),(.016,.012),(.017,0)] if s>0 else [(-.017,0),(-.016,.012),(-.010,.026),(.006,.028),(.014,.022)],14,Rk),OR) for s in(1,-1)],{'spine02':.4,'spine03':.6},'pergaminoY','tela')
termina();caraw(sinojos=1,sinceja=1,sinboca=1,sinnariz=1,piel=NE,rubor=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'yoru')
