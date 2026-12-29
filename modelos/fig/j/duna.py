# Duna, el Titan de Arena, desde cero: un reloj de arena con mal genio. El pecho es el reloj entre costillas de piedra, la falda es la duna donde cae el tiempo,
# el cuerpo son remolinos sujetos con brazales de oro y lapislazuli, la cara una mascara funeraria partida con luz en las grietas y, detras, un reloj de sol.
exec(open('/home/claude/fig/j/_comun.py').read());rg=np.random.default_rng(5)
AR,A2,A3_,A4,A5,A6='#cf8f48','#eab566','#fbd994','#a2632f','#6e3c26','#432028';OR,ON,OC,OX='#f2b636','#94591a','#ffe492','#fffbe0';LA,L2,L3='#2546a8','#141f5c','#4d86ee';TU,T2='#22b4aa','#0e6468';RO='#d23a34';AM,AX='#ffb02e','#fff2ae';NE='#1c1026';F_AR=[A6,A5,A4,AR,A2,A3_]
KH=1.24;PH=A3(0,.1,.30);_pon=pon;CAB_=('cab','pu','pa','pb','ceR','ceL','man','x0')
def pon(w,L,*a,_k=None,**k):
    if (isinstance(w,str) and w in CAB_) or _k: L=[((np.asarray(v,float)-PH)*KH+PH,f,c) for v,f,c in ([L] if isinstance(L,tuple) else L)]
    return _pon(w,L,*a,**k)
globals()['pon']=pon
def rem(v0,brazos,vt,rampa,nu,nv,mez=1.3):
    """arena en remolino: crestas claras y valles hondos que giran con la altura"""
    def c(i,j):
        t=(i+.5)/nv;q=((j+.5)/nu*brazos+vt*t+v0)%1.;k=2.2+(2.4*(q/.30) if q<.30 else 2.4-(q-.30)/.70*4.4)+.5*(((i*5+j*3)%7)/6-.5);return rampa[int(np.clip(round(k),0,len(rampa)-1))]
    return c
