from kit import *
import lib
# Tintero, desde cero: capitan pulpo sin barco. Cabeza con saco caido hacia atras, bigotazo y barba de tentaculos, parche "por elegancia", tricornio enorme,
# casaca azul de botones de oro, pata de palo y cuatro brazos de mas a la espalda: dos raquetas, el catalejo y su barco (en una botella).
KC=1.40
BASE=dict(g='m',piel='#e2607c',piel2='#93305a',mus=.62,peso=.48,pier=.05,hom=.45,cint=.10,H=.318,mano=.72,baj=.02,carisma=dict(cab=KC,baja=.0,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.18,pierna=1.,pie=1.12))
TOPE=88000
TRIS=dict(cenidoCuello=1300,Cabeza=4200,Torso=2000,Mano=1500,Calzon=1500,Bota=1500,Suela=300)
PA,PB,PC='#a8335c','#e8627c','#ff96a0';VA,VB='#ffe0c0','#e8a890';MO,M2='#7c2450','#c23f68';AZ,A2,A3='#26407c','#152450','#4068b4';OR,ON,OC='#f4be42','#9c6218','#ffe9a0';CR,CS='#fff4de','#d8c4a4';RO,R2='#d83a34','#8c1c28';CU,CU2='#5c3424','#34191a';MA,MB,MC='#b87a44','#7c4a26','#dca868';NE='#1c1228';VI='#a8e4d8'
GESTOS=lambda:dict(man=E(0,-.020,.070),par=E(0,-.06,.15))
def tent(P,r0,r1,s=1,n=26,m=12,ven=(0,0,-1),vent=True,cs=None,pot=1.):
    """tentaculo: lomo coral con motas, vientre crema y ventosas. ven: hacia donde mira el vientre al empezar"""
    a_,b_,v_=cs or (PA,PB,VA);S=spl(P,n);T=nor(np.gradient(S,axis=0));z=np.asarray(ven,float);z=nor(z-T[0]*(z@T[0]));B=[]
    for t in T: z=nor(z-t*(z@t));B.append((z,np.cross(t,z)))
    r=lambda t:(r0+(r1-r0)*t**pot)*np.sqrt(max(.06,1-max(0,1-(1-t)*(n-1)/2.2)**2));tt=np.linspace(0,1,n);G=[]
    for q0,q1,k,c in((-.95,.95,5,v_),(.95,2*pi-.95,m,b_)):
        Q=np.linspace(q0,q1,k);V=np.array([S[i]+(B[i][0]*cos(q)+B[i][1]*sin(q))*r(tt[i])*(1.03 if k==5 else 1) for i in range(n) for q in Q]);F=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n-1) for j in range(k-1)];ce=np.repeat(S,k,0);F=F if (nrm(V,F)*(V-ce)).sum(1).mean()>0 else [f[::-1] for f in F];G.append((V,F,hx(c) if k==5 else mix(np.tile(hx(b_),(len(V),1)),hx(a_),np.tile(np.exp(-((Q-pi)/.75)**2),n)*.75)))
    if vent:
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S,axis=0),axis=1))];x=.4*r0;f=0
        while x<L[-1]*.97:
            t=x/L[-1];i=min(n-1,int(round(np.interp(x,L,range(n)))));q=.42*(1 if f%2 else -1) if r(t)>.014 else 0;o=B[i][0]*cos(q)+B[i][1]*sin(q);R=base(o);k=r(t)*.36;G+=[(*aro(S[i]+o*r(t)*1.02,R,k*.80,k*.34,9,5),VB),(*bola(S[i]+o*r(t)*1.01,(k*.62,k*.62,k*.25),4,8,R),M2)];x+=k*(1.35 if q else 2.5);f+=1
    for i in range(3,n-4,4):
        for q,k in((pi*.72,.30),(pi*1.22,.22)): o=B[i][0]*cos(q+i*.3)+B[i][1]*sin(q+i*.3);G.append((*bola(S[i]+o*r(tt[i])*.97,(r(tt[i])*k,r(tt[i])*k*1.3,r(tt[i])*.10),4,8,base(o)),MO))
    return G
def raqueta(p,R,c1,c2,c3,k=1.):
    """raqueta pequena: R[:,2] del mango a la cabeza, R[:,1] la normal"""
    X=lambda a,b,h=0.:p+(R[:,0]*a+R[:,2]*b+R[:,1]*h)*k;e=lambda q,d=1.:X(sin(q)*.086*d,.265-cos(q)*.110*d);Q=np.linspace(0,2*pi,33);G=[(*tub([e(q) for q in Q],.0095*k,8,cap=False),c1),(*tub([e(q,1.10) for q in np.linspace(pi*.62,pi*1.38,14)],.0060*k,7),c2),(*tub([X(0,-.060),X(0,.055)],.0135*k,9),c3),(*aro(X(0,-.060),base(R[:,2]),.0135*k,.0050*k,14,6),c2)]+[(*tub([X(0,.050),X(s*.020,.095),X(s*.050,.170)],.0078*k,7),c2) for s in(1,-1)]
    for i in range(3): G.append((*aro(X(0,-.030+.026*i),base(R[:,2]),.0138*k,.0022*k,12,5),c2))
    for a in np.linspace(-.062,.062,6): h=.110*np.sqrt(1-(a/.086)**2);G+=[(*tub([X(a,.265-h,.001),X(a,.265+h,.001)],.0016*k,4),CR)]
    for b in np.linspace(-.084,.084,7): h=.086*np.sqrt(1-(b/.110)**2);G+=[(*tub([X(-h,.265+b,-.001),X(h,.265+b,-.001)],.0016*k,4),CR)]
    return G
