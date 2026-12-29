import colorsys
caja_f=caja;_ES=('capa','capita','armino','velo','alas','murcielago','mariposa','plumasE','mochila','jetpack','caja','engranajes','bandera','cristales');QUITA_AC={**{k:_ES for k in('melisa','naftalina','garza','rahim','luz','sopo')},**{k:('antifaz','gafas','estrellas','antip','visera') for k in('cuervo','drako','cometa','polo','cardo','nono','umbra','vinilo','menguante','yoru','trufo','espina','pipa')},'bigotes':('cresta','corona','copa','antifaz','gafas'),'forte':(),'coral':_ES+('faldon',),'shishi':('capa','velo','cristales')}
_id,_k,_sk,_RA=_SK
_R=[np.array([hx(c) for c in _RA[n]]) for n in _sk['r']];CA,CB,CD_=_R
_pr=(_sk.get('p') or '').replace('!','').split();_tr=_pr[0].rstrip('*') if _pr else '';_nohum='!' in (_sk.get('p') or '')
_h=lambda r,i:'#%02x%02x%02x'%tuple(int(round(v*255)) for v in r[i])
a0_,a1_,a2_,a3_,a4_=(_h(CA,i) for i in range(5));b0_,b1_,b2_,b3_,b4_=(_h(CB,i) for i in range(5));d0_,d1_,d2_,d3_,d4_=(_h(CD_,i) for i in range(5));ORO,OROo,OROc,BLA,TIN='#f0b83a','#a8741c','#ffe08a','#fff6e8','#1c1830'
rgk=np.random.default_rng(sum(map(ord,_id))+_k)
# ---- que complementos tocan
SLOT=dict(copa='c',pirata='c',chef='c',dormir='c',corona='c',bruja='c',vaquero='c',gorra='c',papanoel='c',pillbox='c',cresta='c',laurel='c',pesca='c',platog='c',lana='c',cintan='c',flotador='w',florp='c',hojasc='c',punkc='c',cuernos='c',antenas='c2',aureola='au',antifaz='f',gafas='f',estrellas='f',antip='f',visera='f',bufanda='n',panuelo='n',gorguera='n',pajarita='n',corbata='n',medallon='n2',lei='n',gola='n',cuentas='n2',cadena='n2',capa='b',capita='b',armino='b',capelina='s2',velo='b',mochila='b',jetpack='b',caja='b',alas='b',murcielago='b',mariposa='b',engranajes='b',bandera='b',plumasE='b',cristales='b',caparazon='b',coraza='p',pectoral='p',solapas='p',emblemaP='p',botonadura='p',delantal='w2',banda='p2',toga='p2',medallas='p3',dorsal='p3',hombreras='s',charreteras='s',pinchos='s',cristalH='s',faldon='w2',faja='w',cinturonG='w',campeon='w',obi='w',brazales='a',munequeras='a',vendasB='a',neones='a',grebas='l',cascabeles='l')
OUT=dict(chef=('',['chef','delantal','panuelo']),pirata=('rayasH',['pirata','banda','cinturonG','faldon']),pijama=('rayasV',['dormir','bufanda']),gala=('brillos',['velo','medallon','faldon','brazales']),circo=('rombos',['gorguera','munequeras','faja']),cyber=('circuito',['visera','neones','cadena']),abrigo=('espiga',['bufanda','capelina']),realeza=('',['corona','armino','medallon','faja']),pop=('estrellasP',['estrellas','munequeras','cinturonG']),diosa=('degradado',['velo','brazales','laurel','medallon']),mono=('',['cinturonG','antip','munequeras','panuelo']),jersey=('greca',['bufanda','lana']),ninja=('',['cintan','bufanda','vendasB','faja']),kimono=('florP',['obi','florp','capita']),toga=('cenefa',['toga','laurel','brazales']),pescador=('cuadros',['pesca','panuelo','cinturonG']),hoplita=('',['cresta','coraza','hombreras','capa','grebas']),forajido=('',['vaquero','panuelo','cinturonG','banda']),navidad=('copos',['papanoel','bufanda','cascabeles']),esmoquin=('',['pajarita','solapas','faldon','faja']),heroe=('',['capa','emblemaP','brazales','cinturonG']),hanfu=('olas',['obi','velo','cuentas']),monje=('',['toga','cuentas','vendasB']),deporte=('franja',['visera','munequeras','dorsal']),militar=('',['platog','charreteras','botonadura','banda','medallas']),punk=('cuadros',['pinchos','cadena','munequeras','punkc']),luchador=('',['campeon','antifaz','capita','munequeras']),repartidor=('franja',['gorra','caja','dorsal']),playa=('florP',['gafas','lei']),espectro=('jiron',['velo','cadena','brazales']),astro=('',['jetpack','antenas','neones','cinturonG']),oficina=('diplo',['corbata','gafas','solapas']),exo=('',['coraza','hombreras','brazales','grebas','neones']),druida=('hojasP',['hojasc','capa','cuentas']),mago=('estrellasP',['capa','cuentas','faja']),aviador=('',['antip','bufanda','capelina']),steam=('',['engranajes','antip','cinturonG']),callejero=('camuf',['gorra','cadena','mochila']),azteca=('greca',['plumasE','pectoral','brazales']),vaquero=('cuadros',['vaquero','panuelo','cinturonG']),cristal=('facetas',['cristales','cristalH']),botones=('',['pillbox','botonadura','charreteras']),juez=('',['gola','gorra','medallas']),neopreno=('franja',['medallon','neones']),bruja=('',['bruja','capa','cuentas']))
_MX=dict(vikingo='cuernos',escafandra='antenas',conejo='antenas',gato='antenas',cola='faja',diablo='cuernos',estrellas='estrellas');_pat,_ac=OUT.get(_tr,('',[]));LAC=[];_us=set()
for _n in [*(x for x in _pr[1:] ),*(_sk.get('x') or []),*_ac]:
    _n=_MX.get(_n,_n)
    if _n not in SLOT or SLOT[_n] in _us or _n in QUITA_AC.get(_id,()): continue
    LAC.append(_n);_us.add(SLOT[_n])
if not _pr and not _pat: _pat=['rombos','franja','estrellasP','greca','olas','florP'][sum(map(ord,_id))%6];LAC+=[n for n in (['bufanda','munequeras','faja'] if _k==0 else ['capita','medallon','brazales','faja']) if SLOT[n] not in _us]
# ---- fuera lo que estorba
_zc=lambda o:(o['V'][:,2]-O[2])/HC
def _hueso(o):
    if o['w'] is None and o['wc'] is not None: q=[k[0][0] for k in o['wc'] if k];return CADS[q[0]]['padre'] if q else 'spine01'
    w=o['w'] if o['w'] is not None else pw(o['V']);return B[int(w.sum(0).argmax())]
for o in OB: o['_b']=_hueso(o)
def _fuera(fn):
    OB[:]=[o for o in OB if not fn(o)]
_cab=lambda o:o['_b']=='head' and o['m'] not in('cara','piel','pelo')
if any(SLOT[n]=='c' for n in LAC): _fuera(lambda o:_cab(o) and _zc(o).max()>.80 and np.median(_zc(o))>.52 and not re.match('ojo|globo|parp|iris|pup|ceja|cuern|oreja|antena|capsula|monitor',o['n']))
if any(SLOT[n]=='c' for n in LAC): _fuera(lambda o:re.search('ventanil|cristalV|faroM|laton|manguera|viser|escarap|barboq|barbo$|ascuaB|penach|pompon|gorro|sombr|chaco',o['n']))
if any(SLOT[n]=='f' for n in LAC): _fuera(lambda o:_cab(o) and re.search('gafa|antip|lente|antifaz|monoc|visor',o['n'],re.I))
if any(SLOT[n]=='b' for n in LAC): _fuera(lambda o:re.match('capa|capita|mochil|bombon|ala[LRPIM]?[_0-9]|manto',o['n']))
if any(SLOT[n]=='n' for n in LAC): _fuera(lambda o:re.search('bufan|panue|corbat|pajar|gorgu',o['n']))
# ---- repintado por familias de color, conservando la luz de cada vertice
_no=lambda o:o['m'] in('cara','piel','pelo') or o['uv'] is not None or re.match('ojo|globo|parp|iris|pup|ceja|dient|leng|craneo|mand|cuern|garr|pico|hocic|morro|oreja|colaA|cola\\b|una|bigot',o['n']) or o['C'] is None
def _hls(c): m,n=c.max(1),c.min(1);l=(m+n)/2;d=m-n;s=np.where(d<1e-6,0,d/np.where(l>.5,2-m-n+1e-9,m+n+1e-9));r,g_,b=c.T;h=np.where(m==r,((g_-b)/(d+1e-9))%6,np.where(m==g_,(b-r)/(d+1e-9)+2,(r-g_)/(d+1e-9)+4))/6;return h,l,s
_T=[o for o in OB if not _no(o)];_hist=np.zeros(24)
for o in _T:
    if o['m'] in('metal','luz'): continue
    h_,l_,s_=_hls(o['C']);ok=(s_>.16)&(l_>.09)&(l_<.95);_hist+=np.bincount((h_[ok]*24).astype(int)%24,minlength=24)/max(1,len(h_))*np.ptp(o['V'],0).prod()**.4
_fa=np.full(24,2);_hh=_hist.copy()
for f in range(2):
    m=int(_hh.argmax())
    if _hh[m]<=0: break
    for d in range(-2,3):
        q=(m+d)%24
        if _fa[q]==2 and _hh[q]>=0: _fa[q]=f;_hh[q]=-1
def rampa(R,t): t=np.clip(t,0,1)*4;i=np.minimum(3,np.floor(t)).astype(int);return R[i]+(R[i+1]-R[i])*(t-i)[:,None]
def _est(V):
    """estampado: 0 deja el color, 1 cambia a la segunda familia, 2 al detalle"""
    x,y,z=V.T;a=np.arctan2(x,-(y-cw0));p=_pat;n=np.zeros(len(V));u=a*.13
    if p=='rayasH': n=((z*22)%1<.42)*1.
    elif p=='rayasV': n=((u*46)%1<.40)*1.
    elif p=='diplo': n=((u*60)%1<.13)*1.
    elif p=='cuadros': n=(((z*18)%1<.45)*1.+((u*24)%1<.45)*1.);n=np.where(n==2,2,n)
    elif p=='rombos': n=(np.abs(((u*13)%1)-.5)+np.abs(((z*8)%1)-.5)<.42)*1.;n=np.where((np.abs(((u*13)%1)-.5)+np.abs(((z*8)%1)-.5)<.12),2,n)
    elif p=='greca': q=(z-Z(.15))/(Z(1.05)-Z(.15));zz_=np.abs(((u*16)%1)-.5)*.10;n=((np.abs(q-.62-zz_)<.055)|(np.abs(q-.30+zz_)<.045))*1.+(np.abs(q-.46)<.03)*2.
    elif p=='cenefa': q=(z-Z(-.3))/(Z(1.05)-Z(-.3));n=((q<.10)|(np.abs(q-.93)<.05))*1.+((q>.12)&(q<.15))*2.
    elif p=='franja': n=(np.abs(z+x*.55-Z(.60))<.045)*1.+((np.abs(z+x*.55-Z(.60))>.055)&(np.abs(z+x*.55-Z(.60))<.072))*2.
    elif p=='degradado': n=np.clip((Z(.5)-z)/.35,0,1)
    elif p=='camuf': q=ruido3(V,9,3);n=(q>.12)*1.+(q<-.22)*2.
    elif p=='olas': n=((z*15+.35*np.sin(u*70))%1<.34)*1.
    elif p=='espiga': n=(((z*34+np.abs(((u*20)%1)-.5)*3)%1)<.40)*.55
    elif p=='facetas': n=np.round(np.clip(ruido3(np.round(V*14)/14,7,2)*2.4+.4,0,2))
    elif p in('florP','estrellasP','copos','hojasP','brillos','circuito','jiron'): pass
    return n
