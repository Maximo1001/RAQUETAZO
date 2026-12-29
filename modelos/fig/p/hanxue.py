cuerpo('hanxue',g='f',edad=.62,mus=.40,peso=.16,pier=.55,hom=-.05,cint=.45,H=.276,piel='#f4dccc',piel2='#c29a94',mano=.35)
cabeza(mand=.95,nariz=.95,labio=.85,menton=1.03,pomulo=.95,moflete=.93)
PE,P2,P3,RO,R2,NE,N2,BL,B2,B3,OR,ON,JA,O3='#eceaf4','#c4c4da','#ffffff','#d2263a','#8e1628','#242036','#403a56','#fdfaf8','#d8d4e6','#b4aecb','#ecb84a','#a07428','#58c8a0','#ffe6a0'
yn=bon('neck01')[1]
# ---- pelo de plata: recogido tirante, dos aros altos trenzados, horquilla con borlas y melena que acaba en negro como la cola de la grulla
casco(lo=.84,lat=.44,nuca=.16,vol=.055,surcos=24,col=PE,peina=1.)
for s in(1,-1):
    for a,u1,w_ in((8,.70,.026),(24,.60,.028),(42,.48,.028)): gordo([sobre(s*a*.7,.92,.05),sobre(s*(a+6),.80,.12),sobre(s*(a+22),u1+.06,.13),sobre(s*(a+46),u1-.02,.115),sobre(s*(a+70),u1+.0,.10)],w_,.015,col=PE if a!=24 else P2,pt=P2,g0=.6,g1=.95,n=11,punta=.7)
    k=f'pa{s}';b=sobre(s*66,.44,.12);LK=[b,b+[s*.014,-.022,-.10],b+[s*.002,-.034,-.21],b+[s*.018,-.040,-.33]];cadena(k,'head',np.array(LK)+O,r=.016,g=5,k=7,kf=.6,d=.9,c=1|2|32);gordo([sobre(s*52,.74,.11),sobre(s*62,.58,.14)]+LK,.021,.013,col=PE,pt=NE,g0=.80,g1=.90,n=15,cad=k,punta=.3)
    b0=np.array([s*.034,.030,1.00*HC]);T_=np.linspace(-.35,PI_+.35,16);C_=np.array([b0+[s*(.018+.030*np.sin(t)),0,.052+.0*t]+np.array([s*np.cos(t)*-.026,.0,np.sin(t)*.046]) for t in T_]);
    for ph,c_ in((0,PE),(PI_,P2)): cab([(*tubo(np.array([p+np.array([np.sin(i*1.05+ph)*.0085,np.cos(i*1.05+ph)*.0085,0]) for i,p in enumerate(C_)]),.0115,m=8)[:2],c_)],'aroPelo','pelo')
cab([(*torno([0,.030,1.005*HC],[(-.012,.040),(-.002,.052),(.012,.050),(.020,.040)],22),RO),(*tubo([[np.cos(t)*.0525,.030+np.sin(t)*.0525,1.005*HC+.001] for t in np.linspace(0,2*PI_,31)],.0044,up=(0,0,1),m=6,cap=False)[:2],OR)],'cintaM','tela')
hz=1.10*HC;AC=[(*tubo([[-.150,.022,hz-.006],[.150,.030,hz+.012]],.0050,m=7)[:2],OR),(*elip([-.154,.022,hz-.006],(.0115,)*3,8,11),JA),(*elip([.153,.030,hz+.012],(.008,)*3,7,10),OR)]
# grulla de oro posada en la horquilla
gq=np.array([-.016,-.014,1.045*HC]);AC+=[(*elip(gq,(.026,.012,.014),8,12,giro(0,14)),O3),(*tubo(spl([gq+[.020,0,.006],gq+[.036,-.002,.024],gq+[.030,-.004,.046],gq+[.042,-.006,.056]],10),lambda t,q:.0058*(1-t*.35),m=7)[:2],O3),(*tubo([gq+[.042,-.006,.056],gq+[.066,-.008,.050]],lambda t,q:.0040*(1-t)+.0005,m=6)[:2],NE),(*elip(gq+[.039,-.007,.062],(.0055,.005,.0045),6,8),RO)]+[pluma1(gq+[-.006+.006*j,-.006,.006],[-.75+.32*j,-.3,.75],[0,-1,.2],.062-.006*j,.0115,OR if j%2 else O3,pt=NE,curva=.05,m=6) for j in range(4)];cab(AC,'horquilla','metal')
for s in(1,-1):
    p=np.array([s*.140,.024+.004*s,hz+.003*s]);k=f'bo{s}';L=np.array([p,p+[s*.004,-.003,-.050],p+[s*.004,-.005,-.115]]);cadena(k,'head',L+O,r=.012,g=5,k=6,kf=.5,d=.88,c=1);v,f,c=une([(*tubo(L,.0024,m=4)[:2],RO),(*elip(L[1],(.0085,)*3,7,10),JA),(*torno(L[2],[(.006,.0),(.004,.0075),(-.004,.0085),(-.008,.006)],10),OR),(*tubo([L[2]+[0,0,-.006],L[2]+[0,0,-.075]],lambda t,q:.0072+.0062*t,m=10)[:2],RO)]);mete('borlaH',v+O,f,c,'tela',None,wc=reparte(k,v+O));p=sobre(s*90,.27,.02)+[s*.010,0,-.004];cab([(*tubo([p,p+[0,0,-.022]],.0020,m=4)[:2],OR),(*elip(p+[0,-.001,-.032],(.0085,.0085,.012),8,10),JA)],'pendJ','brillo')
