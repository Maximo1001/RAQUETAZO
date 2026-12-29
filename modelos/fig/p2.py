import sys;sys.path.insert(0,'/home/claude/fig')
from rumi_cuerpo import *;from ver import *
P,F,gr,me=rumi();print({k:np.round(v,4) for k,v in me.items()})
limpia();malla('b',P,[f for g,f in F if g=='body' or g in('helper-l-eye','helper-r-eye')]).modifiers.new('s','SUBSURF')
w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.35,.4,1)
l=bpy.data.objects.new('L',bpy.data.lights.new('L','SUN'));l.data.energy=3;l.rotation_euler=(.9,.2,-.6);bpy.context.scene.collection.objects.link(l)
z=me['m'][2]
render('/tmp/b1.png',(0,-1.6,z-.02),(0,0,z-.02),85,500,600,8);render('/tmp/b2.png',(1,-1.2,z),(0,0,z-.02),85,500,600,8);render('/tmp/b3.png',(0,-5,0),(0,0,0),75,400,600,8)
