cuerpo('sibila',g='f',edad=.3,mus=.25,peso=.35,pier=.25,hom=-.10,cint=.55,H=.310,piel='#c2508e',piel2='#7c2a6c',mano=.55)
PU,P2,P3,P4,P5,MO,M2,M3,NO,TU,T2,OR,ON,O3,NE,BL,CR,RS,CI,CC_,RO='#c2508e','#8a2f74','#f08cb8','#5a1c54','#ffc4d8','#4a34a0','#2a1c68','#7e62d4','#181238','#2ab8b4','#8af0e0','#f2c04a','#a8741e','#ffeaa8','#160f28','#fdf4ff','#ffd8e6','#ff8ab0','#7ae0ff','#d8f8ff','#e0406a'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.36);yn=bon('neck01')[1];rg=np.random.default_rng(12)
# ---- cabeza de pulpo: manto enorme echado atras, ojos hinchados con parpado pesado, sifon, boquita
e=Esc(.0060);e.elip(E3(0,.0,.140),E3(.112,.108,.092),PU,k=.03).elip(E3(0,.018,.215),E3(.110,.116,.080),PU,k=.05).elip(E3(0,.075,.300),E3(.124,.128,.105),PU,k=.06).elip(E3(0,.150,.350),E3(.082,.090,.075),PU,k=.06)
for s in(1,-1):
    e.elip(E3(s*.066,-.058,.182),E3(.050,.050,.048),PU,k=.030);e.elip(E3(s*.064,-.066,.104),E3(.040,.038,.032),PU,k=.035);e.elip(E3(s*.0620,-.092,.178),E3(.034,.032,.033),PU,k=.010).resta()
e.elip(E3(0,-.108,.128),E3(.012,.010,.009),P3,k=.012)
V,Tq=e.malla(7200);N=norm_(V,Tq);C=e.colores(V,.008);u=V/H_;q=ruido3(V,15,4);q2=ruido3(V,30,9);C[q>.24]=hx(P2);C[(u[:,1]<-.03)&(u[:,2]<.075)&(q<.1)]=hx(P3);C[(q2>.40)]=hx(P3)
CE=E3(1,1,1)*np.stack([rg.uniform(-.11,.11,40),rg.uniform(.0,.21,40),rg.uniform(.25,.44,40)],1);tr=cKDTree(V);pj=lambda p,o=.002:(lambda i:V[i]+N[i]*o)(tr.query(p)[1])
for c in CE: i=tr.query(c)[1];d=np.linalg.norm(V-V[i],axis=1);r=.010+.012*rg.random();C[d<r]=hx(P4);C[d<r*.55]=hx(P5)
en_cabeza(V,Tq,C,'manto','piel');gestos(man=E3(0,-.045,.100),par=E3(0,-.088,.178))
cab([(*tubo(spl([pj(E3(x,-.12,.112-.034*np.cos(x/.052*1.5))) for x in np.linspace(-.052,.052,11)],16),lambda t,q:.0042*H_*np.sin(PI_*np.clip(t*.86+.07,0,1))**.5,m=6)[:2],P4),(*elip(pj(E3(0,-.12,.084),-.004),E3(.026,.006,.010),8,12),'#4a1238')],'bocaS','piel');v,f=elip(pj(E3(0,-.12,.073),.0),E3(.025,.009,.0075),8,14);en_cabeza(v,tri_(f),RO,'labioS','brillo','man');cab([(*elip(pj(E3(s*.012,-.12,.091),.001),E3(.015,.006,.0055),7,10,giro(0,-s*8)),RO) for s in(1,-1)]+[(*elip(pj(E3(.040,-.1,.082),.001),E3(.0042,.003,.0042),5,7),NE)],'labioA','brillo')
for s in(1,-1):
    ojazo(E3(s*.0620,-.0800,.1800),.0430*H_,(s*.12,-1,.0),lad=s,iris='#123c4a',iris2='#3ac8b8',tam=.74,parp=MO,parp2=PU,sube=.52,baja=.22,ceja=6)
    G_=[]
    for i,a in enumerate(np.linspace(-.15,1.35,5)): b=E3(s*(.063+.036*np.sin(a)),-.120+.026*np.sin(a)**2,.186+.018*np.cos(a));d=np.array([s*(.2+.8*np.sin(a)),-.5,.35+.35*np.cos(a)]);G_.append((*tubo(spl([b,b+nor(d)*.015,b+nor(d)*.032+[0,0,.009]],6),lambda t,q:.0044*(1.04-t),m=5)[:2],NE))
    cab(G_,'pestS','pelo');gordo([E3(s*.022,-.112,.228),E3(s*.060,-.108,.243),E3(s*.102,-.066,.222)],.015,.010,col=P4,pt=P4,n=10,punta=.15,ref=E3(0,0,.15));cab([(*elip(pj(E3(s*.082,-.11,.118),-.001),E3(.017,.006,.011),8,12,giro(0,0,s*25)),RS)]+[(*elip(pj(E3(s*(.076+.009*k),-.11,.119+.003*k),.004),E3(.0024,.002,.0024),4,6),OR) for k in range(3)],'colS','piel')
