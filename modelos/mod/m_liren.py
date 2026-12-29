from kit import *
# La elfa del hielo: alas de escarcha pequenas y copos que la siguen.
TOPE=9000;CARISMA={'cab':1.10,'mano':1.08,'pie':1.08}
HI,H2,BL,LI='#5ac8f0','#a8ecff','#ffffff','#b48aff'
def alas(col):
    for s,n in((1,'L'),(-1,'R')):
        c=bk(s*.030,.70,.045);G=[]
        for a,l,w in((28,.44,.045),(54,.50,.055),(82,.40,.050),(112,.28,.040)):
            a=radians(a);d=nor(V3(s*sin(a),.12,cos(a)));x=nor(np.cross(d,(0,1,0)));R=np.stack([x,d,np.cross(x,d)],1);G+=lamina([(0,.03),(w*.6,l*.30),(w,l*.55),(w*.35,l*.80),(0,l),(-w*.35,l*.80),(-w,l*.55),(-w*.6,l*.30)],c,R,.007,H2 if a<1.2 else HI,BL,.0042);G.append((*tub([c+d*.03,c+d*l*.9],.0045,6),LI))
        pon('AlaHielo.'+n,*une(G),'gema',ESP,imp=1.5)
def copos(col):
    o=CFG['O'];c=V3(0,hue('spine01',0)[1],o[2]-.10);G=[]
    for i in range(7):
        a=2*pi*i/7+.3;p=c+V3(sin(a)*.44,-cos(a)*.34,.16*sin(a*2+1));k=.034+.010*(i%2)
        for j in range(3): t=pi*j/3+a;d=V3(cos(t),0,sin(t));G.append((*tub([p-d*k,p+d*k],.0040,5),BL if j%2 else H2))
    pon('Copos',*une(G),'luz',{'spine03':1})
PARTES=[alas,copos]
PEGA=.055
