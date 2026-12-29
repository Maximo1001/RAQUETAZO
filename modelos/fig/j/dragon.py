# Ignivoro, rey de la Caldera, desde cero: un dragon que es una fragua. Lleva el horno en el pecho, los hombros son dos crateres que gotean lava, la corona se le ha
# fundido entre los cuernos, tiene melena y perilla de fuego, y en las munecas quedan los grilletes de quien quiso domarlo.
exec(open('/home/claude/fig/j/_comun.py').read());rg=np.random.default_rng(4)
R0_,R1_,R2_,R3_,R4_='#541430','#8e1c38','#c42a3a','#e84a38','#ff8048';CR,C2,C3,C4='#ffe6a8','#ffc466','#e8923e','#b0562c';BA,B2,B3,B4='#3c2a48','#271a34','#5c4468','#84688c';LV,L2,L3,L4='#ff7a18','#ffc02e','#fff2a0','#e63a1c';OR,ON,OC='#f6bc3a','#9c5a18','#ffeeb0';IV,I2,I3='#fff4dc','#e4c898','#a87a58';FE,F2,F3='#7c7692','#4a4460','#b8b4cc';NE='#1a0c1c'
KH=1.20;PH=A3(0,.02,.0);_pon=pon;CAB_=('cab','pu','pa','pb','ceR','ceL','man')
def pon(w,L,*a,_k=None,**k):
    if (isinstance(w,str) and w in CAB_) or _k: L=[((np.asarray(v,float)-PH)*KH+PH,f,c) for v,f,c in ([L] if isinstance(L,tuple) else L)]
    return _pon(w,L,*a,**k)
globals()['pon']=pon
def piel(V,N,C,base=R2_,cl=R3_,os=R1_):
    """tres tonos limpios segun la luz"""
    C=C.copy();m=np.abs(C-hx(base)).sum(1)<.10;n=N[:,1]*.75+N[:,2]*.25;C[m&(n>.42)]=hx(cl);C[m&(n<-.30)]=hx(os);return C
def tejas(f,ys,nq,qs,col,h,o=.05,sg=-1,an=.60,masc=None):
    """escamas grandes ordenadas por filas al tresbolillo: media clara y media oscura, con la punta levantada. f(q,y,o)"""
    V=[];C=[];F=[]
    for i,y in enumerate(ys):
        n=nq(y) if callable(nq) else nq;hh=(h(y) if callable(h) else h)*sg;dq=(qs[1]-qs[0])/n
        for j in range(n+(i%2)):
            q=qs[0]+dq*(j+(.5 if i%2==0 else 0));c=col(i,j,q,y)
            if c is None or (masc and not masc(q,y)): continue
            w=dq*an;r=f(q,y+hh*.40,o*1.25);p=f(q,y+hh,o*1.05);t=f(q,y-hh*.10,o*.2)
            for s,k in((-1,1.),(1,.78)): b=len(V);V+=[t,f(q+s*w,y,.004),f(q+s*w*.94,y+hh*.58,o*.75),p,r];C+=[hx(c)*k*.86,hx(c)*k*.86,hx(c)*k,hx(c)*k*1.04,hx(c)*k*1.08];F+=[(b,b+1,b+4),(b+1,b+2,b+4),(b+2,b+3,b+4)]
    V=np.array(V);ce=np.array([f(0,0,0)])*0;nn=normales(V,F);return V,F,np.clip(np.array(C),0,1)
def orienta(L,ce):
    """caras hacia fuera respecto a ce(V)"""
    V,F,C=L;G=[]
    for q in F: n=np.cross(V[q[1]]-V[q[0]],V[q[2]]-V[q[0]]);G.append(q if n@ce(V[list(q)].mean(0))>0 else q[::-1])
    return V,G,C
def placaB(f,q0,q1,y0,y1,h,nu=7,nv=7,forma=None,s=0,tonos=(BA,B2,B3)):
    """placa de basalto abombada de facetas sueltas, con canto claro. forma(u,v)->(u,v) deforma el contorno"""
    g=np.random.default_rng(s);T=g.random((nv,nu));k=lambda u,v:(max(0,1-abs(2*u-1)**5)*max(0,1-abs(2*v-1)**5))**.5
    def p(u,v):
        a,b=forma(u,v) if forma else (u,v);j=.10*np.sin(u*17+v*9+s)*(0<u<1)*(0<v<1);return f(q0+(q1-q0)*a,y0+(y1-y0)*b,.012+h*(k(u,v)*(1+j)))
    V,F,C=mosaico(p,nu,nv,lambda i,j:B3 if i in(0,nv-1) or j in(0,nu-1) else (tonos[0] if T[i,j]>.38 else tonos[1] if T[i,j]>.16 else tonos[2]));return V,F,C,p
def canto(p,r,c,n=9): L=[p(u,0) for u in np.linspace(0,1,n)]+[p(1,v) for v in np.linspace(0,1,n)[1:]]+[p(u,1) for u in np.linspace(1,0,n)[1:]]+[p(0,v) for v in np.linspace(1,0,n)[1:]];return tb(L,r,c,len(L),7,cap=False)
def aroJ(c,r,h,cs,ax=(0,1,0),e=(1,1),m=34,g=.03):
    n=len(cs);G=[];A_=np.linspace(0,PI2,m,endpoint=False);B=alinea([0,0,1],nor(np.asarray(ax,float)));ed=np.linspace(-h,h,n+1)
    for i,co in enumerate(cs):
        a,b=ed[i],ed[i+1];gg=g*(1.35 if i in(0,n-1) else 1.);V=np.array([[cos(q)*(r+dr)*e[0],sin(q)*(r+dr)*e[1],z] for z,dr in((a,0),(a,gg),(b,gg),(b,0)) for q in A_])@B.T+np.asarray(c,float);F=[(k*m+j,k*m+(j+1)%m,(k+1)*m+(j+1)%m,(k+1)*m+j) for k in range(3) for j in range(m)];G.append((V,saca(V,F),co))
    return G
def esquirla(a,c,r,up=(1,0,0),flat=.42,d=(0,0,0)):
    """espina de obsidiana con el filo al rojo"""
    a,c=A3(*a),A3(*c);return [pua(a,c,r,BA,d,k2=B4,flat=flat,up=up,n=10,m=8)],[pua(a+(c-a)*.02,a+(c-a)*1.10,r*.62,LV,A3(*d)*1.3+A3(0,0,0),k2=L3,flat=flat*2.6 if flat<.4 else 1.15,up=up,n=10,m=6)] 
