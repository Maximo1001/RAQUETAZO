from lib import *
from .cabeza import *
from .cuerpo import radio,tira,torso_vol
LA_=[(1,'L'),(-1,'R')]
def enrolla(v,P,z0,z1,n,w,c=MA,c2=M1,g=.0034,des=0,sem=0,extra=.0015):
    """vendas en espiral sobre un tubo de eje P (dentro del volumen v)"""
    P=np.asarray(P);m=len(P);G=[];r=np.random.RandomState(sem);T=nor(np.gradient(P,axis=0));L=n*30;Q=[];O=[];x=nor(np.cross(T[0],V3(.2,1,.1)))
    for i in range(L):
        t=z0+(z1-z0)*i/(L-1);k=min(m-1,t*(m-1));j=int(min(m-2,k));p=P[j]+(P[j+1]-P[j])*(k-j);d=T[j];x=nor(x-d*(x@d));y=np.cross(d,x);a=i*2*pi/30+des;o=x*cos(a)+y*sin(a);tt=np.linspace(.01,.16,90);q,_=v.muestra(p+o*tt[:,None]);h=int(np.argmax(q>0));Q.append(p+o*(tt[h]+extra+.0022*((i//30)%2))+d*.006*sin(a*1.0+(i//30)*1.7));O.append(o)
    return tira(Q,O,w,c,c2,g)
def brazos(col):
    for s,n in LA_:
        a,b,c=hue('upperarm01.'+n,0),hue('upperarm02.'+n,1),hue('lowerarm02.'+n,1);U=['upperarm01.'+n,'upperarm02.'+n,'lowerarm01.'+n,'lowerarm02.'+n];w0,w1=hue('wrist.'+n,0),hue('wrist.'+n,1);mt=[hue(f'metacarpal{k}.{n}',1) for k in(1,2,3,4)];DE=[[hue(f'finger{k}-1.{n}',0)]+[hue(f'finger{k}-{j}.{n}',1) for j in(1,2,3)] for k in(1,2,3,4,5)]
        lo=np.minimum(np.minimum(a,b),c)-.10;hi=np.maximum(np.maximum(a,b),c)+.10;v=Vol(lo,hi,.0050);A=spl([a-nor(b-a)*.02,a+(b-a)*.35,a+(b-a)*.7,b],16);v.mas(v.tubo(A,np.interp(np.linspace(0,1,16),[0,.3,.65,1],[.058,.055,.046,.041])));B=spl([b,b+(c-b)*.28,b+(c-b)*.7,w0],16);v.mas(v.tubo(B,np.interp(np.linspace(0,1,16),[0,.28,.7,1],[.042,.048,.036,.031])),.02)
        e=nor(b-(a+c)/2);v.mas(v.tubo([b+e*.02,b+e*.055+[0,0,.004],b+e*.085+[0,0,.020]],[.022,.013,.0015]),.015)   # mechon del codo
        V,F=v.malla();N=nrm(V,F);pon('Brazo.'+n,V,F,pelaje(V,N),'pelo',cerca(U,.05),col);d=nor(b-a);G=[]
        if n=='R':   # brazalete alto de oro con lapislazuli
            c_=a+(b-a)*.42;R=base(d)
            for dz,g,k in((-.020,.0068,OR),(0,.0125,LA),(.020,.0068,OR)): G.append((*aro(c_+d*dz,R,.055,g,32,9,forma=lambda q:(.55,1.1)),k))
            o=nor(V3(-.8,-.55,.2));o=nor(o-d*(o@d));G.append((*bola(c_+o*.060,(.017,.017,.010),8,14,base(o)),RO));pon('BrazaleteAlto',*une(G),'metal',{'upperarm01.R':.5,'upperarm02.R':.5},col)
        # antebrazo vendado y puno de oro
        V,F,C=enrolla(v,B,.10,.74,6 if n=='L' else 7,.036,sem=3+s,des=s);pon('VendasBrazo.'+n,V,F,C,'tela',cerca(U[2:],.03),col);d=nor(c-b);R=base(nor(w0-(b+(c-b)*.7)));q=w0-R[:,2]*.030;G=[];m=36
        pr=[(-.052,.041),(-.050,.0455),(-.040,.0450),(-.030,.0435),(-.010,.0420),(.012,.0425),(.026,.0460),(.030,.0480),(.032,.0440)];V=np.array([q+R[:,2]*z_+(R[:,0]*cos(t)+R[:,1]*sin(t))*r_ for z_,r_ in pr for t in np.linspace(0,2*pi,m,endpoint=False)]);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(len(pr)-1) for j in range(m)];G.append((V,F,OR))
        for dz,k,r_ in((-.026,LA,.0445),(.002,TU,.0430)): G.append((*aro(q+R[:,2]*dz,R,r_,.0052,36,7),k))
        G.append((*aro(q+R[:,2]*.029,R,.0475,.0050,36,7),OC));pon('Puno.'+n,*une(G),'metal','lowerarm02.'+n,col)
        if n=='R':   # cabo de venda suelto
            o=nor(V3(-.3,.5,-.8));p=b+(c-b)*.30+V3(-.005,.040,-.030);P=spl([p,p+[-.010,.030,-.050],p+[.004,.040,-.115],p+[-.014,.055,-.180]],20);pon('CaboVenda',*tira(P,np.tile(V3(-.5,.85,.1),(20,1)),.030,MA,M1,.0030),'tela',{'lowerarm01.R':1},col)
        # mano larga y elegante, con dedales de oro
        lo=np.minimum.reduce([w0]+[D[3] for D in DE])-.06;hi=np.maximum.reduce([w0]+mt+[D[0] for D in DE])+.06;v=Vol(lo,hi,.0033);v.mas(v.tubo([w0-R[:,2]*.03,w0,w1],[.033,.032,.031]))
        for q_ in mt: v.mas(v.tubo([w1,q_],[.024,.0215]),.020)
        for k,D in enumerate(DE): r0=.0205 if k==0 else .0180;v.mas(v.tubo(D,[r0,r0*.94,r0*.86,r0*.74]),.009)
        V,F=v.malla();N=nrm(V,F);pon('Mano.'+n,V,F,pelaje(V,N),'pelo',cerca(['lowerarm02.'+n,'wrist.'+n]+[f'metacarpal{k}.{n}' for k in(1,2,3,4)]+[f'finger{k}-{j}.{n}' for k in(1,2,3,4,5) for j in(1,2,3)],.018),col)
        for k,D in enumerate(DE):
            e=nor(D[3]-D[2]);g=nor(V3(0,0,-1)*.35+e);r_=.0185 if k==0 else .0165;p=D[2]*.35+D[3]*.65;G=[(*tub([p-e*.012,p-e*.010,p+e*.006,D[3]+e*.010,D[3]+e*.024,D[3]+e*.030+g*.016],[r_*.92,r_*1.02,r_,r_*.86,r_*.5,.0010],12),OR),(*aro(p-e*.010,base(e),r_*1.02,.0028,18,6),TU)];pon(f'Dedal{k+1}.{n}',*une(G),'metal',f'finger{k+1}-3.{n}',col)
        G=[]
        for k in(1,2,3,4): u=nor(V3(s*.35,.25,1.));G.append((*bola(DE[k][0]+u*.0195,(.0062,.0062,.0040),6,10,base(u)),OR))
        pon('Nudillos.'+n,*une(G),'metal','wrist.'+n,col)
PE=['root','upperleg01.L','upperleg02.L','upperleg01.R','upperleg02.R']
def faldar(u,z,ex=0):  # cuerpo del faldellin: angulo u y altura z -> punto
    t=np.clip((1.100-z)/.52,0,1);a=u;R=.150+.085*t**.8+ex;return V3(sin(a)*R*1.12,.006-cos(a)*R*(.86+.10*t),z)
def falda(col):
    # faldellin de lino plisado, cruzado: abre por delante, cae mas largo detras
    G=[]
    def f(u,v):
        a=radians(24+312*u);b=abs(u-.5)*2;lar=.40+.13*(1-b**2.2);pl=((u*46)%1);w=(.0105*(1-abs(pl-.32)/.68 if pl>.32 else pl/.32))*min(1,v*2.5+.15);p=faldar(a,1.102-lar*v,w+.012);return p+V3(0,.030*v*max(0,-cos(a)),0)
    nu,nv=277,30;V,F,u,v,ca=malla2(f,nu,nv,.006);
    if ((nrm(V,F)*V)[:nu*nv]*[1,1,0]).sum(1).mean()<0: V,F,u,v,ca=malla2(f,nu,nv,-.006);F=[q[::-1] for q in F]
    pl=(u*46)%1;C=mix(hx('#fbf5e4'),hx('#c9b48c'),np.clip((pl-.45)*1.7,0,1)*.9);C=mix(C,hx('#a88e66'),(pl>.93)*.8);C[ca==1]=hx('#b8a27c')
    for a,b,k in((.965,1.1,OR),(.925,.962,LA),(.895,.922,OR)): C[(v>=a)&(v<b)]=hx(k)
    e=np.minimum(u,1-u);C[(e<.010)]=hx(OR);C[(e>=.010)&(e<.020)]=hx(TU);pon('Faldellin',V,F,C,'tela',cerca(PE,.10),col)
    # calzon oscuro debajo
    v=Vol((-.24,-.17,.72),(.24,.18,1.13),.0060);v.mas(v.ell((0,.004,1.030),(.148,.118,.100)))
    for s in(1,-1): v.mas(v.tubo([hue('upperleg01.'+('L' if s>0 else 'R'),0)+[s*-.005,0,-.02],hue('upperleg01.'+('L' if s>0 else 'R'),0)*.6+hue('upperleg02.'+('L' if s>0 else 'R'),1)*.4+[0,.006,0]],[.090,.076]),.03)
    V,F=v.malla();C=grad(V,.72,1.1,N0,N1) if 0 else mix(hx('#1a1238'),hx('#2e2464'),np.clip(nrm(V,F)[:,2]*.5+.4,0,1));pon('Calzon',V,F,C,'tela',cerca(PE,.06),col)
def papiro(col):
    # la sentencia: un papiro larguisimo con tres mil anos de faltas y un sello rojo
    P=spl([(0,-.158,1.082),(0,-.196,.98),(.004,-.226,.86),(-.004,-.238,.70),(.006,-.246,.54),(0,-.262,.42),(0,-.300,.350)],74);T=nor(np.gradient(P,axis=0));w=lambda i:.082+.004*sin(i*.9)+.003*sin(i*2.3);V=[];X=np.linspace(-1,1,15);O=nor(np.cross(T,V3(1,0,0)))
    if O[5,1]>0: O=-O
    V=np.array([P[i]+V3(x*w(i),0,0)+O[i]*(-.012*x*x) for i in range(74) for x in X]);F=[(i*15+j,i*15+j+1,(i+1)*15+j+1,(i+1)*15+j) for i in range(73) for j in range(14)]
    if (nrm(V,F)*np.repeat(O,15,0)).sum(1).mean()<0: F=[q[::-1] for q in F]
    k=len(V);oo=np.repeat(O,15,0);V2=np.vstack([V,V-oo*.004]);F2=F+[tuple(x+k for x in q[::-1]) for q in F];x_=np.tile(X,74);i_=np.repeat(np.arange(74),15);C=mix(hx(P3),hx(PA),np.clip(np.abs(x_)**3+.25*np.sin(i_*.8+x_*3)+.1,0,1));C=mix(C,hx(P1),(np.abs(x_)>.97)*.8);H=cerca(PE[:1]+['spine05'],.1);H=cadena('papi','pelvis',P[::12],r=.03,g=7,k=9,kf=.5,d=.88,c=64);pon('Papiro',V2,F2,np.vstack([C,C*.8]),'cuerno',H,col)
    G=[];q=P[-1];e=nor(T[-1]);n=O[-1]   # el rollo de abajo, con varas de oro
    c=q+V3(0,-.022,-.018);G.append((*tub([c+[-.088,0,0],c+[.088,0,0]],.026,18),PA));Z=[];
    for s in(1,-1):
        Z+= [(*tub([c+[s*.086,0,0],c+[s*.104,0,0]],.0085,10),OR),(*bola(c+[s*.110,0,0],.0145,8,12),OR)];sp=[c+V3(s*.0885,cos(t)*r_,sin(t)*r_) for t,r_ in zip(np.linspace(0,4*pi,34),np.linspace(.008,.024,34))];G.append((*tub(sp,.0022,5),P1))
    pon('RolloPapiro',*une(G),'cuerno',H,col);G=[];r=np.random.RandomState(11)
    pt=lambda i,x:P[i]+V3(x*w(i),0,0)+O[i]*(-.012*x*x+.0022)
    for fi in range(17):   # renglones de signos; casi todo culpable
        i=6+fi*4
        if i>70: break
        if fi==0:   # encabezado: ojo y sol
            for x0 in(-.55,0,.55): p=pt(i,x0);G.append((*aro(p,np.stack([V3(1,0,0),T[i],O[i]],1),.012,.0024,16,5),R1 if x0==0 else N1));G.append((*bola(p,(.0045,.0045,.003),5,8),R1 if x0==0 else N1))
            continue
        for j,x0 in enumerate((-.70,-.42,-.14,.14,.42)):
            t=r.randint(5);p=pt(i,x0);a=V3(1,0,0)*.0085;b=-T[i]*.0085;K=N1
            Q={0:[[p-b,p+b],[p-a+b*.3,p+a+b*.3]],1:[[p-a-b*.5,p-a*.3+b*.6,p+a*.3-b*.4,p+a+b*.6]],2:[[p-a,p+b,p+a,p-b,p-a]],3:[[p-b-a*.4,p+b-a*.4,p+b*.8+a*.7,p+a*.5,p-a*.3]],4:[[p-a-b*.6,p+a-b*.6],[p-a,p+a],[p-a+b*.6,p+a+b*.6]]}[t]
            for q in Q: G.append((*tub(q,.0019,5),K))
        p=pt(i,.76);a=V3(1,0,0)*.0085;b=-T[i]*.0085   # la columna del veredicto
        if fi in(5,): G.append((*tub([p-a+b*.1,p-a*.2-b*.8,p+a*1.1+b],.0026,6),T1))
        else: G+= [(*tub([p-a-b,p+a+b],.0026,6),RO),(*tub([p-a+b,p+a-b],.0026,6),RO)]
    pon('Signos',*une(G),'tela',H,col)
    p=pt(66,.30);n=O[66];R=np.stack([V3(1,0,0),-T[66],n],1);G=[(*bola(p+n*.003,(.030,.028,.009),8,18,R),RO),(*aro(p+n*.008,R,.019,.0030,20,6),R1)]
    for s in(1,-1): G.append((*tub([p+n*.002+[s*.008,0,0],p+n*.004+[s*.016,0,0]-R[:,1]*.030,p+n*.004+[s*.020,0,0]-R[:,1]*.052],[.007,.0085,.0070],7,up=tuple(n),forma=lambda q:(1,.25)),LA))
    G.append((*bola(p+n*.011,(.006,.011,.004),6,10,R),R3));pon('Sello',*une(G),'gema',H,col);pon('VarasPapiro',*une(Z),'metal',H,col)
def cinturon(col):
    H={'root':.5,'spine05':.5};E=lambda z,e:[V3(sin(a)*(.153+e),.006-cos(a)*(.122+e),z-.010*cos(a)) for a in np.linspace(0,2*pi,73)];G=[];V,F=tub(E(1.104,.010),.030,12,cap=False,forma=lambda q:(.32,1));q=np.repeat(np.arange(73),12);j=np.tile(np.arange(12),73);C=np.tile(hx(LA),(len(V),1));C[(q%6<3)]=hx(L1);C[(q%6==1)]=hx(TU);G.append((V,F,C))
    for dz in(.030,-.030): G.append((*tub(E(1.104+dz,.012),.0068,8,cap=False),OR))
    pon('Cinturon',*une(G),'metal',H,col)
    # broche: sol alado
    c=V3(0,-.150,1.106);G=[(*tub([c+[0,.006,0],c+[0,-.010,0]],[.041,.039],28),OR),(*aro(c+[0,-.010,0],rot(90,0,0),.036,.0042,30,7),OC)]
    for s in(1,-1):
        for k in range(4): G.append(pluma(c+[s*.030,-.002-.002*k,.014-.010*k],(s*1,.24,.34-.26*k),(s*.25,-1,0),.088-.010*k,.0125,[OR,TU,LA,OR][k],None,OC,.0,9))
    pon('Broche',*une(G),'metal',H,col);pon('GemaBroche',*bola(c+[0,-.012,0],(.024,.012,.024),10,20),RO,'gema',H,col)
    # reloj de arena del Juicio Final, colgado en su cadera derecha
    c=V3(-.232,-.060,.950);R=rot(-4,7,0);z=R[:,2];G=[];Q=[]
    for s in(1,-1):
        G.append((*tub([c+z*s*.066,c+z*s*.070,c+z*s*.080,c+z*s*.084],[.037,.041,.041,.036],24),OR));G.append((*aro(c+z*s*.064,R,.034,.0040,24,7),LA));P=np.linspace(0,1,12);V,F=tub([c+z*s*(.004+.060*t) for t in P],[.0065+.0255*sin(pi*.5*min(1,t*1.25))**1.3 for t in P],22);Q.append((V,F,'#bfeaf0' if s>0 else '#d8f4f4'))
    ar=[(*tub([c-z*.063,c-z*.040,c-z*.014],[.0325,.0290,.0050],20),'#f0b84a'),(*tub([c+z*.012,c+z*.026],[.0085,.0270],20),'#f0b84a'),(*tub([c+z*.012,c-z*.03],.0030,6),'#f0b84a')]
    for a in(45,135,225,315): a=radians(a);G.append((*tub([c+(R[:,0]*cos(a)+R[:,1]*sin(a))*.037+z*t for t in np.linspace(-.068,.068,9)],lambda t:.0042+.0022*sin(t*pi*3)**2,8),ON))
    pon('RelojOro',*une(G),'metal',{'root':1},col);pon('RelojArena',*une([(V*1.0,F,C) for V,F,C in ar]),'tela',{'root':1},col)
    V,F,C=une(Q);v_=(V-c)@R;s_=v_[:,2];are=((s_<-.012)&(s_>-.066)&(s_<-.026))|((s_>.010)&(s_<.030));C=mix(np.tile(hx('#a8e4e8'),(len(V),1)),hx('#f4be4e'),are.astype(float));pon('RelojCristal',V,F,C,'gema',{'root':1},col)
    L=spl([c+z*.084,c+z*.110+[.012,0,0],(-.172,-.060,1.092)],10);pon('CadenaReloj',*une([(*bola(p,.0062,5,8),[OR,OC][i%2]) for i,p in enumerate(L)]),'metal',{'root':1},col)
    # paleta de escriba con tinta roja y negra, y el sello de sentenciar, en la izquierda
    c=V3(.222,-.066,.965);R=rot(0,-8,68);v=Vol(c-.12,c+.12,.0045);v.mas(v.caja(c,(.032,.012,.085),.010,R))
    for dz in(.052,.018): v.menos(v.ell(c+R@V3(0,-.014,dz),(.017,.008,.014),R),.003)
    V,F=v.malla();u=(V-c)@R;C=mix(hx('#7a4a2a'),hx('#a86c3c'),np.clip(.5+.5*ruido(V*[1,1,.2],70,2),0,1))
    for dz,k in((.052,'#c03028'),(.018,'#100a18')): C=mix(C,hx(k),((np.hypot(u[:,0]/.0155,(u[:,2]-dz)/.0125)<1)&(u[:,1]<-.004)).astype(float))
    C=mix(C,hx(OR),(np.abs(np.abs(u[:,2])-.078)<.0055).astype(float));pon('Paleta',V,F,C,'cuerno',{'root':1},col);G=[]
    for k,dx in enumerate((-.012,0,.012)): p=c+R@V3(dx,-.013,-.052);G.append((*tub([p,p+R@V3(dx*.4,-.006,.122+.010*k)],.0042,7),[PA,P1,PA][k]));G.append((*tub([p+R@V3(dx*.4,-.006,.122+.010*k),p+R@V3(dx*.45,-.006,.138+.010*k)],[.0042,.0008],7),[RO,N0,TU][k]))
    G.append((*tub([c+R@V3(0,.004,.080),(.175,-.052,1.090)],.0055,7),RO));pon('Calamos',*une(G),'cuerno',{'root':1},col)
def piernas(col):
    for s,n in LA_:
        h,k,t=hue('upperleg01.'+n,0),hue('lowerleg01.'+n,0),hue('lowerleg02.'+n,1);L_=['upperleg02.'+n,'lowerleg01.'+n,'lowerleg02.'+n,'foot.'+n];f=hue('foot.'+n,0);v=Vol((min(s*.04,s*.36),-.30,-.004),(max(s*.04,s*.36),.16,.84),.0055)
        A=spl([h+(k-h)*.42,h+(k-h)*.75,k+[0,-.006,0]],10);v.mas(v.tubo(A,[.080,.078,.075,.071,.067,.063,.060,.058,.057,.056]));B=spl([k+[0,-.004,0],k+(t-k)*.28+[0,.020,0],k+(t-k)*.62+[0,.012,0],t+[0,.004,.0]],18);v.mas(v.tubo(B,np.interp(np.linspace(0,1,18),[0,.28,.65,1],[.055,.060,.043,.036])),.025);v.mas(v.ell(k+[0,-.030,.002],(.044,.034,.048)),.03)
        q=f*[1,0,0];v.mas(v.tubo([t,q+[0,.018,.040]],[.036,.038]),.02);v.mas(v.tubo([q+[0,.026,.034],q+[s*.002,-.060,.046],q+[s*.004,-.120,.036]],[.034,.042,.044]),.03)
        TO=[(-.050,-.150,.022),(-.018,-.178,.0245),(.018,-.178,.0245),(.050,-.148,.022)]
        for x,y,r in TO: v.mas(v.tubo([q+[s*.004+x*.7,-.105,.036],q+[s*.004+x,y,.030]],[.024,r]),.010)
        v.y(v.plano((0,0,.004),(0,0,-1)),.006);V,F=v.malla();N=nrm(V,F);pon('Pierna.'+n,V,F,pelaje(V,N),'pelo',cerca(L_,.05),col);G=[]
        for x,y,r in TO: p=q+[s*.004+x,y-r*.62,.034];G.append((*tub([p,p+[x*.10,-.020,.004],p+[x*.16,-.042,-.022]],[.0125,.0095,.0010],10),OR))
        pon('Garras.'+n,*une(G),'metal','foot.'+n,col)
        V,F,C=enrolla(v,B,.20,.90,8 if n=='L' else 9,.040,sem=9+s,des=s*2,g=.0034);pon('VendasPierna.'+n,V,F,C,'tela',cerca(L_[1:3],.03),col);G=[]
        # rodillera de oro con sol, y tobillera de cuentas
        c=k+[0,-.052,.004];R=base(V3(s*.10,-1,.05));G=[(*bola(c,(.046,.056,.024),10,22,np.stack([V3(1,0,0),V3(0,0,1),V3(0,-1,0)],1)),OR),(*tub([c+V3(sin(a)*.043,-.002,cos(a)*.053) for a in np.linspace(0,2*pi,33)],.0062,8,cap=False),LA)]
        for a in range(8): a=a*pi/4;G.append((*tub([c+V3(sin(a)*.018,-.021,cos(a)*.022),c+V3(sin(a)*.033,-.014,cos(a)*.040)],[.0050,.0008],6),OC))
        G.append((*aro(k+[0,.0,.006],np.stack([V3(1,0,0),V3(0,1,0),V3(0,0,1)],1),.062,.0075,32,8,forma=lambda q:(.5,1.3)),ON));pon('Rodillera.'+n,*une(G),'metal',{'lowerleg01.'+n:.55,'upperleg02.'+n:.45},col);pon('GemaRodilla.'+n,*bola(c+[0,-.022,0],(.013,.009,.013),8,14),RO,'gema',{'lowerleg01.'+n:.55,'upperleg02.'+n:.45},col)
        G=[];c=t*[1,1,0]+[0,.004,.112];I=np.eye(3)
        for dz,g,k_,r in((.018,.0062,OR,.045),(.004,.0095,TU,.046),(-.012,.0062,OR,.048)): G.append((*aro(c+[0,0,dz],I,r,g,32,8),k_))
        for i in range(14): a=2*pi*i/14;p=c+V3(cos(a)*.051,sin(a)*.051,-.018);G.append((*tub([p,p+[cos(a)*.004,sin(a)*.004,-.010],p+[cos(a)*.006,sin(a)*.006,-.024]],[.002,.0062,.0008],7),[RO,OR,LA][i%3]))
        pon('Tobillera.'+n,*une(G),'metal','lowerleg02.'+n,col)
def cola(col):
    # cola larga por su derecha; la punta es un pincel mojado en tinta de oro
    P=spl([(-.02,.105,1.050),(-.070,.190,.950),(-.165,.232,.790),(-.330,.130,.610),(-.470,.020,.530),(-.580,-.020,.570),(-.620,-.030,.700),(-.590,-.030,.810)],60);t=np.linspace(0,1,60);r=np.interp(t,[0,.15,.45,.75,.90,1],[.026,.040,.058,.054,.036,.004]);G=[];V,F=tub(P,r*.86,16);tt=np.repeat(t,16);N=nrm(V,F);C=pelaje(V,N);C=mix(C,hx(M3),np.clip((tt-.76)*14,0,1));C=mix(C,hx(OR),np.clip((tt-.87)*16,0,1));G.append((V,F,C));T=nor(np.gradient(P,axis=0));R=np.random.RandomState(5);x=nor(np.cross(T[0],V3(0,0,1)))
    for i in range(3,55):
        x=nor(x-T[i]*(x@T[i]));y=np.cross(T[i],x)
        for j in range(7):
            a=2*pi*j/7+i*.47;o=x*cos(a)+y*sin(a);p=P[i]+o*r[i]*.70;L=(.050+.030*R.rand())*(.6+r[i]/.09);e=P[min(59,i+int(1+L*22))]-P[i];e=nor(e+1e-6*T[i]);q=np.array([p,p+T[i]*L*.45+o*r[i]*.34,p+T[i]*L+o*r[i]*.36]);V,F=tub(q,[.011,.0125*(.6+r[i]*7),.0008],6,up=tuple(o),forma=lambda q:(1,.55));k=t[i]+.02*R.rand();c=hx([N1,N2,N3,N2][(i+j)%4])
            if k>.76: c=hx([M3,MA][(i+j)%2])
            if k>.87: c=hx([OR,OC,ON][(i+j)%3])
            G.append((V,F,np.tile(c,(len(V),1))))
    W=cadena('cola','pelvis',P[::10],r=.05,g=2.5,k=9,kf=.8,d=.9,c=64);pon('Cola',*une(G),'pelo',W,col);G=[]
    for i,k_ in((9,OR),(12,TU),(15,OR)): G.append((*aro(P[i],base(T[i]),r[i]*1.22,.0080,28,8),k_))
    pon('ArosCola',*une(G),'metal',W,col)
