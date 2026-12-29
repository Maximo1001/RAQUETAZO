cuerpo('trufo',g='m',edad=.3,mus=.5,peso=.92,pier=-.55,hom=.25,cint=-.7,H=.335,piel='#a4664a',piel2='#74402e',mano=.85,baj=.05)
MR,M2,M3,PI,P2,BL,B2,RO,R2,VE,V2,V3,OR,ON,NE,GR,CU,C2,CR='#a4664a','#74402e','#c88a68','#f0a294','#d07a70','#fdfaf4','#dcd4e0','#d43a30','#96222a','#3f8a3c','#286030','#6cb84e','#ecb83c','#a8761e','#2a2230','#8a90a4','#7c4c2c','#4e2c1a','#f4e6c8'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.32)
# ---- cabeza de jabali: frente, mofletes, hocico con disco, arrugas del morro
e=Esc(.0056);e.elip(E3(0,.030,.170),E3(.114,.112,.112),MR,k=.03).elip(E3(0,-.010,.095),E3(.112,.098,.080),MR,k=.05)
for s in(1,-1): e.elip(E3(s*.080,-.058,.090),E3(.050,.050,.048),M3,k=.035).cap([E3(s*.022,-.098,.216),E3(s*.062,-.084,.228),E3(s*.102,-.030,.216)],[.012*H_,.018*H_,.010*H_],M2,k=.018);e.elip(E3(s*.060,-.092,.182),E3(.029,.028,.026),M2,k=.012).resta()
e.cap([E3(0,-.070,.135),E3(0,-.112,.130),E3(0,-.146,.129)],[.060*H_,.051*H_,.044*H_],MR,k=.035,n=8)
V,Tq,N,C=esc_cab(e,4600,'craneo','piel',filo_=.016)
d_=Esc(.0046);d_.elip(E3(0,-.186,.130),E3(.053,.018,.042),PI,k=.01);[d_.elip(E3(s*.019,-.203,.132),E3(.0095,.012,.0140),R2,k=.005).resta() for s in(1,-1)];d_.cap([E3(-.034,-.196,.160),E3(0,-.199,.170),E3(.034,-.196,.160)],[.006*H_,.007*H_,.006*H_],'#ffc4b4',k=.008);esc_cab(d_,1500,'hocico','piel',filo_=.006)
b_=Esc(.0054);b_.cap([E3(0,-.035,.052),E3(0,-.100,.060),E3(0,-.150,.076)],[.056*H_,.042*H_,.028*H_],MR,k=.02,plano=((0,0,1),.66));esc_cab(b_,900,'mandibula','piel','man');bo=Esc(.006);bo.cap([E3(0,-.06,.080),E3(0,-.125,.086),E3(0,-.150,.094)],[.040*H_,.030*H_,.018*H_],'#7a2434',plano=((0,0,1),.45));esc_cab(bo,340,'boca','piel','man');gestos(man=E3(0,-.005,.085),par=E3(0,-.100,.182))
for s in(1,-1):
    ojo3(E3(s*.058,-.090,.182),.0285*H_,(s*.42,-1,.0),'#fffaf0','#3a7a4a','#7ac888',pup='#141a1c',tam=.68,parp=M2,parp2=MR,ceja=6,lad=s,sube=.34,baja=.58)
    cab([(*tubo([E3(s*.046,-.135,.086),E3(s*.070,-.170,.092),E3(s*.080,-.172,.128),E3(s*.074,-.160,.158)],lambda t,q:.0125*H_*(1.02-t)**.7,up=(1,0,0),m=9)[:2],'#fff6de'),(*tubo([E3(s*.046,-.135,.086),E3(s*.056,-.150,.087)],.0150*H_,m=10)[:2],OR)],'colmillo','brillo')
    for j in range(5): p=E3(s*(.026+.020*j),-.118+.012*j*(j>1)*1.2,.226+.006*j-.004*j*j*.6);gordo([p,p+[s*.010,-.022,.014],p+[s*(.028+.005*j),-.024,.014-.008*j]],.020,.013,col=NE if j%2 else '#4a3a3a',pt='#6a5450',n=6,punta=.15,ref=E3(0,0,.15))
# bigotes finos y largos de maitre, retorcidos
for s in(1,-1):
    m=[E3(s*.012,-.180,.088),E3(s*.050,-.190,.080),E3(s*.100,-.170,.066),E3(s*.150,-.140,.070),E3(s*.182,-.124,.100)];c=m[-1]+[-s*.014,0,.020];m+=[c+[s*np.sin(q)*r,0,-np.cos(q)*r] for q,r in zip(np.linspace(1.2,6.4,8),np.linspace(.024,.008,8))]
    for k_,(dz,w_,c_) in enumerate(((0,.016,NE),(.007,.010,'#5a4644'),(-.006,.011,'#3a2e32'))): gordo([p+[0,-.002*k_,dz*(1-i/len(m))] for i,p in enumerate(m)],w_,w_*.75,col=c_,n=28,ref=E3(0,.1,.1),punta=.92)
