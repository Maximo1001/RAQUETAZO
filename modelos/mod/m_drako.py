from kit import *
# Sangre Caliente: el crater donde duerme se le ha quedado pegado a la espalda. Antifaz de siesta en la frente y mirada de recien levantado.
QUITA=OJOS;TOPE=17000;CARISMA={'cab':1.42,'baja':.020,'pecho':[1.18,1.16],'tripa':[1.08,1.10],'brazo':1.18,'mano':1.26,'pierna':1.1,'pie':1.20}
RJ=pal('#3a0c18','#7a1620','#c42c28','#f05a34','#ffb070');NE=pal('#140e18','#2a1c28','#46303a','#6c4a50','#a07a78');LA,L2='#ff7a1c','#ffe05a'
def cara(col):
    Q=mirada(('#ffe15a','#ff9a24'),('#ffd23a','#e0401c'),'#1a0810',(20,52),1,RJ,(.30,.06),(20,24),-.52,'#3a0c18',1.06,.34,-.02)
    for s,n in((1,'L'),(-1,'R')): c,r=Q[n];k=r*(.22 if s>0 else 0);ceja(n,[c+[-s*r*.9,-r*.75,r*.72],c+[s*r*.1,-r*.85,r*1.02+k],c+[s*r*1.2,-r*.2,r*1.30+k],c+[s*r*2.0,r*.8,r*1.75+k]],r*.42,'#3a0c18','coraza',.8)
    a=(Q['L'][0]+Q['R'][0])/2;r=Q['L'][1];G=[]   # antifaz de dormir subido a la frente
    for s in(1,-1): c=a+V3(s*r*1.12,r*.35,r*2.75);R=base(nor(V3(s*.30,-.72,.68)));V,F=bola(c,(r*1.18,r*.86,r*.30),12,20,R);u=(V-c)@R;C=np.tile(hx('#4a2c8c'),(len(V),1));C[np.hypot(u[:,0]/(r*1.18),u[:,1]/(r*.86))>.86]=hx('#ffd23a');G.append((V,F,C));G.append((*tub(spl([c+R@V3(-r*.62,0,r*.30),c+R@V3(0,-r*.30,r*.36),c+R@V3(r*.62,0,r*.30)],10),r*.075,6),'#ffd23a'))
    G.append((*tub([a+V3(-r*.4,r*.0,r*2.95),a+V3(r*.4,r*.0,r*2.95)],r*.26,8),'#4a2c8c'));pon('AntifazSiesta',*une(G),'tela','head',imp=1.3)
def crater(col):
    c=bk(0,.80,.060);v=Vol(c+[-.26,-.10,-.30],c+[.26,.26,.24],.0066);R=rot(-38,0,0)
    v.mas(v.tubo([c+R@V3(0,0,-.05),c+R@V3(0,0,.06),c+R@V3(0,0,.150)],[.170,.135,.088]),.02);v.mas(v.tubo([c+R@V3(.115,.01,-.05),c+R@V3(.125,.02,.055)],[.090,.048]),.03);v.mas(v.tubo([c+R@V3(-.120,.02,-.08),c+R@V3(-.130,.03,.020)],[.085,.040]),.03);v.mas(v.ell(c+[0,.02,-.16],(.150,.090,.110)),.05)
    v.menos(v.tubo([c+R@V3(0,0,.10),c+R@V3(0,0,.26)],[.050,.074]),.012);v.menos(v.tubo([c+R@V3(.125,.02,.04),c+R@V3(.128,.02,.12)],[.020,.034]),.008);v.menos(v.tubo([c+R@V3(-.130,.03,.005),c+R@V3(-.133,.03,.08)],[.017,.028]),.008);v.D=v.D+(.010*ruido(v.P,28,3)+.007*ruido(v.P,55,1)).astype(np.float32);V,F=v.malla();N=nrm(V,F);C=sombra(V,N,NE,16);g=np.abs(ruido(V,17,7))+.35*np.abs(ruido(V,34,2));m=np.clip((.13-g)*16,0,1);C=mix(C,hx(LA),m);C=mix(C,hx(L2),np.clip((.055-g)*30,0,1));pon('Crater',V,F,C,'cuerno',ESP,imp=1.7)
    G=[(*bola(c+R@V3(0,0,.108),(.052,.052,.014),8,20,R),L2),(*bola(c+R@V3(.125,.02,.048),(.019,)*3,8,12),LA),(*bola(c+R@V3(-.130,.03,.012),(.016,)*3,8,12),LA)]
    for a,l in((.6,.17),(2.6,.20),(4.4,.14)): d=R@V3(cos(a),sin(a),0);p=c+R@V3(0,0,.150)+d*.078;G.append((*tub(spl([p-d*.030-R[:,2]*.02,p+d*.012,p+d*.045-R[:,2]*l*.5,p+d*.075-R[:,2]*l],16),lambda t:.0150*(1-.4*t)*(1+.7*(t>.85)),9),LA));G.append((*tub(spl([p-d*.030-R[:,2]*.018,p+d*.016+[0,0,.004],p+d*.050-R[:,2]*l*.45],12),.0062,7),L2))
    pon('Lava',*une(G),'luz',ESP,imp=1.3);h=c+R@V3(0,0,.22);pon('Humo',*une([(lambda q,k:(lambda V,F:(V,F,mix(hx('#4a3a4a'),hx('#c8b0b0'),np.clip(nrm(V,F)[:,2]*.7+.5,0,1))))(*bola(q,(k,k,k*.88),10,14)))(h+V3(.03*sin(i*1.9),.03*i,.045*i),.030+.011*i) for i in range(5)]),'pelo',ESP)
PARTES=[cara,crater]
