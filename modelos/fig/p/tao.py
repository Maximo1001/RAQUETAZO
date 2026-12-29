cuerpo('tao',g='m',edad=.4,mus=.35,peso=.50,pier=.10,hom=.10,cint=-.15,H=.340,piel='#a8743e',piel2='#6e4622',baj=.090,mano=.8)
MA,M2,M3,M4,CR,C2,C3,AZ,A2,A3,OR,ON,O3,RO,R2,NE,BL,TU,VE='#a8743e','#6e4526','#d8a05c','#472a18','#f8ecca','#dcc490','#b8935c','#34368a','#1f2058','#6a6cc8','#f0b83a','#a8741c','#ffe69a','#cc3c30','#8a2420','#1e1626','#fffaf0','#46c8b8','#3e7a4a'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;X['sup']=lambda a,u,f=True:np.stack(np.broadcast_arrays(.38*np.sin(a),-.36*np.cos(a),u),-1);yn=bon('neck01')[1]
# ---- cabeza de buho esculpida: redonda, dos discos faciales hundidos y ceño en uve
e=Esc(.0060);e.elip(E3(0,.012,.150),E3(.142,.128,.128),MA,k=.03).elip(E3(0,.030,.070),E3(.110,.100,.080),MA,k=.05).elip(E3(0,-.070,.110),E3(.070,.050,.060),CR,k=.03)
for s in(1,-1): e.elip(E3(s*.066,-.090,.160),E3(.068,.036,.068),CR,k=.018);e.elip(E3(s*.064,-.128,.162),E3(.050,.026,.050),CR,k=.014).resta();e.cap([E3(s*.006,-.128,.186),E3(s*.050,-.122,.218),E3(s*.104,-.086,.252)],[.012*H_,.016*H_,.010*H_],M2,k=.014)
V,Tq=e.malla(4600);N=norm_(V,Tq);C=e.colores(V,.008);en_cabeza(V,Tq,C,'craneoB','pelo')
# discos de plumas radiales en tres coronas, con borde oscuro
P_=[];rg=np.random.default_rng(3)
for s in(1,-1):
    c=E3(s*.064,-.098,.160);Rd=alinea([0,0,1],nor([s*.42,-1,.02]))
    for r0_,l__,w_,n_f,h,cs in((.060,.034,.0125,26,-.004,(M4,M2)),(.042,.032,.0115,22,.004,(C2,CR)),(.028,.026,.0095,18,.009,(CR,'#fff8e4'))):
        for i in range(n_f):
            a=i/n_f*2*PI_+r0_*9;o=Rd@np.array([np.cos(a),np.sin(a),0]);
            P_.append(pluma1(c+o*r0_*H_+Rd[:,2]*h*H_,o+Rd[:,2]*-.18,Rd[:,2],l__*H_,w_*H_,cs[i%2],pt=[C3,M3,C2][int(h*500)%3] if i%3==0 else None,curva=.12,m=6,tp=.6))
