cuerpo('pluma',g='f',mus=.5,peso=.30,pier=.35,hom=-.1,cint=.30,H=.288,piel='#f4c6a2',piel2='#c88a6a',mano=.5)
cabeza(mand=.96,nariz=.85,narizx=1.05,labio=.95,pomulo=.6)
PE,P2,P3,MA,M2,M3,CR,C2,LA,L2,TU,T2,OR,ON,RO,LE,ME,BE,B2='#d85a28','#a83c18','#ff8e48','#8a5230','#5c3420','#b57848','#fbf2e0','#dccbb0','#fff6e4','#dcc6ac','#46cec6','#23908c','#ecb440','#a8741c','#e0483a','#9af0ff','#aab2c4','#d9b98a','#b8945e'
# ---- gorro de vuelo de cuero: cascos cosidos, orejeras de borrego con correa suelta, antiparras de laton
casco(lo=.80,lat=.42,nuca=.24,vol=.012,surcos=16,col=PE)
gr=Esc(.0060);gr.elip([0,.024,.168],[.124,.146,.134],MA,k=.02)
for s in(1,-1): gr.elip([s*.100,.012,.090],[.028,.050,.070],MA,k=.03)
gr.elip([0,.105,.085],[.085,.045,.060],MA,k=.04);gr.elip([0,-.150,.090],[.102,.150,.118],M2,k=.006).resta();gr.elip([0,.018,.130],[.107,.126,.126],LA,k=.004).resta();gr.caja([0,0,-.06],[.3,.3,.075],M2,k=.004).resta()
V,T_=gr.malla(3800);N_=norm_(V,T_);Cc=np.tile(hx(MA),(len(V),1));di=np.linalg.norm((V-[0,.018,.130])/[.107,.126,.126],axis=1);Cc[di<1.035]=hx(L2);en_cabeza(V,T_,Cc,'gorroV','plas')
kt=cKDTree(V)
def peg(L,al=.002): L=np.asarray(L,float);_,i=kt.query(L);q=V[i]+N_[i]*al;q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4;return q
AC=[(*tubo(peg([[0,.024-np.cos(t)*.146,.168+np.sin(t)*.134] for t in np.linspace(.62,2.9,24)],.001),lambda t,q:np.sqrt(1/((np.cos(q)/.0045)**2+(np.sin(q)/.0115)**2)),up=lambda q:q-[0,.024,.168],m=7)[:2],M3)]
for s in(1,-1):
    AC.append((*tubo(peg([[s*(.040+.050*np.sin(t)),.024-np.cos(t)*.140,.168+np.sin(t)*.118] for t in np.linspace(.60,2.8,22)],.0005),.0032,m=5)[:2],M2))
    for x in(-.017,.017): AC.append((*tubo(peg([[x,.024-np.cos(t)*.146,.168+np.sin(t)*.134] for t in np.linspace(.66,2.8,20)],.001),.0022,m=4)[:2],CR))
cab(AC,'costurasG','tela')
# borrego asomando por el borde de la cara
e0=Esc(.006);e0.elip([0,.024,.168],[.124,.146,.134],MA,k=.02)
for s in(1,-1): e0.elip([s*.100,.012,.090],[.028,.050,.070],MA,k=.03)
RIM=[]
for a in np.radians(np.linspace(-128,128,40)):
    fs=np.linspace(-.3,1.25,160);Q=np.array([0,-.150,.090])+np.stack([np.sin(a)*np.cos(fs)*.102,np.sin(fs)*.150,np.cos(a)*np.cos(fs)*.118],1);D=e0.campo(Q);i=np.argmax(D<0);RIM.append(Q[i])
