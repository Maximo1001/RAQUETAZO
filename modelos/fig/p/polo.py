cuerpo('polo',g='m',mus=.35,peso=.45,pier=.15,hom=.20,cint=-.15,H=.350,piel='#5cc4ee',piel2='#2a86c4',mano=.8)
RS,R2,R3,R4,AZ,Z2,Z3,Z4,CH,C2,C3,NT,N2,AM,A2,MD,M2,M3,CR,K2,VE,V2,RO,NE,OR,MO,TU='#fa6a98','#d43e74','#ffa8c4','#ffd4e2','#4cb8ec','#2482c4','#a0e4ff','#d8f6ff','#6a3a28','#442218','#94583c','#fffaf4','#e2d8e4','#ffd23e','#e89c1e','#e0b070','#b47c40','#f6d8a4','#fff2dc','#e4c898','#74d46a','#2f9c52','#e4304a','#2a1a30','#ff9a3a','#a26ae8','#4ae0c8'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.40);yn=bon('neck01')[1];rg=np.random.default_rng(6)
# ---- cabeza: polo de fresa con dos surcos, mordisco con dientes marcados, baño de chocolate que chorrea, nata, guinda y fideos
e=Esc(.0062);e.caja(E3(0,.0,.150),E3(.128,.090,.130),RS,k=.02,rd=.070*H_);e.caja(E3(0,.0,.075),E3(.128,.090,.075),RS,k=.02,rd=.050*H_)
for x in(-.050,.050): e.cap([E3(x,.094,.040),E3(x,.098,.250)],[.012*H_,.012*H_],R2,k=.006,n=12).resta()
for dx,dz,r in((.132,.286,.046),(.092,.312,.044),(.158,.236,.042),(.108,.272,.040)):
    for y in(-.06,0,.06): e.elip(E3(dx,y,dz),E3(r,.050,r),R4,k=.004).resta()
for s in(1,-1): e.elip(E3(s*.050,-.096,.158),E3(.031,.016,.033),RS,k=.008).resta()
V,Tq=e.malla(6400);N=norm_(V,Tq);u=V/H_;C=np.tile(hx(RS),(len(V),1));q=ruido3(V,18,2);C[q>.28]=hx(R3);C[q<-.32]=hx(R2)
dm=np.min([np.hypot(u[:,0]-dx,u[:,2]-dz)-r for dx,dz,r in((.132,.286,.046),(.092,.312,.044),(.158,.236,.042),(.108,.272,.040))],0);mor=(dm<.004)&(u[:,0]>.03);C[mor]=hx(R4);C[mor&(ruido3(V,46,4)>.2)]=hx('#ffffff')
an=np.arctan2(u[:,0],-u[:,1]);gt=.222+.018*np.sin(an*3+1)+.022*np.abs(np.sin(an*5+.4))**.6*-1;cho=(u[:,2]>gt)&~mor;C[cho]=hx(CH);C[cho&(ruido3(V,14,7)>.25)]=hx(C3);C[(np.abs(u[:,2]-gt)<.006)&~mor]=hx(C2);en_cabeza(V,Tq,C,'poloH','brillo');tr=cKDTree(V);pj=lambda x,z,o=.003,y=-.2:(lambda i:V[i]+N[i]*o)(tr.query(E3(x,y,z))[1])
G_=[]
for a,l_ in((-2.7,.05),(-2.1,.07),(-1.5,.05),(-1.05,.075),(-.66,.040),(-.20,.022),(.10,.030),(.55,.034),(.98,.060),(1.5,.05),(2.1,.07),(2.7,.045)):
    zz0=.232;p0=np.array([np.sin(a)*.2,-np.cos(a)*.2]);pb=V[tr.query(E3(np.sin(a)*.2,-np.cos(a)*.2,zz0+.004))[1]]+[np.sin(a)*.004,-np.cos(a)*.004,0];pts=[pb-[0,0,l_*1.25*H_*t] for t in(0,.5,1)];G_.append((*tubo(pts,lambda t,q:.0135*H_*(.85+.35*t**2)*np.sqrt(np.clip(1-np.clip((t-.86)/.16,0,1)**2,.04,1)),m=9)[:2],CH))
