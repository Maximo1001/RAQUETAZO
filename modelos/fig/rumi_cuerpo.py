from cuerpo import *
def suave(t): t=np.clip(t,0,1);return t*t*(3-2*t)
def bulto(P,c,r,s,mask=None,p=1.):
    """escala anisótropa s alrededor de c con caída suave de radio r (elipse)"""
    d=np.linalg.norm((P-c)/np.array(r),axis=1);w=suave(1-d)**p
    if mask is not None: w=w*mask
    return P+(P-c)*(np.array(s)-1)*w[:,None]
def mueve(P,c,r,v,p=1.):
    d=np.linalg.norm((P-c)/np.array(r),axis=1);w=suave(1-d)**p;return P+w[:,None]*np.array(v)
def rumi():
    V,F=base()
    T=[('macrodetails/caucasian-female-young',.7),('macrodetails/asian-female-young',.3),('macrodetails/universal-female-young-averagemuscle-averageweight',.55),('macrodetails/universal-female-young-averagemuscle-minweight',.45),
       ('macrodetails/proportions/female-young-averagemuscle-averageweight-idealproportions',1),
       ('nose/nose-scale-horiz-decr',.6),('nose/nose-scale-vert-decr',.5),('nose/nose-point-up',.45),('nose/nose-hump-decr',.6),('nose/nose-nostrils-width-decr',.5),('nose/nose-curve-concave',.4),
       ('mouth/mouth-scale-horiz-decr',.35),('mouth/mouth-upperlip-volume-incr',.45),('mouth/mouth-lowerlip-volume-incr',.5),('mouth/mouth-angles-up',.55),('mouth/mouth-cupidsbow-incr',.5),
       ('chin/chin-width-decr',.5),('chin/chin-prominent-decr',.1),('neck/neck-scale-horiz-decr',.5),('neck/neck-scale-vert-incr',.35),
       ('measure/measure-waist-circ-decr',.25),('measure/measure-upperleg-height-incr',.45),('measure/measure-lowerleg-height-incr',.55),('measure/measure-shoulder-dist-decr',.25)]
    for n,k in T:
        try: target(V,n,k)
        except FileNotFoundError: print('falta',n)
    for s in 'lr':
        for n,k in [('eye-scale-incr',.7),('eye-corner2-up',.45),('eye-eyefold-up',.3),('eye-bag-decr',.5)]: target(V,f'eyes/{s}-{n}',k)
        for n,k in [('cheek-volume-decr',.15),('cheek-bones-incr',.25)]: target(V,f'cheek/{s}-{n}',k)
        for n,k in [('upperarm-muscle-decr',.0),('hand-fingers-length-incr',.25)]: target(V,f'armslegs/{s}-{n}',k) if k else 0
    P=conv(V);J={k:P[v].mean(0) for k,v in SK['joints'].items()}
    gr={};
    for g,f in F: gr.setdefault(g,set()).update(f)
    eL=P[sorted(gr['helper-l-eye'])];eR=P[sorted(gr['helper-r-eye'])];cL,cR=eL.mean(0),eR.mean(0)
    top=P[sorted(gr['body'])][:,2].max();cu=J['neck03____head'] if 'neck03____head' in J else J['head____head']
    # cabeza mas grande que lo real, desde la base del craneo
    h0=J['head____head'];w=suave((P[:,2]-(h0[2]-.035))/.06);arm=np.abs(P[:,0])<.14;w=w*arm;k=1.20;P=P+(P-h0)*(k-1)*w[:,None]
    tr=lambda c:h0+(c-h0)*k
    cL,cR=tr(cL),tr(cR);rE=np.ptp(eL[:,0])/2*k
    ojos=(cL,cR,rE)
    nz=lambda c:c
    # ojos: mas altos y mas anchos
    for c in(cL,cR):
        f=c+np.array([0,-rE*.6,0]);P=bulto(P,f,(.052,.07,.046),(1.26,1.0,1.62))
    # nariz y boca recogidas, mandibula mas fina
    X=np.zeros(3);m=(cL+cR)/2;hl=(m[2]-(h0[2]))
    bo=P[sorted(gr['joint-mouth'])].mean(0)if 'joint-mouth' in gr else m-[0,0,.08]
    na=np.array([0,m[1]-.045,(m[2]*.44+bo[2]*.56)]);P=bulto(P,na,(.030,.05,.034),(.82,.80,.86))
    j=suave((m[2]-.02-P[:,2])/.09)*suave((P[:,2]-(h0[2]-.045))/.03)*arm;P[:,0]*=1-.13*j
    me=dict(cL=cL,cR=cR,rE=rE,m=m,bo=bo,h0=h0,k=k)
    return P,F,gr,me
