cuerpo('cuervo',g='m',edad=.3,mus=.42,peso=.04,pier=1,hom=.12,cint=.5,H=.268,piel='#211e32',piel2='#15131f',mano=.6)
NE,N2,N3,VI,VO,VC,OR,ON,BL,GR,RO,R2='#211e32','#332e4c','#4a4468','#7038b8','#3c2476','#a468ea','#ecb440','#a8741c','#f7f3fc','#cfc8e2','#d0303e','#8a1a2a'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;X['sup']=lambda a,u,f=True:np.stack(np.broadcast_arrays(.30*np.sin(a),-.30*np.cos(a),u),-1)
# ---- cabeza de cuervo esculpida: craneo, cejas hundidas, base del pico y pico ganchudo
e=Esc(.0050);e.elip(E3(0,.030,.185),E3(.092,.112,.092),NE,k=.03).elip(E3(0,.030,.095),E3(.066,.074,.085),NE,k=.05).elip(E3(0,-.060,.155),E3(.060,.062,.058),NE,k=.035)
for s in(1,-1): e.cap([E3(s*.018,-.112,.196),E3(s*.050,-.088,.224),E3(s*.090,-.030,.228)],[.011*H_,.018*H_,.009*H_],N2,k=.014).elip(E3(s*.070,-.052,.128),E3(.028,.040,.028),NE,k=.022);e.elip(E3(s*.066,-.094,.186),E3(.027,.027,.026),NE,k=.010).resta()
V,Tq=e.malla(3600);N=norm_(V,Tq);C=e.colores(V,.010);en_cabeza(V,Tq,C,'craneo','pelo')
pk=Esc(.0046);pk.cap([E3(0,-.085,.158),E3(0,-.140,.166),E3(0,-.205,.158),E3(0,-.262,.130),E3(0,-.284,.088)],[.043*H_,.036*H_,.027*H_,.016*H_,.0045*H_],OR,k=.02,n=14,plano=((1,0,0),.80));pk.cap([E3(0,-.100,.198),E3(0,-.160,.200),E3(0,-.225,.176),E3(0,-.272,.128)],[.010*H_,.009*H_,.008*H_,.004*H_],'#ffd670',k=.014)
for s in(1,-1): pk.cap([E3(s*.034,-.095,.140),E3(s*.027,-.160,.140),E3(s*.018,-.225,.132)],[.010*H_,.009*H_,.006*H_],ON,k=.010);pk.elip(E3(s*.026,-.128,.176),E3(.010,.017,.006),'#4a2c10',k=.005).resta()
Vp,Tp=pk.malla(2300);Cp=pk.colores(Vp,.008);Cp=mix(Cp,hx('#6a4212')[None],.85*suave((-Vp[:,1]-.255*H_)/(.03*H_)));en_cabeza(Vp,Tp,Cp,'picoA','plas')
pb=Esc(.0046);pb.cap([E3(0,-.075,.120),E3(0,-.140,.120),E3(0,-.205,.118),E3(0,-.245,.112)],[.032*H_,.024*H_,.015*H_,.004*H_],ON,k=.015,n=10,plano=((0,0,1),.62));Vb,Tb=pb.malla(900);en_cabeza(Vb,Tb,pb.colores(Vb,.01),'picoB','plas','man');l=Esc(.006);l.cap([E3(0,-.09,.132),E3(0,-.16,.131),E3(0,-.205,.130)],[.016*H_,.012*H_,.005*H_],'#b03a4a',plano=((0,0,1),.4));Vl,Tl=l.malla(260);en_cabeza(Vl,Tl,'#b03a4a','lengua','piel','man');gestos(man=E3(0,-.030,.125),par=E3(0,-.090,.186))
for s in(1,-1): ojo3(E3(s*.064,-.088,.186),.0325*H_,(s*.55,-1,.02),'#fff2dc','#e03426','#ff8a4a',tam=.70,parp=VO,parp2=N2,ceja=-20,lad=s,sube=.34,baja=.60)
# plumaje de la cabeza y del cuello en capas, con reflejo violeta
dO=lambda V:np.min([np.linalg.norm(V-E3(s*.066,-.100,.186),axis=1) for s in(1,-1)],0)
escamas(V,N,hw(V),lambda q:((dO(q)>.036*H_)&~((q[:,1]<-.095*H_)&(np.abs(q[:,0])<.045*H_))&(q[:,2]>.02*H_)).astype(float),lambda q:np.where(q[:,2]<.13*H_,.040,.030),lambda q:mix(mix(np.tile(hx(N2),(len(q),1)),hx(N3)[None],.8*suave((ruido3(q,26)+.1)/.5)),hx(VO)[None],.8*suave((ruido3(q,20,5)-.25)/.4)),lambda q:np.stack([q[:,0]*3,.8+0*q[:,0],-.35-2.2*np.clip(.16*H_-q[:,2],0,1)*4],1),n=430,nom='plumC',alza=.30,mat='pelo',forma=(.82,1.9));OB[-1]['V']=OB[-1]['V']+O
Vc,Tc,Nc,wc_=cuerpo_t(1);cc_=coord(Vc,wc_);escamas(Vc,Nc,wc_,lambda q:((cc_['bLw']+cc_['bRw']<.3)&(Vc[:,2]>Z(1.14))).astype(float),lambda q:.036,lambda q:mix(np.tile(hx(NE),(len(q),1)),hx(N3)[None],.6*suave((ruido3(q,26)-.1)/.5)),lambda q:np.tile([0,0,-1.],(len(q),1)),n=170,nom='plumK',alza=.30,mat='pelo',forma=(.85,1.9))
# penachos violeta de las sienes, cejas de pluma y cresta de la nuca
for s in(1,-1):
    for j,(a0,l_,w_,cc) in enumerate(((.0,.300,.030,VI),(.018,.250,.026,VO),(-.016,.225,.024,VC))):
        b=E3(s*.088,-.010+a0,.215-.01*j);L=np.array([b,b+[s*.045,-.004,.040],b+[s*.085,-.012,.010],b+[s*.092,-.020,-l_*.50],b+[s*.070,-.034,-l_]]);k=f'pen{s}{j}';cadena(k,'head',spl(L,5)+O,r=.018,g=4,k=8,kf=.65,d=.88,c=1);LL=spl(L,16);v,f,t,a=tubo(LL,lambda t,q,w_=w_:(w_*np.sin(PI_*np.clip(t*.84+.10,0,1))**.7*(1+.12*np.sin(t*60))+.001)*np.sqrt(1/((np.cos(q)/.36)**2+np.sin(q)**2)),up=(s,.3,0),m=8);mete('penacho',v+O,f,np.where((np.abs(np.sin(a))<.25)[:,None],hx(VC if cc!=VC else BL),np.where((t>.84)[:,None],hx(NE),hx(cc))),'pelo',None,wc=reparte(k,v+O))
