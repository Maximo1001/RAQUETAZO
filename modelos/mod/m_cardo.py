from kit import *
# El Sargento: lanzapelotas de campana al hombro, tolva llena y megafono. Mirada de no haber dormido desde el 82.
QUITA=OJOS;TOPE=14000;CARISMA={'cab':1.34,'baja':.014,'pecho':[1.20,1.14],'tripa':[1.04,1.04],'brazo':1.20,'mano':1.24,'pierna':1.08,'pie':1.20}
VE=pal('#1c2a1c','#34482c','#556e3c','#84a058','#c0d48c');NA,AM,NE,PE='#ff8a2a','#ffd23a','#1c1c24','#d8f03c'
def cara(col):
    Q=mirada(('#fff4d8','#e8c890'),('#ffb03a','#8a3410'),'#120c10',(15,44),0,pal('#141218','#262230','#3c3648','#5c5468','#8c8498'),(.42,.28),(20,16),-.58,NE,1.06,.36,-.02)
    for s,n in((1,'L'),(-1,'R')): c,r=Q[n];ceja(n,[c+[-s*r*.9,-r*.8,r*.75],c+[s*r*.2,-r*.95,r*1.12],c+[s*r*1.4,-r*.2,r*1.45]],r*.48,'#f4f0f4','pelo',.9)
def canon(col):
    c=bk(.165,.98,.120)+V3(0,-.02,.070);d=nor(V3(.10,-.94,.30));R=base(d);G=[torno(c,[(.050,-.30),(.072,-.285),(.072,-.20),(.060,-.19),(.060,.18),(.078,.20),(.078,.255),(.062,.265),(.052,.235),(0,.12)],R,28,cols=[VE[1],VE[2],VE[2],VE[1],VE[2],NA,NA,NE,NE,NE])]
    for q in(-.12,.0,.10): G.append((*aro(c+d*q,R,.0610,.0068,24,7),VE[3]))
    pon('Lanzapelotas',*une(G),'metal',ESP,imp=1.4);t=c-d*.09+[0,0,.05];V,F,_=torno(t,[(.030,.0),(.034,.02),(.092,.115),(.098,.120),(.090,.122),(.040,.045)],m=20);k=np.repeat(np.arange(6),20);C=np.tile(hx(VE[2]),(len(V),1));C[k==3]=hx(NA);C[k==5]=VE[0];pon('Tolva',V,F,C,'metal',ESP);r=rs(4);G=[]
    P=[t+V3(cos(a)*.050,sin(a)*.050,.112) for a in np.linspace(0,2*pi,6)[:-1]]+[t+[0,0,.128],c+d*.225]
    for p in P: V,F=bola(p,.036,12,18);u=nor(V-p)@rot(*(r.rand(3)*180));w=np.abs(u[:,0]*.6+.62*np.sin(np.arctan2(u[:,2],u[:,1])*2)*.55*np.sqrt(np.clip(1-u[:,0]**2,0,1)));G.append((V,F,mix(hx(PE),hx('#ffffff'),np.clip((.09-w)*24,0,1))))
    pon('PelotasTolva',*une(G),'tela',ESP,imp=1.4);q=c+V3(.075,-.06,.0);pon('MiraCanon',*une([(*aro(q+[0,0,.05],np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1),.021,.0048,16,6),NE),(*tub([q,q+[0,0,.03]],.006,6),NE)]),'metal',ESP);pon('CorreasCanonC',*une(correas_esp(VE[1],.13,.018)),'cuero',ESP)
def megafono(col):
    y,zc,L=medidas();p=V3(-.250,y+.0,zc-.050);W=cadena('mega','pelvis',[p+[.03,0,.11],p+[0,0,.03],p+[0,0,-.10]],r=.05,g=8,k=9,d=.88,c=64);d=nor(V3(-.25,-.55,-1));pon('Megafono',*une([torno(p,[(.0,-.075),(.024,-.075),(.027,-.050),(.030,.0),(.066,.085),(.074,.090),(.062,.086),(.0,.02)],base(d),24,cols=[NE,NE,'#fff6e4','#fff6e4',NA,NA,'#fff6e4',NE]),(*tub(spl([p-d*.03+[0,.03,0],p+[-.0,.065,.0],p+d*.03+[0,.036,0]],9),.0085,7),NE)]),'coraza',W,imp=1.2)
PARTES=[cara,canon,megafono]
