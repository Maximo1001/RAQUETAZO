cuerpo('forte',g='f',edad=.25,mus=.35,peso=.80,pier=.35,hom=.10,cint=-.05,H=.292,piel='#f6cdae',mano=.4)
cabeza(mand=1.02,moflete=1.16,nariz=.85,labio=1.15,pomulo=.55,menton=.9)
PE,P2,P3='#d4541c','#a83a12','#f58a3c';GR,G2,G3,OR,ON,O3,BL,B2,TU,RO='#a81e4e','#741236','#de4a7a','#f2bc3a','#b47a1e','#ffe28a','#fff6ec','#ead6cc','#38c4b8','#f07aa2'
# ---- peinado de opera: tres pisos de ondas trenzadas, bucles y tirabuzones
casco(lo=.82,lat=.50,nuca=.20,vol=.085,surcos=16,col=PE,peina=.6);rg=np.random.default_rng(2)
for s in(1,-1):
    for a,u1,w_,c_ in((8,.66,.034,PE),(26,.60,.036,P2),(44,.52,.034,PE),(62,.44,.030,P2)): gordo([sobre(s*(a*.35),.90,.12),sobre(s*a*.8,.84,.20),sobre(s*(a+4),.74,.215),sobre(s*(a+18),u1+.06,.20),sobre(s*(a+30),u1+.02,.235),sobre(s*(a+26),u1-.05,.245)],w_,.018,col=c_,pt=P3,g0=.15,g1=.55,n=12,punta=.45)
def ruedo(c_,R_,r_,n_,gi,h_=0,col=None):
    for i in range(n_):
        a=i/n_*2*PI_+gi;L=[c_+np.array([np.cos(a+q)*(R_-.012*abs(q-.4)),np.sin(a+q)*(R_-.012*abs(q-.4)),-r_*.75+r_*1.7*q/.8]) for q in np.linspace(-.12,.92,7)];gordo(L,r_*1.25,r_*.72,col=[PE,P2,PE,'#c04a18'][i%4],pt=P3,g0=.25,g1=.55,n=9,punta=.80,ref=c_)
b0=np.array([0,.018,1.00*HC])
for z,R_,r_,n_,gi in((0,.108,.044,13,0),(.070,.088,.038,11,.3),(.130,.066,.032,9,.1),(.180,.044,.026,7,.4)): ruedo(b0+[0,0,z],R_,r_,n_,gi)
gordo([b0+[.0,.01,.198],b0+[.022,.0,.222],b0+[.012,-.018,.236],b0+[-.010,-.010,.232],b0+[-.006,.006,.222]],.022,.016,col=PE,pt=P3,n=9,punta=.7,ref=b0)
def tira(p,l_,r_,g_,vu,k,sg):
    t=np.linspace(0,1,24);L=np.stack([p[0]+sg*.010*t+np.cos(t*vu*2*PI_)*r_*(1-.35*t),p[1]-.004*t+np.sin(t*vu*2*PI_)*r_*(1-.35*t),p[2]-l_*t],1);cadena(k,'head',np.array([p,p-[0,0,l_*.5],p-[0,0,l_]])+O,r=.02,g=6,k=9,kf=.6,d=.9,c=1|2|32);gordo(list(L),g_,g_*.60,col=PE,pt=P3,n=24,cad=k,punta=.86,ref=p-[sg*.2,-.05,0],g0=.2,g1=.9)
