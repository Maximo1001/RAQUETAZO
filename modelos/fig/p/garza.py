cuerpo('garza',g='f',mus=.36,peso=.06,pier=1,hom=-.10,cint=.55,H=.290,piel='#fbf8fc',piel2='#b8b2cc',baj=.050,cuello=.9,mano=.5)
NE,N2,N3,RO,R2,R3,OR,ON,O3,BL,B2,B3,AZ,A2,A3,NA,RS='#211c34','#38315a','#5c5488','#dc2e40','#961a2e','#ff7a72','#f2bc42','#a8741e','#ffeaa0','#fdfaff','#d9d4e8','#aaa2c4','#2b3a78','#1a2450','#5a78c0','#f0963a','#ffb8c0'
H_=HC/.30;E0=lambda *a:np.array(a,float)*H_;E3=lambda x,y,z:E0(x*.94,y-.012,z+.080);X['sup']=lambda a,u,f=True:np.stack(np.broadcast_arrays(.30*np.sin(a),-.30*np.cos(a),u),-1);yn=bon('neck01')[1]
# ---- cabeza de garza esculpida: craneo fino, mejilla, ceño suave, pico larguisimo de dos piezas que se abre
e=Esc(.0050);e.elip(E3(0,.024,.178),E0(.082,.108,.082),BL,k=.03).elip(E3(0,-.062,.150),E0(.050,.062,.050),BL,k=.035)
for s in(1,-1): e.cap([E3(s*.016,-.112,.184),E3(s*.048,-.086,.212),E3(s*.082,-.020,.212)],[.008*H_,.014*H_,.007*H_],BL,k=.014).elip(E3(s*.058,-.052,.122),E0(.026,.042,.028),BL,k=.024);e.elip(E3(s*.060,-.092,.176),E0(.025,.026,.026),BL,k=.010).resta()
e.cap([E0(0,.050,-.075),E0(0,.058,.0),E0(0,.052,.075),E0(0,.036,.150),E0(0,.004,.225)],[.066*H_,.050*H_,.043*H_,.043*H_,.052*H_],BL,k=.035,n=22)
V,Tq=e.malla(4200);N=norm_(V,Tq);C=e.colores(V,.010);u_=V/H_-[0,-.012,.080]
fr=(u_[:,2]>.150-.10*np.clip(u_[:,1]+.08,-.05,.3))&(u_[:,2]<.196+.06*np.clip(u_[:,1]+.10,0,.3))&(np.abs(u_[:,0])>.030);C=np.where(fr[:,None],hx(NE),C);C=np.where(((u_[:,2]>.222)&(u_[:,1]<.09))[:,None],hx(RO),C);en_cabeza(V,Tq,C,'craneoG','pelo')
pk=Esc(.0046);pk.cap([E3(0,-.085,.152),E3(0,-.150,.156),E3(0,-.240,.146),E3(0,-.330,.128),E3(0,-.392,.106)],[.034*H_,.026*H_,.018*H_,.0105*H_,.0030*H_],OR,k=.02,n=18,plano=((1,0,0),.80));pk.cap([E3(0,-.100,.182),E3(0,-.170,.180),E3(0,-.280,.158)],[.008*H_,.007*H_,.005*H_],O3,k=.014)
for s in(1,-1): pk.elip(E3(s*.020,-.128,.166),E0(.008,.020,.0045),ON,k=.005).resta()
Vp,Tp=pk.malla(1700);Cp=pk.colores(Vp,.008);Cp=mix(Cp,hx(NA)[None],.8*suave((Vp[:,1]+.150*H_)/(.05*H_)));Cp=mix(Cp,hx(NE)[None],1.*(-Vp[:,1]>.330*H_));en_cabeza(Vp,Tp,Cp,'picoA','brillo')
pb=Esc(.0046);pb.cap([E3(0,-.075,.120),E3(0,-.150,.125),E3(0,-.240,.123),E3(0,-.330,.113),E3(0,-.374,.103)],[.027*H_,.020*H_,.0125*H_,.0070*H_,.0025*H_],ON,k=.015,n=16,plano=((0,0,1),.62));Vb,Tb=pb.malla(900);Cb=mix(pb.colores(Vb,.01),hx(NE)[None],1.*(-Vb[:,1]>.322*H_));en_cabeza(Vb,Tb,Cb,'picoB','brillo','man');gestos(man=E3(0,-.035,.122),par=E3(0,-.088,.176))
for s in(1,-1):
    ojo3(E3(s*.0585,-.084,.176),.0315*H_,(s*.60,-1,.02),'#fffaf0','#e89a1c','#ffdc6a',tam=.72,parp=R3,parp2=BL,ceja=-10,lad=s,sube=.38,baja=.62)
    cab([(*tubo([E3(s*(.066+.007*i),-.106+.014*i,.200-.001*i),E3(s*(.080+.012*i),-.120+.016*i,.212+.001*i),E3(s*(.090+.014*i),-.122+.018*i,.226)],lambda t,q:.0040*(1.02-t),m=5)[:2],NE) for i in range(4)],'pestanas','pelo')
    gordo([E3(s*.020,-.108,.206),E3(s*.050,-.098,.226),E3(s*.080,-.060,.232),E3(s*.104,-.010,.226)],.014,.008,col=NE,pt=N2,n=9,punta=.2,ref=E3(0,0,.15))
