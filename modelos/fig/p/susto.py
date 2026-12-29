cuerpo('susto',g='m',mus=.05,peso=.35,pier=-.30,hom=-.25,cint=-.4,H=.350,piel='#eaf4fc',piel2='#a8c4e0',mano=.8,baj=.05)
BL,B2,B3,B4,NE,AZ,A2,A3,RS,R2,CR,C2,OR,ON,O3,MA,M2,VE,TU='#f6fbff','#cfe2f2','#9cbcd8','#6a8cb4','#1c2240','#4a78d0','#2a4688','#9ac0f8','#ffb0be','#e87a94','#ffe8b8','#e8c07a','#f2be44','#a8741e','#ffeaa4','#a07ae0','#6a48a8','#7ac890','#5ac8c8'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.40);yn=bon('neck01')[1];rg=np.random.default_rng(22);cw=cw0
# ---- cabeza bajo la sabana: tela que cae en pliegues, ojos timidos enormes, boquita, coloretes
def sab(z): return np.interp(z,[-.10,-.04,.02,.08,.14,.20,.250,.278,.290],[.205,.172,.146,.136,.134,.120,.084,.040,0])
n_=96;zz=np.concatenate([np.linspace(-.100,.20,34),np.linspace(.21,.290,16)]);V_=[]
for z in zz:
    r=sab(z);w=suave((.085-z)/.16)
    for a in np.linspace(0,2*PI_,n_,endpoint=False): fr=np.exp(-((((a+PI_)%(2*PI_))-PI_)/.9)**2);k=1+.075*w*np.sin(a*10+1.2*np.sin(a*2))*(1-.6*fr)+.012*np.sin(a*4+z*20);V_.append([np.sin(a)*r*k,-np.cos(a)*r*k*.98-.010*fr*(z<.2)*(z>.02),z+(.020*np.sin(a*5+.7)*w)])
V=np.array(V_)*H_;F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(len(zz)-1) for j in range(n_)];N=normales(V,F_);C=np.tile(hx(BL),(len(V),1));zt_=np.repeat(zz,n_);aa=np.tile(np.linspace(0,2*PI_,n_,endpoint=False),len(zz));C[(np.sin(aa*10+1.2*np.sin(aa*2))<-.45)&(zt_<.05)]=hx(B2);C[zt_<-.088]=hx(B3);C[(ruido3(V,12,3)>.34)]=hx(B2);cab([(V,F_,C),(V*.985,[q[::-1] for q in F_],B4)],'sabana','tela');tr=cKDTree(V);pj=lambda p,o=.002:(lambda i:V[i]+N[i]*o)(tr.query(p)[1]);gestos(man=E3(0,-.10,.100),par=E3(0,-.122,.152))
for s in(1,-1):
    c=E3(s*.050,-.118,.152);v,f=elip([0,0,0],E3(.038,.017,.050),18,26);C=np.tile(hx(NE),(len(v),1));C[(v[:,2]<-.012*H_)&(np.hypot(v[:,0]/.024,v[:,2]/.034)<H_*1.)]=hx('#3a4c8c');C[(v[:,2]<-.024*H_)&(np.hypot(v[:,0]/.020,v[:,2]/.036)<H_*1.)]=hx('#6a88d0');en_cabeza(v@giro(0,0,s*20).T+c,tri_(f),C,'ojoS','brillo',gl=.0);cab([(*elip(c+E3(-.008,-.0165,.016),E3(.0125,.003,.0150),8,12),'#ffffff'),(*elip(c+E3(.011,-.0155,-.012),E3(.0048,.0025,.0055),6,9),'#ffffff')],'brilloS','luz')
    a=np.linspace(-PI_/2,PI_/2,15);v2=np.array([[np.sin(x)*1.10,-np.cos(x)*np.sin(g)*1.14,np.cos(x)*np.cos(g)*1.10] for g in np.linspace(np.radians(-70),np.radians(26),7) for x in a]);f2=[(i*15+j,i*15+j+1,(i+1)*15+j+1,(i+1)*15+j) for i in range(6) for j in range(14)];en_cabeza((v2*E3(.038,.017,.050))@giro(0,-s*10,s*20).T+c,tri_(f2),B2,'parS','tela','par')
    gordo([E3(s*.022,-.126,.222),E3(s*.050,-.122,.218),E3(s*.080,-.104,.202)],.013,.009,col=B4,pt=B4,n=9,punta=.3,ref=E3(0,0,.15));cab([(*elip(pj(E3(s*.090,-.11,.108),.0),E3(.0185,.006,.0125),8,12,giro(0,0,s*36)),RS)],'colS','piel')
