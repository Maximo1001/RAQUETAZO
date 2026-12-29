"""Atajos de alto nivel sobre esculpe.py: camisas, casacas, pantalones, cintos, bolsillos, peinados. Todo de una pieza y con sus bordes."""
bw=lambda c:c['bLw']+c['bRw']
bz=lambda c:np.maximum(c['bL']*(c['bLw']>.35),c['bR']*(c['bRw']>.35))
pz=lambda c:np.maximum(c['pL']*(c['pLw']>.3),c['pR']*(c['pRw']>.3))
def c_manga(c,t1,lados='LR'):
    f=np.full(len(c['z']),1.)
    for s in 'LR': m=c['b'+s+'w']>.35;np.minimum.at(f,np.flatnonzero(m),((t1-c['b'+s])*.25)[m] if s in lados else np.full(m.sum(),0.)+(.0-c['b'+s][m])*.25)
    return f
def c_cuello(Q,h=0,inc=.40,pico=0,pw_=.05): n=bon('neck01');return h-(Q[:,2]-n[2])-(Q[:,1]-n[1])*inc-(pico*np.clip(1-np.abs(Q[:,0])/pw_,0,1)*(Q[:,1]<n[1]) if pico else 0)
def c_bajo(Q,c,z,ond=0): return np.where(bw(c)>.35,1.,Q[:,2]-Z(z)-(ond*np.sin(np.radians(c['a'])*6) if ond else 0))
def c_abre(Q,c,w): w=np.array([w(z) for z in c['z']]) if callable(w) else w;return np.where((Q[:,1]<cw0+.02)&(bw(c)<.5),np.abs(Q[:,0])-w,1.)
def arruga(k=1.,codo=1.,cint=1.,rod=1.):
    """pliegues dibujados: cintura, codo, puno, rodilla y tobillo; la simulacion los remata"""
    def f(V,c):
        d=cint*.0055*np.sin(V[:,2]*62+V[:,0]*30+2*ruido3(V,14))*np.exp(-((c['z']-.28)/.22)**2)*(bw(c)<.5)*((c['pLw']+c['pRw'])<.6)
        for s in 'LR':
            t=c['b'+s];w=c['b'+s+'w']>.4;d=d+codo*w*(.0080*np.sin(t*30+3.0*V[:,1]/.05+ruido3(V,20,1))*np.exp(-((t-1.02)/.26)**2)+.0060*np.sin(t*34+2.2*V[:,1]/.05)*np.exp(-((t-1.60)/.18)**2)+.004*np.sin(t*20-2*V[:,1]/.05)*np.exp(-((t-.35)/.2)**2))
            t=c['p'+s];w=c['p'+s+'w']>.3;d=d+rod*w*(.007*np.sin(t*34+2.6*V[:,1]/.06+ruido3(V,16,3))*np.exp(-((t-1.05)/.17)**2)+.008*np.sin(t*40+2*V[:,1]/.06)*np.exp(-((t-1.62)/.16)**2)+.006*np.sin(t*30-3*V[:,0]/.05)*np.exp(-((t-.12)/.16)**2))
        return d*k
    return f
def top(col,z0=.08,manga=1.75,cuello=0.,off=.012,abre=None,vuelo=None,sim=None,zonas=(),forro=None,oculta=(),pico=0,pw_=.05,arr=1.,nom='top',dec=.36,sub=1,mat='tela',gl=None,suav=14,
        bajo=None,puno=None,ribc=None,frente_=None,lados='LR',infla=None,campo=None,borde=.012,inc=.40,tapa=True):
    """camisa, chaqueta, tunica... de una pieza. bajo/puno/ribc/frente_ = (color, grosor, alto[, mat]) remates de cada borde. infla=(t, ancho, cuanto) manga abombada"""
    C=lambda Q,c:np.minimum(np.minimum(np.minimum(np.minimum(c_bajo(Q,c,z0),c_manga(c,manga,lados)),c_cuello(Q,cuello,inc,pico,pw_)),1. if abre is None else c_abre(Q,c,abre)),1. if campo is None else campo(Q,c))
    def of(Q,c):
        o=np.full(len(Q),float(off)) if not callable(off) else off(Q,c)
        if vuelo: o=o+vuelo*np.exp(-((c['z']-z0)/.20)**2)*(bw(c)<.5)
        if infla:
            for t0,an,k in(infla if isinstance(infla[0],tuple) else (infla,)): o=o+k*np.exp(-((bz(c)-t0)/an)**2)*(bz(c)>.005)
        return o
    J=prenda(nom,C,of,col,suav=suav,dec=dec,sub=sub,pliegues=arruga(arr) if arr else None,sim=(dict(frames=20,sobra=.032,rig=12) if sim is True else sim),zonas=zonas,forro=forro,oculta=oculta,mat=mat,gl=gl,borde=borde,tapa=tapa);J.campo=C;J.tipo={}
    yn=bon('neck01')[2]
    for l in J.lz:
        q=J.V[l];m=q.mean(0)
        k='puno' if abs(m[0])>.10 and np.abs(q[:,0]).min()>.05 else ('frente' if abre is not None and (q[:,2].max()-q[:,2].min())>.18 else ('cuello' if m[2]>Z(.8) else 'bajo'));J.tipo.setdefault(k,[]).append(l)
    def rem(l,r,nm,**k): c_,g_,a_=r[:3];filo(J,l,g_,c_,alto=a_,mat=r[3] if len(r)>3 else 'tela',nom=nm,**k)
    for l in J.tipo.get('puno',[]): puno and rem(l,puno,'puno',m=7)
    for l in J.tipo.get('bajo',[]): bajo and rem(l,bajo,'bajo',m=7)
    for l in J.tipo.get('cuello',[]): ribc and rem(l,ribc,'ribc',m=6)
    for l in J.tipo.get('frente',[]):
        q=J.V[l]
        if frente_:
            for s in(1,-1):
                ab=np.array([p for p in l if J.V[p][0]*s>0 and J.V[p][1]<cw0-.02 and Z(z0)+.012<J.V[p][2]<yn-.035 and c_abre(J.V[p:p+1],{k_:v_[None] if np.ndim(v_)==0 else v_[p:p+1] for k_,v_ in coord(J.V[p:p+1],J.w[p:p+1]).items()} if 0 else coord(J.V[p:p+1],J.w[p:p+1]),abre)[0]<.022])
                if len(ab)>5: ab=ab[np.argsort(J.V[ab][:,2])];rem(ab,frente_,f'frente{s}',cier=False,n=26,suav=6)
        if bajo: ab=np.array([p for p in l if J.V[p][2]<Z(z0)+.022]);an=np.arctan2(J.V[ab][:,0],-(J.V[ab][:,1]-cw0))%(2*PI_);rem(ab[np.argsort(an)],bajo,'bajo',cier=False,n=54,suav=6)
        if ribc: ab=np.array([p for p in l if J.V[p][2]>yn-.045]);an=np.arctan2(J.V[ab][:,0],-(J.V[ab][:,1]-bon('neck01')[1]))%(2*PI_);rem(ab[np.argsort(an)],ribc,'ribc',cier=False,n=26,suav=5)
    return J
def pant(col,z1=.20,t1=1.75,off=.012,vuelo=0,ancho=None,sim=True,zonas=(),forro=None,arr=1.,nom='panta',dec=.36,sub=1,mat='tela',gl=None,suav=12,bajo=None,cintura=None,lados='LR',col2=None,tapa=True,oculta=(),sobra=.03,rig=14):
    """pantalon, malla o bombacho. ancho=(t, sigma, cuanto) para abombar; vuelo = campana al final"""
    def C(Q,c):
        f=np.minimum(Z(z1)-Q[:,2],1.)
        for s in 'LR': m=c['p'+s+'w']>.3;np.minimum.at(f,np.flatnonzero(m),((t1 if s in lados else .06)-c['p'+s])[m]*.40)
        return np.where(bw(c)>.3,-1,f)
    def of(Q,c):
        o=np.full(len(Q),float(off)) if not callable(off) else off(Q,c)
        if ancho:
            for a in(ancho if isinstance(ancho[0],tuple) else (ancho,)): o=o+a[2]*np.exp(-((pz(c)-a[0])/a[1])**2)
        if vuelo: o=o+vuelo*suave((pz(c)-(t1-.8))/.8)
        return o
    zz=list(zonas)
    if col2 is not None: zz=[(lambda Q,c:np.where((c['pRw']>.3)|(Q[:,0]<0),-Q[:,0]+.0,-1),col2)]+zz
    J=prenda(nom,C,of,col,suav=suav,dec=dec,sub=sub,pliegues=arruga(arr) if arr else None,sim=(dict(frames=16,sobra=sobra,rig=rig,grav=.5) if sim is True else sim),zonas=zz,forro=forro,mat=mat,gl=gl,tapa=tapa,oculta=oculta);J.campo=C;J.bajos=[l for l in J.lz if J.V[l][:,2].mean()<Z(z1)-.05];J.cint=[l for l in J.lz if J.V[l][:,2].mean()>=Z(z1)-.05]
    if bajo: [filo(J,l,bajo[1],bajo[0],alto=bajo[2],mat=bajo[3] if len(bajo)>3 else 'tela',nom='bajoP',m=8) for l in J.bajos]
    if cintura: [filo(J,l,cintura[1],cintura[0],alto=cintura[2],mat=cintura[3] if len(cintura)>3 else 'tela',nom='cinturaP',m=7) for l in J.cint]
    return J
def funda2(k,t0,t1,off,col,lados='LR',bajo=None,alto_=None,mat='tela',gl=None,sub=0,suav=5,nom='funda',zonas=(),arr=0,sim=None,dec=.5,borde=.008,tapa=True):
    """guante largo, media, cana de bota, armadura de brazo o pierna: ajustada a un tramo"""
    J=[]
    for s in lados:
        C=lambda Q,c,s=s:np.where(c[k+s+'w']>.4,np.minimum(c[k+s]-t0,t1-c[k+s])*(.25 if k=='b' else .40),-1);M=prenda(nom+s,C,off,col,suav=suav,sub=sub,dec=dec,mat=mat,gl=gl,zonas=zonas,pliegues=arruga(arr) if arr else None,sim=sim,borde=borde,tapa=tapa);J.append(M);r=rama(s,k);M.campo=C
        for l in M.lz:
            m=M.V[l].mean(0);e=(alto_ if np.linalg.norm(m-r(t0))<np.linalg.norm(m-r(min(2,t1))) else bajo)
            if e: filo(M,l,e[1],e[0],alto=e[2],mat=e[3] if len(e)>3 else 'tela',nom=nom+'F',m=7)
    return J
def guante(col,t0=1.75,dedos=True,off=.004,puno=None,mat='tela',lados='LR'): return funda2('b',t0,9 if dedos else 2.42,off,col,lados=lados,alto_=puno,bajo=None if dedos else (oscuro(col,.3),.004,.004),mat=mat,suav=2,nom='guante')
def cinto(z,col,off=.026,alto=.018,g=.006,heb=None,heb_col='#e8c060',mat='plas',trab=None,tach=None,inc=0,pat=None):
    """cinturon pegado a la cintura con hebilla de verdad ('caja','redonda','placa'), trabillas y tachuelas"""
    ribete([elipse(z,off)(a)+[0,0,inc*np.sin(a)] for a in np.linspace(0,2*PI_,40,endpoint=False)],g,col,cier=True,alto=alto,nom='cinto',mat=mat,m=7,pat=pat);q=elipse(z,off+g)(0);H=[]
    if heb=='caja': H=[(*caja(q,(alto*1.45,.006,alto*1.35)),heb_col),(*caja(q+[0,-.005,0],(alto*.95,.005,alto*.80)),oscuro(col,.35)),(*caja(q+[alto*.1,-.010,0],(.0028,.0035,alto*.9)),heb_col)]
    if heb in('redonda','placa'): rr=alto*(1.9 if heb=='placa' else 1.5);H=[(*torno(q,[(-.006,rr),(.004,rr*1.03),(.010,rr*.86),(.012,0)],18,giro(90)),heb_col)]+[(*elip(q+[np.sin(a)*rr*.82,-.008,np.cos(a)*rr*.82],rr*.10,5,7),oscuro(heb_col,.25)) for a in np.linspace(0,2*PI_,9)[:-1]]
    if trab: H+=[(*caja(elipse(z,off+g*.8)(a),(.0065,.005,alto*1.25),giro(0,0,np.degrees(a))),trab) for a in(-1.9,-1.0,1.0,1.9,2.75,-2.75)]
    if tach: H+=[(*elip(elipse(z,off+g)(a),(.0085,.0085,.0085),5,8),tach) for a in np.linspace(-2.9,2.9,15) if abs(a)>.4]
    if H: fijo(H,'spine05','hebilla','metal')