# plumon blanco de mejillas, nuca y cuello en escamas
Vc,Tc,Nc,wc_=cuerpo_t(1);cc_=coord(Vc,wc_);escamas(Vc,Nc,wc_,lambda q:((cc_['bLw']+cc_['bRw']<.3)&(Vc[:,2]>Z(1.02))&(Vc[:,2]<Z(1.17))).astype(float),lambda q:.030,lambda q:np.where((ruido3(q,22)>.25)[:,None],hx(B2),hx(BL)),lambda q:np.tile([0,0,-1.],(len(q),1)),n=60,nom='plumK',alza=.16,mat='pelo',forma=(.85,2.2))
P_=[]
for i in range(26):
    a_=i/26*2*PI_+.1;o=np.array([np.sin(a_),-np.cos(a_),0]);z=.036-.012*(i%3);r_=.058+.006*(i%2);P_.append(pluma1(E0(o[0]*(r_+.012),.052+o[1]*(r_+.012)*1.05,z-.075),o*.22+[0,.04,-1],o,.060+.012*np.sin(i*2.1),.017,[BL,B2,'#f2eefa'][i%3],pt=B3 if i%4==0 else BL,curva=-.10,tp=.7))
for s in(1,-1):
    for i in range(4): P_.append(pluma1(E3(s*(.070-.004*i),-.030+.026*i,.118-.004*i),[s*.30,.75,-.75],[s,-.2,.2],.046,.014,[BL,B2][i%2],pt=B2,curva=.10,tp=.7))
v,f,c=cierra2(P_);cab([(v,f,c)],'plumonG','pelo')
# corona roja y dos pares de plumas nupciales larguisimas que flotan desde la nuca
for i,(a,y,l__) in enumerate(((0,-.055,.085),(-.022,-.040,.080),(.022,-.040,.080),(-.042,-.018,.070),(.042,-.018,.070),(0,-.010,.100),(-.026,.016,.090),(.026,.016,.090),(0,.045,.095))): b=E3(a,y,.254-.9*abs(a)*abs(a)*8-.10*abs(y));gordo([b-[0,.006,.006],b+[a*.2,l__*.40,.012],b+[a*.4,l__*.78,.012],b+[a*.6,l__*1.10,.002]],.021,.010,col=RO if i%2==0 else '#c42436',pt=NE,n=10,g0=.74,punta=.10,ref=b-[0,.02,.1])
for s in(1,-1):
    for j,(x,z,l__,w_) in enumerate(((.050,.205,.46,.0150),(.066,.180,.38,.0125),(.030,.222,.34,.0110))):
        b=E3(s*x,.085,z);L=np.array([b,b+[s*.030,.080,.040+.012*j],b+[s*.062,.150,-.010],b+[s*.080,.185,-l__*.50],b+[s*.072,.180,-l__]]);k=f'np{s}{j}';cadena(k,'head',spl(L,5)+O,r=.02,g=4,k=7,kf=.6,d=.89,c=1|2|32);LL=spl(L,18);v,f,t,a=tubo(LL,lambda t,q,w_=w_:(w_*np.sin(PI_*np.clip(t*.82+.12,0,1))**.6+.0008)*np.sqrt(1/((np.cos(q)/.34)**2+np.sin(q)**2)),up=(s,.3,0),m=8);mete('nupcial',v+O,f,np.where((t>.80)[:,None],hx(RO if j==0 else N3),np.where((np.abs(np.sin(a))<.25)[:,None],hx(N3),hx(NE))),'pelo',None,wc=reparte(k,v+O))
