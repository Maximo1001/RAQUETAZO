cuerpo('drako',g='m',mus=1,peso=.45,pier=.10,hom=.75,cint=.35,H=.300,piel='#c23a26',piel2='#7a1f22',mano=.75,baj=.052)
RO,RC,RD,RN,CR,CO,OR,ON,NE,NM,HU2,HP='#c8402a','#e8683a','#8a2424','#5a161e','#f2c874','#d89a4a','#f0b838','#b87a1c','#241d32','#3a3050','#ecd8a4','#2a1c22'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_
# ---- cabeza: craneo, hocico, pomulos, arcos de las cejas, narinas
X['sup']=lambda a,u,f=True:np.stack(np.broadcast_arrays(.30*np.sin(a),-.30*np.cos(a),u),-1)
e=Esc(.0050)
e.elip(E3(0,.045,.185),E3(.092,.105,.088),RO,k=.03).elip(E3(0,.075,.115),E3(.078,.085,.085),RO,k=.04).cap([E3(0,-.02,.150),E3(0,-.105,.140),E3(0,-.175,.122),E3(0,-.238,.110)],[.076*H_,.060*H_,.049*H_,.042*H_],RC,k=.045,plano=((0,0,1),.72))
for s in(1,-1):
    e.cap([E3(s*.022,-.140,.176),E3(s*.050,-.108,.205),E3(s*.088,-.058,.222),E3(s*.112,.010,.226)],[.012*H_,.021*H_,.022*H_,.012*H_],RD,k=.018)
    e.cap([E3(s*.052,-.120,.128),E3(s*.088,-.050,.128),E3(s*.104,.030,.140)],[.014*H_,.028*H_,.020*H_],RO,k=.030);e.elip(E3(s*.024,-.226,.136),E3(.017,.020,.014),RC,k=.016);e.elip(E3(s*.036,-.205,.095),E3(.020,.030,.012),RC,k=.014)
    e.elip(E3(s*.031,-.238,.142),E3(.0075,.011,.0065),RN,k=.006).resta();e.elip(E3(s*.066,-.104,.176),E3(.030,.030,.024),RD,k=.012).resta()
e.cap([E3(0,-.215,.150),E3(0,-.150,.172),E3(0,-.08,.205),E3(0,.0,.268)],[.007*H_,.013*H_,.016*H_,.012*H_],RD,k=.018)
V,TT_=e.malla(4400);N=norm_(V,TT_);C=e.colores(V,.012)
C=np.where((V[:,2]<(.108*H_))[:,None]&(V[:,1]<-.10*H_)[:,None],hx(CO),C);C=mix(C,hx(RN)[None],.9*np.exp(-np.min([np.linalg.norm(V-E3(s*.031,-.240,.142),axis=1) for s in(1,-1)],0)/.006))
en_cabeza(V,TT_,C,'craneo')
# ---- mandibula con hueso propio, encias, lengua y dientes
m=Esc(.0050);m.cap([E3(0,.05,.085),E3(0,-.06,.070),E3(0,-.155,.066),E3(0,-.222,.070)],[.066*H_,.050*H_,.038*H_,.028*H_],CR,k=.03,plano=((0,0,1),.52));m.elip(E3(0,-.222,.060),E3(.024,.020,.020),CR,k=.02)
for s in(1,-1): m.cap([E3(s*.070,.040,.105),E3(s*.052,-.060,.085),E3(s*.030,-.200,.082)],[.022*H_,.014*H_,.011*H_],RO,k=.018)
m.elip(E3(0,-.110,.100),E3(.032,.110,.014),RN,k=.008).resta()
Vm,Tm=m.malla(1900);Nm=norm_(Vm,Tm);Cm=m.colores(Vm,.010);am=1-suave((Vm[:,1]-.00)/.06);en_cabeza(Vm,Tm,Cm,'mandibula',hx_='man',a=am);gestos(man=E3(0,.045,.105),par=E3(0,-.094,.178))
bo=Esc(.006);bo.cap([E3(0,-.02,.104),E3(0,-.12,.098),E3(0,-.19,.096)],[.046*H_,.036*H_,.026*H_],'#6a1420',plano=((0,0,1),.55));Vb,Tb=bo.malla(500);en_cabeza(Vb,Tb,'#6a1420','paladar');l=Esc(.006);l.cap([E3(0,-.02,.080),E3(0,-.10,.083),E3(0,-.175,.083)],[.022*H_,.021*H_,.013*H_],'#e0606a',plano=((0,0,1),.42));Vl,Tl=l.malla(420);en_cabeza(Vl,Tl,'#e0606a','lengua',hx_='man')
def diente(p,l_,r,inc=(0,0),ab=1): v,f,_,_=tubo([p,p+np.array([inc[0]*.4,inc[1]*.4,-ab*l_*.5]),p+np.array([inc[0],inc[1],-ab*l_])],lambda t,q:r*(1-t)**.8+.0008,up=(0,1,0),m=6);return v,f,'#fff8e6'
A=[];Bd=[]
for s in(1,-1):
    for y,x,l_ in((-.232,.018,.020),(-.215,.036,.036),(-.190,.043,.018),(-.165,.048,.022),(-.138,.053,.018),(-.110,.058,.022),(-.082,.063,.017)): A.append(diente(E3(s*x,y,.101),l_*H_,.0072*H_,(s*.003,-.003)))
    for y,x,l_ in((-.225,.012,.016),(-.204,.027,.028),(-.176,.034,.015),(-.150,.039,.018),(-.122,.044,.014)): Bd.append(diente(E3(s*x,y,.080),l_*H_,.0062*H_,(s*.002,-.002),-1))
