cuerpo('anku',g='m',mus=.90,peso=.12,pier=.65,hom=.55,cint=.55,H=.300,piel='#2e2636',piel2='#18121e',mano=.75)
NE,N2,N3,N4,OR,ON,O3,O4,AZ,A2,A3,TU,T2,RO,R2,BL,B2,RS='#2e2636','#18121e','#4a3e58','#6e5e80','#f4be40','#a8741a','#ffe99a','#d8982a','#2c4cc0','#1c2e80','#6a90f0','#34c4b4','#1c7c80','#d83c34','#8c2024','#f8f2e4','#d2c8b4','#c8788a'
yn=bon('neck01')[1]
def colK(u,C):
    C=np.tile(hx(NE),(len(u),1));x=np.abs(u[:,0]);q=ruido3(u,20,5);C[(q>.26)]=hx(N3);C[(u[:,1]<-.10)&(u[:,2]>.112)&(x<.013)]=hx(N3);C[(u[:,2]<.108)]=hx(N2)
    C[(np.abs(u[:,2]-(.180-.10*np.clip(x-.075,0,1)))<.0060)&(x>.066)&(x<.112)&(u[:,1]<.0)]=hx(OR);C[(np.abs(x-(.046+.12*(.158-u[:,2])))<.0046)&(u[:,2]<.158)&(u[:,2]>.118)&(u[:,1]<-.05)]=hx(OR);return C
E3,E0,V,Tq,N,C,pj,K_=testaM(craneo=(.092,.108,.086),cz=.172,ho=(.128,.040,.034,.0205,.0175),hz=.128,ha=.026,mej=.026,arco=.013,ojo=(.050,-.082,.182,.0245),col=colK,c1=NE,c2=N2,cm=NE,nar=(.0155,.0115,'#0c0810'),boca='#0c0810',colm=.020,n=6400,cuello_=.066)
H_=K_['H']
for s in(1,-1):
    ojo3(E3(s*.0500,-.0830,.1820),.0305*H_,(s*.32,-1,-.02),'#fff4c0','#f8b41e','#fff08a',tam=.74,parp=OR,parp2=OR,ceja=-16,lad=s,sube=.18,baja=.58)
    cab([(*tubo([pj(E3(s*.022,-.115,.190),.003),pj(E3(s*.050,-.11,.211),.003),pj(E3(s*.082,-.08,.206),.003),pj(E3(s*.108,-.03,.194),.003)],lambda t,q:.0056*(1.05-.6*t),m=6)[:2],OR)],'kohl','metal')
    b=E3(s*.052,.016,.244);d=nor([s*.24,.08,1.]);n_o='orK'+('d' if s>0 else 'i');orejaT(n_o,b,d,[s*.26,-1,.05],.225*H_,.052*H_,NE,RS,pf=lambda t:np.sin(PI_*np.clip(t*.66+.30,0,1))**.8,hueco=.55,borde=N3,pt=N2,cad=dict(g=.5,k=15),tp=.85,n=15);K=[]
    for t_,g_,k_ in((.42,.0085,OR),(.50,.0060,TU),(.58,.0085,OR)):
        w_=.052*H_*np.sin(PI_*np.clip(t_*.66+.30,0,1))**.8;c=b+d*.225*H_*t_;fr=nor(np.array([s*.26,-1,.05])-d*(np.array([s*.26,-1,.05])@d));x=np.cross(d,fr);K.append((*tubo([c+x*np.cos(q)*(w_+.005)+fr*(np.sin(q)*(w_*.32+.010)-w_*.24) for q in np.linspace(0,2*PI_,29)],g_,up=tuple(d),m=7,cap=False)[:2],k_))
    v,f,c=une(K);mete('aroK',v+O,f,c,'metal',None,wc=reparte(n_o+'_',v+O))
    for j in range(3): bb=E3(s*(.044+.010*j),-.004,.252);gordo([bb,bb+[s*.008,-.018,.034],bb+[s*(.012+.003*j),-.020,.080-.006*j]],.013,.006,col=N4 if j%2 else N3,pt=B2,n=7,punta=.1,ref=bb+[0,.1,0])
