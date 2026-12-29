"""Lleva un personaje modelado (OB) al esqueleto del juego y lo guarda en binario. Uso: python3 juego.py rumi2 rumi"""
import sys,json,struct,importlib
mod,ID=sys.argv[1],sys.argv[2];sys.path.insert(0,'/home/claude/fig/p');import taller as TA;sys.argv[0]='x';exec(compile(open(f'/home/claude/fig/p/{mod}.py').read(),mod+'.py','exec'),TA.__dict__)
import os
SKN=os.environ.get('SKIN')
if SKN is not None: import viste;viste.aplica(TA,ID,int(SKN))
ALT_=TA.O[2]+TA.HC;import carisma;KA=carisma.aplica(TA,ID)
globals().update({k:v for k,v in vars(TA).items() if not k.startswith('__')});H=TA.HC;SUE=TA.X.get('suela',.02);zs_=TA.P[TA.cuer][:,2].min()-SUE
ESC=TA.X.get('alto',1.90)/(O[2]+H-zs_);G=lambda v:np.stack([-np.asarray(v)[...,0],np.asarray(v)[...,2],np.asarray(v)[...,1]],-1)
BON=['pelvis','chest','head','uaR','faR','haR','uaL','faL','haL','thR','shR','ftR','thL','shL','ftL','deR','ddR','inR','idR','puR','deL','ddL','inL','idL','puL']
# ---- hueso de MakeHuman -> hueso del juego
def aj(b):
    s=b[-1] if b[-2:] in('.L','.R') else '';n=b[:-2] if s else b
    if n in('root','spine05','spine04','pelvis'): return [('pelvis',1)]
    if n=='spine03': return [('pelvis',.5),('chest',.5)]
    if n in('spine02','spine01','breast','clavicle','shoulder01','neck01','neck02'): return [('chest',1)]
    if n.startswith('upperarm'): return [('ua'+s,1)]
    if n.startswith('lowerarm'): return [('fa'+s,1)]
    if n=='wrist' or n.startswith('metacarpal'): return [('ha'+s,1)]
    if n.startswith('finger'):
        d,k=n[6],n[8]
        if d=='1': return [('ha'+s if k=='1' else 'pu'+s,1)]
        a,b_=('in','id') if d=='2' else ('de','dd');return [((a if k=='1' else b_)+s,1)]
    if n.startswith('upperleg'): return [('th'+s,1)]
    if n.startswith('lowerleg'): return [('sh'+s,1)]
    if n=='foot' or n.startswith('toe'): return [('ft'+s,1)]
    return [('head',1)]
A_J=np.zeros((len(B),len(BON)))
for i,b in enumerate(B):
    for n,k in aj(b): A_J[i,BON.index(n)]+=k
# ---- pose de reposo del juego: brazos a 18 grados, piernas casi rectas, palmas hacia dentro
HIJ={}
for s in 'LR': HIJ.update({'upperarm01.'+s:'lowerarm01.'+s,'lowerarm01.'+s:'wrist.'+s,'upperleg01.'+s:'lowerleg01.'+s,'lowerleg01.'+s:'foot.'+s})
def mano(s):
    w=bon('wrist.'+s);d=nor(bon('finger3-1.'+s)-w);c=bon('finger2-1.'+s)-bon('finger5-1.'+s);c=nor(c-(c@d)*d);n=np.cross(d,c);q=bon('finger3-3.'+s)-bon('finger3-1.'+s);n=n if (q-(q@d)*d)@n>0 else -n;return d,c,n
pose={}
for s,q in(('L',1),('R',-1)):
    d=nor([q*.32,0,-.95]);pose['upperarm01.'+s]=[('dir',d)];pose['lowerarm01.'+s]=[('dir',d)];dd,cc,nn=mano(s);pose['wrist.'+s]=[('marco',(dd,cc),(d,(0,-1,0)))];e=nor([q*.05,0,-1]);pose['upperleg01.'+s]=[('dir',e)];pose['lowerleg01.'+s]=[('dir',e)];pose['foot.'+s]=[('marco',((0,-1,0),(0,0,1)),((0,-1,0),(0,0,1)))]
    ax=np.cross(dd,nn)
    for k in range(2,6): # dedos: casi estirados en reposo
        a=bon(f'finger{k}-1.{s}');t1=nor(bon(f'finger{k}-2.{s}')-a);bl=np.degrees(np.arctan2(t1@nn,t1@dd));pose[f'finger{k}-1.{s}']=[(ax,-bl*.85)]
        t2=nor(bon(f'finger{k}-3.{s}')-bon(f'finger{k}-2.{s}'));b2=np.degrees(np.arctan2(t2@nn,t2@dd));pose[f'finger{k}-2.{s}']=[(ax,-(b2-bl)*.6)]
