from kit import *
import lib
# Garza, la Duelista del Juncal, desde cero: cuello largo y mirada quieta. Antifaz negro que acaba en penachos, plumas de gala en el pecho, kimono con un hombro
# fuera, ala vendada, hakama que baja del indigo al blanco como la orilla de un rio, alas plegadas a modo de capa y katana de laca roja.
KC=1.30;SUBE=.150
BASE=dict(g='f',piel='#f4f6fb',piel2='#a8b4cc',mus=.42,peso=.05,pier=.85,hom=.05,cint=.55,H=.290,mano=.45,carisma=dict(cab=KC,baja=.0,pecho=[1.,1.],tripa=[1.,1.],cadera=[1.,1.],brazo=1.,mano=1.12,pierna=1.,pie=1.25))
TOPE=92000
TRIS=dict(cenidoCuello=1500,Cabeza=4600,Kimono=2000,Escote=1000,Brazo=1100,Mano=1200,Pelvis=600,PiernaB=800)
PA,PB='#b4bcd6','#ffffff';G1,G2,G3='#8d9cc0','#5f6f9c','#c6d0e6';NE,N2,N3='#171a30','#2b3052','#474e7c';AM,A2,A3='#f6b13c','#b8741a','#ffe092';RO,R2,R3='#e0402f','#8f1e22','#ff8064';AZ,Z2,Z3,Z4='#2b4a9c','#182c66','#5b8ad8','#bcd8f8';BL,B2='#fbf9f4','#d4d2e0';OR,ON,OC='#f2be44','#a06a1c','#ffeaa4';JU,J2='#a8b85a','#6c7c34'
GESTOS=lambda:dict(man=E(0,-.040,.140),par=E(0,-.06,.18))
def plum(p,d,N,l,w,c,c2=None,pt=None,curva=.12,m=6): return hoja_(p,d,N,l,w,c,c2,curva,True,m,pt)
PI=lambda t,L=.250:E(0,-.076-L*t*cos(.20),.158-L*t*sin(.20))
# ------------------------------------------------ cabeza
def cara(col):
    global VH;CFG['O']=CFG['O']+[0,-.024,SUBE];cabk(KC);O=CFG['O'];VH=v=Vol(E(-.110,-.150,.040),E(.110,.150,.275),.0028)
    v.mas(v.ell(E(0,.022,.178),(.066,.092,.062)));v.mas(v.ell(E(0,.030,.120),(.048,.056,.050)),.045);v.mas(v.ell(E(0,-.052,.158),(.042,.050,.034)),.028)
    for s in(1,-1): v.mas(v.ell(E(s*.036,-.034,.150),(.030,.044,.030)),.024);v.mas(v.tubo([E(s*.014,-.078,.200),E(s*.044,-.062,.212),E(s*.066,-.018,.206)],[.0075,.0115,.008]),.018)
    V,F=v.malla();N=nrm(V,F);q=V-O;x,y,z=q.T;ax=np.abs(x);C=tono(N,PA,PB);C=mix(C,tono(N,'#d8452c','#ff8a54'),ss(-.074,-.092,y)*ss(.205,.190,z)*ss(.120,.135,z));pon('Cabeza',V,F,C,'piel','head')
    ojos_dib(v,[(E(s*.0480,-.0560,.1700),(s*.66,-.74,.08),s) for s in(1,-1)],.0345,.248,lambda V,N:tono(N,PA,PB),caja=(1.10,.96),ojo=('#8a4a08','#f6b020','#fff2a0'),blanco='#fffbe8',ab=.66,baja=.66,inc=.052,R=.080,pest=1.5,sinceja=1,parpado='#d8452c',tinta='#121426',linea='#7a86ac',pliegue='#8a94b8')
    # antifaz: banda negra que nace en el ojo y se va hacia la nuca
    G=[]
    for s in(1,-1):
        G+=[pega(v,[E(s*.020,-.082,.196),E(s*.050,-.056,.2075),E(s*.066,-.010,.2085),E(s*.064,.050,.204),E(s*.034,.104,.194)],.0150,NE,18,.0020,2),pega(v,[E(s*.058,-.036,.150),E(s*.068,-.004,.164),E(s*.066,.044,.180)],.0065,NE,12,.0018,1)]
    pon('Antifaz',*une(G),'pelo','head',imp=JUSTO)
    # pico daga de dos piezas
    n=16;T=np.linspace(0,1,n);w=lambda t:np.interp(t,[0,.15,.6,1.],[.0275,.0225,.0135,.0020]);h=lambda t:np.interp(t,[0,.15,.6,1.],[.0260,.0190,.0110,.0015]);up=V3(0,-sin(.20),cos(.20))
    A=[-1.5708,-1.05,-1.0,-.36,-.31,.31,.36,1.0,1.05,1.5708];cu=[ON,ON,AM,AM,A3,A3,AM,AM,ON,ON]
    def media(sg,k,cols,x0=.0): 
        V=np.array([PI(t)+V3(sin(a)*(w(t)+x0),0,0)+up*sg*(cos(a)*h(t)*k+.0008) for t in T for a in A]);nu=len(A);F=[(i*nu+j,i*nu+j+1,(i+1)*nu+j+1,(i+1)*nu+j) for i in range(n-1) for j in range(nu-1)]+[(i*nu,(i+1)*nu,(i+1)*nu+nu-1,i*nu+nu-1) for i in range(n-1)];o=(V-np.repeat(np.array([PI(t)+up*sg*h(t)*.3 for t in T]),nu,0));Fa=F[:-(n-1)];Fa=Fa if (nrm(V,Fa)*o).sum(1).mean()>0 else [q[::-1] for q in Fa];Fb=F[-(n-1):];z=np.cross(V[Fb[0][1]]-V[Fb[0][0]],V[Fb[0][2]]-V[Fb[0][0]])@(up*sg);Fb=Fb if z<0 else [q[::-1] for q in Fb];C=np.tile(np.array([hx(c) for c in cols]),(n,1));C[np.repeat(T,nu)>.80]=hx(N2);return V,Fa+Fb,C
    pon('PicoA',*media(1,1.,cu),'coraza','head',imp=JUSTO);pon('PicoB',*media(-1,.62,[A2,A2,ON,ON,A2,A2,ON,ON,A2,A2]),'coraza','head',gesto=('man',1.),imp=JUSTO);pon('Narinas',*une([(*tub([PI(.13)+V3(s*.0165,0,0)+up*.0165,PI(.25)+V3(s*.0135,0,0)+up*.0130],lambda t:.0026*(1-.6*t),6),N2) for s in(1,-1)]),'coraza','head',imp=JUSTO)
    # barbilla de plumas finas
    G=[]
    for i in range(7): a=(i-3)*.30;G+=plum(E(sin(a)*.034,-.052+.012*abs(i-3),.112),V3(sin(a)*.4,-.15,-1),(0,-1,.1),.060-.005*abs(i-3),.0085,PB,G3,None,-.10,5)
    pon('Barba',*une(G),'pelo','head',imp=JUSTO)
