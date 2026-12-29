cuerpo('ilmara',g='f',mus=.45,peso=.20,pier=.70,hom=-.08,cint=.60,H=.276,piel='#f4c9a4',piel2='#d89a74',mano=.4)
cabeza(mand=.92,menton=1.02,oreja_l=.125,nariz=.86,labio=.95,pomulo=.55)
PE,P2,P3='#e8a838','#c07a1e','#ffdc7a';VE,V2,V3,V4,BL,B2,OR,ON,CU,C2,C3,TU,FL='#2c7a4a','#1a5232','#58b070','#a4e070','#fbf6e6','#ddd2b4','#ecc24a','#a8781e','#7e5230','#4c2e1a','#b08050','#4ae0b0','#ffb8cc'
def hx2(c,k): return '#%02x%02x%02x'%tuple(int(round(255*q)) for q in np.clip(hx(c)*k,0,1))
# ---- melena dorada: raya en medio, dos trenzas que rodean la cabeza, coleta larga y corona de hojas
casco(lo=.80,lat=.48,nuca=.12,vol=.080,surcos=15,col=PE,ent=.02)
for a0,a1,u1,w_,c_ in((6,30,.60,.034,PE),(12,48,.50,.040,P2),(20,64,.38,.040,PE),(-6,-30,.60,.034,P2),(-12,-48,.50,.040,PE),(-20,-64,.38,.040,P2)): gordo([sobre(0,.97,.09),sobre(a0,.90,.17),sobre((a0+a1)/2,.78,.20),sobre(a1,u1+.05,.195),sobre(a1+np.sign(a1)*10,u1-.06,.17)],w_,.017,col=c_,pt=P3,g0=.25,g1=.6,n=11,punta=.40)
for s in(1,-1):
    trenza(f'cor{s}',[sobre(s*60,.66,.18),sobre(s*92,.72,.19),sobre(s*130,.76,.20),sobre(s*168,.74,.19)],.019,PE,nud=11,goma=False)
    e=sobre(s*68,.50,.18);cadena(f'mch{s}','head',np.array([e,e+[s*.028,-.012,-.14],e+[s*.024,-.016,-.29],e+[s*.040,-.018,-.40]])+O,r=.022,g=5,k=7,d=.9,c=1|2|32);[gordo([sobre(s*62,.72,.15),e+[0,0,.0],e+[s*(.026+.012*j),-.012+.012*j,-.13],e+[s*(.022+.010*j),-.016+.012*j,-.28],e+[s*(.044+.010*j),-.018,-l_]],w_,.013,col=c_,pt=P3,g0=.6,n=13,cad=f'mch{s}',punta=.5) for j,(l_,w_,c_) in enumerate(((.40,.026,PE),(.33,.022,P2)))]
