from kit import *
# Miel y Veneno: panal real a la espalda chorreando miel, tarro de reserva y tres abejas de escolta.
TOPE=14000;CARISMA={'cab':1.10,'mano':1.10,'pie':1.08}
OR,MI,M2,NE,CR='#ffb81c','#ff9a14','#ffd85a','#1e1420','#fff0c0'
def panal(col):
    c=bk(0,.70,.095);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,1,0)],1);G=[];Q=[];H=[];r=.052;k=0
    for q in range(-3,4):
        for p in range(-3,4):
            if abs(q+p)>3: continue
            k+=1;x=r*1.74*(q+p*.5);z=r*1.50*p;h=.030+.028*(1-np.hypot(x,z)/.3);o=c+V3(x,h-.03,z);llena=k%3
            def hexa(a,y,n=6): return [o+V3(sin(pi/3*i+0)*a,y,cos(pi/3*i)*a) for i in range(n)]
            L=[hexa(r*.98,-.02),hexa(r*.98,.012),hexa(r*.78,.014),hexa(r*.74,-.004 if llena else -.014)];V=np.vstack(L+[[o+V3(0,.010 if llena else -.014,0)]]);F=[(j*6+(i+1)%6,j*6+i,(j+1)*6+i,(j+1)*6+(i+1)%6) for j in range(3) for i in range(6)]+[(18+(i+1)%6,18+i,24) for i in range(6)];G.append((V,F,np.vstack([np.tile(hx('#a8681c'),(6,1)),np.tile(hx('#e89a24'),(6,1)),np.tile(hx(M2),(6,1)),np.tile(hx(MI if llena else '#5a3010'),(6,1)),[hx('#ffe07a' if llena else '#3a1c0c')]])))
    pon('PanalReal',*une(G),'coraza',ESP,imp=1.8)
    for x,l in((-.16,.10),(-.09,.17),(-.01,.12),(.07,.20),(.15,.11)): p=c+V3(x,.020,-.20);H.append((*tub([p+[0,0,.05],p+[0,.012,0],p+[0,.012,-l*.6],p+[0,.010,-l]],[.026,.016,.0095,.0135],9),MI));H.append((*bola(p+[0,.010,-l-.004],(.0155,.0155,.019),8,12),'#ffc83a'))
    pon('MielPanal',*une(H),'gema',ESP,imp=1.2)
def abejas(col):
    o=CFG['O'];c=V3(0,hue('spine01',0)[1]+.10,o[2]-.12);G=[];H=[]
    for a,rr,z,g in((-62,.40,.06,20),(40,.44,.20,-30),(100,.42,-.10,10)):
        a=radians(a);p=c+V3(sin(a)*rr,.02,cos(a)*rr*.6+z);R=rot(12,0,g);X=lambda x,y,z_:p+R@V3(x,y,z_);V,F=bola(p,(.034,.046,.034),14,20,R);u=(V-p)@R;C=np.where((np.sin(u[:,1]*150)>0)[:,None],hx(OR),hx(NE));C[u[:,1]<-.026]=hx(OR);G.append((V,F,C));G.append((*tub([X(0,.044,0),X(0,.064,-.004)],[.006,.0006],6),NE))
        for s in(1,-1): G.append((*bola(X(s*.014,-.040,.010),.0066,7,9),NE));G.append((*tub(spl([X(s*.008,-.040,.024),X(s*.016,-.056,.046)],5),.0024,5),NE));H.append(pluma(X(s*.010,.0,.028),R@nor(V3(s*.8,.35,.75)),R@V3(0,-1,.4),.066,.022,'#d8f4ff','#ffffff',None,.01,7));H.append(pluma(X(s*.010,.012,.026),R@nor(V3(s*.8,.75,.35)),R@V3(0,-1,.4),.046,.016,'#d8f4ff','#ffffff',None,.01,6))
    pon('Abejas',*une(G),'pelo',{'spine02':1},imp=1.5);pon('AlasAbeja',*une(H),'tela',{'spine02':1})
PARTES=[panal,abejas]