melena2((132,146,160,174,188,202,216,228),(PE,P2,PE,P3),(.52,.60,.66,.70,.70,.66,.60,.52),'me',w=.034,th=.017,u0=.26,sal=.10,pt=NE,abre=.05,ond=.010,seg=5,n=18,g=4.5,g0=.74,s=2)
# ---- tunica cruzada blanca con cuello alto, vivos rojos y botones de lazo, bordado de grullas de papel
def pl_(Q,c): return np.where(bw(c)>.4,-1,.0062-np.abs((Q[:,0]-np.interp(Q[:,2],[Z(.0),Z(.55),Z(.86),Z(1.05)],[-.098,-.085,-.050,.010]))*(1.)))*np.where(Q[:,1]<cw0,1,-1)-.0*Q[:,0]
TU=top(BL,z0=.10,manga=1.08,cuello=-.026,off=.017,arr=.8,dec=.42,sub=1,nom='tunica',sim=dict(frames=14,sobra=.035,rig=11),ribc=(RO,.0075,.015));costura(TU,[frente(.99,.006,.03),frente(.94,-.026,.03),frente(.84,-.058,.03),frente(.60,-.082,.03),frente(.34,-.094,.03),frente(.12,-.100,.03)],.0056,RO,alto=.011,nom='vivo',n=36)
for z,x in((.985,-.004),(.86,-.054),(.70,-.075),(.54,-.085),(.38,-.092)):
    p,n_,_=sobre_prenda(TU,frente(z,x,.03));n_=nor(n_);sd=nor(np.cross([0,0,1],n_));cose(TU,[(*tubo(spl([p+n_*.007,p+n_*.009+sd*k*.018+[0,0,.007],p+n_*.007+sd*k*.034,p+n_*.009+sd*k*.018+[0,0,-.007],p+n_*.007],11),.0038,m=6)[:2],NE) for k in(1,-1)]+[(*elip(p+n_*.013,(.0085,.0085,.0085),7,10),RO)],nom='alamarH',mat='tela',ref=p)
