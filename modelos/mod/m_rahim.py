from kit import *
# Correo del Sol: disco solar ardiendo entre las alas, tubos de papiros urgentes y un halcon de oro en el antebrazo... en el hombro.
TOPE=14000;CARISMA={'cab':1.10,'mano':1.12,'pie':1.12}
OR,ON,LA,TU,RO,CR='#ffc83c','#b06a1c','#1c50b8','#28c8b0','#d83c2c','#fff0c4'
def disco(col):
    c=bk(0,1.0,.100)+V3(0,0,.235);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1);r=.225;V,F,_=torno(c,[(0,-.016),(r*.82,-.016),(r*.94,-.010),(r,.0),(r*.94,.012),(r*.82,.012),(r*.78,.004),(0,.008)],R,48);k=np.repeat(np.arange(8),48);C=np.array([hx(q) for q in('#ff9a2a','#ff9a2a',OR,OR,OR,ON,'#ff8a2a','#ffd85a')])[k];pon('DiscoSolar',V,F,C,'metal',{'spine01':.8,'spine02':.2},imp=1.3);G=[]
    for i in range(20): t=2*pi*i/20;x=R[:,0]*cos(t)+R[:,1]*sin(t);l=.085 if i%2 else .052;G.append((*tub([c+x*(r-.01),c+x*(r+l*.5),c+x*(r+l)],[.0135,.0105,.0006],7,up=(0,1,0),forma=lambda q:(.45,1)),'#ffe88a' if i%2 else '#ff9a2a'))
    pon('RayosDisco',*une(G),'luz',{'spine01':.8,'spine02':.2},imp=1.2);G=[]
    for e in(1,-1):   # ojo del mensajero, por las dos caras
        q=c+[0,e*.012,0];Q=R[:,0]*e
        G+=[(*tub(spl([q+Q*x_+[0,0,z_] for x_,z_ in((-.095,.0),(-.03,.045),(.04,.040),(.100,-.005))],18),.0085,7),LA),(*tub(spl([q+Q*x_+[0,0,z_] for x_,z_ in((-.095,.0),(-.02,-.032),(.05,-.026),(.100,-.005))],18),.0060,7),LA),(*bola(q+[0,0,.006],(.030,.010,.030),10,16),LA),(*tub(spl([q+Q*x_+[0,0,z_] for x_,z_ in((.0,-.036),(-.01,-.075),(-.026,-.105))],9),lambda t:.0085*(1-.5*t),7),TU),(*tub(spl([q+Q*x_+[0,0,z_] for x_,z_ in((.03,-.032),(.055,-.070),(.095,-.080),(.105,-.058),(.090,-.050))],14),lambda t:.0075*(1-.5*t),7),TU)]
    pon('OjoDisco',*une(G),'coraza',{'spine01':.8,'spine02':.2},imp=1.3)
def tubos(col):
    G=[];Q=[]
    for i,(x,a,cc) in enumerate(((-.075,-.34,LA),(-.012,-.16,RO),(.050,.03,TU))):
        d=nor(V3(a,.03,1));p=bk(x,.34,.085+.012*i);P=[p-d*.16,p+d*.15];G.append((*tub(P,.0270,16),cc));Q+=[(*aro(p+d*t,base(d),.0275,.0065,20,7),OR) for t in(-.15,-.02,.13)];Q.append((*bola(P[0],(.026,)*3,8,14),OR));G.append((*tub([P[1]-d*.01,P[1]+d*.055],.0200,14),CR));G.append((*tub([P[1]+d*.055+base(d)@V3(cos(t)*q,sin(t)*q,0) for t,q in zip(np.linspace(0,9,22),np.linspace(.017,.003,22))],.0025,4),ON))
    pon('Papiros',*une(G),'cuero',ESP,imp=1.2);pon('AnillasPapiro',*une(Q),'metal',ESP)
def halcon(col):
    a=hue('upperarm01.R',0)+V3(-.020,-.005,.120);B={'upperarm01.R':.6,'shoulder01.R':.4};v=Vol(a-.11,a+.13,.0040);v.mas(v.ell(a+[0,.006,.0],(.030,.034,.048),rot(18,0,0)));v.mas(v.ell(a+[0,-.012,.058],(.025,.027,.025)),.018);v.mas(v.tubo([a+[0,.020,-.03],a+[0,.045,-.085]],[.020,.012]),.01);V,F=v.malla();N=nrm(V,F);q=V-a;C=sombra(V,N,pal('#4a2a14','#7a4a22','#b07434','#dca858','#fce0a0'),20);C[(q[:,1]<-.018)&(q[:,2]<.045)]=hx(CR);C[(q[:,2]>.066)]=hx('#5a3418');G=[(V,F,C),(*tub(spl([a+[0,-.034,.060],a+[0,-.052,.056],a+[0,-.056,.040]],8),lambda t:.0095*(1-t)+.0006,8),OR)]
    for s in(1,-1): G.append((*bola(a+[s*.020,-.026,.064],.0058,7,10),OR));G.append((*bola(a+[s*.0225,-.029,.064],.0034,6,8),'#140c10'));G+= [pluma(a+[s*.026,.004+.008*i,.026-.006*i],nor(V3(s*.10,.55,-1)),V3(s,0,.1),.085,.013,['#7a4a22','#5a3418','#b07434'][i],CR,None,.01,7) for i in range(3)]
    pon('Halcon',*une(G),'pelo',B,imp=1.4)
PARTES=[disco,tubos,halcon]
