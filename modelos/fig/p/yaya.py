cuerpo('yaya',g='f',edad=1,mus=.3,peso=.62,pier=-.7,hom=-.2,cint=-.3,H=.340,piel='#d9a074',mano=.4)
cabeza(mand=1.05,menton=.95,moflete=1.18,nariz=1.18,narizx=1.4,labio=.7,pomulo=.35)
PE,P2,P3='#ece8f2','#cfc8dc','#ffffff';MO,M2,M3,AM,A2,A3,RO,R2,CR,OR,CU,CO,TU='#6a3a86','#4e2868','#8a58a6','#eaa838','#c8802a','#ffd88a','#cc3f2e','#8e2420','#f8efdf','#e8b83a','#8a5230','#5a3420','#3ab0a4'
# ---- pelo tirante hacia el mono, corona de trenza y aguja con la luna
casco(lo=.82,lat=.50,nuca=.20,vol=.080,surcos=14,col=PE,peina=.8,am=.010)
for s in(1,-1):
    for a,u,w in((7,.835,.030),(22,.80,.034),(38,.73,.034),(54,.63,.032),(68,.52,.028)): gordo([sobre(s*a,u,.055),sobre(s*(a*1.05+4),min(.97,u+.09),.130),sobre(s*(a*.9+22),.955,.125),np.array([s*.020,.05,1.06*HC])],w,.016,col=PE if int(a)%4 else P2,pt=P3,g0=.05,g1=.5,n=10,punta=.97)
    gordo([sobre(s*70,.50,.08),sobre(s*76,.36,.13),sobre(s*72,.20,.12),sobre(s*78,.11,.15)],.012,.007,col=PE,n=8,punta=.2)
for i,a in enumerate((120,145,170,190,215,240)): gordo([sobre(a,.20,.055),sobre(a,.45,.115),sobre(a,.75,.125),np.array([0,.06,1.05*HC])],.040,.018,col=PE if i%2 else P2,pt=P3,g0=.4,g1=.9,n=9,punta=.97)
b=np.array([0,.055,1.12*HC])
for i in range(8): a=i/8*2*PI_;gordo([b+[np.cos(a)*.036,np.sin(a)*.036,-.018],b+[np.cos(a+.6)*.056,np.sin(a+.6)*.054,.022],b+[np.cos(a+1.4)*.034,np.sin(a+1.4)*.034,.058],b+[np.cos(a+2.2)*.004,np.sin(a+2.2)*.004,.068]],.034,.021,col=PE if i%2 else P2,pt=P3,n=9,ref=b)
G_=[]
for k_ in range(3): t=np.linspace(0,2*PI_,49);R_=.066+.010*np.cos(t*9+k_*2*PI_/3);G_.append((*tubo(np.stack([b[0]+np.cos(t)*R_,b[1]+np.sin(t)*R_*.96,b[2]-.020+.010*np.sin(t*9+k_*2*PI_/3)],1),.0125,up=(0,0,1),m=6,cap=False)[:2],(PE,P2,P3)[k_]))
cab(G_,'corona','pelo')
lu=lambda c,r,R:(*tubo([c+R@np.array([np.sin(q)*r,0,np.cos(q)*r]) for q in np.linspace(.75,2*PI_-.75,17)],lambda t,q:.0012+.0085*np.sin(PI_*t),up=lambda q:R@np.array([0,1,0]),m=7)[:2],OR)
cab([(*tubo([b+[-.120,-.012,-.004],b+[.128,-.012,.034]],lambda t,q:.0052+.001*t,m=7)[:2],R2),(*elip(b+[-.124,-.012,-.005],.009,6,9),OR),lu(b+[.152,-.014,.044],.024,giro(0,55)),(*elip(b+[.150,-.014,.040],.0085,6,9),TU)]+[(*tubo([b+[.140+.012*i,-.014,.020],b+[.140+.012*i,-.016,-.008-.010*(i%2)]],.0022,m=4)[:2],OR) for i in range(3)]+[(*elip(b+[.140+.012*i,-.016,-.014-.010*(i%2)],.0055,5,7),(RO,TU,AM)[i]) for i in range(3)],'aguja','metal')
# ---- gafas redondas con cristal y cordon de cuentas
AC=[];LE=[]
for s in(1,-1):
    c=en(s*.165,.405,.026);a=np.linspace(0,2*PI_,23);ar=lambda k:c+np.stack([np.cos(a)*.0415*k,.012*s*np.cos(a),np.sin(a)*.0385*k],1);AC.append((*tubo(ar(1),.0046,up=(0,-1,0),m=6,cap=False)[:2],'#c89a3a'));AC.append((*tubo([c+[s*.0415,.012,0],sobre(s*78,.43,.045),sobre(s*94,.40,.030)],.0036,m=5)[:2],'#c89a3a'))
    LE.append((*tubo([c+[-.016,-.003,.020],c+[-.024,-.002,.006]],.0022,m=4)[:2],'#ffffff'))
