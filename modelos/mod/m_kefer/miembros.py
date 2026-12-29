from lib import *
from .cabeza import T0,T1,T2,T3,T4,OR,ON,OC,CR,C2,C3,RO,R2,R3,CU,K2,K3,NE,LO,L2,MO,M2,grad
LA=[(1,'L'),(-1,'R')]
def brazos(col):
    for s,n in LA:
        a,b=hue('upperarm01.'+n,0),hue('upperarm02.'+n,1);c=hue('lowerarm02.'+n,1);U=['upperarm01.'+n,'upperarm02.'+n,'lowerarm01.'+n,'lowerarm02.'+n]
        # brazo oscuro en segmentos
        lo=np.minimum(np.minimum(a,b),c)-.10;hi=np.maximum(np.maximum(a,b),c)+.10;v=Vol(lo,hi,.0052);P=spl([a-nor(b-a)*.03,a+(b-a)*.5,b,b+(c-b)*.25],24);v.mas(v.tubo(P,np.linspace(.058,.046,24)))
        V,F=v.malla();N=nrm(V,F);i=((V[:,None]-P[None])**2).sum(-1).argmin(1);t=(i+((V-P[i])*nor(np.gradient(P,axis=0))[i]).sum(1)/np.linalg.norm(P[1]-P[0]))/23;an=np.abs((t*5)%1-.5);V=V-N*(.0075*np.exp(-(an/.13)**2))[:,None];C=mix(hx(T0),hx(T1),np.clip(N[:,2]*.6+.45,0,1));C=mix(C,hx('#0a1c26'),np.exp(-(an/.12)**2));pon('Brazo.'+n,V,F,C,'coraza',cerca(U,.05),col)
        # guantelete de coraza: ancho en el codo, con visel de oro y tres puas
        d=nor(c-b);R=base(d);L=np.linalg.norm(c-b);v=Vol(np.minimum(b,c)-.13,np.maximum(b,c)+.13,.0048);p=(v.P-b.astype(np.float32))@R.astype(np.float32);z=p[...,2]/L;rr=np.interp(z,[-.12,.05,.35,.70,.98,1.05],[.078,.084,.079,.066,.062,.060]);rad=np.hypot(p[...,0],p[...,1]*1.04)
        fuera=p@(R.T@nor(V3(s*.75,.45,.45))).astype(np.float32)   # lado de fuera
        q=np.maximum(np.maximum(rad-rr,.045-rad+.0),np.maximum(-.02*0-(z+.02+.55*np.clip(fuera/.08,0,1)*.45)*L,(z-.97)*L));v.mas(q.astype(np.float32),.0);o=nor(V3(s*.75,.45,.45));o=nor(o-d*(o@d));G=[]
        V,F=v.malla();N=nrm(V,F);u=(V-b)@R;zz=u[:,2]/L;C=mix(hx(T1),hx(T2),np.clip(N[:,2]*.6+.5,0,1));C=mix(C,hx(T3),np.clip(N@o*1.1-.35+.3*ruido(V,14,s),0,1)*.9);C=mix(C,hx(T4),np.clip(N@o*1.6-1.15+.35*ruido(V,18,3),0,1)*.6);C=mix(C,hx(OR),np.clip((.030-np.abs(zz-.93))*60,0,1));C=mix(C,hx(OR),np.clip((.012-np.abs(zz-.62))*120,0,1));C=mix(C,hx(T0),np.clip((.014-np.abs(zz-.30))*110,0,1));C=mix(C,hx(M2),np.clip(-((V-b-d*0)*N).sum(1)*60-.4,0,1)*(np.hypot(u[:,0],u[:,1])<.055));pon('Guantelete.'+n,V,F,C,'coraza',cerca(['lowerarm01.'+n,'lowerarm02.'+n],.04),col)
        for t,l in((.10,.062),(.34,.052),(.56,.040)): q0=b+d*L*t+o*.070;G.append((*tub([q0,q0+o*l*.55-d*.008,q0+o*l-d*.030],[.0155,.0095,.0012],9),NE))
        pon('Puas.'+n,*une(G),'coraza','lowerarm01.'+n,col)
        # mano: palma y cinco dedos gordos; mitones de cuero con unas de quitina
        w=hue('wrist.'+n,0);w1=hue('wrist.'+n,1);mt=[hue(f'metacarpal{k}.{n}',1) for k in(1,2,3,4)];lo=np.minimum.reduce([w]+[hue(f'finger{k}-{4-1 if k>1 else 3}.{n}',1) for k in(1,2,3,4,5)])-.06;hi=np.maximum.reduce([w]+mt)+.07;v=Vol(lo,hi,.0036);v.mas(v.tubo([c-d*.012,w,w1],[.043,.041,.040]))
        for m in mt: v.mas(v.tubo([w1,m],[.030,.0265]),.022)
        DE=[]
        for k in(1,2,3,4,5):
            Q=[hue(f'finger{k}-1.{n}',0)]+[hue(f'finger{k}-{j}.{n}',1) for j in(1,2,3)];r0=.0270 if k==1 else .0245;DE.append(Q);v.mas(v.tubo(Q,[r0,r0*.97,r0*.90,r0*.80]),.010)
        V,F=v.malla();N=nrm(V,F);HU_=['lowerarm02.'+n,'wrist.'+n]+[f'metacarpal{k}.{n}' for k in(1,2,3,4)]+[f'finger{k}-{j}.{n}' for k in(1,2,3,4,5) for j in(1,2,3)];C=mix(hx('#9a6636'),hx('#d39a58'),np.clip(N[:,2]*.6+.5+.25*ruido(V,26,2),0,1));C=mix(C,hx('#edbd7c'),np.clip(N[:,2]*1.4-.85,0,1)*.7);C=mix(C,hx(K2),np.clip(-N[:,2]*1.2-.45,0,1)*.75);dl=np.full(len(V),9.)
        for Q in DE:
            e=nor(Q[3]-Q[1]);u=(V-(Q[1]*.35+Q[2]*.65))@e;near=np.linalg.norm(V-Q[2],axis=1)<.062;pt=near&(u>0)&(np.linalg.norm(np.cross(V-Q[2],e),axis=1)<.036);C[pt]=mix(hx(T1),hx(T3),np.clip(N[pt,2]*.6+.45,0,1));bo=near&(np.abs(u)<.0040)&(np.linalg.norm(np.cross(V-Q[2],e),axis=1)<.036);C[bo]=hx(K2)
        pon('Mano.'+n,V,F,C,'cuero',cerca(HU_,.018),col);G=[]
        for k,Q in enumerate(DE): e=nor(Q[3]-Q[2]);g=nor(nor(np.mean(mt,0)-w1)*.0+V3(0,0,-1)*.4+e);j=k+1;V,F=tub([Q[3]-e*.004,Q[3]+e*.022,Q[3]+e*.030+g*.016],[.0150,.0105,.0012],9);pon(f'Una{j}.{n}',V,F,NE,'coraza',f'finger{j}-3.{n}',col)
        G=[]
        for k in(1,2,3,4):
            q0=DE[k][0];up=nor(V3(s*.35,.25,1.));G.append((*bola(q0+up*.0245-nor(DE[k][1]-DE[k][0])*.004,(.0092,.0092,.0060),7,12,base(up)),OR))
        pon('Nudillos.'+n,*une(G),'metal','wrist.'+n,col)
        # munequera trenzada
        G=[]
        for k_ in range(3): q0=w-d*(.004+.011*k_);x,y=R[:,0],R[:,1];G.append((*tub([q0+(x*cos(a_)+y*sin(a_))*.0445 for a_ in np.linspace(0,2*pi,25)],.0062,7,cap=False),[RO,CR,RO][k_]))
        pon('Pulsera.'+n,*une(G),'tela','wrist.'+n,col)
