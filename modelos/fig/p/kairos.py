cuerpo('kairos',g='m',edad=.80,mus=.55,peso=.38,pier=.25,hom=.15,H=.294,piel='#a8693f',mano=.55)
cabeza(mand=1.05,menton=1.0,moflete=.95,nariz=1.4,narizx=1.35,labio=.6,ceno=.8,pomulo=.9)
PE,P2,P3='#f1edf4','#d6cfe0','#ffffff';RO,R2,CR,AZ,A2,NA,OR,CU,CO='#c8362e','#8e2222','#f0e2c4','#2a4a8a','#1c3266','#d8702a','#e8b83a','#7a4a2c','#4e2e1c'
# ---- melena de ermitano con mono, trencillas y cuentas
casco(lo=.86,lat=.54,nuca=.10,vol=.072,surcos=13,col=PE,ent=.035,peina=.4);b=np.array([0,.02,1.10*HC])
for i in range(7): a=i/7*2*PI_;gordo([b+[np.cos(a)*.030,np.sin(a)*.030,-.012],b+[np.cos(a+.6)*.040,np.sin(a+.6)*.040,.022],b+[np.cos(a+1.4)*.022,np.sin(a+1.4)*.022,.052],b+[np.cos(a+2.2)*.004,np.sin(a+2.2)*.004,.060]],.026,.016,col=PE if i%2 else P2,pt=P3,n=7,ref=b)
gordo([b+[0,.01,.05],b+[.02,.05,.075],b+[.03,.09,.045]],.018,.012,col=PE,n=6,punta=.2,ref=b);cab([(*torno(b+[0,0,-.012],[(-.012,.036),(0,.044),(.014,.036)],16),RO),(*tubo([b+[-.115,.0,.022],b+[.115,.0,.030]],.0055,m=6)[:2],CU),(*elip(b+[.118,0,.030],.012,6,9),OR),(*elip(b+[-.118,0,.022],.009,6,9),OR)],'gomilla','tela')
for i,(a,l,w) in enumerate([(s*x,l,w) for s in(1,-1) for x,l,w in((76,.24,.020),(92,.34,.026),(110,.42,.032))]+[(x,.52,.036) for x in(132,152,172,192,212,232)]):
    e=sobre(a,.30,.13);d=np.array([np.sin(np.radians(a)),-np.cos(np.radians(a)),0]);k=f'me{i}';L=np.array([e,e+d*.024+[0,0,-l*.33],e+d*.036+[0,0,-l*.68],e+d*.036+[0,0,-l]]);cadena(k,'head',L+O,r=.024,g=8,k=8,d=.9);gordo([sobre(a*.85 if abs(a)<100 else a,.93,.10),sobre(a,.62,.145)]+list(L),w,.017,col=PE if i%2 else P2,pt=P3 if i%3==0 else None,g0=.4,g1=.7,n=11,cad=k,punta=.5)
