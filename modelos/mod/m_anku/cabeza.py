from lib import *
N0,N1,N2,N3,N4='#1e1638','#372a62','#54418a','#7d66bc','#b4a6ea'      # pelaje: noche con reflejo violeta
OR,ON,OC='#f2b83c','#a4661a','#ffeaa4';LA,L1,L3='#2446b8','#14246c','#6a96f4';TU,T1,T3='#2cbcae','#12686c','#92f0dc';RO,R1,R3='#d63e30','#861f24','#f58060'
MA,M1,M3='#efe0be','#a98a5e','#fff8e4';PA,P1,P3='#e4c488','#a87c44','#f8e6b8'
def pelaje(V,N,z=(1.7,2.0),s=1.):
    C=mix(hx(N1),hx(N2),np.clip(N[:,2]*.55+.42,0,1));C=mix(C,hx(N3),np.clip(N[:,2]*.9+N[:,1]*.25-.38+.30*ruido(V*[1,1,.45],34*s,3),0,1)*.75);C=mix(C,hx(N4),np.clip(N[:,2]*1.3-.98+.35*ruido(V*[1,1,.4],46*s,6),0,1)*.45);return mix(C,hx(N0),np.clip(-N[:,2]*.9-.25,0,1)*.85)
OJ=lambda s:V3(s*.0555,-.0790,1.8840)
def cara(col):
    H='head';v=Vol((-.16,-.32,1.60),(.16,.15,2.00),.0034);v.mas(v.ell((0,.004,1.885),(.100,.112,.092)))
    v.mas(v.tubo(spl([(0,-.070,1.872),(0,-.130,1.850),(0,-.200,1.836),(0,-.272,1.826)],48),np.interp(np.linspace(0,1,48),[0,.35,.7,1],[.062,.046,.034,.026])),.045)
    v.mas(v.tubo([(0,-.10,1.892),(0,-.17,1.862),(0,-.265,1.838)],[.024,.018,.014]),.028)       # caballete recto y noble
    for s in(1,-1):
        v.mas(v.ell((s*.064,-.035,1.835),(.042,.056,.046),rot(0,s*-20,0)),.04);v.mas(v.tubo([(s*.018,-.108,1.916),(s*.055,-.098,1.930),(s*.094,-.052,1.922)],[.013,.017,.011]),.022);v.mas(v.ell((s*.022,-.235,1.822),(.020,.036,.018)),.018)
        for k,(z,L) in enumerate(((1.842,.050),(1.815,.044),(1.792,.034))): v.mas(v.tubo([(s*.082,-.022,z),(s*(.100+L*.35),.004,z-.014),(s*(.104+L*.62),.026,z-.034)],[.018,.012,.0015]),.012)   # mechones de la mejilla
        v.menos(v.ell(OJ(s)+[s*.004,-.020,0],(.036,.030,.026),rot(0,s*-14,s*32)),.014)
    v.mas(v.tubo([(0,.030,1.86),(0,.012,1.74),(0,.0,1.62)],[.072,.062,.070]),.05)
    V,F=v.malla();N=nrm(V,F);C=pelaje(V,N);y=V[:,1];ho=np.clip((-.13-y)/.10,0,1);C=mix(C,hx(N0),ho*np.clip(.5-N[:,2],0,1)*.7)
    # filete dorado de la frente al hocico, y antifaz de la noche alrededor del ojo
    x=np.abs(V[:,0]);d=x-(.0055+.010*np.clip((y+.20)/.12,0,1));C=mix(C,hx(OR),np.clip(-d*420+.6,0,1)*(N[:,2]>.25)*(y<-.085)*(y>-.250))
    for s in(1,-1): q=V-OJ(s);C=mix(C,hx(N0),np.clip(1.5-np.linalg.norm(q/[.050,.05,.036],axis=1),0,1)*.9)
    pon('Craneo',V,F,C,'pelo',H,col)
    # mandibula: fina, con perilla ritual de oro y lapislazuli
    v=Vol((-.09,-.29,1.74),(.09,.02,1.86),.0032);v.mas(v.tubo(spl([(0,-.030,1.812),(0,-.110,1.800),(0,-.180,1.796),(0,-.236,1.798)],12),np.interp(np.linspace(0,1,12),[0,.4,.75,1],[.044,.030,.022,.016])));V,F=v.malla();N=nrm(V,F);C=pelaje(V,N);C=mix(C,hx(N4),np.clip(-N[:,1]*.9-.3,0,1)*.35);pon('Quijada',V,F,C,'pelo',H,col,gesto=('man',1.))
    P=spl([(0,-.205,1.782),(0,-.216,1.750),(0,-.222,1.712),(0,-.238,1.684)],26);V,F=tub(P,lambda t:.0125*(1+.30*t)*(1+.10*np.sign(sin(t*30)))*(1 if t<.93 else .6),12);t=np.repeat(np.linspace(0,1,26),12);C=np.where((np.sin(t*30)>0)[:,None],hx(OR),hx(LA));pon('Perilla',V,F,C,'metal',H,col,gesto=('man',1.))
    # boca: linea larga; la comisura izquierda se levanta un pelo, media sonrisa de funcionario
    for s,n in((1,'L'),(-1,'R')):
        k=.016 if s>0 else .002;P=spl([(0,-.292,1.812),(s*.016,-.268,1.806),(s*.027,-.215,1.808),(s*.042,-.150,1.813),(s*.066,-.100,1.822+k*.5),(s*.078,-.074,1.834+k)],30);V,F=tub(P,lambda t:.0040*(1-.5*t)+.0006,7);pon('Boca.'+n,V,F,'#08060e','cuero',H,col)
        q=P[9];V,F=tub([q+[s*.002,-.002,.002],q+[s*.004,-.004,-.012],q+[s*.003,-.003,-.024]],[.0062,.0045,.0006],8);pon('Colmillo.'+n,V,F,M3,'cuerno',H,col)
    v=Vol((-.04,-.33,1.79),(.04,-.25,1.87),.0026);v.mas(v.ell((0,-.290,1.834),(.023,.017,.0165)));v.mas(v.ell((0,-.293,1.820),(.011,.012,.012)),.012)
    for s in(1,-1): v.menos(v.ell((s*.0125,-.306,1.832),(.0060,.008,.0048),rot(0,s*20,0)),.004)
    V,F=v.malla();N=nrm(V,F);pon('Nariz',V,F,mix(hx('#0c0912'),hx('#5a5078'),np.clip(N[:,2]*1.4-.5,0,1)),'coraza',H,col)
