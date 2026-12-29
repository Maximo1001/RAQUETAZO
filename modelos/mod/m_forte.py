from kit import *
# Do de Pecho: concha acustica dorada a la espalda con telon de terciopelo, notas que flotan y abanico de plumas.
TOPE=14000;CARISMA={'cab':1.12,'mano':1.10,'pecho':[1.06,1.06],'tripa':[1.04,1.04]}
OR,ON,RO,R2,CR,NE='#f4c04a','#a06a24','#c02444','#6a1028','#fff4dc','#241430'
def concha(col):
    c=bk(0,.56,.060);G=[];n=13;V=[];C=[];nu,nv=n*4+1,15
    f=lambda u,v:c+V3(sin(radians(-104+208*u)),.0,cos(radians(-104+208*u))*1.02)*(.05+.47*v*(1+.035*abs(sin(u*pi*n))*v))+V3(0,.050+.012*abs(sin(u*pi*n))*v-.11*v*v,0)
    V,F,u,v,ca=malla2(f,nu*2-1,nv,.012);w=np.abs(np.sin(u*pi*n));C=mix(hx(R2),hx(RO),np.clip(w*1.3,0,1));C=mix(C,hx('#ff7a8a'),np.clip((w-.80)*3,0,1)*v);C[w<.16]=hx(OR);C[v>.93]=hx(OR);C[(v>.70)&(v<.74)]=hx(OR);pon('ConchaAcustica',V,F,C,'tela',ESP,imp=1.6)
    for i in range(n): p=f((i+.5)/n,1.02);G.append((*bola(p,(.0235,.0190,.0235),9,13),OR if i%2 else CR))
    for s in(1,-1): p=c+V3(s*.10,.05,-.03);G.append((*tub([p+V3(cos(t)*r,0,sin(t)*r)*1. for t,r in zip(np.linspace(0,4*pi,40)*1.0,np.linspace(.055,.008,40))],lambda t:.0110*(1-.5*t),8),OR))
    pon('PerlasConcha',*une(G),'metal',ESP)
def notas(col):
    o=CFG['O'];c=V3(0,hue('spine01',0)[1]-.02,o[2]-.02);G=[]
    for a,rr,k,m in((-74,.40,1.,1),(-38,.47,.8,0),(42,.46,.9,1),(80,.42,.8,0)):
        a=radians(a);p=c+V3(sin(a)*rr,.03,cos(a)*rr);R=rot(0,12*np.sign(a),0);X=lambda x,z:p+R@V3(x*k,0,z*k);cc=[OR,'#ff7ab8','#ffffff'][int(rr*100)%3]
        if m: G+=[(*bola(X(-.034,-.046),(.0215*k,.012*k,.0165*k),9,13),cc),(*bola(X(.034,-.038),(.0215*k,.012*k,.0165*k),9,13),cc),(*tub([X(-.016,-.046),X(-.016,.052)],.0048*k,6),cc),(*tub([X(.052,-.038),X(.052,.060)],.0048*k,6),cc),(*tub([X(-.018,.050),X(.054,.058)],.0105*k,7),cc)]
        else: G+=[(*bola(X(0,-.046),(.0225*k,.012*k,.0170*k),9,13),cc),(*tub([X(.019,-.046),X(.019,.056)],.0048*k,6),cc),(*tub(spl([X(.019,.056),X(.050,.028),X(.042,-.008)],9),lambda t:.0085*k*(1-t)+.001,7),cc)]
    pon('NotasVuelo',*une(G),'luz',{'spine02':1},imp=1.3)
def plumas(col):
    y,zc,L=medidas();c=V3(-.225,y-.03,zc-.040);z0=nor(V3(-.62,-.78,0));x0=V3(-z0[1],z0[0],0);G=[]
    for i in range(9): a=radians(-66+132*i/8);d=x0*sin(a)+V3(0,0,1)*cos(a);G.append(pluma(c+d*.02+z0*.003*(i%2),d,z0,.215,.034,'#ff9ab8' if i%2 else '#ffc0d4',CR,None,.045,10))
    G.append((*bola(c+z0*.012,(.018,.018,.018),9,13),OR));pon('AbanicoPlumas',*une(G),'pelo',{'root':1},imp=1.4)
PARTES=[concha,notas,plumas]
