RO,R2,R3,R4,R5,CR,C2,C3,NE,N2,IV,I2,I3,OR,ON,LA,L2,L3,ME,MB='#b8283a','#841c34','#dc4a3c','#5a1228','#f47a4c','#ffbe66','#e8903c','#ffe0a0','#2a0e1c','#4a1a2e','#fff2d4','#dcc090','#a87c50','#f0b83a','#a8701c','#ff7a1e','#ffc23a','#fff0a0','#7a1a34','#a82c44'
rg=np.random.default_rng(4);PH=(0,-1,.10)
def carne(V,N,C,s=0,base=RO):
    C=C.copy();sel=np.abs(C-hx(base)).sum(1)<.10;q=ruido3(np.column_stack([np.abs(V[:,0]),V[:,1:]]),5,s);C[sel&(q>.26)]=hx(R3);C[sel&(q<-.30)]=hx(R2);C[sel&(N[:,1]<-.55)]=hx(R2);return C
cesc=lambda P_:np.where((ruido3(P_,6,3)>.22)[:,None],hx(R3),np.where((ruido3(P_,6,8)>.24)[:,None],hx(R2),hx(RO)))
# ---- tronco: caja toracica, pectorales, hombros y vientre en un solo volumen
e=Esc(.022);e.cap([[0,-.60,-.20],[0,-.1,-.22],[0,.35,-.12],[0,.8,-.02],[0,1.16,.02],[0,1.42,.02]],[.98,.94,.78,.62,.64,.44],RO,k=.1,n=22,plano=((0,0,1),.90))
for s in(1,-1):
    e.elip([s*.30,1.02,.44],[.37,.27,.24],RO,k=.07,R=giro(0,s*12,s*-8)).elip([s*.62,1.18,.00],[.36,.30,.33],RO,k=.10).elip([s*.50,.62,.16],[.24,.32,.30],RO,k=.10).elip([s*.58,.86,-.30],[.26,.34,.26],RO,k=.10)
    for i in range(3): e.cap([[s*.66,.74-i*.15,-.02],[s*.60,.68-i*.16,.30],[s*.40,.60-i*.16,.50]],[.05,.055,.03],RO,k=.05,n=8)
V,F_,C,N=sdf(e,5200,None,.03);C=carne(V,N,C,2);C[(np.abs(V[:,0])<.30-.16*(V[:,1]>.86))&(N[:,2]>.35)]=hx(C2);pon(COL,(V,F_,C),'brillo',.35,'tronco',rad=.3,ao='tronco')
pon(COL,esca(V,F_,N,lambda q:((np.abs(q[:,0])>.42)|(q[:,2]<.1))&(q[:,1]>-.62)&(q[:,1]<1.40),lambda q:.135-.02*np.clip(q[:,1],0,1.4),lambda P_:np.column_stack([P_[:,0]*.3,-np.ones(len(P_)),-.2*np.ones(len(P_))]),cesc,n=700,forma=(1.02,1.35),alza=.24),'brillo',.55,'escT',ao='tronco')
# placas del vientre: arcos solapados con labio y ranura
zv=lambda y:np.interp(y,[-.45,-.25,0,.25,.5,.75,.95,1.12,1.26],[.62,.66,.63,.58,.55,.62,.68,.60,.44]);wv=lambda y:np.interp(y,[-.45,0,.45,.70,.95,1.25],[.50,.47,.34,.38,.42,.22])
for i in range(13):
    y=-.44+i*.133;w_=wv(y);z_=zv(y)+.03;a=np.linspace(-1,1,17);V_=[]
    for t,dy,dz in((0,.10,-.07),(.35,.085,.0),(.75,-.020,.055),(1,-.062,.045),(1,-.066,-.02)): V_+=[[x*w_,y+dy-.030*x*x,z_+dz-.20*x*x-.06*x**4] for x in a]
    V_=np.array(V_);f=[(k*17+j,k*17+j+1,(k+1)*17+j+1,(k+1)*17+j) for k in range(4) for j in range(16)];n0=normales(V_,f);f=f if n0[:,2].mean()>0 else [q[::-1] for q in f];cc=np.repeat(np.array([hx(C2),hx(C2),hx(CR),hx(C3),hx(C2)]),17,0);cc=np.where((np.tile(np.abs(a),5)>.86)[:,None],hx(C2),cc);pon(COL,(V_,f,cc if i%2 else cc*np.array([.97,.93,.88])),'brillo',.5,'placaV',cerrado=False,ao='tronco')