P_=[]
for i,(x,z,l_) in enumerate([(x*.022,.15-.035*j,.115+.02*(j%2)) for j in range(4) for x in(-2.4,-1.2,0,1.2,2.4)]): b=E3(x,.128-.1*x*x*4,z);P_.append(pluma1(b,[x*2.6,.42,-.9],[0,.9,.5],l_*.8,.024,[NE,N2,VO][i%3],pt=VI if i%2 else N3,curva=.10))
v,f,c=cierra2(P_);cab([(v,f,c)],'nuca','pelo')
# ---- chistera alta de seda: ala vuelta, cinta con hebilla, reflejo y pluma roja
hc=E3(-.004,.028,.262);Rh=giro(-7,-7,0);AC=[];r0=.100*H_
v,f=torno([0,0,0],[(-.004,r0*1.02),(.03,r0*.985),(.09,r0*.95),(.15,r0*.99),(.20,r0*1.10),(.232,r0*1.20),(.240,r0*1.18),(.236,r0*1.02),(.234,0)],28);an=np.arctan2(v[:,0],-v[:,1]);v=v*[1,1.08,1];v[:,2]+=.006*np.cos(an*2)*(v[:,2]>.2);co_=np.tile(hx(NE),(len(v),1));co_[(np.abs(an+.62)<.24)&(v[:,2]>.045)&(v[:,2]<.228)]=hx(N3);co_[(np.abs(an+.55)<.10)&(v[:,2]>.045)&(v[:,2]<.228)]=hx('#7a72a0');AC.append((hc+v@Rh.T,f,co_))
m_=40;a=np.linspace(0,2*PI_,m_,endpoint=False);al=lambda k,dz:np.stack([np.sin(a)*(r0+(.074)*k),-np.cos(a)*(r0*1.08+.066*k),dz+k**2.2*(.046*np.sin(a)**2-.012)],1)@Rh.T+hc;A_=[al(k,.0) for k in(0,.35,.7,1)]+[al(k,-.007) for k in(1,.7,.35,0)];AC.append((np.concatenate(A_),[(i*m_+j,i*m_+(j+1)%m_,(i+1)*m_+(j+1)%m_,(i+1)*m_+j) for i in range(7) for j in range(m_)],np.repeat([hx(NE)]*4+[hx(VO)]*4,m_,0)));AC.append((*torno([0,0,0],[(.004,r0*1.045),(.044,r0*1.02)],28,None,sy=1.08),VI));AC[-1]=(hc+AC[-1][0]@Rh.T,AC[-1][1],VI);cab(AC,'chistera','tela')
q_=np.concatenate([al(1,-.0035),al(1,-.0035)[:1]]);AC=[(*tubo(q_,.0062,up=(0,0,1),m=6,cap=False)[:2],OR)]
for z in(.004,.045): AC.append((*tubo(np.array([hc+Rh@np.array([np.sin(b)*r0*1.045,-np.cos(b)*r0*1.08*1.045,z]) for b in np.linspace(0,2*PI_,37)]),.0036,up=(0,0,1),m=5,cap=False)[:2],OR))
p=hc+Rh@np.array([-.055,-r0*1.0,.024]);AC+=[(*tubo([p+Rh@np.array([np.sin(b)*.021,-.004,np.cos(b)*.019]) for b in np.linspace(0,2*PI_,5)],.0045,up=(0,-1,0),m=5,cap=False)[:2],OR),(*elip(p+[0,-.006,0],(.009,.006,.009),6,9),RO)];cab(AC,'galonS','metal')
b=hc+Rh@np.array([r0*1.02,-.01,.02]);L=np.array([b,b+[.040,.010,.085],b+[.058,.055,.175],b+[.030,.125,.245]]);cadena('plr','head',spl(L,4)+O,r=.03,g=1.5,k=11,kf=.6,d=.87,c=0);v,f,t,a=tubo(spl(L,18),lambda t,q:(.034*np.sin(PI_*np.clip(t*.86+.10,0,1))**.7*(1+.16*np.sin(t*75))+.001)*np.sqrt(1/((np.cos(q)/.32)**2+np.sin(q)**2)),up=(1,.2,0),m=8);mete('plumaR',v+O,f,np.where((np.abs(np.cos(a))>.92)[:,None],hx('#ff8a7a'),np.where((t>.82)[:,None],hx(R2),hx(RO))),'pelo',None,wc=reparte('plr',v+O))
# monoculo con cadena
c=E3(.066,-.118,.186);dm=nor([.55,-1,.02]);Rm=alinea([0,0,1],dm);AC=[(*tubo([c+Rm@np.array([np.cos(q)*.037*H_,np.sin(q)*.037*H_,0]) for q in np.linspace(0,2*PI_,27)],.0048,up=dm,m=6,cap=False)[:2],OR)];L=[c+Rm@np.array([.037*H_,-.004,0]),E3(.122,-.080,.120),E3(.128,-.060,.020),E3(.100,-.060,-.090)];AC+=[(*tubo(spl(L,22),lambda t,q:.0026*(1+.5*np.sin(t*100)),m=5)[:2],OR)];cab(AC,'monoculo','metal');cab([(*tubo([c+dm*.004+Rm@np.array(x) for x in((-.018,.010,0),(-.004,.022,0))],.0022,m=4)[:2],'#ffffff')],'brilloM','luz')
# ---- camisa, chaleco de brocado y levita con faldones
abL=lambda z:.050+.050*suave((z-.35)/.6)
lev=lambda Q,c:np.minimum(np.minimum(c_abre(Q,c,abL),c_bajo(Q,c,.12)),c_cuello(Q,.0));cha=lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.35,-1,Q[:,2]-Z(.06)-.05*np.abs(Q[:,0])/.1),c_cuello(Q,-.02)),np.where(Q[:,1]<cw0,np.abs(Q[:,0])-.078*suave((c['z']-.70)/.3),1.))
CM=top(BL,z0=.50,manga=.2,cuello=-.004,off=.007,nom='camisa',sub=0,dec=.5,arr=.4,oculta=[lev,cha])
CH=prenda('chaleco',cha,.014,VI,suav=12,dec=.5,sub=0,borde=.012,oculta=[lev],pliegues=arruga(.5),zonas=[(lambda Q,c:.0085-np.abs(np.hypot(((Q[:,0]/.036)%1-.5)*.036,((Q[:,2]/.044+np.floor(Q[:,0]/.036)*.5)%1-.5)*.044)-.0095),VC)]);[filo(CH,l_,.0055,OR,alto=.008,nom='ribCh',mat='metal') for l_ in CH.lz];costura(CH,[frente(z,.0,.02) for z in(.66,.5,.35,.2,.10)],.0034,ON,alto=.005,mat='metal');[botonera(CH,(.16,.27,.38,.49,.60),(s*.020,),r=.0088,col=OR,alza=.005) for s in(1,-1)]
LV=top(NE,z0=.10,manga=1.72,cuello=.004,off=lambda Q,c:.024+.012*np.exp(-((bz(c)-.12)/.16)**2)*(bz(c)>.01),abre=abL,sim=dict(frames=18,sobra=.03,rig=12),nom='levita',dec=.36,forro=VO,borde=.014,frente_=(OR,.0055,.009,'metal'),bajo=(OR,.0055,.009,'metal'))
for s in(1,-1):
    pg=[(.060,.97),(.120,.86),(.118,.80),(.140,.79),(.098,.52),(.058,.44)];parche(LV,lambda Q,c,s=s:np.where((Q[:,1]<cw0)&(bw(c)<.4),np.minimum(.142-Q[:,0]*s-.10*np.clip(Z(.80)-Q[:,2],0,1),np.minimum(Q[:,2]-Z(.46)-.2*np.clip(Q[:,0]*s-.06,0,1),Z(.98)-Q[:,2])),-1),.010,VO,canto=OR,nom=f'solapa{s}')
    for z in(.40,.28): costura(LV,[frente(z,s*.062,.03),frente(z+.008,s*.090,.03),frente(z,s*.115,.03)],.0042,OR,alto=.0055,mat='metal',nom='alamar',n=9);botonera(LV,(z,),(s*.118,),r=.009,col=OR,alza=.005)