# ---- tronco
yk=[-.62,-.35,0.,.35,.62,.92,1.16,1.32,1.46];Wy=lambda y:np.interp(y,yk,[.86,.92,.88,.78,.76,.86,.90,.76,.40]);Zf=lambda y:np.interp(y,yk,[.66,.72,.68,.60,.60,.66,.58,.46,.30]);Zb=lambda y:np.interp(y,yk,[.96,.94,.86,.74,.66,.60,.52,.46,.32])
def fT(q,y,o=0.): c=cos(q);s=sin(q);k=(abs(s)**2.4+abs(c)**2.4)**(-1/2.4);return A3(s*k*(Wy(y)+o),y,c*k*((Zf(y) if c>0 else Zb(y))+o))
fx=lambda x,y,o=0.:fT(np.arcsin(np.clip(x/(Wy(y)*1.12),-.95,.95))*1.0,y,o)
rad_=lambda V:V*[1,0,1];pon(COL,[mosaico(lambda u,v:fT(u*PI2,-.64+2.10*v),44,18,lambda i,j:C4 if (j<4 or j>39) and i<17 else R1_ if (i+j)%2 else R0_,frente=rad_)],'plas',.2,'tronco',rad=.3,ao='tronco',cerrado=False)
ys=np.arange(1.36,-.60,-.118);ct=lambda i,j,q,y:(R3_ if (i*3+j*5)%7==0 else R2_ if (i+j)%3 else '#b0243a') if abs(((q+PI_)%PI2)-PI_)>.62 else None
pon(COL,[orienta(tejas(fT,ys,30,(0,PI2),ct,.185,.060),lambda c:c*[1,0,1])],'brillo',.45,'tejasT',ao='tronco',cerrado=False)
# vientre: placas de crisol, solapadas, con canto de oro
G=[]
for i in range(6):
    y=.375-.172*i;w=.44+.045*min(i,3);Q=np.linspace(-w,w,19);V=np.array([fT(q,y+dy+.075*(q/w)**2,o) for dy,o in((.150,-.01),(.105,.045),(.080,.056),(-.010,.108),(-.055,.112),(-.082,.085),(-.094,.02)) for q in Q]);F=[(k*19+j,k*19+j+1,(k+1)*19+j+1,(k+1)*19+j) for k in range(6) for j in range(18)];n0=normales(V,F);F=F if n0[:,2].mean()>0 else [q[::-1] for q in F]
    C=np.repeat(np.array([hx(C4),hx(C4),hx(C3),hx(C3),hx(C2),hx(CR),hx(C4)]),19,0);C[6*19:]=hx('#7a3428');G.append((V,F,C));G.append(tb([fT(q,y-.078+.075*(q/w)**2,.092) for q in Q],.014,ON,24,6,cap=False));G+=[el(fT(s*w*.90,y+.075,.095),[.026,.026,.026],OR,None,6,9) for s in(1,-1)]
pon(COL,G,'brillo',.55,'vientre',ao='tronco',cerrado=False)
# ---- el horno del pecho
yh,hw=.80,.300;arc=lambda a,k=1.:(sin(a)*hw*k,yh+(cos(a)*.300 if cos(a)>0 else max(-.215,cos(a)*.50))*k);X=lambda x,y,o:fx(x,y,o);A_=np.linspace(0,PI2,57);rq=np.random.default_rng(3);T=rq.random((26,24))
def fg(i,j):
    x=(j+.5)/24*2-1;h=(i+.5)/26;t=.86+.30*sin(j*1.35)+.18*sin(j*.7+1.)-h*1.5+.18*(T[i,j]-.5)-.25*abs(x);return L3 if t>.62 else L2 if t>.34 else LV if t>.04 else L4 if t>-.26 else '#8a1826' if t>-.5 else '#3a0c1c'
pon(COL,[mosaico(lambda u,v:X((2*u-1)*hw*.98,yh-.215+.50*v,.012) if (abs(2*u-1))**2.2+max(0,(v*.50-.215)/.30)**2.2<1.05 else X((2*u-1)*hw*.98*.92,min(yh-.215+.50*v,yh+.30*np.sqrt(max(0,1-(2*u-1)**2))),.012),24,26,fg)],'luz',0,'fuegoH',cerrado=False)
G=[tb([X(*arc(a,1.06),.055) for a in A_],.056,F2,80,10,cap=False),tb([X(*arc(a,1.06),.105) for a in A_],.026,OR,80,8,cap=False),tb([X(*arc(a,1.24),.055) for a in A_],.030,F2,80,8,cap=False)]
for x in(-.19,-.065,.065,.19): t=.300*np.sqrt(1-(x/hw)**2);G.append(tb([X(x,yh-.225,.06),X(x*1.04,yh-.05,.115),X(x*1.04,yh+.12,.115),X(x,yh+t,.06)],.021,FE,14,8))
G.append(tb([X(x,yh-.02,.130) for x in np.linspace(-.29,.29,9)],.018,F3,16,8));G+=[el(X(*arc(a,1.24),.085),[.024,.024,.024],OR,None,6,9) for a in np.linspace(0,PI2,19)[:-1]]
G+=[tb([X(x,yh-.262,.10) for x in np.linspace(-.34,.34,9)],lambda t,q:.050*(1+.0*t),F2,16,8),tb([X(x,yh-.238,.142) for x in np.linspace(-.33,.33,9)],.013,OR,16,7)];pon(COL,G,'plas',.55,'hornoM',ao='horno',rad=.10)
br=[piedra(X(x,yh-.185+.02*(i%2),.050),(.050,.036,.040),('#ff8a1e','#ffc93a','#d8341c','#fff2a0'),i) for i,x in enumerate(np.linspace(-.23,.23,7))];pon(COL,br,'luz',0,'brasas')
# sol de la Caldera sobre el arco
c=X(0,1.215,.095);G=[to(c,[(-.02,.088),(.012,.090),(.024,.070),(.030,.040),(.034,.0)],OR,(0,.25,1),24)]+[pua(c+A3(sin(a)*.082,cos(a)*.082,.0),c+A3(sin(a)*(.175 if i%2==0 else .135),cos(a)*(.175 if i%2==0 else .135),.02),.026,OR if i%2==0 else OC,n=6,m=6) for i,a in enumerate(np.linspace(0,PI2,17)[:-1])];pon(COL,G,'metal',None,'solC',ao='horno');pon(COL,[el(c+A3(0,.008,.036),[.046,.046,.026],LV,None,8,14),el(c+A3(0,.012,.050),[.026,.026,.018],L3,None,7,12)],'luz',0,'solL')
# ---- placas de basalto: pecho, costado; con la lava viva entre ellas
G=[];Z=[]
for s in(1,-1):
    for k,(q0,q1,y0,y1,h) in enumerate(((.50,1.30,.84,1.30,.120),(.62,1.42,.50,.80,.090),(.70,1.45,.18,.46,.080))):
        V,F,C,p=placaB(fT,s*q0,s*q1,y0,y1,h,7,6,lambda u,v,k=k:(u,v+(.16*(u-.5)*(1 if k==0 else -1.2))*1.0),k*3+(s>0));G.append(orienta((V,F,C),lambda c:c*[1,0,1]));Z.append(canto(lambda u,v,p=p:p(u,v),.017,LV))
