# Melena para el juego: pocos mechones, gordos y limpios, y colas con huesos propios
PL=[];CA={}   # CA[nombre]=puntos de la cadena (espacio de cabeza)
CLARO=hx('#ffe9a0');GR=[]   # (inicio, fin, cadena) de cada mechon en vertices
def gordo(L,w,th,col=RUB,pt=None,g0=.55,g1=.9,n=12,ref=None,som=1.,punta=.8,pr=None):
    Lp=spl(L,n);cc=cen if ref is None else np.asarray(ref);t,u,v=marco(Lp,lambda q:q-cc);tt=np.linspace(0,1,n);pr=pr or (lambda t:(.55+.55*np.sin(PI_*np.clip(t*.95+.02,0,1))**.8));k=pr(tt)*(1-suave((tt-punta)/(1-punta))*.94);W_=w*k;T_=th*k
    S=np.array([(-1,0),(-.62,.72),(0,1.0),(.62,.72),(1,0),(.5,-.5),(-.5,-.5)]);m=len(S)
    Q=(Lp[:,None]+W_[:,None,None]*S[None,:,0,None]*v[:,None]+T_[:,None,None]*S[None,:,1,None]*u[:,None]).reshape(-1,3);f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]+[tuple(range(m))[::-1],tuple((n-1)*m+j for j in range(m))]
    TT=np.repeat(tt,m);J=np.tile(np.arange(m),n);c=np.tile(col,(len(Q),1));corte=TT+np.array([.02,.10,-.04,.06,.0,.05,-.03])[J]>(g0+g1)/2;punt=TT+np.array([.05,-.05,.06,0,0,0,0])[J]>.93
    c=mix(c,CLARO if col is RUB else mix(col[None],hx('#ffd0ea'),[.6])[0],.6*np.isin(J,[1])*(TT>.12))
    if pt is not None: c[corte]=pt;c[corte&(J==1)]=mix(np.asarray(pt)[None],hx('#ffd6ee'),[.5])[0]
    c=mix(c,c*np.array([.80,.62,.50]) if col is RUB else c*.74,som*(.80*np.isin(J,[4,5,6])+.40*np.isin(J,[3])));return Q,f,np.clip(c,0,1)
def pon(x,cad=None): PL.append(x);GR.append((cad,len(x[0])))
na,nu=40,12;A_=np.linspace(-180,180,na,endpoint=False);Vh=[]
for i in range(nu):
    k=i/(nu-1)
    for a in A_:
        lo=.80-.42*suave((abs(a)-34)/42)-.34*suave((abs(a)-80)/60);u=min(lo+(1-lo)*k,.9995);gr=.5+.5*np.cos(np.radians(a*8));Vh.append(sobre(a,u,.105+.026*gr*(1-k**4)+.03*np.sin(PI_*min(k*1.1,1)))+[0,0,.012*k])
Vh=np.array(Vh);fh=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nu-1) for j in range(na)];ph=np.radians(np.tile(A_,nu)*8);kk=np.repeat(np.linspace(0,1,nu),na)
ch=mix(np.tile(RUB,(len(Vh),1)),hx('#e0a040'),.8*suave((-np.cos(ph)-.55)/.4)*(kk<.8));ch=mix(ch,CLARO,.7*suave((np.cos(ph)-.4)/.5)*(np.abs(kk-.62)<.12));pon((Vh,fh,ch))
ray=6
def fle(a0,a1,u1,w,th,sal=.17,b=0):
    p=[sobre(ray*.5+(a0-ray)*.25,.995,.10),sobre(a0*.72+b*.3,.93,.16),sobre(a0,.80,.20),sobre((a0+a1)/2+b,(.80+u1)/2,sal+.05),sobre(a1,u1,sal)];pon(gordo(np.array(p),w,th,n=9,punta=.55))
for q in [(-12,-32,.55,.044,.018),(-34,-58,.40,.046,.019),(24,38,.56,.044,.018),(44,60,.40,.046,.019),(4,10,.665,.030,.013)]: fle(*q)
for s in(1,-1):
    for a,u1,w,col,pt,dx,dy in [(86,-.55,.034,RUB,PK,.016,-.014),(102,-.70,.034,PK,hx('#ff9ad2'),.036,.004)]:
        p=[sobre(s*a*.55,.965,.12),sobre(s*a*.92,.80,.20),sobre(s*a,.55,.19),sobre(s*a,.22,.19)];e=p[-1];p+=[e+np.array([s*dx,dy,-.10]),e+np.array([s*dx*.8,dy-.010,(u1-.22)*H*.75]),e+np.array([s*dx*1.7,dy-.004,(u1-.22)*H])];pon(gordo(np.array(p),w,.020,col=col,pt=pt,g0=.42,n=13),'m'+('L' if s>0 else 'R'))
    e=sobre(s*94,.30,.19);CA['m'+('L' if s>0 else 'R')]=np.array([e,e+[s*.010,-.006,-.085],e+[s*.022,-.008,-.170],e+[s*.034,-.008,-.270]])
