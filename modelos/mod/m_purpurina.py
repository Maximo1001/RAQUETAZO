from kit import *
# Johnny Purpurina, desde cero: rey de la pista en 1981. Traje blanco, capa de ondas setenteras, cuello de pelo, afro perfecto y plataformas con la pista de baile dentro.
BASE=dict(g='m',mus=.55,peso=.20,pier=.75,hom=.55,cint=.55,H=.285,mano=.6,carisma=dict(cab=1.36,baja=.012,pecho=[1.10,1.08],tripa=[1.0,1.0],cadera=[1.0,1.0],brazo=1.04,mano=1.18,pierna=1.0,pie=1.15))
TOPE=58000
TRIS=dict(cenidoCuello=1000,Cara=8500,Tronco=3300,Pecho=1600,Dientes=560,FondoBoca=120,Ojo=1100,Brillo=120,ParpadoA=420,ParpadoB=260,Ceja=180,Bigote=560,NucleoAfro=420,Peine=400,Gafas=1000,Pendiente1=160,Pendiente2=160,VivosChaqueta=500,Tirilla=240,Cadenas=1100,Medallon=252,AlmaMedallon=260,Cinturon=560,Hebilla=580,GemasCinto=560,Micro=480,Manga=520,Mano=1400,Una1=40,Una2=40,Una3=40,Una4=40,Una5=40,Anillo1=220,Anillo2=220,Anillo3=220,Pulseras=260,Pantalon=900,Base=220,Pista1=220,Pista2=220,Tapa=220,Zapato=800,EstrellaZapato=180)
PI=pal('#3c1a18','#6e3a28','#a0603c','#cc8a56','#f0bc84');BL=pal('#6a5cae','#a89ce0','#ece6fc','#ffffff','#ffffff');PE=pal('#120a14','#24141c','#3e2428','#6a4038','#a06a50')
OR,O2,ON,MG,RS,NA,AM,CR,TU,MO,NE='#f6b52e','#fff0a0','#a8641a','#e01c80','#ff6ab8','#ff7a1c','#ffd23a','#fff2d4','#1cb8b0','#4a1c7a','#140c18'
GESTOS=lambda:dict(man=E(0,-.015,.085),par=E(0,-.1055,.1505))
LA=((1,'L'),(-1,'R'));JUSTO=400.
def tr(edges,n=2,e=.0012):
    P=[];I=[]
    for k in range(len(edges)-1):
        m=n[k] if hasattr(n,'__len__') else n;q=np.linspace(edges[k]+(e if k else 0),edges[k+1]-(e if k<len(edges)-2 else 0),m+1);P+=list(q);I+=[k]*(m+1)
    return P,I
def m3(f,U,W,fuera,gros=0,cierra=False):
    nu,nv=len(U),len(W);V=np.array([f(u,w) for w in W for u in U]);F=[(i*nu+j,i*nu+j+1,(i+1)*nu+j+1,(i+1)*nu+j) for i in range(nv-1) for j in range(nu-1)]
    if (nrm(V,F)*fuera(V)).sum(1).mean()<0: F=[q[::-1] for q in F]
    if gros<0: F=[q[::-1] for q in F]
    if gros: N=nrm(V,F);V=V+N*(abs(gros) if gros<0 else gros)
    return V,F,np.tile(np.arange(nu),nv),np.repeat(np.arange(nv),nu)
