from kit import *
# Sheriff de las Dunas: guitarron con rosetas a la espalda y una lechucita de los cactus que vive en su hombro.
QUITA=OJOS;TOPE=14000;CARISMA={'cab':1.18,'mano':1.20,'pie':1.20,'baja':.010}
MA=pal('#3a1c0e','#7a3c18','#b8682c','#e89c4c','#ffd08a');OR,RO,TU,CR,NE='#f4c04a','#e03c4a','#2ab8b0','#fff0cc','#1c1220'
def cara(col): Q=mirada(('#fff8dc','#f0d898'),('#ffb83a','#8a3c14'),'#140c10',(17,46),0,pal('#1c4a24','#2c6e30','#48963c','#74be58','#a8e48a'),(.40,.30),(8,4),-.62,'#1c4a24',1.0,.36,-.02)
def guitarron(col):
    c=bk(0,.46,.140);R=rot(0,-26,0);X=lambda x,y,z:c+R@V3(x,y,z);v=Vol(c-[.34,.12,.34],c+[.34,.14,.36],.0068);v.mas(v.ell(X(0,0,-.095),(.182,.066,.150),R));v.mas(v.ell(X(0,0,.105),(.130,.060,.115),R),.05);w=(v.P-c)@R;D=np.abs(w[...,1])-.052;q=.02;v.D=np.maximum(v.D,D.reshape(v.D.shape).astype(np.float32));v.menos(v.tubo([X(0,.03,.045),X(0,.10,.045)],[.050,.050]),.003);V,F=v.malla();N=nrm(V,F);u=(V-c)@R;C=sombra(V,N,pal('#4a1410','#8a2418','#c84428','#f07840','#ffb878'),12);tapa=u[:,1]>.046;C[tapa]=hx('#f0b464');C[tapa&(np.sin(u[:,0]*230)>.75)]=hx('#d89848');h=np.hypot(u[:,0],u[:,2]-.045);C[(h<.072)&tapa]=hx(TU);C[(h<.066)&tapa&(np.sin(np.arctan2(u[:,2]-.045,u[:,0])*16)>0)]=hx(CR);C[(h<.051)]=hx('#2a1010');C[np.abs(np.abs(u[:,1])-.052)<.0065]=hx(CR);pon('Guitarron',V,F,C,'coraza',ESP,imp=1.6);G=[(*tub([X(0,.030,.19),X(0,.030,.50)],[.027,.022],10,up=tuple(R[:,1]),forma=lambda q:(1.1,.7)),MA[1])];v=0;Q=[];T=[(-.036,.50),(.036,.50),(.044,.60),(.020,.625),(0,.61),(-.020,.625),(-.044,.60)];G+=lamina([(x,z) for x,z in T],X(0,.024,0),np.stack([R[:,0],R[:,2],R[:,1]],1),.0125,'#8a2418',OR,.004)
    for i in range(6): x=-.0125+.005*i;Q.append((*tub([X(x*1.5,.062,-.115),X(x,.052,.52)],.0016,4),'#fff8e8'));s=1 if i%2 else -1;Q.append((*tub([X(s*.040,.024,.525+.032*(i//2)),X(s*.066,.024,.525+.032*(i//2))],[.0048,.0085],7),OR))
    for i in range(7): Q.append((*tub([X(-.022,.050,.23+.040*i),X(.022,.050,.23+.040*i)],.0026,5),OR))
    G.append((*tub([X(-.060,.055,-.115),X(.060,.055,-.115)],[.0100,.0100],7),MA[0]));pon('MastilGuit',*une(G),'cuerno',ESP);pon('CuerdasGuit',*une(Q),'metal',ESP);G=[]
    for p in(X(-.115,.056,-.115),X(.115,.056,-.115)): R2=base(R[:,1]);G+=[pluma(p,nor(R2[:,0]*cos(t)+R2[:,1]*sin(t)+R[:,1]*.3),R[:,1],.036,.015,RO,'#ff9ab0',None,.01,6) for t in np.linspace(0,2*pi,8)[:-1]]+[(*bola(p+R[:,1]*.006,.0085,7,10),OR)]
    pon('FloresGuit',*une(G),'tela',ESP)
def lechuza(col):
    a=hue('upperarm01.R',0)+V3(-.010,-.010,.125);B={'upperarm01.R':.6,'shoulder01.R':.4};v=Vol(a-.09,a+.11,.0040);v.mas(v.ell(a,(.038,.034,.046)));v.mas(v.ell(a+[0,-.004,.044],(.038,.032,.030)),.02);V,F=v.malla();N=nrm(V,F);q=V-a;C=sombra(V,N,pal('#4a2c1c','#7a4a2c','#b07848','#d8a874','#f8dcb0'),24);C[(np.sin(q[:,0]*200)*np.sin(q[:,2]*170)>.45)&(q[:,1]<0)&(q[:,2]<.02)]=hx(CR)
    for s in(1,-1): C[(np.hypot(q[:,0]-s*.017,q[:,2]-.048)<.0185)&(q[:,1]<0)]=hx(CR)
    G=[(V,F,C),(*tub([a+[0,-.034,.044],a+[0,-.049,.034]],[.0072,.0006],7),OR)]
    for s in(1,-1): G+=[(*bola(a+[s*.017,-.0325,.049],(.0115,.0060,.0115),9,13),'#ffd83a'),(*bola(a+[s*.017,-.0375,.049],(.0062,.0040,.0062),7,10),NE),pluma(a+[s*.036,.0,.018],nor(V3(s*.15,.25,-1)),V3(s,0,.1),.060,.017,'#7a4a2c','#d8a874',None,.01,7),(*tub([a+[s*.016,-.010,.066],a+[s*.034,-.014,.092]],[.0075,.0010],6),'#7a4a2c'),(*tub(spl([a+[s*.004,-.036,.060],a+[s*.016,-.040,.064],a+[s*.030,-.034,.072]],7),.0032,5),NE)]
    pon('Lechuza',*une(G),'pelo',B,imp=1.5)
PARTES=[cara,guitarron,lechuza]
