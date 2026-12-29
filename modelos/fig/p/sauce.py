cuerpo('sauce',g='f',mus=.38,peso=.18,pier=.75,hom=-.10,cint=.5,H=.276,piel='#c89a66',piel2='#8c6238',mano=.45)
cabeza(mand=.90,menton=1.0,nariz=.85,narizx=1.05,labio=1.10,oreja_l=.02,pomulo=.8)
VE,V2,V3,V4,RS,R2,R3,MA,M2,M3,M4,OR,ON,BL,CR,TU,AZ='#4a9a3a','#2a6438','#84c840','#c4e868','#f49abc','#d0608e','#ffd4e2','#7a5230','#4e3220','#a87a48','#d0a468','#f0c44c','#b07e28','#fffaf4','#fff2cc','#5ad8c8','#3a8ad8'
# ---- orejas de hoja, frente con brotes, melena de sauce lloron con hojas a lo largo
orejaG(.170,.074,'#c89a66','#e0a878',z=.40,sube=.42,atras=.42,aros=((1,.50,.014),(-1,.50,.014)),oro=OR)
casco(lo=.82,lat=.44,nuca=.20,vol=.080,surcos=17,col=V2,peina=.3)
for s in(1,-1):
    for a,u1,w_,c_ in((6,.66,.034,VE),(20,.56,.036,V3),(35,.46,.036,VE),(52,.38,.034,V2)): gordo([sobre(s*2,.96,.09),sobre(s*a*.65,.88,.17),sobre(s*(a+4),.74,.195),sobre(s*(a+12),u1+.04,.185),sobre(s*(a+20),u1-.10,.195)],w_,.018,col=c_,pt=V4,g0=.55,g1=.95,n=12,punta=.22)
AN=(84,99,114,129,144,159,174,189,204,219,234,249,264,277);LG=(.50,.62,.70,.76,.80,.84,.82,.80,.84,.78,.74,.68,.60,.46);CO_=(VE,V2,V3,VE,V2,'#5cae3e')
melena2(AN,CO_,LG,'me',w=.040,th=.018,u0=.32,sal=.16,pt=V4,abre=.055,ond=.020,seg=5,n=15,g=5,g0=.62,s=3)
rg=np.random.default_rng(3);rh=np.random.default_rng(8)
for i,a in enumerate(AN):
    kn=f'me{i}';p=CADS[kn]['pts'];Q=spl(p,25);G_=[]
    for j in range(2,24,3): d=nor(Q[j+1]-Q[j]);o=nor(np.array([np.sin(np.radians(a)),-np.cos(np.radians(a)),0]));lt=np.cross(d,o)*(1 if j%2 else -1);G_.append(hoja1(Q[j]+o*.014,d+lt*.55+o*.12,o,.052,.0125,[V3,VE,V4,V2][(i+j)%4],nerv=V4 if (i+j)%3 else BL,m=4))
    v,f,c=une(G_);mete('hojasP',v,f,c,'tela',None,wc=reparte(kn,v))
