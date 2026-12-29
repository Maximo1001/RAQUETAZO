cuerpo('liren',g='f',mus=.42,peso=.26,pier=.35,hom=-.20,cint=.40,H=.290,piel='#a78fd0',piel2='#7d64b4')
cabeza(mand=.94,menton=.95,oreja_l=.095,nariz=.8,labio=.85,pomulo=.3)
PE,P2,P3,ME,M2='#e6e2f6','#c8c0e6','#ffffff','#6fe0c8','#3ab8ac';AZ,A2,RO,R2,OS,BL,OR,BO,B2='#4a3fa0','#362c80','#f0689c','#c83a78','#2c2358','#fbf6ff','#e8c86a','#8a5a78','#5e3a58'
# ---- media melena a capas, mechas menta, trencilla y pasador de copo
casco(lo=.80,lat=.46,nuca=.14,vol=.090,surcos=11,col=PE)
for a0,a1,u1,w in((-5,-14,.56,.030),(-14,-32,.55,.036),(-26,-50,.47,.036),(-38,-62,.38,.032),(8,20,.60,.028),(20,38,.55,.036),(32,54,.46,.036),(44,64,.38,.030)): gordo([sobre(a0*.35+3,.995,.10),sobre(a0*.8,.93,.165),sobre(a0,.80,.215),sobre((a0+a1)/2,(.80+u1)/2,.225),sobre(a1,u1,.165)],w,.016,col=PE if int(abs(a0))%4 else P2,pt=ME if abs(a0)==26 else P3,g0=.5,g1=.8,n=9,punta=.25)
for s in(1,-1):
    for a,l,p,w in((70,.12,None,.024),(82,.17,ME,.030),(98,.20,ME,.034),(114,.20,ME,.034)): e=sobre(s*a,.38,.185);gordo([sobre(s*a*.65,.95,.12),sobre(s*a,.70,.205),e,e+[s*.022,-.004,-l*.50],e+[s*.016,-.008,-l*.82],e+[s*.034,-.014,-l]],w,.018,col=PE if a%4 else P2,pt=p,g0=.50,g1=.72,n=10,punta=.35)
for i,a in enumerate((130,150,170,190,210,230)): e=sobre(a,.30,.165);d=np.array([np.sin(np.radians(a)),-np.cos(np.radians(a)),0]);gordo([sobre(a,.92,.12),sobre(a,.58,.19),e,e+d*.006+[0,0,-.06],e+d*.030+[0,0,-.105]],.038,.020,col=PE if i%2 else P2,pt=ME if i%2 else M2,g0=.66,g1=.80,n=9,punta=.3)
trenza('tzl',[sobre(58,.62,.17),sobre(66,.40,.20),[.125,-.080,.10*HC],[.128,-.085,-.09]],.012,PE,nud=9,gc=RO)
AC=[]
for i,x in enumerate(np.linspace(-62,62,9)): p=sobre(x,.895,.15);h=.030+.055*np.cos(np.radians(x*1.4))**2+(.012 if i%2==0 else 0);o=nor(p*[1,1,.2]);AC.append((*tubo([p,p+[0,0,h*.55]+o*.004,p+[0,0,h]+o*.010],lambda t,q:.0105*(1-t)**.9+.0008,up=(0,1,0),m=5)[:2],'#d0f6ff' if i%2 else '#8ae4f4'))
AC.append((*tubo(np.array([sobre(a,.885,.145) for a in np.linspace(-74,74,19)]),.0062,up=(0,0,1),m=6)[:2],'#8ae4f4'));cab(AC,'hielo','luz')
def copo(c,r,col,R): return [x for k in range(3) for x in[(*tubo([c+R@np.array([np.cos(k*PI_/3)*r,0,np.sin(k*PI_/3)*r]),c-R@np.array([np.cos(k*PI_/3)*r,0,np.sin(k*PI_/3)*r])],.0034,m=4)[:2],col)]]+[(*tubo([c+R@(np.array([np.cos(q),0,np.sin(q)])*r*.62),c+R@(np.array([np.cos(q+s*.42),0,np.sin(q+s*.42)])*r*.98)],.0026,m=4)[:2],col) for q in np.arange(6)*PI_/3 for s in(1,-1)]
cab(copo(sobre(-60,.66,.235),.034,'#e8fcff',giro(0,0,-58)),'copo','brillo')
for s in(1,-1): p=sobre(s*92,.30,.02);cab([(*torno(p+[s*.018,0,-.014],[(-.006,.0),(-.004,.0075),(.004,.0075),(.010,.002)],8),ME),(*elip(p+[s*.018,0,-.034],(.007,.007,.012),6,8),RO)],'pend','brillo')
# ---- sudadera corta con capucha y mangas anchas
SU=top(AZ,z0=.10,manga=1.72,cuello=-.004,off=.018,sim=dict(frames=22,sobra=.045,rig=9),nom='sudadera',vuelo=.008,infla=((1.45,.30,.014),),bajo=(ME,.010,.018),puno=(ME,.013,.022),gl=.03,dec=.34,zonas=[(lambda Q,c:np.where(bw(c)>.35,np.minimum(bz(c)-.62,.86-bz(c))*.25,-1),RO),(lambda Q,c:np.where(bw(c)>.35,np.minimum(bz(c)-.94,1.02-bz(c))*.25,-1),ME)])
bolsillo(SU,0,.27,.078,.052,A2,ME,alza=.008);n0=bon('neck01');
emblema(SU,.62,.0,estrella(.040,.42,6),ME,nom='estrella',canto=BL)
# capucha caida atras
e=Esc(.006);e.cap([[.115,n0[1]+.01,Z(1.10)],[.110,n0[1]+.085,Z(1.10)+.012],[0,n0[1]+.135,Z(1.10)+.012],[-.110,n0[1]+.085,Z(1.10)+.012],[-.115,n0[1]+.01,Z(1.10)]],[.026,.046,.058,.046,.026],AZ,k=.03,n=14);e.elip([0,n0[1]+.120,Z(.92)],[.085,.040,.085],AZ,k=.05);Vh,Th=e.malla(1100);fijo([(Vh,[tuple(t) for t in Th],np.where((Vh[:,2]>Z(1.10)+.022)[:,None],hx(RO),hx(AZ)))],'spine01','capucha','tela')
# ---- bufanda gigante de punto con flecos
pt=lambda t,a,v:np.where((np.floor(t*15.99)%3<1)[:,None],hx(BL),np.where((np.floor(t*15.99)%3<2)[:,None],hx(RO),hx(ME)));c=np.array([0,n0[1]-.004,Z(1.17)]);a_=np.linspace(0,2*PI_,30,endpoint=False)
for k,(rr,dz,g_) in enumerate(((.090,.004,.030),(.104,-.026,.026))): ribete(np.stack([np.sin(a_)*rr,c[1]-np.cos(a_)*(rr+.004),c[2]+dz+.014*np.cos(a_+k*1.8)],1),g_,None,pat=lambda t,a,v,k=k:np.where((np.floor(t*17.99+k)%3<1)[:,None],hx(BL),np.where((np.floor(t*17.99+k)%3<2)[:,None],hx(RO),hx(ME))),m=10,cier=True,nom=f'bufanda{k}',alto=g_*1.05)
for i,(x,l,q0) in enumerate(((.036,.50,-.125),(-.034,.37,-.122))):
    q=c+[x,q0,-.020];s=np.sign(x);L=np.array([q,q+[s*.006,-.026,-.09],q+[s*.010,-.030,-l*.45],q+[s*.014,-.026,-l*.75],q+[s*.016,-.020,-l]]);k=f'buf{i}';cinta(k,'spine01',L,.050,pt,th=.26,seg=5,g=7,k=6,c=2|64,nn=21,m=8);b=L[-1];v,f,cc=une([(*tubo([b+[x_,0,.006],b+[x_*1.1,-.002,-.020],b+[x_*1.15,.0,-.046]],.0062,m=5)[:2],[RO,ME,BL][j%3]) for j,x_ in enumerate(np.linspace(-.042,.042,8))]);mete('flecoB',v,f,cc,'tela',None,wc=reparte(k,v))
