cuerpo('melisa',g='f',mus=.40,peso=.24,pier=.65,hom=-.05,cint=.65,H=.280,piel='#c4854f',piel2='#8e5530',mano=.4)
cabeza(mand=.94,menton=1.04,nariz=.92,narizx=1.1,labio=1.10,pomulo=.65)
PE,P2,P3='#3a2016','#5a3420','#e8a034';AM,A2,A3,NE,N2,OR,ON,O3,CR,C2,MI,M2,BL='#f6b820','#c8841a','#ffdf72','#2a1a1e','#4a3030','#f0c040','#a8761e','#fff0a8','#fff0c8','#e8cc8c','#ffa41e','#d8741a','#fffaf0'
# ---- peinado de colmena por pisos con miel, corona de celdas, antenas con bola y mechones dorados
casco(lo=.82,lat=.50,nuca=.18,vol=.070,surcos=15,col=PE,peina=.7)
for s in(1,-1):
    for a,u1,w_,c_ in((7,.70,.030,PE),(22,.62,.034,P2),(38,.55,.034,PE),(54,.47,.030,P3)): gordo([sobre(s*(a*.35),.93,.10),sobre(s*a*.8,.85,.18),sobre(s*(a+4),.74,.20),sobre(s*(a+16),u1+.06,.19),sobre(s*(a+28),u1+.05,.22),sobre(s*(a+24),u1-.03,.225)],w_,.016,col=c_,pt=P3 if c_!=P3 else A3,g0=.55,g1=.95,n=12,punta=.45)
    tirabuzon(sobre(s*78,.42,.17),.28,.014,.020,3.0,f'ti{s}',s,P3,A3);tirabuzon(sobre(s*62,.50,.17),.16,.010,.013,2.2,f'tj{s}',s,PE,P3)
b0=np.array([0,.030,1.00*HC]);rodete(b0,((0,.098,.040,13,0),(.060,.086,.036,12,.3),(.114,.066,.031,10,.1),(.158,.044,.026,8,.4)),(PE,P2,PE,'#4a2a1a'),P3);gordo([b0+[0,.01,.176],b0+[.018,0,.196],b0+[.008,-.014,.206],b0+[-.010,-.004,.200]],.018,.013,col=P2,pt=P3,n=8,punta=.7,ref=b0)
for i,a in enumerate((124,148,172,188,212,236)): gordo([sobre(a,.16,.05),sobre(a,.42,.11),sobre(a,.75,.12),b0+[0,.03,-.01]],.044,.018,col=PE if i%2 else P2,pt=P3,g0=.4,g1=.9,n=9,punta=.97)
AC=[];MIE=[]
for z,R_ in((.030,.128),(.088,.114),(.138,.090)): AC.append((*tubo([b0+[np.cos(a)*R_,np.sin(a)*R_,z] for a in np.linspace(0,2*PI_,41)],.0062,up=(0,0,1),m=6,cap=False)[:2],OR))
hexa=lambda c,r,R,g:(*tubo([c+R@np.array([np.cos(q)*r,np.sin(q)*r,0]) for q in np.linspace(0,2*PI_,7)],g,up=R[:,2],m=5,cap=False)[:2],OR)
for i in range(13):
    a=-PI_/2+(i-6)*.30;R_=.138;h_=.030+.030*np.cos((i-6)*.30)**2;c=np.array([0,.018,.905*HC])+np.array([np.cos(a)*R_*1.02,np.sin(a)*R_*1.08,.010+.6*h_]);o=np.array([np.cos(a),np.sin(a),.12]);R=alinea([0,0,1],nor(o));r=.0205+.007*(i%2==0)*np.cos((i-6)*.30)**2;AC.append(hexa(c,r,R,.0050));MIE.append((*torno(c,[(-.004,r*.9),(.002,r*.82),(.0035,.0)],6,R@giro(0,0,90)),MI if i%2 else A3))
    if i%2==0: c2=c+[0,0,r*1.9];AC.append(hexa(c2,r*.62,R,.0042));MIE.append((*torno(c2,[(-.003,r*.55),(.002,r*.5),(.003,.0)],6,R@giro(0,0,90)),MI))
