cuerpo('olga',g='f',edad=.4,mus=.55,peso=1.0,pier=-.15,hom=.45,cint=-.65,H=.345,piel='#f4f0ea',piel2='#c0c4d8',mano=1.05)
BL,B2,B3,B4,NE,N2,AM,A2,A3,A4,RO,R2,R3,VE,V2,V3,CR,CU,K2,ME,M2,NA,PZ,P2,AZ,OR='#fbf7f0','#d2d6e6','#a4acc8','#7a84a8','#1c1a2a','#34324a','#f6b42c','#c67c16','#ffdc72','#8a5010','#d8384a','#941e34','#ff7c80','#2a7c80','#17505c','#5cb8b0','#fff2d8','#7a4e30','#4a2e1e','#c0cad8','#76829c','#f28a3a','#8ac4e0','#4a8cb8','#2c4a80','#f0c04a'
X['dibujo']=dict(l=.52,w=1.2,h=1.2)
X['sonrisa']=2.2
H_=HC/.30;yn=bon('neck01')[1];rg=np.random.default_rng(5)
# ---- cabeza de osa polar: hocico largo y ancho, mofletes de pelo, orejillas redondas
def colO(u,C):
    q=ruido3(u*H_,17,6);C=C.copy();C[(q>.25)]=hx(B2);C[(u[:,1]>.02)&(q>.0)]=hx(B2);C[(u[:,2]<.050)&(q<.1)]=hx(B2);return C
E3,E0,V,Tq,N,C,pj,K_=testaM(arz=(.040,.041,.014),craneo=(.122,.122,.102),cz=.172,ho=(.074,.056,.046,.042,.032),hz=.116,ha=.012,mej=.052,arco=.014,ojo=(.056,-.098,.186,.0230),col=colO,c1=BL,c2=BL,cm=BL,nar=(.0260,.0175,NE),boca=N2,colm=0,n=6200,cuello_=.092,hocico2=1.06)
for s in(1,-1):
    ojazo(E3(s*.0580,-.0900,.1900),.0330*H_,(s*.12,-1,.0),lad=s,iris='#16263a',iris2='#4a90c8',tam=.80,parp=B3,parp2=BL,sube=.62,baja=.22,ceja=3)
    orejaT(f'orO{"d" if s>0 else "i"}',E3(s*.096,.026,.222),[s*.85,.10,.60],[s*.15,-1,.10],.060*H_,.045*H_,BL,'#e8b0b4',pf=lambda t:(1-t**2.6)**.5*.98+.02,hueco=.42,borde=B2,cad=1)
    gordo([E3(s*.026,-.118,.236),E3(s*.056,-.112,.240),E3(s*.090,-.082,.222)],.016,.010,col=B3,pt=B4,n=9,punta=.2,ref=E3(0,0,.15));cab([(*elip(pj(E3(s*.090,-.10,.122),-.001),E3(.0190,.006,.0130),8,12,giro(0,0,s*32)),'#ffb4b0')],'colO','piel')
    for j in range(6): b=pj(E3(s*(.112-.003*j),-.035+.018*j,.128-.016*j));o=nor([s,-.25+.2*j,-.55]);gordo([b-o*.010,b+o*.022,b+o*.044-[0,0,.010]],.034,.016,col=BL if j%2 else B2,pt=BL,n=7,punta=.15,ref=E3(0,0,.12))
    for k in range(4): p=pj(E3(s*(.026+.009*(k%2)),-.17,.112-.007*k),.001);cab([(*elip(p,(.0024,)*3,4,6),N2)],'motaO','plas')
