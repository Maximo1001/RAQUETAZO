cuerpo('bombarda',g='m',edad=.35,mus=.3,peso=1,pier=-.65,hom=0,cint=-.8,H=.325,piel='#f0c09a',mano=.5)
cabeza(mand=1.14,menton=.95,moflete=1.24,nariz=1.45,narizx=1.45,labio=.7,ceno=.2)
PE,P2,P3='#8a4c28','#6a3418','#b06c3a';MO,M2,M3,AM,A2,OR,ON,BL,B2,RO,R2,CU='#6a2ab0','#481a80','#9058d8','#ffcf30','#d89a18','#f0b428','#a8741a','#fbf6ff','#d8d0ea','#d8324a','#9a1c34','#4a2a3a'
# ---- pelo con rizos en las sienes, cejas y mostacho monumental que se enrosca
casco(lo=.82,lat=.44,nuca=.20,vol=.066,surcos=14,col=PE)
for s in(1,-1):
    for j,(a,u,l) in enumerate(((74,.54,.030),(80,.42,.034),(76,.30,.032))): c=sobre(s*a,u,.075);gordo([c+[s*.010*np.cos(q),-.030*np.sin(q)*(1-q/9),.030*np.cos(q)*(1-q/9)] for q in np.linspace(0,5.4,12)],.017,.012,col=PE if j%2 else P2,pt=P3,g0=.4,g1=.8,n=14,ref=c+[-s*.05,0,0],punta=.75)
    m=[en(s*.004,.222,.026),en(s*.060,.214,.044),en(s*.150,.178,.044),en(s*.240,.180,.040)];e=m[-1];c=e+[s*.050,-.006,.052]
    m+=[c+[s*np.sin(q)*r*1.0,.004*q,-np.cos(q)*r] for q,r in zip(np.linspace(.35,6.6,11),np.linspace(.052,.013,11))]
    for k_,(dz,w,cc) in enumerate(((0,.024,PE),(.013,.015,P3),(-.013,.016,P2))): gordo([p+[0,-.004*k_,dz*(1-i/len(m))] for i,p in enumerate(m)],w,.024,col=cc,n=30,ref=en(0,.2,-.2),punta=.90,pr=lambda t:.55+.65*np.sin(PI_*np.clip(t*1.25+.08,0,1))**.8*(t<.76)+.0*t)