def tono(N,a,b): return mix(hx(a),hx(b),np.clip(N[:,2]*.55+.45,0,1))
PA,PB='#985838','#b87449'
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def estrella(c,R,r,g,col,borde=None,gb=.003,q=.46,n=5,gi=0): return lamina([(sin(pi*i/n+gi)*(r if i%2==0 else r*q),cos(pi*i/n+gi)*(r if i%2==0 else r*q)) for i in range(2*n)],c,R,g,col,borde,gb)
def bz(x): return .0645+.0035*(x/.034)**2+.0075*np.clip((x-.006)/.028,0,1)**1.3   # linea de la boca: media sonrisa que sube por su izquierda
def cara(col):
    cabk(1.36);O=CFG['O'];v=Vol(E(-.125,-.185,-.030),E(.125,.140,.310),.0027)
    v.mas(v.ell(E(0,.006,.190),(.087,.104,.100)));v.mas(v.ell(E(0,-.040,.128),(.075,.080,.090)),.04);v.mas(v.ell(E(0,-.050,.052),(.059,.068,.044)),.04)
    v.mas(v.ell(E(0,-.110,.022),(.030,.021,.021)),.028)
    for s in(1,-1):
        v.mas(v.ell(E(s*.049,-.018,.056),(.020,.036,.030)),.030);v.mas(v.ell(E(s*.053,-.082,.116),(.024,.024,.015),rot(0,s*-22,s*18)),.030)
        v.mas(v.tubo([E(s*.008,-.120,.170),E(s*.036,-.116,.180),E(s*.064,-.090,.172)],[.010,.0125,.009]),.026)
        v.menos(v.ell(E(s*.034,-.136,.150),(.025,.022,.0165),rot(0,s*4,0)),.014)
        v.mas(v.ell(E(s*.088,.010,.128),(.010,.023,.034),rot(0,s*8,s*-14)),.008);v.menos(v.ell(E(s*.098,.006,.130),(.006,.013,.021)),.005)
    v.mas(v.tubo([E(0,-.114,.166),E(0,-.134,.132),E(0,-.146,.106)],[.0095,.0125,.0165]),.018)
    for s in(1,-1): v.mas(v.ell(E(s*.0165,-.128,.1000),(.0125,.0150,.0100)),.010);v.menos(v.ell(E(s*.0095,-.139,.0905),(.0050,.0065,.0036)),.004)
    v.mas(v.ell(E(0,-.112,.064),(.036,.020,.023)),.022);v.menos(v.ell(E(0,-.137,.084),(.0042,.0050,.0070)),.006);v.menos(v.ell(E(0,-.124,.041),(.020,.007,.005)),.010)
    # hendidura de la boca, para que abra de verdad
    D0=v.D.copy()
    xs=np.linspace(-.031,.036,16)
    for y in np.arange(-.150,-.080,.006): v.menos(v.tubo([E(x,y+.012*(x/.034)**2,bz(x)) for x in xs],[.0026+.0026*sin(pi*(.05+.9*i/15))+.0016*(i/15) for i in range(16)]),.001)
    for y in np.arange(-.105,-.070,.006): v.menos(v.tubo([E(x,y+.012*(x/.034)**2,bz(x)) for x in xs[2:-2]],[.0070]*12),.001)
    V,F=v.malla();N=nrm(V,F);Dc=v.D;v.D=D0;den=v.muestra(V)[0]<-.0024;v.D=Dc;q=V-O;x,y,z=q.T;C=tono(N,'#96563a','#ba764a')
    # calor en mejillas y nariz, sombra bajo pomulo
    C=mix(C,hx('#d86a4a'),np.exp(-(((np.abs(x)-.052)/.024)**2+((z-.108)/.017)**2))*(y<-.03)*.34);C=mix(C,hx('#d8784e'),np.exp(-((x/.018)**2+((z-.104)/.012)**2))*(y<-.12)*.30);C=mix(C,PI[1],np.exp(-(((np.abs(x)-.056)/.016)**2+((z-.078)/.016)**2))*(y<-.02)*.45)
    # patillas anchas, perilla y sombra de barba recortadas
    pa=(np.abs(x)>.066-.010*ss(.10,.06,z))&(z<.165)&(z>.062+.10*np.clip(y+.045,0,.05)*2)&(y>-.076+.30*np.clip(.10-z,0,.04))&(y<.004)&(np.abs(x)<.0865);C[pa]=mix(PE[1],PE[3],np.clip(N[pa,2]*.5+.35+.4*ruido(V[pa],70,1),0,1))
    pe=(((np.abs(x)/.0135)**2+((z-.030)/.0155)**2)<1)&(y<-.09);C[pe]=mix(PE[1],PE[3],np.clip(N[pe,2]*.5+.35+.4*ruido(V[pe],80,2),0,1));V=V+N*(.0030*pe+.0022*pa)[:,None]
    db=z-bz(x);bo=(np.abs(x-.0025)<.0375)&(y<-.075)&(y>-.140)&(np.abs(db)<.0065);hond=den&(np.abs(x-.0025)<.046)&(y<-.045)&(z>.045)&(z<.095);C[hond]=hx('#34101c')
    # labios pintados sobre el volumen
    xl=(x-.0025)/.036;la=(np.abs(xl)<1)&(y<-.100)&~hond;up=la&(db>0)&(db<.0088*np.sqrt(np.clip(1-xl**2,0,1))*(1-.22*np.exp(-(xl/.14)**2))+.002);lo=la&(db<=0)&(db>-.0118*np.sqrt(np.clip(1-xl**2,0,1))-.001);C[up]=mix(hx('#6a2c2c'),hx('#94483c'),np.clip(N[up,2]*.6+.5,0,1));C[lo]=mix(hx('#94463c'),hx('#d07a62'),np.clip(N[lo,2]*.7+.55,0,1));V=V+N*(.0024*up+.0034*lo)[:,None]
    ab=(np.abs(x-.0025)<.036);w=np.where(ab,(db<0)*1.,ss(.088,.046,z)*ss(.090,.04,np.abs(x)));w=w*ss(.02,-.05,y);w=np.where(z<.045,np.maximum(w,ss(.02,-.05,y)*ss(.12,.05,np.abs(x))),w)
    pon('Cara',V,F,C,'piel','head',gesto=('man',w),imp=7.)
    G=[]   # dientes de arriba con uno de oro; lengua
    for i in range(9):
        t=(i-4)/4;xx=.0025+t*.027;yy=-.117+.017*t*t;zz=bz(xx)+.0040;ww=.0040 if abs(t)>.3 else .0047;vv=Vol(E(xx,yy,zz)-.012,E(xx,yy,zz)+.012,.0016);vv.mas(vv.caja(E(xx,yy,zz),(ww*.82,.0032,.0068),.0018,rot(0,0,-t*34)));a,b=vv.malla(1);G.append((a,b,OR if i==6 else '#fffaf0'))
    pon('Dientes',*une(G),'coraza','head',imp=1.4)
    for s,n in LA:
        c=E(s*.0350,-.1055,.1505);ojo(n,c,.0222,(s*.10,-1,-.02),('#fffaf0','#e0c8c0'),('#c07a34','#5a2c14'),'#140a10',(19,43),0,(1.16,.86,.86));r=.0222
        parpado(n,c,r,(.44 if s>0 else .28),(7 if s>0 else 5),s,pal('#3a1450','#6a2a94','#a04ad0','#d890f4','#ffd8ff'),1,.0030,'#1c0c1c','piel',(1.16,.86,.86));parpado(n,c,r,-.62,5,s,[PI[0],PI[1],PI[2],PI[3],PI[4]],0,.0024,None,'piel',(1.16,.86,.86))
        e=.010 if s>0 else 0;B=spl([E(s*.010,-.1300,.1715+e*.2),E(s*.026,-.1335,.1815+e*.7),E(s*.046,-.1235,.1865+e),E(s*.066,-.1000,.1790+e*.6)],20);a,b=tub(B,lambda t:.0066*(.55+.45*min(1,t*4))*(1-.70*max(0,t-.45)/.55)+.0006,10,up=(0,-1,0),forma=lambda q:(1.25,.60));pon('Ceja.'+n,a,b,PE[1],'pelo','head',imp=1.8)
    # bigotazo setentero: dos alas peinadas que bajan por las comisuras
    for s,n in LA:
        G=[]
        for j in range(6):
            u=j/5;k=bz(s*.03)-.0645;P=spl([E(s*.0015,-.1405-.0030*u,.0835-.0100*u),E(s*.016,-.1420-.0025*u,.0845-.0105*u+k*.4),E(s*.032,-.1290-.001*u,.0785-.0085*u+k),E(s*(.0445-.0015*u),-.1115,.0600-.0065*u+k),E(s*(.0460-.003*u),-.1070,.0420+.004*u+k*.6)],20);a,b=tub(P,lambda t:.0052*sin(pi*(.16+.80*t))**.6+.0004,8);t=np.repeat(np.linspace(0,1,20),8);G.append((a,b,mix(PE[1],PE[3 if j%2 else 2],np.clip(nrm(a,b)[:,2]*.6+.4,0,1))))
        pon('Bigote.'+n,*une(G),'pelo','head',imp=2.0)
