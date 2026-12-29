AR,A2,A3,A4,A5,OR,O2,O3,TU,T2,T3,AM,A_M,CE,NE,CR,RO='#d8a058','#f0c880','#a86a40','#7c4a30','#ffe49c','#e8b83a','#a8701c','#ffe08a','#2c8a90','#1c5c6c','#4ab8b8','#ffb03a','#fff0b0','#8af0e0','#1c1220','#fff0d0','#c8503a'
rg=np.random.default_rng(2);sim=lambda V:np.column_stack([np.abs(V[:,0]),V[:,1:]])
def est(V,N,C=None,s=0,fq=5.5,base=None):
    """arenisca: estratos ondulados, granos y grietas finas"""
    q=ruido3(V,1.6,s);u=(V[:,1]*fq*.8+.16*q+.10*np.sin(V[:,0]*5))%1;D=np.where((u<.09)[:,None],hx('#b87c48'),np.where((u<.22)[:,None],hx('#cc9450'),np.where((u>.80)[:,None],hx(A2),np.where(((u>.52)&(u<.60))[:,None],hx('#e8b46c'),hx(AR)))));D=np.where((np.abs(ruido3(V,3.4,s+6))<.012)[:,None],hx(A4),D)
    if C is not None and base is not None: sel=np.abs(C-hx(base)).sum(1)<.10;D=np.where(sel[:,None],D,C)
    return D
# ---- falda: remolino de arena con surcos en espiral, cintas de tela y ruinas que giran
def cono(pf,n,m,tw,am,s=0,cols=None):
    p=np.array(pf,float);t=np.linspace(0,1,n+1);y=np.interp(t,np.linspace(0,1,len(p)),p[:,0]);r=np.interp(t,np.linspace(0,1,len(p)),p[:,1]);V_=[];C_=[]
    for i in range(n+1):
        for j in range(m):
            a=j/m*2*PI_;f=np.sin(a*7+t[i]*tw);k=1+am*(np.sign(f)*abs(f)**.6)+.03*np.sin(a*3-t[i]*4);V_.append([np.sin(a)*r[i]*k,y[i]+.03*np.sin(a*5+i),np.cos(a)*r[i]*k]);u=(a*7+t[i]*tw)/(2*PI_)%1;C_.append(hx(A3) if u>.74 and u<.84 else hx('#c48a4a') if u>.60 and u<=.74 else hx(A5) if u>.18 and u<.30 else hx(A2) if u<.45 else hx(AR))
    F_=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n) for j in range(m)];V_=np.array(V_);C_=np.array(C_);n_=normales(V_,F_);F_=F_ if (n_[:,[0,2]]*V_[:,[0,2]]).sum()>0 else [q[::-1] for q in F_];return V_,F_,C_
pon('g0',[cono([(-.62,2.30),(-.46,1.80),(-.28,1.42),(-.02,1.05),(.24,.86)],26,112,5.5,.055)],'plas',.05,'faldaD',ao='fal',rad=.25,cerrado=False)
pon('g1',[cono([(.08,.95),(.26,.76),(.42,.63),(.56,.53)],18,84,3.4,.045)],'plas',.05,'faldaD1',ao='fal1',rad=.2,cerrado=False);G=[];T_=[]
for i in range(11):
    a=i/11*2*PI_;L=[[np.sin(a+k*.42)*r,y,np.cos(a+k*.42)*r] for k,(r,y) in enumerate(((2.05,-.52),(1.72,-.36),(1.42,-.16),(1.18,.03),(1.0,.18)))]
    if i%2: T_.append(tb(L,lambda t,q:.125*np.sin(PI_*np.clip(t*.9+.06,0,1))**.6*np.sqrt(1/(np.cos(q)**2+(np.sin(q)/.20)**2))+.004,lambda t,q,v:np.where((np.abs(np.cos(q))>.86)[:,None],hx(OR),np.where(((t*16)%1<.22)[:,None],hx(OR),hx(TU))),44,12,(0,1,0)))
    else: G.append(tb(L,lambda t,q:.115*np.sin(PI_*np.clip(t*.92+.05,0,1))**.7*(1+.12*np.sin(q*4+t*20))+.004,lambda t,q,v:np.where((np.sin(q*3+t*22)>.3)[:,None],hx(A5),hx(A2)),36,12,(0,1,0)))
