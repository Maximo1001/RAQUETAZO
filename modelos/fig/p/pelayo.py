cuerpo('pelayo',g='m',mus=.60,peso=.35,pier=.10,hom=.45,cint=.15,H=.310,piel='#fbf8fc',piel2='#b8b2cc',cuello=.9,mano=.75,baj=.05)
BL,B2,B3,NE,N2,AM,A2,A3,RO,R2,R3,AZ,Z2,Z3,OR,ON,O3,PI,P2,ME,M2,TU,CU='#fdfaff','#d6d2e6','#a6a0c0','#1e1a2c','#3a3450','#ffbe3c','#dc8420','#ffe08a','#e23a38','#9c2028','#ff7e6e','#2c6cc4','#1c3e84','#7cb4f4','#f2c042','#a8761e','#fff0b0','#f8a08c','#d46a5c','#c8d2e2','#7c88a0','#28b4b0','#7a4e30'
H_=HC/.30;E0=lambda *a:np.array(a,float)*H_;E3=lambda x,y,z:E0(x,y-.010,z+.070);X['sup']=lambda a,u,f=True:np.stack(np.broadcast_arrays(.32*np.sin(a),-.32*np.cos(a),u),-1);yn=bon('neck01')[1];rg=np.random.default_rng(4)
# ---- cabeza de pelicano: cuello en S, craneo fino, pico enorme con gancho y bolsa que se hincha
e=Esc(.0054);e.elip(E3(0,.022,.176),E0(.086,.108,.082),BL,k=.03).elip(E3(0,-.058,.156),E0(.056,.060,.052),BL,k=.035)
for s in(1,-1): e.cap([E3(s*.018,-.108,.194),E3(s*.050,-.086,.216),E3(s*.084,-.022,.212)],[.010*H_,.015*H_,.008*H_],BL,k=.014).elip(E3(s*.058,-.040,.126),E0(.030,.044,.032),BL,k=.024);e.elip(E3(s*.062,-.086,.178),E0(.028,.029,.029),BL,k=.010).resta()
e.cap([E0(0,.052,-.075),E0(0,.066,.0),E0(0,.062,.075),E0(0,.040,.145),E0(0,.006,.215)],[.076*H_,.058*H_,.050*H_,.048*H_,.056*H_],BL,k=.035,n=22)
V,Tq=e.malla(4600);N=norm_(V,Tq);C=e.colores(V,.010);u=V/H_-[0,-.010,.070];q=ruido3(V,16,3);C[(q>.24)]=hx(B2);aro_=np.hypot(np.abs(u[:,0])-.062,u[:,2]-.178)<.044;C[aro_&(u[:,1]<-.030)]=hx(PI);C[(np.hypot(np.abs(u[:,0])-.062,u[:,2]-.178)<.050)&~aro_&(u[:,1]<-.04)]=hx(P2);C[(u[:,1]>.045)&(u[:,2]>.03)&(u[:,2]<.20)&(np.abs(u[:,0])<.020)]=hx(A3);en_cabeza(V,Tq,C,'craneoP','pelo')
pk=Esc(.0046);pk.cap([E3(0,-.080,.150),E3(0,-.160,.152),E3(0,-.260,.140),E3(0,-.350,.122),E3(0,-.398,.108)],[.044*H_,.036*H_,.031*H_,.028*H_,.018*H_],AM,k=.02,n=20,plano=((0,0,1),.46));pk.cap([E3(0,-.100,.176),E3(0,-.200,.168),E3(0,-.330,.142),E3(0,-.400,.120)],[.010*H_,.009*H_,.009*H_,.011*H_],A3,k=.014);pk.cap([E3(0,-.392,.116),E3(0,-.420,.100),E3(0,-.418,.076)],[.017*H_,.014*H_,.005*H_],RO,k=.010)
for s in(1,-1): pk.elip(E3(s*.018,-.130,.168),E0(.007,.020,.0045),A2,k=.005).resta()
Vp,Tp=pk.malla(2200);Cp=pk.colores(Vp,.006);Cp=mix(Cp,hx(PI)[None],.9*suave((Vp[:,1]+.130*H_)/(.035*H_)));en_cabeza(Vp,Tp,Cp,'picoP','brillo')
pb=Esc(.0060)
for t in np.linspace(0,1,11): pb.elip(E3(0,-.075-.290*t,.118-.006*t-.052*np.sin(PI_*min(1,t*1.05))**.8*.9),E0(.042-.016*t,.030,.018+.044*np.sin(PI_*np.clip(t*.98+.05,0,1))**.9),PI,k=.03)
pb.caja(E3(0,-.2,.180),E0(.2,.4,.050),P2,k=.005).resta();Vb,Tb=pb.malla(2200);ub=Vb/H_-[0,-.010,.070];Cb=np.tile(hx(PI),(len(Vb),1));Cb[np.abs(((ub[:,1]+.4*ub[:,2])/.034)%1-.5)<.09]=hx(P2);Cb[ub[:,2]>.116]=hx(A2);en_cabeza(Vb,Tb,Cb,'bolsaP','piel','man');gestos(man=E3(0,-.045,.128),par=E3(0,-.084,.178))
for s in(1,-1):
    ojo3(E3(s*.0620,-.082,.178),.0345*H_,(s*.55,-1,.02),'#fffaf0','#2a8ac0','#8ae0f8',tam=.76,parp=P2,parp2=PI,ceja=-6,lad=s,sube=.46,baja=.70)
    gordo([E3(s*.026,-.108,.226),E3(s*.058,-.098,.240),E3(s*.092,-.054,.222)],.018,.011,col=N2,pt=NE,n=9,punta=.2,ref=E3(0,0,.15))
