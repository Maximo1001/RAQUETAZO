from kit import *
import lib
# Cara B, desde cero: un disco de vinilo que piensa en voz alta. La cara va dibujada en la galleta, la espiga del plato es la nariz, asoma de su propia funda,
# lleva la aguja puesta, cascos al cuello, chandal ochentero a bloques, zapatillas gordas y un radiocasete encendido a la espalda.
KC=1.42
BASE=dict(g='m',piel='#3a3270',piel2='#1e1a40',mus=.40,peso=.20,pier=.50,hom=.42,cint=.35,H=.290,mano=.70,carisma=dict(cab=KC,baja=.004,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.18,pierna=1.,pie=1.18))
TOPE=95000
TRIS=dict(cenidoCuello=1100,Torso=3000,Mano=1500,Zapato=1900,Pelvis=600)
PA,PB='#2c2658','#6a5cc0';NE,N2,N3='#15122a','#241f42','#3a3268';TU,T2,T3='#22b8b0','#127478','#8cf4e4';CO,C2,C3='#ff5a3c','#b82e2c','#ff9a78';CR,CS='#fff2d6','#d8c4a4';VI,V2,V3_='#6a45c8','#40288a','#a586f4';AM,A2='#ffc93a','#c4861c';PL,P2,P3='#e4e9f4','#8a92ac','#ffffff';CY='#4af4e8';LA=((1,'L'),(-1,'R'))
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def mosaico(f,nu,nv,col,o):
    """cuadros sueltos, un color por cuadro. f(u,v)->punto; o: hacia donde mira"""
    V=[];C=[];F=[]
    for i in range(nv):
        for j in range(nu):
            c=col(i,j)
            if c is None: continue
            b=len(V);V+=[f(j/nu,i/nv),f((j+1)/nu,i/nv),f((j+1)/nu,(i+1)/nv),f(j/nu,(i+1)/nv)];C+=[hx(c)]*4;F.append((b,b+1,b+2,b+3))
    V=np.array(V,float);F=[q if np.cross(V[q[1]]-V[q[0]],V[q[3]]-V[q[0]])@np.asarray(o,float)>0 else q[::-1] for q in F];return V,F,np.array(C)
def caja_(c,t,R,cs,b=.006):
    """caja con cantos vivos biselados; cs: (frente, lados, canto)"""
    x,y,z=t;V=[];F=[];C=[];ax=[(0,1,2),(1,2,0),(2,0,1)];c=np.asarray(c,float)
    for a,p,q in ax:
        for s in(1,-1):
            for k,(d,e) in enumerate(((0,b),(b,0))): pass
            B=len(V)
            for i,j in((-1,-1),(1,-1),(1,1),(-1,1)): v=np.zeros(3);v[a]=s*t[a];v[p]=i*(t[p]-b);v[q]=j*(t[q]-b);V.append(c+R@v);C.append(hx(cs[0] if (a==2) else cs[1]))
            F.append((B,B+1,B+2,B+3)[::s])
    for a,p,q in ax:   # biseles
        for s1 in(1,-1):
            for s2 in(1,-1):
                B=len(V)
                for e,(i,j) in((-1,(0,b)),(1,(0,b)),(1,(b,0)),(-1,(b,0))): v=np.zeros(3);v[q]=e*(t[q]-b);v[a]=s1*(t[a]-i);v[p]=s2*(t[p]-j);V.append(c+R@v);C.append(hx(cs[2]))
                F.append((B,B+1,B+2,B+3))
    V=np.array(V);N=[np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]) for f in F];F=[f if n@(V[list(f)].mean(0)-c)>0 else f[::-1] for f,n in zip(F,N)];return V,F,np.array(C)
