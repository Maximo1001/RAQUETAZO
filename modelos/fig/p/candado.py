cuerpo('candado',g='m',mus=1,peso=.52,pier=.05,hom=.95,cint=.25,H=.292,piel='#dc9a66',piel2='#a86a40',mano=.9,baj=.06)
cabeza(mand=1.34,menton=1.25,nariz=.9,narizx=1.2,labio=1.0,ceno=.7,pomulo=.5)
MO,M2,M3,AM,A2,A3,OR,ON,ME,M4,NE,RO,BL='#5a2ab4','#3a1880','#8a5ae8','#ffd02e','#d8981a','#fff09a','#f0b83c','#a8741c','#d4dae8','#8890a8','#1c162c','#d8323e','#fff8ea'
# ---- mascara de lucha: casco cerrado con costuras, ribetes en relieve, cresta y ojo de cerradura
Ce=lambda a,u,o=.012:sobre(a,u,o)
A_=np.linspace(-180,180,61)[:-1];U2=np.linspace(-.02,1.,22);V_=np.array([sobre(a,u,.016) for u in U2 for a in A_]);n_=len(A_);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(len(U2)-1) for j in range(n_)]+[tuple((len(U2)-1)*n_+j for j in range(n_))];T0=tri_(F_);N0=normales(V_,F_)
aa=lambda v:np.degrees(np.arctan2(v[:,0],-(v[:,1]-.018)));CM_=[np.tile(hx(MO),(len(V_),1)),N0]
ex,eu=.165,.415;p_e=[en(s*ex,eu,.0) for s in(1,-1)];p_b=en(0,.175,0)
ojo_=lambda v:np.max([1-np.sqrt(((v[:,0]-p[0])*np.cos(.18*s)-(v[:,2]-p[2])*np.sin(.18*s))**2/.050**2+((v[:,2]-p[2])*np.cos(.18*s)+(v[:,0]-p[0])*np.sin(.18*s))**2/.036**2) for s,p in zip((1,-1),p_e)],0)*.036
boc=lambda v:(1-np.sqrt((v[:,0]/.066)**2+((v[:,2]-p_b[2])/.036)**2))*.036;fr=lambda v:np.where(v[:,1]<-.02,1,-1)
hue=lambda v:np.where(v[:,1]<-.02,np.maximum(ojo_(v),boc(v)),-1.)
V2,T2_,A2_,lad_=corta_(V_,T0,CM_,-hue(V_));T2_=np.asarray(T2_)[np.asarray(lad_).astype(bool)];C2_=A2_[0];N2_=A2_[1]
V2,T2_,C2_,_=zonas_(V2,T2_,MO,[(lambda v:np.where(v[:,1]<0,.013+np.maximum(ojo_(v),boc(v)),-1),AM),(lambda v:np.where((v[:,2]<.30*HC)&(v[:,1]<.02),.012-np.abs(np.abs(v[:,0])-.075-.10*(v[:,2]-p_b[2])),-1),M2),(lambda v:np.where(v[:,1]>.02,.016-np.abs(v[:,0]),-1),AM)])
N2_=normales(V2,[tuple(t) for t in T2_]);nn=len(V2);cab([(np.concatenate([V2,V2-N2_*.010]),[tuple(t) for t in T2_]+[tuple(i+nn for i in t[::-1]) for t in T2_],np.concatenate([C2_,np.tile(hx(M2),(nn,1))]))],'mascara','tela')
AC=[]
for s,p in zip((1,-1),p_e): AC.append((*tubo([sobre(*(lambda q:(np.degrees(np.arctan2(q[0],-(q[1]-.018))),q[2]/HC))(p+np.array([.050*np.cos(t)*np.cos(.18*s)+.036*np.sin(t)*np.sin(.18*s),0,.036*np.sin(t)*np.cos(.18*s)-.050*np.cos(t)*np.sin(.18*s)])),.018) for t in np.linspace(0,2*PI_,29)],.0068,up=(0,-1,0),m=7,cap=False)[:2],AM))
AC.append((*tubo([sobre(np.degrees(np.arctan2(.066*np.cos(t),.30*.5)),(p_b[2]+.036*np.sin(t))/HC,.018) for t in np.linspace(0,2*PI_,29)],.0072,up=(0,-1,0),m=7,cap=False)[:2],AM))
for s in(1,-1):
    for j,(a0,u0,a1,u1,r) in enumerate(((34,.50,52,.72,.0125),(46,.44,72,.60,.0115),(56,.36,86,.44,.0100),(22,.54,30,.82,.0125))): L=[sobre(s*(a0+(a1-a0)*t),u0+(u1-u0)*t+.03*np.sin(t*PI_),.016+.012*t) for t in np.linspace(0,1,8)]+[sobre(s*(a1+6),u1+.05,.060)];AC.append((*tubo(L,lambda t,q,r=r:r*(1-t)**.6+.0008,up=lambda q:q-np.array([0,.02,.5*HC]),m=7)[:2],AM if j%2==0 else A3))
