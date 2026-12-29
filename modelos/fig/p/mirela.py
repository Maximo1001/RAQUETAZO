cuerpo('mirela',g='f',mus=.35,peso=.20,pier=.62,hom=-.12,cint=.48,H=.276,piel='#6e4a5e',piel2='#46304a',mano=.35)
cabeza(mand=.94,nariz=.92,narizx=1.15,labio=1.15,oreja_l=.02,pomulo=.75)
PE,P2,P3,BL,B2,B3,MO,M2,M3,M4,OR,ON,O3,CY,C2,LU,NE='#f2ecff','#c8bce6','#a490d4','#fdfaff','#dcd2f2','#b4a4dc','#4a34a0','#2c1e68','#8468dc','#c4b0ff','#f0c454','#a87c2c','#fff0b4','#7ae4ff','#38a0d8','#fff8d4','#1c1440'
yn=bon('neck01')[1]
def luna(c,R,r1,off,gr,col,rot_=0,n=40,ab_=2.35):
    """media luna maciza: arco exterior r1 e interior desplazado"""
    a=np.linspace(-ab_,ab_,n)+np.radians(rot_);T=np.linspace(0,1,n);V=[];an=gr;o=np.array([np.sin(np.radians(rot_)),np.cos(np.radians(rot_))])
    ex=np.stack([np.sin(a)*r1,-np.cos(a)*r1],1);w=off*np.cos((T-.5)*PI_)**.85;inn=ex*(1-(w/r1)[:,None]);md=(ex+inn)/2;h=gr*np.cos((T-.5)*PI_)**.6
    V=np.concatenate([np.c_[ex,0*h],np.c_[md,h],np.c_[inn,0*h],np.c_[md,-h]]);F=[(k*n+j,k*n+j+1,((k+1)%4)*n+j+1,((k+1)%4)*n+j) for k in range(4) for j in range(n-1)];V=V@np.asarray(R).T+c;n0=normales(V,F);F=F if (n0[n:2*n]@np.asarray(R)[:,2]).mean()>0 else [f[::-1] for f in F];return V,F,col
XZ=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)   # plano local xy -> xz mirando al frente
# ---- orejas largas con lunas, melena blanca de luna: raya al medio, mechones largos delante y cascada detras
orejaG(.165,.062,'#6e4a5e','#8a5a70',z=.42,sube=.34,atras=.50,aros=((1,.38,.013),(1,.56,.011),(-1,.38,.013),(-1,.56,.011)),oro=OR)
casco(lo=.82,lat=.44,nuca=.18,vol=.075,surcos=20,col=PE,peina=.9)
for s in(1,-1):
    for a,u1,w_,c_ in((6,.62,.034,PE),(20,.50,.036,P2),(37,.38,.034,PE)): gordo([sobre(s*2,.95,.09),sobre(s*a*.62,.90,.17),sobre(s*(a+5),.77,.205),sobre(s*(a+14),u1+.07,.19),sobre(s*(a+18),u1-.05,.175),sobre(s*(a+12),u1-.15,.20)],w_,.018,col=c_,pt=M4,g0=.62,g1=.95,n=13,punta=.16)
    for j,(a,l_) in enumerate(((60,.50),(72,.62))): k=f'pa{s}{j}';b=sobre(s*a,.44,.15);LK=[b,b+[s*.018,-.030,-.14],b+[s*.030,-.044,-.30],b+[s*.026,-.040,-.44*l_/.5],b+[s*.044,-.034,-l_]];cadena(k,'head',np.array(LK)+O,r=.022,g=4,k=6.5,kf=.6,d=.91,c=1|2|32);gordo([sobre(s*a*.8,.82,.12),sobre(s*a,.62,.17)]+LK,.032,.017,col=PE if j else P2,pt=M4,g0=.55,g1=.92,n=18,cad=k,punta=.16)