def _repinta(C,V,m,dib):
    h_,l_,s_=_hls(C);L=C@np.array([.30,.50,.20]);t=np.clip((L-.05)/.88,0,1);f=np.where(s_<.16,np.where(L>.55,1,0),_fa[(h_*24).astype(int)%24])
    if m=='metal': return np.where((s_>.25)[:,None],rampa(CD_,t),C)
    if m=='luz': return rampa(CD_,np.clip(t*.5+.55,0,1))
    out=np.where((f==0)[:,None],rampa(CA,t),np.where((f==1)[:,None],rampa(CB,np.clip(t,.0,1)),rampa(CD_,t)))
    if dib is not None: w=np.clip(dib,0,1)[:,None];o2=np.where((f==1)[:,None],rampa(CA,np.clip(t*.8,.15,1)),rampa(CB,np.clip(t+.18,0,1)));o3=rampa(CD_,np.clip(t+.12,0,1));out=np.where((dib>1.5)[:,None],o3,out*(1-w)+o2*w)
    return out
for o in _T: o['C']=_repinta(o['C'],o['V'],o['m'],_est(o['V']) if _pat and o['m']=='tela' and not o['_b'].startswith(('head','foot','finger','wrist')) and len(o['V'])>120 and np.ptp(o['V'],0).max()>.16 else None)
# ---- contorno real del cuerpo vestido
_iB={k:[i for i,b in enumerate(B) if k(b)] for k in (lambda b:any(t in b for t in('upperarm','lowerarm','wrist','finger','metacarpal','shoulder01')),)};_ia=list(_iB.values())[0];_Q=[]
for o in OB:
    if o.get('_b')=='head' or o['m']=='cara' or (o['wc'] is not None and re.match('capa|bufan|co\d|cola|cinta|mg|manga|bigo',o['n'])): continue
    V=o['V'][np.isfinite(o['V']).all(1)];w=pw(V)[:,_ia].sum(1) if o['w'] is None or 1 else 0;s=(w<.42)&(V[:,2]>Z(-.45))&(V[:,2]<O[2]+.02);_Q.append(V[s])
_Q=np.concatenate(_Q) if _Q else TP;_qh=[o['V'][np.isfinite(o['V']).all(1)] for o in OB if o['m']=='pelo' and (o.get('_b')=='head' or o['wc'] is not None)];_qh=np.concatenate(_qh+[np.zeros((0,3))]);_qh=_qh[(_qh[:,2]<O[2]+.02)&(_qh[:,1]>cw0+.03)];_QE=np.concatenate([_Q,_qh]);_angE=np.arctan2(_QE[:,0],-(_QE[:,1]-cw0));_radE=np.hypot(_QE[:,0],_QE[:,1]-cw0);_ang=np.arctan2(_Q[:,0],-(_Q[:,1]-cw0));_rad=np.hypot(_Q[:,0],_Q[:,1]-cw0);_CC={}
def con(z,dz=.020):
    """contorno exterior a la altura z (metros): f(angulo)->radio"""
    k=round(z,3)
    if k not in _CC:
        s=np.abs(_Q[:,2]-z)<dz;n=40;r=np.full(n,np.nan);b=((_ang[s]+PI_)/(2*PI_)*n).astype(int)%n
        for i in range(n):
            q=_rad[s][b==i]
            if len(q): r[i]=np.percentile(q,92)
        i=np.arange(n);ok=~np.isnan(r);r=np.interp(i,np.concatenate([i[ok]-n,i[ok],i[ok]+n]),np.tile(r[ok],3)) if ok.sum()>5 else np.full(n,.15);r=np.maximum(r,np.convolve(np.tile(r,3),np.ones(5)/5,'same')[n:2*n])
        for _ in range(3): r=(np.roll(r,1)+2*r+np.roll(r,-1))/4
        _CC[k]=r
    r=_CC[k];n=len(r);return lambda a:np.interp(((a+PI_)/(2*PI_)*n-.5)%n,np.arange(n+1),np.append(r,r[0]))
def conE(z,a):
    s=(np.abs(_QE[:,2]-z)<.075)&(np.abs(np.angle(np.exp(1j*(_angE-a))))<.36);r=_radE[s];c=con(z)(a);return min(c+.105,max(c,float(np.percentile(r,99.5)) if len(r)>8 else 0))
PT=lambda z,a,o=.01:(lambda r:np.array([np.sin(a)*r,cw0-np.cos(a)*r,z]))(con(z)(a)+o)
NO=lambda a:np.array([np.sin(a),-np.cos(a),0.]);ZN=bon('neck01')[2];YN=bon('neck01')[1]
_HV=(lambda q:q[np.isfinite(q).all(1)])(np.concatenate([o['V']-O for o in OB if o.get('_b')=='head' and o['m']!='luz' and not re.match('ala|colet|tren|cuern|oreja|antena|crest',o['n']) and not(_SK[0]=='pipa' and o['n']=='pelo')]+[np.zeros((1,3))]));_c=(np.abs(_HV[:,0])<.06)&(np.abs(_HV[:,1])<.09);TOP=min(float(np.percentile(_HV[_c][:,2],99.5)) if _c.any() else HC,HC*1.30)
def _en0(x,u,f=0):
    z=u*HC;xx=x*HC
    for d in(.012,.02,.035,.06):
        q=_HV[(np.abs(_HV[:,2]-z)<d)&(np.abs(_HV[:,0]-xx)<d)]
        if len(q)>3: return np.array([xx,q[:,1].min()-f,z])
    return np.array([xx,-.10-f,z])
if 'en' not in X: X['en']=_en0
def _an(z): s=(np.abs(_HV[:,2]-z)<.014);q=_HV[s];return (np.clip(np.percentile(np.abs(q[:,0]),93),.05,.17),np.clip(-np.percentile(q[:,1],5),.04,.19),np.clip(np.percentile(q[:,1],95),.04,.19)) if len(q)>8 else (.10,.11,.11)
def aroC(z,r,col,alto=None,o=.004,n=40,a0=-PI_,a1=PI_,pat=None):
    """aro cenido a la cabeza a la altura z"""
    x,f,b=_an(z);P_=np.array([[np.sin(a)*(x+o),-np.cos(a)*((f if np.cos(a)>0 else b)+o),z] for a in np.linspace(a0,a1,n)]);al=alto or r;v,fc,t,a=tubo(P_,lambda t,q:np.sqrt(1/((np.cos(q)/r)**2+(np.sin(q)/al)**2)),up=lambda q:q*[1,1,0]+[1e-6,0,0],m=8,cap=a1-a0<6.2);return (v,fc,np.array(pat(t,a,v)) if pat else col)
def tir(L,w,col,g_=.30,up=(0,0,1),n=None,m=8,pat=None): v,f,t,a=tubo(spl(np.asarray(L,float),n or len(L)*4),lambda t,q:(w(t) if callable(w) else w)*np.sqrt(1/((np.cos(q)/g_)**2+np.sin(q)**2)),up=up,m=m);return (v,f,np.array(pat(t,a,v)) if pat else col)
def aroT(z,r,alto,col,o=.010,pat=None,n=44,inc=0): L=np.array([PT(z,a,o)+[0,0,inc*np.sin(a)] for a in np.linspace(0,2*PI_,n)]);v,f,t,a=tubo(L,lambda t,q:np.sqrt(1/((np.cos(q)/r)**2+(np.sin(q)/alto)**2)),up=lambda q:(q-[0,cw0,0])*[1,1,0],m=8,cap=False);return (v,f,np.array(pat(t,a,v)) if pat else col)
estr=lambda r,k=.45,n=5:[(np.sin(i*PI_/n)*r*(1 if i%2==0 else k),np.cos(i*PI_/n)*r*(1 if i%2==0 else k)) for i in range(2*n)]
def plz(p,n_,poly,g_,col):
    """placa orientada hacia n_ con z arriba"""
    n_=nor(np.asarray(n_,float));x=nor(np.cross([0,0,1],n_));y=np.cross(n_,x);R=np.column_stack([-x,-n_,y]);R=R if np.linalg.det(R)>0 else R*[-1,1,1];v,f=placa([0,0,0],poly,g_);return (v@R.T+np.asarray(p,float),f,col)
fx=lambda G,h,n,m='tela',**k:fijo(G,h,'sk_'+n,m,**k)
cq=lambda G,n,m='tela':cab(G,'sk_'+n,m)
lado2=lambda f:[f(1,'L'),f(-1,'R')]
WA='spine05';PE_='spine01'
_rb=lambda z:max(_an(z)[0],.5*(_an(z)[1]+_an(z)[2]));_hp=np.concatenate([o['V']-O for o in OB if o.get('_b')=='head' and o['m'] in('pelo','piel','cara') and not re.match('ala|colet|tren|cuern|oreja|antena|crest',o['n']) and not(_SK[0]=='pipa' and o['n']=='pelo')]+[np.zeros((1,3))]);_hc=_hp[(np.abs(_hp[:,0])<.05)&(np.abs(_hp[:,1])<.07)];_tr0=float(np.percentile(_hc[:,2],99)) if len(_hc)>5 else HC;BZ=(_tr0-.050) if _tr0>HC*1.12 else min(TOP-.045,HC*.86);TOP=max(TOP,min(_tr0,HC*2.2)) if _tr0>HC*1.12 else TOP;UR=float(np.clip(_rb(BZ),.070 if _tr0>HC*1.12 else .095,.150));CYH=float((_an(BZ)[2]-_an(BZ)[1])/2)
def gorroT(prof,cols,inc=(0,0,0),m=26,sy=1.06): v,f=torno([0,CYH,BZ],prof,m,giro(*inc),sy=sy);t=np.repeat([p[0] for p in prof],m);return v,f,(np.array([hx(c) for c in np.repeat(cols,m)]) if isinstance(cols,list) else cols)
AX={}
_g0=dict(globals())
def ac(f): AX[f.__name__]=f;return _g0.get(f.__name__,f)
# ================= tocados
@ac
def copa():
    u=UR;G=[gorroT([(-.004,u*1.02),(.0,u*1.60),(.010,u*1.66),(.014,u*1.60),(.010,u*1.05),(.07,u*.99),(.155,u*1.08),(.165,u*1.05),(.166,.001)],a1_,(-6,7,0),30),gorroT([(.012,u*1.045),(.045,u*1.03)],b2_,(-6,7,0),30)];p=np.array([u*.80,CYH-u*.72,BZ+.045]);G+=[(*pluma1(p,[.35,-.1,1],[0,-1,0],.15,.022,d3_,pt=b4_,curva=.25),)];cq(G,'copa')
@ac
def pirata():
    u=UR;n=44;V=[];C=[]
    for i,(q,z) in enumerate(((1.0,0),(1.25,.010),(1.62,.050),(1.70,.085),(1.60,.080),(1.22,.030),(.98,.020))):
        for j in range(n): a=j/n*2*PI_;k=1+.16*np.cos(3*a+PI_);up_=.055*max(0,np.cos(3*a))*(i in(2,3,4));V.append([np.sin(a)*u*q*k,CYH-np.cos(a)*u*q*k,BZ+z+up_]);C.append(hx(ORO) if i==3 else hx(a1_) if i<3 else hx(a2_))
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(6) for j in range(n)];G=[(np.array(V),f,np.array(C)),gorroT([(.0,u*1.03),(.05,u*.98),(.10,u*.72),(.118,.001)],a1_)];p=np.array([0,CYH-u*1.50,BZ+.085]);G+=[(*elip(p,(.026,.012,.024),8,12),BLA),(*elip(p+[0,-.002,-.022],(.015,.010,.010),6,9),BLA)]+[(*elip(p+[s*.010,-.010,.001],(.0068,.005,.0075),5,8),TIN) for s in(1,-1)]+[(*tubo([p+[-s*.040,0,-.042],p+[s*.040,0,-.018]],.0050,m=6)[:2],BLA) for s in(1,-1)];G+=[pluma1(np.array([u*1.1,CYH+.02,BZ+.06]),[.35,.75,.75],[0,0,1],.24,.036,b3_,pt=d3_,curva=.35,m=9)];cq(G,'tricornio')
@ac
def chef():
    u=UR;G=[gorroT([(-.012,u*1.04),(.055,u*1.06),(.06,u*1.0)],[BLA,BLA,'#e4d4c4']),gorroT([(-.010,u*1.055),(.004,u*1.055)],b2_)]
    for i in range(9): a=i/9*2*PI_;G.append((*elip([np.sin(a)*u*.66,CYH-np.cos(a)*u*.66,BZ+.095],(.052,.052,.050),8,12),BLA if i%2 else '#f0e4d8'))
    G.append((*elip([0,CYH,BZ+.125],(.072,.075,.048),8,14),BLA));cq(G,'gorroChef')
