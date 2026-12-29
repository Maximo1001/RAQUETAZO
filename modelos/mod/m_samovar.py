from kit import *
import lib
# Don Samovar, desde cero: un caballero de porcelana. La cabeza es la tetera (el pitorro es la nariz y la tapa el sombrero, que se le sube), la barriga es el samovar
# con su lumbre encendida, viste cubretetera de punto con copos, lleva tazas por punos y las piernas son dos torres de tazas. Echa vapor cuando esta a gusto.
KC=1.42
BASE=dict(g='m',piel='#f4f6fd',piel2='#c0c8e0',mus=.45,peso=.75,pier=-.10,hom=.42,cint=-.6,H=.305,mano=.75,carisma=dict(cab=KC,baja=.0,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.16,pierna=1.,pie=1.12))
TOPE=95000
TRIS=dict(cenidoCuello=2700,Tetera=2600,Torso=2600,Mano=1400,Zapato=1300,Pelvis=700)
BL,B2,B3='#fbfcff','#c6cde6','#98a2c8';AZ,A2,A3,A4='#2450bc','#142c74','#5d8cf2','#bcd2ff';OR,ON,OC,OX='#f2b93e','#9a611a','#ffe79c','#fffbe2';CU,CU2='#d0703a','#83371c';RO,R2,R3='#d8402e','#8c1e22','#ff8a6c';CR,CS='#fff1da','#dcc8a4';VE='#2f8a68';FU,F2,F3='#ff8a1e','#ffc93a','#fff2a8';NE='#1a1430'
GESTOS=lambda:dict(man=E(0,-.020,.092),par=E(0,-.06,.16))
def rama_(f,P,w=.0022,c=AZ,o=.0022): return (*tub([f(a,b,o) for a,b in spl(np.c_[np.array(P,float),np.zeros(len(P))],12)[:,:2]],w,5),c)
def flor_(f,x,z,k,o=.0020,g=0.,n=6,c=AZ,c2=A2,c3=A4):
    """flor de cobalto pintada sobre f(x,z,o)"""
    G=[];h=lambda dx,dz,oo:f(x+dx,z+dz,oo)
    for i in range(n): a=g+2*pi*i/n;pet=[(sin(a+da)*r*k,cos(a+da)*r*k) for da,r in((0,.20),(-.36,.62),(-.26,.92),(0,1.),(.26,.92),(.36,.62))];G.append(calca_(h,pet,c,o,3));G.append(calca_(h,[(sin(a+da)*r*k,cos(a+da)*r*k) for da,r in((0,.30),(-.14,.58),(0,.78),(.14,.58))],c3,o+.0010,2))
    return G+[calca_(h,circulo_(k*.27,10),c2,o+.0018,2),calca_(h,circulo_(k*.13,8),OC,o+.0026,2)]
