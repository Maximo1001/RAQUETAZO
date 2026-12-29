from kit import *
import lib
# Naftalina, desde cero: polilla y modista de alta costura. Antenas de pluma, melenita de pelusa con cinta de joya, gorguera de pelo, alas de abrigo con lunas y mordiscos
# en el borde (los agujeros los hace ella), vestido de talle bajo con sol art deco y flecos, guantes largos, cinta metrica, tijeras y alfiletero.
KC=1.40
BASE=dict(g='f',piel='#f0dcf0',piel2='#b090c0',mus=.30,peso=.18,pier=.75,hom=-.08,cint=.55,H=.292,mano=.50,carisma=dict(cab=KC,baja=.0,pecho=[.96,.96],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.08,pierna=1.,pie=1.06))
TOPE=92000
TRIS=dict(cenidoCuello=1100,Cabeza=2400,Melena=2600,Torso=2200,Mano=1400,Zapato=1300,Brazo=700,Pierna=1300)
SA,SB='#c8a0cc','#f8e4f2';PL,P2,P3,P4='#7a3f74','#43204c','#a8689c','#d8a4cc';OR,O2,O3='#ff9434','#b04a1a','#ffce84';CR,CS,CT='#fff6e8','#e6ccc8','#c09aa8';GO,GN,GC='#f4c44c','#9a641c','#fff0ac';TE,T2='#38b0a4','#17606c';NE='#22122c';RO='#e8486a'
GESTOS=lambda:dict(man=E(0,-.020,.080),par=E(0,-.06,.15))
def mecha(p,d,l,w,c,c2,up=(0,0,1),cae=.25,n=6):
    """mechon de pelusa con punta: dorso claro"""
    p=np.asarray(p,float);d=nor(np.asarray(d,float));V,F=tub([p+d*l*t+V3(0,0,-cae*l*t*t) for t in np.linspace(0,1,n)],lambda t:w*np.sin(pi*(.16+.84*t))**.8+.0006,6,up=up,forma=lambda q:(.62,1.));N=nrm(V,F);return V,F,tono(N,c2,c)
def cara(col):
    global VH;TA=lib.TA;CFG['O']=CFG['O']+[0,-.004,-.040];cabk(KC);VH=v=Vol(E(-.150,-.150,-.010),E(.150,.170,.290),.0032);v.mas(v.ell(E(0,.006,.142),(.108,.108,.108)));v.mas(v.ell(E(0,-.030,.074),(.066,.066,.050)),.05);V,F=v.malla();pon('Cabeza',V,F,tono(nrm(V,F),SA,SB),'piel','head')
    a,b=.100,.094;R_=[.003,.2,.4,.6,.8,.93,1.];nq=56;Q=np.linspace(0,2*pi,nq,endpoint=False);He=.300;V=[];U=[];fr=lambda x,z,o=0.:(lambda p:(p if p is not None else E(x,-.02,z))+nor(V3(x*5,-1,(z-.12)*3))*o)(corte(v,E(x,-.24,z),E(x,.06,z)))
    for r in R_:
        for q in Q: k=supel(q,a,b,2.2)*r;x,z=sin(q)*k,.120+cos(q)*k*(1-.0*r);x*=1-.32*max(0,(.10-z)/.075)**1.5;V.append(fr(x,z,.0020 if r<.99 else -.002));U.append((.5+x/He,.352+(z-.120)/He))
    V=np.array(V);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(len(R_)-1) for j in range(nq)];F=F if nrm(V,F)[:,1].mean()<0 else [q[::-1] for q in F];c0,k_=CFG['cab'];W=(V-c0)*k_+c0-[0,0,CFG['off']];TA.mete('cabeza',W,F,np.tile(hx(SB),(len(W),1)),'cara',TA.hw(W),uv=np.array(U));TA.OB[-1]['fj']=True
    TA.caraw(piel=SB,ojo=('#43105c','#b83ab0','#ffb0e0'),blanco='#fffafc',ew=TA.EW*1.08,eh=TA.EH*1.10,R=.086,ab=.80,baja=.62,inc=.030,sinnariz=1,sinceja=1,rubor=.50,rub='#f07090',lb=.8,bw=.066,by=.150,bs='media',boca1='#a02858',pest=1.5,parpado='#b070b8',tinta='#32143c',linea='#9a5a94',pliegue='#b878b0',casi=1.2)
    G=[(*bola(fr(0,.100,.0015),(.0085,.0065,.0070),7,11),'#f4b4d0')]
    for s in(1,-1):   # cejas finas en pluma y lunar de moda
        P=[fr(s*x,z,.0025) for x,z in((.020,.172),(.040,.186),(.064,.186),(.084,.172))];G.append((*tub(spl(P,14),lambda t:.0040*(1-.75*t)+.0006,6),P2))
    G.append((*bola(fr(.052,.070,.001),(.0032,.0018,.0032),5,8),NE));pon('Cejas',*une(G),'pelo','head',imp=JUSTO)
