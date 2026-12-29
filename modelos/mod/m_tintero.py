from kit import *
# Brazos de sobra: cofre del tesoro abierto a la espalda, monedas que se le caen y un loro que lo delata.
QUITA=('pupila','brilloP');TOPE=14000;CARISMA={'cab':1.30,'baja':.016,'pecho':[1.16,1.14],'tripa':[1.10,1.10],'mano':1.20,'pie':1.18}
MA=pal('#2e180e','#5c2c18','#8c4c26','#b8743c','#e8ac68');OR,ON,RO,AZ,VE='#ffc83c','#a8681c','#e03a34','#2a8ae0','#3ac86a'
QUITA=()
def cofre(col):
    c=bk(0,.46,.125);R=np.eye(3);v=Vol(c+[-.24,-.13,-.17],c+[.24,.17,.12],.0062);v.mas(v.caja(c+[0,0,-.030],(.195,.092,.105),.014));v.menos(v.caja(c+[0,0,.09],(.168,.068,.07),.008));V,F=v.malla(1);N=nrm(V,F);C=sombra(V,N,MA,16);q=V-c;C=mix(C,MA[0],np.clip(1.2-np.abs(((q[:,2]/.042)%1)-.5)*30,0,1)*0+(np.abs(((q[:,2]/.042)%1)-.5)>.44)*.8);b=(np.abs(np.abs(q[:,0])-.110)<.017)|(q[:,2]>.062)|(np.abs(q[:,0])>.178);C[b]=hx(OR);C[b&(N[:,2]<-.3)]=hx(ON);pon('Cofre',V,F,C,'cuerno',ESP,imp=1.4)
    h=c+V3(0,-.075,.085);Q=rot(-34,0,0);v=Vol(h+[-.23,-.16,-.06],h+[.23,.17,.26],.0062);k=h+Q@V3(0,.020,.085);v.mas(v.tubo([k+[-.195,0,0],k+[.195,0,0]],[.098,.098]));w=(v.P-h)@Q;v.menos(v.tubo([k+[-.170,0,0],k+[.170,0,0]],[.080,.080]));v.D=np.maximum(v.D,(w[:,1]-.045).reshape(v.D.shape)) if v.D.size==len(v.P.reshape(-1,3)) and 0 else v.D
    V,F=v.malla(1);u=(V-h)@Q;C=sombra(V,nrm(V,F),MA,16);b=(np.abs(np.abs(u[:,0])-.110)<.017)|(np.abs(u[:,0])>.178);C[b]=hx(OR);F=[f for f in F if u[list(f),1].mean()<.030+0*u[0,0]];pon('TapaCofre',V,F,C,'cuerno',ESP,imp=1.3);r=rs(5);G=[];J=[]
    for i in range(54):
        a,b=(r.rand()-.5)*.30,(r.rand()-.5)*.12;z=.050+.055*(1-(a/.17)**2)*(1-(b/.09)**2)+.012*r.rand();d=nor(r.randn(3)+[0,0,1.2]);p=c+V3(a,b,z);G.append((*tub([p-d*.0035,p+d*.0035],[.0205,.0205],11),OR if i%3 else '#ffe48a'))
    for i,cc in enumerate((RO,AZ,VE,'#c85af0',RO)): J.append((*bola(c+V3(-.12+.06*i,.02*(-1)**i,.105+.01*(i%2)),(.0215,.0215,.0235),4,6),cc))
    J.append((*tub(spl([c+[.09,.06,.09],c+[.12,.10,.06],c+[.10,.112,-.02],c+[.05,.108,-.06],c+[.02,.10,.02],c+[.0,.05,.10]],40),lambda t:.0078+.0035*np.sin(t*125)**2,7),'#fff4e8'));pon('Tesoro',*une(G),'metal',ESP,imp=1.5);pon('Gemas',*une(J),'gema',ESP,imp=1.2);pon('Cerradura',*une([(*bola(c+[0,.092,.0],(.030,.016,.034),10,14),OR),(*bola(c+[0,.107,.004],(.0075,.004,.0075),7,10),'#1c1018'),(*tub([c+[0,.107,.004],c+[0,.107,-.016]],.0040,6),'#1c1018')]),'metal',ESP);pon('CorreasCofre',*une(correas_esp('#5a2a18',.13,.018)),'cuero',ESP)
def loro(col):
    a=hue('upperarm01.L',0)+V3(.015,-.005,.120);B={'upperarm01.L':.6,'shoulder01.L':.4};v=Vol(a-.13,a+.14,.0040);v.mas(v.ell(a,(.032,.036,.052),rot(14,0,0)));v.mas(v.ell(a+[0,-.014,.062],(.029,.031,.029)),.018);v.mas(v.tubo([a+[0,.022,-.03],a+[0,.045,-.110]],[.018,.008]),.01);V,F=v.malla();N=nrm(V,F);q=V-a;C=mix(hx('#b01c28'),hx('#ff5a4a'),np.clip(N[:,2]*.6+.6,0,1));C[(np.hypot(q[:,0]*1.0,q[:,2]-.066)<.030)&(q[:,1]<-.026)&(np.abs(q[:,0])>.006)]=hx('#fff4e8');C[q[:,2]<-.055]=hx(AZ);G=[(V,F,C),(*tub(spl([a+[0,-.040,.070],a+[0,-.064,.066],a+[0,-.066,.044]],9),lambda t:.0140*(1-t)**.7+.0006,9),'#2a2430')]
    for s in(1,-1): G.append((*bola(a+[s*.0205,-.034,.072],.0062,7,10),'#ffd84a'));G.append((*bola(a+[s*.0225,-.038,.072],.0036,6,8),'#140c10'));G+=[pluma(a+[s*.030,.0+.010*i,.030-.010*i],nor(V3(s*.10,.5,-1)),V3(s,0,.1),.100,.0155,[RO,OR,AZ][i],[OR,VE,'#7ad0ff'][i],None,.01,8) for i in range(3)]
    for i in range(3): G.append(pluma(a+[0,-.008+.008*i,.086],nor(V3(0,.35+.4*i,1)),(1,0,0),.045,.009,OR,'#fff08a',None,.004,6))
    pon('Loro',*une(G),'pelo',B,imp=1.5)
PARTES=[cofre,loro]
