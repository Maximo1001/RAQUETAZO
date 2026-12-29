"""Segunda generacion: prendas de una pieza sacadas del cuerpo, tela simulada en Blender, esculpido por volumenes, escamas y pelo por mechones.
Se carga dentro del espacio de nombres de taller.py (despues de cuerpo/cabeza)."""
import numpy as np, scipy.sparse as sp
from scipy.spatial import cKDTree
# ---------- utilidades de malla ----------
def tri_(F): return np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)],int)
def norm_(V,T):
    n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);N=np.zeros_like(V);[np.add.at(N,T[:,k],n) for k in range(3)];return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def lap_(n,T):
    i=np.concatenate([T[:,0],T[:,1],T[:,2],T[:,1],T[:,2],T[:,0]]);j=np.concatenate([T[:,1],T[:,2],T[:,0],T[:,0],T[:,1],T[:,2]]);A=sp.coo_matrix((np.ones(len(i)),(i,j)),(n,n)).tocsr();A.data[:]=1;return sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
def subdiv_(V,T,A,it=1):
    """subdivide en 4 con suavizado de aristas; A: atributos por vertice"""
    for _ in range(it):
        E=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1);u,inv=np.unique(E,axis=0,return_inverse=True);inv=inv.ravel();n=len(V);m=len(T);a,b,c=inv[:m]+n,inv[m:2*m]+n,inv[2*m:]+n
        V=np.concatenate([V,(V[u[:,0]]+V[u[:,1]])/2]);A=[np.concatenate([x,(x[u[:,0]]+x[u[:,1]])/2]) for x in A];T=np.concatenate([np.stack([T[:,0],a,c],1),np.stack([a,T[:,1],b],1),np.stack([c,b,T[:,2]],1),np.stack([a,b,c],1)])
    return V,T,A
def corta_(V,T,A,f):
    """parte la malla por f=0. Devuelve (V,T,A) y para cada triangulo si queda en f>0"""
    f=np.where(np.abs(f)<1e-7,1e-7,f);V=list(V);A=[list(x) for x in A];ff=list(f);C={};out=[];lado=[]
    def mid(i,j):
        k=(min(i,j),max(i,j))
        if k not in C: t=ff[i]/(ff[i]-ff[j]);C[k]=len(V);V.append(V[i]+(V[j]-V[i])*t);[x.append(x[i]+(x[j]-x[i])*t) for x in A];ff.append(0.)
        return C[k]
    S=f[T]>0;q=S.sum(1)
    for t,s,n in zip(T,S,q):
        if n in(0,3): out.append(tuple(t));lado.append(n==3);continue
        k=int(np.flatnonzero(s if n==1 else ~s)[0]);a,b,c=t[k],t[(k+1)%3],t[(k+2)%3];ab,ac=mid(a,b),mid(a,c);out+=[(a,ab,ac),(ab,b,c),(ab,c,ac)];lado+=[n==1,n!=1,n!=1]
    return np.array(V),np.array(out,int),[np.array(x) for x in A],np.array(lado)
def limpia_(V,T,A):
    u=np.unique(T);d=np.full(len(V),-1);d[u]=np.arange(len(u));return V[u],d[T],[x[u] for x in A]
def lazos_(T,n):
    """bordes abiertos ordenados"""
    E={}
    for t in T:
        for i,j in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])): E[(i,j)]=1
    nx={}
    for (i,j) in E:
        if (j,i) not in E: nx.setdefault(i,[]).append(j)
    L=[]
    while nx:
        a=next(iter(nx));l=[a]
        while True:
            q=nx.get(l[-1])
            if not q: nx.pop(l[-1],None);break
            b=q.pop();
            if not q: nx.pop(l[-1])
            if b==l[0]: break
            l.append(b)
            if len(l)>n+5: break
        if len(l)>5: L.append(np.array(l))
    return sorted(L,key=len,reverse=True)
def ruido3(Q,e=1.,s=0):
    """ruido suave barato"""
    q=np.asarray(Q)*e+s*1.7;return (np.sin(q[:,0]*1.0+1.3*np.sin(q[:,1]*.9+s))+np.sin(q[:,1]*1.1+1.2*np.sin(q[:,2]*.8+2*s))+np.sin(q[:,2]*.95+1.4*np.sin(q[:,0]*1.05+3*s)))/3
# ---------- prendas ----------
class Malla: pass
def cuerpo_t(sub=0,mar=None):
    """cuerpo triangulado con normales y pesos (cache)"""
    k=('ct',ID,sub)
    if X.get('_ct',(0,))[0]!=k:
        T=tri_(FB);u=np.unique(T);d=np.full(len(P),-1);d[u]=np.arange(len(u));T=d[T];V=P[u];w=W[u];N=norm_(V,T)
        V,T,(N,w)=subdiv_(V,T,[N,w],sub);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;X['_ct']=(k,V,T,N,w)
    return X['_ct'][1:]
