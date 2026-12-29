cuerpo('boreas',g='m',edad=.5,mus=.75,peso=1.0,pier=-.25,hom=.65,cint=-.75,H=.340,piel='#a86a4e',piel2='#74402f',mano=1)
MA,M2,M3,M4,CR,C2,NV,N2,N3,OR,ON,O3,RO,R2,R3,BL,B2,CU,K2,K3,NE,ME,MM,AZ='#a86a4e','#74402f','#cc9070','#4e2a22','#f0cfae','#d0a484','#26375e','#17223e','#46608e','#f2ba40','#a8741e','#ffe79a','#cf3a3c','#8a2028','#f07a6c','#fbf4e6','#d8cdb8','#744628','#482a1a','#a87242','#1a1624','#c2cadc','#727c98','#6cb4d8'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.38);yn=bon('neck01')[1]
# ---- cabeza de morsa: cuello de tocino con pliegues, dos almohadillas de bigote, colmillos, nariz ancha y cejas de escarcha
e=Esc(.0062);e.elip(E3(0,.020,.165),E3(.142,.126,.116),MA,k=.03).elip(E3(0,.030,.060),E3(.142,.130,.070),MA,k=.05).elip(E3(0,.030,.010),E3(.150,.138,.050),MA,k=.02)
for s in(1,-1):
    e.elip(E3(s*.050,-.116,.106),E3(.062,.054,.054),CR,k=.012);e.elip(E3(s*.092,-.050,.100),E3(.050,.062,.052),MA,k=.030);e.cap([E3(s*.024,-.104,.222),E3(s*.060,-.098,.232),E3(s*.098,-.060,.222)],[.010*H_,.012*H_,.009*H_],MA,k=.014)
e.elip(E3(0,-.104,.148),E3(.034,.034,.026),MA,k=.018)
for s in(1,-1): e.elip(E3(s*.056,-.094,.178),E3(.027,.026,.025),MA,k=.008).resta()
V,Tq=e.malla(5600);N=norm_(V,Tq);C=e.colores(V,.006);u=V/H_;q=ruido3(V,18,3);C[(q>.26)&(u[:,2]>.05)&(C[:,0]<.75)]=hx(M3);C[(q<-.28)&(C[:,0]<.75)]=hx(M2);C[(np.abs(((u[:,2]+.012*np.cos(u[:,0]*12))/.030)%1-.5)<.10)&(u[:,2]<.075)]=hx(M2);en_cabeza(V,Tq,C,'morsa','piel');t_m=cKDTree(V);pj_=lambda p,o=.002:(lambda i:V[i]+N[i]*o)(t_m.query(p)[1]);gestos(man=E3(0,-.030,.085),par=E3(0,-.090,.178))
j=Esc(.0058);j.elip(E3(0,-.086,.058),E3(.054,.048,.026),C2,k=.02);Vj,Tj=j.malla(700);en_cabeza(Vj,Tj,C2,'mandB','piel','man');v,f=elip(E3(0,-.092,.076),E3(.040,.036,.010),8,14);en_cabeza(v,tri_(f),'#e8788a','lenguaB','piel','man');cab([(*elip(E3(0,-.086,.080),E3(.046,.040,.014),8,14),M4)],'bocaB','piel')
n_=Esc(.0042);n_.elip(E3(0,-.138,.152),E3(.031,.016,.018),M4,k=.008);[n_.elip(E3(s*.014,-.152,.150),E3(.0075,.006,.0055),NE,k=.003).resta() for s in(1,-1)];Vn,Tn=n_.malla(600);en_cabeza(Vn,Tn,n_.colores(Vn,.002),'narizB','brillo');cab([(*elip(E3(-.010,-.152,.162),E3(.007,.003,.003),5,7),'#ffffff')],'brilloN','luz')
rg=np.random.default_rng(2)
for s in(1,-1):
    ojazo(E3(s*.0580,-.0880,.1860),.0360*H_,(s*.10,-1,-.02),lad=s,iris='#1c3a5a',iris2='#5aa0d8',tam=.74,parp=M2,parp2=MA,ceja=-3,sube=.60,baja=.24);cab([(*elip(pj_(E3(s*.106,-.09,.138),-.001),E3(.018,.008,.011),6,10),'#f08a70')],'colorM','plas')
    for j in range(5): b=E3(s*(.026+.016*j),-.116+.012*j*j*.4,.210-.0022*(j-2)**2);gordo([b-[0,-.008,.006],b+[s*.012,-.018,.010],b+[s*(.028+.006*j),-.012,.004-.006*j]],.020,.013,col=BL if j%2 else B2,pt=ME,n=8,punta=.15,ref=b+[0,.1,0])
    L=spl([E3(s*.034,-.118,.092),E3(s*.040,-.148,.040),E3(s*.044,-.150,-.030),E3(s*.036,-.126,-.092)],22);v,f,t,a=tubo(L,lambda t,q:.0205*H_*(1-t)**.45+.0016,up=(1,0,0),m=12);cab([(v,f,np.where((np.sin(a*2+t*5)>.75)[:,None],hx(B2),hx(BL)))],'colmB','brillo')
    if s<0: i=9;cab([(*torno(L[i],[(-.014,.0180*H_),(-.010,.0205*H_),(.010,.0195*H_),(.014,.0165*H_)],18,alinea([0,0,1],nor(L[i+1]-L[i]))),OR)],'anillaB','metal')
    G_=[];D_=[]
    for r_ in range(4):
        for i in range(5):
            x=.016+.017*i;z=.128-.015*r_-.002*i;p0=E3(s*x,-.116-.050*np.sqrt(max(0.02,1-((x-.046)/.056)**2-((z-.106)/.050)**2)),z);o=nor((p0-E3(s*.046,-.100,.106)));D_.append((*elip(p0,(.0036,.0030,.0036),5,7),M4))
            if (i+r_)%2==0: l_=rg.uniform(.052,.084)*H_;G_.append((*tubo([p0,p0+o*l_*.4+[s*.004,0,-.004],p0+o*l_*.5+[s*l_*.42,.006,-l_*.52]],lambda t,q:.0040*(1.05-t),m=5)[:2],BL if (i*r_)%3 else B2))
    cab(D_,'motasB','plas');cab(G_,'cerdas','pelo')
