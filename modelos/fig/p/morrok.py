cuerpo('morrok',g='m',edad=.7,mus=1,peso=.78,pier=-.15,hom=.85,cint=-.35,H=.305,piel='#7c9e54',piel2='#4e6e36',mano=1,baj=.05)
cabeza(mand=1.38,menton=1.28,nariz=1.85,narizx=2.0,labio=1.05,oreja_l=.105,ceno=1.0,pomulo=.8,moflete=1.05)
BL,B2,B3,CR,HA,CU,CO,C3,CT,RO,R2,OR,ON,ME,M2,M3,AZ,A2,PI1,PI2,PI3,HU2='#f4efe6','#d6cbb8','#ffffff','#efe2c4','#fffaf0','#a8622e','#6e3c1c','#c88a4a','#4a2a18','#c8382e','#8a2020','#e8b43a','#a8741e','#ccd4e4','#8a94b0','#5e6684','#4a5478','#343c5c','#6c6690','#8c86ac','#4e4870','#f6ead0'
# ---- calva con coleta de guerra, cejas de escobon y barba trenzada enharinada
ce_=sobre(180,.93,.03);cab([(*torno(ce_+[0,.0,-.004],[(-.018,.040),(-.006,.046),(.018,.040),(.022,.030)],16,giro(-24)),RO),(*torno(ce_+[0,.004,.012],[(-.005,.043),(.005,.043)],16,giro(-24)),OR)],'gomaC','metal')
b=ce_+[0,.008,.030];L=[b,b+[.01,.030,.085],b+[.02,.100,.110],b+[.03,.165,.040],b+[.03,.180,-.060],b+[.02,.170,-.150]];cadena('col','head',spl(L,6)+O,r=.035,g=6,k=8,kf=.65,d=.9,c=1|2)
for j,(q,w_,c_) in enumerate(((0,.040,BL),(1,.032,B2),(2,.032,B2),(3,.026,B3),(4,.024,BL))): o=np.array([np.cos(q*1.6)*.016,np.sin(q*1.6)*.010,0])*(j>0);gordo([p+o*(1+i*.35) for i,p in enumerate(L)],w_,w_*.62,col=c_,pt=B3,n=14,cad='col',punta=.55,ref=b+[0,-.1,0])
for s in(1,-1):
    for j in range(5): p=en(s*(.055+.040*j),.545+.012*j-.006*j*j,.012);gordo([p,p+[s*.012,-.022,.020],p+[s*(.030+.006*j),-.020+.006*j,.040-.006*j]],.017,.010,col=BL if j%2 else B2,pt=B3,n=6,punta=.15,ref=en(0,.5,-.2))
barba2((BL,B2,B3),largo=.20,ancho=.33,ini=.36,vol=1.35,bigote=.135,cae=.075,punta_=.25,w=.030,capas=4)
for s,x in((1,.055),(-1,-.055)): p0=en(x,.02,.055);trenza(f'bt{s}',[p0,p0+[s*.012,-.018,-.10],p0+[s*.020,-.006,-.22],p0+[s*.018,.0,-.30]],.024,BL,nud=9,gc=OR);cab([(*torno(p0+[s*.012,-.018,-.10],[(-.012,.028),(0,.031),(.012,.028)],12),OR)],f'anB{s}','metal')
for s in(1,-1):
    p=en(s*.105,.175,.030);cab([(*tubo([p+[0,.010,-.014],p+[s*.008,-.012,.012],p+[s*.016,-.012,.044],p+[s*.014,-.002,.072]],lambda t,q:.0135*(1.02-t)**.7,up=(0,1,0),m=9)[:2],HU2),(*tubo([p+[s*.004,-.004,.0],p+[s*.007,-.010,.012]],.0155,m=10)[:2],OR)],'colmillo','brillo')
for s,L_ in((1,((.130,.052,.018),(.152,.066,.015))),(-1,((.130,.052,.020),))):
    for x,z,r in L_: cab([(*tubo([[s*x+np.sin(q)*r*.35*s,.010+np.sin(q)*r*.5,(.36*HC+z*.35-.012)+np.cos(q)*r] for q in np.linspace(0,2*PI_,15)],.0044,up=(0,1,0),m=6,cap=False)[:2],OR)],'aros','metal')
