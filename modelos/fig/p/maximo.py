import sys;sys.path.insert(0,'/home/claude/mod')
cuerpo('maximo',g='m',mus=.66,peso=.28,pier=.30,hom=.22,cint=.45,H=.300,piel='#c98a5e',baj=.070,mano=.45)
cabeza(mand=1.10,menton=1.14,moflete=.96,nariz=1.0,narizx=1.15,labio=.8,ceno=.45,pomulo=.45)
TE,TO,CR,LA,PA,PO,RO,CU,CO,OR='#1f7a80','#175c64','#fbf4ea','#f6eee2','#5d5470','#4a4260','#d8323a','#8a5a34','#5e3a22','#e8c060'
n0=bon('neck01');br=lambda c,s:c['b'+s+'w']>.35
def alto_(Q): return (Q[:,2]-n0[2])+(Q[:,1]-n0[1])*.35
def manga_(c,t1): f=np.full(len(c['z']),1.);[np.minimum.at(f,np.flatnonzero(br(c,s)),((t1-c['b'+s])*.25)[br(c,s)]) for s in 'LR'];return f
def dobladillo(Q,c,z): return np.where((c['bLw']+c['bRw'])>.35,1.,Q[:,2]-Z(z))

# --- cazadora abierta (campo antes: la camiseta solo se modela donde se ve)
def abre(Q,c): w_=.052+.018*suave((c['z']-.2)/.5)+.030*suave((c['z']-.85)/.3);return np.where((Q[:,1]<cw0+.02)&((c['bLw']+c['bRw'])<.5),np.abs(Q[:,0])-w_,1.)
caz=lambda Q,c:np.minimum(np.minimum(np.minimum(dobladillo(Q,c,.13),manga_(c,1.60)),.012-alto_(Q)),abre(Q,c))
cam=lambda Q,c:np.minimum(np.minimum(dobladillo(Q,c,.12),manga_(c,.30)),-.004-alto_(Q)-.030*np.exp(-(Q[:,0]/.05)**2)*(Q[:,1]<n0[1]))
raya=lambda z0_,z1_:(lambda Q,c:np.where((c['bLw']+c['bRw'])>.35,-1,np.minimum(Q[:,2]-Z(z0_),Z(z1_)-Q[:,2])))
MC=prenda('camiseta',cam,.009,CR,suav=16,sub=0,dec=.45,zonas=[(raya(.56,.67),RO),(raya(.42,.49),RO)],oculta=[caz],pliegues=lambda V,c:.0035*np.sin(V[:,2]*70+V[:,0]*22)*np.exp(-((c['z']-.25)/.22)**2))
ribete([frente(1.10,x,.014)+[0,.012*(abs(x)/.06)**2,.010*(abs(x)/.06)**2] for x in np.linspace(-.062,.062,7)],.006,'#e4d8cc',alto=.009,up=(0,-1,0),nom='cuelloC')
def plg(V,c):
    d=.006*np.sin(V[:,2]*62+V[:,0]*30+2*ruido3(V,14))*np.exp(-((c['z']-.32)/.25)**2)*((c['bLw']+c['bRw'])<.5)
    for s in 'LR': t=c['b'+s];w_=c['b'+s+'w']>.4;d=d+w_*(.0085*np.sin(t*30+3.0*V[:,1]/.05+ruido3(V,20,1))*np.exp(-((t-1.02)/.26)**2)+.0065*np.sin(t*34+2.2*V[:,1]/.05)*np.exp(-((t-1.52)/.16)**2)+.004*np.sin(t*20-2*V[:,1]/.05)*np.exp(-((t-.35)/.2)**2))
    return d
bz=lambda c:np.maximum(c['bL']*(c['bLw']>.35),c['bR']*(c['bRw']>.35))
J=prenda('cazadora',caz,lambda Q,c:.024+.012*np.exp(-((c['z']-.22)/.14)**2)+.008*(bz(c)>.01)*np.exp(-((bz(c)-1.3)/.5)**2),TE,suav=14,dec=.36,gl=.052,pliegues=plg,forro=LA,borde=.016,sim=dict(frames=22,sobra=.035,rig=10),zonas=[(lambda Q,c:np.where((c['bLw']+c['bRw'])>.35,np.minimum(bz(c)-.50,.60-bz(c))*.25,-1),TO),(lambda Q,c:np.where((c['bLw']+c['bRw'])>.35,-1,Z(.21)-Q[:,2]),TO)])
print('lazos',[ (len(l),J.V[l].mean(0).round(2)) for l in J.lz])
y0_=bon('neck01')[2]
for l in J.lz:
    z_=J.V[l][:,2];x_=J.V[l][:,0]
    if abs(x_.mean())>.12: q=J.V[l];lana(q,.030,LA,n=16,filas=3,nom='puño',s=int(x_[0]>0),pesos=lambda v,l=l:J.w[l][cKDTree(J.V[l]).query(v)[1]])
    else:
        for s in(1,-1): ab=np.array([p for p in l if J.V[p][0]*s>0 and J.V[p][1]<cw0-.03 and abs(J.V[p][0])<.115 and Z(.15)<J.V[p][2]<y0_-.03]);ab=ab[np.argsort(J.V[ab][:,2])];filo(J,ab,.0060,OR,alto=.0085,nom=f'crem{s}',mat='metal',cier=False,n=26,suav=6)
        ab=np.array([p for p in l if J.V[p][2]<Z(.17)]);an_=np.arctan2(J.V[ab][:,0],-(J.V[ab][:,1]-cw0));ab=ab[np.argsort((an_)%(2*PI_))];filo(J,ab,.0085,TO,alto=.017,nom='elastico',cier=False,n=54,suav=6,m=6,sube=.0)