def ojazos(col):
    for p in PIEZ:
        if p['n'].startswith('Ojo'): p['imp']=7.
        if p['n'].startswith('Parpado'): p['imp']=3.5
def afro(col):
    O=CFG['O'];c=E(0,.046,.238);rad=np.array([.205,.186,.196]);n=330;i=np.arange(n)+.5;ph=np.arccos(1-2*i/n);th=pi*(1+5**.5)*i;D=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1);r=rs(8);D=nor(D+r.randn(n,3)*.035);G=[];K=[]
    def ven(q,m=0): return ((abs(q[0])/(.078+m))**2.6+(max(0,q[2]-.115)/(.106+m))**2.6<1) and q[1]<.0
    # nucleo oscuro
    V,F=bola(c,rad*.93,20,30);q=V-O;m=np.array([ven(x,.012) for x in q]);V=np.where(m[:,None],V+(E(0,.05,.18)-V)*.72,V);b=(V-O)[:,2]<.045;V[b,2]=O[2]+.045-(O[2]+.045-V[b,2])*.3;pon('NucleoAfro',V,F,PE[0],'pelo','head',imp=1.2)
    def rizo(p,d,R,g,k):
        # rizo en forma de ce, tumbado sobre la cabeza
        B=base(d,(.3,1,.2));a0=r.rand()*2*pi;ar=np.linspace(0,4.0,6);P=np.array([p+(B[:,0]*cos(a0+a)+B[:,1]*sin(a0+a))*R*(1-.09*a)+d*(.004+.0045*a) for a in ar]);V,F=tub(P,lambda t:g*(.62+.38*sin(pi*(.12+.80*t))),5,up=tuple(d));lu=np.clip(d[2]*.50+.45+.45*(r.rand()-.5),0,1);C=mix(hx('#2e1b22'),hx('#6a4240'),lu);N=np.array([np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]) for f in F]);N=nor(N);F=[f for f,q in zip(F,N) if q@d>-.45];return V,F,C
    for k,d in enumerate(D):
        g=.955+.075*r.rand();p=c+d*rad*g;q=p-O
        if ven(q,.018) or q[2]<.028: continue
        G.append(rizo(p,d,.0215+.0035*r.rand(),.0170+.003*r.rand(),k));K.append(p+d*.022)
    # linea del nacimiento: rizos pequenos rodeando la cara
    for k,t in enumerate(np.linspace(-1,1,34)):
        a=t*2.02;sx,cz=sin(a),cos(a);x=np.sign(sx)*abs(sx)**.8*.088;z=.118+(np.sign(cz)*abs(cz)**.8*.112 if cz>0 else cz*.13);y=-.088+.085*abs(sx)**2+.022*max(0,-cz);d=nor(V3(sx*.45,-1,cz*.35));G.append(rizo(E(x,y,z),d,.0125+.003*r.rand(),.0100,k))
    pon('Afro',*une(G),'pelo','head',imp=JUSTO);j_=r.permutation(len(K))[:40];pon('PurpurinaPelo',*une([(*bola(K[j],(.0046,)*3,3,4),[O2,RS,'#8af4ff','#ffffff'][n_%4]) for n_,j in enumerate(j_)]),'luz','head',imp=JUSTO)
    d=nor(V3(-.62,.10,.78));p=c+d*.186;R=base(d,(0,-1,0));x=R[:,0];G=[(*tub([p-d*.03+x*t,p+d*.030+x*t],[.0036,.0048],5),OR) for t in np.linspace(-.028,.028,5)];R2=np.stack([x,d,np.cross(x,d)],1);G+=lamina([(-.036,.024),(.036,.024),(.030,.046),(-.030,.046)],p,R2,.0062,OR,O2,.0030);G+=estrella(p+d*.076,R2,.046,.0070,OR,O2,.0036);G.append((*bola(p+d*.076+R2[:,2]*.008,(.011,.011,.006),6,9,R2),MG));G.append((*bola(p+d*.076-R2[:,2]*.008,(.011,.011,.006),6,9,R2),MG));pon('Peine',*une(G),'metal','head',imp=1.6)
def gafas(col):
    # gafas de estrella subidas a la frente, contra el pelo
    G=[];L=[]
    for s in(1,-1):
        c=E(s*.0570,-.1790,.2590);n=nor(V3(s*.26,-1,.50));x=nor(np.cross((0,0,1),-n))*1.;z=np.cross(-n,x);R=np.stack([x,z,n],1);A=[(sin(pi*i/5+.0)*(.0600 if i%2==0 else .0350),cos(pi*i/5)*(.0600 if i%2==0 else .0350)) for i in range(10)]
        P=np.array([c+R[:,0]*a+R[:,1]*b for a,b in A]);G.append((*tub(np.vstack([P,P[:1]]),.0052,8,up=tuple(n),cap=False),OR));G+=[(*bola(q,.0062,8,11),O2) for q in P[::2]];V,F=[],[];m=10
        for e in(1,.55,0.0001):
            V+=[c+(q-c)*e*.97+n*(.0085*(1-e*e)+.001) for q in P]
        V=np.array(V);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(2) for j in range(m)];F=F if (nrm(V,F)@n).mean()>0 else [f[::-1] for f in F];t=np.clip(((V-c)@R[:,1])/.10+.5,0,1);C=mix(hx('#ffd84a'),hx('#ff2a8c'),t);L.append((V,F,C));L.append((*bola(c+R[:,0]*-.012+R[:,1]*.014+n*.0085,(.0095,.0050,.0022),6,10,R@rot(0,0,40)),'#ffffff'));V2=V-n*.010;L.append((V2,[f[::-1] for f in F],NE))
        G.append((*tub(spl([P[2] if s>0 else P[8],E(s*.150,-.120,.235),E(s*.185,-.040,.200)],10),.0038,7),OR))
    G.append((*tub(spl([E(.024,-.1880,.253),E(0,-.1950,.261),E(-.024,-.1880,.253)],7),.0046,8),OR));pon('Gafas',*une(G),'metal','head',imp=2.6);pon('Lentes',*une(L),'gema','head',imp=JUSTO)
    for s in(1,-1): c=E(s*.094,-.006,.068);pon('Pendiente%d'%(s%3),*une([(*aro(c,rot(0,90,0),.020,.0034,26,7),OR)]),'metal','head')
