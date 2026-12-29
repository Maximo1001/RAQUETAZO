from kit import *
import lib
# Yoru, Pasos de Terciopelo, desde cero: pantera ninja. Pelaje de noche con rosetones apenas visibles, placa de frente con luna, bufanda de dos metros,
# peto de laminas atadas con cordon, hombrera de luna, guanteletes, linterna de papel y un shuriken gigante de cuatro medias lunas a la espalda.
KC=1.42
BASE=dict(g='f',piel='#37305c',piel2='#1e1938',mus=.62,peso=.22,pier=.42,hom=.10,cint=.50,H=.290,mano=.55,carisma=dict(cab=KC,baja=.014,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.16,pierna=1.,pie=1.16))
TOPE=95000
TRIS=dict(cenidoCuello=1000,Cabeza=6200,Mandibula=900,Torso=2200,Malla=900,Brazo=1500,Mano=1300,Pie=1500,Pelvis=700,Oreja=500)
PA,PB='#2a2450','#564c92';PM='#9a8cd4';MN='#14102a';RO,R2,R3='#e22c44','#96182e','#ff7468';AZ,A2,A3='#28305e','#161b3a','#46549a';OR,ON,OC='#f4c040','#a06a1c','#ffeaa4';AC,AC2,AC3='#c4d0e8','#66729a','#f4f8ff';BL,B2='#f6f0fa','#c8bcd8';RS='#f58aa8';LA=((1,'L'),(-1,'R'))
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
GESTOS=lambda:dict(man=E(0,-.020,.092),par=E(0,-.06,.16))
def hoz(f,n=9,m=4):
    """media luna limpia por tiras: f(u,w)"""
    return m3(f,np.linspace(0,1,n),np.linspace(0,1,m),lambda V:np.tile([0,-1.,0],(len(V),1)))
def lunaP(p,R,k,g,c,c2=None):
    """media luna maciza en relieve sobre el plano de R"""
    G=[];A=np.linspace(.95,5.33,15);B=np.linspace(1.32,4.96,15);V=[];
    for a,b in zip(A,B): q=np.array([cos(a),sin(a)])*k;r=np.array([.40*k+.80*k*cos(b),.80*k*sin(b)]);m_=(q+r)/2;V+=[p+R[:,0]*q[0]+R[:,1]*q[1],p+R[:,0]*m_[0]+R[:,1]*m_[1]+R[:,2]*g,p+R[:,0]*r[0]+R[:,1]*r[1]]
    V=np.array(V);F=[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(14) for j in(0,1)];F=F if (nrm(V,F)@R[:,2]).mean()>0 else [q[::-1] for q in F];C=np.array([hx(c),hx(c),hx(c2 or c)]*15);return V,F,C
