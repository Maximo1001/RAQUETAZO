"""kit: piezas parametricas reutilizables. Cada personaje las combina con su propio diseno; nada sale igual dos veces."""
from lib import *
rs=np.random.RandomState
def pal(*c): return [hx(x) for x in c]
def sombra(V,N,P,f=14,s=0,luz=1.):
    """5 tonos: hondo, sombra, base, luz, brillo, con manchas suaves"""
    a,b,c,d,e=(list(P)+[P[-1]]*4)[:5];C=mix(b,c,np.clip(N[:,2]*.6+.5,0,1));C=mix(C,d,np.clip(N[:,2]*.95-.30+.28*ruido(V,f,s),0,1)*.85*luz);C=mix(C,e,np.clip(N[:,2]*1.5-1.02+.30*ruido(V,f*1.4,s+2),0,1)*.6*luz);return mix(C,a,np.clip(-N[:,2]*.95-.25,0,1)*.85)
def ojo(n,c,r,mira,blanco=('#fff8ea','#d8b490'),iris=('#ffb030','#8a3a10'),pup='#120c18',tam=(16,30),raja=0,forma=(1,1,1),mat='ojo',brillo=1.,H='head'):
    """globo con pupila redonda o rajada (raja: 1 vertical, -1 horizontal), iris con contorno y brillos"""
    c=np.asarray(c,float);mira=nor(np.asarray(mira,float));M=base(mira,(0,0,-1));x=nor(np.cross((0,0,1),-mira));z=np.cross(-mira,x);M=np.stack([x,z,mira],1);p,i=tam;A=np.r_[0,np.linspace(p*.3,p*.96,4),p*1.05,np.linspace(p*1.3,i*.94,4),i,i*1.08,np.linspace(i*1.2,85,7),110,145,180];m=48;V=[];C=[]
    for a in A:
        for q in np.linspace(0,2*pi,m,endpoint=False):
            V.append([sin(radians(a))*cos(q),sin(radians(a))*sin(q),cos(radians(a))]);h=sin(q);u,v=a*cos(q),a*sin(q)
            if raja: pu=(u/(p*.42))**2+(v/(p*1.25))**2<1 if raja>0 else (u/(p*1.35))**2+(v/(p*.45))**2<1
            else: pu=a<=p
            if pu and a<=i: k=hx(pup)
            elif a<i*.97: k=mix(hx(iris[1]),hx(iris[0]),np.array([np.clip(.62-.55*h+.25*(a<(p+i)/2),0,1)]))[0]*(.86 if int(q/(2*pi)*20)%2 else 1)
            elif a<=i*1.09: k=hx(iris[1])*.55
            else: k=mix(hx(blanco[0]),hx(blanco[1]),np.array([max(0,h*.8+.1)*min(1,max(0,a-i)/25)]))[0]
            C.append(k)
    F=[(a*m+j,(a+1)*m+j,(a+1)*m+(j+1)%m,a*m+(j+1)%m) for a in range(len(A)-1) for j in range(m)];pon('Ojo.'+n,(np.array(V)*forma@M.T)*r+c,F,np.array(C),mat,H)
    if brillo:
        G=[]
        for q,w in((-.27*x+.27*z,.19),(.25*x-.22*z,.085)): e=nor(mira+q);G.append((*bola(c+e*r*.99*min(forma),(w*r*brillo,w*r*brillo,w*r*.3),7,12,base(e)),'#ffffff'))
        pon('Brillo.'+n,*une(G),'luz',H)
def parpado(n,c,r,alto,inc,s,P,arriba=1,gros=.0055,borde=None,mat='coraza',forma=(1,1,1),gesto=True,atras=.014,H='head',h=.0026):
    """parpado como concha. alto: altura del borde respecto al centro (en radios); inc: grados, + hacia fuera abajo"""
    c=np.asarray(c,float);f=np.array(forma);sg=-1 if arriba else 1;q=nor(V3(s*sin(radians(inc))*(1 if arriba else -1),0,sg*cos(radians(inc))));e=-q;R=base(e);P=(list(P)+[P[-1]]*4)[:5]
    tc=np.arccos(np.clip(alto*(e[2]),-.93,.93));A=list(np.linspace(.02,1,15)**.9*tc);m=40;V=[];C=[];g=max(gros,r*.10)
    # casquete liso con el borde vuelto: pliegue oscuro, cuerpo limpio y filo
    for a in A+[tc+g/r*.55,tc+g/r*.30,tc-.10]:
        k=len(V)//m;rad=r+g*(1. if k<15 else (.75,.30,.04)[k-15])
        if k==14: rad=r+g*1.12
        for j in range(m):
            t=2*pi*j/m;V.append(c+(R[:,2]*cos(a)+(R[:,0]*cos(t)+R[:,1]*sin(t))*sin(a))*rad*f);d=(tc-a)*r
            C.append(hx(borde) if (borde and k>=13) else hx(P[3]) if k>=12 else hx(P[1]) if abs(d-r*.62)<r*.075 else hx(P[2]) if d<r*.62 else mix(hx(P[2]),hx(P[3]),.5))
    n0=len(V)//m;V=np.array(V);C=np.array(C);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n0-1) for j in range(m)];F.append(tuple(range(m))[::-1])
    if ((nrm(V,F)*(V-c))[m:12*m]).sum()<0: F=[z[::-1] for z in F]
    pon(('ParpadoA.' if arriba else 'ParpadoB.')+n,V,F,C,mat,H,gesto=('par',1.) if arriba and gesto else None,imp=1.6)
def ceja(n,L,g,col,mat='cuerno',fl=.7): V,F=tub(spl(L,18),lambda t:g*(1-.72*t)*(.5+.5*min(1,t*6))+.0008,10,up=(0,-1,0),forma=lambda q:(1,fl));pon('Ceja.'+n,V,F,col,mat,'head',imp=1.4)
def mechones(n,Q,D,L,w,cols,mat='pelo',H='head',pt=None,caida=.35,seed=0,rizo=0.):
    """mechones en los puntos Q con direcciones D"""
    r=rs(seed);G=[]
    for i,(q,d) in enumerate(zip(Q,D)):
        q=np.asarray(q,float);d=nor(d);l=(L[i%len(L)] if hasattr(L,'__len__') else L)*(.85+.3*r.rand());e=nor(d+V3(0,0,-caida));P=spl([q-d*w*.6,q+d*l*.45+V3(rizo*(r.rand()-.5),0,0),q+d*l*.45+e*l*.55],9);V,F=tub(P,lambda t:w*(1-t)**.62*(.62+.7*min(1,t*3))+.0005,8,up=tuple(nor(np.cross(d,(.3,1,.2)))),forma=lambda a:(1,.62));t=np.repeat(np.linspace(0,1,9),8);c=hx(cols[i%len(cols)]);C=np.tile(c,(len(V),1))
        if pt: C=mix(C,hx(pt),np.clip((t-.6)*5,0,1))
        G.append((V,F,C))
    pon(n,*une(G),mat,H)
def torno(c,prof,R=None,m=28,col='#ffffff',cols=None):
    """perfil [(radio,altura)] girado alrededor del eje z de R; cols: color por anillo"""
    R=np.eye(3) if R is None else R;c=np.asarray(c,float);V=np.array([c+R[:,2]*h+(R[:,0]*cos(t)+R[:,1]*sin(t))*r for r,h in prof for t in np.linspace(0,2*pi,m,endpoint=False)]);k=len(prof);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(k-1) for j in range(m)]
    if prof[0][0]>1e-6: F.append(tuple(range(m))[::-1])
    if prof[-1][0]>1e-6: F.append(tuple(range((k-1)*m,k*m)))
    ce=V.mean(0)
    if (nrm(V,F)*(V-ce)).sum(1).mean()<0: F=[f[::-1] for f in F]
    return V,F,(np.repeat(np.array([hx(x) for x in cols]),m,0) if cols else col)