def gru(t_): return [(0,-.020*t_),(.012*t_,-.006*t_),(.050*t_,.012*t_),(.020*t_,.016*t_),(.006*t_,.040*t_),(0,.014*t_),(-.016*t_,.030*t_),(-.030*t_,.026*t_),(-.018*t_,.018*t_),(-.044*t_,-.002*t_),(-.012*t_,-.006*t_)]
for z,x,t_,at,c_ in((.60,.105,.85,False,RO),(.40,.085,.60,False,OR),(.68,0,1.9,True,RO),(.44,.085,.8,True,NE),(.42,-.085,.8,True,OR)): emblema(TU,z,x,gru(t_),c_,atras=at,mat='tela',nom='grulla',alza=.005)
# ---- mangas larguisimas en degradado a negro con flecos de plumas, puno interior rojo
mk=lambda t,u,v:np.where((t>.86)[:,None],hx(NE),np.where((t>.80)[:,None],hx(RO),np.where((t>.62)[:,None],mix(hx(BL),hx(B3),suave((t-.62)/.18)),hx(BL))))
aro('b',1.06,.020,.0080,RO,alto=.014);mangaG(mk,t0=1.02,t1=1.82,r0=.056,r1=.062,cae=.36,forro=RO,canto=NE,k=6,g=5,filas=12,m=28);funda2('b',1.20,1.99,.007,NE,nom='brazal',suav=2,sub=0,dec=.7);aro('b',1.96,.009,.0062,OR,alto=.012,mat='metal')
for s in 'LR':
    kn=f'mg{s}';fn=rama(s,'b');e=nor(fn(1.82)-fn(1.02));q=nor(np.array([0,0,-1.])-e*(-e[2]));y=np.cross(e,q);c=fn(1.82);G_=[]
    for i in range(22):
        a=.25*PI_+1.5*PI_*i/21;d=(1-np.cos(a))/2;p=c+q*(-np.cos(a)*.062+.36*d**1.4)+y*np.sin(a)*(.062*(1-.28*d))+e*(.055*d-.012*(1-d));o=nor(q*(-np.cos(a))+y*np.sin(a)*.8);G_.append(pluma1(p-e*.012,e*.62+q*(.35+.65*d)+o*.25,y*np.sign(np.sin(a)+1e-6)+o*.3,.062+.045*d,.0125+.004*d,[NE,N2,NE][i%3],pt=BL if i%4==0 else None,curva=.05,m=6))
    v,f,c_=une(G_);u=((v-c)@q-.062)/.36;w1=reparte(kn,v);w=[tuple([(kn,-1,1.-h_)]+[(a_,b_,k_*h_) for a_,b_,k_ in w0]) if h_>0 else ((kn,-1,1.),) for h_,w0 in zip(np.clip((u+.05)/.35,0,1),w1)];mete('plumasM',v,f,c_,'pelo',None,wc=w)
# ---- hombrera de ala de grulla en el hombro izquierdo con broche lacado
sh=bon('upperarm01.L');c=sh+[-.026,.0,.062];L=[]
for fl_,(n_,l_,w_,col,pt_,dz) in enumerate(((11,.250,.026,BL,NE,-.010),(10,.185,.026,BL,B3,.006),(9,.120,.024,B2,BL,.018))):
    for i in range(n_): t=-1.35+2.7*i/(n_-1);d=nor([.95*np.cos(t*.72)+.25,np.sin(t)*.95,-.26+.12*np.cos(t)]);L.append(pluma1(c+[-.01+.0*t,np.sin(t)*.052,dz],d,[.45,np.sin(t)*.5,1],l_*(1-.10*abs(t)),w_,col,pt=pt_,tp=.66,curva=.42,m=8))
