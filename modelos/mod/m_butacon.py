from kit import *
import lib
# Butacon, desde cero: un sillon orejero de vestibulo que se levanto un martes. La cara va en el cojin del respaldo, con boton por nariz y bigote de cordon con borlas;
# orejas de sillon, tapete de ganchillo de la 204, pecho de capitone, cojin por barriga con lo que se le ha ido colando, brazos de muelle y reposabrazos, y patas torneadas con ruedas.
KC=1.42
BASE=dict(g='m',piel='#ee8468',piel2='#b8503c',mus=.75,peso=.90,pier=-.30,hom=.70,cint=-.8,H=.310,mano=.95,carisma=dict(cab=KC,baja=.0,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.18,pierna=1.,pie=1.15))
TOPE=96000
TRIS=dict(cenidoCuello=700,Mano=1500,Pie=1700,Pelvis=700,Torso=1500)
VE,V2,V3_,V4='#1f7a5c','#11483c','#3aa680','#7ed8b0';CO,C2,C3='#f28a6c','#b8503e','#ffb898';OR,ON,OC='#f4bd44','#a2701e','#ffe79c';MA,M2,M3='#8a4a28','#56291a','#b8703c';CR,CS='#fff4e0','#dcc9a6';PL,P2='#dfe5f0','#868ea8';NE='#1e1424';AZ='#3e84d0';RO='#d23c48'
GESTOS=lambda:dict(man=E(0,-.020,.092),par=E(0,-.06,.16))
def supel(q,a,b,n=4.): return (abs(sin(q)/a)**n+abs(cos(q)/b)**n)**(-1./n)
def almohada(f,a,b,nr=8,nq=64,h=.0,n=4.,bajo=.0):
    """cojin de contorno redondeado sobre f(x,z,o): malla en anillos con canto metido"""
    R=[.001,.25,.5,.7,.84,.93,.985,1.0][:nr];Q=np.linspace(0,2*pi,nq,endpoint=False);V=[]
    for r in R:
        for q in Q: k=supel(q,a,b,n)*r;V.append(f(sin(q)*k,cos(q)*k,h*(1-r**3.2)-bajo*(r>.99)))
    V=np.array(V);F=[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(len(R)-1) for j in range(nq)];o=np.array(f(0,0,.05))-np.array(f(0,0,0));F=F if (nrm(V,F)@o).mean()>0 else [q[::-1] for q in F];return V,F
def vivo_(f,a,b,g,c,o=0.,n=4.,nq=65): return (*tub([f(sin(q)*supel(q,a,b,n),cos(q)*supel(q,a,b,n),o) for q in np.linspace(0,2*pi,nq)],g,7,cap=False),c)
def borla_(p,l=.045,r=.0085,c=OR,c2=ON,d=(0,0,-1)):
    p=np.asarray(p,float);d=nor(np.asarray(d,float));B=base(d);G=[(*bola(p,(r,r,r),7,10),c),(*aro(p+d*r*.9,B,r*.72,r*.28,12,5),c2)]
    for i in range(8): a=2*pi*i/8;o=B[:,0]*cos(a)+B[:,1]*sin(a);G.append((*tub([p+d*r*.9+o*r*.45,p+d*(r+l*.5)+o*r*.85,p+d*(r+l)+o*r*.95],[r*.34,r*.36,r*.30],5),[c,c2][i%2]))
    return G
def tuerca(P,r,c1,c2,paso=.020,m=6):
    """cordon retorcido de dos cabos"""
    P=np.asarray(P,float);L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum();n=max(12,int(L/.0035));S=spl(P,n);T=nor(np.gradient(S,axis=0));B=np.array([base(d)[:,:2] for d in T]);t=np.linspace(0,L,n);return [(*tub(S+B[:,:,0]*(np.cos(t/paso*2*pi+f)*r*.5)[:,None]+B[:,:,1]*(np.sin(t/paso*2*pi+f)*r*.5)[:,None],r*.62,m),c) for f,c in((0,c1),(pi,c2))]