@ac
def dormir():
    u=UR;L=[[0,CYH,BZ-.01],[0,CYH+.01,BZ+.07],[.05,CYH+.05,BZ+.13],[.12,CYH+.09,BZ+.09],[.155,CYH+.11,BZ-.01]];v,f,t,a=tubo(spl(np.array(L),26),lambda t,q:u*np.interp(t,[0,.3,.6,1],[1.06,.86,.42,.12]),up=(0,-1,0),m=22);G=[(v,f,np.where((np.floor(t*11)%2>0)[:,None],hx(a2_),hx(b3_))),gorroT([(-.030,u*1.05),(-.024,u*1.16),(.010,u*1.17),(.018,u*1.06)],b4_)];rg=np.random.default_rng(1);p=np.array([.157,CYH+.112,BZ-.035]);G+=[(*elip(p+nor(rg.normal(0,1,3))*.016,(.016,)*3,5,7),d3_ if i%2 else BLA) for i in range(18)];cq(G,'gorroDormir')
def _corona(z=.0,c=ORO,pt=9,h_=.058):
    u=UR*.96;n=pt*8;V=[];ro=[(0,1.0),(0,1.05),(.022,1.06)]
    for q,(z_,k) in enumerate([(-.004,1.0),(.0,1.06),(.018,1.05),(None,1.07),(None,1.02),(.016,.99),(-.004,.99)]):
        for j in range(n): a=j/n*2*PI_;s=np.abs(((j/8)%1)-.5)*2;zz=(.026+h_*s**1.5) if z_ is None else z_;V.append([np.sin(a)*u*k*(1+.05*(z_ is None)*s),CYH-np.cos(a)*u*k*(1+.05*(z_ is None)*s),BZ+.028+z+zz])
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(6) for j in range(n)];G=[(np.array(V),f,c)];K_=[]
    for i in range(pt): a=i/pt*2*PI_;e=np.array([np.sin(a),-np.cos(a),0]);p=np.array([0,CYH,BZ+.028+z])+e*u*1.14+[0,0,.030+h_];G.append((*elip(p,(.0085,)*3,6,9),OROc));a+=PI_/pt;e=np.array([np.sin(a),-np.cos(a),0]);K_.append((*elip(np.array([0,CYH,BZ+.040+z])+e*u*1.065,(.0085,.0085,.0105),6,9),[d3_,a3_][i%2]))
    return G,K_
@ac
def corona(): G,K_=_corona();u=UR;v,f=elip([0,CYH,BZ+.030],(u*.90,u*.92,.075),9,20);G2=[(v,f,a2_)];cq(G,'corona','metal');cq(K_,'coronaG','brillo');cq(G2,'coronaT')
@ac
def bruja():
    u=UR;v,f,t,a=tubo(spl(np.array([[0,CYH,BZ],[0,CYH,BZ+.08],[.012,CYH+.01,BZ+.16],[.050,CYH+.03,BZ+.215],[.095,CYH+.04,BZ+.205]]),24),lambda t,q:u*np.interp(t,[0,.3,.6,.85,1],[1.05,.74,.42,.20,.05])*(1+.04*np.sin(t*50)),up=(0,-1,0),m=22);G=[(v,f,a2_),gorroT([(-.004,u*1.0),(-.010,u*1.95),(.0,u*2.02),(.006,u*1.95),(.012,u*1.06)],[a1_,a1_,d2_,a2_,a2_],(-5,0,0),32),gorroT([(.008,u*1.075),(.040,u*.98)],b2_)];cq(G,'gorroBruja');cq([(*caja_f([0,CYH-u*1.05,BZ+.026],(.022,.008,.020)),ORO),(*caja_f([0,CYH-u*1.05-.004,BZ+.026],(.013,.007,.011)),b1_)],'gorroBrujaH','metal')
@ac
def vaquero():
    u=UR;n=36;V=[];C=[]
    for i,(q,z) in enumerate(((1.02,.0),(1.6,-.004),(2.05,.0),(2.10,.008),(2.0,.012),(1.5,.008),(1.04,.012),(1.0,.06),(.94,.115),(.55,.125),(.12,.100))):
        for j in range(n): a=j/n*2*PI_;k=max(0,(q-1.05));V.append([np.sin(a)*u*q*(1-.06*k),CYH-np.cos(a)*u*q*1.08,BZ+z+.055*k*np.abs(np.sin(a))**2-.018*k*np.cos(a)**2+(.016*np.cos(2*a) if i in(8,9) else 0)]);C.append(hx(d2_) if i==3 else hx(a2_) if i<8 else hx(a3_))
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(10) for j in range(n)];cq([(np.array(V),f,np.array(C)),gorroT([(.012,u*1.05),(.036,u*1.03)],b1_)],'sombreroV');cq([plz([0,CYH-u*1.13,BZ+.026],[0,-1,0],estr(.020),.006,ORO)],'sombreroVe','metal')
@ac
def gorra():
    u=UR;v,f=elip([0,CYH,BZ-.012],(u*1.04,u*1.10,.105),14,24);a=np.arctan2(v[:,0],-(v[:,1]-CYH));ok=[q for q in f if all(v[k,2]>BZ-.022 for k in q)];G=[(v,ok,np.where((np.cos(a)>.35)[:,None],hx(b3_),hx(a2_)))];n=17;V=[]
    for r_,z in((.96,0),(1.55,-.010),(1.62,-.014),(1.55,-.020),(.96,-.010)): V+=[[np.sin(q)*u*r_*1.0,CYH-np.cos(q)*u*r_*1.10,BZ-.008+z-.05*np.sin(q)**2*(r_-.9)] for q in np.linspace(-.95,.95,n)]
    G+=[(np.array(V),[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(4) for j in range(n-1)],a1_),(*elip([0,CYH,BZ+.094],(.010,.010,.007),5,8),d3_),plz([0,CYH-u*1.09,BZ+.030],[0,-1,.3],estr(.022),.006,d3_)];cq(G,'gorraS')
@ac
def papanoel():
    u=UR;L=[[0,CYH,BZ-.01],[0,CYH+.01,BZ+.08],[-.05,CYH+.04,BZ+.14],[-.12,CYH+.06,BZ+.10],[-.155,CYH+.06,BZ+.02]];v,f,t,a=tubo(spl(np.array(L),22),lambda t,q:u*np.interp(t,[0,.3,.6,1],[1.05,.84,.42,.10]),up=(0,-1,0),m=20);rg=np.random.default_rng(1);G=[(v,f,a2_)];x,f_,b_=_an(BZ)
    for i in range(26): q=i/26*2*PI_;G.append((*elip([np.sin(q)*u*1.08,CYH-np.cos(q)*u*1.13,BZ+.004+.006*(i%2)],(.024,.022,.022),6,8),BLA if i%3 else '#e8dce8'))
    G+=[(*elip(np.array([-.157,CYH+.06,BZ-.008])+nor(rg.normal(0,1,3))*.015,(.016,)*3,5,7),BLA) for i in range(16)];cq(G,'gorroNavidad')
@ac
def pillbox(): u=UR;G=[gorroT([(.012,u*.80),(.014,u*.84),(.070,u*.82),(.074,u*.78),(.075,.001)],a2_,(-8,10,0)),gorroT([(.012,u*.855),(.022,u*.855)],d3_,(-8,10,0)),gorroT([(.058,u*.845),(.068,u*.84)],d3_,(-8,10,0))];cq(G,'gorroBotones');cq([(*elip([0,CYH-u*.86,BZ+.036],(.012,.008,.012),6,10),ORO)],'gorroBotonesB','metal')
@ac
def cresta():
    u=UR;G=[aroC(BZ-.012,.008,d2_,.016,o=.006)];n=17;AC=[]
    for i in range(n): q=-1.05+i*2.3/(n-1);e=np.array([0,-np.cos(q+PI_/2)*0-np.sin(-q),np.cos(q)]);b=np.array([0,CYH+np.sin(q)*u*1.04,BZ-.012+np.cos(q)*(TOP-BZ+.018)]);AC.append(pluma1(b,e+[0,.25,0],[1,0,0],.085,.024,a2_ if i%2 else a3_,pt=d3_,curva=0,m=6))
    AC=[cierra2(AC)];cq(AC,'penacho');cq(G+[tir([[0,CYH+np.sin(q)*u*1.05,BZ-.012+np.cos(q)*(TOP-BZ+.012)] for q in np.linspace(-1.3,1.4,14)],.014,ORO,.4,(1,0,0))],'diademaH','metal')
def _hojasC(k1,k2,flores=None):
    G=[]
    for i in range(24): a=.30+i/23*(2*PI_-.60);x,f_,b_=_an(BZ-.010);e=np.array([np.sin(a),-np.cos(a),0]);p=np.array([np.sin(a)*(x+.008),-np.cos(a)*((f_ if np.cos(a)>0 else b_)+.008),BZ-.010+.010*(i%2)]);s=1 if a<PI_ else -1;G.append(pluma1(p,np.array([-np.cos(a)*s,-np.sin(a)*s,.55])+e*.35,e,.062,.020,k1 if i%2 else k2,curva=.15,m=6))
    G=[cierra2(G)]
    if flores:
        for i,a in enumerate((.55,.95,-.55,-.95,1.5,-1.5)): x,f_,b_=_an(BZ-.004);p=np.array([np.sin(a)*(x+.022),-np.cos(a)*(f_+.022),BZ-.002]);G+=flor(p,.024,flores[i%len(flores)],ORO,5,nor([np.sin(a),-np.cos(a),.4]))
    return G
