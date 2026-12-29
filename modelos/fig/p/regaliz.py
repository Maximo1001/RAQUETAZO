cuerpo('regaliz',g='m',mus=.30,peso=.80,pier=-.45,hom=.05,cint=-.6,H=.360,piel='#8c8a9c',piel2='#4c4a60',mano=.8,baj=.05)
GR,G2,G3,G4,NE,N2,BL,B2,RO,R2,R3,AM,A2,A3,OR,ON,CU,K2,TU,T2,PO,P2,P3='#8e8ca0','#5e5c74','#b8b6c8','#3a384c','#1e1a28','#383248','#fdf9f2','#d8d2de','#e03a3e','#9a1e2c','#ff8478','#ffcc3c','#e0921c','#fff0a8','#f2be44','#a8741e','#6e4630','#42281c','#2ab0b0','#127078','#fff2c8','#f4d078','#d89c3c'
H_=HC/.30;yn=bon('neck01')[1];rg=np.random.default_rng(31)
# ---- cabeza de mapache: antifaz natural, cejas y hocico blancos, bigotes
def colM_(u,C):
    x,y,z=np.abs(u[:,0]),u[:,1],u[:,2];q=ruido3(u*H_,18,4);C=C.copy();j=np.abs(C-hx(GR)).sum(1)<.2;C[j&(q>.24)]=hx(G3);C[j&(q<-.28)]=hx(G2);C[(z>.150-.55*np.clip(x-.05,0,1))&(z<.212-.35*np.clip(x-.04,0,1))&(x>.020)&(y<.035)&(x<.125)]=hx(NE);C[(z>.206-.28*np.clip(x-.04,0,1))&(z<.238-.45*np.clip(x-.04,0,1))&(x>.014)&(y<.01)]=hx(BL);C[(x<.015)&(z>.150)&(y<.02)]=hx(G4);C[(x>.052)&(z<.135)&(z>.060)&(y<.02)]=hx(BL);C[(z<.060)]=hx(G2);return C
E3,E0,V,Tq,N,C,pj,K_=testaM(arz=(.030,.038,.022),craneo=(.118,.110,.098),cz=.168,ho=(.058,.046,.038,.026,.022),hz=.112,ha=.012,mej=.050,arco=.013,ojo=(.056,-.088,.180,.0250),col=colM_,c1=GR,c2=BL,cm=BL,nar=(.0170,.0130,NE),boca=NE,colm=.012,n=7600,cuello_=.074,hocico2=1.12)
for s in(1,-1):
    ojo3(E3(s*.0555,-.0890,.1800),.0320*H_,(s*.30,-1,.0),'#fffaf0','#c8841c','#ffd45a',tam=.82,parp=N2,parp2=NE,ceja=-6 if s>0 else 8,lad=s,sube=.36 if s>0 else .52,baja=.70)
    orejaT(f'orR{"d" if s>0 else "i"}',E3(s*.084,.016,.220),[s*.62,.06,.82],[s*.25,-1,.05],.078*H_,.046*H_,GR,'#d89a9c',pf=lambda t:(1-t**2.4)**.6*.98+.02,hueco=.50,borde=BL,pt=BL,cad=1,tp=.86)
    for j in range(5): b=pj(E3(s*(.120-.003*j),-.045+.020*j,.118-.016*j));o=nor([s,-.25+.2*j,-.45]);gordo([b-o*.010,b+o*.026,b+o*.054-[0,0,.010]],.036,.017,col=[BL,G3,GR][j%3],pt=BL if j<2 else G3,n=7,punta=.15,ref=E3(0,0,.12))
    cab([(*tubo(spl([pj(E3(s*.022,-.18,.104-.006*k)),E3(s*(.080+.010*k),-.160+.010*k,.112-.018*k),E3(s*(.150+.008*k),-.120+.014*k,.116-.034*k)],8),lambda t,q:.0021*(1.05-t),m=4)[:2],BL) for k in range(3)],'bigoR','pelo')
    gordo([E3(s*.022,-.106,.220+.006*(s<0)),E3(s*.052,-.100,.234+.010*(s<0)),E3(s*.086,-.066,.222+.006*(s<0))],.015,.010,col=G4,pt=NE,n=8,punta=.2,ref=E3(0,0,.15))
