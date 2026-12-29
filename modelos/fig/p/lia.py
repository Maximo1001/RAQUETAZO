cuerpo('lia',g='f',mus=.5,peso=.24,pier=.30,hom=-.25,cint=.35,H=.306,piel='#b46e46',piel2='#7c4630',mano=.55)
cabeza(mand=.95,moflete=1.05,nariz=.82,narizx=1.15,labio=1.05,pomulo=.5)
PE,P2,P3,RO,R2,AM,A2,CY,C2,VI,V2,BL,B2,OR,ON,NE='#34305e','#221e40','#5a529a','#fb4f98','#b82a6c','#ffd43a','#d89a1c','#34c8d8','#1c8a9c','#8c5cff','#5a34b8','#fff9f2','#dcd2e4','#f2be3e','#ac7820','#201a38'
C5=(RO,AM,CY,VI);yn=bon('neck01')[1]
# ---- pelo: flequillo recto con mechones de color, dos rodetes trenzados con cascabeles y cintas al vuelo
casco(lo=.82,lat=.46,nuca=.22,vol=.070,surcos=18,col=PE,peina=.8)
for i,a in enumerate((-46,-33,-21,-9,3,15,27,40)): gordo([sobre(a*.35,.95,.09),sobre(a*.8,.86,.17),sobre(a,.72,.19),sobre(a*1.03,.60+.03*np.cos(a/12),.165),sobre(a*1.05,.525-.0022*abs(a)+.015*(i%2),.17)],.034,.018,col=[PE,P2,PE,'#3e3870'][i%4],pt=C5[(i//2)%4] if i in(1,4,6) else P3,g0=.55 if i in(1,4,6) else .7,g1=.72 if i in(1,4,6) else .95,n=11,punta=.55)
for s in(1,-1):
    for j,(a,l_) in enumerate(((64,.20),(76,.30),(90,.24))): gordo([sobre(s*a*.8,.80,.12),sobre(s*a,.60,.165),sobre(s*(a+2),.36,.15),sobre(s*(a-2),.36-l_*.7,.17),sobre(s*(a-6),.36-l_*1.15,.215)],.026,.015,col=PE if j!=1 else P2,pt=CY if s>0 else RO,g0=.70,g1=.85,n=11,punta=.14)
    b=np.array([s*.088,.030,.93*HC]);e_=nor([s*.62,.05,.80]);Rb=alinea([0,0,1],e_)
    for k_,(r_,h_,g_) in enumerate(((.052,.010,.0245),(.036,.036,.0215),(.016,.058,.0190))):
        q=np.linspace(0,2*PI_,int(8*r_/.02)+3);nb=len(q)-1
        for j in range(nb): p0,p1=[b+Rb@np.array([np.cos(x)*r_,np.sin(x)*r_,h_+.006*((-1)**j)]) for x in(q[j]-.12,q[j+1]+.12)];pm=b+Rb@np.array([np.cos((q[j]+q[j+1])/2)*r_*1.12,np.sin((q[j]+q[j+1])/2)*r_*1.12,h_+.008]);gordo([p0,pm,p1],g_*1.5,g_*1.0,col=[PE,P2,'#3e3870'][(j+k_)%3],pt=PE,n=6,punta=.8,ref=b)
    cab([(*tubo([b+Rb@np.array([np.cos(x)*.066,np.sin(x)*.066,-.006]) for x in np.linspace(0,2*PI_,31)],.0105,up=e_,m=8,cap=False)[:2],AM)]+[(*elip(b+Rb@np.array([np.cos(x)*.074,np.sin(x)*.074,-.004]),(.0125,.0125,.0125),8,11),OR) for x in(np.arange(5)*2*PI_/5+.3)],'gomas','metal')
    for i in range(5):
        k=f'ci{s}{i}';q=i*1.25+.4;o=Rb@np.array([np.cos(q)*.05,np.sin(q)*.05,0]);L=[b+o,b+o*2.0+e_*.030,b+o*2.6+e_*.070+[s*.020,.0,0],b+o*3.0+e_*.080+[s*.055,.01,-.040],b+o*3.1+e_*.070+[s*.080,.02,-.100]];cinta(k,'head',np.array(L)+O,lambda t:.0215*(1-t*.25),C5[i%4],th=.12,seg=4,g=3,k=7,d=.88,c=1,up=tuple(e_),nn=13,m=7);v,f=elip(L[-1],(.0115,.0115,.0125),8,11);mete('cascabelC',v+O,f,np.tile(hx(OR),(len(v),1)),'metal',None,wc=reparte(k,v+O))
# mini chistera a rayas ladeada con estrella
hc=sobre(28,.93,.20);Rh=giro(-10,24,0);rb=lambda t,a,v:np.where((np.floor(a/(PI_/6))%2<1)[:,None],hx(RO),hx(BL));v,f=torno([0,0,0],[(-.004,.0),(-.003,.066),(.003,.069),(.008,.064),(.009,.041),(.036,.037),(.066,.044),(.072,.042),(.073,.0)],24);a=np.arctan2(v[:,1],v[:,0]);c=np.where((np.floor((a+PI_)/(PI_/6))%2<1)[:,None],hx(RO),hx(BL));c[v[:,2]<.0085]=hx(VI);c[v[:,2]>.0725]=hx(VI);AC=[(v@Rh.T+hc,f,c)];v,f=torno([0,0,0],[(.009,.0425),(.022,.0405)],24);AC.append((v@Rh.T+hc,f,AM));v,f=placa(np.zeros(3),estrella(.021,.45),.006);AC.append((v@Rh.T+hc+Rh@np.array([0,-.045,.020]),f,OR));AC+=[(*elip(hc+Rh@np.array([np.sin(q)*.071,-np.cos(q)*.071,.001]),(.0062,)*3,6,8),OR) for q in np.arange(12)*PI_/6];cab(AC,'chistera','tela');cab([pluma1(hc+Rh@np.array([.034,.012,.02]),[.5,.3,1],[.8,-.5,0],.090,.014,CY,pt=AM,curva=.2)],'plumaC','tela')
# ---- maillot de arlequin: rombos de cuatro colores con filetes dorados, gorguera doble y mangas farol
dz_=lambda Q:(np.degrees(np.arctan2(Q[:,0],-(Q[:,1]-cw0)))/36,(Q[:,2]-Z(0))/.105)
def rmb(k): 
    def g(Q,c):
        u,w_=dz_(Q);x,y=u+w_,u-w_;i=(np.floor(x)+2*np.floor(y))%4;d=.5-np.maximum(np.abs(x%1-.5),np.abs(y%1-.5));return np.where(i==k,d-.045,-.05)*.10
    return g
ML=top(OR,z0=-.06,manga=.10,cuello=-.016,off=.0075,arr=.25,dec=.5,sub=1,nom='maillot',zonas=[(rmb(k),C5[k]) for k in range(4)])
for s in 'LR':
    fn=rama(s,'b');k_=0 if s=='L' else 1;V_=[];C_=[];n_=30;ts=np.linspace(-.02,.60,9)
    d=nor(fn(.6)-fn(.1));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x)
    for i,t in enumerate(ts):
        h=np.sin(PI_*np.clip((t+.06)/.70,0,1))**.7
        for j in range(n_): q=j/n_*2*PI_;r_=.050+.050*h*(1+.09*np.cos(q*10));V_.append(fn(t)+(x*np.cos(q)+y*np.sin(q))*r_);C_.append(hx((RO,AM)[(j*10//n_)%2] if s=='L' else (CY,AM)[(j*10//n_)%2]))
    F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(8) for j in range(n_)];V_=np.array(V_);mete('farol',V_,F_,np.array(C_),'tela',pw(V_,solo={'upperarm01.'+s:1}));aro('b',.60,.012,.0095,BL,lados=s,alto=.018);c=fn(.66);v,f,_,_=tubo([c+(x*np.cos(q)+y*np.sin(q))*(.062+.008*np.sin(q*10))+d*(.012*np.cos(q*10)) for q in np.linspace(0,2*PI_,51)],lambda t,q:np.sqrt(1/((np.cos(q)/.006)**2+(np.sin(q)/.020)**2)),up=d,m=6,cap=False);fijo([(v,f,BL)],{'upperarm01.'+s:.7,'lowerarm01.'+s:.3},'volanteB','tela')
for r0_,r1_,z_,nt_,am_,c_,k_,ca_ in((.070,.172,1.05,13,.017,CY,OR,.028),(.066,.148,1.12,12,.017,BL,RO,.012),(.060,.118,1.18,10,.014,AM,VI,-.004)): gorguera(r0_,r1_,z_,nt_,am_,c_,k_,cae=ca_)
fijo([(*elip([np.sin(a)*.128,yn-.030-np.cos(a)*.098,Z(.93)-.020*np.cos(a)],(.0145,)*3,9,12),OR) for a in(-.7,0,.7)]+[(*tubo([[np.sin(a)*.128-.010,yn-.043-np.cos(a)*.098,Z(.93)-.020*np.cos(a)-.002],[np.sin(a)*.128+.010,yn-.043-np.cos(a)*.098,Z(.93)-.020*np.cos(a)-.002]],.0024,m=5)[:2],NE) for a in(-.7,0,.7)],'spine01','cascabeles','metal')
botonera(ML,(.66,.50,.34),(0,),r=.0165,col=BL,alza=.006,mat='tela')
# ---- tutu de tres pisos de picos con cascabeles, faja de rayas y lazo gigante
for i,(l,vu,o,c1,c2,z_) in enumerate(((.300,.24,.012,BL,B2,.09),(.235,.24,.020,CY,C2,.11),(.165,.20,.030,RO,AM,.13))):
    falda(z_,l,vu,(lambda c1,c2,i:lambda t,a,v:np.where((t>.86)[:,None],hx(OR if i else CY),np.where((np.floor(np.degrees(a)/20)%2<1)[:,None],hx(c1),hx(c2))))(c1,c2,i),off=o,nc=12,seg=2,n=f'tu{i}',filas=11,forro=[V2,C2,R2][i],r=.035,nt=18,tabla=.012,dient=.036)
A_=[]
for i in range(9): q,n_=enfal('tu2',i*40+20,Z(.13)-.150,.008);A_.append((*elip(q+[0,0,-.012],(.0115,)*3,8,11),OR))
cosef('tu2',A_,'casF','metal')
e_=elipse(.145,.036);ribete([e_(a) for a in np.linspace(0,2*PI_,40,endpoint=False)],.0095,VI,cier=True,alto=.030,nom='faja',m=8,n=60,pat=lambda t,a,v:np.where((np.sin(t*2*PI_*30)>0)[:,None],hx(VI),hx(AM)));q=e_(0)+[0,-.012,0];v,f=placa(q+[0,-.006,0],estrella(.034,.46),.008);fijo([(v,f,OR),(*elip(q+[0,-.014,0],(.012,.006,.012),7,10),RO)],'spine05','estrellaF','metal')
q=espalda(.17,0,.050);L=[(*elip(q,(.026,.022,.028),8,12),AM)]
for s in(1,-1): L+=[(*tubo(spl([q,q+[s*.070,.040,.075],q+[s*.160,.050,.060],q+[s*.165,.046,-.030],q+[s*.075,.034,-.040],q],16),lambda t,qq:np.sqrt(1/((np.cos(qq)/(.040*(.35+.65*np.sin(PI_*t))))**2+(np.sin(qq)/.009)**2)),up=(0,1,0),m=9)[:2],CY if s>0 else RO)]
fijo(L,'spine05','lazoG','tela')
# ---- serpentinas de feria desde los hombros
for s in(1,-1):
    for i in range(3): b=np.array([s*.095,.070,Z(.98)-.045*i]);cinta(f'se{s}{i}','spine01',[b,b+[s*.090,.090,.045-.030*i],b+[s*.190,.155,.055-.060*i],b+[s*.290,.200,.010-.085*i],b+[s*.380,.230,-.080-.100*i],b+[s*.450,.260,-.130-.110*i]],lambda t:.0340*(1-.2*t),C5[(i+(s>0)*2)%4],th=.10,seg=5,g=1.5,k=5,d=.93,c=0,nn=17,pt=C5[(i+1+(s>0)*2)%4],m=7)
    p=np.array([s*.095,.068,Z(.95)]);v,f=placa(p+[0,.006,0],estrella(.030,.5),.007);fijo([(v,f,OR)],'spine01','estrellaH','metal')
# ---- guantes de gala con boton, mallas de rayas distintas, ligas y zapatos de cascabel
funda2('b',1.34,9,.0055,BL,nom='guanteG',suav=2,sub=0,dec=.55,alto_=(CY,.0085,.016,'tela'))
for s in 'LR':
    fn=rama(s,'b');d=nor(fn(1.4)-fn(1.2));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);c=fn(1.33);v,f,_,_=tubo([c+(x*np.cos(q)+y*np.sin(q))*(.054+.007*np.sin(q*9))-d*(.010*np.cos(q*9)) for q in np.linspace(0,2*PI_,46)],lambda t,q:np.sqrt(1/((np.cos(q)/.006)**2+(np.sin(q)/.017)**2)),up=d,m=6,cap=False);fijo([(v,f,AM if s=='L' else RO)],{'lowerarm01.'+s:1},'volanteG','tela')
for ld,c_ in(('L',RO),('R',C2)): pant(BL,z1=.02,t1=1.94,off=.005,sim=None,arr=0,dec=.42,sub=1,lados=ld,nom='mallas'+ld,zonas=[(lambda Q,c:.0150-np.abs((Q[:,2]/.076)%1-.5)*.076,c_)])
pant(VI,z1=.04,t1=.34,off=.011,sim=None,arr=.4,dec=.7,sub=0,nom='pololo');aro('p',.36,.014,.012,AM,alto=.018);aro('p',.94,.014,.0085,AM,lados='R',alto=.014);aro('p',.94,.014,.0085,CY,lados='L',alto=.014)
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];sg=1 if s=='L' else -1;x0,y0,y1,zb=q[:,0].mean()+sg*.003,q[:,1].min(),q[:,1].max(),q[:,2].min();c1,c2=((AM,RO) if sg>0 else (RO,AM));e=Esc(.0058);e.elip([x0,(y0+y1)/2-.012,zb+.028],[.054,(y1-y0)/2+.028,.040],c1,k=.02).elip([x0,y1-.055,zb+.062],[.044,.050,.050],c1,k=.03).cap([[x0,y0-.004,zb+.022],[x0,y0-.046,zb+.026],[x0,y0-.074,zb+.056],[x0,y0-.070,zb+.090],[x0,y0-.048,zb+.098]],[.034,.024,.016,.010,.006],c2,k=.018,n=12);e.caja([x0,0,zb-.058],[.4,.5,.052],NE,k=.004).resta();v,t=e.malla(1500);fijo([(v,[tuple(i) for i in t],e.colores(v,.006))],{'foot.'+s:1},'zapatoC','brillo');fijo([(*elip([x0,y0-.044,zb+.098],(.0170,)*3,9,12),OR),(*tubo([[x0-.011,y0-.058,zb+.096],[x0+.011,y0-.058,zb+.096]],.0026,m=5)[:2],NE)],{'foot.'+s:1},'cascabelZ','metal');v2,f2=caja([x0,(y0+y1)/2-.010,zb-.004],[.050,(y1-y0)/2+.022,.009],None,.4);fijo([(v2,f2,V2)],{'foot.'+s:1},'suelaC','plas');L=[]
    for j in range(8): a=j*PI_/4;o=np.array([np.sin(a),-np.cos(a),0]);c=np.array([x0,bon('foot.'+s)[1]+.004,zb+.108]);L.append(pluma1(c+o*.040,o*1.0+[0,0,-.55],[o[0]*.5,o[1]*.5,1],.062,.022,[c1,c2][j%2],pt=OR,curva=.05,m=5));L.append((*elip(c+o*.092+[0,0,-.038],(.0072,)*3,6,8),OR))
    fijo(L,{'foot.'+s:.7,'lowerleg01.'+s:.3},'picosZ','tela');TAPA.append(('pie',s))
def mk(k,po,**q):
    if k: return [po([(s*.235,.345),(s*.205,.300),(s*.235,.240),(s*.265,.300)],c_,.95) for s,c_ in((1,'#fb4f98'),(-1,'#34c8d8'))]+[po([(s*.225,.560),(s*.205,.610),(s*.225,.690),(s*.245,.610)],c_,.95) for s,c_ in((1,'#fb4f98'),(-1,'#34c8d8'))]+[po([(np.sin(i*PI_/5)*(.030 if i%2==0 else .013)-.0,.660+np.cos(i*PI_/5)*(.036 if i%2==0 else .016)) for i in range(10)],'#ffd43a',.95)]
    return None
termina();caraw(ojo=('#8a3a00','#f0982a','#fff0a0'),ceja='#2a2040',cg=.020,ct=.05,ca=.03,labio='#c03a66',labio2='#e86a90',rubor=.45,rub='#ff5a88',bs='sonrisa',bw=.12,eh=.088,R=.074,pest=1.3,parpado='#5ad8e4',marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'lia')