fijo(L,{'upperarm01.L':.75,'spine01':.25},'alaH','pelo');fijo([(*elip(c+[.004,0,.026],(.044,.058,.024),9,14),RO),(*tubo([c+[.004+np.cos(t)*.043,np.sin(t)*.057,.024] for t in np.linspace(0,2*PI_,31)],.0055,up=(0,0,1),m=6,cap=False)[:2],OR),(*elip(c+[.006,0,.046],(.016,.018,.010),7,10),JA)],{'upperarm01.L':.45,'spine01':.55},'brocheH','brillo')
# ---- faja roja con cordon y medallon de jade, dos bandas largas; tunica larga con cenefa y orla de olas
[cinto(z_,c_,off=.032,alto=.0140,g=.0085) for z_,c_ in((.17,RO),(.24,R2),(.31,RO))];e_=elipse(.24,.050);fijo([(*tubo([e_(a)+np.array([np.sin(a),-np.cos(a),0])*.005*np.cos(a*20+j*PI_)+[0,0,.0070*np.sin(a*20+j*PI_)] for a in np.linspace(0,2*PI_,101)],.0054,up=(0,0,1),m=5,cap=False)[:2],[OR,NE][j]) for j in(0,1)],'spine05','cordonF','tela')
q=e_(.30)+[0,-.010,0];fijo([(*torno(q,[(-.005,.0),(-.004,.026),(.003,.027),(.007,.020),(.008,.009),(.006,.0)],22,giro(82,0,16)),JA),(*tubo([q+giro(82,0,16)@np.array([np.cos(z)*.0275,np.sin(z)*.0275,0]) for z in np.linspace(0,2*PI_,27)],.0040,up=(0,1,0),m=6,cap=False)[:2],OR)],'spine05','medallon','brillo')
k='bof';L=np.array([q+[0,-.006,-.026],q+[.004,-.026,-.12],q+[.008,-.040,-.23]]);cinta(k,'pelvis',L,.0052,OR,th=1.,seg=2,g=6,k=6,c=64,nn=7);v,f,c=une([(*elip(L[-1],(.011,)*3,7,10),JA),(*tubo([L[-1]+[0,0,-.008],L[-1]+[0,-.004,-.085]],lambda t,qq:.0085+.0080*t,m=10)[:2],RO)]);mete('borlaF',v,f,c,'tela',None,wc=reparte(k,v))
def fb(t,a,v): ol=t+.013*np.abs(np.sin(np.degrees(a)*.157))*1.6;return np.where((t>.962)[:,None],hx(OR),np.where((ol>.86)[:,None],hx(NE),np.where((ol>.815)[:,None],hx(RO),np.where(((t>.20)&(np.abs(((np.degrees(a)%360/30)%1)-.5)<.040))[:,None],hx(B2),hx(BL)))))
falda(.12,.94,.12,fb,ang=(26,334),off=.026,nc=12,seg=4,n='fal',filas=46,forro=RO,r=.04,nt=26,tabla=.006)
falda(.12,.90,.06,lambda t,a,v:np.where((t>.95)[:,None]|(np.abs(np.degrees(a))>24)[:,None],hx(RO),np.where((t+.014*np.sin(a*46)>.80)[:,None],hx(NE),hx(BL))),ang=(-28,28),off=.040,nc=5,seg=4,n='del',filas=34,nt=10,forro=RO,r=.045);A_=[]
for z_,x_,t_,c_ in((.26,-8,.95,RO),(.42,7,1.15,NE),(.58,-5,.9,OR)): q,n_=enfal('del',x_,Z(.12)-z_,.004);R=alinea([0,0,1],n_);v,f=placa(np.zeros(3),gru(t_),.003);A_.append((v@np.array([[1,0,0],[0,0,1],[0,-1,0]],float).T@np.array([[1,0,0],[0,1,0],[0,0,1.]])@R.T*1.0+q,f,c_))
cosef('del',A_,'grullasD','tela')
for i,(a0,l_,c_) in enumerate(((58,.66,RO),(72,.54,R2))): falda(.16,l_,.11,(lambda c_:lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((t>.86)[:,None],hx(NE),hx(c_))))(c_),ang=(-a0-9,-a0+9),off=.046+.006*i,nc=3,seg=3,n=f'ban{i}',filas=18,nt=3,forro=R2,r=.045)
pant(B2,z1=.12,t1=1.62,off=.012,ancho=(.8,.6,.022),sim=None,arr=1.0,dec=.6,sub=0,nom='bombacho')
funda2('p',1.55,2.0,.012,NE,nom='polaina',suav=2,sub=0,dec=.7,arr=.5,alto_=(RO,.0080,.016,'tela'))
for s in 'LR': r=rama(s,'p');fijo([(*tubo([r(t_)+np.array([np.sin(a+x0)*.056,-np.cos(a+x0)*.058,.026*(a/PI_-1)]) for a in np.linspace(0,2*PI_,21)],.0040,m=5)[:2],RO) for t_,x0 in((1.70,0),(1.84,2))],{'lowerleg01.'+s:1},'cintaP','tela')
calza(NE,BL,punta=NE,talon=NE,vira=RO,cordon=None,cana=.022,alto=.022,ancho=.92,afila=.35,mat='tela')
def mk2(k,po,**q): return [po([(np.sin(t)*.026,.672+np.cos(t)*.034) for t in np.linspace(0,2*PI_,15)[:-1]],'#d2263a',.95)] if k else None
termina();caraw(ojo=('#5a1a24','#b84048','#ffd0b8'),ceja='#b0aec6',cg=.017,ct=.07,ca=.03,cy=.545,labio='#b83244',labio2='#d8606a',parpado='#d85a64',ab=.80,pest=1.1,rubor=.20,rub='#e8707a',bs='sonrisa',bw=.095,arrugas=1.25,pliegue='#d0a498',linea='#c8988c',marcas=mk2)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'hanxue')
