TE,T2,T3,T4,AL,A2,A3,CR,C2,C3,NE,N2,IV,I2,CO,C_2,PE,LU,L2,OR='#1c7c94','#0f4a6a','#38b0b8','#0a2a48','#4ad8cc','#1a8c9c','#b4fff0','#dcfff0','#98e0d4','#ffffff','#0a1626','#16304e','#fff4dc','#d8c49c','#ff7a8a','#ffb4b8','#fff0f6','#ffe88a','#8af8ff','#f0b83a'
cesc=lambda P_:np.where((ruido3(P_,5,3)>.20)[:,None],hx(T3),np.where((ruido3(P_,5,8)>.22)[:,None],hx(T2),hx(TE)));AB=dict(kE=A3,kA=AL,kB=A2,borde='#e8fff8')
def carne(V,N,C,s=0,base=TE): C=C.copy();sel=np.abs(C-hx(base)).sum(1)<.10;q=ruido3(np.column_stack([np.abs(V[:,0]),V[:,1:]]),6,s);C[sel&(q>.24)]=hx(T3);C[sel&(q<-.28)]=hx(T2);return C
# ---- espuma y rocas del remolino que lo rodea
rg=np.random.default_rng(5);G=[];aa=np.linspace(0,2*PI_,61);V_=[];C_=[]
for j,(r,y) in enumerate(((.55,.02),(.72,.06),(.88,.0),(1.02,.03),(1.16,-.10),(1.24,-.30))):
    for a in aa: V_.append([np.sin(a)*r,y+.03*np.sin(a*7+j*1.3),.1+np.cos(a)*r*.66]);C_.append(hx([C3,'#7ae0d8','#1f86a0','#2c98ac','#145a7c',T4][j]))
V_=np.array(V_);ff=[(i*61+j,i*61+j+1,(i+1)*61+j+1,(i+1)*61+j) for i in range(5) for j in range(60)];nn=normales(V_,ff);ff=ff if nn[:61*3,1].mean()>0 else [q[::-1] for q in ff];pon(COL,[(V_,ff,np.array(C_))],'brillo',.8,'aguaS',ao='esp',cerrado=False)
def onda(a,h,r0,w,giro_):
    """lengua de ola que sube y rompe hacia un lado, con dedos de espuma"""
    n_=np.array([np.sin(a),0,np.cos(a)*.7]);t_=np.array([np.cos(a),0,-np.sin(a)*.7])*giro_;o=np.array([np.sin(a)*r0,-.26,.1+np.cos(a)*r0*.66]);L=[o-t_*.30*h,o-t_*.12*h+[0,.50*h,0]+n_*.05,o+t_*.14*h+[0,.92*h,0]+n_*.10,o+t_*.46*h+[0,.98*h,0]+n_*.13,o+t_*.60*h+[0,.76*h,0]+n_*.13]
    G.append(tb(L,lambda t,q:w*(1-t)**.65*np.sqrt(1/((np.cos(q)/1.25)**2+(np.sin(q)/.55)**2))+.006,lambda t,a_,v:np.where((t+.16*np.sin(a_*2+1)>.44)[:,None],hx(C3),np.where((np.sin(a_*3+t*5)>.45)[:,None],hx(T3),np.where((np.sin(a_*3+t*5)<-.55)[:,None],hx('#145a7c'),hx('#1f86a0')))),20,14,(n_[0],.0,n_[2])))
    P_=spl(L,20)
    for j in range(8): p=P_[5+j*2]+n_*.02;G.append(tb([p,p+t_*.06*h+[0,.05*h,0],p+t_*.13*h+[0,-.02*h,0],p+t_*.13*h+[0,-.09*h,0]],lambda t,q:.026*h*(1.25-t)+.003,C3 if j%2 else '#d4f8f4',7,6))