def hojita_(f,x,z,a,l,w,c=AZ,o=.0020): h=lambda dx,dz,oo:f(x+dx,z+dz,oo);s,k=sin(a),cos(a);return [calca_(h,[(s*l*t+k*w*q,k*l*t-s*w*q) for t,q in((0,0),(.30,.8),(.55,1.),(.80,.6),(1.,0),(.80,-.6),(.55,-1.),(.30,-.8))],c,o,3),rama_(f,[(x+s*l*.1,z+k*l*.1),(x+s*l*.5,z+k*l*.5),(x+s*l*.9,z+k*l*.9)],.0011,A4,o+.001)]
# ------------------------------------------------ cabeza: la tetera
CT=(0.,.006,.148);RT=(.152,.132,.120)
def sf(x,z,o=0.): k=max(.004,1-(x/RT[0])**2-(z/RT[2])**2);n=nor(V3(x/RT[0]**2,-sqrt_(k)/RT[1],z/RT[2]**2));return E(CT[0]+x,CT[1]-RT[1]*sqrt_(k),CT[2]+z)+n*o
sqrt_=lambda v:float(np.sqrt(v))
def es(q,h,o=0.): c=cos(h);return E(CT[0]+sin(q)*c*(RT[0]+o),CT[1]-cos(q)*c*(RT[1]+o),CT[2]+sin(h)*(RT[2]+o))      # vuelta q, altura h
def cara(col):
    TA=lib.TA;CFG['O']=CFG['O']+[0,-.004,-.006];cabk(KC);v=Vol(E(-.175,-.150,.010),E(.175,.160,.290),.0034);v.mas(v.ell(E(*CT),RT));V,F=v.malla();pon('Tetera',V,F,tono(nrm(V,F),B2,BL),'coraza','head',imp=1.8)
    # medallon con la cara
    a,b=.124,.098;R_=[.003,.2,.4,.6,.8,.93,1.];nq=64;Q=np.linspace(0,2*pi,nq,endpoint=False);He=.350;V=[];U=[]
    for r in R_:
        for q in Q: k=supel(q,a,b,2.3)*r;x,z=sin(q)*k,cos(q)*k;V.append(sf(x,z-.004,.0022 if r<.99 else -.001));U.append((.5+x/He,.350+z/He))
    V=np.array(V);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(len(R_)-1) for j in range(nq)];F=F if nrm(V,F)[:,1].mean()<0 else [q[::-1] for q in F];c0,k_=CFG['cab'];W=(V-c0)*k_+c0-[0,0,CFG['off']];TA.mete('cabeza',W,F,np.tile(hx('#f8f6fb'),(len(W),1)),'cara',TA.hw(W),uv=np.array(U));TA.OB[-1]['fj']=True
    TA.caraw(piel='#f8f6fb',ojo=('#142c74','#2f66e0','#b8dcff'),blanco='#fffdf8',ew=TA.EW*.98,eh=TA.EH*1.0,R=.080,ab=.74,baja=.74,inc=-.010,sinnariz=1,ceja='#1c3c96',cg=.024,cy=.552,cx=.066,cl=.195,ct=.020,ca=.044,casi=1.6,rubor=.62,rub='#ff7a6a',lb=0,bw=.120,by=.122,bs='media',boca1='#142c74',pest=0,tinta='#101c48',linea='#5d7cc8',pliegue='#7a94d8')
    G=[(*tub([sf(sin(q)*supel(q,a,b,2.3),cos(q)*supel(q,a,b,2.3)-.004,.0022) for q in np.linspace(0,2*pi,73)],.0030,6,cap=False),AZ),(*tub([sf(sin(q)*supel(q,a,b,2.3)*1.045,cos(q)*supel(q,a,b,2.3)*1.045-.004,.0016) for q in np.linspace(0,2*pi,73)],.0016,5,cap=False),A3)]
    # cobalto pintado en los lados y la nuca
    for q0 in(1.62,-1.62,pi):
        g=lambda dx,dz,o,q0=q0:es(q0+dx/.142,dz/.120,o);G+=flor_(g,0,.006 if q0!=pi else .020,.036)
        for s in(1,-1): G.append(rama_(g,[(s*.034,.0),(s*.060,.022),(s*.088,.014),(s*.100,-.010)]));G+=hojita_(g,s*.058,.022,s*.5,.032,.0085)+hojita_(g,s*.074,.018,s*2.4,.030,.0080,A3)+hojita_(g,s*.040,-.020,s*2.2,.036,.0090)
        G.append(rama_(g,[(0,-.030),(.010,-.052),(-.004,-.072)]));G+=hojita_(g,.004,-.050,1.2,.026,.007,A3)+hojita_(g,.004,-.056,-1.3,.026,.007)
    pon('Cobalto',*une(G),'tela','head',imp=JUSTO)
    # pitorro por nariz
    P=spl([sf(0,-.030,-.012),E(0,-.160,.108),E(0,-.184,.112),E(0,-.202,.130),E(0,-.216,.152)],26);G=[];T=np.linspace(0,1,26);r=lambda t:np.interp(t,[0,.18,.45,.80,1.],[.0350,.0260,.0190,.0142,.0160]);V,F=tub(P,r,16,up=(1,0,0),cap=False);G.append((V,F,tono(nrm(V,F),B2,BL)));e=nor(P[-1]-P[-2]);R=base(e);G.append((*aro(P[-1],R,.0160,.0044,22,7),OR));pon('Pitorro',*une(G),'coraza','head',imp=JUSTO);G=[(*bola(P[-1]-e*.004,(.0135,.0135,.0040),6,14,R),A2)]
    for k,c in((5,AZ),(6,A3),(19,AZ)): G.append((*aro(P[k],base(P[k+1]-P[k-1]),r(T[k])-.0006,.0024,24,6),c))
    for q in np.linspace(0,2*pi,7)[:-1]: S=[P[i]+(base(P[min(25,i+1)]-P[i-1])[:,0]*cos(q)+base(P[min(25,i+1)]-P[i-1])[:,1]*sin(q))*(r(T[i])+.0010) for i in range(8,18)];G.append((*tub(S,lambda t:.0030*sin(pi*(.08+.84*t)),5),AZ))
    pon('PitorroD',*une(G),'tela','head',imp=JUSTO)
    # asas: la grande detras y dos anillas de laton por orejas
    A=spl([es(pi,.62,-.010),E(0,.195,.232),E(0,.238,.176),E(0,.218,.106),es(pi,-.55,-.010)],34);V,F=tub(A,lambda t:.0150+.0050*abs(2*t-1)**2,11,up=(1,0,0),forma=lambda q:(1.,1.25));G=[(V,F,AZ)]+[(*aro(A[i],base(A[i+1]-A[i-1]),.0185,.0050,16,6),OR) for i in(5,17,28)]+[(*tub(spl([A[17],A[17]+[0,.014,.026],A[17]+[0,.030,.040]],8),lambda t:.0110*(1-t)**.6+.001,7),OR)];pon('Asa',*une(G),'coraza','head',imp=JUSTO);G=[]
    for s in(1,-1): c=es(s*pi/2,.10,.004);R=base(V3(s,0,0));G+=[torno(c,[(.030,-.006),(.031,.003),(.023,.007),(.013,.008),(.012,.018),(0,.020)],R,20,cols=[ON,OR,OC,OR,OR,OC])]+[(*bola(c+(R[:,0]*cos(q)+R[:,1]*sin(q))*.0235+V3(s*.006,0,0),(.0045,)*3,5,8),OX) for q in np.linspace(0,2*pi,9)[:-1]];rr=c+V3(s*.016,-.004,-.028);G.append((*aro(rr,base(V3(s,.25,.1)),.0285,.0050,26,7),OR));G.append((*bola(rr-[0,0,.0285],(.0085,)*3,7,10),OC))
    pon('Orejas',*une(G),'metal','head',imp=JUSTO)
