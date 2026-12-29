from kit import *
# El Trono del Salon: lampara de pie encendida que le sale del respaldo y la gata dormida en el reposabrazos.
QUITA=OJOS;TOPE=14000;CARISMA={'cab':1.24,'baja':.022,'pecho':[1.12,1.10],'tripa':[1.12,1.10],'brazo':1.12,'mano':1.22,'pie':1.14}
CR,OR,RO,MA,VE='#fff0c8','#f0b83c','#d8403c','#6a3c20','#1f6a48'
def cara(col):
    Q=mirada(('#fff6e4','#f0d4a8'),('#5ac8a8','#1c5a54'),'#141420',(17,46),0,pal('#8c3426','#b84c38','#dc6c50','#f4957a','#ffc0a4'),(.34,.26),(6,4),-.60,'#8c3426',1.02,.36,-.02)
    for s,n in((1,'L'),(-1,'R')):
        c,r=Q[n];G=[]
        for i in range(8): t=i/7;p=c+V3(s*r*(-1.0+2.5*t),-r*(.95-.75*t),r*(1.15+.40*sin(pi*t)));G.append(pluma(p,nor(V3(s*(.35+.7*t),-.45,.45-.75*t)),V3(0,-1,.5),r*1.05,r*.24,'#d8902c','#ffe08a',None,r*.12,7))
        pon('CejaFleco.'+n,*une(G),'pelo','head')
def lampara(col):
    b=bk(.135,.80,.215);P=spl([b,b+[.0,.01,.30],b+[.015,.0,.52],b+[.06,-.06,.62]],30);G=[(*tub(P,.0135,10),OR)]+[(*bola(P[i],.0215,9,13),OR) for i in(3,12,21)];pon('PieLampara',*une(G),'metal',ESP,imp=1.1);c=P[-1]+[.0,-.01,-.005];d=nor(V3(.20,-.16,1));R=base(d);nu,nv=44,14;V=[]
    for j in range(nv):
        t=j/(nv-1);r=.060+.115*t**1.25
        for i in range(nu): a=2*pi*i/nu;V.append(c+R@V3(cos(a)*r*(1+.030*cos(a*11)*t),sin(a)*r*(1+.030*cos(a*11)*t),.095-.150*t-.012*abs(cos(a*5.5))*t**4))
    V=np.array(V);m=len(V);F=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)];W=c+(V-c)*.94;t=np.repeat(np.linspace(0,1,nv),nu);a=np.tile(2*pi*np.arange(nu)/nu,nv);C=mix(hx('#ffcf6a'),hx('#e8743a'),np.clip(1-t*1.2,0,1));C[np.abs(np.cos(a*5.5))<.12]=hx('#fff4c0');C[t>.90]=hx(RO);C[t<.06]=hx(OR);F2=[q[::-1] for q in F];pon('Pantalla',np.vstack([V,W]),F+[tuple(x+m for x in q) for q in F2],np.vstack([C,np.tile(hx('#fff6cc'),(m,1))]),'luz',ESP,imp=1.5);G=[]
    for i in range(33): a=2*pi*i/33;p=c+R@V3(cos(a)*.176,sin(a)*.176,-.058);G.append((*tub([p,p-d*.040],[.0040,.0052],5),[OR,CR,RO][i%3]))
    pon('FlecosPantalla',*une(G),'tela',ESP);pon('BombillaL',*bola(c+d*.0,.030,10,14),'#ffffff','luz',ESP);q=c+R@V3(.05,-.08,-.05);pon('Tirador',*une([(*tub([q,q-[0,0,.13]],.0028,5),OR),(*bola(q-[0,0,.14],.0110,8,11),RO)]),'metal',ESP)
def gata(col):
    a=hue('upperarm01.L',0)+V3(.045,-.015,.125);B={'upperarm01.L':.6,'shoulder01.L':.4};P=pal('#4a3426','#8a5a34','#d8944c','#f4c080','#fff0d0');v=Vol(a-.13,a+.12,.0042);v.mas(v.ell(a,(.062,.052,.034)));v.mas(v.ell(a+[-.038,-.034,.018],(.030,.028,.025)),.012);v.mas(v.tubo(spl([a+[.055,.01,-.01],a+[.050,-.048,-.012],a+[-.0,-.066,-.012]],12),[.013]*12),.006)
    for s in(1,-1): v.mas(v.tubo([a+V3(-.038+s*.016,-.030,.034),a+V3(-.038+s*.022,-.028,.058)],[.012,.003]),.004)
    V,F=v.malla();N=nrm(V,F);C=sombra(V,N,P,24);C=mix(C,P[1],np.clip(np.sin((V[:,0]-a[0])*170+np.sin(V[:,1]*60)*1.5)*3-1.7,0,1)*(N[:,2]>.1)*.9);G=[(V,F,C),(*bola(a+[-.038,-.063,.016],.0045,6,8),'#ff8a9a')]
    for s in(1,-1): G.append((*tub(spl([a+V3(-.038+s*.018,-.057,.024),a+V3(-.038+s*.011,-.063,.020),a+V3(-.038+s*.004,-.061,.024)],7),.0022,5),'#3a2418'))
    pon('GataDormida',*une(G),'pelo',B,imp=1.5)
PARTES=[cara,lampara,gata]
