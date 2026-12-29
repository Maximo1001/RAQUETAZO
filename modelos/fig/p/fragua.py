cuerpo('fragua',g='f',edad=.4,mus=1,peso=.58,pier=.12,hom=.55,cint=.0,H=.285,piel='#a8663e',mano=.6)
cabeza(mand=1.12,menton=1.08,moflete=1.02,nariz=1.12,narizx=1.25,labio=.95,ceno=.3,pomulo=.4)
PE,P2,P3='#c8c2cc','#a29aac','#ece8f0';MA,M2,M3,NA,N2,CU,CO,ME,MO,OR,LA='#46506e','#2c3450','#66739a','#e8662a','#b8461a','#5a3420','#3a2016','#b8c0d0','#6a7490','#e8b83a','#c08a3a'
# ---- pelo recogido con mechones sueltos y trenza gruesa
casco(lo=.80,lat=.46,nuca=.24,vol=.082,surcos=12,col=PE,peina=.5)
for a0,a1,u1,w,c in((-16,-58,.50,.032,PE),(-6,-34,.60,.024,P2),(14,54,.52,.032,PE),(6,30,.61,.022,P2),(-28,-68,.42,.022,P2),(26,66,.43,.022,P2)): gordo([sobre(a0*.4-4,.995,.09),sobre(a0*.9,.93,.15),sobre(a0,.80,.20),sobre((a0+a1)/2,(.80+u1)/2,.20),sobre(a1,u1,.13)],w,.013,col=c,pt=P3,g0=.45,g1=.75,n=9,punta=.25)
trenza('tr',[sobre(170,.54,.14),sobre(168,.36,.26),[-.05,.17,.05*HC],[-.09,.14,-.12],[-.10,.10,-.28],[-.09,.08,-.42]],.040,PE,nud=11,gc=NA);[gordo([sobre(s*82,.44,.08),sobre(s*80,.28,.13),sobre(s*76,.12,.12)],.012,.007,col=P2,n=6,punta=.2) for s in(1,-1)]
# ---- gafas de forja: correa, dos cazoletas con lente, tornillos y puente
AC=[];L=np.array([sobre(a,.80+.02*np.cos(np.radians(a)),.160) for a in np.linspace(-180,180,32,endpoint=False)]);AC.append((*tubo(np.concatenate([L,L[:1]]),lambda t,q:np.sqrt(1/((np.cos(q)/.0055)**2+(np.sin(q)/.015)**2)),up=lambda q:q*[1,1,0],m=6,cap=False)[:2],CU));AL=[]
for s in(1,-1):
    p=sobre(s*19,.815,.20);d=nor(p-np.array([0,.02,.66*HC]));Rr=alinea([0,0,1],d);AC+=[(*torno(p,[(-.026,.032),(-.018,.040),(.008,.044),(.014,.044),(.018,.038)],18,Rr),LA),(*torno(p,[(.004,.0455),(.012,.0465)],18,Rr),OR)]+[(*elip(p+Rr@np.array([np.sin(a)*.041,np.cos(a)*.041,.016]),.0042,5,6),MO) for a in np.arange(6)*PI_/3];AL+=[(*torno(p+d*.012,[(0,.036),(.004,.034),(.008,.024),(.010,0)],18,Rr),'#5ac8e8'),(*placa(p+d*.0235+Rr@np.array([-.010,.008,0]),[(-.014,-.003),(.012,-.003),(.016,.004),(-.010,.004)],.002,Rr@giro(90)),'#e8fcff')]