# ---- turbante: vueltas de seda con estrellas, ojo de cristal, media luna, tules y pendientes
hc=E3(0,.020,.238);Rh=giro(-14);T8=lambda v:hc+np.asarray(v,float)@Rh.T;AC=[]
for j in range(6):
    r=(.121+.004*np.sin(j*1.2))*H_;L=[[np.sin(t)*r,-np.cos(t)*r*1.02,(-.012+.0125*j)*H_+.012*H_*np.sin(t*1+(-1)**j*.7)+.010*H_*np.cos(t)*(-1)**j] for t in np.linspace(0,2*PI_,50)];k=(M2,MO,M3,MO,TU,M2)[j];v,f,t,a=tubo(T8(L),lambda t,q:.0180*H_*(1+.08*np.sin(q*3+t*44)),up=Rh[:,2],m=10,cap=False);AC.append((v,f,np.where(((np.sin(t*2*PI_*17+j)>.93)&(np.abs(np.sin(a*1.5+j))<.5))[:,None],hx(O3),np.where((np.sin(a*3+t*44)<-.72)[:,None],oscuro(k,.32),hx(k)))))
cab(AC,'turbS','tela');p=T8([0,-.150*H_,.020*H_]);R=giro(76);AC=[(*torno(p,[(-.008,.030),(.004,.034),(.010,.026),(.012,.0)],22,R),OR),(*elip(p+[0,-.014,.002],(.021,.013,.024),9,14),CI),(*elip(p+[0,-.026,.002],(.0085,.004,.018),7,10),NO),(*elip(p+[-.009,-.024,.013],(.005,.003,.005),5,7),'#ffffff')]+[(*tubo([p+R@np.array([np.cos(q)*.034,np.sin(q)*.034,.002]),p+R@np.array([np.cos(q)*(.052 if i%2 else .044),np.sin(q)*(.052 if i%2 else .044),.0])],lambda t,q_:.0055*(1.05-t),m=5)[:2],OR if i%2 else O3) for i,q in enumerate(np.arange(16)*PI_/8)]
Lm=[p+[np.sin(q)*.030,-.004,.074+np.cos(q)*.030] for q in np.linspace(2.3,2*PI_+.85-2*PI_+4.4,3)] if 0 else [p+[np.sin(q)*.030,-.002,.082-np.cos(q)*.030] for q in np.linspace(-2.2,2.2,17)];AC.append((*tubo(Lm,lambda t,q:.0105*np.sin(PI_*np.clip(t,.02,.98))+.0012,up=(0,-1,0),m=8)[:2],OR));v,f=placa(np.zeros(3),estrella(.013,.42),.005);AC.append((v+p+[0,-.002,.088],f,O3));cab(AC,'joyaS','metal')
for s in(1,-1):
    p=E3(s*.118,.0,.118);k=f'pnS{s}';cadena(k,'head',np.array([p,p-[0,0,.035],p-[0,0,.095]])+O,r=.012,g=7,k=6,kf=.6,d=.88,c=0);c=p-[0,0,.045];v,f,k_=une([(*tubo([p+[0,np.sin(q)*.010,-.008+np.cos(q)*.010] for q in np.linspace(0,2*PI_,13)],.0030,up=(1,0,0),m=5,cap=False)[:2],OR),(*tubo([c+[np.sin(q)*.026,0,-np.cos(q)*.026] for q in np.linspace(-2.1,2.1,17)],lambda t,q:.0095*np.sin(PI_*np.clip(t,.03,.97))+.001,up=(0,-1,0),m=7)[:2],OR),(*elip(c+[0,0,-.004],(.0085,)*3,7,10),CI),(*tubo([p-[0,0,.016],c],.0018,m=4)[:2],OR)]+[(*tubo([c-[x,0,.030],c-[x*1.1,0,.056]],.0026,m=5)[:2],O3) for x in(-.012,0,.012)]);mete('pendS',v+O,f,k_,'metal',None,wc=reparte(k,v+O))
