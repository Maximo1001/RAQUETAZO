"""Cabeza estilizada por perfiles + textura de cara pintada (SVG)."""
import numpy as np
from scipy.interpolate import PchipInterpolator as PI
H=.272  # barbilla a coronilla
U =[0,.035,.09,.17,.27,.38,.48,.58,.70,.80,.88,.945,.985,1]
WX=[.072,.138,.208,.276,.328,.358,.366,.366,.366,.350,.304,.216,.115,0]
YF=[.262,.303,.318,.322,.334,.342,.340,.352,.352,.322,.262,.180,.095,0]
YB=[.06,.09,.15,.24,.345,.425,.470,.490,.485,.445,.375,.265,.140,0]
wx,yf,yb=PI(U,WX),PI(U,YF),PI(U,YB)
EX,EU,EW,EH=.168,.408,.108,.086     # ojo: centro, semiancho, semialto (en H)
g=lambda d,s:np.exp(-.5*(d/s)**2)
def sup(a,u,f=True):
    """a: 0 frente, crece hacia +x. Devuelve x,y,z en unidades de H (frente = -y)"""
    s,c=np.sin(a),np.cos(a);w=wx(u);fr=yf(u);bk=yb(u);n=np.where(c>0,.86,1.)
    x=w*np.sign(s)*np.abs(s)**np.where(c>0,.94,1.);y=np.where(c>0,-fr*np.abs(c)**n,bk*np.abs(c))
    if f:
        F=np.where(c>0,1.,0.)*np.clip(c*3,0,1);ax=np.abs(x);d=0
        # nariz: puente fino y punta respingona
        d=d+.044*g(x,.026)*np.where(u>.268,g(u-.268,.034),g(u-.268,.017))+.013*g(x,.020)*np.clip((u-.27)/.05,0,1)*np.clip((.47-u)/.12,0,1)
        d=d+.007*g(ax-.028,.014)*g(u-.254,.013)
        # labios
        d=d+.024*g(x,.062)*g(u-.147,.034)+.012*g(ax-.018,.024)*g(u-.160,.011)+.017*g(x,.036)*g(u-.131,.012)-.012*g(x,.070)*g(u-.1455,.0042)-.008*g(ax-.080,.012)*g(u-.150,.012)-.008*g(x,.05)*g(u-.108,.013)+.010*g(x,.045)*g(u-.055,.03)
        # cuenca, parpado y mofletes
        e=np.sqrt(((ax-EX)/.115)**2+((u-EU)/.090)**2);d=d-.022*np.exp(-.5*(e/.62)**4)+.010*g(ax-EX,.08)*g(u-(EU+.083),.016)+.010*g(ax-.19,.06)*g(u-.29,.05)+.008*g(ax-.15,.09)*g(u-.565,.03)
        y=y-d*F
    return np.stack([x,y,u],-1)
def cabeza(na=132,nu=118):
    t=np.linspace(0,1,nu);u=1-(1-t)**1.0;u=np.sort(np.concatenate([np.linspace(0,.6,int(nu*.72)),np.linspace(.6,1,nu-int(nu*.72)+1)[1:]]))
    q=np.linspace(-1,1,na,endpoint=False);a=np.pi*np.sign(q)*np.abs(q)**1.35
    A,UU=np.meshgrid(a,u);P=sup(A,UU);n=len(u);V=P.reshape(-1,3)*H;F=[]
    for i in range(n-1):
        for j in range(na): k=(j+1)%na;F.append((i*na+j,i*na+k,(i+1)*na+k,(i+1)*na+j))
    V=np.concatenate([V,[[0,.0,.02*H]]]);c=len(V)-1
    F+=[(c,(j+1)%na,j) for j in range(na)]
    uv=np.stack([np.where(V[:,1]<.004,.5+V[:,0]/H,.5+np.sign(V[:,0])*.48),V[:,2]/H],1);return V,F,uv
def almendra(n=60,s=1):
    """contorno del ojo en (x,u); de la comisura interior a la exterior por arriba y vuelta"""
    t=np.linspace(0,1,n);xi,xo=EX-EW*.96,EX+EW*1.08;ui,uo=EU-.016,EU+.020
    up=np.stack([xi+(xo-xi)*t,ui+(uo-ui)*t+EH*1.02*np.sin(np.pi*t**.86)**.72],1);lo=np.stack([xi+(xo-xi)*t,ui+(uo-ui)*t-EH*.80*np.sin(np.pi*t**1.12)**.80],1)
    return up*[s,1],lo*[s,1]
def en(x,u,f=0):
    """punto de la superficie de la cara en (x,u) con separacion f"""
    w=wx(u);r=np.clip(np.abs(x)/w,0,.999)**(1/.94);a=np.arcsin(r)*np.sign(x);p=sup(a,u);return np.stack([p[...,0],p[...,1]-f,p[...,2]],-1)*H
