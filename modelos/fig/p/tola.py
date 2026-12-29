cuerpo('tola',g='f',mus=.52,peso=.52,pier=.12,hom=.02,cint=.05,H=.296,piel='#c98a60',mano=.4)
cabeza(mand=1.02,moflete=1.12,nariz=.85,narizx=1.15,labio=.95)
PE,P2,P3='#d9602c','#b84a20','#f08a48';TU,T2,CR,RO,R2,PA,NA,CU,CO,OR='#2a8a86','#1e6664','#f4ead4','#d8402e','#a02a22','#5a5078','#f0a030','#8a5230','#5a3420','#e8b83a'
# ---- melena de rizos: tirabuzones de verdad por capas
casco(lo=.80,lat=.46,nuca=.16,vol=.11,surcos=8,col=P2);rg=np.random.default_rng(8)
def rizo(p,o,l,r,g_,c,vu=2.2,cae=.8):
    o=nor(o);u=nor(np.cross(o,[.1,.2,1]));w=np.cross(o,u);t=np.linspace(0,1,15);ang=t*vu*2*PI_+rg.uniform(0,6);eje=p+np.outer(t*l*.55,o)+np.outer(-t**1.3*l*cae,[0,0,1]);Q=eje+(np.cos(ang)[:,None]*u+np.sin(ang)[:,None]*w)*(r*(1-.35*t))[:,None];gordo(list(Q),g_,g_*.72,col=c,pt=P3,g0=.35,g1=.65,n=15,punta=.72,ref=p-o*.05,brillo=.5)
for u,n_,l,r,g_ in((.985,5,.055,.024,.022),(.92,10,.075,.025,.022),(.82,13,.095,.026,.022),(.68,11,.115,.026,.022),(.52,11,.125,.026,.022),(.36,9,.125,.024,.021)):
    for i in range(n_):
        a=(360*i/n_+u*500+rg.uniform(-8,8)+180)%360-180
        if u<.80 and abs(a)<66: continue
        if u<.5 and abs(a)<74: continue
        rizo(sobre(a,u,.13),nor(sobre(a,u,.3)-np.array([0,.02,.55*HC])),l*rg.uniform(.85,1.15),r,g_*rg.uniform(.9,1.15),PE if rg.random()<.62 else P2,cae=.35+.75*(1-u))
for a,u in((-40,.80),(-18,.82),(8,.83),(30,.81),(50,.77)): rizo(sobre(a,u,.17),nor([np.sin(np.radians(a)),-1,.3]),.062,.017,.018,PE if a%4 else P3,vu=1.5,cae=.75)
L=np.array([sobre(a,.83+.03*np.cos(np.radians(a)),.245) for a in np.linspace(-86,86,17)]);cab([(*tubo(L,lambda t,q:np.sqrt(1/((np.cos(q)/.006)**2+(np.sin(q)/.017)**2)),up=lambda q:q*[1,1,.3],m=8)[:2],RO)],'panuelo','tela')
for i,(dx,dz) in enumerate(((.034,.012),(-.022,.020))): b=sobre(-46,.86,.255);cab([(*elip(b+[-dx,-.01,dz],(.030,.010,.019),6,10,giro(0,30-55*i)),RO)],f'lazo{i}','tela')
# ---- blusa bordada
BL=top(CR,z0=.05,manga=1.72,cuello=.0,off=.016,sim=dict(frames=20,sobra=.05,rig=8),infla=((1.45,.30,.012),(.35,.25,.006)),puno=(RO,.010,.017),nom='blusa',dec=.30,zonas=[(lambda Q,c:np.where(bw(c)>.35,np.minimum(bz(c)-1.52,1.60-bz(c))*.25,-1),TU)])
# ---- poncho con cenefa de llamas geometricas y flecos trenzados
bd=[TU,TU,RO,TU,TU,TU,CR,RO,T2,CR]
def rayP(t,a,v):
    d=np.degrees(a)%360;i=np.clip((t*21).astype(int),0,20);c=np.tile(hx(TU),(len(t),1));c[(t<.10)]=hx(RO);c[(np.abs(t-.36)<.028)]=hx(RO);k=np.abs((d%24)-12);c[(t>.44)&(t<.70)&(k<(11-np.abs(t-.57)*84))]=hx(NA);c[(t>.50)&(t<.64)&(k<(5.5-np.abs(t-.57)*70))]=hx(CR);c[(np.abs(t-.755)<.028)]=hx(CR);c[(t>.80)&(t<.90)&(((d/8)%2)<1)]=hx(RO);c[(t>.80)&(t<.90)&(((d/8)%2)>=1)]=hx(T2);c[t>.92]=hx(CR);return c