v,f,c=une(A);en_cabeza(v,tri_(f),c,'dientesA','brillo');v,f,c=une(Bd);en_cabeza(v,tri_(f),c,'dientesB','brillo','man')
# ---- ojos de reptil
for s in(1,-1): ojo3(E3(s*.066,-.094,.178),.027*H_,(s*.62,-1,.05),'#ffe9a0','#f09018','#ffd84a',raja=1,tam=.80,parp=RD,parp2=RO,ceja=-16,lad=s,sube=.42)
# ---- cuernos anillados, cuernos menores, puas de mejilla, abanicos y bigotes
def cuerno(L,r,n=18,an=9,c1=HU2,c2=CO,pt=HP,nom='cuerno',bajo=.74):
    v,f,t,a=tubo(spl(np.array(L),n*2),lambda t,q:r*(1-t)**.72*(1+.075*np.abs(np.sin(t*an*PI_))*(t<bajo))+.0012,up=(1,0,0),m=11);c=np.where((np.abs(np.sin(t*an*PI_))<.42)[:,None],hx(c2),hx(c1));c=np.where((t>bajo)[:,None],hx(pt),c);en_cabeza(v,tri_(f),c,nom,'plas')
for s in(1,-1):
    cuerno([E3(s*.066,.045,.245),E3(s*.120,.085,.300),E3(s*.190,.110,.380),E3(s*.222,.070,.480),E3(s*.190,.010,.570)],.036*H_,an=10);cuerno([E3(s*.092,.075,.200),E3(s*.140,.135,.215),E3(s*.170,.195,.262)],.020*H_,n=10,an=5,nom='cuerno2');[cuerno([E3(s*x,y,z),E3(s*(x+.030),y+.035,z-.006+dz),E3(s*(x+.044),y+.080,z+dz*1.6)],r*H_,n=7,an=3,nom='pua') for x,y,z,r,dz in((.100,.020,.150,.013,.006),(.090,.035,.115,.012,-.010),(.072,.030,.080,.010,-.018))]
    # abanico membranoso
    b=E3(s*.098,.060,.165);ra=[E3(s*.175,.120,.245),E3(s*.205,.150,.195),E3(s*.205,.165,.135),E3(s*.170,.150,.080)];V_=[b];F_=[];P_=[]
    for i,r_ in enumerate(ra): V_+=[b+(r_-b)*.55,r_]
    for i in range(3): V_.append((ra[i]+ra[i+1])/2*.86+b*.14)
    F_=[(0,1+2*i,3+2*i) for i in range(3)]+[q for i in range(3) for q in((1+2*i,2+2*i,9+i),(1+2*i,9+i,3+2*i),(3+2*i,9+i,4+2*i))];en_cabeza(np.array(V_),F_,np.where(np.isin(np.arange(12),(2,4,6,8,9,10,11))[:,None],hx(OR),hx('#e8782e')),'abanico','tela');v,f,c=une([(*tubo([b,(b+r_)/2+[0,.004,.0],r_+(r_-b)*.10],lambda t,q:.0065*(1-t*.8),up=(1,0,0),m=5)[:2],RD) for r_ in ra]);en_cabeza(v,tri_(f),c,'varillas','plas')
    cinta(f'big{s}','head',O+np.array([E3(s*.040,-.225,.118),E3(s*.085,-.255,.120),E3(s*.125,-.235,.075),E3(s*.140,-.200,.010),E3(s*.128,-.190,-.050)]),lambda t:.0085*(1-t)+.0018,OR,th=1,seg=4,g=2.4,k=6,c=0,nn=11)