v,f,c=cierra2(P_);cab([(v,f,c)],'discosF','pelo')
for s in(1,-1): ojo3(E3(s*.062,-.092,.162),.0470*H_,(s*.34,-1,-.01),'#ffd23a','#f59a14','#ffe88a',pup='#140d16',tam=.92,parp=M3,parp2=CR,ceja=-9,lad=s,sube=.26,baja=.66)
gestos(man=E3(0,-.050,.118),par=E3(0,-.092,.162))
pk=Esc(.0050);pk.cap([E3(0,-.112,.170),E3(0,-.146,.152),E3(0,-.160,.120),E3(0,-.150,.094)],[.013*H_,.0195*H_,.0135*H_,.0025*H_],OR,k=.012,n=12)
for s in(1,-1): pk.elip(E3(s*.012,-.150,.160),E3(.0045,.006,.0055),ON,k=.004).resta()
Vp,Tp=pk.malla(900);Cp=mix(pk.colores(Vp,.006),hx(NE)[None],.9*suave((.112*H_-Vp[:,2])/(.010*H_)));en_cabeza(Vp,Tp,Cp,'picoB_','brillo');v,f=tubo([E3(0,-.120,.112),E3(0,-.140,.106),E3(0,-.147,.094)],lambda t,q:.0125*H_*(1-t)+.002,m=8)[:2];en_cabeza(v,tri_(f),ON,'picoI','plas','man')
# penachos de las cejas, plumas de la coronilla y barba de sabio
for s in(1,-1):
    for j,(x,z,l__,w_,k_) in enumerate(((.046,.232,.150,.026,M2),(.066,.240,.175,.028,MA),(.088,.238,.135,.024,M4),(.030,.216,.085,.018,CR),(.074,.226,.105,.018,C2))): b=E3(s*x,-.098+.02*(j%2),z);d=nor([s*(.62+.10*j),-.10+.18*(j%3),.62-.10*(j%3)]);gordo([b-d*.012,b+d*l__*.35+[0,-.008,0],b+d*l__*.75+[0,.004,.004],b+d*l__+[0,.018,.018]],w_,.012,col=k_,pt=M4 if k_ in(M2,MA) else M3,n=11,g0=.62,g1=.80,punta=.10,ref=b-[0,-.1,.1])
escamas(V,N,hw(V),lambda q:((q[:,1]>-.050*H_)&(q[:,2]>.03*H_)).astype(float),lambda q:np.where(q[:,2]<.12*H_,.046,.040),lambda q:np.where((ruido3(q,20)>.22)[:,None],hx(M3),np.where((ruido3(q,24,4)>.18)[:,None],hx(M2),hx(MA))),lambda q:np.stack([q[:,0]*3,.8+0*q[:,0],-.35-2.2*np.clip(.18*H_-q[:,2],0,1)*4],1),n=330,nom='plumC',alza=.30,mat='pelo',forma=(.90,1.7));OB[-1]['V']=OB[-1]['V']+O
P_=[]
for f_,(y,z,n_f,l__,w_) in enumerate(((-.108,.082,7,.115,.022),(-.114,.092,6,.090,.020),(-.120,.102,5,.062,.017))):
    for i in range(n_f): x=(i-(n_f-1)/2)*.0185;P_.append(pluma1(E3(x,y+abs(x)*.35,z+abs(x)*.12),[x*7,-.34,-1],[0,-1,.2],l__*(1.12-abs(x)*7),w_*H_,[CR,BL,C2][(i+f_)%3],pt=[C2,C3,CR][(i+f_)%3],curva=.16,tp=.72))
v,f,c=cierra2(P_);cab([(v,f,c)],'barbaB','pelo')
# gafas de oro con cadena y birrete con borla
AC=[]
for s in(1,-1):
    dm=nor([s*.34,-1,-.01]);Rm=alinea([0,0,1],dm);c=E3(s*.063,-.094,.162)+dm*.0465*H_;AC+=[(*tubo([c+Rm@np.array([np.cos(q)*.0485*H_,np.sin(q)*.0485*H_,0]) for q in np.linspace(0,2*PI_,33)],.0050,up=dm,m=7,cap=False)[:2],OR),(*tubo(spl([E3(s*.110,-.122,.166),E3(s*.140,-.070,.170),E3(s*.146,.010,.160)],9),.0036,m=6)[:2],OR),(*tubo(spl([E3(s*.112,-.120,.156),E3(s*.142,-.110,.080),E3(s*.120,-.090,.000),E3(s*.060,-.120,-.050)],20),lambda t,q:.0028*(1+.5*np.sin(t*95)),m=5)[:2],OR)]
