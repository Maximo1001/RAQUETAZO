cuerpo('syrra',g='f',mus=.45,peso=.22,pier=.75,hom=-.05,cint=.60,H=.276,piel='#6f5a94',piel2='#4a3a70',mano=.4)
cabeza(mand=.94,menton=1.05,oreja_l=.120,nariz=.88,labio=1.05,pomulo=.7)
PE,P2,P3,TI='#e6dff2','#bcaed4','#ffffff','#d02a54';NE,N2,N3,GR,G2,G3,PLT,PO,TU,T2,VI='#241d36','#372c52','#574a7a','#a02048','#6a1232','#d84a70','#dfe4f4','#9aa2be','#54e8d0','#2aa898','#7a5ac0'
# ---- melena blanca larguisima con puntas carmesi, raya al lado, trencillas y diadema de hilo
casco(lo=.80,lat=.48,nuca=.10,vol=.082,surcos=15,col=PE,ent=.02)
for a0,a1,u1,w_,c_ in((10,30,.60,.034,PE),(16,48,.50,.040,P2),(24,64,.38,.040,PE),(2,-20,.62,.036,P2),(-4,-40,.54,.042,PE),(-10,-62,.40,.040,P2)): gordo([sobre(8,.97,.09),sobre(a0,.90,.17),sobre((a0+a1)/2,.78,.20),sobre(a1,u1+.05,.195),sobre(a1+np.sign(a1)*10,u1-.06,.17)],w_,.017,col=c_,pt=P3,g0=.25,g1=.6,n=11,punta=.40)
melena2((74,92,110,128,146,164,180,196,214,232,250,268,286),(PE,P2,PE,'#d2c6e4'),(.46,.56,.64,.70,.74,.76,.78),'me',w=.044,th=.020,u0=.30,sal=.15,pt=TI,abre=.045,ond=.016,seg=5,n=17,g0=.70)
for s in(1,-1): trenza(f'tz{s}',[sobre(s*60,.60,.18),sobre(s*68,.36,.20),[s*.128,-.080,-.02],[s*.130,-.090,-.22]],.012,PE,nud=11,gc=PLT)
AC=[];L=np.array([sobre(a,.735+.045*np.cos(np.radians(a)),.200) for a in np.linspace(-120,120,27)]);AC.append((*tubo(L,.0042,up=lambda q:q*[1,1,0],m=6)[:2],PLT));L2=np.array([sobre(a,.690+.030*np.abs(np.sin(np.radians(a*3))),.205) for a in np.linspace(-66,66,25)]);AC.append((*tubo(L2,.0030,up=lambda q:q*[1,1,0],m=5)[:2],PLT))
for a in(-44,-22,22,44): p=sobre(a,.70,.210);AC+=[(*tubo([p,p+[0,-.002,-.018]],.0022,m=4)[:2],PLT),(*elip(p+[0,-.002,-.025],(.0048,.004,.0075),6,8),TU)]
p=sobre(0,.745,.215);AC+=[(*elip(p+[0,-.004,.004],(.012,.008,.013),8,12),PLT)]+[(*tubo([p+[s*.008,-.004,.004+.006*(j-1.5)],p+[s*(.028+.003*j),-.012,.018+.013*(j-1.5)],p+[s*(.044+.002*j),-.004,.004+.026*(j-1.5)]],lambda t,q:.0032*(1-t*.6),m=5)[:2],PLT) for s in(1,-1) for j in range(4)];cab(AC,'diadema','metal');cab([(*elip(p+[0,-.012,.003],(.0078,.005,.0095),8,11),TU)],'gemaD','luz')
for s in(1,-1):
    for x,z,r in((.120,.046,.013),(.135,.056,.011),(.149,.066,.0095)): cab([(*tubo([[s*x+np.sin(q)*r*.35*s,.010+np.sin(q)*r*.5,(.36*HC+z*.30-.010)+np.cos(q)*r] for q in np.linspace(0,2*PI_,15)],.0032,up=(0,1,0),m=5,cap=False)[:2],PLT)],'aros','metal')
    p=sobre(s*92,.28,.02);cab([(*tubo([p+[s*.016,0,-.010],p+[s*.018,-.002,-.060]],.0022,m=4)[:2],PLT),(*tubo([p+[s*.018,-.002,-.058],p+[s*.018,-.002,-.074],p+[s*.018,-.002,-.098]],lambda t,qq:.0085*np.sin(PI_*np.clip(t*.75+.22,0,1))+.0005,m=6)[:2],TU)],'pend','brillo')