def cara(col):
    global VH;TA=lib.TA;CFG['O']=CFG['O']+[0,-.008,-.022];cabk(KC);VH=v=Vol(E(-.180,-.150,-.020),E(.180,.330,.330),.0036)
    v.mas(v.ell(E(0,-.004,.120),(.122,.108,.110)));v.mas(v.ell(E(0,.050,.190),(.122,.110,.096)),.05);v.mas(v.ell(E(0,.150,.170),(.118,.120,.098)),.05);v.mas(v.ell(E(0,.215,.110),(.070,.075,.066)),.05)
    for s in(1,-1): v.mas(v.ell(E(s*.056,-.082,.196),(.040,.026,.018)),.024)
    V,F=v.malla();N=nrm(V,F);C=tono(N,PA,PB);pon('Cabeza',V,F,C,'piel','head');h=lambda q,z,o=0.:(lambda e:(lambda p:(p if p is not None else E(0,0,z)+e*.1)+e*o)(corte(v,E(0,.06,z)+e*.30,E(0,.06,z)+e*.01)))(V3(sin(q),-cos(q),0))
    # cara clara dibujada
    a,b=.110,.080;R_=[.003,.2,.4,.6,.8,.93,1.];nq=60;Q=np.linspace(0,2*pi,nq,endpoint=False);He=.330;V=[];U=[];fr=lambda x,z,o:(lambda p:(p if p is not None else E(x,-.02,z))+nor(V3(x*4,-1,(z-.12)*2))*o)(corte(v,E(x,-.24,z),E(x,.04,z)))
    fo=lambda q:(sin(q)*supel(q,a,b,2.4),.122+cos(q)*supel(q,a,b,2.4)-.014*cos(q*2)*.5*(cos(q)>0))
    for r in R_:
        for q in Q: x,z=fo(q);x*=r;z=.122+(z-.122)*r;V.append(fr(x,z,.0026 if r<.99 else -.002));U.append((.5+x/He,.352+(z-.122)/He))
    V=np.array(V);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(len(R_)-1) for j in range(nq)];F=F if nrm(V,F)[:,1].mean()<0 else [q[::-1] for q in F];c0,k_=CFG['cab'];W=(V-c0)*k_+c0-[0,0,CFG['off']];TA.mete('cabeza',W,F,np.tile(hx('#ffa6a4'),(len(W),1)),'cara',TA.hw(W),uv=np.array(U));TA.OB[-1]['fj']=True
    TA.caraw(piel='#ffa6a4',ojo=('#7a3208','#e89018','#fff08a'),blanco='#fffbea',ew=TA.EW*.98,eh=TA.EH*.98,R=.080,ab=.72,baja=.72,inc=-.02,sinnariz=1,sinceja=1,rubor=.45,rub='#f0486a',lb=0,bw=.110,by=.146,bs='torcida',boca1='#7a1c3c',pest=0,tinta='#4a1030',linea='#c04a68',pliegue='#d06078',casi=1.5)
    G=[]
    for i,q in enumerate(np.linspace(0,2*pi,27)[:-1]): x,z=fo(q);k=.0042+.0026*(i%3==0)+.0014*(i%2);p=fr(x*1.045,.122+(z-.122)*1.06,.0005);G.append((*bola(p,(k*1.2,k*.5,k*1.2),5,9),MO))
    r=rs(7)
    for i in range(46):
        q=pi+(r.rand()-.5)*3.9;z=.060+.190*r.rand();k=.006+.011*r.rand();p=h(q,z,.0);n=nor(p-E(0,.08,.15));G.append((*bola(p,(k,k*1.15,.0022),4,10,base(n)),MO if i%3 else M2))
        if k>.012: G.append((*bola(p+n*.0012,(k*.55,k*.62,.0022),4,9,base(n)),PC))
    pon('Motas',*une(G),'piel','head',imp=JUSTO)
    # cejas de brazo corto, nariz chata y bigotazo rizado
    G=[]
    for s in(1,-1): P=[fr(s*x,z,.007) for x,z in((.022,.190),(.045,.203),(.070,.200),(.094,.182))]+[fr(s*.104,.172,.012)];G+=tent(P,.0125,.0045,s,16,10,(0,-.2,-1),False,(MO,'#94305c',MO))
    pon('Cejas',*une(G),'pelo','head',imp=JUSTO);p=fr(0,.130,.004);G=[(*bola(p,(.0225,.0190,.0165),9,14),PC),(*bola(p+[.006,-.017,.005],(.0050,.0025,.0035),5,8),'#ffe4dc')];pon('Nariz',*une(G),'piel','head',imp=JUSTO);G=[]
    for s in(1,-1):
        P=[fr(s*.006,.112,.004),fr(s*.034,.104,.010),fr(s*.066,.101,.013),fr(s*.096,.105,.016)];c=P[-1]+V3(s*.022,.0,.030);P+=[c+V3(s*cos(t),-.10*t,sin(t))*(.034-.0040*(t+pi/2)) for t in np.linspace(-1.1,3.9,9)];G+=tent(P,.0165,.0052,s,26,9,(0,-.35,-1))
    pon('Bigote',*une(G),'piel','head',{} and None,imp=JUSTO) if 0 else pon('Bigote',*une(G),'piel','head',imp=JUSTO)
    # barba: cinco tentaculos con vida
    for i,(x,z,l,dx) in enumerate(((-.082,.066,.125,-.030),(-.044,.040,.165,-.018),(0,.030,.190,.012),(.044,.040,.160,.020),(.082,.066,.130,.034))):
        p=fr(x,z,-.008);P=[p,p+V3(dx*.4,-.030,-l*.28),p+V3(dx*.9,-.042,-l*.60),p+V3(dx*1.2+.010,-.034,-l*.88),p+V3(dx*1.2+.030*(1 if x>=0 else -1),-.040,-l),p+V3(dx*1.2+.040*(1 if x>=0 else -1),-.046,-l*.86)];W=cadena('bar%d'%i,'head',P[:5],r=.022,g=4,k=14,kf=.6,d=.88,c=70);pon('Barba%d'%i,*une(tent(P,.0215-.002*abs(i-2),.0055,1,16,9,(0,1,-.1),False)+[(*aro(P[2]+(P[3]-P[2])*.2,base(P[3]-P[2]),.0165,.0045,16,6),OR)]*(i in(0,3))),'piel',W,imp=JUSTO)
    # parche con ribete y su cinta
    R=base(nor(V3(-.42,-1,.05)));c=fr(-.052,.142,.013);x,z_,o=ejesN(V3(-.42,-1,.02));R=np.stack([x,z_,o],1);T=[(.044*sin(q)*(1-.10*(cos(q)<0)*abs(cos(q))),.036*cos(q)-.004) for q in np.linspace(0,2*pi,25)[:-1]];pf=lambda a_,b_,h_=0.:c+R@V3(a_,b_,h_-9.*a_*a_-4*b_*b_);V=np.array([pf(a_*e,b_*e,.004) for e in(1.,.55,.02) for a_,b_ in T]);F=[(i*24+j,i*24+(j+1)%24,(i+1)*24+(j+1)%24,(i+1)*24+j) for i in range(2) for j in range(24)];F=F if (nrm(V,F)@o).mean()>0 else [q[::-1] for q in F];G=[(V,F,A2),(*tub([pf(a_,b_,.003) for a_,b_ in T+T[:1]],.0042,7,cap=False),OR),calca_(lambda a_,b_,h_:pf(a_,b_-.002,.004+h_),estrella_(.0175),OR,.003,2)]
    cinta=[pf(.036,.026,.001),fr(.0,.196,.010),fr(.050,.232,.008)],[pf(-.040,-.006,.0),h(-1.25,.150,.008),h(-1.8,.170,.008),h(-2.4,.205,.008)]
    for P in cinta: G.append((*tub(spl(P,14),.0062,7,forma=lambda q:(1.,.55)),A2))
    pon('Parche',*une(G),'tela','head',imp=JUSTO)