def miembro(n,P,r,fc,mat,hu,suav=.05,surcos=0,extra=None,h=.005):
    """brazo o pierna organica: puntos P, radios r. fc(V,N,t)->color. surcos: anillos por longitud"""
    P=spl(P,24);R=np.interp(np.linspace(0,1,24),np.linspace(0,1,len(r)),r);v=Vol(P.min(0)-max(r)-.02,P.max(0)+max(r)+.02,h);v.mas(v.tubo(P,R))
    if extra: extra(v)
    V,F=v.malla();N=nrm(V,F);i=((V[:,None]-P[None])**2).sum(-1).argmin(1);T=nor(np.gradient(P,axis=0));t=np.clip((i+((V-P[i])*T[i]).sum(1)/np.linalg.norm(P[1]-P[0]))/23,0,1)
    if surcos: a=np.abs((t*surcos)%1-.5);V=V-N*(.006*np.exp(-(a/.13)**2))[:,None]
    C=fc(V,N,t)
    if surcos: C=mix(C,C*.45,np.exp(-(a/.11)**2))
    pon(n,V,F,C,mat,cerca(hu,suav) if isinstance(hu,list) else hu);return v,P
def ejes(n): return hue('upperarm01.'+n,0),hue('upperarm02.'+n,1),hue('wrist.'+n,0),['upperarm01.'+n,'upperarm02.'+n,'lowerarm01.'+n,'lowerarm02.'+n]
def ejesp(n): return hue('upperleg01.'+n,0),hue('lowerleg01.'+n,0),hue('foot.'+n,0),['upperleg01.'+n,'upperleg02.'+n,'lowerleg01.'+n,'lowerleg02.'+n]
def dedos(n): return [[hue(f'finger{k}-1.{n}',0)]+[hue(f'finger{k}-{j}.{n}',1) for j in(1,2,3)] for k in(1,2,3,4,5)]
def mano(n,rd,fc,mat='pelo',palma=(.033,.026),garra=None,lg=.026,gordo=1.,corte=None,mat2=None,h=.0034):
    """mano entera. fc(V,N)->color. garra: color de las unas. corte: (color de guante, color de piel) deja media falange al aire"""
    w0,w1=hue('wrist.'+n,0),hue('wrist.'+n,1);mt=[hue(f'metacarpal{k}.{n}',1) for k in(1,2,3,4)];DE=dedos(n);d=nor(w0-hue('lowerarm01.'+n,0));v=Vol(np.minimum.reduce([w0]+[D[3] for D in DE])-.06*gordo-.01,np.maximum.reduce([w0]+mt+[D[0] for D in DE])+.06*gordo+.01,h);v.mas(v.tubo([w0-d*.03,w0,w1],[palma[0]]*3))
    for q in mt: v.mas(v.tubo([w1,q],[palma[1],palma[1]*.92]),.022)
    for k,D in enumerate(DE): r=rd*(1.12 if k==0 else 1);v.mas(v.tubo(D,[r,r*.96,r*.90,r*.80]),.010)
    V,F=v.malla();N=nrm(V,F);C=fc(V,N)
    if corte:
        for D in DE:
            e=nor(D[3]-D[1]);p=D[1]*.35+D[2]*.65;u=(V-p)@e;m=(np.linalg.norm(V-D[2],axis=1)<.065*gordo)&(np.linalg.norm(np.cross(V-D[2],e),axis=1)<rd*1.6);a=m&(u>0);C[a]=sombra(V[a],N[a],pal(*corte),20);C[m&(np.abs(u)<.004)]*=.5
    pon('Mano.'+n,V,F,C,mat,cerca(['lowerarm02.'+n,'wrist.'+n]+[f'metacarpal{k}.{n}' for k in(1,2,3,4)]+[f'finger{k}-{j}.{n}' for k in(1,2,3,4,5) for j in(1,2,3)],.018))
    if garra:
        for k,D in enumerate(DE): e=nor(D[3]-D[2]);g=nor(V3(0,0,-1)*.4+e);r=rd*.62;pon(f'Una{k+1}.{n}',*tub([D[3]+e*rd*.1,D[3]+e*(rd*.6+lg*.45),D[3]+e*(rd*.6+lg*.8)+g*lg*.5],[r,r*.72,.0010],8),garra,'coraza',f'finger{k+1}-3.{n}')
    return DE
def pantalon(P,ancho,fin,fc=None,mat='tela',arr=.006,f=60,tiro=.10,n='Pantalon'):
    """pantalon: ancho = radios de cadera a bajo; fin = fraccion de la pierna (1=rodilla, 2=tobillo)"""
    PE=['root','pelvis.L','pelvis.R']+[f'{b}.{s}' for s in 'LR' for b in('upperleg01','upperleg02','lowerleg01','lowerleg02')];PE=[p for p in PE if p in CFG['HU']];h,k,t,_=ejesp('L');z0=min(k[2],t[2] if fin>1 else 9)-.08;w=max(ancho)+abs(k[0])+.05;v=Vol((-w,-max(ancho)-.12,(k[2] if fin<=1 else t[2])-.06),(w,max(ancho)+.12,h[2]+tiro+.06),.0062);y=hue('root',0)[1];v.mas(v.ell((0,y+.004,h[2]+.015),(abs(h[0])+ancho[0]*.72,ancho[0]*1.12,tiro)))
    for s,n_ in((1,'L'),(-1,'R')):
        h,k,t,_=ejesp(n_);L=[h+[s*.004,.0,.0],h+(k-h)*.5+[s*.006,0,0],k] if fin<=1 else [h+[s*.004,0,0],h+(k-h)*.5+[s*.006,0,0],k,k+(t-k)*(fin-1)*.5+[0,.010,0],k+(t-k)*(fin-1)]
        if fin<1: L=[h+[s*.004,0,0],h+(k-h)*fin*.5,h+(k-h)*fin]
        P_l=spl(L,22);v.mas(v.tubo(P_l,np.interp(np.linspace(0,1,22),np.linspace(0,1,len(ancho)),ancho)),.028)
    V,F=v.malla();N=nrm(V,F);sx=np.where(V[:,0]>0,1,-1);a=np.arctan2(V[:,1]-y,V[:,0]*sx-abs(k[0]));pl=np.sin(V[:,2]*f+np.sin(a*2)*1.6+a)*(.5+.5*np.sin(V[:,2]*17+a*2));V=V+N*(arr*pl)[:,None];N=nrm(V,F);C=sombra(V,N,P,9);C=mix(C,P[0],np.clip(-pl-.45,0,1)*.6);C=fc(V,N,C) if fc else C;pon(n,V,F,C,mat,cerca(PE,.05));return v
def bota(n,s,P,cana=.0,radio=(.060,.050),pie=(.062,.108,.052),punta=1.,suela=('#2a1a14','#e0c79a'),mat='cuero',arr=.003,vuelta=None,fc=None,alza=.0):
    """bota o zapato. cana: altura de la cana sobre el tobillo; punta: alarga la puntera"""
    h,k,t,L=ejesp(n);f=hue('foot.'+n,0);y0=f[1];x0=f[0];z1=f[2]+cana;v=Vol((x0-pie[0]-.05,y0-.20*punta-.06,-.012),(x0+pie[0]+.05,y0+.14,z1+.06),.0050);top=t+(k-t)*min(1,cana/max(.01,(k-t)[2])) if cana else f+[0,.012,.01];v.mas(v.tubo(spl([top+[0,.010,.01],(top+f)/2+[0,.012,0],f+[0,.014,.0]],10),np.linspace(radio[0],radio[1],10)));v.mas(v.ell((x0,y0-.030,pie[2]+alza),(pie[0]*.95,pie[1]*.95,pie[2]*1.05)),.035);v.mas(v.ell((x0+s*.003,y0-.115*punta,pie[2]*.88+alza),(pie[0],pie[1]*.88,pie[2]*.92)),.035);v.y(v.plano((0,0,.010),(0,0,-1)),.010)
    V,F=v.malla();N=nrm(V,F);z=V[:,2];a=np.arctan2(V[:,1]-y0,V[:,0]-x0);ar=np.clip((z1-.03-z)/.05,0,1)*np.clip((z-.09)/.05,0,1);V=V+N*(arr*np.sin(z*95+np.sin(a*2)*1.2)*ar)[:,None];N=nrm(V,F);C=sombra(V,N,P,16,s+3);C=fc(V,N,C) if fc else C;H=cerca([L[2],L[3],'foot.'+n],.05) if cana>.03 else 'foot.'+n;pon('Bota.'+n,V,F,C,mat,H)
    v=Vol((x0-pie[0]-.04,y0-.20*punta-.06,-.012),(x0+pie[0]+.04,y0+.12,.06+alza),.0048);v.mas(v.ell((x0,y0-.020,.018),(pie[0]*1.08,pie[1]*.92,.030+alza)));v.mas(v.ell((x0+s*.003,y0-.115*punta,.018),(pie[0]*1.12,pie[1]*.98,.030+alza)),.05);v.y(v.plano((0,0,.004),(0,0,-1)),.004);v.y(v.plano((0,0,.028+alza),(0,0,1)),.006);V,F=v.malla();pon('Suela.'+n,V,F,mix(hx(suela[0]),hx(suela[1]),np.clip(V[:,2]/(.028+alza),0,1)),'cuero','foot.'+n)
    if vuelta: Q=top+[0,.010,.0];A=np.linspace(0,2*pi,33);r=radio[0]+.012;pon('Vuelta.'+n,*une([(*tub([Q+V3(sin(b)*r,-cos(b)*r,-.018+.010*cos(b*2)) for b in A],.024,10,cap=False,forma=lambda q:(.42,1.2)),vuelta[0]),(*tub([Q+V3(sin(b)*(r+.004),-cos(b)*(r+.004),-.046+.010*cos(b*2)) for b in A],.0062,7,cap=False),vuelta[1])]),'cuero',L[2])
