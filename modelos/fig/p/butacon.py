cuerpo('butacon',g='m',mus=.8,peso=.95,pier=-.35,hom=.65,cint=-.8,H=.310,piel='#e97e5e',piel2='#b8503c',mano=.95)
VE,V2,V3,V4,CO,C2,C3,OR,ON,O3,MA,M2,M3,CR,CC,NE,AZ,RO='#1f6a54','#134236','#3a9474','#0d2e28','#ec7a5e','#b84c3c','#ffb092','#f0b83e','#a4741c','#ffe49a','#7a4626','#4c2a18','#a86a3a','#fbf2de','#d6c6a8','#1c1420','#3e84c8','#cc3440'
H_=HC/.30;E0=lambda *a:np.array(a,float)*H_;esfera_cab(.36);yn=bon('neck01')[1];Rf=giro(90)
def tart(x,z,c1=VE,c2=V2,c3=OR,c4=CO,p=.074):
    a=(x/p)%1;b=(z/p)%1;m1=a<.42;m2=b<.42;c=np.tile(hx(c1),(len(x),1));c[m1^m2]=hx(c2);c[m1&m2]=hx(V4);c[(np.abs(a-.72)<.055)|(np.abs(b-.72)<.055)]=hx(c3);c[(np.abs(a-.21)<.04)|(np.abs(b-.21)<.04)]=hx(c4);return c
def coj(c,s,R=None,p=.42,n=15,m=30,pat=None,vivo=OR,eje=1,gv=.0085,cap=0,bot=OR,ncap=(3,3)):
    """cojin mullido: superelipsoide con vivo cosido; cap: profundidad del capitone en la cara -y"""
    c=np.asarray(c,float);s=np.asarray(s,float);R=np.eye(3) if R is None else R;sg=lambda t,q:np.sign(t)*np.abs(t)**q
    if cap: n,m=26,56
    A=np.linspace(-PI_/2,PI_/2,n);B_=np.linspace(-PI_,PI_,m,endpoint=False);G=np.array([[sg(np.cos(a),p)*sg(np.cos(b),p),sg(np.cos(a),p)*sg(np.sin(b),p),sg(np.sin(a),p)] for a in A for b in B_]);
    if cap:
        # malla regular en la cara delantera
        k=44;U=np.linspace(-1,1,k);X_,Z_=np.meshgrid(U,U);sh=lambda t:np.clip(1-np.abs(t)**5,0,1)**.35;Yf=-(sh(X_)*sh(Z_));bx,bz_=ncap;u=(X_*bx/1.0);w=(Z_*bz_/1.0);d1=np.abs(((u+w)/2+.5)%1-.5)*2;d2=np.abs(((u-w)/2+.5)%1-.5)*2;h=np.minimum(d1,d2)**.55;Yf=Yf-cap*h*(np.abs(Yf)>.3);F1=np.stack([X_,Yf,Z_],-1).reshape(-1,3)*s;f1=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(k-1) for j in range(k-1)]
    V_=G*s;f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)];L=[];col=pat(V_) if callable(pat) else np.tile(hx(pat or VE),(len(V_),1))
    if cap: f=[q for q in f if G[list(q),1].mean()>-.55]
    L.append((c+V_@R.T,f,col))
    if cap:
        cc=pat(F1) if callable(pat) else np.tile(hx(pat),(len(F1),1));cc=mix(cc,cc*.62,(h.reshape(-1)<.40)*1.);L.append((c+F1@R.T,f1,cc))
        for i in range(-bx,bx+1):
            for j in range(-bz_,bz_+1):
                if (i+j)%2==(bx+bz_)%2*0 and abs(i)<bx and abs(j)<bz_: q=np.array([i/bx,-1.0*(sh(i/bx)*sh(j/bz_))-.05,j/bz_])*s;L.append((*elip(c+R@q,(.0125,.0085,.0125),6,10,R),bot))
    if vivo:
        t=np.linspace(-PI_,PI_,49);e=np.stack([sg(np.cos(t),p)*s[0],0*t,sg(np.sin(t),p)*s[2]],1) if eje==1 else np.stack([sg(np.cos(t),p)*s[0],sg(np.sin(t),p)*s[1],0*t],1) if eje==2 else np.stack([0*t,sg(np.cos(t),p)*s[1],sg(np.sin(t),p)*s[2]],1);L.append((*tubo(c+e@R.T*1.0,gv,up=lambda q:(q-c),m=6,cap=False)[:2],vivo))
    return L