# ---- falda tableada con capas, cinto y colgante
fp=lambda t,a,v:np.where((t>.865)[:,None],hx(BL),np.where((t>.80)[:,None],hx(ME),np.where(((t>.62)&(t<.75))[:,None],hx(RO),np.where((np.sin(a*16)>.0)[:,None],hx(AZ),hx(A2)))));falda(.12,.42,.115,fp,off=.022,nc=14,seg=2,n='fal',tabla=.013,nt=16,filas=22,dient=.016)
cinto(.16,OS,off=.030,alto=.013,heb='redonda',heb_col='#d8f4ff');q=elipse(.12,.05)(1.1);fijo([(*tubo([q,q+[.004,0,-.05]],.0025,m=4)[:2],OR)]+copo(q+[.006,-.004,-.082],.030,'#d8f8ff',giro(0,0,52)),'spine05','colgante','brillo')
# ---- mallas con constelaciones, calentadores y botas de nieve
pant(OS,z1=.1,t1=1.95,off=.004,sim=None,arr=0,dec=.3,sub=0,zonas=[(lambda Q,c:np.where((c['pLw']+c['pRw'])>.3,.0042-np.abs(np.abs(Q[:,0])-np.interp(Q[:,2],[bon('foot.L')[2],bon('lowerleg01.L')[2],bon('upperleg01.L')[2]],[bon('foot.L')[0]+.040,bon('lowerleg01.L')[0]+.056,bon('upperleg01.L')[0]+.078])),-1),ME)])
for s in 'LR':
    r=rama(s,'p');n_=26;ts=np.linspace(1.18,1.56,n_)
    funda('p',s,1.18,1.58,lambda t,a:.016+.0075*np.sin(t*PI_*2*5)+.004*np.sin(a*9),lambda t,a,v:np.where((np.floor((t-1.18)/.08)%2<1)[:,None],hx(RO),hx(BL)),n=22,m=18,nom='calent')
calza(BO,B2,punta=B2,talon=B2,banda=ME,lengua='#b07a9a',cordon=BL,cana=.115,alto=.030,ojal=ME,vira=BL,ancho=1.08);
for s in 'LR':
    if s in X['boca']: t0,d,r_=X['boca'][s];lana([t0+np.array([np.sin(a)*r_,-np.cos(a)*r_,0]) for a in np.linspace(0,2*PI_,15)[:-1]],.024,BL,n=15,filas=3,nom='peloB',s=4,pesos=lambda v,s=s:pw(v,solo={'lowerleg01.'+s:1}))
guante('#6a5ac0',1.74,dedos=False,off=.004)
termina();caraw(ojo=('#1a4a7a','#3aa0e0','#c8fff4'),ceja='#b9aee0',labio='#7a4aa0',labio2='#a878cc',boca1='#4a2470',rub='#d060c0',pecas=2,rubor=.4,parpado='#7ae0e0',cy=.532,nariz='#6a44a0',linea='#5a3a90',pliegue='#7a5ab0',bs='sonrisa',marcas=lambda k,E,**q:[E(x,u,r,r,'#d8fbff',.95,'b0') for x,u,r in((.215,.325,.007),(.245,.305,.009),(.275,.325,.006),(-.215,.325,.007),(-.245,.305,.009),(-.275,.325,.006))] if k else None)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'liren')