for i in range(17): onda(i/17*2*PI_+.15,.50+.16*np.sin(i*2.4),1.10+.07*(i%2),.155,1 if np.sin(i/17*2*PI_+.15)>0 else -1)
for i in range(30): a=rg.random()*2*PI_;r=1.10+rg.random()*.24;G.append(el([np.sin(a)*r,.20+rg.random()*.26,.1+np.cos(a)*r*.68],[.014+.018*rg.random()]*3,C3,None,5,7))
pon(COL,G,'brillo',.8,'espuma',ao='esp')
def cuerpoS(n,L0,T_,nesc,tesc,n_pl,ncr,hcr,s=0,lomo=False,m=22,nn=40,fy=(.02,.98)):
    """tramo de serpiente: tubo, escamas, placas del vientre, aleta dorsal y luces"""
    w=cuer_(n);R_=tab(T_);v,f,t,a=tubo([[0,y,0] for y in np.linspace(0,L0,nn)],lambda t,q:R_(t),up=(0,0,1),m=m);n0=normales(v,f);C=np.tile(hx(TE),(len(v),1));C[n0[:,2]>.62]=hx(C2);C[n0[:,2]<-.80]=hx(T2);pon(w,(v,f,C),'brillo',.5,'cuerS',L_=L0,ao=n,rad=.18)
    if nesc: pon(w,esca(v,f,n0,lambda q:(q[:,2]<.58*R_(q[:,1]/L0))&(q[:,1]>L0*fy[0])&(q[:,1]<L0*fy[1]),lambda q:tesc*R_(q[:,1]/L0)/R_(0.),lambda P_:np.tile([0,-1.,0],(len(P_),1)),cesc,n=nesc,s=s,forma=(1.05,1.25),alza=.22),'brillo',.65,'escS',L_=L0,ao=n)
    pon(w,placasJ(R_,L0,n_pl,L0*.03,L0*.97,(C2,CR,C3),.98,.035*R_(.3)/.3),'brillo',.6,'placaS',L_=L0,ao=n,cerrado=False)
    P0=[[0,y,-R_(y/L0)*.92] for y in np.linspace(L0*.05,L0*.95,ncr)];M_,S_=cresta(P0,lambda t:hcr*(.55+.45*np.sin(PI_*t)**.8),AB['kE'],AB['kA'],AB['kB'],AB['borde'],g=.026,incl=.45,pan=.035);pon(w,M_,'piel',.3,'aletaS',L_=L0,ao=n+'al',cerrado=False,rad=.08);pon(w,S_,'brillo',.6,'radioS',L_=L0,ao=n+'al',rad=.08)
    return w,R_
Lc=3.1;TC=[.60,.55,.49,.43,.37,.33,.315];wc,RC=cuerpoS('c',Lc,TC,620,.150,24,15,.50,1,m=26,nn=54)
G=[]
for s in(1,-1):
    for i in range(12): y=.30+i*.225;r=RC(y/Lc);an=1.12;G.append(el([s*np.sin(an)*r*1.0,y,np.cos(an)*r*1.0],[.026,.050,.026],LU if i%2 else L2,giro(0,s*60),7,10))
