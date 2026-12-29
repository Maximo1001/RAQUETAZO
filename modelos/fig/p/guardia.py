cuerpo('guardia',g='m',mus=.80,peso=.42,pier=.36,hom=.42,cint=.3,H=.285,piel='#d8a078')
cabeza();ME,M2,OS,O2,RO,R2,OR,ON,AZ,CU='#ccd4e6','#a2aeca','#5a6488','#3e4668','#b0284a','#7a1634','#f0c040','#a8761e','#2e3870','#5a3a28'
# ---- yelmo de una pieza: calva con cresta, visera con respiraderos, gorjal y ojos en la rendija
e=Esc(.0055);c0=np.array([0,.004,.50*HC]);e.elip(c0,[.128,.146,.168],ME,k=.02);e.cap([[0,-.150,.62*HC],[0,-.125,.92*HC],[0,.0,1.09*HC],[0,.125,.88*HC],[0,.150,.55*HC]],[.010,.016,.020,.016,.010],ME,k=.03,n=16);e.elip([0,-.085,.36*HC],[.098,.095,.105],ME,k=.03);e.cap([[0,-.186,.50*HC],[0,-.206,.32*HC],[0,-.165,.10*HC]],[.012,.020,.014],ME,k=.05)
Vy,Ty=e.malla(3000);ny=norm_(Vy,Ty)
Cy=np.tile(hx(ME),(len(Vy),1))
def supY(a,z_,al=.002):
    a=np.radians(a);d=np.array([np.sin(a),-np.cos(a),0]);q=Vy-[0,0,z_*HC];r=np.hypot(q[:,0]*d[1]-q[:,1]*d[0],q[:,2]);i=np.argmin(r+np.where(q@d<.05,9,0));o=np.argsort(np.linalg.norm(Vy-Vy[i],axis=1))[:12];return Vy[o].mean(0)+nor(ny[o].mean(0))*al
tir=lambda L,w,h:tubo(np.array(L),lambda t,q:np.sqrt(1/((np.cos(q)/w)**2+(np.sin(q)/h)**2)),up=lambda q:q*[1,1,0],m=8)[:2]
hu=[];bo=[]
ZL=lambda a:.545+.030*(abs(a)/60)**2
L=[supY(a,ZL(a),.0015) for a in np.linspace(-60,60,25)];hu.append((*tir(L,.006,.0145),'#0b0c1a'))
for q in(.021,-.021): bo.append((*tir([supY(a,ZL(a)+q/HC,.003) for a in np.linspace(-64,64,25)],.0065,.0060),M2))
for z_,L_ in((.40,(14,30,46)),(.325,(16,32,48)),(.25,(14,30))):
    for a in L_:
        for q in(1,-1): hu.append((*tir([supY(q*(a-5),z_+.012,.001),supY(q*a,z_,.0015),supY(q*(a+5),z_-.004,.001)],.0045,.0058),'#0b0c1a'))
bo.append((*tir([supY(0,z,.002) for z in np.linspace(.50,.14,12)],.0075,.0075),OR))
cab(hu,'rendija','plas');cab(bo,'viseraB','metal')
cab([(Vy,[tuple(t) for t in Ty],Cy)],'yelmo','metal')
cab([(*tubo(np.array([[np.sin(a)*(.133 if abs(a)<2.6 else .130),-np.cos(a)*.152+.004-(.034*np.cos(a)**4 if np.cos(a)>0 else 0),(.625-.02*np.cos(a))*HC] for a in np.linspace(-PI_,PI_,41)]),.0082,up=lambda q:q*[1,1,0],m=7,cap=False)[:2],OR)]+[(*torno([s*.130,.0,.60*HC],[(-.008,.022),(.006,.024),(.012,.016),(.013,0)],14,giro(0,s*90)),OR) for s in(1,-1)]+[(*tubo(np.array([[np.sin(a)*.118,-np.cos(a)*.128,(.02-.03*np.cos(a))*HC] for a in np.linspace(-PI_,PI_,33)]),.0105,up=(0,0,1),m=7,cap=False)[:2],OR)],'filosY','metal');cab([(*elip(supY(s*17,.548,.006),(.0125,.005,.0075),6,10),'#ffe27a') for s in(1,-1)],'ojosY','luz')
# penacho doble con plumas rizadas
cab([(*torno([0,.030,1.10*HC],[(-.012,.018),(.0,.021),(.026,.014),(.028,0)],12),OR)],'portap','metal')
for i,(dx,l,w,c1) in enumerate(((0,1.,.040,RO),(.028,.86,.034,'#d8405e'),(-.028,.86,.034,R2))):
    b=np.array([0,.030,1.16*HC]);L=np.array([b,b+[dx*.5,-.03,.085*l],b+[dx*1.2,.03,.160*l],b+[dx*1.8,.15,.165*l],b+[dx*2.0,.235,.085*l],b+[dx*2.0,.25,-.01]]);k=f'pl{i}';cadena(k,'head',spl(L,5)+O,r=.03,g=1.6,k=10,kf=.6,d=.88,c=0);LL=spl(L,17);v,f,t,a=tubo(LL,lambda t,q:(w*np.sin(PI_*np.clip(t*.86+.12,0,1))**.7*(1+.16*np.sin(t*70))+.001)*np.sqrt(1/((np.cos(q)/.42)**2+np.sin(q)**2)),up=(1,0,0),m=8);mete(k,v+O,f,np.where((np.abs(np.sin(a))<.3)[:,None],hx(claro(c1,.3)),hx(c1)),'tela',None,wc=reparte(k,v+O))