pon('g0',G,'plas',.05,'cintaA',ao='cin');pon('g0',T_,'tela',None,'cintaT',ao='cin')
for i in range(6):
    a=i/6*2*PI_+.4;r=1.72;o=np.array([np.sin(a)*r,-.16+.05*(i%2),np.cos(a)*r]);R=giro(i*23-40,np.degrees(a),i*31-60)
    if i%3==0: G_=[to(o,[(-.24,.10),(-.22,.115),(-.18,.09),(.14,.082),(.17,.11),(.20,.125),(.25,.125)],AR,R@np.array([0,0,1.]),14)]+[tb([o+R@np.array([np.cos(b)*.088,np.sin(b)*.088,z]) for z in(-.16,.0,.12)],.012,A3,5,5) for b in np.arange(8)*PI_/4]
    elif i%3==1: G_=[(*caja(o,[.15,.11,.12],R,.18),AR)]+[(*caja(o+R@np.array([0,0,.115]),[.10,.07,.012],R,.2),A3)]+[pl([(0,.05),(.035,0),(0,-.05),(-.035,0)],.012,OR,o+R@np.array([0,0,.128]),R)]
    else: G_=[to(o,[(-.16,.05),(-.15,.09),(-.06,.125),(.04,.12),(.11,.06),(.14,.055),(.17,.085),(.18,.07)],RO,R@np.array([0,0,1.]),16),to(o,[(-.02,.128),(.02,.128)],OR,R@np.array([0,0,1.]),16)]
    pon('g0',G_,'plas',.1,'ruina',ao='rui')
# ---- torso esculpido: pectorales, serratos, abdomen, trapecio
e=Esc(.021);e.cap([[0,.56,-.05],[0,.82,-.03],[0,1.10,.0],[0,1.40,.0],[0,1.62,.0]],[.50,.55,.66,.78,.50],AR,k=.1,n=18,plano=((0,0,1),.74)).cap([[-.72,1.50,-.05],[0,1.66,-.04],[.72,1.50,-.05]],[.22,.27,.22],AR,k=.14,n=11)
for s in(1,-1):
    e.elip([s*.33,1.30,.40],[.38,.25,.22],AR,k=.045,R=giro(0,s*16,s*-9)).elip([s*.92,1.45,-.03],[.36,.33,.35],AR,k=.09)
    for i in range(3): e.elip([s*.155,1.02-i*.145,.43-.02*i],[.150,.080,.10],AR,k=.028)
    for i in range(3): e.cap([[s*.62,1.10-i*.13,.10],[s*.52,1.03-i*.13,.30],[s*.38,.98-i*.13,.39]],[.050,.056,.030],AR,k=.030,n=7)
    e.cap([[s*.08,1.60,.34],[s*.40,1.585,.32],[s*.72,1.60,.18]],[.045,.05,.04],AR,k=.05)
V,F_,C,N=sdf(e,6800,None);pon(COL,(V,F_,est(V,N,s=1)),'plas',.12,'torsoD',ao='tor',rad=.25)
# ---- armadura de oro: gola en abanico de tres filas, hombreras de concha, cinturon y faldellin
G=[];T_=[];K_=[]
gz=lambda a,r:np.array([np.sin(a)*r,1.70-.62*(r-.40)-.10*(1-np.cos(a))*(r-.3),np.cos(a)*r*.80+.04+.16*(r-.4)])
for k,(r0,r1,kk) in enumerate(((.40,.52,TU),(.53,.66,OR),(.67,.80,TU))):
    n=26+6*k
    for i in range(n):
        a=(i+.5)/n*2*PI_;w_=PI_/n*.86;v=[];
        for r,ww in((r0,w_*.95),(r1-.03,w_),(r1,w_*.45)): v+=[gz(a-ww,r)+[0,.035,.0],gz(a+ww,r)+[0,.035,.0]]
        v=np.array(v);nn=nor(np.cross(v[2]-v[0],v[1]-v[0]));nn=nn if nn[1]>0 else -nn;vv=np.concatenate([v+nn*.022,v-nn*.03]);(G if kk==OR else T_).append((vv,[(0,1,3,2),(2,3,5,4),(6,8,9,7),(8,10,11,9),(0,2,8,6),(2,4,10,8),(1,7,9,3),(3,9,11,5),(4,5,11,10),(0,6,7,1)],np.array([hx(O3 if kk==OR else T3)]*2+[hx(kk)]*4+[hx(T2)]*6)))
