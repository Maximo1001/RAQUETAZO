cuerpo('tintero',g='m',mus=.62,peso=.48,pier=.05,hom=.45,cint=.15,H=.318,piel='#cf5476',piel2='#93305a',mano=.65,baj=.056)
RS,RC,RD,RN,PI,AZ,AO,OR,ON,CR,RO,CU,CO,NE='#cf5476','#ee8a9c','#a03866','#6e2450','#f8c0c4','#243a72','#182850','#f0b838','#b87a1c','#fbf3e4','#d6323a','#6e4428','#42261a','#211c2e'
H_=HC/.318;E3=lambda *a:np.array(a,float)*H_;X['sup']=lambda a,u,f=True:np.stack(np.broadcast_arrays(.36*np.sin(a),-.36*np.cos(a),u),-1)
# ---- cabeza: manto grande echado atras, cuencas, arcos y mejillas
e=Esc(.0055);e.elip(E3(0,.055,.230),E3(.128,.150,.130),RS,k=.03).elip(E3(0,.115,.200),E3(.108,.115,.110),RD,k=.05).elip(E3(0,-.020,.125),E3(.098,.096,.080),RS,k=.04)
for s in(1,-1): e.elip(E3(s*.066,-.078,.180),E3(.046,.044,.046),RS,k=.022).cap([E3(s*.022,-.126,.205),E3(s*.062,-.122,.224),E3(s*.106,-.080,.214)],[.012*H_,.017*H_,.010*H_],RD,k=.014).elip(E3(s*.078,-.060,.110),E3(.036,.042,.030),RC,k=.025).cap([E3(s*.105,.02,.150),E3(s*.142,.0,.128),E3(s*.152,-.012,.110)],[.020*H_,.017*H_,.019*H_],RD,k=.02);e.elip(E3(s*.157,-.018,.102),E3(.010,.012,.010),RN,k=.004).resta();e.elip(E3(s*.066,-.112,.182),E3(.028,.028,.026),RD,k=.010).resta()
e.elip(E3(0,-.095,.095),E3(.080,.040,.034),RC,k=.03)
V,Tc0=e.malla(4600);N=norm_(V,Tc0);C=e.colores(V,.016)
rg=np.random.default_rng(4);mo=[nor(rg.normal(size=3)*[1,1,.8]+[0,.4,.8]) for _ in range(26)];ce=E3(0,.055,.215);u_=nor(V-ce) if 0 else (V-ce)/np.linalg.norm(V-ce,axis=1,keepdims=True);Z_=[(lambda v,m=m,r=r:r-np.linalg.norm((v-ce)/np.linalg.norm(v-ce,axis=1,keepdims=True)-m,axis=1),k_) for m,r,k_ in[(m,rg.uniform(.07,.17),[RD,RC,RD][i%3]) for i,m in enumerate(mo)]]
C0_=C;Vz,Tz,Cz,_=zonas_(V,Tc0,lambda v:e.colores(v,.016),Z_);en_cabeza(Vz,Tz,Cz,'craneo')
en_cabeza(*[ (a,b,'#ffffff') for a,b in[Esc(.006).elip(E3(0,-.1,.1),.004).malla(20)]][0],'nada') if 0 else None
gestos(man=E3(0,-.010,.115),par=E3(0,-.094,.182))
ojo3(E3(-.066,-.094,.182),.034*H_,(-.42,-1,.04),'#fff0b0','#e8a01c','#ffd84a',tam=.72,parp=RD,parp2=RS,ceja=18,lad=-1,sube=.36,baja=.62)
# pupila horizontal de pulpo
p=E3(-.066,-.094,.182);d=nor((-.42,-1,.04));cab([(*caja(p+d*.0338*H_,(.017*H_,.0016,.0056*H_),giro(0,0,np.degrees(np.arctan2(-.42,1))),.4),'#1a1020')],'pupila','brillo')
# parche de cuero con costuras y estrella, y su correa
c=E3(.068,-.098,.182);R=giro(-4,0,24);cab([(*placa(c+[0,-.022,0],[(-.040,.020),(-.020,.036),(.018,.038),(.042,.024),(.040,-.012),(.018,-.040),(-.012,-.042),(-.036,-.018)],.016,R),NE),(*placa(c+R@np.array([0,-.032,0]),estrella(.018,.42,4),.005,R),'#e8ecf6')]+[(*elip(c+R@np.array([x,-.0305,z]),.0032,4,6),OR) for x,z in((-.030,.014),(0,.031),(.031,.018),(.026,-.018),(0,-.034),(-.026,-.016))],'parche','plas')
Lk=np.array([c+R@np.array([-.034,-.026,.018]),E3(-.004,-.108,.262),E3(-.085,-.050,.318),E3(-.132,.055,.300),E3(-.110,.165,.235),E3(0,.218,.185),E3(.105,.165,.150),E3(.128,.05,.150),E3(.112,-.050,.166),c+R@np.array([.040,-.022,.0])]);Lk=spl(Lk,30);tr_=cKDTree(V);pj=[];
for q in Lk: dd,i=tr_.query(q);pj.append(V[i]+N[i]*.004)
pj=np.array(pj);pj[0],pj[-1]=Lk[0],Lk[-1];pj[1:-1]=(pj[:-2]+2*pj[1:-1]+pj[2:])/4;cab([(*tubo(pj,lambda t,q:np.sqrt(1/((np.cos(q)/.003)**2+(np.sin(q)/.0075)**2)),up=lambda q:q-ce,m=6)[:2],NE)],'correa','plas')
v,f,_,_=tubo([E3(.150,.0,.070)+[np.sin(a)*.003,np.sin(a)*.018,-.018*np.cos(a)] for a in np.linspace(0,2*PI_,15)],.0042,up=(1,0,0),m=6,cap=False);cab([(v,f,OR)],'pendiente','metal')
# cicatriz sobre el ojo sano
cab([(*tubo([V[tr_.query(q)[1]]+N[tr_.query(q)[1]]*.002 for q in (E3(-.030,-.13,.262),E3(-.046,-.135,.235),E3(-.056,-.13,.212))],.0038,m=5)[:2],PI)]+[(*tubo([V[tr_.query(q+[o_,0,o_*.5])[1]]+N[tr_.query(q)[1]]*.003 for o_ in(-.010,.010)],.0024,m=4)[:2],PI) for q in(E3(-.037,-.133,.250),E3(-.050,-.133,.226))],'cicatriz','piel')
# ---- barba: ocho tentaculos con ventosas y punta enroscada
for i,(x,l_,r) in enumerate(((-.088,.150,.021),(-.064,.190,.024),(-.038,.225,.026),(-.012,.250,.027),(.014,.240,.027),(.040,.215,.026),(.066,.185,.024),(.090,.145,.021))):
    sg=np.sign(x);y0=-.112+.045*(abs(x)/.09)**2;b=E3(x,y0,.105);k=f'bt{i}';en_=np.array([sg*.030,-.012,0]);L=np.array([b+[0,.018,.012],b+E3(sg*.004,-.030,-.030),b+E3(sg*.010,-.034,-l_*.45),b+E3(sg*.014,-.026,-l_*.80),b+E3(sg*.030,-.034,-l_*1.0),b+E3(sg*.052,-.046,-l_*.92),b+E3(sg*.046,-.050,-l_*.80)]);LL=spl(L,18);cadena(k,'head',spl(L[:5],4)+O,r=.024,g=2.2,k=11,kf=.55,d=.86,c=1|2);rad=lambda t,r=r:r*H_*(1-t)**.75+.0035;v,f,t,a=tubo(LL,lambda t,q,r=r:rad(t),up=(0,-1,0),m=9);n0_=len(v);G_=ventosas(LL,rad,lambda i_,t:np.array([sg*.35,-1,.15]) if t<.72 else np.array([sg*1.,-.3,-1.]),9,t0=.16,t1=.90);v2,f2,c2=une([(v,f,np.where((np.cos(a-.0)>.55)[:,None],hx(RC),np.where((np.round(t*17)%5<1)[:,None],hx(RD),hx(RS))))]+G_);mete('barba',v2+O,f2,c2,'piel',None,wc=reparte(k,v2+O))