# cresta dorsal doble de placas afiladas y puas de hombro
G=[]
for i in range(10):
    t=i/9;y=-.30+t*1.66;z=-.98+.10*i*(1-.02*i)+.02;h=.34-.12*abs(t-.45);
    for s,k in((0,1.),(1,.62),(-1,.62)): 
        b=np.array([s*.20,y-.02*abs(s),z+.05*abs(s)+(.02 if s else 0)]);c=b+np.array([s*.10,h*.55*k,-h*k]);G.append(pua(b-[0,-.0,-.06],c,.115*k,N2 if (i+abs(s))%2 else R4,(0,.03,-.05),k2=LA if s==0 else IV,flat=.42,n=10,m=8,up=(1,0,0)))
pon(COL,G,'plas',.5,'crestaD',ao='tronco');G=[]
for s in(1,-1):
    for i in range(5): a=.10+i*.34;b=np.array([s*(.56+.20*np.sin(a)),1.40-.17*(1-np.cos(a))*1.3,.18-.17*i]);c=b+np.array([s*(.12+.09*i),.32-.04*i,-.04-.05*i]);G.append(pua(b-[0,.05,0],c,.085-.006*i,IV,(s*.02,.05,0),k2='#ffffff',anill=4,n=12))
pon(COL,G,'plas',.6,'puasH',ao='tronco')
# ---- patas traseras plantadas
def pierna(s,q):
    e=Esc(.020);e.elip([s*.86,.02,.12],[.42,.56,.56],RO,k=.06,R=giro(12,0,s*-7)).elip([s*.95,.28,.40],[.20,.20,.22],RO,k=.10).cap([[s*.92,-.14,.16],[s*.97,-.38,.32],[s*.97,-.44,.60]],[.27,.20,.19],RO,k=.08).elip([s*.97,-.46,.74],[.29,.12,.30],RO,k=.07)
    for i in(-1,0,1): e.cap([[s*.97+i*.14,-.44,.84],[s*.97+i*.19,-.40,1.02],[s*.97+i*.20,-.47,1.16]],[.105,.095,.070],RO,k=.04,n=8)
    e.cap([[s*.97-s*.24,-.42,.62],[s*.97-s*.34,-.46,.72]],[.08,.06],RO,k=.05);V,F_,C,N=sdf(e,2000,None);C=carne(V,N,C,5+int(s));C[(V[:,1]<-.50)]=hx(C2);pon('e0',(V,F_,C),'brillo',.35,'pierna',ao='pier'+q,rad=.22);pon('e0',esca(V,F_,N,lambda q_:(q_[:,1]>-.40)&(q_[:,2]<.75),.115,lambda P_:np.tile([0,-1.,.25],(len(P_),1)),cesc,n=200,s=3),'brillo',.55,'escP',ao='pier'+q)
    G=[pua([s*.97+i*.20,-.44,1.12],[s*.97+i*.225,-.57,1.40],.072,IV,(0,.07,.02),k2='#ffffff',n=9) for i in(-1,0,1)]+[pua([s*.97-s*.33,-.45,.70],[s*.97-s*.42,-.55,.86],.05,IV,(0,.03,0))]+[pua([s*(1.0+.05*i),.36-.16*i,.46+.05*i],[s*(1.16+.06*i),.46-.18*i,.62+.05*i],.06,N2,k2=IV) for i in range(3)];pon('e0',G,'plas',.7,'unasP',ao='pier'+q)
    nud=[el([s*.97+i*.185,-.355,.98],[.065,.035,.09],R4,None,7,10) for i in(-1,0,1)];pon('e0',nud,'brillo',.5,'nudP',ao='pier'+q)