cab(G_,'gotasCh','brillo');G_=[]
FI=[AM,TU,NT,MO,VE,RS,OR]
for i in range(64):
    a=rg.uniform(0,2*PI_);z=rg.uniform(.236,.300);r=.2;k=tr.query(E3(np.sin(a)*r,-np.cos(a)*r,z))[1]
    if (np.abs(C[k]-hx(CH)).sum()<.5)|(np.abs(C[k]-hx(C3)).sum()<.05): x=nor(np.cross(N[k],rg.normal(size=3)));p=V[k]+N[k]*.003;G_.append((*tubo([p-x*.0085,p+x*.0085],.0034,m=5)[:2],FI[i%7]))
cab(G_,'fideos','brillo')
c0=E3(-.036,.0,.276);NA_=[]
for j,(z,r_,g_) in enumerate(((0,.052,.024),(.030,.036,.021),(.056,.020,.017))): L=[c0+E3(np.cos(t)*r_*(1-.10*t/6.3),np.sin(t)*r_*(1-.10*t/6.3)*.92,z+.010*t/6.3) for t in np.linspace(0,2*PI_,27)];v,f,t,a=tubo(L,lambda t,q,g_=g_:g_*H_*(1+.12*np.cos(q*5+t*30)),up=(0,0,1),m=15);NA_.append((v,f,np.where((np.cos(a*5+t*30)<-.5)[:,None],hx(N2),hx(NT))))
NA_.append((*tubo([c0+E3(0,0,.056),c0+E3(.004,0,.082),c0+E3(-.004,.0,.098)],lambda t,q:.020*H_*(1-t)**.7+.002,m=10)[:2],NT));cab(NA_,'nata','brillo')
c=c0+E3(.040,-.022,.054);cab([(*elip(c,E3(.024,.024,.022),12,18),RO),(*elip(c+E3(-.009,-.018,.010),E3(.006,.004,.005),6,8),'#ffd0d8'),(*tubo(spl([c+E3(0,0,.018),c+E3(.010,.002,.048),c+E3(.034,.004,.068)],9),.0030,m=6)[:2],V2)],'guinda','brillo');v,f,k=cierra2([pluma1(c+E3(.034,.004,.068),[1,.1,-.15],[0,0,1],.040,.013,VE,pt=V2,curva=.1,m=6)]);cab([(v,f,k)],'hojaG','pelo')
q=c0+E3(-.044,.014,.030);Rq=giro(0,-26);ba=[(*torno(q+Rq@np.array([0,0,.035]),[(-.075,.0100),(.075,.0100),(.076,0)],12,Rq),MD)]+[(*torno(q+Rq@np.array([0,0,-.010+.024*i]),[(-.004,.0115),(.004,.0115)],12,Rq,cap=False),CH) for i in range(5)];cab(ba,'barquillo','plas')
# cara: ojos grandes, cejas de regaliz, mofletes, boca con mandibula de hielo que baja, gota de sudor
gestos(man=E3(0,-.040,.100),par=E3(0,-.088,.158))
for s in(1,-1):
    ojo3(E3(s*.0500,-.0830,.1580),.0350*H_,(s*.18,-1,.0),'#ffffff','#2a78d8','#8ad0ff',tam=.86,parp=R2,parp2=R3,ceja=-6,lad=s,sube=.44,baja=.76)
    gordo([E3(s*.018,-.098,.206+.004*(s<0)),E3(s*.050,-.102,.222+.010*(s<0)),E3(s*.084,-.092,.206+.010*(s<0))],.013,.010,col=C2,pt=CH,n=9,punta=.4,ref=E3(0,0,.17));cab([(*elip(pj(s*.084,.116,-.001),E3(.0185,.006,.0135),8,14,giro(0,0,s*10)),R2),(*elip(pj(s*.084,.116,-.001)+E3(-.006,-.005,.004),E3(.005,.002,.0035),5,7),R4)],'colP','piel')
