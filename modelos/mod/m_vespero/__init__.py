from lib import *
NO,N2,N3,VI,OR,ON,OC,RO,R1,PE='#14132e','#2a2858','#4a46a0','#6a3cc0','#f0be3c','#a8701a','#fff0b0','#d8243c','#7a1028','#e8e3f2'
S1={'spine01':1}
def eclipse(col):
    # sol negro: disco hueco de noche con corona de rayos y fases de la luna grabadas
    k=hue('head',0);c=V3(0,k[1]+.205,k[2]+.115);R=np.stack([V3(1,0,0),nor(V3(0,-.10,1)),nor(V3(0,-1,-.10))],1);G=[];r=.300
    P=lambda a,q,h=0:c+R[:,0]*sin(a)*q+R[:,1]*cos(a)*q+R[:,2]*h
    n=96;V=[P(a,q,h) for q,h in((r-.030,.006),(r-.004,.012),(r+.018,.006),(r+.018,-.008),(r-.030,-.008)) for a in np.linspace(0,2*pi,n,endpoint=False)];F=[(i*n+j,i*n+(j+1)%n,((i+1)%5)*n+(j+1)%n,((i+1)%5)*n+j) for i in range(5) for j in range(n)];V=np.array(V);F=F if (nrm(V,F)[n:2*n]@R[:,2]).mean()>0 else [q[::-1] for q in F];C=np.repeat(np.array([hx(NO),hx(N2),hx(OR),hx(ON),hx(NO)]),n,0);G.append((V,F,C))
    for q,g in((r-.030,.0060),(r+.018,.0075)): G.append((*tub([P(a,q,.004) for a in np.linspace(0,2*pi,97)],g,8,cap=False),OR))
    for i in range(24):   # rayos: uno largo, uno corto, uno ondulado
        a=2*pi*i/24
        if abs(((a+pi)%(2*pi))-pi)>2.45: continue
        L=(.150 if i%6==0 else .100) if i%2==0 else .058;w=.0165 if i%2==0 else .010;on=.018*(i%4==2);pp=[P(a+on*sin(t*pi*2)*.9,r+.014+L*t,.004) for t in np.linspace(0,1,8)];G.append((*tub(pp,lambda t:w*(1-t)**.8+.0006,8,up=tuple(R[:,2]),forma=lambda q:(.42,1)),[OR,OC][i%2] if i%6 else OC))
        if i%6==0: G.append((*bola(P(a,r+.014+L,.004),.0085,7,10),OR))
    pon('SolNegro',*une(G),'metal',S1,col,imp=1.5);G=[]
    for i in range(9):
        a=radians(-116+29*i);f=abs(i-4)/4;q=P(a,r-.008,.013);G.append((*bola(q,(.0125,.0125,.006),7,14,R),PE if i!=4 else RO))
        if 0<f<1: G.append((*bola(q+R[:,0]*.010*np.sign(i-4)*(1.2-f)+R[:,2]*.004,(.0115,.0115,.005),7,14,R),NO))
    pon('Fases',*une(G),'gema',S1,col)
    # sujecion: dos brazos de oro que salen del cuello de la capa
    G=[]
    for s in(1,-1): G.append((*tub(spl([(s*.075,k[1]+.120,k[2]-.150),(s*.110,k[1]+.200,k[2]-.120),(s*.150,k[1]+.215,k[2]-.105),P(s*2.45,r-.02)],16),lambda t:.0125*(1-.35*t),9),ON))
    pon('BrazosSol',*une(G),'metal',S1,col)
