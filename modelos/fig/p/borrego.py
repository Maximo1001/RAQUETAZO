cuerpo('borrego',g='m',edad=.45,mus=1,peso=.55,pier=-.05,hom=.85,cint=.0,H=.300,piel='#7a4a30',piel2='#4e2c1c',mano=.9,baj=.06)
cabeza(mand=1.30,menton=1.20,nariz=1.45,narizx=1.6,labio=1.05,ceno=.75,pomulo=.7,oreja_l=.02)
LA,L2,L3,CN,C2,CU,CO,C3,TU,T2,OR,ON,NA,N2,RO,AZ='#fbf4ea','#d8cad0','#ffffff','#d8b888','#a07a4c','#7a4a2a','#4c2c1a','#b47a46','#247a86','#175660','#e8b43e','#a8761e','#e8682e','#a8401a','#c8362e','#58c8d8'
# ---- rizos de lana en la cabeza, patillas y barba corta rizada; cejas de lana
casco(lo=.82,lat=.44,nuca=.16,vol=.050,surcos=6,col=L2);G_=[];rg=np.random.default_rng(5)
def rizoL(p,o,r,c): 
    o=nor(o);x=nor(np.cross(o,[.1,.2,1]));y=np.cross(o,x);q=np.linspace(0,1.45*2*PI_,10);G_.append((*tubo([p+(x*np.cos(t)+y*np.sin(t))*r*(1-t/(1.9*2*PI_)*.92)+o*r*.55*(t/(2*PI_*1.55)) for t in q],r*.44,up=o,m=4)[:2],c));G_.append((*elip(p,(r*.9,r*.9,r*.7),4,6),L2))
for u,n_,r in((.99,4,.031),(.93,9,.031),(.84,13,.030),(.73,14,.030),(.61,14,.029),(.48,12,.029),(.35,10,.028),(.23,8,.027)):
    for i in range(n_):
        a=(360*i/n_+u*500+180)%360-180
        if u<.80 and abs(a)<48: continue
        if u<.55 and abs(a)<78: continue
        p=sobre(a,u,.13+.02*rg.uniform(-1,1));rizoL(p,p-np.array([0,.02,.5*HC]),r*rg.uniform(.88,1.15),[LA,L3,LA,'#eee2dc'][rg.integers(4)])
for s in(1,-1):
    for a,u in((.335,.42),(.33,.33),(.315,.24),(.285,.16),(.24,.095),(.18,.050),(.115,.022),(.045,.005)): p=en(s*a,u,.016);rizoL(p,p-np.array([0,.03,.3*HC]),.0215,LA if int(u*100)%2 else L3)
    for x,u in((.040,.500),(.082,.520),(.124,.530),(.164,.520),(.200,.495)): p=en(s*x,u,.010);rizoL(p,[s*.2,-1,.2],.0140,L3)
cab(G_,'rizos','pelo')
# ---- cuernos de carnero: espiral con anillos gruesos y casquillo de oro con cascabel
for s in(1,-1):
    c=np.array([s*.150,.030,.62*HC]);q=np.linspace(-.35,5.6,44);R_=np.interp(q,[-.35,5.6],[.098,.030]);L=np.stack([c[0]+s*(-.020+.105*((q+.35)/5.95)**1.1),c[1]+.020+np.sin(q)*R_*1.02,c[2]+.030+np.cos(q)*R_*1.10],1);v,f,t,a=tubo(L,lambda t,q_:(.046*(1-t)**.62+.004)*(1+.085*np.abs(np.sin(t*46))**.7),up=(1,0,0),m=12);cab([(v,f,np.where((np.abs(np.sin(t*46))<.42)[:,None],hx(C2),np.where((t>.90)[:,None],hx('#5a3a24'),hx(CN))))],'cuerno','plas');i=34;d=nor(L[i+1]-L[i-1]);cab([(*tubo([L[i]-d*.010,L[i]+d*.012],.0275,m=12)[:2],OR),(*tubo([L[i]-d*.004,L[i]+d*.006],.0295,m=12)[:2],ON),(*elip(L[i]+[s*.004,-.030,-.010],(.0145,.0145,.0145),8,11),OR),(*caja(L[i]+[s*.004,-.0435,-.014],(.0018,.003,.006)),'#2a1408')],'casquillo','metal')
