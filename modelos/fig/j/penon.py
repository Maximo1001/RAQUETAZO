GR,G2,G3,G4,BL,MU,M2,M3,VE,V2,NE,CR,C2,LU,MD,M4,RJ,BA='#8a8290','#a8a0a8','#5a5468','#443e52','#dcd4da','#6aa83e','#8cc450','#3f7a34','#ffc83a','#fff0a0','#1a1622','#6ae8d0','#d8fff4','#ff9a2a','#7a4e2c','#54341e','#e0503c','#5e8a38'
PK=(GR,G2,G3,BL);PO=('#746c7c',GR,G4,G2);PC=('#9c949c','#b8b0b4','#6c6476','#f0e8e8');MS=(MU,M2)
rg=np.random.default_rng(12)
def musgo(c,r,h=.10,n=9,s=0,cae=.20,fr=1.):
    """colchon de musgo con hebras que cuelgan y hojitas"""
    c=np.asarray(c,float);g=np.random.default_rng(s);r=np.broadcast_to(np.asarray(r,float),(2,));v,f=elip([0,0,0],(r[0],h,r[1]),8,18);v=v*(1+.12*ruido3(v,9,s))[:,None];v[:,1]=np.maximum(v[:,1],-h*.35);C=np.where((ruido3(v,14,s)>.12)[:,None],hx(M2),np.where((ruido3(v,14,s+2)>.2)[:,None],hx(M3),hx(MU)));G=[(v+c,f,C)]
    for i in range(n):
        a=(i+.6*g.random())/n*2*PI_;o=np.array([np.sin(a)*r[0]*.93,-h*.1,np.cos(a)*r[1]*.93]);d=np.array([np.sin(a),0,np.cos(a)]);l=cae*g.uniform(.5,1.15);G.append(tb([c+o-d*.05+[0,h*.3,0],c+o+d*.045,c+o+d*.055-[0,l*.5,0],c+o+d*.03-[0,l,0]],lambda t,q:.042*fr*(1-t)**.6*(1+.22*np.sin(t*22))+.004,[MU,M3,M2][i%3],10,6))
    return G
def pino(c,h,s=0,incl=0):
    c=np.asarray(c,float);G=[tb([c-[0,.06,0],c+[incl*h*.5,h*.5,0],c+[incl*h,h*.95,0]],lambda t,q:.050*h*(1.1-t),MD,8,7)]
    for i in range(6):
        t=.14+i*.135;y=t*h;r=h*(.255-.036*i);n=9 if i<4 else 7;v,f=torno(c+np.array([incl*y,y,0]),[(-.02*h,.02*h),(.0,r*.8),(.035*h,r),(.10*h,r*.55),(.21*h,.012*h)],n*2,alinea([0,0,1],np.array([incl*.6,1.,0])/np.hypot(incl*.6,1)));v=np.asarray(v,float);d=v-(c+np.array([incl*y,y,0]));R_=np.hypot(d[:,0],d[:,2]);an=np.arctan2(d[:,0],d[:,2]);k=.5+.5*np.cos(an*n+i);m_=R_>r*.5;v[m_,1]-=.055*h*k[m_];v[m_,0]+=d[m_,0]*(.24*k[m_]-.12);v[m_,2]+=d[m_,2]*(.24*k[m_]-.12);C=np.where((k>.55)[:,None],hx('#6cb04a' if i%2 else '#5a9a40'),hx('#2f6430'));G.append((v,f,C))
    return G
def rama(L,r=.022,n=3,s=0):
    """hiedra con hojas"""
    g=np.random.default_rng(s);p=spl(np.array(L,float),14);G=[tb(L,lambda t,q:r*(1.05-.6*t),M3,16,6)]
    for i in range(2,14):
        d=nor(g.normal(0,1,3)*[1,.4,.3]+[0,-.3,.9]);G.append(pluJ(p[i],nor([(-1)**i*.8,-.5,.25]),d,.105,.034,[M2,MU,'#a8d860'][i%3],M3,curva=.1,m=5))
    return G
