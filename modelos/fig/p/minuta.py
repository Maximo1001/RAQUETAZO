cuerpo('minuta',g='f',edad=.2,mus=.40,peso=.24,pier=.55,hom=-.05,cint=.62,H=.282,piel='#eebd98',mano=.4)
cabeza(mand=.96,menton=1.05,nariz=.9,labio=1.0,pomulo=.7,moflete=.95)
PE,P2,P3='#d9d2ea','#a99fc6','#ffffff';AZ,A2,VI,V2,VC,OR,ON,O3,BL,B2,TU,CO,C3,RO='#2a2a66','#1a1a46','#5a3f9c','#3c2874','#9a7ad8','#e2b44a','#9a6c1e','#ffe6a0','#fbf8ff','#d6d0ea','#3cd0bc','#b8783c','#e0a060','#e0344a'
def engr(c,r,n,R,col,col2=None,g=.007,rad=5,cu=.34):
    """engranaje macizo con dientes, radios y eje"""
    L=[];a=np.linspace(0,2*PI_,n*4,endpoint=False);k=np.arange(n*4)%4;ro=np.where((k==1)|(k==2),r*1.0,r*.83);p=np.stack([np.cos(a)*ro,np.sin(a)*ro],1);q=np.stack([np.cos(a)*r*.62,np.sin(a)*r*.62],1);m=len(a);V_=np.concatenate([np.c_[p,np.full(m,g)],np.c_[p,np.full(m,-g)],np.c_[q,np.full(m,g)],np.c_[q,np.full(m,-g)]]);F_=[]
    for i in range(m): j=(i+1)%m;F_+=[(i,j,2*m+j,2*m+i),(m+j,m+i,3*m+i,3*m+j),(m+i,m+j,j,i),(2*m+i,2*m+j,3*m+j,3*m+i)]
    L.append((c+V_@R.T,F_,col))
    for i in range(rad): b=i/rad*2*PI_;L.append((*tubo([c+R@np.array([0,0,0]),c+R@np.array([np.cos(b)*r*.68,np.sin(b)*r*.68,0])],r*.075,m=5)[:2],col2 or col))
    L.append((*torno(c,[(-g*1.5,r*cu*.7),(g*1.6,r*cu*.7),(g*2.4,r*cu*.4),(g*2.5,0)],12,R),col2 or col));return L
# ---- pelo plateado: ondas al agua, mono alto en espiral y agujas de reloj
casco(lo=.81,lat=.50,nuca=.20,vol=.078,surcos=16,col=PE,peina=.7)
for a0,a1,u1,w_,c_ in((6,34,.60,.034,PE),(12,52,.52,.036,P2),(20,68,.44,.032,PE),(-4,-24,.64,.030,P2),(-10,-46,.55,.036,PE),(-18,-66,.45,.032,PE)): s=np.sign(a1);gordo([sobre(a0,.93,.10),sobre(a0+s*4,.85,.19),sobre((a0+a1)/2,.76,.205),sobre(a1,u1+.06,.185),sobre(a1+s*14,u1,.20),sobre(a1+s*22,u1-.03,.13)],w_,.016,col=c_,pt=P3,g0=.2,g1=.55,n=12,punta=.60)
b=np.array([0,.035,1.085*HC])
for z,R_,r_,n_,gi in((0,.066,.040,10,0),(.052,.050,.033,8,.4),(.094,.030,.026,6,.2)):
    for i in range(n_): a=i/n_*2*PI_+gi;L=[b+np.array([np.cos(a+q)*R_,np.sin(a+q)*R_,z-r_*.8+r_*1.8*q/.9]) for q in np.linspace(-.12,1.02,7)];gordo(L,r_*1.25,r_*.72,col=PE if i%2 else P2,pt=P3,g0=.25,g1=.6,n=9,punta=.80,ref=b+[0,0,z])
