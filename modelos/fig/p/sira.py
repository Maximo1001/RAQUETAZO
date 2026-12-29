cuerpo('sira',g='f',mus=.75,peso=.28,pier=.4,hom=.05,cint=.25,H=.282,piel='#8a5236',piel2='#5c3220',mano=.6)
cabeza(mand=1.02,nariz=.95,narizx=1.3,labio=1.2,pomulo=.7)
G,G2,G3,BL,B2,AZ,A2,HI,NA,N2,NE,PE,P2,P3,RO,OR,CR='#4a5e88','#334468','#6c84b0','#f2f8fc','#c2d2e4','#2a9ac8','#1c5e8c','#4ae0ec','#f0823a','#b8541e','#1c2038','#e6b85a','#b07a34','#ffe49a','#d8707e','#f0c046','#f8eeda'
# ---- capucha-tiburon esculpida: morro, boca abierta con encia y dientes, ojos, branquias y aleta
def cap_():
    e=Esc(.0066);e.elip([0,.022,.165],[.146,.166,.152],G,k=.03).cap([[0,.040,.09],[0,.050,.0],[0,.052,-.055]],[.128,.112,.122],G,k=.05,n=6)
    e.cap([[0,-.010,.268],[0,-.100,.292],[0,-.176,.284],[0,-.222,.262]],[.092,.082,.056,.022],G3,k=.05,n=9,plano=((0,0,1),.62));return e
ab=(np.array([0,-.135,.104]),np.array([.113,.152,.151]));e0=cap_();RIM=[]
for a in np.radians(np.linspace(-138,138,60)):
    fs=np.linspace(-.6,1.25,220);Q=ab[0]+np.stack([np.sin(a)*np.cos(fs)*ab[1][0],np.sin(fs)*ab[1][1],np.cos(a)*np.cos(fs)*ab[1][2]],1);D=e0.campo(Q);i=np.argmax(D<0);RIM.append(Q[i])
RIM=np.array(RIM);RIM[1:-1]=(RIM[:-2]+RIM[1:-1]+RIM[2:])/3
e=cap_();e.elip(ab[0],ab[1],NE,k=.004).resta();e.elip([0,.022,.150],[.122,.138,.130],NE,k=.004).resta();e.cap([[0,.040,.08],[0,.050,-.08]],[.100,.100],NE,k=.004).resta();V,T_=e.malla(4600);Cc=e.colores(V,.016);dr=np.linalg.norm((V-ab[0])/ab[1],axis=1);din=np.linalg.norm((V-[0,.022,.150])/[.122,.138,.130],axis=1);nn=norm_(V,T_);ins=(din<1.05)|((nn@np.array([0,-1,0])>.2)&(dr<1.06)&(V[:,1]>-.10));Cc[dr<1.13]=hx(BL);Cc[ins&(dr<1.03)]=hx(RO);Cc[din<1.03]=hx(A2);Cc[(V[:,2]>.30)&(np.abs(V[:,0])<.028)&(V[:,1]>-.12)]=hx(G2);en_cabeza(V,T_,Cc,'capucha','tela')
AC=[(*tubo(RIM,.0085,up=lambda q:q-ab[0],m=7)[:2],RO)]
for j,i in enumerate(range(8,53,3)): p=RIM[i];o=nor(ab[0]-p);l_=.034 if j%2 else .024;AC.append((*tubo([p,p+o*l_*.55+[0,-.006,0],p+o*l_+[0,-.004,0]],lambda t,q:(.0118 if j%2 else .0095)*(1-t)**.8+.0008,m=6)[:2],'#fffdf4'))
cab(AC,'dientes','brillo');AC=[]
for s in(1,-1):
    p=np.array([s*.0835,-.086,.2955]);d=nor([s*.9,-.35,.55]);R=alinea([0,0,1],d);AC+=[(*elip(p,(.0225,.0225,.0125),9,14,R),BL),(*elip(p+d*.004,(.0170,.0170,.0125),8,12,R),'#101226'),(*elip(p+d*.0155+[0,-.005,.007],(.0048,.0048,.003),5,7,R),'#ffffff'),(*tubo([p+R@np.array([np.cos(q)*.0235,np.sin(q)*.0235,.004]) for q in np.linspace(0,2*PI_,19)],.0040,up=d,m=5,cap=False)[:2],G2),(*elip([s*.026,-.212,.286],(.006,.005,.004),5,7),NE)]
    for k_ in range(3): AC.append((*tubo(spl([[s*(.139-.003*k_),.058+.026*k_,.205],[s*(.151-.006*k_),.050+.026*k_,.170],[s*(.146-.006*k_),.058+.026*k_,.130]],8),lambda t,q:.0062*np.sin(PI_*np.clip(t*.9+.05,0,1))**.6+.0004,m=5)[:2],NE))
    AC.append((*tubo(spl([[s*.040,-.20,.262],[s*.095,-.12,.262],[s*.128,-.03,.262]],10),.0032,m=5)[:2],G2))
