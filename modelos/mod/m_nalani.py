from kit import *
import lib
# Nalani, desde cero: bailarina de hula y surfista de la laguna. Melena ondulada aclarada por el sol, corona haku y gran hibisco, lei de plumerias y de maile,
# falda de hojas de ti sobre pareo turquesa, tabla de surf pintada a la espalda con el ukelele atado encima.
KC=1.24
BASE=dict(g='f',piel='#c8844e',piel2='#94572f',mus=.50,peso=.42,pier=.22,hom=-.05,cint=.40,H=.284,mano=.45,carisma=dict(cab=KC,baja=.006,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.12,pierna=1.,pie=1.1))
TOPE=80000
TRIS=dict(cenidoCuello=1000,Torso=2200,Pecho=1100,Brazo=1100,Mano=1300,Pie=2000,PiernaB=1300,Pelvis=700,Ukelele=1200)
PA,PB='#ac6838','#d8935a';P0,P1,P2_,P3='#38201c','#432620','#4e2e26','#c8783c'
TU,T2,T3='#1fb8b4','#0f7a86','#7ff0e0';CO,C2,C3='#ff5f5a','#c8323e','#ff9c86';VE,V2,V3_,V4='#3fae4a','#1f7440','#86d44c','#c4ec6c';BL,B2='#fffaf0','#e8dccc';AM,A2='#ffd23a','#f09a2a';RS,R2='#ff5c9c','#b01c5c';MA,M2,M3='#b8703a','#74401f','#e0a45e';LA=((1,'L'),(-1,'R'))
def tl(t): return sin(pi*(.03+.94*t))
# ------------------------------------------------ flores y hojas
def marco(N,ref=(0,0,1)): N=nor(np.asarray(N,float));ref=(0,1,0) if abs(N@nor(np.array(ref,float)))>.95 else ref;x=nor(np.cross(ref,N));return x,np.cross(N,x),N
def petalos(p,N,r,c,cc,giro=0,n=5,w=.42,col=3,copa=.30,vira=.13,onda=0.,corte=.36,dos=False,pt=None):
    """n petalos con el centro de otro color; vira: cada petalo monta sobre el siguiente"""
    x,y,N=marco(N);G=[];p=np.asarray(p,float);T=[.02,corte-.01,corte+.01,.72,.90,1.];U=np.linspace(-1,1,col)
    for i in range(n):
        q=2*pi*i/n+giro;d=x*cos(q)+y*sin(q);s=np.cross(N,d);V=np.array([p+d*r*(t-.05*u*u*(t>.8))+s*u*r*w*sin(pi*(.10+.76*t))**.75+N*r*(copa*sin(pi*t*.62)+vira*u*t+onda*sin(u*5+i)*t) for t in T for u in U]);F=[(a*col+b,a*col+b+1,(a+1)*col+b+1,(a+1)*col+b) for a in range(5) for b in range(col-1)]
        if (nrm(V,F)@N).mean()<0: F=[f[::-1] for f in F]
        C=np.repeat(np.array([hx(cc),hx(cc),hx(c),hx(c),hx(pt or c),hx(pt or c)]),col,0);G.append((V,F,C))
        if dos: G.append((V-N*.0015,[f[::-1] for f in F],C*.8))
    return G
def plum(p,N,r,k=0,g=0.): c,cc=((BL,AM),(RS,AM),(BL,'#ffb03a'),(CO,AM),(AM,A2),('#ffd0dc',RS))[k%6];return petalos(p,N,r,c,cc,g)
def hibis(p,N,r,c,cc,g=0.,pt=None,dos=False):
    x,y,N=marco(N);p=np.asarray(p,float);G=petalos(p,N,r,c,cc,g,5,.60,4,.34,.10,.05,.34,dos,pt);e=p+N*r*.86+y*r*.20;G.append((*tub([p,p+N*r*.45+y*r*.05,e],[r*.070,r*.050,r*.040],5),'#ffe08a'))
    for j in range(5): G.append((*bola(e-(e-p)*(.07*j)+(x*cos(j*2.4)+y*sin(j*2.4))*r*.085,(r*.062,)*3,4,6),AM))
    return G
def hj(p,d,N,l,w,c,c2=None,curva=.0,dos=False,m=6,pt=None):
    """hoja doblada por el nervio: media clara y media oscura"""
    d=nor(np.asarray(d,float));N=np.asarray(N,float);N=nor(N-d*(N@d));s=np.cross(N,d);T=np.linspace(0,1,m);G=[];p=np.asarray(p,float)
    for sg,co in((1,c),(-1,c2 or '#%02x%02x%02x'%tuple((hx(c)*205).astype(int)))):
        V=np.array([p+d*l*t-N*curva*l*t*t+(s*sg*w*sin(pi*(.06+.94*t)**.85)**.9*(t<1)+N*w*.30*sin(pi*t))*e+0 for t in T for e in(0.,1.)]);F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(m-1)]
        if (nrm(V,F)@N).mean()<0: F=[f[::-1] for f in F]
        C=np.tile(hx(co),(len(V),1))
        if pt: C[-4:]=hx(pt)
        G.append((V,F,C))
        if dos: G.append((V-N*.001,[f[::-1] for f in F],C*.78))
    return G
