from kit import *
import lib
# Kuku, el Novicio, desde cero: once anos barriendo las mil gradas del templo. Flaco, cabezon y despeinado por el viento, con hojas y un gorrion en el pelo,
# sombrerazo de paja colgado a la espalda con una hoja pintada, escoba gigante en bandolera, tunica verde heredada que le queda grande y recogedor al cinto.
BASE=dict(g='m',piel='#f4c092',piel2='#cc8a60',mus=.30,peso=.14,pier=-.60,hom=-.25,cint=.10,H=.312,mano=.60,carisma=dict(cab=1.74,baja=.040,pecho=[1.0,1.0],tripa=[1.0,1.0],cadera=[1.0,1.0],brazo=1.0,mano=1.34,pierna=1.0,pie=1.30))
TOPE=60000
TRIS=dict(cenidoCuello=900,Cara=7600,Ojo=2016,Brillo=140,ParpadoA=500,ParpadoB=300,Dientes=640,Torso=1800,Pecho=700,Brazo=900,Mano=1300,Pie=1600,Pelvis=600,PiernaB=600,Gorrion=900,Recogedor=500)
PA,PB='#e0a070','#f8c898';PEL=['#3a2018','#4c2c20','#61392a','#7a4a34'];PJ,PJ2,PJ3='#e8bc5c','#c8943c','#8a5c24';VE,V2,V3_='#f28a22','#b8441c','#ffb454';CR,C2='#fff2d8','#e0cba4';RO,R2,R3='#c22c28','#8c1c22','#ec5a44';OR='#f6b52e';MA,M2='#8a5a34','#5c3820';LA=((1,'L'),(-1,'R'))
EY=(.0410,-.0800,.1290)
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def tl(t): return sin(pi*(.03+.94*t))
def bz(x): return .0660+.0110*(np.abs(x)/.030)**1.8
def hoja5(k):
    L=[]
    for sg in(1,-1):
        for i in(range(9) if sg>0 else range(8,-1,-1)):
            t=i/8;w=.56*sin(pi*t**.80)**.85*(1 if i%2 else .84);L.append((sg*w*k,(1-2*t+(.10 if i%2 else 0))*k))
    return L[:-1]
KC=1.36
def cara(col):
    """cabeza de nino del taller (proporcion normal) con los ojos dibujados del juego"""
    TA=lib.TA;cabk(KC);n0=len(TA.OB);CA=TA.CA_;v0=CA.WX,CA.YF;CA.WX=[.082,.168,.244,.304,.346,.370,.380,.382,.374,.346,.296,.216,.119,0];CA.YF=[.262,.303,.318,.322,.334,.344,.346,.354,.346,.310,.254,.178,.095,0];TA.cabeza(mand=1.,menton=1.,moflete=1.02,nariz=.62,narizx=.95,labio=.55,ancho=1.03,oreja_g=1.22,na=64,nu=60);CA.WX,CA.YF=v0;q=TA.OB[n0];q['uv'][q['V'][:,1]>TA.O[1]+.05,1]=.997;c0,k=CFG['cab'];c0=c0-[0,0,CFG['off']]
    for o in TA.OB[n0:]: o['V']=(o['V']-c0)*[k,k,k*.93]+c0;o['fj']=True
    TA.caraw(**{**TA.HOMBRE,**dict(ojo=('#3a1c0c','#8a4c20','#e0a050'),ew=TA.EW*.96,eh=TA.EH*.96,R=.075,ab=.92,ceja='#4a3020',cg=.0165,cy=.528,ct=.004,ca=.034,cl=.190,cx=.070,bs='sonrisa',bw=.118,by=.146,lb=0,pest=0,rubor=.30,rub='#ff8468',pecas=4,nariz='#b0603c',narizd=.85,linea='#a86a48',pliegue='#c08058',tinta='#3a2018',boca1='#7a3430')})
