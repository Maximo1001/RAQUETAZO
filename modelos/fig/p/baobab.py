cuerpo('baobab',g='m',edad=.5,mus=.55,peso=1,pier=-.5,hom=.35,cint=-.8,H=.335,piel='#a49cb4',piel2='#7a7290',mano=1,baj=.05)
G1,G2,G3,PI,P2,OR,ON,AM,A2,A3,GR,R2,CU,BL,TU,MA='#a69eb6','#7c7492','#c6c0d2','#f0a8a8','#d88894','#ecb83e','#a8741e','#f0992a','#c86e18','#ffc864','#9a2234','#6a1424','#7a4a2c','#f8f0e0','#38b8a8','#8a4a24'
H_=HC/.335;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.36)
# ---- cabeza de elefante: dos cupulas, sienes hundidas, arranque de la trompa y mandibula
e=Esc(.0062)
for s in(1,-1): e.elip(E3(s*.052,.030,.265),E3(.092,.115,.090),G1,k=.03)
e.elip(E3(0,.020,.180),E3(.118,.118,.110),G1,k=.05).elip(E3(0,-.040,.110),E3(.092,.090,.080),G1,k=.05)
for s in(1,-1): e.elip(E3(s*.078,-.070,.105),E3(.040,.044,.040),G3,k=.035).cap([E3(s*.030,-.118,.228),E3(s*.070,-.096,.236),E3(s*.104,-.044,.218)],[.012*H_,.017*H_,.010*H_],G2,k=.018);e.elip(E3(s*.074,-.104,.190),E3(.030,.028,.026),G2,k=.014).resta()
e.cap([E3(0,-.085,.220),E3(0,-.135,.175),E3(0,-.165,.110),E3(0,-.175,.050)],[.044*H_,.056*H_,.050*H_,.042*H_],G1,k=.045,n=9)
V,Tq,N,C=esc_cab(e,5200,'craneo','piel',filo_=.016)
b_=Esc(.0058);b_.cap([E3(0,-.02,.055),E3(0,-.085,.045),E3(0,-.135,.030)],[.056*H_,.042*H_,.026*H_],G1,k=.02,plano=((0,0,1),.75));esc_cab(b_,900,'mandibula','piel','man');bo=Esc(.0065);bo.cap([E3(0,-.05,.072),E3(0,-.120,.062)],[.040*H_,.028*H_],'#8a3a4a',plano=((0,0,1),.45));esc_cab(bo,300,'boca','piel','man');gestos(man=E3(0,.0,.085),par=E3(0,-.100,.190))
for s in(1,-1): ojo3(E3(s*.071,-.092,.190),.0325*H_,(s*.55,-1,-.02),'#fffaf0','#8a5a24','#d89a4a',pup='#1c1216',tam=.70,parp=G2,parp2=G1,ceja=10,lad=s,sube=.30,baja=.60);cab([(*tubo([E3(s*.052,-.128,.168-.012*j),E3(s*.080,-.112,.158-.013*j),E3(s*.102,-.082,.160-.012*j)],.0026,m=4)[:2],G2) for j in(0,1)]+[(*tubo([E3(s*(.062+.014*j),-.126+.006*j*j,.206),E3(s*(.068+.018*j),-.146+.008*j*j,.204)],lambda t,q:.0028*(1-t*.8),m=4)[:2],'#2a2036') for j in range(4)],'arrugas','piel')
# trompa con huesos: anillos marcados, punta de dos dedos, pulseras de oro
LT=[E3(0,-.150,.115),E3(0,-.185,.030),E3(0,-.190,-.070),E3(.008,-.195,-.165),E3(.030,-.225,-.235),E3(.070,-.262,-.255),E3(.100,-.280,-.220)];cadena('trompa','head',spl(LT,7)+O,r=.045,g=4,k=9,kf=.55,d=.87,c=2|32);LL=spl(LT,46)
v,f,t,a=tubo(LL,lambda t,q:(.050*(1-t)**.8+.017)*H_*(1+.045*np.sin(t*150))*(1+.06*(np.cos(q)>.3)),up=(0,-1,.2),m=13);mete('trompaM',v+O,f,np.where(((np.sin(t*150)<-.45))[:,None],hx(G2),np.where((np.cos(a)<-.45)[:,None],hx(PI)*.92,hx(G1))),'piel',None,wc=reparte('trompa',v+O))
G_=[]
for t_,r_ in((.52,.036),(.56,.034),(.80,.026)): i=int(t_*45);d=nor(LL[i+1]-LL[i-1]);x=nor(np.cross(d,[1,0,0]));y=np.cross(d,x);G_+=[(*tubo([LL[i]+(x*np.cos(q)+y*np.sin(q))*(r_*H_) for q in np.linspace(0,2*PI_,21)],.0068,up=d,m=7,cap=False)[:2],OR)]
v,f,c=une(G_);mete('arosT',v+O,f,c,'metal',None,wc=reparte('trompa',v+O));e_=LL[-1];G_=[(*elip(e_+[.004,-.002,.010],(.014,.012,.012),7,10),PI),(*tubo([e_,e_+[-.010,-.006,.020],e_+[-.004,-.010,.034]],lambda t,q:.010*(1-t*.6),m=6)[:2],G1)];v,f,c=une(G_);mete('dedoT',v+O,f,c,'piel',None,wc=reparte('trompa',v+O))
# colmillos con fundas de oro grabadas
for s in(1,-1):
    L=spl([E3(s*.058,-.110,.070),E3(s*.078,-.165,.035),E3(s*.098,-.225,.025),E3(s*.112,-.275,.055)],16);v,f,t,a=tubo(L,lambda t,q:.0215*H_*(1-t)**.55+.0014,up=(1,0,0),m=11);cab([(v,f,np.where((t<.10)[:,None],hx('#e0ccaa'),hx(BL)))],'colmillo','brillo');cab([(*tubo([L[i],L[i]+(L[i+1]-L[i])*.55],(.0215*(1-i/15)**.55+.0036)*H_,m=12)[:2],OR if i!=6 else TU) for i in(4,6,8)],'fundas','metal')
