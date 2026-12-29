from kit import *
# Lobo... morsa de mar: el timon de su barco hundido a la espalda, helado, y una gaviota no: un cubo de pescado del que asoma la cena.
QUITA=OJOS;TOPE=15000;CARISMA={'cab':1.42,'ojo':1.0,'baja':.022,'pecho':[1.28,1.22],'tripa':[1.30,1.30],'cadera':1.08,'brazo':1.22,'mano':1.30,'pierna':1.10,'pie':1.24}
MA=pal('#2e180e','#5c321a','#905428','#c08044','#ecb878');OR,HI,AZ,RO='#f0b83c','#d8f4ff','#7ac8f0','#d83c34'
def cara(col):
    Q=mirada(('#fff4e0','#e8c8a0'),('#6ac8f0','#1c4a7c'),'#0e1424',(17,46),0,pal('#4a2a24','#7a4a3c','#a86c54','#cf9474','#f0c4a4'),(.10,.0),(2,2),-.44,'#4a2a24',1.0,.36,-.02)
    for s,n in((1,'L'),(-1,'R')):
        c,r=Q[n];G=[];q=rs(3+s)
        for i in range(9): t=i/8;p=c+V3(s*r*(-1.0+2.6*t),-r*(1.05-.9*t),r*(1.10+.55*sin(pi*t*.9)));d=nor(V3(s*(.45+.6*t),-.35,.30-.7*t));G.append(pluma(p-d*r*.3,d,nor(V3(0,-1,.4)),r*(1.15+.4*q.rand()),r*.26,'#b8d8f0','#ffffff',None,r*.10,7))
        pon('CejaHielo.'+n,*une(G),'pelo','head','par' if 0 else None)
def timon(col):
    c=bk(0,.60,.100);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1)@rot(0,0,11);G=[(*tub([c+(R[:,0]*cos(t)+R[:,1]*sin(t))*.196 for t in np.linspace(0,2*pi,49)],.0270,10,cap=False,up=(0,1,0)),'#905428')];K=[(*tub([c+(R[:,0]*cos(t)+R[:,1]*sin(t))*q for t in np.linspace(0,2*pi,49)],.0080,7,cap=False),OR) for q in(.170,.222)]
    for i in range(8):
        t=2*pi*i/8;x=R[:,0]*cos(t)+R[:,1]*sin(t);V,F,_=torno(c,[(.016,.05),(.013,.10),(.018,.13),(.013,.17),(.014,.225),(.019,.245),(.013,.262),(.022,.300),(.017,.330),(0,.338)],base(x),12);G.append((V,F,'#a8683a'))
    pon('Timon',*une(G),'cuerno',ESP,imp=1.5);K+=[torno(c,[(0,-.03),(.062,-.026),(.066,.0),(.056,.026),(.030,.032),(.026,.044),(0,.050)],R,26,cols=[OR]*7)];pon('HerrajeTimon',*une(K),'metal',ESP);G=[];q=rs(4)
    for i in range(15):
        t=pi+pi*(i+.5)/15;p=c+(R[:,0]*cos(t)+R[:,1]*sin(t))*.205;l=.05+.085*q.rand();G.append((*tub([p+[0,0,.012],p-[0,0,l*.45],p-[0,0,l]],[.0125,.0085,.0008],7),[HI,AZ][i%2]))
    pon('Carambanos',*une(G),'gema',ESP);G=[]
    for i in range(8): t=.35+2.4*i/7;p=c+(R[:,0]*cos(t)+R[:,1]*sin(t))*.200+[0,0,.026];G.append((*bola(p,(.040,.036,.018),8,12),'#ffffff' if i%2 else '#dceaff'))
    pon('NieveTimon',*une(G),'pelo',ESP)
def cubo(col):
    y,zc,L=medidas();p=V3(.262,y+.030,zc-.050);W=cadena('cubo','pelvis',[p+[-.03,0,.13],p+[0,0,.05],p+[0,0,-.09]],r=.07,g=7,k=9,kf=.45,d=.88,c=64);V,F,_=torno(p,[(0,-.085),(.050,-.085),(.054,-.080),(.068,.028),(.072,.030),(.064,.030),(.058,.010),(0,.008)],m=24);k=np.repeat(np.arange(8),24);C=np.where((np.sin(np.arctan2(V[:,1]-p[1],V[:,0]-p[0])*12)>0)[:,None],hx('#a8683a'),hx('#8a5028'));C[k>=6]=hx('#5cb0d8');G=[(V,F,C)];pon('Cubo',*une(G),'cuerno',W);G=[(*aro(p+[0,0,z],np.eye(3),r,.0055,24,6),'#8a94b0') for z,r in((-.055,.0590),(.008,.0675))]+[(*tub(spl([p+[-.068,0,.026],p+[-.045,0,.10],p+[0,0,.125],p+[.045,0,.10],p+[.068,0,.026]],14),.0052,6),'#8a94b0')];pon('AsaCubo',*une(G),'metal',W);G=[]
    for i,(dx,dy,a,cc) in enumerate(((-.022,-.020,-14,'#6ab8e0'),(.026,-.012,16,'#ff9a5a'),(.0,.024,4,'#8ad0c0'))):
        R=rot(0,a,i*40);q=p+V3(dx,dy,.012);G.append((*tub([q,q+R@V3(0,0,.040),q+R@V3(0,0,.062)],[.0170,.0140,.0070],10),cc));G+=lamina([(0,.0),(.034,.040),(0,.026),(-.034,.040)],q+R@V3(0,0,.056),np.stack([R[:,0],R[:,2],-R[:,1]],1),.004,cc,'#ffffff',.003)
    pon('Pescado',*une(G),'coraza',W,imp=1.3)
PARTES=[cara,timon,cubo]
