from kit import *
from math import degrees
# Kagura, desde cero: oni del trueno. Halo de siete tambores, taiko de guerra a la espalda, melena blanca de tormenta, hombreras lacadas y mascara de fiesta ladeada.
BASE=dict(g='f',mus=.95,peso=.36,pier=.05,hom=.42,cint=.22,H=.294,mano=.75,carisma=dict(cab=1.36,baja=.012,pecho=[1.0,1.0],tripa=[1.0,1.0],cadera=[1.0,1.0],brazo=1.10,mano=1.20,pierna=1.0,pie=1.15))
TOPE=60000
TRIS=dict(cenidoCuello=1000,Cara=7600,Dientes=520,Ojo=2016,Brillo=120,ParpadoA=460,ParpadoB=280,Ceja=260,Colmillo=120,Craneo=500,Oreja=420,Tronco=2200,Vendas=1500,Hombro=1100,Mano=1200,Una1=48,Una2=48,Una3=48,Una4=48,Una5=48,Pie=1200,Garras=200,Pelvis=900,Pecho=900,Mascara=1800)
RO,R1,R2,CL='#e04a38','#a82a2c','#c83830','#ff8a66';AZ,A2,A3='#26408e','#16224e','#4a86e8';OR,O2,ON='#f6b52e','#fff0a0','#a8641a';CR,PL,NE='#fff4dc','#f4f0ff','#1a1226';EL='#62dcff';LA=((1,'L'),(-1,'R'));PA,PB='#c03a30','#e8563e'
EY=(.0385,-.1040,.1430)
GESTOS=lambda:dict(man=E(0,-.015,.080),par=E(0,EY[1],EY[2]))
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def rayo_(k): return [(-.10*k,.95*k),(.42*k,.95*k),(.14*k,.22*k),(.46*k,.22*k),(-.30*k,-1.05*k),(-.04*k,-.10*k),(-.40*k,-.10*k)]
def bz(x): return .0610+.013*(np.abs(x)/.040)**1.7+.003*np.clip(x/.04,-1,1)
def cara(col):
    cabk(1.36);O=CFG['O'];v=Vol(E(-.125,-.185,-.030),E(.125,.140,.310),.0027)
    v.mas(v.ell(E(0,.006,.188),(.090,.104,.102)));v.mas(v.ell(E(0,-.040,.122),(.078,.078,.080)),.04);v.mas(v.ell(E(0,-.050,.056),(.053,.065,.040)),.045);v.mas(v.ell(E(0,-.106,.027),(.0205,.019,.0175)),.032)
    for s in(1,-1):
        v.mas(v.ell(E(s*.040,-.022,.062),(.018,.036,.024)),.034);v.mas(v.ell(E(s*.052,-.078,.108),(.023,.022,.016),rot(0,s*-20,s*18)),.036);v.mas(v.tubo([E(s*.010,-.116,.172),E(s*.040,-.112,.184),E(s*.068,-.084,.182)],[.008,.0115,.008]),.028);v.menos(v.ell(E(s*EY[0],-.134,EY[2]),(.029,.022,.0200),rot(0,s*-6,0)),.014)
    v.mas(v.tubo([E(0,-.112,.158),E(0,-.128,.124),E(0,-.141,.103)],[.0065,.0085,.0112]),.018)
    for s in(1,-1): v.mas(v.ell(E(s*.0130,-.126,.0980),(.0086,.0110,.0070)),.010);v.menos(v.ell(E(s*.0080,-.135,.0900),(.0042,.0055,.0030)),.004)
    v.mas(v.ell(E(0,-.108,.060),(.034,.021,.022)),.026);v.menos(v.ell(E(0,-.128,.080),(.0038,.0050,.0060)),.006);v.menos(v.ell(E(0,-.120,.040),(.018,.007,.005)),.010)
    D0=v.D.copy();xs=np.linspace(-.036,.038,18);yy=lambda x:.016*(x/.038)**2
    for y in np.arange(-.150,-.080,.006): v.menos(v.tubo([E(x,y+yy(x),bz(x)) for x in xs],[.0018+.0028*sin(pi*(.04+.92*i/17)) for i in range(18)]),.001)
    for y in np.arange(-.104,-.068,.006): v.menos(v.tubo([E(x,y+yy(x),bz(x)-.001) for x in xs[2:-2]],[.0075]*14),.001)
    V,F=v.malla();N=nrm(V,F);Dc=v.D;v.D=D0;den=v.muestra(V)[0]<-.0024;v.D=Dc;q=V-O;x,y,z=q.T;ax=np.abs(x);C=tono(N,'#bc3830','#e85a42')
    C=mix(C,hx('#ff7a58'),np.exp(-(((ax-.054)/.022)**2+((z-.106)/.013)**2))*(y<-.03)*.45);pass
    hond=den&(ax<.050)&(y<-.045)&(z>.035)&(z<.100);C[hond]=hx('#340c18');db=z-bz(x);xl=x/.040;la=(np.abs(xl)<1)&(y<-.096)&~hond;up=la&(db>0)&(db<.0074*np.sqrt(np.clip(1-xl**2,0,1))*(1-.20*np.exp(-(xl/.13)**2))+.002);lo=la&(db<=0)&(db>-.0100*np.sqrt(np.clip(1-xl**2,0,1))-.001);pass
    ab=ax<.040;w=np.where(ab,(db<0)*1.,ss(.092,.046,z)*ss(.092,.040,ax));w=w*ss(.02,-.05,y);w=np.where(z<.043,np.maximum(w,ss(.02,-.05,y)*ss(.12,.05,ax)),w);pon('Cara',V,F,C,'piel','head',gesto=('man',w))
    # pintura de guerra pegada a la piel
    def tira2(P,w,c):
        S=spl(P,12);T=nor(np.gradient(S,axis=0));Nn=np.stack([-T[:,1],T[:,0]],1);A=[]
        for i in range(12):
            g=w*(min(1,i/2+.35))*(1-i/11)**.6+.0003
            for e in(-1,0,1):
                p=S[i]+Nn[i]*g*e;Y=np.linspace(-.175,.02,260);Q=np.array([E(p[0],yy_,p[1]) for yy_ in Y]);d,_=v.muestra(Q);A.append(Q[int(np.argmax(d<.0002))]-[0,.0012,0])
        A=np.array(A);F=[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(11) for j in(0,1)];F=F if nrm(A,F)[:,1].mean()<0 else [q[::-1] for q in F];return A,F,c
    v.D=D0;G=[]
    def cae(x_,z_):
        Q=np.array([E(x_,yy_,z_) for yy_ in np.linspace(-.175,.02,260)]);d,_=v.muestra(Q);return Q[int(np.argmax(d<.0002))]
    X_=np.linspace(-.041,.043,17);tl=lambda t:sin(pi*(.03+.94*t))
    A,B_=tub(np.array([cae(x_,bz(x_)+.0042*tl(i/16)+.0006) for i,x_ in enumerate(X_)]),lambda t:.0050*tl(t)**.6*(1-.22*np.exp(-((t-.49)/.07)**2))+.0005,8,up=(0,-1,0),forma=lambda q:(1,.62));pon('LabioA',A,B_,'#8e1c2c','coraza','head',imp=JUSTO)
    A,B_=tub(np.array([cae(x_,bz(x_)-.0052*tl(i/16)-.0006) for i,x_ in enumerate(X_)]),lambda t:.0064*tl(t)**.7+.0005,8,up=(0,-1,0),forma=lambda q:(1,.66));pon('LabioB',A,B_,'#b02838','coraza','head',gesto=('man',1.),imp=JUSTO)
    for s in(1,-1): G+=[tira2([(s*.048,.103),(s*.063,.108),(s*.078,.120)],.0046,CR),tira2([(s*.046,.092),(s*.062,.095),(s*.077,.103)],.0040,CR)]
    G+=[tira2([(0,.238),(0,.222),(0,.190)],.0075,CR),tira2([(-.012,.232),(-.012,.220),(-.006,.202)],.0040,CR),tira2([(.012,.232),(.012,.220),(.006,.202)],.0040,CR)];pon('Pintura',*une(G),'piel','head',imp=JUSTO)
    G=[]
    for i in range(9):
        t=(i-4)/4;xx=t*.031;zz=bz(xx)+.0046;c=E(xx,-.114+.019*t*t,zz);vv=Vol(c-.013,c+.013,.0016);vv.mas(vv.caja(c,(.0037,.0032,.0052+(.0035 if abs(i-4)==2 else 0)),.0018,rot(0,0,-t*34)));a,b=vv.malla(1);G.append((a,b,'#fffaf0'))
    pon('Dientes',*une(G),'coraza','head')
    for s,n in LA:   # colmillos de abajo, de oro el izquierdo
        P=spl([E(s*.0265,-.112,bz(.0265)-.012),E(s*.0290,-.1235,bz(.0265)+.004),E(s*.0315,-.1225,bz(.0265)+.021)],7);V,F=tub(P,lambda t:.0066*(1-t)**.6+.0005,8);pon('Colmillo.'+n,V,F,OR if s>0 else '#fff6dc','coraza','head',gesto=('man',1.))
        c=E(s*EY[0],EY[1],EY[2]);r=.0292;fo=(1.12,.92,.88);ojo(n,c,r,(s*.10,-1,-.01),('#fffbe8','#f0d0b0'),('#ffe23a','#e8780c'),'#1c0a10',(14,38),1,fo)
        parpado(n,c,r,(.52 if s>0 else .40),10,s,pal('#5a1020','#7a1a28','#92242e','#ac3038','#ffd8c0'),1,.0032,'#160a12','piel',fo);parpado(n,c,r,-.70,-12,s,pal('#8a2028','#a83030','#c84034','#e05a44','#f07a58'),0,.0012,'#5a1020','piel',fo)
        # rabillo pintado y ceja de fuego
        P=spl([E(s*.060,-.0975,.150),E(s*.073,-.083,.160),E(s*.086,-.062,.176)],7);pon('Rabillo.'+n,*tub(P,lambda t:.0048*(1-t)**.7+.0003,6,up=(0,-1,0),forma=lambda q:(1,.5)),'#160a12','pelo','head',imp=JUSTO)
        B=spl([E(s*.012,-.1275,.1660),E(s*.034,-.1310,.1830),E(s*.060,-.1130,.2030),E(s*.090,-.0760,.2360)],14);pon('Ceja.'+n,*tub(B,lambda t:.0098*(.45+.55*min(1,t*3.5))*(1-t)**.55+.0006,9,up=(0,-1,0),forma=lambda q:(1.15,.55)),'#ffffff','pelo','head')