for s in(1,-1): tira(sobre(s*74,.44,.20),.300,.017,.024,3.4,f'ti{s}',s);tira(sobre(s*92,.42,.20),.235,.015,.021,3.0,f'tj{s}',s);tira(sobre(s*60,.52,.20),.120,.011,.013,2.4,f'tk{s}',s)
for i,a in enumerate((126,150,180,210,234)): gordo([sobre(a,.18,.05),sobre(a,.42,.12),sobre(a,.75,.13),b0+[0,.03,.0]],.044,.020,col=PE if i%2 else P2,pt=P3,g0=.4,g1=.9,n=9,punta=.97)
# candelabro: aro doble con volutas, seis velas encendidas y lagrimas de cristal
c=b0+[0,0,.050];AC=[];VE_=[];LU_=[];CR_=[]
for z,R_,r_ in((0,.158,.0075),(-.016,.150,.0048)): AC.append((*tubo([c+[np.cos(a)*R_,np.sin(a)*R_,z] for a in np.linspace(0,2*PI_,45)],r_,up=(0,0,1),m=7,cap=False)[:2],OR))
for i in range(7):
    a=i/7*2*PI_-PI_/2;o=np.array([np.cos(a),np.sin(a),0]);t_=np.array([-o[1],o[0],0]);p=c+o*.158;AC+=[(*tubo([c+o*.085+[0,0,.004],c+o*.120+[0,0,-.022],p+[0,0,0]],.0050,m=6)[:2],ON),(*torno(p,[(-.012,.006),(.0,.012),(.010,.021),(.014,.024),(.017,.012)],12),OR)]+[(*tubo([p+t_*s*.006,p+t_*s*.030+[0,0,-.016],p+t_*s*.046+[0,0,.0],p+t_*s*.036+[0,0,.012],p+t_*s*.028+[0,0,.004]],.0036,m=5)[:2],O3) for s in(1,-1)]
    h=.058+.012*(i%2);VE_+=[(*tubo([p+[0,0,.014],p+[0,0,.014+h]],.0102,m=9)[:2],BL),(*elip(p+o*.009+[0,0,.012+h*.78],(.0045,.0045,.013),5,6),B2)];LU_+=[(*tubo([p+[0,0,.016+h],p+[.002,0,.030+h],p+[-.001,0,.050+h]],lambda t,q:.0105*np.sin(PI_*np.clip(t*.80+.20,0,1))**.8+.0006,m=7)[:2],'#ffd23a'),(*elip(p+[0,-.0,.026+h],(.0055,.0065,.010),5,7),'#fff8d8')]
    q=c+np.array([np.cos(a+.45),np.sin(a+.45),0])*.158;CR_+=[(*elip(q+[0,0,-.018],(.0055,.0055,.0055),5,7),'#d8fff8'),(*tubo([q+[0,0,-.026],q+[0,0,-.042],q+[0,0,-.062]],lambda t,qq:.0095*np.sin(PI_*np.clip(t*.75+.22,0,1))+.0005,m=6)[:2],TU)]
cab(AC,'candelabro','metal');cab(VE_,'velas','plas');cab(LU_,'llamas','luz');cab(CR_,'lagrimas','brillo')
for s in(1,-1): p=sobre(s*92,.28,.02);cab([(*torno(p+[s*.018,0,-.010],[(-.004,0),(-.002,.012),(.003,.012),(.005,0)],12,giro(0,s*90)),OR),(*tubo([p+[s*.018,0,-.022],p+[s*.018,0,-.044],p+[s*.018,0,-.074]],lambda t,qq:.0125*np.sin(PI_*np.clip(t*.75+.20,0,1))+.0006,m=8)[:2],TU)],'pend','brillo')
# ---- corpino de terciopelo con ballenas, escote de encaje y perlas
sw=lambda Q:Z(.80)+.020*np.cos(np.clip(np.abs(Q[:,0])/.075,0,1)*2*PI_-PI_)*-1*(Q[:,1]<cw0+.03)
CO_=prenda('corpino',lambda Q,c:np.minimum(np.where(bw(c)>.30,-1,Q[:,2]-Z(.12)+.05*np.clip(1-np.abs(Q[:,0])/.09,0,1)*(Q[:,1]<cw0)),sw(Q)-Q[:,2]),lambda Q,c:.016-.006*np.exp(-((c['z']-.28)/.14)**2),GR,suav=12,dec=.6,sub=1,borde=.014,forro=G2,pliegues=arruga(.22),gl=.12,zonas=[(lambda Q,c:np.where(Q[:,1]<cw0+.02,.034+.05*np.clip((c['z']-.2)/.6,0,1)-np.abs(Q[:,0]),-1),G2)])
[filo(CO_,l_,.0060,OR,alto=.0095,mat='metal',nom='ribCo') for l_ in CO_.lz]
for s in(1,-1):
    costura(CO_,[frente(z,s*(.036+.05*np.clip((z-.2)/.6,0,1)),.03) for z in(.77,.65,.5,.35,.22,.12)],.0046,OR,alto=.007,mat='metal',nom='ballena',n=20);costura(CO_,[frente(z,s*(.085+.055*np.clip((z-.2)/.6,0,1)),.03) for z in(.72,.55,.40,.25,.14)],.0030,ON,alto=.005,mat='metal',nom='ballena2',n=16)