def penacho(col):
    n0=E(0,.108,.204);G=[]
    for i in range(7): a=(i-3)*.30;G+=plum(E(sin(a)*.040,.040+.020*abs(i-3)*0,.236-.006*abs(i-3)),V3(sin(a)*.9,1,.36-.10*abs(i-3)),(0,-.2,1),.120-.012*abs(i-3),.0160,[NE,N2][i%2],N3,None,.12,7)
    pon('Cresta',*une(G),'pelo','head',imp=JUSTO);G=[(*bola(n0,(.0185,.0150,.0185),8,12),R2),(*aro(n0+[0,.010,0],rot(90,0,0),.0165,.0050,18,7),OR)];pon('AtaduraP',*une(G),'coraza','head',imp=JUSTO)
    for j,(dx,l,w_,c,pt) in enumerate(((-.075,.50,.017,NE,N3),(.075,.46,.017,NE,N3),(0,.58,.019,'#eef2fa',NE))):
        f=lambda u,v:n0+V3(dx*v**.8+(u-.5)*w_*(1.6*sin(pi*min(1,.12+v*.88))**.7+.05)*1.3,.020+.150*sin(v*1.9),.030*sin(v*3)-l*v*v**.35);cinta_('Penacho%d'%j,'pn%d'%j,'head',f,[0,.76,.84,1.],[c,c,pt] if j<2 else [c,OR,pt],V3(0,1,.2),5,5,k=6,g=3,mat='pelo')
    q=[n0+[.012,.012,-.004],n0+[.034,.020,-.050],n0+[.036,.020,-.110]];W=cadena('borl','head',q,r=.02,g=8,k=12,kf=.6,d=.88,c=80);p=q[-1];pon('Borla',*une([(*tub(q,.0030,5),RO),(*bola(p,(.0085,)*3,7,10),OR),*[(*tub([p-[0,0,.004],p+V3(sin(a)*.008,cos(a)*.008,-.046)],[.0040,.0032],5),[RO,R2][k%2]) for k,a in enumerate(np.linspace(0,2*pi,8)[:-1])]]),'tela',W,imp=JUSTO)