def madera(L,r,c1=MA,m=9,vet=1): v,f,t,a=tubo(L,r,m=m);return (v,f,np.where((np.sin(t*40+np.sin(a*2)*2)>.5)[:,None],hx(M3),hx(c1)))
# ---- cabeza: cojin coral con cara, bigotazo de fleco dorado, cejas y tapete de ganchillo
pc=lambda v:mix(np.tile(hx(CO),(len(v),1)),hx(C3)[None],.8*((np.abs((v[:,0]/.046)%1-.5)<.07)))
c0=E0(0,.004,.150)
for L,nm,hh in((coj(c0,E0(.132,.104,.128),p=.50,n=22,m=44,pat=pc),'cojinC',None),): cab(L,nm,'tela')
for s in(1,-1):
    ojo3(E0(s*.050,-.090,.176),.0320*H_,(s*.22,-1,-.02),'#fffaf0','#2a9a78','#9af0cc',tam=.74,parp=C2,parp2=CO,ceja=5,lad=s,sube=.22,baja=.62)
    gordo([E0(s*.020,-.124,.220),E0(s*.050,-.130,.236),E0(s*.086,-.108,.226)],.020,.013,col=OR,pt=ON,n=9,punta=.35,ref=E0(0,0,.2))
    for j,(x,z,l_) in enumerate(((.012,.112,.040),(.030,.116,.046),(.050,.114,.046),(.070,.108,.040),(.088,.098,.030))): cab([(*tubo([E0(s*x,-.118+.10*x*.3,z),E0(s*(x+.006),-.134+.02*x,z-.010),E0(s*(x+.014+.03*x),-.126+.10*x,z-l_)],lambda t,q:.0098*(1-.55*t)*(1+.14*np.sin(t*26)),m=7)[:2],OR if j%2 else O3)],'flecoBg','pelo')
    gordo([E0(s*.004,-.122,.122),E0(s*.050,-.136,.128),E0(s*.096,-.112,.116),E0(s*.128,-.080,.134)],.019,.016,col=O3,pt=OR,n=12,punta=.22,ref=E0(0,0,.12));cab([(*elip(E0(s*.092,-.092,.128),E0(.017,.008,.013),7,11),C3)],'coloreteB','piel')