# horquilla lacada con flor y colgantes, y pendientes
p=E3(.070,.030,.236);R=giro(-6,34);v,f=placa(np.zeros(3),[(np.sin(a)*(.026 if i%2 else .015),np.cos(a)*(.026 if i%2 else .015)) for i,a in enumerate(np.arange(10)*PI_/5)],.006);AC=[(*tubo([p+[-.10,.030,.030],p+[.070,-.010,-.020]],.0046,m=7)[:2],NE),(*elip(p+[-.103,.031,.031],.0105,7,10),RO)]+[(*elip(p+[.012,-.006,.008]+giro(0,0,60)@np.array([np.cos(q)*.017,-.004,np.sin(q)*.017]),(.0125,.0060,.0125),7,10,giro(0,0,60)),RS if i%2 else BL) for i,q in enumerate(np.arange(5)*2*PI_/5)]+[(*elip(p+[.012,-.006,.008]+giro(0,0,60)@np.array([0,-.009,0]),.0075,6,9),OR)];cab(AC,'horquilla','brillo')
q0=p+[.050,-.008,-.016]
for i in range(3): k=f'hq{i}';b=q0+[.008*(i-1),0,.003*(1-i)];l__=.075+.018*(i%2);cadena(k,'head',np.array([b,b-[0,0,l__*.5],b-[0,0,l__]])+O,r=.008,g=6,k=7,kf=.6,d=.88,c=0);v,f,c=une([(*tubo([b,b-[0,0,l__]],.0015,m=4)[:2],OR)]+[(*elip(b-[0,0,l__*t_],(.0062,.0045,.0068),6,8),[RO,RS,OR][(i+j)%3]) for j,t_ in enumerate((.35,.6,.82,1.))]);mete('colgantes',v+O,f,c,'brillo',None,wc=reparte(k,v+O))
cc0=E0(0,.055,.022);cab([(*tubo([cc0+E0(np.sin(t)*.0475,-np.cos(t)*.0490,-.004*np.cos(t)) for t in np.linspace(0,2*PI_,37)],lambda t,q:np.sqrt(1/((np.cos(q)/.0050)**2+(np.sin(q)/.0125)**2)),up=lambda q:q-cc0,m=8,cap=False)[:2],RO)],'gargantilla','tela');cab([(*tubo([cc0+E0(np.sin(t)*.0500,-np.cos(t)*.0515,-.004*np.cos(t)+dz) for t in np.linspace(0,2*PI_,37)],.0026,up=(0,0,1),m=5,cap=False)[:2],OR) for dz in(.012,-.012)]+[(*elip(cc0+E0(0,-.056,-.018),(.0125,.0115,.0130),8,12),OR),(*caja(cc0+E0(0,-.066,-.024),(.0075,.0012,.0014),None,.2),NE)],'cascabelG','metal')
# ---- quimono: cuerpo cruzado marino con luna y juncos, triple cuello, mangas colgantes con motivo de vuelo
KM=top(AZ,z0=.04,manga=1.10,cuello=-.052,off=lambda Q,c:.013+.022*np.clip(bz(c)/1.1,0,1)*(bw(c)>.35),pico=.09,pw_=.075,arr=1.,dec=.45,sub=1,nom='quimono',forro=RO,sim=dict(frames=14,sobra=.04,rig=12),zonas=[(lambda Q,c:np.where(Q[:,1]>cw0+.03,.082-np.hypot(Q[:,0],Q[:,2]-Z(.66)),-1),RO)])
for j,(k_,dx,al) in enumerate(((RO,.0,.012),(BL,.013,.008),(OR,.024,.004))):
    for s in(1,-1): L=[[s*(.070+dx),yn+.036,Z(1.13)],[s*(.078+dx),yn-.030,Z(1.07)],frente(.82,s*(.050+dx),.04),frente(.60,s*(.004+dx),.04)]+([frente(.42,s*(-.040+dx),.04)] if s<0 else []);costura(KM,L,.0075,k_,alto=.0125 if j<2 else .006,alza=al,nom='cuelloK',n=24)