pelusa(V,N,hw(V),lambda q:((q[:,1]>-.03*H_)&(q[:,2]<.16*H_)&(q[:,2]>-.02)).astype(float),lambda q:.036,lambda q:np.where((ruido3(q,22,3)>.12)[:,None],hx(B3),np.where((ruido3(q,20,5)>.0)[:,None],hx(BL),hx(B2))),lambda q:np.stack([q[:,0]*2,.3+0*q[:,0],-1+0*q[:,0]],1),n=170,nom='pelajeO',forma=(.6,2.2),cab=True)
# ---- gorro de punto: canale vuelto, grecas nordicas, pompon, orejeras con trenzas y anzuelos prendidos
hc=E3(0,.018,.224);Rh=giro(-10,5);n_=96;a=np.linspace(0,2*PI_,n_,endpoint=False);PF=[(.006,.126),(.036,.130),(.064,.122),(.090,.098),(.108,.066),(.118,.030),(.120,.0)];uu=np.linspace(0,1,24);zz=np.interp(uu,np.linspace(0,1,7),[q[0] for q in PF]);rr=np.interp(uu,np.linspace(0,1,7),[q[1] for q in PF]);V_=[];cc=[]
for i_,(z,r) in enumerate(zip(zz,rr)):
    k=1+.018*np.abs(np.sin(a*24));V_.append(np.stack([np.sin(a)*r*k,-np.cos(a)*r*k*1.02,np.full(n_,z)],1)*H_);C_=np.tile(hx(VE),(n_,1));t=np.abs(((a/(2*PI_)*12)%1)-.5)*2;zq=(z-.050)/.018;C_[(np.abs(zq)<1.)&(np.abs(np.abs(zq)-(1-t))<.42)]=hx(CR);C_[(np.abs(z-.024)<.004)|(np.abs(z-.076)<.004)]=hx(RO);C_[z>.098]=hx(V2);cc.append(C_)
V_=np.concatenate(V_);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(23) for j in range(n_)];cab([(V_@Rh.T+hc,F_,np.concatenate(cc))],'gorroO','tela');V_=[];cc=[]
for z,r in((-.026,.128),(-.030,.138),(-.010,.145),(.010,.144),(.022,.138),(.024,.128)): k=1+.022*(np.arange(n_)%4<2);V_.append(np.stack([np.sin(a)*r*k,-np.cos(a)*r*k*1.02,np.full(n_,z)],1)*H_);cc.append(np.where((np.arange(n_)%4<2)[:,None],hx(CR),hx('#dcc8a4')))
V_=np.concatenate(V_);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(5) for j in range(n_)];cab([(V_@Rh.T+hc,F_,np.concatenate(cc))],'vueltaO','tela');c=hc+Rh@(np.array([0,.004,.142])*H_);PM=[(*elip(c,.034*H_,9,14),R2)]
for i in range(110): z=1-2*(i+.5)/110;q=i*2.39996;s_=np.sqrt(1-z*z);d=np.array([s_*np.cos(q),s_*np.sin(q),z]);PM.append((*tubo([c+d*.024*H_,c+d*.050*H_*rg.uniform(.9,1.1)],lambda t,qq:.0085*(1-.45*t),m=5)[:2],[RO,R3,RO,R2][i%4]))
cab(PM,'pomponO','pelo');G_=[]
for x,k in((-.052,NA),(-.026,V3)): p=hc+Rh@(np.array([x,-.142,.0])*H_);G_+=[(*tubo(spl([p+[0,-.006,.016],p+[0,-.010,-.006],p+[.008,-.010,-.018],p+[.015,-.010,-.008]],10),.0022,m=5)[:2],ME)];v,f,c_=cierra2([pluma1(p+[0,-.010,.010],[q_,-.4,.8],[0,-1,0],.034,.008,kk,pt=CR,curva=.1,m=5) for q_,kk in((-.4,k),(0,RO),(.4,k))]);G_.append((v,f,c_));G_.append((*elip(p+[0,-.011,.010],(.006,)*3,5,7),OR))
cab(G_,'moscasO','pelo')
# ---- chubasquero amarillo: canesu, tapeta con trabillas de madera, bolsillos, capucha caida, reflectantes
pan=lambda Q,c:.030+(.050*np.exp(-((c['z']-.36)/.32)**2)*np.clip(-(Q[:,1]-cw0)/.10+.25,0,1))*(bw(c)<.4)+.012*np.exp(-((bz(c)-1.45)/.3)**2)*(bw(c)>.4)
CH=top(AM,z0=-.02,manga=1.62,cuello=-.030,off=pan,arr=1.2,dec=.40,sub=1,nom='chubas',forro=RO,mat='plas',gl=.5,sim=dict(frames=14,sobra=.045,rig=12),puno=(A2,.0140,.030),ribc=(A2,.0110,.020),zonas=[(lambda Q,c:np.where((bw(c)<.5)&(bz(c)<.2),.0035-np.abs(Q[:,2]-Z(.80)-.018*np.cos(Q[:,0]*18)),-1),A2),(lambda Q,c:np.where(bw(c)>.4,.030-np.abs(bz(c)-1.28),-1),ME),(lambda Q,c:np.where(Q[:,1]<cw0,.0030-np.abs(np.abs(Q[:,0])-.040),-1),A2)])
for z in(.88,.68,.48,.28,.08):
    p,n1,_=sobre_prenda(CH,frente(z,0,.11));n1=nor(np.asarray(n1));p=np.asarray(p)+n1*.006;cose(CH,[(*tubo([p+[-.030,.002,.006],p+[-.012,-.004,.008],p+[.010,-.006,.006],p+[.010,-.006,-.006],p+[-.012,-.004,-.008],p+[-.030,.002,-.006]],.0032,m=5)[:2],K2),(*tubo([p+[.004,-.008,-.020],p+[.004,-.011,0],p+[.004,-.008,.020]],lambda t,q:.0078*np.sin(PI_*np.clip(t*.72+.14,0,1)),m=8)[:2],CU),(*tubo([p+[.028,.002,.006],p+[.008,-.004,0],p+[.028,.002,-.006]],.0032,m=5)[:2],K2)],nom='trabO')