# cresta despeinada de plumas y plumon en cuello
P_=[]
for i in range(11): a=(i-5)/5;b=E3(.040*a,.045+.012*(i%2),.236-.030*abs(a));P_.append(pluma1(b,[a*.6,.75,.75-.4*abs(a)+.2*(i%2)],[0,-.4,1],.105-.03*abs(a)+.02*(i%3),.015,[BL,B2,A3][i%3],pt=[B2,B3,AM][i%3],curva=.35,tp=.66))
for i in range(28):
    a_=i/28*2*PI_+.1;o=np.array([np.sin(a_),-np.cos(a_),0]);z=.030-.014*(i%3);r_=.070+.006*(i%2);P_.append(pluma1(E0(o[0]*(r_+.010),.056+o[1]*(r_+.010)*1.05,z-.075),o*.24+[0,.04,-1],o,.066+.012*np.sin(i*2.1),.020,[BL,B2,'#f2eefa'][i%3],pt=B3 if i%4==0 else BL,curva=-.10,tp=.7))
v,f,c=cierra2(P_);cab([(v,f,c)],'plumP','pelo')
# gorra de socorrista hacia atras y gafas de espejo en la frente
hc=E3(0,.020,.222);Rh=giro(-8);T8=lambda v:hc+np.asarray(v,float)@Rh.T;n_=48;a=np.linspace(0,2*PI_,n_,endpoint=False);VV=np.concatenate([np.stack([np.sin(a)*r*.96,-np.cos(a)*r*1.12,np.full(n_,z)],1)*H_ for z,r in((-.004,.092),(.012,.094),(.030,.088),(.044,.072),(.053,.048),(.057,.022),(.058,0))]);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(6) for j in range(n_)];cc=np.where((np.tile(np.arange(n_)%8==0,7))[:,None],hx(R2),hx(RO));cc[:n_*2]=hx(BL);AC=[(T8(VV),F_,cc),(*elip(T8([0,0,.060*H_]),(.010,.010,.007),7,10),BL)]
A6=np.linspace(-1.0,1.0,19)+PI_;V6=np.concatenate([np.stack([np.sin(A6)*(.088+q*.034),-np.cos(A6)*(.103+q*.075*np.cos((A6-PI_)*.9)**.7),(-.002-q*.020)+0*A6],1)*H_ for q in(0,.35,.7,1)]);F6=[(i*19+j,i*19+j+1,(i+1)*19+j+1,(i+1)*19+j) for i in range(3) for j in range(18)];n0=normales(V6,F6);F6=F6 if n0[:,2].mean()>0 else [q[::-1] for q in F6];n0=normales(V6,F6);AC+=[(T8(np.concatenate([V6+n0*.003,V6-n0*.004])),F6+[tuple(k+76 for k in q[::-1]) for q in F6],RO)];v,f=placa(np.zeros(3),[(np.sin(t)*.020,np.cos(t)*.020) for t in np.linspace(0,2*PI_,17)[:-1]],.004);p=T8([0,-.108*H_,.020*H_]);AC.append((v@giro(-18).T+p,f,BL));AC.append((*tubo([p+[x,-.007,.006*np.sin(x*330)] for x in np.linspace(-.013,.013,9)],.0028,m=5)[:2],AZ));AC.append((*tubo([p+[x,-.007,-.008+.005*np.sin(x*330)] for x in np.linspace(-.011,.011,9)],.0024,m=5)[:2],AZ));cab(AC,'gorraP','tela')
# ---- pecho de plumas, camiseta de tirantes roja con franja, silbato y bañador
Vc,Tc,Nc,wc_=cuerpo_t(1);cc_=coord(Vc,wc_);bt=np.where(cc_['bLw']>cc_['bRw'],cc_['bL'],cc_['bR'])*1.-9*(np.maximum(cc_['bLw'],cc_['bRw'])<=.4)
TS=top(RO,z0=-.04,manga=.02,cuello=-.085,off=.013,arr=.7,dec=.42,sub=1,nom='tirP',sim=dict(frames=12,sobra=.03,rig=11),puno=(BL,.0070,.012),ribc=(BL,.0070,.012),oculta=[lambda Q,c:np.where(bw(c)>.45,.05-bz(c),1.)] if 0 else (),zonas=[(lambda Q,c:np.where(bw(c)<.5,np.minimum(Q[:,2]-Z(.34),Z(.56)-Q[:,2]),-1),BL),(lambda Q,c:np.where(bw(c)<.5,np.minimum(Q[:,2]-Z(.38),Z(.52)-Q[:,2]),-1),AZ)])
v,f=placa(np.zeros(3),[(np.sin(t)*.046,np.cos(t)*.046) for t in np.linspace(0,2*PI_,23)[:-1]],.005);p,n1,_=sobre_prenda(TS,frente(.46,0,.03));p=np.asarray(p)+[0,-.004,0];L=[(v@giro(-8).T+p,f,BL),(*tubo([p+[np.sin(t)*.028,-.010,np.cos(t)*.028] for t in np.linspace(0,2*PI_,25)],.0085,up=(0,-1,0),m=7,cap=False)[:2],RO)]+[(*tubo([p+[np.sin(t+d_)*.028,-.010,np.cos(t+d_)*.028] for d_ in np.linspace(-.24,.24,5)],.0092,up=(0,-1,0),m=7)[:2],BL) for t in np.arange(4)*PI_/2+PI_/4];cose(TS,L,nom='emblP',mat='tela')
q0=frente(.86,0,.050);p=frente(.60,.030,.050);cadena('silP','spine01',np.array([q0,(q0+p)/2,p]),r=.02,g=6,k=9,kf=.6,d=.86,c=2);L=[(*tubo(spl([[s*.066,yn-.06,Z(1.10)],[s*.050,q0[1]+.006,Z(.96)],q0*.5+p*.5+[s*.012,0,0],p+[0,0,.012]],16),.0050,m=6)[:2],AZ) for s in(1,-1)];c=p+[0,-.014,-.018];L+=[(*torno(c,[(-.014,.0),(-.013,.024),(.013,.024),(.014,0)],18,giro(0,90)),OR),(*caja(c+[0,-.026,.013],(.0135,.028,.009),None,.2),OR),(*caja(c+[0,-.012,.024],(.009,.006,.003),None,.2),NE),(*elip(c,(.0155,.013,.013),6,9),ON)];v,f,c_=une(L);mete('silbatoP',v,f,c_,'metal',None,wc=reparte('silP',v))
pant(AZ,z1=.06,t1=.72,off=.022,ancho=(.4,.4,.018),sim=dict(frames=12,sobra=.05,rig=9),arr=1.1,dec=.42,sub=1,nom='banaP',bajo=(BL,.0065,.012),zonas=[(lambda Q,c:np.where(pz(c)>-.2,.014-np.abs(np.degrees(np.arctan2(Q[:,1]-cw0,np.abs(Q[:,0])-.095)))*.0011,-1),BL),(lambda Q,c:np.where((np.abs(((Q[:,2]+.010*np.sin(np.arctan2(Q[:,0],-(Q[:,1]-cw0))*16))/.055)%1-.5)<.07),.01,-1),Z3)]);cinto(.07,BL,off=.030,alto=.014,g=.0100,mat='tela')
# ---- flotador con cuerda a la cadera, botiquin, tabla de rescate y megafono
ce=(elipse(.13,.0)(0)+elipse(.13,.0)(PI_))/2;R_=.192;v,f,t,a=tubo([ce+[np.sin(q)*R_*1.06,-np.cos(q)*R_*.94,.012*np.sin(q)] for q in np.linspace(0,2*PI_,61)],.062,up=(0,0,1),m=16,cap=False);k_=np.where(((t*4+.125)%1<.42)[:,None],hx(BL),hx(RO));fijo([(v,f,k_)],{'spine05':.7,'spine04':.3},'flotador','brillo');L=[]
for i in range(4):
    q=(i+.335)/4*2*PI_-PI_/16*0
    for d_ in(-.40,.40): qq=(i*.25+.085)*2*PI_+d_*.0