AC.append((*tubo([E3(-.018,-.146,.176),E3(0,-.150,.188),E3(.018,-.146,.176)],.0046,m=7)[:2],OR));cab(AC,'gafasB','metal')
hc=E3(-.004,.020,.268);Rh=giro(-7,-5);AC=[(*torno(hc,[(-.040*H_,.104*H_),(-.020*H_,.108*H_),(.012*H_,.100*H_),(.020*H_,.090*H_),(.021*H_,0)],28,Rh),AZ),(*torno(hc,[(-.036*H_,.1085*H_),(-.022*H_,.1105*H_)],28,Rh,cap=False),OR),(*caja(hc+Rh@np.array([0,0,.030*H_]),(.142*H_,.142*H_,.0075*H_),Rh@giro(0,0,38),.12),AZ),(*torno(hc+Rh@np.array([0,0,.038*H_]),[(0,.014),(.006,.012),(.008,0)],12,Rh),OR)];Rq=Rh@giro(0,0,38);es=[hc+Rq@np.array([x,y,.030*H_]) for x,y in((-.145*H_,-.145*H_),(.145*H_,-.145*H_),(.145*H_,.145*H_),(-.145*H_,.145*H_),(-.145*H_,-.145*H_))]
for i in range(4): AC.append((*tubo([es[i],es[i+1]],.0055,up=(0,0,1),m=6)[:2],OR))
cab(AC,'birrete','tela');b=hc+Rh@np.array([0,0,.042*H_]);q=max(es[:4],key=lambda x:x[0]-x[1]*.4);cab([(*tubo([b,(b+q)/2+[0,0,.008],q+[.004,-.004,.004]],.0038,m=6)[:2],RO)],'cordonB','tela');cadena('bor','head',np.array([q,q+[.010,-.010,-.045],q+[.012,-.012,-.120]])+O,r=.02,g=5,k=8,kf=.6,d=.88,c=1);q=q+[.004,-.004,.0];L=[(*tubo([q,q+[.008,-.006,-.050]],.0036,m=6)[:2],RO),(*elip(q+[.008,-.007,-.056],(.0125,.0125,.0105),8,12),OR)]+[(*tubo([q+[.008+np.cos(a)*.006,-.007+np.sin(a)*.006,-.060],q+[.008+np.cos(a)*.014,-.007+np.sin(a)*.014,-.090],q+[.008+np.cos(a)*.013,-.007+np.sin(a)*.013,-.126]],.0048,m=5)[:2],RO if i%2 else R2) for i,a in enumerate(np.arange(10)*PI_/5)];v,f,c=une(L);mete('borla',v+O,f,c,'tela',None,wc=reparte('bor',v+O))
# ---- tunica de archivero: camisa crema, toga añil con estrellas bordadas, mangas colgantes, estola con runas
CM=top(CR,z0=.10,manga=.3,cuello=-.030,off=.010,nom='camisaT',sub=0,dec=.5,arr=.5)
TG=top(AZ,z0=.0,manga=1.08,cuello=-.034,off=lambda Q,c:.022+.020*np.clip(bz(c)/1.1,0,1)*(bw(c)>.35),abre=lambda z:.040+.038*suave((z-.55)/.4),arr=1.1,dec=.45,sub=1,nom='toga',forro=A3,sim=dict(frames=14,sobra=.04,rig=12),frente_=(OR,.0062,.012,'metal'))
gr_=lambda t,u,v:np.where((t>.93)[:,None],hx(RO),np.where((t>.86)[:,None],hx(OR),np.where((t>.62+.10*np.abs(((u*4)%1)-.5)*2)[:,None],hx(A2),hx(AZ))))
mangaG(gr_,t0=.80,t1=1.60,r0=.066,r1=.078,cae=.30,forro=RO,canto=OR,n='mt')
for s in(1,-1):
    for z,x,r in((.72,.125,.018),(.45,.130,.013),(.20,.118,.016)): emblema(TG,z,s*x,estrella(r,.42),OR,nom='estrT',mat='metal',alza=.006)
