# Vendaval, el Pajaro del Trueno, desde cero: rapaz de tormenta. Manto y espiral de nubes, rayo encendido en el pecho, guias como cuchillas con filo electrico.
sin,cos=np.sin,np.cos;A3=lambda *a:np.array(a,float)
IN,I2,I3,I4,NE='#3b3aa8','#262478','#5a68dc','#8fa6ff','#15133f';HI,H2='#dfeaff','#a8bcf4';AM,A2,OR,O2,O3='#ffe14a','#fff7b0','#f2ae3a','#b56c1c','#ffd98a';NU,N1,N2_='#f6f7ff','#b9c0f0','#6a6cc4'
rg=np.random.default_rng(8)
# ---- la cabeza crece alrededor del eje de los parpados
KH=1.42;PH=A3(0,.13,.28);_pon=pon;CAB_=('cab','pu','pa','pb','ceR','ceL','man')
def pon(w,L,*a,_k=None,**k):
    if (isinstance(w,str) and w in CAB_) or _k: L=[((np.asarray(v,float)-PH)*KH+PH,f,c) for v,f,c in ([L] if isinstance(L,tuple) else L)]
    return _pon(w,L,*a,**k)
globals()['pon']=pon
def plu(p,d,up,l,w,c,punta=None,banda=None,curva=.10,cb=.70,cp=.78,som=.80,ancho=.45,dos=True,g=.10):
    """pluma limpia: dos mitades (clara y oscura), banda y punta de color con bordes nitidos"""
    p,d=np.asarray(p,float),nor(np.asarray(d,float));up=np.asarray(up,float);up=nor(up-d*(up@d));s=np.cross(up,d);e=.004;T=[0,.18,ancho,cb-e,cb+e,cp-e,cp+e,.92,1.];CC=[c,c,c,c,banda or c,banda or c,punta or banda or c,punta or banda or c,punta or banda or c];pr=lambda t:(.40+.60*np.sin(PI_*min(.5,t/ancho*.5)))*(1. if t<=ancho else max(0,1-((t-ancho)/(1-ancho))**2.3)**.62);V=[];C=[];F=[]
    for sg,k in((1,1.),(-1,som)):
        b=len(V)
        for t,q in zip(T,CC):
            m=p+d*l*t-up*curva*l*t*t;V+=[m+up*w*g*(1-t*.6),m+s*sg*w*pr(t)-up*w*.18];C+=[hx(q)*k]*2
        F+=[(b+2*i,b+2*i+1,b+2*i+3,b+2*i+2)[::(1 if sg>0 else -1)] for i in range(len(T)-1)]
    V,C=np.array(V),np.clip(np.array(C),0,1);n=normales(V,F)
    if (n@up).mean()<0: F=[q[::-1] for q in F]
    if dos: b=len(V);V=np.concatenate([V,V-up*w*.03]);F=F+[tuple(x+b for x in q[::-1]) for q in F];C=np.concatenate([C,C*.72])
    return V,F,C
def nube(c,r,k=0,s=1.):
    """bola de nube con tres tonos: luz arriba, sombra abajo"""
    v,f=elip([0,0,0],(1,1,1),9,13);r=np.broadcast_to(np.asarray(r,float),3);y=v[:,1]+.25*v[:,2];t=[(NU,N1,N2_),(N1,'#8c92dc','#4c4ca8'),('#8c92dc','#5c5cbc','#34327e')][k];C=np.where((y>.22)[:,None],hx(t[0]),np.where((y>-.38)[:,None],hx(t[1]),hx(t[2])));return v*r+np.asarray(c,float),f,C
def rayo(L,w,g=.6,k=AM,k2=A2):
    """rayo de angulos vivos, plano, que se afila"""
    L=[A3(*q) for q in L];n=len(L);V=[];N_=A3(0,0,1)
    for i,p in enumerate(L):
        a=L[min(i+1,n-1)]-L[max(i-1,0)];a=nor(a);s=nor(np.cross(N_,a));t=i/(n-1);W_=w*(1-t)**.75*(1.15 if i%2 else .85)+.004;V+=[p+s*W_,p+N_*w*g,p-s*W_,p-N_*w*g]
    F=[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(n-1) for j in range(4)]+[(0,1,2,3)];C=np.tile(np.array([hx(k),hx(k2),hx(k),hx(k)]),(n,1));return np.array(V),F,C
