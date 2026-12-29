cuerpo('gravo',g='m',mus=1,peso=.9,pier=-.35,hom=1,cint=-.1,H=.300,piel='#8c88a2',piel2='#5e5a78',mano=1)
GR,GC,GO,G4,VE,VC,V3,AM,A2,MA,M2,RO,CR,FL,AZ='#8f86a2','#b8aecb','#655c80','#332c48','#4e8c36','#86c84a','#2f6230','#ffcf3e','#ff9a2a','#6e4a30','#4a3020','#d84a3a','#f4e8cc','#ff9ac0','#7ad8f0'
H_=HC/.30;E0=lambda *a:np.array(a,float)*H_;esfera_cab(.36);yn=bon('neck01')[1];rg=np.random.default_rng(4)
# ---- piedra tallada: bloque con cantos rotos, desconches, betas y grietas encendidas
def roca(nom,h,L,n=1500,s=0,gri=.016,cab_=False,man=None,k=.012,ruta=None,musg=0,rd=.022,runa=None):
    """L: [(centro, semilados, R|None, color)]. gri: anchura de las grietas de luz; runa(V)->campo encendido"""
    e=Esc(.0085 if not cab_ else .0066)
    for c,m,R,k_ in L: e.caja(c,m,k_,k=k,R=R,rd=rd)
    V,T_=e.malla(int(n*1.6));N=norm_(V,T_);q=np.round(V*22+1.7*np.stack([ruido3(V,9,s+i) for i in range(3)],1))/22;V=V+N*((ruido3(V,12,s)*.010-.018*suave((ruido3(V,8,s+7)-.32)/.10)))[:,None];V,T_=reduce_(V,T_,n);N=norm_(V,T_);fc=np.cross(V[T_[:,1]]-V[T_[:,0]],V[T_[:,2]]-V[T_[:,0]]);fc/=np.linalg.norm(fc,axis=1,keepdims=True)+1e-9
    P3=V[T_].reshape(-1,3);T3=np.arange(len(P3)).reshape(-1,3);cen=V[T_].mean(1);C0=e.colores(cen,.01);u=ruido3(cen,13,s+3);b=np.abs(((cen[:,2]+.02*ruido3(cen,10,s+9))/.062)%1-.5);C0=mix(C0,hx(GC)[None],.75*(fc[:,2]>.55));C0=mix(C0,hx(GO)[None],.70*((fc[:,2]<-.35)|(u<-.30)));C0=mix(C0,hx(GO)[None],.55*(b<.05))
    if musg: mk=(fc[:,2]>.30)&(ruido3(cen,9,s+5)>.30-musg);C0=np.where(mk[:,None],np.where((ruido3(cen,26,2)>0)[:,None],hx(VC),hx(VE)),C0)
    C3=np.repeat(C0,3,0)
    if cab_: en_cabeza(P3,T3,C3,nom,'plas',man)
    else: fijo([(P3,[tuple(t) for t in T3],C3)],h,nom,'plas')
    return V,T_,N
def grieta(V,N,pts,r=.0055,cab_=False,h=None,nom='grieta',col=AM,man=None):
    tr=cKDTree(V);G_=[]
    for L in pts:
        Q=spl(np.array(L,float),max(4,len(L)*3));Q=np.array([V[i]+N[i]*.0012 for i in tr.query(Q)[1]]);Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4;Q=Q[np.r_[True,np.linalg.norm(np.diff(Q,axis=0),axis=1)>.006]]
        if len(Q)<3: continue
        G_.append((*tubo(Q,lambda t,q:r*(.35+.65*np.sin(PI_*np.clip(t*.94+.03,0,1))),m=5)[:2],col))
    if cab_: v,f,c=une(G_);en_cabeza(v,tri_(f),c,nom,'luz',man)
    else: fijo(G_,h,nom,'luz')
