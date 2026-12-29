from lib import *
from .cabeza import *
def torso_vol(h=.0048):
    v=Vol((-.27,-.21,1.02),(.27,.20,1.66),h)
    for z,w,d,y in((1.500,.165,.112,.012),(1.420,.172,.120,.006),(1.330,.150,.110,.008),(1.240,.128,.098,.008),(1.160,.124,.096,.006),(1.090,.140,.106,.004)): v.mas(v.ell((0,y,z),(w,d,.075)),.05)
    for s in(1,-1): v.mas(v.ell((s*.075,-.070,1.455),(.080,.050,.058),rot(0,s*10,s*-12)),.035);v.mas(v.ell((s*.195,-.010,1.515),(.066,.062,.056)),.05)
    v.mas(v.tubo([(0,.0,1.52),(0,-.012,1.70)],[.078,.070]),.05);return v
def radio(v,z,a,y0=.0):
    d=V3(sin(a),-cos(a),0);t=np.linspace(.02,.32,151);P=V3(0,y0,z)+d*t[:,None];r,_=v.muestra(P);i=np.argmax(r>0);return P[i],d
def tira(P,O,w,c,c2,g=.0045,bord=None,ond=.06):
    """venda: cinta de ancho w sobre los puntos P con normales O"""
    P=np.asarray(P);O=nor(np.asarray(O));T=nor(np.gradient(P,axis=0));B=np.cross(O,T);n=len(P);U=np.array([-1,-.92,-.5,0,.5,.92,1]);V=[];C=[]
    for i in range(n):
        for u in U: V.append(P[i]+B[i]*u*w/2+O[i]*(g*(1-.35*u*u)));C.append(mix(hx(c),hx(c2),np.array([np.clip(abs(u)**4*.8+.05*sin(i*.7+u*3)+ond,0,1)]))[0])
    k=len(V);V=np.array(V);F=[(i*7+j,i*7+j+1,(i+1)*7+j+1,(i+1)*7+j) for i in range(n-1) for j in range(6)]
    if (nrm(V,F)*np.repeat(O,7,0)).sum(1).mean()<0: F=[q[::-1] for q in F]
    V=np.vstack([V,V-np.repeat(O,7,0)*g*1.6]);F+= [tuple(x+k for x in q[::-1]) for q in F]
    for j,z in((0,1),(6,0)):
        for i in range(n-1): q=(i*7+j,(i+1)*7+j,(i+1)*7+j+k,i*7+j+k);F.append(q if not z else q[::-1])
    return V,F,np.vstack([C,C])
def torso(col):
    v=torso_vol();a=[(s*x,-.12+y*.3,z) for s in(1,-1) for x,y,z in()];w=torso_vol()
    # surcos: esternon, pectoral y abdomen
    for z in(1.335,1.275,1.215): v.menos(v.tubo([(-.050,-.118,z),(0,-.112,z-.004),(.050,-.118,z)],.006),.012)
    v.menos(v.tubo([(0,-.128,1.47),(0,-.116,1.34),(0,-.108,1.15)],.006),.014)
    V,F=v.malla();N=nrm(V,F);C=pelaje(V,N)
    x=np.abs(V[:,0]);f=np.clip(-N[:,1]*2-.4,0,1)
    for z in(1.395,1.350,1.305): d=np.abs(V[:,2]-(z-.45*(x-.05)))-.0040;pass   # costillas pintadas de oro
    pon('Torso',V,F,C,'pelo',cerca(TR+['shoulder01.L','shoulder01.R','clavicle.L','clavicle.R'] if 'clavicle.L' in CFG['HU'] else TR,.06),col)
    # gola de pelo que asoma bajo el collar
    G=[]
    for i in range(9): a_=radians(-34+8.5*i);p,o=radio(w,1.452-.012*cos(a_*3),a_);G.append((*tub(spl([p-o*.010+[0,0,.05],p+o*.010,p+o*.014+[0,0,-.045],p+o*.004+[0,0,-.082+.012*abs(i-4)]],10),lambda t:.0165*(1-t)**.65*(.6+t)+.0006,8,up=tuple(o),forma=lambda q:(1,.6)),[N2,N3][i%2]))
    pon('Gola',*une(G),'pelo','spine01',col)
    # vendas de la cintura, cada vuelta a su aire, con un cabo suelto
    G=[];r=np.random.RandomState(4)
    for i in range(8):
        z=1.128+.0225*i;t=r.uniform(-.018,.018);ph=r.uniform(0,6);PP=[radio(w,z+t*cos(a+ph),a) for a in np.linspace(0,2*pi,49)];G.append(tira([p+o*(.002+.0022*(i%2)) for p,o in PP],[o for _,o in PP],.034,MA,M1,.0032))
    PP=[radio(w,1.300+.115*t,-1.9+3.7*t) for t in np.linspace(0,1,34)];G.append(tira([p+o*.006 for p,o in PP],[o for _,o in PP],.034,MA,M1))   # una vuelta que sube al hombro
    pon('Vendas',*une(G),'tela',cerca(TR,.06),col)
