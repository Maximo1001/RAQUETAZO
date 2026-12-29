A_=X.get('dos',0);IDG='direte' if A_ else 'gemelos';sA=-1 if A_ else 1
cuerpo(IDG,g='f' if A_ else 'm',mus=.42 if not A_ else .34,peso=.26,pier=.50,hom=-.08 if A_ else .12,cint=.42 if A_ else .30,H=.284,piel='#f8d2b2',piel2='#cc8e72',mano=.6)
cabeza(mand=.92 if A_ else .98,nariz=.84,labio=1.05 if A_ else .95,pomulo=.5,menton=.95)
RJ,R2,R3,AZ,A2,A3,OR,ON,O3,BL,B2,NE,N2='#ee4030','#a8222c','#ff8a70','#2c5ae0','#1c3494','#7aa8ff','#f8c23a','#b07c1c','#fff0a8','#fdf8ee','#d8d0e2','#241d3a','#453a66'
C1,C2,D1,D2,L1,L2=(AZ,RJ,A2,R2,A3,R3) if A_ else (RJ,AZ,R2,A2,R3,A3);PE,P2,P3=('#4a6cf0','#2c3ea8','#9cc4ff') if A_ else ('#f48a2a','#b8501c','#ffd070')
yn=bon('neck01')[1]
def casca(p,r,d=(0,0,-1),c=OR):
    R=alinea([0,0,-1],nor(np.asarray(d,float)));p=np.asarray(p,float);return [(*elip(p,r,7,10,R),c),(*tubo([p+R@np.array([np.cos(a)*r*1.02,np.sin(a)*r*1.02,-.001]) for a in np.linspace(0,2*PI_,11)],r*.11,up=tuple(R[:,2]),m=5,cap=False)[:2],ON),(*caja(p+R@np.array([0,0,-r*.93]),(r*.62,r*.12,r*.16),R,.3),NE),(*elip(p+R@np.array([r*.62,0,-r*.72]),r*.20,5,7),NE),(*elip(p+R@np.array([-r*.62,0,-r*.72]),r*.20,5,7),NE),(*tubo([p+R@np.array([0,0,r*.9]),p+R@np.array([0,0,r*1.35])],r*.24,m=6)[:2],ON)]
# ---- pelo: el, revuelto y corto; ella, dos coletas en tirabuzon
casco(lo=.80,lat=.44,nuca=.18,vol=.075,surcos=16,col=PE,peina=.5)
for i,(a,u1,c_) in enumerate(((-50,.42,P2),(-37,.52,PE),(-24,.585,PE),(-11,.55,P2),(3,.60,PE),(16,.56,PE),(29,.60,P2),(42,.50,PE),(54,.40,P2))): a=a*sA;gordo([sobre(a*.6,.90,.09),sobre(a*.85,.80,.19),sobre(a*1.02+5*(-1)**i,u1+.09,.20),sobre(a*1.10+7*(-1)**i,u1-.02,.23 if not A_ else .19)],.040,.020,col=c_,pt=P3,g0=.55,g1=.85,n=10,punta=.06)
for s in(1,-1):
    for j,(a,l_) in enumerate(((68,.10),(86,.09),(106,.11),(128,.12),(150,.11),(172,.12))):
        k_=0 if A_ else .035*(j%2+1);b=sobre(s*a,.36,.15);o=nor(np.array([np.sin(np.radians(s*a)),-np.cos(np.radians(s*a)),0]));gordo([sobre(s*a,.74,.10),sobre(s*a,.52,.165),b,b+o*(.012+k_*.5)+[0,0,-l_*.42],b+o*(.018+k_*1.1)+[0,0,-l_*.62+k_*.7]],.046,.022,col=PE if j%2 else P2,pt=P3,g0=.6,g1=.92,n=11,punta=.08)
    if A_:
        p=sobre(s*104,.40,.20);tirabuzon(p+[s*.010,.0,0],.33,.026,.040,2.6,f'ti{s}',s,PE,P3);tirabuzon(p+[s*.018,.026,0],.25,.022,.032,2.4,f'tj{s}',s,P2,P3);cab([(*torno(p+[s*.010,.010,.004],[(-.014,.024),(-.008,.034),(.008,.034),(.014,.024)],14),C1)],'gomaD','tela')
