cuerpo('rong',g='m',mus=1,peso=.62,pier=.05,hom=.85,cint=-.10,H=.286,piel='#d2905e',piel2='#8e5636',mano=.95)
cabeza(mand=1.20,menton=1.12,nariz=1.05,narizx=1.35,labio=.95,ceno=.8,pomulo=.7)
NE,N2,N3,NA,N4,RO,R2,OR,ON,O3,MA,M2,M3,ME,ML,MD,BL,B2,GR='#1e1a28','#36304a','#544c6c','#ff9430','#c8601c','#d62a3c','#94182a','#f0b83c','#a87424','#ffe49a','#7a4426','#4c2816','#b0703c','#a4acc2','#e2e8f6','#666e88','#fbf4e6','#d6ccbc','#8a8a9a'
yn=bon('neck01')[1]
# ---- cabeza: laterales rapados con rayas, coleta de guerra atada en rojo que estalla en mechones negros y naranja, patillas, perilla y colmillos en las orejas
casco(lo=.86,lat=.62,nuca=.40,vol=.022,surcos=28,col=NE,am=.006,peina=1.)
b=np.array([0,.030,1.03*HC])
for i,a in enumerate((-64,-40,-20,0,20,40,64)): gordo([sobre(a,.80-.0008*abs(a),.03),sobre(a*.9,.90,.10),sobre(a*.6,.97,.10),b+[0,-.010,.0]],.040,.016,col=NE if i%2 else N2,pt=NE,n=9,punta=.9)
cab([(*torno(b,[(-.014,.034),(-.006,.043),(.006,.040),(.014,.043),(.026,.038),(.032,.028)],18,giro(-8)),RO)]+[(*tubo([b+giro(-8)@np.array([np.cos(q)*.0435,np.sin(q)*.0435,z]) for q in np.linspace(0,2*PI_,23)],.0042,up=(0,0,1),m=6,cap=False)[:2],OR) for z in(-.006,.014)],'gomaR','tela')
k='col';LK=np.array([b+[0,0,.030],b+[0,.035,.110],b+[0,.110,.130],b+[0,.180,.060],b+[0,.210,-.040]]);cadena(k,'head',LK+O,r=.035,g=3,k=9,kf=.6,d=.88,c=1|32)
for i in range(15): q=i*2.4;r_=.010+.024*np.sqrt(i/15);o=np.array([np.cos(q)*r_,0,np.sin(q)*r_]);gordo([LK[0]+o*.5,LK[1]+o*1.5,LK[2]+o*2.1+[0,.0,.01*np.sin(i)],LK[3]+o*2.4+[0,.0,.02*np.cos(i*2)],LK[4]+o*2.7+[0,.02*np.sin(i),-.05*(i%3)/2]],.036,.022,col=NA if i%4==1 else NE,pt=N4 if i%4==1 else N2,g0=.6,g1=.95,n=13,cad=k,punta=.12)
for s in(1,-1):
    gordo([sobre(s*80,.64,.035),sobre(s*80,.46,.06),sobre(s*74,.30,.085),sobre(s*64,.16,.10),sobre(s*56,.10,.13)],.036,.016,col=NE,pt=N2,n=10,punta=.16)
    for j in range(3): Q=[sobre(s*(70+10*j),.74-.02*j,.026),sobre(s*(86+10*j),.70-.02*j,.028),sobre(s*(100+10*j),.715-.02*j,.026)];cab([(*tubo(spl(Q,9),lambda t,q:.0072*np.sin(PI_*np.clip(t*.9+.05,0,1))+.0006,m=6)[:2],NA)],'rayaP','pelo')
    p=sobre(s*90,.25,.02)+[s*.012,-.002,-.006];cab([(*tubo([p+[0,np.cos(q)*.0125,np.sin(q)*.0125] for q in np.linspace(0,2*PI_,17)],.0036,up=(1,0,0),m=6,cap=False)[:2],OR),(*torno(p+[0,0,-.018],[(-.007,.0078),(.004,.0078)],10),OR),(*tubo(spl([p+[0,0,-.022],p+[s*.003,-.004,-.046],p+[s*.0,-.014,-.072]],9),lambda t,q:.0098*(1-t)**.75+.0006,m=8)[:2],BL)],'colmilloO','brillo')