def manto(col):
    # manto de cuervo: cuatro alturas de plumas largas, negro azulado con filo de oro y violeta por debajo
    r=np.random.RandomState(3)
    for s,n in((1,'L'),(-1,'R')):
        a,b=hue('upperarm01.'+n,0),hue('upperarm02.'+n,1);G=[]
        for k,(m,L,w,z,R0) in enumerate(((11,.250,.034,-.010,.030),(10,.200,.032,.014,.018),(8,.150,.029,.034,.006),(6,.105,.026,.050,-.006))):
            for i in range(m):
                t=i/(m-1);an=radians(-78+156*t);d=nor(V3(s*cos(an)*1.0,sin(an)*.95,-.62+.10*k-.10*abs(sin(an))));o=nor(V3(s*cos(an)*.55,sin(an)*.55,.80));p=a+V3(s*(-.030+R0*cos(an)),sin(an)*.050,.030+z);LL=L*(.90+.18*r.rand())*(1-.15*abs(sin(an)));G.append(pluma(p,d,o,LL,w,[NO,N2,NO,N2][(i+k)%4],[N3,N3,VI][(i+k)%3],OR if (i+k)%2==0 else OC,-.030,9))
        pon('Manto.'+n,*une(G),'cuerno',{'upperarm01.'+n:.55,'shoulder01.'+n:.25,'spine01':.20},col,imp=1.2);G=[]
        # craneo de cuervo en oro sobre cada hombro
        c=a+V3(s*.030,-.030,.098);R=base(nor(V3(s*.55,-.80,-.10)),(0,0,1));X,Y,Z=-R[:,1]*0+R[:,0],R[:,1],R[:,2];up=V3(0,0,1);sd=nor(np.cross(Z,up));up=np.cross(sd,Z);B=np.stack([sd,up,Z],1);v=Vol(c-.12,c+.15*np.abs(Z)+.10,.0045);v.mas(v.ell(c,(.036,.034,.046),B));v.mas(v.tubo(spl([c+Z*.030,c+Z*.080+up*.004,c+Z*.125-up*.018,c+Z*.142-up*.040],12),np.linspace(.025,.002,12)),.018)
        for q in(1,-1): v.menos(v.ell(c+sd*q*.028+up*.008+Z*.018,(.013,.014,.014)),.006)
        V,F=v.malla();N=nrm(V,F);C=mix(hx(ON),hx(OR),np.clip(N@up*.7+.5,0,1));C=mix(C,hx(OC),np.clip(N@up*1.6-1,0,1));pon('Craneo.'+n,V,F,C,'metal',{'upperarm01.'+n:.55,'shoulder01.'+n:.45},col);pon('OjosCraneo.'+n,*une([(*bola(c+sd*q*.026+up*.008+Z*.018,.0085,7,10),'#ff3a4a') for q in(1,-1)]),'luz',{'upperarm01.'+n:.55,'shoulder01.'+n:.45},col)
def diosas(col):
    # las tres lunas de las diosas, presas en cadenas sobre el pecho
    y=hue('spine01',0)[1];z=hue('spine01',0)[2];G=[];Q=[]
    for i,(x,zz,c) in enumerate(((-.062,.005,'#ff5a6a'),(0,-.040,'#fff6e0'),(.062,.005,'#46e0d0'))):
        p=V3(x,y-.212+abs(x)*.40,z+zz-.055);R=base(nor(V3(x*2,-1,.1)));G.append((*aro(p,R,.027,.0050,26,7),OR));G.append((*aro(p,R,.018,.0030,22,6),ON));Q.append((*bola(p,(.0165,.0165,.009),9,16,R),c));
        for j in range(8): t=2*pi*j/8;G.append((*bola(p+R[:,0]*cos(t)*.030+R[:,1]*sin(t)*.030,.0040,5,7),OC))
        for j in range(12): t=j/11;w=p+V3(0,.0,.027)+(V3(np.sign(x)*.105 if x else 0,y-.095,z+.150)-p-V3(0,0,.027))*t+V3(0,-.030*sin(pi*t),-.015*sin(pi*t));G.append((*bola(w,(.0052,.0052,.0068),5,7),[OR,ON][j%2]))
    pon('CadenasDiosas',*une(G),'metal',{'spine01':.6,'spine02':.4},col);pon('LunasPresas',*une(Q),'luz',{'spine01':.6,'spine02':.4},col)
def garras(col):
    for k in range(1,6):
        a,b,c=hue(f'finger{k}-2.L',0),hue(f'finger{k}-3.L',0),hue(f'finger{k}-3.L',1);d=nor(c-b);g=nor(d+V3(0,0,-.5));pon(f'Garra{k}',*une([(*tub([a+(b-a)*.35,b,c,c+d*.022,c+g*.052],[.0135,.0145,.0125,.0085,.0008],10),OR),(*aro(b,base(d),.0150,.0030,16,6),ON)]),'metal',f'finger{k}-3.L',col)
    a,b=hue('lowerarm01.L',0),hue('wrist.L',0)
def barba(col):
    T=lib_ta();c0=CFG['cab'][0];p=lambda a,u,f:c0+T.sobre(a,u,f);q=p(0,0,.10)+[0,.012,-.050];G=[(*tub(spl([q+[0,.02,.006],q,q+[0,-.006,-.024],q+[0,.002,-.050]],14),lambda t:.0110*(1-t)**.6*(.6+.8*min(1,t*4))+.0006,8,up=(0,-1,0),forma=lambda q:(1,.7)),PE)]
    pon('Perilla',*une(G),'cabello',{'head':1},col)
def lib_ta():
    import lib;return lib.TA
PARTES=[eclipse,manto,diosas,garras,barba]
TOPE=17000