for i,a in enumerate(range(116,250,19)): gordo([sobre(a,.60,.07),sobre(a,.32,.10),sobre(a,.18,.09),sobre(a,.12,.13)],.032,.015,col=PE if i%2 else P2,pt=P3,g0=.6,g1=.95,n=8,punta=.4)
gordo([en(-.02,.075,.010),en(0,.03,.026),en(.0,-.02,.030)],.020,.013,col=PE,pt=P3,n=6,punta=.25,ref=[0,0,.2*HC])
# ---- sombrero de heraldo: copa acampanada, ala vuelta con galon, banda, pluma y corneta
hc=np.array([0,-.004,.88*HC]);Rh=giro(-7,5);AC=[]
v,f=torno([0,0,0],[(-.012,.126),(.02,.130),(.075,.120),(.118,.124),(.132,.118),(.138,.090),(.130,.0)],24);a=np.arctan2(v[:,0],-v[:,1]);AC.append((hc+(v*[1,1.06,1])@Rh.T,f,np.where((np.floor((a+PI_)/(PI_/4))%2<1)[:,None],hx(MO),hx(M2))))
v,f=torno([0,0,0],[(-.018,.132),(-.024,.168),(-.008,.192),(.012,.190),(.004,.168),(.000,.130)],28);v[:,2]+=.020*np.abs(np.sin(np.arctan2(v[:,0],-v[:,1])))**2*np.clip((np.hypot(v[:,0],v[:,1])-.13)/.06,0,1);AC.append((hc+(v*[1,1.06,1])@Rh.T,f,MO))
ce_=lambda r,h,k=0.:np.array([hc+(np.array([np.sin(q)*r,-np.cos(q)*r*1.06,h+k*abs(np.sin(q))**2]))@Rh.T for q in np.linspace(0,2*PI_,37)])
AC.append((*tubo(ce_(.132,.018),lambda t,q:np.sqrt(1/((np.cos(q)/.005)**2+(np.sin(q)/.013)**2)),up=lambda q:(q-hc)*[1,1,0],m=8,cap=False)[:2],RO));cab(AC,'sombrero','tela')
AC=[(*tubo(ce_(.192,.003,.020),.0068,up=(0,0,1),m=6,cap=False)[:2],OR),(*tubo(ce_(.123,.124),.0055,up=(0,0,1),m=6,cap=False)[:2],OR)]+[(*elip(hc+Rh@np.array([np.sin(q)*.137,-np.cos(q)*.145,.018]),(.0085,.0085,.0085),6,9),OR) for q in np.arange(12)/12*2*PI_]
t0=hc+Rh@np.array([0,0,.128]);AC.append((*torno(t0,[(-.004,.050),(.004,.052),(.014,.034),(.022,.014)],16),OR))
L=[t0+[0,0,.015],t0+[0,0,.060],t0+[.035,0,.098],t0+[.078,0,.075],t0+[.060,.002,.040],t0+[.014,.004,.052],t0+[-.010,.004,.095],t0+[.030,.0,.140],t0+[.095,-.022,.150]];Q=spl(L,44);AC.append((*tubo(Q,.0098,up=(0,1,0),m=8)[:2],OR));d=nor(Q[-1]-Q[-3]);AC.append((*tubo([Q[-1],Q[-1]+d*.022,Q[-1]+d*.044,Q[-1]+d*.060,Q[-1]+d*.068],lambda t,q:.0105+.046*t**2.4,up=(0,0,1),m=16,cap=False)[:2],OR));AC.append((*tubo([Q[-1]+d*.066,Q[-1]+d*.040,Q[-1]+d*.010],lambda t,q:.052*(1-t)**1.6+.006,up=(0,0,1),m=14)[:2],ON));AC.append((*tubo([Q[-1]+d*.068+nor(np.cross(d,[0,0,1]))*np.cos(q)*.056+np.cross(d,nor(np.cross(d,[0,0,1])))*np.sin(q)*.056 for q in np.linspace(0,2*PI_,23)],.0048,up=d,m=6,cap=False)[:2],'#fff0a0'))
for i in range(3): p=Q[24+i*3];AC+=[(*tubo([p+[0,-.004,-.004],p+[0,-.006,.026]],.0065,m=7)[:2],ON),(*elip(p+[0,-.006,.030],(.0085,.0085,.005),6,9),BL)]
AC+=[(*tubo([Q[i]-nor(Q[i+1]-Q[i])*.004,Q[i]+nor(Q[i+1]-Q[i])*.004],.0128,m=8)[:2],ON) for i in(5,14,34)];cab(AC,'corneta','metal')
b=hc+Rh@np.array([-.138,.02,.02]);cadena('pluma','head',np.array([b,b+[-.05,.05,.075],b+[-.11,.12,.075],b+[-.150,.19,.010]])+O,r=.03,g=2,k=9,kf=.6,d=.88,c=0);LL=spl([b,b+[-.05,.05,.075],b+[-.11,.12,.075],b+[-.150,.19,.010]],20);v,f,t,a=tubo(LL,lambda t,q:(.044*np.sin(PI_*np.clip(t*.88+.10,0,1))**.7*(1+.18*np.sin(t*80))+.001)*np.sqrt(1/((np.cos(q)/.36)**2+np.sin(q)**2)),up=(1,0,.4),m=8);mete('pluma',v+O,f,np.where((np.abs(np.cos(a))>.92)[:,None],hx(BL),np.where((t>.8)[:,None],hx(AM),hx(RO))),'pelo',None,wc=reparte('pluma',v+O))
# ---- jubon a cuartos con buena barriga, acolchado y abotonado
pan=lambda Q,c:.018+(.088*np.exp(-((c['z']-.36)/.23)**2)*np.clip(-(Q[:,1]-cw0)/.10+.25,0,1)+.020*np.exp(-((c['z']-.38)/.25)**2))*(bw(c)<.4)
J=top(MO,z0=.06,manga=.10,cuello=-.004,off=pan,sim=dict(frames=14,sobra=.03,rig=14),nom='jubon',dec=.34,borde=.014,zonas=[(lambda Q,c:np.where((Q[:,0]>0)==(c['z']>.47),np.minimum(np.abs(Q[:,0]),np.abs(c['z']-.47)*.4),-np.minimum(np.abs(Q[:,0]),np.abs(c['z']-.47)*.4)),AM)])
costura(J,[frente(z,.0,.10) for z in(.94,.82,.70,.58,.46,.34,.22,.10)],.0048,OR,alto=.009,mat='metal',nom='tapeta',n=30);botonera(J,(.86,.74,.62,.50,.38,.26),(.0,),r=.0125,col=OR,alza=.010)
costura(J,[frente(.47,x,.10) for x in(-.20,-.15,-.10,-.05,0,.05,.10,.15,.20)],.0040,OR,alto=.007,mat='metal',nom='cuarto',n=24)
p=np.array([.062,0,0])+frente(.76,0,.05);p,n_,_=sobre_prenda(J,p);n_=nor(n_*[.5,1,.6]+[0,-.4,.1]);R=alinea([0,0,1],n_);cose(J,[(*torno(p+n_*.004,[(-.002,.026),(.004,.027),(.007,.020),(.008,0)],16,R),OR),(*elip(p+n_*.012,(.010,.010,.010),6,9),RO)]+[(*torno(p+n_*.003+R@np.array([np.cos(q),np.sin(q),0])*.026,[(-.001,.0085),(.005,.006),(.006,0)],8,R),OR) for q in np.arange(8)*PI_/4]+[(*placa(p+n_*.004+[s*.008,-.001,-.045],[(-.007,.022),(.007,.022),(.007,-.020),(0,-.012),(-.007,-.020)],.004),c_) for s,c_ in((1,RO),(-1,BL))],nom='medalla',mat='metal',ref=p)
# ---- mangas: globo acuchillado y manga cenida cada una de un color
for s,(c1,c2,c3) in dict(L=(MO,AM,AM),R=(AM,MO,MO)).items():
    fn=rama(s,'b');funda('b',s,.02,.80,lambda t,a:.024+.058*np.sin(PI_*np.clip(t,0,1))**.7*(1+.16*np.cos(a*7)),lambda t,a,v,c1=c1,c2=c2:np.where((np.cos(a*7)>-.15)[:,None],hx(c1),np.where((np.cos(a*7)>-.55)[:,None],hx(OR),hx(BL if 0 else c2))),n=13,m=42,nom='globo')
    funda2('b',.74,1.72,.014,c3,lados=s,nom='mang'+s,sub=1,arr=1.2,dec=.45,bajo=(OR,.008,.012))
    aro('b',.80,.022,.011,OR,lados=s,alto=.017,mat='metal');[fijo([(*elip(fn(t)+np.array([(1 if s=='L' else -1)*.0,-.052+.006*(t-1),.012]),(.0075,.006,.0075),6,8),OR)],{'lowerarm01.'+s:1},'botM','metal') for t in(1.30,1.44,1.58)]