def orejas(col):
    for s,n in LA:
        P=spl([E(s*.080,.004,.122),E(s*.112,.012,.136),E(s*.150,.030,.158),E(s*.186,.054,.186)],12);V,F=tub(P,lambda t:.0290*(.62+.38*sin(pi*min(1,.25+t*.9)))*(1-t)**.45+.0008,12,up=(0,-1,0),forma=lambda q:(1,.42 if sin(q)>0 else .16));N=nrm(V,F);C=tono(N,'#bc3830','#e85a42');pon('Oreja.'+n,V,F,C,'piel','head')
        P2=P+np.array([0,-.0065,.001]);pon('OrejaD.'+n,*tub(P2[1:-2],lambda t:.0150*sin(pi*(.2+.75*t))+.0005,7,up=(0,-1,0),forma=lambda q:(1,.35)),'#7a1a26','piel','head',imp=JUSTO)
        G=[(*aro(E(s*.118,.004,.120),rot(90,0,0),.0130,.0030,16,5),OR),(*aro(E(s*.142,.018,.138),rot(90,0,0),.0110,.0028,16,5),OR)];R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,-1,0)],1);G+=lamina(rayo_(.034),E(s*.120,-.004,.072),R,.0040,O2,OR,.0026);pon('Pendiente.'+n,*une(G),'metal','head',imp=JUSTO)