def tricornio(col):
    c=E(.0,.024,.252);R=rot(-7,7,0);T=lambda x,y,z:c+R@V3(x,y,z);pun=(1.05,-1.05,pi)
    def al(q): return max(max(0,cos((q-p+pi)%(2*pi)-pi))**1.0 for p in pun)
    def f(u,w,o=0.):
        q=2*pi*u;k=al(q);k=np.clip((k-.50)/.50,0,1);sm=k*k*(3-2*k);r1=.166+.082*sm;up=.128-.078*sm;up+=.020*max(0,cos(q))**2*(1-sm);r=.112+(r1-.112)*np.sin(min(1,w*1.25)*pi/2);z=up*w**2.1;return T(sin(q)*(r+o*.6*w),-cos(q)*(r*1.02+o*.6*w),z-.004+o*(1-w))
    ex=lambda V:(V-T(0,0,.3));G=[]
    V,F,_,_=m3(lambda u,w:f(u,w,.0),np.linspace(0,1,61),np.linspace(0,1,8),lambda V:V-T(0,0,.10));  # cara de dentro/fuera
    fu=[q for q in F];G.append((V,fu,tono(nrm(V,fu),A2,AZ)));V2=np.array([f(u,w,-.006) for w in np.linspace(0,1,8) for u in np.linspace(0,1,61)]);G.append((V2,[q[::-1] for q in fu],AZ));pon('Ala',*une(G),'tela','head',imp=JUSTO)
    G=[(*tub([f(u,1.,-.003) for u in np.linspace(0,1,73)],.0085,8,cap=False),OR),(*tub([f(u,.86,-.012) for u in np.linspace(0,1,73)],.0036,6,cap=False),OC)];pon('Galon',*une(G),'metal','head',imp=JUSTO)
    v=Vol(E(-.14,-.12,.215),E(.14,.18,.42),.0045);v.mas(v.ell(T(0,0,.010),(.112,.114,.092)));v.y(v.plano(T(0,0,-.018),R@V3(0,0,-1)),.004);V,F=v.malla();N=nrm(V,F);pon('Copa',V,F,tono(N,A2,AZ),'tela','head')
    # pelusa crema en el borde de atras, plumas y emblema de raquetas cruzadas
    G=[]
    for i,(q,l,w,cc,c2) in enumerate(((1.35,.30,.036,CR,CS),(1.62,.265,.034,RO,R2),(1.10,.235,.030,OC,OR))):
        p=f(q/(2*pi),.40,-.010);d=nor(R@V3(.42-.16*i,.42-.1*i,1.05+.12*i));P=[p+d*l*t+V3(.10*l*t*t*2.2,.30*l*t*t,-.34*l*t**2.4) for t in np.linspace(0,1,12)];G.append((*tub(P,lambda t:.0042*(1-.7*t),6),c2))
        for j in range(3,12):
            e=nor(P[j]-P[j-1]);sd=nor(np.cross(e,V3(0,-1,.2)))
            for s in(1,-1): G+=hoja_(P[j-1],nor(e*.75+sd*s*.80),(0,-1,.3),w*(1.35-.05*abs(j-5)),.0100,cc if (j+(s>0))%2 else c2,None,.15,True,4)
    pon('Plumas',*une(G),'pelo','head',imp=JUSTO);G=[];p=f(0,.66,-.022);x,z,o=ejesN(nor(R@V3(0,-1,.35)));B=np.stack([x,z,o],1);X=lambda a_,b_,h_=0.:V3(*f(a_/(2*pi*.175),.66+b_/.150,-.014-h_))+[0,-.009-h_,.004]
    for s in(1,-1):
        d=nor(V3(s*.62,.78,0));m_=lambda t,o_=0.,h_=0.:X(*(d*t+V3(-d[1],d[0],0)*o_)[:2],h_+.004+.003*(s>0));G+=[(*tub([m_(-.046),m_(.004)],.0044,7),OR),(*tub([m_(.030-cos(q)*.027,sin(q)*.021) for q in np.linspace(0,2*pi,21)],.0040,7,cap=False),OR)]+[(*tub([m_(.030-.022,k),m_(.030+.022,k)],.0012,4),CR) for k in(-.009,0,.009)]+[(*tub([m_(.030+k,-.017),m_(.030+k,.017)],.0012,4),CR) for k in(-.010,0,.010)]
    G.append((*bola(X(0,-.030,.010),(.0105,)*3,8,12),'#ffffff'));pon('Emblema',*une(G),'metal','head',imp=JUSTO)
