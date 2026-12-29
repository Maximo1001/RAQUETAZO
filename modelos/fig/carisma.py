"""Proporciones con caracter. aplica(TA,ID): deforma el modelo ya montado (piezas, huesos, cadenas y pivotes) segun carisma.json o X['carisma'].
cab: tamano de la cabeza (o [x,y,z]) · ojo: tamano de los ojos · baja: hunde la cabeza hacia los hombros (m) · pecho/tripa/cadera: ancho [x,y] del tronco por alturas
brazo/ante/pierna/esp: grosor de los miembros · mano, pie: tamano"""
import json,re,numpy as np
D='/home/claude/fig/carisma.json'
def aplica(TA,ID):
    try: K=json.load(open(D)).get(ID,{})
    except FileNotFoundError: K={}
    K={**TA.X.get('carisma',{}),**K}
    if K: exagera(TA,K)
    return K
def exagera(TA,K):
    B,HU,O=TA.B,TA.HU,TA.O;bon=lambda n:np.array(HU[n][0],float);nor=lambda v:np.asarray(v,float)/(np.linalg.norm(v)+1e-9)
    par2=lambda k,d=1.:np.array([k,k] if np.isscalar(k) else k,float)
    kc=K.get('cab',1.);kc=np.array([kc]*3 if np.isscalar(kc) else kc,float);baja=K.get('baja',0.);ko=K.get('ojo',1.);cw0=TA.cw0;zc=TA.z_cad;zp=bon('upperarm01.L')[2];h=zp-zc
    p0=np.array([0,O[1]+K.get('py',0.),O[2]+.012])
    zs=np.array([-.45,-.10,.18,.45,.80,1.02,1.25]);q={k:par2(K.get(k,1.)) for k in('cadera','tripa','pecho')};cu=np.array([[1,1],q['cadera'],q['tripa'],q['tripa']*.6+q['pecho']*.4,q['pecho'],q['pecho'],[1,1]],float)
    kx=lambda z,i:np.interp((z-zc)/h,zs,cu[:,i])
    dx=abs(bon('upperarm01.L')[0])*(q['pecho'][0]-1)*.92+K.get('hom',0.);dl=abs(bon('upperleg01.L')[0])*(q['cadera'][0]-1)*.8
    dn=lambda b:b[-1] if b[-2:] in('.L','.R') else ''
    arm=[i for i,b in enumerate(B) if dn(b) and b.startswith(('upperarm','lowerarm','wrist','metacarpal','finger'))];leg=[i for i,b in enumerate(B) if dn(b) and b.startswith(('upperleg','lowerleg','foot','toe'))]
    hd=set(TA.iH);tor=[i for i in range(len(B)) if i not in hd and i not in arm and i not in leg]
    def raiz(c):
        while c in TA.CADS: c=TA.CADS[c]['padre']
        return c if c in B else 'spine05' if c=='pelvis' else next((b for b in B if b.startswith(c)),'spine05')
    gro={'upperarm':K.get('brazo',1.),'lowerarm':K.get('ante',K.get('brazo',1.)),'upperleg':K.get('pierna',1.),'lowerleg':K.get('esp',K.get('pierna',1.))};km=K.get('mano',1.);kf=K.get('pie',1.)
    ejes={}
    for i,b in enumerate(B):
        for g,k in gro.items():
            if b.startswith(g) and k!=1: a=bon(g+'01.'+b[-1]);e=bon({'upperarm':'lowerarm01.','lowerarm':'wrist.','upperleg':'lowerleg01.','lowerleg':'foot.'}[g]+b[-1]);ejes[i]=(a,nor(e-a),k)
    mu={s:bon('wrist.'+s) for s in 'LR'};tb={s:bon('foot.'+s) for s in 'LR'};zsu=TA.P[TA.cuer][:,2].min()
    def mueve(V,w):
        """V puntos, w pesos por hueso (n,B)"""
        V=np.asarray(V,float);d=np.zeros_like(V);t=w[:,tor].sum(1);d[:,0]+=t*(kx(V[:,2],0)-1)*V[:,0];d[:,1]+=t*(kx(V[:,2],1)-1)*(V[:,1]-cw0)
        a=w[:,list(hd)].sum(1)[:,None];d+=a*((V-p0)*(kc-1)-[0,0,baja])
        for i,(o,e,k) in ejes.items():
            r=V-o;r=r-np.outer(r@e,e);d+=w[:,i:i+1]*r*(k-1)
        for s,sg in(('L',1),('R',-1)):
            A=w[:,[i for i in arm if B[i][-1]==s]].sum(1);d[:,0]+=A*dx*sg;Lg=w[:,[i for i in leg if B[i][-1]==s]].sum(1);d[:,0]+=Lg*dl*sg
            if km!=1: m=w[:,[i for i in arm if B[i][-1]==s and B[i].startswith(('wrist','metac','finger'))]].sum(1)[:,None];d+=m*(V-mu[s])*(km-1)
            if kf!=1: m=w[:,[i for i in leg if B[i][-1]==s and B[i].startswith(('foot','toe'))]].sum(1)[:,None];d+=m*(V-[tb[s][0],tb[s][1],zsu])*(kf-1)*[1,1,.75]
        return V+d
    # ---- ojos: cada globo arrastra sus parpados, aro y pestanas
    if ko!=1:
        E=[]
        for o in TA.OB:
            if o['n']=='globo': c=(o['V'].max(0)+o['V'].min(0))/2;E.append((c,np.ptp(o['V'],0).max()/2))
        for o in TA.OB:
            if not re.match('globo|parpado|aroOj|aroG|pest|iris|pup|ceja|brilloO|lagrim',o['n']): continue
            V=o['V'];m=V.mean(0)
            for c,r in E:
                if np.linalg.norm(m-c)<r*2.2 and np.sign(m[0]+1e-9)*np.sign(c[0]+1e-9)>=0: o['V']=c+(V-c)*ko+[np.sign(round(c[0],3))*r*(ko-1)*.42,-r*(ko-1)*.30,r*(ko-1)*.18];break
    W1=lambda b:(lambda z:(z.__setitem__(B.index(b),1.),z)[1])(np.zeros(len(B)))
    for o in TA.OB:
        V=o['V'];w=np.zeros((len(V),len(B)))
        if o['wc'] is not None:
            f=np.array([1 if o['wc'][i] else 0 for i in range(len(V))],bool);R={}
            for i in np.flatnonzero(f):
                for cd,j,k in o['wc'][i]:
                    r=R.setdefault(cd,raiz(cd));w[i,B.index(r)]+=k
            if (~f).any(): w[~f]=(np.asarray(o['w'])[~f] if o['w'] is not None else TA.pw(V[~f]))
            s=w.sum(1,keepdims=True);w/=np.where(s>0,s,1)
        else: w=np.asarray(o['w'],float) if o['w'] is not None else TA.pw(V)
        o['V']=mueve(V,w)
    for n,c in TA.CADS.items(): r=raiz(n);k=float(kc.mean()) if B.index(r) in hd else 1.;c['pts']=mueve(c['pts'],np.tile(W1(r),(len(c['pts']),1)));c['r']*=k
    if 'gestos' in TA.X:
        for k in TA.X['gestos']: TA.X['gestos'][k]=mueve(np.array([TA.X['gestos'][k]]),W1('head')[None])[0].tolist()
    for b,(a,t,p) in list(HU.items()):
        ps=np.array([a,t],float);w=np.zeros((2,len(B)));w[:,B.index(b)]=1
        if b.startswith(('neck','spine','root','pelvis','clavicle','shoulder')): continue
        q_=mueve(ps,w);HU[b]=(q_[0],q_[1],p)