def ramillete(p,R,rr,n,l,w,abre,cs,G,dos=True,gi=0.,curva=.10):
    """corona de hojas alrededor de un aro: R[:,2] es el eje"""
    for i in range(n): q=2*pi*(i+gi)/n;o=R[:,0]*cos(q)+R[:,1]*sin(q);G+=hj(p+o*rr,o*abs(abre)+R[:,2]*(1 if abre>0 else -1),o,l*(1 if i%2 else .86),w,cs[i%len(cs)],None,curva*(1 if abre>0 else -.6),dos,5)
# ------------------------------------------------ cabeza
def cara(col):
    TA=lib.TA;cabk(KC);n0=len(TA.OB);CA=TA.CA_;v0=CA.WX;CA.WX=[.074,.142,.214,.282,.332,.360,.370,.370,.366,.350,.304,.216,.115,0];TA.cabeza(mand=.98,menton=.98,nariz=.86,narizx=1.22,labio=1.15,moflete=1.05,pomulo=.45,na=64,nu=60);CA.WX=v0;c0,k=CFG['cab'];c0=c0-[0,0,CFG['off']]
    for o in TA.OB[n0:]: o['V']=(o['V']-c0)*k+c0;o['fj']=True
    q=TA.OB[n0];q['uv'][q['V'][:,1]>TA.O[1]+.05,1]=.997
    TA.caraw(ojo=('#4a200c','#a05a22','#ffd08a'),ew=TA.EW*1.0,eh=TA.EH*1.02,ceja='#2e1714',cg=.0175,ct=.030,ca=.034,cy=.536,cl=.215,labio='#cc4a55',labio2='#ee8280',parpado='#3ac0b8',rubor=.34,rub='#ff7050',bs='sonrisa',bw=.120,by=.148,pest=1.15,pecas=4,linea='#7a3a22',pliegue='#8a4a2a',nariz='#8a4426',tinta='#24120f')