# ---- cota de malla, tabardo partido con corona, y armadura
mal=lambda t,a,v:np.where(((np.sin(v[:,0]*260)*np.sin(v[:,2]*260))>0)[:,None],hx(OS),hx(O2));CT=top(OS,z0=-.05,manga=1.80,cuello=.02,off=.013,nom='cota',arr=.5,sub=0,dec=.6,zonas=[(lambda Q,c:.0045-np.abs((Q[:,2]/.019)%1-.5)*.019,O2)],oculta=[lambda Q,c:np.where(bw(c)>.12,-1,np.minimum(Q[:,2]-Z(.12),Z(1.02)-Q[:,2]))])
tbC=lambda Q,c:np.minimum(np.where(bw(c)>.36,-1,Q[:,2]-Z(.05)),np.minimum(c_cuello(Q,-.016,.4,.03,.06),(.32-bw(c))*.2))
TB=prenda('tabardo',tbC,.026,AZ,mat='tela',gl=.0,suav=16,dec=.34,pliegues=arruga(1.1),zonas=[(lambda Q,c:-Q[:,0],RO)],borde=.012,forro=R2,sim=dict(frames=16,sobra=.03,rig=12));[filo(TB,l,.0062,OR,alto=.009,nom='galT',mat='metal') for l in TB.lz]
p,n_,_=sobre_prenda(TB,frente(.70,0,.02));n_=nor(np.array([0,-1,.12]));ux=nor(np.cross(n_,[0,0,1])*-1);uz=nor(np.cross(ux,n_));uz=uz*np.sign(uz[2]);CR_=lambda x,z,y=.013:p+ux*x+uz*z+n_*(y-1.2*x*x)
cose(TB,[(*tubo([CR_(x,-.026) for x in np.linspace(-.050,.050,9)],lambda t,q:np.sqrt(1/((np.cos(q)/.006)**2+(np.sin(q)/.0125)**2)),up=lambda q:n_,m=8)[:2],OR)]+[(*tubo([CR_(x*.90,-.018),CR_(x,h*.5),CR_(x*1.10,h)],lambda t,q,g_=g_:g_*(1-t*.82),m=8)[:2],OR) for x,h,g_ in((-.044,.030,.0125),(-.022,.022,.011),(0,.044,.014),(.022,.022,.011),(.044,.030,.0125))]+[(*elip(CR_(x*1.10,h+.004),.0078,6,9),'#fff2b8') for x,h in((-.044,.030),(0,.044),(.044,.030))]+[(*elip(CR_(x,-.026,.021),.0068,6,9),c_) for x,c_ in((-.030,'#e8405e'),(0,'#5ab8f0'),(.030,'#e8405e'))],nom='corona',mat='metal',ref=p)
fr=lambda t,a,v:np.where((t>.90)[:,None],hx(OR),np.where(((v[:,0]>0))[:,None],hx(AZ),hx(RO)));falda(.08,.44,.08,fr,ang=(-58,58),off=.032,nc=6,seg=3,n='tab',filas=14,r=.045,forro=R2);falda(.08,.44,.08,fr,ang=(122,238),off=.032,nc=5,seg=3,n='tab2',filas=12,forro=R2);falda(.08,.26,.06,lambda t,a,v:np.where((np.sin(t*60)>0)[:,None],hx(OS),hx(O2)),off=.020,nc=10,seg=1,n='cotaF',filas=14)
cinto(.12,CU,off=.042,alto=.020,heb='caja',heb_col=OR,tach=ON)
hombr2(ME,OR,r=.092,n=3,col2=M2,rem=ON,dz=.018);placasB(ME,(OR,.0050,.0065,'metal'),tr=((.52,.88),(1.14,1.80)),off=.021);guante(OS,1.78,off=.008);dorso(ME,(.007,.034,.032),mat='metal',fuera=.021)
pant(OS,z1=.02,t1=1.98,off=.009,sim=None,arr=0,dec=.35,sub=0,zonas=[(lambda Q,c:.0045-np.abs((Q[:,2]/.019)%1-.5)*.019,O2)]);placasB(ME,(OR,.0055,.0075,'metal'),tr=((.44,.86),(1.14,1.90)),off=.021,k='p',cop=.064)
calza(ME,O2,punta=M2,vira=OR,cordon=None,cana=.030,alto=.024,ancho=1.02,puntera=.030,afila=.7,dientes=0,mat='metal',zonas=[(lambda v,y,z,x,k_=k_:.0022-np.abs(y-k_)*.2,OS) for k_ in(.34,.44,.54)])
termina();caraw(**{**HOMBRE,**dict(sinojos=1,sinboca=1,sinnariz=1,sinceja=1)})
