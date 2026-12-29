cuerpo('glup',g='m',mus=.10,peso=.95,pier=-.75,hom=-.10,cint=-.9,H=.355,piel='#4ade9a',piel2='#1a8a6a',mano=.9,baj=.05)
VE,V2,V3,V4,V5,NE,BL,B2,RO,R2,MA,M2,M3,OR,ON,O3,AM,A2,AZ,A3,CU='#48dc98','#1fa474','#a4f8c8','#0f6a54','#e0ffec','#141c22','#fbfffc','#cfe4dc','#e03c4c','#981e34','#c848b8','#7c2478','#f29ae0','#f2be44','#a8741e','#ffeaa4','#d8f03c','#98b81c','#3aa0e0','#1c5c98','#7a4c30'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.42);yn=bon('neck01')[1];rg=np.random.default_rng(15)
def gel(V,N,s=0,fq=11): C=np.tile(hx(VE),(len(V),1));q=ruido3(V,fq,s);C[q>.22]=hx(V3);C[q<-.24]=hx(V2);C[N[:,2]<-.45]=hx(V2);C[(N[:,2]>.80)&(q>-.1)]=hx(V3);return C
# ---- cabeza-gota: baba redondeada con goterones, tres ojos, antenas con huesos, sonrisa con un solo diente
e=Esc(.0062);e.elip(E3(0,.0,.130),E3(.142,.126,.112),VE,k=.03).elip(E3(0,.0,.210),E3(.104,.098,.078),VE,k=.06).elip(E3(0,.0,.060),E3(.120,.112,.060),VE,k=.05)
for a_,l_,r_ in((-2.6,.08,.020),(-1.7,.11,.024),(-1.05,.06,.018),(1.2,.10,.022),(1.9,.07,.020),(2.8,.10,.024),(.62,.045,.014),(-.55,.05,.014)): b=E3(np.sin(a_)*.120,-np.cos(a_)*.110,.055);e.cap([b,b+[np.sin(a_)*.008,-np.cos(a_)*.008,-l_*.6],b+[np.sin(a_)*.006,-np.cos(a_)*.006,-l_]],[r_*.8,r_*.75,r_],VE,k=.020)
for c in((0,-.090,.226),(.068,-.098,.168),(-.068,-.098,.168)): e.elip(E3(*c),E3(.036,.034,.035),VE,k=.012).resta()
V,Tq=e.malla(7600);N=norm_(V,Tq);u=V/H_;C=gel(V,N,3);en_cabeza(V,Tq,C,'gota','brillo');fr2=V[:,1]<-.03*H_;Vf=V[fr2];t2=cKDTree(Vf[:,[0,2]]);pf=lambda x,z,o=.003:(lambda d,i:(Vf[i]*(1/(d+1e-4))[:,None]).sum(0)/(1/(d+1e-4)).sum()*[0,1,0]+[x*H_,-o,z*H_])(*t2.query([x*H_,z*H_],5));gestos(man=E3(0,-.050,.090),par=E3(0,-.095,.186))
for c,r_,mx,k1,k2,lad in((E3(0,-.0935,.226),.0400,.0,MA,M3,1),(E3(.068,-.1010,.168),.0385,.18,AZ,'#a0e0ff',1),(E3(-.068,-.1010,.168),.0385,-.18,'#e08a1c','#ffd45a',-1)): ojo3(c,r_*H_,(mx,-1,.02),'#fffffa',k1,k2,tam=.72,parp=V2,parp2=VE,ceja=8*(lad if mx else 0),lad=lad,sube=.52,baja=.74)
xs=np.linspace(-.074,.074,21);Vb=[];zc=lambda x:.108+.022*(abs(x)/.074)**2
for f_ in np.linspace(0,1,5): Vb+=[pf(x,zc(x)-.040*np.sqrt(max(0,1-(x/.076)**2))*(1-f_),.0035) for x in xs]
Vb=np.array(Vb);F_=[(i*21+j,i*21+j+1,(i+1)*21+j+1,(i+1)*21+j) for i in range(4) for j in range(20)];n0=normales(Vb,F_);F_=F_ if n0[:,1].mean()<0 else [q[::-1] for q in F_];C=np.tile(hx('#0c4a40'),(len(Vb),1));C[np.repeat(np.linspace(0,1,5),21)<.3]=hx(RO);cab([(Vb,F_,C),(*tubo(np.concatenate([Vb[-21:],Vb[1:20][::-1],Vb[-21:-20]]),.0060,up=(0,-1,0),m=7,cap=False)[:2],V2),(*caja(pf(-.022,.098,.007),E3(.0105,.0040,.0115),giro(0,6),.3),BL)]+[(*elip(pf(s*.100,.118,.0),E3(.016,.008,.011),8,12),'#ff9ab0') for s in(1,-1)],'bocaG','brillo');v,f=elip(E3(0,-.112,.056),E3(.050,.020,.012),8,14);en_cabeza(v,tri_(f),VE,'labG','brillo','man')
for i,(x,y,h_) in enumerate(((-.070,.0,.130),(.0,.030,.165),(.070,.0,.130))): b=E3(x,y,.262-.35*abs(x));k=f'anG{i}';L=np.array([b,b+[x*.4,-.010,h_*.5],b+[x*1.0,-.020,h_]]);cadena(k,'head',L+O,r=.015,g=.4,k=13,kf=.6,d=.84,c=0);LL=spl(L,14);v,f,c=une([(*tubo(LL,lambda t,q:.0125*(1.05-.45*t)*(1+.12*np.sin(t*20)),m=9)[:2],VE),(*elip(LL[-1]+[0,0,.010],(.0230,)*3,10,14),[AM,RO,AM][i]),(*elip(LL[-1]+[-.008,-.018,.018],(.006,.004,.005),5,7),BL)]);mete('antenaG',v+O,f,c,'brillo',None,wc=reparte(k,v+O))
# burbujas dentro y fuera
cab([(*elip(pf(x,z,-.004*0),E3(r_,r_*.5,r_),7,11),V5) for x,z,r_ in((.108,.176,.009),(.094,.214,.006),(-.112,.150,.008),(-.030,.272,.007),(.040,.070,.007),(-.090,.076,.010))],'burbG','brillo')
# chisterita roja ladeada
hc=E3(-.050,-.040,.276);Rh=giro(6,-24);T8=lambda v:hc+np.asarray(v,float)@Rh.T;v,f=torno([0,0,0],[(-.004,.0),(-.004,.052),(.002,.058),(.008,.052),(.010,.036),(.050,.034),(.066,.040),(.069,.036),(.069,0)],26);cab([(T8(v),f,RO),(*tubo(T8([[np.sin(t)*.0365,-np.cos(t)*.0365,.018] for t in np.linspace(0,2*PI_,27)]),lambda t,q:np.sqrt(1/((np.cos(q)/.003)**2+(np.sin(q)/.0095)**2)),up=Rh[:,2],m=7,cap=False)[:2],NE),(*tubo(T8([[np.sin(t)*.0565,-np.cos(t)*.0565,.002] for t in np.linspace(0,2*PI_,31)]),.0034,up=Rh[:,2],m=5,cap=False)[:2],OR)],'chistG','tela')
# ---- cuerpo de gelatina que se derrama: torso-campana con faldon ondulado, goterones y objetos terricolas flotando dentro
zs=P[:,2].min();n_=80;zz=np.linspace(Z(1.06),zs+.012,46);V_=[];tt=np.linspace(0,1,46);cz_=lambda t:np.interp(t,[0,.05,.14,.30,.50,.70,.86,.95,1],[.090,.175,.226,.244,.262,.290,.335,.385,.392])
for z,t in zip(zz,tt):
    r=cz_(t);w=suave((t-.42)/.5)
    for a in np.linspace(0,2*PI_,n_,endpoint=False): rr=r*(1+.075*w*np.sin(a*9+.6*np.sin(t*5))+.020*np.sin(a*5+t*7));V_.append([np.sin(a)*rr,cw0+.004-np.cos(a)*rr*(.80+.12*t),z])