Lm=[E3(x,-.0935+.10*x*x*6,.112-.020*np.cos(x/.050*PI_/2)) for x in np.linspace(-.050,.050,13)];cab([(*tubo(spl(Lm,24),lambda t,q:.0050*H_*np.sin(PI_*np.clip(t*.88+.06,0,1))**.5,up=(0,-1,0),m=7)[:2],NE)],'bocaP','piel');v,f=elip(E3(0,-.0885,.082),E3(.030,.008,.014),8,16);cab([(v,f,NE)],'bocaP2','piel');v,f=elip(E3(0,-.0900,.070),E3(.029,.012,.011),8,16);en_cabeza(v,tri_(f),RS,'labioP','brillo','man');v,f=elip(E3(0,-.0935,.078),E3(.017,.007,.006),7,12);en_cabeza(v,tri_(f),'#c83060','lenguaP','piel','man')
cab([(*caja(E3(0+.012*k,-.0925,.0895),E3(.0052,.0035,.0050),None,.3),NT) for k in(-1,0,1)],'dientesP','brillo')
for x,z,l_,k in((.118,.190,.016,Z3),(-.121,.112,.014,R4)): p=pj(x,z,.002,-.05);cab([(*tubo([p+[0,0,.016],p+[0,-.002,0],p-[0,.002,.012]],lambda t,q:.0085*np.sin(PI_*np.clip(t*.72+.02,0,1))**.8+.0006,m=9)[:2],k)],'gotaS','brillo')
# orejeras de caramelo en espiral
for s in(1,-1):
    p=E3(s*.132,.0,.150);R=giro(0,s*90);AC=[(*torno(p,[(-.006,.036),(.004,.042),(.014,.040),(.020,.030),(.022,0)],26,R),NT)]
    for k in range(6): a0=k*PI_/3;w=[p+R@np.array([np.cos(a0+t*1.1)*(.006+.031*t),np.sin(a0+t*1.1)*(.006+.031*t),.0215-.004*t**2.5]) for t in np.linspace(0,1,8)];AC.append((*tubo(w,lambda t,q:np.sqrt(1/((np.cos(q)/.0024)**2+(np.sin(q)/(.0025+.0065*t))**2)),up=tuple(R[:,2]),m=8)[:2],[RO,VE][s>0]))
    cab(AC,'caramelo','brillo')
D_=[E3(np.sin(a)*.150,.002,.150+np.cos(a)*.176) for a in np.linspace(-1.38,1.38,27)]
# ---- cuerpo-polo de dos sabores: fresa arriba, azul abajo con frontera ondulada, surcos, escarcha y gotas
fr=lambda Q:Z(.44)+.022*np.sin(np.arctan2(Q[:,0],-(Q[:,1]-cw0))*5)
zz_=np.linspace(Z(0),Z(1.10),44);nq=72;V=[]
for zq in zz_:
    t=(zq-zz_[0])/(zz_[-1]-zz_[0]);k=min(1,(1-(1-min(1,(t+.02)/.13))**2)**.5)*min(1,(1-(1-min(1,(1.0-t+.015)/.17))**2)**.5);ho=.030*np.exp(-((zq-Z(.90))/.07)**2)
    for a in np.linspace(0,2*PI_,nq,endpoint=False):
        rx,ry=(.166+ho)*(.35+.65*k),.110*(.30+.70*k);r=(abs(np.sin(a)/rx)**4+abs(np.cos(a)/ry)**4)**-.25;x,y=np.sin(a)*r,-np.cos(a)*r;su=.013*np.exp(-((abs(x)-.062)/.012)**2)*(abs(np.cos(a))>.4)*np.clip((zq-Z(.10))/.03,0,1)*np.clip((Z(.95)-zq)/.03,0,1);V.append([x,cw0+.004+y*(1-su/.11),zq])
V=np.array(V);Tq=[]
for r in range(43):
    for c in range(nq): a=r*nq+c;b=r*nq+(c+1)%nq;Tq+=[(a,b,b+nq),(a,b+nq,a+nq)]