# ---- nemes a rayas: casquete, vuelo lateral, dos caidas delanteras con huesos y coleta trasera; diadema con cobra y disco
ny,nz=34,60;Tn=np.linspace(0,1,ny);V_=[];cc=[]
for i,t in enumerate(Tn):
    z=.276-.215*t;r=np.interp(t,[0,.12,.3,.5,.75,1],[.020,.074,.104,.120,.148,.158]);am=np.interp(t,[0,.26,.36,.5,1],[0,0,52,66,74])
    for j in range(nz):
        a=np.radians(am+(360-2*am)*j/(nz-1));k=1+.10*np.abs(np.sin(a))*suave((t-.4)/.5);V_.append(E3(np.sin(a)*r*k,.020-np.cos(a)*r*1.02+.020*t*(np.cos(a)<0),z-.020*(np.cos(a)<0)*t));cc.append(hx(OR) if (int((t*19)+.0*j)%2==0) else hx(AZ))
V_=np.array(V_);cc=np.array(cc);F_=[(i*nz+j,i*nz+j+1,(i+1)*nz+j+1,(i+1)*nz+j) for i in range(ny-1) for j in range(nz-1)];n0=normales(V_,F_);ce=E3(0,.02,.15);F_=F_ if ((V_-ce)*n0).sum(1).mean()>0 else [q[::-1] for q in F_];n0=normales(V_,F_);n0[:nz]=[0,0,1]
wk=[]
cab([(np.concatenate([V_+n0*.007,V_+n0*.001]),F_+[tuple(k+len(V_) for k in q[::-1]) for q in F_],np.concatenate([cc,np.tile(hx(A2),(len(V_),1))]))],'nemes','tela')
bd=[V_[i*nz]+n0[i*nz]*.004 for i in range(9,ny)][::-1]+[E3(np.sin(a)*.106,.020-np.cos(a)*.112,.216) for a in np.linspace(-.80,.80,15)][::1]+[V_[i*nz+nz-1]+n0[i*nz+nz-1]*.004 for i in range(9,ny)]
bd=np.array(bd);k0=bd[:ny-9];k1=bd[-(ny-9):];bd=np.concatenate([k0,bd[ny-9:-(ny-9)] if k0[0,0]*bd[ny-9,0]>0 and k0[-1,0]*bd[ny-9,0]>0 else bd[ny-9:-(ny-9)][::-1],k1]);cab([(*tubo(bd,lambda t,q:np.sqrt(1/((np.cos(q)/.0075)**2+(np.sin(q)/.0110)**2)),up=lambda q:(q-ce),m=8)[:2],OR)],'ribN','metal')
rn=lambda t,a,v:np.where((t>.94)[:,None],hx(OR),np.where((np.floor(t*13)%2==0)[:,None],hx(OR),hx(AZ)))
for s in(1,-1): b=E3(s*.118,-.034,.074);L=[b+[s*.006,.004,.035],b+[s*.006,-.030,-.040],b+[s*.000,-.046,-.130],b+[-s*.008,-.050,-.225]];cinta(f'nm{s}','head',np.array(L)+O,lambda t:.060-.006*t,rn,th=.16,seg=3,g=6,k=9,kf=.7,d=.87,c=1|2|32,up=(0,-1,0),nn=27)
b=E3(0,.186,.066);cinta('nmt','head',np.array([b+[0,-.01,.02],b+[0,.006,-.08],b+[0,.010,-.18]])+O,lambda t:.040-.020*t,rn,th=.5,seg=2,g=6,k=9,c=1|2|32,up=(0,1,0),nn=19)
p=E3(0,-.100,.226);AC=[(*tubo(spl([p+[0,.006,-.010],p+[0,-.016,.004],p+[0,-.022,.026],p+[0,-.012,.050],p+[0,-.024,.066]],16),lambda t,q:np.interp(t,[0,.3,.55,.75,1],[.0060,.0075,.0155,.0110,.0055])*np.sqrt(1/((np.cos(q)/.6)**2+np.sin(q)**2)),up=(0,-1,0),m=9)[:2],OR),(*elip(p+[0,-.026,.030],(.008,.005,.012),7,10),TU),(*elip(p+[.004,-.032,.068],(.0024,)*3,4,6),RO),(*elip(p+[-.004,-.032,.068],(.0024,)*3,4,6),RO)];AC+=[(*tubo([p+[np.sin(a)*.0,.0,0],p+[0,0,.001]],.001,m=3)[:2],OR)][:0];cab(AC,'cobra','metal')
# ---- torso desnudo, collar usej de seis vueltas, tirantes, escarabeo alado
torsoM(NE,'#120c16',k=1.25,z0=.05,ab=1)
TC=X.get('x_',None);trB=cKDTree(P);RG=[(.088,.018,AZ),(.106,.018,OR),(.124,.018,TU),(.142,.018,RO),(.160,.018,OR),(.178,.020,A2),(.194,.014,OR)]
def usej(r,a): 
    o=np.array([np.sin(a),-np.cos(a),0]);q=np.array([0,yn+.006,Z(1.155)])+o*np.array([r*1.10,r*.98,0])+[0,0,-.020-(r-.085)*(.95*(.5+.5*np.cos(a))**1.2+.30+.28*(np.cos(a)<0))+.06*(r-.085)*abs(np.sin(a))*4];return q