V_=np.array(V_);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(45) for j in range(n_)];n0=normales(V_,F_);F_=F_ if ((V_-[0,cw0,0])*[1,1,0]*n0).sum(1).mean()>0 else [q[::-1] for q in F_];nn=normales(V_,F_);C=gel(V_,nn,7,5);t_=np.repeat(tt,n_);C[(t_>.93)]=hx(V3);
wB=pw(V_,k=12,solo={'spine01':1,'spine02':1,'spine03':1,'spine04':1,'spine05':1});
for i in range(12): cadena(f'gf{i}_','spine05',[np.array([np.sin(i*PI_/6)*r,cw0-np.cos(i*PI_/6)*r*.88,z]) for r,z in((.255,Z(-.02)),(.300,(Z(-.02)+zs)/2),(.38,zs+.02))],r=.06,g=3,k=13,kf=.5,d=.84,c=64)
zt=Z(-.02);top_=V_[:,2]>=zt;wc=[]
nmB=list(B) if not isinstance(B,list) else B
for i,p in enumerate(V_):
    if top_[i]: k=min(4,max(0,int((Z(1.0)-p[2])/((Z(1.0)-zt)/5))));wc.append(((nmB.index('spine0%d'%(k+1)) if 0 else 'spine0%d'%(k+1),1.),));continue
    a=(np.arctan2(p[0],-(p[1]-cw0))%(2*PI_))/(PI_/6);l=int(a)%12;f_=a-int(a);s_=min(1,int((zt-p[2])/((zt-zs)/2)-1e-6));wc.append(((f'gf{l}_',s_,1-f_),(f'gf{(l+1)%12}_',s_,f_)))