# ------------------------------------------------ cabeza
def cara(col):
    global VH;CFG['O']=CFG['O']-[0,.004,.046];cabk(KC);O=CFG['O'];VH=v=Vol(E(-.140,-.165,.015),E(.140,.130,.285),.0030)
    v.mas(v.ell(E(0,.014,.166),(.100,.098,.076)));v.mas(v.ell(E(0,-.022,.118),(.084,.080,.054)),.040)
    for s in(1,-1):
        v.mas(v.ell(E(s*.064,-.030,.116),(.046,.044,.036)),.028);v.mas(v.ell(E(s*.0235,-.098,.1080),(.0320,.0320,.0235)),.014);v.mas(v.tubo([E(s*.018,-.086,.186),E(s*.046,-.080,.198),E(s*.074,-.050,.200)],[.010,.0135,.010]),.026)
    v.mas(v.tubo([E(0,-.074,.176),E(0,-.106,.148),E(0,-.124,.128)],[.0210,.0180,.0165]),.020);v.menos(v.tubo([E(0,-.146,.122),E(0,-.138,.092)],[.0026,.0032]),.005)
    V,F=v.malla();N=nrm(V,F);q=V-O;x,y,z=q.T;ax=np.abs(x);C=tono(N,PA,PB);C=mix(C,tono(N,'#7064ac',PM),ss(-.082,-.110,y)*ss(.142,.124,z));C=mix(C,tono(N,'#6c60a8','#8478c0'),np.exp(-(((ax-.044)/.030)**2+((z-.206)/.010)**2))*(y<-.03)*.8);pon('Cabeza',V,F,C,'piel','head')
    ojos_dib(v,[(E(s*.0475,-.0760,.1600),(s*.46,-.88,.10),s) for s in(1,-1)],0.0390,.282,lambda V,N:tono(N,PA,PB),caja=(1.12,.98),ojo=('#5a8a10','#b8e02a','#fbffa0'),blanco='#f6ffd8',slit=1,ab=.88,baja=.72,inc=.052,R=.086,pest=1.1,parpado='#e22c44',ceja='#6c5f9e',cg=.018,cy=.545,cl=.150,cx=.085,ct=.050,ca=.020,tinta='#0c0818',linea='#6c5f9e',pliegue='#7a6cb0')
    j=Vol(E(-.060,-.135,.030),E(.060,.030,.115),.0026);j.mas(j.tubo([E(0,-.010,.090),E(0,-.058,.084),E(0,-.086,.0855)],[.034,.0255,.0175]));j.menos(j.tubo([E(0,-.040,.106),E(0,-.112,.097)],[.018,.012]),.004);V,F=j.malla();pon('Mandibula',V,F,tono(nrm(V,F),'#7064ac',PM),'piel','head',gesto=('man',1.))
    pon('Boca',*une([(*bola(E(0,-.070,.090),(.0190,.030,.0045),7,14),'#7a1c38'),(*bola(E(0,-.082,.0915),(.0110,.022,.0035),6,10),RS)]),'piel','head',gesto=('man',1.),imp=JUSTO)
    G=[]   # nariz, boca de gato, colmillos y bigotes
    nz=Vol(E(-.028,-.158,.105),E(.025,-.100,.145),.0018);nz.mas(nz.ell(E(0,-.136,.1310),(.0170,.0095,.0085)));nz.mas(nz.ell(E(0,-.137,.1220),(.0075,.0085,.0085)),.007);V,F=nz.malla(1);G.append((V,F,mix(hx('#d8587c'),hx('#ffb0c4'),np.clip(nrm(V,F)[:,2]*.6+.45,0,1))))
    for s in(1,-1):
        G.append((*tub(spl([E(0,-.1365,.1120),E(s*.011,-.1345,.0990),E(s*.027,-.1250,.0965),E(s*.045,-.1010,.1070)],10),lambda t:.0022*(1-.5*t),6),MN));G.append((*tub([E(s*.0180,-.1240,.1000),E(s*.0186,-.1275,.0850)],[.0050,.0006],7),'#ffffff'))
        for i in(-1,0,1): p=corte(v,E(s*(.026+.005*i),-.16,.110+.0075*i),E(s*(.026+.005*i),-.05,.110+.0075*i));G.append((*bola(p,(.0022,)*3,5,7),MN));G.append((*tub(spl([p,p+V3(s*.045,-.004,.004+.010*i),p+V3(s*.095,.020,-.004+.022*i)],8),lambda t:.0017*(1.05-t),4),BL))
        for k_,(z,w) in enumerate(((.142,.0050),(.128,.0042))): G.append(pega(v,[E(s*.062,-.074,z),E(s*.078,-.056,z-.002),E(s*.092,-.028,z+.006)],w,RO,9,.0018,1))   # pintura roja
    pon('Hocico',*une(G),'coraza','head',imp=JUSTO);G=[]
    for x,z,k in((-.030,.232,.0115),(.026,.236,.0110),(0,.222,.0085),(-.056,.222,.0095),(.056,.220,.0095)): p=corte(v,E(x*1.2,-.10,z+.10),E(x,.01,.17));G+=roseton_(v,p,(1,0,0),(0,-.6,.8),k,MN,.0014,3,x*40)
    pon('Rosetones',*une(G),'piel','head',imp=JUSTO)
    for s,n in LA:   # orejas con anilla y mechones de las mejillas
        P=spl([E(s*.058,.018,.222),E(s*.070,.012,.262),E(s*.092,.010,.318)],14);V,F=tub(P,lambda t:.0410*(1-t**1.7)**.62+.0008,14,up=(0,-1,0),forma=lambda q:(1,.34 if sin(q)>0 else .22));pon('Oreja.'+n,V,F,tono(nrm(V,F),PA,PB),'piel','head');V,F=tub(P[1:-1]+[0,-.0075,-.002],lambda t:.0290*(1-t**1.7)**.62+.0006,10,up=(0,-1,0),forma=lambda q:(1,.24));pon('OrejaD.'+n,V,F,mix(hx('#7a2c58'),hx(RS),np.clip((V[:,2]-P[2][2])/.10,0,1)),'piel','head',imp=JUSTO);G=[h for i in range(3) for h in hoja_(E(s*(.052+.010*i),-.006,.236+.002*i),V3(s*(.10+.18*i),-.10,1),(0,-1,.1),.036-.004*i,.0055,PM,curva=-.05,m=5)]
        for i in range(4): G+=hoja_(E(s*(.084-.006*i),-.014+.014*i,.134-.017*i),V3(s*1.,.42,-.10-.26*i),(s*.3,-1,.3),.078-.007*i,.0190,[PM,PB][i%2],None,.16,True,6,PM)
        pon('Mechones.'+n,*une(G),'pelo','head',imp=JUSTO);p=E(s*.103,.010,.268);pon('Aros.'+n,*une([(*aro(p+V3(s*.004*-i,0,.017*i),rot(70,0,s*20),.0100,.0026,14,6),OR) for i in((0,1) if s>0 else (0,))]),'metal','head',imp=JUSTO)
