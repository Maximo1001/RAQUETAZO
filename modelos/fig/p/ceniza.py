cuerpo('ceniza',g='f',edad=.15,mus=.35,peso=.22,pier=.62,hom=-.10,cint=.70,H=.274,piel='#f2dcd2',piel2='#c09a9c',mano=.3)
cabeza(mand=.94,menton=1.03,nariz=.95,labio=1.1,pomulo=.95)
PE,P2,P3,NE,N2,N3,RO,R2,NA,AM,A2,OR,ON,GR,G2,BL='#54243a','#3a162a','#8a3e54','#282338','#3e3654','#5c5274','#c02436','#7c1626','#f06a2c','#ffbe42','#ffe89a','#e8b84a','#a07424','#8a8298','#bcb4c6','#fbf2ee'
yn=bon('neck01')[1]
# ---- melena corta ondulada con bucles pegados a la mejilla
casco(lo=.82,lat=.44,nuca=.16,vol=.075,surcos=18,col=PE,peina=.8)
for i,(a0,a1,u1,w_) in enumerate(((-8,-24,.62,.034),(-10,-42,.50,.036),(-12,-60,.36,.034),(-6,14,.62,.032),(-4,34,.54,.036),(-2,54,.40,.034))): gordo([sobre(a0,.93,.09),sobre(a0+(a1-a0)*.35,.86,.19),sobre(a0+(a1-a0)*.75,.74,.21),sobre(a1,u1+.08,.175),sobre(a1*1.10,u1-.02,.185),sobre(a1*1.02,u1-.09,.15)],w_,.018,col=[PE,P2,PE][i%3],pt=P3,g0=.35,g1=.60,n=13,punta=.35)
for s in(1,-1):
    for j,(a,u0_,l_,w_) in enumerate(((66,.52,.13,.034),(82,.50,.19,.038),(100,.48,.21,.040),(120,.46,.215,.042),(140,.44,.215,.042),(160,.43,.215,.042),(178,.42,.21,.042))):
        e_=sobre(s*a,u0_-.18,.155);o=nor(np.array([np.sin(np.radians(s*a)),-np.cos(np.radians(s*a)),0]));gordo([sobre(s*a*.9,.86,.12),sobre(s*a,.62,.17),e_,e_+o*.020+[0,0,-l_*.42],e_-o*.012+[0,0,-l_*.76],e_+o*.030+[0,0,-l_]+np.cross(o,[0,0,1])*.016*s],w_,.021,col=[PE,P2,'#4a1c32'][j%3],pt=P3,g0=.62,g1=.92,n=13,punta=.40)
    p=sobre(s*88,.27,.03)+[s*.012,-.006,-.004];cab([(*elip(p,(.0072,)*3,6,9),OR),(*tubo([p,p+[0,0,-.020]],.0020,m=4)[:2],OR),(*tubo([p+[0,0,-.016],p+[0,0,-.034],p+[0,0,-.056]],lambda t,q:.0115*np.sin(PI_*np.clip(t*.75+.02,0,1))**.9+.0004,m=9)[:2],'#ff7a2c'),(*tubo([p+[np.cos(q)*.0115,0,-.036+np.sin(q)*.015] for q in np.linspace(0,2*PI_,17)],.0022,up=(0,1,0),m=5,cap=False)[:2],OR)],'pendR','brillo')
# ---- pamela enorme que se quema por el borde: ala ondulada, copa con cinta, rosas de ceniza, plumas y velo de cadenillas
hc=np.array([0,.022,.905*HC]);Rh=giro(-13,9,0);T_=lambda v:hc+np.asarray(v,float)@Rh.T;nA=72;a_=np.linspace(0,2*PI_,nA,endpoint=False);pr=[(.110,.004),(.150,.002),(.200,.001),(.245,.004),(.278,.012),(.296,.020)];V_=[];C_=[]
for i,(r_,z_) in enumerate(pr):
    q=i/5;w_=.022*q**1.5*np.sin(a_*3+.6)+.010*q**2*np.sin(a_*7+1)-.030*q**1.4*np.cos(a_);rr=r_*(1+.05*q*np.cos(a_*2))+(.010*np.sin(a_*13)*np.sin(a_*5+1)*(i==5));V_.append(np.stack([np.sin(a_)*rr,-np.cos(a_)*rr,z_+w_],1));C_.append(np.tile(hx([NE,NE,N2,NE,R2,NA][i]),(nA,1)))
