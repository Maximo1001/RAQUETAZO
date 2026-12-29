cuerpo('shishi',g='m',mus=.55,peso=.45,pier=.15,hom=.28,cint=.0,H=.360,piel='#e8b48a',mano=.75)
RO,R2,R3,OR,ON,O3,NA,N2,BL,B2,VE,V2,V3,TU,T2,AZ,RS,NE,ME='#de3230','#94202a','#ff7a5c','#f4b834','#b07818','#ffe48a','#f47a2a','#b84e1a','#fdf7ea','#dccfb8','#2f9e5a','#1c6438','#8ae078','#3cc4cc','#1c7c8c','#3a62d0','#ff8cae','#1c1322','#d4dcec'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.42);yn=bon('neck01')[1];rg=np.random.default_rng(4)
# ---- mascara de leon de feria: frente bombeada, ojos enormes con parpado, nariz verde, morro con labios y mandibula batiente
e=Esc(.0066);e.elip(E3(0,.022,.185),E3(.146,.128,.118),RO,k=.03).elip(E3(0,-.060,.225),E3(.116,.070,.060),RO,k=.04).elip(E3(0,-.086,.124),E3(.112,.070,.042),RO,k=.03)
for s in(1,-1): e.elip(E3(s*.066,-.092,.196),E3(.050,.036,.050),OR,k=.010);e.elip(E3(s*.066,-.112,.196),E3(.040,.034,.040),OR,k=.006).resta();e.elip(E3(s*.078,-.100,.132),E3(.046,.044,.034),R3,k=.018)
e.cap([E3(-.112,-.080,.104),E3(-.060,-.142,.100),E3(0,-.156,.100),E3(.060,-.142,.100),E3(.112,-.080,.104)],[.016*H_]*5,OR,k=.010,n=20);e.elip(E3(0,-.060,.066),E3(.104,.090,.034),R2,k=.006).resta()
V,Tq=e.malla(6400);N=norm_(V,Tq);C=e.colores(V,.006);u=V/H_;x=np.abs(u[:,0]);sel=np.abs(C-hx(RO)).sum(1)<.06
for r in(.030,.050): C[sel&(np.abs(np.hypot(x-.104,u[:,2]-.262)-r)<.0055)]=hx(OR)
C[sel&(np.hypot(x-.104,u[:,2]-.262)<.014)]=hx(TU);C[sel&(x<.0065)&(u[:,2]>.235)]=hx(OR);C[sel&(np.abs(x-.026-.10*np.clip(u[:,2]-.24,0,1))<.0045)&(u[:,2]>.235)]=hx(VE);en_cabeza(V,Tq,C,'mascara','brillo')
j=Esc(.0062);j.elip(E3(0,-.062,.036),E3(.102,.086,.032),RO,k=.02);j.cap([E3(-.104,-.070,.058),E3(-.058,-.134,.056),E3(0,-.148,.056),E3(.058,-.134,.056),E3(.104,-.070,.058)],[.0145*H_]*5,OR,k=.010,n=20);j.elip(E3(0,-.060,.066),E3(.088,.070,.020),R2,k=.006).resta();Vj,Tj=j.malla(2200);Cj=j.colores(Vj,.005);Cj[(np.abs(((Vj[:,0]/H_)/.034)%1-.5)<.10)&(Vj[:,2]/H_<.030)]=hx(OR);en_cabeza(Vj,Tj,Cj,'quijada','brillo','man');gestos(man=E3(0,.010,.080),par=E3(0,-.098,.196))
cab([(*elip(E3(0,-.050,.076),E3(.098,.084,.016),9,18),R2)],'paladar','piel');v,f,t,a=tubo(spl([E3(0,-.030,.058),E3(0,-.100,.066),E3(0,-.160,.058),E3(0,-.196,.020)],14),lambda t,q:np.sqrt(1/((np.cos(q)/(.010*H_))**2+(np.sin(q)/((.046-.020*t**3)*H_))**2)),up=(0,0,1),m=10);en_cabeza(v,tri_(f),np.where((np.abs(np.sin(a))<.16)[:,None],hx('#c83a68'),hx(RS)),'lenguaS','brillo','man')
for i,t in enumerate(np.linspace(-1.12,1.12,9)): p=E3(np.sin(t)*.098,-.052-np.cos(t)*.092,.0);R=giro(0,0,np.degrees(t));cab([(*caja(p+[0,0,.084*H_],np.array([.0098,.0075,.0125])*H_,R,.35),BL)],'dientesS','brillo');v,f=caja(p*[.95,.97,1]+[0,0,.066*H_],np.array([.0094,.0070,.0100])*H_,R,.35);(en_cabeza(v,tri_(f),BL,'dientesJ','brillo','man') if abs(i-4)>1 else None)
for s in(1,-1):
    v,f=tubo([E3(s*.082,-.108,.094),E3(s*.084,-.114,.068),E3(s*.082,-.108,.044)],lambda t,q:.0125*H_*(1.03-t)**.6,m=9)[:2];cab([(v,f,O3)],'colmS','brillo')
    ojo3(E3(s*.0665,-.100,.196),.0415*H_,(s*.20,-1,.0),'#fffdf6','#2a78d0','#8ad4ff',tam=.86,parp=OR,parp2=O3,ceja=10,lad=s,sube=.44,baja=.72)
    for j in range(7): q=-.95+j*.32;c=E3(s*.0665,-.128,.196);d=np.array([s*np.sin(q),-.45,np.cos(q)*.9]);cab([(*tubo([c+d*.040*H_*[1,.2,1],c+d*.058*H_,c+d*.074*H_+[0,-.006,.004]],lambda t,qq:.0052*H_*(1.03-t),m=6)[:2],BL if j%2 else NE)],'pestS','pelo')
    P_=[(*elip(E3(s*.066,-.104,.262)+E3(s*(-.036+.018*j),-.008+.004*abs(j-2),.010*np.cos((j-2)*.6)),(.0165*H_,)*3,7,11),[BL,VE,BL,VE,BL][j]) for j in range(5)];cab(P_,'cejaS','pelo')
    v,f=elip(E3(s*.028,-.148,.146),E3(.018,.015,.016),8,12);cab([(v,f,VE)],'aletaS','brillo');cab([(*elip(E3(s*.030,-.160,.143),E3(.0085,.006,.0075),6,9),V2)],'aletaS2','piel')
    c=E3(s*.098,-.128,.128);sp_=[(np.cos(q)*r,np.sin(q)*r) for q,r in zip(np.linspace(0,3.4*PI_,26),np.linspace(.026,.004,26))];R=alinea([0,0,1],nor([s*.55,-1,.1]));cab([(*tubo([c+R@(np.array([x_*s,y_,.004])*H_) for x_,y_ in sp_],.0048*H_,m=6)[:2],OR)],'vol_','metal')
    b=E3(s*.128,.010,.262);k=f'orS{s}';orejaT(k,b,[s*.95,-.05,.38],[s*.10,-1,.30],.092*H_,.046*H_,RO,OR,pf=lambda t:np.sin(PI_*np.clip(t*.72+.24,0,1))**.7,hueco=.4,borde=BL,pt=None,cad=dict(g=2,k=13));q=b+nor([s*.95,-.05,.38])*.098*H_;v,f,c_=une([(*elip(q+[0,0,-.012],(.014,)*3,7,11),OR),(*tubo([q+[0,0,-.02],q+[s*.004,0,-.050],q+[s*.004,0,-.085]],lambda t,qq:.013*np.sin(PI_*np.clip(t*.7+.28,0,1))+.001,m=8)[:2],RO)]);mete('borlaO',v+O,f,c_,'tela',None,wc=reparte(k+'_',v+O))