pon(COL,G,'plas',.35,'basalto',ao='bas',cerrado=False,rad=.12);pon(COL,Z,'luz',0,'vetas',cerrado=False)
# ---- hombros crater
for s in(1,-1):
    o=A3(s*.70,1.33,-.10);ax=nor(A3(s*.42,1,-.04));B=np.stack([nor(np.cross(ax,(0,0,1))),ax,nor(np.cross(nor(np.cross(ax,(0,0,1))),ax))],1);T=rg.random((7,18));pr=lambda v:np.interp(v,[0,.25,.6,.88,1.],[.440,.375,.275,.215,.190]);hc=lambda v:-.10+.44*v
    f=lambda u,v:o+B@A3(sin(u*PI2)*pr(v)*(1+.09*((int(round(u*18))%2)*2-1)*(1-.5*v)),hc(v)+.025*sin(u*PI2*3+s)*v,cos(u*PI2)*pr(v)*(1+.09*((int(round(u*18))%2)*2-1)*(1-.5*v)))
    pon(COL,[mosaico(f,18,7,lambda i,j:B3 if T[i,j]>.80 or i==6 else BA if T[i,j]>.35 else B2,frente=lambda V:V-o),mosaico(lambda u,v:o+B@A3(sin(u*PI2)*(.190-.05*v),hc(1.)-.09*v,cos(u*PI2)*(.190-.05*v)),18,1,lambda i,j:L4,frente=lambda V:-(V-o)*[1,.0,1])],'plas',.3,'crater',ao='cra%d'%s,cerrado=False,rad=.12)
    Z=[to(o+ax*(hc(1.)-.075),[(-.02,.12),(0,.155),(.012,.10),(.016,0)],L2,ax,20),el(o+ax*(hc(1.)-.055)+B@A3(.03,0,.02),[.060,.030,.060],L3,None,7,12)]
    for i in range(7):
        u=(i*.143+.04*sin(i*3+s))%1;l=.30+.42*((i*.37)%1);P=[f(u+.010*sin(v*7+i),v)+nor(f(u,.5)-o-ax*.2)*.020 for v in np.linspace(1.,1.-l*1.25,7)];Z.append(tb(P,lambda t,q,i=i:(.034-.012*t+.018*np.exp(-((t-1)/.18)**2))*(1+.12*np.sin(t*9+i)),lambda t,q,v:np.where((t<.35)[:,None],hx(L2),np.where((np.cos(q)>.55)[:,None],hx(L2),hx(LV))),16,8,ax))
    pon(COL,Z,'luz',0,'lavaH')
# ---- lomo: obsidianas de filo encendido
G=[];Z=[]
for i in range(8):
    y=-.42+.235*i;l=.30+.24*sin(PI_*(i+.6)/8);b=fT(PI_,y,-.04);a,z=esquirla(b,b+A3(0,l*.62,-l),.120+.02*sin(PI_*i/7),(1,0,0),.40,(0,.03,-.05));G+=a;Z+=[pua(b+A3(0,-.055,0),b+A3(0,l*.62-.10,-l*.80),.050,LV,(0,.0,-.05),k2=L3,flat=.5,up=(1,0,0),n=9,m=6)]
    for s in(1,-1): b=fT(PI_+s*.32,y+.05,-.03);G+=esquirla(b,b+A3(s*.10,l*.36,-l*.52),.070,(1,0,0),.55)[0]
pon(COL,G,'plas',.55,'lomo',ao='tronco');pon(COL,Z,'luz',0,'lomoL')
# ---- patas
def pierna(s,q):
    e=Esc(.021);e.elip([s*.88,.02,.10],[.42,.54,.54],R2_,k=.06,R=giro(12,0,s*-7)).elip([s*.95,.24,.42],[.21,.21,.21],R2_,k=.10).cap([[s*.93,-.14,.16],[s*.98,-.38,.32],[s*.98,-.44,.60]],[.27,.21,.20],R2_,k=.08).elip([s*.98,-.46,.76],[.31,.13,.26],R2_,k=.06)
    for i in(-1,0,1): e.cap([[s*.98+i*.15,-.44,.84],[s*.98+i*.20,-.39,1.04],[s*.98+i*.21,-.47,1.17]],[.115,.108,.080],R2_,k=.04,n=8)
    V,F_,C,N=sdf(e,2600,None);C=piel(V,N,C);C[V[:,1]<-.51]=hx(C3);pon('e0',(V,F_,C),'brillo',.35,'pierna',ao='pier'+q,rad=.22)
    ce=A3(s*.88,.04,.10);R=giro(12,0,s*-7);el_=lambda a,b,o=0.:ce+R@(A3(s*cos(b)*cos(a)*(.42+o),sin(b)*(.54+o),cos(b)*sin(a)*(.54+o)));G=[orienta(tejas(el_,np.arange(1.05,-.62,-.215),lambda b:max(6,int(17*cos(b))),(-1.5,1.75),lambda i,j,a,b:(R3_ if (i*3+j*5)%7==0 else R2_ if (i+j)%3 else '#b0243a'),.33,.050),lambda c:c-ce)];pon('e0',G,'brillo',.45,'tejasP',ao='pier'+q,cerrado=False)
    # rodillera de basalto y garras
    fk=lambda a,b,o=0.:A3(s*.95,.24,.42)+A3(sin(a)*cos(b)*(.225+o),sin(b)*(.225+o),cos(a)*cos(b)*(.225+o));V,F,C,p=placaB(fk,-.80,.80,-.60,.80,.070,6,6,None,7);pon('e0',[orienta((V,F,C),lambda c:c-A3(s*.95,.24,.42))],'plas',.35,'rodilla',ao='pier'+q,cerrado=False);pon('e0',[canto(p,.016,LV)],'luz',0,'rodillaL');pon('e0',[pua([s*.95,.30,.66],[s*.98,.44,.95],.085,IV,(0,.02,.03),k2='#ffffff',n=10,anill=3)],'plas',.6,'rodillaP',ao='pier'+q)
    G=[pua([s*.98+i*.21,-.43,1.13],[s*.98+i*.24,-.575,1.45],.085,B2,(0,.085,.02),k2=B4,n=11,m=9) for i in(-1,0,1)]+[pua([s*.98-s*.30,-.43,.70],[s*.98-s*.44,-.56,.88],.062,B2,(0,.03,0),k2=B4)];pon('e0',G,'plas',.85,'garraP',ao='pier'+q)
    pon('e0',[aroJ([s*.98+i*.205,-.43,1.10],.082,.020,(OR,),(i*.1,-.25,1),(1,1),16,.016)[0] for i in(-1,0,1)],'metal',None,'anilloP',ao='pier'+q)
    G=[]
    for i in(-1,0,1): f3=lambda a,b,o=0.,i=i:A3(s*.98+i*(.15+.05*b),-.42+.05*sin(b*PI_)+cos(a)*(.115+o),.84+.20*b)+A3(sin(a)*(.115+o),0,0);G.append(orienta(tejas(f3,[.05,.42,.78],3,(-1.2,1.2),lambda i_,j,a,b:[R3_,R4_][(i_+j)%2],.42,.030,1),lambda c:A3(0,1,0)))
    pon('e0',G,'brillo',.45,'tejasD',ao='pier'+q,cerrado=False)
