from lib import *
T0,T1,T2,T3,T4='#0b2f3a','#125463','#1b8088','#38b5a8','#8ff0d0'
OR,ON,OC='#f0b43a','#a8681c','#ffe9a0';CR,C2,C3='#f2dcae','#caa570','#fff3d2';RO,R2,R3='#d8432e','#8c2226','#f47a4e';CU,K2,K3='#7a4528','#46251a','#b0713e';NE='#15161f';LO,L2='#d9b27a','#a87c48';MO,M2='#6a3cb8','#3c2078'
# Todo mira hacia -Y. Medidas en metros sobre el esqueleto del juego
def grad(V,z0,z1,a,b): return mix(hx(a),hx(b),(V[:,2]-z0)/(z1-z0))
def ala_z(x,y):  # forma del ala: los lados suben, el pico baja
    return 1.788+.80*x**2+.10*np.maximum(0,y-.05)-.16*np.maximum(0,-y-.13)
def ala_r(a):    # contorno del ala segun el angulo (0 = delante): dientes de pala de escarabajo delante, cola redonda detras
    a=(a+pi)%(2*pi)-pi;b=np.abs(a);r=.232+.105*np.exp(-((b-1.50)/.55)**2)+.018*np.exp(-(b/.30)**2)-.010*np.exp(-((b-2.6)/.6)**2);d=np.clip((1.30-b)/.15,0,1);return r+d*.034*(np.abs(np.cos(b*3.62))**.55-.62)
