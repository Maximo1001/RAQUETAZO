cuerpo('menguante',g='m',edad=.2,mus=.52,peso=.14,pier=.75,hom=.24,cint=.45,H=.296,piel='#b89c78',piel2='#6e5a54',mano=.7)
GR,G2,G3,G4,CR,C2,AR,MO,M2,M3,AZ,A2,OR,ON,O3,TU,T2,T3,CU,K2,K3,RO,BL,NE='#94838a','#5e505e','#b8a8a8','#3c3244','#f4e8d0','#d8c4a4','#c89a68','#4a3c74','#322850','#7462a8','#1e2a62','#131a40','#f0bc42','#a8741e','#fff0a8','#5cd4d0','#2c8c98','#b4f4ec','#7a4e32','#4c2e20','#a87848','#d83a42','#fbf4ea','#1a1524'
yn=bon('neck01')[1]
def colC(u,C):
    x=np.abs(u[:,0]);C=np.tile(hx(GR),(len(u),1));q=ruido3(u,16,3);C[(q>.14)]=hx(G3);C[(q<-.24)]=hx(G2);C[(u[:,1]<-.045)&(x>.026+.06*np.clip(-u[:,1]-.05,0,.05))&(u[:,2]<.176)]=hx(AR);C[(u[:,2]<.112+.05*np.clip(-.06-u[:,1],0,.06))&(u[:,1]<-.0)]=hx(CR);C[(u[:,2]<.126)&(x>.040)&(u[:,1]<.0)]=hx(CR);C[(x<.020+.05*np.clip(-.08-u[:,1],-.2,.0))&(u[:,2]>.125)&(u[:,1]>-.20)&(u[:,1]<-.04)]=hx(G2);C[(u[:,1]<-.150)&(u[:,2]>.112)]=hx(AR);C[(u[:,2]<.060)]=hx(C2);return C
E3,E0,V,Tq,N,C,pj,K_=testaM(craneo=(.096,.108,.088),cz=.172,ho=(.108,.042,.036,.023,.019),hz=.126,ha=.024,mej=.030,arco=.015,ojo=(.050,-.084,.188,.0235),col=colC,c1=GR,c2=CR,cm=AR,nar=(.0165,.0125,NE),boca=NE,colm=.022,n=6400,cuello_=.066)
H_=K_['H']
for s in(1,-1):
    ojo3(E3(s*.0500,-.0845,.1880),.0295*H_,(s*.46,-1,.0),'#fff8d8','#f0b428','#ffe88a',tam=.74,parp=G2,parp2=CR,ceja=-22,lad=s,sube=.26,baja=.60)
    n_o='orM'+('d' if s>0 else 'i');orejaT(n_o,E3(s*.058,.014,.232),[s*.34,.06,1.],[s*.28,-1,.05],.160*H_,.054*H_,GR,'#d89a8a',pf=lambda t:np.sin(PI_*np.clip(t*.62+.34,0,1))**.75,hueco=.55,borde=G2,pt=G4,cad=1,tp=.78,n=13)
    if s>0: 
        b=E3(s*.058,.014,.232);d=nor([s*.34,.06,1.]);cab([(*tubo([b+d*.085*H_+np.array([.044,-.012,-.012])*H_+np.array([np.cos(q),0,np.sin(q)])*.0125 for q in np.linspace(0,2*PI_,19)],.0034,up=(0,1,0),m=6,cap=False)[:2],OR)],'aroM','metal')
    for j in range(4): b=E3(s*(.050+.008*j),-.004,.244);gordo([b,b+[s*.014,-.020,.030],b+[s*(.022+.003*j),-.022,.068-.008*j]],.014,.007,col=CR if j%2 else C2,pt=BL,n=7,punta=.1,ref=b+[0,.1,0])
    for j,(z,y,l_,w_,k_) in enumerate(((.178,-.014,.058,.024,GR),(.156,-.022,.082,.029,G3),(.130,-.024,.104,.033,CR),(.104,-.018,.104,.031,CR),(.080,-.008,.082,.026,C2),(.146,.020,.080,.030,G2),(.112,.030,.084,.030,GR))): b=E3(s*(.086-.12*max(0,.11-z)),y,z);gordo([b-[s*.02,0,0],b+[s*l_*.48,.012,-l_*.12],b+[s*l_*.84,.028,-l_*.46],b+[s*l_*.94,.042,-l_*.86]],w_,.015,col=k_,pt=G2 if k_ in(GR,G3) else BL,n=9,g0=.62,g1=.95,punta=.08,ref=b-[s*.1,0,0])
    cab([(*tubo([E3(s*(.016+.004*i),K_['yf']+.014,.112+.007*i),E3(s*.058,K_['yf']+.018,.108+.014*i),E3(s*.096,K_['yf']+.055,.096+.022*i)],lambda t,q:.0021*(1.05-t),m=4)[:2],NE) for i in(-1,0,1)],'bigotesM','plas')
    gordo([E3(s*.022,-.112,.208),E3(s*.050,-.104,.224),E3(s*.078,-.074,.226)],.013,.008,col=G4,pt=G2,n=8,punta=.15,ref=E3(0,0,.17))
