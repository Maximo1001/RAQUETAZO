from kit import *
# Piedra Antes que Nada: es un monte con vecinos. Molino que gira al viento, geoda abierta en la espalda y una cabra que vive arriba.
TOPE=5200;CARISMA={'cab':1.30,'baja':.030,'pecho':[1.36,1.26],'tripa':[1.14,1.12],'cadera':1.14,'brazo':1.40,'mano':1.45,'pierna':1.22,'pie':1.28}
PI=pal('#2e2c44','#54506e','#87839c','#b8b4c4','#e8e4ec')
def geoda(col):
    c=bk(0,.70,.055);v=Vol(c+[-.25,-.10,-.26],c+[.25,.22,.26],.0066);v.mas(v.ell(c,(.215,.120,.215)));v.menos(v.ell(c+[0,.155,0],(.158,.120,.158)),.012);v.D=v.D+(.012*ruido(v.P,22,3)+.008*ruido(v.P,48,1)).astype(np.float32);V,F=v.malla();N=nrm(V,F);C=sombra(V,N,PI,14);r=np.hypot(V[:,0]-c[0],V[:,2]-c[2]);C[(r<.150)&(V[:,1]>c[1]+.0)]=hx('#4a2a8c');C[(np.abs(r-.158)<.012)&(V[:,1]>c[1]+.03)]=hx('#ffd86a');C=mix(C,hx('#5a9a3c'),np.clip(N[:,2]*2-1+.4*ruido(V,16,5),0,1)*(r>.16));pon('Geoda',V,F,C,'cuerno',ESP,imp=1.3);G=[];q=rs(3)
    for i in range(20):
        a=2*pi*q.rand();R=.135*np.sqrt(q.rand());p=c+V3(cos(a)*R,.036,sin(a)*R);d=nor(V3(cos(a)*-R*2.5+(q.rand()-.5)*.5,1,sin(a)*-R*2.5+(q.rand()-.5)*.5));l=.055+.060*q.rand()*(1.3-R/.135);w=.011+.009*q.rand();V,F=tub([p,p+d*l*.72,p+d*l],[w,w,.001],6);G.append((V,F,mix(hx(['#7a3ad8','#a85af0','#d08aff','#5a8af8'][i%4]),hx('#f4dcff'),np.repeat([0,.35,1],6))))
    pon('Cristales',*une(G),'gema',ESP,imp=1.3);pon('NucleoGeoda',*bola(c+[0,.050,0],(.060,.012,.060),8,16),'#e8b0ff','luz',ESP)
def molino(col):
    a=hue('upperarm01.L',0)+V3(.030,-.010,.165);B={'upperarm01.L':.6,'shoulder01.L':.4};G=[torno(a,[(.050,-.030),(.046,.0),(.034,.095),(.038,.098)],m=18,cols=['#b8b4c4','#f4ecdc','#fff8ec','#fff8ec']),torno(a,[(.042,.098),(.030,.122),(0,.142)],m=18,cols=['#d8443c','#b8302c','#8a1c20'])];G+=lamina([(-.012,-.03),(.012,-.03),(.012,.0),(0,.010),(-.012,.0)],a+[0,-.046,.018],FRONTAL,.004,'#6a4020');e=a+V3(0,-.050,.086);G.append((*tub([a+[0,-.02,.086],e+[0,-.008,0]],.0075,8),'#6a4020'))
    for i in range(4):
        t=.4+pi/2*i;d=V3(cos(t),0,sin(t));n=V3(-sin(t),0,cos(t));G.append((*tub([e,e+d*.105],.0042,6),'#6a4020'));G+=lamina([(.020,0),(.102,0),(.102,.030),(.020,.030)],e-[0,.004,0],np.stack([d,n,V3(0,-1,0)],1),.0024,'#fff4dc','#c89858',.0028)
    pon('Molino',*une(G),'cuerno',B,imp=1.5)
def cabra(col):
    a=hue('upperarm01.R',0)+V3(-.030,.0,.150);B={'upperarm01.R':.6,'shoulder01.R':.4};R=rot(0,0,-22);X=lambda x,y,z:a+R@V3(x,y,z);v=Vol(a-.12,a+.14,.0042);v.mas(v.ell(X(0,.012,.048),(.028,.046,.026),R));v.mas(v.tubo([X(0,-.024,.056),X(0,-.044,.090)],[.019,.016]),.015);v.mas(v.tubo([X(0,-.040,.096),X(0,-.074,.086)],[.0185,.0110]),.01);v.mas(v.tubo([X(0,.052,.056),X(0,.070,.074)],[.010,.005]),.01)
    for x in(-.015,.015):
        for y in(-.018,.040): v.mas(v.tubo([X(x,y,.036),X(x,y,-.006)],[.0095,.0070]),.006)
    V,F=v.malla();N=nrm(V,F);C=mix(hx('#c8bcd0'),hx('#ffffff'),np.clip(N[:,2]*.6+.6,0,1));u=(V-a)@R;C[u[:,2]<.004]=hx('#3a2a30');G=[(V,F,C)]
    for s in(1,-1): G.append((*tub(spl([X(s*.009,-.036,.110),X(s*.014,-.022,.136),X(s*.018,.004,.142)],9),lambda t:.0062*(1-t)+.001,7),'#a8804a'));G.append((*tub([X(s*.016,-.034,.098),X(s*.040,-.030,.094)],[.007,.003],7),'#e8d8dc'));G.append((*bola(X(s*.0155,-.050,.098),.0042,6,8),'#181020'))
    G.append((*tub([X(0,-.066,.078),X(0,-.066,.056)],[.007,.001],6),'#e8d8dc'));pon('Cabra',*une(G),'pelo',B,imp=1.4)
PARTES=[geoda,molino,cabra]