def tent(k,padre,L,r,off,paso,nv,mir,seg=5,n=34,g=3,kk=8,col=PU,c=2|64,m=10):
    LL=spl(np.array(L),n);cadena(k,padre,spl(np.array(L[:-3] if len(L)>7 else L),seg)+off,r=r*.9,g=g,k=kk,kf=.55,d=.88,c=c);rad=lambda t:r*(1-np.asarray(t))**.72+.0040;v,f,t,a=tubo(LL,lambda t,q:rad(t),up=mir,m=m);q=ruido3(v,17,3);k_=np.where((np.cos(a)>.45)[:,None],hx(P3),np.where((q>.22)[:,None],hx(P2),hx(col)));G_=ventosas(LL,rad,lambda i,t:np.array(mir,float) if t<.68 else np.array(mir,float)*.4+[0,0,.6],nv,col=P5,col2=P2,t0=.08,t1=.93)
    v2,f2,c2=une([(v,f,k_)]+G_);mete('tent',v2+off,f2,c2,'piel',None,wc=reparte(k,v2+off))
# melena de tentaculos rizados
for i,(a,l_,rz) in enumerate(((62,.26,1),(-62,.24,1),(98,.36,1),(-98,.38,1),(135,.42,.8),(-135,.44,.8))):
    a_=np.radians(a);o=np.array([np.sin(a_),-np.cos(a_),0]);b=E3(o[0]*.098,o[1]*.098+.010,.095);L=[b-o*.02+[0,0,.02],b+o*.040+[0,0,-.030],b+o*.062-[0,0,l_*.40],b+o*.060-[0,0,l_*.72],b+o*.085-[0,0,l_*.95]];c=L[-1]+o*.030+[0,0,.018];L+=[c+o*np.cos(q)*r_-np.array([0,0,np.sin(q)*r_]) for q,r_ in zip(np.linspace(2.0,-3.6,6),np.linspace(.034,.012,6))];tent(f'tc{i}','head',L,.034 if i<2 else .040,O,0,9,tuple(o*1.0+[0,0,-.1]) if abs(a)<80 else tuple(o),g=2,kk=10,c=1|2|32)
