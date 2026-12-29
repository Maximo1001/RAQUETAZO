from kit import *
# Habla con las Manos: se pinto unas alas de tiza y son de verdad; caja invisible (marco), maleta y paloma.
TOPE=13000;CARISMA={'cab':1.11,'mano':1.20,'pie':1.10}
NE,N2,CR,RO,OR,GR='#16121e','#3a3448','#fffaf4','#e0283c','#f0c04a','#c8c0d4'
def alas(col):
    # alas de papel recortado, con el trazo negro dibujado
    for s,n in((1,'L'),(-1,'R')):
        c=bk(s*.055,.80,.065);G=[]
        for k,(m,l0,l1,w,dy) in enumerate(((8,.52,.26,.052,0),(7,.33,.17,.044,.014),(5,.19,.11,.034,.026))):
            for i in range(m): t=i/(m-1);a=radians(34+92*t);b=c+V3(s*.17*(1-t)+s*.03,dy,.115*(1-t)-.03*t);d=nor(V3(s*sin(a),.08,cos(a)));l=l0+(l1-l0)*t;G.append(pluma(b,d,V3(0,1,0),l,w,CR if (i+k)%2 else '#ece4f4','#ffffff',NE,.02,11));G.append((*tub([b+d*.02+[0,.006,0],b+d*l*.86+[0,.004,0]],[.0034,.0016],5),NE))
        P=spl([c,c+V3(s*.09,.02,.10),c+V3(s*.20,.02,.115)],12);G.append((*tub(P,lambda t:.026*(1-.5*t),10),CR));G.append((*tub(P+[0,.024,.004],.0042,5),NE));pon('AlaPapel.'+n,*une(G),'tela',ESP,imp=1.7)
def maleta(col):
    y,zc,L=medidas();p=V3(.278,y+.02,zc-.090);W=cadena('male','pelvis',[p+[-.04,0,.15],p+[0,0,.07],p+[0,0,-.05]],r=.07,g=8,k=9,kf=.45,d=.88,c=64);R=rot(0,0,66);v=Vol(p-.14,p+.14,.0054);v.mas(v.caja(p,(.100,.034,.066),.010,R));V,F=v.malla(1);u=(V-p)@R;C=np.tile(hx(RO),(len(V),1));C[np.abs(np.abs(u[:,0])-.060)<.009]=hx(NE);C[np.abs(u[:,2]-.012)<.004]=hx(NE);C[(np.abs(u[:,0])>.082)&(np.abs(u[:,2])>.048)]=hx(OR);C[(np.hypot(u[:,0]+.015,u[:,2]+.022)<.021)]=hx(CR);C[(np.hypot(u[:,0]-.028,u[:,2]+.030)<.015)]=hx(OR);pon('Maleta',V,F,C,'cuero',W,imp=1.3);pon('AsaMaleta',*une([(*tub(spl([p+R@V3(-.030,0,.064),p+R@V3(-.024,0,.092),p+R@V3(.024,0,.092),p+R@V3(.030,0,.064)],12),.0065,7),NE)]),'cuero',W)
def paloma(col):
    a=hue('upperarm01.R',0)+V3(-.012,-.010,.108);B={'upperarm01.R':.6,'shoulder01.R':.4};R=rot(0,0,-30);X=lambda x,y,z:a+R@V3(x,y,z);v=Vol(a-.11,a+.11,.0038);v.mas(v.ell(a,(.031,.046,.031),R));v.mas(v.ell(X(0,-.036,.036),(.0205,.0225,.021),R),.016);v.mas(v.tubo([X(0,.034,.0),X(0,.080,-.012)],[.020,.017]),.01);V,F=v.malla();N=nrm(V,F);G=[(V,F,mix(hx('#b8b0cc'),hx('#ffffff'),np.clip(N[:,2]*.7+.6,0,1))),(*tub([X(0,-.056,.036),X(0,-.074,.031)],[.0055,.0006],7),RO)]
    for s in(1,-1): G.append((*bola(X(s*.0150,-.046,.043),.0042,6,8),NE));G+=[pluma(X(s*.028,-.012+.012*i,.012-.006*i),R@nor(V3(s*.10,1,-.10)),R@V3(s,0,.2),.074,.0125,'#ffffff','#d8d0e8',None,.01,6) for i in range(3)]
    G.append((*tub(spl([X(-.012,-.070,.030),X(0,-.074,.026),X(.030,-.080,.036)],7),.0022,5),'#3a8a4c'));G+=[pluma(X(.030,-.080,.036),nor(V3(cos(t),.1,sin(t))),V3(0,-1,0),.017,.006,'#5ac86a','#a8f07a',None,.0,4) for t in(.2,1.3,2.4)];pon('Paloma',*une(G),'pelo',B,imp=1.5)
PARTES=[alas,maleta,paloma]
PEGA=.055