cab(AC,'llamas','plas')
for i,(u,h) in enumerate(((.80,.030),(.88,.046),(.955,.060))): r=sobre(0,u,.016);cab([(*tubo([r+[0,.012,0],r+[0,-.006,h*.6],r+[0,.012,h]],lambda t,q:np.sqrt(1/((np.cos(q)/(.010*(1.02-t)))**2+(np.sin(q)/(.030*(1.02-t)**.6))**2)),up=(1,0,0),m=8)[:2],AM)],'cresta','plas')
for i,(a,u,h) in enumerate(((180,.96,.062),(180,.88,.054),(180,.78,.046),(180,.67,.036))): r=sobre(a,u,.016);o=nor(r-np.array([0,.02,.5*HC]));cab([(*tubo([r,r+o*h*.6+[0,.006,.006],r+o*h+[0,.016,.004]],lambda t,q:np.sqrt(1/((np.cos(q)/(.010*(1.02-t)))**2+(np.sin(q)/(.030*(1.02-t)**.6))**2)),up=(1,0,0),m=8)[:2],AM)],'cresta2','plas')
p=sobre(0,.635,.020);cab([(*placa(p,[(-.026,-.030),(.026,-.030),(.030,.012),(.018,.034),(-.018,.034),(-.030,.012)],.012),OR),(*tubo([p+[np.sin(t)*.018,-.001,.030+np.cos(t)*.020] for t in np.linspace(-1.55,1.55,13)],.0052,up=(0,-1,0),m=7)[:2],ME),(*elip(p+[0,-.007,.004],(.0085,.003,.0085),7,10),NE),(*placa(p+[0,-.0075,-.012],[(-.0035,.012),(.0035,.012),(.0070,-.012),(-.0070,-.012)],.003),NE)],'candadoF','metal')
cab([(*tubo([sobre(180,u,.024)+[s*.012*(-1)**i,0,0] for i,u in enumerate(np.linspace(.10,.60,11))],.0030,m=5)[:2],BL) for s in(1,-1)]+[(*elip(sobre(180,u,.022)+[s*.013,0,0],(.0045,)*3,5,7),OR) for u in np.linspace(.10,.60,11) for s in(1,-1)],'agujeta','tela')
torsoM('#dc9a66','#a8623c',k=1.15)# ---- torso al aire: pectorales y abdominales marcados por la luz, tatuaje de llave, cadena con candado
yn=bon('neck01')[1];Vc,Tc,Nc,wc_=cuerpo_t(1);kt=cKDTree(Vc)
def psup(p,al=0): _,i=kt.query(np.asarray(p,float));return Vc[i]+Nc[i]*al
G_=[];LK=[[-.150,yn+.0,Z(1.10)],[-.120,-.2,Z(.96)],[-.065,-.2,Z(.82)],[0,-.2,Z(.75)],[.065,-.2,Z(.82)],[.120,-.2,Z(.96)],[.150,yn+.0,Z(1.10)]];Q=spl(LK,40);Q=np.array([psup(q,.026) for q in Q]);Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4;Q=spl(Q,30)
for i in range(29):
    c=(Q[i]+Q[i+1])/2;d=nor(Q[i+1]-Q[i]);n0=np.array([0,-1,.15]);n0=nor(n0-d*(n0@d));b=np.cross(d,n0);e1=b if i%2 else n0;l_=np.linalg.norm(Q[i+1]-Q[i])*.86;G_.append((*tubo([c+d*np.cos(t)*l_+e1*np.sin(t)*.0095 for t in np.linspace(0,2*PI_,15)],.0044,up=np.cross(d,e1),m=6,cap=False)[:2],ME if i%2 else M4))