# tupe despeinado, crin gris por la nuca y perilla
for i,(a,l_,t) in enumerate(((-.030,.088,-.5),(-.012,.110,-.2),(.008,.118,.2),(.028,.092,.5),(0,.080,0.),(-.02,.075,-.2),(.02,.075,.2))): b=E3(a,-.058+.024*(i>3)+.012*(i%2),.252);gordo([b-[0,-.01,.018],b+[a*.4,-.028,l_*.42],b+[a*1.0+.020*np.sin(i*2),-.034+.05*(i>3),l_*.66],b+[a*1.6+.034*np.sin(i*2),-.010+.06*(i>3),l_*.62]],.030,.018,col=[G2,G4,G2,GR][i%4],pt=G3,n=10,punta=.08,ref=b-[0,-.08,.2])
for i in range(16): t=i/15;b=E3(.018*np.sin(i*2.3),.050+.082*np.sin(t*1.7),.258-.215*t);o=nor([.25*np.sin(i*2.3),.55+.5*t,.55-1.1*t]);gordo([b-o*.012,b+o*.030,b+o*.052+[0,.012,-.026]],.030,.017,col=[G2,G4,GR][i%3],pt=G3 if i%2 else CR,n=7,punta=.1,ref=b-o)
for i in range(3): b=E3((i-1)*.012,-.112,.070);gordo([b+[0,0,.010],b+[(i-1)*.004,-.012,-.022],b+[(i-1)*.006,-.004,-.052]],.018,.012,col=CR if i==1 else C2,pt=BL,n=7,punta=.1,ref=b+[0,.1,0])
# ---- bufanda turquesa con cabos deshilachados, chaleco noche con botones-luna, gaban morado con solapas y forro de estrellas
yc=np.array([0,yn+.004,Z(1.12)])
for i,(r,z,g_) in enumerate(((.100,-.018,.030),(.090,.022,.029),(.078,.056,.022))): ribete([yc+[np.sin(a)*r*1.05,-np.cos(a)*r*1.08,z-.024*np.cos(a)+.008*np.sin(a*3+i*2)] for a in np.linspace(0,2*PI_,34,endpoint=False)],g_,TU,cier=True,m=10,nom='bufM',pat=lambda t,a,v,i=i:np.where((np.abs(((t*13)%1)-.5)<.12)[:,None],hx(T2),np.where((np.abs(((t*13)%1)-.32)<.05)[:,None],hx(T3),hx(TU))))
b=yc+[-.050,.092,-.0];fijo([(*elip(b,(.030,.026,.032),9,12),T2)],'spine01','nudoB','tela')
fl=lambda t,a,v:np.where(((np.abs(t-.80)<.02)|(np.abs(t-.86)<.012))[:,None],hx(T3),np.where((t>.70)[:,None],hx(T2),hx(TU)))
for i,(dx,l_,w_) in enumerate(((-.07,.62,.048),(.03,.48,.044))):
    Lb=[b,b+[dx*.5,.080,.004],b+[dx,.140,-l_*.25],b+[dx*1.3,.165,-l_*.6],b+[dx*1.5,.175,-l_]];cinta(f'bu{i}','spine01',Lb,lambda t,w_=w_:w_*(.66+.40*t),fl,th=.15,seg=4,g=2.4,k=4.5,d=.92,c=2|32|64,up=(0,1,.1),nn=19);q=np.array(Lb[-1]);v,f,c=une([(*tubo([q+[x,0,.006],q+[x*1.05,.003,-.030]],.0050,m=5)[:2],T3 if j%2 else TU) for j,x in enumerate(np.linspace(-w_*.96,w_*.96,9))]);mete('flecoB',v,f,c,'tela',None,wc=reparte(f'bu{i}',v))