def pelo(col):
    """rapado: solo el nido del gorrion y alguna hoja que se le ha posado"""
    G=[]
    def hoja(p,d,k,c1,g):
        d=nor(V3(*d));x_=nor(np.cross((0,0,1),d));R_=np.stack([x_,np.cross(d,x_),d],1)@rot(0,0,g);G.extend(lamina(hoja5(k),p,R_,.0014,c1));G.append((*tub([p+R_[:,1]*k*.9+d*.003,p+d*.004,p-R_[:,1]*k*1.35],.0016,5),'#8a2c18'))
    SB=lambda a,u,f:E(*(lib.TA.sobre(a,u,f)*[1,1,.93]+[0,0,.0014]));hoja(SB(38,.93,.03),(.45,-.40,.80),.036,'#e2502c',35);hoja(SB(-112,.76,.03),(-.93,.15,.35),.030,OR,-50)
    pon('HojasPelo',*une(G),'tela','head',imp=JUSTO);a=E(-.006,.012,lib.TA.HC*.93+.013);X=lambda x,y,z:a+V3(x,y,z);v=Vol(a-.066,a+.066,.0030);v.mas(v.ell(a,(.0245,.0310,.0235)));v.mas(v.ell(X(0,-.022,.024),(.0190,.0190,.0180)),.008);v.mas(v.tubo([X(0,.024,.002),X(0,.058,.016)],[.012,.0070]),.008);V,F=v.malla();q=V-a;C=tono(nrm(V,F),'#7a4a2c','#b87c48');C[(q[:,1]<-.004)&(q[:,2]<.016)]=hx('#f8e8cc');pon('Gorrion',V,F,C,'pelo','head');G=[(*tub([X(0,-.038,.023),X(0,-.053,.019)],[.0068,.0006],7),OR)]
    for s in(1,-1): G+=[(*bola(X(s*.0138,-.0312,.0275),(.0040,)*3,6,9),'#14100f'),(*bola(X(s*.0150,-.0345,.0292),(.0013,)*3,4,6),'#ffffff'),(*bola(X(s*.0225,.007,.002),(.0070,.0230,.0145),7,12,rot(0,-14,0)),'#6a3e24'),(*bola(X(s*.0250,.014,.000),(.0058,.0138,.0058),6,9,rot(0,-14,0)),'#f8e8cc')]
    r=rs(6)
    for j in range(3):
        for i in range(11): t=2*pi*i/11+j*.3;ra=.030+.006*j;G.append((*tub(spl([X(ra*cos(t),ra*sin(t),-.020+.007*j),X((ra+.006)*cos(t+.45),(ra+.006)*sin(t+.45),-.018+.007*j+.006*r.rand()),X(ra*cos(t+1.0),ra*sin(t+1.0),-.020+.007*j)],5),.0036,4),[PJ,PJ2,PJ3][(i+j)%3]))
    pon('GorrionD',*une(G),'coraza','head',imp=JUSTO)
# ------------------------------------------------ cuerpo
def torso(col):
    y,zc,L=medidas();z1=zc+L;aw=abs(hue('upperarm01.L',0)[0]);v=Vol((-.26,y-.20,zc-.14),(.26,y+.18,z1+.12),.0048);Z=lambda h:zc+L*h
    for h,a,b,d,g in((1.00,.112,.070,.002,.062),(.82,.126,.086,0,.085),(.55,.118,.088,-.002,.090),(.28,.122,.096,-.006,.090),(.08,.124,.094,0,.080)): v.mas(v.ell((0,y+d,Z(h)),(a,b,g)),.06)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.04,y,z1+.006),a+[0,0,.002]],[.048,.050]),.05)
    V,F=v.malla();N=nrm(V,F);global SUP;SUP=superf(v,y,zc,L);t=(V[:,2]-zc)/L;ax=np.abs(V[:,0]);piel=((V[:,1]<y-.01)&(ax<.004+.175*np.clip(t-.70,0,1))&(t>.70))|((V[:,2]>z1+.026)&(ax<.066));C=tono(N,'#cf6414',VE);C[piel]=tono(N,PA,PB)[piel];H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05);V=V+N*(.010*~piel)[:,None];lados(V,F,piel,'Pecho','Torso',C,'piel','tela',H,PB,VE);cuello(.0480,.0430,PA,PB,nuez=0,musc=.7,trap=.058)
    ex=lambda V:np.tile([0,-1.,0],(len(V),1));G=[]
    for s,h0,o in((-1,.18,.0),(1,.05,.006)):   # tunica cruzada: vuelta crema y ribete rojo
        cx=lambda u:s*(.072-(.072+.080)*u**1.15 if s>0 else .072-(.072+.030)*u**1.15);f=lambda u,w:SUP(cx(u)+s*.034*w*(1-.2*u),1.10-(1.10-h0)*u,.0150+o+.005*sin(pi*w));W,iw=tr([0,.70,.80,1.],[2,1,1]);Vv,Ff,p,q=m3(f,np.linspace(0,1,18),W,ex);G.append((Vv,Ff,np.array([hx(c) for c in(CR,RO,V2)])[np.array(iw)[q]]))
    pon('Solapa',*une(G),'tela',H,imp=JUSTO);G=[];n=17
    for i in range(n):
        t=(i/(n-1)-.5)*2;p=SUP(t*.070,1.12-.50*(1-abs(t)**2.0),.030);k_=.0118+.0026*(1-abs(t));G.append((*bola(p,(.0175 if i==8 else k_,)*3,6,10),OR if i==8 else [MA,'#b07a44'][i%2]))
    pc=SUP(0,.62,.040);G.append((*tub([pc-[0,0,.014],pc-[0,0,.030]],.0045,5),RO));G.append((*tub([pc-[0,0,.028],pc-[0,.002,.066]],[.0060,.0105],7),RO))
    pon('Rosario',*une(G),'coraza',{'spine01':.55,'spine02':.45},imp=JUSTO)