for r in(.40,.525,.665,.81): G.append(tb([gz(a,r)+[0,.05,.0] for a in np.linspace(0,2*PI_,61)],.019,OR,61,7,(0,1,0),False))
G+=[el(gz(a,.835)+[0,.035,.01],[.032,.048,.026],AM if i%2 else CE,None,7,9) for i,a in enumerate(np.linspace(-1.35,1.35,15))]
for s in(1,-1):
    R=giro(0,0,s*-16);o=np.array([s*.98,1.50,-.03])
    for j,(y,r,h) in enumerate(((.30,.24,.10),(.20,.40,.12),(.07,.505,.14))):
        v,f=torno(o+R@np.array([0,y,0]),[(-h,r+.02),(-h+.02,r+.035),(-.01,r*.90),(.05,r*.55),(.065,r*.30)],36,alinea([0,0,1],R@np.array([0,1.,0])));v=np.asarray(v,float);b=np.arctan2(v[:,0]-o[0],v[:,2]-o[2]);u=(b*16/(2*PI_))%1;yy=(v-o)@(R@np.array([0,1.,0]))-y;C=np.where((yy<-h+.03)[:,None],hx(OR),np.where((u<.16)[:,None],hx(OR),hx(TU if j%2==0 else T3)));T_.append((v,f,C))
    G+=[to(o+R@np.array([0,.36,0]),[(-.03,.13),(.0,.15),(.04,.11),(.06,.06)],OR,R@np.array([0,1.,0]),18)];K_.append(el(o+R@np.array([0,.44,0]),[.085,.100,.085],AM,None,10,14))
    G+=[pua(o+R@np.array([np.sin(b)*.40,.10,np.cos(b)*.40]),o+R@np.array([np.sin(b)*.66,.20,np.cos(b)*.66]),.042,OR,(0,.05,0),k2=O3) for b in np.linspace(-1.5,1.5,5)*s+s*PI_/2]
G+=[to([0,.70,0],[(-.10,.60),(-.09,.655),(-.05,.645),(.05,.645),(.09,.655),(.10,.60)],OR,(0,1,0),40)];G[-1]=(G[-1][0]*np.array([1,1,.84]),)+G[-1][1:]
for i in range(16): a=i/16*2*PI_;p=np.array([np.sin(a)*.652,.70,np.cos(a)*.548]);(K_ if i%2 else T_).append(el(p,[.040,.058,.030],AM if i%4==1 else CE,giro(0,np.degrees(a)),7,10) if i%2 else pl([(-.05,-.055),(.05,-.055),(0,.06)],.03,TU,p+[np.sin(a)*.004,0,np.cos(a)*.004],giro(0,np.degrees(a))))
for j,(x,l,w_) in enumerate(((0,.66,.15),(.26,.46,.10),(-.26,.46,.10),(.45,.36,.09),(-.45,.36,.09))):
    a=np.arcsin(x/.66);o=np.array([np.sin(a)*.66,.62,np.cos(a)*.58]);R=giro(-13,np.degrees(a));po=lambda k:[(-w_*.8*k,.03),(w_*.8*k,.03),(w_*k,-l*.80),(0,-l),(-w_*k,-l*.80)];G.append(pl(po(1.),.045,OR,o,R));T_.append(pl([(x_*.80,y_*.92-.01) for x_,y_ in po(1.)],.05,TU,o+R@np.array([0,0,.008]),R));G+=[bx(o+R@np.array([0,-l*(.18+.17*k),.034]),[w_*.74,.014,.010],OR,R,.2) for k in range(4)]
    if j==0: G+=[pl([(np.sin(b)*r_,np.cos(b)*r_*1.0) for b,r_ in [(c*PI_/8,.085 if c%2==0 else .055) for c in range(16)]],.03,OR,o+R@np.array([0,-.10,.040]),R)];K_.append(el(o+R@np.array([0,-.10,.058]),[.045,.045,.022],AM,None,7,12))
