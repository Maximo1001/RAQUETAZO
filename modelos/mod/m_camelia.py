from kit import *
import lib
# Camelia, la Vidente de las Dunas, desde cero: camella de cuello largo y mirada que ya sabe como acaba esto. Turbante con el tercer ojo, caftan de ciruela con soles y lunas,
# falda de adivina, abanico de cartas y, sobre la joroba, su puesto entero: manta bordada, alfombras, farol, reloj de arena y la bola de cristal encendida.
KC=1.34;SUBE=.150
BASE=dict(g='f',piel='#dba86a',piel2='#a8733f',mus=.30,peso=.55,pier=.10,hom=-.05,cint=.10,H=.300,mano=.55,carisma=dict(cab=KC,baja=.0,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.15,pierna=1.,pie=1.2))
TOPE=90000
TRIS=dict(cenidoCuello=1500,Cabeza=6200,Mandibula=1300,Turbante=1100,Torso=2200,Tunica=1100,Brazo=900,Mano=1300,Pie=1500,PiernaB=700,Joroba=1500,Pelvis=600)
PA,PB='#b57c42','#e4b478';CR,C2='#fbe8c8','#d8ba8c';PE,P2='#7a4a26','#a0683a'
CI,CI2,CI3='#5c2f92','#3a1c66','#8a58c4';AZ,AZ2='#ffb43a','#c87818';TU,TU2,TU3='#22b8ac','#0e726e','#8af0e0';RO,RO2='#d8385c','#8c1c3c';OR,ON,OC='#f6c042','#a8701c','#ffe9a0';BL,NE='#fff8ea','#241630';LA=((1,'L'),(-1,'R'))
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
GESTOS=lambda:dict(man=E(0,-.045,.096),par=E(0,-.06,.18))
OJ=lambda:[(E(s*.0600,-.0500,.1830),(s*.66,-.75,.10),s) for s in(1,-1)]
def sol_(k,n=10): return [(sin(pi*i/n)*(k if i%2==0 else k*.62),cos(pi*i/n)*(k if i%2==0 else k*.62)) for i in range(2*n)]
# ------------------------------------------------ cabeza
def cara(col):
    CFG['O']=CFG['O']+[0,-.030,SUBE];cabk(KC);O=CFG['O'];v=Vol(E(-.125,-.265,.010),E(.125,.125,.285),.0030)
    v.mas(v.ell(E(0,.022,.186),(.076,.088,.074)));v.mas(v.tubo(spl([E(0,-.030,.160),E(0,-.098,.142),E(0,-.150,.127),E(0,-.178,.116)],10),np.interp(np.linspace(0,1,10),[0,.4,.75,1],[.062,.052,.046,.040])),.034)
    for s in(1,-1):
        v.mas(v.ell(E(s*.0195,-.190,.101),(.0240,.0250,.0320)),.012);v.mas(v.ell(E(s*.050,-.028,.128),(.030,.050,.036)),.030)      # labio partido y carrillos
        v.mas(v.tubo([E(s*.022,-.066,.214),E(s*.052,-.062,.222),E(s*.078,-.024,.212)],[.011,.0150,.011]),.022)               # arco de las cejas
        v.menos(v.tubo([E(s*.012,-.216,.128),E(s*.024,-.203,.137),E(s*.031,-.186,.139)],[.0030,.0045,.0025]),.004)            # ollares
    v.menos(v.tubo([E(0,-.222,.120),E(0,-.216,.076)],[.0035,.0045]),.006)
    V,F=v.malla();N=nrm(V,F);q=V-O;x,y,z=q.T;C=tono(N,PA,PB);C=mix(C,tono(N,C2,CR),ss(-.085,-.170,y)*.92);C=mix(C,hx(PE),ss(.225,.250,z)*.6);C=mix(C,hx('#e88a7a'),np.exp(-(((np.abs(x)-.052)/.020)**2+((z-.128)/.018)**2))*(y<.0)*.45);pon('Cabeza',V,F,C,'piel','head')
    ojos_dib(v,OJ(),.0400,.235,lambda V,N:tono(N,PA,PB),caja=(1.18,1.0),ojo=('#4a1c8a','#9a4cf0','#ffd0ff'),ab=.80,baja=.74,inc=.020,R=.080,pest=1.7,parpado='#6a34b8',ceja=PE,cg=.020,cy=.548,cl=.170,cx=.082,ct=.018,ca=.026,tinta='#241018',linea='#7a4420',pliegue='#8a5228',eh=.092)
    # mandibula, dientes, sonrisa y perilla
    j=Vol(E(-.075,-.235,-.010),E(.075,.040,.125),.0028);j.mas(j.tubo(spl([E(0,-.010,.108),E(0,-.078,.088),E(0,-.136,.072),E(0,-.166,.066)],9),np.interp(np.linspace(0,1,9),[0,.5,1],[.040,.031,.024])));j.mas(j.ell(E(0,-.170,.063),(.025,.020,.018)),.012);j.menos(j.tubo([E(0,-.070,.112),E(0,-.195,.090)],[.022,.013]),.004);V,F=j.malla();N=nrm(V,F);q=V-O;C=tono(N,PA,PB);C=mix(C,tono(N,C2,CR),ss(-.050,-.125,q[:,1]));pon('Mandibula',V,F,C,'piel','head',gesto=('man',1.))
    G=[(*bola(E(0,-.122,.082),(.0200,.060,.0050),7,14,rot(-7,0,0)),'#8a2c3c')]
    for i in range(6): t=(i-2.5)/2.5;c=E(t*.0145,-.178+.012*t*t,.0850);G.append((*bola(c,(.0036,.0030,.0062),6,8),'#fff4d8'))
    pon('Dientes',*une(G),'coraza','head',gesto=('man',1.),imp=JUSTO)
    for s,n in LA: pon('Sonrisa.'+n,*tub(spl([E(s*.030,-.176,.078),E(s*.043,-.142,.086),E(s*.052,-.104,.099),E(s*.057,-.074,.120)],10),lambda t:.0030*(1-.4*t),6),'#7a4422','piel','head',imp=JUSTO)
    G=[hoja for k in range(7) for hoja in hoja_(E((k-3)*.007,-.166+.004*abs(k-3),.049),V3((k-3)*.10,.10,-1),(0,-1,0),.050-.006*abs(k-3),.0085,[PE,P2][k%2],curva=-.10,m=5)];pon('Perilla',*une(G),'pelo','head',gesto=('man',1.),imp=JUSTO)
    # orejas, pelo rizado y pendientes de media luna
    for s,n in LA:
        P=spl([E(s*.060,.036,.226),E(s*.098,.046,.232),E(s*.134,.060,.218)],10);V,F=tub(P,lambda t:.0210*sin(pi*min(1,.30+t*.70))**.8+.001,11,up=(0,-1,.2),forma=lambda q:(1,.42));pon('Oreja.'+n,V,F,tono(nrm(V,F),PA,PB),'piel','head',imp=JUSTO);pon('OrejaD.'+n,*tub(P[1:-1]+[0,-.0060,.001],lambda t:.0125*sin(pi*(.2+.75*t))+.0006,7,up=(0,-1,.2),forma=lambda q:(1,.35)),'#e88a7a','piel','head',imp=JUSTO)
        p=E(s*.112,.044,.206);G=[(*aro(p,rot(90,0,0),.0085,.0022,14,5),OR)]+lamina(luna_(.0215),p-[0,.002,.030],FRONTAL,.0028,OR);G+=[(*bola(p-[0,.002,.030],(.0070,)*3,6,9),TU)]+[(*tub([p+[x_,-.002,-.050],p+[x_*1.3,-.002,-.072]],[.0018,.0030],5),OC) for x_ in(-.010,0,.010)];pon('Pendiente.'+n,*une(G),'metal','head',imp=JUSTO)
    G=[]
    for i,(x,y,z,k,c) in enumerate(((-.034,-.066,.232,1.0,PE),(-.012,-.078,.236,1.15,P2),(.012,-.078,.236,1.15,PE),(.034,-.066,.232,1.0,P2),(0,-.072,.226,.9,PE))): G.append(rollo([E(x,y+.020,z+.016),E(x*1.1,y-.012,z+.010),E(x*1.25,y-.018,z-.010),E(x*1.35,y-.006,z-.016),E(x*1.25,y+.0,z-.006)],.0118*k,c,8,12,.8))
    pon('Rizos',*une(G),'pelo','head',imp=JUSTO)
