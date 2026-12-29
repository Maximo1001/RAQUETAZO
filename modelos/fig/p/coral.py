cuerpo('coral',g='f',mus=.40,peso=.24,pier=.60,hom=-.10,cint=.55,H=.276,piel='#fbe0d6',piel2='#d09a9c',mano=.4)
cabeza(mand=.93,nariz=.85,labio=1.0,menton=1.0,pomulo=.5,oreja_l=.02)
PE,P2,P3,CO,C2,C3,TE,T2,T3,T4,AG,A2,A3,OR,ON,O3,PR,RO,LI,NE='#ff9cc0','#e8689a','#ffd2e2','#ff6f80','#d0405e','#ffb0a8','#24a8a4','#14706e','#5ad8cc','#b4f4e8','#3a8ad8','#1c4c94','#8ed0ff','#f4c65a','#b08032','#fff0b0','#fff8fa','#e83e78','#c8a4f4','#122a40'
yn=bon('neck01')[1]
def concha(c,R,r,col,c2,n=7):
    """vieira con costillas"""
    a=np.linspace(-1.22,1.22,n*3+1);T_=np.linspace(0,1,7);V=[]
    for t in T_: rr=r*t**.85*(1+.045*np.cos(a*n*PI_/2.44*2)*t);V.append(np.stack([np.sin(a)*rr,np.cos(a)*rr-r*.42,r*.34*np.sin(PI_*np.clip(t*.62+.16,0,1))*(1-.18*(a/1.22)**2)+r*.05*np.cos(a*n*PI_/2.44*2)*t],1))
    m=len(a);V=np.concatenate(V);F=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(6) for j in range(m-1)];tt=np.repeat(T_,m);C=mix(hx(c2),hx(col),suave(tt*1.2));C[np.tile(np.cos(a*n*PI_/2.44*2)<-.35,7)]*=.88;n0=normales(V,F);F=F if n0[:,2].mean()>0 else [f[::-1] for f in F];M_=len(V);V2=V-np.array([0,0,r*.06]);W2=np.concatenate([V,V2]);return [(W2@np.asarray(R).T+c,F+[tuple(i+M_ for i in f[::-1]) for f in F],np.concatenate([C,C*.8])),(*elip(np.asarray(c)+np.asarray(R)@np.array([0,-r*.42,r*.06]),(r*.17,r*.11,r*.10),6,9,R),c2)]
FR=np.column_stack([[1,0,0],[0,0,1],[0,-1,0]])   # mira al frente
def aletaR(b,dirs,l,col,c2,g=.0032):
    """aleta de pez: radios con membrana ondulada"""
    b=np.asarray(b,float);P_=[np.array([b+nor(d)*l*k_*t for t in np.linspace(0,1,6)]) for d,k_ in dirs];L=[(*tubo(p,lambda t,q:g*(1.3-t),m=5)[:2],c2) for p in P_]
    for A_,B_ in zip(P_[:-1],P_[1:]):
        us=np.linspace(0,1,4);W=np.concatenate([A_*(1-u)+B_*u-np.outer(np.linspace(0,1,6)**6,nor(A_[-1]+B_[-1]-2*b))*l*.10*np.sin(PI_*u) for u in us]);F=[(i*6+j,i*6+j+1,(i+1)*6+j+1,(i+1)*6+j) for i in range(3) for j in range(5)];tt=np.tile(np.linspace(0,1,6),4);C=mix(hx(col),hx(T4),suave((tt-.4)/.6));n0=normales(W,F);L.append((np.concatenate([W+n0*.0012,W-n0*.0012]),F+[tuple(i+24 for i in f[::-1]) for f in F],np.concatenate([C,C*.92])))
    return L