b=sobre(180,.66,.24);cab([(*torno(b,[(-.018,.034),(-.004,.040),(.018,.034)],16,giro(-70)),OR),(*torno(b,[(-.006,.0415),(.006,.0415)],16,giro(-70)),TU)],'pasadorC','metal')
rg=np.random.default_rng(3)
for i,(dx,l_,w_,c_) in enumerate(((-.05,.62,.044,PE),(-.025,.70,.046,P2),(0,.76,.050,PE),(.025,.70,.046,'#d8942c'),(.05,.62,.044,PE),(-.012,.66,.040,P3),(.014,.60,.038,P2))): L=[b+[0,.01,0],b+[dx*.8,.070,.018],b+[dx*1.5,.110,-.08],b+[dx*2.0,.105,-l_*.45],b+[dx*1.7,.075,-l_*.75],b+[dx*2.2,.085,-l_]];k=f'col{i}';cadena(k,'head',spl(L,6)+O,r=.028,g=5,k=6,kf=.7,d=.9,c=1|2|32);gordo(L,w_,.022,col=c_,pt=P3,g0=.65,g1=.95,n=16,cad=k,punta=.55,ref=b+[0,-.1,-.2])
for i,a in enumerate((122,146,170,190,214,238)): gordo([sobre(a,.20,.05),sobre(a,.42,.11),sobre(a,.58,.13),b+[0,-.01,-.004]],.040,.017,col=PE if i%2 else P2,pt=P3,g0=.4,g1=.9,n=8,punta=.97)
G_=[];FL_=[]
for i,a in enumerate(np.linspace(-150,150,31)):
    p=sobre(a,.775+.045*np.cos(np.radians(a)),.235);o=nor(p-np.array([0,.02,.70*HC]));t_=nor(np.cross([0,0,1],o))*np.sign(a+.01);G_.append(hoja1(p,t_*.75+[0,0,.75 if i%2 else .25]+o*.35,o,.052+.016*(i%3==0),.0145,[VE,V3,V4,V2][i%4],nerv=OR if i%3==0 else V4))
    if i%5==2: FL_+=[(*elip(p+o*.016+giro(0,q*72)@np.array([0,0,.0095]),(.0085,.006,.0085),5,8),FL) for q in range(5)]+[(*elip(p+o*.022,(.0052,.0052,.0052),6,8),OR)]
v,f,c=cierra2(G_);cab([(v,f,c)],'coronaH','plas');cab(FL_,'floresC','plas');cab([(*tubo(np.array([sobre(a,.765+.045*np.cos(np.radians(a)),.215) for a in np.linspace(-160,160,33)]),.0052,up=lambda q:q*[1,1,0],m=6)[:2],ON)],'ramaC','plas')
p=sobre(0,.765,.245);cab([(*tubo([p+[s*.004,0,.004],p+[s*.020,-.002,.012],p+[s*.026,.0,-.008],p+[s*.010,-.003,-.018],p+[0,-.004,-.026]],.0030,m=5)[:2],OR) for s in(1,-1)]+[(*elip(p+[0,-.004,-.006],(.0085,.006,.011),8,11),TU)],'joyaF','brillo')
for s in(1,-1):
    for x,z,r in((.128,.048,.012),(.146,.060,.0105)): cab([(*tubo([[s*x+np.sin(q)*r*.35*s,.010+np.sin(q)*r*.5,(.36*HC+z*.30-.010)+np.cos(q)*r] for q in np.linspace(0,2*PI_,15)],.0032,up=(0,1,0),m=5,cap=False)[:2],OR)],'aros','metal')
    p=sobre(s*92,.28,.02)+[s*.016,0,-.012];v,f,c=cierra2([hoja1(p,[s*.2,0,-1],[0,-1,0],.045,.012,V3,nerv=OR)]);cab([(v,f,c),(*elip(p,(.0055,)*3,6,8),OR)],'pend','metal')
# ---- blusa de lino con mangas de farol y cordon, corpino de brocado de hojas
yn=bon('neck01')[1]
cr=lambda Q,c:np.where(bw(c)>.30,-1,np.minimum(Q[:,2]-Z(.06)+.055*np.clip(1-np.abs(Q[:,0])/.09,0,1)*(Q[:,1]<cw0),Z(.64)+.06*np.clip((np.abs(Q[:,0])-.02)/.10,0,1)+.09*np.clip((Q[:,1]-cw0)/.1,0,1)-Q[:,2]))
BU=top(BL,z0=.10,manga=.24,cuello=-.030,off=.012,pico=.045,pw_=.07,nom='blusa',sub=1,dec=.42,arr=.8,oculta=[cr],ribc=(OR,.0045,.007))
for s in 'LR':
    funda('b',s,.02,.96,lambda t,a:.014+.058*np.sin(PI_*np.clip(t*.96+.04,0,1))**.65*(1+.09*np.cos(a*10)),lambda t,a,v:np.where((np.cos(a*10)>-.5)[:,None],hx(BL),hx(B2)),n=14,m=40,nom='farol')
