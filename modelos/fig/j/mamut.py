PL,P2,P3,P4,CL,CR,IV,I2,HI,H2,H3,OR,O2,RO,R2,NE,TR,T2,AZ,A2='#5e70ac','#46568e','#8298cc','#2e3866','#b4c8ee','#ffffff','#fff2d8','#d8bc88','#7ad0ec','#d8f8ff','#4aa8d8','#e8b83a','#a8721c','#d890a8','#e8a8bc','#1a1c30','#8292c8','#5e6ca8','#3a5ab0','#b83a4a'
rg=np.random.default_rng(6)
def mech(L,r,k,k2=None,fl=.5,n=11,m=8,out=(0,0,1)):
    """mechon de lana: cinta gruesa con surcos y punta clara"""
    a_=hx(k);b_=hx(k2 or CL);return tb(L,lambda t,q:r*(.55+.9*np.sin(PI_*np.clip(t*.62+.18,0,1)))*(1-np.clip((t-.45)/.55,0,1)**1.8)*np.sqrt(1/(np.cos(q)**2+(np.sin(q)/fl)**2))*(1+.10*np.cos(q*6))+.003,lambda t,q,v:np.where((np.cos(q*3)>.55)[:,None],a_*.80,a_)*(1-.0)*(1-np.clip((t-.62)/.5,0,1))[:,None]+b_*np.clip((t-.62)/.5,0,1)[:,None],n,m,out)
def manto(N_,fn,L0,r0,s=0,caida=(0,-1,0),ab=.18,cols=(PL,P3,P2,'#7084bc'),jt=.25):
    """N_ mechones sobre una superficie parametrica fn(i)->(p,normal)"""
    g=np.random.default_rng(s);G=[];cd=np.array(caida,float)
    for i in range(N_): p,n_=fn(i,g);p=np.asarray(p,float);n_=nor(np.asarray(n_,float));l=L0*g.uniform(1-jt,1+jt);d=cd-n_*(cd@n_);d=nor(d+g.normal(0,.12,3));G.append(mech([p-n_*r0*.25-d*l*.10,p+n_*ab*l*.7+d*l*.30,p+n_*ab*l*.9+d*l*.65,p+n_*ab*l*.55+d*l],r0*g.uniform(.85,1.15),cols[int(g.integers(len(cols)))],out=n_))
    return G
# ---- cuerpo: joroba, faldon de lana en seis capas, manta bordada
v,f=elip([0,.60,-.35],(1.12,1.10,1.0),24,34);pon(COL,(v,f,P2),'pelo',None,'cuerM',ao='cu',rad=.3);v,f=elip([0,1.42,-.44],(.78,.50,.70),16,26);pon(COL,(v,f,P3),'pelo',None,'jorM',ao='cu',rad=.3)
for c_ in range(7):
    y=1.44-.27*c_;n=26-(c_<2)*4;r=np.sqrt(max(.05,1-((y-.60)/1.12)**2))*1.12+.02;r=max(r,.82)
    def fn(i,g,c_=c_,y=y,n=n,r=r): a=((i+.5*(c_%2))/n-.5)*5.2;return [np.sin(a)*r,y+g.uniform(-.03,.03),np.cos(a)*r*.90-.35],[np.sin(a),.25,np.cos(a)]
    pon(COL,manto(n,fn,.56+.03*c_,.125,10+c_,cols=(PL,P3,P2,'#7084bc') if c_>1 else (P3,'#98aedc',PL)),'pelo',None,'lana%d'%c_,ao='cu',rad=.2)