def cuernos(col):
    for s,n in LA:
        L=spl([E(s*.044,-.066,.225),E(s*.066,-.098,.268),E(s*.096,-.096,.326),E(s*.108,-.052,.388),E(s*.088,.004,.438)],70);G=[]
        T,I=tr([0,.10,.16,.62,.68,1.],[2,1,10,1,7],.004);CO=['#5a1424',OR,'#2a1226',OR,O2];Q=L[np.clip((np.array(T)*69).round().astype(int),0,69)]+0.;T=np.array(T)
        for k in range(1,len(Q)):
            if np.linalg.norm(Q[k]-Q[k-1])<1e-6: Q[k]=Q[k-1]+(L[-1]-L[-2])*.05
        def ra(i): t=T[i];return .0320*(1-t)**.62*(1+(.09 if I[i]==2 and i%2 else 0))*(1.16 if I[i] in(1,3) else 1)+.0006
        V,F=tub(Q,[ra(i) for i in range(len(Q))],12,up=(0,-1,0));C=np.repeat(np.array([hx(CO[i]) for i in I]),12,0);pon('Cuerno.'+n,V,F,C,'coraza','head',imp=JUSTO)
# ------------------------------------------------ melena
def mecha(P,w,up,c,pt,m=8,g=.46,cor=.70,n=(6,3)):
    S=spl(P,80);T,I=tr([0,cor,1.],list(n),.006);T=np.array(T);Q=np.stack([np.interp(T,np.linspace(0,1,80),S[:,k]) for k in range(3)],1);r=[w*(.42+.58*sin(pi*min(1,t*1.55)*.5))*(1-max(0,t-.30)/.70)**.72+.0006 for t in T];V,F=tub(Q,r,m,up=tuple(up),forma=lambda q:(1,g));return V,F,np.repeat(np.array([hx(c),hx(pt)])[I],m,0)
def melena(col):
    c=E(0,.012,.190);R=np.array([.094,.108,.106]);r=rs(12);V,F=bola(c,R*1.05,14,22);q=V-CFG['O'];m=(q[:,1]<-.030)&(q[:,2]<.232);V[m]+=(E(0,.05,.18)-V[m])*.45;pon('Craneo',V,F,'#bdb2da','pelo','head');G=[]
    def di(a,el): a,el=radians(a),radians(el);return V3(sin(a)*cos(el),-cos(a)*cos(el),sin(el))
    W=['#ffffff','#f1ecff','#e2daf6','#cfc5ea'];TP=[EL,'#3f8cff','#9aecff']
    def capa_m(n,a0,a1,el,L,w,fin,tono_,curva,sube=0,des=0.):
        for i in range(n):
            a=a0+(a1-a0)*(i+.5)/n+r.uniform(-4,4);d=di(a,el+r.uniform(-5,5));p=c+d*R*.88;l=L*r.uniform(.88,1.14);h=nor(d*[1,1,0]+1e-6);e=nor(h*fin[0]+V3(0,fin[1],fin[2]));lat=np.cross((0,0,1),h)*curva*(1 if i%2 else -1);P=[p,p+d*l*.34+V3(0,0,sube),p+d*l*.46+e*l*.34+lat,p+d*l*.40+e*l*.72+lat*.2,p+d*l*.44+e*l*1.02-lat*1.4+h*l*.10];G.append(mecha(P,w*r.uniform(.9,1.1),d,W[min(3,max(0,tono_+(i%2)))],TP[(i+tono_)%3]))
    n=118;i_=np.arange(n)+.5;ph=np.arccos(1-2*i_/n);th=pi*(1+5**.5)*i_
    for k in range(n):
        d=nor(V3(cos(th[k])*sin(ph[k]),sin(th[k])*sin(ph[k]),cos(ph[k]))+r.randn(3)*.05);a=degrees(np.arctan2(d[0],-d[1]))
        if (abs(a)<50 and d[2]<.80) or d[2]<-.62 or (abs(a)<64 and d[2]<.30): continue
        h=nor(d*[1,1,0]+1e-6);z=d[2];e=nor(h*(.35+.75*(1-abs(z)))+V3(0,.12,1.5*z-.50+.55*max(0,z)));l=(.158+.050*max(0,z)+.030*max(0,-z)+.020*max(0,d[1]))*r.uniform(.85,1.18);p=c+d*R*.86;lat=np.cross((0,0,1),h)*.020*(1 if k%2 else -1);P=[p,p+d*l*.36,p+d*l*.52+e*l*.30+lat,p+d*l*.50+e*l*.66+lat*.4,p+d*l*.50+e*l*.98-lat*1.3+V3(0,0,.018)]
        G.append(mecha(P,.0440*r.uniform(.85,1.12),d,W[int(np.clip(1.6-1.9*z+r.uniform(-.6,.6),0,3))],TP[r.choice(3,p=[.45,.30,.25])],cor=r.uniform(.66,.78),n=(5,2),m=7))
    # flequillo partido
    for s in(1,-1):
        for k,(x0,x1,zf,w) in enumerate(((.006,.030,.196,.017),(.020,.058,.190,.020),(.036,.086,.158,.024),(.056,.106,.108,.026))): G.append(mecha([E(s*x0,-.062,.290-.008*k),E(s*(x0+(x1-x0)*.35),-.120+.010*k,.285-.010*k),E(s*(x0+(x1-x0)*.8),-.134+.018*k,(.285+zf)/2),E(s*x1,-.128+.022*k,zf)],w,(s*.4,-1,.3),W[k%2],TP[k%3],cor=.74,n=(6,2)))
    G.append(mecha([E(.002,-.055,.292),E(-.004,-.120,.290),E(-.012,-.140,.245),E(-.004,-.139,.200)],.017,(0,-1,.3),W[1],EL,cor=.72,n=(6,2)))
    pon('Melena',*une(G),'pelo','head',imp=JUSTO)
    # dos mechones largos atados con cordon rojo y remate de oro
    for s,n in LA:
        P=np.array([E(s*.086,-.058,.215),E(s*.114,-.080,.100),E(s*.110,-.092,-.010),E(s*.104,-.100,-.095),E(s*.110,-.104,-.175)]);H=cadena('mk'+n,'head',P,r=.026,g=6,k=9,kf=.5,d=.88);G=[mecha([*P[:-1],P[-1]+[0,0,-.02]],.0285,(0,-1,0),'#ffffff',EL,g=.60,cor=.80,n=(8,3))];S=spl(P,40)
        for j in(17,19,21): G.append((*aro(S[j],base(S[j+1]-S[j-1]),.0215,.0056,12,6),'#d8302c'))
        for j in(14,24): G.append((*aro(S[j],base(S[j+1]-S[j-1]),.0215,.0068,12,6),OR))
        pon('Mechon.'+n,*une(G),'pelo',H,imp=JUSTO)