def pata(n,s,P,dedos_=((-.045,-.150,.022),(-.015,-.176,.025),(.017,-.176,.025),(.046,-.148,.022)),garra='#2a2030',ancho=1.,talon=.036,mat='pelo',fc=None,lg=.034,cana=.06):
    """pie de animal con dedos"""
    f=hue('foot.'+n,0);q=f*[1,0,0]+[0,f[1]+.019,0];v=Vol((q[0]-.10*ancho-.02,q[1]-.26*max(1,ancho*.9),-.006),(q[0]+.10*ancho+.02,q[1]+.12,f[2]+cana+.05),.0048);v.mas(v.tubo([f+[0,.006,cana],f,q+[0,.018,.040]],[talon*1.05,talon,talon*1.12]));v.mas(v.tubo([q+[0,.026,.034],q+[s*.002,-.060,.046],q+[s*.004,-.115,.036]],np.array([.034,.042,.044])*ancho),.03)
    for x,y,r in dedos_: v.mas(v.tubo([q+[s*.004+x*.7*ancho,-.100,.036],q+[s*.004+x*ancho,y,.030]],[.024*ancho,r*ancho]),.010)
    v.y(v.plano((0,0,.004),(0,0,-1)),.006);V,F=v.malla();N=nrm(V,F);C=sombra(V,N,P,20);C=fc(V,N,C) if fc else C;pon('Pie.'+n,V,F,C,mat,cerca(['lowerleg02.'+n,'foot.'+n],.04))
    if garra: pon('Garras.'+n,*une([(*tub([q+[s*.004+x*ancho,y-r*.62*ancho,.034],q+[s*.004+x*1.08*ancho,y-r*.62*ancho-lg*.5,.038],q+[s*.004+x*1.14*ancho,y-r*.62*ancho-lg,.012]],[r*.52*ancho,r*.40*ancho,.0010],9),garra) for x,y,r in dedos_]),'coraza','foot.'+n)
def cinto(z,rx,ry,y,g,P,tachon=None,n='Cinturon',mat='cuero',H=None,inc=0.,fl=.34):
    E=[V3(sin(a)*rx,y-cos(a)*ry,z+inc*sin(a)-.008*cos(a)) for a in np.linspace(0,2*pi,73)];V,F=tub(E,g,12,cap=False,forma=lambda q:(fl,1.));C=np.tile(P[2],(len(V),1));q=np.tile(np.arange(12),73);C[np.isin(q,(2,3,4,8,9,10))]=P[1];C[np.isin(q,(1,5,7,11))]=P[3];pon(n,V,F,C,mat,H or {'root':.5,'spine05':.5})
    if tachon: pon(n+'Tachones',*une([(*bola(V3(sin(a)*(rx+g*fl),y-cos(a)*(ry+g*fl),z+inc*sin(a)-.008*cos(a)),g*.30,6,9),tachon) for a in np.linspace(0,2*pi,17)[:-1] if abs(((a+pi)%(2*pi))-pi)>.3]),'metal',H or {'root':.5,'spine05':.5})
def bolsa(n,p,ang,t,P,H='root',tapa=None,boton='#f0b83e'):
    p=np.asarray(p,float);R=rot(0,0,ang);w,d,h=t;v=Vol(p-max(t)*1.9,p+max(t)*1.9,.0048);v.mas(v.caja(p,t,min(t)*.6,R));v.mas(v.caja(p+R@V3(0,-d*.4,h*.45),(w*1.1,d*.9,h*.52),min(t)*.45,R));V,F=v.malla();N=nrm(V,F);u=(V-p)@R;C=sombra(V,N,P,20);m=(u[:,2]>-h*.06)&(u[:,1]<-d*.45);C[m]=mix(C[m],hx(tapa) if tapa else P[3],.6);C[(np.abs(u[:,2]+.0)<.003)&(u[:,1]<-d*.6)]=P[0];pon('Bolsa'+n,V,F,C,'cuero',{H:1});pon('Boton'+n,*bola(p+R@V3(0,-d*1.38,-.002),(.0095,.006,.0095),7,10,R),boton,'metal',{H:1})
def capa(pre,f,us,nu,nv,fc,padre='spine01',seg=5,gros=.010,mat='tela',imp=1.4,n='Capa',**k):
    """capa o faldon con fisica. f(u,v)->punto; fc(u,v,cara,V)->color"""
    V,F,u,v,ca=malla2(f,nu,nv,gros);ce=np.array([0,V[:,1].mean()*.0+hue('spine01',0)[1],0])
    if ((nrm(V,F)*(V-ce))[:nu*nv]*[1,1,0]).sum(1).mean()<0: V,F,u,v,ca=malla2(f,nu,nv,-gros);F=[q[::-1] for q in F]
    W=cads(pre,padre,f,us,seg,**k);pon(n,V,F,fc(u,v,ca,V),mat,W,imp=imp);return W
def medidas(): y=hue('spine03',0)[1];zc=hue('upperleg01.L',0)[2];return y,zc,hue('upperarm01.L',0)[2]-zc
def torsoK(perf,fc,mat='tela',n='Torso',k=.06,extra=None,h=.0054,suav=.06,H=None):
    """tronco por secciones [(altura 0 cadera..1 hombro, ancho, fondo, adelanto)]"""
    y,zc,L=medidas();w=max(p[1] for p in perf)+.05;d=max(p[2]+abs(p[3] if len(p)>3 else 0) for p in perf)+.05;v=Vol((-w,y-d,zc+L*min(p[0] for p in perf)-.13),(w,y+d,zc+L*max(p[0] for p in perf)+.13),h)
    for p in perf: v.mas(v.ell((0,y+(p[3] if len(p)>3 else 0),zc+L*p[0]),(p[1],p[2],p[4] if len(p)>4 else .095)),k)
    if extra: extra(v)
    V,F=v.malla();N=nrm(V,F);pon(n,V,F,fc(V,N),mat,H or cerca(TR,suav));return v
def falda(n,z,largo,rx,ry,vuelo,fc,ang=(0,360),pl=12,hond=.010,nu=97,nv=22,cad=8,seg=3,mat='tela',gros=.007,caida=None,imp=1.3,**k):
    """falda, faldon o tunica con fisica. fc(u,v,cara,V)->color; caida(u)->largo extra"""
    y=medidas()[0];a0,a1=radians(ang[0]),radians(ang[1]);ce=ang[1]-ang[0]>=359
    def f(u,v): a=a0+(a1-a0)*u;q=(hond*(.25+v))*sin(u*pi*2*pl);l=largo+(caida(u) if caida else 0);return V3(sin(a)*(rx+vuelo*v+q),y-cos(a)*(ry+vuelo*v+q),z-l*v)
    V,F,u,v,ca=malla2(f,nu,nv,gros)
    if ((nrm(V,F)*(V-[0,y,0]))[:nu*nv]*[1,1,0]).sum(1).mean()<0: V,F,u,v,ca=malla2(f,nu,nv,-gros);F=[q[::-1] for q in F]
    W=cads(n[:4]+'_','pelvis',f,[(i+(0 if ce else .5))/cad for i in range(cad)],seg,**{'c':80,'r':.022,'k':14,**k});pon(n,V,F,fc(u,v,ca,V),mat,W,imp=imp);return f,W