# ---- orejas dobladas con pelo dentro y un aro
for s in(1,-1):
    k=f'or{s}';b=E3(s*.086,.030,.250);kk=[b,b+E3(s*.050,.006,.050),b+E3(s*.100,-.030,.040),b+E3(s*.118,-.062,-.012)];cadena(k,'head',np.array(kk)+O,r=.02,g=2,k=10,kf=.6,d=.85,c=0);L=spl(kk,13);tt=np.linspace(0,1,13);an=.046*np.sin(PI_*np.clip(tt*.82+.16,0,1))**.8*H_;d=np.gradient(L,axis=0);VV=[];CC=[]
    for q in np.linspace(-1,1,7): x=nor(np.cross(d[4],[s*.25,-1,.25]))*s;VV.append(L+np.outer(an*q,np.cross(nor(d[3]),nor([s*.2,-1,.3])))+np.outer(.018*(q*q-.6)*np.sin(PI_*tt),[0,-1,.2]));CC.append(np.tile(hx(PI if abs(q)<.72 else MR),(13,1)))
    VV=np.concatenate(VV);CC=np.concatenate(CC);F_=[(i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j) for i in range(6) for j in range(12)];n0=normales(VV,F_)
    if (n0@np.array([0,-1,.2])).mean()<0: F_=[f[::-1] for f in F_];n0=normales(VV,F_)
    m_=len(VV);v,f,c=np.concatenate([VV,VV-n0*.007]),F_+[tuple(i+m_ for i in f[::-1]) for f in F_],np.concatenate([CC,np.tile(hx(M2),(m_,1))]);bo=np.concatenate([VV[:13],VV[-13:][::-1]]);v,f,c=une([(v,f,c),(*tubo(bo,.0060,up=(0,1,0),m=6)[:2],MR)]);mete('oreja',v+O,f,c,'piel',None,wc=reparte(k,v+O))
    if s>0: q=VV[13*3+8]*.2+VV[8]*.8;v,f,_,_=tubo([q+[np.sin(z)*.004,np.sin(z)*.014,-.010+np.cos(z)*.016] for z in np.linspace(0,2*PI_,17)],.0042,up=(1,0,0),m=6,cap=False);mete('aro',v+O,f,np.tile(hx(OR),(len(v),1)),'metal',None,wc=reparte(k,v+O))
