cuerpo('vespero',g='m',edad=.15,mus=.62,peso=.20,pier=.60,hom=.45,cint=.55,H=.282,piel='#ead6d0',baj=.066,mano=.5)
cabeza(mand=1.0,menton=1.16,moflete=.92,nariz=1.2,labio=.7,ceno=.6,pomulo=1.25)
NO,N2,RO,R2,OR,ON,BL,PE,P2,P3='#1b1a3a','#2c2a58','#8a1a36','#5a1026','#f0be3c','#b07a1e','#fbf7ff','#e8e3f2','#cfc6e2','#ffffff'
# ---- melena lisa y larga en capas, con mechones sobre los hombros
casco(lo=.83,lat=.52,nuca=.10,vol=.080,surcos=13,col=PE,ent=.035)
for a0,a1,u1,w in((-7,-22,.60,.018),(-14,-48,.50,.026),(-26,-66,.38,.028),(9,24,.60,.018),(18,52,.50,.026),(30,69,.38,.028)): gordo([sobre(a0*.4,.995,.09),sobre(a0,.92,.15),sobre((a0*2+a1)/3,.80,.185),sobre((a0+a1)/2,(.80+u1)/2,.19),sobre(a1,u1,.13)],w,.012,col=PE if abs(a0)>10 else P2,pt=P3,g0=.45,g1=.75,n=9,punta=.2)
rg=np.random.default_rng(3)
for i,(a,l,w,s_) in enumerate([(s*a,l,w,s) for s in(1,-1) for a,l,w in((80,.30,.020),(90,.38,.024),(103,.42,.028))]+[(a,.46+.04*((i*5)%3),.034,0) for i,a in enumerate((122,141,160,180,200,219,238))]):
    e=sobre(a,.32,.155);d=np.array([np.sin(np.radians(a)),-np.cos(np.radians(a)),0]);k=f'me{i}';L=np.array([e,e+d*.018+[0,0,-.12],e+d*.030+[s_*.004,0,-.25],e+d*.034+[s_*.006,-.004*abs(s_),-l]]);cadena(k,'head',L+O,r=.024,g=8,k=8,d=.9);gordo([sobre(a*.8 if abs(a)<110 else a,.96,.11),sobre(a,.68,.165)]+list(L),w,.015,col=PE if i%2 else P2,pt=P3 if i%3==0 else None,g0=.3,g1=.6,n=12,cad=k,punta=.55)
# ---- corona: aro labrado, puntas grandes y pequenas con gemas
nq=48;aa=np.linspace(-180,180,nq,endpoint=False);Q0=np.array([sobre(a,.825,.150) for a in aa]);Q1=np.array([sobre(a,.825,.165)+[0,0,.030] for a in aa]);ce=Q0.mean(0);AC=[]
v=np.concatenate([Q0,Q1,Q1-(Q1-ce)*[.07,.07,0],Q0-(Q0-ce)*[.07,.07,0]]);AC.append((v,[(i*nq+j,i*nq+(j+1)%nq,(i+1)*nq+(j+1)%nq,(i+1)*nq+j) for i in range(3) for j in range(nq)],OR))
for Q in(Q0,Q1): AC.append((*tubo(np.concatenate([Q,Q[:1]]),.0055,up=(0,0,1),m=6,cap=False)[:2],ON))
for i in range(12):
    p=sobre(i*30,.825,.166)+[0,0,.028];o=nor((p-ce)*[1,1,0]);h=(.115 if i==0 else .088) if i%2==0 else .046;b=np.array([-o[1],o[0],0]);w=.017 if i%2==0 else .010;q=[p-b*w,p+b*w,p+b*w*.45+[0,0,h*.42]+o*.004,p+[0,0,h]+o*.014,p-b*w*.45+[0,0,h*.42]+o*.004];AC.append((np.array([x+o*.005 for x in q]+[x-o*.005 for x in q]),[(0,1,2),(0,2,4),(4,2,3),(6,5,7),(7,5,9),(7,9,8)]+[(j,j+5,(j+1)%5+5,(j+1)%5) for j in range(5)],OR));AC.append((*elip(p+[0,0,h]+o*.014,.0062 if i%2 else .0085,6,9),OR))
    g_=p+o*.007+[0,0,-.013];AC.append((*elip(g_,(.0085,.0085,.011) if i%2==0 else (.0055,.0055,.0055),6,9),('#e02a48' if i%4==0 else '#8a5cff') if i%2==0 else '#fff4d0'))