gestos(man=E0(0,-.040,.090),par=E0(0,-.088,.176));cab([(*elip(E0(0,-.124,.142),E0(.022,.019,.018),9,14),VE),(*elip(E0(-.006,-.140,.149),E0(.005,.003,.004),5,7),'#c8ffe4'),(*elip(E0(0,-.100,.072),E0(.034,.010,.014),8,14),NE)],'narizB','brillo');v,f=elip(E0(0,-.098,.064),E0(.032,.012,.012),8,14);en_cabeza(v,tri_(f),C2,'labioB','piel','man');v,f=elip(E0(0,-.103,.069),E0(.018,.008,.006),6,10);en_cabeza(v,tri_(f),'#ff9aa0','lenguaB','piel','man')
# tapete de ganchillo en picos sobre la coronilla, con cochecito de lata y taza
tn=72;aa=np.linspace(0,2*PI_,tn,endpoint=False);tap=lambda k,h:np.array([[np.sign(np.sin(a))*np.abs(np.sin(a))**.62*.126*k*H_,.004*H_-np.sign(np.cos(a))*np.abs(np.cos(a))**.62*.100*k*H_,h] for a in aa]);zt=.281*H_;R_=[tap(.35,zt),tap(.72,zt-.002),tap(.98,zt-.014*H_)];b3=tap(1.075,zt-.040*H_);b3[:,2]-=.010*np.abs(np.sin(aa*9))*H_;R_.append(b3);V_=np.concatenate(R_+[[[0,.004*H_,zt+.001]]]);F_=[(i*tn+j,i*tn+(j+1)%tn,(i+1)*tn+(j+1)%tn,(i+1)*tn+j) for i in range(3) for j in range(tn)]+[(3*0+j,(j+1)%tn,4*tn) for j in range(tn)];n0=normales(V_,F_);F_=F_ if n0[4*tn,2]>0 else [q[::-1] for q in F_];n0=normales(V_,F_);cc=np.tile(hx(CR),(len(V_),1));cc[tn:2*tn][np.arange(tn)%4<1]=hx(CC);cc[2*tn:3*tn][np.arange(tn)%4==2]=hx(CC);cab([(V_+n0*.004,F_,cc)]+[(*tubo(np.concatenate([b3,b3[:1]]),.0042,up=(0,0,1),m=5,cap=False)[:2],CR)]+[(*elip(b3[i],.0068,5,7),CR) for i in range(4,tn,8)],'tapete','tela')
c=E0(.040,-.020,.300);Rk=giro(0,0,24);w=lambda x,y,z:c+Rk@np.array([x,y,z]);cab([(*caja(w(0,0,.004),(.034,.018,.0095),Rk,.3),AZ),(*caja(w(.004,0,.018),(.019,.0155,.0095),Rk,.4),AZ),(*caja(w(.004,0,.018),(.0195,.0120,.0065),Rk,.2),'#cfeeff'),(*caja(w(-.034,0,.004),(.003,.014,.005),Rk,.2),O3)]+[(*torno(w(sx*.020,sy*.018,-.004),[(-.0045,.0085),(.0045,.0085),(.0055,.004)],12,Rk@giro(90)),NE) for sx in(1,-1) for sy in(1,-1)],'cocheB','brillo')
# ---- respaldo orejero: alto, acolchado, con remate de madera tallada y tachuelas
B0=np.array([0,cw0+.150,Z(1.22)]);L=coj(B0,[.225,.070,.345],giro(-7),p=.40,pat=lambda v:tart(v[:,0],v[:,2]),n=22,m=46,gv=.011);fijo(L,'spine01','respaldo','tela')
L=coj(B0+[0,-.040,.085],[.185,.060,.235],giro(-7),p=.38,pat=lambda v:np.tile(hx(V3),(len(v),1)),vivo=None,cap=.30,ncap=(4,5));fijo(L,'spine01','respaldoF','tela')
for s in(1,-1):
    fijo(coj([s*.222,cw0+.055,Z(1.30)],[.046,.115,.235],giro(-7,0,s*-16),p=.48,pat=lambda v:tart(v[:,1],v[:,2]),eje=0,n=17,m=34,gv=.010),'spine01','oreja','tela')
    fijo([(*elip(np.array([s*.232,cw0+.055,Z(1.30)])+giro(-7,0,s*-16)@np.array([s*.046*0-.0,-.118*np.cos(q)*1.0,.236*np.sin(q)]),.0085,5,8),OR) for q in np.linspace(-1.2,1.2,11)],'spine01','tachO','metal')
