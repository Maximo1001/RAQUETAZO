import sys
P_=sys.argv[1]
if P_=='4':
    from shot7 import *
else:
    from shot5 import *
import os
p=page(1920,1080);D(p)
for z in ['','piramides']:
    p.evaluate("(z)=>{GST.ui.title=false;GST.ui.zona='x';GST.ui.ir(z)}",z);p.wait_for_function("(z)=>GST.game.hub&&GST.view.pz&&(GST.view.pz.zo?GST.view.pz.zo.id:'')===z&&!document.querySelector('#viaje')",arg=z,timeout=60000);p.wait_for_timeout(1200)
    p.screenshot(path='/tmp/pz'+P_+(z or 'plaza')+'.jpg',type='jpeg',quality=85);print(P_,z or 'plaza',p.evaluate("(()=>{const V=GST.view,g=V.r.getContext(),I=V.r.info,b=new Uint8Array(4),R=V.r.render,Z=V.pz;I.autoReset=false;I.reset();const t=performance.now();for(let i=0;i<5;i++){GST.game.update(1/60);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b)}const T=performance.now()-t;const c=I.render.calls/5,tr=I.render.triangles/5|0;V.r.render=()=>{};const u=performance.now();for(let i=0;i<60;i++)GST.game.update(1/60);const w=(performance.now()-u)/60;V.r.render=R;I.autoReset=true;return [T/5|0,c,tr,'cpu ms '+w.toFixed(1),I.memory.geometries,I.memory.textures]})()"),flush=True)
print(errs[:3]);B.close()