# ------------------------------------------------ cabeza: respaldo orejero
CZ=.165;FC=lambda x,z,o=0.:E(x,-.070+.55*x*x+.35*z*z-o,CZ-.008+z)
def cara(col):
    TA=lib.TA;CFG['O']=CFG['O']+[0,-.006,-.026];cabk(KC);v=Vol(E(-.150,-.090,-.010),E(.150,.120,.330),.0034)
    v.mas(v.caja(E(0,.010,.150),(.112,.056,.128),.040));v.mas(v.ell(E(0,.008,.262),(.098,.054,.052)),.03);V,F=v.malla();pon('Respaldo',V,F,tono(nrm(V,F),V2,VE),'tela','head',imp=1.6)
    # cojin de la cara
    a,b=.092,.104;V,F=almohada(FC,a,b,8,72,.030,3.2,.022);He=.318;c0,k=CFG['cab'];O=CFG['O'];q=V-O;uv=np.stack([.5+q[:,0]/He,.360+(q[:,2]-CZ+.008)/He],1);W=(V-c0)*k+c0-[0,0,CFG['off']];TA.mete('cabeza',W,F,np.tile(hx('#f6977a'),(len(W),1)),'cara',TA.hw(W),uv=uv);TA.OB[-1]['fj']=True
    TA.caraw(piel='#f6977a',ojo=('#0f4a3a','#23a07a','#a8ffd8'),ew=TA.EW*1.0,eh=TA.EH*1.0,R=.080,ab=.68,baja=.78,inc=-.022,sinnariz=1,ceja='#a8661c',cg=.034,cy=.548,cx=.064,cl=.200,ct=-.006,ca=.034,casi=1.3,rubor=.40,rub='#ff5a4a',lb=0,bw=.115,by=.128,bs='sonrisa',boca1='#5a1820',pest=0,tinta='#2a1420',linea='#b0503c',pliegue='#c4604a',ojeras=1,arrugas=0)
    G=[vivo_(FC,a+.003,b+.003,.0062,OR,-.006,3.2,73)];pon('VivoC',*une(G),'tela','head',imp=JUSTO)
    p=FC(0,-.034,.030);G=[(*bola(p,(.0150,.0100,.0135),9,16),VE),(*aro(p+[0,-.002,0],FRONTAL,.0135,.0030,18,6),OR),(*bola(p+[0,-.0095,.0],(.0060,.0022,.0055),6,10),V3_)];pon('BotonN',*une(G),'coraza','head',imp=JUSTO)
    # bigote de cordon con borlas
    G=[]
    for s in(1,-1):
        P=spl([FC(s*.004,-.050,.034),FC(s*.022,-.045,.036),FC(s*.044,-.054,.032),FC(s*.062,-.066,.028),FC(s*.078,-.058,.030),FC(s*.080,-.044,.032),FC(s*.069,-.041,.034)],22);G+=tuerca(P,.0092,OR,OC,.018,7);G+=borla_(FC(s*.0785,-.075,.031),.026,.0068,OR,ON);G.append((*tub([FC(s*.078,-.060,.032),FC(s*.0785,-.072,.031)],.0026,5),ON))
    G.append((*bola(FC(0,-.051,.036),(.0100,.0080,.0090),7,11),ON));pon('Bigote',*une(G),'tela','head',imp=JUSTO)
    # gafas de media luna que se dejo alguien
    G=[]
    for s in(1,-1):
        c=FC(s*.047,-.010,.0375);R=np.stack([V3(1,0,0),V3(0,.12,1),V3(0,-1,.12)],1);P=[c+R[:,0]*cos(t)*.0275+R[:,1]*(sin(t)*.0230 if sin(t)<0 else 0) for t in np.linspace(-pi,0,17)];P=P+[P[0]];G.append((*tub(P,.0024,5),PL));G.append((*tub([P[8*0] if s<0 else P[16],FC(s*.092,.004,.012),E(s*.112,-.030,CZ+.002)],.0022,5),PL))
    G.append((*tub(spl([FC(-.0195,-.010,.0375),FC(0,-.004,.040),FC(.0195,-.010,.0375)],7),.0024,5),PL));pon('Gafas',*une(G),'metal','head',imp=JUSTO)
    # orejas del sillon
    for s,n in LA:
        def g(u,w,o=0.):   # u: de atras adelante; w: de abajo arriba
            z=.014+.250*w;pr=.040+.108*sin(pi*min(1,.18+w*.80))**.8;x=.105+.014*sin(pi*u)+.012*u;yy=.042-pr*u;gr=.0170*np.sqrt(max(.02,1-(2*w-1)**6))*np.sqrt(max(.03,1-max(0,(u-.72)/.28)**2));return E(s*(x+o*gr),yy-.004*o*0,z)
        ex=lambda V,k=1:np.tile([s*k,0,0],(len(V),1));U,Wd=np.linspace(0,1,13),np.linspace(0,1,17);A,Fa,_,_=m3(lambda u,w:g(u,w,1.),U,Wd,lambda V:ex(V));B,Fb,_,_=m3(lambda u,w:g(u,w,-1.),U,Wd,lambda V:ex(V,-1));G=[(A,Fa,tono(nrm(A,Fa),V2,VE)),(B,Fb,tono(nrm(B,Fb),C2,CO))];bd=[g(0,w) for w in np.linspace(0,1,14)]
        pf=[g(u,0) for u in np.linspace(0,1,7)]+[g(1,w) for w in np.linspace(0,1,17)[1:]]+[g(u,1) for u in np.linspace(1,0,7)[1:]];G.append((*tub(pf,.0088,8),VE));G.append((*tub([q+V3(s*.0085,-.001,0) for q in pf],.0036,6),OR));G.append((*tub([q+V3(-s*.0085,-.001,0) for q in pf],.0036,6),OR));pon('Oreja.'+n,*une(G),'tela','head',imp=JUSTO)
        T=[]
        for w in np.linspace(.10,.90,8): T.append((*bola(g(.10,w,1.)+V3(s*.002,0,0),(.0042,)*3,5,8),OC))
        for u,w in((.45,.30),(.50,.52),(.46,.74)): p=g(u,w,1.);T.append((*bola(p,(.0050,.0085,.0085),6,10),OR))
        pon('TachasO.'+n,*une(T),'metal','head',imp=JUSTO)
    # copete de madera tallada
    G=[];P=spl([E(-.112,.006,.262),E(-.086,.004,.298),E(-.040,.002,.312),E(0,0,.330),E(.040,.002,.312),E(.086,.004,.298),E(.112,.006,.262)],37);V,F=tub(P,lambda t:.0125+.0035*sin(pi*t),9,up=(0,1,0),forma=lambda q:(1.25,1.));G.append((V,F,tono(nrm(V,F),M2,MA)));G.append((*tub(P+[0,-.0145,.002],.0036,6),OR))
    for s in(1,-1): G+=[espiral_(E(s*.114,-.010,.258),(s*.25,-1,.1),.0200,.0062,1.7,M3,s,7),(*bola(E(s*.114,-.016,.258),(.0065,)*3,6,9),OC)]
    p=E(0,-.014,.330);G+=[h for i in range(7) for h in hoja_(p,V3(sin((i-3)*.42),-.12,cos((i-3)*.42)),(0,-1,.1),.044-.005*abs(i-3),.0095,M3,MA,.08,False,5)]+[(*bola(p+[0,-.006,0],(.0145,.0095,.0125),8,13),RO),(*aro(p+[0,-.003,0],FRONTAL,.0150,.0034,18,6),OC)];pon('Copete',*une(G),'cuero','head',imp=JUSTO)
