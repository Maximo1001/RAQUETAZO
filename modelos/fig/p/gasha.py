cuerpo('gasha',g='f',mus=1,peso=.36,pier=.45,hom=.38,cint=.15,H=.282,piel='#7ea84a',piel2='#4f7a36',mano=.6)
cabeza(mand=1.14,menton=1.10,nariz=.95,narizx=1.3,labio=1.05,oreja_l=.095,ceno=.55,pomulo=.8)
RO,R2,R3,CU,C2,C3,HU2,H3,BL,OR,ON,ME,M2,PI1,PI2,PI3='#d42a36','#8e1626','#ff6a4a','#6e3c2a','#46241c','#96583a','#f4e8cc','#cdb48c','#f8efe0','#e8b43a','#a8741e','#c4cce0','#7e88a8','#8a82a4','#a8a0c0','#6a6286'
# ---- sienes rapadas con surcos y cresta de lanzas: tres filas de puas macizas
casco(lo=.83,lat=.66,nuca=.42,vol=.018,surcos=22,col='#5e1a24',am=.008);rg=np.random.default_rng(3)
def pua(a,u,l,e,w,x=0,c=RO):
    r=sobre(a,u,.02)+[x,0,0];d=nor(np.array([x*3.2,-np.cos(np.radians(a))*np.cos(np.radians(e)),np.sin(np.radians(e))]));k=np.array([0,.030 if a<90 else .040,.0]);gordo([r-d*.02,r+d*l*.34,r+d*l*.70+k*.4,r+d*l+k],w,w*.62,col=c,pt=R3,g0=.50,g1=.92,n=9,punta=.10,ref=r+[-.2 if x<=0 else .2,0,0],brillo=.5)
for i,(a,u,l,e,w) in enumerate(((0,.79,.115,34,.030),(0,.86,.160,52,.034),(0,.93,.200,68,.036),(0,.99,.225,82,.037),(180,.965,.225,96-0,.037),(180,.90,.210,104-0,.036),(180,.81,.185,58,.035),(180,.70,.160,34,.034),(180,.58,.135,10,.032),(180,.46,.110,-14,.028))):
    e=180-e if e>90 else e;pua(a,u,l,e,w,0,RO);[pua(a,u-.012,l*.66,e*.9,w*.80,s*.034,R2 if i%2 else RO) for s in(1,-1)]
# trenzas con cuentas de hueso y plumas
for s in(1,-1):
    for j,(a,l) in enumerate(((104,.36),(132,.44))): e=sobre(s*a,.46,.07);trenza(f'tz{s}{j}',[sobre(s*a,.60,.05),e,e+[s*.034,.016,-l*.42],e+[s*.040,-.004,-l]],.0165,RO if j else R2,nud=11,gc=HU2)
# orejas: aros, y una melladura de combate
for s in(1,-1):
    for i,(x,z,r) in enumerate(((.128,.050,.0155),(.146,.062,.0135),(.163,.076,.0115)) if s>0 else ((.128,.050,.0155),(.152,.066,.013))): cab([(*tubo([[s*x+np.sin(q)*r*.35*s,.010+np.sin(q)*r*.5,(.36*HC+z*.35-.012)+np.cos(q)*r] for q in np.linspace(0,2*PI_,15)],.0036,up=(0,1,0),m=5,cap=False)[:2],OR)],'aros','metal')
# colmillos de abajo que asoman por encima del labio
for s in(1,-1): p=en(s*.075,.150,.004);cab([(*tubo([p+[0,.008,-.010],p+[s*.004,-.008,.008],p+[s*.007,-.007,.030]],lambda t,q:.0072*(1.02-t)**.7,up=(0,1,0),m=7)[:2],HU2),(*tubo([p+[s*.002,-.004,.002],p+[s*.003,-.006,.006]],.0078,m=7)[:2],OR)],'colmillo','brillo')
# ---- corpiño de cuero en placas cosidas, con cordones y ribete de piel
z0q=.36;CP=prenda('corpino',lambda Q,c:np.minimum(np.where(bw(c)>.30,-1,Q[:,2]-Z(z0q)-.022*np.clip(1-np.abs(Q[:,0])/.10,0,1)*-1),np.minimum(Z(1.00)-Q[:,2]+.10*np.clip((np.abs(Q[:,0])-.07)/.07,0,1)*(Q[:,1]<cw0+.06),c_cuello(Q,-.02))),.016,CU,suav=12,dec=.55,sub=1,borde=.014,forro=C2,gl=.35,mat='plas',pliegues=arruga(.35),zonas=[(lambda Q,c:np.where(Q[:,1]<cw0+.03,.046-np.abs(Q[:,0]),-1),C2)])
[filo(CP,l,.0072,C3,alto=.012,mat='plas',nom='ribCo') for l in CP.lz]
for s in(1,-1): costura(CP,[frente(z,s*(.048+.02*suave((z-.55)/.35)),.03) for z in(.93,.82,.70,.58,.46,.37)],.0050,C3,alto=.0085,mat='plas',nom='ojalera',n=22)
for i,z in enumerate((.46,.54,.62,.70,.78,.86)):
    for s in(1,-1): x=.040+.02*suave((z-.55)/.35);costura(CP,[frente(z,s*x,.03),frente(z+.035,0,.03),frente(z+.07,-s*x,.03)],.0036,HU2,alto=.0036,alza=.006,nom='cordon',n=9);botonera(CP,(z,),(s*(x+.010),),r=.0062,col=OR,alza=.003)