MM=posa(HU,pose,HIJ);jt=lambda b:(MM[b][:3,:3]@bon(b)+MM[b][:3,3])*ESC
j={b:jt(b) for b in HU};L_=lambda a,b:float(np.linalg.norm(j[a]-j[b]));mz=lambda b:float((j[b+'.L'][2]+j[b+'.R'][2])/2)
suela=zs_*ESC;hipz=mz('upperleg01');OR=hipz+.06
O_=dict(th=L_('upperleg01.L','lowerleg01.L'),sh=L_('lowerleg01.L','foot.L'),hip=abs(j['upperleg01.L'][0]),w=abs(j['upperarm01.L'][0]),ua=L_('upperarm01.L','lowerarm01.L'),fa=L_('lowerarm01.L','wrist.L'));sho=mz('upperarm01')-OR
an=float(bon('foot.L')[2]*ESC-suela);O_.update(an=an,pel=O_['th']+O_['sh']+an+.052,ch=sho*.618,up=sho*.382,sho=sho,nk=sho+.075,hz=-.03,hs=1.2);hc=np.array([0,O[1],O[2]+.45*H]);hc=MM['head'][:3,:3]@hc+MM['head'][:3,3];O_['head']=float(hc[2]*ESC-OR-O_['ch']);O_['dy']=O_['pel']+O_['ch']+O_['up']-1.472
# ---- matrices de reposo (columnas x,y,z, origen)
X_=np.array([-1.,0,0]);fr=lambda o,y,x:(lambda Y:(lambda X:np.column_stack([X,Y,np.cross(X,Y),o]))(nor(np.array(x)-(np.array(x)@Y)*Y)))(nor(y))
R={'pelvis':np.column_stack([np.eye(3),[0,0,0]]),'chest':np.column_stack([np.eye(3),[0,O_['ch'],0]]),'head':np.column_stack([np.eye(3),[0,O_['ch']+O_['head'],O_['hz']]])}
gd=lambda b:G(j[b]-[0,0,OR]);D={}
for s,q in(('R',1),('L',-1)):
    S=np.array([q*O_['w'],sho,0]);d=nor([q*.32,-.95,0]);E=S+d*O_['ua'];Wr=E+d*O_['fa'];R['ua'+s]=fr(S,d,X_);R['fa'+s]=fr(E,d,X_)
    # mano de verdad: z=dedos, palma=+x local, pulgar delante. x hacia el cuerpo en las dos
    x=nor(np.array([-q,0,0])-(np.array([-q,0,0])@d)*d);R['ha'+s]=np.column_stack([x,np.cross(d,x),d,Wr])
    Hh=np.array([q*O_['hip'],-.06,0]);e=nor([q*.05,-1,0]);K=Hh+e*O_['th'];A=K+e*O_['sh'];R['th'+s]=fr(Hh,e,X_);R['sh'+s]=fr(K,e,X_);R['ft'+s]=np.column_stack([np.eye(3),A])
    dW=Wr-gd('wrist.'+s);D['ha'+s]=dW
    for a,b in(('de','finger3-1'),('dd','finger3-2'),('in','finger2-1'),('id','finger2-2'),('pu','finger1-2')):
        p=gd(b+'.'+s) if a in('in','id','pu') else (gd(b+'.'+s)+gd(b.replace('3-','4-')+'.'+s))/2;R[a+s]=np.column_stack([R['ha'+s][:,:3],p+dW]);D[a+s]=dW
    for a,b,t in(('ua','upperarm01',S),('fa','lowerarm01',E),('th','upperleg01',Hh),('sh','lowerleg01',K),('ft','foot',A)): D[a+s]=t-gd(b+'.'+s)
