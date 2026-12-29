from kit import *
# Garra del Sol: la piedra del sol a la espalda, con un abanico de quetzal que se abre como un amanecer.
TOPE=17000;CARISMA={'cab':1.10,'mano':1.14,'pie':1.14}
OR,ON,JA,J2,RO,CR='#ffc83c','#a8681c','#22b890','#0e6a5c','#e03a30','#fff0c8'
def sol(col):
    c=bk(0,.96,.110);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1);X=lambda a,q,h:c+R[:,0]*sin(a)*q+R[:,1]*cos(a)*q+R[:,2]*h;G=[]
    for k,(n,l,w,cs,dy) in enumerate(((15,.420,.040,(('#0e6a5c','#22b890'),('#12806a','#3ad8a8')),-.030),(14,.300,.036,(('#c82c28','#ff6a3c'),('#e8882c','#ffd05a')),-.018),(13,.225,.032,(('#1c6ab0','#4ab8f0'),('#22b890','#a0f4d0')),-.008))):
        for i in range(n):
            a=radians(-104+208*i/(n-1));d=R[:,0]*sin(a)+R[:,1]*cos(a);cA,cB=cs[i%2];p=c+d*.13+R[:,2]*(dy+.004*(i%2));G.append(pluma(p,d+R[:,2]*.05,R[:,2],l*(1-.16*abs(a)/1.8),w,cA,cB,[OR,CR,RO][k],.03,11))
            if k==0: q=p+d*l*(1-.16*abs(a)/1.8)*.90;G.append((*bola(q+R[:,2]*.012,(.0165,.006,.0165),8,12),OR));G.append((*bola(q+R[:,2]*.018,(.0085,.004,.0085),7,10),'#1c3a9c'))
    pon('Quetzal',*une(G),'cuerno',{'spine01':.8,'spine02':.2},imp=1.6);pr=[(0,-.022),(.150,-.022),(.162,-.010),(.162,.012),(.150,.020),(.140,.010),(0,.012)];V,F,_=torno(c,pr,R,48);k=np.repeat(np.arange(len(pr)),48);C=np.tile(hx('#b8864a'),(len(V),1));C[(k>=2)&(k<=4)]=hx(OR);pon('PiedraSol',V,F,C,'metal',{'spine01':.8,'spine02':.2});G=[]
    for q,g in((.128,.0062),(.092,.0056),(.052,.0060)): G.append((*tub([X(t,q,.016) for t in np.linspace(0,2*pi,49)],g,7,cap=False),OR))
    for i in range(20): t=2*pi*i/20;p=X(t,.110,.017);G.append((*bola(p,(.0095,.006,.0095),7,10),JA if i%2 else RO))
    for i in range(8): t=2*pi*i/8;d=R[:,0]*sin(t)+R[:,1]*cos(t);G.append((*tub([X(t,.056,.019),X(t,.090,.019)],[.0135,.001],6,up=tuple(R[:,2]),forma=lambda q:(.4,1)),CR if i%2 else RO))
    # cara del sol: ojos y lengua
    G.append((*bola(X(0,0,.014),(.044,.020,.044),12,20),'#e8a03c'));
    for s in(1,-1): G.append((*bola(X(s*1.15,.021,.032),(.0095,.006,.0070),7,10),'#3a1c10'))
    G.append((*tub([X(pi,.010,.032),X(pi,.044,.036)],[.0105,.0070],8),RO));pon('CaraSol',*une(G),'coraza',{'spine01':.8,'spine02':.2},imp=1.5)
def garras(col):
    # brazales de jaguar con zarpas de obsidiana
    for s,n in((1,'L'),(-1,'R')):
        a,b,w,U=ejes(n);d=nor(w-b);R=base(d);o=nor(V3(s*.7,-.3,.6));o=nor(o-d*(o@d));sd=np.cross(d,o);G=[]
        for i in(-1,0,1): p=b+d*np.linalg.norm(w-b)*.80+o*.046+sd*.020*i;G.append((*tub(spl([p-d*.02,p+d*.03+o*.014,p+d*.080+o*.004,p+d*.104-o*.016],9),lambda t:.0125*(1-t)**.7+.0008,8),'#1c1830'))
        pon('Zarpa.'+n,*une(G),'gema',cerca(U[2:],.03));pon('BaseZarpa.'+n,*une([(*aro(b+d*np.linalg.norm(w-b)*q,R,.050-.006*q,.0100,24,8),cc) for q,cc in((.62,OR),(.72,JA),(.82,OR))]),'metal',cerca(U[2:],.03))
PARTES=[sol,garras]