# ---- gorro de bufon: casquete a gajos, tres cuernos rellenos con rombos, banda dorada de picos y cascabeles
hg=.79*HC;v,f=torno([0,.004,hg],[(-.012,.132),(-.004,.1405),(.012,.142),(.040,.135),(.064,.110),(.082,.070),(.092,.030),(.094,0)],40,giro(-5));an=np.arctan2(v[:,0],-v[:,1]);ga=np.floor((np.degrees(an)%360)/45).astype(int)%2;cab([(v,f,np.where((ga==(1 if A_ else 0))[:,None],hx(C1),hx(C2)))],'gorro','tela')
for i in range(8): a=np.radians(45*i);cab([(*tubo([giro(-5)@np.array([np.sin(a)*r,-np.cos(a)*r,h])+[0,.004,hg] for h,r in((-.004,.1430),(.014,.1445),(.041,.1375),(.066,.112),(.084,.071),(.095,.02))],.0036,m=5)[:2],OR)],'vivoG','metal')
def rom(c1,c2,l1,na=3,nt=5): return lambda t,a,v:np.where((np.abs(((a/(2*PI_)*na*2)%2)-1)+np.abs(((t*nt*2)%2)-1)<.80)[:,None],hx(l1),np.tile(hx(c1),(len(v),1)))
CU=[(1,C1,L1,[[.050,.0,.95*HC],[.110,-.004,1.17*HC],[.215,-.010,1.27*HC],[.305,-.018,1.10*HC],[.315,-.030,.84*HC]]),(-1,C2,L2,[[-.050,.0,.95*HC],[-.110,-.004,1.17*HC],[-.215,-.010,1.27*HC],[-.305,-.018,1.10*HC],[-.315,-.030,.84*HC]]),(0,C2 if A_ else C1,OR,[[.0,.045,1.00*HC],[-.02*sA,.090,1.20*HC],[-.05*sA,.180,1.22*HC],[-.06*sA,.250,1.02*HC],[-.05*sA,.262,.80*HC]])]
for s,c,l1,L in CU:
    k=f'cu{s}';L=np.array(L);cinta(k,'head',L+O,lambda t:np.interp(t,[0,.12,.35,.65,.9,1],[.066,.072,.066,.046,.022,.012])*(1+.05*np.sin(t*34)),c,th=.92,seg=4,g=1.2,k=13,kf=.75,d=.88,up=(0,-1,.05),c=0,nn=25,m=12);q=spl(L,25)
    for j in(8,16,22): d=nor(q[j+1]-q[j-1]);rr=np.interp(j/24,[0,.12,.35,.65,.9,1],[.066,.072,.066,.046,.022,.012])+.002;v,f=torno(q[j]+O,[(-.004,rr*.97),(0,rr*1.05),(.004,rr*.97)],16,alinea([0,0,1],d),cap=False);mete('aroC',v,f,OR,'metal',None,wc=reparte(k,v))
    PT=[]
    for i_,j in enumerate((3,5,6,10,12,14,18,20)):
        d=nor(q[j+1]-q[j-1]);u1=nor(np.cross(d,[0,1,0]));u2=np.cross(d,u1);rr=np.interp(j/24,[0,.12,.35,.65,.9,1],[.066,.072,.066,.046,.022,.012])*(1+.05*np.sin(j/24*34))
        for w_ in range(3): b_=w_*2*PI_/3+i_*1.9;o_=u1*np.cos(b_)*.92+u2*np.sin(b_);PT.append((*elip(q[j]+O+o_*rr*.985,(rr*.24,rr*.24,.0045),4,8,alinea([0,0,1],nor(o_))),OR if s==0 else BL))
    v,f,cc=une(PT);mete('lunarG',v,f,cc,'tela',None,wc=reparte(k,v))
    d=nor(q[-1]-q[-3]);v,f,cc=une(casca(q[-1]+d*.030,.029,d));mete('cascaG',v+O,f,cc,'metal',None,wc=reparte(k,v+O))
B_=[]
for i in range(16):
    a=(i+.5)*PI_/8;w=PI_/8*.5;fn=lambda a_,h,r:giro(-5)@np.array([np.sin(a_)*r,-np.cos(a_)*r,h])+[0,.004,hg];V_=np.array([fn(a-w,-.014,.146),fn(a+w,-.014,.146),fn(a,.034,.1475),fn(a-w,-.014,.140),fn(a+w,-.014,.140),fn(a,.034,.141),fn(a,-.002,.153)]);B_.append((V_,[(0,1,6),(1,2,6),(2,0,6),(0,2,5,3),(1,4,5,2)],OR));B_.append((*elip(fn(a,.036,.1475),.0055,5,7),O3))
    if i%2==0: B_.append((*elip(fn(a,.004,.152),(.0075,.0075,.0085),6,9),C1 if i%4 else C2))