CM=top(CR,z0=.40,manga=.2,cuello=-.020,off=.007,nom='camM',sub=0,dec=.5,arr=.4)
VS=prenda('chaleM',lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.36,-1,Q[:,2]-Z(.06)-.06*np.clip(np.abs(Q[:,0])/.1,0,1)*(Q[:,1]<cw0)),c_cuello(Q,-.03)),np.where(Q[:,1]<cw0,np.abs(Q[:,0])-.074*suave((c['z']-.74)/.26),1.)),lambda Q,c:.014,AZ,suav=12,dec=.5,sub=1,borde=.012,forro=A2,pliegues=arruga(.5),zonas=[(lambda Q,c:.0058-np.hypot(((Q[:,0]/.040+.5*(np.floor(Q[:,2]/.036)%2))%1-.5)*.040,((Q[:,2]/.036)%1-.5)*.036),O3)]);[filo(VS,l_,.0055,OR,alto=.008,mat='metal',nom='ribVs') for l_ in VS.lz];botonera(VS,(.16,.28,.40,.52,.64),(.0,),r=.0105,col=OR,alza=.005)
# colgante de luna menguante
p=frente(.80,0,.040)+[0,-.006,0];ma=[(np.cos(a)*.030,np.sin(a)*.030) for a in np.linspace(.75,2*PI_-.75,22)];mb=[(np.cos(a)*.0235+.0105,np.sin(a)*.0235) for a in np.linspace(2*PI_-.98,.98,18)];v,f=placa(np.zeros(3),(ma+mb)[::-1],.007);fijo([(v@giro(0,-28).T+p,f,O3)]+[(*tubo(spl([p+[0,0,.030],frente(.95,s*.036,.030),[s*.070,yn-.055,Z(1.10)]],14),.0032,m=5)[:2],K2) for s in(1,-1)],'spine01','lunaM','brillo')
GB=top(MO,z0=.02,manga=1.74,cuello=-.012,off=lambda Q,c:.030+.012*np.exp(-((bz(c)-1.45)/.25)**2)*(bw(c)>.4),abre=lambda z:.066+.030*suave((z-.55)/.4)-.012*suave((.35-z)/.3),arr=1.4,dec=.42,sub=1,nom='gaban',forro=A2,sim=dict(frames=16,sobra=.05,rig=11),frente_=(OR,.0055,.0095,'metal'),puno=(M2,.0135,.036),zonas=[(lambda Q,c:np.where(bw(c)>.4,(bz(c)-1.56)*.25,-1),M2)])
aro('b',1.60,.034,.0055,OR,alto=.009,mat='metal')
for s in(1,-1):
    P5=[[s*.070,yn+.060,Z(1.15)],[s*.092,yn-.014,Z(1.13)],frente(.92,s*.088,.052),frente(.60,s*.064,.054)];Pe=[[s*.090,yn+.092,Z(1.18)],[s*.146,yn+.0,Z(1.17)],[s*.196,yn-.076,Z(1.00)],frente(.62,s*.128,.062)];A5=spl(np.array(P5),13);B5=spl(np.array(Pe),13);W5=np.concatenate([A5,(A5+B5)/2+[0,-.010,.010],B5]);F5=[(a*13+j,a*13+j+1,(a+1)*13+j+1,(a+1)*13+j) for a in range(2) for j in range(12)];n5=normales(W5,F5);F5=F5 if n5[4:,1].mean()<0 else [f[::-1] for f in F5];n5=normales(W5,F5);fijo([(np.concatenate([W5+n5*.004,W5-n5*.004]),F5+[tuple(k+39 for k in f[::-1]) for f in F5],np.concatenate([np.tile(hx(M3),(39,1)),np.tile(hx(M2),(39,1))])),(*tubo(np.concatenate([B5,A5[-1:]])+n5[26]*.004,.0045,up=(0,-1,0),m=5)[:2],OR)],{'spine01':.7,'spine02':.3},'solapaM','tela')
    bolsillo(GB,s*.140,.20,.036,.034,M2,OR,solapa=M3,boton_=OR,nom='bolM')