def coord(Q,w):
    """coordenadas de prenda de cada vertice: brazo/pierna y su t (0 raiz, 1 codo, 2 muneca), mas pertenencia"""
    o={}
    sm=lambda f:w[:,[i for i,b in enumerate(B) if f(b)]].sum(1)
    for s in 'LR':
        for k,rr in(('b','shoulder01.'),('p','upperleg01.')):
            r=rama(s,k);J=np.array([r(0),r(1),r(2)]);t=np.zeros(len(Q));d=np.full(len(Q),9.)
            for i in(0,1):
                e=J[i+1]-J[i];u=((Q-J[i])@e)/(e@e);uc=np.clip(u,-.6 if i==0 else 0,1 if i==0 else 1.6);dd=np.linalg.norm(Q-J[i]-uc[:,None]*e,axis=1);m=dd<d;t=np.where(m,uc+i,t);d=np.minimum(d,dd)
            o[k+s]=t;o[k+s+'w']=sm(lambda b:baja(b,rr+s) and (k!='b' or not b.startswith('shoulder01')))
    o['cab']=sm(lambda b:baja(b,'head'));o['z']=(Q[:,2]-z_cad)/(bon('upperarm01.L')[2]-z_cad);o['a']=np.degrees(np.arctan2(Q[:,0],-(Q[:,1]-cw0)));return o
def prenda(nom,campo,off,col,suav=10,minimo=.003,sub=1,pliegues=None,gl=None,mat='tela',borde=.010,forro=None,sim=None,dec=0,tapa=True,zonas=(),margen=.05,piel_=False,infla=0,oculta=()):
    """prenda de una pieza: campo(Q,c)>0 es donde hay tela. off numero o f(Q,c). zonas=[(campo,color)] con corte limpio"""
    V,T,N,w=cuerpo_t(sub);c=coord(V,w);f=campo(V,c);ok=(f[T].max(1)>-margen);V,T,(N,w,f)=limpia_(V,T[ok],[N,w,f]);c=coord(V,w);B0=V.copy();o=np.broadcast_to(np.asarray(off(V,c),float),(len(V),)).copy() if callable(off) else np.full(len(V),float(off));L=lap_(len(V),T)
    Ns=N.copy()
    for _ in range(6): Ns=L@Ns
    Ns/=np.linalg.norm(Ns,axis=1,keepdims=True)+1e-9;Q=V+Ns*o[:,None]
    lz=lazos_(T,len(V));fij=np.zeros(len(V),bool)
    for l in lz: fij[l]=True
    for i in range(suav):
        q=L@Q;q[fij]=Q[fij]*.7+q[fij]*.3;Q=q;d=((Q-B0)*N).sum(1);Q+=N*np.maximum(0,np.minimum(o,minimo+o*.6)-d)[:,None]
    if pliegues is not None: n_=norm_(Q,T);Q=Q+n_*pliegues(V,c)[:,None]
    if sim: Q=telaB(Q,T,f,w,**(sim if isinstance(sim,dict) else {}))
    Nf=norm_(Q,T);V2,T2,(N2,w2,B2),lado=corta_(Q,T,[Nf,w,B0],f);V2,T2,(N2,w2,B2)=limpia_(V2,T2[lado],[N2,w2,B2])
    M=Malla();M.V,M.T,M.N,M.w,M.B=V2,T2,N2/(np.linalg.norm(N2,axis=1,keepdims=True)+1e-9),w2,B2;M.nom=nom
    for g_ in oculta: # lo que tapa otra prenda de encima no se modela
        v3,t3,(n3,w3,b3),l3=corta_(M.V,M.T,[M.N,M.w,M.B],.030-g_(M.B,coord(M.B,M.w)));M.V,M.T,(M.N,M.w,M.B)=limpia_(v3,t3[l3],[n3,w3,b3]);M.oc=1
    M.lz=lazos_(M.T,len(M.V))
    # color por zonas con corte limpio
    pz=[(M.V,M.T,M.N,M.w,M.B,col)]
    for g_,k_ in zonas:
        nu=[]
        for (v,t,n,ww,b,k0) in pz:
            v3,t3,(n3,w3,b3),l3=corta_(v,t,[n,ww,b],g_(v,coord(v,ww)))
            for m_,kk in((~l3,k0),(l3,k_)):
                if m_.any(): a,tt,(x,y,z_)=limpia_(v3,t3[m_],[n3,w3,b3]);nu.append((a,tt,x,y,z_,kk))
        pz=nu
    VV=[];TT=[];CC=[];WW=[];k=0
    for v,t,n,ww,b,kk in pz: VV.append(v);TT.append(t+k);k+=len(v);CC.append(np.array(kk(b,coord(b,ww),n),float) if callable(kk) else np.tile(hx(kk),(len(v),1)));WW.append(ww)
    # canto vuelto hacia dentro: grosor de la tela
    if borde:
        for l in M.lz:
            a=M.V[l];n=M.N[l];h=(M.V[np.roll(l,-1)]-M.V[np.roll(l,1)]);h/=np.linalg.norm(h,axis=1,keepdims=True)+1e-9;dn=np.cross(h,n);ins=a-n*borde*.8-dn*0;ins2=a-n*borde*.9+np.cross(n,h)*borde*1.6;m=len(l)
            VV.append(np.concatenate([a,ins,ins2]));WW.append(np.concatenate([M.w[l]]*3));kc=forro if forro is not None else (oscuro(col,.45) if not callable(col) else '#2a2436');CC.append(np.tile(hx(kc),(3*m,1)));TT.append(np.array([q for i in range(m) for j in((i+1)%m,) for r_ in(0,1) for q in((i+r_*m,i+(r_+1)*m,j+r_*m),(j+r_*m,i+(r_+1)*m,j+(r_+1)*m))])+k);k+=3*m
    Vv=np.concatenate(VV);Tt=np.concatenate(TT);Cc=np.concatenate(CC);Ww=np.concatenate(WW);mete(nom,Vv,Tt,Cc,mat,Ww,gl=gl,dec=dec)
    if tapa: tapa_campo(campo)
    return M
