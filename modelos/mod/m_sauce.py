from kit import *
# Raiz y Rama: el bosque le crece encima. Cortinas de sauce que se mecen, hongos de luz y un zorzal en las astas.
TOPE=15000;CARISMA={'cab':1.10,'mano':1.08,'pie':1.08}
H1,H2,H3,H4,MA,FL='#2c7a3c','#4fae4a','#8ad65a','#d0f48a','#7a4e30','#ff9ac8'
def ramas(col):
    o=CFG['O'];y=hue('spine01',0)[1];n0=0
    for i,(a,l,z) in enumerate(((104,.98,.03),(132,1.12,.06),(164,1.20,.09),(196,1.20,.09),(228,1.12,.06),(256,.98,.03))):
        a=radians(a);d=V3(sin(a),-cos(a),0);b=V3(0,y+.02,o[2]+.14+z)+d*.115;P=spl([b-d*.05,b+d*.085+[0,0,.060],b+d*.150+[0,0,-l*.22],b+d*.175+[0,0,-l*.60],b+d*.215+[0,0,-l]],34);W=cadena(f'sau{i}','spine01',P[[4,12,19,26,33]],r=.03,g=5,k=6,kf=.5,d=.92,c=2|32|64);G=[(*tub(P,lambda t:.0110*(1-.7*t)+.0012,7),MA)];T=nor(np.gradient(P,axis=0));r=rs(i)
        for j in range(5,34):
            for s in(1,-1):
                x=nor(np.cross(T[j],d))*s;e=nor(x*.75+T[j]*.85+d*.25*(r.rand()-.2));G.append(pluma(P[j],e,d,.060+.030*r.rand(),.0120,[H1,H2,H3][(j+i+(s>0))%3],[H3,H4][j%2],None,.006,6)[:3])
            if j%6==2: G.append((*bola(P[j]+d*.014,(.0125,.0125,.010),6,9),FL))
        pon(f'Sauce{i}',*une(G),'cuerno',W,imp=1.25)
def hongos(col):
    for n,s in(('L',1),('R',-1)):
        a=hue('upperarm01.'+n,0);B={'upperarm01.'+n:.7,'shoulder01.'+n:.3};G=[];Q=[];r=rs(5+s)
        for i in range(6):
            q=a+V3(s*(.0+.030*(i%3)),-.045+.030*(i//2),.040-.008*(i%3));k=.7+.6*r.rand();d=nor(V3(s*.35,(i//2-1)*.25,1));R=base(d);G.append((*tub([q,q+d*.050*k],[.0105*k,.0080*k],9),'#f4e8cc'));V,F,_=torno(q+d*.050*k,[(.0,.026*k),(.018*k,.020*k),(.030*k,.004*k),(.026*k,-.004*k),(0,.002*k)],R,16);Q.append((V,F,np.repeat(np.array([hx('#c8fff0'),hx('#6af0d8'),hx('#2cc0c0'),hx('#a8fff0'),hx('#a8fff0')]),16,0)))
        pon('TallosHongo.'+n,*une(G),'cuerno',B);pon('SombrerosHongo.'+n,*une(Q),'luz',B)
PARTES=[ramas,hongos]