fijo(G_,'spine01','cadena','metal');p=psup([0,-.3,Z(.70)],.034);fijo([(*caja(p,(.034,.014,.028),None,.28),OR),(*caja(p+[0,-.012,0],(.027,.005,.021),None,.25),A2),(*tubo([p+[np.sin(t)*.020,0,.026+np.cos(t)*.030] for t in np.linspace(-1.6,1.6,15)],.0068,up=(0,-1,0),m=8)[:2],ME),(*elip(p+[0,-.0175,.005],(.0068,.002,.0068),6,9),NE),(*placa(p+[0,-.018,-.008],[(-.0028,.010),(.0028,.010),(.0052,-.009),(-.0052,-.009)],.002),NE)],'spine01','candadoC','metal')
aro('b',.60,.006,.016,AM,alto=.028);aro('b',.60,.018,.006,MO,alto=.011)
# ---- hombreras doradas de cuello alto y capa morada con llamas de forro amarillo
cuelloV([(.118,-.018),(.150,.030),(.205,.085),(.262,.120)],MO,AM,canto=OR,ab=2.05,ond=.050)
for s in(1,-1): L=spl([[s*.060,yn-.060,Z(1.115)],[s*.130,yn-.030,Z(1.125)],[s*.215,yn+.010,Z(1.05)],[s*.255,yn+.030,Z(.98)]],9);fijo([(*tubo(L,lambda t,q:.024+.006*np.sin(PI_*t),m=11)[:2],OR),(*elip(L[-1],(.032,.032,.032),9,13),OR),(*elip(L[-1]+[s*.024,-.010,0],(.015,.015,.015),7,10),RO)]+[(*tubo([L[i],L[i+1]*.3+L[i]*.7],.0315,m=12)[:2],A2) for i in(2,4,6)],'spine01','hombro','metal')
capa(1.30,MO,nc=10,seg=5,vuelo=.34,ang=(94,266),filas=28,dient=.06,z1_=1.06,forro=AM,tabla=.012,nt=18,off=.052,pat=lambda t,a,v:np.where((t>.88+.05*np.sin(a*26))[:,None],hx(A3),np.where((t>.76+.06*np.sin(a*26+.8))[:,None],hx(AM),np.where((t>.68+.06*np.sin(a*26+1.5))[:,None],hx(A2),np.where((np.sin(a*26)>.25)[:,None],hx(M2),hx(MO))))))
fijo([(*elip([s*.085,yn-.085,Z(1.085)],(.021,.016,.021),8,12),OR) for s in(1,-1)]+[(*tubo(spl([[-.085,yn-.095,Z(1.085)],[-.04,yn-.115,Z(1.06)],[0,yn-.120,Z(1.05)],[.04,yn-.115,Z(1.06)],[.085,yn-.095,Z(1.085)]],16),.0062,m=7)[:2],OR)],'spine01','cierre','metal')
# ---- cinturon de campeon: placa grabada con candado, placas laterales
cinto(.17,NE,off=.022,alto=.040,heb=None,tach=None) if 0 else ribete([elipse(.17,.020)(a) for a in np.linspace(0,2*PI_,40,endpoint=False)],.0125,NE,cier=True,alto=.046,nom='cintoC',m=9,mat='plas',pat=lambda t,a,v:np.where((np.abs(np.sin(a))>.93)[:,None],hx(OR),hx(NE)))
q=elipse(.17,.040)(0);R=giro(90);fijo([(*torno(q,[(-.010,.090),(.002,.094),(.010,.088),(.013,.074),(.010,.070)],36,R,cap=True),OR),(*torno(q,[(.0102,.068),(.012,.0)],30,R),M2)]+[(*tubo([q+[np.sin(t)*.074,-.013,np.cos(t)*.074] for t in np.linspace(0,2*PI_,41)],.0042,up=(0,1,0),m=6,cap=False)[:2],A3)]+[(*elip(q+[np.sin(t)*.082,-.013,np.cos(t)*.082],(.0062,.005,.0062),6,8),[RO,BL,'#3ab0e8'][i%3]) for i,t in enumerate(np.arange(12)*PI_/6)]+[(*caja(q+[0,-.018,-.012],(.031,.007,.025),None,.28),OR),(*tubo([q+[np.sin(t)*.019,-.018,.010+np.cos(t)*.028] for t in np.linspace(-1.6,1.6,15)],.0065,up=(0,-1,0),m=8)[:2],ME),(*elip(q+[0,-.026,-.006],(.0068,.002,.0068),6,9),NE),(*placa(q+[0,-.0265,-.019],[(-.0028,.011),(.0028,.011),(.0054,-.009),(-.0054,-.009)],.002),NE)]+[(*tubo([q+[s*.052,-.012,-.030],q+[s*.062,-.014,0],q+[s*.046,-.012,.040]],lambda t,qq:.0068*(1-t*.6),m=6)[:2],AM) for s in(1,-1)],'spine05','placaC','metal')
for a in(-1.45,-.88,.88,1.45): p=elipse(.17,.034)(a);o=nor((p-[0,cw0,p[2]])*[1,1,0]);R=alinea([0,0,1],o);fijo([(*torno(p,[(-.004,.040),(.004,.041),(.008,.034),(.009,0)],18,R),OR),(*torno(p,[(.0075,.026),(.0105,.0)],16,R),MO)]+[(placa([0,0,0],estrella(.017),.004)[0]@giro(90).T@np.column_stack([nor(np.cross([0,0,1],o)),np.array([0,0,1.]),o]).T+p+o*.011,placa([0,0,0],estrella(.017),.004)[1],A3)],'spine05','placaL','metal')
# ---- calzon con cinta y mallas a rayas, rodilleras y botas de cordones hasta la rodilla
TRU=pant(MO,z1=.13,t1=.36,off=.013,sim=None,arr=.2,dec=.6,sub=0,nom='calzon',bajo=(OR,.0075,.012,'metal'),gl=.12)
mal=lambda Q,c:np.where(c['pLw']+c['pRw']>.3,.50-np.abs(((np.degrees(np.arctan2(Q[:,0]-np.sign(Q[:,0])*np.interp(Q[:,2],[bon('foot.L')[2],bon('lowerleg01.L')[2],bon('upperleg01.L')[2]],[bon('foot.L')[0],bon('lowerleg01.L')[0],bon('upperleg01.L')[0]]),-(Q[:,1]-np.interp(Q[:,2],[bon('foot.L')[2],bon('lowerleg01.L')[2],bon('upperleg01.L')[2]],[bon('foot.L')[1],bon('lowerleg01.L')[1],bon('upperleg01.L')[1]])))))/36)%2-1),-1)*.03
pant(MO,z1=.05,t1=1.3,off=.006,sim=None,arr=.3,dec=.45,sub=1,nom='malla',gl=.10,zonas=[(mal,AM)])
funda2('p',.86,1.12,.020,NE,nom='rodillera',sub=0,dec=.6,alto_=(OR,.006,.010),bajo=(OR,.006,.010),mat='plas')
funda2('p',1.14,1.98,.014,M2,nom='botaA',sub=1,dec=.45,arr=.3,mat='plas',gl=.22,alto_=(OR,.009,.016,'metal'),zonas=[(lambda Q,c:np.where(Q[:,1]<bon('lowerleg01.L')[1]+.0,.026-np.abs(np.abs(Q[:,0])-np.interp(Q[:,2],[bon('foot.L')[2],bon('lowerleg01.L')[2]],[bon('foot.L')[0],bon('lowerleg01.L')[0]])),-1),BL)])
for s in 'LR':
    r=rama(s,'p');L=[];yb=lambda t_:np.interp(t_,[1.2,1.45,1.95],[-.074,-.076,-.052]);ts=np.linspace(1.22,1.92,8)
    for i,t_ in enumerate(ts): L+=[(*elip(r(t_)+[sg*.024,yb(t_)+.006,0],(.0062,.0050,.0062),5,7),OR) for sg in(1,-1)]
    for i in range(7): L+=[(*tubo([r(ts[i])+[sg*.024,yb(ts[i]),0],r((ts[i]+ts[i+1])/2)+[0,yb(ts[i])-.010,0],r(ts[i+1])+[-sg*.024,yb(ts[i+1]),0]],.0042,m=5)[:2],MO) for sg in(1,-1)]
    fijo(L,{'lowerleg01.'+s:1},'cordonB','plas')
calza(AM,'#a8701a',punta=AM,talon=M2,vira=OR,cordon=None,cana=.030,alto=.026,ancho=1.10)
# ---- munequeras de campeon, vendas y dedos libres
funda2('b',1.20,1.86,.012,MO,nom='munequera',suav=3,dec=.55,sub=1,alto_=(OR,.009,.016,'metal'),bajo=(OR,.009,.016,'metal'),zonas=[(lambda Q,c:np.minimum(.10-np.abs(bz(c)-1.52),1)*.25,AM)]);vendas('b',1.90,2.02,BL,n=3,g_=.007)
termina();caraw(**{**HOMBRE,**dict(ojo=('#5a2a08','#c8781e','#ffe08a'),ceja='#3a2010',cg=.001,cy=.52,eh=.070,R=.060,labio='#b86a50',boca1='#4a1820',bs='sonrisa',bw=.12,rubor=0,sinceja=1)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'candado')
