from kit import *
# Todo a un Cobre: letrero luminoso con cerdito-hucha, iman de monedas y globos de saldo.
TOPE=11000;CARISMA={'cab':1.16,'mano':1.18,'pie':1.18}
OR,RO,AZ,RS,VE,NE='#ffc83a','#e03a34','#2a7ad8','#ff9ab8','#3ac86a','#241c2c'
def globos(col):
    b=bk(-.14,.95,.10)+V3(0,0,.12);G=[];H=[];W=cadena('glob','spine01',[b,b+[-.03,.03,.16],b+[-.06,.05,.32]],r=.05,g=-3,k=8,d=.94,c=0) if 0 else ESP
    for x,z,cc in((-.10,.40,RO),(.03,.47,AZ),(-.20,.29,OR),(-.02,.34,VE)): p=b+V3(x,.04,z);V,F=bola(p,(.066,.066,.080),14,20);q=V-p;G.append((V,F,cc));G.append((*bola(p+[-.024,-.050,.030],(.012,.006,.017),7,10),'#ffffff'));G.append((*tub([p-[0,0,.078],p-[0,0,.092]],[.0045,.0120],8),cc));H.append((*tub(spl([p-[0,0,.09],p*.5+b*.5+[.01,0,-.02],b],10),.0024,4),'#fff4dc'))
    pon('Globos',*une(G),'gema',ESP,imp=1.3);pon('HilosGlobo',*une(H),'tela',ESP)
def cerdito(col):
    a=hue('upperarm01.L',0)+V3(.020,-.010,.102);B={'upperarm01.L':.6,'shoulder01.L':.4};R=rot(0,0,24);X=lambda x,y,z:a+R@V3(x,y,z);v=Vol(a-.10,a+.10,.0040);v.mas(v.ell(a,(.042,.052,.038),R));v.mas(v.ell(X(0,-.046,.012),(.027,.024,.025),R),.012);v.mas(v.tubo([X(0,-.064,.010),X(0,-.080,.010)],[.0135,.0135]),.004)
    for s in(1,-1):
        for y in(-.024,.026): v.mas(v.tubo([X(s*.022,y,-.02),X(s*.024,y,-.046)],[.0115,.0100]),.006)
    V,F=v.malla();N=nrm(V,F);C=mix(hx('#d85a88'),hx('#ffc4d8'),np.clip(N[:,2]*.6+.6,0,1));G=[(V,F,C),(*tub([X(-.0,.010,.030),X(0,-.012,.030)],[.0020,.0020],5),NE),(*tub([X(0,-.004,.028),X(0,.004,.062)],[.0001,.0001],3),OR)]
    for s in(1,-1): G+=[(*tub([X(s*.016,-.040,.032),X(s*.026,-.050,.056)],[.0105,.0015],6),RS),(*bola(X(s*.0165,-.062,.022),.0042,6,8),NE),(*bola(X(s*.0055,-.0815,.010),.0030,5,7),'#a83060')]
    c=X(0,.004,.056);G.append((*tub([c-R[:,0]*.0035,c+R[:,0]*.0035],[.0215,.0215],16),OR));G.append((*tub(spl([X(0,.050,.012),X(.010,.066,.022),X(-.004,.070,.012),X(.004,.078,.020)],10),.0034,5),RS));pon('Hucha',*une(G),'coraza',B,imp=1.5)
def iman(col):
    y,zc,L=medidas();p=V3(-.250,y+.02,zc-.070);W=cadena('iman','pelvis',[p+[.02,0,.11],p+[0,0,.03],p+[0,0,-.10]],r=.05,g=8,k=9,d=.88,c=64);c=p+[0,0,-.01];P=[c+V3(cos(t)*.044,0,sin(t)*.044) for t in np.linspace(0,pi,16)];P=[P[0]-[0,0,.055]]+P+[P[-1]-[0,0,.055]];G=[(*tub(P,.0165,10),RO)]+[(*tub([q-[0,0,.012],q+[0,0,.014]],[.0180,.0180],10),'#d8dcec') for q in(P[0],P[-1])];r=rs(2)
    for i in range(9): q=c+V3((-1)**i*.044+(r.rand()-.5)*.03,(r.rand()-.5)*.03,-.074-.012*r.rand());d=nor(r.randn(3));G.append((*tub([q-d*.0028,q+d*.0028],[.0150,.0150],11),OR))
    G.append((*tub([c+[0,0,.05],p+[.02,0,.11]],.0045,6),'#c89858'));pon('Iman',*une(G),'metal',W,imp=1.3)
PARTES=[globos,cerdito,iman]