def tapete(col):
    """tapete de ganchillo sobre el respaldo, como un flequillo"""
    f=lambda u,v,o=0.:(lambda x,t:E(x,(-.054-.010*min(1,t*3)+.55*x*x*.4-o) if t>.30 else (.062-.40*t-o*.0),(.300-.10*(t-.30)*1.0-.12*x*x*2 if t>.30 else .318-.10*x*x*3+.0) ))(-.080+.160*u,v)
    # lamina delantera: cae hasta las cejas con ondas
    g=lambda u,w,o=0.:(lambda x:E(x,-.054-.040*w**.7-o+.35*x*x,.306-2.0*x*x-(.044+.009*abs(sin(u*pi*6)))*w))(-.088+.176*u);cl=lambda i,j:CR if (i in(0,3,6) or (i+j)%2==0) else None
    V,F,C=mosaico(lambda u,w:g(u,w,.0030),42,7,cl,(0,-1,.1));V2_,F2,C2_=mosaico(lambda u,w:g(u,w,.0010),42,7,lambda i,j:None if cl(i,j) else CS,(0,-1,.1));G=[(V,F,C),(V2_,F2,C2_)]
    for i in range(6): u=(i+.5)/6;S=[g(u+k/12*.98,1.,.004) for k in np.linspace(-1,1,9)];G.append((*tub(S,.0030,5),CR));G.append((*bola(g(u,1.,.004)-[0,0,.007],(.0052,.0040,.0052),6,9),CO))
    h=lambda u,w:(lambda x:E(x,-.054+.127*w,.309-2.0*x*x+.012*sin(pi*w)))(-.088+.176*u);V,F,_,_=m3(h,np.linspace(0,1,15),np.linspace(0,1,7),lambda V:np.tile([0,0,1.],(len(V),1)));G.append((V,F,hx(CR)));k_=lambda u,w:(lambda x:E(x,.072+.006*w,.307-2.0*x*x-.090*w))(-.088+.176*u);G.append(mosaico(k_,30,7,lambda i,j:CR if (i in(0,3,6) or (i+j)%2==0) else CS,(0,1,0)))
    pon('Tapete',*une(G),'tela','head',imp=JUSTO)