# ---- tricornio con galon, calavera y plumas
Rg=giro(-9,0,0);c=E3(0,.040,.312);m_=48;a=np.linspace(0,2*PI_,m_,endpoint=False);pic=.5+.5*np.cos(3*a);rs=lambda k:(.118+(.115+.055*pic**2)*k)*H_;alz=lambda k:(.012+.150*(1-pic)**1.0*k**1.6-.012*pic*k)*H_*(1-.0*a)
def ani(k,dz,so=0): q=rs(k)+so;w_=1-.30*(1-pic)*k**2;return np.stack([np.sin(a)*q*w_,-np.cos(a)*q*1.08*w_,alz(k)+dz],1)@Rg.T+c
A_=[ani(k,0) for k in(0,.3,.6,.85,1)]+[ani(k,-.008,.004) for k in(1,.85,.6,.3,0)];v=np.concatenate(A_);f=[(i*m_+j,i*m_+(j+1)%m_,(i+1)*m_+(j+1)%m_,(i+1)*m_+j) for i in range(9) for j in range(m_)];co_=np.tile(hx('#2b2542'),(len(v),1));co_[5*m_:]=hx('#4a3a6a');AC=[(v,f,co_),(*torno(c,[(-.004,.128*H_),(.030,.124*H_),(.070,.112*H_),(.098,.080*H_),(.108,.0)],24,Rg,sy=1.10),'#2b2542'),(*torno(c,[(.002,.131*H_),(.024,.129*H_)],24,Rg,sy=1.10),RO)];AC.append((*tubo(np.concatenate([ani(1,-.003,.002),ani(1,-.003,.002)[:1]]),.0085,up=lambda q:(q-c)@np.diag([1,1,0]),m=7,cap=False)[:2],OR));AC.append((*tubo(np.concatenate([ani(.80,.004,0),ani(.80,.004,0)[:1]]),.0032,up=(0,0,1),m=5,cap=False)[:2],ON));cab(AC,'tricornio','tela')
q=(ani(.72,0)[m_//6*0+8]+ani(.72,0)[m_-8])/2*[0,1,1]+[0,-.022,-.006];q=c+np.array([0,-.158,.085])*H_;SK=[(*elip(q+[0,0,.012],(.032,.014,.029),8,12),CR),(*caja(q+[0,-.001,-.014],(.018,.009,.012),None,.3),CR)]+[(*elip(q+[s*.0105,-.010,.010],(.0075,.005,.008),6,9),NE) for s in(1,-1)]+[(*elip(q+[0,-.010,-.002],(.003,.004,.004),5,6),NE)]+[(*caja(q+[x,-.009,-.018],(.0009,.002,.006)),NE) for x in(-.006,0,.006)]
for s in(1,-1): dd=np.array([s*.052,0,.034]);p0=q+[0,.006,-.010];SK+=[(*tubo([p0-dd,p0+dd],.0052,up=(0,-1,0),m=6)[:2],CR)]+[(*elip(p0+dd*k+[o_*.004*s,0,-o_*.005],.0072,5,7),CR) for k in(1,-1) for o_ in(1,-1)]
cab(SK,'calavera','plas')
def pluma(b,L,w,c1,c2,nom):
    LL=spl(np.array(L),13);v,f,t,a=tubo(LL,lambda t,q:(w*np.sin(PI_*np.clip(t*.86+.12,0,1))**.7*(1+.10*np.sin(t*60))+.001)*np.sqrt(1/((np.cos(q)/.14)**2+np.sin(q)**2)),up=(.3,-1,0),m=4);k=nom;cadena(k,'head',spl(np.array(L),4)+O,r=.02,g=.8,k=14,kf=.4,d=.86,c=0);cc=np.where((t>.70)[:,None],hx(c2),hx(c1));v2,f2,c3=une([(v,f,cc),(*tubo(LL,.0032,up=(0,-1,0),m=4)[:2],CR)]);mete(nom,v2+O,f2,c3,'tela',None,wc=reparte(k,v2+O))
b=c+E3(.110,.030,.045);pluma(b,[b,b+[.03,.03,.11],b+[.09,.09,.19],b+[.17,.16,.18]],.034,RO,'#ff8a7a','pl1');pluma(b,[b,b+[.05,.03,.07],b+[.12,.08,.11],b+[.19,.13,.08]],.028,'#2aa8a0','#9af0d8','pl2')
# ---- camisa con chorrera, chaleco y casaca
n0=bon('neck01');bw=lambda c:c['bLw']+c['bRw'];bz=lambda c:np.maximum(c['bL']*(c['bLw']>.35),c['bR']*(c['bRw']>.35))
def manga_(c,t1): f=np.full(len(c['z']),1.);[np.minimum.at(f,np.flatnonzero(c['b'+s+'w']>.35),((t1-c['b'+s])*.25)[c['b'+s+'w']>.35]) for s in 'LR'];return f
cue=lambda Q,h=0:h-(Q[:,2]-n0[2])-(Q[:,1]-n0[1])*.4
cas=lambda Q,c:np.minimum(np.minimum(np.minimum(np.where(bw(c)>.35,1,Q[:,2]-Z(.06)),manga_(c,1.02)),cue(Q,-.004)),np.where((Q[:,1]<cw0+.02)&(bw(c)<.5),np.abs(Q[:,0])-.074-.018*suave((c['z']-.3)/.5),1.))
cha=lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.3,-1,Q[:,2]-Z(.06)),cue(Q,-.02)),np.where(Q[:,1]<cw0,np.abs(Q[:,0])-.012-.075*suave((c['z']-.42)/.5),1.))
prenda('camisa',lambda Q,c:np.minimum(np.where(bw(c)>.3,-1,Q[:,2]-Z(.1)),cue(Q,.012)),.010,CR,suav=12,sub=0,dec=.3,oculta=[cha])
CH=prenda('chaleco',cha,.017,'#e8d2a0',suav=12,dec=.26,oculta=[cas],pliegues=lambda V,c:.0035*np.sin(V[:,2]*85)*np.exp(-((c['z']-.2)/.15)**2));[filo(CH,l,.0045,ON,alto=.007,nom='vivoCh',cier=True,mat='metal') for l in CH.lz[:1]];botones(OR,(.14,.24,.34),(0,),r=.012,off=.030)
def plg(V,c):
    d=.006*np.sin(V[:,2]*60+V[:,0]*28)*np.exp(-((c['z']-.25)/.2)**2)*(bw(c)<.5)
    for s in 'LR': t=c['b'+s];d=d+(c['b'+s+'w']>.4)*.0075*np.sin(t*28+3*V[:,1]/.05)*np.exp(-((t-.75)/.25)**2)
    return d