def mascara(col):
    # mascara de fiesta ladeada sobre el pelo
    c=E(-.124,-.118,.268);d=nor(V3(-.50,-.86,.22));x=nor(np.cross((0,0,1),d));z=np.cross(d,x);R=np.stack([x,z,d],1);X=lambda a,b,e:c+R@V3(a,b,e)*1.12;v=Vol(c-.115,c+.115,.0030);v.mas(v.ell(X(0,.004,0),(.062,.078,.034),R));v.mas(v.ell(X(0,-.052,.006),(.036,.030,.026),R),.02);v.menos(v.ell(X(0,0,-.026),(.056,.072,.034),R),.004)
    for s in(1,-1): v.mas(v.ell(X(s*.036,-.018,.022),(.018,.014,.012),R),.012);v.mas(v.tubo([X(s*.008,.024,.026),X(s*.030,.034,.026),X(s*.050,.052,.012)],[.010,.011,.007]),.012)
    v.mas(v.tubo([X(0,.012,.034),X(0,-.012,.050)],[.006,.0095]),.014);V,F=v.malla();N=nrm(V,F);u=(V-c)@R/1.12;C=tono(N,'#d8ccdc','#ffffff')
    pon('Mascara',V,F,C,'coraza','head');G=[(*bola(X(0,-.043,.0335),(.041,.0150,.0110),9,16,R),'#5a0c1c')]
    for s in(1,-1):
        G.append((*bola(X(s*.027,.012,.0275),(.0165,.0070,.0090),7,12,R@rot(0,0,s*18)),'#1a0a16'));G.append((*bola(X(s*.026,.012,.0345),(.0050,.0050,.0040),5,8,R),OR));G.append((*tub(spl([X(s*.007,.022,.040),X(s*.028,.034,.040),X(s*.056,.062,.018)],8),lambda t:.0105*(1-t)**.5+.0006,7,up=tuple(d),forma=lambda q:(1,.6)),'#d8302c'));G.append((*bola(X(s*.042,-.018,.034),(.0120,.0100,.0050),6,10,R),'#e8505a'))
        for k in range(3): G.append((*tub([X(s*(.006+.0112*k),-.032+.001*k,.0455-.0035*k),X(s*(.006+.0112*k),-.043+.001*k,.0460-.0035*k)],[.0056,.0040],6),OR))
        G.append((*tub(spl([X(s*.030,.058,.016),X(s*.046,.084,.022),X(s*.044,.116,.014)],8),lambda t:.0125*(1-t)**.6+.0004,8),OR));G.append((*tub([X(s*.018,-.032,.036),X(s*.019,-.055,.044)],[.0058,.0006],6),'#fffaf0'));G.append((*tub([X(s*.026,-.054,.030),X(s*.030,-.026,.042)],[.0062,.0006],6),'#fffaf0'));G.append((*bola(X(s*.060,.012,.004),(.010,)*3,6,9),'#d8302c'))
    pon('MascaraOro',*une(G),'metal','head',imp=JUSTO)
