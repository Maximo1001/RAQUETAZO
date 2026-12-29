# Glaciar: torre de guerra a lomos con pendones y faroles, testera de oro con runas y cadenas de campanas en los colmillos.
MA,M2,M3,OR,ON,RO,AZ,HI,CR='#7a4a2a','#a86c3a','#4a2a1c','#ffcc4a','#a06a24','#d83440','#2a5ac8','#a8f0ff','#fff4e0'
c=V3(0,2.02,-.42);G=[];K=[]
def cj(p,s,col,R=I,g=.012): v=Vol(np.asarray(p)-max(s)*1.8,np.asarray(p)+max(s)*1.8,max(.012,max(s)/10));v.mas(v.caja(np.asarray(p,float),s,g,R));V,F=v.malla(1);return V,F,col
G.append(cj(c+V3(0,-.03,0),(.62,.05,.52),M2))
for s in(1,-1):   # paredes de tablones con almenas y escudos
    for i in range(7): G.append(cj(c+V3(-.54+.18*i,.20+(.05 if i%2 else 0),s*.47),(.080,.24,.030),M2 if i%2 else MA));
    for i in range(5): G.append(cj(c+V3(s*.58,.20+(.05 if i%2 else 0),-.36+.18*i),(.030,.24,.080),M2 if i%2 else MA))
    for i in(-1,0,1): p=c+V3(i*.36,.16,.52*s);K.append(tor(p,[(0,.0),(.145,.0),(.150,.02),(.130,.035),(.050,.045),(.045,.065),(0,.085)],(0,0,s),26,cols=[OR,OR,OR,[RO,AZ,RO][i+1],[RO,AZ,RO][i+1],OR,OR]))
    for q in(1,-1):
        p=c+V3(q*.58,-.02,s*.47);G.append((*tub([p,p+V3(0,.72,0)],.044,9),M3));K.append(anillo(p+V3(0,.10,0),(0,1,0),.050,.016,OR,18,7));K.append(anillo(p+V3(0,.40,0),(0,1,0),.050,.016,OR,18,7))
pon('e2',G,'plas',.12,'torreM',ao='e2');T=[]
f=lambda u,t:c+V3((2*u-1)*.76*(1-.62*t**1.0),.98+.46*t+.05*sin(pi*u*6)*(1-t)*0,0)
for a in range(4):   # techo a cuatro aguas de tela a rayas
    R=rot(0,0,0);g=lambda u,t,a=a:c+(lambda q:V3(q[0],q[1],q[2]))((lambda w:[(w*(1-t)*.78,.66+.40*t**1.35,(1-t)*.66+.02),(( 1-t)*.78,.66+.40*t**1.35,-w*(1-t)*.66),(-w*(1-t)*.78,.66+.40*t**1.35,-(1-t)*.66),(-(1-t)*.78,.66+.40*t**1.35,w*(1-t)*.66)][a])(2*u-1));V,F,u,t,ca=malla2(g,29,11,.016);C=np.where((np.floor(u*6)%2>0)[:,None],hx(RO),hx(CR));C[t<.10]=hx(OR);T.append((V,F,C))
pon('e2',T,'tela',None,'techoM',cerrado=False);K+=[(*bola(c+V3(0,1.08,0),.075,11,15),OR),(*tub([c+V3(0,1.10,0),c+V3(0,1.44,0)],.018,8),M3)]
P=[];h=lambda u,t:c+V3(.02+.50*u,1.40-.24*t*(1-.75*u)-.05*u,.07*sin(u*7)*u);V,F,u,t,ca=malla2(h,21,9,.010);C=np.tile(hx(AZ),(len(V),1));C[(t<.12)|(t>.88)]=hx(OR);C[np.hypot((u-.28)*2,t-.5)<.22]=hx(CR);pon('e2',(V,F,C),'tela',None,'pendonM',cerrado=False)
L=[]
for s in(1,-1):
    for q in(1,-1): p=c+V3(s*.80,.60,q*.62);K+=[(*tub([p,p-V3(0,.12,0)],.008,5),ON),tor(p-V3(0,.16,0),[(0,.05),(.055,.03),(.062,.0)],(0,1,0),14,cols=[OR]*3),tor(p-V3(0,.32,0),[(.058,.0),(.05,-.02),(0,-.03)],(0,1,0),14,cols=[OR]*3)];L.append((*bola(p-V3(0,.235,0),(.046,.062,.046),10,14),HI))
pon('e2',K,'metal',None,'herrajeM');pon('e2',L,'luz',0,'farolM')
f=lambda u,t:V3((u-.5)*(.42-.20*t),.50-.60*t,.52+.15*t+.10*cos((u-.5)*2.6)+.10*t*t);V,F,u,t,ca=malla2(f,25,23,.030);x=np.abs(u-.5)*2;C=mix(hx('#e8a02c'),hx(OR),np.clip(.5+.5*np.sin(t*22),0,1));C[(x>.86)|(t<.06)|(t>.93)]=hx('#fff0a8');C[(np.abs(np.hypot((u-.5)*1.1,t-.34)-.20)<.025)|(np.abs(x-.02-np.abs(((t-.55)*6)%1-.5)*.8)<.07)*(t>.58)]=hx(AZ);pon('cab',(V,F,C),'brillo',.35,'testeraM',cerrado=False);pon('cab',[(*bola(V3(0,.29,.665),(.075,.095,.05),11,15),HI)],'luz',0,'gemaTestera')
