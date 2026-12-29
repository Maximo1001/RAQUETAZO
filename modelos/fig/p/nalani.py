cuerpo('nalani',g='f',mus=.55,peso=.42,pier=.20,hom=-.05,cint=.42,H=.284,piel='#bd7a4a',piel2='#84502e',mano=.5)
cabeza(mand=1.0,nariz=.85,narizx=1.25,labio=1.15,moflete=1.03,pomulo=.5)
PE,P2,P3,RO,R2,RS,VE,V2,V3,V4,BL,AM,NA,CO,C2,TU,MA,M2,CR='#3e2420','#281614','#7a4632','#ec3048','#a81c34','#ff8eaa','#3ea24c','#24703a','#7cce4c','#b8e868','#fffaf0','#ffd23a','#ff8a34','#f8e6cc','#d8b48c','#34c8c4','#9a5c30','#6a3c20','#f6e8d0'
yn=bon('neck01')[1]
def hib(p,r,c1,N,c2=None,pis=AM):
    """hibisco: cinco petalos ondulados, garganta oscura y pistilo largo"""
    p=np.asarray(p,float);N=nor(N);x=nor(np.cross(N,[.2,.3,1]));y=np.cross(N,x);L=[]
    for i in range(5):
        q=i*2*PI_/5+.3;d=x*np.cos(q)+y*np.sin(q);s_=np.cross(N,d);T_=np.linspace(0,1,6);U_=np.linspace(-1,1,5);an=r*.62*np.sin(PI_*np.clip(T_*.70+.10,0,1))**.8;V_=np.concatenate([p+np.outer(T_*r,d)+np.outer(an*u*(1+.0*T_),s_)+np.outer(r*(.30*np.sin(T_*PI_*.62)-.10*u*u*T_+.05*np.sin(u*6)*T_),N) for u in U_]);F0=[(a*6+b,(a+1)*6+b,(a+1)*6+b+1,a*6+b+1) for a in range(4) for b in range(5)];n0=normales(V_,F0);F0=F0 if (n0@N).mean()>0 else [f[::-1] for f in F0];tt=np.tile(T_,5);C_=np.where((tt<.25)[:,None],hx(c2 or oscuro(c1,.4)),hx(c1));C_=mix(C_,claro(c1,.35),suave((tt-.55)/.45)*.6);L.append((np.concatenate([V_,V_-N*.0025]),F0+[tuple(k+30 for k in f[::-1]) for f in F0],np.concatenate([C_,C_*.85])))
    e=p+N*r*.85+x*r*.18;L.append((*tubo([p,p+N*r*.45,e],r*.055,m=5)[:2],pis));L+=[(*elip(e-N*r*.10*j+(x*np.cos(j*2.2)+y*np.sin(j*2.2))*r*.08,(r*.065,)*3,4,6),'#fff0a0' if pis==AM else AM) for j in range(4)];return L
