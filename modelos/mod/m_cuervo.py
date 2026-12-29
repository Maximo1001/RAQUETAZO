from kit import *
# Coleccionista de brillos: jaula-farol con un fuego fatuo preso y un baston-perchero con todo lo que ha "encontrado".
TOPE=13000;CARISMA={'cab':1.42,'ojo':1.1,'baja':.012,'pecho':1.03,'tripa':1.0,'brazo':1.05,'mano':1.15,'pie':1.10}
NE,VI,OR,ON,CI,RO='#17122a','#5c36a8','#f0c04a','#9c6a24','#6af0ff','#d8303c'
def jaula(col):
    b=bk(-.085,.30,.085);t=bk(-.140,1.0,.110)+V3(0,0,.36);P=spl([b,(b+t)/2+[0,.012,0],t,t+V3(-.045,.02,.055),t+V3(-.120,.02,.045),t+V3(-.140,.02,-.010)],40);G=[(*tub(P,lambda q:.0125*(1-.35*q),9),'#4a2c4a'),(*bola(b,.0190,8,12),OR)];
    for q in(.18,.40,.60): i=int(q*39);G.append((*aro(P[i],base(nor(P[i+1]-P[i-1])),.0140,.0052,16,6),OR))
    pon('Cayado',*une(G),'cuerno',ESP,imp=1.2);e=P[-1];W=cadena('jaul','spine02',[e,e+[0,0,-.06],e+[0,0,-.16],e+[0,0,-.27]],r=.05,g=9,k=6,kf=.35,d=.93,c=0);c=e+V3(0,0,-.175);G=[(*tub([e,e+[0,0,-.070]],.0042,6),OR),torno(c+[0,0,.105],[(.0,.008),(.016,.0),(.052,-.030),(.070,-.040),(.066,-.048)],m=22,cols=[OR,OR,VI,OR,ON]),torno(c+[0,0,-.080],[(.0,-.020),(.040,-.016),(.070,.0),(.066,.010),(0,.010)],m=22,cols=[ON,ON,OR,OR,NE])]
    for i in range(12): a=2*pi*i/12;x=V3(cos(a),sin(a),0);G.append((*tub(spl([c+x*.064+[0,0,-.074],c+x*.072+[0,0,-.01],c+x*.066+[0,0,.062]],8),.0040,6),OR))
    pon('Jaula',*une(G),'metal',W,imp=1.5);pon('FuegoFatuo',*une(llama(c+[0,0,-.050],.115,.030,('#4a7af0',CI,'#f0ffff'),2)),'luz',W,imp=1.3);pon('OjosFatuo',*une([(*bola(c+V3(s*.011,-.026,-.018),(.0052,.004,.0085),7,10),NE) for s in(1,-1)]),'ojo',W)
def botin(col):
    y,zc,L=medidas();G=[];A=[]   # cadena de brillos robados cruzada a la cintura
    for i in range(9):
        a=radians(-78+19.5*i);p=V3(sin(a)*.222,y-cos(a)*.198,zc-.012-.030*cos(a*1.1));G.append((*aro(p+[0,0,.022],base(V3(cos(a),sin(a),0)),.0105,.0032,12,5),OR));o=nor(V3(sin(a),-cos(a),0));R=np.stack([nor(np.cross((0,0,1),o)),V3(0,0,1),o],1);k=i%5
        if k==0: G+=[(*tub([p+[0,0,.012],p-[0,0,.040]],[.0042,.0032],7),'#d8dcf0'),(*bola(p-[0,0,.052],(.012,.006,.016),8,12),'#d8dcf0')]
        elif k==1: G+=[(*aro(p,R,.0135,.0046,16,6),OR),(*tub([p-[0,0,.014],p-[0,0,.052]],.0046,7),OR),(*tub([p-[0,0,.046],p-[0,0,.046]+R[:,0]*.016],.0042,6),OR)]
        elif k==2: G.append((*tub([p-o*.004-[0,0,.016],p+o*.004-[0,0,.016]],[.0220,.0220],16),'#f4f0e0'));G.append((*aro(p+o*.003-[0,0,.016],R,.0220,.0048,18,6),OR))
        elif k==3: G.append((*bola(p-[0,0,.018],(.017,.012,.020),4,6),RO))
        else: G+=[(*tub([p+[0,0,.010],p-[0,0,.030]],[.0036,.0036],6),'#d8dcf0')]+[(*tub([p-[0,0,.030]+R[:,0]*x_,p-[0,0,.056]+R[:,0]*x_],.0026,5),'#d8dcf0') for x_ in(-.007,0,.007)]
    pon('Brillos',*une(G),'metal',{'root':1},imp=1.3)
PARTES=[jaula,botin]
