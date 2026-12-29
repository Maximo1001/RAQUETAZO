from kit import *
# Colmillo de Hierro: costillar de bestia y dos colmillos de mamut a la espalda, con jirones de estandarte rojo.
TOPE=14000;CARISMA={'cab':1.12,'brazo':1.14,'mano':1.20,'pecho':[1.08,1.06],'pie':1.18,'pierna':1.06}
HU=pal('#5a4634','#94785a','#ccb088','#f0dcb4','#fffbe8');RO,OR,NE='#d82434','#e8b04a','#241a1e'
def colmillos(col):
    c=bk(0,.72,.090);G=[];A=[];
    for s in(1,-1):
        for k,(L,r) in enumerate((([(.04,.0,-.02),(.20,.06,.02),(.36,.05,.16),(.40,-.03,.40),(.30,-.10,.58)],.044),([(.04,.0,-.16),(.17,.05,-.16),(.29,.05,-.06),(.32,-.02,.10)],.029),([(.04,.0,-.28),(.14,.04,-.30),(.23,.04,-.24),(.25,-.02,-.12)],.022))):
            P=spl([c+V3(s*x,y,z) for x,y,z in L],44);V,F=tub(P,lambda t:r*(1-t)**.62*(.85+.15*min(1,t*6))+.0008,13);t=np.repeat(np.linspace(0,1,44),13);C=mix(hx(HU[1]) if 0 else HU[1],HU[3],np.clip(t*1.8,0,1));C=mix(C,HU[4],np.clip(t*3-1.9,0,1));C=mix(C,HU[0],(np.sin(t*70)>.86)*.55*(t<.55));C=np.vstack([C,np.tile(HU[3],(len(V)-len(C),1))]) if len(V)>len(C) else C;G.append((V,F,C[:len(V)]))
            for q in((.16,.30) if k==0 else (.22,)): i=int(q*43);A.append((*aro(P[i],base(nor(P[i+1]-P[i-1])),r*.98*(1-q)**.62+.004,.0085,18,7),OR if k==0 else RO))
    pon('Colmillos',*une(G),'cuerno',ESP,imp=1.7);pon('ArosColmillo',*une(A),'metal',ESP);v=Vol(c+[-.09,-.06,-.36],c+[.09,.09,.10],.0062)
    for i in range(6): v.mas(v.ell(c+[0,.015,.04-.070*i],(.052-.003*i,.036,.030)),.012);v.mas(v.tubo([c+[0,.03,.04-.070*i],c+[0,.075,.025-.070*i]],[.016,.004]),.008)
    V,F=v.malla();pon('EspinazoBestia',V,F,sombra(V,nrm(V,F),HU,20),'cuerno',ESP)
def jirones(col):
    c=bk(0,.72,.090)
    for s,n in((1,'L'),(-1,'R')):
        e=c+V3(s*.345,.055,.13);f=lambda u,v:e+V3(s*(-.06+.12*u),.01+.012*sin(v*8+u*3),-.56*v*(1-.16*abs(sin(u*pi*3)))-.01);W=cadena('jir'+n,'spine02',[f(.5,v) for v in(0,.25,.5,.75,1)],r=.03,g=3,k=6,d=.92,c=0);V,F,u,v,ca=malla2(f,25,33,.005);C=mix(hx(RO),hx('#8a1024'),v);d=np.abs(u-.5)
        for q in(.25,.45,.65): C[(np.abs(v-q-.10*np.abs(u-.5))<.022)]=hx('#ffe8c0')
        C[v>.93]=hx(NE);pon('Jiron.'+n,V,F,C,'tela',W,imp=1.2)
PARTES=[colmillos,jirones]
PEGA=.03