@ac
def laurel(): cq(_hojasC(ORO,OROc),'laurel','metal')
@ac
def hojasc(): cq(_hojasC('#6aa84a','#8cc85a',[d3_,a3_]),'coronaHojas')
@ac
def florp(): cq([q for i,(a,z) in enumerate(((1.15,.0),(1.45,-.022),(1.30,.030))) for q in flor(np.array([np.sin(a)*(_an(BZ)[0]+.022),-np.cos(a)*(_an(BZ)[1]+.012),BZ+z]),.030-.005*(i>0),[a3_,b4_,d3_][i],ORO,5,nor([np.sin(a),-np.cos(a)*1.0,.25]))],'florPelo')
@ac
def pesca(): u=UR;cq([gorroT([(.0,u*1.03),(-.026,u*1.52),(-.022,u*1.56),(.006,u*1.05),(.055,u*.98),(.082,u*.80),(.088,.001)],[a2_,a2_,d2_,a2_,a3_,a3_,a3_],(-3,0,0),28),gorroT([(.006,u*1.07),(.026,u*1.05)],b2_,(-3,0,0),28)],'gorroPesca');cq([(*tubo([[u*.5,CYH-u*.92,BZ+.02],[u*.62,CYH-u*1.0,BZ+.045],[u*.70,CYH-u*.95,BZ+.02],[u*.62,CYH-u*.98,BZ+.010]],.0022,m=5)[:2],'#d0d8ec')],'anzuelo','metal')
@ac
def platog():
    u=UR;G=[gorroT([(-.006,u*1.05),(.034,u*1.05),(.050,u*1.42),(.062,u*1.44),(.078,u*1.20),(.084,.001)],[b2_,b2_,a2_,d3_,a2_,a2_],(-8,0,0),30)];n=15;V=[]
    for r_,z in((1.0,0),(1.38,-.016),(1.42,-.022),(1.0,-.008)): V+=[[np.sin(q)*u*r_,CYH-np.cos(q)*u*r_*1.1,BZ-.002+z-.05*np.sin(q)**2*(r_-.9)] for q in np.linspace(-.9,.9,n)]
    G.append((np.array(V),[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(3) for j in range(n-1)],TIN));cq(G,'gorraPlato');cq([plz([0,CYH-u*1.22,BZ+.048],[0,-1,.2],estr(.022),.007,ORO),tir([[np.sin(q)*u*1.07,CYH-np.cos(q)*u*1.12,BZ+.002] for q in np.linspace(-1.1,1.1,12)],.006,ORO,.7)],'gorraPlatoO','metal')
@ac
def lana():
    u=UR;v,f=elip([0,CYH,BZ-.02],(u*1.07,u*1.12,.125),16,26);ok=[q for q in f if all(v[k,2]>BZ-.022 for k in q)];z=(v[:,2]-BZ)/.10;a=np.arctan2(v[:,0],v[:,1]-CYH);C=np.where((np.abs(z-.45+.10*np.abs(((a*4)%1)-.5))<.10)[:,None],hx(b3_),np.where((np.abs(z-.72)<.05)[:,None],hx(d3_),hx(a2_)));G=[(v,ok,C)]+[(*tubo([[np.sin(q)*u*1.10,CYH-np.cos(q)*u*1.15,BZ-.030],[np.sin(q)*u*1.12,CYH-np.cos(q)*u*1.17,BZ+.010]],.0115,m=6)[:2],b2_ if i%2 else b3_) for i,q in enumerate(np.linspace(0,2*PI_,33)[:-1])];rg=np.random.default_rng(3);G+=[(*elip(np.array([0,CYH,BZ+.118])+nor(rg.normal(0,1,3))*.018,(.018,)*3,5,7),d3_ if i%2 else BLA) for i in range(20)];cq(G,'gorroLana')
@ac
def cintan():
    cq([aroC(BZ-.018,.006,a2_,.019,o=.006)],'cintaN');cq([plz([0,-_an(BZ-.018)[1]-.014,BZ-.018],[0,-1,0],[(-.038,-.014),(.038,-.014),(.038,.014),(-.038,.014)],.006,'#c8d2e6')],'cintaNp','metal');b=np.array([0,_an(BZ-.018)[2]+.010,BZ-.020])+O;[cinta(f'skn{i}_','head',[b,b+[s*.03,.07,.0],b+[s*.05,.13,-.05],b+[s*.06,.17,-.13],b+[s*.05,.19,-.22]],lambda t:.019*(1+.2*np.sin(t*5)),a3_ if i else a2_,th=.12,seg=4,punta=1.,g=4,k=5,kf=.5) for i,s in enumerate((1,-1))]
@ac
def punkc(): cq([(*tubo([[0,CYH+np.sin(q)*UR*.9,BZ-.01+np.cos(q)*(TOP-BZ)],[0,CYH+np.sin(q)*UR*1.35,BZ-.01+np.cos(q)*(TOP-BZ+.07)],[0,CYH+np.sin(q)*UR*1.6+.02,BZ+np.cos(q)*(TOP-BZ+.13)]],lambda t,a:.032*(1-t)**.7*np.sqrt(1/((np.cos(a)/.45)**2+np.sin(a)**2))+.001,up=(1,0,0),m=8)[:2],[a3_,d3_][i%2]) for i,q in enumerate(np.linspace(-.8,1.2,8))],'crestaP')
@ac
def cuernos(): lado2(lambda s,q:cq([(*tubo([[s*UR*.55,CYH-.01,BZ+.01],[s*UR*1.05,CYH-.01,BZ+.055],[s*UR*1.12,CYH-.02,BZ+.115],[s*UR*.85,CYH-.035,BZ+.165]],lambda t,a:.024*(1-t)**.75*(1+.07*np.sin(t*70))+.0012,m=10)[:2],d2_)],'cuerno'+q,'plas'))
@ac
def antenas(): lado2(lambda s,q:(cq([(*tubo([[s*.030,CYH,TOP-.02],[s*.050,CYH-.01,TOP+.06],[s*.085,CYH-.03,TOP+.105]],.0048,m=7)[:2],a2_),(*torno([s*.030,CYH,TOP-.016],[(-.01,.014),(.004,.015),(.010,.008)],12),d2_)],'antena'+q,'metal'),cq([(*elip([s*.088,CYH-.032,TOP+.112],(.018,)*3,8,12),d3_)],'antenaL'+q,'luz')))
@ac
def aureola(): z=TOP+.085;cq([(*tubo([[np.sin(a)*.105,CYH+.01-np.cos(a)*.105,z] for a in np.linspace(0,2*PI_,33)],lambda t,q:.0095,up=(0,0,1),m=8,cap=False)[:2],OROc)]+[(*tubo([[np.sin(a)*.118,CYH+.01-np.cos(a)*.118,z],[np.sin(a)*.150,CYH+.01-np.cos(a)*.150,z+.006]],lambda t,q:.006*(1-t)+.0008,m=5)[:2],d4_) for a in np.arange(12)*PI_/6],'aureola','luz')
# ================= cara
def _ojo(): return HC*.415
@ac
def antifaz():
    z=_ojo();L=[];n=25;V=[];E=[]
    for i,q in enumerate(np.linspace(-1.12,1.12,n)): 
        x=np.sin(q);w=.036+.012*np.cos(q*2.6)-.010*(abs(q)<.2)+.016*max(0,abs(q)-.75);c=.010+.014*max(0,abs(q)-.5)
        for h in(-w*.85,-w*.4,0,w*.45,w): p=sup(q*1.0,(z+h+c)/HC,False)*HC;V.append(p*np.array([1.05,1.05,1])+np.array([0,-.005,0]))
    V=np.array(V);f=[(i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1) for i in range(n-1) for j in range(4)];ho=lambda k:any(np.hypot((V[k,0]-s*HC*.165)/.030,(V[k,2]-z)/.020)<1 for s in(1,-1));f=[q for q in f if not all(ho(k) for k in q)];cq([(V,f,a2_),(V+[0,.006,0],[q[::-1] for q in f],a0_)]+[(*tubo(V[4::5],.0030,up=(0,-1,0),m=5)[:2],d3_)],'antifaz')
@ac
def gafas():
    G=[];K_=[]
    for s in(1,-1):
        c=en(s*.165,.415,.026);n=nor([s*.28,-1,0]);e1=nor(np.cross([0,0,1],n))*1.;a=np.linspace(0,2*PI_,25);R=np.outer(np.sign(np.cos(a))*np.abs(np.cos(a))**.7*.043,e1)+np.outer(np.sign(np.sin(a))*np.abs(np.sin(a))**.7*.031-.002,[0,0,1]);G.append((*tubo(c+R,.0055,up=n,m=6,cap=False)[:2],a3_));K_+=[(np.concatenate([c+R[:-1]-n*.001,[c+n*.010]]),[(i,(i+1)%24,24) for i in range(24)],TIN)];K_.append((*tubo([c+n*.012+e1*.018*1+[0,0,.014],c+n*.012+e1*.002+[0,0,-.004]],.0030,m=5)[:2],'#d8f0ff'));G.append((*tubo([c+e1*(.043 if e1[0]*s>0 else -.043),sobre(s*62,.44,.05),sobre(s*92,.46,.06)],.0045,m=5)[:2],a2_))
    G.append((*tubo([en(-.05,.43,.034),en(0,.44,.034),en(.05,.43,.034)],.005,m=6)[:2],a3_));cq(G,'gafasS','brillo');cq(K_,'gafasSL','brillo')
@ac
def estrellas():
    G=[];K_=[]
    for s in(1,-1): c=en(s*.175,.42,.030);n=nor([s*.28,-1,0]);G.append(plz(c,n,estr(.056,.55),.008,a3_));K_.append(plz(c+n*.005,n,estr(.040,.55),.006,d2_));G.append((*tubo([c+[s*.040,.004,0],sobre(s*68,.44,.06),sobre(s*94,.46,.06)],.0045,m=5)[:2],a2_))
    G.append((*tubo([en(-.05,.43,.034),en(.05,.43,.034)],.005,m=6)[:2],a3_));cq(G,'gafasE','brillo');cq(K_,'gafasEL','brillo')
@ac
def antip():
    z=min(BZ-.012,HC*.80);x,f_,b_=_an(z);G=[aroC(z,.005,b1_,.013,o=.004)];K_=[]
    for s in(1,-1): q=s*.33;p=np.array([np.sin(q)*(x+.014),-np.cos(q)*(f_+.016),z+.004]);n=nor([np.sin(q)*.9,-1,.12]);R=alinea([0,0,1],n);G+=[(*torno(p,[(-.014,.033),(-.004,.037),(.008,.036),(.013,.031)],20,R),d2_)]+[(*elip(p+R@np.array([np.cos(b)*.034,np.sin(b)*.034,.004]),.0040,5,7),d4_) for b in np.arange(6)*PI_/3];K_+=[(*torno(p,[(.006,.030),(.011,.024),(.013,.001)],18,R),'#8adcf0'),(*tubo([p+R@np.array([-.014,.012,.014]),p+R@np.array([-.004,.018,.014])],.0026,m=5)[:2],'#ffffff')]
    cq(G,'antipS','metal');cq(K_,'antipL','brillo')
@ac
def visera(): z=_ojo()+.006;cq([(lambda q:q)((lambda P_:(*tubo(np.array(P_),lambda t,a:np.sqrt(1/((np.cos(a)/.007)**2+(np.sin(a)/.022)**2)),up=lambda q:q*[1,1,0]+[0,1e-6,0],m=8)[:2],TIN))([sup(q,z/HC,False)*HC*np.array([1.10,1.10,1])+np.array([0,-.012*np.cos(q),0]) for q in np.linspace(-1.35,1.35,22)]))],'viseraS','brillo');cq([(lambda P_:(*tubo(np.array(P_),.0048,up=(0,0,1),m=6)[:2],d3_))([sup(q,z/HC,False)*HC*np.array([1.155,1.155,1])+np.array([0,-.014*np.cos(q),0]) for q in np.linspace(-1.25,1.25,22)])],'viseraL','luz')
# ================= cuello y pecho
def _zcu(): return ZN+.008
_CV=(lambda q:q[np.isfinite(q).all(1)])(np.concatenate([o['V'] for o in OB if o['_b']!='head' and o['m']!='pelo']+[np.zeros((1,3))]));_s=(np.abs(_CV[:,2]-(ZN+.020))<.018)&(np.hypot(_CV[:,0],_CV[:,1]-YN)<.19);RC=float(np.clip(np.percentile(np.hypot(_CV[_s][:,0],_CV[_s][:,1]-YN),70) if _s.sum()>10 else .07,.062,.125))
def _ani(r,z,rt,col,alto=None,n=34,inc=.30,pat=None,ce=-.004): L=np.array([[np.sin(a)*r,YN+ce-np.cos(a)*r*1.02,z-np.cos(a)*inc*r] for a in np.linspace(0,2*PI_,n)]);al=alto or rt;v,f,t,a=tubo(L,lambda t,q:np.sqrt(1/((np.cos(q)/rt)**2+(np.sin(q)/al)**2))*(1+.05*np.sin(t*60)),up=lambda q:(q-[0,YN,0])*[1,1,0],m=9,cap=False);return (v,f,np.array(pat(t,a,v)) if pat else col)
@ac
def bufanda():
    ry=lambda t,a,v:np.where((np.floor(t*16)%2>0)[:,None],hx(d2_),hx(b3_));r=RC+.012;fx([_ani(r,ZN+.012,.026,None,.030,pat=ry),_ani(r*.96,ZN+.052,.022,None,.024,pat=ry)],PE_,'bufandaS');b=np.array([r*.62,YN+r*.86,ZN+.010]);cinta('skb0_',PE_,[b,b+[.03,.08,-.06],b+[.05,.13,-.17],b+[.05,.15,-.29],b+[.04,.15,-.40]],lambda t:.036,None,th=.20,seg=4,g=5,k=5,kf=.5,nn=17) if 0 else None;rr=lambda t:.036;L=[b,b+[.03,.08,-.06],b+[.05,.13,-.17],b+[.05,.15,-.29],b+[.04,.15,-.40]];cinta('skb0_',PE_,L,.036,(lambda t,a,v:np.where((np.floor(t*10)%2>0)[:,None],hx(d2_),hx(b3_))),th=.20,seg=4,g=5,k=5,kf=.5,nn=21)