two(pierna)
# ---- cuello
Lc=1.15;TC=tab([.44,.38,.335,.305,.290,.300]);cw=cuer_('c');fC=lambda q,y,o=0.:A3(sin(q)*(TC(np.clip(y/Lc,0,1))+o),y,cos(q)*(TC(np.clip(y/Lc,0,1))+o))
pon(cw,[mosaico(lambda u,v:fC(u*PI2,Lc*v),32,20,lambda i,j:C3 if j<5 or j>26 else [R1_,R0_][(i+j)%2],frente=rad_)],'plas',.2,'cuello',L_=Lc,ao='cue',rad=.2,cerrado=False)
pon(cw,[orienta(tejas(fC,np.arange(1.13,.02,-.105),18,(0,PI2),lambda i,j,q,y:None if abs(((q+PI_)%PI2)-PI_)<.86 else (R3_ if (i*3+j*5)%7==0 else R2_ if (i+j)%3 else '#b0243a'),.165,.050),lambda c:c*[1,0,1])],'brillo',.45,'tejasC',L_=Lc,ao='cue',cerrado=False);G=[]
for i in range(8):
    y=.06+.138*i;Q=np.linspace(-.98,.98,15);V=np.array([fC(q,y+dy-.02*q*q,o) for dy,o in((.120,-.01),(.080,.026),(-.010,.070),(-.050,.060),(-.064,.0)) for q in Q]);F=[(k*15+j,k*15+j+1,(k+1)*15+j+1,(k+1)*15+j) for k in range(4) for j in range(14)];n0=normales(V,F);F=F if n0[:,2].mean()>0 else [q[::-1] for q in F];G+=[(V,F,np.repeat(np.array([hx(C4),hx(C3),hx(C2),hx(CR),hx('#7a3428')]),15,0)),tb([fC(q,y-.050-.02*q*q,.060) for q in Q],.011,ON,18,6,cap=False)]
pon(cw,G,'brillo',.55,'gola',L_=Lc,ao='cue',cerrado=False);G=[];Z=[]
for i in range(7): y=.08+.155*i;r=TC(y/Lc);G+=esquirla([0,y,-r*.85],[0,y+.16,-r-.34+.018*i],.095,(1,0,0),.42,(0,.03,-.03))[0];Z.append(pua([0,y-.045,-r*.9],[0,y+.075,-r-.24+.018*i],.042,LV,(0,.0,-.03),k2=L3,flat=.5,up=(1,0,0),n=8,m=6))
pon(cw,G,'plas',.55,'crestaC',L_=Lc,ao='cue');pon(cw,Z,'luz',0,'crestaCL',L_=Lc)
# argolla de hierro con cadena rota
G=aroJ((0,.30,.0),.385,.060,(F2,FE,F2),(0,1,0),(1,1),36,.035)+[el(fC(a,.30,.085),[.028,.028,.028],F3,None,6,9) for a in np.linspace(0,PI2,13)[:-1]]
def eslabon(c,R,k=.075,g=.022,c1=FE): return tb([np.asarray(c)+R@A3(sin(a)*k*.62,cos(a)*k,0) for a in np.linspace(0,PI2,17)],g,c1,20,8,cap=False)
for i in range(4): G.append(eslabon(A3(.16+.012*i,.215-.118*i,.425+.012*i),giro(0,90*(i%2)+20,8*(i-1)),c1=[FE,F3][i%2]))
G.append(tb([[.196,-.26,.47],[.235,-.30,.48],[.232,-.36,.47],[.19,-.385,.465]],[.022,.022,.020,.004],F3,12,8));pon(cw,G,'metal',None,'argolla',L_=Lc,ao='arg')
# ---- cola con farol de brasa
Lq=2.9;TQ=tab([.46,.38,.30,.235,.18,.135,.10]);qw=cuer_('q');fQ=lambda q,y,o=0.:A3(sin(q)*(TQ(np.clip(y/Lq,0,1))+o),y,cos(q)*(TQ(np.clip(y/Lq,0,1))+o))
pon(qw,[mosaico(lambda u,v:fQ(u*PI2,Lq*v),20,34,lambda i,j:([C2,C3][i%2]) if j<3 or j>16 else [R1_,R0_][(i+j)%2],frente=rad_)],'plas',.2,'colaD',L_=Lq,ao='cola',rad=.2,cerrado=False)
pon(qw,[orienta(tejas(fQ,np.arange(.0,2.70,.125),lambda y:12 if y<1.4 else 9,(0,PI2),lambda i,j,q,y:None if abs(((q+PI_)%PI2)-PI_)<.85 else (R3_ if (i*3+j*5)%7==0 else R2_ if (i+j)%3 else '#b0243a'),lambda y:.20-.02*y,.042,1),lambda c:c*[1,0,1])],'brillo',.45,'tejasQ',L_=Lq,ao='cola',cerrado=False);G=[];Z=[]
for i,y in enumerate(np.arange(.12,2.70,.235)): r=TQ(y/Lq);l=.32-.065*y;G+=esquirla([0,y,-r*.85],[0,y+.12,-r-l],.100-.020*y,(1,0,0),.42,(0,.03,-.03))[0];Z.append(pua([0,y-.04,-r*.9],[0,y+.05,-r-l*.70],.044-.009*y,LV,(0,0,-.03),k2=L3,flat=.5,up=(1,0,0),n=8,m=6))
pon(qw,G,'plas',.5,'crestaQ',L_=Lq,ao='cola');pon(qw,Z,'luz',0,'crestaQL',L_=Lq)
c=A3(0,1.26,0);G=aroJ((0,1.0,0),.095,.045,(F2,OR,F2),(0,1,0),(1,1),20,.03)
for i in range(6): a=PI2*i/6;d=A3(cos(a),0,sin(a));G.append(tb([A3(0,1.02,0)+d*.09,c-A3(0,.10,0)+d*.225,c+A3(0,.06,0)+d*.245,c+A3(0,.24,0)+d*.13,c+A3(0,.30,0)+d*.155],lambda t,q:.036*(1-.75*t),[F2,FE][i%2],16,7))
G.append(tb([c+A3(cos(a)*.243,.0,sin(a)*.243) for a in np.linspace(0,PI2,29)],.018,OR,30,7,(0,1,0),False));pon('q9',G,'metal',None,'farol',ao='farol');pon('q9',[el(c,[.165,.165,.165],LV,None,12,18),el(c+A3(0,.03,.03),[.150,.150,.150],L2,None,10,16)]+[fuego([c+d*.05,c+d*.12+A3(0,.17,0),c+d*.05+A3(0,.33,0),c+d*.10+A3(0,.52-.05*i,0)],.085,8,14,(L3,L2,LV,L4,'#8a1a3a')) for i,d in enumerate((A3(1,0,0),A3(-.6,0,.8),A3(-.6,0,-.8)))],'luz',0,'farolL',cerrado=True)
# ---- cabeza
e=Esc(.0092);e.elip([0,.08,.04],[.305,.265,.310],R2_,k=.03).cap([[0,.05,.16],[0,.015,.44],[0,.000,.66]],[.265,.225,.205],R2_,k=.07,n=12,plano=((0,1,0),.84)).elip([0,.045,.70],[.200,.135,.150],R2_,k=.05).cap([[0,.21,.28],[0,.150,.48],[0,.135,.68]],[.080,.060,.055],R3_,k=.05)
for s in(1,-1):
    e.elip([s*.120,.115,.745],[.078,.066,.085],R2_,k=.035);e.elip([s*.130,.135,.835],[.036,.032,.040],NE,k=.008).resta();e.elip([s*.245,-.02,.16],[.125,.130,.19],R2_,k=.05);e.elip([s*.185,.195,.330],[.122,.116,.085],R1_,k=.014).resta();e.cap([[s*.275,-.075,.12],[s*.235,-.100,.44],[s*.190,-.095,.74]],[.046,.050,.046],C2,k=.022);e.cap([[s*.045,.310,.330],[s*.160,.345,.300],[s*.300,.290,.150]],[.050,.062,.050],BA,k=.022)
