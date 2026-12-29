from kit import *
# La Dama del Arrecife: una vieira gigante de nacar le hace de trono, con perlas y dos medusas que la siguen.
TOPE=15000;CARISMA={'cab':1.10,'mano':1.05,'pie':1.05}
def concha(col):
    k=hue('head',0);c=V3(0,k[1]+.185,k[2]-.190);G=[];n=15;R=np.stack([V3(1,0,0),nor(V3(0,.30,1)),nor(V3(0,-1,.30))],1)
    def f(u,v):
        a=radians(-98+196*u);q=abs(sin(u*pi*n));r=(.055+.480*v**.9)*(1+.055*(1-q)*0+.05*q*(v>.85)*(v-.85)/.15);p=c+R[:,0]*sin(a)*r+R[:,1]*cos(a)*r*1.04+R[:,2]*(-.050*v+.110*v*v*(.4+.6*sin(a)**2)+.018*q*v);return p
    V,F,u,v,ca=malla2(f,n*8+1,26,.011)
    if (nrm(V,F)[:(n*8+1)*26]@R[:,2]).mean()<0: V,F,u,v,ca=malla2(f,n*8+1,26,-.011);F=[q[::-1] for q in F]
    q=np.abs(np.sin(u*pi*n));C=mix(hx('#ff8aa8'),hx('#ffe0d8'),np.clip(q*1.1-.1,0,1));C=mix(C,hx('#ffd27a'),np.clip(.5+.5*np.sin(v*34),0,1)*.35);C=mix(C,hx('#d8486c'),np.clip((.22-q)*5,0,1)*.8);C[(v>.955)]=hx('#ffd86a');C[ca==1]=mix(hx('#5ac8c4'),hx('#ffb0c4'),np.clip(v+.2*np.sin(u*60),0,1))[ca==1];pon('Vieira',V,F,C,'coraza',{'spine01':1},imp=1.6)
    P=[(*bola(np.array(f(t,1.0))+R[:,2]*.004,0.0165 if i%2==0 else .0110,8,12),'#fff6f0') for i,t in enumerate(np.linspace(.01,.99,31))];pon('PerlasVieira',*une(P),'gema',{'spine01':1});G=[(*torno(c+R[:,2]*.02,[(.0,.030),(.042,.020),(.050,.0),(.038,-.016)],np.stack([R[:,0],R[:,1],R[:,2]],1),22,'#ffd86a'),) if 0 else torno(c+R[:,2]*.005,[(.050,-.012),(.056,.0),(.040,.022),(0,.030)],R,22,'#ffd86a')];pon('Charnela',*une(G),'metal',{'spine01':1})
    r=rs(4);G=[]   # corales y anemonas creciendo en el borde
    for t in(.10,.16,.84,.90,.5):
        b=np.array(f(t,.93));d=nor(b-c)
        for j in range(4): e=nor(d+V3(r.rand()-.5,0,r.rand()-.3)*.9);l=.055+.055*r.rand();G.append((*tub(spl([b,b+e*l*.6,b+nor(e+d*.5)*l],7),lambda q:.0145*(1-.45*q),8),['#ff5a7a','#ff9a5a','#5ae0d0'][j%3]));G.append((*bola(b+nor(e+d*.5)*l,.0085,6,9),'#ffe8d0'))
    pon('CoralesVieira',*une(G),'coraza',{'spine01':1})
def medusas(col):
    y,zc,L=medidas()
    for i,(p,k,cA,cB) in enumerate(((V3(-.330,y+.140,zc+L*1.30),1.,'#a890ff','#e8dcff'),(V3(.350,y+.120,zc+L*.92),.78,'#ff9ad0','#ffe4f4'))):
        W=cadena(f'medu{i}','spine02',[V3(0,y+.12,zc+L*1.0),p+[0,0,.05*k],p+[0,0,-.05*k],p+[0,0,-.17*k]],r=.05,g=-1.2,k=2.2,kf=.8,d=.94,c=0);pr=[(0,.066),(.032,.060),(.056,.040),(.066,.010),(.068,-.012),(.060,-.018),(.052,.000),(.030,.026),(0,.034)];V,F,C=torno(p,[(a*k,b*k) for a,b in pr],m=26,cols=[cB,cB,cA,cA,cB,cA,cB,cB,cB]);G=[(V,F,C)]
        for j in range(9): a=2*pi*j/9;q=p+V3(cos(a),sin(a),0)*.050*k;l=(.13+.05*(j%3))*k;G.append((*tub(spl([q+[0,0,-.008],q+V3(cos(a)*.012,sin(a)*.012,-l*.4),q+V3(-cos(a)*.010,sin(a)*.010,-l*.75),q+V3(cos(a)*.010,0,-l)],12),lambda t:.0048*k*(1-.6*t),6),[cA,cB][j%2]))
        for j in range(3): a=2*pi*j/3;q=p+V3(cos(a),sin(a),0)*.016*k;G.append((*tub(spl([q,q+[.008,0,-.05*k],q+[-.010,0,-.11*k]],9),lambda t:.011*k*(1-.7*t),7),cB))
        pon(f'Medusa{i}',*une(G),'luz',W)
PARTES=[concha]