# cresta de placas: de la frente a la cola
def placaC(p,n_,t_,h,w): b_=np.cross(n_,t_);q=[p-t_*w*.55-n_*h*.06,p+t_*w*.55-n_*h*.06,p+t_*w*.95+n_*h,p+t_*w*.15+n_*h*.62];g_=.0055;return np.array([x+b_*g_ for x in q[:3]]+[x-b_*g_ for x in q[:3]]+[q[3]-t_*w*.3+0*b_]),[(0,1,2),(3,5,4),(0,2,6),(3,6,5),(0,6,3),(2,5,6),(1,4,5),(1,5,2)],OR
Q=[(E3(0,-.045,.258),E3(0,-.5,1),E3(0,1,.35),.026),(E3(0,.01,.272),E3(0,-.1,1),E3(0,1,.0),.040),(E3(0,.07,.265),E3(0,.35,1),E3(0,1,-.35),.050),(E3(0,.125,.225),E3(0,.8,.7),E3(0,.7,-.8),.050),(E3(0,.148,.170),E3(0,1,.25),E3(0,.25,-1),.044),(E3(0,.150,.115),E3(0,1,0),E3(0,0,-1),.038)];v,f,c=une([placaC(p,nor(a),nor(b),h*H_,.020*H_) for p,a,b,h in Q]);en_cabeza(v,tri_(f),c,'cresta','plas')
# escamas de la cabeza
dO=lambda V:np.min([np.linalg.norm(V-E3(s*.066,-.100,.178),axis=1) for s in(1,-1)],0)
escamas(V,N,hw(V),lambda q:((q[:,2]>.118*H_)&(dO(q)>.036)&(q[:,1]>-.205*H_)&(N[:,2]>-.35)).astype(float),lambda q:np.clip(.0135+.085*(q[:,1]+.20),.0125,.026),lambda q:C[:len(q)]*1.0,lambda q:np.tile([0,1.,.25],(len(q),1))+np.c_[q[:,0]*4,0*q[:,0],0*q[:,0]],n=430,nom='escC',alza=.30);OB[-1]['V']=OB[-1]['V']+O
# ---- cuerpo: escamas en cuello, brazos y piernas; placas del vientre
Vc,Tc,Nc,wc_=cuerpo_t(1);cc_=coord(Vc,wc_);azb=np.maximum(cc_['bLw'],cc_['bRw']);pzb=np.maximum(cc_['pLw'],cc_['pRw']);bt=np.where(cc_['bLw']>cc_['bRw'],cc_['bL'],cc_['bR']);pt_=np.where(cc_['pLw']>cc_['pRw'],cc_['pL'],cc_['pR'])
fr_=(Vc[:,1]<cw0+.03)&(np.abs(cc_['a'])<44)
bajaD=np.zeros_like(Vc)
for s in 'LR':
    for k in 'bp': r=rama(s,k);w_=(cc_[k+s+'w']>.4);bajaD[w_]=nor(r(2)-r(0))