gr_=lambda t,u,v:np.where((t>.93)[:,None],hx(RO),np.where((t>.84)[:,None],hx(BL),np.where((t>.80)[:,None],hx(OR),np.where((((np.hypot((u-.62)*1.5,(t-.45)*1.5)<.24)&(np.hypot((u-.56)*1.5,(t-.40)*1.5)>.20)))[:,None],hx(AZ),np.where((t<.30)[:,None],hx(AZ),hx(A2))))))
mangaG(gr_,t0=.78,t1=1.66,r0=.056,r1=.066,cae=.40,forro=RO,canto=RO,n='mk',ond=.006)
# ---- gola de plumon y capa de alas plegadas: blancas, grises y negras en las guias
P_=[];cy=yn+.010
for f_,(r0_,z_,l__,w_,n_f,b_) in enumerate(((.150,.945,.135,.026,24,-.95),(.132,1.000,.125,.025,23,-.70),(.112,1.055,.110,.023,21,-.42),(.094,1.100,.090,.020,19,-.12))):
    for i in range(n_f):
        a0_=1.10 if f_>0 else 1.25;a_=a0_+(2*PI_-2*a0_)*(i+.5*(f_%2))/(n_f-1);o=np.array([np.sin(a_),-np.cos(a_)*.80,0]);b=np.array([o[0]*(r0_+.040*abs(o[0])),cy+o[1]*r0_*.98,Z(z_)+.026*abs(o[0])]);P_.append(pluma1(b,o*.9+[0,0,b_+.14*np.sin(i*2.3)+.16*abs(o[0])],[o[0]*.5,o[1]*.5,1.],l__*(1+.12*np.sin(i*1.7)+.20*abs(o[0])),w_*1.1,[BL,'#f2eefa',B2][(i+f_)%3],pt=[B2,B3,BL][(i*3+f_)%3] if f_ else NE,curva=.16,tp=.68))