# ------------------------------------------------ tronco
def perf(): return [(1.02,.150,.090,.0,.075),(.86,.172,.108,-.006),(.66,.160,.110,-.006),(.44,.132,.098,.0),(.22,.124,.095,.002),(.02,.142,.108,.004)]
def vx(z):   # media anchura del escote segun altura 0..1
    return np.interp(z,[.10,.22,.50,.80,1.0,1.12],[0,.012,.040,.066,.074,.066])
def tronco(col):
    y,zc,L=medidas();z1=zc+L;v=Vol((-.29,y-.21,zc-.12),(.29,y+.20,z1+.13),.0050)
    for p in perf(): v.mas(v.ell((0,y+p[3],zc+L*p[0]),(p[1],p[2],p[4] if len(p)>4 else .095)),.06)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.06,y-.004,z1+.018),a+[0,0,.004]],[.060,.064]),.05);v.mas(v.ell((s*.066,y-.078,zc+L*.76),(.070,.040,.058)),.03)
    v.mas(v.ell((0,y+.004,z1+.004),(.085,.066,.046)),.05);global VT;VT=v
    V,F=v.malla();N=nrm(V,F);t=(V[:,2]-zc)/L;x=V[:,0];fr=V[:,1]<y-.01;ax=np.abs(x);w=vx(t);piel=fr&(ax<w)&(t>.10)|(V[:,2]>z1+.060)|fr&(ax<w+.034)&(t>.95);cam=fr&(ax<w+.026)&~piel&(t>.06)&(t<.97);cha=~piel&~cam
    C=tono(N,PA,PB)
    C=mix(C,PI[1],np.exp(-(x/.006)**2)*(t>.30)*(t<.86)*.6*fr);C=mix(C,PI[1],np.exp(-((V[:,2]-(zc+L*.60)-.10*ax)/.007)**2)*fr*(ax>.012)*.65);
    for h in(.46,.34): C=mix(C,PI[1],np.exp(-((t-h)/.016)**2)*fr*.45)
    C[cam]=hx(MG);a=np.arctan2(V[:,1]-y,x);ar=np.sin(V[:,2]*70+a*4+2*np.sin(a*2))*np.exp(-((t-.30)/.16)**2);C[cha]=tono(N,'#e2dcf6','#ffffff')[cha]
    V=V+N*(.0125*cha+.0060*cam)[:,None]+N*(.0035*ar*cha)[:,None];HT=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05)
    cuello(.0660,.0580,PA,PB,nuez=1,musc=1.,trap=.085)
    for no,si in(('Pecho',True),('Tronco',False)):
        G=[f for f in F if (piel[list(f)].mean()>=.5)==si];u=np.unique(np.concatenate([np.array(f) for f in G]));k=np.full(len(V),-1);k[u]=np.arange(len(u));C2=C[u].copy();mal=piel[u]!=si;C2[mal]=hx(PB) if si else hx(MG);pon(no,V[u],[tuple(k[list(f)]) for f in G],C2,'piel' if si else 'tela',HT)
    def sup(x_,t_,o=.0): 
        for k in range(20):
            P=np.array([[x_*(1-.05*k),yy,zc+L*t_] for yy in np.linspace(y-.20,y+.06,180)]);r,_=v.muestra(P);h=r<.001
            if h.any(): p=P[int(np.argmax(h))];return V3(x_,p[1]-o+abs(x_)*.05*k*1.3,p[2])
        return V3(x_,y-o,zc+L*t_)
    global SUP;SUP=sup;G=[]
    for s in(1,-1): G.append((*tub([sup(s*(float(vx(t_))+.027),t_,.0145) for t_ in np.linspace(.09,1.0,34)],.0052,8),OR))
    pon('VivosChaqueta',*une(G),'metal',cerca(TR,.05))
    # solapas de raso y, encima, el cuello picudo de la camisa
    H={'spine01':.75,'spine02':.25};S=[];K=[];af=lambda V:np.tile([0,-1.,.15],(len(V),1))
    for s,n in LA:
        # solapa de pico ancha con filo de oro
        B=lambda u:s*(float(vx(.20+.70*u))+.022);f=lambda u,w_:sup(B(u)+s*.088*w_*np.interp(u,[0,.62,.80,.84,1.],[.02,.86,1.06,.70,.50]),.20+.70*u+(.07*w_ if .70<u<.83 else .02*w_),.021+.012*sin(pi*w_))
        U,_=tr([0,1],14);W,iw=tr([0,.84,1],[4,1]);V,F,a,b=m3(f,U,W,af,.0);C=np.array([hx('#5a2496'),hx(OR)])[np.array(iw)[b]];S.append((V,F,C))
        # cuello de la camisa: dos picos enormes por encima de la solapa
        A0,A1,B0,B1=(s*.066,1.17),(s*.050,.84),(s*.150,1.06),(s*.196,.62)
        def g(u,w_): a=np.array(A0)*(1-u)+np.array(A1)*u;b=np.array(B0)*(1-u)+np.array(B1)*u;q=a*(1-w_)+b*w_;return sup(q[0],q[1],.036+.010*sin(pi*w_)-.012*w_)
        U,iu=tr([0,.14,.86,1],[1,6,1]);W,iw=tr([0,.30,.38,.58,.66,.91,1],[2,1,2,1,2,1]);V,F,a,b=m3(g,U,W,af);C=np.array([hx(c) for c in(MG,CR,NA,CR,MG,OR)])[np.array(iw)[b]];bo=np.isin(np.array(iu)[a],(0,2));C[bo]=hx(OR);K.append((V,F,C));K.append((V+[0,.007,0],[q[::-1] for q in F],hx(MO)))
    pon('Solapas',*une(S),'tela',cerca(TR,.05),imp=JUSTO);pon('CuelloPicudo',*une(K),'coraza',H,imp=JUSTO)
    G=[];o=hue('neck01',0);R=[]   # tirilla del cuello por detras
    for a in np.linspace(radians(95),radians(265),30): G.append(V3(sin(a)*.088,o[1]+.016-cos(a)*.080,z1+.066+.018*(1-cos(a))/2))
    pon('Tirilla',*tub(G,.0185,10,up=(0,0,1),forma=lambda q:(.45,1.3)),MG,'coraza',H)
    # cadenas y medallon-bola de espejos
    G=[]
    for k,(w0,t0,g) in enumerate(((.060,.74,.0038),(.064,.62,.0050),(.050,.86,.0032))):
        P=[]
        for u in np.linspace(-1,1,40): tt=t0+(1.04-t0)*abs(u)**1.7;P.append(sup(w0*sin(u*pi/2)*(1.0 if k<2 else .9),tt,.0065))
        P=spl(P,120);G+=[(*bola(p,(g*1.25,)*3,5,7),[OR,O2][i%2] if k!=1 else OR) for i,p in enumerate(P[::(2 if k==1 else 2)])]
    pon('Cadenas',*une(G),'metal',cerca(TR,.05),imp=1.2);c=sup(0,.62,.030)+[0,0,-.036];nu,nv,r=14,9,.0300;V=[];F=[];C=[];rr=rs(4)
    for j in range(nv):
        for i in range(nu):
            t0_,t1=pi*(j+.07)/nv,pi*(j+.93)/nv;p0,p1=2*pi*(i+.07)/nu,2*pi*(i+.93)/nu;k=len(V);V+=[c+r*V3(sin(q)*cos(p),sin(q)*sin(p),cos(q)) for q,p in((t0_,p0),(t1,p0),(t1,p1),(t0_,p1))];F.append((k,k+1,k+2,k+3));C+=[hx(['#ffffff','#c8d8f8','#8a9ad0','#7af0ff',RS,O2][rr.choice(6,p=[.26,.26,.18,.10,.10,.10])])]*4
    pon('Medallon',np.array(V),F,np.array(C),'metal','spine02',imp=2.6,liso=False);pon('AlmaMedallon',*une([(*bola(c,r*.965,10,14),'#3a3c6a'),(*tub([c+[0,0,r*.9],c+[0,.004,r+.012]],[.009,.006],9),OR),(*aro(c+[0,0,0],np.eye(3),r*1.03,.0030,26,6),OR)]),'metal','spine02')