# ------------------------------------------------ tronco
SEC=((1.0,.118,.076,.004,.060),(.82,.130,.094,-.006,.085),(.58,.112,.086,-.002,.080),(.32,.104,.082,0,.085),(.06,.124,.100,0,.090))
def torso(col):
    global SUP,RAD;y,zc,L=medidas();z1=zc+L;O=CFG['O'];v=Vol((-.26,y-.20,zc-.13),(.26,y+.18,z1+.12),.0046)
    for h,a,b,d,g in SEC: v.mas(v.ell((0,y+d,zc+L*h),(a,b,g)),.055)
    for s,n in LA: a=hue('upperarm01.'+n,0);v.mas(v.tubo([(s*.04,y+.002,z1+.002),a+[-s*.028,0,.002]],[.044,.044]),.045)
    SUP,RAD=medidas_v(v,y,zc,L);V,F=v.malla();N=nrm(V,F);t=(V[:,2]-zc)/L;x=V[:,0];lim=np.interp(t,[.55,.72,1.02,1.2],[-.30,-.045,.020,.030]);cen=((t>.55)&(x<lim))|((V[:,2]>z1+.026)&(np.abs(x)<.066))|((V[:,1]<y-.01)&(t>.74)&(np.abs(x-.01)<.004+.17*np.clip(t-.74,0,1)));H=cerca(TR+['clavicle.L','clavicle.R','shoulder01.L','shoulder01.R'],.05);C=tono(N,Z2,AZ);C[cen]=tono(N,PA,PB)[cen];V=V+N*(.0095*~cen)[:,None];lados(V,F,cen,'Escote','Kimono',C,'pelo','tela',H,PB,AZ)
    # cuello largo en ese
    p0=hue('neck01',0);P=spl([V3(0,p0[1]+.016,z1-.05),V3(0,p0[1]+.002,z1+.045),V3(0,p0[1]-.010,(z1*.55+(O[2]+.12)*.45)),V3(0,O[1]+.020,O[2]+.030),O+V3(0,.030,.120)],18);v2=Vol(np.min(P,0)-.11,np.max(P,0)+.10,.0040);v2.mas(v2.tubo(P,np.interp(np.linspace(0,1,18),[0,.25,.6,1],[.066,.052,.0435,.052])));V,F=v2.malla();N=nrm(V,F);pon('cenidoCuello',V,F,tono(N,PA,PB),'piel','neck01');G=[]
    for j in range(5):   # motas alargadas por delante del cuello, como las garzas de verdad
        for s in(1,-1): q=P[6+2*j]+V3(s*(.010+.003*j),-.0435,0);a=corte(v2,q+[0,-.03,0],q+[0,.05,0]);G.append(pega(v2,[a+[0,0,.014],a,a-[0,0,.014]],.0042,NE,6,.0014,2)) if a is not None else None
    pon('Motas',*une(G),'pelo','neck01',imp=JUSTO)
    # vendas del pecho y del costado descubierto
    G=[];m=6
    for i in range(m):
        z0=.30+.082*i;f=lambda u,w:RAD(-2.75+3.35*u,zc+L*(z0+.092*w+.020*sin(u*5+i*2.1)),.0050+.0030*sin(pi*w)+.0014*(i%2));V,F,_,q=m3(f,np.linspace(0,1,27),[0,.5,1.],fuera_((0,y,0)));G.append((V,F,np.array([hx(BL),hx(BL),hx(B2)])[q]))
    pon('Vendas',*une(G),'tela',H,imp=JUSTO)
    # solapa cruzada con vuelta blanca y vivo rojo, y ribete del hombro caido
    G=[];ex=lambda V:np.tile([0,-1.,0],(len(V),1));cx=lambda u:.066-.180*u**1.05;f=lambda u,w:SUP(cx(u)+.050*w*(1-.2*u),1.09-.80*u,.0140+.006*sin(pi*w));W,iw=tr([0,.16,.34,.86,1.],[1,1,2,1]);V,F,_,q=m3(f,np.linspace(0,1,20),W,ex);G.append((V,F,np.array([hx(c) for c in(RO,BL,Z3,OR)])[np.array(iw)[q]]));S=[RAD(2*pi-1.05-(1.05)*k,zc+L*(.60+.42*k**.8),.0130) for k in np.linspace(0,1,9)];G.append(rollo(S,.0120,Z3,8,22));pon('Solapa',*une(G),'tela',H,imp=JUSTO)
    # plumas de gala: caen sobre el pecho
    G=[]
    for j,(n,r,z,l,w_) in enumerate(((13,.070,z1+.020,.150,.0145),(11,.060,z1+.050,.120,.0135))):
        for i in range(n): a=(i-(n-1)/2)*.40;o=V3(sin(a),-cos(a),0);k=max(0,cos(a*.62))**1.5;G+=plum(V3(0,y+.004,z)+o*r,o*(.62-.30*k)+V3(0,0,-1),o+V3(0,0,.35),l*(.62+1.0*k),w_,[PB,'#eef2fa'][i%2],G3,None,-.04,8)
    pon('Gala',*une(G),'pelo',{'spine01':.8,'spine02':.2},imp=JUSTO)
    # juncos bordados en el costado del kimono
    G=[]
    for q,h0,l,inc in((.62,.33,.30,.10),(.80,.31,.38,-.05),(.98,.33,.28,.08),(1.16,.31,.33,-.10)):
        S=[RAD(q+inc*k*k,zc+L*(h0+l*k),.0135) for k in np.linspace(0,1,7)];G.append((*tub(S,lambda t:.0030*(1-.5*t),4),JU));e=S[-1]-S[-2];G.append(rollo([S[-1],S[-1]+nor(e)*.030],.0062,ON,6,6));G+=hoja_(S[2],nor(S[3]-S[2])+V3(.25,0,0),nor((S[2]-[0,y,0])*[1,1,0]),.070,.0065,JU,J2,.0,False,5)
    pon('Juncos',*une(G),'tela',H,imp=JUSTO)