def tapa(col):
    """la tapa se le ha subido un poco: sale vapor y luz"""
    c=E(.004,.004,CT[2]+RT[2]*.86);R=rot(6,-9,0);T=lambda x,y,z:c+R@V3(x,y,z);G=[];n=48;ex=lambda V:V-T(0,0,-.03)
    G+=aro_(E(0,.006,CT[2]+RT[2]*.80),np.eye(3),.084,(ON,OR),.008,.006,40,.90);pon('Boca',*une(G+[(*bola(E(0,.006,CT[2]+RT[2]*.86),(.080,.072,.006),6,30),'#3a1c10')]),'metal','head',imp=JUSTO);pon('Brasa',*bola(E(0,.006,CT[2]+RT[2]*.90),(.066,.058,.006),6,24),F2,'luz','head',imp=JUSTO)
    pf=[(.0940,.018),(.0965,.026),(.0900,.034),(.0820,.052),(.0620,.074),(.0360,.086),(.0160,.090)];gj=lambda u,k:1+.050*abs(sin(u*pi*12))*(1 if 2<=k<=5 else 0);f=lambda u,t,o=0.:(lambda k,i:(lambda r,h:T(sin(2*pi*u)*(r*gj(u,i)+o),-cos(2*pi*u)*(r*gj(u,i)+o)*.92,h+o*.5))(np.interp(k,range(7),[p[0] for p in pf]),np.interp(k,range(7),[p[1] for p in pf])))(t*6,t*6);U,iu=tr(np.linspace(0,1,25),[2]*24,.0006);V,F,p,q=m3(f,U,np.linspace(.32,1,8),ex);iu=np.array(iu);G=[(V,F,np.array([hx(BL),hx(AZ)])[iu[p]%2])];V,F,_,_=m3(f,np.linspace(0,1,41),[0,.10,.18,.34],ex);G.append((V,F,BL));pon('Tapa',*une(G),'coraza','head',imp=JUSTO);G=[(*tub([f(u,.05,.001) for u in np.linspace(0,1,49)],.0060,8,cap=False),OR),(*tub([f(u,.34,.001) for u in np.linspace(0,1,49)],.0036,6,cap=False),OR)]
    G.append(torno(T(0,0,.088),[(.022,-.002),(.024,.006),(.013,.012),(.010,.020),(.019,.028),(.023,.040),(.019,.052),(.008,.062),(.004,.074),(0,.078)],R,20,cols=[ON,OR,OR,ON,OR,OC,OR,OC,OX,OX]));pon('Remate',*une(G),'metal','head',imp=JUSTO);G=[]
    for i in range(12): u=(i+.5)/12;g=lambda dx,dz,o:f(u+dx/.55,.22+dz/.07,o+.0010);G.append(calca_(g,[(-.0075,0),(0,.0085),(.0075,0),(0,-.0085)],AZ,.0016,2))
    pon('RombosT',*une(G),'tela','head',imp=JUSTO)
    # vapor: nubecillas con vida propia
    for k,(b,D,l) in enumerate(((E(0,-.226,.170),V3(.040,-.040,.034),(.0105,.0150,.0205,.0155)),(T(-.070,-.030,.020),V3(-.050,-.012,.040),(.0125,.0180,.0230,.0165)))):
        q=[b+D*j*.75+V3(.010*sin(j*2.),0,.008*j*j*.5) for j in range(5)];W=cadena('vap%d'%k,'head',q,r=.02,g=-1.5,k=7,kf=.5,d=.86,c=90);G=[]
        for j,r in enumerate(l):
            if k==0 and j==0: continue
            p=q[j+1]*.9+q[j]*.1;G+=[(*bola(p,(r,r,r*.9),8,12),'#ffffff'),(*bola(p+V3(r*.75,.2*r,-r*.25),(r*.62,)*3,7,10),'#e4ecff'),(*bola(p+V3(-r*.7,-.1*r,-r*.2),(r*.66,)*3,7,10),'#f2f6ff')]
        pon('Vapor%d'%k,*une(G),'luz',W,imp=JUSTO)
