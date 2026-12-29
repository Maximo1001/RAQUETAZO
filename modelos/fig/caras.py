"""Atlas de 6 gestos por parametros: normal, parpadeo, contenta, grito, esfuerzo, hablar. Fondo transparente."""
import numpy as np
from cara import EX,EU,EW,EH
S=1024;X=lambda x:(.5+x)*S;Y=lambda u:(1-u)*S
P_=lambda L:'M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a,b in L)
def mz(a,b,k):
    h=lambda c:np.array([int(c.lstrip('#')[i:i+2],16) for i in(0,2,4)]);return '#%02x%02x%02x'%tuple(int(v) for v in np.clip(h(a)+(h(b)-h(a))*k,0,255))
D0=dict(ojo=('#1c5a34','#3aa04e','#f0fa90'),blanco='#fffdfb',ex=EX,eu=EU,ew=EW,eh=EH,inc=.034,R=.078,pup=.42,slit=0,ab=.90,baja=.78,pest=1,tinta='#2a1522',linea='#8a4438',pliegue='#a85a4c',parpado=None,lagr=1,
 ceja='#8a5526',cg=.0150,cy=.528,ct=.030,ca=.040,cl=.225,cx=.060,casi=1,frunce=0,
 piel='#f2bd94',rubor=.34,rub='#ff6a70',pecas=0,lunar=None,nariz='#a8493f',narizd=1,
 labio='#cf3a66',labio2='#f0708c',lb=1,bw=.100,by=.146,bs='media',gb=1.,colm=0,dientes='#fffaf2',boca1='#7a1f38',
 sombra=None,vello=None,vu=.21,arrugas=0,ojeras=0,marcas=None,parche=0,brillo=1,sinboca=0,sinnariz=0,sinceja=0,sinojos=0)
def ojo(s,f,ab,n=50):
    t=np.linspace(0,1,n);xi,xo=f['ex']-f['ew']*.96,f['ex']+f['ew']*1.12;ui,uo=f['eu']-.022,f['eu']+f['inc'];eh=f['eh']
    up=np.stack([xi+(xo-xi)*t,ui+(uo-ui)*t+eh*.98*ab*np.sin(np.pi*t**.80)**.70],1);lo=np.stack([xi+(xo-xi)*t,ui+(uo-ui)*t-eh*f['baja']*np.sin(np.pi*t**1.12)**.80],1);return up*[s,1],lo*[s,1]