def cinturon(col):
    y,zc,L=medidas();z=zc+L*.115;rx,ry=.176,.136;cinto(z,rx,ry,y+.002,.022,pal(ON,'#c88422',OR,O2),None,fl=.36,mat='metal');G=[];Q=[]
    for i in range(18):
        a=2*pi*i/18
        if abs(((a+pi)%(2*pi))-pi)<.34: continue
        p=V3(sin(a)*(rx+.008),y+.002-cos(a)*(ry+.008),z-.008*cos(a));Q.append((*bola(p,(.0085,.0085,.0085),7,10),[MG,TU,AM][i%3]))
    d=V3(0,-1,.06);d=nor(d);p=V3(0,y+.002-ry-.014,z-.008);x=V3(1,0,0);R=np.stack([x,nor(np.cross(d,x))*-1. if np.cross(d,x)[2]<0 else nor(np.cross(d,x)),d],1);G.append(torno(p,[(0,-.010),(.050,-.010),(.054,-.002),(.050,.007),(.044,.004),(0,.006)],R,40,cols=[ON,ON,OR,O2,MO,MO]));G+=estrella(p+d*.010,R,.040,.0050,OR,O2,.0028);Q.append((*bola(p+d*.016,(.0125,.0125,.007),9,14,R),MG));Q+=[(*bola(p+d*.005+R[:,0]*sin(t)*.0495+R[:,1]*cos(t)*.0495,.0052,6,9),O2) for t in np.linspace(0,2*pi,17)[:-1]]
    pon('Hebilla',*une(G),'metal',{'root':.6,'spine05':.4},imp=1.8);pon('GemasCinto',*une(Q),'gema',{'root':.5,'spine05':.5})
    b=V3(-.158,y-.030,z-.020);e=nor(V3(-.10,.05,-1));G=[(*tub([b,b+e*.110],[.0150,.0105],12),'#2a2440'),(*tub([b+e*.030,b+e*.040],.0162,12),OR),(*tub([b+e*.100,b+e*.112],.0120,12),OR),(*bola(b-e*.022,(.0275,.0275,.0285),12,18),OR)]+[(*aro(b-e*.022,rot(0,a,0),.0280,.0018,22,5),ON) for a in(0,60,120)]+[(*aro(b-e*.010,base(e),.0245,.0040,22,7),O2)];pon('Micro',*une(G),'metal','root',imp=1.2)