def brazos(col):
    for s,n in LA:
        a,b,w,U=ejes(n);e=nor(b-a);d=nor(w-b);Bz=base(e);By=base(d);Lf=np.linalg.norm(w-b);miembro('Brazo.'+n,[a+[-s*.030,.002,.004],a+[-s*.002,0,.002],a+(b-a)*.42,a+(b-a)*.75,b,b+(w-b)*.35,w],[.042,.050,.045,.039,.035,.036,.027],lambda V,N,t:tono(N,PA,PB),'pelo',U,.05,h=.0040);at=nor(V3(0,1,-.45));G=[];K=[]
        if s<0:   # ala descubierta
            for j,(tt,rr) in enumerate(((.02,.050),(.28,.047),(.54,.041),(.80,.037))):
                for i in range(10): q=2*pi*(i+.5*(j%2))/10;o=Bz[:,0]*cos(q)+Bz[:,1]*sin(q);G+=plum(a+(b-a)*tt+o*rr*.94,e+o*.26,o-e*.25,.092,.0200,[PB,'#eef2fa'][(i+j)%2],G3,None,.10,5)
            for i in range(8): t=i/7;G+=plum(a+(b-a)*(.15+.80*t)+at*.028,at*.8+e*.65,V3(s*.75,.1,.65),.120,.0215,[G1,'#a6b2d0'][i%2],G2,None,.10,6)
        for i in range(9): t=i/8;K+=plum(b+(w-b)*(.04+.86*t)+at*.024,at*(.95-.30*t)+d*(.35+.55*t)+V3(0,0,-.2),V3(s*.7,.2,.6),.150+.060*t,.0240,[G1,G2][i%2],N3,NE,.12,7)
        if G: pon('AlaA.'+n,*une(G),'pelo',cerca(U[:3],.04),imp=JUSTO)
        pon('AlaB.'+n,*une(K),'pelo',cerca(U[1:],.04),imp=JUSTO)
        if s>0:   # manga ancha con olas
            f=manga_(n,s,[.052,.066,.078,.094,.114,.128],[0,.12,.50,.60,.66,.92,1.],[AZ,AZ,AZ,Z3,BL,AZ,RO],fin=.46,dentro=RO,cae=.030,nu=37,pliegue=.050,np_=6,mez=.55);G=[];ce=a+(b-a)*.6
            for j in range(9):
                for r_,c_ in((.030,BL),(.020,Z3),(.0105,BL)): pass
            for j in range(8):
                u=(j+.5)/8;g=lambda x_,t_,o:np.array(f((u+x_*1.25)%1.,.785+.010*(j%2)-t_*3.0,o));G+=[calca_(g,[(cos(t)*r_,sin(t)*r_) for t in np.linspace(0,2*pi,11)[:-1]],c_,.0040+.0012*k,3) for k,(r_,c_) in enumerate(((.0290,BL),(.0215,Z2),(.0140,BL),(.0070,RO)))]
            pon('Ondas',*une(G),'tela',cerca(U,.045),imp=JUSTO)
        G=[];m=6
        for i in range(m): g_=lambda u,t:b+d*Lf*(.42+.54*(i+t*1.25)/m+.022*sin(2*pi*u+(i%2)*pi))+(By[:,0]*cos(2*pi*u)+By[:,1]*sin(2*pi*u))*(np.interp((i+t)/m,[0,1],[.0385,.0315])+.0028*sin(pi*t)+.0016*(1-t));V,F,_,q=m3(g_,np.linspace(0,1,14),[0,.5,1.],lambda V:V-(b+d*((V-b)@d)[:,None]));G.append((V,F,np.array([hx(BL),hx(BL),hx(B2)])[q]))
        G+=[(*aro(b+d*Lf*.43,By,.0400,.0060,20,7),RO),(*aro(w-d*.006,By,.0325,.0055,20,7),RO)];pon('VendaB.'+n,*une(G),'tela',cerca(U[2:],.035),imp=JUSTO)
        DE=mano(n,.0120,lambda V,N:tono(N,N2,N3),'piel',(.0250,.0195),h=.0026)
        for k,D in enumerate(DE): e_=nor(D[3]-D[2]);pon(f'Una{k+1}.{n}',*tub([D[3]-e_*.002,D[3]+e_*.016,D[3]+e_*.027],[.0058,.0044,.0005],7),A3,'coraza',f'finger{k+1}-3.{n}',imp=JUSTO)