def cinta_frente(col):
    c=E(0,.014,.0);RHV=lambda q,z,o=0.:(lambda e:corte(VH,E(0,.014,z)+e*.150,E(0,.014,z)+e*.01)+e*o)(V3(sin(q),-cos(q),0));alt=lambda q:.2185-.014*(1-cos(q))*.5;ex=lambda V:(V-c)*[1,1,0];G=[]
    f=lambda u,w:RHV(2*pi*u,alt(2*pi*u)+.0300*(w-.5),.0032+.0016*sin(pi*w));W,iw=tr([0,.14,.86,1.],[1,2,1]);V,F,p,q=m3(f,np.linspace(0,1,57),W,ex);G.append((V,F,np.array([hx(x) for x in(R2,RO,R2)])[np.array(iw)[q]]));nd=RHV(pi,alt(pi),.012);G+=[(*bola(nd,(.017,.013,.016),8,12),RO)];pon('Cinta',*une(G),'tela','head',imp=JUSTO)
    g=lambda u,w,o:(lambda q:E(sin(q)*(.1015+o),.014-cos(q)*(.1105+o),alt(0)+.0370*(w-.5)*(1-.12*(2*u-1)**2)))(-.50+1.0*u);G=[placa_c(g,.0060,.0045,AC,AC2,ex,6,2,.10)];b=g(.5,.5,.0118);G.append(lunaP(b,np.stack([V3(1,0,0),V3(0,.30,.95),nor(V3(0,-.95,.30))],1)@rot(0,0,30),.0145,.0034,RO,R3));G+=[(*bola(g(u,w,.0110),(.0030,.0022,.0030),5,8),AC2) for u in(.10,.90) for w in(.22,.78)];pon('Placa',*une(G),'metal','head',imp=JUSTO)
    for j,(dx,l) in enumerate(((-.05,.40),(.06,.31))): cinta_('ColaC%d'%j,'cc%d'%j,'head',lambda u,v:nd+V3(dx*v**.8+(u-.5)*(.024+.022*v),.014+.105*v**.7,.004-l*v),[0,.78,.83,.93,1.],[RO,OR,RO,OR],V3(0,1,.15),4,5,k=5,g=3)
# ------------------------------------------------ tronco
SEC=((1.0,.124,.080,.004,.062),(.82,.138,.100,-.006,.085),(.60,.120,.092,-.004,.080),(.34,.106,.084,0,.085),(.08,.126,.102,0,.090))
def torso(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;v=Vol((-.27,y-.21,zc-.13),(.27,y+.19,z1+.12),.0046)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.055)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.04,y+.002,z1+.004),a+[-s*.030,0,.002]],[.046,.040]),.045)
    SUP,RAD=medidas_v(v,y,zc,L);V,F=v.malla();N=nrm(V,F);t=(V[:,2]-zc)/L;ax=np.abs(V[:,0]);cen=((V[:,1]<y-.01)&(ax<.004+.150*np.clip(t-.70,0,1))&(t>.70))|((V[:,2]>z1+.028)&(ax<.070));H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05);C=tono(N,A2,AZ);C[cen]=tono(N,'#1a1634','#2e2850')[cen];V=V+N*(.008*~cen)[:,None];lados(V,F,cen,'Malla','Torso',C,'tela','tela',H,'#2e2850',AZ);cuello(.0520,.0470,PA,PB,nuez=0,musc=.75,trap=.062);G=[];ex=lambda V:np.tile([0,-1.,0],(len(V),1))
    for i in range(-3,4):   # rejilla de la malla
        for sg in(1,-1):
            P=[(x_,.80+.115*i*.55+sg*x_*5.2) for x_ in np.linspace(-.045,.045,7)];P=[(a,b) for a,b in P if .74<b<1.06 and abs(a)<.004+.150*max(0,b-.70)]
            if len(P)>2: G.append((*tub([SUP(a,b,.0022) for a,b in P],.0015,4),AC2))
    for s,h0,o in((-1,.52,.0),(1,.40,.006)):   # cruce con vuelta carmesi y vivo de oro
        cx=lambda u:s*(.064-(.064+.075)*u**1.15 if s>0 else .064-(.064+.035)*u**1.15);f=lambda u,w:SUP(cx(u)+s*.046*w*(1-.2*u),1.10-(1.10-h0)*u,.0130+o+.005*sin(pi*w));W,iw=tr([0,.13,.80,1.],[1,2,1]);V,F,p,q=m3(f,np.linspace(0,1,18),W,ex);G.append((V,F,np.array([hx(c) for c in(OR,RO,R2)])[np.array(iw)[q]]))
    pon('Cruce',*une(G),'tela',H,imp=JUSTO)
    # peto de laminas lacadas atadas con cordon
    G=[];K=[];exr=lambda V:(V-[0,y,0])*[1,1,0];nf=5
    for j in range(nf):
        z0=.09+.118*j;n=5+(j%2);am=1.06+.03*j
        for i in range(n):
            a0=-am+2*am*i/n+.012;a1=-am+2*am*(i+1)/n-.012;f=lambda u,w,o:RAD(a0+(a1-a0)*u,zc+L*(z0+.136*w),o+.010*(1-w));G.append(placa_c(f,.0120,.0075,[A3,'#3a4684'][(i+j)%2],A2,exr,1,1,.13));p=f(.5,.82,.0215);q=f(.5,.50,.0225);K.append((*tub([p+[-.006,0,0],q+[.006,0,0]],.0030,5),RO));K.append((*tub([p+[.006,0,0],q+[-.006,0,0]],.0030,5),RO))
    pon('Laminas',*une(G),'coraza',H,imp=JUSTO)
    for h in(.690,.095): K.append((*tub([RAD(a,zc+L*h,.0190) for a in np.linspace(-1.20,1.20,31)],.0068,7),OR if h>.3 else RO))
    pq=RAD(0,zc+L*.30,.030);K+=[(*bola(pq,(.036,.0075,.036),9,24),A2),(*aro(pq-[0,.004,0],rot(90,0,0),.0350,.0052,26,7),OR)];pon('Cordones',*une(K),'tela',H,imp=JUSTO)
    pon('Emblema',*lunaP(pq-[0,.009,0],FRONTAL@rot(0,0,32),.0265,.0050,OR,OC),'metal',H,imp=JUSTO)
    # bandolera con kunais
    G=[];LZ=spl([V3(-.086,y+.060,z1+.020),V3(-.092,y,z1+.052),SUP(-.088,.98,.022),SUP(-.030,.74,.026),SUP(.040,.48,.030),SUP(.096,.26,.026),V3(.128,y+.03,zc+L*.16)],60);G.append((*tub(LZ,.0135,8,forma=lambda q:(.42,1.2)),'#5a2c20'));G.append((*tub(LZ-[0,.0035,0],.0045,6),OR)) if 0 else None;pon('Bandolera',*une(G),'cuero',cerca(TR,.05),imp=JUSTO);G=[]
    for k in(22,30,38):
        p=LZ[k]-[0,.014,0];d=nor(V3(-.55,-.05,-.85));x=nor(np.cross(d,(0,-1,0)));R=np.stack([x,d,nor(np.cross(x,d))],1);R=R if R[1,2]<0 else np.stack([-x,d,-nor(np.cross(x,d))],1);G+=lamina([(0,.050),(.0105,.014),(.0050,.002),(-.0050,.002),(-.0105,.014)],p,R,.0038,AC,AC3,.0012);G.append((*tub([p-d*.002,p-d*.026],[.0050,.0046],7),RO));G.append((*aro(p-d*.033,R,.0072,.0022,12,5),AC2))
    pon('Kunais',*une(G),'metal',{'spine02':.5,'spine03':.5},imp=JUSTO)