def bracitos(col):
    # el segundo par: uno enganchado al cinturon, el otro con la brujula
    for s,n,Q in((1,'L',[(.165,-.045,1.165),(.262,-.095,1.120),(.252,-.150,1.030),(.176,-.190,1.000)]),(-1,'R',[(-.165,-.045,1.165),(-.268,-.120,1.105),(-.235,-.225,1.110),(-.168,-.262,1.135)])):
        P=spl(Q,30);v=Vol(P.min(0)-.07,P.max(0)+.07,.0044);t=np.linspace(0,1,30);r=.0225*(1-.30*t)*(1+.35*np.exp(-((t-.36)/.07)**2)+.30*np.exp(-((t-.70)/.06)**2));v.mas(v.tubo(P,r));e=nor(P[-1]-P[-4])
        ga=[(e*.8+V3(0,-.25,.7)),(e*1.+V3(0,-.5,.0)),(e*.8+V3(0,-.1,-.8))] if n=='R' else [(e+V3(0,-.35,-.9)),(e+V3(-.3,-.5,-.4)),(e+V3(.0,-.2,.6))];G=[]
        for g in ga: g=nor(g);v.mas(v.tubo([P[-1],P[-1]+g*.026],[.0135,.0105]),.008);G.append((*tub([P[-1]+g*.022,P[-1]+g*.040,P[-1]+nor(g+e)*.054],[.0100,.0065,.0010],8),NE))
        V,F=v.malla();N=nrm(V,F);i=((V[:,None]-P[None])**2).sum(-1).argmin(1);C=mix(hx(T0),hx(T2),np.clip(N[:,2]*.6+.5,0,1));C=mix(C,hx(T3),np.clip(N[:,2]*1.4-.7,0,1));tt=i/29
        for q in(.36,.70): C=mix(C,hx(OR),np.clip((.035-np.abs(tt-q-.045))*60,0,1))
        pon('Bracito.'+n,V,F,C,'coraza','spine03',col);pon('UnasBracito.'+n,*une(G),'coraza','spine03',col)
    # brujula de sol abierta
    c=V3(-.128,-.292,1.150);d=nor(V3(-.22,-.50,.84));R=base(d);G=[(*tub([c-d*.010,c+d*.006],[.044,.046],28),OR),(*tub([c+(R[:,0]*cos(a)+R[:,1]*sin(a))*.0445+d*.008 for a in np.linspace(0,2*pi,33)],.0055,8,cap=False),OC)];pon('Brujula',*une(G),'metal','spine03',col);G=[(*tub([c+d*.0062,c+d*.0085],[.039,.039],26),CR)]
    for k in range(8): a=k*pi/4;u=R[:,0]*cos(a)+R[:,1]*sin(a);G.append((*tub([c+d*.0095+u*.028,c+d*.0095+u*.035],.0018,5),K2))
    u=nor(R[:,0]*.6+R[:,1]*.8);G+= [(*tub([c+d*.011,c+d*.011+u*.030],[.0060,.0006],6),RO),(*tub([c+d*.011,c+d*.011-u*.030],[.0060,.0006],6),T1),(*bola(c+d*.012,.0050,6,8),OR)];pon('Esfera',*une(G),'cuerno','spine03',col)
    b=c+R[:,1]*.047*(1 if R[2,1]>0 else -1);e=nor(R[:,1]*(1 if R[2,1]>0 else -1)*.45+d);m=b+e*.044;f=nor(np.cross(R[:,0],e));pon('TapaBrujula',*une([(*tub([m-f*.004,m+f*.004],[.044,.044],26),OR),(*bola(m-f*.004,(.014,.014,.006),8,12,base(f)),T3)]),'metal','spine03',col)
    L=spl([c-d*.012+V3(0,.02,-.03),(-.175,-.235,1.075),(-.195,-.180,1.030),(-.170,-.165,.995)],26);G=[(*bola(p,(.0058,.0058,.0058),5,7),[OR,ON][i%2]) for i,p in enumerate(L)];pon('Cadena',*une(G),'metal','spine04',col)