melena2((92,108,124,140,156,172,188,204,220,236,252,268),(PE,P2,PE,'#e2d8f8'),(.62,.76,.88,.96,1.0,1.02,1.02,1.0,.96,.88,.76,.62),'me',w=.046,th=.021,u0=.32,sal=.16,pt=P3,abre=.075,ond=.018,seg=6,n=20,g=4,g0=.5,s=5)
# corona de rayos de luna con estrella central y cadenillas sobre la frente, luna colgante
hc=np.array([0,.020,.83*HC]);AC=[(*tubo([hc+[np.sin(t)*.128,-np.cos(t)*.142,.006*np.cos(t)] for t in np.linspace(0,2*PI_,49)],lambda t,q:np.sqrt(1/((np.cos(q)/.0052)**2+(np.sin(q)/.0125)**2)),up=lambda q:q-hc,m=8,cap=False)[:2],OR)];GM=[]
for i in range(-6,7):
    t=i*.235;h=.092-.0062*abs(i)*1.6+(.012 if i%2==0 else -.022);b=hc+[np.sin(t)*.129,-np.cos(t)*.143,.010];d=nor([np.sin(t)*.32,-np.cos(t)*.20,1]);w_=.0125;x=nor([np.cos(t),np.sin(t),0]);AC.append((*tubo([b-d*.012,b+d*h*.45,b+d*h],lambda tt,q:np.sqrt(1/((np.cos(q)/.0042)**2+(np.sin(q)/(w_*(1-tt)**.85+.0006))**2)),up=tuple(np.cross(d,x)),m=8)[:2],OR if i%2==0 else O3));GM.append((*elip(b+d*(.012)+nor([np.sin(t),-np.cos(t),0])*.008,(.0062,.0050,.0082) if i%2 else (.0085,.006,.011),7,10),CY if i%2==0 else M4))
    if i%2==0: AC.append((*elip(b+d*(h+.010),(.0058,)*3,6,8),LU))
AC.append(luna(hc+[0,-.158,.036],XZ,.027,.017,.0042,OR,0));GM.append((*elip(hc+[0,-.158,.040],(.0098,.0075,.0098),8,12),CY));cab(AC,'coronaL','metal');cab(GM,'gemasC','brillo')
for s in(1,-1):
    for j,(a0,a1,h_) in enumerate(((12,62,.030),(0,40,.052))): Q=spl([hc+[s*np.sin(np.radians(a0))*.134,-np.cos(np.radians(a0))*.148,-.006],hc+[s*np.sin(np.radians((a0+a1)/2))*.142,-np.cos(np.radians((a0+a1)/2))*.156,-.006-h_],hc+[s*np.sin(np.radians(a1))*.140,-np.cos(np.radians(a1))*.150,-.006]],15);cab([(*tubo(Q,.0018,m=4)[:2],OR)]+[(*elip(Q[i],(.0042,)*3,5,7),LU if i%4 else CY) for i in range(1,14,2)],'cadenilla','metal')
# ---- halo: gran media luna con grabados, dos orbitas con planetas y siete estrellas que flotan
ch=np.array([0,yn+.150,Z(1.52)]);L=[luna(ch,XZ,.440,.096,.017,OR,180,n=56,ab_=2.55)]+[(*elip(ch+XZ@np.array([np.sin(a)*.392,np.cos(a)*.392,.018]),(.010,.006,.010),6,9),CY if i%2 else M4) for i,a in enumerate(np.linspace(-1.5,1.5,11)+PI_)] if 0 else [luna(ch,XZ,.440,.096,.017,OR,0,n=56,ab_=2.55)]
L+=[(*elip(ch+XZ@np.array([np.sin(a)*(.440-.048*np.cos(a*.6)),-np.cos(a)*(.440-.048*np.cos(a*.6)),.018]),(.0095,.0055,.0095),6,9),CY if i%2 else M4) for i,a in enumerate(np.linspace(-1.9,1.9,13))];fijo(L,'spine01','mediaLuna','metal')
fijo([(*tubo([espalda(.86,0,.02),ch+[0,-.03,-.42]],.0095,m=8)[:2],ON),(*torno(espalda(.86,0,.018),[(-.006,.036),(.006,.036),(.012,.026)],16,giro(-90)),OR),(*elip(espalda(.86,0,.034),(.018,.010,.018),8,12),CY)],'spine01','soporteL','metal')
for (r_,rx,rz,c_,n_,rg_) in((.500,12,24,CY,3,.0040),(.400,-14,-30,OR,2,.0040)):
    Rr=XZ@giro(rx,rz);fijo([(*tubo([ch+Rr@np.array([np.cos(t)*r_,np.sin(t)*r_,0]) for t in np.linspace(0,2*PI_,81)],rg_,m=5,cap=False)[:2],c_)]+[(*elip(ch+Rr@np.array([np.cos(q)*r_,np.sin(q)*r_,0]),(k_,)*3,9,13),cc) for q,k_,cc in(((.7,.024,O3),(2.6,.018,C2),(4.4,.028,M3)) if n_==3 else ((1.4,.020,CY),(3.9,.024,'#ffb8e0')))],'spine01','orbita','brillo')