def svg(S=2048):
    X=lambda x:(.5+x)*S;Y=lambda u:(1-u)*S;o=[]
    pth=lambda L:'M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a,b in L)
    d='''<defs><filter id="b1" x="-150%%" y="-150%%" width="400%%" height="400%%"><feGaussianBlur stdDeviation="%d"/></filter><filter id="b2" x="-150%%" y="-150%%" width="400%%" height="400%%"><feGaussianBlur stdDeviation="%d"/></filter><filter id="b3" x="-150%%" y="-150%%" width="400%%" height="400%%"><feGaussianBlur stdDeviation="%d"/></filter>
<linearGradient id="ir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#173d2a"/><stop offset=".38" stop-color="#2f8a4a"/><stop offset=".72" stop-color="#7fd05a"/><stop offset="1" stop-color="#e9f58e"/></linearGradient>
<linearGradient id="la" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8567e"/><stop offset="1" stop-color="#f47f98"/></linearGradient></defs>'''%(S*.004,S*.016,S*.034)
    o.append(f'<rect width="{S}" height="{S}" fill="#f6c49c"/>')
    E=lambda x,u,rx,ru,c,op,f:o.append(f'<ellipse cx="{X(x):.0f}" cy="{Y(u):.0f}" rx="{rx*S:.0f}" ry="{ru*S:.0f}" fill="{c}" opacity="{op}" filter="url(#{f})"/>')
    # luces y sombras pintadas
    E(0,.0,.30,.055,'#c97b62',.75,'b3');E(0,.70,.40,.10,'#ffdcb8',.55,'b3');E(0,.95,.6,.13,'#d58f6c',.7,'b3')
    for s in(1,-1):
        E(s*.36,.36,.075,.26,'#d98c70',.62,'b3');E(s*.205,.285,.085,.048,'#ff7f7a',.50,'b3');E(s*.185,.315,.05,.018,'#ffe6cc',.55,'b2');E(s*EX,EU+.070,.115,.040,'#d9866c',.50,'b2');E(s*(EX+.03),EU+.062,.085,.022,'#ff8fb4',.55,'b2')
    E(0,.305,.014,.075,'#ffe8d0',.75,'b2');E(0,.268,.016,.012,'#fff2e4',.9,'b1');E(0,.262,.040,.022,'#f58f7e',.35,'b2')
    for s in(1,-1): o.append(f'<path d="M{X(s*.016):.0f} {Y(.2405):.0f}Q{X(s*.028):.0f} {Y(.247):.0f} {X(s*.036):.0f} {Y(.2405):.0f}" stroke="#a8493f" stroke-width="{S*.0052:.1f}" stroke-linecap="round" fill="none"/>')
    E(0,.222,.03,.008,'#d98a70',.45,'b1')
    # boca: sonrisa de medio lado
    up=[(-.092,.1640),(-.050,.1650),(-.018,.1705),(0,.1660),(.018,.1705),(.052,.1660),(.100,.1725)];mid=[(.058,.1480),(.024,.1420),(0,.1425),(-.024,.1415),(-.056,.1465)];low=[(.062,.1325),(.027,.1165),(0,.1135),(-.027,.1165),(-.060,.1315)]
    sm=lambda L:'M%.1f %.1f'%(X(L[0][0]),Y(L[0][1]))+''.join('Q%.1f %.1f %.1f %.1f'%(X(L[i][0]),Y(L[i][1]),X((L[i][0]+L[min(i+1,len(L)-1)][0])/2 if i<len(L)-2 else L[-1][0]),Y((L[i][1]+L[min(i+1,len(L)-1)][1])/2 if i<len(L)-2 else L[-1][1])) for i in range(1,len(L)-1))
    E(0,.104,.045,.009,'#c9785f',.55,'b1')
    o.append(f'<path d="{sm(up)}L{sm([up[-1]]+mid+[up[0]])[1:]}Z" fill="#d9416c"/><path d="{sm([up[-1]]+low+[up[0]])}L{sm([up[0]]+mid[::-1]+[up[-1]])[1:]}Z" fill="url(#la)"/>')
    o.append(f'<path d="{sm([(-.103,.1700)]+[up[0]]+mid[::-1]+[up[-1],(.112,.1800)])}" stroke="#7a1f38" stroke-width="{S*.0058:.1f}" stroke-linecap="round" fill="none"/>')
    E(.010,.1275,.022,.0042,'#fff',.85,'b1');E(-.012,.1625,.010,.0022,'#ffd0dc',.9,'b1');E(.120,.180,.006,.011,'#c06a58',.6,'b1')
    for s in(1,-1):
        A,B=almendra(60,s);poly=pth(np.concatenate([A,B[::-1]]))+'Z';cid='c%d'%(s+1)
        o.append(f'<clipPath id="{cid}"><path d="{poly}"/></clipPath><g clip-path="url(#{cid})"><path d="{poly}" fill="#fdfaff"/>')
        ex=s*EX+.004-(.006*s);eu=EU+.004;R=.0745
        o.append(f'<ellipse cx="{X(ex):.0f}" cy="{Y(eu):.0f}" rx="{R*S:.0f}" ry="{R*1.12*S:.0f}" fill="#123026"/><ellipse cx="{X(ex):.0f}" cy="{Y(eu):.0f}" rx="{R*.90*S:.0f}" ry="{R*1.02*S:.0f}" fill="url(#ir)"/>')
        for i in range(26):
            q=i/26*2*np.pi;r0,r1=.45,.82+.08*(i%2);o.append(f'<path d="M{X(ex+R*r0*np.cos(q)):.0f} {Y(eu+R*1.1*r0*np.sin(q)):.0f}L{X(ex+R*r1*np.cos(q)):.0f} {Y(eu+R*1.1*r1*np.sin(q)):.0f}" stroke="{"#d8f08a" if np.sin(q)<-.1 else "#1f5a38"}" stroke-width="{S*.0024:.1f}" opacity=".5"/>')
        o.append(f'<ellipse cx="{X(ex):.0f}" cy="{Y(eu):.0f}" rx="{R*.44*S:.0f}" ry="{R*.52*S:.0f}" fill="#0c1c18"/>')
        o.append(f'<path d="{pth(A)}L{X(A[-1][0]):.0f} {Y(A[-1][1]-.03):.0f}L{pth(A[::-1]-np.array([0,.032]))[1:]}Z" fill="#5a4a8a" opacity=".42" filter="url(#b1)"/>')
        o.append(f'<ellipse cx="{X(ex-.021):.0f}" cy="{Y(eu+.030):.0f}" rx="{.0175*S:.0f}" ry="{.0205*S:.0f}" fill="#fff"/><circle cx="{X(ex+.026):.0f}" cy="{Y(eu-.027):.0f}" r="{.0080*S:.0f}" fill="#fff" opacity=".95"/><circle cx="{X(ex+.031):.0f}" cy="{Y(eu+.012):.0f}" r="{.0042*S:.0f}" fill="#fff" opacity=".8"/></g>')
        # linea de abajo, pestañas de abajo y pliegue
        o.append(f'<path d="{pth(B[10:])}" stroke="#8a4438" stroke-width="{S*.0042:.1f}" fill="none" stroke-linecap="round"/>')
        for i,l in((40,.016),(46,.019),(52,.020)): o.append(f'<path d="M{X(B[i][0]):.0f} {Y(B[i][1]):.0f}L{X(B[i][0]+s*l*.6):.0f} {Y(B[i][1]-l):.0f}" stroke="#4a2430" stroke-width="{S*.0036:.1f}" stroke-linecap="round"/>')
        o.append(f'<path d="{pth(A[6:56]*[1,1]+np.array([[0,.018+.008*np.sin(np.pi*i/50)] for i in range(50)]))}" stroke="#a85a4c" stroke-width="{S*.0044:.1f}" fill="none" stroke-linecap="round" opacity=".85"/>')
        # base de la pestaña, la malla va encima
        o.append(f'<path d="{pth(A)}" stroke="#2a1522" stroke-width="{S*.0115:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        # ceja
        t=np.linspace(0,1,24);cx=s*(.066+.215*t);cu=.540+.045*np.sin(np.pi*(t*.80+.06))-.012*t+(.008 if s>0 else 0);th=.0125*np.sin(np.pi*(t*.86+.12))**.7*(1-t*.45)
        o.append(f'<path d="{pth(np.concatenate([np.stack([cx,cu+th],1),np.stack([cx,cu-th],1)[::-1]]))}Z" fill="#96602e"/>')
        for i,(fx,fu) in enumerate([(.10,.318),(.125,.300),(.150,.322),(.172,.296),(.06,.300)]): o.append(f'<circle cx="{X(s*fx+.004*i*s):.0f}" cy="{Y(fu+.003*s):.0f}" r="{S*(.0024+.0006*(i%2)):.1f}" fill="#c97558" opacity=".75"/>')
    o.append(f'<circle cx="{X(.108):.0f}" cy="{Y(.112):.0f}" r="{S*.0040:.1f}" fill="#5a2a24"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{d}{"".join(o)}</svg>'
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    s=svg()
    with sync_playwright() as P:
        b=P.chromium.launch();p=b.new_page(viewport={'width':2048,'height':2048});p.set_content(f'<body style="margin:0">{s}</body>');p.screenshot(path='/home/claude/fig/cara.png');b.close()