def piernas(col):
    # pantalon de lona, ancho arriba y recogido en la bota
    PE=['root','pelvis.L','pelvis.R','upperleg01.L','upperleg02.L','upperleg01.R','upperleg02.R'];v=Vol((-.34,-.23,.40),(.34,.22,1.03),.0062);v.mas(v.ell((0,.004,.925),(.182,.145,.095)))
    for s,n in LA: v.mas(v.tubo(spl([P_(s,.100,.004,.900),P_(s,.150,-.006,.780),P_(s,.170,-.022,.640),P_(s,.170,-.030,.535),P_(s,.168,-.030,.480)],20),np.interp(np.linspace(0,1,20),[0,.35,.68,.88,1],[.115,.128,.116,.094,.072])),.030)
    V,F=v.malla();N=nrm(V,F);sx=np.where(V[:,0]>0,1,-1);an=np.arctan2(V[:,1]+.01,V[:,0]*sx-.155);k=np.clip((.70-V[:,2])/.18,0,1)*np.clip((V[:,2]-.46)/.05,0,1);pl=np.sin(V[:,2]*88+np.sin(an*2)*1.5+an*1.0);pl2=np.sin(V[:,2]*46+an*2.2+1)*np.clip((V[:,2]-.62)/.1,0,1);V=V+N*(.0075*pl*k+.0040*pl2)[:,None];N=nrm(V,F);C=mix(hx(L2),hx(LO),np.clip(.55+N[:,2]*.5+.25*pl*k+.15*pl2,0,1));C=mix(C,hx('#f0d6a0'),np.clip(-N[:,1]*.9+N[:,2]*.6-.6,0,1)*.7);C=mix(C,hx('#7d5a34'),np.clip(-pl*k-.45,0,1)*.7)
    d=np.maximum(np.abs(V[:,0]-.175)-.038,np.abs(V[:,2]-.690)-.034);f=V[:,1]<-.02;C=mix(C,hx(T2),np.clip(-d*300,0,1)*f);C=mix(C,hx(CR),((np.abs(d-.0035)<.0022)&f&((V[:,0]*90+V[:,2]*90)%1<.6)).astype(float))
    for s in(1,-1): b=np.abs(np.abs(V[:,1]-.0)-.0);C=mix(C,hx(L2),np.clip((.004-np.abs(V[:,1]-.004))*250,0,1)*(np.abs(V[:,0])>.17)*.9)
    pon('Pantalon',V,F,C,'tela',cerca(PE,.05),col)
    for s,n in LA:
        k,t=hue('lowerleg01.'+n,0),hue('lowerleg02.'+n,1);LL=['lowerleg01.'+n,'lowerleg02.'+n];v=Vol((min(s*.08,s*.33),-.32,-.012),(max(s*.08,s*.33),.13,.53),.0050)
        # bota: cana de cuero, empeine, puntera y suela gruesa
        v.mas(v.tubo(spl([k+[0,.004,-.030],k+(t-k)*.35+[0,.016,0],k+(t-k)*.75+[0,.012,0],t+[0,.012,.02]],14),np.interp(np.linspace(0,1,14),[0,.25,.7,1],[.080,.083,.066,.064])));v.mas(v.ell(P_(s,.213,-.050,.062),(.066,.110,.058)),.035);v.mas(v.ell(P_(s,.216,-.150,.052),(.074,.098,.050)),.035);v.y(v.plano((0,0,.012),(0,0,-1)),.012);v.menos(v.ell(k+[0,0,.035],(.066,.066,.050)))
        V,F=v.malla();N=nrm(V,F);z=V[:,2];ar=np.clip((.42-z)/.06,0,1)*np.clip((z-.10)/.05,0,1);a_=np.arctan2(V[:,1],s*V[:,0]-.19);V=V+N*(.0035*np.sin(z*95+np.sin(a_*2)*1.2)*ar)[:,None];N=nrm(V,F);C=mix(hx(K2),hx(CU),np.clip(.5+N[:,2]*.4+.35*ruido(V,16,s+3),0,1));C=mix(C,hx(K3),np.clip(-N[:,1]*.9+N[:,2]*.5-.45,0,1)*.7);C=mix(C,hx(K2),np.clip((.045-z)/.02,0,1)*.6);pon('Bota.'+n,V,F,C,'cuero',cerca(LL+['foot.'+n],.05),col)
        v=Vol((min(s*.10,s*.33),-.30,-.012),(max(s*.10,s*.33),.09,.06),.0048);v.mas(v.ell(P_(s,.213,-.030,.018),(.074,.095,.030)));v.mas(v.ell(P_(s,.216,-.150,.018),(.084,.108,.030)),.05);v.y(v.plano((0,0,.004),(0,0,-1)),.004);v.y(v.plano((0,0,.030),(0,0,1)),.006);V,F=v.malla();C=grad(V,.0,.03,'#2a1a14','#e0c79a');pon('Suela.'+n,V,F,C,'cuero','foot.'+n,col)
        # vuelta de la bota, con filo de oro
        q=k+[0,.004,-.062];A_=np.linspace(0,2*pi,41);V=[];m_=9
        for j_,(dz,g) in enumerate(((.036,.076),(.040,.086),(.034,.096),(.010,.1000),(-.022,.1030),(-.046,.1045),(-.050,.0990),(-.040,.0900),(-.010,.0800))):
            for a_ in A_[:-1]: V.append(q+[sin(a_)*g,-cos(a_)*g*.98,dz+(.014*cos(a_*2) if dz<0 else 0)+(-.020*max(0,cos(a_))**6 if dz<0 else 0)])
        F=[(i_*40+j_,i_*40+(j_+1)%40,((i_+1)%m_)*40+(j_+1)%40,((i_+1)%m_)*40+j_) for i_ in range(m_) for j_ in range(40)];V=np.array(V);C=mix(hx(CU),hx(K3),np.clip(np.repeat([1,1,.9,.6,.4,.2,0,0,0],40)+.2*ruido(V,18,1),0,1));pon('Vuelta.'+n,V,[f[::-1] for f in F],C,'cuero',{'lowerleg01.'+n:1},col,sub=1);E=V[5*40:6*40];V,F=tub(np.vstack([E,E[:1]])-[0,0,.001],.0060,7,cap=False);pon('FiloVuelta.'+n,V,F,OR,'metal','lowerleg01.'+n,col)
        # puntera de coraza con tres garras, correas y espuela-puas
        G=[];v=Vol((min(s*.11,s*.33),-.29,.0),(max(s*.11,s*.33),-.08,.14),.0045);e=v.ell(P_(s,.216,-.150,.052),(.082,.107,.058));v.mas(np.maximum(np.maximum(e,-v.ell(P_(s,.216,-.145,.050),(.069,.092,.047))),np.maximum(v.P[...,1]+.150+.5*np.abs(v.P[...,0]-s*.216),.030-v.P[...,2])));V,F=v.malla();N=nrm(V,F);C=mix(hx(T1),hx(T3),np.clip(N[:,2]*.9+.05,0,1));C=mix(C,hx(T4),np.clip(N[:,2]*1.8-1.2,0,1)*.6);C=mix(C,hx(OR),np.clip((.010-np.abs(V[:,1]+.158+.5*np.abs(V[:,0]-s*.216)))*180,0,1)*(N[:,2]>.1));pon('Puntera.'+n,V,F,C,'coraza',{'foot.'+n:1},col)
        for dx in(-.042,0,.042): p=P_(s,.216,0,0)+[dx,-.236+abs(dx)*.55,.046];G.append((*tub([p,p+[dx*.25,-.030,.004],p+[dx*.35,-.058,-.022]],[.0185,.0130,.0015],10),NE))
        pon('Garras.'+n,*une(G),'coraza','foot.'+n,col);G=[];M=[]
        for z_,g in((.285,.0780),(.205,.0700),(.125,.0680)):
            q=k+(t-k)*((k[2]-z_)/(k[2]-t[2]))+[0,.013,0];E=[q+[sin(a)*g,-cos(a)*g*1.0,.006*sin(a)] for a in np.linspace(0,2*pi,33)];G.append((*tub(E,.0115,8,cap=False,forma=lambda f:(.45,1.15)),K2));x=q+[s*g*.62,-g*.86,0];M.append((*tub([x+[-.013,0,-.013],x+[.013,0,-.013],x+[.013,0,.013],x+[-.013,0,.013],x+[-.013,0,-.012]],.0042,6),OR))
        pon('Correas.'+n,*une(G),'cuero',cerca(LL,.05),col);pon('Hebillas.'+n,*une(M),'metal',cerca(LL,.05),col)
        # rodillera: placa de coraza con sol y filo de oro
        c=k+[0,-.066,.004];v=Vol(c-[.12,.12,.13],c+[.12,.12,.13],.0045);e=v.ell(c,(.092,.080,.100));v.mas(np.maximum(np.maximum(e,-v.ell(c+[0,.012,0],(.080,.074,.092))),v.P[...,1]-(c[1]-.012)));v.mas(v.tubo([c+[0,-.066,.030],c+[0,-.098,.060],c+[0,-.106,.100]],[.026,.014,.002]),.022);V,F=v.malla();N=nrm(V,F);C=mix(hx(T1),hx(T3),np.clip(-N[:,1]*.5+N[:,2]*.6+.1,0,1));C=mix(C,hx(T4),np.clip(N[:,2]*1.4-N[:,1]*.4-1.0,0,1)*.6);rr=np.hypot((V[:,0]-c[0])/.092,(V[:,2]-c[2])/.100);C=mix(C,hx(OR),np.clip((rr-.88)*30,0,1));C=mix(C,hx(OC),np.clip((V[:,2]-c[2]-.075)/.03,0,1)*(rr<.86)*.9);pon('Rodillera.'+n,V,F,C,'coraza',{'lowerleg01.'+n:.55,'upperleg02.'+n:.45},col)