def runa(L,r=.020,k=VE): return tb(L,lambda t,q:r*np.sqrt(np.clip(1-(2*t-1)**8,.05,1)),k,None,7)
# ---- base: falda de penascos con raices, setas y piedras rodadas
G=[piedra([0,-.14,-.14],[1.12,.80,1.0],PO,1,np_=22,n=20,m=30,est=4.5)]
for i in range(11): a=-1.75+i*.35;G.append(piedra([np.sin(a)*1.08,-.40+.09*(i%2),np.cos(a)*.86-.08],[.31+.06*(i%3),.27+.05*(i%2),.28],[PK,PO,PC][i%3],10+i,mus=MS if i%3==1 else None))
for i in range(9): a=-1.6+i*.40+.1;G.append(piedra([np.sin(a)*1.30,-.60,np.cos(a)*1.05-.08],[.13+.04*(i%2),.11,.13],[PC,PK][i%2],30+i,n=8,m=12))
for s in(1,-1): G.append(piedra([s*.78,.0,.40],[.44,.36,.38],PK,40+s,mus=MS,np_=18))
pon('e0',G,'plas',.12,'baseP',rad=.25);G=[]
for s in(1,-1): G+=musgo([s*.80,.32,.36],(.33,.28),.09,11,3+s,.22)+musgo([s*1.02,-.12,.10],(.24,.24),.07,7,8+s,.14)
for i,(x,y,z,h) in enumerate(((.62,.36,.52,.20),(.76,.38,.60,.14),(-.92,.36,.50,.17))): G+=[tb([[x,y-.04,z],[x+.01,y+h*.5,z],[x,y+h,z]],[.034,.026,.030],'#fff0dc',8,8),to([x,y+h,z],[(-.02,.02),(-.015,.10),(.03,.095),(.075,.055),(.09,.008)],RJ,(0,1,0),14)]+[el([x+np.sin(b)*.066,y+h+.048,z+np.cos(b)*.066],[.018,.012,.018],'#fff4e8',None,5,7) for b in(.3,1.6,2.9,4.4,5.4)]
pon('e0',G,'plas',.1,'musB',ao='mus0',rad=.12)
G=[];cr_=lambda t,a_,v:np.where((np.sin(a_*3+t*9)>.35)[:,None],hx('#96663c'),np.where((np.sin(a_*3+t*9)<-.5)[:,None],hx('#3e2818'),hx('#6a4428')))
for k,(s,x0,z0_) in enumerate(((1,.98,.40),(1,.70,.72),(-1,.66,.72),(-1,1.02,.36))):
    L=[[s*x0,.26,z0_],[s*(x0+.09),.06,z0_+.20],[s*(x0-.02),-.16,z0_+.27],[s*(x0+.10),-.40,z0_+.30],[s*(x0+.02),-.66,z0_+.36]];G.append(tb(L,lambda t,q,k=k:(.046-.034*t)*(1+.16*np.sin(t*26+k)),cr_,20,8));P_=spl(np.array(L,float),12)
    for i,sg in((4,1),(7,-1),(9,1)): G.append(tb([P_[i],P_[i]+[sg*.10,-.05,.03],P_[i]+[sg*.15,-.19,.04],P_[i]+[sg*.24,-.30,.05]],lambda t,q:.022*(1.1-t),cr_,10,6))