def fj(i,g): u=(i+.5)/46;a=i*2.4;e_=np.arccos(1-u);return [np.sin(a)*np.sin(e_)*.78,1.42+np.cos(e_)*.50,np.cos(a)*np.sin(e_)*.70-.44],[np.sin(a)*np.sin(e_),np.cos(e_)+.2,np.cos(a)*np.sin(e_)]
pon(COL,manto(46,fj,.38,.115,20,(0,-1,-.15),.22,(P3,'#98aedc',CL,PL)),'pelo',None,'lanaJ',ao='cu',rad=.2)
# nieve sobre hombros y joroba, con carambanos
G=[]
for s in(1,-1): 
    for c,r_,sd in(([s*.80,1.52,-.26],(.42,.13,.38),1),([s*.54,1.34,.30],(.30,.11,.24),2)):
        v,f=elip([0,0,0],(1,1,1),9,20);v=v*(1+.10*ruido3(v,2.4,sd))[:,None]*r_;v[:,1]=np.maximum(v[:,1],-r_[1]*.4);G.append((v+c,f,np.where((v[:,1]<0)[:,None],hx('#c4d8f4'),hx(CR))));G+=[pua([c[0]+np.sin(a)*r_[0]*.86,c[1]-.02,c[2]+np.cos(a)*r_[2]*.86],[c[0]+np.sin(a)*r_[0]*.92,c[1]-.17-.10*(j%2),c[2]+np.cos(a)*r_[2]*.92],.035,H2,k2=CR,n=6,m=6) for j,a in enumerate(np.linspace(-1.3,1.3,6)*1.+(0 if 1 else 0))]
pon(COL,G,'brillo',.35,'nieve',ao='nie',rad=.12)
pon(COL,[gema([-.66+i*.12,1.74+.05*np.sin(i*1.7)-.05*abs(i-5.5)/5.5,-.36-(i%2)*.18],[-.66+i*.12+(i-5.5)*.035,1.74+.30+(i%3)*.17,-.46-(i%2)*.24],.085,HI if i%2 else H3,H2) for i in range(12)],'brillo',.95,'crisL',ao='cl')
# ---- cuello con gola de lana trenzada
Lc=.70;wc=cuer_('c');v,f,t,a=tubo([[0,y,0] for y in np.linspace(0,Lc,8)],lambda t,q:.64-.12*t,up=(0,0,1),m=22);pon(wc,(v,f,P2),'pelo',None,'cueM',L_=Lc,ao='cuM')
def fc(i,g): c_=i//17;a=(i%17+.5*(c_%2))/17*2*PI_;r=.56+.05*c_;return [np.sin(a)*r,Lc*(.92-.30*c_),np.cos(a)*r],[np.sin(a),.2,np.cos(a)]
pon(wc,manto(51,fc,.52,.115,30,(0,-1,0),.22,(PL,P3,P2)),'pelo',None,'gola',L_=Lc,ao='cuM')
# ---- cabeza: craneo con frente alta, arrugas junto a la trompa, flequillo de lana
e=Esc(.014);e.elip([0,.08,.0],[.54,.54,.50],TR,k=.05).elip([0,.42,-.06],[.42,.34,.38],TR,k=.10).elip([0,-.10,.34],[.27,.27,.30],TR,k=.10)
for s in(1,-1): e.elip([s*.36,-.12,.28],[.20,.21,.20],TR,k=.09).elip([s*.24,.19,.38],[.17,.065,.12],T2,k=.05).elip([s*.265,.055,.435],[.105,.092,.09],TR,k=.02).resta();e.cap([[s*.31,-.20,.36],[s*.42,-.36,.50]],[.165,.150],TR,k=.05)
V,F_,C,N=sdf(e,5400,None,.02);r_=np.sin((V[:,1]*1.0+.35*np.abs(V[:,0]))*52);C=C.copy();q=ruido3(np.column_stack([np.abs(V[:,0]),V[:,1:]]),5,3);C[q>.22]=hx('#98a8da');C[q<-.26]=hx(T2);C[(np.abs(V[:,0])<.20)&(V[:,2]>.44)&(r_>.62)]=hx(P2);pon('cab',(V,F_,C),'piel',.2,'cabM',ao='cab',rad=.15)
def ff_(i,g):
    c_=0 if i<9 else 1 if i<22 else 2;k=i-(0,9,22)[c_];n=(9,13,15)[c_];a=(k/(n-1)-.5)*(2.0,3.0,3.8)[c_];rr=(.17,.33,.46)[c_];y=(.80,.66,.48)[c_];return [np.sin(a)*rr*1.05,y,np.cos(a)*rr*.86-.04],[np.sin(a),.75-.2*c_,np.cos(a)]