for a in range(108,253,24):
    p=[sobre(a,.90,.15),sobre(a,.65,.18),sobre(a,.35,.17),sobre(a,.10,.13)+[0,0,-.03]];pon(gordo(np.array(p),.052,.024,n=7,punta=.6))
for s in(1,-1):
    b=np.array([s*.094,.046,.905*H]);pon((*elip(b+[s*.012,.004,.006],(.034,.034,.034),7,10),RUB2));no='c'+('L' if s>0 else 'R');e=np.array([s,1,1]);LL=.56
    CA[no]=np.array([b+e*[.045,.006,.035],b+e*[.128,.044,.0],b+e*[.150,.072,-.14],b+e*[.152,.084,-.28],b+e*[.156,.084,-.42],b+e*[.152,.076,-.58]])
    # tirabuzones gordos que se abrazan: volumen de verdad, puntas rosas que se abren
    ce=spl(np.vstack([[b],CA[no]]),60);tt=np.linspace(0,1,40)
    for i in range(9):
        nu_=i==8;ph0=i/8*2*PI_+(.3 if s>0 else -.3);lar=1.0 if nu_ else .84+.16*np.sin(i*2.4+1);tz=tt*lar;C0=np.stack([np.interp(tz,np.linspace(0,1,60),ce[:,k]) for k in range(3)],1)
        gi=ph0+s*tz*5.2;Ro=np.zeros(40) if nu_ else .012+.062*np.sin(PI_*np.clip(tz*.86+.10,0,1))**.85;Tg=np.gradient(C0,axis=0);Tg/=np.linalg.norm(Tg,axis=1,keepdims=True);X_=np.cross(Tg,[0,1.,0]);X_/=np.linalg.norm(X_,axis=1,keepdims=True);Y_=np.cross(Tg,X_)
        L_=C0+X_*(np.cos(gi)*Ro)[:,None]+Y_*(np.sin(gi)*Ro)[:,None]+e*np.array([1,0,0])*(np.clip((tt-.86)/.14,0,1)**2*.050*(1+.5*np.cos(ph0)))[:,None]+np.array([0,0,1.])*(np.clip((tt-.90)/.10,0,1)**2*.022)[:,None]
        m=12;R1_=(.030+.0125*np.sin(PI_*tt)**.8)*(1-suave((tt-.72)/.28)*.96)*(.55+.45*suave(tt/.12));an=np.linspace(0,2*PI_,m,endpoint=False);T_=np.gradient(L_,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);nA=L_-C0 if not nu_ else X_;nA=nA-(nA*T_).sum(1,keepdims=True)*T_;nA/=np.linalg.norm(nA,axis=1,keepdims=True)+1e-9;nB=np.cross(T_,nA)
        sr=1+.13*np.cos(an*3+.4);Q_=(L_[:,None]+R1_[:,None,None]*(np.cos(an)*sr)[None,:,None]*nA[:,None]*.92+R1_[:,None,None]*(np.sin(an)*sr)[None,:,None]*nB[:,None]*1.15).reshape(-1,3);f_=[(a*m+j_,a*m+(j_+1)%m,(a+1)*m+(j_+1)%m,(a+1)*m+j_) for a in range(39) for j_ in range(m)]+[tuple(range(m))[::-1],tuple(39*m+j_ for j_ in range(m))]
        TT=np.repeat(tt,m);AN=np.tile(an,40);rosa=i in(1,5);bs=PK if rosa else RUB;c=np.tile(bs,(len(Q_),1));lu=np.cos(AN);c=mix(c,CLARO if not rosa else hx('#ffb8de'),.75*suave((lu-.55)/.35)*(np.abs(np.sin(TT*9+i))>.25));c=mix(c,np.array(RUB2 if not rosa else hx('#d8408c')),.85*suave((-lu-.15)/.5));k_=suave((TT+.03*np.cos(AN*3)-.60-.05*np.sin(i*1.9))/.16);pt_=mix(np.tile(PK,(len(Q_),1)),hx('#ffb0dc'),.8*suave((lu-.5)/.35));pt_=mix(pt_,hx('#c8357e'),.8*suave((-lu-.15)/.5));c=mix(c,pt_,k_);pon((Q_,f_,np.clip(c,0,1)),no)
v,f,c=une(PL);mete('pelo',v+O,f,c,'pelo',hw(v));CAD_PELO=(GR,CA,O)