@ac
def panuelo():
    r=RC+.010;p=PT(ZN-.075,0,.012);fx([_ani(r,ZN+.012,.017,a3_ if _tr!='chef' else b2_,.020)]+[(lambda V:(V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5)],a3_ if _tr!='chef' else b2_))(np.array([[-r*.8,YN-r*.75,ZN+.002],[r*.8,YN-r*.75,ZN+.002],p+[.012,0,-.02],p+[-.012,0,-.02],p+[0,-.012,.045],p+[0,.012,.045]]))],PE_,'panueloS');fx([(*elip([np.sin(a)*(r+.016),YN-np.cos(a)*(r+.018),ZN+.012-np.cos(a)*.3*r],.0055,5,7),d4_) for a in np.linspace(-1.1,1.1,7)],PE_,'panueloP')
@ac
def gorguera():
    AC=[]
    for k,(r1,z,c) in enumerate(((RC+.085,.010,BLA),(RC+.060,.030,d3_),(RC+.045,.046,BLA))):
        n=72;V=[]
        for r,o in((RC-.002,0),(r1*.75,.0),(r1,.0)): V+=[[np.sin(a)*r,YN-np.cos(a)*r,ZN+z+(.014*np.sin(a*18))*(r-RC)/(r1-RC)-.10*(r-RC)] for a in np.arange(n)/n*2*PI_]
        V=np.array(V);f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(2) for j in range(n)];cc=np.where((np.sin(np.tile(np.arange(n)/n*2*PI_,3)*18)<0)[:,None],hx(c)*.82,hx(c));AC+=[(V,f,cc),(V-[0,0,.004],[q[::-1] for q in f],cc*.8)]
    fx(AC,PE_,'gorgueraS')
@ac
def pajarita(): p=np.array([0,YN-RC-.016,ZN-.004-.3*RC]);fx([_ani(RC+.004,ZN+.006,.005,BLA,.014),plz(p,[0,-1,.25],[(0,.004),(-.044,.024),(-.048,0),(-.044,-.024),(0,-.004),(.044,-.024),(.048,0),(.044,.024)],.014,d2_),(*elip(p+[0,-.008,0],(.010,.009,.012),6,9),d3_)],PE_,'pajaritaS')
@ac
def corbata():
    p=np.array([0,YN-RC-.012,ZN-.010-.3*RC]);G=[_ani(RC+.004,ZN+.006,.005,BLA,.015),plz(p,[0,-1,.25],[(-.016,.014),(.016,.014),(.010,-.014),(-.010,-.014)],.014,b3_)];zs=np.linspace(p[2]-.012,Z(.36),9);L=np.array([PT(z,0,.016) for z in zs]);v,f,t,a=tubo(L,lambda t,q:np.interp(t,[0,.8,.9,1],[.012,.028,.030,.002])*np.sqrt(1/((np.cos(q)/.22)**2+np.sin(q)**2)),up=(0,-1,0),m=8);G.append((v,f,np.where((((v[:,2]+v[:,0]*.8)*26)%1<.35)[:,None],hx(d3_),hx(b2_))));fx(G,PE_,'corbataS')
@ac
def gola(): fx([(lambda s:(lambda V:(V,[(0,1,2,3),(7,6,5,4),(0,3,7,4),(1,5,6,2),(2,6,7,3)],BLA))(np.array([[s*.004,YN-RC-.012,ZN+.014],[s*.050,YN-RC*.8,ZN+.018],[s*.046,PT(ZN-.10,s*.25,.020)[1],ZN-.105],[s*.006,PT(ZN-.10,0,.022)[1],ZN-.092]]+[[s*.004,YN-RC,ZN+.014],[s*.050,YN-RC*.7,ZN+.018],[s*.046,PT(ZN-.10,s*.25,.008)[1],ZN-.105],[s*.006,PT(ZN-.10,0,.010)[1],ZN-.092]])))(s) for s in(1,-1)]+[_ani(RC+.006,ZN+.012,.007,BLA,.018)],PE_,'golaS')
@ac
def lei(): fx([q for i,a in enumerate(np.linspace(0,2*PI_,17)[:-1]) for q in flor(np.array([np.sin(a)*(RC+.050),YN-np.cos(a)*(RC+.052),ZN-.010-np.cos(a)*(.050 if np.cos(a)>0 else .012)-.012])+[0,-.012*max(0,np.cos(a)),0],.030,[a3_,b3_,d3_,BLA][i%4],ORO,5,nor([np.sin(a),-np.cos(a),.55]))],PE_,'leiS')
def _coll(zb,o=.014): return np.array([[np.sin(a)*(RC+.030)*(1),YN-np.cos(a)*(RC+.03),ZN+.004] if np.cos(a)<.1 else (lambda k:PT(ZN-.03-(zb)*k**1.0,a*.42*(1-.0*k),o))(np.cos(a)) for a in np.linspace(-PI_,PI_,45)])
@ac
def medallon():
    L=_coll(.13);S_=spl(L,60);G=[(*elip(p,(.0058,.0050,.0058),5,7),ORO if i%2 else OROc) for i,p in enumerate(S_)];p=PT(ZN-.175,0,.020);R=giro(90);G+=[(*torno(p,[(-.006,.034),(.004,.037),(.009,.032),(.010,.026)],22,R),ORO)];fx(G,PE_,'medallonS','metal');fx([(*torno(p,[(.006,.026),(.013,.018),(.015,.001)],10,R),d3_)],PE_,'medallonG','brillo')
@ac
def cuentas(): S_=spl(_coll(.15),30);G=[(*elip(p,(.0135,.0125,.0135),7,10),[a2_,d2_][i%5==0]) for i,p in enumerate(S_)];p=PT(ZN-.195,0,.018);fx(G+[(*elip(p,(.018,.014,.018),7,11),d3_)]+[(*tubo([p+[x,0,-.012],p+[x*1.8,-.004,-.065]],.0035,m=5)[:2],b3_) for x in(-.008,0,.008)],PE_,'cuentasS','brillo')
@ac
def cadena():
    S_=spl(_coll(.12,.016),46);G=[]
    for i in range(45): d=S_[i+1]-S_[i];R=alinea([0,0,1],nor(d));G.append((*tubo([S_[i]+R@np.array([np.cos(q)*.0085*(i%2)+0*(i%2==0),np.cos(q)*.0085*(i%2==0),np.sin(q)*.012]) for q in np.linspace(0,2*PI_,9)],.0030,m=5,cap=False)[:2],'#d0d8ec' if _tr!='pop' else ORO))
    fx(G,PE_,'cadenaS','metal')
@ac
def solapas():
    G=[]
    for s in(1,-1): G.append((lambda P_:(np.concatenate([P_,P_-[0,-.008,0]]),[(0,1,2),(0,2,3),(0,3,4),(7,6,5),(8,7,5),(9,8,5)]+[(i,(i+1)%5+0,(i+1)%5+5,i+5) for i in range(5)],a3_ if CA[2].mean()<.35 else a1_))(np.array([PT(ZN-.02,s*.42,.020),PT(ZN-.10,s*.62,.024),PT(ZN-.13,s*.42,.026),PT(Z(.42),s*.06,.022),PT(ZN-.09,s*.18,.022)])))
    fx(G,'spine02','solapaS');fx([(*elip(PT(z,0,.018),(.009,.005,.009),6,9),d3_) for z in(Z(.40),Z(.30),Z(.20))],'spine03','botonS','metal');fx(flor(PT(ZN-.095,.52,.034),.020,d3_,ORO,5,NO(.5)),PE_,'ojal')
@ac
def emblemaP(): p=PT(Z(.80),0,.014);fx([plz(p,[0,-1,.1],[(0,.075),(.070,.045),(.055,-.040),(0,-.085),(-.055,-.040),(-.070,.045)],.010,d3_),plz(p+[0,-.006,0],[0,-1,.1],[(0,.060),(.056,.036),(.044,-.032),(0,-.068),(-.044,-.032),(-.056,.036)],.008,b2_),plz(p+[0,-.012,.0],[0,-1,.1],estr(.036),.008,d4_)],'spine02','emblemaS')
@ac
def botonadura():
    G=[]
    for i in range(5):
        z=Z(.26+.15*i);w=.42+.05*i;L=[PT(z+.018*abs(a)/w,a,.013) for a in np.linspace(-w,w,9)];G.append(tir(L,.0070,d3_,.7));G+=[(*elip(PT(z+.018,s*w,.018),(.011,.008,.011),6,9),ORO) for s in(1,-1)]
    fx(G,{'spine02':.6,'spine03':.4},'alamares','metal')
@ac
def coraza_(): pass
AX['coraza']=lambda:_cor()
def _cor():
    n=34;zs=[Z(.34),Z(.42),Z(.58),Z(.74),Z(.88),Z(.97)];V=[];C=[]
    for i,z in enumerate(zs):
        am=[1.25,1.32,1.32,1.12,.88,.62][i]
        for a in np.linspace(-am,am,n): q=.016*np.exp(-(a/.16)**2)+.016*np.exp(-((abs(a)-.42)/.24)**2)*np.exp(-((z-Z(.76))/.06)**2);V.append(PT(z,a,.018+q));C.append(hx(a3_) if abs(a)<.07 else hx(a2_) if (i in(0,5) or abs(a)>am*.94) else hx(a2_)*1.08)
    V=np.array(V);f=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(5) for j in range(n-1)];Vi=V-np.array([[*(NO(np.arctan2(v[0],-(v[1]-cw0)))*.012)] for v in V]);M_=len(V);E=np.concatenate([V[:n],V[n-1::n],V[(5*n):][::-1],V[0::n][::-1]]);G=[(V,f,np.clip(np.array(C),0,1)),(Vi,[q[::-1] for q in f],a0_),tir(np.concatenate([E,E[:1]]),.0080,d3_,.9,n=110,up=lambda q:q-[0,cw0,0],m=7)]+[(*elip(PT(Z(.86),s*.55,.034),(.008,)*3,6,8),d4_) for s in(1,-1)]
    v,f,c=une(G);w=np.zeros((len(v),len(B)));e=suave((v[:,2]-Z(.35))/(Z(.7)-Z(.35)));w[:,B.index('spine03')]=1-e;w[:,B.index('spine01')]=e;mete('sk_coraza',v,f,c,'metal',w);fx([(*elip(PT(Z(.72),0,.040),(.020,.012,.026),8,12),d3_)],'spine02','corazaG','luz')