# reloj de bolsillo
L=[frente(.40,.004,.040),frente(.31,.030,.042),frente(.33,.058,.044)];fijo([(*tubo(spl(L,16),lambda t,q:.0034*(1+.45*np.sin(t*80)),m=5)[:2],OR),(*torno(frente(.27,.052,.046),[(-.006,.021),(.003,.023),(.007,.019),(.008,0)],16,giro(86)),OR),(*torno(frente(.27,.052,.0535),[(0,.0165),(.001,0)],14,giro(86)),BL),(*tubo([frente(.27,.052,.056),frente(.29,.052,.056)],.0018,m=4)[:2],NE),(*tubo([frente(.27,.052,.056),frente(.262,.062,.056)],.0018,m=4)[:2],RO)],'spine03','reloj','metal')
# cuello picudo de la capa, chorrera y rubi
cuelloV([(.092,-.008),(.108,.045),(.146,.115),(.190,.150)],NE,RO,canto=OR,ab=2.15,ond=.050)
yn=bon('neck01')[1];G_=[]
for i in range(5):
    p=frente(1.045-.085*i,0,.030+.004*i);wv=.030+.007*i
    for k_ in range(9): q=(k_-4)/4;G_.append((*tubo([p+[q*wv*.25,0,.010],p+[q*wv*.75,-.010-.006*(k_%2),-.012],p+[q*wv,-.008-.010*(k_%2),-.040]],lambda t,qq:.0068*(1-.25*t),m=5)[:2],BL if k_%2 else GR))