def plano_(c,R,x0,x1,y0,y1,co,z=0.): return np.array([c+R@V3(a,b,z) for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]),[(0,1,2,3)],np.tile(hx(co),(4,1))
# ------------------------------------------------ cabeza: disco, galleta con la cara, funda y aguja
RD,RG,DC=.172,.108,(0.,-.040,.178)
def dis(x,z,o=0.): r=np.hypot(x,z);return E(DC[0]+x,DC[1]-o+.10*r*r,DC[2]+z)      # plano del disco, un pelo abombado
def cara(col):
    TA=lib.TA;CFG['O']=CFG['O']+[0,-.004,-.004];cabk(KC);G=[]
    P=[(0,.0110),(RG*.9,.0110),(RD-.006,.0095),(RD,.004),(RD,-.004),(RD-.006,-.0095),(0,-.0110)];nq=72;V=[];
    for r,h in P:
        for a in np.linspace(0,2*pi,nq,endpoint=False): V.append(dis(sin(a)*r,cos(a)*r,h))
    V=np.array(V);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(len(P)-1) for j in range(nq)];F=F if nrm(V,F)[nq+3][1]<0 else [q[::-1] for q in F];pon('Disco',V,F,hx(NE),'tela','head',imp=JUSTO)
    pistas={0,6,11,17}
    def surco(at):
        def c(i,j):
            q=(j+.5)/96*2*pi+.045*((i*7)%3-1);k=max(cos(2*(q-(.80 if at else .78))),0)**7;k2=max(cos(2*(q-(1.16))),0)**16
            if i in pistas: return '#5a4e9a' if k>.25 else '#2e2852'
            if k>.80: return '#e8e2ff' if (i+j)%5==0 else '#a596ee'
            if k>.50: return '#7a68cc'
            if k>.22: return '#4c4090' if i%2 else '#5a4ca4'
            if k2>.45: return '#2c8a96' if i%2 else '#3aa8b0'
            return NE if i%2 else N2
        return c
    g=lambda o:(lambda u,v:(lambda r,a:dis(sin(a)*r,cos(a)*r,o))(RG*.97+(RD-.005-RG*.97)*v,u*2*pi));pon('Surcos',*une([mosaico(g(.0122),96,18,surco(0),(0,-1,0)),mosaico(g(-.0122),96,18,surco(1),(0,1,0))]),'tela','head',imp=JUSTO)
    pon('Filo',*tub([dis(sin(a)*RD,cos(a)*RD) for a in np.linspace(0,2*pi,73)],.0042,6,cap=False),CY,'luz','head',imp=JUSTO)
    # galleta: aro coral, hilo crema y campo con la cara del atlas
    L=lambda r0,r1,o0,o1,c:mosaico(lambda u,v:(lambda r,a:dis(sin(a)*r,cos(a)*r,o0+(o1-o0)*v))(r0+(r1-r0)*v,u*2*pi),64,1,lambda i,j:c,(0,-1,0))
    G=[L(RG-.001,RG,.0165,.011,C2),L(RG-.013,RG-.001,.0180,.0165,CO),L(RG-.017,RG-.013,.0186,.0180,CR),L(RG-.020,RG-.017,.0192,.0186,C2)]
    for a in np.linspace(-1.0,1.0,15): G.append(plano_(dis(sin(a)*(RG-.007),cos(a)*(RG-.007),.0186),np.stack([V3(cos(a),0,-sin(a)),V3(sin(a),0,cos(a)),V3(0,-1,0)],1),-.0022,.0022,-.0030,.0030,CR)) if int(a*50)%4 else None
    pon('Galleta',*une(G),'tela','head',imp=JUSTO);RF=RG-.0185;He=.335;R_=[0,.2,.4,.6,.8,.92,1.];nq=56;Q=np.linspace(0,2*pi,nq,endpoint=False);V=[];U=[]
    for r in R_:
        for a in Q: x,z=sin(a)*RF*max(r,.003),cos(a)*RF*max(r,.003);V.append(dis(x,z,.0190+.0150*(1-r*r)));U.append((.5+x/He,.352+z/He))
    V=np.array(V);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(len(R_)-1) for j in range(nq)];F=F if nrm(V,F)[:,1].mean()<0 else [q[::-1] for q in F];c0,k=CFG['cab'];W=(V-c0)*k+c0-[0,0,CFG['off']];TA.mete('cabeza',W,F,np.tile(hx('#ffd878'),(len(W),1)),'cara',TA.hw(W),uv=np.array(U));TA.OB[-1]['fj']=True
    TA.caraw(piel='#ffd878',ojo=('#7a1c2c','#ff5a3c','#ffc070'),ew=TA.EW*.98,eh=TA.EH*1.02,R=.076,ab=.72,baja=.72,inc=.026,sinnariz=1,ceja='#2a1f4c',cg=.026,cy=.545,cx=.066,cl=.205,ct=-.014,ca=.046,casi=1.5,rubor=.42,rub='#ff7a50',lb=0,bw=.172,by=.160,bs='sonrisa',boca1='#3a1630',pest=0,tinta='#1c1434',linea='#c0783c',pliegue='#d08a48')
    c=dis(0,-.008,.0335);pon('Espiga',*une([torno(c,[(.0125,-.004),(.0125,.001),(.0092,.003),(.0065,.0035)],FRONTAL,16,cols=[P2,PL,PL,P2]),torno(c,[(.0062,.0),(.0062,.012),(.0045,.0155),(0,.0170)],FRONTAL,12,cols=[P2,PL,P3,P3])]),'metal','head',imp=JUSTO)