# orejas: abanicos enormes con hueso, borde festoneado, venas y aretes
for s in(1,-1):
    k=f'or{s}';b=E3(s*.105,.045,.215);cadena(k,'head',np.array([b,b+E3(s*.105,.055,-.010),b+E3(s*.205,.080,-.045)])+O,r=.03,g=1.4,k=11,kf=.5,d=.85,c=1|32);nu_,nv_=15,9;A_=np.linspace(np.radians(118),np.radians(-122),nu_);V_=[];C_=[]
    for iv in range(nv_):
        r=iv/(nv_-1)
        for ia,a_ in enumerate(A_): R_=(.205+.030*np.cos(a_*1.0-.5))*(1+.030*np.sin(ia*2.4)*(r>.8));x=np.cos(a_)*R_*r*.98;z=np.sin(a_)*R_*r*1.12-.055*r;V_.append(E3(s*(.100+max(-.02,x)*1.0),.045+.055*r**1.3+.018*np.sin(r*3.0+a_)*r+.030*r*np.sin(a_*2),.215+z));C_.append(hx(PI) if .16<r<.80 and ia%1==0 else hx(G1))
    V_=np.array(V_);F_=[(iv*nu_+ia,iv*nu_+ia+1,(iv+1)*nu_+ia+1,(iv+1)*nu_+ia) for iv in range(nv_-1) for ia in range(nu_-1)];F_=F_ if s>0 else [f_[::-1] for f_ in F_];nn=normales(V_,F_);nn=nn*np.sign(-nn[:,1:2]+1e-9);C_=np.array(C_);n_=len(V_);VV=np.concatenate([V_+nn*.004,V_-nn*.006]);FF=F_+[tuple(i+n_ for i in f_[::-1]) for f_ in F_];CC=np.concatenate([C_,np.tile(hx(G2),(n_,1))]);bo_=[(nv_-1)*nu_+i for i in range(nu_)];L=[(VV,FF,CC),(*tubo(V_[bo_],.0105*H_,up=(0,1,0),m=8)[:2],G1),(*tubo(V_[[iv*nu_ for iv in range(nv_)]],.0100*H_,up=(0,1,0),m=7)[:2],G1)]+[(*tubo(V_[[iv*nu_+j for iv in range(1,nv_-2)]]+nn[[iv*nu_+j for iv in range(1,nv_-2)]]*.005,lambda t,q:.0042*(1-t*.7),m=5)[:2],P2) for j in(3,6,9,11)]
    v,f,c=une(L);mete('oreja',v+O,f,c,'piel',None,wc=reparte(k,v+O));q=V_[(nv_-1)*nu_+nu_-3];G_=[(*tubo([q+[0,np.sin(z)*.022,-.012+np.cos(z)*.024] for z in np.linspace(0,2*PI_,19)],.0060,up=(1,0,0),m=6,cap=False)[:2],OR),(*elip(q+[0,0,-.040],(.010,.010,.012),6,9),TU)];v,f,c=une(G_);mete('arete',v+O,f,c,'metal',None,wc=reparte(k,v+O))