giz=lambda a,g:np.where(np.asarray(((a%1.)))<.30,((a%1.)/.30),1-((a%1.)-.30)/.70)*g
def rama(P,r,nu,nv,br,vt,amp=.10,rampa=F_AR,v0=0.,up=(0,0,1)):
    """manga de arena arremolinada siguiendo P, con relieve en la misma espiral que el color"""
    p=spl(np.asarray(P,float),nv+1);T=norB(np.gradient(p,axis=0));R_=tab(r) if not callable(r) else r;x=nor(np.cross(up,T[0]));B=[]
    for t in T: x=nor(x-t*(x@t));B.append((x,np.cross(t,x)))
    def f(u,v): i=int(round(v*nv));k=R_(v)*(1+amp*(float(giz(u*br+vt*v+v0,1.))-.5));return p[i]+B[i][0]*np.cos(u*PI2)*k+B[i][1]*np.sin(u*PI2)*k
    ce=lambda V4:V4-np.array([p[min(nv,int(i//nu))] for i in range(len(V4))]);return mosaico(f,nu,nv,rem(v0,br,vt,rampa,nu,nv),frente=ce)
def anillo(c,r,h,cs=(ON,OR,LA,OR,ON),e=(1,1,1),ax=(0,1,0),m=40,g=.03):
    """brazal: moldura de oro con banda de color"""
    n=len(cs)-1;pf=[(-h,r)];[pf.append((-h+2*h*(i+.5)/len(cs),r+g*(1.25 if i in(1,n-1) else .8))) for i in range(len(cs))];pf.append((h,r));G=[]
    A_=np.linspace(0,PI2,m,endpoint=False);B=alinea([0,0,1],nor(np.asarray(ax,float)));ed=np.linspace(-h,h,len(cs)+1)
    for i,co in enumerate(cs):
        a,b=ed[i],ed[i+1];gg=g*(1.35 if i in(1,n-1) else .9 if i in(0,n) else 1.0);V=np.array([[np.cos(q)*(r+dr)*e[0],np.sin(q)*(r+dr)*e[2],z] for z,dr in((a,0),(a,gg),(b,gg),(b,0)) for q in A_])@B.T+np.asarray(c,float);F=[(k*m+j,k*m+(j+1)%m,(k+1)*m+(j+1)%m,(k+1)*m+j) for k in range(3) for j in range(m)];G.append((V,saca(V,F),co))
    return G
# ---- falda: la duna, un embudo de arena con crestas en espiral
Y0,Y1=-.62,.34;rf=lambda v:np.interp(v,[0,.12,.32,.55,.78,1.],[2.42,2.02,1.52,1.14,.90,.80]);yf=lambda v:np.interp(v,[0,.12,.32,.55,.78,1.],[Y0,-.50,-.30,-.06,.16,Y1])
def fal(br,vt,am,k=1.,dy=0.,sg=1): return lambda u,v:(lambda q,s:[np.sin(u*PI2*sg)*rf(v)*k*(1+am*s*(1.2-v)),yf(v)+dy+.10*s*(1.1-v),np.cos(u*PI2*sg)*rf(v)*k*(1+am*s*(1.2-v))])(0,float(giz(u*br+vt*v,1.))-.5)
rad_=lambda V:np.column_stack([V[:,0],np.full(len(V),.9),V[:,2]]);_pon('g0',[mosaico(fal(7,1.5,.16),154,22,rem(0,7,1.5,F_AR,154,22,1.4),frente=rad_)],'plas',.05,'faldaD',ao='fal',rad=.25,cerrado=False)
g1=lambda u,v:(lambda s:[np.sin(-u*PI2)*np.interp(v,[0,.4,1],[.98,.74,.50])*(1+.10*s),.20+.36*v,np.cos(-u*PI2)*np.interp(v,[0,.4,1],[.98,.74,.50])*(1+.10*s)])(float(giz(u*5+1.1*v,1.))-.5);_pon('g1',[mosaico(g1,100,10,rem(0,5,1.1,F_AR,100,10),frente=rad_)],'plas',.05,'faldaD1',ao='fal1',rad=.2,cerrado=False)
# lo que la duna se ha tragado, girando a medio enterrar
sue=lambda a,v,dy=0.:A3(np.sin(a)*rf(v),yf(v)+dy,np.cos(a)*rf(v));G=[];M_=[];K_=[]
def col_(o,R,l=.46,r=.105):
    n=14;L=[];V=[];C=[];F=[]
    for i in range(n): 
        a0,a1=PI2*i/n,PI2*(i+1)/n;b=len(V);am=(a0+a1)/2;V+=[o+R@A3(np.cos(a)*q,z,np.sin(a)*q) for z in(-l/2,l/2) for a,q in((a0,r),(am,r*.86),(a1,r))];C+=[hx('#e8c894'),hx('#b88a58'),hx('#e8c894')]*2;F+=[(b,b+1,b+4,b+3),(b+1,b+2,b+5,b+4)]
    V=np.array(V);F=[f if np.cross(V[f[1]]-V[f[0]],V[f[3]]-V[f[0]])@(V[list(f)].mean(0)-o)>0 else f[::-1] for f in F];L.append((V,F,np.array(C)));L+=[to(o+R@A3(0,s*l/2,0),[(-.035*s if s>0 else -.05,r*1.0),(-.02,r*1.28),(.02,r*1.34),(.045,r*1.30),(.05,.0)],k,R@A3(0,1,0),14) for s,k in((1,OR),(-1,'#d8b07c'))];return L
R=giro(24,20,-38);G+=col_(sue(.62,.34,.06),R);G+=col_(sue(3.9,.30,.08),giro(-30,0,52),.38,.090)
def piramide(o,R,k,cs): b=[o+R@A3(x*k,-k*.5,z*k) for x,z in((-1,-1),(1,-1),(1,1),(-1,1))];t=o+R@A3(0,k*.95,0);V=[];F=[];C=[];[(V.extend([b[i],b[(i+1)%4],t]),F.append((3*i,3*i+1,3*i+2)),C.extend([hx(cs[i%2])]*3)) for i in range(4)];return np.array(V),F,np.array(C)
o=sue(2.1,.36,.10);v,f,c=piramide(o,giro(10,25,-14),.30,('#e2b476','#bb8248'));G.append((v,f,c));R=giro(10,25,-14);v,f,c=piramide(o+R@A3(0,.165,0),R,.115,(OX,OR));M_.append((v,f,c))
o=sue(5.35,.36,.08);R=giro(-18,-30,34);M_+=[tb([o+R@A3(np.cos(a)*.20,np.sin(a)*.25+.18,0) for a in np.linspace(0,PI2,33)],.028,OR,33,8,(0,0,1),False),tb([o+R@A3(0,-.07,0),o+R@A3(0,-.20,0),o+R@A3(0,-.42,0)],.032,LA,8,8)]+[tb([o+R@A3(x,.18-np.sqrt(max(0,1-(x/.20)**2))*.25,0),o+R@A3(x,.18+np.sqrt(max(0,1-(x/.20)**2))*.25,0)],.007,OX,3,5) for x in(-.13,-.065,0,.065,.13)]+[tb([o+R@A3(-np.sqrt(max(0,1-(y/.25)**2))*.20,.18+y,.004),o+R@A3(np.sqrt(max(0,1-(y/.25)**2))*.20,.18+y,.004)],.007,OX,3,5) for y in(-.17,-.085,0,.085,.17)]
o=sue(1.35,.26,.06);R=giro(20,0,-60);G+=[to(o,[(-.20,.04),(-.19,.08),(-.10,.135),(.02,.140),(.10,.09),(.15,.055),(.20,.070),(.215,.065)],'#c8502e',R@A3(0,1,0),18)];M_+=[to(o,[(-.015,.142),(.0,.146),(.015,.142)],OR,R@A3(0,1,0),18),to(o,[(-.095,.137),(-.08,.142),(-.07,.139)],L3,R@A3(0,1,0),18)]
for a,v_,k in((2.9,.20,.13),(4.7,.24,.11),(.05,.22,.12)): v,f,c=piedra(sue(a,v_,.02),(k*1.3,k,k*1.1),('#c08a52','#e0b070','#8a5630','#f4d49a'),int(a*10));G.append((v,f,c))
_pon('g0',G,'plas',.1,'ruina',ao='rui');_pon('g0',M_,'metal',None,'ruinaO',ao='rui')
G=[]   # cintas de oro que se hunden en el remolino
for i in range(4):
    a=PI2*i/4+.3;P=[sue(a+d,v_,.075) for d,v_ in((0,.10),(.42,.26),(.86,.44),(1.25,.64),(1.55,.84))];G.append(tb(P,lambda t,q:.085*np.sin(PI_*np.clip(t*.94+.03,0,1))**.5*np.sqrt(1/((np.cos(q)/1.)**2+(np.sin(q)/.22)**2))+.003,lambda t,q,v:np.where((np.abs(np.cos(q))>.80)[:,None],hx(OR),np.where((((t*13)%1)<.30)[:,None],hx(OC),hx(LA if i%2 else TU))),60,16,(0,1,0)))
_pon('g0',G,'brillo',.5,'cintaT',ao='cin')
# ---- el reloj: cristal, arena encendida que baja y armazon de serpientes
rc=lambda y:np.interp(y,[.30,.42,.56,.68,.80,.98,1.16,1.30],[.44,.37,.16,.080,.21,.50,.61,.56]);NIV=1.07
def vid(i,j):
    y=.30+1.0*(i+.5)/26;q=((j+.5)/56*5+(y-.3)*2.6)%1.
    if y<NIV and y>.60: return AX if q<.18 else '#ffd65a' if q<.40 else AM if q<.74 else '#ef8a1e'
    if y<=.60: return ['#17475a','#0e3346'][(i+j)%2] if (j/56*5)%1>.2 else '#23708a'
    return '#174f66' if ((j/56*6)%1)<.7 else '#2e8aa2'
crs=lambda u,v:[np.sin(u*PI2)*rc(.30+v),.30+v,np.cos(u*PI2)*rc(.30+v)+.03];pon(COL,[mosaico(crs,56,26,vid,frente=lambda V:V*[1,0,1])],'luz',0,'arenaR',cerrado=False)
pon(COL,[mosaico(lambda u,v:[np.sin(u*PI2)*rc(NIV)*1.01*(1-v),NIV+.02-.07*v,np.cos(u*PI2)*rc(NIV)*1.01*(1-v)+.03],56,3,lambda i,j:[AX,'#ffd65a',AM][i],frente=(0,1,0))],'luz',0,'arenaN',cerrado=False)
def refl(a0,a1,y0,y1,c,k=1.012): return mosaico(lambda u,v:(lambda a,y:[np.sin(a)*rc(y)*k,y,np.cos(a)*rc(y)*k+.03])(a0+(a1-a0)*u+.10*np.sin(v*3),y0+(y1-y0)*v),2,10,lambda i,j:c,frente=lambda V:V*[1,0,1])
pon(COL,[refl(-.86,-.66,.84,1.26,'#e8fbff'),refl(-.58,-.52,.90,1.24,'#bdf2ff'),refl(.98,1.10,.86,1.22,'#8fe0f0'),refl(-.8,-.5,.33,.46,'#bdf2ff')],'luz',0,'reflejoC',cerrado=False)
G=anillo((0,1.33,.03),.60,.075,(ON,OR,LA,OR,ON),g=.045)+anillo((0,.70,.03),.092,.050,(OR,OC,OR),g=.034,m=22)+anillo((0,.36,.03),.48,.060,(ON,OR,TU,OR,ON),g=.04);K_=[]
for i in range(16): a=PI2*i/16;K_.append(el([np.sin(a)*.652,1.33,np.cos(a)*.652+.03],[.034,.034,.022],[AM,CY if 0 else '#8af6ff'][i%2],giro(0,np.degrees(a)),7,10))
for a in(.98,-.98,2.35,-2.35):   # cuatro serpientes por columnas
    s=1 if a>0 else -1;P=[[np.sin(a+.16*np.sin(t*7)*s)*np.interp(t,[0,.5,1],[.55,.58,.66]),.36+1.0*t,np.cos(a+.16*np.sin(t*7)*s)*np.interp(t,[0,.5,1],[.55,.58,.66])+.03] for t in np.linspace(0,1,14)];G.append(tb(P,lambda t,q:.050*(1-.25*t),lambda t,q,v:np.where((np.sin(t*70)>.25)[:,None],hx(LA),np.where((np.cos(q)>.75)[:,None],hx(OC),hx(OR))),60,12))
    h=A3(*P[-1])+A3(np.sin(a)*.06,.04,np.cos(a)*.06);R=giro(0,np.degrees(a));G+=[el(h,[.062,.044,.090],OR,R,9,14),el(h+R@A3(0,.022,.02),[.044,.026,.060],OC,R,7,12)];K_+=[el(h+R@A3(e*.036,.020,.055),[.015,.015,.015],RO,None,5,8) for e in(1,-1)]
pon(COL,G,'metal',None,'relojO',ao='rel',rad=.10);pon(COL,K_,'luz',0,'relojG')
# ---- costillas y espinazo de arenisca que guardan el reloj
G=[]
for s in(1,-1):
    for i,(y,l,r) in enumerate(((1.17,.94,.120),(.91,.91,.115),(.66,.82,.100))):
        P=[[s*np.sin(a)*(l+.02*np.sin(a*3)),y+.10*np.cos(a*.9)-.02,-np.cos(a)*(l*.80)+.04] for a in np.linspace(.18,2.46-.06*i,9)];G.append(rama(P,lambda t,r=r:r*(1-t)**.38*(1+.12*np.sin(t*3))+.006,20,24,2,2.6,.16,[A5,A4,AR,A2,A3_,A3_],i*.3,(0,1,0)))
G.append(rama([[0,.30,-.44],[0,.66,-.60],[0,1.06,-.66],[0,1.44,-.52]],[.22,.20,.25,.24],30,22,4,1.2,.12));pon(COL,G,'plas',.08,'costillas',ao='cos',rad=.14,cerrado=False)
v5=[]
for i in range(5): y=.52+.21*i;z=np.interp(y,[.30,.66,1.06,1.44],[-.44,-.60,-.66,-.52])-.20;v5+=[pua([0,y,z+.10],[0,y+.10,z-.16],.085,OR if i%2==0 else LA,(0,.03,-.02),k2=OC,n=9,m=8)]
pon(COL,v5,'metal',None,'puasE',ao='cos')
# ---- hombros: yugo de arena y collar ancho de petalos
e=Esc(.022);e.cap([[-.86,1.46,-.04],[-.45,1.58,-.03],[0,1.62,-.02],[.45,1.58,-.03],[.86,1.46,-.04]],[.27,.27,.26,.27,.27],AR,k=.12,n=22)
for s in(1,-1): e.elip([s*.36,1.44,.24],[.34,.17,.22],AR,k=.08).elip([s*.94,1.46,-.02],[.36,.33,.35],AR,k=.10)
e.elip([0,1.30,.10],[.47,.16,.47],AR,k=.05).resta();V,F_,C,N=sdf(e,6400,None);u=(V[:,1]*5.2+.55*np.sin(V[:,0]*3.1)+.35*np.sin(V[:,2]*4)+.12*ruido3(V,3,2))%1;t_=N[:,1]*.5+.5;D=np.where((u<.16)[:,None],hx(A5),np.where((u<.34)[:,None],hx(A4),np.where((u>.78)[:,None],hx(A3_),np.where((u>.58)[:,None],hx(A2),hx(AR)))));D=D*(.74+.30*t_)[:,None];pon(COL,(V,F_,np.clip(D,0,1)),'plas',.10,'yugo',ao='tor',rad=.22)
gz=lambda a,r:A3(np.sin(a)*r*1.10,1.80-.60*(r-.36)-.13*(1-abs(np.cos(a)))*(r-.3),np.cos(a)*r*.84+.02);G=[];T_=[];K_=[]
def petalo(a,r0,r1,w,c,cb,pt):
    V=[];C=[];pr=[(0,.62),(.42,.95),(.70,1.),(.90,.62),(1.,.04)];n=len(pr)
    for sg in(0,1):
        for t,k in pr:
            r=r0+(r1-r0)*t;m_=gz(a,r)+A3(0,.052+.018*np.sin(PI_*t),0);V+=[gz(a-w*k,r)+A3(0,.030,0),m_,gz(a+w*k,r)+A3(0,.030,0)];cc=hx(pt) if t>=.90 else hx(cb) if t<=0 else hx(c);C+=[cc*.82,np.clip(cc*1.08,0,1),cc]
        break
    F=[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(n-1) for j in(0,1)];V=np.array(V);nn=normales(V,F);F=F if nn[:,1].mean()>0 else [q[::-1] for q in F];return V,F,np.array(C)
for r0,r1,n,c,cb,pt in((.60,.93,26,LA,L2,OC),(.48,.70,22,TU,T2,OX),(.36,.54,18,RO,'#8a1c26',OC)):
    for i in range(n): T_.append(petalo(PI2*(i+.5*(n%4==2))/n,r0,r1,PI2/n*.52,c,cb,pt))
for r in(.365,.52,.665): G.append(tb([gz(a,r)+A3(0,.062,0) for a in np.linspace(0,PI2,65)],.022,OR,65,8,(0,1,0),False))
K_+=[el(gz(a,.955)+A3(0,.028,0),[.034,.042,.034],AM if i%2 else '#8af6ff',None,7,10) for i,a in enumerate(np.linspace(0,PI2,27)[:-1])]
pon(COL,T_,'brillo',.55,'collarP',ao='col',cerrado=False,rad=.08);pon(COL,G,'metal',None,'collarO',ao='col');pon(COL,K_,'luz',0,'collarG')
# hombreras: capullos de loto de oro y lapislazuli
for s in(1,-1):
    o=A3(s*1.02,1.56,-.02);R=giro(0,0,-s*24);Up=R@A3(0,1,0);T_=[];G=[]
    for (n,l,r_,ab,c,cb,pt,w) in((9,.46,.15,1.10,LA,L2,OC,.150),(8,.40,.10,.62,TU,T2,OX,.125),(6,.32,.05,.24,OR,ON,OX,.095)):
        for i in range(n):
            a=PI2*(i+.5*(n%2))/n;d=R@A3(np.cos(a),0,np.sin(a));t=nor(np.cross(Up,d));V=[];C=[]
            for q,k in((0,.45),(.35,1.),(.70,.80),(.90,.40),(1.,.03)): b_=ab*(1-.35*q);p=o+d*(r_+l*q*np.sin(b_))+Up*(.04+l*q*np.cos(b_));V+=[p-t*w*k,p+(d*np.cos(b_)-Up*np.sin(b_))*.035*(1-q),p+t*w*k];cc=hx(pt) if q>=.90 else hx(cb) if q==0 else hx(c);C+=[cc*.80,np.clip(cc*1.1,0,1),cc]
            F=[(3*i_+j,3*i_+j+1,3*i_+j+4,3*i_+j+3) for i_ in range(4) for j in(0,1)];V=np.array(V);nn=normales(V,F);F=F if (nn@(d*np.cos(ab)-Up*np.sin(ab)*.0+Up*.2)).mean()>0 else [q[::-1] for q in F];T_+=[(V,F,np.array(C)),(V-0,[q[::-1] for q in F],np.array(C)*.6)]
    pon(COL,T_,'brillo',.55,'loto',ao='lot%d'%s,cerrado=False,rad=.08);pon(COL,anillo(o+Up*.01,.27,.06,(ON,OR,RO,OR,ON),(1,1,1),Up,30,.035),'metal',None,'lotoB',ao='lot%d'%s);pon(COL,[el(o+Up*.40,[.085,.115,.085],AM,R,10,14),el(o+Up*.43,[.050,.080,.050],AX,R,8,12)],'luz',0,'lotoG')
# ---- cuello
Lc=.44;wc=cuer_('c');pon(wc,[rama([[0,y,0] for y in np.linspace(-.02,Lc+.02,6)],[.40,.34,.31,.34],40,14,5,1.1,.14)],'plas',.08,'cuelD',L_=Lc,ao='cueD',cerrado=False);pon(wc,[x for y,c in((.20,LA),(.52,TU),(.82,LA)) for x in anillo((0,Lc*y,0),.355,.040,(OR,c,OR),g=.028,m=34)],'metal',None,'collaD',L_=Lc,ao='cueD')
# ---- mascara: rostro de oro severo, partido
e=Esc(.0090);e.elip([0,.13,-.02],[.318,.350,.315],OR,k=.03).elip([0,-.05,.055],[.262,.215,.236],OR,k=.06).cap([[0,.185,.312],[0,.09,.366],[0,.012,.398]],[.036,.034,.050],OR,k=.024,n=9).elip([0,-.150,.215],[.120,.080,.090],OR,k=.05)
for s in(1,-1):
    e.elip([s*.046,-.004,.356],[.033,.028,.034],OR,k=.014);e.elip([s*.182,.012,.195],[.090,.066,.095],OR,k=.045).cap([[s*.030,.196,.330],[s*.135,.226,.306],[s*.262,.232,.196]],[.030,.036,.020],OR,k=.018);e.elip([s*.140,.112,.312],[.080,.052,.060],OR,k=.010).resta()
e.cap([[-.090,-.090,.262],[-.034,-.070,.306],[0,-.074,.312],[.034,-.070,.306],[.090,-.090,.262]],[.010,.018,.016,.018,.010],ON,k=.007,n=12);V,F_,C,N=sdf(e,7000,None,.006)
ro=((V[:,0]>.105+.05*np.sin(V[:,1]*17)+.03*np.sin(V[:,1]*41))&(V[:,1]>.205+.05*np.sin(V[:,0]*23)))|((V[:,0]>.135+.030*np.sin(V[:,1]*31))&(V[:,1]<.030+.03*np.sin(V[:,0]*40)));lb=np.abs(C-hx(OR)).sum(1)>.12;ny=N[:,1]*.62+N[:,2]*.22-N[:,0]*.10;D=np.where((ny>.36)[:,None],hx(OC),np.where((ny<-.20)[:,None],hx('#b87820'),np.where((ny<.02)[:,None],hx('#d99a28'),hx(OR))));D[lb]=C[lb];D[ro]=np.where((np.sin(V[ro,1]*60+V[ro,0]*30)>0)[:,None],hx(A5),hx(A4));V=V-N*(.030*ro)[:,None];pon('cab',(V,F_,D),'brillo',.55,'caraD',ao='cab',rad=.12)
def sup(x,y,o=.004): d=np.hypot(V[:,0]-x,V[:,1]-y)+(V[:,2]<0)*9;i=np.argsort(d)[:5];return A3(x,y,V[i,2].max()+o)
def surcoL(L,w,g=.004):
    """grieta plana de cantos vivos pegada a la cara"""
    P=[sup(x,y,g) for x,y in L];Vv=[];n=len(P)
    for i,p in enumerate(P): t=nor(P[min(i+1,n-1)]-P[max(i-1,0)]);s=nor(np.cross([0,0,1],t));k=w*(1-(i/(n-1))**1.5)*(1.3 if i%2 else .75)+.0015;Vv+=[p+s*k,p-s*k]
    Vv=np.array(Vv);F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)];F=F if normales(Vv,F)[:,2].mean()>0 else [q[::-1] for q in F];return Vv,F
L_=[[(.118,.292),(.096,.250),(.112,.214),(.070,.178),(.088,.142),(.052,.108)],[(.150,.206),(.190,.176),(.214,.120),(.206,.066),(.232,.020),(.214,-.040)],[(.206,.066),(.166,.030),(.140,.022),(.112,-.020),(.122,-.060)],[(-.020,.330),(-.044,.292),(-.030,.262),(-.062,.236)],[(-.232,.060),(-.206,.030),(-.214,-.010),(-.176,-.050),(-.184,-.090)]]
G=[];Z=[]
for i,L in enumerate(L_): v,f=surcoL(L,.026 if i<3 else .012,.003);G.append((v,f,NE));v,f=surcoL(L,.0150 if i<3 else .006,.006);Z.append((v,f,AX if i<3 else AM))
pon('cab',G,'plas',.05,'grieta',ao='kohl',cerrado=False);pon('cab',Z,'luz',0,'grietaL',cerrado=False)
KO=[]
for s in(1,-1):
    KO+=[tb([sup(s*x,y) for x,y in L],lambda t,q,r=r:r*(1.05-.55*t),L2,18,7) for L,r in(([(.062,.084),(.100,.054),(.148,.044),(.200,.058),(.250,.074),(.300,.062)],.0135),([(.205,.060),(.196,.026),(.172,-.006),(.176,-.030)],.0095))]
pon('cab',KO,'brillo',.5,'kohl',ao='kohl')
# esquirlas flotando donde falta la frente, con la luz de dentro
G=[];Z=[]
for x,y,z,k,a in((.235,.355,.265,.070,20),(.300,.275,.235,.055,-30),(.190,.420,.215,.050,55),(.330,.370,.170,.046,10),(.262,.440,.130,.040,-50)): R=giro(-14,38,a);G.append(pl([(-.7*k,-.5*k),(.2*k,-.9*k),(.9*k,-.1*k),(.3*k,.8*k),(-.6*k,.5*k)],.026,OR,[x,y,z],R));Z.append(pl([(-.45*k,-.3*k),(.15*k,-.6*k),(.6*k,-.05*k),(.2*k,.5*k),(-.4*k,.3*k)],.030,OC,[x,y,z],R))
pon('cab',G,'metal',None,'esquirla',ao='esq');pon('cab',Z,'luz',0,'esquirlaL')
# ---- tocado: capucha de cobra a franjas
hd=lambda y:np.interp(y,[-.62,-.42,-.16,.10,.30,.44,.56,.625],[.44,.60,.685,.600,.462,.370,.215,.02]);fr_=lambda y:np.interp(y,[-.62,-.16,.10,.30,.625],[.62,.52,.62,.88,.92]);tr_=lambda y:np.interp(y,[-.62,-.16,.10,.30,.625],[.52,.62,.78,.92,.95])
def cap(a0,a1,y0,y1,k=1.):
    def f(u,v): a=a0+(a1-a0)*u;y=y0+(y1-y0)*v;r=hd(y)*k;c=np.cos(a);return [np.sin(a)*r,y+.07*np.cos(a)*(y>.2)*(y-.2)*2,c*r*(fr_(y) if c>0 else tr_(y))-.03]
    return f
fj=lambda n:(lambda i,j:[OR,OC,LA,LA][i%4] if (j+i//4)%9 else [ON,OR,L2,L2][i%4]);fu=lambda V:np.column_stack([V[:,0],V[:,1]*.15,V[:,2]+.03])
pon('cab',[mosaico(cap(.70,PI2-.70,-.62,.30),84,36,fj(0),frente=fu),mosaico(cap(.70,PI2-.70,-.62,.30,.955),42,9,lambda i,j:L2,frente=lambda V:-fu(V)),mosaico(cap(0,PI2,.262,.625),90,14,fj(0),frente=lambda V:V-A3(0,.2,-.03))],'brillo',.45,'nemes',ao='nem',cerrado=False)
G=[];K_=[]
for s in(1,-1):   # canto de oro y caidas delanteras
    G.append(tb([cap(.70,PI2-.70,-.62,.30)(0 if s>0 else 1,v_) for v_ in np.linspace(0,1,16)],.026,OR,30,9));V=[];lp=lambda u,v:[s*(.235+.19*u+.02*v),-.10-.70*v,.330-.03*v-.10*u*u+.06*np.sin(v*PI_)+.018*np.cos(u*PI_)];pon('cab',[mosaico(lp,7,26,lambda i,j:([OR,OC,LA,LA][i%4] if i<22 else [OR,RO,OR,ON][i-22]) if 0<j<6 else ON),mosaico(lambda u,v:A3(*lp(u,v))-[0,0,.045],2,6,lambda i,j:L2,frente=(0,0,-1))],'brillo',.45,'nemesC',ao='nemc',cerrado=False,rad=.1);G+=[tb([A3(*lp(u,v_))-[0,0,.02] for v_ in np.linspace(0,1,12)],.020,OR,22,7) for u in(0,1)]+[tb([A3(*lp(u,1))-[0,0,.02] for u in np.linspace(0,1,5)],.024,OR,9,7)]
    o=A3(s*.372,.06,.195);G+=[to(o,[(-.02,.088),(.02,.094),(.036,.080),(.040,.055)],OR,(s*.7,0,.7),22)];K_.append(el(o+A3(s*.7,0,.7)*.036,[.046,.046,.026],RO,giro(0,s*45),8,14))
G+=[tb([[np.sin(a)*.420,.288+.045*np.cos(a),np.cos(a)*.420-.02] for a in np.linspace(-2.0,2.0,37)],lambda t,q:.044*np.sqrt(1/((np.cos(q)/.42)**2+np.sin(q)**2)),OR,48,9,(0,1,0))]+[tb([[np.sin(a)*.432,.288+.045*np.cos(a)+dy,np.cos(a)*.432-.02] for a in np.linspace(-1.9,1.9,37)],.012,OC,48,6,(0,1,0)) for dy in(-.036,.036)];K_+=[el([np.sin(a)*.440,.288+.045*np.cos(a),np.cos(a)*.440-.02],[.026,.026,.018],[TU,RO][i%2],giro(0,np.degrees(a)),6,10) for i,a in enumerate(np.linspace(-1.4,1.4,11)) if abs(a)>.2]
# cobra erguida en la frente
cb=[[0,.325,.400],[0,.40,.475],[0,.50,.430],[0,.60,.405],[0,.67,.450],[0,.672,.500]];G.append(tb(cb,lambda t,q:(.030+.060*np.exp(-((t-.55)/.17)**2))*np.sqrt(1/((np.cos(q))**2+(np.sin(q)/.42)**2)),lambda t,q,v:np.where(((np.sin(t*46)>.35)&(np.abs(np.cos(q))<.72))[:,None],hx(LA),np.where((t>.86)[:,None],hx(OC),hx(OR))),30,14,(1,0,0)));K_+=[el([s*.026,.684,.505],[.010,.010,.010],RO,None,5,8) for s in(1,-1)]+[el([0,.505,.462],[.026,.036,.016],AM,None,7,12)]
pon('cab',G,'metal',None,'coronaD',ao='corD',rad=.1);pon('cab',K_,'luz',0,'gemC')
# ---- reloj de sol detras de la cabeza
c=A3(0,.36,-.46);G=[];Z=[];K_=[];dz=lambda r0,r1,z0,z1:(lambda u,v:c+A3(np.sin(u*PI2)*(r0+(r1-r0)*v),np.cos(u*PI2)*(r0+(r1-r0)*v),z0+(z1-z0)*v))
pon('cab',[mosaico(dz(.60,.82,.03,.03),96,3,lambda i,j:([L2,LA,LA] if (j//8)%2 else [LA,L3,L3])[i]),mosaico(dz(.86,.40,-.05,-.05),48,2,lambda i,j:[A4,A5][(i+j)%2],frente=(0,0,-1))],'brillo',.5,'cuadrante',ao='nim',cerrado=False)
for r,g in((.595,.032),(.830,.042)): G.append(tb([c+A3(np.sin(a)*r,np.cos(a)*r,.02) for a in np.linspace(0,PI2,81)],g,OR,81,9,(0,0,1),False))
for i in range(24):
    a=PI2*i/24;d=A3(np.sin(a),np.cos(a),0);x=A3(np.cos(a),-np.sin(a),0);R=np.stack([x,d,A3(0,0,-1)*np.sign(np.cross(x,d)[2])*-1],1)
    if i%2==0:
        l=.40 if i%6==0 else .24;w=.075 if i%6==0 else .058;b=c+d*.85+A3(0,0,.02);V=np.array([b-x*w,b+x*w,b+d*l*.45+x*w*.62,b+d*l,b+d*l*.45-x*w*.62,b+d*l*.42+A3(0,0,.055),b+A3(0,0,.045)]);F=[(6,1,2,5),(5,2,3),(5,3,4),(0,6,5,4)];F=[f if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])[2]>0 else f[::-1] for f in F];G+=[(np.repeat(V[None],1,0)[0][list(f)],[tuple(range(len(f)))],co) for f,co in zip(F,(OR,OR,OC,OC))]+[(np.array([b-x*w,b+x*w,b+d*l]),[(0,1,2)] if np.cross(2*x*w,d)[2]<0 else [(2,1,0)],ON)]
        Z.append(tb([c+d*.645+A3(0,0,.045),c+d*.775+A3(0,0,.045)],.018 if i%6==0 else .011,AX,3,6))
    else: Z.append(el(c+d*.71+A3(0,0,.045),[.020,.020,.012],'#8af6ff',None,5,9)); 
pon('cab',G,'metal',None,'nimboD',ao='nim',cerrado=False);pon('cab',Z,'luz',0,'horas')
# ---- ojos, cejas y mandibula
ojosJ((.140,.108,.262),(.088,.060,.064),dict(luz=('#f06a10','#ffab24','#fff0a0'),cuenca='#2a0f1c',iris='#fff',parp='#e0a030',parp2='#b87820',ab=.20,gira=14,inc=13))
for s,q in((1,'R'),(-1,'L')): pon('ce'+q,[tb([[s*.040,.170,.372],[s*.125,.205,.352],[s*.215,.232,.296],[s*.305,.250,.200]],lambda t,q_:.027*np.sin(PI_*np.clip(t*.84+.12,0,1))**.6*np.sqrt(1/((np.cos(q_))**2+(np.sin(q_)/.7)**2))+.003,LA,16,9)],'brillo',.5,'cejaD',ao='cejD')
e=Esc(.0088);e.elip([0,-.050,.090],[.236,.118,.205],OR,k=.03).elip([0,-.095,.232],[.112,.078,.080],OR,k=.035).elip([0,.030,.200],[.125,.030,.10],'#3a1420',k=.008).resta();e.cap([[-.088,.014,.246],[-.034,.006,.290],[.034,.006,.290],[.088,.014,.246]],[.010,.020,.020,.010],ON,k=.007,n=9);V,F_,C,N=sdf(e,1700,None,.006);ny=N[:,1]*.62+N[:,2]*.22-N[:,0]*.10;D=np.where((ny>.36)[:,None],hx(OC),np.where((ny<-.20)[:,None],hx('#b87820'),np.where((ny<.02)[:,None],hx('#d99a28'),hx(OR))));lb=np.abs(C-hx(OR)).sum(1)>.12;D[lb]=C[lb];pon('man',(V,F_,D),'brillo',.5,'mandD',ao='manD');pon('man',[el([0,.020,.170],[.095,.012,.085],AM,None,7,14)],'luz',0,'fuegoB')
Lv=.62;br=lambda t:np.interp(t,[0,.1,.5,.85,1.],[.080,.088,.100,.112,.050]);pon(cuer_('v'),[mosaico(lambda u,v:[np.sin(u*PI2)*br(v)*(1+.05*(int(v*24+.5)%2)),v*Lv,np.cos(u*PI2)*br(v)*.9*(1+.05*(int(v*24+.5)%2))],24,24,lambda i,j:[OR,OC,LA,LA][((i+(j//3))%4)],frente=lambda V:V*[1,0,1])],'brillo',.6,'barbaD',L_=Lv,ao='bv',cerrado=False);pon(cuer_('v'),anillo((0,Lv*.02,0),.075,.03,(OR,RO,OR),g=.02,m=20)+[tb([[0,Lv*.96,0],[0,Lv*1.02,.03],[0,Lv*1.03,.10],[0,Lv*.97,.12]],lambda t,q:.052*(1-t)**.6+.004,OR,12,9)],'metal',None,'barbaO',L_=Lv,ao='bv')
# ---- brazos: trombas de arena con brazales; manos con dedales
def brazoD(pre,mpre,s,q,La,r,sd):
    w=cuer_(pre+q);k=1. if pre=='b' else .84;P=[[0,y,0] for y in np.linspace(0,La,8)];R_=tab([.34*k,.37*k,.33*k,.25*k,.215*k,.27*k,.29*k,.25*k,.19*k]);pon(w,[rama(P,R_,36,32,4,3.4*s,.17,F_AR,sd*.1)],'plas',.08,'brazoD',L_=La,ao='bd'+pre+q,cerrado=False)
    G=[];K_=[]
    for y,h,rr,cs in((.24,.115,.375*k,(ON,OR,LA,LA,OR,ON)),(.50,.060,.225*k,(OR,TU,OR)),(.84,.140,.262*k,(ON,OR,LA,RO,LA,OR,ON))):
        G+=anillo((0,La*y,0),rr,h,cs,g=.040,m=36)
        if h>.1:
            for j in range(10): b=PI2*j/10;o=A3(np.sin(b)*(rr+.046),La*y,np.cos(b)*(rr+.046));(K_ if j%2 else G).append(el(o,[.038,.050,.024],AM if j%4==1 else '#8af6ff',giro(0,np.degrees(b)),7,12) if j%2 else pl(est4(.070,.36,4),.030,OC,o,giro(0,np.degrees(b))))
    pon(w,G,'metal',None,'brazalD',L_=La,ao='bz'+pre+q);pon(w,K_,'luz',0,'brazalG',L_=La)
    pon(w,[tb([[.06*(i-1.5),La*.47,-.12*k],[.12*(i-1.5),La*.54,-.40*k],[.17*(i-1.5),La*(.66+.05*(i%2)),-.60*k-.06*(i%2)]],lambda t,q_:.075*(1-t)**.7+.004,lambda t,a_,v:np.where((t<.35)[:,None],hx(A4),np.where((t<.70)[:,None],hx(AR),hx(A3_))),14,8,(1,0,0)) for i in range(4)],'plas',.05,'codoD',L_=La,ao='bd'+pre+q)
    def palma(e,s_): e.elip([0,.0,.140*r],[.225*r,.098*r,.205*r],AR,k=.03).elip([0,-.055*r,.155*r],[.18*r,.062*r,.165*r],A2,k=.03).elip([0,.0,-.03],[.145*r,.122*r,.13*r],AR,k=.05)
    def dedo(e,i,x,z,L,s_): e.cap([[x,0,z-.08*r],[x*1.05,.045*r,z+L*.22],[x*1.09,.034*r,z+L*.52],[x*1.11,-.004,z+L*.90]],[.062*r,.065*r,.054*r,.046*r],AR,k=.018,n=12)
    def pulg(e,a,b,s_): x=-s_;e.cap([[x*.13*r,-.01,.05*r],[x*.27*r,.01,.17*r],[x*.325*r,-.02,.36*r]],[.068*r,.063*r,.045*r],AR,k=.03,n=8)
    def cm(V,N,C): u=(V[:,2]*5.5+.5*np.sin(V[:,0]*7)+.3*N[:,1])%1;D=np.where((u<.18)[:,None],hx(A5),np.where((u<.38)[:,None],hx(A4),np.where((u>.76)[:,None],hx(A3_),np.where((u>.58)[:,None],hx(A2),hx(AR)))));return np.clip(D*(.80+.24*(N[:,1]*.5+.5))[:,None],0,1)
    D_,_=manoJ(mpre,q,palma,dedo,pulg,2800 if mpre=='m' else 2200,cm,mat='plas',res=.0135 if mpre=='m' else .0115,gl=.10);o=A3(0,.095*r,.135*r);H=mpre+q
    pon(H,[to(o,[(-.02,.120*r),(.008,.132*r),(.024,.118*r),(.028,.088*r)],OR,(0,1,0),26)]+[pl(est4(.074*r,.45,8),.022,OC,o+[0,.032,0],giro(-90))]+[tb([o+[x*.35,.0,.09*r],[x*.8,.118*r,z-.03],[x*1.02,.112*r,z+L*.12]],.015*r,OR,7,6) for x,z,L in D_],'metal',None,'dorsoD',ao='dor'+H);pon(H,[el(o+[0,.047,0],[.040*r,.024*r,.040*r],AM,None,7,14)],'luz',0,'dorsoG')
    for i,(x,z,L) in enumerate(D_):
        pon(f'{H}{i}a',anillo((x*1.045,.040*r,z+L*.16),.060*r,.030*r,(OR,TU if i%2 else RO,OR),(1,1,1),(0,.05,1),18,.016*r),'metal',None,'anilD',ao='an'+H);dd=lambda t:A3(x*(1.10+.03*t),.006-.075*r*max(0,t-.35)*1.3,z+L*(.62+.78*t));pon(f'{H}{i}b',[tb([dd(t) for t in(0,.25,.5,.75,1.)],lambda t,q_:.058*r*(1-np.maximum(0,t-.25)/.75)**.75+.003,lambda t,a_,v:np.where((t<.10)[:,None],hx(OC),np.where(((t>.22)&(t<.30))[:,None],hx(LA),np.where((t>.74)[:,None],hx(OX),hx(OR)))),18,11)],'metal',None,'dedalD',ao='an'+H)
    pon(f'{H}pb',[tb([[-s*.315*r,-.012,.28*r],[-s*.325*r,-.022,.40*r],[-s*.30*r,-.07*r,.52*r],[-s*.25*r,-.13*r,.60*r]],lambda t,q_:.056*r*(1-t)**.65+.003,lambda t,a_,v:np.where((t<.12)[:,None],hx(OC),np.where((t>.74)[:,None],hx(OX),hx(OR))),14,10)],'metal',None,'dedalP',ao='an'+H)
for pre,mpre,La,r,sd in(('b','m',1.70,1.38,3),('d','n',1.45,1.10,7)):
    for s,q in((1,'R'),(-1,'L')): brazoD(pre,mpre,s,q,La,r,sd+(s>0))
# ---- fases: tercer ojo en la frente, obeliscos en los hombros y corona de soles
for x in HJ['ex']:
    n=x['n'];o=h0(n);s=1 if o[0]>.01 else -1 if o[0]<-.01 else 0
    if x['par']=='cab': pon(n,[pl([(np.cos(a)*.118,np.sign(np.sin(a))*abs(np.sin(a))**1.2*.074) for a in np.linspace(0,PI2,26,endpoint=False)],.03,OR,[0,.235,.372])]+[pua([np.sin(a)*.10,.235+np.cos(a)*.070,.372],[np.sin(a)*.18,.235+np.cos(a)*.150,.385],.020,OC,k2=OX) for a in np.linspace(-1.2,1.2,7)],'metal',None,'ojo3m',ao='f1');pon(n,[pl([(np.cos(a)*.094,np.sign(np.sin(a))*abs(np.sin(a))**1.2*.054) for a in np.linspace(0,PI2,26,endpoint=False)],.03,NE,[0,.235,.384])],'brillo',.7,'ojo3n',ao='f1b');pon(n,[el([0,.235,.402],[.044,.046,.014],'#8af6ff',None,8,16),el([0,.235,.414],[.012,.036,.008],NE,None,6,10)],'luz',0,'ojo3l')
    else:
        G=[];Z=[]
        for i,(dx,h,k,a) in enumerate(((.62,.70,.085,.06),(.86,.98,.105,.16),(1.12,.66,.080,.30))):
            b=A3(s*dx,1.62-.10*i,-.34);d=nor(A3(s*np.sin(a),np.cos(a),-.10));xx=nor(np.cross(d,[0,0,1]));zz=np.cross(xx,d);Q=[(0,1.),(h*.82,.70),(h,.02)];V=[];[V.extend([b+d*y+(xx*e1+zz*e2)*k*w_ for e1,e2 in((-1,1),(1,1),(1,-1),(-1,-1))]) for y,w_ in Q];V=np.array(V)
            for l in(0,1):
                for j in range(4): q=[4*l+j,4*l+(j+1)%4,4*l+4+(j+1)%4,4*l+4+j];W=V[q];f=(0,1,2,3);ce=b+d*h*.45;f=f if np.cross(W[1]-W[0],W[3]-W[0])@(W.mean(0)-ce)>0 else f[::-1];G.append((W,[f],[LA,L2,LA,L2][j] if l==0 else [OC,OR,OC,OR][j]))
            for j in range(4): p=b+d*h*(.16+.17*j);w_=k*(1-.30*(.16+.17*j)/.82);Z.append(pl([(-.030,-.018),(.030,-.018),(.030,.018),(-.030,.018)] if j%2 else est4(.036,.4),.012,AX,p+zz*np.sign(zz[2])*(w_+.004),np.stack([xx,d,np.cross(xx,d)],1)))
        pon(n,G,'brillo',.5,'obelisco',ao='f1',cerrado=False);pon(n,Z,'luz',0,'glifo')
G=[]
for i in range(14):
    a=PI2*i/14;p=A3(np.sin(a)*.80,0,np.cos(a)*.80);h=.50 if i%2 else .32;t=A3(np.cos(a),0,-np.sin(a));G.append(fuego([p-[0,.10,0],p+[0,h*.25,0]+t*.03,p+[0,h*.62,0]-t*.04,p+[0,h,0]+t*.03],.095 if i%2 else .070,8,cs=('#ffffff',AX,'#ffd04a',AM,'#ff6a1e') if i%2 else (AX,'#ffd04a',AM,'#ff6a1e','#d8342a'),pl=.75))
_pon('r1',G,'luz',0,'fuegoD')
