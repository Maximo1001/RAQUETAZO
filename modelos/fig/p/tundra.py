cuerpo('tundra',g='m',mus=1,peso=.66,pier=-.35,hom=.85,cint=-.15,H=.322,piel='#86b8e4',piel2='#4e80b8',mano=1,baj=.05)
cabeza(mand=1.30,menton=1.12,nariz=1.45,narizx=1.7,labio=1.1,oreja_l=.02,ceno=.8,pomulo=.7,moflete=1.05)
BL,B2,B3,AZ,A2,A3,RO,R2,R3,TU,T2,TC,OR,ON,CU,C2,ME,M2,CR,CN,CN2='#f4f7ff','#c4d2ec','#ffffff','#86b8e4','#4e80b8','#b8dcf8','#e2543c','#a83424','#ff8a68','#1f8a94','#14606c','#58d8d0','#f0b83c','#a8781e','#7c4c2c','#4c2c1a','#d2d8e8','#8088a4','#f4ead2','#584e74','#8a80aa'
# ---- cabellera y barba de nieve: mechones por capas alrededor de la cara, cuernos y carambanos
casco(lo=.80,lat=.42,nuca=.12,vol=.10,surcos=12,col=B2);rg=np.random.default_rng(7)
def mec(a,u,l_,w_,lev,c_,cae=.8,rz=.16): r=sobre(a,u,rz);d=nor(np.array([np.sin(np.radians(a))*np.cos(lev),-np.cos(np.radians(a))*np.cos(lev),np.sin(lev)]));gordo([r-d*.03,r+d*l_*.35,r+d*l_*.72-[0,0,cae*l_*.18],r+d*l_-[0,0,cae*l_*.48]],w_,w_*.60,col=c_,pt=B3 if c_!=B3 else B2,g0=.55,g1=.95,n=8,punta=.18)
for u,n_,l_,w_,lev in((.99,6,.105,.048,1.15),(.94,11,.110,.048,.80),(.86,14,.105,.046,.45),(.76,15,.105,.046,.15),(.64,15,.110,.046,-.15),(.50,14,.120,.046,-.40),(.36,13,.130,.046,-.60),(.22,11,.130,.044,-.75)):
    for i in range(n_):
        a=(360*i/n_+u*640+rg.uniform(-7,7)+180)%360-180
        if u<.74 and abs(a)<56: continue
        if u<.86 and abs(a)<34: continue
        mec(a,u,l_*rg.uniform(.85,1.18),w_*rg.uniform(.9,1.12),lev+rg.uniform(-.1,.1),[BL,B2,BL,B3][rg.integers(4)])
for a in(-40,-24,-8,10,26,42): mec(a,.80,.085,.036,-.05,BL if a%4 else B2,cae=1.3,rz=.17)
barba2((BL,B2,B3),largo=.15,ancho=.36,ini=.40,vol=1.5,bigote=.10,cae=.045,punta_=.3,w=.034,capas=4,mosca=True)
for s in(1,-1):
    for i,u in enumerate((.50,.40,.30,.20)): p=en(s*.335,u,.02);gordo([p,p+[s*.034,-.014,-.012],p+[s*.052,-.006,-.050],p+[s*.044,.0,-.090]],.036,.022,col=BL if i%2 else B2,pt=B3,n=7,punta=.2)
    trenza(f'tr{s}',[en(s*.30,.20,.05),en(s*.31,.08,.075),[s*.155,-.100,-.06],[s*.150,-.105,-.20]],.019,BL,nud=9,gc=OR);cab([(*torno(en(s*.31,.08,.075)+[0,0,-.01],[(-.010,.023),(0,.026),(.010,.023)],12),OR)],f'anT{s}','metal')
    L=spl(np.array([sobre(s*58,.86,.10),sobre(s*66,.88,.20)+[s*.015,.01,.02],sobre(s*66,.92,.24)+[s*.050,.01,.075],sobre(s*60,.96,.20)+[s*.040,-.01,.150]]),26);v,f,t,a=tubo(L,lambda t,q:(.042*(1-t)**.75+.002)*(1+.07*np.abs(np.sin(t*30))),up=(0,1,0),m=11);cab([(v,f,np.where((t>.74)[:,None],hx('#2e2844'),np.where((np.abs(np.sin(t*30))<.34)[:,None],hx('#3e3658'),np.where((np.cos(a)>.3)[:,None],hx(CN2),hx(CN))))),(*tubo([L[7],L[9]],.0355,m=12)[:2],OR)],'cuerno','plas')
    p=en(s*.110,.150,.010);cab([(*tubo([p+[0,.008,-.010],p+[s*.004,-.010,.010],p+[s*.006,-.010,.034]],lambda t,q:.0105*(1.02-t)**.7,up=(0,1,0),m=8)[:2],B3)],'colmillo','brillo')
    for j in range(4): p=en(s*(.055+.045*j),.535+.010*j-.006*j*j,.010);gordo([p,p+[s*.012,-.022,.016],p+[s*(.034+.005*j),-.018,.026-.006*j]],.022,.013,col=BL if j%2 else B2,pt=B3,n=6,punta=.15,ref=en(0,.5,-.2))
