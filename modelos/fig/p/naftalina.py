cuerpo('naftalina',g='f',mus=.32,peso=.16,pier=.85,hom=-.08,cint=.62,H=.292,piel='#e6dcf2',piel2='#a898c4',mano=.45)
n0_=len(OB)
cabeza(mand=.88,nariz=.62,labio=1.05,pomulo=.8,menton=.92)
del OB[n0_:]
BL,B2,B3,VI,V2,V3,V4,OR,O2,O3,DO,D2,D3,NE,CR,TU,RS='#fbf8ff','#e2d9ee','#b8a8d0','#5c2c72','#381a4a','#8a54a4','#b88cd0','#ec9438','#b05c1c','#ffc878','#f2c24a','#a87a22','#ffe8a4','#1e1528','#f4e6c6','#48ccaa','#e87ab0'
yn=bon('neck01')[1];rg=np.random.default_rng(4)
# ---- ojos de azabache enormes con parpado violeta y pestañas; naricilla y probóscide enroscada
SU_=(X['sup'],X.get('en'));H_=HC/.30
def colN(u,C): q=ruido3(u*H_,18,4);C=C.copy();C[q>.26]=hx(BL);C[q<-.28]=hx(B3);return C
E3,V,N,pj,pm,H_=carita(B2,BL,cr=(.124,.112,.130),cz=.158,nuca=(.070,.070,.070),moz=(-.092,.082,.030,.026,.022),par=.012,moj=.052,mojz=-.070,col=colN,nar=(0,0,NE),ojo=(.060,-.080,.170,.040),ok=dict(iris='#1c1030',iris2='#1c1030'),rub=None,ancho=.52,sonr=.008,boca='#8a4a78')
OB[:]=[o for o in OB if not o['n'].startswith(('ojo','brilloO','parp','ceja','pest'))]
for s in(1,-1):
    c=E3(s*.058,-.078,.166);r=np.array(E3(.044,.044,.062));v,f=elip([0,0,0],(1,1,1),22,30);d=nor([s*.34,-1,.02]);dd=v@d;C=np.tile(hx('#1a1024'),(len(v),1));C[(v[:,2]<-.40)]=hx('#4a2a6a');C[(v[:,2]<-.70)]=hx('#8a5ab0');en_cabeza(v*r+c,tri_(f),C,'ojoL','brillo',gl=.0);X1=nor(np.cross(d,[0,0,1]));Wq=lambda a_,b_,k_=1.02:c+(d*np.sqrt(max(0,1-a_*a_-b_*b_))*k_+X1*a_*k_+np.array([0,0,1])*b_*k_)*r
    cab([(*elip(Wq(-.18,.44),E3(.0140,.006,.0200),8,12,giro(0,0,s*20)),'#ffffff'),(*elip(Wq(.26,-.10),E3(.0070,.004,.0090),7,10,giro(0,0,s*20)),'#ffffff')],'brilloL','luz')
    cab([(*tubo(spl([p,p+dn*.018,p+dn*.034+[0,0,.010]],6),lambda t,q:.0044*(1.03-t),m=5)[:2],NE) for p,dn in((c+np.array([s*np.sin(b_)*1.0,-.45,np.cos(b_)*1.0])*r,nor([s*np.sin(b_),-.5,np.cos(b_)])) for b_ in(.25,.65,1.05))],'pestN','pelo');cab([(*elip(pj(E3(s*.088,-.09,.092),-.001),E3(.018,.007,.011),7,12,giro(0,0,s*34)),RS)],'colN','piel')
X['sup'],X['en']=SU_
# ---- melena de peluche: bucles de borla en tres pisos, dos mechones, antenas de pluma con huesos
AC=[];rg=np.random.default_rng(2)
def bola(c,r,k,n=26):
    v,f=elip([0,0,0],1.,7,10);d=v/np.linalg.norm(v,axis=1,keepdims=True);b=.5+.5*np.sin(d[:,0]*7+r*900)*np.cos(d[:,1]*7+r*500)*np.cos(d[:,2]*6);return [(np.asarray(c)+d*(r*(.86+.34*b))[:,None],f,np.where((b<.42)[:,None],hx(B3 if k!=B3 else '#9a88bc'),hx(k)))]
