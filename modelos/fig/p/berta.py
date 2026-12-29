cuerpo('berta',g='f',edad=.35,mus=.80,peso=.45,pier=.0,hom=.30,cint=.20,H=.315,piel='#e8642a',piel2='#9c3018',mano=.9,baj=.05)
NA,N2,N3,N4,CR,C2,NE,G2,CU,K2,K3,OR,ON,O3,ME,M2,M3,FU,F2,F3,AZ,A2,RO,BL,LE='#ea6a2c','#a83a1a','#ff9c50','#64201a','#ffe2a8','#e8b070','#1e161c','#3a2c34','#7c4e32','#4c2c1e','#a87448','#f2b83e','#a8701c','#ffe69a','#c0c8d8','#6e7890','#eef2fa','#ff7a1e','#ffc83a','#fff2a0','#2e4274','#1a2648','#c83034','#fbf4e8','#7ae0c8'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.36);yn=bon('neck01')[1];rg=np.random.default_rng(3)
# ---- cabeza de salamandra: hocico ancho y redondeado, boca larga sonriente, ojos altos, manchas negras y crema
e=Esc(.0056);e.elip(E3(0,.018,.170),E3(.124,.120,.088),NA,k=.03).elip(E3(0,-.070,.130),E3(.108,.080,.054),NA,k=.05).elip(E3(0,-.118,.128),E3(.078,.044,.038),NA,k=.04).elip(E3(0,.030,.050),E3(.104,.100,.090),NA,k=.05)
for s in(1,-1):
    e.elip(E3(s*.066,-.050,.206),E3(.040,.044,.040),NA,k=.022);e.elip(E3(s*.084,-.030,.118),E3(.038,.056,.040),NA,k=.03);e.elip(E3(s*.066,-.080,.208),E3(.030,.028,.029),NA,k=.010).resta();e.elip(E3(s*.020,-.160,.146),E3(.0058,.007,.0046),N4,k=.003).resta();e.cap([E3(s*.0,-.085,.196),E3(s*.018,-.130,.168)],[.010*H_,.007*H_],NA,k=.014)