# ------------------------------------------------ cuello, pecho de capitone y espalda
SEC=((1.0,.190,.112,.006,.090),(.78,.222,.150,-.006,.110),(.50,.226,.162,-.006,.110),(.22,.214,.158,0,.110),(0.,.196,.140,0,.100))
def torso(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;O=CFG['O'];v=Vol((-.36,y-.27,zc-.15),(.36,y+.25,z1+.13),.0056)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.060)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.06,y+.002,z1+.004),a+[-s*.024,0,.004]],[.066,.070]),.05)
    SUP,RAD=medidas_v(v,y,zc,L);V,F=v.malla();pon('Torso',V,F,tono(nrm(V,F),V2,VE),'tela',cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.055));H=cerca(TR,.055)
    p0=hue('neck01',0);P=[V3(0,p0[1]+.004,z1-.05),V3(0,p0[1]+.002,z1+.05),O+V3(0,.004,.066)];v2=Vol(np.min(P,0)-.13,np.max(P,0)+.12,.005);v2.mas(v2.tubo(P,[.092,.080,.064]));V,F=v2.malla();N=nrm(V,F);C=tono(N,C2,CO);pon('cenidoCuello',V,F,C,'tela','neck01')
    # rulo cervical
    c=V3(0,y+.004,z1+.058);R_=[(sin(a)*.112,-cos(a)*.108,.010*cos(a)) for a in np.linspace(0,2*pi,49)];V,F=tub([c+V3(*q) for q in R_],lambda t:.0390*(1+.05*abs(sin(t*pi*8))),12,cap=False);G=[(V,F,tono(nrm(V,F),C2,CO))]
    for i in range(8): a=2*pi*i/8;o=V3(sin(a),-cos(a),0);G.append((*tub([c+V3(sin(a)*.112,-cos(a)*.108,.010*cos(a))+(o*cos(q)+V3(0,0,1)*sin(q))*.0385 for q in np.linspace(0,2*pi,17)],.0040,6,cap=False),OR))
    pon('Rulo',*une(G),'tela',{'spine01':1.},imp=JUSTO)
    # capitone: rombos mullidos con boton hundido
    nu_,nv_=7,5;qa=1.20;A=lambda i,j:(-qa+2*qa*(i+(.5 if j%2 else 0))/nu_,.24+.70*j/nv_)
    def bulto(u,w): a,b=u*nu_,w*nv_;p=abs(sin(pi*(a+b*.5)))*abs(sin(pi*(a-b*.5)));return p**.55
    f=lambda u,w,o=0.:RAD(-qa+2*qa*u,zc+L*(.24+.70*w),.006+.030*bulto(u,w)*min(1,8*min(u,1-u)+.2)*min(1,8*min(w,1-w)+.2)+o);nU,nW=71,46;V,F,p,q=m3(f,np.linspace(0,1,nU),np.linspace(0,1,nW),fuera_((0,y,0)));bu=np.array([bulto(i/(nU-1),j/(nW-1)) for i,j in zip(p,q)]);C=mix(tono(nrm(V,F),V2,VE),hx(V3_),ss(.62,.92,bu)*.8);C=mix(C,hx('#0c342c'),ss(.26,.06,bu)*.7);pon('Capitone',V,F,C,'tela',H,imp=JUSTO);G=[]
    for j in range(1,nv_):
        for i in range(nu_+1):
            u=(i+(.5 if j%2 else 0))/nu_
            if .04<u<.96: G.append((*bola(f(u,j/nv_,.004),(.0110,.0080,.0110),7,11),OR));G.append((*bola(f(u,j/nv_,.0115),(.0050,.0030,.0050),5,8),OC))
    pon('Botones',*une(G),'metal',H,imp=JUSTO);pon('VivoP',*tub([f(0,w,.010) for w in np.linspace(0,1,14)]+[f(u,1.,.010) for u in np.linspace(0,1,25)[1:]]+[f(1.,w,.010) for w in np.linspace(1,0,14)[1:]]+[f(u,0.,.010) for u in np.linspace(1,0,25)[1:]],.0078,7,cap=False),OR,'tela',H,imp=JUSTO)
    # trasera: tablero tapizado con tachuelas, muelle suelto, parche y llave de la 204
    HS={'spine02':.75,'spine03':.25};c=V3(0,y+.170,zc+L*.52);fb=lambda x,z,o=0.:c+V3(-x,.026-.55*x*x+o,z);a,b=.205,.225;V,F=almohada(lambda x,z,o:fb(x,z,o),a,b,8,64,.022,4.,.05);G=[(V,F,tono(nrm(V,F),V2,VE)),vivo_(fb,a+.002,b+.002,.0095,MA,-.004,4.,65),vivo_(fb,a-.012,b-.012,.0040,OR,.014,4.,65)];pon('Trasera',*une(G),'tela',HS,imp=JUSTO);G=[]
    for q in np.linspace(0,2*pi,45)[:-1]: k=supel(q,a-.026,b-.026);G.append((*bola(fb(sin(q)*k,cos(q)*k,.0165),(.0062,.0045,.0062),5,8),OC))
    p=fb(-.085,-.080,.018);t=np.linspace(0,1,110);S=np.array([p+V3(cos(k*2*pi*5)*(.030-.010*k)+.05*k*k,.004+.120*k,sin(k*2*pi*5)*(.030-.010*k)+.06*k*k) for k in t]);G.append((*tub(S,.0050,6),PL));pon('Muelle',*une(G),'metal',HS,imp=JUSTO)
    G=[];pc=lambda dx,dz,o:fb(.090+dx,.090+dz,.020+o);R2_=[(-.045,-.038),(.045,-.043),(.041,.040),(-.043,.036)];G.append(calca_(pc,R2_,AZ,.002,4))
    for i in range(4):
        a_,b_=np.array(R2_[i]),np.array(R2_[(i+1)%4])
        for k in np.linspace(.12,.88,5): q=a_+(b_-a_)*k;n_=nor(np.r_[b_-a_,0])[:2];n_=np.array([n_[1],-n_[0]]);G.append((*tub([pc(*(q-n_*.007),.004),pc(*(q+n_*.007),.004)],.0022,4),CR))
    for dx in(-.018,.006,.028): G.append((*tub([pc(dx,-.038,.0035),pc(dx,.036,.0035)],.0022,4),'#9cc8f0'))
    pon('Parche',*une(G),'tela',HS,imp=JUSTO)