zt=B0[2]+.335;yt=B0[1]+.040;MT=[madera(spl([[-.225,yt,zt-.10],[-.215,yt,zt+.005],[-.130,yt,zt+.030],[-.060,yt,zt+.095],[0,yt,zt+.112],[.060,yt,zt+.095],[.130,yt,zt+.030],[.215,yt,zt+.005],[.225,yt,zt-.10]],44),lambda t,q:.024+.006*np.sin(PI_*t))]
for s in(1,-1): MT.append(madera([[s*(.085+np.cos(a)*r),yt-.012,zt+.060+np.sin(a)*r*.9] for a,r in zip(np.linspace(-1.2,7.0,26),np.linspace(.050,.008,26))],.0125,M3,8));MT.append((*elip([s*.225,yt,zt-.005],(.030,.030,.034),9,14),MA));MT.append((*elip([s*.225,yt,zt+.036],(.014,.014,.018),7,10),OR))
MT+=[(*elip([0,yt-.016,zt+.118],(.036,.024,.040),10,15),MA),(*elip([0,yt-.030,zt+.120],(.021,.016,.024),9,13),RO)]+[pluma1([0,yt-.022,zt+.086],[s*np.sin(a),-.05,np.cos(a)],[0,-1,0],.105-.012*i,.017,OR if i%2 else O3,pt=ON,curva=-.10,m=6) for s in(1,-1) for i,a in enumerate((.35,.85,1.35))];fijo(MT,'spine01','remate','plas')
for i in range(17): t=(i-8)/8;p=B0+giro(-7)@np.array([.232*np.sign(t)*min(1,abs(t)*1.3),.052,.350*(1-abs(t)**6)*.99-.25*max(0,abs(t)-.76)*3]);
# ---- panza capitone, cojin de asiento, faldon con flecos y borlas; reposacabezas de cuello
P0_=[0,cw0-.028,Z(.50)];fijo(coj(P0_,[.212,.150,.255],giro(3),p=.60,pat=lambda v:tart(v[:,0]+.02,v[:,2],p=.105),vivo=None,cap=.16,ncap=(4,4),n=26,m=56),{'spine03':.6,'spine02':.4},'panza','tela')
pzo=np.array([0,cw0-.205,Z(.48)]);fijo([(*torno(pzo,[(-.020,.098),(.0,.108),(.018,.094),(.026,.060),(.020,.012)],30,giro(86)),CO),(*torno(pzo,[(-.014,.106),(.0,.1165),(.012,.106)],30,giro(86),cap=False),OR),(*elip(pzo+[0,-.024,0],(.018,.013,.018),8,12),OR)]+[(*tubo([pzo+[np.sin(a)*.020,-.022,np.cos(a)*.020],pzo+[np.sin(a)*.062,-.030,np.cos(a)*.062],pzo+[np.sin(a)*.094,-.016,np.cos(a)*.094]],.0040,m=5)[:2],C2) for a in np.arange(12)*PI_/6],{'spine03':.6,'spine02':.4},'rosetonB','tela')
R=giro(0,-18);q=pzo+[-.128,.012,-.075];fijo([(*caja(q,(.040,.010,.042),R,.2),AZ)]+[(*tubo([q+R@np.array([x,-.012,z]),q+R@np.array([x*1.22,-.010,z*1.22])],.0036,m=4)[:2],CR) for x,z in((-.036,.02),(-.036,-.02),(.036,.02),(.036,-.02),(.02,.038),(-.02,.038),(.02,-.038),(-.02,-.038))],{'spine03':.6,'spine02':.4},'parcheB','tela')
fijo(coj([0,cw0-.010,Z(.05)],[.222,.170,.062],p=.45,pat=lambda v:np.tile(hx(CO),(len(v),1)),eje=2,n=15,m=40,gv=.012),'spine05','asiento','tela')
e_=lambda a,z:np.array([np.sin(a)*.214,cw0-.010-np.cos(a)*.164,z]);FL=[(*tubo([e_(a,Z(-.075)) for a in np.linspace(0,2*PI_,49)],.0125,up=(0,0,1),m=7,cap=False)[:2],OR)]
for i in range(44): a=i/44*2*PI_;p=e_(a,Z(-.075));FL.append((*tubo([p,p+[np.sin(a)*.008,-np.cos(a)*.008,-.040],p+[np.sin(a)*.006,-np.cos(a)*.006,-.072-.006*(i%2)]],lambda t,q:.0098*(1-.35*t),m=5)[:2],[O3,OR,ON][i%3]))
fijo(FL,'spine05','flecosB','pelo')
for s in(1,-1):
    b=e_(s*.80,Z(-.02));k=f'bl{s}';cadena(k,'pelvis',np.array([b,b+[0,-.004,-.06],b+[0,-.004,-.15]]),r=.025,g=6,k=9,kf=.6,d=.87,c=64);v,f,c=une([(*tubo([b,b+[0,-.004,-.055]],.0055,m=6)[:2],OR),(*elip(b+[0,-.004,-.066],(.018,.018,.016),8,12),CO),(*torno(b+[0,-.004,-.084],[(-.006,.0165),(.006,.0165)],12),OR)]+[(*tubo([b+[np.cos(a)*.010,-.004+np.sin(a)*.010,-.086],b+[np.cos(a)*.020,-.004+np.sin(a)*.020,-.150]],.0062,m=5)[:2],CO if i%2 else C2) for i,a in enumerate(np.arange(9)*2*PI_/9)]);mete('borlaB',v,f,c,'tela',None,wc=reparte(k,v))