def cabeza(col):
    H='head'
    # ---- cara: craneo, pomulos afilados y mandibula
    v=Vol((-.20,-.27,1.44),(.20,.17,1.88),.0036);v.mas(v.ell((0,-.005,1.695),(.146,.140,.138)))
    for s in(1,-1):
        v.mas(v.ell((s*.082,-.080,1.628),(.058,.062,.046),rot(0,s*-24,s*20)),.05);v.mas(v.ell((s*.055,-.118,1.722),(.055,.034,.020),rot(0,s*-14,s*-12)),.03)
    v.mas(v.ell((0,-.110,1.600),(.066,.070,.050)),.05);v.mas(v.tubo([(0,-.112,1.690),(0,-.158,1.632),(0,-.166,1.606)],[.020,.030,.022]),.035)
    for s in(1,-1): v.menos(v.ell((s*.067,-.152,1.692),(.057,.046,.042),rot(0,s*8,0)),.022)
    V,F=v.malla();N=nrm(V,F);C=grad(V,1.56,1.80,T2,T1);C=mix(C,hx(T3),np.clip(N[:,2]*.9-.25+.18*ruido(V,16),0,1)*.75);C=mix(C,hx(T0),np.clip(-N[:,2]-.25,0,1)*.9)
    for s in(1,-1):  # pecas doradas y pintura de guerra bajo el ojo
        d=np.hypot((V[:,0]-s*.092)/.050,(V[:,2]-1.622-.15*(s*V[:,0]-.09))/.0085);C=mix(C,hx(OR),np.clip((1-d)*3.2,0,1)*(V[:,1]<-.06))
        for x,z in((.118,1.604),(.103,1.596),(.126,1.590)): C=mix(C,hx(T4),np.clip((.0068-np.hypot(V[:,0]-s*x,V[:,2]-z))*300,0,1)*(V[:,1]<-.04))
    # placas en la nuca, para que por detras no sea una bola lisa
    an=np.degrees(np.arctan2(V[:,2]-1.66,V[:,1]+.02));b=np.clip((V[:,1]-.03)/.03,0,1)
    for g in(-22,8,38): k=np.exp(-((an-g-8*np.cos(V[:,0]*22))/2.6)**2)*b;V=V-N*(.0050*k)[:,None];C=mix(C,hx(T0),k*.9);C=mix(C,hx(T3),np.exp(-((an-g-7-8*np.cos(V[:,0]*22))/3.5)**2)*b*.55)
    k=np.exp(-(V[:,0]/.0045)**2)*b;V=V-N*(.004*k)[:,None];C=mix(C,hx(T0),k*.8);pon('Craneo',V,F,C,'coraza',H,col)
    # mandibula inferior crema con perilla
    v=Vol((-.12,-.25,1.43),(.12,.03,1.63),.0040);v.mas(v.ell((0,-.092,1.552),(.092,.096,.054)));v.mas(v.tubo([(0,-.150,1.536),(0,-.180,1.504),(0,-.206,1.466)],[.036,.024,.005]),.03);v.menos(v.tubo([(0,-.19,1.500),(.0,-.215,1.470)],[.002,.002]),.0)
    V,F=v.malla();N=nrm(V,F);C=mix(hx(C2),hx(CR),np.clip((V[:,2]-1.49)/.05,0,1));C=mix(C,hx(C3),np.clip(-N[:,1]*.6,0,1)*.6);C=mix(C,hx(ON),np.clip((1.512-V[:,2])/.03,0,1));pon('Quijada',V,F,C,'cuerno','head',col,gesto=('man',1.))
    # ---- boca: media sonrisa que sube por su izquierda, con un diente de oro
    from bpy.path import abspath
    qv=(next(p for p in PIEZ if p['n']=='Quijada')['V']-CFG['cab'][0])/CFG['cab'][1]+CFG['cab'][0];qv=qv[qv[:,1]<-.05]
    def sup(x,z,o=.003): i=((qv[:,0]-x)**2+(qv[:,2]-z)**2).argmin();return(x,qv[i,1]-o,z)
    B=spl([sup(x,z) for x,z in((-.060,1.556),(-.034,1.545),(.000,1.541),(.034,1.548),(.062,1.566),(.080,1.588))],26);V,F=tub(B,lambda t:.0062*(.50+.80*sin(pi*min(1,t*.8+.12))),8);pon('Boca',V,F,'#2a0f18','cuero',H,col,gesto=('man',1.),imp=2)
    G=[(*tub([B[21]+[.004,.004,-.014],B[23]+[.007,.004,-.006],B[24]+[.006,.004,.006]],[.0015,.0042,.0015],6),'#8a6238')];pon('Comisura',*une(G),'cuerno',H,col,gesto=('man',1.))
    V,F=bola(B[17]+[0,-.003,-.0045],(.0080,.0050,.0085),6,8);pon('DienteOro',V,F,OC,'metal',H,col,gesto=('man',1.))
    # ---- bigotazo: mandibulas de ciervo volante en oro viejo
    for s,n in((1,'L'),(-1,'R')):
        P=spl([(s*.003,-.196,1.592),(s*.040,-.212,1.582),(s*.088,-.200,1.566),(s*.136,-.166,1.570),(s*.170,-.140,1.602),(s*.166,-.136,1.640)],34);r=lambda t:.0150*(1-t)**.55*(1+.35*np.exp(-((t-.30)/.16)**2))+.0020
        V,F=tub(P,r,12,up=(0,-1,0),forma=lambda q:(1.18,.86));t=np.repeat(np.linspace(0,1,34),12);C=mix(hx(OR),hx(ON),np.clip((t-.55)/.4,0,1));C=mix(C,hx(OC),.7*np.clip(1-np.abs(t-.30)/.16,0,1));C[np.abs((t*9)%1-.5)<.10]*=.72;G=[(V,F,C)]
        for t_,L in((.50,.024),(.66,.018)): i=int(t_*33);q=P[i];d=nor(V3(s*-.15,-.1,1)) if t_<.6 else nor(V3(s*-1,-.1,.35));G.append((*tub([q,q+d*L*.6,q+d*L+[s*.004,0,0]],[.0085,.0052,.0010],8),ON))
        pon('Bigote.'+n,*une(G),'metal',H,col)
    V,F=bola((0,-.203,1.600),(.021,.015,.0165),8,12);pon('Nariz',V,F,NE,'coraza',H,col)
    # ---- espiga en la boca
    P=spl([B[6]+[0,.012,0],B[6]+[-.012,-.045,-.004],B[6]+[-.050,-.115,.004],B[6]+[-.100,-.165,.034]],18);G=[(*tub(P,.0036,6),LO)]
    for i in range(7):
        for a in(0,2.1,4.2): q=P[17]+(P[17]-P[15])*(i*.33-.3);d=nor((P[17]-P[15])*18+[cos(a+i)*.55,sin(a+i)*.55,.1]);G.append((*tub([q,q+d*.011,q+d*.025],[.0030,.0060,.0010],6),[OR,LO][i%2]))
    pon('Espiga',*une(G),'tela',H,col,gesto=('man',1.))