bajaD[np.abs(bajaD).sum(1)<.1]=[0,0,-1.]
ton=lambda q:mix(mix(np.tile(hx(RO),(len(q),1)),hx(RD)[None],.75*suave((ruido3(q,30)-.15)/.5)),hx(RC)[None],.55*suave((-ruido3(q,24,2)-.25)/.5))
zE=((azb>.4)&(bt>.42)&(bt<1.93))|((pzb>.5)&(pt_>.45)&(pt_<1.90))|((cc_['cab']<.6)&(azb<.4)&(Vc[:,2]>Z(1.02))&~fr_)
escamas(Vc,Nc,wc_,lambda q:zE.astype(float),lambda q:np.where(pzb>.5,.034,np.where(azb>.4,.027,.026)),ton,lambda q:bajaD,n=1150,nom='escB',alza=.26,s=3)
an_=lambda c:np.abs(c['a'])
for i,z0_ in enumerate(np.linspace(-.02,1.10,11)):
    dz=.118;cp=lambda Q,c,z0_=z0_,dz=dz:np.where((c['bLw']+c['bRw']<.45)&(Q[:,1]<cw0),np.minimum((40-6*np.abs(c['z']-.8)-an_(c))*.0026,np.minimum(Q[:,2]-Z(z0_),Z(z0_+dz)-Q[:,2])),-1);prenda(f'placa{i}',cp,lambda Q,c,z0_=z0_:.006+.011*np.clip((z0_+.118-c['z'])/.118,0,1),CR if i%2 else '#e8b860',suav=2,sub=0,borde=.012,forro=CO,tapa=False,margen=.03,mat='plas',gl=.04)
# ---- casaca abierta con cuello alto
bw=lambda c:c['bLw']+c['bRw'];n0=bon('neck01');bz=lambda c:np.maximum(c['bL']*(c['bLw']>.35),c['bR']*(c['bRw']>.35))
def manga_(c,t1): f=np.full(len(c['z']),1.);[np.minimum.at(f,np.flatnonzero(c['b'+s+'w']>.35),((t1-c['b'+s])*.25)[c['b'+s+'w']>.35]) for s in 'LR'];return f
cas=lambda Q,c:np.minimum(np.minimum(np.minimum(np.where(bw(c)>.35,1,Q[:,2]-Z(.05)),manga_(c,.86)),-.012-(Q[:,2]-n0[2])-(Q[:,1]-n0[1])*.4),np.where((Q[:,1]<cw0+.02)&(bw(c)<.5),np.abs(Q[:,0])-.078-.030*suave((c['z']-.3)/.7),1.))
J=prenda('casaca',cas,lambda Q,c:.026+.018*np.exp(-((bz(c)-.55)/.30)**2)*(bz(c)>.01),NE,suav=14,dec=.34,gl=.052,forro='#7a1f2c',borde=.016,sim=dict(frames=20,sobra=.03,rig=14),zonas=[(lambda Q,c:np.where(bw(c)>.35,(bz(c)-.72)*.25,-1),'#8a2430')])
for l in J.lz:
    q=J.V[l]
    if abs(q[:,0].mean())>.1: filo(J,l,.016,OR,alto=.020,nom='puñoO',mat='metal',m=8,sube=.0);filo(J,l,.010,ON,alto=.010,nom='puñoO2',mat='metal',sube=-.034,fuera=.004)
    else:
        for s in(1,-1): ab=np.array([p for p in l if J.V[p][0]*s>0 and J.V[p][1]<cw0-.03 and abs(J.V[p][0])<.15 and J.V[p][2]>Z(.09)]);ab=ab[np.argsort(J.V[ab][:,2])];filo(J,ab,.010,OR,alto=.017,nom=f'galon{s}',mat='metal',cier=False,n=26,suav=6);filo(J,ab,.006,ON,alto=.006,nom=f'galonb{s}',mat='metal',cier=False,n=24,suav=6,fuera=.006,sube=.0)
