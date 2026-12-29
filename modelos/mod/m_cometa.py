from kit import *
# Piloto Sin Rostro: cohete a la espalda con estela de cometa, bandera de la nada y un sistema solar de bolsillo girandole alrededor.
TOPE=15000;CARISMA={'cab':1.18,'mano':1.22,'pie':1.26,'brazo':1.05}
BL,GR,NA,AZ,NE,OR='#ffffff','#b8c0dc','#ff7a2a','#3ad0f0','#1c1c38','#ffc83c'
def cohete(col):
    c=bk(0,.56,.110);G=[];Q=[]
    for s in(1,-1):
        p=c+V3(s*.078,0,0);pr=[(.030,-.170),(.044,-.155),(.052,-.10),(.056,.05),(.050,.115),(.030,.160),(0,.180)];V,F,_=torno(p,pr,m=24);k=np.repeat(np.arange(7),24);C=np.tile(hx(BL),(len(V),1));C[k>=4]=hx(NA);C[k<=1]=hx(GR);G.append((V,F,C));G.append((*aro(p+[0,0,-.06],np.eye(3),.0555,.0065,24,7),NE));G.append((*aro(p+[0,0,.085],np.eye(3),.0540,.0055,24,7),NE));G.append(torno(p+[0,0,-.170],[(.026,0),(.044,-.040),(.040,-.040),(.022,-.004)],m=20,cols=[GR,NE,'#6a7090','#6a7090']));G+=lamina([(0,.02),(.075,-.06),(.075,-.13),(0,-.09)],p+V3(s*.050,0,-.03),np.stack([V3(s,0,0),V3(0,0,1),V3(0,-s,0)],1),.006,NA,NE,.004)
        Q+=llama(p+[0,0,-.205],-.30,.036,('#2c7af0',AZ,'#e8ffff'),2+s)
    m=c+V3(0,.020,-.01);G.append(torno(m,[(.050,-.10),(.058,-.08),(.058,.06),(.040,.10)],m=20,cols=[GR,BL,BL,GR]));R=base(V3(0,1,0));G.append((*aro(m+[0,.058,.02],R,.028,.0075,22,8),OR));pon('Cohete',*une(G),'coraza',ESP,imp=1.4);pon('Ventanilla',*bola(m+[0,.052,.02],(.026,.012,.026),9,16),AZ,'gema',ESP);pon('Propulsion',*une(Q),'luz',ESP,imp=1.2)
def orbita(col):
    y,zc,L=medidas();c=V3(0,y,zc+L*.40);R=rot(17,-13,0);r=.40;X=lambda a,q=r,h=0:c+R@V3(cos(a)*q,sin(a)*q,h);B={'spine03':1};G=[(*tub([X(t) for t in np.linspace(0,2*pi,97)],.0052,7,cap=False),mix(hx(AZ),hx('#8a5aff'),np.repeat(np.linspace(0,1,97),7)))];pon('AroOrbita',*une(G),'luz',B,imp=1.2);G=[]
    for a,k,c1,c2,t in((-1.05,.044,'#ff8a4a','#ffd8a0',1),(.55,.030,'#4ac8f0','#e0ffff',0),(2.35,.052,'#a05af0','#ffb0f0',2),(3.75,.024,'#8ae05a','#f0ffb0',0)):
        p=X(a);V,F=bola(p,k,16,24);N=nrm(V,F);q=np.sin((V[:,2]-p[2])/k*7+1.2*np.sin((V[:,0]-p[0])/k*2.5));G.append((V,F,mix(hx(c1),hx(c2),np.clip(.5+.7*q,0,1)))) 
        if t: Rr=R@rot(28*t,20,0);V,F=tub([p+Rr@V3(cos(b),sin(b),0)*k*1.62 for b in np.linspace(0,2*pi,41)],k*.26,8,cap=False,up=tuple(Rr[:,2]),forma=lambda q:(.16,1));G.append((V,F,OR if t==1 else '#6af0e0'))
    pon('Planetas',*une(G),'coraza',B,imp=1.5)
def bandera(col):
    c=bk(-.150,.80,.085);d=nor(V3(-.20,.05,1));P=[c-d*.24,c+d*.46];pon('Mastil',*une([(*tub(P,.0070,8),GR),(*bola(P[1],.0135,8,12),OR)]),'metal',ESP);W=cadena('band','spine02',[P[1]-d*.09,P[1]-d*.09+[-.09,.02,0],P[1]-d*.09+[-.18,.04,-.01],P[1]-d*.09+[-.27,.05,-.02]],r=.03,g=2,k=5,d=.92,c=0);f=lambda u,v:P[1]-d*(.02+.15*v)+V3(-.27*u,.05*u+.012*sin(u*9),-.02*u);V,F,u,v,ca=malla2(f,25,13,.004);C=np.tile(hx(NE),(len(V),1));C[np.hypot((u-.5)*1.7,v-.5)<.34]=hx(OR);C[np.hypot((u-.42)*1.7,v-.5)<.30]=hx(NE);C[(v<.07)|(v>.93)]=hx(NA);C[np.hypot((u-.78)*1.7,v-.28)<.06]=hx(BL);C[np.hypot((u-.70)*1.7,v-.74)<.05]=hx(BL);pon('Bandera',V,F,C,'tela',W,imp=1.3)
PARTES=[cohete,orbita,bandera]