guante(BL,1.72,off=.008);lz_=np.linspace(0,2*PI_,49)
for s in 'LR': fn=rama(s,'b');c=fn(1.72);d=nor(fn(1.8)-fn(1.6));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);v,f,_,_=tubo([c+(x*np.cos(q)+y*np.sin(q))*(.050+.006*np.sin(q*12))+d*(.010*np.cos(q*12)) for q in lz_],lambda t,q:np.sqrt(1/((np.cos(q)/.012)**2+(np.sin(q)/.017)**2)),up=d,m=6,cap=False);fijo([(v,f,BL)],{'lowerarm01.'+s:1},'punoR','tela')
# ---- gorguera de lechuguilla en dos pisos
yn=bon('neck01')[1];G_=[]
for h,r,am,k_ in((1.185,.176,.020,17),(1.245,.158,.017,15)):
    q=np.linspace(0,2*PI_,k_*8+1);o=np.stack([np.sin(q)*(r+.004*np.sin(q*k_*2)),yn-.006-np.cos(q)*(r+.004*np.sin(q*k_*2))*.98,Z(h)-.010*np.cos(q)+am*np.sin(q*k_)],1);i_=np.stack([np.sin(q)*.070,yn-.004-np.cos(q)*.070,Z(h)-.004*np.cos(q)+am*.35*np.sin(q*k_)],1);n=len(q);v=np.concatenate([i_,(i_+o)/2+[0,0,.003],o,o-[0,0,.006],(i_+o)/2-[0,0,.006]]);f=[(j*n+a,j*n+a+1,(j+1)*n+a+1,(j+1)*n+a) for j in range(4) for a in range(n-1)];c=np.tile(hx(BL),(len(v),1));c[3*n:]=hx(B2);c[:n]=hx(B2);G_.append((v,f,c));G_.append((*tubo(o-[0,0,.003],.0042,up=(0,0,1),m=5,cap=False)[:2],M3))
