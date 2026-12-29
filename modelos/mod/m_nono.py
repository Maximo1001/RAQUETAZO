from kit import *
# Galeria Tres: taladro de vapor a la espalda, cristales que asoman del zurron y un canario que le avisa.
QUITA=OJOS;TOPE=16000;CARISMA={'cab':1.44,'baja':.024,'pecho':[1.16,1.14],'tripa':[1.24,1.24],'brazo':1.14,'mano':1.44,'pierna':1.1,'pie':1.24}
OR,ON,HI,H2,RO='#f0b43c','#a0641c','#8a94b0','#4a526c','#d83c30'
def cara(col):
    P=pal('#1c1a30','#34304e','#565078','#847ca8','#b8b0d8');Q=mirada(('#f4f0ff','#b8b0d8'),('#8ad8ff','#3a6aa8'),'#141024',(17,36),0,P,(-.18,-.34),(-12,-8),-.40,None,.82,.20,-.02)   # ojillos entornados: casi no ve
    for s,n in((1,'L'),(-1,'R')): c,r=Q[n];ceja(n,[c+[-s*r*1.0,-r*.7,r*1.05],c+[s*r*.2,-r*.8,r*1.42],c+[s*r*1.5,-r*.1,r*1.20]],r*.42,'#d8d0e8','pelo',.9)
def taladro(col):
    c=bk(0,.42,.120);d=nor(V3(.12,.14,1));R=base(d);G=[torno(c,[(.050,-.140),(.082,-.130),(.090,-.04),(.090,.06),(.100,.070),(.100,.100),(.086,.112)],R,26,cols=[H2,H2,RO,RO,OR,OR,ON])]
    for z in(-.10,-.02,.04): G.append((*aro(c+d*z,R,.091,.0075,28,8),ON))
    for i in range(10): t=2*pi*i/10;G.append((*bola(c+d*.085+(R[:,0]*cos(t)+R[:,1]*sin(t))*.102,.0088,6,9),ON))
    b=c+d*.112;V,F,_=torno(b,[(.084*(1-t)**.85+.002,.330*t) for t in np.linspace(0,1,24)],R,26);N=nrm(V,F);G.append((V,F,sombra(V,N,pal('#343a52','#5a6484','#98a4c4','#d4dcf0','#ffffff'),20)))
    for j in range(2): P=[b+d*.325*t+(R[:,0]*cos(t*17+pi*j)+R[:,1]*sin(t*17+pi*j))*(.084*(1-t)**.85+.006) for t in np.linspace(0,1,80)];G.append((*tub(P,lambda t:.0125*(1-t)**.7+.002,7),OR if j else H2))
    pon('Taladro',*une(G),'metal',ESP,imp=1.6);G=[(*tub(spl([c+R[:,0]*.08-d*.06,c+R[:,0]*.13-d*.04,c+R[:,0]*.14+d*.05,c+R[:,0]*.14+d*.15],14),.0150,10),ON),torno(c+R[:,0]*.14+d*.15,[(.015,0),(.026,.022),(.022,.026)],R,14,OR),(*tub([c-R[:,0]*.075,c-R[:,0]*.098],[.034,.034],20),OR),(*tub([c-R[:,0]*.098,c-R[:,0]*.101],[.028,.028],18),'#fff4dc')];pon('Caldera',*une(G),'metal',ESP);pon('VaporT',*une(nube(c+R[:,0]*.145+d*.22,(.022,.022,.035),6,.026,3,('#b8b8d0','#ffffff'))),'pelo',ESP);pon('CorreasT',*une(correas_esp('#6a4020',.13,.016)),'cuero',ESP)
def cristales(col):
    y,zc,L=medidas();p=V3(-.222,y+.000,zc-.020);r=rs(4);G=[]
    for i in range(9): d=nor(V3((r.rand()-.5)*.9-.25,(r.rand()-.5)*.8,1));l=.075+.06*r.rand();w=.011+.007*r.rand();q=p+V3((r.rand()-.5)*.06,(r.rand()-.5)*.05,.03);V,F=tub([q,q+d*l*.75,q+d*l],[w,w,.001],6);G.append((V,F,mix(hx(['#28c8e0','#ff5aa0','#8a5aff'][i%3]),hx('#ffffff'),np.repeat([0,.25,.9],6))))
    pon('Vetas',*une(G),'gema',{'root':1});v=Vol(p-.11,p+.11,.0052);v.mas(v.ell(p+[0,0,-.016],(.060,.052,.056)));V,F=v.malla();N=nrm(V,F);V=V+N*(.004*np.sin(V[:,2]*160+V[:,0]*60))[:,None];pon('SacoVetas',V,F,sombra(V,N,pal('#4a2e18','#7a5028','#b08048','#d8ac70','#f4d8a4'),22),'tela',{'root':1})
def canario(col):
    a=hue('upperarm01.R',0)+V3(-.028,-.010,.110);B={'upperarm01.R':.6,'shoulder01.R':.4};v=Vol(a-.08,a+.09,.0036);v.mas(v.ell(a,(.027,.034,.030)));v.mas(v.ell(a+[0,-.014,.034],(.021,.021,.020)),.016);v.mas(v.tubo([a+[0,.028,0],a+[0,.066,-.020]],[.012,.006]),.01);V,F=v.malla();N=nrm(V,F);G=[(V,F,mix(hx('#e8a01c'),hx('#fff06a'),np.clip(N[:,2]*.6+.6,0,1))),(*tub([a+[0,-.030,.034],a+[0,-.046,.030]],[.0070,.0008],7),'#ff7a2a')]+[(*bola(a+[s*.013,-.028,.041],.0050,6,8),'#181020') for s in(1,-1)]+[pluma(a+[0,-.004,.050+.003*i],nor(V3(0,.3+.4*i,1)),(1,0,0),.032,.006,'#ffd84a',None,None,.004,6) for i in range(3)];pon('Canario',*une(G),'pelo',B,imp=1.3)
PARTES=[cara,taladro,cristales,canario]
