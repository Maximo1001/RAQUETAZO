from kit import *
# La Herrera: fragua portatil a la espalda con chimenea encendida y un martillo mas grande que ella.
TOPE=15000;CARISMA={'cab':1.12,'brazo':1.10,'mano':1.18,'pie':1.24,'pecho':[1.05,1.05]}
HI,H2,H3,OR,ON,MA='#2c3044','#4a5270','#8a94b4','#f0a83c','#a85a1c','#6a3a20'
def fragua(col):
    c=bk(-.02,.62,.095);G=[torno(c,[(.092,-.150),(.104,-.140),(.108,-.04),(.112,.06),(.098,.115),(.050,.150),(.042,.160)],m=26,cols=[HI,H2,HI,H2,HI,H2,HI])]
    for z,r in((-.140,.108),(.0,.114),(.108,.102)): G.append((*aro(c+[0,0,z],np.eye(3),r,.0100,32,8),ON))
    for z in(-.140,.0,.108):
        for i in range(12): a=2*pi*i/12;G.append((*bola(c+V3(cos(a)*(.122 if z<.1 else .112),sin(a)*(.122 if z<.1 else .112),z),.0072,6,8),OR))
    q=c+V3(.030,.0,.155);G.append((*tub(spl([q,q+[.0,.0,.06],q+[.035,.010,.12],q+[.04,.012,.20]],16),.0300,14),H2));e=q+V3(.04,.012,.20);G.append(torno(e,[(.030,-.012),(.044,-.004),(.046,.018),(.034,.020)],m=18,cols=[ON,OR,OR,ON]));pon('Fragua',*une(G),'metal',ESP,imp=1.3)
    b=c+V3(0,.106,-.045);G=[(*tub([b+V3(cos(t)*.056,.002,sin(t)*.044) for t in np.linspace(0,2*pi,29)],.0125,8,cap=False),OR)]+[(*tub([b+V3(x,.004,-.040*sq(x/.056)),b+V3(x,.004,.040*sq(x/.056))],.0068,7),HI) for x in(-.030,0,.030)];pon('BocaFragua',*une(G),'metal',ESP);pon('Ascuas',*une([(*bola(b-[0,.010,0],(.054,.012,.042),10,18),'#ff7a1c'),(*bola(b-[0,.004,.012],(.036,.010,.022),8,14),'#ffd84a')]+llama(e+[0,0,.012],.150,.030,s=1,inc=(.25,.15))+llama(b+[0,.006,-.02],.050,.016,s=2)),'luz',ESP);pon('CorreasFr',*une(correas_esp(MA,.115,.015)),'cuero',ESP)
def martillo(col):
    c=bk(.0,.42,.245);d=nor(V3(.64,.0,.80));P=[c+d*t for t in np.linspace(-.42,.30,24)];V,F=tub(P,lambda t:.0165,11);k=np.repeat(np.arange(24),11);C=np.tile(hx(MA),(len(V),1));C[(k<9)&(k%2==0)]=hx('#c8402c');G=[(V,F,C),(*bola(c-d*.425,.024,8,12),OR)];h=c+d*.330;X=nor(np.cross(d,(0,1,0)));R=np.stack([X,V3(0,1,0),d],1);v=Vol(h-.20,h+.20,.0062);v.mas(v.caja(h,(.120,.056,.062),.012,R));v.mas(v.caja(h+X*.128,(.018,.066,.074),.010,R),.004);v.mas(v.caja(h-X*.128,(.018,.066,.074),.010,R),.004);V,F=v.malla();N=nrm(V,F);u=(V-h)@R;C=sombra(V,N,pal(HI,'#3c4460','#6a7494','#aab4d0','#f0f4ff'),18);C[np.abs(np.abs(u[:,0])-.086)<.010]=hx(OR);C=mix(C,hx('#ff6a1c'),np.clip((u[:,0]-.110)*28,0,1)*.9);G.append((V,F,C));pon('MartilloGigante',*une(G),'metal',{'spine03':.6,'spine02':.4},imp=1.4);pon('RunaMartillo',*une(rayo(h+V3(0,.060,0),np.stack([-X,d,V3(0,1,0)],1),.034,'#ffd84a','#ff7a1c')),'luz',{'spine03':.6,'spine02':.4})
PARTES=[fragua,martillo]