def bufanda(col):
    y,zc,L=medidas();z1=zc+L;G=[];r_=rs(3)
    for r,z,g,ph in((.098,z1+.010,.0320,0.),(.092,z1+.052,.0310,1.1),(.082,z1+.088,.0265,2.3)):
        P=[(sin(a)*r,y-.002-cos(a)*r*1.02,z-.016*cos(a)+.007*sin(a*2+ph)) for a in np.linspace(ph,ph+2*pi,41)];V,F=tub(P,[g*(1+.09*sin(i*1.9)) for i in range(41)],12,cap=False);q=np.tile(np.arange(12),41);C=np.array([hx(RO),hx(R3),hx(RO),hx(R2)])[np.where(q%6==0,3,np.where(q%6==3,1,0))];G.append((V,F,tono(nrm(V,F),R2,RO)))
    kn=V3(-.052,y+.092,z1+.036);G.append((*bola(kn,(.030,.026,.032),9,13),R2));pon('Bufanda',*une(G),'tela',{'spine01':1.},imp=JUSTO);lu=lambda S,f,v0:S.append(lunaP(np.array(f(.5,v0))+V3(0,.0085,0),np.stack([V3(-1,0,0),V3(0,.1,.99),V3(0,1,0)],1)@rot(0,0,25),.021,.003,OC))
    for j,(dx,l,w) in enumerate(((-.46,.98,.060),(.40,.82,.052))):
        f=lambda u,v:kn+V3(dx*sin(min(1,v*1.3)*pi/2)*.8+(u-.5)*w*2*(.55+.45*min(1,v*2.5)),.012+.30*sin(min(1,v*1.3)*pi/2),.03*sin(min(1,v*5)*pi)-l*v+.03*sin(v*7+j)*v);cinta_('ColaB%d'%j,'cb%d'%j,'spine01',f,[0,.62,.76,.79,.92,.95,1.],[RO,'#c4223a',OR,R2,OR,RO],V3(0,1,.1),6,7,k=5,g=3,extra=lambda S,f=f:lu(S,f,.855))