RIM=np.array(RIM);RIM[1:-1]=(RIM[:-2]+RIM[1:-1]+RIM[2:])/3;rg=np.random.default_rng(1);BO=[]
for i in range(46): p=RIM[int(i*39/45)]+rg.normal(size=3)*.003;r_=rg.uniform(.0125,.0175);v,f=elip([0,0,0],(r_,r_,r_),6,9);v=v*(1+.12*np.sin(v[:,:1]*420+i)*np.cos(v[:,2:]*400));BO.append((v+p,f,[LA,'#f0dfc4',LA][i%3]))
cab(BO,'borregoG','tela')
for s in(1,-1):
    b=np.array([s*.106,-.008,.030]);k=f'cor{s}';L=np.array([b,b+[s*.012,-.022,-.050],b+[s*.006,-.034,-.115]]);cadena(k,'head',L+O,r=.014,g=6,k=7,kf=.6,d=.88,c=2|32);v,f,c=une([(*tubo(spl(L,9),lambda t,q:np.sqrt(1/((np.cos(q)/.0035)**2+(np.sin(q)/.0105)**2)),up=(s,0,0),m=6)[:2],M2)]+([(*tubo([L[1]+[np.cos(q)*.014,-.004,np.sin(q)*.013] for q in np.linspace(0,2*PI_,5)],.0034,up=(0,1,0),m=5,cap=False)[:2],OR)] if s>0 else [(*elip(L[1]+[0,-.004,0],(.004,.004,.004),5,7),OR)]));mete('correaG',v+O,f,c,'plas',None,wc=reparte(k,v+O))
    p=np.array([s*.131,.012,.098]);R=giro(0,s*90);cab([(*torno(p,[(-.006,.030),(.004,.030),(.008,.023),(.010,0)],16,R),OR)]+tuercas(p,R,.024,5,.0035,ON,.008),'auricular','metal')
AC=[];AL=[];L=np.array([[np.sin(a)*.129,.024-np.cos(a)*.150,.205-.030*np.cos(a+PI_)] for a in np.linspace(-PI_,PI_,40)]);AC.append((*tubo(L,lambda t,q:np.sqrt(1/((np.cos(q)/.0045)**2+(np.sin(q)/.0130)**2)),up=lambda q:q*[1,1,0],m=7,cap=False)[:2],M2))
for s in(1,-1):
    p=np.array([s*.047,-.118,.249]);d=nor([s*.32,-1,.50]);Rr=alinea([0,0,1],d);AC+=[(*torno(p,[(-.026,.034),(-.014,.043),(.006,.046),(.015,.045),(.018,.038),(.011,.035)],22,Rr,cap=False),OR),(*torno(p,[(-.026,.038),(-.016,.047),(-.012,.047)],20,Rr),M2)]+[(*elip(p+Rr@np.array([np.sin(a)*.044,np.cos(a)*.044,.0115]),.0045,5,6),ON) for a in np.arange(8)*PI_/4];AL+=[(*torno(p,[(.008,.036),(.015,.027),(.018,.0)],20,Rr),LE),(*tubo([p+Rr@np.array([-.020,.004,.018]),p+Rr@np.array([-.010,.017,.018])],.0042,m=5)[:2],'#ffffff'),(*tubo([p+Rr@np.array([-.010,-.004,.019]),p+Rr@np.array([-.002,.008,.0195])],.0030,m=5)[:2],'#ffffff')]