for s in(1,-1): trenza(f'tz{s}',[sobre(s*66,.60,.12),sobre(s*68,.30,.16),[s*.125,-.075,-.02],[s*.125,-.080,-.16]],.013,PE,nud=9,gc=OR)
barba2((PE,P2,P3),largo=.24,ancho=.31,ini=.36,vol=1.15,bigote=.10,cae=.05,punta_=.25,w=.026);cab([(*torno(en(0,0,.022)+[0,.004,-.150],[(-.011,.030),(0,.035),(.011,.032)],14),OR)],'anilla','metal')
[gordo([sobre(s*a,.545,.02),sobre(s*(a+13),.575,.055),sobre(s*(a+30),.545,.075)],.018,.010,col=PE,n=6,punta=.25) for s in(1,-1) for a in(16,)]
# ---- venda sobre los ojos: dos vueltas de tela con pliegues y nudo
for k,(u0,h,f0) in enumerate(((.455,.024,.105),(.425,.019,.118))): L=np.array([sobre(a,u0+(.012 if k else -.006)*np.sin(np.radians(a*2+40*k))+.09*suave((abs(a)-90)/90),f0+.03*suave((abs(a)-60)/60)) for a in np.linspace(-180,180,40,endpoint=False)]);L[:,1]-=.012*(L[:,1]<-.02);v,f,t,a=tubo(np.concatenate([L,L[:1]]),lambda t,q:np.sqrt(1/((np.cos(q)/.0065)**2+(np.sin(q)/h)**2)),up=lambda q:q*[1,1,0],m=9,cap=False);cab([(v,f,np.where((np.abs(np.sin(a))>.88)[:,None],hx(R2),hx(RO if k else '#b82e28')))],f'venda{k}','tela')
b=sobre(172,.55,.17);cab([(*elip(b,(.020,.018,.022),7,10),R2)]+[(*elip(b+[s*.024,.008,.010],(.024,.011,.016),6,10,giro(0,s*-26)),RO) for s in(1,-1)],'nudoV','tela');b=O+b
for i,(dx,l) in enumerate(((.03,.38),(-.025,.28))): cinta(f'tira{i}','head',[b,b+[dx,.06,-.02],b+[dx*2,.10,-l*.5],b+[dx*2.4,.12,-l]],.026,RO,th=.18,g=4,k=4,d=.93,up=(1,0,0),seg=4,pt=R2,nn=11)
# ---- tunica con cenefa, faja y colgantes
TU=top(CR,z0=-.10,manga=1.55,cuello=.0,off=.014,sim=True,vuelo=.006,nom='tunica',puno=(AZ,.011,.020),zonas=[(lambda Q,c:np.where(bw(c)>.35,np.minimum(bz(c)-1.28,1.40-bz(c))*.25,-1),NA)],dec=.3,pico=.05)
for s in(1,-1): costura(TU,[[s*.055,bon('neck01')[1]-.05,Z(1.14)],frente(.98,s*.030,.02),frente(.80,-s*.012,.02),frente(.60,-s*.055,.02)],.0065,AZ,alto=.012,nom='cruce',n=16)
# poncho tejido: tiras de color, rombos y flecos
bd=[CR,CR,AZ,AZ,CR,NA,NA,CR,A2,A2,CR,RO]
def rayP(t,a,v):
    i=np.clip((t*11.99).astype(int),0,11);c=np.array([hx(bd[k]) for k in i]);d=np.degrees(a);z1=(np.abs(((d/15)%2)-1)>.55);c[(i==2)&z1]=hx(OR);c[(i==8)&~z1]=hx(NA);c[(i==5)&(np.sin(np.radians(d*12))>.2)]=hx(CR);return c