def bordado(f,u,v,ku,kv,c,ce,G,g=.5,sep=.005,eje=None):
    """hoja bordada sobre una lamina f(u,v)"""
    P=[(a*cos(g)+b*sin(g),-a*sin(g)+b*cos(g)) for a,b in hoja5(1.)];k=len(P);h=.01;base_=lambda a,b:np.array(f(u+a*ku,v-b*kv));o=base_(0,0)-ce;o=nor(o*[1,1,0]) if eje is None else nor(o-eje*(o@eje));n_=nor(np.cross(base_(h,0)-base_(-h,0),base_(0,h)-base_(0,-h)));n_=n_*np.sign(n_@o);V=np.array([base_(a*t,b*t)+n_*sep for t in(.01,.5,1.) for a,b in P]);F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in(0,1) for j in range(k)];F=F if (nrm(V,F)@n_).mean()>0 else [q[::-1] for q in F];G.append((V,F,hx(c)));G.append((*tub([base_(sin(g)*t,cos(g)*t)+n_*(sep+.002) for t in(.8,.2,-.5,-1.35)],.0022,4),V2))
def hojas_m(f,G,a,e,s):
    for i in range(4): bordado(f,.02+.25*i,.62,.052,.16,[CR,'#ffd45a'][i%2],a,G,.5+i,.005,e)