pon(wc,G,'luz',0,'lucesS',L_=Lc,ao='luzc')
for n,L0,r,ne in(('l0',2.75,.42,230),('l1',2.75,.42,230),('l2',1.95,.30,150),('l3',1.95,.30,150)): cuerpoS(n,L0,[r*.80,r,r*1.08,r,r*.80],ne,.150 if r>.4 else .125,15,9,r*1.05,int(n[1])+4,m=20,nn=30)
wq,RQ=cuerpoS('q',1.75,[.32,.26,.19,.14,.10],130,.115,14,7,.26,11,m=16,nn=26)
M_,S_=abani([0,.97,0],np.eye(3),[(-.70,.18),(-.62,.52),(-.34,.52),(0,.40),(.34,.52),(.62,.52),(.70,.18)],AB['kE'],AB['kA'],AB['kB'],AB['borde'],g=.030,mord=.30);pon('q6',M_,'piel',.3,'colaS',ao='colS',cerrado=False);pon('q6',S_+[el([0,1.,0],[.12,.14,.10],TE)],'brillo',.6,'colaR',ao='colS')
# ---- cabezas: craneo de dragon marino, morro con ollares, perla frontal, dientes, barbas de coral, abanicos
def cara(h,j,res=.0095,nt=5600,ne=240,s0=0):
    e=Esc(res);e.elip([0,.05,.02],[.33,.27,.36],TE,k=.03).cap([[0,.05,.16],[0,.02,.44],[0,.0,.70],[0,-.01,.86]],[.29,.245,.215,.150],TE,k=.06,n=12,plano=((0,1,0),.74)).cap([[0,.26,.12],[0,.20,.46],[0,.15,.76]],[.085,.062,.045],T2,k=.05)
    for s in(1,-1):
        e.elip([s*.10,.10,.82],[.080,.058,.085],TE,k=.03);e.elip([s*.115,.125,.885],[.030,.020,.036],NE,k=.008).resta();e.cap([[s*.08,.21,.50],[s*.22,.255,.34],[s*.32,.21,.10]],[.040,.062,.048],T2,k=.035);e.elip([s*.27,-.01,.14],[.12,.12,.18],TE,k=.05);e.elip([s*.222,.128,.355],[.088,.080,.070],TE,k=.014).resta();e.cap([[s*.29,-.07,.14],[s*.255,-.095,.46],[s*.185,-.105,.78]],[.045,.046,.042],T3,k=.03)
    e.cap([[0,-.125,.10],[0,-.135,.78]],[.235,.13],'#7a1c3c',k=.018,plano=((0,1,0),.36)).resta();V,F_,C,N=sdf(e,nt,None,.010);C=carne(V,N,C,11+s0);C[(np.abs(V[:,0])<.07)&(V[:,1]>.16)&(np.abs(((V[:,2])/.075)%1-.5)<.16)&(V[:,2]>.30)]=hx(T3);pon(h,(V,F_,C),'brillo',.6,'craneoS',ao=h,rad=.12)
    pon(h,esca(V,F_,N,lambda q:((q[:,2]<.22)&(q[:,1]>-.10))|((np.abs(q[:,0])>.17)&(q[:,2]<.60)&(q[:,1]>-.06)&(q[:,1]<.05)),.078,lambda P_:np.column_stack([P_[:,0]*.4,-.2*np.ones(len(P_)),-np.ones(len(P_))]),cesc,n=ne,s=12+s0,alza=.24),'brillo',.65,'escCS',ao=h)
    G=[];K_=[]
    for s in(1,-1):
        R=giro(0,s*30,0);M_,S_=abani([s*.27,.05,-.10],R,[(.24,.50),(.56,.52),(.80,.22),(.78,-.16),(.54,-.44),(.22,-.42)],A3,AL,A2,'#e8fff8',s=s,g=.026,mord=.26,pan=.06);pon(h,M_,'piel',.3,'orejaS',ao=h+'or'+str(s),cerrado=False,rad=.08);pon(h,S_,'brillo',.6,'orejaR',ao=h+'or'+str(s),rad=.08)
        G+=[tb([[s*.24,.20,.04],[s*.34,.42,-.12],[s*.33,.66,-.42],[s*.24,.80,-.60]],lambda t,q:.075*(1-t)**.75*(1+.10*np.sin(t*60))+.003,lambda t,a_,v:np.where((np.sin(t*60)<-.4)[:,None],hx(I2),hx(IV)),26,11)]+[pua([s*.28,-.10-.03*i,.10-.08*i],[s*(.44+.02*i),-.22-.06*i,-.02-.09*i],.036,A3,k2=C3) for i in range(3)]
        for i in range(9): x=s*(.232-i*.0145);z=.22+i*.074;l_=.075+(.080 if i==6 else .025 if i%3==0 else 0);K_.append(pua([x,-.100,z],[x*.96,-.100-l_,z+.012],.026 if i!=6 else .035,'#fffaf0',(s*.008,0,0),k2='#ffffff',n=7,m=7))
    P0=[[0,.31-.02*i,.18-.115*i] for i in range(6)];M_,S_=cresta(P0,lambda t:.44-.10*t,A3,AL,A2,'#e8fff8',g=.026,incl=-.55,eje=2,sal=(0,1,0),pan=.03,nt=4);pon(h,M_,'piel',.3,'crestaCS',ao=h+'cr',cerrado=False,rad=.08);pon(h,S_,'brillo',.6,'crestaCR',ao=h+'cr',rad=.08)
    pon(h,G,'plas',.7,'cuernoS',ao=h,rad=.1);pon(h,K_,'plas',.85,'dienteS',ao=h+'d',rad=.05);pon(h,[el([0,.285,.335],[.072,.060,.072],LU,None,10,14)],'luz',0,'perlaS');pon(h,[tb([[np.cos(t)*.084,.272,.335+np.sin(t)*.084] for t in np.linspace(0,2*PI_,25)],.018,OR,25,8,(0,1,0),False)],'metal',None,'aroPS',ao=h)
    e=Esc(res);e.cap([[0,-.03,-.03],[0,-.065,.26],[0,-.070,.52],[0,-.045,.72]],[.250,.215,.170,.105],CR,k=.04,n=12,plano=((0,1,0),.55));e.elip([0,.03,.34],[.165,.050,.35],'#7a1c3c',k=.014).resta()
    for s in(1,-1): e.cap([[s*.215,-.01,.08],[s*.18,-.01,.38],[s*.09,.01,.66]],[.035,.034,.03],T3,k=.03)
    V,F_,C,N=sdf(e,1900 if nt>5000 else 1100,None,.010);C[(N[:,1]<-.3)&(np.abs(((V[:,2])/.085)%1-.5)<.10)]=hx(C2);pon(j,(V,F_,C),'brillo',.5,'mandS',ao=j,rad=.10);pon(j,[tb([[0,-.03,.06],[0,.012,.28],[0,.034,.46],[0,.065,.60]],lambda t,q:(.105-.05*t)*np.sqrt(np.clip(1-np.clip((t-.86)/.15,0,1)**2,.02,1))*np.sqrt(1/((np.cos(q)/.40)**2+np.sin(q)**2)),lambda t,a_,v:np.where((np.abs(v[:,0])<.012)[:,None],hx('#b83a64'),hx('#f0708c')),16,12,(0,1,0))],'brillo',.8,'lenguaS',ao=j+'l');G=[]
    for s in(1,-1):
        for i in range(8): x=s*(.198-i*.0155);z=.20+i*.072;l_=.060+(.065 if i==6 else .018 if i%2 else 0);G.append(pua([x,.0,z],[x*.95,.0+l_,z+.006],.023 if i!=6 else .031,'#fffaf0',(s*.006,0,0),k2='#ffffff',n=7,m=7))
        G+=[tb([[s*(.05+.05*i),-.11,.50-.14*i],[s*(.07+.06*i),-.24-.02*i,.50-.15*i],[s*(.05+.06*i),-.40+.05*i,.44-.16*i]],lambda t,q:.026*(1.05-t),[CO,C_2,AL][i],10,7) for i in range(3)]
    pon(j,G,'plas',.8,'dienteI',ao=j,rad=.05)
