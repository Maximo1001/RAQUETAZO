cuerpo('cefiro',g='m',mus=.45,peso=.18,pier=.55,hom=.10,cint=.40,H=.284,piel='#f6dcc8',piel2='#c89a94',mano=.4)
cabeza(mand=.95,menton=1.0,nariz=.95,labio=.85,pomulo=.7)
PE,P2,ME,BL,B2,AZ,A2,A3,VI,V2,V3,OR,ON,CE,RO,PLT='#f6f7ff','#d4dcf4','#9cc6ff','#fbfaff','#d2dcf6','#4f8ede','#2c569c','#a4d0ff','#8f7ae8','#5a489c','#cfc0ff','#ecc24c','#a87e28','#8ae0e4','#e85a78','#dfe6f6'
yn=bon('neck01')[1]
# ---- pelo de nube: raya al medio, mechones con volumen, mono alto con corona de alas y cola larga que flota
casco(lo=.82,lat=.44,nuca=.14,vol=.075,surcos=18,col=P2,peina=.9)
for s in(1,-1):
    for a,u1,w_,c_ in((5,.63,.030,PE),(18,.52,.034,PE),(34,.40,.032,P2),(50,.28,.028,PE)): gordo([sobre(s*2,.95,.09),sobre(s*a*.62,.90,.17),sobre(s*(a+5),.77,.215),sobre(s*(a+14),u1+.07,.20),sobre(s*(a+16),u1-.04,.185),sobre(s*(a+10),u1-.12,.21)],w_,.018,col=c_,pt=ME,g0=.62,g1=.95,n=13,punta=.18)
    k=f'pa{s}';b=sobre(s*74,.44,.13);d=np.array([s*.96,-.28,0]);LK=[b,b+d*.024+[0,0,-.12],b+d*.012+[0,-.01,-.25],b+d*.034+[0,-.02,-.38]];cadena(k,'head',np.array(LK)+O,r=.022,g=4,k=6,kf=.6,d=.92,c=1|2|32);gordo([sobre(s*50,.86,.12),sobre(s*68,.66,.18)]+LK,.030,.016,col=PE,pt=ME,g0=.60,g1=.92,n=15,cad=k,punta=.25);gordo([sobre(s*58,.80,.12),sobre(s*76,.60,.16)]+[p+np.array([s*.014,.022,.05*i/5]) for i,p in enumerate(LK)],.022,.013,col=P2,pt=ME,g0=.55,g1=.92,n=14,cad=k,punta=.25)
for i,a in enumerate((100,122,144,166,180,194,216,238,260)): gordo([sobre(a,.14,.03),sobre(a,.34,.13),sobre(a,.62,.17),sobre(a,.85,.13),[0,.040,1.03*HC]],.036,.017,col=PE if i%2 else P2,pt=PE,n=10,punta=.96)
b0=np.array([0,.042,1.07*HC]);gordo([b0+[0,0,-.010],b0+[.034,-.018,.024],b0+[.014,-.030,.062],b0+[-.030,-.010,.060],b0+[-.030,.020,.026]],.042,.032,col=PE,n=11,punta=.8,ref=b0+[0,0,.03]);gordo([b0+[-.026,-.022,.012],b0+[.0,-.040,.040],b0+[.030,-.006,.064],b0+[.010,.026,.070]],.034,.026,col=P2,pt=PE,n=10,punta=.6,ref=b0+[0,0,.03]);cab([(*elip(b0+[0,0,.030],(.042,.042,.036),9,14),PE)],'monoC','pelo')
for i,(x_,l_,w_) in enumerate(((-.036,.62,.034),(-.012,.72,.040),(.014,.76,.040),(.038,.66,.034),(.0,.56,.030))):
    k=f'co{i}';e=b0+[x_*.4,.030,.030];LK=np.array([e,e+[x_,.095,.018],e+[x_*1.8,.150,-l_*.30],e+[x_*2.4,.170,-l_*.65],e+[x_*3.0+.03*np.sin(i*2),.195,-l_]]);cadena(k,'head',LK+O,r=.026,g=2.4,k=5,kf=.6,d=.93,c=1|32);gordo(LK,w_,.018,col=PE if i%2 else P2,pt=ME,g0=.45,g1=.92,n=18,cad=k,punta=.15)
