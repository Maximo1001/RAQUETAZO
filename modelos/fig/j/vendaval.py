MO,M2,M3,M4,OR,O2,O3,CR,C2,C3,NE,N2,RY,R2,CE,C_E,PI,P2,LI='#4c40a4','#2c2470','#7466d4','#1a1548','#eca83a','#b8741e','#ffd87a','#fff2d4','#e4cc9c','#fffaf0','#120e2c','#241c50','#ffe14a','#fff8b0','#7af0ff','#2aa8d8','#e8963a','#a85c20','#a898f0'
rg=np.random.default_rng(8)
def pl2(p,d,up,l,w,k,pt=None,pt2=None,curva=.12,m=9): return pluJ(np.asarray(p,float),np.asarray(d,float),np.asarray(up,float),l,w,k,pt=pt or k,curva=curva,tp=.68,m=m)
cpl=lambda P_:np.where((ruido3(P_,6,3)>.20)[:,None],hx(M3),np.where((ruido3(P_,6,8)>.22)[:,None],hx(M2),hx(MO)))
ccr=lambda P_:np.where((ruido3(P_,7,3)>.22)[:,None],hx(C3),np.where((ruido3(P_,7,8)>.20)[:,None],hx(C2),hx(CR)))
def cpe(P_):
    x=np.abs(P_[:,0]);u=((P_[:,1]+.45*x)*3.4)%1;q=ruido3(P_,7,3)
    return np.where((u<.20)[:,None],hx(OR),np.where((u<.34)[:,None],hx('#c89048'),np.where((q>.2)[:,None],hx('#fff0c8'),np.where((q<-.2)[:,None],hx('#e8cc94'),hx('#f6e0b0')))))
# ---- cuerpo: pecho hinchado de plumas crema en abanico, lomo morado, collar de guias doradas
e=Esc(.020);e.cap([[0,.26,-.10],[0,.55,-.02],[0,.95,.03],[0,1.35,.03],[0,1.66,.06]],[.30,.54,.70,.68,.36],MO,k=.1,n=18,plano=((0,0,1),.94)).elip([0,1.12,.22],[.58,.46,.52],CR,k=.12)
for s in(1,-1): e.elip([s*.56,1.36,-.04],[.32,.28,.32],MO,k=.10).elip([s*.30,.42,.06],[.24,.26,.26],MO,k=.10)
V,F_,C,N=sdf(e,4200,None,.03);pe=(V[:,2]>.06+.45*np.abs(V[:,0])**1.6)&(N[:,2]>.05)&(V[:,1]<1.62);C[:]=hx(MO);C[pe]=hx('#dcb878');pon(COL,(V,F_,C),'pelo',None,'cuerpoV',ao='tor',rad=.25)
fp=lambda q:(q[:,2]>.10+.45*np.abs(q[:,0])**1.6)&(q[:,1]<1.60)
pon(COL,esca(V,F_,N,lambda q:fp(q)&(N[:,2]>.0),lambda q:.185-.05*np.clip(q[:,1]-.6,0,1),lambda P_:np.column_stack([P_[:,0]*.35,-np.ones(len(P_)),.0*P_[:,0]]),cpe,n=560,s=1,forma=(1.15,1.45),alza=.24,sep=.58),'pelo',None,'plumaP',ao='tor')
pon(COL,esca(V,F_,N,lambda q:~fp(q),.170,lambda P_:np.column_stack([P_[:,0]*.35,-np.ones(len(P_)),-.3*np.ones(len(P_))]),cpl,n=520,s=2,forma=(1.0,1.6),alza=.26,sep=.72),'pelo',None,'plumaL',ao='tor')
G=[]
for s in(1,-1):
    for j in range(2):
        for i in range(8): a=.35+i*.20;p=np.array([s*np.sin(a)*(.50+.04*j),1.60-.05*j-.02*i,np.cos(a)*.42+.05]);G.append(pl2(p,[s*np.sin(a)*.9,-.85+.25*j,np.cos(a)*.75],[s*np.sin(a)*.5,.6,np.cos(a)*.5],.36-.05*j,.060,[OR,O3,OR][(i+j)%3],NE if j==0 else M4,curva=.22))