def rec(a,t): sh=abs(bon('upperarm01.L')[0]);d=np.array([np.sin(a),-np.cos(a),0]);q=np.array([d[0]*.074,bon('neck01')[1]+d[1]*.080,Z(1.20)]);r=np.array([d[0]*(sh+.150),cw0*.6+d[1]*.24,Z(.50-.12*abs(np.cos(a))**3)]);return q*(1-t)+r*t+np.array([0,0,.068*np.sin(PI_*min(1,t*1.05))])
panel('poncho','spine01',None,None,TU,(0,360),nc=15,seg=1,filas=22,rec=rec,pat=rayP,c=4|2|32,k=16,kf=0,g=4,r=.02,d=.8);A_=[o for o in OB if o['n']=='poncho'][0];G_=[]
for i in range(60): a=i/60*2*PI_;p=rec(a,1.);o=nor((p-[0,cw0*.6,p[2]])*[1,1,0]);G_.append((*tubo([p+[0,0,.004],p+o*.004+[0,0,-.026],p+o*.002+[0,0,-.050]],lambda t,q:.0064*(1+.35*np.sin(t*9)),m=4)[:2],[RO,NA,CR][i%3]))
v,f,c=une(G_);_,ix=cKDTree(A_['V']).query(v);mete('flecos',v,f,c,'tela',None,wc=[A_['wc'][i] for i in ix])
cuello_(R2,r=.022,z_=1.18,ra=.080,alto=.026,pat=lambda t,a,v:np.where((np.sin(t*120)>0)[:,None],hx(RO),hx(R2)));fijo([(*torno([0,bon('neck01')[1]-.108,Z(1.12)],[(-.005,.022),(.006,.024),(.010,.017),(.011,0)],14,giro(74)),OR),(*elip([0,bon('neck01')[1]-.120,Z(1.12)+.002],(.011,.007,.011),6,10),'#3ad0c0')],'spine01','broche','metal')
for x,c_ in((-.018,RO),(.018,NA)): p=np.array([x*.6,bon('neck01')[1]-.112,Z(1.10)]);cinta(f'pom{x}','spine01',[p,p+[x*.6,-.014,-.05],p+[x,-.016,-.12]],.004,CR,th=1,seg=2,g=6,k=6,c=2,nn=6);v,f=elip(p+[x,-.016,-.132],.018,6,9);mete('pompon',v,f,np.tile(hx(c_),(len(v),1)),'tela',None,wc=reparte(f'pom{x}',v))
# ---- falda de capas y mallas
fp=lambda t,a,v:np.where((t>.92)[:,None],hx(RO),np.where(((t>.50)&(t<.80))[:,None],np.where((np.abs((np.degrees(a)%18)-9)<(8.5-np.abs(t-.65)*52))[:,None],hx(NA),hx(PA)),np.where((np.abs(t-.86)<.03)[:,None],hx(CR),hx(PA))));fp2=lambda t,a,v:np.where((t>.865)[:,None],hx(CR),fp(t/.86,a,v));falda(.16,.42,.105,fp2,off=.024,nc=12,seg=2,n='fal',filas=26,tabla=.006,nt=12,dient=.013)
pant('#3a3458',z1=.1,t1=1.4,off=.005,sim=None,arr=0,dec=.3,sub=0)
# ---- calentadores de lana cruda con cintas cruzadas y botas
for s in 'LR':
    r=rama(s,'p');Lc=[]
    funda('p',s,1.10,1.84,lambda t,a:.024+.007*np.sin(t*46+np.sin(a*3)),CR,n=17,m=18,nom='lanaP')
    lana([r(1.12)+np.array([np.sin(a)*.084,-np.cos(a)*.088,0]) for a in np.linspace(0,2*PI_,15)[:-1]],.026,'#fbf6ea',n=16,filas=3,nom='vueltaL',s=6,pesos=lambda v,s=s:pw(v,solo={'lowerleg01.'+s:1}))
    for k_ in(1,-1): ts=np.linspace(1.18,1.82,26);fijo([(*tubo([r(t)+np.array([np.sin(k_*i*.52)*(.092-.026*(t-1.18)),-np.cos(k_*i*.52)*(.098-.026*(t-1.18)),0]) for i,t in enumerate(ts)],.0055,up=lambda q:(q-r(1.5))*[1,1,0],m=5)[:2],RO)],{'lowerleg01.'+s:1},'cruce','tela')
calza(CU,CO,punta='#a86a40',talon=CO,lengua='#a86a40',vira=CR,cordon=RO,cana=.045,alto=.026,ancho=1.10,ojal=OR)
# ---- zurron de pastora
bandolera(CU,s=-1,off=.060,alto=.012) if 0 else None;q=elipse(.02,.095)(-1.35);fijo([(*caja(q+[0,0,-.030],(.030,.055,.050)),CU),(*caja(q+[-.004,0,.006],(.034,.058,.026)),'#a86a40'),(*elip(q+[-.040,0,-.010],(.006,.010,.010),6,9),OR)],'spine05','zurron','plas')
aro('b',1.86,.004,.0055,OR,lados='L',mat='metal');aro('b',1.80,.004,.0055,'#3ab0a0',lados='L');aro('b',1.86,.004,.0055,RO,lados='R')
termina();caraw(ojo=('#1a5a4a','#3aa884','#c8ffd8'),ceja='#a8481f',cg=.018,labio='#c4584e',labio2='#dc8070',pecas=4,rubor=.46,bs='sonrisa',pest=.8,eh=.084)