# ------------------------------------------------ brazos
RB=[MG,NA,AM,CR,TU,'#3a5ae0',MO]
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);d=nor(w-b);
        def fc(V,N,t):
            C=tono(N,'#e2dcf6','#ffffff');return C;an=np.sin(t*34+3*np.sin(np.arctan2(V[:,1]-a[1],V[:,2]-a[2])));C=mix(C,BL[0],np.clip(-an-.55,0,1)*.45*(t>.40));return C
        miembro('Manga.'+n,[a+[-s*.022,0,.010],a,(a+b)/2,b,b+(w-b)*.22],[.066,.066,.054,.047,.046],fc,'tela',U,.05)
        # campana enorme con plisado; por dentro, abanico de colores
        o=nor(V3(s*.45,.10,-1));o=nor(o-d*(o@d));x=np.cross(d,o);Lg=np.linalg.norm(w-b);nu,nv=97,17
        def f(u,t):
            q=2*pi*u;k=.0465+.012*t+.098*t**2.1;ca=.5+.5*cos(q);r=k*(1+.42*ca*t**1.6)*(1+.075*sin(q*12)*t**1.2);return b+d*(Lg*(.16+.90*t+.10*ca*t**2))+(o*cos(q)+x*sin(q))*r
        ex=lambda V:V-(b+d*((V-b)@d)[:,None]);U_=np.linspace(0,1,49);W,iw=tr([0,.70,.76,.86,.92,1],[5,1,1,1,1]);V,F,p_,q_=m3(f,U_,W,ex);C=np.array([hx(c) for c in('#f6f2ff',NA,MG,TU,OR)])[np.array(iw)[q_]];pl_=np.isin(p_%4,(3,))&(np.array(iw)[q_]==0)&(q_>1);C[pl_]=hx('#c6bcec');G=[(V,F,C)]
        W,iw=tr(np.linspace(.12,1,8),1);V,F,p_,q_=m3(f,U_[::2],W,ex,-.006);C=np.array([hx(c) for c in RB[::-1]])[np.array(iw)[q_]];G.append((V,F,C));pon('Campana.'+n,*une(G),'tela',cerca(U[2:],.04),imp=JUSTO)
        P=[f(q,1.0) for q in np.linspace(0,1,49)];pon('VivoCampana.'+n,*tub(P,.0050,5,cap=False),OR,'metal',U[3],imp=JUSTO)
        def fm(V,N): return tono(N,PA,PB)
        V,F=tub(spl([b+(w-b)*.10,b+(w-b)*.5,w+d*.012],9),lambda t:.0400-.0085*t,14);pon('Antebrazo.'+n,V,F,tono(nrm(V,F),PA,PB),'piel',cerca(U[2:]+['wrist.'+n],.04),imp=JUSTO)
        DE=mano(n,.0148,fm,'piel',(.029,.0215),h=.0030)
        for k,D in enumerate(DE):
            e=nor(D[3]-D[2]);up=nor(V3(s*.35,.35,1.)-e*(V3(s*.35,.35,1.)@e));c=D[3]*.72+D[2]*.28+up*.0098+e*.002;pon(f'Una{k+1}.{n}',*bola(c,(.0072,.0098,.0030),6,10,np.stack([np.cross(e,up),e,up],1)),'#f0b89a','coraza',f'finger{k+1}-3.{n}')
        G=[];H=[]
        for k in((1,3) if s>0 else (2,)):
            D=DE[k];e=nor(D[1]-D[0]);c=D[0]*.42+D[1]*.58;up=nor(V3(s*.35,.35,1.)-e*(V3(s*.35,.35,1.)@e));g=[(*aro(c,base(e),.0165,.0038,18,7),OR),(*bola(c+up*.0205,(.0120,.0120,.0085),4,8),[MG,TU,AM][k-1]),(*aro(c+up*.0175,base(up),.0118,.0028,14,6),OR)];pon(f'Anillo{k}.{n}',*une(g),'metal',f'finger{k+1}-1.{n}')
        G=[(*aro(w-d*(.010+.014*j),base(d),.0335-.0*j,.0055,24,8),[OR,O2,OR][j]) for j in range(2)];pon('Pulseras.'+n,*une(G),'metal','wrist.'+n)