for s in(1,-1): bolsillo(CH,s*.140,.10,.052,.046,A3,A2,solapa=AM,boton_=CU,nom='bolO')
# capucha caida y cuello rojo de lana
ribete([[np.sin(t)*.150,yn+.040-.110*np.cos(t),Z(1.09)+.012-.045*np.cos(t)*(np.cos(t)>0)] for t in np.linspace(0,2*PI_,40,endpoint=False)],.034,AM,m=11,cier=True,nom='capuO',alto=.034,pat=lambda t,a,v:np.where((np.sin(a*3+t*50)>.82)[:,None],hx(A2),hx(AM)));e=Esc(.009);b=espalda(.92,0,.040);e.elip(b,(.115,.055,.090),AM,k=.03).elip(b+[0,-.02,.05],(.120,.05,.06),AM,k=.03);Vk,Tk=e.malla(1000);mete('capuO2',Vk,[tuple(t) for t in Tk],AM,'plas',pw(Vk,solo={'spine01':.7,'spine02':.3}))
yc=np.array([0,yn+.004,Z(1.16)])
for i,(r,z,g_) in enumerate(((.118,-.010,.028),(.106,.026,.026))): ribete([yc+[np.sin(t)*r,-np.cos(t)*r*1.04,z-.016*np.cos(t)] for t in np.linspace(0,2*PI_,40,endpoint=False)],g_,RO,cier=True,m=10,nom='bufO',pat=lambda t,a,v:np.where((np.sin(t*2*PI_*30)>.55)[:,None],hx(R2),np.where((np.sin(t*2*PI_*5)>.8)[:,None],hx(CR),hx(RO))))
b=yc+[-.070,-.115,-.020];fijo([(*elip(b,(.034,.026,.032),9,12),R2)],'spine01','nudoO','tela')
for i,(dx,l_) in enumerate(((-.020,.34),(-.060,.25))):
    L=[b,b+[dx*.6,-.040,-l_*.45],b+[dx,-.050,-l_]];cinta(f'bo{i}','spine01',L,lambda t:.038+.006*t,lambda t,a,v:np.where((np.abs(t-.78)<.05)[:,None],hx(CR),np.where((np.sin(t*2*PI_*16)>.55)[:,None],hx(R2),hx(RO))),th=.20,seg=3,g=6,k=8,c=64|2,up=(0,-1,0),nn=19);q=np.array(L[-1]);v,f,k=une([(*tubo([q+[x,0,.006],q+[x*1.06,-.002,-.036]],.0060,m=5)[:2],[RO,CR][j%2]) for j,x in enumerate(np.linspace(-.036,.036,7))]);mete('flecO',v,f,k,'tela',None,wc=reparte(f'bo{i}',v))
