from kit import *
# Mecha Corta: un haz de cohetes le sale de la espalda como un pavo real, con las mechas ya encendidas.
TOPE=16000;CARISMA={'cab':1.13,'mano':1.14,'pie':1.24}
RO,R1,AM,CR,NE,MO='#e83430','#8a1420','#ffd23c','#fff0d8','#1c1828','#8a3ad0'
def cohetes(col):
    c=bk(0,.46,.115);G=[];Q=[]
    for i,(a,l,k) in enumerate(((-64,.38,1.),(-42,.47,1.12),(-20,.42,.95),(4,.54,1.25),(27,.44,1.),(48,.48,1.1),(68,.37,.95))):
        a=radians(a);d=nor(V3(sin(a),.14+.03*(i%2),cos(a)));p=c+d*.10+V3(0,.020*(i%2),0);e=p+d*l;c1,c2=((RO,AM),(NE,RO),(MO,CR),(RO,CR),('#2c7ad0',AM),(NE,AM),(RO,MO))[i];G.append((*tub([c,e-d*.05],.0068,7),'#c89858'));r=.030*k;b=e-d*.150*k;P=[b+d*.150*k*t for t in np.linspace(0,1,15)];V,F=tub(P,r,14);t=np.repeat(np.linspace(0,1,15),14);q=np.tile(np.linspace(0,2*pi,14,endpoint=False),15);G.append((V,F,np.where((np.sin(t*13+q)>0)[:,None],hx(c1),hx(c2)) if i%2 else np.where(((t*5).astype(int)%2==0)[:,None],hx(c1),hx(c2))));G.append((*tub([e-d*.002,e+d*.020,e+d*.080*k],[r*1.25,r*1.05,.001],14),c2));G.append((*aro(e,base(d),r*1.1,.0045,18,6),AM))
        R=base(d);m=nor(R[:,0]+R[:,1]*.3);P=spl([b,b-d*.03+m*.02,b-d*.05+m*.055],8);G.append((*tub(P,.0036,5),CR));Q+=[(*bola(P[-1],.0100,7,10),'#ffe88a')]+[(*tub([P[-1],P[-1]+nor(V3(cos(w),.4,sin(w)))*.030],[.0036,.0005],5),'#ff9a2a') for w in np.linspace(0,2*pi,7)[:-1]]
    pon('Cohetes',*une(G),'coraza',ESP,imp=1.5);pon('Chispas',*une(Q),'luz',ESP);G=[torno(c,[(.062,-.175),(.070,-.165),(.074,.03),(.082,.040),(.070,.044)],m=20,cols=[R1,RO,RO,AM,AM])]
    for z in(-.13,-.02): G.append((*aro(c+[0,0,z],np.eye(3),.074,.0085,24,8),NE))
    G+=lamina([(-.030,-.034),(.030,-.034),(.030,.034),(-.030,.034)],c+[0,.074,-.075],TRASERO,.005,CR,NE,.0045);G+=llama(c+[0,.082,-.095],.046,.012,(RO,'#ff8a2a',AM),1);pon('Carcaj',*une(G),'cuero',ESP);pon('CorreasCo',*une(correas_esp(NE,.115,.013)),'cuero',ESP)
PARTES=[cohetes]