for z in(.18,.28,.38,.48,.58,.68): w_=.030+.05*np.clip((z-.2)/.6,0,1);costura(CO_,[frente(z+.03,-w_*.8,.03),frente(z,0,.03),frente(z+.03,w_*.8,.03)],.0034,O3,alto=.0045,mat='metal',nom='galonV',n=9);botonera(CO_,(z,),(0,),r=.0075,col=BL,alza=.004,mat='brillo')
# rosetones de tul en el escote, perlas y joya
G_=[]
for i,x in enumerate(np.linspace(-1,1,15)):
    a=x*1.72;p=np.array([np.sin(a)*(abs(bon('upperarm01.L')[0])+.010),0,0]);q=elipse(.80,.030)(a) if abs(a)<1.2 else None;pp=q if q is not None else elipse(.80,.030)(a);pp=pp+[0,0,.016+.014*np.cos(a*2.2)]
    for k_ in range(5): b=k_/5*2*PI_+i;o=nor((pp-[0,cw0,pp[2]])*[1,1,0]);t_=np.array([-o[1],o[0],0]);G_.append((*elip(pp+o*.010+t_*np.cos(b)*.013+[0,0,np.sin(b)*.012],(.0125,.0125,.0105),5,7),[BL,B2,RO][(k_+i)%3 if i%2 else (k_%2)]))
fijo(G_,'spine02','tul','tela');p=frente(.80,0,.052);fijo([(*torno(p,[(-.008,.027),(.004,.030),(.010,.021),(.011,0)],18,giro(84)),OR)]+[(*elip(p+[np.sin(q)*.029,-.004,np.cos(q)*.029],.0058,5,7),BL) for q in np.arange(10)*2*PI_/10],'spine02','joya','metal');fijo([(*elip(p+[0,-.013,0],(.017,.010,.020),8,12),TU)],'spine02','joyaP','brillo')
yn=bon('neck01')[1];fijo([(*elip([np.sin(a)*(.066+.0*a),yn-.010-np.cos(a)*(.070),Z(1.17)-.012*np.cos(a)],.0098,6,8),BL) for a in np.linspace(0,2*PI_,23)[:-1]]+[(*elip([np.sin(a)*.090,yn-.012-np.cos(a)*.098,Z(1.11)-.050*np.cos(a)*(np.cos(a)>0)],.0088,6,8),BL) for a in np.linspace(-1.6,1.6,19)],'neck01','perlas','brillo')
# ---- mangas farol de gasa caidas del hombro y guantes de opera
for s in 'LR':
    funda('b',s,.20,.72,lambda t,a:.020+.050*np.sin(PI_*np.clip(t,0,1))**.65*(1+.10*np.cos(a*9)),lambda t,a,v:np.where((np.cos(a*9)>-.3)[:,None],hx(GR),hx(G3)),n=12,m=36,nom='farol');fn=rama(s,'b');G_=[]
    for t_,nn in((.20,12),(.72,12)):
        c=fn(t_);d=nor(fn(.8)-fn(.1));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);G_+=[(*elip(c+(x*np.cos(q)+y*np.sin(q))*.070,(.0135,.0135,.0115),5,7),BL if i%2 else B2) for i,q in enumerate(np.arange(nn)/nn*2*PI_)]
    fijo(G_,{'upperarm01.'+s:1},'puntilla','tela')
funda2('b',.86,2.95,lambda Q,c:.007+.004*np.abs(np.sin(bz(c)*44))*(bz(c)<1.5),BL,nom='guanteO',suav=3,dec=.7,sub=0,alto_=(OR,.008,.013,'metal'));aro('b',1.62,.012,.0085,OR,alto=.014,lados='LR',mat='metal');aro('b',1.54,.012,.0065,TU,lados='L')
# ---- falda de gala: base de campana, tres volantes rizados y sobrefalda recogida con lazos
fa=lambda c1,c2:(lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((t>.80)[:,None],hx(BL),np.where((np.sin(a*30)>.2)[:,None],hx(c1),hx(c2)))))
falda(.14,.94,.25,lambda t,a,v:np.where((t>.95)[:,None],hx(OR),np.where((t>.86)[:,None],hx(BL),hx(GR))),off=.030,nc=14,seg=3,n='fal',filas=20,forro=G2,r=.045,tabla=.010,nt=22)
def volante(n,t0,t1,k_,c1,c2,nt=30):
    e=elipse(.14,.030);h=elipse(.0,.038)
    def R_(a,t):
        T=t0+(t1-t0)*t;p=e(a);z=p[2]-.94*T;u=suave((p[2]-z)/max(.03,p[2]-Z(0)));b=p*(1-u)+h(a)*u;d=np.array([np.sin(a),-np.cos(a),0]);return np.array([b[0],b[1],z])+d*(.25*T**1.15+.010+.034*t**1.3*(1+.0*k_))
    panel(n,'pelvis',None,None,c1,(0,360),nc=12,seg=1,rec=R_,filas=9,tabla=.018,nt=nt,dient=.010,pat=fa(c1,c2),forro=G2);pegada(n,'fal')