cara('cab','man')
ojosJ((.218,.130,.330),(.094,.090,.082),dict(blanco='#fff8c0',iris='#f0a81c',iris2='#fff48a',pup='#0a1424',raja=1,parp=T2,parp2=TE,tam=.80,ab=.40,gira=22,ceja=T4,cejap=[(1.75,1.15,-.45),(.75,1.32,.55),(-.5,.98,.98),(-1.4,.50,.92)],cejapuas=[(1.5,1.2,-.25),(.8,1.3,.45)]))
# bigotes de anguila con luz en la punta
for q in 'RL': w=cuer_('g'+q);pon(w,[tb([[0,y,0] for y in np.linspace(0,.95,9)],lambda t,q_:.048*(1.05-t)**.8*(1+.10*np.sin(t*40))+.004,lambda t,a_,v:np.where((np.sin(t*40)>.4)[:,None],hx(A3),hx(CR)),24,9)],'brillo',.5,'bigoS',L_=.95,ao='big');pon(w,[el([0,.95,0],[.034,.044,.034],L2,None,8,11)],'luz',0,'bigoL',L_=.95)
# ---- brazos con aletas y garras palmeadas
def brazoS(s,q):
    La=1.32;w=cuer_('b'+q);e=Esc(.016);e.cap([[0,y,0] for y in np.linspace(0,La,10)],[.22,.255,.235,.185,.155,.175,.165,.145,.125,.120],TE,k=.05,n=20);e.elip([0,.28,.09],[.13,.20,.13],TE,k=.06).elip([0,.70,-.10],[.08,.09,.09],TE,k=.05);V,F_,C,N=sdf(e,2000,None);C=carne(V,N,C,20+int(s));pon(w,(V,F_,C),'brillo',.5,'brazoS',L_=La,ao='bra'+q);pon(w,esca(V,F_,N,lambda q_:(q_[:,2]<.07)&(q_[:,1]<1.15),.092,lambda P_:np.tile([0,1.,0],(len(P_),1)),cesc,n=150,s=21+int(s)),'brillo',.65,'escBS',L_=La,ao='bra'+q)
    P0=[[0,y,-.15+.03*np.cos(y*4)] for y in np.linspace(.12,1.15,7)];M_,S_=cresta(P0,lambda t:.18+.26*np.sin(PI_*t),A3,AL,A2,'#e8fff8',g=.024,incl=.3,pan=.03);pon(w,M_,'piel',.3,'aletaBS',L_=La,ao='bal'+q,cerrado=False,rad=.08);pon(w,S_,'brillo',.6,'radioBS',L_=La,ao='bal'+q,rad=.08)
    pon(w,[to([0,1.12,0],[(-.05,.14),(-.045,.160),(.045,.155),(.05,.135)],OR,(0,1,0),24)]+[el([np.cos(t)*.160,1.12,np.sin(t)*.160],[.026,]*3,PE,None,7,9) for t in np.arange(8)*PI_/4],'metal',None,'brazalS',L_=La,ao='bra'+q);r=1.12
    def palma(e,s_): e.elip([0,.01,.13*r],[.225*r,.105*r,.205*r],TE,k=.03).elip([0,-.055*r,.15*r],[.18*r,.065*r,.16*r],CR,k=.03).elip([0,.0,-.03],[.130,.115,.12],TE,k=.06)
    def dedo(e,i,x,z,L,s_): e.cap([[x,0,z-.08*r],[x*1.06,.045*r,z+L*.22],[x*1.10,.030*r,z+L*.52],[x*1.12,-.005,z+L*.88]],[.068*r,.070*r,.057*r,.050*r],TE,k=.022,n=12);e.elip([x*1.09,.072*r,z+L*.30],[.042*r,.022*r,.055*r],T3,k=.014).elip([x*1.12,-.042*r,z+L*.74],[.038*r,.026*r,.045*r],CR,k=.012)
    def pulg(e,a,b,s_): x=-s_;e.cap([[x*.13*r,-.01,.05*r],[x*.27*r,.01,.17*r],[x*.325*r,-.02,.34*r]],[.072*r,.068*r,.048*r],TE,k=.03,n=8)
    D_,_=manoJ('m',q,palma,dedo,pulg,2600,lambda V,N,C:carne(V,N,C,30+int(s)),res=.0125,gl=.55)
    for i,(x,z,L) in enumerate(D_): pon(f'm{q}{i}b',[pua([x*1.12,.010,z+L*.80],[x*1.15,-.07*r,z+L*1.50],.052*r,IV,(0,.055*r,.02),k2='#ffffff',n=12,m=9)],'plas',.85,'garraS',ao='gar')
    for i in range(len(D_)-1):
        (x0,z0a,L0),(x1,z1a,L1)=D_[i],D_[i+1];A_=np.array([[x0*1.06,.015,z0a-.02],[x0*1.08,.03,z0a+L0*.30],[x0*1.10,.02,z0a+L0*.55]]);B__=np.array([[x1*1.06,.015,z1a-.02],[x1*1.08,.03,z1a+L1*.30],[x1*1.10,.02,z1a+L1*.55]]);pon(f'm{q}{i}a',[membr(spl(A_,6),spl(B__,6),5,-.02,AL,A2,'#e8fff8',.35,lat=(0,1,0))],'piel',.3,'palmaS',ao='pal',cerrado=False)
    pon(f'm{q}pb',[pua([-s*.325*r,-.01,.31*r],[-s*.28*r,-.09*r,.52*r],.046*r,IV,(-s*.03,.03,0),k2='#ffffff',n=10,m=8)],'plas',.85,'garraS',ao='gar')
    # cabezas menores (fase 2)
    wn,RN=cuerpoS('n'+q,2.5,[.32,.29,.26,.24,.225],170,.125,16,9,.30,40+int(s),m=18,nn=30);cara('k'+q,'j'+q,.0125,3000,120,5+int(s))
    G=[];O_=[]
    for t in(1,-1): O_+=[el([t*.222,.130,.335],[.090,.082,.080],'#fff0b0',giro(0,t*22),10,16)];d=nor([t*.42,0,1]);c=np.array([t*.222,.130,.335])+d*.052;O_+=[el(c,[.060,.060,.034],'#ff7a4a',giro(0,t*24),8,14),el(c+d*.022,[.014,.048,.018],NE,giro(0,t*24),8,10),el(c+d*.034+[-.018,.022,0],[.013,.013,.008],'#ffffff',None,5,7)];G+=[tb([[t*(.222+1.6*.09),.23,.29],[t*(.222+.05),.245,.40],[t*(.222-.05),.215,.44],[t*(.222-.12),.170,.44]],lambda t_,q_:.034*np.sin(PI_*np.clip(t_*.9+.05,0,1))**.7+.006,T4,12,9),el([t*.222,.140,.330],[.098,.092,.090],T2,giro(-78,t*22),7,16,0,.38)]
    pon('k'+q,O_,'brillo',.7,'ojoK',ao='ojk');pon('k'+q,G,'plas',.3,'cejaK',ao='ojk')
