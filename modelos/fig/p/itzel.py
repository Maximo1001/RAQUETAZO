cuerpo('itzel',g='f',mus=.80,peso=.34,pier=.20,hom=.15,cint=.35,H=.284,piel='#c0784a',piel2='#7c482c',mano=.55)
cabeza(mand=1.02,nariz=1.08,narizx=1.15,labio=1.1,pomulo=.75)
PE,P2,P3,JA,J2,J3,JC,TU,T2,T3,OR,ON,O3,RO,R2,NA,VE,V2,V3,CR,C2,NE='#2a1a18','#160e0c','#563628','#eaa43c','#b8702a','#4a2418','#fff0d4','#2cb8ac','#187c7a','#80ecdc','#f4c044','#a87424','#ffe69a','#dc3e30','#96241e','#ff8e32','#28a468','#146a4a','#7ae0a0','#fbf0dc','#d8c4a4','#1c1214'
yn=bon('neck01')[1]
# ---- cabeza de jaguar esculpida a modo de yelmo: hocico, colmillos, ojos de jade, orejas y rosetas
def cj():
    e=Esc(.0062);e.elip([0,.022,.180],[.136,.156,.142],JA,k=.03).elip([0,.090,.075],[.105,.070,.080],JA,k=.05).cap([[0,-.060,.292],[0,-.130,.292],[0,-.182,.276]],[.066,.058,.046],JA,k=.035,n=7,plano=((0,0,1),.80))
    for s in(1,-1): e.elip([s*.030,-.186,.262],[.034,.030,.026],JC,k=.014).elip([s*.060,-.075,.322],[.030,.030,.018],JA,k=.020).elip([s*.100,.020,.292],[.036,.020,.040],JA,k=.018)
    return e
ab=(np.array([0,-.150,.098]),np.array([.106,.160,.146]));e0=cj();RIM=[]
for a in np.radians(np.linspace(-134,134,54)):
    fs=np.linspace(-.6,1.25,200);Q=ab[0]+np.stack([np.sin(a)*np.cos(fs)*ab[1][0],np.sin(fs)*ab[1][1],np.cos(a)*np.cos(fs)*ab[1][2]],1);D=e0.campo(Q);RIM.append(Q[np.argmax(D<0)])
RIM=np.array(RIM);RIM[1:-1]=(RIM[:-2]+RIM[1:-1]+RIM[2:])/3
e=cj();e.elip(ab[0],ab[1],R2,k=.004).resta();e.elip([0,.018,.150],[.113,.130,.128],R2,k=.004).resta();e.caja([0,0,-.078],[.3,.3,.072],R2,k=.004).resta()
for s in(1,-1): e.elip([s*.100,-.002,.300],[.018,.014,.024],J3,k=.005).resta()
V,T_=e.malla(4600);N_=norm_(V,T_);Cc=e.colores(V,.010);din=np.linalg.norm((V-[0,.018,.150])/[.113,.130,.128],axis=1);fu=din>1.045;a3=np.arctan2(V[:,0],-(V[:,1]-.02));
rg=np.random.default_rng(3);ro=[]
for i in range(400):
    j=rg.integers(len(V));p=V[j]
    if not fu[j] or p[1]<-.085 or (abs(p[0])<.014 and p[1]<0): continue
    if all(np.linalg.norm(p-q)>.034 for q in ro): ro.append(p)
dr=np.min(np.linalg.norm(V[:,None]-np.array(ro)[None],axis=2),1);Cc[fu&(dr<.0135)&(dr>.0062)]=hx(J3);Cc[fu&(dr<=.0062)]=hx(J2);Cc[(din<1.045)]=hx(R2);Cc[fu&(np.linalg.norm((V-ab[0])/ab[1],axis=1)<1.06)]=hx(JC);en_cabeza(V,T_,Cc,'jaguar','pelo')
AC=[(*tubo(RIM,.0062,up=lambda q:q-ab[0],m=6)[:2],OR)];cab(AC,'filoJ','metal');L=[(*elip([0,-.222,.288],(.019,.013,.013),8,12),J3)]
for s in(1,-1):
    p=np.array([s*.058,-.116,.322]);d=nor([s*.55,-.62,.62]);R=alinea([0,0,1],d);L+=[(*elip(p,(.0205,.0165,.0110),8,13,R),OR),(*elip(p+d*.003,(.0165,.0125,.0110),8,12,R),VE),(*elip(p+d*.0105,(.0050,.0110,.0045),6,9,R),NE),(*elip(p+d*.013+[-.004,-.002,.006],(.0032,)*3,5,6),'#ffffff'),(*tubo(spl([p+[-s*.022,-.010,.004],p+[0,-.004,.020],p+[s*.024,.012,.012]],8),.0052,m=6)[:2],J3)]
    for x,l_,r_ in((.026,.058,.0105),(.046,.030,.0070)): L.append((*tubo(spl([[s*x,-.196+.8*(x-.026),.248],[s*x*1.05,-.204+.8*(x-.026),.248-l_*.5],[s*x,-.196+.8*(x-.026),.248-l_]],7),lambda t,q:r_*(1-t)**.7+.0005,m=8)[:2],JC))
    for k_ in(-1,0,1): L.append((*tubo(spl([[s*.050,-.206,.262+.006*k_],[s*.088,-.214,.264+.016*k_],[s*.124,-.200,.258+.026*k_]],8),lambda t,q:.0020*(1-t*.8),m=4)[:2],CR))
    L.append((*elip([s*.105,-.006,.298],(.013,.008,.018),7,10),RO))
