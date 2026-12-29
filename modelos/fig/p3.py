import sys;sys.path.insert(0,'/home/claude/fig')
from escena import *;from cara import *
limpia();mundo();im=bpy.data.images.load('/home/claude/fig/cara.png');V,F,uv=cabeza();o=malla('cabeza',V,F,mate('cara',img=im,rough=.55));uvs(o,uv)
z=.13
render('/tmp/b1.png',(0,-1.7,z),(0,0,z),100,600,640,16);render('/tmp/b2.png',(1.15,-1.25,z),(0,0,z),100,600,640,16);render('/tmp/b3.png',(1.7,0,z),(0,0,z),100,600,640,16)