# ------------------------------------------------ cintura, hakama y patas
def cintura(col):
    y,zc,L=medidas();z=zc+L*.17;HC={'root':.45,'spine05':.55};ex=fuera_((0,y,0));f=lambda u,w:(lambda q:RAD(q,z+.118*(w-.5)-.010*cos(q),.0150+.005*sin(pi*w)))(2*pi*u);W,iw=tr([0,.10,.20,.80,.90,1.],[1,1,3,1,1]);V,F,_,q=m3(f,np.linspace(0,1,45),W,ex);G=[(V,F,np.array([hx(c) for c in(OR,NE,RO,NE,OR)])[np.array(iw)[q]])];G+=[(*tub([RAD(a,z+o-.010*cos(a),.0260) for a in np.linspace(0,2*pi,61)],.0072,7,cap=False),OC) for o in(-.007,.007)];kn=RAD(-.18,z,.034);R=np.stack([V3(1,0,0),V3(0,0,1),V3(0,-1,0)],1);G+=lazo(kn,R,.050,.030,OC,OR,OC,.55);pon('Obi',*une(G),'tela',HC,imp=JUSTO);G=[]
    for i,(q0,h0) in enumerate(((.55,.0),(.85,-.004),(1.15,.0))): pass
    for j,sx in enumerate((-.018,.020)): cinta_('Cordon%d'%j,'co%d'%j,'pelvis',lambda u,v:kn+V3(sx*(.6+v)+(u-.5)*.014,-.010-.02*v,-.02-(.26+.05*j)*v),[0,.86,.90,1.],[OC,RO,RO],V3(0,-1,0),4,3,k=9)
    # lazo grande a la espalda
    c=RAD(pi,z+.010,.030);o=V3(0,1,.10);x,yy,o=ejesN(o);R=np.stack([x,yy,o],1);G=lazo(c,R,.115,.075,RO,R2,NE,1.5);pon('LazoE',*une(G),'tela',HC,imp=JUSTO)
    for j,sx in enumerate((-.06,.06)): cinta_('ColaL%d'%j,'cl%d'%j,'pelvis',lambda u,v:c+V3(sx*(.5+v)+(u-.5)*(.050+.030*v),.010+.05*v,-.01-(.40+.05*j)*v),[0,.70,.76,.80,.94,1.],[RO,OR,NE,RO,OR],V3(0,1,0),4,5,k=8)
    # katana de laca en la cadera izquierda
    p=RAD(1.05,z-.004,.050);d=nor(V3(.24,.93,-.28));B0=base(d);S=[p-d*.17,p-d*.05,p+d*.20,p+d*.52+V3(0,0,.035)];S=spl(S,18);G=[(*tub(S,.0185,10,up=(0,0,1),forma=lambda q:(.72,1.2)),RO),(*tub([S[-1]-d*.018,S[-1]+d*.012],.0205,10,up=(0,0,1),forma=lambda q:(.74,1.2)),OR)]+[(*tub([S[k],S[k]+nor(S[k+1]-S[k])*.012],.0205,10,up=(0,0,1),forma=lambda q:(.74,1.2)),OR) for k in(1,6,11)];a=S[0];R=base(-d);G.append(torno(a,[(0,-.006),(.036,-.006),(.040,0),(.036,.006),(0,.006)],R,8,cols=[ON,OR,OC,OR,ON]));T,I=tr(np.linspace(0,1,9),[1]*8,.002);Q=[a-d*(.008+.170*t)+V3(0,0,-.010*t*t) for t in T];V,F=tub(Q,.0160,8,up=(0,0,1),forma=lambda q:(.8,1.15));G.append((V,F,np.repeat(np.array([hx([NE,BL][i%2]) for i in I]),8,0)));G.append((*bola(Q[-1]-d*.004,(.0170,.0170,.0120),7,12,base(d)),OR));pon('Katana',*une(G),'coraza',{'root':.7,'spine05':.3},imp=JUSTO)
