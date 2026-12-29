from kit import *
# El Ultimo Farero: se llevo el faro a cuestas. Linterna encendida a la espalda, gaviota de contramaestre y cabo de amarre.
TOPE=15000;CARISMA={'cab':1.12,'pecho':[1.14,1.12],'tripa':[1.14,1.14],'brazo':1.16,'mano':1.22,'pierna':1.08,'pie':1.26}
RO,CR,NA,OR,ON='#d8342c','#fbf0dc','#1f2f58','#f0b83c','#9c6420'
def faro(col):
    c=bk(.0,.86,.120);H=.34;pr=[(.105,-.02),(.110,0),(.102,.010)]+[(.098-.030*t,.010+H*t) for t in np.linspace(0,1,13)]+[(.092,H+.014),(.096,H+.024),(.060,H+.026)];cs=[ON,ON,CR]+[RO if int(i/12*4.99)%2==0 else CR for i in range(13)]+[NA,NA,NA];G=[torno(c,pr,rot(0,0,0),28,cols=cs)];z=H+.026
    for i in range(12): a=2*pi*i/12;q=c+V3(cos(a)*.090,sin(a)*.090,H+.024);G.append((*tub([q,q+[0,0,.032]],.0036,6),OR))
    G.append((*aro(c+[0,0,H+.056],np.eye(3),.090,.0045,30,7),OR));G.append(torno(c,[(.066,z+.100),(.074,z+.106),(.062,z+.132),(.030,z+.158),(.008,z+.166),(.008,z+.186),(.0,z+.190)],m=22,cols=[NA,RO,RO,RO,OR,OR,OR]))
    for i in range(8): a=2*pi*i/8+.2;G.append((*tub([c+V3(cos(a)*.054,sin(a)*.054,z),c+V3(cos(a)*.060,sin(a)*.060,z+.104)],.0046,6),OR))
    for a,zz in((-1.9,.12),(-1.1,.22)): q=c+V3(cos(a)*(.092-.030*(zz-.01)/H),sin(a)*(.092-.030*(zz-.01)/H),zz);G.append((*bola(q,(.013,.013,.018),7,10),NA))
    pon('Faro',*une(G),'cuerno',ESP,imp=1.5);pon('Linterna',*une([(*bola(c+[0,0,z+.052],(.040,.040,.046),12,18),'#fff2a0')]),'luz',ESP);pon('CorreasFaro',*une(correas_esp('#6a3a1c',.13,.015,.60)),'cuero',ESP)
def gaviota(col):
    a=hue('upperarm01.R',0)+V3(-.010,-.010,.092);B={'shoulder01.R':.6,'upperarm01.R':.4};v=Vol(a+[-.13,-.15,-.06],a+[.12,.16,.17],.0042);R=rot(-24,0,14);X=lambda x,y,z:a+R@V3(x,y,z);v.mas(v.ell(X(0,.010,.040),(.040,.066,.040),R));v.mas(v.ell(X(0,-.044,.092),(.030,.032,.030)),.025);v.mas(v.tubo([X(0,.060,.036),X(0,.120,.030)],[.024,.010]),.02);V,F=v.malla();N=nrm(V,F);u=(V-a)@R;C=mix(hx('#b8bcd8'),hx('#ffffff'),np.clip(N[:,2]*.6+.65,0,1));C[(np.abs(u[:,0])>.022)&(u[:,1]>-.03)&(u[:,2]<.075)&(u[:,2]>.012)]=hx('#8a94b8');C[(u[:,1]>.092)]=hx('#22243c');G=[(V,F,C),(*tub([X(0,-.070,.092),X(0,-.098,.088),X(0,-.112,.076)],[.012,.0095,.0012],9),'#f0a020')]
    for s in(1,-1): G.append((*tub([X(s*.016,.004,.006),X(s*.018,.0,-.030)],.0050,6),'#f0a020'));G.append((*tub([X(s*.018,.006,-.030),X(s*.020,-.026,-.034)],[.007,.010],6,forma=lambda q:(1.4,.4)),'#f0a020'))
    pon('Gaviota',*une(G),'pelo',B,imp=1.4)
    for s,n in((1,'GL'),(-1,'GR')): ojo(n,X(s*.021,-.056,.100),.0095,(s*.7,-1,.1),('#ffe27a','#f0b030'),('#181020','#181020'),tam=(30,36),H=B,brillo=1.1)
    pon('GorraGaviota',*une([torno(X(0,-.040,.118),[(.024,-.006),(.024,.004),(.032,.010),(.030,.020),(0,.024)],R,18,CR),(*tub([X(0,-.062,.116),X(0,-.078,.110)],[.018,.014],10,forma=lambda q:(1.1,.25)),NA)]),'tela',B)
def cabo(col):
    y,zc,L=medidas();c=V3(.205,y+.0,zc+.015);G=[(*tub([c+V3(.012*(j-1.5)+.004*sin(3*t),sin(t)*g*.85,cos(t)*g*1.2-.03) for t in np.linspace(0,2*pi,33)],.0105,8,cap=False),['#d8b070','#b88848','#e8c890','#c89c5c'][j]) for j,g in enumerate((.058,.048,.066,.054))];G.append((*tub([c+[-.03,0,.028],c+[0,-.016,.052],c+[.034,0,.028],c+[0,.016,.008],c+[-.03,0,.028]],.0090,7),RO));pon('Cabo',*une(G),'tela',{'root':1});p=V3(.250,y-.060,zc-.080);W=cadena('ancla','pelvis',[p+[0,.03,.09],p+[0,0,.03],p+[0,0,-.09]],r=.04,g=8,k=8,kf=.4,d=.9,c=64);G=[(*tub([p+[0,0,.052],p+[0,0,-.052]],.0090,9),'#8a94b0'),(*tub([p+[-.030,0,.030],p+[.030,0,.030]],.0070,8),'#8a94b0'),(*tub([p+V3(sin(t)*.052,0,-.010-cos(t)*.046) for t in np.linspace(-1.35,1.35,17)],lambda t:.0095*(1-.4*abs(t-.5)),9),'#a8b4d0'),(*aro(p+[0,0,.064],rot(90,0,0),.013,.0040,16,6),OR)]
    for s in(1,-1): q=p+V3(s*.051,0,-.020);G.append((*tub([q+[0,0,-.012],q+[s*.004,0,.026]],[.017,.001],8,forma=lambda t:(1,.5)),'#a8b4d0'))
    pon('Ancla',*une(G),'metal',W)
PARTES=[faro,gaviota,cabo]