AC.append((*tubo([np.array([0,.018,.905*HC])+[np.cos(a)*.139,np.sin(a)*.147,-.010] for a in np.linspace(-PI_/2-2.0,-PI_/2+2.0,33)],.0062,up=(0,0,1),m=6)[:2],OR));cab(AC,'coronaM','metal');cab(MIE,'celdas','brillo')
for s in(1,-1):
    b=sobre(s*24,.90,.13);L=[b,b+[s*.040,-.030,.085],b+[s*.085,-.050,.135],b+[s*.130,-.055,.130]];cadena(f'an{s}','head',spl(L,4)+O,r=.015,g=0,k=12,kf=.45,d=.84,c=0);LL=spl(L,14);v,f,c=une([(*tubo(LL,lambda t,q:.0058*(1-t*.3)*(1+.12*np.sin(t*70)),m=6)[:2],NE),(*elip(LL[-1],(.0175,.0175,.0175),9,13),AM),(*tubo([LL[-1]+[np.cos(q)*.0178,np.sin(q)*.0178,0] for q in np.linspace(0,2*PI_,17)],.0034,up=(0,0,1),m=5,cap=False)[:2],NE)]);mete('antena',v+O,f,c,'plas',None,wc=reparte(f'an{s}',v+O))
    p=sobre(s*92,.28,.02)+[s*.018,0,-.006];R=giro(0,s*90)@giro(0,0,30);cab([hexa(p+[0,0,-.014],.016,R,.0040),(*tubo([p+[0,0,-.030],p+[0,0,-.046],p+[0,0,-.070]],lambda t,qq:.0100*np.sin(PI_*np.clip(t*.55+.05,0,1))**.7*(t<.98)+.0006,m=8)[:2],MI)],'pend','brillo')
# ---- corpino a rayas de abeja con cierre de celdas, estola de pelusa y gargantilla
yn=bon('neck01')[1]
cr=lambda Q,c:np.where(bw(c)>.30,-1,np.minimum(Q[:,2]-Z(.08)+.055*np.clip(1-np.abs(Q[:,0])/.09,0,1)*(Q[:,1]<cw0),Z(.80)+.018*np.cos(np.clip(np.abs(Q[:,0])/.075,0,1)*2*PI_-PI_)*-1*(Q[:,1]<cw0+.03)-Q[:,2]))
CO_=prenda('corpino',cr,.015,AM,suav=10,dec=.5,sub=1,borde=.013,forro=N2,gl=.16,pliegues=arruga(.2),zonas=[(lambda Q,c:(.20-np.abs(((c['z']-.10*np.clip(1-np.abs(Q[:,0])/.12,0,1)*(Q[:,1]<cw0))/.17)%1-.5))*.07,NE)]);[filo(CO_,l_,.0058,OR,alto=.0092,mat='metal',nom='ribCo') for l_ in CO_.lz]
for s in(1,-1): costura(CO_,[frente(z,s*np.interp(z,[.1,.3,.7],[.062,.050,.082]),.03) for z in(.78,.62,.46,.30,.14)],.0034,OR,alto=.005,mat='metal',nom='ballena',n=18)
G_=[]
for z in(.62,.50,.38,.26): p,n_,_=sobre_prenda(CO_,frente(z,0,.03));R=alinea([0,0,1],nor(n_*[0,1,.3]));G_+=[hexa(p+[0,-.006,0],.0155,R,.0038),(*torno(p+[0,-.004,0],[(-.002,.0140),(.003,.012),(.004,.0)],6,R@giro(0,0,90)),MI)]
cose(CO_,G_,nom='celdasC',mat='brillo')
Lp=[]
for i in range(34):
    a=i/34*2*PI_;p=elipse(.80,.030)(a) if abs(((a+PI_)%(2*PI_))-PI_)<9 else 0;Lp.append(np.array([np.sin(a)*(abs(bon('upperarm01.L')[0])+.030),p[1],Z(.83)-.030*np.cos(a*2)*0+.030*abs(np.sin(a))]))