fijo(G_,'spine01','chorrera','tela');p=frente(1.07,0,.040);fijo([(*torno(p,[(-.006,.024),(.004,.026),(.009,.019),(.010,0)],16,giro(82)),OR)],'spine01','brocheC','metal');fijo([(*elip(p+[0,-.012,0],(.0145,.009,.017),8,12),RO)],'spine01','rubiC','brillo')
# ---- manto de plumas por hombros y pecho, en cuatro filas
P_=[];cy=yn+.012
for f_,(r0_,z_,l_,w_,n_,b_) in enumerate(((.155,.935,.150,.026,26,-.95),(.140,.985,.140,.026,25,-.70),(.122,1.045,.125,.025,23,-.42),(.104,1.095,.105,.023,21,-.15))):
    for i in range(n_):
        a_=(1.02 if f_>0 else 1.12)+(2*PI_-2*(1.02 if f_>0 else 1.12))*(i+.5*(f_%2))/(n_-1);o=np.array([np.sin(a_)*1.0,-np.cos(a_)*.78,0]);b=np.array([o[0]*(r0_+.045*abs(o[0])),cy+o[1]*r0_*.98,Z(z_)+.030*abs(o[0])]);P_.append(pluma1(b,o*1.0+[0,0,b_+.18*np.sin(i*2.3)+.34*abs(o[0])],[o[0]*.5,o[1]*.5,1.],l_*(1+.14*np.sin(i*1.7)+.42*abs(o[0])),w_*1.1,[NE,N2,VO,N2][(i+f_)%4],pt=[VI,VI,N3,VC][(i*3+f_)%4],curva=.16,tp=.68))