# cornamenta de ramas con nudos, brotes, flores, nido con pajarillo y musgo en la base
AC=[];FL=[]
for s in(1,-1):
    b=sobre(s*30,.90,.05);tr=spl([b,b+[s*.040,-.006,.075],b+[s*.052,.010,.165],b+[s*.100,.010,.250],b+[s*.118,.004,.320]],18);rm=[(tr,.0165)]
    for i,o,l_ in((5,[s*.9,-.25,.45],.120),(9,[-s*.75,-.1,.75],.105),(12,[s*.9,.1,.35],.095),(15,[-s*.5,-.2,.8],.060)): p=tr[i];o=nor(o);rm.append((spl([p,p+o*l_*.5+[0,0,.004],p+o*l_*.85+[0,0,.030],p+o*l_+[0,0,.055]],9),.0095))
    for k_,(L,r_) in enumerate(rm):
        v,f,t,a=tubo(L,lambda t,q:r_*(1-.72*t)*(1+.13*np.sin(q*3+t*9)+.10*np.sin(t*34)),up=(0,-1,.1),m=9);AC.append((v,f,np.where((np.sin(a*3+t*9)>.35)[:,None],hx(M3),np.where((np.sin(a*3+t*9)<-.5)[:,None],hx(M2),hx(MA)))))
        e=L[-1];FL+=flor(e+[0,-.004,.004],.026 if k_%2==0 else .020,[RS,BL,R3][(k_+(s>0))%3],OR,N=nor([s*.25,-1,.35]))
        for j in range(3,len(L)-1,4): d=nor(L[j+1]-L[j]);sd=(-1)**(j//4);FL.append(hoja1(L[j],d*.5+np.array([sd*s*.7,-.35,.25]),[0,-1,.3],.036,.0115,[V3,VE,V4][j%3],nerv=V4,m=5))
cab(AC,'cuernos','tela');cab(FL,'flores','tela')
b=sobre(30,.90,.05);p=b+[.066,-.004,.176];cab([(*tubo([p+[np.cos(q*3.1)*(.030+.004*np.sin(q*2)),np.sin(q*3.1)*(.026+.004*np.cos(q*3)),-.012+.0055*q] for q in np.linspace(0,6.2,46)],.0055,m=5)[:2],M4),(*elip(p+[0,0,-.012],(.028,.024,.012),6,10),M3)],'nido','tela')
pj=p+[0,-.004,.024];cab([(*elip(pj,(.023,.027,.021),9,13),AZ),(*elip(pj+[0,-.008,-.004],(.0195,.022,.0165),8,12),BL),(*elip(pj+[0,-.016,.024],(.0178,.0172,.0168),9,13),AZ),(*tubo([pj+[0,-.032,.022],pj+[0,-.044,.019]],lambda t,q:.0055*(1-t)+.0006,m=7)[:2],'#ff9a2e'),(*tubo([pj+[0,.020,.004],pj+[0,.044,.016]],lambda t,q:np.sqrt(1/((np.cos(q)/.010)**2+(np.sin(q)/.004)**2)),up=(0,0,1),m=7)[:2],'#1f5a9a')]+[(*elip(pj+[s*.0115,-.0268,.027],(.0040,.0032,.0046),6,8),'#1a1420') for s in(1,-1)]+[(*elip(pj+[s*.0215,.006,.002],(.005,.018,.012),6,9),'#1f5a9a') for s in(1,-1)]+[hoja1(pj+[0,-.012,.038],[x,.2,1],[0,-1,0],.018,.005,TU,m=4) for x in(-.4,.0,.4)],'pajaro','plas')
FC=[]
for i,a in enumerate((-78,-56,-36,-17,0,17,36,56,78)): q=sobre(a,.835+.02*(i%2),.262);n_=nor(q-np.array([0,.02,.60*HC]));FC+=flor(q,.024+.007*(i==4),[RS,BL,R3][i%3],OR,N=n_);sd=np.cross(n_,[0,0,1]);FC+=[hoja1(q-n_*.008,sd*k_+[0,0,.25],n_,.034,.012,[VE,V3][i%2],nerv=V4,m=5) for k_ in(1,-1)]
cab(FC,'corona','tela');cab(musgo([sobre(24,.93,.09),sobre(34,.90,.10),sobre(44,.86,.11)],.022,(VE,V3,V4),7,1)+musgo([sobre(-24,.93,.09),sobre(-34,.90,.10),sobre(-44,.86,.11)],.022,(VE,V3,V4),7,2),'musgoC','tela')
# ---- corpino de hojas solapadas, escote de musgo, cuello de liana con gota de ambar
yn=bon('neck01')[1]
cr=lambda Q,c:np.where(bw(c)>.30,-1,np.minimum(Q[:,2]-Z(.02),Z(.84)+.022*np.sin(np.clip(np.abs(Q[:,0])/.13,0,1)*PI_)*(Q[:,1]<cw0+.03)-Q[:,2]))
CO=prenda('corpino',cr,.010,V2,suav=8,dec=.6,sub=0,borde=.010,forro=V2,pliegues=arruga(.2))
H_L=[]
for f_,z in enumerate((.80,.70,.60,.50,.40,.30,.20,.11)):
    e_=elipse(z,.016);nh=20-abs(f_-4)
    for i in range(nh):
        a=(i+.5*(f_%2))/nh*2*PI_;p=e_(a);o=nor((p-[0,cw0,p[2]])*[1,1,0]);H_L.append(hoja1(p+o*(.004+.0012*f_%2)+[0,0,.020],[o[0]*.12,o[1]*.12,-1.],o,.086,.0235,[VE,V3,V2,'#5cae3e',V3][(i*2+f_*3)%5],nerv=V4 if (i+f_)%4 else OR,curva=.06,m=5))
v,f,c=une(H_L);_,i=cKDTree(CO.V if hasattr(CO,'V') else [o_ for o_ in OB if o_['n']=='corpino'][0]['V']).query(v)
cose(CO,H_L,nom='hojasT',mat='tela')
fijo(musgo([[np.sin(a)*(abs(bon('upperarm01.L')[0])*.93),cw0-np.cos(a)*(.118),Z(.86)+.016*np.abs(np.sin(a))] for a in np.linspace(0,2*PI_,24,endpoint=False)],.022,(VE,V3,V4,V2),34,4,al=.8),'spine02','musgoE','tela')
F_=[]
for z,x,r_,c_ in((.86,.060,.034,RS),(.83,.115,.024,BL),(.88,.010,.024,R3),(.80,.020,.017,BL)): F_+=flor(frente(z,x,.044),r_,c_,OR,N=nor([x*2,-1,.3]))
fijo(F_,'spine02','florE','tela')
ribete([[np.sin(a)*.064,yn-.004-np.cos(a)*.068,Z(1.14)+.004*np.sin(a*9)-.010*np.cos(a)] for a in np.linspace(0,2*PI_,40,endpoint=False)],.0062,MA,m=7,cier=True,nom='lianaC',n=60);p=np.array([0,yn-.082,Z(1.085)]);fijo([(*tubo([p+[0,.006,.030],p+[0,0,.012],p,p+[0,.002,-.022]],lambda t,q:.0042+.012*np.sin(PI_*np.clip((t-.35)/.65,0,1))**1.0,m=10)[:2],'#ffae2e')]+[hoja1(p+[0,.004,.012],[s*.9,-.1,.35],[0,-1,0],.026,.008,V3,nerv=V4,m=5) for s in(1,-1)],'neck01','ambar','brillo')
# ---- falda: hojas largas detras, petalos en dos pisos, liana trenzada con flores
fo=lambda t,a,v:np.where((t>.86)[:,None],hx(V3),mix(hx(V2),hx(VE),t))
falda(.08,.74,.19,fo,ang=(26,334),off=.024,nc=13,seg=4,n='fal',filas=22,forro=V2,r=.04,nt=18,tabla=.010,dient=.06)
falda(.08,.34,.16,lambda t,a,v:mix(hx(R2),hx(RS),suave(t*1.6)),off=.032,nc=13,seg=2,n='pet',filas=12,forro=R2,r=.04,nt=18,tabla=.006)
def petalo(q,n_,l_,w_,c1,c2,giro_=0):
    R=alinea([0,0,1],n_);d=np.array([0,0,-1.])-n_*(-n_[2]);d=nor(d);x=np.cross(n_,d);d=nor(d+x*giro_);x=np.cross(n_,d);T_=np.linspace(0,1,9);U_=np.linspace(-1,1,7);an=w_*np.sin(PI_*np.clip(T_*.72+.10,0,1))**.8*(1-T_**9*.75);V_=np.concatenate([q+np.outer(T_*l_,d)+np.outer(an*u,x)+np.outer(.016*(1-u*u)*np.sin(PI_*T_)+.026*T_**3-.004*abs(u),n_) for u in U_]);F0=[(i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1) for i in range(6) for j in range(8)];n0=normales(V_,F0);F0=F0 if (n0@n_).mean()>0 else [f[::-1] for f in F0];tt=np.tile(T_,7);uu=np.repeat(U_,9);C_=mix(np.tile(hx(c1),(63,1)),hx(c2),suave((tt-.15)/.55));C_[(np.abs(uu)<.1)&(tt<.8)]=hx(c1);C_[tt>.95]=hx(BL);return (np.concatenate([V_,V_-n_*.004]),F0+[tuple(i+63 for i in f[::-1]) for f in F0],np.concatenate([C_,np.tile(hx(c1),(63,1))]))
A_=[]
for i in range(12): a_=i*30+15;q,n_=enfal('pet',a_,Z(.08)-.115,.008);A_.append(petalo(q,n_,.255,.066,R2,RS,.10*np.sin(i*2)))
for i in range(12): a_=i*30;q,n_=enfal('pet',a_,Z(.08)-.022,.014);A_.append(petalo(q,n_,.220,.062,RS,R3,.10*np.sin(i*2+1)))
cosef('pet',A_,'petalos','tela')
A_=[]
for i in range(26): a_=40+i*10.8;z_=Z(.08)-(.46+.10*(i%3));q,n_=enfal('fal',a_,z_,.007);d=nor(np.array([0,0,-1.])-n_*(-n_[2]));A_.append(hoja1(q,d+np.cross(n_,d)*.3*(-1)**i,n_,.115,.026,[V3,VE,V4,'#5cae3e'][i%4],nerv=V4 if i%4!=2 else BL,m=5))
cosef('fal',A_,'hojasF','tela')
e_=elipse(.09,.036);G_=[]
for j in range(3): G_.append((*tubo([e_(a)*1+np.array([np.sin(a),-np.cos(a),0])*.007*np.cos(a*9+j*2.09)+[0,0,.012*np.sin(a*9+j*2.09)] for a in np.linspace(0,2*PI_,55)],.0085,up=(0,0,1),m=5,cap=False)[:2],[MA,M3,VE][j]))
for i,a in enumerate((-.62,-.30,.04,.38,.70)): G_+=flor(e_(a)+np.array([np.sin(a),-np.cos(a),0])*.016,[.022,.026,.036,.026,.022][i],[BL,R3,RS,BL,R3][i],OR,N=nor([np.sin(a),-np.cos(a),.2]))
fijo(G_,'spine05','lianaF','tela');[cinta(f'lia{i}','pelvis',[e_(a)+[0,-.012,-.01],e_(a)+[.004,-.050,-.14],e_(a)+[-.004,-.075,-.27]],.0060,MA,th=1.,g=6,k=7,c=64,seg=2,nn=8) for i,a in enumerate((.24,-.16))]
for i,a in enumerate((.24,-.16)): k=f'lia{i}';Q=spl(CADS[k]['pts'],13);v,f,c=une([hoja1(Q[j],[.7*(-1)**j,-.1,-.6],[0,-1,0],.034,.011,[V3,VE,V4][j%3],nerv=V4,m=4) for j in range(2,12,2)]+flor(Q[-1],.020,RS,OR));mete('liaH',v,f,c,'tela',None,wc=reparte(k,v))
# ---- corteza: hombros con setas, antebrazos y piernas de madera con vetas, astillas, lianas y brotes
bk=[(lambda Q,c:.0045-np.abs(ruido3(Q*np.array([1,1,.22]),34))*.050,M2),(lambda Q,c:ruido3(Q*np.array([1,1,.30]),26,5)*.05-.022,M3)]
funda2('b',1.22,9,.007,MA,nom='cortB',suav=2,sub=0,dec=.55,zonas=bk,gl=.03);funda2('p',.62,2.10,.010,MA,nom='cortP',suav=2,sub=0,dec=.5,zonas=bk,gl=.03)
for s in 'LR':
    sg=1 if s=='L' else -1
    for k,t0_,r_,n_a,l0,hu in(('b',1.22,.040,9,.075,'lowerarm01.'),('p',.64,.076,11,.115,'upperleg01.')):
        fn=rama(s,k);d=nor(fn(t0_-.12)-fn(t0_+.12));x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x);G_=[]
        for i in range(n_a): q=i/n_a*2*PI_;o=x*np.cos(q)+y*np.sin(q);G_.append(pluma1(fn(t0_)+o*(r_+.004)-d*.030,d+o*.10,o,l0*(1+.45*np.sin(i*2.6)),.0165 if k=='b' else .026,[MA,M3,M2][i%3],pt=M4,curva=.04,m=5))
        fijo(G_,{hu+s:1},'astillas','tela')
    for k,a0,rr,rng,hu in(('b',0 if sg>0 else 2,.044,(1.30,1.90),'lowerarm01.'),('p',1 if sg>0 else 3,.066,(1.08,1.90),'lowerleg01.')):
        fn=rama(s,k);tt=np.linspace(*rng,22);pt=lambda x,e=0:fn(x)+(rr*(1.12-.30*(x-1))+e)*np.array([np.sin(x*11+a0),np.cos(x*11+a0),0]);G_=[(*tubo([pt(x) for x in tt],.0062,m=6)[:2],VE)]
        for j,x in enumerate(tt[2:-1:3]): o=nor(pt(x,.03)-pt(x));G_.append(hoja1(pt(x),o*.7+[0,0,.6*(-1)**j],o,.040,.013,[V3,V4,VE][j%3],nerv=V4,m=5))
        G_+=flor(pt(tt[10],.010),.018,RS if sg>0 else BL,OR,N=nor(pt(tt[10],.03)-pt(tt[10])));fijo(G_,{hu+s:1},'enreda','tela')
    fn=rama(s,'b');c=fn(.02)+np.array([sg*.012,0,.030]);G_=[]
    for i in range(9): q=-1.5+i*.375;G_.append(pluma1(c+np.array([-sg*.030,np.sin(q)*.050,.016]),[sg*(.9),np.sin(q)*.9,-.50+.05*np.cos(i*2)],[sg*.4,np.sin(q)*.3,1],.115+.018*np.sin(i*2.2),.026,[MA,M3,M2][i%3],pt=M4,curva=-.12,m=5))
    fijo(G_,{'upperarm01.'+s:1},'hombroC','tela');fijo(musgo([c+[-sg*.03,-.05,.016],c+[-sg*.03,0,.026],c+[-sg*.03,.05,.016]],.022,(VE,V3,V4),8,7),{'upperarm01.'+s:1},'musgoH','tela')
    if sg>0: fijo(setaG(c+[.010,-.030,.020],.030,.038,'#e4503a',inc=(14,14))+setaG(c+[.036,.006,.010],.022,.028,'#ff9a3e',inc=(-4,30))+setaG(c+[-.006,.026,.024],.018,.030,'#e4503a',inc=(-14,4)),{'upperarm01.'+s:1},'setasH','plas')
    else: fijo(flor(c+[-.012,-.034,.034],.030,RS,OR,N=nor([-.4,-.7,.8]))+flor(c+[-.036,.004,.026],.022,BL,OR,N=nor([-.7,-.2,.8])),{'upperarm01.'+s:1},'florH','tela')