CU0=gd('neck01')*[0,1,1]+[0,.012,0];CU1=gd('head')*[0,1,1]
D['pelvis']=(D['thR']+D['thL'])/2*[0,1,1];D['chest']=(D['uaR']+D['uaL'])/2*[0,1,1];D['head']=R['head'][:,3]-G(hc*ESC-[0,0,OR]);DD=np.array([D[b] for b in BON]);print('ajustes',{k:np.round(v,3).tolist() for k,v in D.items() if k[-1]!='R'});print({k:round(v,3) for k,v in O_.items()})
# ---- cadenas: pelo y falda
TEL=[];EX=[]
def lleva(p): return G(np.asarray(p)*ESC-[0,0,OR])
def cad(n,padre,P0,dlt,**k):
    pts=lleva(np.array(P0))+dlt;i0=len(BON)+len(EX);TEL.append(dict(n=n,p=padre,pts=np.round(pts,4).tolist(),b=i0,**k));EX.extend([f'{n}{i}' for i in range(len(pts)-1)]);return i0,pts
CD={}
CU0=CU0+D['chest']*[0,1,1];CU1=CU1+D['head']*[0,1,1];TEL_CU=len(BON)+len(EX);EX.append('cue');GES=TA.X.get('gestos',{});GI={k:len(BON)+len(EX)+i for i,k in enumerate(GES)};EX.extend(GES)
PAD={'head':('head',lambda q:(MM['head'][:3,:3]@q.T).T+MM['head'][:3,3]),'pelvis':('pelvis',lambda q:q)}
for _s in 'LR':
    for _a,_b in(('ua','upperarm01'),('fa','lowerarm01'),('th','upperleg01'),('sh','lowerleg01')): PAD[_b+'.'+_s]=(_a+_s,(lambda M_:lambda q:(M_[:3,:3]@np.asarray(q).T).T+M_[:3,3])(MM[_b+'.'+_s]))
if 1:
    for n,c in CADS.items():
        pg,tf=PAD.get(c['padre'],('chest',lambda q:q));CD[n]=cad(n,pg,tf(c['pts']),D[pg],r=c['r'],g=c['g'],k=c['k'],kf=c['kf'],d=c['d'],c=c['c'])
if 0:
    GR,CA,O0=CAD_PELO
    for n,p in CA.items():
        q=p+O0;q=(MM['head'][:3,:3]@q.T).T+MM['head'][:3,3];lar=n[0]=='c';CD[n]=cad(n,'head',q,D['head'],r=.068 if lar else .026,g=7 if lar else 8,k=5.5 if lar else 9,kf=.80,d=.93 if lar else .90,c=63 if lar else 59)
if 0:
    NF=12;xw,yw,cw,xh,yh,chh=FAL;TF=[]
    for i in range(NF):
        a=i/NF*2*PI_;dx,dy=np.sin(a),-np.cos(a);p0=np.array([dx*xw*.97,cw+dy*yw*.97,zw]);p1=np.array([dx*(xh+.050),chh+dy*(yh+.050),zh]);TF.append(cad(f'f{i}_','pelvis',[p0,p1],D['pelvis'],r=.016,g=5,k=16,kf=0,d=.80,c=80)[0])
# ---- piezas
KM={'piel':1,'cara':1,'pelo':6,'metal':2,'luz':4,'tela':0,'plas':0,'brillo':0};KL={};MED={'_':.44,'adornos':.26,'gafas':.36,'cinturon':.5,'lazo':.4,'zapaL':.6,'zapaR':.6};limpia();mundo();S_=bpy.context.scene;SAL=[];INFO={};k9={}
for o in OB:
    k9[o['n']]=k9.get(o['n'],0)+1
    if k9[o['n']]>1: o['n']+=f'~{k9[o["n"]]}'
    INFO[o['n']]=o
def PADH(wc):
    p=next((CADS[q[0][0]]['padre'] for q in wc if q),'spine05');return p if any(k in p for k in('arm','leg','wrist','foot')) else 'spine05'