pon('e0',G,'plas',.05,'raices',ao='e0')
# ---- abdomen: sillares con runas
G=[piedra([0,.40,-.04],[.80,.62,.72],PK,2,np_=20,n=18,m=26,est=5)];
for i,(x,y,z,a,b) in enumerate(((-.30,.52,.56,.31,.20),(.30,.53,.55,.32,.21),(-.26,.18,.58,.29,.19),(.27,.17,.58,.28,.19),(-.68,.40,.30,.28,.34),(.68,.40,.30,.28,.34))): G.append(piedra([x,y,z],[a,b,.25],[PC,PK,PK,PC][i%4],50+i,np_=14,est=6))
pon('e1',G,'plas',.12,'abdoP',rad=.22)
pon('e1',[runa([[-.02,.66,.80],[.05,.54,.82],[-.05,.42,.83],[.04,.30,.84],[-.02,.12,.84]],.030)]+[runa([[s*.24,.60,.800],[s*.36,.52,.805],[s*.24,.45,.810]],.016) for s in(1,-1)],'luz',0,'vetaA')
# ---- pecho: dos losas pectorales, clavicula, corazon de ambar en una boca de cueva
G=[piedra([0,1.0,-.10],[.96,.62,.74],PO,3,np_=22,n=20,m=30,est=4.5)]
for s in(1,-1): G+=[piedra([s*.44,1.10,.34],[.50,.36,.42],PC if s>0 else PK,60+s,giro(0,s*14,s*-6),np_=16,n=16,m=24,est=5,mus=MS),piedra([s*.46,.76,.42],[.30,.16,.30],PO,63+s,np_=12)]
for i in range(9): a=i/9*2*PI_;G.append(piedra([np.sin(a)*.235,.92+np.cos(a)*.25,.76],[.085,.075,.13],[PO,PK][i%2],70+i,giro(0,0,-np.degrees(a)),np_=10,n=8,m=12))
pon('e2',G,'plas',.12,'pechoP',rad=.22);pon('e2',[el([0,.92,.70],[.21,.23,.09],NE,None,9,16)],'plas',.0,'cueva',ao='cue')
pon('e2',[gema([x,.92+y,.74],[x*1.9,.92+y*2.0+.02,.74+z],r,k) for x,y,z,r,k in((0,.0,.24,.085,VE),(.07,.06,.17,.055,LU),(-.075,.05,.16,.050,VE),(.05,-.08,.16,.050,VE),(-.06,-.075,.17,.055,LU))],'luz',0,'corazonP')
pon('e2',[runa([[s*.20,1.00,.80],[s*.32,1.13,.83],[s*.46,1.08,.82],[s*.60,1.22,.74],[s*.74,1.18,.62]],.026) for s in(1,-1)]+[runa([[s*.44,1.10,.82],[s*.50,.96,.80],[s*.62,.94,.72]],.018) for s in(1,-1)],'luz',0,'vetaP')
pon('e2',rama([[-.86,1.44,.20],[-.78,1.20,.62],[-.70,.94,.74],[-.74,.70,.66],[-.62,.46,.66]],.022,3,3)+rama([[.62,1.42,.46],[.70,1.30,.70],[.80,1.08,.68],[.76,.88,.68]],.020,3,4),'pelo',None,'hiedra',ao='hie',cerrado=False,rad=.08)
# ---- hombros: riscos con bosque, escalinata, casita y puente de cuerda en la espalda
G=[piedra([0,1.34,-.16],[.74,.40,.62],PO,4,np_=18,n=14,m=22)]
for s in(1,-1): G+=[piedra([s*.86,1.40,-.06],[.54,.42,.50],PK,80+s,np_=18,n=17,m=24,mus=MS),piedra([s*1.14,1.26,.14],[.30,.28,.29],PC,83+s,mus=MS),piedra([s*.70,1.50,.22],[.24,.20,.20],PO,86+s,mus=MS),piedra([s*1.20,1.42,-.24],[.26,.30,.26],PO,89+s)]
pon('e3',G,'plas',.12,'hombP',rad=.22);G=musgo([0,1.62,-.24],(.60,.42),.13,13,20,.24)
for s in(1,-1): G+=musgo([s*.88,1.77,-.10],(.45,.38),.12,16,22+s,.34)+musgo([s*1.18,1.50,.12],(.24,.22),.07,8,25+s,.18)
pon('e3',G,'plas',.08,'musH',ao='musH',rad=.12);G=[]
for i,(x,y,z,h,c_) in enumerate(((-.98,1.84,-.04,.80,.03),(-.68,1.84,-.24,.60,-.04),(-1.20,1.76,-.24,.48,.08),(1.06,1.84,-.22,.72,-.03),(1.24,1.70,-.02,.42,-.07),(-.42,1.72,-.38,.46,.03))): G+=pino([x,y,z],h,i,c_)
pon('e3',G,'plas',.08,'pinosP',ao='pin',rad=.14)
# casita de piedra con luz en la ventana y camino de escalones
o=np.array([.74,1.86,.06]);RH=giro(0,14);tr=lambda q:o+RH@np.asarray(q,float);G=[bx(tr([0,.07,0]),[.11,.085,.09],'#f0e0c4',RH,.12),bx(tr([.0,.035,.092]),[.030,.050,.012],MD,RH)]
for s in(1,-1): G.append(bx(tr([s*.075,.190,0]),[.105,.016,.125],RJ,RH@giro(0,0,s*-40)))
G+=[bx(tr([.06,.25,-.03]),[.020,.055,.020],GR,RH)]+[bx(tr([-.02+.03*np.sin(i),-.05-.055*i,.13+.065*i]),[.075,.020,.045],BL,RH@giro(0,i*6)) for i in range(5)]
pon('e3',G,'plas',.1,'casita',ao='casa',rad=.06);pon('e3',[bx(tr([s*.066,.085,.091]),[.018,.022,.008],V2,RH) for s in(1,-1)],'luz',0,'ventana')
# ---- cuello
Lc=.50;wc=cuer_('c');G=[]
for i in range(3): pon(('c%d'%(i+1)),[(lambda q:(q[0]*[1,1/Lc,1],q[1],q[2]))(piedra([0,Lc*(.12+.34*i),-.02],[.37-.02*i,.17,.35],[PO,PK,PO][i],100+i,np_=14))],'plas',.12,'cuelP',ao='cuelP')
# ---- cabeza: ceja de losa, nariz de pilar, pomulos, cuernos de estalagmita y melena de musgo
e=Esc(.011);e.caja([0,.10,-.02],[.36,.30,.31],GR,k=.05,rd=.12).caja([0,.235,.245],[.355,.060,.125],G3,k=.012,R=giro(-10),rd=.030).caja([0,.055,.355],[.072,.135,.090],G2,k=.012,R=giro(8),rd=.022).caja([0,-.055,.395],[.094,.045,.080],G2,k=.012,rd=.022)
for s in(1,-1): e.caja([s*.27,-.035,.22],[.105,.085,.115],G2,k=.012,R=giro(0,s*26,s*10),rd=.030).caja([s*.355,.05,.05],[.075,.20,.15],G3,k=.012,R=giro(0,0,s*-6),rd=.030);e.elip([s*.165,.095,.315],[.098,.078,.090],G4,k=.010).resta();e.elip([s*.040,-.080,.465],[.022,.016,.030],NE,k=.004).resta();e.cap([[s*.20,.30,.32],[s*.24,.20,.37],[s*.20,.17,.38]],[.012,.014,.008],NE,k=.006).resta()
V,F_,C,N=sdf(e,6400,None,.008);q=ruido3(V,6,2);C=np.where((np.abs(q)<.014)[:,None],C*.6,np.where((q>.24)[:,None],C*1.10,C));pon('cab',(V,F_,np.clip(C,0,1)),'plas',.14,'caraP',ao='cab',rad=.12)
G=[]
for s in(1,-1):
    P_=spl([[s*.31,.30,-.05],[s*.47,.42,-.08],[s*.52,.60,-.05],[s*.44,.80,.02]],7)
    for i in range(6): G.append(piedra(P_[i],[.112-.015*i,.095-.008*i,.105-.014*i],[PO,PK][i%2],120+i,np_=11,n=9,m=13,est=9))
    G.append(pua(P_[5],P_[6]+[0,.05,0],.045,G2,k2=BL))