cab([(*elip(pj(E3(0,-.14,.106),-.003),E3(.0115,.007,.0135),9,13),NE),(*elip(pj(E3(0,-.14,.101),-.000),E3(.0070,.005,.0060),7,10),R2)],'bocaS','piel');v,f=elip(pj(E3(0,-.14,.086),-.002),E3(.014,.006,.006),7,10);en_cabeza(v,tri_(f),BL,'labS','tela','man')
# mechoncito que se escapa y remiendo en la sabana
def puntada(p,x,y,n,k,l=.010): return [(*tubo([p+x*a_-y*l*.0+x*0+y*l,p+x*a_-y*l],.0022,m=4)[:2],k) for a_ in n]
p=pj(E3(.090,-.080,.000),.004);nn_=nor(p*[1,1,.0]);R=np.column_stack([nor(np.cross([0,0,1],nn_)),-nn_,[0,0,1.]]);v,f=placa(np.zeros(3),[(-.026,-.024),(.024,-.028),(.028,.022),(-.022,.026)],.004);f=f if np.linalg.det(R)>0 else [q[::-1] for q in f];cab([(v@R.T+p,f,A3)]+[(*tubo([p+R@np.array([x_*.8,-.006,z_*.8]),p+R@np.array([x_*1.25,-.004,z_*1.25])],.0022,m=4)[:2],NE) for x_,z_ in((-.026,0),(.027,0),(0,-.026),(0,.025),(-.026,-.018),(.027,.016),(-.014,.026),(.014,-.027))],'remienda','tela')
# ---- gorro de dormir larguisimo a rayas con borla y luna, puños de borreguito
hc=E3(0,.006,.236);Rh=giro(-10,-6);T8=lambda v:hc+np.asarray(v,float)@Rh.T
LG=np.array([[0,0,.0],[.010,.006,.060],[.040,.022,.120],[.100,.044,.150],[.160,.060,.110],[.190,.066,.030],[.196,.066,-.060]])*H_;LG=T8(LG);cadena('gor','head',np.array([LG[2],LG[3],LG[4],LG[5],LG[6]])+O,r=.03,g=5,k=8,kf=.6,d=.88,c=1|2);LL=spl(LG,46);v,f,t,a_=tubo(LL,lambda t,q:np.interp(t,[0,.12,.30,.55,.80,1],[.108,.104,.080,.052,.034,.020])*H_*(1+.03*np.sin(q*5+t*20)),up=(0,-1,0),m=22);k_=np.where((np.sin(t*2*PI_*7)>.15)[:,None],hx(AZ),hx(A3));k_=np.where((np.abs(np.sin(t*2*PI_*7)-.15)<.16)[:,None],hx(BL),k_);wc=reparte('gor',v+O);hs=np.where(t<.30)[0];w0=np.zeros((len(v),len(B)));w0[:,B.index('head')]=1;sel=t<.32;ids=np.where(sel)[0];m_={x:i for i,x in enumerate(ids)};ff=[tuple(m_[x] for x in q) for q in f if all(sel[list(q)])];cab([(v[ids],ff,k_[ids])],'gorroS','tela');sel=t>.26;ids=np.where(sel)[0];m_={x:i for i,x in enumerate(ids)};ff=[tuple(m_[x] for x in q) for q in f if all(sel[list(q)])];mete('gorroS2',v[ids]+O,ff,k_[ids],'tela',None,wc=[wc[i] for i in ids])
c=LL[-1]-[0,0,.026];PM=[(*elip(c,(.030,)*3,9,14),B2)]
for i in range(90): z=1-2*(i+.5)/90;q=i*2.39996;s_=np.sqrt(1-z*z);d=np.array([s_*np.cos(q),s_*np.sin(q),z]);PM.append((*tubo([c+d*.022,c+d*.046*rg.uniform(.9,1.1)],lambda t,qq:.0085*(1-.45*t),m=5)[:2],[BL,BL,B2][i%3]))
v,f,k_=une(PM);mete('borlaS',v+O,f,k_,'pelo',None,wc=reparte('gor',v+O));G_=[]
for f_,(z_,r_) in enumerate(((-.004,.112),(.014,.114))):
    for i in range(24): q=(i+.5*f_)/24*2*PI_;G_.append((*elip(T8([np.sin(q)*r_*H_,-np.cos(q)*r_*H_,z_*H_]),(.0185,.0185,.0175),7,10),[BL,B2,BL][(i+f_)%3]))