v,f,c=plus(G);pon(COL,(v,f,c),'pelo',None,'golaV',ao='gol',rad=.10,cerrado=False)
# ---- cola de cinco plumas con ojo de rayo
for i in range(5):
    w=cuer_(f'cola{i}_');L0=1.55-abs(i-2)*.16;ys=np.linspace(0,L0,26);V_=[];C_=[]
    for y in ys:
        t=y/L0;wd=.03+.165*np.sin(PI_*np.clip(t*.80+.14,0,1))**.9*(1 if t<.93 else max(.05,(1-t)/.07));
        for u in np.linspace(-1,1,9): V_.append([u*wd,y-.05*abs(u)*(t>.2),.022*(1-u*u)]);k=hx(NE) if t>.93 else hx(OR if i%2 else MO);d=np.hypot(u*wd/.085,(t-.80)/.085);k=hx(NE) if d<.42 else hx(CE) if d<.72 else hx(R2) if d<1. else hx(M2) if (d<1.3) else (hx(O3) if i%2 else hx(M3)) if abs(((t*17+abs(u)*1.3)%1)-.5)<.15 else k;C_.append(k)
    V_=np.array(V_);ff=[(a*9+b,a*9+b+1,(a+1)*9+b+1,(a+1)*9+b) for a in range(25) for b in range(8)];nn=normales(V_,ff);ff=ff if nn[:,2].mean()>0 else [q[::-1] for q in ff];M_=len(V_);C_=np.array(C_);pon(w,[(np.concatenate([V_,V_-[0,0,.014]]),ff+[tuple(x+M_ for x in q[::-1]) for q in ff],np.concatenate([C_,C_*.8]))],'pelo',None,'colaV',L_=L0,ao='colv',cerrado=False);pon(w,[tb([[0,0,.022],[0,L0*.5,.034],[0,L0*.92,.026]],lambda t,q:.022*(1.1-t),CR,14,7)],'plas',.5,'raquisV',L_=L0,ao='colv')
    G=[pl2([s*.03,.10+.13*j,.02],[s*.55,.85,.10],[0,.0,1],.24,.040,[M3,OR][(i+j)%2],LI,curva=.1,m=7) for s in(1,-1) for j in range(4)];v,f,c=plus(G);pon(w,(v,f,c),'pelo',None,'colaV2',L_=L0,ao='colv',cerrado=False)
# ---- cuello con gorguera de plumas en capas
Lc=.75;wc=cuer_('c');RC=tab([.42,.37,.335,.325,.325]);v,f,t,a=tubo([[0,y,0] for y in np.linspace(0,Lc,14)],lambda t,q:RC(t),up=(0,0,1),m=22);pon(wc,(v,f,MO),'pelo',None,'cuelloV',L_=Lc,ao='cue');G=[]
for k in range(5):
    for i in range(16): a=(i+.5*(k%2))/16*2*PI_;y=Lc*(.98-.19*k);r=RC(y/Lc);o=np.array([np.sin(a),0,np.cos(a)]);G.append(pl2([o[0]*r*.96,y,o[2]*r*.96],o*.55+[0,-1,0],o+[0,.4,0],.27+.03*k,.060,[OR,CR,M3,MO,M2][k] if i%2 else [O3,C2,MO,M2,M3][k],[NE,OR,LI,M4,LI][k],curva=.14))