def funda(col):
    """la carpeta del disco: portada de rayos por delante, lista de temas por detras, y el sobre blanco asomando"""
    c=E(-.004,.012,.196);R=FRONTAL@rot(0,0,9);k=.166;G=[caja_(c,(k,k,.0115),R,(VI,V2,CR),.0035)];X=lambda a,b,o:c+R@V3(a,b,o);S=[]
    def pol(x0,x1): return x0
    n=32
    for i in range(n):   # rayos de portada recortados al cuadrado
        a0,a1=2*pi*i/n,2*pi*(i+1)/n;f=lambda a,m=k-.006:m/max(abs(sin(a)),abs(cos(a)));r=.060;P=[(sin(a0)*r,cos(a0)*r),(sin(a1)*r,cos(a1)*r),(sin(a1)*f(a1),cos(a1)*f(a1)),(sin(a0)*f(a0),cos(a0)*f(a0))];V=np.array([X(a,b,.0123) for a,b in P]);S.append((V,[(0,1,2,3)[::-1]] if np.cross(V[1]-V[0],V[2]-V[0])@R[:,2]<0 else [(0,1,2,3)],np.tile(hx([CO,AM,TU,AM][i%4]),(4,1))))
    Rb=R@rot(0,180,0);Y=lambda a,b:c+Rb@V3(a,b,.0123);b_=lambda x0,x1,y0,y1,co,z=.0123:S.append(plano_(c,Rb,x0,x1,y0,y1,co,z))
    b_(-.150,.150,.112,.150,CO);b_(-.150,.150,.100,.108,AM);b_(-.150,-.030,-.150,.090,V2)
    for i in range(6): y=.074-.034*i;b_(-.010,.004,y-.008,y+.008,[TU,AM][i%2]);b_(.016,.016+.115-.022*((i*5)%4),y-.005,y+.005,CR)
    for i,x in enumerate(np.linspace(-.138,-.044,9)): b_(x,x+.0045+.003*(i%2),-.140,-.104,CR,.0127)
    A=[Y(-.090+cos(t)*.044,.010+sin(t)*.044) for t in np.linspace(0,2*pi,28,endpoint=False)];S.append((np.array(A)+Rb[:,2]*.0008,[tuple(range(28)) if np.cross(A[1]-A[0],A[2]-A[0])@Rb[:,2]>0 else tuple(range(28))[::-1]],np.tile(hx(CO),(28,1))));A=[Y(-.090+cos(t)*.017,.010+sin(t)*.017) for t in np.linspace(0,2*pi,18,endpoint=False)];S.append((np.array(A)+Rb[:,2]*.0014,[tuple(range(18)) if np.cross(A[1]-A[0],A[2]-A[0])@Rb[:,2]>0 else tuple(range(18))[::-1]],np.tile(hx(CR),(18,1))))
    G.append(caja_(E(.012,-.006,.206),(.158,.158,.0035),FRONTAL@rot(0,0,-3),('#fffaf0','#e8dcc8','#ffffff'),.0015));pon('Funda',*une(G),'tela','head',imp=JUSTO);pon('Portada',*une(S),'tela','head',imp=JUSTO)
    # casquillo que une funda y cuello, con dial de volumen
    h=E(0,.028,.100);G=[(*bola(h,(.060,.032,.058),14,20),PA)];d=h+[0,.031,.006];G+=[torno(d,[(.040,-.006),(.040,.004),(.036,.009),(0,.010)],TRASERO,24,cols=[P2,PL,PL,PL]),torno(d,[(.022,.008),(.021,.020),(.017,.023),(0,.0235)],TRASERO,18,cols=[N2,N2,N3,N3]),(*tub([d+[.004,.023,.004],d+[.013,.0235,.015]],.0022,5),CO)];pon('Dial',*une(G),'coraza','head',imp=JUSTO)
    # brazo con la aguja puesta
    p=E(.146,-.030,.318);G=[torno(p,[(.030,-.020),(.030,.006),(.026,.012),(.014,.014),(.013,.030),(.009,.034),(0,.035)],FRONTAL,20,cols=[N3,N2,PL,P2,PL,P3,P3])];a=p+[0,-.026,0];Q=[a+[-.012,0,.034],a,a+[.012,0,-.050],E(.168,-.064,.190),E(.150,-.064,.142),E(.131,-.063,.122)];G+=[(*tub(spl(Q,24),.0052,8),PL),torno(a+[-.010,0,.030],[(0,-.012),(.0130,-.011),(.0130,.013),(0,.014)],base(V3(-.33,0,1)),14,cols=[P2,P2,PL,PL])];x=nor(Q[-1]-Q[-2]);yv=nor(np.cross(V3(0,-1,0),x));RR=np.stack([yv,x,nor(np.cross(yv,x))],1);G.append(caja_(Q[-1]+x*.012,(.0085,.0165,.0050),RR,(CO,C2,C3),.0018));G.append((*tub([Q[-1]+x*.022,Q[-1]+x*.024+[0,.012,0]],[.0030,.0006],5),P3));pon('Aguja',*une(G),'metal','head',imp=JUSTO)