def melena(col):
    """casco de pelusa a lo garzon, cinta de joya y antenas"""
    v=Vol(E(-.165,-.150,-.010),E(.165,.190,.315),.0036);v.mas(v.ell(E(0,.026,.166),(.128,.122,.118)));v.mas(v.ell(E(0,.050,.110),(.122,.100,.085)),.04)
    for s in(1,-1): v.mas(v.ell(E(s*.104,-.030,.098),(.034,.050,.056)),.03)
    v.menos(v.ell(E(0,-.112,.108),(.092,.110,.080)),.012);V,F=v.malla();N=nrm(V,F);q=V-CFG['O'];an=np.arctan2(q[:,0],-(q[:,1]-.03));w=np.sin(an*13)*np.clip((.24-q[:,2])/.08,0,1);V=V+N*(.0035*w)[:,None];N=nrm(V,F);C=mix(tono(N,CS,CR),hx(CT),np.clip(-w-.55,0,1)*.7);C=mix(C,tono(N,P3,P4),ss(.070,.040,q[:,2]));pon('Melena',V,F,C,'pelo','head');h=lambda q_,z,o=0.:(lambda e:(lambda p:(p if p is not None else E(0,.03,z)+e*.12)+e*o)(corte(v,E(0,.026,z)+e*.24,E(0,.026,z)+e*.01)))(V3(sin(q_),-cos(q_),0));G=[]
    # mechones que bajan pegados al casco y levantan la punta
    def mech(q0,q1,z0,z1_,w,c,c2,lev=.030,o0=.002,n=9):
        P=[];N=[]
        for t in np.linspace(0,1,n): q_=q0+(q1-q0)*t;zz=z0+(z1_-z0)*t;P.append(h(q_,max(.066,zz),o0+.006*sin(pi*t)+lev*max(0,t-.62)**1.5/.234)-[0,0,max(0,.066-zz)]);N.append(V3(sin(q_),-cos(q_),.15))
        P=np.array(P);T=nor(np.gradient(P,axis=0));V=[];C=[];m=7;A=np.linspace(-1,1,m)
        for i,t in enumerate(np.linspace(0,1,n)):
            nn=nor(N[i]-T[i]*(N[i]@T[i]));sd=np.cross(T[i],nn);ww=w*sin(pi*(.17+.83*t))**.75+.0004
            for a in A: V.append(P[i]+sd*a*ww+nn*(1-a*a)*ww*.42-nn*.0015);C.append(mix(hx(c2),hx(c),np.clip(1-abs(a)*1.05+.25,0,1)))
        V=np.array(V);F=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(n-1) for j in range(m-1)];NN=np.repeat(np.array(N),m,0);F=F if (nrm(V,F)*NN).sum()>0 else [f[::-1] for f in F];G.append((V,F,np.array(C)));G.append((V-np.repeat(np.array(N),m,0)*.0035,[f[::-1] for f in F],hx(c2)*.9))
    K=2*pi
    for fila,(z0,z1_,n_,w,l0,cc) in enumerate(((.150,.034,21,.0270,.018,(P4,'#c088b8')),(.186,.062,19,.0275,.013,(CR,'#f6dce0')),(.232,.098,17,.0280,.007,('#ffffff',CR)))):
        g0=(1.02,.98,.84)[fila]
        for i in range(n_): q_=g0+(K-2*g0)*(i+.5*(fila%2)*.8)/(n_-1+.4*(fila%2));sg=1 if q_<pi else -1;mech(q_,q_-sg*.16,z0,z1_-.012*(i%3),w,cc[i%2],[P3,'#c49cb8','#d0aec4'][fila],l0)
    for i in range(15): q_=1.5+(K-3.)*i/14;mech(q_,q_,.274,.160-.010*(i%2),.0290,['#ffffff',CR][i%2],'#d4b4c6',.010,.001)
    for sg in(1,-1):   # flequillo a los lados y patilla curva
        for k,(q0,q1,z0,z1_,w) in enumerate(((.04,.46,.226,.182,.0170),(.16,.66,.226,.168,.0190),(.36,.86,.224,.140,.0210),(.74,1.04,.206,.092,.0220),(.98,1.10,.180,.076,.0190))): mech(sg*q0,sg*q1,z0,z1_,w,['#ffffff',CR][k%2],'#cfaac0',.006,.006)
    pon('Mechones',*une(G),'pelo','head',imp=JUSTO);G=[]
    # cinta de seda con ojo de polilla
    f=lambda u,w_,o=0.:h(2*pi*u,.220+.030*(w_-.5)+.014*(1-cos(2*pi*u))/2,.0205+o);V,F,C=tabla2(f,[0,1.],lambda i,j:[GO,PL,OR,PL,GO][j],[0,.10,.40,.60,.90,1.],None,lambda V:V-E(0,.026,.2),48,1);pon('Cinta',V,F,C,'tela','head',imp=JUSTO);p=h(0,.224,.030);R=np.stack(ejesN(V3(0,-1,.25)),1);G=disco_(p,R,.0290,((1.,P2),(.82,OR),(.60,CR),(.42,TE),(.22,NE)),26,.004);pon('JoyaO',*une(G),'tela','head',imp=JUSTO);G=[(*aro(p+R[:,2]*.002,R,.0300,.0048,28,7),GO),(*bola(p+R[:,2]*.012+R[:,0]*-.007+R[:,1]*.008,(.0045,.0045,.002),5,8,R),'#ffffff')]
    for i in range(12): q_=2*pi*i/12;d=R[:,0]*sin(q_)+R[:,1]*cos(q_);G.append((*bola(p+d*.0375,(.0052,)*3,5,8),GC if i%2 else GO))
    for i in range(5): d=R[:,0]*(i-2)*.30+R[:,1];G+=hoja_(p+d*.020,d,R[:,2],.078-.010*abs(i-2),.0125,[OR,P3][i%2],[O2,PL][i%2],.12,True)
    pon('JoyaC',*une(G),'metal','head',imp=JUSTO)
    # antenas de pluma
    for s in(1,-1):
        P=spl([E(s*.040,-.030,.262),E(s*.072,-.064,.330),E(s*.132,-.074,.400),E(s*.205,-.050,.446),E(s*.262,-.004,.440)],17);W=cadena('ant%d'%(s>0),'head',P[::4],r=.02,g=.4,k=30,kf=.9,d=.84,c=0);G=[(*tub(P,lambda t:.0082*(1-.72*t),7),P2),(*bola(P[0],(.016,.016,.013),7,11),P3)]
        for i in range(2,17):
            e=nor(P[i]-P[i-1]);n_=nor(V3(s*.1,-1,.35));sd=nor(np.cross(e,n_));t=i/16;l=.074*sin(pi*(.14+.80*t))**.8
            for q in(1,-1): G+=hoja_(P[i],nor(e*.55+sd*q),n_,l*(1. if q*sd[2]>0 else .86),.0088,[OR,O3][i%2],[O2,OR][i%2],.10,True,4,CR)
        pon('Antena%d'%(s>0),*une(G),'pelo',W,imp=JUSTO)