for i in range(8):
    qa=i*PI_/4+.33;qb=(i+1)*PI_/4+.33;pa=ce+[np.sin(qa)*(R_*1.06+.063),-np.cos(qa)*(R_*.94+.063),.004];pb_=ce+[np.sin(qb)*(R_*1.06+.063),-np.cos(qb)*(R_*.94+.063),.004];qm=(qa+qb)/2;pm=ce+[np.sin(qm)*(R_*1.06+.070),-np.cos(qm)*(R_*.94+.070),-.040];L+=[(*tubo(spl([pa,pm,pb_],9),.0065,m=6)[:2],A3),(*tubo([ce+[np.sin(qa)*R_*1.06,-np.cos(qa)*R_*.94,0]+np.array([np.sin(qa)*np.cos(w)*.064,-np.cos(qa)*np.cos(w)*.064,np.sin(w)*.064]) for w in np.linspace(0,2*PI_,19)],.0055,m=6,cap=False)[:2],A2)]
fijo(L,{'spine05':.7,'spine04':.3},'cuerdaF','tela')
b=espalda(.60,0,.060);Rb=giro(6,14);n_=40;t=np.linspace(0,2*PI_,n_,endpoint=False);sx=.125*np.abs(np.sin(t))**.9*np.sign(np.sin(t))*(1-.10*np.cos(t));sz=np.cos(t)*.400;V_=np.concatenate([np.stack([sx*k,np.full(n_,y)+.050*(sz/.4)**2*(sz>0),sz*(1-(1-k)*.35)],1) for y,k in((-.016,.0),(-.016,.90),(.0,1.),(.018,.90),(.018,.0))]);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(4) for j in range(n_)];n0=normales(V_,F_);F_=F_ if (V_[2*n_:3*n_]*n0[2*n_:3*n_]).sum()>0 else [q[::-1] for q in F_];cc=np.tile(hx(BL),(len(V_),1));cc[(np.abs(V_[:,2]+.10)<.05)|(np.abs(V_[:,2]-.27)<.03)]=hx(RO);Vv=V_@Rb.T+b+[0,.030,0]
zz=np.linspace(-.40,.40,34);Vt=[];Ct=[];w=lambda z:.125*np.sqrt(max(0,1-(z/.402)**2))**.9*(1-.10*z/.4)
for z in zz:
    for x,y in((-1,0),(-.8,.018),(-.27,.022),(-.02,.024),(.02,.024),(.27,.022),(.8,.018),(1,0),(.8,-.016),(0,-.018),(-.8,-.016)): Vt.append([x*w(z),y+.050*(z/.4)**2*(z>0),z]);Ct.append(hx(RO) if (abs(z+.10)<.045 or abs(z-.25)<.022) else hx(TU) if abs(x)<.03 else hx(BL))