# ---- corpino de seda negra de cuello halter con tela de arana bordada
yn=bon('neck01')[1]
cr=lambda Q,c:np.minimum(np.where(bw(c)>.30,-1,Q[:,2]-Z(.10)+.06*np.clip(1-np.abs(Q[:,0])/.08,0,1)*(Q[:,1]<cw0)),np.minimum(c_cuello(Q,-.004),np.where(Q[:,1]<cw0+.03,(.150-.075*np.clip((c['z']-.72)/.34,0,1))-np.abs(Q[:,0])+.10*np.clip(.70-c['z'],0,1),Z(.80)-Q[:,2])))
CS=prenda('corpino',cr,.013,NE,suav=12,dec=.6,sub=1,borde=.013,forro=N2,gl=.18,pliegues=arruga(.35),zonas=[(lambda Q,c:np.where(Q[:,1]<cw0+.02,.032+.02*np.clip((c['z']-.3)/.5,0,1)-np.abs(Q[:,0]),-1),GR)]);[filo(CS,l_,.0050,PLT,alto=.0078,mat='metal',nom='ribCo') for l_ in CS.lz]
for s in(1,-1): costura(CS,[frente(z,s*(.032+.02*np.clip((z-.3)/.5,0,1)),.03) for z in(.98,.85,.7,.5,.32,.12)],.0036,PLT,alto=.0055,mat='metal',nom='vivo',n=22);costura(CS,[frente(z,s*x,.03) for z,x in((.78,.128),(.62,.100),(.42,.080),(.18,.092))],.0030,N3,alto=.005,nom='pinza',n=16)
for i,z in enumerate((.24,.33,.42,.51,.60,.69,.78,.87)): w_=.032+.02*np.clip((z-.3)/.5,0,1);costura(CS,[frente(z+.022,-w_,.03),frente(z-.006,0,.03),frente(z+.022,w_,.03)],.0022,PLT,alto=.0028,mat='metal',nom='hilo',n=9)
ribete([[np.sin(a)*.066,yn-.004-np.cos(a)*.070,Z(1.165)-.010*np.cos(a)] for a in np.linspace(0,2*PI_,26,endpoint=False)],.012,GR,m=8,cier=True,nom='gargantilla',alto=.024,pat=lambda t,a,v:np.where((np.abs(np.sin(a))>.86)[:,None],hx(PLT),hx(GR)));p=np.array([0,yn-.086,Z(1.145)]);fijo([(*torno(p,[(-.004,.014),(.004,.015),(.007,.010),(.008,0)],14,giro(80)),PLT),(*elip(p+[0,-.009,0],(.0085,.006,.010),7,10),TU)],'neck01','broche','brillo')
# ---- hombrera de patas de arana en plata, manguitos con cordones y garras
fn=rama('L','b');c=fn(.04)+np.array([.008,0,.030]);R=giro(0,28);L=[(*elip(c,(.074,.082,.040),10,18,R),PO),(*elip(c+R@np.array([0,0,.016]),(.050,.058,.034),9,14,R),PLT),(*elip(c+R@np.array([0,-.004,.046]),(.016,.022,.010),8,12,R),TU)]
for i,q in enumerate((-1.25,-.55,.15,.85)):
    o=np.array([np.cos(q),np.sin(q),0]);b=c+R@(o*[.045,.055,0]+[0,0,.022]);L.append((*tubo(spl([b,b+R@(o*.060+[0,0,.070]),b+R@(o*.135+[0,0,.070]),b+R@(o*.175+[0,0,-.010]),b+R@(o*.165+[0,0,-.075])],16),lambda t,qq:.0135*(1-t)**.65+.0012,m=8)[:2],PLT if i%2 else PO));k_=b+R@(o*.135+[0,0,.070]);L.append((*elip(k_,(.0115,.0115,.0115),6,9),PO))