pon('cab',manto(37,ff_,.34,.090,40,(0,-1,.25),.26,(P3,'#98aedc',CL,PL),.15),'pelo',None,'fleq',ao='fle',rad=.12)
G=[mech([[x*.4,.88,.12],[x*.9,.92,.32],[x*1.3,.70,.50],[x*1.5,.44,.50]],.085,[CL,P3,'#98aedc'][i%3],CR) for i,x in enumerate((-.20,-.09,.02,.12,.22))];pon('cab',G,'pelo',None,'tupe',ao='fle')
for s in(1,-1):
    pon('cab',[mech([[s*(.42+.03*i),-.12,.24-.12*i],[s*(.54+.03*i),-.30,.27-.12*i],[s*(.54+.02*i),-.52,.22-.12*i],[s*(.50+.02*i),-.70,.17-.11*i]],.10,[PL,P3,P2][i%3]) for i in range(5)],'pelo',None,'patilla',ao='fle')
    # colmillo tallado: anillos, runas y casquillos de oro
    L=[[s*.32,-.24,.34],[s*.50,-.54,.56],[s*.72,-.68,.90],[s*.74,-.54,1.26],[s*.56,-.22,1.50],[s*.36,.06,1.50]]
    pon('cab',[tb(L,lambda t,q:.142*(1-t**2.2)**.8*(1+.012*np.sin(t*120))+.004,lambda t,q,v:np.where((np.sin(t*70)>.86)[:,None],hx(I2),np.where((t<.20)[:,None],hx('#ead0a0'),np.where((np.sin(q*2+t*4)>.8)[:,None],hx('#ffffff'),hx(IV)))),46,16)],'plas',.9,'colmi',ao='col'+q if 0 else 'col',rad=.1);P_=spl(np.array(L,float),60);G=[];K_=[];LZ=[]
    for t in(.16,.36,.60):
        i=int(t*59);d=P_[i+1]-P_[i];r=.150*(1-t**2.2)**.8;G.append(to(P_[i],[(-.055,r-.006),(-.045,r+.016),(-.02,r+.010),(.02,r+.010),(.045,r+.016),(.055,r-.006)],OR,d,22));A=alinea([0,0,1],nor(d))
        for b in np.arange(6)*PI_/3: K_.append(el(P_[i]+A@np.array([np.cos(b)*(r+.014),np.sin(b)*(r+.014),0]),[.022,]*3,HI if int(b)%2 else A2,None,6,8))
    for t in(.45,.50,.70,.75): i=int(t*59);r=.150*(1-t**2.2)**.8;d=nor(P_[i+1]-P_[i]);sd=nor(np.cross(d,[0,1,0]))*(-1 if s>0 else 1);o=P_[i]+np.array([0,r*.96,0])*0;G2_=[P_[i]+nor(np.array([0,1,0])*np.cos(b)+np.array([s,0,0])*np.sin(b))*r*1.01+d*k for b,k in((.2,-.03),(.7,.03),(1.2,-.03))];LZ.append(tb(G2_,.010,H3,7,5))
    pon('cab',G,'metal',None,'casq',ao='col');pon('cab',K_,'brillo',.9,'casqG',ao='col');pon('cab',LZ,'luz',0,'runaT')
    # trenza con cuentas
    G=[]
    for i in range(9): G.append(el([s*(.47+.012*np.sin(i*2.6)*3),-.20-.085*i,.40-.010*i+.03*(-1)**i],[.066-.003*i,.060,.060],P3 if i%2 else CL,giro(0,0,s*(-1)**i*28),7,11))
    pon('cab',G+[mech([[s*.47,-.94,.32],[s*.48,-1.04,.33],[s*.47,-1.18,.31]],.055,CL)],'pelo',None,'trenza',ao='tre');pon('cab',[to([s*.47,y,.36],[(-.035,.06),(-.03,.078),(.03,.078),(.035,.06)],k,(0,1,0),14) for y,k in((-.44,OR),(-.92,A2))],'metal',None,'cuenta',ao='tre')