for i in range(7):
    a=-1.05+i*.35;p=ch+[np.sin(a)*.62,.02,np.cos(a)*.62-.02];k=f'es{i}';cadena(k,'spine01',np.array([p-[0,0,.04],p,p+[0,0,.02]]),r=.01,g=-.3,k=3,kf=.3,d=.94,c=0);v,f=placa(p,estrella(.024 if i%2 else .017,.36,4),.006);mete('estrellaM',v,f,np.tile(hx(LU if i%2 else CY),(len(v),1)),'luz',None,wc=reparte(k,v))
# ---- corpino blanco con plata de luna, escote velado, gargantilla y manto de cuello alto; mangas de campana con velo
cr=lambda Q,c:np.where(bw(c)>.30,-1,np.minimum(Q[:,2]-Z(.0)+.060*np.clip(1-np.abs(Q[:,0])/.10,0,1)*(Q[:,1]<cw0),Z(.84)+.020*np.sin(np.clip(np.abs(Q[:,0])/.12,0,1)*PI_)*(Q[:,1]<cw0+.03)-Q[:,2]))
VE_=top(M2,z0=.60,manga=-.02,cuello=-.020,off=.004,arr=0,dec=.6,sub=0,nom='velo',ribc=(OR,.0060,.012),oculta=[cr],gl=.2)
CO=prenda('corpino',cr,.014,BL,suav=8,dec=.5,sub=1,borde=.012,forro=B3,gl=.10,pliegues=arruga(.15),zonas=[(lambda Q,c:np.where(Q[:,1]<cw0,.034+.030*np.clip((c['z']-.2)/.6,0,1)-np.abs(Q[:,0]),-1),MO)]);[filo(CO,l_,.0062,OR,alto=.011,mat='metal',nom='ribCo') for l_ in CO.lz]
for s in(1,-1):
    costura(CO,[frente(z,s*(.036+.030*np.clip((z-.2)/.6,0,1)),.03) for z in(.83,.66,.48,.30,.14,.0)],.0048,OR,alto=.009,mat='metal',nom='ribP');[voluta(CO,z,s*x_,r_,s,v_,OR,g=.0030) for z,x_,r_,v_ in((.66,.112,.020,1),(.48,.108,.018,-1),(.30,.110,.018,1))]
for z,r_ in((.70,.026),(.52,.021),(.35,.017),(.20,.013)): p,n_,_=sobre_prenda(CO,frente(z,0,.03));cose(CO,[luna(np.asarray(p)+[0,-.007,0],XZ,r_,r_*.62,.0036,OR,0,n=20),(*elip(np.asarray(p)+[0,-.009,r_*.25],(r_*.30,r_*.22,r_*.30),6,9),CY)],nom='lunasC',mat='brillo',ref=p)
G_=[]
for zb,r_,n_c in((.93,.0058,27),(.86,.0072,27)):
    LL=[];
    for x in np.linspace(-1,1,n_c): LL.append(frente(1.04-(1.04-zb)*(1-x*x),x*.115,.020))
    G_+=[(*elip(q,(r_,)*3,5,8),LU if i%3 else CY) for i,q in enumerate(LL)]
