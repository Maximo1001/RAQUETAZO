"""puente: convierte las piezas del modelo nuevo en piezas del taller para juego2.py"""
import sys;sys.path.insert(0,'/home/claude/mod');import numpy as np
def trae(TA,ID,tope=41500):
    import nucleo,lib;M=nucleo.prepara(TA,ID);P=lib.PIEZ;off=lib.CFG['off'];n,N=nucleo.reparto(P,getattr(M,'TOPE',tope));B=TA.B
    TR_=getattr(M,'TRIS',{});n=np.array([min(TR_.get(p['n'].split('.')[0],k),q) for p,k,q in zip(P,n,N)])
    if TR_: print('REPARTO',{p['n']:(int(k),int(q)) for p,k,q in zip(P,n,N)})
    TA.X['alto']=getattr(M,'ALTO',1.9)
    for q,c in lib.CAD.items(): TA.CADS[q]=dict(c,pts=c['pts']-[0,0,off])
    if hasattr(M,'GESTOS'):
        if callable(M.GESTOS): M.GESTOS=M.GESTOS()
        c0,k0=lib.CFG['cab'];TA.X['gestos']={k:(((np.array(p,float)-c0)*k0+c0)-[0,0,off]).tolist() for k,p in M.GESTOS.items()}
    for p,k in zip(P,n):
        V,T,C,i,w,nt=nucleo.aligera(p,int(k));W=np.zeros((len(p['V']),len(B)));wc=None
        for b,q in p['W']: W[:,B.index(b)]+=q
        W=np.einsum('vk,vkb->vb',w,W[i]);W/=np.maximum(W.sum(1,keepdims=True),1e-9)
        if p['wc']: wc=[p['wc'][j] for j in i[:,0]]
        m,gl=nucleo.acab(p['m']);TA.mete(p['n'],V-[0,0,off],T,C,m,W,wc=wc,gl=gl);TA.OB[-1]['fj']=p['m'] in('ojo','luz','piel','pelo','cabello') or p['n'].split('.')[0] in getattr(M,'FIJO',())
        if p['gesto']: g,a=p['gesto'];TA.OB[-1]['hx']=(g,a if np.isscalar(a) else np.asarray(a)[i[:,0]])
    print(sorted([(len(p_['F']) if isinstance(p_,dict) else 0,str(p_.get('nom',p_.get('n','')) if isinstance(p_,dict) else '')) for p_ in P])[-16:]);print('PIEZAS',len(P),'caras',int(N.sum()),'->',int(sum(len(o['F']) for o in TA.OB)))
def suma(TA,ID,tope=15000):
    """anade piezas nuevas (m_<id>.PARTES) encima de una receta del taller ya montada"""
    import os
    if os.environ.get('SKIN'): return
    import nucleo,lib,importlib,json;M=importlib.import_module('m_'+ID);n0=len(TA.OB);q0=M;off=float(-TA.P[TA.cuer][:,2].min());lib.CFG.update(HU=TA.HU,off=off,cab=((TA.O+[0,0,off]),1.));lib.PIEZ.clear();lib.CAD.clear();lib.TA=TA
    lib.CFG['O']=np.array(TA.O,float)+[0,0,off];lib.VIEJO=TA.OB;lib.CFG['pega']=getattr(M,'PEGA',0)
    for f in M.PARTES: f(None)
    q_=getattr(M,'QUITA',());TA.OB[:]=[o for o in TA.OB if not any(o['n'].startswith(k) for k in q_)]
    P=lib.PIEZ;n,N=nucleo.reparto(P,getattr(M,'TOPE',tope));B=TA.B;P.sort(key=lambda p:0);car=getattr(M,'CARISMA',None)
    if car is not None: import carisma;carisma.D='/tmp/no_existe.json';TA.X['carisma']=car
    for q,c in lib.CAD.items(): TA.CADS[q]=dict(c,pts=c['pts']-[0,0,off])
    for p,k in zip(P,n):
        V,T,C,i,w,nt=nucleo.aligera(p,int(k));W=np.zeros((len(p['V']),len(B)))
        for b,q in p['W']: W[:,B.index(b)]+=q
        W=np.einsum('vk,vkb->vb',w,W[i]);W/=np.maximum(W.sum(1,keepdims=True),1e-9);m,gl=nucleo.acab(p['m']);TA.mete('n_'+p['n'],V-[0,0,off],T,C,m,W,wc=[p['wc'][j] for j in i[:,0]] if p['wc'] else None,gl=gl);TA.OB[-1]['fj']=p['m'] in('ojo','luz','piel','pelo','cabello')
        if p['gesto'] and p['gesto'][0] in TA.X.get('gestos',{}): g,a=p['gesto'];TA.OB[-1]['hx']=(g,a if np.isscalar(a) else np.asarray(a)[i[:,0]])
    print('SUMA',n0,'+',len(P),'caras',int(n.sum()))
