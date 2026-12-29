from kit import *
# Barre Primero: balancin con dos cubos de agua que se menean, y un monito que le roba la fruta.
TOPE=14000;CARISMA={'cab':1.16,'mano':1.16,'pie':1.16}
MA,AG,A2,CR,RO='#a8743a','#4ab8f0','#d8f8ff','#fff0d0','#d8402c'
def balancin(col):
    c=bk(0,.98,.060)+V3(0,0,.035);P=[c+V3(-.56+1.12*t,0,-.055*(2*t-1)**2+.02) for t in np.linspace(0,1,34)];V,F=tub(P,lambda t:.0195-.006*abs(2*t-1),10);G=[(V,F,mix(hx('#c89048'),hx('#f0cc80'),np.clip(nrm(V,F)[:,2]*.6+.4,0,1)))]+[(*aro(P[i],base(V3(1,0,0)),.0200,.0045,14,6),'#8a5c28') for i in(4,9,14,19,24,29)];pon('Balancin',*une(G),'cuerno',ESP,imp=1.2)
    for s,n in((1,'L'),(-1,'R')):
        e=P[-2 if s>0 else 1];W=cadena('cub'+n,'spine01',[e,e+[0,0,-.16],e+[0,0,-.36],e+[0,0,-.56]],r=.08,g=9,k=5,kf=.35,d=.95,c=0);p=e+[0,0,-.47];V,F,_=torno(p,[(0,-.085),(.062,-.085),(.068,-.078),(.084,.045),(.088,.048),(.080,.048),(.074,.026),(0,.026)],m=28);k=np.repeat(np.arange(8),28);q=np.tile(np.arange(28),8);C=np.where((q%4<3)[:,None],hx(MA),hx('#7a5026'));C[k>=6]=hx(AG);G=[(V,F,C)];pon('CuboAgua.'+n,*une(G),'cuerno',W,imp=1.3);G=[(*aro(p+[0,0,z],np.eye(3),r,.0062,26,6),'#8a94b0') for z,r in((-.05,.0745),(.022,.0835))]+[(*tub([e,p+[x*.080,0,.046]],.0040,5),CR) for x in(1,-1)]+[(*bola(e+[0,0,-.012],.0125,8,11),RO)];pon('AtadoCubo.'+n,*une(G),'metal',W);pon('AguaCubo.'+n,*une([(*aro(p+[.01,0,.030],np.eye(3),.038,.0036,18,5),A2)]+[(*bola(p+V3(cos(a)*.085,sin(a)*.085,.075+.02*sin(3*a)),(.0085,.0085,.0125),7,9),A2) for a in(.5,2.1,3.9,5.2)]),'gema',W)
def mono(col):
    a=hue('upperarm01.R',0)+V3(-.010,.010,.118);B={'upperarm01.R':.6,'shoulder01.R':.4};v=Vol(a-.12,a+.14,.0042);v.mas(v.ell(a+[0,.004,-.010],(.034,.032,.040)));v.mas(v.ell(a+[0,-.004,.056],(.038,.034,.035)),.012)
    for s in(1,-1): v.mas(v.ell(a+[s*.041,-.0,.058],(.015,.008,.016)),.004);v.mas(v.tubo(spl([a+[s*.028,-.008,.010],a+[s*.044,-.034,-.004],a+[s*.014,-.050,.010]],8),[.0105]*8),.006);v.mas(v.tubo([a+[s*.020,-.008,-.040],a+[s*.034,-.046,-.040]],[.015,.012]),.008)
    v.mas(v.tubo(spl([a+[0,.030,-.030],a+[-.03,.070,-.02],a+[-.04,.074,.05],a+[-.015,.066,.075]],12),[.0085]*12),.004);V,F=v.malla();N=nrm(V,F);q=V-a;C=mix(hx('#6a4028'),hx('#c08850'),np.clip(N[:,2]*.6+.5,0,1));C[(np.hypot(q[:,0],(q[:,2]-.049)*1.1)<.027)&(q[:,1]<-.018)&(q[:,2]>.02)]=hx('#ffdcb0');C[(np.abs(q[:,0])>.036)&(q[:,1]<-.002)&(q[:,2]>.04)]=hx('#ffc0a0');G=[(V,F,C)]
    for s in(1,-1): G.append((*bola(a+[s*.0125,-.0365,.060],(.0052,.0040,.0068),7,10),'#140c10'))
    G.append((*tub(spl([a+[-.009,-.0375,.040],a+[0,-.040,.035],a+[.009,-.0375,.040]],7),.0024,5),'#5a2c20'));p=a+[0,-.060,.016];G+=[(*bola(p,(.0215,.0200,.0205),10,14),'#ff8a5a'),pluma(p+[0,0,.018],nor(V3(.7,-.2,.6)),V3(0,-1,.3),.030,.010,'#3a9a48','#8ad05a',None,.01,6)];pon('Monito',*une(G),'pelo',B,imp=1.6)
PARTES=[balancin,mono]