cab(L,'caraJ','brillo')
# ---- penacho de quetzal: tres abanicos de plumas en arco con discos de oro y turquesa
b0=np.array([0,.050,.285]);G_=[];k='pen'
for f_,(n_,l_,w_,c1,c2,yo,an) in enumerate(((21,.470,.027,VE,TU,.040,1.62),(19,.350,.025,TU,OR,.022,1.52),(17,.225,.023,RO,NA,.006,1.45),(15,.125,.020,CR,OR,-.008,1.38))):
    for i in range(n_):
        a=an*(2*i/(n_-1)-1);d=nor([np.sin(a),.20+.05*f_*0,np.cos(a)]);p=b0+[np.sin(a)*.060,yo,np.cos(a)*.040-.010];G_.append(pluma1(p,d,[0,-1,.12],l_*(1-.16*abs(a)/an)*(1+.03*np.cos(i*2.7)),w_,c1 if i%2==0 or f_ else V2,pt=c2,tp=.78 if f_ else .84,curva=.09,m=10 if f_<2 else 7))
        if f_==0: e_=p+d*l_*(1-.16*abs(a)/an)*.86-np.array([0,-1,.12])*0;G_.append((*elip(e_+[0,-.012,-.004],(.0105,.005,.0125),6,9),OR if i%2 else RO))
