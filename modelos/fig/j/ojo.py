MO,M2,M3,M4,LI,L2,OR,O2,O3,NE,CR,PK,CE,PI,P2='#4a3aa0','#2c2072','#6a56cc','#1c1444','#8a6af0','#b09aff','#e8b83a','#a8721c','#ffe08a','#140e30','#fff6e4','#ff9ad0','#7af0ff','#6a6490','#4a4470'
rg=np.random.default_rng(3);sim=lambda V:np.column_stack([np.abs(V[:,0]),V[:,1:]])
cpl=lambda P_:np.where((ruido3(P_,4,3)>.18)[:,None],hx(M3),np.where((ruido3(P_,4,8)>.20)[:,None],hx(M2),hx(MO)))
# ---- orbe: esfera acorazada de escamas con constelaciones de oro
v,f=elip([0,0,-.03],(.90,.90,.86),30,44);C=np.where((ruido3(v,4,2)>.1)[:,None],hx(M2),hx(M4));pon('cab',(v,f,C),'brillo',.6,'orbe',ao='orb',rad=.2)
n0=normales(v,f);pon('cab',esca(v,f,n0,lambda q:(q[:,2]<.44),lambda q:.135,lambda P_:np.column_stack([P_[:,0],P_[:,1],-.9*np.ones(len(P_))]),cpl,n=520,s=1,forma=(1.12,1.25),alza=.22,sep=.72),'brillo',.7,'escO',ao='orb')
for k in range(9):
    a=k*2.4;e_=(k/8-.5)*1.9;b=np.array([np.sin(a)*np.cos(e_),np.sin(e_),-abs(np.cos(a)*np.cos(e_))*.8+.25]);b/=np.linalg.norm(b);T_=[nor(b+rg.normal(0,.22,3)) for _ in range(4)];Q=[t*np.array([.945,.945,.905])+[0,0,-.03] for t in T_ if t[2]<.42]
    if len(Q)<2: continue
    pon('cab',[el(q,[.030,.030,.030],O3,None,6,8) for q in Q]+[tb([Q[i],(Q[i]+Q[i+1])*.515,Q[i+1]],.009,OR,7,5) for i in range(len(Q)-1)],'luz',0,'constO')