# ------------------------------------------------ tronco: samovar con cubretetera de punto
SEC=((1.0,.168,.104,.006,.080),(.80,.196,.140,-.004,.095),(.54,.212,.168,-.016,.100),(.28,.220,.182,-.022,.100),(.06,.168,.140,-.008,.075))
def torso(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;O=CFG['O'];v=Vol((-.33,y-.28,zc-.13),(.33,y+.24,z1+.12),.0052)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.055)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.06,y+.002,z1+.002),a+[-s*.024,0,.002]],[.062,.064]),.048)
    SUP,RAD=medidas_v(v,y,zc,L);V,F=v.malla();N=nrm(V,F);t=(V[:,2]-zc)/L;C=tono(N,B2,BL);m=t>.56;C[m]=tono(N,R2,RO)[m];pon('Torso',V,F,C,'coraza',cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05));H=cerca(TR,.05);ex=fuera_((0,y,0))
    # cuello de laton torneado
    p0=hue('neck01',0);A_=V3(0,p0[1]+.004,z1-.02);B_=O+V3(0,.012,.040);cc=[(ON,OR,OC)[i%3] for i in range(3)];S=[A_+(B_-A_)*t for t in np.linspace(0,1,24)];V,F=tub(S,.0640,30,up=(1,0,0));G=[(V,F,tono(nrm(V,F),ON,OR))]
    for i,t in enumerate(np.linspace(.42,.96,6)): G.append((*aro(A_+(B_-A_)*t,base(B_-A_),.0650+.004*(i%2),[.0080,.0105][i%2],34,9),[ON,OR][i%2]))
    pon('cenidoCuello',*une(G),'metal','neck01',imp=JUSTO)
    # punto: cenefa de copos por filas de puntos, remate en ochos y elastico
    nx,ny=96,17;cop=["....#....","#..#.#..#",".#..#..#.","..#.#.#..","#.#####.#","..#.#.#..",".#..#..#.","#..#.#..#","....#...."]
    def pun(i,j):
        if j in(0,1): return CR
        if j==2: return RO if i%2 else CR
        if j in(13,): return CR if i%2 else RO
        if j==14: return CR
        if j==15: return VE if i%4<2 else CR
        if j==16: return CR
        if j in(3,12): return RO
        return CR if cop[j-4+0 if j-4<9 else 8][i%12] =='#' and i%12<9 else (OR if (i%12==10 and j==8) else RO)
    cop=[r_+'...' for r_ in cop];g=lambda u,v_:(lambda q:RAD(q,zc+L*(.500+.300*v_+.025*max(0,cos(q))*v_),.0125+.0016*(int(u*nx+.5)%2)))(2*pi*u);V,F,C=mosaico(g,nx,ny,lambda j,i:pun(i,j),(0,-1,0));ce=V3(0,y,0);F=[f if np.cross(V[f[1]]-V[f[0]],V[f[3]]-V[f[0]])@((V[f[0]]-ce)*[1,1,0])>0 else f[::-1] for f in F];pon('Punto',V,F,C,'tela',H,imp=JUSTO);G=[]
    for i in range(64): u=i/64;q=2*pi*u;p=RAD(q,zc+L*.498,.0135);G.append((*tub([p+[0,0,.010],p-[0,0,.024]],.0092,5),[CR,CS][i%2]))
    G.append((*tub([g(u,1.) for u in np.linspace(0,1,65)],.0068,7,cap=False),CR))
    for s in(1,-1):   # ochos en el pecho y canesu
        for ph in(0,pi): S=[SUP(s*(.060+.0125*sin(k*pi*6+ph)),.80+.26*k,.0110+.0055*cos(k*pi*6+ph)) for k in np.linspace(0,1,22)];G.append((*tub(S,.0085,6),R3 if ph else CR))
    pon('Ochos',*une(G),'tela',H,imp=JUSTO)
    # porcelana de la barriga: guirnalda de cobalto y greca
    G=[];fb=lambda dx,dz,o:RAD(dx/.20,zc+L*.27+dz,o+.001)
    for s in(1,-1):
        for q0 in(.86,1.75,2.70): x=s*q0*.20;G+=flor_(fb,x,.010,.036 if q0<1 else .044);G+=hojita_(fb,x+.034,-.022,2.0,.038,.0095)+hojita_(fb,x-.034,-.022,-2.0,.038,.0095)+hojita_(fb,x+.030,.034,.8,.030,.008,A3)+hojita_(fb,x-.030,.034,-.8,.030,.008,A3)
        G.append(rama_(fb,[(s*.225,-.030),(s*.265,-.052),(s*.300,-.030)]));G.append(rama_(fb,[(s*.40,-.034),(s*.445,-.056),(s*.49,-.034)]))
    nq=46
    for i in range(nq): q=2*pi*i/nq;w=pi/nq*.72;G.append(calca_(lambda dx,dz,o:RAD(q+dx,zc+L*.085+dz,o),[(-w,-.010),(0,.013),(w,-.010)],AZ,.0024,2))
    for h_ in(.060,.118): G.append((*tub([RAD(q,zc+L*h_,.0020) for q in np.linspace(0,2*pi,61)],.0026,5,cap=False),AZ))
    pon('CobaltoB',*une(G),'tela',H,imp=JUSTO)