def ojos(col):
    H='head'
    for s,n in((1,'L'),(-1,'R')):
        c=V3(s*.066,-.110,1.692);r=.0590;mira=nor(V3(.17,-1,-.06));x=nor(np.cross((0,0,1),-mira));z=np.cross(-mira,x);M=np.stack([x,z,mira],1)
        # ojo por anillos exactos: pupila, iris de ambar con radios, contorno y blanco calido
        an=[0,4,8,12,15.5,16.3,19,22,25,28,29,31.5,32.5,36,42,50,60,72,86,100,120,150,180];m=48;V=[];C=[]
        for a in an:
            for q in np.linspace(0,2*pi,m,endpoint=False):
                V.append([sin(radians(a))*cos(q),sin(radians(a))*sin(q),cos(radians(a))]);h=sin(q)
                if a<=15.5: k=hx('#120c16')
                elif a<=29:
                    k=mix(hx('#ff8a14'),hx('#ffe36a'),np.array([.5-.55*h+.25*(a<21)]))[0];k=k*(.80 if int(q/(2*pi)*24)%3==0 and 17<a<28 else 1.)
                elif a<=31.5: k=hx('#4a1c08')
                else: k=mix(hx('#fff6e0'),hx('#dcae7c'),np.array([max(0,h*.8+.1)*min(1,(a-30)/22)]))[0]
                C.append(k)
        F=[(i_*m+j_,i_*m+(j_+1)%m,(i_+1)*m+(j_+1)%m,(i_+1)*m+j_) for i_ in range(len(an)-1) for j_ in range(m)];pon('Ojo.'+n,(np.array(V)@M.T)*[r*1.06,r,r*.98]+c,[f[::-1] for f in F],np.array(C),'ojo',H,col);G=[]
        for q,w in((-.27*x+.27*z,.0110),(.25*x-.22*z,.0052)): e=nor(mira+q);G.append((*bola(c+e*r*.995,(w,w,w*.35),8,14,np.stack([nor(np.cross((0,0,1),e)),np.cross(e,nor(np.cross((0,0,1),e))),e],1)),'#ffffff'))
        pon('Brillo.'+n,*une(G),'luz',H,col)
        # parpados de coraza: el de arriba a media asta, el de abajo empuja con la sonrisa
        def tapa(z0,inc,arr,rr,gros):
            v=Vol(c-.075,c+.075,.0032);v.mas(v.ell(c,(rr*1.06,rr,rr)));v.menos(v.ell(c,((r+.0008)*1.06,r+.0008,r+.0008)));q=nor(V3(s*sin(radians(inc)),0,-cos(radians(inc)) if arr else cos(radians(inc))));v.y(v.plano(c+[0,0,z0],q),.006);v.y(v.plano(c+[0,.018,0],(0,1,0)),.004);return v.malla()
        alto=.0190 if s>0 else .0100   # su ceja izquierda, mas levantada
        V,F=tapa(alto,-13 if s>0 else -7,1,r+.0085,0);N=nrm(V,F);C=mix(hx(T2),hx(T3),np.clip((V[:,2]-c[2]-.01)/.05,0,1));C=mix(C,hx(T0),np.clip((.0085-(V[:,2]-c[2]-alto)-(.23 if s>0 else .12)*(V[:,0]-c[0])*s*1.)*260,0,1));pon('ParpadoA.'+n,V,F,C,'coraza',H,col,gesto=('par',1.),imp=1.6)
        V,F=tapa(-.0320,10,0,r+.0070,0);C=grad(V,c[2]-.05,c[2]-.02,T1,T3);pon('ParpadoB.'+n,V,F,C,'coraza',H,col)
        # cejas: dos placas gruesas; la izquierda arqueada
        k=.014 if s>0 else 0;P=spl([(s*.016,-.180,1.724+k*.2),(s*.052,-.190,1.732+k*.9),(s*.096,-.168,1.738+k*1.0),(s*.136,-.118,1.722+k*.3)],20);V,F=tub(P,lambda t:.0150*(1.0-.72*t)*(.55+.45*min(1,t*6))+.001,10,up=(0,-1,0),forma=lambda q:(1.0,.72));pon('Ceja.'+n,V,F,NE,'coraza',H,col)