cab([(*elip(E3(0,-.152,.156),E3(.030,.026,.024),10,15),VE),(*elip(E3(-.010,-.174,.166),E3(.008,.004,.005),6,8),'#c8ffd8')],'narizS','brillo')
p=E3(0,-.128,.262);R=giro(68);cab([(*torno(p,[(-.008,.030),(.002,.033),(.008,.028)],24,R),OR)]+[(*elip(p+R@np.array([np.cos(q)*.034,np.sin(q)*.034,.002]),(.0065,)*3,6,9),[RO,VE,TU][i%3]) for i,q in enumerate(np.arange(12)*PI_/6)],'marcoS','metal');cab([(*torno(p,[(.004,.0265),(.0065,.0255),(.007,0)],24,R),ME),(*tubo([p+R@np.array(q) for q in([-.012,.006,.009],[-.002,.016,.009])],.0026,m=5)[:2],'#ffffff'),(*tubo([p+R@np.array(q) for q in([-.006,-.004,.009],[.010,.010,.009])],.0018,m=5)[:2],'#ffffff')],'espejoS','brillo')
L=spl([E3(0,-.060,.284),E3(0,-.078,.340),E3(0,-.062,.400)],18);v,f,t,a=tubo(L,lambda t,q:.0265*H_*(1-t)**.7+.002,up=(1,0,0),m=12);cab([(v,f,np.where((np.sin(t*24+a)>.2)[:,None],hx(OR),hx(O3)))],'cuernoS','metal')
# ---- melena de flecos en cinco coronas, pompones
P_=[];CS=[(BL,OR,NA),(OR,VE,BL),(NA,BL,RO),(BL,TU,OR),(OR,RO,NA)]
for r_,(a0,u0,l_,w_) in enumerate(((112,.98,.120,.021),(100,.86,.150,.023),(90,.70,.165,.024),(86,.52,.165,.024),(84,.34,.150,.023),(82,.18,.120,.021))):
    n_f=22
    for i in range(n_f):
        a=(-180+(i+.5*(r_%2))*360/n_f);
        if abs(a)<180-a0 and r_>0: continue
        ar=np.radians(a);o=np.array([np.sin(ar),-np.cos(ar),0]);zz=.300*u0;rx=.150*np.sqrt(max(.05,1-((zz-.185)/.125)**2)) if zz>.185 else .142;b=E3(o[0]*rx,.022+o[1]*rx*.90,zz);kk=l_*rg.uniform(.85,1.15);P_.append((*tubo(spl([b-o*.02,b+o*kk*.30+[0,0,.022],b+o*kk*.58+[0,0,-kk*.18],b+o*kk*.62+[0,0,-kk*.72]],7),lambda t,q,w_=w_:(w_*np.clip(np.sin(PI_*np.clip(t*.66+.30,0,1)),0,1)**.8+.0012)*np.sqrt(1/((np.cos(q)/.30)**2+np.sin(q)**2)),up=tuple(o+[0,0,.5]),m=6)[:2],CS[r_%5][i%3]))