def lumbre(col):
    """la ventanilla del fuego, el manometro, el grifo y la chimenea"""
    y,zc,L=medidas();z1=zc+L;H={'root':.25,'spine05':.75};c=SUP(0,.27,.004);xx,yy,o=ejesN(V3(0,-1,-.04));R=np.stack([xx,yy,o],1);X=lambda a,b,h=0.:c+R@V3(a,b,h);arc=lambda q,k=1.:(sin(q)*.066*k,(cos(q)*.066 if cos(q)>0 else max(-.046,cos(q)*.066*1.6))*k)
    G=[];Q=np.linspace(0,2*pi,49);r_=rs(4);sf_=lambda a,b,h:SUP(a,.27+b/L,h)
    def fuego_(j,i): h=j/10;t=.5+.34*sin(i*1.7)+.22*sin(i*.9+2)-h*1.25+.10*r_.rand();return None if abs((i-8.5)/9)**2.6+max(0,(j-4.5)/5.6)**2.6>1 else F3 if t>.42 else F2 if t>.20 else FU if t>-.10 else '#d8401e' if t>-.42 else '#5a1420'
    pon('Lumbre',*mosaico(lambda u,v:sf_(-.064+.128*u,-.046+.110*v,.0060),18,10,fuego_,(0,-1,0)),'luz',H,imp=JUSTO);G.append((*tub([sf_(*arc(q,1.04),.012) for q in Q],.0100,9,cap=False),OR));G.append((*tub([sf_(*arc(q,1.20),.007) for q in Q],.0040,6,cap=False),ON))
    for a in(-.036,-.012,.012,.036): t=.066*np.sqrt(max(.02,1-(a/.066)**2));G.append((*tub([sf_(a,-.046,.013),sf_(a,t,.013)],.0036,6),ON))
    G+=[(*bola(sf_(*arc(q,1.20),.010),(.0052,)*3,5,8),OC) for q in np.linspace(0,2*pi,13)[:-1]]
    h=sf_(.080,.0,.016);dv=nor(V3(.92,-.40,0));D=lambda a,b,k=0.:h+dv*a+V3(0,0,b)+nor(np.cross(dv,(0,0,1)))*k;P=[(.004,-.046),(.108,-.046),(.108,.018),(.086,.050),(.056,.064),(.026,.050),(.004,.018)]
    for sg in(1,-1): V=np.array([D(a,b,.004*sg) for a,b in P]);f=tuple(range(7));n_=nor(np.cross(dv,(0,0,1)))*sg;G.append((V,[f if np.cross(V[1]-V[0],V[2]-V[0])@n_>0 else f[::-1]],OR if sg>0 else CU))
    G+=[(*tub([D(a,b) for a,b in P+[P[0]]],.0052,7),ON),(*tub([D(.092,.0,-.012),D(.092,.0,.012)],.0058,7),CR)]+[(*bola(D(.002,b),(.0070,.0070,.0100),6,9),OC) for b in(-.030,.010)];pon('Puerta',*une(G),'metal',H,imp=JUSTO)
    # manometro
    p=SUP(-.128,.42,.012);xx,yy,o=ejesN(V3(-.55,-1,.05));R=np.stack([xx,yy,o],1);G=[torno(p,[(.034,-.014),(.036,.004),(.031,.010),(.028,.008)],R,26,cols=[ON,OR,OC,OR])];M=disco_(p,R,.0285,((1.,CR),),26,.0082)
    for i in range(7): a=-2.0+4.*i/6;q=R[:,0]*sin(a)+R[:,1]*cos(a);M.append((*tub([p+o*.0100+q*.019,p+o*.0100+q*.0255],.0014,4),RO if i>4 else NE))
    a=1.15;q=R[:,0]*sin(a)+R[:,1]*cos(a);M+=[(*tub([p+o*.0110-q*.006,p+o*.0110+q*.020],[.0026,.0008],5),RO),(*bola(p+o*.0110,(.0042,)*3,5,8),ON)];pon('Manometro',*une(G),'metal',H,imp=JUSTO);pon('Esfera',*une(M),'tela',H,imp=JUSTO)
    # grifo al costado con la gota
    q=-1.45;b=RAD(q,zc+L*.16,-.004);o=V3(sin(q),-cos(q),0);G=[torno(b,[(.030,.0),(.031,.010),(.018,.016),(.015,.050)],base(o),20,cols=[ON,OR,OC,OR]),(*bola(b+o*.062,(.0215,.0215,.0230),9,14),OR),(*tub([b+o*.062,b+o*.084,b+o*.092-[0,0,.030]],[.0145,.0135,.0110],10),OR),(*aro(b+o*.092-[0,0,.032],np.eye(3),.0110,.0040,14,6),ON),(*tub([b+o*.062,b+o*.062+[0,0,.044]],.0078,8),ON)]
    for a in(0,pi/2): d=V3(cos(a),sin(a),0);G.append((*tub([b+o*.062+[0,0,.046]-d*.026,b+o*.062+[0,0,.046]+d*.026],.0062,7),OR));G+=[(*bola(b+o*.062+[0,0,.046]+d*e_*.027,(.0088,)*3,6,9),AZ) for e_ in(1,-1)]
    pon('Grifo',*une(G),'metal',H,imp=JUSTO);g=b+o*.092-[0,0,.050];pon('Gota',*tub([g+[0,0,.014],g+[0,0,.004],g-[0,0,.004],g-[0,0,.009]],[.0005,.0050,.0075,.0030],9),'#e8a24a','luz',H,imp=JUSTO)
    # galeria de laton en la base
    G=[];cy=lambda q,h,o:V3(sin(q)*(.150+o),y-.004-cos(q)*(.126+o),zc+h);V,F,_,k=m3(lambda u,w:cy(2*pi*u,-.050+.070*w,.004+.018*w+.006*sin(u*2*pi*18)*(1-w)),np.linspace(0,1,73),[0,.5,1.],ex:=fuera_((0,y,0)));G.append((V,F,np.array([hx(ON),hx(OR),hx(OC)])[k]));G+=[(*tub([cy(q,h_,o_) for q in np.linspace(0,2*pi,49)],r_2,7,cap=False),c_) for h_,o_,r_2,c_ in((.022,.024,.0095,OR),(-.050,.004,.0075,ON))];pon('Galeria',*une(G),'metal',{'root':.7,'spine05':.3},imp=JUSTO)
    # chimenea de cobre en la espalda, cucharon y saquitos
    HS={'spine02':.75,'spine03':.25};P=[V3(.050,y+.120,zc+L*.30),V3(.062,y+.215,zc+L*.36),V3(.074,y+.232,zc+L*.62),V3(.086,y+.236,z1+.06),V3(.110,y+.240,z1+.215)];V,F=tub(spl(P,34),.0360,14,up=(1,0,0));G=[(V,F,tono(nrm(V,F),CU2,CU))];S=spl(P,34);G+=[(*aro(S[i],base(S[i+1]-S[i-1]),.0370,.0066,22,6),OR) for i in(8,15,23)];d=nor(S[-1]-S[-2]);R=base(d);G+=[torno(S[-1],[(.036,-.010),(.046,.0),(.046,.018),(.036,.022),(.030,.018)],R,24,cols=[CU2,OR,OR,OC,NE])]+[(*tub([S[-1]+d*.018+(R[:,0]*cos(a)+R[:,1]*sin(a))*.038,S[-1]+d*.052+(R[:,0]*cos(a)+R[:,1]*sin(a))*.038],.0042,6),ON) for a in np.arange(4)*pi/2]+[torno(S[-1]+d*.052,[(.058,-.004),(.060,.004),(.034,.028),(.008,.044),(.007,.052),(0,.055)],R,24,cols=[CU2,OR,CU,CU,OR,OC])];pon('Chimenea',*une(G),'metal',HS,imp=JUSTO);b=S[-1]+d*.060;q=[b+V3(.018*j,.022*j+.004*sin(j*2),.030*j) for j in range(6)];W=cadena('humo','spine02',q,r=.03,g=-1.6,k=7,kf=.5,d=.86,c=80);G=[]
    for j,r in enumerate((.022,.030,.038,.030,.020)): p=q[j+1];G+=[(*bola(p,(r,r,r*.88),8,12),'#ffffff'),(*bola(p+V3(r*.8,0,-r*.2),(r*.62,)*3,7,10),'#dfe8fb'),(*bola(p+V3(-r*.75,0,-r*.15),(r*.66,)*3,7,10),'#eef3ff')]
    pon('Humo',*une(G),'luz',W,imp=JUSTO);a=V3(-.150,y+.200,zc+L*.12);e=nor(V3(.34,.05,1));b=a+e*.36;x,yy_,_=ejesN(V3(0,1,.0));G=[(*tub([a,a+e*.20,b],[.0100,.0075,.0100],8),OR),(*bola(a,(.0165,)*3,7,11),OC)];cc=b+e*.055;R=np.stack([nor(np.cross(e,V3(0,1,0))),e,V3(0,1,0)],1);G.append((*bola(cc,(.040,.060,.014),9,20,R),OR));G.append((*bola(cc+V3(0,.008,0),(.032,.050,.008),8,18,R),ON));pon('Cucharon',*une(G),'metal',HS,imp=JUSTO)
    p=RAD(.95,zc+L*.10,.034);W=cadena('saq','root',[p,p-[0,0,.05],p-[0,0,.10],p-[0,0,.17]],r=.03,g=7,k=12,kf=.6,d=.88,c=70);G=[(*tub([p,p-[0,0,.07]],.0022,5),CR)]+lamina([(-.018,-.022),(.018,-.022),(.018,.012),(.009,.022),(-.009,.022),(-.018,.012)],p-[0,.0,.088],base(V3(.7,-.7,0))@rot(0,0,90) if 0 else np.stack([V3(.77,.64,0),V3(0,0,1),V3(.64,-.77,0)],1),.0024,VE,CR,.0014);v2=Vol(p-[.05,.05,.19],p+[.05,.05,-.09],.0036);v2.mas(v2.caja(p-[0,0,.142],(.024,.014,.026),.010,np.stack([V3(.77,.64,0),V3(.64,-.77,0),V3(0,0,1)],1)));V,F=v2.malla();G.append((V,F,mix(np.tile(hx('#b87a3a'),(len(V),1)),hx('#f4dcae'),ss(p[2]-.150,p[2]-.125,V[:,2]))));pon('Saquito',*une(G),'tela',W,imp=JUSTO)
