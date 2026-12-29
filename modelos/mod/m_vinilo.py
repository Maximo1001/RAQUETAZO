from kit import *
# Cara B: dos platos de DJ que giran como alas, bola de espejos al hombro y ecualizador en la espalda.
TOPE=13000;CARISMA={'cab':1.14,'mano':1.18,'pie':1.20}
NE,N2,NA,CI,RS,CR,AM='#141428','#3a3c64','#ff8a2a','#3ae8f0','#ff4aa0','#fff0d8','#ffe04a'
def platos(col):
    for s,n,cc,c2 in((1,'L',NA,CR),(-1,'R',CI,RS)):
        c=bk(s*.215,.95,.110)+V3(0,0,.06);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1)@rot(-6,s*16,0);r=.205;pr=[(0,-.010)]+[(r*(.30+.70*j/11),-.010-.0022*(j%2)) for j in range(12)]+[(r*1.01,.0)]+[(r*(1-.70*j/11),.010+.0022*(j%2)) for j in range(12)]+[(0,.012)];nu=44;V,F,_=torno(c,pr,R,nu);k=np.repeat(np.arange(len(pr)),nu);a=np.tile(np.arange(nu),len(pr))*2*pi/nu;C=np.where((k%2>0)[:,None],hx(NE),hx('#26284a'));b=np.abs(np.sin(a+.6))>.93;C[b&(k>0)]=hx(N2);g=np.isin(k,(0,1,len(pr)-1,len(pr)-2));C[g]=hx(cc);pon('Disco.'+n,V,F,C,'coraza',ESP,imp=1.4);G=[]
        for e in(1,-1): q=c+R[:,2]*e*.012;G+=[(*tub([q,q+R[:,2]*e*.006],[r*.29,r*.28],26),cc),(*tub([q+R[:,2]*e*.006,q+R[:,2]*e*.010],[r*.16,r*.15],20),c2),(*tub([q,q+R[:,2]*e*.018],[.010,.008],9),'#d8dcec')]
        pon('Galleta.'+n,*une(G),'coraza',ESP,imp=1.1);pon('AroLuz.'+n,*tub([c+(R[:,0]*cos(t)+R[:,1]*sin(t))*r*1.045 for t in np.linspace(0,2*pi,57)],.0070,7,cap=False),cc,'luz',ESP);pon('SoporteDisco.'+n,*une([(*tub([bk(s*.08,.80,.03),c-R[:,2]*.015],.0165,10),'#a8acc8')]),'metal',ESP)
def espejos(col):
    a=hue('upperarm01.L',0)+V3(.030,-.010,.155);B={'upperarm01.L':.6,'shoulder01.L':.4};nu,nv,r=18,11,.066;V=[];F=[];C=[];rr=rs(4)
    for j in range(nv):
        for i in range(nu):
            t0,t1=pi*(j+.06)/nv,pi*(j+.94)/nv;p0,p1=2*pi*(i+.06)/nu,2*pi*(i+.94)/nu;k=len(V);V+=[a+r*V3(sin(t)*cos(p),sin(t)*sin(p),cos(t)) for t,p in((t0,p0),(t1,p0),(t1,p1),(t0,p1))];F.append((k,k+1,k+2,k+3));C+=[hx(['#ffffff','#c8d4f0','#8a98c8',CI,RS,'#e8f0ff'][rr.choice(6,p=[.25,.27,.2,.09,.08,.11])])]*4
    pon('BolaEspejos',np.array(V),F,np.array(C),'metal',B,imp=2.2,liso=False);pon('AlmaBola',*une([(*bola(a,r*.975,12,18),N2),(*tub([a+[0,0,r*.95],a+[0,0,r+.022]],[.012,.010],10),'#a8acc8'),(*tub([a-[0,0,r*.9],a-[0,0,r+.03]],[.010,.022],10),NE)]),'metal',B)
def ecu(col):
    c=bk(0,.30,.060);G=[];K=[];v=Vol(c-.24,c+.24,.0065);v.mas(v.caja(c,(.150,.030,.095),.012));V,F=v.malla(1);C=np.tile(hx(NE),(len(V),1));C[np.abs(V[:,2]-c[2])>.086]=hx(NA);pon('CajaEcu',V,F,C,'coraza',ESP)
    for i in range(9):
        h=int(2+5*abs(sin(i*1.3+.5)))
        for j in range(h): p=c+V3(-.120+.030*i,.032,-.068+.023*j);G+=lamina([(-.0115,-.008),(.0115,-.008),(.0115,.008),(-.0115,.008)],p,TRASERO,.004,CI if j<3 else AM if j<5 else RS)
    pon('BarrasEcu',*une(G),'luz',ESP,imp=1.2)
PARTES=[platos,espejos,ecu]
PEGA=.04
