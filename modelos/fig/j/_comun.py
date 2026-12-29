norB=lambda v:(lambda a:a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12))(np.asarray(v,float))
sin,cos=np.sin,np.cos;A3=lambda *a:np.array(a,float);PI2=2*PI_
def mosaico(f,nu,nv,col,cierra=True,dos=False,frente=(0,0,1)):
    """malla de cuadros sueltos con un color por cuadro: dibujo nitido. f(u,v); col(i,j)->hex o None"""
    V=[];C=[];F=[]
    for i in range(nv):
        for j in range(nu):
            c=col(i,j)
            if c is None: continue
            b=len(V);V+=[f(j/nu,i/nv),f((j+1)/nu,i/nv),f((j+1)/nu,(i+1)/nv),f(j/nu,(i+1)/nv)];C+=[hx(c)]*4;F.append((b,b+1,b+2,b+3))
    V=np.array(V,float);C=np.array(C);n=np.array([np.cross(V[q[1]]-V[q[0]],V[q[3]]-V[q[0]]) for q in F]);o=np.asarray(frente(V[::4]) if callable(frente) else np.tile(A3(*frente),(len(F),1)));F=[q if a@b>0 else q[::-1] for q,a,b in zip(F,n,o)]
    if dos: b=len(V);V=np.concatenate([V,V]);C=np.concatenate([C,C]);F=F+[tuple(x+b for x in q[::-1]) for q in F]
    return V,F,C
def esp(cols,brazos,giro_,nu,nv,mez=.5):
    """colores en espiral: brazos claros que se enroscan sobre la rampa radial"""
    def c(i,j):
        t=(i+.5)/nv;q=((j+.5)/nu*brazos+giro_*t)%1.;k=t*(len(cols)-1)+(-mez if q<.34 else mez if q>.74 else 0);return cols[int(np.clip(round(k),0,len(cols)-1))]
    return c
est4=lambda k,b=.30,n=4:[(sin(a*PI_/n)*k*(1 if a%2==0 else b),cos(a*PI_/n)*k*(1 if a%2==0 else b)) for a in range(2*n)]
def fuego(P,r,m=9,n=16,cs=('#fffbe6','#ffe36a','#ffab32','#ee3a78','#8a2cc0'),pl=.55,cor=(.14,.34,.58,.80)):
    """llamarada: cinta gruesa afilada con franjas nitidas de calor a lo largo"""
    p=spl(np.asarray(P,float),60);T=[]
    e=[0,*cor,1.];[T.extend(np.linspace(e[k]+(.004 if k else 0),e[k+1]-(.004 if k<len(e)-2 else 0),4)) for k in range(len(e)-1)];T=np.array(T);Q=np.stack([np.interp(T,np.linspace(0,1,60),p[:,k]) for k in range(3)],1);tg=norB(np.gradient(Q,axis=0));V=[]
    up=np.asarray([0,0,1.]);
    for q,d,t in zip(Q,tg,T):
        u=up-d*(up@d);u=nor(u) if np.linalg.norm(u)>.1 else nor(np.cross(d,[1,0,0]));x=np.cross(d,u);k=r*(1-t)**.72*(1+.30*sin(t*PI_*1.2))+.002
        V+=[q+x*cos(a)*k+u*sin(a)*k*pl for a in np.linspace(0,PI2,m,endpoint=False)]
    F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(len(T)-1) for j in range(m)]+[tuple(range(m))];return np.array(V),F,np.repeat(np.array([hx(cs[k]) for k in range(len(cs)) for _ in range(4)]),m,0)