J=prenda('casaca',cas,lambda Q,c:.027+.012*np.exp(-((bz(c)-.85)/.25)**2)*(bz(c)>.01),AZ,suav=14,dec=.36,gl=.052,pliegues=plg,forro=RO,borde=.016,sim=dict(frames=20,sobra=.03,rig=12))
for l in J.lz:
    q=J.V[l]
    if abs(q[:,0].mean())>.1:
        filo(J,l,.020,RO,alto=.032,nom='vuelta',m=8,sube=-.018,fuera=.006);filo(J,l,.008,OR,alto=.008,nom='galonM',mat='metal',sube=-.052,fuera=.018);filo(J,l,.007,OR,alto=.007,nom='galonM2',mat='metal',sube=.014,fuera=.014)
        # encaje de la camisa que asoma
        filo(J,l,lambda t:.012+.007*abs(np.sin(t*PI_*11)),CR,alto=.018,nom='encaje',sube=.030,fuera=-.010,n=44)
    else:
        for s in(1,-1): ab=np.array([p for p in l if J.V[p][0]*s>0 and J.V[p][1]<cw0-.03 and abs(J.V[p][0])<.14 and J.V[p][2]>Z(.09)]);ab=ab[np.argsort(J.V[ab][:,2])];filo(J,ab,.0075,OR,alto=.011,nom=f'galon{s}',mat='metal',cier=False,n=26,suav=6)