v,f,c=plus(G);pon(wc,(v,f,c),'pelo',None,'gorguV',L_=Lc,ao='cue',cerrado=False,rad=.08)
# ---- cabeza de aguila: ceño oseo, pico ganchudo de dos tonos con cera, mejillas, rayos-cuerno
e=Esc(.0095);e.elip([0,.08,.02],[.31,.29,.33],MO,k=.03).elip([0,.0,.15],[.27,.21,.23],CR,k=.04)
for s in(1,-1): e.cap([[s*.05,.19,.34],[s*.17,.245,.30],[s*.29,.215,.10]],[.045,.062,.040],M2,k=.03).elip([s*.21,-.03,.14],[.12,.13,.15],CR,k=.05);e.elip([s*.170,.130,.290],[.088,.080,.070],MO,k=.012).resta()
V,F_,C,N=sdf(e,5000,None,.012);an_=(np.hypot((np.abs(V[:,0])-.17)/.125,(V[:,1]-.12)/.105)<1)&(V[:,2]>.16);C[an_&(np.abs(C-hx(M2)).sum(1)>.2)]=hx(NE);pon('cab',(V,F_,C),'pelo',None,'craneoV',ao='cab',rad=.12)
pon('cab',esca(V,F_,N,lambda q:((q[:,2]<.24)&(q[:,1]>-.10)&(np.abs(q[:,0])+.4*q[:,2]>.05)),.085,lambda P_:np.column_stack([P_[:,0]*.5,.1*np.ones(len(P_)),-np.ones(len(P_))]),lambda P_:np.where((P_[:,1]<.02)[:,None],ccr(P_),cpl(P_)),n=300,s=5,forma=(.85,1.9),alza=.26),'pelo',None,'plumaC',ao='cab')
pk=Esc(.0085);pk.cap([[0,.06,.24],[0,.085,.42],[0,.055,.58],[0,-.05,.71],[0,-.18,.755],[0,-.30,.735]],[.165,.150,.128,.092,.052,.012],OR,k=.03,n=24,plano=((1,0,0),.82));pk.cap([[0,.21,.30],[0,.20,.46],[0,.13,.62]],[.030,.030,.022],O3,k=.03);pk.elip([0,.06,.26],[.165,.135,.09],RY,k=.02)
for s in(1,-1): pk.elip([s*.082,.125,.375],[.020,.018,.036],NE,k=.006).resta();pk.cap([[s*.125,-.02,.28],[s*.105,-.045,.48],[s*.05,-.12,.62]],[.020,.018,.010],O2,k=.012)
pk.cap([[0,-.075,.20],[0,-.075,.56]],[.12,.05],'#7a1c34',k=.012,plano=((0,1,0),.5)).resta();V,F_,C,N=sdf(pk,3200,None,.010);C[V[:,1]<-.13]=hx(P2);C[V[:,1]<-.22]=hx(NE);pon('cab',(V,F_,C),'brillo',.85,'picoV',ao='pic',rad=.10)
G=[]
for s in(1,-1):
    for i in range(7): G.append(pl2([s*(.27-.01*i),.13-.055*i,.04-.02*i],[s*(.75-.04*i),.18-.16*i,-.75],[s*.6,.3,.4],.30-.012*i,.052,[OR,MO,M3][i%3],[NE,LI,NE][i%3],curva=.10))
    G+=[pl2([s*(.06+.05*i),.33-.02*i,.10-.05*i],[s*(.25+.2*i),.85,-.65],[0,.4,.9],.28,.045,[M3,MO,OR][i%3],LI,curva=.18) for i in range(4)]
v,f,c=plus(G);pon('cab',(v,f,c),'pelo',None,'mejiV',ao='mej',cerrado=False,rad=.08)
def rayo(L,w,g=.05,k=RY): L=np.array(L,float);n=len(L);return tb(L,lambda t,q:w*(1-t)**.6*np.sqrt(1/((np.cos(q)/1.)**2+(np.sin(q)/(g/w))**2))+.003,lambda t,a_,v:np.where((np.abs(np.cos(a_))>.80)[:,None],hx(R2),hx(k)),n*1,8,(0,0,1))
def zz(P_):
    """quiebra una polilinea en angulos vivos"""
    Q=[]
    for a,b in zip(P_[:-1],P_[1:]): a,b=np.array(a,float),np.array(b,float);Q+=[a,a*.5+b*.5]
    return np.array(Q+[P_[-1]],float)
