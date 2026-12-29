from rumi import *
def monta(pose,extra=None):
    M=posa(HU,pose,HIJ);TX={'cara':mate('cara',img=bpy.data.images.load('/home/claude/fig/cara.png'),rough=.6,spec=.15),'piel':mate('piel',vc=True,rough=.55,spec=.2),'pelo':mate('pelo',vc=True,rough=.42,spec=.35),'tela':mate('tela',vc=True,rough=.8,spec=.12),'plas':mate('plas',vc=True,rough=.35,spec=.5),'metal':mate('metal',vc=True,rough=.28,metal=.55),'brillo':mate('brillo',vc=True,rough=.12,spec=.7),'negro':mate('negro',vc=True,rough=.7,spec=.1)}
    for o in OB:
        w=o['w'] if o['w'] is not None else pw(o['V']);V_=piel(o['V'],w,B,M);ob=malla(o['n'],V_,o['F'],TX[o['m']])
        if o['C'] is not None: pinta(ob,o['C'])
        if o['uv'] is not None: uvs(ob,o['uv'])
        if o['bis']: b=ob.modifiers.new('b','BEVEL');b.width=o['bis'];b.segments=2;b.limit_method='ANGLE'
        if o['sub']: ob.modifiers.new('s','SUBSURF').levels=o['sub'];ob.modifiers['s'].render_levels=o['sub']
        if o['sol']: s=ob.modifiers.new('g','SOLIDIFY');s.thickness=o['sol'];s.offset=1
        bm=bmesh.new();bm.from_mesh(ob.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(ob.data);bm.free()
    return M

def raqueta():
    """mango en el origen, a lo largo de +Z, cara mirando a -Y"""
    L=[];a=np.linspace(0,2*PI_,121);cor=lambda a,k=1.:np.stack([k*.128*np.sin(a)*(1-.10*np.cos(a)+.05*np.cos(2*a)),0*a,k*(.150*np.cos(a)-.050*np.exp(-.5*(np.minimum(np.abs(a),np.abs(a-2*PI_))/.36)**2))+.535],1)
    e=lambda x,y:(lambda t,q:np.sqrt(1/((np.cos(q)/x)**2+(np.sin(q)/y)**2)))
    v,f,t,q=tubo(cor(a),e(.0105,.0150),up=lambda p:p-[0,0,.53],m=16,cap=False);L.append((v,f,mix(np.tile(RO,(len(v),1)),hx('#ff9ad2'),.8*(np.abs(q-PI_)<.9)*(np.abs(np.sin(t*PI_*7))>.5))))
    v,f,t,q=tubo(cor(a,.905),e(.0055,.0110),up=lambda p:p-[0,0,.53],m=12,cap=False);L.append((v,f,ORO))
    for x in np.linspace(-.105,.105,13):
        p=cor(np.linspace(0,2*PI_,400),.90);z=p[np.abs(p[:,0]-x)<.0025][:,2]
        if len(z)>1 and np.ptp(z)>.02: v,f,_a,_b=tubo(np.array([[x,.001,z.min()],[x,.001,z.mean()],[x,.001,z.max()]]),.0011,up=(0,1,0),m=6);L.append((v,f,BL))
    for z in np.linspace(.400,.640,15):
        p=cor(np.linspace(0,2*PI_,600),.90);x=np.abs(p[np.abs(p[:,2]-z)<.0025][:,0])
        if len(x) and x.max()>.02: v,f,_a,_b=tubo(np.array([[-x.max(),-.001,z],[0,-.001,z],[x.max(),-.001,z]]),.0011,up=(0,1,0),m=6);L.append((v,f,BL))
    for s in(1,-1):
        v,f,t,q=tubo(spl([[s*.010,0,.225],[s*.022,0,.285],[s*.058,0,.350],[s*.085,0,.405]],16),e(.0095,.0125),up=(0,-1,0),m=14);L.append((v,f,mix(np.tile(hx('#ffd0ea'),(len(v),1)),RO,t)))
    for q in range(12):
        p=cor(np.array([q/12*2*PI_+.13]))[0]
        for y in(-.0135,.0135): v,f=elip(p+[0,y,0],(.0055,.0035,.0055),8,10);L.append((v,f,[AZ,ORO,BL][q%3]))
    v,f,t,q=tubo(np.stack([np.zeros(60),np.zeros(60),np.linspace(.0,.235,60)],1),lambda t,q:.0165*(1+.06*np.cos(q*4))-.0012*np.sin(t*PI_*26+q)+.003*(t>.93),up=(0,-1,0),m=24);L.append((v,f,mix(np.tile(BL,(len(v),1)),hx('#ff9ad2'),1.*(np.sin(t*PI_*26+q)>.15))))
    v,f,t,q=tubo(np.stack([np.zeros(8),np.zeros(8),np.linspace(-.020,.006,8)],1),lambda t,q:.0215-.004*np.abs(t-.5),up=(0,-1,0),m=24);L.append((v,f,ORO))
    cu=spl([[0,0,-.02],[.006,-.002,-.045],[-.004,.002,-.070],[.002,0,-.092]],20);v,f,t,q=tubo(cu,.0022,up=(0,1,0),m=8);L.append((v,f,RO));v,f=elip(cu[-1]+[0,0,-.016],(.018,.018,.018));L.append((v,f,ORO));v,f=elip(cu[-1]+[0,0,-.040],(.010,.010,.010));L.append((v,f,RO))
    return une(L)
def mano(s): 
    """marco de la mano en reposo: direccion, hacia el indice y palma"""
    w=bon('wrist.'+s);d=nor(bon('finger3-1.'+s)-w);c=bon('finger2-1.'+s)-bon('finger5-1.'+s);c=nor(c-(c@d)*d);n=np.cross(d,c);p=bon('finger1-2.'+s)-w
    q=bon('finger3-3.'+s)-bon('finger3-1.'+s);n=n if (q-(q@d)*d)@n>0 else -n;return d,c,n
def dedos(P_,s,g,pul=(20,15)):
    d,c,n=mano(s);ax=np.cross(d,n)
    for k in range(2,6):
        for j in range(1,4): P_[f'finger{k}-{j}.{s}']=[(ax,g[j-1]*(1+.06*(k-2)))]
    P_[f'finger1-2.{s}']=[(ax,pul[0])];P_[f'finger1-3.{s}']=[(ax,pul[1])]
HIJ={'upperarm01.L':'lowerarm01.L','upperarm01.R':'lowerarm01.R','lowerarm01.L':'wrist.L','lowerarm01.R':'wrist.R','upperleg01.L':'lowerleg01.L','upperleg01.R':'lowerleg01.R','lowerleg01.L':'foot.L','lowerleg01.R':'foot.R'}
def pose_rumi():
    p={'root':[((0,1,0),4)],'spine04':[((0,1,0),-4),((0,0,1),4)],'spine02':[((0,1,0),-6),((0,0,1),5),((1,0,0),-3)],'neck01':[((0,1,0),3)],'head':[((0,1,0),8),((0,0,1),-10),((1,0,0),3)],
     'clavicle.L':[((0,1,0),-5)],'upperarm01.L':[('dir',(.44,.10,-.89))],'lowerarm01.L':[('dir',(.10,-.60,.79))],
     'upperarm01.R':[('dir',(-.60,.22,-.77))],'lowerarm01.R':[('dir',(.62,-.22,-.75))],
     'upperleg01.R':[('dir',(-.035,.0,-1))],'lowerleg01.R':[('dir',(.0,.035,-1))],'upperleg01.L':[('dir',(.17,-.20,-.96))],'lowerleg01.L':[('dir',(.05,.20,-.98))]}
    d,c,n=mano('L');MA=((-.42,-.34,.62),(.62,.30,.74));p['wrist.L']=[('marco',(d,c),MA)];dedos(p,'L',(62,72,40),(38,36))
    d,c,n=mano('R');p['wrist.R']=[('marco',(d,c),((.52,-.62,-.52),(-.05,-.75,.62)))];dedos(p,'R',(16,24,14),(-6,8))
    p['foot.R']=[('marco',((0,-1,0),(0,0,1)),((-.24,-.97,0),(0,0,1)))];p['foot.L']=[('marco',((0,-1,0),(0,0,1)),((.40,-.92,.0),(0,0,1)))]
    return p,MA
def todo():
    p,MA=pose_rumi();M=monta(p)
    d,c,n=mano('L');A=M['wrist.L'];ce=A[:3,:3]@(bon('finger3-1.L')*.5+bon('finger4-1.L')*.5-d*.006+n*.024)+A[:3,3];z=nor(A[:3,:3]@c);y=np.array([.25,1,0.]);y=nor(y-(y@z)*z);x=np.cross(y,z);v,f,co=raqueta();v=(v-[0,0,.085])*1.12;v=v@np.stack([x,y,z],1).T+ce
    o=malla('raqueta',v,f,bpy.data.materials['plas']);pinta(o,co);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
    zs=min((ob.matrix_world@v.co).z for ob in bpy.data.objects if ob.name.startswith('zapa') for v in ob.data.vertices);return zs,M
if __name__=='__main__':
    limpia();mundo();zs,M=todo();z=O[2]+.13
    render('/tmp/b1.png',(0,-6.2,.0),(0,0,-.02),85,620,900,12);render('/tmp/b2.png',(3.8,-4.8,.3),(0,0,-.02),85,620,900,12);render('/tmp/b3.png',(.25,-2.3,z),(0,0,z-.10),85,760,900,16)