def bufanda(col):
    y,zc,L=medidas();z1=zc+L;G=[];k=0
    for r,z,g,ph,nn in((.116,z1+.022,.0400,.3,44),(.104,z1+.066,.0340,2.,40)):
        P=[V3(sin(a)*r,y-.002-cos(a)*r*1.02,z-.014*cos(a)+.006*sin(a*2+ph)) for a in np.linspace(ph,ph+2*pi,nn+1)];m=14
        for i in range(nn):
            d=nor(P[(i+1)]-P[i]);B=base(d);p0,p1=P[i],P[i+1];d2=nor(P[(i+2)%nn]-P[(i+1)%nn]) if i<nn-1 else nor(P[1]-P[0]);B2_=base(d2);c=CR if i%11 in(4,5,6) else OR if i%11 in(3,7) else RO;V=[q+B_[:,0]*cos(a)*g*(1+.05*(j%2))+B_[:,1]*sin(a)*g*(1+.05*(j%2)) for q,B_ in((p0,B),(p1,B2_)) for j,a in enumerate(np.linspace(0,2*pi,m,endpoint=False))];V=np.array(V);F=[(j,(j+1)%m,(j+1)%m+m,j+m) for j in range(m)];F=F if (nrm(V,F)*(V-np.repeat([p0,p1],m,0))).sum(1).mean()>0 else [q[::-1] for q in F];G.append((V,F,np.array([hx(c)*(.86 if j%2 else 1) for _ in(0,1) for j in range(m)])))
    kn=V3(.066,y-.112,z1+.020);G.append((*bola(kn,(.036,.030,.038),9,14),RO));pon('Bufanda',*une(G),'tela',{'spine01':1.},imp=JUSTO)
    for j,(dx,l) in enumerate(((.030,.36),(-.022,.27))): cinta_('ColaS%d'%j,'cs%d'%j,'spine02',lambda u,v:kn+V3(dx*(.4+v)+(u-.5)*(.066+.014*v),-.026-.060*sin(min(1,v*1.7)*pi/2)*.9-.004*j,-.020-l*v),[0,.30,.36,.48,.54,.80,.86,.93,1.],[RO,OR,CR,OR,RO,CR,RO,CR],V3(0,-1,.12),5,7,gro=.0085,k=9,fl=(7,.050,.0064,(CR,RO)))