gordo([en(0,.085,.004),en(0,.035,.018),en(0,.03,.020)+[0,-.006,-.035],en(0,.03,.012)+[0,-.014,-.078]],.042,.022,col=NE,pt=N2,n=10,punta=.12);[gordo([en(s*.045,.105,.003),en(s*.060,.055,.012),en(s*.045,.035,.016)+[0,-.004,-.02]],.020,.010,col=NE,n=7,punta=.2) for s in(1,-1)]
# ---- torso de piedra con rayas de tigre tatuadas y dos ojos de tigre en la espalda
def rayT(Q,c):
    x=np.abs(Q[:,0]);z=c['z'];at=Q[:,1]>cw0+.01;f=np.where(at,x-.060-.045*np.abs(np.sin(z*17.5+.6))**1.2,x-.108-.030*np.abs(np.sin(z*15+.4)));g=.0125-np.abs(((z*5.6+.55*x/.1*np.where(at,-.35,.45)+.10*np.sin(x*50))%1)-.5)*.048;return np.where(bw(c)>.5,-1,np.minimum(f*.35,g))
def ojoT(Q,c): x=np.abs(Q[:,0])-.052;z=(c['z']-.86);return np.where((Q[:,1]>cw0+.02)&(bw(c)<.4),1-np.hypot(x/.030,(z-.35*x)/.050),-1)*.02
def pupT(Q,c): x=np.abs(Q[:,0])-.050;z=(c['z']-.86);return np.where((Q[:,1]>cw0+.02)&(bw(c)<.4),1-np.hypot(x/.0065,z/.046),-1)*.006
TO=torsoM('#d2905e','#94583a',k=1.35,z0=.04,ex=[(rayT,NE),(lambda Q,c:ojoT(Q,c)+.0085,NE),(ojoT,NA),(pupT,NE)])
def rayB(Q,c):
    t=bz(c);fn=rama('L','b');p0,p1=fn(0),fn(1);d=nor(p1-p0);A=np.c_[np.abs(Q[:,0]),Q[:,1:]]-p0;h_=A@d;o=A-np.outer(h_,d);u=nor(np.cross(d,[0,1,0]));an=np.arctan2(o@u,-o[:,1]);b=np.abs(((an-.6)/PI_+1)%2-1);w=np.abs(((t*5.4+.22*b+.5*(b>.5))%1)-.5);return np.where((t>.02)&(t<1.12),(.30*(np.abs(b-.5)*2)**.8-w)*.040,-1)