BOLT=[(-.10,1.),(.46,1.),(.16,.24),(.50,.24),(-.32,-1.08),(-.04,-.06),(-.42,-.06)]
def junta(L): return une(L)
# ---- cuerpo: quilla de rapaz, ancho de pecho y estrecho de cadera
e=Esc(.020);e.cap([[0,.22,-.10],[0,.52,-.04],[0,.92,.04],[0,1.28,.07],[0,1.62,.04]],[.25,.40,.60,.68,.42],I2,k=.1,n=20,plano=((0,0,1),.96));e.elip([0,1.12,.34],[.44,.44,.42],I2,k=.16)
for s in(1,-1): e.elip([s*.58,1.40,-.04],[.30,.27,.30],I2,k=.12).elip([s*.27,.44,.04],[.23,.27,.25],I2,k=.10)
V,F_,C,N=sdf(e,4200,None,.03);C[:]=hx(I2);pon(COL,(V,F_,C),'tela',None,'cuerpoV',ao='tor',rad=.25);ANG=np.arctan2(V[:,0],V[:,2])
BV=BVHTree.FromPolygons([Vector(q) for q in V],[tuple(int(k) for k in f) for f in F_])
def piel(a,y):
    o=A3(sin(a)*1.6,y,cos(a)*1.6);h=BV.ray_cast(Vector(o),Vector((-sin(a),0,-cos(a))));m=nor(np.array(h[1]));m=m if m@A3(sin(a),0,cos(a))>0 else -m;return np.array(h[0]),m
caer=lambda d,m,k=.14:(lambda q:q-m*(q@m)+m*k)(np.asarray(d,float))
G=[];R_=8
for j in range(R_):   # pecho: hileras limpias, de hielo arriba a indigo abajo
    y=1.56-.150*j;n=9-(j%2)-(1 if j>5 else 0);am=1.12-.05*j
    for i in range(n):
        a=(i-(n-1)/2)/((n-1)/2)*am;p,m=piel(a,y);c,b,t=[(HI,I4,I2),(HI,I4,I2),(HI,I4,I2),(H2,I3,I2),(H2,I3,I2),(I4,I3,NE),(I3,IN,NE),(I3,IN,NE)][j];G.append(plu(p-m*.02,caer([a*.10,-1,0],m),m+A3(0,.28,0),.30-.008*j,.105,c,t,b,curva=-.0,cb=.60,cp=.76))
v,f,c=junta(G);pon(COL,(v,f,c),'tela',None,'pechoV',ao='tor',cerrado=False,rad=.10);G=[]
for j in range(7):   # lomo y flancos
    y=1.52-.165*j;n=13-(j%2)
    for i in range(n): a=1.18+(2*PI_-2.36)*(i+.0)/(n-1);p,m=piel(a if a<PI_ else a-2*PI_,y);G.append(plu(p-m*.02,caer([0,-1,-.05],m),m+A3(0,.28,0),.34,.125,[IN,I2][(i+j)%2],I3,None,curva=-.05,cb=.80,cp=.84))
v,f,c=junta(G);pon(COL,(v,f,c),'tela',None,'lomoV',ao='tor',cerrado=False,rad=.10)
# rayo del pecho: engaste oscuro con canto de oro y corazon encendido
at=A3(0,1.02,.90);Rb=giro(-6,0,0)
def bolt(k,g,c,o,kx=1.): return pl([(x*k*kx,y*k) for x,y in BOLT],g,c,at+Rb@A3(0,0,o),Rb)
pon('e2',[bolt(.40,.05,O2,-.02,1.12)],'metal',None,'boltB',ao='bolt');pon('e2',[bolt(.36,.05,OR,.012,1.06)],'metal',None,'boltO',ao='bolt');pon('e2',[bolt(.29,.05,AM,.040),bolt(.15,.04,A2,.062)],'luz',0,'boltL')
# ---- manto de nubes sobre los hombros y espiral de tormenta a la espalda
G=[];K=[]
for i in range(26):
    a=2*PI_*i/26;fr=cos(a);r=.62+.05*(i%2);G.append(nube([sin(a)*r*1.12,1.53+.05*(i%3)-.10*max(0,fr)+.10*max(0,-fr),fr*r*.80+.04],[.175,.150,.165] if i%2 else [.145,.130,.145],0 if fr>-.2 else 1))
