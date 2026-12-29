# Leviatan: lleva medio barco clavado en el lomo, la cadena del ancla de collar y un tesoro entre las escamas.
MA,M2,M3,VE,OR,CO,C2,BL='#6a3c24','#9c6236','#3a2018','#e8dcc0','#ffc83a','#ff7a8a','#ffb8b0','#f8fff8'
c=V3(-.88,.86,-.02);R=rot(-12,-18,16)   # proa hundida
def casco(u,t):   # u: -1..1 manga, t: 0 popa..1 proa
    b=.36*(1-t**2.6)*(.80+.2*(1-t));h=abs(u);return c+R@V3(u*b,-.30+.44*h**1.7+.20*t**2,-.30+1.02*t)
V,F,u,t,ca=malla2(lambda U,T:casco(2*U-1,T),41,33,.030);k=np.floor(np.abs(u-.5)*2*6.5);C=np.where((k%2>0)[:,None],hx(MA),hx(M2));C[np.abs((np.abs(u-.5)*2*6.5)%1-.5)>.42]=hx(M3);C[np.abs(u-.5)*2>.95]=hx(OR);z=np.abs(((t*7+k*.37)%1)-.5);C[z>.475]=hx(M3);C[(np.abs(u-.5)*2<.34)]=hx('#3a7a5a');C[ca==1]=C[ca==1]*.62;pon('e2',(V,F,C),'plas',.15,'cascoL',ao='e2')
G=[]
for i in range(4): t=.12+.22*i;G.append((*tub(spl([casco(-1,t)+V3(0,.03,0),casco(0,t)+V3(0,.30,0),casco(1,t)+V3(0,.03,0)],10),.020,7),M3))
b=c+R@V3(0,-.02,.02);d=nor(R@V3(.10,1,-.22));m=b+d*1.32;G.append((*tub([b+d*1.32*q for q in np.linspace(0,1,16)],lambda q:.052-.020*q,11),M2));y=b+d*1.02;x=nor(R@V3(1,.10,.10));G.append((*tub([y-x*.52,y+x*.52],lambda q:.024+.012*sin(pi*q),9),M2));y2=b+d*.42;G.append((*tub([y2-x*.40,y2+x*.40],lambda q:.022+.010*sin(pi*q),9),M2));G.append((*tub([casco(0,1)+V3(0,.12,0),casco(0,1)+R@V3(0,.30,.42)],lambda q:.040-.028*q,9),M2));pon('e2',G,'plas',.15,'mastilL')
f=lambda U,T:y-x*(.47-.94*U)-d*.60*T*(1+.0*U)+nor(np.cross(x,d))*-(.17*sin(pi*T)*sin(pi*(.1+.8*U)));V,F,u,t,ca=malla2(f,33,25,.010);C=np.tile(hx(VE),(len(V),1));C[np.abs((u*5)%1-.5)>.45]=hx('#c8b48c');r_=np.hypot((u-.5)*1.55,t-.46);C[(r_<.26)&(r_>.185)]=hx('#2a7a9c');C[(np.abs(u-.5)<.035)&(np.abs(t-.46)<.24)]=hx('#2a7a9c');C[(np.abs(t-.36)<.025)&(np.abs(u-.5)<.10)]=hx('#2a7a9c')
q=(t>.86+.10*np.sin(u*23))|((np.hypot((u-.80)*1.4,t-.72)<.10))|((np.hypot((u-.18)*1.4,t-.30)<.06));ok=[i for i,z in enumerate(F) if not q[list(z)].all()];pon('e2',(V,[F[i] for i in ok],C),'tela',None,'velaL',cerrado=False)
G=[]
for i in range(9): p=casco((-1)**i*(.35+.06*i),.10+.09*i)+V3(0,-.03,.02);k=.045+.02*(i%3);G+=[(*tub([p,p+V3((-1)**i*k*.5,k*1.5,k*.5)],[k*.62,k*.45],8),CO if i%2 else C2),(*tub([p,p+V3(-(-1)**i*k*.9,k*1.2,k*.2)],[k*.5,k*.3],7),C2 if i%2 else CO)]
pon('e2',G,'plas',.4,'coralBarco')
A=np.linspace(radians(-155),radians(155),64);P=[V3(sin(a)*.62,.30-.10*cos(a),.02+cos(a)*.60) for a in A];G=cadena_(P,.105,.027,'#5a7a84');a0=V3(0,.12,.68);G+=[(*tub([a0,a0+V3(0,-.46,.06)],[.034,.040],9),'#6a8a94'),(*tub([a0+V3(-.17,-.09,.01),a0+V3(.17,-.09,.01)],[.026,.026],9),'#8a5a34'),(*tub(spl([a0+V3(-.27,-.26,.06),a0+V3(-.19,-.42,.08),a0+V3(0,-.50,.08),a0+V3(.19,-.42,.08),a0+V3(.27,-.26,.06)],22),lambda t:.044*sin(pi*(.12+.76*t))**.5,9),'#6a8a94')]+[(*tub([a0+V3(s*.27,-.17,.06),a0+V3(s*.30,-.30,.06),a0+V3(s*.17,-.31,.07)],[.004,.050,.004],6),'#6a8a94') for s in(1,-1)];pon('e2',G,'metal',None,'anclaL')
r=rs(4);G=[]
for i in range(26): p=casco((r.rand()-.5)*.9,.18+.60*r.rand())+V3(0,.10+.07*r.rand(),0);d_=nor(r.randn(3)+[0,1.2,0]);G.append((*tub([p-d_*.010,p+d_*.010],[.056,.056],11),OR if i%3 else '#fff0a0'))
pon('e2',G,'metal',None,'tesoroL')