# pinturas de fiesta en la frente, joya y penacho de pelo
def fr_(x,z,al=.002): i=np.argmin((V[:,0]-x)**2+(V[:,2]-z)**2+(V[:,1]>-.02)*9);return V[i]+N[i]*al
tr_=lambda P_,r,c_:(*tubo([fr_(x*H_,z*H_) for x,z in P_],r,m=5)[:2],c_)
cab([tr_([(s*.012,.232),(s*.030,.262),(s*.062,.280),(s*.092,.262)],.0044,GR) for s in(1,-1)]+[tr_([(s*.014,.250),(s*.030,.278),(s*.056,.296)],.0036,A3) for s in(1,-1)]+[(*elip(fr_(s*x*H_,z*H_),(.0062,.005,.0062),5,7),c_) for s in(1,-1) for x,z,c_ in((.040,.310,TU),(.070,.300,AM),(.018,.302,GR),(.098,.240,TU))],'pinturas','plas')
p=fr_(0,.262*H_,.004);cab([(*torno(p,[(-.004,.021),(.004,.022),(.007,.016)],16,giro(66)),OR),(*elip(p+[0,-.008,.003],(.013,.009,.015),8,11),GR)]+[(*elip(p+[np.sin(q)*.027,-.002,np.cos(q)*.027],(.0052,.0045,.0052),5,7),OR) for q in np.arange(8)*PI_/4],'joya','brillo')
for i in range(11): x=(i-5)/5;gordo([E3(x*.036,.03+.03*abs(x),.350),E3(x*.044,.028,.378),E3(x*.060+.008*np.sin(i*3),.040,.398)],.011,.007,col='#4a4260',pt='#6a628a',n=6,punta=.10,ref=E3(0,.03,.25))
# ---- panza y brazos con pliegues de piel (se ven) y pulseras
aro('b',.58,.008,.0125,OR,alto=.026,mat='metal');[fijo([(*elip(rama(s,'b')(.58)+[(1 if s=='L' else -1)*.060,-.035,.012],(.013,.010,.013),6,9),GR)],{'upperarm01.'+s:1},'gemaB','brillo') for s in 'LR']
for t_,c_,g_ in((1.62,OR,.0105),(1.72,TU,.0085),(1.80,OR,.0105)): aro('b',t_,.008,g_,c_,mat='metal' if c_==OR else 'plas',alto=g_*1.5)
# ---- habito azafran: tunica cruzada con parches cosidos, panza grande y banda granate
pan=lambda Q,c:.020+(.085*np.exp(-((c['z']-.34)/.25)**2)*np.clip(-(Q[:,1]-cw0)/.10+.25,0,1))*(bw(c)<.4)
pat_=lambda Q,k1,k2,s:(np.sin(np.floor(Q[:,0]/.075+s)*12.9+np.floor(Q[:,2]/.082)*78.2)*43758.5)%1
zp=lambda lo,hi,s=0:(lambda Q,c:np.where((pat_(Q,0,0,s)>=lo)&(pat_(Q,0,0,s)<hi),.006,-.006))
TN=top(AM,z0=.02,manga=.34,cuello=-.020,off=pan,pico=.12,pw_=.09,sim=dict(frames=14,sobra=.035,rig=13),nom='tunica',dec=.36,borde=.014,puno=(GR,.013,.026),zonas=[(zp(.0,.22),A2),(zp(.22,.40),A3),(zp(.40,.50),'#d8541e')])
costura(TN,[[-.085,yq,Z(1.10)] for yq in(bon('neck01')[1]-.06,)]+[frente(.95,-.062,.10),frente(.80,-.010,.10),frente(.62,.060,.10),frente(.45,.130,.10),frente(.32,.185,.10)],.0085,GR,alto=.018,nom='cruce',n=26)
costura(TN,[[.085,bon('neck01')[1]-.06,Z(1.10)],frente(.95,.062,.10),frente(.84,.018,.10)],.0085,GR,alto=.018,nom='cruce2',n=14)
# manto sobre un hombro con cenefa que cruza el pecho y cae por detras
yn=bon('neck01')[1];L=[[.130,yn+.02,Z(1.17)],frente(1.02,.112,.050),frente(.80,.060,.075),frente(.60,-.040,.115),frente(.42,-.150,.115),elipse(.32,.115)(-1.55),espalda(.38,-.10,.060),espalda(.62,.0,.045),espalda(.90,.085,.040)]
rg=np.random.default_rng(1);LL=spl(np.concatenate([L,L[:1]]),65)[:64];v,f,t,a=tubo(np.concatenate([LL,LL[:1]]),lambda t,q:np.sqrt(1/((np.cos(q)/(.016+.006*np.sin(q*7+t*30)))**2+(np.sin(q)/.066)**2)),up=lambda q:(q-[0,cw0,0])*[1,1,.15],m=18,cap=False);Vc,Tc,Nc,wc_=cuerpo_t(0);_,ix=cKDTree(Vc).query(v);mete('manto',v,f,np.where((np.abs(np.sin(a))>.90)[:,None],hx(OR),np.where((np.abs(np.sin(a))>.76)[:,None],hx(GR),np.where((np.sin(a*5+t*46)>.35)[:,None],hx(R2),hx(GR)))),'tela',wc_[ix],dec=0)
b=[.150,yn+.035,Z(1.13)];cinta('mantoC','spine01',[b,np.array(b)+[.030,.075,-.10],np.array(b)+[.040,.120,-.32],np.array(b)+[.050,.140,-.56]],lambda t:.055+.050*t,GR,th=.14,seg=4,g=5,k=6,c=2|4,up=(0,1,.1),nn=15,m=10,pt=OR);p=np.array([.118,yn-.105,Z(1.04)]);fijo([(*torno(p,[(-.008,.034),(.004,.037),(.011,.028),(.012,0)],20,giro(72,0,20)),OR)]+[(*elip(p+giro(72,0,20)@np.array([np.cos(q)*.028,np.sin(q)*.028,.010]),(.0055,.0055,.0055),5,7),A3) for q in np.arange(8)*PI_/4],'spine01','fibula','metal');fijo([(*elip(p+giro(72,0,20)@np.array([0,0,.015]),(.015,.015,.010),8,12),TU)],'spine01','fibulaP','brillo')
# rosario de cuentas gruesas con borla
G_=[]
for i in range(27): a_=-1.42+2.84*i/26;x=np.sin(a_)*.150;z=1.05-(np.cos(a_)**1.5)*.40;p=frente(min(1.03,z),x,.046+.080*np.exp(-((z-.36)/.25)**2));G_.append((*elip(p,(.0185 if i%5 else .023,)*3,7,10),MA if i%5 else OR))
fijo(G_,'spine01','rosario','plas');p=frente(.60,0,.105);cadena('borla','spine03',np.array([p,p-[0,.004,.06],p-[0,.006,.12]]),r=.02,g=6,k=7,d=.9,c=2);L=[(*elip(p,(.022,.020,.022),8,11),OR),(*torno(p-[0,0,.026],[(-.010,.010),(.008,.016)],12),ON)]+[(*tubo([p+[np.cos(q)*.007,np.sin(q)*.007,-.032],p+[np.cos(q)*.015,np.sin(q)*.015-.004,-.070],p+[np.cos(q)*.017,np.sin(q)*.017-.006,-.112]],.0048,m=4)[:2],GR if i%2 else '#c83a4a') for i,q in enumerate(np.arange(11)*2*PI_/11)];v,f,c=une(L);mete('borlaM',v,f,c,'tela',None,wc=reparte('borla',v))
# ---- faldon de parches con cenefas, faja ancha anudada, pandero de ceremonia
def fb(t,a,v):
    q=(np.sin(np.floor(np.degrees(a)%360/20)*12.9+np.floor(t*4.6)*78.2)*43758.5)%1;c=np.tile(hx(AM),(len(t),1));c[q<.24]=hx(A2);c[(q>=.24)&(q<.42)]=hx(A3);c[(q>=.42)&(q<.52)]=hx('#d8541e');c[(np.abs((np.degrees(a)%20)-0)<1.2)|(np.abs((t*4.6)%1)<.05)]=hx('#a8541a');c[t>.80]=hx(GR);c[np.abs(t-.80)<.018]=hx(OR);c[t>.965]=hx(OR);z=np.abs(((np.degrees(a)/14)%2)-1);c[(t>.83)&(t<.95)&(z<1-np.abs(t-.89)/.055)]=hx(OR);return c