pelusa(V,N,hw(V),lambda q:((q[:,1]>.0*H_)&(q[:,2]>.02)).astype(float),lambda q:.032,lambda q:mix(np.tile(hx(M2),(len(q),1)),hx(NE)[None],.5*suave((ruido3(q,24)+.1)/.5)),lambda q:np.stack([q[:,0]*2,.6+0*q[:,0],-.8+0*q[:,0]],1),n=230,nom='cerdas',forma=(.45,2.4),cab=True)
# ---- gorro de cocinero: banda con botones, copa plisada que se vence, guindilla prendida
hc=E3(0,.022,.262);Rh=giro(-5,6,0);T_=lambda v:hc+np.asarray(v)@Rh.T;r0=.112*H_;pf=[(.040,1.0),(.056,1.10),(.080,1.36),(.110,1.58),(.142,1.66),(.172,1.56),(.196,1.24),(.208,.80),(.210,.36),(.206,0)];m_=64;a=np.linspace(0,2*PI_,m_,endpoint=False);pl_=1+.075*np.abs(np.cos(a*8))**.8-.055;VV=np.concatenate([np.stack([np.sin(a)*r0*r*(1+(pl_-1)*min(1,(z-.035)/.05)*1.5)+.030*max(0,(z-.10)/.1),-np.cos(a)*r0*1.05*r*(1+(pl_-1)*min(1,(z-.035)/.05)*1.5),z-.014*np.sin(a*2+.5)*(z>.1)-.030*max(0,(z-.10)/.1)*np.sin(a)],1) for z,r in pf]);F_=[(i*m_+j,i*m_+(j+1)%m_,(i+1)*m_+(j+1)%m_,(i+1)*m_+j) for i in range(len(pf)-1) for j in range(m_)];CC=np.tile(hx(BL),(len(VV),1));CC[np.tile(np.abs(np.cos(a*8))<.30,len(pf))]=hx(B2)
AC=[(T_(VV),F_,CC),(*torno([0,0,0],[(-.030,r0*1.03),(-.026,r0*1.07),(.034,r0*1.07),(.042,r0*1.02),(.044,.0)],36,None,sy=1.05),RO)];AC[1]=(T_(AC[1][0]),AC[1][1],RO);AC+=[(*tubo(T_([[np.sin(q)*r0*1.085,-np.cos(q)*r0*1.085*1.05,z] for q in np.linspace(0,2*PI_,41)]),.0045,up=(0,0,1),m=6,cap=False)[:2],BL) for z in(-.018,.028)];cab(AC,'toque','tela')
p=T_([.070,-r0*.98,.020]);cab([(*tubo([p,p+[.020,-.016,.026],p+[.050,-.014,.036],p+[.078,.0,.020]],lambda t,q:.0135*(1-t)**.6+.0008,up=(0,0,1),m=8)[:2],'#e83a28'),(*tubo([p+[-.002,.002,-.002],p+[-.010,-.004,.012],p+[-.004,-.008,.026]],lambda t,q:.0058*(1-t*.4),m=6)[:2],VE),(*torno(p,[(-.004,.012),(.004,.013),(.007,.009)],9,giro(60,40)),V3)],'guindilla','brillo')
# ---- chaquetilla cruzada con vivos rojos, panuelo y mangas remangadas
pan=lambda Q,c:.018+(.090*np.exp(-((c['z']-.34)/.25)**2)*np.clip(-(Q[:,1]-cw0)/.10+.25,0,1))*(bw(c)<.4)
JQ=top(BL,z0=.02,manga=1.06,cuello=-.012,off=pan,infla=((.55,.45,.020),),sim=dict(frames=16,sobra=.04,rig=11),nom='chaquetilla',dec=.40,arr=1.1,borde=.014,ribc=(RO,.010,.020))
aro('b',1.03,.026,.017,BL,alto=.032);aro('b',1.09,.020,.0075,RO,alto=.011)
for x_ in(.105,-.105): costura(JQ,[frente(z,x_*(1+.25*np.exp(-((z-.34)/.25)**2)),.10) for z in(.98,.85,.72,.6,.48,.36,.24)],.0050,RO,alto=.0085,nom='vivo',n=26);botonera(JQ,(.90,.76,.62,.48),(x_*.74,),r=.0130,col=RO,alza=.006,mat='brillo')
yn=bon('neck01')[1];ribete([[np.sin(a)*.106,yn-.006-np.cos(a)*.108,Z(1.12)+.008*np.sin(a*3)-.018*np.cos(a)] for a in np.linspace(0,2*PI_,28,endpoint=False)],.026,RO,m=9,cier=True,nom='panuelo',alto=.032,pat=lambda t,a,v:np.where((np.sin(a*3+t*60)>.75)[:,None],hx(R2),hx(RO)));q=np.array([0,yn-.140,Z(1.06)]);fijo([(*elip(q,(.021,.018,.020),7,10),R2)],'spine01','nudo','tela');[cinta(f'pico{i}','spine01',[q,q+[dx*.6,-.016,-l_*.45],q+[dx,-.012,-l_]],lambda t:.011+.021*np.sin(PI_*np.clip(t*.8+.05,0,1)),RO,th=.30,g=5,k=7,c=2,d=.9,up=(0,-1,.2),seg=2,nn=8) for i,(dx,l_) in enumerate(((.034,.080),(-.032,.066)))]
p,n_,_=sobre_prenda(JQ,frente(.78,.150,.03));n_=nor(n_*[1,1,.3]);cose(JQ,[(*tubo([p+n_*.008+[0,0,-.02],p+n_*.012+[0,0,.052]],.0046,m=6)[:2],GR),(*elip(p+n_*.012+[0,0,.066],(.0125,.006,.018),7,10),'#e4e8f2'),(*tubo([p+n_*.008+[.020,0,-.02],p+n_*.012+[.021,0,.040]],.0060,m=6)[:2],C2),(*placa(p+n_*.014+[.021,0,.066],[(-.007,-.026),(.007,-.026),(.007,.012),(0,.030),(-.007,.022)],.003),'#e4e8f2')],nom='cubiertos',mat='metal',ref=p)
# ---- mandil verde con bolsillo, bordado de trufa y lazo; cucharon, sarten y especias al cinto
md=lambda t,a,v:np.where((t>.92)[:,None],hx(V3),np.where((np.abs(np.abs(np.degrees(a))-66)<4)[:,None],hx(V3),np.where((np.abs(((np.degrees(a)/12)%1)-.5)>.44)[:,None],hx(V2),hx(VE))))
falda(.24,.46,.075,md,ang=(-78,78),off=.090,nc=9,seg=3,n='man',filas=24,nt=12,r=.045,forro=V2);M_=[o for o in OB if o['n']=='man'][0];mt=cKDTree(M_['V'])
def en_man(V_,F_,C_,nom,mat='tela'): _,i=mt.query(V_.mean(0));mete(nom,V_,F_,C_,mat,None,wc=[M_['wc'][i]]*len(V_))
j=np.argmin(np.linalg.norm(M_['V']-np.array([0,M_['V'][:,1].min(),Z(.24)-.17]),axis=1));p=M_['V'][j];v,f,c=une([(*caja(p+[0,-.008,-.01],(.082,.010,.050),giro(8),.2),V2),(*caja(p+[0,-.014,.042],(.086,.011,.0095),giro(8),.3),V3)]+[(*elip(p+[-.030,-.020,-.008],(.017,.007,.015),7,10),NE),(*elip(p+[-.024,-.024,-.002],(.005,.004,.005),5,6),'#6a5a5a')]+[(*tubo([p+[x,-.006,.03],p+[x*1.05,-.010,.098]],.0062,m=6)[:2],c_) for x,c_ in((.030,'#c89058'),(.052,GR))]+[(*elip(p+[.032,-.012,.112],(.015,.008,.021),8,10),'#c89058')]);en_man(v,f,c,'bolsoM')
ribete([elipse(.24,.094)(a) for a in np.linspace(0,2*PI_,40,endpoint=False)],.0095,V3,cier=True,alto=.022,nom='cintaM',m=8);q=espalda(.24,0,.075);fijo([(*elip(q,(.018,.015,.018),7,10),V3)]+[(*tubo([q,q+[s*.040,.010,.030],q+[s*.078,.012,.0],q+[s*.040,.010,-.020],q],.0110,up=(0,1,0),m=7)[:2],VE) for s in(1,-1)]+[(*tubo([q,q+[s*.022,.014,-.050],q+[s*.034,.022,-.110]],lambda t,qq:.0125*(1+.4*t),up=(0,1,0),m=6)[:2],VE) for s in(1,-1)],'spine05','lazoM','tela')
q=elipse(.20,.130)(1.30);fijo([(*torno(q+[.016,0,-.130],[(-.006,.0),(-.005,.056),(.008,.062),(.010,.054),(.002,.050),(.0,.0)],22,giro(0,82)),NE),(*tubo([q+[.012,0,-.070],q+[.006,0,.030]],.0085,m=8)[:2],GR),(*tubo([q+[.006+np.sin(z)*.004,np.sin(z)*.010,.040+np.cos(z)*.012] for z in np.linspace(0,2*PI_,13)],.0034,up=(1,0,0),m=5,cap=False)[:2],GR)],'spine05','sarten','metal')
G_=[];q0=elipse(.22,.112)
for i,a in enumerate((-1.60,-1.32,-1.04)): q=q0(a);G_+=[(*torno(q+[0,0,-.022],[(-.030,.0),(-.028,.018),(.018,.018),(.024,.012),(.032,.012)],12),['#e8b04a','#d8583a','#8ac050'][i]),(*torno(q+[0,0,.014],[(-.004,.014),(.010,.014),(.013,.0)],12),C2),(*torno(q+[0,0,-.026],[(-.008,.0186),(.010,.0186)],12),CR)]
fijo(G_,'spine05','especias','brillo')
# ---- pantalon de cocinero a cuadros pata de gallo, zuecos y pezunas
qd=lambda k_:(lambda Q,c:(.5-((np.floor(Q[:,0]/.030)+np.floor(Q[:,2]/.030)+np.floor(Q[:,1]/.030))%2))*.012)
pant(BL,z1=.14,t1=1.90,off=.018,ancho=(.7,.6,.014),sim=None,arr=1.0,dec=.8,sub=0,zonas=[(lambda Q,c:.0080-np.abs((Q[:,2]/.040)%1-.5)*.040,NE)]);aro('p',1.88,.016,.011,B2,alto=.018)
calza(NE,'#14101a',punta=RO,talon=RO,vira=RO,cordon=None,cana=.0,alto=.036,ancho=1.20)
garras('#3a2a2c',.018)
termina();caraw(ojo=('#1a4a2a','#3a7a4a','#a0e0b0'),piel=MR,sinojos=1,sinceja=1,sinboca=1,sinnariz=1,rubor=0,pest=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'trufo')
