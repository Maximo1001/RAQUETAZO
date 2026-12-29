import sys,json,base64
from monta import *
OBJ=int(sys.argv[1])
limpia();mundo();S=bpy.context.scene;zs,M=todo();S.cycles.device='CPU'
KL={'piel':1,'cabeza':1,'pestanas':0,'pelo':3,'cinturon':2}
dg=bpy.context.evaluated_depsgraph_get();src=[o for o in bpy.data.objects if o.type=='MESH'];info=[];T=0
for o in src:
    me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.calc_loop_triangles();T+=len(me.loop_triangles);info.append((o.name,me))
new=[]
for i,(n,me) in enumerate(info):
    q=bpy.data.objects.new('L_'+n,me);S.collection.objects.link(q);k=OBJ/T*(2.2 if n.startswith('cabeza') else 1.3 if n.startswith('zapa') else .55 if 'raqueta' in n else 1)
    d=q.modifiers.new('d','DECIMATE');d.ratio=min(1,k);new.append((n,q))
for o in src:o.hide_render=True;o.hide_viewport=True
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();P,N,C,K,F,I=[],[],[],[],[],[];b=0
for i,(n,q) in enumerate(new):
    me=bpy.data.meshes.new_from_object(q.evaluated_get(dg));q.modifiers.clear();q.data=me
    a=me.color_attributes.new('AO','FLOAT_COLOR','POINT');me.color_attributes.active_color=a
S.render.engine='CYCLES';S.cycles.samples=24;S.render.bake.target='VERTEX_COLORS';S.world.light_settings.distance=.25
for n,q in new:
    bpy.ops.object.select_all(action='DESELECT');q.select_set(True);bpy.context.view_layer.objects.active=q
    bpy.ops.object.bake(type='AO')
for i,(n,q) in enumerate(new):
    me=q.data;me.calc_loop_triangles();nl=len(me.loops)
    vi=np.empty(nl,int);me.loops.foreach_get('vertex_index',vi);nv=len(me.vertices);v=np.empty(nv*3);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);nn=np.empty(nv*3);me.vertex_normals.foreach_get('vector',nn);nn=nn.reshape(-1,3)
    g=lambda a:(lambda x:(me.color_attributes[a].data.foreach_get('color',x),x.reshape(-1,4)[:,:3])[1])(np.empty(nv*4)) if me.color_attributes[a].domain=='POINT' else None
    ao=g('AO').mean(1);ao=np.clip(ao/max(np.percentile(ao,88),.2),0,1)**.7;c=g('Col') if 'Col' in me.color_attributes else np.tile(np.array(lin('#f3bf9b')[:3]),(nv,1));c=np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
    uv=np.full((nv,2),-1.)
    if n.startswith('cabeza'): u=np.empty(nl*2);me.uv_layers[0].data.foreach_get('uv',u);uv[vi]=u.reshape(-1,2)
    t=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('vertices',t)
    kl=KL.get(n.split('.')[0],0);gl=.5 if kl==0 and (n[:4] in('gafa','lazo','ador','zapa','raqu')) else 0
    R=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1)
    P.append(R(v));N.append(R(nn));C.append(c);K.append(np.stack([np.full(nv,20+i),np.full(nv,kl),np.clip(ao,0,1),np.full(nv,gl)],1));F.append(uv);I.append(t+b);b+=nv;print(n,len(t)//3,round(ao.mean(),2))
P=np.concatenate(P);P[:,1]-=P[:,1].min();e=lambda a,t='<f4':base64.b64encode(np.concatenate(a).astype(t).tobytes()).decode() if isinstance(a,list) else base64.b64encode(a.astype(t).tobytes()).decode()
json.dump(dict(p=e(P),n=e(N),c=e(C),k=e(K),f=e(F),i=e(I,'<u4'),h=float(P[:,1].max())),open(f'/tmp/rumi_{OBJ}.json','w'));print('TOTAL',sum(map(len,I))//3,P.min(0),P.max(0))
