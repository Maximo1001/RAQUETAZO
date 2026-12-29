from kit import *
# Rana de ojos rojos, acrobata y mal perdedor. La bufanda es su propia lengua; el sombrero, una hoja de loto con su flor.
BASE=dict(g='m',mus=.50,peso=.22,pier=.30,hom=.18,cint=.25,H=.312,mano=.95,pie=.6,carisma={'cab':1.4,'baja':.03,'pecho':[1.10,1.10],'tripa':[1.12,1.12],'brazo':1.0,'mano':1.18,'pierna':1.0,'pie':1.12})
VE=pal('#0e4a3a','#1c8a4c','#4cc84e','#96ec5a','#e0ff9a');AZ=pal('#0c2a5a','#1c52a8','#2f8ce0','#6cc4ff','#d0f0ff');HO=pal('#0c4038','#1a7050','#36a064','#7cd07c','#c8f4a8');BA=pal('#5a3c18','#a87430','#dcac4c','#f4d684','#fff4c0')
AM,NA,RO,R1,LG,L1,OR='#ffe066','#ff8a2a','#e8343c','#8a1424','#ff6f8e','#c43a62','#f0b83c'
GESTOS=lambda:dict(man=E(0,-.02,.090),par=E(0,-.050,.222))
def piel(V,N,t=None):
    C=sombra(V,N,VE,16);v=np.clip(-N[:,1]*1.1-.15,0,1);m=ruido(V,26,4);C=mix(C,AZ[1],np.clip((m-.42)*7,0,1)*(N[:,1]>-.45)*.9);return C
def cabeza(col):
    cabk(1.36);v=Vol(E(-.21,-.21,-.03),E(.21,.17,.30),.0042);v.mas(v.ell(E(0,-.012,.128),(.158,.138,.080)));v.mas(v.ell(E(0,.030,.160),(.118,.110,.080)),.05);v.mas(v.tubo([E(0,.03,.10),E(0,.02,-.02)],[.080,.066]),.05)
    for s in(1,-1): v.mas(v.ell(E(s*.084,-.044,.205),(.066,.060,.060)),.035);v.mas(v.ell(E(s*.100,-.060,.110),(.060,.072,.046)),.04);v.menos(v.ell(E(s*.022,-.146,.168),(.0065,.010,.005)),.006)
    V,F=v.malla();N=nrm(V,F);C=piel(V,N);O=CFG['O'];z=V[:,2]-O[2];b=np.clip((.105+.10*np.abs(V[:,0])-z)/.02,0,1)*(V[:,1]<O[1]+.09);C=mix(C,mix(hx('#ffb63a'),hx(AM),np.clip(N[:,2]*.6+.75,0,1)),b)
    for s in(1,-1):   # antifaz azul hacia la sien
        q=np.abs(z-.165-.10*(V[:,1]-O[1]))-.016*np.clip((V[:,1]-O[1]+.08)/.06,0,1);C=mix(C,AZ[1],np.clip(-q*300,0,1)*(V[:,1]>O[1]-.05)*(V[:,0]*s>.08))
    pon('Cabeza',V,F,C,'coraza','head')
    # sonrisa de oreja a oreja, torcida
    for s,n in((1,'L'),(-1,'R')):
        k=.022 if s>0 else .004;P=spl([E(0,-.158,.098),E(s*.050,-.150,.092),E(s*.105,-.112,.094+k*.3),E(s*.146,-.046,.112+k)],22);pon('Boca.'+n,*tub(P,lambda t:.0052*(1-.35*t),7),'#5a1420','cuero','head',imp=1.6);pon('Hoyuelo.'+n,*tub(spl([P[-1]+[0,.002,-.014],P[-1]+[s*.006,.004,.002],P[-1]+[s*.002,.006,.016]],8),.0042,6),'#0e4a3a','cuero','head')
    # ojos rojos de pupila tumbada, medio cerrados: se sabe el mas rapido
    for s,n in((1,'L'),(-1,'R')):
        c=E(s*.088,-.060,.216);ojo(n,c,.054,(s*.30,-1,.04),('#ffe9b0','#ffb040'),('#ff5a2a','#c01828'),tam=(19,46),raja=-1);parpado(n,c,.054,.36 if s>0 else .22,10,s,VE[1:]+[VE[4]],1,borde=OR);parpado(n,c,.054,-.62,8,s,VE,0)
