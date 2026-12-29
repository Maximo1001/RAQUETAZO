cuerpo('moku',g='m',mus=1,peso=.62,pier=.05,hom=.80,cint=.15,H=.350,piel='#a39c98',piel2='#6c6470',mano=1)
GR,GC,GO,G4,RO,R2,R3,AM,A2,A3,VE,V2,VC,CR,C2,MA,M2,FL,NE,TU='#a39c98','#cfc7bd','#746c78','#443d50','#dc3030','#961c26','#ff7a5c','#f8bc34','#c4801c','#ffe68a','#4e9a3a','#2f6a30','#98d654','#f4e8cc','#d2be98','#6a4028','#3a2218','#ff8cb4','#1e1828','#48c8c0'
H_=HC/.30;E0=lambda *a:np.array(a,float)*H_;esfera_cab(.36);yn=bon('neck01')[1]
def piedra(V,N,C,s=1):
    u=ruido3(V,26,s);w=ruido3(V,9,s+4);C=np.where((u>.34)[:,None],hx(GC),C);C=np.where((u<-.36)[:,None],hx(GO),C);return C
# ---- cabeza de coloso: frente saliente, nariz larguisima, labios apretados, menton cuadrado y orejas con discos
e=Esc(.0060);e.caja(E0(0,.018,.170),E0(.094,.092,.140),GR,k=.02,rd=.050*H_);e.caja(E0(0,-.076,.232),E0(.098,.036,.024),GR,k=.018,R=giro(8),rd=.018*H_);e.caja(E0(0,-.082,.262),E0(.074,.022,.034),GR,k=.03,R=giro(-14),rd=.018*H_)
e.cap([E0(0,-.100,.222),E0(0,-.122,.180),E0(0,-.140,.136),E0(0,-.140,.120)],[.0155*H_,.0190*H_,.0265*H_,.0240*H_],GR,k=.012,n=12)
for s in(1,-1):
    e.elip(E0(s*.022,-.128,.118),E0(.016,.020,.013),GR,k=.008);e.elip(E0(s*.013,-.134,.108),E0(.0065,.008,.006),G4,k=.003).resta()
    e.elip(E0(s*.058,-.068,.128),E0(.036,.038,.052),GR,k=.022);e.elip(E0(s*.051,-.098,.186),E0(.034,.024,.023),GR,k=.008).resta()
    e.cap([E0(s*.100,.006,.214),E0(s*.110,.004,.160),E0(s*.110,.0,.096)],[.017*H_,.0185*H_,.0215*H_],GR,k=.010,n=10);e.cap([E0(s*.120,-.004,.206),E0(s*.128,-.006,.150)],[.0065*H_,.0065*H_],GO,k=.004,n=8).resta()
e.caja(E0(0,-.074,.088),E0(.056,.034,.0125),GC,k=.012,rd=.011*H_);V,T_,N,C=esc_cab(e,4000,'coloso','piel',filo_=.005);C2_=piedra(V,N,C);OB[-1]['C'][:]=C2_[:len(OB[-1]['C'])] if len(OB[-1]['C'])==len(C2_) else OB[-1]['C']
j=Esc(.0060);j.caja(E0(0,-.028,.036),E0(.084,.080,.034),GR,k=.02,rd=.026*H_);j.caja(E0(0,-.092,.034),E0(.058,.026,.028),GR,k=.022,rd=.018*H_);j.caja(E0(0,-.090,.0645),E0(.050,.026,.0095),GC,k=.010,rd=.009*H_);Vj,Tj=j.malla(1900);Nj=norm_(Vj,Tj);en_cabeza(Vj,Tj,piedra(Vj,Nj,j.colores(Vj,.005),3),'mandibula','piel','man');gestos(man=E0(0,.030,.070),par=E0(0,-.080,.186));cab([(*caja(E0(0,-.060,.076),E0(.048,.034,.010),None,.3),G4)],'bocaF','tela')
v,f,c=une([(*caja(E0(x,-.104,.0755),E0(.0072,.005,.0062),None,.3),CR) for x in np.linspace(-.036,.036,5)]);en_cabeza(v,tri_(f),c,'dientesM','brillo','man')
for s in(1,-1):
    ojazo(E0(s*.0500,-.0815,.1860),.0300*H_,(s*.10,-1,.0),lad=s,iris='#3a1c10',iris2='#8a4a24',tam=.66,parp=GO,parp2=GO,ceja=-6,sube=.50,baja=.30)
    p=E0(s*.112,-.004,.070);R=giro(0,s*90);cab([(*torno(p,[(-.014,.022),(-.010,.0265),(.012,.0265),(.018,.021),(.0185,0)],20,R),AM),(*torno(p,[(.016,.0165),(.021,.0150),(.0215,0)],16,R),RO),(*torno(p,[(.018,.0075),(.0245,.0065),(.025,0)],12,R),CR)],'discoO','brillo')