def cojin(col):
    """cojin de asiento por barriga, con tesoros colados"""
    y,zc,L=medidas();HC={'root':.45,'spine05':.55};c=V3(0,y-.040,zc+L*.045);v=Vol(c-[.31,.29,.15],c+[.31,.27,.15],.0062);v.mas(v.caja(c+[0,-.012,0],(.215,.172,.058),.046));v.mas(v.ell(c+[0,-.030,.010],(.200,.180,.092)),.04);V,F=v.malla();N=nrm(V,F);C=tono(N,C2,CO);C=mix(C,hx(C3),.45*ss(.3,.9,N[:,2])*(V[:,1]<y-.05));pon('Cojin',V,F,C,'tela',HC,imp=1.8);G=[]
    for dz in(.052,-.052): S=[];[S.append(corte(v,c+V3(sin(q)*.34,-cos(q)*.32,dz),c+V3(0,0,dz))) for q in np.linspace(0,2*pi,57)];G.append((*tub(S,.0072,7,cap=False),OR))
    for x in(-.075,.075): p=corte(v,c+V3(x,-.34,.004),c+V3(x,0,.004));G+=[(*bola(p,(.0125,.0085,.0125),7,12),VE),(*aro(p,FRONTAL,.0125,.0030,16,5),OR)]
    pon('VivoB',*une(G),'tela',HC,imp=JUSTO);G=[]
    # monedas, mando y un calcetin
    e=lambda q,dz,o=0.:(lambda p,d:p+d*o)(corte(v,c+V3(sin(q)*.34,-cos(q)*.32,dz),c+V3(0,0,dz)),V3(sin(q),-cos(q),0))
    for q,dz,inc in((-.42,.066,20),(-.26,.070,-15),(.62,.064,35)): p=e(q,dz,.004);d=nor(V3(sin(q),-cos(q),.55));R=base(d)@rot(inc,0,0);G+=[torno(p,[(0,-.0030),(.0205,-.0030),(.0205,.0030),(.0165,.0036),(0,.0030)],R,20,cols=[ON,OR,OC,OR,OR])]
    q=.22;p=e(q,.070,.006);d=nor(V3(.45,-.35,.80));x=nor(np.cross(d,(0,-1,0)));R=np.stack([x,d,np.cross(x,d)],1);R=R if R[1,2]<0 else np.stack([-x,d,-np.cross(x,d)],1);v3=Vol(p-.09,p+.09,.0042);v3.mas(v3.caja(p+d*.022,(.0190,.055,.0100),.007,R));V,F=v3.malla();G.append((V,F,hx('#2c2838')))
    for i in range(3):
        for j in range(3): G.append((*bola(p+d*(.012+.017*j)+R[:,0]*(i-1)*.0105+R[:,2]*.0105,(.0036,.0036,.0028),5,8,R),[RO if j==2 and i==0 else PL,PL,PL][i]))
    pon('Tesoros',*une(G),'coraza',HC,imp=JUSTO)
    # faldon de fleco dorado
    G=[];n=54;fl=lambda q,dz:V3(sin(q)*.214,y-.010-cos(q)*.186,zc-.030+dz);W,iw=tr([0,.35,.65,1.],1);V,F,_,k=m3(lambda u,w:fl(2*pi*u,.030-.034*w)+V3(sin(2*pi*u),-cos(2*pi*u),0)*.004*sin(pi*w),np.linspace(0,1,49),W,fuera_((0,y,0)));G.append((V,F,np.array([hx(x) for x in(OR,VE,OR)])[np.array(iw)[k]]))
    for i in range(n): q=2*pi*i/n;o=V3(sin(q),-cos(q),0);p=fl(q,-.004);G.append((*tub([p,p+o*.006-[0,0,.032],p+o*.010-[0,0,.074]],[.0078,.0082,.0066],6),[OR,OC,ON][i%3 if i%3<2 else 2]))
    pon('Fleco',*une(G),'tela',{'root':.8,'spine05':.2},imp=JUSTO)
    p=V3(-.205,y-.105,zc-.030);W=cadena('llav','root',[p,p-[.01,.01,.06],p-[.012,.014,.13]],r=.03,g=8,k=13,kf=.6,d=.88,c=70);G=[(*tub([p,p-[.010,.010,.050]],.0032,5),PL),(*aro(p-[.010,.012,.062],FRONTAL,.0130,.0032,16,5),PL)];k=p-[.012,.016,.105];G+=lamina([(-.020,-.034),(.020,-.034),(.024,.014),(0,.034),(-.024,.014)],k,FRONTAL,.0048,RO,OR,.0020);G+=[(*tub([k+V3(x,-.007,-.018),k+V3(x,-.007,.004)],.0022,4),CR) for x in(-.010,0,.010)];pon('Llave204',*une(G),'coraza',W,imp=JUSTO)