GESTOS=lambda:dict(man=E(0,-.020,.092),par=E(0,-.06,.16))
# ------------------------------------------------ chandal
SEC=((1.0,.150,.090,.004,.070),(.80,.166,.112,-.004,.090),(.55,.150,.110,-.004,.085),(.30,.142,.106,0,.085),(.06,.138,.108,0,.090))
def torso(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;v=Vol((-.29,y-.22,zc-.13),(.29,y+.20,z1+.12),.0048)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.055)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.05,y+.002,z1+.002),a+[-s*.026,0,.002]],[.050,.052]),.045)
    SUP,RAD=medidas_v(v,y,zc,L);V,F=v.malla();N=nrm(V,F);t=(V[:,2]-zc)/L;ax=np.abs(V[:,0]);cen=((V[:,1]<y-.01)&(ax<.004+.24*np.clip(t-.70,0,1))&(t>.70))|((V[:,2]>z1+.028)&(ax<.072));H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05);C=tono(N,CS,CR);C[cen]=tono(N,NE,N3)[cen];V=V+N*(.010*~cen)[:,None];lados(V,F,cen,'Camiseta','Torso',C,'tela','tela',H,N3,CR);cuello(.0520,.0470,PA,PB,nuez=1,musc=.8,trap=.064)
    # cuerpo a bloques: franjas en uve que rodean el tronco, abombado y con goma en la cintura
    ex=lambda V:(V-[0,y,0])*[1,1,0];uve=lambda q:.110*abs(((q/pi+1)%2)-1)      # sube hacia el frente
    def f(u,w,o=0.): q=2*pi*u;zz=.02+.585*w+uve(q)*w*1.1;b=.0205+.018*np.exp(-((w-.17)/.13)**2)*(1+.22*sin(q*9+1))+.004*sin(q*5+w*9);return RAD(q,zc+L*zz,b+o)
    ed=[0,.30,.325,.52,.60,.66,.94,1.];W,iw=tr(ed,[4,1,2,1,1,3,1]);V,F,_,q=m3(f,np.linspace(0,1,61),W,ex);G=[(V,F,np.array([hx(c) for c in(TU,CR,VI,CO,AM,TU,V2)])[np.array(iw)[q]])]
    nR=60;gom=[]
    for i in range(nR): u=i/nR;q=2*pi*u;o=V3(sin(q),-cos(q),0);p=RAD(q,zc+L*.045,.0215);gom.append((*tub([p+[0,0,.018],p-[0,0,.026]],.0082,5),[V2,'#54349c'][i%2]))
    pon('Bloques',*une(G),'tela',H,imp=JUSTO);pon('Goma',*une(gom),'tela',{'root':.55,'spine05':.45},imp=JUSTO)
    # solapas del cuello abierto, cremallera y parche
    G=[];M=[];ez=lambda V:np.tile([0,-1.,0],(len(V),1))
    for s in(1,-1):
        g=lambda u,w:SUP(s*(.004+.24*max(0,.985-.285*u-.70)+w*(.046-.026*u)),.985-.285*u,.0155+.008*sin(pi*w));W,iw=tr([0,.16,.82,1.],[1,2,1]);V,F,_,q=m3(g,np.linspace(0,1,9),W,ez);G.append((V,F,np.array([hx(c) for c in(CR,CO,V2)])[np.array(iw)[q]]))
    for h in np.linspace(.105,.70,20):
        qz=lambda h:SUP(0,h,0)
        w_=(h-.02)/(.585+.110*1.1);p=f(0.,min(1,w_),.0035) if h<.69 else SUP(0,h,.018);M.append((*bola(p,(.0068,.0030,.0042),4,8),AM if len(M)%2 else A2))
    p=f(0.,.93,.008);M+=[(*aro(p-[0,.003,.010],FRONTAL,.0090,.0026,12,5),AM),(*tub([p-[0,.004,.018],p-[0,.005,.042]],[.0045,.0060],6),AM)];pon('SolapasV',*une(G),'tela',H,imp=JUSTO);pon('Cremallera',*une(M),'metal',H,imp=JUSTO)
    p=SUP(.098,.86,.0135);o=nor(V3(.28,-1,.25));x,yy,o=ejesN(o);RR=np.stack([x,yy,o],1);G=[torno(p,[(.0275,-.004),(.0275,.002),(.0250,.004),(0,.0045)],RR,24,cols=[NE,NE,N3,N2]),torno(p+o*.0045,[(.0115,.0),(.0110,.0014),(0,.0016)],RR,18,cols=[CO,CO,CO]),torno(p+o*.0062,[(.0030,.0),(0,.0004)],RR,10,cols=[CR,CR]),(*aro(p+o*.0042,RR,.0190,.0012,24,4),V3_)];pon('Parche',*une(G),'coraza',H,imp=JUSTO)
    # cadena con el adaptador de 45
    P=spl([V3(-.070,y-.030,z1+.044),SUP(-.054,.93,.012),SUP(-.022,.80,.012),SUP(0,.765,.013),SUP(.022,.80,.012),SUP(.054,.93,.012),V3(.070,y-.030,z1+.044)],25);G=[(*bola(q,(.0062,)*3,5,8),[AM,'#ffe59a'][i%2]) for i,q in enumerate(P)];c=P[12]-[0,.004,.030];RR=FRONTAL;G.append((*aro(c,RR,.0205,.0044,22,6),AM));G+=[(*tub([c,c+RR[:,0]*sin(a)*.013+RR[:,1]*cos(a)*.013,c+RR[:,0]*sin(a+.5)*.020+RR[:,1]*cos(a+.5)*.020],[.0042,.0048,.0040],6),AM) for a in(0,2.09,4.19)]+[(*aro(c,RR,.0062,.0032,12,5),AM)];pon('Adaptador',*une(G),'metal',H,imp=JUSTO)