two(pierna)
# ---- cuello y cola
Lc=1.15;TC=tab([.42,.36,.315,.285,.270,.280]);cw=cuer_('c')
v,f,t,a=tubo([[0,y,0] for y in np.linspace(0,Lc,30)],lambda t,q:TC(t)*(1+.05*np.sin(q)*0),up=(0,0,1),m=24);n0=normales(v,f);C=np.tile(hx(RO),(len(v),1));C[n0[:,2]>.55]=hx(C2);pon(cw,(v,f,C),'brillo',.35,'cuello',L_=Lc,ao='cue',rad=.2)
pon(cw,esca(v,f,n0,lambda q:(q[:,2]<.62*TC(q[:,1]/Lc))&(q[:,1]>.02)&(q[:,1]<Lc-.02),.105,lambda P_:np.column_stack([0*P_[:,0],-np.ones(len(P_)),0*P_[:,0]]),cesc,n=270,s=6),'brillo',.55,'escC',L_=Lc,ao='cue')
for i in range(11):
    y=.03+i*.101;r=TC(y/Lc);aa=np.linspace(-1.,1.,13);V_=[]
    for dy,dr in((.075,-.02),(.05,.022),(-.018,.055),(-.050,.040),(-.052,-.01)): V_+=[[np.sin(x*.95)*(r+dr)*.98,y+dy-.02*x*x,np.cos(x*.95)*(r+dr)] for x in aa]
    V_=np.array(V_);ff=[(k*13+j,k*13+j+1,(k+1)*13+j+1,(k+1)*13+j) for k in range(4) for j in range(12)];nn=normales(V_,ff);ff=ff if nn[:,2].mean()>0 else [q[::-1] for q in ff];pon(cw,(V_,ff,np.repeat(np.array([hx(C2),hx(C2),hx(CR),hx(C3),hx(C2)]),13,0)),'brillo',.5,'placaC',L_=Lc,ao='cue',cerrado=False)
G=[]
for i in range(9): y=.04+i*.125;r=TC(y/Lc);G.append(pua([0,y,-r*.85],[0,y+.07,-r-.27+i*.010],.095,N2 if i%2 else R4,(0,.03,-.03),k2=LA,flat=.42,up=(1,0,0)));G+=[pua([s*r*.45,y+.05,-r*.80],[s*r*.70,y+.10,-r-.10],.050,R4,k2=IV,flat=.6) for s in(1,-1)]
pon(cw,G,'plas',.5,'crestaC',L_=Lc,ao='cue')
Lq=2.9;TQ=tab([.42,.36,.29,.225,.17,.125,.085]);qw=cuer_('q');v,f,t,a=tubo([[0,y,0] for y in np.linspace(0,Lq,44)],lambda t,q:TQ(t),up=(0,0,1),m=18);n0=normales(v,f);C=np.tile(hx(RO),(len(v),1));C[n0[:,2]>.5]=hx(CR);C[(n0[:,2]>.5)&(np.abs(((v[:,1]/.13)%1)-.5)<.15)]=hx(C2);pon(qw,(v,f,C),'brillo',.35,'colaD',L_=Lq,ao='cola',rad=.2)
pon(qw,esca(v,f,n0,lambda q:(q[:,2]<.45*TQ(q[:,1]/Lq))&(q[:,1]>.02),lambda q:.135-.075*q[:,1]/Lq,lambda P_:np.tile([0,1.,0],(len(P_),1)),cesc,n=330,s=9),'brillo',.55,'escQ',L_=Lq,ao='cola')
G=[pua([0,y,-TQ(y/Lq)*.85],[0,y+.10,-TQ(y/Lq)-.27+.055*y],.10-.018*y,N2 if i%2 else R4,(0,.03,-.03),k2=LA,flat=.42,up=(1,0,0)) for i,y in enumerate(np.arange(.10,2.75,.21))];pon(qw,G,'plas',.5,'crestaQ',L_=Lq,ao='cola')
# punta en llama-hacha
hp=[(0,-.05),(.16,.04),(.40,.02),(.28,.20),(.44,.42),(.20,.44),(.10,.60),(0,.98),(-.10,.60),(-.20,.44),(-.44,.42),(-.28,.20),(-.40,.02),(-.16,.04)];pon('q9',[(lambda v,f,c:(v+[0,.98,0],f,c))(*pl(np.array(hp)*[.62,1.],.09,N2)),(lambda v,f,c:(v+[0,1.02,0],f,c))(*pl(np.array(hp)*[.42,.72],.13,LA)),(lambda v,f,c:(v+[0,1.05,0],f,c))(*pl(np.array(hp)*[.20,.44],.16,L2))],'plas',.5,'puntaQ')
# ---- cabeza: craneo con crestas, morro con ollares, dientes, cuernos anillados, aletas de mejilla
e=Esc(.0095);e.elip([0,.07,.02],[.30,.27,.34],RO,k=.03).cap([[0,.06,.14],[0,.03,.44],[0,.01,.72],[0,.0,.88]],[.26,.21,.185,.135],RO,k=.06,n=12,plano=((0,1,0),.82)).cap([[0,.24,.14],[0,.19,.46],[0,.15,.80]],[.085,.060,.045],R2,k=.05)
for s in(1,-1):
    e.elip([s*.105,.095,.86],[.080,.070,.095],RO,k=.035);e.elip([s*.118,.115,.945],[.034,.028,.035],NE,k=.01).resta();e.cap([[s*.08,.24,.46],[s*.20,.265,.30],[s*.29,.23,.08]],[.045,.065,.050],R2,k=.035);e.elip([s*.24,-.01,.12],[.12,.13,.18],RO,k=.05);e.elip([s*.205,.145,.325],[.088,.082,.070],RO,k=.015).resta();e.cap([[s*.255,-.06,.14],[s*.215,-.09,.46],[s*.155,-.10,.80]],[.045,.048,.045],R3,k=.03)