e.cap([[0,-.14,.1],[0,-.150,.70]],[.200,.140],NE,k=.02,plano=((0,1,0),.42)).resta();V,F_,C,N=sdf(e,7000,None,.009);C=piel(V,N,C);pon('cab',(V,F_,C),'brillo',.45,'craneoD',ao='cabeza',rad=.12)
def sup(x,y,o=.004): d=np.hypot(V[:,0]-x,V[:,1]-y)+(V[:,2]<.1)*9;i=np.argsort(d)[:5];return A3(x,y,V[i,2].max()+o)
kd=cKDTree(V[V[:,1]>-.02]);Va=V[V[:,1]>-.02];Na=N[V[:,1]>-.02]
def arriba(x,z,o=0.): m=np.argsort(np.hypot(Va[:,0]-x,Va[:,2]-z)-.4*Va[:,1])[:4];return A3(x,Va[m,1].max()+o,z)
# escamas grandes del hocico y la frente, y ascua en los ollares
ch=lambda a,b,o=0.:arriba(a,b,.004+o);pon('cab',[orienta(tejas(ch,[.66,.565,.47,.375],3,(-.115,.115),lambda i,j,a,b:[R3_,R4_][(i+j)%2],.135,.022,-1,.56),lambda c:A3(0,1,0))],'brillo',.5,'tejasH',ao='cabeza',cerrado=False)
pon('cab',[el([s*.130,.135,.822],[.028,.024,.022],LV,None,7,10) for s in(1,-1)],'luz',0,'ollar');G=[];K_=[]
# cuernos de rey: anillados, abiertos y hacia delante
for s in(1,-1):
    G.append(tb([[s*.17,.26,-.02],[s*.36,.44,-.16],[s*.62,.54,-.24],[s*.82,.70,-.18],[s*.86,.92,.02],[s*.76,1.04,.20]],lambda t,q:.135*(1-t)**.66*(1+.11*np.sin(t*62)*(t<.78))+.003,lambda t,a_,v:np.where((t>.86)[:,None],hx(B2),np.where((t>.78)[:,None],hx(I3),np.where((np.sin(t*62)<-.35)[:,None],hx(I3),np.where((np.cos(a_)>.1)[:,None],hx(IV),hx(I2))))),64,16));G.append(tb([[s*.28,.02,-.06],[s*.50,-.03,-.16],[s*.66,.06,-.20],[s*.72,.24,-.10]],lambda t,q:.080*(1-t)**.72*(1+.09*np.sin(t*42)*(t<.8))+.003,lambda t,a_,v:np.where((t>.84)[:,None],hx(B2),np.where((np.sin(t*42)<-.35)[:,None],hx(I3),hx(IV))),30,11))
    # agallas de escama: abanico de puas en la mejilla
    G+=[pua([s*.29,.17-.085*i,-.02-.02*i],[s*(.56-.03*abs(i-1)),.24-.20*i,-.30-.03*i],.056,[R3_,R4_][i%2],(0,.02,0),k2=L2,flat=.5,n=9) for i in range(4)]
    for i in range(8): x=s*(.222-i*.0095);z=.24+i*.075;l_=.070+(.120 if i==6 else .055 if i==2 else 0);K_.append(pua([x,-.105,z],[x*.97,-.105-l_,z+.016],.030 if i not in(2,6) else .042,'#fffaf0',(s*.010,0,0),k2='#ffffff',n=8,m=8))
G.append(pua([0,.150,.77],[0,.33,.85],.052,IV,(0,-.01,.06),k2=B2,anill=3,n=14,m=10));K_+=[pua([x,-.095,.80],[x,-.165,.815],.026,'#fffaf0',k2='#ffffff',n=7,m=7) for x in(-.09,-.03,.03,.09)]
pon('cab',G,'plas',.6,'cuernosD',ao='cabeza',rad=.12);pon('cab',K_,'plas',.8,'dientesS',ao='dient',rad=.05)
# cejas de basalto con filo de brasa
G=[];Z=[]
for s in(1,-1):
    P=[[s*.035,.292,.425],[s*.120,.352,.412],[s*.225,.392,.340],[s*.345,.395,.190]];G.append(tb(P,lambda t,q:0.018+.040*np.sin(PI_*np.clip(t*.80+.16,0,1)),lambda t,q,v:np.where((np.cos(q)>.2)[:,None],hx(B3),hx(BA)),18,10));G+=[pua([s*(.24+.055*i),.400,.32-.075*i],[s*(.32+.10*i),.475+.015*i,.24-.12*i],.040,BA,(0,.02,.02),k2=B4,n=9) for i in range(3)]