cab(AC,'ojosT','brillo')
def aletaE(b,al,la,gr,in_,R,cs=(G,G2),n=900,muerde=None):
    """aleta esculpida: b base, al alto, la largo en y, curvada hacia atras"""
    f=Esc(.0060)
    for t in np.linspace(0,1,9): f.elip([0,in_*t**1.5,al*t],[gr*(1-t*.72),la*(1-t)**.75*.5+.006,al*.10],cs[0],k=.012)
    if muerde: f.elip([0,muerde[0],muerde[1]],[.05,.016,.016],cs[1],k=.003).resta()
    v,t=f.malla(n);c=np.tile(hx(cs[0]),(len(v),1));c[v[:,2]>al*.80]=hx(cs[1]);return v@np.asarray(R).T+b,[tuple(i) for i in t],c
cab([aletaE(np.array([0,.050,.300]),.135,.120,.017,.062,giro(-14),muerde=(.078,.082))],'aletaC','tela')
# ---- melena decolorada: mechones por la boca de la capucha y dos trenzas largas con cuentas
casco(lo=.74,lat=.44,nuca=.40,vol=.030,surcos=14,col=P2)
for i,(a0,a1,u1,w_) in enumerate(((-6,-34,.52,.032),(4,-14,.60,.030),(6,16,.56,.030),(10,36,.47,.032),(-12,-54,.40,.028),(14,54,.38,.028))): gordo([sobre(a0*.6,.90,.05),sobre(a0+(a1-a0)*.3,.80,.10),sobre(a0+(a1-a0)*.65,.70,.125),sobre(a1,u1+.05,.12),sobre(a1*1.05,u1-.05,.135)],w_,.017,col=[PE,P3,PE][i%3],pt=HI if i in(1,4) else P3,g0=.60,g1=.92,n=11,punta=.2)
for s in(1,-1):
    k=f'tr{s}';b=sobre(s*62,.42,.09);L=np.array([sobre(s*58,.60,.06),b,[s*.112,-.074,.030],[s*.122,-.096,-.060],[s*.122,-.106,-.150],[s*.118,-.108,-.230]]);trenza(k,L,.0165,PE,nud=17,g=6,k=7,d=.88);Q=spl(L,40);G_=[]
    for i,c_ in((20,HI),(27,NA),(28,BL),(35,HI)): d=nor(Q[min(39,i+1)]-Q[i-1]);G_.append((*torno(Q[i],[(-.006,.012),(-.004,.0185),(.004,.0185),(.006,.012)],11,alinea([0,0,1],d)),c_))
    G_.append((*tubo([Q[39],Q[39]+[0,-.002,-.018],Q[39]+[s*.004,.0,-.044]],lambda t,q:.0125*np.sin(PI_*np.clip(t*.85+.1,0,1))**.8+.0006,m=7)[:2],P3));v,f,c=une(G_);mete('cuentasT',v+O,f,c,'brillo',None,wc=reparte(k,v+O))