def brazos(col):
    y,zc,L=medidas()
    for s,n in LA:
        a,b,w,U=ejes(n);e=nor(b-a);d=nor(w-b);B0=base(e);B1=base(d);v,P=miembro('Brazo.'+n,[a+[-s*.032,.002,.006],a+[-s*.004,0,.002],a+(b-a)*.42,a+(b-a)*.75,b,b+(w-b)*.35,w],[.044,.0520,.0490,.0420,.0385,.0405,.0290],lambda V,N,t:tono(N,PA,PB),'piel',U,.05,h=.0042);G=[]
        for i,(t,q_) in enumerate(((.50,s*.6-1.57),(.68,s*1.5-1.57),(.84,s*.2-1.57),(.60,s*2.4-1.57))): o=B0[:,0]*cos(q_)+B0[:,1]*sin(q_);G+=roseton_(v,a+(b-a)*t+o*.040,nor(np.cross(o,e)),e,.0125,MN,.0014,3,i)
        pon('Rosetas.'+n,*une(G),'piel',{U[0]:.5,U[1]:.5},imp=JUSTO)
        # vendas cruzadas y guantelete con placa
        G=[];Lf=np.linalg.norm(w-b);m=6
        for i in range(m): g_=lambda u,t:b+d*Lf*(.10+.56*(i+t*1.25)/m+.025*sin(2*pi*u+(i%2)*pi))+(B1[:,0]*cos(2*pi*u)+B1[:,1]*sin(2*pi*u))*(np.interp((i+t)/m,[0,.4,1],[.0425,.0445,.0385])+.003*sin(pi*t)+.0018*(1-t));V,F,_,q=m3(g_,np.linspace(0,1,14),[0,.5,1.],lambda V:V-(b+d*((V-b)@d)[:,None]));G.append((V,F,np.array([hx(BL),hx(BL),hx(B2)])[q]))
        pon('Vendas.'+n,*une(G),'tela',cerca(U[2:],.035),imp=JUSTO);G=[];h_=lambda u,t:b+d*Lf*(.62+.40*t)+(B1[:,0]*cos(2*pi*u)+B1[:,1]*sin(2*pi*u))*(.0415-.004*t+.007*t*t);W,iw=tr([0,.16,.84,1.],[1,2,1]);V,F,_,q=m3(h_,np.linspace(0,1,17),W,lambda V:V-(b+d*((V-b)@d)[:,None]));G.append((V,F,np.array([hx(c) for c in(OR,A2,OR)])[np.array(iw)[q]]));pon('Guante.'+n,*une(G),'coraza',{U[3]:.7,'wrist.'+n:.3},imp=JUSTO)
        DE=mano(n,.0126,lambda V,N:tono(N,PA,PB),'piel',(.0262,.0205),h=.0028)
        for k,D in enumerate(DE): e_=nor(D[3]-D[2]);up=nor(np.cross(np.cross(e_,(0,0,1)),e_)+1e-6);pon(f'Una{k+1}.{n}',*tub([D[3]-e_*.002+up*.004,D[3]+e_*.012+up*.003,D[3]+e_*.022-up*.004],[.0056,.0042,.0005],7),AC3,'coraza',f'finger{k+1}-3.{n}',imp=JUSTO)
        k3=DE[2][0];k2=DE[1][0];k5=DE[4][0];dd=nor(k3-w);kk=nor((k5-k2)-dd*((k5-k2)@dd));nn=nor(np.cross(dd,kk));nn=nn if nn@(DE[2][3]-DE[2][0])<0 else -nn;g=lambda u,t,o:w*.62+k3*.38+kk*(u-.5)*.052*(1-.15*t)+dd*(t-.35)*.052+nn*(.0225+o-.010*(2*u-1)**2);pon('Dorso.'+n,*une([placa_c(g,0.,.0045,AC,AC2,lambda V:np.tile(nn,(len(V),1)),2,2,.15),lunaP(g(.5,.5,.0060),np.stack([kk,dd,nn],1)@rot(0,0,40),.0115,.0022,RO,R3)]),'metal','wrist.'+n,imp=JUSTO)
    # hombrera de luna en el brazo izquierdo (tres laminas)
    a,b,w,U=ejes('L');e=nor(b-a);o=nor(V3(.55,-.20,1.)-e*(V3(.55,-.20,1.)@e));x=nor(np.cross(o,e));G=[]
    for j in range(3): f=lambda u,t,oo:a+e*(-.040+.036*j+.050*t)+(o*cos((u-.5)*3.5)+x*sin((u-.5)*3.5))*(.076-.004*j+.014*t+oo);G.append(placa_c(f,0.,.0050,[AZ,A3,AZ][j],OR if j==2 else RO,lambda V:V-(a+e*((V-a)@e)[:,None]),6,1,.16))
    p=a+e*.010+o*.0915;G.append(lunaP(p,np.stack([x,-e,o],1)@rot(0,0,40),.0300,.0050,OR,OC));pon('Hombrera',*une(G),'coraza',{'upperarm01.L':.6,'shoulder01.L':.4},imp=JUSTO)