e.cap([[0,-.13,.1],[0,-.14,.80]],[.19,.10],NE,k=.02,plano=((0,1,0),.42)).resta();V,F_,C,N=sdf(e,5600,None,.010);C=carne(V,N,C,11);C[(np.abs(((V[:,2]*1.0+.35*np.abs(V[:,0]))/.070)%1-.5)<.10)&(V[:,1]>.10)&(np.abs(V[:,0])<.12)&(V[:,2]>.36)]=hx(R2);pon('cab',(V,F_,C),'brillo',.45,'craneoD',ao='cabeza',rad=.12)
pon('cab',esca(V,F_,N,lambda q:((q[:,2]<.22)&(q[:,1]>-.12))|((np.abs(q[:,0])>.15)&(q[:,2]<.55)&(q[:,1]>-.05)&(q[:,1]<.08)),.075,lambda P_:np.column_stack([P_[:,0]*.4,-.2*np.ones(len(P_)),-np.ones(len(P_))]),cesc,n=300,s=12,alza=.26),'brillo',.55,'escH',ao='cabeza')
G=[];K_=[]
for s in(1,-1):
    G.append(tb([[s*.16,.24,-.02],[s*.30,.46,-.22],[s*.42,.62,-.54],[s*.41,.84,-.86],[s*.27,1.08,-.98]],lambda t,q:.118*(1-t)**.72*(1+.09*np.sin(t*75)*(t<.8))+.003,lambda t,a_,v:np.where((t>.78)[:,None],hx('#ffffff'),np.where((np.sin(t*75)<-.4)[:,None],hx(I3),np.where((t>.40)[:,None],hx(IV),hx(I2)))),40,14));G.append(tb([[s*.27,.06,-.10],[s*.50,.05,-.30],[s*.68,.15,-.52],[s*.74,.34,-.68]],lambda t,q:.085*(1-t)**.75*(1+.08*np.sin(t*50))+.003,lambda t,a_,v:np.where((np.sin(t*50)<-.4)[:,None],hx(I3),hx(IV)),24,11))
    G+=[pua([s*.27,-.06-i*.045,.05-i*.07],[s*(.50+i*.03),-.15-i*.10,-.16-i*.06],.062-.006*i,I2,(0,-.02,0),k2=IV,anill=3) for i in range(3)]+[pua([s*(.10+.07*i),.27-.02*i,.34-.13*i],[s*(.14+.11*i),.42-.01*i,.24-.16*i],.036+.004*i,N2,k2=IV) for i in range(3)]+[pua([0,.10,.92],[0,.26,.90],.045,IV,(0,0,.03),k2='#ffffff',anill=2)][:1 if s>0 else 0]
    for i in range(9): x=s*(.196-i*.0125);z=.26+i*.074;l_=.075+(.085 if i in(6,) else .03 if i%3==0 else 0);K_.append(pua([x,-.095,z],[x*.96,-.095-l_,z+.012],.026 if i!=6 else .036,'#fffaf0',(s*.008,0,0),k2='#ffffff',n=7,m=7))
    v_=[(0,.02),(.16,.10),(.36,.30),(.33,.10),(.50,.04),(.35,-.05),(.44,-.24),(.24,-.17),(.16,-.32),(0,-.16)];R=giro(0,s*38,0);P0_=np.array([s*.25,.0,-.12]);G2=[(lambda v,f,c:((v*[s,1,1])@R.T+P0_,f,c))(*pl(v_,.018,MB))]+[tb([P0_,P0_+R@np.array([s*x*.55,y*.5+.02,.02]),P0_+R@np.array([s*x,y,0])],lambda t,q:.024*(1.05-t),R3,8,7) for x,y in((.36,.30),(.50,.04),(.44,-.24),(.16,-.32))];pon('cab',G2,'brillo',.3,'aletaD',ao='aletaD'+str(s))