v,f,c=cierra2(P_);fijo([(v,f,c)],'spine01','manto','pelo')
# ---- capa de plumas largas con forro y remate en puntas
capa(1.40,NE,nc=10,seg=5,vuelo=.30,ang=(88,272),filas=22,dient=.075,z1_=1.02,forro=VO,tabla=.012,nt=16,off=.060,pat=lambda t,a,v:np.where((t>.90+.05*np.sin(a*24))[:,None],hx(VC),np.where((t>.76+.05*np.sin(a*24+1))[:,None],hx(VI),np.where((t>.64+.05*np.sin(a*24+2))[:,None],hx(VO),np.where((np.sin(a*24)>.1)[:,None],hx(NE),hx(N2))))))
K_=[o for o in OB if o['n']=='capa'][0];kt=cKDTree(K_['V']);P_=[];zs_c=K_['V'][:,2];Nk=normales(K_['V'],K_['F'])
for f_ in range(7):
    z_=np.quantile(zs_c,.90-.125*f_);ix=np.flatnonzero(np.abs(zs_c-z_)<.045);ix=ix[np.argsort(np.arctan2(K_['V'][ix,0],K_['V'][ix,1]))][(f_%2)*2::max(1,len(ix)//15)]
    for i,j in enumerate(ix): p=K_['V'][j];o=nor((p-[0,cw0,p[2]])*[1,1,0]);P_.append(pluma1(p+o*.010,[o[0]*.16,o[1]*.16,-1],o,.185,.034,[NE,N2,VO][(i+f_)%3],pt=[N3,VI,VI,VC][(i+f_)%4] if f_>2 else N3,curva=-.05,tp=.74))
v,f,c=cierra2(P_);_,ix=kt.query(v);mete('plumasK',v,f,c,'pelo',None,wc=[K_['wc'][i] for i in ix])
for q in(1,-1): faldon=lambda t,a,v:np.where((t>.94)[:,None],hx(OR),hx(NE));falda(.12,.62,.05,faldon,ang=(q*62,q*140),off=.034,nc=4,seg=3,n=f'fald{"a" if q>0 else "b"}',filas=16,forro=VO,r=.04)
# ---- punos de encaje, guantes violeta con garras de oro, pantalon a rayas y botines con polaina
funda2('b',1.52,1.72,.020,VO,nom='vueltaM',suav=3,dec=.6,alto_=(OR,.008,.012,'metal'),bajo=(OR,.006,.010,'metal'))
for s in 'LR':
    fn=rama(s,'b');c=fn(1.72);d=nor(fn(1.8)-fn(1.6));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);v,f,_,_=tubo([c+(x*np.cos(q)+y*np.sin(q))*(.046+.007*np.sin(q*11))+d*(.012+.010*np.cos(q*11)) for q in np.linspace(0,2*PI_,49)],lambda t,q:np.sqrt(1/((np.cos(q)/.010)**2+(np.sin(q)/.017)**2)),up=d,m=6,cap=False);fijo([(v,f,BL)],{'lowerarm01.'+s:1},'encaje','tela')
guante(VI,1.76,off=.006);garras(OR,.034)
pant(N2,z1=.13,t1=1.97,off=.010,sim=None,arr=.6,dec=.45,sub=0,zonas=[(lambda Q,c:.0030-np.abs((Q[:,0]/.026)%1-.5)*.026,N3)])
cinto(.11,NE,off=.030,alto=.014,heb='caja',heb_col=OR,tach=None)
funda2('p',1.66,1.99,.016,BL,nom='polaina',sub=1,dec=.5,suav=4,alto_=(OR,.006,.010,'metal'),bajo=(GR,.006,.010))
for s in 'LR': r=rama(s,'p');sg=1 if s=='L' else -1;fijo([(*elip(r(t_)+[sg*.056,-.012,0],(.007,.0085,.0085),6,8),OR) for t_ in(1.72,1.80,1.88)],{'lowerleg01.'+s:1},'botP','metal')
calza(NE,'#0e0c16',punta=NE,talon=NE,banda=None,vira=OR,cordon=None,cana=.030,alto=.028,ancho=.98,taco=.02,afila=.7,mat='brillo')
termina();caraw(ojo=('#8a1a1a','#f0402a','#ffd8a0'),piel=NE,sinojos=1,sinceja=1,sinboca=1,sinnariz=1,rubor=0,pest=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'cuervo')