# ------------------------------------------------ extremidades
def taza(c,R,r,h,pf=0,asa=None,dib=1,inv=1):
    """taza de porcelana: cuerpo, filo de oro, cenefa y asa. R[:,2] mira hacia la boca"""
    P=[(.40,0),(.46,.05),(.62,.16),(.86,.44),(.97,.76),(1.02,1.)];n=30;G=[];ed=[(P[i],P[i+1],c_) for i,c_ in enumerate((AZ,BL,BL,BL,A3 if dib==2 else BL))];G+=tiras_t(c,R,[(a[0]*r,a[1]*h,b[0]*r,b[1]*h,c_) for a,b,c_ in ed],n);G+=tiras_t(c,R,[(.94*r,.96*h,.55*r,.35*h,B2),(.55*r,.35*h,.01,.34*h,B3)],n) if 0 else [];G.append((*aro(c+R[:,2]*h,R,r*1.015,.0050,n,7),OR));G.append((*aro(c+R[:,2]*.02*h,R,r*.43,.0050,n,6),OR));fs=lambda dx,dz,o:(lambda q,t:c+R[:,2]*(h*t)+(R[:,0]*cos(q)+R[:,1]*sin(q))*(np.interp(t,[0,.05,.16,.44,.76,1.],[.40*r,.46*r,.62*r,.86*r,.97*r,1.02*r])+o))(pf+dx/r,.60+dz/h)
    for i in range(6):
        q=2*pi*i/6*r
        if dib==1: G+=[calca_(lambda dx,dz,o:fs(q+dx,dz,o),[(sin(a)*k*r*.21,cos(a)*k*r*.21) for a,k in [(pi*j/4,1. if j%2==0 else .42) for j in range(8)]],AZ,.0018,2)]
        elif dib==2: G+=[calca_(lambda dx,dz,o:fs(q+dx,dz-.10*h,o),circulo_(r*.13,9),AZ,.0018,2),calca_(lambda dx,dz,o:fs(q+dx,dz-.10*h,o),circulo_(r*.06,7),OC,.0026,2)]
        else: G.append(rama_(lambda dx,dz,o:fs(q+dx,dz,o),[(-r*.40,-h*.12),(-r*.15,h*.10),(r*.15,-h*.10),(r*.40,h*.10)],.0024,AZ,.0014))
    if asa is not None: d=R[:,0]*cos(asa)+R[:,1]*sin(asa);G.append((*tub(spl([c+R[:,2]*h*.82+d*r*.94,c+R[:,2]*h*.88+d*r*1.38,c+R[:,2]*h*.55+d*r*1.55,c+R[:,2]*h*.28+d*r*.92],14),.0072,7),AZ))
    return G