AC=[(*torno(b0+[0,0,.0],[(-.010,.041),(-.004,.050),(.010,.050),(.016,.044)],22,cap=False),OR),(*tubo([b0+[-.105,-.004,.020],b0+[.105,.010,.034]],lambda t,q:.0044,m=7)[:2],OR),(*elip(b0+[-.108,-.004,.020],(.010,.010,.010),7,10),CE),(*elip(b0+[.108,.010,.034],(.007,.007,.007),6,9),OR)]
for s in(1,-1): AC+=[pluma1(b0+[s*.026,-.044,.004],[s*(.40+.20*j),-.15,.95-.22*j],[s*.3,-1,.1],.086-.012*j,.0135,OR,pt='#ffe9a0',curva=.08,m=7) for j in range(4)]
AC+=[(*elip(b0+[0,-.054,.004],(.013,.009,.016),8,12),CE)];cab(AC,'coronaA','metal')
for s in(1,-1):
    p=b0+[s*.044,-.018,.0];k=f'cr{s}';L=np.array([p,p+[s*.034,.010,-.070],p+[s*.040,.016,-.170],p+[s*.046,.022,-.270]]);cinta(k,'head',L+O,.0085,RO,th=.25,seg=3,g=3,k=5,c=1|32,nn=11);v,f,c=une([(*elip(L[-1],(.0095,.0095,.0095),7,10),OR),(*tubo([L[-1]+[0,0,-.006],L[-1]+[0,0,-.046]],lambda t,q:.0060+.0050*t,m=8)[:2],RO)]);mete('borlaC',v+O,f,c,'tela',None,wc=reparte(k,v+O))
    q=en(.42*s,.20,0) if 0 else sobre(s*90,.27,.02)+[s*.014,0,-.004];cab([(*elip(q,(.0065,.0065,.0065),6,9),OR),(*tubo([q,q+[0,0,-.030]],.0018,m=4)[:2],OR),(*tubo([q+[0,0,-.026],q+[0,0,-.044],q+[0,0,-.058]],lambda t,qq:.0082*np.sin(PI_*np.clip(t*.6+.1,0,1))+.0004,m=8)[:2],CE)],'pendC','brillo')
# ---- tunica cruzada: capas de cuello en cuatro tonos, brocado de nubes, mangas anchas que cuelgan
TU=top(BL,z0=.12,manga=1.10,cuello=-.030,off=.018,arr=1.1,dec=.42,sub=1,nom='tunica',sim=dict(frames=16,sobra=.045,rig=10),pico=.200,pw_=.080,ribc=(OR,.004,.008))
top(A3,z0=.60,manga=-.10,cuello=-.004,off=.005,arr=0,dec=.7,sub=0,nom='bajera',pico=.05,pw_=.05,ribc=(AZ,.006,.012))
for j,(c_,o_,r_) in enumerate(((AZ,.052,.0085),(A3,.034,.0080),(VI,.017,.0080),(BL,.0,.0075))):
    for s in((1,-1) if j%2==0 else (-1,1)): costura(TU,[frente(.36,-s*(.080-o_*.5),.03),frente(.55,-s*(.030-o_*.7),.034),frente(.72,s*(.022+o_*.75),.034),frente(.88,s*(.062+o_*.80),.03),frente(1.0,s*(.082+o_*.85),.026),[s*(.092+o_*.75),yn-.010,Z(1.10)],[s*(.080+o_*.6),yn+.050,Z(1.12)],[s*.034,yn+.078+o_*.4,Z(1.10)],[0,yn+.082+o_*.5,Z(1.10)]],r_,c_,alza=.004+.0012*(3-j),alto=.019,n=34,nom='cruce',pat=(lambda t,a,v:np.where((np.sin(a)>.80)[:,None],hx(OR),hx(AZ))) if j==0 else None)
