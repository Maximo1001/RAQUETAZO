from lib import *
# La manta del pueblo que sigue a la luna, el cencerro de su cabra, cuerda y vendas de monte
RO,R1,TE,T1,CR,OR,ON,NO,CU,LA='#d8323a','#8f1c2a','#1f7a80','#12505a','#fbf0dc','#f0b83e','#a86a1c','#1d2150','#8a5a34','#f6eee2'
def manta(col):
    a=hue('upperarm01.L',0);k=hue('neck01',0)
    def f(u,v):   # u: de la clavicula izquierda, por encima del hombro, a la espalda derecha
        A=radians(-62+u*232);A=radians(38)+u*radians(196);c=V3(.0,k[1]+.030,0);rx=.118+.115*min(1,v*3.2)**.7+.055*v;ry=.105+.050*min(1,v*3)**.7+.085*v
        x=sin(A)*rx+.030*sin(A)*(sin(A)>0);y=c[1]-cos(A)*ry;h=k[2]-.020;cae=(.30+.62*suv((u-.30)/.45));z=h-.030*min(1,v*4)-cae*v**1.05
        w=(.004+.026*v)*sin(u*pi*9+.8*sin(u*6))*min(1,v*2.5);z-=.0;return V3(x+sin(A)*w,y-cos(A)*w,z-.05*max(0,sin(A))*min(1,v*5)*0)
    nu,nv=113,60;V,F,u,v,ca=malla2(f,nu,nv,.010)
    if ((nrm(V,F)*(V-[0,k[1]+.03,0]))[:nu*nv]*[1,1,0]).sum(1).mean()<0: V,F,u,v,ca=malla2(f,nu,nv,-.010);F=[q[::-1] for q in F]
    C=np.tile(hx(NO),(len(V),1));fr=[(.00,.10,T1),(.10,.13,OR),(.13,.40,NO),(.40,.43,OR),(.43,.50,RO),(.50,.53,CR),(.53,.60,RO),(.60,.63,OR),(.63,.84,TE),(.84,.87,CR),(.87,.94,RO),(.94,1.1,CR)]
    for a0,b0,c0 in fr: C[(v>=a0)&(v<b0)]=hx(c0)
    zz=np.abs(((u*20)%1)-.5)*2;C[(np.abs(v-.735-(zz-.5)*.11)<.020)]=hx(CR);C[(np.abs(v-.735-(zz-.5)*.11-.045)<.010)]=hx(OR)
    # luna y sus fases en la franja de noche
    for i,(uu,ph) in enumerate(((.30,.35),(.44,.12),(.58,0),(.72,-.12),(.86,-.35))):
        du,dv=(u-uu)*1.05,(v-.265)*.86;r=np.hypot(du,dv);m=(r<.050)&(np.hypot(du-ph*.16,dv)>(.047 if ph else 0));C[m]=hx(CR);C[(r<.062)&(r>.054)]=hx(OR)
    C[ca==1]=mix(hx(R1),hx(RO),np.clip(.5+.5*np.sin(u[ca==1]*28),0,1));W=cads('man','spine01',f,(.05,.27,.5,.73,.95),4);pon('Manta',V,F,C,'tela',W,col,imp=1.6);G=[]
    for i in range(38):
        uu=(i+.5)/38;p=np.array(f(uu,1.));q=np.array(f(uu,.95));d=nor(nor(p-q)+V3(0,0,-.6));G.append((*tub([p-d*.006,p+d*.018,p+d*.040,p+d*.052],[.0052,.0068,.0080,.0020],6),[CR,RO,OR][i%3]))
    pon('Flecos',*une(G),'tela',W,col);G=[]
    V,F=tub([np.array(f(t,.015))+V3(0,0,.004) for t in np.linspace(0,1,40)],.0125,8);pon('BordeManta',V,F,mix(hx(RO),hx(R1),(np.repeat(np.arange(40),8)%3==0).astype(float)),'tela',{'spine01':1},col)
    # broche: luna creciente con tres piedras
    p=np.array(f(.045,.05))+V3(.0,-.022,-.004);d=nor(V3(.45,-1,.25));R=base(d);G=[(*tub([p-d*.006,p+d*.006],[.040,.038],26),ON),(*aro(p+d*.007,R,.037,.0050,28,7),OR)];PP=[p+d*.010+R[:,0]*cos(t)*.024+R[:,1]*sin(t)*.024 for t in np.linspace(.7,.7+1.45*pi,18)];G.append((*tub(PP,lambda t:.0015+.0085*sin(pi*t),9,up=tuple(d)),'#fff2b8'));pon('Broche',*une(G),'metal',{'spine01':1},col)
    pon('PiedrasBroche',*une([(*bola(p+d*.012+R[:,0]*cos(t)*.012+R[:,1]*sin(t)*.012,(.0058,)*3,6,9),c) for t,c in((.2,RO),(2.3,'#3ad0c0'),(4.4,'#ffd84a'))]),'gema',{'spine01':1},col)