def piernas(col):
    y,zc,L=medidas();pantalon(pal(AZ,AZ,AZ,AZ,AZ),[.074,.080,.080],.45,lambda V,N,C:tono(N,Z2,AZ),'tela',0.,46,.050,n='Pelvis');np_=9
    for s,n in LA:
        h,k,t,U=ejesp(n);P=spl([h+[0,0,.05],h+(k-h)*.5+[s*.006,0,0],k+[s*.008,0,0],k+(t-k)*.70+[s*.008,.004,0]],50)
        def f(u,v,o=0.): q=2*pi*u;x_=np.clip(v,0,1)*49;i=min(48,int(x_));c=P[i]+(P[i+1]-P[i])*(x_-i);pl_=abs(((u*np_*2)%2)-1)-.5;r=np.interp(v,[0,.08,.40,.75,1.],[.062,.084,.104,.126,.142])*(1+.11*pl_*min(1,v*2.2))+o;return V3(c[0]+s*cos(q)*r,c[1]+sin(q)*r*1.02,c[2])
        Uu,iu=tr(np.linspace(0,1,2*np_+1),[1]*(2*np_),.0008);ola=lambda u:.016*sin(2*pi*u*5)+.008*sin(2*pi*u*9+1);W,iw=tr([0,.56,.585,.72,.74,.88,.90,1.],[7,1,2,1,2,1,2]);V,F,p,q=m3(lambda u,v:f(u,v+ola(u)*sin(pi*min(1,max(0,(v-.30)/.62)))),Uu,W,fuera_((P[25][0],P[25][1],0)));iu,iw=np.array(iu),np.array(iw);cc=lambda a,b:[(AZ,Z2),(BL,B2),(Z3,AZ),(BL,B2),(Z4,Z3),(OR,ON),(BL,B2)][b][a%2];G=[(V,F,np.array([hx(cc(iu[a],iw[b])) for a,b in zip(p,q)]))];V,F,_,_=m3(lambda u,v:f(u,v,-.005),np.linspace(0,1,2*np_+1),[.45,.72,1.],fuera_((P[25][0],P[25][1],0)),-.001);G.append((V,F,hx(Z2)));pon('Hakama.'+n,*une(G),'tela',cerca(U,.06),imp=JUSTO)
        d=nor(t-k);miembro('PiernaB.'+n,[k,k+(t-k)*.4,k+(t-k)*.62,t+[0,.004,.008]],[.030,.0250,.0205,.0245],lambda V,N,tt:tono(N,N2,N3),'piel',U[2:],.04,h=.0036);G=[]
        for i in range(6): c=k+(t-k)*(.62+.058*i);G.append((*tub([c+V3(sin(a)*.0225,-cos(a)*.0225,-.004*abs(sin(a))) for a in np.linspace(-1.2,1.2,8)],.0040,5),NE))
        c=k+(t-k)*.80;G.append((*aro(c,base(d),.0255,.0072,18,7),RO));pon('Escamas.'+n,*une(G),'coraza',cerca(U[2:],.04),imp=JUSTO);o=V3(s*.9,-.3,0);cinta_('Lazada.'+n,'lz'+n,U[3],lambda u,v:c+nor(o)*(.026+.03*v)+V3((u-.5)*.018*-o[1],(u-.5)*.018*o[0],-.10*v),[0,.8,1.],[RO,OR],nor(o),3,3,k=9)
        # pies de zancuda
        f0=hue('foot.'+n,0);q=V3(f0[0],f0[1]+.020,0);G=[];top=q+[0,-.004,.034]
        for x,yy in((-.072,-.150),(.0,-.190),(.072,-.150),(-.010,.095)):
            x+=s*.004;S=spl([top,q+[x*.45,yy*.45,.030],q+[x*.80,yy*.80,.016],q+[x,yy,.0135]],12);V,F=tub(S,lambda t_:.0150*(1-.42*t_)*(1+.10*sin(t_*19)),9);G.append((V,F,tono(nrm(V,F),N2,N3)));g=nor(S[-1]-S[-2]);G.append((*tub([S[-1]-g*.002,S[-1]+g*.020+[0,0,.003],S[-1]+g*.034-[0,0,.008]],[.0082,.0060,.0006],7),AM))
        G.append((*bola(top+[0,.004,-.004],(.027,.029,.026),9,14),N3));pon('Pie.'+n,*une(G),'piel','foot.'+n,imp=JUSTO)