pieles(Lp,.062,.0165,(CR,C2,CR,'#fff8e0'),n=36,filas=3,ce=[0,cw0,Z(.86)],nom='estola',s=4,cae=.55,sal=.72)
ribete([[np.sin(a)*.064,yn-.004-np.cos(a)*.068,Z(1.16)-.008*np.cos(a)] for a in np.linspace(0,2*PI_,26,endpoint=False)],.0085,NE,m=8,cier=True,nom='gargantilla',alto=.020,pat=lambda t,a,v:np.where((np.abs(np.sin(a))>.86)[:,None],hx(OR),hx(NE)));p=np.array([0,yn-.080,Z(1.145)]);fijo([hexa(p,.017,giro(86),.0042),(*torno(p,[(-.003,.0155),(.004,.013),(.0055,.0)],6,giro(86)@giro(0,0,90)),MI)],'neck01','brocheM','brillo')
# ---- cuatro alas venadas y abdomen a rayas con aguijon
for s in(1,-1):
    b=espalda(.86,s*.040,.018);alaI(f'alaA{s}',b,[s*.86,.30,.52],[-s*.45,.0,.86],.62,.300,'#fff6d0','#ffcf62',A2);alaI(f'alaB{s}',b-[0,0,.050],[s*.86,.34,-.22],[s*.15,.0,.95],.46,.230,'#fff6d0','#ffcf62',A2)
fijo([(*elip(espalda(.84,0,.010),(.060,.022,.062),9,13),NE),(*tubo([espalda(.84,0,.032)+[np.cos(q)*.036,0,np.sin(q)*.036] for q in np.linspace(0,2*PI_,7)],.0062,up=(0,1,0),m=6,cap=False)[:2],OR)],'spine01','baseA','metal')
b=espalda(.06,0,.030);L=spl([b,b+[0,.090,-.010],b+[0,.190,-.060],b+[0,.265,-.150],b+[0,.290,-.215]],30);cadena('abd','spine05',spl([b,b+[0,.150,-.030],b+[0,.265,-.150]],3),r=.09,g=1.5,k=11,kf=.5,d=.86,c=0);v,f,t,a=tubo(L,lambda t,q:.108*np.sin(PI_*np.clip(t*.86+.10,0,1))**.70*(1-t**6)*(1+.028*np.abs(np.sin(t*PI_*7)))+.004,up=(1,0,0),m=20);mete('abdomen',v,f,np.where((np.sin(t*PI_*7+.4)>.05)[:,None],hx(AM),hx(NE)),'pelo',None,wc=reparte('abd',v));e=L[-1];v,f=tubo([e+[0,-.006,.012],e+[0,.004,-.026],e+[0,-.006,-.072]],lambda t,q:.0165*(1-t)**.8+.0006,m=9)[:2];mete('aguijon',v,f,np.tile(hx(OR),(len(v),1)),'metal',None,wc=reparte('abd',v))
# ---- faldon de volantes y sobrefalda de panal con miel que gotea
pn=lambda t,a,v:np.where((t>.945)[:,None],hx(NE),np.where((t>.915)[:,None],hx(OR),mix(mix(hx(M2),hx(MI),suave(t/.35)),hx(A3),suave((t-.35)/.6))))
falda(.08,.84,.17,pn,ang=(40,320),off=.030,nc=12,seg=4,n='fal',filas=34,forro=NE,r=.04,nt=26,tabla=.006)
A_=[];B_=[];rg=np.random.default_rng(4)
for fl in range(5):
    for ci in range(23):
        an_=52+(ci+.5*(fl%2))*11.2;z_=Z(.08)-.84+.125+fl*.074
        if an_>309 or rg.random()<[0,.10,.34,.62,.82][fl]: continue
        q,n_=enfal('fal',an_,z_,.007);R=alinea([0,0,1],n_);A_.append(hexa(q,.041,R,.0052))
        if rg.random()<.62: B_.append((*torno(q,[(-.004,.037),(.004,.031),(.006,.0)],6,R@giro(0,0,90)),[MI,A3,M2][rg.integers(3)]))
