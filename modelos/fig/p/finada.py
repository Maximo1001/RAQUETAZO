cuerpo('finada',g='f',mus=.1,peso=.30,pier=-.20,hom=-.30,cint=-.15,H=.370,piel='#f8f2e8',piel2='#cbbdb4',mano=.35)
BL,B2,B3,VI,V2,V3,OR,O2,O3,RS,R2,R3,RO,TU,T2,NE,MR,M2,CR,VE,AM='#fbf4e8','#e0d2c4','#b0a096','#6a3078','#421c50','#9a62ac','#f4b83e','#b07a1e','#ffe49a','#f286ae','#c04c80','#ffc4d8','#d83c44','#48c4bc','#1f7c80','#21162a','#9a5a34','#643618','#f6e6cc','#4e9a4a','#ffd23c'
H_=HC/.30;E3=lambda *a:np.array(a,float)*H_;esfera_cab(.42);yn=bon('neck01')[1]
# ---- calavera rolliza esculpida: cuencas, pomulos, hueco de la nariz, dentadura y mandibula suelta
e=Esc(.0058);e.elip(E3(0,.014,.178),E3(.132,.126,.114),BL,k=.03).elip(E3(0,-.060,.108),E3(.078,.060,.050),BL,k=.035)
for s in(1,-1):
    e.elip(E3(s*.082,-.076,.122),E3(.036,.036,.026),BL,k=.020);e.cap([E3(s*.018,-.112,.212),E3(s*.054,-.108,.226),E3(s*.092,-.080,.214)],[.012*H_,.014*H_,.010*H_],BL,k=.012)
    e.elip(E3(s*.052,-.116,.174),E3(.040,.038,.041),NE,k=.010).resta();e.elip(E3(s*.0095,-.124,.128),E3(.0085,.016,.0145),NE,k=.004,R=giro(0,s*14)).resta();e.elip(E3(s*.096,-.030,.112),E3(.024,.026,.018),B2,k=.012).resta()
V,Tq=e.malla(5600);N=norm_(V,Tq);u=V/H_;C=np.tile(hx(BL),(len(V),1));q=ruido3(V,16,3);C[q>.30]=hx(B2);x=np.abs(u[:,0]);hu=(np.hypot(x-.052,u[:,2]-.174)<.0405)&(u[:,1]<-.05)&(np.hypot(np.hypot(x-.052,u[:,2]-.174)*1.,(u[:,1]+.116))<.0440);C[hu]=hx('#3a2348');C[(np.hypot((x-.0095)/.010,(u[:,2]-.128)/.016)<1)&(u[:,1]<-.095)]=hx('#3a2348')
# flores pintadas alrededor de las cuencas, en la frente y barbilla
ang=np.arctan2(u[:,2]-.174,x-.052);rr=np.hypot(x-.052,u[:,2]-.174);pe=.0455+.0075*np.abs(np.cos(ang*4));C[(rr<pe)&(rr>.0405)&(u[:,1]<-.03)]=hx(RS);
hz=np.hypot(u[:,0],(u[:,2]-.252));an2=np.arctan2(u[:,2]-.252,u[:,0]);C[(hz<.012+.012*np.abs(np.cos(an2*2.5)))&(u[:,1]<.0)]=hx(TU);C[(hz<.0085)&(u[:,1]<.0)]=hx(OR)
C[(np.abs(u[:,2]-.150+.006*np.sin(u[:,0]*150))<.0028)&(u[:,1]>-.01)]=hx(B3);en_cabeza(V,Tq,C,'calavera','piel');gestos(man=E3(0,.010,.110),par=E3(0,-.106,.174))
j=Esc(.0054);j.cap([E3(-.082,.0,.112),E3(-.072,-.050,.062),E3(-.036,-.100,.044),E3(0,-.112,.040),E3(.036,-.100,.044),E3(.072,-.050,.062),E3(.082,.0,.112)],[.013*H_,.017*H_,.020*H_,.022*H_,.020*H_,.017*H_,.013*H_],BL,k=.012,n=26);Vj,Tj=j.malla(1500);uj=Vj/H_;Cj=np.tile(hx(BL),(len(Vj),1));hj=np.hypot(uj[:,0],uj[:,2]-.036);Cj[(hj<.0095+.006*np.abs(np.cos(np.arctan2(uj[:,2]-.036,uj[:,0])*2)))&(uj[:,1]<-.10)]=hx(RS);en_cabeza(Vj,Tj,Cj,'mandibF','piel','man')
cab([(*elip(E3(0,-.060,.080),E3(.060,.050,.024),9,16),'#3a2348')],'fondoB','tela')
for i,t in enumerate(np.linspace(-.92,.92,8)): p=E3(np.sin(t)*.072,-.050-np.cos(t)*.066,0);R=giro(0,0,np.degrees(t));k=OR if i==5 else CR;cab([(*caja(p+[0,0,.0845*H_],np.array([.0083,.0070,.0120])*H_,R,.35),k)],'dientesF','brillo');v,f=caja(p*[.95,.97,1]+[0,0,.064*H_],np.array([.0080,.0066,.0100])*H_,R,.35);en_cabeza(v,tri_(f),CR,'dientesF2','brillo','man')
for s in(1,-1):
    c=E3(s*.052,-.110,.174);v,f,k=une([(*elip(c+E3(-s*.004,0,.002),E3(.0150,.0060,.0195),12,18),'#fff2d0'),(*elip(c+E3(s*.012,-.004,-.014),E3(.0060,.0040,.0070),8,11),'#ffd0e4')]);en_cabeza(v,tri_(f),k,'brasa','luz','par');cab([(*elip(E3(s*.090,-.104,.118),E3(.020,.010,.015),7,12,giro(0,0,s*24)),RS)],'colorF','plas')
    cab([(*tubo([E3(s*(.076+.007*i),-.112+.012*i,.202-.002*i),E3(s*(.090+.010*i),-.124+.014*i,.216),E3(s*(.098+.012*i),-.125+.016*i,.232)],lambda t,q:.0042*(1.03-t),m=5)[:2],NE) for i in range(4)],'pestF','pelo')
    cab([(*tubo([E3(s*.022,-.130,.226),E3(s*.054,-.128,.243),E3(s*.092,-.100,.236)],lambda t,q:.0058*np.sin(PI_*np.clip(t*.84+.08,0,1))**.7,up=(0,-1,0),m=6)[:2],V2)],'cejaF','pelo')