falda(.02,.42,.13,lambda t,a,v:np.where((t>.95)[:,None],hx(A2),np.where(((t>.72)&(t<.82))[:,None],hx(ME),hx(AM))),ang=(12,348),off=.056,nc=12,seg=2,n='fch',filas=22,forro=RO,r=.06,mat='plas')
cinto(.02,CU,off=.066,alto=.028,g=.0095,heb='caja',heb_col=OR,trab=K2)
# ---- aparejos: cesta con peces, cubo, caña con carrete a la espalda, red
b=elipse(.02,.090)(1.25);cadena('ces','pelvis',np.array([b,b+[.012,0,-.09],b+[.020,0,-.20]]),r=.06,g=8,k=9,kf=.6,d=.86,c=64);c=b+[.045,-.004,-.160];L=[]
na=40;zs=np.linspace(-.070,.055,15);Vq=[];kq=[]
for i,z in enumerate(zs):
    for j in range(na): a_=j/na*2*PI_;r=1+.045*np.sin(j*PI_*.5+(i%2)*PI_);sx=(.058+.012*(z+.07)/.125);Vq.append(c+[np.sin(a_)*sx*r,-np.cos(a_)*.088*r,z]);kq.append(hx('#c8904c') if (j+i)%2 else hx('#8a5a2a'))
Fq=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(14) for j in range(na)];L.append((np.array(Vq),Fq,np.array(kq)));L+=[(*torno(c+[0,0,-.072],[(-.002,.0),(0,.058)],20,sy=1.45),'#6a4420'),(*tubo([c+[np.sin(q)*.073,-np.cos(q)*.094,.056] for q in np.linspace(0,2*PI_,31)],.0085,m=6,cap=False)[:2],'#e0ac60'),(*torno(c+[0,0,.044],[(0,.0),(.001,.064)],20,sy=1.4),NE)]
def pez(p,d,l_,k1,k2):
    d=nor(d);t=np.linspace(0,1,12);v,f,tt,a_=tubo([p+d*l_*x+[0,.010*np.sin(x*4),0] for x in t],lambda t,q:l_*.17*np.interp(t,[0,.12,.40,.80,.90,1],[.1,.62,1,.30,.26,.05])*np.sqrt(1/((np.cos(q)/1.)**2+(np.sin(q)/.62)**2)),up=(0,-1,0),m=10);L=[(v,f,np.where((np.cos(a_)>.1)[:,None],hx(k2),hx(k1)))];e_=p+d*l_*.93
    x=nor(np.cross(d,[0,1,0]));L.append(cierra2([pluma1(e_,d*.8+x*s_,[0,-1,0],l_*.30,l_*.09,k1,pt=k2,m=6) for s_ in(.75,-.75)]));L+=[(*elip(p+d*l_*.13+[s_*0,-l_*.10,0]+x*s_*0,(l_*.035,)*3,5,7),'#ffffff'),(*elip(p+d*l_*.13+[0,-l_*.128,0],(l_*.018,)*3,5,6),NE)];return L