pon('cab',G,'plas',.6,'cuernosD',ao='cabeza',rad=.12);pon('cab',K_,'plas',.8,'dientesS',ao='dient',rad=.05);pon('cab',[pua([0,.30-i*.035,.12-i*.12],[0,.52-i*.045,-.06-i*.15],.075,N2 if i%2 else R4,(0,.02,-.02),k2=LA,flat=.42,up=(1,0,0)) for i in range(5)],'plas',.5,'crestaH',ao='cabeza')
ojosJ((.198,.148,.300),(.092,.092,.080),dict(blanco='#ffe98a',iris='#ff9a1c',iris2='#fff05a',pup='#1a0a12',raja=1,parp=R2,parp2=RO,tam=.80,ab=.40,gira=22,ceja=N2,cejap=[(1.75,1.20,-.45),(.75,1.35,.55),(-.5,.98,.98),(-1.45,.45,.92)],cejapuas=[(1.5,1.2,-.25),(.8,1.35,.45)]))
e=Esc(.0095);e.cap([[0,-.035,-.02],[0,-.075,.26],[0,-.085,.52],[0,-.055,.74]],[.215,.180,.150,.095],RO,k=.04,n=12,plano=((0,1,0),.62));e.elip([0,.03,.36],[.135,.050,.36],NE,k=.015).resta()
for s in(1,-1): e.cap([[s*.18,-.01,.08],[s*.15,-.01,.40],[s*.08,.01,.70]],[.035,.034,.03],R3,k=.03)
V,F_,C,N=sdf(e,2400,None,.010);C=carne(V,N,C,13);C[N[:,1]<-.35]=hx(C2);C[(N[:,1]<-.35)&(np.abs(((V[:,2])/.085)%1-.5)<.10)]=hx(CR);pon('man',(V,F_,C),'brillo',.45,'mandD',ao='mand',rad=.10)
pon('man',[tb([[0,-.03,.06],[0,.012,.30],[0,.030,.50],[0,.055,.64]],lambda t,q:(.095-.045*t)*np.sqrt(np.clip(1-np.clip((t-.86)/.15,0,1)**2,.02,1))*np.sqrt(1/((np.cos(q)/.40)**2+np.sin(q)**2)),lambda t,a_,v:np.where((np.abs(v[:,0])<.012)[:,None],hx('#c83a4a'),hx('#ff7a6a')),16,12,(0,1,0))],'brillo',.8,'lenguaD',ao='leng');G=[]
for s in(1,-1):
    for i in range(8): x=s*(.165-i*.0125);z=.22+i*.074;l_=.060+(.075 if i==6 else .018 if i%2 else 0);G.append(pua([x,.0,z],[x*.95,.0+l_,z+.006],.023 if i!=6 else .032,'#fffaf0',(s*.006,0,0),k2='#ffffff',n=7,m=7))
    G+=[pua([s*.12,-.13,.34-.14*i],[s*.15,-.29+.03*i,.26-.16*i],.045,I2,k2=IV) for i in range(3)]