fijo(L,{'upperarm01.L':1},'arana','metal')
funda2('b',.86,2.0,.0065,NE,nom='manguito',suav=3,dec=.6,sub=1,arr=.5,gl=.18,alto_=(PLT,.0055,.010,'metal'),zonas=[(lambda Q,c:np.where(Q[:,1]<0,.0022-np.abs(((bz(c)*3.4)%1)-.5)*.04,-1),GR)]);garras(N2,.030);aro('b',1.70,.010,.0070,PLT,alto=.012,mat='metal');aro('b',.52,.006,.0065,PLT,alto=.011,mat='metal',lados='R');aro('b',.60,.006,.0050,TU,lados='R')
for s in 'LR':
    fn=rama(s,'b');fijo([(*elip(fn(1.70)+[(1 if s=='L' else -1)*.0,-.048,.006],(.0095,.007,.0095),7,10),TU)],{'lowerarm01.'+s:1},'gemaM','luz')
# ---- fajin con ovillos y agujas, falda cruzada carmesi abierta sobre mallas
fc=lambda t,a,v:np.where((t>.945)[:,None],hx(PLT),np.where((t>.80)[:,None],np.where((np.abs(((np.degrees(a)/11)%2)-1)<(t-.80)/.145)[:,None],hx(P3),hx(G2)),np.where((np.abs(t-.785)<.010)[:,None],hx(PLT),np.where((np.sin(a*22)>.35)[:,None],hx(G2),hx(GR)))))
falda(.08,.72,.13,fc,ang=(-150,38),off=.030,nc=10,seg=4,n='fal',filas=34,forro=N2,r=.04,nt=20,tabla=.004);falda(.08,.92,.14,lambda t,a,v:np.where((t>.92)[:,None],hx(GR),np.where((np.sin(a*22)>.35)[:,None],hx(NE),hx(N2))),ang=(70,300) if 0 else (96,264),off=.040,nc=8,seg=4,n='tras',filas=20,forro=G2,r=.04)
ribete([elipse(.10,.032)(a)+[0,0,.004*np.sin(a*5)] for a in np.linspace(0,2*PI_,38,endpoint=False)],.012,NE,cier=True,alto=.032,nom='fajin',m=9,pat=lambda t,a,v:np.where((np.sin(a*4+t*9)>.6)[:,None],hx(N3),hx(NE)));ribete([elipse(.10,.044)(a) for a in np.linspace(0,2*PI_,38,endpoint=False)],.0042,PLT,cier=True,alto=.007,nom='cordonF',mat='metal',m=6)
G_=[];MA=[]
for i,(a,r,c1,c2) in enumerate(((-.95,.030,GR,G2),(-1.40,.025,P3,P2),(1.10,.028,TU,T2))):
    q=elipse(.02,.062+r*.4)(a);G_.append((*elip(q,(r,r,r),9,13),c1));G_+=[(*tubo([q+giro(k*50,k*70,k*40)@np.array([np.cos(e)*r*1.03,np.sin(e)*r*1.03,0]) for e in np.linspace(0,2*PI_,17)],.0024,m=4,cap=False)[:2],c2) for k in range(4)];MA.append((*tubo([q+[0,0,r],elipse(.10,.048)(a)],.0024,m=4)[:2],PLT))