# ---- melena larga ondulada, raya al lado, corona de flores y hojas de palma, gran hibisco en la oreja
casco(lo=.82,lat=.44,nuca=.16,vol=.085,surcos=18,col=PE,peina=.6)
for i,(a0,a1,u1,w_) in enumerate(((6,-14,.63,.034),(4,-36,.52,.038),(2,-58,.36,.036),(10,26,.60,.034),(14,46,.47,.036),(18,64,.33,.032))): gordo([sobre(a0,.94,.09),sobre(a0+(a1-a0)*.4,.87,.19),sobre(a0+(a1-a0)*.8,.74,.21),sobre(a1,u1+.07,.18),sobre(a1*1.12,u1-.05,.185),sobre(a1*1.18,u1-.16,.20)],w_,.019,col=[PE,P2,PE][i%3],pt=P3,g0=.45,g1=.8,n=13,punta=.25)
melena2((70,86,104,122,140,158,176,194,212,230,248,266,284),(PE,P2,PE,'#4a2c26',P2),(.44,.60,.70,.74,.76,.78,.76,.78,.76,.74,.70,.62,.46),'me',w=.048,th=.024,u0=.32,sal=.17,pt=P3,abre=.055,ond=.030,seg=5,n=18,g=4.5,g0=.55,s=6)
FL=[];cs=(RO,BL,RS,NA,BL,RO,RS,AM)
for i,a in enumerate((-62,-40,-19,2,23,44,64,88,-86)): q=sobre(a,.845-.03*(abs(a)>70),.225);n_=nor(q-np.array([0,.02,.60*HC]));FL+=(hib(q,.034,cs[i%8],n_+[0,-.0,.15]) if i%2==0 else [z for z in flor(q,.027,cs[i%8],AM,N=n_)]);sd=np.cross(n_,[0,0,1]);FL+=[hoja1(q-n_*.010,sd*k_*.8+[0,0,.7-.3*(k_>0)],n_,.066,.013,[VE,V3,V2][(i+k_)%3],nerv=V4,m=6) for k_ in(1,-1)]
cab(FL,'coronaF','tela');cab([(*tubo([sobre(a,.835-.03*(abs(a)>70),.205) for a in np.linspace(-150,150,31)],.0075,m=6)[:2],V2)],'aroF','tela')
q=sobre(-74,.60,.24);cab(hib(q,.066,RO,[-.85,-.75,.25],c2='#7a1024')+[hoja1(q+[.006,.02,0],[-.4,.2,z_],[-.8,-.6,0],.090,.022,c_,nerv=V4,m=7) for z_,c_ in((.9,VE),(-.8,V2))]+[hoja1(q+[.004,.02,0],[-.7,.6,.1],[-.6,-.8,0],.080,.020,V3,nerv=V4,m=7)],'hibisco','tela')
p=sobre(90,.27,.02)+[.014,-.004,-.004];cab([(*elip(p,(.006,)*3,6,8),AM),(*torno(p+[0,0,-.026],[(-.016,.0),(-.010,.010),(.004,.013),(.012,.008),(.016,.0)],12,sy=.6),BL)],'pendN','brillo')
# ---- blusa anudada de tapa: estampado de hojas, volante de hombro, nudo; collar de conchas y lei de flores
hj=lambda Q,e1,f1:np.sin(np.arctan2(Q[:,0],-(Q[:,1]-cw0))*9+f1)*np.sin(Q[:,2]*e1+f1*2)
TPA=top('#fff4e4',z0=.24,manga=-.02,cuello=-.052,off=.011,arr=.7,dec=.5,sub=1,nom='blusa',ribc=(RO,.0062,.012),puno=(RO,.0062,.012),bajo=(RO,.0065,.012),pico=.03,pw_=.07,zonas=[(lambda Q,c:(hj(Q,62,0)-.60)*.014,'#ffb0a0'),(lambda Q,c:(hj(Q,62,PI_/2)-.70)*.014,'#ffd98a')])
q=frente(.28,0,.030);L=[(*elip(q,(.024,.020,.022),8,12),RO)]
for s in(1,-1): L+=[(*tubo(spl([q,q+[s*.045,-.016,.030],q+[s*.080,-.012,.012],q+[s*.062,-.010,-.016],q],14),lambda t,qq:np.sqrt(1/((np.cos(qq)/(.022*(.4+.6*np.sin(PI_*t))))**2+(np.sin(qq)/.008)**2)),up=(0,1,0),m=8)[:2],RO)]
fijo(L,'spine04','nudoB','tela');[cinta(f'nu{i}','spine04',[q+[s*.008,-.006,-.012],q+[s*.028,-.020,-.060],q+[s*.040,-.022,-.125]],.019,RO,th=.15,g=6,k=7,c=2|64,pt=BL,seg=2,nn=9) for i,s in enumerate((1,-1))]
LEI=[]
for f_,(cae,r_,n_) in enumerate(((.46,.034,27),(.17,.025,19))):
    aa=np.linspace(0,2*PI_,240);cf=np.cos(aa);PP=np.array([sobre_prenda(TPA,[np.sin(a)*(.112 if f_==0 else .094),yn-c*.13,Z(1.07-cae*max(0,c)**1.3-.10*max(0,-c))])[0] for a,c in zip(aa,cf)])
    for _ in range(6): PP=(np.roll(PP,1,0)+2*PP+np.roll(PP,-1,0))/4
    s0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(PP,axis=0),axis=1))]
    for i in range(n_):
        k_=int(np.searchsorted(s0,(i+.5*f_)/n_*s0[-1]))%240;p,nn,_=sobre_prenda(TPA,PP[k_]);p=np.asarray(p)+nor(nn)*(r_*.45+.012*(f_==1));nn=nor(nn+np.array([0,-.15,.15]));c_=[RO,AM,RS,RO,BL,NA][(i+f_)%6]
        LEI+=hib(p,r_*1.05,c_,nn) if (i%3==0 and f_==0) else list(flor(p,r_,c_,AM if c_!=AM else RO,N=nn))
        if f_==0: LEI.append(hoja1(p-nn*.012,[np.sin(i*2.1)*.8,-.1,np.cos(i*2.1)*.8],nn,.050,.014,V3 if i%4==1 else VE,nerv=V4,m=5))