fijo(coj([0,yn-.016,Z(1.07)],[.158,.126,.056],p=.55,pat=lambda v:np.tile(hx(CR),(len(v),1)),eje=2,n=13,m=32,gv=.010),'spine01','cojinN','tela')
# ---- brazos: hombro-rollo, manga acolchada, reposabrazos con voluta tallada; manos de peluche
for s in 'LR':
    q=1 if s=='L' else -1;fn=rama(s,'b');hu={'upperarm01.'+s:.8,'spine01':.2};fijo(coj(fn(.10)+[q*.018,0,.010],[.112,.108,.098],giro(0,q*20),p=.62,pat=lambda v:tart(v[:,0],v[:,2]),vivo=OR,eje=0,n=17,m=34),hu,'hombroB','tela')
    d=nor(fn(.98)-fn(.4));R=alinea([0,0,1],d);l=np.linalg.norm(fn(1)-fn(0));fijo(coj((fn(.42)+fn(1.0))/2,[.074,.074,l*.32],R,p=.62,pat=lambda v:np.tile(hx(V3),(len(v),1)),vivo=None,n=13,m=26)+[(*torno(fn(.46)+d*0,[(-.010,.074),(0,.082),(.010,.074)],22,R,cap=False),OR)],{'upperarm01.'+s:1},'mangaB','tela')
    d=nor(fn(1.8)-fn(1.1));R=alinea([0,0,1],d);l=np.linalg.norm(fn(2)-fn(1));fijo(coj((fn(1.06)+fn(1.66))/2,[.092,.092,l*.36],R,p=.52,pat=lambda v:tart(v[:,0]+v[:,1],v[:,2]),vivo=None,n=17,m=32)+[(*torno(fn(1.70),[(-.018,.078),(-.010,.088),(.010,.088),(.018,.078)],24,R),OR),(*torno(fn(1.04),[(-.010,.076),(0,.084),(.010,.076)],22,R,cap=False),OR)],{'lowerarm01.'+s:1},'antebB','tela')
    y=np.array([0,1.,0]);o=nor(np.array([q,-.25,0])-d*(np.array([q,-.25,0])@d));c=fn(1.42)+o*.092;Ro=alinea([0,0,1],o);VO=[(*torno(c,[(-.020,.058),(.010,.062),(.020,.054),(.021,0)],26,Ro),MA)];sp_=[(np.cos(a)*r,np.sin(a)*r) for a,r in zip(np.linspace(0,4.4*PI_,44),np.linspace(.049,.006,44))];VO.append(madera([c+Ro@np.array([x,y_,.023]) for x,y_ in sp_],.0072,M3,7));VO.append((*elip(c+Ro@np.array([0,0,.026]),(.011,.011,.008),7,10,Ro),OR));VO+=[(*elip(c+Ro@np.array([np.cos(a)*.060,np.sin(a)*.060,.004]),.0072,5,7),OR) for a in np.arange(10)*PI_/5];fijo(VO,{'lowerarm01.'+s:1},'volutaB','plas')