def tapa_campo(campo,m=.018):
    c=coord(P,W);TAPA.append(('m',campo(P,c)>m))
def filo(M,l,r,col,alto=None,mat='tela',m=6,nom='filo',n=None,sube=0.,pat=None,cier=True,suav=2,fuera=0.):
    """cordon o puno que sigue exactamente un borde de la prenda, con sus mismos pesos"""
    l=np.asarray(M.lz[l] if isinstance(l,int) else l);a=M.V[l];w=M.w[l];nn=M.N[l]
    for _ in range(suav):
        if cier: a=(np.roll(a,1,0)+2*a+np.roll(a,-1,0))/4;nn=(np.roll(nn,1,0)+2*nn+np.roll(nn,-1,0))/4
        else: a[1:-1]=(a[:-2]+2*a[1:-1]+a[2:])/4
    if cier: a=np.concatenate([a,a[:1]]);w=np.concatenate([w,w[:1]]);nn=np.concatenate([nn,nn[:1]])
    s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))]);n=n or int(max(10,min(60,s[-1]/.016)));u=np.linspace(0,s[-1],n+(1 if cier else 0));I=lambda x:np.stack([np.interp(u,s,x[:,k]) for k in range(x.shape[1])],1);a,w,nn=I(a),I(w),I(nn);nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
    t=np.gradient(a,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;b=np.cross(t,nn);b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-9;a=a+b*sube+nn*fuera;q=np.linspace(0,2*np.pi,m,endpoint=False);R=lambda th,i:1/np.sqrt((np.cos(th)/(r(i/(len(a)-1)) if callable(r) else r))**2+(np.sin(th)/(alto or (r(i/(len(a)-1)) if callable(r) else r)))**2)
    if cier: a,w,nn,b=a[:-1],w[:-1],nn[:-1],b[:-1]
    N_=len(a);V=np.concatenate([[a[i]+R(th,i)*(np.cos(th)*nn[i]+np.sin(th)*b[i]) for th in q] for i in range(N_)]);F_=[(i*m+j,i*m+(j+1)%m,((i+1)%N_)*m+(j+1)%m,((i+1)%N_)*m+j) for i in range(N_ if cier else N_-1) for j in range(m)];WW=np.repeat(w,m,0);tt=np.repeat(np.arange(N_),m)
    c=np.array(pat(tt,np.tile(q,N_),V),float) if pat else np.tile(hx(col),(len(V),1));mete(nom,V,F_,c,mat,WW);return V
def sobre_prenda(M,p,n=8):
    """punto de la prenda mas cercano a p: (posicion, normal, pesos)"""
    d,i=cKDTree(M.V).query(np.asarray(p,float));return M.V[i],M.N[i],M.w[i]
def cose(M,L,nom='pieza',mat='plas',ref=None,gl=None):
    """fija piezas [(V,F,color)] a la prenda con los pesos de lo que tienen debajo"""
    v,f,c=une(L);d,i=cKDTree(M.V).query(v if ref is None else np.tile(ref,(len(v),1)));mete(nom,v,f,c,mat,M.w[i],gl=gl)
def parche(M,campo,alza,col,nom='parche',mat='tela',canto=None,borde=.004,rc=.0032,sub=0):
    """pieza cosida encima (bolsillo, remiendo, banda): recorta la prenda y la levanta"""
    V,T,A,l=corta_(M.V,M.T,[M.N,M.w,M.B],campo(M.V,coord(M.V,M.w)));
    if not l.any(): print('parche vacio',nom);return None
    V,T,(N,w,b)=limpia_(V,T[l],A);R=Malla();R.V=V+N*alza;R.T,R.N,R.w,R.B=T,N,w,b;R.lz=lazos_(T,len(V));VV=[R.V];TT=[T];WW=[w];k=len(V)
    for z in R.lz: m=len(z);VV.append(np.concatenate([R.V[z],V[z]-N[z]*.004]));WW.append(np.concatenate([w[z]]*2));TT.append(np.array([q for i in range(m) for j in((i+1)%m,) for q in((i,i+m,j),(j,i+m,j+m))])+k);k+=2*m
    v=np.concatenate(VV);mete(nom,v,np.concatenate(TT),np.array(col(v),float) if callable(col) else np.tile(hx(col),(len(v),1)),mat,np.concatenate(WW))
    if canto: [filo(R,i,rc,canto,nom=nom+'c',m=5) for i in range(len(R.lz))]
    return R
def telaB(Q,T,f,w,frames=28,sobra=.06,pin=.012,rig=8,grav=.4,cola=.003):
    """simulacion de tela de Blender: la prenda se agranda un poco y se arruga sola sobre el cuerpo"""
    import bpy
    sc=bpy.context.scene;Vb,Tb,_,_=cuerpo_t(0);mb=bpy.data.meshes.new('cu');mb.from_pydata(Vb.tolist(),[],Tb.tolist());cu=bpy.data.objects.new('cu',mb);sc.collection.objects.link(cu);cm=cu.modifiers.new('c','COLLISION');cu.collision.thickness_outer=cola;cu.collision.cloth_friction=8
    me=bpy.data.meshes.new('te');me.from_pydata(Q.tolist(),[],T.tolist());ob=bpy.data.objects.new('te',me);sc.collection.objects.link(ob);g=ob.vertex_groups.new(name='pin');e=np.clip((f-pin)/.03,0,1);pw_=1-e*e*(3-2*e)
    for i,x in enumerate(pw_):
        if x>.01: g.add([i],float(x),'REPLACE')
    md=ob.modifiers.new('t','CLOTH');s=md.settings;s.quality=6;s.mass=.25;s.tension_stiffness=20;s.compression_stiffness=20;s.shear_stiffness=8;s.bending_stiffness=rig*.05;s.shrink_min=-sobra;s.vertex_group_mass='pin';s.pin_stiffness=2;s.effector_weights.gravity=grav;md.collision_settings.distance_min=cola;md.collision_settings.collision_quality=3;md.point_cache.frame_start=1;md.point_cache.frame_end=frames
    sc.frame_start=1;sc.frame_end=frames
    for i in range(1,frames+1): sc.frame_set(i)
    dg=bpy.context.evaluated_depsgraph_get();ev=ob.evaluated_get(dg).data;R=np.empty(len(Q)*3);ev.vertices.foreach_get('co',R);R=R.reshape(-1,3);[bpy.data.objects.remove(o) for o in(ob,cu)];sc.frame_set(1);d=np.linalg.norm(R-Q,axis=1);print('tela',len(Q),'mueve',d.mean().round(4),d.max().round(3));bad=(d>.08)|~np.isfinite(d);R[bad]=Q[bad];return R

# ---------- esculpido por volumenes (se funden entre si y sale una sola pieza) ----------
class Esc:
    def __init__(e,res=.006): e.P=[];e.res=res
    def elip(e,c,r,col='#ffffff',k=.02,R=None,s=1): e.P.append(('e',np.asarray(c,float),np.asarray(np.broadcast_to(r,3),float),hx(col),k,None if R is None else np.asarray(R),s));return e
    def cap(e,pts,rad,col='#ffffff',k=.02,s=1,n=None,plano=None):
        """tubo organico por puntos con radios; plano=(eje, factor) lo aplasta"""
        p=np.asarray(pts,float);r=np.broadcast_to(np.asarray(rad,float),len(p)) if not callable(rad) else None;n=n or max(len(p),6);q=spl(p,n);r=np.array([rad(t) for t in np.linspace(0,1,n)]) if r is None else np.interp(np.linspace(0,1,n),np.linspace(0,1,len(p)),r);e.P.append(('c',q,r,hx(col),k,plano,s));return e
    def caja(e,c,h,col='#ffffff',k=.01,R=None,rd=.01,s=1): e.P.append(('b',np.asarray(c,float),np.asarray(h,float),hx(col),k,(None if R is None else np.asarray(R),rd),s));return e
    def resta(e): e.P[-1]=e.P[-1][:-1]+(-1,);return e
    def dist(e,p,Q):
        t=p[0]
        if t=='e':
            q=Q-p[1];q=q@p[5] if p[5] is not None else q;a=np.linalg.norm(q/p[2],axis=1);b=np.linalg.norm(q/p[2]**2,axis=1);return a*(a-1)/(b+1e-9)
        if t=='c':
            d=np.full(len(Q),9.);pl=p[5]
            if pl is not None: ax=nor(pl[0]);Q=Q+np.outer((Q@ax),ax)*(1/pl[1]-1);L=p[1]+np.outer(p[1]@ax,ax)*(1/pl[1]-1)
            else: L=p[1]
            for i in range(len(L)-1): g_=L[i+1]-L[i];u=np.clip((Q-L[i])@g_/(g_@g_+1e-12),0,1);d=np.minimum(d,np.linalg.norm(Q-L[i]-u[:,None]*g_,axis=1)-(p[2][i]+(p[2][i+1]-p[2][i])*u))
            return d*(1 if pl is None else min(1,pl[1]*1.2+.1))
        q=Q-p[1];R,rd=p[5];q=q@R if R is not None else q;a=np.abs(q)-p[2]+rd;return np.linalg.norm(np.maximum(a,0),axis=1)+np.minimum(a.max(1),0)-rd
    def campo(e,Q):
        D=None
        for p in e.P:
            d=e.dist(p,Q);k=p[4]
            if D is None: D=d
            elif p[6]>0: h=np.maximum(k-np.abs(D-d),0)/k;D=np.minimum(D,d)-h*h*k*.25
            else: h=np.maximum(k-np.abs(D+d),0)/k;D=np.maximum(D,-d)+h*h*k*.25
        return D
    def colores(e,Q,filo_=.006):
        W_=[];C_=[]
        for p in e.P:
            if p[6]>0: W_.append(-np.maximum(e.dist(p,Q),-.03)/filo_);C_.append(p[3])
        W_=np.array(W_);W_=np.exp(W_-W_.max(0));W_/=W_.sum(0);return W_.T@np.array(C_)
    def malla(e,n=4000,deforma=None,suave_=2):
        """marcha de cubos + suavizado + reduccion a n triangulos"""
        from skimage.measure import marching_cubes
        lo=np.full(3,9.);hi=-lo
        for p in e.P:
            if p[6]<0: continue
            if p[0]=='e': r=p[2].max();lo=np.minimum(lo,p[1]-r);hi=np.maximum(hi,p[1]+r)
            elif p[0]=='c': lo=np.minimum(lo,(p[1]-p[2][:,None]).min(0));hi=np.maximum(hi,(p[1]+p[2][:,None]).max(0))
            else: r=np.linalg.norm(p[2]);lo=np.minimum(lo,p[1]-r);hi=np.maximum(hi,p[1]+r)
        lo-=.02;hi+=.02;g_=[np.arange(a,b,e.res) for a,b in zip(lo,hi)];sh=[len(x) for x in g_];D=np.empty(sh);yz=np.stack(np.meshgrid(g_[1],g_[2],indexing='ij'),-1).reshape(-1,2);ch=max(1,int(4e5//len(yz)))
        for i in range(0,sh[0],ch): xs=g_[0][i:i+ch];D[i:i+ch]=e.campo(np.concatenate([np.repeat(xs,len(yz))[:,None],np.tile(yz,(len(xs),1))],1)).reshape(len(xs),sh[1],sh[2])
        V,T,_,_=marching_cubes(D,0,spacing=(e.res,)*3);V=V+lo;T=T[:,::-1].astype(int);L=lap_(len(V),T)
        for _ in range(suave_): V=V+.5*(L@V-V);V=V-.52*(L@V-V)
        if len(T)>n: V,T=reduce_(V,T,n)
        n_=norm_(V,T);
        if (n_*(V-V.mean(0))).sum()<0: T=T[:,::-1]
        return V,T
def reduce_(V,T,n):
    import bpy
    me=bpy.data.meshes.new('r');me.from_pydata(V.tolist(),[],T.tolist());ob=bpy.data.objects.new('r',me);bpy.context.scene.collection.objects.link(ob);m=ob.modifiers.new('d','DECIMATE');m.ratio=n/len(T);m.use_symmetry=False;dg=bpy.context.evaluated_depsgraph_get();q=ob.evaluated_get(dg).data;q.calc_loop_triangles();v=np.empty(len(q.vertices)*3);q.vertices.foreach_get('co',v);t=np.empty(len(q.loop_triangles)*3,int);q.loop_triangles.foreach_get('vertices',t);bpy.data.objects.remove(ob);return v.reshape(-1,3),t.reshape(-1,3)
def zonas_(V,T,col,Z_,at=()):
    """pinta por zonas con corte limpio: Z_=[(campo(V),color)]; devuelve V,T,C,at"""
    pz=[(V,T,list(at),col)]
    for g_,k_ in Z_:
        nu=[]
        for v,t,A,k0 in pz:
            v3,t3,A3,l3=corta_(v,t,A,g_(v))
            for m_,kk in((~l3,k0),(l3,k_)):
                if m_.any(): a,tt,x=limpia_(v3,t3[m_],A3);nu.append((a,tt,x,kk))
        pz=nu
    VV=[];TT=[];CC=[];AA=[];k=0
    for v,t,A,kk in pz: VV.append(v);TT.append(t+k);k+=len(v);CC.append(np.array(kk(v),float) if callable(kk) else np.tile(hx(kk),(len(v),1)));AA.append(A)
    return np.concatenate(VV),np.concatenate(TT),np.concatenate(CC),[np.concatenate([a[i] for a in AA]) for i in range(len(at))]
# ---------- calzado esculpido ----------
def calza(col,suela='#e8e4ee',punta=None,talon=None,banda=None,lengua=None,cordon='#ffffff',cana=.10,alto=.026,ancho=1.,puntera=0.,taco=0,dientes=7,vira=None,ojal=None,mat='plas',n=1700,zonas=(),forro=None,plataforma=0,punta_z=.26,afila=0):
    """zapato, zapatilla o bota de una pieza, con suela dentada, puntera, talon, lengueta y cordones cruzados"""
    X['suela']=alto
    for s in 'LR':
        sg=1 if s=='L' else -1;q=P[cuer][(wf[s][cuer]>.5)];y0,y1=q[:,1].min()-.016-puntera,q[:,1].max()+.012;xc=q[:,0].mean();z=q[:,2].min();an=bon('foot.'+s);hw_=(q[:,0].max()-q[:,0].min())/2*ancho;L_=y1-y0;e=Esc(.0055)
        xf=xc+sg*.004;e.elip([xf,y0+L_*.22,z+.030],[hw_*1.0*(1-afila*.35),L_*.225,.036],k=.02).elip([xf,y0+L_*.42,z+.034],[hw_*.98,L_*.26,.046],k=.03).elip([xc,y1-L_*.17,z+.034],[hw_*.80,L_*.18,.048],k=.03);
        if afila: e.cap([[xf,y0+L_*.18,z+.026],[xf,y0+.012,z+.020]],[.030,.012],k=.03)
        top=max(z+.075,an[2]+cana);sh_=bon('lowerleg01.'+s);d=nor(sh_-an);e.cap([[xc,an[1]+.006,z+.055],[an[0],an[1]+.004,an[2]+.02],an+d*(top-an[2])+[0,.004,0]],[.047,.046,.052],k=.045);e.cap([[xf,y0+L_*.44,z+.052],[xc,an[1]-.020,an[2]+.028]],[.036,.036],k=.03)
        V,T=e.malla(n);cz=(V[:,2]-(an+d*(top-an[2]))[2]);V2,T2,_,l=corta_(V,T,[],np.minimum(-(V-(an+d*(top-an[2])))@d,V[:,2]-(z+.002)));V,T,_=limpia_(V2,T2[l],[]);Z_=[]
        yy=lambda v:(v[:,1]-y0)/L_
        if punta is not None: Z_.append((lambda v:np.minimum(punta_z-yy(v)+.05*((v[:,0]-xf)/hw_)**2,.074+z-v[:,2])*.2,punta))
        if talon is not None: Z_.append((lambda v:np.minimum(yy(v)-.76,(z+.085)-v[:,2]+.02)*.2,talon))
        if lengua is not None: Z_.append((lambda v:np.minimum(np.minimum(.020-np.abs(v[:,0]-xc),yy(v)-.34),an[1]+.0-v[:,1]),lengua))
        for g_,k_ in zonas: Z_.append((lambda v,g_=g_:g_(v,yy(v),z,(v[:,0]-xc)*sg),k_))
        V,T,C,_=zonas_(V,T,col,Z_);Ls=[(V,[tuple(t) for t in T],C)]
        for lz in lazos_(T,len(V))[:0]: pass
        # boca vuelta
        m_=18;t0=an+d*(top-an[2]);b=V[np.abs((V-t0)@d)<.004]
        if len(b)>5:
            u=nor(np.cross(d,[0,1,0]));v_=np.cross(d,u);aa=np.arctan2((b-t0)@v_,(b-t0)@u);rr=np.hypot((b-t0)@v_,(b-t0)@u);qa=np.linspace(-PI_,PI_,m_,endpoint=False);rq=np.array([np.median(rr[np.abs((aa-x+PI_)%(2*PI_)-PI_)<.5]) if (np.abs((aa-x+PI_)%(2*PI_)-PI_)<.5).any() else np.median(rr) for x in qa]);Lp=t0+(u*np.cos(qa)[:,None]+v_*np.sin(qa)[:,None])*(rq*.97)[:,None];Ls.append((*tubo(np.concatenate([Lp,Lp[:1]]),.0085,up=d,m=6,cap=False)[:2],vira or oscuro(col,.25)));X.setdefault('boca',{})[s]=(t0,d,rq.mean())
        # suela: contorno de la horma, con dientes
        n2=34;a=np.linspace(0,2*PI_,n2,endpoint=False);c_,s_=np.cos(a),np.sin(a);yn=-np.sign(c_)*np.abs(c_)**.82;w=hw_*(1.0-.13*np.exp(-((yn-.12)/.34)**2)-.10*suave((yn-.3)/.7)-(puntera*2+afila*.35)*suave((-yn-.35)/.65));base=lambda so,zz:np.stack([xc+sg*.006*np.maximum(0,-yn)+np.sign(s_)*np.abs(s_)**.74*(w+so),(y0+y1)/2+yn*(L_/2+so),np.full(n2,zz)],1);di=.0045*(np.arange(n2)%2) if dientes else 0
        tk=lambda zz:zz;H_=[(-alto-plataforma,.000,suela),(-alto-plataforma+.005,.005,suela),(-alto*.55,.006,suela),(-alto*.52,.0075,banda or suela),(-alto*.22,.0075,banda or suela),(-alto*.20,.005,suela),(.004,.004,suela),(.007,.0,suela)];rg=[];cc=[]
        for i,(zz,so,k_) in enumerate(H_):
            r=base(so,z+zz)
            if i==0 and dientes: r[:,2]+=.007*(np.arange(n2)//1%2)
            rg.append(r);cc.append(np.tile(hx(k_),(n2,1)))
        f=[(i*n2+j,i*n2+(j+1)%n2,(i+1)*n2+(j+1)%n2,(i+1)*n2+j) for i in range(len(H_)-1) for j in range(n2)]+[tuple(range(n2))[::-1]];Ls.append((np.concatenate(rg),f,np.concatenate(cc)))
        if taco: Ls.append((*caja([xc,y1-.028,z-alto-taco/2],(hw_*.72,.030,taco/2)),suela))
        # cordones cruzados sobre el empeine
        if cordon:
            tr_=cKDTree(V);pj=lambda x,y,zz:(lambda p:p+norm_(V,T)[tr_.query(p)[1]]*.004)(V[tr_.query([x,y,zz])[1]]);k=5 if cana>.06 else 4;ys=[(y0+L_*(.36+.075*i),z+.075+.012*i) for i in range(3)]+[(an[1]-.055+.006*i,an[2]+.028*i+.022) for i in range(max(0,k-3))]
            for i,(y,zz) in enumerate(ys):
                a1,a2=pj(xc-.021,y,zz),pj(xc+.021,y,zz);Ls+=[(*tubo([a1,(a1+a2)/2+[0,-.005,.004],a2],.0042,up=(0,-.6,1),m=5)[:2],cordon)]+([(*elip(x,.0052,5,7),ojal) for x in(a1,a2)] if ojal else [])
                if i<len(ys)-1: b1,b2=pj(xc-.021,*ys[i+1]),pj(xc+.021,*ys[i+1]);Ls+=[(*tubo([a1,(a1+b2)/2+[0,-.006,.004],b2],.0036,up=(0,-.6,1),m=5)[:2],cordon),(*tubo([a2,(a2+b1)/2+[0,-.006,.004],b1],.0036,up=(0,-.6,1),m=5)[:2],cordon)]
            p=(a1+a2)/2+[0,-.006,0]
            for q_ in(1,-1): Ls+=[(*tubo(spl([p,p+[q_*.018,-.012,.012],p+[q_*.030,-.012,-.002],p+[q_*.012,-.010,-.008],p],8),.0034,m=5)[:2],cordon),(*tubo([p,p+[q_*.010,-.014,-.016],p+[q_*.014,-.012,-.034]],.0032,m=5)[:2],cordon)]
        v,f,c=une(Ls);w=np.zeros((len(v),len(B)));e_=suave((v[:,2]-an[2]-.012)/.045);w[:,B.index('foot.'+s)]=1-e_;w[:,B.index('lowerleg01.'+s)]=e_;mete('zapa'+s,v,f,c,mat,w);TAPA.append(('pie',s));TAPA.append(('m',(P[:,2]<top-.012)&(wl[s]>.5)))
# ---------- lana, escamas ----------
def lana(L,r,col,n=60,al=.6,nom='lana',pesos=None,s=0,cier=True,col2=None,filas=3,M=None,T_=None):
    """borrego: rizos en bola apretados a lo largo de una linea"""
    rg=np.random.default_rng(s);L=np.asarray(L,float);Q=spl(np.concatenate([L,L[:1]]) if cier else L,n+1)[:n];ce=Q.mean(0);G_=[];col2=col2 or oscuro(col,.12);WW=[]
    for i,p in enumerate(Q):
        t=nor(Q[(i+1)%n]-Q[i-1]) if cier else nor(Q[min(n-1,i+1)]-Q[max(0,i-1)]);o=nor((p-ce)*[1,1,.25]);u=np.cross(t,o)
        for j in range(filas): a=(j/(filas-1)-.5)*2.6+rg.uniform(-.25,.25);q=p+(o*np.cos(a)*.7+u*np.sin(a))*r*al+t*rg.uniform(-.3,.3)*r;v,f=elip(q,r*rg.uniform(.48,.64),4,6);G_.append((v,f,col if rg.random()<.72 else col2))
    v,f,c=une(G_);mete(nom,v,f,c,'tela',pw(v) if pesos is None else pesos(v))
def escamas(V,N,w,punto,tam,col,dirf,n=600,nom='escamas',s=0,alza=.35,mat='plas',forma=(1.,1.25),jit=.06):
    """escamas solapadas repartidas por la superficie. punto(V)->densidad 0..1; tam(V); dirf(V)->hacia donde caen; col(V)->color"""
    rg=np.random.default_rng(s);d=np.clip(punto(V),0,1);ix=np.flatnonzero(d>.02);ix=ix[rg.permutation(len(ix))];tm=np.broadcast_to(tam(V) if callable(tam) else tam,(len(V),));sel=[];cel={}
    for i in ix:
        if len(sel)>=n: break
        r=tm[i]*.80;k=tuple((V[i]/.03).astype(int));ok=True
        for a in(-1,0,1):
            for b in(-1,0,1):
                for c in(-1,0,1):
                    for j in cel.get((k[0]+a,k[1]+b,k[2]+c),()):
                        if np.sum((V[i]-V[j])**2)<(r*.5+tm[j]*.40)**2: ok=False
        if ok and rg.random()<d[i]+.3: sel.append(i);cel.setdefault(k,[]).append(i)
    VV=[];FF=[];CC=[];WW=[];k=0;C_=np.array(col(V),float) if callable(col) else np.tile(hx(col),(len(V),1));Dd=dirf(V)
    for i in sel:
        nn=nor(N[i]);t=Dd[i]-nn*(Dd[i]@nn);t=nor(t+1e-6);b=np.cross(nn,t);h=tm[i];p=V[i];wd=h*.5*forma[0];lg=h*.62*forma[1]
        VV+=[p-t*lg*.55-nn*h*.05,p-t*lg*.05+b*wd+nn*h*.02,p+t*lg*.62+b*wd*.52+nn*h*alza*.62,p+t*lg*.95+nn*h*alza*.8,p+t*lg*.62-b*wd*.52+nn*h*alza*.62,p-t*lg*.05-b*wd+nn*h*.02,p+t*lg*.15+nn*h*(alza*.95+.05)];FF+=[(k,k+1,k+6),(k+1,k+2,k+6),(k+2,k+3,k+6),(k+3,k+4,k+6),(k+4,k+5,k+6),(k+5,k,k+6)];c=C_[i]*rg.uniform(1-jit,1+jit);CC+=[c*.80,c,c*1.02,c*1.12,c*1.02,c,c*1.05];WW+=[w[i]]*7;k+=7
    if VV: mete(nom,np.array(VV),FF,np.clip(np.array(CC),0,1),mat,np.array(WW))
    print(nom,len(sel));return sel

# ---------- criaturas: mandibula y parpados con hueso ----------
def en_cabeza(V,T,C,nom,mat='piel',hx_=None,a=1.,dec=0,gl=None):
    """pieza en el espacio de la cabeza; hx_ 'man' (mandibula) o 'par' (parpados)"""
    V=np.asarray(V,float);mete(nom,V+O,[tuple(t) for t in T],C if not isinstance(C,str) else np.tile(hx(C),(len(V),1)),mat,hw(V),dec=dec,gl=gl)
    if hx_: OB[-1]['hx']=(hx_,a)
def gestos(man=None,par=None):
    """pivotes (espacio de la cabeza) de la mandibula y de los parpados"""
    X['gestos']={k:(O+np.asarray(p,float)).tolist() for k,p in(('man',man),('par',par)) if p is not None}
def ojo3(c,r,mira,blanco='#fff8e0',iris='#f0a820',iris2='#ffe070',pup='#1a0f18',raja=0,tam=.62,parp=None,parp2=None,baja=.58,sube=.50,ceja=0,lad=1,viv=1):
    """ojo de verdad: globo, iris en dos tonos, pupila redonda o rajada, brillo y parpados (el de arriba se cierra)"""
    if viv and X.get('ojos_vivos',1): tam=X.get('iris_t',.74 if raja else .70);baja=min(baja,.10);sube=X.get('sube',min(max(sube-.06,.16),.40));VIV=1;mira=(mira[0]*.35,mira[1],mira[2]);blanco=blanco if hx(blanco).mean()>.80 else '#fff8ea'
    else: VIV=0
    c=np.asarray(c,float);v,f=elip([0,0,0],r,18,26);T=tri_(f);d=nor(mira);R=alinea([0,0,1],d);loc=lambda V:V@R;tam_=tam*r;U=R.T@np.array([0,0,1.]);U=nor(U*[1,1,0]);Wd=np.array([U[1],-U[0],0]);rad=lambda V:np.where(loc(V)[:,2]>0,np.hypot(loc(V)[:,0],loc(V)[:,1]),9)
    pu=(lambda V:np.where(loc(V)[:,2]>0,1-np.sqrt(((loc(V)@U)/(tam_*.90))**2+((loc(V)@Wd)/(tam_*(.40 if VIV else .24)))**2),-1)*r*.3) if raja else (lambda V:tam_*(.76 if VIV else .58)-rad(V))
    V,T,C,_=zonas_(v,T,blanco,[(lambda V:tam_-rad(V),oscuro(iris,.45)),(lambda V:tam_*.86-rad(V),iris),(lambda V:np.minimum(tam_*.80-rad(V),-(loc(V)@U)-tam_*.12),iris2),(pu,pup),(lambda V:r*(.23 if VIV else .17)-np.linalg.norm(V-(R@(U*tam_*.42+Wd*lad*-tam_*.30+np.array([0,0,1])*np.sqrt(max(0,r*r-(tam_*.52)**2)))),axis=1),'#ffffff')]);en_cabeza(V+c,T,C,'globo','brillo',gl=.0)
    if parp is not None:
        # casquete superior: eje x por el centro del ojo; abierto deja ver el iris
        q=1.10*r;a=np.linspace(-PI_/2,PI_/2,13);b=np.linspace(0,1,7);g0,g1=np.radians(90+78),np.radians(90-90*sube+0)
        def cas(g0,g1,k): return np.array([[q*k*np.sin(x),-q*k*np.cos(x)*np.sin(g0+(g1-g0)*t),q*k*np.cos(x)*np.cos(g0+(g1-g0)*t)] for t in b for x in a]),[(i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j) for i in range(6) for j in range(12)]
        up0,up1=np.radians(-70),np.radians(90-90*sube);v,f=cas(up0,up1,1.0);inc=giro(0,ceja*lad);v=v@inc.T;en_cabeza(v+c,tri_(f),parp,'parpado','piel','par');lo0,lo1=np.radians(180+40),np.radians(90+90*(1-baja));v,f=cas(lo0,lo1,.985);en_cabeza(v+c,tri_(f),parp2 if parp2 is not None else parp,'parpadoB','piel')

def ventosas(LL,rad,lado,n,col='#f6b8c4',col2='#c8607c',t0=.06,t1=.95,filas=1):
    """ventosas en aro a lo largo de un tentaculo; lado(i,t)->normal hacia donde miran"""
    G_=[];LL=np.asarray(LL);s=np.linspace(0,1,len(LL))
    for k in range(n):
        t=t0+(t1-t0)*k/(n-1);p=np.array([np.interp(t,s,LL[:,j]) for j in range(3)]);p2=np.array([np.interp(min(1,t+.02),s,LL[:,j]) for j in range(3)]);T_=nor(p2-p+1e-9);d=lado(k,t);d=nor(d-T_*(d@T_));b=np.cross(T_,d);r=rad(t)
        for f_ in range(filas):
            a=(f_-(filas-1)/2)*.75;dd=nor(d*np.cos(a)+b*np.sin(a));c=p+dd*r*.93;R=alinea([0,0,1],dd);q=r*(.46 if filas==1 else .36);G_.append((*torno(c,[(-.002,q),(r*.16,q*.96),(r*.17,q*.62)],8,R,cap=False),col));G_.append((*torno(c+dd*r*.05,[(0,q*.66),(.0005,0)],8,R),col2))
    return G_