def sombrero(col):
    c=E(.018,.030,.292);R=rot(-9,13,0);n=96;V=[];K=[];pr=[(0,.034),(.05,.030),(.11,.018),(.18,.012),(.235,.022),(.262,.034),(.262,.028),(.235,.012),(.18,.0),(.11,.004),(0,.020)]
    for r,h in pr:
        for a in np.linspace(0,2*pi,n,endpoint=False):
            m=.0 if abs(((a-1.9+pi)%(2*pi))-pi)>.16 else 1;q=r*(1-.62*m*(r>.06)*(1-abs(((a-1.9+pi)%(2*pi))-pi)/.16));o=.014*sin(a*7)*(r/.26)**2;V.append(c+R@V3(sin(a)*q,-cos(a)*q,h+o));K.append((r,a))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)];V=np.array(V);F=F if (nrm(V,F)[n:2*n]@R[:,2]).mean()>0 else [q[::-1] for q in F];K=np.array(K);N=nrm(V,F);C=sombra(V,N,HO,10);C=mix(C,HO[2],np.clip(-N[:,2],0,1)*.7);ve=np.abs(np.sin(K[:,1]*8));C=mix(C,HO[4],np.clip((.16-ve)*9,0,1)*(K[:,0]>.03)*.9);C=mix(C,HO[4],(K[:,0]>.258)*.9);pon('HojaLoto',V,F,C,'cuerno','head',imp=1.3)
    p=c+R@V3(-.105,-.085,.030);G=[]
    for k,(m,L,w,al,cc) in enumerate(((8,.066,.021,.35,('#ff9ac8','#ffd8ec')),(6,.052,.018,.85,('#ff7ab8','#ffc0e0')),(4,.036,.014,1.6,('#ffb8dc','#fff0f8')))):
        for i in range(m): a=2*pi*i/m+k*.4;d=nor(R@V3(cos(a),sin(a),al));G.append(pluma(p,d,R[:,2],L,w,cc[0],cc[1],None,.012,8))
    G.append((*bola(p+R[:,2]*.016,.014,8,12),AM));pon('FlorLoto',*une(G),'cuerno','head');pon('Gotas',*une([(*bola(c+R@V3(x,y,.030),(r,r,r*.8),8,12),'#c8f6ff') for x,y,r in((.09,-.10,.016),(.13,-.05,.010),(.05,-.16,.012))]),'gema','head')
def lengua(col):
    # dos vueltas de lengua al cuello y un cabo que vuela por detras
    o=CFG['O'];G=[];y=o[1]+.018
    for k,(z,r) in enumerate(((-.018,.108),(-.052,.122))):
        P=[V3(sin(a)*r,y-cos(a)*r*.95,o[2]+z-.010*cos(a)*(1+k)+.006*sin(a*2)) for a in np.linspace(0,2*pi,49)];V,F=tub(P,.034,14,cap=False,forma=lambda q:(.70,.92));N=nrm(V,F);G.append((V,F,mix(mix(hx(L1),hx(LG),np.clip(N[:,2]*.7+.6,0,1)),hx('#ffc0d0'),np.clip(N[:,2]*1.5-.9,0,1))))
    pon('Lengua',*une(G),'coraza',{'spine01':.6,'neck01':.4});b=V3(.070,y+.095,o[2]-.040);P=spl([b,b+[.06,.09,-.02],b+[.12,.17,-.12],b+[.12,.22,-.26],b+[.17,.25,-.38]],26);W=cadena('leng','spine01',P[::5],r=.03,g=4,k=5,d=.92);V,F=tub(P,lambda t:.030+.016*t**3,14,up=(1,0,0),forma=lambda q:(1.1,.55));N=nrm(V,F);pon('CaboLengua',V,F,mix(hx(L1),hx(LG),np.clip(N[:,2]*.6+.65,0,1)),'coraza',W);pon('PuntaLengua',*bola(P[-1],(.054,.050,.050),12,18),LG,'coraza',W)