fijo(G_,'spine01','perlasM','brillo');p=frente(.86,0,.030)+[0,0,-.030];fijo([(*elip(p,(.012,.008,.017),8,11),CY),(*tubo([p+[np.cos(t)*.0135,-.001,np.sin(t)*.018] for t in np.linspace(0,2*PI_,21)],.0034,up=(0,1,0),m=5,cap=False)[:2],OR)],'spine01','lagrimaM','brillo')
for s in 'LR':
    sg=1 if s=='L' else -1;c=rama(s,'b')(.03)+np.array([-sg*.006,0,.030]);R=giro(0,sg*34);fijo([(*torno(c,[(-.020,.078),(-.014,.083),(.004,.076),(.020,.056),(.030,.028),(.032,0)],22,R),BL),(*tubo([c+R@np.array([np.cos(t)*.0835,np.sin(t)*.0835,-.014]) for t in np.linspace(0,2*PI_,31)],.0060,up=R[:,2],m=6,cap=False)[:2],OR),luna(c+R@np.array([0,0,.034]),R@giro(0,0,0),.044,.027,.0042,OR,180,n=24),(*elip(c+R@np.array([0,0,.036]),(.012,.012,.008),7,11),CY)],{'upperarm01.'+s:.8,'spine01':.2},'hombreraL','metal')
mk=lambda t,u,v:np.where((t>.93)[:,None],hx(OR),np.where((t>.84)[:,None],hx(M3),mix(hx(BL),hx(M4),suave((t-.35)/.5))))
funda2('b',.14,1.06,.010,B2,nom='mangaA',suav=3,sub=0,dec=.6,arr=.7);aro('b',.98,.016,.0072,OR,alto=.013,mat='metal');mangaG(mk,t0=.98,t1=1.78,r0=.052,r1=.060,cae=.42,forro=M3,canto=OR,k=5.5,g=4.5,filas=13,m=28)
funda2('b',1.45,1.99,.005,MO,nom='mitonL',suav=2,sub=0,dec=.7,gl=.2);aro('b',1.94,.009,.0060,OR,alto=.011,mat='metal');X['unas']=M4
# ---- falda de noche estrellada con lunas, delantera blanca, cinturon de fases lunares y velos largos que flotan
def fn_(t,a,v): c=mix(hx(MO),hx(M2),suave(t*1.2));return np.where((t>.95)[:,None],hx(OR),np.where(((t>.90)&(t<.925))[:,None],hx(M4),c))
falda(.04,.98,.20,fn_,ang=(22,338),off=.026,nc=13,seg=4,n='fal',filas=30,forro=M3,r=.04,nt=24,tabla=.007)
def fw(t,a,v): return np.where((t>.94)[:,None]|(np.abs(np.degrees(a))>24.5)[:,None],hx(OR),np.where((t>.80)[:,None],hx(M4),np.where((t>.72)[:,None],hx(B3),hx(BL))))
falda(.05,.90,.09,fw,ang=(-28,28),off=.036,nc=5,seg=4,n='del',filas=30,nt=9,forro=M4,r=.045);A_=[];rg=np.random.default_rng(6)
for i in range(46):
    q,n_=enfal('fal',rg.uniform(32,328),Z(.04)-.10-.74*np.sqrt(rg.random()),.004);R=np.column_stack([nor(np.cross([0,0,1],-n_)),-n_,nor(np.cross(-n_,nor(np.cross([0,0,1],-n_))))]);r_=rg.uniform(.007,.017);v,f=placa(np.zeros(3),estrella(r_,.34,4),.0020);A_.append((v@R.T+q,f,[LU,CY,M4,LU][i%4]))
