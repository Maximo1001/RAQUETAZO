cuerpo('currito',g='m',mus=.55,peso=.18,pier=.50,hom=.15,cint=.55,H=.278,piel='#d69a6c',piel2='#9a6442',mano=.55)
cabeza(mand=1.04,menton=1.08,nariz=1.08,labio=.85,pomulo=.75)
PE,P2,P3,VE,V2,V3,OR,ON,O3,RO,R2,BL,B2,RS,S2,AM,A2,NE='#241a1e','#120c10','#4a3436','#1a7e5e','#0e5440','#34b088','#f2c040','#aa7a20','#ffe494','#dc2a3c','#981828','#fff9ee','#e0d6e0','#f4589c','#b82e6e','#ffd23a','#d89a1c','#1a1620'
yn=bon('neck01')[1]
# ---- pelo engominado con patillas y mechon, montera de astracan con rizos y machos, coleta con lazo
casco(lo=.82,lat=.46,nuca=.18,vol=.040,surcos=26,col=PE,peina=1.)
for s in(1,-1): gordo([sobre(s*80,.66,.05),sobre(s*80,.46,.055),sobre(s*77,.30,.055),sobre(s*73,.17,.035)],.032,.010,col=PE,pt=P2,n=8,punta=.30)
gordo([sobre(-4,.88,.06),sobre(-14,.80,.16),sobre(-26,.68,.19),sobre(-30,.57,.155),sobre(-22,.52,.17)],.030,.017,col=PE,pt=P3,n=11,punta=.15);gordo([sobre(2,.88,.06),sobre(16,.80,.13),sobre(34,.68,.13),sobre(52,.58,.10)],.030,.013,col=P2,pt=P3,n=9,punta=.25)
e=Esc(.0060);hc=np.array([0,.018,.93*HC]);e.elip(hc+[0,0,-.010],[.128,.138,.040],NE,k=.02).elip(hc+[0,.0,.022],[.098,.106,.030],NE,k=.03);
for s in(1,-1): e.elip(hc+[s*.128,-.004,.004],[.040,.046,.042],NE,k=.022)
V,T_=e.malla(3000);N_=norm_(V,T_);V=V+N_*(.0042*np.sin(V[:,:1]*330+2*np.sin(V[:,1:2]*150))*np.cos(V[:,1:2]*330+V[:,2:]*280));C=np.where(((np.sin(V[:,0]*330)*np.cos(V[:,1]*330+V[:,2]*280))>.25)[:,None],hx('#3a3040'),hx(NE));m=V[:,2]>hc[2]-.045;en_cabeza(V,T_,C,'montera','pelo')
cab([(*tubo([hc+[np.sin(a)*.131,-np.cos(a)*.141,-.030] for a in np.linspace(0,2*PI_,41)],.0062,up=(0,0,1),m=6,cap=False)[:2],'#0c0a10')]+[(*elip(hc+[s*.030,-.118,.020],(.012,.009,.012),7,10),RO if s>0 else OR) for s in(1,-1)],'monteraC','plas')
q=sobre(180,.34,.14);L=[(*elip(q,(.030,.024,.030),9,13),NE)]+[(*elip(q+[np.cos(a)*.026,.012,np.sin(a)*.026],(.0095,)*3,5,8),'#3a3040') for a in np.arange(8)*PI_/4]
for s in(1,-1): L+=[(*tubo(spl([q,q+[s*.036,.012,.020],q+[s*.050,.012,-.004],q],10),.0078,up=(0,1,0),m=6)[:2],NE),(*tubo([q,q+[s*.014,.014,-.05],q+[s*.022,.016,-.10]],lambda t,qq:.0085,up=(0,1,0),m=6)[:2],NE)]
cab(L,'castaneta','tela')
# ---- camisa con chorreras, corbatin, chaquetilla bordada en oro con alamares, faja
CM=top(BL,z0=.16,manga=1.94,cuello=-.034,off=.007,arr=.5,dec=.6,sub=0,nom='camisa',ribc=(BL,.0070,.013))
for s in(1,-1):
    for x_,w_ in((.018,.014),(.040,.012)): Q=spl([frente(z,s*x_,.014) for z in np.linspace(1.0,.36,9)],41);Q[:,1]-=.009*np.abs(np.sin(np.arange(41)*.9));Q[:,0]+=s*.007*np.sin(np.arange(41)*.9);fijo([(*tubo(Q,lambda t,q:np.sqrt(1/((np.cos(q)/w_)**2+(np.sin(q)/.0035)**2)),up=(1,0,0),m=8)[:2],BL)],'spine02','chorrera','tela')