tr=cKDTree(V)
def gra(L,r,col,nom='talla',mat='plas'): 
    Q=spl(np.array(L),14);ix=tr.query(Q)[1];Q=V[ix]+N[ix]*.0012;Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4;Q=Q[np.r_[True,np.linalg.norm(np.diff(Q,axis=0),axis=1)>.002]];Q=Q if len(Q)>2 else spl(Q if len(Q)>1 else np.array([Q[0],Q[0]+.004]),4);cab([(*tubo(Q,lambda t,q:r*(.4+.6*np.sin(PI_*np.clip(t*.94+.03,0,1))),m=5)[:2],col)],nom,mat)
for s in(1,-1):
    for i in range(3): gra([E0(s*(.036+.022*i),-.13,.158-.004*i),E0(s*(.042+.022*i),-.13,.132-.004*i),E0(s*(.036+.022*i),-.13,.108-.002*i)],.0040*H_,RO)
    gra([E0(s*.020,-.13,.256),E0(s*.050,-.13,.250),E0(s*.080,-.12,.262)],.0036*H_,G4)
gra([E0(.0,-.13,.284),E0(.012,-.13,.268),E0(-.004,-.13,.252)],.0040*H_,G4);gra([E0(-.070,-.10,.216),E0(-.084,-.10,.190),E0(-.074,-.10,.160)],.0036*H_,G4)
# ---- casco de plumas: calota roja por hileras, borde amarillo y cresta alta de plumas que cae hacia atras
hc=E0(0,.018,.262);P_=[];Lc=E0(.118,.116,.088)
cab([(*elip(hc,Lc*.95,10,26,giro(-6),0,.52),R2)],'calota','tela')
for f_,(z,n_f,k_) in enumerate(((.02,34,AM),(.16,34,RO),(.32,32,RO),(.48,28,RO),(.64,24,RO),(.80,16,RO))):
    for i in range(n_f):
        a=(i+.5*(f_%2))/n_f*2*PI_;r=np.sqrt(1-z*z);d=np.array([r*np.sin(a),-r*np.cos(a),z]);p=hc+giro(-6)@(d*Lc);o=nor(d/Lc);dn=nor(np.array([0,0,-1.])-o*(-o[2]));P_.append(pluma1(p+o*.004-dn*.018,dn+o*.12,o,.050,.0165,k_ if (i+f_)%5 or k_==AM else R3,pt=A3 if k_==AM else (AM if (i*3+f_)%7==0 else R2),curva=.10,m=5,tp=.70))
v,f,c=cierra2(P_);cab([(v,f,c)],'plumasC','pelo');q_=[hc+giro(-6)@(np.array([np.sin(a),-np.cos(a),-.05])*Lc*1.03) for a in np.linspace(0,2*PI_,45)];cab([(*tubo(q_,lambda t,q:np.sqrt(1/((np.cos(q)/.0085)**2+(np.sin(q)/.0150)**2)),up=lambda q:(q-hc)*[1,1,0],m=8,cap=False)[:2],AM)]+[(*elip(q_[i]*1.0+(q_[i]-hc)*[1,1,0]*.06,(.0095,.0095,.0095),6,9),[RO,CR,TU][i%3]) for i in range(1,44,3)],'bordeC','brillo')
P_=[]
for r_ in range(3):
    for i in range(17):
        t=i/16;a=-1.05+2.75*t;b=hc+giro(-6)@(np.array([0,np.sin(a),np.cos(a)])*Lc*.94)+[(r_-1)*.012,0,0];d=nor(np.array([(r_-1)*.16,np.sin(a+.30)*1.0,np.cos(a+.10)*1.0]));l_=(.135+.060*np.sin(t*PI_*.9))*(1 if r_==1 else .84)*H_;P_.append(pluma1(b-d*.01,d,[1,0,0] if r_<1 else [-1,0,0] if r_>1 else [.05,-np.cos(a),np.sin(a)],l_,.0235*H_,[RO,AM][(i+r_)%2],pt=[AM,RO,A3][(i+r_)%3],curva=-.05,m=8,tp=.74))