for j,x in enumerate((-.014,0,.014)): b=elipse(.10,.050)(.62)+[x,0,-.055];MA.append((*tubo([b,b+[x*.3,-.004,.150]],lambda t,q:.0034*(1-t)+.0008,m=5)[:2],PLT));MA.append((*elip(b+[0,0,-.003],(.0065,.0065,.0065),6,8),[TU,GR,TU][j]))
fijo(G_,'spine05','ovillos','tela');fijo(MA,'spine05','agujas','metal');p=elipse(.10,.052)(.66);fijo([(*torno(p,[(-.006,.024),(.004,.026),(.009,.018),(.010,0)],16,alinea([0,0,1],nor(p*[1,1,0]-[0,cw0,0]))),PLT),(*elip(p+nor(p*[1,1,0]-[0,cw0,0])*.013,(.011,.011,.013),8,11),TU)],'spine05','hebillaS','brillo')
# ---- capa de seda negra rematada en carmesi y blanco, con hilos de plata
capa(1.34,NE,nc=9,seg=5,vuelo=.22,ang=(104,256),filas=30,dient=.055,z1_=1.06,forro=G2,tabla=.010,nt=17,off=.046,pat=lambda t,a,v:np.where((t>.93+.03*np.sin(a*24))[:,None],hx(P3),np.where((t>.80+.05*np.sin(a*24+1))[:,None],hx(GR),np.where((np.abs(np.sin(a*12+np.floor(t*7)*1.57))<.10)[:,None],hx(N3),np.where((np.sin(a*24)>.1)[:,None],hx(NE),hx(N2))))))
fijo([(*torno([s*.105,yn-.050,Z(1.095)],[(-.006,.020),(.004,.022),(.009,.015),(.010,0)],14,giro(66,0,s*24)),PLT) for s in(1,-1)]+[(*tubo(spl([[-.105,yn-.066,Z(1.09)],[-.05,yn-.100,Z(1.05)],[0,yn-.112,Z(1.035)],[.05,yn-.100,Z(1.05)],[.105,yn-.066,Z(1.09)]],20),lambda t,q:.0032*(1+.4*np.sin(t*90)),m=5)[:2],PLT)],'spine01','cierreC','metal')
# ---- mallas con brillo y botas altas de cordones
pant(NE,z1=.13,t1=1.10,off=.006,sim=None,arr=.4,dec=.45,sub=0,gl=.16)
funda2('p',.96,1.98,.012,N2,nom='botaA',sub=1,dec=.5,arr=.7,gl=.30,mat='plas',alto_=(PLT,.0065,.012,'metal'),zonas=[(lambda Q,c:np.where(Q[:,1]<bon('lowerleg01.L')[1]+.01,.016-np.abs(np.abs(Q[:,0])-np.interp(Q[:,2],[bon('foot.L')[2],bon('lowerleg01.L')[2]],[bon('foot.L')[0],bon('lowerleg01.L')[0]])),-1),GR)])
for t_ in(1.10,1.34,1.58,1.82): aro('p',t_,.017,.0050,GR,alto=.009)
calza(NE,'#120e1c',punta=N2,talon=N2,vira=PLT,cordon=None,cana=.030,alto=.030,ancho=.94,taco=.035,afila=.9,mat='brillo')
termina();caraw(ojo=('#8a1038','#f0386a','#ffc0d0'),ceja='#cfc4e2',cg=.017,ct=.11,ca=.034,labio='#4a1e4a',labio2='#7a3a70',rubor=0,pest=1.1,parpado='#b03060',bs='torcida',eh=.080,linea='#2a1c44',pliegue='#4a3870',nariz='#4a3870',marcas=lambda k,tr,po,**q:(tr([(.155,.30),(.155,.235),(.13,.235)],.010,'#54e8d0'),tr([(.19,.31),(.19,.265)],.010,'#54e8d0'),po([(-.012,.62),(0,.66),(.012,.62),(0,.58)],'#54e8d0',.95)) if k else (tr([(-.155,.30),(-.155,.235),(-.13,.235)],.010,'#54e8d0'),tr([(-.19,.31),(-.19,.265)],.010,'#54e8d0')))

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'syrra')