# solapas rojas
for s in(1,-1):
    so=lambda Q,c,s=s:np.where((Q[:,1]<cw0)&(bw(c)<.4),np.minimum(np.minimum(Q[:,0]*s-.060,.085+.075*np.clip((c['z']-.42)/.42,0,1)-.055*np.clip((c['z']-.86)/.3,0,1)-Q[:,0]*s),Q[:,2]-Z(.40)),-1);parche(J,so,.008,RO,canto=OR,nom=f'solapa{s}',rc=.0042)
    for z_ in(.52,.66,.80): p,n_,_=sobre_prenda(J,frente(z_,s*(.118+.02*(z_-.5)),.03));cose(J,[(*elip(p+n_*.014,(.0115,.0115,.0115),6,10),OR)],nom='botonS',mat='metal',ref=p)
    for z_ in(.30,.20): p,n_,_=sobre_prenda(J,frente(z_,s*.112,.03));cose(J,[(*elip(p+n_*.006,.0115,6,10),OR)],nom='botonB',mat='metal',ref=p)
# cuello alto vuelto
a=np.linspace(-2.2,2.2,26)+PI_;R1=[]
for q,z,kk in((.100,Z(1.12),0),(.128,Z(1.12)+.060,1),(.178,Z(1.12)+.118,2),(.196,Z(1.12)+.070,3)): R1.append(np.stack([np.sin(a)*q,n0[1]+.014-np.cos(a)*q*.92,z+.030*np.cos(a-PI_)*min(kk,2)/2],1))
v=np.concatenate(R1);n_=26;fijo([(v,[(i*n_+j,i*n_+j+1,(i+1)*n_+j+1,(i+1)*n_+j) for i in range(3) for j in range(n_-1)],np.repeat(np.array([hx(RO),hx(RO),hx(AZ),hx(AZ)]),n_,0)),(*tubo(R1[3],.0065,up=(0,0,1),m=6)[:2],OR)],'spine01','cuelloA','tela')
# chorrera rizada con broche
G_=[]
for i in range(5):
    p=frente(1.05-.105*i,0,.022);w=.046-.004*i;xs=np.linspace(-1,1,13);z0_=p[2];A1=np.array([[x*w*.45,p[1],z0_+.014] for x in xs]);A2=np.array([[x*w,p[1]-.012-.010*abs(np.sin(x*PI_*2.6)),z0_-.018-.008*abs(x)] for x in xs]);A3=A2+[0,.006,-.003];v=np.concatenate([A1,A2,A3]);G_.append((v,[(r_*13+j,r_*13+j+1,(r_+1)*13+j+1,(r_+1)*13+j) for r_ in(0,1) for j in range(12)],np.repeat(np.array([hx(CR),hx('#ffffff'),hx('#c8bcd0')]),13,0)))