nub=lambda r_:[(r_*(1+.22*np.cos(5*a))*np.sin(a)*1.25,r_*(1+.22*np.cos(5*a))*np.cos(a)*.75) for a in np.linspace(0,2*PI_,30,endpoint=False)]
for z,x,r_,c_,at in((.52,.125,.026,A3,False),(.60,-.135,.024,V3,False),(.74,.0,.050,A3,True),(.50,.085,.028,V3,True),(.48,-.085,.028,A3,True)): emblema(TU,z,x,nub(r_),c_,atras=at,mat='tela',canto=OR,nom='nube')
mk=lambda t,u,v:np.where((t>.90)[:,None],hx(OR),np.where((t>.70)[:,None],hx(AZ),np.where((t>.60)[:,None],hx(A3),np.where((t>.55)[:,None],hx(VI),hx(BL)))))
aro('b',1.08,.022,.0085,VI,alto=.016);mangaG(mk,t0=1.04,t1=1.74,r0=.060,r1=.064,cae=.25,forro=A3,canto=OR,k=7,g=5);funda2('b',1.20,1.98,.008,A2,nom='brazal',suav=2,sub=0,dec=.7,alto_=None);aro('b',1.95,.010,.0065,OR,alto=.012,mat='metal')
# ---- faja ancha con cordon trenzado, jade y gran lazo; faldon de cuatro panos con cenefa de olas
fz=lambda t,a,v:np.where((np.abs(np.sin(a))>.93)[:,None],hx(OR),np.where((np.sin(t*2*PI_*9)*np.cos(a)>.40)[:,None],hx(V3),hx(VI)));ribete([elipse(.30,.036)(a) for a in np.linspace(0,2*PI_,40,endpoint=False)],.0125,VI,cier=True,alto=.060,nom='faja',m=12,n=72,pat=fz,w=pw(np.zeros((73*12,3)),solo={'spine04':.6,'spine05':.4})) if 0 else [cinto(z_,c_,off=.032,alto=.0135,g=.0085) for z_,c_ in((.20,VI),(.27,A3),(.34,VI),(.41,V2))]
e_=elipse(.305,.048);fijo([(*tubo([e_(a)+np.array([np.sin(a),-np.cos(a),0])*.005*np.cos(a*22+j*PI_)+[0,0,.0075*np.sin(a*22+j*PI_)] for a in np.linspace(0,2*PI_,111)],.0058,up=(0,0,1),m=5,cap=False)[:2],[OR,BL][j]) for j in(0,1)],'spine05','cordonF','tela')
q=e_(0)+[0,-.010,0];fijo([(*tubo([q+[np.cos(z)*.023,0,np.sin(z)*.023] for z in np.linspace(0,2*PI_,23)],.0098,up=(0,1,0),m=8,cap=False)[:2],CE),(*elip(q,(.010,.007,.010),7,10),OR)],'spine05','jade','brillo')
for i,(dx,l_,c_) in enumerate(((.016,.34,RO),(-.018,.27,OR))): k=f'bo{i}';L=np.array([q+[dx*.5,-.004,-.02],q+[dx,-.034,-.02-l_*.5],q+[dx*1.4,-.058,-l_]]);cinta(k,'pelvis',L,.0062,c_,th=1.,seg=2,g=6,k=6,c=64,nn=8);v,f,c=une([(*elip(L[-1],(.0115,.0115,.0115),7,10),CE),(*tubo([L[-1]+[0,0,-.008],L[-1]+[0,-.004,-.070]],lambda t,qq:.0075+.0080*t,m=9)[:2],c_)]);mete('borlaF',v,f,c,'tela',None,wc=reparte(k,v))
q=espalda(.33,0,.058);L=[(*elip(q,(.024,.020,.030),8,12),V2)]
for s in(1,-1): L+=[(*tubo(spl([q,q+[s*.055,.030,.050],q+[s*.125,.036,.040],q+[s*.130,.034,-.020],q+[s*.060,.026,-.022],q],16),lambda t,qq:np.sqrt(1/((np.cos(qq)/(.030*(.35+.65*np.sin(PI_*t))))**2+(np.sin(qq)/.008)**2)),up=(0,1,0),m=9)[:2],VI)]
fijo(L,'spine04','lazoF','tela')
def fb(t,a,v): ol=t+.018*np.sin(a*26);r=np.where((t>.955)[:,None],hx(OR),np.where((ol>.86)[:,None],hx(A2),np.where((ol>.76)[:,None],hx(AZ),np.where((ol>.69)[:,None],hx(A3),np.where((ol>.66)[:,None],hx(VI),hx(BL))))));return r
falda(.18,.92,.13,fb,ang=(34,326),off=.030,nc=12,seg=4,n='fal',filas=44,forro=A3,r=.04,nt=22,tabla=.006)
def fd(t,a,v): b=(np.abs(np.degrees(a))>14.5)|(t>.95);r=np.where(b[:,None],hx(OR),np.where((t+.02*np.sin(a*40)>.80)[:,None],hx(V2),mix(hx(AZ),hx(VI),suave(t*1.2))));return r
falda(.18,.80,.07,fd,ang=(-18,18),off=.042,nc=4,seg=4,n='del',filas=34,nt=8,forro=V2,r=.045);A_=[]
for j,(z_,r_) in enumerate(((.20,.024),(.36,.030),(.52,.024))): q,n_=enfal('del',0,Z(.18)-z_,.004);R=alinea([0,0,1],n_);v,f=placa(np.zeros(3),nub(r_),.004);A_.append((v@np.array([[1,0,0],[0,0,1],[0,1,0]],float)@(R@giro(0,0,0)).T+q,f,[BL,A3,BL][j]))
cosef('del',A_,'nubesD','tela')
for s in(1,-1):
    def fl(t,a,v): return np.where((t>.90)[:,None],hx(OR),np.where(((t*9)%1<.16)[:,None],hx(V3),hx(VI)))
    falda(.19,.58,.13,fl,ang=(46,74) if s>0 else (286,314),off=.044,nc=3,seg=3,n=f'ban{"d" if s>0 else "i"}',filas=28,nt=4,forro=V2,r=.045)
