from kit import *
# De quita y pon: el travesano con el que lo plantaron, tres cuervos que ya son amigos y una calabaza-farol.
TOPE=14000;CARISMA={'cab':1.20,'mano':1.20,'pie':1.18}
MA=pal('#2e180e','#5e3a1c','#8c5c2c','#b88444','#e8c080');NE,N2,NA,AM,VE='#16142a','#38345c','#ff8a2a','#ffd84a','#3a8a3c'
def travesano(col):
    c=bk(0,.92,.060);G=[];f=lambda t:.0215+.003*np.sin(t*38);P=[c+V3(-.46+.92*t,.0,.012*sin(t*9)) for t in np.linspace(0,1,30)];V,F=tub(P,f,10);N=nrm(V,F);G.append((V,F,mix(MA[1],MA[4],np.clip(.5+.5*np.sin(V[:,0]*40+ruido(V,18,3)*5)*.5+N[:,2]*.35,0,1))));P=[c+V3(.0,-.012,-.62+.92*t) for t in np.linspace(0,1,24)] if 0 else [c+V3(0,.024,-.40+.62*t) for t in np.linspace(0,1,24)];V,F=tub(P,f,10);G.append((V,F,mix(MA[1],MA[3],np.clip(.5+.5*np.sin(V[:,2]*40),0,1))));pon('Travesano',*une(G),'cuerno',ESP,imp=1.2);G=[]
    for a in(-1,1):
        for j in range(3): d=nor(V3(1,0,a));p=c+V3(0,.006,0);t=np.linspace(0,2*pi,24);x=nor(V3(1,0,-a));G.append((*tub([p+d*.0+x*(.012*(j-1))+d*cos(q)*.036+V3(0,1,0)*sin(q)*.052 for q in t],.0058,6,cap=False),'#e8d098'))
    for s in(1,-1):
        for i in range(12): a=2*pi*i/12;q=c+V3(s*.455,0,0)+V3(0,cos(a),sin(a))*.014;G.append((*tub(spl([q-V3(s*.03,0,0),q+V3(s*.03,cos(a)*.02,sin(a)*.02),q+V3(s*.085,cos(a)*.05,sin(a)*.05-.02)],7),lambda t:.0052*(1-t)+.0006,5),['#f0c858','#d8a03a','#ffe48a'][i%3]))
        G.append((*aro(c+V3(s*.435,0,0),base(V3(1,0,0)),.024,.0075,16,6),'#a8743a'))
    pon('PajaTravesano',*une(G),'cuerno',ESP);G=[]
    for x,g,b in((-.33,1,0),(.27,-1,.35),(.385,-1,0)):   # cuervos
        a=c+V3(x,0,.062);R=rot(b*30,0,g*34);X=lambda p,q,r:a+R@V3(p,q,r);v=Vol(a-.11,a+.13,.0044);v.mas(v.ell(a,(.030,.044,.032),R));v.mas(v.ell(X(0,-.034,.040),(.023,.026,.023),R),.016);v.mas(v.tubo([X(0,.034,-.002),X(0,.082,-.024)],[.017,.010]),.01);V,F=v.malla();N=nrm(V,F);G.append((V,F,mix(hx(NE),hx('#5a54a0'),np.clip(N[:,2]*.7+.25,0,1))));G.append((*tub([X(0,-.052,.040),X(0,-.092,.030)],[.0098,.0008],8),'#f0b03a'))
        for s in(1,-1): G.append((*bola(X(s*.0165,-.050,.048),.0056,7,9),AM));G.append((*tub([X(s*.010,0,-.026),X(s*.011,-.004,-.052)],.0032,5),'#f0b03a'));G+=[pluma(X(s*.028,-.012+.014*i,.012-.008*i),R@nor(V3(s*.08,1,-.35)),R@V3(s,0,.2),.066,.012,NE,N2,None,.01,6) for i in range(3)]
    pon('Cuervos',*une(G),'pelo',ESP,imp=1.6)
def calabaza(col):
    e=bk(-.40,.90,.060)+V3(0,0,-.02);W=cadena('cala','spine02',[e,e+[0,0,-.07],e+[0,0,-.16],e+[0,0,-.25]],r=.06,g=9,k=6,kf=.35,d=.93,c=0);c=e+[0,0,-.175];v=Vol(c-.12,c+.12,.0050)
    for i in range(9): t=2*pi*i/9;v.mas(v.ell(c+V3(cos(t),sin(t),0)*.034,(.040,.040,.062)),.004)
    v.menos(v.ell(c,(.052,.052,.046)))
    for s in(1,-1):
        for e_ in(1,-1): v.menos(v.tubo([c+[s*.028,e_*.03,.018],c+[s*.034,e_*.10,.018]],[.0145,.0145]))
    for e_ in(1,-1): v.menos(v.caja(c+[0,e_*.07,-.022],(.036,.03,.0085),.003))
    V,F=v.malla();N=nrm(V,F);C=sombra(V,N,pal('#8a3410','#c8541a','#f07c28','#ffa844','#ffd888'),18);C[np.hypot(V[:,0]-c[0],V[:,1]-c[1])<.054]=hx(AM);pon('Calabaza',V,F,C,'coraza',W,imp=1.5);pon('LuzCalabaza',*bola(c,(.034,)*3,10,14),AM,'luz',W);pon('RaboCalabaza',*une([(*tub(spl([c+[0,0,.052],c+[.004,0,.075],c+[.0,0,.090]],8),[.0125]*4+[.010]*4,8),VE),(*tub([e,c+[0,0,.088]],.0040,6),'#e8d098')]+[pluma(c+[0,0,.056],nor(V3(cos(a),sin(a),.1)),V3(0,0,1),.055,.022,VE,'#8ad05a',None,.02,6) for a in(.4,2.6)]),'tela',W)
PARTES=[travesano,calabaza]
PEGA=.03
