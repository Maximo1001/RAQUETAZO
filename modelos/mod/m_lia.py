from kit import *
# Trapecio Mayor: lleva la pista de circo a la espalda. Aro de estrellas con banderines, pertiga de equilibrio y capa de carpa.
TOPE=16000;CARISMA={'cab':1.12,'mano':1.12,'pie':1.25}
RO,AZ,CR,OR,ON='#e8383c','#2c5ad8','#fff4dc','#ffc83c','#b87818'
def aroEstrella(col):
    o=CFG['O'];c=V3(0,hue('spine01',0)[1]+.190,o[2]+.02);r=.335;n=96;G=[];A=np.linspace(0,2*pi,n+1);V,F=tub([c+V3(sin(a)*r,0,cos(a)*r) for a in A],.0185,10,cap=False);k=np.repeat(np.arange(n+1),10);G.append((V,F,np.where(((k//4)%2==0)[:,None],hx(RO),hx(CR))))
    pon('AroCirco',*une(G),'coraza',{'spine01':1},imp=1.4);G=[]
    for i in range(12):
        a=2*pi*i/12
        if abs(((a+pi)%(2*pi))-pi)>2.3: continue
        p=c+V3(sin(a)*(r+.052),0,cos(a)*(r+.052));k=.040 if i%2==0 else .026;st=[(sin(t+a)*(k if j%2==0 else k*.45),cos(t+a)*(k if j%2==0 else k*.45)) for j,t in enumerate(np.linspace(0,2*pi,11)[:-1])];G+=lamina(st,p,FRONTAL,.009,OR,'#fff0b0',.0035)
    pon('EstrellasAro',*une(G),'metal',{'spine01':1});G=[];L=[]
    for i in range(9):   # banderines dentro del aro
        t=(i+.5)/9;a=radians(-78+156*t);p=c+V3(sin(a)*r*.93,0,cos(a)*r*.55+.09);G+=lamina([(-.030,0),(.030,0),(0,-.072)],p,FRONTAL,.004,[RO,AZ,OR,'#38b070'][i%4],None);L.append(p)
    pon('Banderines',*une(G),'tela',{'spine01':1});pon('CuerdaBand',*tub(spl([c+V3(-.330,0,.05)]+L+[c+V3(.330,0,.05)],40),.0042,6),CR,'tela',{'spine01':1})
def pertiga(col):
    c=bk(0,.40,.085);d=nor(V3(1,0,.13));P=[c+d*t for t in np.linspace(-.52,.52,40)];V,F=tub(P,.0125,10);k=np.repeat(np.arange(40),10);G=[(V,F,np.where(((k//3)%2==0)[:,None],hx(AZ),hx(CR)))]
    for s in(1,-1):
        e=c+d*s*.52;V,F=bola(e,.046,14,20);u=np.arctan2(V[:,2]-e[2],V[:,1]-e[1]);G.append((V,F,np.where((np.sin(u*3)>0)[:,None],hx(RO),hx(OR))));G.append((*aro(c+d*s*.47,base(d),.017,.0062,16,7),OR))
        for j in range(3): q=e+V3(0,0,-.044);L=spl([q,q+[s*.012*(j-1),.012,-.06],q+[s*.02*(j-1),.03,-.13]],9);G.append((*tub(L,.0062,6),[RO,OR,AZ][j]))
    pon('Pertiga',*une(G),'coraza',{'spine03':.6,'spine04':.4},imp=1.2)
def carpa(col):
    y,zc,L=medidas()
    def f(u,v): a=radians(98+164*u);w=(.004+.022*v)*sin(u*pi*12)*min(1,v*3);r=.150+.22*v**1.1;on=.030*abs(sin(u*pi*6))*(v>.9)*(v-.9)*10;return V3(sin(a)*(r+w)*1.15,y+.02-cos(a)*(r*.92+w),zc+L*1.10-(.62-on)*v)
    def fc(u,v,ca,V): C=np.where((np.floor(u*12)%2==0)[:,None],hx(RO),hx(CR));C=bandas(v,((.93,1.1,OR),(.0,.05,OR)),C);C[ca==1]=hx(AZ);return C
    capa('carp',f,(.08,.28,.5,.72,.92),97,24,fc,seg=4,n='Carpa')
PARTES=[aroEstrella,pertiga,carpa]