for z,x,r in((.62,-.02,.050),(.36,.09,.022),(.80,.10,.018),(.30,-.10,.020)): emblema(TG,z,x,estrella(r,.42),OR if r<.04 else O3,atras=True,nom='estrT',mat='metal',alza=.006)
v_=[(np.cos(a)*.040-(.016 if 0 else 0),np.sin(a)*.040) for a in np.linspace(.6,2*PI_-.6,18)]+[(np.cos(a)*.032+.012,np.sin(a)*.032) for a in np.linspace(2*PI_-.75,.75,14)]
# estola larga cruzada por los hombros con tramos bordados: cae por delante de la falda
def est(t,a,v): c=np.tile(hx(RO),(len(v),1));m=(np.abs(((t*7)%1)-.5)>.36);c[m]=hx(OR);c[(np.abs(((t*7)%1)-.0)<.10)]=hx(CR);c[t>.93]=hx(OR);return c
for s in(1,-1):
    Ls=[[s*.040,yn+.082,Z(1.10)],[s*.098,yn+.030,Z(1.13)],[s*.104,yn-.040,Z(1.06)],frente(.80,s*.088,.046),frente(.55,s*.078,.048),frente(.30,s*.074,.052)];costura(TG,Ls,.0085,RO,alto=.030,alza=.008,nom='estola',n=34,pat=lambda t,a,v:np.where((np.abs(((v[:,2]/.085)%1)-.5)<.13)[:,None],hx(OR),np.where((np.abs(((v[:,2]/.085)%1)-.5)>.43)[:,None],hx(CR),hx(RO))))
    cinta(f'es{s}','spine05',[frente(.30,s*.074,.060),frente(.10,s*.080,.096),frente(-.12,s*.088,.125),frente(-.12,s*.094,.150)-[0,0,.17],frente(-.12,s*.100,.165)-[0,0,.32]],.032,lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((np.abs(((t*5)%1)-.5)<.13)[:,None],hx(OR),np.where((np.abs(((t*5)%1)-.5)>.42)[:,None],hx(CR),hx(RO)))),th=.16,seg=4,g=6,k=9,c=64,up=(0,-1,0),nn=22)
# gola de plumas de pecho y cola de buho
P_=[];cy=yn+.010
for f_,(r0_,z_,l__,w_,n_f,b_) in enumerate(((.138,1.000,.115,.026,23,-.85),(.120,1.060,.105,.025,21,-.50),(.100,1.110,.088,.022,19,-.15))):
    for i in range(n_f): a_=2*PI_*(i+.5*(f_%2))/n_f;o=np.array([np.sin(a_),-np.cos(a_)*.86,0]);b=np.array([o[0]*(r0_+.024*abs(o[0])),cy+o[1]*r0_*1.0,Z(z_)+.026*abs(o[0])-.018*np.cos(a_)]);p_,n_g,_=sobre_prenda(TG,b);b=np.asarray(p_)+nor(np.asarray(n_g))*(.010+.006*f_);P_.append(pluma1(b,o*1.0+[0,0,b_+.14+.14*np.sin(i*2.3)+.16*abs(o[0])],[o[0]*.5,o[1]*.5,1.],l__*(1+.12*np.sin(i*1.7)+.14*abs(o[0])),w_*1.12,[CR,C2,BL][(i+f_)%3],pt=[M3,C3,MA][(i*3+f_)%3],curva=.18,tp=.70))
v,f,c=cierra2(P_);fijo([(v,f,c)],'spine01','gola','pelo')
ft=lambda t,a,v:np.where((t>.92)[:,None],hx(RO),np.where((t>.865)[:,None],hx(OR),np.where((t>.60+.03*np.sin(np.degrees(a)/7))[:,None],hx(A2),hx(AZ))))
falda(.14,.80,.13,ft,ang=(20,340),off=.040,nc=12,seg=4,n='tun',filas=22,forro=A3,nt=28,tabla=.012,r=.045);falda(.14,.74,.07,lambda t,a,v:np.where((t>.93)[:,None],hx(OR),np.where((np.abs(t-.80)<.045)[:,None],hx(VE),hx(CR))),ang=(-24,24),off=.026,nc=4,seg=4,n='del',filas=18,forro=C2,r=.045)
rg=np.random.default_rng(8)
for i in range(13):
    ang=34+rg.uniform(0,292);z=Z(-.10)-rg.uniform(.02,.42);p,n=enfal('tun',ang,z,.007);x=nor(np.cross(n,[0,0,1]));y=np.cross(x,n);r=rg.uniform(.012,.024);Q=estrella(r,.42);V_=np.array([p+x*a_+y*b_ for a_,b_ in Q]+[p+n*.004]);F_=[(j,(j+1)%10,10) for j in range(10)];nn=normales(V_,F_);cosef('tun',[(V_,F_ if (nn[10]@n)>0 else [q[::-1] for q in F_],OR if i%3 else O3)],'estrF','metal')