cab(P_,'melenaS','pelo');PM=[]
def pompon(c,r,k1,k2,n=46):
    L=[(*elip(c,r*.74,7,11),k2)]
    for i in range(n): z=1-2*(i+.5)/n;q=i*2.39996;s_=np.sqrt(1-z*z);d=np.array([s_*np.cos(q),s_*np.sin(q),z]);L.append((*tubo([c+d*r*.5,c+d*r*rg.uniform(.92,1.10)],lambda t,qq:r*.23*(1-.5*t),m=4)[:2],[k1,k1,k2][i%3]))
    return L
for a,k1,k2 in((-58,TU,T2),(-28,RS,RO),(28,V3,VE),(58,OR,NA)): ar=np.radians(a);PM+=pompon(E3(np.sin(ar)*.096,-.030-np.cos(ar)*.020,.312-.030*abs(np.sin(ar))**2),.028*H_,k1,k2)
cab(PM,'pompS','pelo')
# ---- cuerpo: malla de escamas pintadas y filas de flecos; pechera con borlas y cascabel
esc=lambda Q,k:np.hypot(((Q[:,0]/.060+.5*(np.floor(Q[:,2]/.050)%2))%1-.5)*.060,((Q[:,2]/.050)%1-.62)*.050)
MS=top(RO,z0=-.06,manga=1.70,cuello=-.025,off=.012,arr=.5,dec=.36,sub=1,nom='mallaS',zonas=[(lambda Q,c:np.where(bw(c)<.4,.0045-np.abs(esc(Q,0)-.024)-.02*(((Q[:,2]/.050)%1)>.70),-1),OR),(lambda Q,c:np.where(bw(c)>.35,.0095-np.abs((bz(c)*.26/.058)%1-.5)*.058,-1),OR)])
PS=pant(OR,z1=-.02,t1=1.80,off=.016,ancho=(.8,.7,.024),sim=dict(frames=12,sobra=.05,rig=10,grav=.5),dec=.38,sub=1,nom='panS',zonas=[(lambda Q,c:np.where(pz(c)>.02,.0085-np.hypot((((np.arctan2(Q[:,1]-cw0,Q[:,0]-np.sign(Q[:,0])*.105)*.105)/.062+.5*(np.floor(Q[:,2]/.058)%2))%1-.5)*.062,((Q[:,2]/.058)%1-.5)*.058),-1),RO)])
def fila(cen,rx,ry,l_,n_,cs,w_=.0165,ab=.30,cae=1.): 
    L=[]
    for i in range(n_): a=i/n_*2*PI_;o=np.array([np.sin(a),-np.cos(a),0]);b=cen+o*[rx,ry,0];L.append(pluma1(b,o*(ab+.10*np.sin(i*2.7))+[.10*np.sin(i*1.9),0,-cae],o,l_*(1+.12*np.sin(i*2.3)),w_,cs[i%len(cs)],pt=cs[(i+1)%len(cs)] if i%2 else None,curva=-.14,m=5,tp=.72))
    return L