# ---- lycra de surf con olas, chaqueta abierta de piel de tiburon con branquias, forro y cordon
yn=bon('neck01')[1];ol_=lambda Q,k,am,fr,fa=0:k+am*np.sin(Q[:,0]*fr+fa)+am*.5*np.sin(Q[:,0]*fr*2.1+1+fa)
LY=top(BL,z0=.02,manga=1.96,cuello=-.004,off=.007,arr=.45,dec=.42,sub=1,nom='lycra',ribc=(NA,.0065,.013),zonas=[(lambda Q,c:np.where(bw(c)>.4,-1,ol_(Q,Z(.40),.012,52)-Q[:,2]),AZ),(lambda Q,c:np.where(bw(c)>.4,-1,ol_(Q,Z(.24),.010,58,2)-Q[:,2]),A2),(lambda Q,c:np.where(bw(c)>.4,-1,.0055-np.abs(ol_(Q,Z(.47),.012,52)-Q[:,2])),NA),(lambda Q,c:np.where((bw(c)>.5)&(Q[:,0]<0),bz(c)-1.12,-1)*.1,AZ),(lambda Q,c:np.where((bw(c)>.5)&(Q[:,0]<0),.030-np.abs(bz(c)-1.12),-1)*.1,NA)])
for s in(1,-1): emblema(LY,.70,s*.0,[(np.sin(a)*.0,0) for a in(0,1,2)],HI) if 0 else None
chq=lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.35,c_manga(c,.62),Q[:,2]-Z(.20)-.035*np.clip((Q[:,1]-cw0)/.12,-1,1)*-1),c_cuello(Q,.0)),c_abre(Q,c,lambda z:.060+.034*suave((z-.55)/.4)+.03*suave((.45-z)/.3)))
CH=prenda('chaqueta',chq,lambda Q,c:.028+.020*np.exp(-((c['z']-.2)/.2)**2)+.012*(bw(c)>.5),G,suav=14,dec=.46,sub=1,borde=.018,forro=B2,pliegues=arruga(1.1),sim=dict(frames=16,sobra=.05,rig=11));[filo(CH,l_,.0095,BL,alto=.018,nom='ribCh') for l_ in CH.lz]
for s in(1,-1):
    for i in range(3): costura(CH,[frente(.72-.10*i,s*.150,.06),frente(.68-.10*i,s*.128,.06),frente(.665-.10*i,s*.105,.06)],.0042,NE,alza=.0005,nom='branquias',n=10)
    p=frente(.90,s*.078,.050);fijo([(*tubo(spl([p,p+[s*.004,-.014,-.05],p+[s*.010,-.016,-.115]],8),.0042,m=5)[:2],BL),(*elip(p+[s*.010,-.016,-.122],(.0085,.0085,.0125),7,9),NA)],'spine02','cordon','plas')
b=espalda(.74,0,.036);fijo([aletaE(b,.150,.170,.022,.050,np.column_stack([[1,0,0],[0,.10,-1],[0,1,.10]]),n=1100,muerde=(.052,.090))],'spine02','aletaD','tela');fijo([(*tubo([b+[s*.016,.0,.075],b+[s*.024,.0,0],b+[s*.016,.0,-.075]],.0050,m=6)[:2],BL) for s in(1,-1)],'spine02','pespunte','tela')
# cola de tiburon que cuelga de la chaqueta y se balancea
q=espalda(.20,0,.052);Lc=np.array([q+[0,-.012,.03],q+[0,.030,-.09],q+[0,.062,-.200],q+[0,.080,-.300]]);cadena('cola','spine04',Lc,r=.04,g=5,k=9,d=.88,c=64|2);v1,f1,t1,a1=tubo(spl(Lc,16),lambda t,q:np.sqrt(1/((np.cos(q)/(.062*(1-t)**.8+.013))**2+(np.sin(q)/(.030*(1-t)**.8+.012))**2)),up=(1,0,0),m=12);c1=np.where((nor(np.gradient(spl(Lc,16),axis=0))[0]@np.zeros(3)+(normales(v1,f1)@np.array([0,-1,0]))>.35)[:,None],hx(BL),hx(G));L=[(v1,f1,c1)];e1=Lc[-1];f=Esc(.0060)
for u_,l_ in((1,.105),(-1,.150)):
    for t in np.linspace(0,1,8): f.elip(e1+[0,.034*t+.03*t**2,-.004+u_*l_*t*-1],[.010*(1-t*.6),.034*(1-t)**.7+.006,.016],G if t<.75 else G2,k=.012)