def collar(col):
    # usej: siete vueltas de cuentas; la forma baja en pico por delante
    def f(u,v):
        a=(u-.5)*2*pi;c=cos(a);R=np.array([.088+.172*v,.092+(.118 if c>0 else .100)*v]);x=sin(a)*R[0];y=-.012-c*R[1]+.018*v;return V3(x,y,1.668-.105*v**.80-(.62*max(0,abs(x)-.09)**1.25)-(.060*v**1.4*max(0,c)**1.5)-.018*v*max(0,-c))
    nu=129;nv=43;V,F,u,v,ca=malla2(f,nu,nv,.012)
    if nrm(V,F)[:nu*nv,2].mean()<0: F=[q[::-1] for q in F];V,_,u,v,ca=malla2(f,nu,nv,-.012)
    K=[OR,LA,OR,TU,OR,RO,OR,LA,OR];w=np.array([.7,1.5,.45,1.5,.45,1.3,.45,1.7,.8]);b=np.r_[0,np.cumsum(w)/w.sum()];C=np.zeros((len(V),3));N=nrm(V,F);al=np.zeros(len(V))
    for i,k in enumerate(K):
        m=(v>=b[i]-1e-6)&(v<=b[i+1]+1e-6);t=(v[m]-b[i])/(b[i+1]-b[i]);c=np.tile(hx(k),(m.sum(),1))
        if k!=OR: q=(np.arange(len(V))[m]%nu)%4;c=np.where((q<1)[:,None],hx({LA:L1,TU:T1,RO:R1}[k]),c);c=np.where(((q==2)&(t<.5))[:,None],hx({LA:L3,TU:T3,RO:R3}[k]),c);al[m]=.0035*np.sin(pi*t)*(q>0)
        else: al[m]=.0060*np.sin(pi*t)
        C[m]=c
    V=V+N*(al*(ca==0))[:,None];C[ca==1]=hx(ON);W=cerca(['spine01','neck01','upperarm01.L','upperarm01.R'],.03);H={'spine01':1};pon('Collar',V,F,C,'coraza',H,col,imp=1.5);G=[]
    for i in range(44):
        u_=i/44;p=f(u_,1.);q=f(u_,.93);d=nor(p-q)*.6+V3(0,0,-.8);d=nor(d);G.append((*tub([p,p+d*.008,p+d*.020,p+d*.032],[.0025,.0075,.0085,.0010],8),[TU,OR,RO,OR][i%4]))
    pon('Gotas',*une(G),'gema',H,col);V,F=tub([f(u_,0)+V3(0,0,.004) for u_ in np.linspace(0,1,49)],.0100,8,cap=False);pon('RemateCollar',V,F,OR,'metal',H,col)
    return f
def hombrera(col):
    # hombro izquierdo: ala de plumas de la verdad en cuatro capas
    a,b=hue('upperarm01.L',0),hue('upperarm02.L',1);d=nor(b-a);o0=nor(V3(.75,0,.66));o0=nor(o0-d*(o0@d));y=np.cross(d,o0);G=[]
    for k,(t,n,L,w,c,c2,pt) in enumerate(((.62,9,.150,.030,N2,'#2b3f9c',OR),(.40,9,.135,.029,LA,L3,OR),(.18,8,.120,.028,T1,TU,M3),(-.04,7,.105,.027,ON,OR,M3))):
        for i in range(n):
            q=(i-(n-1)/2)/(n-1)*radians(190);o=o0*cos(q)+y*sin(q);p=a+(b-a)*t+o*(.066+.006*(3-k)*.2+.010*k*.6);G.append(pluma(p,d*1+o*.30+V3(0,0,-.10),o,L*(1-.18*abs(q)/1.7),w,c,c2,pt,.006,10))
    pon('AlaHombro',*une(G),'cuerno',{'upperarm01.L':.75,'shoulder01.L':.25},col)
    c=a+o0*.052-d*.010;R=base(o0);G=[(*bola(c,(.058,.058,.030),10,20,R),OR),(*aro(c+o0*.008,R,.050,.0065),OC)];pon('BrocheHombro',*une(G),'metal',{'shoulder01.L':.4,'upperarm01.L':.6},col);pon('GemaHombro',*bola(c+o0*.024,(.028,.028,.016),10,18,R),LA,'gema',{'shoulder01.L':.4,'upperarm01.L':.6},col)