# cuello de borrego: rizos gordos, abierto por delante
y=bon('neck01');Lc=[[np.sin(a)*(.088+.018*abs(np.sin(a))),y[1]+.012-np.cos(a)*.088,Z(1.19)+.012-.050*np.cos(a)*(np.cos(a)>0)-.0*abs(a)] for a in np.linspace(.55,2*PI_-.55,15)];lana(Lc,.052,LA,n=26,filas=4,cier=False,nom='borrego',al=.64,col2='#d9ccc4')
# bolsillos con solapa y boton, cremallera del pecho
for s in(1,-1):
    bx=lambda Q,c,s=s:np.where((Q[:,1]<cw0)&((c['bLw']+c['bRw'])<.4),np.minimum(np.minimum(Q[:,0]*s-.082,.150-Q[:,0]*s),np.minimum(Q[:,2]-Z(.27),Z(.45)-Q[:,2])),-1);parche(J,bx,.007,TE,canto=TO,nom=f'bol{s}');so=lambda Q,c,s=s:np.where((Q[:,1]<cw0)&((c['bLw']+c['bRw'])<.4),np.minimum(np.minimum(Q[:,0]*s-.078,.154-Q[:,0]*s),np.minimum(Q[:,2]-Z(.405)-.25*np.abs(Q[:,0]*s-.116)*.5,Z(.475)-Q[:,2])),-1);parche(J,so,.013,TO,canto='#12464e',nom=f'sol{s}');p,n_,_=sobre_prenda(J,[s*.116,-.2,Z(.425)]);cose(J,[(*elip(p+n_*.017,.0075,6,9),OR)],nom=f'bot{s}',mat='metal',ref=p)
costura(J,[frente(.86,-.150,.03),frente(.79,-.108,.03)],.0042,OR,alto=.006,mat='metal',nom='cremP',n=8);p,n_,_=sobre_prenda(J,frente(.785,-.106,.03));cose(J,[(*caja(p+n_*.008+[0,0,-.013],(.0042,.003,.013)),OR)],nom='tirador',mat='metal',ref=p)
# escudo de la espalda: circulo con montañas
p=espalda(.70,0,.0);pe,ne,_=sobre_prenda(J,p+[0,.05,0]);ci=lambda Q,c:np.where(Q[:,1]>cw0,.070-np.hypot(Q[:,0],Q[:,2]-Z(.70)),-1);E_=parche(J,ci,.006,LA,canto=OR,nom='escudo');mo=lambda Q,c:np.where(Q[:,1]>cw0,np.minimum(.060-np.hypot(Q[:,0],Q[:,2]-Z(.70)),np.maximum(.030-(Q[:,2]-Z(.70))-1.25*np.abs(Q[:,0]+.012),.008-(Q[:,2]-Z(.70))-1.15*np.abs(Q[:,0]-.028))),-1);parche(J,mo,.010,TO,nom='monte');parche(J,lambda Q,c:np.minimum(mo(Q,c),np.where(Q[:,1]>cw0,(Q[:,2]-Z(.70))-.010+.006*np.sin(Q[:,0]*260),-1)),.012,'#ffffff',nom='nieve')
# bandolera de cuerda con mosqueton
w_=lambda q:q;cu=[[.082,y[1]+.02,Z(1.17)]];L=[[-.060,y[1]-.040,Z(1.16)],frente(1.02,-.055,.030),frente(.85,-.018,.036),frente(.62,.028,.040),frente(.42,.072,.046),frente(.24,.115,.046),elipse(.17,.06)(1.4),elipse(.20,.055)(2.2),espalda(.42,.06,.034),espalda(.75,-.02,.030),espalda(1.02,-.065,.028)];correa((J,MC),L,.0078,'#c89a5a',alza=.009,nom='cuerda',pat=lambda t,a,v:np.where((np.sin(t*5.2+a*2)>0)[:,None],hx('#d8ac68'),hx('#a87840')))
p=frente(.46,.064,.058);v,f,_,_=tubo([p+[np.sin(a)*.017,-.004,np.cos(a)*.026] for a in np.linspace(0,2*PI_,17)],.0045,up=(0,-1,0),m=6,cap=False);fijo([(v,f,'#d8dcea'),(*torno(p+[.017,-.004,0],[(-.010,.0065),(.010,.0065)],8),RO)],'spine03','mosqueton','metal')
# muñecas: vendas y pulsera en la derecha, mitón de cuero en la izquierda
vendas('b',1.70,1.92,CR,n=4,g_=.0065,lados='R');aro('b',1.66,.004,.006,RO,lados='R')
mi=lambda Q,c:np.where(c['bLw']>.4,np.minimum(c['bL']-1.72,2.42-c['bL'])*.25,-1);MI=prenda('miton',mi,.005,CU,suav=3,dec=.6,sub=0,borde=0,tapa=False);[filo(MI,i,.0045,CO,nom=f'mi{i}',m=5) for i in range(len(MI.lz))]
# --- vaqueros
pz_=lambda c:np.maximum(c['pL']*(c['pLw']>.3),c['pR']*(c['pRw']>.3))
def panp(Q,c): f=np.minimum(Z(.23)-Q[:,2],1.);[np.minimum.at(f,np.flatnonzero(c['p'+s+'w']>.3),((1.70-c['p'+s])*.40)[c['p'+s+'w']>.3]) for s in 'LR'];return np.where((c['bLw']+c['bRw'])>.3,-1,f)
def plp(V,c):
    d=np.zeros(len(V))
    for s in 'LR': t=c['p'+s];w_=c['p'+s+'w']>.3;d+=w_*(.007*np.sin(t*34+2.6*V[:,1]/.06+ruido3(V,16,3))*np.exp(-((t-1.05)/.17)**2)+.009*np.sin(t*40+2*V[:,1]/.06)*np.exp(-((t-1.58)/.14)**2)+.006*np.sin(t*30-3*(V[:,0]-0)/.05)*np.exp(-((t-.12)/.16)**2))
    return d