Tq=np.array(Tq);n0=len(V);V=np.vstack([V,[[0,cw0,Z(0)-.004],[0,cw0,Z(1.10)+.006]]]);Tq=np.vstack([Tq,[(n0,(c+1)%nq,c) for c in range(nq)],[(n0+1,43*nq+c,43*nq+(c+1)%nq) for c in range(nq)]]);N=norm_(V,Tq);q=ruido3(V,14,3);q2=ruido3(V,15,8);az=V[:,2]<fr(V);C=np.tile(hx(RS),(len(V),1));C[q>.30]=hx(R3);C[q<-.36]=hx(R2);C[az]=hx(AZ);C[az&(q2>.26)]=hx(Z3);C[az&(q2<-.34)]=hx(Z2);C[np.abs(V[:,2]-fr(V))<.0065]=hx(MO);sur=(np.abs(np.abs(V[:,0])-.062)<.0085)&(V[:,2]>Z(.10))&(V[:,2]<Z(.94))&(np.abs(N[:,1])>.3);C[sur]=C[sur]*.72;fijo([(*elip(rama(q,'b')(.10),(.070,.066,.068),14,20),RS) for q in ('L',)],{'upperarm01.L':.75,'spine01':.25},'homPo','brillo');fijo([(*elip(rama(q,'b')(.10),(.070,.066,.068),14,20),RS) for q in ('R',)],{'upperarm01.R':.75,'spine01':.25},'homPo','brillo');mete('poloB',V,[tuple(t) for t in Tq],C,'brillo',pw(V,k=16))
BO=type('M',(),{})();BO.V=V;BO.w=pw(V,k=16);trB=cKDTree(V);sobP=lambda p:(lambda i:(V[i],N[i],0))(trB.query(np.asarray(p,float))[1]);funda2('b',.0,.43,.022,RS,nom='mangaPo',suav=6,sub=1,dec=.5,mat='brillo',gl=.4)
G_=[]
for i in range(26): a=i*2.39996;z=Z(.02+.86*((i*.618)%1));e_=elipse((z-Z(0))/(Z(1)-Z(0)),.0) if 0 else None;p,n1,_=sobP([np.sin(a)*.25,cw0-np.cos(a)*.25,z]);n1=nor(np.asarray(n1));G_.append((*elip(np.asarray(p)+n1*.001,(.0050+.003*(i%3),.004,.0062+.004*(i%3)),6,9,alinea([0,1,0],n1)),NT if i%2 else Z4))
fijo(G_,{'spine03':.5,'spine02':.5},'gotitas','brillo')
# chorretones en el bajo y mangas derritiendose
G_=[]
for i in range(13): a=i/13*2*PI_;p=np.array([np.sin(a)*.158,cw0+.004-np.cos(a)*.108,Z(.03)]);l_=.030+.034*(.5+.5*np.sin(i*2.7));G_.append((*tubo([p+[0,0,.03],p,p-[0,0,l_]],lambda t,q:.0150*(.8+.35*t)*np.sqrt(np.clip(1-np.clip((t-.84)/.17,0,1)**2,.03,1)),m=8)[:2],AZ))
fijo(G_,'spine05','chorreo','brillo')
for s in 'LR':
    fn=rama(s,'b');d=nor(fn(.8)-fn(.2));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);G_=[]
    for i in range(9): a=i/9*2*PI_;o=x*np.cos(a)+y*np.sin(a);l_=.024+.030*(.5+.5*np.sin(i*2.9));G_.append((*tubo([fn(.36)+o*.066,fn(.44)+o*.067,fn(.44)+o*.064+d*l_],lambda t,q:.0140*(.85+.3*t)*np.sqrt(np.clip(1-np.clip((t-.84)/.17,0,1)**2,.03,1)),m=8)[:2],RS))
    fijo(G_,{'upperarm01.'+s:1},'mangaP','brillo')
# ---- brazos de hielo azul con bandas, manoplas de lana, muñequera de tenis
funda2('b',.40,1.72,lambda Q,c:.006+.005*np.sin(bz(c)*13)**2,AZ,nom='brazoP',suav=2,sub=1,dec=.5,mat='brillo',gl=.4,zonas=[(lambda Q,c:np.where(ruido3(Q,18,3)>.20,.01,-1),Z3),(lambda Q,c:np.where(ruido3(Q,16,9)>.34,.01,-1),Z2)])
funda2('b',1.66,9,.0070,NT,nom='manopP',suav=3,sub=0,dec=.7,alto_=(RO,.0115,.018));aro('b',1.60,.016,.0100,NT,alto=.015);aro('b',1.60,.022,.0040,VE,alto=.005);X['unas']=None
for s in 'LR':
    w=bon('wrist.'+s);k3=bon('finger3-1.'+s);k2=bon('finger2-1.'+s);k5=bon('finger5-1.'+s);d=nor(k3-w);kk=nor((k5-k2)-((k5-k2)@d)*d);n=np.cross(d,kk);n=n if n@(bon('finger3-3.'+s)-k3)<0 else -n;R=np.column_stack([kk,d,n]);p=w*.5+k3*.5+n*.0225;v,f=placa(np.zeros(3),estrella(.019,.46),.004);fijo([(np.array([p+R@np.array([q[0],q[2],-q[1]]) for q in v]),f,RO)],{'wrist.'+s:1},'estM','tela')