P_=[pluma1(espalda(.02,x,.075)+[0,.02,-.02],[x*3.2,.62,-1],[0,1,.3],.36-1.1*abs(x),.044,MA if i%2 else M2,pt=M4 if i%2 else CR,curva=-.10,tp=.80,m=9) for i,x in enumerate((-.075,-.05,-.025,0,.025,.05,.075))];v,f,c=cierra2(P_);fijo([(v,f,c)],'spine05','colaB','pelo')
# ---- cinturon de cuero con libros colgados, tintero con pluma, llaves; pergamino gigante y rollos a la espalda
cinto(.17,'#6a3a24',off=.050,alto=.024,g=.0085,heb='placa',heb_col=OR,tach=O3)
def cuelga(k,b,l__,L,r=.03): cadena(k,'pelvis',np.array([b,b+[0,0,-l__*.45],b+[0,0,-l__]]),r=r,g=6,k=10,kf=.6,d=.86,c=64);v,f,c=une(L);mete('colgado',v,f,c,'plas',None,wc=reparte(k,v))
b=elipse(.15,.075)(1.22);cuelga('lib0',b,.22,[(*tubo([b+[0,y,.02],b+[.004,y,-.050]],.0048,m=6)[:2],'#6a3a24') for y in(-.022,.022)]+libro(b+[.012,0,-.135],giro(0,0,90),.058,.080,.026,RO,OR,cinta_=TU)+[(*caja(b+[.012,y,-.135],(.030,.0065,.084),None,.3),'#6a3a24') for y in(-.022,.022)][:0])
b=elipse(.15,.075)(1.62);cuelga('lib1',b,.17,[(*tubo([b+[0,y,.02],b+[.004,y,-.045]],.0044,m=6)[:2],'#6a3a24') for y in(-.016,.016)]+libro(b+[.012,0,-.105],giro(0,0,84),.044,.060,.019,VE,OR,cinta_=RO))
b=elipse(.15,.080)(-1.15);L=[(*tubo([b+[0,0,.02],b+[-.004,0,-.030]],.0040,m=6)[:2],'#6a3a24'),(*torno(b+[-.006,0,-.075],[(-.040,.0),(-.038,.032),(-.028,.038),(.004,.036),(.018,.022),(.028,.018),(.036,.023),(.042,.021),(.043,0)],18),NE),(*torno(b+[-.006,0,-.075],[(-.020,.0385),(-.008,.0385)],18,cap=False),OR),(*torno(b+[-.006,0,-.075],[(.030,.0225),(.038,.0240)],18,cap=False),OR)];L.append(pluma1(b+[-.006,-.004,-.040],[-.34,-.10,1.],[0,-1,.1],.200,.022,BL,pt=C2,curva=.10,tp=.75,m=9));cuelga('tin',b,.15,L)
b=elipse(.15,.076)(-.62);L=[(*tubo([b+[np.cos(q)*.026,-.004,-.036+np.sin(q)*.026] for q in np.linspace(0,2*PI_,19)],.0040,up=(0,1,0),m=6,cap=False)[:2],OR)]
for i,(a_,k_) in enumerate(((-.5,OR),(0,ON),(.45,'#c8cede'))): R=giro(0,np.degrees(a_));q=b+[0,-.008-.004*i,-.060];w=lambda x,z:q+R@np.array([x,0,z]);L+=[(*tubo([w(np.cos(t)*.011,-.008+np.sin(t)*.011) for t in np.linspace(0,2*PI_,13)],.0034,up=(0,1,0),m=5,cap=False)[:2],k_),(*tubo([w(0,-.018),w(0,-.078)],.0040,m=6)[:2],k_),(*caja(w(.009,-.068),(.009,.003,.0045),R,.2),k_),(*caja(w(.007,-.054),(.007,.003,.0035),R,.2),k_)]
cuelga('lla',b,.14,L,.012)
b=espalda(.60,0,.110);Rr=giro(0,62);d=Rr@np.array([0,0,1.]);L=[(*torno(b,[(-.245,.0),(-.243,.046),(.243,.046),(.245,0)],20,Rr),CR),(*tubo([b+Rr@np.array([.046*np.cos(t),.046*np.sin(t),0])+0*d for t in(0,.01)],.001,m=3)[:2],C2)]+[(*torno(b+d*x,[(-.018,.052),(-.010,.056),(.010,.056),(.018,.052)],20,Rr),k_) for x,k_ in((-.150,RO),(.150,RO),(0,'#6a3a24'))]+[(*torno(b+d*s*.262,[(-.020,.024),(-.014,.034),(.012,.034),(.024,.018),(.040,.026),(.052,.016),(.056,0)] if s>0 else [(-.056,0),(-.052,.016),(-.040,.026),(-.024,.018),(-.012,.034),(.014,.034),(.020,.024)],16,Rr),OR) for s in(1,-1)]
v,f=tubo([b+d*x+[0,.040,0]+Rr@np.array([0,.010,0]) for x in(-.24,.24)],.006,m=5)[:2];L.append((v,f,C2));fijo(L,{'spine01':.5,'spine02':.5},'pergamino','tela')
for i,(dx,k_,l__) in enumerate(((-.075,C2,.19),(-.030,CR,.23),(.020,C2,.17))): q=b+[dx,.030,.055+.01*i];Rs_=giro(-10,dx*160);fijo([(*torno(q,[(-.10,0),(-.098,.019),(l__-.10,.019),(l__-.099,.013),(l__-.106,0)],14,Rs_),k_),(*torno(q,[(.02,.0205),(.034,.0205)],14,Rs_,cap=False),[RO,VE,TU][i])],{'spine01':.5,'spine02':.5},'rollos','tela')
correa((TG,),[frente(1.02,.105,.06),frente(.75,.045,.06),frente(.45,-.050,.06),frente(.22,-.125,.06),espalda(.22,-.12,.06),espalda(.60,-.02,.06),espalda(1.02,.10,.06)],.0065,'#6a3a24',alto=.016,alza=.012,nom='correaP',n=56)
# ---- brazos y piernas emplumados, manos de garra, patas doradas
Vc,Tc,Nc,wc_=cuerpo_t(1);cc_=coord(Vc,wc_);azb=np.maximum(cc_['bLw'],cc_['bRw']);pzb=np.maximum(cc_['pLw'],cc_['pRw']);bt=np.where(cc_['bLw']>cc_['bRw'],cc_['bL'],cc_['bR']);pt_=np.where(cc_['pLw']>cc_['pRw'],cc_['pL'],cc_['pR']);dB=np.zeros_like(Vc)
for s in 'LR':
    for k in 'bp': r=rama(s,k);w_=(cc_[k+s+'w']>.4);dB[w_]=nor(r(2)-r(0))
dB[np.abs(dB).sum(1)<.1]=[0,0,-1.];escamas(Vc,Nc,wc_,lambda q:(((azb>.4)&(bt>1.1)&(bt<1.98))|((pzb>.5)&(pt_>.95)&(pt_<1.62))).astype(float),lambda q:.036,lambda q:np.where((ruido3(q,22)>.20)[:,None],hx(M3),np.where((ruido3(q,24,4)>.12)[:,None],hx(M2),hx(MA))),lambda q:dB,n=360,nom='plumBr',alza=.28,mat='pelo',forma=(.9,1.8))
piesA(OR,ON,NE,g=.0190,l=(.125,.150,.125,.075),tarso=1.55,anc=.034);X['unas']=NE;garras(NE,.020)
termina();caraw(sinojos=1,sinceja=1,sinboca=1,sinnariz=1,piel=MA,rubor=0)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'tao')