fijo(G_,'spine01','chorrera','tela');p=frente(1.07,0,.036);fijo([(*torno(p,[(-.004,.020),(.004,.021),(.008,.016)],14,giro(90)),OR),(*elip(p+[0,-.008,0],(.012,.007,.014),7,11),'#2ac8b0')],'spine01','broche','metal')
# charreteras con flecos
for s,q in(('L',1),('R',-1)):
    a0=bon('upperarm01.'+s);c0=a0+[q*.014,0,.048];R=giro(0,q*20,0);L=[(*torno(c0,[(-.014,.070),(-.004,.084),(.006,.082),(.014,.058),(.016,0)],22,R),OR),(*torno(c0,[(-.006,.090),(.002,.092),(.008,.086)],22,R),ON)]+[(*elip(c0+R@np.array([np.sin(t)*.030,-np.cos(t)*.030,.016]),.0065,5,7),ON) for t in np.linspace(0,2*PI_,7)[:-1]]
    for t in np.linspace(-1.9,1.9,17): p=c0+R@np.array([q*np.cos(t)*.082,np.sin(t)*.082,-.006]);L.append((*tubo([p,p+R@np.array([q*np.cos(t)*.012,np.sin(t)*.012,-.028]),p+R@np.array([q*np.cos(t)*.014,np.sin(t)*.014,-.066])],lambda t_,qq:.0074*(1+.25*t_),m=6)[:2],OR if int((t+2)*8)%2 else ON))
    fijo(L,{'upperarm01.'+s:1},'charretera','metal')