G.append(pua([0,-.13,.62],[0,-.36,.60],.052,I2,(0,-.02,.05),k2=IV,anill=3));pon('man',G,'plas',.8,'dientesI',ao='mand',rad=.05)
# ---- brazos musculosos con escamas, brazalete, garras
def brazoD(s,q):
    La=1.62;TB=tab([.30,.335,.33,.27,.200,.215,.245,.215,.165,.150]);bw_=cuer_('b'+q);e=Esc(.018);e.cap([[0,y,0] for y in np.linspace(0,La,10)],[.30,.335,.32,.26,.20,.215,.24,.21,.165,.15],RO,k=.05,n=20);e.elip([0,.34,.15],[.17,.26,.18],RO,k=.08).elip([0,.42,-.17],[.16,.26,.16],RO,k=.08).elip([s*.08,1.10,.09],[.13,.24,.13],RO,k=.07).elip([0,.84,-.14],[.11,.12,.12],RO,k=.06)
    V,F_,C,N=sdf(e,3000,None);C=carne(V,N,C,20+int(s));pon(bw_,(V,F_,C),'brillo',.35,'brazoD',L_=La,ao='bra'+q,rad=.18);pon(bw_,esca(V,F_,N,lambda q_:((q_[:,2]<.06)|(np.abs(q_[:,0])>.17))&(q_[:,1]<1.26)&(q_[:,1]>.0),lambda q_:.115-.02*q_[:,1],lambda P_:np.tile([0,1.,0],(len(P_),1)),cesc,n=210,s=21+int(s)),'brillo',.55,'escB',L_=La,ao='bra'+q)
    G=[pua([0,.20+i*.20,-.24+.01*i],[s*.02,.12+i*.20,-.50+.035*i],.075-.006*i,N2 if i%2 else R4,(0,-.02,-.04),k2=LA,flat=.5,up=(1,0,0)) for i in range(6)];pon(bw_,G,'plas',.5,'puasB',L_=La,ao='bra'+q)
    v,f,c=to([0,1.36,0],[(-.10,.175),(-.095,.205),(-.06,.215),(.06,.205),(.095,.195),(.10,.165)],OR,(0,1,0),28);G=[(v,f,c)]+[tb([[np.cos(t)*.215,1.36+y,np.sin(t)*.215] for t in np.linspace(0,2*PI_,31)],.014,ON,31,7,(0,1,0),False) for y in(-.075,.075)]+[el([np.cos(t)*.215,1.36,np.sin(t)*.215],[.040,.040,.040],LA if i%2 else '#7ae0ff',None,7,10) for i,t in enumerate(np.arange(8)*PI_/4)];pon(bw_,G,'metal',None,'brazalD',L_=La,ao='bra'+q)
    r=1.18
    def palma(e,s_):
        e.elip([0,.01,.13*r],[.235*r,.115*r,.215*r],RO,k=.03).elip([0,-.06*r,.15*r],[.19*r,.070*r,.17*r],C2,k=.03).elip([0,.0,-.04],[.155,.130,.13],RO,k=.06)
        for i in(-1,0,1): e.elip([i*.115*r,.085*r,.13*r],[.052*r,.030*r,.085*r],R4,k=.02)
    def dedo(e,i,x,z,L,s_): e.cap([[x,0,z-.08*r],[x*1.06,.050*r,z+L*.22],[x*1.10,.032*r,z+L*.52],[x*1.12,-.005,z+L*.88]],[.074*r,.078*r,.064*r,.056*r],RO,k=.022,n=12);e.elip([x*1.09,.078*r,z+L*.30],[.045*r,.026*r,.06*r],R4,k=.014).elip([x*1.11,.058*r,z+L*.62],[.040*r,.022*r,.045*r],R4,k=.012).elip([x*1.12,-.045*r,z+L*.74],[.042*r,.030*r,.05*r],C2,k=.014)
    def pulg(e,a,b,s_): x=-s_;e.cap([[x*.13*r,-.01,.05*r],[x*.27*r,.01,.17*r],[x*.325*r,-.02,.34*r]],[.080*r,.076*r,.054*r],RO,k=.03,n=8)
    D_,_=manoJ('m',q,palma,dedo,pulg,2800,lambda V,N,C:carne(V,N,C,30+int(s)),res=.0125)
    for i,(x,z,L) in enumerate(D_): pon(f'm{q}{i}b',[pua([x*1.12,.010,z+L*.80],[x*1.15,-.075*r,z+L*1.52],.058*r,IV,(0,.060*r,.02),k2='#ffffff',n=12,m=10)],'plas',.85,'garraD',ao='gar')
    pon(f'm{q}pb',[pua([-s*.325*r,-.01,.31*r],[-s*.28*r,-.09*r,.53*r],.052*r,IV,(-s*.03,.03,0),k2='#ffffff',n=10,m=9)],'plas',.85,'garraD',ao='gar')
