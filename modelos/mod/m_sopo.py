from kit import *
# La Campana: carga la campana del templo como si fuera un caparazon. Bronce viejo con dragones, tronco para tocarla y un pajaro que anida encima.
TOPE=16000;CARISMA={'cab':1.42,'baja':.030,'pecho':[1.24,1.22],'tripa':[1.42,1.46],'cadera':[1.28,1.26],'brazo':1.30,'mano':1.38,'pierna':1.24,'pie':1.28}
BR=pal('#1c3a34','#3a6a52','#8a7a3c','#d0a44c','#ffe6a0');RO,OR='#d83a30','#f0b83c'
def campana(col):
    c=bk(0,.52,.200);R=rot(-14,0,0);pr=[(.0,.225),(.070,.218),(.118,.190),(.142,.140),(.150,.06),(.158,-.06),(.174,-.140),(.196,-.176),(.200,-.196),(.176,-.196),(.160,-.150),(.140,.0),(0,.10)];V,F,_=torno(c,pr,R,44);N=nrm(V,F);u=(V-c)@R;C=sombra(V,N,BR,14);C=mix(C,BR[1],np.clip(ruido(V,16,4)*1.6-.45,0,1)*.7);a=np.arctan2(u[:,1],u[:,0]);k=np.repeat(np.arange(len(pr)),44);C[k>=9]=hx('#2a2018')
    pon('CampanaGrande',V,F,C,'metal',ESP,imp=1.5);G=[]
    for z,r,g in((.150,.140,.0072),(.045,.153,.0085),(-.085,.164,.0085),(-.176,.196,.0110)): G.append((*tub([c+R@V3(cos(t)*r,sin(t)*r,z) for t in np.linspace(0,2*pi,49)],g,8,cap=False),'#e8bc5c'))
    for f_ in range(3):   # botones del bronce
        for i in range(18): t=2*pi*i/18;z=.125-.030*f_;r=.146+.004*f_;G.append((*bola(c+R@V3(cos(t)*r,sin(t)*r,z),(.0095,)*3,6,9),'#c89a44'))
    e=c+R@V3(0,.172,-.020);G+=[(*tub([e,e+R@V3(0,.010,0)],[.040,.038],22),'#ffe08a')]
    for i in range(8): t=2*pi*i/8;p=e+R@V3(cos(t)*.052,-.004,sin(t)*.052);G.append((*bola(p,(.017,.012,.017),8,12),'#d0a44c'))
    G.append((*tub(spl([c+R@V3(-.042,0,.215),c+R@V3(-.046,0,.262),c+R@V3(0,0,.290),c+R@V3(.046,0,.262),c+R@V3(.042,0,.215)],18),lambda t:.0165*(1+.3*sin(t*20)*.4),10),'#c89a44'));pon('Relieves',*une(G),'metal',ESP,imp=1.2)
    P=spl([(s_*.0,0,0) for s_ in(0,0)] ,2) if 0 else None;G=[]   # soga gorda que la abraza y cruza el pecho
    y,zc,L=medidas()
    for s in(1,-1):
        Q=spl([c+R@V3(s*.150,-.02,.075),(s*.215,y+.05,zc+L*1.12),(s*.190,y-.110,zc+L*1.04),(s*.205,y-.225,zc+L*.62),(s*.265,y-.10,zc+L*.26),c+R@V3(s*.165,-.04,-.10)],50);V,F=tub(Q,.0225,9);t=np.repeat(np.arange(50),9);q=np.tile(np.arange(9),50);G.append((V,F,np.where((np.sin(t*1.5+q*.7)>0)[:,None],hx('#f4e4bc'),hx('#c8a468'))))
    pon('SogaCampana',*une(G),'tela',ESP)
def tronco(col):
    c=bk(.05,.06,.300);d=nor(V3(1,0,.10));P=[c+d*t for t in np.linspace(-.30,.30,24)];V,F=tub(P,lambda t:.034*(1+.05*sin(t*40)),14);N=nrm(V,F);C=sombra(V,N,pal('#3a2010','#6a4020','#9c6434','#c88c50','#f0c088'),26);G=[(V,F,C)]
    for s in(1,-1): G.append((*tub([c+d*s*.300,c+d*s*.304],[.030,.030],16),'#f0d0a0'));G.append((*aro(c+d*s*.304,base(d),.017,.0024,18,5),'#a86a3a'));G.append((*aro(c+d*s*.17,base(d),.036,.0085,20,8),RO));G.append((*tub(spl([c+d*s*.17+[0,0,.036],c+d*s*.12+[0,-.02,.11]],8),.0075,7),RO))
    pon('Badajo',*une(G),'cuerno',{'spine04':.7,'spine03':.3})
def pajaro(col):
    c=bk(0,.52,.200)+rot(-14,0,0)@V3(.0,0,.300)+V3(0,0,.036);v=Vol(c-.075,c+.085,.0036);v.mas(v.ell(c,(.030,.040,.030)));v.mas(v.ell(c+[0,-.022,.028],(.022,.022,.021)),.02);v.mas(v.tubo([c+[0,.030,.006],c+[0,.066,.022]],[.014,.007]),.012);V,F=v.malla();N=nrm(V,F);C=sombra(V,N,pal('#1c3a6a','#2c68b8','#4a9cf0','#9cd0ff','#e8f8ff'),30);C=mix(C,hx('#ff9a5a'),np.clip(-N[:,1]*2-.6,0,1)*(V[:,2]<c[2]+.016));G=[(V,F,C),(*tub([c+[0,-.040,.026],c+[0,-.058,.022]],[.007,.0008],7),OR)]
    for s in(1,-1): G.append((*bola(c+[s*.015,-.036,.034],.0055,6,8),'#120c18'));G.append((*bola(c+[s*.0165,-.0405,.036],.0018,4,6),'#ffffff'))
    for i in range(14): a=2*pi*i/14;G.append((*tub([c+V3(cos(a)*.034,sin(a)*.034,-.030),c+V3(cos(a+.9)*.038,sin(a+.9)*.038,-.022)],.0042,5),['#8a5a30','#c89858'][i%2]))
    pon('Pajaro',*une(G),'pelo',ESP)
PARTES=[campana,tronco,pajaro]