def bolsillo(J,x,z,w,h,col,canto,solapa=None,boton_=None,alza=.007,atras=False,nom='bol'):
    """bolsillo cosido con solapa y boton; x,z centro (z en metros sobre Z(0))"""
    cz=Z(z);sg=(lambda Q:Q[:,1]>cw0) if atras else (lambda Q:Q[:,1]<cw0);B_=lambda Q,c:np.where(sg(Q)&(bw(c)<.4),np.minimum(w-np.abs(Q[:,0]-x),np.minimum(Q[:,2]-(cz-h)-.10*np.abs(Q[:,0]-x),cz+h-Q[:,2])),-1);parche(J,B_,alza,col,canto=canto,nom=f'{nom}{x:.2f}')
    if solapa: S_=lambda Q,c:np.where(sg(Q)&(bw(c)<.4),np.minimum(w+.004-np.abs(Q[:,0]-x),np.minimum(Q[:,2]-(cz+h*.35)-.0+.22*np.abs(Q[:,0]-x)*1.,cz+h+.006-Q[:,2])),-1);parche(J,S_,alza+.006,solapa,canto=canto,nom=f'{nom}s{x:.2f}')
    if boton_: p,n,_=sobre_prenda(J,[x,-.3 if not atras else .3,cz+h*.55]) if 0 else sobre_prenda(J,(frente if not atras else espalda)(z+h*.45/(Z(1)-Z(0)),x,.02));cose(J,[(*elip(p+n*(alza+.010),(.0085,.0085,.0085),5,8),boton_)],nom='botB',mat='metal',ref=p)
def botonera(J,zs,xs=(0,),r=.0095,col='#e8c060',alza=.004,mat='metal',ojal=None):
    for z in zs:
        for x in xs: p,n,_=sobre_prenda(J,frente(z,x,.02));cose(J,[(*elip(p+n*alza,(r,r,r),6,10),col)]+([(*tubo([p+n*.003-[r*2.2,0,0],p+n*.003+[r*2.2,0,0]],.0022,m=4)[:2],ojal)] if ojal else []),nom='boton',mat=mat,ref=p)
def costura(J,L,r,col,alza=.003,mat='tela',alto=None,nom='costura',n=16,cier=False,pat=None):
    """vivo, cremallera o galon que recorre la prenda por una linea de puntos (se pega a su superficie)"""
    Q=spl(np.asarray(L,float),n);tr=cKDTree(J.V);_,i=tr.query(Q);a=J.V[i].copy();nn=J.N[i];w=J.w[i]
    for _ in range(3): a[1:-1]=(a[:-2]+2*a[1:-1]+a[2:])/4
    K=Malla();K.V,K.N,K.w=a+nn*alza,nn,w;K.lz=[np.arange(n)];return filo(K,0,r,col,alto=alto,mat=mat,nom=nom,cier=cier,n=n,suav=1,pat=pat,m=6)
def emblema(J,z,x,poly,col,alza=.006,atras=False,nom='emblema',mat='tela',g=.005,canto=None):
    """dibujo recortado y cosido a la prenda; poly en metros"""
    f=(espalda if atras else frente)(z,x,.0);p,n,_=sobre_prenda(J,f+[0,.03 if atras else -.03,0]);R=alinea([0,-1,0],n);v,fc=placa([0,0,0],poly if not atras else [(-a,b) for a,b in poly][::-1],g);R=np.column_stack([nor(np.cross([0,0,1],n)*-1),-n,np.cross(n,nor(np.cross([0,0,1],n)*-1))]);R=R if np.linalg.det(R)>0 else R*[1,1,-1];R=R if R[2,2]>0 else R*[-1,1,-1];V_=v@R.T+p+n*alza;L=[(V_,fc,col)]
    if canto: q=np.array([(R@np.array([a,-g/2-.001,b]))+p+n*alza for a,b in poly]);L.append((*tubo(np.concatenate([q,q[:1]]),.0026,up=-n if 0 else n,m=5,cap=False)[:2],canto))
    cose(J,L,nom=nom,mat=mat,ref=p)
def cuelloV(perfil,col,col2=None,canto=None,ab=2.25,ond=.040,n=28,nom='cuelloA',yo=.012,picos=None,mat='tela',rc=.006):
    """cuello levantado: perfil [(radio, alto)...] de abajo arriba; col2 por dentro"""
    y=bon('neck01')[1];a=np.linspace(-ab,ab,n)+PI_;R=[np.stack([np.sin(a)*q,y+yo-np.cos(a)*q*.92,Z(1.10)+h+ond*np.cos(a-PI_)*i/max(1,len(perfil)-1)],1) for i,(q,h) in enumerate(perfil)];k=len(R);v=np.concatenate(R+[r-(r-[0,y,0])*[.05,.05,0] for r in R]);f=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(k-1) for j in range(n-1)]+[((i+k+1)*n+j,(i+k+1)*n+j+1,(i+k)*n+j+1,(i+k)*n+j) for i in range(k-1) for j in range(n-1)];c=np.tile(hx(col),(len(v),1));c[k*n:]=hx(col2 or col);L=[(v,f,c)]
    if canto: L.append((*tubo(np.concatenate([R[0][:1],R[-1],R[0][-1:]]) if 0 else R[-1],rc,up=(0,0,1),m=6)[:2],canto))
    if picos: L+=[(*tubo([R[-1][i],R[-1][i]+(R[-1][i]-R[-2][i])*.42],lambda t,q:.011*(1-t)+.001,m=6)[:2],picos) for i in range(1,n,5)]
    fijo(L,'spine01',nom,mat);return R
def mecha(a,u,l,lev,gi,w,c,pt=None,cae=.55,punta=.10,rz=.055,g0=.66,g1=.92,cad=None,th=.52,n=8):
    """mechon suelto: nace en (angulo a, altura u), sube con lev (rad) y gira gi grados"""
    r=sobre(a,u,rz);d=nor(np.array([np.sin(np.radians(a+gi)),-np.cos(np.radians(a+gi)),0]));z=np.array([0,0,1.]);m=r+(d*np.cos(lev)+z*np.sin(lev))*l*.55;e=m+(d*np.cos(lev-cae)+z*np.sin(lev-cae))*l*.48;gordo([r-(d*.4+z*.5)*.012,r+(d*np.cos(lev+.25)+z*np.sin(lev+.25))*l*.28,m,e],w,w*th,col=c,pt=pt,g0=g0,g1=g1,n=n,punta=punta)
def pelo_punta(cs,capas=((.985,4,.115,1.20,.056),(.94,7,.120,1.05,.056),(.875,9,.112,.92,.054),(.81,11,.090,.80,.050)),pt=None,s=1,gi=32,frente_=True,atras=-.15,des=0,cae=.55):
    """pelo revuelto por capas; cs = 2-3 tonos"""
    rg=np.random.default_rng(s)
    for u,n_,l,lev,w in capas:
        for i in range(n_):
            a=(360*i/n_+rg.uniform(-9,9)+u*400+180)%360-180
            if not frente_ and abs(a)<48 and u<.93: continue
            mecha(a,u,l*rg.uniform(.82,1.18),lev+rg.uniform(-.16,.16)+(atras if abs(a)>120 else 0),des+rg.uniform(-gi,gi),w*rg.uniform(.85,1.12),cs[i%2],pt=(pt or cs[-1]) if i%3 else cs[min(1,len(cs)-1)],cae=cae)
def mechas_caen(cs,angs,u0,u1,w=.034,th=.016,sal=.14,largo=0,pt=None,s=2,abre=.02,lat=.72,punta=.14):
    """mechones que caen pegados a la cabeza de u0 a u1 y siguen 'largo' metros por debajo"""
    rg=np.random.default_rng(s)
    for i,a in enumerate(angs):
        e=sobre(a,u1,sal);L=[sobre(a*.98,u0,.08),sobre(a,(u0*lat+u1*(1-lat)),sal*.9+.03),e];d=np.array([np.sin(np.radians(a)),-np.cos(np.radians(a)),0])
        if largo: q=largo*rg.uniform(.85,1.12);L+=[e+d*abre+[0,0,-q*.55],e+d*abre*.6+[rg.uniform(-.01,.01),0,-q]]
        gordo(L,w*rg.uniform(.9,1.1),th,col=cs[i%2],pt=pt or (cs[2] if len(cs)>2 else None),n=8 if largo else 6,punta=punta)
def cuerda_(L,r,c1,c2,cier=False,n=50,nom='cuerda',hueso=None): ribete(np.array(L),r,c1,cier=cier,n=n,m=7,nom=nom,pat=lambda t,a,v:np.where((np.sin(t*n*5.2+a*2)>0)[:,None],hx(c1),hx(c2)))
def barba2(cs,largo=.12,ancho=.30,ini=.33,vol=1.,bigote=.09,cae=.02,sube=.0,punta_=.35,capas=3,mosca=True,s=5,w=.024,onda=.006,raya=0):
    """barba por mechones en capas, con bigote peinado. cs: 2-3 tonos; largo en m; ancho: hasta donde sube por la mandibula"""
    rg=np.random.default_rng(s);rf=[0,.03,.12*HC]
    for k in range(capas):
        n=11-2*k
        for i in range(n):
            q=(i/(n-1)*2-1)*(1-.10*k);x=q*ancho;top=(.165-.045*k)+(ini-.13)*suave((abs(q)-.45)/.5);top=min(top,ini);a=en(x*.98,top,.004+.006*k*vol);b=en(x*.90,max(.02,top*.42),(.020+.007*k)*vol);l=largo*(1-abs(q)**1.7*(1-punta_))*(1-.16*k)*rg.uniform(.9,1.1);c=b*np.array([.80,1,1])+[rg.uniform(-onda,onda),-.004,-.030-l*.45];d=b*np.array([.45 if largo>.08 else .75,1,1])+[rg.uniform(-onda,onda)*2-(raya*np.sign(x) if raya else 0)*0,.004,-.032-l];gordo([a,b,c,d],w*rg.uniform(.9,1.15)*(1 if abs(q)<.8 else .85),w*.55,col=cs[(i+k)%2],pt=cs[2] if len(cs)>2 and i%3==1 else None,g0=.45,g1=.8,n=8,ref=rf,punta=.35)
    if mosca: gordo([en(0,.118,.006),en(0,.085,.018),en(0,.03,.024)],w*.7,w*.4,col=cs[0],n=5,ref=rf,punta=.3)
    if bigote:
        for sg in(1,-1):
            for j,(u,f,wd) in enumerate(((.198,.010,1.),(.188,.018,.85),(.206,.006,.7))): gordo([en(sg*.006,u,f),en(sg*bigote*.45,u-.002,f+.010),en(sg*bigote,u-.012-cae*.6+sube*.4,f+.006),en(sg*(bigote+.035+.012*j),u-.018-cae*1.6+sube*1.4,f*.6)+[0,0,-cae*.8]],w*.62*wd,w*.42,col=cs[j%2],pt=cs[2] if len(cs)>2 and j==1 else None,g0=.4,g1=.75,n=8,ref=[0,.0,.16*HC],punta=.3)
def coraza(col,z0=.40,z1=.0,off=.030,lados=None,filo_=None,quilla=.012,nom='peto',forma=None,zonas=(),lat=0,gl=.5,dec=.45):
    """peto de metal de una pieza con quilla central y borde rematado. z1: altura del escote respecto al cuello"""
    C=lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.42,-1,Q[:,2]-Z(z0)-.035*(np.abs(Q[:,0])/.14)**2*(1 if lat==0 else lat)),c_cuello(Q,z1,.45,.045,.10)),np.minimum(.42-bw(c),.9)*.12+(-.030+.0))if 0 else np.minimum(np.where(bw(c)>.40,-1,Q[:,2]-Z(z0)-.030*np.clip(1-np.abs(Q[:,0])/.15,0,1)*-1.),np.minimum(c_cuello(Q,z1,.45,.040,.09),(.34-bw(c))*.16))
    def of(Q,c): q=np.exp(-(Q[:,0]/.035)**2)*(Q[:,1]<cw0);return off+quilla*q+(forma(Q,c) if forma else 0)
    M=prenda(nom,C,of,col,suav=18,sub=0,dec=dec,mat='metal',gl=gl,borde=.014,zonas=zonas,tapa=False);M.campo=C
    if filo_: [filo(M,l,filo_[1],filo_[0],alto=filo_[2],mat='metal',nom='bordeP',m=7) for l in M.lz]
    return M
