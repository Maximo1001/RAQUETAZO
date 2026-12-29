from kit import *
# Las Doce en Punto: la esfera de una torre a la espalda como aureola, y una casita de cuco que la llama a su hora.
TOPE=14000;CARISMA={'cab':1.09,'mano':1.08,'pie':1.04}
OR,ON,MR,LI,MO,CR='#f0c050','#9c6a28','#3a2464','#8a6ad8','#1c1434','#fff6e0'
def esfera(col):
    c=bk(0,1.0,.120)+V3(0,0,.115);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1);X=lambda a,q,h=0:c+R[:,0]*sin(a)*q+R[:,1]*cos(a)*q+R[:,2]*h;B={'spine01':.8,'spine02':.2};G=[(*tub([X(t,r) for t in np.linspace(0,2*pi,73)],g,9,cap=False),cc) for r,g,cc in((.300,.0150,OR),(.272,.0060,ON),(.196,.0070,OR))]
    for i in range(12):   # numerales
        a=2*pi*i/12;n=(3 if i%3==0 else 1);T=R[:,0]*cos(a)-R[:,1]*sin(a)
        for j in range(n): o=T*(.016*(j-(n-1)/2));G.append((*tub([X(a,.208)+o,X(a,.262)+o],.0056 if n==3 else .0068,6),CR if n==3 else LI))
        G.append((*bola(X(a,.300,.0),(.0215,.0170,.0215),8,12),OR if i%3 else LI))
        if i%3==0: G.append((*tub([X(a,.305),X(a,.335),X(a,.372)],[.0130,.0105,.0008],8),OR))
    for i in range(6): a=2*pi*(i+.5)/6;G.append((*tub([X(a,.03),X(a,.196)],.0052,6),ON))
    for a,l,w in((radians(-32),.165,.0135),(radians(20),.245,.0100)):   # manecillas caladas
        for e in(.018,-.018): G.append((*tub([X(a,-.03,e),X(a,l*.72,e)],w*.45,7),MR));G.append((*aro(X(a,l*.72,e),np.stack([R[:,0],R[:,1],R[:,2]],1),w*1.5,w*.5,16,6),MR));G.append((*tub([X(a,l*.80,e),X(a,l,e)],[w*.9,.0006],7),MR))
    G.append((*bola(c,(.026,.030,.026),10,14),OR));pon('EsferaTorre',*une(G),'metal',B,imp=1.7)
def cuco(col):
    a=hue('upperarm01.L',0)+V3(.026,-.012,.110);B={'upperarm01.L':.6,'shoulder01.L':.4};R=rot(0,0,16);X=lambda x,y,z:a+R@V3(x,y,z);v=Vol(a-.12,a+.14,.0046);v.mas(v.caja(a,(.044,.034,.040),.005,R));V,F=v.malla(1);u=(V-a)@R;C=np.tile(hx('#8a4c6c'),(len(V),1));C[(np.hypot(u[:,0],u[:,2]-.004)<.027)&(u[:,1]<0)]=hx(CR);C[(np.hypot(u[:,0],u[:,2]-.004)<.027)&(np.hypot(u[:,0],u[:,2]-.004)>.022)&(u[:,1]<0)]=hx(OR);G=[(V,F,C)]
    for s in(1,-1): G+=lamina([(-.032,-.050),(.032,-.050),(.032,.050),(-.032,.050)],X(s*.026,0,.060),np.stack([R@nor(V3(1,0,-s*.95)),R[:,1],R@nor(V3(s*.95,0,1))],1),.0055,LI,OR,.0045)
    G+=[(*tub([X(0,-.036,.004),X(0,-.036,.024)],.0024,5),MO),(*tub([X(0,-.036,.004),X(.014,-.036,.0)],.0024,5),MO),(*tub([X(0,-.03,.062),X(0,-.086,.066)],.0055,7),OR),(*bola(X(0,-.092,.076),(.018,.022,.017),10,14),'#5ab8f0'),(*tub([X(0,-.110,.078),X(0,-.132,.076)],[.0070,.0006],7),'#ff9a3a')]+[(*bola(X(s*.0125,-.103,.083),.0040,6,8),MO) for s in(1,-1)];pon('CasaCuco',*une(G),'cuerno',B,imp=1.5)
    W=cadena('pend','upperarm01.L',[X(0,0,-.040),X(0,0,-.085),X(0,0,-.13)],r=.02,g=8,k=5,d=.95);pon('PenduloCuco',*une([(*tub([X(-.012,0,-.036),X(-.012,0,-.10)],.0024,5),OR),(*tub([X(.012,0,-.036),X(.012,0,-.12)],.0024,5),OR),(*tub([X(-.012,0,-.10),X(-.012,0,-.128)],[.0070,.0090],8),ON),(*bola(X(.012,0,-.128),(.0125,.006,.0125),8,12),OR)]),'metal',W)
PARTES=[esfera,cuco]
PEGA=.055
