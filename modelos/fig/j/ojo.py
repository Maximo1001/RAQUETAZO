# Penumbra, el ojo del agujero negro, desde cero: horizonte de sucesos por pupila, disco de acrecion en llamas, luna creciente de oro que lo sostiene,
# llamaradas de corona, hilos de materia estirada y un cinturon con todo lo que se ha tragado (planetas, pelotas y copas).
sin,cos=np.sin,np.cos;A3=lambda *a:np.array(a,float);rg=np.random.default_rng(12)
VO,V1,V2,V3_,V4='#0b0720','#1d1450','#33247e','#5a3fc0','#9a7cf6';OR,ON,OC,OX='#f2b93a','#9a5f1a','#ffe79a','#fff8dc';F0,F1,F2,F3,F4,F5='#fffbe6','#ffe36a','#ffab32','#ff6a34','#ee3a78','#8a2cc0';CY,C2,C3='#8af6ff','#2ec8f0','#1a6fd0';PK='#ff8ad0';PI2=2*PI_
def mosaico(f,nu,nv,col,cierra=True,dos=False,frente=(0,0,1)):
    """malla de cuadros sueltos con un color por cuadro: dibujo nitido. f(u,v); col(i,j)->hex o None"""
    V=[];C=[];F=[]
    for i in range(nv):
        for j in range(nu):
            c=col(i,j)
            if c is None: continue
            b=len(V);V+=[f(j/nu,i/nv),f((j+1)/nu,i/nv),f((j+1)/nu,(i+1)/nv),f(j/nu,(i+1)/nv)];C+=[hx(c)]*4;F.append((b,b+1,b+2,b+3))
    V=np.array(V,float);C=np.array(C);n=np.array([np.cross(V[q[1]]-V[q[0]],V[q[3]]-V[q[0]]) for q in F]);o=np.asarray(frente(V[::4]) if callable(frente) else np.tile(A3(*frente),(len(F),1)));F=[q if a@b>0 else q[::-1] for q,a,b in zip(F,n,o)]
    if dos: b=len(V);V=np.concatenate([V,V]);C=np.concatenate([C,C]);F=F+[tuple(x+b for x in q[::-1]) for q in F]
    return V,F,C
def esp(cols,brazos,giro_,nu,nv,mez=.5):
    """colores en espiral: brazos claros que se enroscan sobre la rampa radial"""
    def c(i,j):
        t=(i+.5)/nv;q=((j+.5)/nu*brazos+giro_*t)%1.;k=t*(len(cols)-1)+(-mez if q<.34 else mez if q>.74 else 0);return cols[int(np.clip(round(k),0,len(cols)-1))]
    return c
est4=lambda k,b=.30,n=4:[(sin(a*PI_/n)*k*(1 if a%2==0 else b),cos(a*PI_/n)*k*(1 if a%2==0 else b)) for a in range(2*n)]
def fuego(P,r,m=9,n=16,cs=(F0,F1,F2,F4,F5),pl=.55,cor=(.14,.34,.58,.80)):
    """llamarada: cinta gruesa afilada con franjas nitidas de calor a lo largo"""
    p=spl(np.asarray(P,float),60);T=[]
    e=[0,*cor,1.];[T.extend(np.linspace(e[k]+(.004 if k else 0),e[k+1]-(.004 if k<len(e)-2 else 0),4)) for k in range(len(e)-1)];T=np.array(T);Q=np.stack([np.interp(T,np.linspace(0,1,60),p[:,k]) for k in range(3)],1);tg=nor(np.gradient(Q,axis=0));V=[]
    up=np.asarray([0,0,1.]);
    for q,d,t in zip(Q,tg,T):
        u=up-d*(up@d);u=nor(u) if np.linalg.norm(u)>.1 else nor(np.cross(d,[1,0,0]));x=np.cross(d,u);k=r*(1-t)**.72*(1+.30*sin(t*PI_*1.2))+.002
        V+=[q+x*cos(a)*k+u*sin(a)*k*pl for a in np.linspace(0,PI2,m,endpoint=False)]
    F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(len(T)-1) for j in range(m)]+[tuple(range(m))];return np.array(V),F,np.repeat(np.array([hx(cs[k]) for k in range(len(cs)) for _ in range(4)]),m,0)
