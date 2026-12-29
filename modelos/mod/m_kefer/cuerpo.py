from lib import *
from .cabeza import T0,T1,T2,T3,T4,OR,ON,OC,CR,C2,C3,RO,R2,R3,CU,K2,K3,NE,LO,L2,MO,M2,grad
def tronco(col):
    # vientre crema por placas que montan unas sobre otras
    v=Vol((-.26,-.23,.90),(.26,.20,1.46),.0050)
    for z,w,d in((1.385,.165,.118),(1.300,.182,.132),(1.215,.180,.134),(1.135,.168,.128),(1.060,.157,.124),(.990,.160,.126)): v.mas(v.ell((0,.012,z),(w,d,.062)),.010)
    V,F=v.malla();N=nrm(V,F);C=mix(hx(C2),hx(CR),np.clip(N[:,2]*.7+.62,0,1));C=mix(C,hx(C3),np.clip(-N[:,1]*1.2-.45,0,1)*.7);C=mix(C,hx('#8a5c34'),np.clip(-N[:,2]*1.1-.35,0,1)*.8);C=mix(C,hx(T1),np.clip((V[:,1]-.03)/.05,0,1));pon('Vientre',V,F,C,'cuerno',cerca(TR,.06),col)
    # chaleco de cuero abierto, con ribete, botones y pespunte
    v=Vol((-.27,-.24,.94),(.27,.21,1.46),.0050)
    for z,w,d in((1.385,.180,.132),(1.300,.198,.148),(1.215,.196,.150),(1.135,.184,.145),(1.060,.174,.141),(.990,.180,.145)): v.mas(v.ell((0,.012,z),(w,d,.075)),.045)
    x,y,z=v.P[...,0],v.P[...,1],v.P[...,2];ab=.070+.055*np.clip((z-1.20)/.18,0,1)+.030*np.clip((1.06-z)/.10,0,1);v.y(np.where(y<.03,ab-np.abs(x),-1).astype(np.float32),.008);v.y((.968+.05*np.abs(x)*4-z).astype(np.float32),.006)
    V,F=v.malla();N=nrm(V,F);C=mix(hx(CU),hx(K3),np.clip(.35+.5*ruido(V,14,3)+N[:,2]*.4,0,1));C=mix(C,hx(K2),np.clip(-N[:,2]-.1,0,1)*.7);a=.070+.055*np.clip((V[:,2]-1.20)/.18,0,1)+.030*np.clip((1.06-V[:,2])/.10,0,1);b=np.abs(V[:,0])-a;fr=V[:,1]<.02;C=mix(C,hx(K2),np.clip((.016-b)*140,0,1)*fr);C=mix(C,hx(LO),((np.abs(b-.024)<.0032)&fr&((V[:,2]*62)%1<.62)).astype(float));pon('Chaleco',V,F,C,'cuero',cerca(TR,.06),col)
    from mathutils.bvhtree import BVHTree
    bv=BVHTree.FromPolygons([tuple(q) for q in V],[tuple(map(int,f)) for f in F]);G=[]
    def fuera(x,z,d=(0,1,0),y0=-.6): h=bv.ray_cast((x,y0,z),d);return None if h[0] is None else (np.array(h[0]),np.array(h[1]))
    for z in(1.045,1.120,1.195):
        h=fuera(.104 if z<1.2 else .110,z)
        if h: G.append((*bola(h[0]+h[1]*.003,(.0125,.0125,.0065),7,12,np.stack([nor(np.cross((0,0,1),h[1])),np.cross(h[1],nor(np.cross((0,0,1),h[1]))),h[1]],1)),OR))
    pon('Botones',*une(G),'metal',cerca(['spine04','spine03','spine02'],.04),col)
    # bandolera con frascos de arena de colores
    L=[]
    for x,z in((.165,1.385),(.115,1.310),(.050,1.230),(-.020,1.150),(-.090,1.075),(-.150,1.010)):
        h=bv.ray_cast((x,-.6,z),(0,1,0));y=-.12 if h[0] is None else h[0][1];h2=[q for q in[y] ];L.append((x,min(y,-.118+.9*x*x)-.010,z))
    P=spl([(.190,-.030,1.420)]+L+[(-.185,-.030,.985)],40);V,F=tub(P,.024,10,up=(0,-1,0),forma=lambda q:(1.05,.30));C=np.tile(hx(K2),(400,1));C[np.tile(np.isin(np.arange(10),(0,1,4,5,6,9)),40)]=hx(CU);pon('Bandolera',V,F,C,'cuero',cerca(TR,.06),col);G=[];M=[]
    for t,k in((.30,'#ff8a3c'),(.42,'#38d0b0'),(.54,'#f6d24a'),(.66,'#a86ae8')):
        i=int(t*39);q=P[i];T=nor(P[i+1]-P[i]);up=nor(V3(.62,0,.78));c=q+[0,-.018,0];G.append((*tub([c-up*.030,c-up*.028,c+up*.012,c+up*.018],[.006,.0135,.0135,.008],12),k));M.append((*tub([c+up*.016,c+up*.030],[.0092,.0078],10),LO));M.append((*tub([c-T*.017+[0,.0,0],c+[0,-.0155,0],c+T*.017],.0045,6),K3))
    pon('Frascos',*une(G),'coraza',cerca(['spine03','spine02','spine01'],.06),col);pon('Corchos',*une(M),'cuero',cerca(['spine03','spine02','spine01'],.06),col)