# ---- orejas-aleta, melena rosa que vira a turquesa, bucles, dos coletas largas con perlas y estrella de mar
for s in(1,-1): cab(aletaR(sobre(s*88,.42,-.02),[([s*.72,.10,.86],1.),([s*.94,.16,.44],1.12),([s*1.,.20,.0],1.),([s*.85,.20,-.42],.76)],.118,CO,C2)+[(*elip(sobre(s*88,.42,.02),(.018,.022,.028),8,12),'#fbe0d6')],'orejaA','piel')
casco(lo=.82,lat=.44,nuca=.16,vol=.075,surcos=20,col=PE,peina=.8)
for i,(a0,a1,u1,w_) in enumerate(((-5,-18,.60,.034),(-7,-38,.48,.036),(-9,-58,.32,.034),(3,10,.62,.032),(5,30,.52,.036),(8,52,.36,.034))): gordo([sobre(a0,.94,.08),sobre(a0+(a1-a0)*.4,.87,.18),sobre(a0+(a1-a0)*.8,.74,.205),sobre(a1,u1+.07,.18),sobre(a1*1.10,u1-.05,.18),sobre(a1*1.02,u1-.13,.155)],w_,.018,col=[PE,P2,PE][i%3],pt=P3,g0=.45,g1=.8,n=13,punta=.22)
for s in(1,-1):
    k=f'la{s}';b=sobre(s*70,.42,.15);LK=[b,b+[s*.020,-.026,-.11],b+[s*.004,-.036,-.23],b+[s*.030,-.040,-.35],b+[s*.012,-.036,-.45]];cadena(k,'head',np.array(LK)+O,r=.02,g=4,k=6.5,kf=.6,d=.9,c=1|2|32);gordo([sobre(s*56,.80,.12),sobre(s*68,.60,.17)]+LK,.034,.019,col=PE,pt=T3,g0=.55,g1=.85,n=17,cad=k,punta=.18)
    kb=sobre(s*118,.72,.16);cab([(*torno(kb,[(-.012,.034),(-.006,.041),(.006,.041),(.012,.034)],16,alinea([0,0,1],nor([s*.75,.5,.2]))),OR)]+[(*elip(kb+alinea([0,0,1],nor([s*.75,.5,.2]))@np.array([np.cos(q)*.043,np.sin(q)*.043,0]),(.0085,)*3,6,9),PR) for q in np.arange(9)*2*PI_/9],'gomaP','brillo')
    for i in range(5): q=i*2.5;r_=.024*np.sqrt((i+.6)/5);o=np.array([np.cos(q)*r_,np.sin(q)*r_,np.sin(q*1.3)*r_]);kn=f'cl{s}{i}';l_=.74+.10*np.sin(i*2.1);L=np.array([kb+o*.4,kb+[s*.075,.050,.035]+o,kb+[s*.135,.085,-.10]+o*1.6,kb+[s*.125+.03*np.sin(i),.095,-.10-l_*.35]+o*2.0,kb+[s*.165,.100,-.10-l_*.68]+o*2.2,kb+[s*.140+.04*np.sin(i*1.7),.11,-.10-l_]+o*2.6]);cadena(kn,'head',L+O,r=.026,g=3.4,k=5.5,kf=.6,d=.92,c=1|2|32|64);gordo(L,.050,.030,col=[PE,P2,PE,P3][i%4],pt=[T3,TE,T4][i%3],g0=.42,g1=.80,n=20,cad=kn,punta=.14)
    p=sobre(s*92,.20,.04)+[s*.010,-.004,-.0];cab([(*elip(p,(.0065,)*3,6,8),OR)]+[(*elip(p+[0,0,-.016-.014*j],(.0085-.0012*j,)*3,6,9),PR if j%2==0 else CO) for j in range(4)],'pendP','brillo')
# astas de coral ramificadas con polipos y perlas
AC=[];PO=[];rg=np.random.default_rng(4)
def rama_(p,d,l,r,niv,s):
    d=nor(d);q=p+d*l*.55+np.array([s*.008*niv,-.004,.004]);e=p+d*l+np.array([s*.012,0,.012]);L=spl([p,q,e],9);v,f,t,a=tubo(L,lambda t,z:r*(1-.30*t)*(1+.07*np.sin(t*24+z*2)),up=(0,-1,.1),m=9);AC.append((v,f,mix(hx(CO),hx(C3),suave(t*(.35+.25*niv)))))
    for i in(3,6): PO.append((*elip(L[i]+nor([rg.uniform(-1,1),-1,rg.uniform(-.3,.6)])*r*.9,(.0052,)*3,4,7),C2))
    if niv<2:
        rama_(L[-1]-d*.006,[d[0]+s*.75,d[1]-.10,d[2]*.75+.15],l*.72,r*.72,niv+1,s);rama_(L[-1]-d*.006,[d[0]-s*.55,d[1]-.05,d[2]+.35],l*.66,r*.70,niv+1,s)
        if niv==0: rama_(L[4],[d[0]+s*1.0,-.25,.45],l*.50,r*.60,2,s)
    else: PO.append((*elip(e+d*.010,(r*1.15,)*3,8,11),PR))