# ---- bufanda de regaliz a rayas amarillas, bañador de barquillo con tirantes, neverita a la espalda
yc=np.array([0,yn+.004,Z(1.13)])
for i,(r,z,g_) in enumerate(((.112,-.016,.031),(.098,.026,.029))): ribete([yc+[np.sin(a)*r*1.05,-np.cos(a)*r*1.08,z-.020*np.cos(a)+.008*np.sin(a*3+i*2)] for a in np.linspace(0,2*PI_,40,endpoint=False)],g_,AM,cier=True,m=10,nom='bufPo',pat=lambda t,a,v:np.where((np.sin(t*2*PI_*13+a)>.35)[:,None],hx(OR),hx(AM)))
b=yc+[.060,-.108,-.030];fijo([(*elip(b,(.032,.024,.030),9,12),A2)],'spine01','nudoPo','tela')
for i,(dx,l_) in enumerate(((.020,.30),(.060,.22))):
    Lb=[b,b+[dx*.6,-.030,-l_*.45],b+[dx,-.030,-l_]];cinta(f'bu{i}','spine01',Lb,lambda t:.036+.006*t,lambda t,a,v:np.where((np.sin(t*2*PI_*5)>.35)[:,None],hx(OR),hx(AM)),th=.18,seg=3,g=6,k=8,c=64|2,up=(0,-1,0),nn=19);q=np.array(Lb[-1]);v,f,k=une([(*tubo([q+[x,0,.006],q+[x*1.06,-.002,-.034]],.0058,m=5)[:2],[AM,A2][j%2]) for j,x in enumerate(np.linspace(-.036,.036,7))]);mete('flecoPo',v,f,k,'tela',None,wc=reparte(f'bu{i}',v))
