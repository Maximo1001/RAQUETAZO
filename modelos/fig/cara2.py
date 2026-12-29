"""Atlas de 6 gestos (normal, parpadeo, contenta, grito, esfuerzo, hablar) con fondo transparente para el juego"""
import numpy as np,sys
from cara import *
S=1024;INK='#2a1522'
X=lambda x:(.5+x)*S;Y=lambda u:(1-u)*S
P_=lambda L:'M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a,b in L)
def ojo(s,ab=1.,baja=0.,n=50):
    t=np.linspace(0,1,n);xi,xo=EX-EW*.96,EX+EW*1.12;ui,uo=EU-.022,EU+.034
    up=np.stack([xi+(xo-xi)*t,ui+(uo-ui)*t+EH*.98*ab*np.sin(np.pi*t**.80)**.70-baja*np.sin(np.pi*t)],1);lo=np.stack([xi+(xo-xi)*t,ui+(uo-ui)*t-EH*.78*np.sin(np.pi*t**1.12)**.80],1);return up*[s,1],lo*[s,1]
def gesto(e):
    o=[];E=lambda x,u,rx,ru,c,op,f:o.append(f'<ellipse cx="{X(x):.0f}" cy="{Y(u):.0f}" rx="{rx*S:.0f}" ry="{ru*S:.0f}" fill="{c}" opacity="{op}" filter="url(#{f})"/>')
    tr=lambda L,w,c,op=1:o.append(f'<path d="{P_(L)}" stroke="{c}" stroke-width="{S*w:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')
    po=lambda L,c,x='':o.append(f'<path d="{P_(L)}Z" fill="{c}" {x}/>')
    for s in(1,-1): E(s*.215,.280,.075,.040,'#ff6a70',.34 if e!=2 else .40,'b2');E(s*(EX+.02),EU+.080,.100,.026,'#ff86ac',.36,'b1')
    for s in(1,-1): tr([(s*.012,.240),(s*.024,.248),(s*.036,.241)],.0085,'#a8493f')
    E(0,.222,.03,.008,'#d98a70',.38,'b1')
    # boca
    if e in(0,1):
        t=np.linspace(-1,1,25);m=np.stack([.012+.100*t,.146+.018*np.clip(t,0,1)**1.6+.004*np.clip(-t,0,1)**2],1);u=m+np.stack([0*t,.020*(1-np.abs(t)**2)**.8-.006*np.exp(-(t/.16)**2)],1);l=m-np.stack([0*t,.030*(1-np.abs(t)**2.2)],1)
        po(np.concatenate([u,m[::-1]]),'#cf3a66');po(np.concatenate([l,m[::-1]]),'#f0708c');tr(m,.0085,'#7a1f38');tr([m[-1],m[-1]+[.012,.010]],.0065,'#7a1f38');E(.018,.128,.022,.005,'#fff',.8,'b0')
    else:
        a,w,up_,dn=dict(k2=(.0,.105,.004,.082),k3=(0,.068,.034,.088),k4=(0,.090,.018,.040),k5=(.004,.060,.012,.040))['k%d'%e];t=np.linspace(-1,1,31);c0=.158 if e==2 else .150;cu=.020 if e==2 else 0
        u=np.stack([a+w*t,c0+cu*np.abs(t)**1.6+up_*(1-t**2)],1);l=np.stack([a+w*t,c0+cu*np.abs(t)**1.6-dn*(1-np.abs(t)**2.4)**.8],1);g=lambda k:np.concatenate([u+np.stack([0*t,k*(1-t**4)],1),(l-np.stack([0*t,k*1.2*(1-t**4)],1))[::-1]])
        po(g(.014),'#d9416c');o.append(f'<clipPath id="bo{e}"><path d="{P_(g(0))}Z"/></clipPath><g clip-path="url(#bo{e})"><rect width="{S}" height="{S}" fill="#4a1026"/>');E(a,c0-dn*1.0,w*.62,dn*.42,'#e8657c',1,'b0')
        th=.030 if e==4 else .024;o.append(f'<path d="{P_(np.concatenate([u+[0,.02],(u-[0,th])[::-1]]))}Z" fill="#fffaf2"/>')
        if e==4: o.append(f'<path d="{P_(np.concatenate([l-[0,.02],(l+[0,.020])[::-1]]))}Z" fill="#fffaf2"/>')
        o.append('</g>');tr(np.concatenate([g(0),g(0)[:1]]),.0065,'#7a1f38')
    for s in(1,-1):
        ab={0:.90,3:1.10,4:.66,5:.92}.get(e,1);A,B=ojo(s,ab)
        if e in(1,2):
            t=np.linspace(0,1,40);xi,xo=EX-EW*.98,EX+EW*1.14
            c=np.stack([s*(xi+(xo-xi)*t),EU+(-.040 if e==1 else -.020)+(-.034 if e==1 else .066)*np.sin(np.pi*t)+.030*t],1);w=.006+.013*np.sin(np.pi*np.clip(t*.85+.15,0,1));po(np.concatenate([c+np.stack([0*t,w],1),(c-np.stack([0*t,w*.5],1))[::-1]]),INK)
            for i,l_ in((28,.030),(34,.036),(39,.040)): tr([c[i],c[i]+[s*l_*.9,(-.4 if e==1 else .55)*l_]],.0085,INK)
        else:
            cid=f'e{e}{s+1}';o.append(f'<clipPath id="{cid}"><path d="{P_(np.concatenate([A,B[::-1]]))}Z"/></clipPath><g clip-path="url(#{cid})"><rect width="{S}" height="{S}" fill="#fffdfb"/>')
            ex=s*(EX-.002)+.004;eu=EU+(.012 if e!=3 else .006);R=.078 if e!=3 else .064
            o.append(f'<ellipse cx="{X(ex):.0f}" cy="{Y(eu):.0f}" rx="{R*S:.0f}" ry="{R*1.12*S:.0f}" fill="#0f3326"/><ellipse cx="{X(ex):.0f}" cy="{Y(eu):.0f}" rx="{R*.86*S:.0f}" ry="{R*.98*S:.0f}" fill="url(#ir)"/><ellipse cx="{X(ex):.0f}" cy="{Y(eu):.0f}" rx="{R*.42*S:.0f}" ry="{R*.50*S:.0f}" fill="#0c1c18"/>')
            o.append(f'<path d="{P_(np.concatenate([A+[0,.03],(A-[0,.024])[::-1]]))}Z" fill="#5a4a8a" opacity=".45"/>')
            o.append(f'<ellipse cx="{X(ex-.024):.0f}" cy="{Y(eu+.030):.0f}" rx="{.022*S:.0f}" ry="{.025*S:.0f}" fill="#fff"/><circle cx="{X(ex+.030):.0f}" cy="{Y(eu-.030):.0f}" r="{.011*S:.0f}" fill="#fff"/></g>')
            tr(B[8:],.0065,'#8a4438')
            t=np.linspace(0,1,len(A));w=.004+.019*np.sin(np.pi*np.clip(t*.80+.16,0,1))**1.1;po(np.concatenate([A+np.stack([0*t,w],1),(A-np.stack([0*t,w*.25],1))[::-1]]),INK)
            for i,l_,q in((49,.060,.62),(44,.050,.80),(38,.036,1.0)): b=A[i]+[0,.006];po([b+[-s*.010,.004],b+[s*l_*.75,l_*q],b+[s*.008,-.008]],INK)
            tr(A[8:44]+np.stack([0*t[8:44],.026+.010*np.sin(np.pi*np.linspace(0,1,36))],1),.0055,'#a85a4c',.9)
            for i,l_ in((36,.018),(43,.022)): tr([B[i],B[i]+[s*l_*.7,-l_]],.005,'#4a2430')
        # cejas: una mas alta que la otra, con intencion
        t=np.linspace(0,1,24);al={0:.012 if s>0 else -.010,1:.006 if s>0 else -.010,2:.030,3:.042,4:-.020,5:.016 if s>0 else -.004}[e];ti={0:.040 if s<0 else .026,3:.0,4:.075,2:.0}.get(e,.03)
        cx=s*(.060+.225*t);cu=.528+al+ti*(t-.25)+.040*np.sin(np.pi*(t*.80+.06))-.020*t**2;th=.0150*np.sin(np.pi*(t*.86+.12))**.7*(1-t*.45);po(np.concatenate([np.stack([cx,cu+th],1),np.stack([cx,cu-th],1)[::-1]]),'#8a5526')
        for fx,fu in[(.11,.312),(.142,.294),(.170,.314)]: o.append(f'<circle cx="{X(s*fx):.0f}" cy="{Y(fu):.0f}" r="{S*.0036:.1f}" fill="#c97558"/>')
    o.append(f'<circle cx="{X(.120):.0f}" cy="{Y(.108):.0f}" r="{S*.0060:.1f}" fill="#5a2a24"/>')
    F=lambda i,d:f'<filter id="{i}" x="-150%" y="-150%" width="400%" height="400%"><feGaussianBlur stdDeviation="{S*d:.1f}"/></filter>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}" style="position:absolute;left:{e*S}px;top:0"><defs>{F("b0",.002)}{F("b1",.012)}{F("b2",.030)}<linearGradient id="ir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c5a34"/><stop offset=".40" stop-color="#3aa04e"/><stop offset=".72" stop-color="#86da58"/><stop offset="1" stop-color="#f0fa90"/></linearGradient></defs>{"".join(o)}</svg>'
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    from PIL import Image
    with sync_playwright() as P:
        b=P.chromium.launch();p=b.new_page(viewport={'width':S*6,'height':S});p.set_content('<body style="margin:0;background:transparent">'+''.join(gesto(e) for e in range(6))+'</body>');p.screenshot(path='/tmp/cara6.png',omit_background=True);b.close()
    im=Image.open('/tmp/cara6.png').resize((512*6,512),Image.LANCZOS);im.save(sys.argv[1] if len(sys.argv)>1 else '/tmp/rumi.webp',quality=92,method=6);bg=Image.new('RGB',im.size,'#f2bd94');bg.paste(im,(0,0),im);bg.save('/tmp/cara6v.jpg')
