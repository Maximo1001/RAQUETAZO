# Vendaval, senor de las alturas: rueda de campanas de viento a la espalda, coraza de oro y banderas de oracion que le azotan.
OR,O2,ON,RO,AZ,VE,CR,CI,MO='#ffcc4a','#fff0a8','#a8701c','#e03a3c','#2a7ae0','#2ab878','#fff6e0','#a8f0ff','#5a3ab8'
c=V3(0,1.70,-.62);G=[];r=1.12
G.append((*tub([c+V3(sin(a)*r,cos(a)*r,0) for a in np.linspace(0,2*pi,73)],.052,10,cap=False),OR));G.append((*tub([c+V3(sin(a)*r*.80,cos(a)*r*.80,0) for a in np.linspace(0,2*pi,65)],.022,8,cap=False),ON))
for i in range(16):
    a=2*pi*i/16;d=V3(sin(a),cos(a),0);x=V3(cos(a),-sin(a),0);G.append((*tub([c+d*r*.80,c+d*r],.018,7),ON));l=.34 if i%2==0 else .20;G+=lamina([(-.075,0),(.075,0),(.045,l*.55),(0,l),(-.045,l*.55)],c+d*(r+.03),np.stack([x,d,np.cross(x,d)],1),.022,OR if i%2==0 else '#e8a030',ON,.010)
    if i%2: G.append((*bola(c+d*r,(.070,.070,.070),11,15),CI))
pon('e2',G,'metal',None,'ruedaV',ao='e2');G=[]
for i in range(8):   # remolinos de aire en el hueco
    a=2*pi*i/8;P=[c+V3(sin(a+t*1.5),cos(a+t*1.5),0)*(r*.76-.24*t) for t in np.linspace(0,1,20)];G.append((*tub(P,lambda t:.034*(1-t)**.8+.003,8),CI if i%2 else '#ffffff'))
pon('e2',G,'luz',0,'aireV')
for s in(1,-1):
    G=[];K=[]
    for k in range(3):   # campanas colgadas del aro
        a=s*radians(62+26*k);p=c+V3(sin(a)*r,cos(a)*r-.08,.03);K.append((*tub([p+V3(0,.08,0),p-V3(0,.06,0)],.010,6),ON));K.append(tor(p-V3(0,.16,0),[(0,.12),(.045,.11),(.070,.02),(.105,-.07),(.100,-.085),(0,-.05)],(0,1,0),20,cols=[OR,OR,OR,O2,ON,ON]));K.append((*tub([p-V3(0,.20,0),p-V3(0,.36,0)],.007,5),CR));G+=lamina([(-.05,.10),(.05,.10),(.05,-.12),(0,-.17),(-.05,-.12)],p-V3(0,.44,0),I,.007,[RO,AZ,VE][k],O2,.007)
    pon('e2',K,'metal',None,'campanaV%d'%s);pon('e2',G,'tela',None,'papelV%d'%s)
    a,b=V3(s*.34,2.02,-.40),V3(s*1.20,.72,-.40);P=[a+(b-a)*t+V3(s*.16*sin(pi*t),-.10*sin(pi*t),.05) for t in np.linspace(0,1,24)];G=[(*tub(P,.011,6),CR)]
    for i in range(8): p=P[2+int(i*2.7)];q=P[3+int(i*2.7)];x=nor(q-p);R=np.stack([x,V3(0,1,0)-x*x[1],V3(0,0,1)],1);G+=lamina([(-.055,0),(.075,0),(.060,-.17),(.012,-.13),(-.045,-.18)],p,R,.006,[RO,CR,AZ,VE,OR][i%5],None)
    pon('e2',G,'tela',None,'banderinV%d'%s)
G=[]   # peto: gorguera de oro con gema de tormenta
f=lambda u,t:V3(sin(radians(-78+156*u))*(.47+.20*t),1.66-.20*t-.12*t*cos(radians(-78+156*u)),.02+cos(radians(-78+156*u))*(.53+.22*t));V,F,u,t,ca=malla2(f,57,9,.030);C=np.where((np.floor(u*13)%2>0)[:,None],hx(OR),hx('#e8a436'));C[(t<.12)|(t>.86)]=hx(O2);C[(np.abs((u*13)%1-.5)>.45)]=hx(ON);C[(np.hypot(((u*13)%1-.5)*.8,(t-.5)*.7)<.17)]=hx(MO);pon('e2',(V,F,C),'brillo',.35,'petoV',cerrado=False);g=V3(0,1.10,.86);pon('e2',[(*bola(g,(.13,.16,.07),12,18),CI)],'luz',0,'gemaV');pon('e2',[anillo(g,(0,0,1),.145,.030,OR,30,9)]+[(*tub([g+V3(sin(a)*.15,cos(a)*.17,0),g+V3(sin(a)*.26,cos(a)*.29,-.02)],[.034,.002],7),O2) for a in np.linspace(0,2*pi,9)[:-1]],'metal',None,'engasteV')
