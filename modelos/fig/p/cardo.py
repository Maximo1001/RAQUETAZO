cuerpo('cardo',g='m',edad=.35,mus=.95,peso=.42,pier=.15,hom=.42,cint=.15,H=.300,piel='#6c6a7c',piel2='#3c3a4c',mano=.95)
NE,N2,GR,G2,G3,BL,B2,VE,V2,V3,V4,NA,O2,O3,OR,ON,ME,M2,CU,C2,C3,RO,CR,RS='#231f30','#14111d','#6c6a7c','#4a485a','#9a98ac','#faf6ee','#cfc8c4','#56743a','#38502a','#7c9a52','#c8b478','#ff8226','#c4551a','#ffc07a','#f0bc42','#a8741e','#ccd2e0','#7c849c','#7a4a2a','#4a2c1a','#a8744a','#d43a34','#f2e6c8','#e08a94'
yn=bon('neck01')[1]
def colB(u,C):
    x=np.abs(u[:,0]);C=np.tile(hx(GR),(len(u),1));C[(u[:,1]<.055)]=hx(BL)
    ce_=np.interp(u[:,1],[-.20,-.13,-.09,.06],[.022,.036,.052,.085]);an=np.interp(u[:,1],[-.20,-.13,-.09,.06],[.010,.019,.029,.045]);zi=np.interp(u[:,1],[-.20,-.13,-.09,.0],[.112,.120,.136,.150]);ban=((np.abs(x-ce_)<an)|((u[:,2]>.205)&(x>.020)))&(u[:,2]>zi)&(u[:,1]>-.175);C[ban]=hx(NE);C[(u[:,2]<.080)&(u[:,1]>-.09)]=hx(G2);C[(u[:,1]>.060)&(u[:,2]>.10)]=hx(GR);C[(u[:,2]<.060)]=hx(G2);return C
E3,E0,V,Tq,N,C,pj,K_=testaM(craneo=(.118,.118,.098),cz=.168,ho=(.068,.050,.042,.033,.026),hz=.112,ha=.014,mej=.046,arco=.019,ojo=(.054,-.094,.180,.0235),col=colB,c1=BL,c2=BL,cm=BL,nar=(.0210,.0155,N2),boca=N2,colm=.030,n=7000,cuello_=.080,hocico2=1.05)
H_=K_['H']
for s in(1,-1):
    ojo3(E3(s*.0540,-.0945,.1800),.0290*H_,(s*.42,-1,-.02),'#fff3da','#d8642a','#ffb060',tam=.70,parp=NE,parp2=G2,ceja=-24,lad=s,sube=.20,baja=.60)
    orejaT(f'orB{"d" if s>0 else "i"}',E3(s*.092,.016,.226),[s*.85,.05,.62],[s*.15,-1,.10],.050*H_,.036*H_,NE,'#a8606c',pf=lambda t:(1-t**2.6)**.5*.98+.02,hueco=.42,borde=BL,cad=1)
    # cejas de sargento y patillas de pelo largo
    for j in range(5): b=E3(s*(.026+.013*j),-.112+.008*j*j*.35,.208+.004*j-.0016*j*j);gordo([b-[0,-.006,.004],b+[s*.012,-.012,.012],b+[s*(.026+.004*j),-.006,.022+.004*j]],.0135,.009,col=NE if j%2 else N2,pt=G2,n=7,punta=.12,ref=b+[0,.1,0])
    for j,(z,y,l_,w_) in enumerate(((.176,-.020,.060,.024),(.152,-.026,.080,.029),(.126,-.026,.098,.032),(.100,-.022,.102,.031),(.074,-.014,.085,.027),(.140,.012,.075,.028),(.108,.022,.080,.028))): b=E3(s*(.104-.10*max(0,.10-z)),y,z);gordo([b-[s*.02,0,.0],b+[s*l_*.45,.006,-l_*.10],b+[s*l_*.80,.018,-l_*.48],b+[s*l_*.86,.030,-l_*.95]],w_,.015,col=BL if j<5 else G3,pt=B2 if j%2 else G3,n=9,g0=.6,g1=.95,punta=.08,ref=b-[s*.1,0,0])
    for j in range(3): b=E3(s*(.020+.017*j),-.090+.014*j,.052);gordo([b+[0,0,.012],b+[s*.006,-.018,-.016],b+[s*.010,-.014,-.044-.006*(j%2)]],.022,.013,col=BL if j%2==0 else B2,pt=G3,n=7,punta=.1,ref=b+[0,.1,0])
    cab([(*tubo([E3(s*(.022+.005*i),K_['yf']+.006,.112+.008*i),E3(s*.072,K_['yf']-.002,.108+.016*i),E3(s*.112,K_['yf']+.030,.092+.026*i)],lambda t,q:.0023*(1.05-t),m=4)[:2],B2) for i in(-1,0,1)],'bigotesB','plas')
