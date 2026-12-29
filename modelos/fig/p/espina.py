cuerpo('espina',g='m',edad=.4,mus=.50,peso=.30,pier=.40,hom=.30,cint=.15,H=.330,piel='#4a9a44',piel2='#2c6630',mano=.9)
VE,V2,V3,V4,CU,K2,K3,OR,ON,O3,RO,R2,AM,TU,CR,C2,NA,RS,R3,BL,B2,NE,ME='#4c9e46','#2c6a34','#82c85e','#1c4a28','#7e4e2c','#4c2c18','#b0784a','#f2ba40','#a8741e','#ffe79a','#d8442e','#8c241c','#ffca3c','#34a8a4','#f8ecd0','#dcc89c','#f08434','#f884b4','#ffc4dc','#fffaf0','#ddd4c4','#1c1420','#ccd2de'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.36);yn=bon('neck01')[1];rg=np.random.default_rng(3)
# ---- cabeza de saguaro: columna de costillas, ojos caidos, narizota, bigote de pua blanca que se abre por la mandibula
nc_=11;kr=lambda a:1+.060*np.cos(a*nc_)
na,nu=nc_*8,34;V_=[];cc=[]
for i in range(nu):
    t=i/(nu-1);z=-.070+.400*t;r=.124*np.interp(t,[0,.25,.72,.86,.94,.985,1],[.80,1.,.99,.88,.66,.34,.0])
    for j in range(na): a=2*PI_*j/na;k=kr(a);V_.append([np.sin(a)*r*k,.010-np.cos(a)*r*.94*k,z]);cc.append(hx(V2) if np.cos(a*nc_)<-.55 else (hx(V3) if np.cos(a*nc_)>.82 else hx(VE)))
V_=np.array(V_)*H_;cc=np.array(cc);F_=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nu-1) for j in range(na)];q=ruido3(V_,16,3);cc[(q>.34)]=hx(V3);cab([(V_,F_,cc)],'saguaro','piel');trK=cKDTree(V_);sup_=lambda a,z,o=0.:np.array([np.sin(a)*(.124*np.interp((z+.070)/.400,[0,.25,.72,.86,.94,.985,1],[.80,1.,.99,.88,.66,.34,.0])*kr(a)+o),.010-np.cos(a)*(.124*np.interp((z+.070)/.400,[0,.25,.72,.86,.94,.985,1],[.80,1.,.99,.88,.66,.34,.0])*.94*kr(a)+o),z])*H_
def puaE(c,o,n=4,l=.030,k=BL,g=.0016,ab=.55):
    L=[(*elip(c+o*.001,(.0055,.0055,.0045),4,7,alinea([0,0,1],o)),B2)];x=nor(np.cross(o,[.2,.3,1]));y=np.cross(o,x)
    for i in range(n): a=i*2*PI_/n+.4;d=nor(o+(x*np.cos(a)+y*np.sin(a))*ab*(0 if i==0 and n>4 else 1));L.append((*tubo([c,c+d*l*(1+.25*np.sin(i*2.))],lambda t,q:g*(1.05-t),m=3)[:2],k))
    return L
G_=[]
for i in range(nc_):
    a=2*PI_*i/nc_
    for z in np.arange(-.030,.262,.040)+(.020 if i%2 else 0):
        fr_=abs((a+PI_)%(2*PI_)-PI_)<.95
        if fr_ and .02<z<.235: continue
        p=sup_(a,z);G_+=puaE(p,nor([np.sin(a),-np.cos(a),.12]),4)