for s in(1,-1): rama_(sobre(s*34,.90,.05)-np.array([0,0,.01]),[s*.32,-.06,1.],.135,.0205,0,s);b=sobre(s*34,.90,.08);AC.append((*torno(b,[(-.012,.029),(-.004,.034),(.008,.031),(.014,.024)],14,giro(4,s*18)),OR))
cab(AC,'astas','plas');cab(PO,'polipos','brillo')
# diadema de perlas con vieira y estrella de mar en el pelo
G_=[(*elip(sobre(a,.80+.028*np.cos(np.radians(a)*1.2),.195),(.0105 if i%2 else .0080,)*3,7,10),PR if i%2 else T3) for i,a in enumerate(np.linspace(-92,92,27)) if abs(a)>9];p=sobre(0,.84,.225);G_+=concha(p,FR@giro(8),.036,OR,CO)+[(*elip(p+[0,-.016,-.024],(.0105,)*3,8,11),PR)]
for i,a in enumerate((-50,-30,30,50)): q=sobre(a,.72-.01*abs(i-1.5),.20);G_+=[(*tubo([sobre(a,.805,.195),q],.0020,m=4)[:2],OR),(*tubo([q,q+[0,-.001,-.012],q+[0,0,-.026]],lambda t,z:.0075*np.sin(PI_*np.clip(t*.75+.05,0,1))+.0004,m=7)[:2],AG)]
cab(G_,'diademaC','brillo');p=sobre(-58,.76,.235);n_=nor(p-np.array([0,.02,.60*HC]));R=alinea([0,0,1],n_);v,f=placa(np.zeros(3),estrella(.042,.42),.007);v=v@np.array([[1,0,0],[0,0,1],[0,-1,0]],float).T;cab([(v@R.T+p,f,'#ffb24a')]+[(*elip(p+R@np.array([np.sin(q)*r_,np.cos(q)*r_,.008]),(.0034,)*3,4,6),O3) for q in np.arange(5)*2*PI_/5 for r_ in(.010,.021,.030)],'estrellaMar','plas')
# ---- corpino de escamas con vieiras, escote de coral, gargantilla de perlas, hombros de medusa
def esca(Q,c): a=np.arctan2(Q[:,0],-(Q[:,1]-cw0))/(2*PI_)*20;z=(Q[:,2]-Z(0))/.048;f_=np.floor(z);x=(a+.5*(f_%2))%1-.5;y=z%1;return (.085-np.abs(np.hypot(x,y-1.02)-.62))*.030
cr=lambda Q,c:np.where(bw(c)>.30,-1,np.minimum(Q[:,2]-Z(.0)+.065*np.clip(1-np.abs(Q[:,0])/.10,0,1)*(Q[:,1]<cw0),Z(.80)+.024*np.sin(np.clip(np.abs(Q[:,0])/.12,0,1)*PI_)*(Q[:,1]<cw0+.03)-Q[:,2]))
CB=prenda('corpino',cr,.013,TE,suav=8,dec=.42,sub=1,borde=.012,forro=T2,gl=.24,pliegues=arruga(.1),mat='plas',zonas=[(esca,T3)]);[filo(CB,l_,.0062,OR,alto=.011,mat='metal',nom='ribC') for l_ in CB.lz]
G_=[]
for s in(0,): p,n_,_=sobre_prenda(CB,frente(.70,0,.03));n_=nor(n_);z_=nor(np.array([0,0,1.])-n_*n_[2]);x_=np.cross(z_,n_);G_+=concha(np.asarray(p)+n_*.008,np.column_stack([x_,z_,n_]),.078,C3,CO)
p,n_,_=sobre_prenda(CB,frente(.60,0,.03));G_+=[(*elip(np.asarray(p)+[0,-.016,-.006],(.0150,)*3,9,12),PR)]+[(*elip(np.asarray(p)+[0,-.012-.0*i,-.034-.021*i],(.0095-.0010*i,)*3,7,10),[T4,PR,T4,PR,T4][i]) for i in range(5)];cose(CB,G_,nom='vieiras',mat='brillo',ref=p)
for x0,x1 in((.052,.030),(.100,.082)):
    for s in(1,-1): costura(CB,[frente(z,s*np.interp(z,[.05,.56],[x1,x0]),.03) for z in(.50,.36,.22,.08)],.0040,OR,alto=.007,mat='metal',nom='varilla',n=16)