AC.append((*tubo([sobre(-6,.815,.215),sobre(0,.83,.225),sobre(6,.815,.215)],.0085,m=7)[:2],LA));cab(AC,'gafas','metal');cab(AL,'lentes','brillo')
# ---- camisa arremangada y mandil grueso de cuero, remachado y chamuscado
CA=top(NA,z0=.02,manga=.62,cuello=-.006,off=.012,sim=True,nom='camisa',puno=(N2,.016,.026),ribc=(N2,.008,.013),infla=(.45,.2,.006),dec=.34,oculta=[lambda Q,c:np.where((Q[:,1]<cw0)&(bw(c)<.3),np.minimum(.085-np.abs(Q[:,0]),Z(.90)-Q[:,2]),-1)])
mk=lambda Q,c:np.where((Q[:,1]<cw0+.05)&(bw(c)<.3),np.minimum(np.minimum(Q[:,2]-Z(.05),Z(.94)-Q[:,2]+.0),.085+.075*suave((.80-c['z'])/.35)-np.abs(Q[:,0])),-1)
MN=prenda('mandil',mk,.027,MA,suav=16,dec=.45,borde=.014,forro=M2,sub=0,tapa=False);[filo(MN,l,.0058,M2,alto=.0085,nom='ribM') for l in MN.lz]
for x,z in((-.070,.90),(.070,.90),(-.120,.52),(.120,.52),(-.135,.30),(.135,.30)): botonera(MN,(z,),(x,),r=.0095,col=OR,alza=.003)
bolsillo(MN,.0,.60,.050,.042,M3,CO,alza=.007);p,n_,_=sobre_prenda(MN,frente(.66,.018,.02));cose(MN,[(*tubo([p+n_*.012,p+n_*.014+[0,0,.062]],.0048,m=6)[:2],'#e8d8b0'),(*tubo([p+n_*.014+[0,0,.062],p+n_*.014+[0,0,.072]],lambda t,q:.0048*(1-t)+.0005,m=6)[:2],CO),(*tubo([p+n_*.012+[-.022,0,0],p+n_*.014+[-.024,0,.050]],.0052,m=6)[:2],MO)],nom='lapiz',ref=p)
for s in(1,-1): ribete([frente(.93,s*.072,.034),frente(1.06,s*.088,.030),[s*.094,bon('neck01')[1]+.01,Z(1.17)],espalda(1.0,s*.06,.018),espalda(.6,-s*.04,.018),espalda(.24,-s*.11,.018)],.0055,CU,alto=.017,up=(lambda q:q*[.2,1,0]+[0,1e-3,.3]),n=24,nom='tir',mat='plas');p=frente(.95,s*.076,.042);fijo([(*caja(p,(.016,.005,.014)),OR),(*caja(p+[0,-.004,0],(.009,.004,.007)),CO)],'spine01','hebT','metal')
qm=lambda t,a,v:np.where((t>.955)[:,None],hx(OR),np.where((ruido3(v,26,2)>.50)[:,None],hx(M2),np.where((np.abs(np.abs(np.degrees(a))-80)<4)[:,None],hx(M2),hx(MA))))
falda(.14,.66,.08,qm,ang=(-88,88),off=.040,nc=9,seg=4,n='man',filas=22,r=.035,forro=M2)
# ---- cinto de herramientas
cinto(.13,CU,off=.050,alto=.024,heb='caja',heb_col=OR,tach=LA)
def martillo(p,h=.12,R=None): return [(*tubo([p,p+[0,-.004,h]],.0078,m=7)[:2],'#8a5a34'),(*caja(p+[0,-.004,h+.012],(.028,.011,.013)),ME),(*caja(p+[.030,-.004,h+.012],(.006,.013,.015)),MO)]
q=elipse(.06,.075)(-.72);fijo([(*caja(q+[0,0,-.012],(.034,.018,.040),giro(0,0,-38)),M2)]+martillo(q+[-.012,-.006,.0],.095)+[(*tubo([q+[.014,.004,0],q+[.014,.002,.085]],.0068,m=6)[:2],NA),(*tubo([q+[.014,.002,.085],q+[.014,.002,.130]],lambda t,qq:.0045,m=5)[:2],ME)],'spine05','herrI','metal')
q=elipse(.06,.075)(.78);fijo([(*caja(q+[0,0,-.012],(.034,.018,.040),giro(0,0,40)),M2)]+[x for s in(1,-1) for x in((*tubo([q+[s*.016,-.004,.0],q+[s*.006,-.006,.060],q+[-s*.010,-.006,.115]],.0052,m=6)[:2],MO),)]+[(*elip(q+[0,-.008,.062],.0085,6,9),OR)],'spine05','herrD','metal')
# ---- guantes largos de cuero con vuelta y brazo tiznado
G1=funda2('b',1.12,9,lambda Q,c:.010+.020*np.exp(-((bz(c)-1.14)/.16)**2),'#d0a060',alto_=(OR,.007,.011,'metal'),nom='guanton',suav=4,dec=.6,zonas=[(lambda Q,c:np.minimum(bz(c)-1.26,1.34-bz(c))*.25,CO)]);X['pinta_piel']=lambda Q,N,c:np.where((ruido3(Q,34,3)>.66)[:,None]&(np.abs(Q[:,0])>.2)[:,None],hx('#6a4030'),c);vendas('b',.84,.98,'#e8dcc4',n=3,g_=.006,lados='R')
# ---- pantalon de faena y botas con puntera de acero
pant('#6a4a3a',z1=.12,t1=1.5,off=.014,ancho=(1.2,.35,.012),sim=True,dec=.3);funda2('p',1.24,1.98,.020,'#4a3028',alto_=(OR,.010,.016),nom='cana',arr=.8,sub=1,dec=.35);[aro('p',t,.024,.0065,CO,alto=.012,mat='plas') for t in(1.45,1.68)]
for s in 'LR':
    for t in(1.45,1.68): r=rama(s,'p')(t);fijo([(*caja(r+[(1 if s=='L' else -1)*.072,-.030,0],(.007,.012,.013),giro(0,0,(1 if s=='L' else -1)*30)),OR)],{'lowerleg01.'+s:1},'hebB','metal')
calza('#4a3028','#1c1418',punta=ME,vira=CO,talon=CO,banda=MO,cordon=OR,cana=.035,alto=.036,ancho=1.14,ojal=LA)
termina();caraw(ojo=('#4a2a10','#b8702a','#ffd88a'),ceja='#a8a2ae',cg=.022,ct=.035,eh=.072,R=.066,labio='#a04a3c',labio2='#c07058',arrugas=1.6,rubor=.30,pest=.5,bs='torcida',nariz='#6a3020',marcas=lambda k,po,**q:(po([(.17,.26),(.26,.31),(.25,.25)],'#3a2a30',.7),po([(-.10,.66),(.02,.70),(.0,.66)],'#3a2a30',.6)) if k else None)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'fragua')
