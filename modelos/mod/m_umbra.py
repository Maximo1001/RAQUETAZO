from kit import *
# Ladrona de sombras: mirada de gata que ya sabe la combinacion, portal de neon a la espalda y el saco del botin rebosando.
QUITA=OJOS;TOPE=15000;CARISMA={'cab':1.40,'ojo':1.0,'baja':.012,'pecho':1.03,'tripa':1.0,'brazo':1.06,'mano':1.16,'pie':1.12}
NE,VI,V2,CI,RS,OR='#100c22','#4a2a9c','#8a5af0','#3af0d8','#ff4ab8','#ffc83c'
def cara(col):
    P=pal('#1a1038','#3a2078','#5c36a8','#8456d8','#b48cff');Q=mirada(('#f8ff9a','#c8e83a'),('#fff04a','#7ac81c'),'#0c0818',(17,50),1,P,(.24,.24),(16,16),-.52,'#100a20',1.22,.42,-.02)
    for s,n in((1,'L'),(-1,'R')):
        c,r=Q[n];G=[(*tub(spl([c+[-s*r*.95,-r*.75,-r*.35],c+[s*r*.3,-r*1.05,r*.50],c+[s*r*1.2,-r*.35,r*.55],c+[s*r*1.95,r*.65,r*1.10]],16),lambda t:r*.15*(.35+t)*(1-t)**.35+.0006,8),'#100a20')];pon('Rabillo.'+n,*une(G),'cuero','head','par' if 0 else None);G=[]
        for i in range(3): q=c+V3(s*r*(1.15+.22*i),-r*(.40-.35*i),r*(.62+.12*i));G.append((*tub(spl([q,q+[s*r*.22,-r*.18,r*.28],q+[s*r*.55,-r*.10,r*.62]],7),lambda t:r*.060*(1-t)+.0004,6),'#100a20'))
        pon('Pestanas.'+n,*une(G),'cuero','head')
def portal(col):
    c=bk(0,.62,.095);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1);pr=[(0,-.03),(.120,-.03),(.176,-.020),(.186,.0),(.178,.024),(.150,.028),(.144,.004),(0,.0)];V,F,_=torno(c,pr,R,40);k=np.repeat(np.arange(8),40);C=np.tile(hx('#2a1e50'),(len(V),1));C[k==4]=hx(V2);C[k==5]=hx(VI);pon('AroPortal',V,F,C,'metal',ESP,imp=1.1);G=[]
    for j in range(3):
        for q,(cc,w) in enumerate(((CI,.017),(V2,.026),(RS,.012))): a=2*pi*j/3+q*.62;P=[c+R[:,2]*(.008+.004*q)+(R[:,0]*cos(a+t*4.4)+R[:,1]*sin(a+t*4.4))*(.138*(1-t)**.85+.004) for t in np.linspace(0,1,26)];G.append((*tub(P,lambda t:w*(1-t)**.6+.001,8,up=tuple(R[:,2]),forma=lambda q:(.35,1)),cc))
    G.append((*bola(c+R[:,2]*.016,(.017,.010,.017),8,12),'#ffffff'));pon('RemolinoPortal',*une(G),'luz',ESP,imp=1.5);G=[]
    for i in range(12): t=2*pi*i/12;x=R[:,0]*cos(t)+R[:,1]*sin(t);G.append((*tub([c+x*.168+R[:,2]*.026,c+x*.182+R[:,2]*.020],.0072,7),CI if i%3 else OR))
    pon('PilotosPortal',*une(G),'luz',ESP);G=[]
    for s in(1,-1):   # garfios plegables que asoman como patas
        for q in(1,-1): x=nor(V3(s*.92,.10,q*.62));p=c+x*.172;e=p+x*.10+V3(0,.045,0);f=e+nor(V3(s*.25,-.1,q))*.115;G+=[(*tub([p,e],[.0125,.0095],9),'#3a2c6c'),(*bola(e,.0155,8,12),OR),(*tub([e,f],[.0095,.0070],9),'#3a2c6c'),(*tub(spl([f,f+V3(s*.02,-.01,q*.022),f+V3(-s*.012,-.03,q*.046)],8),lambda t:.0095*(1-t)+.0007,8),CI)]
    pon('GarfiosPortal',*une(G),'metal',ESP,imp=1.3)
def saco(col):
    y,zc,L=medidas();p=V3(.228,y+.045,zc-.020);W=cadena('boti','pelvis',[p+[-.02,0,.12],p+[0,0,.06],p+[0,0,-.09]],r=.06,g=7,k=8,kf=.45,d=.88,c=64);v=Vol(p-.14,p+.14,.0052);v.mas(v.ell(p+[0,0,-.020],(.068,.062,.072)));v.mas(v.tubo([p+[0,0,.030],p+[0,0,.068]],[.034,.044]),.02);v.menos(v.ell(p+[0,0,.076],(.034,.034,.020)),.006);V,F=v.malla();N=nrm(V,F);t=np.arctan2(V[:,1]-p[1],V[:,0]-p[0]);V=V+N*(.0035*np.sin(t*9)*(V[:,2]>p[2]))[:,None];C=sombra(V,N,pal('#160e30','#2c1e5c','#48349a','#6e54d0','#a890ff'),24);C[np.abs(V[:,2]-p[2]-.038)<.0075]=hx(OR);q=V-p;C[(np.hypot(q[:,0],q[:,2]+.022)<.030)&(q[:,1]<0)]=hx(CI);C[(np.hypot(q[:,0],q[:,2]+.022)<.019)&(q[:,1]<0)]=hx('#160e30');pon('SacoBotin',V,F,C,'tela',W,imp=1.3);r=rs(2);G=[]
    for i in range(9): q=p+V3((r.rand()-.5)*.056,(r.rand()-.5)*.056,.066+.018*r.rand());G.append((*tub([q-[0,.0045,0],q+[0,.0045,0]],[.0165,.0165],12),OR) if i%2 else (*bola(q,(.0125,.0125,.0145),4,6),[RS,CI,'#ff5a4a'][i%3]))
    pon('Joyas',*une(G),'gema',W)
PARTES=[cara,portal,saco]