def ojos(col):
    H='head'
    for s,n in((1,'L'),(-1,'R')):
        c=OJ(s);r=.0400;mira=nor(V3(s*.27,-1,-.08));x=nor(np.cross((0,0,1),-mira));z=np.cross(-mira,x);M=np.stack([x,z,mira],1)
        # ojo dorado entero, con pupila redonda y aro azul de noche
        an=[0,5,9,12,14.5,15.3,18,20,21,28,33,40,50,62,76,92,115,145,180];m=48;V=[];C=[]
        for a in an:
            for q in np.linspace(0,2*pi,m,endpoint=False):
                V.append([sin(radians(a))*cos(q),sin(radians(a))*sin(q),cos(radians(a))]);h=sin(q)
                if a<=14.5: k=hx('#0b0714')
                elif a<=20: k=hx('#7a3208')
                else: k=mix(hx('#fff0a0'),hx('#f59a1c'),np.array([np.clip(h*.55+.35+(a-40)/110,0,1)]))[0]
                C.append(k)
        F=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(len(an)-1) for j in range(m)];pon('Ojo.'+n,(np.array(V)@M.T)*r+c,F,np.array(C),'ojo',H,col);G=[]
        for q,w in((-.24*x+.20*z,.0070),(.24*x-.20*z,.0036)): e=nor(mira+q);G.append((*bola(c+e*r*.995,(w,w,w*.35),8,14,base(e)),'#ffffff'))
        pon('Brillo.'+n,*une(G),'luz',H,col)
        # parpados: el de arriba cae pesado y recto (tres mil anos de turno); el de abajo, plano
        def tapa(z0,inc,arr,rr):
            v=Vol(c-.054,c+.054,.0023);v.mas(v.ell(c,(rr,rr,rr)));v.menos(v.ell(c,(r+.0006,)*3));q=nor(V3(s*sin(radians(inc)),0,-cos(radians(inc)) if arr else cos(radians(inc))));v.y(v.plano(c+[0,0,z0],q),.003);v.y(v.plano(c+[0,.012,0],(0,1,0)),.004);return v.malla()
        al=.0165 if s>0 else .0080
        V,F=tapa(al,9 if s>0 else 5,1,r+.0056);N=nrm(V,F);C=mix(hx(N2),hx(N3),np.clip(N[:,2]*.9,0,1));b=V[:,2]-c[2]-al-(V[:,0]-c[0])*s*np.tan(radians(9 if s>0 else 5));C=mix(C,hx(OR),np.clip((.0062-b)*420,0,1));pon('ParpadoA.'+n,V,F,C,'coraza',H,col,gesto=('par',1.),imp=1.6)
        V,F=tapa(-.0175,14,0,r+.0046);pon('ParpadoB.'+n,V,F,OR,'metal',H,col)
        # kohl de oro: rabillo larguisimo hacia la sien y lagrima del halcon
        G=[(*tub(spl([c+[s*-.004,-.038,-.023],c+[s*-.006,-.040,-.036],c+[s*.006,-.030,-.052],c+[s*.020,-.020,-.050]],16),lambda t:.0046*(1-t)**.5+.0006,8,up=(0,-1,0),forma=lambda q:(1,.6)),OR)]
        pon('Kohl.'+n,*une(G),'metal',H,col)
        k=.016 if s>0 else 0;P=spl([(s*.014,-.118,1.925+k*.1),(s*.046,-.113,1.934+k),(s*.082,-.080,1.936+k*1.1),(s*.106,-.040,1.922+k*.4)],20);V,F=tub(P,lambda t:.0088*(1-.75*t)*(.5+.5*min(1,t*6))+.0008,10,up=(0,-1,0),forma=lambda q:(1,.75));pon('Ceja.'+n,V,F,OR,'metal',H,col)