PAN=prenda('vaqueros',panp,lambda Q,c:.013+.012*suave((pz_(c)-.6)/.9),PA,suav=14,dec=.36,pliegues=plp,sim=dict(frames=18,sobra=.03,rig=16,grav=.6),forro='#8a80a0',zonas=[(lambda Q,c:np.where(c['pLw']+c['pRw']>.3,.0035-np.abs(np.abs(Q[:,0])-np.interp(Q[:,2],[bon('foot.L')[2],bon('lowerleg01.L')[2],bon('upperleg01.L')[2]],[bon('foot.L')[0]+.055,bon('lowerleg01.L')[0]+.066,bon('upperleg01.L')[0]+.085])),-1),'#8a7a94')])
for l in PAN.lz:
    q=PAN.V[l]
    if q[:,2].mean()<Z(-.3): lana(q,.028,LA,n=17,filas=3,nom='vuelta',s=3,pesos=lambda v,l=l:PAN.w[l][cKDTree(PAN.V[l]).query(v)[1]])
for s,k in((1,'L'),(-1,'R')):
    kn=bon('lowerleg01.'+k);rk=lambda Q,c,s=s,kn=kn:np.where((Q[:,1]<kn[1]+.01)&(c['p'+('L' if s>0 else 'R')+'w']>.5),.046-np.maximum(np.abs(Q[:,0]-kn[0]),np.abs(Q[:,2]-kn[2]-.012)*.80),-1);parche(PAN,rk,.007,'#7a6c8c',canto='#b8a8c4',nom=f'rod{s}')
    bo=lambda Q,c,s=s:np.where((Q[:,1]>cw0)&(c['pLw']+c['pRw']<2),np.minimum(np.minimum(Q[:,0]*s-.034,.108-Q[:,0]*s),np.minimum(Q[:,2]-Z(-.16),Z(.06)-Q[:,2])),-1);parche(PAN,bo,.006,PA,canto='#8a7a94',nom=f'tras{s}')
    fijo([(*tubo([elipse(.19,.026)(s*.45),elipse(.05,.030)(s*.95)],.0036,m=5)[:2],'#8a7a94')],'spine05',f'bf{s}','tela')