def cascos(col):
    """cascos al cuello: diadema acolchada por detras y dos copas grandes sobre las claviculas"""
    y,zc,L=medidas();z1=zc+L;G=[];Z=[];D=[]
    for s in(1,-1): D.append(V3(s*.112,y-.072,z1+.036))
    P=spl([D[1]+[0,.02,.02],V3(-.135,y+.020,z1+.066),V3(-.090,y+.100,z1+.082),V3(0,y+.130,z1+.088),V3(.090,y+.100,z1+.082),V3(.135,y+.020,z1+.066),D[0]+[0,.02,.02]],48);T,I=tr([0,.16,.20,.80,.84,1.],[3,1,12,1,3],.004);Q=np.stack([np.interp(T,np.linspace(0,1,48),P[:,k]) for k in range(3)],1);r=[.0098 if i in(0,4) else .0125 if i in(1,3) else .0195 for i in I];V,F=tub(Q,r,10);G.append((V,F,np.repeat(np.array([hx([PL,AM,CO,AM,PL][i]) for i in I]),10,0)))
    G+=[(*tub([P[k]+[0,0,-.0],P[k]+(P[k+1]-P[k])*.25],.0208,10),C2) for k in(14,19,24,29,34)]
    for s,c in zip((1,-1),D):
        o=nor(V3(s*.50,-.80,.42));R=base(o);G+=[torno(c,[(.046,-.030),(.056,-.024),(.058,-.010),(.050,-.004)],R,26,cols=[N3,N2,N2,N3]),torno(c,[(.052,-.006),(.054,.012),(.049,.022),(.040,.026),(.038,.022),(0,.022)],R,26,cols=[C2,CO,CO,C3,C2,C2]),torno(c+o*.022,[(.0270,.0),(.0265,.006),(.020,.0085),(0,.009)],R,22,cols=[NE,NE,N3,N2])];Z+=[(*aro(c+o*.0245,R,.0330,.0042,26,6),CY),torno(c+o*.031,[(.0095,.0),(.0085,.002),(0,.0025)],R,14,cols=[CY,CY,'#ffffff'])];x,yy,_=ejesN(o)
        G.append((*tub(spl([c+x*.056-o*.004,c+x*.062+yy*.02+o*.004,c+[0,.026,.054]],8),.0070,6),PL))
    pon('Cascos',*une(G),'coraza',{'spine01':1.},imp=JUSTO);pon('CascosL',*une(Z),'luz',{'spine01':1.},imp=JUSTO)
    p=D[1]+[-.010,-.012,-.050];q=[p,p+[-.02,-.03,-.10],p+[.0,-.02,-.22],p+[-.03,.0,-.33]];W=cadena('cabl','spine01',spl(q,6),r=.022,g=5,k=12,kf=.6,d=.88,c=70);S=spl(q,200);t=np.linspace(0,1,200);T=nor(np.gradient(S,axis=0));ax=np.array([base(d)[:,:2] for d in T]);am=.0105*ss(.02,.12,t)*ss(1.,.86,t);S=S+ax[:,:,0]*(np.cos(t*2*pi*19)*am)[:,None]+ax[:,:,1]*(np.sin(t*2*pi*19)*am)[:,None];pon('Cable',*une([(*tub(S,.0034,4),AM),(*tub([q[-1],q[-1]+[-.004,0,-.022],q[-1]+[-.008,0,-.040]],[.0075,.0065,.0025],7),PL)]),'cuero',W,imp=JUSTO)
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);d=nor(w-b)
        ed=[0,.10,.20,.26,.32,.40,.46,.52,.60,.635,.69,.74,.79,.84,.90,1.];cs=[CR,CR,CO,AM,*[TU]*4,CR,*[VI]*5,V2] if s>0 else [CR,CR,TU,AM,*[CO]*4,CR,*[VI]*5,V2]
        manga_(n,s,[.062,.074,.072,.066,.064,.070,.066,.044],ed,cs,fin=.90,dentro=V2,cae=.004,nu=37,pliegue=.055,np_=5,mez=.86)
        B1=base(d);Lf=np.linalg.norm(w-b);G=[]
        for i in range(26): q=2*pi*i/26;o=B1[:,0]*cos(q)+B1[:,1]*sin(q);G.append((*tub([b+d*Lf*.86+o*.0400,b+d*Lf*1.00+o*.0385],.0056,4),[V2,'#54349c'][i%2]))
        pon('Puno.'+n,*une(G),'tela',{U[3]:.7,'wrist.'+n:.3},imp=JUSTO)
        DE=mano(n,.0142,lambda V,N:tono(N,PA,PB),'piel',(.0290,.0225),h=.0028);G=[]
        k3=DE[2][0];k2=DE[1][0];k5=DE[4][0];dd=nor(k3-w);kk=nor((k5-k2)-dd*((k5-k2)@dd));nn=nor(np.cross(dd,kk));nn=nn if nn@(DE[2][3]-DE[2][0])<0 else -nn;g=lambda u,t,o:w*.55+k3*.45+kk*(u-.5)*.060+dd*(t-.40)*.056+nn*(.0235+o-.012*(2*u-1)**2);G.append(placa_c(g,0.,.0050,CO,C2,lambda V:np.tile(nn,(len(V),1)),2,2,.14));c=g(.5,.5,.0062);RR=np.stack([kk,dd,nn],1);G+=lamina([(-.0085,-.010),(-.0085,.010),(.0110,0)] if s>0 else [(-.010,-.009),(-.010,.009),(.010,.009),(.010,-.009)],c,RR,.0018,CR,None)
        for k,D in enumerate(DE):
            e_=nor(D[1]-D[0]);p=D[0]+(D[1]-D[0])*.62;G.append((*aro(p,base(e_),.0150*(1.10 if k==0 else 1),.0042,16,6),CO if k%2 else C2)) if 0 else None
        pon('Mitones.'+n,*une(G),'cuero','wrist.'+n,imp=JUSTO)
        for k in(1,3): D=DE[k];p=D[0]+(D[1]-D[0])*.55;pon(f'Anillo{k}.{n}',*une([(*aro(p,base(nor(D[1]-D[0])),.0152,.0042,18,6),AM)]),'metal',f'finger{k+1}-1.{n}',imp=JUSTO)
