# Penumbra: el astrolabio que lo encerraba, ahora suyo. Esferas armilares, zodiaco de oro y diez planetas cautivos.
OR,O2,ON,MO,CI,RS,NE='#ffcc4a','#fff2b0','#9c6424','#5a34b0','#6af0ff','#ff7ac8','#1c1238'
def armilar(r,R,g,col,marc,n):
    G=[(*tub([R@V3(cos(t)*r,sin(t)*r,0) for t in np.linspace(0,2*pi,97)],g,8,cap=False,up=tuple(R[:,2]),forma=lambda q:(.45,1.6)),col)]
    for i in range(n): t=2*pi*i/n;d=R@V3(cos(t),sin(t),0);G.append((*tub([d*(r-g*1.3),d*(r+g*1.6)],g*(.34 if i%3 else .55),6),marc))
    return G
A=armilar(1.42,rot(-47,0,10),.036,OR,ON,36)+armilar(1.58,rot(-40,0,-16),.030,'#c8b4ff',MO,30);pon('e3' if 0 else 'r1' if 'r1' in BN and 0 else 'cab',A,'metal',None,'armilarO',ao='arm')
G=[];K=[]
for i,(t,r,k,c1,c2,an) in enumerate(((.4,1.42,.130,'#ff8a4a','#ffe0a0',1),(2.3,1.42,.085,'#4ac8f0','#e0ffff',0),(4.1,1.42,.105,'#8ae05a','#f4ffb0',0),(5.4,1.42,.070,'#ff5a7a','#ffc0c8',0),(1.1,1.58,.095,'#c87af0','#ffd0ff',2),(3.0,1.58,.120,'#e8b04a','#fff4c0',0),(4.9,1.58,.075,'#7a8af0','#e0e4ff',2))):
    R=rot(-47,0,10) if r<1.5 else rot(-40,0,-16);p=R@V3(cos(t)*r,sin(t)*r,0);V,F=bola(p,k,18,26);q=(V-p)/k;C=mix(hx(c1),hx(c2),np.clip(.5+.8*np.sin(q[:,1]*8+1.3*np.sin(q[:,0]*3+i)),0,1));G.append((V,F,C))
    if an: Q=rot(70+20*an,20*an,0);G.append((*tub([p+Q@V3(cos(a),sin(a),0)*k*1.65 for a in np.linspace(0,2*pi,41)],k*.28,8,cap=False,up=tuple(Q[:,2]),forma=lambda q:(.16,1)),OR if an==1 else CI))
pon('cab',G,'brillo',.6,'planetasO',ao='arm')
G=[];Z=[]   # corona de oro por detras del marco: rayos de eclipse
for i in range(24):
    a=2*pi*i/24;d=V3(sin(a),cos(a),0);x=V3(cos(a),-sin(a),0);l=.62 if i%2==0 else .36;G+=lamina([(-.075,0),(.075,0),(.052 if i%2==0 else .03,l*.5),(0,l),(-.052 if i%2==0 else -.03,l*.5)],d*.98+V3(0,0,-.34),np.stack([x,d,np.cross(x,d)],1),.024,OR if i%2==0 else '#7a4ad8',O2 if i%2==0 else CI,.011)
    if i%4==0: Z.append((*bola(d*1.66+V3(0,0,-.34),.052,9,13),CI if i%8 else RS))
G.append((*tub([V3(sin(a)*1.02,cos(a)*1.02,-.34) for a in np.linspace(0,2*pi,73)],.050,9,cap=False),ON));pon('cab',G,'metal',None,'eclipseO',ao='arm');pon('cab',Z,'luz',0,'puntasO')