def placasB(col,filo_,tr=((.42,.90),(1.12,1.82)),off=.018,codo=True,mat='metal',k='b',cop=.052,lados='LR',colc=None):
    """armadura de brazo (k='b') o pierna (k='p'): laminas ajustadas con filo, y codera o rodillera"""
    for t0,t1 in tr: funda2(k,t0,t1,off,col,lados=lados,bajo=filo_,alto_=filo_,mat=mat,suav=8,nom=f'lam{k}{t0:.1f}',dec=.5)
    if codo:
        for s in lados:
            j=rama(s,k)(1.);d=np.array([0,1.,0]) if k=='b' else np.array([0,-1.,0]);q=1 if s=='L' else -1
            if k=='b': d=nor([q*.35,1,.0])
            R=alinea([0,0,1],d);c=j+d*(cop*.62);h=('lowerarm01.' if k=='b' else 'lowerleg01.')+s
            L=[(*elip(c,(cop,cop*1.08,cop*.62),8,14,R,0,.62),colc or col),(*torno(c,[(cop*.02,cop*1.02),(cop*.10,cop*1.10),(cop*.18,cop*1.0)],16,R),filo_[0] if filo_ else col),(*elip(c+d*cop*.58,(cop*.22,)*3,6,9),filo_[0] if filo_ else col)]
            fijo(L,{h:1},'copa'+k,mat)
def hombr2(col,filo_,r=.088,n=3,dz=.016,paso=.036,mat='metal',col2=None,rem=None,inc=26,pinc=0):
    """hombrera de laminas solapadas con filo y remaches"""
    for s,q in(('L',1),('R',-1)):
        p=bon('upperarm01.'+s);b=bon('lowerarm01.'+s);d=nor(b-p);L=[]
        for i in range(n):
            c0=p+d*(.006+paso*i)+[q*.004,0,dz-.005*i];rr=r-.006*i;R=giro(0,q*(inc+8*i),0);v,f=elip(c0,(rr,rr*1.08,rr*.84),7,18,R,0,.50);L.append((v,f,col if i%2==0 else (col2 or col)));e=v[-18:];L.append((*tubo(np.concatenate([e,e[:1]]),.0055,up=lambda x:x-c0,m=6,cap=False)[:2],filo_))
            if rem: L+=[(*elip(v[-36+j]*.6+e[j]*.4,.0055,5,7),rem) for j in range(1,18,3)]
        fijo(L,{'upperarm01.'+s:1},'hombrera'+s,mat)
def une_m(*Ms):
    """varias prendas como una sola superficie (para correas que pasan por encima de todas)"""
    U=Malla();U.V=np.concatenate([m.V for m in Ms]);U.N=np.concatenate([m.N for m in Ms]);U.w=np.concatenate([m.w for m in Ms]);return U
def correa(Ms,L,r,col,alto=None,alza=.006,cier=True,n=64,mat='plas',pat=None,nom='correa',suav=4):
    """correa o cuerda tensa sobre la ropa, con los pesos de lo que pisa"""
    U=une_m(*Ms);L=np.asarray(L,float);Q=spl(np.concatenate([L,L[:1]]) if cier else L,n+1)[:n] if cier else spl(L,n);tr=cKDTree(U.V);d,i=tr.query(Q,6);k=1/(d+1e-3);k/=k.sum(1,keepdims=True);nn=np.einsum('ij,ijk->ik',k,U.N[i]);nn/=np.linalg.norm(nn,axis=1,keepdims=True);sup_=np.einsum('ij,ijk->ik',k,U.V[i]);h=((Q-sup_)*nn).sum(1);a=Q-nn*h[:,None]+nn*alza;w=np.einsum('ij,ijk->ik',k,U.w[i])
    for _ in range(suav):
        p=(np.roll(a,1,0)+2*a+np.roll(a,-1,0))/4
        if not cier: p[0],p[-1]=a[0],a[-1]
        a=p;dd,j=tr.query(a);fu=((a-U.V[j])*U.N[j]).sum(1);a=a+U.N[j]*np.maximum(0,alza*.7-fu)[:,None];w=(np.roll(w,1,0)+2*w+np.roll(w,-1,0))/4 if cier else w
    K=Malla();K.V,K.N,K.w=a,nn,w;K.lz=[np.arange(len(a))];return filo(K,0,r,col,alto=alto,mat=mat,nom=nom,cier=cier,n=n,suav=1,pat=pat,m=7)
def pegada(n,base):
    """el panel n se mueve con los huesos del panel base (delantal sobre falda): nunca se atraviesan"""
    B_=[o for o in OB if o['n']==base][0]
    for o in OB:
        if o['n'] in(n,n+'forro'): _,i=cKDTree(B_['V']).query(o['V']);o['wc']=[B_['wc'][j] for j in i]
    for k in [k for k in CADS if re.fullmatch(re.escape(n)+r'\d+_',k)]: CADS.pop(k)
def pieles(L,l,w,cs,n=30,filas=3,cae=.75,sal=.55,ce=None,cier=True,hueso='spine01',pesos=None,nom='pieles',s=0,m=4):
    """ribete de pelo largo: mechones puntiagudos en varias filas a lo largo de una linea"""
    rg=np.random.default_rng(s);L=np.asarray(L,float);Q=spl(np.concatenate([L,L[:1]]) if cier else L,n*4+1);ce=Q.mean(0) if ce is None else np.asarray(ce,float);G_=[]
    for k in range(filas):
        for i in range(n):
            u=(i+.5*(k%2)+rg.uniform(-.2,.2))/n;p=Q[int(np.clip(u,0,1)*(len(Q)-1))];o=nor((p-ce)*[1,1,.15]);t=nor(np.cross(o,[0,0,1]));e=l*rg.uniform(.75,1.15)*(1-.14*k);z=(k-(filas-1)/2)*l*.34;b=p+[0,0,z];d=o*sal+np.array([0,0,-cae])+t*rg.uniform(-.28,.28)
            v,f,tt,_=tubo([b-o*w*.3,b+o*e*.30+[0,0,-e*.10],b+d*e],lambda q,a,w=w:w*(1-q)**.75*(.75+.5*np.sin(PI_*min(1,1) *q))+.0006 if 0 else w*(1.02-q)**.75,up=o,m=m);c=hx(cs[(i*7+k*3)%len(cs)]);G_.append((v,f,mix(np.tile(c,(len(v),1)),np.array([1.,1,1])*.98,.28*suave((tt-.55)/.45)) if 0 else np.tile(c,(len(v),1))))
    v,f,c=une(G_)
    if pesos is not None: mete(nom,v,f,c,'pelo',pesos(v))
    else: fijo([(v,f,c)],hueso,nom,'pelo')
def pluma1(p,d,up,l,w,col,pt=None,curva=0.,tp=.62,col2=None,m=7):
    """una pluma: lamina con nervio, borde vivo y punta. d hacia donde crece, up normal; curva la dobla hacia -up"""
    p=np.asarray(p,float);d=nor(d);up=np.asarray(up,float);up=nor(up-d*(up@d));b=np.cross(up,d);t=np.linspace(0,1,m);W_=w*np.sin(PI_*np.clip(t*.80+.10,0,1))**.75*(1-t**6);W_[-1]=.0008;W_[0]=w*.18;ej=p+np.outer(t*l,d)-np.outer(curva*l*t**2,up);V=np.concatenate([ej-np.outer(W_,b)-np.outer(W_*.22,up),ej+np.outer(np.full(m,.10*w),up),ej+np.outer(W_,b)-np.outer(W_*.22,up)]);F=[(i,i+1,m+i+1,m+i) for i in range(m-1)]+[(m+i,m+i+1,2*m+i+1,2*m+i) for i in range(m-1)]
    c1=hx(col);c2=c1*.80 if col2 is None else (hx(col2) if isinstance(col2,str) else np.asarray(col2));C=np.concatenate([np.tile(c1,(m,1)),np.tile(c1,(m,1)),np.tile(c2,(m,1))]);tt=np.concatenate([t]*3)
    if pt: C[tt>tp]=hx(pt)
    return V,F,C
def cierra2(L):
    """une laminas y les da la cara de atras"""
    v,f,c=une(L);n=len(v);nn=normales(v,f);return np.concatenate([v,v-nn*.0016]),[tuple(q) for q in f]+[tuple(i+n for i in q[::-1]) for q in f],np.concatenate([c,c*.72])
def esc_cab(e,n,nom,mat='piel',hx_=None,filo_=.010,col=None):
    """malla de un Esc puesta en la cabeza; devuelve V,T,N,C"""
    V,T=e.malla(n);C=e.colores(V,filo_) if col is None else np.tile(hx(col),(len(V),1));en_cabeza(V,T,C,nom,mat,hx_);return V,T,norm_(V,T),C
def pelusa(V,N,w,punto,tam,col,dirf,n=400,nom='pelusa',forma=(.55,2.3),alza=.32,s=0,cab=False):
    """mechoncitos de pelo solapados por la superficie (cab: en espacio de cabeza)"""
    k=len(OB);escamas(V,N,w,punto,tam,col,dirf,n=n,nom=nom,alza=alza,mat='pelo',forma=forma,s=s)
    if cab and len(OB)>k: OB[-1]['V']=OB[-1]['V']+O
def esfera_cab(H_): X['sup']=lambda a,u,f=True:np.stack(np.broadcast_arrays(H_*np.sin(a),-H_*np.cos(a),u),-1)
def dedosR(c1,c2,r=.0135,lados_='LR',mat='plas',palma=None,c3=None):
    """mano mecanica: falanges, nudillos y palma por piezas (usar con sincuerpo(False))"""
    for s in lados_:
        w=bon('wrist.'+s);e=bon('finger3-1.'+s);k_=bon('finger5-1.'+s)-bon('finger2-1.'+s);d=nor(e-w);k_=nor(k_-(k_@d)*d);n=np.cross(d,k_);L=[];q=bon('finger3-3.'+s)-e;n=-n if q@n>0 else n;R=np.column_stack([n,k_,d]);an=np.linalg.norm(bon('finger5-1.'+s)-bon('finger2-1.'+s))/2+r
        fijo([(*caja(w*.52+e*.48,(r*1.35,an*1.02,np.linalg.norm(e-w)*.46),R,.3),palma or c1),(*caja(w*.50+e*.50+n*r*1.25,(r*.5,an*.78,np.linalg.norm(e-w)*.34),R,.35),c3 or c2),(*torno(w,[(-.014,r*2.3),(.0,r*2.7),(.014,r*2.3)],14,alinea([0,0,1],d)),c2)],{'wrist.'+s:1},'palmaR',mat)
        for k in range(1,6):
            for j in range(1,4):
                h,t,_=HU[f'finger{k}-{j}.{s}'];g=r*(1.12 if k==1 else 1.)*(1-.10*(j-1))*(.86 if k==5 else 1);u=nor(t-h);R2_=alinea([0,0,1],u);l=np.linalg.norm(t-h);l=l*(1.12 if j==3 else 1);fijo([(*torno(h,[(l*.12,g*.72),(l*.24,g),(l*.80,g*.95),(l*.95,g*.66)],10,R2_),c1 if j!=3 else (c3 or c1)),(*elip(h,(g*.88,)*3,6,9),c2)],{f'finger{k}-{j}.{s}':1},'falange',mat)
def piston(k,t0,t1,off,r,c1,c2,lados_='LR',mat='metal'):
    """vastago hidraulico pegado a un tramo (brazo 'b' o pierna 'p')"""
    for s in lados_:
        q=1 if s=='L' else -1;f=rama(s,k);o=np.array([off[0]*q,off[1],off[2]]);p0,p1=f(t0)+o,f(t1)+o;m=p0*.45+p1*.55;h=(('upperarm01.','lowerarm01.') if k=='b' else ('upperleg01.','lowerleg01.'))[int((t0+t1)/2>1)]+s;fijo([(*tubo([p0,m],r,m=9)[:2],c1),(*tubo([m*1.0+(p0-m)*.1,p1],r*.55,m=8)[:2],c2),(*tubo([m+(p0-m)*.06,m-(p0-m)*.02],r*1.25,m=9)[:2],c2),(*elip(p0,(r*1.35,)*3,6,9),c2),(*elip(p1,(r*1.2,)*3,6,9),c1)],{h:1},'piston',mat)