SEC=((1.0,.108,.070,.006,.070),(.74,.112,.084,.000,.080),(.42,.092,.076,.002,.080),(.14,.128,.100,.002,.085))
def torso(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;v=Vol((-.26,y-.22,zc-.13),(.26,y+.20,z1+.10),.0046)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.05)
    v.mas(v.ell((0,y-.050,zc+L*.70),(.092,.050,.056)),.04)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.05,y+.002,z1-.004),a+[-s*.022,0,.0]],[.044,.040]),.040)
    SUP,RAD=medidas_v(v,y,zc,L);V,F=v.malla();N=nrm(V,F);t=(V[:,2]-zc)/L;C=tono(N,P2,PL);m=(t>.90)|(np.abs(V[:,0])>.128);C[m]=tono(N,SA,SB)[m];pon('Torso',V,F,C,'tela',cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05));H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05);ex=fuera_((0,y,0));cuello(.046,.040,SA,SB,0.,.55,.07)
    # escote y tirantes
    G=[]
    for s in(1,-1): G.append((*tub([SUP(s*x,z,.004) for x,z in((.0,.80),(.030,.86),(.062,.95),(.082,1.03))],.0062,7),GO))
    q=np.linspace(.8,2*pi-.8,25);G.append((*tub([RAD(a,zc+L*.93,.004) for a in q],.0052,6),GO));pon('Escote',*une(G),'metal',H,imp=JUSTO)
    # sol art deco delante: rayos sueltos y gradas
    G=[];cx,cz=0.,.16;ra=lambda q,r:(cx+sin(q)*r,cz+cos(q)*r/L);n=13
    for i in range(n):
        q0=-1.30+2.6*i/n;q1=-1.30+2.6*(i+1)/n-.035;qm=(q0+q1)/2;r1=.196-.030*(i%2)-.075*abs(qm)**1.6;pr=[(q0,.050),(q0,r1*.92),(qm,r1),(q1,r1*.92),(q1,.050)];c=ra(qm,(r1+.05)/2);K=[]
        for k in range(5): A,B_=ra(*pr[k]),ra(*pr[(k+1)%5]);K+=[(A[0]*(1-t)+B_[0]*t-c[0],A[1]*(1-t)+B_[1]*t-c[1]) for t in(0,.33,.67)]
        G.append(calca_(lambda dx,dz,o:SUP(c[0]+dx,min(.98,c[1]+dz),o),K,[OR,CR,P4][i%3],.0045,4))
        A=ra(qm,r1+.011);G.append((*bola(SUP(A[0],A[1],.0055),(.0046,.0030,.0046),5,8),GO))
    for r,c in((.044,GO),(.030,TE),(.018,CR)): G.append(calca_(lambda dx,dz,o:SUP(cx+dx,cz+dz/L,o),circulo_(r,20),c,.0060+(.044-r)*.12,3))
    G.append((*tub([SUP(cx+sin(a)*.046,cz+cos(a)*.046/L,.0062) for a in np.linspace(0,2*pi,29)],.0040,6,cap=False),GN));pon('SolDeco',*une(G),'tela',H,imp=JUSTO);G=[]
    for i in range(11):   # rayos en la espalda
        q=pi+(i-5)*.155;G.append((*tub([RAD(q,zc+L*(.16+.70*t),.0035) for t in np.linspace(0,1,7)],.0040 if i%2 else .0026,5),[GO,P3][i%2]))
    pon('RayosE',*une(G),'tela',H,imp=JUSTO)
    # gargantilla de perlas: con el cuello
    p0=hue('neck01',0);O=CFG['O'];G=[];a_=V3(0,p0[1]+.004,z1+.0);b_=O+V3(0,.030,.070);d=nor(b_-a_);R=base(d)
    for t,r,k in((.42,.0475,.0078),(.56,.0450,.0070)):
        for i in range(20): q=2*pi*i/20;G.append((*bola(a_+(b_-a_)*t+(R[:,0]*cos(q)+R[:,1]*sin(q))*r,(k,)*3,6,9),'#fffdf6' if i%5 else GO))
    pon('cenidoPerlas',*une(G),'metal','neck01',imp=JUSTO)