cosef('fal',A_,'panalF','metal');cosef('fal',B_,'mielF','brillo')
falda(.07,.40,.10,lambda t,a,v:np.where((t>.90)[:,None],hx(OR),np.where((((t*4.5)%1)<.42)[:,None],hx(NE),hx(AM))),ang=(-66,66),off=.016,nc=7,seg=2,n='mini',filas=20,tabla=.012,nt=14,forro=NE)
e_=elipse(.10,.036);G_=[(*tubo([e_(a)+[0,0,.004*np.sin(a*6)] for a in np.linspace(0,2*PI_,49)],.0125,up=(0,0,1),m=9,cap=False)[:2],MI)]
for i in range(15): a=-1.75+3.5*i/14;l_=.050+.045*((i*7)%5)/4;p=e_(a);o=nor((p-[0,cw0,p[2]])*[1,1,0]);G_+=[(*tubo([p+o*.006,p+o*.012+[0,0,-l_*.6],p+o*.014+[0,0,-l_]],lambda t,q:.0062+.0045*t**3,m=7)[:2],MI),(*elip(p+o*.014+[0,0,-l_-.004],(.0115,.0105,.0135),7,10),A3 if i%3==0 else MI)]
fijo(G_,'spine05','miel','brillo');p=e_(0);fijo([hexa(p+[0,-.016,-.004],.031,giro(88),.0070),(*torno(p+[0,-.012,-.004],[(-.004,.028),(.006,.024),(.009,.0)],6,giro(88)@giro(0,0,90)),A3),(*elip(p+[0,-.026,-.002],(.0065,.006,.011),7,9),NE),(*elip(p+[0,-.027,.010],(.0048,.0045,.0048),6,8),NE)]+[(*elip(p+[s*.011,-.024,.002],(.0095,.003,.0058),6,8,giro(0,s*24)),BL) for s in(1,-1)],'spine05','hebillaA','metal')
# cetro-cucharon de miel al cinto
q=elipse(.06,.075)(1.15);fijo([(*tubo([q+[0,0,.06],q+[.010,-.004,-.110]],.0062,m=7)[:2],ON)],'spine05','cetroP','metal');fijo([(*torno(q+[.012,-.005,-.140+.0125*i],[(-.0045,.008),(-.002,.0215-.0016*abs(i-2)**2),(.002,.0215-.0016*abs(i-2)**2),(.0045,.008)],14),'#c88a4a') for i in range(5)],'spine05','cetro','plas')
# ---- guantes largos, medias a rayas y botas doradas
funda2('b',1.02,2.96,.007,NE,nom='guanteL',suav=3,dec=.7,sub=0,alto_=(OR,.0075,.013,'metal'),gl=.14);pieles([rama('L','b')(1.02)],.01,.001,(CR,),n=1,filas=1) if 0 else None
for s in 'LR':
    fn=rama(s,'b');c=fn(1.02);d=nor(fn(.9)-fn(.6)) if 0 else nor(fn(1.2)-fn(1.02));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);pieles([c+(x*np.cos(q)+y*np.sin(q))*.050 for q in np.linspace(0,2*PI_,11)[:-1]],.044,.0125,(CR,C2,CR),n=13,filas=2,ce=c,hueso={'lowerarm01.'+s:1},nom='plumonB',s=5,cae=.30,sal=.90);G_=[]
    for t_ in(1.32,1.48,1.64): p=fn(t_)+[0,-.044+.006*(t_-1.3),.004];G_.append(hexa(p,.0115,giro(90),.0030))
    fijo(G_,{'lowerarm01.'+s:1},'hexB','metal')
pant(NE,z1=.1,t1=1.3,off=.005,sim=None,arr=0,dec=.4,sub=1,zonas=[(lambda Q,c:.0075-np.abs((Q[:,2]/.060)%1-.5)*.060,AM)])
funda2('p',1.12,1.98,.012,NE,nom='botaA',sub=1,dec=.5,arr=.6,gl=.28,mat='plas',alto_=(OR,.0075,.013,'metal'))
for t_ in(1.36,1.58,1.80): aro('p',t_,.016,.0058,OR,alto=.010,mat='metal')
calza(AM,ON,punta=OR,talon=OR,vira=OR,cordon=None,cana=.030,alto=.022,ancho=.88,taco=.035,afila=.8,mat='brillo')
termina();caraw(ojo=('#7a4200','#f0a41e','#fff0a0'),ceja='#2a1610',cg=.021,ct=.10,ca=.034,labio='#8a3a2a',labio2='#c06a4a',rubor=.30,pest=1.2,parpado='#e0a030',bs='sonrisa',eh=.080,marcas=lambda k,po,**q:([po([(np.sin(q_)*r*.62*0+x+np.sin(q_)*.014,.625+y+np.cos(q_)*.017) for q_ in np.arange(6)*PI_/3],'#f6b820',.95) for x,y in((0,0),)] if 1 else 0) if k else None)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'melisa')
