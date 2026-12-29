from kit import *
import lib
# Cometa, el piloto sin rostro, desde cero: dentro de la escafandra no hay cara, hay cielo; dos ojos de luz y una sonrisa dibujados en una nebulosa. Anillo de planeta
# alrededor del casco, traje de fuelles blanco y naranja, consola en el pecho, mochila con toberas y una cola de cometa que le sigue a todas partes.
KC=1.42
BASE=dict(g='m',piel='#2a2350',piel2='#171236',mus=.50,peso=.40,pier=.22,hom=.42,cint=-.05,H=.300,mano=.85,carisma=dict(cab=KC,baja=.0,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.22,pierna=1.,pie=1.18))
TOPE=95000
TRIS=dict(Torso=2600,Mano=1500,Bota=1700,Pelvis=700)
BL,B2,B3='#fbfaff','#cfd0e6','#9698bc';NA,N2,N3='#ff7a30','#b8461a','#ffb27a';AZ,A2,A3='#2c2a60','#191740','#4c4a94';CY,C2,C3='#6cf2ff','#1cb0d8','#d8fdff';AM,AMO='#ffce48','#b87c1c';VI,V2,V3_='#7a4ae0','#45259c','#b894ff';RS='#ff78c0';PL,P2='#dfe4f2','#868db0';OR,OC='#f4bc3c','#ffeaa0';NE='#0e0b26'
GESTOS=lambda:dict(man=E(0,-.020,.092),par=E(0,-.06,.16))
def aro_(c,R,r,cols,h,g=.010,m=36,e=1.):
    """anillo cilindrico por bandas: cols de abajo arriba"""
    c=np.asarray(c,float);n=len(cols);G=[];A=np.linspace(0,2*pi,m,endpoint=False)
    for i,co in enumerate(cols):
        z0,z1=-h+2*h*i/n,-h+2*h*(i+1)/n;gg=g*(1.25 if (i%2) else 1.);V=np.array([c+R[:,2]*z+(R[:,0]*cos(a)+R[:,1]*sin(a)*e)*(r+q) for z,q in((z0,0),(z0,gg),(z1,gg),(z1,0)) for a in A]);F=[(k*m+j,k*m+(j+1)%m,(k+1)*m+(j+1)%m,(k+1)*m+j) for k in range(3) for j in range(m)];ce=np.tile(np.array([c]),(len(V),1));F=F if (nrm(V,F)*(V-ce)).sum(1).mean()>0 else [q_[::-1] for q_ in F];G.append((V,F,co))
    return G
def chorro(P,r,cs,m=9):
    """llama limpia por franjas"""
    k=len(cs);T,I=tr([i/k for i in range(k+1)],[3]*k,.004);S=spl(P,50);Q=np.stack([np.interp(T,np.linspace(0,1,50),S[:,j]) for j in range(3)],1);V,F=tub(Q,[r*(1-t)**.75*(1+.35*sin(pi*min(1,t*1.4)))+.0006 for t in T],m);return V,F,np.repeat(np.array([hx(c) for c in cs])[I],m,0)
# ------------------------------------------------ escafandra
CC=(0.,.006,.160);RC=.146
def sf(x,z,o=0.):
    """punto del frente de la esfera del casco; x,z son arcos sobre ella"""
    r=np.hypot(x,z)/RC;k=sin(r)/max(r,1e-6);return E(CC[0]+x*k*(1+o/RC),CC[1]-cos(r)*(RC+o),CC[2]-.004+z*k*(1+o/RC))