def aroF(cen,rx,ry,k_,g=.0085): return (*tubo([cen+np.array([np.sin(a)*rx,-np.cos(a)*ry,0]) for a in np.linspace(0,2*PI_,33)],g,up=(0,0,1),m=6,cap=False)[:2],k_)
for z,l_,hh,cs in((.92,.135,'spine01',(BL,OR,NA)),(.62,.125,'spine02',(VE,BL,OR)),(.34,.120,'spine04',(NA,OR,BL)),(.06,.150,'spine05',(BL,RO,OR,VE))):
    e_=elipse(z,.030);q=e_(0);q2=e_(PI_);c=np.array([0,(q[1]+q2[1])/2,q[2]]);rx,ry=e_(PI_/2)[0],(q2[1]-q[1])/2;v,f,k_=cierra2(fila(c,rx,ry,l_,34,cs));fijo([(v,f,k_)],hh,'flecoT','pelo');fijo([aroF(c+[0,0,.004],rx*1.01,ry*1.01,OR)],hh,'galonT','metal')
for s in 'LR':
    for k,ts,l_,rr,n_ in(('b',(.42,.80,1.24,1.60),.090,(.080,.074,.066,.060),18),('p',(.42,.74,1.14,1.46,1.76),.105,(.118,.108,.088,.082,.076),20)):
        fn=rama(s,k)
        for j,(t_,r) in enumerate(zip(ts,rr)):
            d=nor(fn(min(2,t_+.1))-fn(t_-.1));R=alinea([0,0,-1],d);cs=[(BL,OR,NA),(VE,BL,OR),(NA,O3,BL),(BL,TU,OR),(OR,BL,RO)][j];L=[((v@R.T)+fn(t_),f,c) for v,f,c in fila(np.zeros(3),r,r,l_,n_,cs,w_=.0165)];v,f,c=cierra2(L);v2,f2,c2=aroF(np.zeros(3),r,r,RO if j%2 else OR,.0075);h=(('upperarm01.','lowerarm01.') if k=='b' else ('upperleg01.','lowerleg01.'))[int(t_>1)]+s;fijo([(v,f,c),(v2@R.T+fn(t_),f2,c2)],{h:1},'flecoM','pelo')