# ------------------------------------------------ cintura y piernas
def cintura(col):
    y,zc,L=medidas();z=zc+L*.075;rx,ry=.152,.128;ce=V3(0,y,0);ex=lambda V:(V-ce)*[1,1,0];HC={'root':.5,'spine05':.5};G=[]
    for k in range(3): f=lambda u,v:V3(sin(2*pi*u)*(rx+.009*sin(pi*v)),y-cos(2*pi*u)*(ry+.009*sin(pi*v)),z-.044+.027*k+.036*v+.007*(1 if k%2 else -1)*sin(2*pi*u));V,F,_,q=m3(f,np.linspace(0,1,37),[0,.5,1.],ex);G.append((V,F,np.array([hx(R2),hx(R3),hx(RO)])[q]))
    G.append((*tub([V3(sin(a)*(rx+.014),y-cos(a)*(ry+.014),z+.002+.004*sin(a*22)) for a in np.linspace(0,2*pi,89)],.0062,6,cap=False),OR));kn=V3(-.072,y-ry*.86-.014,z);G.append((*bola(kn,(.024,.020,.026),9,13),RO));o=nor(V3(-.45,-1,0));xx,yv,_=ejesN(o);G+=lazo(kn+o*.008,np.stack([xx,yv,o],1),.060,.038,R3,RO,R2,.68);pon('Obi',*une(G),'tela',HC,imp=JUSTO)
    for j,(sx,l) in enumerate(((-.030,.44),(.030,.34))): cinta_('PuntaO%d'%j,'oo%d'%j,'pelvis',lambda u,v:kn+o*(.014+.060*v**.8+.006*j)+xx*(sx*v+(u-.5)*(.036+.034*v))-V3(0,0,.014+l*v),[0,.76,.80,.90,.94,1.],[RO,OR,R2,OR,RO],o,4,5,k=8)
    # bombas de humo y bolsa de cuero
    G=[]
    for i,(q,c) in enumerate(((.95,'#4a3c7c'),(1.22,'#3a8a7c'),(1.49,'#4a3c7c'))): p=V3(sin(q)*(rx+.034),y-cos(q)*(ry+.034),z-.052);G+=[(*bola(p,(.0190,)*3,9,14),c),(*aro(p,base(V3(0,0,1)),.0192,.0030,16,5),OR),(*tub([p+[0,0,.017],p+[.003,0,.030],p+[-.002,.002,.044]],.0026,5),BL)]
    pon('Bombas',*une(G),'coraza',HC,imp=JUSTO)
    # linterna de papel con luna, colgada
    p=V3(-(rx+.070),y+.030,z-.030);W=cadena('lint','pelvis',[p+[.03,0,.05],p,p+[0,0,-.070],p+[0,0,-.140]],r=.04,g=8,k=16,kf=.6,d=.9,c=80);c=p+[0,0,-.070];B=[]
    for i in range(9): z0=.046-.0102*i;r=lambda q:.026+.022*np.sqrt(max(0,1-(q/.052)**2));B.append((r(z0),z0,r(z0-.0051)+.0022,z0-.0051,'#ffe08a'));B.append((r(z0-.0051)+.0022,z0-.0051,r(z0-.0102),z0-.0102,'#ffc850'))
    pon('Linterna',*une(tiras_t(c,np.eye(3),B,20)),'luz',W,imp=JUSTO);G=[torno(c,[(.018,.058),(.030,.054),(.030,.046),(.010,.044)],None,18,cols=[MN,R2,RO,MN]),torno(c,[(.010,-.044),(.030,-.046),(.030,-.054),(.018,-.058)],None,18,cols=[MN,RO,R2,MN]),(*tub([p+[.03,0,.05],c+[0,0,.056]],.0032,5),RO),rollo([c-[0,0,.056],c-[0,0,.078]],.0070,OR,7,6),*[(*tub([c+[x_,0,-.080],c+[x_*1.6,0,-.116]],[.0034,.0044],5),RO) for x_ in(-.006,0,.006)]]
    for s in(1,-1): G.append(lunaP(c+V3(-.0510*(s>0)+.0*s,-.0500*(s<0),0),np.stack([V3(0,-1,0),V3(0,0,1),V3(-1,0,0)],1) if s>0 else np.stack([V3(1,0,0),V3(0,0,1),V3(0,-1,0)],1),.024,.002,R2))
    pon('Colgantes',*une(G),'coraza',W,imp=JUSTO)
    # cola larga con anillos de oro
    b=V3(0,y+.095,zc-.005);P=[b+q for q in((0,-.03,0),(.03,.08,-.095),(.11,.17,-.190),(.24,.22,-.200),(.35,.20,-.090),(.37,.14,.060),(.31,.09,.180))];H=cadena('cola','pelvis',spl(P,8),r=.028,g=1.0,k=9,kf=.6,d=.86,c=64);Q=spl(P,46);T=np.linspace(0,1,46);V,F=tub(Q,[.0330*(1-.22*t)*(1-.95*max(0,(t-.93)/.07)**2)+.0006 for t in T],12);C=tono(nrm(V,F),PA,PB);tt=np.r_[np.repeat(T,12)][:len(V)];C[tt>.86]=tono(nrm(V,F),'#7064ac',PM)[tt>.86];pon('Cola',V,F,C,'piel',H,imp=JUSTO);G=[(*aro(Q[i],base(Q[i+1]-Q[i-1]),.0290*(1-.22*T[i]),.0052,16,6),OR) for i in(32,35)];pon('AnillosCola',*une(G),'metal',H,imp=JUSTO)