def bandas(v,B,C):
    """pinta franjas [(v0,v1,color)] sobre C"""
    for a,b,c in B: C[(v>=a)&(v<b)]=hx(c)
    return C
def sq(t): return float(np.sqrt(max(0,1-t*t)))
def lazo(c,R,a,b,cA,cB,cN,k=1.):
    G=[]
    for s in(1,-1):
        P=spl([c,c+R[:,0]*s*a*.55+R[:,1]*b*.55,c+R[:,0]*s*a+R[:,1]*b*.1,c+R[:,0]*s*a*.55-R[:,1]*b*.45,c],20);V,F=tub(P,lambda t:.012*k+.022*k*sin(pi*t),10,up=tuple(R[:,2]),forma=lambda q:(.45,1.));N=nrm(V,F);G.append((V,F,mix(hx(cB),hx(cA),np.clip(N[:,2]*.6+.6,0,1))))
    G.append((*bola(c+R[:,2]*.008,(.016*k,.018*k,.014*k),8,12,R),cN));return G

OJOS=('globo','parpado','brilloN','aroOj','aroG','pest','iris','pup','brilloO')
def ojos0():
    """centro y radio de los ojos que traia el personaje: {'L':(c,r),'R':(c,r)}"""
    import lib;R={}
    for o in lib.VIEJO:
        if o['n'].split('~')[0].startswith('globo'): V=o['V'];c=(V.max(0)+V.min(0))/2;R['L' if c[0]>0 else 'R']=(c+[0,0,CFG['off']],np.ptp(V,0).max()/2)
    return R
def mirada(blanco,iris,pup,tam,raja,parp,alto,inc,bajo=-.62,borde=None,k=1.,abre=.30,cae=-.03,mat='coraza',forma=(1,1,1),d=(0,0,0)):
    """ojos nuevos con caracter en el sitio de los viejos. alto=(izq,der), inc=(izq,der)"""
    Q=ojos0()
    for s,n in((1,'L'),(-1,'R')):
        c,r=Q[n];c=c+[s*d[0],d[1],d[2]];r=r*k;ojo(n,c,r,(s*abre,-1,cae),blanco,iris,pup,tam,raja,forma)
        i=0 if s>0 else 1;parpado(n,c,r,alto[i],inc[i],s,parp,1,r*.11,borde,mat,forma);
        if bajo is not None: parpado(n,c,r,bajo,8,s,parp,0,r*.09,None,mat,forma)
    return Q
def instala(): pass
def animal(c,R,k,P,ojo_='#120c18',pico=None):
    """bicho pequeno acompanante hecho de bolas: devuelve piezas"""
    X=lambda x,y,z:c+R@(V3(x,y,z)*k);return X
def fij(*a,**k): pon(*a,**k)
def bk(x,z,d=0.): y,zc,L=medidas();return V3(x,y+.150+d-CFG.get('pega',0),zc+L*z)     # punto en la espalda
def fr(x,z,d=0.): y,zc,L=medidas();return V3(x,y-.150-d,zc+L*z)     # punto en el pecho
ESP={'spine02':.7,'spine03':.3}
def correas_esp(P,x=.12,ancho=.013,z0=.35):
    """tirantes de mochila"""
    y,zc,L=medidas();return [(*tub(spl([(s*x*.7,y+.165,zc+L*1.02),(s*x,y+.05,zc+L*1.24),(s*x*1.12,y-.09,zc+L*1.10),(s*x*1.25,y-.155,zc+L*.76),(s*x*1.45,y-.02,zc+L*(z0+.06)),(s*x*.75,y+.170,zc+L*z0)],26),ancho,8,forma=lambda q:(.5,1.2)),P) for s in(1,-1)]
def lamina(poly,c,R,g,col,borde=None,gb=.006):
    """plancha con contorno poly [(x,y)] en los ejes de R"""
    p=np.asarray(poly,float);n=len(p);A=c+np.outer(p[:,0],R[:,0])+np.outer(p[:,1],R[:,1]);ce=A.mean(0);V=np.vstack([A+R[:,2]*g,A-R[:,2]*g,[ce+R[:,2]*g*1.25],[ce-R[:,2]*g*1.25]]);F=[(i,(i+1)%n,2*n) for i in range(n)]+[((i+1)%n+n,i+n,2*n+1) for i in range(n)]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    if (nrm(V,F)[2*n]@R[:,2])<0: F=[q[::-1] for q in F]
    G=[(V,F,col)]
    if borde: G.append((*tub(np.vstack([A,A[:1]]),gb,7,up=tuple(R[:,2]),cap=False),borde))
    return G
def llama(c,h,r,cs=('#ff5a1c','#ff9a2a','#ffe06a'),s=0,inc=(0,0)):
    """llama de varias lenguas; usar mat 'luz'"""
    q=rs(s);G=[];c=np.asarray(c,float)
    for k,(e,cc) in enumerate(((1.,cs[0]),(.72,cs[1]),(.44,cs[2]))):
        for i in range(3 if k==0 else 2 if k==1 else 1):
            a=2.1*i+s+k;d=V3(cos(a),sin(a),0)*r*(.55 if i or k==0 else 0)*e;H=h*e*(1-.22*i*(k==0));G.append((*tub(spl([c+d*.6-[0,0,r*.2],c+d+[inc[0]*.3*H,inc[1]*.3*H,H*.32],c+d*.5+V3(cos(a+1.5),sin(a+1.5),0)*r*.35+[inc[0]*.7*H,inc[1]*.7*H,H*.68],c+[inc[0]*H,inc[1]*H,H]+d*.7],11),lambda t:r*e*.80*sin(pi*min(1,.30+t*.70))**.9+.0008,9),cc))
    # nucleo claro abajo y punta de color: la capa de fuera no tapa el dibujo
    K=[hx(q) for q in cs]
    for i,(V,F,cc) in enumerate(G):
        t=np.clip((V[:,2]-c[2])/(h if h else 1),0,1)*1.25-.12*(i%2);g=np.where((t<.34)[:,None],K[2],np.where((t<.64)[:,None],K[1],K[0]));G[i]=(V,F,g)
    return G
def nube(c,R,n,k,s=0,cs=('#8aa0d8','#ffffff'),apl=.85):
    """bolas apiladas en una elipse R alrededor de c"""
    q=rs(s);G=[]
    for i in range(n):
        d=q.randn(3);d/=np.linalg.norm(d);p=np.asarray(c)+d*np.array(R)*(.55+.45*q.rand());g=k*(.65+.6*q.rand());V,F=bola(p,(g,g,g*apl),10,15);N=nrm(V,F);G.append((V,F,mix(hx(cs[0]),hx(cs[1]),np.clip(N[:,2]*.75+.62,0,1))))
    return G
def rayo(c,R,k,col='#ffe14a',b='#ff9a1c'): return lamina([(-.45*k,1*k),(.30*k,1.05*k),(.02*k,.28*k),(.48*k,.34*k),(-.30*k,-1.1*k),(-.04*k,-.12*k),(-.50*k,-.16*k)],np.asarray(c,float),R,.10*k,col,b,.07*k)
FRONTAL=np.stack([V3(1,0,0),V3(0,0,1),V3(0,-1,0)],1);TRASERO=np.stack([V3(-1,0,0),V3(0,0,1),V3(0,1,0)],1)
# ---- metodo limpio: mallas con el dibujo alineado a las filas y piezas que no se recortan
JUSTO=400.
def tr(edges,n=2,e=.0012):
    """filas dobladas en cada borde de color: devuelve posiciones y numero de franja"""
    P=[];I=[]
    for k in range(len(edges)-1):
        m=n[k] if hasattr(n,'__len__') else n;q=np.linspace(edges[k]+(e if k else 0),edges[k+1]-(e if k<len(edges)-2 else 0),m+1);P+=list(q);I+=[k]*(m+1)
    return P,I