pon('cab',[rayo(zz([[s*.13,.30,.0],[s*.27,.50,-.10],[s*.21,.58,-.16],[s*.40,.80,-.24],[s*.34,.87,-.30],[s*.56,1.16,-.38]]),.095,.050) for s in(1,-1)],'luz',0,'rayoC')
ojosJ((.168,.130,.275),(.086,.086,.080),dict(blanco='#fff0a0',iris='#f08a1c',iris2='#fff05a',pup='#120a18',raja=0,parp=M2,parp2=CR,tam=.78,ab=.34,gira=20,ceja=NE,cejap=[(1.9,1.45,-.55),(.9,1.30,.40),(-.4,.92,.95),(-1.45,.35,.98)]))
e=Esc(.0085);e.cap([[0,-.01,.02],[0,-.035,.20],[0,-.075,.36],[0,-.10,.42]],[.120,.098,.055,.014],P2,k=.02,n=12,plano=((0,1,0),.62));e.elip([0,.03,.20],[.075,.030,.17],'#7a1c34',k=.010).resta();V,F_,C,N=sdf(e,900,None);pon('man',(V,F_,C),'brillo',.7,'picoI',ao='pici');pon('man',[tb([[0,-.01,.05],[0,.012,.18],[0,.018,.30]],lambda t,q:(.050-.03*t)*np.sqrt(1/((np.cos(q)/.4)**2+np.sin(q)**2)),'#e8607a',10,10,(0,1,0))],'brillo',.8,'lengV',ao='pici')
for i in range(3):
    w=cuer_(f'cr{i}_');L0=.62-abs(i-1)*.10;G=[pl2([0,0,0],[0,1,0],[1,0,0] if 0 else [0,0,1],L0*1.02,.090,[M3,OR,M3][i],NE,curva=.02,m=11)]+[pl2([sg*.01,.05+.10*j,.01],[sg*.45,.9,0],[0,0,1],.24,.032,[LI,O3][(i+j)%2],CE,curva=.06,m=7) for sg in(1,-1) for j in range(3)];v,f,c=plus(G);pon(w,(v,f,c),'pelo',None,'cresV',L_=L0,ao='crv',cerrado=False)