AC.append((*tubo([[-.014,-.136,.252],[0,-.140,.256],[.014,-.136,.252]],.0080,m=8)[:2],ON));cab(AC,'antip','metal');cab(AL,'lentesA','brillo')
cab([pluma1([-.112,.030,.205],[-.45,.35,.9],[-.9,-.3,.1],.165,.020,TU,pt=CR,curva=.12,m=9),pluma1([-.110,.044,.200],[-.35,.65,.75],[-.9,-.2,.1],.130,.017,CR,pt=RO,curva=.14,m=8),(*elip([-.114,.034,.205],(.010,.013,.013),7,10),OR)],'plumasG','tela')
# ---- flequillo pelirrojo revuelto y trenza larga con lazo y pluma
for i,(a0,a1,u1,w_) in enumerate(((-4,-30,.50,.030),(4,-12,.585,.028),(8,14,.55,.030),(12,36,.45,.032),(-10,-50,.37,.030),(16,54,.35,.030),(18,64,.17,.024),(-14,-63,.19,.024))): gordo([sobre(a0*.8,.84,.02),sobre(a0+(a1-a0)*.35,.76,.11),sobre(a0+(a1-a0)*.7,.66,.19),sobre(a1,u1+.04,.17),sobre(a1*1.04,u1-.07,.17)],w_,.018,col=[PE,P2,PE,P3][i%4],pt=P3 if i%4!=3 else PE,g0=.55,g1=.95,n=11,punta=.2)
L=np.array([[.01,.100,.055],[.020,.150,.000],[.045,.170,-.090],[.070,.165,-.200],[.085,.150,-.310],[.090,.140,-.420],[.085,.140,-.500]]);trenza('tz',L,.031,PE,nud=17,g=5,k=7,d=.88);Q=spl(L,30);d=nor(Q[27]-Q[25]);k='tz';G_=[(*torno(Q[26],[(-.010,.024),(-.008,.029),(.008,.029),(.010,.024)],12,alinea([0,0,1],d)),TU)]
for s in(1,-1): G_+=[(*tubo(spl([Q[26],Q[26]+[s*.040,.026,.030],Q[26]+[s*.062,.028,.004],Q[26]+[s*.030,.028,-.010],Q[26]],12),.0085,up=(0,1,0),m=6)[:2],TU),(*tubo([Q[26]+[0,.02,0],Q[26]+[s*.022,.034,-.040],Q[26]+[s*.030,.036,-.080]],lambda t,q:.0085,up=(0,1,0),m=6)[:2],T2)]
G_+=[(*tubo([Q[28],Q[29],Q[29]+[.0,0,-.045],Q[29]+[-.012,.01,-.090]],lambda t,q:.032*np.sin(PI_*np.clip(t*.8+.15,0,1))**.7+.0008,m=9)[:2],P3)];v,f,c=une(G_);mete('lazoT',v+O,f,c,'tela',None,wc=reparte('tz',v+O))
# ---- camisa, cazadora de borrego con cremallera, parches, charreteras y bolsillos
yn=bon('neck01')[1]
chq=lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.35,c_manga(c,1.72),Q[:,2]-Z(.12)),c_cuello(Q,-.004)),c_abre(Q,c,lambda z:.034+.050*suave((z-.55)/.4)))
CM=top(CR,z0=.02,manga=1.0,cuello=.004,off=.009,arr=.7,dec=.6,sub=0,nom='camisa',oculta=[chq]);botonera(CM,(.80,.68,.56,.44,.32,.20),(0,),r=.0072,col=OR)
CH=prenda('cazadora',chq,lambda Q,c:.026+.014*np.exp(-((c['z']-.25)/.2)**2)+.008*(bw(c)>.5),MA,suav=14,dec=.42,sub=1,borde=.018,forro=L2,mat='plas',gl=.16,pliegues=arruga(1.15),sim=dict(frames=16,sobra=.05,rig=11))
def borreg(L,r,n,hueso,s_=0,cier=True):
    rg=np.random.default_rng(s_);Q=spl(np.concatenate([L,L[:1]]) if cier else L,n+1);G=[]
    for i in range(n): r_=r*rg.uniform(.85,1.2);v,f=elip([0,0,0],(r_,r_,r_*.95),6,9);v=v*(1+.13*np.sin(v[:,:1]*330+i)*np.cos(v[:,2:]*310+i));G.append((v+Q[i]+rg.normal(size=3)*r*.18,f,[LA,'#f0dfc4',LA,CR][i%4]))
    fijo(G,hueso,'borrego','tela')
