from kit import *
# Aguijon Real: capa de arena que se deshace en granos de oro, hoces cruzadas y un escarabajo solar en el hombro.
TOPE=14000;CARISMA={'cab':1.10,'mano':1.14,'pie':1.08}
GR,R1,OR,ON,TU,CR='#5a1424','#8c2034','#f4bc40','#a06a20','#28c8b8','#ffe8b0'
def capa_(col):
    o=CFG['O'];y=hue('spine01',0)[1]
    def f(u,v): a=radians(82+196*u);r=.205+.26*v**1.3;w=(.003+.026*v)*sin(u*pi*10);return V3(sin(a)*(r+w),y+.048-cos(a)*(r*.9+w)+.10*v*max(0,-cos(a)),o[2]+.010-1.02*v+.05*abs(sin(u*pi*5))*v)
    def fc(u,v,ca,V):
        C=mix(hx(GR),hx(R1),np.clip(v*1.3,0,1));C=mix(C,hx('#d8903a'),np.clip((v-.55)*2.2,0,1));C=mix(C,hx(CR),np.clip((v-.80)*4,0,1));z=np.abs(((u*20)%1)-.5)*2;C[(np.abs(v-.20-.035*z)<.014)|(np.abs(v-.30-.035*z)<.010)]=hx(OR);d=np.hypot((u-.5)*2.4,v-.47);t=np.arctan2(v-.47,(u-.5)*2.4);C[(d<.115+.030*np.cos(t*12))&(d>.082)]=hx(OR);C[d<.062]=hx(TU);C[d<.040]=hx(GR);r=rs(4)
        for _ in range(60): a,b=r.rand(),.72+.28*r.rand();C[np.hypot((u-a)*2.4,v-b)<.010]=hx(OR)
        C[(u<.02)|(u>.98)]=hx(OR);C[ca==1]=mix(hx('#3a0c1a'),hx('#c8782c'),v)[ca==1];return C
    capa('dunz',f,(.1,.37,.63,.9),101,30,fc,'spine01',5,.007,n='CapaDuna',c=2|32|64,k=8,g=5)
def hoces(col):
    G=[];K=[];c=bk(0,.58,.080)
    for s in(1,-1):
        d=nor(V3(s*.62,0,.78));n=V3(0,1,0);x=np.cross(n,d)*s;c0=c+n*(.012+.018*(s>0));K.append((*tub([c0-d*.31,c0+d*.10],.0125,9),GR))
        for t in(-.28,-.18,-.08): K.append((*aro(c0+d*t,base(d),.0140,.0055,16,6),OR))
        P=spl([c0+d*.10,c0+d*.19,c0+d*.25+x*.055,c0+d*.33+x*.080,c0+d*.41+x*.050,c0+d*.455-x*.015],26);T=nor(np.gradient(P,axis=0));B=np.cross(T,n);w=np.interp(np.linspace(0,1,26),[0,.18,.5,.85,1],[.010,.013,.026,.018,.001]);V=np.vstack([P+B*w[:,None],P+n*.007,P-B*w[:,None],P-n*.007]);F=[]
        for i in range(25):
            for q in range(4): a,b=q*26+i,((q+1)%4)*26+i;F.append((a,b,b+1,a+1))
        G.append((V,F,mix(hx(OR),hx('#fff4c8'),np.repeat([.0,.75,.0,.75],26))))
    pon('HojasKhopesh',*une(G),'metal',ESP,imp=1.4);pon('MangosKhopesh',*une(K),'coraza',ESP)
def escarabajo(col):
    a=hue('upperarm01.L',0)+V3(.020,-.030,.115);B={'upperarm01.L':.6,'shoulder01.L':.4};R=rot(-30,0,18);X=lambda x,y,z:a+R@V3(x,y,z);G=[(*bola(X(0,.010,.0),(.038,.050,.026),14,20,R),TU),(*bola(X(0,-.044,.002),(.026,.018,.018),10,14,R),'#1c8c94'),(*tub([X(0,-.028,.025),X(0,.02,.031),X(0,.058,.012)],.0032,5),OR),(*tub(spl([X(-.036,-.024,.008),X(0,-.030,.027),X(.036,-.024,.008)],9),.0036,5),OR)]
    for s in(1,-1):
        for y,k in((-.030,-.02),(.0,.0),(.028,.024)): G.append((*tub([X(s*.030,y,-.006),X(s*.060,y+k,.006),X(s*.070,y+k*1.6,-.022)],[.0060,.0050,.0025],7),OR))
    pon('Escarabajo',*une(G),'gema',B,imp=1.4);c=X(0,-.078,.030);pon('SolEscarabajo',*bola(c,(.027,)*3,12,18),'#ffb82a','luz',B)
PARTES=[capa_,hoces,escarabajo]