aro('b',.96,.016,.013,VE,alto=.022)
hoj_=lambda Q,c:(lambda u,w_:.010-np.hypot(u*1.7,w_))(*(lambda x,z:((((x+z*.5)/.040)%1-.5)*.040,(((z-x*.5)/.052)%1-.5)*.052))(Q[:,0],Q[:,2]))
CR=prenda('corpino',cr,.019,VE,suav=10,dec=.6,sub=1,borde=.013,forro=V2,gl=.12,pliegues=arruga(.25),zonas=[(hoj_,V3),(lambda Q,c:np.where(Q[:,1]<cw0+.02,.026-np.abs(Q[:,0]),-1),V2)]);[filo(CR,l_,.0055,OR,alto=.0090,mat='metal',nom='ribCo') for l_ in CR.lz]
for s in(1,-1): costura(CR,[frente(z,s*np.interp(z,[.1,.3,.6],[.034,.028,.040]),.03) for z in(.62,.48,.36,.24,.10)],.0042,OR,alto=.0062,mat='metal',nom='vivo',n=18)
for i,z in enumerate((.18,.26,.34,.42,.50)):
    for s in(1,-1): costura(CR,[frente(z,s*.030,.03),frente(z+.028,0,.03),frente(z+.056,-s*.032,.03)],.0030,BL,alto=.0032,alza=.005,nom='cordon',n=9)
G_=[]
for s in(1,-1):
    for j,(x,z,a,l_) in enumerate(((.030,.70,35,.085),(.062,.72,62,.080),(.090,.73,92,.070),(.018,.68,8,.075))): p,n_,_=sobre_prenda(CR if z<.66 else BU,frente(z,s*x,.03));G_.append(hoja1(p+n_*.010,[s*np.sin(np.radians(a)),-.25,-np.cos(np.radians(a))],nor(n_*[1,1,.2]),l_,.022,[VE,V3,V4,V2][j],nerv=V4 if j!=2 else OR,curva=.10))
v,f,c=cierra2(G_);fijo([(v,f,c)],'spine02','hojasP','plas');p=frente(.70,0,.040);fijo([(*torno(p,[(-.006,.022),(.004,.024),(.009,.017),(.010,0)],16,giro(84)),OR),(*elip(p+[0,-.012,0],(.012,.008,.014),8,11),TU)],'spine02','broche','brillo')
# ---- capa corta de hojas sobre los hombros, brazales de cuero con enredadera
G_=[]
for f_,(r0_,z_,l_,n_,b_) in enumerate(((.135,.985,.115,24,-1.1),(.118,1.045,.105,22,-.75),(.100,1.100,.090,20,-.40))):
    for i in range(n_): a_=1.42+(2*PI_-2.84)*(i+.5*(f_%2))/(n_-1);o=np.array([np.sin(a_),-np.cos(a_)*.80,0]);b_p=np.array([o[0]*(r0_+.050*abs(o[0])),yn+.012+o[1]*r0_*.98,Z(z_)+.026*abs(o[0])]);G_.append(hoja1(b_p,o+[0,0,b_],[o[0]*.5,o[1]*.5,1.],l_*(1+.10*np.sin(i*1.7)),.024,[VE,V2,V3,VE,V4][(i*2+f_)%5],nerv=V4 if (i+f_)%3 else OR,curva=.16))
v,f,c=cierra2(G_);fijo([(v,f,c)],'spine01','esclavina','plas')
funda2('b',1.12,1.80,.009,CU,nom='brazal',suav=3,dec=.55,sub=1,mat='plas',alto_=(OR,.006,.010,'metal'),bajo=(OR,.006,.010,'metal'))
for s in 'LR':
    fn=rama(s,'b');sg=1 if s=='L' else -1;ts=np.linspace(1.14,1.78,40);d=nor(fn(1.7)-fn(1.2));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);LV=[fn(t_)+(x*np.cos(i*.42)+y*np.sin(i*.42))*(.056-.014*(t_-1.14)) for i,t_ in enumerate(ts)];G_=[hoja1(LV[i],nor(LV[min(39,i+2)]-LV[i])+d*.4,nor(LV[i]-fn(ts[i])),.036,.0095,V3 if i%2 else V4,nerv=OR,curva=.2) for i in range(2,38,4)];v,f,c=cierra2(G_);fijo([(*tubo(np.array(LV),.0040,up=d,m=5)[:2],V2),(v,f,c)],{'lowerarm01.'+s:1},'enredadera','plas')