def coraza(col):
    # manto: pronoto que cae sobre los hombros, abierto por delante como solapas
    H={'spine01':1.};v=Vol((-.36,-.24,1.26),(.36,.30,1.60),.0055);x,y,z=v.P[...,0],v.P[...,1],v.P[...,2];zc=1.462-.62*x**2-.55*np.abs(x)**3*4-.28*np.maximum(0,y-.06)-.25*np.maximum(0,-y-.02)
    r=np.hypot(x/.318,(y-.030)/np.where(y>.03,.215,.200));d=np.maximum(np.abs(z-zc)-(.020*np.sqrt(np.clip(1-np.clip(r,0,1)**6,0,1))+.004),(r-1)*.20);v.mas(d.astype(np.float32))
    for s in(1,-1): v.mas(v.tubo(spl([P_(s,.24,.02,1.425),P_(s,.300,.030,1.408),P_(s,.350,.040,1.440)],8),np.linspace(.036,.004,8)),.03)
    v.menos(np.maximum(np.abs(x)-(.050+.85*np.maximum(0,1.47-z)*0-.55*(y+.02)),y+.02).astype(np.float32),.02);v.menos(v.ell((0,-.02,1.50),(.120,.115,.12)),.015)
    V,F=v.malla();N=nrm(V,F);C=mix(hx(T1),hx(T2),np.clip(N[:,2]+.2,0,1));C=mix(C,hx(T3),np.clip(N[:,2]*1.2-.55+.25*ruido(V,10,1),0,1));C=mix(C,hx(T4),np.clip(N[:,2]*1.6-1.15+.4*ruido(V,14,6),0,1)*.6);C=mix(C,hx(M2),np.clip(-N[:,2]-.2,0,1));r=np.hypot(V[:,0]/.318,(V[:,1]-.03)/np.where(V[:,1]>.03,.215,.2))
    for k,(rr,co) in enumerate(((.80,OR),(.735,T0))): C=mix(C,hx(co),np.clip((.018-np.abs(r-rr))*90,0,1)*(N[:,2]>.15))
    q=np.degrees(np.arctan2(V[:,0],V[:,1]-.03));tri=(np.abs(((q/15)%1)-.5)*2);C=mix(C,hx(OR),np.clip((.10-np.abs(r-.885-.0)-tri*.055)*60,0,1)*0+np.clip((.045*(1-tri)-np.abs(r-.90))*60,0,1)*(N[:,2]>.15));pon('Manto',V,F,C,'coraza',H,col)
    A=np.radians(np.linspace(22,338,90));G=[]
    E=np.array([[sin(a)*.318,.03-cos(a)*(.200 if cos(a)>0 else .215),0] for a in A]);E[:,2]=1.462-.62*E[:,0]**2-2.2*np.abs(E[:,0])**3-.28*np.maximum(0,E[:,1]-.06)-.25*np.maximum(0,-E[:,1]-.02);V,F=tub(E,.0085,8);pon('RibeteManto',V,F,OR,'metal',H,col)
    # cuello alto levantado, forrado de morado
    n=37;m=9;V=[];Q=np.radians(np.linspace(52,308,n));T_=np.linspace(0,1,m)
    for c in(0,1):
        for t in T_:
            for a in Q:
                b=abs(np.degrees(a)-180)/128;al=.205*(1-.50*b**2.4)*(1+.06*cos((np.degrees(a)-180)/128*pi*3));r=.140+.135*t**1.2*(1-.22*b)-(.013 if c else 0);V.append([sin(a)*r,.012-cos(a)*r*.98,1.425+al*t+(.004 if c else 0)])
    V=np.array(V);F=[];k=n*m;ix=lambda c,i,j:c*k+i*n+j
    for i in range(m-1):
        for j in range(n-1): F.append((ix(0,i,j),ix(0,i,j+1),ix(0,i+1,j+1),ix(0,i+1,j)));F.append((ix(1,i,j),ix(1,i+1,j),ix(1,i+1,j+1),ix(1,i,j+1)))
    for j in range(n-1): F.append((ix(0,m-1,j),ix(0,m-1,j+1),ix(1,m-1,j+1),ix(1,m-1,j)));F.append((ix(0,0,j),ix(1,0,j),ix(1,0,j+1),ix(0,0,j+1)))
    for i in range(m-1):
        for j,z in((0,1),(n-1,0)): q=(ix(0,i,j),ix(0,i+1,j),ix(1,i+1,j),ix(1,i,j));F.append(q if z else q[::-1])
    tt=np.tile(np.repeat(T_,n),2);C=mix(hx(T1),hx(T3),tt**1.3);C[k:]=mix(hx(M2),hx(MO),tt[k:]);pon('Cuello',V,F[::1],C,'coraza',H,col,sub=1);V2,F2=tub(V[(m-1)*n:m*n]*.5+V[k+(m-1)*n:k+m*n]*.5+[0,0,.003],.0095,8);pon('RibeteCuello',V2,F2,OR,'metal',H,col);G=[]
    for j in(0,n-1): G.append((*bola(V[(m-1)*n+j]+[0,0,.004],.0150,8,12),RO))
    pon('GemasCuello',*une(G),'coraza',H,col)
    # hombreras
    for s,nn in((1,'L'),(-1,'R')):
        G=[];v=Vol((min(s*.18,s*.42),-.16,1.18),(max(s*.18,s*.42),.13,1.44),.0036);a=hue('upperarm01.'+nn,0);b=hue('upperarm02.'+nn,1);d=nor(b-a)
        R=np.stack([nor(np.cross(d,(0,1,0))),nor(np.cross(d,np.cross(d,(0,1,0)))),d],1)
        for k_,(t,w,l) in enumerate(((.02,.098,.070),(.30,.086,.060))):
            c=a+(b-a)*t+[s*.006,0,.004];q=v.ell(c,(w,w*.98,l),R);q2=v.ell(c-d*.0+d*.016,(w-.013,w*.98-.013,l),R);q=np.maximum(q,-q2);q=np.maximum(q,v.plano(c+d*.012,d));v.mas(q,.0)
        V,F=v.malla();N=nrm(V,F);u=(V-a)@d;C=mix(hx(T1),hx(T3),np.clip(N[:,2]*.8+.25+.2*ruido(V,14,2),0,1));C=mix(C,hx(T4),np.clip(N[:,2]*1.5-1.0,0,1)*.6);
        for t in(.02,.30): C=mix(C,hx(OR),np.clip((.0125-np.abs(u-t*np.linalg.norm(b-a)-.004))*170,0,1))
        pon('Hombrera.'+nn,V,F,C,'coraza',{'upperarm01.'+nn:.75,'shoulder01.'+nn:.25},col)