casco(lo=.86,lat=.60,nuca=.24,vol=.05,surcos=10,col=B2)
for a,u,r in([(a,.885,.034) for a in(-62,-40,-19,2,23,44,64)]+[(a,.985,.036) for a in(-150,-90,-30,30,90,150)]+[(a,.80,.036) for a in(86,112,138,164,190,216,242,268)]+[(a,.60,.037) for a in(92,118,144,170,196,222,248,266)]+[(a,.40,.034) for a in(98,124,150,180,210,236,262)]+[(a,.22,.029) for a in(112,140,168,196,224,250)]): AC+=bola(sobre(a,u,.10),r*HC/.292,[BL,BL,B2][int(a*7+u*50)%3],18)
cab(AC,'pelucheN','pelo')
for s in(1,-1):
    b=sobre(s*24,.95,.10);L=spl([b,b+[s*.030,-.020,.080],b+[s*.085,-.034,.150],b+[s*.150,-.030,.180],b+[s*.205,-.012,.165]],16);k=f'an{s}';cadena(k,'head',spl(L,4)+O,r=.015,g=-.4,k=11,kf=.55,d=.88,c=0);G_=[(*tubo(L,lambda t,q:.0060*(1-.6*t),m=6)[:2],D2)]
    for i in range(2,16):
        d=nor(L[min(15,i+1)]-L[i-1]);n_=nor(np.cross(d,[0,1,0]));l_=.062*np.sin(PI_*np.clip((i-1)/15,0,1))**.7+.006
        for q in(1,-1): G_.append((*tubo([L[i],L[i]+n_*q*l_*.6+d*l_*.25,L[i]+n_*q*l_+d*l_*.62],lambda t,qq:.0040*(1.03-t*.8),up=(0,1,0),m=5)[:2],DO if i%2 else D3))
    v,f,c=une(G_);mete('antenaN',v+O,f,c,'pelo',None,wc=reparte(k,v+O));p=sobre(s*84,.25,.045);cab([(*tubo([p+[0,0,.0],p+[s*.004,0,-.016]],.0020,m=4)[:2],DO),(*elip(p+[s*.004,0,-.026],(.0085,.0085,.0120),8,11),TU),(*torno(p+[s*.004,0,-.016],[(-.003,.007),(.003,.005)],10),DO),(*tubo([p+[s*.004,0,-.038],p+[s*.004,0,-.052],p+[s*.004,0,-.066]],lambda t,q:.0055*np.sin(PI_*np.clip(t*.7+.28,0,1))+.0005,m=7)[:2],CR)],'pendN','brillo')
q=sobre(-34,.90,.26);cab([x for i in range(3) for x in((*elip(q+[-.012+.014*i,-.012,.010*(i%2)],(.0085,)*3,6,9),[TU,DO,RS][i]),)],'tocadoN','brillo')
# ---- vestido: corse de terciopelo con ballenas y cordon, escote de peluche, broche
sw=lambda Q:Z(.76)+.020*np.sin(np.clip(np.abs(Q[:,0])/.12,0,1)*PI_)*(Q[:,1]<cw0+.03)
CO=prenda('corseN',lambda Q,c:np.minimum(np.where(bw(c)>.30,-1,Q[:,2]-Z(.04)+.055*np.clip(1-np.abs(Q[:,0])/.09,0,1)*(Q[:,1]<cw0)),sw(Q)-Q[:,2]),lambda Q,c:.013-.005*np.exp(-((c['z']-.28)/.14)**2),VI,suav=10,dec=.6,sub=1,borde=.013,forro=V2,gl=.16,mat='plas',zonas=[(lambda Q,c:np.where(Q[:,1]<cw0+.02,.030+.045*np.clip((c['z']-.2)/.6,0,1)-np.abs(Q[:,0]),-1),V2)]);[filo(CO,l_,.0058,DO,alto=.0095,mat='metal',nom='ribN') for l_ in CO.lz]
for s in(1,-1):
    costura(CO,[frente(z,s*(.032+.045*np.clip((z-.2)/.6,0,1)),.03) for z in(.73,.60,.46,.32,.19,.08)],.0044,DO,alto=.0065,mat='metal',nom='ballN',n=20);costura(CO,[frente(z,s*(.074+.050*np.clip((z-.2)/.6,0,1)),.03) for z in(.70,.54,.40,.26,.12)],.0030,V4,alto=.005,nom='ballN2',n=16)