# cresta de cepillo blanca, cicatriz y cinta de felpa naranja con franjas
for i in range(9): t=i/8;b=E3(.010*np.sin(i*2.6),-.060+.165*t,.262+.016*np.sin(t*PI_*.85)-.050*t*t*1.2);gordo([b-[0,0,.014],b+[0,.010,.030],b+[.004*np.sin(i*3),.030+.012*t,.056-.020*t]],.026,.016,col=BL if i%2 else B2,pt=G3 if i>4 else BL,n=8,punta=.12,ref=b-[0,-.05,.2])
cab([(*tubo([pj(E3(-.030+.0*z,-.12,.205),.003),pj(E3(-.040,-.12,.170),.003),pj(E3(-.052,-.12,.140),.003)],.0032,m=5)[:2],RS)]+[(*tubo([pj(E3(-.034-.010*i,-.12,.198-.026*i),.0035),pj(E3(-.050-.010*i,-.12,.194-.026*i),.0035)],.0024,m=4)[:2],RS) for i in(0,1,2)],'cicatriz','piel')
Lc=[E3(np.sin(a)*.1035,.018-np.cos(a)*(.1065+.002*(np.cos(a)>0)),.229-.012*(1-np.cos(a))*.5) for a in np.linspace(0,2*PI_,49)]
for h,g_,k_,o in((.0,.0190,NA,.0085),(.0065,.0032,BL,.0115),(-.0065,.0032,BL,.0115)): cab([(*tubo([np.asarray(q)+[0,0,h] for q in Lc],lambda t,q,g_=g_,o=o:np.sqrt(1/((np.cos(q)/o)**2+(np.sin(q)/g_)**2)),up=lambda q:q-E3(0,.018,.22),m=8,cap=False)[:2],k_)],'felpa','tela')
# ---- camiseta tecnica ceñida con remangue, letras de galon, chaleco de carga abierto
CM=top(VE,z0=-.02,manga=.44,cuello=-.028,off=.008,arr=.9,dec=.5,sub=1,nom='camB',puno=(V2,.0110,.026),bajo=(V2,.0065,.012),ribc=(V2,.0070,.014),zonas=[(lambda Q,c:np.where((Q[:,1]<cw0)&(bw(c)<.3),np.minimum(.030-np.abs(Q[:,2]-Z(.52)-.0),.5),-1)*0-1,NA)])
gal=lambda w,h,g:[(-w,-h),(0,h*.2),(w,-h),(w,-h+g),(0,h*.2+g),(-w,-h+g)]
for j in range(3): emblema(CM,.50+.075*j,0,gal(.040,.016,.012),NA if j<2 else OR,nom='galonB',canto=N2,alza=.007)
emblema(CM,.40,0,estrella(.018,.45),OR,nom='galonB',alza=.007)
CH=prenda('arnesB',lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.36,-1,Q[:,2]-Z(.06)),c_cuello(Q,-.05)),c_abre(Q,c,lambda z:.074+.022*suave((z-.55)/.4))),lambda Q,c:.024+.005*np.exp(-((c['z']-.15)/.2)**2),CU,suav=12,dec=.5,sub=1,borde=.017,forro=C2,mat='plas',gl=.20,pliegues=arruga(.7));[filo(CH,l_,.0068,C3,alto=.011,nom='ribAr',mat='plas') for l_ in CH.lz]
for s in(1,-1):
    for z in(.34,.14): bolsillo(CH,s*.128,z,.034,.036,V2,V3,solapa=V2,boton_=OR,nom='cargB')
    for z in(.60,.24): costura(CH,[frente(z,s*.080,.05),frente(z,s*.050,.05)],.0052,N2,alto=.011,mat='plas',nom='cierreB',n=8)
    fijo([(*caja(np.asarray(sobre_prenda(CH,frente(.80,s*.112,.05))[0])+[0,-.014,0],(.020,.012,.030),giro(0,s*4),.3),N2 if s>0 else V2),(*tubo([np.asarray(sobre_prenda(CH,frente(.80,s*.112,.05))[0])+[s*.012,-.014,.028],np.asarray(sobre_prenda(CH,frente(.80,s*.112,.05))[0])+[s*.012,-.014,.085]],.0042,m=6)[:2],N2 if s>0 else V2)] if s>0 else [(*tubo([np.asarray(sobre_prenda(CH,frente(.80+.0*i,s*(.092+.018*i),.05))[0])+[0,-.012,-.026],np.asarray(sobre_prenda(CH,frente(.80,s*(.092+.018*i),.05))[0])+[0,-.012,.036]],.0068,m=8)[:2],[RO,NA,OR][i]) for i in range(3)],'spine01','radioB','plas')