@ac
def pectoral():
    G=[]
    for k,(o0,o1,c) in enumerate(((.012,.048,ORO),(.050,.088,a2_),(.090,.126,d3_),(.128,.160,ORO))):
        n=30
        for i in range(n):
            a=-1.5+3.0*(i+.5)/n;w=1.5/n*.88;q=lambda a,o:np.array([np.sin(a)*(RC+o),YN-np.cos(a)*(RC+o)-.0,0]);zz=lambda a,o:ZN+.004-.78*o*max(.15,np.cos(a*.8));P4=[]
            for aa,o in((a-w,o0),(a+w,o0),(a+w*1.05,o1),(a-w*1.05,o1)): p=q(aa,o);p[2]=zz(aa,o);t=PT(p[2],np.arctan2(p[0],-(p[1]-cw0)),.014);p[1]=min(p[1],t[1]) if np.cos(aa)>.2 else p[1];P4.append(p)
            P4=np.array(P4);nn=nor(np.cross(P4[1]-P4[0],P4[3]-P4[0]));nn=nn if nn@NO(a)>0 else -nn;G.append((np.concatenate([P4+nn*.007,P4-nn*.003]),[(0,1,2,3),(0,3,7,4),(1,5,6,2),(2,6,7,3),(0,4,5,1)],np.array([hx(c)]*4+[hx(c)*.6]*4)))
    fx(G,PE_,'pectoralS','brillo')
def _diag(s,w,col,borde,n='banda'):
    P_=[PT(ZN-.012,s*1.05,.012)+[0,.02,0]]+[PT(z,a*s,.016) for z,a in((ZN-.055,.62),(Z(.70),.18),(Z(.45),-.28),(Z(.22),-.78),(Z(.12),-1.35))]+[PT(z,a*s,.014) for z,a in((Z(.14),-2.1),(Z(.35),-2.8),(Z(.62),2.95),(Z(.84),2.35),(ZN-.03,1.75))];P_.append(P_[0]);L=spl(np.array(P_),54);up=lambda q:(q-[0,cw0,0])*[1,1,0]
    G=[(*tubo(L,lambda t,q:np.sqrt(1/((np.cos(q)/.006)**2+(np.sin(q)/w)**2)),up=up,m=8,cap=False)[:2],col)]
    if borde: 
        t_=np.gradient(L,axis=0);e=np.array([nor(np.cross(up(p)+1e-6,q)) for p,q in zip(L,t_)]);G+=[(*tubo(L+e*k*w+np.array([up(p)/np.linalg.norm(up(p)) for p in L])*.004,.0052,m=6,cap=False)[:2],borde) for k in(1,-1)]
    v,f,c=une(G);w_=np.zeros((len(v),len(B)));e=suave((v[:,2]-Z(.15))/(Z(.75)-Z(.15)));w_[:,B.index('spine04')]=1-e;w_[:,B.index('spine01')]=e;mete('sk_'+n,v,f,c,'tela',w_)
@ac
def banda(): _diag(1,.030,d2_,d4_);p=PT(Z(.24),-.74,.026);fx([(*torno(p,[(-.006,.026),(.004,.029),(.008,.022)],16,alinea([0,0,1],NO(-.74))),ORO)],'spine04','bandaB','metal')
@ac
def toga(): _diag(-1,.052,b3_,d3_,'toga');fx([(*torno(PT(ZN-.055,-.62,.030),[(-.006,.022),(.004,.025),(.010,.016),(.012,.001)],16,alinea([0,0,1],NO(-.62))),ORO)],PE_,'broche','metal')
@ac
def medallas(): G=[];K_=[];[(G.append(plz(PT(Z(.82),a,.018),NO(a),[(-.012,.014),(.012,.014),(.012,-.022),(-.012,-.022)],.006,c)),K_.append((*torno(PT(Z(.82)-.034,a,.022),[(-.003,.014),(.004,.013)],12,alinea([0,0,1],NO(a))),ORO))) for a,c in((.42,d2_),(.60,'#e24a4a'),(.78,'#4a8ae0'))];fx(G,PE_,'medallasC');fx(K_,PE_,'medallasO','metal')
@ac
def dorsal():
    SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'};n=str(1+sum(map(ord,_id))%98);G=[];w,h=.030,.034;sg=dict(a=((-1,1),(1,1)),b=((1,1),(1,0)),c=((1,0),(1,-1)),d=((-1,-1),(1,-1)),e=((-1,0),(-1,-1)),f=((-1,1),(-1,0)),g=((-1,0),(1,0)))
    for k,ch in enumerate(n):
        cx=(k-(len(n)-1)/2)*.082
        for q in SEG[ch]:
            (x0,y0),(x1,y1)=sg[q];P_=[]
            for t in np.linspace(0,1,5): X_=cx+(x0+(x1-x0)*t)*w;z=Z(.66)+(y0+(y1-y0)*t)*h;a=PI_-X_/con(z)(PI_);P_.append(PT(z,a if a<PI_ else a-2*PI_,.010))
            G.append(tir(P_,.0095,d4_ if CA[2].mean()<.6 else a0_,.5,up=(0,1,0)))
    fx(G,'spine02','dorsalS')
# ================= hombros y espalda
@ac
def hombreras(): hombr2(a2_,d3_,r=max(.080,.088),n=3,dz=.030,rem=d4_)
@ac
def charreteras():
    for s,q in((1,'L'),(-1,'R')):
        p=bon('upperarm01.'+q)+[s*.012,0,.062];fx([(*torno(p,[(-.010,.050),(-.004,.056),(.004,.054),(.010,.036),(.012,.001)],20,giro(0,s*14)),ORO)]+[(*tubo([p+[np.sin(b)*.050,np.cos(b)*.050,-.006-s*np.sin(b)*.012],p+[np.sin(b)*.058,np.cos(b)*.058,-.052-s*np.sin(b)*.012]],.0058,m=6)[:2],ORO if i%2 else OROc) for i,b in enumerate(np.linspace(0,2*PI_,23)[:-1])],{'upperarm01.'+q:1},'charret'+q,'metal')
@ac
def pinchos():
    for s,q in((1,'L'),(-1,'R')):
        p=bon('upperarm01.'+q)+[s*.010,0,.030];G=[];v,f=elip(p,(.072,.078,.062),8,16,giro(0,s*30),0,.5);G.append((v,f,a1_))
        for i,b in enumerate((-.9,-.3,.3,.9)):
            for j,e in enumerate((.25,.85)): d=nor([s*(.35+e*.6),np.sin(b)*.8,1-e*.55]);o=p+d*np.array([.070,.076,.060]);G.append((*torno(o,[(-.006,.014),(.0,.013),(.040,.001)],9,alinea([0,0,1],d)),'#d8e0f0'))
        fx(G,{'upperarm01.'+q:1},'pinchos'+q,'metal')
@ac
def cristalH():
    for s,q in((1,'L'),(-1,'R')): p=bon('upperarm01.'+q)+[s*.010,0,.040];fx([(*torno(p+[x*s,y,0],[(-.03,r),(l*.55,r*1.05),(l,.001)],6,alinea([0,0,1],nor([s*(.5+x*5),y*6,1]))),c) for x,y,l,r,c in((0,0,.13,.026,d3_),(.035,.02,.10,.020,d4_),(.030,-.03,.08,.018,d2_),(-.02,.03,.07,.016,d4_))],{'upperarm01.'+q:1},'cristalH'+q,'brillo')
def _capa(largo,col,forro,borde=None,ang=(112,248),vuelo=.12,n='skcapa',nc=6,seg=4,pat=None,filas=None,dient=0):
    p0=pat;pat=lambda t,a,v:np.broadcast_to(p0(t,a,v),(len(v),3))*(1-(.20*np.clip(np.sin(a*15+.8*np.sin(t*4))*1.6-.35,0,1)*np.clip(t*3,0,1)))[:,None]
    _re={};zt=ZN+.004;sh=abs(bon('upperarm01.L')[0])
    def rec(a,t):
        z=zt-largo*t;e=NO(a);r0=np.array([np.sin(a)*(sh+.020),YN+.012-np.cos(a)*(RC+.035),zt]);zz=max(z,Z(-.25));rE=_re.setdefault((round(zz,3),round(float(a),3)),None) or conE(zz,a);_re[(round(zz,3),round(float(a),3))]=rE;p=np.array([np.sin(a)*(rE+.027),cw0-np.cos(a)*(rE+.027),z]);k=suave(t*4.6);return r0*(1-k)*[1,1,0]+p*[1,1,0]*k+[0,0,z]+e*(.010+vuelo*t)
    panel(n,PE_,None,None,col,ang,nc=nc,seg=seg,rec=rec,c=2|32|64,k=6,kf=.5,g=7,d=.90,r=.03,filas=filas or seg*3+1,forro=forro,pat=pat,dient=dient)
@ac
def capa(): _capa(.92 if _tr!='hoplita' else .80,a2_ if _tr not in('hoplita',) else b2_,a0_,pat=lambda t,a,v:np.where((t>.90)[:,None],hx(d3_),np.where(((t>.80)&(t<.84))[:,None],hx(d2_),hx(a2_ if _tr!='hoplita' else b2_))));_broche()
def _broche(): fx([(*torno(np.array([s*(RC+.020),YN-RC*.55,ZN-.012]),[(-.006,.018),(.004,.020),(.009,.014),(.010,.001)],14,alinea([0,0,1],nor([s*.5,-1,.3]))),ORO) for s in(1,-1)]+[tir([[s*(RC+.018),YN-RC*.62,ZN-.012] if abs(s)==1 else PT(ZN-.045,0,.018) for s in(1,0,-1)],.0045,ORO,1.)],PE_,'brocheC','metal')
@ac
def capita(): _capa(.46,b2_,b0_,vuelo=.13,nc=6,seg=2,pat=lambda t,a,v:np.where((t>.86)[:,None],hx(d3_),hx(b2_)),filas=7,ang=(100,260));_broche()
@ac
def velo(): _capa(.86,b3_,b2_,vuelo=.16,nc=6,seg=4,ang=(120,240),pat=lambda t,a,v:mix(hx(b3_)[None],hx(a3_)[None],np.clip(t*1.1,0,1)),dient=0 if _tr!='espectro' else .05);_broche()
@ac
def armino():
    _capa(1.0,a2_,b2_,vuelo=.14,nc=7,seg=4,pat=lambda t,a,v:np.where((t>.88)[:,None],np.where((np.sin(a*26)*np.sin(t*90)>.72)[:,None],hx(TIN),hx(BLA)),np.where((np.sin(a*16)*np.sin(t*34)>.80)[:,None],hx(ORO),hx(a2_))),filas=15);G=[]
    for c_ in range(2):
        for i in range(24): a=.42+i/23*(2*PI_-.84);r=RC+.030+.028*c_;p=np.array([np.sin(a)*(r+.012),YN-np.cos(a)*r,ZN+.012-.026*c_]);G.append((*elip(p,(.027,.025,.022),6,9),TIN if (i*3+c_)%7==0 else BLA if (i+c_)%2 else '#efe4e8'))
    fx(G,PE_,'arminoC');_broche()
@ac
def capelina():
    n=40;V=[];C=[];sh=abs(bon('upperarm01.L')[0])
    for i,t in enumerate(np.linspace(0,1,7)):
        for a in np.arange(n)/n*2*PI_: r0=RC+.012;z=ZN+.006-t*.135-.02*t*abs(np.sin(a));rx=r0+(sh+.065-r0)*t**.7;ry=r0+(.150-r0)*t**.7;p=np.array([np.sin(a)*rx,YN*(1-t*.5)+cw0*t*.5-np.cos(a)*ry,z]);q=PT(max(z,Z(.6)),np.arctan2(p[0],-(p[1]-cw0)),.022);p[1]=(min if np.cos(a)>0 else max)(p[1],q[1]) if abs(np.cos(a))>.3 and t>.3 else p[1];V.append(p);C.append(hx(d3_) if i>=6 else hx(a2_) if i>1 else hx(a3_))
    V=np.array(V);f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(6) for j in range(n)];w=pw(V)*.35;w[:,B.index(PE_)]+=.65;G=(np.concatenate([V,V-[0,0,.007]]),f+[tuple(k+len(V) for k in q[::-1]) for q in f],np.concatenate([np.array(C),np.array(C)*.6]));mete('sk_capelina',*G,'tela',np.concatenate([w,w]));fx([(*elip([0,YN-RC-.022,ZN-.006],(.014,.009,.014),7,10),ORO)],PE_,'capelinaB','metal')