cab(G_,'borreS','pelo');v,f=placa(np.zeros(3),[(np.cos(t)*.024,np.sin(t)*.024) for t in np.linspace(.9,2*PI_-.9,15)]+[(np.cos(t)*.018+.008,np.sin(t)*.0195) for t in np.linspace(2*PI_-1.15,1.15,13)],.005);p=T8([-.020*H_,-.108*H_,.058*H_]);cab([(v@(Rh@giro(-20,0)).T+p,f,O3)],'lunaS','tela')
# ---- sabana-cuerpo: campana de tela con bajo ondulado, mangas que cubren los brazos, remiendos, parches y zurcidos
def kf(t,a,v): d=np.degrees(a);C=np.tile(hx(BL),(len(t),1));C[(np.sin(a*13+1.3*np.sin(a*2))<-.55)&(t>.18)]=hx(B2);C[(ruido3(v,9,5)>.32)]=hx(B2);C[t>.955]=hx(B3);return C
zs=P[:,2].min();l_=Z(.12)-zs-.035
def rec(a,t): e_=elipse(.12,.034)(a);o=np.array([np.sin(a),-np.cos(a),0]);w=suave(t*1.2);return np.array([e_[0],e_[1],Z(.12)-l_*t])+o*(.185*t**1.15+.026*w*np.sin(a*13+1.3*np.sin(a*2)))+[0,0,.030*np.sin(a*6+.4)*suave((t-.7)/.3)]
panel('fsu','pelvis',None,None,BL,(0,360),nc=14,seg=3,filas=40,rec=rec,nt=44,tabla=.0005,g=2.5,k=8,kf=.5,d=.88,forro=B4,pat=kf,r=.05)
TS=top(BL,z0=-.02,manga=1.55,cuello=-.01,off=lambda Q,c:.026+.012*np.sin(np.arctan2(Q[:,0],-(Q[:,1]-cw0))*9)*(bw(c)<.4)*np.clip((.5-c['z'])/.4,0,1)+.030*np.clip(bz(c)/1.4,0,1)*(bw(c)>.35),arr=1.4,dec=.42,sub=1,nom='sabT',sim=dict(frames=16,sobra=.07,rig=8),zonas=[(lambda Q,c:(ruido3(Q,9,5)-.32)*.03,B2)])
mangaG(lambda t,u,v:np.where((t>.93)[:,None],hx(B3),np.where((np.sin(u*14+t*3)<-.6)[:,None],hx(B2),hx(BL))),t0=1.02,t1=1.98,r0=.066,r1=.084,cae=.20,forro=B4,canto=B2,n='msu',ond=.012)
def parS(base,ang,z,k,w,h,gr_=8):
    p,n=enfal(base,ang,z,.007);n=nor(np.asarray(n));x=nor(np.cross([0,0,1],n));y=np.cross(n,x);R=np.column_stack([x,-n,y])@giro(0,gr_);v,f=placa(np.zeros(3),[(-w,-h),(w*.95,-h*1.05),(w*1.05,h),(-w*.96,h*1.04)],.004);f=f if np.linalg.det(R)>0 else [q[::-1] for q in f];L=[(v@R.T+p,f,k)];bd=[(-w,z_) for z_ in(-h*.6,0,h*.6)]+[(w,z_) for z_ in(-h*.6,0,h*.6)]
    L+=[(*tubo([p+R@np.array([x_*.76,-.007,z_]),p+R@np.array([x_*1.24,-.005,z_])],.0028,m=5)[:2],NE) for x_,z_ in bd]+[(*tubo([p+R@np.array([x_,-.007,sg*h*.76]),p+R@np.array([x_,-.005,sg*h*1.24])],.0028,m=5)[:2],NE) for x_ in(-w*.5,0,w*.5) for sg in(1,-1)];
    return L,p,R
G_=[]
for ang,z,k,w,h,g_ in((-32,Z(-.30),A3,.048,.044,10),(26,Z(-.62),RS,.044,.050,-8),(74,Z(-.28),CR,.042,.042,14),(-88,Z(-.70),MA,.046,.044,-12),(150,Z(-.45),A3,.052,.048,8),(214,Z(-.72),CR,.044,.046,-10)): L,p,R=parS('fsu',ang,z,k,w,h,g_);G_+=L
L,p,R=parS('fsu',26,Z(-.62),RS,.044,.050,-8);v,f=placa(np.zeros(3),[(0,-.024),(.022,.004),(.018,.017),(.007,.018),(0,.010),(-.007,.018),(-.018,.017),(-.022,.004)],.004);G_.append((v@R.T+p+R@np.array([0,-.006,0]),f if np.linalg.det(R)>0 else [q[::-1] for q in f],R2));cosef('fsu',G_,'parchesS','tela')
# ---- almohada de compañia abrazada al costado con cara bordada, zapatillas de conejito, farolillo de noche
b=elipse(.18,.110)(1.18);cadena('alm','spine05',np.array([b,b-[-.01,0,.06],b-[-.02,0,.15]]),r=.06,g=6,k=9,kf=.6,d=.86,c=64);c=b+[.030,-.020,-.060];R=giro(0,-14,40);n_=17;g=np.linspace(-1,1,n_);V_=[];
for sg in(1,-1):
    for x in g:
        for z in g: th=.046*np.sqrt(max(0,(1-x**4)*(1-z**4)))+.002;V_.append([x*.092*(1-.10*(1-z*z)*0+.10*z*z*abs(x)),-sg*th,z*.070*(1+.12*x*x)])
