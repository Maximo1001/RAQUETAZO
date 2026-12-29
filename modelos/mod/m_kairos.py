from kit import *
# El maestro sin ojos: reloj de arena enorme a la espalda, donde cae arena de luz, y campanillas para oir el viento.
TOPE=12000;CARISMA={'cab':1.14,'mano':1.14,'pie':1.12}
MA=pal('#2e1a10','#5e381c','#94602e','#c8944c','#f4cc88');OR,AR,VI='#f0c04a','#ffd86a','#d8f0f8'
def reloj(col):
    c=bk(0,.60,.150);h=.250;G=[]
    for z in(-h,h): G.append(torno(c+[0,0,z],[(0,-.022),(.150,-.022),(.162,-.010),(.162,.010),(.150,.022),(0,.022)],m=32,cols=[MA[1],MA[2],OR,OR,MA[3],MA[2]]))
    for i in range(4): a=pi/4+pi/2*i;p=c+V3(cos(a)*.132,sin(a)*.132,0);G.append((*tub([p+[0,0,-h+.02+2*(h-.02)*t] for t in np.linspace(0,1,30)],lambda t:.0135+.0055*sin(t*pi*7),10),MA[3]))
    pon('MarcoReloj',*une(G),'cuerno',ESP,imp=1.5);z=np.linspace(-1,1,29);r=.012+.100*np.abs(z)**.75*np.clip((1-np.abs(z)**6),0,1)**.5+.0;K=[]
    for a in np.linspace(0,2*pi,11)[:-1]: K.append((*tub([c+V3(cos(a)*q,sin(a)*q,t*(h-.024)) for t,q in zip(z,r)],.0034,5),VI))
    for t in(-.62,.62,0): q=np.interp(t,z,r);K.append((*aro(c+[0,0,t*(h-.024)],np.eye(3),q+.002,.0042 if t else .0095,24,6),OR if t==0 else VI))
    pon('VidrioReloj',*une(K),'gema',ESP);S=[torno(c,[(0,-h+.026),(.094,-h+.030),(.100,-.170),(.060,-.115),(.0,-.085)],m=22,cols=['#e8a83c',AR,AR,'#fff0a8','#fff8d0']),torno(c,[(0,.020),(.018,.026),(.058,.090),(.066,.110),(0,.100)],m=22,cols=['#fff0a8',AR,AR,'#fff8d0','#e8a83c']),(*tub([c+[0,0,.03],c+[0,0,-.10]],.0050,6),'#fff8d0')];pon('ArenaLuz',*une(S),'luz',ESP,imp=1.3);pon('CorreasReloj',*une(correas_esp('#7a4a28',.13,.017)),'cuero',ESP)
def campanillas(col):
    y,zc,L=medidas();e=V3(-.225,y+.0,zc-.0);W=cadena('camp','pelvis',[e,e+[-.01,0,-.10],e+[-.015,0,-.22]],r=.03,g=8,k=6,d=.92);G=[(*tub([e,e+[-.012,0,-.20]],.0042,6),'#d84a3a')]
    for i in range(4): p=e+V3(-.003*i+(-1)**i*.018,-.01,-.045-.045*i);G+=[torno(p,[(0,.024),(.008,.022),(.0135,.0),(.0190,-.012),(.0185,-.016),(0,-.010)],m=14,cols=[OR]*6),(*bola(p-[0,0,.018],.0052,6,8),'#a8681c')]
    pon('Campanillas',*une(G),'metal',W)
PARTES=[reloj,campanillas]
PEGA=.045