def _esp(o=.0): z=Z(.68);p=PT(z,PI_,o);return p
@ac
def mochila():
    p=_esp(.066);G=[(*caja_f(p,(.095,.058,.120),None,.35),a2_),(*caja_f(p+[0,.052,-.045],(.068,.022,.048),None,.4),b2_),(*caja_f(p+[0,.010,.112],(.098,.062,.026),None,.5),b2_),tir([p+[-.12,0,.155],p+[.12,0,.155]],.040,d2_,1.)]+[(*caja_f(p+[s*.040,.062,.086],(.010,.008,.030)),d3_) for s in(1,-1)];fx(G,PE_,'mochilaS')
    for s in(1,-1): fx([tir([PT(Z(.88),s*2.6,.020),[s*(RC+.045),YN,ZN+.004],PT(Z(.84),s*.62,.016),PT(Z(.56),s*.95,.016),PT(Z(.48),s*2.3,.022)],.015,b1_,.35,up=lambda q:(q-[0,cw0,0])*[1,1,0]+[0,0,.01],n=26)],PE_,'tirante')
@ac
def jetpack():
    p=_esp(.062);G=[(*caja_f(p,(.045,.040,.090),None,.3),b2_)];K_=[]
    for s in(1,-1): c=p+[s*.066,0,0];G+=[(*torno(c,[(-.13,.030),(-.10,.050),(.07,.052),(.10,.040),(.13,.016),(.135,.001)],18),a2_),(*torno(c,[(-.06,.054),(-.05,.056),(-.035,.054)],18),d3_),(*torno(c,[(.04,.054),(.05,.055),(.06,.053)],18),d3_),(*torno(c-[0,0,.13],[(-.030,.042),(-.028,.046),(.002,.030)],18),'#6a6488'),plz(c+[s*.052,.01,-.04],[0,-1,0],[(0,.05),(s*.060,-.03),(s*.055,-.06),(0,-.045)],.010,d2_)];K_+=[(*tubo([c-[0,0,.15],c-[0,0,.20],c-[0,0,.27]],lambda t,q:.034*(1-t)**.8+.001,m=9)[:2],'#ffb030'),(*tubo([c-[0,0,.15],c-[0,0,.22]],lambda t,q:.018*(1-t)+.001,m=8)[:2],'#fff4b0')]
    fx(G,PE_,'jetpackS','metal');fx(K_,PE_,'jetpackF','luz')
@ac
def caja(): p=_esp(.100);fx([(*caja_f(p,(.115,.090,.115),None,.12),b3_),(*caja_f(p+[0,0,.118],(.120,.095,.014),None,.3),a2_),(*caja_f(p+[0,.092,.0],(.050,.006,.050),None,.2),d3_),(*caja_f(p+[0,0,-.02],(.118,.093,.012),None,.2),a3_)],PE_,'cajaS')
def _alaP(cs,g_=1.):
    for s,q in((1,'L'),(-1,'R')):
        b=PT(Z(.80),s*2.75,.020);G=[];J=[b,b+[s*.10,.06,.13],b+[s*.27,.09,.15],b+[s*.40,.10,.06]];S_=spl(np.array(J),16)
        for c_,(n,l0,w,k) in enumerate(((13,.36,.032,cs[0]),(11,.23,.028,cs[1]),(10,.13,.024,cs[2]))):
            for i in range(n): t=i/(n-1);p=S_[int(1+t*13)];d=nor([s*(.10+1.0*t**1.5),.05,-1+1.0*t**2]);G.append(pluma1(p+[0,.010*(2-c_)-.016*c_*0,0],d,[0,1,.1],l0*g_*(.62+.5*np.sin(t*2.4)),w,k[i%2],pt=k[2],curva=.10,m=8))
        G=[cierra2(G),tir(J,lambda t:.024*(1.1-.7*t),cs[2][0],.8,n=16)];fx(G,PE_,'alaS'+q,'pelo')
@ac
def alas(): _alaP(((a3_,a4_,d3_),(b3_,b4_,d3_),(d3_,d4_,a3_)))
@ac
def plumasE():
    G=[];c=_esp(.026)+[0,0,.02]
    for r_,(n,l,k) in enumerate(((17,.42,(a2_,b2_)),(15,.30,(d3_,a3_)),(13,.18,(b3_,d2_)))):
        for i in range(n): a=-1.75+3.5*i/(n-1);d=nor([np.sin(a),.12,np.cos(a)]);G.append(pluma1(c+[0,.022*(2-r_)-.0,0]+d*.03,d,[0,-1,.0],l*(1-.12*abs(a)/1.75),.034-.004*r_,k[i%2],pt=ORO if r_==0 else BLA,curva=.05,m=8))
    fx([cierra2(G)],PE_,'plumasS','pelo');fx([(*torno(c+[0,.030,0],[(-.012,.052),(.0,.058),(.012,.046),(.016,.02),(.018,.001)],20,giro(-90)),ORO)],PE_,'plumasB','metal')
def _tela_ala(P_,cols,n,mat='tela'):
    """ala de membrana: varillas desde la raiz y tela entre ellas"""
    for s,q in((1,'L'),(-1,'R')):
        b=PT(Z(.78),s*2.8,.022);S_=[];G=[]
        for (x,z,y) in P_: S_.append(spl([b,b+np.array([s*x*.5,y*.7,z*.5+.03]),b+np.array([s*x,y,z])],9));G.append((*tubo(S_[-1],lambda t,q_:.0085*(1.1-t),m=7)[:2],cols[1]))
        for i in range(len(S_)-1):
            V=[];C=[]
            for u in np.linspace(0,1,7):
                for j in range(9): t=j/8;p=S_[i][j]*(1-u)+S_[i+1][j]*u;p=p+(b-p)*(.20*np.sin(PI_*u)*t**2);V.append(p);C.append(hx(cols[2]) if t>.93 else mix(hx(cols[3])[None],hx(cols[0])[None],[t])[0])
            V=np.array(V);f=[(k*9+j,k*9+j+1,(k+1)*9+j+1,(k+1)*9+j) for k in range(6) for j in range(8)];G+=[(V+[0,.002,0],f,np.array(C)),(V-[0,.002,0],[q_[::-1] for q_ in f],np.array(C)*.85)]
        fx(G,PE_,n+q,mat)
@ac
def murcielago(): _tela_ala([(.20,.30,.10),(.46,.24,.12),(.50,.02,.12),(.36,-.18,.10),(.14,-.24,.06)],(a2_,a0_,d3_,a1_),'alaM')
@ac
def mariposa():
    _tela_ala([(.12,.36,.08),(.32,.40,.10),(.48,.26,.12),(.42,.06,.12),(.14,.0,.08)],(a3_,a1_,b4_,a2_),'alaMa');_tela_ala([(.16,.0,.08),(.36,-.06,.10),(.34,-.24,.10),(.16,-.32,.08),(.05,-.20,.05)],(b3_,a1_,d3_,b2_),'alaMb')
    for s,q in((1,'L'),(-1,'R')): b=PT(Z(.78),s*2.8,.022);fx([(*elip(b+[s*x,y+g_*.010,z],(r,.004,r),6,14),c) for g_ in(1,-1) for x,z,y,r,c in((.34,.22,.105,.042,d3_),(.34,.22,.108,.024,a0_),(.25,-.13,.095,.034,d3_),(.25,-.13,.098,.018,a0_))],PE_,'ocelo'+q)
@ac
def engranajes():
    p=_esp(.020);R=giro(-90) if 0 else alinea([0,0,1],[0,1.,0]);fx([*engr(p+[.035,.020,.05],.090,14,R,d2_,d1_,g=.012),*engr(p+[-.075,.032,-.045],.064,11,R,ORO,OROo,g=.011),*engr(p+[.060,.040,-.085],.046,9,R,b3_,b1_,g=.010)],PE_,'engranajesS','metal')
@ac
def bandera():
    p=_esp(.030);b=p+[.06,0,-.10];fx([(*tubo([b,b+[.03,.05,.80]],.0085,m=8)[:2],'#7a4a2c'),(*elip(b+[.03,.05,.815],.018,7,10),ORO)],PE_,'mastil','plas');cinta('skbd_',PE_,[b+[.028,.046,.70],b+[.10,.12,.69],b+[.16,.22,.68],b+[.20,.34,.67]],.095,lambda t,a,v:np.where((np.floor((v[:,2]-b[2]-.70)*18)%2>0)[:,None],hx(a2_),hx(b3_)),th=.05,seg=4,g=1.5,k=5,kf=.4,nn=13,up=(1,-.6,0))
@ac
def cristales(): p=_esp(.0);fx([(*torno(p+[x,.0,z],[(-.02,r*.8),(l*.2,r),(l*.7,r*.85),(l,.001)],6,alinea([0,0,1],nor([x*4.2,.62,.35+z*5]))),c) for x,z,l,r,c in((0,.08,.30,.045,d3_),(.075,.03,.24,.038,d4_),(-.075,.03,.24,.038,d2_),(.060,-.08,.17,.032,d3_),(-.060,-.08,.17,.032,d4_),(.02,-.02,.18,.030,d4_),(-.10,.10,.15,.026,d4_),(.10,.10,.15,.026,d3_))],PE_,'cristalesS','brillo')
@ac
def caparazon(): p=_esp(.010);fx([(*elip(p,(.150,.085,.190),12,18,None),a2_)]+[(*torno(p+[x,.070-abs(x)*.25-abs(z)*.12,z],[(-.01,.050),(.010,.044),(.016,.001)],6,giro(-90)),b3_) for x,z in((0,.10),(0,0),(0,-.10),(.075,.05),(-.075,.05),(.075,-.05),(-.075,-.05))],PE_,'caparazonS','plas')
# ================= cintura y miembros
ZW=Z(.12)
@ac
def faja():
    fx([aroT(ZW,.009,.030,d2_,.012),aroT(ZW+.030,.006,.006,d4_,.018),aroT(ZW-.030,.006,.006,d4_,.018)],WA,'fajaS');b=PT(ZW,-.95,.022);fx([(*elip(b,(.024,.018,.026),7,11),d3_)],WA,'fajaN');[cinta(f'skf{i}_','pelvis',[b,b+[-.02+x,-.01,-.10],b+[-.03+x*1.6,-.012,-.21],b+[-.03+x*2,-.01,-l]],.028,lambda t,a,v:np.where((t>.86)[:,None],hx(d4_),hx(d2_)),th=.18,seg=3,g=6,k=7,kf=.4,c=64) for i,(x,l) in enumerate(((.0,.34),(-.03,.27)))]