Lb=[giro(-5)@np.array([np.sin(a)*.1455,-np.cos(a)*.1455,-.016])+[0,.004,hg] for a in np.linspace(0,2*PI_,49)];B_.append((*tubo(Lb,lambda t,q:np.sqrt(1/((np.cos(q)/.006)**2+(np.sin(q)/.0095)**2)),up=lambda q:q*[1,1,0],m=8,cap=False)[:2],OR));cab(B_,'bandaG','metal')
for s in(1,-1): p=sobre(s*88,.27,.025);cab(casca(p+[s*.012,-.004,-.016],.0125),'pendC','metal')
# ---- jubon de rombos ceñido, mitades, botones de cascabel; faldoncillo de picos con cascabel en cada punta
gra_=lambda Q:np.degrees(np.arctan2(Q[:,0],-(Q[:,1]-cw0)))
rob_=lambda Q,k=1.:k-np.abs(((gra_(Q)/18)%2)-1)-np.abs((((Q[:,2]-Z(.1))/.054)%2)-1)

pzr_=lambda Q:(np.floor((gra_(Q)+18)/36).astype(int)+np.floor((Q[:,2]-Z(.1)+.054)/.108).astype(int))%2
J=top(BL,z0=.06,manga=.12,cuello=-.022,off=lambda Q,c:.0105-.004*np.exp(-((c['z']-.28)/.14)**2),arr=.45,dec=.40,sub=1,nom='jubon',gl=.10,zonas=[(lambda Q,c:np.where((bw(c)<.8)&(pzr_(Q)==0),rob_(Q,.93)*.03,-1),C1),(lambda Q,c:np.where((bw(c)<.8)&(pzr_(Q)==1),rob_(Q,.93)*.03,-1),C2)],ribc=(OR,.0055,.011,'metal'))
for z in(.88,.74,.60,.46,.32,.18):
    p,n_,_=sobre_prenda(J,frente(z,0,.03));cose(J,casca(np.asarray(p)+nor(n_)*.012,.0135,nor(np.asarray(n_)+[0,0,-.7])),nom='botonC',mat='metal')
costura(J,[frente(z,0,.03) for z in(.98,.8,.6,.4,.2,.08)],.0042,OR,alto=.007,mat='metal',nom='vivoJ')
tri=lambda a,n:1-np.abs(((a/(2*PI_)*n*2)%2)-1)
NP=10;e0=elipse(.12,.022);e1=elipse(.0,.040)
def recF(a,t): h=1-tri(a,NP);l=.075+.085*h;p=e0(a);q=e1(a);u=suave(t*1.2);d=np.array([np.sin(a),-np.cos(a),0]);return np.array([p[0]*(1-u)+q[0]*u,p[1]*(1-u)+q[1]*u,p[2]-l*t])+d*(.040+.018*h)*t**1.2
qf=lambda a:(np.floor((a/(2*PI_)*NP)+.5).astype(int)%2==0)
panel('fp','pelvis',None,None,C1,(0,360),nc=NP,seg=1,filas=7,rec=recF,nt=20,tabla=.0025,pat=lambda t,a,v:np.where((t>.86)[:,None],hx(OR),np.where(qf(a)[:,None],hx(C1),hx(C2))),c=80,k=16,r=.03,forro=NE,mat='tela')
bs_=[]
for i in range(NP):
    a=i/NP*2*PI_;p=recF(a,1.)+[0,0,-.013];v,f,cc=une(casca(p,.0135));mete('cascaF',v,f,cc,'metal',None,wc=reparte(f'fp{i}_',v))