for z in(.52,.70): costura(CP,[[np.sin(a)*.3,cw0-np.cos(a)*.3,Z(z)-.010*np.cos(a)] for a in np.linspace(.42,2*PI_-.42,40)],.0040,C2,alto=.0065,mat='plas',nom='junta',n=50)
G_=[]
for i,x in enumerate(np.linspace(-.150,.150,13)):
    p,n_,_=sobre_prenda(CP,frente(.955,x,.03));n_=nor(n_*[1,1,.2]);l=.050-.012*(i%2)-.05*abs(x);G_+=[(*tubo([p+n_*.004+[0,0,.004],p+n_*.012+[0,0,-l*.5],p+n_*.006+[0,0,-l]],lambda t,q:.0085*(1.02-t)**.8,up=(0,1,0),m=6)[:2],HU2 if i%2 else BL),(*elip(p+n_*.006+[0,0,.004],(.0082,.0075,.0065),5,8),R2)]
cose(CP,G_,nom='colmillos',mat='plas')
# tirantes y collar de piel de lobo por capas
for s in(1,-1): ribete([frente(.97,s*.100,.022),frente(1.06,s*.112,.026),[s*.118,bon('neck01')[1]+.01,Z(1.135)],espalda(1.05,s*.105,.026),espalda(.94,s*.090,.024)],.0065,C2,alto=.019,up=(0,-1,.3),n=16,nom='tiranteG',mat='plas')
yn=bon('neck01')[1];LQ=[[np.sin(a)*(.158+.020*abs(np.sin(a))),yn+.010-np.cos(a)*(.120+.0*np.cos(a)),Z(1.075)+.040*np.abs(np.sin(a))-.030*np.cos(a)*(np.cos(a)>0)] for a in np.linspace(.62,2*PI_-.62,19)];pieles(LQ,.082,.0165,(PI1,PI2,PI3,PI2),n=30,filas=4,cier=False,ce=[0,yn,Z(1.12)],nom='lobo',s=2,cae=.62,sal=.70)
fijo([(*torno([s*.108,yn-.128,Z(1.030)],[(-.006,.026),(.004,.028),(.010,.020),(.012,0)],14,giro(74,0,s*22)),OR) for s in(1,-1)]+[(*elip([s*.108,yn-.140,Z(1.033)],(.011,.007,.011),6,9),RO) for s in(1,-1)]+[(*tubo([[-.100,yn-.140,Z(1.025)],[-.05,yn-.152,Z(.985)],[0,yn-.156,Z(.970)],[.05,yn-.152,Z(.985)],[.100,yn-.140,Z(1.025)]],lambda t,q:.0055*(1+.25*np.sin(t*90)),m=6)[:2],OR)],'spine01','fibulas','metal')
# hombrera de acero abollado a un lado, craneo de fiera al otro no: banda de garras
fn=rama('L','b');c=fn(.06)+np.array([.012,0,.030]);L_=[]
for i in range(3): L_.append((*elip(c+[.020*i,0,-.026*i],(.092-.006*i,.098-.006*i,.066-.006*i),10,16,giro(0,24+16*i)),ME if i%2==0 else M2));L_.append((*tubo([c+np.array([.020*i,0,-.026*i])+giro(0,24+16*i)@np.array([np.cos(q)*(.093-.006*i),np.sin(q)*(.099-.006*i),-.010]) for q in np.linspace(0,2*PI_,25)],.0056,up=(0,0,1),m=6,cap=False)[:2],OR))
for q in(-.7,0,.7): b=c+giro(0,24)@np.array([.030*np.cos(q)+.02,.075*np.sin(q),.052*np.cos(q)]);o=nor(b-c);L_.append((*tubo([b,b+o*.026,b+o*.052+[0,0,.010]],lambda t,qq:.0165*(1.02-t)**.9,m=8)[:2],HU2));L_.append((*tubo([b-o*.004,b+o*.006],.0185,m=9)[:2],ON))
fijo(L_,{'upperarm01.L':.75,'shoulder01.L':.25} if 0 else {'upperarm01.L':1},'hombreraG','metal')
# ---- brazos: brazalete, pinturas, vendas rojas en capas con cabo suelto y mitones con placas
aro('b',.60,.006,.0095,OR,alto=.020,mat='metal',lados='R');aro('b',.70,.005,.0070,HU2,lados='R');aro('b',.72,.006,.0085,RO,alto=.013,lados='L')
funda2('b',1.12,1.74,lambda Q,c:.009+.006*np.abs(np.sin(bz(c)*36+Q[:,1]*18)),RO,nom='vendaB',sub=1,dec=.55,suav=2,zonas=[(lambda Q,c:.0035-np.abs(((bz(c)*5.73+Q[:,1]*2.86)%1)-.5)*.05,R2)])
funda2('b',1.72,2.40,.007,C2,nom='mitonG',suav=3,dec=.6,alto_=(C3,.008,.014,'plas'));dorso(CU,(.007,.032,.028),mat='plas',fuera=.018)
# ---- calzon, faldones de cuero con remaches y taparrabos de tiras tejidas
pant('#3c3450',z1=.13,t1=.92,off=.008,sim=None,arr=.8,dec=.45,sub=0,bajo=(C3,.008,.014,'plas'))
ry=lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((np.abs(np.abs(np.degrees(a))-26)<3)[:,None],hx(OR),np.where(((t*7.5+np.abs(np.degrees(a))/40)%1<.5)[:,None],hx(RO),hx(BL))))
falda(.10,.58,.06,ry,ang=(-31,31),off=.040,nc=5,seg=3,n='del',filas=34,nt=5,dient=.016,r=.045,forro=R2)
cq=lambda t,a,v:np.where((t>.90)[:,None],hx(C3),np.where((np.abs(((np.degrees(a)%360)/22)%1-.5)>.42)[:,None],hx(C2),np.where((np.abs(t-.70)<.03)[:,None],hx(OR),hx(CU))))
falda(.10,.36,.075,cq,ang=(40,320),off=.030,nc=11,seg=2,n='tra',filas=16,nt=16,dient=.026,mat='plas',forro=C2,r=.04)
pieles([elipse(.115,.040)(a) for a in np.linspace(.62,2*PI_-.62,24)],.066,.0145,(PI1,PI2,PI3),n=34,filas=2,cier=False,ce=[0,cw0,Z(.12)],hueso='spine05',nom='lobo2',s=5,cae=.95,sal=.38)
cinto(.12,C2,off=.052,alto=.021,heb=None,tach=OR) if 0 else cinto(.12,C2,off=.052,alto=.021,heb='placa',heb_col=OR,tach=OR)
q=elipse(.10,.080)(0);fijo([(*elip(q+[0,-.004,.004],(.036,.016,.032),9,13),HU2),(*elip(q+[0,-.010,-.022],(.022,.013,.018),7,10),HU2)]+[(*elip(q+[s*.014,-.018,.006],(.0095,.006,.0095),6,8),'#2a1420') for s in(1,-1)]+[(*elip(q+[0,-.021,-.010],(.004,.004,.006),5,6),'#2a1420')]+[(*tubo([q+[s*.028,0,.020],q+[s*.050,-.004,.034],q+[s*.052,-.010,.056]],lambda t,qq:.011*(1.02-t)**.8,m=7)[:2],H3) for s in(1,-1)]+[(*tubo([q+[x,-.018,-.030],q+[x,-.016,-.046]],lambda t,qq:.0042*(1.05-t),m=5)[:2],BL) for x in(-.012,-.004,.004,.012)],'spine05','fiera','plas')
q=elipse(.06,.085)(1.30);fijo([(*tubo([q+[0,0,0],q+[.006,-.003,-.060],q+[.010,-.006,-.150]],lambda t,qq:.0185*(1-.55*t),m=9)[:2],C3),(*tubo([q+[0,0,.0],q+[-.004,0,.055]],.0095,m=8)[:2],HU2),(*elip(q+[-.005,0,.062],(.014,.014,.011),7,9),OR),(*caja(q+[0,0,.004],(.022,.012,.006)),OR)],'spine05','cuchillo','plas')
# ---- lanza corta cruzada a la espalda con su penacho
e=espalda(.80,-.02,.105);d=nor(np.array([-.46,0,.89]));L=[(*tubo([e-d*.46,e+d*.42],.0098,up=(0,-1,0),m=8)[:2],'#8a5a3a')]+[(*tubo([e+d*q,e+d*(q+.05)],.0125,up=(0,-1,0),m=8)[:2],RO) for q in(-.10,.12)]
t=e+d*.42;x=nor(np.cross(d,[0,1,0]));hoj=[(0,-.03,.016),(0,.0,.022),(0,.03,.052),(0,.07,.044),(0,.19,.0)];V_=[];
for _,h_,w_ in hoj: V_+=[t+d*h_+x*w_,t+d*h_+np.array([0,.010 if w_ else 0,0]),t+d*h_-x*w_,t+d*h_-np.array([0,.010 if w_ else 0,0])]
F_=[(4*i+j,4*i+(j+1)%4,4*(i+1)+(j+1)%4,4*(i+1)+j) for i in range(4) for j in range(4)]+[(3,2,1,0)];L.append((np.array(V_),F_,ME));L.append((*tubo([t-d*.05,t-d*.005],.0175,m=9)[:2],OR));fijo(L,'spine01','lanza','metal')
pieles([t-d*.055+(x*np.cos(q)+np.array([0,1,0])*np.sin(q))*.013 for q in np.linspace(0,2*PI_,10)[:-1]],.105,.0095,(RO,R2,R3),n=14,filas=2,ce=t-d*.055,nom='penachoL',s=9,cae=.9,sal=.42)
costura(CP,[espalda(.94,.085,.03),espalda(.80,.0,.03),espalda(.60,-.060,.03),espalda(.44,-.095,.03)],.0050,C3,alto=.012,alza=.007,mat='plas',n=22,nom='correaL')
# ---- vendas de hueso en la rodilla y botas de piel con placas y garras
funda2('p',.98,1.28,lambda Q,c:.009+.007*np.abs(np.sin(pz(c)*40+Q[:,0]*14)),BL,nom='vendaP',sub=1,dec=.55,suav=2,zonas=[(lambda Q,c:.0035-np.abs(((pz(c)*6.37+Q[:,0]*2.2)%1)-.5)*.05,'#d8c8b0')])
funda2('p',1.28,1.98,.017,CU,nom='canaG',sub=1,dec=.45,arr=.9,mat='plas',bajo=(C2,.008,.014,'plas'),zonas=[(lambda Q,c:np.where(Q[:,1]<bon('lowerleg01.L')[1]-.0,.026-np.abs(np.abs(Q[:,0])-np.interp(Q[:,2],[bon('foot.L')[2],bon('lowerleg01.L')[2]],[bon('foot.L')[0],bon('lowerleg01.L')[0]])),-1),C3)])
for s in 'LR':
    r=rama(s,'p');pieles([r(1.30)+np.array([np.sin(a)*.082,-np.cos(a)*.086,0]) for a in np.linspace(0,2*PI_,14)[:-1]],.070,.0150,(PI1,PI2,PI3),n=18,filas=3,ce=r(1.30),hueso={'lowerleg01.'+s:1},nom='loboP',s=7,cae=.85,sal=.50);[aro('p',t_,.020,.0060,C2,alto=.011,mat='plas',lados=s) for t_ in(1.56,1.76)];sg=1 if s=='L' else -1