G_=[];e_=elipse(.80,.020)
for i in range(30): a=i/30*2*PI_;p=e_(a)+[0,0,.020*np.sin(np.clip(abs(((a+PI_)%(2*PI_))-PI_)/1.0,0,1)*PI_)*(np.cos(a)>.3)+.008];o=np.array([np.sin(a),-np.cos(a),0]);d=nor(o*.5+[.25*np.sin(i*2.3),0,.9]);l_=.030+.012*(i%3);G_+=[(*tubo([p-o*.006,p+d*l_*.6,p+d*l_+[.006*np.sin(i*3),0,0]],lambda t,q:.0072*(1-t*.45),m=6)[:2],[CO,C3,CO,C2][i%4]),(*elip(p+d*l_,(.0055,)*3,5,7),P3)]
fijo(G_,'spine02','arrecife','plas')
for j,(r_,z_,g_,n_c) in enumerate(((.062,1.185,.0072,22),(.070,1.13,.0090,20))): fijo([(*elip([np.sin(a)*r_,yn-.004-np.cos(a)*r_*1.05,Z(z_)-(.008+.022*j)*np.cos(a)],(g_,)*3,5,8),PR if i%2 else [T3,C3][j]) for i,a in enumerate(np.arange(n_c)*2*PI_/n_c)],'neck01' if j==0 else 'spine01','perlasC','brillo')
p=np.array([0,yn-.090,Z(1.055)]);fijo(concha(p,FR@giro(10),.026,OR,CO)+[(*tubo([p+[0,-.008,-.018],p+[0,-.010,-.034],p+[0,-.009,-.054]],lambda t,z:.0090*np.sin(PI_*np.clip(t*.75+.05,0,1))+.0004,m=8)[:2],AG)],'spine01','colganteC','brillo')
def medusa(c,R,r,cs,n_t,l,padre,kn,m=20,rz=.72):
    """campana de medusa con borde rizado y tentaculos con huesos"""
    T_=np.linspace(0,1,7);A_=np.linspace(0,2*PI_,m,endpoint=False);V=np.concatenate([np.stack([np.sin(A_)*r*np.sin(t*1.70)*(1+.05*np.cos(A_*m/2.5)*t),-np.cos(A_)*r*np.sin(t*1.70)*(1+.05*np.cos(A_*m/2.5)*t),np.full(m,r*rz*np.cos(t*1.70))+.0*A_],1) for t in T_]);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(6) for j in range(m)];tt=np.repeat(T_,m);C=mix(hx(cs[0]),hx(cs[1]),suave(tt*1.1));C[(tt>.35)&(tt<.7)&(np.tile(np.arange(m)%4==0,7))]=hx(cs[2]);n0=normales(V,F);F=F if (n0*V).sum(1).mean()>0 else [f[::-1] for f in F];M_=len(V);L=[(np.concatenate([V,V*.95])@np.asarray(R).T+c,F+[tuple(i+M_ for i in f[::-1]) for f in F],np.concatenate([C,np.tile(hx(cs[2]),(M_,1))]))];bo=V[-m:];L.append((*tubo(np.concatenate([bo,bo[:1]])@np.asarray(R).T+c,.0068,up=np.asarray(R)[:,2],m=6,cap=False)[:2],cs[3]));return L,bo@np.asarray(R).T+c