for z in(.62,.51,.40,.29,.18): w_=.028+.045*np.clip((z-.2)/.6,0,1);[costura(CO,[frente(z+.022,-w_*g,.03),frente(z-.022,w_*g,.03)],.0030,CR,alto=.0042,nom='cordN',n=8) for g in(1,-1)];[botonera(CO,(z+.022,),(s*w_,),r=.0062,col=DO,alza=.006) for s in(1,-1)]
P_=[]
for f_,(r0_,z_,l_,r_,n_f) in enumerate(((.176,.945,0,.036,20),(.150,.995,0,.036,18),(.122,1.050,0,.034,16),(.098,1.100,0,.030,14))):
    for i in range(n_f): a=(i+.5*(f_%2))/n_f*2*PI_;P_+=bola(np.array([(r0_+.012*abs(np.sin(a)))*np.sin(a),yn+.006-r0_*.86*np.cos(a),Z(z_)+.030*abs(np.sin(a))-.022*np.cos(a)]),r_*rg.uniform(.86,1.1),[BL,B2,BL,B3][(i*3+f_)%4] if f_!=1 else [B2,BL][i%2],11)
fijo(P_,'spine01','golaN','pelo');p=np.array([0,yn-.168,Z(.965)]);fijo([(*torno(p,[(-.006,.026),(.004,.028),(.010,.020),(.011,0)],20,giro(84)),DO),(*elip(p+[0,-.013,0],(.0185,.010,.0205),9,14),TU),(*elip(p+[-.006,-.022,.008],(.004,.002,.005),5,7),'#e0fff4')]+[(*elip(p+[np.sin(q)*.026,-.004,np.cos(q)*.026],(.0045,)*3,5,7),CR) for q in np.arange(12)*PI_/6],'spine01','brocheNa','brillo')
# ---- alas de terciopelo con ocelos
oc1=lambda r:[(r,O2),(r*.88,OR),(r*.70,NE),(r*.46,D3),(r*.24,NE)]
for s in(1,-1):
    R=giro(0,0,s*24);alaM(f'alA{s}',espalda(.84,s*.036,.026),R,[(.0,-.01),(.06,.12),(.18,.30),(.33,.42),(.47,.43),(.53,.33),(.49,.18),(.38,.05),(.20,-.04),(.07,-.05)],(V3,'#a88cc4',V2,CR),[(.35,.255,oc1(.078)),(.19,.10,[(.030,OR),(.021,NE)])],V2,DO,s=s,g=.3)
    alaM(f'alB{s}',espalda(.72,s*.036,.018),R,[(.0,.01),(.12,.03),(.28,.0),(.41,-.09),(.43,-.23),(.36,-.36),(.27,-.44),(.21,-.34),(.11,-.26),(.03,-.12)],(V3,'#b49ad0',V2,CR),[(.275,-.165,oc1(.064))],V2,DO,s=s,g=.6,festón=9)
# ---- guantes de opera con vuelta de peluche, brazaletes; falda abierta con ocelos, medias y botas
funda('b','L',-.02,.42,lambda t,a:.014+.036*np.sin(PI_*np.clip(t,0,1))**.7*(1+.10*np.cos(a*8)),lambda t,a,v:np.where((np.cos(a*8)>.1)[:,None],hx(VI),hx(V3)),n=10,m=32,nom='farolN');funda('b','R',-.02,.42,lambda t,a:.014+.036*np.sin(PI_*np.clip(t,0,1))**.7*(1+.10*np.cos(a*8)),lambda t,a,v:np.where((np.cos(a*8)>.1)[:,None],hx(VI),hx(V3)),n=10,m=32,nom='farolN');aro('b',.43,.012,.0070,DO,alto=.010,mat='metal')
funda2('b',.86,9,.0055,V2,nom='guanteN',suav=2,sub=0,dec=.62,mat='plas',gl=.3);aro('b',1.74,.010,.0065,DO,alto=.011,mat='metal');X['unas']=None
for s in 'LR':
    fn=rama(s,'b');d=nor(fn(1.0)-fn(.7));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);L=[]
    for q in np.arange(10)*PI_/5: L+=bola(fn(.88)+(x*np.cos(q)+y*np.sin(q))*.050,.0235,[BL,B2][int(q*3)%2],10)
    fijo(L,{'upperarm01.'+s:1},'pelG','pelo');fijo([(*tubo([bon(f'finger3-1.{s}')*.0+HU[f'finger3-1.{s}'][0]*.6+HU[f'finger3-1.{s}'][1]*.4+(np.cross(d,x)*0+np.array([np.cos(q)*.0,0,0])),HU[f'finger3-1.{s}'][0]*.55+HU[f'finger3-1.{s}'][1]*.45],.0115,m=9)[:2],DO)],{f'finger3-1.{s}':1},'anilloN','metal')