# ---- nucleo: cascara de noche con estrellas
v,f=elip([0,0,-.04],(.80,.80,.74),22,36);C=np.where((ruido3(v,3.4,2)>.14)[:,None],hx(V2),np.where((ruido3(v,3.4,7)>.22)[:,None],hx('#4a2a90'),hx(V1)));pon('cab',(v,f,C),'brillo',.6,'nucleo',ao='nuc',rad=.2)
G=[]
for i in range(54):
    d=nor(rg.normal(size=3))
    if d[2]>.35: continue
    p=d*A3(.80,.80,.74)+[0,0,-.04];z=nor(d);x=nor(np.cross([0,1,.01],z));R=np.stack([x,np.cross(z,x),z],1);G.append(pl(est4(.050 if i%4==0 else .024,.28),.012,[OX,CY,PK,OC][i%4],p+z*.006,R))
pon('cab',G,'luz',0,'estrN')
# ---- globo: vacio con galaxia en espiral; nada de blanco ni venas
def bola_f(r0,r1,rx=.62,rz=.52,al=0.,zc=.40): return lambda u,v:(lambda r,a:[sin(a)*r,cos(a)*r,zc+rz*np.sqrt(max(0,1-(r/rx)**2))+al])(r0+(r1-r0)*v,u*PI2)
v,f=elip([0,0,.40],(.615,.615,.515),20,34);pon('cab',(v,f,VO),'brillo',.30,'globoO',ao='glo',rad=.06)
def gal(i,j):
    t=(i+.5)/7;q=((j+.5)/64*4+1.15*t)%1.;return V4 if .10<q<.20 and t<.7 else V3_ if q<.34 and q>=0 else V2 if q<.52 else V1 if q<.74 else VO
pon('cab',[mosaico(bola_f(.36,.600,al=.004),64,7,gal)],'luz',0,'galaxia',ao='glo',cerrado=False)
# ---- iris: remolino azul de plasma; la pupila es el horizonte de sucesos
iri=['#ffffff',CY,CY,C2,C2,C3,'#123a94'];pon('pu',[mosaico(bola_f(.17,.400,al=.014),72,9,esp(iri,9,1.5,72,9,1.1))],'luz',0,'irisO',cerrado=False);pon('pu',[mosaico(bola_f(.392,.432,al=.012),48,1,lambda i,j:'#0a1448')],'brillo',.7,'irisB',ao='iri',cerrado=False)
pon('pu',[el([.165,.200,.915],[.060,.070,.020],'#ffffff',None,7,12),el([-.15,-.17,.918],[.030,.030,.012],'#ffffff',None,6,9)],'luz',0,'brilloO')
def cas(r0,r1,al,c,nv=5,nu=36): return mosaico(bola_f(r0,r1,al=al),nu,nv,lambda i,j:c)
pon('ni',[cas(0,.205,.026,'#05020c')],'luz',0,'pupO',ao='pupo',cerrado=False);pon('ni',[cas(.196,.226,.030,'#ffffff',1,48),cas(.226,.240,.027,F1,1,48)],'luz',0,'foton',cerrado=False)
# ---- halo de acrecion: embudo de fuego en espiral alrededor del ojo
hal=[F0,F0,F1,F1,F2,F2,F3,F4,F4,F5,'#4a1c90'];hf=lambda r0,r1,z0,z1,h=.05:(lambda u,v:(lambda r,a:[sin(a)*r,cos(a)*r,z0+(z1-z0)*v+h*sin(PI_*v)])(r0+(r1-r0)*v,u*PI2))
pon('cab',[mosaico(hf(.655,.985,.600,.200,.050),96,11,esp(hal,8,1.35,96,11,1.5))],'luz',0,'halo',cerrado=False);pon('cab',[mosaico(hf(.985,.70,.200,-.12,.03),48,3,lambda i,j:[F5,V2,V1][i],frente=(0,0,-1))],'plas',.3,'haloD',ao='hal',cerrado=False)
G=[]
for i in range(20):   # lenguas del halo, todas giran hacia el mismo lado
    a=PI2*i/20;l=.20+.08*(i%2);P=[[sin(a+d)*r,cos(a+d)*r,z] for d,r,z in((0,.90,.26),(.10,1.00,.25),(.22,1.05+l*.3,.22),(.40,1.06+l*.75,.17))];G.append(fuego(P,.062-.012*(i%2),7,cs=(F3,F4,F4,F5,V4) if i%2 else (F2,F3,F4,F5,F5)))