def turbante(col):
    c=E(0,.030,.252);v=Vol(c-.15,c+.15,.0036);v.mas(v.ell(c+[0,.004,.020],(.082,.092,.062)));V,F=v.malla();pon('Turbante',V,F,tono(nrm(V,F),CI2,CI),'tela','head');G=[];ex=lambda V:V-c
    # vueltas de tela cruzadas por delante
    def banda(inc,la,z0,rx,ry,g,co,u0=0.):
        f=lambda u,w:(lambda a:c+V3(sin(a)*(rx+g*.55*sin(pi*w)),-cos(a)*(ry+g*.55*sin(pi*w)),z0+inc*sin(a+la)+g*1.0*(w-.5)*1.7))(2*pi*u);W,iw=tr([0,.12,.88,1.],[1,3,1]);V,F,p,q=m3(f,np.linspace(0,1,37),W,ex);G.append((V,F,np.array([hx(OC if k!=1 else co) for k in range(3)])[np.array(iw)[q]]*(1 if 1 else 1)))
    for inc,la,z0,rx,ry,g,co in((.018,0,-.008,.090,.100,.034,CI3),(-.018,0,.004,.094,.104,.033,CI),(.026,.0,.022,.092,.102,.032,TU),(-.026,.0,.036,.088,.098,.031,CI3),(.012,1.5,.052,.076,.085,.029,CI),(-.010,1.5,.070,.056,.063,.027,AZ)): banda(inc,la,z0,rx,ry,g,co)
    G+=[(*bola(c+[0,.004,.092],(.030,.032,.016),8,16),CI),(*bola(c+[0,.004,.108],(.0095,)*3,7,10),OR)];pon('Vueltas',*une(G),'tela','head',imp=JUSTO)
    # tercer ojo: joya que mira
    p=c+[0,-.116,.020];K=[(*tub([p+V3(sin(a)*.034,-.004-.006*cos(a)**2,cos(a)*.0215*(1-.25*abs(sin(a)))) for a in np.linspace(0,2*pi,29)],.0046,7,cap=False),OR)]+[(*tub([p+V3(sin(a)*.034,-.002,cos(a)*.022),p+V3(sin(a)*.052,.004,cos(a)*.040+.004)],[.0042,.0010],6),OC) for a in np.linspace(-1.25,1.25,9)]+[(*bola(p+[0,.004,0],(.033,.0090,.0195),8,20),BL),(*bola(p+[0,-.0045,0],(.0150,.0050,.0150),7,16),TU),(*bola(p+[0,-.0085,0],(.0065,.0030,.0110),6,12),NE),(*bola(p+[-.005,-.0112,.005],(.0028,.0016,.0028),5,7),'#ffffff'),(*tub([p+[0,-.004,-.022],p+[0,-.006,-.030]],.0016,5),OR),(*bola(p+[0,-.006,-.036],(.0060,.0045,.0085),6,9),RO)];pon('TercerOjo',*une(K),'coraza','head',imp=JUSTO)
    # tres plumas con ojo
    G=[];b=p+[0,.030,.036]
    for i,(x,l,g) in enumerate(((-.030,.120,-.42),(.030,.120,.42),(0,.160,0))):
        d=nor(V3(g,.22,1));q=b+[x*.4,0,0];G+=hoja_(q,d,(0,-1,.2),l,.0270,[TU2,TU2,TU][i],None,.16,True,9);e_=q+d*l*.66-V3(0,-1,.2)*.16*l*.44+V3(0,-.0085,0);R=np.stack([nor(np.cross((0,-1,0),d)),d,V3(0,-1,0)],1);G+=[(*bola(e_,(.0165,.0195,.0022),6,14,R),OR),(*bola(e_-[0,.0020,0],(.0110,.0135,.0022),6,12,R),RO),(*bola(e_-[0,.0040,0],(.0060,.0078,.0020),6,10,R),NE)]
    pon('Plumas',*une(G),'tela','head',imp=JUSTO)
    # velo corto con caida, bordado
    f=lambda u,w:c+V3(sin((u-.5)*2.7)*(.088+.050*w),.030+cos((u-.5)*2.7)*(.072+.060*w)+.012*sin(u*2*pi*4)*w,.030-.235*w);H=cads('velo','head',f,[.15,.5,.85],3,c=80,r=.026,g=7,k=9);W,iw=tr([0,.80,.86,.93,1.],[6,1,1,1]);af=lambda V:(V-c)*[1,1,0];V,F,p_,q_=m3(f,np.linspace(0,1,33),W,af);G=[(V,F,np.array([hx(x) for x in(CI3,OR,CI3,AZ)])[np.array(iw)[q_]])];V,F,_,_=m3(f,np.linspace(0,1,21),np.linspace(0,1,5),af,-.005);G.append((V,F,hx(CI2)))
    for i in range(9): q=np.array(f((i+.5)/9,1.));G.append((*bola(q-[0,0,.008],(.0062,.0040,.0080),5,8),OC))
    for u,w,k in((.2,.45,.013),(.5,.30,.015),(.8,.48,.013),(.35,.66,.011),(.65,.64,.012)): G.append(calca_(lambda a,b_,o:np.array(f(u+a*3.2,w-b_*4.2))+nor((np.array(f(u,w))-c)*[1,1,0])*o,estrella_(k,4,.36),AZ,.004))
    pon('Velo',*une(G),'tela',H,imp=JUSTO)