fijo(G_,'neck01','gorguera','tela')
# ---- banda de pregonero con borlas y cinto con el pergamino
cinto(.10,CU,off=.052,alto=.022,heb='redonda',heb_col=OR,tach=OR)
q=elipse(.05,.085)(-.85);Rp=giro(0,78,-34);fijo([(*tubo([q+Rp@np.array([0,0,-.082]),q+Rp@np.array([0,0,.082])],.026,m=12)[:2],'#f4e4bc'),(*tubo([q+Rp@np.array([0,0,-.014]),q+Rp@np.array([0,0,.014])],.0285,m=12)[:2],RO),(*torno(q+Rp@np.array([0,0,0])+[-.012,-.026,0],[(0,.014),(.005,.012),(.006,0)],10,giro(80,0,-30)),R2)]+[(*torno(q+Rp@np.array([0,0,e*.084]),[(-.010,.029),(0,.031),(.010,.020),(.022,.010),(.026,0)],12,Rp@giro(0 if e>0 else 180)),OR) for e in(1,-1)],'spine05','pergamino','plas')
# ---- faldetas en picos, gregueras acuchilladas, calzas y zapatos de cascabel
fq=lambda t,a,v:np.where((t>.90)[:,None],hx(OR),np.where((np.floor((np.degrees(a)%360)/22.5)%2<1)[:,None],hx(AM),hx(MO)));falda(.10,.20,.085,fq,off=.046,nc=16,seg=1,n='fal',filas=9,dient=.022,nt=16,forro=M2)
for s in 'LR':
    funda('p',s,.10,.98,lambda t,a:.020+.062*np.sin(PI_*np.clip((t-.06)/.98,0,1))**.75*(1+.15*np.cos(a*8)),lambda t,a,v:np.where((np.cos(a*8)>-.2)[:,None],hx(MO),np.where((np.cos(a*8)>-.6)[:,None],hx(OR),hx(AM))),n=13,m=48,nom='greg')
aro('p',.985,.018,.013,OR,alto=.019,mat='metal');pant(RO,z1=.1,t1=1.97,off=.006,sim=None,arr=.7,dec=.4,sub=0,zonas=[(lambda Q,c:np.where((c['pRw']>.3)|(Q[:,0]<0),1.,-1),'#8a3ac8')])
for s in 'LR':
    r=rama(s,'p');sg=1 if s=='L' else -1;p=r(1.02)+[sg*.082,-.02,-.006];fijo([(*elip(p,(.012,.012,.012),6,8),OR)]+[(*elip(p+[sg*.012,-.022*k_,.004],(.012,.026,.017),6,9,giro(k_*24)),RO if s=='R' else AM) for k_ in(1,-1)]+[(*tubo([p,p+[sg*.012,-.012*k_,-.040],p+[sg*.006,-.020*k_,-.066]],lambda t,q:.0085*(1+.4*t),m=5)[:2],RO if s=='R' else AM) for k_ in(1,-1)],{'lowerleg01.'+s:1},'liga','tela')
calza(MO,'#3a1a5a',punta=AM,talon=AM,vira=OR,cordon=None,cana=.022,alto=.024,ancho=1.12,ojal=OR)
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];c=np.array([q[:,0].mean()+(.012 if s=='L' else -.012),q[:,1].min()-.012,q[:,2].min()+.034]);L=[c+[0,.020,-.006],c+[0,-.030,.000],c+[0,-.066,.026],c+[0,-.066,.070],c+[0,-.036,.084]];fijo([(*tubo(spl(L,14),lambda t,q:(.036*(1-t)**.8+.009),up=(1,0,0),m=9)[:2],AM)],{'foot.'+s:1},'rizo','plas');e=c+[0,-.028,.080];fijo([(*elip(e,.0165,8,11),OR),(*tubo([e+[np.cos(q)*.0168,np.sin(q)*.0168,-.002] for q in np.linspace(0,2*PI_,15)],.0024,up=(0,0,1),m=5,cap=False)[:2],ON),(*caja(e+[0,-.012,-.010],(.0022,.006,.006)),'#2a1408')],{'foot.'+s:1},'casca','metal')
termina();caraw(**{**HOMBRE,**dict(ojo=('#4a2a10','#8a5a2a','#ffd88a'),ceja='#5a3018',cg=.026,cy=.54,rubor=.6,bs='sonrisa',eh=.074,R=.064,arrugas=1,nariz='#d8705a')})