falda(.10,.62,.10,fb,off=.050,nc=14,seg=3,n='fal',filas=44,forro=R2,r=.045,nt=24,tabla=.004)
ribete([elipse(.13,.066)(a)+[0,0,.006*np.sin(a*5)] for a in np.linspace(0,2*PI_,40,endpoint=False)],.020,GR,cier=True,alto=.050,nom='faja',m=10,pat=lambda t,a,v:np.where((np.sin(a*4+t*9)>.5)[:,None],hx(R2),hx(GR)));ribete([elipse(.13,.082)(a) for a in np.linspace(0,2*PI_,40,endpoint=False)],.0055,OR,cier=True,alto=.010,nom='cordonF',mat='metal',m=6)
q=elipse(.12,.100)(-.75);fijo([(*elip(q,(.032,.026,.030),8,12),GR)],'spine05','nudoF','tela');[cinta(f'cabo{i}','spine05',[q,q+[dx,-.018,-.10],q+[dx*1.8,-.012,-.24]],lambda t:.022+.016*t,GR,th=.22,seg=3,g=6,k=7,c=64,up=(0,-1,.1),nn=9,pt=OR) for i,dx in enumerate((-.022,.026))]
b=espalda(.62,-.03,.075);Rb=alinea([0,0,1],nor([0,1,.12]));fijo([(*torno(b,[(-.030,.0),(-.028,.128),(-.018,.140),(.018,.140),(.028,.128),(.030,.0)],30,Rb),GR),(*torno(b,[(.0285,.122),(.032,.0)],28,Rb),'#f6e2bc'),(*torno(b,[(.0325,.050),(.0335,.0)],20,Rb),AM)]+[(*tubo([b+Rb@np.array([np.cos(z)*.140,np.sin(z)*.140,h]) for z in np.linspace(0,2*PI_,37)],.0062,up=Rb[:,2],m=6,cap=False)[:2],OR) for h in(-.022,.022)]+[(*elip(b+Rb@np.array([np.cos(z)*.143,np.sin(z)*.143,0]),(.011,.011,.011),6,8),OR) for z in np.arange(12)*PI_/6],'spine02','pandero','plas')
# ---- piernas de elefante: pliegues, tobilleras y patas con unas
pant(R2,z1=.1,t1=1.08,off=.010,sim=None,arr=.8,dec=.4,sub=0)
funda2('p',1.05,2.0,lambda Q,c:.020+.016*suave((pz(c)-1.45)/.5)+.004*np.sin(pz(c)*46+Q[:,0]*20),G1,nom='pata',sub=1,dec=.5,suav=3,mat='piel',zonas=[(lambda Q,c:.0045-np.abs(((pz(c)*7.3+Q[:,0]*3.2)%1)-.5)*.055,G2)])
for t_,c_ in((1.66,OR),(1.74,TU),(1.82,OR)): aro('p',t_,.034,.0105,c_,alto=.015,mat='metal' if c_==OR else 'plas')
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];sg=1 if s=='L' else -1;cx=q[:,0].mean()+sg*.004;zs_=q[:,2].min();yb=bon('foot.'+s)[1];pe=Esc(.0065);pe.elip([cx,yb-.034,zs_+.048],[.080,.104,.060],G1,k=.03).elip([cx,yb-.010,zs_+.095],[.066,.070,.050],G1,k=.04);pe.caja([cx,yb-.03,zs_-.060],[.3,.3,.060],G2,k=.008).resta();v,tt=pe.malla(1100);fijo([(v,[tuple(z) for z in tt],G1),(*torno([cx,yb-.034,zs_+.004],[(-.006,.074),(.006,.080)],22,None,sy=1.30),G2)]+[(*elip([cx+np.sin(z)*.072,yb-.034-np.cos(z)*.098,zs_+.026],(.019,.013,.020),7,10),BL) for z in(-.95,-.45,0,.45,.95)],{'foot.'+s:1},'pie','piel')
[TAPA.append(('pie',s)) for s in 'LR']
termina();caraw(ojo=('#5a3a18','#8a5a24','#ffd8a0'),piel=G1,sinojos=1,sinceja=1,sinboca=1,sinnariz=1,rubor=0,pest=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'baobab')