# ---- cintas celestiales: dos bandas largas que flotan desde los hombros, con nubes de plata
for i,(s,c_,c2) in enumerate(((1,VI,V3),(-1,AZ,A3))):
    b=np.array([s*.125,.060,Z(1.02)]);cinta(f'cel{i}','spine01',[b,b+[s*.10,.110,.075],b+[s*.23,.190,.105],b+[s*.36,.240,.030],b+[s*.47,.260,-.110],b+[s*.60,.280,-.170],b+[s*.72,.300,-.120]],lambda t:.030+.018*np.sin(PI_*np.clip(t*1.1,0,1)),c_,th=.10,seg=6,g=1.0,k=4.5,d=.945,c=0,pt=OR,nn=25,m=8);o=OB[-1];tq=np.linalg.norm(o['V'][:,None]-CADS[f'cel{i}']['pts'][None],axis=2).argmin(1);o['C'][np.isin(tq,(2,4))]=hx(c2)
    p=b+[0,-.02,.012];fijo([(*elip(p,(.026,.026,.014),8,14),PLT),(*tubo([p+[np.cos(z)*.018,np.sin(z)*.018,.013] for z in np.linspace(0,2*PI_,17)],.0036,up=(0,0,1),m=5,cap=False)[:2],OR),(*elip(p+[0,0,.013],(.009,.009,.007),6,9),CE)],'spine01','brocheH','metal')
# ---- pantalon bombacho, polainas de vendas y botines bordados de puntera alzada
PT=pant(AZ,z1=.16,t1=1.48,off=.016,ancho=(.9,.6,.030),sim=dict(frames=14,sobra=.05,rig=9),nom='bombacho',dec=.44,sub=0,arr=1.1);aro('p',1.48,.020,.0095,OR,alto=.014)
funda2('p',1.46,2.0,.011,BL,nom='venda',suav=2,sub=1,dec=.6,arr=.8,zonas=[(lambda Q,c:.0026-np.abs(((Q[:,2]+.22*np.sin(np.arctan2(Q[:,0]-np.sign(Q[:,0])*.17,Q[:,1]))*.1)/.030)%1-.5)*.030,'#a8b4dc')])
for s in 'LR':
    r=rama(s,'p');fijo([(*tubo([r(t_)+np.array([np.sin(a+x0)*.058,-np.cos(a+x0)*.060,.03*(a/PI_-1)]) for a in np.linspace(0,2*PI_,23)],.0042,m=5)[:2],VI) for t_,x0 in((1.60,0),(1.76,2))],{'lowerleg01.'+s:1},'cintaP','tela')
calza(BL,'#8f7ae8',punta=AZ,talon=AZ,vira=OR,cordon=None,cana=.034,alto=.030,ancho=.98,afila=.5,puntera=.10)
for s in 'LR': q=P[cuer][(wf[s][cuer]>.5)];x0=q[:,0].mean();p=np.array([x0,q[:,1].min()-.030,q[:,2].min()+.030]);fijo([(*tubo(spl([p+[0,.030,-.010],p+[0,-.008,.004],p+[0,-.018,.030],p+[0,.0,.046],p+[0,.012,.034]],12),lambda t,qq:.0145*(1-t)**.7+.003,up=(1,0,0),m=8)[:2],OR)],{'foot.'+s:1},'puntaZ','tela')
def mk2(k,po,**q): return [po([(-.012+x,.700-abs(x)*.9),(x+.0,.712-abs(x)*.9),(.012+x,.700-abs(x)*.9),(x+.004,.640-abs(x)*.3),(x-.004,.640-abs(x)*.3)],c_,.95) for x,c_ in((0,'#4f8ede'),(.034,'#8ae0e4'),(-.034,'#8ae0e4'))]+[po([(s*.150,.302),(s*.235,.322),(s*.262,.352),(s*.205,.322)],'#8f7ae8',.75) for s in(1,-1)]
termina();caraw(**{**HOMBRE,**dict(ojo=('#3a4ac0','#7aaeff','#ecfbff'),ceja='#b4bce0',cg=.018,ct=.06,ca=.02,eh=.076,pest=.75,rubor=.26,rub='#f08aa0',bs='sonrisa',parpado='#8ab8ff',lb=.7,labio='#cc7a84',labio2='#e8a4a4',marcas=mk2)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'cefiro')