pon(COL,G,'metal',None,'oroD',ao='arm',rad=.12);pon(COL,T_,'brillo',.7,'turqD',ao='arm',rad=.12);pon(COL,K_,'luz',0,'gemasD')
# reloj de arena en el pecho: cristal, arena que cae y columnillas
o=np.array([0,1.10,.66]);pon(COL,[to(o+[0,s*.29,0],[(-.035,.19),(-.025,.225),(.0,.215),(.025,.225),(.035,.19)],OR,(0,1,0),24) for s in(1,-1)]+[tb([o+[np.sin(a)*.185,-.27,np.cos(a)*.185],o+[np.sin(a)*.200,0,np.cos(a)*.200],o+[np.sin(a)*.185,.27,np.cos(a)*.185]],lambda t,q:.020*(1+.35*np.sin(t*PI_*5)**2),OR,18,8) for a in(1.15,-1.15,2.5,-2.5)]+[pl([(-.12,0),(-.08,.055),(0,.085),(.08,.055),(.12,0)],.05,OR,o+[0,.32,0]),pl([(-.10,0),(-.06,-.05),(0,-.075),(.06,-.05),(.10,0)],.05,OR,o-[0,.32,0])],'metal',None,'relojO',ao='rel')
pon(COL,[to(o,[(-.26,.155),(-.20,.168),(-.10,.120),(-.03,.045),(0,.026),(.03,.045),(.10,.120),(.20,.168),(.26,.155)],lambda *a:None,(0,1,0),24)[:2]+(CE,)],'brillo',1.,'relojC',ao='rel2');pon(COL,[to(o,[(-.24,.158),(-.15,.150),(-.09,.05),(-.07,.006)],AM,(0,1,0),18),to(o,[(.05,.075),(.10,.128),(.15,.158),(.155,.02)],AM,(0,1,0),18),tb([o+[.0,-.10,.028],o+[0,.05,.028]],.012,A_M,4,6)],'luz',0,'relojA')
# ---- cuello
Lc=.44;wc=cuer_('c');v,f,t,a=tubo([[0,y,0] for y in np.linspace(0,Lc,12)],lambda t,q:.36-.05*np.sin(t*PI_),up=(0,0,1),m=22);pon(wc,(v,f,est(v,None,s=4,fq=9)),'plas',.1,'cuelD',L_=Lc,ao='cueD');pon(wc,[to([0,Lc*y,0],[(-.035,.335),(-.028,.36),(.028,.355),(.035,.33)],k,(0,1,0),26) for y,k in((.25,OR),(.45,TU),(.65,OR))],'metal',None,'collaD',L_=Lc,ao='cueD')
# ---- rostro noble tallado, delineado de turquesa, labios y nariz de esfinge
e=Esc(.0092);e.elip([0,.13,-.01],[.315,.345,.31],AR,k=.03).elip([0,-.05,.06],[.250,.21,.232],AR,k=.06).cap([[0,.17,.315],[0,.09,.360],[0,.005,.392]],[.042,.040,.052],AR,k=.028,n=8).elip([0,-.150,.215],[.115,.080,.085],AR,k=.05)
for s in(1,-1):
    e.elip([s*.050,-.010,.352],[.036,.030,.036],AR,k=.014);e.elip([s*.026,-.030,.376],[.014,.011,.020],NE,k=.004).resta();e.elip([s*.175,.010,.195],[.095,.070,.095],AR,k=.05).cap([[s*.045,.215,.312],[s*.145,.245,.290],[s*.250,.195,.200]],[.026,.032,.022],AR,k=.025);e.elip([s*.145,.115,.300],[.074,.054,.055],AR,k=.012).resta()
e.cap([[-.082,-.078,.268],[-.03,-.064,.306],[0,-.069,.311],[.03,-.064,.306],[.082,-.078,.268]],[.012,.021,.018,.021,.012],'#a8583c',k=.008,n=10);V,F_,C,N=sdf(e,6800,None,.006);q=ruido3(sim(V),3.2,5);ny=N[:,1]*.6+N[:,2]*.25;D=np.where((ny>.34)[:,None],hx('#ffe07a'),np.where((ny<-.22)[:,None],hx('#d08e2c'),hx('#f4bc40')));lb=np.abs(C-hx(AR)).sum(1)>.12;D[lb]=np.where((np.abs(C[lb]-hx(NE)).sum(1)<.3)[:,None],hx('#6a3a1c'),hx('#c0761c'))
pon('cab',(V,F_,D),'brillo',.7,'caraD',ao='cab',rad=.12)
def sup(x,y):
    d=np.hypot(V[:,0]-x,V[:,1]-y)+(V[:,2]<0)*9;i=np.argsort(d)[:5];return np.array([x,y,V[i,2].max()+.004])
