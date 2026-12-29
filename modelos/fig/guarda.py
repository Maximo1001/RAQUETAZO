from monta import *
limpia();mundo();S=bpy.context.scene;S.name='Rumi nueva';zs,M=todo();dz=-zs
pad=bpy.data.objects.new('RUMI',None);S.collection.objects.link(pad)
for o in bpy.data.objects:
    if o.type=='MESH': o.parent=pad
pad.location.z=dz;h=1.72;pad.scale=(1.05,)*3;pad.location.z=dz*1.05
v,f=elip(np.array([0,0,0.]),(1,1,1));a=np.linspace(0,2*PI_,96,endpoint=False);V_=np.concatenate([np.stack([np.sin(a)*r,np.cos(a)*r,np.full(96,z)],1) for r,z in((.78,-.07),(.80,-.06),(.80,-.008),(.79,0))]);F_=[(i*96+j,i*96+(j+1)%96,(i+1)*96+(j+1)%96,(i+1)*96+j) for i in range(3) for j in range(96)]+[tuple(288+j for j in range(96)),tuple(range(96))[::-1]];malla('peana',V_,F_,mate('peana','#2a5fd8',rough=.7),suave=False)
bpy.data.images['cara.png'].pack();S.render.engine='BLENDER_EEVEE'
tot=0;dg=bpy.context.evaluated_depsgraph_get()
for o in pad.children: m=o.evaluated_get(dg).to_mesh();m.calc_loop_triangles();tot+=len(m.loop_triangles)
print('TRIS',tot)
z=1.05
render('/tmp/f1.png',(.6,-7.4,1.25),(.10,0,.96),78,1100,1500,48);S.render.engine='BLENDER_EEVEE'
import os;os.makedirs('/mnt/user-data/outputs',exist_ok=True);bpy.data.worlds[0].node_tree.nodes['Background'].inputs[0].default_value=(.42,.44,.62,1)
bpy.ops.wm.save_as_mainfile(filepath='/mnt/user-data/outputs/Rumi_prueba.blend',compress=True)
S.render.engine='CYCLES';S.render.film_transparent=True;bpy.data.objects['peana'].hide_render=True
render('/tmp/px.png',(.6,-7.4,1.25),(.10,0,.96),78,264,360,64)