# ------------------------------------------------ cuerpo
SEC=((1.0,.112,.078,.004,.060),(.80,.128,.098,-.004,.090),(.45,.128,.104,-.004,.095),(.12,.138,.112,0,.095))
ab_=lambda t:np.interp(t,[0,.5,.9,1.15],[.046,.044,.058,.064])
def torso(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;v=Vol((-.28,y-.22,zc-.14),(.28,y+.20,z1+.13),.0048)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.06)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.04,y,z1+.008),a+[-s*.010,0,.004]],[.052,.050]),.05)
    v.mas(v.ell((0,y+.004,z1+.020),(.082,.068,.050)),.05);SUP=frente_v(v,y,zc,L);RAD=vuelta_v(v,y);V,F=v.malla();N=nrm(V,F);t=(V[:,2]-zc)/L;ax=np.abs(V[:,0]);cen=(V[:,1]<y-.01)&(ax<ab_(t)+.012);H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05);C=tono(N,CI2,CI);C[cen]=tono(N,C2,BL)[cen];V=V+N*(.010*~cen)[:,None];lados(V,F,cen,'Tunica','Torso',C,'tela','tela',H,BL,CI)
    cuello(.086,.060,PA,PB,nuez=0,musc=.55,trap=.066);G=[];ex=lambda V:np.tile([0,-1.,0],(len(V),1))
    # tunica interior: listas y botonadura
    for s in(1,-1):
        for x0,w_,c in((.012,.0045,TU),(.026,.0045,AZ)): V,F,_,_=m3(lambda u,w:SUP(s*(x0+w_*(w-.5)*2),.04+1.05*u,.0040),np.linspace(0,1,16),[0,.5,1.],ex);G.append((V,F,hx(c)))
        f=lambda u,w:SUP(s*(ab_(.02+1.12*u)+.004+.036*w),.02+1.12*u,.0150+.005*sin(pi*w));W,iw=tr([0,.18,.82,1],[1,2,1]);V,F,p,q=m3(f,np.linspace(0,1,24),W,ex);G.append((V,F,np.array([hx(c) for c in(OR,TU,OR)])[np.array(iw)[q]]))
        for i in range(7): t=.10+.155*i;c0=lambda a,b,o,t=t:SUP(s*(ab_(t)+.022)+a,t+b/L,o);G.append(calca_(c0,estrella_(.0115,4,.40),OC,.0225))
    for i in range(7): G.append((*bola(SUP(0,.10+.135*i,.006),(.0068,.0050,.0068),6,9),OR))
    pon('Bordes',*une(G),'tela',H,imp=JUSTO);G=[]
    # collares: cuentas, y amuleto con ojo
    for k,(t0,cae,n,r_,cs) in enumerate(((1.12,.16,17,.0088,(TU,OC)),(1.10,.34,21,.0102,(RO,OR,AZ)))):
        for i in range(n): a=(i/(n-1)-.5)*2;G.append((*bola(SUP(a*.082,t0-cae*(1-abs(a)**2.2),.022+.006*k),(r_,)*3,6,9),cs[i%len(cs)]))
    p=SUP(0,.66,.040);G+=[(*bola(p,(.030,.0085,.030),9,20),OR),(*bola(p-[0,.006,0],(.0250,.0060,.0250),8,18),'#2a62d8'),(*bola(p-[0,.0105,0],(.0165,.0040,.0165),7,16),BL),(*bola(p-[0,.0140,0],(.0095,.0030,.0095),7,12),'#5ac8ff'),(*bola(p-[0,.0165,0],(.0046,.0022,.0046),6,9),NE)]+[(*tub([p+[x_,-.002,-.028],p+[x_*1.25,-.002,-.052]],[.0020,.0034],5),OC) for x_ in(-.014,0,.014)];pon('Collares',*une(G),'coraza',{'spine01':.6,'spine02':.4},imp=JUSTO)
    # soles y lunas bordados en el caftan
    G=[]
    for q,h,P,c in((radians(62),.52,sol_(.024),AZ),(-radians(62),.52,luna_(.022),OC),(radians(58),.20,luna_(.019),OC),(-radians(58),.22,sol_(.021),AZ),(radians(80),.34,estrella_(.012,4,.36),TU3),(-radians(80),.36,estrella_(.012,4,.36),TU3)): G.append(calca_(lambda a,b,o:RAD(q+a/.13,zc+L*h+b,.010+o),P,c,.006))
    pon('Bordado',*une(G),'tela',H,imp=JUSTO)
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);miembro('Brazo.'+n,[b+(a-b)*.25,b,b+(w-b)*.4,b+(w-b)*.78,w],[.036,.036,.0375,.031,.028],lambda V,N,t:tono(N,PA,PB),'piel',U,.05);B0=base(nor(b-a))
        def mas(f,G,a_,e):
            for i in range(4): u0=.05+.25*i;G.append(calca_(lambda x,y_,o:(lambda p:p+nor((p-a_)-e*((p-a_)@e))*o)(np.array(f(u0+x/.46,.50-y_*3.6))),(sol_(.0195,8) if i%2 else luna_(.0185)),[AZ,OC][i%2],.006))
        manga_(n,s,[.050,.064,.078,.108,.142],[0,.72,.77,.90,.95,1.],[CI,OR,TU,OR,CI3],extra=mas,dentro=RO2,cae=.020,nu=37,np_=6,fin=.20);d=nor(w-b)
        G=[(*aro(w-d*(.052-.013*i),base(d),.0345,.0062,20,7),[OR,TU,OC,RO][i]) for i in range(4)]
        for i in range(8): q=2*pi*i/8;G.append((*bola(w-d*.058+(base(d)[:,0]*cos(q)+base(d)[:,1]*sin(q))*.040,(.0052,)*3,5,7),OC))
        pon('Brazaletes.'+n,*une(G),'metal',{'lowerarm02.'+n:.7,'wrist.'+n:.3},imp=JUSTO);DE=mano(n,.0128,lambda V,N:tono(N,PA,PB),'piel',(.0270,.0210),h=.0029);G=[]
        for k,D in enumerate(DE): e_=nor(D[3]-D[2]);up=nor(np.cross(np.cross(e_,(0,0,1)),e_)+1e-6);pon(f'Una{k+1}.{n}',*bola(D[3]+e_*.004+up*.0072,(.0062,.0034,.0088),5,8,base(e_,tuple(up))),PE,'coraza',f'finger{k+1}-3.{n}',imp=JUSTO)
        for k,c in((2,RO),(3,TU)): D=DE[k-1];m_=D[0]*.55+D[1]*.45;pon(f'Anillo{k}.{n}',*une([(*aro(m_,base(nor(D[1]-D[0])),.0142,.0034,14,6),OR)]),'metal',f'finger{k}-1.{n}',imp=JUSTO)