def mangas(col):
    for s,n in LA:
        a,b,w,U=ejes(n);d=nor(w-b);e=nor(b-a);miembro('Brazo.'+n,[b+(a-b)*.25,b,b+(w-b)*.4,b+(w-b)*.75,w],[.036,.0355,.0365,.031,.0285],lambda V,N,t:tono(N,PA,PB),'piel',U,.05)
        P=spl([a+[-s*.022,0,.004],a+e*.02,a+(b-a)*.5,b+(w-b)*.12],40);B0=base(e)
        def f(u,t):
            x_=np.clip(t,0,1)*39;i=min(38,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(t,[0,.12,.5,.85,1.],[.047,.063,.074,.098,.118])*(1+.045*sin(2*pi*u*7)*t);q=2*pi*u;return c+B0[:,0]*cos(q)*r+B0[:,1]*sin(q)*r-V3(0,0,.012*t)
        W,iw=tr([0,.80,.86,1.],[6,1,1]);ex=lambda V:V-(a+e*((V-a)@e)[:,None]);V,F,p_,q_=m3(f,np.linspace(0,1,29),W,ex);G=[(V,F,np.array([hx(c) for c in(VE,CR,V2)])[np.array(iw)[q_]])];hojas_m(f,G,a,e,s);V,F,_,_=m3(f,np.linspace(0,1,19),[.35,.7,1.],ex,-.006);G.append((V,F,hx('#7c2a18')));pon('Manga.'+n,*une(G),'tela',cerca(U,.045),imp=JUSTO)
        # manga interior crema remangada
        G=[(*aro(b+(a-b)*.02+(w-b)*.03*j,base(nor(e*(1-j*.4)+d*j*.4)),.0400-.001*j,.0100,20,6),[CR,C2,CR][j]) for j in range(3)];pon('Remangue.'+n,*une(G),'tela',{U[1]:.5,U[2]:.5},imp=JUSTO)
        G=[];Lf=np.linalg.norm(w-b);BB=base(d);m=6
        for i in range(m):
            g_=lambda u,t:b+d*Lf*(.34+.58*(i+t*1.25)/m+.02*sin(2*pi*u+(i%2)*pi))+(BB[:,0]*cos(2*pi*u)+BB[:,1]*sin(2*pi*u))*(np.interp((i+t)/m,[0,1],[.0415,.0335])+.003*sin(pi*t)+.0018*(1-t));V,F,_,q_=m3(g_,np.linspace(0,1,13),[0,.5,1.],lambda V:V-(b+d*((V-b)@d)[:,None]));G.append((V,F,np.array([hx('#fffaf0'),hx('#fffaf0'),hx('#d8c8d8')])[q_]))
        pon('VendasB.'+n,*une(G),'tela',cerca(U[2:],.035),imp=JUSTO)
        G=[(*bola(w-d*.012+(base(d)[:,0]*cos(t)+base(d)[:,1]*sin(t))*.0345,(.0085,)*3,5,8),RO if i==0 else [MA,'#a8743c'][i%2]) for i,t in enumerate(np.linspace(0,2*pi,13)[:-1])]
        pon('Cuentas.'+n,*une(G),'coraza',{'lowerarm02.'+n:.6,'wrist.'+n:.4},imp=JUSTO);mano(n,.0128,lambda V,N:tono(N,PA,PB),'piel',(.0265,.0205),h=.0028)
def cintura(col):
    y,zc,L=medidas();z=zc+L*.16;rx,ry=.132,.102;G=[];ex=lambda V:(V-[0,y,0])*[1,1,0];HC={'root':.45,'spine05':.55}
    for k in range(3): f=lambda u,v:V3(sin(2*pi*u)*(rx+.008*sin(pi*v)),y-cos(2*pi*u)*(ry+.008*sin(pi*v)),z-.040+.026*k+.034*v+.008*(1 if k%2 else -1)*sin(2*pi*u));V,F,p_,q_=m3(f,np.linspace(0,1,33),[0,.5,1.],ex);G.append((V,F,np.array([hx(R2),hx(R3),hx(RO)])[q_]))
    kn=V3(.085,y-ry*.80,z);G.append((*bola(kn,(.026,.022,.028),9,14),RO));G+=lazo(kn+[.0,-.012,.002],np.stack([nor(V3(.80,-.55,.1)),V3(0,0,1),nor(V3(-.5,-.8,0))],1),.062,.036,R3,RO,R2,.62);pon('Faja',*une(G),'tela',HC,imp=JUSTO)
    for j,(sx,l) in enumerate(((.030,.50),(.075,.40))):   # puntas largas que vuelan
        f=lambda u,v:V3(kn[0]+sx*v+.02*j+(u-.5)*(.034+.034*v),kn[1]-.012-.020*v+.035*v*v*(1-j),kn[2]-.012-l*v);H=cads('vj%d'%j,'pelvis',f,[.5],4,c=80,r=.022,g=4,k=8);af=lambda V:np.tile([.3,-1.,0],(len(V),1));W,iw=tr([0,.80,.86,.92,1.],[7,1,1,1]);V,F,p_,q_=m3(f,np.linspace(0,1,5),W,af);S=[(V,F,np.array([hx(c) for c in(RO,CR,RO,CR)])[np.array(iw)[q_]])];V,F,_,_=m3(f,np.linspace(0,1,3),np.linspace(0,1,6),af,-.005);S.append((V,F,hx(R2)));pon('Punta%d'%j,*une(S),'tela',H,imp=JUSTO)
    # faldon de la tunica, largo y desigual
    def g(u,v): q=2*pi*u;w=(.003+.013*v)*sin(q*9);r=.040*min(1,v*4)**.7+.022*v;return V3(sin(q)*(rx+.004+r*1.15+w),y-cos(q)*(ry+.006+r+w),z-.020-(.225+.022*sin(q*2+.6)+.010*sin(q*5))*v)
    H=cads('fk','pelvis',g,[i/8 for i in range(8)],2,c=0,r=.022,k=34);W,iw=tr([0,.74,.80,.90,1.],[5,1,1,1]);V,F,p_,q_=m3(g,np.linspace(0,1,65),W,ex);G=[(V,F,np.array([hx(c) for c in(VE,CR,VE,V2)])[np.array(iw)[q_]])];V,F,_,_=m3(g,np.linspace(0,1,41),np.linspace(0,1,4),ex,-.006);G.append((V,F,hx('#7c2a18')))
    def parche(g,u0,u1,v0,v1,c,cp,sep=.005):
        V,F,_,_=m3(lambda a,b:g(u0+(u1-u0)*a,v0+(v1-v0)*b),np.linspace(0,1,6),np.linspace(0,1,4),ex_,sep);G.append((V,F,hx(c)));m=5
        for a0,b0,a1,b1 in[(i/m+.05,0,i/m+.15,0) for i in range(m)]+[(i/m+.05,1,i/m+.15,1) for i in range(m)]: A=[np.array(g(u0+(u1-u0)*a0,v0+(v1-v0)*(b0+d_)))for d_ in(-.12,.12)];o=nor((A[0]-ex_c)*[1,1,0]);G.append((*tub([A[0]+o*(sep+.003),A[1]+o*(sep+.004)],.0028,4),cp))
    ex_c=V3(0,y,0);ex_=ex
    for i in range(11): bordado(g,.045+i/11,.52+.08*(i%2),.036,.150,[CR,'#ffd45a',CR][i%3],ex_c,G,.4+i*1.1)
    parche(g,.862,.932,.10,.40,'#a8441c',CR);pon('Faldon',*une(G),'tela',H,imp=JUSTO)
    # recogedor de madera y campanilla al cinto
    c=V3(-(rx+.036),y-.030,z-.115);R=np.stack([nor(V3(-.25,-.97,0)),V3(0,0,1),nor(V3(-.97,.25,0))],1);G=lamina([(-.050,.030),(.050,.030),(.066,-.058),(-.066,-.058)],c,R,.0050,'#b07a44')
    for q in(1,-1): G.append((*tub([c+R[:,0]*q*.050+R[:,1]*.030+R[:,2]*.012,c+R[:,0]*q*.066-R[:,1]*.058+R[:,2]*.004],[.0135,.0060],7,forma=lambda a:(.5,1.2)),MA))
    G.append((*tub([c-R[:,0]*.052+R[:,1]*.030+R[:,2]*.012,c+R[:,0]*.052+R[:,1]*.030+R[:,2]*.012],.0140,8),MA));G.append((*tub([c+R[:,1]*.032,c+R[:,1]*.088],[.0085,.0075],8),M2));G.append((*aro(c+R[:,1]*.092,np.stack([R[:,1],R[:,2],R[:,0]],1),.0120,.0032,12,5),RO));pon('Recogedor',*une(G),'cuerno','root',imp=JUSTO)
    p=V3(-.060,y-ry-.030,z-.062);G=torno(p,[(.0,.020),(.010,.018),(.015,.004),(.021,-.012),(.022,-.016),(.017,-.017),(0,-.012)],None,16,cols=['#ffe08a',OR,OR,OR,'#a8641a','#a8641a','#5a3410']);pon('Campana',*une([G,(*bola(p-[0,0,.018],(.0055,)*3,5,8),'#a8641a'),(*tub([p+[0,0,.018],p+[.004,.010,.050]],.0030,5),RO)]),'metal','root',imp=JUSTO)
def espalda(col):
    """sombrerazo de paja y escoba gigante"""
    y,zc,L=medidas();c=V3(0,y+.150,zc+L*.60);d=nor(V3(.06,.965,.24));R=base(d,(0,0,-1));R=R if R[2,1]>0 else np.stack([-R[:,0],-R[:,1],R[:,2]],1);Ro=.318;H_=.150;hh=lambda r:H_*(1-r/Ro)**.92+.012*(r>Ro*.86)*0;B=[];rr=np.linspace(Ro,.030,11);TS=[PJ,'#f2cc74',PJ,PJ2]
    for i in range(10): r0,r1=rr[i],rr[i+1];B.append((r0,hh(r0)+.0065,r1,hh(r1)+.0020,TS[i%4]));B.append((r1,hh(r1)+.0020,r1-.0005,hh(r1)+.0065,PJ3))
    B+=[(.030,H_*.93,.024,H_*1.05,RO),(.024,H_*1.05,.001,H_*1.12,R3)];G=tiras_t(c,R,B,44);n=44   # por dentro
    A=np.linspace(0,2*pi,n,endpoint=False);Vi=np.array([c+R[:,2]*(hh(r)-.006)+(R[:,0]*cos(a)+R[:,1]*sin(a))*r for r in(Ro,Ro*.55,.02) for a in A]);Fi=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(2) for j in range(n)];Fi=Fi if (nrm(Vi,Fi)@d).mean()<0 else [q[::-1] for q in Fi];G.append((Vi,Fi,hx('#9a6c30')));G.append((*tub([c+R[:,2]*hh(Ro)+(R[:,0]*cos(a)+R[:,1]*sin(a))*Ro for a in np.linspace(0,2*pi,49)],.0095,7,up=tuple(d),cap=False),PJ2))
    r_=rs(4)
    for i in range(26): a=2*pi*r_.rand();q=R[:,0]*cos(a)+R[:,1]*sin(a);p=c+q*Ro;G.append((*tub([p-q*.01,p+q*(.022+.022*r_.rand())+d*.014*(r_.rand()-.5)],[.0036,.0006],4),[PJ,PJ2][i%2]))
    HS={'spine02':.8,'spine03':.2};pon('Sombrero',*une(G),'tela',HS,imp=JUSTO);G=[]
    def cono(x,z,o): r=np.hypot(x,z);return c+R[:,0]*x+R[:,1]*z+R[:,2]*(hh(min(r,Ro))+o)
    def calca(poly,ox,oz,col_,o,m=5):
        P=np.array(poly);k=len(P);V=[cono(ox+a*t,oz+b*t,o) for t in np.linspace(.001,1,m) for a,b in P];F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(m-1) for j in range(k)];V=np.array(V);F=F if (nrm(V,F)@d).mean()>0 else [q[::-1] for q in F];G.append((V,F,hx(col_)))
    def fino(P,n_=3): P=np.array(P+[P[0]]);return [tuple(P[i]+(P[i+1]-P[i])*t/n_) for i in range(len(P)-1) for t in range(n_)]
    G0=[]
    for g_,k,c1,o_ in((0,.200,'#fff2d8',.0110),(0,.178,'#f08a2c',.0140)): calca([(a*cos(.5)+b*sin(.5),-a*sin(.5)+b*cos(.5)) for a,b in fino(hoja5(k),2)],0,0,c1,o_)
    rt=lambda a,b:cono(a*cos(.5)+b*sin(.5),-a*sin(.5)+b*cos(.5),.0165)
    G.append((*tub([rt(0,z_) for z_ in np.linspace(.160,-.250,14)],lambda t:.0040+.0030*t,6),R2))
    for z_ in(.090,.035,-.020,-.075):
        for sg in(1,-1): G.append((*tub([rt(sg*l*.075,z_+l*.050) for l in np.linspace(0,1,5)],lambda t:.0036*(1-.6*t),5),R2))
    pon('HojaSombrero',*une(G),'tela',HS,imp=JUSTO)
    # correa del sombrero por los hombros
    pon('Barboquejo',*une([(*tub(spl([(s*.078,y+.070,zc+L*1.02),(s*.084,y+.02,zc+L*1.15),(s*.088,y-.062,zc+L*1.04),SUP(s*.096,.80,.018),(s*.128,y-.02,zc+L*.56),c+R[:,0]*-s*0+V3(s*.13,-.02,-.10)],24),.0085,6,forma=lambda q:(.6,1.2)),M2) for s in(1,-1)]),'cuero',cerca(TR,.05),imp=JUSTO)
    # la escoba
    a0=c+V3(-.270,.185,-.500);a1=c+V3(.205,.150,.330);e=nor(a1-a0);Lg=np.linalg.norm(a1-a0);P=[a0+e*Lg*t for t in np.linspace(0,1,14)];V,F=tub(P,[.0150+.0020*(i%3==0) for i in range(14)],9);G=[(V,F,tono(nrm(V,F),M2,'#a8713e'))]
    for t in(.0,.32,.60): G.append((*aro(a0+e*Lg*t,base(e),.0165,.0052,14,5),M2 if t else RO))
    x=nor(np.cross(e,(0,1,0)));w=np.cross(e,x);r_=rs(8);S=[]
    for i in range(54):
        a=2.4*i;k=np.sqrt((i+.5)/54);o=x*cos(a)*1.5+w*sin(a)*.75;b=a1+o*.026*k-e*.055;q=nor(e+o*.40*k+V3(.06,0,-.02)*k);l=.255*(1-.16*k*k)*r_.uniform(.88,1.12);S.append((*tub(spl([b,b+e*.070+o*.010*k,b+e*.070+q*l*.55,b+e*.070+q*l+V3(.012,0,-.006)*(1+k)],7),lambda t:.0076*(1-.72*t),5),[PJ,PJ2,'#f2cc74',PJ3][i%4 if i%7 else 3]))
    pon('Cerdas',*une(S),'pelo',HS,imp=JUSTO)
    for t,c_ in((-.030,RO),(-.012,RO),(.012,CR),(.040,RO)): G.append((*tub([a1+e*t+(x*cos(a)*1.45+w*sin(a)*.80)*(.0345+.10*max(0,t)) for a in np.linspace(0,2*pi,21)],.0080,6,up=tuple(e),cap=False),c_))
    pon('Escoba',*une(G),'cuerno',HS,imp=JUSTO);G=[]
    # hojas prendidas en las cerdas
    for t,o,k,c_ in((.17,.05,.034,RO),(.22,-.07,.030,OR),(.12,-.02,.026,'#f08a2c')): p=a1+e*t+x*o+V3(0,.052,0);R_=np.stack([x,e,np.cross(x,e)],1);R_=R_ if R_[1,2]>0 else np.stack([-x,e,-np.cross(x,e)],1);G+=lamina(hoja5(k),p,R_@rot(0,0,o*500),.0014,c_)
    pon('HojasEscoba',*une(G),'tela',HS,imp=JUSTO)