ribete([elipse(.185,.028)(a) for a in np.linspace(0,2*PI_,34,endpoint=False)],.0055,CU,cier=True,alto=.018,nom='cinto',mat='plas');q=elipse(.185,.034)(0);fijo([(*caja(q,(.030,.006,.024)),OR),(*caja(q+[0,-.006,0],(.019,.005,.013)),'#5e3a22'),(*caja(q+[0,-.010,0],(.003,.004,.015)),OR)]+[(*caja(elipse(.185,.034)(a),(.006,.006,.024),giro(0,0,np.degrees(a))),PO) for a in(-1.9,-1.0,1.0,1.9,2.7,-2.7)],'spine05','hebilla','metal')
fijo([(*caja(elipse(.10,.052)(1.55),(.018,.030,.040)),CU),(*caja(elipse(.10,.052)(1.55)+[.004,0,.024],(.019,.033,.018)),CO),(*elip(elipse(.10,.074)(1.55)+[0,0,.014],.006,5,7),OR)],'spine05','rinonera','plas')
# --- botas de monte
calza('#9a6238','#3a2a24',punta='#6e4226',talon='#6e4226',banda='#e8d8b8',lengua='#c08a50',cordon=RO,cana=.135,alto=.030,ojal=OR,vira='#6e4226',ancho=1.08)
# --- pelo: mechones en tres tonos, revuelto hacia arriba y hacia delante
P1,P2,P3='#3b2418','#573522','#7a4c2c';casco(lo=.78,lat=.50,nuca=.14,vol=.075,surcos=11,col=P1,ent=.02);rg=np.random.default_rng(12)
pelo_punta((P1,P2,P3),capas=((.985,3,.095,1.05,.060),(.94,6,.115,1.00,.062),(.885,8,.115,.92,.060),(.825,10,.095,.82,.054),(.775,12,.070,.62,.046)),s=7,gi=20,des=26,cae=.95)
# flequillo que cae por encima de la cinta
for a,b_,u1,w in((-36,-54,.47,.028),(-25,-38,.53,.030),(-13,-24,.575,.026),(20,33,.585,.030),(33,50,.51,.028)): gordo([sobre(a*.8,.86,.10),sobre(a,.80,.225),sobre((a+b_)/2,.68,.225),sobre(b_,u1,.155)],w,.012,col=P2 if a%2 else P1,pt=P3,g0=.55,g1=.9,n=8,punta=.10)
for s in(1,-1): gordo([sobre(s*80,.62,.10),sobre(s*80,.48,.125),sobre(s*73,.31,.085)],.024,.011,col=P1,n=6,punta=.15);[gordo([sobre(s*a,.40,.09),sobre(s*(a+3),.22,.14),sobre(s*(a+6),.06,.16)],.034,.016,col=P1 if a%2 else P2,n=6,punta=.12) for a in(118,139,160,179)]
# cinta de la montaña con nudo y dos tiras
L=np.array([sobre(a,.665+.035*np.cos(np.radians(a)),.170) for a in np.linspace(-180,180,40,endpoint=False)]);v,f,t,a=tubo(np.concatenate([L,L[:1]]),lambda t,q:np.sqrt(1/((np.cos(q)/.0065)**2+(np.sin(q)/.0225)**2)),up=lambda q:q*[1,1,0],m=8,cap=False);AC=[(v,f,np.where((np.abs(np.sin(a))>.93)[:,None],hx('#a81e2c'),hx(RO)))]
q=sobre(0,.700,.218);AC+=[(*placa(q,[(-.029,-.014),(.029,-.014),(.029,.015),(-.029,.015)],.005,giro(-8)),'#fff6ea'),(*placa(q+[0,-.0035,0],[(-.021,-.009),(-.007,.010),(.0,-.001),(.007,.006),(.019,-.009)],.004,giro(-8)),'#8a2430')];b=sobre(172,.63,.19);AC+=[(*elip(b,(.020,.016,.022),7,10),'#b82232'),(*elip(b+[.022,.006,.012],(.022,.010,.014),6,9,giro(0,-24)),RO),(*elip(b+[-.022,.006,.012],(.022,.010,.014),6,9,giro(0,24)),RO)];cab(AC,'cinta','tela');b=O+b
for i,(dx,l) in enumerate([(.03,.26),(-.012,.33)]): cinta(f'tira{i}','head',[b,b+[dx,.06,-.01],b+[dx*2,.11,-.02-l*.5],b+[dx*2.6,.13,-.02-l]],.024,RO,th=.20,g=4.2,k=4,d=.93,up=(1,0,0),seg=4,pt='#a81e2c')
cab([(*torno(sobre(-90,.33,.02)+[-.002,-.004,-.022],[(-.004,.0075),(.004,.0075)],8,giro(0,90)),OR)],'aro','metal')
termina();caraw(**{**HOMBRE,**dict(ojo=('#0f5a5a','#2aa89a','#b8f6d8'),piel='#c98a5e',ceja='#2c1a12',cg=.027,ct=.055,cy=.522,eh=.076,R=.069,ab=.88,bs='media',pecas=2,rubor=.20,marcas=lambda k,tr,**q:tr([(.262,.520),(.238,.565)],.012,'#c98a5e') if k else None)})

import puente;puente.suma(sys.modules['taller'],'maximo')