def gabardina(col):
    # elitros: los faldones de la gabardina, huecos, abiertos y con el forro morado
    for s,nn in((1,'L'),(-1,'R')):
        R=rot(7,s*-7,s*9);c=P_(s,.118,.085,.955);v=Vol((min(s*-.02,s*.40),-.12,.36),(max(s*-.02,s*.40),.42,1.46),.0068);e=v.ell(c,(.168,.173,.505),R);i=v.ell(c+[0,-.003,-.006],(.144,.149,.480),R);d=np.maximum(e,-i);d=np.maximum(d,v.plano(c+[s*.030,-.028,0],nor(V3(s*.35,-1,.06))));d=np.maximum(d,v.plano((s*.008,0,0),(-s,0,0)));v.mas(d);V,F=v.malla(3);N=nrm(V,F);L=(V-c)@R;h=(1.44-V[:,2])/1.0;den=((V-c)*nor(V-c)).sum(1);k=np.linalg.norm(L/[.156,.161,.4925],axis=1);fuera=(k>1.0)&((N*(V-c)).sum(1)>-.01)
        a=np.arctan2(L[:,0]*s,L[:,1]);C=mix(hx(T1),hx(T2),np.clip(1-h*1.1,0,1));C=mix(C,hx(T3),np.clip(N[:,2]*.6+N[:,1]*.55-.25+.3*ruido(V,7,s),0,1)*.9);C=mix(C,hx(T4),np.clip(N[:,1]*.8+N[:,2]*.8-.85+.45*ruido(V,10,4),0,1)*.6);ray=np.abs(((a*3.0+.25)%1)-.5);C=mix(C,hx(T0),np.clip((.175-ray)*9,0,1)*.85*np.clip((.45-np.abs(L[:,2]))*14,0,1));V=V-N*(.0050*np.exp(-(ray/.12)**2)*fuera*(np.abs(L[:,2])<.43))[:,None]
        # sol grabado en oro en cada faldon
        q=V-(c+R@V3(s*.030,.165,.06));x=q@R[:,0];z=q@R[:,2];rr=np.hypot(x,z);an=np.arctan2(z,x);sol=np.minimum(np.abs(rr-.040)-.0055,np.maximum(np.abs(rr-.066)-.014*(1+0*an),np.abs(((an*6/pi)%1)-.5)*.10-.016));C=mix(C,hx(OR),np.clip(-sol*300+.5,0,1)*(N[:,1]>.1)*fuera);C[~fuera]=mix(hx(M2),hx(MO),np.clip(V[~fuera,2]-.4,0,1));W=lambda V,nn=nn:(lambda t:[('spine02',1-t),('spine04',t)])(np.clip((1.15-V[:,2])/.35,0,1)*.55);W=cadena('fal'+nn,'spine01',[P_(s,.115,.215,1.42),P_(s,.150,.245,1.17),P_(s,.170,.260,.92),P_(s,.180,.262,.67),P_(s,.170,.240,.44)],r=.05,g=5,k=16,kf=.3,d=.86,c=64);pon('Faldon.'+nn,V,F,C,'coraza',W,col)
        # filo de oro siguiendo el borde abierto
        n0=nor(V3(s*.35,-1,.06));p0=c+[s*.030,-.028,0];E=[]
        for t in np.linspace(-.93,.93,46):
            q=[c+R@V3(s*sin(f)*.1575*sqrt1(t),cos(f)*.1625*sqrt1(t),t*.495) for f in np.linspace(0,pi,60)];E.append(q[int(np.argmin([abs((p-p0)@n0) for p in q]))])
        V,F=tub(spl(E[::3]+[E[-1]],60),.0078,8);pon('FiloFaldon.'+nn,V,F,OR,'metal',W,col)
        G=[]   # alas ambar asomando por debajo
        for j,(dx,lz,y) in enumerate(((.050,.62,.215),(.130,.56,.180),(.200,.47,.120))):
            P=spl([P_(s,dx*.6+.03,y-.03,.92),P_(s,dx+.03,y+.010,.66),P_(s,dx*1.25+.03,y+.050,1.0-lz)],14);V,F=tub(P,lambda t:.010+.062*sin(pi*min(1,.12+t*.80))**.8*(1-t**6),12,up=(s*.5,-1,0),forma=lambda q:(1,.10));u=np.repeat(np.linspace(0,1,14),12);C=mix(hx('#ffce62'),hx('#e8743a'),u**1.4);ve=np.tile(np.arange(12)%3==0,14);C[ve]=hx('#8a3c1c');G.append((V,F,C))
        pon('Alas.'+nn,*une(G),'cuerno',W,col)