def m3(f,U,W,fuera,gros=0):
    nu,nv=len(U),len(W);V=np.array([f(u,w) for w in W for u in U],float);F=[(i*nu+j,i*nu+j+1,(i+1)*nu+j+1,(i+1)*nu+j) for i in range(nv-1) for j in range(nu-1)]
    if (nrm(V,F)*fuera(V)).sum(1).mean()<0: F=[q[::-1] for q in F]
    if gros<0: F=[q[::-1] for q in F]
    if gros: V=V+nrm(V,F)*abs(gros)
    return V,F,np.tile(np.arange(nu),nv),np.repeat(np.arange(nv),nu)
def tono(N,a,b): return mix(hx(a),hx(b),np.clip(N[:,2]*.55+.45,0,1))
def tiras_t(c,R,B,m=28):
    """cuerpo de revolucion por franjas sueltas [(r0,h0,r1,h1,color)]: bordes limpios"""
    G=[];A=np.linspace(0,2*pi,m,endpoint=False);c=np.asarray(c,float)
    for r0,h0,r1,h1,co in B:
        V=np.array([c+R[:,2]*h+(R[:,0]*cos(a)+R[:,1]*sin(a))*r for r,h in((r0,h0),(r1,h1)) for a in A]);F=[(j,(j+1)%m,(j+1)%m+m,j+m) for j in range(m)];n=np.cross(V[1]-V[0],V[m]-V[0]);o=(R[:,0]*cos(A[0])+R[:,1]*sin(A[0]))*(h1-h0)*np.sign(h1-h0+1e-12)+R[:,2]*(r0-r1)*np.sign(h1-h0+1e-12) if abs(h1-h0)>1e-6 else R[:,2]*np.sign(h0 or 1)
        if n@o<0: F=[q[::-1] for q in F]
        G.append((V,F,co))
    return G
def superf(v,y,zc,L):
    """sup(x,altura,separacion): punto sobre el frente del volumen v"""
    def sup(x_,t_,o=.0,atras=False):
        for k in range(20):
            Y=np.linspace(y+.24,y-.06,180) if atras else np.linspace(y-.24,y+.06,180);P=np.array([[x_*(1-.05*k),yy,zc+L*t_] for yy in Y]);r,_=v.muestra(P);h=r<.001
            if h.any(): p=P[int(np.argmax(h))];s=-1 if not atras else 1;return V3(x_,p[1]+s*o-s*abs(x_)*.05*k*1.3,p[2])
        return V3(x_,y-o,zc+L*t_)
    return sup
def lados(V,F,m,nomA,nomB,C,matA,matB,H,colA,colB,impA=1.,impB=1.):
    """parte una malla en dos piezas segun la mascara m"""
    for no,si,ma,co,im in((nomA,True,matA,colA,impA),(nomB,False,matB,colB,impB)):
        G=[f for f in F if (m[list(f)].mean()>=.5)==si];u=np.unique(np.concatenate([np.array(f) for f in G]));k=np.full(len(V),-1);k[u]=np.arange(len(u));C2=C[u].copy();C2[m[u]!=si]=hx(co);pon(no,V[u],[tuple(k[list(f)]) for f in G],C2,ma,H,imp=im)
def mecha(P,w,up,c,pt,m=8,g=.46,cor=.70,n=(6,3)):
    """mechon liso de dos colores; up: hacia donde mira la cara plana"""
    S=spl(P,80);T,I=tr([0,cor,1.],list(n),.006);T=np.array(T);Q=np.stack([np.interp(T,np.linspace(0,1,80),S[:,k]) for k in range(3)],1);r=[w*(.42+.58*sin(pi*min(1,t*1.55)*.5))*(1-max(0,t-.30)/.70)**.72+.0006 for t in T];V,F=tub(Q,r,m,up=tuple(up),forma=lambda q:(1,g));return V,F,np.repeat(np.array([hx(c),hx(pt)])[I],m,0)
def ancho_t(i,n,punta): t=i/(n-1);return min(1,t*4+.12)*((1-t)**.6 if punta==1 else min(1,(1-t)*4+.12) if punta==2 else 1)
def pega(v,P,w,c,n=12,sep=.0016,punta=1):
    """tira pintada: se pega a la superficie del volumen v"""
    S=spl(P,n)
    for _ in range(9): d,N=v.muestra(S);S=S-N*np.clip(d,-.02,.02)[:,None]*.9
    T=nor(np.gradient(S,axis=0));X=nor(np.cross(N,T));A=[]
    for i in range(n):
        for e in(-1,-.5,0,.5,1): A.append(S[i]+X[i]*e*(w*ancho_t(i,n,punta)+.0003))
    A=np.array(A)
    for _ in range(4): d,N2=v.muestra(A);A=A-N2*np.clip(d,-.01,.01)[:,None]*.9
    A=A+N2*sep;F=[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(n-1) for j in range(4)];F=F if (nrm(A,F)*N2).sum(1).mean()>0 else [q[::-1] for q in F];return A,F,c
def sobre(f,UV,w,c,ce,n=12,sep=.007,punta=1):
    """tira cosida sobre una lamina f(u,v); ce: centro desde el que mira hacia fuera"""
    Q=spl(np.c_[np.array(UV,float),np.zeros(len(UV))],n)[:,:2];S=np.array([f(*q) for q in Q]);h=.004;N=nor(np.cross([np.array(f(a+h,b))-np.array(f(a-h,b)) for a,b in Q],[np.array(f(a,b+h))-np.array(f(a,b-h)) for a,b in Q]));N=N*np.sign((N*((S-ce)*[1,1,0])).sum(1).mean());T=nor(np.gradient(S,axis=0));X=nor(np.cross(N,T));A=np.array([S[i]+X[i]*e*(w*ancho_t(i,n,punta)+.0004)+N[i]*sep for i in range(n) for e in(-1,0,1)]);F=[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(n-1) for j in(0,1)];F=F if (nrm(A,F)*np.repeat(N,3,0)).sum(1).mean()>0 else [q[::-1] for q in F];return A,F,c
def cuello(r0,r1,a,b,nuez=0.,musc=1.,trap=.10,n='cenidoCuello'):
    """cuello entero de una pieza: nace dentro del pecho, sube por dentro de la mandibula y lo dobla el hueso propio del cuello (nombre cenido*)"""
    y,zc,L=medidas();z1=zc+L;O=CFG['O'];p0=hue('neck01',0);b0=V3(0,p0[1]+.004,min(p0[2],z1+.02)-.045);t0=O+V3(0,.036,.092);m=(b0*.45+t0*.55)+[0,.006,0];v=Vol(np.minimum(b0,t0)-[.16,.13,.03],np.maximum(b0,t0)+[.16,.12,.05],.0042)
    v.mas(v.tubo(spl([b0,m,t0],9),np.interp(np.linspace(0,1,9),[0,.25,.6,1],[r0*1.10,r0,r1,r1*1.02])))
    for s in(1,-1):
        v.mas(v.tubo(spl([b0+[s*.012,-r0*.86,.040],m+[s*r1*.52,-r1*.72,0],t0+[s*r1*.92,-.004,-.006]],8),[.0085*musc+.003]*8),.018)   # esternocleidomastoideos
        v.mas(v.tubo(spl([b0+[s*trap,.018,.022],b0+[s*(r0+.010),.026,.050],m+[s*r1*.66,.030,.010]],8),np.linspace(.030,.018,8)*musc),.034)
    if nuez: v.mas(v.ell(m+[0,-r1*.96,-.004],(.0095,.0085,.0110)),.014)
    V,F=v.malla();N=nrm(V,F);C=tono(N,a,b);h=nor(hx(a)*0+1);C=mix(C,hx(a)*.80,np.exp(-((V[:,0]/.008)**2+((V[:,2]-b0[2]-.045)/.018)**2))*(V[:,1]<p0[1])*.6);C=mix(C,hx(a)*.72,np.clip((V[:,2]-(t0[2]-.080))/.03,0,1)*(V[:,1]<p0[1]+.02)*.7);pon(n,V,F,C,'piel','neck01')