@ac
def cinturonG(): p=PT(ZW,0,.026);fx([aroT(ZW,.008,.022,b1_,.012)]+[(*elip(PT(ZW,a,.024),.0060,5,7),d4_) for a in np.linspace(-2.8,2.8,17) if abs(a)>.45]+[(*caja_f(PT(ZW-.030,a,.030),(.026,.020,.034),giro(0,0,np.degrees(a)),.3),b2_) for a in(1.35,-1.35)],WA,'cintoS','plas');fx([(*caja_f(p,(.036,.008,.030),None,.3),ORO),(*caja_f(p+[0,-.006,0],(.024,.006,.018),None,.3),b0_),plz(p+[0,-.014,0],[0,-1,0],estr(.018),.006,d3_)],WA,'cintoH','metal')
@ac
def campeon():
    G=[aroT(ZW,.009,.036,a0_,.012)];K_=[];fx(G,WA,'cintoC','plas')
    for a,r in((0,.062),(.62,.036),(-.62,.036)): p=PT(ZW,a,.024);R=alinea([0,0,1],NO(a));K_+=[(*torno(p,[(-.006,r),(.004,r*1.05),(.008,r*.9),(.009,.001)],24,R),ORO),plz(p+NO(a)*.012,NO(a),estr(r*.62),.007,d3_)]+[(*elip(p+R@np.array([np.cos(b)*r*.86,np.sin(b)*r*.86,.009]),r*.08,5,7),OROc) for b in np.arange(10)*PI_/5]
    fx(K_,WA,'cintoCo','metal')
@ac
def obi():
    fx([aroT(ZW+.030,.010,.062,b2_,.012,pat=lambda t,a,v:np.where((np.sin(t*90)*np.sin(v[:,2]*110)>.55)[:,None],hx(d3_),hx(b2_))),aroT(ZW+.030,.006,.010,d3_,.022)],{'spine04':.6,'spine03':.4},'obiS');p=PT(ZW+.045,PI_,.045);fx([(*elip(p+[s*.075,.0,.010],(.075,.030,.045),8,14,giro(0,s*14)),b2_) for s in(1,-1)]+[(*elip(p+[0,.018,.006],(.026,.022,.034),7,11),d3_)],{'spine04':.6,'spine03':.4},'obiL');[cinta(f'sko{i}_','pelvis',[p+[s*.02,.01,-.02],p+[s*.05,.03,-.14],p+[s*.06,.04,-.28],p+[s*.06,.04,-.42]],.034,lambda t,a,v:np.where((t>.84)[:,None],hx(d3_),hx(b2_)),th=.16,seg=3,g=6,k=7,kf=.4,c=64) for i,s in enumerate((1,-1))]
@ac
def flotador():
    z=Z(.0);L=np.array([PT(z,a,.062) for a in np.linspace(0,2*PI_,49)]);v,f,t,a=tubo(L,.062,up=(0,0,1),m=14,cap=False);G=[(v,f,np.where((np.floor(t*10)%2>0)[:,None],hx(a3_),hx(BLA)))];p=PT(z,0,.130);G+=[(*tubo([p+[0,.01,.01],p+[0,-.02,.10],p+[0,-.035,.16]],lambda t,q:.034-.02*t*(1-t)*2-.006*t,m=12)[:2],b3_),(*elip(p+[0,-.050,.185],(.042,.046,.040),9,14),b3_),(*elip(p+[0,-.105,.176],(.022,.030,.011),7,11),'#ff9a3a')]+[(*elip(p+[s*.024,-.080,.200],.0085,6,8),TIN) for s in(1,-1)];fx(G,'spine05','flotadorS','brillo')
def _fald(n,ang,largo,col,vuelo=.06,pat=None,z=None,off=.016,nc=5,seg=2,**k):
    z=ZW if z is None else z
    def rec(a,t): zz=z-largo*t;p=PT(max(zz,Z(-.42)),a,off);return p*[1,1,0]+[0,0,zz]+NO(a)*vuelo*t
    panel(n,'pelvis',None,None,col,ang,nc=nc,seg=seg,rec=rec,c=64|16,k=10,kf=.35,g=6,r=.02,filas=seg*3+1,forro=k.pop('forro',b0_),pat=pat,**k)
@ac
def delantal(): _fald('skdel',(-52,52),.40,BLA,.03,lambda t,a,v:np.where((t>.90)[:,None],hx(b2_),np.where(((np.abs(np.abs(a)-.40)<.05)&(t<.9))[:,None],hx('#e8dccc'),hx(BLA))),nc=4);n=15;V=np.array([PT(z,a*w,.016) for z,w in((ZW+.01,.62),(Z(.42),.56),(Z(.72),.46)) for a in np.linspace(-1,1,n)]);f=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(2) for j in range(n-1)];fx([(V,f,BLA),tir(V[-n:],.009,b2_,.5,up=(0,-1,0))]+[tir([V[-n if s<0 else -1],[s*(RC+.03),YN-.04,ZN],[s*(RC+.02),YN+.04,ZN+.002]],.012,b2_,.4,up=(0,-1,.4)) for s in(1,-1)],'spine02','delantalP');fx([aroT(ZW,.007,.014,b2_,.018)],WA,'delantalC')
@ac
def faldon():
    if _tr=='gala': _fald('skfal',(28,332),.62,a2_,.14,lambda t,a,v:np.where((t>.92)[:,None],hx(d3_),np.where((np.sin(a*30)*np.sin(t*44)>.80)[:,None],hx(d4_),mix(hx(a2_)[None],hx(a3_)[None],np.clip(t*1.1,0,1)))),nc=9,seg=3);return
    for i,s in enumerate((1,-1)): _fald(f'skfa{i}',(184,238) if s>0 else (122,176),.50,a1_ if _tr=='esmoquin' else a2_,.07,lambda t,a,v:np.where((t>.92)[:,None],hx(d3_),hx(a1_ if _tr=='esmoquin' else a2_)),nc=3,seg=3,forro=d1_)
def _mun(t0,t1,off,col,borde,n,mat='tela',k='b'):
    for q in 'LR':
        r=rama(q,k);ts=np.linspace(t0,t1,7);C_=[r(t) for t in ts];b='lowerarm01.' if k=='b' else 'lowerleg01.';G=[];E=np.concatenate([o['V'] for o in OB if o['m']!='cara' and o.get('_b')!='head']);E=E[np.isfinite(E).all(1)];rr=[]
        for p,t in zip(C_,ts): d=nor(r(min(2,t+.04))-r(t-.04));u=E-p;h=u@d;s=(np.abs(h)<.016)&(np.linalg.norm(u-np.outer(h,d),axis=1)<(.115 if k=='b' else .13));s&=(E[:,0]*(1 if q=='L' else -1)>.012) if k=='p' else True;s&=(np.linalg.norm(u-np.outer(h,d),axis=1)<.085) if k=='p' else True;rr.append(np.percentile(np.linalg.norm(u[s]-np.outer(h[s],d),axis=1),88) if s.sum()>6 else .04)
        rr=np.array(rr);rr=np.minimum(rr,np.median(rr)*1.25);v,f,t,a=tubo(np.array(C_),lambda t,q_:np.interp(t,np.linspace(0,1,7),rr)+off,up=(0,-1,.1),m=16);G.append((v,f,col))
        if borde: G+=[(*tubo(v[i*16:(i+1)*16][list(range(16))+[0]],.0052,m=6,cap=False)[:2],borde) for i in((0,6))]
        fx(G,{b+q:1},n+q,mat);yield q,C_,rr
@ac
def brazales(): 
    for q,C_,rr in _mun(1.28,1.78,.010,a2_,d3_,'brazal','metal'): d=nor(C_[-1]-C_[0]);e=nor(np.cross(d,[0,1,0]))*(1 if q=='L' else -1);e=e if e[2]>0 else -e;fx([(*elip(C_[3]+e*(rr[3]+.012),(.016,.016,.016),7,11),d3_)],{'lowerarm01.'+q:1},'brazalG'+q,'brillo')
@ac
def munequeras(): list(_mun(1.62,1.84,.012,d2_,b4_,'muneq'))
@ac
def vendasB():
    for q in 'LR': r=rama(q,'b');fx([(*tubo([r(1.15+i*.095)+.0*np.array([1,0,0])+(lambda d,e1,e2:(np.cos(b)*e1+np.sin(b)*e2)*(.050-.0022*i)+d*.006*np.sin(b))(*(lambda d:(d,nor(np.cross(d,[0,1,0])),nor(np.cross(d,np.cross(d,[0,1,0])))))(nor(r(1.9)-r(1.1)))) for b in np.linspace(0,2*PI_,15)],lambda t,a:.0085,m=6,cap=False)[:2],BLA if i%2 else '#e4d8cc') for i in range(8)],{'lowerarm01.'+q:1},'vendaS'+q)
@ac
def neones():
    for t0 in(1.25,1.70): list(_mun(t0,t0+.05,.010,d3_,None,f'neon{t0}','luz'))
    fx([aroT(Z(.52),.006,.007,d3_,.008)],'spine03','neonT','luz');list(_mun(1.35,1.39,.010,d3_,None,'neonP','luz','p'))
@ac
def grebas(): list(_mun(1.15,1.72,.012,a2_,d3_,'greba','metal','p'))
@ac
def cascabeles():
    for q in 'LR': r=rama(q,'p')(1.86);fx([(*elip(r+[np.sin(b)*.062,-np.cos(b)*.062,0],(.014,.014,.015),7,10),ORO) for b in np.arange(7)*2*PI_/7],{'lowerleg01.'+q:1},'cascab'+q,'metal')
# ================= motivos cosidos al torso (flores, estrellas, copos, hojas, lentejuelas, circuitos)
def motivos():
    if _pat not in('florP','estrellasP','copos','hojasP','brillos','circuito'): return
    G=[];L_=[];n={'brillos':46}.get(_pat,22);i=0
    for k in range(400):
        if i>=n: break
        z=rgk.uniform(Z(.18),Z(.90));a=rgk.uniform(-PI_,PI_)
        if any(abs(z-z2)<.055 and abs(np.angle(np.exp(1j*(a-a2))))<.36 for z2,a2 in L_) or (z>Z(.72) and abs(abs(a)-PI_/2)<.55): continue
        L_.append((z,a));p=PT(z,a,.005);N_=NO(a);c=[b3_,d3_,a4_][i%3];i+=1
        if _pat=='florP': G+=flor(p,.030,c,ORO if i%2 else BLA,5,N_)
        elif _pat=='estrellasP': G.append(plz(p,N_,estr(.026 if i%2 else .017),.005,c))
        elif _pat=='copos': G+=[plz(p,N_,[(np.sin(b*PI_/6)*(.026 if b%2==0 else .008),np.cos(b*PI_/6)*(.026 if b%2==0 else .008)) for b in range(12)],.004,BLA)]
        elif _pat=='hojasP': G+=[pluma1(p,nor([np.cos(i*2.1)*np.cos(a),np.cos(i*2.1)*np.sin(a),np.sin(i*2.1)]),N_,.055,.018,'#8cc85a' if i%2 else c,curva=.1,m=6)]
        elif _pat=='brillos': G.append((*elip(p,(.0065,.0045,.0065),5,7),d4_ if i%2 else c))
        else: 
            q=[p];
            for s_ in range(3): z=np.clip(z+rgk.choice([-.04,.04]),Z(.15),Z(.9)) if s_%2 else z;a=a if s_%2 else a+rgk.choice([-.28,.28]);q.append(PT(z,a,.006))
            G+=[(*tubo(np.array(q),.0030,m=5)[:2],d3_),(*elip(q[-1],.0070,5,7),d4_)]
    v,f,c=une(G);w=np.zeros((len(v),len(B)));e=suave((v[:,2]-Z(.2))/(Z(.75)-Z(.2)));w[:,B.index('spine04')]=1-e;w[:,B.index('spine01')]=e;mete('sk_motivos',v,f,c,'luz' if _pat=='circuito' else 'brillo' if _pat=='brillos' else 'tela',w)
motivos()
for _n in LAC:
    try: AX[_n]()
    except Exception as _e: import traceback;print('AVISO skin',_id,_k,_n,repr(_e)[:200],[x.lineno for x in traceback.extract_tb(_e.__traceback__) if 'viste_t' in x.filename])
for o in OB: o.pop('_b',None)
print('SKIN',_id,_k,_sk['n'],_tr,_pat,LAC)