pon('cab',G,'plas',.12,'cuernoP',ao='cab');G=musgo([0,.42,-.06],(.40,.36),.12,10,40,.20)
for i in range(13): x=-.345+i*.0575;l=.075+.040*(i%3)+(.13 if i in(0,12) else .05 if i in(1,11) else 0);G.append(tb([[x*.9,.44,.18],[x,.40,.345],[x*1.02,.33-l*.35,.392],[x*1.0,.33-l,.375]],lambda t,q_:.050*(1-t)**.55*(1+.16*np.sin(t*26))+.004,[MU,M2,M3,M2][i%4],13,7))
for s in(1,-1): G+=[tb([[s*.36,.36,.02-.12*i],[s*.43,.20,.04-.13*i],[s*.40,.02-.05*i,.02-.14*i]],lambda t,q_:.055*(1-t)**.6*(1+.16*np.sin(t*22))+.004,[MU,M3,M2][i],12,7) for i in range(3)]
pon('cab',G,'plas',.08,'melenaP',ao='melP',rad=.1)
f0=np.array([.20,.515,.12]);pon('cab',[tb([f0,f0+[.01,.08,.02],f0+[.03,.15,.05]],.013,M3,7,6)]+[el(f0+np.array([.03,.155,.05])+[np.sin(a)*.058,.008,np.cos(a)*.058],[.040,.014,.040],'#ffffff',giro(-18*np.cos(a),0,18*np.sin(a)),6,9) for a in np.arange(7)*2*PI_/7]+[el(f0+[.03,.170,.05],[.034,.024,.034],VE,None,7,10)],'plas',.1,'florP',ao='flor',cerrado=True)
pon('cab',[runa([[s*.30,.02,.330],[s*.255,-.02,.350],[s*.275,-.07,.335],[s*.225,-.10,.345]],.014) for s in(1,-1)]+[runa([[-.05,.30,.375],[0,.255,.385],[.05,.30,.375]],.013),runa([[0,.345,.37],[0,.30,.38]],.012)],'luz',0,'runaC')
ojosJ((.165,.080,.296),(.100,.062,.062),dict(luz=('#f08a1c','#ffd24a','#fffce0'),cuenca='#2a1c2c',iris='#fff',inc=10,parp=G3,parp2=GR,tam=.86,ab=.16,gira=12))
for s,q in((1,'R'),(-1,'L')): pon('ce'+q,[bx([s*.175,.178,.375],[.128,.036,.050],'#6e667a',giro(0,s*12,s*13),.25),bx([s*.185,.205,.365],[.110,.022,.040],MU,giro(0,s*12,s*13),.4)],'plas',.12,'cejaP',ao='cej')
e=Esc(.010);e.caja([0,-.115,.12],[.275,.105,.20],GR,k=.02,R=giro(6),rd=.04).caja([0,-.14,.27],[.17,.085,.10],G2,k=.012,rd=.03).elip([0,.0,.17],[.215,.045,.17],G4,k=.010).resta();V,F_,C,N=sdf(e,1500,None,.008);C=np.where((np.abs(ruido3(V,6,9))<.016)[:,None],C*.6,C);pon('man',(V,F_,C),'plas',.12,'mandP',ao='manP');pon('man',[bx([i*.066,.010,.300-.012*abs(i)],[.029,.045+(.018 if abs(i)==3 else .006*(i%2)),.030],'#ece4d4' if i%2 else '#d8ccb8',giro(0,i*5,(-1)**i*3),.2) for i in range(-3,4)],'plas',.3,'dientP',ao='manP');pon('man',[el([0,-.028,.13],[.18,.016,.13],LU,None,6,12)],'luz',0,'bocaP')
G=[]
for i in range(11): x=(i-5)*.050;k_=1-abs(i-5)/7;l=.20+.34*k_+(.05 if i%2 else 0);G.append(tb([[x,-.17,.30-.10*(abs(i-5)/5)**2],[x*1.06,-.19-l*.35,.36-.10*(abs(i-5)/5)**2],[x*.9,-.19-l*.75,.34-.06*(abs(i-5)/5)],[x*.6,-.19-l,.27]],lambda t,q_:.056*(1-t)**.55*(1+.16*np.sin(t*24+i))+.004,[MU,M2,M3][i%3],15,7))
pon('man',G,'plas',.08,'barbaP',ao='barP',rad=.1)
# ---- brazos: cadena de penascos unidos por magma de ambar
def brazoP(s,q):
    La=1.58;T=[.37,.38,.31,.27,.31,.35,.31,.27];fy=lambda g:(g[0]*np.array([1,1/La,1]),g[1],g[2])
    for i in range(8):
        y=La*i/7;G=[piedra([0,y,0],[T[i],.165 if i<7 else .12,T[i]*.94],[PK,PC,PO][i%3],140+i+10*(s>0),giro(0,i*47),np_=14,n=13,m=20,est=7,mus=None)]
        for j in range(2): a=i*2.3+j*2.6;G.append(piedra([np.sin(a)*T[i]*.78,y+.05*(-1)**j,np.cos(a)*T[i]*.74],[T[i]*.42,.12,T[i]*.42],[PC,PO,PK][(i+j)%3],170+i*2+j,np_=11,n=9,m=14))
        pon(f'b{q}{i}',[fy(g) for g in G],'plas',.12,'brazoP',ao=f'bra{q}{i}')
        if i in(1,2,5): pon(f'b{q}{i}',[fy(g) for g in musgo([0,y,0],(.01,.01),.01,1,i)][:0]+[fy(((g[0]-[0,y,0])@giro(-90).T+[0,y+.0,-T[i]*.72],g[1],g[2])) for g in musgo([0,y,0],(.22,.17),.08,9,50+i,.10)],'plas',.08,'musBr',ao=f'mbr{q}{i}')
    w=cuer_('b'+q)
    pon(w,[(lambda g:(g[0],g[1],g[2]))(to([0,La*(i+.5)/7,0],[(-.10,.18),(-.05,.205),(.05,.205),(.10,.18)],VE if i%2 else LU,(0,1,0),14)) for i in range(7)],'luz',0,'magmaP',L_=La)
    pon(w,rama([[s*.30,La*.12,-.16],[s*.34,La*.28,-.20],[s*.10,La*.40,-.36],[-s*.22,La*.56,-.26],[-s*.32,La*.72,-.10]],.020,3,60+int(s)),'pelo',None,'hiedB',L_=La,ao='hieB'+q,cerrado=False)
    pon(w,[to([0,La*.915,0],[(-.055,.30),(-.05,.325),(.05,.320),(.055,.29)],'#a8785a',(0,1,0),20)]+[el([np.cos(t)*.325,La*.915,np.sin(t)*.325],[.034,.034,.034],CR,None,6,8) for t in np.arange(7)*2*PI_/7],'metal',None,'arnesP',L_=La,ao=f'bra{q}6');r=1.2
    # mano de sillares con nudillos y musgo
    def palma(e,s_): e.caja([0,.0,.155*r],[.275*r,.150*r,.225*r],GR,k=.03,rd=.055).caja([0,.13*r,.13*r],[.20*r,.055*r,.15*r],G3,k=.014,R=giro(0,9),rd=.03).elip([0,.0,-.03],[.24,.21,.16],GR,k=.06)
    def dedo(e,i,x,z,L,s_): k_=[G2,GR,G2,'#9c949c'][i%4];e.caja([x,.012*r,z+L*.21],[.066*r,.088*r,L*.235],k_,k=.008,R=giro(0,0,(i-1.5)*3),rd=.024).caja([x,.0,z+L*.71],[.062*r,.080*r,L*.265],GR if i%2 else '#9c949c',k=.008,R=giro(3,0,(1.5-i)*4),rd=.024);e.caja([x,.095*r,z+L*.05],[.054*r,.035*r,.060*r],G3,k=.010,rd=.018)
    def pulg(e,a,b,s_): e.caja([-s_*.27*r,-.03,.17*r],[.085*r,.090*r,.125*r],G2,k=.020,R=giro(0,-s_*24),rd=.03).caja([-s_*.345*r,-.04,.35*r],[.070*r,.080*r,.105*r],GR,k=.008,R=giro(0,-s_*12),rd=.026)
    def colp(V,N,C): q_=ruido3(V,6,70+int(s));C=np.where((np.abs(q_)<.014)[:,None],C*.6,np.where((q_>.22)[:,None],C*1.10,C));return np.clip(np.where(((N[:,1]>.75)&(ruido3(V,8,5)>.14))[:,None],hx(MU),C),0,1)
    manoJ('m',q,palma,dedo,pulg,4200,colp,mat='plas',res=.0135,filo=.008,gl=.12)
    pon('m'+q,musgo([s*.02,.20*r,.07*r],(.21*r,.15*r),.065,9,80+int(s),.13),'plas',.08,'musM',ao='musM'+q);pon('m'+q,[runa([[-.15,.192*r,.30*r],[-.05,.20*r,.24*r],[.04,.20*r,.31*r],[.14,.19*r,.25*r]],.019)],'luz',0,'runaM')