# ======== piezas comunes de la tanda nueva ========
import lib as _L
def corte(v,A,B,n=90):
    """primer corte de A hacia B con la superficie del volumen v, afinado; None si no corta"""
    A,B=np.asarray(A,float),np.asarray(B,float);t=np.linspace(0,1,n);d,_=v.muestra(A+(B-A)*t[:,None]);k=np.flatnonzero(d<0)
    if not len(k): return None
    i=max(1,int(k[0]));a,b=d[i-1],d[i];q=t[i-1]+(t[i]-t[i-1])*np.clip(a/(a-b+1e-9),0,1);return A+(B-A)*q
def frente_v(v,y,zc,L,r=.27):
    """SUP(x,t,o,atras): punto del frente (o la espalda) de un tronco"""
    def f(x,t,o=0.,at=False):
        g=1 if at else -1
        for k in range(16):
            p=corte(v,(x*(1-.05*k),y+g*r,zc+L*t),(x*(1-.05*k),y-g*.02,zc+L*t))
            if p is not None: return V3(x*(1-.0*k),p[1]+g*o-g*abs(x)*.05*k,p[2])
        return V3(x,y+g*o,zc+L*t)
    return f
def vuelta_v(v,y,r=.27):
    """RAD(ang,z,o): punto a la redonda de un tronco"""
    def f(q,z,o=0.):
        e=V3(sin(q),-cos(q),0);p=corte(v,V3(0,y,z)+e*r,V3(0,y,z)+e*.005);return (p if p is not None else V3(0,y,z)+e*.03)+e*o
    return f
def ojos_dib(v,sitios,r,He,col,caja=(1.25,1.0),k=1.,hondo=.0012,**ca):
    """ojos dibujados (parpadean y gesticulan) sobre placas pegadas a cualquier cabeza. sitios: [(centro E, normal, s)]; He: tamano; col: color del fondo o funcion(V,N)"""
    TA=_L.TA;VV=[];FF=[];CC=[];UU=[];b=0;R_=[0,.25,.5,.72,.88,.97,1.];nq=36;Q=np.linspace(0,2*pi,nq,endpoint=False);EX,EU=ca.get('ex',TA.EX),ca.get('eu',TA.EU)
    for c,n,s in sitios:
        c=np.asarray(c,float);n=nor(V3(*n));x=nor(np.cross(n,(0,0,1)));x=x if x[0]>0 else -x;z=np.cross(n,x);z=z if z[2]>0 else -z;V=[];U=[]
        for i,q in enumerate(R_):
            for a in Q:
                dx,dz=sin(a)*q*r*caja[0]*(1-.0*q),cos(a)*q*r*caja[1];p0=c+x*dx+z*dz;p=corte(v,p0+n*.07,p0-n*.10,120);p=p0 if p is None else p;V.append(p+n*(hondo*(1 if i<5 else .3 if i==5 else -2.)));U.append((.5+s*EX+dx/He,EU+dz/He))
        V=np.array(V);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(len(R_)-1) for j in range(nq)];F=F if (nrm(V,F)@n).mean()>0 else [q[::-1] for q in F];N=nrm(V,F);VV.append(V);CC.append(col(V,N) if callable(col) else np.tile(hx(col),(len(V),1)));UU.append(np.array(U));FF+=[tuple(i+b for i in f) for f in F];b+=len(V)
    c0,k0=CFG['cab'];W=(np.vstack(VV)-c0)*k0+c0-[0,0,CFG['off']];TA.mete('cabeza',W,FF,np.vstack(CC),'cara',TA.hw(W),uv=np.vstack(UU));TA.OB[-1]['fj']=True;TA.caraw(**{**dict(sinboca=1,sinnariz=1,rubor=0,pecas=0),**ca})
def ejesN(N,ref=(0,0,1)): N=nor(np.asarray(N,float));ref=(0,1,0) if abs(N@nor(np.array(ref,float)))>.95 else ref;x=nor(np.cross(ref,N));return x,np.cross(N,x),N
def hoja_(p,d,N,l,w,c,c2=None,curva=.0,dos=False,m=6,pt=None,g=.30):
    """hoja o pluma doblada por el nervio: media clara y media oscura"""
    d=nor(np.asarray(d,float));N=np.asarray(N,float);N=nor(N-d*(N@d));s=np.cross(N,d);T=np.linspace(0,1,m);G=[];p=np.asarray(p,float)
    for sg,co in((1,hx(c)),(-1,hx(c2) if c2 else hx(c)*.80)):
        V=np.array([p+d*l*t-N*curva*l*t*t+(s*sg*w*sin(pi*(.06+.94*t)**.85)**.9*(t<1)+N*w*g*sin(pi*t))*e+0 for t in T for e in(0.,1.)]);F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(m-1)]
        if (nrm(V,F)@N).mean()<0: F=[f[::-1] for f in F]
        C=np.tile(co,(len(V),1))
        if pt: C[-4:]=hx(pt)
        G.append((V,F,C))
        if dos: G.append((V-N*.001,[f[::-1] for f in F],C*.76))
    return G
def rollo(P,r,c,m=9,n=None,punta=1.):
    """cordon con las puntas redondas"""
    P=spl(P,n or 16);k=len(P);return (*tub(P,lambda t:r*np.sqrt(max(.02,1-max(0,1-t*(k-1)/1.6)**2))*np.sqrt(max(.02,1-max(0,1-(1-t)*(k-1)/1.6)**2))*(1-(1-punta)*t),m),c)
def espiral_(c,N,r,g,vu,col,s=1,m=7): x,y,N=ejesN(N);n=int(vu*14);return rollo([np.asarray(c)+(x*cos(s*2*pi*vu*t)+y*sin(s*2*pi*vu*t))*(g*.5+(r-g)*t)+N*g*.35 for t in np.linspace(0,1,n)],g,col,m,int(n*1.2))
def calca_(f,P,c,o=.006,m=3,ce=None):
    """dibujo plano (poligono dx,dy) pegado a una superficie f(dx,dy,o)->punto"""
    P=[(a,b) for a,b in P];k=len(P);V=np.array([f(a*e,b*e,o) for e in np.linspace(.01,1,m) for a,b in P]);F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(m-1) for j in range(k)];n=np.array(f(0,0,o+.02))-np.array(f(0,0,o));F=F if (nrm(V,F)@n).mean()>0 else [q[::-1] for q in F];return V,F,hx(c)