for i in range(18): a=2*PI_*(i+.5)/18;G.append(nube([sin(a)*.47*1.1,1.70+.03*(i%2),cos(a)*.40+.03],[.135,.120,.130],0 if i%3 else 1))
for s in(1,-1): G+=[nube([s*.84,1.50,.02],[.20,.17,.20],0),nube([s*.80,1.62,-.14],[.19,.17,.18],1),nube([s*.74,1.36,.24],[.16,.13,.15],1),nube([s*.92,1.38,.10],[.15,.12,.14],0)]
v,f,c=junta(G);pon(COL,(v,f,c),'tela',None,'mantoV',ao='man_',rad=.14)
ce=A3(0,1.92,-.66);G=[];K=[]
for b in range(3):
    for i in range(17):
        t=i/16;a=2*PI_*b/3+.35+t*2.35;r=.42+1.10*t;q=(.27*(1-t)**.6+.085)*(1.12 if i%2 else .90);p=ce+A3(sin(a)*r,cos(a)*r*.94,-.10*t);G.append(nube(p,[q,q*.95,q*.60],2 if i%3==2 else 1));G.append(nube(p+A3(sin(a+.5),cos(a+.5),.25)*q*.62,[q*.66,q*.62,q*.45],0 if i%2 else 1))
    P=[ce+A3(sin(2*PI_*b/3+1.10+t*2.2)*(.34+1.02*t),cos(2*PI_*b/3+1.10+t*2.2)*(.34+1.02*t)*.94,.06) for t in np.linspace(0,1,11)];P=[p+A3(sin(i*2.4),cos(i*2.4),0)*.05*(1 if i%2 else -1) for i,p in enumerate(P)];K.append(rayo(P,.052))
v,f,c=junta(G);pon('e2',(v,f,c),'tela',None,'espiralV',ao='esp',rad=.14);pon('e2',K,'luz',0,'rayoE',cerrado=False)
# ---- cola: cinco timoneras largas con zigzag encendido
for i in range(5):
    w=cuer_(f'cola{i}_');L0=1.55-abs(i-2)*.16;T=[0,.10,.25,.45,.62,.78,.785,.86,.865,.94,1.];CC=[I2]*6+[AM]*2+[NE]*3;U=[-1,-.52,0,.52,1];V_=[];C_=[]
    for t,k in zip(T,CC):
        wd=.05+.165*np.sin(PI_*min(.5,t*.72+.05))*(1 if t<.86 else max(.02,1-((t-.86)/.14)**2)**.6)
        for u in U: V_.append([u*wd,t*L0,.030*(1-u*u)-.04*abs(u)*t]);C_.append(hx(k)*(1 if u>=0 else .78))
    V_=np.array(V_);C_=np.array(C_);ff=[(a*5+b,a*5+b+1,(a+1)*5+b+1,(a+1)*5+b) for a in range(10) for b in range(4)];ff=ff if normales(V_,ff)[:,2].mean()>0 else [q[::-1] for q in ff];M_=len(V_);pon(w,(np.concatenate([V_,V_-[0,0,.016]]),ff+[tuple(x+M_ for x in q[::-1]) for q in ff],np.concatenate([C_,C_*.75])),'tela',None,'colaV',L_=L0,ao='colv',cerrado=False)
    pon(w,[rayo([[.045*(1 if j%2 else -1)*(j>0),L0*(.06+.082*j),.045] for j in range(9)],.026,.5)],'luz',0,'colaR',L_=L0,cerrado=False);G=[plu([s*.03,.05+.12*j,.02],[s*.60,.85,.06],[0,0,1],.26,.055,[I3,IN][(i+j)%2],I4,None,curva=.05) for s in(1,-1) for j in range(4)];v,f,c=junta(G);pon(w,(v,f,c),'tela',None,'colaV2',L_=L0,ao='colv',cerrado=False)