AC.append((*tubo([en(-.035,.425,.022),en(.0,.445,.026),en(.035,.425,.022)],.0044,m=6)[:2],'#c89a3a'));cab(AC,'gafas','metal');cab(LE,'reflejo','luz')
for s in(1,-1): p=sobre(s*92,.285,.02);cab([(*torno(p+[s*.018,0,-.016],[(-.004,0),(-.002,.012),(.002,.012),(.004,0)],12,giro(0,s*90)),OR),(*elip(p+[s*.020,0,-.040],(.007,.007,.011),6,8),TU)],'pend','metal')
# ---- blusa de mangas con vuelo y puno bordado
BL=top(MO,z0=.02,manga=1.52,cuello=.0,off=.016,sim=dict(frames=20,sobra=.05,rig=8),infla=((1.25,.28,.016),(.35,.25,.008)),puno=(AM,.012,.022),nom='blusa',dec=.30,zonas=[(lambda Q,c:np.where(bw(c)>.35,np.minimum(bz(c)-1.30,1.38-bz(c))*.25,-1),RO)])
aro('b',1.86,.004,.0062,OR,lados='L',mat='metal');aro('b',1.80,.004,.0062,TU,lados='L');aro('b',1.86,.004,.0062,RO,lados='R')
# ---- falda con las fases de la luna bordadas y volante
def fL(t,a,v):
    d=np.degrees(a)%360;c=np.tile(hx(MO),(len(t),1));c[np.sin(a*14)>.86]=hx(M2);c[(np.abs(t-.60)<.012)|(np.abs(t-.86)<.012)]=hx(AM);k=(d//36).astype(int);x=((d%36)-18)/12.0;y=(t-.73)/.085;f=np.array([0,.55,1.1,1.1,.55])[k%5]*np.where(k%5>2,-1,1);ll=(x*x+y*y<1)&~(((x-f)**2+y*y<1)&(np.abs(f)<2.5)&(k%5!=0));c[(t>.612)&(t<.848)]=hx(M2);c[ll&(k%5!=0)]=hx(A3);c[(x*x+y*y<1)&(k%5==0)&(x*x+y*y>.55)]=hx(AM);c[t>.92]=hx(RO);return c
falda(.22,.62,.10,fL,off=.026,nc=12,seg=2,n='fal',filas=36,nt=24,tabla=.003,forro=M2)
# ---- delantal con bolsillo, cuchara de palo y ovillo
dl=lambda t,a,v:np.where((t>.93)[:,None],hx(RO),np.where((np.abs(np.degrees(a))>46)[:,None],hx(A3),np.where(((t>.78)&(t<.90)&(np.abs(((np.degrees(a)/9)%2)-1)<1-np.abs(t-.84)/.06))[:,None],hx(RO),np.where((np.abs(t-.75)<.012)[:,None],hx(TU),hx(CR)))))
falda(.24,.46,.085,dl,ang=(-52,52),off=.044,nc=6,seg=2,n='del',r=.05,filas=30,nt=7,dient=.010,forro='#dccdb4')
pegada('del','fal');A_=[o for o in OB if o['n']=='del'][0];_t=cKDTree(A_['V'])
def pega(V_,F_,C_,nom,mat='tela'): p=V_.mean(0);_,i=_t.query(p);mete(nom,V_,F_,C_,mat,None,wc=[A_['wc'][i]]*len(V_))
p=elipse(.06,.070)(0)+np.array([.055,-.028,-.055]);v,f,c=une([(*caja(p,(.044,.012,.036)),A3),(*caja(p+[0,-.003,.034],(.047,.013,.007)),RO),(*tubo([p+[-.018,0,.020],p+[-.026,-.004,.085]],.0052,m=6)[:2],CU),(*elip(p+[-.029,-.006,.104],(.016,.008,.022),7,10),'#a86a40'),(*elip(p+[.018,-.002,.052],.026,9,13),TU)]+[(*tubo([p+[.018,-.002,.052]+giro(q*50,q*70,q*40)@np.array([np.cos(e)*.0268,np.sin(e)*.0268,0]) for e in np.linspace(0,2*PI_,17)],.0024,m=4,cap=False)[:2],'#2a8a80') for q in range(4)]);pega(v,f,c,'bolsa')
cinto(.24,RO,off=.050,alto=.017,heb='redonda',heb_col=OR,tach=None) if 1 else 0
# ---- mantoncillo de punto gordo con flecos
def pt_(t,a,v):
    d=np.degrees(a)%360;c=np.tile(hx(AM),(len(t),1));x=np.abs((d/6)%1-.5)*2;y=(t*15+x*.9)%1;c[y<.26]=hx(A2);c[(np.abs(t-.30)<.035)|(np.abs(t-.80)<.035)]=hx(CR);k=np.abs(((d/18)%1)-.5)*2;c[(t>.42)&(t<.70)&(np.abs(k-.0)<(.95-np.abs(t-.56)*7))]=hx(RO);c[(t>.48)&(t<.64)&(k<(.45-np.abs(t-.56)*6))]=hx(A3);c[t>.92]=hx(RO);return c
def rec(a,t): sh=abs(bon('upperarm01.L')[0]);d=np.array([np.sin(a),-np.cos(a),0]);q=np.array([d[0]*.078,bon('neck01')[1]+d[1]*.084,Z(1.19)]);r=np.array([d[0]*(sh+.125),cw0*.6+d[1]*.235,Z(.60-.16*abs(np.cos(a))**2.2)]);return q*(1-t)+r*t+np.array([0,0,(.066+.030*abs(np.sin(a))**2)*np.sin(PI_*min(1,t*1.05))])+d*(.020+.022*abs(np.sin(a)))*np.sin(PI_*t)
panel('manton','spine01',None,None,AM,(0,360),nc=15,seg=1,filas=26,nt=26,tabla=.002,rec=rec,pat=pt_,c=4|2|32,k=16,kf=0,g=4,r=.02,d=.8);M_=[o for o in OB if o['n']=='manton'][0];G_=[]
for i in range(58): a=i/58*2*PI_;p=rec(a,1.);o=nor((p-[0,cw0*.6,p[2]])*[1,1,0]);G_+=[(*elip(p+[0,0,-.004],(.007,.007,.006),4,6),RO),(*tubo([p+[0,0,-.006],p+o*.004+[0,0,-.030],p+o*.002+[0,0,-.056]],lambda t,q:.0050+.0035*t,m=4)[:2],[CR,AM][i%2])]
v,f,c=une(G_);_,ix=cKDTree(M_['V']).query(v);mete('flecos',v,f,c,'tela',None,wc=[M_['wc'][i] for i in ix])
cuello_(A2,r=.026,z_=1.175,ra=.088,alto=.030,pat=lambda t,a,v:np.where((np.sin(t*150)>0)[:,None],hx(AM),hx(A2)))
q=np.array([0,bon('neck01')[1]-.128,Z(1.085)]);fijo([(*torno(q,[(-.006,.028),(.005,.031),(.010,.024),(.011,0)],18,giro(72)),M2),lu(q+[0,-.014,.003],.018,giro(-16,0,0)),(*elip(q+[.006,-.017,.004],.0062,6,9),'#ffffff')],'spine01','broche','metal')
# ---- medias de rayas y botas de fieltro bordadas con lana
pant(R2,z1=.1,t1=1.96,off=.006,sim=None,arr=0,dec=.3,sub=0,zonas=[(lambda Q,c:.011-np.abs((Q[:,2]/.044)%1-.5)*.044,CR)])
calza('#e0cdb0','#7a4a2c',punta=RO,talon=RO,vira=AM,cordon=None,cana=.060,alto=.026,ancho=1.14,ojal=OR,zonas=[(lambda v,y,z,x:.0075-np.abs(v[:,2]-z-.075),TU)])
for s in 'LR': r=rama(s,'p');lana([r(1.80)+np.array([np.sin(a)*.064,-np.cos(a)*.068,0]) for a in np.linspace(0,2*PI_,13)[:-1]],  .034,'#fbf6ea',n=15,filas=3,nom='vuelta',s=6,pesos=lambda v,s=s:pw(v,solo={'lowerleg01.'+s:1}))
termina();caraw(ojo=('#3a2418','#7a5030','#e0b880'),ceja='#e6e2ea',cg=.018,cy=.545,eh=.062,R=.058,labio='#b86058',labio2='#cc8478',arrugas=2.4,rubor=.5,pest=0,bs='sonrisa',ex=.165)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'yaya')