# ---- cabeza: yunque de roca con ceja saliente, ojos de ambar hundidos, mandibula movil y colmillos de cuarzo
V,T_,N=roca('craneoG',None,[(E0(0,.0,.185),E0(.134,.104,.090),None,GR),(E0(0,-.096,.234),E0(.130,.036,.026),giro(4),GC),(E0(0,-.108,.150),E0(.028,.030,.034),giro(8),GR),(E0(.122,.006,.168),E0(.026,.054,.056),giro(0,4),GO),(E0(-.122,.006,.168),E0(.026,.054,.056),giro(0,-4),GO),(E0(0,.030,.060),E0(.082,.074,.060),None,GO),(E0(.064,-.090,.128),E0(.040,.026,.022),giro(0,0,-8),GR),(E0(-.064,-.090,.128),E0(.040,.026,.022),giro(0,0,8),GR)],n=1200,cab_=True,s=1,musg=.26,rd=.014,k=.008)
Vm,Tm,Nm=roca('mandG',None,[(E0(0,-.052,.058),E0(.130,.090,.040),giro(-5),GR),(E0(0,-.122,.070),E0(.096,.026,.036),giro(-6),GC)],n=620,cab_=True,man='man',s=5,rd=.014,k=.010);gestos(man=E0(0,.030,.080),par=E0(0,-.094,.182))
cab([(*caja(E0(0,-.088,.180),E0(.104,.012,.034),None,.2),G4),(*caja(E0(0,-.070,.098),E0(.092,.050,.012),None,.2),G4)],'fondoG','tela')
for s in(1,-1):
    v,f,c=une([(*caja(E0(s*.054,-.102,.180),E0(.030,.007,.0205),giro(0,s*-4),.3),AM),(*caja(E0(s*.054,-.108,.181),E0(.014,.004,.0120),giro(0,s*-4),.3),'#fff6c8')]);en_cabeza(v,tri_(f),c,'ojoG','luz','par')
cab([(*tubo(spl([E0(-.060,-.150,.104),E0(-.036,-.156,.095),E0(0,-.158,.092),E0(.036,-.156,.095),E0(.060,-.150,.104)],16),.0055*H_,up=(0,-1,0),m=6)[:2],G4)],'sonrisaG','tela')
grieta(V,N,[[E0(.095,-.13,.244),E0(.085,-.13,.226),E0(.104,-.13,.212)],[E0(-.10,-.10,.165),E0(-.118,-.09,.140),E0(-.104,-.10,.118)],[E0(-.02,-.02,.275),E0(-.055,-.06,.272),E0(-.070,-.12,.250)]],r=.0048,cab_=True);grieta(Vm,Nm,[[E0(.012,-.15,.092),E0(.0,-.15,.070),E0(.018,-.15,.050)]],r=.0044,cab_=True,man='man')
# ---- arbol en la coronilla: raices que abrazan la frente, tronco torcido, copas por hojas, farolillo, nido y casita
AR=[];TT=[E0(0,.020,.262),E0(.018,.012,.330),E0(-.012,.030,.400),E0(.020,.028,.468)];AR.append((*tubo(spl(np.array(TT),20),lambda t,q:.030*H_*(1-t*.55)*(1+.10*np.sin(q*4+t*9)),up=(0,-1,0),m=9)[:2],MA))
for L in([E0(.010,.018,.360),E0(.070,.010,.400),E0(.122,.010,.428)],[E0(-.008,.028,.385),E0(-.066,.040,.420),E0(-.104,.040,.452)],[E0(.006,.02,.41),E0(.02,.085,.44),E0(.022,.12,.452)]): AR.append((*tubo(spl(np.array(L),10),lambda t,q:.0145*H_*(1-t*.55),up=(0,-1,0),m=7)[:2],MA))
trV=cKDTree(V)
for i,(a,l_) in enumerate(((-.9,.12),(-.2,.10),(.55,.13),(1.6,.11),(2.7,.12),(-2.0,.12))):
    L=[]
    for t in np.linspace(0,1,7): q=E0(np.sin(a+.25*np.sin(t*4+i))*(.015+l_*t),.02-np.cos(a+.25*np.sin(t*4+i))*(.015+l_*t),.285-.075*t*t);k=trV.query(q)[1];L.append(V[k]*.8+q*.2+N[k]*.006 if t>.15 else q)
    AR.append((*tubo(spl(np.array(L),14),lambda t,q:.0135*H_*(1-t*.75)+.001,up=(0,-.3,1),m=6)[:2],MA if i%2 else M2))
