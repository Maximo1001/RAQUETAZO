from kit import *
# Muro de sonido: dos altavoces gigantes como alas, ecualizador encendido y rayos en las hombreras.
TOPE=11500;CARISMA={'cab':1.12,'mano':1.14,'pie':1.22}
NE,N2,RS,AM,CI,VI='#16142a','#34305a','#ff3a9c','#ffe03a','#3af0f0','#8a4af0'
def altavoces(col):
    for s,n in((1,'L'),(-1,'R')):
        c=bk(s*.235,.92,.085)+V3(0,.0,.075);R=rot(0,s*17,s*24);v=Vol(c-.23,c+.23,.0065);v.mas(v.caja(c,(.094,.070,.152),.016,R));V,F=v.malla(1);u=(V-c)@R;C=np.tile(hx(NE),(len(V),1));C[(np.abs(u[:,0])>.080)&(np.abs(u[:,2])>.136)]=hx(AM);C[(np.abs(u[:,2]-.002)<.006)]=hx(RS);pon('Bafle.'+n,V,F,C,'coraza',ESP,imp=1.2)
        for e in(-1,1):   # conos por las dos caras: se ven de frente y desde la pista
            Q=R@np.stack([V3(e,0,0),V3(0,0,1),V3(0,e,0)],1)
            for z,r in((-.066,.070),(.080,.046)):
                p=c+R@V3(0,e*.070,z);V,F,_=torno(p,[(r*1.08,-.004),(r*1.08,.010),(r*.92,.014),(r*.86,.004),(r*.40,-.006),(r*.36,.010),(0,.018)],Q,24);k=np.repeat(np.arange(7),24);C=np.array([hx(q) for q in(RS if s>0 else CI,RS if s>0 else CI,'#ffffff',N2,NE,AM,AM)])[k];pon(f'Cono{e}{z}.'+n,V,F,C,'metal',ESP,imp=1.2)
        G=[];T=c+R@V3(0,0,.158)
        for i in range(6): x=-.068+.027*i;h=(.030,.062,.044,.080,.052,.034)[i if s>0 else 5-i];G+= [(*tub([T+R@V3(x,0,.004+.016*j),T+R@V3(x,0,.016+.016*j)],.0095,4),[CI,'#6af05a',AM,RS,RS][min(4,j)]) for j in range(int(h/.016))]
        pon('Ecualizador.'+n,*une(G),'luz',ESP,imp=1.2)
        G=[(*tub([bk(s*.10,.86,.03),c+R@V3(-s*.06,-.02,-.02)],.0145,10),'#c8ccE0'.lower()),(*tub([bk(s*.09,.66,.03),c+R@V3(-s*.06,-.02,-.10)],.0145,10),'#c8cce0')];pon('Soporte.'+n,*une(G),'metal',ESP)
def rayos(col):
    for s,n in((1,'L'),(-1,'R')):
        a=hue('upperarm01.'+n,0);B={'upperarm01.'+n:.6,'shoulder01.'+n:.4};R=np.stack([V3(s,0,0),V3(0,0,1),V3(0,-s,0)],1)@rot(0,0,-22);G=rayo(a+V3(s*.055,-.045,.085),.17,.11,.018,AM,R) if 0 else lamina([(.02,.10),(-.045,-.005),(-.008,.0),(-.03,-.09),(.05,.022),(.012,.018)],a+V3(s*.050,-.062,.060),R,.016,AM,'#ffffff',.005);pon('Rayo.'+n,*une(G),'coraza',B,imp=1.4)
def cable(col):
    y,zc,L=medidas();a=V3(.17,y+.10,zc-.02);P=spl([bk(.13,.30,.03),a+[.05,.05,.02],a+[.09,.04,-.14],a+[.07,.05,-.34],a+[.09,.0,-.46]],30);W=cadena('jack','pelvis',P[[8,15,22,29]],r=.02,g=7,k=5,d=.92);t=np.linspace(0,1,30);P=P+np.stack([np.cos(t*70)*.014*(t>.15),np.sin(t*70)*.014*(t>.15),0*t],1);Q=spl(P,120);pon('CableJack',*une([(*tub(Q,.0062,6),CI),(*tub([Q[-1],Q[-1]-[0,0,.045]],[.0125,.0105],10),NE),(*tub([Q[-1]-[0,0,.045],Q[-1]-[0,0,.080]],[.0060,.0040],8),AM)]),'coraza',W)
PARTES=[altavoces,rayos,cable]
