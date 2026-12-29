from kit import *
# Detective del clima: farol de niebla en la cadera, paraguas a la espalda y su propia nubecilla.
TOPE=9000;CARISMA={'cab':1.09,'mano':1.08,'pie':1.08}
AZ,A2,OR,NE,CI='#2c4a7a','#5a86c0','#e8b04a','#1c2438','#c0f0ff'
def paraguas(col):
    d=nor(V3(.55,.06,.83));c=bk(-.02,.60,.075);R=base(d);P=[c+d*t for t in np.linspace(-.30,.26,22)];V,F=tub(P,lambda t:.0085+.040*sin(pi*min(1,t*.95+.05))**.7*(1-.35*t),16);a=np.arctan2((V-c)@R[:,1],(V-c)@R[:,0])+((V-c)@d)*9;C=np.where((np.sin(a*4)>0)[:,None],hx(AZ),hx(A2));e=P[-1];G=[(V,F,C),(*tub([P[0],P[0]-d*.05],[.006,.0025],7),OR),(*tub([e,e+d*.13],.0085,8),'#7a4a28'),(*tub(spl([e+d*.13,e+d*.19,e+d*.20+R[:,0]*.045,e+d*.15+R[:,0]*.055],12),.0105,8),'#7a4a28'),(*aro(c+d*.02,R,.036,.0055,20,6),OR)];pon('Paraguas',*une(G),'tela',ESP,imp=1.4)
def nubecita(col):
    a=hue('upperarm01.L',0)+V3(.04,.01,.15);pon('NubeNiebla',*une(nube(a,(.075,.045,.030),10,.042,2,('#8aa4c8','#ffffff'))),'pelo',{'upperarm01.L':.5,'shoulder01.L':.5},imp=1.3);pon('GotasNiebla',*une([(*bola(a+V3(-.05+.033*i,-.01*(i%2),-.075-.018*(i%2)),(.0065,.0065,.0115),7,9),'#5ac8f0') for i in range(4)]),'gema',{'upperarm01.L':.5,'shoulder01.L':.5})
PARTES=[paraguas,nubecita]
PEGA=.05