def tuercas(c,R,r,n,g,col,h=0.): return [(*torno(c+R@np.array([np.cos(q)*r,np.sin(q)*r,h]),[(-g*.4,g),(g*.5,g),(g*.7,g*.6)],6,R),col) for q in np.arange(n)*2*PI_/n]
def engr(c,r,n,R,col,col2=None,g=.007,rad=5,cu=.34):
    """engranaje macizo con dientes, radios y eje"""
    L=[];a=np.linspace(0,2*PI_,n*4,endpoint=False);k=np.arange(n*4)%4;ro=np.where((k==1)|(k==2),r*1.0,r*.83);p=np.stack([np.cos(a)*ro,np.sin(a)*ro],1);q=np.stack([np.cos(a)*r*.62,np.sin(a)*r*.62],1);m=len(a);V_=np.concatenate([np.c_[p,np.full(m,g)],np.c_[p,np.full(m,-g)],np.c_[q,np.full(m,g)],np.c_[q,np.full(m,-g)]]);F_=[]
    for i in range(m): j=(i+1)%m;F_+=[(i,j,2*m+j,2*m+i),(m+j,m+i,3*m+i,3*m+j),(m+i,m+j,j,i),(2*m+i,2*m+j,3*m+j,3*m+i)]
    L.append((c+V_@R.T,F_,col))
    for i in range(rad): b=i/rad*2*PI_;L.append((*tubo([c+R@np.array([0,0,0]),c+R@np.array([np.cos(b)*r*.68,np.sin(b)*r*.68,0])],r*.075,m=5)[:2],col2 or col))
    L.append((*torno(c,[(-g*1.5,r*cu*.7),(g*1.6,r*cu*.7),(g*2.4,r*cu*.4),(g*2.5,0)],12,R),col2 or col));return L
def tirabuzon(p,l_,r_,g_,vu,k,sg,col,pt=None):
    """rizo largo con huesos"""
    p=np.asarray(p,float);t=np.linspace(0,1,24);L=np.stack([p[0]+sg*.012*t+np.cos(t*vu*2*PI_)*r_*(1-.35*t),p[1]-.006*t+np.sin(t*vu*2*PI_)*r_*(1-.35*t),p[2]-l_*t],1);cadena(k,'head',np.array([p,p-[0,0,l_*.5],p-[0,0,l_]])+O,r=.02,g=6,k=9,kf=.6,d=.9,c=1|2|32);gordo(list(L),g_,g_*.60,col=col,pt=pt,n=24,cad=k,punta=.86,ref=p-[sg*.2,-.05,0],g0=.2,g1=.9)
def rodete(c_,pisos,cs,pt=None):
    """moño de mechones enroscados; pisos=[(z,radio,grosor,n,giro)...]"""
    for z,R_,r_,n_,gi in pisos:
        for i in range(n_): a=i/n_*2*PI_+gi;L=[c_+np.array([np.cos(a+q)*(R_-.012*abs(q-.4)),np.sin(a+q)*(R_-.012*abs(q-.4)),z-r_*.75+r_*1.7*q/.8]) for q in np.linspace(-.12,.95,7)];gordo(L,r_*1.25,r_*.72,col=cs[i%len(cs)],pt=pt,g0=.25,g1=.55,n=9,punta=.80,ref=c_+[0,0,z])
def melena2(angs,cs,largo,k,w=.040,th=.020,u0=.20,sal=.16,pt=None,abre=.03,ond=.012,seg=4,n=15,g=5,kk=6,g0=.62,s=0):
    """melena larga por mechones con huesos: cada angulo un mechon"""
    rg=np.random.default_rng(s)
    for i,a in enumerate(angs):
        d=np.array([np.sin(np.radians(a)),-np.cos(np.radians(a)),0]);e=sobre(a,u0,sal);l=(largo[i%len(largo)] if hasattr(largo,'__len__') else largo)*rg.uniform(.92,1.06);q=lambda t:e+d*(abre*np.sin(t*2.2))+np.array([ond*np.sin(t*5+i),0,-l*t]);kn=f'{k}{i}';cadena(kn,'head',np.array([q(t) for t in np.linspace(0,1,seg+1)])+O,r=.026,g=g,k=kk,kf=.7,d=.9,c=1|2|32);gordo([sobre(a,.88,.11),sobre(a,.56,sal*.98)]+[q(t) for t in np.linspace(0,1,8)],w*rg.uniform(.9,1.12),th,col=cs[i%len(cs)],pt=pt,g0=g0,g1=.95,n=n,cad=kn,punta=.55)
def martilloG(c,d,cab_,col,mango,lm,rm,h,oro):
    """martillo de guerra: cabeza de bloque con bisel, aros y mango"""
    d=nor(d);x=nor(np.cross(d,[0,1,0]));R=np.column_stack([x,np.cross(d,x),d]);return R
def hoja1(p,d,up,l,w,col,col2=None,nerv=None,curva=.12,m=7):
    """hoja con nervio central marcado, dos tonos y punta"""
    v,f,c=pluma1(p,d,up,l,w,col,col2=oscuro(col,.22) if col2 is None else col2,curva=curva,m=m)
    if nerv: c[m:2*m]=hx(nerv)
    return v,f,c
def orejaG(l_,h_,col,dentro,z=.40,x=.44,sube=.35,atras=.30,muesca=(),aros=(),oro='#f0b83a',k=8,n=15):
    """orejas de duende: hoja ancha con hueco, borde grueso, nervios y huesos. l_ largo, h_ alto; muesca=(lado,t); aros=((lado,t,r)...)"""
    for s in(1,-1):
        b=np.array([s*x*HC*.80,.022,z*HC]);d=nor([s*1.,atras,sube]);u=nor(np.cross(d,[0,1,0])*s*-1);u=u*np.sign(u[2]);nn=nor(np.cross(d,u));nn=nn*np.sign(-nn[1]);kn=f'ore{s}';cadena(kn,'head',np.array([b,b+d*l_*.5,b+d*l_])+O,r=.02,g=1,k=12,kf=.5,d=.85,c=1|32);T_=np.linspace(0,1,n);an=lambda t:h_*(np.sin(PI_*np.clip(t*.86+.14,0,1))**.62)*(1-t**5);ar=[];ab=[]
        for t in T_:
            m=1-sum(.45*np.exp(-((t-t0)/.035)**2) for s0,t0 in muesca if s0==s);ar.append(b+d*l_*t+u*(an(t)*.62*m+.03*t*l_)+nn*.006*np.sin(t*3));ab.append(b+d*l_*t-u*(an(t)*.50)+u*.03*t*l_)
        ar,ab=np.array(ar),np.array(ab);V_=[];C_=[];w_=np.linspace(0,1,7)
        for q in w_: V_.append(ab*(1-q)+ar*q-nn*(.030*np.sin(PI_*q))[...,None]*np.sin(PI_*np.clip(T_*.9+.08,0,1))[:,None]*(h_/.10));C_.append(np.tile(hx(dentro if .1<q<.9 else col),(n,1)))
        V_=np.concatenate(V_);C_=np.concatenate(C_);F_=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(6) for j in range(n-1)];n0=normales(V_,F_);F_=F_ if (n0@nn).mean()>0 else [f[::-1] for f in F_];n0=normales(V_,F_);m_=len(V_);VV=np.concatenate([V_+n0*.002,V_-n0*.010]);FF=F_+[tuple(i+m_ for i in f[::-1]) for f in F_];CC=np.concatenate([C_,np.tile(oscuro(col,.12),(m_,1))]);bo=np.concatenate([ab,ar[::-1][1:]]);L=[(VV,FF,CC),(*tubo(bo,lambda t,q:.0095*(h_/.10)**.5*(.55+.45*np.abs(np.cos(PI_*t))),up=nn,m=7)[:2],col)]+[(*tubo([b+d*l_*.12,b+d*l_*.45+u*h_*e*.5,b+d*l_*.78+u*(h_*e*.35+.02*l_)],lambda t,q:.0040*(1-t*.8),m=5)[:2],oscuro(dentro,.18)) for e in(-.35,.05,.45)]
        v,f,c=une(L);mete('orejaG',v+O,f,c,'piel',None,wc=reparte(kn,v+O));G_=[]
        for s0,t0,r in aros:
            if s0==s: i=int(t0*(n-1));p=ab[i]-u*r*.55;G_.append((*tubo([p+(u*np.cos(q)+nn*np.sin(q))*r for q in np.linspace(0,2*PI_,19)],r*.22,up=d,m=6,cap=False)[:2],oro))
        if G_: v,f,c=une(G_);mete('arosG',v+O,f,c,'metal',None,wc=reparte(kn,v+O))
def narizG(largo,r0,r1,col,gancho=.4,u=.40,punta=None,fosas=None,ancho=1.):
    """nariz esculpida que sobresale: puente, bola y aletas; gancho la dobla hacia abajo"""
    e=Esc(.0045);a=en(0,u+.06,-.008);b=en(0,.255,0);t=b+[0,-largo,-largo*gancho];e.cap([a,(a+b)/2+[0,-largo*.45,.006],b+[0,-largo*.75,.004],t],[r0*.55,r0*.85,r0,r1],col,k=.01,n=9);e.elip(t+[0,.002,0],r1*1.12,punta or col,k=.012)
    for s in(1,-1): e.elip(b+[s*r0*.95*ancho,-largo*.12,-.006],[r0*.62,r0*.80,r0*.58],col,k=.014);e.elip(b+[s*r0*.62*ancho,-largo*.30,-r0*.80],[r0*.26,r0*.34,r0*.26],fosas or '#2a2010',k=.004).resta()
    V,T_=e.malla(1300);C=e.colores(V,.012);en_cabeza(V,T_,C,'narizG','piel');return t
def piesE(col,suela,una,ancho=1.,largo=1.,alto=1.,dedos=((-.95,.8),(-.45,.95),(0,1),(.45,.95),(.95,.8)),n=1300,garra=0,mat='piel'):
    """pies descalzos esculpidos, con dedos y uñas"""
    for s in 'LR':
        q=P[cuer][(wf[s][cuer]>.5)];sg=1 if s=='L' else -1;cx=q[:,0].mean()+sg*.004;z0_=q[:,2].min();yb=bon('foot.'+s)[1];e=Esc(.0060);e.elip([cx,yb-.045*largo,z0_+.036*alto],[.056*ancho,.092*largo,.038*alto],col,k=.02).elip([cx,yb+.004,z0_+.060*alto],[.044*ancho,.050,.050*alto],col,k=.04);L=[]
        for a,k_ in dedos: x=cx+np.sin(a)*.050*ancho;y=yb-.052*largo-np.cos(a)*.080*largo;e.elip([x,y,z0_+.021*alto],[.0165*ancho*k_,.030*k_*largo,.0195*alto*k_],col,k=.010);L.append((*tubo([[x,y-.016*largo,z0_+.030*alto],[x,y-.030*largo,z0_+.024*alto],[x,y-.034*largo-garra,z0_+.008]],lambda t,qq:.0115*ancho*k_*(1.02-t)**(.5 if garra else .35),up=(1,0,0),m=7)[:2],una))
        e.caja([cx,yb-.04,z0_-.058],[.4,.4,.060],suela,k=.006).resta();v,t=e.malla(n);fijo([(v,[tuple(i) for i in t],col)]+L,{'foot.'+s:1},'pieE',mat);TAPA.append(('pie',s))
def setaG(p,r,h_,col,lun='#fff6e8',pie='#f6ead2',inc=(0,0)):
    R=giro(*inc);p=np.asarray(p,float);L=[(*tubo([p,p+R@np.array([0,0,h_*.5]),p+R@np.array([0,0,h_])],lambda t,q:r*(.42-.10*t+.12*(1-t)**3),m=9)[:2],pie),(*torno(p+R@np.array([0,0,h_]),[(-.10*r,r*.30),(-.16*r,r*.86),(-.06*r,r*1.02),(.18*r,r*.96),(.48*r,r*.70),(.66*r,r*.32),(.70*r,0)],18,R),col),(*torno(p+R@np.array([0,0,h_-.10*r]),[(-.03*r,r*.34),(-.05*r,r*.84)],16,R),pie)];return L+[(*elip(p+R@np.array([np.cos(a)*r*x,np.sin(a)*r*x,h_+r*z]),(r*k,r*k,r*k*.6),5,7),lun) for a,x,z,k in((.4,.70,.44,.14),(2.0,.62,.50,.17),(3.3,.80,.34,.12),(4.6,.66,.47,.16),(5.6,.86,.26,.11),(1.2,.20,.68,.13))]
def musgo(L,r,cs,n,s=0,al=.7):
    """almohadillas de musgo o follaje apretadas a lo largo de una linea"""
    rg=np.random.default_rng(s);Q=spl(L,n*3);G=[]
    for i in range(n): p=Q[int(i*(len(Q)-1)/max(1,n-1))]+rg.normal(size=3)*r*.45;k=r*rg.uniform(.6,1.1);v,f=elip([0,0,0],(k,k,k*al),6,9);v=v*(1+.16*np.sin(v[:,:1]*260+i)*np.cos(v[:,1:2]*240));G.append((v+p,f,cs[i%len(cs)]))
    return G