def gesto(e,f):
    o=[];GRD=set()
    def E(x,u,rx,ru,c,op,b):
        if b=='b0': o.append(f'<ellipse cx="{X(x):.0f}" cy="{Y(u):.0f}" rx="{rx*S:.0f}" ry="{ru*S:.0f}" fill="{c}" opacity="{op}"/>');return
        i='g'+c.lstrip('#');GRD.add((i,c));o.append(f'<ellipse cx="{X(x):.0f}" cy="{Y(u):.0f}" rx="{rx*1.45*S:.0f}" ry="{ru*1.45*S:.0f}" fill="url(#{i})" opacity="{op}"/>')
    tr=lambda L,w,c,op=1:o.append(f'<path d="{P_(L)}" stroke="{c}" stroke-width="{S*w:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>');po=lambda L,c,op=1:o.append(f'<path d="{P_(L)}Z" fill="{c}" opacity="{op}"/>');ptr=lambda L,w,c:po(np.concatenate([L+np.stack([0*L[:,0],w],1),(L-np.stack([0*L[:,0],w],1))[::-1]]),c)
    K=f['tinta'];ex0,eu0=f['ex'],f['eu'];api=dict(E=E,tr=tr,po=po,e=e)
    if f['marcas']: f['marcas'](0,**api)
    if f['vello']:
        t=np.linspace(-1,1,41);u1=.15+(f['vu']+.10-.15)*np.clip((np.abs(t)-.35)/.5,0,1)**1.3;L=np.concatenate([np.stack([t*.36,u1],1),np.stack([t[::-1]*.30,0*t+.0],1)]);o.append(f'<path d="{P_(L)}Z" fill="{f["vello"]}" opacity=".36" />');E(0,.196,.085,.012,f['vello'],.36,'b1')
    for s in(1,-1):
        if f['rubor']: E(s*(ex0+.047),.280,.075,.040,f['rub'],f['rubor'],'b2')
        if f['parpado']: E(s*(ex0+.02),eu0+.080,.100,.026,f['parpado'],.38,'b1')
        if f['ojeras']: E(s*ex0,eu0-.100,.080,.018,f['piel'] and mz(f['piel'],'#5a2a50',.5),.38,'b1')
        if f['arrugas']:
            c=mz(f['piel'],'#5a2020',.45);w=.0042+.0015*f['arrugas'];tr([(s*.070,.262),(s*.110,.225),(s*.132,.175)],w,c,.9);tr([(s*(ex0-.06),eu0-.100),(s*ex0,eu0-.118),(s*(ex0+.07),eu0-.098)],w*.9,c,.8)
            for i in range(2 if f['arrugas']<2 else 3): tr([(s*(ex0+f['ew']*1.25),eu0+.010-i*.022),(s*(ex0+f['ew']*1.6),eu0+.030-i*.034)],w*.8,c,.8)
            if s>0:
                for i in range(int(f['arrugas'])): tr([(-.13,.690+i*.036),(0,.700+i*.036),(.13,.690+i*.036)],w,c,.7)
    if not f['sinnariz']:
        for s in(1,-1): tr([(s*.012*f['narizd'],.240),(s*.024*f['narizd'],.248),(s*.038*f['narizd'],.241)],.0085,f['nariz'])
        E(0,.222,.03*f['narizd'],.008,f['nariz'],.34,'b1')
    if not f['sinboca']:
        w0,y0,g=f['bw'],f['by'],f['gb'];lb=f['lb']
        if e in(0,1):
            t=np.linspace(-1,1,25);bs=f['bs'];cv={'media':.018*np.clip(t,0,1)**1.6+.004*np.clip(-t,0,1)**2,'recta':0*t,'sonrisa':.024*np.abs(t)**1.8,'seria':-.012*np.abs(t)**1.8,'triste':-.022*np.abs(t)**1.8,'torcida':.016*t}[bs];m=np.stack([(.012 if bs=='media' else 0)+w0*t,y0+cv],1)
            if lb: u=m+np.stack([0*t,lb*(.020*(1-t**2)**.8-.006*np.exp(-(t/.16)**2))],1);l=m-np.stack([0*t,lb*.030*(1-np.abs(t)**2.2)],1);po(np.concatenate([u,m[::-1]]),f['labio']);po(np.concatenate([l,m[::-1]]),f['labio2']);E(.018,y0-.018,.022,.005,'#fff',.7*f['brillo'],'b0')
            else: tr([(-.040,y0-.036),(0,y0-.041),(.040,y0-.036)],.006,mz(f['piel'],'#6a2a28',.42),.8)
            tr(m,.0085 if lb else .0115,f['boca1'])
            if bs=='media': tr([m[-1],m[-1]+[.012,.010]],.0065,f['boca1'])
            for s in((1,-1) if f['colm']>1 else (1,) if f['colm'] else ()): po([(s*w0*.55-.012,y0+.002),(s*w0*.55+.014,y0+.004),(s*w0*.55+.002,y0+(.046 if f['colm']>1 else -.034))],f['dientes'])
        else:
            a,w,up_,dn=dict(k2=(.0,w0*1.05,.004,.082),k3=(0,w0*.70,.034,.088),k4=(0,w0*.92,.018,.040),k5=(.004,w0*.62,.012,.040))['k%d'%e];t=np.linspace(-1,1,31);c0=y0+(.012 if e==2 else .004);cu=.020 if e==2 else 0;u=np.stack([a+w*t,c0+cu*np.abs(t)**1.6+up_*(1-t**2)],1);l=np.stack([a+w*t,c0+cu*np.abs(t)**1.6-dn*(1-np.abs(t)**2.4)**.8],1);G=lambda k:np.concatenate([u+np.stack([0*t,k*(1-t**4)],1),(l-np.stack([0*t,k*1.2*(1-t**4)],1))[::-1]])
            if lb: po(G(.014*lb),f['labio'])
            o.append(f'<clipPath id="bo{e}"><path d="{P_(G(0))}Z"/></clipPath><g clip-path="url(#bo{e})"><rect width="{S}" height="{S}" fill="#4a1026"/>');E(a,c0-dn,w*.62,dn*.42,'#e8657c',1,'b0');th=.030 if e==4 else .024;po(np.concatenate([u+[0,.02],(u-[0,th])[::-1]]),f['dientes'])
            if e==4: po(np.concatenate([l-[0,.02],(l+[0,.020])[::-1]]),f['dientes'])
            for s in((1,-1) if f['colm'] else ()): po([(s*w*.62-.012,c0+.010),(s*w*.62+.014,c0+.012),(s*w*.60,c0-.040)],f['dientes'])
            o.append('</g>');tr(np.concatenate([G(0),G(0)[:1]]),.0065 if lb else .0095,f['boca1'])
            if f['colm']>1:
                for s in(1,-1): po([(s*w*.70-.012,c0-dn*.5),(s*w*.70+.014,c0-dn*.5),(s*w*.72,c0+.050)],f['dientes'])
    if f['pecas']:
        for s in(1,-1):
            for x,u in [(.11,.312),(.142,.294),(.170,.314),(.06,.300)][:f['pecas']]: o.append(f'<circle cx="{X(s*x):.0f}" cy="{Y(u):.0f}" r="{S*.0038:.1f}" fill="{mz(f["piel"],"#a03a28",.55)}"/>')
    for s in((1,-1) if not f['sinojos'] else ()):
        if f['parche']==s: continue
        ab=f['ab']*{0:1,3:1.20,4:.74,5:1.0}.get(e,1);A,B=ojo(s,f,ab);pe=f['pest'];ew=f['ew']
        if e in(1,2):
            t=np.linspace(0,1,40);xi,xo=ex0-ew*.98,ex0+ew*1.14;c=np.stack([s*(xi+(xo-xi)*t),eu0+(-.040 if e==1 else -.020)+(-.034 if e==1 else .066)*np.sin(np.pi*t)*f['eh']/EH+.030*t],1);w=(.006+.013*np.sin(np.pi*np.clip(t*.85+.15,0,1)))*(1 if pe else .8);po(np.concatenate([c+np.stack([0*t,w],1),(c-np.stack([0*t,w*.5],1))[::-1]]),K)
            for i,l_ in(((28,.030),(34,.036),(39,.040)) if pe else ()): tr([c[i],c[i]+[s*l_*.9,(-.4 if e==1 else .55)*l_]],.0085,K)
        else:
            cid=f'e{e}{s+1}';o.append(f'<clipPath id="{cid}"><path d="{P_(np.concatenate([A,B[::-1]]))}Z"/></clipPath><g clip-path="url(#{cid})"><rect width="{S}" height="{S}" fill="{f["blanco"]}"/>');x=s*(ex0-.002)+.004;u=eu0+(.012 if e!=3 else .006);R=f['R']*(1 if e!=3 else .82);c1=f['ojo'][0]
            if R>0:
                o.append(f'<ellipse cx="{X(x):.0f}" cy="{Y(u):.0f}" rx="{R*S:.0f}" ry="{R*1.12*S:.0f}" fill="{mz(c1,"#0a0a18",.5)}"/><ellipse cx="{X(x):.0f}" cy="{Y(u):.0f}" rx="{R*.86*S:.0f}" ry="{R*.98*S:.0f}" fill="url(#ir)"/>')
                if f['slit']: o.append(f'<ellipse cx="{X(x):.0f}" cy="{Y(u):.0f}" rx="{R*.16*S:.0f}" ry="{R*.90*S:.0f}" fill="#0c0c18"/>')
                elif f['pup']: o.append(f'<ellipse cx="{X(x):.0f}" cy="{Y(u):.0f}" rx="{R*f["pup"]*S:.0f}" ry="{R*f["pup"]*1.19*S:.0f}" fill="#0c0c18"/>')
            o.append(f'<path d="{P_(np.concatenate([A+[0,.03],(A-[0,.024])[::-1]]))}Z" fill="#5a4a8a" opacity=".45"/>')
            if f['brillo']: o.append(f'<ellipse cx="{X(x-.024):.0f}" cy="{Y(u+.030*f["eh"]/EH):.0f}" rx="{R*.28*S:.0f}" ry="{R*.32*S:.0f}" fill="#fff"/><circle cx="{X(x+.030):.0f}" cy="{Y(u-.028*f["eh"]/EH):.0f}" r="{R*.14*S:.0f}" fill="#fff"/>')
            o.append('</g>');tr(B[8:],.0065,f['linea']);t=np.linspace(0,1,len(A));w=(.004+.019*np.sin(np.pi*np.clip(t*.80+.16,0,1))**1.1)*(1 if pe else .72);po(np.concatenate([A+np.stack([0*t,w],1),(A-np.stack([0*t,w*.25],1))[::-1]]),K)
            for i,l_,q in(((49,.060,.62),(44,.050,.80),(38,.036,1.0)) if pe>0 else ()): b=A[i]+[0,.006];l_*=pe;po([b+[-s*.010,.004],b+[s*l_*.75,l_*q],b+[s*.008,-.008]],K)
            tr(A[8:44]+np.stack([0*t[8:44],.026+.010*np.sin(np.pi*np.linspace(0,1,36))],1),.0055,f['pliegue'],.9)
        if f['sinceja']: continue
        t=np.linspace(0,1,24);d=f['casi'];al={0:.012*d if s>0 else -.010*d,1:.006*d if s>0 else -.010*d,2:.030,3:.042,4:-.020,5:.016*d if s>0 else -.004*d}[e];ti=f['ct']+{0:.010*d if s<0 else -.004*d,3:-.030,4:.045,2:-.030}.get(e,0);cx=s*(f['cx']+f['cl']*t);cu=f['cy']+al+ti*(t-.25)+f['ca']*np.sin(np.pi*(t*.80+.06))-.020*t**2;th=f['cg']*np.sin(np.pi*(t*.86+.12))**.7*(1-t*.45);po(np.concatenate([np.stack([cx,cu+th],1),np.stack([cx,cu-th],1)[::-1]]),f['ceja'])
    if f['frunce'] or (e==4 and not f['sinceja']):
        for s in(1,-1): tr([(s*.022,eu0+.055),(s*.018,eu0+.100)],.006,mz(f['piel'],'#5a2020',.5),.8)
    if f['lunar']: o.append(f'<circle cx="{X(f["lunar"][0]):.0f}" cy="{Y(f["lunar"][1]):.0f}" r="{S*.0060:.1f}" fill="#5a2a24"/>')
    if f['marcas']: f['marcas'](1,**api)
    gs=''.join(f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}"/><stop offset=".45" stop-color="{c}" stop-opacity=".75"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for i,c in GRD);c=f['ojo']
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}" style="position:absolute;left:0;top:0"><defs>{gs}<linearGradient id="ir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c[0]}"/><stop offset=".40" stop-color="{c[1]}"/><stop offset=".72" stop-color="{mz(c[1],c[2],.45)}"/><stop offset="1" stop-color="{c[2]}"/></linearGradient></defs>{"".join(o)}</svg>'
def guarda(ruta,**k):
    """dibuja el atlas y lo guarda en webp"""
    import cairosvg,io
    from PIL import Image
    f={**D0,**k};im=Image.new('RGBA',(512*6,512))
    for e in range(6): im.paste(Image.open(io.BytesIO(cairosvg.svg2png(gesto(e,f).encode(),output_width=512))).convert('RGBA'),(e*512,0))
    im.save(ruta,quality=90,method=4);return im
HOMBRE=dict(pest=0,parpado=None,rubor=.16,lb=0,ceja='#3a2418',cg=.021,cy=.516,ca=.024,ct=.026,cl=.240,cx=.048,eh=EH*.80,ew=EW*.94,R=.066,inc=.020,bs='media',bw=.105,by=.140,boca1='#6a2430',nariz='#8a3a30',narizd=1.25,ab=.88)