def cuerpo(col):
    y=hue('spine03',0)[1];zc=hue('upperleg01.L',0)[2];zh=hue('upperarm01.L',0)[2];L=zh-zc;v=Vol((-.27,y-.24,zc-.10),(.27,y+.20,zh+.12),.0052)
    for t,w,d in((.98,.150,.112),(.78,.166,.128),(.52,.140,.118),(.28,.132,.114),(.05,.150,.122)): v.mas(v.ell((0,y,zc+L*t),(w,d,.095)),.06)
    V,F=v.malla();N=nrm(V,F);C=piel(V,N);C=mix(C,mix(hx('#ffb63a'),hx(AM),np.clip(N[:,2]*.5+.7,0,1)),np.clip((.105-np.abs(V[:,0]))*40,0,1)*(N[:,1]<-.2));pon('Cuerpo',V,F,C,'coraza',cerca(TR,.06))
    # peto de cana de bambu atado con cuerda roja
    G=[]
    for i in range(9):
        x=(i-4)*.034;dz=.010*abs(i-4);y0=y-sqrt1(x/.20)*.142;top=zc+L*.86-dz;bot=zc+L*.36+dz*.9;P=[V3(x,y0-.012,bot+(top-bot)*t) for t in np.linspace(0,1,15)];V,F=tub(P,lambda t:.0185*(1+.10*(abs((t*3)%1-.0)<.08)),10);t=np.repeat(np.linspace(0,1,15),10);N=nrm(V,F);C=sombra(V,N,BA,20,i);C=mix(C,BA[0],(np.abs((t*3+.5)%1-.5)<.05)*.8);G.append((V,F,C))
    pon('PetoBambu',*une(G),'cuerno',cerca(TR,.06));G=[]
    for zz in(.72,.50): G.append((*tub([V3(sin(a)*.186,y-cos(a)*.170,zc+L*zz+.006*sin(a*9)) for a in np.linspace(0,2*pi,61)],.0085,8,cap=False),RO))
    for s in(1,-1): G.append((*tub(spl([(s*.118,y-.128,zc+L*.84),(s*.128,y-.075,zc+L*1.12),(s*.120,y+.06,zc+L*1.10),(s*.12,y+.14,zc+L*.74)],20),.0125,8,forma=lambda q:(.6,1.2)),RO))
    c=V3(0,y-.176,zc+L*.61);G+= [(*bola(c,(.016,.012,.016),8,12),R1)]+[(*aro(c+V3(s*.030,0,.006),rot(90,0,0),.020,.0065,18,7,ab=(1.2,.7)),RO) for s in(1,-1)];pon('CuerdaRoja',*une(G),'tela',cerca(TR,.06))
    # faldar de hojas largas
    G=[]
    for k,(m,Lh,w,r) in enumerate(((13,.235,.040,.142),(11,.180,.036,.150))):
        for i in range(m): a=2*pi*(i+.5*k)/m;d=nor(V3(sin(a)*.42,-cos(a)*.42,-1));p=V3(sin(a)*r*1.06,y-cos(a)*r*.90,zc+.052+.014*k);G.append(pluma(p,d,V3(sin(a),-cos(a),.25),Lh,w,['#1a7050','#36a064','#2a8a5a'][i%3],['#7cd07c','#a8e08c'][i%2],None,.03,9))
    pon('FaldarHojas',*une(G),'cuerno',cerca(['root','upperleg01.L','upperleg01.R'],.10));cinto(zc+.060,.158,.138,y,.022,pal('#5a0c1c','#8a1424','#c8283a','#f0b83c'),None,'Obi','tela',fl=.45)
    # farolillo de luciernagas
    p=V3(-.205,y-.060,zc-.030);W=cadena('farol','pelvis',[p+[.02,0,.09],p+[0,0,.045],p+[0,0,-.055]],r=.04,g=7,k=8,kf=.4,d=.9,c=64);pon('Farol',*une([(*torno(p,[(.018,.050),(.032,.046),(.036,.040),(.024,.038)],m=16,col='#5a3c18')[:2],'#8a5a28'),torno(p,[(.024,-.040),(.036,-.042),(.032,-.050),(.012,-.054)],m=16,col='#8a5a28')]+[(*tub([p+V3(cos(a)*.034,sin(a)*.034,z) for z in(-.042,0,.042)],.0036,6),'#a87430') for a in np.linspace(0,2*pi,7)[:-1]]+[(*tub([p+[0,0,.048],p+[.02,0,.09]],.0045,6),RO)]),'cuerno',W);pon('Luciernagas',*une([(*bola(p,(.026,.026,.036),10,14),'#f4ff8a')]),'luz',W)