orejaG(.125,.062,'#7a4a30','#c07a60',z=.36,sube=-.35,atras=.10,aros=((1,.70,.016),),oro=OR)
# ---- torso, zalea de lana sobre los hombros, correaje con cencerro y cuentas
torsoM('#7a4a30','#43241a','#a86a48',k=1.10,z0=.06)
yn=bon('neck01')[1]
for k_,(ra,z_,r_,n_) in enumerate(((.205,1.005,.046,24),(.165,1.075,.046,20),(.120,1.130,.040,15))):
    G_=[]
    for i in range(n_): a=i/n_*2*PI_+k_*.2;o=np.array([np.sin(a),-np.cos(a),0]);p=np.array([o[0]*(ra+.030*abs(o[0])),yn+.006+o[1]*ra*.80,Z(z_)+.030*abs(o[0])-.030*max(0,-o[1])]);rizoL(p,o+[0,0,.55],r_*rg.uniform(.85,1.12),[LA,L3,LA,'#eee2dc'][rg.integers(4)])
    fijo(G_,'spine01',f'zalea{k_}','pelo')
CR=torso_=[o for o in OB if o['n']=='torsoM'][0]
def psupT(p,al): kt=cKDTree(CR['V']);_,i=kt.query(p);nn=normales(CR['V'],CR['F']);return CR['V'][i]+nn[i]*al
def cincha(L,r,alto_,col,al=.006,pat=None,nom='cincha',m=8,n=60): 
    Q=spl(np.concatenate([L,L[:1]]),n+1);Q=np.array([psupT(q,al) for q in Q]);
    for _ in range(4): Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4
    v,f,t,a=tubo(Q,lambda t,q:np.sqrt(1/((np.cos(q)/r)**2+(np.sin(q)/alto_)**2)),up=lambda q:(q-[0,cw0,0])*[1,1,.1],m=m,cap=False);_,ix=cKDTree(CR['V']).query(v);mete(nom,v,f,np.tile(hx(col),(len(v),1)) if pat is None else pat(t,a,v),'plas',CR['w'][ix]);return Q