pant(V2,z1=.06,t1=.60,off=.006,sim=None,arr=0,dec=.7,sub=0,nom='mallas')
piesE(MA,M2,M4,ancho=.92,largo=1.02,garra=.010,mat='tela')
for s in 'LR': r=rama(s,'p');fijo(musgo([r(1.92)+np.array([np.sin(a)*.040,-.004-np.cos(a)*.044,0]) for a in np.linspace(0,2*PI_,9)],.0145,(VE,V3,V4),11,3),{'foot.'+s:.5,'lowerleg01.'+s:.5},'musgoP','tela')
def mk(k,po,**q): return [po([(s*.255,.355),(s*.285,.325),(s*.268,.262),(s*.240,.312)],'#8ccc44',.9) for s in(1,-1)]+[po([(s*.215,.300),(s*.235,.285),(s*.225,.245),(s*.205,.275)],'#4a9a3a',.85) for s in(1,-1)]+[po([(0,.700),(.011,.665),(0,.615),(-.011,.665)],'#8ccc44',.9)]+[po([(s*.020,.665),(s*.040,.655),(s*.046,.625),(s*.026,.640)],'#4a9a3a',.85) for s in(1,-1)]
termina();caraw(ojo=('#2a6a1a','#8ad02a','#f8ffb0'),ceja='#2a6438',cg=.020,ct=.08,ca=.030,labio='#a04a4a',labio2='#cc7468',parpado='#a8d050',nariz='#8c6238',rub='#f07a6a',rubor=.32,bs='sonrisa',pest=1.2,pecas=4,marcas=mk)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'sauce')