for p,d,l_,k1,k2 in((c+[.010,-.030,.180],(-.15,.0,-1),.170,PZ,CR),(c+[-.018,.020,.165],(.2,.1,-1),.150,R3,CR),(c+[.022,.052,.150],(-.1,-.1,-1),.140,V3,CR)): L+=pez(p-np.array([0,0,.0]),-np.array(d,float)*-1,l_,k1,k2) if 0 else pez(np.array(p)-nor(d)*-.0,d,l_*.0+l_*.62,k1,k2)
v,f,k_=une(L);mete('cesta',v,f,k_,'plas',None,wc=reparte('ces',v));correa((CH,),[[-.150,yn-.050,Z(1.06)],frente(.80,-.090,.09),frente(.45,.050,.10),frente(.12,.170,.09)],.0085,CU,alto=.0175,alza=.010,cier=False,nom='corrO',n=48);correa((CH,),[[-.150,yn-.02,Z(1.07)],espalda(.80,-.110,.07),espalda(.45,.04,.07),espalda(.12,.170,.07)],.0085,CU,alto=.0175,alza=.010,cier=False,nom='corrO',n=48)
p0=espalda(.02,.165,.085);p1=espalda(1.0,-.155,.120);d=nor(p1-p0);LL=[p0-d*.10,p0,p1,p1+d*.42+[0,.03,0],p1+d*.86+[0,.10,0]];x=nor(np.cross(d,[0,1,0]));G_=[(*tubo(spl(LL,26),lambda t,q:.0125*(1-t)**.6+.0026,m=8)[:2],CU),(*tubo([p0-d*.11,p0+d*.10],.0175,m=9)[:2],'#d8a868')]+[(*torno(p0+d*u_,[(-.006,.0195),(.006,.0195)],12,alinea([0,0,1],d)),RO) for u_ in(-.10,.02,.10)];c=p0+d*.17+[0,.034,0];G_+=[(*torno(c,[(-.022,.0),(-.021,.034),(-.016,.034),(-.014,.024),(.014,.024),(.016,.034),(.021,.034),(.022,0)],18,alinea([0,0,1],x)),ME),(*torno(c,[(-.012,.030),(.012,.030)],16,alinea([0,0,1],x),cap=False),CR),(*tubo([c+x*.022,c+x*.034,c+x*.034+d*.030],.0042,m=5)[:2],M2),(*elip(c+x*.042+d*.030,(.010,)*3,6,8),RO)]+[(*tubo([q+[0,.014,0]+alinea([0,0,1],d)@np.array([np.cos(t)*.009,np.sin(t)*.009,0]) for t in np.linspace(0,2*PI_,11)],.0024,m=4,cap=False)[:2],ME) for q in(p0+d*.45,p1+d*.05,p1+d*.42+[0,.03,0])]
fijo(G_,{'spine01':.35,'spine02':.45,'spine03':.2},'cana','plas');e_=np.array(LL[-1]);k='sed';cadena(k,'spine01',np.array([e_,e_-[0,-.01,.10],e_-[0,-.01,.24]]),r=.012,g=6,k=5,kf=.3,d=.90,c=0);v,f,k_=une([(*tubo([e_,e_-[0,-.01,.22]],.0016,m=4)[:2],BL),(*elip(e_-[0,-.01,.17],(.017,.017,.020),8,12),RO),(*elip(e_-[0,-.01,.160],(.0165,.0165,.014),6,12,None,.5,1),CR),(*tubo(spl([e_-[0,-.01,.215],e_-[0,-.01,.236],e_-[.010,-.01,.246],e_-[.017,-.01,.232]],9),.0022,m=5)[:2],ME)]);mete('sedal',v,f,k_,'plas',None,wc=reparte(k,v))
b=elipse(.02,.095)(-1.30);cadena('cub','pelvis',np.array([b,b+[-.012,0,-.09],b+[-.020,0,-.20]]),r=.06,g=8,k=9,kf=.6,d=.86,c=64);c=b+[-.055,0,-.205];L=[(*torno(c,[(-.070,.0),(-.069,.050),(.050,.070),(.056,.074),(.060,.070),(.050,.064),(.020,.0)],22),AZ),(*torno(c,[(-.030,.0590),(-.018,.0605)],22,cap=False),CR),(*tubo([c+[np.sin(q)*.071,0,.050+np.cos(q)*.100] for q in np.linspace(-1.45,1.45,17)],.0050,up=(0,1,0),m=6)[:2],ME)]+[(*caja(c+[x,y,.044+z],(.022,.020,.020),giro(r_,r_*2,r_),.15),k) for x,y,z,r_,k in((-.022,-.020,.0,12,'#d8f4ff'),(.024,-.014,.006,40,'#b0e0f8'),(.0,.026,.004,70,'#e8fbff'))];v,f,k_=une(L);mete('cubo',v,f,k_,'metal',None,wc=reparte('cub',v))
# ---- pantalon de peto verdeazul, botas de agua con vuelta, manoplas sin dedos y garras
pant(VE,z1=.02,t1=1.45,off=.020,ancho=(.7,.6,.020),sim=dict(frames=12,sobra=.05,rig=10,grav=.5),dec=.45,sub=1,nom='panO',zonas=[(lambda Q,c:np.where((ruido3(Q,12,7)>.36),.01,-1),V2)])
funda2('p',1.16,1.95,lambda Q,c:.026+.012*suave((1.4-pz(c))/.24),V2,nom='canaO',suav=4,sub=1,dec=.5,mat='brillo',gl=.4,alto_=(RO,.0180,.034),zonas=[(lambda Q,c:.020-np.abs(pz(c)-1.72),RO)]);calza(V2,NE,punta=RO,talon=RO,vira=RO,cordon=None,cana=.070,alto=.036,ancho=1.26,mat='brillo',taco=.010)
funda2('b',1.66,2.35,.012,RO,nom='mitonO',suav=3,sub=0,dec=.6,alto_=(CR,.0150,.026),bajo=(CR,.0065,.010));garras(N2,.030);X['unas']=N2
cola([[0,0,-.03],[0,.055,-.05],[0,.085,-.06]],.046,BL,punta=B2,n='colaO',pr=lambda t:1.05-.4*t,seg=2,m=9) if 0 else None
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=BL)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'olga')