def piernas(col):
    y,zc,L=medidas();pantalon(pal(CR,CR,CR,CR,CR),[.066,.060,.046],.40,lambda V,N,C:tono(N,'#cf6414',VE),'tela',0.,46,.056,n='Pelvis')
    for s,n in LA:
        h,k,t,U=ejesp(n);fin=k+(t-k)*.22;P=spl([h+[0,0,.02],h+(k-h)*.5+[s*.002,0,0],k+[s*.004,0,.01],fin],50);nu=31
        def f(u,v_): q=2*pi*u;x_=np.clip(v_,0,1)*49;i=min(48,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);r=np.interp(v_,[0,.08,.5,.88,1.],[.046,.060,.076,.088,.084])*(1+.045*sin(q*7)*v_);return V3(c[0]+s*cos(q)*r,c[1]+sin(q)*r,c[2])
        ex=lambda V:(V-[P[25][0],P[25][1],0])*[1,1,0];W,iw=tr([0,.86,1.],[8,1]);V,F,p_,q_=m3(f,np.linspace(0,1,nu),W,ex);G=[(V,F,np.array([hx(CR),hx(C2)])[np.array(iw)[q_]])]
        for j in range(2): G.append((*tub([np.array(f(u,.955+.045*j)) for u in np.linspace(0,1,25)],.0120,6,cap=False),[CR,C2][j]))
        if s<0:   # rodillera remendada
            V,F,_,_=m3(lambda a,b:f(-.33+.15*a,.52+.26*b),np.linspace(0,1,6),np.linspace(0,1,5),ex,.0045);G.append((V,F,hx('#f2a040')))
            for q in range(4):
                for b in(0,1): a_=.12+.25*q;A=[np.array(f(-.33+.15*a_,.52+.26*b+dd)) for dd in(-.03,.03)];o=nor((A[0]-[P[25][0],P[25][1],0])*[1,1,0]);G.append((*tub([A[0]+o*.007,A[1]+o*.008],.0028,4),RO))
        pon('Pantalon.'+n,*une(G),'tela',cerca(U,.05),imp=JUSTO);miembro('PiernaB.'+n,[k+(t-k)*.02,k+(t-k)*.35,k+(t-k)*.7,t+[0,0,-.02]],[.042,.0435,.0345,.031],lambda V,N,t_:tono(N,PA,PB),'piel',[U[2],U[3]],.05)
        a,b=k+(t-k)*.24,t+[0,0,.012];d=nor(b-a);Lp=np.linalg.norm(b-a);BB=base(d);G=[];m=7
        for i in range(m):
            g_=lambda u,w:a+d*Lp*((i+w*1.22)/m+.05*sin(2*pi*u+(i%2)*pi))+(BB[:,0]*cos(2*pi*u)+BB[:,1]*sin(2*pi*u))*(np.interp((i+w)/m,[0,.3,1],[.050,.051,.038])+.003*sin(pi*w)+.0018*(1-w));V,F,_,q_=m3(g_,np.linspace(0,1,14),[0,.5,1.],lambda V:V-(a+d*((V-a)@d)[:,None]));G.append((V,F,np.array([hx('#fffaf0'),hx('#fffaf0'),hx('#d8c8d8')])[q_]))
        for sg in(1,-1): G.append((*tub([a+d*Lp*x_+(BB[:,0]*cos(sg*x_*9)+BB[:,1]*sin(sg*x_*9))*np.interp(x_,[0,.3,1],[.056,.058,.045]) for x_ in np.linspace(.04,.94,26)],.0045,5),RO))
        pon('VendasP.'+n,*une(G),'tela',cerca([U[2],U[3]],.04),imp=JUSTO)
        pata(n,s,pal(PA,PA,PB,PB,PB),dedos_=((-.038,-.138,.0200),(-.010,-.146,.0145),(.012,-.142,.0138),(.031,-.132,.0130),(.048,-.118,.0122)),ancho=.84,talon=.033,mat='piel',fc=lambda V,N,C:tono(N,PA,PB),garra=None,cana=.03)
        for q in PIEZ:
            if q['n']=='Pie.'+n: q['V'][:,2]+=.026
        fo=hue('foot.'+n,0);x0,y0=fo[0]+s*.003,fo[1];A=np.linspace(0,2*pi,34);con=lambda e:np.array([(x0+.052*e*np.sign(sin(a))*abs(sin(a))**.85,y0-.056-cos(a)*.124*e) for a in A]);G=[]
        for j,z_ in enumerate((.008,.021)): G.append((*tub(np.c_[con(1.),np.full(34,z_)],.0085,6,cap=False),[PJ2,PJ][j]))
        for q in np.linspace(-.92,.92,12): m_=.052*np.sqrt(max(0,1-q*q));G.append((*tub([(x0-m_,y0-.056+.124*q,.016),(x0+m_,y0-.056+.124*q,.016)],.0125,6,forma=lambda a:(1,.8)),[PJ,PJ2][int(q*9)%2]))
        for sg in(1,-1): G.append((*tub(spl([(x0-s*.012,y0-.136,.036),(x0+sg*.026,y0-.094,.068),(x0+sg*.044,y0-.030,.050),(x0+sg*.034,y0+.030,.072)],12),.0066,6),RO))
        pon('Sandalia.'+n,*une(G),'tela','foot.'+n,imp=JUSTO);d=nor(t-k);G=[(*aro(t+d*(-.052+.030*j),base(nor(d+V3(.10*(1 if j%2 else -1),0,0))),.0365-.001*j,.0058,16,6),RO) for j in range(3)];pon('Cordon.'+n,*une(G),'tela',{U[3]:.7,'foot.'+n:.3},imp=JUSTO)
PARTES=[cara,pelo,torso,mangas,cintura,espalda,piernas]