def sqrt1(t): return np.sqrt(max(0,1-t*t))
def miembros(col):
    for s,n in((1,'L'),(-1,'R')):
        a,b,w,U=ejes(n);fc=lambda V,N,t:mix(piel(V,N),sombra(V,N,AZ,18),np.clip((t-.42)*5,0,1));miembro('Brazo.'+n,[a-nor(b-a)*.02,(a+b)/2,b,(b+w)/2,w],[.052,.046,.040,.044,.030],fc,'coraza',U)
        DE=mano(n,.0165,lambda V,N:sombra(V,N,AZ,18),'coraza',(.030,.024));pon('Ventosas.'+n,*une([(*bola(D[3],(.026,.026,.024),9,14),NA) for D in DE]),'coraza','wrist.'+n) if 0 else [pon(f'Ventosa{k}.{n}',*bola(D[3]+nor(D[3]-D[2])*.006,(.0265,.0265,.024),9,14),NA,'coraza',f'finger{k+1}-3.{n}') for k,D in enumerate(DE)]
        d=nor(w-b);G=[]   # brazal de bambu
        for j in range(10): q=2*pi*j/10;R=base(d);o=R[:,0]*cos(q)+R[:,1]*sin(q);G.append((*tub([b+(w-b)*.34+o*.049,b+(w-b)*.86+o*.040],.0130,8),['#dcac4c','#f4d684','#c08c38'][j%3]))
        pon('BrazalBambu.'+n,*une(G),'cuerno',U[2:] and cerca(U[2:],.03));pon('AtaBrazal.'+n,*une([(*aro(b+(w-b)*t,base(d),r,.0068,26,7),RO) for t,r in((.46,.061),(.74,.055))]),'tela',cerca(U[2:],.03))
        h,k,t,L=ejesp(n);fp=lambda V,N,t_:mix(piel(V,N),sombra(V,N,AZ,18),np.clip((t_-.52)*4,0,1));miembro('Pierna.'+n,[h+[0,0,-.02],h+(k-h)*.5+[s*.008,0,0],k+[0,-.006,0],k+(t-k)*.35+[0,.016,0],t+[0,.004,.03]],[.088,.080,.056,.056,.034],fp,'coraza',L)
        pata(n,s,AZ,((-.066,-.150,.018),(-.024,-.190,.018),(.022,-.192,.018),(.066,-.156,.018)),None,1.05,mat='coraza');f=hue('foot.'+n,0);pon('VentosasPie.'+n,*une([(*bola((f[0]+s*.004+x*1.05,f[1]+.019+yy-.006,.024),(.029,.029,.022),8,14),NA) for x,yy in((-.066,-.150),(-.024,-.190),(.022,-.192),(.066,-.156))]),'coraza','foot.'+n)
        G=[]
        for j in range(8): q=2*pi*j/8;o=V3(cos(q),sin(q),0);p0,p1=k+(t-k)*.36+[0,.012,0],k+(t-k)*.86+[0,.008,0];G.append((*tub([p0+o*.054,p1+o*.043],.0150,8),['#dcac4c','#f4d684','#c08c38'][j%3]))
        pon('Espinillera.'+n,*une(G),'cuerno',cerca(L[2:],.03));pon('AtaPierna.'+n,*une([(*aro(k+(t-k)*q+[0,.010,0],np.eye(3),r,.0070,26,7),RO) for q,r in((.46,.068),(.76,.060))]),'tela',cerca(L[2:],.03))
PARTES=[cabeza,sombrero,lengua,cuerpo,miembros]