chq=lambda Q,c:np.minimum(np.minimum(np.where(bw(c)>.35,c_manga(c,1.70),Q[:,2]-Z(.36)-.030*np.clip(1-np.abs(Q[:,0])/.14,0,1)*(Q[:,1]<cw0)+.02*(Q[:,1]>cw0)),c_cuello(Q,-.006)),c_abre(Q,c,lambda z:.056+.028*suave((z-.55)/.4)+.02*suave((.6-z)/.3)))
CH=prenda('chaquetilla',chq,lambda Q,c:.023+.004*(bw(c)>.5),VE,suav=12,dec=.42,sub=1,borde=.016,forro=R2,gl=.14,pliegues=arruga(.45),zonas=[(lambda Q,c:np.where(bw(c)>.5,np.where(np.abs(bz(c)-1.50)<.17,.02,-.02),-1),V2)]);[filo(CH,l_,.0105,OR,alto=.017,mat='metal',nom='ribCh',pat=lambda t,a,v:np.where((np.sin(t*2*PI_*46)>.1)[:,None],hx(OR),hx(O3))) for l_ in CH.lz]
for s in(1,-1):
    for z,x_,r_,v_ in((.86,.108,.023,1),(.74,.112,.020,-1),(.60,.110,.024,1),(.50,.128,.017,-1)): voluta(CH,z,s*x_,r_,s,v_,OR);
    for z,x_,r_,v_ in((.88,.060,.028,1),(.74,.068,.024,-1),(.60,.060,.026,1),(.50,.062,.017,-1)): voluta(CH,z,s*x_,r_,s,v_,OR,atras=True)
    for i,z in enumerate((.90,.78,.66,.54)): p,n_,_=sobre_prenda(CH,frente(z,s*np.interp(z,[.5,.9],[.080,.094]),.04));n_=nor(n_*[1,1,.2]);cose(CH,[(*elip(p+n_*.007,(.0105,.0075,.0105),7,10),O3)]+[(*tubo([p+n_*.008+[s*.004*k,0,-.006],p+n_*.013+[s*(.010*k),-.002,-.024],p+n_*.012+[s*(.013*k),-.002,-.042]],lambda t,q:.0042+.0026*t,m=5)[:2],OR) for k in(-1,0,1)],nom='alamar',mat='metal',ref=p)
costura(CH,[espalda(z,0,.03) for z in(1.0,.85,.7,.55,.42)],.0045,O3,alto=.009,mat='metal',nom='bordado')
for s,q_ in(('L',1),('R',-1)):
    a=bon('upperarm01.'+s);fn=rama(s,'b');d=nor(fn(.6)-fn(.1));R=giro(0,q_*36);L=[(*elip(a+[q_*.004,0,.030],(.086,.090,.056),9,20,R,0,.55),OR)];T8=lambda v:a+np.array([q_*.004,0,.030])+np.asarray(v,float)@R.T
    for rr,zz in((.060,.040),(.036,.050)): L.append((*tubo(T8([[np.cos(z)*rr,np.sin(z)*rr*1.05,zz] for z in np.linspace(0,2*PI_,27)]),.0050,up=R[:,2],m=6,cap=False)[:2],O3))
    L+=[(*elip(T8([np.cos(z)*.049,np.sin(z)*.051,.046]),(.0075,)*3,5,8),RO) for z in np.arange(8)*PI_/4+.2]+[(*elip(T8([0,0,.056]),(.015,.015,.010),7,11),RO)]
    for i in range(17): z=-1.75+3.5*i/16;o=T8([np.cos(z)*.086,np.sin(z)*.090,.004]);dn=nor(np.array([0,0,-1])+d*.8+R[:,0]*np.cos(z)*.35);L+=[(*elip(o,(.0088,)*3,6,8),O3),(*tubo([o,o+dn*.030,o+dn*.062],lambda t,q:.0062+.0034*t,m=6)[:2],OR if i%2 else O3)]
    fijo(L,{'upperarm01.'+s:.85,'spine01':.15},'hombreraT','metal')
    for i,t_ in enumerate((.62,.82)): 
        c=fn(t_);x=nor(np.cross(d,[0,1,0]));y=np.cross(d,x)
        for k_ in range(3): qv=-PI_/2+(k_-1)*1.0+(0 if s=='L' else 0);o=x*np.cos(qv)+y*np.sin(qv);sd=np.cross(d,o);fijo([(*tubo([c+o*.066+(sd*np.cos(z)+d*np.sin(z))*(.004+.014*z/7.5) for z in np.linspace(0,7.5,15)],.0034,m=5)[:2],OR)],{'upperarm01.'+s:1},'bordadoM','metal')