S=lambda a,u,f:E(*lib.TA.sobre(a,u,f))
def SH(a,u,f): return S(a,u,f)+V3(0,0,.050*np.clip((u-.64)/.34,0,1)**1.15)*KC/1.24
def raiz(a): return np.interp(abs((a+180)%360-180),[0,40,62,80,100,130,180],[.835,.79,.66,.50,.34,.20,.12])
def pelo(col):
    A=np.linspace(-180,180,49);m=9;V=[];F=[]
    for i in range(m):
        t=i/(m-1)
        for a in A: u0=raiz(a);V.append(SH(a,1-(1-u0)*t**.8,.06*(1-t**5)+.012))
    k=len(A);F=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(m-1) for j in range(k-1)];V=np.array(V);ce=E(0,.01,.15);F=F if ((nrm(V,F)*(V-ce)).sum(1)).mean()>0 else [q[::-1] for q in F];pon('Craneo',V,F,P0,'pelo','head',imp=JUSTO)
    r=rs(5);CS=[P1,P2_,P0,P1];PT=[P3,'#a85c30','#e09a54'];G=[];PR=14   # raya a su izquierda
    # capa que sale de la raya y tapa la cabeza hasta la corona
    for sg,ang in((-1,(4,-10,-26,-42,-58,-76,-96,-118,-142,-166)),(1,(24,34,46,60,76,96,118,142,168))):
        for i,a in enumerate(ang):
            b=abs(a-PR);y0=.012+.030*min(1,b/90);p0=SH(PR,.985,-.05)+V3(sg*.006,.004+.0009*b,0);u1=max(raiz(a)-.03,.10);G.append(mecha([p0,SH(PR+(a-PR)*.6,.945,.045),SH(a*.98,.855,.150),S(a,(.86+u1)/2,.200),S(a,u1,.170)],.044,nor(S(a,.86,.2)-ce),CS[i%4],CS[(i+1)%4],g=.42,cor=.6,n=(5,3)))
    pon('Casco',*une(G),'pelo','head',imp=JUSTO)
    # flequillo a los lados de la cara
    G=[]
    for a0,a1,u1,w,l in((8,-30,.60,.026,0),(4,-46,.44,.028,1),(0,-58,.28,.028,0),(20,42,.56,.024,1),(24,54,.40,.027,0),(28,64,.24,.027,1)): s=np.sign(a1);G.append(mecha([SH(a0,.955,.06),SH(a0+(a1-a0)*.45,.89,.170),S(a0+(a1-a0)*.85,.76,.225),S(a1,(.76+u1)/2,.200),S(a1*1.10,u1,.185),S(a1*1.02,u1-.10,.215)],w,nor(S(a1*.7,.75,.2)-ce),CS[l],PT[l],g=.45,cor=.74,n=(7,3)))
    pon('Flequillo',*une(G),'pelo','head',imp=JUSTO)
    # melena larga en ondas: tres capas, con fisica por zonas
    def baj(a,l,ab,am,fa,fr=0.,mo=0.):
        q=S(a,.60,.165);o=nor((q-ce)*[1,1,0]);lat=np.cross((0,0,1),o);L=[S(a,.88,.12),S(a,.74,.185),q]
        for j in range(1,10): t=j/9;L.append(q+o*(ab*sin(pi*min(1,t*.70+.1))+mo*sin(t*11.+fa)*(.3+.7*t))+lat*am*cos(t*11.+fa)*(.3+.7*t)+V3(0,fr*t,-l*t))
        return np.array(L),o
    def onda(P,w,o,c,c2,pt,cor,g=.40,m=8):
        """mechon ancho que se estrecha solo al final, con la punta aclarada en dos pasos"""
        Q=spl(P,120);T,I=tr([0,cor,cor+.13,1.],[13,2,4],.004);T=np.array(T);X_=np.stack([np.interp(T,np.linspace(0,1,120),Q[:,k]) for k in range(3)],1);V,F=tub(X_,[w*(.55+.45*sin(pi*min(.5,t*1.4)))*(1+.13*sin(t*22))*(1-max(0,t-.55)/.45)**.60+.0006 for t in T],m,up=tuple(o),forma=lambda q:(1,g));return V,F,np.repeat(np.array([hx(c),hx(c2),hx(pt)])[I],m,0)
    def zona(nom,LI,H0,l,ab,fr):
        H=cadena('me'+nom,'head',spl(baj(H0,l,ab,0,0,fr)[0][2:],6),r=.034,g=11,k=3.5,kf=.35,d=.90);G=[]
        for i,(a,kl,w,ex,luz) in enumerate(LI): P,o=baj(a,l*kl,ab+ex,.013,a*.020+ex*20,fr,.016);G.append(onda(P,w,o,'#6c3e24' if luz else CS[(i+(nom in 'BD'))%4],'#8a4c28',PT[i%3],.60+.05*((i*2)%4)-.12*luz))
        pon('Melena.'+nom,*une(G),'pelo',H,imp=JUSTO)
    A_=[(70,.76,.030,.000,0),(80,.96,.040,.010,0),(92,.90,.044,.018,0),(103,.98,.046,.004,0),(86,.72,.026,.032,1)];zona('A',A_,82,.42,.026,-.060);zona('B',[(-a,k,w,e,l) for a,k,w,e,l in A_],-82,.42,.026,-.060)
    C_=[(114,1.0,.056,.012,0),(130,.92,.058,.018,0),(146,1.0,.058,.010,0),(160,.94,.056,.016,0),(122,.74,.034,.040,1),(150,.78,.036,.038,0)];zona('C',C_,137,.45,.026,.010);zona('D',[(-a,k,w,e,l) for a,k,w,e,l in C_],-137,.45,.026,.010);zona('E',[(174,1.02,.058,.012,0),(-172,.94,.056,.018,0),(180,.78,.040,.040,1)],180,.45,.026,.010)
    # corona haku: helecho, plumerias e hibiscos
    G=[];U=lambda a:.815-.09*(1-cos(radians(a)))*.5;AA=np.linspace(-180,180,37);G.append((*tub([SH(a,U(a),.215) for a in AA],.0085,6,cap=False),V2));no=lambda q:nor((q-E(0,.02,.150))*[1,1,.30]);n=20
    for i in range(n):
        a=-180+360*(i+.5)/n;q=SH(a,U(a),.240);N=no(q);t=nor(np.cross((0,0,1),N));up=np.cross(N,t)
        for k,(x_,y_,l) in enumerate(((.55,.95,.058),(-.6,.9,.054),(.8,-.75,.046),(-.8,-.8,.046))): G+=hj(q-N*.010,t*x_+up*y_,N,l,.0125,[VE,V3_,V2,V3_][(i+k)%4],curva=-.10,m=5)
        if i%4==1: G+=hibis(q+N*.004,N,.037,[CO,RS,CO,A2,RS][i//4],[C2,R2,C2,C2,R2][i//4],i)
        else: G+=plum(q+N*.004,N,.0285,[0,0,1,3,0,2,4][i%7],i*.7)
    pon('Haku',*une(G),'tela','head',imp=JUSTO)
    q=S(-66,.60,.265);N=nor(V3(-.86,-.62,.12));G=hibis(q,N,.072,'#ff6aa6',R2,.5,'#ffa0c8',True);x,y,_=marco(N)
    for a,b,l,c in((.9,.5,.098,VE),(.2,1.,.090,V3_),(-.9,.4,.098,V2),(-.6,-.8,.090,VE),(.6,-.9,.084,V3_)): G+=hj(q-N*.008,x*a+y*b,N,l,.024,c,curva=.10,dos=True)
    pon('Hibisco',*une(G),'tela','head',imp=JUSTO)
    # pendientes: concha y flor
    for s,n_ in LA: p=S(s*92,.255,.030)+V3(s*.004,-.010,-.004);G=[(*bola(p,(.0065,)*3,6,9),AM)]+lamina([(sin(a)*.0165*(1 if i%2 else .88),-.020-cos(a)*.0175) for i,a in enumerate(np.linspace(-2.6,2.6,11))]+[(0,-.002)],p,FRONTAL,.0030,BL)+[(*tub([p-V3(0,.0045,.003),p+V3(x_,-.0045,-.034)],.0014,4),C3) for x_ in(-.008,0,.008)];pon('Pendiente.'+n_,*une(G),'coraza','head',imp=JUSTO)
# ------------------------------------------------ tronco
esc=lambda x:.80+.17*np.clip(np.abs(x)/.100,0,1.2)**2.0
sis=lambda t:np.interp(t,[.52,.66,.82,1.02],[.185,.150,.124,.116])
def torso(col):
    y,zc,L=medidas();z1=zc+L;v=Vol((-.27,y-.22,zc-.14),(.27,y+.18,z1+.12),.0046)
    for h,a,b,d,g in((1.0,.108,.066,.006,.058),(.80,.118,.080,.004,.085),(.44,.098,.076,.004,.090),(.24,.104,.084,.002,.080),(.04,.132,.102,.004,.085)): v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.06)
    v.mas(v.ell((0,y-.052,zc+L*.71),(.098,.046,.060)),.045)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.04,y+.004,z1+.004),a+[-s*.034,0,.002]],[.042,.034]),.040)
    global SUP;SUP=superf(v,y,zc,L);V,F=v.malla();N=nrm(V,F);t=(V[:,2]-zc)/L;ax=np.abs(V[:,0]);piel=(t>esc(ax))&(ax<.100)|(ax>sis(t))|(t>1.10);C=tono(N,T2,TU);C[piel]=tono(N,PA,PB)[piel];H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05);V=V+N*(.007*~piel)[:,None];lados(V,F,piel,'Pecho','Torso',C,'piel','tela',H,PB,TU);cuello(.0430,.0375,PA,PB,nuez=0,musc=.62,trap=.062)
    G=[];ex=lambda V:np.tile([0,-1.,0],(len(V),1))
    for at in(False,True):   # ribetes de escote y sisas
        G.append((*tub([SUP(x,esc(x),.0085,at) for x in np.linspace(-.107,.107,25)],.0062,7),BL))
        for s in(1,-1): G.append((*tub([SUP(s*sis(t_),t_,.0065,at) for t_ in np.linspace(.60,1.03,14)],.0062,7),BL))
    # olas blancas y coral pintadas en el bajo
    def ola(z0,am,h,c,o,n=9):
        W=[0,.5,1.];U=np.linspace(0,1,n*6+1)
        def f(u,w):
            q=2*pi*u;x_=(u*n)%1;cr=h*(.25+.75*sin(pi*x_)**1.6)*w;px,py=sin(q),-cos(q);z=zc+L*z0+cr
            for rr in np.linspace(.20,.05,76):
                p=np.array([[px*rr,y+py*rr,z]])
                if v.muestra(p)[0][0]<.001: break
            return V3(px*(rr+o),y+py*(rr+o),z)
        V,F,_,_=m3(f,U,W,lambda V:(V-[0,y,0])*[1,1,0]);G.append((V,F,hx(c)))
    ola(.13,1,.105,BL,.0110);ola(.13,1,.070,CO,.0135);ola(.12,1,.038,T2,.0160)
    # plumerias estampadas
    for i,(x,t_,k) in enumerate(((-.070,.60,.020),(.066,.56,.021),(-.010,.42,.018),(-.066,.38,.017),(.058,.36,.016),(.012,.66,.018),(-.098,.72,.017),(.104,.71,.017))):
        for j in range(5):
            a=2*pi*j/5+i;P=[(0,0)]+[(k*(cos(a)*e+sin(a)*g_),k*(sin(a)*e-cos(a)*g_)) for e,g_ in((.45,.26),(.85,.34),(1.05,0),(.85,-.34),(.45,-.26))];Q=np.array([SUP(x+p,t_+q/L,.0088) for p,q in P]);f_=[(0,m,m+1) for m in range(1,5)];f_=f_ if nrm(Q,f_)[:,1].mean()<0 else [q[::-1] for q in f_];G.append((Q,f_,hx([BL,T3][i%2])))
        G.append((*bola(SUP(x,t_,.0088),(.0042,.0016,.0042),4,8),AM))
    pon('Ribetes',*une(G),'tela',H,imp=JUSTO)
    # lei de plumerias alrededor del cuello
    G=[];fr_=[SUP(t_*.104,1.06-.44*(1-abs(t_)**2.1),.020) for t_ in np.linspace(-1,1,15)];LZ=spl(fr_+[V3(.098,y+.030,z1+.048),V3(.052,y+.082,z1+.040),V3(0,y+.092,z1+.034),V3(-.052,y+.082,z1+.040),V3(-.098,y+.030,z1+.048),fr_[0]],160);s0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(LZ,axis=0),axis=1))];G.append((*tub(LZ[::4],.0125,6,cap=False),V2));n=34;ce=V3(0,y+.02,zc+L*.88)
    for i in range(n):
        k=int(np.searchsorted(s0,(i+.5)/n*s0[-1]));p=LZ[min(k,159)];T=nor(LZ[min(k+1,159)]-LZ[max(k-1,0)]);N=p-ce;N[2]*=.35;N=nor(N-T*(N@T)+V3(0,-.10,.12));b=np.cross(T,N);G+=plum(p+N*.012+b*.006*(1 if i%2 else -1),N+b*.25*(1 if i%2 else -1),.0320,[0,1,0,3][i%4],i*1.1)
    pon('Lei',*une(G),'tela',{'spine01':.75,'spine02':.25},imp=JUSTO)
    # lei de maile: dos tiras abiertas de hojas hasta la cintura
    G=[]
    for s in(1,-1):
        LZ=spl([V3(s*.092,y+.040,z1+.040),V3(s*.112,y-.022,z1+.034),SUP(s*.116,.92,.014),SUP(s*.106,.68,.015),SUP(s*.088,.44,.014),SUP(s*.080,.22,.018)],40);G.append((*tub(LZ[::3],.0042,5),V2))
        for i in range(17):
            p=LZ[2+int(i*2.2)];T=nor(LZ[min(39,3+int(i*2.2))]-LZ[1+int(i*2.2)]);N=nor(p-V3(0,y+.02,p[2]));b=np.cross(T,N)
            for sg in(1,-1): G+=hj(p,T*.75+b*sg*.8+N*.25,N,.046,.0105,[VE,V3_,V2][(i+(sg>0))%3],m=5)
    pon('Maile',*une(G),'tela',cerca(TR,.05),imp=JUSTO)
