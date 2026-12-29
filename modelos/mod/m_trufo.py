from kit import *
# Al Punto: lleva la olla al fuego a la espalda, con el guiso burbujeando, y una ristra de ajos y chorizos.
QUITA=OJOS;TOPE=14000;CARISMA={'cab':1.26,'baja':.022,'pecho':[1.18,1.14],'tripa':[1.26,1.26],'brazo':1.14,'mano':1.24,'pie':1.18}
RO,OR,VE,CR,CU='#d83a30','#f0b83c','#3a9a48','#fff2d8','#d8743a'
def cara(col): Q=mirada(('#fff8e8','#f4d8b8'),('#8ac84a','#2c5a24'),'#120c10',(21,56),0,pal('#4a2014','#6a3020','#8a4a30','#b4704c','#d89a70'),(.80,.70),(10,4),-.74,'#4a2014',1.0,.36,-.02)
def olla(col):
    c=bk(0,.44,.180);r=.190;V,F,_=torno(c,[(0,-.165),(r*.80,-.160),(r*.96,-.120),(r,-.03),(r,.090),(r*1.07,.098),(r*1.07,.114),(r*.95,.114),(r*.93,.070),(0,.066)],m=44);N=nrm(V,F);k=np.repeat(np.arange(10),44);C=sombra(V,N,pal('#5a2414','#9a4824','#d8783c','#ffac68','#ffe0b4'),10);C[(k==5)|(k==6)]=hx('#ffd8a0');C[k>=8]=hx('#e88a2c');pon('Olla',V,F,C,'metal',ESP,imp=1.4);G=[]
    for s in(1,-1): G.append((*tub(spl([c+[s*r*.98,.03,.06],c+[s*(r+.05),.03,.07],c+[s*(r+.05),-.03,.07],c+[s*r*.98,-.03,.06]],14),.0120,8),OR))
    G+= [(*bola(c+V3(cos(t)*r*1.0,sin(t)*r*1.0,-.055),.0095,6,9),OR) for t in np.linspace(0,2*pi,19)[:-1]];pon('AsasOlla',*une(G),'metal',ESP);t=c+[0,0,.075];G=[]
    for x,y,k in((-.09,.05,0),(.07,.08,1),(.10,-.03,2),(-.03,.11,3),(-.12,-.05,1),(.0,.0,4),(.03,-.10,0)):
        p=t+V3(x,y,.008)
        if k==0: G+=[(*tub([p+[-.03,0,.0],p+[.04,.01,.055]],[.0190,.006],10),'#ff7a1c')]+[(*tub([p+[-.03,0,0],p+[-.055,.01*(j-1),-.0+.02*j]],[.006,.003],5),VE) for j in range(3)]
        elif k==1: G+=[(*bola(p+[0,0,.012],(.036,.036,.028),12,16),'#f8f0e0'),(*bola(p+[0,0,.030],(.040,.040,.020),10,16),'#a8683c')]
        elif k==2: G+=[(*bola(p+[0,0,.010],(.034,.034,.030),12,16),RO)]+[pluma(p+[0,0,.038],nor(V3(cos(a),sin(a),.2)),V3(0,0,1),.026,.007,VE,'#8ad05a',None,.02,5) for a in np.linspace(0,2*pi,6)[:-1]]
        elif k==3: G+=[(*bola(p+[.02*cos(a),.02*sin(a),.02+.014*(a>4)],(.024,.024,.022),9,12),VE) for a in(0,1.6,3.1,4.7)]
        else: G+=[(*tub(spl([p+[0,0,-.02],p+[.02,.01,.09],p+[.075,.02,.20]],12),.0095,8),'#d8dcec'),(*tub(spl([p+[.075,.02,.20],p+[.10,.02,.235],p+[.085,.02,.25]],8),.0080,7),'#d8dcec')]
    pon('Verduras',*une(G),'coraza',ESP,imp=1.4);r_=rs(2);pon('Burbujas',*une([(*bola(t+V3((r_.rand()-.5)*.28,(r_.rand()-.5)*.28,.0),.011+.010*r_.rand(),8,11),'#ffb85a') for i in range(16)]),'coraza',ESP);pon('VaporOlla',*une(nube(t+[-.02,.02,.20],(.060,.050,.085),9,.042,5,('#d8d0e0','#ffffff'))),'pelo',ESP);pon('FuegoOlla',*une([g for i in range(7) for g in llama(c+V3(cos(.9*i)*.10,sin(.9*i)*.10,-.215),.085,.026,s=i)]),'luz',ESP);pon('CorreasOlla',*une(correas_esp('#5a2c18',.13,.018)),'cuero',ESP)
def ristra(col):
    y,zc,L=medidas();e=V3(-.215,y-.03,zc+.010);P=spl([e,e+[-.03,-.01,-.09],e+[-.03,.0,-.20],e+[-.01,.01,-.30]],20);W=cadena('rist','pelvis',P[[0,6,12,19]],r=.03,g=8,k=7,d=.9);G=[(*tub(P,.0050,6),'#d8c08a')]
    for i in range(7):
        p=P[2+int(i*2.6)]+V3((-1)**i*.022,-.008,0)
        if i%3<2: G+=[(*bola(p,(.0235,.0220,.0225),9,14),CR),(*tub([p+[0,0,.016],p+[-(-1)**i*.012,0,.040]],[.0085,.0030],7),'#e8d8b0')]
        else: G+=[(*tub(spl([p+[-.03,0,.012],p+[0,-.006,-.012],p+[.03,0,.012]],9),lambda t:.0150*sin(pi*(.16+.68*t))**.5,9),'#b83428')]
    pon('Ristra',*une(G),'cuerno',W,imp=1.2)
PARTES=[cara,olla,ristra]
PEGA=.06