v,f,c=une(G_);cadena(k,'head',np.array([b0,b0+[0,.05,.20],b0+[0,.10,.44]])+O,r=.02,g=0,k=16,kf=.4,d=.86,c=0);mete('penacho',v+O,f,c,'pelo',None,wc=reparte(k,v+O));AC=[]
for i in range(-6,7): a=i*.235;p=b0+[np.sin(a)*.112,-.014,np.cos(a)*.088-.012];AC+=[(*torno(p,[(-.005,.0),(-.004,.0165),(.004,.0165),(.006,.010),(.007,0)],14,giro(84)),OR if i%2==0 else TU),(*elip(p+[0,-.007,0],(.0070,.0045,.0070),6,9),TU if i%2==0 else RO)]
AC.append((*tubo([b0+[np.sin(a)*.112,.0,np.cos(a)*.088-.012] for a in np.linspace(-1.55,1.55,23)],.0115,m=8)[:2],R2));p=b0+[0,-.030,.088];AC+=[(*torno(p,[(-.006,.0),(-.005,.036),(.005,.037),(.010,.028),(.012,0)],20,giro(84)),OR)]+[(*tubo([p+[np.cos(q)*.034,-.004,np.sin(q)*.034],p+[np.cos(q)*.050,-.004,np.sin(q)*.050]],lambda t,z:.0075*(1-t)+.0006,m=5)[:2],OR) for q in np.arange(10)*PI_/5]+[(*elip(p+[0,-.012,0],(.017,.008,.017),8,12),TU)];cab(AC,'discosP','metal')
# ---- pelo: trenzas negras con cuentas por delante, melena corta tras el yelmo, orejeras de jade
casco(lo=.76,lat=.44,nuca=.30,vol=.010,surcos=22,col=PE)
for i,(a0,a1,u1) in enumerate(((-4,-30,.52),(4,-10,.60),(8,24,.52),(-10,-50,.36),(12,48,.36))): gordo([sobre(a0,.82,.02),sobre(a0+(a1-a0)*.5,.74,.09),sobre(a1,u1+.06,.12),sobre(a1*1.06,u1-.05,.13)],.030,.015,col=PE if i%2 else P2,pt=P3,n=9,punta=.18)
for s in(1,-1):
    for j,(a,l_) in enumerate(((66,.36),(84,.30))): k=f'tr{s}{j}';b=sobre(s*a,.40,.10);LK=np.array([b,b+[s*.012,-.028,-l_*.30],b+[s*.016,-.040,-l_*.65],b+[s*.014,-.038,-l_]]);trenza(k,LK,.0160,PE,nud=11,g=5,k=7,d=.89,c=1|2|32);Q=spl(LK,36);G_=[]
    for i,c_ in(): pass
    for j in(0,1):
        k=f'tr{s}{j}';LK=CADS[k]['pts']-O;Q=spl(LK,36);G_=[]
        for i,c_ in((12,OR),(20,TU),(28,RO),(34,OR)): d=nor(Q[min(35,i+1)]-Q[i-1]);G_.append((*torno(Q[i],[(-.007,.0140),(-.005,.0175),(.005,.0175),(.007,.0140)],10,alinea([0,0,1],d)),c_))
        G_+=[pluma1(Q[35],[s*.1*k_,-.05,-1],[0,-1,0],.075,.0115,[TU,RO,OR][k_+1],pt=CR,m=6) for k_ in(-1,0,1)];v,f,c=une(G_);mete('cuentasI',v+O,f,c,'brillo',None,wc=reparte(k,v+O))
    p=np.array([s*.124,.002,.082]);R=giro(0,s*90);cab([(*torno(p,[(-.010,.030),(-.004,.037),(.006,.037),(.012,.028),(.013,0)],20,R),TU),(*tubo([p+R@np.array([np.cos(q)*.0365,np.sin(q)*.0365,.002]) for q in np.linspace(0,2*PI_,25)],.0050,up=R[:,2],m=6,cap=False)[:2],OR),(*elip(p+[s*.014,0,0],(.008,.013,.013),8,11),RO)]+[(*tubo([p+[s*.008,x,-.034],p+[s*.008,x*1.1,-.062]],lambda t,q:.0048*np.sin(PI_*np.clip(t*.75+.1,0,1))+.0004,m=6)[:2],OR) for x in(-.014,0,.014)],'orejeraI','brillo')
# ---- peto de mosaico de turquesa y oro sobre tunica de algodon, gran pectoral solar, hombreras con plumas
CM=top(CR,z0=.0,manga=.06,cuello=-.034,off=.008,arr=.6,dec=.5,sub=0,nom='tunica')
def mosa(Q,c):
    a=np.arctan2(Q[:,0],-(Q[:,1]-cw0))/(2*PI_)*26;z=(Q[:,2]-Z(0))/.030;f_=np.floor(z);return np.minimum(.5-np.abs((a+.5*(f_%2))%1-.5)-.06,(.5-np.abs(z%1-.5))-.07)
fz=lambda Q,c:np.where(bw(c)>.35,-1,np.minimum(Z(.90)+.025*np.sin(np.clip(np.abs(Q[:,0])/.125,0,1)*PI_)*(Q[:,1]<cw0+.03)-Q[:,2],Q[:,2]-Z(.14)+.05*np.clip(1-np.abs(Q[:,0])/.12,0,1)*(Q[:,1]<cw0)))
PT=prenda('petoS',fz,.022,T2,suav=5,dec=.42,sub=1,borde=.016,forro=R2,gl=.24,mat='plas',pliegues=None,zonas=[(lambda Q,c:mosa(Q,c)*.03,TU),(lambda Q,c:np.where(mosa(Q,c)>0,np.sin(np.floor(np.arctan2(Q[:,0],-(Q[:,1]-cw0))/(2*PI_)*26)*7.3+np.floor((Q[:,2]-Z(0))/.030)*3.1)-.72,-1)*.02,T3)]);[filo(PT,l_,.0085,OR,alto=.014,mat='metal',nom='ribS') for l_ in PT.lz]
p,n_,_=sobre_prenda(PT,frente(.64,0,.03));p=np.asarray(p)+[0,-.012,0];L=[(*torno(p,[(-.008,.0),(-.007,.060),(.004,.062),(.010,.052),(.012,.0)],26,giro(88)),OR),(*torno(p,[(.008,.046),(.012,.044),(.013,.0)],24,giro(88)),TU)]
for i in range(16): q=i*PI_/8;l_=.030 if i%2==0 else .018;L.append((*tubo([p+[np.cos(q)*.058,-.004,np.sin(q)*.058],p+[np.cos(q)*(.062+l_),-.001,np.sin(q)*(.062+l_)]],lambda t,z:.0098*(1-t)+.0006,m=6)[:2],O3 if i%2==0 else RO))
fc=p+[0,-.014,0];L+=[(*elip(fc,(.034,.012,.034),10,16),OR)]+[(*elip(fc+[s*.013,-.010,.008],(.0075,.004,.0062),7,10),CR) for s in(1,-1)]+[(*elip(fc+[s*.013,-.0135,.008],(.0030,.002,.0040),5,7),NE) for s in(1,-1)]+[(*tubo([fc+[0,-.011,.010],fc+[0,-.017,-.004],fc+[0,-.012,-.008]],.0042,m=6)[:2],ON),(*elip(fc+[0,-.010,-.018],(.011,.004,.005),7,10),R2),(*tubo([fc+[0,-.013,-.019],fc+[0,-.016,-.032]],.0040,m=6)[:2],RO)];fijo(L,'spine02','solPecho','metal')
CU=[]
for zb,r_,n_c,c1,c2 in((.90,.0125,17,TU,OR),(.82,.0100,23,RO,CR)):
    for i,x in enumerate(np.linspace(-1,1,n_c)): p_,nn,_=sobre_prenda(une_m(CM,PT),frente(1.06-(1.06-zb)*(1-x*x),x*.125,.03));CU.append((*elip(np.asarray(p_)+nor(nn)*r_*.8,(r_,)*3,5,8),c1 if i%2==0 else c2))