# toalla al cuello con felpa a rayas; silbato, chapas y cronometro
pt_=lambda t,a,v:np.where(((np.abs(np.abs(t-.5)-.40)<.020)|(np.abs(np.abs(t-.5)-.345)<.012))[:,None],hx(NA),hx(BL))
Lt=[];
for s in(-1,1): pass
yc=yn+.004;TL=[[-.108,frente(.40,-.108,.075)[1],Z(.40)],[-.108,frente(.62,-.108,.078)[1],Z(.62)],[-.110,frente(.86,-.110,.075)[1],Z(.86)],[-.112,yc-.060,Z(1.10)],[-.096,yc+.020,Z(1.19)],[-.052,yc+.088,Z(1.19)],[0,yc+.106,Z(1.18)]];TL=TL+[[-q[0],q[1],q[2]] for q in TL[:-1][::-1]];Lk=spl(np.array(TL),64);v,f,t,a=tubo(Lk,lambda t,q:np.sqrt(1/((np.cos(q)/.0135)**2+(np.sin(q)/.040)**2))*(1+.05*np.sin(t*230)*np.cos(q*3)),up=lambda q:(q-np.array([0,yc,Z(.95)]))*[.7,1,.35]+[0,0,.03],m=12);w0=pw(v,solo={'spine01':.6,'spine02':.4});mete('toallaB',v,f,pt_(t,a,v),'tela',w0)
for s,e_ in((-1,0),(1,-1)): 
    b=Lk[e_];fijo([(*tubo([b+[x,.002*np.sin(i*2.),.004],b+[x*1.04,-.003,-.024]],.0042,m=5)[:2],BL if i%2 else B2) for i,x in enumerate(np.linspace(-.036,.036,9))],{'spine03':.5,'spine02':.5},'flecoB','tela')