v2,t2=f.malla(900);L.append((v2,[tuple(i) for i in t2],f.colores(v2,.004)));v,f_,c=une(L);mete('colaT',v,f_,c,'tela',None,wc=reparte('cola',v))
# ---- collar de dientes y cuentas, silbato, banador con olas, cordon y bolsa
LL=spl([[-.058,yn-.040,Z(1.14)],frente(.97,-.045,.022),frente(.88,0,.028),frente(.97,.045,.022),[.058,yn-.040,Z(1.14)]],23);G_=[(*tubo(LL,.0030,m=5)[:2],N2)]
for i in range(2,21,2): t_=abs(i-11)/10;G_.append((*elip(LL[i],(.0062,)*3,6,8),[HI,NA,BL][i//2%3]));l_=.024+.016*(1-t_);G_.append((*tubo([LL[i+1] if i<20 else LL[i],LL[min(i+1,22)]+[0,-.006,-l_*.5],LL[min(i+1,22)]+[0,-.006,-l_]],lambda t,q:.0088*(1-t)**.8+.0006,m=6)[:2],'#fffaf0'))
fijo(G_,'spine01','collar','brillo')
wv=lambda Q,s_:Q[:,2]+.016*np.sin(Q[:,0]*62+np.sin(Q[:,1]*30))+.007*np.sin(Q[:,0]*130+1)
BA=pant(AZ,z1=.17,t1=.90,off=.022,ancho=(.7,.55,.030),sim=dict(frames=16,sobra=.05,rig=10),nom='banador',dec=.46,sub=1,arr=1.1,zonas=[(lambda Q,c:.0125-np.abs((wv(Q,0)/.084)%1-.5)*.084,NA),(lambda Q,c:.0045-np.abs(((wv(Q,0)-.022)/.084)%1-.5)*.084,CR),(lambda Q,c:.0050-np.abs(((wv(Q,0)+.026)/.084)%1-.5)*.084,A2)],cintura=(CR,.0095,.024))
q=elipse(.13,.040)(0);fijo([(*elip(q+[0,-.004,0],(.010,.008,.009),7,9),BL)]+[(*tubo(spl([q+[0,-.006,0],q+[s*.024,-.014,.012],q+[s*.032,-.010,-.008],q+[0,-.006,0]],11),.0042,m=5)[:2],BL) for s in(1,-1)]+[(*tubo([q+[0,-.006,0],q+[s*.014,-.014,-.040],q+[s*.020,-.012,-.078]],.0042,m=5)[:2],BL) for s in(1,-1)]+[(*elip(q+[s*.020,-.012,-.082],(.0062,.0062,.009),6,8),NA) for s in(1,-1)],'spine05','lazo','tela')
q=elipse(.12,.060)(1.35);fijo([(*torno(q+[.006,0,-.040],[(-.044,.0),(-.040,.026),(-.010,.032),(.014,.024),(.022,.014),(.030,.020)],14),CR),(*torno(q+[.006,0,-.040],[(.014,.0225),(.022,.0165)],14),N2),(*placa(q+[.040,0,-.052],[(-.014,-.006),(0,.012),(.014,-.006),(.004,-.004)],.003,giro(0,0,90)),A2)],'spine05','bolsaP','tela')
# ---- brazos: pulseras de la amistad y muneca vendada; piernas: tatuaje de olas, neopreno con rodillera, invento en el tobillo
for t_,c_ in((1.70,HI),(1.755,NA),(1.81,BL),(1.86,'#e8506a')): aro('b',t_,.013,.0060,c_,lados='L',alto=.009)
funda2('b',1.52,1.98,.013,BL,lados='R',nom='vendaM',suav=2,sub=0,dec=.8,arr=1.2,zonas=[(lambda Q,c:.0022-np.abs(((Q[:,0]*.9+Q[:,2]*.5)/.018)%1-.5)*.018,B2)])
def pint(Q,N,c):
    w=Q[:,2]*60+2.0*np.sin(np.arctan2(Q[:,0]+.165,-(Q[:,1]-cw0))*3);m=(Q[:,0]<-.02)&(Q[:,2]<z0('lowerleg01.R')+.02)&(Q[:,2]>z0('foot.R')+.16);c=np.where((m&(np.sin(w)>.25))[:,None],hx('#2c2a44'),c);return np.where((m&(np.abs(np.sin(w)-.05)<.14))[:,None],hx('#3a9ab8'),c)
X['pinta_piel']=pint
funda2('p',.70,2.00,.006,NE,lados='L',nom='neopreno',suav=2,sub=1,dec=.55,gl=.2,mat='plas',zonas=[(lambda Q,c:.012-np.abs(pz(c)-1.52)*.30,HI),(lambda Q,c:.006-np.abs(pz(c)-1.62)*.30,NA)])
c=rama('L','p')(1.0);fijo([(*elip(c+[0,-.040,0],(.056,.034,.062),10,16),NA),(*elip(c+[0,-.056,.0],(.038,.026,.042),9,14),BL),(*placa(c+[0,-.0835,-.004],[(-.020,-.016),(-.004,.020),(.004,.020),(.002,.004),(.020,-.016)],.004),A2)],{'lowerleg01.L':.5,'upperleg01.L':.5},'rodillera','plas');aro('p',.90,.012,.0085,A2,lados='L',alto=.014);aro('p',1.12,.012,.0085,A2,lados='L',alto=.014)
aro('p',1.80,.016,.0105,NE,lados='R',alto=.026);r=rama('R','p');fijo([(*tubo([r(1.80-.30*t)+np.array([np.sin(t*38)*.064,-np.cos(t*38)*.066,.006*np.sin(t*9)]) for t in np.linspace(0,1,84)],.0052,m=5)[:2],NA)],{'lowerleg01.R':1},'invento','plas')
calza(A2,BL,punta=BL,talon=NA,vira=HI,cordon=BL,lengua=NA,cana=.052,alto=.034,ancho=1.10,ojal=OR,zonas=[(lambda v,y,z,x:.007-np.abs(v[:,2]-z-.045-.014*np.sin(v[:,1]*46)),BL)])
def mk(k,po,**q):
    if k: return [po([(s*.20,u),(s*.30,u+.022),(s*.30,u+.004),(s*.20,u-.016)],HI,.95) for s in(1,) for u in(.335,.295)]
    return [po([(-.20,u),(-.30,u+.022),(-.30,u+.004),(-.20,u-.016)],HI,.95) for u in(.335,.295)]+[po([(-.10,.60),(-.075,.60),(-.115,.50),(-.128,.50)],'#5c3220',.6)]
termina();caraw(ojo=('#1a5a7a','#2ac8dc','#d0fff8'),ceja='#8a5a2a',cg=.022,ct=.09,ca=-.02,labio='#7a2f3a',labio2='#a8505a',pest=.9,rubor=.16,bs='sonrisa',colm=1,bw=.125,pecas=3,marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'sira')