e.cap([E3(-.100,-.036,.136),E3(-.080,-.108,.114),E3(0,-.166,.102),E3(.080,-.108,.114),E3(.100,-.036,.136)],[.0045*H_,.0075*H_,.0080*H_,.0075*H_,.0045*H_],N4,k=.003,n=34).resta()
V,Tq=e.malla(6600);N=norm_(V,Tq);C=e.colores(V,.006);u=V/H_;j=np.abs(C-hx(NA)).sum(1)<.1;q=ruido3(V,13,5);C[j&(q>.20)&(u[:,1]>-.05)&(u[:,2]>.12)]=hx(NE);C[j&(q>.13)&(q<.20)&(u[:,1]>-.05)&(u[:,2]>.12)]=hx(F2);C[j&(ruido3(V,24,9)>.36)&(u[:,1]<-.05)]=hx(N3);C[(u[:,2]<.100+.02*(u[:,1]>-.03))&(u[:,1]<.02)]=hx(CR);C[(u[:,2]<.10)&(np.abs((u[:,2]/.022)%1-.5)<.09)&(u[:,1]<.0)]=hx(C2);en_cabeza(V,Tq,C,'salam','brillo');tr=cKDTree(V);pj=lambda p,o=.002:(lambda i:V[i]+N[i]*o)(tr.query(p)[1]);gestos(man=E3(0,-.020,.106),par=E3(0,-.080,.208))
j_=Esc(.0056)
for t in np.linspace(0,1,7): j_.elip(E3(0,-.045-.088*t,.086+.004*t),E3(.082-.026*t,.034,.018-.003*t),CR,k=.02)
Vj,Tj=j_.malla(1200);en_cabeza(Vj,Tj,j_.colores(Vj,.01),'mandS','brillo','man');v,f=elip(E3(0,-.084,.103),E3(.066,.066,.0052),8,16);en_cabeza(v,tri_(f),'#ff8a90','lenguaS','piel','man');cab([(*elip(E3(0,-.080,.106),E3(.074,.072,.0050),8,16),N4)],'bocaS','piel')
for s in(1,-1):
    ojazo(E3(s*.0680,-.072,.2060),.0400*H_,(s*.14,-1,.0),lad=s,iris='#2a5a2a',iris2='#8ad04a',tam=.74,parp=N2,parp2=NA,sube=.62,baja=.24,ceja=2);cab([(*elip(pj(E3(s*.088,-.10,.150),-.001),E3(.016,.007,.010),6,10),'#ff8a70')],'colorS','plas')
    cab([(*tubo(spl([pj(E3(s*.100,-.046,.134)),pj(E3(s*.116,-.024,.152)),pj(E3(s*.114,-.004,.172))],7),lambda t,q:.0055*(1.05-.7*t),m=6)[:2],N4)]+[(*elip(pj(E3(s*(.050+.013*k),-.14,.134+.006*(k%2)),.0),E3(.0045,.002,.0045),5,7),N2) for k in range(3)],'comisB','plas');cab([(*tubo([pj(E3(s*(.026+.018*i),-.14,.110)),pj(E3(s*(.026+.018*i),-.14,.110))+[0,-.003,-.012]],lambda t,q:.0050*(1.02-t),m=5)[:2],BL) for i in range(3)],'dienteB','brillo') if 0 else None
    p=E3(s*.080,.030,.110)
    for i in range(3): b=p+E3(0,.018*i,-.014*i);k=f'br{s}{i}';L=np.array([b,b+[s*.045,.030,.026-.016*i],b+[s*.080,.070,.030-.030*i]]);cadena(k,'head',L+O,r=.012,g=.5,k=11,kf=.6,d=.86,c=0);v,f,t,a=tubo(spl(L,12),lambda t,q:.0105*(1-t)**.6+.0012,m=8);G_=[(v,f,np.where((t>.7)[:,None],hx(F2),hx(RO)))]+[(*tubo([spl(L,12)[z],spl(L,12)[z]+[s*.010,.004,w*.026]],lambda t,q:.0052*(1.03-t),m=5)[:2],FU) for z in(3,5,7,9) for w in(1,-1)];v,f,k_=une(G_);mete('branqB',v+O,f,k_,'brillo',None,wc=reparte(k,v+O))
# ---- llamas vivas: cresta en cabeza y lomo, con huesos
def llama(k,padre,b,d,l_,w,off,g=-1.5):
    d=nor(np.asarray(d,float));x=nor(np.cross(d,[0,1,.1]));L=np.array([b,b+d*l_*.35+x*w*.4,b+d*l_*.70-x*w*.4,b+d*l_+x*w*.2]);cadena(k,padre,L+off,r=.012,g=g,k=5,kf=.4,d=.88,c=0);G_=[]
    for sc_,k1,k2,o in((1.,FU,RO,.0),(.66,F2,FU,-.012),(.36,F3,F2,-.022)): LL=spl(b+(L-b)*sc_+[0,o*.5,0],16);v,f,t,a=tubo(LL,lambda t,q:(w*sc_*np.sin(PI_*np.clip(t*.86+.12,0,1))**.8*(1.05-t)**.35*1.25+.0008)*np.sqrt(1/((np.cos(q)/1.)**2+(np.sin(q)/.62)**2)),up=tuple(np.cross(d,x)),m=9);G_.append((v*1.+[0,-w*.30*(1-sc_),0],f,np.where((t>.72)[:,None],hx(k2),hx(k1))))
    v,f,c=une(G_);mete('llama',v+off,f,c,'luz',None,wc=reparte(k,v+off))