SEC=((1.0,.160,.100,.004,.075),(.78,.178,.128,-.006,.090),(.52,.158,.120,-.006,.095),(.26,.150,.114,-.006,.085),(.04,.148,.112,-.002,.075))
def torso(col):
    global SUP,RAD,SUC;y,zc,L=medidas();z1=zc+L;v=Vol((-.33,y-.26,zc-.12),(.33,y+.24,z1+.12),.0052)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.055)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.06,y+.002,z1+.002),a+[-s*.024,0,.002]],[.058,.058]),.048)
    SUP,RAD=medidas_v(v,y,zc,L);V,F=v.malla();N=nrm(V,F);C=tono(N,CS,CR);t_=(V[:,2]-zc)/L;m_=(t_>.62)&((np.abs(V[:,0])>.090)|(V[:,1]>y-.03));C[m_]=tono(N,A2,AZ)[m_];pon('Torso',V,F,C,'tela',cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05));H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05);ex=fuera_((0,y,0));cuello(.066,.058,PA,PB,0.,1.05,.10)
    # chaleco a rayas
    U=[-1.,-.93,-.78,-.62,-.47,-.31,-.16,-.05,.05,.16,.31,.47,.62,.78,.93,1.];cu=[OR]+[RO,CR,RO,CR,RO,CR,OR,CR,RO,CR,RO,CR,RO]+[OR];g=lambda u,w:SUP(u*(.135-.050*max(0,w-.35)),.06+.62*w+.10*abs(u)*(w>.8)*0,.0075);V,F,C=tabla2(g,U,lambda i,j:cu[i] if j else OR,[0,.05,1.],None,lambda V:np.tile([0,-1.,0],(len(V),1)),1,9);pon('Chaleco',V,F,C,'tela',H,imp=JUSTO);G=[]
    for i in range(5): p=SUP(0,.14+.115*i,.0125);G+=[torno(p,[(.0125,-.004),(.0130,.002),(.0095,.0065),(0,.0075)],base(V3(0,-1,0)),14,cols=[ON,OR,OC,OX_])]
    pon('BotonesC',*une(G),'metal',H,imp=JUSTO)
    # casaca: cuerpo abierto con solapas y galon
    def cu_(u,w,o=0.): q=.70-.34*np.clip((w-.45)/.55,0,1)+.0*w;a=q+(2*pi-2*q)*u;return RAD(a,zc+L*(-.02+1.02*w),.0150+o)
    V,F,C=tabla2(cu_,[0,.018,.030,.970,.982,1.],lambda i,j:OR if i in(0,4) else A2 if i in(1,3) else AZ,[0,1.],None,ex,[1,1,34,1,1],14);C=np.where((np.abs(C-hx(AZ)).sum(1)<.01)[:,None],tono(nrm(V,F),A2,AZ),C);pon('Casaca',V,F,C,'tela',H,imp=JUSTO);G=[]
    for s in(1,-1):
        P=[(.050,1.02),(.128,1.00),(.165,.86),(.140,.80),(.158,.74),(.108,.42),(.078,.60)];ce=(.115,.76);f=lambda dx,dz,o,s=s:SUP(s*(ce[0]+dx),ce[1]+dz,.026+o);K=[(a-ce[0],b-ce[1]) for a,b in P];K2=[];[K2.append((K[i][0]*(1-t)+K[(i+1)%7][0]*t,K[i][1]*(1-t)+K[(i+1)%7][1]*t)) for i in range(7) for t in(0,.34,.67)];G.append(calca_(f,K2,RO,.0,6));G.append((*tub([f(a,b,.001) for a,b in K2+K2[:1]],.0050,7,cap=False),OR))
        for i in range(3): p=f(-.006+.004*i,.10-.12*i,.004);G.append((*bola(p,(.0105,.0065,.0105),7,11),OC))
        # botones y ojales de la casaca
        for i in range(4): p=SUP(s*(.128+.004*i),.34-.10*i,.0185);G+=[(*bola(p,(.0115,.0065,.0115),7,11),OR),(*tub([p+V3(s*.014,.002,0),SUP(s*(.172+.002*i),.34-.10*i,.0175)],.0036,6),OR)]
    # cuello alto por detras
    fc=lambda u,w,o=0.:(lambda q:V3(sin(q)*(.088+.030*w+o),hue('neck01',0)[1]+.006-cos(q)*(.084+.030*w+o),z1-.006+.092*w*(1-.35*max(0,cos(q)))))(.80+(2*pi-1.6)*u)
    for o,c in((.004,AZ),(-.004,RO)): V,F,_,_=m3(lambda u,w:fc(u,w,o),np.linspace(0,1,31),[0,.5,1.],ex);G.append((V,F if o>0 else [q[::-1] for q in F],c))
    G.append((*tub([fc(u,1.) for u in np.linspace(0,1,31)]+[],.0062,7),OR));pon('Solapas',*une(G),'tela',{'spine01':1.} if 0 else H,imp=JUSTO)
    # chorrera de encaje
    G=[]
    for i in range(5):
        w=.030+.0095*i;z=1.02-.095*i;b=SUP(0,min(.99,z),.016);n=11;V=[];
        for k in range(n):
            u=-1+2*k/(n-1);V+=[b+V3(u*w*.45,-.004,.012),b+V3(u*w,-.018-.010*(k%2),-.034-.006*(k%2))]
        V=np.array(V);F=[(2*k,2*k+1,2*k+3,2*k+2) for k in range(n-1)];F=F if nrm(V,F)[:,1].mean()<0 else [q[::-1] for q in F];G+=[(V,F,CR),(V+[0,.003,0],[q[::-1] for q in F],CS),(*tub(V[1::2],.0034,6),'#ffffff')]
    p=SUP(0,1.0,.030)+[0,-.004,.026];G+=[(*bola(p,(.020,.011,.024),9,14),'#2fb4a0'),(*tub([p+V3(sin(q)*.021,-.004,cos(q)*.025) for q in np.linspace(0,2*pi,25)],.0050,7,cap=False),OR),(*bola(p+[-.006,-.010,.009],(.005,.003,.006),5,8),'#d8fff4')];pon('Chorrera',*une(G),'tela',H,imp=JUSTO)