cab(G_,'puasC','pelo');gestos(man=E3(0,-.050,.080),par=E3(0,-.108,.176))
e=Esc(.0055)
for s in(1,-1): e.elip(E3(s*.046,-.094,.172),E3(.036,.026,.034),VE,k=.012);e.elip(E3(s*.046,-.118,.172),E3(.0275,.024,.0275),V2,k=.006).resta()
e.cap([E3(-.090,-.080,.218),E3(-.044,-.114,.222),E3(0,-.108,.212),E3(.044,-.114,.222),E3(.090,-.080,.218)],[.010*H_,.016*H_,.012*H_,.016*H_,.010*H_],VE,k=.014,n=16);e.cap([E3(0,-.108,.196),E3(0,-.132,.160),E3(0,-.144,.132)],[.013*H_,.019*H_,.026*H_],V3,k=.012,n=9);[e.elip(E3(s*.019,-.134,.126),E3(.0135,.014,.011),V3,k=.008) for s in(1,-1)]
V,Tq=e.malla(3400);C=e.colores(V,.006);en_cabeza(V,Tq,C,'rasgosE','piel');cab([(*elip(E3(0,-.112,.082),E3(.040,.014,.014),8,16),NE)],'bocaE','piel');v,f=elip(E3(0,-.110,.070),E3(.036,.018,.013),8,16);en_cabeza(v,tri_(f),V3,'labioE','piel','man');v,f=elip(E3(0,-.116,.077),E3(.020,.009,.006),7,12);en_cabeza(v,tri_(f),'#d86a78','lenguaE','piel','man')
for s in(1,-1):
    ojo3(E3(s*.0465,-.1030,.1720),.0285*H_,(s*.24,-1,-.02),'#fff8e8','#a8662a','#e8a85a',tam=.74,parp=V2,parp2=VE,ceja=-8,lad=s,sube=.12,baja=.56)
    for j in range(5): b=E3(s*(.016+.016*j),-.124+.010*j*j*.45,.226-.0020*(j-1.5)**2);gordo([b-[0,-.006,.006],b+[s*.012,-.016,.010],b+[s*(.028+.006*j),-.008,.002-.007*j]],.019,.012,col=BL if j%2 else B2,pt=ME,n=8,punta=.12,ref=b+[0,.1,0])
    for j,(x,z,l_,dz) in enumerate(((.006,.116,.075,-.030),(.014,.112,.110,-.036),(.022,.108,.142,-.030),(.020,.102,.105,-.056),(.012,.100,.070,-.050))): b=E3(s*x,-.138,z);gordo([b-[s*.006,-.010,0],b+[s*l_*.32,-.022,dz*.25],b+[s*l_*.70,.004,dz],b+[s*l_*.94,.030,dz*.55+.012*(j==2)]],.026,.017,col=BL if j%2==0 else B2,pt=ME,n=10,punta=.10,ref=b+[0,.1,0])
