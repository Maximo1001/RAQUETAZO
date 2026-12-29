from kit import *
# Llave Inglesa: llave maestra gigante cruzada a la espalda, cadenas y el cinturon de campeon del mundo al hombro.
TOPE=13000;CARISMA={'cab':1.12,'baja':.022,'pecho':[1.24,1.18],'tripa':[1.06,1.06],'brazo':1.28,'mano':1.30,'pierna':1.14,'pie':1.24}
OR,ON,VI,RO,CR='#ffc83a','#a8681c','#6a34c8','#e0303c','#fff0c0'
def llave(col):
    c=bk(0,.66,.130);d=nor(V3(-.62,.04,.78));x=nor(np.cross(V3(0,1,0),d));n=V3(0,1,0);P=lambda a,b,h=0:c+d*a+x*b+n*h;G=[]
    for a,b in((.36,.0),(.36,.105),(.36,-.105),(.465,.0)): G.append((*aro(P(a,b),np.stack([d,x,n],1),.062,.0235,28,10),OR))
    G.append((*bola(P(.36,0),(.042,.034,.042),12,18),VI));G.append((*tub([P(.27,0),P(.255,0),P(.25,0),P(.235,0),P(.23,0),P(-.40,0),P(-.415,0)],[.026,.044,.044,.044,.027,.027,.020],16),OR));
    for a in(.16,.05,-.10): G.append((*aro(P(a,0),base(d),.0275,.0095,20,8),ON))
    for a,l in((-.375,.135),(-.300,.105),(-.225,.130)): v=Vol(P(a,l/2+.01)-.12,P(a,l/2+.01)+.12,.0062);v.mas(v.caja(P(a,l/2+.015),(.0265,l/2,.019),.004,np.stack([d,x,n],1)));V,F=v.malla(1);G.append((V,F,OR))
    pon('LlaveMaestra',*une(G),'metal',ESP,imp=1.6);H=[]
    for i in range(15): t=i/14;p=P(.20-.52*t,.045*sin(t*pi*5),.040*cos(t*pi*5));q=nor(P(.20-.52*(t+.05),.045*sin((t+.05)*pi*5),.040*cos((t+.05)*pi*5))-p);B=base(q);R=np.stack([q,B[:,i%2],B[:,1-i%2]],1);H.append((*tub([p+R[:,0]*cos(u)*.024+R[:,1]*sin(u)*.015 for u in np.linspace(0,2*pi,15)],.0055,6,cap=False),'#d8dcec'))
    pon('CadenaLlave',*une(H),'metal',ESP)
def titulo(col):
    a=hue('upperarm01.R',0);B={'upperarm01.R':.45,'shoulder01.R':.55};P=spl([a+[.045,-.150,-.150],a+[.035,-.140,.020],a+[.015,-.070,.098],a+[.010,.040,.105],a+[.020,.125,.020],a+[.030,.135,-.15]],40);O=nor(P-(a+[.03,0,-.03]));V,F,C=tira(P,O,.088,VI,OR,.010);pon('CintaTitulo',V,F,C,'cuero',B);G=[]
    for i,r in((9,.062),(3,.036)):
        p=P[i]+O[i]*.010;R=base(O[i]);V,F,_=torno(p,[(r,-.004),(r,.006),(r*.86,.012),(r*.80,.006),(r*.45,.008),(0,.020)],R,24);k=np.repeat(np.arange(6),24);C=np.tile(hx(OR),(len(V),1));C[k==3]=hx(RO);G.append((V,F,C))
        if r>.05:
            for j in range(12): t=2*pi*j/12;G.append((*bola(p+(R[:,0]*cos(t)+R[:,1]*sin(t))*r*.92+O[i]*.010,.0062,6,9),CR))
            u=V3(0,0,1)-O[i]*O[i][2];u=nor(u);G.append((*aro(p+O[i]*.018+u*.012,np.stack([nor(np.cross(u,O[i])),u,O[i]],1),.0145,.0052,18,7),CR));w=np.cross(u,O[i]);v=Vol(p-.05,p+.05,.0040);v.mas(v.caja(p+O[i]*.018-u*.012,(.019,.0145,.009),.002,np.stack([w,u,O[i]],1)));V,F=v.malla(1);G.append((V,F,CR))
    pon('PlacasTitulo',*une(G),'metal',B,imp=1.5)
PARTES=[llave,titulo]
PEGA=.03