cinto(.13,NE,off=.026,alto=.020,g=.0070,heb='placa',heb_col=OR,tach=O3)
# ---- mangas farol acuchilladas de dos colores, hombreras de picos, gorguera, guantes con vuelta dorada
for s in 'LR':
    c_,k_=(C2,L2) if (s=='L')==(not A_) else (C1,L1);nz=8;funda('b',s,-.02,.78,lambda t,a:.016+.062*np.sin(PI_*np.clip(t*.92+.06,0,1))**.7*(1-.20*(np.cos(a*nz)<-.55)),lambda t,a,v:np.where((np.cos(a*nz)<-.40)[:,None],hx(OR),hx(c_)),n=14,m=48,nom='farolB');aro('b',.79,.020,.0085,OR,lados=s,alto=.014,mat='metal')
    funda2('b',.76,1.56,.0075,BL,lados=s,nom='mangaB',suav=3,sub=1,dec=.6,arr=.7,zonas=[(lambda Q,c:.0105-np.abs((bz(c)*.232/.042)%1-.5)*.042,k_ if 0 else c_)]);o_=C1 if c_==C2 else C2
    funda2('b',1.60,9,.005,o_,lados=s,nom='guanteB',suav=2,sub=0,dec=.8)
    fn=rama(s,'b');d=nor(fn(1.72)-fn(1.5));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);G_=[(*torno(fn(1.66),[(-.012,.050),(-.007,.054),(.007,.054),(.012,.050)],20,np.column_stack([x,y,d])),OR)]
    for q in np.arange(8)*PI_/4: u=x*np.cos(q)+y*np.sin(q);w=-x*np.sin(q)+y*np.cos(q);b=fn(1.63);G_.append((np.array([b+u*.052-w*.020,b+u*.052+w*.020,b+u*.078-d*.042,b+u*.060-d*.012]),[(0,1,3),(1,2,3),(2,0,3),(1,0,2)],o_));G_.append((*elip(b+u*.080-d*.045,.0065,5,7),OR))
    fijo(G_,{'lowerarm01.'+s:1},'vueltaG','tela')
CG=[C1,BL,C2,BL]
gorguera(.064,.138,1.205,14,.020,BL,OR,cae=.004)
G_=[];pj_=lambda q,o:(lambda r:np.asarray(r[0])+nor(np.asarray(r[1]))*o)(sobre_prenda(J,np.asarray(q)))
for i in range(12):
    a=(i+.5)/12*2*PI_;d=np.array([np.sin(a),-np.cos(a),0]);w=np.array([np.cos(a),np.sin(a),0]);c=np.array([0,yn,Z(1.12)]);si=np.abs(np.sin(a));q0=c+d*.074;q1=c+d*np.array([.205,.17,0])+[0,0,-.085+.055*si**2];qm=(q0+q1)/2+[0,0,.02];A5=np.array([pj_(q0-w*.020,.010),pj_(q0+w*.020,.010),pj_(qm+w*.044,.014),pj_(q1,.016),pj_(qm-w*.044,.014)]);n_=nor(np.asarray(sobre_prenda(J,qm)[1]));V_=np.concatenate([A5,[pj_(qm,.024)]]);F_=[(0,1,5),(1,2,5),(2,3,5),(3,4,5),(4,0,5)];F_=F_ if (normales(V_,F_)[5]@n_)>0 else [f[::-1] for f in F_];G_.append((np.concatenate([V_,V_-n_*.012]),F_+[tuple(k+6 for k in f[::-1]) for f in F_],C1 if i%2 else C2));G_.append((*tubo(A5[[0,4,3,2,1]],.0036,up=tuple(n_),m=5)[:2],OR));G_+=casca(A5[3]+n_*.004+[0,0,-.012],.0130)
fijo(G_,{'spine01':.85,'spine02':.15},'picosC','tela')
# ---- bandolera de petardos y mochila de cohetes con mechas encendidas
def petar(p,d,l,r,c1,c2):
    R=alinea([0,0,1],nor(d));p=np.asarray(p,float);u=lambda z,x=0:p+R@np.array([x,0,z]);return [(*torno(p,[(0,r*.9),(.003,r),(l*.30,r)],10,R),c1),(*torno(u(l*.30),[(0,r*1.04),(l*.18,r*1.04)],10,R),OR),(*torno(u(l*.48),[(0,r),(l*.49,r),(l*.52,r*.8)],10,R),c2),(*tubo([u(l),u(l+r*.8,r*.3),u(l+r*1.6,-r*.2)],r*.16,m=5)[:2],B2)]