# faldones, fajin, cinturon con hebilla, catalejo y mapa
fr=lambda t,a_,v:np.where((t>.955)[:,None],hx(OR),np.where((np.abs(t-.88)<.018)[:,None],hx(OR),hx(AZ)));falda(.10,.80,.22,fr,ang=(44,316),off=.062,nc=13,seg=5,n='fal',filas=24,forro=RO)
ribete([elipse(.10,.036)(a_) for a_ in np.linspace(0,2*PI_,36,endpoint=False)],.012,RO,cier=True,alto=.040,nom='fajin',m=9,pat=lambda t,a_,v:np.where((np.abs(np.sin(a_*2.5))<.35)[:,None],hx('#a01e2c'),hx(RO)));ribete([elipse(.07,.050)(a_)+[0,0,.012*np.sin(a_)] for a_ in np.linspace(0,2*PI_,36,endpoint=False)],.007,CU,cier=True,alto=.020,nom='cinto',m=7,mat='plas');q=elipse(.07,.060)(0);fijo([(*caja(q,(.040,.008,.034)),OR),(*caja(q+[0,-.007,0],(.026,.006,.020)),CO),(*caja(q+[.002,-.013,0],(.004,.004,.022)),ON)],'spine05','hebilla','metal')
q=elipse(.02,.095)(1.35);fijo([(*torno(q,[(-.085,.020),(-.030,.020),(-.028,.025),(.020,.025),(.022,.029),(.060,.029),(.062,.033),(.070,.033)],14,giro(8,14,0)),CU)]+[(*torno(q+giro(8,14,0)@np.array([0,0,z]),[(-.005,r),(.005,r)],14,giro(8,14,0)),OR) for z,r in((-.082,.024),(-.029,.028),(.021,.032),(.066,.036))],'spine05','catalejo','metal');q=elipse(.03,.085)(-1.35);fijo([(*torno(q,[(-.060,.022),(.075,.022)],12,giro(6,-12,0)),'#f0e0b4'),(*torno(q,[(-.006,.025),(.006,.025)],12,giro(6,-12,0)),RO)],'spine05','mapa','tela')
cinta('nudo','pelvis',[elipse(.08,.055)(-.75),elipse(.0,.075)(-.75),elipse(.0,.080)(-.75)+[0,0,-.16],elipse(.0,.080)(-.75)+[0,0,-.32]],.036,RO,th=.2,seg=3,g=5,k=7,c=64,pt=OR)
# bombachos, media y pata de palo
def pn(Q,c): f=np.minimum(Z(.14)-Q[:,2],1.);[np.minimum.at(f,np.flatnonzero(c['p'+s+'w']>.3),((1.10-c['p'+s])*.40)[c['p'+s+'w']>.3]) for s in 'LR'];return np.where(bw(c)>.3,-1,f)
pz_=lambda c:np.maximum(c['pL']*(c['pLw']>.3),c['pR']*(c['pRw']>.3))
PA=prenda('bombachos',pn,lambda Q,c:.014+.034*np.exp(-((pz_(c)-.72)/.30)**2),'#efe2c4',suav=10,dec=.42,pliegues=lambda V,c:.006*np.sin(np.arctan2(V[:,1]-bon('lowerleg01.L')[1],np.abs(V[:,0])-bon('lowerleg01.L')[0])*7)*np.exp(-((pz_(c)-.95)/.2)**2),sim=dict(frames=16,sobra=.02,rig=12,grav=.4),forro='#b8a888')
for l in PA.lz:
    q=PA.V[l]
    if q[:,2].mean()<Z(-.1): filo(PA,l,.012,RO,alto=.020,nom='liga',m=8);s=np.sign(q[:,0].mean());p=q[np.argmax(q[:,0]*s)];cose(PA,[(*elip(p+[s*.012,0,0],(.008,.011,.013),6,9),OR)],nom='botonL',mat='metal',ref=p)