# ---- tunica de noche con constelaciones, mangas de farol, cuello de estrella, chal de flecos y corse
def cielo(Q,c,k): return .5
est=[(rg.uniform(-.19,.19),rg.uniform(0,.9),rg.uniform(.004,.010)) for _ in range(46)]
TN=top(MO,z0=.0,manga=1.62,cuello=-.036,off=lambda Q,c:.014+.034*np.clip(np.sin(PI_*np.clip((bz(c)-.55)/1.05,0,1)),0,1)*(bw(c)>.35),pico=.05,pw_=.07,arr=.9,dec=.45,sub=1,nom='tunS',forro=TU,sim=dict(frames=14,sobra=.04,rig=12),puno=(OR,.0095,.016,'metal'),ribc=(OR,.0090,.014,'metal'),zonas=[(lambda Q,c:np.max([r-np.hypot(Q[:,0]-x,Q[:,2]-Z(z)) for x,z,r in est],0)*1.,O3),(lambda Q,c:np.where(bw(c)>.4,.045-np.abs(bz(c)-1.46),-1),TU),(lambda Q,c:np.where((bw(c)>.4)&(np.abs(((bz(c)*7)%1)-.5)<.07)&(bz(c)<1.4),.01,-1),M3)])
CO=top(NO,z0=.02,manga=.0,cuello=-.20,off=.026,arr=0,dec=.55,sub=1,nom='corseS',oculta=[lambda Q,c:Z(.56)+.05*np.exp(-(Q[:,0]/.07)**2)*(Q[:,1]<cw0)-Q[:,2]],zonas=[(lambda Q,c:.0045-np.abs((np.abs(Q[:,0])/.052)%1-.5)*.052,M3)]) if 0 else None
cinto(.30,NO,off=.026,alto=.085,g=.0110,mat='tela',pat=lambda t,a,v:np.where((np.abs(((t*18)%1)-.5)<.07)[:,None],hx(M3),hx(NO)));[cinto(z,OR,off=.034,alto=.0085,g=.0068,mat='metal') for z in(.135,.465)]
q0=elipse(.30,.048);G_=[]
for i in range(4): z=-.050+.032*i;G_+=[(*tubo([q0(s*.09)+[0,-.003,z],q0(-s*.09)+[0,-.006,z+.030]],.0032,m=5)[:2],OR) for s in(1,-1)]+[(*elip(q0(s*.09)+[0,-.003,z],(.006,)*3,6,8),ON) for s in(1,-1)]
fijo(G_,{'spine04':.5,'spine03':.5},'cordS','metal')
# chal de tul con flecos sobre los hombros
def chal(a,t): sh=abs(bon('upperarm01.L')[0]);w=np.array([np.sin(a)*(.110+(sh+.050-.110)*suave(t*1.6)),yn+.010-np.cos(a)*(.112+.095*suave(t*1.3)),Z(1.10)-.030*t-.150*t**1.6-.05*t*np.cos(a)*(np.cos(a)>0)]);return w+[0,0,.008*np.sin(a*9)*t]
panel('chal','spine01',None,None,TU,(26,334),nc=10,seg=2,filas=12,rec=chal,g=5,k=16,kf=.7,d=.86,forro=M2,pat=lambda t,a,v:np.where((t>.90)[:,None],hx(OR),np.where((np.abs(((np.degrees(a)/14)%1)-.5)+np.abs(((t*4)%1)-.5)<.17)[:,None],hx(T2),hx(TU))),r=.03,c=2)
ce=[o for o in OB if o['n']=='chal'][0];Mf=max(16,30);G_=[];bv=ce['V'][-Mf:]
for i in range(Mf-1):
    for h in(0,.5): p=bv[i]*(1-h)+bv[i+1]*h;G_.append((*tubo([p+[0,0,.004],p-[0,0,.050+.008*(i%2)]],lambda t,q:.0046-.002*t,m=5)[:2],[OR,O3,T2][i%3]))
cosef('chal',G_,'flecS','tela')
# medallon ojo con cadena
QL=[sobre_prenda(TN,q)[:2] for q in ([s_*np.sin(t)*.090,-.3,Z(1.02-.36*np.cos(t))] for s_,t in [(1,t) for t in np.linspace(-1.5,1.5,17)])];G_=[(*tubo(spl([np.asarray(p)+nor(np.asarray(n))*.030 for p,n in QL],40),lambda t,q:.0035+.0015*np.sin(t*250),m=6)[:2],OR)];p=np.asarray(QL[8][0])+nor(np.asarray(QL[8][1]))*.034-[0,0,.018];G_+=[(*torno(p,[(-.006,.022),(.003,.025),(.008,.019),(.009,0)],18,giro(90)),OR),(*elip(p+[0,-.010,0],(.0165,.009,.0165),8,12),CC_),(*elip(p+[0,-.018,0],(.008,.004,.0085),7,10),MO)];fijo(G_,{'spine01':.5,'spine02':.5},'medS','metal')
# ---- falda de noche con luna, y ocho tentaculos que asoman por debajo y sostienen la bola
def kf(t,a,v):
    d=np.degrees(a);C=np.tile(hx(MO),(len(t),1));C=mix(C,hx(M2)[None],1.*(t>.45+.05*np.sin(d/13)));C=mix(C,hx(NO)[None],1.*(t>.72+.05*np.sin(d/9+2)));q=np.abs(((d/12+.5*np.floor(t*8))%1)-.5)+np.abs(((t*8)%1)-.5)*.8;C[q<.12]=hx(O3);C[t>.93]=hx(OR);C[(t>.89)&(t<.912)]=hx(TU);return C
falda(.14,.56,.19,kf,off=.026,nc=13,seg=3,n='fs',filas=38,forro=P4,nt=26,tabla=.010,r=.05)
for i in range(6):
    a_=np.radians([38,-38,92,-92,146,-146][i]);o=np.array([np.sin(a_),-np.cos(a_),0]);b=elipse(-.10,-.05)(a_);h_=b[2]-(suelo if 'suelo' in globals() else P[:,2].min());L=[b,b+o*.0-[0,0,h_*.34],b+o*.055-[0,0,h_*.64],b+o*.190-[0,0,h_*.86],b+o*.320-[0,0,h_*.90]];c=L[-1]+o*.012+[0,0,.044];L+=[c+o*np.sin(q)*r_-np.array([0,0,np.cos(q)*r_]) for q,r_ in zip(np.linspace(.6,5.4,6),np.linspace(.042,.014,6))];tent(f'ts{i}','pelvis',L,.047,np.zeros(3),0,11,(o[0]*.5,o[1]*.5,-1.),g=1.5,kk=12,c=0 if i<2 else 64,n=40)