for i,(x,y,z,l_,w) in enumerate(((0,-.010,.244,.150,.036),(.028,.020,.240,.110,.026),(-.028,.020,.240,.115,.026),(0,.055,.232,.135,.034),(.0,.095,.196,.115,.030))): llama(f'll{i}','head',E3(x,y,z),[x*4,.35+.3*i*.5,1.-.12*i],l_,w,O)
for i in range(4): b=espalda(.96-.26*i,0,.004);llama(f'lm{i}','spine0%d'%(1+min(3,i)),b+[0,0,0],[0,.85,.75],.170-.018*i,.044-.003*i,np.zeros(3))
# ---- gafas de soldador en la frente
hc=E3(0,-.0,.236);AC=[]
for s in(1,-1): p=E3(s*.044,-.082,.254);R=giro(52,s*14);AC+=[(*torno(p,[(-.012,.034),(.006,.036),(.020,.033),(.023,.027)],20,R),OR),(*torno(p,[(.014,.029),(.021,.025),(.024,.012),(.0245,0)],18,R),LE),(*torno(p,[(-.014,.036),(-.006,.0385),(.002,.036)],20,R,cap=False),K2),(*elip(p+R@np.array([-.010,.010,.0235]),(.007,.005,.003),5,7,R),'#e8fff8')]+tuercas(p,R,.0355,5,.0042,ON,.010)
AC.append((*tubo([E3(-.014,-.100,.254),E3(0,-.104,.257),E3(.014,-.100,.254)],.0065,m=6)[:2],ON));AC.append((*tubo(spl([E3(s_*x,y,z) for s_,x,y,z in((1,.074,-.074,.250),(1,.108,-.010,.228),(1,.092,.080,.196),(1,.0,.140,.176),(-1,.092,.080,.196),(-1,.108,-.010,.228),(-1,.074,-.074,.250))],40),lambda t,q:np.sqrt(1/((np.cos(q)/.0045)**2+(np.sin(q)/.0125)**2)),up=lambda q:q-E3(0,.02,.20),m=8)[:2],K2));cab(AC,'gafasB','brillo')
# ---- camiseta sin mangas azul, mandil de cuero con peto, remaches, quemaduras y bolsillo de herramientas
TM=top(AZ,z0=.0,manga=.06,cuello=-.045,off=.010,arr=1.,dec=.45,sub=1,nom='camBe',puno=(A2,.0070,.013),ribc=(A2,.0070,.013),sim=dict(frames=10,sobra=.03,rig=12))
PT=parche(TM,lambda Q,c:np.minimum(.118-np.abs(Q[:,0])-.05*np.clip((Q[:,2]-Z(.55))/.2,0,1),Z(.84)-Q[:,2])*(Q[:,1]<cw0)-(Q[:,1]>=cw0),.014,CU,nom='petoBe',mat='plas',canto=K3,rc=.0060,sub=1)
for s in(1,-1): correa((TM,),[frente(.80,s*.064,.04),frente(1.0,s*.090,.04),[s*.096,yn+.04,Z(1.12)],espalda(.80,s*.04,.04),espalda(.50,-s*.06,.04),espalda(.26,-s*.11,.04)],.0070,K2,alto=.0145,alza=.008,cier=False,n=40,nom='tirBe');p,n1,_=sobre_prenda(TM,frente(.78,s*.066,.04));cose(TM,[(*torno(np.asarray(p)+nor(np.asarray(n1))*.022,[(-.003,.014),(.003,.015),(.007,.009),(.0075,0)],14,giro(80)),OR)],nom='botBe',mat='metal')
G_=[]
for x,z in((-.10,.30),(-.10,.46),(.10,.30),(.10,.46),(-.075,.68),(.075,.68)): p,n1,_=sobre_prenda(TM,frente(z,x,.04));G_.append((*elip(np.asarray(p)+nor(np.asarray(n1))*.017,(.0075,.005,.0075),6,9),OR))
v,f=placa(np.zeros(3),[(0,.044),(.020,.012),(.032,-.014),(.018,-.036),(-.018,-.036),(-.032,-.012),(-.014,.006),(-.012,.022)],.005);p,n1,_=sobre_prenda(TM,frente(.56,0,.05));p=np.asarray(p)+[0,-.018,0];G_.append((v+p,f,FU));v,f=placa(np.zeros(3),[(0,.012),(.014,-.012),(.008,-.028),(-.010,-.028),(-.014,-.010)],.005);G_.append((v+p+[0,-.005,0],f,F2));cose(TM,G_,nom='remBe',mat='metal')
md=lambda t,a,v:np.where((t>.94)[:,None]|(np.abs(np.abs(np.degrees(a))-72)<3)[:,None],hx(K3),np.where((ruido3(v,15,4)>.34)[:,None],hx(K2),hx(CU)));falda(.18,.58,.10,md,ang=(-82,82),off=.036,nc=9,seg=3,n='manBe',filas=26,r=.05,forro=K2,mat='plas');cinto(.18,K2,off=.044,alto=.026,g=.0100,heb='caja',heb_col=OR)
W_=[]
for ang,z,k in((-22,Z(-.34),0),(20,Z(-.34),0)):
    p,n1=enfal('manBe',ang,z,.010);n1=nor(np.asarray(n1));W_+=[(*caja(np.asarray(p),(.046,.009,.050),alinea([0,-1,0],n1),.2),K3),(*caja(np.asarray(p)+[0,-.003,.046],(.049,.010,.009),alinea([0,-1,0],n1),.3),K2)]
    for x,r_,h_,k1 in((-.022,.0070,.060,ME),(.0,.0060,.074,OR),(.022,.0075,.054,RO)): W_.append((*tubo([np.asarray(p)+[x,-.0,.02],np.asarray(p)+[x,-.004,.050+h_]],r_,m=7)[:2],k1))