for i,(a,l_) in enumerate(((-70,.05),(-20,.035),(35,.045),(78,.055))): p=sobre(a,.60 if abs(a)>50 else .80,.27);cab([(*tubo([p,p-[0,0,l_*.5],p-[0,0,l_]],lambda t,q:.008*(1-t)+.0006,m=6)[:2],'#cdf0ff')],'caramb','brillo')
# ---- pelaje del cuerpo: brazos y pantorrillas en mechones solapados
Vc,Tc,Nc,wc_=cuerpo_t(1);cc_=coord(Vc,wc_);bt=np.where(cc_['bLw']>cc_['bRw'],cc_['bL'],cc_['bR']);bL_=cc_['bLw']+cc_['bRw'];pL_=cc_['pLw']+cc_['pRw'];pt_2=np.where(cc_['pLw']>cc_['pRw'],cc_['pL'],cc_['pR']);bajaD=np.tile([0,0,-1.],(len(Vc),1))
for s in 'LR':
    for k_ in 'bp': r=rama(s,k_);w_=cc_[k_+s+'w']>.4;bajaD[w_]=nor(r(2)-r(0))
ton=lambda q:mix(mix(np.tile(hx(BL),(len(q),1)),hx(B2)[None],.85*suave((ruido3(q,16)+.05)/.45)),hx(A3)[None],.4*suave((ruido3(q,12,5)-.2)/.4))
pelusa(Vc,Nc,wc_,lambda q:(((bL_>.5)&(bt>.06)&(bt<1.90))).astype(float),lambda q:.062,ton,lambda q:bajaD,n=560,nom='pelajeB',forma=(.72,1.9),alza=.42);pelusa(Vc,Nc,wc_,lambda q:((pL_>.5)&(pt_2>1.02)&(pt_2<1.96)).astype(float),lambda q:.066,ton,lambda q:bajaD,n=330,nom='pelajeP',forma=(.72,1.9),alza=.42,s=4)
# ---- chaqueton acolchado sin mangas, cremallera, bolsillos y cuello de piel
aco=lambda Q,c:np.where(bw(c)>.35,-1,.0055-np.abs(((c['z']/.155)%1)-.5)*.062)
def of_(Q,c): return .026+.018*np.abs(np.sin(c['z']/.155*PI_+PI_/2))**.6+(.028*np.exp(-((c['z']-.32)/.25)**2)*np.clip(-(Q[:,1]-cw0)/.10+.2,0,1))*(bw(c)<.4)
CQ=top(RO,z0=.02,manga=.10,cuello=-.060,off=of_,nom='chaqueton',dec=.50,arr=.5,sub=0,borde=.018,suav=8,bajo=(R2,.012,.020),puno=(R2,.013,.022),zonas=[(aco,R2),(lambda Q,c:np.where(bw(c)>.35,-1,Q[:,2]-Z(.80)),TU)])
costura(CQ,[frente(z,.0,.06) for z in(.98,.85,.7,.55,.4,.25,.10,.04)],.0062,ME,alto=.010,mat='metal',nom='cremallera',n=34);p,n_,_=sobre_prenda(CQ,frente(.72,0,.06));cose(CQ,[(*caja(p+[0,-.016,-.016],(.006,.004,.018)),OR)],nom='tirador',mat='metal',ref=p)
for s in(1,-1): bolsillo(CQ,s*.115,.42,.044,.046,R3,R2,solapa=TU,boton_=OR,alza=.012)
yn=bon('neck01')[1];pieles([[np.sin(a)*(.130+.02*abs(np.sin(a))),yn+.004-np.cos(a)*.118,Z(1.13)-.022*np.cos(a)] for a in np.linspace(0,2*PI_,19)[:-1]],.075,.019,(BL,B2,B3),n=24,filas=3,ce=[0,yn,Z(1.13)],nom='cuelloP',s=2,cae=.45,sal=.80)
# ---- bufanda de cuadros cruzada con flecos, cuerda de escalada, piolet, mosquetones
cud=lambda t,a,v:np.where(((np.floor(t*23.4)%2)==(np.floor((a+PI_)/(PI_/4))%2))[:,None],hx(TC),hx(CR))
costura(CQ,[[-.115,yn-.065,Z(1.10)],frente(.93,-.120,.06),frente(.76,-.055,.06),frente(.58,.025,.06),frente(.42,.105,.06),frente(.30,.165,.06)],.013,TC,alto=.040,alza=.012,nom='bufandaC',pat=cud,n=48);b=np.array([-.085,yn+.105,Z(1.14)]);[cinta(f'buf{i}','spine01',[b,b+[-.03+dx,.075,.0],b+[-.06+dx*2,.150,-.09],b+[-.07+dx*3,.170,-.25]],.050,TC,th=.18,seg=4,g=3,k=5,up=(0,.3,1),nn=15,m=9,c=1|2,pat=None,pt=CR) if 0 else cinta(f'buf{i}','spine01',[b,b+[-.03+dx,.075,.0],b+[-.06+dx*2,.150,-.09],b+[-.07+dx*3,.170,-.25]],.050,TC,th=.18,seg=4,g=3,k=5,up=(0,.3,1),nn=15,m=9,c=1|2,pt=CR) for i,dx in enumerate((0,.045))]
cinto(.06,CU,off=.062,alto=.026,heb='caja',heb_col=OR,tach=OR)
for i,(a,c_) in enumerate(((-1.35,OR),(-1.10,TC),(1.05,RO),(1.30,ME))):
    q=elipse(.02,.085)(a);v,f,_,_=tubo([q+[np.sin(z)*.004,np.sin(z)*.018,-.020+np.cos(z)*.032] for z in np.linspace(0,2*PI_,19)],.0058,up=(1,0,0),m=6,cap=False);fijo([(v,f,c_),(*tubo([q+[0,.017,-.036],q+[0,.017,-.010]],.0075,m=7)[:2],M2)],'spine05','mosqueton','metal')