# ---- cuello corto y fuerte, con golilla blanca de plumas
Lc=.75;wc=cuer_('c');RC=tab([.44,.40,.36,.35,.35]);v,f,t,a=tubo([[0,y,0] for y in np.linspace(0,Lc,14)],lambda t,q:RC(t),up=(0,0,1),m=22);pon(wc,(v,f,H2),'tela',None,'cuelloV',L_=Lc,ao='cue');G=[]
for k in range(5):
    for i in range(14): a=(i+.5*(k%2))/14*2*PI_;y=Lc*(1.0-.19*k);r=RC(y/Lc);o=A3(sin(a),0,cos(a));G.append(plu(o*r*.95+[0,y,0],o*.42+[0,-1,0],o+[0,.35,0],.30+.025*k,.092,[HI,NU,HI,H2,I4][k],[I4,I3,I3,I3,IN][k],None,curva=.02,cb=.76,cp=.80))
v,f,c=junta(G);pon(wc,(v,f,c),'tela',None,'golillaV',L_=Lc,ao='cue',cerrado=False,rad=.08)
# ---- cabeza de rapaz: craneo plano, visera osea y pico hondo
e=Esc(.0095);e.elip([0,.085,-.02],[.275,.225,.330],HI,k=.03).elip([0,-.005,.10],[.235,.190,.250],HI,k=.05)
for s in(1,-1): e.cap([[s*.03,.150,.375],[s*.15,.225,.330],[s*.27,.270,.120],[s*.31,.300,-.080]],[.038,.060,.060,.030],HI,k=.022,n=16);e.elip([s*.165,.120,.300],[.095,.066,.070],HI,k=.012).resta();e.elip([s*.17,-.050,.12],[.09,.10,.14],HI,k=.05)
V2,F2,C2_,N2=sdf(e,5200,None,.012);x_,y_,z_=np.abs(V2[:,0]),V2[:,1],V2[:,2];C2_[:]=hx(HI);C2_[(N2[:,1]<-.35)]=hx(H2);C2_[(np.hypot((x_-.165)/.112,(y_-.118)/.078)<1)&(z_>.17)]=hx(NE);pon('cab',(V2,F2,C2_),'tela',None,'craneoV',ao='cab',rad=.12)
# visera oscura que da el ceno, y cera del pico
G=[]
for s in(1,-1): G.append(tb([[s*.020,.168,.415],[s*.105,.222,.392],[s*.205,.282,.290],[s*.300,.335,.090],[s*.370,.395,-.140]],lambda t,q:(.052*np.sin(PI_*np.clip(.18+.80*t,0,1))**.7+.004)*np.sqrt(1/((np.cos(q)/1.5)**2+(np.sin(q)/.75)**2)),NE,18,10,(0,1,0)))
pon('cab',G,'plas',.25,'viseraV',ao='cab')
pk=Esc(.0085);pk.cap([[0,.045,.24],[0,.085,.42],[0,.070,.56],[0,-.010,.685],[0,-.135,.745],[0,-.255,.735]],[.165,.150,.125,.094,.056,.010],OR,k=.03,n=26,plano=((1,0,0),.66));pk.elip([0,.055,.275],[.125,.140,.085],AM,k=.02)
for s in(1,-1): pk.elip([s*.070,.120,.390],[.018,.016,.034],NE,k=.006).resta()
pk.cap([[0,-.085,.20],[0,-.085,.56]],[.12,.05],'#7a1c34',k=.012,plano=((0,1,0),.5)).resta();v,f,c,n=sdf(pk,3200,None,.010);c[v[:,1]<-.115]=hx(O2);c[v[:,1]<-.180]=hx(NE);pon('cab',(v,f,c),'brillo',.85,'picoV',ao='pic',rad=.10)
e=Esc(.0085);e.cap([[0,-.01,.02],[0,-.035,.20],[0,-.075,.36],[0,-.100,.43]],[.115,.092,.052,.014],O2,k=.02,n=12,plano=((0,1,0),.62));e.elip([0,.03,.20],[.070,.030,.17],'#7a1c34',k=.010).resta();v,f,c,n=sdf(e,900,None);pon('man',(v,f,c),'brillo',.7,'picoI',ao='pici');pon('man',[tb([[0,-.01,.05],[0,.012,.18],[0,.018,.31]],lambda t,q:(.050-.03*t)*np.sqrt(1/((np.cos(q)/.4)**2+np.sin(q)**2)),'#e8607a',10,10,(0,1,0))],'brillo',.8,'lengV',ao='pici')
# plumas de la cara: mejillas y nuca barridas hacia atras
G=[]
for s in(1,-1):
    for j in range(3):
        for i in range(7): u=i/6;G.append(plu([s*(.215+.035*j-.03*abs(u-.5)),.21-.36*u,.10-.13*j],[s*(.62-.10*j),.42-.95*u,-1.0],[s*.9,.25-.3*u,.45],.30+.07*j,.070,[HI,H2,I4][j],[I3,I3,I2][j],None,curva=.04,cb=.72,cp=.76))
    for i in range(5): G.append(plu([s*(.035+.055*i),.315-.012*i,.16-.05*i],[s*(.16+.18*i),.42,-1.],[0,1,.35],.34+.02*i,.064,[HI,I4][i%2],I2,None,curva=-.04,cb=.70,cp=.76))