v,f,c=cierra2(P_);cab([(v,f,c)],'cresta','pelo');cab([(*tubo([hc+giro(-6)@(np.array([0,np.sin(a),np.cos(a)])*Lc*1.0) for a in np.linspace(-1.12,1.75,24)],.0165,up=(1,0,0),m=8)[:2],A2)],'baseCr','tela')
# ---- cuerpo de piedra pulida: pectorales tallados, tatuajes en bajorrelieve y desconches
X['pinta_piel']=lambda Q,Nn,c:np.where((ruido3(Q,22,1)>.34)[:,None],hx(GC),np.where((ruido3(Q,22,1)<-.36)[:,None],hx(GO),c))
zig=lambda x,p,a:a*np.abs(((x/p)%1)-.5)*2
TX=[(lambda Q,c:np.where((bw(c)<.4)&(ruido3(Q,22,1)>.34),.01,-1),GC),(lambda Q,c:np.where((bw(c)<.5)&(Q[:,1]<cw0+.02)&(Q[:,0]<-.02),.0050-np.abs(((np.hypot(Q[:,0]+.095,Q[:,2]-Z(.80))/.022)%1)-.5)*.022-np.clip(np.hypot(Q[:,0]+.095,Q[:,2]-Z(.80))-.066,0,9),-1),R2)]
torsoM(GR,G4,k=1.25,z0=.04,ab=1,ex=TX[1:])
funda2('b',.10,.98,.0045,GR,nom='tatB',suav=2,sub=1,dec=.55,lados='R',mat='piel',zonas=[(lambda Q,c:.0060-np.abs(((bz(c)*.27+zig(np.arctan2(Q[:,1]-cw0,np.abs(Q[:,0])-.3),.9,.020))/.040)%1-.5)*.040,R2)])
funda2('p',1.10,1.86,.0045,GR,nom='tatP',suav=2,sub=1,dec=.55,lados='L',mat='piel',zonas=[(lambda Q,c:.0070-np.abs(((pz(c)*.42+zig(np.arctan2(Q[:,1]-cw0,np.abs(Q[:,0])-.13),.9,.024))/.048)%1-.5)*.048,R2)])
# collares: lei de flores y sarta de nueces negras pulidas con colmillo
G_=[];HL=[]
for i in range(20):
    a=i/20*2*PI_;o=np.array([np.sin(a),-np.cos(a),0]);p=np.array([0,yn-.004,Z(1.085)])+o*np.array([.150+.016*abs(np.sin(a)),.142,0])+[0,0,-.052*(.5+.5*np.cos(a))**1.6+.020*abs(np.sin(a))];n=nor(o*1.0+[0,0,.55]);R=alinea([0,0,1],n)@giro(0,0,i*37);k_=[RO,AM,FL,CR][i%4]
    for q in range(5): b=q*2*PI_/5;G_.append((*elip(p+R@np.array([np.cos(b)*.0195,np.sin(b)*.0195,.004]),(.0190,.0130,.0058),4,7,R@giro(0,0,np.degrees(b))),k_))
    G_.append((*elip(p+R@np.array([0,0,.009]),(.0070,.0070,.0070),5,7),AM if k_!=AM else RO))
    for q in(0,1): HL.append(pluma1(p-n*.004,nor(R@np.array([np.cos(q*3+1.),np.sin(q*3+1.),-.1])),n,.046,.013,VE if q else V2,pt=VC,curva=.12,m=5))