DE={'L':nor(V3(.70,.06,.72)),'R':nor(V3(-.90,.04,.42))}   # la izquierda sube con la pluma; la derecha cede bajo el peso de la bola
LE=.330
def oreja(s,n):
    b=P_(s,.056,.012,1.948);d=DE[n];fr=nor(V3(s*.22,-1,.12));fr=nor(fr-d*(fr@d));x=np.cross(d,fr);return b,d,fr,x
def orejas(col):
    H='head'
    for s,n in((1,'L'),(-1,'R')):
        b,d,fr,x=oreja(s,n);an=lambda t:.066*max(0,sin(pi*min(1,.24+t*.74)))**.72+.0012;cae=0 if s>0 else .060
        ej=lambda t:b+d*LE*t+fr*(.018*sin(pi*t))+V3(0,0,-cae*t**2.2)
        def f(u,v): a=(u-.5)*2;w=an(v);return ej(v)+x*w*sin(a*1.35)/sin(1.35)*1.0+fr*(-.052*(1-.55*v)*(1-(abs(a))**2.0)*(w/.066)+.012*abs(a)**3)
        V,F,u,v,ca=malla2(f,25,44,.0085);
        if (nrm(V,F)[:25*44]@fr).mean()<0: F=[q[::-1] for q in F]
        a=np.abs(u-.5)*2;C=pelaje(V,nrm(V,F));de=(ca==0);I=mix(hx('#7a3a6a'),hx('#d8788a'),np.clip(1-a*1.1,0,1)*np.clip(1.1-v,0,1));I=mix(I,hx(N0),np.clip((a-.62)*5,0,1));I=mix(I,hx('#3a1c44'),np.clip(np.sin(v*60+a*9)*.6-.2,0,1)*.35);C[de]=I[de];pon('Oreja.'+n,V,F,C,'pelo',H,col)
        G=[]   # mechones que tapan la base
        for j in range(5): q=b+x*(-.030+.015*j)+fr*(.004);G.append((*tub(spl([q-d*.01,q+d*.045+fr*.018,q+d*(.105-.012*abs(j-2))+fr*.006+x*(-.012+.006*j)],9),lambda t:.0100*(1-t)**.7+.0006,7),[N3,N2,N4,N2,N3][j]))
        pon('Mechones.'+n,*une(G),'pelo',H,col)
        G=[]   # aros en la oreja y remate de oro del que cuelga el platillo
        for t_,g,c_ in((.30,.0062,OR),(.355,.0050,TU),(.41,.0062,OR)): G.append((*tub([np.array(f(u_,t_))+fr*.0+nor(np.array(f(u_,t_))-ej(t_)-fr*.02)*.004 for u_ in np.linspace(0,1,25)]+[ej(t_)+x*an(t_)*k_+fr*.016 for k_ in(.55,0,-.55)]+[np.array(f(0,t_))],g,8,cap=False),c_))
        V=[];m=16
        for t_ in np.linspace(.80,1.0,9):
            for q in np.linspace(0,2*pi,m,endpoint=False): V.append(ej(t_)+x*cos(q)*(an(t_)+.006)+fr*(sin(q)*(an(t_)*.45+.008)-.012*(1-t_)*4))
        F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(8) for j in range(m)]+[tuple(range(8*m,9*m)),tuple(range(m))[::-1]];V=np.array(V);G.append((V,F,mix(np.tile(hx(OR),(len(V),1)),hx(OC),np.repeat(np.linspace(0,1,9),m)*.5)))
        if (nrm(V,F)*(V-ej(.9))).sum(1).mean()<0: G[-1]=(V,[q[::-1] for q in F],G[-1][2])
        e=ej(1.);G.append((*bola(e,.0135,8,12),OR));G.append((*aro(ej(.80)-fr*.012,np.stack([x,fr,d],1),1,.0055,ab=(an(.80)+.006,an(.80)*.45+.009)),TU));pon('OroOreja.'+n,*une(G),'metal',H,col)
        # ---- platillo
        an0=e+V3(0,0,-.012);L=.150 if s>0 else .165;pc=an0+V3(s*.004,-.006,-L-.022);R=rot(-7,s*-3,0);G=[(*aro(an0+V3(0,0,-.006),rot(90,0,0),.0095,.0028,18,6),OR)];r=.068
        prof=[(0,-.026),(.022,-.025),(.044,-.018),(.060,-.006),(r,.008),(r+.003,.011),(r-.004,.010),(.056,-.002),(.040,-.013),(.020,-.019),(0,-.020)];m=36;V=np.array([pc+R@V3(cos(q)*a_,sin(q)*a_,z_) for a_,z_ in prof for q in np.linspace(0,2*pi,m,endpoint=False)]);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(len(prof)-1) for j in range(m)];rr=np.repeat([p[0] for p in prof],m);k_=np.repeat(np.arange(len(prof)),m);C=np.tile(hx(OR),(len(V),1));C[(k_>6)]=mix(hx(LA),hx(L1),rr[k_>6]/.06);C[(k_==2)|(k_==1)]=hx(ON);G.append((V,F,C));G.append((*aro(pc+R@V3(0,0,.010),R,r+.001,.0040,36,7),OC))
        for q in(90,210,330):
            q=radians(q);z_=pc+R@V3(cos(q)*r,sin(q)*r,.012);P=[an0+V3(0,0,-.014)+(z_-an0-V3(0,0,-.014))*t for t in np.linspace(0,1,17)]
            for i,p in enumerate(P): G.append((*bola(p,(.0036,.0036,.0050),5,7),[OR,TU if i%4==1 else OC][i%2]))
        for q in range(9): q=q/9*2*pi;z_=pc+R@V3(cos(q)*.052,sin(q)*.052,-.016);G.append((*tub([z_,z_+[0,0,-.012],z_+[0,0,-.026]],[.002,.0050,.0008],7),[TU,RO,OR][int(q*9/2/pi+.1)%3]))
        pon('Platillo.'+n,*une(G),'metal',H,col)
        if s>0:  # la pluma de la verdad, flotando casi de puntillas
            p=pc+V3(.0,.004,.004);pon('PlumaVerdad',*pluma(p+[-.026,0,.002],(.40,-.10,1),(0,-1,.1),.150,.030,'#ffffff','#bff4ea',TU,.012,15),'cuerno',H,col)
        else:    # la bola: pesa mas, siempre
            V,F=bola(pc+V3(0,0,.034),.044,20,32);u=nor(V-pc-V3(0,0,.034));w=np.abs(u[:,0]*.55+u[:,2]*.35*np.sign(u[:,1])*0+.62*np.sin(np.arctan2(u[:,2],u[:,1])*2)*.55*np.sqrt(np.clip(1-u[:,0]**2,0,1)));C=mix(hx('#e4f23c'),hx('#a8c420'),np.clip(-u[:,2]*.8,0,1));C=mix(C,hx('#ffffff'),np.clip((.075-w)*26,0,1));pon('BolaJuicio',V,F,C,'tela',H,col)
