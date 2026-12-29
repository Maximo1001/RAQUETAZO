# Penon: una espada de gigante clavada en el hombro, cascadas que le caen de los riscos y un templo que alguien le construyo encima.
AC=pal('#3a4060','#68749c','#a0b0d0','#d8e4f8','#ffffff');OR,ON,AG,A2,RO,MU,M2,CU='#ffc84a','#a06a24','#5ac8f0','#e8fcff','#d83a34','#5a9a3c','#a8d84a','#6a3a20'
b,d=V3(-.98,1.70,-.02),nor(V3(-.30,1,.06));x=nor(np.cross(d,(0,0,1)));z=np.cross(x,d);P=lambda a,s,h=0:b+d*a+x*s+z*h   # espadon
V=[];C=[];S=[(-.30,.150),(0,.155),(.45,.150),(.70,.145),(.71,.10)];m=len(S)
for s_,h in((-1,0),(0,.045),(1,0),(0,-.045)):
    for a,w in S: V.append(P(a,s_*w,h));C.append(AC[3] if h else AC[4])
F=[(q*m+i,q*m+i+1,((q+1)%4)*m+i+1,((q+1)%4)*m+i) for q in range(4) for i in range(m-1)];G=[(np.array(V),F,np.array(C))];pon('e3',G,'metal',None,'hojaP')
G=[(*tub([P(.70,-.38),P(.72,-.20),P(.74,0),P(.72,.20),P(.70,.38)],lambda t:.058+.022*abs(2*t-1),10),OR),(*bola(P(.74,0,.05),(.075,.075,.05),10,14),'#ff5a4a'),(*tub([P(.76,0),P(1.24,0)],.048,10),CU),(*bola(P(1.30,0),.092,11,15),OR)]+[anillo(P(.84+.09*i,0),d,.050,.014,ON,18,7) for i in range(5)];pon('e3',G,'metal',None,'empunaduraP')
f=lambda u,t:P(1.10-.30*u,.05,0)+V3(-.62*t,-.05*t-.12*t*t,.10*sin(t*7+u*2)*t);V,F,u,t,ca=malla2(f,13,29,.010);C=np.tile(hx('#5a34a8'),(len(V),1));C[np.hypot((u-.5)*.30,(t-.36)*.62)<.085]=hx(OR);C[np.hypot((u-.5)*.30,(t-.40)*.62)<.062]=hx('#5a34a8');C[(u<.08)|(u>.92)]=hx(OR);q=t>.84+.14*np.abs(((u*3)%1)-.5)*2;pon('e3',(V,[z_ for z_ in F if not q[list(z_)].all()],C),'tela',None,'jironP',cerrado=False)
r=rs(3);G=[]
for i in range(10): p=P(-.02+.05*r.rand(),(r.rand()-.5)*.36,(r.rand()-.5)*.14);G.append((*bola(p,(.085,.05,.075),8,12),[MU,M2][i%2]))
for i in range(7): p=P(.10+.07*i,.14*(-1)**i,.02);G.append(pluma(p,nor(x*(-1)**i+V3(0,-.3,.3)),z,.12,.035,MU,M2,None,.02,6))
pon('e3',G,'plas',.1,'musgoEspada')
for s,(x0,y0,z0,l) in((1,(.86,1.34,.44,1.05)),(-1,(-.62,1.18,.50,.92)),(2,(1.14,1.26,.22,1.2))):   # cascadas
    f=lambda u,t:V3(x0+(u-.5)*(.22+.05*t),y0-l*t**1.25,z0+.20*min(1,t*5)**.6+.03*sin(u*9+t*4));V,F,u,t,ca=malla2(f,17,25,.018);C=mix(hx(AG),hx(A2),np.clip(.5+.8*np.sin(u*40+np.sin(t*9+u*8)*1.4),0,1));C[(t<.05)|(t>.93)]=hx('#ffffff');pon('e2',(V,F,C),'brillo',.9,'cascadaP%d'%s,cerrado=False);p=V3(x0,y0-l,z0+.22);pon('e2',[(*bola(p+V3((r.rand()-.5)*.36,(r.rand()-.5)*.10,(r.rand()-.3)*.14),.055+.04*r.rand(),8,12),'#ffffff' if i%2 else '#d0f0ff') for i in range(9)],'plas',.1,'espumaP%d'%s)
c=V3(.02,1.58,-.52);G=[];Q=[]   # templete en la nuca
for i in range(3): v=Vol(c+V3(-.6,-.2,-.4),c+V3(.6,.3,.4),.018);v.mas(v.caja(c+V3(0,-.03+.05*i,0),(.50-.05*i,.028,.26-.04*i),.004));V,F=v.malla(1);G.append((V,F,['#8a8498','#a8a2b8','#c8c2d4'][i]))
for i in range(5):
    for zz in(.13,-.13): p=c+V3(-.32+.16*i,.10,zz);h=.40 if not(i==4 and zz>0) else .20;G.append(tor(p,[(.040,0),(.040,.03),(.030,.04),(.026,h-.04),(.040,h-.02),(.042,h)],(0,1,0),12,cols=['#d8d2e0']*6))
R=np.stack([V3(1,0,0),V3(0,1,0),V3(0,0,1)],1);G+=lamina([(-.46,0),(.46,0),(0,.24)],c+V3(0,.52,.0),R,.20,'#c8c2d4');G+=lamina([(-.40,0),(.40,0),(.40,.05),(-.40,.05)],c+V3(0,.48,0),R,.19,'#a8a2b8');pon('e3',G,'plas',.12,'templeteP');pon('e3',[(*bola(c+V3(0,.28,.0),(.075,.09,.075),10,14),'#ffd85a')],'luz',0,'fuegoTemplo');pon('e3',[(*bola(c+V3(-.30+.10*i,.76-.055*abs(i-3)*1.5+.03,.05),(.085,.045,.10),7,11),[MU,M2][i%2]) for i in range(7)],'plas',.1,'musgoTemplo')