cosef('manBe',W_,'bolBe','plas')
# ---- martillo, tenazas y soplete al cinto
b=elipse(.16,.080)(1.30);cadena('mar','pelvis',np.array([b,b-[0,0,.12],b-[0,0,.27]]),r=.05,g=9,k=9,kf=.6,d=.86,c=64);c=b+[.012,0,-.245];v,f,k_=une([(*tubo([b+[0,0,.06],c],.0125,m=9)[:2],K3),(*torno(b+[0,0,.05],[(-.03,.0145),(.012,.0150),(.016,0)],10),RO),(*caja(c,(.032,.066,.034),None,.22),ME),(*caja(c+[0,-.070,0],(.037,.014,.039),None,.25),M3),(*caja(c+[0,.066,0],(.026,.022,.027),None,.3),M2),(*caja(c,(.0335,.018,.0355),None,.2),OR)]);mete('martilloB',v,f,k_,'metal',None,wc=reparte('mar',v))
b=elipse(.16,.074)(-1.30);cadena('ten','pelvis',np.array([b,b-[0,0,.10],b-[0,0,.24]]),r=.035,g=8,k=9,kf=.6,d=.86,c=64);v,f,k_=une([(*tubo(spl([b+[s*.004,-.0,-.17],b+[-s*.016,-.0,-.10],b+[-s*.018,0,.0],b+[-s*.012,0,.055]],12),.0062,m=7)[:2],M2) for s in(1,-1)]+[(*tubo(spl([b+[s*.004,0,-.17],b+[s*.030,0,-.205],b+[s*.020,0,-.245],b+[s*.002,0,-.258]],10),lambda t,q:.0095-.003*t,m=7)[:2],ME) for s in(1,-1)]+[(*torno(b-[0,.0,.168],[(-.012,.0),(-.011,.010),(.011,.010),(.012,0)],10,giro(90)),OR)]);mete('tenazasB',v,f,k_,'metal',None,wc=reparte('ten',v))
# ---- guantes de herrero largos, pantalon de lona, botas con puntera de acero, cola gruesa manchada
funda2('b',1.12,9,lambda Q,c:.010+.012*suave((1.4-bz(c))/.3),K3,nom='guanBe',suav=3,sub=0,dec=.5,mat='plas',alto_=(FU,.0110,.022));aro('b',1.62,.024,.0070,K2,alto=.012)
for s in 'LR':
    w=bon('wrist.'+s);k3=bon('finger3-1.'+s);k2=bon('finger2-1.'+s);k5=bon('finger5-1.'+s);d=nor(k3-w);kk=nor((k5-k2)-((k5-k2)@d)*d);n=np.cross(d,kk);n=n if n@(bon('finger3-3.'+s)-k3)<0 else -n;R=np.column_stack([kk,d,n]);fijo([(*caja(w*.45+k3*.55+n*.024,(.032,.030,.006),R,.3),ME)]+[(*elip(w*.45+k3*.55+n*.031+R@np.array([x,y,0]),(.0045,)*3,5,7),OR) for x in(-.022,.022) for y in(-.020,.020)],{'wrist.'+s:1},'placaBe','metal')