# ---- alas: brazo emplumado, guias primarias y coberteras en tres capas; "mano" con seis guias
def alaV(s,q):
    La=1.80;w=cuer_('b'+q);RB=tab([.26,.26,.22,.17,.145,.145,.125,.105]);v,f,t,a=tubo([[0,y,0] for y in np.linspace(0,La,26)],lambda t,q_:RB(t),up=(0,0,1),m=16);n0=normales(v,f);pon(w,(v,f,MO),'pelo',None,'brazoV',L_=La,ao='alb'+q);pon(w,esca(v,f,n0,lambda q_:q_[:,2]>-.12,.130,lambda P_:np.tile([s*.6,1.,0],(len(P_),1)),cpl,n=230,s=20,forma=(.9,1.7),alza=.24,sep=.68),'pelo',None,'plumB',L_=La,ao='alb'+q)
    for cap_,(n,Lf,wd,zz_,k1,k2,pt,y0,y1) in enumerate(((15,tab([.62,.92,1.10,1.20,1.24]),.085,-.085,OR,O3,M2,.04,1.72),(15,tab([.44,.62,.70,.74,.74]),.078,-.035,CR,C2,OR,.06,1.72),(17,tab([.30,.40,.44,.46,.46]),.066,.015,MO,M3,LI,.04,1.74))):
        G=[]
        for i in range(n): u=i/(n-1);y=y0+(y1-y0)*u;L=Lf(u);G.append(pl2([s*.05,y,zz_+.006*(i%2)],[s*1.,-.10+.34*u,-.03],[0,0,1],L,wd,k1 if i%2 else k2,pt,curva=.05,m=11 if cap_==0 else 9))
        v_,f_,c_=plus(G);pon(w,(v_,f_,c_),'pelo',None,f'guia{cap_}',L_=La,ao='ala'+q+str(cap_),cerrado=False,rad=.10)
    pon(w,[to([0,1.30,0],[(-.05,.16),(-.045,.180),(.045,.175),(.05,.155)],OR,(0,1,0),22)]+[el([np.cos(t)*.178,1.30,np.sin(t)*.178],[.028]*3,CE,None,6,9) for t in np.arange(7)*2*PI_/7],'metal',None,'aroV',L_=La,ao='alb'+q)
    e=Esc(.012);e.elip([0,.0,.03],[.17,.085,.20],MO,k=.03);V,F_,C,N=sdf(e,700,None);pon('m'+q,(V,F_,C),'pelo',None,'munV',ao='mun'+q);pon('m'+q,esca(V,F_,N,1.,.10,lambda P_:np.tile([0,.1,1.],(len(P_),1)),cpl,n=60,s=30,forma=(.9,1.8)),'pelo',None,'munP',ao='mun'+q);i=0
    while f'm{q}{i}a' in BN:
        a,b=h0(f'm{q}{i}a'),h0(f'm{q}{i}b');L=(b[2]-a[2])/.48;x=a[0];n1,n2=ix(f'm{q}{i}a'),ix(f'm{q}{i}b')
        def wf_(V,a=a,L=L,n1=n1,n2=n2): return np.full(len(V),n1),np.full(len(V),n2),np.clip(((V[:,2]-a[2])/L-.34)/.28,0,1)
        G=[pl2([x,.0,a[2]-.08],[x*.12,0,1],[0,1,0],L*1.12,.105,OR if i%2 else CR,M2,curva=.05,m=13),pl2([x*.95,.022,a[2]-.08],[x*.12,0,1],[0,1,0],L*.62,.085,M3 if i%2 else MO,LI,curva=.05,m=9)];v_,f_,c_=plus(G);pon(wf_,(v_,f_,c_),'pelo',None,'dedoV',ao='ded'+q,cerrado=False);i+=1
    # patas y garras
    wp=cuer_('p'+q);Lp=.62;pon(wp,[tb([[0,0,0],[0,Lp*.5,0],[0,Lp,0]],[.25,.21,.13,.080,.075],lambda t,a_,v:np.where((t<.45)[:,None],hx(MO),np.where((np.abs(((t*20)%1)-.5)<.18)[:,None],hx(P2),hx(PI))),22,14)],'plas',.4,'pataV',L_=Lp,ao='pat'+q);G=[]
    for k in range(3):
        for i in range(10): a=(i+.5*(k%2))/10*2*PI_;y=Lp*(.02+.16*k);r=[.24,.21,.16][k];o=np.array([np.sin(a),0,np.cos(a)]);G.append(pl2(o*r*.95+[0,y,0],o*.30+[0,1,0],o,.25,.055,[MO,M3,CR][k] if i%2 else [M2,MO,C2][k],[LI,OR,NE][k],curva=-.08))
    v_,f_,c_=plus(G);pon(wp,(v_,f_,c_),'pelo',None,'calzV',L_=Lp,ao='pat'+q,cerrado=False)
    e=Esc(.0095);e.elip([0,0,.03],[.095,.065,.115],PI,k=.03)
    for i in(-1,0,1): e.cap([[i*.045,0,.07],[i*.14,.035,.24],[i*.18,-.03,.37]],[.055,.056,.040],PI,k=.02,n=8);[e.elip([i*(.07+.045*j),.045-.012*j,.13+.08*j],[.040,.020,.030],O3,k=.008) for j in range(3)]
    e.cap([[0,0,0],[0,.005,-.13],[0,-.05,-.22]],[.055,.046,.032],PI,k=.02,n=8);V,F_,C,N=sdf(e,1300,None,.008);pon('z'+q,(V,F_,C),'brillo',.6,'garrV',ao='gar'+q);pon('z'+q,[pua([i*.178,-.01,.34],[i*.195,-.20,.47],.046,NE,(0,.05,.04),k2='#5a5478',n=11) for i in(-1,0,1)]+[pua([0,-.03,-.19],[0,-.19,-.28],.038,NE,(0,.02,-.03),k2='#5a5478')],'plas',.9,'unaV',ao='gar'+q)
    # alas de luz (fase 2)
    ww=cuer_('w'+q);Lw=1.35;pon(ww,[tb([[0,y,0] for y in np.linspace(0,Lw,6)],[.13,.12,.10,.07],'#8a7ee8',18,12)],'luz',0,'aluzB',L_=Lw);G=[pl2([s*.03,.06+.095*i*Lw/1.0*.98,-.03+.01*(i%2)],[s*1.,.08+.02*i,-.02],[0,0,1],tab([.55,.90,1.15,1.10])(i/12),.080,'#a898f4' if i%2 else '#ccc0ff',R2,curva=.05,m=11) for i in range(13)];v_,f_,c_=plus(G);pon(ww,(v_,f_,c_),'luz',0,'aluz',L_=Lw,cerrado=False)