def torsoM(col,som,luz=None,k=1.,z0=.10,ab=1,nom='torsoM',manga=.12,ex=()):
    """torso desnudo con pectorales y abdominales de verdad: volumen y sombras de corte limpio"""
    hz=lambda c:c['z'];fr=lambda Q,c:(Q[:,1]<cw0+.03)&(bw(c)<.45);pz_=lambda x:.655+.085*np.clip(np.abs(x)/.13,0,1)**2.4
    def of(Q,c):
        x=np.abs(Q[:,0]);z=hz(c);f=np.clip((cw0+.03-Q[:,1])/.06,0,1)*(bw(c)<.45);p=.016*np.exp(-(((x-.070)/.060)**2+((z-.80)/.115)**2)**1.6);q=0
        if ab:
            for zz in(.24,.355,.465): q=q+.0080*np.exp(-(((x-.034)/.026)**2+((z-zz)/.046)**2)**1.8)
        return .0015+k*f*(p+q)
    li=lambda g,w:(lambda Q,c:np.where(fr(Q,c),w-np.abs(g(Q,c)),-1));Zs=[(li(lambda Q,c:np.where((hz(c)>.60)&(hz(c)<.90),Q[:,0],1),.0024),som),(li(lambda Q,c:np.where(np.abs(Q[:,0])<.150,(hz(c)-pz_(Q[:,0]))*.42,1),.0036),som)]
    if ab: Zs+=[(li(lambda Q,c:np.where((hz(c)>.16)&(hz(c)<.56),Q[:,0],1),.0022),som)]+[(li(lambda Q,c,zz=zz:np.where(np.abs(Q[:,0])<.062,(hz(c)-zz-.05*np.abs(Q[:,0])/.07)*.42,1),.0022),som) for zz in(.295,.410,.520)]+[(li(lambda Q,c:np.where((hz(c)>.14)&(hz(c)<.56),np.abs(Q[:,0])-.066-.018*np.clip(hz(c)-.3,0,1),1),.0020),som)]
    return prenda(nom,lambda Q,c:np.minimum(np.minimum(c_bajo(Q,c,z0),c_manga(c,manga)),c_cuello(Q,-.012)),of,col,suav=3,sub=1,dec=.55,zonas=Zs+list(ex),mat='piel',borde=0,tapa=True)
def alaI(n,b,d,u,l_,h_,col,borde,ven,padre='spine01',k=9,forma=None,g=1,cel=0):
    """ala de insecto: lamina con borde grueso, venas y huesos. d hacia la punta, u ancho"""
    d=nor(d);u=nor(np.asarray(u,float)-d*(np.asarray(u,float)@d));nn=np.cross(d,u);cadena(n,padre,np.array([b,b+d*l_*.5,b+d*l_]),r=.02,g=g,k=k,kf=.55,d=.86,c=0);T_=np.linspace(0,1,15);an=forma or (lambda t:np.sin(PI_*np.clip(t*.80+.10,0,1))**.75*(.55+.6*t)*(1-t**9));ar=np.array([b+d*l_*t+u*h_*an(t)*.62 for t in T_]);ab=np.array([b+d*l_*t-u*h_*an(t)*.45 for t in T_]);V_=[];w_=np.linspace(0,1,6)
    for q in w_: V_.append(ab*(1-q)+ar*q+nn*(.012*np.sin(q*PI_*3)*np.sin(PI_*T_))[...,None].reshape(-1,1))
    V_=np.concatenate(V_);F_=[(i*15+j,i*15+j+1,(i+1)*15+j+1,(i+1)*15+j) for i in range(5) for j in range(14)];m_=len(V_);t_=np.tile(T_,6);C_=np.where((t_>.84)[:,None],hx(borde),hx(col));L=[(np.concatenate([V_+nn*.0012,V_-nn*.0012]),F_+[tuple(i+m_ for i in f[::-1]) for f in F_],np.concatenate([C_,C_])),(*tubo(np.concatenate([ab,ar[::-1][1:]]),lambda t,q:.0062*(1.15-.6*np.sin(PI_*t)),up=nn,m=6)[:2],ven)]
    for e in(-.32,-.05,.22,.46): L.append((*tubo([b+d*l_*.02]+[b+d*l_*t+u*h_*an(t)*e*(.5+.5*t) for t in(.25,.5,.75,.93)],lambda t,q:.0042*(1-t*.65),m=5)[:2],ven))
    for t in(.42,.60,.76): L.append((*tubo([b+d*l_*(t+.03*np.sin(e*9))+u*h_*an(t)*e for e in(-.42,-.25,0,.25,.45,.59)],.0024,m=4)[:2],ven))
    v,f,c=une(L);mete(n,v,f,c,'brillo',None,wc=reparte(n,v))
def enfal(base,ang,z,al=.006):
    """punto y normal sobre la cara exterior de un panel ya creado (ang en grados, z en metros)"""
    B_=[o for o in OB if o['n']==base][0];V_=np.asarray(B_['V']);a=np.degrees(np.arctan2(V_[:,0],-(V_[:,1]-cw0)));i=np.argsort(np.abs((a-ang+180)%360-180)*.004+np.abs(V_[:,2]-z))[:6];p=V_[i].mean(0);q=V_[np.linalg.norm(V_-p,axis=1)<.07]-p;n_=np.linalg.svd(q-q.mean(0),full_matrices=False)[2][2];o=(p-[0,cw0,p[2]]);n_=n_*np.sign(n_@o+1e-9);return p+n_*al,n_
def cosef(base,L,nom,mat='tela'):
    """adornos cosidos a un panel: se mueven con el"""
    v,f,c=une(L);B_=[o for o in OB if o['n']==base][0];_,i=cKDTree(np.asarray(B_['V'])).query(v);mete(nom,v,f,c,mat,None,wc=[B_['wc'][j] for j in i])
def mangaG(pat,t0=1.02,t1=1.72,r0=.052,r1=.060,cae=.20,forro='#ffffff',canto=None,n='mg',ond=.006,lados='LR',g=6,k=8,m=26,filas=9,rc=.0065,mat='tela'):
    """manga de tunica: del codo a la muneca se abre y cuelga con huesos. pat(t,u,v): t a lo largo, u 0 arriba 1 abajo"""
    for s in lados:
        fn=rama(s,'b');e=nor(fn(t1)-fn(t0));q=np.array([0,0,-1.])-e*(-e[2]);q=nor(q);y=np.cross(e,q);kn=f'{n}{s}';b=fn(t0+.72*(t1-t0));cadena(kn,'lowerarm01.'+s,np.array([b+q*r0*.6,b+q*(r0+cae*.52)+e*.012,b+q*(r1+cae)+e*.024]),r=.03,g=g,k=k,kf=.6,d=.86,c=64|2);T_=np.linspace(0,1,filas);A_=np.linspace(0,2*PI_,m,endpoint=False);V=[];tt=[];uu=[]
        for t in T_:
            h=cae*suave(t*1.02)**1.05;r=r0+(r1-r0)*t;c=fn(t0+(t1-t0)*t)
            for a in A_:
                d=(1-np.cos(a))/2;V.append(c+q*(-np.cos(a)*r+h*d**1.4)+y*np.sin(a)*(r*(1-.28*t*d)+ond*np.sin(a*5+1)*t)+e*(.055*d*t*t-.012*t*(1-d)));tt.append(t);uu.append(d)
        V=np.array(V);tt=np.array(tt);uu=np.array(uu);F_=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(filas-1) for j in range(m)];n0=normales(V,F_);ce=np.repeat([fn(t0+(t1-t0)*t)+q*cae*.4*t for t in T_],m,0)
        if ((V-ce)*n0).sum(1).mean()<0: F_=[f[::-1] for f in F_];n0=normales(V,F_)
        w1=reparte(kn,V);w=[((kn,-1,1.),) if (h_:=np.clip((u_-.42)/.30,0,1)*np.clip(t_*2.2,0,1))<=0 else tuple([(kn,-1,1.-h_)]+[(c_,s_,k_*h_) for c_,s_,k_ in w0]) for u_,t_,w0 in zip(uu,tt,w1)];C=pat(tt,uu,V) if callable(pat) else np.tile(hx(pat),(len(V),1));M_=len(V);L=[(np.concatenate([V,V-n0*.006]),F_+[tuple(i+M_ for i in f[::-1]) for f in F_],np.concatenate([C,np.tile(hx(forro),(M_,1))]))];v,f,c=L[0];mete('mangaG',v,f,c,mat,None,wc=w+w)
        if canto: Q=V[-m:];v,f,_,_=tubo(np.concatenate([Q,Q[:1]]),rc,up=e,m=6,cap=False);_,i=cKDTree(Q).query(v);mete('cantoM',v,f,np.tile(hx(canto),(len(v),1)),mat,None,wc=[w[-m:][j] for j in i])
def gorguera(r0,r1,z_,nt,amp,col,canto,cae=.0,hueso='spine01',m=6,yo=-.004,sy=.96):
    """cuello rizado de tela: anillo de laminas onduladas desde el cuello hacia fuera"""
    y0=bon('neck01')[1]+yo;N_=nt*8;a=np.linspace(0,2*PI_,N_,endpoint=False);U=np.linspace(0,1,m);V=np.concatenate([np.stack([np.sin(a)*(r0+(r1-r0)*u),y0-np.cos(a)*(r0+(r1-r0)*u)*sy,Z(z_)-cae*u**1.6-.014*np.cos(a)*(1+u)+amp*u**.8*np.sin(a*nt)],1) for u in U]);F=[(i*N_+j,i*N_+(j+1)%N_,(i+1)*N_+(j+1)%N_,(i+1)*N_+j) for i in range(m-1) for j in range(N_)];n0=normales(V,F);F=F if n0[:,2].mean()>0 else [f[::-1] for f in F];n0=normales(V,F);M_=len(V);som=np.clip(np.tile(np.sin(a*nt),m),-1,1);C=mix(np.tile(hx(col),(M_,1)),oscuro(col,.22),(som<-.35)*1.);L=[(np.concatenate([V+n0*.002,V-n0*.002]),F+[tuple(i+M_ for i in f[::-1]) for f in F],np.concatenate([C,C])),(*tubo(np.concatenate([V[-N_:],V[-N_:-N_+1]]),.0048,up=(0,0,1),m=5,cap=False)[:2],canto)];fijo(L,hueso,'gorguera','tela')
def voluta(J,z,x,r,s=1,v=1,col='#f0c040',g=.0036,atras=False,vu=1.35,alza=.003,cola=.9,n=20,mat='metal'):
    """bordado en relieve: voluta con cola, pegada a la prenda. s lado, v +1 hacia arriba"""
    f=espalda if atras else frente;q=np.linspace(0,vu*2*PI_,15);R_=r*np.linspace(.16,1,15);h=Z(1)-Z(0);L=[f(z+v*np.sin(a)*rr/h,x+s*np.cos(a)*rr,.03) for a,rr in zip(q,R_)];e=[z+v*np.sin(q[-1])*r/h,x+s*np.cos(q[-1])*r];L+=[f(e[0]-v*r*cola*t*(1+t)/h,e[1]-s*r*cola*.8*np.sin(t*2.2),.03) for t in(.35,.7,1.)];costura(J,L,g,col,alza=alza,alto=g*1.5,mat=mat,nom='bordado',n=n)