def marco(q,a=.128,b=.104): return (abs(sin(q)/a)**2.6+abs(cos(q)/b)**2.6)**(-1/2.6)
def cara(col):
    TA=lib.TA;CFG['O']=CFG['O']+[0,-.002,-.014];cabk(KC);G=[];M=[];nq=72;Q=np.linspace(0,2*pi,nq,endpoint=False)
    # cristal con nebulosa y el rostro dibujado
    R_=np.linspace(.004,1.,13);V=[];U=[];He=.372
    for r in R_:
        for q in Q: k=marco(q)*r;x,z=sin(q)*k,cos(q)*k;V.append(sf(x,z,-.006+.010*(1-r**3)));U.append((.5+x/He,.352+z/He))
    V=np.array(V);n=len(R_);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(n-1) for j in range(nq)];F=F if nrm(V,F)[:,1].mean()<0 else [q[::-1] for q in F];O=CFG['O'];q=V-O;w=ruido(q*1.,11,3)+.5*np.sin(q[:,0]*26+q[:,2]*34+1.2*np.sin(q[:,2]*30));C=np.tile(hx('#150f3a'),(len(V),1));C=mix(C,hx('#3a2390'),ss(-.60,.05,w));C=mix(C,hx('#6a35c0'),ss(-.05,.45,w)*.80);C=mix(C,hx('#c04ab8'),ss(.45,.95,w)*.65);C=mix(C,hx('#0a0724'),ss(.72,1.,np.repeat(R_,nq))*.75);c0,k_=CFG['cab'];W=(V-c0)*k_+c0-[0,0,CFG['off']];TA.mete('cabeza',W,F,C,'cara',TA.hw(W),uv=np.array(U));TA.OB[-1]['fj']=True
    TA.caraw(piel='#3a2390',ojo=('#0e7cc0','#4ae4ff','#f0ffff'),blanco='#e8fdff',ew=TA.EW*1.0,eh=TA.EH*1.12,R=.084,ab=.92,baja=.84,inc=.012,sinnariz=1,ceja='#8af6ff',cg=.017,cy=.560,cx=.080,cl=.165,ct=.004,ca=.044,casi=1.2,rubor=.62,rub='#ff5ac0',lb=0,bw=.105,by=.150,bs='sonrisa',boca1='#8af6ff',pest=0,tinta='#8af6ff',linea='#3ad0f0',pliegue='#5a48c8')
    S=[]   # estrellas, un planeta con anillo y un cometa minusculo por dentro del cristal
    pt=lambda x,z,o=.0075:(sf(x,z,o),nor(sf(x,z,.05)-sf(x,z,0)))
    for x,z,k,c in((-.098,.052,.0085,OC),(.094,.060,.0070,C3),(.108,-.020,.0055,RS),(-.110,-.014,.0060,C3),(-.070,-.076,.0070,OC),(.022,.084,.0065,C3),(-.040,.080,.0045,RS),(.052,-.082,.0050,OC),(.0,.030,.0040,C3)):
        p,o=pt(x,z);xx,yy,o=ejesN(o);V=np.array([p+(xx*sin(i*pi/4)+yy*cos(i*pi/4))*k*(1 if i%2==0 else .30) for i in range(8)]);f=tuple(range(8));S.append((V,[f if np.cross(V[2]-V[0],V[4]-V[0])@o>0 else f[::-1]],np.tile(hx(c),(8,1))))
    p,o=pt(.084,-.058,.010);xx,yy,o=ejesN(o);RR=np.stack([xx,yy,o],1);S+=[(*bola(p,(.0135,.0135,.0040),8,16,RR),AM)];a=RR@rot(0,0,24);S.append((*tub([p+o*.004+a[:,0]*cos(t)*.0235+a[:,1]*sin(t)*.0062 for t in np.linspace(0,2*pi,25)],.0020,5,cap=False),RS));pon('Cielo',*une(S),'luz','head',imp=JUSTO)
    # cascara del casco: esfera con el hueco de la visera
    V=[];ex=[1.10,1.22,1.45,1.8,2.3,2.9,3.6,4.2]
    def cas(q,t):   # t 0..1 del marco hacia la nuca, por meridianos del eje frontal
        k=marco(q)*1.09/RC;a=k+(pi-k)*t;return E(CC[0]+sin(q)*sin(a)*RC,CC[1]-cos(a)*RC,CC[2]-.004+cos(q)*sin(a)*RC)
    T=np.linspace(0,1,16);V=np.array([cas(q,t) for t in T for q in Q]);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(15) for j in range(nq)];F=F if (nrm(V,F)*(V-E(*CC))).sum(1).mean()>0 else [q[::-1] for q in F];pon('Casco',V,F,tono(nrm(V,F),B2,BL),'coraza','head',imp=JUSTO)
    es=lambda th,ph,o=0.:E(CC[0]+sin(ph)*cos(th)*(RC+o),CC[1]-cos(ph)*cos(th)*(RC+o),CC[2]-.004+sin(th)*(RC+o))
    # marco triple con remaches
    for k,g,c,o in((1.10,.0125,NA,.002),(1.005,.0065,AZ,.001),(1.20,.0062,B3,.000)): G.append((*tub([sf(sin(q)*marco(q)*k,cos(q)*marco(q)*k,o) for q in np.linspace(0,2*pi,73)],g,9,cap=False),c))
    for i in range(12): q=2*pi*(i+.5)/12;M.append((*bola(sf(sin(q)*marco(q)*1.10,cos(q)*marco(q)*1.10,.0135),(.0058,)*3,6,9),OC))
    # banda naranja de proa a popa con filo azul, paneles y rejilla en la nuca
    for x0,x1,c,o in((-.030,.030,NA,.0030),(-.040,-.030,AZ,.0034),(.030,.040,AZ,.0034)):
        f=lambda u,t:(lambda a,x:E(x,CC[1]-cos(a)*np.sqrt((RC+o)**2-x*x),CC[2]-.004+sin(a)*np.sqrt((RC+o)**2-x*x)))(1.02+3.05*t,x0+(x1-x0)*u);V,F,_,_=m3(f,np.linspace(0,1,4),np.linspace(0,1,25),lambda V:V-E(*CC));G.append((V,F,hx(c)))
    pon('Marco',*une(G),'coraza','head',imp=JUSTO);G=[]
    # orejeras con luz, faros y antenas
    for s,n in LA:
        o=V3(s,0,0);R=base(o);c=E(s*(RC-.012),.010,CC[2]-.008);M+=[torno(c,[(.052,-.006),(.054,.008),(.048,.018),(.038,.020)],R,26,cols=[AZ,AZ,A3,AZ])];G+=[torno(c+o*.018,[(.036,0),(.036,.008),(.026,.014),(0,.015)],R,24,cols=[NA,NA,N3,NA])];M.append((*aro(c+o*.031,R,.0150,.0034,18,6),PL))
        a=c+o*.010+[0,.006,.044];M+=[(*tub([a,a+V3(s*.014,.020,.060+.045*(s>0))],.0044,6),PL),(*aro(a+V3(s*.004,.006,.016),base(V3(s*.2,.3,1)),.0066,.0028,10,5),NA)]
    pon('Orejeras',*une(G),'coraza','head',imp=JUSTO);pon('MetalC',*une(M),'metal','head',imp=JUSTO);L=[]
    for s in(1,-1):
        c=E(s*(RC-.012),.010,CC[2]-.008);L.append((*bola(c+V3(s*.0330,0,0),(.0050,.0105,.0105),7,12),CY));a=c+V3(s*.010,.006,.044)+V3(s*.014,.020,.060+.045*(s>0));L.append((*bola(a,(.0100,)*3,7,11),RS if s>0 else CY));f_=es(.66,s*.88,.006);o=nor(f_-E(*CC));L.append((*bola(f_+o*.010,(.0155,.0155,.0050),7,14,base(o)),OC));
    pon('LucesC',*une(L),'luz','head',imp=JUSTO);G=[]
    for s in(1,-1): f_=es(.66,s*.88,.0);o=nor(f_-E(*CC));G.append(torno(f_,[(.0200,-.004),(.0215,.012),(.0185,.018),(.0165,.013)],base(o),18,cols=[AZ,AZ,A3,NE]))
    for i in range(4): P=[es(-.22-.13*i,pi+x,.004) for x in np.linspace(-.42,.42,9)];G.append((*tub(P,.0048,6),AZ))
    pon('Faros',*une(G),'coraza','head',imp=JUSTO)