fm=lambda t,a,v:np.where((t>.955)[:,None],hx(OR),np.where((t>.86)[:,None],hx(M2),np.where((np.abs(np.abs(np.degrees(a)-180)-0)<3)[:,None],hx(M2),hx(MO))))
falda(.12,1.02,.20,fm,ang=(26,334),off=.044,nc=12,seg=4,n='man',filas=24,forro=A2,r=.045,nt=24,tabla=.008)
rg=np.random.default_rng(5)
for i in range(54):
    ang=rg.uniform(70,290);z=Z(.08)-rg.uniform(.10,.92);p,n=enfal('man',ang,z,-.013);n=-n;x=nor(np.cross(n,[0,0,1]));y=np.cross(x,n);r=rg.uniform(.008,.022);Q=estrella(r,.40) if i%3 else [(np.cos(a)*r*1.5,np.sin(a)*r*1.5) for a in np.linspace(.75,2*PI_-.75,10)]+[(np.cos(a)*r*1.15+r*.55,np.sin(a)*r*1.15) for a in np.linspace(2*PI_-1.0,1.0,8)];V_=np.array([p+x*a_+y*b_ for a_,b_ in Q]);F_=[tuple(range(len(Q)))] if i%3==0 else [tuple(range(10))];nn=normales(V_,F_);cosef('man',[(V_,F_ if (nn[0]@n)>0 else [q[::-1] for q in F_],[O3,BL,T3][i%3])],'estF','luz')