def rec(a,t): sh=abs(bon('upperarm01.L')[0]);d=np.array([np.sin(a),-np.cos(a),0]);q=np.array([d[0]*.078,bon('neck01')[1]*.7+d[1]*.082,Z(1.20)]);l=.0+.10*abs(np.cos(a))**2;r=np.array([d[0]*(sh+.130),d[1]*.215+cw0*.5,Z(.66-l)]);return q*(1-t)+r*t+np.array([0,0,.062*np.sin(PI_*min(1,t*1.08))])+d*.022*np.sin(PI_*t)
panel('poncho','spine01',None,None,CR,(0,360),nc=14,seg=1,filas=13,rec=rec,pat=rayP,c=4|2|32,k=16,kf=0,g=4,r=.02,d=.8)
G_=[]
for i in range(56): a=i/56*2*PI_;p=rec(a,1.);p1=rec(a+.03,1.);o=nor((p-[0,cw0*.5,p[2]])*[1,1,0]);G_.append((*tubo([p+[0,0,.004],p+o*.004+[0,0,-.030],p+o*.002+[0,0,-.052-.008*(i%2)]],lambda t,q:.0062*(1-.2*t),m=4)[:2],[RO,OR,CR][i%3]))
v,f,c=une(G_);nm=[k for k in CADS if k.startswith('poncho')];
ANT=[o for o in OB if o['n']=='poncho'][0];_,ix=cKDTree(ANT['V']).query(v);mete('flecos',v,f,c,'tela',None,wc=[ANT['wc'][i] for i in ix] if ANT['wc'] is not None else None)
cuello_(R2,r=.020,z_=1.18,ra=.086,alto=.026)
V=[]
for i in range(15): a=-1.25+2.5*i/14;p=frente(1.02-.36*np.cos(a)**1.5,np.sin(a)*.120,.085);V.append((*elip(p,.0135 if i%3 else .017,6,9),[CU,OR,'#3ab0a0'][i%3]))
fijo(V,'spine01','cuentas','plas')
# ---- faldones por delante y por detras, faja con llaves y calabaza
fr=lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where(((t>.80)&(t<.90))[:,None],np.where((np.abs(((np.degrees(a)/7)%2)-1)>.5)[:,None],hx(AZ),hx(NA)),np.where((np.abs(t-.75)<.02)[:,None],hx(OR),hx(CR))))
falda(.16,.84,.08,fr,ang=(-60,60),off=.034,nc=7,seg=4,n='del',filas=24,r=.035);falda(.16,.82,.10,lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((np.abs(t-.84)<.02)[:,None],hx(OR),hx(AZ))),ang=(66,294),off=.028,nc=9,seg=4,n='tra',filas=22,forro=A2)
ribete([elipse(.21,.040)(a)+[0,0,.004*np.sin(a*3)] for a in np.linspace(0,2*PI_,36,endpoint=False)],.012,RO,cier=True,alto=.036,nom='faja',m=9,pat=lambda t,a,v:np.where((np.abs(np.sin(a*2.6))<.35)[:,None],hx(R2),hx(RO)));cinto(.19,CU,off=.054,alto=.013,heb='redonda',heb_col=OR)
for i,(a,l) in enumerate(((.9,.40),(1.05,.30))): cinta(f'fa{i}','pelvis',[elipse(.2,.05)(a),elipse(.02,.07)(a),elipse(.0,.075)(a)+[0,0,-l*.5],elipse(.0,.075)(a)+[0,0,-l]],.034,RO,th=.2,seg=3,g=5,k=7,c=64,pt=OR,up=(.7,-.7,0))
q=elipse(.02,.100)(-1.2);fijo([(*torno(q,[(-.060,.0),(-.056,.026),(-.030,.042),(-.004,.034),(.012,.020),(.030,.027),(.046,.020),(.052,.010),(.060,.010),(.062,0)],16,giro(0,-8,0)),'#c8883a'),(*torno(q,[(.006,.024),(.016,.024)],14,giro(0,-8,0)),RO),(*torno(q,[(.058,.011),(.074,.009),(.075,0)],10,giro(0,-8,0)),CO)],'spine05','calabaza','plas')
# ---- brazos: munequeras de tela y cuentas; piernas y botas gastadas
vendas('b',1.62,1.90,CR,n=6,g_=.0065);aro('b',1.56,.006,.008,RO,alto=.012);perl=[]
for s in 'LR':
    w_=rama(s,'b')(1.86);d=nor(rama(s,'b')(2)-rama(s,'b')(1.6));u=nor(np.cross(d,[0,1,0]));vv=np.cross(d,u);fijo([(*elip(rama(s,'b')(1.95)+(u*np.cos(a)*.036+vv*np.sin(a)*.028),.0085,5,8),[CU,'#3ab0a0'][i%2]) for i,a in enumerate(np.linspace(0,2*PI_,13)[:-1])],{'lowerarm01.'+s:1},'pulsera','plas')
pant('#6a4a34',z1=.1,t1=1.6,off=.004,sim=None,dec=.3);funda2('p',1.30,1.98,.014,CU,nom='cana',arr=1.,sub=1,dec=.35,alto_=('#cdbca0',.014,.018));[ribete([rama(s,'p')(1.36+.10*i)+np.array([np.sin(a)*.068*(1-.08*i),-np.cos(a)*.072*(1-.08*i),.012*np.sin(a*2)]) for a in np.linspace(0,2*PI_,16,endpoint=False)],.0045,CO,cier=True,nom='tiraB',torso_=False,w=None) for s in 'LR' for i in range(5)] if 0 else [aro('p',t,.017,.0055,CO,alto=.008) for t in(1.42,1.56,1.70,1.84)]
calza(CU,CO,punta='#5e3820',talon='#5e3820',vira=CO,cordon=None,cana=.030,alto=.022,ancho=1.06,dientes=0)
termina();caraw(**{**HOMBRE,**dict(sinojos=1,ceja='#e8e2ee',cy=.60,arrugas=2,rubor=.12,bs='sonrisa',sinceja=1)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'kairos')