def gorguera(col):
    y,zc,L=medidas();z1=zc+L;G=[];HG={'spine01':1.}
    for k,(r,z,l,w,n,c,c2,ez) in enumerate(((.082,z1+.004,.110,.0235,22,P4,P3,-.62),(.076,z1+.022,.096,.0230,20,CR,CT,-.26),(.066,z1+.040,.078,.0215,18,'#ffffff',CS,.14))):
        for i in range(n): q=2*pi*(i+.5*(k%2))/n;e=V3(sin(q),-cos(q)*.92,0);G.append(mecha(V3(0,y+.004,z)+e*r*.62*V3(1.12,1,1)+[0,0,-.016*max(0,cos(q))],e+V3(.10*sin(i*3.),0,ez+.10*cos(i*2.)-.20*max(0,cos(q))),l*1.34*(1+.12*sin(i*2.3)),w*1.22,c,c2,cae=.26,n=6))
    pon('Gorguera',*une(G),'pelo',HG,imp=JUSTO)
    # cinta metrica al cuello, con sus numeros
    for s,l in((1,.330),(-1,.245)):
        p=V3(s*.066,y-.128,z1-.006);f=lambda u,v:p+V3(s*.030*v+(u-.5)*.030,-.022*sin(min(1,v*2.4)*pi/2)-.004,.020-l*v);n=int(l/.0125);ed=[0]+[(i+1)/n for i in range(n)]
        cinta_('Metro%d'%(s>0),'met%d'%(s>0),'spine02',f,[0,.03,.96,1.],[GO,'#ffe24a',GO],V3(0,-1,.1),5,4,gro=.0036,k=9,extra=lambda S,f=f,n=n:S.extend([(*tub([np.array(f(.10,(i+.5)/n))+[0,-.0045,0],np.array(f(.62 if i%5==0 else .38,(i+.5)/n))+[0,-.0045,0]],.0014,4),NE if i%5 else RO) for i in range(1,n-1)]))
    G=[(*tub([V3(sin(q)*.112,y+.004-cos(q)*.118,z1+.012+.020*(1-cos(q))/2) for q in np.linspace(.58,2*pi-.58,30)],.0150,7,forma=lambda a:(.25,1.)),'#ffe24a')];pon('MetroC',*une(G),'tela',HG,imp=JUSTO)