# ---- gorro-cucurucho de palomitas a rayas que rebosa
hc=E3(0,.014,.252);Rh=giro(-9,8);T8=lambda v:hc+np.asarray(v,float)@Rh.T;n_=48;a=np.linspace(0,2*PI_,n_,endpoint=False);VV=[];cc=[]
for z,r in((-.006,.070),(.030,.078),(.070,.087),(.108,.096)): VV.append(np.stack([np.sin(a)*r,-np.cos(a)*r*1.02,np.full(n_,z)+(.008*np.abs(np.sin(a*6)) if z>.1 else 0)],1)*H_);cc.append(np.where(((np.arange(n_)//4)%2==0)[:,None],hx(RO),hx(BL)))
VV=np.concatenate(VV);F_=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(3) for j in range(n_)];AC=[(T8(VV),F_,np.concatenate(cc)),(*tubo(T8([[np.sin(t)*.074*H_,-np.cos(t)*.0755*H_,.002] for t in np.linspace(0,2*PI_,37)]),.0125,up=Rh[:,2],m=9,cap=False)[:2],AM)];v,f=placa(np.zeros(3),estrella(.024*H_,.46),.005);p=T8([0,-.088*H_,.050*H_]);AC.append((v@(Rh@giro(12)).T+p,f,AM));cab(AC,'cucurucho','tela')
def palom(p,r,s): 
    q=np.random.default_rng(s);e_=[(*elip(p+q.normal(size=3)*r*.42,(r*q.uniform(.48,.66),)*3,6,8),[PO,BL,PO,P2][i%4]) for i in range(5)];e_.append((*elip(p-[0,0,r*.35],(r*.36,)*3,5,7),P3));return e_
AC=[]
for i in range(26): rr=.082*np.sqrt((i+.5)/26);q=i*2.39996;AC+=palom(T8([np.sin(q)*rr*H_,-np.cos(q)*rr*H_,(.116+.052*(1-(rr/.082)**2)+.006*np.sin(i*3))*H_]),.0190*H_,i)
cab(AC,'palomitas','plas')
for i,(x,y,z) in enumerate(((.10,-.06,.42),(-.12,.0,.46),(.02,.05,.52))): p=E3(x,y,z);k=f'plR{i}';cadena(k,'head',np.array([p,p+[0,0,.02],p+[0,0,.05]])+O,r=.01,g=-.6,k=5,kf=.4,d=.86,c=0);v,f,c=une(palom(p,.0165,90+i));mete('palSuelta',v+O,f,c,'plas',None,wc=reparte(k,v+O))
# ---- camisa blanca con mangas abombadas y ligas, chaleco a rayas, pajarita dorada, reloj
pz_=lambda Q,c,a_:a_*np.exp(-((c['z']-.34)/.34)**2)*np.clip(-(Q[:,1]-cw0)/.1+.2,0,1)*(bw(c)<.4)
CM=top(BL,z0=-.02,manga=1.62,cuello=-.014,off=lambda Q,c:.014+pz_(Q,c,.046)+.030*np.clip(np.sin(PI_*np.clip((bz(c)-.05)/1.5,0,1)),0,1)*(bw(c)>.35),arr=1.2,dec=.42,sub=1,nom='camR',sim=dict(frames=16,sobra=.05,rig=9),puno=(B2,.0110,.026),zonas=[(lambda Q,c:np.where((Q[:,1]<cw0)&(bw(c)<.4),.0028-np.abs(Q[:,0]),-1),B2)]);aro('b',.86,.030,.0095,RO,alto=.016);aro('b',.86,.036,.0040,OR,alto=.005,mat='metal')
CV=top(RO,z0=-.02,manga=.02,cuello=-.060,pico=.14,pw_=.10,off=lambda Q,c:.028+pz_(Q,c,.048),arr=.7,dec=.38,sub=1,nom='chalR',forro=R2,puno=(OR,.0065,.011,'metal'),ribc=(OR,.0075,.013,'metal'),bajo=(OR,.0070,.012,'metal'),zonas=[(lambda Q,c:np.where(bw(c)<.5,(.25-np.abs(((np.arctan2(Q[:,0],-(Q[:,1]-cw0))/(2*PI_)*22)%1)-.5))*.05,-1),BL),(lambda Q,c:np.where(Q[:,1]<cw0,.0035-np.abs(Q[:,0]),-1),R2)]);botonera(CV,(.62,.47,.32,.17),(.016,),r=.0135,col=OR,alza=.005);[bolsillo(CV,s*.128,.05,.034,.026,R2,OR,nom='bolR') for s in(1,-1)]
QL=[np.asarray(sobre_prenda(CV,frente(z,x,.08))[0])+[0,-.012,0] for z,x in((.47,.016),(.36,.060),(.33,.095),(.40,.126))];fijo([(*tubo(spl(QL,20),lambda t,q:.0035+.0014*np.sin(t*160),m=6)[:2],OR)],{'spine03':.5,'spine02':.5},'cadeR','metal')
p=np.array([0,yn-.122,Z(1.07)]);L=[]
for s in(1,-1):
    v,f,t,a_=tubo([p,p+[s*.030,-.008,.005],p+[s*.066,-.004,.006]],lambda t,q:(.011+.027*t)*np.sqrt(1/((np.cos(q)/.4)**2+np.sin(q)**2)),up=(0,-1,0),m=12);L.append((v,f,np.where((np.sin(t*26)>.5)[:,None],hx(A2),hx(AM))));fijo([(*placa([s*.034,yn-.094,Z(1.115)],[(-.032,.018),(.030,.024),(.018*s,-.034)] if s>0 else [(-.030,.024),(.032,.018),(.018*s,-.034)],.006,giro(-26,s*14)),BL)],{'spine01':.7,'neck01':.3},'cuelloR','tela')
fijo(L+[(*elip(p+[0,-.010,0],(.015,.012,.017),8,11),RO)],'spine01','pajR','tela')
# ---- carrito al pecho: bandeja con cajas de palomitas, manzana de caramelo y algodon de azucar
yb_=elipse(.10,.0)(0)[1];c=np.array([0,yb_-.215,Z(.10)]);hP={'spine04':.6,'spine05':.4};L=[(*caja(c,(.190,.098,.012),None,.2),AM),(*caja(c+[0,-.092,.022],(.190,.007,.030),None,.2),RO),(*caja(c+[0,.092,.022],(.190,.007,.030),None,.2),RO)]+[(*caja(c+[s*.184,0,.022],(.007,.098,.030),None,.2),RO) for s in(1,-1)]+[(*tubo([c+[-.190,-.100,.052],c+[.190,-.100,.052]],.0062,m=7)[:2],OR)];v,f=placa(np.zeros(3),estrella(.020,.46),.004);L+=[(v+c+[x,-.101,.020],f,AM) for x in(-.110,0,.110)]
for x,y,s_ in((-.120,-.030,1),(-.040,.010,2),(.050,-.036,3)):
    b=c+[x,y,.012];v,f=caja(b+[0,0,.050],(.034,.034,.050),None,.08);k_=1+.22*(v[:,2]-b[2])/.1;v[:,0]=(v[:,0]-b[0])*k_+b[0];v[:,1]=(v[:,1]-b[1])*k_+b[1];L.append((v,f,RO));L+=[(*caja(b+[dx,-.0375,.050],(.0050,.0018,.046),giro(7),.05),BL) for dx in(-.020,0,.020)]
    for i in range(7): q=i*2.4;L+=palom(b+[np.sin(q)*.022*(i>0),-np.cos(q)*.022*(i>0),.108+.012*(i==0)],.0170,s_*10+i)
b=c+[.120,.010,.012];L+=[(*tubo([b,b+[.004,0,.105]],.0045,m=6)[:2],P2),(*elip(b+[.004,0,.120],(.031,.031,.029),10,14),RO),(*elip(b+[-.006,-.024,.132],(.008,.005,.007),6,8),'#ffd8d0')];fijo(L,hP,'bandejaR','plas')
for s in(1,-1): fijo([(*tubo(spl([[s*.100,yn+.06,Z(1.12)],[s*.118,yn-.060,Z(1.10)],[s*.150,yb_-.090,Z(.66)],[s*.178,yb_-.160,Z(.26)],c+[s*.184,.040,.052]],20),lambda t,q:np.sqrt(1/((np.cos(q)/.006)**2+(np.sin(q)/.0150)**2)),up=(s*.4,-1,.2),m=8)[:2],CU)],{'spine02':.5,'spine01':.3,'spine03':.2},'tiraR','plas')
# ---- pantalon bombacho con tirantes de parche, zapatones amarillos, cola anillada enorme
pant(N2,z1=.06,t1=1.44,off=.026,ancho=(.8,.6,.030),sim=dict(frames=14,sobra=.06,rig=9),arr=1.2,dec=.42,sub=1,nom='panR',bajo=(AM,.0085,.016),zonas=[(lambda Q,c:.0018-np.abs((((Q[:,0]+Q[:,1])/.040)%1)-.5)*.040,G2)]);funda2('p',1.40,1.98,.008,BL,nom='medR',dec=.6,sub=1,zonas=[(lambda Q,c:.020-np.abs((pz(c)*7)%1-.5)*.09,RO)])
calza(AM,K2,punta=A2,talon=A2,vira=CU,cordon=RO,cana=.045,alto=.026,ancho=1.26,puntera=.25,ojal=OR,mat='brillo')
an=lambda t:NE if ((t*7)%1<.45 or t>.92) else (G3 if (t*7)%1<.75 else GR)
colaT([[0,.0,-.04],[.02,.150,-.10],[.10,.310,-.04],[.18,.390,.12],[.20,.380,.28]],.100,an,n='colaR',nm=150,l=.105,w=.030,g=.6,k=11,seg=5)
funda2('b',1.64,9,.0030,NE,nom='pielR',suav=1,sub=0,dec=.7,mat='pelo');X['unas']=NE;garras(N2,.014)
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=GR)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'regaliz')
