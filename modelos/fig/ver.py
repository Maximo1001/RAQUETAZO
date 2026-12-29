import bpy,math
from mathutils import Vector
def limpia():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def malla(n,V,F,mat=None,suave=True):
    m=bpy.data.meshes.new(n);m.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F]);m.update();o=bpy.data.objects.new(n,m);bpy.context.scene.collection.objects.link(o)
    if suave: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    if mat: m.materials.append(mat)
    return o
def render(out,cam,look,lens=60,w=500,h=800,s=12,eng='CYCLES'):
    S=bpy.context.scene;S.render.engine=eng;c=bpy.data.objects.get('Cam')
    if not c: c=bpy.data.objects.new('Cam',bpy.data.cameras.new('Cam'));S.collection.objects.link(c)
    c.location=cam;c.rotation_euler=(Vector(look)-Vector(cam)).to_track_quat('-Z','Y').to_euler();c.data.lens=lens;S.camera=c
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=s;S.cycles.use_denoising=False;S.render.filepath=out;bpy.ops.render.render(write_still=True)