b=np.array([0,yn-.090,Z(1.06)]);p=frente(.76,0,.036)+[0,-.012,0];cadena('sil','spine01',np.array([p+[0,0,.05],p,p+[0,-.004,-.055]]),r=.02,g=5,k=12,kf=.6,d=.86,c=64);L=[(*torno(p+[.004,-.006,-.030],[(-.0135,.0165),(-.011,.0195),(.011,.0195),(.0135,.0165)],18,giro(0,90)),OR),(*caja(p+[.0,-.030,-.018],(.0105,.026,.0072),None,.2),OR),(*caja(p+[.0,-.026,-.0095],(.0070,.0055,.0022),None,.1),N2),(*tubo([p+[0,.006+.0*np.cos(q)+np.cos(q)*.0075,-.004+np.sin(q)*.0075] for q in np.linspace(0,2*PI_,15)],.0024,up=(1,0,0),m=5,cap=False)[:2],ME)];v,f,k_=une(L);mete('silbato',v,f,k_,'metal',None,wc=reparte('sil',v))
fijo([(*tubo(spl([p+[0,.006,.004],frente(.90,s*.040,.030),[s*.070,yn-.055,Z(1.10)],[s*.074,yn+.03,Z(1.16)]],16),.0042,m=6)[:2],NA) for s in(1,-1)],'spine01','cordonB','tela')
for i,(dx,k_) in enumerate(((-.020,ME),(-.034,M2))): q=frente(.60,dx,.034)+[0,-.004*i,-.012*i];fijo([(*caja(q,(.0105,.0022,.0175),giro(0,8+10*i),.35),k_)]+[(*tubo(spl([q+[0,0,.017],frente(.78,dx*1.4,.030),frente(.98,-.055-.004*i,.026)],14),lambda t,qq:.0022*(1+.5*np.sin(t*110)),m=5)[:2],ME)],'spine02','chapasB','metal')
# ---- cinturon de faena: cronometro, tablilla con hoja, pelotas en funda
cinto(.02,C2,off=.034,alto=.026,g=.0085,heb='caja',heb_col=OR,trab=V2)
q=elipse(.0,.070)(.62)+[0,0,-.045];cadena('cro','pelvis',np.array([q+[0,0,.05],q,q+[0,-.004,-.05]]),r=.03,g=6,k=11,kf=.6,d=.86,c=64);Rc=giro(90)@giro(0,0,0);L=[(*torno(q,[(-.011,.034),(-.007,.038),(.006,.038),(.011,.034)],26,giro(84)),ME),(*torno(q,[(.010,.031),(.0118,.0)],24,giro(84)),BL),(*torno(q+[0,0,.044],[(-.008,.0085),(.008,.0085),(.010,.006),(.0105,0)],12),OR),(*torno(q+[.026,0,.032],[(-.006,.0055),(.007,.0055),(.008,0)],8,giro(0,40)),NA),(*tubo([q+[0,-.0145,0],q+[.014,-.0145,.018]],.0022,m=4)[:2],RO),(*tubo([q+[0,-.0145,0],q+[-.004,-.0145,.024]],.0018,m=4)[:2],N2)]+[(*caja(q+[np.sin(a)*.026,-.0135,np.cos(a)*.026],(.0012,.0012,.0032),giro(0,np.degrees(a))),N2) for a in np.arange(12)*PI_/6]+[(*tubo([q+[0,0,.052],q+[0,.004,.075]],.0040,m=6)[:2],NA)];v,f,k_=une(L);mete('crono',v,f,k_,'metal',None,wc=reparte('cro',v))
q=elipse(.0,.078)(-.95)+[0,0,-.075];Rt=giro(4,0,-54);cadena('tab','pelvis',np.array([q+[0,0,.085],q,q+[0,0,-.08]]),r=.03,g=6,k=11,kf=.6,d=.86,c=64);w=lambda x,y,z:q+Rt@np.array([x,y,z]);L=[(*caja(w(0,0,0),(.052,.0050,.070),Rt,.1),CU),(*caja(w(0,-.0065,-.004),(.045,.0018,.060),Rt,.05),CR),(*caja(w(0,-.010,.062),(.020,.006,.009),Rt,.3),ME)]+[(*caja(w(-.006+.004*(i%2),-.0090,.038-.017*i),(.030-.005*(i%3),.0008,.0018),Rt),N2) for i in range(5)]+[(*tubo([w(.026,-.0092,-.040),w(.031,-.0092,-.048),w(.041,-.0092,-.030)],.0024,m=4)[:2],RO),(*tubo([w(.050,-.010,.02),w(.056,-.012,-.050)],.0042,m=6)[:2],NA)];v,f,k_=une(L);mete('tablilla',v,f,k_,'plas',None,wc=reparte('tab',v))
e_=elipse(.02,.060)
for i,a in enumerate((2.55,2.95,-2.93,-2.53)):
    q=e_(a)+[0,.022,-.030];ro=giro(20*i,30*i);L=[(*elip(q,.0335,12,18),'#d8f04a')];tt=np.linspace(0,2*PI_,41);co=np.stack([np.cos(tt)*.0335+.0,np.sin(tt)*.0335,.0135*np.sin(2*tt)*1.6],1);co=co/np.linalg.norm(co,axis=1,keepdims=True)*.0338;L.append((*tubo(co@ro.T+q,.0019,up=lambda z,q=q:z-q,m=4,cap=False)[:2],BL));L+= [(*torno(q,[(-.018,.0300),(-.012,.0345),(-.004,.0360)],16,None,cap=False),C2)];fijo(L,'spine05','pelotasB','tela')
