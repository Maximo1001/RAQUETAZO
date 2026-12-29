from kit import *
# Reiniciando: tercer brazo mecanico que le sale de la mochila con una bombilla (su idea), y una llave de cuerda que gira.
TOPE=12000;CARISMA={'cab':1.22,'mano':1.18,'pie':1.16}
BL,GR,NE,OR,RO,CI='#f0f0fa','#a8b0cc','#2a2c44','#ffb83c','#e8403c','#4af0e0'
def brazo(col):
    c=bk(.105,.95,.150);P=[c+V3(0,-.03,-.06),c+V3(.030,.060,.10),c+V3(.215,.090,.250),c+V3(.300,-.070,.430)];G=[torno(P[0],[(.034,-.02),(.040,.0),(.036,.03)],m=16,cols=[NE,OR,OR])]
    for a,b in zip(P,P[1:]):
        d=nor(b-a);x=np.cross(d,V3(0,1,.2));x=nor(x)
        for s in(1,-1): G.append((*tub([a+x*s*.0135,b+x*s*.0135],.0085,8),BL if s>0 else GR))
        G.append((*tub([a+(b-a)*.25,a+(b-a)*.72],.0125,10),RO))
    for q in P[1:]: G.append((*bola(q,.0270,10,16),NE));G.append((*tub([q-[0,.031,0],q+[0,.031,0]],[.0135,.0135],12),OR))
    pon('BrazoTres',*une(G),'coraza',ESP,imp=1.5);h=P[-1];G=[torno(h,[(.018,.0),(.036,.012),(.038,.030),(.030,.036)],m=18,cols=[NE,OR,OR,NE])]
    for i in range(3): a=2*pi*i/3+.5;x=V3(cos(a),sin(a),0);G.append((*tub(spl([h+x*.026+[0,0,.026],h+x*.058+[0,0,.052],h+x*.044+[0,0,.088]],8),[.0095]*7+[.004],8),GR))
    pon('PinzaTres',*une(G),'metal',ESP);b=h+[0,0,.112];pon('Bombilla',*une([torno(b,[(.017,-.034),(.018,-.020),(.034,.006),(.038,.030),(.030,.056),(0,.070)],m=20,cols=['#fff6b0','#fff6b0','#ffe45a','#fff6b0','#ffffff','#ffffff'])]),'luz',ESP,imp=1.4);G=[(*aro(b+[0,0,-.030+.008*j],np.eye(3),.0165,.0038,16,6),GR) for j in range(3)]
    for i in range(7): a=pi*i/6;x=V3(cos(a),0,sin(a));G.append((*tub([b+[0,0,.025]+x*.056,b+[0,0,.025]+x*.080],.0042,6),'#ffe45a'))
    pon('IdeaRayos',*une(G),'luz',ESP)
def llave(col):
    c=bk(-.02,.52,.215);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1);G=[(*tub([c-[0,.08,0],c+[0,.07,0]],.0145,12),OR)]
    for s in(1,-1): G.append((*aro(c+[0,.075,0]+rot(0,28,0)@V3(s*.058,0,0),rot(0,28,0)@R,.044,.0135,22,9),OR))
    pon('LlaveCuerda',*une(G),'metal',ESP,imp=1.3)
def pegas(col):
    # panel solar abatible en el hombro bueno
    a=hue('upperarm01.R',0);B={'upperarm01.R':.5,'shoulder01.R':.5};c=a+V3(-.045,.030,.115);R=rot(0,-24,0)@rot(-20,0,0);v=Vol(c-.13,c+.13,.0055);v.mas(v.caja(c,(.088,.064,.007),.003,R));V,F=v.malla(1);u=(V-c)@R;C=np.tile(hx(GR),(len(V),1));m=(np.abs(u[:,0])<.080)&(np.abs(u[:,1])<.056)&(u[:,2]>0);C[m]=hx('#1c3a9c');C[m&((np.abs((u[:,0]/.040)%1-.5)>.43)|(np.abs((u[:,1]/.038)%1-.5)>.43))]=hx(CI);pon('PanelSolar',V,F,C,'gema',B,imp=1.4);pon('PiePanel',*une([(*tub([a+[-.02,.02,.05],c],.0110,9),NE)]),'metal',B)
PARTES=[brazo,llave,pegas]
