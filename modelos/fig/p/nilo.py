cuerpo('nilo',g='m',mus=.50,peso=.22,pier=.30,hom=.18,cint=.25,H=.312,piel='#62b23c',piel2='#3a7a2a',mano=.95,pie=.6)
VE,V2,V3,V4,VC,V5,PA,P2,P3,RO,R2,R3,AZ,A2,A3,BL,B2,OR,ON,NE,CU='#62b23c','#3a7f2c','#94d455','#245a24','#eef0b0','#c9cf7c','#e2c072','#a87e36','#fae6a4','#d8432e','#94261e','#f58460','#27567e','#173654','#6aa6cc','#f6eee0','#cdc2ae','#efb63a','#a8741c','#1d1826','#7a4a26'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;X['sup']=lambda a,u,f=True:np.stack(np.broadcast_arrays(.40*np.sin(a),-.36*np.cos(a),u),-1);yn=bon('neck01')[1]
# ---- cabeza de rana esculpida: ancha y chata, cupulas de los ojos, papada clara y bocaza de lado a lado
bz_=lambda x:.098+.030*(abs(x)/.135)**2.2
e=Esc(.0056);e.elip(E3(0,.0,.150),E3(.150,.128,.084),VE,k=.03).elip(E3(0,-.070,.140),E3(.118,.076,.060),VE,k=.04).elip(E3(0,.045,.110),E3(.112,.095,.085),VE,k=.05)
for s in(1,-1): e.elip(E3(s*.080,-.060,.212),E3(.052,.054,.046),VE,k=.024).elip(E3(s*.116,-.030,.118),E3(.046,.076,.044),VE,k=.035);e.cap([E3(s*.030,-.128,.176),E3(s*.066,-.112,.186)],[.012*H_,.008*H_],V3,k=.016);e.elip(E3(s*.080,-.096,.214),E3(.041,.034,.036),VE,k=.006).resta()
e.elip(E3(0,-.02,.040),E3(.142,.150,.054),VE,k=.01).resta()
V,Tq=e.malla(4600);N=norm_(V,Tq);C=e.colores(V,.008);s0=ruido3(V,34,3);C=mix(C,hx(V2)[None],1.*((s0>.34)&(V[:,2]>.140*H_)&(V[:,1]>-.10*H_)));C=mix(C,hx(V3)[None],1.*((ruido3(V,30,9)>.42)&(s0<.1)&(V[:,2]>.13*H_)));C=mix(C,hx(V5)[None],1.*(V[:,2]<(.100+.030*(np.abs(V[:,0])/H_/.135)**2.2)*H_));en_cabeza(V,Tq,C,'craneoR','piel')
j=Esc(.0056);j.elip(E3(0,-.010,.074),E3(.140,.126,.046),VC,k=.03).elip(E3(0,-.066,.070),E3(.108,.074,.038),VC,k=.03).elip(E3(0,-.040,.040),E3(.088,.080,.044),VC,k=.04)
j.elip(E3(0,-.02,.146),E3(.150,.150,.044),VC,k=.004).resta();Vj,Tj=j.malla(2200);Cj=np.tile(hx(VC),(len(Vj),1));Cj=mix(Cj,hx(V5)[None],1.*((np.abs(((Vj[:,2]/H_)/.0145)%1-.5)<.16)&(Vj[:,2]<.066*H_)&(Vj[:,1]<-.03)));en_cabeza(Vj,Tj,Cj,'papadaR','piel','man');gestos(man=E3(0,.040,.100),par=E3(0,-.080,.212))
l_=Esc(.006);l_.elip(E3(0,-.060,.096),E3(.066,.066,.010),'#e8707a',k=.01);Vl,Tl=l_.malla(400);en_cabeza(Vl,Tl,'#e8707a','lenguaR','piel','man')
tq=cKDTree(V);Lb=[]
for x in np.linspace(-.146,.146,33):
    zz=(.099+.030*(abs(x)/.135)**2.2)*H_;c_=np.flatnonzero((np.abs(V[:,2]-zz)<.010)&(np.abs(V[:,0]-x*H_)<.010));p=V[c_[np.argmin(V[c_,1])]] if len(c_) else None
    if p is not None: Lb.append([x*H_,p[1]-.0015,zz])