# ---- gafas de media luna con cadenita de perlas, sobre la punta de la nariz
AC=[]
for s in(1,-1):
    c=E3(s*.046,-.146,.142);A=np.linspace(PI_,2*PI_,15);ar=[c+E3(np.cos(a)*.036,.012*np.abs(np.cos(a))**2,np.sin(a)*.024) for a in A];AC+=[(*tubo(ar+[ar[0]],.0040*H_,up=(0,-1,0),m=7,cap=False)[:2],RO),(*tubo(spl([ar[-1 if s>0 else 0],E3(s*.108,-.094,.152),E3(s*.134,-.010,.160)],8),.0034*H_,m=6)[:2],RO)];V_=np.array([c+E3(np.cos(a)*.034,.011*np.abs(np.cos(a))**2,np.sin(a)*.022) for a in A]);F_=[tuple(range(15))];n0=normales(V_,F_);cab([(V_,F_ if n0[0,1]<0 else [F_[0][::-1]],'#d4f4ff')],'lenteF','brillo');Lk=spl([E3(s*.130,-.020,.158),E3(s*.146,-.060,.080),E3(s*.128,-.080,.0),E3(s*.080,-.110,-.050)],15);AC+=[(*elip(p,(.0050,)*3,5,8),[CR,OR][i%2]) for i,p in enumerate(Lk)]
AC.append((*tubo([E3(-.010,-.150,.140),E3(0,-.156,.147),E3(.010,-.150,.140)],.0038*H_,m=6)[:2],RO));cab(AC,'gafasF','brillo')
for s in(1,-1): p=E3(s*.128,.0,.118);cab([(*torno(p,[(-.004,.014),(.004,.015),(.009,.010),(.010,0)],14,giro(0,s*86)),OR),(*elip(p+[s*.006,0,-.030],(.012,.012,.014),8,12),VE),(*tubo([p+[s*.006,0,-.010],p+[s*.006,0,-.020]],.0025,m=4)[:2],OR)],'pendF','brillo')
# ---- pelo violeta a mechones con doce rulos rosas y horquillas, red de flores
v,f=elip(E3(0,.022,.186),E3(.142,.134,.120),18,44,giro(-24),0,.50);an=np.arctan2(v[:,0],-(v[:,1]-.02));cab([(v,f,np.where((np.sin(an*17+v[:,2]*30)>.35)[:,None],hx(VI),hx(V3)))],'cascoF','pelo')
def rulo(c,ax,l,r):
    R=alinea([0,0,1],nor(ax));L=[(*torno(c,[(-l,r*.55),(-l,r*.92),(-l*.92,r),(l*.92,r),(l,r*.92),(l,r*.55)],16,R),RS),(*torno(c,[(-l*.98,r*.52),(l*.98,r*.52)],12,R),R2)]
    for i in range(3):
        for q in range(8): a=q*PI_/4+i*.4;L.append((*elip(c+R@np.array([np.cos(a)*r,np.sin(a)*r,(i-1)*l*.58]),(r*.13,)*3,4,6),R3))
    Lh=[c+R@np.array([np.cos(a)*r*1.10,np.sin(a)*r*1.10,l*(-.72+1.44*k/27)]) for k,a in enumerate(np.linspace(0,2*PI_*2.6,28))];L.append((*tubo(Lh,lambda t,qq:np.sqrt(1/((np.cos(qq)/(r*.17))**2+(np.sin(qq)/(l*.21))**2)),up=lambda q:q-c-R[:,2]*((q-c)@R[:,2])[:,None],m=8)[:2],'#b478c8'));L.append((*tubo([c+R@np.array([r*1.24,0,-l*1.05]),c+R@np.array([r*1.30,0,0]),c+R@np.array([r*1.24,0,l*1.05])],r*.075,m=5)[:2],OR));return L