pon('cab',G,'plas',.35,'cejasD',ao='cabeza')
ojosJ((.185,.196,.335),(.120,.122,.098),dict(blanco='#fff0b0',iris='#ff7a14',iris2='#ffe04a',pup='#1a0a12',raja=1,parp=R1_,parp2=R2_,tam=.80,ab=.24,gira=16))
# corona fundida: aro que gotea entre los cuernos
cr=lambda a,y,o=0.:A3(sin(a)*(.300+o),.385+y+.045*cos(a)*-1,-.03+cos(a)*(.265+o));G=[];Q_=[];A_=np.linspace(0,PI2,61);G+=[tb([cr(a,0) for a in A_],.046,OR,62,10,(0,1,0),False),tb([cr(a,.045,.012) for a in A_],.018,OC,62,8,(0,1,0),False),tb([cr(a,-.045,.012) for a in A_],.018,ON,62,8,(0,1,0),False)]
for i in range(11):
    a=PI2*i/11;h=.30 if i%2==0 else .20;w=.250;b=[cr(a-w*1.0,.03),cr(a-w*.55,.03+h*.50,.02),cr(a,.03+h,.045),cr(a+w*.55,.03+h*.50,.02),cr(a+w,.03)];d=nor(A3(sin(a),0,cos(a)))*.016;V_=np.array([p+d for p in b]+[p-d for p in b]);F=[(0,1,2,3,4),(9,8,7,6,5)]+[(k,(k+1)%5,(k+1)%5+5,k+5) for k in range(5)];G+=[(V_,saca(V_,F),OR if i%2==0 else '#e09a28'),el(cr(a,.045+h,.048),[.026,.032,.026],OR,None,7,10)];Q_.append(el(cr(a,.0,.045),[.032,.034,.024],['#ff3a4a','#3ad8ff','#8aff6a'][i%3],giro(0,np.degrees(a)),7,10))
for i in range(9): a=PI2*i/9+.35;l=.09+.12*((i*.41)%1);G.append(tb([cr(a,-.03,.022),cr(a+.02,-.03-l*.5,.034),cr(a,-.03-l,.036)],lambda t,q:.022-.008*t+.014*np.exp(-((t-1)/.22)**2),OR,12,8))
pon('cab',G,'metal',None,'coronaD',ao='cor',rad=.08);pon('cab',Q_,'luz',0,'joyas')
# melena de fuego
L_=[]
for i,(x,y,z,dx,dy,dz,l,r) in enumerate(((0,.30,-.18,0,.55,-1,.62,.120),(.12,.24,-.20,.30,.34,-1,.60,.110),(-.12,.24,-.20,-.30,.34,-1,.60,.110),(.21,.10,-.18,.55,.05,-1,.52,.100),(-.21,.10,-.18,-.55,.05,-1,.52,.100),(.10,.04,-.24,.18,-.12,-1,.56,.100),(-.10,.04,-.24,-.18,-.12,-1,.56,.100))): b=A3(x,y,z);d=nor(A3(dx,dy,dz));L_.append(fuego([b,b+d*l*.36+A3(0,.04,0),b+d*l*.68-A3(.03*np.sign(x),.01,0),b+d*l+A3(0,.12,0)],r,9,16,(L3,L2,LV,L4,'#8a1a3a')))
pon('cab',L_,'luz',0,'melena')
# ---- mandibula y perilla de llamas
e=Esc(.0092);e.cap([[0,-.035,-.02],[0,-.085,.26],[0,-.095,.50],[0,-.060,.70]],[.235,.205,.180,.140],R2_,k=.04,n=12,plano=((0,1,0),.62));e.elip([0,.03,.36],[.155,.055,.36],NE,k=.015).resta()
for s in(1,-1): e.cap([[s*.205,-.01,.08],[s*.180,-.012,.40],[s*.115,.005,.70]],[.036,.036,.034],C2,k=.02)
Vm,F_,C,N=sdf(e,3000,None,.009);C=piel(Vm,N,C);C[(np.abs(C-hx(NE)).sum(1)>.2)&(N[:,1]<-.35)&(np.abs(Vm[:,0])<.15)]=hx(C2);pon('man',(Vm,F_,C),'brillo',.45,'mandD',ao='mand',rad=.10)
pon('man',[tb([[0,-.03,.06],[0,.014,.30],[0,.034,.50],[0,.062,.64]],lambda t,q:(.110-.045*t)*np.sqrt(np.clip(1-np.clip((t-.86)/.15,0,1)**2,.02,1))*np.sqrt(1/((np.cos(q)/.40)**2+np.sin(q)**2)),lambda t,a_,v:np.where((np.abs(v[:,0])<.012)[:,None],hx('#c83a4a'),hx('#ff7a6a')),16,12,(0,1,0))],'brillo',.8,'lenguaD',ao='leng');G=[]
for s in(1,-1):
    for i in range(7): x=s*(.190-i*.0100);z=.20+i*.078;l_=.062+(.095 if i==5 else .02 if i%2 else 0);G.append(pua([x,.0,z],[x*.96,l_,z+.008],.027 if i!=5 else .038,'#fffaf0',(s*.008,0,0),k2='#ffffff',n=8,m=8))