# ------------------------------------------------ brazos: hombrera, muelle y reposabrazos
def brazos(col):
    y,zc,L=medidas()
    for s,n in LA:
        a,b,w,U=ejes(n);e=nor(b-a);d=nor(w-b);Bz=base(e);By=base(d);La=np.linalg.norm(b-a);Lf=np.linalg.norm(w-b)
        v=Vol(a-.16,a+.18,.0050);v.mas(v.ell(a+e*.030,(.090,.086,.090),np.stack([Bz[:,0],Bz[:,1],Bz[:,2]],1)));V,F=v.malla();G=[];pon('Hombro.'+n,V,F,tono(nrm(V,F),V2,VE),'tela',{'upperarm01.'+n:.7,'shoulder01.'+n:.3},imp=1.3)
        for q in np.linspace(0,2*pi,9)[:-1]: G.append((*tub([a+e*.030+(Bz[:,0]*cos(q)+Bz[:,1]*sin(q))*(.089*sin(t))+e*.091*cos(t) for t in np.linspace(.25,1.75,9)],.0042,5),V4))
        G+=[(*aro(a+e*.098,Bz,.0600,.0095,26,7),OR),(*bola(a+e*.030+nor(V3(s*.5,-.2,1))*.090,(.0125,)*3,7,11),OR)];pon('VivoH.'+n,*une(G),'tela',{'upperarm01.'+n:.7,'shoulder01.'+n:.3},imp=JUSTO)
        # muelle del brazo alrededor de un alma de tela
        P=[a+e*.06,a+(b-a)*.6,b,b+d*.06];V,F=tub(spl(P,12),.0400,12);pon('Alma.'+n,V,F,tono(nrm(V,F),C2,CO),'tela',cerca(U,.04),imp=JUSTO);m=5.;t=np.linspace(0,1,int(m*18));S=np.array([a+e*(.108+(La-.128)*k)+(Bz[:,0]*cos(2*pi*m*k)+Bz[:,1]*sin(2*pi*m*k))*.0565 for k in t]);pon('MuelleB.'+n,*tub(S,.0088,7),PL,'metal',cerca(U[:3],.03),imp=JUSTO)
        # reposabrazos: rulo tapizado con voluta tallada delante
        up=nor(V3(0,0,1)-d*d[2]);X=nor(np.cross(d,up));f=lambda u,k,o=0.:(lambda q:b+d*Lf*(-.12+1.02*k)+(X*cos(q)*.0730+up*(sin(q)*.0680+.006))*(1+.04*sin(pi*k))+(X*cos(q)+up*sin(q))*o)(2*pi*u);W,iw=tr([0,.06,.12,.90,.96,1.],[1,1,6,1,1]);V,F,_,k_=m3(f,np.linspace(0,1,33),W,lambda V:V-(b+d*((V-b)@d)[:,None]));G=[(V,F,np.array([hx(c) for c in(OR,VE,VE,VE,OR)])[np.array(iw)[k_]])];c0=b+d*Lf*(-.12);G.append(torno(c0,[(0,.022),(.030,.020),(.060,.010),(.071,-.004)],base(-d),28,cols=[V2,V2,VE,VE]))
        for q in np.linspace(0,2*pi,7)[:-1]: G.append((*tub([f(q/(2*pi),k,.0015) for k in np.linspace(.12,.90,7)],.0036,5),V4))
        pon('Reposa.'+n,*une(G),'tela',{U[2]:.4,U[3]:.6},imp=JUSTO);c1=b+d*Lf*.905;Rv=np.stack([X,up,d],1);G=[torno(c1,[(.070,-.012),(.076,-.004),(.076,.008),(.066,.016),(.044,.016),(.040,.012)],Rv if np.linalg.det(Rv)>0 else np.stack([-X,up,d],1),30,cols=[M2,MA,M3,MA,M2,M2])]
        for q in np.linspace(0,2*pi,13)[:-1]: G.append((*bola(c1+(X*cos(q)+up*sin(q))*.0595+d*.016,(.0065,)*3,5,8),OC))
        G+=[(*aro(c1+d*.012,base(d),.0440,.0075,26,7),M3)];pon('Voluta.'+n,*une(G),'cuero',{U[3]:.8,'wrist.'+n:.2},imp=JUSTO)
        DE=mano(n,.0205,lambda V,N:tono(N,C2,CO),'tela',(.0410,.0335),h=.0033);G=[]
        for k,D in enumerate(DE): pass
        k3=DE[2][0];k2=DE[1][0];k5=DE[4][0];dd=nor(k3-w);kk=nor((k5-k2)-dd*((k5-k2)@dd));nn=nor(np.cross(dd,kk));nn=nn if nn@(DE[2][3]-DE[2][0])<0 else -nn;p=w*.45+k3*.55+nn*.0335;G+=[(*bola(p,(.0135,.0135,.0070),7,12,base(nn)),VE),(*aro(p,base(nn),.0135,.0034,18,6),OR)]+[(*tub([p+(kk*cos(q)+dd*sin(q))*.017+nn*.001,p+(kk*cos(q)+dd*sin(q))*.034-nn*.005],[.0032,.0008],5),C2) for q in np.arange(4)*pi/2+.78];pon('BotonM.'+n,*une(G),'tela','wrist.'+n,imp=JUSTO)