# ---- cinturon con hebilla de luna, mitones de cuero, botas con vendas turquesa, pantalon oscuro
cinto(.10,CU,off=.030,alto=.023,g=.0085,heb='placa',heb_col=OR,trab=K2)
funda2('b',1.66,2.36,.0060,CU,nom='mitonM',suav=2,sub=1,dec=.55,mat='plas',bajo=(K3,.0045,.007));garras('#efe4cc',.018);X['unas']='#efe4cc'
pant('#3a3252',z1=.10,t1=1.50,off=.012,sim=dict(frames=12,sobra=.045,rig=10,grav=.5),dec=.42,sub=1,nom='panM',zonas=[(lambda Q,c:np.where(pz(c)>.05,.0050-np.abs(np.degrees(np.arctan2(Q[:,1]-cw0-.004,np.abs(Q[:,0])-.095)))*.0011,-1),OR)])
def vent(Q,c): return (pz(c)*10+.35*np.sin(np.arctan2(Q[:,1]-cw0,np.abs(Q[:,0])-.13)))%1
funda2('p',1.30,1.72,lambda Q,c:.013+.0060*np.abs(vent(Q,c)),TU,nom='vendaM',suav=1,sub=1,dec=.55,zonas=[(lambda Q,c:.0060-np.abs(vent(Q,c)-.5)*.03,T2)],alto_=(T2,.007,.012))
calza(CU,K2,punta=K3,talon=K2,vira=OR,cordon=CR,lengua=K3,cana=.105,alto=.030,ancho=1.10,puntera=.012,ojal=OR,mat='brillo',taco=.012)
# ---- hatillo de cuadros en su vara, con cantimplora; cola tupida
e=espalda(.80,-.02,.075);d=nor([.52,0,1]);q=e+d*.46;Lv=[e-d*.34+[0,.01,0],e+[0,.004,.0],e+d*.30,e+d*.50];fijo([(*tubo(spl(Lv,22),lambda t,q:.0125*(1+.12*np.sin(t*31)),up=(0,-1,0),m=8)[:2],CU)]+[(*torno(spl(Lv,22)[i],[(-.004,.0135),(0,.017),(.004,.0135)],10,alinea([0,0,1],d),cap=False),K2) for i in(4,9,14)],{'spine01':.7,'spine02':.3},'vara','plas')
c=q+[.012,.0,-.075];v,f=elip([0,0,0],1.,16,30);r=np.array([.092,.086,.084]);k=1+.05*np.sin(np.arctan2(v[:,1],v[:,0])*6)*np.clip(v[:,2]+.3,0,1);v=v*r*k[:,None];v[:,2]+=.030*np.exp(-((v[:,0]**2+v[:,1]**2)/.0012))*(v[:,2]>0);aa=np.arctan2(v[:,1],v[:,0]);ck=((np.floor((aa+PI_)/(PI_/6)+1e-4)+np.floor((v[:,2]+.1)/.024))%2<1);L=[(v+c,f,np.where(ck[:,None],hx(RO),hx(BL)))]
L+=[(*elip(c+[0,0,.092],(.024,.024,.020),8,12),RO)]+[(*tubo([c+[0,0,.092],c+[np.cos(a)*.050,np.sin(a)*.040,.125],c+[np.cos(a)*.092,np.sin(a)*.070,.112]],lambda t,qq:(.024*np.sin(PI_*np.clip(t*.80+.12,0,1))**.8+.002)*np.sqrt(1/((np.cos(qq)/.4)**2+np.sin(qq)**2)),up=(0,0,1),m=8)[:2],RO if i%2 else BL) for i,a in enumerate((.3,1.9,3.4,5.0))];fijo(L,{'spine01':.85,'spine02':.15},'hatillo','tela')
b=c+[-.090,.0,-.005];fijo([(*torno(b,[(-.020,.030),(-.016,.036),(.016,.036),(.020,.030)],18,giro(0,90)),T2),(*torno(b+[0,0,.040],[(-.004,.010),(.012,.009),(.016,.011),(.022,.011),(.023,0)],10),OR),(*tubo([b+[0,np.cos(t)*.037,np.sin(t)*.037] for t in np.linspace(0,2*PI_,25)],.0060,up=(1,0,0),m=6,cap=False)[:2],CU)],{'spine01':.85,'spine02':.15},'cantimplora','plas')
cola([[0,-.01,.0],[.03,.09,-.10],[.09,.20,-.20],[.15,.30,-.27],[.20,.40,-.26],[.23,.48,-.18]],.072,GR,punta=G4,k=9,g=2.4,seg=5,m=12,pr=lambda t:np.sin(PI_*np.clip(t*.80+.15,0,1))**.9*(1+.07*np.sin(t*46))+.02,pat=lambda t,a,v:np.where((t>.86)[:,None],hx(G4),np.where((np.sin(a*3+t*16)>.35)[:,None],hx(G2),np.where((np.sin(a)<-.3)[:,None],hx(CR),hx(GR)))))
termina();caraw(sinojos=1,sinceja=1,sinboca=1,sinnariz=1,piel=GR,rubor=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'menguante')