v,f,c=junta(G);pon('cab',(v,f,c),'tela',None,'caraV',ao='mej',cerrado=False,rad=.08)
# cuernos de rayo barridos hacia atras
pon('cab',[rayo([[s*.17,.30,.06],[s*.27,.47,-.02],[s*.235,.52,-.08],[s*.40,.72,-.20],[s*.355,.77,-.26],[s*.56,1.05,-.42]],.066,.55) for s in(1,-1)],'luz',0,'rayoC',cerrado=False)
# ojos encendidos con pupila de aguja
ojosJ((.165,.118,.300),(.088,.062,.052),dict(luz=('#ff8a1c','#ffc42a','#fff2a0'),brillo=1,cuenca=NE,parp=I2,parp2=H2,gira=24,inc=-14))
for s in(1,-1): R=giro(0,s*24);pon('pu',[el(A3(s*.165,.118,.300)+R@A3(-s*.012,0,.050),[.013,.036,.010],'#1a0c10',R,8,12)],'brillo',.6,'pupilaV',ao='ojo2')
for i in range(3):
    w=cuer_(f'cr{i}_');L0=.62-abs(i-1)*.10;G=[plu([0,0,0],[0,1,0],[1,0,0],L0*1.05,.130,[I3,IN,I3][i],NE,AM,curva=.0,cb=.62,cp=.74)]+[plu([.012,.06+.11*j,sg*.01],[0,.9,sg*.50],[1,0,0],.25,.055,I4,HI,None,curva=.02) for sg in(1,-1) for j in range(3)];v,f,c=junta(G);pon(w,(v,f,c),'tela',None,'cresV',L_=L0,ao='crv',cerrado=False)