TAPA.append(('m',zona('p','L',1.10,9)|zona('pie','L')));calza('#4a2c1c','#2a1a14',punta='#6e4428',vira=OR,cordon=None,cana=.030,alto=.030,ancho=1.1,dientes=0);OB[:]=[o for o in OB if o['n']!='zapaL'];zy=[o for o in OB if o['n']=='zapaR'][0];an=bon('foot.R');fijo([(*caja([an[0]-.004,an[1]-.072,P[cuer][:,2].min()+.084],(.026,.010,.022),giro(48)),OR),(*caja([an[0]-.004,an[1]-.080,P[cuer][:,2].min()+.090],(.015,.008,.012),giro(48)),'#4a2c1c')],{'foot.R':1},'hebillaZ','metal')
medias(1.08,1.93,CR,RO,n=13,s='R')
r=rama('L','p');zz=P[cuer][:,2].min();b=r(2);Lp=[r(1.02),r(1.35),r(1.7),np.array([b[0],b[1]-.004,zz+.006])];d=nor(Lp[0]-Lp[2]);v,f,t,a_=tubo(spl(np.array(Lp),16),lambda t,q:.050*(1-t)**1.0+.024+.004*np.sin(t*21)+.006*(t>.96),up=(0,-1,0),m=12);fijo([(v,f,np.where((np.sin(a_*5+t*3)>.72)[:,None],hx('#7a4e2c'),hx('#b07c46')))],{'lowerleg01.L':1},'pata','tela');fijo([(*torno(r(x),[(-.010,rr),(-.004,rr+.005),(.004,rr+.005),(.010,rr)],14,alinea([0,0,1],d)),OR) for x,rr in((1.16,.066),(1.56,.043))]+[(*torno([b[0],b[1]-.004,zz-.030],[(0,.036),(.012,.038),(.040,.031)],14),ON)],{'lowerleg01.L':1},'aros','metal')
# ---- brazos extra: tentaculos gordos con ventosas que se enroscan en el mango
for s in(1,-1):
    b=espalda(.66,s*.06,-.02);k=f'br{s}';L=np.array([b,b+[s*.15,.085,-.085],b+[s*.30,.075,-.010],b+[s*.395,.020,.150],b+[s*.385,-.030,.330],b+[s*.330,-.060,.470]]);cadena(k,'spine02',spl(L,6),r=.04,g=.3,k=20,kf=.55,d=.82,c=0);e_=L[-1];dr=nor([-s*.10,-.02,1]);R_=np.column_stack([nor(np.cross([0,1,0],dr)),[0,1,0],dr]);R_[:,1]=np.cross(dr,R_[:,0])
    es=[e_+dr*(-.02+.020*i_/2.2)+R_@np.array([np.cos(i_*1.05)*.030*s,np.sin(i_*1.05)*.030,0]) for i_ in range(0,11)];LL=spl(np.concatenate([L[:-1],np.array(es)]),44);sL=np.linspace(0,1,44);rad=lambda t:.058*(1-np.asarray(t))**.70+.009;v,f,t,a_=tubo(LL,lambda t,q:rad(t),up=(0,1,0),m=11);io=lambda i_,t:np.array([-s*.25,-1.,.2]) if t<.62 else (e_+dr*.05-LL[int(t*43)]);G_=ventosas(LL,rad,lambda i_,t:-np.array([-s*.25,-1.,.2]) if 0 else io(i_,t),20,t0=.10,t1=.90);v2,f2,c2=une([(v,f,np.where((np.sin(t*70+np.sin(a_)*1.5)>.80)[:,None],hx(RD),np.where((np.cos(a_)<-.55)[:,None],hx(RC),hx(RS))))]+G_);mete('brazoX',v2,f2,c2,'piel',None,wc=reparte(k,v2))
    co,c2_=('#2ab8c8','#d8fbff') if s>0 else (OR,'#fff2c0');gr=e_-dr*.060;h=e_+dr*.130;cR=e_+dr*.315;RK=[(*tubo([gr,h],.0125,m=8)[:2],NE)]+[(*torno(gr+dr*(.004+.021*i_),[(-.004,.0135),(.0,.0150),(.004,.0135)],8,R_),RO) for i_ in range(9)]+[(*tubo(spl([h-dr*.01,h+dr*.045+R_[:,0]*s_*.034,cR-dr*.098+R_[:,0]*s_*.052],6),.0082,up=(0,1,0),m=7)[:2],co) for s_ in(1,-1)]+[(*tubo([cR+R_@np.array([np.sin(q)*.088,0,np.cos(q)*.118]) for q in np.linspace(0,2*PI_,29)],lambda t,q:np.sqrt(1/((np.cos(q)/.007)**2+(np.sin(q)/.011)**2)),up=lambda q:q-cR,m=7,cap=False)[:2],co),(*tubo([cR+R_@np.array([np.sin(q)*.088,0,np.cos(q)*.118])*1.05 for q in np.linspace(-.9,.9,12)],.007,up=(0,1,0),m=6)[:2],c2_)]
    for i_ in range(-4,5): x=i_*.0175;w=.116*np.sqrt(max(0,1-(x/.088)**2));RK.append((*tubo([cR+R_@np.array([x,0,-w]),cR+R_@np.array([x,0,w])],.0017,m=3)[:2],'#f6f6fb'))
    for i_ in range(-5,6): zz_=i_*.019;w=.086*np.sqrt(max(0,1-(zz_/.118)**2));RK.append((*tubo([cR+R_@np.array([-w,0,zz_]),cR+R_@np.array([w,0,zz_])],.0017,up=(0,0,1),m=3)[:2],'#f6f6fb'))
    v,f,c_=une(RK);mete('raquetaX',v,f,c_,'plas',None,wc=reparte(k,v))
X['unas']=PI;X['pinta_piel']=lambda Q,N,c:np.where((ruido3(Q,48,1)>.62)[:,None],hx(RD),np.where((ruido3(Q,42,5)>.70)[:,None],hx(RC),c));X['dec_piel']=.5
for s in 'LR':
    r=rama(s,'b');LL=np.array([r(t) for t in np.linspace(1.15,1.80,8)]);fijo(ventosas(LL,lambda t:.038-.008*t,lambda i_,t:np.array([(-1 if s=='L' else 1)*.6,-.8,0]),6,t0=.0,t1=1.),{'lowerarm01.'+s:1},'ventB','piel')
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,piel=RS,rubor=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'tintero')