def plato(c,R,r,c2=AZ): return tiras_t(c,R,[(r*.35,-.006,r*.62,-.002,B2),(r*.62,-.002,r*.98,.012,BL),(r*.98,.012,r,.014,OR),(r,.014,r*.90,.012,OR),(r*.90,.012,r*.78,.009,c2),(r*.78,.009,r*.30,.004,BL)],30)
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);e=nor(b-a);d=nor(w-b);Bz=base(e);By=base(d);Lf=np.linalg.norm(w-b);La=np.linalg.norm(b-a)
        # manga corta de punto con elastico
        P=[a+[-s*.030,0,.002],a+e*.03,a+(b-a)*.50];nu,nv=30,14;S=spl(P,nv+1)
        def g(u,v): i=int(round(v*nv));return S[i]+(Bz[:,0]*cos(2*pi*u)+Bz[:,1]*sin(2*pi*u))*(np.interp(v,[0,.4,.86,.88,1.],[.074,.084,.080,.070,.070])+.0020*(int(u*nu+.5)%2))
        V,F,C=mosaico(g,nu,nv,lambda j,i:(CR if i%2 else CS) if j>=12 else CR if j in(7,11) else (CR if (i+j)%4==0 or (i-j)%4==0 else RO) if 7<j<11 else RO if (i+j)%9 else R3,(0,0,1));ce=np.array([S[int(round(k//nu))] for k in range(len(F))]) if len(F)==nu*nv else None;F=[f if np.cross(V[f[1]]-V[f[0]],V[f[3]]-V[f[0]])@(V[list(f)].mean(0)-ce[k])>0 else f[::-1] for k,f in enumerate(F)];pon('MangaP.'+n,V,F,C,'tela',{'upperarm01.'+n:.8,'shoulder01.'+n:.2},imp=JUSTO)
        # brazo de porcelana, bola de laton y antebrazo
        pf=[(.040,.0),(.046,.06),(.046,.34),(.040,.40)];o=a+(b-a)*.46;l=La*.42;G=tiras_t(o,Bz,[(.050,0,.052,l*.16,OR),(.052,l*.16,.050,l*.22,AZ),(.050,l*.22,.047,l*.70,BL),(.047,l*.70,.047,l*.76,AZ),(.047,l*.76,.040,l*.88,BL)],26);pon('BrazoP.'+n,*une(G),'coraza',{U[0]:.4,U[1]:.6},imp=JUSTO);pon('Codo.'+n,*une([(*bola(b,(.0460,)*3,11,18),OR),(*aro(b,base(nor(np.cross(e,d)+[0,.01,0])),.0470,.0060,24,6),ON),(*bola(b+nor(np.cross(e,d)+[0,.01,0])*.044,(.0130,.0130,.0080),6,10),OC)]),'metal',{U[1]:.5,U[2]:.5},imp=JUSTO)
        o=b+d*.030;l=Lf*.62;G=tiras_t(o,By,[(.038,0,.046,l*.10,BL),(.046,l*.10,.047,l*.16,AZ),(.047,l*.16,.050,l*.40,BL),(.050,l*.40,.048,l*.70,BL),(.048,l*.70,.046,l*.76,AZ),(.046,l*.76,.040,l*.95,BL)],26);fs=lambda dx,dz,oo:(lambda q:o+d*(l*.43+dz)+(By[:,0]*cos(q)+By[:,1]*sin(q))*(.0500+oo))(dx/.05);pon('Antebrazo.'+n,*une(G),'coraza',{U[2]:.5,U[3]:.5},imp=JUSTO);G=[]
        for i in range(3): q=2*pi*i/3*.05;G+=flor_(lambda dx,dz,oo:fs(q+dx,dz,oo),0,0,.022,.0016,0,5)
        pon('CobaltoA.'+n,*une(G),'tela',{U[2]:.5,U[3]:.5},imp=JUSTO)
        # taza por puno, con su plato
        c=b+d*Lf*1.0;pon('TazaP.'+n,*une(taza(c,By@np.diag([1,-1,-1]),.074,.078,.2,None,1)+plato(c+d*.004,By@np.diag([1,-1,-1]),.060)),'coraza',{U[3]:.55,'wrist.'+n:.45},imp=JUSTO)
        DE=mano(n,.0155,lambda V,N:tono(N,B2,BL),'coraza',(.0310,.0250),h=.0030);G=[];M=[]
        for k,D in enumerate(DE):
            for j in(1,2): dd=nor(D[j]-D[j-1]);(M if 1 else G).append((k,j,D[j],dd))
        for k,j,p,dd in M: pon(f'Junta{k+1}{j}.{n}',*aro(p,base(dd),.0148*(1.1 if k==0 else 1)*(1-.05*j),.0030,16,5),OR,'metal',f'finger{k+1}-{j}.{n}',imp=JUSTO)
        k3=DE[2][0];k2=DE[1][0];k5=DE[4][0];dd=nor(k3-w);kk=nor((k5-k2)-dd*((k5-k2)@dd));nn=nor(np.cross(dd,kk));nn=nn if nn@(DE[2][3]-DE[2][0])<0 else -nn;c=w*.48+k3*.52;pon('FlorM.'+n,*une(flor_(lambda dx,dz,oo:c+kk*dx+dd*dz+nn*(.0265+oo-6.*dx*dx),0,0,.0185,.0016,0,6)),'tela','wrist.'+n,imp=JUSTO)
def piernas(col):
    y,zc,L=medidas();pantalon(pal(ON,ON,OR,OR,OR),[.086,.074],.26,lambda V,N,C:tono(N,ON,OR),'metal',0.,46,.070,n='Pelvis')
    for s,n in LA:
        h,k,t,U=ejesp(n);d1=nor(k-h);d2=nor(t-k);l1=np.linalg.norm(k-h);l2=np.linalg.norm(t-k);B1=base(-d1);B2_=base(-d2)
        G=[];a=h+d1*l1*.28;G+=plato(a-d1*.004,B1,.088)
        for i,(t0,t1,r,dib,asa) in enumerate(((.30,.60,.082,1,-.6 if s>0 else 3.7),(.60,.90,.076,2,None))): c=h+d1*l1*t1;G+=taza(c,B1,r,l1*(t1-t0)-.004,.3*i,asa,dib)
        pon('Muslo.'+n,*une(G),'coraza',{U[0]:.5,U[1]:.5},imp=JUSTO);pon('Rodilla.'+n,*une([(*bola(k,(.0560,.0560,.0540),12,20),OR),(*aro(k,rot(0,90,0),.0565,.0072,26,7),ON),(*bola(k+V3(0,-.054,0),(.0150,.0090,.0150),7,12),AZ)]),'metal',{U[1]:.5,U[2]:.5},imp=JUSTO);G=plato(k+d2*.040,B2_,.080,A3)
        for i,(t0,t1,r,dib,asa) in enumerate(((.12,.48,.076,3,3.9 if s>0 else -.8),(.48,.84,.070,1,None))): c=k+d2*l2*t1;G+=taza(c,B2_,r,l2*(t1-t0)-.004,.5*i,asa,dib)
        pon('Espinilla.'+n,*une(G),'coraza',{U[2]:.5,U[3]:.5},imp=JUSTO)
        # babucha de porcelana con punta de oro y taloneras de laton
        f0=hue('foot.'+n,0);x0,y0=f0[0],f0[1];HF=cerca([U[3],'foot.'+n],.03);v=Vol((x0-.10,y0-.26,-.006),(x0+.10,y0+.13,f0[2]+.09),.0046);v.mas(v.tubo([t+[0,.006,.030],f0+[0,.010,.014],V3(x0,y0+.010,.056)],[.046,.050,.054]));v.mas(v.ell((x0,y0-.030,.052),(.054,.094,.046)),.03);v.mas(v.ell((x0+s*.003,y0-.126,.044),(.056,.076,.036)),.028);v.mas(v.tubo(spl([V3(x0+s*.003,y0-.170,.044),V3(x0+s*.004,y0-.218,.050),V3(x0+s*.004,y0-.236,.082),V3(x0+s*.004,y0-.214,.094)],9),np.linspace(.030,.0085,9)),.016);v.y(v.plano((0,0,.016),(0,0,-1)),.004);V,F=v.malla();N=nrm(V,F);C=tono(N,B2,BL);pt=V[:,1]<y0-.196;C[pt]=tono(N,ON,OC)[pt];pon('Zapato.'+n,V,F,C,'coraza',HF);G=[];up=lambda dx,dz,oo:(lambda p:p+V3(0,-.2,1)*oo if p is not None else V3(x0,y0-.1,.08))(corte(v,V3(x0+dx,y0-.108-dz,.22),V3(x0+dx,y0-.108-dz,.02)));G+=flor_(up,s*.003,.0,.034,.0022,0,6)
        q=np.linspace(0,2*pi,41);so=lambda a,z,o:V3(x0+s*.003*(cos(a)>0)+sin(a)*(.058+o),y0-.050-cos(a)*(.146+o),z);G.append((*tub([so(a,.014,.0) for a in q],.0090,7,cap=False),AZ));pon('ZapatoD.'+n,*une(G),'tela','foot.'+n,imp=JUSTO);V=np.array([so(a,.006,.004) for a in q[:-1]]+[V3(x0,y0-.05,.006)]);F=[(i,(i+1)%40,40) for i in range(40)];F=F if nrm(V,F)[40][2]<0 else [z[::-1] for z in F];pon('Suela.'+n,V,F,A2,'tela','foot.'+n,imp=JUSTO);pon('Tobillera.'+n,*une([(*aro(t+[0,.004,.036],base(d2),.0500,.0085,24,7),OR),(*bola(t+[s*.052,.0,.036],(.0110,)*3,6,10),AZ)]),'metal',HF,imp=JUSTO)
PARTES=[cara,tapa,torso,lumbre,bufanda,brazos,piernas]