[filo(CH,l_,.0072,M2,alto=.012,mat='plas',nom='ribCh') for l_ in CH.lz]
for dz,rr,s_ in((0,.027,1),(.024,.022,2)): borreg([[np.sin(a)*(.104+dz*.1),yn+.010-np.cos(a)*(.092+dz*.1),Z(1.09)+dz+.030*np.cos(a+PI_)] for a in np.linspace(.42,2*PI_-.42,16)],rr,26-4*s_+4,'spine01',s_,cier=False)
for s in(1,-1): borreg([frente(z,s*np.interp(z,[.55,.78,.98],[.066,.092,.088]),.058) for z in(1.0,.92,.84,.76,.68)],.023,9,'spine01',5+(s>0),cier=False)
e_=elipse(.13,.052);borreg([e_(a) for a in np.linspace(.35,2*PI_-.35,22)],.0215,34,'spine05',7,cier=False)
for s in 'LR':
    fn=rama(s,'b');d=nor(fn(1.75)-fn(1.6));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);borreg([fn(1.70)+(x*np.cos(q)+y*np.sin(q))*.044 for q in np.linspace(0,2*PI_,9)[:-1]],.0195,13,{'lowerarm01.'+s:1},9)
    sg=1 if s=='L' else -1;c=fn(.04)+np.array([-sg*.030,0,.052]);v,f=caja(c,(.052,.021,.006),giro(0,sg*16),.3);fijo([(v,f,M3),(*elip(c+[-sg*.040,0,.018],(.009,.009,.006),6,9),OR)]+[(*caja(c+np.array([sg*(.018-.014*i),0,.004]),(.0035,.0165,.007),giro(0,sg*16),.2),OR) for i in range(2)],{'spine01':.4,'upperarm01.'+s:.6},'charretera','plas')
    p=fn(1.0)+[0,.052,0];fijo([(*elip(p,(.030,.014,.042),8,14),M3)],{'lowerarm01.'+s:.5,'upperarm01.'+s:.5},'codera','plas')