cab(AC,'corona','metal')
# ---- camisa, chaleco de brocado y casaca con doble galon
cas_=lambda z:.062+.030*suave((z-.25)/.6)
JC=None;casC=lambda Q,c:np.minimum(np.minimum(np.minimum(c_bajo(Q,c,.06),c_manga(c,1.80)),c_cuello(Q,.0)),c_abre(Q,c,cas_))
broc=lambda Q,c:.0042-np.abs(np.abs(((Q[:,0]/.026)+(np.floor(Q[:,2]/.030)%2)*.5)%1-.5)*.026-.0+np.abs((Q[:,2]/.030)%1-.5)*.030-.0085)
CH=top(RO,z0=.08,manga=-.2,cuello=-.03,off=.014,oculta=[casC],nom='chaleco',arr=.4,dec=.7,pico=.10,pw_=.060,zonas=[(lambda Q,c:broc(Q,c)*(np.abs(Q[:,0])>.012)-(np.abs(Q[:,0])<=.012)*1.,'#b82a4a')],ribc=(OR,.004,.006,'metal'))
costura(CH,[frente(z,.0,.02) for z in(.95,.75,.5,.25,.10)],.0035,OR,alto=.005,mat='metal');botonera(CH,(.18,.30,.42,.54,.66,.78),(.0,),r=.0095,col=OR,alza=.006)
J=top(NO,z0=.06,manga=1.80,cuello=.0,off=.026,abre=cas_,vuelo=.008,sim=True,forro=R2,gl=.052,nom='casaca',frente_=(OR,.0070,.011,'metal'),infla=(1.45,.35,.006))
for s in(1,-1):
    costura(J,[frente(z,s*(cas_(z)+.020),.03) for z in(.98,.8,.6,.4,.2,.10)],.0045,OR,alto=.006,mat='metal',nom='galon2',n=22)
    for z in(.30,.44,.58,.72): x=s*(cas_(z)+.052);costura(J,[frente(z,x-s*.028,.03),frente(z+.02,x,.03),frente(z,x+s*.030,.03)],.0042,OR,alto=.0055,mat='metal',nom='alamar',n=9);botonera(J,(z,),(x+s*.034,),r=.0085,col=ON,alza=.005)
    solC=lambda Q,c,s=s:np.where((Q[:,1]<cw0)&(bw(c)<.4),np.minimum(np.minimum(Q[:,0]*s-cas_(c['z'])+.004,.118+.055*np.clip((c['z']-.62)/.25,0,1)-.075*np.clip((c['z']-.88)/.25,0,1)-Q[:,0]*s),Q[:,2]-Z(.60)-.35*(Q[:,0]*s-.08)),-1);parche(J,solC,.009,RO,canto=OR,nom=f'solapa{s}',rc=.004)
# punos vueltos carmesi con encaje, galones y botones
for l in J.tipo['puno']:
    filo(J,l,.017,RO,alto=.044,nom='vueltaP',m=8,sube=-.040,fuera=.006);filo(J,l,.0065,OR,alto=.0065,nom='galP',mat='metal',sube=-.086,fuera=.014);filo(J,l,.0065,OR,alto=.0065,nom='galP2',mat='metal',sube=.004,fuera=.018);filo(J,l,lambda t:.010+.007*abs(np.sin(t*PI_*10)),BL,alto=.020,nom='encaje',sube=.024,fuera=-.004,n=40)
guante(BL,1.80,off=.0045);fijo([(*torno((bon('finger4-1.L')*.55+bon('finger4-2.L')*.45),[(-.004,.0125),(.004,.0125)],10,alinea([0,0,1],bon('finger4-2.L')-bon('finger4-1.L'))),OR)],{'finger4-1.L':1},'anillo','metal')
# chorrera de encaje con rubi
G_=[]
for i in range(4):
    p=frente(1.06-.10*i,0,.026);w=.042-.004*i;xs=np.linspace(-1,1,13);A1=np.array([[x*w*.42,p[1],p[2]+.016] for x in xs]);A2=np.array([[x*w,p[1]-.012-.011*abs(np.sin(x*PI_*2.6)),p[2]-.020-.008*abs(x)] for x in xs]);v=np.concatenate([A1,A2,A2+[0,.006,-.004]]);G_.append((v,[(r_*13+j,r_*13+j+1,(r_+1)*13+j+1,(r_+1)*13+j) for r_ in(0,1) for j in range(12)],np.repeat(np.array([hx(BL),hx('#ffffff'),hx('#c4b8d8')]),13,0)))