two(brazoP)
for i in range(5): r=.20+(i%3)*.06;G=[piedra([0,0,0],[r,r*.86,r*.94],[PK,PO,PC][i%3],200+i,np_=14,n=13,m=20,mus=MS if i%2 else None)];pon(f'o{i}',G,'plas',.12,'orbP');pon(f'o{i}',[runa([[-r*.5,-.04,r*.80],[-r*.15,.06,r*.95],[r*.1,-.03,r*.95],[r*.45,.05,r*.82]],.018)]+[el([0,-r*.74,0],[r*.26,r*.22,r*.26],LU,None,7,10)],'luz',0,'orbL')
for i in(1,3): r=.20+(i%3)*.06;pon(f'o{i}',musgo([0,r*.80,0],(r*.62,r*.58),.05,8,90+i,.13),'plas',.08,'orbM')
# ---- fases: cristales de hombros y corona; lanzas de ambar y corazon desbocado
for x in HJ['ex']:
    n=x['n'];o=h0(n);G=[]
    if x['par']=='e3':
        s=1 if o[0]>0 else -1
        for i,(dx,dz,h,r,a) in enumerate(((0,.02,.78,.120,.02),(.19,-.04,.54,.092,.30),(-.19,.0,.50,.086,-.26),(.06,.16,.38,.078,.10),(.30,.08,.30,.060,.55),(-.10,-.16,.44,.07,-.12))): b=np.array([s*.90+dx,1.80,-.02+dz]);G.append(gema(b,b+np.array([np.sin(a)*h,np.cos(a)*h,dz*.6]),r,CR if i%2 else '#a0f4e0',C2))
        pon(n,G,'brillo',.95,'crisH',ao='f1')
    elif x['par']=='cab':
        for i in range(7): a=(i-3)*.20;b=np.array([(i-3)*.105,.46-.012*(i-3)**2,-.10]);h=.26+(.14 if i%2 else .02)+(.20 if i==3 else 0);G.append(gema(b,b+np.array([np.sin(a)*h,np.cos(a)*h,-.08]),.068,CR if i%2 else '#a0f4e0',C2))
        pon(n,G,'brillo',.95,'crisC',ao='f1')
    elif x['par']=='e2':
        pon(n,[el([0,.92,.74],[.30,.32,.13],LU,None,10,20),el([0,.92,.82],[.22,.235,.12],VE,None,10,18),el([0,.92,.88],[.13,.14,.10],V2,None,9,16)]+[runa([[np.sin(a)*.30,.92+np.cos(a)*.32,.80],[np.sin(a+.15)*.42,.92+np.cos(a+.15)*.44,.80],[np.sin(a-.05)*.56,.92+np.cos(a-.05)*.54,.74]],.026,LU) for a in np.arange(8)*PI_/4+.2],'luz',0,'nucleoP')
        for i in range(8): a=i/8*2*PI_;G.append(piedra([np.sin(a)*.38,.92+np.cos(a)*.40,.82],[.105,.10,.11],[PO,PK][i%2],220+i,giro(0,0,-np.degrees(a)),np_=11,n=9,m=13))
        pon(n,G,'plas',.12,'anilloP',ao='f2')
    else: pon(n,[(lambda g:(g[0]*np.array([1,1,1]),g[1],g[2]))(gema([x_,.2857+dy,-.24],[x_*2.0,.2857+dy*2,-.24-h],r,k,V2)) for x_,dy,h,r,k in((-.12,.02,.46,.075,LU),(.13,.01,.40,.070,VE),(0,-.02,.62,.095,VE),(.02,.06,.34,.06,LU))],'luz',0,'lanzaP')