up=np.where(top_)[0]
def parte(sel,nom,**k): ids=np.where(sel)[0];m={v:i for i,v in enumerate(ids)};return ids,[tuple(m[x] for x in q) for q in F_ if all(sel[list(q)])]
filaT=int(np.argmin(np.abs(zz-zt)));sT=np.arange(len(V_))<(filaT+1)*n_;ids,ff=parte(sT,'');
wG=np.zeros((len(ids),len(B)));cs_=[Z(.95),Z(.72),Z(.48),Z(.24),Z(.02)]
for i,k in enumerate(ids):
    zq=V_[k,2];a_=np.interp(-zq,[-c for c in cs_],[0,1,2,3,4]);l=int(min(3,a_));wG[i,B.index('spine0%d'%(l+1))]=1-(a_-l);wG[i,B.index('spine0%d'%(l+2))]=a_-l
mete('gelTor',V_[ids],ff,C[ids],'brillo',wG);
sB=np.arange(len(V_))>=filaT*n_;ids,ff=parte(sB,'')
def wcB(p): a=(np.arctan2(p[0],-(p[1]-cw0))%(2*PI_))/(PI_/6);l=int(a)%12;f_=a-int(a);s_=int(p[2]<(zt+zs)/2);return ((f'gf{l}_',s_,1-f_),(f'gf{(l+1)%12}_',s_,f_))
mete('gelBajo',V_[ids],ff,C[ids],'brillo',None,wc=[wcB(p) for p in V_[ids]]);tB=cKDTree(V_)
sg_=lambda a,z,o=.0:(lambda i:(V_[i]+nn[i]*o,nn[i]))(tB.query([np.sin(a)*.3,cw0-np.cos(a)*.3,z])[1])
def dentro(a,z,L0,o=.004,nom='objeto',mat='brillo'):
    p,n=sg_(a,z,o);n=nor(n*[1,1,.4]);x=nor(np.cross([0,0,1],n));x=x if x@[np.cos(a),np.sin(a),0]>0 else -x;y=np.cross(n,x);y=y if y[2]>0 else -y;R=np.column_stack([x,-n,y]);v,f,c=une(L0);
    if np.linalg.det(R)<0: f=[q[::-1] for q in f]
    v=v@R.T+p
    if p[2]>zt: fijo([(v,f,c)],'spine0%d'%(1+min(4,max(0,int((Z(1.0)-p[2])/((Z(1.0)-zt)/5))))),nom,mat)
    else: mete(nom,v,f,c,mat,None,wc=[wcB(p)]*len(v))