OX_='#fffbe2'
def faldon(col):
    y,zc,L=medidas();H0={'root':.5,'spine05':.5};ex=fuera_((0,y,0));z0=zc+L*.115
    def g(u,w,o=0.):
        a=.62+(2*pi-1.24)*u;fl=1+.045*sin(a*7)*w;r=(.186+.125*w**.9)*fl+o;return V3(sin(a)*r,y-cos(a)*(r*.90+.012),z0-.425*w+.012*sin(a*7)*w)
    H=falda_piernas('fk',g,12,4,k=18,r=.030,gv=7,lado=(1,2,3,4));G=[]
    ed=[0,.016,.028,.46,.468,.532,.54,.972,.984,1.];co=[OR,A2,AZ,OR,None,OR,AZ,A2,OR]
    for o in(.005,-.005):
        for i0,i1 in((0,4),(5,9)):
            V,F,C=tabla2(lambda u,w:g(u,w,o),ed[i0:i1+1],lambda i,j,i0=i0:(OR if j in(1,3) or co[i0+i]==OR else A3 if j==2 else co[i0+i]) if o>0 else (RO if j<3 else R2),[0,.80,.83,.965,1.],None,ex,[1,1,16,1] if i0==0 else [1,16,1,1],4);G.append((V,F if o>0 else [q[::-1] for q in F],C))
    pon('Faldon',*une(G),'tela',H,imp=JUSTO);G=[]
    for s in(1,-1):   # botones en la espalda y bolsillos
        for k in(0,): G.append((*bola(RAD(pi+s*.42,z0+.006,.022),(.0135,.010,.0135),7,12),OC))
    pon('BotonesE',*une(G),'metal',H0,imp=JUSTO);G=[]
    for i in range(5):
        u=.12+.0*i
    # faja roja y cinturon con hebilla
    fj=lambda q,h,o:RAD(q,zc+L*.05+h+.012*sin(q),.024+o);Q=np.linspace(0,2*pi,61);G=[]
    for i in range(5): h=-.034+.017*i;G.append((*tub([fj(q,h+.004*sin(q*3+i),.0) for q in Q],.0125,8,cap=False),[RO,'#e8564a',RO,R2,RO][i]))
    pon('Faja',*une(G),'tela',H0,imp=JUSTO);k=fj(-.95,-.01,.022);G=[(*bola(k,(.030,.022,.028),9,14),RO)];pon('Nudo',*une(G),'tela',H0,imp=JUSTO)
    for j,(dx,l) in enumerate(((-.030,.30),(.018,.24))): cinta_('Faja%d'%j,'fj%d'%j,'root',lambda u,v:k+V3(dx*(.4+v)+(u-.5)*(.056+.020*v),-.014-.020*sin(v*pi)-.004*j,-.012-l*v),[0,.72,.78,.86,.92,1.],[RO,OR,RO,OR,R2],V3(-.3,-1,.1),5,7,gro=.0070,k=9,fl=(6,.040,.0052,(OR,ON)))
    c=fj(0,.0,.014);G=[];R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,-1,0)],1);t=.052;P=[(-t,-.044),(t,-.044),(t,.044),(-t,.044)];G+=[(*tub([c+R@V3(a*(1-.0*k_),b,0) for a,b in P+[P[0]]],.0105,8,cap=False),OR) for k_ in(0,)]+[(*bola(c+R@V3(a,b,.002),(.0125,)*3,7,10),OC) for a,b in P]+[(*tub([c+R@V3(-t,0,.006),c+R@V3(.030,0,.010)],.0070,7),OC)];pon('Hebilla',*une(G),'metal',H0,imp=JUSTO)
    # brujula colgando
    p=RAD(.85,zc+L*.02,.040);W=cadena('bru','root',[p,p-[0,0,.05],p-[0,0,.10],p-[0,0,.16]],r=.03,g=7,k=12,kf=.6,d=.88,c=70);q=p-[0,0,.110];x,z,o=ejesN(V3(.55,-1,.1));R=np.stack([x,z,o],1);G=[(*tub([p,q+[0,0,.034]],.0034,5),ON),torno(q,[(.033,-.010),(.037,0),(.033,.010),(.028,.007)],R,24,cols=[ON,OR,OC,OR])]+disco_(q,R,.028,((1.,CR),),24,.0076)+[(*tub([q+o*.010-(x*.4+z)*.018,q+o*.012,q+o*.010+(x*.4+z)*.018],[.001,.0055,.001],6),RO),(*bola(q+o*.013,(.0040,)*3,5,8),ON)];pon('Brujula',*une(G),'metal',W,imp=JUSTO)
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);d=nor(w-b);By=base(d);Lf=np.linalg.norm(w-b)
        manga_(n,s,[.074,.088,.078,.070,.070],[0,.10,.12,.50,.52,1.],[AZ,OR,AZ,A2,AZ],None,.52,A2,.010,33,.02,.045)
        # puno vuelto con galon, botones y encaje
        o=b+d*Lf*.46;l=Lf*.50;G=tiras_t(o,By,[(.074,0,.084,.004,OR),(.084,.004,.088,.014,OR),(.088,.014,.096,l*.52,RO),(.096,l*.52,.099,l*.62,OR),(.099,l*.62,.060,l*.60,R2)],30)
        for i in range(3): q=2.2+i*.55;G.append((*bola(o+d*l*.32+(By[:,0]*cos(q)+By[:,1]*sin(q))*.093,(.0110,)*3,7,10),OC))
        pon('Puno.'+n,*une(G),'tela',{U[2]:.35,U[3]:.65},imp=JUSTO);G=[];m=36
        for k,(r0,r1,h0,h1,c) in enumerate(((.052,.082,.50,.86,CR),(.050,.068,.52,1.00,'#ffffff'))):
            V=np.array([o+d*l*(h0+(h1-h0)*t+.06*(i%2)*t)+(By[:,0]*cos(2*pi*i/m)+By[:,1]*sin(2*pi*i/m))*(r0+(r1-r0)*t+.006*(i%2)*t) for t in(0,.5,1.) for i in range(m)]);F=[(t*m+j,t*m+(j+1)%m,(t+1)*m+(j+1)%m,(t+1)*m+j) for t in(0,1) for j in range(m)];F=F if (nrm(V,F)*(V-(o+np.outer((V-o)@d,d)))).sum(1).mean()>0 else [q[::-1] for q in F];G+=[(V,F,c),(V-d*.002,[q[::-1] for q in F],CS)]
        pon('Encaje.'+n,*une(G),'tela',{U[3]:.6,'wrist.'+n:.4},imp=JUSTO);pon('Muneca.'+n,*tub([o+d*l*.3,w+d*.01],[.040,.034],14),PB,'piel',{U[3]:.6,'wrist.'+n:.4})
        DE=mano(n,.0172,lambda V,N:tono(N,PA,PB),'piel',(.0330,.0270),h=.0030);G=[]
        k2,k5=DE[1][0],DE[4][0];dd=nor(DE[2][0]-w);kk=nor((k5-k2)-dd*((k5-k2)@dd));nn=nor(np.cross(dd,kk));nn=nn if nn@(DE[2][3]-DE[2][0])<0 else -nn
        for i,(x_,z_,k) in enumerate(((.0,.0,.0085),(.014,.012,.006),(-.016,.010,.0065),(-.008,-.018,.005),(.012,-.016,.0055))): G.append((*bola(w*.45+DE[2][0]*.55+kk*x_+dd*z_+nn*(.0285-10*x_*x_),(k,k,.0022),4,9,base(nn)),MO))
        for k,D in enumerate(DE):   # ventosas en la palma de los dedos
            for j in(0,1,2): p=(D[j]+D[j+1])/2;e_=nor(D[j+1]-D[j]);o_=nor(-nn-e_*(-nn@e_));r=.0172*(1.12 if k==0 else 1)*(.98-.07*j);pon(f'Vent{k+1}{j}.{n}',*une([(*aro(p+o_*r,base(o_),r*.42,r*.20,9,5),VB),(*bola(p+o_*r*.98,(r*.34,r*.34,r*.15),4,8,base(o_)),VA)]),'piel',f'finger{k+1}-{j+1}.{n}',imp=JUSTO)
        pon('MotasM.'+n,*une(G),'piel','wrist.'+n,imp=JUSTO);pon('Anillo.'+n,*une([(*aro((DE[3][0]+DE[3][1])/2,base(DE[3][1]-DE[3][0]),.0185,.0045,16,6),OR),(*bola((DE[3][0]+DE[3][1])/2+nn*.020,(.0085,)*3,7,10),'#2fb4a0' if s>0 else RO)]),'metal',f'finger4-1.{n}',imp=JUSTO)
        # charretera
        c=a+V3(s*.004,-.002,.066);R=rot(0,s*24,0);G=[torno(c,[(.066,-.010),(.070,.002),(.058,.012),(.030,.018),(0,.020)],R,26,cols=[ON,OR,OC,OR,OC])];G.append((*aro(c+R[:,2]*.000,R,.068,.0072,30,7),OC))
        for i in range(26): q=2*pi*i/26;e=R[:,0]*cos(q)+R[:,1]*sin(q);p=c+e*.068;(G.append((*tub([p,p+e*.012-V3(0,0,.022),p+e*.013-V3(0,0,.048)],[.0068,.0074,.0060],6),[OR,OC,ON][i%3])) if e[0]*s>-.55 else None)
        pon('Charretera.'+n,*une(G),'metal',{'shoulder01.'+n:.55,'upperarm01.'+n:.45},imp=JUSTO)