def piernas(col):
    y,zc,L=medidas();pantalon(pal(AZ,AZ,AZ,AZ,AZ),[.072,.070,.060],.40,lambda V,N,C:tono(N,A2,AZ),'tela',0.,46,.040,n='Pelvis')
    for s,n in LA:
        h,k,t,U=ejesp(n);fin=k+(t-k)*.20;P=spl([h+[0,0,.02],h+(k-h)*.5+[s*.004,0,0],k+[s*.004,0,.01],fin],50)
        def f(u,v_,o=0.): q=2*pi*u;x_=np.clip(v_,0,1)*49;i=min(48,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(v_,[0,.10,.45,.80,.93,1.],[.056,.076,.092,.094,.070,.056])*(1+.050*sin(q*8)*v_)+o;return V3(c[0]+s*cos(q)*r,c[1]+sin(q)*r,c[2])
        ex=lambda V:(V-[P[25][0],P[25][1],0])*[1,1,0];V,F,p,q=m3(f,np.linspace(0,1,41),[0,.10,.25,.45,.62,.80,.93,1.],ex);G=[(V,F,np.array([hx(AZ)]*6+[hx(A2)]*2)[q])];V,F,_,q=m3(lambda u,w:f(.0+.13*(u-.5),.04+.90*w,.0050),np.linspace(0,1,4),np.linspace(0,1,9),ex);G.append((V,F,hx(RO)))
        for e_ in(.072,-.072): G.append((*tub([f(e_,x_,.0060) for x_ in np.linspace(.04,.94,14)],.0030,5),OR))
        G.append((*tub([f(u,1.) for u in np.linspace(0,1,27)],.0105,7,cap=False),RO));pon('Hakama.'+n,*une(G),'tela',cerca(U,.05),imp=JUSTO)
        for v0,k_ in((.36,.026),(.66,.022)): c=f(.25*1. if 0 else .75,v0,.006);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,-1,0)],1);pon('LunaH%d.%s'%(int(v0*100),n),*lunaP(c+V3(0,-.002,0),R@rot(0,0,s*30),k_,.004,OC),'tela',U[0] if v0<.5 else U[1],imp=JUSTO)
        a,b=k+(t-k)*.18,t+[0,0,.030];d=nor(b-a);Lp=np.linalg.norm(b-a);BB=base(d);G=[];m=7
        for i in range(m): g_=lambda u,w:a+d*Lp*((i+w*1.22)/m+.04*sin(2*pi*u+(i%2)*pi))+(BB[:,0]*cos(2*pi*u)+BB[:,1]*sin(2*pi*u))*(np.interp((i+w)/m,[0,.3,1],[.052,.053,.040])+.003*sin(pi*w)+.0018*(1-w));V,F,_,q=m3(g_,np.linspace(0,1,15),[0,.5,1.],lambda V:V-(a+d*((V-a)@d)[:,None]));G.append((V,F,np.array([hx(BL),hx(BL),hx(B2)])[q]))
        pon('VendasP.'+n,*une(G),'tela',cerca([U[2],U[3]],.04),imp=JUSTO);x=V3(1,0,0);fr=nor(np.cross(d,x));fr=fr if fr[1]<0 else -fr;g=lambda u,w,o:a+d*Lp*(.02+.80*w)+(fr*cos((u-.5)*1.9)+x*sin((u-.5)*1.9))*(np.interp(w,[0,.3,1],[.060,.060,.050])+o);G=[placa_c(g,0.,.0055,A3,OR,lambda V:V-(a+d*((V-a)@d)[:,None]),2,3,.10),lunaP(g(.5,.22,.0075),np.stack([x,-d,fr],1)@rot(0,0,s*30),.0190,.003,RO,R3)]
        for w_ in(.50,.84): G.append((*tub([a+d*Lp*(.02+.80*w_)+(BB[:,0]*cos(q)+BB[:,1]*sin(q))*(.0600-.010*w_) for q in np.linspace(0,2*pi,21)],.0050,6,cap=False),RO))
        pon('Espinillera.'+n,*une(G),'coraza',cerca([U[2],U[3]],.04),imp=JUSTO)
        pata(n,s,pal(PA,PA,PB,PB,PB),dedos_=((-.044,-.140,.0205),(-.015,-.162,.0225),(.016,-.162,.0225),(.045,-.138,.0205)),ancho=.96,talon=.033,mat='piel',fc=lambda V,N,C:tono(N,PA,PB),garra=None,cana=.03);f0=hue('foot.'+n,0);q=f0*[1,0,0]+[0,f0[1]+.019,0];pon('Garras.'+n,*une([(*tub([q+[s*.004+x_*.96,y_-.014,.030],q+[s*.004+x_*1.02,y_-.030,.027],q+[s*.004+x_*1.05,y_-.040,.014]],[.0070,.0050,.0006],7),AC3) for x_,y_ in((-.044,-.140),(-.015,-.162),(.016,-.162),(.045,-.138))]),'coraza','foot.'+n,imp=JUSTO)
        G=[(*tub(spl([q+[s*.004-.050,-.060,.022],q+[s*.004-.030,-.062,.068],q+[s*.004+.030,-.062,.068],q+[s*.004+.050,-.060,.022]],14),.0085,7,forma=lambda a:(1.2,.6)),RO),(*aro(t-d*.004,base(d),.0400,.0072,20,7),RO),(*aro(t-d*.020,base(d),.0405,.0050,20,6),OR)];pon('Correa.'+n,*une(G),'tela','foot.'+n,imp=JUSTO)