fijo(G_,'spine01','lei','tela');v,f,c=cierra2(HL);fijo([(v,f,c)],'spine01','leiH','pelo')
fijo([(*elip(np.array([np.sin(a)*.172,yn-.030-np.cos(a)*.150-.020*np.cos(a),Z(1.04)-.115*(.5+.5*np.cos(a))**1.5+.01]),(.0165,)*3,7,11),NE if i%2 else MA) for i,a in enumerate(np.linspace(-1.35,1.35,15))],'spine01','nueces','brillo');p=frente(.63,0,.052);fijo([(*tubo([p+[-.030,0,.030],p+[-.006,-.010,.004],p+[.018,-.008,-.004],p+[.036,-.002,.016]],lambda t,q:.0125*(1.02-t)**.6,m=8)[:2],CR),(*tubo([p+[-.034,0,.034],p+[-.020,-.004,.016]],.0145,m=8)[:2],AM)],'spine02','colmilloM','brillo')
# ---- brazaletes, muñequeras de fibra, hombreras de roca con musgo
aro('b',.52,.022,.016,RO,alto=.026);[aro('b',t,.026,.0075,AM,alto=.010) for t in(.44,.60)]
fibra=lambda t,a,v:np.where((np.sin(a*16+t*6)>0)[:,None],hx(CR),hx(C2))
funda2('b',1.58,1.88,.017,C2,nom='munM',suav=2,sub=1,dec=.5,zonas=[(lambda Q,c:.0052-np.abs(((bz(c)*.25)/.018)%1-.5)*.018,MA)],alto_=(RO,.0100,.016),bajo=(RO,.0085,.014))
for s in 'LR':
    q=1 if s=='L' else -1;fn=rama(s,'b');sh=fn(-.02);HR=[]
    for r_ in range(3):
        for i in range(12): a=(i+.5*(r_%2))/12*2*PI_;o=np.array([np.sin(a)*.8+q*.2,-np.cos(a),0]);b=sh+[q*(.030+.014*r_),0,.092-.026*r_]+o*np.array([.030+.026*r_,.036+.024*r_,0]);HR.append(pluma1(b,o*.8+[q*.35,0,-.75-.1*r_],nor(o+[q*.4,0,1.]),.085,.021,[RO,AM,RO][r_],pt=[AM,RO,A3][r_],curva=.22,m=6,tp=.70))
    v,f,c=cierra2(HR);fijo([(v,f,c)],{'upperarm01.'+s:.7,'spine01':.3},'hombrP','pelo');fijo([(*elip(sh+[q*.022,0,.096],(.044,.046,.020),7,14),A2),(*elip(sh+[q*.022,0,.110],(.020,.020,.010),6,10),TU)],{'upperarm01.'+s:.7,'spine01':.3},'boton','brillo')