two(brazoD)
# ---- alas: tres huesos, membrana doble curvada con venas y borde roto, dedos, garra y bandas de luz
def alaD(s,q):
    W=[ix('a'+q+str(i)) for i in range(3)]
    def ww(V): u=np.abs(V[:,0]);a=u<1.02;return np.where(a,W[0],W[1]),np.where(a,W[1],W[2]),np.where(a,np.clip((u-.62)/.40,0,1)*.5,np.clip((u-1.02)/1.1,0,1))
    m=lambda p:np.array([s*p[0],p[1],p[2] if len(p)>2 else 0.]);co=(1.02,.82,.02);tp=[(2.95,.42),(2.62,-.48),(1.95,-.98),(1.18,-1.08),(.42,-.88)];ray=[]
    for i,(x,y) in enumerate(tp): ray.append(spl(np.array([m(co),m((.5*(co[0]+x)+(.14 if i<2 else .04),.5*(co[1]+y)+(.20 if i<2 else .06),.06)),m((x,y,.0))]),18))
    ray.append(spl(np.array([m(co),m((.55,.30,.0)),m((.06,-.20,-.02))]),18));nU=9;V_=[];C_=[]
    for i in range(len(ray)-1):
        for u in np.linspace(0,1,nU,endpoint=(i==len(ray)-2)):
            for j in range(18): t=j/17;p=ray[i][j]*(1-u)+ray[i+1][j]*u;p=p+(m(co)-p)*(.22*np.sin(PI_*u)*t**2.2+.035*np.sin(u*PI_*4)*t**6);p=p+np.array([0,0,-.11*np.sin(PI_*u)*np.sin(PI_*min(1,t*.95))]);V_.append(p);ve=abs(np.sin(u*PI_*3+t*2.5))<.12 and t>.2;C_.append(hx(LA) if t>.965 else hx(R2) if ve else mix(hx(MB)[None],hx(ME)[None],[min(1,t*1.1+.15*np.sin(PI_*u))])[0])
    V_=np.array(V_);C_=np.array(C_);nc=len(V_)//18;f=[(i*18+j,i*18+j+1,(i+1)*18+j+1,(i+1)*18+j) for i in range(nc-1) for j in range(17)];n0=normales(V_,f);f=f if n0[:,2].mean()>0 else [k[::-1] for k in f];M_=len(V_);pon(ww,(np.concatenate([V_,V_-[0,0,.016]]),f+[tuple(x+M_ for x in k[::-1]) for k in f],np.concatenate([C_,C_*.80])),'piel',.12,'membrana',ao='ala'+q,rad=.10,cerrado=False)
    G=[tb(r_,lambda t,k:(.062 if i<5 else .05)*(1.04-.80*t)*(1+.06*np.sin(t*40)),lambda t,k,v:np.where((np.sin(t*40)<-.5)[:,None],hx(R4),hx(R2)),22,9) for i,r_ in enumerate(ray[:-1])]+[tb([m((0,0,.02)),m((.40,.54,.05)),m(co)],lambda t,k:.16-.05*np.sin(PI_*t)*.8-.045*t,RO,20,14),el(m(co),[.135,.125,.12],R2)];pon(ww,G,'brillo',.4,'dedosAla',ao='ala'+q,rad=.10)
    v,f,c=tb([m((0,0,.02)),m((.40,.54,.05)),m(co)],.15,RO,20,14);nn=normales(v,saca(v,f));pon(ww,esca(np.asarray(v),saca(v,f),nn,lambda q_:q_[:,2]>-.02,.085,lambda P_:np.tile([s*.6,.6,0],(len(P_),1)),cesc,n=70,s=40),'brillo',.55,'escA',ao='ala'+q)
    G=[pua(m((co[0],co[1]+.06,.02)),m((co[0]+.12,co[1]+.46,.10)),.085,IV,m((.06,.02,.0)),k2='#ffffff',anill=4,n=14),pua(m((co[0]-.12,co[1]+.02,.02)),m((co[0]-.12,co[1]+.26,.08)),.05,IV,k2='#ffffff')]+[pua(ray[i][-1]-(ray[i][-1]-ray[i][-2])*.5,ray[i][-1]+nor(ray[i][-1]-ray[i][-2])*.17,.030,IV,k2='#ffffff') for i in range(5)];pon(ww,G,'plas',.7,'garraAla',ao='ala'+q)