V_=np.concatenate(V_);F_=[(i*nA+j,i*nA+(j+1)%nA,(i+1)*nA+(j+1)%nA,(i+1)*nA+j) for i in range(5) for j in range(nA)];n0=normales(V_,F_);F_=F_ if n0[:,2].mean()>0 else [f[::-1] for f in F_];n0=normales(V_,F_);C_=np.concatenate(C_);m_=len(V_);ci=C_.copy();ci[:nA*4]=hx(R2);bo=V_[-nA:];AC=[(np.concatenate([V_+n0*.004,V_-n0*.004]),F_+[tuple(i+m_ for i in f[::-1]) for f in F_],np.concatenate([C_,ci]))];AC=[(T_(AC[0][0]),AC[0][1],AC[0][2])]
v,f=torno([0,0,0],[(-.006,.112),(.004,.114),(.030,.106),(.066,.098),(.092,.100),(.102,.092),(.098,.060),(.092,.0)],30);v=v*[1,1.04,1];v[:,2]+=.012*(v[:,1]/.1)*(v[:,2]>.06);AC.append((T_(v),f,NE));v,f=torno([0,0,0],[(.004,.117),(.008,.1185),(.032,.1105),(.036,.107)],30,cap=False);AC.append((T_(v*[1,1.04,1]),f,RO));AC+=[(*tubo(T_([[np.sin(q)*r_,-np.cos(q)*r_*1.04,z_] for q in np.linspace(0,2*PI_,49)]),.0036,up=(0,0,1),m=5,cap=False)[:2],OR) for r_,z_ in((.1195,.006),(.1105,.036))];cab(AC,'pamela','tela')
v,f,_,_=tubo(T_(np.concatenate([bo,bo[:1]])),lambda t,q:.0062+.0022*np.sin(t*90),up=Rh[:,2],m=6,cap=False);c=np.where((np.sin(np.arange(len(v))//6*1.7)>.1)[:,None],hx(AM),hx('#ff7a2c'));mete('brasaP',v+O,f,c,'luz',hw(v))
def rosa(c,r,n_,cs):
    n_=nor(n_);x=nor(np.cross(n_,[.3,.2,1]));y=np.cross(n_,x);L=[]
    for k,(np_,rr,al,ap) in enumerate(((5,1.0,.10,.35),(5,.74,.26,.75),(4,.46,.42,1.15))):
        for i in range(np_): q=(i+.5*(k%2))/np_*2*PI_;d=x*np.cos(q)+y*np.sin(q);R=np.column_stack([np.cross(n_,d),nor(d*np.sin(ap)*-1+n_*np.cos(ap)),nor(d*np.cos(ap)+n_*np.sin(ap))]);L.append((*elip(c+d*r*rr*.52+n_*r*al,(r*.50*(1-.2*k),r*.13,r*.46*(1-.18*k)),6,9,R),cs[(k+i)%len(cs)]))
    return L+[(*elip(c+n_*r*.52,(r*.20,)*3,5,8),cs[0])]
ro=[]
for q,r_,z_,cs_ in((.95,.040,.030,(RO,R2)),(.55,.031,.024,(NE,N2,N3)),(1.32,.033,.026,(NE,N3)),(.75,.026,.062,(NA,RO))): p=T_([np.sin(q)*.122,-np.cos(q)*.126,z_]);ro+=rosa(p,r_,Rh@np.array([np.sin(q),-np.cos(q),.45]),cs_)
for q,z_ in((.36,.016),(.72,.006),(1.10,.004),(1.55,.018)): ro.append(hoja1(T_([np.sin(q)*.124,-np.cos(q)*.128,z_]),Rh@np.array([np.sin(q)*.8,-np.cos(q)*.8,.35]),Rh[:,2],.060,.017,N2,nerv=NA))
cab(ro,'rosasC','tela')
for i,(q,l_,c1,c2,cv) in enumerate(((1.45,.30,RO,NA,.35),(1.62,.36,NE,NA,.30),(1.82,.26,NA,AM,.42))):
    p=T_([np.sin(q)*.118,-np.cos(q)*.122,.028]);k=f'pl{i}';d=Rh@nor([np.sin(q)*.55,.55,.62]);kk=np.array([p,p+d*l_*.35+[0,0,.02],p+d*l_*.7+[.01,.03,.01],p+d*l_+[.02,.09,-.05]]);cadena(k,'head',kk+O,r=.02,g=1,k=11,kf=.5,d=.86,c=0);Q=spl(kk,17);G_=[(*tubo(Q,lambda t,z:.0040*(1-t*.7),m=5)[:2],N3 if i==1 else R2)]
    for j in range(1,17):
        t=j/16;tg=nor(Q[min(16,j+1)]-Q[j-1]);sd=nor(np.cross(tg,[.3,-.2,1]));w_=.050*np.sin(PI_*np.clip(t*.85+.12,0,1))**.7
        for s in(1,-1): G_.append((*tubo([Q[j],Q[j]+sd*s*w_*.6+tg*.012,Q[j]+sd*s*w_+tg*.022-[0,0,w_*.35]],lambda t2,z:np.sqrt(1/((np.cos(z)/.0022)**2+(np.sin(z)/(.0125*(1-t2)**.6+.0006))**2)),up=(0,0,1),m=4)[:2],mix(hx(c1),hx(c2),suave((t-.45)/.45))))
    v,f,c=une([(a,b,np.broadcast_to(hx(c_) if isinstance(c_,str) else c_,(len(a),3))) for a,b,c_ in G_]);mete('plumaH',v+O,f,c,'pelo',None,wc=reparte(k,v+O))
for i,q in enumerate(np.linspace(-.62,.62,9)):
    p=T_([np.sin(q)*.205,-np.cos(q)*.205,.004-.018*np.cos(q)*.5]);k=f'vc{i}';l_=.050+.028*abs(np.sin(i*1.9));cadena(k,'head',np.array([p,p+[0,0,-l_*.5],p+[0,0,-l_]])+O,r=.008,g=8,k=6,kf=.5,d=.88,c=0);v,f,c=une([(*elip(p+[0,0,-l_*t_],(.0032,)*3,5,6),OR) for t_ in(.12,.32,.52,.72)]+[(*tubo([p+[0,0,-l_*.85],p+[0,0,-l_-.004],p+[0,0,-l_-.018]],lambda t,z:.0062*np.sin(PI_*np.clip(t*.75+.03,0,1))+.0004,m=6)[:2],NA)]);mete('cadenillas',v+O,f,c,'brillo',None,wc=reparte(k,v+O))
# ---- gargantilla de encaje, corse de brocado con cordones, escote de encaje y mangas farol con cortes
def ondas(n,am): return lambda a:am*np.abs(np.sin(a*n))
ribete([[np.sin(a)*.060,yn-.004-np.cos(a)*.064,Z(1.19)-.006*np.cos(a)] for a in np.linspace(0,2*PI_,30,endpoint=False)],.0058,NE,m=8,cier=True,nom='gargant',alto=.017,n=44,pat=lambda t,a,v:np.where((np.sin(a)>.86)[:,None],hx(RO),np.where((np.sin(t*2*PI_*22)*np.cos(a)>.35)[:,None],hx(N3),hx(NE))));p=np.array([0,yn-.076,Z(1.165)]);fijo([(*elip(p,(.017,.009,.021),9,13),'#ff5a2a'),(*tubo([p+[np.cos(q)*.0175,-.002,np.sin(q)*.0215] for q in np.linspace(0,2*PI_,23)],.0038,up=(0,1,0),m=6,cap=False)[:2],OR),(*elip(p+[-.005,-.008,.007],(.004,.002,.005),5,7),'#ffe0b0'),(*tubo([p+[0,-.002,-.022],p+[0,-.002,-.032],p+[0,-.002,-.048]],lambda t,q:.0075*np.sin(PI_*np.clip(t*.75+.03,0,1))+.0004,m=7)[:2],NA)],'neck01','camafeo','brillo')
cr=lambda Q,c:np.where(bw(c)>.30,-1,np.minimum(Q[:,2]-Z(.0)+.075*np.clip(1-np.abs(Q[:,0])/.10,0,1)*(Q[:,1]<cw0),Z(.80)+.028*np.sin(np.clip(np.abs(Q[:,0])/.12,0,1)*PI_)*(Q[:,1]<cw0+.03)-Q[:,2]))
fl=lambda Q,c:np.sin(Q[:,0]*62+3*np.sin(Q[:,2]*24))*np.cos(Q[:,2]*58+2*np.sin(np.abs(Q[:,0])*40))
CO=prenda('corse',cr,.016,NE,suav=8,dec=.5,sub=1,borde=.014,forro=R2,gl=.14,pliegues=arruga(.15),zonas=[(lambda Q,c:np.where(Q[:,1]<cw0,.026-np.abs(Q[:,0]),-1),RO)]);[filo(CO,l_,.0062,RO,alto=.011,nom='ribCo') for l_ in CO.lz]
for s in(1,-1):
    costura(CO,[frente(z,s*.031,.03) for z in(.80,.62,.44,.26,.06)],.0044,OR,alto=.008,mat='metal',nom='ojales')
    for x0,x1 in((.066,.086),(.105,.128)): costura(CO,[frente(z,s*np.interp(z,[.1,.45,.78],[x1,x0,x1*.98]),.03) for z in(.80,.62,.44,.26,.10)],.0034,RO,alto=.005,nom='ballena',n=18)
for i,z in enumerate((.72,.62,.52,.42,.32,.22,.12)): [costura(CO,[frente(z,-s*.032,.03),frente(z-.045,0,.04),frente(z-.09,s*.032,.03)],.0036,AM,alza=.007+.002*(s>0),nom='cordon',n=7) for s in(1,-1)]
gorg=[];e_=elipse(.80,.024)
for i in range(44):
    a=i/44*2*PI_;p=e_(a)+[0,0,.022*np.sin(np.clip(abs(((a+PI_)%(2*PI_))-PI_)/1.0,0,1)*PI_)*(np.cos(a)>.3)+.006];o=nor((p-[0,cw0,p[2]])*[1,1,0]);gorg.append(hoja1(p-o*.004,o*.55+[0,0,.85],o,.034,.0125,BL if i%2 else G2,col2=BL,nerv=G2,curva=-.15,m=5))
fijo(gorg,'spine02','encajeE','tela');q=frente(.82,0,.030);fijo(rosa(q,.028,[0,-1,.25],(RO,R2))+[hoja1(q,[s*.9,-.2,.3],[0,-1,0],.044,.013,N2,nerv=NA) for s in(1,-1)],'spine02','rosaE','tela')
for s in 'LR':
    fn=rama(s,'b');V_=[];C_=[];n_=40;ts=np.linspace(.12,.60,10);d=nor(fn(.6)-fn(.1));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x)
    for i,t in enumerate(ts):
        h=np.sin(PI_*np.clip((t-.10)/.52,0,1))**.65
        for j in range(n_): q=j/n_*2*PI_;ct=np.cos(q*8)>.35;r_=.046+.062*h*(1+.07*np.cos(q*8));V_.append(fn(t)+(x*np.cos(q)+y*np.sin(q))*r_);C_.append(hx(NE if ct else R2))
    F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(9) for j in range(n_)];V_=np.array(V_);mete('farolN',V_,F_,np.array(C_),'tela',pw(V_,solo={'upperarm01.'+s:1}));aro('b',.605,.012,.0085,RO,lados=s,alto=.016);aro('b',.125,.006,.0070,RO,lados=s,alto=.012);c=fn(.65);fijo([hoja1(c+(x*np.cos(q)+y*np.sin(q))*.050,(x*np.cos(q)+y*np.sin(q))*.55+d*.9,x*np.cos(q)+y*np.sin(q),.046,.0145,BL if i%2 else G2,col2=BL,nerv=G2,m=5) for i,q in enumerate(np.arange(16)*PI_/8)],{'upperarm01.'+s:.7,'lowerarm01.'+s:.3},'encajeM','tela')
# ---- guantes de satén con pulsera, vestido que se consume: capas de ceniza y brasa en el bajo
funda2('b',.98,9,.0055,NE,nom='guanteL',suav=2,sub=0,dec=.62,gl=.30,mat='brillo',alto_=(RO,.0065,.012,'tela'));aro('b',1.80,.010,.0065,OR,alto=.011,mat='metal');[fijo([(*elip(rama(s,'b')(1.80)+[0,-.046,0],(.009,.007,.009),7,9),'#ff5a2a')],{'lowerarm01.'+s:1},'rubi','brillo') for s in 'LR']
def fg(t,a,v):
    d=np.degrees(a);w_=t+.030*np.sin(d*.21)+.022*np.sin(d*.53+1)+.012*np.sin(d*1.3);c=mix(hx(NE),hx(N2),suave(t*1.1));c=np.where((np.abs(((d/15)%1)-.5)<.055)[:,None]&(t<.62)[:,None],hx(R2),c)
    for lim,cc in((.66,R2),(.74,RO),(.82,NA),(.90,AM),(.965,A2)): c=np.where((w_>lim)[:,None],hx(cc),c)
    return c
falda(.05,1.0,.27,fg,ang=(20,340),off=.022,nc=13,seg=4,n='ves',filas=44,forro=R2,r=.04,nt=26,tabla=.008,dient=.040)
falda(.06,.78,.10,lambda t,a,v:np.where((t>.93)[:,None],hx(R2),mix(hx(N3),hx(G2),suave(t))),ang=(-26,26),off=.014,nc=4,seg=3,n='ena',filas=20,forro=N3,r=.045,nt=7,tabla=.006)
for s in(1,-1): falda(.07,.40,.17,lambda t,a,v:np.where((t>.90)[:,None],hx(OR),np.where((t>.80)[:,None],hx(RO),hx(NE))),ang=(26,150) if s>0 else (210,334),off=.034,nc=6,seg=2,n=f'pan{"d" if s>0 else "i"}',filas=16,nt=10,tabla=.012,forro=R2,r=.045)
A_=[]
for i,(an_,z_) in enumerate(((40,.40),(72,.46),(110,.42),(150,.48),(200,.44),(245,.47),(285,.41),(322,.45))): q,n_=enfal('ves',an_,Z(.05)-z_-.12,.006);A_+=[(*elip(q+[0,0,0],(.0085,)*3,5,7),NA)]
cosef('ves',A_,'chispasV','luz');q=espalda(.05,0,.040);L=rosa(q+[0,.018,.0],.046,[0,1,.3],(RO,R2,NE))
for s in(1,-1): L+=[(*tubo(spl([q,q+[s*.060,.035,.050],q+[s*.125,.045,.030],q+[s*.115,.040,-.040],q+[s*.045,.030,-.030],q],16),lambda t,qq:np.sqrt(1/((np.cos(qq)/(.036*(.35+.65*np.sin(PI_*t))))**2+(np.sin(qq)/.009)**2)),up=(0,1,0),m=8)[:2],NE)]
fijo(L,'spine05','polison','tela')
for i,s in enumerate((1,-1)): cinta(f'laz{i}','pelvis',[q+[s*.02,.02,-.02],q+[s*.050,.075,-.18],q+[s*.075,.125,-.36],q+[s*.090,.165,-.52]],.030,RO,th=.12,seg=3,g=5,k=6,c=64,pt=AM,nn=13)
# ---- mariposas de brasa que revolotean junto al sombrero
def mari(k,p,padre,e_,ro_):
    cadena(k,padre,np.array([p-[0,.0,.05],p-[0,0,.02],p+[0,0,.01]]),r=.01,g=-1,k=3.2,kf=.3,d=.93,c=0);R=giro(*ro_);L=[(*tubo([[0,-.016,0],[0,0,.002],[0,.018,0]],lambda t,q:.0042*np.sin(PI_*np.clip(t*.8+.1,0,1))+.0008,m=6)[:2],NE)]
    for s in(1,-1):
        for poly,c_ in(([(0,.004),(.020,.034),(.044,.040),(.048,.022),(.030,.004)],NA),([(0,-.002),(.026,.002),(.036,-.014),(.024,-.032),(.008,-.022)],RO),([(.012,.012),(.026,.030),(.038,.032),(.038,.022),(.026,.010)],A2)):
            v=np.array([[s*x,-y,(.020*x/.04)+(.0016 if c_==A2 else 0)] for x,y in poly]);n5=len(v);L.append((np.concatenate([v,v-[0,0,.0012]]),[tuple(range(n5)),tuple(range(2*n5-1,n5-1,-1))],c_))
    v,f,c=une(L);v=v*e_@R.T+p;mete('mariposa',v,f,c,'luz',None,wc=reparte(k,v))
mari('ma0',O+T_([-.16,-.10,.115]),'head',1.15,(30,-20,20));mari('ma1',O+T_([.27,.02,.16]),'head',.95,(40,20,-30));mari('ma2',np.array([-.26,cw0-.10,Z(.62)]),'spine01',.9,(50,-10,40))
# ---- medias, botines de tacon con cordones
pant(N2,z1=.02,t1=1.90,off=.004,sim=None,arr=0,dec=.6,sub=0,nom='medias')
funda2('p',1.62,1.98,.010,NE,nom='botin',suav=2,sub=0,dec=.7,gl=.3,mat='brillo',alto_=(RO,.0075,.013,'tela'));calza(NE,'#5a1420',punta=RO,talon=RO,vira=OR,cordon=RO,cana=.040,alto=.016,ancho=.86,afila=.9,taco=.050,puntera=.12,mat='brillo')
termina();caraw(ojo=('#8a2a10','#f07a2a','#ffe0a0'),ceja='#3a1626',cg=.017,ct=.06,ca=.055,cy=.545,labio='#96142a',labio2='#cc3044',boca1='#4a0a18',parpado='#8a3050',pest=1.4,ab=.86,rubor=.16,lunar=(-.12,.13),bs='torcida')

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'ceniza')
