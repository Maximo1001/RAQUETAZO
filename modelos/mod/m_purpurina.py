from kit import *
# Fiebre del sabado: capa de lentejuelas arcoiris, estrella de bombillas gigante a la espalda y boa de plumas rosa.
TOPE=16000;CARISMA={'cab':1.14,'mano':1.16,'pie':1.22,'pecho':[1.04,1.04]}
RS,OR,CI,MO,BL,NA,NE='#ff4aa8','#ffd23a','#3af0f0','#9a4af0','#ffffff','#ff8a2a','#1c1430'
def estrella(col):
    c=bk(0,.78,.140)+V3(0,0,.13);r=.54;P=[(sin(pi*i/5)*(r if i%2==0 else r*.46),cos(pi*i/5)*(r if i%2==0 else r*.46)) for i in range(10)];G=[]
    for k,(e,cc,g) in enumerate(((1.,OR,.014),(.86,RS,.020),(.62,MO,.026),(.38,CI,.032))): G+=lamina([(x*e,z*e) for x,z in P],c,TRASERO,g,cc)
    pon('EstrellaDisco',*une(G),'coraza',ESP,imp=1.4);B=[];n=8
    for i in range(10):
        a,b=np.array(P[i])*.93,np.array(P[(i+1)%10])*.93
        for j in range(4):
            q=a+(b-a)*j/4
            for e in(1,-1): B.append((*bola(c+V3(q[0],e*.020,q[1]),(.0155,.0125,.0155),8,11),'#fff8c0' if (i*4+j)%2 else '#ffb84a'))
    pon('BombillasDisco',*une(B),'luz',ESP,imp=1.5);H=[]
    for i in range(10): a=pi*i/5+pi/10;d=V3(sin(a),0,cos(a));H.append((*tub([c+d*.38,c+d*.62],[.0085,.0006],5),[CI,RS,OR][i%3]))
    pon('RayosDiscoP',*une(H),'luz',ESP)
def capa_(col):
    o=CFG['O'];y=hue('spine01',0)[1];K=[hx(q) for q in('#ff3a6a','#ff8a2a','#ffd83a','#4ae07a','#3ac8f0','#6a5af0','#c84af0')]
    def f(u,v): a=radians(78+204*u);r=.215+.30*v**1.25;w=(.004+.030*v)*sin(u*pi*11);return V3(sin(a)*(r+w),y+.055-cos(a)*(r*.9+w)+.12*v*max(0,-cos(a)),o[2]+.005-1.08*v+.022*sin(u*pi*11)*(v>.9))
    def fc(u,v,ca,V):
        k=(v*9+1.3*np.abs(u-.5)*2)%7;i=np.floor(k).astype(int)%7;C=np.array(K)[i];r=rs(3).rand(len(u));C=mix(C,np.ones(3),(r>.80)*.65);C=mix(C,C*.55,(r<.20)*.8);C[(u<.02)|(u>.98)|(v>.975)]=hx(BL);C[ca==1]=np.where((rs(4).rand(len(u))>.9)[:,None],hx(BL),hx('#e84aa8'))[ca==1];return C
    capa('disc',f,(.08,.29,.5,.71,.92),117,44,fc,'spine01',5,.007,n='CapaLentejuelas',c=2|32|64,k=8,g=5,mat='metal',imp=1.6)
def boa(col):
    y=hue('spine01',0)[1];o=CFG['O'];z=hue('upperarm01.L',0)[2]+.055;r=rs(2)
    A=[(.120,y-.255,z-.30),(.150,y-.215,z-.10),(.165,y-.100,z+.015),(.120,y+.060,z+.045),(0,y+.105,z+.055),(-.120,y+.060,z+.045),(-.165,y-.100,z+.015),(-.150,y-.215,z-.10),(-.120,y-.255,z-.30)];P=spl(A,46);G=[]
    for i,p in enumerate(P):
        d=nor(P[min(45,i+1)]-P[max(0,i-1)]);R=base(d)
        for j in range(7): t=2*pi*j/7+i*.8;x=R[:,0]*cos(t)+R[:,1]*sin(t);G.append(pluma(p,nor(x+d*.35*(r.rand()-.5)+V3(0,0,-.15)),d,.052+.014*r.rand(),.0165,RS if (i+j)%3 else '#d8248a','#ffc0e4',None,.02,4))
    pon('Boa',*une(G),'pelo',cerca(TR,.07),imp=1.9)
PARTES=[estrella,capa_,boa]