KO=[]
for s in(1,-1):
    KO+=[tb([sup(s*x,y) for x,y in L],lambda t,q,r=r:r*(1.05-.55*t),NE,16,7) for L,r in(([(.075,.092),(.105,.058),(.150,.046),(.200,.062),(.245,.085),(.292,.080)],.0125)  ,([(.245,.090),(.290,.112),(.330,.118)],.0105))]+[tb([sup(s*x,y) for x,y in((.225,.150),(.262,.142),(.300,.125))],lambda t,q:.011*(1.05-t),NE,8,7)]
pon('cab',KO,'brillo',.5,'kohl',ao='kohl')
# nemes a franjas en relieve con caidas, diadema, cobra y cuernos con sol
def nemes():
    V_=[];C_=[];T=np.linspace(0,1,34);A=np.linspace(.70,2*PI_-.70,64);yy=np.array([-.52,-.36,-.12,.14,.32,.46,.55]);rr=np.array([.56,.575,.53,.470,.40,.27,.03])
    for t in T:
        y=yy[0]+(yy[-1]-yy[0])*t;r=np.interp(y,yy,rr);g=np.sin((y+.10*0)*56)
        for a in A: ab=.5+.5*np.cos(a);k=r*(1+.016*np.sign(g)*abs(g)**.5);V_.append([np.sin(a)*k*(1.02),y,np.cos(a)*k*(.92 if np.cos(a)<0 else .80)-.03]);C_.append(hx(OR) if g>0 else hx(TU))
    m=64;F=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(33) for j in range(63)];V_=np.array(V_);n_=normales(V_,F);F=F if (n_*(V_-[0,.05,0])).sum()>0 else [q[::-1] for q in F];M=len(V_);C_=np.array(C_);return np.concatenate([V_,V_-n_*0-(V_-[0,.05,-.03])*.07]),F+[tuple(x+M for x in q[::-1]) for q in F],np.concatenate([C_,np.tile(hx(T2),(M,1))])