for t_,r_ in((1.34,.0062),(1.66,.0062)): aro('b',t_,.027,r_,OR,alto=.011,mat='metal')
for s in 'LR':
    fn=rama(s,'b');fijo([(*elip(fn(t_)+[(.030 if s=='L' else -.030)*0,.050,0],(.009,.007,.009),6,9),O3) for t_ in(1.42,1.50,1.58)],{'lowerarm01.'+s:1},'botonM','metal')
q=np.array([0,yn-.078,Z(1.08)]);fijo([(*elip(q,(.014,.010,.012),7,10),RO),(*placa(q+[0,-.006,-.075],[(-.010,.062),(.010,.062),(.016,-.055),(0,-.078),(-.016,-.055)],.005,giro(6)),RO),(*tubo([q+[0,-.010,-.02],q+[0,-.020,-.14]],.0022,m=4)[:2],R2)]+[(*tubo(spl([q,q+[s*.026,-.006,.016],q+[s*.040,-.004,.0],q+[s*.024,-.004,-.012],q],10),lambda t,qq:np.sqrt(1/((np.cos(qq)/.011)**2+(np.sin(qq)/.005)**2)),up=(0,1,0),m=8)[:2],RO) for s in(1,-1)],'spine01','corbatin','tela')
p,n_,_=sobre_prenda(CH,frente(.88,-.128,.04));fijo([x for x in flor(p+n_*.016,.020,RO,'#ff6a70',N=n_)]+[x for x in flor(p+n_*.024,.013,'#ff5a64',R2,N=n_)]+[hoja1(p+n_*.008,[s*.7,-.1,-.5],n_,.040,.011,'#3a9a4a',m=5) for s in(1,-1)],'spine02','clavel','tela')
[cinto(z_,RO if i%2==0 else R2,off=.024,alto=.0115,g=.007) for i,z_ in enumerate((.18,.235,.29))]
# ---- taleguilla ceñida con franja bordada y machos, medias rosas con costura, manoletinas
TG=pant(VE,z1=.22,t1=1.12,off=.007,sim=None,arr=.35,nom='taleguilla',dec=.42,sub=1,gl=.18,zonas=[(lambda Q,c:np.where(pz(c)>-.2,(np.abs(Q[:,0])-np.interp(Q[:,2],[rama('L','p')(1.0)[2],Z(.1)],[.205,.150])),-1)*.8,ON)])
for s,q_ in(('L',1),('R',-1)):
    r=rama(s,'p');tt=np.linspace(.02,1.05,9);x_=lambda t:np.interp(t,[0,1.05],[.110,.074])
    for sd in(-.030,.030): costura(TG,[r(t)+[q_*x_(t),sd,0] for t in tt],.0050,OR,alto=.009,mat='metal',nom='galon',n=22)
    for i,t in enumerate(np.linspace(.10,.98,8)): 
        c,n_,_=sobre_prenda(TG,r(t)+[q_*.12,0,0]);n_=np.array([q_,0,0.]);L=[(*elip(c+n_*.006,(.0065,.0105,.0105),6,9),O3)]+[(*tubo([c+n_*.006+[0,k*(.012+.010*np.sin(z*.45)*1.0)*np.cos(z*.5),.022*np.sin(z*.5)] for z in np.linspace(0,6,9)],.0028,m=4)[:2],OR) for k in(1,-1)];cose(TG,L,nom='bordadoT',mat='metal',ref=c)
    c=r(1.10);fijo([(*tubo([c+[q_*.062,-.014,.02],c+[q_*.072,-.018,-.02],c+[q_*.074,-.020,-.075]],lambda t,q:.0062+.0062*t,m=9)[:2],OR),(*elip(c+[q_*.066,-.015,.006],(.0125,.0125,.0125),7,10),RO),(*tubo([c+[q_*.062,.012,.02],c+[q_*.070,.016,-.02],c+[q_*.072,.018,-.060]],lambda t,q:.0056+.0056*t,m=9)[:2],O3),(*elip(c+[q_*.065,.013,.004],(.0105,)*3,6,9),RO)],{'lowerleg01.'+s:1},'machos','metal')