# ---- gorro de lana: canalé vuelto con ancla bordada, ochos y pompon
hc=E3(0,.018,.215);Rh=giro(-9,-5);n_=88;a=np.linspace(0,2*PI_,n_,endpoint=False);PF=[(.012,.124),(.040,.128),(.066,.120),(.090,.098),(.108,.066),(.118,.030),(.120,.0)];uu=np.linspace(0,1,20);zz=np.interp(uu,np.linspace(0,1,7),[q[0] for q in PF]);rr=np.interp(uu,np.linspace(0,1,7),[q[1] for q in PF]);V_=[];cc=[]
for z,r in zip(zz,rr):
    k=1+.030*np.abs(np.sin(a*11))+.020*np.sin(a*22+z*120)*(np.abs(np.sin(a*5.5))>.8);V_.append(np.stack([np.sin(a)*r*k,-np.cos(a)*r*k*1.02,np.full(n_,z)+.004*np.sin(a*3)],1)*H_);cc.append(np.where((np.abs(np.sin(a*11))<.30)[:,None],hx(R2),np.where((np.sin(a*22+z*150)>.6)[:,None],hx(R3),hx(RO))))
V_=np.concatenate(V_);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(19) for j in range(n_)];cab([(V_@Rh.T+hc,F_,np.concatenate(cc))],'gorroB','tela')
V_=[];cc=[]
for z,r in((-.026,.126),(-.030,.136),(-.010,.143),(.014,.142),(.028,.136),(.030,.126)): k=1+.022*(np.arange(n_)%4<2);V_.append(np.stack([np.sin(a)*r*k,-np.cos(a)*r*k*1.02,np.full(n_,z)],1)*H_);cc.append(np.where((np.arange(n_)%4<2)[:,None],hx(BL),hx(B2)))
V_=np.concatenate(V_);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(5) for j in range(n_)];cab([(V_@Rh.T+hc,F_,np.concatenate(cc))],'vueltaB','tela')
c=hc+Rh@(np.array([0,.004,.142])*H_);PM=[(*elip(c,.034*H_,9,14),B2)]
for i in range(110): z=1-2*(i+.5)/110;q=i*2.39996;s_=np.sqrt(1-z*z);d=np.array([s_*np.cos(q),s_*np.sin(q),z]);PM.append((*tubo([c+d*.024*H_,c+d*.050*H_*rg.uniform(.9,1.1)],lambda t,qq:.0085*(1-.45*t),m=5)[:2],[BL,BL,B2][i%3]))
cab(PM,'pomponB','pelo');p=hc+Rh@(np.array([0,-.148,.004])*H_);w=lambda x,z,k=0:p+Rh@np.array([x,-.004-k,z]);cab([(*tubo([w(0,.026),w(0,-.026)],.0052,up=(0,-1,0),m=6)[:2],NV),(*tubo([w(-.013,.013),w(.013,.013)],.0046,up=(0,-1,0),m=6)[:2],NV),(*tubo([w(np.sin(q)*.024,-.004-np.cos(q)*.022,-.002) for q in np.linspace(-1.45,1.45,15)],.0050,up=(0,-1,0),m=6)[:2],NV),(*tubo([w(np.cos(q)*.0062,.0315+np.sin(q)*.0062) for q in np.linspace(0,2*PI_,13)],.0032,up=(0,-1,0),m=5,cap=False)[:2],NV)],'anclaG','tela')
# ---- jersey marinero, chaqueton cruzado con cuello de borrego, hombreras de galon, botones de ancla
JR=top(BL,oculta=[lambda Q,c:np.where(Q[:,1]>cw0,.1,np.abs(Q[:,0])-.118)],z0=.0,manga=.1,cuello=-.020,off=.010,arr=.5,dec=.5,sub=1,nom='jersey',zonas=[(lambda Q,c:np.where(bw(c)<.4,.0165-np.abs((Q[:,2]/.066)%1-.5)*.066,-1),RO)],ribc=(BL,.0095,.022))
CH=top(NV,z0=.0,manga=1.72,cuello=-.030,off=lambda Q,c:.028+.012*np.exp(-((bz(c)-1.45)/.25)**2)*(bw(c)>.4),abre=lambda z:.058+.052*suave((z-.55)/.4),arr=1.2,dec=.40,sub=1,nom='chaqB',forro=RO,sim=dict(frames=14,sobra=.045,rig=12),puno=(N2,.0155,.040),frente_=(N3,.0065,.012),zonas=[(lambda Q,c:np.where(bw(c)>.4,(bz(c)-1.54)*.25,-1),N2)])
for t_ in(1.50,1.43): aro('b',t_,.032,.0068,OR,alto=.011,mat='metal')
for s in(1,-1):
    for z in(.72,.52,.32,.13):
        p,n1,_=sobre_prenda(CH,frente(z,s*np.interp(z,[.1,.5,.75],[.088,.094,.122]),.05));n1=nor(n1);p=np.asarray(p)+n1*.004;R=alinea([0,0,1],n1);cose(CH,[(*torno(p,[(-.002,.0175),(.005,.0190),(.009,.0150),(.0095,0)],16,R),OR),(*tubo([p+R@np.array([0,-.008,.0105]),p+R@np.array([0,.008,.0105])],.0018,m=4)[:2],ON),(*tubo([p+R@np.array([np.sin(q)*.007,-.002-np.cos(q)*.006,.0105]) for q in np.linspace(-1.4,1.4,7)],.0016,m=4)[:2],ON)],nom='botonB',mat='metal');costura(CH,[frente(z,s*(np.interp(z,[.1,.5,.75],[.088,.094,.122])-.022),.05),frente(z,s*(np.interp(z,[.1,.5,.75],[.088,.094,.122])+.026),.05)],.0036,O3,alto=.005,mat='metal',nom='alamB',n=8)
    bolsillo(CH,s*.150,.0+.02,.044,.040,N2,N3,solapa=NV,boton_=OR,nom='bolB')
    P5=[[s*.080,yn+.075,Z(1.13)],[s*.104,yn-.010,Z(1.13)],frente(.92,s*.104,.056),frente(.62,s*.066,.056)];Pe=[[s*.100,yn+.110,Z(1.15)],[s*.166,yn+.004,Z(1.15)],[s*.206,yn-.090,Z(1.00)],frente(.68,s*.146,.066)]
    sh=bon('upperarm01.'+('L' if s>0 else 'R'));p=sh+[s*.022,0,.088];h={'spine01':.45,'upperarm01.'+('L' if s>0 else 'R'):.55};fijo([(*caja(p,(.056,.040,.0085),giro(0,s*20),.35),RO),(*torno(p+giro(0,s*20)@np.array([s*.052,0,0]),[(-.010,.046),(.004,.050),(.009,.044)],22,giro(0,s*20)),OR)]+[(*caja(p+giro(0,s*20)@np.array([s*x,0,.009]),(.0045,.036,.003),giro(0,s*20),.3),OR) for x in(-.034,-.018)]+[(*tubo([p+giro(0,s*20)@np.array([s*.052+np.cos(q)*.050,np.sin(q)*.050,-.004]),p+giro(0,s*20)@np.array([s*.052+np.cos(q)*.054,np.sin(q)*.054,-.044])],.0052,m=5)[:2],OR if i%2 else O3) for i,q in enumerate(np.arange(22)*PI_/11)],h,'charreB','metal')