two(alaD)
# ---- fases: brasas en hombros y cuernos, grietas de lava en el pecho, llamas en el lomo
def llamaJ(b,d,l_,w,L): 
    b,d=np.array(b,float),nor(np.array(d,float));x=nor(np.cross(d,[0,.1,1]))
    for sc_,k1,k2,o in((1.,LA,'#e0401c',0),(.68,L2,LA,.03),(.38,L3,L2,.055)): p=[b,b+d*l_*sc_*.35+x*w*.5,b+d*l_*sc_*.70-x*w*.5,b+d*l_*sc_+x*w*.2];v,f,c=tb(p,lambda t,q:w*sc_*np.sin(PI_*np.clip(t*.86+.12,0,1))**.8*(1.05-t)**.35*1.25+.001,lambda t,a_,v:np.where((t>.72)[:,None],hx(k2),hx(k1)),14,9);L.append((v+[0,0,o*np.sign(d[2]+1e-3)*0+o],f,c))
for j,x in enumerate(HJ['ex']):
    G=[];n=x['n'];o=h0(n);s=1 if o[0]>.01 else -1 if o[0]<-.01 else 0
    if x['par']=='e3': [llamaJ([s*(.48+i*.17),1.34-i*.06,-.05],[s*(.05+.10*i),1,-.15],.66-.07*i,.13,G) for i in range(3)]
    elif x['par']=='cab': [llamaJ([s*(.25+i*.055),.38+i*.13,-.14-i*.20],[s*.1,1,-.25],.52-.04*i,.10,G) for i in range(4)]
    elif x['par']=='e2':
        g=lambda L,r=.036:G.append(tb(L,lambda t,q:r*(1.1-t)*(1+.25*np.sin(t*30)),lambda t,a_,v:np.where((np.sin(a_*2)>.3)[:,None],hx(L3),hx(L2)),22,7));g([[0,1.20,.66],[.06,.98,.80],[-.06,.78,.80],[.05,.52,.74],[-.03,.30,.72]],.055);[(g([[s*.08,1.04,.76],[s*.26,1.00,.74],[s*.42,1.12,.66],[s*.58,1.04,.50]]),g([[s*.05,.74,.76],[s*.22,.62,.70],[s*.34,.42,.64],[s*.42,.40,.56]]),g([[s*.26,1.0,.74],[s*.34,.86,.70],[s*.30,.76,.68]],.026)) for s in(1,-1)]
    else: [llamaJ([0,.0+i*.27,-.88+i*.115],[0,1,-.55],.72-.03*i,.17,G) for i in range(6)]
    pon(n,G,'luz',0,'fase'+n,ao='fase')