v,f,c=cierra2(P_);fijo([(v,f,c)],'spine01','gola','pelo')
CS=((NE,'#0f0c1c'),(B3,NE),(B2,B3),(BL,B2))
for s in(1,-1): alaP(f'ala{"d" if s>0 else "i"}',s,espalda(.80,s*.050,.018),ab=.27,al=.10,l=.92,cs=CS,hu=BL,nf=(10,9,9,8),k=12,g=.9,atras=.09)
# ---- obi rojo con lazo de tambor, cordon dorado y joya; falda abierta de tres paños; pantalon interior
cinto(.26,RO,off=.026,alto=.058,g=.0110,mat='tela',pat=lambda t,a,v:np.where((np.abs(((t*24)%2)-1)+np.abs(np.sin(a))*.9<.72)[:,None],hx(R3),hx(RO)));cinto(.26,OR,off=.0385,alto=.0095,g=.0060,mat='metal');cinto(.355,BL,off=.026,alto=.0095,g=.0085,mat='tela')
p=elipse(.26,.050)(0);fijo([(*torno(p,[(-.006,.026),(.004,.028),(.010,.021),(.012,0)],18,Rf_:=giro(90)),OR),(*elip(p+[0,-.012,0],(.0165,.009,.0165),8,12),AZ)]+[(*elip(p+[np.cos(q)*.026,-.006,np.sin(q)*.026],.0050,5,7),O3) for q in np.arange(8)*PI_/4],'spine04','joyaG','brillo')
b=espalda(.30,0,.060);L=[(*caja(b+[0,.030,.0],(.070,.034,.058),giro(-6),.35),RO),(*caja(b+[0,.066,.0],(.074,.004,.016),giro(-6),.3),BL),(*caja(b+[0,.030,.062],(.060,.036,.012),giro(-6),.4),R2)]+[(*tubo([b+[s*.030,.014,.050],b+[s*.100,.022,.110],b+[s*.150,.030,.070],b+[s*.096,.026,.010],b+[s*.030,.020,.010]],lambda t,q:(.030*np.sin(PI_*np.clip(t*.84+.08,0,1))**.7+.006)*np.sqrt(1/((np.cos(q)/.34)**2+np.sin(q)**2)),up=(0,1,0),m=9)[:2],RO) for s in(1,-1)];fijo(L,'spine04','lazoObi','tela')
for s,l__ in((1,.46),(-1,.38)): cinta(f'ob{s}','spine05',[b+[s*.030,.040,-.04],b+[s*.050,.060,-l__*.4],b+[s*.066,.070,-l__*.75],b+[s*.070,.064,-l__]],lambda t:.026+.012*t,lambda t,a,v:np.where((t>.90)[:,None],hx(OR),np.where(((t>.78)&(t<.85))[:,None],hx(BL),hx(RO))),th=.14,seg=3,g=6,k=7,c=64,up=(0,1,0),nn=13)
# abanico plegable tras el obi
c=b+[-.012,.020,.030];n_=19;aa=np.linspace(-1.05,1.05,n_)+.42*-1;r_=np.array([.050,.120,.190,.196]);V_=np.array([[c[0]+np.sin(a)*r,c[1]+.048+.007*(i%2),c[2]+np.cos(a)*r] for r in r_ for i,a in enumerate(aa)]);F_=[(i*n_+j,i*n_+j+1,(i+1)*n_+j+1,(i+1)*n_+j) for i in range(3) for j in range(n_-1)];n0=normales(V_,F_);F_=F_ if n0[:,1].mean()>0 else [q[::-1] for q in F_];k_=np.tile(hx(BL),(len(V_),1));k_[n_:2*n_]=hx(RS);k_[2*n_:]=hx(RO);W_=V_-[0,.005,0];fijo([(np.concatenate([V_,W_]),F_+[tuple(i+len(V_) for i in q[::-1]) for q in F_],np.concatenate([k_,k_*.8]))]+[(*tubo([c+[0,.046,0],c+[np.sin(a)*.150,.050+.006,np.cos(a)*.150]],.0032,m=5)[:2],OR) for a in aa[::2]],'spine04','abanicoG','tela')
kf_=lambda t,a,v:np.where((t>.92)[:,None],hx(RO),np.where((t>.84)[:,None],hx(BL),np.where((t>.815)[:,None],hx(OR),np.where((t>.50+.05*np.sin(np.degrees(a)/11))[:,None],hx(A2),hx(AZ)))))
falda(.22,.98,.105,kf_,ang=(24,336),off=.024,nc=12,seg=4,n='kim',filas=26,forro=RO,nt=30,tabla=.012,r=.04);falda(.22,.86,.115,lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((t>.84)[:,None],hx(RO),hx(BL))),ang=(-27,27),off=.018,nc=4,seg=4,n='del',filas=22,forro=B2,r=.055)
def luna(b_,ang,z,r,k1,k2,ave=1):
    p,n=enfal(b_,ang,z,.012);n=nor(np.asarray(n));x=nor(np.cross([0,0,1],n));x=-x;y=np.cross(n,x);y=y if y[2]>0 else -y;W3=lambda Q,h:np.array([p+x*a_+y*b_2+n*h for a_,b_2 in Q]);L=[];aa=np.arange(26)*2*PI_/26
    for r_,h,k in((r,.0,k1),(r*.80,.003,k2)): V_=np.concatenate([W3([(np.sin(a)*r_*.84,np.cos(a)*r_) for a in aa],h),W3([(0,0)],h)]);F_=[(i,(i+1)%26,26) for i in range(26)];nn=normales(V_,F_);L.append((V_,F_ if (nn[26]@n)>0 else [q[::-1] for q in F_],k))
    if ave:
        for q_ in range(5):
            a0=q_*2*PI_/5;c_=(np.sin(a0)*r*.36,np.cos(a0)*r*.36);V_=np.concatenate([W3([(c_[0]*.86+np.sin(a)*r*.25,c_[1]+np.cos(a)*r*.27) for a in aa[::2]],.006),W3([c_],.007)]);F_=[(i,(i+1)%13,13) for i in range(13)];nn=normales(V_,F_);L.append((V_,F_ if (nn[13]@n)>0 else [q[::-1] for q in F_],BL))
        V_=np.concatenate([W3([(np.sin(a)*r*.14,np.cos(a)*r*.16) for a in aa[::2]],.009),W3([(0,0)],.010)]);F_=[(i,(i+1)%13,13) for i in range(13)];nn=normales(V_,F_);L.append((V_,F_ if (nn[13]@n)>0 else [q[::-1] for q in F_],OR))
    cosef(b_,L,'luna','tela')