pon('man',G,'plas',.8,'dientesI',ao='mand',rad=.05);G=[pua([s*.145,-.14,.40-.16*i],[s*.20,-.27+.02*i,.28-.17*i],.048,BA,(0,-.02,0),k2=B4) for s in(1,-1) for i in range(3)];pon('man',G,'plas',.4,'puasM',ao='mand')
pon('man',[fuego([A3(x,-.13,.60),A3(x*1.7,-.25,.66),A3(x*1.5,-.37,.62),A3(x*2.6,-.52+.09*abs(k),.70)],0.050-.006*abs(k),8,14,(L3,L2,LV,L4,'#8a1a3a')) for k,x in((0,0.),(1,.085),(-1,-.085))],'luz',0,'perilla')
# ---- brazos
def brazoD(s,q):
    La=1.62;TB=tab([.31,.345,.335,.27,.215,.225,.255,.225,.180,.165]);bw_=cuer_('b'+q);fB=lambda a,y,o=0.:A3(sin(a)*(TB(np.clip(y/La,0,1))+o),y,cos(a)*(TB(np.clip(y/La,0,1))+o)*(1.04))
    pon(bw_,[mosaico(lambda u,v:fB(u*PI2,La*v),26,24,lambda i,j:([C2,C3][i%2] if i<22 else R1_) if (j<4 or j>21) and i>3 else [R1_,R0_][(i+j)%2],frente=rad_)],'plas',.2,'brazoD',L_=La,ao='bra'+q,rad=.18,cerrado=False)
    pon(bw_,[orienta(tejas(fB,np.arange(-.02,1.50,.118),lambda y:16 if y<.6 else 14,(0,PI2),lambda i,j,a,y:None if (abs(((a+PI_)%PI2)-PI_)<.80 and y>.22) else (R3_ if (i*3+j*5)%7==0 else R2_ if (i+j)%3 else '#b0243a'),.185,.048,1),lambda c:c*[1,0,1])],'brillo',.45,'tejasB',L_=La,ao='bra'+q,cerrado=False)
    G=[];Z=[]
    for i in range(5): y=.66+.16*i;r=TB(y/La);G+=esquirla([0,y,-r*.8],[s*.03,y-.16,-r-.30+.035*i],.085-.007*i,(1,0,0),.5,(0,-.02,-.04))[0]
    pon(bw_,G,'plas',.5,'puasB',L_=La,ao='bra'+q)
    # hombrera de basalto en el brazo
    G=[]
    for k,(y0,y1) in enumerate(((.10,.38),(.36,.60))): V,F,C,p=placaB(fB,s*.35,s*2.6,y1,y0,.075,8,4,None,k+11);G.append(orienta((V,F,C),lambda c:c*[1,0,1]));Z.append(canto(p,.015,LV))
    pon(bw_,G,'plas',.35,'basB',L_=La,ao='basb'+q,cerrado=False);pon(bw_,Z,'luz',0,'basBL',L_=La)
    # grillete roto
    G=aroJ((0,1.36,0),.215,.085,(F2,FE,F3,FE,F2),(0,1,0),(1,1.04),30,.045)+[el([sin(a)*.275,1.36,cos(a)*.283],[.030,.030,.030],OR,None,6,9) for a in np.linspace(0,PI2,9)[:-1]]
    for i in range(3): G.append(eslabon(A3(s*(.285+.075*i),1.38+.03*i,.06-.035*i),giro(90*(i%2),0,-s*(90-10*i)),.070,.021,[FE,F3][i%2]))
    pon(bw_,G,'metal',None,'grillete',L_=La,ao='gri'+q);r=1.20
    def palma(e,s_):
        e.elip([0,.01,.13*r],[.240*r,.118*r,.215*r],R2_,k=.03).elip([0,-.06*r,.15*r],[.19*r,.070*r,.17*r],C2,k=.03).elip([0,.0,-.04],[.160,.140,.13],R2_,k=.06)
    def dedo(e,i,x,z,L,s_): e.cap([[x,0,z-.08*r],[x*1.06,.052*r,z+L*.22],[x*1.10,.034*r,z+L*.52],[x*1.12,-.005,z+L*.88]],[.078*r,.082*r,.068*r,.060*r],R2_,k=.022,n=12);e.elip([x*1.12,-.045*r,z+L*.74],[.044*r,.032*r,.05*r],C2,k=.014)
    def pulg(e,a,b,s_): x=-s_;e.cap([[x*.13*r,-.01,.05*r],[x*.27*r,.01,.17*r],[x*.325*r,-.02,.34*r]],[.084*r,.080*r,.058*r],R2_,k=.03,n=8)
    D_,_=manoJ('m',q,palma,dedo,pulg,3000,lambda V,N,C:piel(V,N,C),res=.0125)
    fh=lambda a,b,o=0.:A3(a,.128*r*np.sqrt(max(.05,1-(a/(.25*r))**2))+.006+o,b);pon('m'+q,[orienta(tejas(fh,[.02,.12,.22],4,(-.20*r,.20*r),lambda i,j,a,b:[R3_,R4_,R3_][(i+j)%3],.15,.030,1),lambda c:A3(0,1,0))],'brillo',.45,'tejasM',ao='gar',cerrado=False)
    for i,(x,z,L) in enumerate(D_):
        for hu,b0,b1,yy in((f'm{q}{i}a',.06,.40,.128),(f'm{q}{i}b',.46,.76,.105)): fd=lambda a,b,o=0.:A3(x*(1.06+.06*b)+sin(a)*(.074*r+o),(yy-.074)*r+cos(a)*(.074*r+o),z+L*b);pon(hu,[orienta(tejas(fd,[b0,(b0+b1)/2],3,(-1.15,1.15),lambda i_,j,a,b:[R4_,R3_][(i_+j)%2],(b1-b0)*.75,.020,1),lambda c:A3(0,1,0))],'brillo',.45,'tejasF',ao='gar',cerrado=False)
        pon(f'm{q}{i}b',[pua([x*1.12,.010,z+L*.80],[x*1.15,-.085*r,z+L*1.62],.066*r,B2,(0,.070*r,.02),k2=B4,n=13,m=10)],'plas',.85,'garraD',ao='gar');pon(f'm{q}{i}b',aroJ([x*1.12,.006,z+L*.84],.056*r,.016,(OR,),(0,-.10,1),(1,1),16,.018),'metal',None,'anilloG',ao='gar')
    pon(f'm{q}pb',[pua([-s*.325*r,-.01,.31*r],[-s*.28*r,-.10*r,.56*r],.058*r,B2,(-s*.03,.03,0),k2=B4,n=11,m=9)],'plas',.85,'garraD',ao='gar')
