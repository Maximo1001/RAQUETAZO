from kit import *
# Se Me Derrite: sombrilla de playa clavada a la espalda para no derretirse y un ventilador que no da abasto.
QUITA=OJOS;TOPE=14000;CARISMA={'cab':1.22,'mano':1.20,'pie':1.18}
RS,CR,AZ,AM,NE='#ff5a9c','#fff6ea','#3ab8f0','#ffd23a','#2a1c38'
def cara(col): Q=mirada(('#ffffff','#ffdcec'),('#5ae0ff','#1c5ac8'),'#141030',(25,58),0,pal('#a82c64','#d84488','#ff6aac','#ff9ac8','#ffd0e4'),(.62,.56),(8,4),-.70,'#8a1c50',1.08,.40)
def sombrilla(col):
    b=bk(.12,.20,.110);d=nor(V3(.10,-.10,1));t=b+d*1.36;G=[(*tub([b,t+d*.06],.0125,10),CR),(*bola(t+d*.07,.0215,10,14),AM)]+[(*tub([b+d*q,b+d*(q+.05)],.0132,10),RS) for q in(.1,.3,.5,.7,.9)];pon('PaloSombrilla',*une(G),'coraza',ESP);R=base(d);nu,nv=48,11;r=.40;V=[]
    for j in range(nv):
        q=j/(nv-1)
        for i in range(nu): a=2*pi*i/nu;f=1-.05*abs(cos(a*4))**6*q;V.append(t+R@V3(cos(a)*r*q*f,sin(a)*r*q*f,-.17*q**1.9-.018*abs(sin(a*4))*q**6))
    V=np.array(V);m=len(V);F=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)];a=np.tile(np.arange(nu),nv);C=np.array([hx(q) for q in(RS,CR,AZ,CR,AM,CR,RS,CR)])[(a//6)%8];C[(nv-1)*nu:]=hx(CR);V2=V-d*.008;pon('Sombrilla',np.vstack([V,V2]),[q[::-1] for q in F]+[tuple(x+m for x in q) for q in F],np.vstack([C,C*.82]),'tela',ESP,imp=1.7);G=[]
    for i in range(24): a=2*pi*(i+.5)/24;p=t+R@V3(cos(a)*r*.97,sin(a)*r*.97,-.178);G.append((*bola(p-[0,0,.012],(.0125,.0125,.016),7,10),AM if i%2 else CR))
    for i in range(8): a=2*pi*i/8;G.append((*tub([t-d*.02,t+R@V3(cos(a)*r*.95,sin(a)*r*.95,-.165)],.0040,5),'#c8d0e8'))
    pon('FlecosSombrilla',*une(G),'tela',ESP)
def ventilador(col):
    a=hue('upperarm01.R',0)+V3(-.040,-.030,.120);B={'upperarm01.R':.6,'shoulder01.R':.4};n=nor(V3(.75,-.62,.10));R=base(n);G=[(*aro(a,R,.066,.0062,30,8),AZ),(*aro(a+n*.024,R,.052,.0040,26,6),CR),(*aro(a-n*.024,R,.052,.0040,26,6),CR),(*tub([a-n*.045,a-n*.010],[.024,.026],14),AZ),(*bola(a+n*.022,.0125,9,12),AM),(*tub([a-[0,0,.064],a-[0,0,.115]],[.0105,.0155],10),AZ)]
    for i in range(12): t=2*pi*i/12;x=R[:,0]*cos(t)+R[:,1]*sin(t);G.append((*tub(spl([a+x*.014+n*.028,a+x*.048+n*.024,a+x*.066,a+x*.048-n*.024],10),.0022,5),CR))
    for i in range(4): t=pi/2*i;x=R[:,0]*cos(t)+R[:,1]*sin(t);y=-R[:,0]*sin(t)+R[:,1]*cos(t);G.append(pluma(a+x*.008,nor(x+y*.35),nor(n+y*.4),.052,.019,RS,'#ffb0d4',None,.01,7))
    pon('Ventilador',*une(G),'coraza',B,imp=1.4)
PARTES=[cara,sombrilla,ventilador]