p=frente(.80,0,.060);fijo([(*elip(p+[0,-.026,-.030],(.031,.031,.029),11,16),OR),(*tubo([p+[np.cos(q)*.0315,-.026+np.sin(q)*.0315,-.028] for q in np.linspace(0,2*PI_,29)],.0038,up=(0,0,1),m=5,cap=False)[:2],ON),(*caja(p+[0,-.053,-.040],(.020,.004,.0032),None,.3),NE),(*elip(p+[0,-.055,-.040],(.0065,.004,.0065),6,9),NE),(*tubo([p+[0,-.012,.006],p+[0,.0,.035]],.0085,m=8)[:2],ON)],'spine01','cascabelS','metal')
rib=[[np.sin(t)*.120,yn-.006-np.cos(t)*.122,Z(1.155)-.020*np.cos(t)] for t in np.linspace(0,2*PI_,30,endpoint=False)];ribete(rib,.0235,VE,cier=True,m=10,nom='cuerdaS',pat=lambda t,a,v:np.where((np.sin(t*2*PI_*14+a*2)>.2)[:,None],hx(VE),hx(O3)))
# ---- faldon-lengua bordado, guantes blancos con botones, babuchas, cola de borlas
fd=lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((np.abs(((t*4)%1)-.5+.35*np.cos(np.degrees(a)/9))<.10)[:,None],hx(OR),np.where((np.floor(t*4)%2==0)[:,None],hx(AZ),hx(TU))));falda(.02,.52,.10,fd,ang=(-25,25),off=.046,nc=4,seg=3,n='del',filas=24,forro=R2,r=.05)
funda2('b',1.66,9,.0080,BL,nom='guanteS',suav=2,sub=0,dec=.8,alto_=(RO,.0110,.018));X['unas']=None
for s in 'LR':
    w=bon('wrist.'+s);k3=bon('finger3-1.'+s);k2=bon('finger2-1.'+s);k5=bon('finger5-1.'+s);d=nor(k3-w);kk=nor((k5-k2)-((k5-k2)@d)*d);n=np.cross(d,kk);n=n if n@(bon('finger3-3.'+s)-k3)<0 else -n;R=np.column_stack([kk,d,n]);p=w*.5+k3*.5+n*.0255;fijo([(*torno(p,[(-.004,.017),(.003,.018),(.006,.014),(.0065,0)],14,R),RO)]+[(*tubo([p+R@np.array([x_,-.018,-.002]),p+R@np.array([x_*1.2,.030,-.002])],.0030,m=5)[:2],NE) for x_ in(-.022,.022)],{'wrist.'+s:1},'botonG','brillo')
calza(VE,V2,punta=OR,talon=OR,vira=OR,cordon=None,cana=.050,alto=.022,ancho=1.14,mat='brillo',puntera=.024,afila=.7)
for s in 'LR':
    q=P[cuer][wf[s][cuer]>.5];xc=q[:,0].mean()+(.004 if s=='L' else -.004);y=q[:,1].min()-.036;z=q[:,2].min();L=[[xc,y+.030,z+.024],[xc,y-.010,z+.022],[xc,y-.040,z+.040],[xc,y-.046,z+.074],[xc,y-.024,z+.090]];v,f,t,a=tubo(spl(np.array(L),15),lambda t,q:np.interp(t,[0,.3,1],[.033,.026,.009]),up=(1,0,0),m=10);fijo([(v,f,np.where((t>.4)[:,None],hx(OR),hx(VE)))]+pompon(np.array([xc,y-.022,z+.100]),.020,RO,NA,26),{'foot.'+s:1},'puntaS','brillo')
cola([[0,0,0],[.02,.12,-.02],[.05,.24,.06],[.06,.30,.20],[.03,.30,.34]],.030,RO,seg=4,g=1,k=9,pr=lambda t:1+.12*np.sin(t*40),m=10,pat=lambda t,a,v:np.where((np.sin(t*40)>.2)[:,None],hx(OR),hx(RO)));b=espalda(.06,0,-.01)+[.03,.30,.34];L=[]
for i in range(26): z=.25+.75*((i%13)/12);q=i*2.39996;s_=np.sqrt(max(0,1-(z*.8)**2));d=np.array([s_*np.cos(q),s_*np.sin(q),z*.8]);L.append((*tubo(spl([b,b+d*.07+[0,0,.02],b+d*.13+[0,0,.0],b+d*.15+[0,0,-.045]],7),lambda t,qq:(.021*np.clip(np.sin(PI_*np.clip(t*.68+.28,0,1)),0,1)**.8+.001)*np.sqrt(1/((np.cos(qq)/.35)**2+np.sin(qq)**2)),m=6)[:2],[BL,OR,NA,RO][i%4]))
v,f,c=une(L);mete('borlaC',v,f,c,'pelo',None,wc=reparte('cola',v))
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=RO)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'shishi')