def sombrero(col):
    H='head';R=rot(0,7,0);piv=V3(0,0,1.74);gir=lambda V:(np.asarray(V)-piv)@R.T+piv   # ala ladeada
    v=Vol((-.40,-.36,1.66),(.40,.31,1.98),.0044);x,y,z=v.P[...,0],v.P[...,1],v.P[...,2];a=np.arctan2(x,-(y+.01));rr=np.hypot(x,(y+.01));r=ala_r(a);w=np.clip(rr/r,0,1.5);g=.0165*np.sqrt(np.clip(1-w**5,0,1))+.004
    d=np.maximum(np.abs(z-ala_z(x,y)-.010*np.cos(w*3))-g,(rr-r)*.75);v.mas(d.astype(np.float32));v.mas(v.ell((0,.010,1.812),(.150,.152,.104)),.045);v.mas(v.tubo([(0,-.125,1.87),(0,-.02,1.920),(0,.12,1.885)],[.030,.026,.020]),.05)
    for s in(1,-1): v.menos(v.tubo([(s*.052,-.13,1.878),(s*.066,.0,1.915),(s*.052,.13,1.874)],[.010,.012,.008]),.02)
    V,F=v.malla();N=nrm(V,F);a=np.arctan2(V[:,0],-(V[:,1]+.01));w=np.hypot(V[:,0],V[:,1]+.01)/ala_r(a);C=mix(hx(T1),hx(T2),np.clip((V[:,2]-1.77)/.14,0,1));C=mix(C,hx(T3),np.clip(N[:,2]*1.1-.45+.22*ruido(V,9,2),0,1)*.9);C=mix(C,hx(T4),np.clip(N[:,2]*1.5-1.05+.35*ruido(V,13,5),0,1)*.6);bajo=(N[:,2]<-.1)&(w>.45);C[bajo]=mix(hx(M2),hx(T0),np.clip(w[bajo]-.4,0,1));ray=(np.abs(((a*7/pi)%1)-.5)<.045)&(w>.62)&(w<.93)&(N[:,2]>.2);C=mix(C,hx(T0),np.clip((.050-np.abs(((a*7/pi)%1)-.5)*np.clip(w*1.2,.6,1.2))*32,0,1)*(w>.60)*np.clip((.95-w)*14,0,1)*(N[:,2]>.2));pon('Sombrero',gir(V),F,C,'coraza',H,col)
    A=np.linspace(-pi,pi,121)[:-1];E=np.array([[sin(q)*ala_r(q)*1.0,-cos(q)*ala_r(q)-.01,0] for q in A]);E[:,2]=ala_z(E[:,0],E[:,1])-.010;E=np.vstack([E,E[:1]]);V,F=tub(E,.0078,8,cap=False);C=np.tile(hx(OR),(len(V),1));C=mix(C,hx(OC),np.clip(np.sin(np.repeat(np.arange(121),8)*.9)*.5,0,1));pon('RibeteAla',gir(V),F,C,'metal',H,col)
    # cinta roja con hebilla de sol y dos plumas
    A=np.linspace(0,2*pi,61);P=np.array([[sin(q)*.158,.010-cos(q)*.160,1.838+.004*sin(q*3)] for q in A]);V,F=tub(P,.018,10,cap=False,forma=lambda q:(.42,1.25));C=np.tile(hx(RO),(len(V),1));q=np.repeat(np.arange(61),10);C[(q%6)<1]=hx(R2);C[np.tile(np.isin(np.arange(10),(2,3,7,8)),61)]=hx(R3);pon('Cinta',gir(V),F,C,'tela',H,col)
    c=V3(.112,-.114,1.840);d=nor(V3(.70,-.72,.0));Rz=np.stack([nor(np.cross((0,0,1),d)),np.cross(d,nor(np.cross((0,0,1),d))),d],1);G=[]
    G.append((*tub([c-d*.004,c+d*.010],[.026,.024],20),OR));G.append((*bola(c+d*.012,(.0125,.0125,.007),8,12,Rz),RO))
    for i in range(10): q=2*pi*i/10;e=Rz@V3(cos(q),sin(q),0);G.append((*tub([c+e*.022+d*.004,c+e*.040+d*.002],[.0075,.0008],6),[OR,ON][i%2]))
    pon('HebillaSol',gir(une(G)[0]),*une(G)[1:],'metal',H,col)
    # ---- cuerno en horquilla, con anillos y una grieta soldada con oro
    P=spl([(0,-.100,1.865),(0,-.172,1.915),(0,-.222,1.985),(0,-.226,2.065),(0,-.176,2.130),(0,-.120,2.160)],40);v=Vol((-.14,-.37,1.80),(.14,.02,2.24),.0048);r=np.array([.060*(1-t)**.72+.0035 for t in np.linspace(0,1,40)]);v.mas(v.tubo(P,r))
    v.mas(v.tubo(spl([P[23],P[23]+[0,-.045,.022],P[23]+[0,-.074,.070]],10),np.linspace(.024,.003,10)),.022)
    for s in(1,-1): v.mas(v.tubo(spl([P[9],P[9]+[s*.050,-.012,.020],P[9]+[s*.078,-.010,.062]],10),np.linspace(.026,.003,10)),.020)
    V,F=v.malla();N=nrm(V,F);i=((V[:,None]-P[None])**2).sum(-1).argmin(1);t=(i+((V-P[i])*nor(np.gradient(P,axis=0))[i]).sum(1)/np.linalg.norm(P[20]-P[19]))/39;an=np.abs((t*8)%1-.5);V=V-N*(.0032*np.exp(-(an/.10)**2)*(t<.86))[:,None];C=mix(hx(T2),hx(NE),np.clip((V[:,2]-2.05)/.10,0,1));C=mix(C,hx(T4),np.clip(-N[:,1]*.7+N[:,2]*.5-.2,0,1)*.55*(t<.9));C=mix(C,hx(T0),np.clip((.15-an)*14,0,1)*np.clip((.88-t)*20,0,1)*.8);pon('Cuerno',V,F,C,'coraza',H,col)
    G=[]
    for t_,g in((.05,1.20),(.13,1.18)): i=int(t_*39);T=nor(P[i+1]-P[i]);x=V3(1,0,0);y=np.cross(T,x);G.append((*tub([P[i]+(x*cos(q)+y*sin(q))*r[i]*g for q in np.linspace(0,2*pi,33)],.0072,8,cap=False),OR))
    gr=[P[16]+nor(V3(.55,-1,.2))*r[16]*1.0,P[19]+nor(V3(.95,-.75,.1))*r[19]*1.0,P[21]+nor(V3(.45,-1,.1))*r[21]*1.02,P[25]+nor(V3(.85,-.8,.1))*r[25]*1.02];G.append((*tub(np.array(gr),[.001,.0052,.0045,.001],6),OC));pon('OroCuerno',*une(G),'metal',H,col)
    # ---- antenas en abanico, como plumas del sombrero
    for s,n in((1,'L'),(-1,'R')):
        L=spl([(s*.120,.060,1.840),(s*.155,.110,1.905),(s*.190,.165,1.965),(s*.240,.215,1.990)],22);G=[(*tub(L,lambda t:.0088*(1-.35*t)*(1+.22*abs(sin(t*28))),8),CU)];q=L[-1];d0=nor(L[-1]-L[-3])
        for j in range(4):
            w=nor(d0+V3(s*(.55-.42*j),.05,.10*j));p=np.array([q,q+w*.030,q+w*.065,q+w*.088]);V,F=tub(p,[.0045,.0115,.0135,.0040],8,up=(0,-1,0),forma=lambda a:(1.15,.38));G.append((V,F,mix(hx(RO),hx(OC),np.repeat(np.linspace(0,1,4),8)**1.0)))
        G.append((*bola(q,.0105,6,8),OR));pon('Antena.'+n,*une(G),'cuerno',H,col)