estrella_=lambda k,n=5,b=.45,g=0.:[(sin(pi*i/n+g)*(k if i%2==0 else k*b),cos(pi*i/n+g)*(k if i%2==0 else k*b)) for i in range(2*n)]
circulo_=lambda k,n=14:[(sin(2*pi*i/n)*k,cos(2*pi*i/n)*k) for i in range(n)]
luna_=lambda k:[(k*cos(a),k*sin(a)) for a in np.linspace(.9,5.38,11)]+[(k*(.38+.78*cos(a)),k*.78*sin(a)) for a in np.linspace(4.95,1.33,9)]
def manga_(n,s,rr,edges,cols,H=None,fin=.12,dentro='#40202c',cae=.012,nu=29,ini=.02,sup=.045,extra=None,pliegue=.045,np_=7,nom='Manga',mez=.35):
    """manga por filas de color. rr: radios a lo largo; fin: cuanto pasa del codo. Devuelve f(u,t)"""
    a,b,w,U=ejes(n);e=nor(b-a);P=spl([a+[-s*.022,0,.004],a+e*ini,a+(b-a)*.5,b+(w-b)*fin],40);B0=base(e)
    def f(u,t,o=0.):
        x_=np.clip(t,0,1)*39;i=min(38,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(t,np.linspace(0,1,len(rr)),rr)*(1+pliegue*sin(2*pi*u*np_)*t)+o;q=2*pi*u;return c+B0[:,0]*cos(q)*r+B0[:,1]*sin(q)*r-V3(0,0,cae*t)
    W,iw=tr(edges,[max(1,int((edges[i+1]-edges[i])*9)) for i in range(len(edges)-1)]);ex=lambda V:V-(a+e*((V-a)@e)[:,None]);V,F,p_,q_=m3(f,np.linspace(0,1,nu),W,ex);G=[(V,F,np.array([hx(c) for c in cols])[np.array(iw)[q_]])];V,F,_,_=m3(f,np.linspace(0,1,nu),[mez,(mez+1)/2,1.],ex,-.006);G.append((V,F,hx(dentro)))
    if extra: extra(f,G,a,e)
    pon(nom+'.'+n,*une(G),'tela',H or cerca(U,sup),imp=JUSTO);return f
def falda_piernas(pre,g,n=10,seg=3,k=20,r=.024,gv=6,lado=(1,2,3)):
    """cadenas de falda que siguen a cada muslo"""
    m=n;return ('cads',[cadena(f'{pre}{i}_','upperleg01.L' if i in lado else 'upperleg01.R' if (n-i) in lado else 'pelvis',[g(i/m,v) for v in np.linspace(0,1,seg+1)],r=r,g=gv,k=k,kf=.5,d=.84,c=0)[1] for i in range(n)])
def tabla2(g,Ue,cu,We,cw,ex,nu=2,nw=3,gros=0):
    """malla con bordes nitidos en u y en w. cu(i,j)->color"""
    Uu,iu=tr(Ue,nu,.0004);Ww,iw=tr(We,nw);V,F,p,q=m3(g,Uu,Ww,ex,gros);iu,iw=np.array(iu),np.array(iw);return V,F,np.array([hx(cu(iu[a],iw[b])) for a,b in zip(p,q)])
def anillos_(p0,p1,rr,cols,g=.007,m=18): d=nor(np.asarray(p1)-np.asarray(p0));return [(*aro(np.asarray(p0)+(np.asarray(p1)-np.asarray(p0))*(i/max(1,len(cols)-1)),base(d),rr if np.isscalar(rr) else rr[i],g,m,6),c) for i,c in enumerate(cols)]
def placa_c(f,o,g,c,cb,ex,nu=2,nw=2,b=.14):
    """placa abombada con canto de otro color sobre f(u,w,o)"""
    U=[0,b,*np.linspace(b,1-b,nu+1)[1:-1],1-b,1.];W=[0,b,*np.linspace(b,1-b,nw+1)[1:-1],1-b,1.];h=lambda u,w:g*(1. if b<=u<=1-b and b<=w<=1-b else 0.)
    V,F,p,q=m3(lambda u,w:f(u,w,o+h(u,w)),U,W,ex);V2=np.array([(p[i] in(0,len(U)-1)) or (q[i] in(0,len(W)-1)) for i in range(len(V))]);C=np.where(V2[:,None],hx(cb),hx(c));return V,F,C
def cinta_(nom,pre,padre,f,edges,cols,o,seg=4,nu=5,gro=.0055,som=.80,mat='tela',fl=None,extra=None,ig=.95,**k):
    """cinta de tela con cuerpo, dos caras y fisica. f(u,v)->punto"""
    H=cads(pre,padre,f,[.5],seg,**{**dict(c=80,r=.026,g=4,k=7),**k});af=lambda V:np.tile(np.asarray(o,float),(len(V),1));W,iw=tr(edges,[max(1,int(round((edges[i+1]-edges[i])*seg*3))) for i in range(len(edges)-1)],.0015);S=[]
    for q in(gro,-gro):
        V,F,p,w=m3(lambda u,v:np.array(f(u,v))+np.asarray(o)*q*np.sqrt(max(.0,1-ig*(2*u-1)**4)),np.linspace(0,1,nu),W,af);F=F if q>0 else [t[::-1] for t in F];S.append((V,F,np.array([hx(c) for c in cols])[np.array(iw)[w]]*(1 if q>0 else som)))
    if fl:
        for j in range(fl[0]): u=(j+.5)/fl[0];p=np.array(f(u,1.));S.append(rollo([p+[0,0,.005],p-[0,0,fl[1]*.55],p-[0,0,fl[1]]],fl[2],fl[3][j%len(fl[3])],5,5))
    if extra: extra(S)
    pon(nom,*une(S),mat,H,imp=JUSTO)
def roseton_(v,c,x,z,k,col,sep=.0016,n=3,g=.2,w=.34):
    """mancha de felino: arcos sueltos alrededor de un hueco"""
    return [pega(v,[np.asarray(c)+(np.asarray(x)*cos(a)+np.asarray(z)*sin(a))*k for a in np.linspace(g+2*pi*i/n,g+2*pi*(i+.68)/n,5)],k*w,col,7,sep,2) for i in range(n)]
def medidas_v(v,y,zc,L): return frente_v(v,y,zc,L),vuelta_v(v,y)
# ======== mas piezas comunes (tanda del 29 de diciembre) ========
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def mosaico(f,nu,nv,col,o):
    """cuadros sueltos, un color por cuadro. f(u,v)->punto; o: hacia donde mira"""
    V=[];C=[];F=[]
    for i in range(nv):
        for j in range(nu):
            c=col(i,j)
            if c is None: continue
            b=len(V);V+=[f(j/nu,i/nv),f((j+1)/nu,i/nv),f((j+1)/nu,(i+1)/nv),f(j/nu,(i+1)/nv)];C+=[hx(c)]*4;F.append((b,b+1,b+2,b+3))
    V=np.array(V,float);F=[q if np.cross(V[q[1]]-V[q[0]],V[q[3]]-V[q[0]])@np.asarray(o,float)>0 else q[::-1] for q in F];return V,F,np.array(C)
def caja_(c,t,R,cs,b=.006):
    """caja con cantos vivos biselados; cs: (frente, lados, canto)"""
    x,y,z=t;V=[];F=[];C=[];ax=[(0,1,2),(1,2,0),(2,0,1)];c=np.asarray(c,float)
    for a,p,q in ax:
        for s in(1,-1):
            for k,(d,e) in enumerate(((0,b),(b,0))): pass
            B=len(V)
            for i,j in((-1,-1),(1,-1),(1,1),(-1,1)): v=np.zeros(3);v[a]=s*t[a];v[p]=i*(t[p]-b);v[q]=j*(t[q]-b);V.append(c+R@v);C.append(hx(cs[0] if (a==2) else cs[1]))
            F.append((B,B+1,B+2,B+3)[::s])
    for a,p,q in ax:   # biseles
        for s1 in(1,-1):
            for s2 in(1,-1):
                B=len(V)
                for e,(i,j) in((-1,(0,b)),(1,(0,b)),(1,(b,0)),(-1,(b,0))): v=np.zeros(3);v[q]=e*(t[q]-b);v[a]=s1*(t[a]-i);v[p]=s2*(t[p]-j);V.append(c+R@v);C.append(hx(cs[2]))
                F.append((B,B+1,B+2,B+3))
    V=np.array(V);N=[np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]) for f in F];F=[f if n@(V[list(f)].mean(0)-c)>0 else f[::-1] for f,n in zip(F,N)];return V,F,np.array(C)
def plano_(c,R,x0,x1,y0,y1,co,z=0.): return np.array([c+R@V3(a,b,z) for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]),[(0,1,2,3)],np.tile(hx(co),(4,1))
def lama(P,m,A,C,k=None):
    """malla cerrada en vueltas de len(A) columnas"""
    nq=len(A);n=len(P)//nq;F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(n-1) for j in range(nq)];return P,F,np.tile(C,(n,1))
def guedeja(P,w,n=7,m=30,cs=('#fffdf6','#d9d6e4','#b4aec8'),pl=.80,amp=.15,lleno=.50,up=(0,-1,.1)):
    """mechon ancho peinado: surcos a lo largo con franjas nitidas"""
    A=[];I=[];d=2*pi/n
    for i in range(n):
        for a,b,c in((-.14,.14,2),(.14,.40,1),(.40,.86,0)): A+=[(i+a)*d+.0004,(i+b)*d-.0004];I+=[c]*2
    A=np.array(A);S=spl(P,m);T=nor(np.gradient(S,axis=0));u=np.linspace(0,1,m);V=[]
    for p,q,t in zip(S,T,u):
        x=nor(np.cross(np.array(up,float),q));y=np.cross(q,x);k=(w*(lleno+(1-lleno)*sin(pi*min(1,t*1.7)*.5))*(1-max(0,t-.22)/.78)**.80+.0004)*(1+amp*(np.abs(np.sin(A*n/2))-.6))*(1 if t>0 else .4);V.append(p+np.outer(np.cos(A)*k,x)+np.outer(np.sin(A)*k*pl,y))
    V,F,C=lama(np.vstack(V),m,A,np.array([hx(cs[i]) for i in I]));F=F if (nrm(V,F)*(V-np.repeat(S,len(A),0))).sum(1).mean()>0 else [f[::-1] for f in F];return V,F,C