# ---- capa de plumas con medias lunas rojas sobre amarillo
pc_=lambda t,a,v:np.where((t>.93)[:,None],hx(R2),np.where((np.hypot((np.abs(np.degrees(a)-180)-60)/52,(t-.42)/.30)<1)[:,None],hx(RO),np.where((np.hypot((np.degrees(a)-180)/30,(t-.92)/.26)<1)[:,None],hx(RO),hx(AM))))
capa(1.06,AM,nc=9,seg=4,vuelo=.24,ang=(94,266),filas=20,forro=R2,z1_=1.02,off=.060,pat=pc_)
K_=[o for o in OB if o['n']=='capa'][0];kt=cKDTree(K_['V']);P_=[];zs_c=K_['V'][:,2];kc=np.asarray(K_['C'])
for f_ in range(9):
    z_=np.quantile(zs_c,.965-.112*f_);ix=np.flatnonzero(np.abs(zs_c-z_)<.040);ix=ix[np.argsort(np.arctan2(K_['V'][ix,0],K_['V'][ix,1]))][(f_%2)*2::max(1,len(ix)//14)]
    for i,j_ in enumerate(ix): p=K_['V'][j_];o=nor((p-[0,cw0,p[2]])*[1,1,0]);cc=kc[j_];ro=cc[1]<.4;P_.append(pluma1(p+o*.008+[0,0,.03],[o[0]*.14,o[1]*.14,-1],o,.185,.042,(RO if i%3 else '#c42828') if ro else (AM if i%3 else '#e8a428'),pt=(R3 if (i+f_)%4==0 else R2) if ro else (A3 if (i+f_)%3 else A2),curva=-.05,tp=.76,m=6))
v,f,c=cierra2(P_);_,ix=kt.query(v);mete('plumasK',v,f,c,'pelo',None,wc=[K_['wc'][i] for i in ix])
# ---- faldellin de tapa con cenefas geometricas, faja trenzada, hojas de ti
def tp_(t,a,v):
    d=np.degrees(a)%360;c=np.tile(hx(CR),(len(v),1));u=(d/20)%1;c[(np.abs(u-.5)*2<np.clip(1-np.abs(t-.30)/.13,0,1))]=hx(MA);c[(np.abs(u-.5)*2>1-np.clip(1-np.abs(t-.62)/.13,0,1))]=hx(RO);c[(np.abs(t-.46)<.022)|(np.abs(t-.77)<.022)|(np.abs(t-.14)<.022)]=hx(M2);c[t>.88]=hx(RO);c[t>.95]=hx(AM);return c
falda(.12,.58,.085,tp_,off=.040,nc=12,seg=3,n='tapa',filas=24,r=.05,nt=26,tabla=.006,forro=C2)
HL=[];eF=elipse(.10,.062)
for r_ in range(2):
    for i in range(30): a=(i+.5*r_)/30*2*PI_;o=np.array([np.sin(a),-np.cos(a),0]);HL.append(pluma1(eF(a)+[0,0,-.006-.012*r_]+o*.006*(1-r_),o*.34+[.12*np.sin(i*2.3),0,-1],o,.155+.02*np.sin(i*1.9)-.03*(1-r_),.0195,[VE,V2,'#6ab444'][(i+r_)%3],pt=VC if i%2 else '#d8e87a',curva=-.10,m=7,tp=.72))
v,f,c=cierra2(HL);fijo([(v,f,c)],'spine05','hojasTi','pelo')
cinto(.13,C2,off=.044,alto=.030,g=.0110,mat='tela',pat=lambda t,a,v:np.where((np.sin(t*2*PI_*46+a*2)>0)[:,None],hx(CR),hx(MA)));cinto(.19,RO,off=.044,alto=.0085,g=.0085,mat='tela');cinto(.07,RO,off=.046,alto=.0085,g=.0085,mat='tela')
p=elipse(.13,.062)(0);MK=Esc(.0055);MK.caja(p,[.034,.014,.046],MA,k=.006,rd=.014).caja(p+[0,-.012,.020],[.030,.008,.008],MA,k=.006,rd=.005).cap([p+[0,-.014,.016],p+[0,-.020,-.006]],[.006,.009],MA,k=.005);MK.caja(p+[0,-.014,-.026],[.022,.008,.008],M2,k=.002,rd=.004).resta();[MK.elip(p+[s*.014,-.016,.004],[.0085,.006,.0065],M2,k=.002).resta() for s in(1,-1)];v,t=MK.malla(1100);fijo([(v,[tuple(i) for i in t],MK.colores(v,.004))]+[(*elip(p+[s*.014,-.0125,.004],(.0062,.004,.0050),6,9),AM) for s in(1,-1)]+[(*caja(p+[x,-.0125,-.026],(.0036,.003,.0060),None,.3),CR) for x in(-.014,-.005,.005,.014)],'spine05','mascaraT','brillo')
for s in 'LR':
    fn=rama(s,'p');HL=[]
    for i in range(18): a=(i+.5)/18*2*PI_;o=np.array([np.sin(a),-np.cos(a),0]);HL.append(pluma1(fn(1.10)+o*np.array([.064,.066,0]),o*.75+[0,0,-1],o,.100+.012*np.sin(i*2),.0165,[VE,V2][i%2],pt=VC,curva=-.02,m=6))
    v,f,c=cierra2(HL);fijo([(v,f,c)],{'lowerleg01.'+s:1},'tobilleraH','pelo');aro('p',1.10,.018,.0125,CR,lados=s,alto=.016,pat=lambda t,a,v:np.where((np.sin(t*2*PI_*22)>0)[:,None],hx(CR),hx(RO)))
pant(M2,z1=.06,t1=.40,off=.006,sim=None,arr=0,dec=.7,sub=0,nom='short')
piesE(GR,GO,GC,ancho=1.22,largo=1.04,alto=1.2);X['suela']=0;X['unas']=GC
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=GR)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'moku')