def alas(col):
    y,zc,L=medidas();z1=zc+L;HA=[]
    def ala(s,th0,th1,R,Rb,A,comba,nm,cu,bandas,cols,back,dec,k_):
        """ala por radios: th desde abajo hacia fuera; R(u) contorno con mordiscos"""
        def f(u,v,o=0.): th=th0+(th1-th0)*u;r=.02+min(R(u)*v,Rb(u));d=V3(s*sin(th)*r,0,-cos(th)*r);return A+d+V3(0,comba*sin(min(1,v)*pi*.8)*.9+.05*v*v*(1-u)-o+.018*sin(u*17)*v,0)
        nu=56;W,iw=tr(bandas,[1]*(len(bandas)-1),.004);H=cads(nm,'spine02',f,[.08,.36,.64,.92],3,r=.03,g=.8,k=20,kf=.8,d=.85,c=0);G=[]
        for sg in(1,-1):
            V,F,p,q=m3(lambda u,v:f(u,v,.0035*sg),np.linspace(0,1,nu),W,lambda V:np.tile([0,-sg*1.,0],(len(V),1)));C=np.array([hx(c) for c in(cols if sg>0 else back)])[np.array(iw)[q]];G.append((V,F,C))
        G.append((*tub([f(u,1.) for u in np.linspace(0,1,nu)],.0066,6),cu))
        for sg in(1,-1):
            for u in np.linspace(.04,.96,8): G.append((*tub([f(u,v,.0062*sg) for v in np.linspace(.05,.985,8)],lambda t:.0042*(1-.6*t),5),P2 if sg>0 else P3))
            for(u0,v0,k,tipo) in dec:
                g=lambda dx,dz,o,sg=sg,u0=u0,v0=v0:(lambda r0:f(u0+dx/((th1-th0)*max(.08,R(u0)*v0)),v0+dz/R(u0),(.0065+o)*sg))(0)
                if tipo=='ojo':
                    for j,(e,c) in enumerate(((1.,NE),(.86,OR),(.68,CR),(.52,TE),(.30,NE))): G.append(calca_(g,[(a*e*1.0,b*e) for a,b in circulo_(k,20)],c,.0012*j+.001,2))
                    G.append(calca_(g,[(a-k*.12,b+k*.16) for a,b in circulo_(k*.11,8)],'#ffffff',.009,2))
                elif tipo=='luna': G.append(calca_(g,luna_(k),CR,.0015,2) if 0 else calca_(g,luna_(k),O3,.0015,3))
                else: G.append(calca_(g,estrella_(k,4,.34),CR,.0015,2))
        pon('Ala_'+nm,*une(G),'tela',H,imp=JUSTO)
    for s in(1,-1):
        mord=lambda u,L_:1-sum(d*np.exp(-((u-c)/w)**4) for c,w,d in L_);m1=((.30,.030,.13),(.47,.022,.09),(.80,.026,.10)) if s>0 else ((.22,.024,.10),(.56,.034,.14),(.69,.018,.07));m2=((.44,.035,.12),(.72,.030,.10)) if s>0 else ((.52,.040,.13),(.82,.026,.09))
        L1=lambda u:.42+.225*ss(.25,.95,u)-.10*ss(.93,1.,u);L2=lambda u:.42+.330*np.exp(-((u-.24)/.115)**2)-.05*u;R1=lambda u:(L1(u)-.018+.018*abs(sin(u*pi*9)))*mord(u,m1);R2=lambda u:(L2(u)-.017+.017*abs(sin(u*pi*8)))*mord(u,m2)
        ala(s,.72,2.10,L1,R1,V3(s*.030,y+.108,z1-.055),.070,'aa%d'%(s>0),CR,[0,.30,.34,.55,.60,.80,.84,.95,1.],[P2,OR,PL,CR,P3,OR,PL,CR],[PL,O3,P3,CR,P4,O3,P3,CR],((.62,.66,.062,'ojo'),(.30,.70,.034,'luna'),(.86,.72,.026,'e'),(.16,.48,.018,'e'),(.45,.42,.016,'e')),1)
        ala(s,-.10,.98,L2,R2,V3(s*.024,y+.092,z1-.120),.050,'ab%d'%(s>0),OR,[0,.28,.32,.62,.66,.90,1.],[P2,CR,O2,OR,P3,O3],[PL,CR,OR,O3,P4,CR],((.26,.52,.044,'ojo'),(.62,.76,.028,'luna'),(.25,.80,.018,'e'),(.86,.60,.018,'e')),1)
    pon('NudoA',*une([(*bola(V3(0,y+.108,z1-.080),(.052,.026,.075),9,16),CR)]+[mecha(V3(.018*(i-2.5),y+.118,z1-.03-.012*(i%2)),V3((i-2.5)*.25,.45,-1),.105,.020,[CR,P4][i%2],[CT,P3][i%2],cae=.1) for i in range(6)]),'pelo',{'spine02':1.},imp=JUSTO)
