from kit import *
# Vuelo de la Grulla: alas de grulla abiertas con puntas negras y siete grullas de papel en ronda.
TOPE=14000;CARISMA={'cab':1.08,'mano':1.08,'pie':1.04}
BL,GR,NE,RO,OR='#ffffff','#d8d4ec','#1c1828','#d8242c','#f0c04a'
def alas(col):
    for s,n in((1,'L'),(-1,'R')):
        c=bk(s*.050,.86,.055);G=[]
        for k,(m,l0,l1,w,dy) in enumerate(((10,.66,.30,.050,0),(9,.40,.20,.044,.014),(7,.22,.12,.036,.026))):
            for i in range(m):
                t=i/(m-1);a=radians(26+112*t);b=c+V3(s*(.22*(1-t)**1.3+.02),dy,.10*(1-t)-.05*t);d=nor(V3(s*sin(a),.10,cos(a)));l=l0+(l1-l0)*t;V,F,C=pluma(b,d,V3(0,1,0),l,w,GR,BL,None,.03,12)[:3]
                if k==0: q=np.clip(((V-b)@d)/l,0,1);C=np.where((q>.62)[:,None],hx(NE),C);C=np.where(((q>.56)&(q<=.62))[:,None],hx(RO),C)
                G.append((V,F,C))
        P=spl([c,c+V3(s*.11,.02,.09),c+V3(s*.25,.02,.10)],12);G.append((*tub(P,lambda t:.030*(1-.55*t),10),BL));pon('AlaGrulla.'+n,*une(G),'tela',ESP,imp=1.8)
def grullas(col):
    o=CFG['O'];c=V3(0,hue('spine01',0)[1]+.04,o[2]-.20);G=[]
    for i in range(7):
        a=2*pi*i/7+.25;p=c+V3(sin(a)*.50,-cos(a)*.42,.10*sin(a*2)+.06);t=V3(cos(a),sin(a),0);R=np.stack([np.cross(t,(0,0,1)),t,V3(0,0,1)],1);k=.95+.25*(i%2);X=lambda x,y,z:p+R@V3(x,y,z)*k;cc=[BL,RO,BL,OR,BL,RO,BL][i]
        def tri(P,cs): P=np.array(P);n_=nor(np.cross(P[1]-P[0],P[2]-P[0]))*.0012;m=len(P);V=np.vstack([P+n_,P-n_]);return V,[tuple(range(m)),tuple(range(m,2*m))[::-1]],np.tile(hx(cs),(2*m,1))
        dk={BL:'#c8c4e0',RO:'#98141c',OR:'#c08a24'}[cc]
        for s in(1,-1): G+=[tri([X(0,-.020,.0),X(0,.022,.0),X(s*.062,.010,.044)],cc),tri([X(0,-.022,.002),X(0,.022,.002),X(s*.010,0,-.020)],dk)]
        G+=[tri([X(0,-.016,-.012),X(0,-.012,.006),X(0,-.056,.040)],dk),tri([X(0,-.056,.040),X(0,-.050,.033),X(0,-.072,.028)],RO if cc!=RO else OR),tri([X(0,.016,-.012),X(0,.012,.006),X(0,.062,.036)],dk)]
    pon('GrullasPapel',*une(G),'tela',{'spine03':1},imp=2.2,liso=False)
PARTES=[alas,grullas]
PEGA=.03