AC=[]
for a,u,l,r in((0,.90,.040,.027),(-40,.86,.038,.026),(40,.86,.038,.026),(-20,1.02,.038,.026),(20,1.02,.038,.026),(-84,.82,.036,.025),(84,.82,.036,.025),(130,.86,.038,.026),(180,.88,.040,.027),(230,.86,.038,.026),(158,.66,.036,.024),(202,.66,.036,.024),(110,.62,.034,.024),(250,.62,.034,.024)):
    ar=np.radians(a);z=.300*min(u,.985);rx=.140*np.sqrt(max(.03,1-((z-.178)/.128)**2)) if u<1 else .055;p=E3(np.sin(ar)*rx,.014-np.cos(ar)*rx*.95,z if u<1 else .305);AC+=rulo(p,[np.cos(ar),np.sin(ar),0],l*H_*1.10,r*H_*1.18)
cab(AC,'rulos','brillo')
for s in(1,-1):
    for j in range(3): p=E3(s*(.090-.012*j),-.094-.010*j,.240-.004*j);gordo([p+[0,0,.02],p+[s*.012,-.012,-.004],p+[s*.026,-.004,-.022],p+[s*.034,.010,-.012]],.022,.012,col=V3,pt=VI,n=8,punta=.15,ref=p+[0,.1,0])
for a in range(-150,180,60):
    if abs(a)<40: continue
    p=sobre(a*1.0,.42,.05);cab([(*elip(p,(.012,)*3,6,9),V3)],'nuca','pelo')
# ---- columna, costillar asomando, bata de cuadros guateada con solapas, botones y bolsillo con sellos
fijo([(*elip([0,yn+.004,Z(1.00)+.026*i],(.026-.001*i,.026,.0105),7,12),BL) for i in range(6)]+[(*caja([0,yn+.034,Z(1.00)+.026*i],(.006,.014,.006),None,.4),B2) for i in range(6)],{'neck01':.7,'spine01':.3},'vertebras','piel')
G_=[(*tubo([[0,yn-.075,Z(1.02)],[0,yn-.092,Z(.80)]],.0125,m=8)[:2],BL)]
for i in range(4): z=Z(1.0)-.034*i;w_=.070+.012*i;[G_.append((*tubo([[0,yn-.080-.004*i,z],[s*w_*.7,yn-.070-.004*i,z+.010],[s*w_*1.1,yn-.020,z+.022]],.0085,m=7)[:2],BL)) for s in(1,-1)]
fijo(G_,'spine01','costillas','piel')
ga=lambda Q,c,p=.066:(np.arctan2(Q[:,0],-(Q[:,1]-cw0))*.135)/p
q1=lambda Q,c:np.where((bw(c)>.35)&(bz(c)>.02),bz(c)*.27,Q[:,2]);q2=lambda Q,c:np.where((bw(c)>.35)&(bz(c)>.02),np.arctan2(Q[:,1]-cw0,Q[:,2]-Z(.95))*.07,np.arctan2(Q[:,0],-(Q[:,1]-cw0))*.135)
BT=top(VI,z0=-.02,manga=1.10,cuello=-.052,off=lambda Q,c:.026+.024*np.clip(bz(c)/1.1,0,1)*(bw(c)>.35),abre=lambda z:.006+.050*suave((z-.62)/.30),arr=1.1,dec=.30,sub=1,nom='bata',forro=RS,sim=dict(frames=14,sobra=.04,rig=12),zonas=[(lambda Q,c:.0120-np.abs((q1(Q,c)/.070)%1-.5)*.070,V3),(lambda Q,c:np.where(np.abs((q1(Q,c)/.070)%1-.5)*.070>.012,.0115-np.abs((q2(Q,c)/.070)%1-.5)*.070,-1),V3),(lambda Q,c:.0022-np.abs(((q1(Q,c)+.035)/.070)%1-.5)*.070,OR)])
for l_ in BT.lz:
    m_=BT.V[l_].mean(0);filo(BT,l_,.0155 if abs(m_[0])>.12 else .0100,RS,alto=.030 if abs(m_[0])>.12 else .018,nom='ribBa',m=8)
