"""python3 blendea.py id : guarda /tmp/.../<Nombre>.blend editable: piezas con nombre, color, cara y esqueleto con pesos"""
import sys,os,glob
ID=sys.argv[1];sys.path.insert(0,'/home/claude/fig/p');import taller as TA;sys.argv[0]='x';exec(compile(open(f'/home/claude/fig/p/{ID}.py').read(),ID+'.py','exec'),TA.__dict__)
import carisma;carisma.aplica(TA,ID)
import bpy,numpy as np;from escena import *
OB,HU,CADS,B,W=TA.OB,TA.HU,TA.CADS,TA.B,TA.W
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
mundo();S=bpy.context.scene;S.name=ID;S.render.engine='BLENDER_EEVEE';zs=min(o['V'][:,2].min() for o in OB)
arm=bpy.data.armatures.new(ID+'_esqueleto');ao=bpy.data.objects.new(ID.upper(),arm);S.collection.objects.link(ao);bpy.context.view_layer.objects.active=ao;bpy.ops.object.mode_set(mode='EDIT');ao.show_in_front=True;arm.display_type='STICK'
for b,(h,t,p) in HU.items(): e=arm.edit_bones.new(b);e.head=h;e.tail=t if np.linalg.norm(np.array(t)-h)>1e-4 else np.array(h)+[0,0,.01]
for b,(h,t,p) in HU.items():
    if p and p in arm.edit_bones: arm.edit_bones[b].parent=arm.edit_bones[p]
for n,c in CADS.items():
    pr=c['padre'];q=c['pts']
    for i in range(len(q)-1): e=arm.edit_bones.new(f'{n}.{i}');e.head=q[i];e.tail=q[i+1];e.parent=arm.edit_bones.get(pr if i==0 else f'{n}.{i-1}')
bpy.ops.object.mode_set(mode='OBJECT')
MT={k:mate(k,vc=True,rough=r,metal=m,spec=s) for k,r,m,s in(('tela',.8,0,.2),('piel',.6,0,.3),('pelo',.55,0,.35),('metal',.3,.35,.6),('plas',.45,0,.4),('brillo',.2,0,.8),('luz',.4,0,.3))}
im=glob.glob(f'/home/claude/rk5/assets/**/{ID}_cara.webp',recursive=True)
if im:
    from PIL import Image;pn=f'/tmp/{ID}_cara.png';Image.open(im[0]).save(pn);I=bpy.data.images.load(pn);I.pack();m=mate('cara',vc=True);t=m.node_tree;b=t.nodes['Principled BSDF'];vcn=[n for n in t.nodes if n.type=='VERTEX_COLOR'][0];ti=t.nodes.new('ShaderNodeTexImage');ti.image=I;ti.extension='CLIP';mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';t.links.new(ti.outputs['Alpha'],mx.inputs['Factor']);t.links.new(vcn.outputs[0],mx.inputs[6]);t.links.new(ti.outputs['Color'],mx.inputs[7]);t.links.new(mx.outputs[2],b.inputs['Base Color']);MT['cara']=m
for o in OB:
    me=bpy.data.meshes.new(o['n']);me.from_pydata(o['V'].tolist(),[],[list(f) for f in o['F']]);me.update();ob=bpy.data.objects.new(o['n'],me);S.collection.objects.link(ob);ob.parent=ao
    if o['C'] is not None: pinta(ob,o['C'])
    if o['uv'] is not None: u=np.array(o['uv'],float);bad=(u<.004).any(1)|(u>.996).any(1);u=u/[6,1];u[bad]=[.002,.99];uvs(ob,u)
    k='cara' if o['uv'] is not None and 'cara' in MT else o['m'];me.materials.append(MT.get(k,MT['tela']));me.polygons.foreach_set('use_smooth',[k!='metal']*len(me.polygons))
    vg={};g=lambda n:vg.setdefault(n,ob.vertex_groups.new(name=n) if n not in vg else vg[n])
    w=o['w'];wc=o['wc']
    for i in range(len(o['V'])):
        if wc is not None and wc[i] is not None:
            for cd,j,q in wc[i]: g(f'{cd}.{j}').add([i],float(q),'ADD')
        elif w is not None:
            r=np.asarray(w[i])
            for j in np.flatnonzero(r>.01): g(B[j]).add([i],float(r[j]),'REPLACE')
    if vg: md=ob.modifiers.new('esqueleto','ARMATURE');md.object=ao
ao.location.z=-zs
cam=bpy.data.objects.new('Camara',bpy.data.cameras.new('Camara'));S.collection.objects.link(cam);cam.location=(.9,-6.2,1.35);cam.rotation_euler=(np.radians(86.5),0,np.radians(8.2));cam.data.lens=78;S.camera=cam;S.render.resolution_x,S.render.resolution_y=900,1200
os.makedirs('/mnt/user-data/outputs/modelos',exist_ok=True);N=ID.capitalize();bpy.ops.wm.save_as_mainfile(filepath=f'/mnt/user-data/outputs/modelos/{N}.blend',compress=True);print('GUARDADO',N,len(OB),'piezas')
if len(sys.argv)>2: S.render.engine='CYCLES';S.cycles.samples=8;S.render.resolution_percentage=60;S.render.filepath='/tmp/b_'+ID+'.png';bpy.ops.render.render(write_still=True)