def espalda(col):
    """shuriken gigante de cuatro medias lunas y katana corta"""
    y,zc,L=medidas();HS={'spine02':.8,'spine03':.2};c=V3(0,y+.200,zc+L*.60);R=np.stack([V3(-1,0,0),V3(0,0,1),V3(0,1,0)],1)@rot(-6,0,14);G=[];Ro=.440
    for i in range(4):
        t=pi/2*i;d=R[:,0]*cos(t)+R[:,1]*sin(t);x=-R[:,0]*sin(t)+R[:,1]*cos(t);n=R[:,2];U=np.linspace(0,1,13)
        def filo(u): a=.10+u*1.95;return (sin(a)*.62+.0)*Ro*1.02,(1-cos(a))*Ro*.40-.055      # curva exterior
        def lomo(u): p=filo(u);w=.120*(1-u)**.70*(1-.25*sin(pi*u))+.001;return p[0]-w*.35,p[1]+w
        V=[]
        for u in U:
            a_,b_=filo(u),lomo(u);m_=(a_[0]*.38+b_[0]*.62,a_[1]*.38+b_[1]*.62);h=.0165*(1-u)**.6+.0012
            for (p,q),z in((a_,0),(m_,h),(b_,0),(m_,-h)): V.append(c+d*(p+.045)+x*q+n*z)
        F=[(4*j+a,4*j+(a+1)%4,4*(j+1)+(a+1)%4,4*(j+1)+a) for j in range(12) for a in range(4)];V=np.array(V);ce=V.mean(0);N=nrm(V,F);
        if ((N[1::4])@n).mean()<0: F=[q[::-1] for q in F]
        G+=[(V[[k for f in F for k in f]],[tuple(range(4*k,4*k+4)) for k in range(len(F))],np.repeat(np.array([[hx(AC3),hx(AC2),hx(AC2),hx(AC)][k%4] for k in range(len(F))]),4,0))]
        P=[c+d*(lomo(u)[0]*.5+filo(u)[0]*.5+.045)+x*(lomo(u)[1]*.62+filo(u)[1]*.38)+n*(.0175*(1-u)**.6+.0022) for u in np.linspace(.12,.70,9)];G.append((*tub(P,lambda t:.0052*(1-t)+.0008,5),RO))
    pon('Shuriken',*une(G),'metal',HS,imp=JUSTO);K=[(*aro(c+R[:,2]*z,R,.062,.0140,30,8),A2) for z in(.0,)]+[(*aro(c+R[:,2]*.012,R,.050,.0060,26,6),OR),(*aro(c+R[:,2]*.010,R,.078,.0055,30,6),RO)]+[lunaP(c+R[:,2]*.016,R@rot(0,0,30),.030,.005,OR,OC)]+[(*bola(c+R[:,2]*.010+(R[:,0]*cos(q)+R[:,1]*sin(q))*.064,(.0068,)*3,6,9),OC) for q in np.linspace(0,2*pi,9)[:-1]];pon('Nucleo',*une(K),'coraza',HS,imp=JUSTO)
    c2=V3(.02,y+.128,zc+L*.60);d=nor(V3(.72,0,.70));Rk=base(d);G=[(*tub([c2-d*.34,c2-d*.10,c2+d*.12],[.0150,.0185,.0185],9,up=(0,1,0),forma=lambda q:(.70,1.15)),MN)]+[(*tub([c2+d*t-d*.006,c2+d*t+d*.006],.0205,9,up=(0,1,0),forma=lambda q:(.74,1.15)),OR) for t in(-.33,-.16,.02,.108)]+[torno(c2+d*.128,[(.0,-.006),(.038,-.006),(.042,0),(.038,.006),(0,.006)],Rk,8,cols=[ON,OR,OC,OR,ON])]
    T,I=tr(np.linspace(0,1,10),[1]*9,.002);Q=[c2+d*(.135+.175*t) for t in T];V,F=tub(Q,.0165,8);G.append((V,F,np.repeat(np.array([hx([RO,BL][i%2]) for i in I]),8,0)));G.append((*bola(c2+d*.316,(.0185,.0185,.0135),7,12,Rk),OR));pon('Katana',*une(G),'coraza',HS,imp=JUSTO);cinta_('Borla','bk','spine01',lambda u,v:c2+d*.316+V3((u-.5)*.030+.02*v,.016+.03*v,-.20*v),[0,.7,.78,1.],[RO,OR,RO],V3(0,1,0),3,3,k=7)
PARTES=[cara,cinta_frente,torso,bufanda,brazos,cintura,piernas,espalda]