# cuello alto de dos caras con picos dorados
a=np.linspace(-2.25,2.25,28)+PI_;R1,R2=[],[]
for q,z,kk in((.098,Z(1.10),0),(.125,Z(1.10)+.055,1),(.190,Z(1.10)+.135,2)): R1.append(np.stack([np.sin(a)*q,n0[1]+.012-np.cos(a)*q*.92,z+.040*np.cos((a-PI_)*1.0)*kk/2-.0*a],1))
v=np.concatenate(R1+[r+np.array([0,0,0])-(r-[0,n0[1],0])*[.045,.045,0] for r in R1]);n_=28;f=[(i*n_+j,i*n_+j+1,(i+1)*n_+j+1,(i+1)*n_+j) for i in range(2) for j in range(n_-1)]+[((i+4)*n_+j,(i+4)*n_+j+1,(i+3)*n_+j+1,(i+3)*n_+j) for i in range(2) for j in range(n_-1)];c=np.tile(hx(NE),(len(v),1));c[3*n_:]=hx('#8a2430');fijo([(v,f,c),(*tubo(R1[2],.0085,up=(0,0,1),m=6)[:2],OR)]+[(*tubo([R1[2][i],R1[2][i]+(R1[2][i]-R1[1][i])*.42],lambda t,q:.011*(1-t)+.001,m=6)[:2],OR) for i in(1,6,11,16,21,26)],'spine01','cuelloA','tela')
# hombreras: tres laminas con filo y puas
for s,q in(('L',1),('R',-1)):
    p=bon('upperarm01.'+s);b=bon('lowerarm01.'+s);d=nor(b-p);L=[]
    for i in range(3):
        c0=p+d*(.010+.040*i)+[q*.004,0,.012-.006*i];r=.096-.007*i;R=giro(0,q*(30+9*i),0);v,f=elip(c0,(r,r*1.06,r*.80),7,18,R,0,.50);L.append((v,f,np.where((np.arange(len(v))>=len(v)-18)[:,None],hx(OR),hx(NM if i%2 else NE))))
    for i,(ay,l_) in enumerate(((-38,.085),(0,.115),(38,.085))): dd=nor([q*.75,np.sin(np.radians(ay))*.8,.85]);b0=p+[q*.012,0,.012]+dd*.080;L.append((*tubo([b0-dd*.02,b0+dd*l_*.5+[0,0,.004],b0+dd*l_+[0,0,.022]],lambda t,qq:.021*(1-t)**.8+.001,up=(0,1,0),m=8)[:2],HU2));L.append((*torno(b0-dd*.006,[(-.006,.024),(.006,.022)],12,alinea([0,0,1],dd)),OR))
    fijo(L,{'upperarm01.'+s:1},'hombrera','metal')
# collar de cuentas doble y medallon con ojo
for ra,cae,n__,rr,zz in((.112,.085,22,.0125,1.04),(.135,.150,26,.0115,1.00)):
    V_=[]
    for i in range(n__):
        a_=-1.32+2.64*i/(n__-1);x=np.sin(a_)*ra;z=zz-(np.cos(a_)**1.6)*cae/.42*1.0;p=frente(min(1.06,z),x,.030);V_.append((*elip(p,rr*(1.15 if i%4==0 else .9),5,8),OR if i%4 else '#e04a34'))
    fijo(V_,'spine01','collar','metal')