# ---- marco: anillo tallado con runas, gemas y volutas
def prof(L,col,m=48): return to([0,0,.56],L,col,(0,0,1),m)
pon('cab',[prof([(-.16,.80),(-.10,.865),(-.02,.885),(.03,.86),(.06,.80)],M4),prof([(-.02,.80),(.04,.850),(.09,.845),(.12,.80),(.12,.74)],OR),prof([(.06,.79),(.135,.775),(.165,.735),(.165,.69),(.14,.665)],M2),prof([(.10,.69),(.155,.685),(.170,.655),(.155,.625),(.10,.60)],OR)],'metal',None,'marcoO',ao='mar',rad=.12)
G=[];K_=[];LZ=[]
for i in range(16):
    a=i/16*2*PI_;R=giro(0,0,-np.degrees(a));at=np.array([np.sin(a)*.735,np.cos(a)*.735,.725]);
    if i%4==0: G+=[to(at,[(-.02,.085),(.01,.095),(.035,.080),(.04,.06)],OR,(0,0,1),18)];K_.append(el(at+[0,0,.030],[.062,.062,.045],[PK,CE][i//4%2],None,8,14));G+=[pua(at+R@np.array([0,.06,0]),at+R@np.array([0,.24,.03]),.050,OR,k2=O3)]+[pua(at+R@np.array([s*.07,.02,0]),at+R@np.array([s*.19,.09,.02]),.028,OR,k2=O3) for s in(1,-1)]
    else:
        LZ.append(pl([(x*.036,y*.036) for x,y in [(0,1.2),(.5,.3),(1.1,0),(.5,-.3),(0,-1.2),(-.5,-.3),(-1.1,0),(-.5,.3)]] if i%2 else [(np.sin(t)*r_*.04,np.cos(t)*r_*.04) for t,r_ in [(b*PI_/5,1. if b%2==0 else .42) for b in range(10)]],.012,O3,at,R))
pon('cab',G,'metal',None,'gemaM',ao='mar');pon('cab',K_,'brillo',.95,'gemaO',ao='gem');pon('cab',LZ,'luz',0,'runaO')
# ---- globo: blanco con venas, iris estriado con tres coronas, pupila que cambia
v,f=elip([0,0,.40],(.62,.62,.52),24,40);d=np.hypot(v[:,0],v[:,1]);C=np.where((d>.53)[:,None],hx('#f0d0c8'),np.where((d>.585)[:,None],hx('#d8a0b4'),hx(CR)));pon('cab',(v,f,C),'brillo',.95,'globoO',ao='glo',rad=.06);G=[]
for i in range(15):
    a=i/15*2*PI_+.2*rg.random();z_=lambda r:.40+.52*np.sqrt(max(0,1-(r/.62)**2))+.003;P_=[]
    for k,r in enumerate((.585,.53,.48,.43)): b=a+.09*(-1)**k*k*.6;P_.append([np.sin(b)*r,np.cos(b)*r,z_(r)])
    G.append(tb(P_,lambda t,q:.013*(1.05-t),'#d86a88',11,5));q=P_[1];b=a+.20;G.append(tb([q,[np.sin(b)*.485,np.cos(b)*.485,z_(.485)],[np.sin(b+.05)*.45,np.cos(b+.05)*.45,z_(.45)]],lambda t,q_:.008*(1.05-t),'#e88aa0',7,5))
pon('cab',G,'brillo',.8,'venasO',ao='glo')
def casq(r0,r1,zc,rx,rz,al,fc,nr=10,nt=96):
    V_=[];C_=[]
    for i in range(nr+1):
        r=r0+(r1-r0)*i/nr
        for j in range(nt): a=j/nt*2*PI_;V_.append([np.sin(a)*r,np.cos(a)*r,zc+rz*np.sqrt(max(0,1-(r/rx)**2))+al]);C_.append(fc(i/nr,a,j))
    F_=[(i*nt+j,i*nt+(j+1)%nt,(i+1)*nt+(j+1)%nt,(i+1)*nt+j) for i in range(nr) for j in range(nt)];V_=np.array(V_);nn=normales(V_,F_);return V_,(F_ if nn[:,2].mean()>0 else [q[::-1] for q in F_]),np.array(C_)
def ci(t,a,j):
    k=(j*7919%13)/13;s_=.5+.5*np.sin(a*24)
    if t>.93: return hx('#7a3410')
    if t>.80: return hx('#c8641e')
    if t<.10: return hx('#fff4b0')
    if t<.30+.16*k: return hx('#ffe07a') if j%3 else hx('#fff4b0')
    return hx('#ffb03a') if (s_>.45) else hx('#e88422') if t<.66 else hx('#d06a18')
pon('pu',[casq(.0,.385,.40,.62,.52,.012,ci,14,96)],'brillo',.7,'irisO',ao='iri',cerrado=False);pon('pu',[el([.150,.185,.925],[.066,.078,.022],'#ffffff',None,7,12),el([-.13,-.15,.930],[.034,.034,.014],'#ffffff',None,6,9),el([.215,.08,.915],[.022,.026,.012],'#ffffff',None,5,8)],'luz',0,'brilloO')
V_,F_,C_=casq(0,.168,.40,.62,.52,.020,lambda t,a,j:hx('#0c0616') if t<.86 else hx('#5a1c3a'),5,32);pon('ni',[(V_*[1,1.12,1],F_,C_)],'brillo',.9,'pupO',ao='pupo',cerrado=False)
# ---- parpados gruesos con pliegues, ribete de oro y pestanas en llama
def lash(s_,n=11):
    G=[];r=.68
    for i in range(n):
        u=(i-(n-1)/2)/((n-1)/2);x=u*.60;z=.40+np.sqrt(max(.01,.60**2*(1-(x/.68)**2)));o=np.array([x,.015*s_,z]);d=nor([x*1.1,.05*s_,(z-.40)]);h=.23+.07*(1-abs(u))+(.05 if i%2 else 0);G.append(tb([o-d*.03,o+d*h*.50+[0,.02*s_,0],o+d*h*.82+[u*.03,.10*s_,0],o+d*h*.92+[u*.06,.21*s_,0]],lambda t,q:.042*(1-t)**.75*np.sqrt(1/((np.cos(q)/1.2)**2+(np.sin(q)/.7)**2))+.003,lambda t,a_,v:np.where((t>.70)[:,None],hx(L2),hx(NE)),12,7))
    return G
for h,s_ in(('pa',1),('pb',-1)):
    th=np.linspace(0,PI_/2,15);ph=np.linspace(0,2*PI_,49)[:-1];g=lambda t:1+.016*np.sin(t*26)*(t>.35);V_=np.array([[np.sin(t)*np.cos(p),s_*np.cos(t),np.sin(t)*np.sin(p)] for t in th for p in ph])*np.array([.69,.69,.60]);V_*=np.repeat([g(t) for t in th],48)[:,None];V_+=[0,0,.40];nn=48;F_=[(i*nn+j,i*nn+(j+1)%nn,(i+1)*nn+(j+1)%nn,(i+1)*nn+j) for i in range(14) for j in range(nn)];n1=normales(V_,F_);F_=F_ if ((V_-[0,0,.4])*n1).sum()>0 else [q[::-1] for q in F_];t_=np.repeat(th,48);C=np.where((np.sin(t_*26)>.35)[:,None],hx(LI if s_>0 else M3),np.where((np.sin(t_*26)<-.6)[:,None],hx(MO),hx('#7a5ae0')));ed=V_[-48:];pon(h,[(V_,F_,C)],'brillo',.35,'parpO',ao='par'+h,cerrado=False);pon(h,[(*tubo(np.concatenate([ed,ed[:1]]),.030,up=(0,1,0),m=8,cap=False)[:2],OR)],'metal',None,'ribO',ao='par'+h);pon(h,lash(s_),'plas',.5,'pestO',ao='pes'+h)
    if s_>0: pon(h,[el([np.sin(u)*.56*np.sin(1.05),.40+.0,.40+np.cos(u)*.52*np.sin(1.05)+.03],[.030,.030,.022],O3,None,6,9) for u in(-.75,-.38,0,.38,.75)],'luz',0,'lunaO')
# ---- cuernos en corona: nueve llamas curvas anilladas
for i in range(9):
    w=cuer_(f'h{i}_');k=i%2;co=(lambda t,a_,v:np.where((t>.82)[:,None],hx('#ffffff'),np.where((np.sin(t*44)>.55)[:,None],hx(O2 if 1 else 0),hx(OR)))) if k==0 else (lambda t,a_,v:np.where((t>.80)[:,None],hx(L2),np.where((np.sin(t*40)>.45)[:,None],hx(M2),hx(LI))));sc=1.;pon(w,[tb([[0,-.05,0],[0,.35,0],[0,.70,0],[0,1.,0]],lambda t,q:.150*(1-t)**.70*(1+.09*np.sin(t*42))+.004,co,24,11)],'brillo',.8,'cuerO',ao='cu');pon(w,[tb([[np.cos(a)*.150,.03,np.sin(a)*.150] for a in np.linspace(0,2*PI_,19)],.034,M4 if k==0 else OR,19,7,(0,1,0),False)],'metal' if k else 'brillo',None if k else .6,'baseC',ao='cu')
# ---- tentaculos con ventosas, aleta y punta luminosa
for i in range(6):
    w=cuer_(f't{i}_');T=[.165,.15,.125,.10,.075,.05,.016];R_=tab(T)
    pon(w,[tb([[0,y,0] for y in np.linspace(0,1,8)],lambda t,q:R_(t)*(1+.045*np.sin(t*64)),lambda t,a_,v:np.where((v[:,2]>.55*R_(np.clip(v[:,1],0,1)))[:,None],hx('#c89ae8'),np.where((ruido3(v+[i,0,0],7,i)>.16)[:,None],hx(M3),np.where((np.sin(t*64)<-.3)[:,None],hx(M2),hx(MO)))),44,13)],'brillo',.7,'tentO',ao='te');G=[];LZ=[]
    for j in range(9):
        y=.08+j*.095;r=R_(y);o=np.array([0,y,r*.93]);k=(.060-.0046*j);G.append(to(o+[(-1)**j*k*.62,0,0],[(-.01,k*.9),(.018,k),(.026,k*.80),(.018,k*.52),(.004,k*.40)],PK,(0,.0,1),13));LZ.append(el(o+[(-1)**j*k*.62,0,.008],[k*.36,k*.36,.012],'#ffe0f0',None,5,9))
    pon(w,G,'brillo',.8,'ventO',ao='te');pon(w,LZ,'luz',0,'ventL');pon(w,[el([0,.985,0],[.028,.045,.028],CE,None,7,10)],'luz',0,'puntaT')
    M_,S_=cresta([[0,y,-R_(y)*.9] for y in np.linspace(.04,.86,9)],lambda t:.20*(1-.6*t),LI,M3,M4,OR,g=.012,incl=.4,pan=.02,nt=4);pon(w,M_+S_,'piel',.3,'aletaT',ao='tal',cerrado=False,rad=.06)
# ---- anillos de sillares con runas
def sillar(r,a,h,w_,g_,k,s=0):
    """bloque curvo tallado con bisel y surco"""
    R=giro(0,np.degrees(a));o=np.array([np.sin(a)*r,0,np.cos(a)*r]);v,f=caja([0,0,0],[w_,h,g_],None,.22);v=np.asarray(v,float);v[:,2]-=(v[:,0]**2)/(2*r);C=np.where((ruido3(v+[s*1.7,0,0],9,s)>.16)[:,None],hx(k)*1.14,np.where((ruido3(v+[s*1.7,0,0],9,s+4)>.2)[:,None],hx(k)*.80,hx(k)));return (v@R.T+o,f,np.clip(C,0,1)),R,o
for n,r,h,w_,g_,kk,ks in(('r1',1.46,.115,.170,.105,22,(PI,P2)),('r2',1.80,.085,.160,.090,30,('#8a84b0',P2))):
    G=[];M_=[];LZ=[];K_=[]
    for i in range(kk):
        a=i/kk*2*PI_
        if i%5==0:
            g,R,o=sillar(r,a,h*1.25,w_*.96,g_*1.15,OR,i);M_+=[g,pua(o+[0,h*1.1,0],o+[0,h*1.1+.24,0],.070,LI,k2=L2),pua(o-[0,h*1.1,0],o-[0,h*1.1+.24,0],.070,LI,k2=L2)];K_.append(el(o+R@np.array([0,0,g_*1.12]),[.062,.075,.035],CE if i%2 else PK,R,8,12));K_.append(el(o-R@np.array([0,0,g_*1.12]),[.062,.075,.035],CE,R,8,12))
        else:
            g,R,o=sillar(r,a,h,w_,g_,ks[i%2],i);G.append(g)
            for z in(1,-1):
                Rz=R if z>0 else R@giro(0,180);c_=o+Rz@np.array([0,0,g_-.002]);k=h/.115;t_=i%3
                if t_==0: LZ+=[luna(.070*k,.014,O3,c_,Rz)]
                elif t_==1: LZ+=[pl([(np.sin(b*PI_/4)*(.075 if b%2==0 else .024)*k,np.cos(b*PI_/4)*(.075 if b%2==0 else .024)*k) for b in range(8)],.012,O3,c_,Rz)]
                else: LZ+=[pl([(np.cos(b)*.080*k,np.sin(b)*.042*k*(1 if np.sin(b)>0 else 1)) for b in np.linspace(0,2*PI_,17)[:-1]],.010,O3,c_,Rz),pl([(np.cos(b)*.030*k,np.sin(b)*.034*k) for b in np.linspace(0,2*PI_,11)[:-1]],.020,M4,c_,Rz)]
    pon(n,G,'plas',.2,'sillarO',ao=n);pon(n,M_,'metal',None,'sillarM',ao=n);pon(n,LZ,'luz',0,'runaR'+n);pon(n,K_,'brillo',.95,'gemaR',ao=n)
# ---- manos flotantes: guante de oro con ojo-amuleto en el dorso
def manoO(s,q):
    r=1.25
    def palma(e,s_): e.elip([0,.0,.13*r],[.225*r,.100*r,.20*r],LI,k=.03).elip([0,-.055*r,.15*r],[.18*r,.065*r,.16*r],'#d0b8ff',k=.03).elip([0,.0,-.04],[.15*r,.12*r,.12],LI,k=.05)
    def dedo(e,i,x,z,L,s_): e.cap([[x,0,z-.08*r],[x*1.05,.045*r,z+L*.22],[x*1.09,.035*r,z+L*.52],[x*1.11,-.005,z+L*.88]],[.062*r,.066*r,.055*r,.048*r],LI,k=.02,n=12);e.elip([x*1.12,-.042*r,z+L*.74],[.036*r,.024*r,.044*r],'#d0b8ff',k=.010)
    def pulg(e,a,b,s_): x=-s_;e.cap([[x*.13*r,-.01,.05*r],[x*.27*r,.01,.17*r],[x*.325*r,-.02,.34*r]],[.068*r,.064*r,.046*r],LI,k=.03,n=8)
    def cm(V,N,C): q_=ruido3(sim(V),6,30);sel=np.abs(C-hx(LI)).sum(1)<.12;C=C.copy();C[sel&(q_>.22)]=hx('#a488ff');C[sel&(q_<-.24)]=hx(M3);return C
    D_,_=manoJ('m',q,palma,dedo,pulg,3400,cm,res=.0125,gl=.6);G=[]
    for i,(x,z,L) in enumerate(D_): pon(f'm{q}{i}b',[pua([x*1.11,.010,z+L*.78],[x*1.14,-.075*r,z+L*1.45],.050*r,CR,(0,.05*r,.02),k2='#ffffff',n=12,m=9)],'plas',.85,'garraO',ao='gar');pon(f'm{q}{i}a',[to([x*1.06,.040*r,z+L*.33],[(-.030*r,.066*r),(-.022*r,.080*r),(.022*r,.078*r),(.030*r,.062*r)],OR,(0,.05,1),16),el([x*1.06,.040*r+.082*r,z+L*.33],[.024*r,.016*r,.024*r],PK if i%2 else CE,None,6,9)],'metal',None,'anilloD',ao='gar')
    pon(f'm{q}pb',[pua([-s*.325*r,-.01,.31*r],[-s*.28*r,-.09*r,.52*r],.046*r,CR,(-s*.03,.03,0),k2='#ffffff',n=10,m=8)],'plas',.85,'garraO',ao='gar')
    pon('m'+q,[to([0,0,-.05],[(-.18,.16*r),(-.16,.20*r),(-.10,.185*r),(-.02,.215*r),(.05,.235*r),(.075,.215*r),(.08,.17*r)],lambda *a:None,(0,0,1),26)[:2]+(OR,)]+[pua([np.sin(a)*.20*r,np.cos(a)*.20*r,-.14],[np.sin(a)*.34*r,np.cos(a)*.34*r,-.30],.040*r,OR,k2=O3) for a in np.arange(7)*2*PI_/7],'metal',None,'puno',ao='m'+q)
    pon('m'+q,[tb([[np.sin(a)*.228*r,np.cos(a)*.228*r,-.0] for a in np.linspace(0,2*PI_,27)],.016,M4,27,6,(0,0,1),False)],'brillo',.4,'punoB',ao='m'+q)
    o=np.array([0,.105*r,.145*r]);A_=giro(-90);pon('m'+q,[to(o,[(-.02,.10*r),(.015,.118*r),(.035,.108*r),(.040,.088*r)],OR,(0,1,0),24)],'metal',None,'amul',ao='am'+q);pon('m'+q,[el(o+[0,.012,0],[.090*r,.055*r,.090*r],CR,None,9,18)],'brillo',.9,'amulB',ao='am'+q);pon('m'+q,[el(o+[0,.050*r,0],[.050*r,.020*r,.050*r],'#ff6a9a',None,7,14),el(o+[0,.062*r,0],[.020*r,.012*r,.030*r],NE,None,6,9)],'luz',0,'amulI')
two(manoO)
# ---- satelites: cuatro ojitos con caracter
for i in range(4):
    k=[CE,PK,'#a0ffb0',O3][i];n='s%d'%i;v,f=elip([0,0,0],(.215,.215,.21),14,22);pon(n,(v,f,np.where((ruido3(v,9,i)>.12)[:,None],hx(M3),hx(MO if i%2 else M2))),'brillo',.6,'sat',ao=n);n1=normales(v,f);pon(n,esca(v,f,n1,lambda q:q[:,2]<.06,.070,lambda P_:np.column_stack([P_[:,0],P_[:,1],-np.ones(len(P_))]),cpl,n=70,s=60+i),'brillo',.6,'satE',ao=n)
    pon(n,[to([0,0,.09],[(-.03,.185),(.0,.205),(.03,.195),(.045,.165)],OR,(0,0,1),26)],'metal',None,'satM',ao=n);pon(n,[el([0,0,.075],[.165,.165,.150],CR,None,10,18)],'brillo',.95,'satB',ao=n+'b')
    V_,F_,C_=casq(0,.098,.075,.165,.150,.006,lambda t,a,j,k=k:hx(k)*.45 if t>.85 else hx(k)*(.80 if j%2 else 1) if t>.45 else np.minimum(hx(k)*.5+.5,1),6,24);pon(n,[(V_,F_,C_)],'brillo',.7,'satI',ao=n+'c',cerrado=False);V_,F_,C_=casq(0,.044,.075,.165,.150,.012,lambda t,a,j:hx('#0c0616'),3,14);pon(n,[(V_*[1,1.15,1],F_,C_)],'brillo',.7,'satP',ao=n+'c',cerrado=False);pon(n,[el([.032,.042,.232],[.018,.022,.010],'#ffffff',None,5,8)],'luz',0,'satL')
    v,f=elip([0,0,0],(.188,.178,.188),10,22,None,0,.36);v=v@giro(-100).T+[0,.0,.072];pon(n,[(v,f,np.where((v[:,1]<.12)[:,None],hx(LI),hx(M3)))],'brillo',.4,'satPa',ao=n+'p',cerrado=False)
    pon(n,[pua([np.sin(a)*.19,np.cos(a)*.19,.0],[np.sin(a)*.37,np.cos(a)*.37,-.05],.046,LI if j%2 else OR,k2=L2 if j%2 else O3) for j,a in enumerate(np.linspace(-1.2,1.2,5))]+[tb([[x*.6,-.07,-.17],[.05+x,-.20,-.29],[-.03+x,-.34,-.36],[.04+x,-.46,-.44]],lambda t,q:.050*(1.05-t),lambda t,a_,v:np.where((np.sin(t*40)>.3)[:,None],hx(M2),hx(MO)),16,8) for x in(-.06,.06)],'brillo',.6,'satC',ao=n)
# ---- anillo de estrellas (fase 1) y corona de llamas (fase 2)
G=[]
for i in range(24):
    a=i/24*2*PI_;o=np.array([np.sin(a)*1.22,0,np.cos(a)*1.22]);R=giro(0,np.degrees(a))
    if i%3: G.append(to(o,[(-.055,.004),(0,.052),(.055,.004)],'#fff0a0',(0,1,0),6))
    else: G.append(pl([(np.sin(b*PI_/4)*(.20 if b%4==0 else .11 if b%2==0 else .045),np.cos(b*PI_/4)*(.20 if b%4==0 else .11 if b%2==0 else .045)) for b in range(8)],.05,PK if i%2 else CE,o,R))
pon('r3',G,'luz',0,'estrO')
for x in HJ['ex']: pon(x['n'],[tb([[np.sin(a)*.80,np.cos(a)*.80,.60],[np.sin(a+.10)*.96,np.cos(a+.10)*.96,.70],[np.sin(a+.02)*1.12,np.cos(a+.02)*1.12,.70],[np.sin(a+.16)*(1.30 if i%2 else 1.18),np.cos(a+.16)*(1.30 if i%2 else 1.18),.62]],lambda t,q:.085*(1-t)**.75*(1-.35*np.exp(-t*14))+.004,lambda t,a_,v,i=i:np.where((t>.6)[:,None],hx('#fff8d8'),hx([PK,O3][i%2])),14,8) for i,a in enumerate(np.arange(16)*PI_/8+.1)],'luz',0,'llamaO')