def flecos(L,l,r,cs,n,padre,nom='fl',abre=.0,g=7,k=6,c=2|64,s=0,ce=None):
    """fila de flecos de cuero a lo largo de una linea, con una cadena por grupo"""
    rg=np.random.default_rng(s);Q=spl(L,n);ng=max(2,n//7);kn=[];ce=Q.mean(0) if ce is None else np.asarray(ce,float)
    for i in range(ng): p=Q[int(i*(n-1)/(ng-1))];o=nor((p-ce)*[1,1,0]);cadena(f'{nom}{i}_',padre,np.array([p,p+o*abre*.4+[0,0,-l*.5],p+o*abre+[0,0,-l]]),r=.012,g=g,k=k,kf=.6,d=.87,c=c);kn.append(f'{nom}{i}_')
    G=[];W_=[]
    for i,p in enumerate(Q):
        o=nor((p-ce)*[1,1,0]);l_=l*rg.uniform(.82,1.08);v,f=tubo([p,p+o*abre*.4+[0,0,-l_*.5],p+o*abre+[0,0,-l_]],lambda t,q:np.sqrt(1/((np.cos(q)/(r*.34))**2+(np.sin(q)/(r*(1-.35*t)))**2)),up=tuple(o),m=4)[:2];G.append((v,f,cs[i%len(cs)]));W_+=reparte(kn[int(round(i*(ng-1)/(n-1)))],v)
    v,f,c_=une(G);mete('flecos',v,f,c_,'tela',None,wc=W_)
def alaP(n,s,b,ab=.46,al=.10,l=.86,cs=(('#4a2c22','#2a1a18'),('#a8683c','#5a3626'),('#e8b070','#a8683c'),('#fff0d0','#e8b070')),hu='#8a5432',nf=(11,10,10,9),anc=.034,k=14,g=.6,atras=.10,oro=None):
    """ala de plumas plegada con huesos: brazo que sube desde la espalda y cuatro filas de plumas. s lado, b raiz, ab apertura, al altura del codo, l largo"""
    b=np.asarray(b,float);A=np.array([b,b+[s*ab*.34,atras*.5,al*1.05],b+[s*ab*.74,atras*.8,al*.92],b+[s*ab,atras*.9,al*.10]]);kc=np.concatenate([A,[b+[s*ab*1.06,atras,-l*.34],b+[s*ab*1.02,atras*1.1,-l*.72]]]);cadena(n,'spine01',kc,r=.04,g=g,k=k,kf=.45,d=.87,c=0);Q=spl(A,40);L=[(*tubo(Q,lambda t,q:.034*(1-.45*t)*(.75+.5*np.sin(PI_*np.clip(t*.9+.1,0,1))),up=(0,1,0),m=9)[:2],hu)]
    for fl_,(m_,l0,l1,w_,dz,yo) in enumerate(((nf[0],l*.52,l*.98,anc*1.10,-.030,.022),(nf[1],l*.36,l*.64,anc*1.04,-.016,.008),(nf[2],l*.22,l*.36,anc*.94,-.004,-.008),(nf[3],l*.11,l*.17,anc*.80,.010,-.022))):
        for i in range(m_):
            t=(i+.4)/m_;p=Q[int(np.clip(t*39,0,39))]+[0,yo,dz];an=.10+.62*t**1.6+(.10 if fl_>1 else 0);d=nor([s*np.sin(an)*.72,.06,-np.cos(an)]);ll=(l0+(l1-l0)*t**.9)*(1+.03*np.sin(i*2.3));c1,c2=cs[fl_];L.append(pluma1(p,d,[s*.10,-1,.05],ll,w_*(1+.25*(fl_==0)*t),c1,pt=c2,tp=.70,col2=hx(c1)*.86,curva=.05,m=9 if fl_<2 else 7))
    if oro: 
        for t in(.30,.62): i=int(t*39);d=nor(Q[i+1]-Q[i-1]);L.append((*torno(Q[i],[(-.012,.033),(-.008,.040),(.008,.040),(.012,.033)],14,alinea([0,0,1],d)),oro))
    v,f,c=une(L);mete(n,v,f,c,'pelo',None,wc=reparte(n,v))
def piesA(c1,c2,una,g=.0155,l=(.150,.180,.150,.085),ang=(-.62,0,.62,PI_),tarso=None,anc=.034):
    """patas de ave: tarso con escudos y dedos largos con uña. tarso=t desde el que se ve (oculta la pierna de debajo)"""
    if tarso is not None: cP=coord(P,W);TAPA.append(('m',(np.maximum(cP['pL']*(cP['pLw']>.4),cP['pR']*(cP['pRw']>.4))>tarso+.10)))
    for s in 'LR':
        fn=rama(s,'p');an=bon('foot.'+s);z_=P[cuer][(wf[s][cuer]>.5)][:,2].min();L=[]
        if tarso is not None:
            Lt=np.array([fn(tarso),fn((tarso+1.8)/2),fn(1.8),an*.5+[an[0]*.5,an[1]*.5+.004,(z_+.035)*.5],[an[0],an[1]-.004,z_+.030]]);v,f,t,a=tubo(spl(Lt,34),lambda t,q:np.interp(t,[0,.2,.5,.85,1],[anc*1.3,anc,anc*.86,anc*.90,anc*1.1])*(1+.07*np.exp(-(((t*15)%1-.5)/.16)**2)),up=(0,-1,0),m=10);w=np.zeros((len(v),len(B)));e_=suave((v[:,2]-an[2]+.01)/.05);w[:,B.index('foot.'+s)]=1-e_;w[:,B.index('lowerleg01.'+s)]=e_;mete('tarso'+s,v,f,np.where((np.abs((t*15)%1-.5)<.14)[:,None],hx(c2),hx(c1)),'plas',w)
        b_=np.array([an[0],an[1]-.004,z_+.026]);L.append((*elip(b_+[0,0,.006],(anc*1.05,anc*1.15,anc*.8),8,12),c1))
        for a_,ll in zip(ang,l):
            d=np.array([np.sin(a_),-np.cos(a_),0]);T_=[b_+[0,0,.006],b_+d*ll*.45+[0,0,.004],b_+d*ll*.9+[0,0,-.014],b_+d*ll+[0,0,-.016]];v,f,t,a=tubo(spl(T_,14),lambda t,q:g*(1-.40*t)*(1+.09*np.exp(-(((t*5)%1-.5)/.2)**2)),up=(0,0,1),m=8);L.append((v,f,np.where((np.abs((t*5)%1-.5)<.16)[:,None],hx(c2),hx(c1))));L.append((*tubo([b_+d*ll*.96+[0,0,-.012],b_+d*(ll+g*1.4)+[0,0,-.010],b_+d*(ll+g*2.7)+[0,0,-.024]],lambda t,q:g*.66*(1.02-t),up=(0,0,1),m=6)[:2],una))
        fijo(L,{'foot.'+s:1},'dedosA','plas');TAPA.append(('pie',s))
    X['suela']=0
def libro(c,R,w,h,g,col,oro='#f0b83a',pag='#f4e8c8',cinta_=None):
    """libro cerrado: tapas, lomo con nervios, hojas y cantoneras. ejes de R: x ancho, y grosor, z alto"""
    c=np.asarray(c,float);u=lambda x,y,z:c+R@np.array([x,y,z],float);L=[(*caja(u(w*.05,0,0),(w*.92,g*.78,h*.93),R,.05),pag)]+[(*caja(u(0,s*g*.88,0),(w,g*.13,h),R,.15),col) for s in(1,-1)]+[(*caja(u(-w*.98,0,0),(w*.09,g*.98,h),R,.45),col)]+[(*caja(u(-w*1.0,0,z*h),(w*.10,g*1.08,h*.045),R,.4),oro) for z in(-.62,-.2,.2,.62)]+[(*caja(u(w*.86,s*g*.90,z*h*.88),(w*.13,g*.16,h*.12),R,.3),oro) for s in(1,-1) for z in(1,-1)]+[(*elip(u(0,s*g*1.0,0),np.array([w,w,w])*.24,6,10),oro) for s in(1,-1)][:0]
    if cinta_: L.append((*tubo([u(w*.2,0,-h*.9),u(w*.25,-g*.2,-h*1.25),u(w*.12,-g*.3,-h*1.5)],g*.12,m=5)[:2],cinta_))
    return L
def testaM(craneo=(.100,.112,.092),cz=.165,ho=(.090,.040,.034,.024,.022),hz=.112,ha=.012,mej=.030,arco=.014,ojo=(.056,-.086,.182,.026),col=None,c1='#888888',c2='#ffffff',cm=None,nar=(.016,.012,'#201820'),boca='#1a1018',col_boca='#7a2430',leng='#e8788a',dien='#fff8ea',colm=0,n=4600,dz=0,hocico2=1.,cuello_=.066,ext=None,quij=1.,arz=(.020,.036,.026)):
    """cabeza de mamifero esculpida (coordenadas E3: cabeza de .30 de alto). ho=(largo, ancho y alto en la base, ancho y alto en la punta). col(u)->color por vertice"""
    if X.get('dibujo',1): # proporciones de dibujo: craneo ancho y redondo, hocico corto y lleno, nariz grande
        k_=X.get('dibujo',1);k_={} if k_==1 else k_;craneo=tuple(np.array(craneo)*k_.get('cr',(1.12,1.0,1.12)));L_,w0_,h0_,w1_,h1_=ho;ho=(L_*k_.get('l',.62),w0_*1.12,h0_*1.05,w1_*k_.get('w',1.28),h1_*k_.get('h',1.18));arco*=.55;nar=(nar[0]*1.35,nar[1]*1.25,nar[2]);mej*=1.15
    H_=HC/.30;E3=lambda x,y,z:np.array([x,y,z+dz],float)*H_;E0=lambda *a:np.array(a,float)*H_;X['sup']=lambda a,u,f=True:np.stack(np.broadcast_arrays(craneo[0]*1.05/.30*np.sin(a)*1.,-craneo[1]*1.0/.30*np.cos(a),u),-1);L,w0,h0,w1,h1=ho;y0=-craneo[1]*.55;yf_=y0-L-.035;zp=hz-ha
    e=Esc(.0056);e.elip(E3(0,.018,cz),E0(*craneo),c1,k=.03).elip(E3(0,.030,.060),E0(cuello_,cuello_*1.05,.085),c1,k=.05)
    def hoc(e,k,dz_,sc,cc,kk=.026):
        pts=np.linspace(0,1,7)
        for t in pts: e.elip(E3(0,y0+(yf_-y0)*t,hz-ha*t+dz_),E0((w0+(w1-w0)*t)*sc,.020+.018*(1-t),(h0+(h1-h0)*t)*k),cc,k=kk)
    hoc(e,1.,0,1.,cm or c1)
    for s in(1,-1):
        e.elip(E3(s*(w1*.62),yf_+.016,zp-.004),E0(w1*.62*hocico2,.022,h1*.80*hocico2),cm or c1,k=.012)
        if mej: e.elip(E3(s*(craneo[0]*.66),-craneo[1]*.38,cz-.062),E0(mej,mej*1.3,mej*1.05),c1,k=.026)
        if arco: e.cap([E3(s*.018,ojo[1]-.026,ojo[2]+arz[0]),E3(s*ojo[0],ojo[1]-.012,ojo[2]+arz[1]),E3(s*(ojo[0]+.034),ojo[1]+.030,ojo[2]+arz[2])],[arco*.8*H_,arco*H_,arco*.6*H_],c1,k=.014)
    if ext: ext(e,E3,E0)
    for s in(1,-1): e.elip(E3(s*ojo[0],ojo[1]-.008,ojo[2]),E0(ojo[3]*1.02,ojo[3]*1.02,ojo[3]*1.02),c1,k=.009).resta()
    zb=lambda t:hz-ha*t-(h0+(h1-h0)*t)*.52;e.cap([E3(0,y0-.012,zb(0)-.010),E3(0,yf_-.010,zb(1)-.004)],[w0*1.02*H_,w1*1.10*H_],col_boca,k=.004,n=14,plano=((0,0,1),.26)).resta()
    V,T_=e.malla(n);N_=norm_(V,T_);C=e.colores(V,.008);u=V/H_-[0,0,dz];C=col(u,C) if col else C;en_cabeza(V,T_,C,'craneoM','pelo')
    j=Esc(.0052)
    for t in np.linspace(0,1,6): j.elip(E3(0,y0-.004+(yf_+.010-y0)*t,zb(t)-.012*quij),E0((w0+(w1-w0)*t)*.86,.018+.016*(1-t),.0165*quij+.006*(1-t)),c2,k=.016)
    j.elip(E3(0,yf_+.018,zb(1)-.014*quij),E0(w1*.72,.014,.014*quij),c2,k=.012);Vj,Tj=j.malla(1200);en_cabeza(Vj,Tj,j.colores(Vj,.01),'mandM','pelo','man')
    v,f=elip(E3(0,(y0+yf_)/2-.004,zb(.5)-.000),E0(w0*.60,(y0-yf_)*.50,.0062),7,12);en_cabeza(v,tri_(f),leng,'lenguaM','piel','man');gestos(man=E3(0,y0+.020,zb(0)-.002),par=E3(0,ojo[1],ojo[2]))
    nw,nh,nc=nar;k_=Esc(.0036);k_.elip(E3(0,yf_-.019,zp+h1*.66),E0(nw,nh*.85,nh),nc,k=.006).elip(E3(0,yf_-.006,zp+h1*.62-nh*.7),E0(nw*.52,nh*.6,nh*.7),nc,k=.008)
    for s in(1,-1): k_.elip(E3(s*nw*.52,yf_-.019-nh*.72,zp+h1*.64),E0(nw*.24,nh*.40,nh*.30),boca,k=.003).resta()
    Vn,Tn=k_.malla(520);en_cabeza(Vn,Tn,k_.colores(Vn,.002),'narizM','brillo');cab([(*elip(E3(nw*.30,yf_-.019-nh*.70,zp+h1*.66+nh*.62),E0(nw*.24,nh*.16,nh*.16),5,7),'#ffffff')],'brilloN','luz')
    tr_=cKDTree(V);pj=lambda p,o=.002:(lambda i:V[i]+N_[i]*o)(tr_.query(p)[1]);SO=X.get('sonrisa',1.);LB=[(*tubo([E3(0,yf_-.020,zp+h1*.66-nh*1.2),pj(E3(0,yf_-.024,zb(1)+.004))],.0030*H_,m=5)[:2],boca)]
    z1_=zb(1)
    for s in(1,-1): LB.append((*tubo(spl([pj(E3(0,yf_-.020,z1_+.004)),pj(E3(s*w1*.50,yf_-.012,z1_-.007),.0015),pj(E3(s*w1*.98,yf_+.010,z1_-.002+.006*SO),.0015),pj(E3(s*(w1*1.05+.012),yf_+.030,z1_+.003+.016*SO),.0015),pj(E3(s*(w1*1.05+.022),yf_+.044,z1_+.008+.028*SO),.0015)],18),lambda t,q:.0040*H_*(1.05-.45*t),m=5)[:2],boca))
    if colm:
        for s in(1,-1): LB.append((*tubo([E3(s*w1*.78,yf_+.002,zb(1)+.006),E3(s*w1*.82,yf_+.004,zb(1)-colm*.5),E3(s*w1*.74,yf_+.008,zb(1)-colm)],lambda t,q:.0062*H_*(1.03-t),m=7)[:2],dien))
    cab(LB,'bocaM','plas');return E3,E0,V,T_,N_,C,pj,dict(yf=yf_,zp=zp,zb=zb,y0=y0,H=H_)
def orejaT(nom,b,d,fr,l,w,col,dentro,pf=None,hueco=.45,borde=None,pt=None,curva=0.,cad=None,n=11,m=9,g=.006,rb=.0040,tp=.72):
    """oreja de animal: concha con hueco. b raiz, d hacia la punta, fr hacia donde abre; pf(t) perfil de anchura; cad=dict(g,k) la hace flexible"""
    b=np.asarray(b,float);d=nor(np.asarray(d,float));fr=np.asarray(fr,float);fr=nor(fr-d*(fr@d));x=np.cross(d,fr);pf=pf or (lambda t:np.sin(PI_*np.clip(t*.62+.36,0,1))**.8);T_=np.linspace(0,1,n);U_=np.linspace(-1,1,m);P1=[];P2=[]
    for t in T_:
        r=w*pf(t);ce=b+d*l*t+fr*curva*l*t*t
        for u in U_: q=ce+x*r*u+fr*r*hueco*(u*u-1);P1.append(q);P2.append(q-fr*g*(1-.5*u*u)*(1.05-t)-fr*.001)
    P1=np.array(P1);P2=np.array(P2);F_=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(n-1) for j in range(m-1)];n0=normales(P1,F_);F1=F_ if (n0@fr).mean()>0 else [q[::-1] for q in F_];tt=np.repeat(T_,m);uu=np.tile(U_,n);c1=np.where((np.abs(uu)>.80)[:,None],hx(borde or col),hx(dentro));c1[tt>.90]=hx(borde or col);c2=np.tile(hx(col),(len(P2),1))
    if pt: c2[tt>tp]=hx(pt);c1[(tt>tp)&(np.abs(uu)>.6)]=hx(pt)
    ed=np.concatenate([P1.reshape(n,m,3)[:,0],P1.reshape(n,m,3)[-1,1:-1],P1.reshape(n,m,3)[::-1,-1]]);v,f,t,a=tubo(ed,rb,up=tuple(fr),m=6);te=1-np.abs(t*2-1);ce=np.tile(hx(borde or col),(len(v),1));
    if pt: ce[te>tp]=hx(pt)
    v,f,c=une([(P1,F1,c1),(P2,[q[::-1] for q in F1],c2),(v,f,ce)])
    if cad is None: cab([(v,f,c)],nom,'pelo')
    else: K=np.array([b+d*l*t+fr*curva*l*t*t for t in(0,.35,.7,1)]);cadena(nom+'_','head',K+O,**{'r':.02,'g':.5,'k':16,'kf':.8,'d':.84,'c':0,**(cad if isinstance(cad,dict) else {})});mete(nom,v+O,f,c,'pelo',None,wc=reparte(nom+'_',v+O))
