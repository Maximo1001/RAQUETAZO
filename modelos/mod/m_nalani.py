from kit import *
# Marea Alta: cola de hojas gigantes de monstera como un sol verde y una tortuguita marina que viaja en su hombro.
TOPE=14000;CARISMA={'cab':1.10,'mano':1.10,'pie':1.08}
V1,V2,V3_,RO,RS,AM,BL='#1c7a44','#3ab858','#a8f07a','#e83848','#ff8ab0','#ffd84a','#fff8ec'
def monstera(col):
    c=bk(0,.56,.055);G=[]
    for k,(a,l,w,dy) in enumerate(((-98,.46,.150,.0),(98,.46,.150,.0),(-58,.60,.180,.012),(58,.60,.180,.012),(-20,.60,.165,.024),(22,.62,.170,.020))):
        a=radians(a);d=nor(V3(sin(a),.16,cos(a)));n=nor(V3(0,1,.0)-d*d[1]);x=np.cross(d,n);b=c+n*dy+d*.10;nu,nv=25,31;V=[];C=[]
        for j in range(nv):
            t=j/(nv-1);W=w*sin(pi*min(1,t*.93+.07))**.62*(1-.25*t)
            for i in range(nu):
                u=-1+2*i/(nu-1);h=abs(u);cut=max(0,sin((t*7.5+.45*h)*2*pi))**2.5*.44 if h>.0 else 0;q=np.sign(u)*min(h,1-cut);V.append(b+d*(l*(t+.10*h*(1-t)))+x*q*W+n*(.030*h*h-.10*t*t+.004*sin(u*9)));C.append(mix(hx(V1),hx(V2),np.clip(.25+.6*h+.2*sin(t*40),0,1)) if h>.07 else hx(V3_))
        V=np.array(V);F=[(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)];m=len(V);V=np.vstack([V+n*.0035,V-n*.0035]);F=[q for q in F]+[tuple(z+m for z in q[::-1]) for q in F];e=[i for i in range(nu)]+[j*nu+nu-1 for j in range(1,nv)]+[(nv-1)*nu+i for i in range(nu-2,-1,-1)]+[j*nu for j in range(nv-2,0,-1)];F+=[(e[(i+1)%len(e)],e[i],e[i]+m,e[(i+1)%len(e)]+m) for i in range(len(e))];G.append((V,F,np.vstack([C,C])));G.append((*tub([c,b+d*.02],.0085,8),V1))
    pon('Monstera',*une(G),'cuerno',ESP,imp=1.7);G=[]
    for s in(1,-1):   # plumerias en la base
        for i in range(3):
            p=c+V3(s*(.05+.055*i),.045,.02+.045*(i%2));R=base(nor(V3(s*.3,1,.2)))
            for j in range(5): t=2*pi*j/5+i;e=R[:,0]*cos(t)+R[:,1]*sin(t);G.append(pluma(p,nor(e+R[:,2]*.35),R[:,2],.044,.018,AM,[BL,RS,RO][i],None,.02,7))
            G.append((*bola(p+R[:,2]*.006,(.0075,)*3,6,9),AM))
    pon('Plumerias',*une(G),'tela',ESP,imp=1.2)
def tortuga(col):
    a=hue('upperarm01.L',0)+V3(.022,-.010,.085);B={'upperarm01.L':.6,'shoulder01.L':.4};R=rot(8,0,24);X=lambda x,y,z:a+R@V3(x,y,z);V,F=bola(X(0,.012,.012),(.052,.064,.036),18,26,R);N=nrm(V,F);u=(V-X(0,.012,.012))@R;g=np.minimum(np.abs(((u[:,0]*30+(np.floor(u[:,1]*26)%2)*.5)%1)-.5),1)+0;j=np.maximum(np.exp(-((u[:,1]*26)%1-.0)**2/.012),np.exp(-(((u[:,0]*30+(np.floor(u[:,1]*26)%2)*.5)%1))**2/.012));C=sombra(V,N,pal('#1c4a3c','#2a7a58','#48a86a','#80d488','#c8f8b0'),20);C=mix(C,hx(AM),np.clip(j,0,1)*.8*(u[:,2]>.004));C[u[:,2]<-.004]=hx('#f8e8b0');G=[(V,F,C),(*bola(X(0,-.066,.018),(.022,.026,.020),12,16,R),'#5ad0a0')]
    for s in(1,-1):
        G+=[(*bola(X(s*.0175,-.076,.028),(.0085,)*3,8,11),'#ffffff'),(*bola(X(s*.0200,-.081,.029),(.0052,)*3,7,9),'#141830')];G.append((*tub(spl([X(s*.036,-.030,.004),X(s*.070,-.040,.010),X(s*.100,-.012,-.010)],10),lambda t:.0170*(1-.75*t),9,up=(0,0,1),forma=lambda q:(1,.42)),'#5ad0a0'));G.append((*tub(spl([X(s*.030,.052,.0),X(s*.052,.078,-.004)],6),lambda t:.0125*(1-.6*t),8),'#48b890'))
    G.append((*tub(spl([X(-.009,-.0915,.012),X(0,-.0935,.009),X(.009,-.0915,.012)],6),.0018,5),'#1c4a3c'));pon('Tortuga',*une(G),'coraza',B,imp=1.6)
PARTES=[monstera,tortuga]
PEGA=.04