p=frente(.60,0,.036);fijo([(*torno(p,[(-.006,.044),(.004,.047),(.012,.040),(.015,.0)],20,giro(90)),OR)]+[(*elip(p+[np.sin(a_)*.040,-.006,np.cos(a_)*.040],.0065,5,7),ON) for a_ in np.linspace(0,2*PI_,13)[:-1]],'spine02','medallon','metal');fijo([(*elip(p+[0,-.012,0],(.026,.014,.026),8,14),'#ffdf6a'),(*elip(p+[0,-.022,0],(.0055,.006,.021),7,9),HP)],'spine02','ojoM','brillo')
# cinturon, faldones y pantalon corto
ribete([elipse(.03,.040)(a_) for a_ in np.linspace(0,2*PI_,36,endpoint=False)],.010,OR,cier=True,alto=.030,nom='cinto',mat='metal',m=8);q=elipse(.03,.052)(0);fijo([(*caja(q,(.050,.012,.040)),ON),(*caja(q+[0,-.010,0],(.040,.008,.031)),OR),(*elip(q+[0,-.020,0],(.020,.010,.020),7,11),'#e04a34')]+[(*elip(elipse(.03,.054)(a_),(.012,.010,.012),6,8),ON) for a_ in(-1.5,-1.1,-.75,.75,1.1,1.5,2.2,-2.2)],'spine05','hebilla','metal')
def llamas(t,a_,v): return np.where((t>.90+.05*np.sin(a_*26))[:,None],hx('#ffd84a'),np.where((t>.78+.06*np.sin(a_*26+1))[:,None],hx('#f0862a'),np.where((t>.66+.07*np.sin(a_*26+2))[:,None],hx('#a82a2c'),hx(NE))))
falda(.04,.90,.17,llamas,ang=(48,312),off=.034,nc=12,seg=5,n='man',filas=26,forro='#6a1a2a',dient=.045,nt=18);falda(.02,.40,.05,lambda t,a_,v:np.where((t>.90)[:,None],hx(OR),np.where((np.abs(np.degrees(a_))>19)[:,None],hx(ON),hx('#8a2430'))),ang=(-25,25),off=.036,nc=4,seg=3,n='del',filas=12,r=.045)
pz_=lambda c:np.maximum(c['pL']*(c['pLw']>.3),c['pR']*(c['pRw']>.3))
def pn(Q,c): f=np.minimum(Z(.08)-Q[:,2],1.);[np.minimum.at(f,np.flatnonzero(c['p'+s+'w']>.3),((.66-c['p'+s])*.40)[c['p'+s+'w']>.3]) for s in 'LR'];return np.where(bw(c)>.3,-1,f)
PA=prenda('calzon',pn,lambda Q,c:.016+.016*suave((pz_(c)-.2)/.4),NE,suav=10,dec=.4,sub=0,forro='#14101c');[filo(PA,l,.012,OR,alto=.016,mat='metal',nom='bajoP') for l in PA.lz if PA.V[l][:,2].mean()<Z(-.05)]
[aro('b',t,.012,.011,c_,alto=.016,mat='metal') for t,c_ in((1.78,OR),)];[aro('p',t,.014,.012,OR,alto=.020,mat='metal') for t in(1.70,)]
# ---- garras de manos y pies
garras(HU2,.036);X['suela']=0;X['unas']=HU2
for s in 'LR':
    q=P[cuer][(wf[s][cuer]>.5)];xc=q[:,0].mean();z=q[:,2].min();an=bon('foot.'+s);sg=1 if s=='L' else -1;g_=Esc(.0060);g_.cap([an+[0,.0,.10],an+[0,.012,.03],[xc,an[1]+.012,z+.040]],[.044,.044,.040],RO,k=.03);g_.elip([xc,an[1]-.050,z+.042],[.050,.070,.036],RO,k=.03);UN=[]
    for dx,l_,r in((-.048,.105,.024),(0,.135,.026),(.048,.105,.024)): k0=np.array([xc+dx*.5,an[1]-.075,z+.040]);k1=np.array([xc+dx*1.15,an[1]-.060-l_*.55,z+.040]);k2=np.array([xc+dx*1.45,an[1]-.060-l_,z+.020]);g_.cap([k0,k1,k2],[r,r,r*.85],RO if dx else RC,k=.016);UN.append((*tubo([k2+[0,.012,.004],k2+[dx*.10,-.022,.010],k2+[dx*.18,-.052,-.018]],lambda t,qq:.0165*(1-t)**.75+.001,up=(0,0,1),m=8)[:2],HU2))
    g_.cap([[xc,an[1]+.030,z+.038],[xc,an[1]+.066,z+.030]],[.022,.016],RO,k=.02);UN.append((*tubo([[xc,an[1]+.066,z+.034],[xc,an[1]+.088,z+.028],[xc,an[1]+.104,z+.006]],lambda t,qq:.013*(1-t)+.001,up=(0,0,1),m=7)[:2],HU2));Vf,Tf=g_.malla(1300);wF=np.zeros((len(Vf),len(B)));e_=suave((Vf[:,2]-an[2]-.02)/.05);wF[:,B.index('foot.'+s)]=1-e_;wF[:,B.index('lowerleg01.'+s)]=e_;mete('pie'+s,Vf,Tf,ton(Vf),'piel',wF);fijo(UN,{'foot.'+s:1},'unas','plas');TAPA.append(('pie',s));Nf=norm_(Vf,Tf);escamas(Vf,Nf,wF,lambda v:((Nf[:,2]>.15)&(v[:,2]>z+.03)).astype(float),.022,ton,lambda v:np.tile([0,-1.,-.2],(len(v),1)),n=46,nom='escP',alza=.26)