def sqrt1(t): return np.sqrt(max(0,1-t*t))
def panuelo(col):
    H={'spine01':.7,'neck01':.3};G=[]
    for k,(z,rx,ry,g,inc) in enumerate(((1.470,.128,.122,.040,4),(1.505,.108,.104,.034,-5))):
        n=72;A=np.linspace(0,2*pi,n+1);P=np.array([[sin(a)*rx,-.026-cos(a)*ry,z+.016*sin(a*2+k)-.022*cos(a)*(1 if k==0 else .5)+x_(a,inc,rx)] for a in A]);m=16;V=[]
        T,F=tub(P,1.,m,cap=False);V=[]
        for i in range(n+1):
            c=P[i];e=nor(V3(sin(A[i]),-cos(A[i]),0))
            for q in np.linspace(0,2*pi,m,endpoint=False): w=g*(1+.16*sin(q*5+A[i]*3)+.10*sin(A[i]*7+q*2));V.append(c+e*cos(q)*w*.80+V3(0,0,1)*sin(q)*w*.92)
        V=np.array(V);N=nrm(V,F);C=mix(hx(R2),hx(RO),np.clip(.55+N[:,2]*.6+.3*np.sin(np.tile(np.linspace(0,2*pi,m,endpoint=False),n+1)*5+np.repeat(A,m)*3),0,1));f=np.tile(np.arange(m),n+1);a=np.repeat(np.arange(n+1),m);C=mix(C,hx(CR),((np.isin(f%8,(1,2)))&(a%6<2)).astype(float)*.9);G.append((V,F,C))
    pon('Panuelo',*une(G),'tela',H,col);c=V3(.092,-.150,1.462);V,F=bola(c,(.034,.028,.030),10,14,rot(0,20,20));V+=nor(V-c)*(.004*np.sin((V[:,2]-c[2])*220+V[:,0]*150))[:,None];pon('Nudo',V,F,RO,'tela','spine01',col)
    for i,(Q,w) in enumerate((([c,c+[.040,-.026,-.052],c+[.050,-.030,-.120],c+[.078,-.026,-.180]],.040),([c,c+[.060,-.010,-.020],c+[.120,.004,-.062],c+[.158,.010,-.128]],.034))):
        P=spl(Q,18);t=np.linspace(0,1,18);V=[];m=9
        T=nor(np.gradient(P,axis=0));x=nor(np.cross(T,(0,-1,0)))
        for sgn in(1,-1):
            for a in range(18):
                for b in range(m): u=b/(m-1)*2-1;an=w*(.35+.75*t[a]**.8);V.append(P[a]+x[a]*u*an+nor(np.cross(x[a],T[a]))*(.012*sin(u*4+t[a]*6)*(.3+t[a])+sgn*.0032)-T[a]*(0 if a<17 else .018*abs((b%2)-.0)))
        V=np.array(V);F=[];k=18*m
        for a in range(17):
            for b in range(m-1): F.append((a*m+b,a*m+b+1,(a+1)*m+b+1,(a+1)*m+b));F.append((k+a*m+b,k+(a+1)*m+b,k+(a+1)*m+b+1,k+a*m+b+1))
        bd=[a*m for a in range(18)]+[17*m+b for b in range(1,m)]+[a*m+m-1 for a in range(16,-1,-1)]+[b for b in range(m-2,0,-1)]
        for a in range(len(bd)): p,q=bd[a],bd[(a+1)%len(bd)];F.append((p,q,q+k,p+k))
        tt=np.tile(np.repeat(t,m),2);C=np.tile(hx(RO),(2*k,1));C[(tt*8%1)<.0]=hx(R2);C=mix(C,hx(CR),(np.abs(tt-.86)<.045).astype(float));C=mix(C,hx(OR),(tt>.97).astype(float));pon(f'PuntaPanuelo{i}',V,F,C,'tela','spine01',col)
def x_(a,inc,r): return sin(a)*r*np.tan(radians(inc))