def tira(p,l_,r_,g_,vu,k,sg):
    t=np.linspace(0,1,24);L=np.stack([p[0]+sg*.012*t+np.cos(t*vu*2*PI_)*r_*(1-.35*t),p[1]-.006*t+np.sin(t*vu*2*PI_)*r_*(1-.35*t),p[2]-l_*t],1);cadena(k,'head',np.array([p,p-[0,0,l_*.5],p-[0,0,l_]])+O,r=.02,g=6,k=9,kf=.6,d=.9,c=1|2|32);gordo(list(L),g_,g_*.60,col=PE,pt=P3,n=24,cad=k,punta=.86,ref=p-[sg*.2,-.05,0],g0=.2,g1=.9)
for s in(1,-1): tira(sobre(s*80,.40,.17),.20,.014,.020,2.8,f'ti{s}',s);tira(sobre(s*66,.46,.17),.12,.010,.013,2.2,f'tj{s}',s)
for i,a in enumerate((124,148,172,188,212,236)): gordo([sobre(a,.16,.05),sobre(a,.42,.115),sobre(a,.75,.125),b+[0,.03,-.01]],.044,.019,col=PE if i%2 else P2,pt=P3,g0=.4,g1=.9,n=9,punta=.97)
AC=[]
for s,l_,hx_,w_ in((1,.215,38,.022),(-1,.165,-52,.028)):
    d=np.array([np.sin(np.radians(hx_)),-.04,np.cos(np.radians(hx_))]);x=nor(np.cross(d,[0,1,0]));p=b+[0,-.02,.045];pt_=lambda t,w:p+d*t+x*w;AC.append((*tubo([pt_(-.075,0),pt_(l_*.62,0)],.0062,m=7)[:2],OR));V_=np.array([pt_(l_*.55,0),pt_(l_*.70,w_),pt_(l_*1.0,0),pt_(l_*.70,-w_)]);V_=np.concatenate([V_-[0,.0045,0],V_+[0,.0045,0]]);AC.append((V_,[(0,1,2,3),(7,6,5,4)]+[(i,(i+1)%4+0,(i+1)%4+4,i+4)[::-1] for i in range(4)],O3));AC.append((*tubo([pt_(-.070+.018*np.cos(q),.018*np.sin(q)) for q in np.linspace(0,2*PI_,17)],.0046,up=(0,1,0),m=6,cap=False)[:2],OR))
AC+=engr(b+[0,-.082,.006],.032,10,giro(90),ON,OR,g=.006);cab(AC,'agujas','metal')
# diadema con lente de relojero sobre la frente
L=np.array([sobre(a,.80+.03*np.cos(np.radians(a)),.200) for a in np.linspace(-180,180,32,endpoint=False)]);AC=[(*tubo(np.concatenate([L,L[:1]]),lambda t,q:np.sqrt(1/((np.cos(q)/.0045)**2+(np.sin(q)/.0095)**2)),up=lambda q:q*[1,1,0],m=6,cap=False)[:2],AZ)];p=sobre(20,.80,.235);d=nor(p-np.array([0,.02,.70*HC]));R=alinea([0,0,1],d);AC2=[(*torno(p,[(-.014,.030),(-.004,.036),(.010,.037),(.018,.032),(.014,.027)],20,R,cap=False),OR),(*torno(p+d*.016,[(0,.034),(.008,.034)],20,R,cap=False),ON)]+[(*tubo([p+R@np.array([.034,0,.004]),p+R@np.array([.050,.012,.004]),p+R@np.array([.050,.030,.006])],.0042,m=5)[:2],ON),(*torno(p+R@np.array([.052,.040,.006]),[(-.005,.013),(.005,.013)],14,R),OR)];cab(AC,'diadema','plas');cab(AC2,'lupa','metal');cab([(*torno(p,[(.002,.029),(.010,.022),(.014,.0)],16,R),TU),(*tubo([p+R@np.array([-.014,.004,.016]),p+R@np.array([-.006,.015,.015])],.0030,m=4)[:2],'#ffffff')],'lente','brillo')
for s in(1,-1): p=sobre(s*92,.28,.02)+[s*.020,-.002,-.040];cab(engr(p,.021,9,giro(90,0,s*60),OR,O3,g=.004)+[(*tubo([p+[0,0,.018],p+[-s*.002,0,.034]],.0022,m=4)[:2],OR)],'pend','metal')
# ---- blusa de seda con mangas de farol, cuello alto y chorrera
yn=bon('neck01')[1];cr=lambda Q,c:np.where(bw(c)>.32,-1,np.minimum(Q[:,2]-Z(.06)+.04*np.clip(1-np.abs(Q[:,0])/.09,0,1)*(Q[:,1]<cw0),Z(.62)+.05*np.clip((np.abs(Q[:,0])-.03)/.09,0,1)-Q[:,2]))
BLU=top(BL,z0=.10,manga=.20,cuello=-.008,off=.010,nom='blusa',sub=1,dec=.42,arr=.8,oculta=[cr],sim=None)
cuelloV([(.058,.005),(.060,.040),(.064,.054)],BL,B2,canto=OR,ab=2.95,ond=.004,yo=.004)
for s in 'LR':
    funda('b',s,.02,.86,lambda t,a:.016+.066*np.sin(PI_*np.clip(t*.98+.02,0,1))**.62*(1+.09*np.cos(a*10)),lambda t,a,v:np.where((np.cos(a*10)>-.5)[:,None],hx(BL),hx(B2)),n=14,m=40,nom='farol');fn=rama(s,'b');sg=1 if s=='L' else -1;c=fn(.30)+[sg*.082,-.002,.030];fijo(engr(c,.034,10,giro(0,sg*62),OR,ON,g=.006)+[(*elip(c+[sg*.014,0,.008],(.011,.011,.011),6,9),TU)],{'upperarm01.'+s:1},'hombroE','metal')