for s in(1,-1): bolsillo(CH,s*.118,.34,.046,.044,M3,M2,solapa=MA,boton_=OR);costura(CH,[frente(z,s*.060,.06) for z in(.62,.5,.38,.26,.16)],.0040,OR,alto=.007,mat='metal',nom='cremallera')
emblema(CH,.76,-.142,[(0,-.012),(.012,.004),(.040,.016),(.026,-.002),(.030,-.008),(.016,-.010),(0,-.024),(-.016,-.010),(-.030,-.008),(-.026,-.002),(-.040,.016),(-.012,.004)],OR,mat='metal',nom='alas');emblema(CH,.62,0,[(np.sin(a)*.066,np.cos(a)*.066) for a in np.arange(20)*2*PI_/20],TU,atras=True,nom='parcheE',canto=OR);emblema(CH,.62,0,[(-.050,-.006),(-.018,.018),(0,.004),(.018,.018),(.050,-.006),(.020,.002),(0,-.026),(-.020,.002)],CR,atras=True,nom='gaviota',alza=.014)
# fular turquesa con dos puntas al viento
ribete([[np.sin(a)*.080,yn-.008-np.cos(a)*.084,Z(1.15)+.010*np.sin(a*2)-.012*np.cos(a)] for a in np.linspace(0,2*PI_,24,endpoint=False)],.025,TU,m=8,cier=True,nom='fular',alto=.032,pat=lambda t,a,v:np.where((np.sin(a*3+t*50)>.72)[:,None],hx(T2),hx(TU)));q=np.array([.055,yn+.062,Z(1.12)])
for i,(dx,l_) in enumerate(((.06,.40),(.13,.32))): cinta(f'ful{i}','spine01',[q,q+[dx*.5,.070,-.030],q+[dx*.9,.120,-l_*.45],q+[dx,.145,-l_]],.030,TU,th=.18,seg=4,g=3,k=5,up=(1,.3,0),pt=CR,c=2|64,nn=13)
# ---- bandolera de cartera con cartas, brujula, avion de papel
correa((CM,CH),[frente(1.02,.105,.04),frente(.80,.085,.05),frente(.55,.0,.05),frente(.30,-.105,.05),[-.195,cw0+.02,Z(.10)],espalda(.30,-.10,.05),espalda(.62,.0,.05),espalda(.90,.085,.05),[.112,cw0+.02,Z(1.08)]],.0060,M2,alto=.0150,alza=.007,nom='correaB')
q=np.array([-.232,cw0+.012,Z(.10)-.115]);cadena('car','pelvis',np.array([[-.205,cw0+.01,Z(.12)],q,q+[-.010,0,-.075]]),r=.05,g=6,k=9,kf=.6,d=.85,c=64);R=giro(0,5);L=[(*caja(q,(.030,.088,.062),R,.2),M3),(*caja(q+[-.009,0,.022],(.026,.092,.044),R,.2),MA),(*caja(q+[-.037,0,-.016],(.004,.017,.013),R,.2),OR)]+[(*caja(q+np.array([.004+.010*i,-.020+.022*i,.066+.007*i]),(.0025,.052,.032),giro(4*i-4,5),.0),[CR,'#ffe4d0',CR][i]) for i in range(3)]+[(*elip(q+[-.0015,-.020,.078],(.0040,.008,.008),6,9),RO)]+[(*tubo([q+[-.030,s*.060,.062],q+[-.036,s*.060,.0],q+[-.030,s*.060,-.060]],lambda t,qq:np.sqrt(1/((np.cos(qq)/.003)**2+(np.sin(qq)/.010)**2)),up=(1,0,0),m=6)[:2],M2) for s in(1,-1)];v,f,c=une(L);mete('cartera',v,f,c,'plas',None,wc=reparte('car',v))
PT=pant(CR,z1=.17,t1=1.42,off=.012,ancho=(.55,.42,.034),sim=dict(frames=14,sobra=.04,rig=11),nom='breeches',dec=.46,sub=1,arr=1.0,zonas=[(lambda Q,c:np.where((np.abs(Q[:,0])<np.where(Q[:,0]>0,bon('lowerleg01.L')[0],bon('lowerleg01.L')[0])-.012)&(pz(c)>.35)&(pz(c)<1.3),.02,-.02),BE)])
cinto(.13,M2,off=.036,alto=.022,g=.007,heb=(.030,.023),heb_col=OR,trab=M3,tach=(OR) if 0 else None)
q=elipse(.10,.060)(.62);fijo([(*torno(q+[0,-.004,-.030],[(-.006,.026),(.006,.027),(.010,.022)],20,giro(82,0,20)),OR),(*torno(q+[0,-.004,-.030],[(.007,.0215),(.0085,.0)],18,giro(82,0,20)),CR),(*tubo([q+[-.010,-.015,-.042],q+[.0,-.016,-.030]],lambda t,qq:.0035*(.4+t),m=5)[:2],ME),(*tubo([q+[.010,-.015,-.018],q+[.0,-.016,-.030]],lambda t,qq:.0035*(.4+t),m=5)[:2],RO),(*tubo([q+[0,-.004,-.004],q+[0,.0,.016]],.0040,m=5)[:2],OR)],'spine05','brujula','brillo')
q=elipse(.10,.062)(-.55);Ra=giro(10,-24,30);av=[(np.array([[0,-.052,0],[-.034,.036,.006],[-.004,.036,.004],[0,.036,-.016],[.004,.036,.004],[.034,.036,.006]])@Ra.T+q+[0,-.008,-.012],[(0,1,2),(0,2,3),(0,3,4),(0,4,5)],CR)];av.append((av[0][0]+[0,.0015,-.0015],[f[::-1] for f in av[0][1]],C2));fijo(av,'spine05','avionP','tela')
# ---- alas de planeador plegadas a la espalda: mochila de cuero, costillas de laton y lona
b=espalda(.60,0,.066);L=[(*caja(b+[0,.018,-.01],(.082,.034,.100),None,.25),M3),(*caja(b+[0,.040,.030],(.076,.020,.050),None,.25),MA),(*tubo([b+[-.060,.050,.115],b+[.060,.050,.115]],.0265,m=12)[:2],TU)]+[(*tubo([b+[x,.050,.115]+np.array([0,np.cos(z)*.0285,np.sin(z)*.0285]) for z in np.linspace(0,2*PI_,15)],.0045,up=(1,0,0),m=6,cap=False)[:2],M2) for x in(-.038,.038)]+[(*caja(b+[x,.061,.004],(.009,.004,.012),None,.2),OR) for x in(-.040,.040)];fijo(L,'spine02','mochilaV','plas')
for s in(1,-1):
    k=f'pla{s}';p0=b+[s*.070,.030,.070];kk=np.array([p0,p0+[s*.080,.040,-.110],p0+[s*.105,.055,-.260],p0+[s*.090,.055,-.400]]);cadena(k,'spine02',kk,r=.03,g=2,k=12,kf=.6,d=.86,c=0);G_=[];pts=[]
    for j,(ax,az,l_) in enumerate(((.95,.35,.20),(.80,-.35,.30),(.55,-.80,.38),(.24,-.97,.42),(-.05,-1.,.40))):
        d=nor([s*ax,.22,az]);T5=np.linspace(0,1,7);L5=np.array([p0+d*l_*t+np.array([0,.030*np.sin(PI_*t),-.020*t*t]) for t in T5]);pts.append(L5);G_.append((*tubo(L5,lambda t,q:.0062*(1-.45*t),m=6)[:2],OR));G_.append((*elip(L5[-1],.0085,6,8),ON))
    for j in range(4):
        A5,B5=pts[j],pts[j+1];W5=[];us=np.linspace(0,1,5)
        for u_ in us: W5.append(A5*(1-u_)+B5*u_+np.outer(np.sin(PI_*u_)*np.linspace(0,1,7)**2,[0,.012,0])-np.outer(np.sin(PI_*u_)*np.linspace(0,1,7)**6*.045,nor(A5[-1]+B5[-1]-2*p0)))
        W5=np.concatenate(W5);F5=[(i*7+q_,i*7+q_+1,(i+1)*7+q_+1,(i+1)*7+q_) for i in range(4) for q_ in range(6)];t5=np.tile(np.linspace(0,1,7),5);C5=np.where((t5>.80)[:,None],hx(TU),hx(CR if j%2 else BE));m5=len(W5);n5=normales(W5,F5);G_.append((np.concatenate([W5+n5*.0015,W5-n5*.0015]),F5+[tuple(i+m5 for i in f[::-1]) for f in F5],np.concatenate([C5,C5*.9])))
    G_.append((*elip(p0,(.018,.018,.018),8,12),OR));v,f,c=une(G_);mete('planeador',v,f,c,'tela',None,wc=reparte(k,v))