fijo(CU,'spine01','cuentasG','brillo')
for s in 'LR':
    sg=1 if s=='L' else -1;fn=rama(s,'b');c=fn(.04)+np.array([-sg*.002,0,.036]);R=giro(0,sg*36);L=[(*torno(c,[(-.028,.086),(-.022,.093),(.004,.086),(.022,.064),(.034,.032),(.037,0)],22,R),TU),(*tubo([c+R@np.array([np.cos(t)*.0935,np.sin(t)*.0935,-.022]) for t in np.linspace(0,2*PI_,33)],.0080,up=R[:,2],m=7,cap=False)[:2],OR),(*tubo([c+R@np.array([np.cos(t)*.068,np.sin(t)*.068,.020]) for t in np.linspace(0,2*PI_,27)],.0048,up=R[:,2],m=6,cap=False)[:2],OR),(*torno(c+R@np.array([0,0,.034]),[(-.006,.026),(.004,.026),(.010,.016),(.030,.0)],10,R),OR)]+[(*elip(c+R@np.array([np.cos(q)*.080,np.sin(q)*.080,.006]),(.0085,)*3,6,9),RO if i%2 else O3) for i,q in enumerate(np.arange(10)*PI_/5)];fijo(L,{'upperarm01.'+s:.85,'spine01':.15},'hombroS','metal');G_=[]
    for f_,(l_,w_,cs_) in enumerate(((.190,.020,(VE,V2,TU)),(.125,.018,(RO,NA,RO)))):
        for i in range(13): q=-2.0+4.0*i/12;o=R@np.array([np.cos(q)*sg,np.sin(q),0]);p_=c+o*.086+R@np.array([0,0,-.026+.006*f_]);G_.append(pluma1(p_,nor(o*.55+[0,0,-.85]),nor(o+[0,0,.4]),l_*(1-.12*abs(q)/2),w_,cs_[i%3],pt=OR if f_==0 else CR,tp=.80,curva=.12,m=8))
    fijo(G_,{'upperarm01.'+s:1},'plumasS','pelo')
# ---- capa de plumas de quetzal corta, brazales de oro con mosaico, maxtlatl de paneles y faldellin de tiras
def rc(a,t): d=np.array([np.sin(a),-np.cos(a),0]);q=np.array([d[0]*.150,yn+.030+max(0,d[1])*.070,Z(1.03)]);return q+nor(d*[.5,1,0])*(.020+.10*t+.03*np.sin(PI_*t))+np.array([d[0]*.05*t,0,-.74*t])
panel('cap','spine01',None,None,VE,(122,238),nc=7,seg=3,filas=6,nt=8,rec=rc,c=2|32|64,g=4,k=6,kf=.5,d=.91,r=.035,cierra=False);CP=[o for o in OB if o['n']=='cap'][0];OB.remove(CP);tr=cKDTree(CP['V']);G_=[]
for f_ in range(9):
    t=.02+.105*f_;n_=9+f_//2
    for i in range(n_): a=np.radians(124+112*(i+.5*(f_%2))/(n_-.5));p=rc(a,t);o=nor(np.array([np.sin(a),-np.cos(a),0])*[.6,1,0]+[0,0,.12]);dn=nor(rc(a,t+.1)-p);G_.append(pluma1(p+o*.006,dn,o,.155,.0275,[VE,V2,TU,VE,T2][(i*2+f_)%5] if f_ else [OR,RO][i%2],pt=[V3,TU,OR][(i+f_)%3],tp=.76,curva=-.03,m=6))