Q=cincha([[.13,yn,Z(1.05)],frente(.90,.110,.05),frente(.72,.045,.05),frente(.52,-.040,.05),frente(.34,-.110,.05),elipse(.24,.02)(-1.5),espalda(.40,-.10,.04),espalda(.66,.0,.04),espalda(.92,.10,.04)],.0065,.0185,CU,pat=lambda t,a,v:np.where((np.abs(np.sin(a))>.86)[:,None],hx(C3),hx(CU)));fijo([(*elip(Q[i]+[0,-.008,0],(.0085,.006,.0085),6,9),OR) for i in range(5,26,3)],'spine02','tachasC','metal')
p=Q[14]+np.array([0,-.024,-.030]);fijo([(*torno(p,[(-.044,.036),(-.036,.039),(-.006,.031),(.014,.022),(.020,.010),(.024,0)],18),OR),(*torno(p,[(-.026,.0385),(-.019,.0375)],18),ON),(*elip(p+[0,0,-.046],(.011,.011,.011),6,9),CO),(*tubo([p+[np.sin(t)*.012,0,.026+np.cos(t)*.013] for t in np.linspace(0,2*PI_,13)],.0045,up=(0,1,0),m=5,cap=False)[:2],ON)],'spine02','cencerro','metal')
G_=[]
for i in range(17): a_=-1.25+2.5*i/16;x=np.sin(a_)*.115;z=.99-(np.cos(a_)**1.6)*.17;G_.append((*elip(psupT(frente(z,x,.05),.012),(.0125 if i%4 else .017,)*3,6,9),[AZ,NA,C3][i%3] if i%4 else OR))
fijo(G_,'spine01','cuentas','plas')
# ---- brazos: brazaletes tejidos, munequeras de cuero con hebillas, vello de lana en el antebrazo
for t_,c_,g_ in((.50,AZ,.0085),(.57,NA,.0110),(.64,AZ,.0085)): aro('b',t_,.006,g_,c_,alto=g_*1.5)
funda2('b',1.22,1.82,.012,NA,nom='munequera',suav=3,dec=.6,sub=1,alto_=(CU,.009,.015),bajo=(CU,.009,.015),zonas=[(lambda Q,c:np.where(np.abs(bz(c)-1.52)<.13,(.5-np.abs(((bz(c)*9+Q[:,1]*9)%1)*2-1))*.02,-1),LA)])
# ---- capa de cuero con borde de lana, faja naranja, zurron y flauta
capa(1.20,CU,nc=9,seg=5,vuelo=.26,ang=(102,258),filas=26,dient=.045,z1_=1.0,forro=N2,tabla=.008,nt=17,off=.062,pat=lambda t,a,v:np.where((t>.90)[:,None],hx(LA),np.where((np.abs(t-.84)<.012)[:,None],hx(OR),np.where(((t>.66)&(t<.80)&(np.abs(((np.degrees(a)/12)%2)-1)<1-np.abs(t-.73)/.07))[:,None],hx(NA),np.where((ruido3(v,16,3)>.55)[:,None],hx(CO),hx(CU))))))
ribete([elipse(.15,.026)(a)+[0,0,.006*np.sin(a*5)] for a in np.linspace(0,2*PI_,40,endpoint=False)],.017,NA,cier=True,alto=.042,nom='faja',m=10,pat=lambda t,a,v:np.where((np.sin(a*4+t*9)>.55)[:,None],hx(N2),hx(NA)));cinto(.15,CU,off=.040,alto=.012,heb='placa',heb_col=OR,tach=None)
q=elipse(.10,.048)(-.50);[cinta(f'fj{i}','spine05',[q,q+[dx,-.018,-.13],q+[dx*1.7,-.012,-.30]],lambda t:.026+.020*t,NA,th=.20,seg=3,g=6,k=7,c=64,up=(0,-1,.1),nn=11,pt=LA) for i,dx in enumerate((-.022,.030))];fijo([(*elip(q+[0,-.004,.010],(.026,.020,.024),8,12),N2)],'spine05','nudoF','tela')
q=elipse(.06,.085)(1.20);fijo([(*elip(q+[0,0,-.050],(.044,.052,.056),10,14),C3),(*caja(q+[.012,0,-.010],(.040,.052,.018),None,.3),CU),(*elip(q+[.052,0,-.030],(.007,.012,.012),6,9),OR)],'spine05','zurron','plas');p=q+np.array([.010,-.010,.0]);fijo([(*tubo([p+[.0,-.030,-.04],p+[.006,-.040,.150]],.0095,m=9)[:2],'#d8a860')]+[(*tubo([p+[.0,-.030-.010*z,-.04+.19*z-.006],p+[.0,-.030-.010*z,-.04+.19*z+.006]],.0112,m=9)[:2],RO) for z in(.30,.62,.92)],'spine05','flauta','plas')
# ---- bombachos turquesa con greca, polainas de lana y pezunas herradas
pant(TU,z1=.15,t1=1.22,off=.024,ancho=(.85,.4,.026),sim=dict(frames=16,sobra=.045,rig=12,grav=.5),dec=.36,arr=1.2,forro=T2,zonas=[(lambda Q,c:np.minimum(pz(c)-1.02,1.10-pz(c))*.4,OR),(lambda Q,c:np.minimum(pz(c)-.94,.98-pz(c))*.4,OR)]);aro('p',1.20,.020,.014,CU,alto=.022)
for s in 'LR':
    r=rama(s,'p');G_=[]
    for j,t_ in enumerate((1.30,1.42,1.54,1.66)):
        n_=9;ra=.084-.006*j
        for i in range(n_): a=(i+.5*(j%2))/n_*2*PI_;o=np.array([np.sin(a),-np.cos(a),0]);rizoL(r(t_)+o*ra*np.array([1,1.05,0]),o+[0,0,.1],.0315*rg.uniform(.88,1.12),[LA,L3,LA,'#eee2dc'][rg.integers(4)])
    fijo(G_,{'lowerleg01.'+s:1},'polaina','pelo')
    for k_,t_ in enumerate((1.76,1.83,1.90)): aro('p',t_,.014,.0095,[NA,AZ,NA][k_],alto=.016,lados=s)
    q=P[cuer][(wf[s][cuer]>.5)];sg=1 if s=='L' else -1;cx=q[:,0].mean()+sg*.004;z0_=q[:,2].min();yb=bon('foot.'+s)[1];e=Esc(.0058);e.cap([[cx,yb+.004,z0_+.105],[cx,yb-.014,z0_+.060],[cx,yb-.044,z0_+.030]],[.046,.048,.050],'#4e2c1c',k=.02,n=7);[e.elip([cx+x*.026,yb-.068,z0_+.030],[.031,.062,.034],'#2c2230',k=.010) for x in(1,-1)];e.caja([cx,yb-.10,z0_+.03],[.0035,.060,.05],'#120c16',k=.004).resta();e.caja([cx,yb-.04,z0_-.058],[.3,.3,.060],'#120c16',k=.004).resta();v,t=e.malla(1400);fijo([(v,[tuple(i) for i in t],e.colores(v,.006))]+[(*tubo([[cx+np.sin(a)*.058,yb-.070-np.cos(a)*.062,z0_+.008] for a in np.linspace(-2.0,2.0,15)],.0062,up=(0,0,1),m=6)[:2],'#b8c0d4')],{'foot.'+s:1},'pezuna','plas');TAPA.append(('pie',s))
termina();caraw(**{**HOMBRE,**dict(ojo=('#7a4a00','#e8a828','#fff0a0'),pup=.42,ceja='#fbf4ea',cg=.001,cy=.53,eh=.066,R=.058,labio='#5a2e22',boca1='#3a1214',nariz='#3e2016',linea='#3e2016',pliegue='#5a3322',arrugas=1.3,rubor=.0,bs='seria')})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'borrego')
