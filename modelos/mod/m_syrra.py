from kit import *
# Dama de la Tela: ocho patas de plata le nacen de la espalda y sujetan una telarana de luz.
TOPE=14000;CARISMA={'cab':1.10,'mano':1.12,'pie':1.06}
PL,P2,RO,NE,VI,CI='#e4e4f4','#8a88b4','#d8244c','#1a1228','#6a3aa8','#d8f0ff'
def patas(col):
    c=bk(0,.74,.075);G=[];K=[];Z=[]
    v=Vol(c+[-.12,-.06,-.14],c+[.12,.10,.12],.0056);v.mas(v.ell(c+[0,.01,-.03],(.070,.045,.085)));V,F=v.malla();N=nrm(V,F);C=mix(hx(NE),hx(VI),np.clip(N[:,2]*.6+.4,0,1));q=V-c;C[(np.abs(q[:,0])<.034-np.abs(np.abs(q[:,2]+.03)-.030)*1.0)&(q[:,1]>.02)]=hx(RO);pon('BrocheArana',V,F,C,'coraza',ESP,imp=1.2)
    for s in(1,-1):
        for i,(a,l1,l2,b) in enumerate(((20,.34,.34,64),(50,.36,.36,84),(80,.34,.34,112),(112,.28,.32,146))):
            a=radians(a);b=radians(b);d=nor(V3(s*sin(a),.20,cos(a)));e=c+d*l1;d2=nor(V3(s*sin(b),-.10,cos(b)));t=e+d2*l2;P=spl([c+d*.03,c+d*l1*.55+V3(0,.01,.01),e],14);G.append((*tub(P,lambda q:.0165-.0045*q,9),PL));G.append((*bola(e,.0190,10,14),RO));P=spl([e,e+d2*l2*.5+V3(0,.012,.0),t],14);G.append((*tub(P,lambda q:.0125*(1-q)**.7+.0006,8),PL));K+=[(*aro(c+d*l1*.35,base(d),.0165,.0055,14,6),'#f0c04a'),(*aro(e+d2*l2*.12,base(d2),.0125,.0048,14,6),'#f0c04a')];Z.append((s,e,t,c+d*l1*.5))
    pon('PatasPlata',*une(G),'metal',ESP,imp=1.6);pon('AnillasPata',*une(K),'metal',ESP);G=[]
    for s in(1,-1):
        L=[z for z in Z if z[0]==s]
        for (_,e0,t0,m0),(_,e1,t1,m1) in zip(L,L[1:]):
            for A,B,g in((m0,m1,.0022),(e0,e1,.0026),(e0+(t0-e0)*.45,e1+(t1-e1)*.45,.0026)): h=(A+B)/2;h=h+(c-h)*.14;G.append((*tub(spl([A,h,B],9),g,5),CI))
    L0,R0=[next(z for z in Z if z[0]==s) for s in(1,-1)]
    for A,B in((L0[3],R0[3]),(L0[1],R0[1]),(L0[1]+(L0[2]-L0[1])*.45,R0[1]+(R0[2]-R0[1])*.45)): h=(A+B)/2;h=h+(c-h)*.12;G.append((*tub(spl([A,h,B],11),.0026,5),CI))
    r=rs(3)
    for i in range(14): V,F,_=G[r.randint(len(G))];p=V[r.randint(len(V))];G.append((*bola(p,.0065,6,8),'#ffffff'))
    pon('TelaLuz',*une(G),'luz',ESP,imp=1.4)
def aranita(col):
    a=hue('upperarm01.L',0)+V3(.030,-.030,.080);e=a+[0,0,.02];B={'upperarm01.L':.6,'shoulder01.L':.4};G=[(*bola(e,(.028,.034,.024),11,16),NE),(*bola(e+[0,-.034,-.002],(.018,.017,.015),9,13),VI)]+[(*tub(spl([e+V3(0,-.012+.010*i,0),e+V3(s*.036,-.030+.022*i,.026),e+V3(s*.062,-.040+.028*i,-.022)],9),.0036,5),P2) for s in(1,-1) for i in range(4)]+[(*bola(e+[s*.008,-.049,.004],.0050,6,8),'#ff5a7a') for s in(1,-1)]+[(*bola(e+[0,.004,.021],(.010,.013,.006),6,9),RO)];pon('Aranita',*une(G),'gema',B,imp=1.3)
PARTES=[patas,aranita]
