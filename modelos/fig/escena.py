import bpy,math,numpy as np
from ver import *
def mundo():
    bpy.context.scene.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.44,.62,1);w.node_tree.nodes['Background'].inputs[1].default_value=.8
    for n,e,r,c in(('Sol',2.6,(.85,.05,-.62),(1,.95,.88)),('Contra',1.2,(-1.0,.1,2.5),(1,.75,.9))):
        l=bpy.data.objects.new(n,bpy.data.lights.new(n,'SUN'));l.data.energy=e;l.data.color=c;l.data.angle=.03;l.rotation_euler=r;bpy.context.scene.collection.objects.link(l)
def lin(h):
    h=h.lstrip('#');c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);return tuple(np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4))+(1,)
def mate(n,col='#ffffff',img=None,vc=False,rough=.6,metal=0,spec=.3,sheen=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=lin(col);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Specular IOR Level'].default_value=spec
    if img: i=t.nodes.new('ShaderNodeTexImage');i.image=img;t.links.new(i.outputs[0],b.inputs['Base Color'])
    if vc: a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';t.links.new(a.outputs[0],b.inputs['Base Color'])
    m.diffuse_color=lin(col);return m
def pinta(o,C):
    """C: color sRGB 0-1 por vertice"""
    C=np.asarray(C);L=np.where(C<=.04045,C/12.92,((C+.055)/1.055)**2.4);a=o.data.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([L,np.ones((len(L),1))],1).astype('f').ravel())
def uvs(o,uv):
    l=o.data.uv_layers.new(name='UV');ix=np.empty(len(o.data.loops),int);o.data.loops.foreach_get('vertex_index',ix);l.data.foreach_set('uv',np.asarray(uv)[ix].astype('f').ravel())