Vt=np.array(Vt);m_=11;Ft=[(i*m_+j,i*m_+(j+1)%m_,(i+1)*m_+(j+1)%m_,(i+1)*m_+j) for i in range(33) for j in range(m_)];n0=normales(Vt,Ft);Ft=Ft if (Vt*[1,1,0]*n0).sum()>0 else [q[::-1] for q in Ft];hT={'spine01':.35,'spine02':.45,'spine03':.2};fijo([(Vt@Rb.T+b+[0,.030,0],Ft,np.array(Ct))]+[((v_ @Rb.T+b+[0,.030,0]),f_,NE) for v_,f_ in [tubo(spl([[s*.075,.018,.10],[s*.086,.052,.04],[s*.086,.052,-.03],[s*.075,.018,-.09]],10),.0080,m=7)[:2] for s in(1,-1)]],hT,'tablaP','brillo')
correa((TS,),[[.120,yn-.03,Z(1.03)],frente(.75,.060,.03),frente(.40,-.110,.03),frente(.24,-.160,.03),espalda(.30,-.12,.03),espalda(.70,.02,.03),espalda(.98,.110,.03)],.0070,NE,alto=.0150,alza=.008,nom='corP',n=60)
b=elipse(.20,.150)(1.35);cadena('meg','spine05',np.array([b,b-[0,0,.07],b-[0,0,.16]]),r=.04,g=8,k=9,kf=.6,d=.86,c=64);c=b+[.018,-.010,-.120];R=giro(68,0,28);v,f,k_=une([(*torno(c,[(-.075,.0),(-.074,.019),(-.050,.022),(.030,.038),(.070,.066),(.078,.068),(.076,.060),(.030,.030),(.0,.0)],22,R),BL),(*torno(c,[(.066,.0665),(.080,.0700)],22,R,cap=False),RO),(*torno(c,[(-.078,.0215),(-.066,.0215)],16,R,cap=False),RO),(*tubo([c+R@np.array([0,-.022,-.040]),c+R@np.array([0,-.058,-.036]),c+R@np.array([0,-.056,.006]),c+R@np.array([0,-.030,.010])],.0075,m=7)[:2],NE),(*tubo([b,c+[0,0,.02]],.005,m=5)[:2],NE)]);mete('megaP',v,f,k_,'brillo',None,wc=reparte('meg',v))
# ---- plumas en brazos y hombros, gafas de espejo colgadas del escote, patas palmeadas
dB=np.zeros_like(Vc)
for q in 'LR': r=rama(q,'b');dB[cc_['b'+q+'w']>.4]=nor(r(2)-r(0))
dB[np.abs(dB).sum(1)<.1]=[0,0,-1.];pelusa(Vc,Nc,wc_,lambda q:((bt>-.2)&(bt<1.62)&(q[:,2]<Z(1.06))).astype(float),lambda q:.044,lambda q:np.where((ruido3(q,18,2)>.16)[:,None],hx(B2),np.where((ruido3(q,18,7)>.26)[:,None],hx(B3),hx(BL))),lambda q:dB,n=330,nom='plumB',alza=.22,forma=(.75,1.7))
for s in 'LR':
    fn=rama(s,'b');P_=[];d=nor(fn(1.9)-fn(1.0))
    for i in range(9): t_=.30+.17*i;q=fn(t_);dd=nor(fn(t_+.1)-fn(t_));o=nor(np.array([0,1.,-.15])-dd*(np.array([0,1.,-.15])@dd));P_.append(pluma1(q+o*.045,dd*.90+o*.42,np.cross(dd,o)*(1 if s=='L' else -1),.120+.016*i*(i<6)-(.075 if i in(3,4) else 0),.026,[BL,B2][i%2] if i<6 else NE,pt=NE if i>2 else B3,curva=.10,tp=.60))
    v,f,c=cierra2(P_[:5]);fijo([(v,f,c)],{'upperarm01.'+s:1},'guiaA','pelo');v,f,c=cierra2(P_[5:]);fijo([(v,f,c)],{'lowerarm01.'+s:1},'guiaB','pelo')