two(brazoS)
# ---- fases: collar de conchas y coral, cornamenta de coral, collar de luz
for x in HJ['ex']:
    n=x['n'];o=h0(n);G=[]
    if x['par']=='c1':
        pon(n,[tb([[np.sin(a)*.60,.11*1.,np.cos(a)*.60] for a in np.linspace(0,2*PI_,41)],.035,OR,41,8,(0,1,0),False)],'metal',None,'fc',ao='f1')
        for i in range(12):
            a=i/12*2*PI_;p=np.array([np.sin(a)*.63,.11-.02,np.cos(a)*.63]);k=[PE,CO,C_2][i%3];R=giro(0,np.degrees(a));v,f=placa(np.zeros(3),[(np.sin(t)*(.105+.012*np.cos(t*9)),np.cos(t)*(.105+.012*np.cos(t*9))*.9) for t in np.linspace(0,2*PI_,31)[:-1]],.03);v=np.column_stack([v[:,0],v[:,2],-v[:,1]])*np.array([1,.36,1]);G.append((v@R.T+p,f,k));G+=[tb([p+R@np.array([0,-.025,.02]),p+R@np.array([np.sin(b)*.10,.030*np.cos(b),.024])],.007,np.clip(hx(k)*.72,0,1),6,5) for b in(-.9,-.45,0,.45,.9)]
        pon(n,G,'brillo',.8,'conchas',ao='f1')
    elif x['par']=='cab':
        for s in(1,-1):
            def ram(L,r,k): G.append(tb(L,lambda t,q:r*(1.08-.75*t)*(1+.14*np.sin(t*38+np.sin(q*2))),lambda t,a_,v:np.where((t>.86)[:,None],hx('#fff0f0'),np.where((ruido3(v,40,2)>.3)[:,None],hx(C_2),hx(k))),20,9))
            ram([[s*.16,.26,.02],[s*.30,.54,-.04],[s*.25,.80,-.12],[s*.40,1.06,-.22]],.068,CO);ram([[s*.29,.52,-.04],[s*.46,.66,.0],[s*.54,.86,-.02]],.050,CO);ram([[s*.26,.76,-.12],[s*.13,.92,-.08],[s*.12,1.10,-.14]],.044,'#ff98a4');ram([[s*.33,.92,-.16],[s*.50,1.0,-.18],[s*.58,1.14,-.22]],.036,'#ff98a4');ram([[s*.44,.68,.0],[s*.60,.68,.08],[s*.68,.78,.10]],.032,'#ff98a4')
        pon(n,G,'plas',.5,'coralS',ao='f2')
    else:
        for i in range(10): a=i/10*2*PI_;G.append(el([np.sin(a)*.40,.66,np.cos(a)*.40],[.085,.030,.085],LU if i%2 else L2,None,8,12))
        pon(n,G,'luz',0,'anilloL')