# ---- alas
def alaV(s,q):
    La=1.80;w=cuer_('b'+q);RB=tab([.25,.24,.21,.17,.145,.135,.120,.10]);v,f,t,a=tubo([[0,y,0] for y in np.linspace(0,La,26)],lambda t,q_:RB(t),up=(0,0,1),m=16);pon(w,(v,f,I2),'tela',None,'brazoV',L_=La,ao='alb'+q)
    for cp_,(n,Lf,wd,z_,ks,ba,pt,cb,cc) in enumerate(((13,tab([.66,.98,1.20,1.34,1.40]),.112,-.095,(I2,'#2e2c8c'),AM,NE,.74,.81),(14,tab([.46,.66,.80,.88,.90]),.098,-.030,(I3,'#4c58c8'),I4,HI,.70,.82),(15,tab([.30,.42,.50,.54,.54]),.084,.040,(HI,NU),I4,I3,.62,.78),(15,tab([.26,.30,.32,.32,.30]),.080,.105,(IN,I3),None,I4,.74,.78),(13,tab([.24,.26,.26,.24,.22]),.080,.170,(I3,IN),None,I4,.74,.78))):
        G=[]
        for i in range(n): u=i/(n-1);y=.03+1.72*u;G.append(plu([s*[.04,.04,.04,-.01,-.15+.08*u][cp_],y,z_+.010*(i%2)],[s*1.,-.10+.36*u,-.02],[0,0,1],Lf(u),wd,ks[i%2],pt,ba,curva=.04,cb=cb,cp=cc,som=.82))
        v_,f_,c_=junta(G);pon(w,(v_,f_,c_),'tela',None,f'guia{cp_}',L_=La,ao='ala'+q+str(cp_),cerrado=False,rad=.10)
    # nubes en el borde de ataque, cada vez menores
    G=[];rk=np.random.default_rng(5)
    for i in range(12): u=i/11;z=(1-.50*u)*[1.18,.86,1.06][i%3];G+=[nube([-s*(.09-.02*(i%2)),.02+1.48*u+.03*rk.random(),.10+.05*(i%3)],A3(.200,.190,.185)*z,0 if i%4 else 1),nube([-s*(.17+.04*(i%2)),.09+1.44*u,-.02],A3(.165,.170,.165)*z,1)]
    v_,f_,c_=junta(G);pon(w,(v_,f_,c_),'tela',None,'nubeA',L_=La,ao='alb'+q)
    e=Esc(.012);e.elip([0,.0,.03],[.17,.085,.20],I2,k=.03);v_,f_,c_,n_=sdf(e,700,None);pon('m'+q,(v_,f_,c_),'tela',None,'munV',ao='mun'+q);G=[plu([x*1.05,.075-.01*j,-.10+.10*j],[x*1.6,.0,1.],[0,1,0],.42-.03*j,.085,[I3,HI,IN][j],[HI,I4,I4][j],None,curva=.05) for j in range(3) for x in np.linspace(-.15,.15,5)];v_,f_,c_=junta(G);pon('m'+q,(v_,f_,c_),'tela',None,'munP',ao='mun'+q,cerrado=False);pon('m'+q,[nube([x,.05,-.10],[.10,.085,.10],k) for x,k in((-.10,0),(.0,1),(.10,0))],'tela',None,'munN',ao='mun'+q);i=0
    while f'm{q}{i}a' in BN:   # las seis primarias son dedos de cuchilla
        a,b=h0(f'm{q}{i}a'),h0(f'm{q}{i}b');L=(b[2]-a[2])/.48;x=a[0];n1,n2=ix(f'm{q}{i}a'),ix(f'm{q}{i}b')
        def wf_(V,a=a,L=L,n1=n1,n2=n2): return np.full(len(V),n1),np.full(len(V),n2),np.clip(((V[:,2]-a[2])/L-.34)/.28,0,1)
        G=[plu([x,-.01*(i%2),a[2]-.10],[x*.22,0,1],[0,1,0],L*1.30,.125,[I2,'#2e2c8c'][i%2],NE,AM,curva=.05,cb=.74,cp=.81,ancho=.55),plu([x*.98,.030,a[2]-.10],[x*.22,0,1],[0,1,0],L*.80,.100,[I3,'#4c58c8'][i%2],HI,I4,curva=.05,cb=.66,cp=.80)];v_,f_,c_=junta(G);pon(wf_,(v_,f_,c_),'tela',None,'dedoV',ao='ded'+q,cerrado=False);i+=1
    # patas: calzas de nube, cana de oro con anillos y garras enormes
    wp=cuer_('p'+q);Lp=.62;pon(wp,[to([0,0,0],[(y,(.085 if i%2 else .100)+.03*(1-y/Lp)) for i,y in enumerate(np.linspace(.22,Lp,13))],OR,(0,1,0),16)],'brillo',.5,'pataV',L_=Lp,ao='pat'+q);G=[]
    for k in range(3):
        for i in range(8-k): a=(i+.5*(k%2))/(8-k)*2*PI_;y=.0+.13*k;r=[.19,.165,.12][k];G.append(nube([sin(a)*r,y,cos(a)*r],A3(.125,.115,.125)*(1-.13*k),(i+k)%2))
    v_,f_,c_=junta(G);pon(wp,(v_,f_,c_),'tela',None,'calzV',L_=Lp,ao='pat'+q)
    KG=1.38;g_=lambda L_:[(np.asarray(v,float)*KG,f,c) for v,f,c in L_];e=Esc(.0095);e.elip([0,0,.03],[.100,.070,.115],OR,k=.03)
    for i in(-1,0,1): e.cap([[i*.045,0,.07],[i*.14,.040,.23],[i*.18,-.020,.36]],[.060,.060,.044],OR,k=.02,n=8);[e.elip([i*(.07+.045*j),.050-.012*j,.13+.08*j],[.044,.020,.030],O3,k=.008) for j in range(3)]
    e.cap([[0,0,0],[0,.005,-.13],[0,-.05,-.22]],[.058,.050,.034],OR,k=.02,n=8);v_,f_,c_,n_=sdf(e,1400,None,.008);pon('z'+q,g_([(v_,f_,c_)]),'brillo',.6,'garrV',ao='gar'+q);pon('z'+q,g_([pua([i*.178,.005,.33],[i*.205,-.205,.49],.054,NE,(0,.07,.05),k2='#6a68b8',n=12,m=9) for i in(-1,0,1)]+[pua([0,-.02,-.19],[0,-.20,-.30],.044,NE,(0,.03,-.04),k2='#6a68b8',n=12,m=9)]),'plas',.9,'unaV',ao='gar'+q)
    # alas de luz (fase 2)
    ww=cuer_('w'+q);Lw=1.35;pon(ww,[tb([[0,y,0] for y in np.linspace(0,Lw,6)],[.11,.10,.08,.05],'#7a86f8',18,12)],'luz',0,'aluzB',L_=Lw);G=[plu([s*.03,.06+.095*i,-.03+.01*(i%2)],[s*1.,.08+.02*i,-.02],[0,0,1],tab([.55,.90,1.15,1.10])(i/12),.085,'#8fa6ff' if i%2 else '#b8c8ff',A2,AM,curva=.05) for i in range(13)];v_,f_,c_=junta(G);pon(ww,(v_,f_,c_),'luz',0,'aluz',L_=Lw,cerrado=False)