# ------------------------------------------------ tronco
def ap(t): return np.interp(t,[.05,.40,.80,1.0,1.1],[.052,.056,.064,.058,.050])
def tronco(col):
    y,zc,L=medidas();z1=zc+L;v=Vol((-.29,y-.22,zc-.12),(.29,y+.20,z1+.13),.0050)
    for h,a,b,d,g in((1.02,.130,.082,0,.072),(.84,.148,.104,-.004,.095),(.68,.140,.112,-.014,.080),(.44,.112,.090,0,.095),(.22,.116,.092,0,.095),(.02,.142,.108,.002,.095)): v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.06)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.05,y-.002,z1+.016),a+[0,0,.004]],[.055,.060]),.05)
    v.mas(v.ell((0,y+.004,z1+.002),(.078,.060,.042)),.05);cuello(.0590,.0510,PA,PB,nuez=0,musc=.9,trap=.080);global SUP;SUP=sup=superf(v,y,zc,L)
    V,F=v.malla();N=nrm(V,F);t=(V[:,2]-zc)/L;x=V[:,0];ax=np.abs(x);fr=V[:,1]<y-.01;cen=(fr&(ax<ap(t)+.012))|(V[:,2]>z1+.045);H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05)
    C=tono(N,'#1c2f70','#2c4aa0');C[cen]=tono(N,PA,PB)[cen];V=V+N*(.012*~cen)[:,None];lados(V,F,cen,'Pecho','Tronco',C,'piel','tela',H,PB,'#26408e')
    # vendas del pecho: vueltas solapadas de verdad
    G=[];ex=lambda V:np.tile([0,-1.,0],(len(V),1));ed=np.linspace(.16,.90,9)
    for i in range(8):
        a,b=ed[i]-.012,ed[i+1]+.012;inc=.030*(1 if i%2 else -1);f=lambda u,w:sup((u-.5)*2*(ap(a+(b-a)*w)+.020),a+(b-a)*w+inc*(u-.5),.0050+.0042*sin(pi*w)+.0014*(i%2));Vv,Ff,p,q=m3(f,np.linspace(0,1,11),[0,.12,.5,.88,1.],ex);G.append((Vv,Ff,np.array([hx('#c9bedd'),hx('#fffdf6'),hx('#fffdf6'),hx('#f2ecf8'),hx('#c9bedd')])[q]))
    pon('Vendas',*une(G),'tela',cerca(TR,.05),imp=JUSTO)
    # cuello de la casaca: banda roja con filo de oro
    G=[]
    for s in(1,-1):
        f=lambda u,w:sup(s*(ap(.04+1.05*u)+.006+.044*w),.04+1.05*u,.0185+.006*sin(pi*w));W,iw=tr([0,.16,.84,1],[1,2,1]);Vv,Ff,p,q=m3(f,np.linspace(0,1,20),W,ex);G.append((Vv,Ff,np.array([hx(c) for c in(OR,'#d8302c',OR)])[np.array(iw)[q]]))
    pon('Cuello',*une(G),'tela',H,imp=JUSTO);G=[]
    # collar de cuentas con tres magatamas
    n=19
    for i in range(n):
        a=(i/(n-1)-.5)*2;p=sup(a*.090,1.10-.34*(1-abs(a)**2.2),.030);k=.0165+.0035*(1-abs(a))
        if i in(5,9,13):
            G.append((*tub([p+[.012*cos(t*4.4)*(1-.2*t)-.002,-.006,.014-.034*t+.006*sin(t*4)] for t in np.linspace(0,1,8)],lambda t:.0125*(1-t)**.6+.001,7,up=(0,-1,0)),OR))
        else: G.append((*bola(p,(k,)*3,6,9),[NE,'#d8302c'][i%2]))
    pon('Collar',*une(G),'coraza',{'spine01':.6,'spine02':.4},imp=JUSTO)
# ------------------------------------------------ tambores
DET=np.stack([V3(-1,0,0),V3(0,0,1),V3(0,1,0)],1)
def tamborcito(c,R,r,h,body,m=22):
    B=[]
    for s in(1,-1): B+=[(.001,s*h*1.02,r*.70,s*h*1.02,CR),(r*.70,s*h*1.02,r*.92,s*h,'#f0dcb4'),(r*.92,s*h,r*1.05,s*h*.97,OR),(r*1.05,s*h*.97,r*1.07,s*h*.66,OR)]
    B+=[(r*1.00,-h*.68,r*1.12,-h*.22,body),(r*1.12,-h*.22,r*1.12,h*.22,'#8e1a24' if body!='#8e1a24' else body),(r*1.12,h*.22,r*1.00,h*.68,body)];return tiras_t(c,R,B,m)
def tambores(col):
    y,zc,L=medidas();o=CFG['O'];c0=V3(0,y+.255,o[2]+.035);Rr=.545;G=[];S=[];K=[];A=np.radians(np.linspace(-124,124,7))
    P=[c0+V3(sin(a)*Rr*1.04,.0,cos(a)*Rr) for a in np.linspace(-radians(134),radians(134),56)];G.append((*tub(P,.0150,7,up=(0,1,0)),'#7a1622'));
    for dy in(-.013,.013): G.append((*tub(np.array(P)+[0,dy,0],.0050,5,up=(0,1,0)),OR))
    for j,a in enumerate(A):
        c=c0+V3(sin(a)*Rr*1.04,0,cos(a)*Rr);r=.092 if j==3 else .080;S+=tamborcito(c,DET,r,.052,'#c8282c')
        for s in(1,-1):
            R=DET if s>0 else FRONTAL;K+=lamina(rayo_(r*.52),c+R[:,2]*.0555,R,.0034,[AZ,'#d8302c'][j%2])
            for i in range(8): t=2*pi*i/8;G.append((*bola(c+DET[:,2]*s*.043+(DET[:,0]*cos(t)+DET[:,1]*sin(t))*r*1.075,(.0078,)*3,3,5),O2))
    # nubes en espiral en los extremos
    for s in(1,-1):
        c=P[-1 if s>0 else 0]+V3(-s*.012,0,-.040)
        for k,(dx,dz,q,g) in enumerate(((0,0,.058,.0210),(-s*.074,-.016,.044,.0175),(s*.050,-.052,.038,.0160))): T=np.linspace(0,1,20);G.append((*tub([c+V3(dx+s*cos(1.2-t*8.2)*q*(1-.78*t),0,dz+sin(1.2-t*8.2)*q*(1-.78*t)) for t in T],lambda t:g*(1-.45*t),7,up=(0,1,0)),CR if k else '#ffffff'))
    # soportes a la espalda
    for s in(1,-1): G.append((*tub(spl([(s*.050,y+.120,zc+L*.80),(s*.150,y+.215,zc+L*.98),c0+V3(s*sin(radians(76))*Rr*1.02,0,cos(radians(76))*Rr)],10),.0130,7),'#7a1622'))
    pon('Halo',*une(G),'metal',ESP,imp=JUSTO);pon('Tambores',*une(S),'coraza',ESP,imp=JUSTO);pon('RayosTambor',*une(K),'tela',ESP,imp=JUSTO)
    # taiko de guerra
    c=V3(0,y+.275,zc+L*.60);r,h=.215,.118;B=[(0,h*1.03,r*.60,h*1.03,CR),(r*.60,h*1.03,r*.66,h*1.025,'#1a1226'),(r*.66,h*1.025,r*.84,h*1.01,CR),(r*.84,h*1.01,r*.97,h*.99,'#d8302c'),(r*.97,h*.99,r*1.07,h*.95,OR),(r*1.07,h*.95,r*1.09,h*.66,OR),(r*1.03,h*.68,r*1.16,h*.25,'#c8282c'),(r*1.16,h*.25,r*1.17,h*.08,OR),(r*1.17,h*.08,r*1.17,-h*.08,'#8e1a24'),(r*1.17,-h*.08,r*1.16,-h*.25,OR),(r*1.16,-h*.25,r*1.03,-h*.80,'#c8282c'),(r*1.03,-h*.80,0,-h*.82,'#5a1018')]
    pon('Taiko',*une(tiras_t(c,DET,B,40)),'coraza',ESP,imp=JUSTO);G=[]
    for i in range(24): t=2*pi*i/24;G.append((*bola(c+DET[:,2]*h*.80+(DET[:,0]*cos(t)+DET[:,1]*sin(t))*r*1.085,(.0115,)*3,5,8),O2))
    for s in(1,-1): q=c+V3(s*r*1.17,0,.02);G.append((*aro(q+V3(s*.004,0,-.030),rot(0,90,0)@rot(0,s*12,0),.036,.0080,18,6),OR));G.append((*bola(q,(.020,)*3,6,9),O2))
    pon('TachasTaiko',*une(G),'metal',ESP,imp=JUSTO);G=[]
    for j in range(3):   # tres comas del trueno
        a=2*pi*j/3+.5;T=np.linspace(0,1,15);Q=[c+DET[:,2]*h*1.05+(DET[:,0]*cos(a+t*2.5)+DET[:,1]*sin(a+t*2.5))*(.050+.058*t**1.2) for t in T];G.append((*tub(Q,lambda t:.0400*(1-t)**.72+.002,12,up=tuple(DET[:,2]),forma=lambda q:(1,.14)),['#d8302c',AZ,OR][j]))
        G.append((*bola(Q[0]+DET[:,2]*.0045,(.0135,.0135,.004),5,10,DET),CR))
    pon('Trueno',*une(G),'coraza',ESP,imp=JUSTO)