for t_,k in((1.70,RO),): aro('b',t_,.012,.012,k,alto=.024)
piesA(AM,A2,NE,g=.0190,l=(.150,.172,.150,.070),tarso=1.30,anc=.034)
for s in 'LR':
    fn=rama(s,'p');an=bon('foot.'+s);z_=P[cuer][(wf[s][cuer]>.5)][:,2].min();b_=np.array([an[0],an[1]-.004,z_+.018]);V_=[b_+[0,.0,.012]];aa=np.linspace(-.66,.66,13)
    for r in(.5,1.): V_+=[b_+np.array([np.sin(a_),-np.cos(a_),0])*r*(.150+.018*np.cos(a_*2.2)-.016*np.abs(np.sin(a_/.62*PI_)))+[0,0,-.008*r] for a_ in aa]
    V_=np.array(V_);F_=[(0,1+j,2+j) for j in range(12)]+[(1+j,14+j,15+j,2+j) for j in range(12)];n0=normales(V_,F_);F_=F_ if n0[:,2].mean()>0 else [q[::-1] for q in F_];fijo([(np.concatenate([V_,V_-[0,0,.007]]),F_+[tuple(k+27 for k in q[::-1]) for q in F_],AM)],{'foot.'+s:1},'membrana','plas');PL2=[]
    for r_ in range(3):
        for i in range(11): a_=(i+.5*(r_%2))/11*2*PI_;o=np.array([np.sin(a_),-np.cos(a_),0]);bb=fn(.95+.10*r_)+o*(.070-.007*r_);PL2.append(pluma1(bb,o*.30+[0,0,-1],o,.095+.012*np.sin(i*2.1),.026,[BL,B2,BL][(i+r_)%3],pt=[B3,BL][(i+r_)%2],curva=-.10,tp=.70))
    v,f,c=cierra2(PL2);fijo([(v,f,c)],{'lowerleg01.'+s:1},'plumonQ','pelo')
c=frente(.86,-.050,.042);L=[]
for s in(1,-1): L+=[(*elip(c+[s*.030,-.006,-.008],(.026,.010,.020),8,14,giro(-10,s*4)),AZ),(*tubo([c+[s*.030+np.cos(q)*.027,-.006,-.008+np.sin(q)*.021] for q in np.linspace(0,2*PI_,19)],.0042,up=(0,-1,0),m=6,cap=False)[:2],NE),(*elip(c+[s*.030-.008,-.016,-.002],(.008,.003,.004),5,7,giro(0,30)),TU)]
L.append((*tubo([c+[-.006,-.008,.0],c+[.006,-.008,.0]],.004,m=5)[:2],NE));fijo(L,{'spine01':.6,'spine02':.4},'gafasP','brillo')
X['unas']=B3
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=BL)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'pelayo')