# diadema tejida con placa y cristal
pon('cab',[tb([[np.sin(a)*.500,.300+.045*np.cos(a),np.cos(a)*.455-.0] for a in np.linspace(-1.9,1.9,31)],lambda t,q:.055*np.sqrt(1/((np.cos(q)/.45)**2+np.sin(q)**2)),lambda t,q,v:np.where((np.abs(((t*22)%1)-.5)<.17)[:,None],hx(OR),np.where((np.sin(q)>.5)[:,None],hx(CR),hx(A2))),66,8,(0,1,0))],'tela',None,'diad',ao='dia');pon('cab',[pl([(0,.13),(.10,.05),(.075,-.10),(0,-.17),(-.075,-.10),(-.10,.05)],.05,OR,(0,.345,.485),giro(-12))]+[el([s*.17,.335,.475],[.040,.040,.022],OR,giro(0,s*20),6,12) for s in(1,-1)],'metal',None,'placaD',ao='dia');pon('cab',[gema([0,.245,.515],[0,.455,.485],.058,HI,H2)],'luz',0,'crisD')
ojosJ((.262,.065,.405),(.104,.092,.086),dict(luz=('#0e1838','#16295c','#2a5cae'),brillo=1,cuenca='#1c2a5c',iris='#fff',inc=11,parp=T2,parp2=TR,tam=.80,ab=.24,gira=16,ceja=CL,cejap=[(1.75,1.75,-.30),(.8,1.60,.50),(-.5,1.02,1.0),(-1.55,.35,1.05)],cejapuas=[(1.6,1.65,-.2),(.9,1.55,.35)]))
# ---- trompa anillada con banda de oro y punta rosada
Lt=1.55;wt=cuer_('t');RT=tab([.225,.21,.19,.17,.15,.135,.125,.12,.125]);nr=lambda t:np.sin(t*150)
pon(wt,[tb([[0,y,0] for y in np.linspace(0,Lt,14)],lambda t,q:RT(t)*(1+.030*nr(t)*(np.abs(np.angle(np.exp(1j*q)))<9))*(1-.35*(t>.985)),lambda t,q,v:np.where((v[:,2]<-.55*RT(v[:,1]/Lt))[:,None],hx('#b4c0e4'),np.where((nr(t)<-.35)[:,None],hx(P2),np.where((ruido3(v,6,2)>.2)[:,None],hx('#98a8da'),hx(TR)))),120,16)],'piel',.2,'trompa',L_=Lt,ao='tro',rad=.1)
pon(wt,[to([0,Lt*1.0,0],[(-.03,.125),(.01,.135),(.03,.115),(.02,.085),(-.02,.06)],RO,(0,1,0),18),el([0,Lt*1.01,.115],[.05,.055,.035],R2,None,7,10)],'brillo',.5,'puntaT',L_=Lt,ao='tro');pon(wt,[to([0,Lt*y,0],[(-.05,r),(-.042,r+.022),(.042,r+.018),(.05,r-.004)],OR,(0,1,0),24) for y,r in((.12,.222),(.42,.182))]+[pua([np.sin(a)*.235,Lt*.12,np.cos(a)*.235],[np.sin(a)*.30,Lt*.12+.02,np.cos(a)*.30],.030,A2,k2=OR,n=5,m=6) for a in np.arange(8)*PI_/4],'metal',None,'bandT',L_=Lt,ao='tro')
# ---- boca
e=Esc(.012);e.cap([[0,.0,.0],[0,-.03,.17],[0,.0,.34]],[.225,.185,.095],TR,k=.04,n=9).elip([0,.10,.17],[.135,.075,.17],'#8a2c4c',k=.015).resta();V,F_,C,N=sdf(e,1300,None);pon('man',(V,F_,C),'piel',.2,'mandM',ao='man');pon('man',[tb([[0,.02,.05],[0,.052,.18],[0,.05,.29]],lambda t,q:(.095-.03*t)*np.sqrt(1/((np.cos(q)/.45)**2+np.sin(q)**2)),lambda t,q,v:np.where((np.abs(v[:,0])<.012)[:,None],hx('#c85a7c'),hx('#f08aa4')),12,12,(0,1,0))],'brillo',.7,'lengM',ao='man')
pon('man',[mech([[i*.055,-.10,.24-.02*abs(i)],[i*.07,-.24,.30-.02*abs(i)],[i*.062,-.42+.03*abs(i),.27],[i*.04,-.62+.06*abs(i),.20]],.075,[CL,P3,PL][abs(i)%3]) for i in range(-3,4)],'pelo',None,'barbM',ao='bar')
# ---- orejas, brazos-columna y manos de elefante
def lado_(s,q):
    ua,ub=ix('u'+q+'0'),ix('u'+q+'1');wo=lambda V:(np.full(len(V),ua),np.full(len(V),ub),np.clip((np.abs(V[:,0])-.15)/.5,0,1));V_=[];C_=[];nr_,na=7,30
    for cara_ in(1,-1):
        for i in range(nr_+1):
            r=i/nr_
            for j in range(na): a=j/na*2*PI_;bo=1+.05*np.sin(a*5+1)+.03*np.sin(a*9);x=.42+np.cos(a)*.47*r*bo;y=-.02+np.sin(a)*(.52 if np.sin(a)>0 else .60)*r*bo;V_.append([s*x,y,cara_*.030*(1-r**6)+.09*np.sin(r*3)*(x-.3)-.05*x+.03*np.cos(a*3)*r*r]);C_.append(hx(P2) if cara_<0 else hx(PL) if r>.86 else hx('#c890ac') if (np.sin(a*7)>.88 and r>.25) else hx(R2) if r<.6 else hx(RO))
    na_=(nr_+1)*na;F_=[tuple(o+k for k in(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j)) for o in(0,na_) for i in range(nr_) for j in range(na)];V_=np.array(V_);n_=normales(V_,F_);F_=[q_ if (n_[q_[0]][2]>0)==(q_[0]<na_) else q_[::-1] for q_ in F_];pon(wo,[(V_,F_,np.array(C_))],'piel',.15,'oreja',ao='or'+q,cerrado=False)
    G=[]
    for i in range(17): a=-1.75+i*.235;p=np.array([s*(.42+np.cos(a)*.47),-.02+np.sin(a)*.55,-.02]);d=np.array([s*np.cos(a),np.sin(a),0]);G.append(mech([p-d*.03,p+d*.09+[0,-.03,.02],p+d*.10+[0,-.14,.02],p+d*.06+[0,-.27,.0]],.075,[PL,P3,P2,CL][i%4]))
    pon(wo,G,'pelo',None,'orejaP',ao='or'+q);pon(wo,[tb([[s*.52+np.cos(b)*.055,-.50+np.sin(b)*.055,.02] for b in np.linspace(0,2*PI_,17)],.016,OR,17,6,(0,0,1),False),gema([s*.52,-.56,.02],[s*.52,-.74,.02],.036,HI,H2)],'metal',None,'arete',ao='or'+q)
    La=1.22;w=cuer_('b'+q);RB=tab([.42,.42,.38,.33,.31,.32,.32,.31]);v,f,t,a=tubo([[0,y,0] for y in np.linspace(0,La,16)],lambda t,q_:RB(t),up=(0,0,1),m=20);pon(w,(v,f,P2),'pelo',None,'braM',L_=La,ao='br'+q)
    def fb(i,g): c_=i//12;b=(i%12+.5*(c_%2))/12*2*PI_;y=La*(.02+.145*c_);r=RB(y/La)*.95;return [np.sin(b)*r,y,np.cos(b)*r],[np.sin(b),-.2,np.cos(b)]
    pon(w,manto(72,fb,.40,.115,50+int(s),(0,1,0),.20),'pelo',None,'lanaB',L_=La,ao='br'+q)
    pon(w,[to([0,La*.955,0],[(-.075,.33),(-.065,.365),(-.03,.355),(.03,.355),(.065,.365),(.075,.33)],OR,(0,1,0),26)]+[pl([(0,.07),(.055,0),(0,-.07),(-.055,0)],.03,A2,(np.sin(b)*.362,La*.955,np.cos(b)*.362),giro(0,np.degrees(b))) for b in np.arange(9)*2*PI_/9],'metal',None,'brazM',L_=La,ao='br'+q);r=1.15
    def palma(e,s_): e.cap([[0,.0,-.16*r],[0,.0,.02*r],[0,-.01*r,.16*r]],[.27*r,.315*r,.275*r],TR,k=.05,n=8).elip([0,-.10*r,.22*r],[.27*r,.15*r,.13*r],TR,k=.06)
    def dedo(e,i,x,z,L,s_): e.elip([x*1.0,-.10*r,z+L*.05],[.090*r,.115*r,.10*r],TR,k=.03)
    def cm(V,N,C): C=C.copy();q_=ruido3(V,5,60);C[q_>.2]=hx('#98a8da');C[q_<-.24]=hx(T2);C[np.sin(V[:,2]*46+2*np.abs(V[:,0]))>.86]=hx(P2);return C
    D_,_=manoJ('m',q,palma,dedo,None,2600,cm,mat='piel',res=.016,gl=.2)
    for i,(x,z,L) in enumerate(D_): v,f=elip([0,0,0],(1,1,1),10,16);v=np.sign(v)*np.abs(v)**.82;v=v*[.080*r,.095*r,.085*r]+[x,-.105*r,z+L*.42];pon(f'm{q}{i}a',[(v,f,np.where((v[:,2]>z+L*.42+.035*r)[:,None],hx('#ffffff'),np.where((v[:,2]<z+L*.42-.02*r)[:,None],hx(I2),hx(IV))))],'plas',.9,'unaM',ao='un'+q)
    def fm(i,g): b=i/15*2*PI_;return [np.sin(b)*.285*r,np.cos(b)*.285*r,-.17*r],[np.sin(b),np.cos(b),-.1]
    pon('m'+q,manto(15,fm,.36,.10,70+int(s),(0,0,1),.22),'pelo',None,'pulsM',ao='pu'+q)