pon('cab',[nemes()],'brillo',.6,'nemes',ao='nem',cerrado=False);G=[];T_=[];K_=[]
nf,nt_=52,22;V_=[];C_=[]
for i in range(nf+1):
    ph=-1.45+2.9*i/nf;k=1+.012*np.sign(np.sin(i*PI_/2.+.8))
    for j in range(nt_): th=-.55+(PI_+.75)*j/(nt_-1);V_.append([.425*k*np.sin(ph),.24+.335*k*np.cos(ph)*np.sin(th+.0),-.03+.392*k*np.cos(ph)*np.cos(th)]);C_.append(hx(OR) if (i//2)%2 else hx(TU))
V_=np.array(V_);F=[(i*nt_+j,i*nt_+j+1,(i+1)*nt_+j+1,(i+1)*nt_+j) for i in range(nf) for j in range(nt_-1)];F=[q for q in F if all(V_[k,1]>.262 for k in q)];n_=normales(V_,F);F=F if (n_*(V_-[0,.24,-.03])).sum()>0 else [q[::-1] for q in F];pon('cab',[(V_,F,np.array(C_))],'brillo',.6,'nemesF',ao='nem',cerrado=False)
for s in(1,-1):
    # caida frontal plisada
    n=13;V_=[];C_=[]
    for t in np.linspace(0,1,22):
        for u in np.linspace(0,1,n): x=s*(.275+.03*t+u*(.23-.02*t));y=.06-t*.90;g=np.sin(y*56);V_.append([x,y+.03*u,.235-.03*t-.30*u*u+.008*np.sign(g)+.05*np.sin(t*PI_)]);C_.append(hx(OR) if g>0 or t>.95 else hx(TU))
    F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(21) for j in range(n-1)];V_=np.array(V_);n_=normales(V_,F);F=F if n_[:,2].mean()>0 else [q[::-1] for q in F];M=len(V_);C_=np.array(C_);T_.append((np.concatenate([V_,V_-[0,0,.05]]),F+[tuple(x+M for x in q[::-1]) for q in F],np.concatenate([C_,C_*.6])));G.append(tb([V_[i*n] for i in range(22)],.020,OR,22,7));G.append(to([s*.40,-.86,.16],[(-.06,.03),(-.05,.055),(.03,.05),(.05,.03)],OR,(0,1,0),12))
    G+=[tb([[s*.10,.545,.20],[s*.30,.62,.17],[s*.42,.84,.12],[s*.33,1.06,.10]],lambda t,q:.064*(1-t)**.7*(1+.07*np.sin(t*60))+.003,lambda t,a_,v:np.where((np.sin(t*60)<-.5)[:,None],hx(O2),np.where((t>.85)[:,None],hx(CR),hx(OR))),26,11)]
    # orejera con espiral
    G+=[to([s*.375,.09,.10],[(-.02,.085),(.02,.090),(.04,.07)],OR,(s,.0,.45),20)];K_.append(el([s*.405,.09,.118],[.030,.042,.042],CE,giro(0,s*20),8,12))
G+=[tb([[np.sin(a)*.418,.285+.06*np.cos(a),np.cos(a)*.375-.0] for a in np.linspace(-1.75,1.75,31)],lambda t,q:.044*np.sqrt(1/((np.cos(q)/.45)**2+np.sin(q)**2)),OR,40,8,(0,1,0))];K_+=[el([np.sin(a)*.428,.285+.06*np.cos(a),np.cos(a)*.388],[.024,.024,.018],[CE,AM][i%2],None,6,9) for i,a in enumerate(np.linspace(-1.2,1.2,8))]
G+=[tb([[0,.34,.39],[0,.44,.46],[0,.52,.40],[0,.61,.42]],lambda t,q:(.030+.038*np.exp(-((t-.62)/.20)**2))*np.sqrt(1/((np.cos(q))**2+(np.sin(q)/.55)**2)),lambda t,a_,v:np.where((np.sin(t*50)>.4)[:,None],hx(TU),hx(OR)),22,11,(1,0,0)),el([0,.62,.445],[.034,.028,.052],OR,None,8,12)]
sol=np.array([0,.80,.12]);G+=[tb([sol+[np.sin(a)*.185,np.cos(a)*.185,0] for a in np.linspace(0,2*PI_,33)],.022,OR,33,8,(0,0,1),False)];K_.append((lambda q:q)(el(sol,[.170,.170,.060],AM,None,12,26)));K_.append(el(sol+[0,0,.035],[.105,.105,.045],A_M,None,9,20))
pon('cab',T_,'brillo',.6,'nemesC',ao='nemc',cerrado=False,rad=.1);pon('cab',G,'metal',None,'coronaD',ao='corD',rad=.1);pon('cab',K_,'luz',0,'gemC');pon('cab',[el([s*.018,.632,.485],[.008,.008,.008],RO,None,5,7) for s in(1,-1)],'plas',.8,'cobraO')
ojosJ((.142,.108,.258),(.090,.066,.064),dict(luz=('#0e8ea0','#2ee6d4','#a4fff2'),cuenca='#143a5c',iris='#fff',parp='#e0a83c',parp2='#c88a34',ab=.20,gira=14,inc=9))
for s,q in((1,'R'),(-1,'L')): pon('ce'+q,[tb([[s*.055,.180,.352],[s*.13,.215,.348],[s*.215,.222,.290],[s*.285,.185,.21]],lambda t,q_:.022*np.sin(PI_*np.clip(t*.86+.10,0,1))**.6+.004,T2,14,8)],'brillo',.5,'cejaD',ao='cejD')
e=Esc(.0088);e.elip([0,-.045,.090],[.225,.115,.200],AR,k=.03).elip([0,-.085,.225],[.105,.075,.080],AR,k=.04).elip([0,.030,.200],[.120,.030,.10],'#5a2428',k=.008).resta();e.cap([[-.080,.022,.245],[-.03,.012,.288],[.03,.012,.288],[.080,.022,.245]],[.012,.024,.024,.012],'#a8583c',k=.008,n=8);V,F_,C,N=sdf(e,1700,None,.006);q=ruido3(sim(V),3.2,5);D=np.where((N[:,1]*.6+N[:,2]*.25>.34)[:,None],hx('#ffe07a'),np.where((N[:,1]<-.3)[:,None],hx('#d08e2c'),hx('#f4bc40')));lb=np.abs(C-hx(AR)).sum(1)>.12;D[lb]=C[lb];pon('man',(V,F_,D),'plas',.16,'mandD',ao='manD');pon('man',[bx([i*.030,.042,.250-.006*i*i],[.014,.014,.012],CR,None,.25) for i in range(-2,3)],'plas',.5,'dienD',ao='manD')
Lv=.62;pon(cuer_('v'),[tb([[0,y,0] for y in np.linspace(0,Lv,6)]+[[0,Lv+.02,.03]],lambda t,q:(.085+.022*t)*(1-.75*np.clip((t-.88)/.12,0,1))*(1+.07*np.sign(np.sin(t*52)))*np.sqrt(1/(np.cos(q)**2+(np.sin(q)/.85)**2)),lambda t,a_,v:np.where((np.sin(t*52)>0)[:,None],hx(OR),hx(TU)),64,14)],'brillo',.7,'barbaD',L_=Lv,ao='bv')
# ---- cuatro brazos con brazales y guante de oro; manos esculpidas
def brazoD(pre,mpre,s,q,La,r,sd):
    w=cuer_(pre+q);e=Esc(.0165);e.cap([[0,y,0] for y in np.linspace(0,La,10)],[.32,.375,.345,.275,.235,.275,.285,.245,.200,.180],AR,k=.05,n=20).elip([0,La*.20,.13],[.20,La*.17,.20],AR,k=.07).elip([0,La*.24,-.14],[.19,La*.16,.18],AR,k=.07).elip([.10*s,La*.66,.06],[.18,La*.16,.18],AR,k=.07);V,F_,C,N=sdf(e,2400,None);pon(w,(V,F_,est(V,N,s=sd,fq=5)),'plas',.12,'brazoD',L_=La,ao='bd'+pre+q)
    G=[];T_=[];K_=[]
    for y,rr in((.30,.355),(.83,.262)):
        G+=[to([0,La*y,0],[(-.105,rr-.02),(-.095,rr+.03),(-.060,rr+.022),(-.055,rr+.004)],OR,(0,1,0),28),to([0,La*y,0],[(.055,rr+.004),(.060,rr+.022),(.095,rr+.03),(.105,rr-.02)],OR,(0,1,0),28)];T_.append(to([0,La*y,0],[(-.060,rr+.004),(-.05,rr+.014),(.05,rr+.014),(.060,rr+.004)],TU,(0,1,0),28))
        for j in range(8): b=j/8*2*PI_;o=np.array([np.sin(b)*(rr+.016),La*y,np.cos(b)*(rr+.016)]);(K_ if j%2 else G).append(el(o,[.036,.040,.024],[CE,AM][(j//2)%2],giro(0,np.degrees(b)),7,10) if j%2 else pl([(-.032,-.038),(.032,-.038),(0,.042)],.024,OR,o,giro(0,np.degrees(b))))
    pon(w,G,'metal',None,'brazalD',L_=La,ao='bd'+pre+q);pon(w,T_,'brillo',.7,'brazalT',L_=La,ao='bd'+pre+q);pon(w,K_,'brillo',.95,'brazalG',L_=La,ao='bd'+pre+q)
    pon(w,[tb([[.09*(i-1.5),La*.50,-.20],[.11*(i-1.5),La*.56,-.38],[.13*(i-1.5),La*(.70+.03*(i%2)),-.52-.05*(i%2)]],lambda t,q_:.085*(1-t)**.7*np.sqrt(1/((np.cos(q_)/.5)**2+np.sin(q_)**2))+.004,[A2,A5][i%2],13,9,(1,0,0)) for i in range(4)],'plas',.05,'codoD',L_=La,ao='bd'+pre+q)
    def palma(e,s_): e.elip([0,.0,.145*r],[.235*r,.100*r,.205*r],AR,k=.03).elip([0,-.055*r,.16*r],[.19*r,.062*r,.17*r],A2,k=.03).elip([0,.0,-.03],[.15*r,.125*r,.13*r],AR,k=.05)
    def dedo(e,i,x,z,L,s_): e.cap([[x,0,z-.08*r],[x*1.05,.042*r,z+L*.22],[x*1.08,.030*r,z+L*.52],[x*1.10,-.004,z+L*.92]],[.064*r,.066*r,.056*r,.050*r],AR,k=.018,n=12);e.elip([x*1.06,.070*r,z+L*.30],[.038*r,.018*r,.050*r],A2,k=.012)
    def pulg(e,a,b,s_): x=-s_;e.cap([[x*.13*r,-.01,.05*r],[x*.27*r,.01,.17*r],[x*.325*r,-.02,.36*r]],[.070*r,.066*r,.050*r],AR,k=.03,n=8)
    D_,_=manoJ(mpre,q,palma,dedo,pulg,2800 if mpre=='m' else 2200,lambda V,N,C:est(V,N,C,sd+3,8,AR),mat='plas',res=.0135 if mpre=='m' else .0115,gl=.12);o=np.array([0,.108*r,.135*r]);H=mpre+q
    pon(H,[to(o,[(-.02,.125*r),(.005,.135*r),(.020,.120*r),(.025,.09*r)],OR,(0,1,0),24)]+[pl([(np.sin(b)*.055*r*k,np.cos(b)*.055*r*k) for b,k in [(c*PI_/8,1 if c%2==0 else .6) for c in range(16)]],.02,O3,o+[0,.030,0],giro(-90))]+[tb([o+[x*.35,.0,.09*r],[x*.8,.125*r,z-.03],[x*1.02,.118*r,z+L*.10]],.016*r,OR,7,6) for x,z,L in D_],'metal',None,'dorsoD',ao='dor'+H);pon(H,[el(o+[0,.045,0],[.036*r,.022*r,.036*r],AM,None,7,12)],'luz',0,'dorsoG')
    for i,(x,z,L) in enumerate(D_): pon(f'{H}{i}a',[to([x*1.04,.038*r,z+L*.10],[(-.026*r,.066*r),(-.018*r,.078*r),(.018*r,.077*r),(.026*r,.064*r)],OR if i%2 else TU,(0,.05,1),16)],'metal' if i%2 else 'brillo',None if i%2 else .7,'anilD',ao='an'+H);pon(f'{H}{i}b',[el([x*1.10,.034*r,z+L*.90],[.036*r,.018*r,.052*r],OR,giro(12),7,11)],'metal',None,'unaD',ao='an'+H)
for pre,mpre,La,r,sd in(('b','m',1.70,1.38,20),('d','n',1.45,1.10,40)):
    for s,q in((1,'R'),(-1,'L')): brazoD(pre,mpre,s,q,La,r,sd+(s>0))
# ---- fases: tercer ojo, rayos de los hombros, corona de fuego
for x in HJ['ex']:
    n=x['n'];o=h0(n);s=1 if o[0]>.01 else -1 if o[0]<-.01 else 0
    if x['par']=='cab': pon(n,[to([0,.30,.355],[(-.03,.115),(.0,.125),(.02,.110),(.025,.09)],OR,(0,.12,1),26)]+[pua([np.sin(a)*.11,.30+np.cos(a)*.11,.36],[np.sin(a)*.20,.30+np.cos(a)*.19,.38],.022,OR,k2=O3) for a in np.arange(8)*PI_/4+PI_/8],'metal',None,'ojo3m',ao='f1');pon(n,[el([0,.30,.372],[.088,.060,.026],NE,None,8,18)],'brillo',.8,'ojo3n',ao='f1b');pon(n,[el([0,.30,.392],[.056,.050,.018],CE,None,8,14)],'luz',0,'ojo3l');pon(n,[el([0,.30,.406],[.014,.040,.010],NE,None,6,9),],'brillo',.8,'ojo3p',ao='f1c')
    else:
        G=[pua([s*(.66+i*.15),1.72-i*.045,-.06],[s*(.66+i*.27),2.30-i*.15+(.10 if i%2 else 0),-.16],.085,OR if i%2 else TU,(0,.04,-.02),k2=O3 if i%2 else CE,anill=5,n=16) for i in range(5)];pon(n,G,'metal',None,'rayoH',ao='f1');pon(n,[gema([s*(.74+i*.17),1.72-i*.06,.10],[s*(.78+i*.27),2.02-i*.10,.14],.050,AM,A_M) for i in range(4)],'luz',0,'rayoG')
G=[]
for i in range(14):
    a=i/14*2*PI_;p=np.array([np.sin(a)*.74,0,np.cos(a)*.74]);h=.40 if i%2 else .26;G+=[tb([p-[0,.09,0],p+[0,h*.25,0],p+[np.cos(a)*.05,h*.62,-np.sin(a)*.05],p+[0,h,0]],lambda t,q:.082*np.sin(PI_*np.clip(t*.80+.20,0,1))**1.1+.003,lambda t,a_,v,i=i:np.where((t>.55)[:,None],hx(A_M),hx(AM if i%2 else '#ff8a2a')),12,9)]
pon('r1',G,'luz',0,'fuegoD')