fijo(LEI,'spine01','lei','tela')
# ---- pareo estampado, falda de hojas de ti en dos capas que se mueve, cinturon de concha con flores
pr=lambda t,a,v:np.where((t>.92)[:,None],hx(BL),np.where((np.sin(np.degrees(a)*.21+np.floor(t*7)*PI_)*np.sin(t*2*PI_*3.5)>.42)[:,None],hx(BL),hx(RO)));falda(.10,.44,.06,pr,off=.012,nc=12,seg=2,n='par',filas=22,forro=R2,r=.045,nt=20,tabla=.003)
falda(.12,.50,.13,VE,off=.026,nc=14,seg=3,n='ho',filas=5,r=.04,nt=14,tabla=.0);HO=[o for o in OB if o['n']=='ho'][0];OB.remove(HO);H_=[];wcs=[];tr=cKDTree(HO['V']);rg=np.random.default_rng(2)
for cp,(n_,l_,o_,cc) in enumerate(((46,.54,.0,(V2,VE,'#2f8a44')),(40,.44,.014,(VE,V3,'#5cba48',V4)))):
    for i in range(n_):
        a=(i+.5*cp)/n_*2*PI_;e=np.array([np.sin(a),-np.cos(a),0]);s_=np.cross([0,0,1],e);p0=elipse(.12,.030+o_)(a);l=l_*rg.uniform(.86,1.08);tl=rg.uniform(-.05,.05);T_=np.linspace(0,1,8);w_=.0215*np.sin(PI_*np.clip(T_*.80+.14,0,1))**.8;ej=np.array([p0+e*(.135*t**1.15+.004*np.sin(t*7+i))+s_*(tl*t*l*2)+[0,0,-l*t] for t in T_]);V_=np.concatenate([ej-np.outer(w_,s_)-e*.004,ej+e*.003,ej+np.outer(w_,s_)-e*.004]);F0=[(j,j+1,8+j+1,8+j) for j in range(7)]+[(8+j,8+j+1,16+j+1,16+j) for j in range(7)];n0=normales(V_,F0);F0=F0 if (n0@e).mean()>0 else [f[::-1] for f in F0];c0=hx(cc[i%len(cc)]);tt=np.tile(T_,3);C_=np.tile(c0,(24,1));C_[8:16]=claro(cc[i%len(cc)],.35);C_=mix(C_,hx(V4),suave((tt-.72)/.28)*.7);H_.append((np.concatenate([V_,V_-e*.0025]),F0+[tuple(k+24 for k in f[::-1]) for f in F0],np.concatenate([C_,C_*.8])))