for o in OB:
    n=o['n'];Vv=o['V'];KL[n]=KM.get(o['m'],0);w=o['w'] if o['w'] is not None else (pw(Vv) if o['wc'] is None else pw(Vv,solo={PADH(o['wc']):1}));MED.pop(n,None);MED.update({n:o['dec']} if o['dec'] else {});Q=piel(Vv,w,B,MM);gw=w@A_J
    if o['torso']: # ropa del torso: sin tirones de brazo ni de cuello
        z=Vv[:,2];e=suave((z-z0('spine04'))/(z0('spine02')-z0('spine04')+.03));gw=np.zeros((len(Vv),len(BON)));gw[:,0]=1-e;gw[:,1]=e
        ww=np.zeros_like(w);ww[:,B.index('spine01')]=1;Q=Vv.copy()
    P_=G(Q*ESC-[0,0,OR])+gw@DD;tot=np.concatenate([gw,np.zeros((len(Vv),len(EX)))],1)
    if (n=='piel' or n.startswith('cenido')) and not o['torso']: # cuello: hueso propio entre el pecho y la cabeza
        nk=w[:,[B.index(b) for b in('neck01','neck02','neck03')]].sum(1)+w[:,iH].sum(1);ax=CU1-CU0;u=((P_-CU0)@ax)/(ax@ax);es=nk>.02
        for v in np.flatnonzero(es):
            t=u[v];tot[v]=0
            if t<.42: k=suave((t+.35)/.77);tot[v,1]=1-k;tot[v,TEL_CU]=k
            else: k=suave((t-.42)/.58);tot[v,TEL_CU]=1-k;tot[v,2]=k
    if 0:
        i0=0
        for c_,k in GR:
            if c_:
                b0,pts=CD[c_];q=P_[i0:i0+k];sg=pts[1:]-pts[:-1];t=np.einsum('vsk,sk->vs',q[:,None]-pts[None,:-1],sg)/(sg**2).sum(1);d=np.linalg.norm(q[:,None]-(pts[None,:-1]+np.clip(t,0,1)[...,None]*sg[None]),axis=2);a=d.argmin(1);u=a+np.clip(t[np.arange(k),a],0,1);nS=len(sg);tot[i0:i0+k]=0
                f_=u-.5;lo=np.floor(f_).astype(int);fr_=suave(f_-lo)
                for v in range(k):
                    l,h_=lo[v],min(lo[v]+1,nS-1);tot[i0+v,2 if l<0 else b0+l]+=1-fr_[v];tot[i0+v,b0+h_]+=fr_[v]
            i0+=k
    if o['wc'] is not None:
        for v,q in enumerate(o['wc']):
            if q is None: continue
            tot[v]=0
            for (c_,s_,k_) in q: tot[v,list(BON).index(PAD.get(CADS[c_]['padre'],('chest',))[0]) if s_<0 else CD[c_][0]+s_]+=k_
        P_=P_-gw@DD+tot[:,:len(BON)]@DD+np.array([sum(k_*D[PAD.get(CADS[c_]['padre'],('chest',))[0]] for c_,s_,k_ in q if s_>=0)+np.zeros(3) if q else np.zeros(3) for q in o['wc']])
    if 0:
        a=np.arctan2(Vv[:,0],-(Vv[:,1]-cw))/(2*PI_)*NF%NF;l=np.floor(a).astype(int)%NF;fr_=a-np.floor(a);tot[:]=0
        for v in range(len(Vv)): tot[v,TF[l[v]]]+=1-fr_[v];tot[v,TF[(l[v]+1)%NF]]+=fr_[v]
    if o.get('hx'): k_,a_=o['hx'];a_=np.broadcast_to(a_,len(Vv));tot=tot*(1-a_)[:,None];tot[:,GI[k_]]+=a_
    ob=malla(n,P_,o['F']);C_=o['C'] if o['C'] is not None else np.tile(hx('#f6c49c'),(len(Vv),1));pinta(ob,C_)
    if o['uv'] is not None: uvs(ob,o['uv'])
    for i in np.flatnonzero(tot.max(0)>0): g_=ob.vertex_groups.new(name=str(i));[g_.add([int(v)],float(tot[v,i]),'REPLACE') for v in np.flatnonzero(tot[:,i]>.002)]
    if n in MED: d=ob.modifiers.new('d','DECIMATE');d.ratio=MED[n]
    SAL.append((n,ob))
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
for n,ob in SAL:
    me=bpy.data.meshes.new_from_object(ob.evaluated_get(dg));ob.modifiers.clear();gr=[g.name for g in ob.vertex_groups];ob.data=me
    for g in gr: 
        if g not in ob.vertex_groups: ob.vertex_groups.new(name=g)
    if not INFO[n]['torso'] and INFO[n]['wc'] is None: bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    me.color_attributes.active_color=me.color_attributes.new('AO','FLOAT_COLOR','POINT')