def anillo(col):
    """el anillo de planeta, inclinado, con su luna"""
    c=E(CC[0],CC[1],CC[2]+.030);R=rot(-14,20,0);f=lambda u,v,z=0.:c+R@V3(cos(2*pi*u)*(.178+.072*v),sin(2*pi*u)*(.178+.072*v),z);cs=[V3_,VI,None,CY,C2,C2,None,NA,AM]
    co=lambda i,j:cs[i] if cs[i] is None or (j*7+i*3)%11 else OC;G=[mosaico(lambda u,v:f(u,v,.0022),96,9,co,R[:,2]),mosaico(lambda u,v:f(u,v,-.0022),96,9,co,-R[:,2])];pon('Anillo',*une(G),'luz','head',imp=JUSTO);p=f(.58,.62);q=f(.93,.35);L=[(*bola(p,(.0190,)*3,9,14),'#cfcbe6'),(*bola(q,(.0105,)*3,7,11),AM)]
    for d,r in(((-.5,-.8,.3),.0062),((.3,-.9,-.2),.0045),((-.2,-.6,-.75),.0040)): d=nor(V3(*d));L.append((*bola(p+d*.0175,(r,r,.0022),6,10,base(d)),'#8f88b8'))
    pon('Lunas',*une(L),'coraza','head',imp=JUSTO)