WF=pant(MD,z1=.10,t1=.62,off=.030,ancho=(.35,.3,.012),sim=None,arr=0,dec=.55,sub=1,nom='barqP',bajo=(CR,.0115,.020),zonas=[(lambda Q,c:.0052-np.abs((((Q[:,2]+np.where(pz(c)>.02,np.arctan2(Q[:,1]-cw0,np.abs(Q[:,0])-.095)*.105,np.arctan2(Q[:,0],-(Q[:,1]-cw0))*.15))/.042)%1)-.5)*.042,M2),(lambda Q,c:.0052-np.abs((((Q[:,2]-np.where(pz(c)>.02,np.arctan2(Q[:,1]-cw0,np.abs(Q[:,0])-.095)*.105,np.arctan2(Q[:,0],-(Q[:,1]-cw0))*.15))/.042)%1)-.5)*.042,M2)])
cinto(.10,CR,off=.046,alto=.024,g=.0115,mat='tela');q=elipse(.10,.060)(0);fijo([(*tubo(spl([q,q+[s*.030,-.012,.018],q+[s*.046,-.008,-.006],q+[s*.012,-.006,-.012]],10),.0060,m=6)[:2],RO) for s in(1,-1)]+[(*tubo([q,q+[s*.014,-.014,-.030],q+[s*.020,-.014,-.064]],.0052,m=6)[:2],RO) for s in(1,-1)]+[(*elip(q+[0,-.006,0],(.010,)*3,7,10),RO)],'spine05','lazoPo','tela')
b=espalda(.52,0,.115);L=[(*caja(b,(.110,.062,.105),None,.22),NT),(*caja(b+[0,0,-.030],(.112,.064,.026),None,.22),Z2),(*caja(b+[0,.0,.118],(.118,.068,.024),None,.35),AZ),(*tubo(spl([b+[-.080,.010,.130],b+[-.070,.010,.180],b+[.070,.010,.180],b+[.080,.010,.130]],16),.0105,m=8)[:2],NT)]+[(*caja(b+[s*.050,.066,.092],(.012,.006,.018),None,.3),AM) for s in(1,-1)];v,f=placa(np.zeros(3),estrella(.036,.46),.006);L.append((v*[1,-1,1]+b+[0,.068,.030],[q[::-1] for q in f],RO))
for x,k1,k2,h_ in((-.055,VE,V2,.06),(.0,OR,RO,.075),(.052,MO,TU,.055)): p=b+[x,.012,.140];L+=[(*tubo([p,p+[0,0,h_],p+[0,0,h_+.030]],lambda t,q:.0220*np.sqrt(np.clip(1-np.clip((t-.72)/.29,0,1)**2,.03,1)),m=11)[:2],k1),(*torno(p,[(-.01,.0225),(h_*.45,.0225)],14,cap=False),k2)]
fijo(L,{'spine01':.5,'spine02':.5},'nevera','brillo');[fijo([(*tubo([sobP(q)[0]+sobP(q)[1]*.013 for q in spl([[s*.100,cw0+.14,Z(.96)],[s*.105,cw0+.02,Z(1.2)],[s*.108,cw0-.14,Z(.92)],[s*.112,cw0-.14,Z(.66)],[s*.150,cw0-.12,Z(.46)],[s*.20,cw0+.0,Z(.40)],[s*.140,cw0+.14,Z(.44)]],15)],lambda t,q:np.sqrt(1/((np.cos(q)/.0065)**2+(np.sin(q)/.0150)**2)),up=lambda q:(q-[0,cw0,Z(.7)]),m=8)[:2],RO)],{'spine01':.5,'spine02':.5},'asaN','tela') for s in(1,-1)]
# ---- piernas de palo de madera con veta y junta, calcetines de tenis y zapatillas
for s in 'LR':
    fn=rama(s,'p')
    for t0,t1,h in((.40,.97,'upperleg01.'),(1.03,1.92,'lowerleg01.')):
        p0,p1=fn(t0),fn(t1);d=nor(p1-p0);R=alinea([0,0,1],d);l=np.linalg.norm(p1-p0);v,f,t,a=tubo([p0+(p1-p0)*k for k in np.linspace(0,1,15)],lambda t,q:np.sqrt(1/((np.abs(np.cos(q))/.0165)**4+(np.abs(np.sin(q))/.0430)**4))**.5*np.interp(t,[0,.04,.96,1],[.82,1,1,.82]),up=(0,-1,0),m=16);g_=np.sin((v@R)[:,0]*330+1.6*np.sin((v@R)[:,2]*22)+a*0);fijo([(v,f,np.where((g_>.78)[:,None],hx(M2),np.where((g_<-.86)[:,None],hx(M3),hx(MD))))],{h+s:1},'paloP','plas')
    k=bon('lowerleg01.'+s);fijo([(*torno(k,[(-.050,0),(-.049,.022),(-.040,.028),(.040,.028),(.049,.022),(.050,0)],16,giro(0,90)),RO),(*torno(k,[(-.056,.011),(.056,.011)],12,giro(0,90)),AM)],{'lowerleg01.'+s:.5,'upperleg01.'+s:.5},'juntaP','brillo');G_=[]
    for i,t_ in enumerate((1.56,1.63,1.70,1.77,1.84,1.91)): G_.append((*tubo([fn(t_)+[np.sin(a)*.047,-np.cos(a)*.040,.003*np.sin(a*2+i)] for a in np.linspace(0,2*PI_,27)],.0155,up=(0,0,1),m=8,cap=False)[:2],[NT,RO,NT,Z2,NT,NT][i]))
    fijo(G_,{'lowerleg01.'+s:1},'calcPo','tela');p=fn(1.30)+[0,-.019,0];R=giro(0,0,0);v,f=placa(np.zeros(3),estrella(.017,.46),.002);fijo([(v+p,f,M2)],{'lowerleg01.'+s:1},'selloP','tela')
calza(NT,Z3,punta=AZ,talon=RO,banda=RO,vira=RO,cordon=RO,lengua=AM,cana=.060,alto=.040,ancho=1.20,ojal=AM,mat='brillo',zonas=[(lambda v,y,z,x:np.minimum(.009-np.abs((v[:,2]-z-.048)-(y-.62)*.12),np.minimum(y-.42,.80-y)*.2),VE)])
cuelloB(.072,RS,mat='brillo',z_=.98);sincuerpo()
print('NAN',[o['n'] for o in OB if not np.isfinite(np.asarray(o['V'])).all()])
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=RS)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'polo')