def adorno(nom,p,d,rr,l,w,H,fl,ab=.55,n=11,fr=(0,-1,0)):
    """pulsera de hojas con aro trenzado y flor"""
    R=base(d);G=[(*aro(p,R,rr,.0075,18,6),V2)];ramillete(p,R,rr,n,l,w,ab,[VE,V3_,V2],G);ramillete(p,R,rr,n,l*.9,w,-ab,[V3_,VE,V4],G,gi=.5);o=np.asarray(fr,float);o=nor(o-R[:,2]*(o@R[:,2]))
    for j,(k,c) in enumerate(fl): q=o*cos(k)+np.cross(R[:,2],o)*sin(k);G+=hibis(p+q*(rr+.006),q,.030,c,C2 if c!=AM else CO,j) if j==0 else plum(p+q*(rr+.006),q,.0215,0,j)
    pon(nom,*une(G),'tela',H,imp=JUSTO)
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);v,P=miembro('Brazo.'+n,[a+[-s*.034,.002,.006],a+[-s*.004,0,.002],a+(b-a)*.35,a+(b-a)*.7,b,b+(w-b)*.3,b+(w-b)*.7,w],[.0400,.0450,.0410,.0355,.0325,.0345,.0275,.0245],lambda V,N,t:tono(N,PA,PB),'piel',U,.05,h=.0040);d=nor(b-a);e=nor(w-b)
        adorno('HojasB.'+n,a+(b-a)*.46,d,.0405,.050,.0115,{U[0]:.5,U[1]:.5},[(.4*s,CO if s>0 else AM),(1.4*s,0),(-.7*s,0)],n=10,fr=(s*.8,-.6,0));adorno('HojasM.'+n,b+(w-b)*.86,e,.0290,.040,.0100,{U[3]:.8,'wrist.'+n:.2},[(.2,RS if s>0 else CO),(1.6,0)],n=9,fr=(s*.6,-.8,.1))
        G=[(*aro(b+(w-b)*t,base(e),r_,.0050,18,6),c) for t,r_,c in((.60,.0315,BL),(.655,.0308,TU),(.71,.0300,CO))]
        if s>0:   # olas tatuadas
            R=base(e)
            for t0,am in((.20,.022),(.30,.022)):
                q_=np.linspace(0,2*pi,41);G.append(pega(v,[b+(w-b)*(t0+am*2*abs(((x*7/(2*pi))%1)-.5)*2)+(R[:,0]*cos(x)+R[:,1]*sin(x))*.036 for x in q_],.0034,'#5a2f22',57,.0018,0))
        pon('Pulseras.'+n,*une(G),'coraza',{U[2]:.5,U[3]:.5},imp=JUSTO);DE=mano(n,.0112,lambda V,N:tono(N,PA,PB),'piel',(.0245,.0190),h=.0028)
        for k,D in enumerate(DE): e_=nor(D[3]-D[2]);up=nor(np.cross(np.cross(e_,(0,0,1)),e_)+1e-6);pon(f'Una{k+1}.{n}',*bola(D[3]+e_*.0035+up*.0068,(.0052,.0030,.0072),5,8,base(e_,tuple(up))),CO,'coraza',f'finger{k+1}-3.{n}',imp=JUSTO)