def falda(col):
    y,zc,L=medidas();H0={'root':.5,'spine05':.5};ex=fuera_((0,y,0));z0=zc+L*.10;w_=lambda q:.026*sin(q)
    def g(u,w,o=0.): a=2*pi*u;r=.142+.070*w**.8+.007*sin(a*11)*w+o;return V3(sin(a)*r,y+.002-cos(a)*(r*.86),z0+w_(a)-(.345+.030*abs(sin(a*4)))*w)
    H=falda_piernas('fn',g,12,3,k=18,r=.026,gv=7,lado=(1,2,3,4,5));G=[]
    ed=[0,.10,.30,.33,.60,.64,.90,.93,1.];U=np.linspace(0,1,45);W,iw=tr(ed,1,.004);iw=np.array(iw)
    V,F,p,q=m3(g,U,W,ex);c1=[PL,PL,GO,None,GO,None,GO,P2];C=np.array([hx(c1[iw[b]]) if c1[iw[b]] else hx((OR if a%4<2 else PL) if iw[b]==3 else (P3 if a%4<2 else PL)) for a,b in zip(p,q)])
    # zigzag nitido: cuadros por columnas
    V,F,C=mosaico(lambda u,v:g(u,v),44,12,lambda i,j:GO if i in(3,7,11) else PL if i<3 else ((OR if (j+i)%4<2 else P2) if i<7 else (P4 if (j-i)%4<2 else PL)),(0,-1,0));F=[f if np.cross(V[f[1]]-V[f[0]],V[f[3]]-V[f[0]])@((V[f[0]]-[0,y,0])*[1,1,0])>0 else f[::-1] for f in F];G.append((V,F,C));V,F,_,_=m3(lambda u,w:g(u,w,-.005),U,[0,.5,1.],ex);G.append((V,[f[::-1] for f in F],P2))
    n=52
    for i in range(n): u=(i+.5)/n;p=g(u,1.,-.002);G.append((*tub([p+[0,0,.012],p-[0,0,.026],p-[0,0,.062+.010*(i%2)]],[.0056,.0052,.0044],5),[GO,OR,O3][i%3]));G.append((*bola(p-[0,0,.066+.010*(i%2)],(.0058,)*3,5,7),CR if i%2 else GC))
    pon('Falda',*une(G),'tela',H,imp=JUSTO)
    # fajin al bies con lazo en la cadera
    fj=lambda q,h,o:RAD(q,zc+L*.12+w_(q)+h,.012+o);V,F,C=tabla2(lambda u,w:fj(2*pi*u,-.030+.060*w,.006*sin(w*pi)),[0,1.],lambda i,j:[O2,OR,O3,OR,O2][j],[0,.12,.44,.56,.88,1.],None,ex,44,1);pon('Fajin',V,F,C,'tela',H0,imp=JUSTO);k=fj(.95,.0,.016);x,z,o=ejesN(V3(.75,-1,.0));R=np.stack([x,z,o],1);pon('Lazo',*une(lazo(k,R,.085,.080,O3,O2,GO,1.15)),'tela',H0,imp=JUSTO)
    for j,(dx,l) in enumerate(((.034,.235),(-.016,.175))): cinta_('LazoC%d'%j,'lz%d'%j,'root',lambda u,v:k+x*(dx*(.3+v)+(u-.5)*(.040+.022*v))+o*(.012+.020*sin(v*pi))+V3(0,0,-.016-l*v),[0,.80,.86,1.],[OR,CR,O2],o,4,5,gro=.0050,k=9)
    # tijeras de sastra colgando
    p=RAD(-1.05,zc+L*.12+w_(-1.05),.026);W=cadena('tij','root',[p,p-[0,0,.06],p-[0,0,.13],p-[0,0,.22]],r=.03,g=7,k=12,kf=.6,d=.88,c=70);o=nor(V3(-.80,-.75,0));x=V3(.75,-.80,0)*1.;x=nor(np.cross(o,(0,0,1)));c=p-[0,0,.115];X=lambda a,b,h=0.:c+x*a+V3(0,0,b)+o*h;G=[(*tub([p,X(0,.062)],.0030,5),GO)]
    for s in(1,-1): G+=[(*tub([X(s*.021+sin(q)*.018,.040+cos(q)*.022,.002*s) for q in np.linspace(0,2*pi,21)],.0060,7,cap=False),GO),(*tub([X(s*.014,.020,.002*s),X(0,-.004,.002*s)],.0058,7),GO)]+lamina([(-.007*s,0),(.004*s,-.004),(.010*s,-.105),(-.001*s,-.030)][::1],X(-.0,-.004,.003*s),np.stack([x,V3(0,0,1),o],1),.0022,'#e4ecf8','#ffffff',.0014)
    G.append((*bola(X(0,-.004,.006),(.0075,)*3,6,9),GN));pon('Tijeras',*une(G),'metal',W,imp=JUSTO)
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);d=nor(w-b);e=nor(b-a);By=base(d);Bz=base(e);Lf=np.linalg.norm(w-b);miembro('Brazo.'+n,[a+[-s*.02,0,.0],a+(b-a)*.5,b,b+(w-b)*.3],[.041,.036,.033,.034],lambda V,N,t:tono(N,SA,SB),'piel',cerca(U,.04),h=.0040)
        # tirante de pelusa en el hombro
        G=[];R=rot(0,s*30,0)
        for i in range(13): q=2*pi*i/13;ee=R[:,0]*cos(q)+R[:,1]*sin(q);G.append(mecha(a+V3(-s*.004,0,.020)+ee*.016,ee+R[:,2]*.25,.052,.0165,[CR,P4][i%2],[CS,P3][i%2],cae=.35))
        pon('Hombro.'+n,*une(G),'pelo',{'shoulder01.'+n:.4,'upperarm01.'+n:.6},imp=JUSTO)
        # guante largo de seda con cenefa y vuelo de pelusa
        P=spl([a+(b-a)*.62,b,b+(w-b)*.5,w+d*.012],26);T=nor(np.gradient(P,axis=0));x=Bz[:,0];BB=[]
        for t in T: x=nor(x-t*(x@t));BB.append((x,np.cross(t,x)))
        def g(u,v,o=0.): t=np.clip(v,0,1)*25;i=min(24,int(t));c=P[i]+(P[i+1]-P[i])*(t-i);q=2*pi*u;r=np.interp(v,[0,.10,.42,.60,1.],[.050,.046,.042,.044,.033])+.0016*sin(v*60)*(v>.2)+o;B_=BB[i];return c+(B_[0]*cos(q)+B_[1]*sin(q))*r
        W,iw=tr([0,.05,.10,.14,.86,.90,1.],[1,1,1,12,1,1],.002);V,F,p_,q_=m3(g,np.linspace(0,1,21),W,lambda V:V-P[((V[:,None]-P[None])**2).sum(-1).argmin(1)]);pon('Guante.'+n,V,F,np.array([hx(c) for c in(GO,P2,GO,PL,GO,P2)])[np.array(iw)[q_]],'tela',cerca(U+['wrist.'+n],.03),imp=JUSTO);G=[]
        for i in range(15): q=2*pi*i/15;c=P[0]+e*.012;ee=Bz[:,0]*cos(q)+Bz[:,1]*sin(q);G.append(mecha(c+ee*.036,ee-e*.55,.046,.0150,[CR,'#ffffff'][i%2],CS,cae=.15))
        for i in range(6): G.append((*bola(g(.25+.0*s,.50+.055*i,.001),(.0050,)*3,5,8),GC))
        pon('GuanteV.'+n,*une(G),'pelo',{U[1]:.8,U[2]:.2},imp=JUSTO);DE=mano(n,.0125,lambda V,N:tono(N,P2,PL),'tela',(.0265,.0205),h=.0027)
        k2,k5=DE[1][0],DE[4][0];dd=nor(DE[2][0]-w);kk=nor((k5-k2)-dd*((k5-k2)@dd));nn=nor(np.cross(dd,kk));nn=nn if nn@(DE[2][3]-DE[2][0])<0 else -nn
        dz=nor(DE[1][3]-DE[1][2]);G=[torno(DE[1][3]-dz*.020,[(.0135,0),(.0150,.003),(.0135,.006),(.0115,.024),(.0070,.031),(0,.033)],base(dz),14,cols=[GN,GO,GC,GO,GO,GC])];pon('Dedal.'+n,*une(G),'metal',f'finger2-3.{n}',imp=JUSTO)
        c=w*.5+DE[2][0]*.5;pon('RomboM.'+n,*une([calca_(lambda dx,dz_,o:c+kk*dx+dd*dz_+nn*(.0215+o-8*dx*dx),[(0,.017),(.009,0),(0,-.017),(-.009,0)],OR,.001,3)]),'tela','wrist.'+n,imp=JUSTO)
        if n=='R':   # alfiletero de tomate en la muneca
            q=np.argmax([V3(0,-.5,.6)@(By[:,0]*cos(t)+By[:,1]*sin(t)) for t in np.linspace(0,2*pi,24)])*2*pi/23;o=By[:,0]*cos(q)+By[:,1]*sin(q);c=w-d*.045+o*.052;R=base(o);G=[(*aro(w-d*.045,By,.0380,.0085,24,7),P2),(*bola(c,(.034,.034,.026),10,18,R),RO)]+[(*tub([c+(R[:,0]*cos(t)*sin(h)*.034+R[:,1]*sin(t)*sin(h)*.034+o*cos(h)*.026)*1.01 for h in np.linspace(.15,1.45,7)],.0028,5),'#9c1c3c') for t in np.linspace(0,2*pi,7)[:-1]]+[(*bola(c+o*.026,(.010,.010,.005),6,10,R),'#3f9a58')]
            for t,h,cc in((.4,.6,'#ffffff'),(1.7,.8,TE),(3.,.7,OR),(4.2,.55,GC),(5.3,.9,'#6a8cff')): e_=nor(R[:,0]*cos(t)*sin(h)+R[:,1]*sin(t)*sin(h)+o*cos(h));G+=[(*tub([c+e_*.024,c+e_*.052],.0016,4),'#e4ecf8'),(*bola(c+e_*.054,(.0060,)*3,6,9),cc)]
            pon('Alfiletero',*une(G),'tela',U[3],imp=JUSTO)