two(brazoD)
# ---- alas: membrana como un fuego que se apaga hacia el hueso
def alaD(s,q):
    W=[ix('a'+q+str(i)) for i in range(3)]
    def ww(V): u=np.abs(V[:,0]);a=u<1.02;return np.where(a,W[0],W[1]),np.where(a,W[1],W[2]),np.where(a,np.clip((u-.62)/.40,0,1)*.5,np.clip((u-1.02)/1.1,0,1))
    m=lambda p:np.array([s*p[0],p[1],p[2] if len(p)>2 else 0.]);co=(1.02,.82,.02);tp=[(3.05,.52),(2.72,-.46),(2.02,-1.02),(1.20,-1.14),(.42,-.92)];ray=[];nT=22
    for i,(x,y) in enumerate(tp): ray.append(spl(np.array([m(co),m((.5*(co[0]+x)+(.14 if i<2 else .04),.5*(co[1]+y)+(.22 if i<2 else .06),.06)),m((x,y,.0))]),nT+1))
    ray.append(spl(np.array([m(co),m((.55,.30,.0)),m((.06,-.20,-.02))]),nT+1));G=[]
    for i in range(5):
        def f(u,v,i=i): j=int(round(v*nT));t=v;p=ray[i][j]*(1-u)+ray[i+1][j]*u;p=p+(m(co)-p)*(.24*sin(PI_*u)*t**2.2+.05*sin(u*PI_*4)*t**6);return p+A3(0,0,-.12*sin(PI_*u)*sin(PI_*min(1,t*.95)))
        def c(a,j,i=i):
            u=(j+.5)/12;t=(a+.5)/nT;le=.16*abs(sin(u*PI_*2.5+i))+.07*((j*7+i*3)%3)-.16*sin(PI_*u);k=t+le-.04
            return '#4a1238' if k<.34 else '#7c1a3c' if k<.52 else '#b82a3a' if k<.70 else '#ee5226' if k<.86 else LV if k<.98 else L2
        V,F,C=mosaico(f,12,nT,c);b=len(V);G.append((np.concatenate([V,V-[0,0,.018]]),F+[tuple(x+b for x in k[::-1]) for k in F],np.concatenate([C,C*.72])))
    pon(ww,G,'piel',.12,'membrana',ao='ala'+q,rad=.10,cerrado=False)
    G=[tb(r_,lambda t,k:(.070 if i<5 else .05)*(1.04-.80*t)*(1+.10*np.sin(t*34)),lambda t,k,v:np.where((np.sin(t*34)<-.45)[:,None],hx(B3),hx(BA)),34,9) for i,r_ in enumerate(ray[:-1])]+[el(m(co),[.150,.140,.13],BA)];pon(ww,G,'plas',.4,'dedosAla',ao='ala'+q,rad=.10)
    P=spl(np.array([m((0,0,.02)),m((.40,.54,.05)),m(co)]),25);Tn=norB(np.gradient(P,axis=0))
    def fA(a,y,o=0.): i=min(24,max(0,int(round(y*24))));t=Tn[i];x=nor(np.cross(t,(0,0,1)));return P[i]+(x*sin(a)+A3(0,0,1)*cos(a))*(.165-.045*np.clip(y,0,1)+o)
    pon(ww,[mosaico(lambda u,v:fA(u*PI2,v),14,24,lambda i,j:[R1_,R0_][(i+j)%2],frente=lambda V:V-P[((V[:,None]-P[None])**2).sum(-1).argmin(1)])],'plas',.2,'brazoA',ao='ala'+q,cerrado=False);pon(ww,[orienta(tejas(fA,np.arange(.02,.90,.082),9,(0,PI2),lambda i,j,a,b:(R3_ if (i*3+j*5)%7==0 else R2_),.13,.036,1),lambda c:c-P[((P-c)**2).sum(1).argmin()])],'brillo',.45,'tejasA',ao='ala'+q,cerrado=False)
    pon(ww,aroJ(P[21],.150,.035,(F2,OR,F2),tuple(Tn[21]),(1,1),22,.03),'metal',None,'aroAla',ao='ala'+q)
    G=[pua(m((co[0],co[1]+.06,.02)),m((co[0]+.16,co[1]+.58,.12)),.105,IV,m((.08,.02,.0)),k2=B2,anill=4,n=16,m=10),pua(m((co[0]-.12,co[1]+.02,.02)),m((co[0]-.16,co[1]+.32,.10)),.062,IV,k2=B2,n=10)]+[pua(ray[i][-1]-(ray[i][-1]-ray[i][-2])*.5,ray[i][-1]+nor(ray[i][-1]-ray[i][-2])*.20,.036,IV,k2=B2) for i in range(5)];pon(ww,G,'plas',.7,'garraAla',ao='ala'+q)
two(alaD)
# ---- fases: crateres en erupcion, cuernos ardiendo, horno desbordado y lomo en llamas
FC=(L3,L2,LV,L4,'#8a1a3a')
for x in HJ['ex']:
    G=[];n=x['n'];o=h0(n);s=1 if o[0]>.01 else -1 if o[0]<-.01 else 0
    if x['par']=='e3':
        for i in range(6): a=PI2*i/6;b=A3(s*(.85+.09*sin(a)),1.64,-.11+.09*cos(a));l=.72-.10*(i%3);G.append(fuego([b,b+A3(s*.05+.10*sin(a),l*.36,.08*cos(a)),b+A3(s*.10-.03*sin(a),l*.70,.02),b+A3(s*.18+.10*sin(a),l,-.04)],.115,9,16,FC))
        G+=[el([s*(1.02+.20*sin(k*2.1)),1.98+.17*k,-.05+.16*cos(k*2.6)],[.050-.006*k]*3,[L2,LV][k%2],None,6,9) for k in range(4)]
    elif x['par']=='cab':
        for i,(px,py,pz) in enumerate(((.40,.54,-.18),(.62,.64,-.24),(.80,.78,-.16),(.86,.98,.02))): b=A3(s*px*KH,py*KH,pz*KH);l=.50-.05*i;G.append(fuego([b,b+A3(s*.10,l*.4,-.06),b+A3(s*.04,l*.72,-.10),b+A3(s*.14,l,-.12)],.120-.012*i,8,14,FC))
    elif x['par']=='e2':
        for k in range(5): xx=-.20+.10*k;b=X(xx,yh+.02,.13);l=.60-.10*abs(k-2);G.append(fuego([b,b+A3(xx*.3,l*.30,.13),b+A3(xx*.5,l*.62,.12),b+A3(xx*.9,l,.05)],.062,8,14,FC))
        for s_ in(1,-1):
            for P in([(.34,.72),(.46,.62),(.44,.50),(.58,.40)],[(.30,.58),(.36,.44),(.30,.32),(.38,.16)],[(.36,.92),(.50,.96),(.60,.88),(.72,.94)]): G.append(tb([fx(s_*a,b,.135) for a,b in P],lambda t,q:.034*(1.1-t)*(1+.3*np.sin(t*24)),lambda t,q,v:np.where((np.sin(q*2)>.3)[:,None],hx(L3),hx(L2)),20,7))
    else:
        for i in range(7): y=-.30+i*.26;b=fT(PI_,y,.02);l=.86-.05*i;G.append(fuego([b,b+A3(.05*(i%2*2-1),l*.30,-l*.30),b+A3(-.05*(i%2*2-1),l*.66,-l*.46),b+A3(0,l,-l*.56)],.165,9,16,FC))
    pon(n,G,'luz',0,'fase'+n,ao='fase')