funda2('b',.04,1.20,.0022,'#d2905e',nom='brazoT',suav=3,sub=1,dec=.42,mat='piel',borde=0,zonas=[(rayB,NE)]) if 1 else 0
# ---- collar de cuentas como pelotas, medio ladrillo de amuleto, aros de hierro, vendas en los nudillos
CU=[];L=np.array([[np.sin(a)*.135,yn-.006-np.cos(a)*.135,Z(1.08)-.215*(.5+.5*np.cos(a))**2.2] for a in np.linspace(0,2*PI_,200)]);L=np.array([p if np.cos(a)<-.1 else p+[0,-.010-.045*max(0,np.cos(a))**1.5,0] for p,a in zip(L,np.linspace(0,2*PI_,200))]);s0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]
for i in range(20): p=L[np.searchsorted(s0,i/20*s0[-1])];qs,ns,_=sobre_prenda(TO,p);d_=i in(0,);p=np.asarray(qs)+nor(ns)*.020;r_=.0325 if d_ else .0265;c_=NA if i%5==0 else [MA,M3,MA,'#8c5230'][i%4];CU+=[(*elip(p,(r_,)*3,9,14),c_)]+([(*tubo([p+[0,-r_*.72,np.sin(t)*r_*.0]+np.array([np.cos(t)*r_*.62,-abs(0),np.sin(t)*r_*.62]) for t in np.linspace(0,2*PI_,17)],.0040,up=(0,1,0),m=5,cap=False)[:2],OR)] if i%5==0 else [])
fijo(CU,'spine01','cuentasR','brillo');q=np.asarray(sobre_prenda(TO,L[0])[0])+[0,-.030,-.030];cadena('lad','spine02',np.array([q,q+[0,-.012,-.050],q+[0,-.016,-.105]]),r=.02,g=7,k=8,kf=.5,d=.86,c=2);v,f,c=une([(*tubo([q+[0,0,.01],q+[0,-.010,-.045]],.0036,m=5)[:2],RO),(*caja(q+[0,-.014,-.082],(.034,.017,.023),giro(0,8,0),.12),'#c0563a'),(*caja(q+[0,-.0315,-.082],(.022,.002,.010),giro(0,8,0),.1),'#8e3a28'),(*tubo([q+[-.036,-.014,-.066],q+[0,-.034,-.060],q+[.036,-.014,-.056]],.0034,m=5)[:2],RO)]);mete('ladrillo',v,f,c,'plas',None,wc=reparte('lad',v))
for i,t_ in enumerate((1.18,1.30,1.42,1.54,1.66)):
    for s in 'LR': 
        fn=rama(s,'b');d=nor(fn(t_+.05)-fn(t_-.05));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);r_=.0765-.030*(t_-1.18);R=np.column_stack([x,y,d]);fijo([(*torno(fn(t_),[(-.013,r_*.92),(-.011,r_),(.011,r_),(.013,r_*.92)],24,R,cap=False),ML if i%2==0 else ME),(*torno(fn(t_),[(-.003,r_*1.035),(.003,r_*1.035)],24,R,cap=False),MD)]+([(*elip(fn(t_)+(x*np.cos(q)+y*np.sin(q))*r_*1.02,(.0065,)*3,5,7),OR) for q in np.arange(8)*PI_/4] if i in(0,4) else []),{'lowerarm01.'+s:1},'aroH','metal')