volante('v3',.56,.86,1,G3,GR);volante('v2',.30,.62,1,GR,G2,26);volante('v1',.02,.36,1,G3,GR,22)
B_=[o for o in OB if o['n']=='fal'][0];kt=cKDTree(B_['V']);V1=[o for o in OB if o['n'] in('v1','v2')];G_=[]
for i in range(8):
    a=i/8*2*PI_+PI_/8;d=np.array([np.sin(a),-np.cos(a),0]);p=elipse(.14,.030)(a);z=p[2]-.94*.40;p=np.array([p[0],p[1],z])*[1.18,1.18,1]+d*(.25*.40**1.15+.056);t_=np.array([d[1],-d[0],0])
    G_+=[(*elip(p,(.0125,.0125,.0125),6,9),OR)]+[(*tubo([p,p+t_*s*.030+[0,0,.022],p+t_*s*.052+[0,0,.004],p+t_*s*.030+[0,0,-.010],p],lambda t,q:.0085,m=6)[:2],BL) for s in(1,-1)]+[(*tubo([p,p+t_*s*.014+[0,0,-.034]+d*.004,p+t_*s*.022+[0,0,-.066]+d*.010],lambda t,q:.0085*(1+.5*t),up=d,m=5)[:2],BL) for s in(1,-1)]
v,f,c=une(G_);_,ix=kt.query(v);mete('lazosF',v,f,c,'tela',None,wc=[B_['wc'][i] for i in ix])
# cola de gala por detras con borde de armino
falda(.13,1.02,.42,lambda t,a,v:np.where((t>.92)[:,None],hx(BL),np.where((np.abs(np.abs(np.degrees(a)-180)-44)<3)[:,None],hx(OR),np.where((np.abs(t-.80)<.03)[:,None],hx(OR),hx(G2)))),ang=(128,232),off=.075,nc=5,seg=4,n='colaG',filas=22,forro=GR,r=.05,dient=.012,nt=8)
q=espalda(.16,0,.060);fijo([(*elip(q,(.030,.022,.028),8,11),OR)]+[(*tubo([q,q+[s*.060,.010,.050],q+[s*.115,.016,.010],q+[s*.060,.012,-.022],q],lambda t,qq:.022*(.6+.4*np.sin(PI_*t)),up=(0,1,0),m=7)[:2],G3) for s in(1,-1)]+[(*tubo([q,q+[s*.040,.020,-.080],q+[s*.060,.040,-.170]],lambda t,qq:.024*(.6+.5*t),up=(0,1,0),m=6)[:2],G3) for s in(1,-1)],'spine05','lazoB','tela')
cinto(.14,OR,off=.030,alto=.012,heb='redonda',heb_col=TU,tach=None)
# ---- medias y zapatos de escena
pant(BL,z1=.1,t1=1.96,off=.004,sim=None,arr=0,dec=.3,sub=0)
calza(GR,ON,punta=OR,talon=OR,vira=OR,cordon=None,cana=.0,alto=.030,ancho=1.0,taco=.03,afila=.8,mat='brillo')
termina();caraw(ojo=('#0f5a3a','#2ab07a','#c8ffd8'),ceja='#8a3a14',cg=.020,ct=.10,ca=.036,labio='#c01e3e',labio2='#e8506a',rubor=.5,pest=1.2,parpado='#38b0a8',bs='sonrisa',eh=.082,marcas=lambda k,po,**q:(po([(.115,.165),(.128,.172),(.134,.160),(.122,.150)],'#4a1a20',1)) if k else None)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'forte')