Lb=np.array(Lb);Lb[1:-1]=(Lb[:-2]+Lb[1:-1]*2+Lb[2:])/4;cab([(*tubo(spl(Lb[::2],40),lambda t,q:.0052*np.sin(PI_*np.clip(t*.9+.05,0,1))**.4,up=(0,-1,0),m=6)[:2],V4)]+[(*tubo([Lb[i]+[0,-.002,.0],Lb[i]+[s*.008,.002,.012],Lb[i]+[s*.010,.006,.022]],.0046,m=6)[:2],V4) for i,s in((0,-1),(-1,1))]+[(*elip(E3(s*.026,-.1445,.158),E3(.0062,.005,.0048),6,9),V4) for s in(1,-1)],'boca','piel')
for s in(1,-1): ojo3(E3(s*.080,-.074,.213),0.0425*H_,(s*.50,-1,.0),'#fff3b8','#f0a020','#ffd95a',pup='#140f1c',tam=.80,parp=V2,parp2=V5,ceja=-9,lad=s,sube=.30,baja=.72)
cab([(*tubo([E3(s*.132,-.060,.176),E3(s*.146,-.010,.170),E3(s*.140,.050,.150),E3(s*.112,.100,.120)],lambda t,q:.0085*np.sin(PI_*np.clip(t*.9+.05,0,1))**.6,up=(0,0,1),m=6)[:2],OR) for s in(1,-1)]+[(*torno(E3(s*.143,.012,.140),[(-.004,.021),(.003,.020),(.005,.014),(.0055,0)],16,giro(0,s*82)),V2) for s in(1,-1)]+[(*torno(E3(s*.1465,.012,.140),[(.000,.0115),(.0035,.010),(.004,0)],12,giro(0,s*82)),V3) for s in(1,-1)],'franjaR','piel')
# brizna de junco en la comisura
b=Lb[7]+[0,-.002,-.002];Lh=np.array([b+[.012,.020,.0],b,b+[-.036,-.050,.006],b+[-.082,-.092,-.006],b+[-.118,-.118,-.032]]);cadena('briz','head',spl(Lh[1:],4)+O,r=.01,g=3,k=9,kf=.6,d=.88,c=0);v,f,t,a=tubo(spl(Lh,16),lambda t,q:.0042*(1-.5*t),m=6);cc=np.where((t>.7)[:,None],hx(PA),hx('#a8c050'));bri_=[(v,f,cc)]
q=spl(Lh,16);d=nor(q[-1]-q[-3]);[bri_.append((*tubo([q[-1]+d*(.004*i-.014),q[-1]+d*(.004*i+.004)+np.array([0,.4,.9])*.007*(-1)**i,q[-1]+d*(.004*i+.016)+np.array([0,.4,.9])*.006*(-1)**i],lambda t,qq:.0044*np.sin(PI_*np.clip(t*.8+.15,0,1))+.0004,m=5)[:2],P3 if i%2 else PA)) for i in range(7)];v,f,c=une(bri_);mete('brizna',v+O,f,c,'pelo',None,wc=reparte('briz',v+O))
# ---- sombrero de paja trenzada: conico y ancho, trama en anillos, cinta roja con sello, borde deshilachado y barbuquejo
hc=E3(0,.018,.268);Rh=giro(-8,-5);n_=60;PF=[(.0,.262),(.006,.250),(.034,.196),(.062,.142),(.086,.094),(.106,.052),(.118,.020),(.122,.003)]
u=np.linspace(0,1,22);zz=np.interp(u,np.linspace(0,1,8),[q[0] for q in PF]);rr=np.interp(u,np.linspace(0,1,8),[q[1] for q in PF]);a=np.linspace(0,2*PI_,n_,endpoint=False);rg=np.random.default_rng(4)
V_=np.concatenate([np.stack([np.sin(a)*(r+(.006*np.sin(a*9)+.005*np.sin(a*23) if i==0 else 0))*H_,-np.cos(a)*(r+(.006*np.sin(a*9) if i==0 else 0))*H_,np.full(n_,z)*H_+.0028*((np.arange(n_)//2+i)%2)],1) for i,(z,r) in enumerate(zip(zz,rr))]);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(21) for j in range(n_)];iu=np.repeat(np.arange(22),n_);ia=np.tile(np.arange(n_),22);cc=np.tile(hx(PA),(len(V_),1));cc[((ia//2+iu)%2==0)]=hx('#d2aa58');cc[(iu%5==4)]=hx(P2);cc[((ia*7+iu*3)%23==0)]=hx(P3)
W_=V_-[0,0,.008];ci=np.tile(hx(P2),(len(V_),1));ci[(ia%6<1)]=hx(CU);bo=[(j,n_*22+j,n_*22+(j+1)%n_,(j+1)%n_) for j in range(n_)]
cab([(np.concatenate([V_,W_])@Rh.T+hc,F_+[tuple(k+len(V_) for k in f[::-1]) for f in F_]+bo,np.concatenate([cc,ci]))],'sombrero','tela')
hp=lambda a_,r,z:hc+Rh@(np.array([np.sin(a_)*r,-np.cos(a_)*r,z])*H_);zr=lambda r:np.interp(-r,[-q[1] for q in PF],[q[0] for q in PF])
AC=[(*tubo([hp(t,.258,-.001) for t in np.linspace(0,2*PI_,61)],.0062,up=(0,0,1),m=6,cap=False)[:2],P2)]
for r0_,g_,c_ in((.128,.0125,RO),(.128,.004,OR)): AC.append((*tubo([hp(t,r0_+.002+(.004 if c_==OR else 0),zr(r0_)+.004) for t in np.linspace(0,2*PI_,49)],lambda t,q:np.sqrt(1/((np.cos(q)/.005)**2+(np.sin(q)/g_)**2)),up=lambda q:(q-hc)*[1,1,0]+[0,0,.10],m=8,cap=False)[:2],c_))
AC.append((*torno(hp(0,.0,.118),[(0,.016),(.010,.018),(.018,.012),(.030,.005),(.032,0)],12,Rh),RO));p=hp(.5,.136,zr(.128)+.004);Rn=alinea([0,0,1],nor(Rh@np.array([np.sin(.5)*.45,-np.cos(.5)*.45,.9])));AC+=[(*torno(p,[(-.002,.021),(.005,.021),(.007,.017),(.0075,0)],18,Rn),OR),(*caja(p+Rn@np.array([0,0,.0065]),(.0065,.0065,.002),Rn),R2)]
for i in range(34): t=i*2.399;l__=rg.uniform(.016,.036);b_=hp(t,.254,.002);AC.append((*tubo([b_,b_+(b_-hc)*[1,1,0]*l__*2.6+[rg.uniform(-.006,.006),0,-.012]],.0022,m=4)[:2],[PA,P2,P3][i%3]))
cab(AC,'cintaS','tela')
cab([(*tubo(spl([hp(s*1.62,.150,.030),E3(s*.166,-.010,.170),E3(s*.158,-.030,.080),E3(s*.080,-.090,.004),E3(0,-.112,-.012)],22),.0044,m=6)[:2],R2) for s in(1,-1)]+[(*elip(E3(0,-.113,-.014),.0105,7,10),OR)]+[(*tubo([E3(0,-.113,-.016),E3(s*.012,-.120,-.036),E3(s*.018,-.116,-.064)],lambda t,q:.0040+.0045*t,m=6)[:2],R2) for s in(1,-1)],'barbuq','tela')
# ---- haori rojo remendado de manga corta, cruzado, con cuello crema; vientre claro
X['pinta_piel']=lambda Q,Nn,c:np.where(((ruido3(Q,26,2)>.34)&(Nn[:,1]>-.45))[:,None],hx(V2),np.where((ruido3(Q,24,7)>.46)[:,None],hx(V3),c))
HR=top(RO,z0=-.02,manga=.86,cuello=-.030,off=lambda Q,c:.014+.030*np.clip(bz(c)/.86,0,1)*(bw(c)>.35)+.012*np.exp(-((c['z']-.0)/.12)**2),pico=.105,pw_=.085,arr=1.2,dec=.45,sub=1,nom='haori',forro=R2,sim=dict(frames=16,sobra=.05,rig=11),puno=(BL,.0085,.022),bajo=(BL,.0070,.014),zonas=[(lambda Q,c:np.where((bw(c)>.35),.0105-np.abs(((bz(c)*.27)/.058)%1-.5)*.058,-1) if 0 else np.where(bw(c)<.3,.0085-np.hypot(((Q[:,0]/.066+.5*(np.floor(Q[:,2]/.058)%2))%1-.5)*.066,((Q[:,2]/.058)%1-.5)*.058),-1),R3)])
for s in(1,-1): costura(HR,[[s*.082,yn+.040,Z(1.12)],[s*.090,yn-.030,Z(1.06)],frente(.80,s*.062,.04),frente(.60,s*.010,.04)] if s>0 else [[s*.082,yn+.040,Z(1.12)],[s*.090,yn-.030,Z(1.06)],frente(.80,s*.062,.04),frente(.56,s*.0,.04),frente(.34,s*-.055,.04),frente(.24,s*-.075,.04)],.0085,BL,alto=.020,nom='solapaH',n=26)
parche(HR,lambda Q,c:np.where(Q[:,1]<cw0,.026-np.maximum(np.abs((Q[:,0]+.085)*.95+(Q[:,2]-Z(.46))*.3),np.abs((Q[:,2]-Z(.46))*.95-(Q[:,0]+.085)*.3)),-1),.006,AZ,canto=BL,nom='parN')
# ---- capa de juncos (mino): cuatro capas de paja en laminas, cordon trenzado con nudo
P_=[];cy=yn+.010
for f_,(r0_,z_,l__,w_,n_f,b_) in enumerate(((.168,.900,.215,.024,34,-1.05),(.150,.965,.200,.024,32,-.85),(.128,1.035,.175,.022,29,-.58),(.104,1.095,.135,.020,25,-.26))):
    for i in range(n_f):
        a_=.36+(2*PI_-.72)*(i+.5*(f_%2))/(n_f-1);
        if abs(np.sin(a_))<.40 and np.cos(a_)>0 and f_<1: continue
        o=np.array([np.sin(a_),-np.cos(a_)*.80,0]);b=np.array([o[0]*(r0_+.050*abs(o[0])),cy+o[1]*r0_*1.02,Z(z_)+.034*abs(o[0])]);k=l__*(1+.22*np.sin(i*2.7+f_)+.16*abs(o[0]));P_.append(pluma1(b,o*(1-.04*abs(o[0]))+[.10*np.sin(i*3.1),0,b_-.06+.12*np.sin(i*2.3)+.12*abs(o[0])],[o[0]*.5,o[1]*.5,1.],k,w_*rg.uniform(1.0,1.35),[PA,'#cfa654',P3,'#c49848'][(i*3+f_)%4],pt=[P2,PA,P2,'#8a9a3a'][(i*5+f_)%4],curva=.20,tp=.60))
v,f,c=cierra2(P_);fijo([(v,f,c)],{'spine01':.9,'spine02':.1},'mino','pelo')
Lc=[[np.sin(a_)*.094,yn+.004-np.cos(a_)*.098,Z(1.128)-.016*np.cos(a_)] for a_ in np.linspace(0,2*PI_,40,endpoint=False)];ribete(Lc,.0125,P2,cier=True,m=8,nom='trenzaM',pat=lambda t,a,v:np.where((np.sin(t*150+a*2)>0)[:,None],hx(P2),hx(P3)));q=np.array([0,yn-.108,Z(1.10)]);fijo([(*elip(q,(.021,.015,.018),7,11),RO)]+[(*tubo([q,q+[s*.034,-.012,.016],q+[s*.050,-.010,-.004],q+[s*.018,-.008,-.010]],lambda t,qq:.0105*np.sin(PI_*np.clip(t*.8+.12,0,1))+.002,m=7)[:2],RO) for s in(1,-1)],'spine01','lazoM','tela')
for s,l__ in((1,.17),(-1,.13)): cinta(f'lm{s}','spine01',[q,q+[s*.020,-.020,-l__*.5],q+[s*.026,-.018,-l__]],lambda t:.010+.007*t,RO,th=.35,seg=2,g=6,k=8,c=64,up=(0,-1,0),pt=OR,nn=9)
# ---- faja ancha con dos caidas, calabaza de agua, bokuto de bambu y sello de madera
FJ=cinto(.20,A2,off=.040,alto=.046,g=.0110,mat='tela');cinto(.20,OR,off=.053,alto=.0085,g=.0050,mat='tela')
q=elipse(.20,.066)(.62);fijo([(*elip(q,(.022,.018,.024),8,11),A2)]+[(*tubo([q,q+[s*.030,-.014,.022],q+[s*.048,-.008,-.002],q+[s*.012,-.006,-.012]],lambda t,qq:.0125*np.sin(PI_*np.clip(t*.8+.12,0,1))+.002,m=7)[:2],A2) for s in(1,-1)],'spine05','nudoF','tela')
for i,(dx,l__) in enumerate(((.022,.36),(.060,.29))): cinta(f'fj{i}','pelvis',[q+[0,-.006,-.01],q+[dx*.6,-.034,-l__*.35],q+[dx,-.040,-l__*.7],q+[dx*1.2,-.034,-l__]],lambda t:.020+.014*t,lambda t,a,v:np.where((t>.90)[:,None],hx(OR),np.where(((t>.80)&(t<.86))[:,None],hx(BL),hx(A2))),th=.16,seg=3,g=6,k=8,c=64,up=(.4,-1,0),nn=13)
c=elipse(.10,.085)(-1.25);cadena('cal','pelvis',np.array([c+[0,0,.06],c+[-.012,-.004,-.03],c+[-.016,-.006,-.13]]),r=.03,g=6,k=10,kf=.6,d=.86,c=64);L=[(*torno(c+[-.014,-.005,-.075],[(-.066,0),(-.062,.024),(-.044,.045),(-.018,.052),(.008,.045),(.026,.029),(.036,.022),(.050,.028),(.064,.030),(.078,.024),(.088,.013),(.094,.011)],20),NA_:='#d8893a'),(*torno(c+[-.014,-.005,-.075],[(.092,.013),(.108,.012),(.110,0)],10),RO),(*tubo([c+[-.014,-.005,-.075]+np.array([np.cos(t)*.0245,np.sin(t)*.0245,.034]) for t in np.linspace(0,2*PI_,17)],.0055,up=(0,0,1),m=6,cap=False)[:2],R2),(*tubo(spl([c+[-.014,-.030,-.040],c+[-.006,-.034,.010],c+[.004,-.010,.062]],8),.0038,m=5)[:2],R2)]+[(*elip(c+[-.014+x,-.005-np.sqrt(max(0,.0515**2-x*x)),-.092+z],(.008,.003,.008),5,8),BL) for x,z in((0,.010),(-.018,-.006),(.018,-.006))];v,f,k_=une(L);mete('calabaza',v,f,k_,'brillo',None,wc=reparte('cal',v))
b0=np.array([.185,-.120,Z(.40)]);b1=np.array([.235,.330,Z(-.12)]);Lk=spl([b0,(b0+b1)/2+[.012,0,.016],b1],26);tt=np.linspace(0,1,26);v,f,t,a=tubo(Lk,lambda t,q:.0150*(1-.25*t)*(1+.12*np.exp(-(((t*6)%1-.5)/.09)**2)),up=(1,0,0),m=9);cc=np.tile(hx('#8aa648'),(len(v),1));cc[(np.abs((t*6)%1-.5)<.10)]=hx('#d8d88a');cc[t<.27]=hx(NE);cc[(t<.25)&((np.sin(t*95+a*2)>0))]=hx(RO);L=[(v,f,cc)];d=nor(Lk[8]-Lk[6]);L.append((*torno(Lk[7],[(-.006,.036),(-.003,.040),(.003,.040),(.006,.036)],20,alinea([0,0,1],d)),OR));L.append((*torno(Lk[7],[(-.0072,.024),(.0072,.024)],16,alinea([0,0,1],d)),ON));fijo(L,'spine05','bokuto','plas')
# ---- calzon indigo con olas, atado bajo la rodilla; vendas; manos y patas con ventosas y membrana
pant(AZ,z1=.16,t1=.96,off=.016,ancho=(.60,.45,.034),sim=dict(frames=12,sobra=.05,rig=9,grav=.5),dec=.42,sub=1,nom='calzon',bajo=(A2,.0100,.022),zonas=[(lambda Q,c:(lambda u:np.where((pz(c)>.03)&(pz(c)<.66),.0095-np.hypot(((u/.056+.5*(np.floor(Q[:,2]/.044)%2))%1-.5)*.056,((Q[:,2]/.044)%1-.5)*.044),-1))(np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.105)*.105),A3),(lambda Q,c:np.where(pz(c)>.70,.030-np.abs(pz(c)-.80)*.40,-1),A2),(lambda Q,c:np.where((pz(c)>.70),.0040-np.abs(np.abs(pz(c)-.80)*.40-.030),-1),BL)])
for s in 'LR':
    sg=1 if s=='L' else -1;p=rama(s,'p')(.96)+[sg*.072,-.030,0];fijo([(*elip(p,.012,6,9),R2)]+[(*tubo([p,p+[sg*.018,-.010,-.016*k_],p+[sg*.024,-.012,-.050-.010*k_]],lambda t,q:.0042+.003*t,m=6)[:2],RO) for k_ in(0,1)],{'lowerleg01.'+s:1},'atadoR','tela')
def vend_(k,t0,t1,nv,s,g_,off):
    fn=rama(s,k);L=[];T8=np.linspace(0,1,nv*16+1)
    for q in T8: c=fn(t0+(t1-t0)*q);d=nor(fn(t1)-fn(t0));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);a_=q*nv*2*PI_;b=c+(x*np.cos(a_)+y*np.sin(a_))*.03;i=P[cuer][wl[s][cuer]>.4] if k=='p' else None;L.append((c,x*np.cos(a_)+y*np.sin(a_)))
    return L
ven_=lambda Q,c,k:((pz(c) if k=='p' else bz(c))*(11 if k=='p' else 12)+.35*np.sin(np.arctan2(Q[:,1]-cw0,np.abs(Q[:,0])-(.13 if k=='p' else .3))))%1
for k,t0,t1,nm in(('p',1.20,1.84,'vendaP'),('b',1.22,1.74,'vendaB')): funda2(k,t0,t1,lambda Q,c,k=k:.009+.0055*np.abs(ven_(Q,c,k)),BL,nom=nm,suav=1,sub=1,dec=.6,alto_=(B2,.007,.012),bajo=(B2,.007,.012),zonas=[(lambda Q,c,k=k:.0050-np.abs(ven_(Q,c,k)-.5)*.03,'#b5a68c')])
for s in 'LR':
    L=[]
    for k in range(1,6): h,t,_=HU[f'finger{k}-3.{s}'];d=nor(t-h);fijo([(*elip(t+d*.002,(.0165,.0165,.0135),8,11),V3)],{f'finger{k}-3.{s}':1},'ventosaM','piel')
    q=P[cuer][(wf[s][cuer]>.5)];sg=1 if s=='L' else -1;cx=q[:,0].mean()+sg*.004;z_=q[:,2].min();yb=bon('foot.'+s)[1];an=bon('foot.'+s);e=Esc(.0060);e.cap([an+[0,.004,.085],an+[0,.002,.040],[cx,yb-.030,z_+.034]],[.036,.036,.034],VE,k=.03);e.elip([cx,yb+.018,z_+.026],[.030,.034,.026],VE,k=.03);tp_=[]
    for a_,l__ in((-.72,.150),(-.24,.186),(.26,.182),(.78,.142)): t_=np.array([cx+np.sin(a_)*l__,yb-.030-np.cos(a_)*l__,z_+.012]);tp_.append(t_);e.cap([[cx+np.sin(a_)*.02,yb-.040,z_+.030],(np.array([cx,yb-.03,z_+.034])+t_)/2+[0,0,.006],t_],[.024,.0155,.012],VE,k=.012);e.elip(t_+[np.sin(a_)*.010,-.008,.004],[.0205,.022,.0145],V3,k=.006)
    e.caja([cx,yb-.04,z_-.058],[.4,.5,.060],V5,k=.004).resta();v,t=e.malla(1700);cp=e.colores(v,.005);L=[(v,[tuple(i) for i in t],cp)];c0=np.array([cx,yb-.050,z_+.022])
    for i in range(3): A_,B_2=tp_[i]*.86+c0*.14+[0,0,.004],tp_[i+1]*.86+c0*.14+[0,0,.004];m_=(A_+B_2)/2*.80+c0*.20+[0,0,.004];V_=np.array([c0,A_,m_,B_2]);L.append((np.concatenate([V_+[0,0,.003],V_-[0,0,.003]]),[(0,1,2),(0,2,3),(6,5,4),(7,6,4),(1,5,6,2),(2,6,7,3)],V5))
    fijo(L,{'foot.'+s:1},'ancaR','piel');TAPA.append(('pie',s))
X['suela']=0;X['unas']=None
termina();caraw(sinojos=1,sinceja=1,sinboca=1,sinnariz=1,piel=VE,rubor=0)
