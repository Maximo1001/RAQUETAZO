from kit import *
# Cazador de Media Luna: luna menguante enorme cargada a la espalda como un arco, tarro de luciernagas y mirada de lobo cansado.
QUITA=OJOS;TOPE=14000;CARISMA={'cab':1.40,'ojo':1.0,'baja':.012,'pecho':1.03,'tripa':1.0,'brazo':1.05,'mano':1.14,'pie':1.10}
LU,L2,OR,NO,TU,NE='#ffe89a','#fff8dc','#e8b04a','#2a2450','#38b8c0','#18121e'
def cara(col):
    Q=mirada(('#fff6d8','#e8cc98'),('#ffd24a','#a85a14'),'#120c10',(16,44),0,pal('#3a2c30','#5c4a4a','#84706a','#b09a88','#dccab0'),(.36,.24),(12,8),-.60,NE,1.06,.40,-.02)
    for s,n in((1,'L'),(-1,'R')): c,r=Q[n];ceja(n,[c+[-s*r*.8,-r*.75,r*.95],c+[s*r*.3,-r*.9,r*1.28],c+[s*r*1.5,-r*.1,r*1.30],c+[s*r*2.2,r*.6,r*1.0]],r*.44,'#4a3c44','pelo',.9)
def luna(col):
    c=bk(0,.95,.130);n=54;A=np.linspace(radians(62),radians(318),n);r=.330;G=[];w=lambda q:.098*sin(pi*(.02+.96*q))**.9+.002
    P=np.array([c+V3(sin(a)*r*.92,0,cos(a)*r) for a in A]);V=[];C=[];m=14
    for i in range(n):
        q=i/(n-1);o=nor(P[i]-c);k=w(q)
        for j in range(m): t=2*pi*j/m;V.append(P[i]+o*(cos(t)*k-.6*k)+V3(0,1,0)*sin(t)*k*.42);C.append(1 if cos(t)>.35 else 0)
    V=np.array(V);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)];N=nrm(V,F);s_=np.sign((N*(V-np.repeat(P,m,0))).sum(1).mean());F=[f[::-1] for f in F] if s_<0 else F;u=ruido(V,15,4);K=mix(hx('#f0c45a'),hx(L2),np.clip(.55+.5*np.array(C)+.35*u,0,1));r_=rs(5)
    for z in range(16): p=V[r_.randint(len(V))];d=np.linalg.norm(V-p,axis=1);h=.014+.018*r_.rand();K[d<h]=hx('#e0a83c');K[d<h*.55]=hx('#ffdc7a')
    pon('LunaMenguante',V,F,K,'luz',ESP,imp=1.6);e0,e1=P[1],P[-2];pon('CuerdaLuna',*une([(*tub([e0,e1],.0035,6),TU)]+[(*bola(e0+(e1-e0)*t,.0090,7,10),OR) for t in(.25,.5,.75)]),'metal',ESP);G=[]
    for i in(8,20,33,46): q=i/(n-1);o=nor(P[i]-c);G.append((*aro(P[i]-o*w(q)*.6,np.stack([o,V3(0,1,0),np.cross(o,V3(0,1,0))],1)@np.diag([1,.50,1]),w(q)*1.04,.0085,26,7),OR))
    pon('AnillasLuna',*une(G),'metal',ESP)
def luciernagas(col):
    y,zc,L=medidas();p=V3(-.235,y+.01,zc-.02);W=cadena('luci','pelvis',[p+[.02,0,.10],p+[0,0,.03],p+[0,0,-.09]],r=.05,g=8,k=8,kf=.4,d=.9,c=64);c=p+[0,0,-.045];r=rs(3);pon('LuzTarro',*une([(*bola(c+V3((r.rand()-.5)*.050,(r.rand()-.5)*.050,(r.rand()-.5)*.075),.0095+.004*r.rand(),8,11),['#f8ff7a','#c8f04a'][i%2]) for i in range(9)]),'luz',W,imp=1.3);G=[torno(c,[(0,-.056),(.040,-.054),(.043,-.046)],m=18,cols=[OR]*3),torno(c,[(.036,.046),(.038,.052),(.038,.070),(0,.074)],m=18,cols=[OR]*4)]+[(*tub(spl([c+V3(cos(a)*.040,sin(a)*.040,-.050),c+V3(cos(a)*.046,sin(a)*.046,.0),c+V3(cos(a)*.036,sin(a)*.036,.048)],7),.0032,5),'#d8f4f4') for a in np.linspace(0,2*pi,9)[:-1]]+[(*tub(spl([c+[-.034,0,.064],c+[-.02,0,.10],c+[.02,0,.10],c+[.034,0,.064]],10),.0040,6),OR)];pon('Tarro',*une(G),'metal',W)
PARTES=[cara,luna,luciernagas]
PEGA=.06