def cinturon(col):
    z0=.985;A=np.linspace(0,2*pi,73);E=np.array([[sin(a)*.190,.004-cos(a)*.152,z0-.012*cos(a)+.010*sin(a)] for a in A]);H={'root':.45,'spine05':.55};V,F=tub(E,.030,12,cap=False,forma=lambda q:(.34,1.0));C=np.tile(hx(CU),(len(V),1));q=np.tile(np.arange(12),73);C[np.isin(q,(2,3,4,8,9,10))]=hx(K2);C=mix(C,hx(LO),((np.isin(q,(1,5,7,11)))&(np.repeat(np.arange(73),12)%2==0)).astype(float));pon('Cinturon',V,F,C,'cuero',H,col)
    # hebilla: escarabajo con el sol
    c=V3(0,-.166,.974);G=[(*tub([c+[cos(a)*.048,0,sin(a)*.040] for a in np.linspace(0,2*pi,33)],.0075,8,cap=False),OR),(*bola(c+[0,.002,0],(.044,.010,.036),10,18),ON),(*bola(c+[0,-.012,-.006],(.020,.012,.022),10,14),T3),(*bola(c+[0,-.013,.021],(.012,.010,.009),8,10),T1)]
    for s in(1,-1):
        for i in range(3): G.append((*tub([c+[s*.017,-.010,.008-.012*i],c+[s*.032,-.012,.018-.016*i],c+[s*.038,-.010,.004-.016*i]],.0028,6),OC))
    for i in range(9): a=pi*(i/8);G.append((*tub([c+[cos(a)*.052,0,sin(a)*.044],c+[cos(a)*.070,0,sin(a)*.060]],[.0075,.0008],6),OC))
    pon('Hebilla',*une(G),'metal',H,col)
    # bolsas, cuerda, la bola de arena de recuerdo y el portamapas
    for i,(a,w,h) in enumerate(((48,.038,.044),(-78,.034,.040))):
        a=radians(a);p=V3(sin(a)*.212,.004-cos(a)*.176,.945);R=rot(0,0,np.degrees(a));v=Vol(p-.09,p+.09,.0046);v.mas(v.caja(p,(w,.026,h),.016,R));v.mas(v.caja(p+R@V3(0,-.010,h*.45),(w*1.10,.024,h*.52),.012,R));V,F=v.malla();N=nrm(V,F);u=(V-p)@R;C=mix(hx(K2),hx(CU),np.clip(.6+N[:,2]*.5+.2*ruido(V,20,i),0,1));ta=(u[:,2]>-h*.06)&(u[:,1]<-.012);C[ta]=mix(hx(CU),hx(K3),np.clip(.4+N[ta,2]*.8,0,1));C=mix(C,hx(LO),((np.abs(u[:,2]+h*.0)<.0026)&(u[:,1]<-.02)&((u[:,0]*110)%1<.6)).astype(float));pon(f'Bolsa{i}',V,F,C,'cuero',{'root':1},col);b=p+R@V3(0,-.036,-.002);pon(f'BotonBolsa{i}',*bola(b,(.0095,.006,.0095),7,10,R),OR,'metal',{'root':1},col)
    c=V3(.268,.030,.895);G=[]
    for j,g in enumerate((.050,.043,.056)): G.append((*tub([c+[.010*(j-1)+.004*sin(a*3),sin(a)*g*.80,cos(a)*g*1.15] for a in np.linspace(0,2*pi,37)],.0088,8,cap=False),[LO,L2,LO][j]))
    G.append((*tub([c+[-.022,0,.050],c+[.006,-.012,.068],c+[.028,0,.050],c+[.006,.012,.036],c+[-.022,0,.050]],.0070,7),RO));pon('Cuerda',*une(G),'tela',{'root':1},col)
    c=V3(-.262,.020,.862);V,F=bola(c,.058,16,24);V=c+(V-c)*(1+.05*ruido(V,60,2))[:,None];q=ruido(V,42,5);C=np.tile(hx('#d8a860'),(len(V),1));C[q>.25]=hx('#f0cc88');C[q<-.3]=hx('#a87838');pon('BolaArena',V,F,C,'tela',{'root':1},col);G=[]
    for R in(np.eye(3),rot(90),rot(0,90),rot(45,45)): G.append((*tub([c+R@V3(cos(a)*.0615,sin(a)*.0615,0) for a in np.linspace(0,2*pi,29)],.0036,6,cap=False),CU))
    G.append((*tub([c+[0,0,.06],c+[.02,-.004,.095],(-.200,.02,.985)],.0050,6),CU));pon('RedBola',*une(G),'cuero',{'root':1},col)
    a,b=V3(-.235,.292,1.150),V3(.205,.190,1.640);P=[a+(b-a)*t for t in(0,.03,.97,1)];d=nor(b-a);G=[(*tub([a,b],.047,18),CU)];M=[]
    for t in(.0,.5,.97): q=a+(b-a)*t;M.append((*tub([q-d*.006,q+d*.014],[.052,.052],18),OR))
    M.append((*bola(b+d*.012,(.044,.044,.030),8,16,base(d)),OR));G.append((*tub([a+(b-a)*.25,a+(b-a)*.27],.0495,18),RO));pon('Portamapas',*une(G),'cuero',{'spine01':1},col);pon('OroMapas',*une(M),'metal',{'spine01':1},col)