# ------------------------------------------------ falda
def cintura(col):
    y,zc,L=medidas();rx,ry=.137,.114;z=zc+L*.115;ex=lambda V:(V-[0,y,0])*[1,1,0];ce=V3(0,y,0)
    pantalon(pal(T2,T2,T2,T2,T2),[.076,.074,.068],.42,lambda V,N,C:tono(N,'#0c5a68',T2),'tela',0.,46,.046,n='Pelvis')
    def g(u,v,o=0.,l=1.): q=2*pi*u;r=.055*min(1,v*3.2)**.7+.085*v;return V3(sin(q)*(rx+o+r*1.02),y-cos(q)*(ry+o+r*.95),z-.006-.430*l*v)
    # pareo turquesa con greca de olas en el bajo
    H=('cads',[cadena(f'fn{i}_','upperleg01.L' if i in(1,2,3) else 'upperleg01.R' if i in(7,8,9) else 'pelvis',[g(i/10,v) for v in np.linspace(0,1,4)],r=.024,g=6,k=20,kf=.5,d=.84,c=0)[1] for i in range(10)]);pl=lambda u,v:g(u,v,-.012+.007*v*sin(2*pi*u*14),.93);W,iw=tr([0,.70,.75,.84,.89,1.],[4,1,1,1,1]);V,F,p_,q_=m3(pl,np.linspace(0,1,85),W,ex);G=[(V,F,np.array([hx(c) for c in(TU,BL,CO,BL,TU)])[np.array(iw)[q_]])];V,F,_,_=m3(pl,np.linspace(0,1,43),np.linspace(0,1,5),ex,-.005);G.append((V,F,hx('#0c5a68')))
    pon('Pareo',*une(G),'tela',H,imp=JUSTO);G=[];r=rs(4)
    # hojas de ti en dos capas, largas y brillantes, con el nervio marcado
    for cp,(n,l0,o,cs) in enumerate(((38,.98,.004,(V2,'#2c8e44',VE)),(34,.80,.016,(VE,V3_,'#5cc24a',V4)))):
        for i in range(n):
            u0=(i+.5*cp)/n;l=l0*r.uniform(.84,1.10);tw=r.uniform(-.010,.010);T=[0,.12,.32,.54,.74,.90,1.];c=cs[i%len(cs)];wd=.0150*r.uniform(.9,1.15)
            for sg in(1,-1):
                V=[]
                for t in T:
                    w=wd*(sin(pi*(.16+.84*t))**.75 if t<1 else 0);m_=g(u0+tw*t,t*l,o+.006*sin(3*t+i));b_=g(u0+tw*t+sg*w,t*l,o-.005+.006*sin(3*t+i));V+=[m_,b_]
                V=np.array(V);F=[(2*k,2*k+1,2*k+3,2*k+2) for k in range(6)];F=F if (nrm(V,F)*ex(V)).sum(1).mean()>0 else [q[::-1] for q in F];C=np.tile(hx(c)*(1 if sg>0 else .80),(14,1));C[-4:]=hx(V4 if cp else V3_)*(1 if sg>0 else .85);G.append((V,F,C));G.append((V-nor(ex(V)+1e-9)*.0015,[q[::-1] for q in F],C*.62))
    pon('HojasTi',*une(G),'tela',H,imp=JUSTO)
    # cinturon: cuerda trenzada, conchas y flores
    G=[];HC={'root':.5,'spine05':.5};pe=lambda a,o=0.:V3(sin(a)*(rx+.008+o),y-cos(a)*(ry+.010+o),z+.004)
    for j in(0,1): G.append((*tub([pe(a,.005*cos(a*15+j*pi))+V3(0,0,.007*sin(a*15+j*pi)) for a in np.linspace(0,2*pi,91)],.0088,6,cap=False),[BL,M3][j]))
    for i,a in enumerate(np.linspace(-1.75,1.75,12)[:-1]):
        p=pe(a,.014);N=nor((p-ce)*[1,1,0]+V3(0,0,.012));x,yv,_=marco(N)
        if i%2: G+=lamina([(sin(q)*.0215*(1 if k%2 else .90),.004-cos(q)*.0215) for k,q in enumerate(np.linspace(-2.5,2.5,11))]+[(0,.020)],p,np.stack([x,yv,N],1),.0040,[BL,'#ffd8c8'][i%4>1]);G+=[(*tub([p+yv*.012+N*.0055,p+x*q-yv*.014+N*.0055],.0016,4),C3) for q in(-.011,0,.011)]
        else: G+=hibis(p,N,.031,[CO,AM,RS,CO,AM,RS][i//2],[C2,CO,R2,C2,CO,R2][i//2],i) if i%4==0 else plum(p,N,.027,0,i)
    # nudo del pareo en la cadera
    a=1.62;kn=pe(a,.022);o=nor((kn-ce)*[1,1,0]);x,yv,_=marco(o);G.append((*bola(kn,(.022,.022,.026),8,12),TU));G+=lazo(kn+o*.006,np.stack([x,yv,o],1),.066,.040,T3,TU,T2,.70);pon('Cinto',*une(G),'tela',HC,imp=JUSTO)
    for j,(sx,l) in enumerate(((-.05,.40),(.035,.31))):
        f=lambda u,v:kn+o*(.012+.13*v**.8+.006*j)+x*(sx*v+(u-.5)*(.034+.040*v))-V3(0,0,.012+l*v);H2=cads('vn%d'%j,'pelvis',f,[.5],4,c=80,r=.022,g=4,k=8);af=lambda V:np.tile(o,(len(V),1));W,iw=tr([0,.72,.78,.88,.93,1.],[6,1,1,1,1]);V,F,_,q_=m3(f,np.linspace(0,1,5),W,af);Z=[(V,F,np.array([hx(c) for c in(TU,BL,CO,BL,TU)])[np.array(iw)[q_]])];V,F,_,_=m3(f,np.linspace(0,1,3),np.linspace(0,1,6),af,-.004);Z.append((V,F,hx(T2)));pon('Punta%d'%j,*une(Z),'tela',H2,imp=JUSTO)
# ------------------------------------------------ espalda
def espalda(col):
    y,zc,L=medidas();HS={'spine02':.7,'spine03':.3};th=radians(23);d=nor(V3(0,.985,-.13));u=nor(V3(sin(th),0,cos(th)));u=nor(u-d*(u@d));x=np.cross(u,d);c=V3(.010,y+.262,zc+L*.50);Lb,An=.66,.172
    an=lambda t:An*max(0.,1-abs((t+.06)/(1.06 if t>-.06 else .94))**2.5)**.55;ro=lambda t:.030*max(0,t-.45)**2*6   # punta levantada
    X=lambda a,t,o:c+x*a+u*t*Lb+d*(o-ro(t)*.5)
    G=[];Tb,Ib=tr([-.985,-.72,-.69,-.60,-.57,.34,.37,.46,.49,.985],[4,1,2,1,9,1,1,1,8],.0008);CB=[CO,BL,AM,BL,TU,BL,AM,BL,CO];Ta,Ia=tr([-1,-.09,-.045,.045,.09,1],[4,1,1,1,4],.004)
    for lado,sg in((1,1),(-1,-1)):
        V=np.array([X(a*an(t),t,sg*(.018-.010*a*a)) for t in Tb for a in Ta]);nu=len(Ta);F=[(i*nu+j,i*nu+j+1,(i+1)*nu+j+1,(i+1)*nu+j) for i in range(len(Tb)-1) for j in range(nu-1)];F=F if (nrm(V,F)@d).mean()*sg>0 else [q[::-1] for q in F];C=np.array([hx(M3 if Ia[j]==2 else M2 if Ia[j] in(1,3) else CB[Ib[i]]) for i in range(len(Tb)) for j in range(nu)]);G.append((V,F,C))
    TT=np.linspace(-.985,.985,40);G.append((*tub([X(an(t),t,0) for t in TT]+[X(-an(t),t,0) for t in TT[::-1]]+[X(an(TT[0]),TT[0],0)],.0115,7,up=tuple(d),cap=False),BL))
    # olas y hibisco pintados
    def calca(P,ox,ot,col_,o):
        P=np.array(P,float);k=len(P);V=np.array([X(ox+a*e,ot+b*e/Lb,o) for e in(.001,.5,1.) for a,b in P]);F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in(0,1) for j in range(k)];F=F if (nrm(V,F)@d).mean()>0 else [q[::-1] for q in F];G.append((V,F,hx(col_)))
    for sg in(1,-1):
        for i in range(6): t=-.50+.085*i;w=an(t)*.60*(1-.07*i);G.append((*tub([X(sg*(.022+w*1.45*(1-q)**1.0*.98+.004),t+(.10*sin(pi*q*.9)-.02)*(1),.0205) for q in np.linspace(.02,1,9)]+[X(sg*.040,t-.010,.0205),X(sg*.050,t+.012,.0205)],lambda q:.0068*sin(pi*(.12+.80*q))+.0008,6,up=tuple(d),forma=lambda q:(.45,1.)),[BL,T3,BL][i%3]))
    for rr,cc,o in((.115,BL,.0205),(.098,RS,.0225)):
        for j in range(5): a=2*pi*j/5+.35;calca([(rr*(cos(a)*e-sin(a)*g),rr*(sin(a)*e+cos(a)*g)) for e,g in((.05,0),(.42,.27),(.80,.36),(.98,.18),(1.02,0),(.98,-.18),(.80,-.36),(.42,-.27))],0,.17,cc,o+.0004*j)
    for j in range(5): a=2*pi*j/5+.35;G.append((*tub([X(cos(a)*q,.17+sin(a)*q/Lb,.0255) for q in(.012,.045,.075)],[.0065,.0040,.0010],5),R2))
    G.append((*tub([X(0,.17,.024),X(.018,.20,.045),X(.026,.225,.055)],.0055,6),AM))
    # quillas
    for a,t,k in((0,-.80,1.),(.070,-.70,.72),(-.070,-.70,.72)): P=[(.060*k,.0),(-.052*k,.0),(-.070*k,.050*k),(-.056*k,.092*k),(-.020*k,.060*k)];G+=lamina(P,X(a,t,.014),np.stack([u,d,np.cross(u,d)],1),.0045,'#0f7a86')
    pon('Tabla',*une(G),'coraza',HS,imp=JUSTO)
    # ukelele cruzado encima
    t2=radians(-52);n_=d;w=nor(V3(sin(t2),0,cos(t2)));w=nor(w-n_*(w@n_));k=np.cross(w,n_);R=np.stack([k,w,n_],1);b=c+d*.068-u*.115+x*.0;Y=lambda a,q,o:b+k*a+w*q+n_*o;v=Vol(b-.16,b+.16,.0034);v.mas(v.ell(Y(0,-.052,0),(.078,.070,.030),R));v.mas(v.ell(Y(0,.044,0),(.060,.052,.030),R),.018);v.y(v.plano(Y(0,0,.024),n_),.006);v.y(v.plano(Y(0,0,-.024),-n_),.006);V,F=v.malla();N=nrm(V,F);C=np.where((N@n_>.75)[:,None],hx('#e8a65a'),hx('#9a5428'));pon('Ukelele',V,F,C,'coraza',HS)
    G=[(*aro(Y(0,-.004,.0255),R,.0250,.0042,22,5),BL),(*bola(Y(0,-.004,.0245),(.0225,.0225,.0022),5,18,R),'#24120f'),(*tub([Y(0,.060,.020),Y(0,.235,.020)],[.0165,.0140],8,up=tuple(n_),forma=lambda q:(1.,.62)),M2),(*tub([Y(0,.232,.018),Y(0,.262,.016),Y(0,.300,.012)],[.0160,.0250,.0220],8,up=tuple(n_),forma=lambda q:(1.,.42)),M2),(*tub([Y(-.026,-.080,.027),Y(.026,-.080,.027)],.0055,6),M2)]
    for i in range(4): e=(i-1.5)/1.5;G.append((*tub([Y(e*.014,-.080,.0335),Y(e*.0085,.100,.0325),Y(e*.0085,.270,.0275)],.0013,4),BL));G.append((*bola(Y((.032 if i%2 else -.032),.262+.020*(i//2),.014),(.0085,.0060,.0060),5,8,R),BL))
    for q in(.090,.120,.146,.170,.192,.212): G.append((*tub([Y(-.0135,q,.0310),Y(.0135,q,.0310)],.0014,4),AM))
    for j in range(14): a=2*pi*j/14;G.append((*bola(Y(.0365*cos(a),-.004+.0365*sin(a),.0255),(.0032,.0032,.0016),4,6,R),[TU,CO][j%2]))
    G+=plum(Y(.044,-.088,.028),n_,.027,1,.3)+plum(Y(.020,.262,.026),n_,.022,0,.3);pon('UkeleleD',*une(G),'cuerno',HS,imp=JUSTO)
    # cuerdas que lo atan y correa trenzada
    G=[(*tub([X(-an(t)*1.02,t-.02,.004),X(-.07,t,.050+.030*(t<0)),X(0,t,.104 if t<0 else .092),X(.07,t,.050+.030*(t<0)),X(an(t)*1.02,t+.02,.004)],.0070,6),BL) for t in(-.27,-.02)]
    LZ=spl([X(-.05,.30,-.02),V3(.086,y+.060,zc+L*1.05),V3(.096,y+.010,zc+L*1.14),SUP(.088,.98,.016),SUP(.040,.74,.018),SUP(-.030,.48,.017),SUP(-.096,.26,.018),V3(-.150,y+.03,zc+L*.18),X(-.06,-.30,-.02)],64);T,I=tr(np.linspace(0,1,23),[1]*22,.001);Q=np.stack([np.interp(T,np.linspace(0,1,64),LZ[:,k_]) for k_ in range(3)],1);V,F=tub(Q,.0115,6,forma=lambda q:(.42,1.25));G.append((V,F,np.repeat(np.array([hx([CO,AM][i%2]) for i in I]),6,0)));pon('Correa',*une(G),'tela',cerca(TR,.05),imp=JUSTO)
def piernas(col):
    for s,n in LA:
        h,k,t,U=ejesp(n);v,P=miembro('PiernaB.'+n,[h+[s*.004,0,-.03],h+(k-h)*.45+[s*.004,0,0],k+[0,.002,.01],k+(t-k)*.28+[0,.010,0],k+(t-k)*.68,t+[0,.004,-.02]],[.076,.066,.0470,.0490,.0355,.0310],lambda V,N,t_:tono(N,PA,PB),'piel',U,.05,h=.0046);d=nor(t-k);p=k+(t-k)*.80
        adorno('HojasT.'+n,p,-d,.0405,.062,.0135,{U[3]:.75,'foot.'+n:.25},[(.35*s,AM if s>0 else CO),(1.35*s,0),(-.6*s,0)],.60,12,(s*.3,-1,0))
        if s<0:
            R=base(d);G=[]
            for t0,am in((.16,.022),(.25,.022)): G.append(pega(v,[k+(t-k)*(t0+am*2*abs(((x*8/(2*pi))%1)-.5)*2)+[0,.010,0]+(R[:,0]*cos(x)+R[:,1]*sin(x))*.050 for x in np.linspace(0,2*pi,49)],.0040,'#5a2f22',65,.0018,0))
            pon('Olas.'+n,*une(G),'piel',{U[2]:.6,U[3]:.4},imp=JUSTO)
        DD=((-.038,-.142,.0195),(-.0095,-.152,.0132),(.0125,-.147,.0126),(.0325,-.136,.0118),(.0505,-.120,.0110));pata(n,s,pal(PA,PA,PB,PB,PB),dedos_=DD,ancho=.90,talon=.031,mat='piel',fc=lambda V,N,C:tono(N,PA,PB),garra=None,cana=.03);f=hue('foot.'+n,0);q=f*[1,0,0]+[0,f[1]+.019,0];pon('UnasP.'+n,*une([(*bola(q+[s*.004+x_*.90,y_-r_*.50,.030+r_*.70],(r_*.54,r_*.46,r_*.24),5,8,rot(-34,0,0)),CO) for x_,y_,r_ in DD]),'coraza','foot.'+n,imp=JUSTO)
PARTES=[cara,pelo,torso,brazos,cintura,espalda,piernas]