cab(AR,'tronco','plas');HO=[]
for c,r,n_ in((E0(.020,.028,.500),.118,58),(E0(.132,.010,.445),.080,34),(E0(-.112,.040,.466),.084,34),(E0(.024,.128,.462),.076,26)):
    r=r*H_;HO.append((*elip(c-[0,0,r*.06],(r*.74,r*.70,r*.34),7,12),V3))
    for i in range(n_):
        z=1-1.55*(i+.5)/n_;q=i*2.39996;s_=np.sqrt(max(0,1-z*z));d=np.array([s_*np.cos(q),s_*np.sin(q),z]);p=c+d*[r*.80,r*.76,r*.44];o=nor(d*[1,1,.55]);HO.append(pluma1(p-o*r*.12,nor(np.cross(np.cross(o,[0,0,1.])+.001,o)*-1*.55+o*.9),nor(d+[0,0,.6]),r*.52,r*.20,[VE,VC,'#66ac40',V3][(i*7)%4] if z>-.1 else V3,pt=VC if i%3 else '#c8e87a',curva=.22,m=5,tp=.6))
v,f,c=cierra2(HO);cab([(v,f,c)],'copas','pelo');cab([(*elip(c_+np.array([np.sin(a)*r,-np.cos(a)*r*.9,z]),(.0125,.0125,.0125),7,10),k_) for c_,r,z,a,k_ in((E0(.02,.028,.5),.105,.012,.3,RO),(E0(.02,.028,.5),.10,.028,-.9,FL),(E0(.132,.01,.445),.070,.010,.9,RO),(E0(-.112,.04,.466),.074,.010,-.5,FL),(E0(-.112,.04,.466),.050,.030,.6,RO))],'frutos','brillo')
q=E0(-.150,.020,.440);cadena('far','head',np.array([q,q-[0,0,.050],q-[0,0,.110]])+O,r=.02,g=4,k=9,kf=.6,d=.88,c=0);v,f,c=une([(*tubo([q,q-[0,0,.050]],.0030,m=5)[:2],M2),(*torno(q-[0,0,.078],[(-.026,.014),(-.022,.018),(.018,.018),(.024,.022),(.034,.006),(.036,0)],6),M2)]);mete('farol',v+O,f,c,'plas',None,wc=reparte('far',v+O));v,f=torno(q-[0,0,.080],[(-.018,.0195),(.014,.0195)],6)[:2];mete('farolL',v+O,f,AM,'luz',None,wc=reparte('far',v+O))
# ---- torso: losas del pecho con runas encendidas, vientre, cintura; musgo, setas y casita en el hombro
ec=lambda z:Z(z)
V,T_,N=roca('pecho','spine01',[([0,cw0+.010,ec(.86)],[.212,.128,.118],None,GR),([.090,cw0-.112,ec(.88)],[.090,.034,.080],giro(4,3),GC),([-.090,cw0-.112,ec(.88)],[.090,.034,.080],giro(4,-3),GC),([0,cw0+.112,ec(.84)],[.120,.040,.105],None,GO),([0,yn+.02,ec(1.08)],[.120,.090,.040],None,GO)],n=1900,s=2,musg=.30,rd=.024,k=.010)
tr=cKDTree(V);RN=[]
for s in(1,-1): RN+=[[[s*.150,cw0-.16,ec(.98)],[s*.055,cw0-.17,ec(.86)],[s*.120,cw0-.17,ec(.76)]],[[s*.060,cw0-.17,ec(1.0)],[s*.112,cw0-.17,ec(.88)]],[[s*.030,cw0-.17,ec(.76)],[s*.055,cw0-.17,ec(.86)]]]
RN+=[[[0,cw0-.16,ec(1.02)],[.0,cw0-.16,ec(.72)]],[[-.022,cw0-.16,ec(.94)],[0,cw0-.16,ec(.90)],[.022,cw0-.16,ec(.94)]],[[-.022,cw0-.16,ec(.82)],[0,cw0-.16,ec(.78)],[.022,cw0-.16,ec(.82)]]]
grieta(V,N,RN,r=.0082,h='spine01',nom='runas')
VP_,NP_=V,N;V2,_,N2=roca('vientre','spine03',[([0,cw0+.004,ec(.47)],[.132,.092,.052],None,GO),([0,cw0-.080,ec(.47)],[.070,.026,.036],None,GR)],n=620,s=3);V3_,_,N3=roca('cadera','spine05',[([0,cw0+.002,ec(.13)],[.158,.108,.060],None,GR),([0,cw0-.090,ec(.06)],[.070,.036,.082],giro(-5),GC),([.115,cw0,ec(.10)],[.055,.092,.050],giro(0,10),GO),([-.115,cw0,ec(.10)],[.055,.092,.050],giro(0,-10),GO)],n=1100,s=4,musg=.22);grieta(V3_,N3,[[[0,cw0-.13,ec(.16)],[.012,cw0-.13,ec(.06)],[-.008,cw0-.13,ec(-.06)]]],h='spine05',r=.0060)
fijo([(*tubo([[0,cw0+.006,ec(z)] for z in(.02,.25,.45,.72)],lambda t,q:.088+.010*np.sin(t*40),up=(0,-1,0),m=14)[:2],G4)],{'spine03':.5,'spine04':.3,'spine05':.2},'columna','plas');fijo([(*tubo([[np.sin(a)*.104,cw0+.006-np.cos(a)*.098,ec(z)] for a in np.linspace(0,2*PI_,29)],.0075,up=(0,0,1),m=6,cap=False)[:2],AM) for z in(.31,)],'spine04','anilloL','luz')
def mus(L,h,n,r=.022,s=0): fijo(musgo(L,r,(VE,VC,'#66ac40'),n,s,al=.6),h,'musgoG','tela')
mus([[-.20,cw0-.09,ec(1.05)],[-.09,cw0-.13,ec(1.055)],[.02,cw0-.12,ec(1.07)]],'spine01',11);mus([[.10,cw0+.10,ec(1.05)],[.20,cw0+.03,ec(1.05)],[.21,cw0-.08,ec(1.04)]],'spine01',10,s=3)
S_=[];[S_.extend(setaG([x,y,ec(z)],r,h,k_,inc=(0,i))) for x,y,z,r,h,k_,i in((-.165,cw0-.115,1.055,.026,.040,RO,-14),(-.125,cw0-.130,1.05,.018,.026,RO,8),(-.195,cw0-.075,1.06,.017,.028,A2,-24))];fijo(S_,'spine01','setasG','brillo')
c=np.array([-.150,cw0+.045,ec(1.17)]);R=giro(0,0,20);w=lambda x,y,z:c+R@np.array([x,y,z]);CA=[(*caja(w(0,0,.0),(.042,.036,.040),R,.08),CR),(*placa(w(0,0,0),[(-.041,.038),(.041,.038),(0,.082)],.070,R),CR)]+[(*caja(w(s*.026,0,.064),(.038,.046,.0050),R@giro(0,s*44),.1),RO) for s in(1,-1)]+[(*caja(w(.024,.012,.082),(.0085,.0085,.022),R,.1),GO),(*caja(w(-.014,-.037,-.012),(.011,.0025,.026),R,.1),M2),(*caja(w(0,0,-.040),(.050,.044,.006),R,.2),MA)];fijo(CA,'spine01','casita','plas');fijo([(*caja(w(.018,-.0375,.004),(.0095,.0020,.0095),R,.1),AM),(*caja(w(0,-.0365,.052),(.0065,.0020,.0065),R@giro(0,45),.1),AM)],'spine01','ventanas','luz');fijo([(*caja(w(.018,-.0400,.004),(.0012,.0012,.0095),R),M2),(*caja(w(.018,-.0400,.004),(.0095,.0012,.0012),R),M2)],'spine01','cruz','plas')
# enredaderas con hojas que caen por el pecho, la espalda y la cadera
V,N=VP_,NP_;tr=cKDTree(V);LV=[]
for i,L in enumerate(([[.19,cw0-.09,ec(1.04)],[.17,cw0-.17,ec(.92)],[.13,cw0-.17,ec(.74)],[.15,cw0-.16,ec(.62)]],[[-.05,cw0+.12,ec(1.05)],[-.08,cw0+.18,ec(.90)],[-.03,cw0+.18,ec(.74)],[-.07,cw0+.17,ec(.62)]],[[.08,cw0+.13,ec(1.05)],[.10,cw0+.18,ec(.92)],[.07,cw0+.18,ec(.80)]],[[-.20,cw0-.08,ec(1.03)],[-.215,cw0-.13,ec(.88)],[-.19,cw0-.16,ec(.74)]])):
    Q=spl(np.array(L),16);ix=tr.query(Q)[1];Q=V[ix]*.7+Q*.3+N[ix]*.006;LV.append((*tubo(Q,.0052,m=5)[:2],V3))
    for j in range(1,16): n_=nor(N[ix[j]]);sd=(-1)**j;x=nor(np.cross(n_,[0,0,1.]));LV.append(pluma1(Q[j]+n_*.004,x*sd*.9+np.array([0,0,-.55]),n_,.040,.0135,[VE,VC][j%2],pt='#c8e87a' if j%3==0 else VC,curva=.15,m=5))
