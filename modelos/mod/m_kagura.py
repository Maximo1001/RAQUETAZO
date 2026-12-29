from kit import *
# Tambor de Guerra: un taiko enorme a la espalda con tres truenos pintados, soga sagrada y mazas cruzadas.
TOPE=14000;CARISMA={'cab':1.12,'brazo':1.10,'mano':1.18,'pie':1.18}
RO,R1,CR,OR,ON,NE='#d8302c','#7a1420','#fff0d8','#f0b83c','#9c6420','#1c1424'
def taiko(col):
    c=bk(0,.62,.170);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1);pr=[(0,-.115),(.150,-.115),(.160,-.108),(.185,-.05),(.195,0),(.185,.05),(.160,.108),(.150,.115),(0,.118)];V,F,_=torno(c,pr,R,44);u=(V-c)@R;N=nrm(V,F);C=sombra(V,N,pal('#4a0c14','#8a1a20','#cc2c2c','#f05a3c','#ffa070'),14);k=np.repeat(np.arange(len(pr)),44);C[k>=7]=hx(CR);C[k<=1]=hx(CR);pon('Taiko',V,F,C,'coraza',ESP,imp=1.2);G=[]
    for z in(-.106,.106):
        G.append((*aro(c+R[:,2]*z,R,.163,.0120,40,9),OR))
        for i in range(22): t=2*pi*i/22;G.append((*bola(c+R[:,2]*z*.90+(R[:,0]*cos(t)+R[:,1]*sin(t))*.170,(.0090,)*3,6,9),ON))
    pon('TachasTaiko',*une(G),'metal',ESP);G=[]   # mitsudomoe: tres comas
    for j in range(3):
        a=2*pi*j/3;P=[c+R[:,2]*.121+R[:,0]*cos(a+t*2.3)*(.052+.050*t)+R[:,1]*sin(a+t*2.3)*(.052+.050*t) for t in np.linspace(0,1,18)];G.append((*tub(P,lambda t:.036*(1-t)**.75+.002,12,up=tuple(R[:,2]),forma=lambda q:(.12,1)),[RO,NE,OR][j]))
    pon('Truenos',*une(G),'coraza',ESP,imp=1.4)
    for s in(1,-1):
        q=c+R[:,2]*.150+[0,0,-.02];d=nor(V3(s*.72,0,.70));P=[q+d*t for t in np.linspace(-.27,.27,18)];pon('Maza'+('L' if s>0 else 'R'),*une([(*tub(P,lambda t:.0165+.0035*t,11),'#e8c088' if s>0 else '#c89858'),(*tub([P[0],P[4]],.0195,10),RO),(*bola(P[-1],.0225,8,12),'#f4d8a8')]),'cuerno',ESP)
def soga(col):
    y,zc,L=medidas();G=[];P=[V3(sin(a)*.205,y+.010-cos(a)*.180,zc+L*.18-.012*cos(a)) for a in np.linspace(0,2*pi,73)];V,F=tub(P,.0300,10,cap=False);t=np.repeat(np.arange(73),10);q=np.tile(np.arange(10),73);G.append((V,F,np.where((np.sin(t*.9+q*.63)>0)[:,None],hx('#fff8e8'),hx('#d8bc84'))));pon('Shimenawa',*une(G),'tela',{'root':.4,'spine05':.6},imp=1.2);G=[]
    for i in range(6):
        a=radians(-70+28*i) if i<6 else 0;p=V3(sin(a)*.232,y+.010-cos(a)*.205,zc+L*.12);o=nor(V3(sin(a),-cos(a),0));x=nor(np.cross((0,0,1),o));z=0
        for j in range(3): G+=lamina([(-.018,0),(.018,0),(.030,-.036),(-.006,-.036)],p+x*(-.010+.020*(j%2))*(1 if j%2 else -1)+V3(0,0,-.034*j)+o*.004*j,np.stack([x*(1 if j%2 else -1),V3(0,0,1),o],1),.0022,'#ffffff' if j%2 else '#e8e4f4')
    pon('Papeles',*une(G),'tela',{'root':.6,'spine05':.4})
PARTES=[taiko,soga]