fijo(G_,'spine01','chorrera','tela');p=frente(1.09,0,.040);fijo([(*torno(p,[(-.004,.021),(.004,.022),(.008,.016)],14,giro(90)),OR)]+[(*elip(p+[np.sin(a)*.021,0,np.cos(a)*.021],.0045,5,7),ON) for a in np.linspace(0,2*PI_,9)[:-1]],'spine01','broche','metal');fijo([(*elip(p+[0,-.008,0],(.012,.008,.015),7,11),'#e02a48')],'spine01','rubi','brillo')
# cuello alto de dos caras con ribete y puntas
cuelloV([(.100,.0),(.122,.055),(.172,.115),(.205,.150)],NO,RO,canto=OR,ab=2.15,ond=.060,rc=.0075)
# ---- hombreras de plumas negras con remate dorado
for s,q in(('L',1),('R',-1)):
    a0=bon('upperarm01.'+s);L=[]
    for j,(n_,l_,w_,dz) in enumerate(((9,.150,.026,-.004),(8,.115,.024,.018),(6,.080,.022,.036))):
        for i in range(n_): t=(i/(n_-1)-.5)*2.3;dd=nor([q*np.cos(t)*.9,np.sin(t),.10+.16*j]);b0=a0+[q*(-.012),0,.040+dz]+dd*.020;LL=spl([b0,b0+dd*l_*.5+[0,0,.026],b0+dd*l_+[0,0,-.018]],7);v,f,t_,_=tubo(LL,lambda t_,qq:(w_*np.sin(PI_*np.clip(t_*.80+.18,0,1))**.75+.001)*np.sqrt(1/((np.cos(qq)/.16)**2+np.sin(qq)**2)),up=(0,0,1),m=4);L.append((v,f,np.where((t_>.80)[:,None],hx(OR if j==0 and i%2==0 else '#5a56a0'),hx(N2 if (i+j)%2 else NO))))
    fijo(L,{'upperarm01.'+s:.75,'shoulder01.'+s:.25},'plumas','tela');c0=a0+[-q*.016,0,.070];R=giro(0,q*16,0);fijo([(*torno(c0,[(-.012,.050),(.0,.058),(.010,.048),(.020,.026),(.024,0)],18,R),OR),(*torno(c0,[(-.014,.058),(-.006,.063),(.002,.058)],18,R),ON),(*elip(c0+R@np.array([0,0,.026]),(.013,.013,.010),6,10),'#e02a48')],{'upperarm01.'+s:.75,'shoulder01.'+s:.25},'remate','metal')
fijo([(*tubo(spl([[-.165,bon('neck01')[1]-.055,Z(1.10)],frente(.92,-.09,.045),frente(.84,0,.050),frente(.92,.09,.045),[.165,bon('neck01')[1]-.055,Z(1.10)]],24),lambda t,q:.0052*(1+.5*np.sin(t*150)),m=6)[:2],OR)],'spine01','cadena','metal')
# ---- capa pesada y faldones con cenefa
def bor(t,a,v): d=np.degrees(a)%360;return np.where((t>.93)[:,None],hx(OR),np.where(((t>.84)&(t<.87))[:,None],hx(OR),np.where(((t>.84)&(np.sin(a*30)>.2))[:,None],hx(ON),hx(NO))))
falda(.10,.98,.16,bor,ang=(36,324),off=.040,nc=12,seg=5,n='cola',r=.03,filas=26,forro=RO)
capa(1.24,NO,nc=8,seg=5,vuelo=.20,ang=(108,252),filas=26,z1_=1.06,forro=R2,off=.050,dient=.05,pat=lambda t,a,v:np.where((t>.90+.03*np.sin(a*22))[:,None],hx(OR),np.where((t>.80+.04*np.sin(a*22+1))[:,None],hx(ON),np.where((t>.68)[:,None],hx(N2),hx(NO)))))
cinto(.10,'#3a1a20',off=.036,alto=.018,heb='redonda',heb_col=OR,tach=ON)
# ---- calzas, botas altas con vuelta y espuelas
pant('#2a2850',z1=.14,t1=1.35,off=.008,sim=None,dec=.3)
for M in funda2('p',.98,1.98,lambda Q,c:.013+.016*np.exp(-((pz(c)-1.02)/.12)**2),'#1c1a34',alto_=(OR,.008,.012,'metal'),nom='cana',arr=.7,sub=1,dec=.35,gl=.06): pass
for s in 'LR': funda2('p',1.02,1.20,.030,RO,lados=s,alto_=(OR,.006,.009,'metal'),bajo=(OR,.005,.007,'metal'),nom='vueltaB')
calza('#1c1a34','#0c0c18',punta='#2c2a58',vira=OR,cordon=None,cana=.030,alto=.030,ancho=1.0,puntera=.018,afila=.5,dientes=0,taco=.012)
for s in 'LR': an=bon('foot.'+s);fijo([(*tubo([an+[-.038,-.03,.0],an+[-.034,.03,.004],an+[0,.056,.006],an+[.034,.03,.004],an+[.038,-.03,0]],.0048,m=5)[:2],OR),(*tubo([an+[0,.056,.006],an+[0,.084,.010]],.0045,m=5)[:2],OR),(*placa(an+[0,.092,.010],estrella(.016,.45,6),.004,giro(0,0,90)),OR)],{'foot.'+s:1},'espuela','metal')
termina();caraw(**{**HOMBRE,**dict(ojo=('#7a0c20','#e8382c','#ffd86a'),ceja='#b8accc',cg=.018,cy=.518,ct=.075,ca=.026,eh=.064,inc=.046,R=.060,ab=.80,bs='torcida',boca1='#5a1a2a',lb=.55,labio='#a86a74',labio2='#c88a90',ojeras=1,arrugas=0,rubor=0,pest=.7,frunce=1,colm=1,parpado='#7a3a6a')})