co_=lambda r:(*elip([0,.004,0],(r,.008,r*1.05),8,20),V3)
dentro(-.42,Z(.36),[co_(.070),(*elip([0,-.010,0],(.050,.036,.050),12,18),AM),(*tubo([[-.044,-.030,.022],[-.018,-.047,.010],[.012,-.047,.014],[.042,-.030,.032]],.0040,m=5)[:2],BL),(*tubo([[-.040,-.028,-.028],[-.010,-.046,-.022],[.018,-.044,-.026],[.040,-.028,-.018]],.0040,m=5)[:2],BL),(*elip([-.016,-.045,.030],(.009,.004,.007),6,8),BL)],nom='pelotaG')
R9=giro(0,38);tn=[(*tubo([R9@np.array([0,-.006,-.050]),R9@np.array([0,-.006,.012])],.0062,m=7)[:2],ME_:='#c8d2de'),(*tubo([R9@np.array([np.cos(t)*.017,-.006,.030+np.sin(t)*.020]) for t in np.linspace(0,2*PI_,17)],.0052,up=(0,-1,0),m=6,cap=False)[:2],ME_)];dentro(.62,Z(.26),[co_(.062)]+tn+[(*elip(R9@np.array([0,-.004,.030]),(.014,.007,.017),8,12),'#e8eef4')],nom='cucharaG')
v,f=placa(np.zeros(3),estrella(.032,.55,8),.010);dentro(.30,Z(-.30),[co_(.054),(v+[0,-.006,0],f,OR),(*torno([0,-.014,0],[(-.004,.013),(.004,.013),(.0045,0)],14,giro(90)),NE)],nom='engraG')
dentro(-.95,Z(-.18),[co_(.056),(*caja([0,-.012,0],(.030,.012,.022),giro(0,-18),.25),RO),(*caja([0,-.026,0],(.018,.004,.012),giro(0,-18),.2),'#8ae0f0'),(*elip([.024,-.024,-.006],(.005,.004,.005),6,8),AM)],nom='radioG')
dentro(1.35,Z(.05),[co_(.058),(*torno([0,-.010,0],[(-.034,.0),(-.033,.016),(.004,.018),(.014,.008),(.034,.007),(.036,.010),(.040,.0)],14,giro(0,24)),AZ)],nom='botellaG')
dentro(-1.75,Z(-.35),[co_(.052),(*torno([0,-.012,0],[(-.006,.022),(.006,.022)],20,giro(90),cap=False),BL)],nom='tazaG');[dentro(a,z,[(*elip([0,-.002,0],(r_,r_*.5,r_),7,11),V5)],nom='burbG2') for a,z,r_ in((.05,Z(.12),.012),(-.15,Z(-.12),.016),(.9,Z(.55),.011),(-.75,Z(.62),.010),(.12,Z(-.52),.014),(-.6,Z(-.55),.012),(2.6,Z(.3),.016),(3.3,Z(-.2),.018),(2.1,Z(-.4),.013))]
G_=[];rw=cz_(tt[filaT]);zw=zz[filaT]
for i in range(18):
    a=i/18*2*PI_;o=np.array([np.sin(a),-np.cos(a)*(.80+.12*tt[filaT]),0]);b=np.array([0,cw0+.004,zw+.012])+o*(rw+.006);l_=.050+.060*(.5+.5*np.sin(i*2.7));G_.append((*tubo([b+[0,0,.05]-o*.02,b+[0,0,.012],b-[0,0,l_*.5]+o*.012,b-[0,0,l_]+o*.022],lambda t,q:.034*(.95+.10*t)*np.sqrt(np.clip(1-np.clip((t-.80)/.21,0,1)**2,.02,1)),m=10)[:2],VE if i%3 else V3))