# ------------------------------------------------ cadera
def cadera(col):
    y,zc,L=medidas();z=zc+L*.105;rx,ry=.160,.132;G=[];n=60;CC=['#fff6dc','#e6cc94','#f6e2b4']
    for j in range(3): A=np.linspace(0,2*pi,n+1);P=[V3(sin(a)*(rx+.0165*cos(a*11+j*2.094)),y-cos(a)*(ry+.0165*cos(a*11+j*2.094)),z+.0185*sin(a*11+j*2.094)-.008*cos(a)) for a in A];G.append((*tub(P,.0195,6,cap=False),CC[j]))
    pon('Soga',*une(G),'tela',{'root':.45,'spine05':.55},imp=JUSTO);G=[]
    for a in(-128,-62,-34,34,62,128):   # papeles en zigzag
        a=radians(a);o=nor(V3(sin(a),-cos(a),0));x=nor(np.cross((0,0,1),o));p=V3(sin(a)*(rx+.034),y-cos(a)*(ry+.034),z-.024)
        for j in range(3): s=1 if j%2 else -1;G+=lamina([(-.019,0),(.019,0),(.027,-.040),(-.011,-.040)],p+x*.011*s+V3(0,0,-.037*j)+o*(.005*j),np.stack([x*s,V3(0,0,1),o],1),.0022,'#ffffff' if j%2 else '#e2daf2')
    pon('Papeles',*une(G),'tela',{'root':.7,'spine05':.3},imp=JUSTO)
    # placa de oro con rayo
    d=nor(V3(0,-1,.05));p=V3(0,y-ry-.040,z-.012);x=V3(1,0,0);R=np.stack([x,np.cross(d,x),d],1);R[:,1]*=np.sign(R[2,1]);G=tiras_t(p,R,[(0,.012,.030,.012,'#8e1a24'),(.030,.012,.036,.016,O2),(.036,.016,.056,.010,OR),(.056,.010,.060,-.006,ON)],26)+lamina(rayo_(.026),p+d*.015,R,.0040,O2,OR,.0022)+[(*bola(p+d*.008+(R[:,0]*cos(t)+R[:,1]*sin(t))*.046,(.0066,)*3,4,6),O2) for t in np.linspace(0,2*pi,11)[:-1]];pon('Placa',*une(G),'metal',{'root':.6,'spine05':.4},imp=JUSTO)
    # faldon rojo delantero y placas laterales
    ex=lambda V:(V-[0,y,0])*[1,1,0]
    def f(u,v): a=(u-.5)*1.02;q=v;return V3(sin(a)*(rx+.030)*(1+.10*q),y-cos(a)*(ry+.036+.052*q)+.000,z-.012-.400*q-.030*(1-abs(2*u-1))*(q>.999))
    U,iu=tr([0,.09,.91,1],[1,8,1]);E_=[0,.10,.19,.25,.34,.40,.49,.55,.64,.70,.79,.92,1.];W,iw=tr(E_,1);on=lambda u,v:v+.045*(abs(2*u-1)-.5)*np.clip(v*6,0,1)*np.clip((1-v)*9,0,1);H=cads('dl','pelvis',f,[.25,.75],3,c=80,r=.022,k=14);V,F,p_,q_=m3(lambda u,v:f(u,on(u,v)),U,W,ex);C=np.array([hx(c) for c in(['#d8302c','#d8302c',OR,'#a81c26',OR,'#d8302c',OR,'#a81c26',OR,'#d8302c','#d8302c',OR])])[np.array(iw)[q_]];C[np.isin(np.array(iu)[p_],(0,2))]=hx(OR);G=[(V,F,C)];V,F,_,_=m3(f,np.linspace(0,1,6),np.linspace(0,1,6),ex,-.006);G.append((V,F,hx('#6a1020')));pon('Faldon',*une(G),'tela',H,imp=JUSTO)
    for s,n in LA:
        def g(u,v): a=s*radians(84)+(u-.5)*.98;return V3(sin(a)*(rx+.036+.075*v**1.1),y-cos(a)*(ry+.034+.060*v),z-.014-.225*v)
        H=cads('pl'+n,'pelvis',g,[.5],2,c=80,r=.022,k=18);G=[]
        for k in range(3):
            v0,v1=k/3-.02*(k>0),(k+1)/3+.03;h=lambda u,w:g(u,v0+(v1-v0)*w)*1.+nor((g(u,v0)-[0,y,0])*[1,1,0])*(.006+.012*w);W,iw=tr([0,.70,1],[2,1]);V,F,p_,q_=m3(h,np.linspace(0,1,8),W,ex);G.append((V,F,np.array([hx(['#2a4aa8','#22398a','#1a2c6e'][k]),hx(OR)])[np.array(iw)[q_]]));V,F,_,_=m3(h,np.linspace(0,1,4),[0,1],ex,-.004);G.append((V,F,hx(A2)))
        p=np.array(g(.5,.42));d=nor((p-[0,y,p[2]]));R=np.stack([nor(np.cross((0,0,1),d)),V3(0,0,1),d],1);G+=lamina(rayo_(.046),p+d*.026,R,.0040,O2,OR,.0030);pon('Escarcela.'+n,*une(G),'coraza',H,imp=JUSTO)
    # palillos cruzados en la soga
    for s in(1,-1):
        b=V3(s*.150,y+.02,z+.02);e=nor(V3(s*.42,-.50,.80));P=[b+e*t for t in(-.20,-.06,-.05,.10,.17,.19)];V,F=tub(P,[.0150,.0165,.0165,.0175,.0170,.0080],9);C=np.repeat(np.array([hx(c) for c in('#d8302c','#d8302c','#f0c888','#f0c888','#ffe6b8','#ffe6b8')]),9,0);pon('Palillo%d'%(s%3),*une([(V,F,C),(*aro(b-e*.055,base(e),.0165,.0048,12,5),OR)]),'cuerno',{'root':.6,'spine05':.4},imp=JUSTO)