funda2('b',1.80,2.36,.0085,BL,nom='vendaN',suav=2,sub=1,dec=.6,arr=.8,bajo=(B2,.0040,.006),zonas=[(lambda Q,c:.0022-np.abs(((Q[:,0]*.8+Q[:,2]*.6)/.017)%1-.5)*.017,B2)]);aro('b',.50,.010,.0110,RO,alto=.020);[fijo([(*elip(rama(s,'b')(.50)+[0,-.082,.0],(.013,.010,.013),7,10),OR)],{'upperarm01.'+s:1},'nudoB','metal') for s in 'LR']
[cinta(f'cb{s}','upperarm01.'+s,[rama(s,'b')(.50)+[0,-.080,0],rama(s,'b')(.50)+[(.02 if s=='L' else -.02),-.100,-.06],rama(s,'b')(.50)+[(.03 if s=='L' else -.03),-.100,-.13]],.014,RO,th=.18,seg=2,g=6,k=7,c=2,pt=NA,nn=8) for s in 'LR']
# ---- faja roja con hebilla de cara de tigre, pano de piel atigrada, pantalon bombacho con rayas bordadas
fz=lambda j:(lambda t,a,v:np.where((np.sin(a*2+t*30)>.80)[:,None],hx(R2),hx(RO)))
for j,(z_,g_) in enumerate(((.02,.0135),(.09,.0145),(.16,.0140),(.225,.0120))): ribete([elipse(z_,.030)(a)+[0,0,.004*np.sin(a*3+j)] for a in np.linspace(0,2*PI_,40,endpoint=False)],g_,RO,cier=True,alto=.0215,nom='faja',m=9,n=64,pat=fz(j),torso_=False,w=pw(np.zeros((65*9,3)),solo={'spine05':1}))
q=elipse(.12,.052)(0)+[0,-.010,0];tb=Esc(.0046);tb.elip(q,[.050,.022,.046],OR,k=.01)
for s in(1,-1): tb.elip(q+[s*.040,.0,.038],[.016,.012,.016],OR,k=.010).elip(q+[s*.040,-.006,.038],[.009,.012,.009],N4,k=.003).elip(q+[s*.018,-.018,-.014],[.016,.012,.012],O3,k=.008).elip(q+[s*.022,-.022,.010],[.0085,.007,.0075],NE,k=.002)
tb.elip(q+[0,-.026,-.002],[.009,.007,.006],NE,k=.004);tb.elip(q+[0,-.020,-.027],[.012,.010,.007],R2,k=.004);v,t=tb.malla(1500);c=tb.colores(v,.0022);x_=np.abs(v[:,0]-q[0]);zz=v[:,2]-q[2];c[(zz>.014)&(x_<.030)&(np.abs(((zz-.35*x_)/.0125)%1-.5)<.16)&(v[:,1]<q[1]-.008)]=hx(NE);fijo([(v,[tuple(i) for i in t],c)]+[(*tubo([q+[s*.008,-.027,-.022],q+[s*.009,-.029,-.034]],lambda t,qq:.0036*(1-t)+.0004,m=5)[:2],BL) for s in(1,-1)],'spine05','hebTigre','metal')
def ti(t,a,v): d=np.degrees(a);w=np.abs(((t*6.2+.10*np.sin(d*.33))%1)-.5);l=np.abs(((d/38)%1)-.5)*2;c=np.where(((w<.15*l+.02)&(t<.86))[:,None],hx(NE),mix(hx(NA),hx(O3),suave((l-.72)/.2)*.0));return np.where((t>.88)[:,None],hx(BL),c)
falda(.03,.33,.07,ti,ang=(38,322),off=.044,nc=11,seg=2,n='pielT',filas=30,forro=MA,r=.045,nt=24,tabla=.004,dient=.030)
for i,(a0,l_,c_) in enumerate(((14,.60,RO),(-6,.48,R2))): falda(.05,l_,.05,(lambda c_:lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where(((t>.72)&(t<.90)&(np.abs(((t*22)%1)-.5)<.22))[:,None],hx(NA),hx(c_))))(c_),ang=(a0-10,a0+10),off=.050+.008*i,nc=3,seg=3,n=f'ban{i}',filas=22,nt=3,forro=R2,r=.05)
an_=lambda Q:np.arctan2(Q[:,1]-cw0,(Q[:,0]-np.sign(Q[:,0])*.165)*np.sign(Q[:,0]))
PB=pant(NE,z1=.06,t1=1.36,off=.020,ancho=(.85,.75,.062),sim=dict(frames=18,sobra=.07,rig=8),nom='bombacho',dec=.42,sub=1,arr=1.2,bajo=(R2,.0105,.022),zonas=[(lambda Q,c:np.where((pz(c)>.15)&(np.abs(an_(Q))<1.15),.0125*(1.15-np.abs(an_(Q)))-np.abs(((Q[:,2]+.030*np.abs(an_(Q)))/.066)%1-.5)*.066+.0030,-1),N4)])
funda2('p',1.30,2.0,.012,BL,nom='vendaP',suav=2,sub=1,dec=.55,arr=1.0,zonas=[(lambda Q,c:.0026-np.abs(((Q[:,2]+.10*np.sin(an_(Q)))/.030)%1-.5)*.030,B2)])
for s in 'LR': r=rama(s,'p');fijo([(*tubo([r(t_)+np.array([np.sin(a+x0)*.070,-np.cos(a+x0)*.072,.028*(a/PI_-1)]) for a in np.linspace(0,2*PI_,23)],.0052,m=5)[:2],RO) for t_,x0 in((1.52,0),(1.74,2))],{'lowerleg01.'+s:1},'cintaP','tela')
calza(NE,BL,punta=N2,talon=N2,vira=NA,cordon=None,cana=.014,alto=.026,ancho=1.20,mat='tela')
def mk(k,po,**q):
    if k: return [po([(s*.305,u+.006),(s*.24,u+.004),(s*.185,u-.012),(s*.245,u-.014),(s*.305,u-.016)],NE,.95) for s in(1,-1) for u in(.352,.300,.248)]+[po([(-.012+x,.735-abs(x)*.4),(.012+x,.735-abs(x)*.4),(x*.55,.635)],NE,.95) for x in(0,.045,-.045)]
    return None
termina();caraw(**{**HOMBRE,**dict(ojo=('#8a4a00','#f0a020','#fff0a0'),ceja='#1a151e',cg=.036,ct=.10,cy=.505,ca=.012,eh=.062,R=.056,ab=.86,bs='sonrisa',bw=.13,colm=1,vello='#2a1c20',vu=.10,labio='#a05a44',labio2='#c47c60',arrugas=.4,marcas=mk)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'rong')