v,f,c=une(H_);_,ix=tr.query(v);mete('hojasT',v,f,c,'tela',None,wc=[HO['wc'][j] for j in ix])
e_=elipse(.135,.050);G_=[(*tubo([e_(a)+[0,0,.006*np.sin(a*24+j*PI_)]+np.array([np.sin(a),-np.cos(a),0])*.004*np.cos(a*24+j*PI_) for a in np.linspace(0,2*PI_,97)],.0072,up=(0,0,1),m=5,cap=False)[:2],[CO,C2][j]) for j in(0,1)]
for i,a in enumerate(np.linspace(-1.35,1.35,7)): p=e_(a)+np.array([np.sin(a),-np.cos(a),0])*.010;G_+=hib(p,.032,[RS,BL,RO,AM,RO,BL,RS][i],[np.sin(a),-np.cos(a),.1],pis=AM if i!=3 else RO) if i%2 else [(*torno(p,[(-.004,.0),(-.003,.017),(.004,.015),(.009,.007),(.010,.0)],9,alinea([0,0,1],nor([np.sin(a),-np.cos(a),0]))),BL)]
fijo(G_,'spine05','cintoF','tela')
# ---- ukelele a la espalda con correa
b=espalda(.30,0,.085);Ru=giro(0,58);
U=lambda v:b+np.asarray(v,float)@Ru.T;e=Esc(.0060);e.elip([0,.018,-.055],[.074,.024,.066],MA,k=.01).elip([0,.018,.040],[.056,.024,.052],MA,k=.03);v,t=e.malla(900);L=[(U(v),[tuple(i) for i in t],np.where((v[:,1]>.034)[:,None],hx('#c8823e'),hx(MA)))];c0=[]
def pz_(a_,c_): L.append((U(a_[0]),a_[1],c_))
pz_(torno([0,.040,.004],[(-.002,.0225),(.003,.0215),(.004,.0)],18,giro(-90)),CR);pz_(torno([0,.042,.004],[(-.002,.0175),(.003,.0170),(.004,.0)],18,giro(-90)),'#2a1610');pz_(caja([0,.038,.165],(.0135,.008,.092),None,.2),M2);pz_(caja([0,.036,.272],(.021,.008,.024),None,.2),M2);pz_(caja([0,.044,-.074],(.026,.005,.006),None,.2),M2)
for j,x in enumerate((-.0085,-.0028,.0028,.0085)): pz_(tubo([[x*1.6,.0500,-.072],[x,.0490,.110],[x,.0470,.262]],.0014,m=4)[:2],BL);pz_(elip([(.026 if j%2 else -.026),.036,.264+.016*(j//2)],(.007,.005,.005),5,7),BL)
for z in(.105,.140,.172,.200): pz_(caja([0,.0465,z],(.0135,.0016,.0014),None,.1),AM)
fijo(L,'spine02','ukelele','plas');fijo([(U(v_),f_,c_) for v_,f_,c_ in flor([.034,.044,-.090],.018,RS,AM,N=(0,1,0))],'spine02','ukeFlor','tela')
correa((TPA,),[frente(.98,.100,.02),frente(.80,.060,.02),frente(.56,-.04,.02),frente(.36,-.120,.02),espalda(.36,-.110,.02),espalda(.62,0,.02),espalda(.90,.090,.02),[.105,cw0,Z(1.07)]],.0050,AM,alto=.0115,alza=.010,nom='correaU',pat=lambda t,a,v:np.where((np.sin(t*2*PI_*16)>0)[:,None],hx(AM),hx(TU))) if 0 else None
# ---- brazaletes de hoja y concha, tatuaje de olas en la pierna, tobilleras de hojas, pies descalzos
for s in 'LR':
    fn=rama(s,'b');sg=1 if s=='L' else -1
    for t_,r_,n_,l_,hu in((.42,.052,10,.052,'upperarm01.'),(1.80,.036,11,.044,'lowerarm01.')):
        d=nor(fn(t_+.06)-fn(t_-.06));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);G_=[(*tubo([fn(t_)+(x*np.cos(q)+y*np.sin(q))*r_ for q in np.linspace(0,2*PI_,23)],.0072,up=d,m=6,cap=False)[:2],V2)]
        for i in range(n_): q=i/n_*2*PI_;o=x*np.cos(q)+y*np.sin(q);G_.append(hoja1(fn(t_)+o*(r_+.003),o*.75+d*(.75 if i%2 else -.75),o,l_,.0125,[VE,V3,V2][i%3],nerv=V4,m=5))
        o=nor(np.array([sg*.6,-.9,.1])-d*(np.array([sg*.6,-.9,.1])@d));G_+=hib(fn(t_)+o*(r_+.012),.027,RO if s=='L' else RS,o);fijo(G_,{hu+s:1},'brazaF','tela')
    aro('b',1.62,.010,.0058,CO,lados=s,alto=.009);aro('b',1.56,.010,.0050,TU,lados=s)
    r=rama(s,'p');G_=[(*tubo([r(1.70)+np.array([np.sin(q)*.058,-np.cos(q)*.060,0]) for q in np.linspace(0,2*PI_,23)],.0085,up=(0,0,1),m=6,cap=False)[:2],V2)]
    for cp in(0,1):
        for i in range(13): q=(i+.5*cp)/13*2*PI_;o=np.array([np.sin(q),-np.cos(q),0]);G_.append(hoja1(r(1.70)+o*(.058+.006*cp),o*.55+[0,0,-1 if cp else .75],o,.105 if cp else .050,.0165,[V2,VE,V3][(i+cp)%3],nerv=V4,m=6,curva=.05))
    G_+=hib(r(1.70)+[sg*.020,-.072,0],.030,AM if s=='L' else NA,[sg*.3,-1,.1],pis=RO);fijo(G_,{'lowerleg01.'+s:1},'tobilleraF','tela')
def pint(Q,N,c):
    x0=.165;an=np.arctan2(Q[:,0]-x0,-(Q[:,1]-cw0));m=(Q[:,0]>.02)&(Q[:,2]<rama('L','p')(.62)[2])&(Q[:,2]>rama('L','p')(.95)[2]);w=(Q[:,2]*42+.9*np.abs(((an*2.2/PI_)%1)-.5)*4);return np.where((m&(np.abs((w%1)-.5)<.20))[:,None],hx('#4a2a24'),c)
X['pinta_piel']=pint;pant(R2,z1=.06,t1=.36,off=.006,sim=None,arr=0,dec=.7,sub=0,nom='short');X['unas']=RO;piesE('#bd7a4a','#a46a40',RO,ancho=.86,largo=.98)
termina();caraw(ojo=('#5a2c10','#a8622a','#ffdca0'),ceja='#2a1614',cg=.021,ct=.07,ca=.02,labio='#c4424e',labio2='#e87a7c',parpado='#f0a868',rubor=.32,rub='#ff7a5a',bs='sonrisa',bw=.115,pest=1.3,pecas=3)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'nalani')