# ---- guantes de vuelo, botas altas con cordones, vuelta de borrego y hebillas
funda2('b',1.80,9,.0055,M3,nom='guanteV',suav=2,sub=0,dec=.6,mat='plas',gl=.2)
funda2('p',1.30,1.98,.017,MA,nom='botaV',sub=1,dec=.48,arr=1.0,gl=.24,mat='plas',alto_=(M3,.0095,.022,'plas'))
for s in 'LR':
    r=rama(s,'p');sg=1 if s=='L' else -1;d=nor(r(1.3)-r(1.5));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);borreg([r(1.30)+(x*np.cos(q)+y*np.sin(q))*.071 for q in np.linspace(0,2*PI_,11)[:-1]],.0185,18,{'lowerleg01.'+s:1},11)
    Z_=[]
    for i,t_ in enumerate(np.linspace(1.42,1.90,7)): p=r(t_)+[0,-.071+.018*(t_-1.4)-.006,0];Z_+=[(*tubo([p+[-.018,.004,.012],p+[0,-.003,0],p+[.018,.004,-.012]],.0036,m=5)[:2],CR),(*tubo([p+[.018,.004,.012],p+[0,-.004,0],p+[-.018,.004,-.012]],.0036,m=5)[:2],CR)]+[(*elip(p+[q_*.019,.005,.012],(.0046,.004,.0046),5,7),OR) for q_ in(1,-1)]
    fijo(Z_,{'lowerleg01.'+s:1},'cordonesB','tela')
aro('p',1.90,.026,.0075,M2,alto=.014,mat='plas')
calza(MA,'#2e1c14',punta=M3,talon=M2,vira=OR,cordon=CR,cana=.050,alto=.032,ancho=1.06,ojal=OR)
termina();caraw(ojo=('#1a5a4a','#34b48a','#d0ffdc'),ceja='#a8441f',cg=.020,ct=.05,ca=.02,labio='#c4544e',labio2='#e08478',pecas=9,rubor=.42,bs='sonrisa',bw=.115,pest=1.0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'pluma')