pf_=lambda t,a,v:np.where((t>.945)[:,None],hx(CR),np.where((t>.86+.02*np.sin(np.degrees(a)/4.5))[:,None],hx(OR),np.where((t>.80+.02*np.sin(np.degrees(a)/4.5))[:,None],hx(NE),np.where((t<.36+.05*np.sin(np.degrees(a)/7))[:,None],hx(V3),hx(VI)))))
falda(.08,1.06,.26,pf_,ang=(34,326),off=.022,nc=12,seg=4,n='sob',filas=26,forro=V4,nt=30,tabla=.014,r=.045,dient=.02)
falda(.07,.40,.10,lambda t,a,v:np.where((t>.90)[:,None],hx(CR),np.where((t>.80)[:,None],hx(OR),np.where((np.sin(np.degrees(a)*.6)>0)[:,None],hx(V3),hx(V2)))),ang=(-38,38),off=.018,nc=5,seg=2,n='del',filas=16,forro=V4,nt=9,tabla=.010,r=.05,dient=.015)
for ang,z,r in((62,Z(-.72),.066),(112,Z(-.78),.066),(158,Z(-.74),.066),(202,Z(-.74),.066),(248,Z(-.78),.066),(298,Z(-.72),.066)):
    p,n=enfal('sob',ang,z,.012);x=nor(np.cross([0,0,1],n));y=np.cross(n,x);y=y if y[2]>0 else -y;L=[];aa=np.arange(24)*2*PI_/24
    for i,(q,k_) in enumerate(oc1(r)): V_=np.array([p+x*np.sin(a)*q*.86+y*np.cos(a)*q+n*(.0022*i) for a in aa]+[p+n*(.0022*i+.001)]);F_=[(j,(j+1)%24,24) for j in range(24)];nn=normales(V_,F_);L.append((V_,F_ if (nn[24]@n)>0 else [f[::-1] for f in F_],k_))
    cosef('sob',L,'ocelo','tela')
cinto(.09,DO,off=.024,alto=.013,g=.0070,mat='metal');p=elipse(.09,.036)(0);fijo([(*elip(p+[s*.020,-.002,0],(.018,.010,.013),8,12,giro(0,s*-14)),VI) for s in(1,-1)]+[(*elip(p+[0,-.008,0],(.011,.009,.012),8,11),TU)],'spine05','lazoCi','brillo')
pant(V2,z1=.03,t1=.36,off=.006,sim=None,arr=0,dec=.7,sub=0,nom='short',mat='plas')
funda2('p',.62,1.98,.0052,V2,nom='mediaN',suav=2,sub=1,dec=.6,mat='plas',gl=.3,zonas=[(lambda Q,c:np.where(pz(c)<1.05,.0022-np.abs(((np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.15)*6/PI_+Q[:,2]/.05)%1)-.5)*.03,-1),V4)],alto_=(DO,.0050,.009,'metal'))
for s in 'LR':
    fn=rama(s,'p');L=[]
    for q in np.arange(11)*2*PI_/11: L+=bola(fn(1.12)+[np.sin(q)*.072,-np.cos(q)*.074,.006*np.sin(q*3)],.030,[BL,B2][int(q*3)%2],10)
    fijo(L,{'lowerleg01.'+s:1},'pelBo','pelo')
aro('p',1.48,.012,.0065,DO,alto=.011,mat='metal');aro('p',1.72,.012,.0060,OR,alto=.009)
calza(V2,NE,punta=DO,talon=DO,vira=DO,cordon=CR,lengua=VI,cana=.085,alto=.024,ancho=.96,puntera=.018,afila=.8,taco=.022,ojal=DO,mat='brillo')
def mk(k,po,**q):
    if k: return [po([(s*.255,.300),(s*.275,.318),(s*.295,.300),(s*.275,.282)],TU,.95) for s in(1,-1)]+[po([(0,.735),(.018,.700),(0,.660),(-.018,.700)],OR,.98),po([(0,.718),(.010,.700),(0,.678),(-.010,.700)],NE,.98)]
    return []
termina();caraw(sinojos=1,sinceja=1,ceja=V2,labio='#8a2f6e',labio2='#c8609e',boca1='#3a1838',rubor=.55,rub='#e88ab8',bs='sonrisa',bw=.090,linea='#7a5a98',marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'naftalina')