two(alaV)
# ---- fases: collar de trueno con placas, rayos en las alas, corona de tormenta
for x in HJ['ex']:
    n=x['n'];o=h0(n);s=1 if o[0]>.01 else -1 if o[0]<-.01 else 0
    if x['par']=='e3':
        G=[to([0,1.58,.05],[(-.07,.46),(-.05,.51),(-.01,.545),(.02,.535),(.05,.49),(.065,.44)],OR,(0,1,0),40)]+[tb([[np.sin(t)*.545,1.58+dy,.05+np.cos(t)*.545] for t in np.linspace(0,2*PI_,41)],.012,O2,41,6,(0,1,0),False) for dy in(-.035,.035)];K_=[]
        for i in range(-3,4): a=i*.30;p=np.array([np.sin(a)*.56,1.46,.05+np.cos(a)*.56]);R=giro(0,np.degrees(a));h=.20-.02*abs(i);v,f=placa(np.zeros(3),[(0,.07),(.075,.04),(.055,-h*.55),(0,-h),(-.055,-h*.55),(-.075,.04)],.035);v=np.column_stack([v[:,0],v[:,2],-v[:,1]]);G.append((v@R.T+p,f,OR));K_.append(el(p+R@np.array([0,-.03,.024]),[.034,.052,.022],CE,R,8,12))
        pon(n,G,'metal',None,'collarV',ao='f1');pon(n,K_,'luz',0,'gemasV')
    elif x['par']=='e2': pon(n,[rayo(zz([[s*.60,1.56,.32],[s*.98,1.42,.42],[s*.74,1.28,.48],[s*1.14,1.02,.52],[s*.86,.92,.54],[s*1.18,.54,.48]]),.075,.035)],'luz',0,'rayoA')
    else:
        G=[to([0,.36,-.02],[(-.04,.31),(-.02,.345),(.03,.350),(.05,.31)],OR,(0,1,0),32)];K_=[]
        for i in range(9): a=-1.8+i*.45;b=np.array([np.sin(a)*.32,.37,np.cos(a)*.32-.02]);c=np.array([np.sin(a)*.44,.64+(0 if i%2 else .16),np.cos(a)*.42-.04]);(K_ if i%2 else G).append(pua(b,c,.060,CE if i%2 else OR,(np.sin(a)*.05,0,np.cos(a)*.05),k2='#ffffff' if i%2 else O3,n=12))
        pon(n,G,'metal',None,'coronaV',ao='f2');pon(n,K_,'luz',0,'coronaL')