def toga(col):
    # toga del juez: noche por fuera, cielo estrellado por dentro; cae del hombro izquierdo y cruza la espalda
    def f(u,v):
        a=radians(62+(246-62)*u);b=(u-.5)*2;x0,y0=sin(a)*.215,.012-cos(a)*.165;z0=1.590-.030*abs(b)**2-.045*(u>.5)*(b**2)
        ab=.100*v+.115*v**1.6;pl=(.010+.040*v)*sin(u*pi*13+.8*sin(u*9))*min(1,v*3);R=1+ab/.19;x=sin(a)*(.215*R+pl);y=.012-cos(a)*(.165*R+pl)+.150*v*max(0,-cos(a))**.7;return V3(x,y,z0-(1.24+.05*sin(u*7)-.10*u)*v)
    nu,nv=121,70;V,F,u,v,ca=malla2(f,nu,nv,.009);o=(nrm(V,F)[:nu*nv]*(V[:nu*nv]-[0,.0,0])*[1,1,0]).sum(1).mean()
    if o<0: V,F,u,v,ca=malla2(f,nu,nv,-.009);F=[q[::-1] for q in F]
    N=nrm(V,F);fu=ca==0;s=.5+.5*np.sin(u*pi*13+.8*np.sin(u*9));C=mix(hx('#151034'),hx('#2c2468'),np.clip(s*.9+N[:,2]*.3,0,1));C=mix(C,hx('#4a3c98'),np.clip(s*1.3-.85,0,1)*.7)
    D=mix(hx('#241a6a'),hx('#1d6c9c'),np.clip(v*1.1-.1+.3*ruido(V,6,2),0,1));D=mix(D,hx('#8a4cc0'),np.clip(ruido(V,9,5)*1.2-.3,0,1)*.6);C[~fu]=D[~fu]
    e=np.minimum(np.minimum(u,1-u)*5.2,(1-v)*1.24);C=mix(C,hx(OR),np.clip((.030-e)*140,0,1));C=mix(C,hx(TU),np.clip((.0075-np.abs(e-.048))*260,0,1)*fu);C=mix(C,hx(OR),np.clip((.0055-np.abs(e-.066))*260,0,1)*fu)
    W=lambda V:(lambda t:[('spine01',np.clip(1-t*2.2,0,1)),('spine03',np.clip(1-np.abs(t-.45)*2.2,0,1)*(t>0)),('root',np.clip(t*2.2-1,0,1))])(np.clip((1.56-V[:,2])/.75,0,1));W=cads('toga','spine01',f,(.06,.28,.5,.72,.94),5);pon('Toga',V,F,C,'tela',W,col)
    # estrellas y constelaciones: fuera el disco pesado en la balanza, dentro el cielo
    r=np.random.RandomState(7);G=[];n_=lambda u_,v_:nor(np.cross(np.subtract(f(u_+.004,v_),f(u_-.004,v_)),np.subtract(f(u_,v_+.004),f(u_,v_-.004))))
    def estrella(p,n,s_,c):
        R=base(n);V=[p+n*.004];m=8
        for i in range(m): q=2*pi*i/m;l=s_ if i%2==0 else s_*.34;V.append(p+n*.0018+(R[:,0]*cos(q)+R[:,1]*sin(q))*l)
        V.append(p-n*.002);F=[(0,1+i,1+(i+1)%m) for i in range(m)]+[(m+1,1+(i+1)%m,1+i) for i in range(m)];G.append((np.array(V),F,c))
    sg=1 if (n_(.5,.5)@V3(0,1,0))>0 else -1
    for i in range(110):
        u_,v_=r.uniform(.03,.97),r.uniform(.06,.90);nn=n_(u_,v_)*sg;de=i%3>0
        if de: estrella(np.array(f(u_,v_))-nn*.0105,-nn,r.choice([.007,.010,.016]),M3 if i%2 else OC)
        elif v_>.35 or True: estrella(np.array(f(u_,v_))+nn*.002,nn,r.choice([.006,.008]),OR)
    CO=[(.40,.42),(.45,.36),(.50,.33),(.55,.37),(.60,.45),(.50,.33),(.50,.62),(.44,.66),(.56,.66)];CO=[(.64+(a_-.5)*1.25,b_) for a_,b_ in CO];P=0
    for i,j in((0,1),(1,2),(2,3),(3,4),(2,6),(6,7),(6,8)):
        pp=[np.array(f(CO[i][0]+(CO[j][0]-CO[i][0])*t,CO[i][1]+(CO[j][1]-CO[i][1])*t)) for t in np.linspace(0,1,14)];nn=n_(*CO[i])*sg;G.append((*tub([p+n_(CO[i][0]+(CO[j][0]-CO[i][0])*t,CO[i][1]+(CO[j][1]-CO[i][1])*t)*sg*.003 for p,t in zip(pp,np.linspace(0,1,14))],.0040,6),OC))
    for c in CO: nn=n_(*c)*sg;estrella(np.array(f(*c))+nn*.004,nn,.040 if c in(CO[2],CO[0],CO[4]) else .027,OC)
    for c in(CO[0],CO[4]):   # los platillos de la constelacion
        for du in(-.028,.028): G.append((*tub([np.array(f(c[0]+du*1.25*t,c[1]+.10*t))+n_(c[0],c[1])*sg*.004 for t in np.linspace(0,1,8)],.0026,5),OR))
        G.append((*tub([np.array(f(c[0]+.042*t,c[1]+.10+.022*(1-t*t)))+n_(c[0]+.03*t,c[1]+.1)*sg*.004 for t in np.linspace(-1,1,12)],.0075,6),OR))
    pon('Estrellas',*une(G),'luz',W,col)