# ------------------------------------------------ piernas
def piernas(col):
    y,zc,L=medidas();pantalon(BL,[.084,.074,.050],.40,lambda V,N,C:tono(N,'#e2dcf6','#ffffff'),'tela',0.,46,.080)
    for s,n in LA:
        h,k,t,U=ejesp(n);g=V3(t[0],t[1]-.010,.078);m=h+(k-h)*.42;P=spl([h+(k-h)*.0+[0,0,.02],m,k+[0,0,.02],(k+g)/2+[0,.012,0],g],60);nu=41;GI=-.105
        def f(u,v_):
            q=2*pi*u;c=P[0]+(P[-1]-P[0])*0;x_=v_*59;i=min(58,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(v_,[0,.05,.16,.44,.55,.70,.85,1.],[.086,.0985,.0930,.0720,.0735,.092,.120,.150]);fu=.5+.5*cos(q);fl=np.clip((v_-.5)*2,0,1);w=1+.050*sin(q*9)*fl**1.3;return V3(c[0]+s*cos(q)*r*w*(1+.22*fu*fl**1.5),c[1]+sin(q)*r*w*(1.02+(-.16*fl if sin(q)<0 else .06*fl)),c[2])
        # cuchilla lateral: rayos de color que nacen en la rodilla y se abren hasta el bajo
        T=[MO,MG,NA,AM,CR,AM,NA,MG,MO];nc=len(T);E_=np.linspace(-1,1,nc+1);Q=[];I=[]
        for a in range(nc): Q+=[('p',E_[a]+.004),('p',E_[a+1]-.004)];I+=[a,a]
        for a in np.linspace(0,1,30): Q.append(('r',a));I.append(nc)
        def f2(k_,v_):
            k_=int(round(k_));an=.0100+.140*np.clip((v_-.40)/.60,0,1)**1.05;z,a=Q[k_];return f(GI+(a*an if z=='p' else an+(1-2*an)*a),v_)
        W,iw=tr([0,.945,1],[20,1]);ex=lambda V:(V-[g[0],g[1],0])*[1,1,0];V,F,p_,q_=m3(f2,range(len(Q)),W,ex);C=np.array([hx(c) for c in T+['#fbf8ff']])[np.array(I)[p_]];C[(np.array(iw)[q_]==1)]=hx(OR);C[np.array(W)[q_]<.37]=hx('#fbf8ff');G=[(V,F,C)]
        W=np.linspace(.62,1,6);V,F,p_,q_=m3(f,np.linspace(0,1,25),W,ex,-.007);G.append((V,F,hx('#7a1c7a')));pon('Pernera.'+n,*une(G),'tela',cerca(U,.05),imp=JUSTO)
        pon('VivoBajo.'+n,*tub([f(q,1.) for q in np.linspace(0,1,49)],.0055,5,cap=False),OR,'metal',U[3],imp=JUSTO);G=[]
        for sg in(1,-1): G.append((*tub([f(GI+sg*(.0100+.140*np.clip((v_-.40)/.60,0,1)**1.05),v_)+(0,sg*.0,0) for v_ in np.linspace(.40,1,16)],.0045,5),OR))
        pon('VivoCuchilla.'+n,*une(G),'metal',cerca(U,.05),imp=JUSTO);p=np.array(f(GI,.385));o_=nor(V3(s*cos(2*pi*GI),sin(2*pi*GI),0));R=np.stack([np.cross((0,0,1),o_),V3(0,0,1),o_],1);pon('EstrellaRodilla.'+n,*une(estrella(p+R[:,2]*.007,R,.034,.0050,OR,O2,.0032)),'metal',{U[1]:.5,U[2]:.5},imp=JUSTO)
        # plataformas: suela transparente con baldosas de pista encendidas y zapato de oro
        fo=hue('foot.'+n,0);x0,y0=fo[0],fo[1];A=np.linspace(0,2*pi,56,endpoint=False);con=lambda e:[(x0+s*.004+(.060+.010*max(0,-cos(a)*-1))*e*sin(a)*(1.0+.10*cos(a)),y0-.062-cos(a)*(.150)*e+(.012 if cos(a)<0 else 0)) for a in A]
        def losa(z0,z1,e0,e1,cols,mat,nom,imp=1.):
            V=np.array([[x_,y_,z0] for x_,y_ in con(e0)]+[[x_,y_,z1] for x_,y_ in con(e1)]);m=56;F=[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)]+[tuple(range(m))[::-1],tuple(range(m,2*m))];F=F if (nrm(V,F)[:m]*(V[:m]-V[:m].mean(0))).sum(1).mean()>0 else [q[::-1] for q in F];C=np.array([hx(c) for c in cols])[np.tile((np.arange(m)//4)%len(cols),2)] if len(cols)>1 else cols[0];pon(nom+'.'+n,V,F,C,mat,'foot.'+n,imp=imp)
        losa(.0,.010,.94,1.0,[OR],'metal','Base');losa(.010,.026,.985,.985,[MG,AM,TU,'#ffffff'],'luz','Pista1',1.3);losa(.027,.043,.985,.985,[TU,'#ffffff',MG,AM],'luz','Pista2',1.3);losa(.043,.053,1.0,.97,[OR],'metal','Tapa')
        v=Vol((x0-.11,y0-.27,.045),(x0+.11,y0+.13,fo[2]+.10),.0048);v.mas(v.ell((x0+s*.004,y0-.120,.066),(.060,.088,.044)));v.mas(v.ell((x0,y0-.010,.080),(.050,.080,.056)),.03);v.mas(v.tubo([fo+[0,.010,.07],fo+[0,.010,.0]],[.050,.052]),.03);v.y(v.plano((0,0,.050),(0,0,-1)),.003);V,F=v.malla();N=nrm(V,F);C=tono(N,'#d89020','#ffcc4a');C[(np.abs(V[:,1]-(y0-.118)-.5*(V[:,0]-x0)**2*20)<.0045)]=hx(ON);pon('Zapato.'+n,V,F,C,'metal',cerca([U[3],'foot.'+n],.04))
        R=np.stack([V3(1,0,0),nor(V3(0,.75,.66)),nor(V3(0,-.66,.75))],1);pon('EstrellaZapato.'+n,*une(estrella(V3(x0+s*.004,y0-.158,.103),R,.030,.0040,MG,O2,.0026)),'coraza','foot.'+n)
# ------------------------------------------------ capa y cuello de pelo
def hombros(col):
    for s,n in LA:
        a=ejes(n)[0];d=nor(V3(s*.62,-.55,.62));R=base(d,(0,0,-1));R=np.stack([nor(np.cross((0,0,1),d)),np.cross(d,nor(np.cross((0,0,1),d))),d],1);c=a+d*.074;G=estrella(c,R,.060,.0060,OR,O2,.0040)+estrella(c+d*.007,R,.034,.0040,MG,RS,.0026)+[(*bola(c+d*.014,(.010,.010,.006),6,9,R),O2)]
        pon('EstrellaHombro.'+n,*une(G),'metal','upperarm01.'+n,imp=JUSTO)
def capa_(col):
    o=CFG['O'];y=hue('spine01',0)[1];zt=o[2]-.035;S=[MO,'#8a1c8a',MG,'#ff4a5a',NA,AM,CR,TU]
    def f(u,v,pl=1.,ex=0.):
        a=radians(66+228*u);r=.205+.030*min(1,v*5)+.30*max(v,0)**1.15+ex;w=(.003+.034*v)*(sin(u*pi*13) if pl else 1.);return V3(sin(a)*(r*1.16+w),y+.030-cos(a)*(r*.88+w)+.12*v*max(0,-cos(a)),zt-.055*min(1,v*6)*(1-.6*abs(cos(a)))-1.13*v)
    om=lambda u,v:v+.030*cos(2*pi*4*(u-.5))*np.clip(v*4,0,1)*np.clip((1-v)*5,0,1);N_=['#5a1c86','#c01c80',NA,AM,CR,TU,'#3a4ad0','#5a1c86','#c01c80',NA,AM,CR,TU,'#4a1c7a',OR];e=[0,.13,.20,.27,.33,.38,.45,.52,.59,.66,.73,.79,.84,.90,.965,1.];us=(.07,.28,.5,.72,.93)
    H=cads('jony','spine01',f,us,6,c=2|32|64,k=8,g=5);ex=lambda V:(V-[0,y,0])*[1,1,0];W,iw=tr(e,1);V,F,p_,q_=m3(lambda u,v:f(u,om(u,v)),np.linspace(0,1,66),W,ex);C=np.array([hx(c) for c in N_])[np.array(iw)[q_]];G=[(V,F,C)]
    V,F,p_,q_=m3(f,np.linspace(0,1,40),np.linspace(0,1,9),ex,-.012);G.append((V,F,hx('#5c1a78')));pon('CapaOndas',*une(G),'tela',H,imp=JUSTO)
    pon('VivoCapa',*une([(*tub([f(u,v) for v in np.linspace(0,1,14)],.0085,6),OR) for u in(0,1)]),'metal',H,imp=JUSTO)
    # bola de espejos aplicada en el centro, con estallido de rayos
    c0=.505;ap=lambda x,z,d=0.:f(.5+x/1.66,c0-z/1.13,0,.006+d);G=[];AF=lambda V:np.tile([0,1.,0],(len(V),1))
    def disco(R0,R1,cc,d,m=40):
        V,F,p_,q_=m3(lambda u,v:ap(sin(2*pi*u)*(R0+(R1-R0)*v),cos(2*pi*u)*(R0+(R1-R0)*v),d),np.linspace(0,1,m+1),[0,1],AF);G.append((V,F,hx(cc)))
    disco(.001,.262,'#2a1058',.0);disco(.255,.274,OR,.006)
    for i in range(20):
        a=2*pi*i/20;R1=.246 if i%2==0 else .205;w_=.105;V=np.array([ap(sin(a-w_)*.150,cos(a-w_)*.150,.008),ap(sin(a+w_)*.150,cos(a+w_)*.150,.008),ap(sin(a)*R1,cos(a)*R1,.008)]);F=[(0,1,2)];F=F if nrm(V,F)[0][1]>0 else [(2,1,0)];G.append((V,F,hx([AM,RS][i%2])))
    pon('Estallido',*une(G),'tela',H,imp=JUSTO);G=[];q=rs(11);disco(.001,.150,'#4a50a0',.012,28);G=[G[-1]] if G else G;B=.142;na,no=9,10;TT=['#ffffff','#dce6ff','#aab8ee','#8290dc','#9af0ff','#ffb4e0','#fff0b0']
    for i in range(na):
        for j in range(no):
            l=[-pi/2+pi*(i+t)/na for t in(.07,.93)];o_=[-pi/2+pi*(j+t)/no for t in(.07,.93)];V=np.array([ap(B*cos(a)*sin(b),B*sin(a),.014+.050*cos(a)*cos(b)) for a,b in((l[0],o_[0]),(l[0],o_[1]),(l[1],o_[1]),(l[1],o_[0]))]);F=[(0,1,2,3)];F=F if nrm(V,F)[0][1]>0 else [(3,2,1,0)];lu=(sin(l[0]+.15)+sin(o_[0]+.15)*.0+1)/2;k=q.rand();G.append((V,F,mix(hx(TT[q.choice(7,p=[.2,.2,.18,.16,.1,.09,.07])]),hx('#6a70c0'),np.clip(.55-lu,0,.5)+.12*k)))
    pon('BolaCapa',*une(G),'metal',H,imp=JUSTO,liso=False)
    # flecos de oro
    G=[]
    for i in range(52): u=(i+.5)/52;p=np.array(f(u,1.));q=np.array(f(u,.96));d=nor(nor(p-q)+V3(0,0,-.5));G.append((*tub([p-d*.006,p+d*.024,p+d*.050],[.0085,.0110,.0040],4),[OR,O2][i%2]))
    pon('FlecosCapa',*une(G),'metal',('cads',[f'jony{i}_' for i in range(5)]),imp=JUSTO)
def pelo(col):
    o=CFG['O'];y=hue('spine01',0)[1];r=rs(6);G=[];n=31
    for j in range(4):
        for i in range(n):
            u=(i+.5*(j%2))/(n-1);a=radians(54+252*u);R=.185+.015*j;c=V3(sin(a)*R*1.17,y+.030-cos(a)*R*.90,o[2]-.030-.050*(1-abs(cos(a))*.7)-.004*j);ou=nor(V3(sin(a),-cos(a),0));fi=radians(70-40*j+10*(r.rand()-.5));d=nor(ou*cos(fi)+V3(0,0,1)*sin(fi)+np.cross((0,0,1),ou)*(.45*(r.rand()-.5)));k=min(1,min(u,1-u)*9+.55);p=c+d*.018*k;L=(.078+.026*r.rand())*k
            P=spl([p,p+d*L*.55,p+nor(d+V3(0,0,-.45))*L],5);V,F=tub(P,lambda t:.0310*k*sin(pi*(.22+.76*t))**.8+.0004,5,up=tuple(np.cross(d,(.2,1,.3))),forma=lambda q:(1,.62));t=np.repeat(np.linspace(0,1,5),5);b=r.rand();C=np.where((t<.9)[:,None],mix(hx('#e02a88'),hx('#ff6ab8'),b),hx('#ffb8e0'));C=np.vstack([C,np.tile(hx('#ffc4e6'),(max(0,len(V)-len(C)),1))])[:len(V)];G.append((V,F,C))
    pon('CuelloPelo',*une(G),'pelo',{'spine01':.8,'spine02':.2},imp=JUSTO)
PARTES=[cara,ojazos,afro,gafas,tronco,cinturon,brazos,piernas,hombros,capa_,pelo]