# ------------------------------------------------ piernas: calzon tapizado, balaustre y garra con ruedas
def piernas(col):
    y,zc,L=medidas();pantalon(pal(VE,VE,VE,VE,VE),[.100,.104,.096],.42,lambda V,N,C:tono(N,V2,VE),'tela',0.,40,.075,n='Pelvis')
    for s,n in LA:
        h,k,t,U=ejesp(n);P=spl([h+[0,0,.0],h+(k-h)*.4+[s*.004,0,0],h+(k-h)*.80+[s*.004,0,0]],30)
        def f(u,v_,o=0.): q=2*pi*u;x_=np.clip(v_,0,1)*29;i=min(28,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(v_,[0,.25,.75,.94,1.],[.098,.118,.116,.098,.084])*(1+.035*abs(cos(q*4)))+o;return V3(c[0]+s*cos(q)*r,c[1]+sin(q)*r,c[2])
        V,F,p,q=m3(f,np.linspace(0,1,49),np.linspace(0,1,12),fuera_((P[15][0],P[15][1],0)));N=nrm(V,F);C=tono(N,V2,VE);G=[(V,F,C),*[(*tub([f(j/8,w_,.002) for w_ in np.linspace(.04,.94,9)],.0040,5),V4) for j in range(8)],(*tub([f(u,.985,.004) for u in np.linspace(0,1,37)],.0110,8,cap=False),OR)]
        for i in range(22): q=2*pi*i/22;p=f(q/(2*pi),1.,.004);o=nor((p-P[-1])*[1,1,0]);G.append((*tub([p,p+o*.004-[0,0,.022],p+o*.005-[0,0,.044]],[.0074,.0074,.0058],5),[OR,OC,ON][i%3]))
        pon('Calzon.'+n,*une(G),'tela',cerca(U[:2],.05),imp=JUSTO)
        for q,v_ in((-1.57,.42),(-.9,.62),(-2.24,.62)): p=f(q/(2*pi)%1.,v_,.004);pon('BotonC%d.%s'%(int(v_*100+q*10),n),*une([(*bola(p,(.0115,.0085,.0115),7,11),OR)]),'metal',U[0],imp=JUSTO)
        # balaustre torneado, partido en rodilla
        d1=nor(k-h);d2=nor(t-k);z=h+(k-h)*.74;l1=np.linalg.norm(k-z);l2=np.linalg.norm(t-k);G=[torno(z,[(.050,0),(.052,l1*.25),(.044,l1*.40),(.040,l1*.55),(.050,l1*.72),(.052,l1*.90)],base(d1),24,cols=[M2,MA,MA,M2,M3,MA])];V,F=bola(k,(.058,.058,.056),12,20);G.append((V,F,tono(nrm(V,F),M2,M3)));G.append((*aro(k,base(d1),.0565,.0075,26,7),OR));pon('Rodilla.'+n,*une(G),'cuero',{U[1]:.55,U[2]:.45},imp=JUSTO)
        pr=[(.046,.030),(.054,.075),(.054,.10),(.040,.125),(.038,.145),(.050,.165),(.050,.180),(.036,.200)];e_=l2/.40;pf=[(r,h_*e_) for r,h_ in pr]+[(.047,.245*e_),(.060,.300*e_),(.056,.335*e_),(.040,.362*e_),(.036,.385*e_)];G=[torno(k,pf,base(d2),28,cols=[M2,MA,M3,M2,M2,OR,OC,M2,MA,M3,MA,M2,M2])];
        for q in np.linspace(0,2*pi,9)[:-1]:
            B=base(d2);S=[k+d2*h_*e_+(B[:,0]*cos(q)+B[:,1]*sin(q))*(r+.0015) for r,h_ in((.041,.215),(.0485,.250),(.0605,.298),(.0565,.334))];G.append((*tub(spl(S,7),[.0020,.0050,.0062,.0062,.0060,.0048,.0020],5),M3))
        pon('Balaustre.'+n,*une(G),'cuero',{U[2]:.5,U[3]:.5},imp=JUSTO)
        pata(n,s,pal(M2,M2,MA,M3,M3),dedos_=((-.046,-.128,.0245),(-.016,-.150,.0265),(.017,-.150,.0265),(.047,-.126,.0245)),ancho=1.05,talon=.040,mat='cuero',fc=lambda V,N,C:tono(N,M2,MA),garra=None,cana=.03);f0=hue('foot.'+n,0);q=f0*[1,0,0]+[0,f0[1]+.019,0];G=[(*tub([q+[s*.004+x_*1.05,y_-.018,.034],q+[s*.004+x_*1.08,y_-.036,.030],q+[s*.004+x_*1.10,y_-.046,.012]],[.0098,.0076,.0008],8),OR) for x_,y_ in((-.046,-.128),(-.016,-.150),(.017,-.150),(.047,-.126))];pon('Garras.'+n,*une(G),'metal','foot.'+n,imp=JUSTO)
        # ruedas de laton a los lados del talon
        G=[(*aro(t-[0,0,.004],base(d2),.0440,.0085,24,7),OR)]
        for sx in(1,-1): c=q+V3(s*.004+sx*.062,.030,.036);R=base(V3(sx,0,0));G+=[torno(c,[(0,-.012),(.034,-.012),(.037,-.006),(.037,.006),(.034,.012),(.022,.012),(.019,.008),(.010,.008),(.009,.014),(0,.015)],R,24,cols=[NE,NE,'#3a3444','#3a3444',NE,OR,ON,OR,OC,OC]),(*tub([c-[sx*.004,0,0],q+[s*.004+sx*.030,.020,.060]],.0085,7),ON)]
        pon('Ruedas.'+n,*une(G),'metal','foot.'+n,imp=JUSTO)
PARTES=[cara,tapete,torso,cojin,brazos,piernas]
