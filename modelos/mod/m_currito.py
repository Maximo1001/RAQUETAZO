from kit import *
# Ole y Set: banderillas de papel rizado cruzadas a la espalda, rosas a sus pies... digo al hombro, y mucho arte.
TOPE=14000;CARISMA={'cab':1.10,'mano':1.12,'pie':1.06}
RO,AM,VE,CR,OR,NE='#e02438','#ffd23a','#1c9a58','#fff6e4','#f4c04a','#1c1424'
def banderillas(col):
    G=[];Q=[];H=[];c=bk(0,.50,.090)
    for i,(a,c1,c2) in enumerate(((-58,RO,AM),(-34,VE,CR),(-11,AM,RO),(11,RO,CR),(34,AM,VE),(58,CR,RO))):
        a=radians(a);d=nor(V3(sin(a),.10,cos(a)));o=c+V3(0,.010*(i%2),0);t=o+d*.60;G.append((*tub([o-d*.10,t],.0075,8),'#e8c890'));H.append((*tub([t,t+d*.055],[.0085,.0006],7),'#d8dcec'))
        for j in range(17):   # papel rizado
            p=o+d*(.05+.030*j);R=base(d);k=.036+.006*sin(j*1.9)
            for m in range(6): u=2*pi*m/6+j*.55;x=R[:,0]*cos(u)+R[:,1]*sin(u);Q.append(pluma(p,nor(x+d*.45),d,k,.0260,c1 if (j//2)%2 else c2,CR if m%2 else (c2 if (j//2)%2 else c1),None,.012,4))
    pon('PalosBanderilla',*une(G),'cuerno',ESP);pon('PapelBanderilla',*une(Q),'tela',ESP,imp=1.9);pon('PuntasBanderilla',*une(H),'metal',ESP)
def rosas(col):
    a=hue('upperarm01.R',0)+V3(-.004,-.050,.092);B={'upperarm01.R':.55,'shoulder01.R':.45};G=[];H=[]
    for x,y,z,k in((0,0,0,1.),(-.048,.022,.004,.82),(.030,.044,.012,.78)):
        c=a+V3(x,y,z);d=nor(V3(-.35+x*5,-.60+y*8,.75));R=base(d)
        for q,(m,r,l) in enumerate(((5,.012,.050),(5,.006,.038),(3,.002,.026))):
            for i in range(m): t=2*pi*(i+.5*q)/m;e=R[:,0]*cos(t)+R[:,1]*sin(t);G.append(pluma(c+e*r*k,nor(e*(1-.30*q)+d*(.35+.45*q)),d,l*k,.026*k,'#a8142c','#ff4a5c' if q<2 else RO,None,.045,7))
        for i in range(3): t=2.1*i+x*30;e=R[:,0]*cos(t)+R[:,1]*sin(t);H.append(pluma(c-d*.006,nor(e-d*.1),d,.062*k,.020*k,'#1c6a3c','#5ac86a',None,.02,7))
    pon('Rosas',*une(G),'tela',B,imp=1.6);pon('HojasRosa',*une(H),'tela',B)
def abanico(col):
    y,zc,L=medidas();c=V3(.205,y-.040,zc-.050);G=[];n=11;z0=nor(V3(.55,-.8,0));x0=V3(z0[1]*-1,z0[0],0)
    for i in range(n): a=radians(-72+144*i/(n-1));d=x0*sin(a)+V3(0,0,1)*cos(a);G.append(pluma(c+d*.02+z0*.002*(i%2),d,z0,.150,.0225,RO if i%2 else '#b8142c',CR if i%2 else AM,OR,.006,8))
    G.append((*bola(c+z0*.008,.0115,8,11),OR));pon('Abanico',*une(G),'tela',{'root':1},imp=1.4)
PARTES=[banderillas,rosas,abanico]