S_.render.engine='CYCLES';S_.cycles.samples=48;S_.render.bake.target='VERTEX_COLORS';S_.world.light_settings.distance=.16
for n,ob in SAL: bpy.ops.object.select_all(action='DESELECT');ob.select_set(True);bpy.context.view_layer.objects.active=ob;bpy.ops.object.bake(type='AO')
Ps,Ns,Cs,Ks,Fs,SI,SW,IX=[[] for _ in range(8)];b=0;pid=20;PID_=[];GRP_={};PB_=21;INFO_={o['n']:o for o in OB}
for n,ob in SAL:
    me=ob.data;me.calc_loop_triangles();nv=len(me.vertices);nl=len(me.loops);g=lambda a,k,m:(lambda x:(a.foreach_get(k,x),x.reshape(-1,m))[1])(np.empty(len(a)*m));v=g(me.vertices,'co',3);nn=g(me.vertex_normals,'vector',3);vi=g(me.loops,'vertex_index',1).astype(int).ravel()
    c=g(me.color_attributes['Col'].data,'color',4)[:,:3];c=np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055);ao=g(me.color_attributes['AO'].data,'color',4)[:,:3].mean(1);ao=np.clip(ao/max(np.percentile(ao,80),.15),0,1)**.6
    if n=='cabeza' or INFO[n]['torso']: ao=.45+.55*ao
    if INFO[n]['torso']: # normales hacia fuera
        ce=v.mean(0);
        if ((v-ce)*nn*[1,0,1]).sum()<0: nn=-nn
    if INFO[n]['nv']: q=(v-np.array([0,0,cw0*ESC]))*[1,0,1];q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-6;q=q*INFO[n]['nv'];nn=q*.8+nn*.35+[0,.25,0];nn/=np.linalg.norm(nn,axis=1,keepdims=True)
    T=g(me.loop_triangles,'vertices',3).astype(int)
    if n not in MED: T=np.array([(f[i],f[i+1],f[0]) for f in next(o for o in OB if o['n']==n)['F'] for i in range(1,len(f)-1)]) # el color plano lo pone el ultimo vertice
    fn=np.cross(v[T[:,1]]-v[T[:,0]],v[T[:,2]]-v[T[:,0]]);inv=(fn*nn[T].mean(1)).sum(1)<0;T[inv]=T[inv][:,[1,0,2]]
    uv=np.full((nv,2),-1.)
    if n=='cabeza': u=np.empty(nl*2);me.uv_layers[0].data.foreach_get('uv',u);uv[vi]=u.reshape(-1,2)
    W_=np.zeros((nv,len(BON)+len(EX)));nm=[int(q.name) for q in ob.vertex_groups]
    for q in me.vertices:
        for z in q.groups: W_[q.index,nm[z.group]]=z.weight
    o2=np.argsort(-W_,1)[:,:2];w2=np.take_along_axis(W_,o2,1);w2/=np.maximum(w2.sum(1,keepdims=True),1e-6)
    kl=KL.get(n,0);gl=INFO[n]['gl'] if INFO[n]['gl'] is not None else .5 if INFO[n]['m'] in('plas','brillo') else 0 if kl else .0515;gp_='cuerpo' if n.split('.')[0].replace('n_','') in('cenidoCuello','Torso','Pecho','Brazo','Antebrazo','Mano') and INFO_.get(n,{}).get('m')=='piel' else 'cabezaG' if n in('cabeza','Cabeza') else n;nu_=gp_ not in GRP_;pid=GRP_.setdefault(gp_,len(PID_)+PB_);(PID_.append(bool(INFO_.get(n,{}).get('fj',INFO_.get(n,{}).get('m','tela') in('piel','cara','pelo','luz') or n.startswith(('globo','brillo','ceja','parpado'))))) if nu_ else None);print(n,len(T),end=' ')
    Ps.append(v);Ns.append(nn);Cs.append(np.clip(c,0,1));Ks.append(np.stack([np.full(nv,pid/255),np.full(nv,kl/255),ao,np.full(nv,gl)],1));Fs.append(uv);SI.append(o2);SW.append(w2);IX.append(T+b);b+=nv