v,f,c=une(G_);_,ix=tr.query(v);mete('capaQ',v,f,c,'pelo',None,wc=[CP['wc'][j] for j in ix])
funda2('b',1.20,1.92,.013,OR,nom='brazalS',suav=2,sub=1,dec=.55,gl=.2,mat='metal',alto_=(ON,.0070,.012,'metal'),bajo=(ON,.0062,.011,'metal'),zonas=[(lambda Q,c:np.where((bz(c)>1.42)&(bz(c)<1.68),.5-np.abs(((np.arctan2(Q[:,1]-cw0,Q[:,2]-np.interp(np.abs(Q[:,0]),[rama('L','b')(1.2)[0],rama('L','b')(1.9)[0]],[rama('L','b')(1.2)[2],rama('L','b')(1.9)[2]]))*7/PI_))%1-.5)-.10,-1)*.02,TU)])
fl=lambda t,a,v:np.where((t>.90)[:,None],hx(RO),np.where((t>.80)[:,None],hx(OR),np.where((np.abs(((np.degrees(a)/15)%1)-.5)<.10)[:,None],hx(C2),hx(CR))));falda(.04,.36,.12,fl,off=.022,nc=12,seg=2,n='fal',filas=16,forro=C2,r=.045,nt=24,tabla=.009)
def mx(t,a,v): d=np.degrees(a)%360;d=np.where(d>180,d-360,d);d=np.where(np.abs(d)>90,np.abs(d)-180,d);z=t*6;k_=np.floor(z).astype(int);C=np.array([hx(c) for c in(TU,CR,RO,OR,VE,NA)])[k_%6];st=((z%1)<.16);gr=(np.abs(d)<4.5+7*(np.abs((z%1)-.58)<.17))&((z%1)>.28)&((z%1)<.88);c=C;c=np.where(st[:,None],hx(OR),c);return np.where(((np.abs(d)>14.6)|(t>.965))[:,None],hx(OR),c)
falda(.05,.74,.06,mx,ang=(-18,18),off=.036,nc=4,seg=3,n='del',filas=38,nt=12,forro=R2,r=.045);falda(.05,.70,.10,mx,ang=(163,197),off=.036,nc=4,seg=3,n='tra',filas=38,nt=12,forro=R2,r=.045)
G_=[]
for i in range(9): q,n_=enfal('del',-14+3.5*i,Z(.05)-.735,.002);G_.append(pluma1(q,[0,0,-1],n_,.075,.0135,[VE,TU,RO][i%3],pt=OR,m=6))
cosef('del',G_,'plumasD','pelo');cinto(.05,OR,off=.036,alto=.026,g=.0095,heb=None,mat='metal');q=elipse(.05,.050)(0);jb=Esc(.0048);jb.elip(q+[0,-.004,0],[.042,.022,.036],OR,k=.01)
for s in(1,-1): jb.elip(q+[s*.032,.0,.034],[.014,.012,.014],OR,k=.008).elip(q+[s*.014,-.022,-.012],[.014,.011,.010],O3,k=.006).elip(q+[s*.017,-.019,.012],[.0075,.007,.0060],VE,k=.002)
jb.elip(q+[0,-.030,-.004],[.0085,.007,.006],J3,k=.003);v,t=jb.malla(1100);fijo([(v,[tuple(i) for i in t],jb.colores(v,.002))]+[(*elip(elipse(.05,.050)(a),(.0095,.0095,.011),7,10),TU if i%2 else RO) for i,a in enumerate(np.linspace(.62,2*PI_-.62,18))],'spine05','hebJ','metal')
# ---- escudo solar a la espalda
b=espalda(.44,0,.060) if 0 else None
# ---- grebas de oro con rodillera de sol, tobilleras de garras de jaguar, sandalias
funda2('p',1.10,1.78,.014,OR,nom='grebaS',suav=2,sub=1,dec=.55,gl=.2,mat='metal',alto_=(TU,.0095,.018,'brillo'),bajo=(TU,.0085,.015,'brillo'),zonas=[(lambda Q,c:np.where(Q[:,1]<cw0,.0040-np.abs(((pz(c)*.40-.5*np.abs(np.abs(Q[:,0])-rama('L','p')(1.4)[0]))/.055)%1-.5)*.055,-1),TU)])
for s in 'LR':
    r=rama(s,'p');sg=1 if s=='L' else -1;c=r(1.02)+[0,-.074,0];L=[(*torno(c,[(-.006,.0),(-.005,.040),(.006,.041),(.014,.028),(.017,0)],20,giro(88)),TU),(*tubo([c+[np.cos(q)*.040,-.004,np.sin(q)*.040] for q in np.linspace(0,2*PI_,27)],.0060,up=(0,1,0),m=6,cap=False)[:2],OR),(*elip(c+[0,-.016,0],(.012,.007,.012),7,10),RO)]+[(*tubo([c+[np.cos(q)*.042,-.002,np.sin(q)*.042],c+[np.cos(q)*.060,.004,np.sin(q)*.060]],lambda t,z:.0080*(1-t)+.0005,m=5)[:2],OR) for q in np.arange(8)*PI_/4];fijo(L,{'lowerleg01.'+s:.5,'upperleg01.'+s:.5},'solRod','metal')
    G_=musgo([r(1.86)+np.array([np.sin(a)*.052,-np.cos(a)*.054,0]) for a in np.linspace(0,2*PI_,9)],.022,(JA,J2,JA,J3),14,3);q_=P[cuer][(wf[s][cuer]>.5)];x0=q_[:,0].mean()+sg*.004;zb=q_[:,2].min();yb=bon('foot.'+s)[1];fijo(G_,{'lowerleg01.'+s:.6,'foot.'+s:.4},'pielTb','pelo');e=Esc(.0058);e.elip([x0,yb-.040,zb+.040],[.062,.100,.046],JA,k=.02).elip([x0,yb+.006,zb+.070],[.048,.052,.050],JA,k=.03);L=[]
    for a_ in(-.62,-.21,.21,.62): p=np.array([x0+np.sin(a_)*.058,yb-.066-np.cos(a_)*.076,zb+.026]);e.elip(p,[.0195,.030,.024],JA,k=.008);L.append((*tubo(spl([p+[0,-.022,.006],p+[np.sin(a_)*.010,-.046,.006],p+[np.sin(a_)*.014,-.060,-.020]],7),lambda t,z:.0105*(1-t)**.7+.0005,m=7)[:2],CR))
    e.caja([x0,0,zb-.057],[.3,.5,.058],J3,k=.004).resta();v,t=e.malla(1500);cc=np.tile(hx(JA),(len(v),1));rr=np.random.default_rng(5);pp=v[rr.integers(len(v),size=60)];pk=[]
    for p in pp:
        if p[2]>zb+.03 and all(np.linalg.norm(p-q)>.026 for q in pk): pk.append(p)
    dd=np.min(np.linalg.norm(v[:,None]-np.array(pk)[None],axis=2),1);cc[(dd<.0105)&(dd>.0045)]=hx(J3);cc[dd<=.0045]=hx(J2);fijo([(v,[tuple(i) for i in t],cc)]+L,{'foot.'+s:1},'zarpa','pelo');TAPA.append(('pie',s))
aro('b',.86,.010,.0085,OR,alto=.015,mat='metal');aro('b',.92,.008,.0055,TU,alto=.009);pant(R2,z1=.04,t1=.34,off=.006,sim=None,arr=0,dec=.7,sub=0,nom='short');X['suela']=.004
def mk(k,po,**q): return [po([(s*.305,u),(s*.165,u+.004),(s*.165,u-.012),(s*.305,u-.018)],c,.95) for s in(1,-1) for u,c in((.330,'#dc3e30'),(.300,'#2cb8ac'))]+[po([(s*.300,u),(s*.270,u+.002),(s*.270,u-.010),(s*.300,u-.012)],'#f4c044',.95) for s in(1,-1) for u in(.268,)] if k else [po([(-.012,.120),(.012,.120),(.009,.040),(-.009,.040)],'#2cb8ac',.9)]
termina();caraw(ojo=('#1a5a4a','#2cc8a4','#d0ffd8'),ceja='#1c1212',cg=.024,ct=.09,ca=.0,labio='#a03a30',labio2='#cc6a56',rubor=.20,bs='sonrisa',pest=1.0,marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'itzel')