# ------------------------------------------------ cuello y peto
SEC=((1.0,.166,.104,.004,.080),(.80,.184,.130,-.008,.095),(.54,.174,.132,-.008,.095),(.28,.158,.122,0,.090),(.05,.150,.118,0,.090))
def torso(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;O=CFG['O'];v=Vol((-.31,y-.24,zc-.14),(.31,y+.22,z1+.12),.0050)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.055)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.06,y+.002,z1+.002),a+[-s*.024,0,.002]],[.062,.064]),.048)
    SUP,RAD=medidas_v(v,y,zc,L);V,F=v.malla();N=nrm(V,F);pon('Torso',V,F,tono(N,B2,BL),'tela',cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05));H=cerca(TR,.05)
    # cuello de fuelle, entero
    p0=hue('neck01',0);P=spl([V3(0,p0[1]+.004,z1-.03),V3(0,p0[1]+.004,z1+.05),O+V3(0,.010,.050)],22);m=28;V=[];C=[];P=np.repeat(spl(P,12),2,0);T=np.repeat(nor(np.gradient(P[::2],axis=0)),2,0)
    for i,(p,d) in enumerate(zip(P,T)): B=base(d);r=.0860 if (i//2)%2 else .0730;V+=[p+B[:,0]*cos(a)*r+B[:,1]*sin(a)*r for a in np.linspace(0,2*pi,m,endpoint=False)];C+=[hx([A2,A3][((i+1)//2)%2])]*m
    V=np.array(V);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(23) for j in range(m)];F=F if (nrm(V,F)*(V-np.repeat(P,m,0))).sum(1).mean()>0 else [q[::-1] for q in F];pon('cenidoCuello',V,F,np.array(C),'tela','neck01',imp=JUSTO)
    c=V3(0,y+.000,z1+.050);R=np.eye(3)@rot(9,0,0);G=aro_(c,R,.122,(NA,PL,NA),.024,.022,40,.96)+[torno(c,[(.158,-.048),(.145,-.024),(.122,-.018)],R,36,cols=[B2,BL,BL])];M=[(*bola(c+R@V3(sin(a)*.148,-cos(a)*.142,.0),(.0098,)*3,6,10),OC) for a in np.linspace(0,2*pi,11)[:-1]];pon('Gola',*une(G),'coraza',{'spine01':1.},imp=JUSTO);pon('GolaR',*une(M),'metal',{'spine01':1.},imp=JUSTO)
    # franjas: costados naranjas y costuras
    ex=fuera_((0,y,0));G=[]
    for s in(1,-1):
        f=lambda u,w:RAD(s*(1.05+.62*u+.10*sin(w*pi)),zc+L*(.10+.62*w),.0060+.0040*sin(pi*u));U,iu=tr([0,.14,.86,1.],[1,3,1]);V,F,p,_=m3(f,U,np.linspace(0,1,13),ex);G.append((V,F,np.array([hx(c) for c in(AZ,NA,AZ)])[np.array(iu)[p]]))
        G.append((*tub([RAD(s*q,zc+L*h,.0045) for q,h in zip(np.linspace(.62,1.02,7),(.80,.77,.74,.71,.69,.68,.68))],.0040,5),B3))
    G+=[(*tub([RAD(q,zc+L*.735,.0055) for q in np.linspace(-pi,pi,49)],.0062,7,cap=False),NA)];pon('Franjas',*une(G),'tela',H,imp=JUSTO)
    # consola del pecho
    c=SUP(0,.50,.032);xx,yy,o=ejesN(V3(0,-1,.10));R=np.stack([xx,yy,o],1);G=[];Z=[];M=[];X=lambda a,b,h=0.:c+R@V3(a,b,h);v2=Vol(c-.17,c+.17,.0046);v2.mas(v2.caja(c,(.098,.070,.034),.018,R));V,F=v2.malla();q=(V-c)@R;C=tono(nrm(V,F),B2,BL);C[(np.abs(q[:,1])>.058)]=tono(nrm(V,F),N2,NA)[(np.abs(q[:,1])>.058)];pon('Consola',V,F,C,'coraza',H,imp=1.6)
    G.append(calca_(lambda a,b,h:X(-.026+a,.014+b,h),[(-.058,-.034),(.058,-.034),(.058,.034),(-.058,.034)],AZ,.0350,2));pant=lambda u,w:X(-.026-.050+.100*u,.014-.027+.054*w,.0362);on=[3,3,3,4,3,2,3,7,8,1,0,3,3,4,4,3,3,3,5,2,3,3];Z.append(mosaico(pant,22,9,lambda i,j:C3 if i==on[j] else CY if min(on[j],on[max(0,j-1)])<=i<=max(on[j],on[max(0,j-1)]) else '#0c3a5a' if (i+j)%5 else '#124e74',o))
    for i,(b,k) in enumerate(((.036,CY),(.012,AM),(-.012,RS))): M.append((*aro(X(.064,b,.034),R,.0095,.0028,14,6),PL));Z.append((*bola(X(.064,b,.0355),(.0078,.0078,.0045),6,11,R),k))
    for i in range(4): G.append((*bola(X(-.072+.026*i,-.042,.034),(.0088,.0066,.0050),6,10,R),[NA,AM,'#5ad07a',A3][i]))
    M+=[torno(X(.052,-.042,.034),[(.0155,0),(.0150,.008),(.0100,.010),(0,.0105)],R,18,cols=[AZ,A3,PL,PL]),(*tub([X(.052,-.042,.0445),X(.060,-.033,.0445)],.0018,5),NA)];pon('Botones',*une(G),'coraza',H,imp=JUSTO);pon('Pantalla',*une(Z),'luz',H,imp=JUSTO)
    # mangueras de fuelle a los costados
    for s,co in((1,NA),(-1,C2)):
        P=spl([X(s*.090,-.030,.0),X(s*.130,-.066,.010),RAD(s*1.15,zc+L*.30,.040),RAD(s*1.65,zc+L*.44,.034),RAD(s*2.3,zc+L*.56,.040)],64);V,F=tub(P,[.0128+.0030*(1 if (i//2)%2 else -1) for i in range(64)],9);M2=np.repeat(np.array([hx(co) if (i//2)%2 else hx(AZ) for i in range(64)]),9,0);pon('Manguera.'+('L' if s>0 else 'R'),V,F,np.vstack([M2,np.tile(hx(AZ),(max(0,len(V)-len(M2)),1))])[:len(V)],'tela',H,imp=JUSTO);M+=[(*aro(P[1],base(P[2]-P[0]),.0165,.0052,16,6),PL)]
    pon('MetalP',*une(M),'metal',H,imp=JUSTO)
    # parche de mision: un cometa
    p=SUP(.128,.87,.0060);xx,yy,o=ejesN(V3(.42,-1,.28));R=np.stack([xx,yy,o],1);G=disco_(p,R,.034,((1.,NA),(.86,A2)),30,.002)+disco_(p+R@V3(.010,-.008,0),R,.0095,((1.,OC),(.6,'#ffffff')),16,.005)
    for i,(a,l,c) in enumerate(((2.35,.034,CY),(2.05,.027,V3_),(2.65,.027,V3_))): d=R[:,0]*cos(a)+R[:,1]*sin(a);t=np.cross(o,d);b=p+R@V3(.010,-.008,0)+o*.0055;V=np.array([b-t*.0062+d*.006,b+t*.0062+d*.006,b+d*l]);G.append((V,[(0,1,2)] if np.cross(V[1]-V[0],V[2]-V[0])@o>0 else [(2,1,0)],np.tile(hx(c),(3,1))))
    G.append((*tub([p+R[:,0]*cos(a)*.0335+R[:,1]*sin(a)*.0335+o*.003 for a in np.linspace(0,2*pi,29)],.0030,5,cap=False),AM));pon('Parche',*une(G),'tela',H,imp=JUSTO)
# ------------------------------------------------ mangas y perneras de fuelle
def fuelle(P,rad,bandas,nu,npa,U,s,nom,m=60,elip=1.):
    """tubo acolchado: rad(t) y gajos marcados en npa; bandas [(t0,t1,color)] sobre blanco"""
    P=spl(P,m);T_=nor(np.gradient(P,axis=0));x=None;B=[]
    for d in T_: x=nor(np.cross((0,1,0),d)) if x is None else nor(x-d*(x@d));B.append((x,np.cross(d,x)))
    def f(u,t,o=0.): k=np.clip(t,0,1)*(m-1);i=min(m-2,int(k));e=k-i;p=P[i]+(P[i+1]-P[i])*e;g=abs(sin(pi*t*npa))**.5;r=rad(t)*(.90+.135*g)*(1+.012*sin(u*2*pi*5+t*21))+o;return p+B[i][0]*cos(2*pi*u)*r+B[i][1]*sin(2*pi*u)*r*elip
    h_=.10/npa;su=[(k/npa-h_,k/npa+h_) for k in range(1,npa)];ed=sorted(set([0.,1.]+[q for a_ in su for q in a_]+[q for b in bandas for q in b[:2] if not any(a_[0]<q<a_[1] for a_ in su)]));mi=[(ed[i]+ed[i+1])/2 for i in range(len(ed)-1)];cs=[next((c for a,b,c in bandas if a-h_*1.1<=m_<b+h_*.9),BL) for m_ in mi];osc={BL:B3,NA:N2,AZ:A2,A3:A2};cs=[osc.get(c,c) if any(a_[0]<=m_<=a_[1] for a_ in su) else c for c,m_ in zip(cs,mi)];W,iw=tr(ed,[max(1,int(round((ed[i+1]-ed[i])*npa*5))) for i in range(len(ed)-1)],.0004);V,F,p,q=m3(f,np.linspace(0,1,nu),W,lambda V:V-np.array([P[int(round(np.clip(t,0,1)*(m-1)))] for t in np.repeat(W,nu)]));C=np.array([hx(c) for c in cs])[np.array(iw)[q]];return f,V,F,C
def placa2(g,gr,c,cb,ex,nu=3,nw=3,b=.13,b2=None):
    b2=b2 or b;h=lambda u,w:gr*(min(1,min(u,1-u)/b+.001)*min(1,min(w,1-w)/b2+.001))**.5;return tabla2(lambda u,w:g(u,w,h(u,w)),[0,b,1-b,1.],lambda i,j:c if i==1 and j==1 else cb,[0,b2,1-b2,1.],None,ex,nu,nw)
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);e=nor(b-a);d=nor(w-b);By=base(d);Lf=np.linalg.norm(w-b);f,V,F,C=fuelle([a+[-s*.030,0,.002],a+e*.03,a+(b-a)*.55,b,b+(w-b)*.45,b+(w-b)*.84],lambda t:np.interp(t,[0,.12,.40,.62,.80,1.],[.072,.082,.078,.074,.074,.064]),[(.24,.36,NA),(.36,.40,AZ),(.60,.70,A3)],33,10,U,s,'Manga');G=[(V,F,C)];pon('Manga.'+n,*une(G),'tela',cerca(U,.045),imp=JUSTO);G=[]
        G+=aro_(b+d*Lf*.86,By,.056,(AZ,PL,NA,PL,AZ),.026,.012,30);pon('Cierre.'+n,*une(G),'metal',{U[3]:.75,'wrist.'+n:.25},imp=JUSTO);f_=lambda u,t,o=0.:b+d*Lf*(.93+.15*t)+(By[:,0]*cos(2*pi*u)+By[:,1]*sin(2*pi*u))*(np.interp(t,[0,.3,1],[.054,.058,.043])+o);V,F,_,_=m3(f_,np.linspace(0,1,25),np.linspace(0,1,5),lambda V:V-(b+d*((V-b)@d)[:,None]));pon('Guantelete.'+n,V,F,NA,'cuero',{U[3]:.45,'wrist.'+n:.55},imp=JUSTO)
        DE=mano(n,.0195,lambda V,N:tono(N,B2,BL),'cuero',(.0370,.0305),h=.0032)
        for k,D in enumerate(DE): e_=nor(D[3]-D[2]);pon(f'Yema{k+1}.{n}',*bola(D[3]-e_*.001,(.0182,.0182,.0190),8,12,base(e_)),NA,'cuero',f'finger{k+1}-3.{n}',imp=JUSTO)
        k3=DE[2][0];k2=DE[1][0];k5=DE[4][0];dd=nor(k3-w);kk=nor((k5-k2)-dd*((k5-k2)@dd));nn=nor(np.cross(dd,kk));nn=nn if nn@(DE[2][3]-DE[2][0])<0 else -nn;g=lambda u,t,o:w*.50+k3*.50+kk*(u-.5)*.058+dd*(t-.42)*.050+nn*(.0315+o-.010*(2*u-1)**2);pon('Dorso.'+n,*une([placa_c(g,0.,.0055,AZ,A3,lambda V:np.tile(nn,(len(V),1)),2,2,.15)]),'coraza','wrist.'+n,imp=JUSTO)
        if s<0: g2=lambda u,t:b+d*Lf*(.50+.22*t)+nor(V3(s*.5,.55,.6)-d*(V3(s*.5,.55,.6)@d))*.0865+nor(np.cross(d,V3(s*.5,.55,.6)))*(u-.5)*.070;o=nor(V3(s*.5,.55,.6)-d*(V3(s*.5,.55,.6)@d));V,F,C=mosaico(g2,7,8,lambda i,j:[C3,CY,'#124e74','#0c3a5a'][(i*3+j*5+i*j)%4],o);pon('PantallaB',V,F,C,'luz',U[3],imp=JUSTO);P=[g2(0,0),g2(1,0),g2(1,1),g2(0,1),g2(0,0)];pon('MarcoB',*une([(*tub(P,.0068,7),AZ),(*tub([b+d*Lf*.61+(By[:,0]*cos(q)+By[:,1]*sin(q))*.0800 for q in np.linspace(0,2*pi,25)],.0085,6,cap=False),AZ)]),'coraza',U[3],imp=JUSTO)
        else: G=[calca_(lambda x,z,o_:(lambda q:np.array(f(q,.50-z*1.2,.003+o_)))(.25+x*2.2),estrella_(.030,5,.48),AM,.003)] if 0 else []
        # hombrera dura con numero de vuelo
        up=nor(V3(s*.55,-.10,1.));o=nor(up-e*(up@e));x=nor(np.cross(o,e));h=lambda u,t,q=0.:a+e*(-.030+.110*t)+(o*cos((u-.5)*2.7)+x*sin((u-.5)*2.7))*(.096-.012*(2*t-1)**2+q);G=[placa2(lambda u,w_,q:h(u,w_,q),.0090,BL,NA,lambda V:V-(a+e*((V-a)@e)[:,None]),5,2,.10,.16)]
        for u0 in((.44,.56) if s>0 else(.38,.50,.62)): G.append((*tub([h(u0,t,.0085) for t in(.28,.72)],.0055,6),AZ))
        pon('Hombrera.'+n,*une(G),'coraza',{'upperarm01.'+n:.6,'shoulder01.'+n:.4},imp=JUSTO)
def piernas(col):
    y,zc,L=medidas();pantalon(pal(BL,BL,BL,BL,BL),[.086,.090,.080],.40,lambda V,N,C:tono(N,B2,BL),'tela',0.,46,.066,n='Pelvis')
    for s,n in LA:
        h,k,t,U=ejesp(n);f,V,F,C=fuelle([h+[0,0,.03],h+(k-h)*.5+[s*.004,0,0],k+[s*.004,0,0],k+(t-k)*.5+[s*.002,.004,0],t+[0,.004,.060]],lambda t_:np.interp(t_,[0,.14,.42,.56,.78,1.],[.082,.102,.090,.084,.090,.078]),[(.20,.30,NA),(.30,.34,AZ),(.47,.57,A3)],37,10,U,s,'Pernera',70);pon('Pernera.'+n,V,F,C,'tela',cerca(U,.05),imp=JUSTO);G=[]
        g=lambda u,t_,o:k+V3((u-.5)*.112+s*.004,-.080-.018*cos((u-.5)*pi)+o*-1+.012*(2*t_-1)**2,(.5-t_)*-.110+.004);G.append(placa2(g,.0100,NA,AZ,lambda V:np.tile([0,-1.,0],(len(V),1)),4,3,.12))
        for q in(-.024,.0,.024): G.append((*tub([g(.5+q/.112*0-.18,.5+q/.110,.0095),g(.5+.18,.5+q/.110,.0095)],.0042,6),N2))
        G.append((*tub([k+V3(sin(a)*.0885+s*.004,cos(a)*.088,0) for a in np.linspace(-2.2,2.2,21)],.0085,6),AZ));pon('Rodillera.'+n,*une(G),'coraza',{U[1]:.5,U[2]:.5},imp=JUSTO)
        # bolsillo del muslo
        if s>0:
            p=h+(k-h)*.42+V3(.098,-.030,0);o=nor(V3(1,-.35,0));xx,yy,o=ejesN(o);R=np.stack([xx,yy,o],1);v=Vol(p-.09,p+.09,.0044);v.mas(v.caja(p,(.036,.046,.020),.010,R));V,F=v.malla();q=(V-p)@R;C=tono(nrm(V,F),B2,BL);C[q[:,1]>.014]=tono(nrm(V,F),N2,NA)[q[:,1]>.014];pon('Bolsillo',V,F,C,'tela',U[0]);pon('BolsilloB',*une([(*bola(p+R@V3(0,.014,.022),(.0085,.0085,.0045),6,10,R),PL)]),'metal',U[0],imp=JUSTO)
        bota_(n,s)
    # cinturon con mosqueton y muestra de roca lunar
    z=zc+L*.015;G=[(*tub([V3(sin(a)*.172,y-cos(a)*.142,z-.006*cos(a)) for a in np.linspace(0,2*pi,49)],.0200,8,cap=False,forma=lambda q:(.38,1.)),AZ)];c=V3(0,y-.150,z-.006);M=[torno(c,[(.031,-.004),(.031,.006),(.025,.010),(0,.0105)],np.stack([V3(1,0,0),V3(0,0,1),V3(0,-1,0)],1),6,cols=[PL,PL,P2,PL]),(*bola(c-[0,.011,0],(.0125,.0050,.0125),7,12),NA)];HC={'root':.65,'spine05':.35};pon('Cinto',*une(G),'cuero',HC,imp=JUSTO);p=V3(-.168,y-.050,z);M.append((*aro(p-[.008,0,.020],rot(0,70,0),.0170,.0042,18,6),PL));pon('Hebilla',*une(M),'metal',HC,imp=JUSTO)
    c=p-[.016,.004,.086];W=cadena('roca','root',[p-[.008,0,.030],c+[0,0,.02],c-[0,0,.03],c-[0,0,.08]],r=.04,g=6,k=12,kf=.6,d=.9,c=70);G=[torno(c,[(.036,-.044),(.038,-.030),(.038,.028),(.034,.042)],None,18,cols=[AZ,'#9ae8f8','#c8f6ff','#c8f6ff']),torno(c,[(0,-.054),(.036,-.052),(.038,-.034),(.030,-.032)],None,18,cols=[AZ,AZ,A3,AZ]),torno(c,[(.030,.034),(.040,.036),(.040,.052),(.022,.058),(0,.058)],None,18,cols=[NA,NA,NA,N3,NA]),(*tub([p-[.008,0,.034],c+[0,0,.056]],.0036,5),PL),(*bola(c+[-.030,-.020,-.012],(.018,.018,.019),7,10),'#b0a8d0'),(*tub([c+[.010,-.0375,-.024],c+[.010,-.0375,.022]],.0036,5),'#ffffff')];pon('Muestra',*une(G),'coraza',W,imp=JUSTO)
def bota_(n,s):
    h,k,t,L=ejesp(n);f0=hue('foot.'+n,0);x0,y0=f0[0],f0[1];HF=cerca([L[3],'foot.'+n],.035);v=Vol((x0-.12,y0-.245,-.01),(x0+.12,y0+.15,f0[2]+.13),.0050);v.mas(v.tubo([t+[0,.010,.070],f0+[0,.012,.03],V3(x0,y0+.012,.070)],[.070,.068,.068]));v.mas(v.ell((x0,y0-.030,.070),(.066,.100,.058)),.03);v.mas(v.ell((x0+s*.004,y0-.120,.064),(.070,.088,.052)),.03);v.y(v.plano((0,0,.040),(0,0,-1)),.004);V,F=v.malla();N=nrm(V,F);C=tono(N,B2,BL);pt=V[:,1]<y0-.140;C[pt]=tono(N,N2,NA)[pt];ta=(V[:,1]>y0+.040)&(V[:,2]<.13);C[ta]=tono(N,A2,A3)[ta];pon('Bota.'+n,V,F,C,'cuero',HF);d=nor(t-k)
    G=aro_(t+[0,.006,.082],base(-d),.074,(NA,PL,NA),.020,.012,32);nq=44;so=lambda q,z,o:V3(x0+s*.004*(cos(q)>0)+sin(q)*(.074+.006*max(0,cos(q))+o),y0-.046-cos(q)*(.158+o),z);Q=np.linspace(0,2*pi,nq+1);den=lambda q:.006*(1 if int(q/(2*pi)*nq)%2 else -1);W,iw=tr([.002,.024,.034,.050],1,.0004)
    V,F,_,q=m3(lambda u,z:so(2*pi*u,z,.006+(den(2*pi*u) if z<.0235 else 0)),Q/(2*pi),W,fuera_((x0,y0-.05,0)));S=[(V,F,np.array([hx(c) for c in(A2,NA,B2)])[np.array(iw)[q]])]
    for z,o,c in((.002,.006,A2),(.050,.004,B2)): V=np.array([so(q,z,o) for q in Q[:-1]]+[V3(x0,y0-.05,z)]);F=[(i,(i+1)%nq,nq) for i in range(nq)];w=1 if z>.01 else -1;F=F if nrm(V,F)[nq][2]*w>0 else [a[::-1] for a in F];S.append((V,F,hx(c)))
    pon('Suela.'+n,*une(S),'cuero','foot.'+n,imp=JUSTO)
    for dy,z in((-.060,.0),(-.020,.0)):   # dos correas con cierre
        P=[p for p in(corte(v,V3(x0+cos(a)*.16,y0+dy,.056+sin(a)*.16),V3(x0,y0+dy,.056)) for a in np.linspace(.0,pi,13)) if p is not None];ce=V3(x0,y0+dy,.056);P=[p+nor(p-ce)*.003 for p in P];G.append((*tub(P,.0120,7,up=(0,1,0),forma=lambda q:(.36,1.) if 0 else (1.,.36)),AZ));G.append((*bola(P[4 if s>0 else 8]+nor(P[4 if s>0 else 8]-ce)*.004,(.0110,.0110,.0070),6,10,base(nor(P[4 if s>0 else 8]-ce))),AM))
    pon('Correas.'+n,*une(G),'coraza',HF,imp=JUSTO)
# ------------------------------------------------ mochila y cola de cometa
def mochila(col):
    y,zc,L=medidas();HS={'spine02':.75,'spine03':.25};c=V3(0,y+.215,zc+L*.56);R=np.stack([V3(-1,0,0),V3(0,0,1),V3(0,1,0)],1)@rot(-3,0,0);X=lambda a,b,h=0.:c+R@V3(a,b,h);v=Vol(c-.27,c+.27,.0056);v.mas(v.caja(c,(.135,.165,.062),.034,R));v.mas(v.caja(X(0,.120,.0),(.112,.052,.070),.030,R),.012);V,F=v.malla();q=(V-c)@R;N=nrm(V,F);C=tono(N,B2,BL);m=q[:,1]>.088;C[m]=tono(N,N2,NA)[m];m=np.abs(q[:,1]+.105)<.012;C[m]=tono(N,A2,A3)[m];pon('Mochila',V,F,C,'coraza',HS,imp=1.6);G=[];M=[];Z=[]
    for s in(1,-1):   # bombonas y toberas
        a=X(s*.158,-.090,.004);b=X(s*.158,.090,.004);d=nor(b-a);B=base(d);G.append(torno(a,[(0,-.044),(.030,-.034),(.044,-.004),(.044,np.linalg.norm(b-a)),(.030,np.linalg.norm(b-a)+.030),(0,np.linalg.norm(b-a)+.040)],B,22,cols=[C2,C2,CY if 0 else '#3ac0e0','#3ac0e0','#8ae8f8','#8ae8f8']));M+=[(*aro(a+d*h_,B,.0450,.0062,22,6),PL) for h_ in(.020,.160)]+[(*bola(b+d*.044,(.0125,)*3,6,10),AM)]
        p=X(s*.072,-.172,.010);M.append(torno(p,[(.026,.020),(.030,.0),(.034,-.016),(.050,-.052),(.054,-.060),(.047,-.060),(.028,-.020)],np.stack([R[:,0],R[:,2],R[:,1]],1),24,cols=[AZ,AZ,PL,P2,PL,AZ,NE]));dn=-R[:,1];Z.append(chorro([p+dn*.035,p+dn*.10+[s*.004,.01,0],p+dn*.19+[-s*.006,.02,0],p+dn*.27+[0,.03,0]],.036,('#ffffff',C3,CY,'#3a8af0',VI)))
        for dx,l in((.020,.13),(-.020,.15)): Z.append(chorro([p+dn*.05+[dx,0,0],p+dn*.10+[dx*1.5,.01,0],p+dn*l+[dx*1.8,.02,0]],.016,(OC,AM,NA)))
    # panel trasero: rejilla, luces y emblema
    G.append(calca_(lambda a,b,h:X(a,.010+b,h),[(-.082,-.064),(.082,-.064),(.082,.064),(-.082,.064)],AZ,.0635,2));p=X(0,.012,.066);Z+=disco_(p,R,.050,((1.,NA),(.90,A2)),32,.0);hh=X(.014,.0,.068);Z+=disco_(hh,R,.0145,((1.,OC),(.6,'#ffffff')),18,.002)
    for a,l,k in((2.55,.052,CY),(2.20,.040,V3_),(2.90,.040,RS)): d=R[:,0]*cos(a)+R[:,1]*sin(a);t=np.cross(R[:,2],d);V=np.array([hh-t*.0095+d*.008,hh+t*.0095+d*.008,hh+d*l])+R[:,2]*.0015;Z.append((V,[(0,1,2)] if np.cross(V[1]-V[0],V[2]-V[0])@R[:,2]>0 else [(2,1,0)],np.tile(hx(k),(3,1))))
    for i in range(5): Z.append((*bola(X(-.064+.032*i,-.082+.0,.064),(.0072,.0072,.0040),5,9,R),[CY,AM,RS,AM,CY][i]))
    # plato de antena y mastil
    p=X(.085,.170,.0);M+=[(*tub([p,p+[-.004,.004,.080]],.0072,7),PL)];q=p+V3(-.004,.004,.092);o=nor(V3(-.35,.55,.75));G.append(torno(q,[(0,-.006),(.030,.004),(.050,.022),(.052,.024),(.030,.010),(0,.002)],base(o),24,cols=[B2,B2,BL,NA,B2,B2]));M.append((*tub([q,q+o*.046],.0032,5),PL));Z.append((*bola(q+o*.050,(.0085,)*3,6,10),RS));pon('MochilaD',*une(G),'coraza',HS,imp=JUSTO);pon('MochilaM',*une(M),'metal',HS,imp=JUSTO);pon('Toberas',*une(Z),'luz',HS,imp=JUSTO)
    # cola de cometa: cuatro cintas de luz que salen de la mochila
    b=X(0,.150,.058)
    for j,(dx,l,w,cs) in enumerate(((-.10,.92,.034,('#ffffff',C3,CY,C2,VI)),(.10,.84,.032,('#ffffff',OC,AM,NA,RS)),(-.03,1.10,.028,(C3,CY,C2,VI,V3_)),(.045,1.0,.026,(OC,'#ffb0d8',RS,VI,V2)))):
        f=lambda u,v:b+V3(dx*(.25+1.3*v)+(u-.5)*w*2*(.55+.75*sin(pi*min(1,v*.95+.08)))*(1-v**3*.92),.016+.36*sin(v*1.35)+.02*j*v,.05*sin(v*4)-l*v**1.25);cinta_('Cola%d'%j,'co%d'%j,'spine02',f,[0,.20,.42,.64,.84,1.],cs,V3(0,1,.25),7,5,k=4.5,g=1.6,mat='luz',c=40)
    for s,n in LA: S=spl([X(-s*.09,.12,-.056),V3(s*.112,y+.085,zc+L*1.03),V3(s*.124,y+.010,zc+L*1.155),SUP(s*.128,.92,.018),SUP(s*.132,.70,.018),SUP(s*.142,.50,.022),RAD(s*1.45,zc+L*.36,.022),RAD(s*2.3,zc+L*.34,.022),X(-s*.09,-.10,-.056)],34);pon('Arnes.'+n,*une([(*tub(S,.0165,8,up=(1,0,0),forma=lambda q:(.32,1.15)),AZ),(*bola(S[13],(.0135,.0085,.0135),7,11),AM)]),'cuero',cerca(TR+['clavicle.'+n,'shoulder01.'+n],.05),imp=JUSTO)
PARTES=[cara,anillo,torso,brazos,piernas,mochila]
