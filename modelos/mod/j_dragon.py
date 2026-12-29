# Ignivoro, rey de la Caldera: corona de oro fundido encajada en los cuernos, hombreras de obsidiana y cadenas rotas de quien quiso domarlo.
OR,O2,ON,LA,L2,OB,O3='#ffcc4a','#fff0a0','#a8641c','#ff7a1e','#ffe05a','#2a1a2e','#5a3a52'
G=[];Q=[];n=9   # corona
for i in range(n):
    a=radians(-100+200*i/(n-1));d=V3(sin(a),0,-cos(a)*-.72);c=V3(0,.335,-.02);p=c+V3(sin(a)*.44,0,cos(a)*.36);h=.40 if i%2==0 else .24;t=nor(np.cross((0,1,0),V3(sin(a),0,cos(a))));R=np.stack([t,V3(0,1,0),nor(np.cross(t,(0,1,0)))],1);G+=lamina([(-.085,-.05),(.085,-.05),(.072,.06),(.030,h*.62),(0,h),(-.030,h*.62),(-.072,.06)],p+V3(0,.03,0),R,.020,OR if i%2==0 else '#e8a02c',ON,.012);G.append((*bola(p+V3(0,h+.05,0),.036,9,13),O2));Q.append((*bola(p+V3(sin(a)*.03,.09,cos(a)*.03),(.036,.046,.036),4,6),['#ff3a4a','#3ad8ff','#8aff6a'][i%3]))
G.append((*tub([V3(sin(a)*.445,.320,-.02+cos(a)*.365) for a in np.linspace(radians(-108),radians(108),44)],.042,10),OR));G.append((*tub([V3(sin(a)*.455,.375,-.02+cos(a)*.375) for a in np.linspace(radians(-108),radians(108),44)],.016,7),ON));pon('cab',G,'metal',None,'coronaD',ao='cab');pon('cab',Q,'brillo',.9,'joyasD')
for s in(1,-1):   # hombreras de obsidiana con vetas
    H=[];L=[]
    for k in range(4):
        c=V3(s*(.82+.16*k),1.60-.15*k,.06);w=.52-.05*k;v=[];R=rot(0,0,-s*(24+16*k));nu,nv=15,9
        f=lambda u,t:c+R@V3(s*(-.12+.42*t),.16*sin(pi*(.12+.8*t))-.07*(2*u-1)**2,(2*u-1)*w*(1-.35*t*t))
        V,F,u,t,ca=malla2(f,21,11,.022);C=mix(hx(OB),hx(O3),np.clip(t*.9+.25*np.sin(u*19+t*9),0,1));C[(t>.90)|(u<.045)|(u>.955)]=hx(OR);z=np.abs(ruido(V,5,k+3));C[(z<.055)&(t<.9)]=hx(LA);H.append((V,F,C))
    pon('e3',H,'metal',None,'hombreraD'+('R' if s>0 else 'L'),ao='e3',cerrado=False)
    for k,(x,y,z,h) in enumerate(((.90,1.72,.10,.55),(1.12,1.58,-.10,.46),(1.08,1.60,.28,.38))): p=V3(s*x,y,z);d=nor(V3(s*.55,1,-.15));H=[(*tub(spl([p-d*.05,p+d*h*.5+V3(s*.03,0,0),p+d*h+V3(-s*.04,0,-.03)],14),lambda t:.090*(1-t)**.8+.002,10),mix(hx(OB),hx(O3),.4)),(*anillo(p+d*.05,d,.092,.022,OR,24,8),)];pon('e3',H,'metal',None,f'pinchoD{s}{k}')
A=np.linspace(radians(-150),radians(150),60);P=[V3(sin(a)*(.66+.04*cos(a)),1.18-.20*cos(a)+0,.10+cos(a)*.62) for a in A];pon('e2',cadena_(P,.105,.026,'#8a8094'),'metal',None,'cadenaD')
P=spl([(.30,1.00,.70),(.36,.72,.80),(.32,.40,.80),(.40,.12,.76)],30);G=cadena_(P,.095,.024,'#8a8094');c=P[-1]+V3(0,-.10,.02);v=Vol(c-.24,c+.24,.012);v.mas(v.caja(c,(.115,.105,.050),.02));V,F=v.malla(1);G.append((V,F,OR));G.append((*tub(spl([c+V3(-.07,.10,0),c+V3(-.07,.19,0),c+V3(.07,.19,0),c+V3(.07,.13,0)],14),.022,8),'#c8c0d0'));G+=[(*bola(c+V3(0,.015,.052),(.028,.028,.012),8,12),OB),(*tub([c+V3(0,.0,.056),c+V3(0,-.055,.056)],.013,7),OB)];pon('e2',G,'metal',None,'candadoD')
for s in(1,-1):   # aros y cadenita en los cuernos
    pon('cab',[anillo((s*.33,.60,-.14),(s*.30,.80,-.35),.135,.030,OR,30,9),anillo((s*.38,.74,-.21),(s*.30,.80,-.35),.118,.020,ON,28,8)],'metal',None,'aroCuerno%d'%s)