BA=[frente(1.02,sA*.110,.05),frente(.80,sA*.070,.05),frente(.55,sA*.005,.05),frente(.32,-sA*.060,.05),frente(.16,-sA*.115,.05),espalda(.20,-sA*.10,.05),espalda(.45,-sA*.03,.05),espalda(.75,sA*.05,.05),espalda(1.0,sA*.10,.05)]
correa((J,),BA,.0070,NE,alto=.020,alza=.007,nom='bandol',n=60);BP=spl(np.array(BA[:5]),16)
for i in range(2,14):
    p,n_,_=sobre_prenda(J,BP[i]);t_=nor(BP[i+1]-BP[i-1]);n_=nor(n_);u=nor(np.cross(n_,t_));u=u if u[2]>0 else -u;p=np.asarray(p)+n_*.021;cose(J,petar(p-u*.028,u,.050,.0088,[C1,C2,OR][i%3],[BL,L1,NE][i%3]),nom='petard',mat='plas')
def cohete(b,d,l,r,c1,c2,gi=0):
    R=alinea([0,0,1],nor(d))@giro(0,0,gi);b=np.asarray(b,float);u=lambda x,y,z:b+R@np.array([x,y,z]);L=[(*tubo([u(0,r*1.1,-l*1.0),u(0,r*1.1,l*.9)],.0042,m=6)[:2],'#c89858'),(*torno(b,[(0,r*.85),(.004,r),(l*.20,r)],16,R),c1),(*torno(u(0,0,l*.20),[(0,r*1.05),(l*.09,r*1.05)],16,R),OR),(*torno(u(0,0,l*.29),[(0,r),(l*.42,r)],16,R),c2),(*torno(u(0,0,l*.71),[(0,r*1.05),(l*.09,r*1.05)],16,R),OR),(*torno(u(0,0,l*.80),[(0,r*1.28),(l*.05,r*1.22),(l*.24,r*.60),(l*.40,0)],16,R),c1)]
    for q in(0,2*PI_/3,4*PI_/3): e=np.array([np.cos(q),np.sin(q),0]);w=np.array([-e[1],e[0],0])*.002;V_=np.array([e*r*.9+[0,0,l*.20]+w,e*r*2.1+[0,0,-l*.08]+w,e*r*1.9+[0,0,-l*.16]+w,e*r*.9+[0,0,.0]+w]);V_=np.concatenate([V_,V_-2*w]);L.append((b+V_@R.T,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)],OR))
    v,f=placa(np.zeros(3),estrella(r*.62,.45),.003);L.append((u(0,-r-.001,l*.50)+v@R.T,f,BL));L.append((*tubo([u(0,0,0),u(r*.3,0,-l*.09),u(-r*.4,0,-l*.17)],.0028,m=5)[:2],B2));return L,u(-r*.4,0,-l*.19)
e=espalda(.52,0,.055);CJ=[(*torno(e+[0,.040,-.110],[(0,.0),(.002,.058),(.010,.064),(.150,.072),(.156,.076),(.166,.076),(.170,.070),(.168,.060),(.10,.055)],20),NE)]+[(*torno(e+[0,.040,-.110+z],[(-.007,.0665+.05*z),(0,.071+.05*z),(.007,.0675+.05*z)],20,cap=False),OR) for z in(.030,.120)];v,f=placa(np.zeros(3),estrella(.034,.46),.006);CJ.append((v*[1,-1,1]+e+[0,.113,-.034],[q[::-1] for q in f],C1));LZ=[];CH_=[]
for i,(x,y,dx,dy,l,c1,c2) in enumerate(((-.034,.052,-.36,.16,.22,C1,BL),(.034,.052,.36,.16,.22,C2,BL),(.0,.030,.02,.02,.27,OR,C1),(-.012,.072,-.12,.34,.19,C2,OR),(.020,.074,.16,.36,.18,C1,OR))): L_,pm=cohete(e+[x,y,.075],[dx,dy,1.],l,.0235,c1,c2,i*40);LZ+=L_
fijo(CJ,{'spine01':.5,'spine02':.5},'carcaj','plas');fijo(LZ,{'spine01':.5,'spine02':.5},'cohetes','brillo')
# ---- el: bombachos a gajos; ella: tutu de tres capas de tul; medias a rayas y botines de punta enroscada con cascabel
if A_:
    pant(NE,z1=.10,t1=.42,off=.007,sim=None,arr=0,dec=.6,sub=0,nom='short')
    for i,(l_,vu,c_) in enumerate(((.200,.130,BL),(.170,.150,C2),(.135,.160,C1))): falda(.09-.01*i,l_,vu,lambda t,a,v,c_=c_:np.where((t>.90)[:,None],hx(OR),np.where((np.cos(a*24)>.2)[:,None],hx(c_),mix(np.tile(hx(c_),(len(v),1)),hx(NE)[None]*np.ones((len(v),1)),np.full(len(v),.16)))),off=.016+.004*i,nc=10,seg=1,n=f'tu{i}_',filas=6,forro=c_ if i==0 else None,nt=24,tabla=.016)