def huellaP(c1,c2,una,anc=1.,largo=1.,alto=1.,garra=.010,ded=((-.62,.95),(-.21,1.05),(.21,1.05),(.62,.95))): 
    """zarpas de mamifero"""
    piesE(c1,c2,una,ancho=anc,largo=largo*.86,alto=alto*1.12,dedos=ded,garra=garra,mat='pelo');X['suela']=0
def pezunas(c,pelo,p2,hu='lowerleg01.',anc=.046,oro=None,mech=True):
    """pata de pezuña hendida con cernejas de pelo"""
    rg=np.random.default_rng(2)
    for s in 'LR':
        q=P[cuer][(wf[s][cuer]>.5)];an=bon('foot.'+s);z_=q[:,2].min();xc=q[:,0].mean();y0=an[1]-.018;L=[]
        for sx in(1,-1):
            e=Esc(.0055);x=xc+sx*anc*.52
            e.cap([[x,y0-.020,z_+.088],[x,y0-.034,z_+.050],[x+sx*.004,y0-.056,z_+.022]],[anc*.62,anc*.72,anc*.80],c,k=.02);e.elip([x+sx*.002,y0-.082,z_+.020],[anc*.52,.040,.026],c,k=.02);e.elip([x,y0+.012,z_+.026],[anc*.55,.034,.030],c,k=.02);e.caja([xc,y0,z_-.058],[.4,.4,.060],oscuro(c,.3) if not isinstance(c,str) else c,k=.003).resta();e.caja([xc-sx*.40,y0,z_+.05],[.4-.0035,.4,.4],c,k=.004).resta();v,t=e.malla(620);cc=np.tile(hx(c),(len(v),1));cc[np.abs(((v[:,2]-z_)/.022)%1-.5)<.14]=oscuro(c,-.25) if 0 else np.clip(hx(c)*1.35+.03,0,1);L.append((v,[tuple(i) for i in t],cc))
        L.append((*tubo([an+[0,.004,.085],an+[0,-.004,.045],[xc,y0-.014,z_+.080]],[.044,.044,.044][0],m=12)[:2],pelo));fijo(L,{'foot.'+s:1},'pezuna','brillo');M=[]
        if mech:
            for r_ in range(3):
                for i in range(15): a=(i+.5*(r_%2))/15*2*PI_;o=np.array([np.sin(a),-np.cos(a),0]);b=np.array([an[0]*.5+xc*.5,an[1]*.5+y0*.5-.004,z_+.150-.024*r_])+o*np.array([.050+.006*r_,.054+.006*r_,0]);M.append(pluma1(b,o*.42+[.1*np.sin(i*2.),0,-1],o,.072*rg.uniform(.85,1.2),.0165,[pelo,p2][(i+r_)%2],pt=p2 if (i+r_)%2==0 else pelo,curva=-.12,m=6))
            v,f,c_=cierra2(M);fijo([(v,f,c_)],{'foot.'+s:.5,'lowerleg01.'+s:.5},'cerneja','pelo')
        if oro: fijo([(*tubo([[xc*.5+an[0]*.5+np.sin(a)*.062,an[1]*.5+y0*.5-np.cos(a)*.066,z_+.168] for a in np.linspace(0,2*PI_,29)],.0095,up=(0,0,1),m=7,cap=False)[:2],oro)],{'lowerleg01.'+s:.8,'foot.'+s:.2},'aroPz','metal')
        TAPA.append(('pie',s))
    X['suela']=0
def pelajeC(zona_,cols,tam=.034,n=500,s=0,nom='pelajeC',alza=.26,forma=(.7,2.1),sub=1):
    """pelo corto por mechones sobre el cuerpo. zona_(V,c,bt,pt)->densidad; cols 3 tonos"""
    Vc,Tc,Nc,wc_=cuerpo_t(sub);c=coord(Vc,wc_);bt=np.where(c['bLw']>c['bRw'],c['bL'],c['bR'])*1.-9*(np.maximum(c['bLw'],c['bRw'])<=.4);pt=np.where(c['pLw']>c['pRw'],c['pL'],c['pR'])*1.-9*(np.maximum(c['pLw'],c['pRw'])<=.5);d=np.zeros_like(Vc)
    for q in 'LR':
        for k in 'bp': r=rama(q,k);w_=(c[k+q+'w']>.4);d[w_]=nor(r(2)-r(0))
    d[np.abs(d).sum(1)<.1]=[0,0,-1.];pelusa(Vc,Nc,wc_,lambda q:np.asarray(zona_(Vc,c,bt,pt)).astype(float),lambda q:np.full(len(q),tam) if not callable(tam) else tam(q),lambda q:np.where((ruido3(q,22,s)>.18)[:,None],hx(cols[1]),np.where((ruido3(q,24,s+4)>.16)[:,None],hx(cols[2]),hx(cols[0]))),lambda q:d,n=n,nom=nom,alza=alza,forma=forma,s=s)
def colaT(pts,r,col,n='cola',nm=90,l=.085,w=.022,g=1.2,k=9,seg=5,pr=None,sel=None,s=0,d=.9):
    """cola tupida: nucleo mas mechones apuntados a lo largo. col(t)->color"""
    pr=pr or (lambda t:np.sin(PI_*np.clip(t*.84+.13,0,1))**.85);cola(pts,r,'#ffffff',n=n,g=g,k=k,seg=seg,m=10,d=d,pr=lambda t:pr(t)*.90+.02,pat=lambda t,a,v:np.array([hx(col(x)) for x in t]));b=espalda(.06,0,-.01);L=spl(b+np.array(pts,float),60);T_=np.gradient(L,axis=0);rg=np.random.default_rng(s);M=[]
    for i in range(nm):
        t=.05+.93*(i+.5)/nm;j=int(t*59);tg=nor(T_[j]);x=nor(np.cross(tg,[.3,1,.2]));y=np.cross(tg,x);a=i*2.39996;o=x*np.cos(a)+y*np.sin(a);rr=r*(pr(t)*.90+.02);ll=l*(.55+.75*pr(t))*rg.uniform(.8,1.2);M.append(pluma1(L[j]+o*rr*.80-tg*ll*.25,tg+o*.42,o,ll,w*(.6+.6*pr(t)),col(min(1,t+rg.uniform(-.03,.05))),curva=.16,m=6))
    v,f,c=cierra2(M);mete(n+'M',v,f,c,'pelo',None,wc=reparte(n,v))
def alaM(n,b,R,pol,cs,oc,veta,borde,padre='spine01',k=15,g=.4,s=1,m=72,ond=.012,g_=.0035,festón=10):
    """ala de polilla: contorno suave relleno por coronas, ocelos en relieve y pelusa en la raiz. pol (x,z) para s=1; cs=(raiz,medio,banda,filo); oc=[(x,z,[(r,color)..])]"""
    p=np.array(pol,float);p=np.concatenate([p,p[:1]]);t=np.linspace(0,1,len(p));Q=CubicSpline(t,p,bc_type='periodic')(np.linspace(0,1,m,endpoint=False));tt=np.linspace(0,1,m,endpoint=False);c0=np.array([0.,0.]);lm=np.hypot(*Q.T);w=np.clip((lm-.25*lm.max())/(.5*lm.max()),0,1);Q=Q*(1+ond*np.sin(tt*2*PI_*festón)[:,None]*w[:,None]*4);tr=lambda q,y=0.:np.stack([np.asarray(q)[:,0]*s,np.full(len(q),y),np.asarray(q)[:,1]],1)@R.T+b;rk=np.linspace(0,1,13)
    G=np.concatenate([Q*r for r in rk]);far=np.repeat(rk,m);nn=R[:,1];L_=lm.max();e=Q[np.argmax(lm)]
    cadena(n,padre,np.concatenate([[b],tr([e*.5]),tr([e])]),r=.02,g=g,k=k,kf=.45,d=.86,c=0);yb=.018*np.sin(far*PI_)*1.
    V=tr(G)+nn*yb[:,None];ang=np.tile(tt,13);C=np.tile(hx(cs[1]),(len(G),1));C[far<.34+.04*np.sin(ang*2*PI_*9)]=hx(cs[0]);C[(far>.70+.025*np.sin(ang*2*PI_*festón*1.0))]=hx(cs[2]);C[far>.90]=hx(cs[3]);C[(np.abs((ang*12)%1-.5)<.07)&(far>.12)&(far<.90)]=hx(veta)
    F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(1,12) for j in range(m)]+[(0,m+(j+1)%m,m+j)[::-1] for j in range(m)];n0=normales(V,F);F=F if (n0@nn).mean()>0 else [f[::-1] for f in F];M=len(V);L=[(np.concatenate([V+nn*g_*.5,V-nn*g_*.5]),F+[tuple(i+M for i in f[::-1]) for f in F],np.concatenate([C,C])),(*tubo(np.concatenate([V[-m:],V[-m:-m+1]]),.0058,up=tuple(nn),m=6,cap=False)[:2],borde)]
    for x,z,an in oc:
        for i,(r,col) in enumerate(an):
            a=np.linspace(0,2*PI_,25)[:-1];q=np.stack([x+np.sin(a)*r,z+np.cos(a)*r*1.08],1);yy=.018*np.sin(PI_*np.clip(np.hypot(x,z)/L_,0,1))
            for sg in(1,-1): vv=np.concatenate([tr(q),tr([[x,z]])])+nn*(yy+sg*(.006+.0022*i));ff=[(j,(j+1)%24,24) for j in range(24)];n1=normales(vv,ff);L.append((vv,ff if (n1[24]@nn)*sg>0 else [f[::-1] for f in ff],col))
    v,f,c=une(L);mete(n,v,f,c,'tela',None,wc=reparte(n,v))