two(alaV)
# ---- fases: collar de rayos, descargas en los hombros y corona de tormenta
for x in HJ['ex']:
    n=x['n'];o=h0(n);s=1 if o[0]>.01 else -1 if o[0]<-.01 else 0
    if x['par']=='e3':
        k_=26;P=[A3(sin(2*PI_*i/k_)*.80,1.60+.055*(1 if i%2 else -1),.05+cos(2*PI_*i/k_)*.66) for i in range(k_+1)];pon(n,[tb(P,.026,AM,k_+1,5,(0,1,0),False)]+[rayo([[sin(a)*.80,1.55,.05+cos(a)*.68],[sin(a)*.86+.03,1.42,.10+cos(a)*.74],[sin(a)*.84-.03,1.38,.10+cos(a)*.74],[sin(a)*.88,1.20,.12+cos(a)*.76]],.042) for a in(-.95,-.5,.5,.95)],'luz',0,'collarV',cerrado=False)
    elif x['par']=='e2': pon(n,[rayo([[s*.62,1.60,.36],[s*1.02,1.44,.46],[s*.80,1.32,.50],[s*1.20,1.04,.56],[s*.94,.94,.56],[s*1.26,.50,.50]],.070)],'luz',0,'rayoA',cerrado=False)
    else:
        K_=[]
        for i in range(7): a=-1.5+i*.5;h=.46-.05*abs(i-3);b=A3(sin(a)*.27,.31,cos(a)*.22-.03);d=A3(sin(a)*.42,1,-.25);K_.append(rayo([b,b+d*h*.36+A3(.035,0,0),b+d*h*.42-A3(.03,0,0),b+d*h],.046))
        pon(n,K_,'luz',0,'coronaL',_k=1,cerrado=False)