for ang,z,r in((58,Z(-.55),.075),(112,Z(-.35),.058),(150,Z(-.75),.070),(302,Z(-.50),.078),(250,Z(-.78),.066),(205,Z(-.42),.060)): luna('kim',ang,z,r,OR,RO)
luna('del',2,Z(-.40),.062,OR,RO)
pant(N2,z1=.12,t1=1.02,off=.010,ancho=(.75,.5,.018),sim=None,arr=.8,dec=.55,sub=0,nom='calzonG',bajo=(OR,.0060,.010,'metal'))
# ---- patas de zancuda: plumon en la rodilla, tarso fino con escudos, vendas rojas, dedos largos
cP=coord(P,W);TAPA.append(('m',(np.maximum(cP['pL']*(cP['pLw']>.4),cP['pR']*(cP['pRw']>.4))>1.14)))
for s in 'LR':
    sg=1 if s=='L' else -1;fn=rama(s,'p');an=bon('foot.'+s);q=P[cuer][(wf[s][cuer]>.5)];z_=q[:,2].min();L=[];Lt=np.array([fn(1.02),fn(1.2),fn(1.5),fn(1.8),an*.5+[an[0]*.5,an[1]*.5+.004,(z_+.035)*.5],[an[0],an[1]-.004,z_+.030]]);v,f,t,a=tubo(spl(Lt,34),lambda t,q:np.interp(t,[0,.10,.22,.5,.85,1],[.046,.040,.024,.0190,.0200,.0250])*(1+.07*np.exp(-(((t*17)%1-.5)/.16)**2)*(t>.2)),up=(0,-1,0),m=10);k_=np.where((np.abs((t*17)%1-.5)<.14)[:,None],hx(ON),hx(NA));w=np.zeros((len(v),len(B)));e_=suave((v[:,2]-an[2]+.01)/.05);w[:,B.index('foot.'+s)]=1-e_;w[:,B.index('lowerleg01.'+s)]=e_;mete('tarso'+s,v,f,k_,'plas',w);PL2=[]
    for r_ in range(3):
        for i in range(11): a_=(i+.5*(r_%2))/11*2*PI_;o=np.array([np.sin(a_),-np.cos(a_),0]);b_=fn(1.02+.055*r_)+o*(.050-.005*r_);PL2.append(pluma1(b_,o*.30+[0,0,-1],o,.085+.012*np.sin(i*2.1),.021,[BL,B2,BL][(i+r_)%3],pt=[B3,BL][(i+r_)%2],curva=-.10,tp=.70))
    v,f,c=cierra2(PL2);fijo([(v,f,c)],{'lowerleg01.'+s:1},'plumonP','pelo')
    G_=[(*tubo([fn(1.50+.040*i)+[np.sin(q)*.0265,-np.cos(q)*.0265,.004*np.sin(q)] for q in np.linspace(0,2*PI_,15)],lambda t,q:np.sqrt(1/((np.cos(q)/.0045)**2+(np.sin(q)/.0090)**2)),up=lambda q:q-fn(1.5+.04*i)*1.,m=8,cap=False)[:2],RO if i%2 else R2) for i in range(5)];fijo(G_,{'lowerleg01.'+s:1},'vendaG','tela')
    for a_,l__ in((-.62,.150),(0,.185),(.62,.150),(PI_,.085)): d=np.array([np.sin(a_),-np.cos(a_),0]);b_=np.array([an[0],an[1]-.004,z_+.026]);T_=[b_+[0,0,.006],b_+d*l__*.45+[0,0,.004],b_+d*l__*.9+[0,0,-.014],b_+d*l__+[0,0,-.016]];v,f,t,a=tubo(spl(T_,14),lambda t,q:.0155*(1-.40*t)*(1+.09*np.exp(-(((t*5)%1-.5)/.2)**2)),up=(0,0,1),m=8);L.append((v,f,np.where((np.abs((t*5)%1-.5)<.16)[:,None],hx(ON),hx(NA))));L.append((*tubo([b_+d*l__*.96+[0,0,-.012],b_+d*(l__+.022)+[0,0,-.010],b_+d*(l__+.042)+[0,0,-.024]],lambda t,q:.0100*(1.02-t),up=(0,0,1),m=6)[:2],NE))
    fijo(L,{'foot.'+s:1},'dedosG','plas');TAPA.append(('pie',s))
X['suela']=0
# ---- manos con guante de seda rojo hasta el codo y uñas doradas
funda2('b',1.20,2.40,.0055,RO,nom='guanteG',suav=2,sub=1,dec=.6,bajo=(OR,.0035,.005,'metal'));X['unas']=OR;garras(OR,.018)
termina();caraw(sinojos=1,sinceja=1,sinboca=1,sinnariz=1,piel=BL,rubor=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'garza')