for an_,z_,r_ in((64,.52,.044),(180,.50,.060),(296,.52,.044)): q,n_=enfal('fal',an_,Z(.04)-z_,.008);x=nor(np.cross([0,0,1],n_));A_.append(luna(q,np.column_stack([x,nor(np.cross(n_,x)),n_]),r_,r_*.60,.005,OR,20,n=26))
cosef('fal',A_,'nocheE','luz');A_=[]
for z_,r_ in((.24,.034),(.42,.028),(.58,.022)): q,n_=enfal('del',0,Z(.05)-z_,.006);A_+=[luna(q,XZ,r_,r_*.62,.004,OR,0,n=22),(*elip(q+[0,-.004,r_*.25],(r_*.28,r_*.2,r_*.28),6,9),CY)]
cosef('del',A_,'lunasD','metal');e_=elipse(.055,.046);fijo([(*tubo([e_(a)+[0,0,-.028*np.cos(a)**2*(np.cos(a)>0)] for a in np.linspace(0,2*PI_,49)],.0085,up=(0,0,1),m=7,cap=False)[:2],OR)],'spine05','cintoL','metal');G_=[]
for i,a in enumerate(np.linspace(-1.15,1.15,7)): p=e_(a)+[0,0,-.028*np.cos(a)**2]+np.array([np.sin(a),-np.cos(a),0])*.010;x=nor([np.cos(a),np.sin(a),0]);nn=np.array([np.sin(a),-np.cos(a),0]);R=np.column_stack([x,[0,0,1],nn]);r_=.026-.0028*abs(i-3);G_+=[(*torno(p,[(-.004,.0),(-.003,r_),(.003,r_),(.005,r_*.8),(.006,0)],18,alinea([0,0,1],nn)),M2 if abs(i-3)>1 else LU)];G_.append(luna(p+nn*.006,R,r_,r_*(.35+.22*abs(i-3)) if i!=3 else r_*.2,.003,OR,90 if i<3 else (-90 if i>3 else 0),n=18))
fijo(G_,'spine05','fases','brillo')
for i,(a0,l_,s) in enumerate(((112,.92,1),(150,1.02,1),(210,1.02,-1),(248,.92,-1))):
    a=np.radians(a0);b=np.array([np.sin(a)*.115,yn+.030-np.cos(a)*.070,Z(1.02)]);o=np.array([np.sin(a),-np.cos(a)*.9,0]);L=np.array([b,b+o*.09+[0,0,-l_*.16],b+o*.20+[0,0,-l_*.40],b+o*.30+[0,0,-l_*.68],b+o*.42+[0,0,-l_]]);cinta(f've{i}','spine01',L,lambda t:.040+.040*t,B2,th=.06,seg=4,g=2,k=4.5,d=.94,c=2|64,nn=17,up=tuple(o));o_=OB[-1];tq=np.linalg.norm(o_['V'][:,None]-spl(L,34)[None],axis=2).argmin(1)/33;o_['C'][:]=mix(np.tile(hx(BL),(len(tq),1)),hx(M4),suave((tq-.2)/.6));o_['C'][tq>.93]=hx(OR)
pant(BL,z1=.05,t1=1.9,off=.004,sim=None,arr=0,dec=.6,sub=0,nom='mallas');aro('p',1.80,.012,.0062,OR,alto=.011,mat='metal')
calza(BL,OR,punta=OR,talon=OR,vira=OR,cordon=None,cana=.018,alto=.018,ancho=.88,afila=.7,taco=.030,puntera=.08,mat='brillo')
def mk2(k,po,E,**q):
    if not k: return None
    ex=[(np.sin(t)*.040,.665-np.cos(t)*.040) for t in np.linspace(-2.1,2.1,17)];inn=[(np.sin(t)*.031,.679-np.cos(t)*.033) for t in np.linspace(1.9,-1.9,15)];return [po(ex+inn,'#ffe9a0',.95),po([(np.sin(t)*.010,.688+np.cos(t)*.012) for t in np.linspace(0,6.28,11)[:-1]],'#8ae8ff',.95)]+[po([(x,u+.014),(x+.005,u+.004),(x+.011,u),(x+.005,u-.004),(x,u-.014),(x-.005,u-.004),(x-.011,u),(x-.005,u+.004)],'#ffe9a0',.95) for s in(1,-1) for x,u in((s*.205,.318),(s*.245,.292),(s*.272,.330))]
termina();caraw(ojo=('#5a3ac0','#b08aff','#fff8ff'),ceja='#e4dafa',cg=.017,ct=.05,ca=.03,labio='#8a3a72',labio2='#c06a9c',parpado='#d0a8ff',rub='#e070c0',rubor=.30,ab=.80,bs='sonrisa',pest=1.4,nariz='#3a2234',linea='#3a2234',pliegue='#8a6480',boca1='#2a0a24',marcas=mk2)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'mirela')