else:
    PB=pant(C1,z1=.14,t1=.98,off=.014,ancho=(.60,.42,.044),sim=dict(frames=12,sobra=.05,rig=9,grav=.5),dec=.50,sub=1,nom='bombacho',col2=C2,bajo=(OR,.0095,.020,'metal'),zonas=[(lambda Q,c:np.where(pz(c)>.02,.0085-np.abs(((np.degrees(np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.105))/60)%1)-.5)*.09,-1),OR)])
for s in 'LR':
    c_=(C2 if (s=='L') else C1) if not A_ else (C1 if s=='L' else C2)
    funda2('p',.96 if not A_ else .10,1.93,.006,BL,lados=s,nom='mediaB',suav=2,sub=1,dec=.6,zonas=[(lambda Q,c:.0125-np.abs((Q[:,2]/.050)%1-.5)*.050,c_)])
    if A_:
        aro('p',.62,.012,.009,C1 if s=='R' else C2,lados=s,alto=.018);p=rama(s,'p')(.62)+[(.02 if s=='L' else -.02),-.098,0];fijo([(*elip(p+[q*.020,0,.004],(.019,.009,.014),7,10,giro(0,q*-18)),C1 if s=='R' else C2) for q in(1,-1)]+casca(p+[0,-.012,-.004],.011),{'upperleg01.'+s:1},'lazoL','tela')
calza(NE,OR,punta=None,talon=C1,vira=OR,cordon=BL,lengua=C2,cana=.070,alto=.018,ancho=1.02,mat='brillo',ojal=OR,n=1000,puntera=.028,afila=.9,taco=.012)
for s in 'LR':
    q=P[cuer][wf[s][cuer]>.5];xc=q[:,0].mean()+(.004 if s=='L' else -.004);y=q[:,1].min()-.040;z=q[:,2].min();L=[[xc,y+.030,z+.022],[xc,y-.010,z+.020],[xc,y-.046,z+.034],[xc,y-.064,z+.066],[xc,y-.052,z+.094],[xc,y-.028,z+.098],[xc,y-.018,z+.082]];cc=C1 if s=='L' else C2;v,f,t,a=tubo(spl(np.array(L),17),lambda t,q:np.interp(t,[0,.2,.6,1],[.031,.027,.016,.006]),up=(1,0,0),m=10);col=np.tile(hx(NE),(len(v),1));col[t>.34]=hx(cc);fijo([(v,f,col)]+casca([xc,y-.016,z+.066],.0135)+[(*torno(spl(np.array(L),17)[6],[(-.004,.0225),(0,.0245),(.004,.0225)],12,alinea([0,0,1],nor(np.array(L[3])-L[1])),cap=False),OR)],{'foot.'+s:1},'puntaE','brillo')
X['unas']=None
def mk(k,po,**q):
    x=.200*sA;rm=lambda x,u,w,h,c:po([(x,u+h),(x+w,u),(x,u-h),(x-w,u)],c,.98)
    if k: return [rm(-x*.98,.235,.018,.022,C2)]
    return [rm(x,.505,.022,.040,C1),rm(x,.292,.024,.062,C1),rm(-x,.285,.012,.020,C2),rm(-x+.05*sA,.262,.010,.016,C1)]
termina()
caraw(ojo=('#7a1c3a','#f05a7a','#ffd8dc') if A_ else ('#1a4a9a','#3a9af0','#d8f4ff'),ceja='#2c3a9a' if A_ else '#a8501c',cg=.022,ct=.10,ca=.03,labio='#e0384a' if A_ else '#c85850',labio2='#ff8a90',parpado='#8ab0ff' if A_ else None,rubor=.42,bs='sonrisa',pest=1.5 if A_ else .9,bw=.118,eh=.090,pecas=0 if A_ else 2,marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'gemelos')