cat=np.concatenate;P_=cat(Ps);nt=sum(map(len,IX));print('\nTRI',nt,'VERT',b,'y',P_[:,1].min(),P_[:,1].max(),'suelo',-O_['pel'])
R['cue']=np.column_stack([np.eye(3),CU0]);print('cuello',CU0.round(3),CU1.round(3),R['head'][:,3].round(3))
GP={}
for k,p in GES.items(): q=np.array(p,float);q=(MM['head'][:3,:3]@q)+MM['head'][:3,3];q=G(q*ESC-[0,0,OR])+D['head'];R[k]=np.column_stack([np.eye(3),q]);GP[k]=np.round(q-R['head'][:,3],5).tolist()
tx=lambda y0,y1,ej:float(max([np.percentile(np.abs(v[(v[:,1]>y0)&(v[:,1]<y1)][:,ej]),92) for (n,_),v in zip(SAL,Ps) if INFO[n]['torso'] and ((v[:,1]>y0)&(v[:,1]<y1)).sum()>4]+[0]));body=G(P[cuer]*ESC-[0,0,OR]);bt=body[(wa['L']+wa['R']<.3)[cuer]&(np.abs(body[:,1]-O_['ch']*.9)<.03)];lg=body[(wl['L']>.6)[cuer]&(np.abs(body[:,1]+.06+O_['th']*.35)<.03)];TRO=dict(tx=max(tx(O_['ch']*.6,O_['ch']*1.2,0),float(np.abs(bt[:,0]).max()))+.03,tz=max(tx(O_['ch']*.6,O_['ch']*1.2,2),float(np.abs(bt[:,2]).max()))+.03,m=float(np.abs(lg[:,0]-lg[:,0].mean()).max())+.022);
_mp=[]
for (n_,_o),v_ in zip(SAL,Ps):
    i_=INFO[n_]
    if i_['w'] is None or i_['torso'] or i_['wc'] is not None or 'forro' in n_: continue
    q_=v_[(np.abs(v_[:,1]+.06+O_['th']*.62)<.10)&(v_[:,0]<-.02)]
    if len(q_)>12: _mp.append(float(np.percentile(np.hypot(q_[:,0]-np.median(lg[:,0]) if 0 else q_[:,0]-lg[:,0].mean(),q_[:,2]-lg[:,2].mean()),88)))
if _mp: TRO['m']=max(TRO['m'],min(.19,max(_mp)+.026))
print('tronco',{k:round(v,3) for k,v in TRO.items()})
rest={k:np.round(np.concatenate([np.vstack([R[k],[0,0,0,1]])[:,i] for i in range(4)]),5).tolist() for k in R}
hd=json.dumps(dict(v=b,t=nt,w=4 if b>65535 else 2,O={k:round(float(v),5) for k,v in O_.items()},rest=rest,tr=TRO,cuello=[CU0.round(5).tolist(),CU1.round(5).tolist()],telas=TEL,extra=EX,gestos=GP)).encode();hd+=b' '*((-len(hd))%4)
import os
if not os.path.exists(f'/home/claude/mod/pid_{ID}.json') or not os.path.isdir(f'/home/claude/mod/m_{ID}') or 1: json.dump(PID_,open(f'/home/claude/mod/pid_{ID}.json','w')) if SKN is None else 0
u8=lambda a:np.round(a*255).astype('u1').tobytes()
with open(f'/home/claude/rk5/assets/{ID}'+(f'_s{SKN}' if SKN is not None else '')+'.bin','wb') as f: f.write(struct.pack('<I',len(hd))+hd+np.round(P_*20000).astype('<i2').tobytes()+np.round(cat(Fs)*20000).astype('<i2').tobytes()+cat(IX).astype('<u4' if b>65535 else '<u2').tobytes()+(b'\0\0' if nt*3%2 and b<=65535 else b'')+np.round(cat(Ns)*127).astype('i1').tobytes()+u8(cat(Cs))+u8(cat(Ks))+cat(SI).astype('u1').tobytes()+u8(cat(SW)))