for z in(.56,.40,.24,.08): p,n1,_=sobre_prenda(BT,frente(z,.016,.05));n1=nor(n1);cose(BT,[(*torno(np.asarray(p)+n1*.004,[(-.003,.0145),(.004,.0155),(.007,.011),(.0065,0)],16,alinea([0,0,1],n1)),RS)],nom='botBa',mat='brillo')
for s in(1,-1): bolsillo(BT,s*.092,.04,.038,.042,RS,CR,solapa=None,nom='bolBa')
p=np.asarray(sobre_prenda(BT,frente(.10,.092,.05))[0]);fijo([(*torno(p+[-.012,-.016,.020],[(-.03,.012),(.020,.012),(.024,.007),(.040,.007),(.042,.013),(.056,.012),(.058,0)],14,giro(6,-8)),MR),(*torno(p+[-.012,-.016,.020],[(-.034,.013),(-.030,.013)],14,giro(6,-8)),RO),(*tubo([p+[.012,-.016,-.01],p+[.018,-.020,.062]],.0045,m=6)[:2],TU),(*tubo([p+[.024,-.014,-.01],p+[.032,-.016,.050]],.0042,m=6)[:2],OR)],'spine04','sellos','plas')
p=np.asarray(sobre_prenda(BT,frente(.74,-.108,.05))[0])+[0,-.012,0];Rc=giro(-6,6);fijo([(*caja(p,(.036,.004,.024),Rc,.2),BL),(*caja(p+[0,-.005,.014],(.036,.002,.0075),Rc,.2),TU)]+[(*caja(p+[.006,-.0055,-.002-.008*i],(.022-.004*i,.001,.0016),Rc),NE) for i in range(2)]+[(*elip(p+[-.022,-.0055,-.006],(.0075,.002,.0085),6,10),RS),(*caja(p+[0,-.003,.028],(.008,.005,.006),Rc,.3),OR)],'spine01','credencial','plas')
# cinturon de borlas, faldon de bata, enagua con puntilla
cu=lambda t,a,v:np.where((np.sin(t*2*PI_*36+a*2)>0)[:,None],hx(OR),hx(O2));cinto(.13,OR,off=.052,alto=.0110,g=.0110,mat='tela',pat=cu);q=elipse(.13,.066)(-.18);fijo([(*elip(q,(.018,.015,.018),8,11),O2)]+[(*tubo([q,q+[s*.028,-.012,.020],q+[s*.044,-.008,-.004],q+[s*.012,-.006,-.010]],.0080,m=7)[:2],OR) for s in(1,-1)],'spine04','lazoBa','tela')
for i,(dx,l_) in enumerate(((-.020,.26),(.022,.21))):
    Lb=[q,q+[dx*.7,-.026,-l_*.5],q+[dx,-.032,-l_]];cinta(f'cb{i}','pelvis',Lb,.0095,cu,th=1,seg=2,g=6,k=8,c=64,nn=21);e_=np.array(Lb[-1]);v,f,c=une([(*elip(e_-[0,0,.006],(.0145,.0145,.012),7,11),O2)]+[(*tubo([e_+[np.cos(a)*.006,np.sin(a)*.006,-.012],e_+[np.cos(a)*.015,np.sin(a)*.015,-.034],e_+[np.cos(a)*.014,np.sin(a)*.014,-.062]],.0046,m=5)[:2],[OR,O3][k%2]) for k,a in enumerate(np.arange(10)*PI_/5)]);mete('borlaBa',v,f,c,'pelo',None,wc=reparte(f'cb{i}',v))