fijo(G_,'spine05','goteron','brillo')
# ---- pajarita morada, tirante con etiquetas de precio, brazaletes y brazos de baba con goterones
p,n=sg_(0,Z(.80),.012);L=[]
for s in(1,-1): v,f,t,a_=tubo([p,p+[s*.040,-.010,.006],p+[s*.092,.004,.008]],lambda t,q:(.015+.036*t)*np.sqrt(1/((np.cos(q)/.42)**2+np.sin(q)**2)),up=(0,-1,0),m=12);L.append((v,f,np.where((np.hypot(np.sin(t*16),np.sin(a_*2))<.55)[:,None],hx(O3),hx(MA))))
fijo(L+[(*elip(p+[0,-.012,0],(.020,.016,.023),9,13),M2)],'spine01','pajG','tela')
for i,(a_,z,t0_,k) in enumerate(((.92,.80,12,BL),(-1.0,.44,-10,AM))): 
    p,n=sg_(a_,Z(z),.004);k_=f'et{i}';cadena(k_,'spine02',np.array([p,p-[0,.006,.04],p-[0,.008,.09]]),r=.02,g=7,k=7,kf=.6,d=.88,c=0);R=giro(0,t0_,np.degrees(a_)*.9);v,f=placa(np.zeros(3),[(-.026,-.036),(.026,-.036),(.026,.020),(0,.040),(-.026,.020)],.005);c0=p-[0,.004,.070];G_=[(v@R.T+c0+n*.010,f,k),(*tubo([p,c0+R@np.array([0,0,.030])+n*.010],.0024,m=4)[:2],CU),(*tubo([c0+n*.010+R@np.array([.010,-.007,.010]),c0+n*.010+R@np.array([-.008,-.007,.008]),c0+n*.010+R@np.array([.008,-.007,-.010]),c0+n*.010+R@np.array([-.010,-.007,-.014])],.0030,m=5)[:2],R2),(*tubo([c0+n*.010+R@np.array([0,-.007,.018]),c0+n*.010+R@np.array([0,-.007,-.022])],.0024,m=5)[:2],R2)];v,f,c=une(G_);mete('etiq',v,f,c,'plas',None,wc=reparte(k_,v))
def gz(Q,c): return (ruido3(Q,12,5)-.18)*.03
fijo([(*elip(rama(q,'b')(.10),(.086,.082,.084),14,20),VE) for q in 'L'],{'upperarm01.L':.7,'spine01':.3},'homG','brillo');fijo([(*elip(rama(q,'b')(.10),(.086,.082,.084),14,20),VE) for q in 'R'],{'upperarm01.R':.7,'spine01':.3},'homG','brillo');funda2('b',.16,9,lambda Q,c:.026+.010*np.sin(bz(c)*7)-.016*suave((bz(c)-1.7)/.3),VE,nom='brazoG',suav=8,sub=1,dec=.6,mat='brillo',gl=.5,zonas=[(gz,V3),(lambda Q,c:(ruido3(Q,12,9)-.24)*.03,V2)]);X['unas']=None
for s in 'LR':
    fn=rama(s,'b');G_=[]
    for t_,l_ in((.55,.060),(.85,.045),(1.25,.050),(1.55,.035)): b=fn(t_)-[0,0,.050];G_.append((*tubo([b+[0,0,.02],b,b-[0,0,l_]],lambda t,q:.0155*(.8+.35*t)*np.sqrt(np.clip(1-np.clip((t-.84)/.17,0,1)**2,.03,1)),m=9)[:2],VE))
    fijo(G_[:2],{'upperarm01.'+s:1},'gotaB','brillo');fijo(G_[2:],{'lowerarm01.'+s:1},'gotaB2','brillo')
aro('b',1.72,.030,.0100,OR,alto=.016,mat='metal');sincuerpo();[TAPA.append(('pie',s)) for s in 'LR'];X['suela']=0
v,f=torno([0,cw0+.004,zs],[(.0,.0),(.0,.40),(.014,.405),(.020,.36)],60,None,sy=.92);k_=np.where((np.sin(np.arctan2(v[:,0],v[:,1])*7)>.2)[:,None],hx(V3),hx(VE));fijo([(v,f,k_)],'spine05','charco','brillo') if 0 else None
cuelloB(.105,VE,mat='brillo',z_=.98)
print("BB",[(o["n"],np.round(np.abs(np.asarray(o["V"])).max(0),2).tolist()) for o in OB if np.abs(np.asarray(o["V"])).max()>1.3])
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=VE)
