"""python3 blendj.py id : guarda <Nombre>.blend de un jefe, con piezas, color y esqueleto (cuello, brazos y colas en pose recta de modelado)"""
import sys
ID=sys.argv[1];src=open('/home/claude/fig/jefe.py').read().replace(',globals());guarda()',',globals())');exec(compile(src,'jefe.py','exec'),globals())
import bpy,os;from escena import *
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
mundo();S=bpy.context.scene;S.name=ID;S.render.engine='BLENDER_EEVEE';Z=lambda v:np.column_stack([v[:,0],-v[:,2],v[:,1]])
arm=bpy.data.armatures.new(ID+'_esqueleto');ao=bpy.data.objects.new(ID.upper(),arm);S.collection.objects.link(ao);bpy.context.view_layer.objects.active=ao;bpy.ops.object.mode_set(mode='EDIT');ao.show_in_front=True;arm.display_type='STICK'
# cada grupo de huesos se separa para que las piezas no queden unas dentro de otras
import re;gp=lambda n:re.sub(r'^([mnk][RL]).*',r'\1',n) if re.match(r'^[mn][RL]',n) else 'cab' if n in('man','pu','pa','pb','ni','ceR','ceL') else re.sub(r'_?\d+$','',n) if not n.startswith('x') else {'x':gp(next(x['par'] for x in HJ['ex'] if x['n']==n))}['x']
SF={};D0=dict(HJ['med']);sh=D0.get('sh',[1,1.4,0]);SF.update(e=(0,0,0),g=(0,0,0),cab=np.array(D0['hAt'])+[0,.35,0],c=D0.get('cu',(0,1.4,0)));k=0
for n in BN:
    g=gp(n)
    if g in SF: continue
    if g in('bR','bL','mR','mL'): s=1 if g[1]=='R' else -1;SF[g]=(s*(sh[0]+1.2),0,0) if g[0]=='b' else (s*(sh[0]+1.2),2.1,0)
    else: SF[g]=(-3.2+(k%9)*.9,3.4+(k//9)*2.0,-1.2);k+=1
for i,n in enumerate(BN): e=arm.edit_bones.new(n);h=BH[i]+np.array(SF[gp(n)],float);e.head=(h[0],-h[2],h[1]);e.tail=(h[0],-h[2],h[1]+.10)
bpy.ops.object.mode_set(mode='OBJECT');MT={k:mate(k,vc=True,rough=r,metal=m,spec=s) for k,r,m,s in(('tela',.8,0,.2),('piel',.6,0,.3),('pelo',.55,0,.35),('metal',.3,.35,.6),('plas',.45,0,.4),('brillo',.2,0,.8),('luz',.4,0,.3))}
for q in PZ:
    off=np.array(SF[gp(BN[int(q['w'][0][0])])],float);V=Z(q['v']+off);me=bpy.data.meshes.new(q['n']);me.from_pydata(V.tolist(),[],[list(map(int,f)) for f in q['f']]);me.update();ob=bpy.data.objects.new(q['n'],me);S.collection.objects.link(ob);ob.parent=ao;pinta(ob,q['c']);me.materials.append(MT.get(q['m'],MT['tela']));me.polygons.foreach_set('use_smooth',[q['m']!='metal']*len(me.polygons));vg={}
    for b,w in((q['w'][0],1-np.asarray(q['w'][2])),(q['w'][1],np.asarray(q['w'][2]))):
        for j in np.unique(b):
            g=vg.get(j) or vg.setdefault(j,ob.vertex_groups.new(name=BN[j]))
            for i in np.flatnonzero((np.asarray(b)==j)&(w>.004)): g.add([int(i)],float(w[i]),'ADD')
    md=ob.modifiers.new('esqueleto','ARMATURE');md.object=ao
N='Jefe_'+dict(dragon='Dragon',leviatan='Leviatan',vendaval='Vendaval',penon='Penon',ojo='Ojo',mamut='Mamut',duna='Duna')[ID];bpy.ops.wm.save_as_mainfile(filepath=f'/mnt/user-data/outputs/modelos/{N}.blend',compress=True);print('GUARDADO',N,len(PZ),'piezas')