sf=P[trB.query(np.array([usej(r,a) for r,_,_ in RG for a in np.linspace(0,2*PI_,40,endpoint=False)]))[1]] if 0 else None
A_=np.linspace(0,2*PI_,73);L=[]
for i,(r,w,k_) in enumerate(RG[:-1]):
    r2=RG[i+1][0];V_=np.array([usej(q,a)+[0,0,.010]+np.array([np.sin(a),-np.cos(a),.4])*.012 for q in(r,r2) for a in A_]);F_=[(j,j+1,73+j+1,73+j) for j in range(72)];nn=normales(V_,F_);F_=F_ if nn[:,2].mean()>0 else [q[::-1] for q in F_];nn=normales(V_,F_);c=np.tile(hx(k_),(146,1))
    if i in(0,2,5): c=np.where((np.tile(np.arange(73),2)//1%4<2)[:,None],hx(k_),hx({0:A3,2:T2,5:O3}[i]))
    L.append((np.concatenate([V_,V_-nn*.007]),F_+[tuple(k+146 for k in q[::-1]) for q in F_],np.concatenate([c,c*.7])));L.append((*tubo(V_[73:]+nn[73:]*.002,.0040,up=(0,0,1),m=5,cap=False)[:2],ON if k_==OR else OR))
fijo(L,'spine01','usej','metal');G_=[]
for i in range(46): a=i/46*2*PI_;q=usej(.194,a)+[0,0,.004]+np.array([np.sin(a),-np.cos(a),.2])*.012;o=np.array([np.sin(a),-np.cos(a),-.9]);G_.append((*tubo([q,q+o*.010,q+o*.022],lambda t,qq:.0075*np.sin(PI_*np.clip(t*.72+.26,0,1))+.0005,m=7)[:2],[TU,RO,A3][i%3]))
fijo(G_,'spine01','gotasU','brillo')
p=frente(.60,0,.034);fijo([(*elip(p,(.025,.015,.031),10,15),TU),(*elip(p+[0,-.003,.028],(.016,.011,.011),8,12),T2),(*tubo([p+[0,-.0155,.017],p+[0,-.0155,-.026]],.0018,m=4)[:2],T2),(*torno(p+[0,-.002,.050],[(-.004,.013),(.004,.014),(.006,0)],16,giro(90)),RO)]+[(*tubo([p+[np.cos(t)*.027,.001,np.sin(t)*.033] for t in np.linspace(0,2*PI_,27)],.0045,up=(0,1,0),m=6,cap=False)[:2],OR)]+[pluma1(p+[s*.022,.004,.008-.007*j],[s*.96,-.02-.0*j,.34-.24*j],[0,-1,.1],.105-.010*j,.0125,[OR,AZ,TU,RO][j],pt=O3,curva=.16,m=7) for s in(1,-1) for j in range(4)],{'spine02':.7,'spine03':.3},'escarabeo','metal')
# ---- hombreras de halcon, brazales, garras de oro; faldellin plisado con delantal, cinturon, grebas; manto de plumas
hombr2(OR,O3,r=.092,n=4,dz=.013,paso=.031,mat='metal',col2=AZ,rem=RO,inc=24)
for t,k_,g_,al in((.52,OR,.0110,.020),(.62,AZ,.0085,.012),(.70,OR,.0075,.010)): aro('b',t,.010,g_,k_,alto=al,mat='metal')
funda2('b',1.24,1.84,.012,OR,nom='brazalK',suav=3,sub=1,dec=.55,mat='metal',gl=.4,alto_=(AZ,.0085,.013,'metal'),bajo=(AZ,.0085,.013,'metal'),zonas=[(lambda Q,c:.0052-np.abs(((bz(c)-1.24)/.12)%1-.5)*.030,AZ)])
garras(OR,.030);X['unas']=OR
cinto(.10,OR,off=.030,alto=.030,g=.0095,mat='metal',pat=lambda t,a,v:np.where((np.abs(((t*18)%1)-.5)<.22)[:,None],hx(TU),np.where((np.abs(((t*18+.5)%1)-.5)<.10)[:,None],hx(RO),hx(OR))));p=elipse(.10,.046)(0);fijo([(*torno(p,[(-.008,.036),(.004,.039),(.010,.031),(.011,0)],22,giro(90)),OR),(*elip(p+[0,-.012,0],(.021,.010,.021),9,14),RO)]+[(*elip(p+[np.cos(a)*.034,-.007,np.sin(a)*.034],(.0042,)*3,5,7),TU) for a in np.arange(10)*PI_/5],'spine05','hebK','metal')
sh=lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where(((t>.84)&(t<.88))[:,None],hx(OR),np.where((np.sin(np.degrees(a)*.42)>.2)[:,None],hx('#1c1626'),hx('#2e2640'))))
falda(.05,.52,.11,sh,ang=(20,340),off=.026,nc=11,seg=2,n='shen',filas=18,forro=A2,nt=34,tabla=.014,r=.05)
BA=[AZ,TU,RO,OR,AZ,BL,RO,TU,OR];falda(.05,.60,.075,lambda t,a,v:np.where((np.abs(np.degrees((a+PI_)%(2*PI_)-PI_))>17.5)[:,None],hx(OR),np.array([hx(BA[int(min(8,x*8.99))]) for x in t])),ang=(-21,21),off=.032,nc=3,seg=3,n='del',filas=28,forro=R2,r=.05);L=[]
for i in range(9): a=-19+38*i/8;p,n=enfal('del',a,Z(-.9),.0);z0_=[o for o in OB if o['n']=='del'][0]['V'][:,2].min();q=np.array([p[0],p[1],z0_]);L.append((*tubo([q+[0,0,.006],q+[0,-.002,-.012],q+[0,0,-.028]],lambda t,qq:.0085*np.sin(PI_*np.clip(t*.72+.26,0,1))+.0005,m=6)[:2],[TU,RO,OR][i%3]))
cosef('del',L,'gotasD','brillo')
for s,dx in((1,.85),(-1,.85)):
    k=f'cs{s}';q=elipse(.08,.050)(s*.55);cinta(k,'pelvis',[q,q+[s*.020,-.030,-.16],q+[s*.032,-.040,-.32],q+[s*.036,-.036,-.44]],lambda t:.017+.006*t,lambda t,a,v:np.where((t>.90)[:,None],hx(RO),np.where((np.floor(t*12)%2==0)[:,None],hx(AZ),hx(OR))),th=.2,seg=3,g=6,k=8,c=64,up=(0,-1,0),nn=21)
pant('#1c1626',z1=.04,t1=.40,off=.006,sim=None,arr=0,dec=.7,sub=0,nom='short')
funda2('p',1.10,1.80,lambda Q,c:.013+.010*np.exp(-(((np.degrees(np.arctan2(np.abs(Q[:,0])-.13,-(Q[:,1]-cw0+.01))))/26)**2)),OR,nom='grebaK',suav=4,sub=1,dec=.5,mat='metal',gl=.4,alto_=(AZ,.0095,.015,'metal'),bajo=(AZ,.0090,.014,'metal'),zonas=[(lambda Q,c:np.minimum(.0060-np.abs(((pz(c)-1.10)/.16)%1-.5)*.066,.1),AZ)])
for s in 'LR':
    k=bon('lowerleg01.'+s)+[0,-.070,.008];fijo([(*elip(k,(.044,.024,.052),10,16),OR),(*elip(k+[0,-.016,.004],(.022,.014,.026),9,13),TU)]+[pluma1(k+[0,-.004,.030],[sg*np.sin(a),-.12,np.cos(a)],[0,-1,0],.062,.013,OR if i%2==0 else AZ,pt=O3,curva=-.12,m=6) for sg in(1,-1) for i,a in enumerate((.35,.8,1.25))],{'lowerleg01.'+s:.7,'upperleg01.'+s:.3},'rodK','metal')
huellaP(NE,N2,OR,anc=1.12,largo=1.10,garra=.018);aro('p',1.90,.012,.0095,OR,alto=.015,mat='metal')
for s in(1,-1): alaP(f'ala{"d" if s>0 else "i"}',s,espalda(.84,s*.060,.020),ab=.36,al=.13,l=1.02,cs=((N2,OR),(A2,ON),(AZ,OR),(OR,O3)),hu=OR,nf=(10,9,9,8),k=12,g=.9,atras=.11,oro=TU)
# ---- cayado de guardian y mayal cruzados a la espalda, cola
e=espalda(.60,0,.130);d=nor([.50,0,1]);L=[(*tubo([e-d*.52,e+d*.50],.0135,up=(0,1,0),m=9)[:2],OR)]+[(*tubo([e+d*(x-.022),e+d*(x+.022)],.0150,up=(0,1,0),m=9)[:2],AZ) for x in np.arange(-.44,.50,.11)];h0=e+d*.50;x=np.array([d[2],0,-d[0]]);ho_=[h0+d*(np.sin(a)*.075+.0)+x*(.075-np.cos(a)*.075) for a in np.linspace(0,3.5,18)];v,f,t,a=tubo(ho_,.0140,up=(0,1,0),m=9);L.append((v,f,np.where((np.floor(t*7)%2==0)[:,None],hx(OR),hx(AZ))));L.append((*elip(ho_[-1],.018,8,12),OR));L.append((*tubo([e-d*.52,e-d*.56],lambda t,q:.018*(1-t)+.004,m=9)[:2],ON));fijo(L,{'spine01':.6,'spine02':.4},'cayado','metal')
colaT([[0,0,0],[.03,.12,-.10],[.08,.22,-.22],[.10,.30,-.36],[.08,.38,-.48]],.042,lambda t:N2 if t>.75 else (N3 if (t*31)%1>.6 else NE),nm=70,l=.085,w=.020,g=3,k=8,seg=4)
termina();caraw(sinojos=1,sinceja=1,sinboca=1,sinnariz=1,piel=NE,rubor=0)