# ---- sombrero de ala ancha levantada, cinta de cuero con conchas de plata, estrella, flor rosa
hc=E3(0,.012,.236);Rh=giro(-7,-4);n_=72;a=np.linspace(0,2*PI_,n_,endpoint=False);S_=[]
for i,(r,z) in enumerate(((.126,.0),(.130,.006),(.160,.004),(.196,.004),(.228,.010),(.244,.018))): lv=np.abs(np.sin(a))**2.2*(i/5)**1.8*.075-np.maximum(0,np.cos(a))**2*(i/5)*.020;S_.append(np.stack([np.sin(a)*r*(1-.10*np.abs(np.sin(a))**3*(i/5)),-np.cos(a)*r*.98,z+lv],1)*H_)
C3=[(.128,.0),(.126,.030),(.121,.065),(.112,.096),(.098,.116),(.074,.124),(.040,.118),(.0,.112)];K=[np.stack([np.sin(a)*r*(1-.12*(i>2)*np.exp(-((np.cos(a)-.75)/.25)**2)*np.sign(1)),-np.cos(a)*r*.96,z-.026*(i>3)*np.exp(-(np.sin(a)*r/.030)**2)*(np.abs(np.cos(a))>.0)],1)*H_ for i,(r,z) in enumerate(C3)]
def rej(R_,k1,g=None): V_=np.concatenate(R_);m=len(R_);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(m-1) for j in range(n_)];return V_,F_
V_,F_=rej(S_,CU);n0=normales(V_,F_);F_=F_ if n0[:,2].mean()>0 else [q[::-1] for q in F_];n0=normales(V_,F_);cc=np.where((ruido3(V_,14,2)>.22)[:,None],hx('#8e5a34'),hx(CU));cab([(np.concatenate([V_+n0*.0045,V_-n0*.0045])@Rh.T+hc,F_+[tuple(k+len(V_) for k in q[::-1]) for q in F_],np.concatenate([cc,np.tile(hx(K2),(len(V_),1))])),(*tubo(np.concatenate([S_[5],S_[5][:1]])@Rh.T+hc,.0068,up=(0,0,1),m=6,cap=False)[:2],K3)],'alaE','tela')
V_,F_=rej(K,CU);n0=normales(V_,F_);F_=F_ if ((V_-[0,0,.05*H_])*n0).sum(1).mean()>0 else [q[::-1] for q in F_];cab([(V_@Rh.T+hc,F_,np.where((ruido3(V_,14,5)>.22)[:,None],hx('#8e5a34'),hx(CU)))],'copaE','tela');Hq=lambda t,r,z:hc+Rh@(np.array([np.sin(t)*r,-np.cos(t)*r*.96,z])*H_)
AC=[(*tubo([Hq(t,.1305,.018) for t in np.linspace(0,2*PI_,53)],lambda t,q:np.sqrt(1/((np.cos(q)/.005)**2+(np.sin(q)/.0145)**2)),up=lambda q:(q-hc)*[1,1,0],m=8,cap=False)[:2],K2)]
for i in range(12): t=i*PI_/6+.26;R=alinea([0,0,1],nor(Rh@np.array([np.sin(t),-np.cos(t),0])));p=Hq(t,.1345,.018);AC+=[(*torno(p,[(-.002,.0135),(.003,.0140),(.006,.0100),(.0065,0)],14,R),ME),(*elip(p+R[:,2]*.0055,(.0050,)*3,6,9),TU)]
cab(AC,'cintaE','metal')
c=Hq(-.80,.140,.040);nf=nor(Rh@np.array([np.sin(-.80),-np.cos(-.80),.35]));R=alinea([0,0,1],nf);P_=[pluma1(c+R@np.array([np.cos(q)*.006,np.sin(q)*.006,.003*k_]),R@np.array([np.cos(q),np.sin(q),.10+.42*k_]),nf,l_,w_,k2,pt=R3,curva=.14,m=6,tp=.62) for k_,l_,w_,n__,k2 in((0,.062,.017,9,RS),(1,.044,.014,7,'#fa6aa4')) for q in np.arange(n__)*2*PI_/n__+k_*.3];v,f,k=cierra2(P_);cab([(v,f,k)]+[(*elip(c+nf*.010,(.0095,)*3,7,11),AM)]+[(*tubo([c+nf*.012+R@np.array([np.cos(q)*.005,np.sin(q)*.005,0]),c+nf*.030+R@np.array([np.cos(q)*.012,np.sin(q)*.012,0])],.0016,m=4)[:2],AM) for q in np.arange(7)*2*PI_/7],'florE','pelo');cab(cierra2([pluma1(c-nf*.004,R@np.array([np.cos(q),np.sin(q),-.1]),nf,.060,.017,V3,pt=VE,curva=.1,m=6) for q in(2.2,3.6,5.2)]) and [cierra2([pluma1(c-nf*.004,R@np.array([np.cos(q),np.sin(q),-.1]),nf,.060,.017,V3,pt=VE,curva=.1,m=6) for q in(2.2,3.6,5.2)])],'hojaE','pelo')
cab([(*tubo(spl([Hq(s*1.45,.126,.0),E3(s*.142,-.020,.120),E3(s*.116,-.070,.010),E3(s*.030,-.112,-.050),E3(0,-.118,-.056)],20),.0044,m=6)[:2],K2) for s in(1,-1)]+[(*elip(E3(0,-.120,-.058),(.0105,)*3,7,11),TU)],'barbE','tela')
# ---- cuerpo de cactus con costillas: brazo extra a la espalda, vientre; poncho tejido de franjas con flecos
def cos_(k,t0,t1,nm,ld='LR'):
    an=lambda Q,c:np.arctan2(Q[:,1]-cw0,Q[:,2]-Z(.95)) if k=='b' else np.arctan2(Q[:,1]-cw0,np.abs(Q[:,0])-.125)
    return funda2(k,t0,t1,lambda Q,c:.004+.011*(.5+.5*np.cos(an(Q,c)*8))**.7,VE,lados=ld,nom=nm,suav=1,sub=1,dec=.45,mat='piel',zonas=[(lambda Q,c:(-np.cos(an(Q,c)*8)-.62)*.02,V2),(lambda Q,c:(np.cos(an(Q,c)*8)-.86)*.03,V3)])