def piernas(col):
    y,zc,L=medidas();pantalon(pal(P2,P2,PL,PL,PL),[.078,.066],.42,lambda V,N,C:tono(N,P2,PL),'tela',0.,46,.070,n='Culote')
    for s,n in LA:
        h,k,t,U=ejesp(n);f=hue('foot.'+n,0);miembro('Pierna.'+n,[h,h+(k-h)*.5,k,k+(t-k)*.35,t+[0,.0,.02],f+[0,.012,.01]],[.068,.060,.047,.050,.030,.030],lambda V,N,t:tono(N,'#8a5a8c','#e4b4d4'),'tela',cerca(U,.04),h=.0046)
        d=nor(t-k)
        P=spl([h+(k-h)*.35,h+(k-h)*.7,k,k+(t-k)*.35,k+(t-k)*.7,t+[0,0,.014]],57);T=nor(np.gradient(P,axis=0));x=V3(1,0,0);BB=[]
        for q in T: x=nor(x-q*(x@q));BB.append((x,np.cross(q,x)))
        rr=lambda v:np.interp(v,[0,.22,.42,.62,.82,1.],[.0650,.0560,.0500,.0530,.0400,.0325])+.0012
        def md(i,j): d=abs(j%10-5)+abs(i%14-7)*.72;return OR if d<1.6 else GO if d<2.5 else '#d8a0cc' if d<4.4 else P2 if d<5.4 else '#a8689c'
        V,F,C=mosaico(lambda u,v:(lambda i:P[i]+(BB[i][0]*cos(2*pi*u)+BB[i][1]*sin(2*pi*u))*rr(v))(int(round(v*56))),20,56,md,(0,-1,0));ce=P[np.array([((P-V[f[0]])**2).sum(1).argmin() for f in F])];F=[f if np.cross(V[f[1]]-V[f[0]],V[f[3]]-V[f[0]])@(V[f[0]]-c_)>0 else f[::-1] for f,c_ in zip(F,ce)];pon('Media.'+n,V,F,C,'tela',cerca(U,.04),imp=JUSTO)
        # zapato de baile con tacon y pulsera
        x0,y0=f[0],f[1];v=Vol((x0-.08,y0-.24,-.006),(x0+.08,y0+.12,f[2]+.07),.0042);v.mas(v.tubo(spl([V3(x0,y0+.030,.074),V3(x0,y0-.030,.060),V3(x0+s*.002,y0-.105,.032),V3(x0+s*.003,y0-.168,.026)],12),np.interp(np.linspace(0,1,12),[0,.35,.75,1.],[.036,.034,.036,.022])));v.menos(v.ell((x0,y0-.028,.104),(.028,.060,.034)),.008);v.y(v.plano((0,0,.010),(0,0,-1)),.003);V,F=v.malla();N=nrm(V,F);C=tono(N,O2,OR);m=V[:,1]<y0-.128;C[m]=tono(N,GN,GO)[m];pon('Zapato.'+n,V,F,C,'cuero',cerca([U[3],'foot.'+n],.03))
        G=[(*tub([V3(x0,y0+.046,.062),V3(x0,y0+.048,.030),V3(x0,y0+.050,.002)],[.026,.0165,.0190],12),P2),(*aro(V3(x0,y0+.050,.005),np.eye(3),.0185,.0040,16,6),GO)];P=[V3(x0+s*.002+sin(q)*.034*(1-.25*(cos(q)<-.5)),y0-.105-cos(q)*.074,.009) for q in np.linspace(0,2*pi,33)];G.append((*tub(P,.0068,6,cap=False),P2));V=np.array(P[:-1]+[V3(x0,y0-.105,.005)]);F=[(i,(i+1)%32,32) for i in range(32)];F=F if nrm(V,F)[32][2]<0 else [q[::-1] for q in F];G.append((V,F,P2));pon('Tacon.'+n,*une(G),'cuero','foot.'+n,imp=JUSTO)
        c=t+V3(0,.004,.012);G=[(*aro(c,base(d),.0360,.0062,24,7),P2),(*bola(c+V3(s*.036,-.006,0),(.0085,)*3,7,10),GO)];st=lambda y_:(lambda p:p if p is not None else V3(x0,y_,.07))(corte(v,V3(x0,y_,.20),V3(x0,y_,.01)));G.append((*tub([c+V3(0,-.036,0),V3(x0,y0-.062,.088),st(y0-.092)+[0,0,.003]],.0062,7),P2));p=st(y0-.112)+[0,-.004,.006];G+=[calca_(lambda dx,dz,o:p+V3(dx,-dz*.95-.3*0,dz*-.30+o),circulo_(r_,16),cc,o_,2) for r_,cc,o_ in((.020,P2,.002),(.0165,OR,.004),(.011,CR,.006),(.0065,TE,.008))];pon('Correa.'+n,*une(G),'cuero',cerca([U[3],'foot.'+n],.03),imp=JUSTO)
PARTES=[cara,melena,torso,gorguera,alas,falda,brazos,piernas]