q=elipse(.02,.115)(1.75);fijo([(*tubo([q+[.010*k_,np.sin(z)*(.064+.004*k_),-.050+np.cos(z)*(.078+.004*k_)] for z in np.linspace(0,2*PI_,29)],.0105,up=(1,0,0),m=7,cap=False)[:2],[NA_,'#f0903a'][k_%2] if 0 else ['#f0903a','#d8702a'][k_%2]) for k_ in range(-2,3)]+[(*tubo([q+[-.026,0,.024],q+[.026,0,.024]],.018,m=9)[:2],CR)],'spine05','cuerdaE','plas')
for sg,rot_ in((1,24),(-1,-24)):
    e=espalda(.62,0,.135);d=nor(np.array([sg*.42,0,.90]));x=nor(np.cross(d,[0,1,0]))*sg;t0,t1=e-d*.40,e+d*.36;L=[(*tubo([t0,t1],.0125,m=8)[:2],'#b8743e'),(*tubo([t0-d*.005,t0+d*.10],.0155,m=9)[:2],TU),(*tubo([t0,t0-d*.045],lambda t,q:.011*(1-t)+.0008,m=7)[:2],ME),(*torno(t1,[(-.030,.017),(.012,.017),(.016,.011)],10,alinea([0,0,1],d)),M2),(*tubo([t1,t1+x*.07+d*.004,t1+x*.145-d*.040],lambda t,q:.017*(1-t)**.7+.0012,up=(0,1,0),m=7)[:2],ME),(*tubo([t1,t1-x*.05,t1-x*.080-d*.006],lambda t,q:np.sqrt(1/((np.cos(q)/(.005+.004*(1-t)))**2+(np.sin(q)/(.012+.018*t))**2)),up=(0,1,0),m=8)[:2],ME)];fijo(L,'spine02','piolet','metal')
# ---- pantalon de montana con refuerzos y vuelta de piel, manazas y pies azules
PN=pant(TU,z1=.10,t1=1.06,off=.026,ancho=(.6,.5,.012),sim=True,dec=.36,zonas=[(lambda Q,c:np.where(c['pLw']+c['pRw']>.3,.010-np.abs(np.abs(Q[:,0])-.155),-1),T2)]);aro('p',1.04,.018,.014,OR,alto=.024)
for s,x in((1,'L'),(-1,'R')): parche(PN,lambda Q,c,x=x:np.where((Q[:,1]<bon('lowerleg01.'+x)[1]+.01)&(c['p'+x+'w']>.4),.050-np.maximum(np.abs(Q[:,0]-rama(x,'p')(.90)[0]),np.abs(Q[:,2]-rama(x,'p')(.90)[2])*.8),-1),.009,T2,canto=OR,nom=f'rod{s}')
garras('#e4ecfa',.026);vendas('b',1.76,1.90,RO,n=4,g_=.010);piesE(AZ,A2,'#e4ecfa',ancho=1.36,largo=1.14,alto=1.30)
termina();caraw(**{**HOMBRE,**dict(ojo=('#7a4a00','#f0a828','#fff0a0'),ceja='#f4f7ff',cg=.001,cy=.54,ca=.01,eh=.080,R=.066,ew=.086,labio='#3a5e94',boca1='#1e2a50',linea='#3a5e94',pliegue='#5a8cc8',nariz='#2e5490',rubor=.5,bs='sonrisa',bw=.12)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'tundra')