cos_('b',.30,1.70,'braE');X['pinta_piel']=lambda Q,Nn,c:np.where((ruido3(Q,20,2)>.30)[:,None],hx(V3),c)
top(VE,oculta=[lambda Q,c:Q[:,2]-Z(.46)],z0=-.05,manga=.10,cuello=-.02,off=lambda Q,c:.006+.010*(.5+.5*np.cos(np.arctan2(Q[:,0],-(Q[:,1]-cw0))*14))*(bw(c)<.4),arr=0,dec=.5,sub=1,nom='troncoE',mat='piel',zonas=[(lambda Q,c:np.where(bw(c)<.4,(-np.cos(np.arctan2(Q[:,0],-(Q[:,1]-cw0))*14)-.62)*.02,-1),V2)])
G_={}
for s in 'LR':
    fn=rama(s,'b');L=[[],[]]
    for i in range(22):
        t=.40+1.22*(i/21);d=nor(fn(t+.1)-fn(t-.1));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);a=i*2.39996;o=x*np.cos(a)+y*np.sin(a);p=fn(t)+o*(.056 if t<1 else .048);L[int(t>1)]+=puaE(p,o,3,.026)
    fijo(L[0],{'upperarm01.'+s:1},'puasB','pelo');fijo(L[1],{'lowerarm01.'+s:1},'puasB','pelo')
b=np.array([.145,yn+.105,Z(1.02)]);Lb=spl([b+[-.04,-.05,-.02],b+[.050,.030,.000],b+[.100,.045,.070],b+[.106,.040,.190],b+[.100,.036,.270]],30);v,f,t,a=tubo(Lb,lambda t,q:.050*np.interp(t,[0,.8,.93,1],[.95,1,.74,.10])*(1+.10*np.cos(q*8)),up=(0,1,0),m=48);G=[(v,f,np.where((np.cos(a*8)<-.55)[:,None],hx(V2),np.where((np.cos(a*8)>.82)[:,None],hx(V3),hx(VE))))]
for i in range(16): j=9+i;q=i*2.39996;d=nor(Lb[j+1]-Lb[j-1]);x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);o=x*np.cos(q)+y*np.sin(q);G+=puaE(Lb[j]+o*.050,o,3,.026)
c=Lb[-1]+[0,0,.012];v,f,k=cierra2([pluma1(c,[np.cos(q),np.sin(q),.7],[0,0,1],.036,.012,RS,pt=R3,curva=.1,m=5) for q in np.arange(7)*2*PI_/7]);G+=[(v,f,k),(*elip(c+[0,0,.010],(.0095,)*3,6,9),AM)];fijo(G,{'spine01':1},'brazoEx','piel')
FR=[RO,AM,TU,CR,NA,R2,CR,TU,RO,AM];ZP=[.98,.86,.75,.64,.54,.44,.33,.22,.12,.02]
def pon(t,a,v):
    c=np.array([hx(FR[int(min(9,x*9.99))]) for x in t]);d=np.degrees(a)%360;zz=np.abs(((d/12)%1)-.5)*2
    for b_,k1 in((1.5,NE),(4.5,BL),(7.5,RO)): c[np.abs(t*10-b_-(zz-.5)*.9)<.20]=hx(k1)
    return c
e_=elipse(.93,.02);shx=abs(bon('upperarm01.L')[0])
def recP(a,t):
    s_=np.sin(a);co_=np.cos(a);r0=np.array([s_*.100,yn+.002-co_*.100,Z(1.135)-.018*co_]);r1=np.array([s_*(shx+.075)*1.0,cw0-co_*.150,Z(.98)-.02*abs(s_)]);r2=np.array([s_*(shx+.135),cw0-.006-co_*.196,Z(.30)-.055*np.cos(a*2)*0-.09*np.abs(co_)**2]);u=min(1,t/.30);w=max(0,(t-.30)/.70);return (r0*(1-u)+r1*u+np.array([0,0,.022*np.sin(PI_*u)])) if t<=.30 else r1*(1-w)+r2*w+np.array([s_*.02,-co_*.02,0])*np.sin(PI_*w)