def pb(t,a,v): d=np.degrees(a)%360;c=np.tile(hx(VI),(len(v),1));m1=np.abs((d/30)%1-.5)<.17;m2=np.abs((t*6)%1-.5)<.17;c[m1]=hx(V3);c[m2]=hx(V3);c[(np.abs((d/30)%1-.0)<.05)]=hx(OR);c[(np.abs((t*6)%1-.0)<.06)]=hx(OR);c[t>.90]=hx(RS);return c
falda(.06,.54,.075,pb,ang=(6,354),off=.046,nc=12,seg=3,n='fal',filas=26,forro=RS,r=.05,nt=30,tabla=.006);falda(.04,.57,.05,lambda t,a,v:np.where((t>.90)[:,None],hx(BL),hx(R3)),off=.022,nc=10,seg=3,n='ena',filas=16,r=.04,nt=26,tabla=.012,dient=.022)
# ---- brazos y piernas de hueso, manos de falanges, calcetines caidos y pantuflas de pompon; bolso y taza
huesoB('b',((.62,.985),(1.03,1.93)),.0155,BL,B3,par_=True);huesoB('p',((.40,.975),(1.04,1.88)),.0205,BL,B3,par_=True);dedosR(BL,B2,r=.0098,mat='piel',palma=BL,c3=CR);X['unas']=None
for s in 'LR': k=bon('lowerleg01.'+s)+[0,-.030,.010];fijo([(*elip(k,(.024,.016,.026),9,14),BL)],{'lowerleg01.'+s:.6,'upperleg01.'+s:.4},'rotula','piel');w=bon('wrist.'+s);fijo([(*tubo([w+[np.cos(a)*.026,np.sin(a)*.026,.004*np.sin(a*3)] for a in np.linspace(0,2*PI_,21)],.0055,up=(0,0,1),m=6,cap=False)[:2],TU if s=='L' else OR)],{'lowerarm01.'+s:1},'pulsF','brillo')
for s in 'LR':
    fn=rama(s,'p');G_=[]
    for i,t_ in enumerate((1.70,1.76,1.82,1.88)): G_.append((*tubo([fn(t_)+[np.sin(a)*(.042+.004*(i%2)),-np.cos(a)*(.044+.004*(i%2)),.006*np.sin(a*2+i)] for a in np.linspace(0,2*PI_,27)],.0165,up=(0,0,1),m=8,cap=False)[:2],[BL,TU,BL,TU][i]))
    fijo(G_,{'lowerleg01.'+s:1},'calcF','tela')
calza(RS,R2,punta=R3,talon=RS,vira=BL,cordon=None,cana=.018,alto=.028,ancho=1.30,mat='tela',dientes=0);rg=np.random.default_rng(3)
for s in 'LR':
    q=P[cuer][wf[s][cuer]>.5];xc=q[:,0].mean();y0_=q[:,1].min();zf=q[:,2].min();c=np.array([xc,y0_+.040,zf+.074]);L=[(*elip(c,.026,8,12),CR)]
    for i in range(54): z=1-2*(i+.5)/54;a=i*2.39996;s_=np.sqrt(1-z*z);d=np.array([s_*np.cos(a),s_*np.sin(a),z]);L.append((*tubo([c+d*.018,c+d*.040*rg.uniform(.9,1.1)],lambda t,qq:.0080*(1-.45*t),m=5)[:2],[BL,R3,BL][i%3]))
    fijo(L,{'foot.'+s:1},'pomponF','pelo')
b=elipse(.04,.085)(1.30);cadena('bol','pelvis',np.array([b,b+[.006,0,-.10],b+[.010,0,-.25]]),r=.05,g=7,k=9,kf=.6,d=.87,c=64);c=b+[.012,-.004,-.205];R=giro(0,0,72);w=lambda x,y,z:c+R@np.array([x,y,z]);L=[(*caja(w(0,0,0),(.074,.030,.054),R,.35),RO),(*caja(w(0,-.006,.034),(.076,.030,.022),R,.4),'#a02430'),(*tubo([w(-.066,0,.058),w(0,0,.064),w(.066,0,.058)],.0070,m=7)[:2],OR),(*elip(w(-.008,-.008,.074),(.0095,)*3,6,9),OR),(*elip(w(.008,.004,.074),(.0095,)*3,6,9),OR),(*elip(w(0,-.034,-.012),(.016,.005,.018),8,12),BL)]+[(*elip(w(s*.0055,-.039,-.010),(.0040,.002,.0045),5,7),NE) for s in(1,-1)]+[(*tubo(spl([w(-.050,0,.058),b+[0,-.012,-.06],b+[0,-.006,.0]],10),.0058,m=6)[:2],'#a02430'),(*tubo(spl([w(.050,0,.058),b+[0,.012,-.06],b+[0,.006,.0]],10),.0058,m=6)[:2],'#a02430')];v,f,k_=une(L);mete('bolso',v,f,k_,'brillo',None,wc=reparte('bol',v))
sincuerpo(False)
termina();caraw(sinojos=1,sinboca=1,sinnariz=1,sinceja=1,rubor=0,piel=BL)

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'finada')