aro('b',.86,.018,.015,VI,alto=.026);funda2('b',.90,1.80,.008,A2,nom='mangote',suav=3,dec=.55,sub=1,alto_=(OR,.006,.010,'metal'),bajo=(OR,.009,.016,'metal'),arr=.5)
for s in 'LR': fn=rama(s,'b');sg=1 if s=='L' else -1;fijo([(*elip(fn(t_)+[sg*.0,-.050+.012*(t_-1),.010],(.0065,.0055,.0065),6,8),OR) for t_ in np.linspace(1.05,1.70,6)],{'lowerarm01.'+s:1},'botM','metal')
G_=[]
for i in range(5):
    p=frente(1.06-.082*i,0,.026+.003*i);wv=.026+.007*i
    for k_ in range(9): q=(k_-4)/4;G_.append((*tubo([p+[q*wv*.25,0,.010],p+[q*wv*.75,-.010-.006*(k_%2),-.012],p+[q*wv,-.008-.010*(k_%2),-.038]],lambda t,qq:.0068*(1-.25*t),m=5)[:2],BL if k_%2 else B2))
fijo(G_,'spine01','chorrera','tela');p=frente(1.085,0,.036);fijo([(*torno(p,[(-.006,.020),(.004,.022),(.008,.016),(.009,0)],16,giro(80)),OR)],'spine01','broche','metal');fijo([(*elip(p+[0,-.011,0],(.012,.008,.014),7,11),TU)],'spine01','brocheP','brillo')
# ---- corse bajo pecho de brocado con ballenas, cadenas y reloj de esfera en la cintura
CS=prenda('corse',cr,.017,AZ,suav=10,dec=.6,sub=1,borde=.014,forro=V2,gl=.15,pliegues=arruga(.2),zonas=[(lambda Q,c:np.where(Q[:,1]<cw0+.02,.040-np.abs(Q[:,0]),-1),VI)]);[filo(CS,l_,.0060,OR,alto=.0095,mat='metal',nom='ribCs') for l_ in CS.lz]
for s in(1,-1):
    for x_,x2 in((.040,.044),(.082,.100)): costura(CS,[frente(z,s*np.interp(z,[.1,.3,.6],[x2,x_,x2]),.03) for z in(.60,.48,.36,.24,.10)],.0040,OR,alto=.0060,mat='metal',nom='ballena',n=18)
