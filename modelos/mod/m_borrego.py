from kit import *
# Pastor de Nubes: acaba de esquilar una tormenta y la lleva puesta. Tijeras gigantes y un corderito de nube que no se le despega.
TOPE=16000;CARISMA={'cab':1.36,'baja':.030,'pecho':[1.34,1.24],'tripa':[1.12,1.10],'brazo':1.38,'mano':1.42,'pierna':1.2,'pie':1.25}
OR,ON='#f0b83c','#9c6420'
def tormenta(col):
    y,zc,L=medidas();G=nube(bk(0,1.10,.055),(.235,.075,.090),17,.090,3,('#5a68b0','#e8ecff'))+nube(bk(0,.66,.075),(.150,.045,.120),9,.080,5,('#46509a','#c8d0f8'));pon('Tormenta',*une(G),'pelo',{'spine01':.8,'spine02':.2},imp=1.5)
    for s,n in((1,'L'),(-1,'R')): a=hue('upperarm01.'+n,0);pon('NubeHombro.'+n,*une(nube(a+V3(s*.035,.0,.045),(.070,.065,.040),8,.062,8+s,('#6a78c0','#ffffff'))),'pelo',{'upperarm01.'+n:.7,'shoulder01.'+n:.3},imp=1.2)
    pon('Rayos',*une(rayo(bk(-.13,.42,.150),TRASERO,.075)+rayo(bk(.10,.36,.150),TRASERO,.095)+rayo(bk(.24,.80,.09),TRASERO,.055)),'luz',{'spine02':1});G=[]
    r=rs(4)
    for i in range(9): p=bk((r.rand()-.5)*.34,.22-.16*r.rand(),.12+.05*r.rand());G.append((*tub([p+[0,0,.016],p,p-[0,0,.012]],[.0010,.0085,.0050],8),'#7ad0ff'))
    pon('Lluvia',*une(G),'gema',{'spine03':1})
def tijeras(col):
    c=bk(.02,.52,.190);d=nor(V3(-.62,0,1));G=[]
    for s in(1,-1):
        e=nor(d+V3(s*.16,0,0));o=V3(0,.008*s,0);sd=nor(np.cross(e,(0,1,0)))*s;P=[c+o+e*.02,c+o+e*.20,c+o+e*.44];V,F=tub(P,lambda t:.040*(1-t)**.7+.002,8,up=(0,1,0),forma=lambda q:(.16,1.));G.append((V,F,'#c8d4ea' if s>0 else '#98a8c8'));h=c+o-e*.10;G.append((*tub([c+o+e*.03,h],[.020,.015],9),OR));G.append((*aro(h-e*.055-sd*.010,np.stack([e,sd,V3(0,1,0)],1),.048,.0135,26,9,ab=(1.25,.85)),OR if s>0 else ON))
    G.append((*bola(c+[0,.014,0],(.022,.012,.022),9,14),ON));pon('Tijeras',*une(G),'metal',ESP,imp=1.2)
def cordero(col):
    a=hue('upperarm01.L',0)+V3(.050,-.030,.120);B={'upperarm01.L':.6,'shoulder01.L':.4};G=nube(a,(.040,.045,.026),11,.034,2,('#b0bcf0','#ffffff'));h=a+V3(.010,-.070,.030);G.append((*bola(h,(.028,.030,.028),10,15),'#5a3a4a'));G+=nube(h+[0,.010,.024],(.020,.014,.008),5,.014,6,('#c8d0f8','#ffffff'))
    for s in(1,-1): G.append((*tub([h+[s*.022,.004,.010],h+[s*.046,.006,.002]],[.010,.006],8),'#5a3a4a'));G.append((*bola(h+[s*.012,-.027,.006],.0062,6,9),'#fff8e8'));G.append((*bola(h+[s*.012,-.0320,.005],.0034,5,7),'#181020'))
    G.append((*bola(h+[0,-.030,-.006],(.0065,.004,.0045),6,8),'#ff9ab0'));pon('CorderoNube',*une(G),'pelo',B,imp=1.3)
PARTES=[tormenta,tijeras,cordero]
