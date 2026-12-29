from kit import *
# Reina de la luna: manto de noche con las fases bordadas y dos damas de noche abiertas en los hombros.
TOPE=14000;CARISMA={'cab':1.08,'mano':1.08,'pie':1.04}
NO,N2,N3,PL,OR,LU='#161238','#2c2168','#5a3fb0','#e8e4ff','#f0c860','#bfe8ff'
def manto(col):
    o=CFG['O'];y=hue('spine01',0)[1]
    def f(u,v): a=radians(72+216*u);r=.215+.30*v**1.25;w=(.004+.030*v)*sin(u*pi*9);return V3(sin(a)*(r+w),y+.052-cos(a)*(r*.92+w)+.13*v*max(0,-cos(a)),o[2]+.005-1.12*v-.06*v*max(0,-cos(a))+.018*sin(u*pi*9)*(v>.96))
    def fc(u,v,ca,V):
        C=np.where((v<.5)[:,None],mix(hx(NO),hx(N2),np.clip(v*2,0,1)),mix(hx(N2),hx(N3),np.clip(v*2-1,0,1)));r=rs(5)
        for k in range(120): a,b=r.rand(),r.rand();s=.006+.009*(r.rand()>.8);C[(np.abs(u-a)*2.6+np.abs(v-b)<s*1.6)]=hx(PL if k%3 else OR)
        for i in range(7):   # fases de la luna en arco
            c=.08+.14*i;b=.60+.10*sin(pi*c);d=np.hypot((u-c)*2.5,v-b);e=np.hypot((u-c)*2.5-(i-3)*.042,v-b);C[np.abs(d-.074)<.010]=hx(OR);C[(d<.060)]=hx('#4a3a90');C[(d<.060)&(e>.052 if i!=3 else d<9)]=hx(PL)
        C[(v>.90)&(v<.925)]=hx(OR);C[v>.965]=hx(OR);C[(v>.925)&(v<=.965)&(np.abs((u*42)%1-.5)<.20)]=hx(LU);C[ca==1]=mix(hx('#8a7ae0'),hx(LU),v)[ca==1];return C
    capa('manl',f,(.08,.29,.5,.71,.92),121,36,fc,'spine01',5,.007,n='MantoLuna',c=2|32|64,k=8,g=5)
def flores(col):
    for s,n in((1,'L'),(-1,'R')):
        c=hue('upperarm01.'+n,0)+V3(s*.004,-.030,.062);d=nor(V3(s*.55,-.55,.70));R=base(d);B={'upperarm01.'+n:.55,'shoulder01.'+n:.45};G=[]
        for k,(m,l,w,a,b) in enumerate(((8,.125,.034,'#8a6ae0','#e8dcff'),(8,.098,.030,'#c0a8ff','#ffffff'),(6,.062,.022,'#e8dcff','#ffffff'))):
            for i in range(m): t=2*pi*(i+.5*k)/m;x=R[:,0]*cos(t)+R[:,1]*sin(t);G.append(pluma(c+d*.008*k,nor(x+d*(.28+.45*k)),d,l,w,a,b,PL if k==0 else None,.045,8))
        pon('DamaNoche.'+n,*une(G),'tela',B,imp=1.6);H=[(*bola(c+d*.034,(.020,)*3,10,14),LU)]
        for i in range(7): t=2*pi*i/7;x=R[:,0]*cos(t)+R[:,1]*sin(t);H.append((*tub([c+d*.03,c+d*.075+x*.030],.0022,5),OR));H.append((*bola(c+d*.078+x*.031,.0062,6,8),'#fff2a0'))
        pon('EstambresLuna.'+n,*une(H),'luz',B)
def cetro(col):
    y,zc,L=medidas();a,b=V3(-.255,y+.050,zc-.22),V3(-.195,y+.055,zc+.150);d=nor(b-a);G=[(*tub([a+(b-a)*t for t in np.linspace(0,1,12)],.0100,9),PL),(*bola(a,.0165,8,12),OR)]+[(*aro(a+(b-a)*t,base(d),.0125,.0048,16,6),OR) for t in(.25,.5,.75,.97)];c=b+d*.070;R=np.stack([V3(1,0,0),d,V3(0,-1,0)],1);P=[c+R[:,0]*cos(t)*.058+R[:,1]*sin(t)*.058 for t in np.linspace(-.6*pi+pi/2+.0,1.9*pi-.35+pi/2-.6*pi+.35,30)];G.append((*tub(P,lambda t:.0170*sin(pi*(.06+.88*t))+.001,9),OR));pon('Cetro',*une(G),'metal',{'root':1},imp=1.2);pon('PiedraLuna',*bola(c,(.026,)*3,12,18),LU,'gema',{'root':1})
PARTES=[manto,flores,cetro]