Lf=[[ (.150+.030*abs(np.sin(a_)))*np.sin(a_),yn+.002-.142*np.cos(a_),Z(1.115)-.030*np.cos(a_)*(np.cos(a_)>0)+.010*abs(np.sin(a_))] for a_ in np.linspace(0,2*PI_,40,endpoint=False)];lana(Lf,.036,BL,n=54,nom='cuelloBo',pesos=lambda V_:pw(V_,solo={'spine01':.8,'neck01':.2}),col2=B2,filas=3)
ld=[frente(z,s*x,.050) for s,z,x in((1,.95,.105),(1,.82,.105),(1,.70,.088))]
fd=lambda t,a,v:np.where((t>.92)[:,None],hx(BL),np.where(((t>.80)&(t<.85))[:,None],hx(OR),hx(NV)));falda(.04,.42,.12,fd,ang=(24,336),off=.050,nc=11,seg=2,n='fal',filas=16,forro=RO,r=.06);b_=[o for o in OB if o['n']=='fal'][0]
# ---- cinturon con hebilla de timon, ancla de hierro con cadena, catalejo, maroma cruzada
cinto(.04,CU,off=.052,alto=.030,g=.0100,tach=None,trab=K2);p=elipse(.04,.066)(0);R=giro(90);fijo([(*tubo([p+[np.cos(q)*.034,-.004,np.sin(q)*.034] for q in np.linspace(0,2*PI_,33)],.0068,up=(0,1,0),m=7,cap=False)[:2],OR),(*torno(p+[0,-.004,0],[(-.006,.014),(.006,.014),(.010,.009),(.0105,0)],14,R),OR)]+[(*tubo([p+[np.cos(q)*.012,-.004,np.sin(q)*.012],p+[np.cos(q)*.050,-.004,np.sin(q)*.050]],lambda t,qq:.0044+.002*np.exp(-((t-.92)/.08)**2),m=6)[:2],OR) for q in np.arange(8)*PI_/4],'spine05','timon','metal')
b=elipse(.03,.085)(1.12);cadena('anc','pelvis',np.array([b,b+[.010,-.006,-.09],b+[.016,-.008,-.20]]),r=.045,g=8,k=9,kf=.6,d=.86,c=64);c=b+[.016,-.012,-.215];L=[(*tubo([c+[0,0,.095],c+[0,0,-.060]],.0125,m=9)[:2],MM),(*tubo([c+[-.044,0,.070],c+[.044,0,.070]],.0095,m=8)[:2],CU),(*tubo([c+[np.sin(q)*.076,0,.010-np.cos(q)*.074] for q in np.linspace(-1.30,1.30,19)],lambda t,q:.0125*(1-.35*np.abs(t-.5)*2),up=(0,1,0),m=9)[:2],MM)]+[(*placa(c+[s*.074,0,-.006],[(-.020,-.010),(.016,-.014),(.004,.034)] if s>0 else [(-.016,-.014),(.020,-.010),(-.004,.034)],.018),ME) for s in(1,-1)]+[(*tubo([c+[np.cos(q)*.016,0,.108+np.sin(q)*.016] for q in np.linspace(0,2*PI_,17)],.0048,up=(0,1,0),m=6,cap=False)[:2],ME)]+[(*elip(c+[s*.044,0,.070],.0125,7,10),OR) for s in(1,-1)]
for i in range(5): q=b*(1-i/4.5)+(c+[0,0,.124])*(i/4.5);L.append((*tubo([q+giro(0,0,90*(i%2))@np.array([np.cos(t)*.0095,0,np.sin(t)*.0145]) for t in np.linspace(0,2*PI_,13)],.0038,m=5,cap=False)[:2],ME))
v,f,k_=une(L);mete('ancla',v,f,k_,'metal',None,wc=reparte('anc',v))
b=elipse(.03,.082)(-1.15);cadena('cat','pelvis',np.array([b,b+[-.006,-.006,-.08],b+[-.010,-.010,-.19]]),r=.035,g=7,k=9,kf=.6,d=.87,c=64);c=b+[-.008,-.008,-.115];R=giro(6,8);L=[(*torno(c,[(-.080,.0),(-.079,.017),(-.040,.017),(-.038,.021),(.010,.021),(.012,.026),(.062,.026),(.066,.030),(.076,.030),(.077,.022),(.072,0)],18,R),CU)]+[(*torno(c,[(z-.005,r),(z,r*1.06),(z+.005,r)],18,R,cap=False),OR) for z,r in((-.076,.019),(-.039,.022),(.011,.027),(.070,.032))]+[(*torno(c,[(.0725,.022),(.074,.0)],16,R),AZ),(*tubo([b,c+[0,0,.05]],.0046,m=6)[:2],K2)];v,f,k_=une(L);mete('catalejo',v,f,k_,'metal',None,wc=reparte('cat',v))
MA_=[[.150,yn-.070,Z(1.06)],frente(.80,.105,.075),frente(.50,-.010,.085),frente(.22,-.150,.085),espalda(.20,-.160,.070),espalda(.55,-.02,.075),espalda(.90,.120,.070)]
for o_ in(0,.026): correa((CH,JR),[np.asarray(q)+[o_*.7,0,o_*.6] for q in MA_],.0125,B2,alto=.0125,alza=.016,nom='maroma',n=84,mat='tela',pat=lambda t,a,v:np.where((np.sin(t*2*PI_*52+a*2)>0)[:,None],hx('#e8d8b0'),hx('#b89868')))
# ---- pantalon con franja, botas de pescador con vuelta de borrego, manoplas de lana roja
pant(N2,z1=.02,t1=1.40,off=.018,ancho=(.7,.6,.018),sim=dict(frames=12,sobra=.05,rig=10,grav=.5),dec=.42,sub=1,nom='panB',zonas=[(lambda Q,c:np.where(pz(c)>.05,.0090-np.abs(np.degrees(np.arctan2(Q[:,1]-cw0-.004,np.abs(Q[:,0])-.095)))*.0011,-1),OR)])
funda2('p',1.22,1.92,.022,CU,nom='canaB',suav=4,sub=1,dec=.5,mat='plas',gl=.25)
for s in 'LR': fn=rama(s,'p');lana([fn(1.24)+[np.sin(a_)*.092,-np.cos(a_)*.094,0] for a_ in np.linspace(0,2*PI_,26,endpoint=False)],.026,BL,n=26,nom='borreB',pesos=lambda V_,s=s:pw(V_,solo={'lowerleg01.'+s:1}),col2=B2,filas=2);fijo([(*tubo([fn(1.62)+[np.sin(a_)*.078,-np.cos(a_)*.084,.004*np.sin(a_)] for a_ in np.linspace(0,2*PI_,29)],lambda t,q:np.sqrt(1/((np.cos(q)/.005)**2+(np.sin(q)/.0125)**2)),up=lambda q,c0=fn(1.62):q-c0,m=8,cap=False)[:2],K2),(*caja(fn(1.62)+[0,-.090,.0],(.018,.006,.017),None,.3),OR)],{'lowerleg01.'+s:1},'correaBo','plas')
calza(CU,NE,punta=K2,talon=K2,vira=K2,cordon=None,cana=.070,alto=.034,ancho=1.22,mat='brillo',taco=.012)
funda2('b',1.70,9,.0105,RO,nom='manopB',suav=3,sub=0,dec=.45,alto_=(BL,.0145,.024))
for s in 'LR':
    w=bon('wrist.'+s);k3=bon('finger3-1.'+s);k2=bon('finger2-1.'+s);k5=bon('finger5-1.'+s);d=nor(k3-w);kk=nor((k5-k2)-((k5-k2)@d)*d);n=np.cross(d,kk);n=n if n@(bon('finger3-3.'+s)-k3)<0 else -n;R=np.column_stack([kk,d,n]);p=w*.45+k3*.55+n*.0285;L=[]
    for k in range(3): a_=k*PI_/3;q=R@np.array([np.cos(a_),np.sin(a_),0]);L.append((*tubo([p-q*.019,p+q*.019],.0034,up=tuple(n),m=5)[:2],BL))
    fijo(L,{'wrist.'+s:1},'copoM','tela')
X['unas']=None
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=MA)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'boreas')