# mancuerna de red a la espalda: macuto con esterilla
e=espalda(.52,0,.115);L=[(*caja(e,(.092,.060,.120),giro(-4),.35),V2),(*caja(e+[0,.020,.108],(.098,.060,.026),giro(-10),.5),VE),(*caja(e+[0,.064,-.040],(.062,.018,.050),giro(-4),.4),VE),(*caja(e+[0,.078,-.012],(.056,.012,.012),giro(-4),.4),V3)]+[(*caja(e+[s*.045,.064,.040],(.0085,.006,.080),giro(-6),.3),CU) for s in(1,-1)]+[(*caja(e+[s*.045,.082,.030],(.012,.004,.010),giro(-6),.3),OR) for s in(1,-1)];fijo(L,{'spine01':.4,'spine02':.6},'macuto','tela');q=e+[0,.004,.165];Re=giro(0,90);n_=60;tt=np.linspace(0,5.2*2*PI_/2,n_);sp_=[(np.cos(a)*(.014+.0024*a),np.sin(a)*(.014+.0024*a)) for a in tt];fijo([(*torno(q,[(-.150,.0),(-.149,.050),(.149,.050),(.150,0)],22,Re),NA)]+[(*tubo([q+[s*.1515,y,z] for y,z in sp_],.0028,up=(1,0,0),m=4)[:2],O2) for s in(1,-1)]+[(*torno(q+[x,0,0],[(-.010,.0525),(.010,.0525)],22,Re,cap=False),C2) for x in(-.070,.070)],{'spine01':.6,'spine02':.4},'esterilla','tela')
# ---- pantalon de camuflaje con bolsillos y rodilleras, botas de campaña, muñequeras, vendaje y garras; cola corta
def cam(k,s0,q): return lambda Q,c:np.where(pz(c)>-1,(ruido3(Q,k,s0)-q)*.030,-1)
PN=pant(VE,z1=.05,t1=1.60,off=.018,ancho=(.8,.7,.020),sim=dict(frames=12,sobra=.055,rig=9,grav=.5),dec=.40,sub=1,nom='panB',zonas=[(cam(15,3,.16),V2),(cam(17,8,.20),V4),(cam(20,12,.27),N2)])
for s in 'LR':
    sg=1 if s=='L' else -1;fn=rama(s,'p');p=fn(.62)+[sg*.112,.0,0];fijo([(*caja(p,(.016,.046,.052),giro(0,sg*-6),.35),V2),(*caja(p+[sg*.008,0,.034],(.016,.050,.018),giro(0,sg*-6),.4),VE),(*elip(p+[sg*.024,0,.026],.0075,6,9),OR)],{'upperleg01.'+s:1},'bolB','tela');k=bon('lowerleg01.'+s)+[0,-.078,.004];fijo([(*elip(k,(.054,.030,.064),10,16),N2),(*elip(k+[0,-.013,.004],(.038,.024,.044),9,14),G2)]+[(*caja(k+[0,-.036,z],(.022,.003,.0035),None,.3),NA) for z in(-.012,.004,.020)],{'lowerleg01.'+s:.6,'upperleg01.'+s:.4},'rodillaB','plas')
    aro('p',1.02,.024,.0070,N2,lados=s,alto=.013)
calza(CU,N2,punta=C2,talon=C2,vira=CR,cordon=CR,lengua=V2,cana=.150,alto=.032,ancho=1.20,ojal=OR,mat='brillo',n=1900,taco=.010)
funda2('b',1.52,1.76,.016,NA,nom='munB',suav=2,sub=1,dec=.5,zonas=[(lambda Q,c:.008-np.abs(np.abs(bz(c)-1.64)-.0)*.25,BL)],alto_=(NA,.006,.010),bajo=(NA,.006,.010))
Vc,Tc,Nc,wc_=cuerpo_t(1);cc_=coord(Vc,wc_);azb=np.maximum(cc_['bLw'],cc_['bRw']);bt=np.where(cc_['bLw']>cc_['bRw'],cc_['bL'],cc_['bR']);dB=np.zeros_like(Vc)
for s in 'LR': r=rama(s,'b');w_=(cc_['b'+s+'w']>.4);dB[w_]=nor(r(2)-r(0))
dB[np.abs(dB).sum(1)<.1]=[0,0,-1.];pelusa(Vc,Nc,wc_,lambda q:((azb>.4)&(bt>.62)&(bt<1.50)&(ruido3(q,20)>-.1)).astype(float),lambda q:.026,lambda q:np.where((ruido3(q,24)>.12)[:,None],hx(G3),hx(G2)),lambda q:dB,n=210,nom='pelusaB',alza=.26,forma=(.6,2.2))
garras(CR,.022);X['unas']=CR
cola([[0,0,0],[.0,.075,-.055],[.0,.135,-.135],[.0,.150,-.215]],.046,GR,punta=BL,seg=3,g=3,k=8,pr=lambda t:.55+.75*np.sin(PI_*np.clip(t*.85+.12,0,1))-.35*t,m=11,pat=lambda t,a,v:np.where((np.sin(a*5+t*18)>.2)[:,None],hx(G3),hx(GR)),corte=.80)
termina();caraw(sinojos=1,sinceja=1,sinboca=1,sinnariz=1,piel=BL,rubor=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'cardo')