def disco_(c,R,r,cols,n=28,h=.0):
    """dibujo de anillos planos [(radio exterior, color)] de fuera adentro, en el plano de R"""
    G=[]
    for i,(q,co) in enumerate(cols):
        P=[np.asarray(c,float)+(R[:,0]*cos(a)+R[:,1]*sin(a))*r*q+R[:,2]*(h+.0009*i) for a in np.linspace(0,2*pi,n,endpoint=False)];f=tuple(range(n));f=f if np.cross(P[1]-P[0],P[2]-P[0])@R[:,2]>0 else f[::-1];G.append((np.array(P),[f],np.tile(hx(co),(n,1))))
    return G
def hojas_(L): return [h for a in L for h in hoja_(*a[:6],**a[6])]
LA=((1,'L'),(-1,'R'))
def fuera_(c): return lambda V:(V-np.asarray(c,float))*[1,1,0]
def tira_fija(nom,hueso,f,edges,cols,o,seg=4,nu=5,g=.0045,mat='tela'):
    """cinta de dos caras pegada a un hueso, sin fisica (antebrazos y tobillos)"""
    W,iw=tr(edges,[max(1,int(round((edges[i+1]-edges[i])*seg))) for i in range(len(edges)-1)],.0015);S=[];o=np.asarray(o,float)
    for q in(1,-1): V,F,p,w=m3(lambda u,v:np.array(f(u,v))+o*q*g*np.sqrt(max(.04,1-(2*u-1)**4)),np.linspace(0,1,nu),W,lambda V:np.tile(o*q,(len(V),1)));S.append((V,F,np.array([hx(c) for c in cols])[np.array(iw)[w]]*(1 if q>0 else .82)))
    pon(nom,*une(S),mat,hueso,imp=JUSTO)
def caja_(c,t,R,cs,b=.006):
    """caja con cantos vivos biselados; cs: (frente, lados, canto)"""
    x,y,z=t;V=[];F=[];C=[];ax=[(0,1,2),(1,2,0),(2,0,1)];c=np.asarray(c,float)
    for a,p,q in ax:
        for s in(1,-1):
            for k,(d,e) in enumerate(((0,b),(b,0))): pass
            B=len(V)
            for i,j in((-1,-1),(1,-1),(1,1),(-1,1)): v=np.zeros(3);v[a]=s*t[a];v[p]=i*(t[p]-b);v[q]=j*(t[q]-b);V.append(c+R@v);C.append(hx(cs[0] if (a==2) else cs[1]))
            F.append((B,B+1,B+2,B+3)[::s])
    for a,p,q in ax:   # biseles
        for s1 in(1,-1):
            for s2 in(1,-1):
                B=len(V)
                for e,(i,j) in((-1,(0,b)),(1,(0,b)),(1,(b,0)),(-1,(b,0))): v=np.zeros(3);v[q]=e*(t[q]-b);v[a]=s1*(t[a]-i);v[p]=s2*(t[p]-j);V.append(c+R@v);C.append(hx(cs[2]))
                F.append((B,B+1,B+2,B+3))
    V=np.array(V);N=[np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]) for f in F];F=[f if n@(V[list(f)].mean(0)-c)>0 else f[::-1] for f,n in zip(F,N)];return V,F,np.array(C)
def plano_(c,R,x0,x1,y0,y1,co,z=0.): return np.array([c+R@V3(a,b,z) for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]),[(0,1,2,3)],np.tile(hx(co),(4,1))
def aro_(c,R,r,cols,h,g=.010,m=36,e=1.):
    """anillo cilindrico por bandas: cols de abajo arriba"""
    c=np.asarray(c,float);n=len(cols);G=[];A=np.linspace(0,2*pi,m,endpoint=False)
    for i,co in enumerate(cols):
        z0,z1=-h+2*h*i/n,-h+2*h*(i+1)/n;gg=g*(1.25 if (i%2) else 1.);V=np.array([c+R[:,2]*z+(R[:,0]*cos(a)+R[:,1]*sin(a)*e)*(r+q) for z,q in((z0,0),(z0,gg),(z1,gg),(z1,0)) for a in A]);F=[(k*m+j,k*m+(j+1)%m,(k+1)*m+(j+1)%m,(k+1)*m+j) for k in range(3) for j in range(m)];ce=np.tile(np.array([c]),(len(V),1));F=F if (nrm(V,F)*(V-ce)).sum(1).mean()>0 else [q_[::-1] for q_ in F];G.append((V,F,co))
    return G
def placa2(g,gr,c,cb,ex,nu=3,nw=3,b=.13,b2=None):
    b2=b2 or b;h=lambda u,w:gr*(min(1,min(u,1-u)/b+.001)*min(1,min(w,1-w)/b2+.001))**.5;return tabla2(lambda u,w:g(u,w,h(u,w)),[0,b,1-b,1.],lambda i,j:c if i==1 and j==1 else cb,[0,b2,1-b2,1.],None,ex,nu,nw)
def supel(q,a,b,n=4.): return (abs(sin(q)/a)**n+abs(cos(q)/b)**n)**(-1./n)
def almohada(f,a,b,nr=8,nq=64,h=.0,n=4.,bajo=.0):
    """cojin de contorno redondeado sobre f(x,z,o): malla en anillos con canto metido"""
    R=[.001,.25,.5,.7,.84,.93,.985,1.0][:nr];Q=np.linspace(0,2*pi,nq,endpoint=False);V=[]
    for r in R:
        for q in Q: k=supel(q,a,b,n)*r;V.append(f(sin(q)*k,cos(q)*k,h*(1-r**3.2)-bajo*(r>.99)))
    V=np.array(V);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(len(R)-1) for j in range(nq)];o=np.array(f(0,0,.05))-np.array(f(0,0,0));F=F if (nrm(V,F)@o).mean()>0 else [q[::-1] for q in F];return V,F
def vivo_(f,a,b,g,c,o=0.,n=4.,nq=65): return (*tub([f(sin(q)*supel(q,a,b,n),cos(q)*supel(q,a,b,n),o) for q in np.linspace(0,2*pi,nq)],g,7,cap=False),c)
def tubo_v(P,rf,m,nom,mat,hueso,cf,nz=None,forma=None,up=(0,-1,0),**k):
    """tubo por vueltas dobladas: rf(i,t)->radio y cf(i)->color por tramo, sin degradados entre tramos"""
    n=nz or len(P);S=spl(P,n+1);T=nor(np.gradient(S,axis=0));x=nor(np.cross(up,T[0]));V=[];C=[];B=[]
    for t in T: x=nor(x-t*(x@t));B.append((x,np.cross(t,x)))
    for i in range(n):
        for j in(i,i+1): r=rf(i,j/n);V+=[S[j]+(B[j][0]*cos(a)*(forma(a)[0] if forma else 1)+B[j][1]*sin(a)*(forma(a)[1] if forma else 1))*r for a in np.linspace(0,2*pi,m,endpoint=False)];C+=[hx(cf(i))]*m
    V=np.array(V);F=[(q*m+j,q*m+(j+1)%m,(q+1)*m+(j+1)%m,(q+1)*m+j) for q in range(2*n-1) for j in range(m)];ce=np.repeat(np.array([S[j] for i in range(n) for j in(i,i+1)]),m,0);F=F if (nrm(V,F)*(V-ce)).sum(1).mean()>0 else [q[::-1] for q in F]
    if nom is None: return V,F,np.array(C)
    pon(nom,V,F,np.array(C),mat,hueso,imp=JUSTO,**k)