# ---- cola gruesa con vientre claro y cresta, y alas plegadas
b=espalda(.02,0,-.02);pts=np.array([b,b+[0,.13,-.09],b+[.01,.28,-.19],b+[.05,.45,-.24],b+[.11,.62,-.20],b+[.16,.76,-.08]]);cadena('cola','pelvis',pts,r=.075,g=1.6,k=10,kf=.72,d=.9,c=2|64);LL=spl(pts,26);v,f,t,a_=tubo(LL,lambda t,q:.092*(1-t)**.62*(1-.12*np.cos(q))+.004,up=(0,0,1),m=14);cl=np.where((np.cos(a_)<-.45)[:,None],np.where((np.round(t*25)%2<1)[:,None],hx(CR),hx('#dca650')),ton(v));mete('cola',v,f,cl,'piel',None,wc=reparte('cola',v))
Tv=tri_(f);Nv=norm_(v,Tv);w0=np.zeros((len(v),len(B)));n_ob=len(OB);v2,T2,(N2,),=subdiv_(v,Tv,[Nv],1);tt2=np.zeros((len(v2),3));d_,ic=cKDTree(LL).query(v2);tn=np.gradient(LL,axis=0);upc=N2[:,2]>-.30
escamas(v2,N2,np.zeros((len(v2),len(B))),lambda q:(upc&(ic>0)&(ic<24)).astype(float),lambda q:.036*(1-ic/25*.55),ton,lambda q:tn[ic],n=330,nom='escK',alza=.28,s=5)
if len(OB)>n_ob: OB[-1]['w']=None;OB[-1]['wc']=reparte('cola',OB[-1]['V'])
pl=[placaC(LL[i]+[0,0,.088*(1-i/25)**.62],np.array([0,0,1.]),nor(tn[i]),.060*(1-i/25*.6),.026*(1-i/25*.4)) for i in range(2,25,2)]+[(np.array([LL[-1],LL[-1]+[.0,.04,.075],LL[-1]+[.05,.075,.02],LL[-1]+[.03,.10,.06],LL[-1]+[-.03,.06,.0]]),[(0,1,3),(0,3,2),(0,4,3),(0,2,4),(1,4,3),(1,0,4)],OR)];v,f,c=une(pl);mete('crestaC',v,f,c,'plas',None,wc=reparte('cola',v))
fijo([placaC(espalda(zz,0,.030),np.array([0,1.,.25]),np.array([0,.2,-1.]),.058,.030) for zz in(1.02,.86,.70,.54,.38,.22)],'spine02','crestaE','plas')
for s in(1,-1):
    b=espalda(.88,s*.055,.028);J_=[b,b+[s*.10,.085,.15],b+[s*.215,.120,.30],b+[s*.30,.140,.10],b+[s*.33,.130,-.13],b+[s*.24,.120,-.27],b+[s*.13,.095,-.22]];k=f'ala{s}';cadena(k,'spine01',[J_[0],J_[1],J_[2]],r=.03,g=.2,k=20,kf=.3,d=.84,c=0);pu=J_[2];dedos=[J_[3],J_[4],J_[5],J_[6]];Vw=[J_[0],J_[1],pu]+dedos;hs=[(dedos[i]+dedos[i+1])/2*.80+pu*.12+J_[1]*.08 for i in range(3)];Vw=np.array(Vw+hs+[J_[0]*.6+dedos[3]*.4]);Fw=[(1,2,3),(1,3,7),(1,7,4),(1,4,8),(1,8,5),(1,5,9),(1,9,6),(1,6,10),(1,10,0)];cw_=np.where(np.isin(np.arange(11),(3,4,5,6))[:,None],hx('#f0a03a'),hx('#a8302a'));mete('membrana',Vw,Fw,cw_,'tela',None,wc=reparte(k,Vw))
    v,f,c=une([(*tubo([J_[0],J_[1]],[lambda t,q:.026-.006*t][0],m=8)[:2],RO),(*tubo([J_[1],pu],lambda t,q:.022-.006*t,m=8)[:2],RO),(*elip(J_[1],.026,7,10),RO),(*tubo([pu,pu+[s*.012,-.01,.075]],lambda t,q:.015*(1-t)+.001,m=7)[:2],HU2)]+[(*tubo([pu if i<2 else J_[1]*.35+pu*.65,(pu+dd)/2+[s*.012,.012,0],dd],lambda t,q:.0115*(1-t*.8),up=(0,1,0),m=6)[:2],RD) for i,dd in enumerate(dedos)]);mete('huesosA',v,f,c,'piel',None,wc=reparte(k,v))
X['pinta_piel']=lambda Q,N,c:mix(ton(Q),hx(RN)[None],.35*(np.abs(Q[:,0])>9))
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,piel=RO,rubor=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'drako')