def brazos_mas(col):
    y,zc,L=medidas();z1=zc+L;HP=('spine02',);D=[(1,.66,V3(.24,.16,.05),V3(.40,.13,.22),V3(.46,.09,.40),0),(-1,.66,V3(-.24,.16,.05),V3(-.40,.13,.20),V3(-.47,.09,.36),1),(1,.34,V3(.22,.17,-.10),V3(.38,.12,-.10),V3(.47,.06,.04),2),(-1,.34,V3(-.22,.17,-.10),V3(-.39,.12,-.12),V3(-.47,.06,.0),3)]
    pon('RaizB',*une([(*bola(V3(0,y+.120,zc+L*.52),(.085,.040,.105),10,18),PA)]),'piel',{'spine02':1.})
    for i,(s,t,p1,p2,p3,k) in enumerate(D):
        a=V3(s*.030,y+.095,zc+L*t);P=[a,a+p1*.55+[0,.03,0],a+p1+[0,-.0,0],a+p2,a+p3];tip=P[-1];u=nor(P[-1]-P[-2]);c=tip+V3(-s*.030,-.006,.020);q0=.3;rz=[c+V3(s*cos(q),-.012*q,sin(q))*(.033-.0025*q) for q in np.linspace(-.4,4.6,8)]
        W=cadena('br%d'%k,'spine02',P,r=.04,g=.5,k=26,kf=.85,d=.86,c=0);G=tent(P+rz,.040,.0085,s,38,10,(0,-.7,-.7),True,None,.9);pon('BrazoX%d'%k,*une(G),'piel',W,imp=JUSTO);g=c+V3(0,-.018,0)
        if k<2: z=nor(V3(s*.30,-.18,1));n_=nor(V3(-s*.25,-1,-.12));n_=nor(n_-z*(n_@z));R=np.stack([np.cross(n_,z),n_,z],1);pon('Raqueta%d'%k,*une(raqueta(g,R,[RO,'#2fb4a0'][k],[OR,OC][k],[CU,A2][k],1.12)),'coraza',W,imp=JUSTO)
        elif k==2:   # catalejo
            z=nor(V3(.55,-.75,.42));R=base(z);G=[(*aro(g+z*h,R,r,.0050,20,6),OR) for h,r in((-.085,.026),(-.010,.0265),(.060,.0225),(.120,.0290))]+tiras_t(g,R,[(.025,-.085,.025,-.012,CU),(.0215,-.012,.0215,.060,OR),(.018,.060,.018,.112,CU),(.018,.112,.028,.122,OR)],22)+disco_(g+z*.120,R,.027,((1.,'#bfeaff'),(.5,'#ffffff')),20,.002);pon('Catalejo',*une(G),'metal',W,imp=JUSTO)
        else:   # su barco, en una botella
            z=nor(V3(-1,-.22,.10));o=nor(V3(-.2,-1,.05)-z*(V3(-.2,-1,.05)@z));up=np.cross(z,o);up=up if up[2]>0 else -up;c=g+V3(-.02,-.02,.050);X=lambda a_,b_,h_=0.:c+z*a_+up*b_+o*h_;G=[(*tub([X(-.085,0),X(-.070,0)],[.0135,.0145],10),MB)]+[(*aro(X(a_,0),base(z),r,.0042,22,6),VI) for a_,r in((-.066,.0165),(-.045,.0165),(-.016,.046),(.085,.046),(.104,.030))]+[(*tub([X(-.045,.016,0)]+[X(a_,.046*cos(q),.046*sin(q)) for a_ in(-.016,.085)]+[X(.104,.030*cos(q),.030*sin(q))],.0030,5),VI) for q in(0.,2.2,-2.2)]+[(*bola(X(.034,-.026),(.030,.030,.012),7,14,np.stack([o,z,up],1)),'#2f7ac0')]
            V=np.array([X(.004,-.006,.010),X(.004,-.006,-.010),X(.066,-.006,-.010),X(.066,-.006,.010),X(.014,-.024,.0),X(.056,-.024,0),X(.076,.002,0),X(-.002,.0,0)]);F=[(0,4,5,3),(1,2,5,4),(0,3,2,1),(3,5,6),(5,2,6),(0,7,4),(7,1,4)];ce=V.mean(0);F=[f if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(V[list(f)].mean(0)-ce)>0 else f[::-1] for f in F];G.append((V,F,MB))
            for a_,h in((.020,.036),(.044,.030)): G+=[(*tub([X(a_,-.006),X(a_,h)],.0018,5),CU)]+lamina([(-.012,-.6*h),(.012,-.6*h),(.009,.42*h),(-.009,.42*h)],X(a_-.004,h*.55),np.stack([o,up,z],1),.0014,CR,RO,.0014)
            pon('Botella',*une(G),'coraza',W,imp=JUSTO)