# ---- camisola de panadero sin mangas, abierta y remangada
CM=top(CR,z0=.05,manga=.40,cuello=-.030,off=lambda Q,c:.016+(.050*np.exp(-((c['z']-.34)/.24)**2)*np.clip(-(Q[:,1]-cw0)/.10+.2,0,1))*(bw(c)<.4),pico=.10,pw_=.07,sim=dict(frames=18,sobra=.035,rig=11),nom='camisola',dec=.36,puno=(B2,.012,.020),ribc=(B2,.0075,.012),infla=((.25,.2,.014),))
# ---- mandil de cuero viejo: peto con bolsillos, remaches, manchas de harina
pa=lambda Q,c:.036+(.052*np.exp(-((c['z']-.34)/.24)**2)*np.clip(-(Q[:,1]-cw0)/.10+.2,0,1))*(bw(c)<.4);mk=lambda Q,c:np.where((Q[:,1]<cw0+.05)&(bw(c)<.35),np.minimum(np.minimum(Q[:,2]-Z(.03),Z(.90)-Q[:,2]),.105+.13*suave((.84-c['z'])/.32)-np.abs(Q[:,0])),-1)
har=lambda k,u:(lambda Q,c:(ruido3(Q,k,int(u*40))-u)*.02)
MN=prenda('mandil',mk,pa,CU,suav=16,dec=.55,sub=1,borde=.016,forro=CO,tapa=False,mat='plas',gl=.12,zonas=[(har(17,.52),CR),(har(34,.62),HA)]);[filo(MN,l_,.0066,CO,alto=.011,nom='ribM') for l_ in MN.lz]
bolsillo(MN,.0,.62,.062,.050,'#b86e36',CO,alza=.008);bolsillo(MN,-.105,.26,.058,.058,'#b86e36',CO,solapa=CO,boton_=OR);bolsillo(MN,.105,.26,.058,.058,'#b86e36',CO,solapa=CO,boton_=OR)
for x,z in((-.090,.86),(.090,.86),(-.175,.52),(.175,.52),(-.20,.30),(.20,.30)): botonera(MN,(z,),(x,),r=.012,col=OR,alza=.004)
p,n_,_=sobre_prenda(MN,frente(.71,.0,.05));n_=nor(n_*[1,1,.2]);cose(MN,[(*tubo([p+[.022,0,0]+n_*.018,p+[.024,0,.060]+n_*.020],.0058,m=6)[:2],C3),(*elip(p+[.025,0,.084]+n_*.020,(.017,.009,.026),8,11),C3),(*tubo([p+[-.018,0,0]+n_*.018,p+[-.020,0,.050]+n_*.020],.0052,m=6)[:2],ME)]+[(*tubo([p+[-.020,0,.048]+n_*.020,p+[-.020+.017*np.sin(q),0,.074]+n_*(.020+.012*np.cos(q)),p+[-.020,0,.104]+n_*.020],.0019,m=4)[:2],ME) for q in np.arange(6)*PI_/3],nom='utiles',mat='metal',ref=p)
for s in(1,-1): ribete([frente(.90,s*.092,.055),frente(1.02,s*.115,.045),[s*.130,bon('neck01')[1]-.005,Z(1.155)],espalda(1.0,s*.09,.028),espalda(.66,-s*.02,.028),espalda(.30,-s*.13,.028)],.0075,CO,alto=.024,up=lambda q:(q-[0,cw0,0])*[.2,1,0]+[0,1e-3,.35],n=28,nom='tir',mat='plas');p=frente(.92,s*.095,.068);fijo([(*caja(p,(.020,.006,.018)),OR),(*caja(p+[0,-.005,0],(.011,.005,.009)),CT)],'spine01','hebT','metal')
mf=lambda t,a,v:np.where((t>.95)[:,None],hx(CO),np.where((ruido3(v,24,4)>.68)[:,None],hx(HA),np.where((ruido3(v,20,9)>.72)[:,None],hx(CR),np.where((np.abs(np.abs(np.degrees(a))-64)<4)[:,None],hx(CO),hx(CU)))))
falda(.12,.66,.10,mf,ang=(-74,74),off=.075,nc=9,seg=3,n='man',filas=26,nt=8,r=.045,forro=CO,mat='plas')
# ---- cinturon ancho con hebilla de horno, rodillo de amasar, saquito de harina y llaves
cinto(.13,CT,off=.080,alto=.034,heb='placa',heb_col=OR,tach=OR)
q=elipse(.10,.125)(-1.05);d=nor([.35,.75,-.35]);L=[(*tubo([q-d*.135,q+d*.135],.030,m=14)[:2],C3)]+[(*tubo([q+d*s*.135,q+d*s*.150,q+d*s*.195,q+d*s*.205],lambda t,qq:.012+.004*np.sin(PI_*t),m=9)[:2],CO) for s in(1,-1)]+[(*tubo([q+d*s*.050,q+d*s*.066],.0325,m=14)[:2],CT) for s in(1,-1)];fijo(L,'spine05','rodillo','plas')
q=elipse(.06,.120)(1.10);fijo([(*elip(q+[0,0,-.050],(.046,.040,.050),10,14),CR),(*torno(q+[0,0,.0],[(-.012,.022),(.0,.018),(.016,.026),(.030,.022),(.024,.0)],12),CR),(*torno(q+[0,0,.0],[(-.005,.021),(.005,.021)],12),RO)]+[(*tubo([q+[.0,-.042,-.040],q+[.0,-.043,-.066]],.005,m=5)[:2],CU),(*tubo([q+[-.012,-.040,-.050],q+[.012,-.040,-.050]],.005,m=5)[:2],CU)],'spine05','saquito','tela')
# ---- hombrera de lobo a un lado; en el otro, banda roja de veterano y cicatriz
fn=rama('L','b');c=fn(.02)+np.array([.010,0,.030]);Lh=[c+np.array([np.sin(a)*.075+.030*np.cos(a)*0,-np.cos(a)*.090,-.010*np.sin(a)]) for a in np.linspace(0,2*PI_,15)[:-1]]
pieles(Lh,.125,.022,(PI1,PI2,PI3,PI2),n=20,filas=4,ce=c-[.0,0,.03],hueso={'upperarm01.L':1},nom='loboM',s=3,cae=.50,sal=.85);fijo([(*elip(c+[.0,0,.018],(.078,.092,.050),9,16,giro(0,20)),PI3)]+[(*elip(c+giro(0,20)@np.array([.02,-.060,.058]),(.036,.040,.034),9,12),PI2),(*elip(c+giro(0,20)@np.array([.02,-.100,.046]),(.018,.022,.017),7,10),PI1),(*elip(c+giro(0,20)@np.array([.02,-.122,.050]),(.008,.006,.007),5,7),'#1e1a2c')]+[(*tubo([c+giro(0,20)@np.array([.02+s*.022,-.050,.080]),c+giro(0,20)@np.array([.02+s*.030,-.038,.118])],lambda t,q:.014*(1.02-t)**.8,m=7)[:2],PI3) for s in(1,-1)]+[(*elip(c+giro(0,20)@np.array([.02+s*.014,-.093,.068]),(.0055,.004,.0055),5,7),'#ffd24a') for s in(1,-1)],{'upperarm01.L':1},'cabLobo','pelo')
aro('b',.62,.008,.013,RO,alto=.030,lados='R',pat=lambda t,a,v:np.where((np.abs(np.sin(a))>.86)[:,None],hx(OR),hx(RO)))
# ---- brazo derecho con muelle de amasadora y guantelete; izquierdo con munequera de cuero
funda2('b',1.08,1.80,.011,CU,lados='L',nom='munequera',suav=3,dec=.6,mat='plas',alto_=(CO,.008,.014,'plas'),bajo=(CO,.008,.014,'plas'));fn=rama('L','b');[aro('b',t_,.016,.0062,CT,alto=.013,lados='L',mat='plas') for t_ in(1.26,1.46,1.66)]
v_=[];fn=rama('R','b');ts=np.linspace(1.06,1.52,70);d=nor(fn(1.6)-fn(1.1));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);fijo([(*tubo([fn(t_)+(x*np.cos(i*.62)+y*np.sin(i*.62))*(.071-.018*(t_-1.06)) for i,t_ in enumerate(ts)],.0068,up=lambda q:d,m=6)[:2],ME)],{'lowerarm01.R':1},'muelle','metal')
GP=funda2('b',1.52,1.86,lambda Q,c:.014+.016*np.exp(-((bz(c)-1.52)/.10)**2),ME,lados='R',nom='guantelete',suav=3,dec=.6,mat='metal',gl=.5,alto_=(OR,.009,.014,'metal'),bajo=(OR,.006,.010,'metal'));dorso(ME,(.008,.038,.034),mat='metal',lados_='R',fuera=.020)
# ---- pantalon recio, piel de lobo y botas con puntera de hierro
pant(A2,z1=.14,t1=1.50,off=.018,ancho=(.8,.5,.012),sim=True,dec=.36);funda2('p',1.32,1.98,.020,CT,nom='canaM',sub=1,dec=.45,arr=.9,mat='plas')
for s in 'LR':
    r=rama(s,'p');pieles([r(1.36)+np.array([np.sin(a)*.094,-np.cos(a)*.098,0]) for a in np.linspace(0,2*PI_,14)[:-1]],.080,.018,(PI1,PI2,PI3),n=17,filas=3,ce=r(1.36),hueso={'lowerleg01.'+s:1},nom='loboP',s=7,cae=.85,sal=.50);[aro('p',t_,.024,.0072,C3,alto=.014,mat='plas',lados=s) for t_ in(1.62,1.82)]
calza(CT,'#1c1214',punta=ME,talon=M2,vira=C3,cordon=None,cana=.045,alto=.040,ancho=1.20,ojal=OR)
termina();caraw(**{**HOMBRE,**dict(ojo=('#6a3a00','#e0902a','#ffdf8a'),pup=.40,ceja='#efe9de',cg=.001,cy=.53,ca=.01,eh=.058,R=.056,ew=.080,labio='#5a3a30',boca1='#3a1a18',sinboca=0,nariz='#3a5228',linea='#3a5228',pliegue='#4a6430',arrugas=2.2,rubor=.10,bs='torcida',bw=.09,marcas=lambda k,tr,po,**q:(po([(.10,.33),(.26,.35),(.255,.31),(.10,.295)],'#c8382e',.9),tr([(.13,.66),(.17,.55),(.20,.36),(.21,.24)],.010,'#c8d8a0')) if k else po([(-.26,.35),(-.10,.33),(-.10,.295),(-.255,.31)],'#c8382e',.9))})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'morrok')