# ------------------------------------------------ brazos
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);d=nor(w-b)
        miembro('Brazo.'+n,[a+[-s*.02,0,.006],a,a+(b-a)*.45,b,b+(w-b)*.35,w],[.056,.058,.0555,.0435,.0470,.0340],lambda V,N,t:tono(N,PA,PB),'piel',U,.05)
        # hombrera lacada de cinco laminas
        o=nor(V3(s*.80,-.10,.58));e=nor(b-a);e=nor(e*.80+V3(s*.25,0,-.55));o=nor(o-e*(o@e));x=np.cross(e,o);c0=a-e*.050;G=[];ex=lambda V:V-(a+e*((V-a)@e)[:,None])
        for k in range(5):
            r0=.082+.012*k;q0=-.012+.041*k;an=1.12-.03*k;h=lambda u,t:c0+e*(q0+.054*t)+(o*cos((u-.5)*2*an)+x*sin((u-.5)*2*an)*1.14)*(r0+.012*t);W,iw=tr([0,.66,1],[1,1]);V,F,p_,q_=m3(h,np.linspace(0,1,13),W,ex);G.append((V,F,np.array([hx(['#d8302c','#c4282a','#b02228','#9a1c26','#841824'][k]),hx(OR)])[np.array(iw)[q_]]));V,F,_,_=m3(h,np.linspace(0,1,7),[0,1],ex,-.004);G.append((V,F,hx('#3a0c18')))
        R=np.stack([x,-e,o],1) if np.linalg.det(np.stack([x,-e,o],1))>0 else np.stack([-x,-e,o],1);q=c0+e*.085+o*.122;G+=tiras_t(q,R,[(0,.010,.026,.009,AZ),(.026,.009,.034,.012,O2),(.034,.012,.042,-.004,OR)],20)+lamina(rayo_(.020),q+o*.013,R,.0030,O2)
        G.append((*aro(c0+e*-.004,base(e),.074,.0125,20,6),'#d8302c'));pon('Hombrera.'+n,*une(G),'coraza','upperarm01.'+n,imp=JUSTO)
        # brazal azul con remates de oro y placa de rayo
        L=np.linalg.norm(w-b);f=lambda u,t:b+d*L*(.30+.60*t)+(lambda B:(B[:,0]*cos(2*pi*u)+B[:,1]*sin(2*pi*u)))(base(d))*(.0565-.0085*t+.010*(t>.93)+.012*(t<.07));W,iw=tr([0,.10,.36,.42,.66,.72,.90,1],1);V,F,p_,q_=m3(f,np.linspace(0,1,17),W,lambda V:V-(b+d*((V-b)@d)[:,None]));G=[(V,F,np.array([hx(c) for c in(OR,AZ,'#d8302c',AZ,'#d8302c',AZ,OR)])[np.array(iw)[q_]])]
        u=nor(V3(s*.75,-.45,.55));u=nor(u-d*(u@d));R=np.stack([np.cross(-d,u),-d,u],1);G+=lamina(rayo_(.040),b+d*L*.60+u*.060,R,.0055,O2,OR,.0032);pon('Brazal.'+n,*une(G),'coraza',cerca(U[2:],.03),imp=JUSTO)
        pon('Brazalete.'+n,*une([(*aro(a+(b-a)*.80,base(b-a),.0540,.0085,20,6),OR)]),'metal',U[1],imp=JUSTO)
        mano(n,.0155,lambda V,N:tono(N,PA,PB),'piel',(.030,.0230),garra=NE,lg=.020,h=.0030)