def huesoB(k,ts,r=.013,c='#f8f0e4',c2='#d8c8bc',lados='LR',par_=False):
    """huesos de verdad: caña con cabezas dobles. ts=[(t0,t1)..]"""
    for s in lados:
        fn=rama(s,k);q_=1 if s=='L' else -1
        for a,b in ts:
            h=(('upperarm01.','lowerarm01.') if k=='b' else ('upperleg01.','lowerleg01.'))[int((a+b)/2>1)]+s;p0,p1=fn(a),fn(b);d=nor(p1-p0);x=nor(np.cross(d,[0,1,0]));L=[]
            for of in((-.62,.62) if par_ and (a+b)/2>1 else (0,)):
                o=x*of*r*1.5;rr=r*(.72 if par_ and (a+b)/2>1 else 1);L.append((*tubo(spl([p0+o*.6,p0*.8+p1*.2+o,(p0+p1)/2+o*1.15,p0*.2+p1*.8+o,p1+o*.6],14),lambda t,_,rr=rr:rr*(1+.95*np.abs(2*t-1)**5),m=9)[:2],c))
            for p in(p0,p1): L+=[(*elip(p+x*dx*r*.95,(r*1.42,r*1.35,r*1.35),8,11),c) for dx in(-1,1)]+[(*tubo([p+(p1-p0)*(.10 if p is p0 else -.10)*0+d*(r*1.6 if p is p0 else -r*1.6)-x*r*1.1,p+d*(r*1.6 if p is p0 else -r*1.6)+x*r*1.1],r*.20,m=4)[:2],c2)]
            fijo(L,{h:1},'hueso','piel')
def pinzaC(s,esc_=1.,cs=('#e8542e','#b02c22','#ff9058','#701a1c','#fbe2bc'),aro_=None,nom='pinza'):
    """mano de tenaza que abre y cierra con los dedos. cs=(base,sombra,luz,punta,diente)"""
    RO,R2,R3,R4,CR=cs;fn=rama(s,'b');d=nor(fn(1.9)-fn(1.1));w=bon('wrist.'+s);k3=bon('finger3-1.'+s);kk=bon('finger5-1.'+s)-bon('finger2-1.'+s);kk=nor(kk-(kk@d)*d);n=np.cross(d,kk);n=n if n@(bon('finger3-3.'+s)-k3)<0 else -n
    if np.linalg.det(np.column_stack([n,kk,d]))<0: kk=-kk
    c0=w+d*.030;R=np.column_stack([n,kk,d]);T0=lambda x,y,z:c0+R@np.array([x,y,z],float)*esc_;r_=lambda *q:[x*esc_ for x in q]
    e=Esc(.0078);e.elip(T0(0,0,-.040),r_(.054,.050,.060),RO,k=.02,R=R).elip(T0(.010,0,.060),r_(.100,.070,.108),RO,k=.04,R=R).cap([T0(.048,0,.115),T0(.080,0,.190),T0(.064,0,.265),T0(.014,0,.315)],r_(.064,.052,.034,.007),RO,k=.03,n=14,plano=(tuple(kk),.86))
    for i in range(4): e.elip(T0(.040-.004*i,0,.165+.034*i),r_(.013-.0012*i,.016,.012),CR,k=.006,R=R)
    V,T_=e.malla(2000);N=norm_(V,T_);C=e.colores(V,.006);q=ruido3(V,18,4);sel=np.abs(C-hx(RO)).sum(1)<.05;C[sel&(q>.24)]=hx(R3);C[sel&(q<-.28)]=hx(R2);u=(V-c0)@R/esc_;C[u[:,2]>.286]=hx(R4)
    for gx,gz,g in((.05,.03,.012),(.07,.09,.009),(.03,.10,.008),(.02,.02,.007),(-.03,.05,.009)): C[(np.hypot(u[:,0]-gx,u[:,2]-gz)<g)&sel]=hx(CR)
    fijo([(V,[tuple(t) for t in T_],C)],{'wrist.'+s:1},nom+'A','brillo')
    e=Esc(.0072);e.cap([T0(-.048,0,.090),T0(-.090,0,.155),T0(-.090,0,.228),T0(-.030,0,.300)],r_(.042,.037,.026,.0055),R3,k=.02,n=14,plano=(tuple(kk),.86))
    for i in range(3): e.elip(T0(-.052+.004*i,0,.170+.036*i),r_(.011-.001*i,.014,.011),CR,k=.006,R=R)
    if aro_: e.elip(T0(-.046,0,.088),r_(.033,.060,.033),aro_,k=.006,R=R)
    V,T_=e.malla(1000);C=e.colores(V,.005);C[((V-c0)@R)[:,2]>.276*esc_]=hx(R4);fijo([(V,[tuple(t) for t in T_],C)],{'finger3-1.'+s:1},nom+'B','brillo');cP=coord(P,W);TAPA.append(('m',(cP['b'+s+'w']>.4)&(cP['b'+s]>1.88)))
def ojazo(c,r,mira=(0,-1,0),lad=1,iris='#3a2418',iris2='#6a4428',pup='#120c14',blanco='#fffdf6',tam=.66,parp=None,parp2=None,sube=.62,baja=.26,ceja=0,raja=0,pest=None,contorno='#1a1222',br=1.):
    """ojo grande de dibujo: pupila amplia, dos brillos y parpado que da la actitud. c y r en metros (espacio de la cabeza)"""
    c=np.asarray(c,float);ojo3(c,r,mira,blanco,iris,iris2,pup,raja=raja,tam=tam,parp=parp,parp2=parp2,ceja=ceja,lad=lad,sube=sube,baja=baja,viv=0)
    d=nor(np.asarray(mira,float));x=nor(np.cross([0,0,1],d));u=np.cross(d,x);t=tam*r;q=lambda a,b,g:c+nor(d*np.sqrt(max(.05,1-(a*a+b*b)))+x*a+u*b)*r*g
    L=[(*elip([0,0,0],(r*.20*br,r*.20*br,r*.08),7,10,alinea([0,0,1],nor(q(.30*tam*-lad*np.sign(x[0]),.40*tam,1.)-c))),'#ffffff'),(*elip([0,0,0],(r*.10*br,r*.10*br,r*.05),6,8,alinea([0,0,1],nor(q(-.34*tam*-lad*np.sign(x[0]),-.36*tam,1.)-c))),'#ffffff')]
    cab([(L[0][0]+q(.30*tam*-lad*np.sign(x[0]),.40*tam,.985),L[0][1],L[0][2]),(L[1][0]+q(-.34*tam*-lad*np.sign(x[0]),-.36*tam,.985),L[1][1],L[1][2])],'brilloO','luz')
    if pest:
        for i,a in enumerate(np.radians([20,48,76])):
            b=c+(x*lad*np.sign(x[0])*np.cos(a)+u*np.sin(a))*r*1.02+d*r*.30;e=nor(x*lad*np.sign(x[0])*np.cos(a)+u*np.sin(a)+d*.25);cab([(*tubo([b,b+e*r*.26,b+(e+u*.35)*r*.46],lambda t,qq:r*.075*(1.03-t),m=6)[:2],pest)],'pestO','pelo')
def sonrisa(P,g=.0042,col='#2a1420',comis=0.):
    """linea de boca por los puntos P (espacio de la cabeza), con las comisuras marcadas"""
    L=spl(np.asarray(P,float),22);G_=[(*tubo(L,lambda t,q:g*(.55+.45*np.sin(PI_*np.clip(t,0,1))**.5),m=6)[:2],col)]
    if comis: G_+=[(*elip(L[i],(g*comis,g*comis,g*comis),5,8),col) for i in(0,-1)]
    cab(G_,'bocaS','plas')
def carita(c1,cm,cr=(.128,.116,.112),cz=.162,nuca=(.084,.082,.080),moz=(-.106,.100,.062,.050,.044),par=.032,moj=.052,mojz=-.056,col=None,colm=None,nar=(.019,.014,'#2a1a20'),nz=.030,ojo=(.054,-.088,.186,.042),ok=None,boca='#3a1a20',ancho=.78,sonr=.020,rub=None,n=5600,ext=None,mat='pelo',matm='pelo',c2=None,lengua='#f08a90',abre=0):
    """cabeza de dibujo: craneo redondo, hocico blandito, ojazos vivos, naricilla y sonrisa. moz=(y,z,ancho,largo,alto) · ojo=(x,y,z,radio)"""
    H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(cr[0]*1.05/.30);my,mz,mw,ml,mh=moz
    e=Esc(.0056);e.elip(E3(0,.012,cz),E3(*cr),c1,k=.03).elip(E3(0,.026,.060),E3(*nuca),c1,k=.05)
    for s in(1,-1): e.elip(E3(s*cr[0]*.62,-cr[1]*.42,cz+mojz),E3(moj,moj*1.05,moj*.95),c1,k=.03)
    if ext: ext(e,E3)
    V,T_=e.malla(n);N=norm_(V,T_);C=e.colores(V,.006);u=V/H_;C=col(u,C) if col else C;en_cabeza(V,T_,C,'craneoC',mat);t1=cKDTree(V);pj=lambda p,o=.002:(lambda i:V[i]+N[i]*o)(t1.query(p)[1]);gestos(man=E3(0,my*.5,mz-mh*.6),par=E3(0,ojo[1],ojo[2]))
    e=Esc(.0048);e.elip(E3(0,my,mz),E3(mw*.86,ml,mh),cm,k=.02)
    for s in(1,-1): e.elip(E3(s*par,my-ml*.16,mz-mh*.12),E3(mw*.62,ml*.94,mh*.86),cm,k=.014)
    Vm,Tm=e.malla(2600);Nm=norm_(Vm,Tm);Cm=e.colores(Vm,.006);Cm=colm(Vm/H_,Cm) if colm else Cm;en_cabeza(Vm,Tm,Cm,'mozoC',matm);t2=cKDTree(Vm);pm=lambda p,o=.0016:(lambda i:Vm[i]+Nm[i]*o)(t2.query(p)[1])
    j=Esc(.0052);j.elip(E3(0,my*.92,mz-mh*.96),E3(mw*.66,ml*.72,.017),c2 or cm,k=.01);Vj,Tj=j.malla(700);en_cabeza(Vj,Tj,j.colores(Vj,.01),'mandC',matm,'man')
    zc=mz-mh*.42;w=mw*ancho;P=[pm(E3(x,my-ml*1.4,zc-.010*np.cos(x/w*PI_*1.0)+sonr*(abs(x)/w)**2.2)) for x in np.linspace(-w,w,13)];sonrisa(P,.0044*H_,boca,1.25)
    nw,nh,nc=nar
    if nw:
        k_=Esc(.0036);p=pm(E3(0,my-ml*1.3,mz+nz))/H_;k_.elip(E3(0,p[1]-nh*.15,p[2]),E3(nw,nh*.75,nh),nc,k=.006).elip(E3(0,p[1],p[2]-nh*.6),E3(nw*.5,nh*.6,nh*.6),nc,k=.008);Vn,Tn=k_.malla(520);en_cabeza(Vn,Tn,k_.colores(Vn,.002),'narizC','brillo');cab([(*elip(E3(nw*.30,p[1]-nh*.80,p[2]+nh*.45),E3(nw*.26,nh*.16,nh*.18),5,7),'#ffffff')],'brilloN','luz');cab([(*tubo([pm(E3(0,my-ml*1.3,p[2]/1.-nh)),pm(E3(0,my-ml*1.3,zc-.008))],.0030*H_,m=5)[:2],boca)],'surcoC','plas')
    o=dict(iris='#3a2014',iris2='#7a4a24',tam=.74,sube=.64,baja=.24,ceja=0,parp=c1,parp2=oscuro(c1,.15));o.update(ok or {});mira=o.pop('mira',.10)
    for s in(1,-1):
        ojazo(E3(s*ojo[0],ojo[1],ojo[2]),ojo[3]*H_,(s*mira,-1,-.02),lad=s,**o)
        if rub: cab([(*elip(pj(E3(s*(ojo[0]+.036),ojo[1]-.02,ojo[2]-.062),-.001),E3(.018,.008,.011),7,12,giro(0,0,s*30)),rub)],'colorC','plas')
    X['carisma']={**X.get('carisma',{}),'ojo':1.};return E3,V,N,pj,pm,H_