funda2('b',1.72,9,.010,CO,nom='manoB',suav=3,sub=1,dec=.3,mat='tela',alto_=(OR,.010,.016))
fn=rama('L','b');d=nor(fn(1.8)-fn(1.1));c=np.array([.205,cw0-.120,Z(.10)]);R=giro(12,0,24);fijo([(*caja(c,(.021,.012,.056),R,.3),NE)]+[(*elip(c+R@np.array([(i%3-1)*.0115,-.012,.034-.019*(i//3)]),(.0046,.0036,.0046),5,7),[RO,CR,CR,AZ,OR,V3,CR,CR,CR,CR,CR,CR][i]) for i in range(12)],'spine05','mandoTV','plas')
# ---- piernas: faldon corto de tela, columna torneada de madera, garra de leon sobre rueda de laton
for s in 'LR':
    fn=rama(s,'p');d=nor(fn(.8)-fn(.1));R=alinea([0,0,1],d);l=np.linalg.norm(fn(1)-fn(0));fijo(coj((fn(.06)+fn(.80))/2,[.108,.110,l*.40],R,p=.58,pat=lambda v:tart(v[:,0],v[:,2]),vivo=None,n=16,m=32)+[(*torno(fn(.80),[(-.014,.084),(-.006,.094),(.006,.094),(.014,.084)],24,R,cap=False),OR)],{'upperleg01.'+s:1},'musloB','tela');fijo(coj(fn(1.0)+[0,-.020,0],[.062,.058,.056],giro(0,45),p=.6,pat=lambda v:np.tile(hx(CO),(len(v),1)),vivo=OR,eje=1,n=13,m=24,gv=.0075),{'lowerleg01.'+s:.6,'upperleg01.'+s:.4},'rodilB','tela')
    a0,a1=fn(1.08),fn(1.86);R=alinea([0,0,1],a1-a0);l=np.linalg.norm(a1-a0);pf=[(-.02,.030),(.02,.056),(.07,.060),(.10,.044),(.12,.054),(.15,.040),(.20,.040),(.30,.062),(.42,.072),(.54,.060),(.66,.040),(.74,.034),(.77,.050),(.81,.052),(.84,.036),(.92,.042),(1.0,.052)];v,f=torno(a0,[(z*l,r) for z,r in pf],22,R)[:2];h=((v-a0)@R)[:,2]/l;an=np.arctan2(((v-a0)@R)[:,1],((v-a0)@R)[:,0]);cc=np.where((np.sin(an*3+h*9)>.55)[:,None],hx(M3),hx(MA));cc[(h>.09)&(h<.135)|(h>.76)&(h<.82)]=hx(OR);fijo([(v,f,cc)]+[(*tubo([a0+R@np.array([np.cos(q_)*np.interp(z,[p_[0] for p_ in pf],[p_[1] for p_ in pf])*1.03,np.sin(q_)*np.interp(z,[p_[0] for p_ in pf],[p_[1] for p_ in pf])*1.03,z*l]) for z in np.linspace(.24,.62,7)],.0052,m=5)[:2],M2) for q_ in np.arange(8)*PI_/4],{'lowerleg01.'+s:1},'pataB','plas')
    pc_=P[cuer][wf[s][cuer]>.5];xc=pc_[:,0].mean();zf=pc_[:,2].min();ya=bon('foot.'+s)[1];g=Esc(.0060);g.elip([xc,ya-.020,zf+.066],[.058,.072,.040],MA,k=.02)
    for dx in(-.044,-.015,.015,.044): g.cap([[xc+dx*.7,ya-.050,zf+.080],[xc+dx,ya-.095,zf+.068],[xc+dx*1.05,ya-.118,zf+.040]],[.017,.019,.013],MA,k=.008)
    v,t=g.malla(1500);fijo([(v,[tuple(i) for i in t],g.colores(v))]+[(*tubo([[xc+dx,ya-.122,zf+.052],[xc+dx,ya-.140,zf+.040],[xc+dx,ya-.142,zf+.026]],lambda t,q:.0095*(1.02-t),m=6)[:2],OR) for dx in(-.046,-.0155,.0155,.046)]+[x for y_ in(-.075,.030) for x in((*torno([xc,ya+y_,zf+.018],[(-.016,.013),(-.014,.018),(.014,.018),(.016,.013)],16,giro(0,90)),OR),(*torno([xc,ya+y_,zf+.018],[(-.018,.008),(.018,.008)],10,giro(0,90)),NE),(*caja([xc,ya+y_,zf+.036],(.019,.008,.012),None,.3),ON))],{'foot.'+s:1},'garraB','plas');TAPA.append(('pie',s))
X['suela']=0;cuelloB(.085,CO,mat='tela',z_=.95);sincuerpo();X['unas']=None
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=CO)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'butacon')