def trenza(P,r,c=(MA,M1,M3),k=26,m=9):
    n=len(P);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];rr=lambda i:r*(1+.20*np.abs(sin(L[i]*pi*k)));V,F=tub(P,[rr(i) for i in range(n)],m);h=np.repeat(np.abs(np.sin(L*pi*k)),m);C=mix(hx(c[1]),hx(c[0]),np.clip(h*1.5,0,1));C=mix(C,hx(c[2]),np.clip(h*2-1.35,0,1)*.7);return V,F,C
def peluca(col):
    # peluca de juez: trenzas de marfil con cuentas, y rulos con espiral a los lados de la cara
    H='head';c0=V3(0,.012,1.888);el=V3(.118,.128,.108);T_=[];O_=[];v=Vol((-.14,-.14,1.82),(.14,.16,2.03),.0036);v.mas(np.maximum(v.ell(c0,el*.985),-v.ell(c0,el*.86)));fr_=v.P[...,1]+.052-.55*np.clip(v.P[...,2]-1.93,-.2,.1);v.y(-fr_,.006);v.y(v.plano((0,0,1.83),(0,0,-1)),.004);V,F=v.malla();pon('GorroPeluca',V,F,M1,'tela',H,col)
    n=23;AN=np.linspace(58,302,n)
    for j,a in enumerate(AN):
        a_=radians(a);b=abs(a-180)/122;P=[]
        for f in np.linspace(4,92,15): f=radians(f);w=.30+.70*sin(f);P.append(c0+el*V3(sin(a_)*sin(f),-cos(a_)*sin(f)*1.0+.0,cos(f))+V3(0,.010*(1-sin(f)),0))
        P=np.array(P);z1=1.640-.030*(1-b)-(.012 if j%2 else 0);e=P[-1];o=nor(V3(sin(a_),-cos(a_),0))
        for t in np.linspace(.12,1,13): P=np.vstack([P,e+o*(.020*sin(t*pi*.55)+.012*t)+V3(0,0,(z1-e[2])*t)])
        P=spl(P,64);T_.append(trenza(P,.0150 if a>70 and a<290 else .0135))
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
        for z_,k_ in((1.800,OR),(1.786,LA),(1.772,OR)):
            i=int(np.argmin(np.abs(P[:,2]-z_)+(np.arange(64)<25)*9));O_.append((*tub([P[i]+[0,0,-.0075],P[i]+[0,0,.0075]],.0205,10),k_))
        O_.append((*tub([P[-1]+[0,0,.016],P[-1]+[0,0,-.004],P[-1]+[0,0,-.022]],[.0185,.0205,.0100],10),OR));O_.append((*bola(P[-1]+[0,0,-.026],.0085,6,9),TU if j%2 else RO))
    pon('Trenzas',*une(T_),'cuerno',H,col);G=[]
    for s in(1,-1):  # rulos
        for i in range(5):
            z_=1.905-.052*i;q=P_(s,.121+.010*i-.0016*i*i,-.052+.004*i,z_);R=np.stack([V3(s,0,0),V3(0,0,1),V3(0,-1,0)],1);r=.0275+.0012*i;V,F=tub([q+[0,.090,0],q+[0,.080,0],q+[0,-.030,0],q+[0,-.036,0]],[r*.8,r,r,r*.90],20);G.append((V,F,mix(hx(M1),hx(MA),np.clip((V-q)[:,2]/r*.6+.62,0,1))))
            P=[q+[0,-.037,0]+R[:,0]*cos(t)*k+R[:,1]*sin(t)*k for t,k in zip(np.linspace(0,4.4*pi,46),np.linspace(.003,r*.86,46))];G.append((*tub(P,.0040,7,up=(0,-1,0)),M3));O_.append((*bola(q+[0,-.040,0],.0062,6,9),OR))
    pon('Rulos',*une(G),'cuerno',H,col);pon('Cuentas',*une(O_),'metal',H,col)
    # diadema con el disco del juicio
    A=np.radians(np.linspace(-84,84,177));P=np.array([[sin(a)*.123,.014-cos(a)*.126,1.948+.012*cos(a)] for a in A]);V,F=tub(P,.0130,10,forma=lambda q:(.42,1.0));q_=np.repeat(np.arange(177)/4,10);C=np.tile(hx(OR),(len(V),1));r_=np.tile(np.arange(10),177);C[(q_%4<2)&np.isin(r_,(4,5,6,0,1,9))]=hx(LA);G=[(V,F,C)];c=V3(0,-.124,1.982);G.append((*tub([c+[0,.006,0],c+[0,-.006,0]],[.027,.026],26),OR))
    for i in range(9): a=radians(-80+20*i);d=V3(sin(a),0,cos(a));G.append((*tub([c+d*.026,c+d*.036,c+d*.050],[.0045,.0050,.0006],7),[OC,OR][i%2]))
    pon('Diadema',*une(G),'metal',H,col);pon('GemaFrente',*bola(c+[0,-.006,0],(.018,.010,.018),10,18),RO,'gema',H,col)
    # calamo de escriba detras de la oreja
    p=V3(.108,-.105,1.948);d=nor(V3(.25,.95,.22));G=[(*tub([p,p+d*.20],.0050,8),PA),(*tub([p-d*.026,p-d*.012,p],[.0006,.0040,.0050],8),N0),(*tub([p+d*.03,p+d*.045],.0062,8),RO)];pon('Calamo',*une(G),'cuerno',H,col)
