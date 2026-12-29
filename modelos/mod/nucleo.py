"""nucleo: prepara el esqueleto con el taller, ejecuta el modelo mod/<id>.py y devuelve las piezas"""
import sys,importlib,importlib.util,numpy as np
sys.path[:0]=['/home/claude/mod','/home/claude/fig','/home/claude/fig/p']
import lib
def prepara(TA,ID,solo=None):
    M=importlib.import_module('m_'+ID) if importlib.util.find_spec('m_'+ID) else None;B=dict(M.BASE);car=B.pop('carisma',{});off=B.pop('off',None)
    TA.cuerpo(ID,**B);import carisma;carisma.exagera(TA,car) if car else None;carisma.D='/tmp/no_existe.json';TA.X['carisma']={}
    lib.CFG.update(HU=TA.HU,off=float(-TA.P[TA.cuer][:,2].min()) if off is None else off);lib.PIEZ.clear();lib.CAD.clear();lib.TA=TA;of=lib.CFG['off'];lib.CFG['O']=np.array(TA.O,float)+[0,0,of];lib.CFG['cab']=(lib.CFG['O'],1.)
    if hasattr(M,'CAB'): lib.CFG['cab']=(np.array(M.CAB[0],float),M.CAB[1])
    for f in M.PARTES:
        if solo is None or f.__name__ in solo: f(None)
    return M
def acab(p): return {'tela':('tela',None),'coraza':('brillo',.42),'cuero':('tela',.16),'metal':('metal',None),'cuerno':('tela',.20),'ojo':('brillo',.75),'luz':('luz',None),'gema':('brillo',.8),'pelo':('tela',.06),'piel':('piel',None),'cabello':('pelo',None)}[p]
def aristas(F): return np.vstack([np.stack([f,np.roll(f,-1,1)],-1).reshape(-1,2) for q in {len(f) for f in F} for f in [np.array([x for x in F if len(x)==q])]])
def borde(p):
    e=aristas(p['F']);d=np.abs(p['C'][e[:,0]]-p['C'][e[:,1]]).sum(1);b=np.zeros(len(p['V']));np.maximum.at(b,e[:,0],d);np.maximum.at(b,e[:,1],d);return np.clip((b-.18)/.45,0,1)
def aligera(p,n):
    """malla triangulada con ~n caras; el color de cada cara se toma del original"""
    import bpy;from scipy.spatial import cKDTree
    me=bpy.data.meshes.new('t');me.from_pydata(p['V'].tolist(),[],[list(f) for f in p['F']]);me.update();o=bpy.data.objects.new('t',me);bpy.context.scene.collection.objects.link(o)
    if p['sub']: s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=p['sub']
    t=o.modifiers.new('t','TRIANGULATE');dg=bpy.context.evaluated_depsgraph_get();nt=len(o.evaluated_get(dg).data.polygons)
    if nt>n:
        d=o.modifiers.new('d','DECIMATE');d.ratio=max(.004,n/nt);d.use_collapse_triangulate=True
        if not p['sub']:   # los bordes de color se protegen: el dibujo no se emborrona
            b=borde(p);g=o.vertex_groups.new(name='b')
            for k_ in np.unique(np.round(b*8)): i_=np.flatnonzero(np.round(b*8)==k_);g.add(i_.tolist(),float(1-.92*k_/8),'REPLACE')
            d.vertex_group='b';d.vertex_group_factor=.9
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg).data;V=np.empty(len(e.vertices)*3);e.vertices.foreach_get('co',V);V=V.reshape(-1,3);T=np.empty(len(e.polygons)*3,int);e.polygons.foreach_get('vertices',T) if all(len(q.vertices)==3 for q in e.polygons) else None;T=T.reshape(-1,3);bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
    if nt<=n and not p['sub'] and len(V)==len(p['V']):   # pieza entera: colores tal cual, sin mezclar vertices que coinciden
        C=p['C'];m=C[T];q=((m[:,:,None]-m[:,None])**2).sum(-1).sum(-1).argmin(1);T=np.stack([T[np.arange(len(T)),(q+1)%3],T[np.arange(len(T)),(q+2)%3],T[np.arange(len(T)),q]],1);i=np.tile(np.arange(len(V))[:,None],(1,3));w=np.tile([1.,0,0],(len(V),1));return V,T,C,i,w,nt
    k=cKDTree(p['V']);d,i=k.query(V,3);w=1/(d+1e-6);w/=w.sum(1,keepdims=True);C=np.einsum('vk,vkc->vc',w,p['C'][i]);cc=V[T].mean(1);_,j=k.query(cc);ref=p['C'][j];q=((C[T]-ref[:,None])**2).sum(-1).argmin(1);T=np.stack([T[np.arange(len(T)),(q+1)%3],T[np.arange(len(T)),(q+2)%3],T[np.arange(len(T)),q]],1)
    return V,T,C,i,w,nt
def reparto(P,tope):
    """caras por pieza: area visible, con mas mimo en la cabeza"""
    A=[];N=[]
    for p in P:
        a=0.
        for q in {len(f) for f in p['F']}:
            f=np.array([x for x in p['F'] if len(x)==q]);v=p['V'];n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]) if q==3 else np.cross(v[f[:,2]]-v[f[:,0]],v[f[:,3]]-v[f[:,1]]) if q==4 else np.zeros((1,3));a+=np.linalg.norm(n,axis=1).sum()/2
        A.append(a);N.append(sum(len(f)-2 for f in p['F'])*(4**p['sub']))
    A,N=np.array(A),np.array(N,float);w=np.maximum(np.nan_to_num(A),1e-6)**.55*np.array([(1.9 if p['cab'] else 1.)*p['imp']*{'ojo':1.6,'luz':.5}.get(p['m'],1.)*(1+1.6*min(1,borde(p).mean()*2.2)) for p in P])*np.minimum(1,(N/400)**.25);n=np.zeros(len(P));q=np.ones(len(P),bool);R=tope
    for _ in range(12):
        n[q]=R*w[q]/w[q].sum();l=q&(n>=N)
        if not l.any(): break
        n[l]=N[l];q&=~l;R=tope-n[~q].sum()
    return np.maximum(n,16),N
