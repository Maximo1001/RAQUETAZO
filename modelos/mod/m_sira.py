from kit import *
# Surfera de tormentas: tabla mordida a la espalda, cola de tiburon que se mueve y un rayo atrapado en la tabla.
TOPE=14000;CARISMA={'cab':1.12,'mano':1.12,'pie':1.18,'hom':.006}
AZ=pal('#0e2038','#1c3f66','#3a6c98','#74a8cc','#c8e6f4');CR,OR,RO,AM='#eef8ff','#f0b83c','#e8404c','#ffe14a'
def tabla(col):
    c=bk(-.03,.72,.085);X,Z,Y=nor(V3(1,0,.30)),nor(V3(-.30,0,1)),V3(0,1,0);h=.62;w=.150;P=[]
    for t in np.linspace(-1,1,33): P.append((w*np.sqrt(max(0,1-abs(t)**2.6))*(1-.12*t),t*h))
    izq=[(-x,y) for x,y in P];der=[(x,y) for x,y in P]
    # mordisco en el canto derecho
    der2=[]
    for x,y in der:
        d=np.hypot(x-.150,y-.20)
        if abs(y-.20)<.125 and x>.02: x=x-(.085*sq((y-.20)/.125))-.012*abs(sin((y-.20)*88))
        der2.append((x,y))
    n=33;f=lambda u,v:(lambda k:(lambda a,b:c+X*(a[0]+(b[0]-a[0])*u)+Z*a[1]+Y*(.020*sq(2*u-1)+.055*(a[1]/h)**2*1.0))(izq[k],der2[k]))(int(round(v*(n-1))))
    V,F,u,v,ca=malla2(f,17,n,.030)
    if (nrm(V,F)[:17*n]@Y).mean()<0: V,F,u,v,ca=malla2(f,17,n,-.030);F=[q[::-1] for q in F]
    q=(V-c)@np.stack([X,Z,Y],1);C=mix(hx('#fbf4e0'),hx('#ffd9a0'),np.clip(-v+.5,0,1));C[np.abs(q[:,1]+.30-.5*q[:,0])<.050]=hx(RO);C[np.abs(q[:,1]+.40-.5*q[:,0])<.022]=hx('#1c3f66');C[q[:,1]>.40]=hx('#2aa8b8');C[np.abs(q[:,1]-.385)<.014]=hx(OR);C[np.abs(q[:,0])<.006]=hx('#a86a3a');C[(np.abs(np.hypot(q[:,0]-.140,q[:,1]-.20)-.105)<.012)&(q[:,0]>0)]=hx('#c88a50')
    pon('Tabla',V,F,C,'coraza',ESP,imp=1.6);ray=[(-.060,.30),(.012,.32),(-.012,.16),(.052,.17),(-.040,-.10),(-.010,.08),(-.066,.08)];pon('RayoTabla',*une(lamina(ray,c+Y*.026,np.stack([X,Z,Y],1),.004,AM,'#e88a1c',.0045)),'luz',ESP)
    G=[]
    for s in(-.07,0,.07): p=c+X*s-Z*(h*.80-abs(s)*.4)+Y*.05;G+=lamina([(0,.045),(.055,-.01),(.048,-.045),(0,-.035)],p,np.stack([Y,Z,X],1),.006,'#1c3f66')
    pon('Quillas',*une(G),'coraza',ESP);pon('Arnes',*une(correas_esp('#1c3f66',.115,.012)),'cuero',ESP)
def cola(col):
    y,zc,L=medidas();P=spl([(0,y+.100,zc+.055),(0,y+.21,zc-.02),(.02,y+.33,zc-.14),(.05,y+.45,zc-.20),(.09,y+.56,zc-.16)],30);W=cadena('colt','pelvis',P[[0,7,14,22,29]],r=.05,g=2,k=10,kf=.8,d=.88,c=64);V,F=tub(P,lambda t:.078*(1-t)**.8+.014,18,up=(1,0,0),forma=lambda q:(.86,1.05));N=nrm(V,F);C=sombra(V,N,AZ,14);C=mix(C,hx(CR),np.clip(-N[:,2]*2.2-.5,0,1));G=[(V,F,C)];e=P[-1];d=nor(P[-1]-P[-4]);R=np.stack([d,V3(0,0,1)-d*d[2],V3(1,0,0)],1);R[:,1]=nor(R[:,1]);G+=lamina([(-.05,.0),(.02,.030),(.115,.165),(.10,.06),(.075,0),(.09,-.05),(.095,-.120),(.01,-.030)],e,R,.013,'#1c3f66');m=P[12];d2=nor(P[14]-P[10]);R=np.stack([d2,nor(V3(0,0,1)-d2*d2[2]),V3(1,0,0)],1);G+=lamina([(-.06,.03),(-.01,.075),(.055,.125),(.045,.05),(.06,.02)],m+[0,0,.022],R,.010,'#1c3f66');pon('ColaTiburon',*une(G),'coraza',W,imp=1.4)
PARTES=[tabla,cola]