def piernas(col):
    y,zc,L=medidas();pantalon(pal(CS,CS,CR,CR,CR),[.096,.094,.084,.072],.98,lambda V,N,C:tono(N,'#c8a878','#f0d8ac'),'tela',.006,46,.070,n='Calzon')
    for s,n in LA:
        h,k,t,U=ejesp(n);d=nor(t-k);l=np.linalg.norm(t-k);B=base(-d);G=[(*aro(k+(k-h)*-.02,base(d),.0760,.0110,28,7),OR if s>0 else CU2)]
        if s>0:
            # media a rayas y zapato de hebilla
            nn=10;G+=tiras_t(k+d*.004,base(d),[(np.interp(i/nn,[0,.35,1.],[.064,.062,.044]),l*.97*i/nn,np.interp((i+1)/nn,[0,.35,1.],[.064,.062,.044]),l*.97*(i+1)/nn,[RO,CR][i%2]) for i in range(nn)],26);pon('Media.'+n,*une(G),'tela',cerca([U[1],U[2],U[3]],.03),imp=JUSTO)
            bota(n,s,pal(NE,CU2,CU,'#7c4a34','#a86c4c'),.0,(.058,.054),(.060,.112,.050),1.05,(NE,ON),'cuero',.0);f=hue('foot.'+n,0);c=V3(f[0]+s*.002,f[1]-.075,.098);R=rot(-30,0,0);G=[(*tub([c+R@V3(a,b,.004) for a,b in((-.034,-.024),(.034,-.024),(.034,.024),(-.034,.024),(-.034,-.024))],.0080,7,cap=False),OR),(*tub([c+R@V3(-.034,0,.006),c+R@V3(.020,0,.008)],.0050,6),OC)];G+=lamina([(-.050,-.018),(.050,-.018),(.060,.055),(.034,.090),(-.034,.090),(-.060,.055)],c+R@V3(0,.012,-.004),R,.005,CU,ON,.004);pon('Hebilla.'+n,*une(G),'metal','foot.'+n,imp=JUSTO)
        else:
            # pata de palo torneada
            R=base(V3(0,0,-1));c=k+d*.010;z=c[2];e=V3(t[0],t[1]-.010,0);dr=nor(e-c);R=base(dr);H=np.linalg.norm(e-c);G+=tiras_t(c,R,[(.070,-.030,.074,.0,CU),(.074,0,.066,.050,CU),(.066,.050,.060,.062,OR),(.058,.062,.046,.085,MA),(.046,.085,.034,.130,MC),(.034,.130,.044,.150,MA),(.044,.150,.044,.165,MB),(.044,.165,.032,.185,MA),(.032,.185,.026,H-.040,MA),(.034,H-.044,.034,H-.026,OR),(.034,H-.026,.036,H-.002,CU2),(.036,H-.002,.002,H,NE)],26);G+=[(*tub([c+dr*a_+(R[:,0]*cos(q)+R[:,1]*sin(q))*np.interp(a_,[.185,H-.04],[.0325,.0268]) for a_ in np.linspace(.200,H-.055,6)],.0016,4),MB) for q in(.4,2.,3.3,4.9)]
            for q in np.linspace(0,2*pi,9)[:-1]: G.append((*bola(c+dr*.030+(R[:,0]*cos(q)+R[:,1]*sin(q))*.070,(.0070,)*3,6,9),OC))
            pon('Palo.'+n,*une(G),'cuero',{U[2]:.4,U[3]:.6},imp=JUSTO)
PARTES=[cara,tricornio,torso,faldon,brazos,brazos_mas,piernas]