Vc,Tc,Nc,wc_=cuerpo_t(1);cc_=coord(Vc,wc_);bt=np.where(cc_['bLw']>cc_['bRw'],cc_['bL'],cc_['bR'])*1.-9*(np.maximum(cc_['bLw'],cc_['bRw'])<=.4)
BRZ=funda2('b',-.10,1.16,.0012,NA,nom='pielBe',suav=1,sub=1,dec=.6,mat='brillo',zonas=[(lambda Q,c:(ruido3(Q,13,8)-.16)*.03,F2),(lambda Q,c:(ruido3(Q,13,8)-.24)*.03,NE)],tapa=False)
pant(A2,z1=.10,t1=1.50,off=.018,ancho=(.8,.6,.014),sim=dict(frames=12,sobra=.05,rig=9,grav=.5),arr=1.2,dec=.42,sub=1,nom='panBe',zonas=[(lambda Q,c:np.where((np.abs(pz(c)-.98)<.17)&(Q[:,1]<cw0-.02)&(np.abs(np.abs(Q[:,0])-.15)<.045),.01,-1),AZ)])
funda2('p',1.36,1.96,.024,CU,nom='canaBe',suav=4,sub=1,dec=.5,mat='plas',alto_=(K2,.0110,.020));calza(CU,NE,punta=ME,talon=K2,vira=K2,cordon=OR,cana=.080,alto=.036,ancho=1.22,taco=.012,ojal=OR,mat='brillo')
def cp(t,a,v): q=ruido3(v,13,4);c=np.tile(hx(NA),(len(v),1));c[q>.10]=hx(F2);c[q>.17]=hx(NE);c[np.sin(a)<-.72]=hx(CR);return c
Lc=[[0,-.03,-.03],[.0,.110,-.20],[.06,.250,-.36],[.18,.340,-.42],[.30,.340,-.34]];cola(Lc,.074,NA,n='colaBe',pr=lambda t:1.03-t*.80,seg=5,m=12,g=1,k=10,mat='brillo',pat=cp);e_=espalda(.06,0,-.01)+np.array(Lc[-1])
b=e_;x=np.array([.55,-.1,.8]);G_=[]
for sc_,k1 in((1.,FU),(.64,F2),(.34,F3)): v,f,t,a=tubo(spl([b,b+nor(x)*.06*sc_+[.012,0,0],b+nor(x)*.13*sc_-[.010,0,0],b+nor(x)*.20*sc_],14),lambda t,q:.042*sc_*np.sin(PI_*np.clip(t*.86+.12,0,1))**.8*(1.05-t)**.35*1.2+.0008,up=(0,-1,0),m=9);G_.append((v+[0,-.012*(1-sc_),0],f,k1))
v,f,c=une(G_);mete('llamaC',v,f,c,'luz',None,wc=reparte('colaBe',v))
X['unas']=NE
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=NA)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'berta')