def piernas(col):
    y,zc,L=medidas();pantalon(pal(V2,V2,VI,VI,VI),[.062,.072,.066],.40,lambda V,N,C:tono(N,V2,VI),'tela',0.,46,.055,n='Pelvis')
    for s,n in LA:
        h,k,t,U=ejesp(n);P=spl([h+[0,0,.055],h+(k-h)*.5+[s*.004,0,0],k+[s*.004,0,.0],k+(t-k)*.5+[s*.003,.004,0],t+[0,.002,.052]],60)
        def f(q,v,o=0.): x_=np.clip(v,0,1)*59;i=min(58,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(v,[0,.12,.32,.52,.74,.90,.965,1.],[.070,.092,.090,.079,.086,.088,.066,.050])*(1+.030*sin(q*4+v*22)+.018*sin(q*7-v*13))+o;return V3(c[0]+s*cos(q)*r,c[1]+sin(q)*r,c[2])
        ex=lambda V:(V-[P[30][0],P[30][1],0])*[1,1,0];Q=[0,.055,.075,.115,.135,1.];Uu,iu=tr([-.095,-.055,-.030,.030,.055,.095,.905],[1,1,1,1,1,22],.0006);W,iw=tr([0,.56,.60,.645,.66,1.],[9,1,1,1,7]);V,F,p,q=m3(lambda u,v:f(2*pi*u,v),Uu,W,ex);iu,iw=np.array(iu),np.array(iw)
        def cc(a,b):
            if a in(0,4): return CR
            if a in(1,3): return CO
            if a==2: return AM
            return [VI,CO,AM,CR,TU][b]
        G=[(V,F,np.array([hx(cc(iu[a],iw[b])) for a,b in zip(p,q)]))]
        for i in range(24): q=2*pi*i/24;G.append((*tub([f(q,.975,-.004),t+V3(cos(q)*.046,sin(q)*.046+.002,.034)],.0066,4),[V2,'#54349c'][i%2]))
        pon('Pantalon.'+n,*une(G),'tela',cerca(U,.05),imp=JUSTO)
        zapato(n,s)
def zapato(n,s):
    """zapatilla alta de suela gorda"""
    h,k,t,L=ejesp(n);f0=hue('foot.'+n,0);x0,y0=f0[0],f0[1];HF=cerca([L[3],'foot.'+n],.03);v=Vol((x0-.10,y0-.225,-.01),(x0+.10,y0+.13,f0[2]+.10),.0046);v.mas(v.tubo([t+[0,.012,.040],f0+[0,.012,.02],V3(x0,y0+.010,.062)],[.050,.050,.054]));v.mas(v.ell((x0,y0-.030,.062),(.050,.092,.050)),.03);v.mas(v.ell((x0+s*.004,y0-.120,.056),(.056,.078,.042)),.03);v.y(v.plano((0,0,.034),(0,0,-1)),.004);V,F=v.malla();N=nrm(V,F);C=tono(N,CS,CR);pt=V[:,1]<y0-.142;C[pt]=tono(N,T2,TU)[pt];ta=V[:,1]>y0+.034;C[ta]=tono(N,C2,CO)[ta];pon('Zapato.'+n,V,F,C,'cuero',HF)
    nq=40;Q=np.linspace(0,2*pi,nq+1);so=lambda q,z,o:V3(x0+s*.004*(cos(q)<0)+sin(q)*(.060+.006*max(0,-cos(q+pi)))+sin(q)*o,y0-.050-cos(q)*(.142+o),z);ed=[.0,.012,.022,.030,.046];G=[];ex=lambda V:(V-[x0,y0-.05,0])*[1,1,0];W,iw=tr([.002,.012,.024,.030,.048],1,.0004);V,F,_,q=m3(lambda u,z:so(2*pi*u,z,.006+.004*sin((z-.002)/.046*pi)),Q/(2*pi),W,ex);G.append((V,F,np.array([hx(c) for c in(CO,CR,TU,CR)])[np.array(iw)[q]]))
    for z,o,c in((.002,.006,C2),(.048,.004,CR)): V=np.array([so(q,z,o) for q in Q[:-1]]+[V3(x0,y0-.05,z)]);F=[(i,(i+1)%nq,nq) for i in range(nq)];w=1 if z>.01 else -1;F=F if nrm(V,F)[nq][2]*w>0 else [a[::-1] for a in F];G.append((V,F,hx(c)))
    pon('Suela.'+n,*une(G),'cuero','foot.'+n,imp=JUSTO);G=[];sup=lambda x,y_,o=0.:(lambda p:p if p is not None else V3(x,y_,.09))(corte(v,V3(x,y_,.24),V3(x,y_,.03)))+[0,0,o]
    le=[V3(x0+dx,y0-.052-.0*abs(dx),0) for dx in np.linspace(-.026,.026,5)]
    for i in range(5):   # cordones gordos
        y_=y0-.052-.0185*i;P=[sup(x0+dx,y_+.0045*(dx/.03)**2,.0035) for dx in np.linspace(-.034,.034,7)];G.append(rollo(P,.0072,[CY,'#ffffff'][i%2],7,12))
    fr=lambda x,z,o=0.:(lambda p:p if p is not None else V3(x,y0-.05,z))(corte(v,V3(x,y0-.22,z),V3(x,y0+.02,z)))+[0,-o,0]
    p=sup(x0,y0-.046,.012);G+=[rollo([p,p+[sg*.022,-.006,.012],p+[sg*.040,-.004,.002],p+[sg*.030,-.010,-.006],p],.0056,CY,6,14) for sg in(1,-1)]+[(*bola(p,(.009,.009,.008),6,9),'#ffffff')]
    lg=[t+[0,-.046,.030],t+[0,-.058,.062],t+[0,-.056,.084]];V,F=tub(spl(lg,8),lambda q:.030*(1-.25*q),10,up=(0,-1,.2),forma=lambda q:(1.,.30));G.append((V,F,CO));pon('Cordones.'+n,*une(G),'tela',HF,imp=JUSTO);o=V3(s,0,0);p=corte(v,V3(x0+s*.15,y0+.008,f0[2]+.012),V3(x0,y0+.008,f0[2]+.012));p=p if p is not None else V3(x0+s*.05,y0,f0[2]);RR=base(nor(V3(s,0,.05)));pon('DiscoZ.'+n,*une([torno(p,[(.0245,-.004),(.0245,.003),(.022,.005),(0,.0055)],RR,22,cols=[NE,NE,N3,N2]),torno(p+RR[:,2]*.0055,[(.0100,.0),(.009,.0016),(0,.002)],RR,14,cols=[AM,AM,AM])]),'coraza',HF,imp=JUSTO)
def rinonera(col):
    y,zc,L=medidas();z=zc-L*.02;HC={'root':.7,'spine05':.3};G=[(*tub([V3(sin(a)*.171,y-cos(a)*.149,z+.010*sin(a)) for a in np.linspace(0,2*pi,49)],.0150,8,cap=False,forma=lambda q:(.36,1.)),NE)];q0=-.52;o=V3(sin(q0),-cos(q0),0);c=V3(sin(q0)*.171,y-cos(q0)*.149,z-.006)+o*.030;R=np.stack([V3(-o[1],o[0],0),V3(0,0,1),o],1);G+=[caja_(c,(.068,.040,.026),R,(AM,A2,'#ffe08a'),.010),(*tub([c+R@V3(x,.018,.0275) for x in(-.054,.054)],.0040,6),NE),(*tub([c+R@V3(.050,.018,.030),c+R@V3(.052,-.006,.033)],[.004,.0055],6),PL)]
    k=c+R@V3(-.012,.050,-.002);Rk=R@rot(0,0,8);G+=[caja_(k,(.040,.026,.0065),Rk,(CR,CS,'#ffffff'),.002),plano_(k,Rk,-.034,.034,-.004,.018,CO,.0070),plano_(k,Rk,-.022,.022,-.001,.010,NE,.0074)]+[torno(k+Rk@V3(x,.0045,.0074),[(.0052,.0),(.0045,.0010),(0,.0012)],Rk,10,cols=[CR,CR,CR]) for x in(-.013,.013)];pon('Rinonera',*une(G),'cuero',HC,imp=JUSTO)
def radio_(col):
    """radiocasete a la espalda, encendido"""
    y,zc,L=medidas();HS={'spine02':.75,'spine03':.25};c=V3(0,y+.210,zc+L*.52);R=np.stack([V3(-1,0,0),V3(0,0,1),V3(0,1,0)],1)@rot(-3,0,-7);w,h,d=.225,.118,.050;G=[caja_(c,(w,h,d),R,(N3,N2,V3_),.012)];Z=[];X=lambda a,b,o=d:c+R@V3(a,b,o);M=[]
    G.append(caja_(X(0,.075,d-.002),(w-.018,.030,.006),R,(CO,C2,C3),.003));G.append(caja_(X(0,-.030,d-.002),(.064,.058,.006),R,(PL,P2,P3),.003));G.append(caja_(X(0,-.022,d+.004),(.050,.028,.004),R,(NE,NE,N3),.002))
    for s in(1,-1):
        p=X(s*.142,-.030,d+.010);G+=[torno(p,[(.076,-.014),(.076,.008),(.069,.013),(.064,.010),(.064,-.009),(0,-.009)],R,32,cols=[AM,AM,'#ffe59a',A2,NE,NE]),torno(p,[(0,-.0085),(.0650,-.0085),(.0640,.009),(.050,.001),(.030,-.004),(0,-.004)],R,32,cols=[NE,NE,V3_,N3,N2,NE]),(*bola(p+R[:,2]*.0,(.024,.024,.013),8,18,R),CO),torno(p,[(.0,.0132),(.008,.0130),(.009,.011)],R,12,cols=[CR,CR,CR])];G+=[(*aro(p+R[:,2]*(.0035-.0010*i),R,.056-.010*i,.0020,28,4),V3_) for i in(0,1)];G.append(torno(X(s*.022,-.022,d+.008),[(.0105,.0),(.0100,.003),(.0045,.0035),(.004,.001)],R,12,cols=[CR,CR,CR,NE]))
    for i in range(13):   # ecualizador
        n_=int(2+3.4*abs(sin(i*1.25+.6)))
        for j in range(5): x=-.108+.018*i;Z.append(plano_(X(x,.056+.0098*j,d+.0068),R,-.0070,.0070,-.0036,.0036,([CY,CY,AM,AM,'#ff4a6a'][j] if j<n_ else '#5a2030')))
    for i in range(5): G.append(caja_(X(-.044+.022*i,-.074,d+.006),(.0085,.0070,.005),R,([CO,PL,PL,PL,AM][i],P2,P3),.002))
    for x in(-.180,-.150,.150,.180): M.append(torno(X(x,.075,d+.004),[(.0110,.0),(.0105,.010),(.008,.012),(0,.0125)],R,14,cols=[P2,PL,P3,P3]))
    M.append((*tub(spl([X(-w+.03,h-.006,0),X(-w+.035,h+.040,0),X(-w+.07,h+.050,0),X(w-.07,h+.050,0),X(w-.035,h+.040,0),X(w-.03,h-.006,0)],22),.0110,8),PL));M+=[(*tub([X(w-.02,h-.01,-d*.5),X(w+.055,h+.24,-d*.5)],[.0040,.0026],6),PL),(*bola(X(w+.057,h+.247,-d*.5),(.0075,)*3,6,9),CO)]
    pon('Radio',*une(G),'coraza',HS,imp=JUSTO);pon('RadioL',*une(Z),'luz',HS,imp=JUSTO);pon('RadioM',*une(M),'metal',HS,imp=JUSTO)
    for s,n in LA:   # tirantes
        S=spl([X(-s*.10,h*.7,-d*.9),V3(s*.105,y+.085,zc+L*1.02),V3(s*.118,y+.010,zc+L*1.155),SUP(s*.122,.92,.018),SUP(s*.128,.70,.022),SUP(s*.140,.52,.034),RAD(s*1.45,zc+L*.40,.034),RAD(s*2.3,zc+L*.34,.034),X(-s*.10,-h*.6,-d*.9)],34);pon('Tirante.'+n,*une([(*tub(S,.0150,8,up=(1,0,0),forma=lambda q:(.32,1.25)),CO)]),'cuero',cerca(TR+['clavicle.'+n,'shoulder01.'+n],.05),imp=JUSTO)
PARTES=[cara,funda,torso,cascos,brazos,rinonera,piernas,radio_]