aro('p',1.12,.012,.0095,OR,alto=.017,mat='metal')
pant(RS,z1=.0,t1=2.06,off=.003,sim=None,arr=0,dec=.55,sub=0,nom='mediasR')
calza(NE,'#0c0a10',punta=NE,talon=NE,vira='#3a3444',cordon=None,cana=.0,alto=.014,ancho=.92,afila=.4,mat='brillo');[fijo([(*tubo(spl([(b_:=np.array([bon('foot.'+s)[0],P[cuer][(wf[s][cuer]>.5)][:,1].min()+.055,P[cuer][(wf[s][cuer]>.5)][:,2].min()+.054])),b_+[k*.018,-.002,.012],b_+[k*.026,0,-.002],b_],8),.0050,up=(0,0,1),m=6)[:2],NE) for k in(1,-1)],{'foot.'+s:1},'lazoZ','tela') for s in 'LR']
# ---- capote de paseo al hombro izquierdo: rosa por fuera, amarillo por dentro, esclavina bordada
sh=bon('upperarm01.L');an=[np.array(v,float) for v in((.050,yn-.070,Z(1.00)),(.110,yn-.058,Z(1.06)),(.165,yn-.030,Z(1.085)),(.190,yn+.020,Z(1.085)),(.160,yn+.075,Z(1.08)),(.090,yn+.105,Z(1.06)),(.010,yn+.112,Z(1.03)))];AR=spl(an,40)
def rc(a,t):
    i=(a/np.radians(100))*39;p=np.array([np.interp(i,np.arange(40),AR[:,k]) for k in range(3)]);u=i/39;o=nor(np.array([.55+.45*np.sin(u*PI_),-.85+1.75*u,0]));l=.60+.20*np.sin(u*PI_);fr=.016*np.sin(u*PI_*9)*t;return p+[0,0,.040*(1-t)**6]+o*(.050*suave(t*4)+.070*t+fr)+np.array([.030*suave(t*3),0,-l*t])
def cp(t,a,v): u=a/np.radians(100);b=(t>.93)|(u<.03)|(u>.97);c=np.where(b[:,None],hx(AM),hx(RS));return np.where(((t>.86)&(t<=.89))[:,None],hx(OR),c)
panel('capote','spine01',None,None,RS,(0,100),nc=8,seg=3,filas=24,nt=9,tabla=.004,rec=rc,pat=cp,c=2|4|32|64,g=5,k=9,kf=.45,r=.030,forro=AM,cierra=False);B0=[o for o in OB if o['n']=='capote'][0];Vc=B0['V'].reshape(24,-1,3);mc=Vc.shape[1];A_=[]
for j in range(2,mc-2,3):
    for f_ in(3,7): p=Vc[f_,j];q_=np.cross(Vc[f_,min(mc-1,j+1)]-Vc[f_,j-1],Vc[f_+1,j]-Vc[f_-1,j]);q_=nor(q_);q_=q_*np.sign(q_@(p-[.06,cw0,p[2]]));A_+=flor(p+q_*.008,.017 if f_==3 else .013,O3 if f_==3 else BL,RO,N=q_)
A_.append((*tubo(Vc[1]+[0,0,.004],.0085,up=(0,0,1),m=6)[:2],OR));cosef('capote',A_,'esclavina','metal')
fijo([(*elip(AR[2]+[0,-.030,-.01],(.014,.010,.014),7,10),OR)],'spine01','brocheCp','metal')
termina();caraw(**{**HOMBRE,**dict(ojo=('#3a1c0a','#7a4a20','#e0b070'),ceja='#17100f',cg=.027,ct=.095,cy=.515,eh=.070,R=.060,ab=.86,vello='#2a1a18',vu=.10,bs='torcida',lunar=(.13,.20),labio='#a85a4a',labio2='#c87a66',pest=.7)})

import sys;sys.path.insert(0,'/home/claude/mod');import puente;puente.suma(sys.modules['taller'],'currito')