calza(CU,'#241418',punta=C2,talon=C2,vira=C3,cordon=None,cana=.040,alto=.034,ancho=1.14,ojal=OR)
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];cx,y0,z0_=q[:,0].mean()+(.012 if s=='L' else -.012),q[:,1].min(),q[:,2].min();fijo([(*tubo([[cx+x_,y0-.012+abs(x_)*.35,z0_+.018],[cx+x_*1.05,y0-.040+abs(x_)*.35,z0_+.020],[cx+x_*1.05,y0-.056+abs(x_)*.35,z0_+.002]],lambda t,qq:.0105*(1.02-t)**.7,up=(1,0,0),m=7)[:2],HU2) for x_ in(-.026,0,.026)],{'foot.'+s:1},'garrasB','plas')
termina();caraw(ojo=('#7a4a00','#f0a81a','#fff08a'),pup=.40,ceja='#8a1a24',cg=.028,ct=.075,cy=.515,ca=.02,eh=.080,labio='#5a3a30',labio2='#7a5240',boca1='#3a1a18',colm=0,bw=.10,pest=.5,rubor=0,nariz='#3a5a20',linea='#3a5a20',pliegue='#4a6a2a',bs='torcida',marcas=lambda k,po,**q:[po([(.09,.20),(.21,.19),(.235,.30),(.20,.340),(.11,.345),(.075,.30)],'#f6efe0',.9)]+[po([(x,.475),(x+.026,.475),(x+.030+d_,l_),(x+.004+d_,l_)],'#f6efe0',.9) for x,l_,d_ in((.090,.64,-.014),(.124,.70,-.004),(.158,.69,.006),(.190,.62,.016))]+[po([(.08,.28),(.045,.35),(.026,.33),(.068,.23)],'#f6efe0',.9)] if k else [po([(-.27,u),(-.11,u-.012),(-.11,u-.036),(-.27,u-.022)],'#d8323a') for u in(.335,.285)])

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'gasha')