# ------------------------------------------------ falda de adivina
def falda_(col):
    y,zc,L=medidas();rx,ry=.142,.118;ce=V3(0,y,0);ex=lambda V:(V-ce)*[1,1,0];t0=hue('foot.L',0)[2];LG=zc-.012-t0-.030
    pantalon(pal(CI2,CI2,CI2,CI2,CI2),[.076,.074,.068],.42,lambda V,N,C:tono(N,CI2,CI),'tela',0.,46,.030,n='Pelvis')
    def g(u,v,o=0.): q=2*pi*u;r=.055*min(1,v*3)**.7+.105*v;w=(.004+.014*v)*sin(q*12-1.35);return V3(sin(q)*(rx+o+r*1.05+w),y-cos(q)*(ry+o+r+w),zc-.012-LG*v)
    H=falda_piernas('fc',g,12,4,k=18,r=.030,gv=7,lado=(2,3,4))
    # doce paneles con filo de oro y cenefas
    Ue=[0]
    for i in range(12): Ue+=[(i+.93)/12,(i+1)/12]
    pan=[CI,RO2,CI,TU2];cu=lambda i,j:OR if i%2 else ([pan[(i//2)%4],OR,[AZ,TU,RO,TU][(i//2)%4],OR,[pan[(i//2+1)%4]][0]][j])
    V,F,C=tabla2(g,Ue,cu,[0,.72,.74,.86,.88,1.],None,ex,2,[7,1,2,1,2]);G=[(V,F,C)];V,F,_,_=m3(g,np.linspace(0,1,49),np.linspace(0,1,6),ex,-.007);G.append((V,F,hx(CI2)))
    for i in range(12):
        u0=(i+.46)/12;fu=lambda a,b,o,u0=u0:(lambda p:p+nor(ex(np.array([p]))[0])*o)(np.array(g(u0+a/1.45,VV_-b/LG)))
        VV_=.80;G.append(calca_(fu,estrella_(.024,4,.42) if i%2 else sol_(.022,8),[CI2,OC][i%2],.007));VV_=.46;G.append(calca_(fu,[luna_(.026),estrella_(.018,5,.42),sol_(.028,9)][i%3],[OC,AZ,TU3][i%3],.007))
    pon('Falda',*une(G),'tela',H,imp=JUSTO);G=[]
    for i in range(36): p=np.array(g((i+.5)/36,1.));G.append((*bola(p-[0,0,.010],(.0085,.0060,.0100),5,8),[OC,TU][i%2]))
    pon('Borlas',*une(G),'coraza',H,imp=JUSTO)
    # pañuelo de cadera con monedas
    HC={'root':.5,'spine05':.5};G=[];ff=lambda u,v:(lambda q:V3(sin(q)*(rx+.026+.048*v**.7),y-cos(q)*(ry+.028+.046*v**.7),zc+.052-v*(.085+.055*abs(sin(q*2)))))(2*pi*u);W,iw=tr([0,.16,.80,1.],[1,3,1]);V,F,p_,q_=m3(ff,np.linspace(0,1,57),W,ex);G.append((V,F,np.array([hx(c) for c in(OR,TU,AZ)])[np.array(iw)[q_]]))
    for i in range(28): p=np.array(ff((i+.5)/28,1.));o=nor((p-ce)*[1,1,0]);G.append((*bola(p+o*.004-[0,0,.012],(.0120,.0120,.0030),6,12,base(o)),[OC,OR][i%2]))
    pon('Panuelo',*une(G),'metal',HC,imp=JUSTO)
    G=[(*tub([V3(sin(a)*(rx+.024),y-cos(a)*(ry+.026),zc+.058+.006*sin(a*18+j*pi)) for a in np.linspace(0,2*pi,73)],.0105,7,cap=False),[RO,AZ][j]) for j in(0,1)]
    # abanico de cartas en la faja
    c=V3(-.082,y-ry-.044,zc+.070);R=np.stack([V3(.92,-.38,0),V3(0,0,1),nor(V3(-.38,-.92,0))],1)
    for i in range(5):
        R2=R@rot(0,0,34-17*i);Pc=[(-.0215,0),(.0215,0),(.0215,.072),(-.0215,.072)];o=c+R[:,2]*.0032*i;G+=lamina(Pc,o,R2,.0012,BL,CI if i%2 else RO2,.0018);p=o+R2@V3(0,.040,.0022);Pn=[sol_(.0135,8),luna_(.0125),estrella_(.0135,5,.42),[(sin(a)*.013,cos(a)*.0075) for a in np.linspace(0,2*pi,13)[:-1]],estrella_(.0135,4,.34)][i];G+=lamina(Pn,p,R2,.0008,[AZ2,CI,RO,TU2,RO2][i])
    # nudo y puntas
    kn=V3(.128,y-ry*.55-.036,zc+.052);o=nor((kn-ce)*[1,1,0]);x_,yv,_=ejesN(o);G.append((*bola(kn,(.024,.024,.027),8,12),RO));G+=lazo(kn+o*.006,np.stack([x_,yv,o],1),.056,.036,'#f0688a',RO,RO2,.68);pon('Faja',*une(G),'tela',HC,imp=JUSTO)
    for j,(sx,l) in enumerate(((-.04,.42),(.030,.33))):
        f=lambda u,v:kn+o*(.014+.10*v**.8+.006*j)+x_*(sx*v+(u-.5)*(.034+.036*v))-V3(0,0,.012+l*v);H2=cads('vc%d'%j,'pelvis',f,[.5],4,c=80,r=.022,g=5,k=8);af=lambda V:np.tile(o,(len(V),1));W,iw=tr([0,.74,.79,.90,.94,1.],[6,1,1,1,1]);V,F,_,q_=m3(f,np.linspace(0,1,5),W,af);Z=[(V,F,np.array([hx(c_) for c_ in(RO,OC,AZ,OC,RO)])[np.array(iw)[q_]])];V,F,_,_=m3(f,np.linspace(0,1,3),np.linspace(0,1,6),af,-.004);Z.append((V,F,hx(RO2)));Z+=[rollo([np.array(f(u,1.))+[0,0,.004],np.array(f(u,1.))-[0,0,.030]],.0050,[OC,RO][k%2],6,5) for k,u in enumerate((.1,.3,.5,.7,.9))];pon('PuntaF%d'%j,*une(Z),'tela',H2,imp=JUSTO)
# ------------------------------------------------ el puesto sobre la joroba
def puesto(col):
    y,zc,L=medidas();HS={'spine02':.7,'spine03':.3};c=V3(0,y+.150,zc+L*.66);v=Vol(c-.27,c+.27,.0056);v.mas(v.ell(c,(.130,.125,.165)));v.mas(v.ell(c+[0,.010,.105],(.078,.080,.075)),.05);V,F=v.malla();pon('Joroba',V,F,mix(tono(nrm(V,F),PA,PB),hx(PE),ss(.05,.17,V[:,2]-c[2])*.5),'pelo',HS);RJ=lambda q,z,o=0.:(lambda e:(corte(v,c*[1,1,0]+[0,0,z]+e*.24,c*[1,1,0]+[0,0,z]+e*.002) if corte(v,c*[1,1,0]+[0,0,z]+e*.24,c*[1,1,0]+[0,0,z]+e*.002) is not None else c*[1,1,0]+[0,0,z])+e*o)(V3(sin(q),cos(q),0))
    # manta bordada
    G=[];ex=lambda V:V-(c-[0,.10,0]);q1=radians(78);zt=c[2]+.150;f=lambda u,w:RJ(-q1+2*q1*u,zt-.285*w,.012);Ue=[0,.05,.95,1.];V,F,C=tabla2(f,Ue,lambda i,j:OR if i!=1 else [RO,OR,TU2,OR,RO2,OR][j],[0,.44,.48,.70,.74,.95,1.],None,ex,[1,16,1],[3,1,2,1,2,1]);G.append((V,F,C))
    for i in range(7): u=(i+.5)/7;G.append(calca_(lambda a,b,o:(lambda p:p+nor(p-c)*o)(np.array(f(u+a/.34,.59-b/.285))),estrella_(.0185,4,.5) if i%2 else [(0,.020),(.014,0),(0,-.020),(-.014,0)],[OC,AZ][i%2],.005))
    G.append(calca_(lambda a,b,o:(lambda p:p+nor(p-c)*o)(np.array(f(.5+a/.34,.24-b/.285))),sol_(.050,12),AZ,.005));G.append(calca_(lambda a,b,o:(lambda p:p+nor(p-c)*o)(np.array(f(.5+a/.34,.24-b/.285))),circulo_(.022),RO2,.009))
    for i in range(19): p=np.array(f((i+.5)/19,1.));G.append(rollo([p+[0,0,.004],p-[0,-.004,.034]],.0056,[OC,TU,AZ][i%3],6,5))
    pon('Manta',*une(G),'tela',HS,imp=JUSTO)
    # alfombras enrolladas bajo la joroba y encima
    def alfombra(p,l,r,cs,vu=2.6):
        E_=np.linspace(0,1,12);T,I=tr(E_,[1]*11,.002);P=[p+V3((t-.5)*l,0,0) for t in T];V,F=tub(P,r,16,cap=False);S=[(V,F,np.repeat(np.array([hx(cs[i%len(cs)]) for i in I]),16,0))]
        for s in(1,-1): S+=[(*bola(p+V3(s*l*.5,0,0),(.003,r*.97,r*.97),6,16),cs[1]),espiral_(p+V3(s*(l*.5+.001),0,0),(s,0,0),r*.92,.0052,vu,cs[2]),*[rollo([p+V3(s*l*.5,cos(a)*r*.9,sin(a)*r*.9),p+V3(s*(l*.5+.022),cos(a)*r*1.02,sin(a)*r*1.02-.004)],.0040,OC,5,5) for a in np.linspace(0,2*pi,11)[:-1]]]
        return S
    a0=c+[0,.070,-.185];G=alfombra(a0,.40,.052,[RO,OC,CI,OC,RO,TU]);G+=alfombra(a0+[0,.078,.030],.34,.042,[TU2,AZ,OC,AZ,TU2,CI3]);G+=alfombra(a0+[0,.030,.088],.30,.036,[CI3,OC,AZ,OC,CI3,RO]) if 0 else [];pon('Alfombras',*une(G),'tela',HS,imp=JUSTO)
    G=[(*tub([a0+V3(x,cos(a)*.064+.036,sin(a)*.060+.012) for a in np.linspace(0,2*pi,21)],.0070,6,up=(1,0,0),cap=False),PE) for x in(-.115,.115)];pon('Correas',*une(G),'cuero',HS,imp=JUSTO)
    # bola de cristal encendida, en trono de garras
    b=c+[0,.010,.292];G=torno(b-[0,0,.105],[(.058,-.018),(.062,-.010),(.050,.000),(.026,.012),(.022,.026),(.034,.040),(.058,.048),(.064,.054),(.052,.056)],None,22,cols=[ON,OR,OR,ON,OR,OR,OC,OC,ON]);K=[G]
    for i in range(5): q=2*pi*i/5+.3;e=V3(cos(q),sin(q),0);K.append((*tub(spl([b+e*.056-[0,0,.056],b+e*.092-[0,0,.030],b+e*.090+[0,0,.012],b+e*.074+[0,0,.034]],8),lambda t:.0095*(1-.62*t),7),OR))
    for i in range(10): q=2*pi*i/10;K.append((*bola(b+V3(cos(q)*.062,sin(q)*.062,-.110),(.0060,)*3,5,8),[TU,RO][i%2]))
    pon('Trono',*une(K),'metal',HS,imp=JUSTO);V,F=bola(b,(.082,)*3,26,40);q=(V-b)/.082;an=np.arctan2(q[:,1],q[:,0]);sw=np.sin(an*2+q[:,2]*5.5+1.2*np.sin(q[:,2]*4));C=np.where((sw>.45)[:,None],hx('#ffd8ff'),np.where((sw>-.25)[:,None],hx('#c070ff'),hx('#7a38e0')));pon('Bola',V,F,C,'luz',HS,imp=JUSTO)
    G=[(*bola(b+V3(-.030,.060,.042),(.017,.010,.012),6,10),'#ffffff'),(*bola(b+V3(-.036,-.055,.040),(.017,.010,.012),6,10),'#ffffff')]+[z for i,(q,h,k) in enumerate(((.4,.10,.016),(2.2,.125,.012),(3.6,.08,.014),(5.0,.13,.011))) for z in lamina(estrella_(k,4,.30),b+V3(cos(q)*.112,sin(q)*.080,h-.03),TRASERO,.0030,'#ffe9a0')];pon('Destellos',*une(G),'luz',HS,imp=JUSTO)
    # farol y reloj de arena colgados a los lados
    for s in(1,-1):
        p=c+V3(s*.172,.030,.010);W=cadena('fa'+('L' if s>0 else 'R'),'spine02',[p+[-s*.03,0,.120],p+[0,0,.070],p,p-[0,0,.060]],r=.03,g=7,k=9,kf=.5,d=.88,c=80);G=[(*tub([p+[-s*.045,-.01,.130],p+[0,0,.118],p+[0,0,.066]],.0040,6),PE)]
        if s>0:
            G.append(torno(p,[(.0,.066),(.016,.058),(.034,.040),(.030,.034)],None,12,cols=[OR,OR,OC,ON]));G.append(torno(p,[(.030,-.040),(.036,-.046),(.020,-.058),(0,-.066)],None,12,cols=[ON,OC,OR,OR]))
            for i in range(6): q=2*pi*i/6;G.append((*tub([p+V3(cos(q)*.030,sin(q)*.030,.036),p+V3(cos(q)*.037,sin(q)*.037,0),p+V3(cos(q)*.031,sin(q)*.031,-.042)],.0034,5),OR))
            pon('Farol',*une(G),'metal',W,imp=JUSTO);pon('Luz',*bola(p,(.026,.026,.034),9,14),'#ffd86a','luz',W,imp=JUSTO)
        else:
            for z in(.062,-.062): G.append(torno(p+[0,0,z],[(.036,-.006),(.038,0),(.036,.006)],None,16,cols=[ON,OR,ON]))
            for i in range(4): q=2*pi*i/4+.4;G.append((*tub([p+V3(cos(q)*.031,sin(q)*.031,-.058),p+V3(cos(q)*.031,sin(q)*.031,.058)],.0036,6),OR))
            G.append(torno(p,[(.024,-.056),(.027,-.040),(.018,-.018),(.004,0),(.018,.018),(.027,.040),(.024,.056)],None,16,cols=['#ffc860','#ffc860','#ffd88a','#ffe9b0','#d8f4ff','#c8ecff','#c8ecff']));pon('Reloj',*une(G),'coraza',W,imp=JUSTO)
    # tirantes que lo sujetan
    pon('Tirantes',*une([(*tub(spl([c+V3(s*.070,-.06,.10),V3(s*.082,y+.055,zc+L*1.10),V3(s*.094,y-.030,zc+L*1.12),RAD(s*radians(47),zc+L*.80,.024),RAD(s*radians(72),zc+L*.42,.022),RAD(s*radians(120),zc+L*.26,.022),c+V3(s*.060,-.05,-.14)],30),.0125,8,forma=lambda q:(.5,1.2)),PE) for s in(1,-1)]),'cuero',cerca(TR,.05),imp=JUSTO)
def patas(col):
    for s,n in LA:
        h,k,t,U=ejesp(n);miembro('PiernaB.'+n,[h+[0,0,-.05],k,k+(t-k)*.35,t+[0,.004,-.01]],[.066,.050,.048,.036],lambda V,N,t_:tono(N,PA,PB),'piel',U,.05);d=nor(t-k);f=hue('foot.'+n,0);q=V3(f[0],f[1]+.010,0);v=Vol(q+[-.13,-.23,-.004],q+[.13,.10,f[2]+.07],.0046);v.mas(v.tubo([f+[0,.004,.03],f+[0,.006,-.01],q+[0,.004,.050]],[.034,.036,.046]));v.mas(v.ell(q+[0,-.040,.036],(.060,.080,.036)),.03)
        for x in(-1,1): v.mas(v.ell(q+[x*.034,-.105,.034],(.037,.060,.034),rot(0,0,x*-7)),.010)
        v.y(v.plano((0,0,.004),(0,0,-1)),.006);V,F=v.malla();pon('Pie.'+n,V,F,tono(nrm(V,F),PA,PB),'piel',cerca(['lowerleg02.'+n,'foot.'+n],.04));G=[(*bola(q+[x*.040,-.158,.030],(.021,.014,.017),7,11,rot(-14,0,0)),PE) for x in(-1,1)];pon('Pezunas.'+n,*une(G),'coraza','foot.'+n,imp=JUSTO)
        G=[(*aro(t-d*(.050-.017*j),base(d),.0415,.0070,20,7),[OR,TU,OC][j]) for j in range(3)]+[(*bola(t-d*.010+V3(cos(a)*.044,sin(a)*.044,-.006),(.0070,.0070,.0085),5,8),OC) for a in np.linspace(0,2*pi,10)[:-1]];pon('Ajorca.'+n,*une(G),'metal',{U[3]:.8,'foot.'+n:.2},imp=JUSTO)
PARTES=[cara,turbante,torso,brazos,falda_,puesto,patas]