for z in(.50,.56): costura(CS,[frente(z,-.038,.03),frente(z-.012,0,.03),frente(z,.038,.03)],.0036,O3,alto=.0045,mat='metal',nom='galon',n=9)
c=frente(.27,0,.046);R=giro(90)@giro(0);R=alinea([0,0,1],nor([0,-1,.04]));N_=[(*torno(c,[(-.014,.060),(.0,.066),(.012,.064),(.016,.056),(.012,.053)],30,R,cap=False),OR),(*torno(c,[(-.012,.058),(.006,.056)],24,R),O3)];fijo(N_+[(*elip(c+R@np.array([np.cos(q)*.0655,np.sin(q)*.0655,.004]),.0050,5,7),ON) for q in np.arange(12)*PI_/6]+[(*torno(c+[0,-.004,.076],[(-.006,.010),(.008,.012),(.012,.008)],10),OR)],'spine05','esferaA','metal')
f_=[(*torno(c,[(.0062,.0545),(.0075,.0)],30,R),'#fffdf2')]
for i in range(12): q=i*PI_/6;f_.append((*tubo([c+R@np.array([np.sin(q)*.0485,np.cos(q)*.0485,.010]),c+R@np.array([np.sin(q)*(.036 if i%3==0 else .042),np.cos(q)*(.036 if i%3==0 else .042),.010])],.0032 if i%3==0 else .0020,m=4)[:2],A2))
for q,l_,g_,cc in((-.9,.027,.0042,A2),(.35,.040,.0032,A2),(2.2,.040,.0016,RO)): f_.append((*tubo([c+R@np.array([-np.sin(q)*.008,-np.cos(q)*.008,.013]),c+R@np.array([np.sin(q)*l_,np.cos(q)*l_,.013])],lambda t,qq,g_=g_:g_*(1-t*.5),m=5)[:2],cc))
f_.append((*elip(c+R@np.array([0,0,.014]),.0055,6,8),OR));fijo(f_,'spine05','esferaB','brillo')
fijo(engr(c+[.082,.016,.020],.034,11,alinea([0,0,1],nor([.55,-1,0])),CO,C3)+engr(c+[-.084,.016,-.012],.040,13,alinea([0,0,1],nor([-.55,-1,0])),OR,ON)+engr(c+[.074,.014,-.046],.024,9,alinea([0,0,1],nor([.5,-1,0])),ON,OR),'spine05','ruedas','metal')
for s in(1,-1): L=[frente(.13,s*.075,.050),frente(.02,s*.110,.062),frente(.10,s*.150,.050)];fijo([(*tubo(spl(L,18),lambda t,q:.0034*(1+.45*np.sin(t*90)),m=5)[:2],OR)],'spine05','cadenaR','metal')
# ---- mecanismo de cuerda en la espalda: tres ruedas y llave
b=espalda(.42,0,.030);Rb=alinea([0,0,1],nor([0,1,.05]));fijo([(*torno(b+[0,-.006,0],[(-.006,.090),(.006,.088),(.010,.080),(.011,0)],24,Rb),A2)]+[(*tubo([b+Rb@np.array([np.cos(q)*.089,np.sin(q)*.089,.004]) for q in np.linspace(0,2*PI_,33)],.0055,up=Rb[:,2],m=6,cap=False)[:2],OR)]+engr(b+Rb@np.array([.028,.026,.018]),.048,13,Rb,OR,ON)+engr(b+Rb@np.array([-.036,.010,.014]),.036,10,Rb,CO,C3)+engr(b+Rb@np.array([.006,-.040,.018]),.034,10,Rb,TU,'#2a9a8c'),'spine03','cuerda','metal')
k_=b+Rb@np.array([.028,.026,0]);fijo([(*tubo([k_,k_+[0,.090,0]],.0085,m=8)[:2],ON)]+[(*tubo([k_+[0,.092,0],k_+[s*.030,.094,.030],k_+[s*.058,.094,.0],k_+[s*.030,.094,-.030],k_+[0,.092,0]],.0085,up=(0,1,0),m=7)[:2],OR) for s in(1,-1)],'spine03','llave','metal')
# ---- falda abierta de dos caras con numeros, minifalda y enagua
nu=lambda t,a,v:np.where((t>.92)[:,None],hx(OR),np.where((np.abs(t-.86)<.018)[:,None],hx(O3),np.where((np.abs(t-.72)<.012)[:,None],hx(OR),np.where(((t>.735)&(t<.835)&(np.abs((np.degrees(a)%12)-6)<1.6))[:,None],hx(VC),np.where((np.sin(a*26)>.3)[:,None],hx(AZ),hx('#24245c'))))))
falda(.08,.26,.055,lambda t,a,v:np.where((t>.86)[:,None],hx(OR),np.where((np.sin(a*24)>.1)[:,None],hx(VI),hx(V2))),off=.018,nc=10,seg=1,n='mini',filas=8,tabla=.010,nt=18,forro=V2)
falda(.10,.92,.20,nu,ang=(42,318),off=.034,nc=12,seg=4,n='fal',filas=36,forro=VI,r=.04,nt=22,tabla=.006)
cinto(.09,CO,off=.044,alto=.014,heb=None,tach=OR) if 0 else ribete([elipse(.09,.040)(a) for a in np.linspace(0,2*PI_,36,endpoint=False)],.0070,OR,cier=True,alto=.013,nom='cintoM',mat='metal',m=7)
q=elipse(.02,.080)(1.12);fijo([(*torno(q,[(-.034,.0),(-.030,.017),(-.004,.004),(.0,.0035),(.004,.004),(.030,.017),(.034,.0)],14),'#cfeef0'),(*torno(q,[(-.040,.020),(-.034,.021)],14),OR),(*torno(q,[(.034,.021),(.040,.020)],14),OR),(*elip(q+[0,0,-.024],(.013,.013,.007),6,9),'#f0c060')]+[(*tubo([q+[np.cos(b_)*.018,np.sin(b_)*.018,-.036],q+[np.cos(b_)*.018,np.sin(b_)*.018,.036]],.0026,m=5)[:2],ON) for b_ in np.arange(3)*2*PI_/3],'spine05','arena','brillo')
# ---- medias, botas altas de botones con engranaje y tacon
pant(A2,z1=.1,t1=1.4,off=.005,sim=None,arr=0,dec=.35,sub=0,zonas=[(lambda Q,c:.0020-np.abs(((Q[:,2]+Q[:,0])/.030)%1-.5)*.030,VI)])
funda2('p',1.02,1.98,.013,AZ,nom='bota',sub=1,dec=.5,arr=.5,gl=.35,mat='plas',alto_=(OR,.008,.014,'metal'),zonas=[(lambda Q,c:np.where(Q[:,1]<bon('lowerleg01.L')[1]+.01,.020-np.abs(np.abs(Q[:,0])-np.interp(Q[:,2],[bon('foot.L')[2],bon('lowerleg01.L')[2]],[bon('foot.L')[0],bon('lowerleg01.L')[0]])),-1),VI)])
for s in 'LR':
    r=rama(s,'p');sg=1 if s=='L' else -1;yb=lambda t_:np.interp(t_,[1.05,1.4,1.95],[-.066,-.066,-.050]);fijo([(*elip(r(t_)+[sg*.016,yb(t_),0],(.0075,.0055,.0075),6,8),OR) for t_ in np.linspace(1.12,1.90,8)],{'lowerleg01.'+s:1},'botB','metal');c=r(1.06)+[sg*.072,-.006,.0];fijo(engr(c,.026,9,giro(0,90),OR,ON,g=.005),{'lowerleg01.'+s:1},'ruedaB','metal')
calza(AZ,ON,punta=VI,talon=VI,vira=OR,cordon=None,cana=.030,alto=.028,ancho=.96,taco=.035,afila=.8,mat='brillo')
termina();caraw(ojo=('#24348a','#4a78e0','#cfe4ff'),ceja='#4a3a5a',cg=.018,ct=.11,ca=.034,labio='#7a3aa0',labio2='#a868c8',rubor=.32,pest=1.2,parpado='#6a4ab0',bs='sonrisa',eh=.080,marcas=lambda k,po,**q:(po([(.105,.150),(.116,.158),(.124,.148),(.113,.138)],'#3a1a3a',1)) if k else None)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'minuta')
