from kit import *
# Sin Paracaidas: el avion que mejor le volo es el que lleva puesto. Alas remendadas, helice de verdad y un avioncito de papel del que no habla.
QUITA=('planeador','mochilaV');TOPE=17000;CARISMA={'cab':1.12,'mano':1.12,'pie':1.20}
RO,CR,OR,ON,MA,M1,AZ='#d83a30','#fbeed0','#f0b83c','#9c6420','#8a5630','#54301c','#2f7a9c'
def alas(col):
    c=bk(0,.84,.070);G=[];T=[]
    for s in(1,-1):
        for k,(dz,lar,inc) in enumerate(((.075,.50,.16),(-.060,.42,.05))):
            A=c+V3(s*.045,.012,dz);d=nor(V3(s*1,.10,inc));ch=nor(V3(0,.12,-1));o=nor(np.cross(d,ch));o=o if o[1]>0 else -o
            def f(u,v): w=.150*(1-.30*u**2);return A+d*lar*u*(1-.10*(2*v-1)**2)+ch*(w*(v-.30))+o*(.016*sin(v*pi)+.006*sin(u*pi*6))
            V,F,u,v,ca=malla2(f,37,13,.010)
            if (nrm(V,F)[:37*13]@o).mean()<0: V,F,u,v,ca=malla2(f,37,13,-.010);F=[q[::-1] for q in F]
            C=np.tile(hx(CR if k else RO),(len(V),1));C[(u>.62)&(u<.74)]=hx(CR if not k else RO);C[(np.abs((u*6)%1-.5)>.45)]*=.82
            if not k: C[np.hypot((u-.40)*3.2,(v-.5))<.30]=hx(CR);C[np.hypot((u-.40)*3.2,(v-.5))<.16]=hx(AZ)
            C[(np.abs(u-.86)<.05)&(np.abs(v-.42)<.2)]=hx('#5aa06a' if s>0 else '#e8a83c');T.append((V,F,C));G.append((*tub([np.array(f(t,.02)) for t in np.linspace(0,1,20)],.0085,8),MA));G.append((*tub([np.array(f(1.,t)) for t in np.linspace(0,1,8)],.0070,7),MA))
        for t in(.35,.80): p=c+V3(s*(.045+.50*t),.012+.05*t,.075+.08*t);q=c+V3(s*(.045+.42*t*1.02),.012+.042*t,-.060+.021*t);G.append((*tub([p,q],.0065,7),M1));
        G.append((*tub([c+V3(s*.22,.034,.110),c+V3(s*.38,.045,-.043)],.0026,5),'#c8c8d8'));G.append((*tub([c+V3(s*.38,.05,.136),c+V3(s*.20,.03,-.052)],.0026,5),'#c8c8d8'))
    pon('Biplano',*une(T),'tela',ESP,imp=1.7);pon('Largueros',*une(G),'cuerno',ESP)
    # motor en estrella con helice
    m=c+V3(0,.050,.010);R=base(V3(0,1,0));G=[torno(m,[(.058,-.05),(.064,.0),(.050,.040),(.030,.052)],R,22,cols=[M1,ON,OR,OR])]
    for i in range(7): a=2*pi*i/7;d=R[:,0]*cos(a)+R[:,1]*sin(a);G.append((*tub([m+d*.052,m+d*.094],[.0165,.0145],10),'#8a94b0'));[G.append((*aro(m+d*(.062+.011*j),base(d),.0172,.0036,12,5),'#c8d0e4')) for j in range(3)]
    pon('Motor',*une(G),'metal',ESP);e=m+V3(0,.070,0);G=[(*bola(e+[0,.004,0],(.020,.026,.020),9,14),RO)]
    for s in(1,-1): d=nor(V3(.80*s,0,.60*s));P=[e+d*.18*t+V3(0,.006*sin(t*3),0) for t in np.linspace(0,1,14)];V,F=tub(P,lambda t:.008+.022*sin(pi*(.08+.86*t)),10,up=(0,1,0),forma=lambda q:(.28,1));t=np.repeat(np.linspace(0,1,14),10);C=np.tile(hx(MA),(len(V),1));C[t>.78]=hx(OR);C[(t>.70)&(t<=.78)]=hx(RO);G.append((V,F,C))
    pon('Helice',*une(G),'cuerno',ESP);pon('ArnesVuelo',*une(correas_esp(M1,.115,.013)),'cuero',ESP)
def papel(col):
    y,zc,L=medidas();o=CFG['O'];b=o+V3(-.105,.030,.300);p=b+V3(-.060,-.040,.120);G=[(*tub(spl([b,b+[-.01,-.01,.06],p],10),.0026,5),'#c8c8d8')];R=nor(V3(-.35,-1,.18));sd=nor(np.cross(R,(0,0,1)));up=np.cross(sd,R)
    for s in(1,-1): V=np.array([p+R*.075,p-R*.050+sd*s*.058+up*.020,p-R*.050+sd*s*.008+up*.012,p-R*.045-up*.026]);V=np.vstack([V,V+up*.003+sd*s*.002]);G.append((V,[(0,1,2),(0,2,3),(6,5,4),(7,6,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],'#ffffff' if s>0 else '#c8d8f0'))
    pon('AvionPapel',*une(G),'tela','head')
PARTES=[alas,papel]