panel('pon','spine01',None,None,RO,(0,360),nc=14,seg=4,filas=30,rec=recP,pat=pon,nt=30,tabla=.004,r=.050,g=5,k=9,kf=.55,d=.86,c=2|16|32|64,forro=R2,mat='tela',cubre=False)
B_=[o for o in OB if o['n']=='pon'][0];Vp=np.asarray(B_['V']);M_=90;L=[]
for j in range(0,M_,2): p=Vp[-M_+j];o=nor((p-[0,cw0,p[2]])*[1,1,0]);L.append((*tubo([p,p+o*.004-[0,0,.024],p+o*.002-[0,0,.052+.006*(j%4)]],.0062,m=5)[:2],[CR,RO,AM,TU][(j//2)%4]))
cosef('pon',L,'flecoPon','tela')
rib=[[np.sin(t)*.106,yn-.004-np.cos(t)*.108,Z(1.15)-.022*np.cos(t)+.005*np.sin(t*4)] for t in np.linspace(0,2*PI_,30,endpoint=False)];ribete(rib,.0215,TU,cier=True,m=9,nom='panE',alto=.026,pat=lambda t,a,v:np.where((np.hypot((t*18)%1-.5,((a/1.05)%1)-.5)<.24)[:,None],hx(BL),hx(TU)))
p,n=enfal('pon',26,Z(.80),.014);R=alinea([0,0,1],n);st=[];rs=.046
for i in range(12): q=i*PI_/6;r=rs if i%2==0 else rs*.52;st.append([np.sin(q)*r,np.cos(q)*r,0])
V_=np.array([p+R@np.array(q) for q in st]+[p+n*.012]+[p+R@np.array(q)-n*.005 for q in st]);F_=[(i,(i+1)%12,12) for i in range(12)]+[(i+13,(i+1)%12+13,(i+1)%12,i) for i in range(12)];nn=normales(V_[:13],F_[:12]);F_=F_ if (nn[12]@n)>0 else [q[::-1] for q in F_];cosef('pon',[(V_,F_,OR)]+[(*elip(p+R@np.array([np.sin(i*PI_/3)*rs,np.cos(i*PI_/3)*rs,.002]),(.0072,)*3,6,9),O3) for i in range(6)]+[(*torno(p+n*.004,[(.004,.017),(.011,.016),(.012,0)],16,R),O3),(*elip(p+n*.014,(.008,.008,.006),7,11,R),RO)],'placaE','metal')
# ---- canana con cartuchos-bola, pistolera vacia con lata de regar, zahones con flecos, botas con espuelas
cinto(.0,K2,off=.036,alto=.026,g=.0090,heb='placa',heb_col=OR,tach=None);e1=elipse(-.03,.056)
for i,a_ in enumerate(np.linspace(-2.7,2.7,19)):
    if abs(a_)<.42: continue
    q=e1(a_)+[0,0,.006*np.sin(a_*3)];fijo([(*tubo([q-[0,0,.022],q+[0,0,.016]],.0072,m=8)[:2],OR),(*elip(q+[0,0,.018],(.0070,.0070,.0110),6,9),ME),(*caja(q,(.0090,.0090,.0080),giro(0,0,np.degrees(a_)),.3),CU)],'spine05','canana','metal')
b=elipse(.0,.085)(-1.15);cadena('reg','pelvis',np.array([b,b+[-.006,0,-.08],b+[-.012,-.004,-.20]]),r=.05,g=7,k=9,kf=.6,d=.87,c=64);c=b+[-.014,-.004,-.150];L=[(*torno(c,[(-.046,0),(-.045,.036),(-.040,.038),(.034,.034),(.040,.036),(.041,.029),(.020,.026)],20),TU),(*tubo(spl([c+[-.0,-.030,-.030],c+[-.010,-.072,.010],c+[-.014,-.098,.050]],10),lambda t,q:.0095*(1-.25*t),m=8)[:2],TU),(*torno(c+[-.015,-.104,.058],[(-.008,.009),(.006,.021),(.010,.022),(.0115,0)],14,alinea([0,0,1],nor([-.05,-.5,.85]))),OR),(*tubo(spl([c+[0,.030,-.024],c+[0,.066,.000],c+[0,.050,.046],c+[0,.026,.034]],12),.0058,m=7)[:2],CU),(*tubo(spl([c+[0,-.030,.038],c+[0,0,.088],c+[0,.030,.038]],12),.0052,m=7)[:2],CU)]+[(*torno(c,[(z-.004,r),(z,r*1.05),(z+.004,r)],20,cap=False),OR) for z,r in((-.030,.0375),(.026,.0352))]+[(*tubo([b,c+[0,0,.088]],.0042,m=5)[:2],K2)];v,f,k_=une(L);mete('regadera',v,f,k_,'metal',None,wc=reparte('reg',v))
pant('#3c5a8c',z1=.0,t1=1.50,off=.012,sim=dict(frames=12,sobra=.04,rig=11,grav=.5),dec=.42,sub=1,nom='vaquero')
ZH=pant(CU,z1=-.10,t1=1.62,off=.028,vuelo=.026,sim=None,arr=1.1,dec=.45,sub=1,nom='zahon',mat='plas',gl=.2,tapa=False,oculta=[],zonas=[(lambda Q,c:np.where(ruido3(Q,13,3)>.26,.01,-1),'#8e5a34')]) 
for s in 'LR':
    fn=rama(s,'p');q=1 if s=='L' else -1;L=[[],[]]
    for i in range(24): t=.12+1.46*i/23;p=fn(t)+[q*np.interp(t,[0,.5,1,1.6],[.138,.128,.104,.108]),.006,0];L[int(t>1)].append((*tubo([p-[q*.012,0,0],p+[q*.020,0,-.006],p+[q*.034,.0,-.040-.006*(i%2)]],lambda t,qq:.0056*(1-.3*t),m=5)[:2],[K3,CR,K3][i%3]))
    fijo(L[0],{'upperleg01.'+s:1},'flecoZ','tela');fijo(L[1],{'lowerleg01.'+s:1},'flecoZ','tela')
    for t in(.30,.62,1.18): p=fn(t)+[q*np.interp(t,[0,.5,1,1.6],[.136,.128,.104,.108]),-.022,0];R=alinea([0,0,1],nor([q,-.35,0]));fijo([(*torno(p,[(-.003,.0165),(.003,.0175),(.007,.012),(.0075,0)],14,R),ME),(*elip(p+R[:,2]*.007,(.0055,)*3,6,9),TU)],{('upperleg01.' if t<1 else 'lowerleg01.')+s:1},'conchaZ','metal')
calza(K3,K2,punta=K2,talon=K2,vira=OR,cordon=None,cana=.150,alto=.024,ancho=1.08,puntera=.018,afila=.7,taco=.030,mat='brillo')
for s in 'LR':
    an=bon('foot.'+s);q=P[cuer][wf[s][cuer]>.5];y1_=q[:,1].max();zf=q[:,2].min();xc=q[:,0].mean();fijo([(*tubo([[xc-.044,an[1]-.030,zf+.056],[xc-.048,y1_-.010,zf+.050],[xc,y1_+.020,zf+.048],[xc+.048,y1_-.010,zf+.050],[xc+.044,an[1]-.030,zf+.056]],.0060,m=6)[:2],OR),(*tubo([[xc,y1_+.018,zf+.048],[xc,y1_+.044,zf+.052]],.0055,m=6)[:2],OR)]+[(*tubo([[xc,y1_+.050,zf+.052],[xc,y1_+.050+np.cos(k)*.024,zf+.052+np.sin(k)*.024]],lambda t,qq:.0060*(1.05-t),m=5)[:2],O3) for k in np.arange(8)*PI_/4],{'foot.'+s:1},'espuela','metal')
aro('b',1.62,.018,.0125,CU,alto=.026,mat='plas');aro('b',1.62,.024,.0045,OR,alto=.006,mat='metal');X['unas']=V3
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=VE)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'espina')