pon('cab',G,'luz',0,'lenguas')
pon('cab',[to([0,0,.56],[(-.05,.600),(.0,.665),(.06,.690),(.10,.672),(.10,.640),(.05,.610)],V1,(0,0,1),52)],'brillo',.8,'bisel',ao='bis',rad=.06);pon('cab',[tb([[sin(a)*.668,cos(a)*.668,.668] for a in np.linspace(0,PI2,61)],.0135,OX,61,6,(0,0,1),False)],'luz',0,'fotonB')
# ---- parpados: laminas de eclipse, lisas, con canto de oro y su constelacion
for h,s_ in(('pa',1),('pb',-1)):
    ed=[0,.42,.44,.80,.82,1.12,1.14,1.40,1.42,PI_/2];th=[];cl=[]
    for k in range(0,10,2):
        c=[V1,V2,'#43309c',V3_,V4][k//2]
        for t in np.linspace(ed[k],ed[k+1],4): th.append(t);cl.append(c)
    ph=np.linspace(0,PI2,49)[:-1];V_=np.array([[sin(t)*cos(p),s_*cos(t),sin(t)*sin(p)] for t in th for p in ph])*A3(.685,.685,.590)+[0,0,.40];nn=48;F_=[(i*nn+j,i*nn+(j+1)%nn,(i+1)*nn+(j+1)%nn,(i+1)*nn+j) for i in range(len(th)-1) for j in range(nn)];n1=normales(V_,F_);F_=F_ if ((V_-[0,0,.4])*n1).sum()>0 else [q[::-1] for q in F_];pon(h,[(V_,F_,np.repeat(np.array([hx(c) for c in cl]),48,0))],'brillo',.6,'parpO',ao='par'+h,cerrado=False);E_=V_[-48:];pon(h,[tb(np.concatenate([E_,E_[:1]]),.030,OR,49,8,(0,1,0),False),tb(np.concatenate([E_,E_[:1]])*[1,1,1]+[0,s_*.034,0],.013,ON,49,6,(0,1,0),False)],'metal',None,'ribO',ao='par'+h)
    Q=[(sin(u)*.55,s_*(.50+w),0) for u,w in((-.95,-.16),(-.52,.0),(-.12,-.12),(.30,.02),(.68,-.10),(1.05,-.20))];Q=[A3(x,y,.40+.59*np.sqrt(max(.01,1-(x/.685)**2-(y/.685)**2))+.012) for x,y,_ in Q];L_=[];pon(h,[tb([Q[i],(Q[i]+Q[i+1])*.5+nor((Q[i]+Q[i+1])*.5-[0,0,.4])*.030,Q[i+1]],.0075,CY if s_>0 else PK,8,5) for i in range(5)]+[(lambda z:pl(est4(.062 if i%2 else .044,.30),.016,OX,q+z*.010,np.stack([nor(np.cross([0,1,0],z)),np.cross(z,nor(np.cross([0,1,0],z))),z],1)))(nor(q-[0,0,.40])) for i,q in enumerate(Q)],'luz',0,'constO')
# ---- luna creciente de oro que lo abraza
RO,RI,DY=1.52,1.150,.400;fm=2.46;N_=60
def lun(p):
    o=A3(sin(p)*RO,-cos(p)*RO,0);d=A3(sin(p),-cos(p),0);c=A3(0,DY,0);b=d@(o-c)*0+0;m=A3(0,0,0)-c;B=d@(-c);q=B*B-(c@c-RI*RI);r=-B+np.sqrt(max(0,q));r=min(r,RO-.004);return d*r,o,d
def luna_g(z0,e,cs,mk=(0,.10,.34,.66,.90,1.),al=(0,.055,.120,.120,.055,0)):
    V=[];C=[];F=[];P_=np.linspace(-fm,fm,N_+1)
    for s in(1,-1):
        for k in range(len(mk)-1):
            b=len(V)
            for p in P_:
                i,o,d=lun(p);w=np.linalg.norm(o-i);g=min(1,w/.30)
                for m_ in(mk[k],mk[k+1]): h=np.interp(m_,mk,al)*g+.012;V.append(i+(o-i)*m_+[0,0,z0+s*h]);C.append(hx(cs[k]) if s>0 else hx(cs[k])*.7)
            F+=[(b+2*j,b+2*j+1,b+2*j+3,b+2*j+2)[::(1 if s<0 else -1)] for j in range(N_)]
    for m_,s in((0,1),(1,-1)):
        b=len(V)
        for p in P_: i,o,d=lun(p);V+=[(i if m_==0 else o)+[0,0,z0+.012],(i if m_==0 else o)+[0,0,z0-.012]];C+=[hx(ON)]*2
        F+=[(b+2*j,b+2*j+1,b+2*j+3,b+2*j+2)[::s] for j in range(N_)]
    V=np.array(V);n=normales(V,F);k=((n[:,2]*np.sign(V[:,2]-z0))).mean();F=F if k>0 else [q[::-1] for q in F];return V,F,np.array(C)
Z0=-.06;pon('cab',[luna_g(Z0,0,(ON,OR,V2,OR,OC))],'metal',None,'lunaG',ao='lun',cerrado=False,rad=.12);G=[];K_=[];M_=[]
for i,p in enumerate(np.linspace(-1.85,1.85,15)):   # runas encendidas en el canal violeta
    a,o,d=lun(p);w=np.linalg.norm(o-a);c=(a+o)/2+[0,0,Z0+.120*min(1,w/.30)+.018];k=.30*w*.62;x=A3(cos(p),sin(p),0);R=np.stack([x,d,[0,0,1]],1);R=R if np.linalg.det(R)>0 else np.stack([-x,d,[0,0,1]],1)
    if i==7: continue
    G.append(luna(k*.9,.020,CY,c,R@giro(0,0,90)) if i%3==0 else pl(est4(k*1.15,.34),.020,OX,c,R) if i%3==1 else to(c,[(0,k*.75),(.012,k*.80),(.014,k*.52),(0,k*.50)],PK,(0,0,1),18))
pon('cab',G,'luz',0,'runasL')
a,o,d=lun(0);c=(a+o)/2+[0,0,Z0+.13];M_+=[to(c,[(-.03,.185),(.02,.200),(.060,.178),(.062,.140)],OC,(0,0,1),28)]+[pua(c+[sin(q)*.18,cos(q)*.18,.02],c+[sin(q)*.34,cos(q)*.34,-.01],.045,OR,k2=OC,n=7,m=6) for q in np.arange(8)*PI_/4+PI_/8];pon('cab',[el(c+[0,0,.03],[.142,.142,.080],'#0a0416',None,9,24)],'brillo',.95,'gemaL',ao='gem');pon('cab',[mosaico(lambda u,v:c+A3(sin(u*PI2)*(.070+.062*v),cos(u*PI2)*(.070+.062*v),.112-.055*v*v-.004*v),36,4,esp([F0,F1,F2,F4],5,1.,36,4,.9))],'luz',0,'gemaI',cerrado=False)
for s in(1,-1):   # remates: dos lagrimas colgantes en las puntas y engastes
    p=s*2.10;a,o,d=lun(p);c=(a+o)/2+[0,0,Z0+.08];M_.append(to(c,[(-.02,.080),(.02,.088),(.040,.070),(.040,.056)],OC,(0,0,1),18));K_.append(el(c+[0,0,.030],[.058,.058,.040],PK if s>0 else CY,None,7,14));t=(lambda q:(q[0]+q[1])/2)(lun(s*fm))+[0,0,Z0];M_.append(el(t,[.050,.050,.050],OC,None,8,12))
pon('cab',M_,'metal',None,'engaste',ao='lun');pon('cab',K_,'brillo',.95,'gemaP',ao='gem')
# ---- corona: nueve llamaradas vivas
for i in range(9):
    w=cuer_(f'h{i}_');k=i%2;pon(w,[fuego([[0,-.10,0],[.05*(-1)**i,.25,0],[-.04*(-1)**i,.55,0],[.03*(-1)**i,.80,0],[0,1.02,0]],.150 if k==0 else .120,11,cs=(F1,F2,F3,F4,F5) if k==0 else (F4,F4,F5,V3_,V4),pl=.62)],'luz',0,'corona');pon(w,[fuego([[0,-.04,.07],[.03*(-1)**i,.22,.085],[-.02*(-1)**i,.46,.055],[0,.66,.03]],.070 if k==0 else .055,8,cs=(F0,F0,F1,F1,F2) if k==0 else (PK,PK,F4,F4,F5),pl=.7)],'luz',0,'coronaI')
# ---- hilos de materia: columnas retorcidas que se estiran y se encienden
for i in range(6):
    w=cuer_(f't{i}_');R_=tab([.185,.165,.135,.105,.078,.050,.014]);m=30;ed=[0,.30,.31,.56,.57,.78,.79,1.];T=[];ck=[]
    for k in range(0,8,2): T+=list(np.linspace(ed[k],ed[k+1],[9,8,7,8][k//2]));ck+=[k//2]*[9,8,7,8][k//2]
    ra=[(VO,V1,V3_),(V1,V2,V4),(V2,F5,F4),('#4a1c90',F4,PK)] if i%2==0 else [(VO,V1,'#3a5ad0'),(V1,V2,'#4a8af0'),(V2,C3,C2),(C3,C2,CY)];V=[];C=[]
    for t,k in zip(T,ck):
        r=R_(t);tw=t*7.+i
        for j in range(m): q=PI2*(j//2*2+(j%2)*1.96)/m;l=(j//2)%3;g=[.80,1.0,1.10][l] if j%2==0 else [1.0,1.10,.80][l];V.append([cos(q+tw)*r*g,t,sin(q+tw)*r*g]);C.append(hx(ra[k][l]))
    F=[(a*m+j,a*m+(j+1)%m,(a+1)*m+(j+1)%m,(a+1)*m+j) for a in range(len(T)-1) for j in range(m)];V=np.array(V);pon(w,[(V,F+[tuple(range(m))],np.array(C))],'brillo',.75,'hilo',ao='te');Z=[el([0,.985,0],[.034,.060,.034],CY if i%2 else PK,None,7,10)]
    for j in range(7): y=.10+.115*j;a=j*2.4+i;r=R_(y)*1.10;z=A3(cos(a),0,sin(a));x=A3(-sin(a),0,cos(a));Z.append(pl(est4(.060-.005*j,.30),.014,[OX,CY,PK][j%3],[z[0]*r,y,z[2]*r],np.stack([x,A3(0,1,0),np.cross(x,[0,1,0])],1)))
    pon(w,Z,'luz',0,'chispas');pon(w,[to([0,.0,0],[(-.05,.15),(-.03,.215),(.02,.230),(.05,.205),(.055,.16)],OR,(0,1,0),20)]+[pua([cos(a)*.205,.03,sin(a)*.205],[cos(a)*.235,.17,sin(a)*.235],.035,OC,k2=OX,n=6,m=6) for a in np.arange(6)*PI_/3],'metal',None,'anclaH',ao='te')
# ---- disco de acrecion que gira (r1)
dc=[F0,F1,F1,F2,F3,F4,F5,'#4a1c90'];df=lambda y,k=1.:(lambda u,v:(lambda r,a:[sin(a)*r,y*(1-.75*v),cos(a)*r])(1.15+.40*v*k,u*PI2));G=[mosaico(df(.034),112,8,esp(dc,7,1.6,112,8,1.4),frente=(0,1,0)),mosaico(df(-.034),112,8,esp(dc,7,1.6,112,8,1.4),frente=(0,-1,0))]
pon('r1',G,'luz',0,'disco',cerrado=False);G=[]
for i in range(26):
    a=PI2*i/26;k=i%2;l=.11+.05*k;P=[A3(sin(a-d)*r,.0,cos(a-d)*r) for d,r in((0,1.50),(.09,1.555),(.20,1.57+l*.5),(.34,1.57+l))];G.append(fuego(P,.050-.012*k,6,cs=(F4,F4,F5,F5,V4) if k else (F3,F4,F4,F5,F5),pl=.5))
pon('r1',G,'luz',0,'discoL');pon('r1',[tb([[sin(a)*1.145,0,cos(a)*1.145] for a in np.linspace(0,PI2,73)],.030,V1,73,7,(0,1,0),False)],'brillo',.7,'discoB',ao='r1');pon('r1',[tb([[sin(a)*1.145,0,cos(a)*1.145] for a in np.linspace(0,PI2,73)]+A3(0,.030,0),.0115,'#ffffff',73,5,(0,1,0),False)],'luz',0,'discoF')
# ---- cinturon de lo que se ha tragado (r2)
def roca(c,k,s):
    v,f=elip([0,0,0],(1,1,1),6,9);q=rg.uniform(.75,1.15,3);v=v*(1+.26*ruido3(v+[s*3.1,0,0],2.2,s))[:,None]*q*k;v=v@giro(*rg.uniform(0,360,3)).T;fv=[];ff=[];fc=[]
    for t in f:
        n=np.cross(v[t[1]]-v[t[0]],v[t[2]]-v[t[0]]);b=len(fv);fv+=[v[x] for x in t];ff.append(tuple(range(b,b+len(t))));fc+=[hx(['#8c84b8','#6a6296','#4c4478'][int(rg.integers(0,3))])]*len(t)
    return np.array(fv)+c,ff,np.array(fc)
def planeta(c,k,cs,an=None,s=0):
    v,f=elip([0,0,0],(1,1,1),14,22);y=v[:,1]+.10*sin(np.arctan2(v[:,0],v[:,2])*3+s);C=np.array([hx(x) for x in cs])[(np.floor((y+1.2)*4.2)%len(cs)).astype(int)];L=[(v@giro(0,0,18).T*k+c,f,C)]
    return L
G=[];B=[];M_=[];Z=[];AN=[];N2=34
for i in range(N2):
    a=PI2*i/N2;r=1.92+.10*sin(i*2.3);y=.075*sin(i*1.7);c=A3(sin(a)*r,y,cos(a)*r);R=giro(0,np.degrees(a))
    if i in(3,14,25): j=(3,14,25).index(i);k=(.165,.135,.150)[j];B+=planeta(c,k,[('#ff9a4a','#ffd27a','#e06a3a'),('#4ac8d8','#a8f4ec','#2a8ab8'),('#e86aa8','#ffb8d8','#a83a8a')][j],None,j);T=R@giro(24,0,16);AN.append(tb([c+T@A3(cos(q)*k*1.65,0,sin(q)*k*1.65) for q in np.linspace(0,PI2,37)],lambda t,q,k=k:k*.24*np.sqrt(1/((cos(q)/.12)**2+(sin(q)/1.)**2)) if 0 else k*.13,[OC,CY,PK][j],37,6,(0,1,0),False)) if j!=1 else None
    elif i%7==1:   # pelotas de tenis
        k=.085;v,f=elip([0,0,0],(1,1,1),10,16);B.append((v*k+c,f,'#d8f03a'));q=np.linspace(0,PI2,33);w=np.stack([cos(q)*.80,sin(q)*.80,.60*cos(2*q)],1);w=nor(w)*1.012;M=giro(*rg.uniform(0,360,3));B.append(tb((w*k)@M.T+c,.0075,'#ffffff',33,5,(0,0,1),False))
    elif i in(9,31):   # copas
        T=R@giro(0,0,-28);ax=T@A3(0,1,0);M_.append(to(c-ax*.05,[(-.10,.072),(-.085,.072),(-.075,.024),(-.02,.020),(.0,.050),(.05,.092),(.12,.108),(.125,.092),(.05,.070)],OR,ax,18));M_+=[tb([c-ax*.05+T@A3(s*.085,.095,0),c-ax*.05+T@A3(s*.155,.085,0),c-ax*.05+T@A3(s*.140,.020,0),c-ax*.05+T@A3(s*.060,.010,0)],.0125,OC,9,6) for s in(1,-1)]
    elif i in(6,20): T=R@giro(rg.uniform(0,40),0,rg.uniform(-40,40));B+=[bx(c+T@A3(0,0,0),[.055,.13,.055],'#e8dcf4',T,.2),bx(c+T@A3(0,.14,0),[.080,.022,.080],'#c0b0dc',T,.2),bx(c+T@A3(0,-.14,0),[.080,.022,.080],'#c0b0dc',T,.2)]
    else: G.append(roca(c,(.115,.075,.095,.060)[i%4],i))
    if i%3==0: p=A3(sin(a+.09)*(r-.12),y+.09,cos(a+.09)*(r-.12));Z.append(pl(est4(.055,.28),.014,OX if i%2 else CY,p,R))
pon('r2',G,'plas',.25,'rocas',ao='r2');pon('r2',B,'brillo',.55,'planetas',ao='r2p');pon('r2',M_,'metal',None,'copas',ao='r2p');pon('r2',Z+[x for x in AN if x],'luz',0,'polvo')
# ---- manos de noche con dedales de oro
def manoO(s,q):
    r=1.25;AZ,AZ2='#4634a8','#7a62e4'
    def palma(e,s_): e.elip([0,.0,.13*r],[.215*r,.095*r,.20*r],AZ,k=.03).elip([0,-.055*r,.15*r],[.17*r,.060*r,.16*r],AZ2,k=.03).elip([0,.0,-.04],[.135*r,.11*r,.12],AZ,k=.05)
    def dedo(e,i,x,z,L,s_): e.cap([[x,0,z-.08*r],[x*1.05,.045*r,z+L*.22],[x*1.09,.035*r,z+L*.52],[x*1.11,-.005,z+L*.88]],[.060*r,.063*r,.052*r,.044*r],AZ,k=.02,n=12)
    def pulg(e,a,b,s_): x=-s_;e.cap([[x*.13*r,-.01,.05*r],[x*.27*r,.01,.17*r],[x*.325*r,-.02,.34*r]],[.066*r,.061*r,.043*r],AZ,k=.03,n=8)
    D_,_=manoJ('m',q,palma,dedo,pulg,3200,lambda V,N,C:np.where((N[:,1]>.45)[:,None],hx('#5a46c8'),C),res=.0125,gl=.8);G=[]
    for i,(x,z,L) in enumerate(D_): pon(f'm{q}{i}b',[tb([[x*1.10,.012,z+L*.60],[x*1.11,.004,z+L*.86],[x*1.13,-.030*r,z+L*1.12],[x*1.14,-.085*r,z+L*1.42]],lambda t,q_:.056*r*(1-max(0,t-.25)/.75 if np.isscalar(t) else 1-np.maximum(0,t-.25)/.75)**.8+.002,lambda t,a_,v:np.where((t<.10)[:,None],hx(OC),np.where((t>.72)[:,None],hx(OX),hx(OR))),12,9)],'metal',None,'garraO',ao='gar');pon(f'm{q}{i}a',[to([x*1.06,.040*r,z+L*.30],[(-.022*r,.064*r),(-.014*r,.076*r),(.014*r,.074*r),(.022*r,.060*r)],OR,(0,.05,1),16)],'metal',None,'anilloD',ao='gar');pon(f'm{q}{i}a',[el([x*1.06,.040*r+.076*r,z+L*.30],[.022*r,.014*r,.022*r],PK if i%2 else CY,None,6,9)],'luz',0,'anilloG')
    pon(f'm{q}pb',[tb([[-s*.310*r,-.012,.26*r],[-s*.325*r,-.02,.36*r],[-s*.30*r,-.06*r,.46*r],[-s*.26*r,-.10*r,.54*r]],lambda t,q_:.054*r*(1-t)**.7+.002,lambda t,a_,v:np.where((t<.12)[:,None],hx(OC),np.where((t>.72)[:,None],hx(OX),hx(OR))),10,8)],'metal',None,'garraO',ao='gar')
    pon('m'+q,[to([0,0,-.05],[(-.12,.150*r),(-.10,.185*r),(-.05,.175*r),(.0,.200*r),(.045,.210*r),(.065,.190*r),(.07,.15*r)],OR,(0,0,1),28)],'metal',None,'puno',ao='m'+q);pon('m'+q,[fuego([[sin(a)*.12*r,cos(a)*.12*r,-.10],[sin(a+.3)*.19*r,cos(a+.3)*.19*r,-.24],[sin(a+.9)*.17*r,cos(a+.9)*.17*r,-.42],[sin(a+1.6)*.10*r,cos(a+1.6)*.10*r,-.60]],.070*r,7,cs=(F2,F3,F4,F5,V4),pl=.8) for a in np.arange(5)*PI2/5],'luz',0,'estela')
    o=A3(0,.085*r,.145*r);pon('m'+q,[to(o,[(-.02,.095*r),(.012,.112*r),(.032,.102*r),(.036,.084*r)],OC,(0,1,0),26)],'metal',None,'amul',ao='am'+q);pon('m'+q,[el(o+[0,.006,0],[.086*r,.040*r,.086*r],'#0a0416',None,8,20)],'brillo',.95,'amulB',ao='am'+q);pon('m'+q,[mosaico(lambda u,v:o+A3(sin(u*PI2)*(.040+.040*v)*r,(.050-.026*v*v)*r+.006,cos(u*PI2)*(.040+.040*v)*r),30,3,esp([F0,F1,F3],4,1.,30,3,.8),frente=(0,1,0))],'luz',0,'amulI',cerrado=False)
two(manoO)
# ---- satelites: cuatro lunas con una rendija de luz por mirada
for i in range(4):
    k=[CY,PK,'#a8ff9a',F1][i];kb=[('#2a4a9a','#3f6cc8','#1c2f6a'),('#8a2c7c','#b8489c','#5c1a58'),('#2c7a5a','#48a87c','#1a4c40'),('#a8562a','#d8803c','#6c3018')][i];n='s%d'%i;v,f=elip([0,0,0],(.225,.225,.225),16,26);y=v[:,1]/.225+.12*sin(np.arctan2(v[:,0],v[:,2])*2+i);C=np.array([hx(x) for x in kb])[(np.floor((y+1.3)*3.6)%3).astype(int)];pon(n,(v,f,C),'brillo',.6,'sat',ao=n)
    al=lambda kx,ky,z,c,m=22:pl([(cos(a)*kx,np.sign(sin(a))*abs(sin(a))**1.25*ky) for a in np.linspace(0,PI2,m,endpoint=False)],.03,c,[0,.02,z],giro(0,0,0));pon(n,[al(.150,.105,.190,VO)],'brillo',.8,'satC',ao=n);pon(n,[al(.122,.078,.206,k)],'luz',0,'satI');pon(n,[al(.034,.066,.222,VO,12)],'brillo',.9,'satP',ao=n+'p');pon(n,[el([.040,.050,.238],[.016,.018,.006],'#ffffff',None,5,8)],'luz',0,'satB')
    T=giro(20,0,[18,-22,14,-16][i]);pon(n,[mosaico(lambda u,v:T@A3(sin(u*PI2)*(.29+.13*v),0,cos(u*PI2)*(.29+.13*v)),44,3,lambda a,j:None if (a==1 and j%11==0) else [k,OX,V4][a],dos=True,frente=lambda V:np.tile(T@A3(0,1,0),(len(V),1)))],'luz',0,'satA',cerrado=False)
# ---- anillo de cometas (fase 1-2) y estallido de fotones (fase 2)
G=[]
for i in range(16):
    a=PI2*i/16;r=1.30;G.append(fuego([A3(sin(a-d)*(r-.10*d),.03*sin(i),cos(a-d)*(r-.10*d)) for d in(0,.10,.20,.32)],.060 if i%2 else .042,7,cs=(F0,F1,F2,F4,F5) if i%2 else ('#ffffff',CY,C2,C3,V3_),pl=.9))
    if i%4==0: G.append(pl(est4(.17,.26,4),.05,OX,[sin(a+.06)*r,.03,cos(a+.06)*r],giro(0,np.degrees(a))))
pon('r3',G,'luz',0,'cometas')
for x in HJ['ex']: pon(x['n'],[fuego([[sin(a+d)*r,cos(a+d)*r,z] for d,r,z in((0,.72,.60),(.12,.90,.70),(.26,1.10,.70),(.46,1.34 if i%2 else 1.20,.60))],.082 if i%2 else .062,8,cs=(F0,F0,F1,F2,F4) if i%2 else ('#ffffff',CY,CY,C2,V4),pl=.6) for i,a in enumerate(np.arange(14)*PI2/14+.1)],'luz',0,'llamaO')