v,f,c=cierra2(LV);fijo([(v,f,c)],'spine01','hiedra','pelo')
# ---- brazos y piernas de bloques articulados con nucleo oscuro, juntas encendidas y nudillos
HB={'b':('upperarm01.','lowerarm01.'),'p':('upperleg01.','lowerleg01.')}
def bloq(nom,k,t0,t1,w0,d0,w1,d1,s,n=560,sd=0,off=(0,0),col=GR,musg=0,seg=2):
    fn=rama(s,k);q=1 if s=='L' else -1;p0,p1=fn(t0),fn(t1);R=alinea([0,0,1],p1-p0);l=np.linalg.norm(p1-p0);o=np.array([off[0]*q,off[1],0]);L=[]
    for i in range(seg): a=(i+.5)/seg;L.append((p0+(p1-p0)*a+o,[w0+(w1-w0)*a,d0+(d1-d0)*a,l/seg*.56],R,[col,GC,GR][i%3]))
    h=HB[k][int((t0+t1)/2>1)]+s;V,T_,N=roca(nom+s,{h:1},L,n=n,s=sd+(s=='L')*3,musg=musg,k=.006,rd=.018);return V,N,h,fn
for s in 'LR':
    q=1 if s=='L' else -1
    for k,t,r in(('b',0,.066),('b',1.0,.056),('p',.12,.080),('p',1.0,.062)): fijo([(*elip(rama(s,k)(t),r,9,14),G4),(*tubo([rama(s,k)(t)+r*np.array([np.cos(a)*.99,np.sin(a)*.99*.3,np.sin(a)*.96]) for a in np.linspace(0,2*PI_,25)],.0052,up=(0,1,0),m=5,cap=False)[:2],AM)][:1],{HB[k][int(t>.9)]+s:1},'nucleo','plas')
    V,N,h,fn=bloq('brazo','b',.10,.72,.084,.086,.070,.072,s,sd=11,n=560,musg=.22);grieta(V,N,[[fn(.2)+[q*.03,-.10,0],fn(.42)+[q*-.01,-.10,0],fn(.62)+[q*.03,-.10,0]]],h=h,r=.0062)
    sh=fn(-.02);roca('hombro'+s,{'upperarm01.'+s:.75,'spine01':.25},[(sh+[q*.030,0,.052],[.098,.096,.040],giro(0,q*24),GC),(sh+[q*.058,0,.004],[.064,.090,.048],giro(0,q*38),GR)],n=620,s=15,musg=.30 if s=='L' else .12)
    if s=='L': mus([sh+[.0,-.06,.105],sh+[.05,-.02,.092],sh+[.09,.03,.070]],{'upperarm01.L':.75,'spine01':.25},9,.026,7);S_=[];[S_.extend(setaG(sh+np.array(p),r,h_,k_,inc=(0,i))) for p,r,h_,k_,i in(([.045,-.055,.092],.022,.034,A2,16),([.080,-.030,.075],.016,.026,RO,30))];fijo(S_,{'upperarm01.L':.75,'spine01':.25},'setasH','brillo')
    V,N,h,fn=bloq('antebrazo','b',1.14,1.86,.080,.080,.108,.102,s,sd=19,n=800,seg=2,col=GR,musg=.24);d=nor(fn(1.8)-fn(1.2));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);cc=fn(1.62);grieta(V,N,[[cc+(x*np.cos(a)+y*np.sin(a))*.14 for a in np.linspace(a0,a0+1.35,6)] for a0 in(0,1.57,3.14,4.71)]+[[fn(1.25)+[0,-.12,0],fn(1.45)+[q*.02,-.12,0]]],h=h,r=.0070)
    V,N,h,fn=bloq('muslo','p',.20,.86,.092,.094,.078,.082,s,sd=25,n=560);grieta(V,N,[[fn(.3)+[q*.02,-.11,0],fn(.5)+[-q*.01,-.11,0],fn(.72)+[q*.02,-.11,0]]],h=h,r=.0060)
    roca('rodilla'+s,{'lowerleg01.'+s:.6,'upperleg01.'+s:.4},[(rama(s,'p')(1.0)+[0,-.066,0],[.050,.024,.050],giro(0,45),GC)],n=220,s=29)
    V,N,h,fn=bloq('espinilla','p',1.12,1.84,.082,.086,.112,.110,s,sd=31,n=760,musg=.22);grieta(V,N,[[fn(1.3)+[-q*.03,-.13,0],fn(1.46)+[0,-.13,0],fn(1.3)+[q*.03,-.13,0]],[fn(1.46)+[-q*.03,-.13,0],fn(1.62)+[0,-.13,0],fn(1.46)+[q*.03,-.13,0]]],h=h,r=.0062)
    pc=P[cuer][wf[s][cuer]>.5];xc=pc[:,0].mean();zf=pc[:,2].min();ya=bon('foot.'+s)[1];roca('pieG'+s,{'foot.'+s:1},[([xc,ya-.030,zf+.036],[.084,.092,.036],None,GR)]+[([xc+dx,ya-.135,zf+.026],[.026,.036,.026],giro(0,0,dx*-120),GC) for dx in(-.056,0,.056)],n=760,s=37,musg=.02);TAPA.append(('pie',s));fijo(musgo([[xc-q*.05,ya-.10,zf+.070],[xc+q*.03,ya-.09,zf+.074]],.016,(VE,VC),4,3,al=.6),{'foot.'+s:1},'musgoP','tela')
    # manos: palma y falanges de piedra
dedosR(GR,G4,r=.0185,mat='plas',palma=GR,c3=GC)
for s in 'LR':
    w=bon('wrist.'+s);k3=bon('finger3-1.'+s);k2=bon('finger2-1.'+s);k5=bon('finger5-1.'+s);d=nor(k3-w);kk=nor((k5-k2)-((k5-k2)@d)*d);n=np.cross(d,kk);n=n if n@(bon('finger3-3.'+s)-k3)<0 else -n;R=np.column_stack([kk,d,n]);p=w*.45+k3*.55+n*.030;roca('dorsoG'+s,{'wrist.'+s:1},[(p,[.050,.046,.016],R,GC)],n=200,s=41,rd=.008);fijo([(*tubo([p+n*.0175+R@np.array(a) for a in L_],.0052,m=5)[:2],AM) for L_ in([[-.026,-.02,0],[0,.02,0],[.026,-.02,0]],[[0,.02,0],[0,-.03,0]])],{'wrist.'+s:1},'runaM','luz')
cuelloB(.070,G4,z_=.98);X['unas']=GC;X['suela']=0;sincuerpo(False)
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=GR)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'gravo')