two(lado_)
# ---- fases: hombreras y diadema de hielo, colmillos helados, glaciar en el lomo
for x in HJ['ex']:
    n=x['n'];o=h0(n);s=1 if o[0]>.01 else -1 if o[0]<-.01 else 0;G=[]
    if x['par']=='e3': G=[piedra([s*.84,1.50,.0],[.48,.25,.44],(HI,H2,H3,CR),300+int(s),np_=16,n=14,m=20,duro=.02,est=3)]+[gema([s*(.56+i*.13),1.62-.04*i,.12-(i%2)*.24],[s*(.60+i*.25),2.16-.10*i+.10*(i%2),.16-(i%2)*.30],.105,HI if i%2 else H3,H2) for i in range(5)];pon(n,G,'brillo',.95,'hieloH',ao='f1')
    elif x['par']=='cab' and s: 
        P_=spl(np.array([[s*.50,-.54,.56],[s*.72,-.68,.90],[s*.74,-.54,1.26],[s*.56,-.22,1.50],[s*.36,.06,1.50]]),9)
        for i,p in enumerate(P_): d=nor(np.array([s*.55*np.sin(i*2),1.-.2*i/8,-.15+.5*np.cos(i*1.7)]));h=.36-.018*i+.10*(i%2);G.append(gema(p+d*.05,p+d*h,.070-.003*i,HI if i%2 else H3,H2))
        pon(n,G,'brillo',.95,'hieloT',ao='f2')
    elif x['par']=='cab': G=[piedra([0,.60,.10],[.42,.22,.36],(HI,H2,H3,CR),310,np_=16,n=14,m=20,duro=.02,est=3)]+[gema([i*.13,.70-.02*i*i,.16-.05*abs(i)],[i*.24,1.12-.10*abs(i)+(.22 if i==0 else 0),.10-.06*abs(i)],.095-.01*abs(i),HI if i%2 else H3,H2) for i in range(-3,4)];pon(n,G,'brillo',.95,'hieloC',ao='f1')
    else: G=[gema([np.sin(b)*.72,1.60,-.52+np.cos(b)*.14],[np.sin(b)*1.25,2.45+(.35 if i%2 else 0)-.25*abs(b),-.92],.165,HI if i%2 else H3,H2) for i,b in enumerate(np.linspace(-1.3,1.3,9))]+[gema([np.sin(b)*.62,1.60,-.34],[np.sin(b)*.95,2.06,-.42],.10,'#a8e8f8',CR) for b in np.linspace(-1.1,1.1,6)];pon(n,G,'brillo',.95,'glaciar',ao='f2')
