from lib import *
RO,R1,R3,AZ,A1,OR,ON,BL,NA='#ff4fa3','#c22b7d','#ffb0da','#4fd6f2','#1f8fc0','#ffc93a','#c98a1e','#fff8fc','#2c2140'
def lazada(c,R,k,a,b,colA,colB,n):
    """lazo gordo de raso con nudo"""
    G=[]
    for s in(1,-1):
        nu,nv=15,13;V=[];
        for cara in(1,-1):
            for i in range(nv):
                t=i/(nv-1);w=b*(.30+.85*sin(pi*min(1,t*.62))**.8)
                for j in range(nu): u=j/(nu-1)*2-1;gr=.030*k*sin(pi*(t*.92+.04))**.6*(1-u*u*.75);V.append(c+R[:,0]*s*(.010+a*t)+R[:,1]*(u*w*(1-.10*(t>.9)))+R[:,2]*(cara*gr+.010*k*sin(u*7)*(1-t)))
        V=np.array(V);h=nu*nv;F=[]
        for i in range(nv-1):
            for j in range(nu-1): q=(i*nu+j,i*nu+j+1,(i+1)*nu+j+1,(i+1)*nu+j);F.append(q);F.append(tuple(x+h for x in q[::-1]))
            for j,z in((0,0),(nu-1,1)): q=(i*nu+j,(i+1)*nu+j,(i+1)*nu+j+h,i*nu+j+h);F.append(q)
        for j in range(nu-1): q=((nv-1)*nu+j,(nv-1)*nu+j+1,(nv-1)*nu+j+1+h,(nv-1)*nu+j+h);F.append(q)
        N=nrm(V,F);F=F if (N*(V-c-R[:,0]*s*a*.5)).sum(1).mean()>0 else [q[::-1] for q in F];u=np.tile(np.linspace(-1,1,nu),nv*2);t=np.tile(np.repeat(np.linspace(0,1,nv),nu),2);C=mix(hx(colA),hx(colB),np.clip(.35+.5*np.sin(u*8)*(1-t)+.35*(t<.15),0,1));C[(np.abs(u)>.86)]=hx(BL);G.append((V,F,C))
    G.append((*bola(c+R[:,2]*.010*k,(.020*k,.026*k,.020*k),10,14,R),OR));return G
def pelo(col):
    # lazos enormes en las coletas y cintas que vuelan
    c0=CFG['cab'][0];H=.262
    for s,n in((1,'L'),(-1,'R')):
        b=c0+V3(s*.118,.030,.905*H);R=base(nor(V3(s*.42,-1,.12)));R=np.stack([V3(1,0,0)*.96+V3(0,0,s*.22),R[:,1],R[:,2]],1);R[:,0]=nor(R[:,0]);R[:,1]=nor(np.cross(R[:,2],R[:,0]));q=b+V3(s*.030,-.040,.030);ca,cb=(AZ,A1) if s<0 else (RO,R1);pon('Lazo.'+n,*une(lazada(q,R,.95,.088,.052,ca,cb,n)),'tela',{'head':1},col)
        for j,(dx,L) in enumerate(((.018,.30),(-.020,.24))):
            P=spl([q,q+[s*.03+dx,-.020,-.07],q+[s*.02+dx*2,-.012,-L*.6],q+[s*.045+dx*2,-.020,-L]],16);W=cadena(f'cin{n}{j}','head',P[::5],r=.02,g=4,k=6,d=.9);V,F,C=tira(P,np.tile(V3(s*.2,-1,0),(16,1)),.030,ca,cb,.004);C[np.linalg.norm(V-P[-1],axis=1)<.03]=hx(BL);pon(f'Cinta{j}.{n}',V,F,C,'tela',W,col)
def espalda(col):
    # corazon con alas de oro bordado en la espalda de la bomber: es lo que ve quien juega con ella
    z=hue('spine01',0)[2]+.020;y=hue('spine01',0)[1]+.128;c=V3(0,y,z);a=np.linspace(0,2*pi,40,endpoint=False);G=[]
    for k,(esc,gr,kk) in enumerate(((1.30,.006,OR),(1.05,.013,RO))):
        x=esc*.0034*16*np.sin(a)**3;h=esc*.0034*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a));V=np.array([c+[p,gr,q] for p,q in zip(x,h)]+[c+[p,-.012,q] for p,q in zip(x,h)]+[c+[0,gr+.010*k,.0]]);F=[(i,(i+1)%40,80) for i in range(40)]+[(i,40+i,40+(i+1)%40,(i+1)%40) for i in range(40)];F=F if (nrm(V,F)[80]@V3(0,1,0))>0 else [q[::-1] for q in F];C=np.tile(hx(kk),(81,1))
        if k: C[80]=hx('#ff9ad2')
        G.append((V,F,C))
    for s in(1,-1):
        for i in range(5): G.append(pluma(c+[s*.040,.004,.030-.016*i],(s*1,-.28,.62-.32*i),(s*.35,1,0),.098-.012*i,.0135,[OR,'#ffe08a',R3,OR,'#ffe08a'][i],None,BL,0,9))
    pon('AlasCorazon',*une(G),'metal',{'spine01':.8,'spine02':.2},col)
def detalles(col):
    # rinonera de corazon, rodillera y tobilleras de estrella
    z=hue('upperleg01.L',0)[2]+.045;G=[];c=V3(-.150,hue('root',0)[1]+.030,z);R=base(nor(V3(-1,-.25,0)));a=np.linspace(0,2*pi,34,endpoint=False);x=.0036*16*np.sin(a)**3;h=.0036*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a));f=lambda e,d:[c+R[:,0]*p*e+R[:,1]*q*e+R[:,2]*d for p,q in zip(x,h)]
    V=np.array(f(.9,-.012)+f(1.05,.008)+f(1.0,.026)+f(.7,.040)+[c+R[:,2]*.043]);F=[(i*34+j,i*34+(j+1)%34,(i+1)*34+(j+1)%34,(i+1)*34+j) for i in range(3) for j in range(34)]+[(102+j,102+(j+1)%34,136) for j in range(34)];F=F if (nrm(V,F)[136]@R[:,2])>0 else [q[::-1] for q in F];k=np.r_[np.repeat(np.arange(4),34),4];C=np.tile(hx(AZ),(137,1));C[k==1]=hx(OR);C[k>=3]=hx('#b8f4ff');pon('BolsoCorazon',V,F,C,'cuero',{'root':1},col)
    k=hue('lowerleg01.R',0);G=[(*tub([k+V3(sin(t)*.086,.004-cos(t)*.084,.060+.010*sin(t)) for t in np.linspace(0,2*pi,33)],.0125,8,cap=False,forma=lambda q:(.35,1.2)),NA)];p=k+V3(-.040,-.080,.060);R=base(V3(-.4,-1,0));st=[p+R[:,2]*.010+(R[:,0]*sin(t)+R[:,1]*cos(t))*(.024 if i%2==0 else .011) for i,t in enumerate(np.linspace(0,2*pi,11)[:-1])];V=np.array(st+[p+R[:,2]*.018,p]);F=[(i,(i+1)%10,10) for i in range(10)]+[((i+1)%10,i,11) for i in range(10)];G.append((V,F,OR));pon('LigaEstrella',*une(G),'cuero',{'upperleg02.R':1},col)
PARTES=[pelo,espalda,detalles]
TOPE=11000
