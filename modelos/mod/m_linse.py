from kit import *
# Hermana Serpiente: caperuza de cobra hecha de hojas de jade abiertas a la espalda y cascabel en la cintura.
TOPE=14000;CARISMA={'cab':1.09,'mano':1.12,'pie':1.06}
J1,J2,J3,OR,MO,NE='#0e5a48','#22a878','#a0f4c8','#f0c04a','#7a3ab8','#141c1c'
def caperuza(col):
    c=bk(0,.40,.070);G=[];K=[]
    for i in range(13):
        a=radians(-96+16*i);d=nor(V3(sin(a),.09,cos(a)*1.02));l=(.60+.10*cos(a))*(1-.06*abs(sin(a)));w=.058;V,F,C=pluma(c+d*.07+[0,.006*(i%2),0],d,V3(0,1,0),l,w,J1,J2,None,.05,14)[:3];q=np.clip(((V-c)@d-.07)/l,0,1);x=nor(np.cross(d,(0,1,0)));u=np.abs((V-c)@x)/w;C=mix(C,hx(J3),np.clip((q-.55)*1.7,0,1)*(1-u*.4));C[(np.sin(q*60+u*5)>.80)&(q<.72)]=hx(J3);o=np.hypot(((V-c)@x)/.030,(q*l+.07-l*.80)/.042);C[o<1]=hx(OR);C[o<.62]=hx(MO if i%2 else NE);G.append((V,F,C));K.append((*tub([c+d*.05+[0,.010,0],c+d*(l*.66)+[0,.008,0]],lambda t:.0055*(1-.6*t),6),OR));K.append((*bola(c+d*(l+.075),(.0110,.009,.0165),7,10),J3))
    pon('CaperuzaJade',*une(G),'gema',ESP,imp=1.8);pon('VarillasJade',*une(K),'metal',ESP);v=Vol(c+[-.10,-.05,-.10],c+[.10,.10,.12],.0054);v.mas(v.ell(c+[0,.018,.0],(.062,.040,.050)));v.mas(v.ell(c+[0,.040,-.034],(.042,.034,.030)),.014);V,F=v.malla();N=nrm(V,F);G=[(V,F,mix(hx(J1),hx(J3),np.clip(N[:,2]*.6+.45,0,1)))]
    for s in(1,-1): G+=[(*bola(c+[s*.030,.050,.012],(.0120,.0100,.0095),8,11),OR),(*tub([c+[s*.018,.068,-.044],c+[s*.018,.076,-.086]],[.0075,.0006],7),'#fffbe8')]
    G.append((*tub(spl([c+[0,.072,-.046],c+[0,.092,-.070],c+[.006,.094,-.105]],8),.0040,5),'#e0305a'));pon('CabezaJade',*une(G),'gema',ESP,imp=1.4)
def cascabel(col):
    y,zc,L=medidas();e=V3(.215,y+.05,zc-.01);P=spl([e,e+[.045,.03,-.12],e+[.02,.05,-.26],e+[.07,.04,-.42]],34);W=cadena('casc','pelvis',P[[0,9,18,27,33]],r=.025,g=6,k=7,d=.92);V,F=tub(P,lambda t:.0205-.006*t,10);t=np.repeat(np.linspace(0,1,34),10);C=np.where((np.sin(t*44)>.2)[:,None],hx(MO),hx(J2));C=np.vstack([C,np.tile(hx(J2),(max(0,len(V)-len(C)),1))])[:len(V)];G=[(V,F,C)];d=nor(P[-1]-P[-3]);G+=[(*bola(P[-1]+d*(.014+.021*i),(.0185-.0022*i,)*2+(.0120,),8,12),OR if i%2==0 else '#c08a2c') for i in range(5)];pon('ColaCascabel',*une(G),'coraza',W,imp=1.2)
PARTES=[caperuza,cascabel]
PEGA=.03