V_=np.array(V_);M_=n_*n_;F_=[]
for i in range(n_-1):
    for j in range(n_-1): q=(i*n_+j,i*n_+j+1,(i+1)*n_+j+1,(i+1)*n_+j);F_+=[q[::-1],tuple(k+M_ for k in q)]
n0=normales(V_,F_);F_=F_ if (V_*n0).sum(1).mean()>0 else [q[::-1] for q in F_];cc=np.where((np.abs(((V_[:,0]/.036+.25)%1)-.5)<.16)[:,None],hx(C2),hx(CR));G_=[(V_@R.T+c,F_,cc)]+[(*elip(c+R@np.array([sx*.090,0,sz*.068]),(.014,.010,.014),7,10),O3) for sx in(1,-1) for sz in(1,-1)]+[(*elip(c+R@np.array([sx*.026,-.050,.010]),(.0065,.004,.0085),7,10),NE) for sx in(1,-1)]+[(*tubo([c+R@np.array([np.sin(t)*.012,-.051,-.008-np.cos(t)*.008]) for t in np.linspace(-1.3,1.3,9)],.0024,m=5)[:2],NE)]+[(*elip(c+R@np.array([sx*.044,-.047,-.006]),(.009,.003,.006),6,9),RS) for sx in(1,-1)];v,f,k_=une(G_);mete('almohada',v,f,k_,'tela',None,wc=reparte('alm',v))
for s in 'LR':
    sg=1 if s=='L' else -1;q=P[cuer][(wf[s][cuer]>.5)];xc=q[:,0].mean();yb=bon('foot.'+s)[1];z_=q[:,2].min();e=Esc(.0060);e.elip([xc,yb-.060,z_+.044],[.062,.110,.046],AZ,k=.02).elip([xc,yb-.0,z_+.060],[.056,.060,.050],AZ,k=.03);e.caja([xc,yb-.04,z_-.058],[.4,.4,.060],A2,k=.005).resta();v,t=e.malla(1300);L=[(v,[tuple(i) for i in t],e.colores(v,.005))]+[(*elip([xc+sx*.028,yb-.040,z_+.100],(.013,.030,.034),8,12,giro(-34,sx*12)),A3) for sx in(1,-1)]+[(*elip([xc+sx*.028,yb-.052,z_+.098],(.007,.026,.026),7,10,giro(-34,sx*12)),RS) for sx in(1,-1)]+[(*elip([xc+sx*.024,yb-.146,z_+.064],(.0065,.005,.008),6,9),NE) for sx in(1,-1)]+[(*elip([xc,yb-.168,z_+.050],(.009,.006,.006),6,9),RS),(*elip([xc,yb+.058,z_+.050],(.022,)*3,8,12),BL)];fijo(L,{'foot.'+s:1},'conejS','pelo');TAPA.append(('pie',s))
X['suela']=0;X['unas']=None;cuelloB(.090,B2,mat='tela',z_=.98)
TAPA.append(('m',(lambda c:np.maximum(c['pLw'],c['pRw'])>.3)(coord(P,W))));funda2('p',1.2,1.96,.006,B2,nom='pierS',dec=.7,sub=0)
b=elipse(.20,.080)(-1.15);cadena('noc','spine05',np.array([b,b-[0,0,.07],b-[0,0,.15]]),r=.04,g=7,k=8,kf=.6,d=.88,c=64);c=b-[.02,.02,.120];v,f=placa(np.zeros(3),estrella(.044,.56),.022);v,f,k_=une([(v+c,f,O3),(*elip(c+[-.013,-.014,.006],(.005,.004,.006),6,8),NE),(*elip(c+[.013,-.014,.006],(.005,.004,.006),6,8),NE),(*tubo([c+[np.sin(t)*.009,-.014,-.006-np.cos(t)*.006] for t in np.linspace(-1.3,1.3,9)],.0020,m=5)[:2],NE),(*tubo([b,c+[0,0,.040]],.0034,m=5)[:2],A2)]);mete('luzNoche',v,f,k_,'luz',None,wc=reparte('noc',v))
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=BL)