# bola de cristal flotante con peana en el costado, sujeta por un tentaculo
b=elipse(.02,.03)(.95);L=[b,b+[.075,-.060,-.060],b+[.150,-.130,-.050],b+[.180,-.170,.020],b+[.160,-.190,.075]];tent('tbo','pelvis',L,.040,np.zeros(3),0,8,(-.3,-.4,1),g=0,kk=16,c=64,n=26);c=np.array(L[-1])+[-.010,-.004,.075]
v,f,k_=une([(*elip(c,(.066,)*3,16,24),CI),(*torno(c-[0,0,.066],[(-.020,.0),(-.018,.042),(-.006,.046),(.004,.034),(.016,.044),(.020,.040)],20),OR)]+[(*elip(c-[0,0,.066]+[np.cos(q)*.045,np.sin(q)*.045,-.012],(.0055,)*3,5,7),TU) for q in np.arange(8)*PI_/4]);k_[:len(elip(c,(.066,)*3,16,24)[0])]=(lambda w:np.where((ruido3(w,26,2)>.18)[:,None],hx(M3),np.where((ruido3(w,26,5)>.16)[:,None],hx(RS),hx(CI))))(elip(c,(.066,)*3,16,24)[0]);mete('bola',v,f,k_,'brillo',None,wc=[[('tbo',3,1.)]]*len(v) if 0 else reparte('tbo',v));v,f,k_=une([(*elip(c+[-.022,-.050,.028],(.016,.007,.012),7,10,giro(0,30,20)),'#ffffff'),(*elip(c+[-.034,-.052,.006],(.005,.003,.006),5,7),'#ffffff')]);mete('brilloB',v,f,k_,'luz',None,wc=reparte('tbo',v))
# cartas de tarot prendidas del corse
q=elipse(.18,.050)(-.75);G_=[]
for i,(a,k) in enumerate(((-26,MO),(-4,RO),(18,'#2a7a8a'))):
    R=giro(-6,a);p=q+[-.012+.006*i,-.006*i,.040];G_+=[(*caja(p+R@np.array([0,0,.018]),(.026,.0022,.040),R,.12),CR),(*caja(p+R@np.array([0,-.0026,.018]),(.021,.0014,.034),R,.1),k)];v,f=placa(np.zeros(3),estrella(.013,.4),.002);G_.append((v@R.T+p+R@np.array([0,-.0052,.020]),f,O3))
fijo(G_,'spine04','tarot','plas')
# manos con anillos, brazaletes de luna, piernas de media
for t_,k,g_ in((1.70,OR,.0060),(1.76,TU,.0050)): aro('b',t_,.012,g_,k,mat='metal')
for s in 'LR':
    for f_,k in((2,CI),(4,RO)): b0=bon(f'finger{f_}-1.{s}');b1=bon(f'finger{f_}-2.{s}');p=b0*.45+b1*.55;d=nor(b1-b0);fijo([(*tubo([p+alinea([0,0,1],d)@np.array([np.cos(q)*.0115,np.sin(q)*.0115,0]) for q in np.linspace(0,2*PI_,15)],.0030,up=tuple(d),m=5,cap=False)[:2],OR),(*elip(p+nor(np.cross(d,[1,0,0]))*.013*(1 if np.cross(d,[1,0,0])[1]>-9 else -1),(.0062,)*3,6,8),k)],{f'finger{f_}-1.{s}':1},'anilloS','metal')
funda2('p',.6,2.0,.005,P2,nom='mediaS',dec=.7,sub=0,zonas=[(lambda Q,c:.006-np.abs((pz(c)*9)%1-.5)*.05,P3)]);calza(M2,NO,punta=M3,talon=OR,vira=OR,cordon=None,cana=.0,alto=.016,ancho=1.0,afila=.6,mat='brillo');X['unas']=TU
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=PU)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'sibila')