# ---- sobrefalda abierta de brocado con cenefa de hojas, panel blanco bordado y cinturon de rama
def fv(t,a,v):
    d=np.degrees(a)%360;c=np.tile(hx(VE),(len(t),1));c[np.sin(a*22)>.35]=hx(V2);x=np.abs((d/12)%1-.5)*2;c[(t>.80)&(t<.92)]=hx(V2);c[(t>.80)&(t<.92)&(x<1-np.abs(t-.86)/.055)]=hx(V4);c[(np.abs(t-.795)<.010)|(t>.965)]=hx(OR);c[(t>.92)&(t<.965)]=hx(V3);return c
def fb(t,a,v):
    d=np.degrees(a);c=np.tile(hx(BL),(len(t),1));c[np.abs(np.abs(d)-24)<2.4]=hx(OR);c[t>.94]=hx(OR);k=((t*6)%1)-.5;c[(np.abs(d)<11*(1-np.abs(k)*2))&(t>.18)&(t<.90)&(np.abs(d)>1.5)]=hx(V3);c[(np.abs(d)<1.2)&(t>.12)&(t<.92)]=hx(VE);return c
falda(.08,.92,.10,fb,ang=(-30,30),off=.028,nc=5,seg=4,n='del',filas=46,nt=9,forro=B2,r=.045)
falda(.09,.86,.17,fv,ang=(27,333),off=.036,nc=12,seg=4,n='fal',filas=36,forro=V3,r=.04,nt=22,tabla=.007)
G_=[];L=[(*tubo([elipse(.095,.050)(a)+[0,0,.007*np.sin(a*4+q)] for a in np.linspace(0,2*PI_,45)],.0075,up=(0,0,1),m=6,cap=False)[:2],c_) for q,c_ in((0,CU),(2.1,C3),(4.2,C2))]
for i in range(16): a=i/16*2*PI_;p=elipse(.095,.056)(a);o=nor(p*[1,1,0]-[0,cw0,0]);t_=np.array([-o[1],o[0],0]);G_.append(hoja1(p,t_*(1 if i%2 else -1)+[0,0,-.5]+o*.25,o,.050,.014,[VE,V3,V4][i%3],nerv=OR if i%4==0 else V4))
v,f,c=cierra2(G_);fijo(L+[(v,f,c)],'spine05','cintoR','plas')
q=elipse(.05,.085)(1.15);fijo([(*elip(q+[0,0,-.040],(.034,.030,.040),9,13),C3),(*torno(q+[0,0,.0],[(-.010,.017),(.0,.014),(.014,.021),(.018,.0)],12),C3),(*torno(q,[(-.004,.0165),(.004,.0165)],12),V3)],'spine05','bolsaS','plas')
q=elipse(.05,.080)(-1.2);fijo([(*torno(q,[(-.070,.0),(-.064,.012),(-.020,.020),(.004,.019),(.010,.012),(.030,.010),(.034,.0)],14),'#c8f0e0'),(*torno(q,[(.022,.012),(.040,.011)],10),C2),(*torno(q,[(-.012,.0205),(-.002,.0205)],14),OR)],'spine05','frasco','brillo')
# ---- arco al hombro y carcaj con flechas de pluma
e=espalda(.72,-.03,.110);d=nor(np.array([-.34,.06,.94]));L=[(*tubo([e-d*.24,e+d*.20],.044,m=14)[:2],CU),(*torno(e+d*.20,[(-.012,.046),(.010,.049),(.014,.040)],16,alinea([0,0,1],d)),OR),(*torno(e-d*.24,[(-.014,.0),(-.010,.034),(.010,.047)],16,alinea([0,0,1],d)),OR),(*torno(e,[(-.012,.0455),(.012,.0455)],16,alinea([0,0,1],d)),V3)];G_=[]
for i,(x,y) in enumerate(((-.018,-.012),(.016,-.016),(.0,.012),(-.022,.014),(.022,.012))): p=e+d*.18+np.array([x,y,0]);L.append((*tubo([p,p+d*(.16+.02*(i%2))],.0040,m=5)[:2],C3));G_+=[pluma1(p+d*(.085+.02*(i%2)),d+o_*.25,np.cross(d,o_),.075,.014,[BL,V4,FL,BL,V3][i],pt=OR,curva=.0) for o_ in(np.array([1,0,0.]),np.array([-.5,.86,0]),np.array([-.5,-.86,0]))]
v,f,c=cierra2(G_);fijo(L+[(v,f,c)],'spine01','carcaj','plas')
p0,p1=espalda(1.10,.215,.130)+[0,0,.12],espalda(.10,.130,.150);m_=(p0+p1)/2;x=np.array([0,1,0]);LB=spl([p0+[0,.030,.03],p0+[0,.0,0],(p0*2+m_)/3+[.050,.052,0],m_+[.030,.012,0],(p1*2+m_)/3+[.050,.052,0],p1,p1+[0,.030,-.03]],34);fijo([(*tubo(LB,lambda t,q:.0135*(.55+.45*np.sin(PI_*t)),m=8)[:2],CU),(*tubo([LB[15],LB[18]],.0165,m=9)[:2],V3),(*tubo([LB[1],LB[-2]],.0018,m=4)[:2],BL)]+[(*tubo([LB[i],LB[i+1]],.0125,m=8)[:2],OR) for i in(4,28)],'spine01','arco','plas') if 0 else None
correa((CR,BU),[[.095,yn-.01,Z(1.10)],frente(.95,.095,.035),frente(.78,.050,.035),frente(.58,-.030,.035),frente(.36,-.105,.035),elipse(.24,.035)(-1.35),espalda(.44,-.11,.035),espalda(.72,-.01,.035),espalda(.98,.080,.030)],.0045,C2,alto=.012,alza=.009,nom='correaC')
# ---- mallas y botas de cuero flexible con vuelta y hojas
pant(B2,z1=.1,t1=1.2,off=.006,sim=None,arr=.5,dec=.4,sub=0)
funda2('p',1.10,1.98,.014,CU,nom='botaA',sub=1,dec=.5,arr=1.0,mat='plas',alto_=(OR,.006,.010,'metal'));funda2('p',1.08,1.26,.026,C3,nom='vueltaB',sub=0,dec=.5,mat='plas',suav=4,bajo=(OR,.0050,.008,'metal'))
for t_ in(1.46,1.70): aro('p',t_,.018,.0055,C2,alto=.010,mat='plas')
calza(CU,C2,punta=C3,talon=C2,vira=OR,cordon=None,cana=.030,alto=.026,ancho=.98,ojal=OR,afila=.3)
termina();caraw(ojo=('#0f5a48','#2ac098','#c8ffe8'),ceja='#a8701e',cg=.018,ct=.08,ca=.030,labio='#c0605c',labio2='#dc8a7c',rubor=.36,pest=1.0,parpado='#6ab080',bs='sonrisa',eh=.083,pecas=2,marcas=lambda k,po,**q:(po([(.13,.30),(.21,.335),(.25,.31),(.17,.28)],'#58b070',.75)) if k else po([(-.13,.30),(-.21,.335),(-.25,.31),(-.17,.28)],'#58b070',.75))

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'ilmara')