def alas(col):
    """alas plegadas: caen por la espalda como una capa y ondean un poco"""
    y,zc,L=medidas();z1=zc+L
    for s,n in LA:
        r0=V3(s*.050,y+.120,z1+.010);q=[r0,V3(s*.120,y+.165,zc+L*.45),V3(s*.150,y+.185,zc-L*.15),V3(s*.150,y+.190,zc-L*.75)];W=cadena('al'+n,'spine02',q,r=.05,g=3,k=20,kf=.6,d=.86,c=60);G=[];O_=V3(s*.35,1,.12)
        for i in range(9): t=i/8;p=V3(s*(.045+.150*t),y+.135+.030*sin(pi*t)-.030*t,z1-.010-L*.46*t**1.25);G+=plum(p,V3(s*(.10+.22*t),.10,-1),O_,.62-.17*t+.03*(i%2),.0360,[NE,N2][i%2],N3,None,.02,10)
        for i in range(8): t=i/7;p=V3(s*(.050+.140*t),y+.150+.030*sin(pi*t)-.026*t,z1+.004-L*.36*t**1.25);G+=plum(p,V3(s*(.08+.24*t),.10,-1),O_,.370-.09*t,.0345,[G2,'#6f80b0'][i%2],N3,None,.02,8)
        for i in range(7): t=i/6;p=V3(s*(.050+.130*t),y+.164+.026*sin(pi*t)-.020*t,z1+.016-L*.26*t**1.25);G+=plum(p,V3(s*(.06+.26*t),.12,-1),O_,.215-.04*t,.0320,[G1,'#a2b0d0'][i%2],G2,None,.02,7)
        for i in range(6): t=i/5;p=V3(s*(.046+.118*t),y+.174+.020*sin(pi*t)-.014*t,z1+.030-L*.16*t**1.25);G+=plum(p,V3(s*(.05+.30*t),.16,-1),O_,.125-.02*t,.0280,[PB,'#eef2fa'][i%2],G3,None,.04,6)
        pon('Capa.'+n,*une(G),'pelo',W,imp=JUSTO)
PARTES=[cara,penacho,torso,brazos,cintura,piernas,alas]