def suv(t): t=min(1,max(0,t));return t*t*(3-2*t)
def cinto(col):
    z=hue('upperleg01.L',0)[2];y=hue('root',0)[1];G=[];c=V3(.172,y+.010,z+.020)   # rollo de cuerda en la cadera izquierda
    for j,g in enumerate((.052,.044,.060)): G.append((*tub([c+[.012*(j-1)+.005*sin(a*3),sin(a)*g*.80,cos(a)*g*1.20] for a in np.linspace(0,2*pi,35)],.0092,8,cap=False),['#d8ac68','#a87840','#e8c488'][j]))
    G.append((*tub([c+[-.026,0,.050],c+[.0,-.014,.072],c+[.030,0,.050],c+[.0,.014,.034],c+[-.026,0,.050]],.0078,7),RO));pon('CuerdaMonte',*une(G),'tela',{'root':1},col)
    # cencerro de su cabra, colgado del cinturon por delante a la derecha
    p=V3(-.098,y-.150,z+.075);H=cadena('cenc','pelvis',[p,p+[0,-.006,-.05],p+[0,-.008,-.105]],r=.028,g=7,k=8,kf=.4,d=.9,c=64);G=[]
    pr=[(0,.0),(.016,-.001),(.022,-.010),(.026,-.040),(.034,-.066),(.037,-.070),(.032,-.069),(.024,-.040),(0,-.030)];m=18;q=p+V3(0,-.010,-.034);V=np.array([q+V3(cos(t)*r*1.15,sin(t)*r*.80,h) for r,h in pr for t in np.linspace(0,2*pi,m,endpoint=False)]);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(len(pr)-1) for j in range(m)];F=[f[::-1] for f in F] if (nrm(V,F)*(V-q-[0,0,-.04])).sum(1)[:m*5].mean()<0 else F
    C=np.tile(hx(OR),(len(V),1));k=np.repeat(np.arange(len(pr)),m);C[(k==3)]=hx(ON);C[k>6]=hx('#5a3410');G=[(V,F,C),(*bola(q+[0,0,-.074],.0105,7,10),ON),(*aro(q+[0,0,.004],rot(90),.009,.0032,16,6),OR)];pon('Cencerro',*une(G),'metal',H,col);pon('CorreaCencerro',*tub([p+[0,.012,.030],p+[0,-.004,0],q+[0,0,.010]],.0085,8,forma=lambda q:(1.3,.5)),RO,'cuero',H,col)
def monte(col):
    # vendas rojas y crema en las espinillas, rodilleras de cuero con correas y crampones de laton
    for s,n in((1,'L'),(-1,'R')):
        k,t=hue('lowerleg01.'+n,0),hue('foot.'+n,0);kn=k+V3(s*.004,-.062,.010);v=Vol(kn-.10,kn+.10,.0045);e=v.ell(kn+[0,.018,0],(.064,.052,.070));v.mas(np.maximum(np.maximum(e,-v.ell(kn+[0,.030,0],(.056,.050,.062))),v.P[...,1]-(kn[1]+.022)));v.mas(v.ell(kn+[0,-.028,0],(.030,.012,.034)),.012);V,F=v.malla();N=nrm(V,F);C=mix(hx('#6e4226'),hx('#b07642'),np.clip(N[:,2]*.6+.5,0,1));r=np.hypot((V[:,0]-kn[0])/.064,(V[:,2]-kn[2])/.070);C[r>.84]=hx(ON);H={'lowerleg01.'+n:.55,'upperleg02.'+n:.45};pon('Rodillera.'+n,V,F,C,'cuero',H,col);G=[]
        for dz in(.036,-.036): G.append((*tub([k+V3(sin(a)*.082,.006-cos(a)*.080,dz+.010) for a in np.linspace(.75,2*pi-.75,26)],.0088,7,forma=lambda q:(.45,1.2)),CU))
        pon('CorreasRod.'+n,*une(G),'cuero',H,col)
    # brazal de cuero en la muneca izquierda con tres medias lunas
    a,b=hue('lowerarm01.L',0),hue('lowerarm02.L',1);d=nor(b-a)
PARTES=[manta,cinto,monte]