for s in 'LR':
    sg=1 if s=='L' else -1;c=rama(s,'b')(.05)+np.array([-sg*.004,0,.022]);R=giro(0,sg*34);L,bo=medusa(c,R,.092,(P3,CO,T4,PR),0,0,None,None,m=20,rz=.62);fijo(L,{'upperarm01.'+s:.85,'spine01':.15},'medusaH','brillo')
    for i in range(6): p=bo[(i*3+(1 if s=='L' else 11))%20];k=f'th{s}{i}';l_=.17+.05*(i%2);cadena(k,'upperarm01.'+s,np.array([p,p+[sg*.012,0,-l_*.5],p+[sg*.016,0,-l_]]),r=.01,g=5,k=6,kf=.6,d=.88,c=2);TT=np.linspace(0,1,13);Q=np.array([p+[sg*.014*t+.006*np.sin(t*14+i),.006*np.cos(t*14+i),-l_*t] for t in TT]);v,f,t,a=tubo(Q,lambda t,q:.0062*(1-t*.65),m=5);mete('tentH',v,f,mix(hx(C3),hx(T3),suave(t)),'brillo',None,wc=reparte(k,v))
# ---- guantes de escamas con aletas, brazaletes de perlas
funda2('b',.96,9,.0055,TE,nom='guanteC',suav=2,sub=0,dec=.55,gl=.26,mat='plas',alto_=(OR,.0068,.012,'metal'))
for s in 'LR':
    fn=rama(s,'b');d=nor(fn(1.7)-fn(1.2));sg=1 if s=='L' else -1;b=fn(1.42)+[0,.030,0];fijo(aletaR(b-d*.060,[(-d*.30+np.array([sg*.10,.95,.0]),.72),(d*.10+np.array([sg*.10,1.,.0]),1.),(d*.55+np.array([sg*.08,.9,0]),1.12),(d*1.0+np.array([sg*.05,.6,0]),1.1)],.118,TE,T2),{'lowerarm01.'+s:1},'aletaB','piel');x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);fijo([(*elip(fn(1.86)+(x*np.cos(q)+y*np.sin(q))*.040,(.0095,)*3,6,9),PR if i%2 else CO) for i,q in enumerate(np.arange(13)*2*PI_/13)],{'lowerarm01.'+s:1},'perlasB','brillo')
# ---- falda-medusa: campana rosa translucida de volantes, sobrefalda turquesa de olas, tentaculos rizados con perlas
ol=lambda c1,c2,c3,n_:(lambda t,a,v:(lambda w:np.where((t>.955)[:,None],hx(PR),np.where((w>.84)[:,None],hx(c3),mix(hx(c1),hx(c2),suave(t*1.15)))))(t+.022*np.sin(a*n_)))
falda(.04,.94,.21,ol(A2,TE,T4,13),ang=(24,336),off=.022,nc=13,seg=4,n='fal',filas=22,forro=A2,r=.04,nt=20,tabla=.011)
falda(.05,.60,.22,ol(TE,T3,PR,15),ang=(16,344),off=.032,nc=13,seg=3,n='f2',filas=15,forro=T2,r=.04,nt=20,tabla=.012)
falda(.06,.31,.23,ol(CO,C3,PR,12),off=.040,nc=12,seg=2,n='f3',filas=12,forro=C2,r=.045,nt=18,tabla=.013)
A_=[]
for i in range(22): q,n_=enfal('f3',i*360/22,Z(.06)-.295,.006);A_.append((*elip(q-[0,0,.010],(.0105,)*3,7,10),PR if i%2 else T4))
cosef('f3',A_,'perlasF','brillo');A_=[]
for i,(an_,z_,r_) in enumerate(((58,.62,.036),(104,.70,.030),(150,.62,.034),(210,.68,.034),(256,.62,.030),(302,.70,.036))):
    q,n_=enfal('fal',an_,Z(.04)-z_,.006);z0_=nor(np.array([0,0,1.])-n_*n_[2]);R=np.column_stack([np.cross(z0_,n_),z0_,n_])
    if i%2==0: A_+=concha(q,R,r_,C3,CO,n=7)
    else: v,f=placa(np.zeros(3),estrella(r_,.44),.004);A_.append((v@np.array([[1,0,0],[0,0,-1],[0,1,0]],float).T@R.T*1.0+q,f,'#ffb24a'))