# ------------------------------------------------ piernas
def piernas(col):
    y,zc,L=medidas();pantalon(pal(A2,AZ,AZ,AZ,AZ),[.100,.090,.060],.40,lambda V,N,C:tono(N,'#1c2f70','#2c4aa0'),'tela',0.,46,.085,n='Pelvis')
    for s,n in LA:
        h,k,t,U=ejesp(n);fin=k+(t-k)*.42;P=spl([h+[0,0,.02],h+(k-h)*.45+[s*.012,0,0],k+[s*.014,-.004,.02],fin],60);nu=37
        def f(u,v_):
            q=2*pi*u;x_=v_*59;i=min(58,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(v_,[0,.06,.25,.50,.75,.90,.965,1.],[.090,.106,.126,.150,.162,.142,.104,.092]);pl=1+.045*sin(q*9)*sin(pi*min(1,v_*1.05));return V3(c[0]+s*cos(q)*r*pl,c[1]+sin(q)*r*pl*1.02,c[2]-.012*sin(pi*v_))
        om=lambda u,v_:v_+.030*cos(2*pi*u*5+(0 if s>0 else pi))*np.clip((v_-.42)*7,0,1)*np.clip((.90-v_)*8,0,1);W,iw=tr([0,.50,.535,.64,.67,.92,1.],[7,1,2,1,4,2]);ex=lambda V:(V-[P[30][0],P[30][1],0])*[1,1,0];V,F,p_,q_=m3(lambda u,v_:f(u,om(u,v_)),np.linspace(0,1,nu),W,ex);G=[(V,F,np.array([hx(c) for c in(AZ,CR,A3,CR,A2,OR)])[np.array(iw)[q_]])];pon('Bombacho.'+n,*une(G),'tela',cerca(U,.05),imp=JUSTO)
        p=np.array(f(-.165,.36));p1=np.array(f(-.165,.42));o=nor(V3(s*cos(-.165*2*pi),sin(-.165*2*pi),.18));z=nor(p-p1);x=nor(np.cross(z,o));z=np.cross(o,x);pon('RayoPierna.'+n,*une(lamina(rayo_(.082),p+o*.012,np.stack([x,z,o],1),.0055,O2,OR,.0042)),'metal',{U[0]:.3,U[1]:.7},imp=JUSTO)
        # vendas de la espinilla: vueltas solapadas con cordon
        a,b=k+(t-k)*.36,t+[0,0,.008];d=nor(b-a);Lp=np.linalg.norm(b-a);B=base(d);G=[];m=9
        for i in range(m):
            g=lambda u,w:a+d*Lp*((i+w*1.22)/m+.05*sin(2*pi*u+(i%2)*pi)/1.0)+(B[:,0]*cos(2*pi*u)+B[:,1]*sin(2*pi*u))*(np.interp((i+w)/m,[0,.3,1],[.056,.058,.044])+.004*sin(pi*w)+.0022*(1-w));V,F,p_,q_=m3(g,np.linspace(0,1,15),[0,.5,1.],lambda V:V-(a+d*((V-a)@d)[:,None]));G.append((V,F,np.array([hx('#fffdf6'),hx('#fffdf6'),hx('#cfc4e0')])[q_]))
        for sg in(1,-1): G.append((*tub([a+d*Lp*x_+(B[:,0]*cos(sg*x_*11)+B[:,1]*sin(sg*x_*11))*np.interp(x_,[0,.3,1],[.063,.066,.052]) for x_ in np.linspace(.04,.96,34)],.0052,5),'#d8302c'))
        pon('VendasP.'+n,*une(G),'tela',cerca([U[2],U[3]],.04),imp=JUSTO)
        pata(n,s,pal('#a82a2c','#c03a30','#dc4c3a','#ea5e44','#f07a58'),ancho=.92,talon=.040,mat='piel',fc=lambda V,N,C:tono(N,PA,PB),garra=NE,lg=.030,cana=.05)
        for q in PIEZ:
            if q['n'] in('Pie.'+n,'Garras.'+n): q['V'][:,2]+=.082
        # geta de madera lacada con correa roja
        fo=hue('foot.'+n,0);x0,y0=fo[0],fo[1];A=np.linspace(0,2*pi,40,endpoint=False);con=lambda e:[(x0+s*.004+.066*e*np.sign(sin(a))*abs(sin(a))**.75,y0-.070-np.sign(cos(a))*abs(cos(a))**.75*.158*e) for a in A];G=[]
        def losa(z0,z1,e0,e1,c):
            V=np.array([[X,Y,z0] for X,Y in con(e0)]+[[X,Y,z1] for X,Y in con(e1)]);m=40;F=[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)]+[tuple(range(m))[::-1],tuple(range(m,2*m))]
            if (nrm(V,F)[:m]*(V[:m]-V[:m].mean(0))).sum(1).mean()<0: F=[q[::-1] for q in F]
            G.append((V,F,c))
        losa(.058,.066,.96,1.,OR);losa(.066,.084,1.,1.,'#7a1622');losa(.084,.090,1.,.95,'#c88a4a')
        for dy in(-.150,.012): c=V3(x0+s*.004,y0+dy,.030);v=Vol(c-[.075,.030,.036],c+[.075,.030,.036],.006);v.mas(v.caja(c,(.056,.017,.030),.006));a_,b_=v.malla(1);G.append((a_,b_,'#5a1420'))
        for sg in(1,-1): G.append((*tub(spl([(x0+s*.004,y0-.165,.092),(x0+s*.004+sg*.030,y0-.118,.150),(x0+s*.004+sg*.062,y0-.030,.095)],10),.0110,7,forma=lambda q:(1,.7)),'#d8302c'))
        G.append((*bola((x0+s*.004,y0-.160,.112),(.014,)*3,6,9),OR));pon('Geta.'+n,*une(G),'coraza','foot.'+n)
TRIS.update(Brazo=900,Geta=1100)
PARTES=[cara,orejas,cuernos,melena,mascara,tronco,tambores,cadera,brazos,piernas]
