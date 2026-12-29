from kit import *
# La yaya: cesta de costura con agujas gigantes a la espalda y un gato ovillado.
TOPE=9000;CARISMA={'cab':1.18,'mano':1.12,'pie':1.12}
RO,AZ,AM,MA,CR='#e85a6a','#4a8ad8','#ffc84a','#a8703c','#fff0dc'
def agujas(col):
    c=bk(0,.58,.120);G=[];Q=[];k=.115;Q.append((*bola(c,(k,k*.92,k),16,24),RO))
    for i in range(9): R=rot(38*i,57*i,0);Q.append((*tub([c+R@V3(cos(t),sin(t),0)*[k,k*.92,k]*1.01 for t in np.linspace(0,2*pi,29)],.0070,6,cap=False),['#ff8a96','#c03848'][i%2]))
    for s in(1,-1): d=nor(V3(s*.55,.05,.83));G.append((*tub([c-d*.30,c+d*.32],[.0125,.0105],9),'#e8c890'));G.append((*bola(c+d*.335,.0245,10,14),AM));G.append((*tub([c-d*.30,c-d*.345],[.0125,.0008],8),'#e8c890'))
    pon('OvilloYaya',*une(Q),'tela',ESP,imp=1.5);pon('AgujasYaya',*une(G),'cuerno',ESP);P=spl([c+[.05,.06,-.08],c+[.09,.06,-.24],c+[.02,.06,-.38],c+[.08,.05,-.52]],24);W=cadena('hebr','spine03',P[[2,9,16,23]],r=.02,g=5,k=5,d=.92);pon('HebraYaya',*une([(*tub(P,.0070,6),RO)]),'tela',W)
PARTES=[agujas]