cosef('fal',A_,'tesoros','brillo');e_=elipse(.05,.052)
for i in range(12):
    a=(i+.5)/12*2*PI_;p=e_(a)+[0,0,-.02];o=np.array([np.sin(a),-np.cos(a),0]);k=f'tf{i}';l_=.62+.10*np.sin(i*2.3);kk=np.array([p,p+o*.18+[0,0,-l_*.33],p+o*.26+[0,0,-l_*.66],p+o*.30+[0,0,-l_]]);cadena(k,'pelvis',kk,r=.03,g=4,k=5.5,kf=.6,d=.91,c=64);C_=spl(kk,30);x=np.array([np.cos(a),np.sin(a),0]);Q=np.array([c+(x*np.sin(j*.75+i)+o*np.cos(j*.75+i))*.015*min(1,j/5) for j,c in enumerate(C_)]);v,f,t,b_=tubo(Q,lambda t,q:.0092*(1-t*.6),m=6);L=[(v,f,mix(hx(CO if i%2 else LI),hx(T4),suave(t*1.1)))]+[(*elip(Q[j],(.0125-.002*(j//9),)*3,6,9),PR) for j in(12,20,28)];v,f,c=une(L);mete('tentF',v,f,c,'brillo',None,wc=reparte(k,v))
cinto(.055,OR,off=.052,alto=.018,g=.0080,heb=None,mat='metal');q=elipse(.055,.066)(0);fijo(concha(q+[0,-.004,.004],FR,.044,OR,ON)+[(*elip(q+[0,-.022,-.012],(.0165,)*3,9,12),PR)]+[(*elip(elipse(.055,.066)(a),(.0085,)*3,6,9),PR if i%2 else CO) for i,a in enumerate(np.linspace(.5,2*PI_-.5,24))],'spine05','broche','brillo')
# ---- medias de escamas, botines de concha
pant(TE,z1=.02,t1=1.95,off=.004,sim=None,arr=0,dec=.6,sub=0,nom='medias',gl=.24,mat='plas',zonas=[(lambda Q,c:(.10-np.abs(np.hypot(((np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.165)/(2*PI_)*9+.5*(np.floor(Q[:,2]/.042)%2))%1)-.5,(Q[:,2]/.042)%1-1.02)-.60))*.024,T3)]);aro('p',.52,.012,.0085,OR,alto=.015,mat='metal');[fijo([(*elip(rama(s,'p')(.52)+[np.sin(q)*.108,-np.cos(q)*.108,-.012],(.0080,)*3,6,8),PR) for q in np.linspace(-1.3,1.3,9)],{'upperleg01.'+s:1},'perlasL','brillo') for s in 'LR']
calza(CO,OR,punta=PR,talon=C2,vira=OR,cordon=None,cana=.040,alto=.018,ancho=.88,afila=.7,taco=.035,puntera=.08,mat='brillo');[fijo(concha(np.array([bon('foot.'+s)[0],bon('foot.'+s)[1]-.062,P[cuer][(wf[s][cuer]>.5)][:,2].min()+.098]),FR@giro(-38),.030,T4,TE,n=7),{'foot.'+s:1},'conchaZ','brillo') for s in 'LR']
def mk(k,po,**q): return [po([(x+dx,u+.012),(x+dx+.011,u),(x+dx,u-.012),(x+dx-.011,u)],c_,.9) for s in(1,-1) for x,dx,u,c_ in((s*.225,0,.335,'#5ad8cc'),(s*.255,0,.312,'#8ed0ff'),(s*.232,0,.288,'#5ad8cc'),(s*.268,0,.340,'#b4f4e8'))] if k else None
termina();caraw(ojo=('#1a5a9a','#3ac0e8','#e0fff8'),ceja='#d8648c',cg=.017,ct=.03,ca=.02,labio='#d83e66',labio2='#f88aa0',parpado='#7ae8d8',rubor=.42,rub='#ff7a9a',bs='sonrisa',pest=1.5,eh=.090,marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'coral')
