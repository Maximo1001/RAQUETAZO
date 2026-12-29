from kit import *
# La Mas Rapida del Canon: silla de montar a la espalda, lazo listo y canana cargada de pelotas. Le acompana un armadillo.
TOPE=16000;CARISMA={'cab':1.11,'mano':1.14,'pie':1.20}
CU=pal('#2e160c','#5e3018','#965228','#c47c44','#f0b880');OR,RO,CR,VE='#f0b83c','#d8402c','#fff0d0','#d8f03c'
def silla(col):
    c=bk(0,.66,.105);v=Vol(c+[-.24,-.12,-.26],c+[.24,.17,.26],.0062);v.mas(v.ell(c+[0,0,.0],(.150,.050,.165)));v.mas(v.ell(c+[0,.022,-.115],(.128,.062,.052)),.03);v.mas(v.ell(c+[0,.030,.115],(.078,.052,.050)),.03);v.menos(v.ell(c+[0,.080,.010],(.105,.050,.100)),.03);v.mas(v.tubo([c+[0,.055,.130],c+[0,.092,.172]],[.019,.017]),.012);v.mas(v.ell(c+[0,.100,.180],(.030,.018,.030)),.008)
    for s in(1,-1): v.mas(v.ell(c+[s*.150,-.012,-.030],(.056,.020,.120),rot(0,s*-14,0)),.02)
    V,F=v.malla();N=nrm(V,F);C=sombra(V,N,CU,14);q=V-c;C[(np.abs(np.hypot(q[:,0]/.105,(q[:,2]-.01)/.100)-1.06)<.045)&(N[:,1]>0)]=hx(CR);C=mix(C,CU[1],np.clip(np.sin(q[:,0]*120)*np.sin(q[:,2]*120)*3-1.6,0,1)*(np.abs(q[:,0])>.115)*.8);pon('Silla',V,F,C,'cuero',ESP,imp=1.4);G=[]
    for i,(z,cs) in enumerate(((-.215,(RO,CR)),)):
        P=[c+V3(x,.030,z) for x in np.linspace(-.185,.185,30)];V,F=tub(P,.048,16);k=np.repeat(np.arange(30),16);C=np.tile(hx(RO),(len(V),1));C[(k%10)<2]=hx(CR);C[(k%10)==4]=hx('#2a7a8c');C[(k%10)==6]=hx(OR);G.append((V,F,C))
        for s in(1,-1): e=c+V3(s*.187,.030,z);G.append((*tub([e+V3(0,cos(t)*r_,sin(t)*r_) for t,r_ in zip(np.linspace(0,4.5*pi,36),np.linspace(.004,.042,36))],.0045,5),CR));G.append((*aro(c+V3(s*.10,.030,z),rot(0,90,0),.051,.0085,22,7),'#5e3018'))
    pon('MantaRollo',*une(G),'tela',{'spine04':.5,'spine03':.5});l=c+V3(.100,.066,-.020);G=[(*tub([l+rot(0,0,14)@V3(cos(t)*(.088+.008*j),.012*j,sin(t)*(.104+.008*j)) for t in np.linspace(0,2*pi,41)],.0085,7,cap=False),['#e8c888','#c89c58','#f4dca8','#d8b070'][j]) for j in range(4)];pon('LazoRodeo',*une(G),'tela',ESP)
def canana(col):
    v=None;y,zc,L=medidas();A=[(.150,y-.03,zc+L*1.16),(.115,y-.155,zc+L*.98),(.030,y-.205,zc+L*.72),(-.080,y-.190,zc+L*.42),(-.178,y-.085,zc+L*.18)];P=spl(A,34);O=nor(P-np.array([0,y+.02,0])*[1,1,0]-P*[0,0,1]);V,F,C=tira(P,O,.052,'#5e3018','#2e160c',.008);pon('Canana',V,F,C,'cuero',cerca(TR,.06));G=[];Q=[]
    for i in range(3,32,4): p=P[i]+O[i]*.022;V,F=bola(p,.0250,12,18);u=nor(V-p);w=np.abs(u[:,0]*.6+.62*np.sin(np.arctan2(u[:,2],u[:,1])*2)*.55*np.sqrt(np.clip(1-u[:,0]**2,0,1)));G.append((V,F,mix(hx(VE),hx('#ffffff'),np.clip((.10-w)*22,0,1))));T=nor(P[min(33,i+1)]-P[i-1]);Q.append((*tub([p+np.cross(O[i],T)*x_+O[i]*(.0262*sq(x_/.030)-.004) for x_ in np.linspace(-.029,.029,9)],.0050,6),'#965228'))
    pon('Pelotas',*une(G),'tela',cerca(TR,.06),imp=1.3);pon('Trabillas',*une(Q),'cuero',cerca(TR,.06))
def armadillo(col):
    a=hue('upperarm01.L',0)+V3(.020,-.010,.104);B={'upperarm01.L':.6,'shoulder01.L':.4};R=rot(0,0,26);X=lambda x,y,z:a+R@V3(x,y,z);v=Vol(a-.12,a+.12,.0040);v.mas(v.ell(X(0,.010,.026),(.036,.056,.036),R));V,F=v.malla();N=nrm(V,F);u=(V-a)@R;b=np.abs((u[:,1]*42)%1-.5);V=V-N*(.004*np.exp(-(b/.12)**2)*(u[:,2]>.0))[:,None];C=sombra(V,N,pal('#4a3a3a','#7a5e54','#b08a74','#d8b494','#f8e0c4'),30);C=mix(C,hx('#5a4440'),np.exp(-(b/.10)**2)*.8);G=[(V,F,C),(*tub(spl([X(0,-.036,.030),X(0,-.062,.026),X(0,-.086,.012)],8),lambda t:.0175*(1-.62*t),10),'#d8b494'),(*bola(X(0,-.088,.012),.0062,6,8),'#ff8a9a'),(*tub(spl([X(0,.060,.014),X(.01,.092,.012),X(.02,.112,.030)],8),lambda t:.0105*(1-t)+.001,8),'#b08a74')]
    for s in(1,-1): G.append((*tub([X(s*.010,-.048,.042),X(s*.018,-.044,.068)],[.0085,.0050],7),'#d8a094'));G.append((*bola(X(s*.0135,-.064,.032),.0046,6,8),'#181020'))
    G.append((*tub([X(-.030,-.052,.050),X(.030,-.052,.050)],[.004,.004],6),'#5e3018') if 0 else torno(X(0,-.050,.050),[(.034,.0),(.030,.004),(.016,.006),(.014,.022),(0,.024)],R,16,'#965228'));pon('Armadillo',*une(G),'cuerno',B,imp=1.4)
PARTES=[silla,canana,armadillo]
